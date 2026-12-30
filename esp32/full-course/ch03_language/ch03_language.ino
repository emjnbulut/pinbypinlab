// ESP32 From Zero, the full course - chapter 3: how code runs
// Still no parts: the lamp exists only as a number in the Serial Monitor (115200).
// Every second the brightness grows by 60. Past the top value it starts again from 0.

int brightness = 0;                   // the lamp's brightness, 0 .. 255

void setup() {
  Serial.begin(115200);
}

void loop() {
  showLight(brightness);

  brightness = brightness + 60;
  if (brightness > 255) {
    brightness = 0;
  }
  delay(1000);
}

void showLight(int level) {           // our own function: prints one line about the light
  Serial.print("light: ");
  Serial.print(level);
  if (level == 0) {
    Serial.println("  off");
  } else {
    Serial.println("  on");
  }
}
