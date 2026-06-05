#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import json
import argparse
import numpy as np
import pandas as pd
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--true-col", default="feed_intake_g")
    parser.add_argument("--pred-col", default="predicted_feed_intake_g")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    df = pd.read_csv(args.input)

    y_true = df[args.true_col].values
    y_pred = df[args.pred_col].values

    residual = y_true - y_pred
    abs_error = np.abs(residual)

    metrics = {
        "n": int(len(df)),
        "R2": float(r2_score(y_true, y_pred)),
        "RMSE": float(np.sqrt(mean_squared_error(y_true, y_pred))),
        "MAE": float(mean_absolute_error(y_true, y_pred)),
        "MedAE": float(np.median(abs_error)),
        "bias_pred_minus_true": float(np.mean(y_pred - y_true)),
        "q50_abs_error": float(np.quantile(abs_error, 0.50)),
        "q75_abs_error": float(np.quantile(abs_error, 0.75)),
        "q90_abs_error": float(np.quantile(abs_error, 0.90)),
        "q95_abs_error": float(np.quantile(abs_error, 0.95)),
        "within_20g_percent": float(np.mean(abs_error <= 20) * 100),
        "within_50g_percent": float(np.mean(abs_error <= 50) * 100),
        "within_100g_percent": float(np.mean(abs_error <= 100) * 100),
    }

    os.makedirs(os.path.dirname(args.output), exist_ok=True)

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2, ensure_ascii=False)

    print(json.dumps(metrics, indent=2, ensure_ascii=False))
    print("Saved:", args.output)


if __name__ == "__main__":
    main()
