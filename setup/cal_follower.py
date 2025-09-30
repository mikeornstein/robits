# %%

FOLLOWER_ID = "lemming"
FOLLOWER_PORT = "/dev/tty.usbmodem5A7A0558981"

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
