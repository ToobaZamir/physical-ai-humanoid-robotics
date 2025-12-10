---

description: "Task list for The Digital Twin (Gazebo & Unity) feature implementation"
---

# Tasks: The Digital Twin (Gazebo & Unity)

**Input**: Design documents from `/specs/001-digital-twin-sim/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/, quickstart.md

**Tests**: Test tasks are included as they are integral to verifying the simulation and visualization integration.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

-   **Simulation (Gazebo/ROS 2)**: `gazebo_sim/models`, `gazebo_sim/worlds`, `gazebo_sim/plugins`, `gazebo_sim/ros2_ws/`
-   **Visualization (Unity)**: `unity_viz/Assets`, `unity_viz/Packages`, `unity_viz/ProjectSettings`

## Phase 1: Setup (Project Initialization & Environment Configuration)

**Purpose**: Establish the core project structure for both simulation and visualization components, and document necessary environment setups.

- [ ] T001 Create the base directory structure `gazebo_sim/models`, `gazebo_sim/worlds`, `gazebo_sim/plugins`, `gazebo_sim/ros2_ws/src/robot_control`, `gazebo_sim/ros2_ws/src/sensor_processing`, `gazebo_sim/ros2_ws/launch`
- [ ] T002 Create the base directory structure `unity_viz/Assets/Scenes`, `unity_viz/Assets/Scripts`, `unity_viz/Assets/Models`, `unity_viz/Packages`, `unity_viz/ProjectSettings`
- [ ] T003 Document Unity Hub and Unity Editor installation for various OS in `docs/digital_twin_setup.md`
- [ ] T004 Document installation of ROS-Unity Integration packages via Unity Package Manager in `docs/digital_twin_setup.md`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Establish minimal working environments for ROS 2 simulation and Unity visualization before specific user stories.

- [ ] T005 Create a ROS 2 package `digital_twin_pkg` in `gazebo_sim/ros2_ws/src/digital_twin_pkg` with dependencies `rclpy`, `gazebo_msgs`, `geometry_msgs`, `sensor_msgs`
- [ ] T006 Initialize an empty Unity project within the `unity_viz/` directory
- [ ] T007 Configure ROS 2 environment in `gazebo_sim/ros2_ws/` for development

---

## Phase 3: User Story 1 - Create and Run Gazebo Simulations with Humanoid Robots (Priority: P1) 🎯 MVP

**Goal**: Students can set up and execute Gazebo simulations featuring humanoid robot models within custom-built environments, observing realistic physics and robot behavior.

**Independent Test**: Launch Gazebo with a humanoid robot model and observe correct movement based on simple commands.

### Implementation for User Story 1

- [ ] T008 [US1] Create a simple humanoid URDF/SDF model (`simple_humanoid.urdf`) in `gazebo_sim/models/`
- [ ] T009 [US1] Create a basic Gazebo world file (`empty_world.world`) in `gazebo_sim/worlds/`
- [ ] T010 [US1] Create a ROS 2 launch file (`spawn_humanoid.launch.py`) to launch Gazebo with `empty_world.world` and spawn `simple_humanoid.urdf` in `gazebo_sim/ros2_ws/launch/`
- [ ] T011 [US1] Create a simple Python ROS 2 node (`robot_commander.py`) to publish `cmd_vel` (`geometry_msgs/msg/Twist`) commands to the robot in `gazebo_sim/ros2_ws/src/robot_control/`
- [ ] T012 [US1] Update `setup.py` for `robot_commander.py` in `gazebo_sim/ros2_ws/src/robot_control/` (within `digital_twin_pkg`)
- [ ] T013 [US1] Verify `simple_humanoid.urdf` launches correctly in Gazebo and responds to `cmd_vel` commands

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently.

---

## Phase 4: User Story 2 - Integrate High-fidelity Visualization with Unity (Priority: P1)

**Goal**: Students can establish a connection between Gazebo/ROS 2 and Unity, enabling high-fidelity visual rendering of the simulated robotics environment and humanoid robot interactions.

**Independent Test**: Set up a Unity environment that visually mirrors the Gazebo simulation and interacts with ROS 2.

### Implementation for User Story 2

- [ ] T014 [US2] Import humanoid robot 3D model (e.g., FBX, or via URDF Importer) into Unity project in `unity_viz/Assets/Models/`
- [ ] T015 [US2] Configure ROS-Unity Integration to connect to ROS 2 in Unity project (`unity_viz/Packages` and `unity_viz/ProjectSettings` modifications)
- [ ] T016 [US2] Create C# script (`RobotStateVisualizer.cs`) to subscribe to `/tf` and `/joint_states` topics and update robot model in `unity_viz/Assets/Scripts/`
- [ ] T017 [US2] Create a Unity scene (`GazeboMirror.unity`) that visualizes the Gazebo environment and robot in `unity_viz/Assets/Scenes/`
- [ ] T018 [US2] Verify Unity visualization accurately reflects robot movements from Gazebo simulation

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently.

---

## Phase 5: User Story 3 - Simulate and Process Sensor Data (LiDAR, Depth Cameras, IMUs) (Priority: P2)

**Goal**: Students can configure and integrate various simulated sensors (LiDAR, Depth Cameras, IMUs) within Gazebo, ensuring their accurate data output is accessible and usable by ROS 2 nodes for perception tasks.

**Independent Test**: Run simulations that generate sensor data and verify that this data is accurately received and interpretable by ROS 2 nodes.

### Implementation for User Story 3

- [ ] T019 [US3] Add simulated LiDAR sensor plugin to `simple_humanoid.urdf` in `gazebo_sim/models/`
- [ ] T020 [US3] Add simulated Depth Camera sensor plugin to `simple_humanoid.urdf` in `gazebo_sim/models/`
- [ ] T021 [US3] Add simulated IMU sensor plugin to `simple_humanoid.urdf` in `gazebo_sim/models/`
- [ ] T022 [US3] Create Python ROS 2 node (`lidar_processor.py`) to subscribe to `lidar_scan` topic and perform basic processing/visualization in `gazebo_sim/ros2_ws/src/sensor_processing/`
- [ ] T023 [US3] Create Python ROS 2 node (`camera_processor.py`) to subscribe to `depth_camera_image` and `camera_info` topics and perform basic processing/visualization in `gazebo_sim/ros2_ws/src/sensor_processing/`
- [ ] T024 [US3] Create Python ROS 2 node (`imu_processor.py`) to subscribe to `imu_data` topic and perform basic processing/visualization in `gazebo_sim/ros2_ws/src/sensor_processing/`
- [ ] T025 [US3] Update `setup.py` for `lidar_processor.py`, `camera_processor.py`, `imu_processor.py` in `gazebo_sim/ros2_ws/src/sensor_processing/` (within `digital_twin_pkg`)
- [ ] T026 [US3] Verify accurate sensor data (LiDAR, Depth Camera, IMU) is published from Gazebo to ROS 2 topics and correctly processed by respective ROS 2 nodes

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: General improvements and final checks across the entire module.

- [ ] T027 Refine documentation for all examples in `docs/digital_twin_setup.md` and inline comments
- [ ] T028 Ensure all code examples are reproducible and include clear setup instructions
- [ ] T029 Conduct final review of all Python and C# code for adherence to best practices and readability
- [ ] T030 Validate time synchronization between Gazebo, Unity, and ROS 2
- [ ] T031 Run all quickstart.md validation steps to ensure reproducibility

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately.
- **Foundational (Phase 2)**: Depends on Setup completion.
- **User Stories (Phase 3+)**: All depend on Foundational phase completion.
  - User stories can then proceed in parallel (if staffed) or sequentially in priority order (P1 → P1 → P2).
- **Polish (Final Phase)**: Depends on all desired user stories being complete.

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2). No dependencies on other stories.
- **User Story 2 (P1)**: Can start after Foundational (Phase 2). Depends on US1 for Gazebo simulation and robot state.
- **User Story 3 (P2)**: Can start after Foundational (Phase 2). Depends on US1 for Gazebo simulation and robot model.

### Within Each User Story

- Implementation tasks are ordered logically (e.g., models before services/plugins).
- Core implementation before integration.
- Story complete before moving to next priority.

### Parallel Opportunities

- **Phase 1**: T001, T002 (directory structures), T003, T004 (documentation) can run in parallel.
- **Phase 2**: T005, T006 (ROS 2 package and Unity project initialization) can run in parallel.
- **US1**: T008, T009 (URDF/SDF and world file), T011, T012 (robot commander node and its setup.py) can have parallel aspects.
- **US2**: T014, T015 (Unity setup) can run in parallel. T016, T017 (scripting and scene creation) can run in parallel.
- **US3**: T019, T020, T021 (sensor plugins) can be added in parallel. T022, T023, T024 (sensor processing nodes) can be developed in parallel.
- **Phase 6**: All polish and review tasks can run in parallel.

---

## Parallel Example: User Story 1

```bash
# Example of parallel task execution within User Story 1

