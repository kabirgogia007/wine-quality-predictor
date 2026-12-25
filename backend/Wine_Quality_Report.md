# Wine quality model

## Test results

The histogram gradient boosting regressor (HistGradientBoostingRegressor) estimates a sensory score on a scale of 0 to 10. The training set has 5,166 samples and the test set has 1,331. Identical feature profiles stay together in one split.

- Mean absolute error (MAE) **0.5346** points
- Root mean squared error (RMSE) **0.6830** points
- R² **0.3870**
- Median baseline MAE **0.6326** points

## Inputs

fixed acidity, volatile acidity, citric acid, residual sugar, chlorides, free sulfur dioxide, total sulfur dioxide, density, pH, sulphates, alcohol.

## Interpretation

These estimates describe patterns in Portuguese Vinho Verde samples. They do not measure flavor, safety or suitability for aging. Changing one feature at a time shows model sensitivity. It cannot establish causation.

## Data credit

P. Cortez, A. Cerdeira, F. Almeida, T. Matos and J. Reis (2009). [Wine Quality](https://doi.org/10.24432/C56S3T), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Combined red and white tables, standardized column names and trained a regression model.

![Distributions](eda_histograms.png)

![Correlations](eda_correlation.png)

![Quality scores](eda_quality_dist.png)
