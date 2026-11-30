import unittest

from topolab.core.finite_spaces import FiniteTopologicalSpace
from topolab.core.topology_identities import (
    check_boundary_characterization,
    check_closure_accumulation_identity,
    check_interior_closure_complement_identities,
)


class ClosureAndBoundaryIdentityTests(unittest.TestCase):
    def setUp(self):
        self.spaces = (
            FiniteTopologicalSpace(
                {"a", "b"}, [set(), {"a"}, {"a", "b"}]
            ),
            FiniteTopologicalSpace(
                {"a", "b", "c"},
                [set(), {"a"}, {"b"}, {"c"}, {"a", "b"},
                 {"a", "c"}, {"b", "c"}, {"a", "b", "c"}],
            ),
            FiniteTopologicalSpace(
                {"a", "b", "c"}, [set(), {"a", "b", "c"}]
            ),
        )

    def test_closure_is_set_union_accumulation_points(self):
        for space in self.spaces:
            for subset in self._all_subsets(space.universe):
                with self.subTest(space=space.open_sets, subset=subset):
                    result = check_closure_accumulation_identity(space, subset)
                    self.assertTrue(result.holds)
                    self.assertFalse(result.closure_only)
                    self.assertFalse(result.union_only)

    def test_both_complement_identities_hold(self):
        for space in self.spaces:
            for subset in self._all_subsets(space.universe):
                with self.subTest(space=space.open_sets, subset=subset):
                    result = check_interior_closure_complement_identities(space, subset)
                    self.assertTrue(result.interior_identity_holds)
                    self.assertTrue(result.closure_identity_holds)

    def test_boundary_has_intersection_characterization(self):
        for space in self.spaces:
            for subset in self._all_subsets(space.universe):
                with self.subTest(space=space.open_sets, subset=subset):
                    self.assertTrue(
                        check_boundary_characterization(space, subset).holds
                    )

    @staticmethod
    def _all_subsets(universe):
        elements = tuple(universe)
        for mask in range(1 << len(elements)):
            yield frozenset(
                element for index, element in enumerate(elements)
                if mask & (1 << index)
            )


if __name__ == "__main__":
    unittest.main()
