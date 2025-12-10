# Data Model: The Digital Twin (Gazebo & Unity)

**Feature Branch**: `001-digital-twin-sim`  
**Date**: 2025-12-10  
**Spec**: specs/001-digital-twin-sim/spec.md

## Key Conceptual Entities and Relationships

This module focuses on the interaction and integration of various systems to form a digital twin. The "data model" describes the conceptual entities involved and how data flows between them.

### 1. Humanoid Robot Model
-   **Description**: The digital representation of the physical humanoid robot, defining its geometry, kinematics, dynamics, sensors, and actuators.
-   **Attributes**:
    -   `format`: URDF/SDF (for Gazebo)
    -   `geometry`: Links (rigid bodies), joints (connections between links).
    -   `physics_properties`: Mass, inertia, collision shapes.
    -   `sensor_attachments`: Locations and types of attached sensors (LiDAR, Depth Camera, IMU).
    -   `actuator_attachments`: Locations and types of actuators (e.g., joint motors).
-   **Relationships**:
    -   `simulated_in`: Gazebo Simulation
    -   `visualized_in`: Unity Environment
    -   `controlled_by`: ROS 2 Nodes (via actuators)
    -   `provides_data_from`: LiDAR Sensor, Depth Camera, IMU Sensor

### 2. Gazebo Simulation
-   **Description**: The physics-based simulation environment where the humanoid robot model operates, interacts with the environment, and generates sensor data.
-   **Attributes**:
    -   `world_definition`: SDF file defining the environment (terrain, objects, lighting).
    -   `physics_engine_config`: Gravity, time step, solver parameters.
    -   `simulated_time`: Current simulation time.
-   **Relationships**:
    -   `simulates`: Humanoid Robot Model, LiDAR Sensor, Depth Camera, IMU Sensor, Simulation Environment
    -   `communicates_with`: ROS 2 Nodes (via ROS 2 Gazebo plugins)
    -   `sends_data_to`: Unity Environment (indirectly via ROS 2)

### 3. Unity Environment
-   **Description**: The high-fidelity 3D visualization and interaction environment that mirrors the Gazebo simulation.
-   **Attributes**:
    -   `scene_assets`: 3D models of robots, environment, textures.
    -   `rendering_pipeline`: Visual quality settings.
    -   `ros_unity_bridge_config`: Connection settings to ROS 2.
-   **Relationships**:
    -   `visualizes`: Humanoid Robot Model, Simulation Environment, Sensor data (from ROS 2)
    -   `receives_data_from`: ROS 2 Nodes
    -   `sends_commands_to`: ROS 2 Nodes (for interactive control, if implemented)

### 4. ROS 2 Nodes
-   **Description**: Distributed processes that handle communication, control, and data processing within the digital twin architecture.
-   **Attributes**:
    -   `name`: Unique identifier for the node.
    -   `purpose`: Control, sensor processing, data bridging.
    -   `language`: Python (e.g., `rclpy`).
-   **Relationships**:
    -   `controls`: Humanoid Robot Model (in Gazebo)
    -   `receives_data_from`: LiDAR Sensor, Depth Camera, IMU Sensor (via Gazebo-ROS 2 bridge)
    -   `sends_data_to`: Unity Environment (via ROS-Unity Integration)
    -   `interacts_with`: Gazebo Simulation, Unity Environment

### 5. LiDAR Sensor
-   **Description**: Simulated 2D/3D laser range finder, generating point cloud or range array data.
-   **Attributes**:
    -   `range_min`, `range_max`: Minimum and maximum detection ranges.
    -   `horizontal_fov`, `vertical_fov`: Field of view.
    -   `update_rate`: Frequency of data publication.
    -   `noise_model`: Characteristics of simulated sensor noise.
-   **Relationships**:
    -   `simulated_by`: Gazebo Simulation (as a plugin)
    -   `publishes_to`: ROS 2 Nodes (e.g., `sensor_msgs/msg/LaserScan`, `sensor_msgs/msg/PointCloud2`)
    -   `visualized_in`: Unity Environment

### 6. Depth Camera
-   **Description**: Simulated camera generating depth and RGB image data.
-   **Attributes**:
    -   `image_resolution`: Width and height in pixels.
    -   `horizontal_fov`: Field of view.
    -   `update_rate`: Frequency of data publication.
    -   `distortion_model`: Characteristics of simulated lens distortion.
-   **Relationships**:
    -   `simulated_by`: Gazebo Simulation (as a plugin)
    -   `publishes_to`: ROS 2 Nodes (e.g., `sensor_msgs/msg/Image`, `sensor_msgs/msg/PointCloud2`)
    -   `visualized_in`: Unity Environment

### 7. IMU Sensor (Inertial Measurement Unit)
-   **Description**: Simulated sensor measuring linear acceleration, angular velocity, and orientation.
-   **Attributes**:
    -   `update_rate`: Frequency of data publication.
    -   `noise_model`: Characteristics of simulated sensor noise.
-   **Relationships**:
    -   `simulated_by`: Gazebo Simulation (as a plugin)
    -   `publishes_to`: ROS 2 Nodes (e.g., `sensor_msgs/msg/Imu`)
    -   `visualized_in`: Unity Environment

### 8. Simulation Environment
-   **Description**: The virtual world within which the robot operates, including static objects, dynamic elements, and environmental properties.
-   **Attributes**:
    -   `assets`: 3D models of static objects (buildings, terrain), dynamic objects (movable obstacles).
    -   `lighting_conditions`: Ambient light, directional light sources.
    -   `materials`: Physical properties of surfaces (friction, restitution).
-   **Relationships**:
    -   `defined_in`: Gazebo Simulation (world file)
    -   `replicated_in`: Unity Environment
    -   `interacts_with`: Humanoid Robot Model