# Create URDF/SDF model and Gazebo world file in parallel
run_task T008
run_task T009

# After model and world, create launch file, robot commander node and its setup.py
# (robot_commander.py and its setup.py can be parallel)
run_task T010
run_task T011
run_task T012

# Then verify
run_task T013
```

## Implementation Strategy

### MVP First (User Story 1 & 2 Only)

1.  Complete Phase 1: Setup
2.  Complete Phase 2: Foundational
3.  Complete Phase 3: User Story 1 (P1)
4.  Complete Phase 4: User Story 2 (P1)
5.  **STOP and VALIDATE**: Test User Story 1 and User Story 2 independently and together.
6.  Deploy/demo if ready (demonstrates basic Gazebo simulation and Unity visualization).

### Incremental Delivery

1.  Complete Setup + Foundational → Foundation ready.
2.  Add User Story 1 → Test independently → Deploy/Demo (Gazebo simulation MVP!).
3.  Add User Story 2 → Test independently → Deploy/Demo (Unity visualization MVP!).
4.  Add User Story 3 → Test independently → Deploy/Demo (Full digital twin with sensor data).

### Parallel Team Strategy

With multiple developers:

1.  Team completes Setup + Foundational together.
2.  Once Foundational is done:
    -   Developer A: User Story 1 (P1)
    -   Developer B: User Story 2 (P1)
    -   Developer C: User Story 3 (P2)
3.  Stories complete and integrate independently.

---

## Notes

-   [P] tasks = different files, no dependencies
-   [Story] label maps task to specific user story for traceability
-   Each user story should be independently completable and testable
-   Verify tests fail before implementing
-   Commit after each task or logical group
-   Stop at any checkpoint to validate story independently
-   Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
