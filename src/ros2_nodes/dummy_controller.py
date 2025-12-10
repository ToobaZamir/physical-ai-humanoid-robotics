import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import JointState

class DummyController(Node):
    def __init__(self):
        super().__init__('dummy_controller')
        self.cmd_vel_subscription = self.create_subscription(
            Twist,
            'robot_command_twist',
            self.cmd_vel_callback,
            10)
        self.cmd_vel_subscription  # prevent unused variable warning

        self.joint_state_subscription = self.create_subscription(
            JointState,
            'robot_command_joint_state',
            self.joint_state_callback,
            10)
        self.joint_state_subscription  # prevent unused variable warning
        
        self.get_logger().info('Dummy Controller Node has been started.')

    def cmd_vel_callback(self, msg):
        self.get_logger().info(f'Received Twist command: Linear.x={msg.linear.x}, Angular.z={msg.angular.z}')
        # In a real controller, this would translate to motor commands
        pass

    def joint_state_callback(self, msg):
        self.get_logger().info(f'Received JointState command: Names={msg.name}, Positions={msg.position}')
        # In a real controller, this would translate to joint commands
        pass

def main(args=None):
    rclpy.init(args=args)
    node = DummyController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
