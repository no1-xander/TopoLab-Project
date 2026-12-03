import QtQuick
import QtQuick.Layouts
import "../theme/Palette.js" as Palette
import "../theme" as Theme

Rectangle {
    id: root

    property string eyebrow: languageController.languageCode && languageController.translate("LABEL")
    property string value: "—"
    property string detail: languageController.languageCode && languageController.translate("Description")
    property string glyph: "◈"
    property color accent: Theme.cyan

    Layout.fillWidth: true
    Layout.preferredHeight: Math.max(128, metricContent.implicitHeight + 30)
    radius: 16
    color: Theme.panel
    border.width: 1
    border.color: Theme.border

    Rectangle {
        width: 3
        height: 62
        radius: 2
        anchors.left: parent.left
        anchors.leftMargin: 1
        anchors.verticalCenter: parent.verticalCenter
        color: root.accent
    }

    ColumnLayout {
        id: metricContent
        anchors.fill: parent
        anchors.leftMargin: 18
        anchors.rightMargin: 16
        anchors.topMargin: 15
        anchors.bottomMargin: 14
        spacing: 5

        RowLayout {
            Layout.fillWidth: true
            Text {
                text: root.eyebrow.toUpperCase()
                wrapMode: Text.WordWrap
                Layout.fillWidth: true
                color: Theme.textSecondary
                font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                font.letterSpacing: 1.1
                font.weight: Font.DemiBold
            }
            Item { Layout.fillWidth: true }
            Text {
                text: root.glyph
                color: root.accent
                font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                font.pixelSize: Palette.scaled(19, appearanceController.uiScale * languageController.fontScale)
            }
        }

        Text {
            text: root.value
            color: Theme.textPrimary
            font.family: languageController.isRtl ? "Readex Pro" : Palette.displayFont
            font.pixelSize: Palette.scaled(28, appearanceController.uiScale * languageController.fontScale)
            font.weight: Font.Medium
            wrapMode: Text.WordWrap
            Layout.fillWidth: true
        }

        Text {
            text: root.detail
            color: Theme.textSecondary
            font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
            font.pixelSize: Palette.resultScaled(13, appearanceController.uiScale * languageController.fontScale)
            wrapMode: Text.WordWrap
            Layout.fillWidth: true
        }
    }
}
