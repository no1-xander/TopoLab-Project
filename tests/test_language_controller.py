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
    assert controller.translate("user-entered text") == "user-entered text"
