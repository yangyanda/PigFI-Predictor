# Single-visit feed intake prediction in pigs

This repository provides the trained CatBoost model, official train/test feature tables, and prediction scripts for single-visit feed intake prediction in pigs.

## Model performance

The final CatBoost model was evaluated on an independent pig-level test set.

| Metric | Test value |
|---|---:|
| R² | 0.9038 |
| RMSE | 53.05 g |
| MAE | 33.75 g |
| Test events | 49,869 |
| Test pigs | 63 |

The train/test split was performed at the pig level to avoid information leakage.

## Repository structure

```text
.
├── model/
│   ├── final_catboost_model.cbm
│   ├── feature_list.json
│   ├── categorical_features.json
│   ├── final_model_metadata.json
│   └── final_model_metrics.json
├── data/
│   ├── train_features.csv
│   ├── test_features.csv
│   ├── test_predictions.csv
│   ├── train_pigs.txt
│   └── test_pigs.txt
├── scripts/
│   ├── predict_from_features.py
│   └── evaluate_predictions.py
├── requirements.txt
├── README_core.md
└── MANIFEST.csv
