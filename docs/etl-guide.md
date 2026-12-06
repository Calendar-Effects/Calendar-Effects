# ETL Guide: Four Datasets, Four People

**This was the task split and timeline for the ETL phase (done by Nov 4).** It replaced the A/B/C/D split in `docs/WORKPLAN.md`; the current split by name is in `AGENTS.md`, and every command to run the project now is in `docs/running.md`. Written by Areej; to update it, edit this file and push. GitHub keeps every earlier version.

> **Update 2026-11-16 (decision 0005):** the code in the steps below is the first version. The committed scripts in `etl/` now read their tickers, articles, series and years from `config/` and `src/common/` instead of typing them in. `lookup/wiki_to_ticker.csv` moved to `config/wiki_articles.csv`, and the ticker list is `config/retailers.csv`. `clean/tickers.parquet` and `clean/events.parquet` are no longer made: `etl/join_master.py` copies each retailer's `country` and `retailer_type` from `config/retailers.csv` into `clean/master.parquet`, and events come from `expand_events`. To add a retailer, an event or a series, see "How to add or change things" in `AGENTS.md`.
>
> **Update 2026-11-24 (decision 0009):** the study covers 38 retailers (7 online, 31 store), not the 10 below; the list is `config/retailers.csv`. Both open questions below are settled: `clean/*.parquet` is committed (`.gitignore` makes an exception for it), and events come only from `config/` (decisions 0003 and 0005).

Read the bird's-eye table first, then jump to your own name. Everything runs on your own laptop.

## Bird's-eye view

| Person | Dataset | Tool | Output file |
|---|---|---|---|
| Mahad | Stock prices and volume | yfinance + PySpark | `clean/prices.parquet` |
| Sanchi | Wikipedia pageviews | Wikimedia API + PySpark + pandas | `clean/pageviews.parquet`, `clean/master.parquet` |
| Anushiya | Ticker list and event calendar | pandas | `clean/tickers.parquet`, `clean/events.parquet` |
| Areej | Retail sales | FRED CSV files + pandas | `clean/retail_sales.parquet` |

**Target:** all four files committed by Nov 3–4. If you run late, ship a smaller version (fewer tickers or articles) and add the rest later.

**Tickers (10 + 1):** AMZN, EBAY, ETSY, SHOP (online) and WMT, TGT, COST, BBY, M, HD (stores), plus SPY as the market baseline.

**Events:** Black Friday, Cyber Monday, Boxing Day (Dec 26), Prime Day. **Years:** 2016 to 2025.

## Rules everyone follows

1. Dates look like `2024-11-29` and are saved as real dates.
2. Tickers are CAPITAL letters (`WMT`, not `wmt`).
3. Your clean data is one `.parquet` file in the `clean/` folder.
4. Raw downloads go in `raw/`. Never commit `raw/`.
5. Commit your own scripts and your own clean file from your own account.

## Timeline and responsibilities

| Person | ETL (due Nov 3–4) | Nov 14–22: Kafka and streaming | Nov 23–Dec 1: report and video |
|---|---|---|---|
| Mahad | Stock prices and volume | Price producer and the Spark streaming job (lead) | Demo video, all of it |
| Sanchi | Wikipedia pageviews, final join | Kafka topics, attention producer | Report: results section |
| Anushiya | Ticker list and event calendar | Spike rule (settled 2026-11-17, see decision 0004), pairs with Mahad on the streaming job, plus the run-everything script and README | Report: data and methods sections |
| Areej | Retail sales | Batch event study and the answer key | Report: intro, assembling and editing the whole report |

- **Nov 14 checkpoint:** a small job that reads a few messages from Kafka.
- **If you fall behind,** cut in this order: dashboard, Wikipedia, retail sales.
- **By Nov 28,** Anushiya, Sanchi and Areej each send Mahad a short walkthrough of their part for the video.

### Who has done what so far

| Person | Done so far |
|---|---|
| Anushiya | Set up the GitHub repo and the README, made the first project proposal draft |
| Areej | Wrote the final project proposal, organized the meetings and the project plan |
| Sanchi | Suggested the project idea the group chose |
| Mahad | Set up Jira, looked up Claude integration with GitHub |

## Open questions

