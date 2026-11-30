import unittest
from fractions import Fraction

from topolab.core.number_systems import classify_number, number_system_reference


class ChapterOneNumberSystemsTests(unittest.TestCase):
    def test_reference_contains_course_number_systems_and_inclusions(self):
        systems = number_system_reference()
        self.assertEqual(tuple(item.symbol for item in systems), ("N*", "N", "Z", "Q", "R", "C"))
        self.assertEqual(systems[0].contained_in, ("N",))
        self.assertEqual(systems[1].contained_in, ("Z",))
        self.assertEqual(systems[-1].contained_in, ())

    def test_zero_is_natural_but_not_positive_natural(self):
        result = classify_number(0)
        self.assertEqual(result.memberships, ("N", "Z", "Q", "R", "C"))

    def test_positive_integer_belongs_to_all_nested_systems(self):
        self.assertEqual(
            classify_number(7).memberships, ("N*", "N", "Z", "Q", "R", "C")
        )

    def test_negative_integer_begins_at_integers(self):
        self.assertEqual(classify_number(-4).memberships, ("Z", "Q", "R", "C"))

    def test_exact_fraction_is_rational_real_and_complex(self):
        self.assertEqual(
            classify_number(Fraction(3, 5)).memberships, ("Q", "R", "C")
        )

    def test_float_is_not_assumed_rational(self):
        result = classify_number(0.5)
        self.assertEqual(result.memberships, ("R", "C"))
        self.assertIn("rationality is not inferred", result.note)

    def test_integral_float_is_classified_as_integer(self):
        self.assertEqual(
            classify_number(3.0).memberships, ("N*", "N", "Z", "Q", "R", "C")
        )

    def test_nonreal_complex_belongs_only_to_complex_system(self):
        self.assertEqual(classify_number(2 + 3j).memberships, ("C",))

    def test_zero_imaginary_complex_uses_real_classification(self):
        self.assertEqual(
            classify_number(complex(2, 0)).memberships,
            ("N*", "N", "Z", "Q", "R", "C"),
        )

    def test_rejects_boolean_and_nonfinite_values(self):
        with self.assertRaises(TypeError):
            classify_number(True)
        with self.assertRaises(ValueError):
            classify_number(float("inf"))
        with self.assertRaises(ValueError):
            classify_number(complex(1, float("nan")))


if __name__ == "__main__":
    unittest.main()
