import time
from phoenix6 import hardware, controls, unmanaged

motor = hardware.TalonFX(0, "can0")
request = controls.DutyCycleOut(0.2) # 20% output

while True:
    unmanaged.feed_enable(100) # Required outside FRC to keep motor enabled
    motor.set_control(request)
    time.sleep(0.02)

