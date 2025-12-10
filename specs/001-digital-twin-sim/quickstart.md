# Quickstart: The Digital Twin (Gazebo & Unity)

**Feature Branch**: `001-digital-twin-sim`  
**Date**: 2025-12-10  
**Spec**: specs/001-digital-twin-sim/spec.md

## Overview

This quickstart guide provides the minimum steps to set up a basic digital twin environment, including a Gazebo simulation with a humanoid robot and a conceptual overview of connecting it to a Unity visualization.

## 1. Prerequisites (Assumes ROS 2 Humble/Iron on Ubuntu 22.04)

-   ROS 2 Humble/Iron installed (as per Module 1 setup guide).
-   Gazebo installed (usually with ROS 2 desktop install).
-   Unity Hub and Unity Editor installed on your development machine (Windows, macOS, or Linux).
    -   **Reference**: [Unity Download Archive](https://unity3d.com/get-unity/download/archive)

## 2. Basic Gazebo Simulation Setup

### 2.1 Create a ROS 2 Workspace and Package

If you don't have one, create a ROS 2 workspace:
```bash
mkdir -p ~/digital_twin_ws/src
cd ~/digital_twin_ws/src
ros2 pkg create --build-type ament_python digital_twin_pkg --dependencies rclpy gazebo_msgs geometry_msgs sensor_msgs
```

### 2.2 Create a Simple Robot Model (e.g., in URDF)

Place a simple URDF file (e.g., `simple_humanoid.urdf`) in `~/digital_twin_ws/src/digital_twin_pkg/urdf/`.
*Example content for `simple_humanoid.urdf` (similar to Module 1, but include Gazebo plugins for sensor simulation later):*

```xml
<?xml version="1.0"?>
<robot name="simple_humanoid">
  <link name="base_link">
    <visual><geometry><box size="0.1 0.1 0.1"/></geometry></visual>
    <collision><geometry><box size="0.1 0.1 0.1"/></geometry></collision>
    <inertial><mass value="0.5"/><inertia ixx="0.001" ixy="0.0" ixz="0.0" iyy="0.001" iyz="0.0" izz="0.001"/></inertial>
  </link>
  <!-- Example of a simple joint and link -->
  <joint name="joint1" type="revolute">
    <parent link="base_link"/><child link="link1"/>
    <origin xyz="0 0 0.05" rpy="0 0 0"/>
    <axis xyz="0 0 1"/>
    <limit lower="-1.57" upper="1.57" effort="100" velocity="10"/>
  </joint>
  <link name="link1">
    <visual><geometry><cylinder length="0.2" radius="0.02"/></geometry></visual>
    <collision><geometry><cylinder length="0.2" radius="0.02"/></geometry></collision>
    <inertial><mass value="0.1"/><inertia ixx="0.0001" ixy="0.0" ixz="0.0" iyy="0.0001" iyz="0.0" izz="0.0001"/></inertial>
  </link>
  <!-- Add Gazebo plugin for ROS 2 control (requires more setup) -->
  <!--
  <gazebo>
    <plugin filename="libgazebo_ros2_control.so" name="gazebo_ros2_control">
      <robot_param>robot_description</robot_param>
      <robot_param_node>robot_state_publisher</robot_param_node>
      <parameters>$(find digital_twin_pkg)/config/controllers.yaml</parameters>
    </plugin>
  </gazebo>
  -->
</robot>
```

### 2.3 Create a Launch File to Spawn Robot in Gazebo

Place `spawn_robot.launch.py` in `~/digital_twin_ws/src/digital_twin_pkg/launch/`:

```python
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import Command
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    pkg_share_dir = get_package_share_directory('digital_twin_pkg')
    urdf_file = os.path.join(pkg_share_dir, 'urdf', 'simple_humanoid.urdf')

    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': Command(['xacro ', urdf_file])}],
    )

    gazebo_server = Node(
        package='gazebo_ros',
        executable='gazebo_node',
        arguments=['-s', 'libgazebo_ros_factory.so'],
        output='screen'
    )
    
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
```

### 2.4 Build and Launch Gazebo Simulation

```bash
cd ~/digital_twin_ws
colcon build --packages-select digital_twin_pkg
source install/setup.bash

ros2 launch digital_twin_pkg spawn_robot.launch.py
```
You should see Gazebo launch with your `simple_humanoid` robot.

## 3. Conceptual Unity Setup (High-Level)

1.  **Create a New Unity Project**: Open Unity Hub, create a new 3D project.
2.  **Install ROS-Unity Integration**: Follow instructions from [Unity Robotics Hub](https://github.com/Unity-Technologies/Unity-Robotics-Hub) to install the ROS-Unity Integration packages via Unity Package Manager.
3.  **Import Robot Model**: Import your `simple_humanoid` model (e.g., as an FBX or URDF import via Unity packages) into your Unity project.
4.  **Connect to ROS 2**: Configure the ROS-Unity Integration to connect to your ROS 2 environment (e.g., setting ROS_DOMAIN_ID, ROS_IP, etc.).
5.  **Visualize Robot State**: Develop C# scripts in Unity to subscribe to ROS 2 topics (e.g., `/tf`, `/joint_states`) published by your Gazebo simulation (via `gazebo_ros_pkgs` or `ros_ign_gazebo`) and update the corresponding 3D model in Unity.

This quickstart provides a foundation. Further steps would involve sensor integration, control, and advanced visualization.
