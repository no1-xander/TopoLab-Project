from PySide6.QtCore import QSettings

from topolab.services.language_controller import LanguageController


def test_language_switching_loads_french_and_arabic_resources(tmp_path):
    controller = LanguageController()
    controller._settings = QSettings(str(tmp_path / "preferences.ini"), QSettings.IniFormat)
    controller._language = "en"
    controller._load_language()

    controller.setLanguage("fr")
    assert controller.languageCode == "fr"
    assert not controller.isRtl
    assert controller.translate("Overview") == "Vue d’ensemble"

    controller.setLanguage("ar")
    assert controller.languageCode == "ar"
    assert controller.isRtl
    assert controller.translate("Overview") == "نظرة عامة"
    assert controller.term("topology", "closure") == "الملاصقة"
    assert controller._settings.value("appearance/language") == "ar"

    controller.setLanguage("en")
    assert controller.languageCode == "en"
    assert not controller.isRtl
    assert controller.translate("Overview") == "Overview"


def test_unknown_or_mathematical_input_is_preserved(tmp_path):
    controller = LanguageController()
    controller._settings = QSettings(str(tmp_path / "preferences.ini"), QSettings.IniFormat)
    controller._language = "en"
    controller._load_language()
    controller.setLanguage("ar")

    assert controller.translate("A ⊆ X") == "A ⊆ X"
    assert controller.isolateLtr("d(x,y)<r") == "\u2066d(x,y)<r\u2069"
    assert controller.hasArabicText("مجموعة مفتوحة") is True
    assert controller.hasArabicText("d(x,y)<r") is False
    interval = controller.translate("Consider the intervals (0;1) and [0,1].")
    assert "\u2066(0;1)\u2069" in interval
    assert "\u2066[0,1]\u2069" in interval
    topological = controller.translate("On X=[0,1), consider τ={[0,α): 0≤α≤1}.")
    assert "\u2066τ={[0,α): 0≤α≤1}\u2069." in topological
    assert controller.translate("user-entered text") == "user-entered text"


def test_arabic_mixed_direction_text_isolated_and_font_scale_is_adjusted(tmp_path):
    controller = LanguageController()
    controller._settings = QSettings(str(tmp_path / "preferences.ini"), QSettings.IniFormat)
    controller._language = "en"
    controller._load_language()
    assert controller.fontScale == 1.0

    controller.setLanguage("ar")
    mixed = controller.translate("M1, M2, and M3 are satisfied. This is a metric space.")
    assert "\u2066" in mixed and "\u2069" in mixed
    assert controller.fontScale == 1.06
    assert controller.translate("A ⊆ X") == "A ⊆ X"



def test_arabic_translations_cover_visible_exercise_and_quiz_content(tmp_path):
    import re

    from topolab.data.exercise_bank import get_exercises
    from topolab.data.quiz_bank import get_quiz

    controller = LanguageController()
    controller._settings = QSettings(str(tmp_path / "preferences.ini"), QSettings.IniFormat)
    controller._language = "en"
    controller._load_language()
    controller.setLanguage("ar")
    ui = controller._pages["ui"]

    for exercise in get_exercises():
        for field in ("title", "topic", "statement"):
            assert exercise[field] in ui, f"Missing Arabic translation: {exercise[field]}"
        for field in ("parts", "solutions"):
            for source in exercise[field]:
                assert source in ui, f"Missing Arabic translation: {source}"

        for part_index in range(len(exercise["parts"])):
            quiz = get_quiz(exercise["id"], part_index)
            assert quiz is not None
            for field in ("question", "explanation"):
                assert quiz[field] in ui, f"Missing Arabic translation: {quiz[field]}"
            for option in quiz["options"]:
                # Leave notation-only alternatives unchanged; translate prose mixed with formulas.
                words = re.findall(r"[A-Za-z]{3,}", option)
                if any(word.lower() not in {"int", "max", "min", "sup", "inf"} for word in words):
                    assert option in ui, f"Missing Arabic quiz-option translation: {option}"


def test_arabic_translations_cover_complete_metric_theory_view(tmp_path):
    from topolab.services.exercise_controller import ExerciseController

    controller = LanguageController()
    controller._settings = QSettings(str(tmp_path / "preferences.ini"), QSettings.IniFormat)
    controller._language = "en"
    controller._load_language()
    controller.setLanguage("ar")
    ui = controller._pages["ui"]

    lessons = ExerciseController(tmp_path / "progress.json").completeMetricLessons
    assert len(lessons) == 12
    for lesson in lessons:
        for field in ("source", "title", "statement", "strategy", "conclusion"):
            assert lesson[field] in ui, f"Missing Arabic translation: {lesson[field]}"
        for field in ("assumptions", "steps"):
            for source in lesson[field]:
                assert source in ui, f"Missing Arabic translation: {source}"


