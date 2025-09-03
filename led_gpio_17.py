import time
from gpiozero import LED

led = LED(17)

while True:
    led.on()
    time.sleep(0.3)
    led.off()
    time.sleep(0.3)
