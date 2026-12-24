# Arduino Made Simple #2: traffic light with a button

Parts: Uno, breadboard, red / yellow / green LED, three 220 ohm resistors, push button, passive buzzer, jumper wires.

| Pin | Goes to |
|---|---|
| 2, 3, 4 | 220 ohm resistor, then the long leg of the red, yellow, green LED; short legs to GND |
| 7 | one leg of the button; the diagonally opposite leg to GND (`INPUT_PULLUP`, pressed reads LOW) |
| 8 | buzzer +; buzzer - to GND |

| Sketch | What it shows |
|---|---|
| `step1_light/Step1Light` | three LEDs take turns: green 3 s, yellow 1 s, red 3 s |
| `step2_missed/Step2Missed` | the button is read once per 7 s round, so most quick taps are missed, on purpose |
| `crossing/Crossing` | green until a press, then yellow 2 s, red 6 s with a high and a low beep, back to green |

Run the simulated tests with `run_tests.sh` in this folder. All three pass in the avr8js simulator (ATmega328P, 16 MHz);
they have not been run on a physical board. The waiting loop reads the button about 369,900 times per second there.
