from setuptools import find_packages, setup

package_name = 'python_agents'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/' + package_name, ['package.xml']),
        # ('share/' + package_name + '/launch', ['launch/example_launch.py']), # No launch file for now
    ],
    install_requires=['setuptools', 'rclpy', 'geometry_msgs', 'sensor_msgs'],
    zip_safe=True,
    maintainer='your_name',
    maintainer_email='your_email@example.com',
    description='Python agents for humanoid control fundamentals.',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'simple_agent = python_agents.simple_agent:main',
        ],
    },
)
