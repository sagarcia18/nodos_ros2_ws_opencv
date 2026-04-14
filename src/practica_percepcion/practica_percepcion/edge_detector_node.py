import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy
import cv2


class EdgeDetectorNode(Node):
    def __init__(self):
        super().__init__('edge_detector_node')

        qos = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            history=HistoryPolicy.KEEP_LAST,
            depth=1
        )

        self.bridge = CvBridge()

        # Umbrales del algoritmo Canny
        self.declare_parameter('threshold1', 50)
        self.declare_parameter('threshold2', 150)

        self.sub = self.create_subscription(Image, '/image_raw', self.callback, qos)
        self.pub = self.create_publisher(Image, '/edge_detector/image', 10)

        self.get_logger().info('Edge detector node iniciado')

    def callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Suavizado gaussiano para reducir ruido antes de Canny
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)

        t1 = self.get_parameter('threshold1').value
        t2 = self.get_parameter('threshold2').value
        edges = cv2.Canny(blurred, t1, t2)

        # Reto 2: detectar y dibujar contornos sobre la imagen original
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        result = frame.copy()
        cv2.drawContours(result, contours, -1, (0, 255, 0), 1)

        cv2.putText(result, f'Contornos: {len(contours)}', (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        self.pub.publish(self.bridge.cv2_to_imgmsg(result, 'bgr8'))


def main(args=None):
    rclpy.init(args=args)
    node = EdgeDetectorNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
