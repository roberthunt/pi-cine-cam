from gpiozero import Button
from picamera import PiCamera
from time import sleep
from signal import pause

camera = PiCamera()
# default resolution is 640x480 if it's not explicitly set
camera.resolution = (1920, 1080)

# Exposure values to try (ISO and shutter speed)
exposures = [
    {"iso": 100, "shutter_speed": 10000},   # Low exposure
    {"iso": 200, "shutter_speed": 30000},   # Medium exposure
    {"iso": 400, "shutter_speed": 60000}    # High exposure
]

counter = 0

def get_next_picture_from_camera(name):
    # Loop through exposures and capture images
    for i, exp in enumerate(exposures, start=1):
        camera.iso = exp["iso"]
        sleep(2)  # Let camera adjust to ISO
        camera.shutter_speed = exp["shutter_speed"]
    
        # Lock exposure and AWB
        camera.exposure_mode = 'off'
        g = camera.awb_gains
        camera.awb_mode = 'off'
        camera.awb_gains = g
    
        # Create filename with timestamp and exposure number
        filename = f"{name}_{++counter}_{exp['iso']}.jpg"
        camera.capture(filename)
        print(f"Saved {filename}")

seq_name = input("Enter sequence name (e.g. vid1): ").strip() or "default"
ans = input("Test Capture? [y/n]: ").strip().lower()

if ans == "y":
    print(f"Running test capture for {seq_name}")
    get_next_picture_from_camera(seq_name)
else:
    print(f"Listening for button press on GPIO 4")
    button = Button(4)
    button.when_pressed = lambda: get_next_picture_from_camera(seq_name)
    pause()

