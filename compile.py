#!/usr/bin/env python3

import argparse
import subprocess
import sys
import shutil
from pathlib import Path


rt = Path(__file__).resolve().parent

sketch = rt / "bridge"
build = rt / "build"


board = {
    "uno": "arduino:avr:uno",
    "nano": "arduino:avr:nano:cpu=atmega328",
    "nano-old": "arduino:avr:nano:cpu=atmega328old",
}


def run(command):

    print("\n>", " ".join(map(str, command)))
    print("-" * 50)

    subprocess.run(
        list(map(str, command)),
        check=True
    )


def check_cli():

    cli = shutil.which("arduino-cli")

    if not cli:
        print("Arduino CLI not found!")
        print("Install Arduino CLI first.")
        sys.exit(1)

    return cli

def detect_ports():

    try:

        from serial.tools import list_ports

        ports = list(list_ports.comports())

        devices = []

        for port in ports:

            device = port.device

            if (
                device.startswith("/dev/ttyUSB")
                or device.startswith("/dev/ttyACM")
            ):

                devices.append(device)

        return devices

    except ImportError:

        print("pyserial not installed!")
        sys.exit(1)

def select_port(manual_port=None):

    if manual_port:
        return manual_port

    ports = detect_ports()

    if len(ports) == 0:

        print("Arduino not detected!")
        print("Check USB connection.")

        sys.exit(1)

    if len(ports) == 1:
        return ports[0]

    print("\nDetected serial devices:")

    for i, port in enumerate(ports):

        print(f"[{i + 1}] {port}")

    while True:

        try:

            choice = int(input("\nSelect Arduino port: "))

            if 1 <= choice <= len(ports):

                return ports[choice - 1]

        except ValueError:
            pass

        print("Invalid selection.")

def compile_firmware(cli, selected_board):

    print("\n================================")
    print(" RASTBERRY FIRMWARE COMPILER")
    print("================================")

    print("Firmware:", sketch)
    print("Board:", selected_board)

    if not sketch.exists():

        print("\nFirmware folder not found!")
        print(sketch)

        sys.exit(1)

    ino = sketch / "bridge.ino"

    if not ino.exists():

        print("\nbridge.ino not found!")

        sys.exit(1)

    build.mkdir(exist_ok=True)

    run([
        cli,
        "compile",
        "--fqbn", selected_board,
        "--output-dir", build,
        sketch
    ])

    print("\nCompilation successful!")

    hex_files = list(build.glob("*.hex"))

    if hex_files:

        print("\nGenerated HEX files:")

        for file in hex_files:

            print(" -", file)

    else:

        print("\nWarning: HEX file not found in build directory.")

def upload_firmware(cli, selected_board, port):

    print("\n================================")
    print(" RASTBERRY FIRMWARE UPLOADER")
    print("================================")

    print("Board:", selected_board)
    print("Port:", port)

    run([
        cli,
        "upload",
        "-p", port,
        "--fqbn", selected_board,
        "--input-dir", build,
        sketch
    ])

    print("\nFirmware uploaded successfully!")

def main():

    parser = argparse.ArgumentParser(
        description="Rastberry Bridge Auto Compiler"
    )

    parser.add_argument(
        "--board",
        choices=board.keys(),
        required=True,
        help="Arduino board type"
    )

    parser.add_argument(
        "--port",
        help="Arduino USB serial port"
    )

    parser.add_argument(
        "--compile-only",
        action="store_true",
        help="Compile without uploading"
    )

    args = parser.parse_args()
    cli = check_cli()
    selected_board = board[args.board]
    compile_firmware(cli, selected_board)

    if args.compile_only:

        print("\nCompile-only completed.")

        return

    print("\nDetecting Arduino...")
    port = select_port(args.port)

    print("Arduino detected:", port)

    upload_firmware(
        cli,
        selected_board,
        port
    )

if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        print("\nCancelled by user.")

        sys.exit(130)

    except subprocess.CalledProcessError as e:

        print("\nCompile or upload failed!")

        print("Exit code:", e.returncode)

        sys.exit(e.returncode)
