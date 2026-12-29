from rastberrylib import Bridge, GPIO
import time

bridge = Bridge("/dev/ttyUSB0")
gpio = GPIO(bridge)

led = 2

gpio.setup(led, GPIO.OUT)

try:
    while True:
        gpio.output(led, GPIO.HIGH)
        print("LED ON")
        time.sleep(1)

        gpio.output(led, GPIO.LOW)
        print("LED OFF")
        time.sleep(1)

except KeyboardInterrupt:
    print("Stopped")

finally:
    gpio.cleanup()