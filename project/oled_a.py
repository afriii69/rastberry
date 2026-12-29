from rastberrylib import Bridge, I2C
from datlib.ssd1306 import SSD1306_128_64
import time

bridge = Bridge("/dev/ttyUSB0")
i2c = I2C(bridge, speed=100000)

disp = SSD1306_128_64(i2c)

time.sleep(0.2)
disp.begin()
disp.clear()
disp.text("HAI", 40, 28)
disp.display()

print("OLED: HAI ✓")
time.sleep(10)
bridge.close()   