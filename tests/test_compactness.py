import unittest

from topolab.core.compactness import (
    compact_subset_is_closed,
    finite_intersection_property,
    finite_union_is_compact,
    is_compact,
    is_compact_subspace,
    is_open_cover,
    is_open_cover_compact,
    subspace,
)
from topolab.core.finite_spaces import FiniteTopologicalSpace


class CompactnessTests(unittest.TestCase):
    def setUp(self):
        self.discrete = FiniteTopologicalSpace(
            {"a", "b", "c"},
            [set(), {"a"}, {"b"}, {"c"}, {"a", "b"}, {"a", "c"},
             {"b", "c"}, {"a", "b", "c"}],
        )
        self.indiscrete = FiniteTopologicalSpace(
            {"a", "b"}, [set(), {"a", "b"}]
        )

    def test_finite_space_is_open_cover_compact(self):
        self.assertTrue(is_open_cover_compact(self.indiscrete))

    def test_compact_requires_hausdorff(self):
        self.assertTrue(is_compact(self.discrete))
        self.assertFalse(is_compact(self.indiscrete))
        self.assertTrue(is_open_cover_compact(self.indiscrete))

    def test_open_cover_validation(self):
        self.assertTrue(is_open_cover(
            self.discrete, [{"a"}, {"b"}, {"c"}]
        ))
        self.assertFalse(is_open_cover(
            self.discrete, [{"a"}, {"b"}]
        ))
        self.assertFalse(is_open_cover(
            self.discrete, [{"a"}, {"b"}, {"c"}, {"outside"}]
        ))

    def test_open_cover_of_subset(self):
        self.assertTrue(is_open_cover(
            self.discrete, [{"a"}, {"b"}], {"a", "b"}
        ))
        self.assertFalse(is_open_cover(
            self.discrete, [{"a"}], {"a", "b"}
        ))

    def test_fip_with_nonempty_total_intersection(self):
        result = finite_intersection_property(
            self.discrete, [{"a", "b"}, {"a", "c"}, {"a"}]
        )
        self.assertTrue(result.has_fip)
        self.assertEqual(result.total_intersection, {"a"})
        self.assertTrue(result.total_intersection_nonempty)
        self.assertEqual(result.finite_intersection_checks, 7)

    def test_fip_failure_is_reported(self):
        result = finite_intersection_property(
            self.discrete, [{"a"}, {"b"}]
        )
        self.assertFalse(result.has_fip)
        self.assertEqual(result.total_intersection, set())
        self.assertFalse(result.total_intersection_nonempty)

    def test_empty_closed_family_convention(self):
        result = finite_intersection_property(self.discrete, [])
        self.assertTrue(result.has_fip)
        self.assertEqual(result.total_intersection, self.discrete.universe)
        self.assertEqual(result.finite_intersection_checks, 0)

    def test_nonclosed_family_member_is_rejected(self):
        result = finite_intersection_property(self.indiscrete, [{"a"}])
        self.assertFalse(result.has_fip)
        self.assertTrue(result.errors)

    def test_subspace_topology_is_induced(self):
        induced = subspace(self.discrete, {"a", "c"})
        self.assertEqual(induced.universe, {"a", "c"})
        self.assertEqual(induced.open_sets, {
            frozenset(), frozenset({"a"}), frozenset({"c"}),
            frozenset({"a", "c"})
        })

    def test_subspace_compactness(self):
        self.assertTrue(is_compact_subspace(self.discrete, {"a", "c"}))
        # A singleton subspace is discrete, hence Hausdorff and compact.
        self.assertTrue(is_compact_subspace(self.indiscrete, {"a"}))
        # The whole two-point indiscrete subspace is not Hausdorff.
        self.assertFalse(is_compact_subspace(self.indiscrete, {"a", "b"}))

    def test_compact_subset_is_closed_in_hausdorff_space(self):
        self.assertTrue(compact_subset_is_closed(self.discrete, {"a", "b"}))
        with self.assertRaises(ValueError):
            compact_subset_is_closed(self.indiscrete, {"a"})

    def test_finite_union_of_compact_subsets(self):
        self.assertTrue(finite_union_is_compact(
            self.discrete, [{"a"}, {"c"}]
        ))

    def test_rejects_invalid_topology(self):
        invalid = FiniteTopologicalSpace(
            {"a", "b"}, [set(), {"a"}, {"b"}, {"a", "b"}]
        )
        # This is actually the discrete topology; use a genuinely invalid family.
        invalid = FiniteTopologicalSpace({"a", "b"}, [set(), {"a"}])
        with self.assertRaises(ValueError):
            is_compact(invalid)


if __name__ == "__main__":
    unittest.main()
