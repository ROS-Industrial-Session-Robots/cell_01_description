import os
import socket

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess
from launch.substitutions import Command, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def _is_port_in_use(port: int = 7447) -> bool:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.2)
            return s.connect_ex(("127.0.0.1", port)) == 0
    except OSError:
        return False


def generate_launch_description():
    prefix = LaunchConfiguration("prefix")

    package_share = FindPackageShare("robot_cell_01_description")
    description_file = PathJoinSubstitution(
        [package_share, "urdf", "robot_cell_01.urdf.xacro"]
    )
    rviz_config = PathJoinSubstitution(
        [package_share, "rviz", "robot_cell_01.rviz"]
    )

    robot_description = ParameterValue(
        Command(["xacro ", description_file, " prefix:=", prefix]),
        value_type=str,
    )

    declared_arguments = [
        DeclareLaunchArgument(
            "prefix",
            default_value="",
            description="Prefix prepended to all link and joint names of the cell.",
        ),
    ]

    actions = []
    if os.environ.get("RMW_IMPLEMENTATION") == "rmw_zenoh_cpp":
        os.environ.setdefault("ZENOH_ROUTER_CHECK_ATTEMPTS", "10")
        if not _is_port_in_use(7447):
            actions.append(
                ExecuteProcess(
                    cmd=["ros2", "run", "rmw_zenoh_cpp", "rmw_zenohd"],
                    output="screen",
                )
            )

    nodes = [
        Node(
            package="joint_state_publisher_gui",
            executable="joint_state_publisher_gui",
            parameters=[{"robot_description": robot_description}],
        ),
        Node(
            package="robot_state_publisher",
            executable="robot_state_publisher",
            parameters=[{"robot_description": robot_description}],
        ),
        Node(
            package="rviz2",
            executable="rviz2",
            name="rviz2",
            output="screen",
            arguments=["-d", rviz_config],
        ),
    ]

    return LaunchDescription(declared_arguments + actions + nodes)
