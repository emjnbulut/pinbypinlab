// ESP32 From Zero, the full course - chapter 11: light only when somebody moves
// new: PIR motion sensor OUT -> 33, VCC -> 5V (VIN), GND -> GND
// as before: RGB LED on 25 / 26 / 27, button on 19, knob on 34, OLED on 21 / 22, buzzer on 32
// Library: Adafruit SSD1306 (the Library Manager installs Adafruit GFX and Adafruit BusIO with it)

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const int RED_PIN = 25;
const int GREEN_PIN = 26;
const int BLUE_PIN = 27;
const int BUTTON_PIN = 19;
const int POT_PIN = 34;
const int BUZZER_PIN = 32;
const int PIR_PIN = 33;

const unsigned long WARMUP_MS = 30000;         // the PIR is not reliable right after power-on
const unsigned long STAY_ON_MS = 20000;        // how long the light stays after the last motion

const int OFF = 0;
const int ON = 1;
const int AUTO = 2;
const char* MODE_NAMES[] = {"OFF", "ON", "AUTO"};

Adafruit_SSD1306 screen(128, 64, &Wire, -1);   // 128 x 64 pixels, on the I2C wires

int mode = ON;
int red = 255, green = 120, blue = 20;
int brightness = 0;
bool lit = false;
unsigned long lastMotion = 0;                  // when the PIR said yes the last time (ms)
bool motionSeen = false;                       // has it said yes since AUTO started?

int lastButton = HIGH;
unsigned long lastChange = 0;
unsigned long lastKnob = 0;
unsigned long lastDraw = 0;

void setMode(int newMode) {
  mode = newMode;
  motionSeen = false;                          // AUTO starts dark and waits for somebody
  tone(BUZZER_PIN, 1200 + 400 * mode, 80);     // a short beep, higher for each mode
}

void showLight() {
  int level = lit ? brightness : 0;
  analogWrite(RED_PIN, red * level / 255);
  analogWrite(GREEN_PIN, green * level / 255);
  analogWrite(BLUE_PIN, blue * level / 255);
}

void drawScreen() {
  screen.clearDisplay();
  screen.setTextColor(SSD1306_WHITE);
  screen.setTextSize(3);
  screen.setCursor(0, 4);
  screen.print(MODE_NAMES[mode]);
  screen.setTextSize(1);
  screen.setCursor(0, 40);
  screen.print(lit ? "light on" : "light off");
  screen.drawRect(0, 54, 128, 10, SSD1306_WHITE);
  screen.fillRect(0, 54, map(brightness, 0, 255, 0, 128), 10, SSD1306_WHITE);
  screen.display();                            // nothing appears before this line
}

void setup() {
  pinMode(BUTTON_PIN, INPUT_PULLUP);
  pinMode(PIR_PIN, INPUT);
  screen.begin(SSD1306_SWITCHCAPVCC, 0x3C);
}

void loop() {
  unsigned long now = millis();

  int b = digitalRead(BUTTON_PIN);                  // 1. the button
  if (b != lastButton && now - lastChange >= 50) {
    lastChange = now;
    lastButton = b;
    if (b == LOW) setMode(mode == AUTO ? OFF : mode + 1);
  }

  if (now - lastKnob >= 20) {                       // 2. the knob
    lastKnob = now;
    brightness = map(analogRead(POT_PIN), 0, 4095, 0, 255);
  }

  if (now >= WARMUP_MS && digitalRead(PIR_PIN) == HIGH) {   // 3. the motion sensor
    lastMotion = now;
    motionSeen = true;
  }

  if (mode == ON) lit = true;                       // 4. decide
  else if (mode == AUTO) lit = motionSeen && now - lastMotion < STAY_ON_MS;
  else lit = false;

  showLight();                                      // 5. show it
  if (now - lastDraw >= 200) {                      // the screen, 5 times a second
    lastDraw = now;
    drawScreen();
  }
}
