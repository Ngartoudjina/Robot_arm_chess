import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():

    # CHEMINS — via FindPackageShare, plus de chemin absolu codé en dur
    xacro_file = PathJoinSubstitution([
        FindPackageShare("bras"),
        "urdf",
        "workcell.urdf.xacro"
    ])

    # ARGUMENTS
    declare_ur_type = DeclareLaunchArgument(
        "ur_type",
        default_value="ur5",
        description="Type de robot UR (ur3, ur5, ur10, ...)"
    )
    declare_name = DeclareLaunchArgument(
        "name",
        default_value="my_ur",
        description="Nom du robot"
    )

    ur_type = LaunchConfiguration("ur_type")
    name    = LaunchConfiguration("name")

    # GENERER LE ROBOT DESCRIPTION
    robot_description_content = Command([
        "xacro ", xacro_file,
        " name:=",    name,
        " ur_type:=", ur_type,
    ])

    robot_description = {"robot_description": robot_description_content}

    # NODES
    robot_state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="screen",
        parameters=[robot_description, {"use_sim_time": False}],
    )

    joint_state_publisher_gui = Node(
        package="joint_state_publisher_gui",
        executable="joint_state_publisher_gui",
        output="screen",
    )

    rviz_config = PathJoinSubstitution([
        FindPackageShare("ur_description"),
        "rviz",
        "view_robot.rviz"
    ])

    rviz_node = Node(
        package="rviz2",
        executable="rviz2",
        name="rviz2",
        arguments=["-d", rviz_config],
        output="screen",
    )

    return LaunchDescription([
        declare_ur_type,
        declare_name,
        robot_state_publisher,
        joint_state_publisher_gui,
        rviz_node,
    ])
