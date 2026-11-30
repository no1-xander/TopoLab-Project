import unittest

from topolab.core.compactness import (
    closed_subset_compact_in_compact_space,
    compactness_preserved_by_homeomorphism,
    continuous_image_compactness_check,
    finite_intersection_is_compact,
    finite_local_compactness_check,
)
from topolab.core.finite_spaces import FiniteTopologicalSpace


class CompactnessPreservationTests(unittest.TestCase):
    def setUp(self):
        self.discrete = FiniteTopologicalSpace(
            {"a", "b", "c"},
            [
                set(), {"a"}, {"b"}, {"c"}, {"a", "b"}, {"a", "c"},
                {"b", "c"}, {"a", "b", "c"},
            ],
        )

    def test_continuous_image_is_open_cover_compact_even_if_target_not_hausdorff(self):
        target = FiniteTopologicalSpace({0, 1}, [set(), {0, 1}])
        result = continuous_image_compactness_check(
            self.discrete, target, {"a": 0, "b": 1, "c": 1}, {"a", "b"}
        )
        self.assertTrue(result.is_continuous)
        self.assertEqual(result.image, {0, 1})
        self.assertTrue(result.image_open_cover_compact)
        self.assertFalse(result.target_is_hausdorff)
        self.assertFalse(result.image_is_compact)

    def test_image_subspace_can_be_compact_in_non_hausdorff_codomain(self):
        target = FiniteTopologicalSpace({0, 1}, [set(), {0, 1}])
        result = continuous_image_compactness_check(
            self.discrete, target, {"a": 0, "b": 1, "c": 1}, {"a"}
        )
        self.assertFalse(result.target_is_hausdorff)
        self.assertEqual(result.image, {0})
        self.assertTrue(result.image_open_cover_compact)
        self.assertTrue(result.image_is_compact)

    def test_continuous_image_is_compact_when_target_is_hausdorff(self):
        target = FiniteTopologicalSpace(
            {0, 1}, [set(), {0}, {1}, {0, 1}]
        )
        result = continuous_image_compactness_check(
            FiniteTopologicalSpace({"a", "b"}, [set(), {"a"}, {"b"}, {"a", "b"}]),
            target, {"a": 0, "b": 1}
        )
        self.assertTrue(result.image_open_cover_compact)
        self.assertTrue(result.target_is_hausdorff)
        self.assertTrue(result.image_is_compact)

    def test_continuous_image_rejects_discontinuous_map(self):
        target = FiniteTopologicalSpace(
            {0, 1}, [set(), {0}, {1}, {0, 1}]
        )
        with self.assertRaises(ValueError):
            continuous_image_compactness_check(
                FiniteTopologicalSpace({"a", "b"}, [set(), {"a", "b"}]),
                target, {"a": 0, "b": 1}
            )

    def test_finite_intersection_of_compact_subsets(self):
        result = finite_intersection_is_compact(
            self.discrete, [{"a", "b"}, {"b", "c"}]
        )
        self.assertEqual(result, {"b"})

    def test_empty_intersection_is_rejected_by_nonempty_hypothesis(self):
        with self.assertRaises(ValueError):
            finite_intersection_is_compact(
                self.discrete, [{"a"}, {"b"}]
            )

    def test_homeomorphism_preserves_compactness(self):
        space = FiniteTopologicalSpace({"a", "b"}, [set(), {"a"}, {"b"}, {"a", "b"}])
        self.assertEqual(
            compactness_preserved_by_homeomorphism(
                space, space, {"a": "a", "b": "b"}
            ),
            (True, True),
        )

    def test_closed_subset_of_compact_space_is_compact(self):
        self.assertTrue(
            closed_subset_compact_in_compact_space(self.discrete, {"a", "b"})
        )


class FiniteLocalCompactnessTests(unittest.TestCase):
    def test_finite_discrete_space_is_locally_compact(self):
        space = FiniteTopologicalSpace(
            {"a", "b"}, [set(), {"a"}, {"b"}, {"a", "b"}]
        )
        result = finite_local_compactness_check(space)
        self.assertTrue(result.is_locally_compact)
        self.assertFalse(result.points_without_witnesses)
        self.assertEqual(len(result.witnesses), 2)

    def test_two_point_indiscrete_space_is_not_locally_compact(self):
        space = FiniteTopologicalSpace({"a", "b"}, [set(), {"a", "b"}])
        result = finite_local_compactness_check(space)
        self.assertFalse(result.is_locally_compact)
        self.assertEqual(result.points_without_witnesses, {"a", "b"})


if __name__ == "__main__":
    unittest.main()
