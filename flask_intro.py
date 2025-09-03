from flask import Flask
from gpiozero import LED, Button

button = Button(26, bounce_time=0.05)

app = Flask(__name__)

leds = {
    1: LED(17),
    2: LED(23), 
    3: LED(27)
}

# Create some routes
@app.route('/')
def index():
    return "Hello from Flask"

@app.route('/push-button')
def push_button():
    if button.is_pressed:
        return "Button pressed"
    else:
        return "Button not pressed"

@app.route('/led/<int:led_number>/state/<int:state>')
def switch_led(led_number, state):
    # return f"LED {led_number} set to {state}"
    if state in [0, 1] and led_number in leds.keys():
        if state == 1:
            leds[led_number].on()
        else:
            leds[led_number].off()
        return f"LED {led_number} set to {state}"
    else:
        return "Invalid request"
    

app.run(host='0.0.0.0')