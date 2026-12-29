
from rastberrylib import Bridge, GPIO, I2C, SPI, Servo
import time

PORT = "/dev/ttyUSB0"

bridge = Bridge(PORT)

gpio = GPIO(bridge)
i2c = I2C(bridge, speed=100000)
spi = SPI(bridge, speed=1000000, mode=0)
led = 13
gpio.setup(led, GPIO.OUT)

try:
    while True:

        gpio.output(led, GPIO.HIGH) #GPIO Write
        print("LED ON")

        devices = i2c.scan() #I2C Read
        print("I2C:", [hex(x) for x in devices])

        analog = gpio.analogRead(14) #ADC Read
        print("ADC A0:", analog)

        time.sleep(1)

        gpio.output(led, GPIO.LOW)
        print("LED OFF")

        time.sleep(1)

except KeyboardInterrupt:
    print("Program stopped")

finally:
    bridge.close()
