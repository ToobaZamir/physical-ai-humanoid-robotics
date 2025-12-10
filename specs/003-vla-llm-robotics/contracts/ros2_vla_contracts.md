# ROS 2 VLA Contracts for AI-Robot Brain

**Feature Branch**: `003-vla-llm-robotics`  
**Date**: 2025-12-10  
**Spec**: specs/003-vla-llm-robotics/spec.md

## Overview

This document defines the key ROS 2 topics and services used for communication and data exchange within the Vision-Language-Action (VLA) architecture. These interfaces enable the integration of voice commands, large language models (LLMs) for cognitive planning, multi-modal sensor fusion, and robot control for autonomous humanoid tasks.

## 1. Speech-to-Text (OpenAI Whisper) Interfaces

### 1.1 `audio_input` Topic

-   **Purpose**: Stream raw audio data from a microphone (simulated or real) to the OpenAI Whisper integration.
-   **Message Type**: `audio_common_msgs/msg/AudioData` (or `sensor_msgs/msg/CompressedImage` if encoding is used for audio)
-   **Description**: Contains raw audio samples.

### 1.2 `whisper_transcription` Topic

-   **Purpose**: Publish the text transcription result from OpenAI Whisper.
-   **Message Type**: `std_msgs/msg/String`
-   **Description**: Contains the transcribed text from the audio input.

## 2. Natural Language Processing (LLM) Interfaces

### 2.1 `natural_language_command` Topic

-   **Purpose**: Input for the LLM, providing high-level natural language instructions from the user (e.g., from `whisper_transcription` or direct text input).
-   **Message Type**: `std_msgs/msg/String`
-   **Description**: User's natural language command for the robot.

### 2.2 `llm_action_plan` Topic/Service (Custom Message)

-   **Purpose**: Output from the LLM, representing a structured plan of ROS 2 actions derived from the natural language command. This might be a custom message type for a sequence of actions.
-   **Message Type**: Custom (e.g., `vla_msgs/msg/ActionSequence`)
-   **Description**: An ordered list of atomic ROS 2 actions or high-level navigation/manipulation goals.
    -   **Example `Action` Fields (within `ActionSequence`)**:
        -   `action_type`: `string` (e.g., "NAVIGATE_TO_POSE", "GRASP_OBJECT", "MOVE_JOINT")
        -   `target_pose`: `geometry_msgs/msg/PoseStamped` (if applicable)
        -   `object_id`: `string` (if applicable)
        -   `joint_angles`: `float64[]` (if applicable)

## 3. Multi-Modal Interaction Interfaces

These topics combine information from various sensors to provide context for the LLM and robot.

### 3.1 `gesture_input` Topic (Custom Message)

-   **Purpose**: Publish detected gestures from vision systems (e.g., pointing, waving) to provide spatial or contextual cues.
-   **Message Type**: Custom (e.g., `vla_msgs/msg/Gesture`)
-   **Description**: Contains information about detected gestures, including type, direction, and associated visual targets.

### 3.2 `visual_scene_description` Topic (Custom Message)

-   **Purpose**: Publish a semantic description or object detections from the robot's vision system, providing context for NL commands.
-   **Message Type**: Custom (e.g., `vla_msgs/msg/SceneDescription`) or standard (e.g., `vision_msgs/msg/Detection2DArray`)
-   **Description**: List of detected objects, their properties, and spatial relationships in the robot's field of view.

## 4. Robot Control Interfaces (Used by ROS 2 Action Planner/Executive)

These are standard ROS 2 interfaces for commanding the robot.

### 4.1 `cmd_vel` Topic

-   **Purpose**: Send linear and angular velocity commands for basic robot locomotion.
-   **Message Type**: `geometry_msgs/msg/Twist`

### 4.2 `navigation_goal` Topic

-   **Purpose**: Send a pose goal to the Nav2 stack for autonomous navigation.
-   **Message Type**: `geometry_msgs/msg/PoseStamped`

### 4.3 `manipulation_action` Service/Action (MoveIt integration)

-   **Purpose**: Trigger robot manipulation actions (e.g., pick and place).
-   **Message Type**: `moveit_msgs/action/ExecuteTrajectory` or custom action.

## 5. Services (for system control/querying)

### 5.1 `reset_vla_system` Service

-   **Purpose**: Reset the VLA pipeline and robot state.
-   **Service Type**: `std_srvs/srv/Empty` (or custom)
-   **Description**: Triggers a reset of VLA components.

**Note**: Custom message types (e.g., `vla_msgs/msg/ActionSequence`, `vla_msgs/msg/Gesture`) would need to be defined in a dedicated ROS 2 package. The exact message types and topic/service names may vary based on specific LLM integration, gesture recognition libraries, and robot manipulation frameworks.
