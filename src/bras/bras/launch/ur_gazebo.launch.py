import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():

    package_name = "bras"

# 1. Déclarer l'argument 'use_sim_time' pour ce fichier
    declare_use_sim_time = DeclareLaunchArgument(
        'use_sim_time',
        default_value='true', # Défini à 'true' par défaut
        description='Use simulation (Gazebo) clock if true'
    )
    # 2. Lire la valeur de l'argument (cette ligne existait déjà)
    use_sim_time = LaunchConfiguration("use_sim_time")

    # DEFINIR LES CHEMINS
    # Assurez-vous que ce chemin est correct sur votre machine
    xacro_file = "/home/christian/arm_ws/src/bras/urdf/workcell.urdf.xacro"

    # Récupération du chemin du package ros_gz_sim pour lancer Gazebo
    pkg_ros_gz_sim = FindPackageShare('ros_gz_sim').find('ros_gz_sim')

    #  GENERER LE ROBOT DESCRIPTION
    robot_description_content = Command(
        [
            'xacro ', xacro_file,
            ' name:=my_ur',
            ' ur_type:=ur5', # Attention: vous aviez dit UR5 (cb3) avant, ici c'est UR5e. Vérifiez bien votre besoin.
        ]
    )
    
    robot_description = {'robot_description': robot_description_content}


    # A. Robot State Publisher
    node_robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[robot_description]
    )



    #  RViz2
    node_rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
    )



    default_world = os.path.join(
        get_package_share_directory(package_name),
        'worlds',
        'empty_gz.world'
        )    
    
    world = LaunchConfiguration('world')

    world_arg = DeclareLaunchArgument(
        'world',
        default_value=default_world,
        description='World to load'
        )

    # Include the Gazebo launch file, provided by the ros_gz_sim package
    gz_sim = IncludeLaunchDescription(
                PythonLaunchDescriptionSource([os.path.join(
                    get_package_share_directory('ros_gz_sim'), 'launch', 'gz_sim.launch.py')]),
                    launch_arguments={'gz_args': ['-r -v4 ', world], 'on_exit_shutdown': 'true'}.items()
             )

    # Ce noeud prend le topic "robot_description" et l'envoie à Gazebo
    spawn_entity = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-topic', 'robot_description', 
            '-name','my_ur',      
            '-z', '0.0'                   
        ],
        output='screen'
    )

    #  Lancer le Joint State Broadcaster (Pour lire les positions)
    load_joint_state_broadcaster = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["joint_state_broadcaster"],
        output="screen",
    )

    #  Lancer le Trajectory Controller (Pour piloter le robot)
    load_joint_trajectory_controller = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["joint_trajectory_controller"],
        output="screen",
    )
  
    package_name = "bras"
    bridge_params = os.path.join(get_package_share_directory(package_name),'config','gz_bridge.yaml')
    ros_gz_bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        arguments=[
            '--ros-args',
            '-p',
            f'config_file:={bridge_params}',
        ]
    )

    ros_gz_image_bridge = Node(
        package="ros_gz_image",
        executable="image_bridge",
        arguments=["/camera/image_raw"]
    )



    # RETOURNER LA DESCRIPTION
    return LaunchDescription([
        node_robot_state_publisher,
        load_joint_state_broadcaster,
        load_joint_trajectory_controller,
        node_rviz,
        world_arg,
        gz_sim,       
        spawn_entity, 
        ros_gz_bridge,
        ros_gz_image_bridge,      
    ])
