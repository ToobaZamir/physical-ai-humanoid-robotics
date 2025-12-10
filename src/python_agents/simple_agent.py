import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import JointState
import math

class SimpleAgent(Node):
    def __init__(self):
        super().__init__('simple_agent')
        self.twist_publisher = self.create_publisher(Twist, 'robot_command_twist', 10)
        self.joint_state_publisher = self.create_publisher(JointState, 'robot_command_joint_state', 10)
        
        timer_period = 1.0  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0
        self.get_logger().info('Simple Agent Node has been started.')

    def timer_callback(self):
        # Example 1: Send Twist command (e.g., for differential drive base)
        twist_msg = Twist()
        twist_msg.linear.x = 0.1 * math.sin(self.i / 5.0)  # Oscillate linear velocity
        twist_msg.angular.z = 0.2 * math.cos(self.i / 5.0) # Oscillate angular velocity
        self.twist_publisher.publish(twist_msg)
        self.get_logger().info(f'Publishing Twist: Linear.x={twist_msg.linear.x}, Angular.z={twist_msg.angular.z}')

        # Example 2: Send JointState command (e.g., for a single joint)
        joint_state_msg = JointState()
        joint_state_msg.header.stamp = self.get_clock().now().to_msg()
        joint_state_msg.name = ['joint1']
        joint_state_msg.position = [0.5 * math.sin(self.i / 3.0)] # Oscillate joint position
        self.joint_state_publisher.publish(joint_state_msg)
        self.get_logger().info(f'Publishing JointState: Position={joint_state_msg.position[0]}')

        self.i += 1

def main(args=None):
    rclpy.init(args=args)
    node = SimpleAgent()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
