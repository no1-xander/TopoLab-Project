import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../theme/Palette.js" as Palette
import "../theme" as Theme
import "."

Item {
    id: root

    property string universeText: ""
    property string topologyText: ""
    property string subsetText: ""
    property var analysisResult: ({})
    property var layerOptions: []

    readonly property var regionColors: [
        "#E58A68", "#70C6C5", "#A995E8", "#E2B65F",
        "#D78EB4", "#8EBB83", "#7FADE0", "#D69A70",
        "#A7A1C8", "#C2B16C", "#72B6A2", "#D47D7D"
    ]

    implicitHeight: diagramCard.implicitHeight
    implicitWidth: diagramCard.implicitWidth

    function parseUniverse() {
        var source = universeText.trim()
        if (source.startsWith("{") && source.endsWith("}"))
            source = source.slice(1, -1)
        if (!source.length)
            return []
        return source.split(",").map(function (item) {
            return item.trim()
        }).filter(function (item) { return item.length > 0 })
    }

    function parseSet(source) {
        var value = String(source || "").trim()
        if (value === "∅" || value === "{}" || value.length === 0)
            return []
        if (value === "X" || value === "Y")
            return parseUniverse()
        if (value.startsWith("{") && value.endsWith("}"))
            value = value.slice(1, -1)
        return value.split(",").map(function (item) {
            return item.trim()
        }).filter(function (item) { return item.length > 0 })
    }

    function formatSet(items) {
        return items.length ? "{" + items.join(", ") + "}" : "∅"
    }

    function appendLayer(target, label, members, kind) {
        if (!members || members.length === 0)
            return
        target.push({
            label: languageController.translate(label + "  " + formatSet(members)),
            members: members,
            kind: kind,
            color: regionColors[target.length % regionColors.length],
            visible: true
        })
    }

    function refreshLayers() {
        var next = []
        var subset = parseSet(subsetText)
        appendLayer(next, "Subset A", subset, "subset")

        if (analysisResult && analysisResult.ok === true) {
            appendLayer(next, "Interior A", parseSet(analysisResult.interior), "interior")
            appendLayer(next, "Closure A", parseSet(analysisResult.closure), "closure")
            appendLayer(next, "Boundary A", parseSet(analysisResult.boundary), "boundary")
        }

        var universe = parseUniverse()
        var lines = topologyText.split(/\r?\n/)
        var openIndex = 0
        var closedIndex = 0
        var seenOpenSets = []
        var seenClosedSets = []
        for (var i = 0; i < lines.length; ++i) {
            var line = lines[i].trim()
            if (!line.length)
                continue
            var openMembers = parseSet(line)
            if (openMembers.length > 0) {
                var openKey = openMembers.slice(0).sort().join("|")
                if (seenOpenSets.indexOf(openKey) < 0) {
                    seenOpenSets.push(openKey)
                    openIndex += 1
                    appendLayer(next, "Open τ" + openIndex, openMembers, "open")
                }
            }

            var complement = universe.filter(function (point) {
                return openMembers.indexOf(point) < 0
            })
            if (complement.length > 0) {
                var closedKey = complement.slice(0).sort().join("|")
                if (seenClosedSets.indexOf(closedKey) < 0) {
                    seenClosedSets.push(closedKey)
                    closedIndex += 1
                    appendLayer(next, "Closed F" + closedIndex, complement, "closed")
                }
            }
        }

        layerOptions = next
        diagramCanvas.requestPaint()
    }

    function setLayerVisible(index, isVisible) {
        if (index < 0 || index >= layerOptions.length)
            return
        var updated = layerOptions.slice(0)
        var existing = updated[index]
        updated[index] = {
            label: existing.label,
            members: existing.members,
            kind: existing.kind,
            color: existing.color,
            visible: isVisible
        }
        layerOptions = updated
        diagramCanvas.requestPaint()
    }

    // A stable, gently scattered layout: it looks organic but never jumps
    // around when the user toggles a region or resizes the window.
    function pointAt(index, count, canvasWidth, canvasHeight) {
        var columns = Math.max(1, Math.ceil(Math.sqrt(count * canvasWidth / Math.max(1, canvasHeight))))
        var rows = Math.max(1, Math.ceil(count / columns))
        var cellWidth = (canvasWidth - 64) / columns
        var cellHeight = (canvasHeight - 64) / rows
        var column = index % columns
        var row = Math.floor(index / columns)
        var jitterX = Math.sin((index + 1) * 12.9898) * 0.17
        var jitterY = Math.sin((index + 1) * 78.233) * 0.17
        return {
            x: 32 + (column + 0.5 + jitterX) * cellWidth,
            y: 32 + (row + 0.5 + jitterY) * cellHeight
        }
    }

    // Each set is shown as a soft, colored outline around each member's
    // element badge. This restores a shape-based visual language without
    // drawing a region that could accidentally contain a non-member.
    function drawMembershipShapes(ctx, elements, positions) {
        ctx.font = "14px sans-serif"
        for (var i = 0; i < elements.length; ++i) {
            var memberships = []
            for (var j = 0; j < layerOptions.length; ++j) {
                var layer = layerOptions[j]
                if (layer.visible && layer.members.indexOf(elements[i]) >= 0)
                    memberships.push(layer)
            }
            if (!memberships.length)
                continue

            var labelWidth = Math.max(24, ctx.measureText(elements[i]).width)
            for (var k = 0; k < memberships.length; ++k) {
                var ring = memberships.length - k - 1
                var rx = labelWidth / 2 + 17 + ring * 7
                var ry = 17 + ring * 5
                var cx = positions[i].x
                var cy = positions[i].y
                var kappa = 0.5522848
                ctx.beginPath()
                ctx.moveTo(cx - rx, cy)
                ctx.bezierCurveTo(cx - rx, cy - kappa * ry, cx - kappa * rx, cy - ry, cx, cy - ry)
                ctx.bezierCurveTo(cx + kappa * rx, cy - ry, cx + rx, cy - kappa * ry, cx + rx, cy)
                ctx.bezierCurveTo(cx + rx, cy + kappa * ry, cx + kappa * rx, cy + ry, cx, cy + ry)
                ctx.bezierCurveTo(cx - kappa * rx, cy + ry, cx - rx, cy + kappa * ry, cx - rx, cy)
                ctx.closePath()
                ctx.lineWidth = 2.3
                ctx.strokeStyle = memberships[k].color
                ctx.globalAlpha = 0.9
                ctx.stroke()
                if (k === 0) {
                    ctx.globalAlpha = 0.12
                    ctx.fillStyle = memberships[k].color
                    ctx.fill()
                }
            }
        }
        ctx.globalAlpha = 1
    }

    onUniverseTextChanged: refreshLayers()
    onTopologyTextChanged: refreshLayers()
    onSubsetTextChanged: refreshLayers()
    onAnalysisResultChanged: refreshLayers()
    Component.onCompleted: refreshLayers()

    Connections {
        target: languageController
        function onLanguageChanged() { root.refreshLayers() }
    }

    PanelCard {
        id: diagramCard
        anchors.fill: parent
        padding: 18

        ColumnLayout {
            Layout.fillWidth: true
            Layout.fillHeight: true
            spacing: 12

            RowLayout {
                Layout.fillWidth: true
                spacing: 12

                ColumnLayout {
                    Layout.fillWidth: true
                    spacing: 3
                    Text {
                        text: languageController.translate("TOPOLOGY MAP")
                        color: Theme.textPrimary
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(14, appearanceController.uiScale * languageController.fontScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 0.8
                    }
                    Text {
                        text: languageController.translate("Colored outlines show membership in each visible set.")
                        color: Theme.textSecondary
                        font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        wrapMode: Text.WordWrap
                    }
                }

                Text {
                    text: root.layerOptions.length + " " + languageController.translate("set layers")
                    color: Theme.textSecondary
                    font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                    font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                }
            }

            Item {
                Layout.fillWidth: true
                Layout.preferredHeight: 330
                Layout.minimumHeight: 240
                Text {
                    z: 1
                    anchors.centerIn: parent
                    visible: root.parseUniverse().length === 0
                    width: parent.width - 40
                    horizontalAlignment: Text.AlignHCenter
                    wrapMode: Text.WordWrap
                    text: languageController.translate("Enter a finite underlying set to populate the map.")
                    color: Theme.textSecondary
                    font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                    font.pixelSize: Palette.scaled(13, appearanceController.uiScale * languageController.fontScale)
                }
                Canvas {
                id: diagramCanvas
                anchors.fill: parent
                LayoutMirroring.enabled: false
                antialiasing: true

                onPaint: {
                    var ctx = getContext("2d")
                    ctx.clearRect(0, 0, width, height)
                    ctx.fillStyle = Theme.diagramInk
                    ctx.fillRect(0, 0, width, height)

                    ctx.strokeStyle = "rgba(219, 194, 176, 0.09)"
                    ctx.lineWidth = 1
                    for (var gx = 18; gx < width; gx += 28) {
                        ctx.beginPath()
                        ctx.moveTo(gx, 0)
                        ctx.lineTo(gx, height)
                        ctx.stroke()
                    }
                    for (var gy = 16; gy < height; gy += 28) {
                        ctx.beginPath()
                        ctx.moveTo(0, gy)
                        ctx.lineTo(width, gy)
                        ctx.stroke()
                    }

                    var elements = root.parseUniverse()
                    if (!elements.length) {
                        ctx.fillStyle = Theme.diagramMuted
                        ctx.font = "13px sans-serif"
                        ctx.textAlign = "center"
                        return
                    }

                    var positions = []
                    for (var p = 0; p < elements.length; ++p)
                        positions.push(root.pointAt(p, elements.length, width, height))

                    // Draw colored membership outlines first, then the element labels.
                    root.drawMembershipShapes(ctx, elements, positions)

                    for (var i = 0; i < elements.length; ++i) {
                        var point = positions[i]
                        ctx.fillStyle = Theme.diagramSurface
                        ctx.font = "14px sans-serif"
                        ctx.textAlign = "center"
                        ctx.textBaseline = "middle"
                        ctx.fillText(elements[i], point.x, point.y)
                    }
                }

                onWidthChanged: requestPaint()
                onHeightChanged: requestPaint()
                }
            }

            RowLayout {
                Layout.fillWidth: true
                spacing: 8
                Rectangle { width: 9; height: 9; radius: 5; color: Theme.diagramSurfaceSoft }
                Text {
                    text: languageController.translate("Elements of X")
                    color: Theme.textSecondary
                    font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                    font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                }
                Item { Layout.fillWidth: true }
                Text {
                    text: root.parseUniverse().length + languageController.translate(" points · ")
                          + root.layerOptions.filter(function (layer) { return layer.visible }).length
                          + languageController.translate(" sets shown")
                    color: Theme.textSecondary
                    font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                    font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                }
            }

            Rectangle {
                Layout.fillWidth: true
                implicitHeight: visibilityColumn.implicitHeight + 22
                radius: 12
                color: Theme.sidebar
                border.color: Theme.border
                border.width: 1

                ColumnLayout {
                    id: visibilityColumn
                    anchors.fill: parent
                    anchors.margins: 12
                    spacing: 8

                    RowLayout {
                        Layout.fillWidth: true
                        Text {
                            text: languageController.translate("SET VISIBILITY")
                            color: Theme.textPrimary
                            font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                            font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                            font.weight: Font.Bold
                            font.letterSpacing: 0.9
                        }
                        Item { Layout.fillWidth: true }
                        Text {
                            text: languageController.translate("Toggle set outlines")
                            color: Theme.textSecondary
                            font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                            font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                        }
                    }

                    Flow {
                        Layout.fillWidth: true
                        spacing: 12

                        Repeater {
                            model: root.layerOptions
                            delegate: CheckBox {
                                id: layerToggle
                                required property int index
                                required property var modelData
                                width: Math.min(250, visibilityColumn.width - 12)
                                height: Math.max(38, layerLabelText.implicitHeight + 12)
                                hoverEnabled: true
                                checked: modelData.visible
                                spacing: 7
                                onToggled: root.setLayerVisible(index, checked)
                                background: Rectangle {
                                    radius: 8
                                    color: layerToggle.down ? Theme.panelSoft : layerToggle.hovered ? Theme.selectedSurface : "transparent"
                                    border.width: layerToggle.hovered || layerToggle.activeFocus ? 1 : 0
                                    border.color: layerToggle.activeFocus ? Theme.cyan : Theme.border
                                    Behavior on color { ColorAnimation { duration: 120 } }
                                }

                                indicator: Rectangle {
                                    implicitWidth: 17
                                    implicitHeight: 17
                                    x: layerToggle.leftPadding
                                    y: (layerToggle.height - height) / 2
                                    radius: 5
                                    color: layerToggle.checked ? modelData.color : "transparent"
                                    border.color: modelData.color
                                    border.width: 1.4

                                    Text {
                                        anchors.centerIn: parent
                                        text: "✓"
                                        color: Theme.diagramInk
                                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                                        font.weight: Font.Bold
                                        visible: layerToggle.checked
                                    }
                                }

                                contentItem: Text {
                                    id: layerLabelText
                                    leftPadding: layerToggle.indicator.width + layerToggle.spacing
                                    text: modelData.label
                                    color: layerToggle.checked ? Theme.textPrimary : Theme.textSecondary
                                    font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                                    font.pixelSize: Palette.scaled(12, appearanceController.uiScale * languageController.fontScale)
                                    verticalAlignment: Text.AlignVCenter
                                    wrapMode: Text.WordWrap
                                    elide: Text.ElideNone
                                }
                            }
                        }

                        Text {
                            visible: root.layerOptions.length === 0
                            text: languageController.translate("No non-empty sets to display. The empty set has no elements to draw.")
                            color: Theme.textSecondary
                            font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                            font.pixelSize: Palette.scaled(11, appearanceController.uiScale * languageController.fontScale)
                        }
                    }
                }
            }

            Text {
                Layout.fillWidth: true
                text: languageController.translate("Each colored outline wraps only an element that belongs to that set. These badges show membership—not geometric neighborhoods. The empty set is required by every topology but is omitted here because it contains no elements.")
                color: Theme.textSecondary
                font.family: languageController.isRtl ? "Readex Pro" : Palette.uiFont
                font.pixelSize: Palette.scaled(10, appearanceController.uiScale * languageController.fontScale)
                wrapMode: Text.WordWrap
            }
        }
    }
}
