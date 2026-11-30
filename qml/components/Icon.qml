import QtQuick

Item {
    id: root

    property string name: "shapes"
    property int iconSize: 22
    property real iconOpacity: 1.0

    implicitWidth: iconSize
    implicitHeight: iconSize

    Image {
        anchors.fill: parent
        source: Qt.resolvedUrl("../../assets/icons/" + root.name + ".svg")
        sourceSize: Qt.size(root.iconSize * 2, root.iconSize * 2)
        fillMode: Image.PreserveAspectFit
        smooth: true
        mipmap: true
        opacity: root.iconOpacity
        asynchronous: true
    }
}
