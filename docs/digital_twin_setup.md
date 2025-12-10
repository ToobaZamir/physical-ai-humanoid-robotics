# Digital Twin Setup: Unity Hub and Unity Editor Installation

This guide provides instructions for installing Unity Hub and Unity Editor on various operating systems.

## 1. Install Unity Hub

Unity Hub is a standalone application that streamlines your Unity workflows. It allows you to manage your Unity projects and installations.

**Download**: Visit the [Unity Download Archive](https://unity3d.com/get-unity/download/archive) and download the appropriate Unity Hub version for your operating system (Windows, macOS, Linux).

**Installation**:
-   **Windows**: Run the downloaded executable and follow the on-screen instructions.
-   **macOS**: Open the `.dmg` file and drag Unity Hub to your Applications folder.
-   **Linux**: Follow the instructions provided on the Unity website for installing the `.AppImage` or using your distribution's package manager if available.

## 2. Install Unity Editor

Once Unity Hub is installed, you can use it to install Unity Editor versions.

1.  **Open Unity Hub**: Launch the Unity Hub application.
2.  **Go to Installs Tab**: In the left sidebar, click on "Installs".
3.  **Add Editor**: Click the "Install Editor" button.
4.  **Choose Version**: Select the recommended (LTS) version or a specific version required for your project. Click "Next".
5.  **Add Modules**: Select the modules you need. For robotics development, consider:
    -   Documentation
    -   Android Build Support (if targeting Android devices)
    -   iOS Build Support (if targeting iOS devices)
    -   Linux Build Support (if building for Linux)
    -   Windows Build Support (if building for Windows)
    -   macOS Build Support (if building for macOS)
6.  **Install**: Click "Install" and wait for the Unity Editor to download and install.

## 3. License Activation

You will need a Unity license to use the Unity Editor.
1.  In Unity Hub, go to "Preferences" (gear icon).
2.  Select "License Management".
3.  Click "Activate New License" and follow the prompts to activate either a Personal (free) or Professional license.

---

# ROS-Unity Integration Packages Installation

To enable communication between Unity and ROS 2, you need to install the ROS-Unity Integration packages from the Unity Robotics Hub.

**Reference**: [Unity Robotics Hub GitHub Repository](https://github.com/Unity-Technologies/Unity-Robotics-Hub)

## 1. Create a New Unity Project

If you haven't already, create a new 3D Unity project. This will typically be done in the `unity_viz/` directory you created earlier.

## 2. Install Robotics ROS Visualizers Package

This package provides tools for visualizing ROS data in Unity.

1.  **Open Unity Editor**: Open your Unity project.
2.  **Open Package Manager**: Go to `Window > Package Manager`.
3.  **Add package from git URL**:
    -   Click the `+` icon in the upper-left corner of the Package Manager window.
    -   Select "Add package from git URL...".
    -   Enter the URL for the `Robotics ROS Visualizers` package from the Unity Robotics Hub (e.g., `https://github.com/Unity-Technologies/Unity-Robotics-Hub.git?path=/RosDraw#main` or the specific release tag).
    -   Click "Add".

## 3. Install Robotics ROS TCP Connector Package

This package facilitates TCP communication for ROS messages.

1.  **Open Unity Editor**: Open your Unity project.
2.  **Open Package Manager**: Go to `Window > Package Manager`.
3.  **Add package from git URL**:
    -   Click the `+` icon in the upper-left corner of the Package Manager window.
    -   Select "Add package from git URL...".
    -   Enter the URL for the `Robotics ROS TCP Connector` package from the Unity Robotics Hub (e.g., `https://github.com/Unity-Technologies/Unity-Robotics-Hub.git?path=/RosTCPConnector#main` or the specific release tag).
    -   Click "Add".

## 4. Install Robotics ROS TCP Endpoint Package

This package is the counterpart for the TCP Connector, running on the ROS 2 side.

1.  **Open your ROS 2 workspace (e.g., `~/digital_twin_ws`)**.
2.  **Clone the Unity Robotics Hub**:
    ```bash
    cd ~/digital_twin_ws/src
    git clone https://github.com/Unity-Technologies/Unity-Robotics-Hub.git
    ```
3.  **Build the `ros_tcp_endpoint` package**:
    ```bash
    cd ~/digital_twin_ws
    rosdep install --from-paths src --ignore-src -r -y
    colcon build --packages-select ros_tcp_endpoint
    ```
4.  **Source your workspace**:
    ```bash
    source install/setup.bash
    ```
    You can then run the endpoint: `ros2 run ros_tcp_endpoint ros_tcp_endpoint`.

**Note**: Always refer to the official Unity Robotics Hub documentation for the latest installation instructions and compatible Unity/ROS 2 versions.