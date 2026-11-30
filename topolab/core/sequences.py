"""Finite-sequence and first-countability engine for Chapter 2 §§2.7–2.9.

An infinite sequence is represented by a finite prefix followed by a nonempty
repeating cycle. On a finite state space, convergence depends exactly on the
values that occur infinitely often, so this representation captures every
possible convergence behavior without pretending to store an arbitrary
infinite list.
"""
from __future__ import annotations

from collections.abc import Hashable, Iterable, Mapping
from dataclasses import dataclass
from itertools import combinations
from typing import Generic, TypeVar

from .finite_spaces import FiniteTopologicalSpace
from .operators import hausdorff_separation, is_hausdorff, neighborhoods
from .sets import image, intersection_all
from .functions import is_continuous

T = TypeVar("T", bound=Hashable)
U = TypeVar("U", bound=Hashable)


@dataclass(frozen=True)
class EventuallyPeriodicSequence(Generic[T]):
    """A sequence (x_n) with a finite prefix and a repeating nonempty cycle.

    Indices start at n=0, matching the course convention N={0,1,2,...}.
    """

    prefix: tuple[T, ...]
    cycle: tuple[T, ...]

    def __post_init__(self) -> None:
        if not self.cycle:
            raise ValueError("The repeating cycle must contain at least one term.")

    def term(self, index: int) -> T:
        if not isinstance(index, int) or isinstance(index, bool) or index < 0:
            raise ValueError("A sequence index must be a non-negative integer.")
        if index < len(self.prefix):
            return self.prefix[index]
        return self.cycle[(index - len(self.prefix)) % len(self.cycle)]

    @property
    def recurring_values(self) -> frozenset[T]:
        """The values that occur infinitely often."""
        return frozenset(self.cycle)


@dataclass(frozen=True)
class EventualMembership:
    eventually_belongs: bool
    threshold: int | None
    recurring_values_outside: frozenset


def eventual_membership(
    sequence: EventuallyPeriodicSequence[T], subset: Iterable[T]
) -> EventualMembership:
    """Decide whether every sufficiently late term belongs to a subset."""
    selected = frozenset(subset)
    recurring_outside = sequence.recurring_values - selected
    if recurring_outside:
        return EventualMembership(False, None, recurring_outside)
    bad_prefix_indices = [
        index for index, value in enumerate(sequence.prefix)
        if value not in selected
    ]
    threshold = max(bad_prefix_indices, default=-1) + 1
    return EventualMembership(True, threshold, frozenset())


@dataclass(frozen=True)
class NeighborhoodConvergenceEvidence:
    neighborhood: frozenset
    eventually_in_neighborhood: bool
    threshold: int | None
    recurring_values_outside: frozenset


@dataclass(frozen=True)
class SequenceConvergenceCheck:
    sequence: EventuallyPeriodicSequence
    limit: Hashable
    converges: bool
    evidence: tuple[NeighborhoodConvergenceEvidence, ...]


def sequence_convergence_check(
    space: FiniteTopologicalSpace,
    sequence: EventuallyPeriodicSequence[T],
    limit: T,
) -> SequenceConvergenceCheck:
    """Check convergence using Definition 6.1, neighborhood by neighborhood."""
    _require_valid_nonempty_space(space)
    if limit not in space.universe:
        raise ValueError("The proposed limit must belong to X.")
    values = frozenset(sequence.prefix) | sequence.recurring_values
    if not values.issubset(space.universe):
        raise ValueError("Every sequence term must belong to X.")
    evidence = []
    for neighborhood in sorted(
        neighborhoods(space, limit),
        key=lambda item: (len(item), tuple(sorted(map(repr, item)))),
    ):
        result = eventual_membership(sequence, neighborhood)
        evidence.append(NeighborhoodConvergenceEvidence(
            neighborhood, result.eventually_belongs,
            result.threshold, result.recurring_values_outside,
        ))
    return SequenceConvergenceCheck(
        sequence, limit, all(item.eventually_in_neighborhood for item in evidence),
        tuple(evidence),
    )


def sequence_limits(
    space: FiniteTopologicalSpace,
    sequence: EventuallyPeriodicSequence[T],
) -> frozenset[T]:
    """Return every limit of a finite-space eventually periodic sequence."""
    _require_valid_nonempty_space(space)
    values = frozenset(sequence.prefix) | sequence.recurring_values
    if not values.issubset(space.universe):
        raise ValueError("Every sequence term must belong to X.")
    return frozenset(
        point for point in space.universe
        if sequence_convergence_check(space, sequence, point).converges
    )


@dataclass(frozen=True)
class LocalBaseCheck:
    point: Hashable
    is_local_base: bool
    invalid_members: tuple[frozenset, ...]
    neighborhoods_without_basis_element: tuple[frozenset, ...]


