// ESP32 From Zero, the full course - chapter 5, second step: one press on, one press off
// LED on GPIO 23, button between GPIO 19 and GND

const int LED_PIN = 23;
const int BUTTON_PIN = 19;

bool lit = false;                     // is the lamp on right now?
int lastButton = HIGH;                // what we read the last time

void setup() {
  pinMode(LED_PIN, OUTPUT);
  pinMode(BUTTON_PIN, INPUT_PULLUP);
}

void loop() {
  int b = digitalRead(BUTTON_PIN);
  if (b != lastButton) {              // something changed
    lastButton = b;
    if (b == LOW) {                   // ...and it is a press, not a release
      lit = !lit;
      digitalWrite(LED_PIN, lit);
    }
    delay(50);                        // let the contacts stop bouncing
  }
}
