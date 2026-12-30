# ESP32 Full Course for Beginners: the night lamp

The sketches of the full course video, in the order they appear. **[Watch the course](https://youtu.be/rY9OcYdIJ80)**
(1 h 22 min, English and Turkish).

> The sketches compile for `esp32:esp32` 3.3.12. The video is a simulation: they have not been tested on a real board yet.

| Chapter | Sketch |
|---|---|
| Set up your computer | [ch02_hello](ch02_hello) |
| How code runs | [ch03_language](ch03_language) |
| Current, resistor, first light | [ch04_blink](ch04_blink) |
| The button | [ch05a_read_button](ch05a_read_button), [ch05b_light_switch](ch05b_light_switch) |
| Two jobs, no waiting | [ch06_two_jobs](ch06_two_jobs) |
| Brightness and color | [ch07a_brightness](ch07a_brightness), [ch07b_colors](ch07b_colors) |
| The knob | [ch08_knob](ch08_knob) |
| Modes | [ch09_modes](ch09_modes) |
| A screen and a beep | [ch10_screen_sound](ch10_screen_sound) |
| Light when somebody moves | [ch11_motion](ch11_motion) |
| The lamp on your phone, the whole code | [night_lamp](night_lamp) |

**Parts:** ESP32 dev board, USB data cable, two breadboards, jumper wires, LED, RGB LED (common cathode), 220 ohm resistors,
push button, 10k potentiometer, passive buzzer, 0.96" SSD1306 OLED (I2C), HC-SR501 PIR sensor. The wiring is at the top of each sketch.

**Library** (from `ch10_screen_sound` on): Adafruit SSD1306, which installs Adafruit GFX with it.

Code: MIT (see [LICENSING.md](../../LICENSING.md)).
