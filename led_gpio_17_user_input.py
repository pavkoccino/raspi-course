from gpiozero import LED

led = LED(17)


def try_parse_int(value, default=None):
    try:
        return int(value)
    except (ValueError, TypeError):
        return default

while True:
    user_input = input("Enter either 1 (turn on) or 0 (turn off): ")
    parsed_input = try_parse_int(user_input)

    if parsed_input is not None:
        if parsed_input > 1 or parsed_input < 0:
            print("You have entered invalid value")
            continue;
        else:
            match parsed_input:
                case 0:
                    led.off()
                case 1:
                    led.on()

