import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
import math

class LidarProcessor(Node):
    def __init__(self):
        super().__init__('lidar_processor')
        self.subscription = self.create_subscription(
            LaserScan,
            '/lidar/scan', # Topic name from URDF plugin
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning
        self.get_logger().info('Lidar Processor Node has been started.')

    def listener_callback(self, msg):
        # Basic processing: find the minimum distance in front of the robot
        min_range = float('inf')
        for i, r in enumerate(msg.ranges):
            if not math.isinf(r) and not math.isnan(r):
                # Only consider ranges directly in front (e.g., within 30 degrees)
                angle = msg.angle_min + i * msg.angle_increment
                if -math.pi/6 < angle < math.pi/6: # ~30 degrees in front
                    if r < min_range:
                        min_range = r
        
        if min_range != float('inf'):
            self.get_logger().info(f'Min range directly ahead: {min_range:.2f} meters')
        else:
            self.get_logger().info('No obstacles detected directly ahead.')

def main(args=None):
    rclpy.init(args=args)
    node = LidarProcessor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
