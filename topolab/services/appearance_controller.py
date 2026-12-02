"""Persistent appearance preferences shared by every QML component."""
from __future__ import annotations

from PySide6.QtCore import QObject, Property, QSettings, Signal, Slot


class AppearanceController(QObject):
    """Store and expose interface text scale and language preference."""

    uiScaleChanged = Signal()
    languageChanged = Signal()

    def __init__(self) -> None:
        super().__init__()
        self._settings = QSettings()
        self._ui_scale = float(
            self._settings.value("appearance/text_scale", 1.0, type=float)
        )
        self._ui_scale = min(1.15, max(0.85, self._ui_scale))
        saved_language = str(self._settings.value("appearance/language", "en"))
        self._language = saved_language if saved_language in {"en", "fr", "ar"} else "en"

    @Property(float, notify=uiScaleChanged)
    def uiScale(self) -> float:
        return self._ui_scale

    @Slot(float)
    def setUiScale(self, value: float) -> None:
        normalized = round(min(1.15, max(0.85, float(value))) / 0.05) * 0.05
        if abs(normalized - self._ui_scale) < 0.001:
            return
        self._ui_scale = normalized
        self._settings.setValue("appearance/text_scale", self._ui_scale)
        self.uiScaleChanged.emit()

    @Property(str, notify=languageChanged)
    def languageCode(self) -> str:
        return self._language

    @Slot(str)
    def setLanguage(self, language: str) -> None:
        normalized = str(language).lower()
        if normalized not in {"en", "fr", "ar"} or normalized == self._language:
            return
        self._language = normalized
        self._settings.setValue("appearance/language", self._language)
        self.languageChanged.emit()
