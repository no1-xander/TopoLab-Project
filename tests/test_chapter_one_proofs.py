import unittest

from topolab.core.chapter_one_proofs import (
    available_proof_walkthroughs,
    get_proof_walkthrough,
)


class ChapterOneProofLibraryTests(unittest.TestCase):
    def test_library_has_unique_stable_identifiers(self):
        proofs = available_proof_walkthroughs()
        identifiers = [proof.identifier for proof in proofs]
        self.assertEqual(len(identifiers), len(set(identifiers)))
        self.assertGreaterEqual(len(proofs), 35)

    def test_every_walkthrough_has_assumptions_and_steps(self):
        for proof in available_proof_walkthroughs():
            with self.subTest(identifier=proof.identifier):
                self.assertTrue(proof.section.startswith("§"))
                self.assertTrue(proof.statement)
                self.assertTrue(proof.assumptions)
                self.assertTrue(proof.strategy)
                self.assertGreaterEqual(len(proof.steps), 2)
                self.assertTrue(proof.conclusion)

    def test_section_filter_preserves_course_structure(self):
        set_laws = available_proof_walkthroughs("§1.10")
        self.assertEqual(len(set_laws), 10)
        self.assertTrue(all(proof.section == "§1.10" for proof in set_laws))

    def test_de_morgan_proof_uses_complement_definition(self):
        proof = get_proof_walkthrough("de_morgan_union")
        self.assertIn("Aᶜ", proof.statement)
        self.assertTrue(any("x ∉ A and x ∉ B" in step for step in proof.steps))

    def test_composition_proof_explains_order(self):
        proof = get_proof_walkthrough("injective_composition")
        self.assertIn("g∘f", proof.statement)
        self.assertTrue(any("Injectivity of g" in step for step in proof.steps))

    def test_piecewise_preimage_respects_branch_conditions(self):
        proof = get_proof_walkthrough("piecewise_interval_preimage")
        self.assertTrue(any("[-3,0)" in step for step in proof.steps))
        self.assertTrue(any("[0,1]" in step for step in proof.steps))

    def test_unknown_proof_identifier_is_rejected(self):
        with self.assertRaises(KeyError):
            get_proof_walkthrough("not_a_course_proof")


if __name__ == "__main__":
    unittest.main()
