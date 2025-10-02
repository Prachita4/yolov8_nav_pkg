import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class CylinderMover(Node):
    def __init__(self):
        super().__init__('cylinder_mover')
        self.publisher = self.create_publisher(
            Twist,
            '/world/collision_test/model/dynamic_cylinder_human/cmd_vel',
            10
        )
        self.timer = self.create_timer(2.0, self.move_once)

    def move_once(self):
        msg = Twist()
        msg.linear.x = -0.3  # move backward
        self.publisher.publish(msg)
        self.get_logger().info('Sent velocity command to dynamic_cylinder_human')
        self.timer.cancel()

def main(args=None):
    rclpy.init(args=args)
    node = CylinderMover()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
