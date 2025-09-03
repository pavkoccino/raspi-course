from gpiozero import Button, LED
import time

button = Button(23)
led = LED(17)

while True:
    if button.is_pressed:
        led.on()
    else:
        led.off()