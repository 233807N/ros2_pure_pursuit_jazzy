from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
       Node(
           package='turtlebot3_pure_pursuit',
           executable='pure_pursuit',
           name='pure_pursuit',
           namespace='',
           output='screen',
           parameters=[{'use_sim_time': True},
                       {'position_kp': 0.5},       # Slow response
                       {'angle_kp': 4.0},          # Slow turning
                       {'look_ahead_dist': 0.3}]   # Cuts corners
       )
    ])
