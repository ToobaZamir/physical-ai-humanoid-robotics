# Quickstart: ROS 2 Humanoid Control Fundamentals

**Feature Branch**: `001-ros2-humanoid-control`  
**Date**: 2025-12-10  
**Spec**: specs/001-ros2-humanoid-control/spec.md

## Overview

This quickstart guide provides the minimum steps to set up your environment and run a basic ROS 2 example related to humanoid control fundamentals. It assumes you are running Ubuntu 22.04.

## 1. Environment Setup

### 1.1 Install ROS 2 Humble/Iron

Follow the official ROS 2 documentation for your chosen distribution (Humble or Iron) on Ubuntu 22.04.

**Reference**:
- [ROS 2 Humble Hawksbill Documentation](https://docs.ros.org/en/humble/index.html)
- [ROS 2 Iron Irwini Documentation](https://docs.ros.org/en/iron/index.html)

Make sure to source your ROS 2 setup file after installation:
```bash
source /opt/ros/humble/setup.bash  # or iron
```

### 1.2 Install Python 3.10+

Python 3.10 is typically default on Ubuntu 22.04. Ensure `pip` is installed:
```bash
sudo apt update
sudo apt install python3-pip
```

### 1.3 Install Gazebo

Gazebo usually comes with ROS 2 installations. You can test it by running:
```bash
gazebo
```
If not installed, follow official Gazebo documentation or install via ROS 2:
```bash
sudo apt install ros-<ros2-distro>-gazebo-ros-pkgs
```

## 2. Run a Basic ROS 2 Publisher/Subscriber Example

This example demonstrates inter-node communication using a simple "chatter" topic.

### 2.1 Create a ROS 2 Workspace

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
ros2 pkg create --build-type ament_python my_python_pkg
```

### 2.2 Create Publisher Node (`talker.py`)

Create `~/ros2_ws/src/my_python_pkg/my_python_pkg/talker.py`:
```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Talker(Node):
    def __init__(self):
        super().__init__('talker')
        self.publisher_ = self.create_publisher(String, 'chatter', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = f'Hello ROS 2: {self.i}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.i += 1

def main(args=None):
    rclpy.init(args=args)
    node = Talker()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### 2.3 Create Subscriber Node (`listener.py`)

Create `~/ros2_ws/src/my_python_pkg/my_python_pkg/listener.py`:
```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Listener(Node):
    def __init__(self):
        super().__init__('listener')
        self.subscription = self.create_subscription(
            String,
            'chatter',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        self.get_logger().info(f'I heard: "{msg.data}"')

def main(args=None):
    rclpy.init(args=args)
    node = Listener()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### 2.4 Update `setup.py`

Modify `~/ros2_ws/src/my_python_pkg/setup.py` to include entry points:

```python
from setuptools import find_packages, setup

package_name = 'my_python_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/talk_listen_launch.py']), # Example launch file
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='your_name',
    maintainer_email='your_email@example.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'talker = my_python_pkg.talker:main',
            'listener = my_python_pkg.listener:main',
        ],
    },
)
```

### 2.5 Build and Run

```bash
cd ~/ros2_ws
colcon build
source install/setup.bash

# In one terminal
ros2 run my_python_pkg talker

# In another terminal
ros2 run my_python_pkg listener
```

You should see the "listener" node printing messages from the "talker" node.
