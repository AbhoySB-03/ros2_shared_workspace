from launch import LaunchDescription
from launch.actions import TimerAction
from launch_ros.actions import Node
from launch.substitutions import Command, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare
from launch.actions import SetEnvironmentVariable
from ament_index_python.packages import get_package_share_directory


import os

def generate_launch_description():
    # Path to URDF file - modify this variable as needed
    # urdf_file = os.path.join(
    #     '/home', 'abhoysb', 'phobos-models', 'quadcopter', 'urdf', 'quadcopter.urdf'  # Update path to your URDF
    # )

    
    # urdf_file_camera = os.path.join(
    #     '/home', 'abhoysb', 'phobos-models', 'quadcopter', 'urdf', 'quadcopter_with_camera.urdf'  # Update path to your URDF
    # )
    # sdf_file = os.path.join(
    #     '/home', 'abhoysb', 'phobos-models', 'quadcopter', 'sdf', 'quadcopter.sdf'  # Update path to your URDF
    # )

    # sdf_file2="/home/abhoysb/Downloads/CERBERUS_M100_SENSOR_CONFIG_1/model.sdf"
    # # Read SDF content
    # # robot_description_content = Command([
    # #     'cat ', urdf_file
    # # ])

    

    
    robot_description_content = Command([
    'xacro ',
    PathJoinSubstitution([
        FindPackageShare('drone_gazebo_simulation'),
        'urdf',
        'quadcopter.urdf'
    ])
])
    # Publish robot description
    publish_description = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{
            'robot_description': robot_description_content
        }]
    )

    # spawn_drone2 = TimerAction(
    #     period=1.0,
    #     actions=[
    #         Node(
    #             package='ros_gz_sim',
    #             executable='create',
    #             arguments=[
    #                 '-file', sdf_file2,   # <-- directly pass the SDF file
    #                 '-name', 'quadcopter',
    #                 '-x', '0',
    #                 '-y', '0',
    #                 '-z', '1'
    #             ]
    #         )
    #     ]
    # )
    
    # Spawn robot in Gazebo after 1 second delay
    spawn_drone = TimerAction(
        period=1.0,
        actions=[
            Node(
                package='ros_gz_sim',
                executable='create',
                arguments=[
                    '-topic', 'robot_description',
                    '-name', 'quadcopter',
                    '-x', '0',
                    '-y', '0',
                    '-z', '1'
                ]
            )
        ]
    )
    # return LaunchDescription([
    #     spawn_drone2
    # ])
    return LaunchDescription([
        publish_description,
        spawn_drone
    ])