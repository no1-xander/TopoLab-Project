"""Finite verification of closure, accumulation and boundary identities.

The mathematical statements are general; this module checks their exact
consequences in explicitly represented finite topological spaces.
"""
from __future__ import annotations

from dataclasses import dataclass

from .finite_spaces import FiniteTopologicalSpace
from .operators import (
    accumulation_points,
    boundary,
    closure,
    complement,
    interior,
)


@dataclass(frozen=True)
class ClosureDecompositionCheck:
    closure: frozenset
    set_union_accumulation_points: frozenset
    holds: bool
    closure_only: frozenset
    union_only: frozenset


def check_closure_accumulation_identity(
    space: FiniteTopologicalSpace,
    subset,
) -> ClosureDecompositionCheck:
    """Verify Theorem 3.8: cl(A)=A∪A′."""
    selected = frozenset(subset)
    closed = closure(space, selected)
    decomposition = selected | accumulation_points(space, selected)
    return ClosureDecompositionCheck(
        closed, decomposition, closed == decomposition,
        closed - decomposition, decomposition - closed,
    )


@dataclass(frozen=True)
class ComplementIdentityCheck:
    interior_of_complement: frozenset
    complement_of_closure: frozenset
    closure_of_complement: frozenset
    complement_of_interior: frozenset
    interior_identity_holds: bool
    closure_identity_holds: bool


def check_interior_closure_complement_identities(
    space: FiniteTopologicalSpace,
    subset,
) -> ComplementIdentityCheck:
    """Verify both complement identities from Sheet N1 Exercise 7(3)."""
    selected = frozenset(subset)
    outside = complement(space, selected)
    interior_outside = interior(space, outside)
    outside_closure = complement(space, closure(space, selected))
    closure_outside = closure(space, outside)
    outside_interior = complement(space, interior(space, selected))
    return ComplementIdentityCheck(
        interior_outside, outside_closure, closure_outside, outside_interior,
        interior_outside == outside_closure,
        closure_outside == outside_interior,
    )


@dataclass(frozen=True)
class BoundaryCharacterizationCheck:
    boundary_by_definition: frozenset
    closure_intersection_complement_closure: frozenset
    holds: bool


def check_boundary_characterization(
    space: FiniteTopologicalSpace,
    subset,
) -> BoundaryCharacterizationCheck:
    """Verify ∂A=cl(A)∩cl(X\\A), alongside ∂A=cl(A)\\int(A)."""
    selected = frozenset(subset)
    boundary_set = boundary(space, selected)
    alternative = closure(space, selected) & closure(
        space, complement(space, selected)
    )
    return BoundaryCharacterizationCheck(
        boundary_set, alternative, boundary_set == alternative
    )


__all__ = [
    "BoundaryCharacterizationCheck", "ClosureDecompositionCheck",
    "ComplementIdentityCheck", "check_boundary_characterization",
    "check_closure_accumulation_identity",
    "check_interior_closure_complement_identities",
]
