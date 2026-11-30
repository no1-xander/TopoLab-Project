import unittest

from topolab.core.map_laws import (
    available_map_laws,
    check_composition_law,
    check_map_law,
)


class ChapterOneMapLawsTests(unittest.TestCase):
    def setUp(self):
        self.mapping = {"a": 1, "b": 1, "c": 2, "d": 3}
        self.domain = {"a", "b", "c", "d"}
        self.codomain = {1, 2, 3, 4}

    def test_all_binary_map_laws_hold_on_a_valid_instance(self):
        self.assertEqual(len(available_map_laws()), 11)
        for law in available_map_laws():
            if law.endswith("family_union") or law.endswith("family_intersection"):
                continue
            with self.subTest(law=law):
                result = check_map_law(
                    law, self.mapping, self.domain, self.codomain,
                    A={"a", "b"}, B={"b", "c"},
                    C={1, 2}, D={2, 3},
                )
                self.assertTrue(result.holds)

    def test_image_of_intersection_is_only_an_inclusion(self):
        result = check_map_law(
            "image_intersection", self.mapping, self.domain, self.codomain,
            A={"a"}, B={"b"},
        )
        self.assertTrue(result.holds)
        self.assertEqual(result.left, frozenset())
        self.assertEqual(result.right, frozenset({1}))
        self.assertEqual(result.right_only, frozenset({1}))

    def test_indexed_family_union_and_intersection_laws(self):
        family_a = [{"a", "b"}, {"b", "c"}, {"b", "d"}]
        family_b = [{1, 2}, {2, 3}, {2, 4}]
        for law in (
            "image_family_union", "image_family_intersection",
            "preimage_family_union", "preimage_family_intersection",
        ):
            with self.subTest(law=law):
                result = check_map_law(
                    law, self.mapping, self.domain, self.codomain,
                    family_A=family_a, family_B=family_b,
                )
                self.assertTrue(result.holds)

    def test_empty_family_conventions_are_explicit(self):
        self.assertTrue(check_map_law(
            "image_family_union", self.mapping, self.domain, self.codomain
        ).holds)
        self.assertTrue(check_map_law(
            "preimage_family_intersection", self.mapping, self.domain, self.codomain
        ).holds)

    def test_map_must_have_exact_domain_and_valid_values(self):
        with self.assertRaises(ValueError):
            check_map_law("image_union", {"a": 1}, self.domain, self.codomain)
        with self.assertRaises(ValueError):
            check_map_law(
                "image_union", {**self.mapping, "d": 99},
                self.domain, self.codomain,
            )

    def test_composition_implications(self):
        first = {"a": 1, "b": 2}
        second = {1: "x", 2: "y"}
        for law in (
            "injective_composition", "surjective_composition",
            "composition_injective_implies_first",
            "composition_surjective_implies_second",
        ):
            with self.subTest(law=law):
                result = check_composition_law(
                    law, first, second, {"a", "b"}, {1, 2}, {"x", "y"}
                )
                self.assertTrue(result.holds)
                self.assertEqual(result.composed_map, {"a": "x", "b": "y"})

    def test_composition_checker_rejects_incompatible_middle_set(self):
        with self.assertRaises(ValueError):
            check_composition_law(
                "injective_composition", {"a": 1}, {2: "x"},
                {"a"}, {1}, {"x"},
            )


if __name__ == "__main__":
    unittest.main()
