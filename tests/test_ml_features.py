"""Tests for ml.features: the calendar and retailer features of the big-move model (decision 0007)."""
from datetime import date, timedelta

from common.contracts import load_retailers
from common.study import ML_EVENT_DAYS_CAP, ML_TEST_START_YEAR, ML_TRAIN_END_YEAR, ML_VALIDATION_YEAR
from ml.features import ATTENTION_FEATURES, FEATURES, LABEL, calendar_table, event_days, retailer_table


def test_feature_names_are_unique_and_the_label_is_not_a_feature():
    assert len(FEATURES) == len(set(FEATURES))
    assert set(ATTENTION_FEATURES) <= set(FEATURES)
    assert LABEL not in FEATURES


def test_the_time_split_runs_forward_without_overlap():
    assert ML_TRAIN_END_YEAR < ML_VALIDATION_YEAR < ML_TEST_START_YEAR


def test_every_event_day_is_zero_days_from_an_event():
    cal = calendar_table().set_index("date")
    for d in event_days():
        assert cal.loc[d, "days_to_event"] == 0 and cal.loc[d, "days_since_event"] == 0, d


def test_days_count_down_to_the_next_event_and_up_since_the_last():
    cal = calendar_table().set_index("date")
    events = set(event_days())
    for d in event_days()[:20]:
        before, after = d - timedelta(days=1), d + timedelta(days=1)
        if before in cal.index and before not in events:
            assert cal.loc[before, "days_to_event"] == 1, before
        if after in cal.index and after not in events:
            assert cal.loc[after, "days_since_event"] == 1, after


def test_values_are_capped():
    cal = calendar_table()
    for col in ("days_to_event", "days_since_event"):
        assert cal[col].between(0, ML_EVENT_DAYS_CAP).all(), col
    first = cal.iloc[0]
    assert first["days_since_event"] == ML_EVENT_DAYS_CAP or first["date"] in set(event_days())


def test_the_calendar_has_one_row_per_day():
    cal = calendar_table()
    assert cal["date"].is_unique
    assert (cal["date"].diff().dropna() == timedelta(days=1)).all()
    assert isinstance(cal["date"].iloc[0], date)


def test_is_online_follows_config_retailers():
    online = {r["ticker"]: int(r["retailer_type"] == "online") for r in load_retailers()}
    table = retailer_table()
    assert dict(zip(table["ticker"], table["is_online"])) == online
    assert set(table["is_online"]) <= {0, 1}
