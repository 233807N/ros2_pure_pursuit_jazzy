from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='turtlebot3_pure_pursuit',
            executable='record_path',
            name='record_path',
            output='screen'
        ),
    ])
