from lerobot.teleoperators.so101_leader import SO101LeaderConfig, SO101Leader
from lerobot.robots.so101_follower import SO101FollowerConfig, SO101Follower


LEADER_ID = "the_brain"
LEADER_PORT = "/dev/tty.usbmodem5A7A0553721"

FOLLOWER_ID = "lemming"
FOLLOWER_PORT = "/dev/tty.usbmodem5A7A0558981"


robot_config = SO101FollowerConfig(
    port=FOLLOWER_PORT,
    id=FOLLOWER_ID,
)

teleop_config = SO101LeaderConfig(
    port=LEADER_PORT,
    id=LEADER_ID,
)

robot = SO101Follower(robot_config)
teleop_device = SO101Leader(teleop_config)
robot.connect()
teleop_device.connect()

while True:
    action = teleop_device.get_action()
    robot.send_action(action)
