import unittest

from topolab.core.set_laws import available_set_laws, check_set_law


class ChapterOneSetLawsTests(unittest.TestCase):
    def setUp(self):
        self.universe = {1, 2, 3, 4, 5}
        self.a = {1, 2}
        self.b = {2, 3}
        self.c = {3, 4}

    def test_every_registered_course_law_is_checked(self):
        self.assertEqual(len(available_set_laws()), 17)
        for law in available_set_laws():
            with self.subTest(law=law):
                result = check_set_law(
                    law, self.universe, self.a, self.b, self.c
                )
                self.assertTrue(result.holds)
                self.assertFalse(result.left_only)
                self.assertFalse(result.right_only)

    def test_de_morgan_laws(self):
        for law in ("de_morgan_union", "de_morgan_intersection"):
            with self.subTest(law=law):
                self.assertTrue(
                    check_set_law(law, self.universe, self.a, self.b).holds
                )

    def test_result_contains_exact_difference_witnesses(self):
        result = check_set_law("union_universe", self.universe, self.a)
        self.assertEqual(result.left, frozenset(self.universe))
        self.assertEqual(result.right, frozenset(self.universe))
        self.assertEqual(result.left_only, frozenset())
        self.assertEqual(result.right_only, frozenset())

    def test_rejects_a_set_outside_the_ambient_universe(self):
        with self.assertRaises(ValueError):
            check_set_law("union_empty", self.universe, {99})

    def test_rejects_unknown_law(self):
        with self.assertRaises(ValueError):
            check_set_law("made_up_law", self.universe)


if __name__ == "__main__":
    unittest.main()
