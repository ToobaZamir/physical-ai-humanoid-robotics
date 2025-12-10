# Data Model: ROS 2 Humanoid Control Fundamentals

**Feature Branch**: `001-ros2-humanoid-control`  
**Date**: 2025-12-10  
**Spec**: specs/001-ros2-humanoid-control/spec.md

## Key Conceptual Entities

This module focuses on teaching fundamental concepts and their practical implementation rather than defining a persistent data model for an application. The following are the key conceptual entities that students will interact with and understand.

### 1. ROS 2 Node
- **Description**: An executable process that performs computation. Nodes are the basic building blocks of a ROS 2 system.
- **Attributes**:
    - `name`: Unique identifier for the node.
    - `executable`: The program or script that the node runs.
    - `purpose`: The specific task or function the node performs (e.g., sensor data processing, motor control).

### 2. ROS 2 Topic
- **Description**: A named bus over which nodes exchange messages. Topics enable decoupled, asynchronous communication between different parts of a robot system.
- **Attributes**:
    - `name`: Unique identifier for the topic.
    - `message_type`: The structure of the data being exchanged (e.g., `sensor_msgs/msg/LaserScan`, `std_msgs/msg/String`).
    - `publisher`: Node(s) that send data to the topic.
    - `subscriber`: Node(s) that receive data from the topic.

### 3. ROS 2 Service
- **Description**: A request/reply communication mechanism between nodes, suitable for synchronous operations that return a result.
- **Attributes**:
    - `name`: Unique identifier for the service.
    - `request_type`: The structure of the data sent to the service.
    - `response_type`: The structure of the data received from the service.
    - `server`: Node that processes requests and sends responses.
    - `client`: Node that sends requests and waits for responses.

### 4. Python Agent
- **Description**: A Python script developed by students that implements control logic, decision-making, or task execution for a robot. It typically interacts with ROS 2 through `rclpy`.
- **Attributes**:
    - `logic`: The algorithmic steps for controlling the robot.
    - `ros_interface`: Mechanisms for publishing to topics, subscribing, and calling/providing services.

### 5. ROS 2 Controller
- **Description**: A software component within the ROS 2 ecosystem that translates high-level commands (e.g., from a Python agent) into low-level robot actions (e.g., joint angle commands for a physical or simulated robot).
- **Attributes**:
    - `command_interface`: Topic or service for receiving control inputs.
    - `feedback_interface`: Topic for providing robot state feedback.

### 6. URDF Model (Unified Robot Description Format)
- **Description**: An XML file format used in ROS to describe all aspects of a robot, including its kinematic and dynamic properties, visual appearance, and collision geometry.
- **Attributes (within XML structure)**:
    - `links`: Rigid parts of the robot.
    - `joints`: Connects links, defining their relative motion.
    - `visual`: Defines the visual properties of links (e.g., mesh files, colors).
    - `collision`: Defines the collision properties of links (e.g., collision meshes, primitives).

### 7. Gazebo Simulation
- **Description**: A powerful 3D robot simulator that accurately and efficiently simulates populations of robots in complex indoor and outdoor environments.
- **Attributes**:
    - `world_file`: XML file defining the simulation environment (e.g., terrain, objects).
    - `robot_model_loader`: Mechanism for importing URDF models into the simulation.
    - `physics_engine`: (e.g., ODE, Bullet, Simbody)
