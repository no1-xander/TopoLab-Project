
"""Bridge between the TopoLab mathematical engine and QML."""

from __future__ import annotations

import re

from PySide6.QtCore import QObject, Slot

from topolab.core.finite_spaces import FiniteTopologicalSpace
from topolab.core.chapter_two_theorems import check_closed_family_operations
from topolab.core.functions import continuity_check, is_homeomorphism, restrict_map
from itertools import combinations

from topolab.core.operators import (
    interior,
    closure,
    boundary,
    complement,
    is_open,
    is_closed,
    is_clopen,
    closed_sets,
    neighborhoods,
    accumulation_points,
    isolated_points,
    hausdorff_separation,
    is_hausdorff,
)


class TopologyController(QObject):
    """Parse mathematical input and expose topology operations to QML."""

    @staticmethod
    def _parse_elements(text: str) -> frozenset[str]:
        """Parse a universe such as a, b, c or {a,b,c}."""
        source = text.strip()

        if source.startswith("{") and source.endswith("}"):
            source = source[1:-1].strip()

        if not source:
            return frozenset()

        elements = [item.strip() for item in source.split(",")]

        if any(not item for item in elements):
            raise ValueError("Check the elements of X. An element is missing.")

        for item in elements:
            if not re.fullmatch(r"[A-Za-z0-9_]+", item):
                raise ValueError(f"Invalid element: {item}")

        if len(elements) != len(set(elements)):
            raise ValueError("The universe contains duplicate elements.")

        return frozenset(elements)

    @staticmethod
    def _parse_subset(
        text: str,
        universe: frozenset[str],
    ) -> frozenset[str]:
        """Parse a subset such as {a,b}, ∅, or X."""
        source = text.strip()

        if source in ("∅", "{}"):
            return frozenset()

        if source in ("X", "Y"):
            return universe

        if source.startswith("{") and source.endswith("}"):
            source = source[1:-1].strip()

        if not source:
            return frozenset()

        elements = [item.strip() for item in source.split(",")]

        if any(not item for item in elements):
            raise ValueError("Check the subset notation. An element is missing.")

        for item in elements:
            if not re.fullmatch(r"[A-Za-z0-9_]+", item):
                raise ValueError(f"Invalid element in subset: {item}")

        if len(elements) != len(set(elements)):
            raise ValueError("The subset contains duplicate elements.")

        result = frozenset(elements)

        if not result.issubset(universe):
            outside = result - universe
            raise ValueError(
                f"These elements are outside X: {', '.join(sorted(outside))}"
            )

        return result

    @classmethod
    def _parse_topology(
        cls,
        text: str,
        universe: frozenset[str],
    ) -> list[frozenset[str]]:
        """Read one open-set candidate per line."""
        lines = [line.strip() for line in text.splitlines() if line.strip()]

        if not lines:
            raise ValueError("Enter at least one proposed open set.")

        return [cls._parse_subset(line, universe) for line in lines]

    @staticmethod
    def _format_set(subset: frozenset[str]) -> str:
        """Format a set for display."""
        if not subset:
            return "∅"

        return "{" + ", ".join(sorted(subset)) + "}"

    @Slot(str, str, result="QVariantMap")
    def validateTopology(
        self,
        universe_text: str,
        topology_text: str,
    ) -> dict:
        """Validate a proposed topology and return a QML-friendly result."""
        try:
            universe = self._parse_elements(universe_text)
            open_sets = self._parse_topology(topology_text, universe)

            space = FiniteTopologicalSpace(universe, open_sets)
            validation = space.validate()

            return {
                "ok": True,
                "isTopology": validation.is_topology,
                "openSetCount": validation.open_set_count,
                "unionChecks": validation.union_checks,
                "intersectionChecks": validation.intersection_checks,
                "errors": list(validation.errors),
                "message": (
                    "The proposed family is a valid topology."
                    if validation.is_topology
                    else "The proposed family is not a topology."
                ),
            }

        except ValueError as error:
            return {
                "ok": False,
                "isTopology": False,
                "openSetCount": 0,
                "unionChecks": 0,
                "intersectionChecks": 0,
                "errors": [str(error)],
                "message": "Please check your mathematical input.",
            }

    @Slot(str, str, str, result="QVariantMap")
    def analyzeSubset(
        self,
        universe_text: str,
        topology_text: str,
        subset_text: str,
    ) -> dict:
        """Calculate the interior, closure, and boundary of A."""
        try:
            universe = self._parse_elements(universe_text)
            open_sets = self._parse_topology(topology_text, universe)

            space = FiniteTopologicalSpace(universe, open_sets)
            validation = space.validate()

            if not validation.is_topology:
                return {
                    "ok": False,
                    "errors": list(validation.errors),
                    "message": "Validate the topology before analyzing a subset.",
                }

            subset = self._parse_subset(subset_text, universe)

            return {
                "ok": True,
                "subset": self._format_set(subset),

                "interior": self._format_set(
                    interior(space, subset)
                ),
                "closure": self._format_set(
                    closure(space, subset)
                ),
                "boundary": self._format_set(
                    boundary(space, subset)
                ),
                "complement": self._format_set(
                    complement(space, subset)
                ),

                "isOpen": is_open(space, subset),
                "isClosed": is_closed(space, subset),
                "isClopen": is_clopen(space, subset),

                "accumulationPoints": self._format_set(
                    accumulation_points(space, subset)
                ),
                "isolatedPoints": self._format_set(
                    isolated_points(space, subset)
                ),

                "closedSets": [
                    self._format_set(item)
                    for item in sorted(
                        closed_sets(space),
                        key=lambda item: (len(item), tuple(sorted(item)))
                    )
                ],

                "message": "Subset analysis completed.",
                "errors": [],
            }

        except ValueError as error:
            return {
                "ok": False,
                "errors": [str(error)],
                "message": "Please check your mathematical input.",
            }

    @Slot(str, str, str, result="QVariantMap")
    def analyzePoint(
        self,
        universe_text: str,
        topology_text: str,
        point_text: str
    ) -> dict:
        try:
            universe = self._parse_elements(universe_text)
            open_sets = self._parse_topology(topology_text, universe)

            space = FiniteTopologicalSpace(universe, open_sets)
            validation = space.validate()

            if not validation.is_topology:
                raise ValueError(
                    "The proposed family is not a valid topology."
                )

            point_set = self._parse_subset(point_text, universe)

            if len(point_set) != 1:
                raise ValueError(
                    "Enter exactly one point, for example: a"
                )

            point = next(iter(point_set))

            result = neighborhoods(space, point)

            return {
                "ok": True,
                "point": point,
                "neighborhoods": [
                    self._format_set(item)
                    for item in sorted(
                        result,
                        key=lambda item: (len(item), tuple(sorted(item)))
                    )
                ],
                "message": "Neighborhood analysis completed.",
                "errors": [],
            }

        except ValueError as error:
            return {
                "ok": False,
                "neighborhoods": [],
                "errors": [str(error)],
                "message": "Please check your mathematical input.",
            }

    @Slot(str, str, result="QVariantMap")
    def analyzeHausdorff(
        self,
        universe_text: str,
        topology_text: str
    ) -> dict:
        try:
            universe = self._parse_elements(universe_text)
            open_sets = self._parse_topology(topology_text, universe)

            space = FiniteTopologicalSpace(universe, open_sets)
            validation = space.validate()

            if not validation.is_topology:
                raise ValueError(
                    "The proposed family is not a valid topology."
                )

            separations = []
            inseparable_pairs = []

            for first, second in combinations(
                sorted(universe), 2
            ):
                result = hausdorff_separation(
                    space, first, second
                )

                if result is None:
                    inseparable_pairs.append(
                        f"({first}, {second})"
                    )
                else:
                    first_open, second_open = result

                    separations.append({
                        "firstPoint": first,
                        "secondPoint": second,
                        "firstNeighborhood": self._format_set(
                            first_open
                        ),
                        "secondNeighborhood": self._format_set(
                            second_open
                        ),
                    })

            return {
                "ok": True,
                "isHausdorff": is_hausdorff(space),
                "separations": separations,
                "inseparablePairs": inseparable_pairs,
                "message": (
                    "The space is Hausdorff."
                    if is_hausdorff(space)
                    else "The space is not Hausdorff."
                ),
                "errors": [],
            }

        except ValueError as error:
            return {
                "ok": False,
                "isHausdorff": False,
                "separations": [],
                "inseparablePairs": [],
                "errors": [str(error)],
                "message": "Please check your mathematical input.",
            }
    @Slot(str, str, str, result="QVariantMap")
    def analyzeClosedFamily(self, universe_text, topology_text, family_text):
        """Check closedness of a supplied finite family and its union/intersection."""
        try:
            universe = self._parse_elements(universe_text)
            open_sets = self._parse_topology(topology_text, universe)
            space = FiniteTopologicalSpace(universe, open_sets)
            validation = space.validate()
            if not validation.is_topology:
                raise ValueError("The proposed family is not a valid topology.")
            family = self._parse_topology(family_text, universe)
            result = check_closed_family_operations(space, family)
            return {
                "ok": True,
                "allMembersClosed": result.all_members_closed,
                "intersection": self._format_set(result.intersection),
                "union": self._format_set(result.union),
                "intersectionClosed": result.intersection_closed,
                "unionClosed": result.union_closed,
                "message": "Finite closed-family check completed.",
                "errors": [],
            }
        except ValueError as error:
            return {
                "ok": False,
                "allMembersClosed": False,
                "intersection": "∅",
                "union": "∅",
                "intersectionClosed": False,
                "unionClosed": False,
                "message": "Please check the topology and closed family.",
                "errors": [str(error)],
            }

    @staticmethod
    def _parse_mapping(text, domain, codomain):
        mapping = {}
        for entry in text.split(","):
            item = entry.strip()
            if not item or ":" not in item:
                raise ValueError("Enter map entries as x:y, separated by commas.")
            source, target = (part.strip() for part in item.split(":", 1))
            if not re.fullmatch(r"[A-Za-z0-9_]+", source) or not re.fullmatch(r"[A-Za-z0-9_]+", target):
                raise ValueError("Map labels may contain only letters, numbers, and underscores.")
            if source in mapping:
                raise ValueError(f"The map contains a duplicate value for {source}.")
            mapping[source] = target
        if frozenset(mapping) != domain:
            raise ValueError("The map must define exactly one value for every domain point.")
        outside = frozenset(mapping.values()) - codomain
        if outside:
            raise ValueError("Map values outside the codomain: " + ", ".join(sorted(outside)))
        return mapping

    @Slot(str, str, str, str, str, result="QVariantMap")
    def analyzeContinuity(self, domain_text, domain_topology_text,
                          codomain_text, codomain_topology_text, mapping_text):
        """Expose open-preimage and closed-preimage continuity checks to QML."""
        try:
            domain = self._parse_elements(domain_text)
            codomain = self._parse_elements(codomain_text)
            source = FiniteTopologicalSpace(domain, self._parse_topology(domain_topology_text, domain))
            target = FiniteTopologicalSpace(codomain, self._parse_topology(codomain_topology_text, codomain))
            if not source.validate().is_topology or not target.validate().is_topology:
                raise ValueError("Both proposed families must be valid topologies.")
            mapping = self._parse_mapping(mapping_text, domain, codomain)
            result = continuity_check(source, target, mapping)
            return {
                "ok": True,
                "isContinuous": result.is_continuous,
                "openPreimages": [
                    {"openSet": self._format_set(open_set),
                     "preimage": self._format_set(preimage),
                     "isOpen": is_open}
                    for open_set, preimage, is_open in result.preimages
                ],
                "message": "Continuity check completed by open-set preimages.",
                "errors": [],
            }
        except ValueError as error:
            return {"ok": False, "isContinuous": False, "openPreimages": [],
                    "message": "Please check both spaces and the map.",
                    "errors": [str(error)]}

    @Slot(str, str, str, str, str, result="QVariantMap")
    def analyzeHomeomorphism(self, domain_text, domain_topology_text,
                             codomain_text, codomain_topology_text, mapping_text):
        """Check finite bijectivity and continuity in both directions."""
        try:
            domain = self._parse_elements(domain_text)
            codomain = self._parse_elements(codomain_text)
            source = FiniteTopologicalSpace(domain, self._parse_topology(domain_topology_text, domain))
            target = FiniteTopologicalSpace(codomain, self._parse_topology(codomain_topology_text, codomain))
            if not source.validate().is_topology or not target.validate().is_topology:
                raise ValueError("Both proposed families must be valid topologies.")
            mapping = self._parse_mapping(mapping_text, domain, codomain)
            result = is_homeomorphism(source, target, mapping)
            return {"ok": True, "isHomeomorphism": result,
                    "message": "Homeomorphism check completed.", "errors": []}
        except ValueError as error:
            return {"ok": False, "isHomeomorphism": False,
                    "message": "Please check both spaces and the map.",
                    "errors": [str(error)]}

    @Slot(str, str, str, str, str, str, result="QVariantMap")
    def analyzeRestrictedMap(self, domain_text, domain_topology_text,
                             codomain_text, codomain_topology_text,
                             mapping_text, subset_text):
        """Build the induced subspace and check continuity of the restricted map."""
        try:
            domain = self._parse_elements(domain_text)
            codomain = self._parse_elements(codomain_text)
            source = FiniteTopologicalSpace(domain, self._parse_topology(domain_topology_text, domain))
            target = FiniteTopologicalSpace(codomain, self._parse_topology(codomain_topology_text, codomain))
            if not source.validate().is_topology or not target.validate().is_topology:
                raise ValueError("Both proposed families must be valid topologies.")
            mapping = self._parse_mapping(mapping_text, domain, codomain)
            subset = self._parse_subset(subset_text, domain)
            subspace, restricted = restrict_map(source, mapping, subset)
            result = continuity_check(subspace, target, restricted)
            return {
                "ok": True, "isContinuous": result.is_continuous,
                "subspaceTopology": [
                    self._format_set(item) for item in sorted(
                        subspace.open_sets,
                        key=lambda item: (len(item), tuple(sorted(item)))
                    )
                ],
                "message": "Restricted-map continuity check completed.",
                "errors": [],
            }
        except ValueError as error:
            return {"ok": False, "isContinuous": False, "subspaceTopology": [],
                    "message": "Please check both spaces, the map and subset.",
                    "errors": [str(error)]}
