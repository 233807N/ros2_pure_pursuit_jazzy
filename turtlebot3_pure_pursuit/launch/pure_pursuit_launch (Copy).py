from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
       Node(
           package='turtlebot3_pure_pursuit',
           executable='pure_pursuit',
           name='pure_pursuit',
           namespace='',  # Force global namespace
           output='screen',
           parameters=[{'use_sim_time': True}]
       )
    ])
