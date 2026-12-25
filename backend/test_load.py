import unittest
from model import load_model, predict


class PortableModel(unittest.TestCase):
    def test_samples(self):
        m = load_model()
        self.assertIs(m, load_model())
        for row, target in zip(m["samples"], m["sample_scores"]):
            self.assertAlmostEqual(predict(row), target)
