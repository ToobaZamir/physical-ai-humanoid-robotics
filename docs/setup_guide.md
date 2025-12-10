# ROS 2 Humble/Iron Installation Guide for Ubuntu 22.04

This guide provides instructions for installing ROS 2 Humble or Iron on Ubuntu 22.04.

## 1. Set Locale

Ensure your locale is set to one that supports UTF-8.
```bash
locale  # check for UTF-8

sudo apt update && sudo apt install locales
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8

locale  # verify settings
```

## 2. Add ROS 2 Repository

### 2.1 Add GPG key
```bash
sudo apt update && sudo apt install curl -y
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg
```

### 2.2 Add repository to your sources list
```bash
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(. /etc/os-release && echo UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null
```

## 3. Install ROS 2 Packages

### 3.1 Update your apt repository caches
```bash
sudo apt update
```

### 3.2 Install development tools
```bash
sudo apt install -y build-essential cmake git python3-colcon-common-extensions python3-pip python-argcomplete
```

### 3.3 Install ROS 2 Humble (Recommended for long-term support)
```bash
sudo apt install -y ros-humble-desktop
```
OR

### 3.4 Install ROS 2 Iron (Latest release, shorter support window)
```bash
sudo apt install -y ros-iron-desktop
```

## 4. Environment Setup

Source the ROS 2 setup file in every new terminal you open:
```bash
source /opt/ros/humble/setup.bash # or /opt/ros/iron/setup.bash for Iron
```
For convenience, you can add this to your `~/.bashrc`:
```bash
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc # or iron
```

## 5. Verify Installation

Run the `talker` and `listener` examples:
```bash
# In one terminal
source /opt/ros/humble/setup.bash # or iron
ros2 run demo_nodes_py talker

# In another terminal
source /opt/ros/humble/setup.bash # or iron
ros2 run demo_nodes_py listener
```
You should see messages being exchanged between the talker and listener.

---

# Python 3.10+ and pip Installation/Verification

Ubuntu 22.04 typically comes with Python 3.10 pre-installed. You can verify your Python version:

```bash
python3 --version
```

### Install pip

`pip` is the package installer for Python. You can install it using `apt`:

```bash
sudo apt update
sudo apt install python3-pip
```

### Verify pip Installation

```bash
pip3 --version
```
This should show the installed `pip` version.

---

# Gazebo Installation/Verification

Gazebo usually comes pre-installed with ROS 2 desktop installations.

### Verify Gazebo Installation

You can test Gazebo by running:
```bash
gazebo
```

This should launch the Gazebo GUI. If it doesn't, or if Gazebo is not installed, you can install it via ROS 2:
```bash
sudo apt install ros-<ros2-distro>-gazebo-ros-pkgs
```
Replace `<ros2-distro>` with `humble` or `iron` depending on your ROS 2 installation.
