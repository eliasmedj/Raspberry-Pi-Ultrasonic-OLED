
from time import sleep

from gpiozero import DistanceSensor
from gpiozero.pins.lgpio import LGPIOFactory

from luma.core.interface.serial import i2c
from luma.oled.device import sh1106
from PIL import Image, ImageDraw

# GPIO setup
factory = LGPIOFactory()

sensor = DistanceSensor(
    echo=20,
    trigger=21,
    max_distance=2,
    pin_factory=factory
)

# OLED setup
serial = i2c(port=1, address=0x3C)
device = sh1106(serial, width=128, height=64)

try:
    while True:
        distance = sensor.distance * 100

        image = Image.new("1", device.size)
        draw = ImageDraw.Draw(image)

        draw.text((15, 8), "ULTRASONIC SENSOR", fill=255)
        draw.text((15, 30), f"Distance: {distance:.1f} cm", fill=255)
        draw.text((15, 50), "RASPBERRY PI 2", fill=255)

        device.display(image)

        print(f"Distance: {distance:.1f} cm")
        sleep(1)

except KeyboardInterrupt:
    device.clear()
    print("\nProgram stopped.")
finally:
    sensor.close()
