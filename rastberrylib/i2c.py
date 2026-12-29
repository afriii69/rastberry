class I2C:
    def __init__(self, bridge, speed=100000):
        self.bridge = bridge
        self.bridge.command(f"I2C_BEGIN,{speed}")

    def scan(self):
        result = self.bridge.command("I2C_SCAN")
        fields = result.split(",")[1:]

        return [int(x, 16) for x in fields if x]

    def writeto(self, address, data):
        data = bytes(data)

        if len(data) > 64:
            raise ValueError("Maximum I2C write is 64 bytes")

        payload = data.hex().upper()

        self.bridge.command(
            f"I2C_WRITE,{address},{payload}"
        )

    def readfrom(self, address, length):
        if length < 1 or length > 32:
            raise ValueError("Read length must be 1-32")

        result = self.bridge.command(
            f"I2C_READ,{address},{length}"
        )

        return bytes.fromhex(result.split(",", 1)[1])