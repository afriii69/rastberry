from .constants import *

class GPIO:
    BCM = BCM
    BOARD = BOARD

    IN = IN
    OUT = OUT
    PULLUP = PULLUP

    HIGH = HIGH
    LOW = LOW

    def __init__(self, bridge):
        self.bridge = bridge

    def setmode(self, mode):
        if mode not in (BCM, BOARD):
            raise ValueError("Unsupported numbering mode")
        if mode == BCM:
            raise NotImplementedError(
                "Use Arduino pin numbering in v1.0"
            )

    def setup(self, pin, mode):
        self.bridge.command(f"MODE,{pin},{mode}")

    def output(self, pin, value):
        self.bridge.command(
            f"WRITE,{pin},{int(value)}"
        )

    def input(self, pin):
        return int(
            self.bridge.command(f"READ,{pin}")
        )

    def analogRead(self, pin):
        return int(
            self.bridge.command(f"AREAD,{pin}")
        )

    def pwm(self, pin, value):
        value = max(0, min(255, int(value)))
        self.bridge.command(
            f"PWM,{pin},{value}"
        )

    def cleanup(self):
        self.bridge.close()