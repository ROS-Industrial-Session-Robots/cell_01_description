from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    prefix = LaunchConfiguration("prefix")

    package_share = FindPackageShare("cell_01_description")
    description_file = PathJoinSubstitution(
        [package_share, "urdf", "cell_01.urdf.xacro"]
    )
    rviz_config = PathJoinSubstitution(
        [package_share, "rviz", "cell_01.rviz"]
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

    return LaunchDescription(declared_arguments + nodes)
