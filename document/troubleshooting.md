# Troubleshooting

This guide covers common Rastberry Bridge problems.

## 1. Arduino Not Detected

```bash
ls /dev/ttyUSB*
```

Check kernel messages:

```bash
dmesg | grep tty
```

## 2. Permission Denied

```bash
sudo usermod -aG dialout $USER
```

Log out and log in again.

## 3. Bridge Not Detected

Check:

- Arduino firmware is uploaded.
- Correct serial port is selected.
- Baudrate is 115200.
- USB cable supports data communication.
- No other application is using the serial port.

## 4. Python Module Not Found

```bash
./vrastberry/bin/python -c "import rastberrylib; print('OK')"
```

## 5. I2C Device Not Found

Check:

- SDA is connected to A4 on Arduino Nano.
- SCL is connected to A5 on Arduino Nano.
- Device power is connected correctly.
- I2C address is correct.
- Ground is shared between devices.

## 6. GPIO Not Working

Check:

- Pin number is correct.
- GPIO setup is performed before use.
- Selected pin supports the requested operation.
- Wiring and power supply are correct.

## 7. Firmware Compilation Problems

```bash
rastberry compile --board nano
```

Supported configurations:

```text
uno
nano
nano-old
```

## 8. Further Support

Repository:

https://github.com/afriii69/rastberry
