import QtQuick
import QtQuick.Layouts
import "../theme/Palette.js" as Palette
import "../theme" as Theme

Item {
    id: root

    property string label: ""
    property string value: "∅"
    property string explanation: ""
    property color accent: Theme.cyan
    readonly property bool isEmptySet: {
        var normalized = String(root.value || "").trim()
        return normalized === "∅" || normalized === "{}" || normalized.length === 0
    }

    function formulaForSet(source) {
        var value = String(source || "").trim()
        if (value === "∅" || value === "{}" || value.length === 0)
            return "\\varnothing"
        if (value === "—" || value === "-")
            return "\\text{not available}"
        if (value.startsWith("{") && value.endsWith("}"))
            value = value.slice(1, -1).trim()
        if (!value.length)
            return "\\varnothing"
        var members = value.split(",").map(function (item) {
            return "\\mathrm{" + item.trim().replace(/_/g, "\\_") + "}"
        })
        return "\\left\\{\\, " + members.join(",\\; ") + " \\,\\right\\}"
    }

    function readableDescription(source) {
        var value = String(source || "").trim()
        if (value === "∅" || value === "{}" || value.length === 0)
            return languageController.translate("The empty set — it contains no elements.")
        if (value.startsWith("{") && value.endsWith("}"))
            value = value.slice(1, -1).trim()
        return languageController.translate("Elements: ") + languageController.isolateLtr(value)
    }

    implicitHeight: content.implicitHeight + 24
    implicitWidth: 180

    Rectangle {
        anchors.fill: parent
        radius: 11
        color: Theme.sidebar
        border.color: Theme.border
        border.width: 1
    }

    ColumnLayout {
        id: content
        anchors.fill: parent
        anchors.margins: 12
        spacing: 5

        Text {
            Layout.fillWidth: true
            text: languageController.translate(root.label)
            color: root.accent
            font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
            font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
            font.weight: Font.Bold
            font.letterSpacing: 0.5
        }

        Text {
            Layout.fillWidth: true
            Layout.preferredHeight: 46
            visible: root.isEmptySet
            text: "∅"
            color: root.accent
            font.family: "Segoe UI Symbol"
            font.pixelSize: Palette.scaled(32, appearanceController.uiScale * languageController.fontScale)
            font.weight: Font.Black
            font.bold: true
            horizontalAlignment: Text.AlignHCenter
            verticalAlignment: Text.AlignVCenter
        }

        MathFormula {
            Layout.fillWidth: true
            Layout.preferredHeight: 46
            visible: !root.isEmptySet
            expression: root.formulaForSet(root.value)
            pointSize: Palette.scaled(21, appearanceController.uiScale * languageController.fontScale)
            formulaColor: Theme.textPrimary
        }

        Text {
            Layout.fillWidth: true
            text: root.readableDescription(root.value)
                  + (root.explanation.length ? "  " + root.explanation : "")
            color: Theme.textSecondary
            font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
            font.pixelSize: Palette.resultScaled(14, appearanceController.uiScale * languageController.fontScale)
            font.weight: Font.Medium
            wrapMode: Text.WordWrap
        }
    }
}
