from gpiozero import LED, Button
from signal import pause

led_red = LED(17)
led_green = LED(26)
led_blue = LED(19)

button = Button(23, bounce_time=0.05)

leds = [led_red, led_green, led_blue]

led_index = 0

def reset_leds():
    for led in leds:
        led.off()

def switch_led():
    global led_index
    for led in leds:
        led.off()
    leds[led_index].on()
    led_index += 1
    print(f"led_index: {led_index}")
    if led_index >= len(leds):
        led_index = 0
    

reset_leds()
button.when_pressed = switch_led
# button.when_released = light_off

pause()