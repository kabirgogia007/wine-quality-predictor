"""Train on the two UCI Wine Quality tables. Export numeric trees for Python and JS."""
import hashlib
import io
import json
import sys
import urllib.request
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error
from sklearn.model_selection import GroupShuffleSplit
from threadpoolctl import threadpool_limits

from model import ROOT, predict
from generate_report import generate_report

URL = "https://archive.ics.uci.edu/static/public/186/wine+quality.zip"
SHA256 = "3ed56667f4b828242bd732d7d1dd7f2861e54432239d7fa63877014cbb0304d4"


def dataset(path=None):
    raw = Path(path).read_bytes() if path else urllib.request.urlopen(URL, timeout=60).read()
    if hashlib.sha256(raw).hexdigest() != SHA256:
        raise ValueError("Unexpected UCI archive. Check the source before retraining.")
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        data = pd.concat([pd.read_csv(archive.open(f"winequality-{color}.csv"), sep=";")
                          for color in ("red", "white")], ignore_index=True)
    data.columns = data.columns.str.replace(" ", "_")
    return data


def train(path=None):
    data = dataset(path)
    y = data.pop("quality")
    names = list(data.columns)
    x = data.to_numpy()
    # Keep identical chemical profiles together to avoid train/test leakage.
    groups = data.groupby(names).ngroup()
    split = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
    train_ids, test = next(split.split(x, y, groups))
    estimator = HistGradientBoostingRegressor(max_iter=120, max_leaf_nodes=18,
        learning_rate=0.07, l2_regularization=1, early_stopping=False, random_state=42)
    with threadpool_limits(limits=1):
        estimator.fit(x[train_ids], y.iloc[train_ids])
        expected = estimator.predict(x)

    # sklearn stores learning-rate-adjusted leaf values. Check every exported score.
    trees = []
    for (tree,) in estimator._predictors:
        trees.append([[float(n["value"])] if n["is_leaf"] else [
            int(n["feature_idx"]), float(n["num_threshold"]), int(n["left"]), int(n["right"])
        ] for n in tree.nodes])
    model = dict(bias=float(estimator._baseline_prediction.item()), trees=trees, features=names,
                 minimum=x.min(axis=0).tolist(), maximum=x.max(axis=0).tolist(),
                 median=np.median(x[train_ids], axis=0).tolist(),
                 samples=[x[i].tolist() for i in (0, 1599, 7, 1605)])
    scores = np.array([predict(row, model) for row in x])
    np.testing.assert_allclose(scores, expected, rtol=0, atol=1e-10)
    truth = y.iloc[test]
    metrics = dict(rmse=root_mean_squared_error(truth, scores[test]),
                   mae=mean_absolute_error(truth, scores[test]), r2=r2_score(truth, scores[test]),
                   train=len(train_ids), test=len(test),
                   baseline_mae=mean_absolute_error(truth, np.full(len(test), y.iloc[train_ids].median())))
    model["sample_scores"] = [predict(row, model) for row in model["samples"]]
    for name, value in [("model", model), ("feature_names", names), ("metrics", metrics)]:
        (ROOT / (name + ".json")).write_text(json.dumps(value, allow_nan=False) + "\n")
    generate_report()
    print(metrics)


if __name__ == "__main__":
    train(sys.argv[1] if len(sys.argv) > 1 else None)
