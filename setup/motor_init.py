# %%
# first plug in each usb modula and run `lerobot-find-port` in terminal
# record the port after following command prompts

FOLLOWER_ID = "lemming"
FOLLOWER_PORT = "/dev/tty.usbmodem5A7A0558981"

LEADER_ID = "the_brain"
LEADER_PORT = "/dev/tty.usbmodem5A7A0553721"


# %%
# Follower
# Connect the usb cable from your computer and the power supply to the follower arm’s controller board.
# Then, run the following with the port you got from the previous step. You’ll also need to give your leader arm a name with the id parameter.
from lerobot.robots.so101_follower import SO101Follower, SO101FollowerConfig

config = SO101FollowerConfig(
    port=FOLLOWER_PORT,
    id=FOLLOWER_ID,
)
follower = SO101Follower(config)
follower.setup_motors()

# %%
# Leader
# Do the same steps for the leader arm.
from lerobot.teleoperators.so101_leader import SO101Leader, SO101LeaderConfig

config = SO101LeaderConfig(
    port=LEADER_PORT,
    id=LEADER_ID,
)
leader = SO101Leader(config)
leader.setup_motors()

# %%
# Calibrate: Follower

from lerobot.robots.so101_follower import SO101FollowerConfig, SO101Follower

config = SO101FollowerConfig(
    port=FOLLOWER_PORT,
    id=FOLLOWER_ID,
)

follower = SO101Follower(config)
follower.connect(calibrate=False)
follower.calibrate()
follower.disconnect()

# %%
