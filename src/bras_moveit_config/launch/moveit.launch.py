import os
import yaml
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, TimerAction
from launch.substitutions import Command, FindExecutable, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():

    declare_ur_type = DeclareLaunchArgument("ur_type", default_value="ur5")
    declare_name    = DeclareLaunchArgument("name",    default_value="my_ur")
    ur_type = LaunchConfiguration("ur_type")
    name    = LaunchConfiguration("name")

    moveit_pkg = get_package_share_directory("bras_moveit_config")
    bras_pkg   = get_package_share_directory("bras")

    # URDF
    robot_description_content = Command([
        PathJoinSubstitution([FindExecutable(name="xacro")]),
        " ", os.path.join(bras_pkg, "urdf", "workcell.urdf.xacro"),
        " name:=", name,
        " ur_type:=", ur_type,
    ])
    robot_description = {"robot_description": robot_description_content}

    # SRDF
    with open(os.path.join(moveit_pkg, "config", "my_ur.srdf"), "r") as f:
        srdf_content = f.read()
    robot_description_semantic = {"robot_description_semantic": srdf_content}

    # Kinematics — float natif Python, pas de conversion en string
    kinematics = {
        "arm": {
            "kinematics_solver": "kdl_kinematics_plugin/KDLKinematicsPlugin",
            "kinematics_solver_search_resolution": 0.005,
            "kinematics_solver_timeout": 0.005,
            "kinematics_solver_attempts": 3,
        }
    }

    # Joint limits
    with open(os.path.join(moveit_pkg, "config", "joint_limits.yaml"), "r") as f:
        joint_limits = yaml.safe_load(f)

    move_group_params = {
        "robot_description_kinematics": kinematics,
        "planning_pipelines": ["ompl"],
        "default_planning_pipeline": "ompl",
        "ompl": {
            "planning_plugins": ["ompl_interface/OMPLPlanner"],
            "request_adapters": [
                "default_planning_request_adapters/ResolveConstraintFrames",
                "default_planning_request_adapters/ValidateWorkspaceBounds",
                "default_planning_request_adapters/CheckStartStateBounds",
                "default_planning_request_adapters/CheckStartStateCollision",
            ],
            "response_adapters": [
                "default_planning_response_adapters/AddTimeOptimalParameterization",
                "default_planning_response_adapters/ValidateSolution",
                "default_planning_response_adapters/DisplayMotionPath",
            ],
        },
        "moveit_controller_manager":
            "moveit_simple_controller_manager/MoveItSimpleControllerManager",
        "moveit_simple_controller_manager": {
            "controller_names": ["joint_trajectory_controller", "gripper_controller"],
            "joint_trajectory_controller": {
                "type": "FollowJointTrajectory",
                "action_ns": "follow_joint_trajectory",
                "default": True,
                "joints": [
                    "shoulder_pan_joint", "shoulder_lift_joint", "elbow_joint",
                    "wrist_1_joint", "wrist_2_joint", "wrist_3_joint",
                ],
            },
            "gripper_controller": {
                "type": "FollowJointTrajectory",
                "action_ns": "follow_joint_trajectory",
                "default": True,
                "joints": ["left_finger_joint", "right_finger_joint"],
            },
        },
        "use_sim_time": False,
    }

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

    move_group = Node(
        package="moveit_ros_move_group",
        executable="move_group",
        output="screen",
        parameters=[
            robot_description,
            robot_description_semantic,
            move_group_params,
            joint_limits,
        ],
    )

    # RViz sans kinematics — les lit depuis move_group via le serveur de paramètres
    rviz_node = Node(
        package="rviz2",
        executable="rviz2",
        name="rviz2",
        output="screen",
        parameters=[
            robot_description,
            robot_description_semantic,
            {"use_sim_time": False},
        ],
    )

    # Lancer RViz 3 secondes apres move_group pour eviter le conflit
    rviz_delayed = TimerAction(period=3.0, actions=[rviz_node])

    return LaunchDescription([
        declare_ur_type,
        declare_name,
        robot_state_publisher,
        joint_state_publisher_gui,
        move_group,
        rviz_delayed,
    ])