def local_base_check(
    space: FiniteTopologicalSpace,
    point: T,
    family: Iterable[Iterable[T]],
) -> LocalBaseCheck:
    """Check the local-basis conditions in Definition 6.3."""
    _require_valid_nonempty_space(space)
    if point not in space.universe:
        raise ValueError("The selected point must belong to X.")
    selected = tuple(frozenset(item) for item in family)
    invalid = tuple(
        item for item in selected
        if item not in space.open_sets or point not in item
    )
    valid = tuple(item for item in selected if item not in invalid)
    missing = tuple(
        neighborhood
        for neighborhood in neighborhoods(space, point)
        if not any(basis_element.issubset(neighborhood) for basis_element in valid)
    )
    return LocalBaseCheck(point, not invalid and not missing, invalid, missing)


def first_countable_witness(
    space: FiniteTopologicalSpace, point: T
) -> frozenset[frozenset[T]]:
    """Return a finite local basis consisting of all open neighborhoods of x."""
    _require_valid_nonempty_space(space)
    if point not in space.universe:
        raise ValueError("The selected point must belong to X.")
    return frozenset(
        open_set for open_set in space.open_sets if point in open_set
    )


def is_first_countable(space: FiniteTopologicalSpace) -> bool:
    """Every finite topological space is first-countable."""
    _require_valid_nonempty_space(space)
    return all(
        local_base_check(
            space, point, first_countable_witness(space, point)
        ).is_local_base
        for point in space.universe
    )


@dataclass(frozen=True)
class HausdorffLimitCheck:
    space_is_hausdorff: bool
    limits: frozenset
    theorem_applies: bool
    uniqueness_holds: bool | None


def check_hausdorff_limit_uniqueness(
    space: FiniteTopologicalSpace,
    sequence: EventuallyPeriodicSequence[T],
) -> HausdorffLimitCheck:
    """Check Theorem 5.3 for one sequence in a finite topological space."""
    separated = is_hausdorff(space)
    limits = sequence_limits(space, sequence)
    return HausdorffLimitCheck(
        separated, limits, separated,
        (len(limits) <= 1) if separated else None,
    )


@dataclass(frozen=True)
class SequentialContinuityCheck:
    domain_is_first_countable: bool
    continuous_by_open_preimages: bool
    preserves_convergent_sequences: bool
    equivalent_in_this_finite_case: bool
    counterexample_limit: Hashable | None
    counterexample_sequence: EventuallyPeriodicSequence | None
    target_neighborhood_witness: frozenset | None


def sequential_continuity_check(
    domain: FiniteTopologicalSpace,
    codomain: FiniteTopologicalSpace,
    mapping: Mapping[T, U],
) -> SequentialContinuityCheck:
    """Verify Theorem 6.5 through all possible recurring-value sets.

    For finite X, every sequence has a nonempty finite set of values occurring
    infinitely often. A periodic sequence cycling through that set has the
    same convergence behavior. This makes the finite check exhaustive for
    convergence, rather than a sample of a few chosen sequences.
    """
    _require_valid_nonempty_space(domain)
    _require_valid_nonempty_space(codomain)
    continuous = is_continuous(domain, codomain, mapping)
    first_countable = is_first_countable(domain)

    for point in domain.universe:
        source_kernel = intersection_all(
            neighborhoods(domain, point), domain.universe
        )
        target_point = mapping[point]
        target_kernel = intersection_all(
            neighborhoods(codomain, target_point), codomain.universe
        )
        source_points = tuple(source_kernel)
        for size in range(1, len(source_points) + 1):
            for cycle_values in combinations(source_points, size):
                cycle = tuple(sorted(cycle_values, key=repr))
                image_values = image(mapping, cycle)
                if not image_values.issubset(target_kernel):
                    witness = EventuallyPeriodicSequence((), cycle)
                    target_neighborhood = target_kernel
                    return SequentialContinuityCheck(
                        first_countable, continuous, False,
                        (not first_countable) or (continuous is False),
                        point, witness, target_neighborhood,
                    )

    return SequentialContinuityCheck(
        first_countable, continuous, True,
        (not first_countable) or continuous,
        None, None, None,
    )


def chapter_two_indiscrete_alternating_sequence() -> EventuallyPeriodicSequence[str]:
    """Return the alternating a,b sequence from Chapter 2 Example 6.2."""
    return EventuallyPeriodicSequence((), ("a", "b"))


def _require_valid_nonempty_space(space: FiniteTopologicalSpace) -> None:
    if not space.universe:
        raise ValueError("Chapter 2 defines a topological space on a nonempty set.")
    validation = space.validate()
    if not validation.is_topology:
        raise ValueError(
            "A valid finite topological space is required: "
            + " ".join(validation.errors)
        )


__all__ = [
    "EventuallyPeriodicSequence", "EventualMembership",
    "HausdorffLimitCheck", "LocalBaseCheck",
    "NeighborhoodConvergenceEvidence", "SequenceConvergenceCheck",
    "SequentialContinuityCheck", "chapter_two_indiscrete_alternating_sequence",
    "check_hausdorff_limit_uniqueness", "eventual_membership",
    "first_countable_witness", "is_first_countable", "local_base_check",
    "sequence_convergence_check", "sequence_limits",
    "sequential_continuity_check",
]
