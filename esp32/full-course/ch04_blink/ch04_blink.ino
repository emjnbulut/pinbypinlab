// ESP32 From Zero, the full course - chapter 4: the first light
// GPIO 23 -> 220 ohm -> LED long leg, LED short leg -> GND

const int LED_PIN = 23;

void setup() {
  pinMode(LED_PIN, OUTPUT);           // our code sets this pin's voltage
}

void loop() {
  digitalWrite(LED_PIN, HIGH);        // 3.3 V: current flows, the LED is on
  delay(500);
  digitalWrite(LED_PIN, LOW);         // 0 V: no current, the LED is off
  delay(500);
}
