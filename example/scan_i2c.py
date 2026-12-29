from rastberrylib import Bridge, I2C

bridge = Bridge("/dev/ttyUSB0")
i2c = I2C(bridge, speed=100000)

try:
    devices = i2c.scan()

    print("I2C Devices:")

    for address in devices:
        print("Found:", hex(address))

finally:
    bridge.close()