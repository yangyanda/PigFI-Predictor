"""Recalculate the cross-partition summary from aggregate results, without fitting."""
from pathlib import Path
from statistics import mean, stdev
import csv

with Path(__file__).with_name("partition_metrics.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
if sorted(int(r["split_id"]) for r in rows) != list(range(1, 11)):
    raise ValueError("Expected exactly 10 distinct partitions.")
print("CatBoost: mean ± sample SD across 10 pig-level partitions")
for key in ("R2", "RMSE", "MAE", "daily_R2", "daily_RMSE", "daily_MAE"):
    values = [float(r[key]) for r in rows]
    decimals = 3 if key.endswith("R2") else 2
    unit = "" if key.endswith("R2") else " g"
    print(f"{key}: {mean(values):.{decimals}f} ± {stdev(values):.{decimals}f}{unit}")
