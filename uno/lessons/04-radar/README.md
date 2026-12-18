# Arduino Made Simple #4 — radar screen

Download [radar.html](pc/radar.html) and open the saved file in a browser. It contains the display and sample data. No installation or internet connection is needed.

- **Without a board**, click **Demo (no board)**. The green line sweeps through the sample in a loop. Look just inside the 30 centimeter ring. Change **Max range** from 50 to 150 centimeters to reveal the distant readings.
- **With an Uno**, upload [Radar.ino](radar/Radar/Radar.ino), then close Serial Monitor, Serial Plotter and any other port reader. Open the file in desktop Chrome or Edge. Click **Connect Arduino** and choose the port used for uploading. Click **Disconnect** before uploading again.

Straight ahead is 90°. The readouts show the last angle and distance received. Zero means **No echo**. Only positive distances within the selected range draw a new mark. Previous marks fade over about two passes. The demo moves the beam smoothly across gaps in the sample without inventing measurements.

| Component | What it shows | Test |
|---|---|---|
| `pc/radar.html` | Green radar in one file. Demo replays `sample_radar.txt`. Live mode reads labeled lines at 9600 baud through [Web Serial](https://developer.chrome.com/docs/capabilities/serial). | `node uno/lessons/04-radar/pc/test_radar.mjs` checks the embedded sample, 35 readings and invalid lines. |
| `radar/Radar` | SG90 (pin 6) sweeps HC-SR04 (pins 9/10) 15..165 deg and back (~30 ms settle/step); sends `angle:<deg>,distance:<cm>` at 9600 baud (compatible with IDE 2 Serial Plotter labels and PC readers; `0` on 30 ms timeout) | PASS (`node uno/sim/run.mjs uno/lessons/04-radar/radar/Radar --scenario uno/lessons/04-radar/radar/scenario.json`) |
| `pc/read_radar.py` | Reference PC reader (`pyserial` for live port, `--file` for offline sample parsing of `pc/sample_radar.txt`) | PASS (`python uno/lessons/04-radar/pc/read_radar.py --file uno/lessons/04-radar/pc/sample_radar.txt`) |

Tested in the avr8js simulator (ATmega328P, 16 MHz) and offline with `sample_radar.txt`, not on a physical board. Facts used in the episode: `uno/research/SOURCES_EP4.md`. Run all checks with `uno/lessons/04-radar/run_tests.sh`.
