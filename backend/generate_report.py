import json
from model import ROOT


def generate_report():
    m = json.loads((ROOT / "metrics.json").read_text())
    features = json.loads((ROOT / "feature_names.json").read_text())
    body = f"""# Wine quality model

## Test results

The histogram gradient boosting regressor (HistGradientBoostingRegressor) estimates a sensory score on a scale of 0 to 10. The training set has {m['train']:,} samples and the test set has {m['test']:,}. Identical feature profiles stay together in one split.

- Mean absolute error (MAE) **{m['mae']:.4f}** points
- Root mean squared error (RMSE) **{m['rmse']:.4f}** points
- R² **{m['r2']:.4f}**
- Median baseline MAE **{m['baseline_mae']:.4f}** points

## Inputs

{', '.join(f.replace('_', ' ') for f in features)}.

## Interpretation

These estimates describe patterns in Portuguese Vinho Verde samples. They do not measure flavor, safety or suitability for aging. Changing one feature at a time shows model sensitivity. It cannot establish causation.

## Data credit

P. Cortez, A. Cerdeira, F. Almeida, T. Matos and J. Reis (2009). [Wine Quality](https://doi.org/10.24432/C56S3T), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Combined red and white tables, standardized column names and trained a regression model.
"""
    for name, title in [('histograms','Distributions'), ('correlation','Correlations'), ('quality_dist','Quality scores')]:
        body += f"\n![{title}](eda_{name}.png)\n"
    (ROOT / "Wine_Quality_Report.md").write_text(body, encoding="utf-8")


if __name__ == "__main__":
    generate_report()