def test_arabic_translation_covers_static_qml_keys_and_dynamic_line_errors(tmp_path):
    import re
    from pathlib import Path

    controller = LanguageController()
    controller._settings = QSettings(str(tmp_path / "preferences.ini"), QSettings.IniFormat)
    controller._language = "en"
    controller._load_language()
    controller.setLanguage("ar")
    ui = controller._pages["ui"]

    project_root = Path(__file__).resolve().parents[1]
    for qml_file in (project_root / "qml").rglob("*.qml"):
        source = qml_file.read_text(encoding="utf-8")
        for key in re.findall(r'languageController\.translate\(\s*"([^"]+)"\s*\)', source):
            assert key in ui, f"Missing Arabic QML translation in {qml_file}: {key}"

    line_error = controller.translate("Line 3: distance must be finite.")
    assert "السطر" in line_error
    assert "يجب أن تكون المسافة منتهية." in line_error

    repeated_distance = controller.translate("Line 2: distance d(a, b) is repeated.")
    assert "السطر" in repeated_distance
    assert "مكررة." in repeated_distance

    outside = controller.translate("Line 1: c does not belong to X.")
    assert "لا تنتمي إلى" in outside

    invalid_element = controller.translate("Invalid element: a!")
    assert "عنصر غير صالح" in invalid_element

    missing_union = controller.translate("Not closed under unions: {a} ∪ {b} = {a,b}, which is missing.")
    assert "لا تنغلق العائلة تحت الاتحاد" in missing_union

    symmetry_error = controller.translate("M2 fails for (a, b): d(a, b) = 1 but d(b, a) = 2.")
    assert "لا تتحقق" in symmetry_error
    assert "بينما" in symmetry_error


def test_arabic_set_toolkit_feedback_and_dynamic_validation_are_localized(tmp_path):
    from topolab.services.set_controller import SetController

    controller = LanguageController()
    controller._settings = QSettings(str(tmp_path / "preferences.ini"), QSettings.IniFormat)
    controller._language = "en"
    controller._load_language()
    controller.setLanguage("ar")

    sets = SetController()
    result = sets.calculate(0, "a,b", "b,c", "")
    assert "اكتمل الحساب" in controller.translate(result["message"])
    assert "تنتمي" in controller.translate(result["explanation"])

    missing = sets.calculate(0, "a,,b", "b", "")
    assert "عنصر مفقود" in controller.translate(missing["message"])

    invalid = sets.calculate(0, "a!", "b", "")
    assert "غير صالحة" in controller.translate(invalid["message"])

    oversized = sets.calculate(4, "a,b,c,d,e,f,g,h,i", "", "")
    assert "مجموعة الأجزاء" in controller.translate(oversized["message"])

    power = sets.calculate(4, "a,b", "", "")
    assert "تحتوي مجموعة الأجزاء" in controller.translate(power["explanation"])



def test_french_translations_cover_every_static_qml_key_and_dynamic_feedback(tmp_path):
    import re
    from pathlib import Path

    controller = LanguageController()
    controller._settings = QSettings(str(tmp_path / "preferences.ini"), QSettings.IniFormat)
    controller._language = "en"
    controller._load_language()
    controller.setLanguage("fr")
    ui = controller._pages["ui"]

    project_root = Path(__file__).resolve().parents[1]
    for qml_file in (project_root / "qml").rglob("*.qml"):
        source = qml_file.read_text(encoding="utf-8")
        for key in re.findall(r'languageController\.translate\("([^"]+)"\)', source):
            assert key in ui, f"Missing French QML translation in {qml_file}: {key}"

    assert controller.translate("Line 3: distance must be finite.") == "Ligne 3 : La distance doit être finie."
    assert "n’appartient pas à X" in controller.translate("Line 1: c does not belong to X.")
    assert "est répétée" in controller.translate("Line 2: distance d(a, b) is repeated.")
    assert "Ensemble A" in controller.translate("Set A: an element is missing.")
    assert "ensemble des parties" in controller.translate(
        "The power set contains 4 subsets, including ∅ and A (2^2 = 4)."
    )
    assert "Pas tout à fait" in controller.translate("Not quite. The correct answer is: 2")
    assert "Bonne réponse." in controller.translate("Correct. Well done.")


def test_action_controls_wrap_labels_without_eliding_them():
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    action = (root / "qml" / "components" / "ActionButton.qml").read_text(encoding="utf-8")
    hover = (root / "qml" / "components" / "HoverButton.qml").read_text(encoding="utf-8")
    navigation = (root / "qml" / "components" / "NavItem.qml").read_text(encoding="utf-8")

    assert "anchors.centerIn: parent" in action
    assert "width: Math.min(parent.width - root.horizontalPadding * 2, implicitWidth)" in action
    assert "Layout.preferredWidth: Math.min(implicitWidth" in action
    assert "horizontalAlignment: Text.AlignHCenter" in action
    assert "wrapMode: Text.WordWrap" in action
    assert "elide: Text.ElideRight" not in action
    assert "wrapMode: Text.WordWrap" in hover
    assert "elide: Text.ElideNone" in hover
    assert "wrapMode: Text.WordWrap" in navigation
    assert "elide: Text.ElideNone" in navigation



def test_exercise_toolbar_wraps_and_complete_spaces_uses_two_columns():
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    proof_lab = (root / "qml" / "pages" / "ProofLabPage.qml").read_text(encoding="utf-8")
    main = (root / "qml" / "Main.qml").read_text(encoding="utf-8")

    assert "Flow {" in proof_lab
    assert "width: Math.min(210, implicitWidth)" in proof_lab
    assert "GridLayout {" in proof_lab
    assert "contentWidth: availableWidth" in proof_lab
    assert "columns: 2" in proof_lab
    assert "Layout.columnSpan: 2" in proof_lab
    assert "Layout.alignment: Qt.AlignTop" in proof_lab
    assert "id: appInfoContent" in main
    assert "horizontalAlignment: Text.AlignHCenter" in main
    assert "wrapMode: Text.WordWrap" in main
