import unittest

from topolab.core.finite_spaces import FiniteTopologicalSpace
from topolab.core.functions import (
    continuity_check,
    is_continuous,
    is_continuous_at,
    is_continuous_by_closed_preimages,
    is_homeomorphism,
    restrict_map,
)


class FiniteTopologicalFunctionsTests(unittest.TestCase):
    def setUp(self):
        self.domain = FiniteTopologicalSpace(
            {"a", "b", "c"},
            [set(), {"a", "b"}, {"a", "b", "c"}],
        )
        self.codomain = FiniteTopologicalSpace(
            {0, 1},
            [set(), {1}, {0, 1}],
        )
        self.continuous_map = {"a": 1, "b": 1, "c": 0}

    def test_continuity_by_open_preimages(self):
        result = continuity_check(self.domain, self.codomain, self.continuous_map)
        self.assertTrue(result.is_continuous)
        self.assertEqual(len(result.preimages), 3)
        self.assertTrue(all(item[2] for item in result.preimages))

    def test_closed_preimage_characterization_agrees(self):
        self.assertEqual(
            is_continuous(self.domain, self.codomain, self.continuous_map),
            is_continuous_by_closed_preimages(
                self.domain, self.codomain, self.continuous_map
            ),
        )

    def test_discontinuous_map_is_detected(self):
        indiscrete_domain = FiniteTopologicalSpace(
            {"a", "b"}, [set(), {"a", "b"}]
        )
        map_to_codomain = {"a": 0, "b": 1}
        self.assertFalse(
            is_continuous(indiscrete_domain, self.codomain, map_to_codomain)
        )

    def test_continuity_at_a_point(self):
        self.assertTrue(
            is_continuous_at(self.domain, self.codomain, self.continuous_map, "a")
        )
        self.assertTrue(
            is_continuous_at(self.domain, self.codomain, self.continuous_map, "c")
        )

    def test_continuity_at_a_point_can_fail(self):
        indiscrete_domain = FiniteTopologicalSpace(
            {"a", "b"}, [set(), {"a", "b"}]
        )
        mapping = {"a": 0, "b": 1}
        self.assertTrue(
            is_continuous_at(indiscrete_domain, self.codomain, mapping, "a")
        )
        self.assertFalse(
            is_continuous_at(indiscrete_domain, self.codomain, mapping, "b")
        )

    def test_map_domain_must_be_exact(self):
        with self.assertRaises(ValueError):
            is_continuous(self.domain, self.codomain, {"a": 1, "b": 1})

    def test_map_values_must_belong_to_codomain(self):
        with self.assertRaises(ValueError):
            is_continuous(
                self.domain, self.codomain, {"a": 1, "b": 1, "c": 7}
            )

    def test_restriction_uses_induced_topology(self):
        subspace, restricted = restrict_map(
            self.domain, self.continuous_map, {"a", "c"}
        )
        self.assertEqual(subspace.universe, {"a", "c"})
        self.assertEqual(
            subspace.open_sets,
            {frozenset(), frozenset({"a"}), frozenset({"a", "c"})},
        )
        self.assertEqual(restricted, {"a": 1, "c": 0})
        self.assertTrue(is_continuous(subspace, self.codomain, restricted))

    def test_restriction_rejects_outside_points(self):
        with self.assertRaises(ValueError):
            restrict_map(self.domain, self.continuous_map, {"z"})

    def test_homeomorphism_requires_both_directions_continuous(self):
        first = FiniteTopologicalSpace(
            {"a", "b", "c"},
            [set(), {"a"}, {"a", "b"}, {"a", "b", "c"}],
        )
        second = FiniteTopologicalSpace(
            {1, 2, 3},
            [set(), {1}, {1, 2}, {1, 2, 3}],
        )
        self.assertTrue(
            is_homeomorphism(first, second, {"a": 1, "b": 2, "c": 3})
        )

    def test_bijection_that_is_not_a_homeomorphism(self):
        discrete = FiniteTopologicalSpace(
            {"a", "b"}, [set(), {"a"}, {"b"}, {"a", "b"}]
        )
        indiscrete = FiniteTopologicalSpace({0, 1}, [set(), {0, 1}])
        self.assertFalse(
            is_homeomorphism(discrete, indiscrete, {"a": 0, "b": 1})
        )

    def test_homeomorphism_rejects_invalid_topology(self):
        invalid = FiniteTopologicalSpace({"a", "b"}, [set(), {"a"}])
        valid = FiniteTopologicalSpace({0, 1}, [set(), {0}, {1}, {0, 1}])
        with self.assertRaises(ValueError):
            is_homeomorphism(invalid, valid, {"a": 0, "b": 1})


if __name__ == "__main__":
    unittest.main()
