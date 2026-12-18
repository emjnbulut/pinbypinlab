# Arduino Made Simple #4 — radar screen

Draft 2 · 18 Dec 2026 · 31 shots · estimated 5:05. Starts are rounded from the English lesson lint estimate. Durations include the lead, gaps and thinking time. Retiming waits for narration.

## Set and camera

Use the Episode 3 navy mat, Uno R3 and toy car. Stand the blue SG90 upright so its arm turns in the horizontal plane. The HC-SR04 rides on that arm with both transducers facing out. Keep the leads loose. Align the car straight ahead of the sensor at the 90° command. Omit the striped arm, lights and buzzer. Match the sensor face, arc origin and direction of rotation across cuts.

Use the camera vocabulary in `video/b3d/camgrammar.py`. Reserve the orbit for the outro in s31. For s05–s08 use a true overhead lock. Freeze position, target and lens throughout every connection, including the data cable. Bypass even the default 3% creep. Cut between completed connections only. Fix labels before the wire moves. Bring each wire in on its spoken cue.

Record the saved `uno/lessons/04-radar/pc/radar.html` in a desktop browser at 1920 × 1080. Use the actual page for every green sweep. Keep **DEMO** visible on sample playback and **LIVE** only for a connected board. Label the modeled hardware **SIMULATION / SİMÜLASYON**. The car illustrates a possible source of the echoes. Reserve 60 pixels at each edge, leave space for subtitles and change the action or highlight every 3–4 seconds.

## Shot list

