import unittest

from topolab.core.finite_spaces import FiniteTopologicalSpace
from topolab.core.metric_theorems import (
    discrete_space_separability,
    finite_separability_check,
    is_dense_subset,
    uniform_continuity_check,
)
from topolab.core.metrics import FiniteMetricSpace


def line_metric(points):
    return FiniteMetricSpace(
        points,
        {
            (x, y): abs(x - y)
            for x in points for y in points
        },
    )


class FiniteUniformContinuityTests(unittest.TestCase):
    def setUp(self):
        self.domain = FiniteMetricSpace(
            {"a", "b", "c"},
            {
                ("a", "a"): 0, ("a", "b"): 1, ("a", "c"): 2,
                ("b", "a"): 1, ("b", "b"): 0, ("b", "c"): 3,
                ("c", "a"): 2, ("c", "b"): 3, ("c", "c"): 0,
            },
        )
        self.codomain = FiniteMetricSpace(
            {0, 1},
            {(x, y): (0 if x == y else 1) for x in {0, 1} for y in {0, 1}},
        )
        self.mapping = {"a": 0, "b": 0, "c": 1}

    def test_course_finite_example_has_a_global_delta_witness(self):
        result = uniform_continuity_check(
            self.domain, self.codomain, self.mapping, epsilon=0.5
        )
        self.assertTrue(result.holds_for_epsilon)
        self.assertEqual(result.delta, 2)
        self.assertFalse(result.violations)

    def test_if_no_image_pair_is_bad_any_positive_delta_works(self):
        result = uniform_continuity_check(
            self.domain, self.codomain, self.mapping, epsilon=2
        )
        self.assertTrue(result.holds_for_epsilon)
        self.assertEqual(result.delta, 1.0)
        self.assertFalse(result.bad_pairs_excluded_by_delta)

    def test_rejects_incomplete_map_and_invalid_epsilon(self):
        with self.assertRaises(ValueError):
            uniform_continuity_check(
                self.domain, self.codomain, {"a": 0}, 0.5
            )
        with self.assertRaises(ValueError):
            uniform_continuity_check(
                self.domain, self.codomain, self.mapping, 0
            )

    def test_every_finite_metric_map_is_uniformly_continuous_for_many_epsilons(self):
        for epsilon in (0.01, 0.5, 1, 2, 10):
            with self.subTest(epsilon=epsilon):
                self.assertTrue(
                    uniform_continuity_check(
                        self.domain, self.codomain, self.mapping, epsilon
                    ).holds_for_epsilon
                )


class SeparabilityTests(unittest.TestCase):
    def test_source_finite_separable_example_has_singleton_dense_set(self):
        space = FiniteTopologicalSpace(
            {"a", "b", "c"}, [set(), {"a"}, {"a", "b", "c"}]
        )
        result = finite_separability_check(space)
        self.assertEqual(result.dense_subset, {"a"})
        self.assertEqual(result.closure_of_dense_subset, space.universe)
        self.assertTrue(result.is_countable)
        self.assertTrue(result.is_separable)
        self.assertTrue(is_dense_subset(space, {"a"}))

    def test_discrete_finite_space_needs_the_whole_space_to_be_dense(self):
        space = FiniteTopologicalSpace(
            {"a", "b"}, [set(), {"a"}, {"b"}, {"a", "b"}]
        )
        result = finite_separability_check(space)
        self.assertEqual(result.dense_subset, space.universe)

    def test_countable_discrete_space_is_separable(self):
        result = discrete_space_separability(True)
        self.assertTrue(result.dense_subset_must_be_whole_space)
        self.assertTrue(result.is_separable)

    def test_uncountable_discrete_space_is_not_separable(self):
        result = discrete_space_separability(False)
        self.assertTrue(result.dense_subset_must_be_whole_space)
        self.assertFalse(result.is_separable)


if __name__ == "__main__":
    unittest.main()
