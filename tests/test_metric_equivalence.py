import unittest

from topolab.core.metric_equivalence import (
    check_l1_linf_inequalities,
    d1_distance,
    dinf_distance,
    l1_linf_ball_inclusion,
    l1_linf_metric_equivalence,
)


class L1LInfinityMetricTests(unittest.TestCase):
    def test_distances_for_a_two_dimensional_example(self):
        x = (1, -2)
        y = (4, 2)
        self.assertEqual(d1_distance(x, y), 7)
        self.assertEqual(dinf_distance(x, y), 4)

    def test_inequalities_hold_for_vectors_in_several_dimensions(self):
        examples = (
            ((0, 0), (3, -4)),
            ((1, 2, 3), (4, 0, -2)),
            ((0, 0, 0, 0), (2, -1, 5, 3)),
        )
        for first, second in examples:
            with self.subTest(dimension=len(first)):
                result = check_l1_linf_inequalities(first, second)
                self.assertTrue(result.lower_bound_holds)
                self.assertTrue(result.upper_bound_holds)
                self.assertGreaterEqual(result.d1, result.dinf)
                self.assertLessEqual(result.d1, len(first) * result.dinf)

    def test_equal_vectors_have_zero_distance(self):
        self.assertEqual(d1_distance((2, 3, 4), (2, 3, 4)), 0)
        self.assertEqual(dinf_distance((2, 3, 4), (2, 3, 4)), 0)

    def test_rejects_mismatched_or_empty_vectors(self):
        with self.assertRaises(ValueError):
            d1_distance((1, 2), (1,))
        with self.assertRaises(ValueError):
            dinf_distance((), ())

    def test_rejects_nonfinite_and_nonreal_coordinates(self):
        with self.assertRaises(ValueError):
            d1_distance((1, float("inf")), (0, 0))
        with self.assertRaises(ValueError):
            dinf_distance((1, "x"), (0, 0))

    def test_ball_inclusion_radii_match_the_proof(self):
        result = l1_linf_ball_inclusion(3, 6)
        self.assertEqual(result.inner_linf_radius, 2)
        self.assertEqual(result.outer_radius, 6)
        self.assertIn("B∞", result.statement)

    def test_ball_inclusion_rejects_invalid_parameters(self):
        with self.assertRaises(ValueError):
            l1_linf_ball_inclusion(0, 1)
        with self.assertRaises(ValueError):
            l1_linf_ball_inclusion(2, 0)

    def test_symbolic_theorem_contains_topology_and_sequence_consequences(self):
        theorem = l1_linf_metric_equivalence(4)
        self.assertTrue(theorem.same_topology)
        self.assertTrue(theorem.same_convergent_sequences)
        self.assertIn("4", theorem.upper_inequality)
        self.assertGreaterEqual(len(theorem.proof_steps), 6)

    def test_symbolic_theorem_rejects_invalid_dimension(self):
        with self.assertRaises(ValueError):
            l1_linf_metric_equivalence(-2)


if __name__ == "__main__":
    unittest.main()
