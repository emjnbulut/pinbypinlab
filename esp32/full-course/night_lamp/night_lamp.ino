// ESP32 From Zero, the full course: the finished night lamp
// RGB LED      red 25, green 26, blue 27 (220 ohm each), longest leg -> GND
// button       GPIO 19 <-> GND (internal pull-up)
// knob (pot)   middle leg -> GPIO 34, outer legs -> 3V3 and GND
// OLED screen  SDA -> 21, SCL -> 22, VCC -> 3V3, GND -> GND (SSD1306, address 0x3C)
// buzzer       passive, + -> GPIO 32, - -> GND
// PIR sensor   OUT -> GPIO 33, VCC -> 5V (VIN), GND -> GND
// Libraries: Adafruit SSD1306 (installs Adafruit GFX with it). WiFi and WebServer come with the board package.
//
// The button changes the mode: OFF -> ON -> AUTO (light only when somebody moves).
// The knob sets the brightness. A phone on the lamp's own Wi-Fi sets the color and the mode.

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <WiFi.h>
#include <WebServer.h>

const int RED_PIN = 25;
const int GREEN_PIN = 26;
const int BLUE_PIN = 27;
const int BUTTON_PIN = 19;
const int POT_PIN = 34;
const int BUZZER_PIN = 32;
const int PIR_PIN = 33;

const char* WIFI_NAME = "NightLamp";
const char* WIFI_PASSWORD = "esp32lab";      // at least 8 characters

const unsigned long WARMUP_MS = 30000;       // the PIR is not reliable right after power-on
const unsigned long STAY_ON_MS = 20000;      // AUTO: how long the light stays after the last motion

const int OFF = 0;
const int ON = 1;
const int AUTO = 2;
const char* MODE_NAMES[] = {"OFF", "ON", "AUTO"};

Adafruit_SSD1306 screen(128, 64, &Wire, -1);
WebServer server(80);

int mode = ON;
int red = 255, green = 120, blue = 20;       // the chosen color: warm white
int brightness = 0;                          // 0 .. 255, from the knob
bool lit = false;                            // is the lamp giving light right now?

unsigned long lastMotion = 0;
bool motionSeen = false;                     // has the PIR said yes since AUTO started?
int lastButton = HIGH;
unsigned long lastChange = 0;
unsigned long lastKnob = 0;
unsigned long lastDraw = 0;

const char PAGE[] PROGMEM = R"HTML(
<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Night lamp</title><style>
body{font-family:sans-serif;background:#0b1220;color:#fff;text-align:center;margin:0;padding:24px}
a{display:block;margin:12px auto;max-width:320px;padding:20px;border-radius:18px;font-size:24px;
  font-weight:bold;color:#fff;text-decoration:none}
</style></head><body><h1>Night lamp</h1><p>mode: %MODE%</p>
<a href="/color?c=warm" style="background:#f59e0b">WARM</a>
<a href="/color?c=red" style="background:#e5484d">RED</a>
<a href="/color?c=blue" style="background:#3b82f6">BLUE</a>
<a href="/mode?m=1" style="background:#2fbf71">ON</a>
<a href="/mode?m=2" style="background:#0f766e">AUTO</a>
<a href="/mode?m=0" style="background:#334155">OFF</a>
</body></html>
)HTML";

void setMode(int newMode) {
  mode = newMode;
  motionSeen = false;                        // AUTO starts dark and waits for somebody
  tone(BUZZER_PIN, 1200 + 400 * mode, 80);   // a short beep, higher for each mode
}

void showLight() {                           // the only place that touches the LED
  int level = lit ? brightness : 0;
  analogWrite(RED_PIN, red * level / 255);
  analogWrite(GREEN_PIN, green * level / 255);
  analogWrite(BLUE_PIN, blue * level / 255);
}

void drawScreen() {
  screen.clearDisplay();
  screen.setTextColor(SSD1306_WHITE);
  screen.setTextSize(3);
  screen.setCursor(0, 4);
  screen.print(MODE_NAMES[mode]);
  screen.setTextSize(1);
  screen.setCursor(0, 40);
  screen.print(lit ? "light on" : "light off");
  screen.drawRect(0, 54, 128, 10, SSD1306_WHITE);
  screen.fillRect(0, 54, map(brightness, 0, 255, 0, 128), 10, SSD1306_WHITE);
  screen.display();
}

void sendPage() {
  String page = PAGE;
  page.replace("%MODE%", MODE_NAMES[mode]);
  server.send(200, "text/html", page);
}

void handleColor() {
  String c = server.arg("c");
  if (c == "warm") { red = 255; green = 120; blue = 20; }
  else if (c == "red") { red = 255; green = 0; blue = 0; }
  else if (c == "blue") { red = 0; green = 0; blue = 255; }
  sendPage();
}

void handleMode() {
  int m = server.arg("m").toInt();
  if (m >= OFF && m <= AUTO) setMode(m);
  sendPage();
}

void setup() {
  Serial.begin(115200);
  pinMode(BUTTON_PIN, INPUT_PULLUP);
  pinMode(PIR_PIN, INPUT);
  screen.begin(SSD1306_SWITCHCAPVCC, 0x3C);

  WiFi.softAP(WIFI_NAME, WIFI_PASSWORD);
  Serial.print("open http://");
  Serial.println(WiFi.softAPIP());
  server.on("/", sendPage);
  server.on("/color", handleColor);
  server.on("/mode", handleMode);
  server.begin();
}

void loop() {
  unsigned long now = millis();

  server.handleClient();                                    // 1. the phone

  int b = digitalRead(BUTTON_PIN);                          // 2. the button
  if (b != lastButton && now - lastChange >= 50) {
    lastChange = now;
    lastButton = b;
    if (b == LOW) setMode(mode == AUTO ? OFF : mode + 1);
  }

  if (now - lastKnob >= 20) {                               // 3. the knob, 50 times a second
    lastKnob = now;
    brightness = map(analogRead(POT_PIN), 0, 4095, 0, 255);
  }

  if (now >= WARMUP_MS && digitalRead(PIR_PIN) == HIGH) {   // 4. the motion sensor
    lastMotion = now;
    motionSeen = true;
  }

  if (mode == ON) lit = true;                               // 5. decide: light or no light?
  else if (mode == AUTO) lit = motionSeen && now - lastMotion < STAY_ON_MS;
  else lit = false;

  showLight();                                              // 6. show it
  if (now - lastDraw >= 200) {
    lastDraw = now;
    drawScreen();
  }
}