| ID | Start | Seconds | Tag | Camera | Picture and cues |
|---|---|---:|---|---|---|
| s01 | 0:00 | 5 | real:uno04_blip | lock | Open mid-pass on the running page in Demo at 50 cm maximum range. The bright return appears just inside the third ring within one second. Let neighboring marks form an arc. No logo. |
| s02 | 0:05 | 9 | real:uno04_sweep | cut | Hold the actual sweep and cut to a freeze at 90 degrees and 29 centimeters. Relate the readouts to the arc with a small overhead toy car inset. Keep the Demo badge in frame. |
| s03 | 0:14 | 9 | b3d:parts | cut | Uno R3 board, SG90 micro servo, HC-SR04 ultrasonic distance sensor. Then show jumper leads, mount, separate five volt servo supply and computer data cable. Add the setup lesson card. |
| s04 | 0:23 | 10 | b3d:mount | push | Show both supplies disconnected. Seat the sensor on the servo arm. Outline the clear travel arc and the loose wire loop behind the head. |
| s05 | 0:33 | 8 | b3d:wire_servo | lock | Overhead whole circuit first. Red to external positive five volts, brown to external negative. Pair ground with GND and five volts with 5 V on first appearance. |
| s06 | 0:41 | 8 | b3d:wire_signal | lock | Black jumper from external negative to Uno ground, then orange signal to digital pin 6. Keep the two positive supplies separate. |
| s07 | 0:49 | 9 | b3d:wire_hc | lock | Sensor supply (VCC) to Uno 5 V, ground to GND. Blue trigger (TRIG) to digital pin 9, purple echo (ECHO) to digital pin 10. Keep both ends in view. |
| s08 | 0:58 | 8 | mc:wiring | lock | Every connection card, same overhead layout for at least five seconds. Highlight power, shared ground and signals in turn. Show servo power on, then the data cable between Uno and computer. |
| s09 | 1:06 | 11 | ide:sweep | cut | Open `radar/Radar/Radar.ino`. Highlight `MIN_ANGLE` and `MAX_ANGLE`, then the forward loop. Animate the first three one-degree steps on a scale. |
| s10 | 1:17 | 9 | b3d:turn | lock | Overhead slow motion. Briefly hide the next tick, then reveal 164 → 165 → 164. Cut to the other end for 16 → 15 → 16. |
| s11 | 1:26 | 10 | ide:scan | push | First three statements of `scanAngle`. Track the requested angle through `radarServo.write(angle)`, the 30 millisecond wait and `measureDistanceCm()`. The angle label says target. |
| s12 | 1:36 | 10 | mc:timing | lock | Draw the wait and measurement as separate spans. Mark the interval from one trigger to the next. Compare with the sensor recommendation of more than 60 milliseconds. Label milliseconds (ms). |
| s13 | 1:46 | 10 | ide:timeout | cut | Label 30,000 microseconds (µs) as 30 ms. Highlight `pulseIn`, then `return 0`. Cut to Demo at 15° with the distance reading **No echo**. |
| s14 | 1:56 | 9 | mc:notebook | lock | A friend writes a row in a notebook. Point at the car, draw a ruler to it. Headings appear in order, direction then distance. |
| s15 | 2:05 | 9 | mc:serial | truck | Follow text characters from board to computer along the cable, slowed for clarity. The notebook row becomes a single line. |
| s16 | 2:14 | 10 | ide:baud | cut | Highlight `Serial.begin(9600);` then match it to the monitor's 9600 baud selector. Label baud as the speed setting. |
| s17 | 2:24 | 10 | ide:print | lock | Four print statements in view. First two highlights build `angle:` then `angle:90`. Keep the cursor on the same line. |
| s18 | 2:34 | 11 | ide:println | lock | Append `,distance:` then `29`. Highlight `Serial.println(distanceCm);` as print plus line ending. Drop the cursor to the next row. Keep units outside the transmitted text. |
| s19 | 2:45 | 10 | mc:predict | lock | Move the car straight toward the sensor between passes. Freeze the original values. Quiet three-second countdown under the question. |
| s20 | 2:55 | 16 | mc:answer | push | Reveal distance. Freeze the Demo capture at 90° and 29 cm. Count rings from the center. Use an annotation arrow pointing inward for the predicted change. Keep the recorded mark in place. |
| s21 | 3:11 | 9 | ide:monitor | cut | Show Arduino editor, board and port selection, Upload, then Serial Monitor. Enlarge incoming sample lines. Label reconstructed software views as simulated. |
| s22 | 3:20 | 9 | mc:mistake_baud | lock | Illustrate scrambled text with mismatched speed highlighted. Match the monitor to 9600 baud and resolve the line. |
| s23 | 3:29 | 9 | ide:plotter | cut | Close Monitor. Show Serial Plotter at 9600 baud with separate `angle` and `distance` traces against reading order. Use a conventional line chart. |
| s24 | 3:38 | 11 | real:uno04_open | cut | Show the downloaded `pc/radar.html` file. Open it in desktop Chrome or Edge. Hold on the actual standby page, buttons and default 50 cm range. |
| s25 | 3:49 | 8 | real:uno04_port | cut | Cut to the editor. Close Serial Plotter and check that Serial Monitor is closed. Return to the page and highlight the reminder beneath the readings. |
| s26 | 3:57 | 10 | real:uno04_connect | lock | Click **Connect Arduino**. Show the browser picker and match the port with s21. Confirm only with a board available. Otherwise cancel and cut directly to the no-board path in s27. Never stage a successful connection. |
| s27 | 4:07 | 10 | real:uno04_demo | lock | Start from standby. Click **Demo (no board)** and show the looping sample. Keep **DEMO**, the angle and distance in view. Highlight 29 cm just inside the 30 cm ring. |
| s28 | 4:17 | 14 | real:uno04_echoes | cut | Hold the page in Demo. Freeze three frames at 80°, 90° and 100° with the same 29 cm distance. Return to the moving sweep with quiet ticks for the three-second pause. |
| s29 | 4:31 | 11 | b3d:cone | truck | Look down on one car. Move across three overlapping sound cones, each about 15° wide, originating at the sensor face. Match cut to the actual arc from Demo. |
| s30 | 4:42 | 11 | ide:challenge | cut | Show Disconnect for a connected board. Highlight `STEP_DELAY_MS = 30`, then a proposed edit to 70. Keep the timeout unchanged. Cue upload and reconnect. From 4:45 leave room for end cards. |
| s31 | 4:53 | 12 | b3d:outro | orbit | Slow, small move on the scanning head and car. Place the captured Demo page on the monitor. Reveal a keypad safe for the last five seconds. Leave space for next lesson, playlist and channel. Fade music through the end. |

## Capture and Motion Canvas work

Use `real:` for the edited screen captures. The assembler resolves each tag to `footage/ep04/<tag after the colon>.mp4`. Keep the `uno04_` prefix to distinguish these clips from the other series. For s01–s02, s20 and s27–s29, record a full Demo loop before choosing frames. The page interpolates the beam between samples. Freeze when the readout changes to the desired angle. For s26, keep the desktop picker free of unrelated device names.

The `mc:` tags request the wiring card, timing comparison, notebook, serial text, prediction, answer and speed mismatch scenes. The `ide:` tags request editor views with 3–6 relevant source lines per close-up. Insert real page captures where specified. Localize annotations and keep filenames, browser controls and transmitted text literal. Expand the filename suffix on the first file card as HyperText Markup Language (HTML).

Build the row from `angle:<deg>,distance:<cm>` where the placeholders mean degrees and centimeters. Use `angle:90,distance:29` and `angle:15,distance:0` from `pc/sample_radar.txt`. Keep the green scope and its recorded readings intact.
