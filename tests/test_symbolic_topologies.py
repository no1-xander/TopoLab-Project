import unittest

from topolab.core.symbolic_topologies import (
    RealOpenInterval,
    cofinite_topology_rule,
    usual_real_topology,
)


class SymbolicUsualRealTopologyTests(unittest.TestCase):
    def test_open_interval_intersection(self):
        first = RealOpenInterval(1, 4)
        second = RealOpenInterval(2, 5)
        self.assertEqual(first.intersection(second), RealOpenInterval(2, 4))

    def test_disjoint_open_intervals_have_empty_intersection(self):
        first = RealOpenInterval(None, 0)
        second = RealOpenInterval(0, None)
        self.assertIsNone(first.intersection(second))

    def test_refinement_finds_a_smaller_interval_around_the_point(self):
        topology = usual_real_topology()
        first = RealOpenInterval(1, 4)
        second = RealOpenInterval(2, 5)
        refined = topology.refine_intersection(first, second, 3)
        self.assertEqual(refined, RealOpenInterval(2.5, 3.5))
        self.assertTrue(refined.contains(3))
        self.assertTrue(first.intersection(second).contains(refined.lower))
        self.assertTrue(first.intersection(second).contains(refined.upper))

    def test_whole_real_line_has_local_interval_basis(self):
        topology = usual_real_topology()
        whole_line = RealOpenInterval(None, None)
        refined = topology.refine_intersection(whole_line, whole_line, 7)
        self.assertEqual(refined, RealOpenInterval(6, 8))

    def test_refinement_rejects_point_outside_intersection(self):
        with self.assertRaises(ValueError):
            usual_real_topology().refine_intersection(
                RealOpenInterval(0, 1), RealOpenInterval(2, 3), 0.5
            )

    def test_invalid_open_interval_is_rejected(self):
        with self.assertRaises(ValueError):
            RealOpenInterval(2, 2)


class CofiniteTopologyRuleTests(unittest.TestCase):
    def test_empty_set_is_open_even_when_complement_is_infinite(self):
        rule = cofinite_topology_rule()
        self.assertTrue(rule.is_open(subset_is_empty=True, complement_is_finite=False))

    def test_nonempty_set_is_open_when_complement_is_finite(self):
        self.assertTrue(
            cofinite_topology_rule().is_open(
                subset_is_empty=False, complement_is_finite=True
            )
        )

    def test_nonempty_set_with_infinite_complement_is_not_open(self):
        self.assertFalse(
            cofinite_topology_rule().is_open(
                subset_is_empty=False, complement_is_finite=False
            )
        )


if __name__ == "__main__":
    unittest.main()
