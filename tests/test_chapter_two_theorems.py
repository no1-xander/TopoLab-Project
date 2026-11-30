import unittest

from topolab.core.bases import generate_topology_from_family
from topolab.core.chapter_two_theorems import (available_chapter_two_facts, check_closed_family_operations, discrete_metric_ball_description, discrete_metric_distance, finite_real_set_accumulation_example, get_chapter_two_fact, open_interval_accumulation_example)
from topolab.core.finite_spaces import FiniteTopologicalSpace

class ClosedFamilyTheoremTests(unittest.TestCase):
    def setUp(self):
        self.space = FiniteTopologicalSpace({'a','b','c'}, [set(), {'a'}, {'a','b'}, {'a','b','c'}])
    def test_finite_closed_family_operations(self):
        result = check_closed_family_operations(self.space, [set(), {'c'}, {'b','c'}])
        self.assertTrue(result.all_members_closed)
        self.assertEqual(result.intersection, set())
        self.assertEqual(result.union, {'b','c'})
        self.assertTrue(result.intersection_closed and result.union_closed)
    def test_empty_family_conventions(self):
        result = check_closed_family_operations(self.space, [])
        self.assertEqual(result.intersection, self.space.universe)
        self.assertEqual(result.union, set())
        self.assertTrue(result.intersection_closed and result.union_closed)
    def test_nonclosed_member_and_outside_member(self):
        result = check_closed_family_operations(self.space, [{'a'}])
        self.assertFalse(result.all_members_closed)
        self.assertFalse(result.intersection_closed)
        with self.assertRaises(ValueError): check_closed_family_operations(self.space, [{'z'}])

class GeneratedTopologyTests(unittest.TestCase):
    def test_generated_topology_for_course_subbasis(self):
        result = generate_topology_from_family({1,2,3}, [{1,2},{2,3}])
        expected = {frozenset(), frozenset({1,2,3}), frozenset({1,2}), frozenset({2,3}), frozenset({2})}
        self.assertEqual(result, frozenset(expected))
    def test_existing_topology_is_unchanged(self):
        family = [set(), {1}, {1,2}, {1,2,3}]
        self.assertEqual(generate_topology_from_family({1,2,3}, family), frozenset(map(frozenset, family)))
    def test_outside_element_rejected(self):
        with self.assertRaises(ValueError): generate_topology_from_family({1,2}, [{1,3}])

class RealTopologyExamplesTests(unittest.TestCase):
    def test_interval_derived_set(self):
        self.assertEqual(open_interval_accumulation_example(1,4).derived_set_description, '[1, 4]')
    def test_finite_real_set_derived_set(self):
        self.assertEqual(finite_real_set_accumulation_example([1,2,3,2]).derived_set_description, '∅')
    def test_invalid_interval(self):
        with self.assertRaises(ValueError): open_interval_accumulation_example(2,2)

class GeneralProofLibraryTests(unittest.TestCase):
    def test_general_facts_are_complete(self):
        facts = available_chapter_two_facts()
        self.assertGreaterEqual(len(facts), 8)
        self.assertEqual(len({fact.identifier for fact in facts}), len(facts))
        for fact in facts:
            self.assertTrue(fact.statement and fact.assumptions and fact.conclusion)
            self.assertGreaterEqual(len(fact.proof_steps), 3)
    def test_rational_density_proof(self):
        fact = get_chapter_two_fact('rational_density_reals')
        self.assertIn('Q is countable and dense', fact.conclusion)
        self.assertTrue(any('epsilon' in step or 'ε' in step for step in fact.proof_steps))
    def test_product_continuity_and_uniformity_facts_exist(self):
        identifiers = {fact.identifier for fact in available_chapter_two_facts()}
        self.assertIn('product_topology_basis', identifiers)
        self.assertIn('continuity_open_closed_preimages', identifiers)
        self.assertIn('uniform_continuity_quantifiers', identifiers)

    def test_discrete_metric_ball_rule(self):
        self.assertEqual(discrete_metric_distance(True), 0)
        self.assertEqual(discrete_metric_distance(False), 1)
        self.assertEqual(discrete_metric_ball_description(1).ball_description, '{x}')
        self.assertEqual(discrete_metric_ball_description(1.5).ball_description, 'X')
        with self.assertRaises(ValueError): discrete_metric_ball_description(0)

    def test_unknown_fact_rejected(self):
        with self.assertRaises(KeyError): get_chapter_two_fact('missing')

if __name__ == '__main__': unittest.main()
