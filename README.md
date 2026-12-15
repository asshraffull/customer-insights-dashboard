# Customer Insights Dashboard

Customer segmentation analysis: segment sizes, average order value and repeat purchase rate per segment, with a dashboard comparing the four segments.

> **Data note:** the dataset in `data/` is **synthetic/sample data** generated for
> portfolio purposes. It does not describe any real business or person.

## Dataset

`data/customer_orders.csv` — 613 synthetic orders from 260 customers with segment, region, date, items, order value and channel.

## Key insights (from `analysis/analyze.py`)

- 260 customers placed 613 orders worth €20,886.91; overall repeat purchase rate is 61.9%.
- Premium customers drive the most revenue (€8,969.89).
- Premium customers are only 37 people but average €88.81 per order with a 76% repeat rate.
- Budget AOV is €14.12 vs Premium €88.81 — a 6.3× gap worth targeting with loyalty offers.

## How to run

Open `index.html` in a browser — the dashboard is plain HTML/CSS/JS with canvas
charts and no external dependencies, so it works offline.

Run the analysis (Python 3, standard library only):

```sh
python3 analysis/analyze.py
```

It reads the CSV in `data/`, prints the headline numbers, and writes
`analysis/insights.md`. The dashboard shows the same computed values.

## Structure

- `index.html`, `style.css`, `script.js` — dashboard
- `data/` — synthetic CSV dataset
- `analysis/analyze.py` — analysis script (standard library only)

Author: MD Ashraful Islam Anik
