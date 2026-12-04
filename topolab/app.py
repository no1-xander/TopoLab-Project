"""Create and run the TopoLab Qt Quick application."""
from __future__ import annotations
import sys
from pathlib import Path
from PySide6.QtCore import QUrl, QStandardPaths
from PySide6.QtGui import QFont, QFontDatabase, QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtQuickControls2 import QQuickStyle
from topolab import __version__
from topolab.services.math_renderer import MathRenderer
from topolab.services.topology_controller import TopologyController
from topolab.services.basis_controller import BasisController
from topolab.services.set_controller import SetController
from topolab.services.metric_controller import MetricController
from topolab.services.exercise_controller import ExerciseController
from topolab.services.compactness_controller import CompactnessController
from topolab.services.navigation_controller import NavigationController
from topolab.services.appearance_controller import AppearanceController
from topolab.services.language_controller import LanguageController

PROJECT_ROOT = Path(__file__).resolve().parent.parent
QML_ENTRY_POINT = PROJECT_ROOT / "qml" / "Main.qml"
FONT_DIRECTORY = PROJECT_ROOT / "assets" / "fonts"


def load_application_fonts() -> None:
    """Register the fonts bundled with TopoLab."""
    font_files = [
        "Newsreader_14pt-Regular.ttf",
        "Newsreader_14pt-Bold.ttf",
        "PlusJakartaSans-Regular.ttf",
        "PlusJakartaSans-Bold.ttf",
        "ReadexPro[HEXP,wght].ttf",
    ]
    for filename in font_files:
        font_path = FONT_DIRECTORY / filename
        if not font_path.is_file():
            print(f"WARNING: Font file not found: {font_path}")
            continue
        font_id = QFontDatabase.addApplicationFont(str(font_path))
        if font_id == -1:
            print(f"WARNING: Could not load font: {filename}")


def main() -> int:
    """Start TopoLab and return the Qt event-loop exit code."""
    if not QML_ENTRY_POINT.is_file():
        print(f"ERROR: Could not find the QML entry point: {QML_ENTRY_POINT}")
        return 1

    # Use Qt Quick's clean Basic controls instead of platform-native Windows controls.
    QQuickStyle.setStyle("Basic")
    app = QGuiApplication(sys.argv)
    app.setApplicationName("TopoLab")
    app.setOrganizationName("TopoLab")
    app.setApplicationVersion(__version__)
    load_application_fonts()
    ui_font = QFont("Plus Jakarta Sans")
    ui_font.setPointSize(10.5)
    app.setFont(ui_font)
    engine = QQmlApplicationEngine()
    navigation_controller = NavigationController()
    appearance_controller = AppearanceController()
    language_controller = LanguageController()

    def apply_language_font() -> None:
        """Switch the application fallback font when the interface language changes."""
        font = QFont("Readex Pro" if language_controller.isRtl else "Plus Jakarta Sans")
        font.setPointSizeF(11.0 if language_controller.isRtl else 10.5)
        app.setFont(font)

    apply_language_font()
    language_controller.languageChanged.connect(apply_language_font)
    math_renderer = MathRenderer()
    topology_controller = TopologyController()
    basis_controller = BasisController()
    set_controller = SetController()
    metric_controller = MetricController()
    compactness_controller = CompactnessController()
    progress_directory = Path(QStandardPaths.writableLocation(QStandardPaths.AppDataLocation))
    exercise_controller = ExerciseController(progress_directory / "progress.json")
    engine.rootContext().setContextProperty("mathRenderer", math_renderer)
    engine.rootContext().setContextProperty("navigationController", navigation_controller)
    engine.rootContext().setContextProperty("appearanceController", appearance_controller)
    engine.rootContext().setContextProperty("languageController", language_controller)
    engine.rootContext().setContextProperty(
        "topologyController", topology_controller
    )
    engine.rootContext().setContextProperty(
        "basisController", basis_controller
    )
    engine.rootContext().setContextProperty(
        "setController", set_controller
    )
    engine.rootContext().setContextProperty(
        "metricController", metric_controller
    )
    engine.rootContext().setContextProperty(
        "compactnessController", compactness_controller
    )
    engine.rootContext().setContextProperty(
        "exerciseController", exercise_controller
    )
    engine.load(QUrl.fromLocalFile(str(QML_ENTRY_POINT)))
    if not engine.rootObjects():
        print("ERROR: Qt could not load qml/Main.qml. Check the QML errors above.")
        return 1
    root_window = engine.rootObjects()[0]
    root_window.installEventFilter(navigation_controller)
    return app.exec()
