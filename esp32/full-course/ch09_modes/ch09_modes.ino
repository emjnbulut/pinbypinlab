// ESP32 From Zero, the full course - chapter 9: one variable decides what the lamp does
// RGB LED on 25 / 26 / 27, button on 19, knob on 34
// The button walks through the modes: OFF -> ON -> AUTO -> OFF.
// AUTO for now: the light stays on for 20 seconds, then goes out by itself. Chapter 11 adds the motion sensor.

const int RED_PIN = 25;
const int GREEN_PIN = 26;
const int BLUE_PIN = 27;
const int BUTTON_PIN = 19;
const int POT_PIN = 34;

const unsigned long STAY_ON_MS = 20000;

const int OFF = 0;
const int ON = 1;
const int AUTO = 2;

int mode = ON;
int red = 255, green = 120, blue = 20;
int brightness = 0;
bool lit = false;
unsigned long autoStart = 0;             // when AUTO began (ms)

int lastButton = HIGH;
unsigned long lastChange = 0;
unsigned long lastKnob = 0;

void setMode(int newMode) {
  mode = newMode;
  autoStart = millis();
  Serial.print("mode ");
  Serial.println(mode);
}

void showLight() {
  int level = lit ? brightness : 0;
  analogWrite(RED_PIN, red * level / 255);
  analogWrite(GREEN_PIN, green * level / 255);
  analogWrite(BLUE_PIN, blue * level / 255);
}

void setup() {
  Serial.begin(115200);
  pinMode(BUTTON_PIN, INPUT_PULLUP);
}

void loop() {
  unsigned long now = millis();

  int b = digitalRead(BUTTON_PIN);                  // 1. the button: next mode
  if (b != lastButton && now - lastChange >= 50) {
    lastChange = now;
    lastButton = b;
    if (b == LOW) setMode(mode == AUTO ? OFF : mode + 1);
  }

  if (now - lastKnob >= 20) {                       // 2. the knob
    lastKnob = now;
    brightness = map(analogRead(POT_PIN), 0, 4095, 0, 255);
  }

  if (mode == ON) lit = true;                       // 3. decide: light or no light?
  else if (mode == AUTO) lit = millis() - autoStart < STAY_ON_MS;
  else lit = false;

  showLight();                                      // 4. show it
}
