import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, CameraInfo
from cv_bridge import CvBridge # Assuming cv_bridge is installed
import cv2 # Assuming opencv-python is installed

class CameraProcessor(Node):
    def __init__(self):
        super().__init__('camera_processor')
        self.bridge = CvBridge()
        self.image_subscription = self.create_subscription(
            Image,
            '/depth_camera/image_raw', # Topic name from URDF plugin
            self.image_callback,
            10)
        self.camera_info_subscription = self.create_subscription(
            CameraInfo,
            '/depth_camera/camera_info', # Topic name from URDF plugin
            self.camera_info_callback,
            10)
        self.image_subscription  # prevent unused variable warning
        self.camera_info_subscription # prevent unused variable warning
        self.camera_info = None
        self.get_logger().info('Camera Processor Node has been started.')

    def camera_info_callback(self, msg):
        self.camera_info = msg
        # self.get_logger().info('Received CameraInfo message.')

    def image_callback(self, msg):
        try:
            # Convert ROS Image message to OpenCV image
            cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            
            # Display the image (optional, requires GUI environment)
            # cv2.imshow("Camera Feed", cv_image)
            # cv2.waitKey(1)

            # Basic processing: Get image dimensions
            height, width, channels = cv_image.shape
            self.get_logger().info(f'Received image: {width}x{height} pixels.')

            # If camera info is available, could do more advanced processing like undistortion
            if self.camera_info:
                # Example: access intrinsic matrix K
                # K = self.camera_info.k
                pass
            
        except Exception as e:
            self.get_logger().error(f'Error converting image: {e}')

def main(args=None):
    rclpy.init(args=args)
    node = CameraProcessor()
    rclpy.spin(node)
    
    # Close OpenCV windows if any were opened
    # cv2.destroyAllWindows()
    
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
