# Pin by Pin Lab

Free, beginner-friendly electronics courses from the **Pin by Pin Lab** YouTube channel: one small project at a time,
with every sketch, lesson and production script in this repository.

- **Videos:** [Pin by Pin Lab on YouTube](https://www.youtube.com/channel/UCOGFzocCfvfYWiA5-MfHHwQ): English
  narration, dubbed audio in Turkish, Hindi, Portuguese and Spanish, subtitles in 12 languages
- **Courses in this repo:**
  - [ESP32 From Zero](#esp32-from-zero): the ESP32 microcontroller, 18 episodes with one starter kit
  - [Arduino Made Simple](#arduino-made-simple): the Arduino Uno, one real project per episode

## ESP32 From Zero

If you know a little C, you can follow along.

- **Playlist:** [full course playlist](https://www.youtube.com/playlist?list=PLEhjjsUBtWDk)
- **Practice in the browser:** [Pin by Pin Lab Learning Lab](https://emjnbulut.github.io/esp32-learning-lab/), a free
  ESP32 simulator with missions for the episodes ([source](https://github.com/emjnbulut/esp32-learning-lab))
- **Episode plan:** the course has **18 episodes**, all with one starter kit — [CURRICULUM_v8.md](CURRICULUM_v8.md)
  (older plans: [CURRICULUM.md](CURRICULUM.md)) · pin plan: [PINMAP.md](PINMAP.md)

### Episodes

| # | Episode | Video | Lesson + code |
|---|---------|-------|---------------|
| 01 | Setting Up Your Computer | [watch](https://youtu.be/RyR4OEA7ESA) | [01-setup](lessons/01-setup) |
| 02 | Meet the Board and the Breadboard | [watch](https://youtu.be/NwtftTFs_Og) | [02-board-and-breadboard](lessons/02-board-and-breadboard) |
| 03 | Your First Circuit: Blink an LED | [watch](https://youtu.be/doPDxOPFjQg) | [03-blink-an-led](lessons/03-blink-an-led) |
| 04 | Stop Using delay()! Buttons & millis() | [watch](https://youtu.be/CR6nKg5I9g8) | [04-buttons-and-millis](lessons/04-buttons-and-millis) |
| 05 | PWM: Make an LED Breathe | [watch](https://youtu.be/VaqdZeV5tRQ) | [05-pwm](lessons/05-pwm) |
| 06 | RGB LED: Mix Any Color with One Button | [watch](https://youtu.be/j0tZ9P7YrU8) | [06-rgb](lessons/06-rgb) |
| 07 | Potentiometer: Read Any Knob with analogRead() | [watch](https://youtu.be/g-fnxcOIyBI) | [07-analog-input](lessons/07-analog-input) |
| 08 | map(): Knob Dimmer and LED Level Bar | [watch](https://youtu.be/1GYzg84mmAM) | [08-map-and-level-bar](lessons/08-map-and-level-bar) |
| 09 | Build a Smart Pedestrian Crossing (state machine) | [watch](https://youtu.be/9B71hQRCbsM) | [09-mini-project-1](lessons/09-mini-project-1) |
| 10 | I Built a Reflex Game That Remembers Your Record (OLED) | [watch](https://youtu.be/0tr5Sf8dJDY) | [10-reflex-oled](lessons/10-reflex-oled) |
| 11 | I Built a Motion Alarm That Catches Anyone Sneaking In (PIR) | [watch](https://youtu.be/g_RVr4su9hI) | [11-motion-alarm](lessons/11-motion-alarm) |
| 12 | Control Your ESP32 from Your Phone — No App, No Router | coming soon | [12-phone-control](lessons/12-phone-control) |
| 13 | A Weather Station You Can Check from Your Phone (DHT11) | coming soon | [13-weather-station](lessons/13-weather-station) |
| 14–17 | Fruit piano (touch pins), drawer spy (LDR), basketball scoreboard (IR + interrupts), phone-controlled fan (relay) | in production | [14](lessons/14-fruit-piano) · [15](lessons/15-drawer-spy) · [16](lessons/16-basket-scoreboard) · [17](lessons/17-phone-fan) |
| 18 | 🏆 Season finale: a smart room with the whole kit | planned | — |

Lessons marked *DRAFT* in their README compile but have not been tested on a real board yet.

After Episode 18, projects that need extra parts (servo, ultrasonic sensor, LED ring, joystick, MPU6050, soil
sensor + pump) come as **standalone videos** outside the course, in no fixed order (ideas in CURRICULUM_v8.md).

**Extra projects** built only with what the course has taught so far (the episode Shorts):
[projects/](projects) — SOS beacon, Pomodoro light, sunrise light, candle light, treasure detector (1 and 2), secret
knock lock, gimbal maze.

### What you need

- An ESP32 development board (the series uses the "ESP-32S WiFi" starter kit: 30-pin DevKit, CP2102 USB chip)
- A micro USB **data** cable (some cables only charge)
- A computer with Windows, macOS or Linux and [Arduino IDE 2](https://www.arduino.cc/en/software) with the
  esp32 board package
- From Episode 10 on: the kit's 0.96" I2C OLED, passive buzzer and sensors; libraries are named in each lesson

## Arduino Made Simple

The second series on the channel, for the **Arduino Uno**: [uno/](uno). Every sketch is checked in a local AVR
simulator ([uno/sim](uno/sim), avr8js) before it goes into a video.

- **Playlist:** [Arduino Made Simple - Full Beginner Course](https://www.youtube.com/playlist?list=PLMbQZyGaNr3M)

| # | Episode | Video | Lesson + code |
|---|---------|-------|---------------|
| 01 | Set Up Your Arduino Uno (IDE 2, port, clone driver, Blink) | [watch](https://youtu.be/ZmSU1taUJ4s) (from 8 Dec 2026) | [01-setup](uno/lessons/01-setup) |
| 02 | Car parking sensor (HC-SR04, buzzer, 3 LEDs) | in production | [02-parking-sensor](uno/lessons/02-parking-sensor) |
| 03 | Automatic barrier (servo) | in production | [03-automatic-barrier](uno/lessons/03-automatic-barrier) |
| 04 | Radar (ultrasonic sensor on a servo) | planned | [04-radar](uno/lessons/04-radar) |
| 08 | Simon memory game | planned | [08-simon](uno/lessons/08-simon) |

Season plan: [uno/PLAN.md](uno/PLAN.md).

## Repository layout

```
lessons/NN-name/     README.md (written lesson) + code/ (sketches for Arduino IDE)
projects/            extra build projects used in the Shorts
video/epNN/          ESP32 From Zero: narration script (make_script.py -> script.json), translations, shot lists
video/b3d/           Blender kit: breadboard, ESP32, parts, camera grammar, frame assembly
video/mc/            Motion Canvas scenes for code and diagrams
video/short3d/       vertical Shorts
tools/               narration, dubbing, subtitles, build and publishing scripts
uno/                 Arduino Made Simple: plan, research, simulator, lessons, videos
```

## How the videos are made

Each episode is code. `video/epNN/make_script.py` holds the narration (English, Turkish and dub texts). Since
Episode 10 the pictures are 3D scenes rendered in Blender (`video/b3d`, one script per episode in
`video/epNN/b3d/`) plus Motion Canvas scenes for the few lines of code (`video/mc`). The narration is a cloned voice
(Chatterbox TTS); the dubbed tracks are fitted to the English timing without speeding anything up; subtitles in all
languages follow the English audio sentence by sentence.

```
python video/ep13/make_script.py                 # script.json (+ dub/tr.json, subs_en/tr.json)
python tools/tts.py video/ep13                   # English narration + word timings
python tools/cbx_retake.py video/ep13 en         # Whisper check, retake unclear lines
python tools/build.py video/ep13 schedule        # timeline
blender -b -P video/ep13/b3d/ep13_3d.py -- --shots <id>     # 3D shots (one process per shot)
node video/mc/tools/timing.mjs ep13 && node video/mc/render.mjs <scene>   # code scenes
python video/b3d/assemble.py video/ep13          # 3D + 2D -> video
python tools/build.py video/ep13 audio|subs|compose
python tools/dub.py video/ep13 tr                # dubbed tracks (tr, hi, pt, es)
```

Production rules (titles, openings, analogies, pacing, Shorts): [video/PRODUCTION_GUIDELINES.md](video/PRODUCTION_GUIDELINES.md).

## License

- Arduino/ESP32 teaching examples and first-party tools software: **MIT**, including commercial reuse.
- New original videos, illustrations, lesson text and audiovisual sources: **CC BY-NC-SA 4.0**;
  commercial use requires separate permission.
- Historical MIT/CC BY grants and third-party terms remain valid; no retroactive restriction.

Read [LICENSING.md](LICENSING.md) for scope/history, [LICENSE](LICENSE) for license files,
and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for exclusions.
