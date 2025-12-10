# Quickstart: The AI-Robot Brain (NVIDIA Isaac™)

**Feature Branch**: `002-isaac-ai-robot-brain`  
**Date**: 2025-12-10  
**Spec**: specs/002-isaac-ai-robot-brain/spec.md

## Overview

This quickstart guide provides the minimum steps to set up a basic NVIDIA Isaac Sim environment with a humanoid robot and a conceptual overview of integrating Isaac ROS for perception.

## 1. Prerequisites (Assumes Ubuntu 20.04/22.04 with NVIDIA GPU)

-   **NVIDIA GPU**: Required for Isaac Sim and Isaac ROS.
-   **Docker / NVIDIA Container Toolkit**: Recommended for running Isaac ROS.
-   **Isaac Sim**: Installed and configured.
    -   **Reference**: [NVIDIA Isaac Sim Documentation](https://docs.omniverse.nvidia.com/app_isaacsim/app_isaacsim/overview.html)
-   **ROS 2 Humble/Iron**: Installed (as per Module 1 setup guide).
-   **Isaac ROS**: Installed (e.g., via Docker containers).
    -   **Reference**: [NVIDIA Isaac ROS Documentation](https://nvidia-isaac-ros.github.io/index.html)

## 2. Basic Isaac Sim Setup with Humanoid Robot

### 2.1 Launch Isaac Sim

Launch Isaac Sim from Omniverse Launcher or via command line.

### 2.2 Load a Humanoid Robot Model

1.  In Isaac Sim, open the "Content" browser.
2.  Navigate to `Isaac > Robots > Humanoids` (or similar path) and drag a humanoid robot (e.g., `franka_emika.usd` if available, or any bipedal robot) into your scene.
3.  Position the robot as desired.

### 2.3 Connect Isaac Sim to ROS 2

1.  Ensure you have the `isaac_ros_common` and `isaac_ros_ros_bridge` packages set up in your ROS 2 workspace (refer to Isaac ROS documentation).
2.  In Isaac Sim, enable the `omni.isaac.ros2_bridge` extension.
3.  Verify basic communication by running a simple ROS 2 command (e.g., `ros2 topic list` in a terminal where your ROS 2 environment is sourced) and checking for Isaac Sim-related topics.

## 3. Basic Perception Pipeline (Conceptual)

This section provides a high-level overview. Actual implementation will involve specific Isaac ROS packages.

### 3.1 Simulated Sensor Setup

Ensure your humanoid robot model in Isaac Sim has simulated cameras and/or LiDAR sensors attached and configured. These are often added via the Isaac Sim UI or Python scripting API.

### 3.2 Isaac ROS VSLAM (Conceptual)

1.  **Run Isaac ROS VSLAM Node**:
    ```bash
    # In a terminal where Isaac ROS container is running and ROS 2 sourced
    ros2 launch isaac_ros_vslam isaac_ros_vslam.launch.xml
    ```
    This node would subscribe to image topics from Isaac Sim.

2.  **Visualize Output**: Use `rviz2` to visualize the estimated robot pose (`/vslam/odom`) or the generated map.
    ```bash
    rviz2
    ```

## 4. Conceptual Nav2 Integration

This is a high-level overview. Full Nav2 integration is complex for bipedal robots.

1.  **Map Creation**: Generate a map of your Isaac Sim environment (e.g., using `slam_toolbox` or a known map).
2.  **Launch Nav2**: Launch the Nav2 stack, configured for your robot.
    ```bash
    ros2 launch nav2_bringup bringup_launch.py use_sim_time:=True autostart:=True map:=/path/to/your/map.yaml
    ```
3.  **Send Navigation Goal**: Use `rviz2` or a simple ROS 2 command to send a `PoseStamped` goal to Nav2.

This quickstart provides a foundational understanding. Further steps would involve detailed configuration, custom Python scripting for RL, and comprehensive testing.
