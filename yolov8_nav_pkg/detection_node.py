import numpy as np
from sensor_msgs.msg import CameraInfo, Image
from cv_bridge import CvBridge

class YoloV8Detector(Node):
    def __init__(self):
        ...
        self.bridge = CvBridge()
        self.depth_image = None
        self.camera_info = None

        self.create_subscription(Image, "/camera/depth/image_raw", self.depth_callback, 10)
        self.create_subscription(CameraInfo, "/camera/camera_info", self.camera_info_callback, 10)

    def depth_callback(self, msg):
        self.depth_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding="passthrough")

    def camera_info_callback(self, msg):
        self.camera_info = msg

    def image_callback(self, msg):
        if self.depth_image is None or self.camera_info is None:
            self.get_logger().warn("⏳ Waiting for depth and camera info...")
            return

        frame = self.bridge.imgmsg_to_cv2(msg, "rgb8")
        results = self.model.predict(source=frame, verbose=False)

        fx = self.camera_info.k[0]
        fy = self.camera_info.k[4]
        cx = self.camera_info.k[2]
        cy = self.camera_info.k[5]

        for result in results:
            for box in result.boxes:
                cls_id = int(box.cls[0])
                label = self.model.names[cls_id]

                # Get center in pixel coordinates
                x_center = int(box.xywh[0][0])
                y_center = int(box.xywh[0][1])

                # Get depth at that pixel
                try:
                    depth = float(self.depth_image[y_center, x_center])
                    if depth == 0 or np.isnan(depth):
                        continue  # skip invalid points
                except IndexError:
                    continue

                # Convert pixel + depth → 3D camera frame (X, Y, Z)
                x = (x_center - cx) * depth / fx
                y = (y_center - cy) * depth / fy
                z = depth

                point_msg = PointStamped()
                point_msg.header.stamp = self.get_clock().now().to_msg()
                point_msg.header.frame_id = label  # use label as key

                point_msg.point.x = x
                point_msg.point.y = y
                point_msg.point.z = z

                self.goal_publisher.publish(point_msg)
