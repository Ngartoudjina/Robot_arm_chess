# chess_robot_ws/src/bras/bras/move_to_pose.py
import rclpy
from rclpy.node import Node
from moveit.planning import MoveItPy
from geometry_msgs.msg import Pose

class ChessMover(Node):
    def __init__(self):
        super().__init__('chess_mover')
        self.moveit = MoveItPy(node_name="chess_mover")
        self.arm = self.moveit.get_planning_component("arm")

    def move_to_square(self, x, y, z):
        # Definir la pose cible
        target_pose = Pose()
        target_pose.position.x = x
        target_pose.position.y = y
        target_pose.position.z = z
        target_pose.orientation.w = 1.0

        # Planifier et executer
        self.arm.set_start_state_to_current_state()
        self.arm.set_goal_state(pose_stamped_msg=target_pose, pose_link="tool0")
        plan = self.arm.plan()
        if plan:
            self.moveit.execute(plan.trajectory)
