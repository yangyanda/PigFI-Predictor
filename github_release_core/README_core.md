# GitHub release core files

This folder contains the core files required to release the single-visit feed intake prediction model.

## Contents

model/final_catboost_model.cbm
- Final CatBoost model.

model/feature_list.json
- Input feature names used by the model.

model/categorical_features.json
- Categorical input features.

model/final_model_metadata.json
- Model training metadata.

model/final_model_metrics.json
- Train and test performance metrics.

data/train_features.csv
- Official training feature table.

data/test_features.csv
- Official test feature table.

data/test_predictions.csv
- Test set predictions and errors.

data/train_pigs.txt
- Pig IDs assigned to the training set.

data/test_pigs.txt
- Pig IDs assigned to the test set.

## Official split

Pig-level split seed: 42
Test ratio: 0.2

Train events: 198339
Test events: 49869
Train pigs: 256
Test pigs: 63

## Test performance

R2: 0.903813
RMSE: 53.0533 g
MAE: 33.7486 g
