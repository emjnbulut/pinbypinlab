// ESP32 From Zero, the full course - chapter 6: two jobs at once, nothing waits
// LED on GPIO 23, button between GPIO 19 and GND
// The LED blinks by itself. A press stops the blinking or starts it again, at once.

const int LED_PIN = 23;
const int BUTTON_PIN = 19;

bool blinking = true;
bool lit = false;
unsigned long lastBlink = 0;          // when the LED changed the last time (ms)

int lastButton = HIGH;
unsigned long lastChange = 0;         // when the button changed the last time (ms)

void setup() {
  pinMode(LED_PIN, OUTPUT);
  pinMode(BUTTON_PIN, INPUT_PULLUP);
}

void loop() {
  unsigned long now = millis();       // milliseconds since the board started

  int b = digitalRead(BUTTON_PIN);    // job 1: the button
  if (b != lastButton && now - lastChange >= 50) {
    lastChange = now;
    lastButton = b;
    if (b == LOW) blinking = !blinking;
  }

  if (blinking && now - lastBlink >= 500) {   // job 2: the light
    lastBlink = now;
    lit = !lit;
    digitalWrite(LED_PIN, lit);
  }
}
