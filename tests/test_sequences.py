import unittest

from topolab.core.finite_spaces import FiniteTopologicalSpace
from topolab.core.sequences import (
    EventuallyPeriodicSequence,
    chapter_two_indiscrete_alternating_sequence,
    check_hausdorff_limit_uniqueness,
    eventual_membership,
    first_countable_witness,
    is_first_countable,
    local_base_check,
    sequence_convergence_check,
    sequence_limits,
    sequential_continuity_check,
)


class EventuallyPeriodicSequenceTests(unittest.TestCase):
    def test_term_access_uses_prefix_then_cycle(self):
        sequence = EventuallyPeriodicSequence(("c", "a"), ("b", "a"))
        self.assertEqual(
            [sequence.term(index) for index in range(7)],
            ["c", "a", "b", "a", "b", "a", "b"],
        )

    def test_invalid_index_is_rejected(self):
        sequence = EventuallyPeriodicSequence((), ("a",))
        with self.assertRaises(ValueError):
            sequence.term(-1)
        with self.assertRaises(ValueError):
            sequence.term(True)

    def test_cycle_must_be_nonempty(self):
        with self.assertRaises(ValueError):
            EventuallyPeriodicSequence(("a",), ())

    def test_eventual_membership_reports_first_valid_tail(self):
        sequence = EventuallyPeriodicSequence(("a", "b", "c"), ("b", "c"))
        result = eventual_membership(sequence, {"b", "c"})
        self.assertTrue(result.eventually_belongs)
        self.assertEqual(result.threshold, 1)
        self.assertFalse(result.recurring_values_outside)

    def test_eventual_membership_fails_if_cycle_leaves_subset(self):
        sequence = EventuallyPeriodicSequence(("a",), ("b", "c"))
        result = eventual_membership(sequence, {"b"})
        self.assertFalse(result.eventually_belongs)
        self.assertIsNone(result.threshold)
        self.assertEqual(result.recurring_values_outside, frozenset({"c"}))


class TopologicalSequenceConvergenceTests(unittest.TestCase):
    def setUp(self):
        self.indiscrete = FiniteTopologicalSpace(
            {"a", "b", "c"}, [set(), {"a", "b", "c"}]
        )
        self.discrete = FiniteTopologicalSpace(
            {"a", "b", "c"},
            [set(), {"a"}, {"b"}, {"c"}, {"a", "b"}, {"a", "c"},
             {"b", "c"}, {"a", "b", "c"}],
        )

    def test_course_alternating_sequence_converges_to_every_point(self):
        sequence = chapter_two_indiscrete_alternating_sequence()
        self.assertEqual(sequence_limits(self.indiscrete, sequence), {"a", "b", "c"})

    def test_prefix_does_not_change_the_limit(self):
        sequence = EventuallyPeriodicSequence(("b", "c"), ("a",))
        result = sequence_convergence_check(self.discrete, sequence, "a")
        self.assertTrue(result.converges)
        self.assertEqual(max(item.threshold for item in result.evidence), 2)
        self.assertIn(0, {item.threshold for item in result.evidence})

    def test_alternating_sequence_has_no_limit_in_discrete_space(self):
        sequence = chapter_two_indiscrete_alternating_sequence()
        self.assertEqual(sequence_limits(self.discrete, sequence), frozenset())

    def test_sequence_terms_must_belong_to_the_space(self):
        with self.assertRaises(ValueError):
            sequence_convergence_check(
                self.indiscrete,
                EventuallyPeriodicSequence((), ("a", "outside")),
                "a",
            )


