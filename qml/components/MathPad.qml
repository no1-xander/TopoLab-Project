
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../theme/Palette.js" as Palette
import "."

Item {
    id: root
    LayoutMirroring.enabled: languageController.isRtl
    LayoutMirroring.childrenInherit: true

    // The input field currently receiving mathematical symbols.
    property var targetField: null

    property string selectedCategory: "Sets"

    property var categories: ["Sets", "Editing"]

    property var symbolGroups: ({
        "Sets": ["∅", "{", "}", ",", "X"],
        "Editing": ["⌫", "Clear"]
    })

    implicitHeight: keyboardLayout.implicitHeight

    function handleKey(value) {
        if (targetField === null)
            return

        if (value === "Clear") {
            targetField.clear()
            return
        }

        if (value === "⌫") {
            if (targetField.selectedText.length > 0) {
                var start = targetField.selectionStart
                var end = targetField.selectionEnd

                targetField.remove(start, end)
                targetField.cursorPosition = start
            } else if (targetField.cursorPosition > 0) {
                var position = targetField.cursorPosition

                targetField.remove(position - 1, position)
                targetField.cursorPosition = position - 1
            }

            return
        }

        // Replace selected text before inserting the new symbol.
        if (targetField.selectedText.length > 0) {
            var selectionStart = targetField.selectionStart
            var selectionEnd = targetField.selectionEnd

            targetField.remove(selectionStart, selectionEnd)
            targetField.cursorPosition = selectionStart
        }

        targetField.insert(targetField.cursorPosition, value)
    }

    Rectangle {
        anchors.fill: parent
        radius: 14
        color: Palette.panel
        border.color: Palette.border
        border.width: 1
    }

    ColumnLayout {
        id: keyboardLayout

        anchors.fill: parent
        anchors.margins: 14
        spacing: 12

        RowLayout {
            Layout.fillWidth: true

            Text {
                text: languageController.languageCode && languageController.translate("MATHPAD")
                color: Palette.textPrimary
                font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale)
                font.weight: Font.Bold
                font.letterSpacing: 1.2
            }

            Item {
                Layout.fillWidth: true
            }

            Text {
                text: languageController.languageCode && languageController.translate("MATHEMATICAL INPUT")
                color: Palette.textSecondary
                font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                font.letterSpacing: 0.8
            }
        }

        RowLayout {
            Layout.fillWidth: true
            spacing: 10

            Repeater {
                model: root.categories

                delegate: HoverButton {
                    required property string modelData

                    Layout.fillWidth: true
                    Layout.preferredHeight: 34

                    text: languageController.languageCode && languageController.translate(modelData)
                    flat: true

                    onClicked: {
                        root.selectedCategory = modelData
                    }

                    contentItem: Text {
                        text: parent.text
                        color: root.selectedCategory === modelData
                               ? Palette.parchment
                               : Palette.textSecondary
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.DemiBold
                        horizontalAlignment: Text.AlignHCenter
                        verticalAlignment: Text.AlignVCenter
                    }

                    background: Rectangle {
                        radius: 8
                        color: root.selectedCategory === modelData
                               ? (parent.down ? Palette.terracotta : Palette.terracottaBright)
                               : (parent.down ? Palette.panelSoft
                                  : parent.hovered ? Palette.panelSoft : Palette.panelRaised)
                        border.color: parent.hovered ? Palette.terracottaBright : Palette.border
                        border.width: 1
                        Behavior on color { ColorAnimation { duration: 120 } }
                        Behavior on border.color { ColorAnimation { duration: 120 } }
                    }
                }
            }
        }

        GridLayout {
            Layout.fillWidth: true
            columns: 6
            rowSpacing: 10
            columnSpacing: 10

            Repeater {
                model: root.symbolGroups[root.selectedCategory]

                delegate: HoverButton {
                    required property string modelData

                    Layout.fillWidth: true
                    Layout.preferredHeight: 42

                    text: modelData
                    enabled: root.targetField !== null

                    onClicked: root.handleKey(modelData)

                    contentItem: Text {
                        text: parent.text
                        color: Palette.textPrimary
                        font.family: modelData === "∅" ? "Segoe UI Symbol" : (languageController.isRtl ? "Readex Pro" : Palette.displayFont)
                        font.pixelSize: Palette.scaled(modelData === "∅" ? 25 : 19, appearanceController.uiScale * languageController.fontScale)
                        font.weight: modelData === "∅" ? Font.Black : Font.Normal
                        font.bold: modelData === "∅"
                        horizontalAlignment: Text.AlignHCenter
                        verticalAlignment: Text.AlignVCenter
                    }

                    background: Rectangle {
                        radius: 8
                        color: parent.down
                               ? Palette.terracotta
                               : parent.hovered ? Palette.panelSoft : Palette.panelRaised
                        border.color: parent.hovered ? Palette.terracottaBright : Palette.border
                        border.width: 1
                        Behavior on color { ColorAnimation { duration: 110 } }
                        Behavior on border.color { ColorAnimation { duration: 110 } }
                    }
                }
            }
        }

        Text {
            Layout.fillWidth: true
            text: languageController.translate(root.targetField === null
                  ? "Select an input field to use MathPad."
                  : "Choose a symbol to insert it at the cursor.")
            color: Palette.textSecondary
            font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
            font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
            wrapMode: Text.WordWrap
        }
    }
}
