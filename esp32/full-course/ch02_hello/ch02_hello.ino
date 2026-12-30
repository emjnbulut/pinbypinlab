// ESP32 From Zero, the full course - chapter 2: the first program
// No parts, only the board and the USB cable. Serial Monitor at 115200.

void setup() {
  Serial.begin(115200);               // open the text line to the computer
  delay(1000);                        // give the Serial Monitor a moment
  Serial.println("Hello, ESP32!");
}

void loop() {
}
