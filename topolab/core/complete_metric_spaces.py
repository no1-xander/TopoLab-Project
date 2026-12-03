"""Complete metric spaces: general theorem notes and exact finite-space sequence checks.

The general theorem library records proofs for arbitrary metric spaces. The
computational checker is deliberately narrower: it handles eventually
periodic sequences in explicitly supplied finite metric spaces, where the
Cauchy and convergence questions can be decided exactly.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Hashable, TypeVar

from .metrics import FiniteMetricSpace
from .sequences import EventuallyPeriodicSequence

T = TypeVar("T", bound=Hashable)


@dataclass(frozen=True)
class MetricSequenceCauchyCheck:
    is_cauchy: bool
    eventual_threshold: int | None
    recurring_values: frozenset
    witness_pair: tuple[Hashable, Hashable] | None
    witness_distance: float | None
    witness_epsilon: float | None
    explanation: str


@dataclass(frozen=True)
class MetricSequenceConvergenceCheck:
    converges: bool
    limit: Hashable
    eventual_threshold: int | None
    recurring_values: frozenset
    witness_value: Hashable | None
    witness_distance: float | None
    explanation: str


@dataclass(frozen=True)
class MetricSequenceBoundednessCheck:
    is_bounded: bool
    center: Hashable
    radius: float
    explanation: str


@dataclass(frozen=True)
class FiniteMetricCompletenessCheck:
    is_complete: bool
    number_of_points: int
    explanation: str


@dataclass(frozen=True)
class CompleteMetricSpaceProof:
    identifier: str
    source: str
    title: str
    statement: str
    assumptions: tuple[str, ...]
    strategy: str
    steps: tuple[str, ...]
    conclusion: str


_COMPLETE_METRIC_PROOFS = (
    CompleteMetricSpaceProof(
        "convergent_implies_cauchy", "Exercise Sheet N3, Exercise 1(1)",
        "Every convergent sequence is Cauchy",
        "If (xₙ) converges in a metric space (X,d), then (xₙ) is Cauchy.",
        ("(X,d) is a metric space.", "xₙ→x for some x∈X."),
        "Apply the triangle inequality through the limit and split ε into two halves.",
        (
            "Let ε>0. Since xₙ→x, there is N such that n≥N implies d(xₙ,x)<ε/2.",
            "For m,n≥N, the triangle inequality gives d(xₙ,xₘ)≤d(xₙ,x)+d(x,xₘ).",
            "Both terms on the right are smaller than ε/2, so d(xₙ,xₘ)<ε.",
        ),
        "The Cauchy criterion holds for every ε>0.",
    ),
    CompleteMetricSpaceProof(
        "cauchy_implies_bounded", "Exercise Sheet N3, Exercise 1(2)",
        "Every Cauchy sequence is bounded",
        "Every Cauchy sequence in a metric space is bounded.",
        ("(X,d) is a metric space.", "(xₙ) is Cauchy."),
        "Control the tail relative to one fixed term and handle the finite initial segment separately.",
        (
            "By the Cauchy property, choose N such that m,n≥N implies d(xₙ,xₘ)<1.",
            "In particular, for every n≥N, d(xₙ,x_N)<1.",
            "The finitely many distances d(x₀,x_N),…,d(x_{N−1},x_N) have a finite maximum (if N=0, this finite part is empty).",
            "Choose a radius larger than 1 and all those finitely many distances. Every term lies in the ball with centre x_N and that radius.",
        ),
        "The sequence is contained in a bounded ball, hence is bounded.",
    ),
    CompleteMetricSpaceProof(
        "cauchy_subsequence", "Exercise Sheet N3, Exercise 1(3)",
        "Every subsequence of a Cauchy sequence is Cauchy",
        "Every subsequence of a Cauchy sequence is Cauchy.",
        ("(X,d) is a metric space.", "(xₙ) is Cauchy.", "(x_{nₖ}) is a subsequence."),
        "Use that subsequence indices are increasing and therefore eventually exceed any fixed index.",
        (
            "Let ε>0. Since (xₙ) is Cauchy, choose N such that m,n≥N implies d(xₙ,xₘ)<ε.",
            "Because nₖ is strictly increasing, choose K such that n_K≥N.",
            "For k,l≥K, both nₖ and n_l are at least N.",
            "Consequently d(x_{nₖ},x_{n_l})<ε.",
        ),
        "The subsequence satisfies the Cauchy criterion.",
    ),
    CompleteMetricSpaceProof(
        "cauchy_convergent_subsequence", "Exercise Sheet N3, Exercise 1(4)",
        "A Cauchy sequence with a convergent subsequence converges",
        "If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit.",
        ("(X,d) is a metric space.", "(xₙ) is Cauchy.", "A subsequence x_{nₖ} converges to x∈X."),
        "Compare an arbitrary sufficiently late term with one sufficiently late term of the convergent subsequence.",
        (
            "Let ε>0. Choose N so that m,n≥N implies d(xₙ,xₘ)<ε/2.",
            "Since x_{nₖ}→x, choose k large enough that nₖ≥N and d(x_{nₖ},x)<ε/2.",
            "For every n≥N, the triangle inequality gives d(xₙ,x)≤d(xₙ,x_{nₖ})+d(x_{nₖ},x).",
            "Both terms are smaller than ε/2, hence d(xₙ,x)<ε.",
        ),
        "The original sequence converges to x.",
    ),
    CompleteMetricSpaceProof(
        "real_line_complete", "Exercise Sheet N3, Exercise 2",
        "The real line with its usual metric is complete",
        "Every Cauchy sequence of real numbers converges to a real number.",
        ("The metric is d(x,y)=|x−y|.", "The completeness (least-upper-bound) property of ℝ is available."),
        "Use infima and suprema of the tails of a Cauchy sequence.",
        (
            "Let (xₙ) be Cauchy. By the Cauchy-boundedness theorem, it is bounded.",
            "For each n, define aₙ=inf{xₖ:k≥n} and bₙ=sup{xₖ:k≥n}. These are finite real numbers.",
            "The sequence (aₙ) is increasing and bounded above, while (bₙ) is decreasing and bounded below. By completeness of ℝ, they converge to real numbers a and b.",
            "Given ε>0, the Cauchy property gives N such that |xₖ−x_l|<ε for all k,l≥N. Therefore 0≤bₙ−aₙ≤ε for n≥N.",
            "Taking limits gives b−a=0, so a=b=:L.",
            "For every n, aₙ≤xₙ≤bₙ. Since both endpoints tend to L, the squeeze theorem gives xₙ→L.",
        ),
        "Every Cauchy sequence in (ℝ,|·|) has its limit in ℝ; hence ℝ is complete.",
    ),
    CompleteMetricSpaceProof(
        "open_unit_interval_incomplete", "Exercise Sheet N3, Exercise 2",
        "The open interval (0,1) is not complete",
        "The metric subspace ((0,1),|x−y|) is not complete.",
        ("The metric on (0,1) is induced by the usual metric on ℝ.",),
        "Exhibit a Cauchy sequence whose real limit is not in the subspace.",
        (
            "For n≥1, let xₙ=1/(n+1). Every term belongs to (0,1).",
            "Since xₙ→0 in ℝ, the sequence is Cauchy in the usual metric; the same distances are used by the induced metric on (0,1).",
            "Its only possible limit in ℝ is 0, but 0∉(0,1).",
            "If it converged to a point of (0,1), uniqueness of limits in a metric space would force that point to equal 0, a contradiction.",
        ),
        "There exists a Cauchy sequence in (0,1) with no limit in (0,1), so the space is not complete.",
    ),
    CompleteMetricSpaceProof(
        "complete_subset_closed", "Exercise Sheet N3, Exercise 3(1)",
        "A complete subset of a metric space is closed",
        "If A⊆X is complete with the induced metric, then A is closed in X.",
        ("(X,d) is a metric space.", "A is complete in the induced metric."),
        "Take an arbitrary point in the closure and approximate it by a sequence in A.",
        (
            "Let x∈cl(A). For every n choose aₙ∈A with d(aₙ,x)<1/(n+1), using the metric characterization of closure.",
            "Then aₙ→x in X, so (aₙ) is Cauchy in X and therefore Cauchy in A.",
            "Completeness of A gives a∈A such that aₙ→a in the induced metric, hence also in X.",
            "Limits in a metric space are unique, so a=x.",
        ),
        "Every point of cl(A) belongs to A; therefore cl(A)=A and A is closed.",
    ),
    CompleteMetricSpaceProof(
        "closed_subset_complete", "Exercise Sheet N3, Exercise 3(2)",
        "A closed subset of a complete metric space is complete",
        "If X is complete and A⊆X is closed, then A is complete with the induced metric.",
        ("(X,d) is a complete metric space.", "A is closed in X."),
        "A Cauchy sequence in A converges in X; closedness keeps its limit inside A.",
        (
            "Let (aₙ) be a Cauchy sequence in A. The induced metric is the restriction of d, so it is also Cauchy in X.",
            "Completeness of X gives x∈X with aₙ→x.",
            "Every term aₙ belongs to A, and A is closed; therefore the limit x belongs to A.",
            "The convergence in X is exactly convergence for the induced metric on A.",
        ),
        "Every Cauchy sequence in A converges to a point of A; hence A is complete.",
    ),
)


def available_complete_metric_proofs() -> tuple[CompleteMetricSpaceProof, ...]:
    """Return all general proof walkthroughs for the Complete Spaces sheet."""
    return _COMPLETE_METRIC_PROOFS


def get_complete_metric_proof(identifier: str) -> CompleteMetricSpaceProof:
    """Return one proof walkthrough by its stable identifier."""
    for proof in _COMPLETE_METRIC_PROOFS:
        if proof.identifier == identifier:
            return proof
    raise KeyError(identifier)


def _validated_sequence(
    space: FiniteMetricSpace, sequence: EventuallyPeriodicSequence[T]
) -> None:
    validation = space.validate()
    if not validation.is_metric:
        raise ValueError("A valid finite metric space is required: " + " ".join(validation.errors))
    values = frozenset(sequence.prefix) | sequence.recurring_values
    if not values.issubset(space.points):
        raise ValueError("Every term of the sequence must belong to the metric space.")


def check_metric_sequence_cauchy(
    space: FiniteMetricSpace, sequence: EventuallyPeriodicSequence[T]
) -> MetricSequenceCauchyCheck:
    """Decide Cauchyness exactly for an eventually periodic sequence in finite X.

    In a finite metric space a Cauchy sequence is eventually constant. A
    nonconstant repeating cycle supplies two recurring values at positive
    distance, so it cannot be Cauchy.
    """
    _validated_sequence(space, sequence)
    recurring = sequence.recurring_values
    if len(recurring) == 1:
        return MetricSequenceCauchyCheck(
            True, len(sequence.prefix), recurring, None, None, None,
            "The repeating tail is constant. Every sufficiently late pair of terms is equal, so the sequence is Cauchy.",
        )
    first, second = sorted(recurring, key=repr)[:2]
    distance = float(space.distances[(first, second)])
    return MetricSequenceCauchyCheck(
        False, None, recurring, (first, second), distance, distance / 2,
        "Two distinct values recur infinitely often at positive distance. Taking ε smaller than that distance violates the Cauchy criterion for every tail.",
    )


def check_metric_sequence_convergence(
    space: FiniteMetricSpace,
    sequence: EventuallyPeriodicSequence[T],
    limit: T,
) -> MetricSequenceConvergenceCheck:
    """Decide metric convergence exactly for an eventually periodic sequence in finite X."""
    _validated_sequence(space, sequence)
    if limit not in space.points:
        raise ValueError("The proposed limit must belong to the metric space.")
    recurring = sequence.recurring_values
    if recurring == frozenset({limit}):
        return MetricSequenceConvergenceCheck(
            True, limit, len(sequence.prefix), recurring, None, None,
            "The repeating tail is constantly equal to the proposed limit; the finite prefix does not affect convergence.",
        )
    witness = next(value for value in recurring if value != limit)
    distance = float(space.distances[(witness, limit)])
    return MetricSequenceConvergenceCheck(
        False, limit, None, recurring, witness, distance,
        "A value different from the proposed limit recurs infinitely often at a fixed positive distance, so the sequence cannot converge to that limit.",
    )


def check_metric_sequence_bounded(
    space: FiniteMetricSpace, sequence: EventuallyPeriodicSequence[T]
) -> MetricSequenceBoundednessCheck:
    """Return an explicit bound for an eventually periodic sequence in finite X."""
    _validated_sequence(space, sequence)
    all_values = frozenset(sequence.prefix) | sequence.recurring_values
    center = next(iter(sequence.recurring_values))
    radius = max(1.0, max((float(space.distances[(center, value)]) for value in all_values), default=0.0))
    return MetricSequenceBoundednessCheck(
        True, center, radius,
        "The sequence takes values in a finite set (its prefix together with its recurring cycle), so the distances from the selected centre have a finite maximum.",
    )


def check_finite_metric_space_complete(
    space: FiniteMetricSpace,
) -> FiniteMetricCompletenessCheck:
    """Validate and report completeness of a finite metric space."""
    validation = space.validate()
    if not validation.is_metric:
        raise ValueError("A valid finite metric space is required: " + " ".join(validation.errors))
    return FiniteMetricCompletenessCheck(
        True, len(space.points),
        "Every Cauchy sequence in a finite metric space is eventually constant: if the sequence were not eventually constant, finitely many distinct points would recur, and a positive minimum distance between distinct points would contradict the Cauchy condition. Its eventual value belongs to the space and is its limit.",
    )


__all__ = [
    "CompleteMetricSpaceProof", "FiniteMetricCompletenessCheck",
    "MetricSequenceBoundednessCheck", "MetricSequenceCauchyCheck",
    "MetricSequenceConvergenceCheck", "available_complete_metric_proofs",
    "check_finite_metric_space_complete", "check_metric_sequence_bounded",
    "check_metric_sequence_cauchy", "check_metric_sequence_convergence",
    "get_complete_metric_proof",
]
