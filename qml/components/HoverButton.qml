import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../theme/Palette.js" as Palette
import "../theme" as Theme

Button {
    id: root

    hoverEnabled: true
    activeFocusOnTab: true
    implicitWidth: Math.min(240, Math.max(88, contentItem.implicitWidth + leftPadding + rightPadding))
    implicitHeight: Math.max(42, contentItem.implicitHeight + topPadding + bottomPadding)
    padding: 10
    spacing: 8
    opacity: enabled ? 1.0 : 0.52

    contentItem: Text {
        text: root.text
        color: root.enabled ? Theme.textPrimary : Theme.textSecondary
        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
        font.pixelSize: Palette.scaled(13, appearanceController.uiScale * languageController.fontScale)
        font.weight: Font.DemiBold
        horizontalAlignment: Text.AlignHCenter
        verticalAlignment: Text.AlignVCenter
        wrapMode: Text.WordWrap
        elide: Text.ElideNone
        minimumPixelSize: font.pixelSize
    }

    background: Rectangle {
        radius: 9
        color: !root.enabled ? Theme.panel
             : root.down ? Theme.terracotta
             : root.highlighted ? (root.hovered ? Theme.terracottaHover : Theme.terracotta)
             : root.hovered ? Theme.panelSoft
             : Theme.panelRaised
        border.width: root.activeFocus || root.hovered ? 1.4 : 1
        border.color: root.activeFocus ? Theme.cyan
                    : root.highlighted || root.down ? Theme.terracottaBright
                    : root.hovered ? Theme.terracottaBright
                    : Theme.border
        Behavior on color { ColorAnimation { duration: 125 } }
        Behavior on border.color { ColorAnimation { duration: 125 } }
        Behavior on border.width { NumberAnimation { duration: 100 } }
    }
}
