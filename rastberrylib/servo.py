class Servo:
    def __init__(self, bridge, pin):
        self.bridge = bridge
        self.pin = pin

        self.bridge.command(
            f"SERVO_ATTACH,{pin}"
        )

    def write(self, angle):
        angle = max(0, min(180, int(angle)))

        self.bridge.command(
            f"SERVO_WRITE,{angle}"
        )