# 🍓 Rastberry Bridge

A lightweight Python library and CLI for controlling Arduino hardware
from Ubuntu and Armbian-based Linux systems.

## Features

- GPIO digital input and output
- Analog input
- PWM control
- I2C communication
- SPI communication
- Servo control
- Software UART
- EEPROM read and write
- Arduino firmware compiler and uploader
- Python virtual environment
- Python library manager

## Supported Hardware

| Board | Configuration |
|---|---|
| Arduino Uno | uno |
| Arduino Nano | nano |
| Arduino Nano Old Bootloader | nano-old |

## Requirements

- Ubuntu or Armbian
- Python 3
- Git
- Internet connection
- Arduino Uno or Nano

## Installation

### Quick Installation

```bash
sudo apt-get update
sudo apt-get install -y git curl python3-full python3-venv
git clone https://github.com/afriii69/rastberry.git ~/rastberry
cd ~/rastberry
sudo bash install.sh
```

### Manual Installation

```bash
git clone https://github.com/afriii69/rastberry.git
cd rastberry
sudo bash install.sh
```

## CLI Usage

### Help

```bash
rastberry help
```

### Version

```bash
rastberry version
```

### Compile Firmware

Arduino Uno:

```bash
rastberry compile --board uno
```

Arduino Nano:

```bash
rastberry compile --board nano
```

Arduino Nano Old Bootloader:

```bash
rastberry compile --board nano-old
```

Compile without uploading:

```bash
rastberry compile --board nano --compile-only
```

Specify serial port:

```bash
rastberry compile --board nano --port /dev/ttyUSB0
```

### Run Python Programs

Run default application:

```bash
rastberry run
```

Run custom application:

```bash
rastberry run project/oled_test.py
```

## Python Library

Import Rastberry modules:

```python
from rastberrylib import Bridge, GPIO, I2C, SPI, Servo
```

Initialize connection:

```python
bridge = Bridge("/dev/ttyUSB0")
```

Default serial baudrate:

```text
115200
```

## GPIO Tutorial

### Digital Output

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

### Digital Input

```python
from rastberrylib import Bridge, GPIO

bridge = Bridge("/dev/ttyUSB0")
gpio = GPIO(bridge)

BUTTON = 2
gpio.setup(BUTTON, GPIO.PULLUP)

try:
    while True:
        print(gpio.input(BUTTON))

finally:
    bridge.close()
```

### Analog Input

Arduino Nano analog pins use numbers 14-19.

| Arduino | Rastberry |
|---|---|
| A0 | 14 |
| A1 | 15 |
| A2 | 16 |
| A3 | 17 |
| A4 | 18 |
| A5 | 19 |

Example:

```python
from rastberrylib import Bridge, GPIO

bridge = Bridge("/dev/ttyUSB0")
gpio = GPIO(bridge)

print("ADC A0:", gpio.analogRead(14))

bridge.close()
```

### PWM

Supported PWM pins:

```text
3, 5, 6, 9, 10, 11
```

Example:

```python
from rastberrylib import Bridge, GPIO

bridge = Bridge("/dev/ttyUSB0")
gpio = GPIO(bridge)

gpio.setup(9, GPIO.OUT)
gpio.pwm(9, 128)

bridge.close()
```

PWM range: 0-255.

## I2C Tutorial

### Initialize I2C

```python
from rastberrylib import Bridge, I2C

bridge = Bridge("/dev/ttyUSB0")
i2c = I2C(bridge, speed=100000)
```

### Scan Devices

```python
devices = i2c.scan()

for address in devices:
    print(hex(address))

bridge.close()
```

### Write Data

```python
i2c.writeto(0x3C, [0x00, 0xAE])
```

### Read Data

```python
data = i2c.readfrom(0x3C, 4)
print(data)
```

### I2C Wiring

| Arduino Nano | I2C Device |
|---|---|
| A4 | SDA |
| A5 | SCL |
| 5V | VCC (if supported) |
| GND | GND |

Default I2C speed: 100 kHz.

## SPI

Arduino Nano SPI pins:

| Pin | Function |
|---|---|
| D10 | SS |
| D11 | MOSI |
| D12 | MISO |
| D13 | SCK |

Firmware supports SPI initialization and hexadecimal data transfer.

Default configuration:
- Speed: 1 MHz
- Mode: 0
- Bit order: MSB first

## Servo

The Arduino firmware supports:

- SERVO_ATTACH
- SERVO_WRITE

Servo angle range: 0-180 degrees.

Use a suitable external power supply when necessary.

## EEPROM

Firmware supports:

- EEPROM_READ
- EEPROM_WRITE

EEPROM data is non-volatile and remains stored after power loss.

## Python Library Manager

Install packages:

```bash
rastberry lib install requests
```

Install OLED dependencies:

```bash
rastberry lib install pillow adafruit-circuitpython-ssd1306
```

List packages:

```bash
rastberry lib list
```

Update packages:

```bash
rastberry lib update requests
```

Uninstall packages:

```bash
rastberry lib uninstall requests
```

Export dependencies:

```bash
rastberry lib freeze
```

## Troubleshooting

### Arduino Not Detected

```bash
ls /dev/ttyUSB*
```

Check USB devices:

```bash
dmesg | grep tty
```

### Permission Denied

```bash
sudo usermod -aG dialout $USER
```

Log out and log in again.

### Bridge Not Detected

Check:
- Arduino firmware is uploaded.
- Correct serial port is selected.
- Baudrate is 115200.
- No other application is using the serial port.

### Python Module Not Found

```bash
./vrastberry/bin/python -c "import rastberrylib; print('OK')"
```

## Project Structure

```text
rastberry/
├── bridge/
├── build/
├── example/
├── project/
├── rastberrylib/
├── vrastberry/
├── compile.py
├── install.sh
├── rastberry-cli
├── requirements.txt
└── README.md
```

## Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a branch.
3. Make your changes.
4. Submit a pull request.

## License

Apache License 2.0.

See LICENSE for details.

## About Rastberry

Rastberry Bridge makes Arduino hardware accessible through Python
applications running on Linux systems.

GitHub:
https://github.com/afriii69/rastberry

If you find this project useful, please give it a star!
