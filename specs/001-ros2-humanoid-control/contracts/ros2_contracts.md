# ROS 2 Contracts for Humanoid Control Fundamentals

**Feature Branch**: `001-ros2-humanoid-control`  
**Date**: 2025-12-10  
**Spec**: specs/001-ros2-humanoid-control/spec.md

## Overview

This document outlines the conceptual "contracts" in the form of ROS 2 Topics and Services that students will implement as part of learning ROS 2 fundamentals for humanoid control. These are not formal API schemas in the traditional web service sense, but rather definitions of the communication interfaces within the ROS 2 ecosystem.

## 1. Topics

### 1.1 `chatter` Topic

-   **Purpose**: Demonstrates basic publisher-subscriber communication.
-   **Message Type**: `std_msgs/msg/String`
-   **Description**: A simple string message to be published by a "talker" node and subscribed to by a "listener" node.
-   **Example Fields**:
    -   `data`: `string` - The string message (e.g., "Hello, ROS 2!").

### 1.2 `robot_command` Topic

-   **Purpose**: Allows Python agents to send control commands to a robot controller.
-   **Message Type**: `geometry_msgs/msg/Twist` or `sensor_msgs/msg/JointState` (depending on controller type)
-   **Description**: Commands for robot movement (linear/angular velocities for `Twist`) or joint positions/velocities/efforts (`JointState`).
-   **Example `geometry_msgs/msg/Twist` Fields**:
    -   `linear.x`: `float64` - Linear velocity in X direction.
    -   `angular.z`: `float64` - Angular velocity around Z axis.
-   **Example `sensor_msgs/msg/JointState` Fields**:
    -   `name`: `string[]` - Names of the joints.
    -   `position`: `float64[]` - Position of each joint.
    -   `velocity`: `float64[]` - Velocity of each joint.
    -   `effort`: `float64[]` - Effort of each joint.

## 2. Services

### 2.1 `add_two_ints` Service

-   **Purpose**: Demonstrates basic service server-client communication for a synchronous operation.
-   **Service Type**: `example_interfaces/srv/AddTwoInts` (or custom equivalent)
-   **Description**: A service that takes two integers as input and returns their sum.
-   **Request Fields**:
    -   `a`: `int64` - First integer.
    -   `b`: `int64` - Second integer.
-   **Response Fields**:
    -   `sum`: `int64` - The sum of `a` and `b`.