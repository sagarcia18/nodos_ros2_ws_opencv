import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy
import cv2
import numpy as np


class ColorFilterNode(Node):
    def __init__(self):
        super().__init__('color_filter_node')

        qos = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            history=HistoryPolicy.KEEP_LAST,
            depth=1
        )

        self.bridge = CvBridge()

        # Rango HSV para color rojo (por defecto)
        self.declare_parameter('bgr_color', False)  # Si True, se usa rango BGR en lugar de HSV
        
        self.declare_parameter('h_min', 0)
        self.declare_parameter('h_max', 30)
        self.declare_parameter('s_min', 120)
        self.declare_parameter('s_max', 255)
        self.declare_parameter('v_min', 70)
        self.declare_parameter('v_max', 255)

        self.declare_parameter('b_min', 0)
        self.declare_parameter('b_max', 20)
        self.declare_parameter('g_min', 0)
        self.declare_parameter('g_max', 20)
        self.declare_parameter('r_min', 0)
        self.declare_parameter('r_max', 255)

        self.sub = self.create_subscription(Image, '/image_raw', self.callback, qos)
        self.pub = self.create_publisher(Image, '/color_filter/image', 10)

        self.get_logger().info('Color filter node iniciado. Detectando: ROJO')

    def callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        h_min = self.get_parameter('h_min').value
        h_max = self.get_parameter('h_max').value
        s_min = self.get_parameter('s_min').value
        s_max = self.get_parameter('s_max').value
        v_min = self.get_parameter('v_min').value
        v_max = self.get_parameter('v_max').value

        b_min = self.get_parameter('b_min').value
        b_max = self.get_parameter('b_max').value
        g_min = self.get_parameter('g_min').value
        g_max = self.get_parameter('g_max').value
        r_min = self.get_parameter('r_min').value
        r_max = self.get_parameter('r_max').value

        bgr_color = self.get_parameter('bgr_color').value
        
        if bgr_color:
            lower = np.array([b_min, g_min, r_min])
            upper = np.array([b_max, g_max, r_max])
            mask = cv2.inRange(frame, lower, upper)

        else:
            lower = np.array([h_min, s_min, v_min])
            upper = np.array([h_max, s_max, v_max])
            mask = cv2.inRange(hsv, lower, upper)

            if h_min == 0 and h_max <= 10:
              mask2 = cv2.inRange(hsv,
                                  np.array([150, s_min, v_min]),
                                  np.array([180, s_max, v_max]))
              mask = cv2.bitwise_or(mask, mask2)


        result = cv2.bitwise_and(frame, frame, mask=mask)

        # Reto 1: calcular centroide del objeto detectado
        M = cv2.moments(mask)
        if M['m00'] > 0:
            cx = int(M['m10'] / M['m00'])
            cy = int(M['m01'] / M['m00'])
            cv2.circle(result, (cx, cy), 8, (0, 255, 0), -1)
            cv2.putText(result, f'({cx},{cy})', (cx + 10, cy),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)

        self.pub.publish(self.bridge.cv2_to_imgmsg(result, 'bgr8'))


def main(args=None):
    rclpy.init(args=args)
    node = ColorFilterNode()


    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
