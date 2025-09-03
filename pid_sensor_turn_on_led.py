from signal import pause
from gpiozero import MotionSensor, LED

pir = MotionSensor(22)
led = LED(27)
pir.when_motion = led.on
pir.when_no_motion = led.off

pause()