"""Hand-written unit tests for score_candidate."""
import unittest
from score import score_candidate


class TestScoreCandidate(unittest.TestCase):
    def test_green_it_sofia(self):
        cand = {
            "trade": "IT software engineer",
            "city": "Sofia",
            "region": "Sofia-city",
            "experience_years": 5,
        }
        color, reason = score_candidate(cand)
        self.assertEqual(color, "green")
        self.assertTrue(len(reason) > 10)

    def test_yellow_construction_burgas(self):
        cand = {
            "trade": "construction worker",
            "city": "Burgas",
            "experience_years": 1,
        }
        color, reason = score_candidate(cand)
        self.assertEqual(color, "yellow")

    def test_red_unrelated(self):
        cand = {
            "trade": "office clerk",
            "city": "Small Village",
            "experience_years": 0,
        }
        color, reason = score_candidate(cand)
        self.assertEqual(color, "red")

    def test_bulgarian_driver_plovdiv(self):
        cand = {
            "trade": "шофьор категория C",
            "city": "Plovdiv",
            "experience_years": 4,
        }
        color, reason = score_candidate(cand)
        self.assertIn(color, ("green", "yellow"))

    def test_healthcare_low_experience(self):
        cand = {
            "trade": "медицинска сестра",
            "city": "Varna",
            "experience_years": 0,
        }
        color, reason = score_candidate(cand)
        self.assertIn(color, ("yellow", "green"))


if __name__ == "__main__":
    unittest.main()
