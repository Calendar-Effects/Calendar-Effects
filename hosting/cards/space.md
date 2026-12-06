---
title: Calendar Effects
emoji: 📈
colorFrom: blue
colorTo: gray
sdk: static
app_file: index.html
pinned: false
short_description: Retail stocks and attention around shopping events
datasets:
- {dataset_repo}
models:
- {model_repo}
---

# Calendar Effects

The Calendar Effects dashboard, embedded from {dashboard_url}: a Kafka and Spark Structured Streaming
pipeline that watches {n_retailers} retail stocks and their Wikipedia attention around shopping events.
It shows a live run when the streaming job publishes one, replays the recorded stream for any years (the model's test years by default), and
shows each event's history with a trend forecast for {forecast_year}.

Data: [{dataset_repo}](https://huggingface.co/datasets/{dataset_repo}) ·
Model: [{model_repo}](https://huggingface.co/{model_repo})