class FirstCountabilityTests(unittest.TestCase):
    def setUp(self):
        self.space = FiniteTopologicalSpace(
            {"a", "b", "c"},
            [set(), {"a"}, {"a", "b"}, {"a", "b", "c"}],
        )

    def test_all_finite_spaces_are_first_countable(self):
        self.assertTrue(is_first_countable(self.space))

    def test_discrete_singleton_is_a_local_base(self):
        discrete = FiniteTopologicalSpace(
            {"a", "b"}, [set(), {"a"}, {"b"}, {"a", "b"}]
        )
        result = local_base_check(discrete, "a", [{"a"}])
        self.assertTrue(result.is_local_base)
        self.assertFalse(result.invalid_members)
        self.assertFalse(result.neighborhoods_without_basis_element)

    def test_all_open_neighborhoods_form_a_local_base(self):
        family = first_countable_witness(self.space, "b")
        self.assertEqual(family, frozenset({frozenset({"a", "b"}), frozenset({"a", "b", "c"})}))
        self.assertTrue(local_base_check(self.space, "b", family).is_local_base)

    def test_invalid_local_base_members_are_reported(self):
        result = local_base_check(self.space, "b", [{"b"}, {"a"}])
        self.assertFalse(result.is_local_base)
        self.assertEqual(result.invalid_members, (frozenset({"b"}), frozenset({"a"})))


class HausdorffAndSequentialContinuityTests(unittest.TestCase):
    def test_hausdorff_limit_uniqueness_on_discrete_space(self):
        space = FiniteTopologicalSpace(
            {"a", "b"}, [set(), {"a"}, {"b"}, {"a", "b"}]
        )
        sequence = EventuallyPeriodicSequence((), ("a", "b"))
        result = check_hausdorff_limit_uniqueness(space, sequence)
        self.assertTrue(result.space_is_hausdorff)
        self.assertTrue(result.theorem_applies)
        self.assertTrue(result.uniqueness_holds)
        self.assertFalse(result.limits)

    def test_nonhausdorff_sequence_can_have_multiple_limits(self):
        space = FiniteTopologicalSpace({"a", "b", "c"}, [set(), {"a", "b", "c"}])
        sequence = chapter_two_indiscrete_alternating_sequence()
        result = check_hausdorff_limit_uniqueness(space, sequence)
        self.assertFalse(result.space_is_hausdorff)
        self.assertFalse(result.theorem_applies)
        self.assertIsNone(result.uniqueness_holds)
        self.assertEqual(result.limits, {"a", "b", "c"})

    def test_sequential_characterization_matches_continuity(self):
        domain = FiniteTopologicalSpace(
            {"a", "b", "c"}, [set(), {"a", "b"}, {"a", "b", "c"}]
        )
        codomain = FiniteTopologicalSpace(
            {0, 1}, [set(), {1}, {0, 1}]
        )
        mapping = {"a": 1, "b": 1, "c": 0}
        result = sequential_continuity_check(domain, codomain, mapping)
        self.assertTrue(result.domain_is_first_countable)
        self.assertTrue(result.continuous_by_open_preimages)
        self.assertTrue(result.preserves_convergent_sequences)
        self.assertTrue(result.equivalent_in_this_finite_case)
        self.assertIsNone(result.counterexample_sequence)

    def test_discontinuity_has_a_convergent_sequence_witness(self):
        domain = FiniteTopologicalSpace({"a", "b"}, [set(), {"a", "b"}])
        codomain = FiniteTopologicalSpace({0, 1}, [set(), {1}, {0, 1}])
        mapping = {"a": 0, "b": 1}
        result = sequential_continuity_check(domain, codomain, mapping)
        self.assertTrue(result.domain_is_first_countable)
        self.assertFalse(result.continuous_by_open_preimages)
        self.assertFalse(result.preserves_convergent_sequences)
        self.assertTrue(result.equivalent_in_this_finite_case)
        self.assertIsNotNone(result.counterexample_sequence)
        self.assertEqual(result.counterexample_limit, "b")
        self.assertEqual(len(result.counterexample_sequence.recurring_values), 1)
        self.assertIn("a", result.counterexample_sequence.recurring_values)


if __name__ == "__main__":
    unittest.main()
