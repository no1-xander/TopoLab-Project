from topolab.services.compactness_controller import CompactnessController


DISCRETE = "∅\n{a}\n{b}\n{c}\n{a,b}\n{a,c}\n{b,c}\nX"
INDISCRETE = "∅\nX"


def test_analyze_discrete_space_is_compact():
    result = CompactnessController().analyzeSpace("a,b,c", DISCRETE)
    assert result["ok"]
    assert result["isHausdorff"]
    assert result["isOpenCoverCompact"]
    assert result["isCompact"]


def test_analyze_indiscrete_space_separates_open_cover_compactness_from_compactness():
    result = CompactnessController().analyzeSpace("a,b", INDISCRETE)
    assert result["ok"]
    assert not result["isHausdorff"]
    assert result["isOpenCoverCompact"]
    assert not result["isCompact"]


def test_subset_analysis_returns_induced_topology_and_closedness():
    result = CompactnessController().analyzeSubset("a,b,c", DISCRETE, "{a,b}")
    assert result["ok"]
    assert result["inducedTopology"] == ["∅", "{a}", "{b}", "{a, b}"]
    assert result["isClosed"]
    assert result["isCompact"]
    assert result["compactClosedTheoremApplies"]


def test_singleton_subspace_of_indiscrete_space_is_compact():
    result = CompactnessController().analyzeSubset("a,b", INDISCRETE, "{a}")
    assert result["ok"]
    assert result["isCompact"]
    assert not result["ambientHausdorff"]
    assert not result["compactClosedTheoremApplies"]


def test_fip_controller_reports_intersection_and_check_count():
    result = CompactnessController().analyzeFIP(
        "a,b,c", DISCRETE, "{a,b}\n{a,c}\n{a}"
    )
    assert result["ok"]
    assert result["allMembersClosed"]
    assert result["hasFIP"]
    assert result["totalIntersection"] == "{a}"
    assert result["finiteIntersectionChecks"] == 7


def test_fip_controller_handles_empty_family_convention():
    result = CompactnessController().analyzeFIP("a,b", INDISCRETE, "")
    assert result["ok"]
    assert result["hasFIP"]
    assert result["totalIntersection"] == "{a, b}"
    assert result["finiteIntersectionChecks"] == 0


def test_fip_controller_rejects_nonclosed_members():
    result = CompactnessController().analyzeFIP("a,b", INDISCRETE, "{a}")
    assert not result["ok"]
    assert not result["allMembersClosed"]
    assert result["errors"]


def test_controller_rejects_invalid_topology_and_out_of_space_subset():
    invalid = CompactnessController().analyzeSpace("a,b", "∅\n{a}")
    outside = CompactnessController().analyzeSubset("a,b", INDISCRETE, "{z}")
    assert not invalid["ok"]
    assert not outside["ok"]
