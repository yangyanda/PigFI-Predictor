"""Run the frozen single-visit model on an engineered input table.
The default self-test uses only synthetic observations. No network calls.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from catboost import CatBoostRegressor

ROOT = Path(__file__).resolve().parent


def load():
    meta = json.loads((ROOT / "model_info.json").read_text(encoding="utf-8"))
    path = ROOT / "split01_seed42.cbm"
    if hashlib.sha256(path.read_bytes()).hexdigest() != meta["sha256"]:
        raise ValueError("Unexpected model checksum. Check the downloaded binary.")
    model = CatBoostRegressor().load_model(str(path))
    cols = meta["features"]
    cat = meta["categorical_features"]
    if (len(cols) != 53 or cols != model.feature_names_ or model.tree_count_ != 2000
            or [cols[i] for i in model.get_cat_feature_indices()] != cat):
        raise ValueError("Model and input schema do not match.")
    return model, cols, cat


def metrics(y, pred):
    err = pred - y
    total = ((y - y.mean()) ** 2).sum()
    return {"R2": float(1 - (err ** 2).sum() / total) if total > 0 else None,
            "RMSE_g": float(np.sqrt(np.mean(err ** 2))),
            "MAE_g": float(np.mean(np.abs(err)))}


def predict(path):
    model, cols, cat = load()
    data = pd.read_csv(path, dtype={c: str for c in cat}, keep_default_na=False, low_memory=False)
    absent = sorted(set(cols) - set(data))
    if absent or data.empty:
        raise ValueError(f"Empty input or missing features: {absent}")
    # Restrict input to ordered predictors. Never pass the reference outcome.
    x = data.loc[:, cols].copy()
    for c in cols:
        if c in cat:
            x[c] = x[c].replace("", "missing").astype(str)
        else:
            x[c] = pd.to_numeric(x[c].replace("", np.nan), errors="raise")
    pred = model.predict(x, thread_count=1)
    if not np.isfinite(pred).all():
        raise ValueError("Non-finite prediction.")
    return data, pred


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", type=Path, help="CSV or CSV.gz containing the 53 engineered predictors")
    ap.add_argument("--output", type=Path, help="Optional new CSV for predictions in input order")
    args = ap.parse_args()
    demo = args.input is None
    df, pred = predict(args.input or ROOT / "synthetic_features.csv")
    if demo:
        expected = pd.read_csv(ROOT / "expected_predictions.csv").prediction_g
        np.testing.assert_allclose(pred, expected.to_numpy(), atol=1e-5, rtol=0)
        print(f"PASS: {len(pred)} synthetic predictions matched. Model checksum and 53 features verified.")
    if "feed_intake_g" in df:
        y = pd.to_numeric(df["feed_intake_g"], errors="raise").to_numpy(float)
        if not np.isfinite(y).all():
            raise ValueError("The optional reference column must be complete.")
        print("Synthetic demonstration only" if demo else f"Visits: {len(pred)}")
        print(json.dumps(metrics(y, pred), indent=2))
    if args.output:
        pd.DataFrame({"prediction_g": pred}).to_csv(args.output, index=False, mode="x")
    elif not demo:
        print("First five predictions (g):", pred[:5])


if __name__ == "__main__":
    main()
