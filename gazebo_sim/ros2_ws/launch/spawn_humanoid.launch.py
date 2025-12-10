from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import Command, FindExecutable, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare
import os

def generate_launch_description():
    pkg_name = 'digital_twin_pkg'
    
    # Get the share directory of the digital_twin_pkg
    pkg_share_dir = FindPackageShare(pkg_name).find(pkg_name)

    # Path to the URDF file
    urdf_file = os.path.join(pkg_share_dir, 'urdf', 'simple_humanoid.urdf')
    
    # Path to the world file
    world_file = os.path.join(FindPackageShare('gazebo_sim').find('gazebo_sim'), 'worlds', 'empty_world.world')

    # Start Gazebo server
    gazebo_server = Node(
        package='gazebo_ros',
        executable='gazebo_node',
        arguments=['-s', 'libgazebo_ros_factory.so', world_file],
        output='screen',
    )
    
    # Start Gazebo client
    gazebo_client = Node(
        package='gazebo_ros',
        executable='gzclient_node',
        output='screen',
    )

    # Create the robot_state_publisher node
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': Command(['xacro ', urdf_file])}],
    )

    # Spawn the entity (robot) in Gazebo
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-entity', 'simple_humanoid', '-topic', 'robot_description'],
        output='screen',
    )

    return LaunchDescription([
        gazebo_server,
        gazebo_client,
        robot_state_publisher_node,
        spawn_entity,
    ])
