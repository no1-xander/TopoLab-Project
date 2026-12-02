import QtQuick
import QtQuick.Layouts
import "../theme/Palette.js" as Palette

ColumnLayout {
    id: root
    property string eyebrow: languageController.languageCode && languageController.translate("TOPOLAB WORKSPACE")
    property string title: languageController.languageCode && languageController.translate("Page title")
    property string description: languageController.languageCode && languageController.translate("A short explanation of this area.")
    spacing: Palette.space3

    Text {
        text: languageController.languageCode && languageController.translate(root.eyebrow).toUpperCase()
        color: Palette.cyan
        font.family: languageController.isRtl ? "Segoe UI" : Palette.uiFont
        font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale)
        font.letterSpacing: 1.6
        font.weight: Font.DemiBold
        Layout.fillWidth: true
    }
    Text {
        text: languageController.languageCode && languageController.translate(root.title)
        color: Palette.textPrimary
        font.family: languageController.isRtl ? "Segoe UI" : Palette.displayFont
        font.pixelSize: Palette.scaled(Palette.titleSize, appearanceController.uiScale * languageController.fontScale)
        font.weight: Font.Medium
        lineHeight: 1.12
        wrapMode: Text.WordWrap
        Layout.fillWidth: true
    }
    Text {
        text: languageController.languageCode && languageController.translate(root.description)
        color: Palette.textSecondary
        font.family: languageController.isRtl ? "Segoe UI" : Palette.uiFont
        font.pixelSize: Palette.scaled(Palette.bodyLargeSize, appearanceController.uiScale * languageController.fontScale)
        lineHeight: 1.18
        wrapMode: Text.WordWrap
        Layout.fillWidth: true
    }
}
