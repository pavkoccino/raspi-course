from picamzero import Camera
import time

camera = Camera()
camera.video_size = (640,480)
camera.flip_camera(hflip=True, vflip=True)
time.sleep(2)

print("Recording video...")
camera.record_video('/home/admin/Documents/python_programs/Camera/testikos.mp4', 7)
print("Video recorded and saved as testikos.mp4")