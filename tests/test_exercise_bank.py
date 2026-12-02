import unittest

from topolab.data.exercise_bank import EXERCISES, get_exercises
from topolab.data.quiz_bank import get_quiz


class ExerciseBankTests(unittest.TestCase):
    def test_all_source_exercises_are_present(self):
        self.assertEqual(len(EXERCISES), 32)
        self.assertEqual(len(get_exercises("N1")), 10)
        self.assertEqual(len(get_exercises("N2")), 4)
        self.assertEqual(len(get_exercises("N3")), 3)
        self.assertEqual(len(get_exercises("CH2")), 5)
        self.assertEqual(len(get_exercises("CH3")), 10)

    def test_every_exercise_part_has_solution_and_keyed_quiz(self):
        for exercise in EXERCISES:
            with self.subTest(exercise=exercise["id"]):
                self.assertTrue(exercise["parts"])
                self.assertEqual(len(exercise["parts"]), len(exercise["solutions"]))
                for part_index in range(len(exercise["parts"])):
                    quiz = get_quiz(exercise["id"], part_index)
                    self.assertIn("question", quiz)
                    self.assertEqual(len(quiz["options"]), 4)
                    self.assertIn(quiz["answer"], range(4))

    def test_invalid_sheet_is_rejected(self):
        with self.assertRaises(ValueError):
            get_exercises("N4")


if __name__ == "__main__":
    unittest.main()
