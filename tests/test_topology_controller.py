
import unittest

from topolab.services.topology_controller import TopologyController


class TestTopologyController(unittest.TestCase):

    def setUp(self):
        self.controller = TopologyController()

    def test_valid_topology(self):
        result = self.controller.validateTopology(
            "a, b, c",
            "∅\n{a}\n{a,b}\nX",
        )
        self.assertTrue(result["isTopology"])

    def test_invalid_topology(self):
        result = self.controller.validateTopology(
            "a, b, c",
            "∅\n{a}\n{b}\nX",
        )
        self.assertFalse(result["isTopology"])

    def test_invalid_element(self):
        result = self.controller.validateTopology(
            "a, b",
            "∅\n{c}\nX",
        )
        self.assertFalse(result["ok"])

    def test_subset_analysis(self):
        result = self.controller.analyzeSubset(
            "a, b, c",
            "∅\n{a}\n{a,b}\nX",
            "{b}",
        )

        self.assertTrue(result["ok"])
        self.assertEqual(result["interior"], "∅")
        self.assertEqual(result["closure"], "{b, c}")
        self.assertEqual(result["boundary"], "{b, c}")

    def test_reject_invalid_topology_for_analysis(self):
        result = self.controller.analyzeSubset(
            "a, b, c",
            "∅\n{a}\n{b}\nX",
            "{a}",
        )
        self.assertFalse(result["ok"])


    def test_closed_family_operations(self):
        result = self.controller.analyzeClosedFamily(
            "a, b, c",
            "∅\n{a}\n{a,b}\nX",
            "∅\n{c}\n{b,c}",
        )
        self.assertTrue(result["ok"])
        self.assertTrue(result["allMembersClosed"])
        self.assertEqual(result["intersection"], "∅")
        self.assertEqual(result["union"], "{b, c}")
        self.assertTrue(result["intersectionClosed"])
        self.assertTrue(result["unionClosed"])

    def test_continuity_controller_checks_open_preimages(self):
        result = self.controller.analyzeContinuity(
            "a,b,c", "∅\n{a}\nX",
            "0,1", "∅\n{0}\nY",
            "a:0,b:1,c:1",
        )
        self.assertTrue(result["ok"])
        self.assertTrue(result["isContinuous"])
        self.assertEqual(result["openPreimages"][1]["preimage"], "{a}")

    def test_homeomorphism_controller_checks_both_directions(self):
        result = self.controller.analyzeHomeomorphism(
            "a,b", "∅\n{a}\nX",
            "0,1", "∅\n{0}\nY",
            "a:0,b:1",
        )
        self.assertTrue(result["ok"])
        self.assertTrue(result["isHomeomorphism"])

    def test_restricted_map_controller_constructs_subspace_topology(self):
        result = self.controller.analyzeRestrictedMap(
            "a,b,c", "∅\n{a}\nX",
            "0,1", "∅\n{0}\nY",
            "a:0,b:1,c:1", "a,b",
        )
        self.assertTrue(result["ok"])
        self.assertTrue(result["isContinuous"])
        self.assertEqual(result["subspaceTopology"], ["∅", "{a}", "{a, b}"])

    def test_continuity_controller_rejects_incomplete_map(self):
        result = self.controller.analyzeContinuity(
            "a,b", "∅\nX", "0,1", "∅\nY", "a:0"
        )
        self.assertFalse(result["ok"])


if __name__ == "__main__":
    unittest.main()
