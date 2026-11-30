"""Relations between finite topologies and the cofinite construction."""
from __future__ import annotations

from dataclasses import dataclass
from collections.abc import Iterable, Hashable

from .finite_spaces import FiniteTopologicalSpace
from .sets import power_set


@dataclass(frozen=True)
class TopologyComparison:
    first_is_finer: bool
    first_is_coarser: bool
    open_sets_only_in_first: frozenset
    open_sets_only_in_second: frozenset


def compare_topologies(
    first: FiniteTopologicalSpace,
    second: FiniteTopologicalSpace,
) -> TopologyComparison:
    """Compare two topologies on the same underlying set.

    The first topology is finer than the second exactly when every open set
    of the second is open in the first.
    """
    for label, space in (("first", first), ("second", second)):
        validation = space.validate()
        if not validation.is_topology:
            raise ValueError(f"The {label} family is not a topology: " + " ".join(validation.errors))
    if first.universe != second.universe:
        raise ValueError("Topologies can be compared only on the same underlying set.")
    first_only = first.open_sets - second.open_sets
    second_only = second.open_sets - first.open_sets
    return TopologyComparison(
        second.open_sets.issubset(first.open_sets),
        first.open_sets.issubset(second.open_sets),
        first_only,
        second_only,
    )


def cofinite_topology_on_finite_set(
    elements: Iterable[Hashable],
    max_points: int = 12,
) -> FiniteTopologicalSpace:
    """Construct the cofinite topology on an explicitly finite set.

    On a finite underlying set every complement is finite, so this topology
    is exactly the discrete topology, as noted in Chapter 2 Example 2.4.
    """
    universe = frozenset(elements)
    if not universe:
        raise ValueError("The course defines a topological space on a nonempty set.")
    if len(universe) > max_points:
        raise ValueError(
            f"The finite cofinite-topology explorer is limited to {max_points} points."
        )
    return FiniteTopologicalSpace(universe, power_set(universe))


__all__ = [
    "TopologyComparison", "cofinite_topology_on_finite_set",
    "compare_topologies",
]
