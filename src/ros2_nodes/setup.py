from setuptools import find_packages, setup
from glob import glob

package_name = 'ros2_nodes'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/example_launch.py']),
        ('share/' + package_name + '/srv', glob('srv/*.srv')),
    ],
    install_requires=['setuptools', 'rosidl_default_generators'],
    zip_safe=True,
    maintainer='your_name',
    maintainer_email='your_email@example.com',
    description='Python ROS 2 nodes for humanoid control fundamentals.',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'talker_node = ros2_nodes.talker_node:main',
            'listener_node = ros2_nodes.listener_node:main',
            'chatter_publisher = ros2_nodes.chatter_publisher:main',
            'chatter_subscriber = ros2_nodes.chatter_subscriber:main',
            'add_two_ints_server = ros2_nodes.add_two_ints_server:main',
            'add_two_ints_client = ros2_nodes.add_two_ints_client:main',
            'dummy_controller = ros2_nodes.dummy_controller:main',
        ],
    },
)
