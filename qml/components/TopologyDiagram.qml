import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../theme/Palette.js" as Palette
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
            label: label + "  " + formatSet(members),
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

    // Each marker is attached only to an element that belongs to the set.
    // Its small offset is decorative; no filled region can imply false membership.
    function drawMembershipMarkers(ctx, points, color, layerIndex) {
        var angle = layerIndex * 2.399963229728653
        var ringRadius = 10 + Math.floor(layerIndex / 8) * 3.2
        for (var i = 0; i < points.length; ++i) {
            var markerX = points[i].x + Math.cos(angle) * ringRadius
            var markerY = points[i].y + Math.sin(angle) * ringRadius
            ctx.beginPath()
            ctx.arc(markerX, markerY, 3.1, 0, Math.PI * 2)
            ctx.globalAlpha = 0.96
            ctx.fillStyle = color
            ctx.fill()
            ctx.lineWidth = 0.9
            ctx.strokeStyle = "#24150F"
            ctx.stroke()
        }
    }

    onUniverseTextChanged: refreshLayers()
    onTopologyTextChanged: refreshLayers()
    onSubsetTextChanged: refreshLayers()
    onAnalysisResultChanged: refreshLayers()
    Component.onCompleted: refreshLayers()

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
                        text: "TOPOLOGY MAP"
                        color: Palette.textPrimary
                        font.family: Palette.uiFont
                        font.pixelSize: Palette.scaled(14, appearanceController.uiScale)
                        font.weight: Font.Bold
                        font.letterSpacing: 0.8
                    }
                    Text {
                        text: "See which points belong to each visible set."
                        color: Palette.textSecondary
                        font.family: Palette.uiFont
                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale)
                        wrapMode: Text.WordWrap
                    }
                }

                Text {
                    text: root.layerOptions.length + " set layers"
                    color: Palette.textSecondary
                    font.family: Palette.uiFont
                    font.pixelSize: Palette.scaled(10, appearanceController.uiScale)
                }
            }

            Canvas {
                id: diagramCanvas
                Layout.fillWidth: true
                Layout.preferredHeight: 330
                Layout.minimumHeight: 240
                antialiasing: true

                onPaint: {
                    var ctx = getContext("2d")
                    ctx.clearRect(0, 0, width, height)
                    ctx.fillStyle = "#24150F"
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
                        ctx.fillStyle = "#CBB5A7"
                        ctx.font = "13px sans-serif"
                        ctx.textAlign = "center"
                        ctx.fillText("Enter a finite underlying set to populate the map.",
                                      width / 2, height / 2)
                        return
                    }

                    var positions = []
                    for (var p = 0; p < elements.length; ++p)
                        positions.push(root.pointAt(p, elements.length, width, height))

                    // Draw every enabled set envelope first so points and labels
                    // remain crisp and readable above the overlapping regions.
                    for (var layerIndex = root.layerOptions.length - 1; layerIndex >= 0; --layerIndex) {
                        var layer = root.layerOptions[layerIndex]
                        if (!layer.visible)
                            continue
                        var members = []
                        for (var m = 0; m < elements.length; ++m) {
                            if (layer.members.indexOf(elements[m]) >= 0)
                                members.push(positions[m])
                        }
                        root.drawMembershipMarkers(ctx, members, layer.color, layerIndex)
                    }

                    for (var i = 0; i < elements.length; ++i) {
                        var point = positions[i]
                        ctx.beginPath()
                        ctx.arc(point.x, point.y, 6.5, 0, Math.PI * 2)
                        ctx.fillStyle = "#F3E6DC"
                        ctx.fill()
                        ctx.lineWidth = 1.5
                        ctx.strokeStyle = "#24150F"
                        ctx.stroke()
                        ctx.fillStyle = "#FFF5ED"
                        ctx.font = "12px sans-serif"
                        ctx.textAlign = point.x > width * 0.78 ? "right" : "left"
                        var labelX = point.x > width * 0.78 ? point.x - 18 : point.x + 18
                        ctx.fillText(elements[i], labelX, point.y - 10)
                    }
                }

                onWidthChanged: requestPaint()
                onHeightChanged: requestPaint()
            }

            RowLayout {
                Layout.fillWidth: true
                spacing: 8
                Rectangle { width: 9; height: 9; radius: 5; color: "#F3E6DC" }
                Text {
                    text: "Elements of X"
                    color: Palette.textSecondary
                    font.family: Palette.uiFont
                    font.pixelSize: Palette.scaled(10, appearanceController.uiScale)
                }
                Item { Layout.fillWidth: true }
                Text {
                    text: root.parseUniverse().length + " points · "
                          + root.layerOptions.filter(function (layer) { return layer.visible }).length
                          + " sets shown"
                    color: Palette.textSecondary
                    font.family: Palette.uiFont
                    font.pixelSize: Palette.scaled(10, appearanceController.uiScale)
                }
            }

            Rectangle {
                Layout.fillWidth: true
                implicitHeight: visibilityColumn.implicitHeight + 22
                radius: 12
                color: Palette.sidebar
                border.color: Palette.border
                border.width: 1

                ColumnLayout {
                    id: visibilityColumn
                    anchors.fill: parent
                    anchors.margins: 12
                    spacing: 8

                    RowLayout {
                        Layout.fillWidth: true
                        Text {
                            text: "SET VISIBILITY"
                            color: Palette.textPrimary
                            font.family: Palette.uiFont
                            font.pixelSize: Palette.scaled(10, appearanceController.uiScale)
                            font.weight: Font.Bold
                            font.letterSpacing: 0.9
                        }
                        Item { Layout.fillWidth: true }
                        Text {
                            text: "Toggle membership markers"
                            color: Palette.textSecondary
                            font.family: Palette.uiFont
                            font.pixelSize: Palette.scaled(10, appearanceController.uiScale)
                        }
                    }

                    Flow {
                        Layout.fillWidth: true
                        spacing: 6

                        Repeater {
                            model: root.layerOptions
                            delegate: CheckBox {
                                id: layerToggle
                                required property int index
                                required property var modelData
                                width: Math.min(250, visibilityColumn.width - 8)
                                height: 34
                                checked: modelData.visible
                                spacing: 7
                                onToggled: root.setLayerVisible(index, checked)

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
                                        color: "#24150F"
                                        font.pixelSize: Palette.scaled(11, appearanceController.uiScale)
                                        font.weight: Font.Bold
                                        visible: layerToggle.checked
                                    }
                                }

                                contentItem: Text {
                                    leftPadding: layerToggle.indicator.width + layerToggle.spacing
                                    text: modelData.label
                                    color: layerToggle.checked ? Palette.textPrimary : Palette.textSecondary
                                    font.family: Palette.uiFont
                                    font.pixelSize: Palette.scaled(10, appearanceController.uiScale)
                                    verticalAlignment: Text.AlignVCenter
                                    elide: Text.ElideRight
                                }
                            }
                        }

                        Text {
                            visible: root.layerOptions.length === 0
                            text: "No non-empty sets to display yet."
                            color: Palette.textSecondary
                            font.family: Palette.uiFont
                            font.pixelSize: Palette.scaled(11, appearanceController.uiScale)
                        }
                    }
                }
            }

            Text {
                Layout.fillWidth: true
                text: "Membership is shown by the colored markers beside each point; the marker positions are decorative only. The diagram does not define openness, closedness, distance, or neighborhoods."
                color: Palette.textSecondary
                font.family: Palette.uiFont
                font.pixelSize: Palette.scaled(10, appearanceController.uiScale)
                wrapMode: Text.WordWrap
            }
        }
    }
}
