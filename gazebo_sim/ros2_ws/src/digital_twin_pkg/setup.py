from setuptools import find_packages, setup

package_name = 'digital_twin_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/example_launch.py']), # Placeholder
        ('share/' + package_name + '/urdf', ['urdf/simple_humanoid.urdf']), # Placeholder
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='your_name',
    maintainer_email='your_email@example.com',
    description='ROS 2 package for Digital Twin Gazebo simulations.',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'robot_commander = digital_twin_pkg.robot_control.robot_commander:main',
            'lidar_processor = digital_twin_pkg.sensor_processing.lidar_processor:main',
            'camera_processor = digital_twin_pkg.sensor_processing.camera_processor:main',
            'imu_processor = digital_twin_pkg.sensor_processing.imu_processor:main',
        ],
    },
)
