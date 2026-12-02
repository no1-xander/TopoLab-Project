"""Load TopoLab interface translations and expose them to QML."""
from __future__ import annotations

import json
import re
from pathlib import Path

from PySide6.QtGui import QFont, QGuiApplication
from PySide6.QtCore import QObject, Property, QSettings, Signal, Slot

PROJECT_ROOT = Path(__file__).resolve().parents[2]
LANGUAGE_DIRECTORY = PROJECT_ROOT / "topolab" / "languages"


class LanguageController(QObject):
    """Provide safe, live UI translations while preserving unknown source text."""

    languageChanged = Signal()

    def __init__(self) -> None:
        super().__init__()
        self._settings = QSettings()
        saved = str(self._settings.value("appearance/language", "en"))
        self._language = saved if saved in {"en", "fr", "ar"} else "en"
        self._pages: dict = {}
        self._terms: dict = {}
        self._load_language()
        self._apply_application_font()

    def _apply_application_font(self) -> None:
        """Use a Windows Arabic-capable UI face and a modest Arabic size boost."""
        app = QGuiApplication.instance()
        if app is None:
            return
        font = QFont("Segoe UI" if self._language == "ar" else "Plus Jakarta Sans")
        font.setPointSizeF(11.0 if self._language == "ar" else 10.5)
        app.setFont(font)

    def _load_language(self) -> None:
        if self._language == "en":
            self._pages, self._terms = {}, {}
            return
        folder = LANGUAGE_DIRECTORY / ("french" if self._language == "fr" else "arabic")
        try:
            self._pages = json.loads((folder / "pages.json").read_text(encoding="utf-8"))
            self._terms = json.loads((folder / "terms.json").read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            print(f"WARNING: Could not load {self._language} translations: {error}")
            self._pages, self._terms = {}, {}

    @Property(str, notify=languageChanged)
    def languageCode(self) -> str:
        return self._language

    @Property(float, notify=languageChanged)
    def fontScale(self) -> float:
        """Slightly increase UI type size for Arabic glyph proportions and wrapping."""
        return 1.06 if self._language == "ar" else 1.0

    @Property(bool, notify=languageChanged)
    def isRtl(self) -> bool:
        return self._language == "ar"

    @Slot(str, result=str)
    def translate(self, source: str) -> str:
        if self._language == "en" or not source:
            return source
        ui = self._pages.get("ui", {})
        translated = str(ui.get(source, source))
        if translated == source:
            prefixes = self._pages.get("prefixes", {})
            for prefix, replacement in prefixes.items():
                if source.startswith(prefix):
                    translated = str(replacement) + source[len(prefix):]
                    break
        if self._language != "ar" or not any("\u0600" <= char <= "\u06ff" for char in translated):
            return translated
        # Unicode LRI/PDI isolate Latin words, identifiers, and compact formula runs
        # inside Arabic paragraphs without changing the underlying mathematical text.
        lri, pdi = "\u2066", "\u2069"
        pattern = re.compile(r"[A-Za-z0-9][A-Za-z0-9_./:+<>=≤≥∈∉⊆⊂∪∩{}(),;|%*^'’−-]*")
        return pattern.sub(lambda match: lri + match.group(0) + pdi, translated)

    @Slot(str, str, result=str)
    def term(self, category: str, key: str) -> str:
        """Return a localized mathematical term without changing notation."""
        group = self._terms.get(category, {})
        return str(group.get(key, key))

    @Slot(str)
    def setLanguage(self, language: str) -> None:
        normalized = str(language).lower()
        if normalized not in {"en", "fr", "ar"} or normalized == self._language:
            return
        self._language = normalized
        self._settings.setValue("appearance/language", normalized)
        self._load_language()
        self._apply_application_font()
        self.languageChanged.emit()
