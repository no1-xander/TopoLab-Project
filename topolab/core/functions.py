"""Finite maps between topological spaces.

The algorithms in this module implement the finite-space versions of the
continuity and homeomorphism definitions in Chapter 2. They require explicit
finite topologies and do not claim to decide continuity on arbitrary infinite
spaces.
"""
from __future__ import annotations

from collections.abc import Hashable, Mapping
from dataclasses import dataclass
from typing import TypeVar

from .finite_spaces import FiniteTopologicalSpace
from .operators import closed_sets, is_closed, neighborhoods
from .sets import image, inverse_bijection, is_bijective, preimage

X = TypeVar("X", bound=Hashable)
Y = TypeVar("Y", bound=Hashable)


@dataclass(frozen=True)
class ContinuityCheck:
    """Open-set preimage evidence for continuity of a finite map."""

    is_continuous: bool
    preimages: tuple[tuple[frozenset, frozenset, bool], ...]


def _validate_map(
    domain: FiniteTopologicalSpace,
    codomain: FiniteTopologicalSpace,
    mapping: Mapping[X, Y],
) -> None:
    """Validate both spaces and require a total map from X into Y."""
    for name, space in (("domain", domain), ("codomain", codomain)):
        validation = space.validate()
        if not validation.is_topology:
            raise ValueError(
                f"The {name} is not a valid topological space: "
                + " ".join(validation.errors)
            )

    actual_domain = frozenset(mapping)
    if actual_domain != domain.universe:
        missing = domain.universe - actual_domain
        extra = actual_domain - domain.universe
        details = []
        if missing:
            details.append(f"missing domain points: {missing!r}")
        if extra:
            details.append(f"keys outside the domain: {extra!r}")
        raise ValueError(
            "The map must be defined on exactly the domain: "
            + "; ".join(details)
        )

    outside = frozenset(mapping.values()) - codomain.universe
    if outside:
        raise ValueError(f"Map values outside the codomain: {outside!r}")


def continuity_check(
    domain: FiniteTopologicalSpace,
    codomain: FiniteTopologicalSpace,
    mapping: Mapping[X, Y],
) -> ContinuityCheck:
    """Check continuity by taking preimages of every open set in Y."""
    _validate_map(domain, codomain, mapping)
    evidence = []
    for open_set in sorted(
        codomain.open_sets,
        key=lambda item: (len(item), tuple(sorted(map(repr, item)))),
    ):
        pulled_back = preimage(mapping, open_set)
        evidence.append(
            (open_set, pulled_back, pulled_back in domain.open_sets)
        )
    return ContinuityCheck(
        is_continuous=all(item[2] for item in evidence),
        preimages=tuple(evidence),
    )


def is_continuous(
    domain: FiniteTopologicalSpace,
    codomain: FiniteTopologicalSpace,
    mapping: Mapping[X, Y],
) -> bool:
    """Return whether f⁻¹(V) is open for every open V in the codomain."""
    return continuity_check(domain, codomain, mapping).is_continuous


def is_continuous_by_closed_preimages(
    domain: FiniteTopologicalSpace,
    codomain: FiniteTopologicalSpace,
    mapping: Mapping[X, Y],
) -> bool:
    """Check the equivalent criterion that closed-set preimages are closed."""
    _validate_map(domain, codomain, mapping)
    return all(
        is_closed(domain, preimage(mapping, closed))
        for closed in closed_sets(codomain)
    )


def is_continuous_at(
    domain: FiniteTopologicalSpace,
    codomain: FiniteTopologicalSpace,
    mapping: Mapping[X, Y],
    point: X,
) -> bool:
    """Check continuity at x using the neighborhood characterization."""
    _validate_map(domain, codomain, mapping)
    if point not in domain.universe:
        raise ValueError("The selected point must belong to the domain.")

    target_neighborhoods = neighborhoods(codomain, mapping[point])
    source_neighborhoods = neighborhoods(domain, point)
    for target in target_neighborhoods:
        if not any(
            image(mapping, source).issubset(target)
            for source in source_neighborhoods
        ):
            return False
    return True


def restrict_map(
    domain: FiniteTopologicalSpace,
    mapping: Mapping[X, Y],
    subset,
) -> tuple[FiniteTopologicalSpace, dict[X, Y]]:
    """Return the induced subspace on A and the restricted map f|A."""
    validation = domain.validate()
    if not validation.is_topology:
        raise ValueError(
            "The domain is not a valid topological space: "
            + " ".join(validation.errors)
        )
    selected = frozenset(subset)
    if not selected.issubset(domain.universe):
        raise ValueError("The restriction subset must be contained in X.")
    if frozenset(mapping) != domain.universe:
        raise ValueError("The map must be defined on exactly the domain.")
    induced = {
        open_set.intersection(selected)
        for open_set in domain.open_sets
    }
    subspace = FiniteTopologicalSpace(selected, induced)
    return subspace, {point: mapping[point] for point in selected}


def is_homeomorphism(
    domain: FiniteTopologicalSpace,
    codomain: FiniteTopologicalSpace,
    mapping: Mapping[X, Y],
) -> bool:
    """Check bijectivity and continuity in both directions."""
    _validate_map(domain, codomain, mapping)
    if not is_bijective(mapping, codomain.universe):
        return False
    inverse = inverse_bijection(mapping, codomain.universe)
    return (
        is_continuous(domain, codomain, mapping)
        and is_continuous(codomain, domain, inverse)
    )


__all__ = [
    "ContinuityCheck",
    "continuity_check",
    "is_continuous",
    "is_continuous_at",
    "is_continuous_by_closed_preimages",
    "is_homeomorphism",
    "restrict_map",
]
