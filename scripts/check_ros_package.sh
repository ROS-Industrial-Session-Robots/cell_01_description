#!/usr/bin/env bash
# Check the installed ROS 2 package: the launch file loads, the cell expands
# (with and without a prefix) and check_urdf accepts it.
# Run in a sourced workspace after `colcon build`.
set -euo pipefail
PACKAGE=cell_01_description
SHARE=$(ros2 pkg prefix --share "$PACKAGE")
URDF=$(mktemp --suffix=.urdf)

ros2 launch "$PACKAGE" view_cell.launch.py --show-args

xacro "$SHARE/urdf/cell_01.urdf.xacro" > "$URDF"
check_urdf "$URDF"

xacro "$SHARE/urdf/cell_01.urdf.xacro" prefix:=cell1_ > "$URDF"
check_urdf "$URDF"
