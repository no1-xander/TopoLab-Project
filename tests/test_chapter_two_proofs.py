import unittest

from topolab.core.chapter_two_proofs import (
    available_topology_proofs,
    get_topology_proof,
)


class ChapterTwoProofLibraryTests(unittest.TestCase):
    def test_library_contains_four_core_results_and_one_example(self):
        proofs = available_topology_proofs()
        self.assertEqual(len(proofs), 19)
        identifiers = [proof.identifier for proof in proofs]
        self.assertEqual(len(identifiers), len(set(identifiers)))

    def test_each_walkthrough_has_assumptions_and_steps(self):
        for proof in available_topology_proofs():
            with self.subTest(identifier=proof.identifier):
                self.assertTrue(proof.statement)
                self.assertTrue(proof.assumptions)
                self.assertTrue(proof.strategy)
                self.assertGreaterEqual(len(proof.steps), 3)
                self.assertTrue(proof.conclusion)

    def test_hausdorff_proof_uses_disjoint_neighborhoods(self):
        proof = get_topology_proof("hausdorff_limit_uniqueness")
        self.assertTrue(any("U∩V=∅" in step for step in proof.steps))

    def test_sequential_continuity_proof_uses_first_countability(self):
        proof = get_topology_proof("sequential_continuity_first_countable")
        self.assertIn("X is first-countable.", proof.assumptions)
        self.assertTrue(any("nested basis" in step for step in proof.steps))

    def test_indiscrete_example_explains_multiple_limits(self):
        proof = get_topology_proof("indiscrete_multiple_limits")
        self.assertTrue(any("only neighborhood is X" in step for step in proof.steps))

    def test_closure_decomposition_proof_uses_two_cases(self):
        proof = get_topology_proof("closure_accumulation_decomposition")
        self.assertTrue(any("x∈A" in step for step in proof.steps))
        self.assertTrue(any("x∉A" in step for step in proof.steps))

    def test_complement_and_boundary_proofs_are_available(self):
        self.assertIn(
            "interior_complement_identity",
            {proof.identifier for proof in available_topology_proofs()},
        )
        boundary = get_topology_proof("boundary_intersection_characterization")
        self.assertIn("cl(A)", boundary.statement)
        self.assertTrue(any("cl(X\\A)" in step for step in boundary.steps))

    def test_l1_linf_proof_covers_balls_and_sequences(self):
        proof = get_topology_proof("l1_linf_metric_equivalence")
        self.assertEqual(proof.section, "Exercise 15.5")
        self.assertTrue(any("B∞(x,r/n)" in step for step in proof.steps))
        self.assertTrue(any("sequence" in step for step in proof.steps))

    def test_closed_set_and_generated_topology_proofs_are_available(self):
        identifiers = {proof.identifier for proof in available_topology_proofs()}
        self.assertIn("arbitrary_intersections_closed", identifiers)
        self.assertIn("finite_unions_closed", identifiers)
        self.assertIn("generated_topology_arbitrary_family", identifiers)
        self.assertIn("rational_density_reals", identifiers)
        self.assertIn("restriction_continuity", identifiers)
        self.assertIn("interior_largest_open_subset", identifiers)
        self.assertIn("closure_smallest_closed_superset", identifiers)
        self.assertIn("isolated_point_subspace_singleton", identifiers)
        self.assertIn("metric_balls_form_basis", identifiers)

    def test_unknown_proof_identifier_is_rejected(self):
        with self.assertRaises(KeyError):
            get_topology_proof("missing")


if __name__ == "__main__":
    unittest.main()
