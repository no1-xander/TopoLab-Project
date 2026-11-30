import unittest

from topolab.core.interval_functions import (
    AffineBranch,
    Interval,
    PiecewiseAffineFunction,
    affine_image,
    affine_preimage,
    chapter_one_piecewise_example,
)


class IntervalArithmeticTests(unittest.TestCase):
    def test_interval_intersection_respects_open_and_closed_endpoints(self):
        first = Interval(0, 2, True, False)
        second = Interval(2, 4, True, True)
        self.assertIsNone(first.intersect(second))
        self.assertEqual(
            Interval(0, 3, True, True).intersect(Interval(2, 4, False, True)),
            Interval(2, 3, False, True),
        )

    def test_affine_image_with_positive_slope(self):
        self.assertEqual(
            affine_image(Interval(0, 2, True, False), 2, 1),
            Interval(1, 5, True, False),
        )

    def test_affine_image_with_negative_slope_reverses_endpoints(self):
        self.assertEqual(
            affine_image(Interval(-1, 3, False, True), -2, 4),
            Interval(-2, 6, True, False),
        )

    def test_affine_image_of_unbounded_interval(self):
        self.assertEqual(
            affine_image(Interval(None, 0, False, False), 1, 2),
            Interval(None, 2, False, False),
        )
        self.assertEqual(
            affine_image(Interval(None, 0, False, False), -1, 0),
            Interval(0, None, False, False),
        )

    def test_constant_affine_image_and_preimage(self):
        source = Interval(-2, 5, True, False)
        self.assertEqual(
            affine_image(source, 0, 7), Interval(7, 7, True, True)
        )
        self.assertEqual(
            affine_preimage(Interval(7, 8, True, True), 0, 7, source),
            source,
        )
        self.assertIsNone(
            affine_preimage(Interval(8, 9, True, True), 0, 7, source)
        )

    def test_affine_helpers_reject_nonfinite_parameters(self):
        source = Interval(0, 1, True, True)
        with self.assertRaises(ValueError):
            affine_image(source, float("inf"), 0)
        with self.assertRaises(ValueError):
            affine_preimage(source, 1, float("nan"), source)

    def test_preimage_solves_inequality_and_respects_branch_domain(self):
        result = affine_preimage(
            Interval(-1, 2, True, True), 3, -1,
            Interval(0, None, True, False),
        )
        self.assertEqual(result, Interval(0, 1, True, True))


class ChapterOnePiecewiseFunctionTests(unittest.TestCase):
    def setUp(self):
        self.h = chapter_one_piecewise_example()

    def test_source_example_branch_images(self):
        negative = self.h.image_of_interval(Interval(None, 0, False, False))
        nonnegative = self.h.image_of_interval(Interval(0, None, True, False))
        self.assertEqual(negative, (Interval(None, 2, False, False),))
        self.assertEqual(nonnegative, (Interval(-1, None, True, False),))

    def test_source_example_range_covers_real_line(self):
        pieces = self.h.image_of_interval(Interval(None, None, False, False))
        self.assertEqual(
            pieces,
            (
                Interval(None, 2, False, False),
                Interval(-1, None, True, False),
            ),
        )

    def test_source_example_preimage_of_closed_interval(self):
        result = self.h.preimage_of_interval(Interval(-1, 2, True, True))
        self.assertEqual(
            result,
            (
                Interval(-3, 0, True, False),
                Interval(0, 1, True, True),
            ),
        )

    def test_piecewise_evaluation_uses_the_correct_branch(self):
        self.assertEqual(self.h.evaluate(-1), 1)
        self.assertEqual(self.h.evaluate(0), -1)
        self.assertEqual(self.h.evaluate(2 / 3), 1)

    def test_overlapping_branch_domains_are_rejected(self):
        with self.assertRaises(ValueError):
            PiecewiseAffineFunction((
                AffineBranch(Interval(0, 2, True, True), 1, 0),
                AffineBranch(Interval(2, 4, True, True), 2, 0),
            ))

    def test_input_outside_piecewise_domain_is_rejected(self):
        partial = PiecewiseAffineFunction((
            AffineBranch(Interval(0, 1, True, True), 1, 0),
        ))
        with self.assertRaises(ValueError):
            partial.evaluate(2)


if __name__ == "__main__":
    unittest.main()
