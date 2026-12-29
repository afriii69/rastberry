# Python Library Manager

Rastberry includes a command-line interface for managing Python packages.

## 1. Install Packages

```bash
rastberry lib install requests
```

Install multiple packages:

```bash
rastberry lib install pillow requests
```

## 2. Install OLED Dependencies

```bash
rastberry lib install pillow adafruit-circuitpython-ssd1306
```

## 3. List Packages

```bash
rastberry lib list
```

## 4. Update Packages

```bash
rastberry lib update requests
```

## 5. Uninstall Packages

```bash
rastberry lib uninstall requests
```

## 6. Export Dependencies

```bash
rastberry lib freeze
```

## 7. Python Virtual Environment

```bash
./vrastberry/bin/python -c "import rastberrylib; print('OK')"
```

## 8. Important Notes

- Install packages using the Rastberry library manager.
- Packages installed inside a virtual environment may not be available to system Python.
- Use the Rastberry Python interpreter when running applications that depend on its environment.
