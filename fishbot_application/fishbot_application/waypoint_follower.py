from geometry_msgs.msg import PoseStamped # 导入ROS2几何消息类型PoseStamped，用于表示机器人位姿
from nav2_simple_commander.robot_navigator import BasicNavigator # 导入nav2简单命令器中的基础导航器类
import rclpy

def main():
    rclpy.init()
    nav = BasicNavigator() # 节点
    nav.waitUntilNav2Active() # 等待导航可用
    goal_poses = []
    goal_pose0 = PoseStamped()
    goal_pose0.header.frame_id = 'map'
    goal_pose0.header.stamp = nav.get_clock().now().to_msg()
    goal_pose0.pose.position.x = 2.0
    goal_pose0.pose.position.y = 1.0
    goal_pose0.pose.orientation.w = 1.0 # position 定地点，orientation 定朝向
    goal_poses.append(goal_pose0)

    goal_pose1 = PoseStamped()
    goal_pose1.header.frame_id = 'map'
    goal_pose1.header.stamp = nav.get_clock().now().to_msg()
    goal_pose1.pose.position.x = 0.0
    goal_pose1.pose.position.y = 1.0
    goal_pose1.pose.orientation.w = 1.0 # position 定地点，orientation 定朝向
    goal_poses.append(goal_pose1)

    goal_pose2 = PoseStamped()
    goal_pose2.header.frame_id = 'map'
    goal_pose2.header.stamp = nav.get_clock().now().to_msg()
    goal_pose2.pose.position.x = 0.0
    goal_pose2.pose.position.y = 0.0
    goal_pose2.pose.orientation.w = 1.0 # position 定地点，orientation 定朝向
    goal_poses.append(goal_pose2)

    nav.followWaypoints(goal_poses)
    while not nav.isTaskComplete():
        feedback = nav.getFeedback()
        nav.get_logger().info(f'路点编号：{feedback.current_waypoint}')
        #nav.cancelTask()
    result = nav.getResult()
    nav.get_logger().info(f'导航结果：{result}')

    # rclpy.spin(nav)
    # rclpy.shutdown()