import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../theme/Palette.js" as Palette
import "../theme"

Button {
    id: root

    hoverEnabled: true
    activeFocusOnTab: true
    implicitWidth: Math.min(240, Math.max(88, contentItem.implicitWidth + leftPadding + rightPadding))
    implicitHeight: Math.max(42, contentItem.implicitHeight + topPadding + bottomPadding)
    padding: 10
    spacing: 8
    opacity: 1.0

    contentItem: Text {
        text: root.text
        color: !root.enabled ? Theme.buttonDisabledText
             : root.highlighted ? Theme.parchment
             : Theme.textPrimary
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
        color: !root.enabled ? Theme.buttonDisabledSurface
             : root.down ? Theme.terracottaPressed
             : root.highlighted ? (root.hovered ? Theme.terracottaHover : Theme.terracotta)
             : root.hovered ? Theme.panelSoft
             : Theme.panel
        border.width: root.activeFocus ? 2 : root.hovered ? 1.4 : 1
        border.color: root.activeFocus ? Theme.cyan
                    : !root.enabled ? Theme.buttonDisabledBorder
                    : root.highlighted || root.down || root.hovered ? Theme.terracottaBright
                    : Theme.border
        Behavior on color { ColorAnimation { duration: 125 } }
        Behavior on border.color { ColorAnimation { duration: 125 } }
        Behavior on border.width { NumberAnimation { duration: 100 } }
    }
}
