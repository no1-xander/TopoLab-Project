import QtQuick
import QtQuick.Layouts
import "../theme/Palette.js" as Palette
import "../theme" as Theme

ColumnLayout {
    id: root
    property string eyebrow: languageController.languageCode && languageController.translate("TOPOLAB WORKSPACE")
    property string title: languageController.languageCode && languageController.translate("Page title")
    property string description: languageController.languageCode && languageController.translate("A short explanation of this area.")
    spacing: languageController.isRtl ? Palette.space4 : Palette.space3

    Text {
        text: languageController.languageCode && languageController.translate(root.eyebrow).toUpperCase()
        color: Theme.cyan
        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
        font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale)
        font.letterSpacing: languageController.isRtl ? 0 : 1.6
        font.weight: Font.DemiBold
        Layout.fillWidth: true
    }
    Text {
        text: languageController.languageCode && languageController.translate(root.title)
        color: Theme.textPrimary
        font.family: languageController.isRtl ? "Readex Pro" : Palette.displayFont
        font.pixelSize: Palette.scaled(Palette.titleSize, appearanceController.uiScale * languageController.fontScale)
        font.weight: Font.Medium
        lineHeight: languageController.isRtl ? 1.28 : 1.12
        wrapMode: Text.WordWrap
        Layout.fillWidth: true
    }
    Text {
        text: languageController.languageCode && languageController.translate(root.description)
        color: Theme.textSecondary
        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
        font.pixelSize: Palette.scaled(Palette.bodyLargeSize, appearanceController.uiScale * languageController.fontScale)
        lineHeight: languageController.isRtl ? 1.34 : 1.18
        wrapMode: Text.WordWrap
        Layout.fillWidth: true
    }
}
