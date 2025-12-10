# Data Model: The AI-Robot Brain (NVIDIA Isaac™)

**Feature Branch**: `002-isaac-ai-robot-brain`  
**Date**: 2025-12-10  
**Spec**: specs/002-isaac-ai-robot-brain/spec.md

## Key Conceptual Entities and Relationships

This module focuses on the advanced AI capabilities integrated with a robot, using NVIDIA Isaac technologies. The "data model" describes the conceptual entities and their interaction within the AI-Robot Brain architecture.

### 1. Humanoid Robot Model
-   **Description**: The digital representation of the humanoid robot within Isaac Sim, detailing its physical and kinematic properties, sensors, and actuators.
-   **Attributes**:
    -   `format`: USD (Universal Scene Description) is primary for Isaac Sim, also URDF/SDF.
    -   `geometry`: Links, joints, collision meshes, visual meshes.
    -   `physics_properties`: Mass, inertia, joint limits, friction.
    -   `sensor_attachments`: Configured simulated sensors (e.g., RGB-D cameras, LiDAR, IMU).
    -   `actuator_attachments`: Joint controllers, locomotion controllers.
-   **Relationships**:
    -   `simulated_in`: Isaac Sim
    -   `provides_data_to`: Visual SLAM Pipeline, Depth Perception Pipeline, AI Agent (observations)
    -   `receives_commands_from`: Nav2 Stack, Reinforcement Learning Environment, AI Agent (actions)

### 2. Isaac Sim
-   **Description**: The NVIDIA Omniverse-based extensible simulation platform for robotics, providing realistic physics, high-fidelity rendering, and APIs for controlling robots and environments.
-   **Attributes**:
    -   `simulation_engine`: PhysX.
    -   `rendering_engine`: RTX Renderer.
    -   `apis`: Python API (OmniGraph, USD Composer), Isaac ROS bridge.
-   **Relationships**:
    -   `simulates`: Humanoid Robot Model, Simulation Environment, Sensors.
    -   `hosts`: Visual SLAM Pipeline, Depth Perception Pipeline, Reinforcement Learning Environment, Synthetic Data Generator.
    -   `communicates_with`: Isaac ROS, Nav2 Stack, AI Agent (via ROS 2 bridge).

### 3. Isaac ROS
-   **Description**: NVIDIA's collection of hardware-accelerated ROS 2 packages for perception, navigation, and manipulation, optimized for NVIDIA GPUs.
-   **Attributes**:
    -   `components`: VSLAM, DNN inference, image processing, etc.
    -   `acceleration`: GPU-accelerated primitives.
-   **Relationships**:
    -   `provides`: Visual SLAM Pipeline, Depth Perception Pipeline (components).
    -   `integrates_with`: Isaac Sim (via ROS 2 bridge).
    -   `feeds_data_to`: Nav2 Stack, AI Agent.

### 4. Visual SLAM Pipeline
-   **Description**: Software components (e.g., Isaac ROS VSLAM) for simultaneous localization and mapping, building a map of the environment while tracking the robot's pose.
-   **Attributes**:
    -   `input`: Camera images (RGB, Depth), IMU data.
    -   `output`: Pose estimates, 3D map (e.g., point cloud, octomap).
    -   `algorithm`: Visual odometry, loop closure.
-   **Relationships**:
    -   `consumes_data_from`: Humanoid Robot Model (simulated sensors in Isaac Sim).
    -   `provides_data_to`: Nav2 Stack (for localization and mapping).
    -   `implemented_using`: Isaac ROS.

### 5. Depth Perception Pipeline
-   **Description**: Software components for processing depth sensor data (e.g., from RGB-D cameras) to generate depth maps, point clouds, or detect objects.
-   **Attributes**:
    -   `input`: Depth images, camera intrinsics.
    -   `output`: Depth maps, point clouds, object detections.
-   **Relationships**:
    -   `consumes_data_from`: Humanoid Robot Model (simulated depth camera in Isaac Sim).
    -   `provides_data_to`: Visual SLAM Pipeline, Nav2 Stack, AI Agent.
    -   `implemented_using`: Isaac ROS.

### 6. Nav2 Stack
-   **Description**: The ROS 2 navigation framework, enabling robots to autonomously navigate from a start to a goal pose, avoiding obstacles.
-   **Attributes**:
    -   `components`: Global planner, local planner, costmaps, recovery behaviors.
    -   `input`: Map, current pose, goal pose, sensor data.
    -   `output`: Velocity commands to robot.
-   **Relationships**:
    -   `consumes_data_from`: Visual SLAM Pipeline, Depth Perception Pipeline (for mapping, localization, obstacle detection).
    -   `controls`: Humanoid Robot Model (via Isaac Sim/ROS 2 bridge).
    -   `integrated_with`: Isaac ROS.

### 7. Reinforcement Learning Environment
-   **Description**: The setup within Isaac Sim (using its Python APIs) for defining an RL problem, including observations, actions, rewards, and physics-based interactions for training an AI agent.
-   **Attributes**:
    -   `observations`: Robot state, sensor readings, environment state.
    -   `actions`: Commands to robot actuators.
    -   `rewards`: Feedback signals for learning.
    -   `reset_conditions`: Criteria for episode restarts.
-   **Relationships**:
    -   `defined_in`: Isaac Sim (Python scripts).
    -   `trains`: AI Agent.
    -   `interacts_with`: Humanoid Robot Model.

### 8. AI Agent
-   **Description**: The software entity (e.g., a neural network) that learns to control the robot by interacting with the RL environment, based on sensory input and a learned policy.
-   **Attributes**:
    -   `policy`: Learned mapping from observations to actions.
    -   `model_architecture`: Neural network structure (e.g., PPO, SAC).
    -   `training_data`: Episodes from RL environment.
-   **Relationships**:
    -   `trained_in`: Reinforcement Learning Environment.
    -   `controls`: Humanoid Robot Model.
    -   `receives_observations_from`: Visual SLAM Pipeline, Depth Perception Pipeline.

### 9. Synthetic Data Generator
-   **Description**: Isaac Sim's capabilities for programmatically generating large datasets of simulated sensor data, often with ground truth labels, for training AI perception models.
-   **Attributes**:
    -   `data_types`: RGB-D images, LiDAR point clouds, semantic segmentation, bounding boxes.
    -   `randomization`: Domain randomization parameters.
-   **Relationships**:
    -   `integrated_in`: Isaac Sim.
    -   `generates_data_for`: Visual SLAM Pipeline, Depth Perception Pipeline (training).
