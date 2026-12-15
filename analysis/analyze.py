#!/usr/bin/env python3
"""Analysis for Customer Insights Dashboard. Standard library only.

Reads ../data/customer_orders.csv, prints headline insights and writes insights.md
next to this script. The dashboard (../index.html) shows the same numbers.
"""
import csv
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data" / "customer_orders.csv"

def load():
    with open(DATA, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def money(v):
    return f"€{v:,.2f}"


def main():
    rows = load()
    for r in rows:
        r["order_value_eur"] = float(r["order_value_eur"])
    per_cust = Counter(r["customer_id"] for r in rows)
    customers = len(per_cust)
    repeat = sum(1 for v in per_cust.values() if v > 1) / customers * 100
    total = sum(r["order_value_eur"] for r in rows)
    lines = [f"Customers: {customers}  Orders: {len(rows):,}  Revenue: {money(total)}",
             f"Overall repeat purchase rate: {repeat:.1f}%", "", "By segment:"]
    for seg in ["Budget", "Student", "Regular", "Premium"]:
        sr = [r for r in rows if r["segment"] == seg]
        sc = {r["customer_id"] for r in sr}
        srep = sum(1 for c in sc if per_cust[c] > 1) / len(sc) * 100
        rev = sum(r["order_value_eur"] for r in sr)
        lines.append(f"  {seg}: {len(sc)} customers, {len(sr)} orders, revenue {money(rev)}, "
                     f"AOV {money(rev/len(sr))}, repeat {srep:.1f}%")
    out = "\n".join(lines); print(out)
    (HERE / "insights.md").write_text("# Customer insights\n\n```\n" + out + "\n```\n", encoding="utf-8")


if __name__ == "__main__":
    main()
