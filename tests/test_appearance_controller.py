from PySide6.QtCore import QSettings

from topolab.services.appearance_controller import AppearanceController


def test_light_mode_preference_is_persistent(tmp_path):
    controller = AppearanceController()
    controller._settings = QSettings(str(tmp_path / "appearance.ini"), QSettings.IniFormat)
    controller._is_light = False

    assert controller.isLight is False
    controller.setLightMode(True)
    assert controller.isLight is True
    assert controller._settings.value("appearance/light_mode", type=bool) is True

    controller.setLightMode(False)
    assert controller.isLight is False
    assert controller._settings.value("appearance/light_mode", type=bool) is False


def test_qml_theme_is_shared_and_appearance_toggle_is_exposed():
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    theme = (root / "qml" / "theme" / "Theme.qml").read_text(encoding="utf-8")
    main = (root / "qml" / "Main.qml").read_text(encoding="utf-8")
    manifest = (root / "pyproject.toml").read_text(encoding="utf-8")

    assert "singleton Theme 1.0 Theme.qml" in (root / "qml" / "theme" / "qmldir").read_text(encoding="utf-8")
    assert 'canvas: light ? "#F8EFE7"' in theme
    assert 'panel: light ? "#F2E5DA"' in theme
    assert 'diagramSurface: light ? "#F7EDE4" : "#352019"' in theme
    assert 'diagramInk: light ? "#29170F" : "#F8EDE4"' in theme
    assert "function setLightMode(enabled)" in theme
    assert '"qml/theme/Theme.qml"' in manifest
    assert '"qml/theme/qmldir"' in manifest
    assert 'import "theme"' in main
    assert 'import "theme" as Theme' not in main
    assert "Theme.setLightMode(appearanceController.isLight)" in main
    assert "appearanceController.setLightMode(!appearanceController.isLight)" in main
    for native_role in ("palette.window:", "palette.base:", "palette.text:", "palette.button:", "palette.buttonText:", "palette.highlight:"):
        assert native_role in main

    qml_files = list((root / "qml").rglob("*.qml"))
    color_names = (
        "canvas", "sidebar", "panel", "panelRaised", "panelSoft", "terracotta",
        "terracottaBright", "terracottaHover", "parchment", "parchmentMuted",
        "textPrimary", "textSecondary", "textDark", "cyan", "cyanSoft", "border",
        "success", "warning", "danger",
    )
    for qml_file in qml_files:
        source = qml_file.read_text(encoding="utf-8")
        if "Theme." in source:
            assert "as Theme" not in source, f"Theme singleton must not be hidden behind a directory alias in {qml_file}"
        for name in color_names:
            assert f"Palette.{name}" not in source, f"Static palette color remains in {qml_file}: {name}"
