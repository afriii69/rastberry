class UART:
    def __init__(self, bridge, baudrate=9600, rx=2, tx=3):
        self.bridge = bridge

        self.bridge.command(
            f"BEGIN,{baudrate},{rx},{tx}"
        )

    def write(self, data):
        if isinstance(data, str):
            data = data.encode()

        self.bridge.command(
            "WRITE," + bytes(data).hex().upper()
        )