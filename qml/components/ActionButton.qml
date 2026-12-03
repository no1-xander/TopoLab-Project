import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../theme/Palette.js" as Palette
import "../theme"
import "."

Item {
    id: root

    property string label: languageController.languageCode && languageController.translate("Continue")
    property string iconName: ""
    property bool primary: false
    property bool compact: false
    property string tooltip: ""
    // Use Item's inherited enabled property so callers can disable this control
    // without shadowing Qt Quick's built-in property.
    property int horizontalPadding: compact ? 15 : 20
    signal clicked()

    activeFocusOnTab: true
    Keys.onPressed: function(event) {
        if (event.key === Qt.Key_Return || event.key === Qt.Key_Enter || event.key === Qt.Key_Space) {
            root.clicked()
            event.accepted = true
        }
    }

    // Keep the control geometry predictable as the interface text changes size.
    property int minimumButtonWidth: compact ? 88 : 112
    property int maximumButtonWidth: compact ? 260 : 320
    implicitWidth: Math.max(minimumButtonWidth, Math.min(maximumButtonWidth, buttonContent.implicitWidth + horizontalPadding * 2))
    implicitHeight: Math.max(compact ? 40 : 48, buttonContent.implicitHeight + 16)
    Layout.minimumWidth: minimumButtonWidth
    Layout.maximumWidth: maximumButtonWidth
    opacity: 1.0

    Rectangle {
        id: surface
        anchors.fill: parent
        radius: Palette.radiusMedium
        color: !root.enabled
               ? Theme.buttonDisabledSurface
               : root.primary
                 ? (mouseArea.pressed ? Theme.terracottaPressed : mouseArea.containsMouse ? Theme.terracottaHover : Theme.terracotta)
                 : (mouseArea.pressed ? Theme.panelSoft : mouseArea.containsMouse ? Theme.panelRaised : Theme.panel)
        border.width: root.activeFocus ? 2 : root.primary ? 0 : 1
        border.color: root.activeFocus ? Theme.cyan
                    : !root.enabled ? Theme.buttonDisabledBorder
                    : root.primary ? "transparent"
                    : (mouseArea.containsMouse ? Theme.terracottaBright : Theme.border)
        scale: mouseArea.pressed ? 0.985 : 1.0

        RowLayout {
            id: buttonContent
            anchors.centerIn: parent
            width: Math.min(parent.width - root.horizontalPadding * 2, implicitWidth)
            spacing: 9

            Icon {
                name: root.iconName
                iconSize: root.compact ? 17 : 20
                visible: root.iconName.length > 0
                Layout.alignment: Qt.AlignVCenter
            }

            Text {
                text: languageController.languageCode && languageController.translate(root.label)
                color: !root.enabled ? Theme.buttonDisabledText : root.primary ? Theme.parchment : Theme.textPrimary
                font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                font.pixelSize: Palette.scaled(root.compact ? 13 : 14, appearanceController.uiScale * languageController.fontScale)
                font.weight: Font.DemiBold
                horizontalAlignment: Text.AlignHCenter
                verticalAlignment: Text.AlignVCenter
                wrapMode: Text.WordWrap
                Layout.preferredWidth: Math.min(implicitWidth, root.maximumButtonWidth - root.horizontalPadding * 2 - (root.iconName.length > 0 ? 29 : 0))
                Layout.maximumWidth: root.maximumButtonWidth - root.horizontalPadding * 2 - (root.iconName.length > 0 ? 29 : 0)
                Layout.alignment: Qt.AlignVCenter
            }
        }

        Behavior on color { ColorAnimation { duration: 130 } }
        Behavior on border.color { ColorAnimation { duration: 130 } }
        Behavior on scale { NumberAnimation { duration: 90 } }
    }

    MouseArea {
        id: mouseArea
        anchors.fill: parent
        hoverEnabled: true
        enabled: root.enabled
        cursorShape: enabled ? Qt.PointingHandCursor : Qt.ArrowCursor
        ToolTip.visible: containsMouse && root.tooltip.length > 0
        ToolTip.text: root.tooltip
        onClicked: root.clicked()
    }
}
