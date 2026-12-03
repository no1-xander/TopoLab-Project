
import QtQuick
import QtQuick.Layouts
import "../theme/Palette.js" as Palette
import "../theme" as Theme

Rectangle {
    id: root

    property int padding: Palette.cardPadding
    property color surfaceColor: Theme.panel
    property color outlineColor: Theme.border

    default property alias contentData: content.data

    radius: Palette.radiusLarge
    color: surfaceColor
    border.width: 1
    border.color: outlineColor

    // The card automatically grows to fit its contents.
    implicitHeight: content.implicitHeight + padding * 2
    implicitWidth: content.implicitWidth + padding * 2

    ColumnLayout {
        id: content

        anchors.fill: parent
        anchors.margins: root.padding
        spacing: 0
    }
}
