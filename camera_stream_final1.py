from gpiozero import Button
from picamera import PiCamera
from time import sleep
from signal import pause
camera = PiCamera()
# Set ISO to the desired value
camera.iso = 200
# Wait for the automatic gain control to settle
sleep(4)
# Now fix the values
camera.shutter_speed = camera.exposure_speed
camera.exposure_mode = 'off'

camera.awb_mode = 'auto'

# cam_stream = camera.capture_continuous(output='/media/pi/DISK1/image_{counter:05d}.jpg', use_video_port=False, burst=True)
cam_stream = camera.capture_continuous(output='/home/pi/image_{counter:05d}.jpg', use_video_port=False, burst=True)
def get_next_picture_from_camera():
    next(cam_stream)
    print('Took Photo')
button = Button(4)
button.when_pressed = get_next_picture_from_camera
pause()

