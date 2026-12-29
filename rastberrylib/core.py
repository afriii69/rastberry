
import serial
import threading
import time


class Bridge:

    def __init__(self, port="/dev/ttyUSB0", baudrate=115200):

        self.lock = threading.RLock()

        self.ser = serial.Serial(
            port,
            baudrate,
            timeout=2,
            write_timeout=2
        )
        time.sleep(2)
        self.ser.reset_input_buffer()

        detected = False

        for attempt in range(3):

            self.ser.reset_input_buffer()

            self.ser.write(b"HELLO\n")
            self.ser.flush()

            deadline = time.monotonic() + 3

            while time.monotonic() < deadline:

                response = self.ser.readline().decode(
                    "ascii",
                    errors="replace"
                ).strip()

                if not response:
                    continue

                if response.startswith("Rastberry,") or response.startswith("rastberry,"):

                    detected = True
                    break

            if detected:
                break

            time.sleep(0.5)

        if not detected:

            self.ser.close()

            raise RuntimeError(
                "Arduino bridge not detected: HELLO handshake failed"
            )

    def command(self, cmd):

        with self.lock:

            if not self.ser.is_open:
                raise RuntimeError("Serial connection closed")

            self.ser.reset_input_buffer()

            self.ser.write((cmd + "\n").encode("ascii"))
            self.ser.flush()

            response = self.ser.readline().decode(
                "ascii",
                errors="replace"
            ).strip()

            if not response:
                raise TimeoutError("Arduino response timeout")

            if response.startswith("ERR,"):
                raise RuntimeError(response)

            return response

    def close(self):

        if self.ser.is_open:
            self.ser.close()
