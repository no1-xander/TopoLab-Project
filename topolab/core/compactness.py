"""Compactness criteria for finite topological spaces.

This module implements the finite-space consequences of Chapter 3. It
distinguishes open-cover compactness from compactness: the latter also
requires the Hausdorff property. It does not decide compactness of arbitrary
infinite spaces from finite input.
"""
from dataclasses import dataclass
from itertools import combinations
from collections.abc import Hashable, Mapping
from typing import Iterable

from .finite_spaces import FiniteSet, FiniteTopologicalSpace
from .operators import is_closed, is_hausdorff
from .functions import continuity_check, is_homeomorphism
from .sets import image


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


@dataclass(frozen=True)
class ContinuousImageCompactnessCheck:
    is_continuous: bool
    image: frozenset
    image_open_cover_compact: bool
    target_is_hausdorff: bool
    image_is_compact: bool


def continuous_image_compactness_check(
    domain: FiniteTopologicalSpace,
    codomain: FiniteTopologicalSpace,
    mapping: Mapping,
    subset: Iterable | None = None,
) -> ContinuousImageCompactnessCheck:
    """Finite-instance checker for the continuous-image compactness theorem."""
    _require_topology(domain)
    _require_topology(codomain)
    continuity = continuity_check(domain, codomain, mapping)
    if not continuity.is_continuous:
        raise ValueError("The map must be continuous on the whole domain.")
    selected = domain.universe if subset is None else frozenset(subset)
    if not selected.issubset(domain.universe):
        raise ValueError("The selected compact subset must lie in the domain.")
    selected_image = image(mapping, selected)
    target_hausdorff = is_hausdorff(codomain)
    # Compactness is tested in the image's subspace topology. A non-Hausdorff
    # ambient codomain can still contain a Hausdorff image subspace (for
    # example, every singleton subspace is Hausdorff).
    image_is_compact = is_compact_subspace(codomain, selected_image)
    return ContinuousImageCompactnessCheck(
        True, selected_image, True, target_hausdorff, image_is_compact,
    )


def finite_intersection_is_compact(
    space: FiniteTopologicalSpace,
    subsets: Iterable[Iterable],
) -> frozenset:
    """Check the nonempty finite-intersection compactness result in a Hausdorff space."""
    _require_topology(space)
    if not is_hausdorff(space):
        raise ValueError("The compact-intersection result requires a Hausdorff ambient space.")
    members = tuple(frozenset(item) for item in subsets)
    if any(not item.issubset(space.universe) for item in members):
        raise ValueError("Every compact subset must be contained in X.")
    intersection = (
        frozenset.intersection(*members) if members
        else space.universe
    )
    if not intersection:
        raise ValueError("The course remark assumes the intersection is nonempty.")
    if not is_compact_subspace(space, intersection):
        raise RuntimeError("The finite Hausdorff compact-intersection conclusion failed.")
    return intersection


def compactness_preserved_by_homeomorphism(
    domain: FiniteTopologicalSpace,
    codomain: FiniteTopologicalSpace,
    mapping: Mapping,
) -> tuple[bool, bool]:
    """Return compactness of both spaces after verifying a finite homeomorphism."""
    _require_topology(domain)
    _require_topology(codomain)
    if not is_homeomorphism(domain, codomain, mapping):
        raise ValueError("The supplied map must be a homeomorphism.")
    return is_compact(domain), is_compact(codomain)


def closed_subset_compact_in_compact_space(
    space: FiniteTopologicalSpace,
    subset: Iterable,
) -> bool:
    """Check the closed-subset corollary, requiring a compact ambient space."""
    _require_topology(space)
    if not is_compact(space):
        raise ValueError("The ambient space must be compact.")
    selected = frozenset(subset)
    if not selected.issubset(space.universe):
        raise ValueError("The selected subset must be contained in X.")
    if not is_closed(space, selected):
        raise ValueError("The selected subset must be closed in X.")
    return is_compact_subspace(space, selected)


@dataclass(frozen=True)
class LocalCompactnessWitness:
    point: Hashable
    open_neighborhood: frozenset
    compact_neighborhood: frozenset


@dataclass(frozen=True)
class FiniteLocalCompactnessCheck:
    is_locally_compact: bool
    witnesses: tuple[LocalCompactnessWitness, ...]
    points_without_witnesses: frozenset


def finite_local_compactness_check(
    space: FiniteTopologicalSpace,
) -> FiniteLocalCompactnessCheck:
    """Find compact-neighborhood witnesses for every point of a finite space."""
    _require_topology(space)
    points = tuple(space.universe)
    all_subsets = tuple(
        frozenset(selection)
        for size in range(len(points) + 1)
        for selection in combinations(points, size)
    )
    witnesses = []
    missing = set()
    for point in points:
        found = None
        for compact_set in all_subsets:
            if point not in compact_set or not is_compact_subspace(space, compact_set):
                continue
            for open_set in space.open_sets:
                if point in open_set and open_set.issubset(compact_set):
                    found = LocalCompactnessWitness(point, open_set, compact_set)
                    break
            if found is not None:
                break
        if found is None:
            missing.add(point)
        else:
            witnesses.append(found)
    return FiniteLocalCompactnessCheck(
        not missing, tuple(witnesses), frozenset(missing)
    )
