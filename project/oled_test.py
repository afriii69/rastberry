from rastberrylib import Bridge, I2C
from datlib.ssd1306 import (
    SSD1306_128_64,
    U8G2_DRAW_MODE_XOR,
)
import time
import math

bridge = Bridge("/dev/ttyUSB0")
i2c = I2C(bridge, speed=800000)

disp = SSD1306_128_64(i2c)

time.sleep(0.2)
disp.begin()

WIDTH = disp.getwidth()
HEIGHT = disp.getheight()
delayit = 0.1

disp.setDrawColor(1)
disp.setDrawMode(0)
disp.setRotation(0)
disp.setOrigin(0, 0)

def show():
    disp.display()

def clear():
    disp.clear()
    disp.setDrawColor(1)
    disp.setDrawMode(0)

def title(text):
    clear()
    disp.setFont("5x7")
    disp.drawStr(0, 0, text)
    disp.drawLine(0, 9, 127, 9)


def test_text():
    title("TEST 01 - TEXT")

    disp.setFont("8x16")
    disp.drawStr(0, 14, "HELLO!")
    disp.drawStr(0, 32, "SSD1306")

    disp.setFont("5x7")
    disp.drawStr(0, 54, "U8G2 GRAPHICS")

    show()
    time.sleep(delayit)



def test_lines():
    title("TEST 02 - LINES")

    for i in range(0, 128, 8):
        disp.drawLine(64, 10, i, 63)

    show()
    time.sleep(delayit)


def test_rectangles():
    title("TEST 03 - RECTANGLES")

    for i in range(0, 25, 5):
        disp.drawRect(
            64 - i,
            36 - i,
            2 * i + 1,
            2 * i + 1
        )

    disp.drawBox(5, 15, 15, 15)
    disp.drawBox(108, 15, 15, 15)

    show()
    time.sleep(delayit)



def test_circles():
    title("TEST 04 - CIRCLES")

    disp.drawCircle(32, 37, 8)
    disp.drawCircle(32, 37, 16)
    disp.drawCircle(32, 37, 24)

    disp.drawDisc(96, 37, 20)

    show()
    time.sleep(delayit)


def test_ellipse():
    title("TEST 05 - ELLIPSE")

    disp.drawEllipse(64, 37, 45, 20)
    disp.drawEllipse(64, 37, 30, 12)
    disp.drawEllipse(64, 37, 15, 6)

    show()
    time.sleep(delayit)



def test_triangles():
    title("TEST 06 - TRIANGLES")

    disp.drawTriangle(
        64, 12,
        15, 60,
        113, 60
    )

    disp.drawTriangle(
        64, 25,
        40, 52,
        88, 52
    )

    show()
    time.sleep(delayit)



def test_xor():
    title("TEST 07 - XOR MODE")

    disp.drawRect(30, 18, 60, 40)

    disp.setDrawMode(U8G2_DRAW_MODE_XOR)

    for i in range(5, 50, 5):
        disp.drawCircle(64, 38, i)

    disp.setDrawMode(0)

    show()
    time.sleep(delayit)


def test_animation():
    for frame in range(40):
        clear()

        disp.setFont("5x7")
        disp.drawStr(0, 0, "TEST 08 - ANIMATION")

        x = 64 + int(35 * math.sin(frame * 0.2))
        y = 36 + int(15 * math.cos(frame * 0.2))

        disp.drawCircle(x, y, 8)
        disp.drawDisc(x, y, 3)

        disp.drawLine(0, 63, x, y)
        disp.drawLine(127, 63, x, y)

        show()


def test_scrolling():
    message = "HELLO CYZUU!!! "

    for x in range(WIDTH, -100, -3):
        clear()

        disp.setFont("8x16")
        disp.drawStr(x, 24, message)

        disp.setFont("5x7")
        disp.drawStr(0, 55, "SCROLLING TEXT")

        show()

def test_invert():
    title("TEST 10 - INVERT")
    disp.drawCircle(64, 36, 20)
    disp.drawDisc(64, 36, 8)

    show()
    time.sleep(delayit)


    disp.invert()
    show()
    time.sleep(delayit)


    disp.invert()
    show()
    time.sleep(delayit)


tests = [
    test_text,
    test_lines,
    test_rectangles,
    test_circles,
    test_ellipse,
    test_triangles,
    test_xor,
    test_animation,
    test_scrolling,
    test_invert,
]

try:
    print("OLED START")
    while True:
        for test in tests:
            test()

except KeyboardInterrupt:
    clear()
    show()
    print("OLED TEST STOPPED")

finally:
    bridge.close()
