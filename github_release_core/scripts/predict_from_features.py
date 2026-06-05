#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import json
import argparse
import pandas as pd
from catboost import CatBoostRegressor


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Prepared feature CSV, e.g. data/test_features.csv")
    parser.add_argument("--model", default="model/final_catboost_model.cbm")
    parser.add_argument("--features", default="model/feature_list.json")
    parser.add_argument("--categorical", default="model/categorical_features.json")
    parser.add_argument("--output", required=True, help="Output prediction CSV")
    args = parser.parse_args()

    df = pd.read_csv(args.input)

    with open(args.features, "r", encoding="utf-8") as f:
        feature_cols = json.load(f)

    with open(args.categorical, "r", encoding="utf-8") as f:
        cat_cols = json.load(f)

    missing = [c for c in feature_cols if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required feature columns: {missing}")

    X = df[feature_cols].copy()

    for c in cat_cols:
        if c in X.columns:
            X[c] = X[c].astype(str).fillna("missing")

    model = CatBoostRegressor()
    model.load_model(args.model)

    pred = model.predict(X)

    out = df.copy()
    out["predicted_feed_intake_g"] = pred

    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    out.to_csv(args.output, index=False)

    print("Saved:", args.output)
    print("Rows:", len(out))


if __name__ == "__main__":
    main()
