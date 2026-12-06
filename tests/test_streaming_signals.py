"""The streaming job's per-ticker logic (src/streaming/signals.py), tested without Spark."""
from __future__ import annotations

import math
import random
from datetime import date, timedelta

import pytest

from common.study import ESTIMATION_DAYS, ESTIMATION_GAP_DAYS, EVENT_WINDOW, MIN_ESTIMATION_DAYS
from streaming import signals

WINDOW_DAYS = EVENT_WINDOW[1] - EVENT_WINDOW[0] + 1


def trading_days(start: date, n: int) -> list[str]:
    """n weekdays from start, as ISO strings."""
    days, d = [], start
    while len(days) < n:
        if d.weekday() < 5:
            days.append(d.isoformat())
        d += timedelta(days=1)
    return days


def make_rows(days, seed=732, alpha=0.0005, beta=1.3):
    """Rows whose stock return follows a known market model plus noise."""
    rng = random.Random(seed)
    rows = []
    for d in days:
        mkt = rng.gauss(0, 0.01)
        rows.append({"date": d, "ret": alpha + beta * mkt + rng.gauss(0, 0.005), "mkt_ret": mkt,
                     "views": 1000 + rng.gauss(0, 50), "vol_ratio": 1.0, "event_type": None})
    return rows


def run_all(rows, events=(), ticker="WMT"):
    """Feed every row in one batch with a watermark past all of them."""
    state = signals.new_state()
    daily, cars = signals.update(state, ticker, rows, "9999-12-31", list(events))
    return state, daily, cars


def test_market_model_recovers_known_alpha_and_beta():
    rows = make_rows(trading_days(date(2020, 1, 1), 2000))
    alpha, beta, sd, n = signals.fit_market_model([(r["ret"], r["mkt_ret"]) for r in rows])
    assert n == 2000
    assert alpha == pytest.approx(0.0005, abs=2e-4)
    assert beta == pytest.approx(1.3, abs=0.05)
    assert sd == pytest.approx(0.005, rel=0.05)


def test_market_model_needs_enough_days():
    rows = make_rows(trading_days(date(2020, 1, 1), MIN_ESTIMATION_DAYS - 1))
    assert signals.fit_market_model([(r["ret"], r["mkt_ret"]) for r in rows]) is None


def test_rows_wait_for_the_watermark_and_come_out_in_date_order():
    days = trading_days(date(2020, 1, 1), 30)
    rows = make_rows(days)
    shuffled = rows[:]
    random.Random(1).shuffle(shuffled)
    state = signals.new_state()

    daily, _ = signals.update(state, "WMT", shuffled, None, [])
    assert daily == [] and len(state["pending"]) == 30

    daily, _ = signals.update(state, "WMT", [], days[9], [])
    assert [r["date"] for r in daily] == days[:10]
    assert [r["date"] for r in state["pending"]] == days[10:]


def test_duplicates_are_skipped():
    rows = make_rows(trading_days(date(2020, 1, 1), 5))
    state, daily, _ = run_all(rows + rows[:2])
    assert len(daily) == 5 and state["skipped"] == 2
    signals.update(state, "WMT", rows[:1], "9999-12-31", [])
    assert state["skipped"] == 3


def test_late_rows_give_the_same_result_as_in_order_rows():
    rows = make_rows(trading_days(date(2020, 1, 1), 200))
    _, in_order, _ = run_all(rows)

    state, late_daily = signals.new_state(), []
    held = rows[50:53]  # three days that turn up a week late
    stream = rows[:50] + rows[53:58] + held + rows[58:]
    for i in range(0, len(stream), 7):
        batch = stream[i:i + 7]
        newest = max(r["date"] for r in stream[:i + 7])
        watermark = (date.fromisoformat(newest) - timedelta(days=14)).isoformat()
        daily, _ = signals.update(state, "WMT", batch, watermark, [])
        late_daily += daily
    late_daily += signals.update(state, "WMT", [], "9999-12-31", [])[0]
    assert late_daily == in_order


def test_baseline_skips_the_gap_days_and_the_future():
    days = trading_days(date(2020, 1, 1), 200)
    rows = make_rows(days)
    t = 180
    changed = [dict(r) for r in rows]
    for i in list(range(t - ESTIMATION_GAP_DAYS, t)) + list(range(t + 1, 200)):
        changed[i]["ret"] = 0.5  # wild returns in the gap and after day t
    _, base, _ = run_all(rows)
    _, other, _ = run_all(changed)
    for key in ("alpha", "beta", "ar_sd", "ar", "estimation_days"):
        assert base[t][key] == other[t][key]
    assert base[t]["estimation_days"] == ESTIMATION_DAYS
    # ...but the day just before the gap is part of the baseline
    changed[t - ESTIMATION_GAP_DAYS - 1]["ret"] = 0.5
    assert run_all(changed)[1][t]["beta"] != base[t]["beta"]


def one_event(day: str, ticker="ALL"):
    return [{"event_type": "test_day", "event_date": day, "event_end_date": day, "ticker": ticker}]


def test_weekend_event_starts_next_trading_day():
    days = trading_days(date(2020, 1, 1), 200)
    saturday = date(2020, 8, 1)
    assert saturday.weekday() == 5
    _, _, cars = run_all(make_rows(days), one_event(saturday.isoformat()))
    assert len(cars) == 1 and cars[0]["day0_date"] == "2020-08-03"  # the Monday


def test_car_uses_one_model_fitted_before_the_window():
    days = trading_days(date(2020, 1, 1), 200)
    rows = make_rows(days)
    i0 = 160
    _, _, cars = run_all(rows, one_event(days[i0]))
    car = cars[0]

    start = i0 + EVENT_WINDOW[0]
    alpha, beta, sd, n = signals.fit_market_model(
        [(r["ret"], r["mkt_ret"]) for r in rows[start - ESTIMATION_DAYS:start]])
    window = rows[start:i0 + EVENT_WINDOW[1] + 1]
    expected = sum(r["ret"] - (alpha + beta * r["mkt_ret"]) for r in window)
    assert (car["alpha"], car["beta"], car["estimation_days"]) == (alpha, beta, n)
    assert car["n_days"] == WINDOW_DAYS
    assert car["car"] == pytest.approx(expected)
    assert car["car_z"] == pytest.approx(expected / (sd * math.sqrt(WINDOW_DAYS)))

    # Day -5 is in the window, not the estimation; day -6 is in the estimation.
    changed = [dict(r) for r in rows]
    changed[start]["ret"] = 0.5
    assert run_all(changed, one_event(days[i0]))[2][0]["beta"] == beta
    changed[start - 1]["ret"] = 0.5
    assert run_all(changed, one_event(days[i0]))[2][0]["beta"] != beta


def test_ticker_specific_events_apply_to_that_ticker_only():
    days = trading_days(date(2020, 1, 1), 200)
    events = one_event(days[150], ticker="AMZN")
    assert len(run_all(make_rows(days), events, ticker="AMZN")[2]) == 1
    assert run_all(make_rows(days), events, ticker="WMT")[2] == []
