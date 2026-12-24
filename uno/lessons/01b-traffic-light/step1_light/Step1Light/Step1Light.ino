// Arduino Made Simple: traffic light, step 1. Three LEDs take turns, forever.
// Each LED: pin -> 220 ohm resistor -> long leg, short leg -> GND.

const int RED_PIN = 2;
const int YELLOW_PIN = 3;
const int GREEN_PIN = 4;

void setup() {
  pinMode(RED_PIN, OUTPUT);
  pinMode(YELLOW_PIN, OUTPUT);
  pinMode(GREEN_PIN, OUTPUT);
}

void loop() {
  digitalWrite(GREEN_PIN, HIGH);
  delay(3000);
  digitalWrite(GREEN_PIN, LOW);

  digitalWrite(YELLOW_PIN, HIGH);
  delay(1000);
  digitalWrite(YELLOW_PIN, LOW);

  digitalWrite(RED_PIN, HIGH);
  delay(3000);
  digitalWrite(RED_PIN, LOW);
}
