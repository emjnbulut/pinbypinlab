// ESP32 From Zero, the full course - chapter 8: the knob sets the brightness
// RGB LED on 25 / 26 / 27, button on 19, potentiometer: middle leg -> GPIO 34, outer legs -> 3V3 and GND

const int RED_PIN = 25;
const int GREEN_PIN = 26;
const int BLUE_PIN = 27;
const int BUTTON_PIN = 19;
const int POT_PIN = 34;

int red = 255, green = 120, blue = 20;   // the chosen color: warm white
int brightness = 0;                      // 0 .. 255, from the knob
bool lit = true;

int lastButton = HIGH;
unsigned long lastChange = 0;
unsigned long lastKnob = 0;

void showLight() {                       // the only place that touches the LED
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

  int b = digitalRead(BUTTON_PIN);                  // the button: light on or off
  if (b != lastButton && now - lastChange >= 50) {
    lastChange = now;
    lastButton = b;
    if (b == LOW) lit = !lit;
  }

  if (now - lastKnob >= 20) {                       // the knob, 50 times a second
    lastKnob = now;
    int value = analogRead(POT_PIN);                // 0 .. 4095
    brightness = map(value, 0, 4095, 0, 255);
    Serial.print("knob:");
    Serial.print(value);
    Serial.print(",brightness:");
    Serial.println(brightness);
  }

  showLight();
}
