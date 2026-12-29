# EEPROM Tutorial

EEPROM is non-volatile memory that preserves stored data after power loss.

## 1. Supported Operations

| Operation | Description |
|---|---|
| `EEPROM_READ` | Read EEPROM data |
| `EEPROM_WRITE` | Write EEPROM data |

## 2. Import Module

```python
from rastberrylib import Bridge
```

## 3. Initialize Bridge

```python
bridge = Bridge("/dev/ttyUSB0")
```

## 4. EEPROM Operations

The firmware supports EEPROM read and write commands.

The exact Python method signatures and argument formats depend on the installed `rastberrylib` implementation.

Inspect the library source and firmware command handlers before calling these operations.

## 5. Important Notes

- EEPROM data remains stored after power loss.
- EEPROM has limited write endurance.
- Avoid unnecessary repeated writes.
- Verify valid EEPROM address ranges.
- Different Arduino boards may have different EEPROM capacities.
