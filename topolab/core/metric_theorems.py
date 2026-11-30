"""Finite metric-map uniform continuity and separability tools (Chapter 2 §8)."""
from __future__ import annotations

from collections.abc import Hashable, Mapping
from dataclasses import dataclass
from itertools import combinations
from math import isfinite
from numbers import Real
from typing import TypeVar

from .finite_spaces import FiniteTopologicalSpace
from .metrics import FiniteMetricSpace
from .operators import closure

X = TypeVar("X", bound=Hashable)
Y = TypeVar("Y", bound=Hashable)


@dataclass(frozen=True)
class UniformContinuityCheck:
    epsilon: Real
    delta: Real
    checked_pairs: int
    bad_pairs_excluded_by_delta: tuple[tuple[Hashable, Hashable], ...]
    violations: tuple[tuple[Hashable, Hashable], ...]
    holds_for_epsilon: bool


def uniform_continuity_check(
    domain: FiniteMetricSpace,
    codomain: FiniteMetricSpace,
    mapping: Mapping[X, Y],
    epsilon: Real,
) -> UniformContinuityCheck:
    """Find a global δ witness for one ε>0 between finite metric spaces.

    If some image-pair distance is at least ε, choose δ as the minimum
    corresponding positive source distance. Since the hypothesis is dX<δ,
    those pairs are excluded. If no pair is bad, any positive δ works.
    """
    domain._require_metric()
    codomain._require_metric()
    if not isinstance(epsilon, Real) or isinstance(epsilon, bool):
        raise ValueError("Epsilon must be a positive real number.")
    if not isfinite(float(epsilon)) or epsilon <= 0:
        raise ValueError("Epsilon must be a positive finite real number.")
    if frozenset(mapping) != domain.points:
        raise ValueError("The mapping must be defined on exactly the domain points.")
    if not frozenset(mapping.values()).issubset(codomain.points):
        raise ValueError("Every map value must belong to the codomain.")

    pairs = tuple((x, y) for x in domain.points for y in domain.points)
    bad_pairs = tuple(
        (x, y) for x, y in pairs
        if codomain.distances[(mapping[x], mapping[y])] >= epsilon
    )
    delta = min(
        (domain.distances[pair] for pair in bad_pairs),
        default=1.0,
    )
    if delta <= 0:
        raise RuntimeError("A bad image pair cannot have identical source points.")
    violations = tuple(
        (x, y) for x, y in pairs
        if domain.distances[(x, y)] < delta
        and codomain.distances[(mapping[x], mapping[y])] >= epsilon
    )
    return UniformContinuityCheck(
        epsilon, delta, len(pairs), bad_pairs, violations, not violations
    )


@dataclass(frozen=True)
class FiniteSeparabilityCheck:
    dense_subset: frozenset
    closure_of_dense_subset: frozenset
    is_countable: bool
    is_separable: bool


def is_dense_subset(
    space: FiniteTopologicalSpace,
    subset,
) -> bool:
    selected = frozenset(subset)
    if not selected.issubset(space.universe):
        raise ValueError("The dense-set candidate must be a subset of X.")
    return closure(space, selected) == space.universe


def finite_separability_check(
    space: FiniteTopologicalSpace,
) -> FiniteSeparabilityCheck:
    """Find a smallest dense subset; every finite topological space is separable."""
    if not space.universe:
        raise ValueError("The course defines topological spaces on nonempty sets.")
    validation = space.validate()
    if not validation.is_topology:
        raise ValueError("A valid finite topology is required.")
    points = tuple(sorted(space.universe, key=repr))
    for size in range(len(points) + 1):
        for selection in combinations(points, size):
            candidate = frozenset(selection)
            closed = closure(space, candidate)
            if closed == space.universe:
                return FiniteSeparabilityCheck(
                    candidate, closed, True, True
                )
    raise RuntimeError("The whole finite universe must be dense in itself.")


@dataclass(frozen=True)
class DiscreteSeparabilityCheck:
    underlying_set_is_countable: bool
    dense_subset_must_be_whole_space: bool
    is_separable: bool
    explanation: str


def discrete_space_separability(
    underlying_set_is_countable: bool,
) -> DiscreteSeparabilityCheck:
    """Symbolic separability criterion for a discrete space."""
    return DiscreteSeparabilityCheck(
        underlying_set_is_countable,
        True,
        underlying_set_is_countable,
        (
            "Every singleton is open, so a dense subset must contain every point. "
            "The discrete space is separable exactly when its underlying set is countable."
        ),
    )


__all__ = [
    "DiscreteSeparabilityCheck", "FiniteSeparabilityCheck",
    "UniformContinuityCheck", "discrete_space_separability",
    "finite_separability_check", "is_dense_subset",
    "uniform_continuity_check",
]
