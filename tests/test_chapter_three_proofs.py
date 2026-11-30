import unittest

from topolab.core.chapter_three_proofs import (
    available_compactness_proofs,
    get_compactness_proof,
)


class ChapterThreeProofLibraryTests(unittest.TestCase):
    def test_proof_library_covers_all_major_theorems(self):
        proofs = available_compactness_proofs()
        self.assertGreaterEqual(len(proofs), 18)
        identifiers = [proof.identifier for proof in proofs]
        self.assertEqual(len(identifiers), len(set(identifiers)))
        for proof in proofs:
            with self.subTest(identifier=proof.identifier):
                self.assertTrue(proof.source)
                self.assertTrue(proof.statement)
                self.assertTrue(proof.assumptions)
                self.assertTrue(proof.strategy)
                self.assertGreaterEqual(len(proof.steps), 3)
                self.assertTrue(proof.conclusion)

    def test_theorem_313_contains_all_three_criteria_and_proof_directions(self):
        proof = get_compactness_proof("compact_sequential_accumulation_equivalence")
        self.assertIn("Theorem 3.13", proof.source)
        joined = " ".join(proof.steps)
        for direction in ("(i)⇒(ii)", "(ii)⇒(iii)", "(iii)⇒(ii)", "(ii)⇒(i)"):
            self.assertIn(direction, joined)

    def test_heine_borel_has_both_directions(self):
        proof = get_compactness_proof("heine_borel")
        joined = " ".join(proof.steps)
        self.assertIn("If K is compact", joined)
        self.assertIn("Conversely", joined)

    def test_heine_cantor_uses_contradiction_sequences(self):
        proof = get_compactness_proof("heine_cantor")
        self.assertTrue(any("ε₀" in step for step in proof.steps))
        self.assertTrue(any("contradicting" in step for step in proof.steps))

    def test_local_compactness_requires_hausdorff_for_closure_formulation(self):
        proof = get_compactness_proof("local_compactness_hausdorff_closure")
        self.assertIn("X is Hausdorff.", proof.assumptions)

    def test_unknown_proof_is_rejected(self):
        with self.assertRaises(KeyError):
            get_compactness_proof("missing")


if __name__ == "__main__":
    unittest.main()
