# ROS 2 Digital Twin Contracts

**Feature Branch**: `001-digital-twin-sim`  
**Date**: 2025-12-10  
**Spec**: specs/001-digital-twin-sim/spec.md

## Overview

This document defines the key ROS 2 topics and services used for communication and data exchange within the digital twin architecture, enabling interaction between Gazebo (simulation), Unity (visualization), and various ROS 2 nodes. These contracts facilitate robot control, sensor data streaming, and state synchronization.

## 1. Robot Control Topics

These topics are used by ROS 2 control nodes or agents to send commands to the simulated humanoid robot in Gazebo.

### 1.1 `cmd_vel` Topic (for base control)

-   **Purpose**: Command linear and angular velocities, typically for the robot's base.
-   **Message Type**: `geometry_msgs/msg/Twist`
-   **Description**: Publishes 3D linear and angular velocity commands.
-   **Example Fields**:
    -   `linear.x`: `float64` - Forward/backward linear velocity.
    -   `angular.z`: `float64` - Rotational angular velocity around Z-axis.

### 1.2 `joint_commands` Topic (for joint control)

-   **Purpose**: Send target positions, velocities, or efforts to individual robot joints.
-   **Message Type**: `trajectory_msgs/msg/JointTrajectory` (or similar for direct joint control)
-   **Description**: Publishes a trajectory of joint positions, velocities, and accelerations for multiple joints.
-   **Example Fields**:
    -   `joint_names`: `string[]` - Names of the joints being commanded.
    -   `points`: `trajectory_msgs/msg/JointTrajectoryPoint[]` - Array of trajectory points, each containing:
        -   `positions`: `float64[]`
        -   `velocities`: `float64[]`
        -   `accelerations`: `float64[]`
        -   `time_from_start`: `duration`

## 2. Sensor Data Topics

These topics are used by Gazebo to publish simulated sensor data to ROS 2 nodes and subsequently to Unity.

### 2.1 `lidar_scan` Topic

-   **Purpose**: Publish 2D or 3D LiDAR scan data from a simulated LiDAR sensor.
-   **Message Type**: `sensor_msgs/msg/LaserScan` (for 2D) or `sensor_msgs/msg/PointCloud2` (for 3D)
-   **Description**: Contains range measurements from a single plane (LaserScan) or a collection of 3D points (PointCloud2).
-   **Example `sensor_msgs/msg/LaserScan` Fields**:
    -   `header`: `std_msgs/msg/Header` (timestamp, frame_id).
    -   `angle_min`, `angle_max`: Start and end angles of the scan.
    -   `ranges`: `float32[]` - Array of range values.

### 2.2 `depth_camera_image` Topic

-   **Purpose**: Publish depth image data from a simulated depth camera.
-   **Message Type**: `sensor_msgs/msg/Image`
-   **Description**: Raw depth image data. Paired with `camera_info` for calibration.
-   **Example Fields**:
    -   `header`: `std_msgs/msg/Header`.
    -   `height`, `width`: Image dimensions.
    -   `encoding`: Encoding type (e.g., `32FC1` for float depth).
    -   `data`: `uint8[]` - Raw image data.

### 2.3 `camera_info` Topic (for depth camera)

-   **Purpose**: Publish camera calibration parameters for image topics.
-   **Message Type**: `sensor_msgs/msg/CameraInfo`
-   **Description**: Contains intrinsic and extrinsic parameters for the camera.

### 2.4 `imu_data` Topic

-   **Purpose**: Publish Inertial Measurement Unit (IMU) data, including orientation, angular velocity, and linear acceleration.
-   **Message Type**: `sensor_msgs/msg/Imu`
-   **Description**: Contains sensor data from an IMU.
-   **Example Fields**:
    -   `header`: `std_msgs/msg/Header`.
    -   `orientation`: `geometry_msgs/msg/Quaternion`.
    -   `angular_velocity`: `geometry_msgs/msg/Vector3`.
    -   `linear_acceleration`: `geometry_msgs/msg/Vector3`.

## 3. Robot State Feedback Topics

These topics provide real-time state information of the simulated robot from Gazebo to other ROS 2 nodes and Unity.

### 3.1 `joint_states` Topic

-   **Purpose**: Publish current positions, velocities, and efforts of all active joints on the robot.
-   **Message Type**: `sensor_msgs/msg/JointState`
-   **Description**: Provides a snapshot of the robot's joint configuration.
-   **Example Fields**:
    -   `header`: `std_msgs/msg/Header`.
    -   `name`: `string[]` - Names of the joints.
    -   `position`: `float64[]` - Current position of each joint.
    -   `velocity`: `float64[]` - Current velocity of each joint.
    -   `effort`: `float64[]` - Current effort of each joint.

### 3.2 `tf` Topic (Transforms)

-   **Purpose**: Publish coordinate frame transformations in the robot's kinematics tree and global frame.
-   **Message Type**: `tf2_msgs/msg/TFMessage`
-   **Description**: Contains an array of `geometry_msgs/msg/TransformStamped` messages, defining the relative pose between coordinate frames.

## 4. Services (if applicable for specific interactions)

While much of the digital twin interaction relies on topics, services could be used for specific synchronous requests, e.g., resetting the simulation, querying specific object properties, or triggering actions.

### 4.1 `reset_simulation` Service

-   **Purpose**: Reset the Gazebo simulation to its initial state.
-   **Service Type**: `std_srvs/srv/Empty` (or custom equivalent)
-   **Description**: A simple service to trigger a simulation reset.

**Note**: The exact message types and topic/service names may vary based on specific Gazebo plugins and ROS-Unity Integration packages used. This document outlines the conceptual interfaces.
