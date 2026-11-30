import unittest

from topolab.core.norm_equivalence import (
    d1_d_infinity_distances,
    d1_d_infinity_equivalence_proof,
)


class D1DInfinityEquivalenceTests(unittest.TestCase):
    def test_coordinate_inequalities_hold_for_course_vectors(self):
        result = d1_d_infinity_distances((1, -2, 4), (3, 1, 0))
        self.assertEqual(result.dimension, 3)
        self.assertEqual(result.d1, 9)
        self.assertEqual(result.d_infinity, 4)
        self.assertTrue(result.lower_bound_holds)
        self.assertTrue(result.upper_bound_holds)

    def test_inequalities_hold_for_equal_vectors(self):
        result = d1_d_infinity_distances((2.5, -1), (2.5, -1))
        self.assertEqual(result.d1, 0)
        self.assertEqual(result.d_infinity, 0)
        self.assertTrue(result.lower_bound_holds)
        self.assertTrue(result.upper_bound_holds)

    def test_rejects_mismatched_empty_and_nonreal_vectors(self):
        with self.assertRaises(ValueError):
            d1_d_infinity_distances((1, 2), (1,))
        with self.assertRaises(ValueError):
            d1_d_infinity_distances((), ())
        with self.assertRaises(ValueError):
            d1_d_infinity_distances((1, float("inf")), (0, 0))
        with self.assertRaises(ValueError):
            d1_d_infinity_distances((1, 2j), (0, 0))

    def test_equivalence_proof_has_correct_ball_inclusions(self):
        proof = d1_d_infinity_equivalence_proof(3)
        self.assertEqual(proof.inequalities[0], "d∞(x,y) ≤ d₁(x,y)")
        self.assertEqual(proof.inequalities[1], "d₁(x,y) ≤ 3·d∞(x,y)")
        self.assertIn("ε/3", proof.ball_inclusions[1])
        self.assertIn("exactly when", proof.sequence_convergence_equivalence)

    def test_proof_rejects_nonpositive_dimension(self):
        with self.assertRaises(ValueError):
            d1_d_infinity_equivalence_proof(0)


if __name__ == "__main__":
    unittest.main()
