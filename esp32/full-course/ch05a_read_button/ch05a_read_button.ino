// ESP32 From Zero, the full course - chapter 5, first step: read the button
// LED on GPIO 23 (chapter 4), button between GPIO 19 and GND
// The light is on only while the button is held down.

const int LED_PIN = 23;
const int BUTTON_PIN = 19;

void setup() {
  pinMode(LED_PIN, OUTPUT);
  pinMode(BUTTON_PIN, INPUT_PULLUP);  // a resistor inside the chip holds the pin at 3.3 V
}

void loop() {
  if (digitalRead(BUTTON_PIN) == LOW) {   // pressed: the pin is joined to GND
    digitalWrite(LED_PIN, HIGH);
  } else {
    digitalWrite(LED_PIN, LOW);
  }
}
