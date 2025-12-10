from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='ros2_nodes',
            executable='talker_node',
            name='talker_node',
            output='screen'
        ),
        Node(
            package='ros2_nodes',
            executable='listener_node',
            name='listener_node',
            output='screen'
        )
    ])