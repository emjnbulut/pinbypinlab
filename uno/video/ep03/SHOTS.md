# Arduino Made Simple #3 — shot list (draft v1, 8 Dec 2026)

Set: same as Ep2 (navy grid mat, UNO R3 rotated 180° behind one half breadboard, studio light + lane light), built
from `uno/video/ep02/b3d/ep02_3d.py`. Parts: HC-SR04 at rows 45-48 letter a (same place, trig D9 / echo D10),
**no buzzer**, 2 LEDs via 220 Ω: red D2 (row 14), green D4 (row 30) (yellow row removed),
**SG90 servo** (detailed: blue case with mounting tabs, white horn, 3-wire ribbon brown/red/orange) standing
beside the lane right after the sensor, its horn carrying a **barrier arm** (white with red stripes, ~110 mm) that
lies across the lane at 0° and points up at 90°. Servo wires: brown → GND rail, red → 5V rail, orange → D6.
Toy car = Ep2 car. Behaviour = `uno/lessons/03-automatic-barrier/barrier/Barrier.ino` simulated:
measure every 65 ms; open when d < 15 cm; while open, keep open while d <= 20 cm; close 2 s after d > 20 cm;
arm ramps 1° / 10 ms (90° ≈ 0.9 s); LEDs green = open, red = closed. Distance = car front → sensor face
(the car drives *past* the sensor along the lane: once its front passes the sensor the reading is out of range).

Camera grammar (video/b3d/camgrammar.py, Emin 12-02): lock / push / truck / cut per shot; orbit only in the opener
(s03 cold_title) and the outro.

| Seg | Tag | Picture | Camera |
|---|---|---|---|
| s01 | b3d:cold_car | car rolls up to the closed barrier, red LED | low truck behind the car |
| s02 | b3d:cold_open | arm lifts smoothly (sim timing), LED red → green | lock on the arm, slight push |
| s03 | b3d:cold_title | wide hero of the whole build, car waiting | slow orbit / crane up |
| s04 | b3d:servo_intro | SG90 macro, tags BROWN GND / RED 5V / ORANGE SIGNAL hidden yet; horn turns to 90 on "goes there" | push-in |
| s05 | b3d:servo_door | arm goes to 90° and holds; a small "push" wobble that springs back | lock, side view |
| s06 | b3d:servo_pulse | glowing pulse train travels along the orange wire every 20 ms (slowed), pulse length 1 / 1.5 / 2 ms ↔ arm at 0 / 90 / 180 on the words "one", "one and a half", "two" | lock on servo + wire |
| s07 | mc:range | 2D: 180° arc, 0.1 s / 60° speed note | — |
| s08 | b3d:wire_servo | servo wires draw in, tags GND / 5V / PIN 6 | top-down 3/4 lock, cut to wire ends |
| s09 | b3d:wire_hc | sensor wires draw in, tags TRIG → 9, ECHO → 10 | truck along the sensor |
| s10 | b3d:wire_leds | LED wires draw in, tags 2 / 4 / 220 Ω | push-in on LEDs |
| s11–12 | ide:step1_* | Step1ServoSweep: include/attach, write(0) before attach | MC |
| s13 | mc:predict | predict card 45°, countdown 3 s | — |
| s14 | b3d:step1_sweep | arm at 45° (answer), then the sweep 0 → 90 → 180 → 90 → 0, 600 ms steps | lock front |
| s15–17 | mc:rule / jitter / two_limits | 15 cm line; reading flickers 14/15/16 with a twitching mini arm; two lines 15 + 20 and a calm arm | — |
| s18–20 | ide:barrier_code / smooth_code* | Barrier.ino constants, millis ramp, no delay | MC |
| s21 | b3d:test_approach | car approaches, red, arm down | truck with the car (side) |
| s22 | b3d:test_open | d < 15: arm rises smoothly (0.9 s), green | lock wide enough for car + arm |
| s23 | b3d:test_close | car drives through, 2 s later arm closes, red | lock, then small push on the LED |
| s24–28 | mc:mistake_* / explain* | power (800 mA vs 500 mA USB), separate 5 V + common GND, growl, explain + answer | — |
| s29 | mc:recap | 3 ability chips | — |
| s30 | b3d:next_teaser | servo + sensor on top of it sweeping like a radar, green sweep line | quick orbit allowed (teaser) |
| s31 | b3d:outro | wide hero, end-screen slots | static 20 s |
