#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64

Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, -1);

const int GAS_PIN = A0;
const int DUST_PIN = A1;
const int DUST_LED_PIN = 2;

const unsigned long LOG_INTERVAL_MS = 5000;
unsigned long lastLog = 0;

int readDustRaw() {
  // GP2Y1010AU0F-style optical dust sensor pulse timing.
  digitalWrite(DUST_LED_PIN, LOW);
  delayMicroseconds(280);

  int raw = analogRead(DUST_PIN);

  delayMicroseconds(40);
  digitalWrite(DUST_LED_PIN, HIGH);
  delayMicroseconds(9680);

  return raw;
}

void setup() {
  Serial.begin(9600);

  pinMode(DUST_LED_PIN, OUTPUT);
  digitalWrite(DUST_LED_PIN, HIGH);

  if (!display.begin(SSD1306_SWITCHCAPVCC, 0x3C)) {
    while (true) {}
  }

  display.clearDisplay();
  display.setTextColor(SSD1306_WHITE);

  Serial.println("millis,gas_raw,dust_raw,dust_voltage");
}

void loop() {
  int gasRaw = analogRead(GAS_PIN);
  int dustRaw = readDustRaw();
  float dustVoltage = dustRaw * (5.0 / 1023.0);

  display.clearDisplay();
  display.setTextSize(1);

  display.setCursor(20, 2);
  display.println("AIR MONITOR");

  display.setCursor(5, 22);
  display.print("Gas: ");
  display.println(gasRaw);

  display.setCursor(5, 38);
  display.print("Dust: ");
  display.println(dustRaw);

  display.setCursor(5, 52);
  display.print("V: ");
  display.print(dustVoltage, 3);

  display.display();

  if (millis() - lastLog >= LOG_INTERVAL_MS) {
    lastLog = millis();

    Serial.print(millis());
    Serial.print(",");
    Serial.print(gasRaw);
    Serial.print(",");
    Serial.print(dustRaw);
    Serial.print(",");
    Serial.println(dustVoltage, 3);
  }
}
