from picamzero import Camera
import os
import time

camera = Camera()
camera.still_size = (640,480)
# camera.flip_camera(hflip=True, vflip=True)
time.sleep(2)

photos_path = '/home/admin/Documents/python_programs/Camera/sequence_of_photos'
if not os.path.exists(photos_path):
    os.makedirs(photos_path)

photo_count = 0

while True:
    try:
        photo_count += 1
        photo_name = f'{photos_path}/photo_{time.time()}_{photo_count}.jpg'
        print(f"Taking photo {photo_count} and saving as {photo_name}")
        camera.take_photo(photo_name)
        time.sleep(2)  # Add a small delay between photos
    except KeyboardInterrupt:
        print("Keyboard interrupt detected. Stopping sequence of photos.")
        break

# camera.capture_sequence()