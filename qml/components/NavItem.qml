import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../theme/Palette.js" as Palette
import "../theme" as Theme
import "."

Item {
    id: root
    LayoutMirroring.enabled: languageController.isRtl
    LayoutMirroring.childrenInherit: true

    property string label: languageController.languageCode && languageController.translate("Navigation item")
    property string iconName: "shapes"
    property string glyph: ""
    property bool active: false
    property string tooltip: ""
    signal activated()

    implicitWidth: 224
    implicitHeight: Math.max(48, navigationContent.implicitHeight + 14)
    opacity: enabled ? 1.0 : 0.48

    Rectangle {
        anchors.fill: parent
        radius: Palette.radiusMedium
        color: root.active ? Theme.selectedSurface : (mouseArea.containsMouse && root.enabled ? Theme.hoverSurface : "transparent")
        border.width: root.active || (mouseArea.containsMouse && root.enabled) || root.activeFocus ? 1 : 0
        border.color: root.activeFocus ? Theme.cyan : root.active ? Theme.selectedBorder : (mouseArea.containsMouse ? Theme.terracottaBright : "transparent")
        scale: mouseArea.pressed ? 0.985 : 1.0

        Rectangle {
            width: 3
            height: 25
            radius: 2
            anchors.left: parent.left
            anchors.leftMargin: 1
            anchors.verticalCenter: parent.verticalCenter
            color: Theme.cyan
            visible: root.active
        }

        RowLayout {
            id: navigationContent
            anchors.fill: parent
            anchors.leftMargin: 15
            anchors.rightMargin: 12
            spacing: 13

            Icon {
                Layout.preferredWidth: 24
                Layout.preferredHeight: 24
                name: root.iconName
                iconSize: 24
                iconOpacity: root.active ? 1.0 : 0.72
            }

            Text {
                Layout.fillWidth: true
                text: root.label
                color: root.active ? Theme.textPrimary : Theme.textSecondary
                font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                font.pixelSize: Palette.scaled(14, appearanceController.uiScale * languageController.fontScale)
                font.weight: root.active ? Font.DemiBold : Font.Medium
                verticalAlignment: Text.AlignVCenter
                wrapMode: Text.WordWrap
                elide: Text.ElideNone
            }
        }

        Behavior on color { ColorAnimation { duration: 150 } }
        Behavior on border.color { ColorAnimation { duration: 150 } }
        Behavior on scale { NumberAnimation { duration: 90 } }
    }

    MouseArea {
        id: mouseArea
        anchors.fill: parent
        hoverEnabled: true
        enabled: root.enabled
        cursorShape: enabled ? Qt.PointingHandCursor : Qt.ArrowCursor
        ToolTip.visible: containsMouse && root.tooltip.length > 0
        ToolTip.text: root.tooltip.length > 0 ? root.tooltip : root.label
        onClicked: root.activated()
    }
}
