# Episode 4 — review notes for Emin

Draft 2 · 18 Dec 2026 · Screen capture plan

## Decisions before production

1. **Physical build.** Which sensor mount and separate five volt servo supply should the parts card show? The draft follows the external supply and common ground guidance in `SOURCES_EP3.md`. Kit contents, mounting clearance and prices are unverified. Confirm before adding any cost or kit claim.
2. **Next lesson and links.** Is the keypad safe still next, as in row 5 of `uno/PLAN.md`? Confirm the public lesson, setup and playlist links before replacing the placeholders. Check that viewers can download the raw `pc/radar.html` file from the lesson link.

## Browser capture

Open the saved `uno/lessons/04-radar/pc/radar.html` in desktop Chrome or Edge. No server or extra libraries are needed. Use **Demo (no board)** for the opening. Start the cut as the beam approaches 80° at the default 50 centimeter range. Keep the **DEMO** label visible. The file loops through 35 sample lines and moves the beam between them. Only actual samples change the readings or add a blip.

For s26, [Web Serial](https://developer.chrome.com/docs/capabilities/serial) opens the viewer's chosen port at 9600 baud. Close all other readers before connecting. If no Uno is available, show the picker, cancel, then demonstrate the sample path. Keep the hardware illustration labeled separately. For s30, disconnect before uploading and reconnect after the upload.

## Things that could mislead viewers

- `Radar.ino` commands the servo on pin 6, triggers on 9 and reads echo on 10. The transmitted angle is the requested position. The loop visits 15 through 165, then 164 down to 16, one degree per step. Real position and optimal step size have not been measured here.
- The 30 millisecond settling delay comes **before** measurement. The separate 30,000 microsecond echo timeout returns zero. Draw no hit for that sample. The sensor guidance in `SOURCES_EP4.md` recommends more than 60 milliseconds between triggers. The 70 millisecond delay in s30 is an optional experiment. The supplied code still uses 30. No claim of cleaner readings or fixed sweep time.
- Text on the wire is `angle:<deg>,distance:<cm>` followed by carriage return and line feed. The display accepts labeled lines only. Its 29 centimeter readings illustrate the car. Neither the object identity nor its shape can be inferred from those readings alone.
- The sample includes 148 and 149 centimeter returns. Those distances remain visible as text at the default range. Set **Max range** to 150 centimeters to plot them. A timeout shows **No echo** and adds no mark. Previous marks fade over about two passes.

## Verification and handoff

- The browser parser and reference reader each accepted 35 readings. A Node smoke test with a mock canvas and serial stream checked demo looping, split lines, range filtering, fading and disconnect. A real browser capture and hardware connection remain unverified. The previous simulator pass is documented in the lesson. This checkout lacks `avr8js`, so the simulator step of `run_tests.sh` could not run.
- From the repository root run `python uno/video/ep04/make_script.py`. As in Episode 3, it writes `script.json` and the Turkish narration text in `dub/tr.json`. Run `python ../tools/lesson_lint.py ep04 --estimate` from `uno` so it reads this series.
- Shot tags are a production plan. Verify the monitor and plotter views, spoken labels in s18, filename in s24, Turkish pronunciations, timing in both languages and end-card spacing after recording. Use Emin's natural voice first. No media was produced.
