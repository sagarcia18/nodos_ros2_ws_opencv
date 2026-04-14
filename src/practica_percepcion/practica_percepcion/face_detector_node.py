import os
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy
import cv2


class FaceDetectorNode(Node):
    def __init__(self):
        super().__init__('face_detector_node')

        qos = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            history=HistoryPolicy.KEEP_LAST,
            depth=1
        )

        self.bridge = CvBridge()

        # Rutas posibles para los clasificadores Haar
        SYSTEM_CASCADE_DIR = '/usr/share/opencv4/haarc  ascades/'
        local_cascade = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            'haarcascades', 'haarcascade_frontalface_default.xml'
        )

        if os.path.exists(local_cascade):
            face_path = local_cascade
        else:
            face_path = SYSTEM_CASCADE_DIR + 'haarcascade_frontalface_default.xml'

        self.face_cascade = cv2.CascadeClassifier(face_path)

        # Reto 4: también detectar ojos dentro de cada rostro
        self.eye_cascade = cv2.CascadeClassifier(
            SYSTEM_CASCADE_DIR + 'haarcascade_eye.xml'
        )

        if self.face_cascade.empty():
            self.get_logger().error(f'Clasificador no encontrado: {face_path}')
        else:
            self.get_logger().info(f'Clasificador cargado: {face_path}')

        self.sub = self.create_subscription(Image, '/image_raw', self.callback, qos)
        self.pub = self.create_publisher(Image, '/face_detector/image', 10)

        self.get_logger().info('Face detector node iniciado')

    def callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        result = frame.copy()

        faces = self.face_cascade.detectMultiScale(
            gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)
        )

        for (x, y, w, h) in faces:
            cv2.rectangle(result, (x, y), (x + w, y + h), (255, 0, 0), 2)
            cv2.putText(result, 'Rostro', (x, y - 6),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)

            # Reto 4: detectar ojos dentro de la región del rostro
            roi_gray = gray[y:y + h, x:x + w]
            roi_color = result[y:y + h, x:x + w]
            eyes = self.eye_cascade.detectMultiScale(
                roi_gray, scaleFactor=1.1, minNeighbors=5
            )
            for (ex, ey, ew, eh) in eyes:
                cv2.rectangle(roi_color, (ex, ey),FONT_HERSHEY_SIMPLEX (ex + ew, ey + eh), (0, 255, 255), 1)

        cv2.putText(result, f'Rostros: {len(faces)}', (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

        self.pub.publish(self.bridge.cv2_to_imgmsg(result, 'bgr8'))


def main(args=None):
    rclpy.init(args=args)
    node = FaceDetectorNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
