# cell_01_description

<p align="center">
  <img src="doc/cell_01_image.png" alt="Cell 01" width="60%">
</p>

<p align="center">
  <a href="https://github.com/ROS-Industrial-Session-Robots/cell_01_description/actions/workflows/test.yml">
    <img src="https://github.com/ROS-Industrial-Session-Robots/cell_01_description/actions/workflows/test.yml/badge.svg" alt="URDF integrity">
  </a>
  <a href="https://github.com/ROS-Industrial-Session-Robots/cell_01_description/actions/workflows/ros-humble.yml">
    <img src="https://github.com/ROS-Industrial-Session-Robots/cell_01_description/actions/workflows/ros-humble.yml/badge.svg" alt="ROS 2 Humble">
  </a>
  <a href="https://github.com/ROS-Industrial-Session-Robots/cell_01_description/actions/workflows/ros-jazzy.yml">
    <img src="https://github.com/ROS-Industrial-Session-Robots/cell_01_description/actions/workflows/ros-jazzy.yml/badge.svg" alt="ROS 2 Jazzy">
  </a>
  <a href="https://github.com/ROS-Industrial-Session-Robots/cell_01_description/actions/workflows/ros-lyrical.yml">
    <img src="https://github.com/ROS-Industrial-Session-Robots/cell_01_description/actions/workflows/ros-lyrical.yml/badge.svg" alt="ROS 2 Lyrical">
  </a>
</p>



## Contents

| Path | Purpose |
|------|---------|
| `urdf/cell_01_macro.xacro` | Reusable `cell_01` macro (no `world` link) |
| `urdf/cell_01.urdf.xacro` | Standalone wrapper for viewing/testing (defines `world`) |
| `launch/view_cell.launch.py` | Opens the cell in rviz with joint_state_publisher_gui |
| `rviz/cell_01.rviz` | rviz configuration |

## View the cell

```bash
ros2 launch cell_01_description view_cell.launch.py
# optional: prefix:=cell1_
```

## Use in another description

Include only the macro file; define `world` once in your top-level URDF.

```xml
<xacro:include filename="$(find cell_01_description)/urdf/cell_01_macro.xacro"/>

<xacro:cell_01 parent="world" prefix="cell1_">
  <origin xyz="0 0 0" rpy="0 0 0"/>
</xacro:cell_01>
```

- `parent`: link the cell is attached to (not prefixed).
- `origin`: pose of the cell base in `parent`.
- `prefix`: prepended to all link, joint and material names (default empty).

## Tests

```bash
sudo apt install liburdfdom-tools   # provides check_urdf
pip install -r tests/requirements.txt
pytest tests
```

Installed-package smoke check (sourced workspace after `colcon build`):

```bash
./scripts/check_ros_package.sh
```
