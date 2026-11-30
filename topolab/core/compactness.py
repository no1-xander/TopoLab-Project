"""Compactness criteria for finite topological spaces.

This module implements the finite-space consequences of Chapter 3. It
distinguishes open-cover compactness from compactness: the latter also
requires the Hausdorff property. It does not decide compactness of arbitrary
infinite spaces from finite input.
"""
from dataclasses import dataclass
from itertools import combinations
from typing import Iterable

from .finite_spaces import FiniteSet, FiniteTopologicalSpace
from .operators import is_closed, is_hausdorff


@dataclass(frozen=True)
class FIPValidation:
    """Finite-intersection-property calculation for a finite family."""

    has_fip: bool
    total_intersection: FiniteSet
    total_intersection_nonempty: bool
    finite_intersection_checks: int
    errors: tuple[str, ...]


def _require_topology(space: FiniteTopologicalSpace) -> None:
    validation = space.validate()
    if not validation.is_topology:
        raise ValueError(
            "Compactness operations require a valid topology: "
            + " ".join(validation.errors)
        )


def is_open_cover(
    space: FiniteTopologicalSpace,
    family: Iterable[Iterable[str]],
    subset: Iterable[str] | None = None,
) -> bool:
    """Check whether a finite family of open sets covers A (or all of X)."""
    _require_topology(space)
    target = space.universe if subset is None else frozenset(subset)
    if not target.issubset(space.universe):
        raise ValueError("The covered subset must be contained in X.")
    members = tuple(frozenset(item) for item in family)
    if any(member not in space.open_sets for member in members):
        return False
    covered = frozenset().union(*members) if members else frozenset()
    return target.issubset(covered)


def is_open_cover_compact(space: FiniteTopologicalSpace) -> bool:
    """Return the open-cover finite-subcover property for a finite space.

    A finite underlying set has this property: choose one cover member for
    each point. This statement does not assert the Hausdorff condition.
    """
    _require_topology(space)
    return True


def is_compact(space: FiniteTopologicalSpace) -> bool:
    """Check compactness as defined in Chapter 3: Hausdorff and open-cover compact."""
    _require_topology(space)
    return is_hausdorff(space) and is_open_cover_compact(space)


def finite_intersection_property(
    space: FiniteTopologicalSpace,
    closed_family: Iterable[Iterable[str]],
) -> FIPValidation:
    """Check FIP and compute the total intersection of a finite closed family."""
    _require_topology(space)
    family = tuple(frozenset(item) for item in closed_family)
    errors = []
    for index, member in enumerate(family):
        if not member.issubset(space.universe):
            errors.append(
                f"Family member {index + 1} contains points outside X."
            )
        elif not is_closed(space, member):
            errors.append(
                f"Family member {index + 1} is not closed."
            )
    if errors:
        return FIPValidation(False, frozenset(), False, 0, tuple(errors))

    checks = 0
    has_fip = True
    for size in range(1, len(family) + 1):
        for selection in combinations(family, size):
            checks += 1
            intersection = frozenset.intersection(*selection)
            if not intersection:
                has_fip = False

    total = space.universe
    for member in family:
        total = total.intersection(member)

    return FIPValidation(
        has_fip=has_fip,
        total_intersection=total,
        total_intersection_nonempty=bool(total),
        finite_intersection_checks=checks,
        errors=(),
    )


def subspace(
    space: FiniteTopologicalSpace,
    subset: Iterable[str],
) -> FiniteTopologicalSpace:
    """Construct the subspace with topology {U ∩ A : U is open in X}."""
    _require_topology(space)
    selected = frozenset(subset)
    if not selected.issubset(space.universe):
        raise ValueError("The subspace must be a subset of X.")
    induced = {open_set.intersection(selected) for open_set in space.open_sets}
    return FiniteTopologicalSpace(selected, induced)


def is_compact_subspace(
    space: FiniteTopologicalSpace,
    subset: Iterable[str],
) -> bool:
    """Check compactness of A with its induced topology."""
    return is_compact(subspace(space, subset))


def compact_subset_is_closed(
    space: FiniteTopologicalSpace,
    subset: Iterable[str],
) -> bool:
    """Check the Chapter 3 compact-subset-closed conclusion in Hausdorff X.

    In a finite space every subset is open-cover compact. The theorem applies
    when the ambient space is Hausdorff; under that hypothesis the subset is
    closed exactly when it is compact as a subspace.
    """
    _require_topology(space)
    selected = frozenset(subset)
    if not selected.issubset(space.universe):
        raise ValueError("The subset must be contained in X.")
    if not is_hausdorff(space):
        raise ValueError(
            "The compact-subset-closed theorem requires a Hausdorff ambient space."
        )
    return is_closed(space, selected)


def finite_union_is_compact(
    space: FiniteTopologicalSpace,
    subsets: Iterable[Iterable[str]],
) -> bool:
    """Check compactness of a finite union in a finite Hausdorff space."""
    _require_topology(space)
    if not is_hausdorff(space):
        raise ValueError("The finite-union theorem here requires a Hausdorff space.")
    union = frozenset().union(*(frozenset(item) for item in subsets))
    if not union.issubset(space.universe):
        raise ValueError("Every subset in the union must be contained in X.")
    return is_compact_subspace(space, union)
