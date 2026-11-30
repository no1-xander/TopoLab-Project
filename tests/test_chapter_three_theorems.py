import unittest

from topolab.core.chapter_three_theorems import (
    chapter_three_extreme_value_example,
    closed_box_compactness_example,
    compactness_distinction_examples,
    discrete_metric_not_totally_bounded_example,
    finite_metric_compactness_check,
    finite_product_metric,
    local_compactness_examples,
    product_metric_convergence_criterion,
    real_compactness_classifications,
)
from topolab.core.metrics import FiniteMetricSpace


def line_metric(points):
    return FiniteMetricSpace(
        points,
        {(x, y): abs(x-y) for x in points for y in points},
    )


class RealCompactnessExamplesTests(unittest.TestCase):
    def test_six_heine_borel_classifications_match_chapter(self):
        cases = real_compactness_classifications()
        self.assertEqual(len(cases), 6)
        self.assertEqual(
            [(c.closed, c.bounded, c.compact) for c in cases],
            [
                (True, True, True),
                (False, True, False),
                (True, False, False),
                (True, False, False),
                (False, True, False),
                (True, True, True),
            ],
        )

    def test_examples_distinguish_open_cover_compactness_from_compactness(self):
        cases = compactness_distinction_examples()
        cofinite = next(c for c in cases if c.space_description.startswith("Infinite set"))
        self.assertFalse(cofinite.hausdorff)
        self.assertTrue(cofinite.open_cover_compact)
        self.assertFalse(cofinite.compact)
        infinite_discrete = next(c for c in cases if c.space_description.startswith("Infinite discrete"))
        self.assertTrue(infinite_discrete.hausdorff)
        self.assertFalse(infinite_discrete.open_cover_compact)

    def test_local_compactness_examples(self):
        examples = local_compactness_examples()
        self.assertEqual(len(examples), 4)
        self.assertTrue(all(example.locally_compact for example in examples))
        self.assertTrue(any(example.space_description == "(0,1)" for example in examples))

    def test_extreme_value_example(self):
        result = chapter_three_extreme_value_example()
        self.assertEqual(result.minimum, 0)
        self.assertEqual(result.minimum_attained_at, (0, 1))
        self.assertEqual(result.maximum, 0.25)
        self.assertEqual(result.maximum_attained_at, (0.5,))


class FiniteMetricProductTests(unittest.TestCase):
    def test_max_product_metric_is_valid(self):
        first = line_metric({0, 1})
        second = line_metric({0, 1, 2})
        product = finite_product_metric(first, second)
        self.assertEqual(len(product.points), 6)
        self.assertEqual(product.distance((0, 0), (1, 2)), 2)
        self.assertTrue(product.validate().is_metric)

    def test_empty_metric_space_satisfies_vacuous_compactness_criteria(self):
        empty = FiniteMetricSpace(set(), {})
        self.assertTrue(empty.validate().is_metric)
        result = finite_metric_compactness_check(empty)
        self.assertTrue(result.is_sequentially_compact)
        self.assertTrue(result.is_totally_bounded)
        self.assertTrue(result.is_bounded)
        self.assertIn("vacuously", result.proof_explanation)

    def test_product_with_empty_metric_factor_is_empty_metric_space(self):
        empty = FiniteMetricSpace(set(), {})
        product = finite_product_metric(empty, line_metric({0, 1}))
        self.assertEqual(product.points, set())
        self.assertEqual(product.distances, {})
        self.assertTrue(product.validate().is_metric)

    def test_finite_metric_space_satisfies_compactness_criteria(self):
        result = finite_metric_compactness_check(line_metric({0, 1, 2}))
        self.assertTrue(result.is_sequentially_compact)
        self.assertTrue(result.is_totally_bounded)
        self.assertTrue(result.is_bounded)

    def test_rejects_invalid_metric_factor(self):
        invalid = FiniteMetricSpace({0, 1}, {(0, 0): 0, (0, 1): 2, (1, 0): 1, (1, 1): 0})
        with self.assertRaises(ValueError):
            finite_product_metric(invalid, line_metric({0, 1}))

    def test_coordinatewise_convergence_criterion(self):
        criterion = product_metric_convergence_criterion()
        self.assertIn("max", criterion.distance_formula)
        self.assertIn("iff", criterion.convergence_equivalence)
        self.assertEqual(len(criterion.proof_steps), 2)

    def test_closed_box_compactness_example(self):
        example = closed_box_compactness_example(3)
        self.assertTrue(example.compact)
        self.assertEqual(example.dimension, 3)
        self.assertIn('[a1, b1]', example.box_description)
        with self.assertRaises(ValueError):
            closed_box_compactness_example(0)

    def test_infinite_discrete_counterexample_is_explained(self):
        explanation = discrete_metric_not_totally_bounded_example()
        self.assertIn("bounded", explanation)
        self.assertIn("not totally bounded", explanation)


if __name__ == "__main__":
    unittest.main()
