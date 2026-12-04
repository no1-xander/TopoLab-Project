import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../theme/Palette.js" as Palette
import "../theme"
import "../components"

Item {
    id: root
    LayoutMirroring.enabled: languageController.isRtl
    LayoutMirroring.childrenInherit: true
    property int selectedOption: -1
    property bool quizRevealed: false
    property string mode: "study"
    property var exampleResult: null

    function resetQuiz() {
        selectedOption = -1
        quizRevealed = false
        exerciseController.clearFeedback()
    }
    function resultText(r) {
        if (!r) return ""
        if (!r.valid) return languageController.translate(r.message) + "\n" + languageController.translate((r.errors || []).join("\n"))
        return languageController.translate(r.message)
            + "\n\n" + languageController.translate("Open sets: ") + languageController.isolateLtr((r.openSets || []).join(", "))
            + "\n" + languageController.translate("Closed sets: ") + languageController.isolateLtr((r.closedSets || []).join(", "))
            + "\n" + languageController.isolateLtr("int(A) = " + r.interior)
            + "\n" + languageController.isolateLtr("cl(A) = " + r.closure)
            + "\n" + languageController.isolateLtr("∂A = " + r.boundary)
            + "\n" + languageController.isolateLtr("A′ = " + r.accumulationPoints)
            + "\n" + languageController.translate("Isolated points: ") + languageController.isolateLtr(r.isolatedPoints)
            + "\n" + languageController.translate("Hausdorff: ") + languageController.translate(r.hausdorff ? "Yes" : "No")
    }

    ColumnLayout {
        anchors.fill: parent
        spacing: 12
        PageHeading {
            Layout.fillWidth: true
            eyebrow: languageController.languageCode && languageController.translate("COURSE WORKSPACE / EXERCISES N1–N3 / CHAPTERS 2–3")
            title: languageController.languageCode && languageController.translate("Exercise & quiz laboratory")
            description: languageController.languageCode && languageController.translate("Study the supplied subquestions, practise each concept, and test your own finite examples.")
        }
        ColumnLayout {
            Layout.fillWidth: true
            spacing: 8
            RowLayout {
                Layout.fillWidth: true
                ComboBox {
                    id: sheetPicker
                    Layout.fillWidth: true
                    Layout.maximumWidth: 420
                    model: ["All exercises", "Sheet N1", "Sheet N2", "Sheet N3 · Complete Spaces", "Chapter 2 · 15.1–15.5", "Chapter 3 · §3.7 (1–10)"].map(function(item) { return languageController.translate(item) })
                    onActivated: { exerciseController.setSheet(["ALL", "N1", "N2", "N3", "CH2", "CH3"][currentIndex]); root.resetQuiz() }
                }
                Item { Layout.fillWidth: true }
            }
            Flow {
                Layout.fillWidth: true
                spacing: 8
                HoverButton { width: Math.min(210, implicitWidth); height: implicitHeight; text: languageController.languageCode && languageController.translate("Study"); highlighted: root.mode === "study"; onClicked: { root.mode = "study"; root.resetQuiz() } }
                HoverButton { width: Math.min(210, implicitWidth); height: implicitHeight; text: languageController.languageCode && languageController.translate("Theory"); highlighted: root.mode === "theory"; onClicked: { root.mode = "theory"; root.resetQuiz() } }
                HoverButton { width: Math.min(210, implicitWidth); height: implicitHeight; text: languageController.languageCode && languageController.translate("Quiz"); highlighted: root.mode === "quiz"; onClicked: { root.mode = "quiz"; root.resetQuiz() } }
                HoverButton { width: Math.min(210, implicitWidth); height: implicitHeight; text: languageController.languageCode && languageController.translate("Example checker"); highlighted: root.mode === "example"; onClicked: { root.mode = "example"; root.resetQuiz() } }
            }
        }
        RowLayout {
            visible: root.mode !== "theory"
            Layout.fillWidth: true
            Layout.fillHeight: true
            spacing: 12
            Rectangle {
                visible: root.mode !== "theory"
                Layout.preferredWidth: 235
                Layout.fillHeight: true
                radius: 10; color: Theme.panel; border.color: Theme.border
                ColumnLayout {
                    anchors.fill: parent; anchors.margins: 10
                    Text { text: languageController.languageCode && languageController.translate("EXERCISE INDEX"); color: Theme.textSecondary; font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale); font.weight: Font.Bold }
                    ListView {
                        Layout.fillWidth: true; Layout.fillHeight: true; clip: true
                        model: exerciseController.exercises
                        delegate: ItemDelegate {
                            width: ListView.view.width; height: Math.max(66, exerciseLabelColumn.implicitHeight + 18)
                            hoverEnabled: true
                            highlighted: modelData.id === exerciseController.currentExercise.id
                            background: Rectangle {
                                radius: 8
                                color: parent.highlighted ? Theme.selectedSurface : parent.hovered ? Theme.panelSoft : "transparent"
                                border.color: parent.highlighted ? Theme.selectedBorder : parent.hovered ? Theme.terracottaBright : "transparent"
                                border.width: parent.highlighted || parent.hovered ? 1 : 0
                                Behavior on color { ColorAnimation { duration: 120 } }
                            }
                            onClicked: { exerciseController.selectExercise(modelData.id); root.resetQuiz() }
                            contentItem: Column {
                                id: exerciseLabelColumn
                                spacing: 3
                                Text { text: languageController.translate(modelData.sheet) + " · " + languageController.translate("EXERCISE") + " " + modelData.number; color: Theme.cyan; font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale); font.weight: Font.Bold }
                                Text { text: languageController.languageCode && languageController.translate(modelData.title); color: Theme.textPrimary; font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap }
                            }
                        }
                    }
                }
            }
            Rectangle {
                visible: root.mode !== "theory"
                Layout.fillWidth: true; Layout.fillHeight: true
                radius: 10; color: Theme.panel; border.color: Theme.border
                ScrollView {
                    anchors.fill: parent; anchors.margins: 15; clip: true
                    contentWidth: availableWidth
                    ColumnLayout {
                        width: parent.width; spacing: 10
                        Text {
                            LayoutMirroring.enabled: false
                            text: languageController.translate(exerciseController.currentExercise.sheet) + " · " + languageController.translate("EXERCISE") + " " + exerciseController.currentExercise.number
                            horizontalAlignment: languageController.isRtl && languageController.hasArabicText(text) ? Text.AlignRight : Text.AlignLeft
                            color: Theme.cyan; font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale); font.weight: Font.Bold
                        }
                        Text {
                            LayoutMirroring.enabled: false
                            text: languageController.languageCode && languageController.translate(exerciseController.currentExercise.title)
                            horizontalAlignment: languageController.isRtl && languageController.hasArabicText(text) ? Text.AlignRight : Text.AlignLeft
                            color: Theme.textPrimary; font.family: languageController.isRtl ? "Readex Pro" : Palette.displayFont; font.pixelSize: Palette.scaled(23, appearanceController.uiScale * languageController.fontScale)
                            wrapMode: Text.WordWrap; Layout.fillWidth: true
                        }
                        Text {
                            LayoutMirroring.enabled: false
                            text: languageController.languageCode && languageController.translate(exerciseController.currentExercise.topic)
                            horizontalAlignment: languageController.isRtl && languageController.hasArabicText(text) ? Text.AlignRight : Text.AlignLeft
                            color: Theme.textSecondary; font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap; Layout.fillWidth: true
                        }
                        Rectangle {
                            Layout.fillWidth: true; radius: 8; color: Theme.panelRaised; border.color: Theme.border
                            implicitHeight: statement.implicitHeight + 22
                            Text {
                                id: statement
                                LayoutMirroring.enabled: false
                                anchors.fill: parent; anchors.margins: 11
                                text: languageController.languageCode && languageController.translate(exerciseController.currentExercise.statement)
                                horizontalAlignment: languageController.isRtl && languageController.hasArabicText(text) ? Text.AlignRight : Text.AlignLeft
                                color: Theme.textPrimary; font.pixelSize: Palette.scaled(14, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap
                            }
                        }
                        Repeater {
                            model: root.mode === "study" ? (exerciseController.currentExercise.parts || []) : []
                            delegate: Rectangle {
                                Layout.fillWidth: true; radius: 8; color: Theme.panelRaised; border.color: Theme.border
                                implicitHeight: partContent.implicitHeight + 20
                                Column {
                                    id: partContent
                                    anchors.fill: parent; anchors.margins: 10; spacing: 6
                                    Text { LayoutMirroring.enabled: false; text: languageController.isolateLtr(String(index + 1) + ".") + " " + languageController.translate(modelData); horizontalAlignment: languageController.isRtl && languageController.hasArabicText(text) ? Text.AlignRight : Text.AlignLeft; color: Theme.textPrimary; font.pixelSize: Palette.scaled(13, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap; width: parent.width }
                                    Text { text: languageController.languageCode && languageController.translate("SOLUTION EXPLANATION"); color: Theme.cyan; font.pixelSize: Palette.scaled(9, appearanceController.uiScale * languageController.fontScale); font.weight: Font.Bold }
                                    Text { LayoutMirroring.enabled: false; text: languageController.languageCode && languageController.translate((exerciseController.currentExercise.solutions || [])[index] || ""); horizontalAlignment: languageController.isRtl && languageController.hasArabicText(text) ? Text.AlignRight : Text.AlignLeft; color: Theme.textSecondary; font.pixelSize: Palette.resultScaled(13, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap; width: parent.width }
                                    Text { text: languageController.languageCode && languageController.translate("YOUR PROOF DRAFT · SAVED LOCALLY"); color: Theme.cyan; font.pixelSize: Palette.scaled(9, appearanceController.uiScale * languageController.fontScale); font.weight: Font.Bold }
                                    TextArea {
                                        id: proofDraft
                                        LayoutMirroring.enabled: false
                                        horizontalAlignment: languageController.isRtl ? TextEdit.AlignRight : TextEdit.AlignLeft
                                        width: parent.width; height: 92
                                        padding: 10
                                        color: Theme.textPrimary
                                        selectionColor: Theme.cyan
                                        background: Rectangle {
                                            color: Theme.inputSurface
                                            radius: 8
                                            border.color: proofDraft.activeFocus ? Theme.cyan : Theme.border
                                            border.width: proofDraft.activeFocus ? 1.5 : 1
                                        }
                                        text: exerciseController.draftFor(exerciseController.currentExercise.id, index)
                                        placeholderText: languageController.translate("Write your proof or reasoning here…")
                                        wrapMode: TextEdit.Wrap
                                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                                        font.pixelSize: Palette.scaled(13, appearanceController.uiScale * languageController.fontScale)
                                        onTextChanged: exerciseController.saveDraft(exerciseController.currentExercise.id, index, text)
                                    }
                                    Text { text: languageController.languageCode && languageController.translate("Saved on this device. The draft is not automatically proof-checked."); color: Theme.textSecondary; font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap; width: parent.width }
                                }
                            }
                        }
                        Rectangle {
                            visible: root.mode === "quiz"
                            Layout.fillWidth: true; radius: 8; color: Theme.panelRaised; border.color: Theme.border
                            implicitHeight: quizContent.implicitHeight + 22
                            ColumnLayout {
                                id: quizContent
                                anchors.fill: parent; anchors.margins: 12; spacing: 8
                                Text { text: languageController.languageCode && languageController.translate("PRACTISE A SUBQUESTION"); color: Theme.cyan; font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale); font.weight: Font.Bold }
                                ComboBox {
                                    Layout.fillWidth: true
                                    model: (exerciseController.currentExercise.parts || []).map(function(item) { return languageController.translate(item) })
                                    currentIndex: exerciseController.currentPartIndex
                                    onActivated: { exerciseController.setCurrentPart(currentIndex); root.resetQuiz() }
                                }
                                Text { LayoutMirroring.enabled: false; text: languageController.languageCode && languageController.translate(exerciseController.currentQuiz.question || ""); horizontalAlignment: languageController.isRtl && languageController.hasArabicText(text) ? Text.AlignRight : Text.AlignLeft; color: Theme.textPrimary; font.pixelSize: Palette.scaled(14, appearanceController.uiScale * languageController.fontScale); font.weight: Font.DemiBold; wrapMode: Text.WordWrap; Layout.fillWidth: true }
                                Repeater {
                                    model: exerciseController.currentQuiz.options || []
                                    delegate: HoverButton {
                                        LayoutMirroring.enabled: languageController.isRtl && languageController.hasArabicText(text)
                                        Layout.fillWidth: true
                                        text: ["A. ", "B. ", "C. ", "D. "][index] + languageController.translate(modelData)
                                        enabled: !root.quizRevealed
                                        highlighted: root.selectedOption === index
                                        onClicked: root.selectedOption = index
                                    }
                                }
                                HoverButton {
                                    text: languageController.languageCode && languageController.translate("Check answer"); enabled: root.selectedOption >= 0 && !root.quizRevealed
                                    onClicked: { exerciseController.checkAnswer(root.selectedOption); root.quizRevealed = true }
                                }
                                Text {
                                    visible: root.quizRevealed
                                    LayoutMirroring.enabled: false
                                    text: languageController.translate(exerciseController.feedback)
                                    horizontalAlignment: languageController.isRtl && languageController.hasArabicText(text) ? Text.AlignRight : Text.AlignLeft
                                    color: exerciseController.feedback.startsWith("Correct.") ? Theme.success : Theme.danger
                                    font.pixelSize: Palette.resultScaled(12, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap; Layout.fillWidth: true
                                }
                                Text { text: languageController.languageCode && languageController.translate("Attempts: ") + exerciseController.progress.attempts + " · Correct: " + exerciseController.progress.correct; color: Theme.textSecondary; font.pixelSize: Palette.resultScaled(11, appearanceController.uiScale * languageController.fontScale) }
                                HoverButton { visible: root.quizRevealed; text: languageController.languageCode && languageController.translate("Try again"); onClicked: root.resetQuiz() }
                            }
                        }
                        Rectangle {
                            visible: root.mode === "example"
                            Layout.fillWidth: true; radius: 8; color: Theme.panelRaised; border.color: Theme.border
                            implicitHeight: exampleContent.implicitHeight + 22
                            ColumnLayout {
                                id: exampleContent
                                anchors.fill: parent; anchors.margins: 12; spacing: 8
                                Text { text: languageController.languageCode && languageController.translate("FINITE TOPOLOGICAL SPACE"); color: Theme.cyan; font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale); font.weight: Font.Bold }
                                Text { text: languageController.languageCode && languageController.translate("X: comma-separated labels. τ: separate open sets with semicolons; use ∅ for empty and X for the whole set. A: comma-separated subset."); color: Theme.textSecondary; font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap; Layout.fillWidth: true }
                                TextField { id: universe; Layout.fillWidth: true; onTextChanged: root.exampleResult = null; placeholderText: languageController.translate("X, e.g. a,b,c,d") }
                                TextField { id: topology; Layout.fillWidth: true; onTextChanged: root.exampleResult = null; placeholderText: languageController.translate("τ, e.g. ∅;X;a;d;a,d") }
                                TextField { id: subset; Layout.fillWidth: true; onTextChanged: root.exampleResult = null; placeholderText: languageController.translate("A, e.g. a,b,c") }
                                HoverButton { text: languageController.languageCode && languageController.translate("Validate and calculate"); onClicked: exampleResult = exerciseController.checkFiniteExample(universe.text, topology.text, subset.text) }
                                TextArea { Layout.fillWidth: true; height: 190; readOnly: true; wrapMode: TextEdit.Wrap; font.pixelSize: Palette.resultScaled(13, appearanceController.uiScale * languageController.fontScale); text: root.resultText(root.exampleResult); placeholderText: languageController.languageCode && languageController.translate("Results will appear here.") }
                                Text { text: languageController.languageCode && languageController.translate("Exact finite-space calculations, up to 10 points. Infinite-space examples and free-form proof verification are not claimed."); color: Theme.textSecondary; font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale); wrapMode: Text.WordWrap; Layout.fillWidth: true }
                            }
                        }
                    }
                }
            }
        Rectangle {
            visible: root.mode === "theory"
            Layout.fillWidth: true
            Layout.fillHeight: true
            radius: 10
            color: Theme.panel
            border.color: Theme.border
            ScrollView {
                anchors.fill: parent
                anchors.margins: 16
                clip: true
                contentWidth: availableWidth
                contentHeight: theoryGrid.implicitHeight + 8
                GridLayout {
                    id: theoryGrid
                    width: availableWidth
                    columns: 2
                    columnSpacing: 14
                    rowSpacing: 14
                    Text {
                        text: languageController.languageCode && languageController.translate("COMPLETE METRIC SPACES · THEORY")
                        color: Theme.cyan
                        font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        Layout.columnSpan: 2
                        Layout.fillWidth: true
                    }
                    Text {
                        text: languageController.languageCode && languageController.translate("Core definitions and eight theorem proof walkthroughs for Exercise Sheet N3.")
                        color: Theme.textSecondary
                        wrapMode: Text.WordWrap
                        Layout.columnSpan: 2
                        Layout.fillWidth: true
                    }
                    Repeater {
                        model: exerciseController.completeMetricLessons
                        delegate: Rectangle {
                            Layout.fillWidth: true
                            Layout.alignment: Qt.AlignTop
                            radius: 9
                            color: Theme.panelRaised
                            border.color: Theme.border
                            implicitHeight: lessonContent.implicitHeight + 24
                            ColumnLayout {
                                id: lessonContent
                                anchors.fill: parent
                                anchors.margins: 12
                                spacing: 7
                                Text {
                                    text: languageController.translate(modelData.source)
                                    color: Theme.cyan
                                    font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                                    font.weight: Font.Bold
                                    wrapMode: Text.WordWrap
                                    Layout.fillWidth: true
                                }
                                Text {
                                    text: languageController.languageCode && languageController.translate(modelData.title)
                                    color: Theme.textPrimary
                                    font.family: languageController.isRtl ? "Readex Pro" : Palette.displayFont
                                    font.pixelSize: Palette.scaled(18, appearanceController.uiScale * languageController.fontScale)
                                    wrapMode: Text.WordWrap
                                    Layout.fillWidth: true
                                }
                                Text {
                                    text: languageController.languageCode && languageController.translate(modelData.statement)
                                    color: Theme.textPrimary
                                    font.pixelSize: Palette.resultScaled(13, appearanceController.uiScale * languageController.fontScale)
                                    wrapMode: Text.WordWrap
                                    Layout.fillWidth: true
                                }
                                Text {
                                    text: languageController.languageCode && languageController.translate("ASSUMPTIONS")
                                    color: Theme.cyan
                                    font.pixelSize: Palette.scaled(9, appearanceController.uiScale * languageController.fontScale)
                                    font.weight: Font.Bold
                                }
                                Text {
                                    text: (modelData.assumptions || []).map(function(item) { return languageController.translate(item) }).join("\n")
                                    color: Theme.textSecondary
                                    wrapMode: Text.WordWrap
                                    Layout.fillWidth: true
                                }
                                Text {
                                    text: languageController.languageCode && languageController.translate("PROOF STRATEGY")
                                    color: Theme.cyan
                                    font.pixelSize: Palette.scaled(9, appearanceController.uiScale * languageController.fontScale)
                                    font.weight: Font.Bold
                                }
                                Text {
                                    text: languageController.languageCode && languageController.translate(modelData.strategy)
                                    color: Theme.textSecondary
                                    wrapMode: Text.WordWrap
                                    Layout.fillWidth: true
                                }
                                Text {
                                    text: languageController.languageCode && languageController.translate("PROOF WALKTHROUGH")
                                    color: Theme.cyan
                                    font.pixelSize: Palette.scaled(9, appearanceController.uiScale * languageController.fontScale)
                                    font.weight: Font.Bold
                                }
                                Repeater {
                                    model: modelData.steps || []
                                    delegate: Text {
                                        text: languageController.isolateLtr((index + 1) + ". ") + languageController.translate(modelData)
                                        color: Theme.textSecondary
                                        wrapMode: Text.WordWrap
                                        Layout.fillWidth: true
                                    }
                                }
                                Text {
                                    text: languageController.languageCode && languageController.translate("CONCLUSION")
                                    color: Theme.cyan
                                    font.pixelSize: Palette.scaled(9, appearanceController.uiScale * languageController.fontScale)
                                    font.weight: Font.Bold
                                }
                                Text {
                                    text: languageController.languageCode && languageController.translate(modelData.conclusion)
                                    color: Theme.textPrimary
                                    wrapMode: Text.WordWrap
                                    Layout.fillWidth: true
                                }
                            }
                        }
                    }
                }
            }
        }
        }
    }
}
