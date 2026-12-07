/**
 * Uno Ep2 s19 - tone(BUZZER_PIN, TONE_HZ) sends 1000 Hz to the buzzer until noTone() stops it.
 */
import {makeScene2D} from '@motion-canvas/2d';
import {all} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, codeCam, exact, focusLines, IdeWindow, popIn, SeriesTheme as UT, timingUno02, unoDrift, until, windowIn} from '../lib/uno';
import {chipRight} from '../lib/uno02';
import {PARKING_SENSOR} from '../lib/unoSketches';

export const TXT = {beep: 'BEEP', hz: '1000 Hz', pin: 'PIN 8', stop: 'SILENCE'};
const T = timingUno02('tone_code');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 24, code: PARKING_SENSOR, sketch: 'ParkingSensor', status: 'Arduino Uno on COM3'});
  view.add(ide.node());
  ide.setScroll(80);
  const bTone = ide.box(91, 'tone');
  const bHz = ide.box(91, 'TONE_HZ');
  const bPin = ide.box(91, 'BUZZER_PIN');
  const bNo = ide.box(86, 'noTone');
  const cBeep = chipRight(ide, 91, 'tone(BUZZER_PIN, TONE_HZ);', TXT.beep, UT.ok, 32);
  const cHz = chipRight(ide, 91, 'tone(BUZZER_PIN, TONE_HZ);', TXT.hz, UT.copperLight, 32);
  const cPin = chipRight(ide, 91, 'tone(BUZZER_PIN, TONE_HZ);', TXT.pin, UT.pcbLight, 32);
  const cNo = chipRight(ide, 86, 'noTone(BUZZER_PIN);', TXT.stop, UT.bad, 32);
  [cBeep, cHz, cPin, cNo].forEach(c => view.add(c.node));

  const cam = codeCam(view, [grid]);
  yield* all(windowIn(ide), focusLines(cam, ide, 85, 93, 1.6, 0.9));
  yield* atWord(T, 'tone', 1.5, 0.2);
  yield* all(ide.hl(91), ide.showBox(bTone()), popIn(cBeep.ref(), 0.35));
  yield* atWord(T, 'thousand', 4.1, 0.4);
  yield* all(bTone().opacity(0, 0.2), cBeep.ref().opacity(0, 0.2), ide.showBox(bHz()), popIn(cHz.ref(), 0.35));
  yield* atWord(T, 'buzzer', 5.2, 0.1);
  yield* all(bHz().opacity(0, 0.2), cHz.ref().opacity(0, 0.2), ide.showBox(bPin()), popIn(cPin.ref(), 0.35));
  yield* atWord(T, 'noTone', 6.4, 0.2);
  yield* all(bPin().opacity(0, 0.2), cPin.ref().opacity(0, 0.2), ide.hl(86), ide.showBox(bNo()), popIn(cNo.ref(), 0.35));
  yield* until(DUR);
}));
