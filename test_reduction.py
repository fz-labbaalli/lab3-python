import unittest

from mini_reduction import appliquer_remises

SCENARIOS = [
    (80, False, 0, 0, 80),
    (80, True, 0, 8, 72),
    (80, False, 5, 12, 68),
    (150, False, 0, 5, 145),
    (150, True, 5, 42.5, 107.5),
    (100, False, 4, 0, 100),
    (101, False, 0, 5, 96),
]


class ScenariosTest(unittest.TestCase):
    def test_scenarios(self):
        for prix, etudiant, annees, remise, net in SCENARIOS:
            with self.subTest(prix=prix, etudiant=etudiant, annees=annees):
                cumul, reste = appliquer_remises(prix, etudiant, annees)
                self.assertAlmostEqual(cumul, remise)
                self.assertAlmostEqual(reste, net)


if __name__ == "__main__":
    unittest.main()
