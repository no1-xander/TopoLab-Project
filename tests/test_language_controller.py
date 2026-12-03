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
