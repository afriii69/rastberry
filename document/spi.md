# SPI Tutorial

This tutorial covers SPI configuration and communication using Rastberry Bridge.

## 1. Arduino Nano SPI Pins

| Pin | Function |
|---|---|
| D10 | SS |
| D11 | MOSI |
| D12 | MISO |
| D13 | SCK |

## 2. SPI Configuration

| Parameter | Value |
|---|---|
| Speed | 1 MHz |
| Mode | 0 |
| Bit order | MSB first |

## 3. Supported Features

- SPI initialization
- SPI data transfer
- Hexadecimal data communication

## 4. Import Module

```python
from rastberrylib import Bridge, SPI
```

## 5. Initialization

```python
bridge = Bridge("/dev/ttyUSB0")
```

The exact SPI initialization and transfer method signatures depend on the installed Rastberry library version.

Inspect `rastberrylib/` for the supported API before using specific method arguments.

## 6. Hardware Connection

| Arduino Nano | SPI Device |
|---|---|
| D10 | SS |
| D11 | MOSI |
| D12 | MISO |
| D13 | SCK |
| GND | GND |

## 7. Important Notes

- Use compatible SPI voltage levels.
- Configure chip select according to the connected device.
- SPI devices may require different clock modes.
- Avoid conflicting chip-select signals.
