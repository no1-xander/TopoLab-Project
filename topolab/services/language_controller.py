"""Load TopoLab interface translations and expose them to QML."""
from __future__ import annotations

import json
import re
from pathlib import Path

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
        prefixes = self._pages.get("prefixes", {})
        line_error = re.fullmatch(r"Line (\d+): (.*)", source) if self._language in {"ar", "fr"} else None
        if line_error and self._language == "fr":
            detail = line_error.group(2)
            translated_detail = str(ui.get(detail, detail))
            if translated_detail == detail:
                repeated = re.fullmatch(r"distance d\((.*), (.*)\) is repeated\.", detail)
                outside = re.fullmatch(r"(.+) does not belong to X\.", detail)
                if repeated:
                    translated_detail = "La distance d(" + repeated.group(1) + ", " + repeated.group(2) + ") est répétée."
                elif outside:
                    translated_detail = outside.group(1) + " n’appartient pas à X."
                else:
                    translated_detail = {
                        "empty elements are not allowed.": "Les éléments vides ne sont pas autorisés.",
                        "duplicate elements were found.": "Des éléments en double ont été trouvés.",
                        "use the format point, point, distance.": "Utilisez le format point, point, distance.",
                        "both points must belong to X.": "Les deux points doivent appartenir à X.",
                        "distance must be a real number.": "La distance doit être un nombre réel.",
                        "distance must be finite.": "La distance doit être finie.",
                    }.get(detail, translated_detail)
            translated = "Ligne " + line_error.group(1) + " : " + translated_detail
        elif line_error:
            detail = line_error.group(2)
            translated_detail = str(ui.get(detail, detail))
            if translated_detail == detail:
                line_messages = (
                    (r"distance d\((.*), (.*)\) is repeated\.", lambda m: "المسافة d(" + m.group(1) + ", " + m.group(2) + ") مكررة."),
                    (r"(.+) does not belong to X\.", lambda m: "العناصر " + m.group(1) + " لا تنتمي إلى X."),
                )
                for pattern, formatter in line_messages:
                    match = re.fullmatch(pattern, detail)
                    if match:
                        translated_detail = formatter(match)
                        break
                else:
                    suffix_translations = {
                        "empty elements are not allowed.": "لا يُسمح بعناصر فارغة.",
                        "duplicate elements were found.": "تم العثور على عناصر مكررة.",
                        "use the format point, point, distance.": "استعمل الصيغة: نقطة، نقطة، مسافة.",
                        "both points must belong to X.": "يجب أن تنتمي النقطتان إلى X.",
                        "distance must be a real number.": "يجب أن تكون المسافة عددًا حقيقيًا.",
                        "distance must be finite.": "يجب أن تكون المسافة منتهية.",
                    }
                    translated_detail = suffix_translations.get(detail, detail)
            translated = "السطر " + line_error.group(1) + ": " + translated_detail
        else:
            translated = str(ui.get(source, source))
            if translated == source and self._language == "fr":
                field_names = {"Set A": "Ensemble A", "Set B": "Ensemble B", "Universe E": "Ensemble universel E"}
                dynamic_messages = (
                    (r"(.+): use balanced braces, for example \{a, b\}\.", lambda m: field_names.get(m.group(1), m.group(1)) + " : utilisez des accolades équilibrées, par exemple {a, b}."),
                    (r"(.+): an element is missing\.", lambda m: field_names.get(m.group(1), m.group(1)) + " : un élément est manquant."),
                    (r"(.+): invalid element label (.+)\. Use letters, numbers, or underscores\.", lambda m: field_names.get(m.group(1), m.group(1)) + " : l’étiquette « " + m.group(2) + " » est invalide. Utilisez des lettres, des chiffres ou des tirets bas."),
                    (r"(.+): duplicate elements are not allowed\.", lambda m: field_names.get(m.group(1), m.group(1)) + " : les éléments en double ne sont pas autorisés."),
                    (r"The power set is limited to (\d+) elements in this interactive view \(2\^n subsets\)\.", lambda m: "Dans cette vue interactive, l’ensemble des parties est limité à " + m.group(1) + " éléments (2^n sous-ensembles)."),
                    (r"The power set contains (\d+) subsets, including ∅ and A \(2\^(\d+) = (\d+)\)\.", lambda m: "L’ensemble des parties contient " + m.group(1) + " sous-ensembles, y compris ∅ et A (2^" + m.group(2) + " = " + m.group(3) + ")."),
                    (r"(.+) contains elements outside X: (.+)\.", lambda m: m.group(1) + " contient des éléments qui n’appartiennent pas à X : " + m.group(2) + "."),
                    (r"M2 fails for (.+): d\((.+), (.+)\) = (.+) but d\((.+), (.+)\) = (.+)\.", lambda m: "M2 n’est pas vérifiée pour " + m.group(1) + " : d(" + m.group(2) + ", " + m.group(3) + ") = " + m.group(4) + " alors que d(" + m.group(5) + ", " + m.group(6) + ") = " + m.group(7) + "."),
                )
                for pattern, formatter in dynamic_messages:
                    match = re.fullmatch(pattern, source)
                    if match:
                        translated = formatter(match)
                        break
            if translated == source and self._language == "ar":
                dynamic_messages = (
                    (r"(.+): use balanced braces, for example \{a, b\}\.", lambda m: {"Set A": "المجموعة A", "Set B": "المجموعة B", "Universe E": "المجموعة الكلية E"}.get(m.group(1), m.group(1)) + ": استعمل أقواسًا معقوفة متوازنة، مثل {a, b}."),
                    (r"(.+): an element is missing\.", lambda m: {"Set A": "المجموعة A", "Set B": "المجموعة B", "Universe E": "المجموعة الكلية E"}.get(m.group(1), m.group(1)) + ": يوجد عنصر مفقود."),
                    (r"(.+): invalid element label (.+)\. Use letters, numbers, or underscores\.", lambda m: {"Set A": "المجموعة A", "Set B": "المجموعة B", "Universe E": "المجموعة الكلية E"}.get(m.group(1), m.group(1)) + ": تسمية العنصر " + m.group(2) + " غير صالحة. استعمل حروفًا أو أرقامًا أو شرطات سفلية."),
                    (r"(.+): duplicate elements are not allowed\.", lambda m: {"Set A": "المجموعة A", "Set B": "المجموعة B", "Universe E": "المجموعة الكلية E"}.get(m.group(1), m.group(1)) + ": لا يُسمح بالعناصر المكررة."),
                    (r"The power set is limited to (\d+) elements in this interactive view \(2\^n subsets\)\.", lambda m: "تقتصر مجموعة الأجزاء في هذا العرض التفاعلي على " + m.group(1) + " عناصر (أي 2^n مجموعة جزئية)."),
                    (r"The power set contains (\d+) subsets, including ∅ and A \(2\^(\d+) = (\d+)\)\.", lambda m: "تحتوي مجموعة الأجزاء على " + m.group(1) + " مجموعة جزئية، بما فيها ∅ وA، لأن 2^" + m.group(2) + " = " + m.group(3) + "."),
                    (r"(.+) contains elements outside X: (.+)\.", lambda m: "تحتوي المجموعة " + m.group(1) + " على عناصر خارج X: " + m.group(2) + "."),
                    (r"Not closed under unions: (.+) ∪ (.+) = (.+), which is missing\.", lambda m: "لا تنغلق العائلة تحت الاتحاد: " + m.group(1) + " ∪ " + m.group(2) + " = " + m.group(3) + "؛ فالمجموعة الناتجة غير موجودة."),
                    (r"Not closed under intersections: (.+) ∩ (.+) = (.+), which is missing\.", lambda m: "لا تنغلق العائلة تحت التقاطع: " + m.group(1) + " ∩ " + m.group(2) + " = " + m.group(3) + "؛ فالمجموعة الناتجة غير موجودة."),
                    (r"M2 fails for (.+): d\((.+), (.+)\) = (.+) but d\((.+), (.+)\) = (.+)\.", lambda m: "لا تتحقق M2 عند " + m.group(1) + ": d(" + m.group(2) + ", " + m.group(3) + ") = " + m.group(4) + " بينما d(" + m.group(5) + ", " + m.group(6) + ") = " + m.group(7) + "."),
                )
                for pattern, formatter in dynamic_messages:
                    match = re.fullmatch(pattern, source)
                    if match:
                        translated = formatter(match)
                        break
            if translated == source:
                for prefix, replacement in prefixes.items():
                    if source.startswith(prefix):
                        translated = str(replacement) + source[len(prefix):]
                        break
        if self._language != "ar" or not any("\u0600" <= char <= "\u06ff" for char in translated):
            return translated
        # Unicode LRI/PDI isolate Latin words, identifiers, and compact formula runs
        # inside Arabic paragraphs without changing the underlying mathematical text.
        lri, pdi = "\u2066", "\u2069"
        pattern = re.compile(r"(?:[\(\[][^(\)\[\]\n]{1,100}[\)\]]|\{[^{}\n]{1,100}\}|[A-Za-z0-9α-ωΑ-Ωℝℕℤℚℂ∅∂ΣΠτ∈∉⊆⊂∪∩∀∃∑∏∫∞√≤≥≠≈→↦×][A-Za-z0-9α-ωΑ-Ωℝℕℤℚℂ∅∂ΣΠτ∈∉⊆⊂∪∩∀∃∑∏∫∞√≤≥≠≈→↦×_./:+<>=()\[\]{},;|%*^'’′₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹− -]*)")
        def isolate(match: re.Match[str]) -> str:
            fragment = match.group(0)
            core = fragment.rstrip(" \t.,;:!?،؛")
            if not core:
                return fragment
            return lri + core + pdi + fragment[len(core):]

        return pattern.sub(isolate, translated)

    @Slot(str, result=bool)
    def hasArabicText(self, source: str) -> bool:
        """Return whether a displayed string contains Arabic script text."""
        return any("\u0600" <= char <= "\u06ff" for char in str(source or ""))

    @Slot(str, result=str)
    def isolateLtr(self, source: str) -> str:
        """Keep a mathematical or technical run left-to-right in Arabic UI text."""
        value = str(source or "")
        if self._language != "ar" or not value:
            return value
        return "\u2066" + value + "\u2069"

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
        self.languageChanged.emit()
