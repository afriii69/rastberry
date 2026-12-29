# I2C Tutorial

This tutorial explains I2C communication using Rastberry Bridge.

## 1. Import Modules

```python
from rastberrylib import Bridge, I2C
```

## 2. Initialize I2C

```python
bridge = Bridge("/dev/ttyUSB0")
i2c = I2C(bridge, speed=100000)
```

Default I2C speed: 100 kHz.

## 3. Scan Devices

```python
devices = i2c.scan()

for address in devices:
    print(hex(address))
```

## 4. Write Data

```python
i2c.writeto(0x3C, [0x00, 0xAE])
```

## 5. Read Data

```python
data = i2c.readfrom(0x3C, 4)
print(data)
```

## 6. Arduino Nano Wiring

| Arduino Nano | I2C Device |
|---|---|
| A4 | SDA |
| A5 | SCL |
| 5V | VCC, if supported |
| GND | GND |

## 7. Complete Example

```python
from rastberrylib import Bridge, I2C

bridge = Bridge("/dev/ttyUSB0")
i2c = I2C(bridge, speed=100000)

try:
    devices = i2c.scan()

    for address in devices:
        print(hex(address))

finally:
    bridge.close()
```

## 8. OLED SSD1306 Example

```python
from rastberrylib import Bridge, I2C
from datlib.ssd1306 import SSD1306_128_64
import time

bridge = Bridge("/dev/ttyUSB0")
i2c = I2C(bridge, speed=800000)

disp = SSD1306_128_64(i2c)

time.sleep(0.2)
disp.begin()

try:
    disp.clear()
    disp.setDrawColor(1)
    disp.setDrawMode(0)

    disp.setFont("8x16")
    disp.drawStr(0, 20, "HELLO OLED")

    disp.display()

except KeyboardInterrupt:
    disp.clear()
    disp.display()

finally:
    bridge.close()
```

## 9. Important Notes

- Arduino Nano uses A4 for SDA and A5 for SCL.
- Check the I2C device address before communication.
- Ensure device voltage is compatible.
- Use a suitable I2C speed.
- OLED operation requires the compatible datlib SSD1306 module.
