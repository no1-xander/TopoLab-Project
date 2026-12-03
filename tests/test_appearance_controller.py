from PySide6.QtCore import QSettings

from topolab.services.appearance_controller import AppearanceController


def test_light_mode_preference_is_persistent(tmp_path):
    controller = AppearanceController()
    controller._settings = QSettings(str(tmp_path / "appearance.ini"), QSettings.IniFormat)

    assert controller.isLight is False
    controller.setLightMode(True)
    assert controller.isLight is True
    assert controller._settings.value("appearance/light_mode", type=bool) is True

    controller.setLightMode(False)
    assert controller.isLight is False
    assert controller._settings.value("appearance/light_mode", type=bool) is False
