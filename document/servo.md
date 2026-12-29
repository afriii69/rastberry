# Servo Tutorial

Rastberry Bridge firmware supports servo control through servo commands.

## 1. Supported Operations

| Operation | Description |
|---|---|
| `SERVO_ATTACH` | Attach servo to a pin |
| `SERVO_WRITE` | Set servo position |

Supported angle range: 0-180 degrees.

## 2. Import Module

```python
from rastberrylib import Bridge, Servo
```

## 3. Initialize Bridge

```python
bridge = Bridge("/dev/ttyUSB0")
```

## 4. Servo API

The exact constructor and method signatures depend on the installed `rastberrylib` implementation.

Inspect `rastberrylib/` for the supported `Servo` API before using specific arguments.

## 5. Hardware Connection

| Servo Wire | Connection |
|---|---|
| Signal | Arduino servo signal pin |
| VCC | Suitable external power supply |
| GND | Common ground |

## 6. Important Notes

- Use a suitable external power supply when necessary.
- Connect external supply ground to Arduino GND.
- Do not exceed the servo voltage rating.
- Verify the signal pin and servo API supported by the firmware.
