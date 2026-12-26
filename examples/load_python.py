#!/usr/bin/env python3
"""Print the 12 months for one destination. Usage: python3 load_python.py [slug]"""
import csv, pathlib, sys
slug = sys.argv[1] if len(sys.argv) > 1 else "bali"
path = pathlib.Path(__file__).parent.parent / "data/worldweatherweb-climate-normals.csv"
rows = [r for r in csv.DictReader(open(path)) if r["slug"] == slug]
if not rows:
    sys.exit(f"unknown slug: {slug}")
best = max(rows, key=lambda r: int(r["comfort_score_1_10"]))
for r in rows:
    print(f"{r['month']:<10} high {r['avg_high_c']}C low {r['avg_low_c']}C "
          f"rain {r['rain_mm']}mm/{r['rain_days']}d score {r['comfort_score_1_10']}/10")
print(f"Best month for {rows[0]['destination']}: {best['month']} ({best['comfort_score_1_10']}/10)")