- **The `clean/` folder vs `.gitignore`.** The repo's `.gitignore` blocks `*.parquet`, so committing a clean file needs `git add -f`. `raw/` is not in `.gitignore` yet. Agree on one rule and update `.gitignore` to match.
- **Event calendar.** The repo already has an event system (`config/event_types.csv`, `config/event_dates.csv`, `src/common/contracts.py`, with tests). Anushiya proposed building on it instead of the `etl/events_build.py` script below, so we do not end up with two calendars with different columns.

---

## Step 0: Setup (everyone, do it once)

### Mac

1. Open Terminal (press Cmd+Space, type Terminal, press Enter).
2. If you do not have Homebrew, copy its one-line install command from brew.sh and paste it into Terminal.
3. Type: `brew install openjdk@17 python git`
4. If Spark later says it cannot find Java, type: `export JAVA_HOME=$(/usr/libexec/java_home -v 17)`

### Windows

1. Click Start, type PowerShell, right-click it, choose **Run as administrator**.
2. Type `wsl --install` and press Enter. Restart your computer.
3. Open Ubuntu from the Start menu. Make a username and password when it asks.
4. Type: `sudo apt update && sudo apt install -y openjdk-17-jdk python3 python3-venv python3-pip git`
5. From now on, type everything inside Ubuntu, not PowerShell.

### Mac and Windows, both

1. Tell Git who you are (use your own name and SFU email):
   ```bash
   git config --global user.name 'Your Name'
   git config --global user.email 'you@sfu.ca'
   ```
2. Download the project: `git clone <paste the repo URL from SFU GitHub>`, then `cd <the folder name it made>`
3. Make a Python box: `python3 -m venv .venv`
4. Turn it on: `source .venv/bin/activate`. You will see `(.venv)` at the start of the line. Do this every time you open a new terminal.
5. Install the tools: `pip install pyspark yfinance pandas pyarrow requests`
6. Make the folders (skip any that already exist): `mkdir -p raw/prices raw/wiki raw/census lookup clean etl`
7. Test Spark:
   ```bash
   python3 -c "from pyspark.sql import SparkSession; s = SparkSession.builder.master('local[*]').getOrCreate(); print(s.range(5).count())"
   ```
   It should print a lot of lines and then `5`. If it says Java is missing, tell the group chat with the exact error.

### When to commit to GitHub

1. After each script that works, commit and push it. Small and often.
2. After your checks pass, commit your clean `.parquet` file. It is small, so everyone gets the same data.
3. Never commit `raw/` or `.venv/`.
4. Before Nov 3–4, all four clean files are pushed.

```bash
git pull
git add etl/ clean/ lookup/
git commit -m 'add prices scripts and clean file'
git push
```

Always `git pull` first. Each person commits their own work from their own account.

---

## Mahad: Stock prices and volume

**Your job:** download 10 years of daily prices for 11 tickers, clean them, add two helper columns, save one file.

