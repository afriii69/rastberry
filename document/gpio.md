# GPIO Tutorial

This tutorial explains how to control Arduino GPIO pins using Rastberry Bridge.

## 1. Import Modules

```python
from rastberrylib import Bridge, GPIO
import time
```

## 2. Initialize GPIO

```python
bridge = Bridge("/dev/ttyUSB0")
gpio = GPIO(bridge)
```

## 3. Digital Output

```python
LED = 2
gpio.setup(LED, GPIO.OUT)
gpio.output(LED, GPIO.HIGH)
gpio.output(LED, GPIO.LOW)
```

## 4. Digital Input

```python
BUTTON = 2
gpio.setup(BUTTON, GPIO.IN)

state = gpio.input(BUTTON)
print(state)
```

## 5. Input Pull-up

```python
BUTTON = 2
gpio.setup(BUTTON, GPIO.PULLUP)

print(gpio.input(BUTTON))
```

## 6. Analog Input

| Arduino Pin | Rastberry Pin |
|---|---|
| A0 | 14 |
| A1 | 15 |
| A2 | 16 |
| A3 | 17 |
| A4 | 18 |
| A5 | 19 |

```python
value = gpio.analogRead(14)
print(value)
```

## 7. PWM Output

Supported pins:

`3, 5, 6, 9, 10, 11`

PWM range: 0-255.

```python
gpio.setup(9, GPIO.OUT)
gpio.pwm(9, 128)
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
        print("LED ON")
        time.sleep(1)

        gpio.output(LED, GPIO.LOW)
        print("LED OFF")
        time.sleep(1)

except KeyboardInterrupt:
    pass

finally:
    bridge.close()
```

## 9. Important Notes

- Configure GPIO pins before using them.
- PWM is available only on supported pins.
- Arduino Nano analog pins use numbers 14-19.
- Always close the Bridge connection after use.
- Use an appropriate resistor when connecting LEDs.
