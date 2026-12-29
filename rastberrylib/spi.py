class SPI:
    def __init__(self, bridge, speed=1000000, mode=0):
        self.bridge = bridge
        self.speed = speed
        self.mode = mode

        self.bridge.command(
            f"SPI_BEGIN,{speed},{mode}"
        )

    def transfer(self, data):
        payload = bytes(data).hex().upper()

        result = self.bridge.command(
            f"SPI_XFER,{payload}"
        )

        return list(bytes.fromhex(result.split(",", 1)[1]))