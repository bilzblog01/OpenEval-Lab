import unittest

from src.score_calculator import calculate_average, get_assessment


class TestScoreCalculator(unittest.TestCase):

    def test_calculate_average(self):
        scores = {
            "Accuracy": 5,
            "Relevance": 4,
            "Clarity": 5
        }
        self.assertAlmostEqual(calculate_average(scores), 4.67, places=2)

    def test_na_is_excluded(self):
        scores = {
            "Accuracy": 5,
            "Relevance": None,
            "Clarity": 3
        }
        self.assertEqual(calculate_average(scores), 4.0)

    def test_all_na_scores(self):
        scores = {
            "Accuracy": None,
            "Relevance": None
        }
        self.assertIsNone(calculate_average(scores))

    def test_excellent_assessment(self):
        self.assertEqual(get_assessment(4.8), "Excellent")

    def test_good_assessment(self):
        self.assertEqual(get_assessment(4.0), "Good")


if __name__ == "__main__":
    unittest.main()