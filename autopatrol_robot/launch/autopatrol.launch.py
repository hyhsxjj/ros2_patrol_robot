import launch
import launch_ros
from ament_index_python.packages import get_package_share_directory
import os
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.actions import TimerAction

def generate_launch_description():
    # 获取 默认 的urdf路径
    autopatrol_robot_path = get_package_share_directory('autopatrol_robot')
    default_partol_config_path = os.path.join(autopatrol_robot_path, 'config', 'patrol_config.yaml')
    action_patrol_node_node = launch_ros.actions.Node(
        package = 'autopatrol_robot',
        executable = 'patrol_node',
        parameters = [default_partol_config_path],
        output = 'screen'
    )

    action_speaker_node = launch_ros.actions.Node(
        package = 'autopatrol_robot',
        executable = 'speaker',
        output = 'screen'
    )

    action_gazebo_launch = launch.actions.IncludeLaunchDescription(
        launch.launch_description_sources.PythonLaunchDescriptionSource(
            os.path.join(get_package_share_directory('fishbot_description'),'launch','gazebo_sim.launch.py')
        ),
    )

    action_rviz2_launch = launch.actions.IncludeLaunchDescription(
        launch.launch_description_sources.PythonLaunchDescriptionSource(
            os.path.join(get_package_share_directory('fishbot_navigation2'),'launch','navigation2.launch.py')
        ),
    )

    return launch.LaunchDescription([
        #action_gazebo_launch,
        # 这两个得在不同终端跑，不然会冲突
        #action_rviz2_launch,
        # 最好还是都分开，不然要定时啥的，否则底下的可能会先响应
        #TimerAction(period=3.0,actions=[action_patrol_node_node]),
        action_patrol_node_node,
        action_speaker_node,
    ])