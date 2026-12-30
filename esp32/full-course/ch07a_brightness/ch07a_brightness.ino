// ESP32 From Zero, the full course - chapter 7, first step: brightness with PWM
// The red leg of the RGB LED on GPIO 25 (220 ohm), longest leg -> GND
// The light grows and fades, one small step every 8 ms.

const int RED_PIN = 25;

int level = 0;                        // 0 = off, 255 = full
int change = 1;                       // +1 = brighter, -1 = darker
unsigned long lastStep = 0;

void setup() {
}

void loop() {
  unsigned long now = millis();
  if (now - lastStep >= 8) {
    lastStep = now;
    level = level + change;
    if (level == 255) change = -1;
    if (level == 0) change = 1;
    analogWrite(RED_PIN, level);
  }
}
