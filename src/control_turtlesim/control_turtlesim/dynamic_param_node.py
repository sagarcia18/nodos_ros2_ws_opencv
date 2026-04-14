import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class NodoPublicador(Node):

    def __init__(self):
        super().__init__('dynamic_param_node')
        self.publicador = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)
        self.timer = self.create_timer(1.5, self.publicar_mensaje)

    def publicar_mensaje(self):
        msg = Twist()
        msg.linear.x = 1.0
        msg.angular.z = 0.5
        self.publicador.publish(msg)
        self.get_logger().info(f'Publicando: {msg}')

def main(args=None):
    rclpy.init(args=args)
    nodo = NodoPublicador()
    rclpy.spin(nodo)
    nodo.destroy_node()
    rclpy.shutdown()
