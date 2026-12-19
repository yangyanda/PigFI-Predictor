# CatBoost inference with 53 predictors

## Model and data

The model was fitted with CatBoost 1.2.8 using 198,339 visits from 256 pigs. Inference was checked with CatBoost 1.2.8 and 1.2.10. The example environment uses Python 3.12 and CatBoost 1.2.10. The representative test set contained 49,869 visits from 63 other pigs.

| File | Purpose |
|---|---|
| split01_seed42.cbm | Trained 2,000-tree model for the representative partition |
| model_info.json | Model checksum, feature order and six categorical names |
| feature_dictionary.csv | Definitions, units and time of availability for all 53 inputs |
| make_example.py | Construct 53 predictors for fictional visits with complete histories |
| synthetic_features.csv | 24 synthetic feature rows plus a fictional reference outcome |
| expected_predictions.csv | Reference predictions in grams for the synthetic rows |
| predict.py | Check model and feature order, predict and optionally evaluate |
| partition_metrics.csv | Aggregate visit-level and pig-day metrics for 10 partitions |
| summarize.py | Compute the reported means and sample standard deviations |
| requirements.txt | Direct Python dependencies for the inference example |

## Run from the root of the repository

```bash
python -m pip install -r revision_53/requirements.txt
python revision_53/predict.py
python revision_53/summarize.py
```

A successful self-test prints **PASS: 24 synthetic predictions matched**. The reference predictions were generated with CatBoost 1.2.8. The tolerance is 0.00001 g. You can regenerate the synthetic feature table with `python revision_53/make_example.py`. The synthetic evaluation scores have no biological interpretation.

## Use your own feature table

```bash
python revision_53/predict.py --input visits.csv --output predictions.csv
```

Use a UTF-8 CSV or gzipped CSV with the column names in the feature dictionary. IDs used as categorical inputs are strings. Output rows retain the input order. Choose a new output path. The optional column `feed_intake_g` is used solely for evaluation. It is never passed to the model. Predictions are not clipped.

Prepare individual histories from the same pig's visits that ended before the current visit began. Use the current body weight to normalize the previous intake as specified in the dictionary. Current feeding duration and dispensing information become available at visit completion. Use only observed earlier intake when constructing intake histories. The illustrative generator assumes non-overlapping visits with at least 10 previous records. It does not handle raw station data cleaning, weather matching or farm-specific eligibility rules.

## Scope of reproduction

The self-test verifies inference and metric calculations. The summary script reproduces the aggregate statistics from saved partition results. The trained model and synthetic rows alone cannot reproduce the commercial cohort, all 10 model fits, the 15-method comparison or the independent-farm analyses. The daily metrics refer to sums over retained visits. RMSE and MAE are in grams, and daily_n is the number of pig-days.
