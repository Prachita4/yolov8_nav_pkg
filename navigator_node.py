#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import PoseStamped

class NavigatorNode(Node):
    def __init__(self):
        super().__init__('navigator_node')

        self.goal_pub = self.create_publisher(PoseStamped, '/goal_pose', 10)
        self.create_subscription(String, '/yolo_label', self.label_callback, 10)

        # ✅ Define exact map locations for each object
        self.goal_map = {
            "box": (5.2, 2.3),
            "rack": (3.8, 1.5)
        }

    def label_callback(self, msg):
        label = msg.data
        if label not in self.goal_map:
            self.get_logger().info(f"Ignored label: {label}")
            return

        x, y = self.goal_map[label]
        goal = PoseStamped()
        goal.header.frame_id = "map"
        goal.header.stamp = self.get_clock().now().to_msg()
        goal.pose.position.x = x
        goal.pose.position.y = y
        goal.pose.orientation.w = 1.0

        self.goal_pub.publish(goal)
        self.get_logger().info(f"[✓] Sent goal for '{label}' → ({x:.2f}, {y:.2f})")

def main(args=None):
    rclpy.init(args=args)
    node = NavigatorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
