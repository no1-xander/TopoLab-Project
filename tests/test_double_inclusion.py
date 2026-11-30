import unittest

from topolab.core.set_laws import check_double_inclusion


class DoubleInclusionTests(unittest.TestCase):
    def test_equal_sets_require_both_inclusions(self):
        result = check_double_inclusion({1, 2}, {2, 1})
        self.assertTrue(result.equal)
        self.assertTrue(result.A_subset_B)
        self.assertTrue(result.B_subset_A)
        self.assertEqual(result.A_without_B, frozenset())
        self.assertEqual(result.B_without_A, frozenset())

    def test_unequal_sets_return_counterexample_witnesses(self):
        result = check_double_inclusion({1, 2, 3}, {2, 3, 4})
        self.assertFalse(result.equal)
        self.assertFalse(result.A_subset_B)
        self.assertFalse(result.B_subset_A)
        self.assertEqual(result.A_without_B, frozenset({1}))
        self.assertEqual(result.B_without_A, frozenset({4}))

    def test_one_direction_can_hold_without_equality(self):
        result = check_double_inclusion({1}, {1, 2})
        self.assertTrue(result.A_subset_B)
        self.assertFalse(result.B_subset_A)
        self.assertFalse(result.equal)


if __name__ == "__main__":
    unittest.main()
