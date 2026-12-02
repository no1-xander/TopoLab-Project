from pathlib import Path

from topolab.services.exercise_controller import ExerciseController


def test_complete_spaces_theory_exposes_definitions_and_all_eight_proofs(tmp_path: Path):
    controller = ExerciseController(tmp_path / "progress.json")
    lessons = controller.completeMetricLessons
    identifiers = {lesson["identifier"] for lesson in lessons}
    assert len(lessons) == 12
    assert "definition-cauchy-sequence" in identifiers
    assert "definition-complete-metric-space" in identifiers
    assert "convergent_implies_cauchy" in identifiers
    assert "closed_subset_complete" in identifiers


def test_sheet_n3_is_available_without_replacing_compact_spaces(tmp_path: Path):
    controller = ExerciseController(tmp_path / "progress.json")
    controller.setSheet("N3")
    assert [exercise["id"] for exercise in controller.exercises] == [
        "n3-e1", "n3-e2", "n3-e3"
    ]
    assert controller.currentExercise["sheet"] == "N3"
    controller.setSheet("CH3")
    assert len(controller.exercises) == 10
    assert controller.currentExercise["sheet"] == "CH3"
