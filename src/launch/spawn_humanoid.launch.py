from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import Command
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    pkg_name = 'ros2_nodes' # Using the ros2_nodes package for convenience
    pkg_share_dir = get_package_share_directory(pkg_name)
    urdf_file = os.path.join(pkg_share_dir, 'urdf_models', 'simple_humanoid.urdf')

    # Create the launch_ros Node for robot_state_publisher
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': Command(['xacro ', urdf_file])}],
    )

    # Launch Gazebo
    gazebo_server = Node(
        package='gazebo_ros',
        executable='gazebo_node',
        arguments=['-s', 'libgazebo_ros_factory.so'], # This line used to start empty Gazebo world
        output='screen'
    )
    
    # Spawn the robot in Gazebo
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=['-entity', 'simple_humanoid', '-topic', 'robot_description'],
        output='screen'
    )

    return LaunchDescription([
        robot_state_publisher_node,
        gazebo_server,
        spawn_entity,
    ])
