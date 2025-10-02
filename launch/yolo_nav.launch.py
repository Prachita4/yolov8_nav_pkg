from launch import LaunchDescription
from launch.actions import ExecuteProcess
import os

def generate_launch_description():
    home_dir = os.path.expanduser('~')
    pkg_path = os.path.join(home_dir, 'ros2_ws', 'src', 'yolov8_nav_pkg', 'yolov8_nav_pkg')

    return LaunchDescription([
        ExecuteProcess(
            cmd=['python3', os.path.join(pkg_path, 'detection_node.py')],
            name='detection_node',
            output='screen'
        ),
        ExecuteProcess(
            cmd=['python3', os.path.join(pkg_path, 'navigator_node.py')],
            name='navigator_node',
            output='screen'
        )
    ])
