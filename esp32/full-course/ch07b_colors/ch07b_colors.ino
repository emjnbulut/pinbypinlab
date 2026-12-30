// ESP32 From Zero, the full course - chapter 7, second step: mixing colors with our own function
// RGB LED (common cathode): red 25, green 26, blue 27, each through 220 ohm, longest leg -> GND
// button between GPIO 19 and GND: every press shows the next color

const int RED_PIN = 25;
const int GREEN_PIN = 26;
const int BLUE_PIN = 27;
const int BUTTON_PIN = 19;

int color = 0;                        // 0 warm, 1 red, 2 blue
int lastButton = HIGH;
unsigned long lastChange = 0;

void setColor(int r, int g, int b) {  // one line sets all three legs
  analogWrite(RED_PIN, r);
  analogWrite(GREEN_PIN, g);
  analogWrite(BLUE_PIN, b);
}

void setup() {
  pinMode(BUTTON_PIN, INPUT_PULLUP);
  setColor(255, 120, 20);
}

void loop() {
  unsigned long now = millis();
  int b = digitalRead(BUTTON_PIN);
  if (b != lastButton && now - lastChange >= 50) {
    lastChange = now;
    lastButton = b;
    if (b == LOW) {
      color = color + 1;
      if (color > 2) color = 0;
      if (color == 0) setColor(255, 120, 20);     // warm white
      else if (color == 1) setColor(255, 0, 0);   // red
      else setColor(0, 0, 255);                   // blue
    }
  }
}
