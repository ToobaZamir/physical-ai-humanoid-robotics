import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math

class RobotCommander(Node):
    def __init__(self):
        super().__init__('robot_commander')
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10) # Publish to /cmd_vel topic
        timer_period = 1.0  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0
        self.get_logger().info('Robot Commander Node has been started.')

    def timer_callback(self):
        twist_msg = Twist()
        twist_msg.linear.x = 0.5 * math.sin(self.i / 5.0)  # Oscillate linear velocity
        twist_msg.angular.z = 0.5 * math.cos(self.i / 5.0) # Oscillate angular velocity
        self.publisher_.publish(twist_msg)
        self.get_logger().info(f'Publishing Twist command: Linear.x={twist_msg.linear.x}, Angular.z={twist_msg.angular.z}')
        self.i += 1

def main(args=None):
    rclpy.init(args=args)
    node = RobotCommander()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
