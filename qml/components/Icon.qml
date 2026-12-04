import QtQuick

Item {
    id: root

    property string name: "shapes"
    property int iconSize: 24
    property real iconOpacity: 1.0

    implicitWidth: iconSize
    implicitHeight: iconSize

    Image {
        anchors.fill: parent
        source: root.name.trim().length > 0
                ? Qt.resolvedUrl("../../assets/icons/" + root.name.trim() + ".svg")
                : ""
        sourceSize: Qt.size(root.iconSize * 2, root.iconSize * 2)
        fillMode: Image.PreserveAspectFit
        smooth: true
        mipmap: true
        opacity: root.iconOpacity
        asynchronous: true
        visible: root.name.trim().length > 0
    }
}
