import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class EchoRobot(Node):
    def __init__(self):
        super().__init__('echo_robot_node')
        
        self.sub = self.create_subscription(String, '/cmd_text', self.listener_callback, 10)
        
        self.pub = self.create_publisher(String, '/robot_response', 10)
        self.get_logger().info("Système Écho prêt à l'écoute...")

    def listener_callback(self, msg):
        cmd = msg.data.lower()
        
        
        vitesse = 0.0
        direction = 0.0  # 0.0: مستقيم | 1.0: يسار | -1.0: يمين
        action = "IDLE"

       
        if "avance" in cmd:
            action = "MOVING_FORWARD"
            vitesse = 0.5
        elif "recule" in cmd:
            action = "MOVING_BACKWARD"
            vitesse = -0.5
        elif "stop" in cmd:
            action = "STOPPED"
            vitesse = 0.0

        
        if "gauche" in cmd:
            direction = 1.0
        elif "droite" in cmd:
            direction = -1.0

       
        if "vite" in cmd:
            vitesse *= 2.0
        elif "lentement" in cmd:
            vitesse *= 0.5

        
        response = String()
        response.data = f"Action: {action} | Vitesse: {vitesse} m/s | Direction: {direction}"
        
        self.pub.publish(response)
        self.get_logger().info(f"Analyse: '{cmd}' -> {response.data}")

def main():
    rclpy.init()
    node = EchoRobot()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
