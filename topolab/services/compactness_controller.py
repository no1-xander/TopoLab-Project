"""QML controller for finite-space compactness investigations.

The controller is deliberately a finite-instance laboratory. It exposes the
course's compactness definition (Hausdorff plus the open-cover property) and
keeps the finite open-cover fact visible as a separate result.
"""
from __future__ import annotations

from PySide6.QtCore import QObject, Slot

from topolab.core.compactness import (
    finite_intersection_property,
    is_compact,
    is_compact_subspace,
    is_open_cover_compact,
    subspace,
)
from topolab.core.finite_spaces import FiniteTopologicalSpace
from topolab.core.operators import is_closed, is_hausdorff
from topolab.services.topology_controller import TopologyController


class CompactnessController(QObject):
    """Parse finite topological spaces and expose Chapter 3 checks to QML."""

    _parse_elements = staticmethod(TopologyController._parse_elements)
    _parse_subset = staticmethod(TopologyController._parse_subset)
    _parse_topology = staticmethod(TopologyController._parse_topology)
    _format_set = staticmethod(TopologyController._format_set)

    @staticmethod
    def _build_space(universe_text: str, topology_text: str) -> FiniteTopologicalSpace:
        universe = CompactnessController._parse_elements(universe_text)
        open_sets = CompactnessController._parse_topology(topology_text, universe)
        space = FiniteTopologicalSpace(universe, open_sets)
        validation = space.validate()
        if not validation.is_topology:
            raise ValueError("The proposed family is not a topology: " + " ".join(validation.errors))
        return space

    @staticmethod
    def _error(message: str, errors: list[str] | None = None) -> dict:
        return {
            "ok": False,
            "message": message,
            "errors": errors or [message],
        }

    @Slot(str, str, result="QVariantMap")
    def analyzeSpace(self, universe_text: str, topology_text: str) -> dict:
        """Report Hausdorffness, open-cover compactness, and course compactness."""
        try:
            space = self._build_space(universe_text, topology_text)
            hausdorff = is_hausdorff(space)
            open_cover_compact = is_open_cover_compact(space)
            compact = is_compact(space)
            return {
                "ok": True,
                "isHausdorff": hausdorff,
                "isOpenCoverCompact": open_cover_compact,
                "isCompact": compact,
                "openSetCount": len(space.open_sets),
                "message": (
                    "The space is compact under Definition 3.4."
                    if compact else
                    "The space has the finite-subcover property, but is not compact under Definition 3.4 because it is not Hausdorff."
                ),
                "scopeNote": (
                    "Finite-instance result: every finite topological space is open-cover compact. "
                    "The course's compactness definition also requires Hausdorffness."
                ),
                "errors": [],
            }
        except ValueError as error:
            return self._error("Please check the space and its topology.", [str(error)])

    @Slot(str, str, str, result="QVariantMap")
    def analyzeSubset(self, universe_text: str, topology_text: str, subset_text: str) -> dict:
        """Construct the induced topology and check compactness/closedness of A."""
        try:
            space = self._build_space(universe_text, topology_text)
            selected = self._parse_subset(subset_text, space.universe)
            induced = subspace(space, selected)
            ambient_hausdorff = is_hausdorff(space)
            subset_closed = is_closed(space, selected)
            subset_compact = is_compact_subspace(space, selected)
            return {
                "ok": True,
                "subset": self._format_set(selected),
                "inducedTopology": [
                    self._format_set(item)
                    for item in sorted(induced.open_sets, key=lambda item: (len(item), tuple(sorted(item))))
                ],
                "ambientHausdorff": ambient_hausdorff,
                "isClosed": subset_closed,
                "isOpenCoverCompact": is_open_cover_compact(induced),
                "isCompact": subset_compact,
                "compactClosedTheoremApplies": ambient_hausdorff,
                "theoremConclusionVerified": (not ambient_hausdorff) or subset_closed,
                "message": (
                    "The ambient space is Hausdorff; the compact-subset-is-closed conclusion is verified."
                    if ambient_hausdorff and subset_compact and subset_closed else
                    "The compact-subset-is-closed theorem does not apply because the ambient space is not Hausdorff."
                    if not ambient_hausdorff else
                    "The subset analysis is complete. Inspect the separate compactness and closedness results."
                ),
                "scopeNote": (
                    "The induced topology is {U ∩ A : U is open in X}. "
                    "This computation is for the supplied finite space, not a proof for arbitrary spaces."
                ),
                "errors": [],
            }
        except ValueError as error:
            return self._error("Please check the space and subset.", [str(error)])

    @Slot(str, str, str, result="QVariantMap")
    def analyzeFIP(self, universe_text: str, topology_text: str, family_text: str) -> dict:
        """Check the finite-intersection property of a supplied finite closed family."""
        try:
            space = self._build_space(universe_text, topology_text)
            family = (
                self._parse_topology(family_text, space.universe)
                if family_text.strip() else []
            )
            result = finite_intersection_property(space, family)
            return {
                "ok": not result.errors,
                "allMembersClosed": not result.errors,
                "hasFIP": result.has_fip,
                "totalIntersection": self._format_set(result.total_intersection),
                "totalIntersectionNonempty": result.total_intersection_nonempty,
                "finiteIntersectionChecks": result.finite_intersection_checks,
                "errors": list(result.errors),
                "message": (
                    "The family has the finite-intersection property."
                    if result.has_fip and not result.errors else
                    "The family fails the finite-intersection property."
                    if not result.errors else
                    "Every family member must be a closed subset of X."
                ),
                "scopeNote": (
                    "This checks every nonempty subfamily of the finite family you entered. "
                    "It does not enumerate arbitrary infinite families."
                ),
            }
        except ValueError as error:
            return self._error("Please check the space and closed family.", [str(error)])
