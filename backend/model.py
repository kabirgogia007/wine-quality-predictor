"""Shared, data-only inference. No deserialization of executable Python objects."""
import json
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent


@cache
def load_model():
    return json.loads((ROOT / "model.json").read_text())


def predict(row, model=None):
    model = model or load_model()
    score = model["bias"]
    for tree in model["trees"]:
        node = tree[0]
        while len(node) > 1:
            column, threshold, left, right = node
            node = tree[left if row[column] <= threshold else right]
        score += node[0]
    return score
