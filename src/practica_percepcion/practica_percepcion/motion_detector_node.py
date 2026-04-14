import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy
import cv2


class MotionDetectorNode(Node):
    def __init__(self):
        super().__init__('motion_detector_node')

        qos = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            history=HistoryPolicy.KEEP_LAST,
            depth=1
        )

        self.bridge = CvBridge()
        self.prev_frame = None

        # threshold: diferencia mínima de píxel para detectar cambio
        # min_area: área mínima de contorno para considerar movimiento real
        self.declare_parameter('threshold', 25)
        self.declare_parameter('min_area', 500)

        self.sub = self.create_subscription(Image, '/image_raw', self.callback, qos)
        self.pub = self.create_publisher(Image, '/motion_detector/image', 10)

        self.get_logger().info('Motion detector node iniciado')

    def callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        # Blur fuerte para ignorar ruido de cámara
        gray = cv2.GaussianBlur(gray, (21, 21), 0)

        result = frame.copy()
        motion_detected = False

        if self.prev_frame is not None:
            thresh_val = self.get_parameter('threshold').value
            min_area = self.get_parameter('min_area').value

            # Diferencia entre frame actual y anterior
            diff = cv2.absdiff(self.prev_frame, gray)
            _, binary = cv2.threshold(diff, thresh_val, 255, cv2.THRESH_BINARY)
            dilated = cv2.dilate(binary, None, iterations=2)

            contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

            for cnt in contours:
                if cv2.contourArea(cnt) > min_area:
                    motion_detected = True
                    x, y, w, h = cv2.boundingRect(cnt)
                    cv2.rectangle(result, (x, y), (x + w, y + h), (0, 255, 0), 2)

            # Reto 3: alarma visual cuando hay movimiento
            if motion_detected:
                cv2.rectangle(result, (0, 0),
                              (result.shape[1], result.shape[0]), (0, 0, 255), 6)
                cv2.putText(result, 'MOVIMIENTO DETECTADO', (10, 45),
                            cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255), 3)

        self.prev_frame = gray
        self.pub.publish(self.bridge.cv2_to_imgmsg(result, 'bgr8'))


def main(args=None):
    rclpy.init(args=args)
    node = MotionDetectorNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
