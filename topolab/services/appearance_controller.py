"""Persistent appearance preferences shared by every QML component."""
from __future__ import annotations

from PySide6.QtCore import QObject, Property, QSettings, Signal, Slot


class AppearanceController(QObject):
    """Store and expose the user's interface text scale."""

    uiScaleChanged = Signal()
    themeChanged = Signal()

    def __init__(self) -> None:
        super().__init__()
        self._settings = QSettings()
        self._ui_scale = float(
            self._settings.value("appearance/text_scale", 1.0, type=float)
        )
        self._ui_scale = min(1.15, max(0.85, self._ui_scale))
        self._is_light = bool(self._settings.value("appearance/light_mode", False, type=bool))

    @Property(float, notify=uiScaleChanged)
    def uiScale(self) -> float:
        return self._ui_scale

    @Property(bool, notify=themeChanged)
    def isLight(self) -> bool:
        return self._is_light

    @Slot(bool)
    def setLightMode(self, enabled: bool) -> None:
        normalized = bool(enabled)
        if normalized == self._is_light:
            return
        self._is_light = normalized
        self._settings.setValue("appearance/light_mode", normalized)
        self.themeChanged.emit()

    @Slot(float)
    def setUiScale(self, value: float) -> None:
        normalized = round(min(1.15, max(0.85, float(value))) / 0.05) * 0.05
        if abs(normalized - self._ui_scale) < 0.001:
            return
        self._ui_scale = normalized
        self._settings.setValue("appearance/text_scale", self._ui_scale)
        self.uiScaleChanged.emit()
