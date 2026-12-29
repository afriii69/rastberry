#include <Wire.h>
#include <SPI.h>
#include <Servo.h>
#include <SoftwareSerial.h>
#include <EEPROM.h>

#define BAUDRATE 115200
#define MAX_LINE 180

String lineBuffer;
Servo servo1;
SoftwareSerial *softUART = nullptr;

uint32_t spiSpeed = 1000000;
uint8_t spiMode = 0;

String field(String s, int index) {
  int start = 0;

  for (int i = 0; i < index; i++) {
    int pos = s.indexOf(',', start);
    if (pos < 0) return "";
    start = pos + 1;
  }

  int end = s.indexOf(',', start);
  if (end < 0) end = s.length();

  return s.substring(start, end);
}

void ok() {
  Serial.println("OK");
}

void error(const char *msg) {
  Serial.print("ERR,");
  Serial.println(msg);
}

int hexValue(char c) {
  if (c >= '0' && c <= '9') return c - '0';
  if (c >= 'A' && c <= 'F') return c - 'A' + 10;
  if (c >= 'a' && c <= 'f') return c - 'a' + 10;
  return -1;
}

bool decodeHex(String hex, uint8_t *data, int &length) {
  if (hex.length() % 2 || hex.length() / 2 > 64) return false;

  length = hex.length() / 2;

  for (int i = 0; i < length; i++) {
    int hi = hexValue(hex[i * 2]);
    int lo = hexValue(hex[i * 2 + 1]);

    if (hi < 0 || lo < 0) return false;

    data[i] = (hi << 4) | lo;
  }

  return true;
}

String encodeHex(uint8_t *data, int length) {
  const char digits[] = "0123456789ABCDEF";
  String result;

  for (int i = 0; i < length; i++) {
    result += digits[data[i] >> 4];
    result += digits[data[i] & 15];
  }

  return result;
}

bool validDigitalPin(int pin) {
  return pin >= 2 && pin <= 13;
}

bool validAnalogPin(int pin) {
  return pin >= 14 && pin <= 19;
}

