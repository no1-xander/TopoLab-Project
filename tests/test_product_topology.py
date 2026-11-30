import unittest

from topolab.core.finite_spaces import FiniteTopologicalSpace
from topolab.core.product_topology import product_topology
from topolab.core.topology_relations import (
    cofinite_topology_on_finite_set,
    compare_topologies,
)


class FiniteTopologyRelationsTests(unittest.TestCase):
    def test_discrete_topology_is_finer_than_indiscrete(self):
        universe = {"a", "b"}
        discrete = FiniteTopologicalSpace(
            universe, [set(), {"a"}, {"b"}, universe]
        )
        indiscrete = FiniteTopologicalSpace(universe, [set(), universe])
        result = compare_topologies(discrete, indiscrete)
        self.assertTrue(result.first_is_finer)
        self.assertFalse(result.first_is_coarser)
        self.assertEqual(result.open_sets_only_in_first, {frozenset({"a"}), frozenset({"b"})})
        self.assertFalse(result.open_sets_only_in_second)

    def test_equal_topologies_are_both_finer_and_coarser(self):
        space = FiniteTopologicalSpace({"a"}, [set(), {"a"}])
        result = compare_topologies(space, space)
        self.assertTrue(result.first_is_finer)
        self.assertTrue(result.first_is_coarser)

    def test_topologies_on_different_universes_cannot_be_compared(self):
        first = FiniteTopologicalSpace({"a"}, [set(), {"a"}])
        second = FiniteTopologicalSpace({"b"}, [set(), {"b"}])
        with self.assertRaises(ValueError):
            compare_topologies(first, second)

    def test_cofinite_topology_on_finite_set_is_discrete(self):
        universe = {"a", "b", "c"}
        cofinite = cofinite_topology_on_finite_set(universe)
        self.assertEqual(cofinite.open_sets, frozenset(
            frozenset(subset)
            for subset in (
                set(), {"a"}, {"b"}, {"c"}, {"a", "b"},
                {"a", "c"}, {"b", "c"}, universe,
            )
        ))

    def test_cofinite_topology_rejects_empty_universe(self):
        with self.assertRaises(ValueError):
            cofinite_topology_on_finite_set(set())


class FiniteProductTopologyTests(unittest.TestCase):
    def test_product_of_discrete_two_point_spaces_is_discrete(self):
        first = FiniteTopologicalSpace(
            {"a", "b"}, [set(), {"a"}, {"b"}, {"a", "b"}]
        )
        second = FiniteTopologicalSpace(
            {0, 1}, [set(), {0}, {1}, {0, 1}]
        )
        result = product_topology(first, second)
        self.assertEqual(len(result.underlying_product), 4)
        self.assertEqual(len(result.topology), 16)
        self.assertTrue(all(frozenset({point}) in result.topology for point in result.underlying_product))

    def test_product_topology_uses_open_rectangles(self):
        first = FiniteTopologicalSpace(
            {"a", "b"}, [set(), {"a"}, {"a", "b"}]
        )
        second = FiniteTopologicalSpace(
            {0, 1}, [set(), {1}, {0, 1}]
        )
        result = product_topology(first, second)
        point_a1 = frozenset({("a", 1)})
        row_a = frozenset({("a", 0), ("a", 1)})
        column_1 = frozenset({("a", 1), ("b", 1)})
        self.assertIn(point_a1, result.basis_rectangles)
        self.assertIn(row_a, result.basis_rectangles)
        self.assertIn(column_1, result.basis_rectangles)
        self.assertIn(frozenset({("a", 0), ("a", 1), ("b", 1)}), result.topology)
        self.assertEqual(len(result.topology), 6)

    def test_product_construction_rejects_invalid_factor(self):
        invalid = FiniteTopologicalSpace({"a", "b"}, [set(), {"a"}])
        valid = FiniteTopologicalSpace({0}, [set(), {0}])
        with self.assertRaises(ValueError):
            product_topology(invalid, valid)

    def test_product_construction_observes_size_limit(self):
        first = FiniteTopologicalSpace(
            set("abcdef"), [set(), set("abcdef")]
        )
        second = FiniteTopologicalSpace({0, 1}, [set(), {0, 1}])
        with self.assertRaises(ValueError):
            product_topology(first, second, max_product_points=10)

    def test_product_factors_must_be_nonempty(self):
        empty = FiniteTopologicalSpace(set(), [set()])
        point = FiniteTopologicalSpace({0}, [set(), {0}])
        with self.assertRaises(ValueError):
            product_topology(empty, point)


if __name__ == "__main__":
    unittest.main()
