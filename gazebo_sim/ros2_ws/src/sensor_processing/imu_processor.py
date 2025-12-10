import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
from tf_transformations import euler_from_quaternion # Assuming tf_transformations is installed

class ImuProcessor(Node):
    def __init__(self):
        super().__init__('imu_processor')
        self.subscription = self.create_subscription(
            Imu,
            '/imu/imu', # Topic name from URDF plugin
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning
        self.get_logger().info('IMU Processor Node has been started.')

    def listener_callback(self, msg):
        # Basic processing: convert quaternion to Euler angles for easier interpretation
        orientation_q = msg.orientation
        orientation_list = [orientation_q.x, orientation_q.y, orientation_q.z, orientation_q.w]
        (roll, pitch, yaw) = euler_from_quaternion(orientation_list)
        
        self.get_logger().info(f'Received IMU data:')
        self.get_logger().info(f'  Orientation (Roll, Pitch, Yaw): ({math.degrees(roll):.2f}, {math.degrees(pitch):.2f}, {math.degrees(yaw):.2f}) degrees')
        self.get_logger().info(f'  Angular Velocity: X={msg.angular_velocity.x:.2f}, Y={msg.angular_velocity.y:.2f}, Z={msg.angular_velocity.z:.2f} rad/s')
        self.get_logger().info(f'  Linear Acceleration: X={msg.linear_acceleration.x:.2f}, Y={msg.linear_acceleration.y:.2f}, Z={msg.linear_acceleration.z:.2f} m/s^2')

def main(args=None):
    rclpy.init(args=args)
    node = ImuProcessor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