void processCommand(String cmd) {
  cmd.trim();

  String action = field(cmd, 0);

  if (action == "HELLO") {
    Serial.println("Rastberry,1.0,ATMEGA328P");
  }

  else if (action == "MODE") {
    int pin = field(cmd, 1).toInt();
    String mode = field(cmd, 2);

    if (!validDigitalPin(pin)) {
      error("PIN");
      return;
    }

    if (mode == "OUT") pinMode(pin, OUTPUT);
    else if (mode == "IN") pinMode(pin, INPUT);
    else if (mode == "PULLUP") pinMode(pin, INPUT_PULLUP);
    else {
      error("MODE");
      return;
    }

    ok();
  }

  else if (action == "WRITE") {
    int pin = field(cmd, 1).toInt();
    int value = field(cmd, 2).toInt();

    if (!validDigitalPin(pin) || (value != 0 && value != 1)) {
      error("ARG");
      return;
    }

    digitalWrite(pin, value);
    ok();
  }

  else if (action == "READ") {
    int pin = field(cmd, 1).toInt();

    if (!validDigitalPin(pin)) {
      error("PIN");
      return;
    }

    Serial.println(digitalRead(pin));
  }

  else if (action == "AREAD") {
    int pin = field(cmd, 1).toInt();

    if (!validAnalogPin(pin)) {
      error("ADC_PIN");
      return;
    }

    Serial.println(analogRead(pin - 14));
  }

  else if (action == "PWM") {
    int pin = field(cmd, 1).toInt();
    int value = field(cmd, 2).toInt();

    if (!(pin == 3 || pin == 5 || pin == 6 ||
          pin == 9 || pin == 10 || pin == 11)) {
      error("PWM_PIN");
      return;
    }

    if (value < 0 || value > 255) {
      error("PWM_VALUE");
      return;
    }

    analogWrite(pin, value);
    ok();
  }

  else if (action == "I2C_BEGIN") {
    Wire.begin();
    Wire.setClock(field(cmd, 1).toInt());
    ok();
  }

  else if (action == "I2C_SCAN") {
    Serial.print("DATA");

    for (uint8_t addr = 1; addr < 127; addr++) {
      Wire.beginTransmission(addr);

      if (Wire.endTransmission() == 0) {
        Serial.print(",");
        Serial.print(addr, HEX);
      }
    }

    Serial.println();
  }

  else if (action == "I2C_WRITE") {
    int addr = field(cmd, 1).toInt();
    String hex = field(cmd, 2);

    uint8_t data[64];
    int len;

    if (addr < 1 || addr > 126 ||
        !decodeHex(hex, data, len)) {
      error("I2C_ARG");
      return;
    }

    Wire.beginTransmission(addr);

    for (int i = 0; i < len; i++) {
      Wire.write(data[i]);
    }

    uint8_t result = Wire.endTransmission();

    if (result == 0) ok();
    else error("I2C_WRITE");
  }

  else if (action == "I2C_READ") {
    int addr = field(cmd, 1).toInt();
    int count = field(cmd, 2).toInt();

    if (addr < 1 || addr > 126 || count < 1 || count > 32) {
      error("I2C_ARG");
      return;
    }

    int received = Wire.requestFrom((uint8_t)addr, (uint8_t)count);

    uint8_t data[32];

    for (int i = 0; i < received; i++) {
      data[i] = Wire.read();
    }

    Serial.print("DATA,");
    Serial.println(encodeHex(data, received));
  }

  else if (action == "SPI_BEGIN") {
    spiSpeed = field(cmd, 1).toInt();
    spiMode = field(cmd, 2).toInt();

    if (spiSpeed < 1000 || spiMode < 0 || spiMode > 3) {
      error("SPI_ARG");
      return;
    }

    SPI.begin();
    ok();
  }

  else if (action == "SPI_XFER") {
    uint8_t data[64];
    int len;

    if (!decodeHex(field(cmd, 1), data, len)) {
      error("SPI_DATA");
      return;
    }

    SPI.beginTransaction(
      SPISettings(spiSpeed, MSBFIRST, spiMode)
    );

    digitalWrite(10, LOW);

    for (int i = 0; i < len; i++) {
      data[i] = SPI.transfer(data[i]);
    }

    digitalWrite(10, HIGH);
    SPI.endTransaction();

    Serial.print("DATA,");
    Serial.println(encodeHex(data, len));
  }

  else if (action == "SERVO_ATTACH") {
    int pin = field(cmd, 1).toInt();

    if (!validDigitalPin(pin)) {
      error("PIN");
      return;
    }

    servo1.attach(pin);
    ok();
  }

  else if (action == "SERVO_WRITE") {
    int angle = field(cmd, 1).toInt();

    if (angle < 0 || angle > 180) {
      error("SERVO_ANGLE");
      return;
    }

    servo1.write(angle);
    ok();
  }

  else if (action == "UART_BEGIN") {
    int baud = field(cmd, 1).toInt();
    int rx = field(cmd, 2).toInt();
    int tx = field(cmd, 3).toInt();

    if (baud < 300 || !validDigitalPin(rx) ||
        !validDigitalPin(tx) || rx == tx) {
      error("UART_ARG");
      return;
    }

    if (softUART != nullptr) {
      delete softUART;
      softUART = nullptr;
    }

    softUART = new SoftwareSerial(rx, tx);
    softUART->begin(baud);
    ok();
  }

  else if (action == "UART_WRITE") {
    if (!softUART) {
      error("UART_NOT_INIT");
      return;
    }

    String data = field(cmd, 1);
    uint8_t bytes[64];
    int len;

    if (!decodeHex(data, bytes, len)) {
      error("UART_DATA");
      return;
    }

    softUART->write(bytes, len);
    ok();
  }

  else if (action == "EEPROM_READ") {
    int addr = field(cmd, 1).toInt();

    if (addr < 0 || addr >= EEPROM.length()) {
      error("EEPROM_ADDR");
      return;
    }

    Serial.println(EEPROM.read(addr));
  }

  else if (action == "EEPROM_WRITE") {
    int addr = field(cmd, 1).toInt();
    int value = field(cmd, 2).toInt();

    if (addr < 0 || addr >= EEPROM.length() ||
        value < 0 || value > 255) {
      error("EEPROM_ARG");
      return;
    }

    EEPROM.update(addr, value);
    ok();
  }

  else {
    error("UNKNOWN_COMMAND");
  }
}

void setup() {
  Serial.begin(BAUDRATE);
  Wire.begin();
  SPI.begin();

  pinMode(10, OUTPUT);
  digitalWrite(10, HIGH);

  lineBuffer.reserve(MAX_LINE);

  delay(300);
  Serial.println("READY");
}

void loop() {
  while (Serial.available()) {
    char c = Serial.read();

    if (c == '\n') {
      processCommand(lineBuffer);
      lineBuffer = "";
    }
    else if (c != '\r' && lineBuffer.length() < MAX_LINE) {
      lineBuffer += c;
    }
    else if (lineBuffer.length() >= MAX_LINE) {
      lineBuffer = "";
      error("LINE_TOO_LONG");
    }
  }
}
