# Python Library

Rastberry Bridge provides Python modules for controlling Arduino hardware.

## 1. Available Modules

```python
from rastberrylib import Bridge, GPIO, I2C, SPI, Servo
```

| Module | Description |
|---|---|
| `Bridge` | USB serial communication |
| `GPIO` | Digital and analog pin control |
| `I2C` | I2C communication |
| `SPI` | SPI communication |
| `Servo` | Servo control |

## 2. Initialize Bridge

```python
from rastberrylib import Bridge

bridge = Bridge("/dev/ttyUSB0")
```

Default serial baudrate: `115200`.

## 3. GPIO Initialization

```python
from rastberrylib import Bridge, GPIO

bridge = Bridge("/dev/ttyUSB0")
gpio = GPIO(bridge)
```

## 4. I2C Initialization

```python
from rastberrylib import Bridge, I2C

bridge = Bridge("/dev/ttyUSB0")
i2c = I2C(bridge, speed=100000)
```

## 5. SPI Initialization

```python
from rastberrylib import Bridge, SPI

bridge = Bridge("/dev/ttyUSB0")
```

## 6. Servo Initialization

```python
from rastberrylib import Bridge, Servo

bridge = Bridge("/dev/ttyUSB0")
```

## 7. Connection Cleanup

```python
try:
    pass

finally:
    bridge.close()
```

## 8. Complete Example

```python
from rastberrylib import Bridge, GPIO
import time

bridge = Bridge("/dev/ttyUSB0")
gpio = GPIO(bridge)

LED = 2
gpio.setup(LED, GPIO.OUT)

try:
    while True:
        gpio.output(LED, GPIO.HIGH)
        time.sleep(1)

        gpio.output(LED, GPIO.LOW)
        time.sleep(1)

except KeyboardInterrupt:
    pass

finally:
    bridge.close()
```

## 9. Important Notes

- Default serial baudrate is 115200.
- Select the correct serial device.
- Initialize Bridge before creating hardware interfaces.
- Close Bridge when the application exits.
- Check the installed library source for exact API signatures.
