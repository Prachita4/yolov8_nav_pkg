from setuptools import setup, find_packages
import os
from glob import glob

package_name = 'yolov8_nav_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(),  # discovers yolov8_nav_pkg/
    include_package_data=True,
    data_files=[
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/yolo_nav.launch.py']),
        (os.path.join('share', package_name, 'srv'), glob('srv/*.srv')),  # <-- Add this
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ps4',
    maintainer_email='ps4@todo.todo',
    description='YOLOv8 detection + navigation integration',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'detection_node = yolov8_nav_pkg.detection_node:main',
            'navigator_node = yolov8_nav_pkg.navigator_node:main',
            'cylinder_mover = yolov8_nav_pkg.dynamic_cylinder_mover:main',
            'search_node = yolov8_nav_pkg.search_node:main',         # <-- Add this
            'search_client = yolov8_nav_pkg.search_client:main',     # <-- And this
        ],
    },
)
