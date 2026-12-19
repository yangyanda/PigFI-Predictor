# Single-visit feed intake prediction in pigs

**Current model — [53-predictor revision](revision_53/README.md)**

Deciphering Swine Feeding Behavior: An Interpretable Machine Learning Framework for Single-Visit Feed Intake Prediction

Use the files in [revision_53](revision_53/) together. Files from the earlier analysis outside this directory are legacy materials. Do not combine their model, features or predictions with this revision.

## Quick start

From the repository root, in a fresh Python 3.12 environment:

```bash
python -m pip install -r revision_53/requirements.txt
python revision_53/predict.py
python revision_53/summarize.py
```

The first script tests the saved model on 24 synthetic examples. The second recalculates the mean and sample standard deviation from the reported split-level metrics.

## Published model files and evaluation scope

The saved CatBoost model is from the representative partition (split 1, seed 42). It estimates intake in grams at the end of a feeder visit. It uses previously measured intake and body weight. It is distinct from the reduced-input, cold-start and cross-farm models.

| Evaluation | R² | RMSE (g) | MAE (g) |
|---|---:|---:|---:|
| Representative test partition, 49,869 visits | 0.901 | 53.90 | 34.31 |
| Mean ± SD across 10 pig-level partitions | 0.892 ± 0.007 | 55.40 ± 2.10 | 36.05 ± 1.59 |

The figures above are based on commercial farm records. The synthetic inputs demonstrate prediction and metric calculation only. Repeating the full training and validation analyses requires access to the restricted source data. Contact the corresponding author for access, subject to permission from the data provider.
