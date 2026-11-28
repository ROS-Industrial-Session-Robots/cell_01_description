# robot_cell_01_description

URDF/xacro description of robot cell 01: table, pillars, doors and frames.

![Robot cell 01](doc/robot_cell_01_image.png)

## Contents

| Path | Purpose |
|------|---------|
| `urdf/robot_cell_01_macro.xacro` | Reusable `robot_cell_01` macro (no `world` link) |
| `urdf/robot_cell_01.urdf.xacro` | Standalone wrapper for viewing/testing (defines `world`) |
| `launch/view_cell.launch.py` | Opens the cell in rviz with joint_state_publisher_gui |
| `rviz/robot_cell_01.rviz` | rviz configuration |

## View the cell

```bash
ros2 launch robot_cell_01_description view_cell.launch.py
# optional: prefix:=cell1_
```

## Use in another description

Include only the macro file; define `world` once in your top-level URDF.

```xml
<xacro:include filename="$(find robot_cell_01_description)/urdf/robot_cell_01_macro.xacro"/>

<xacro:robot_cell_01 parent="world" prefix="cell1_">
  <origin xyz="0 0 0" rpy="0 0 0"/>
</xacro:robot_cell_01>
```

- `parent`: link the cell is attached to (not prefixed).
- `origin`: pose of the cell base in `parent`.
- `prefix`: prepended to all link, joint and material names (default empty).
