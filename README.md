# 🍓 Rastberry Bridge

A lightweight Python library and CLI for controlling Arduino hardware from Ubuntu and Armbian-based Linux systems.

Rastberry Bridge provides a simple interface for controlling Arduino boards using Python applications over a USB serial connection.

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
- Python virtual environment management
- Python library manager

## Supported Hardware

| Board | Configuration |
|---|---|
| Arduino Uno | `uno` |
| Arduino Nano | `nano` |
| Arduino Nano Old Bootloader | `nano-old` |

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

```bash
rastberry compile --board uno
rastberry compile --board nano
rastberry compile --board nano-old
```

### Compile Without Uploading

```bash
rastberry compile --board nano --compile-only
```

### Specify Serial Port

```bash
rastberry compile --board nano --port /dev/ttyUSB0
```

### Run Python Programs

```bash
rastberry run
rastberry run project/oled_test.py
```

### Python Library Manager

```bash
rastberry lib install requests
rastberry lib install pillow requests
rastberry lib list
rastberry lib update requests
rastberry lib uninstall requests
rastberry lib freeze
```

## Python Quick Start

```python
from rastberrylib import Bridge, GPIO, I2C, SPI, Servo

bridge = Bridge("/dev/ttyUSB0")

try:
    gpio = GPIO(bridge)
    gpio.setup(2, GPIO.OUT)
    gpio.output(2, GPIO.HIGH)

finally:
    bridge.close()
```

Default serial baudrate: `115200`.

## Documentation

Detailed hardware tutorials, Python API references, and troubleshooting guides are available in the `document/` directory.

**See [Documentation](document/README.md) for complete tutorials.**

| Documentation | Description |
|---|---|
| [GPIO](document/gpio.md) | Digital input, output, analog input and PWM |
| [I2C](document/i2c.md) | I2C communication and device scanning |
| [SPI](document/spi.md) | SPI configuration and communication |
| [Servo](document/servo.md) | Servo control |
| [EEPROM](document/eeprom.md) | EEPROM read and write |
| [Python Library](document/python-library.md) | Python library usage |
| [Library Manager](document/library-manager.md) | Python package management |
| [Troubleshooting](document/troubleshooting.md) | Common problems and solutions |

## Project Structure

```text
rastberry/
├── bridge/
├── build/
├── document/
├── example/
├── project/
├── rastberrylib/
├── vrastberry/
├── compile.py
├── install.sh
├── rastberry-cli
├── requirements.txt
├── generate_docs.py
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

See [LICENSE](LICENSE) for details.

## About Rastberry

Rastberry Bridge makes Arduino hardware accessible through Python applications running on Linux systems.

GitHub: https://github.com/afriii69/rastberry

If you find this project useful, please give it a star!
