"""Chapter 3 symbolic examples and finite metric-space tools.

General theorems are explained in chapter_three_proofs.py. The algorithms here
are finite verifiers or source-aligned symbolic classifications; they do not
attempt to decide compactness of arbitrary infinite spaces by enumeration.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from numbers import Real

from .metrics import FiniteMetricSpace


@dataclass(frozen=True)
class RealCompactnessClassification:
    set_description: str
    closed: bool
    bounded: bool
    compact: bool
    reason: str


def real_compactness_classifications() -> tuple[RealCompactnessClassification, ...]:
    """Return the six classifications in Chapter 3 Example 3.20."""
    return (
        RealCompactnessClassification("[0, 1]", True, True, True,
                                       "Closed and bounded; compact by Heine–Borel."),
        RealCompactnessClassification("(0, 1)", False, True, False,
                                       "Bounded but not closed; 0 and 1 are limit points outside the set."),
        RealCompactnessClassification("[0, ∞)", True, False, False,
                                       "Closed but unbounded."),
        RealCompactnessClassification("Z", True, False, False,
                                       "Closed but unbounded in R."),
        RealCompactnessClassification("{1/n : n≥1}", False, True, False,
                                       "Bounded but not closed because 0 is a limit point not in the set."),
        RealCompactnessClassification("{0} ∪ {1/n : n≥1}", True, True, True,
                                       "Closed and bounded; compact by Heine–Borel."),
    )


@dataclass(frozen=True)
class CompactnessDistinctionExample:
    space_description: str
    hausdorff: bool
    open_cover_compact: bool
    compact: bool
    witness_or_reason: str


def compactness_distinction_examples() -> tuple[CompactnessDistinctionExample, ...]:
    """Examples distinguishing Hausdorffness from the finite-subcover property."""
    return (
        CompactnessDistinctionExample(
            "Infinite set with the cofinite topology", False, True, False,
            "Every open cover has a finite subcover, but any two nonempty cofinite open sets intersect.",
        ),
        CompactnessDistinctionExample(
            "Infinite discrete space D", True, False, False,
            "The singleton cover {{x}:x∈D} has no finite subcover.",
        ),
        CompactnessDistinctionExample(
            "R with the usual topology", True, False, False,
            "The cover {(-n,n):n≥1} has no finite subcover.",
        ),
        CompactnessDistinctionExample(
            "(0,1) with the usual topology", True, False, False,
            "The cover {(1/n,1):n≥2} has no finite subcover.",
        ),
        CompactnessDistinctionExample(
            "Finite discrete space", True, True, True,
            "Choose one cover member for each point; only finitely many points exist.",
        ),
    )


@dataclass(frozen=True)
class LocalCompactnessExample:
    space_description: str
    locally_compact: bool
    compact_neighborhood_description: str
    compact: bool | None
    note: str


def local_compactness_examples() -> tuple[LocalCompactnessExample, ...]:
    """Source-aligned local compactness examples from Example 3.27."""
    return (
        LocalCompactnessExample(
            "R", True, "[x−1, x+1]", False,
            "Every point has a compact interval neighborhood; R itself is not compact.",
        ),
        LocalCompactnessExample(
            "R^m (m≥1)", True, "Closed Euclidean ball of radius 1 centered at x", False,
            "Closed bounded balls are compact in finite-dimensional Euclidean space.",
        ),
        LocalCompactnessExample(
            "Discrete space", True, "{x}", None,
            "Singletons are compact neighborhoods; the whole space is compact iff it is finite.",
        ),
        LocalCompactnessExample(
            "(0,1)", True, "[x−r, x+r], 0<r<min{x,1−x}", False,
            "Choose r small enough that the closed interval stays inside (0,1); the interval is compact.",
        ),
    )


@dataclass(frozen=True)
class ExtremeValueExample:
    function: str
    domain: str
    minimum: Real
    minimum_attained_at: tuple[Real, ...]
    maximum: Real
    maximum_attained_at: tuple[Real, ...]
    explanation: str


def chapter_three_extreme_value_example() -> ExtremeValueExample:
    """The source example f(x)=x(1−x) on [0,1]."""
    return ExtremeValueExample(
        "f(x)=x(1−x)", "[0,1]", 0, (0, 1), 0.25, (0.5,),
        "The function is continuous. Its endpoint values are 0, and its vertex "
        "at x=1/2 has value 1/4.",
    )


@dataclass(frozen=True)
class ProductMetricConvergenceCriterion:
    distance_formula: str
    convergence_equivalence: str
    proof_steps: tuple[str, ...]


def product_metric_convergence_criterion() -> ProductMetricConvergenceCriterion:
    """General coordinatewise convergence criterion for the max product metric."""
    return ProductMetricConvergenceCriterion(
        "d×((x₁,y₁),(x₂,y₂))=max{dX(x₁,x₂),dY(y₁,y₂)}",
        "(xₙ,yₙ)→(x,y) iff xₙ→x in X and yₙ→y in Y",
        (
            "If the maximum of two nonnegative distances tends to zero, each coordinate distance tends to zero.",
            "If both coordinate distances tend to zero, their maximum also tends to zero.",
        ),
    )


def finite_product_metric(
    first: FiniteMetricSpace,
    second: FiniteMetricSpace,
) -> FiniteMetricSpace:
    """Construct the max product metric on the Cartesian product of two finite metric spaces."""
    for name, space in (("first", first), ("second", second)):
        validation = space.validate()
        if not validation.is_metric:
            raise ValueError(f"The {name} factor must be a valid metric space.")
    points = frozenset((x, y) for x in first.points for y in second.points)
    distances = {
        (p, q): max(
            first.distances[(p[0], q[0])],
            second.distances[(p[1], q[1])],
        )
        for p in points for q in points
    }
    result = FiniteMetricSpace(points, distances)
    if not result.validate().is_metric:
        raise RuntimeError("The max product distance failed metric validation.")
    return result


@dataclass(frozen=True)
class FiniteMetricSequentialCompactness:
    is_sequentially_compact: bool
    is_totally_bounded: bool
    is_bounded: bool
    proof_explanation: str


def finite_metric_compactness_check(
    space: FiniteMetricSpace,
) -> FiniteMetricSequentialCompactness:
    """Verify finite metric consequences of Theorem 3.13.

    Every finite metric space is compact and sequentially compact. The
    returned booleans concern the explicitly finite input only.
    """
    validation = space.validate()
    if not validation.is_metric:
        raise ValueError("A valid finite metric space is required.")
    if not space.points:
        return FiniteMetricSequentialCompactness(
            True, True, True,
            "The empty metric space is compact and sequentially compact vacuously. "
            "It is totally bounded and bounded because the relevant covering and "
            "distance conditions have no points to check.",
        )
    return FiniteMetricSequentialCompactness(
        True, True, True,
        "Every sequence in a finite set has a value that occurs infinitely often; "
        "that value gives a constant convergent subsequence. A finite metric space "
        "is also totally bounded and bounded.",
    )



@dataclass(frozen=True)
class ClosedBoxCompactnessExample:
    dimension: int
    box_description: str
    compact: bool
    explanation: str


def closed_box_compactness_example(dimension: int) -> ClosedBoxCompactnessExample:
    """Record Example 3.17: a finite product of closed bounded intervals is compact."""
    if not isinstance(dimension, int) or isinstance(dimension, bool) or dimension < 1:
        raise ValueError("The dimension must be a positive integer.")
    factors = " × ".join(f"[a{i}, b{i}]" for i in range(1, dimension + 1))
    return ClosedBoxCompactnessExample(
        dimension, factors, True,
        "Each closed bounded interval is compact by Heine–Borel. A finite product "
        "of compact metric spaces is compact by Theorem 3.16.",
    )


def discrete_metric_not_totally_bounded_example() -> str:
    """Explain why an infinite discrete metric space is bounded but not compact."""
    return (
        "For d(x,y)=0 when x=y and 1 otherwise, the space has diameter at most 1. "
        "For every ε with 0<ε<1, each open ε-ball is a singleton, so no finite "
        "collection of such balls covers an infinite underlying set. It is not "
        "totally bounded and therefore not compact."
    )


__all__ = [
    "ClosedBoxCompactnessExample", "CompactnessDistinctionExample", "ExtremeValueExample",
    "FiniteMetricSequentialCompactness", "LocalCompactnessExample",
    "ProductMetricConvergenceCriterion", "RealCompactnessClassification",
    "chapter_three_extreme_value_example", "closed_box_compactness_example",
    "compactness_distinction_examples",
    "discrete_metric_not_totally_bounded_example", "finite_metric_compactness_check",
    "finite_product_metric", "local_compactness_examples",
    "product_metric_convergence_criterion", "real_compactness_classifications",
]
