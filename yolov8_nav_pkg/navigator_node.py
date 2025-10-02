import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped, PointStamped
import tf2_ros
import tf2_geometry_msgs  # noqa
from tf_transformations import quaternion_from_euler

class GoalNavigator(Node):
    def __init__(self):
        super().__init__('goal_navigator')
        self.tf_buffer = tf2_ros.Buffer()
        self.tf_listener = tf2_ros.TransformListener(self.tf_buffer, self)
        self.publisher = self.create_publisher(PoseStamped, '/goal_pose', 10)
        self.subscription = self.create_subscription(
            PointStamped,
            '/goal_point',
            self.point_callback,
            10
        )
        self.timer = self.create_timer(1.0, lambda: None)  # 🔧 Keeps node alive

    def point_callback(self, msg):
        try:
            self.get_logger().info(f"[GoalNavigator] Received point: {msg.point}")
            self.get_logger().info("📥 Callback triggered!")


            # Get TF from camera_link → map
            transform = self.tf_buffer.lookup_transform(
                'map',
                msg.header.frame_id,
                rclpy.time.Time()
            )

            # Transform the point
            map_point = tf2_geometry_msgs.do_transform_point(msg, transform)
            self.get_logger().info(f"[GoalNavigator] Transformed to map: {map_point.point}")

            # Prepare PoseStamped
            goal = PoseStamped()
            goal.header.frame_id = 'map'
            goal.header.stamp = self.get_clock().now().to_msg()
            goal.pose.position = map_point.point

            # Face forward
            q = quaternion_from_euler(0, 0, 0)
            goal.pose.orientation.x = q[0]
            goal.pose.orientation.y = q[1]
            goal.pose.orientation.z = q[2]
            goal.pose.orientation.w = q[3]

            self.publisher.publish(goal)
            self.get_logger().info(f"✅ Sent goal: x={goal.pose.position.x:.2f}, y={goal.pose.position.y:.2f}")

        except Exception as e:
            self.get_logger().error(f"❌ Transform or goal publish error: {e}")

def main(args=None):
    rclpy.init(args=args)
    node = GoalNavigator()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    print("🟢 Navigator node started")
    main()

