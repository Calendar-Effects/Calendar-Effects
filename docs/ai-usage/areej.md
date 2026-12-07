# AI usage log · Areej

## 2026-11-06
- **Tool:** Claude Code
- **What I did:** Wrote the ETL guide: the task split, timeline and step-by-step instructions for all four datasets. Did the retail sales part (six monthly US Census series from FRED, cleaned into `clean/retail_sales.parquet`, checked it has 720 rows), and put the guide on GitHub as `docs/etl-guide.md` with the team table in AGENTS.md.
- **How I used AI:** used Claude to connect Git to github.sfu.ca, download the FRED files, and run the cleaning script from my guide (it fixed the first month's change being empty).

## 2026-11-17
- **Tool:** Claude Code
- **What I did:** Took on the batch event study, the answer key and the charts (tasks 2, 8 and 10). I made sure the work followed the team's agreed settings (decision 0004), it was checked against Mahad's streaming results (all 600 match), reviewed the results and charts, and decided the main finding for the report: only Prime Day shows a possible effect.
- **How I used AI:** used Claude for help with writing the code and debugging, car.py, stats.py, charts.py. Gained a better understanding of the concepts using claude. Claude helped with deciding the flow of execution.

## 2026-11-28
- **Tool:** Claude Code
- **What I did:** Went over the updated results after the study grew from 10 to 38 retailers. My batch answer key and Mahad's live stream still agree on every event (2,280 out of 2,280). The main findings changed: Prime Day is no longer a clear effect. What stands out now is that store retailers (like Walmart and Target) did about 1.1% better than normal around events overall, and online retailers (like Amazon and eBay) did about 3.6% worse than normal around Halloween. Most other results could just be luck.
- **How I used AI:** used Claude to go through the updated results and explain what changed, in simple terms.

## 2026-12-06
- **Tool:** Claude Code
- **AI did:** Helped me prioritise and list what the report and the presentation should contain (the planning document). Understood concepts using Claude to explain the presentation more effectively.
- **I did:** I structured the planning document around our results. I explained slides 11 to 15 of the video presentation.