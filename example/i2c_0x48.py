from rastberrylib import Bridge, I2C

bridge = Bridge("/dev/ttyUSB0")
i2c = I2C(bridge)

try:
    data = i2c.readfrom(0x48, 2)
    print("Data:", data.hex())

finally:
    bridge.close()