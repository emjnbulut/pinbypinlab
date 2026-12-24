// Arduino Made Simple: a crossing with a button.
// Cars have green until someone presses. Then yellow, red with a "walk" beep, and back to green.

const int RED_PIN = 2;
const int YELLOW_PIN = 3;
const int GREEN_PIN = 4;
const int BUTTON_PIN = 7;    // other side of the button goes to GND
const int BUZZER_PIN = 8;    // passive buzzer

void setup() {
  pinMode(RED_PIN, OUTPUT);
  pinMode(YELLOW_PIN, OUTPUT);
  pinMode(GREEN_PIN, OUTPUT);
  pinMode(BUTTON_PIN, INPUT_PULLUP);   // reads HIGH until the button connects it to GND
  digitalWrite(GREEN_PIN, HIGH);
}

void loop() {
  // No delay out here: the button is checked again and again, all the time.
  if (digitalRead(BUTTON_PIN) == LOW) {
    digitalWrite(GREEN_PIN, LOW);
    digitalWrite(YELLOW_PIN, HIGH);
    delay(2000);
    digitalWrite(YELLOW_PIN, LOW);

    digitalWrite(RED_PIN, HIGH);
    tone(BUZZER_PIN, 1000, 200);       // high beep: walk
    delay(5000);
    tone(BUZZER_PIN, 500, 400);        // low beep: stop walking
    delay(1000);
    digitalWrite(RED_PIN, LOW);

    digitalWrite(GREEN_PIN, HIGH);
  }
}