**Fields in your final file:** `ticker`, `date`, `adj_close` (price adjusted for splits), `volume` (shares traded), `ret` (today's price divided by yesterday's, minus 1), `vol_ratio` (today's volume divided by the average of the last 20 days).

### Steps

1. Open a terminal in the project folder and turn on the Python box (`source .venv/bin/activate`).
2. Make a new file called `etl/prices_download.py` (any text editor works, VS Code is easiest) and paste this:
   ```python
   import yfinance as yf, time

   tickers = ['AMZN','EBAY','ETSY','SHOP','WMT','TGT','COST','BBY','M','HD','SPY']
   for t in tickers:
       df = yf.download(t, start='2016-01-01', end='2026-01-01', auto_adjust=True, progress=False)
       df.columns = df.columns.get_level_values(0)
       df['ticker'] = t
       df.reset_index().to_csv('raw/prices/' + t + '.csv', index=False)
       print(t, len(df))
       time.sleep(1)
   ```
3. Run it: `python3 etl/prices_download.py`. You should see 11 lines like `AMZN 2515` (about 2,500 rows each). If Yahoo blocks you, wait 10 minutes and run it again. Do this once, then never download again.
4. Make a second file, `etl/prices_clean.py`, and paste this:
   ```python
   from pyspark.sql import SparkSession, functions as F
   from pyspark.sql.window import Window

   spark = SparkSession.builder.master('local[*]').appName('prices').getOrCreate()
   raw = spark.read.option('header', True).option('inferSchema', True).csv('raw/prices/*.csv')

   w = Window.partitionBy('ticker').orderBy('date')
   prices = (raw
       .withColumn('date', F.to_date('Date'))
       .select('ticker', 'date', F.col('Close').alias('adj_close'), F.col('Volume').alias('volume'))
       .dropna(subset=['adj_close', 'volume'])
       .dropDuplicates(['ticker', 'date'])
       .withColumn('ret', F.col('adj_close') / F.lag('adj_close').over(w) - 1)
       .withColumn('vol_ratio', F.col('volume') / F.avg('volume').over(w.rowsBetween(-20, -1))))

   prices.orderBy('ticker', 'date').toPandas().to_parquet('clean/prices.parquet', index=False)
   print('rows:', prices.count())
   prices.filter(F.abs('ret') > 0.4).show()
   ```
5. Run it: `python3 etl/prices_clean.py`.
6. **Check:** rows should be about 27,000. The table printed at the end shows days where a stock moved more than 40 percent. It should be empty or tiny. A big jump usually means a stock split was handled wrong, so tell the group.
7. Commit and push `etl/prices_download.py`, `etl/prices_clean.py` and `clean/prices.parquet`. Then tell Anushiya so she can check the file.

---

## Sanchi: Wikipedia pageviews, then the final join

**Your job:** download daily page views for 10 company articles, clean them, save one file. When all four files are pushed, join them into one table.

**Fields in your pageviews file:** `article`, `ticker`, `date`, `views`.

### Steps

1. Check the article names. Open each page on en.wikipedia.org in your browser and copy the end of the address (for example, the page for Target gives `Target_Corporation`). A wrong name gives a 404 error later. Names to check: Amazon_(company), EBay, Etsy, Shopify, Walmart, Target_Corporation, Costco, Best_Buy, Macy's, The_Home_Depot.
2. Make a file `lookup/wiki_to_ticker.csv` with this text (fix any names you changed):
   ```
   article,ticker
   Amazon_(company),AMZN
   EBay,EBAY
   Etsy,ETSY
   Shopify,SHOP
   Walmart,WMT
   Target_Corporation,TGT
   Costco,COST
   Best_Buy,BBY
   Macy's,M
   The_Home_Depot,HD
   ```
3. Make `etl/pageviews_download.py`. Put your own SFU email in the User-Agent line, because Wikimedia asks for a contact.
   ```python
   import requests, json, time
   from urllib.parse import quote

   HEADERS = {'User-Agent': 'CMPT732-student-project (your_email@sfu.ca)'}
   articles = ['Amazon_(company)', 'EBay', 'Etsy', 'Shopify', 'Walmart',
               'Target_Corporation', 'Costco', 'Best_Buy', "Macy's", 'The_Home_Depot']

   for a in articles:
       url = ('https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/'
              + quote(a, safe='') + '/daily/20160101/20251231')
       r = requests.get(url, headers=HEADERS, timeout=30)
       print(a, r.status_code)
       r.raise_for_status()
       with open('raw/wiki/' + a + '.json', 'w') as f:
           for item in r.json()['items']:
               f.write(json.dumps(item) + '\n')
       time.sleep(0.5)
   ```
4. Run it: `python3 etl/pageviews_download.py`. You should see 10 lines ending in `200`. A `404` means the article name is wrong, so go back to step 1. The `user` in the web address means real people only, with no bots.
5. Make `etl/pageviews_clean.py`:
   ```python
   import pandas as pd
   from pyspark.sql import SparkSession, functions as F

   spark = SparkSession.builder.master('local[*]').appName('pageviews').getOrCreate()
   raw = spark.read.json('raw/wiki/*.json')
   views = (raw
       .withColumn('date', F.to_date(F.substring('timestamp', 1, 8), 'yyyyMMdd'))
       .select('article', 'date', F.col('views').cast('int').alias('views')))
   mapping = spark.read.option('header', True).csv('lookup/wiki_to_ticker.csv')
   views = views.join(mapping, 'article')

   pdf = views.toPandas()
   pdf['date'] = pd.to_datetime(pdf['date'])
   days = pd.date_range('2016-01-01', '2025-12-31')
   out = []
   for (a, t), g in pdf.groupby(['article', 'ticker']):
       s = g.set_index('date')['views'].reindex(days, fill_value=0)
       out.append(pd.DataFrame({'article': a, 'ticker': t, 'date': days.date, 'views': s.values}))
   result = pd.concat(out)
   result.to_parquet('clean/pageviews.parquet', index=False)
   print(result.groupby('ticker').size())
   ```
6. Run it: `python3 etl/pageviews_clean.py`.
7. **Check:** each ticker should have 3,653 rows (every day from 2016 to 2025). Days with no views are filled with 0.
8. Commit and push the two scripts, `lookup/wiki_to_ticker.csv` and `clean/pageviews.parquet`.

### The final join (after all four files are pushed)

Run `git pull`, then make `etl/join_master.py`:

```python
import pandas as pd

prices = pd.read_parquet('clean/prices.parquet')
views = pd.read_parquet('clean/pageviews.parquet')[['ticker', 'date', 'views']]
events = pd.read_parquet('clean/events.parquet').rename(columns={'event_date': 'date'})
tickers = pd.read_parquet('clean/tickers.parquet')[['ticker', 'country', 'retailer_type']]

master = (prices
    .merge(views, on=['ticker', 'date'], how='left')
    .merge(tickers, on='ticker', how='left')
    .merge(events, on='date', how='left'))
master.to_parquet('clean/master.parquet', index=False)
print(len(master), 'rows;', master['event_type'].notna().sum(), 'rows on an event day')
```

Run it, check that the row count equals the prices row count, then commit `etl/join_master.py` and `clean/master.parquet`. This table is what Kafka replays later. SPY has no page views, so its `views` stay empty, which is fine. An event that falls on a weekend or market holiday will not match a price row, which is also fine for now.

---

## Anushiya: Ticker list and event calendar

**Your job:** build two small tables with a little code. Everyone else depends on your ticker list, so try to do the ticker file on day 1 and push it.

**Fields in your files:** `tickers`: `ticker`, `company`, `country`, `retailer_type`. `events`: `event_type`, `event_date`.

### Steps

1. Make `lookup/tickers.csv` with this text:
   ```
   ticker,company,country,retailer_type
   AMZN,Amazon,US,online
   EBAY,eBay,US,online
   ETSY,Etsy,US,online
   SHOP,Shopify,Canada,online
   WMT,Walmart,US,store
   TGT,Target,US,store
   COST,Costco,US,store
   BBY,Best Buy,US,store
   M,Macy's,US,store
   HD,Home Depot,US,store
   SPY,S&P 500 ETF,US,market
   ```
   Commit and push it today so the others can use it.
2. Prime Day dates are the manual part. Search the web for each year, for example `Amazon Prime Day 2021 dates`, and confirm the first day. These are from memory, so check every one: 2016 Jul 12, 2017 Jul 10, 2018 Jul 16, 2019 Jul 15, 2020 Oct 13, 2021 Jun 21, 2022 Jul 12, 2023 Jul 11, 2024 Jul 16, 2025 Jul 8.
3. Make `etl/events_build.py`. The code works out Black Friday, Cyber Monday and Boxing Day for you:
   ```python
   import pandas as pd

   rows = []
   for y in range(2016, 2026):
       nov = pd.date_range(str(y) + '-11-01', str(y) + '-11-30')
       thanksgiving = [d for d in nov if d.weekday() == 3][3]   # 4th Thursday
       rows.append(('black_friday', thanksgiving + pd.Timedelta(days=1)))
       rows.append(('cyber_monday', thanksgiving + pd.Timedelta(days=4)))
       boxing = pd.Timestamp(str(y) + '-12-26')
       if boxing.weekday() == 5:      # Saturday, use Monday
           boxing = boxing + pd.Timedelta(days=2)
       elif boxing.weekday() == 6:    # Sunday, use Monday
           boxing = boxing + pd.Timedelta(days=1)
       rows.append(('boxing_day', boxing))

   prime = {2016: '2016-07-12', 2017: '2017-07-10', 2018: '2018-07-16', 2019: '2019-07-15',
            2020: '2020-10-13', 2021: '2021-06-21', 2022: '2022-07-12', 2023: '2023-07-11',
            2024: '2024-07-16', 2025: '2025-07-08'}
   for y, d in prime.items():
       rows.append(('prime_day', pd.Timestamp(d)))

   events = pd.DataFrame(rows, columns=['event_type', 'event_date']).sort_values('event_date')
   events['event_date'] = events['event_date'].dt.date
   events.to_parquet('clean/events.parquet', index=False)
   pd.read_csv('lookup/tickers.csv').to_parquet('clean/tickers.parquet', index=False)
   print(len(events))
   print(events.head(12))
   ```
4. Run it: `python3 etl/events_build.py`.
5. **Check:** it should print `40` (10 years × 4 events). Spot-check against the news: Black Friday 2023 is 2023-11-24, 2024 is 2024-11-29, 2025 is 2025-11-28.
6. Commit and push the script, `lookup/tickers.csv`, `clean/events.parquet` and `clean/tickers.parquet`.

### Your extras

1. Check that `.gitignore` exists in the repo and contains these lines. Add it if it does not, before anyone commits data:
   ```
   raw/
   .venv/
   __pycache__/
   spark-warehouse/
   metastore_db/
   derby.log
   ```
2. When Mahad pushes his prices file, check it and tell him what you find:
   ```python
   import pandas as pd
   df = pd.read_parquet('clean/prices.parquet')
   print(df.groupby('ticker').size())              # about 2,500 each
   print(df.duplicated(['ticker', 'date']).sum())  # should be 0
   print(df[df['ret'].abs() > 0.4])                # should be empty or tiny
   ```

---

## Areej: Retail sales

**Your job:** download six monthly retail sales files, clean them, save one file.

**Fields in your final file:** `category`, `month`, `sales` (millions of dollars), `mom_change` (change from last month), `release_date` (when the number became public).

### Steps

1. The data is US Census data, served as plain CSV files by FRED (the St. Louis Fed). For each code below, paste the link into your browser. It downloads a CSV. Save it into `raw/census/` with the code as the file name (for example `raw/census/RSXFS.csv`).

   | Code | What it is | Link |
   |---|---|---|
   | RSXFS | All retail | https://fred.stlouisfed.org/graph/fredgraph.csv?id=RSXFS |
   | RSNSR | Nonstore (online) retailers | https://fred.stlouisfed.org/graph/fredgraph.csv?id=RSNSR |
   | RSGMS | General merchandise stores | https://fred.stlouisfed.org/graph/fredgraph.csv?id=RSGMS |
   | RSEAS | Electronics and appliance stores | https://fred.stlouisfed.org/graph/fredgraph.csv?id=RSEAS |
   | RSBMGESD | Building materials and garden | https://fred.stlouisfed.org/graph/fredgraph.csv?id=RSBMGESD |
   | RSCCAS | Clothing stores | https://fred.stlouisfed.org/graph/fredgraph.csv?id=RSCCAS |

   If a link does not download, open https://fred.stlouisfed.org/series/RSXFS (change the code), click **Download**, then **CSV**.
2. Make `etl/retail_clean.py` (the committed version has comments and computes `mom_change` before the 2016 cut, so January 2016 is not empty):
   ```python
   import pandas as pd

   series = {'RSXFS': 'all_retail', 'RSNSR': 'nonstore_online', 'RSGMS': 'general_merchandise',
             'RSEAS': 'electronics', 'RSBMGESD': 'building_garden', 'RSCCAS': 'clothing'}
   frames = []
   for sid, cat in series.items():
       df = pd.read_csv('raw/census/' + sid + '.csv')
       df.columns = ['month', 'sales']
       df['month'] = pd.to_datetime(df['month'])
       df['sales'] = pd.to_numeric(df['sales'], errors='coerce')
       df = df.dropna()
       df = df[(df['month'] >= '2016-01-01') & (df['month'] <= '2025-12-01')].copy()
       df['category'] = cat
       df['mom_change'] = df['sales'].pct_change()
       # Census publishes about the middle of the next month (approximate)
       df['release_date'] = df['month'] + pd.offsets.MonthBegin(1) + pd.Timedelta(days=14)
       frames.append(df)

   out = pd.concat(frames)
   for c in ['month', 'release_date']:
       out[c] = out[c].dt.date
   out = out[['category', 'month', 'sales', 'mom_change', 'release_date']]
   out.to_parquet('clean/retail_sales.parquet', index=False)
   print(len(out))
   ```
3. Run it: `python3 etl/retail_clean.py`.
4. **Check:** it should print `720` (6 categories × 120 months).
5. Commit and push the script and `clean/retail_sales.parquet`.

Be honest in the report: the release date is an approximation (about the 15th of the next month), and FRED gives the latest revised numbers, not the first-release ones.
