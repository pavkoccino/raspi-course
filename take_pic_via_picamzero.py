from picamzero import Camera
import time

camera = Camera()
camera.still_size = (640,480)
camera.flip_camera(hflip=True, vflip=True)
time.sleep(2)

camera.take_photo('/home/admin/Documents/python_programs/Camera/testikos.jpg')
print("Picture taken and saved as testikos.jpg")