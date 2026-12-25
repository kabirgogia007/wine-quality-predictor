import unittest
from fastapi.testclient import TestClient
from server import app
from model import load_model


class Predictions(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)
        self.model = load_model()
        self.row = dict(zip(self.model["features"], self.model["samples"][0]))

    def test_order(self):
        r = self.client.post("/predict", json={"features": dict(reversed(self.row.items()))})
        self.assertEqual(r.json()["score"], round(self.model["sample_scores"][0], 1))

    def test_bad_request(self):
        for features in [{}, {**self.row, "pH": 20}, {**self.row, "extra": 0},
                         {**self.row, "free_sulfur_dioxide": 50}]:
            self.assertEqual(self.client.post("/predict", json={"features": features}).status_code, 422)

    def test_report(self):
        report = self.client.get("/report").json()["content"]
        for key in ["r2", "mae", "rmse"]:
            self.assertIn(format(self.client.get("/metrics").json()[key], ".4f"), report)
