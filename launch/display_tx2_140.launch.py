from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import Command, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    xacro_file = PathJoinSubstitution([
        FindPackageShare("staubli_tx2_140_description"),
        "urdf",
        "tx2_140.xacro"
    ])

    robot_description_content = ParameterValue(
        Command(["xacro ", xacro_file]),
        value_type=str
    )

    robot_description = {
        "robot_description": robot_description_content
    }

    return LaunchDescription([
        Node(
            package="robot_state_publisher",
            executable="robot_state_publisher",
            parameters=[robot_description],
            remappings=[
                ("/robot_description", "/tx2_140_robot_description"),
                ("/joint_states","/tx2_140_joint_states")
            ],
            output="screen"
        ),

        Node(
            package="joint_state_publisher_gui",
            executable="joint_state_publisher_gui",
            parameters=[robot_description],
            remappings=[
                ("/robot_description", "/tx2_140_robot_description"),
                ("/joint_states","/tx2_140_joint_states")
            ],
            output="screen"
        ),

        Node(
            package="rviz2",
            executable="rviz2",
            arguments=[
                "-d",
                PathJoinSubstitution([
                    FindPackageShare("staubli_tx2_140_description"),
                    "rviz",
                    "view_tx2_140.rviz"
                ])
            ],
            output="screen"
        )
    ])
