"""Mouse side-button navigation for the TopoLab desktop window."""
from __future__ import annotations

from PySide6.QtCore import QEvent, QObject, Qt, Signal


class NavigationController(QObject):
    """Translate mouse Back/Forward buttons into QML navigation signals."""

    backRequested = Signal()
    forwardRequested = Signal()

    def eventFilter(self, watched: QObject, event: QEvent) -> bool:
        if event.type() == QEvent.Type.MouseButtonPress:
            button = event.button()
            if button == Qt.MouseButton.BackButton:
                self.backRequested.emit()
                return True
            if button == Qt.MouseButton.ForwardButton:
                self.forwardRequested.emit()
                return True
        return super().eventFilter(watched, event)
