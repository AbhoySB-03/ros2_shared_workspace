from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import ExecuteProcess
from launch_ros.substitutions import FindPackageShare
from launch.actions import SetEnvironmentVariable
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    # Gazebo Sim process
    gazebo_sim = ExecuteProcess(
        cmd=['ign', 'gazebo', '-r', '-v', '4', 'empty.sdf'],
        output='screen'
    )

    pkg_name = 'drone_gazebo_simulation'
    pkg_share = get_package_share_directory(pkg_name)

    pkg_share_parent = os.path.dirname(pkg_share)

    gazebo_resource_path = (
        os.environ.get('IGN_GAZEBO_RESOURCE_PATH', '') +
        ':' + pkg_share_parent
    )
    os.environ['IGN_GAZEBO_RESOURCE_PATH'] = gazebo_resource_path
    
    # ROS GZ Bridge for /clock topic
    ros_gz_bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=['/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
                    '/quadcopter/prop/motor_speed@actuator_msgs/msg/Actuators@ignition.msgs.Actuators',
                    '/quadcopter/imu@sensor_msgs/msg/Imu[ignition.msgs.IMU',
                    '/quadcopter/odom@nav_msgs/msg/Odometry@ignition.msgs.Odometry'
                   ],
        output='screen'
    )
    
    return LaunchDescription([
        gazebo_sim,
        ros_gz_bridge
    ])