from gpiozero import MotionSensor
import time

pir = MotionSensor(22)

while True:
    time.sleep(0.01)
    print(pir.motion_detected)
