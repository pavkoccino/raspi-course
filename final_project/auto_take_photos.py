from gpiozero import MotionSensor, LED
from picamzero import Camera
from signal import pause
import time
import os
import yagmail

def take_photo(camera, folder_path):
    file_name = f"{folder_path}/img_{time.time()}.jpg"
    camera.take_photo(file_name)
    return file_name

def update_log_file(log_file_name, photo_file_name):
    with open(log_file_name, "a") as log_file:
        log_file.write(f"{photo_file_name}\n")

def send_photo_by_email(yagmail_client, photo_file_name):
    yagmail_client.send(
        to='pekpavel96@gmail.com',
        subject='New photo from Raspberry Pi',
        contents='Check out the new photo from Raspberry Pi',
        attachments=photo_file_name
    )

# Global variables
time_motion_started = time.time()
last_time_photo_taken = 0
MOVEMENT_DETECTED_TRESHOLD = 5 # seconds
PHOTO_INTERVAL = 30 # seconds
CAMERA_FOLDER_PATH = "/home/admin/Documents/python_programs/final_project/photos"
LOG_FILE_NAME = CAMERA_FOLDER_PATH + "/logs.txt"
EMAIL_PASS_PATH = "/home/admin/.local/share/.email_password"

# Setup email
password = ""
with open(EMAIL_PASS_PATH, "r") as f:
    password = f.read().rstrip()

yag = yagmail.SMTP('pekpavel96@gmail.com', password)

# Setup Camera
camera = Camera()
camera.still_size = (1640,1232)
# camera.flip_camera(hflip=True, vflip=True)
time.sleep(2)
if not os.path.exists(CAMERA_FOLDER_PATH):
    os.makedirs(CAMERA_FOLDER_PATH)
print("Camera setup OK")

# Remove log file
if os.path.exists(LOG_FILE_NAME):
    os.remove(LOG_FILE_NAME)
    print("Previous log file removed")

# Setup GPIOs
pir = MotionSensor(22)
led = LED(27)
print("GPIOs setup OK")


def motion_detected():
    print("Starting timer")
    global time_motion_started
    time_motion_started = time.time()
    led.on()

def motion_finished():
    global last_time_photo_taken
    led.off()
    time_motion_finished = time.time()
    time_diff = time_motion_finished - time_motion_started
    print(f"Motion finished after {time_diff} seconds")
    if time_diff > MOVEMENT_DETECTED_TRESHOLD:
        print("Motion lasted for more than 5 seconds")
        if (time.time() - last_time_photo_taken) > PHOTO_INTERVAL:
            last_time_photo_taken = time.time()
            print("Taking photo and sending it by the email")
            photo_file_name = take_photo(camera, CAMERA_FOLDER_PATH)
            update_log_file(LOG_FILE_NAME, photo_file_name)
            send_photo_by_email(yag, photo_file_name)

pir.when_motion = motion_detected
pir.when_no_motion = motion_finished
print("Everything was setup fine")

pause()