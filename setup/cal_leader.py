# %%

LEADER_ID = "the_brain"
LEADER_PORT = "/dev/tty.usbmodem5A7A0553721"

# %%
# Calibrate: Leader

from lerobot.teleoperators.so101_leader import SO101LeaderConfig, SO101Leader

config = SO101LeaderConfig(
    port=LEADER_PORT,
    id=LEADER_ID,
)

leader = SO101Leader(config)
leader.connect(calibrate=False)
leader.calibrate()
leader.disconnect()
