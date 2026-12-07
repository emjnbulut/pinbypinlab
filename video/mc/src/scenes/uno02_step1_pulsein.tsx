/**
 * Uno Ep2 s13 - pulseIn(ECHO_PIN, HIGH, ECHO_TIMEOUT_US): time ECHO stays HIGH, 0 if nothing in 30 ms.
 */
import {makeScene2D} from '@motion-canvas/2d';
import {all} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, codeCam, exact, focusLines, IdeWindow, popIn, SeriesTheme as UT, timingUno02, unoDrift, until, windowIn} from '../lib/uno';
import {chipAt} from '../lib/uno02';
import {STEP1_DISTANCE} from '../lib/unoSketches';

export const TXT = {us: 'TIME IN µs', timeout: '30000 µs = 30 ms', zero: '0 = NO ECHO'};
const T = timingUno02('step1_pulsein');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 24, code: STEP1_DISTANCE, sketch: 'Step1Distance', status: 'Arduino Uno on COM3'});
  view.add(ide.node());
  ide.setScroll(18);
  const bPulse = ide.box(24, 'pulseIn');
  const bEcho = ide.box(24, 'ECHO_PIN, HIGH');
  const bTo = ide.box(24, 'ECHO_TIMEOUT_US');
  const bZero = ide.box(25, '== 0');
  const c1 = chipAt(ide, 21, 100, TXT.us, UT.copperLight);
  const c2 = chipAt(ide, 21, 100, TXT.timeout, UT.pcbLight);
  const c3 = chipAt(ide, 26, 120, TXT.zero, UT.bad);
  view.add(c1.node);
  view.add(c2.node);
  view.add(c3.node);

  const cam = codeCam(view, [grid]);
  yield* all(windowIn(ide), focusLines(cam, ide, 22, 28, 1.5, 0.8));
  yield* atWord(T, 'pulseIn', 0.5, 0.2);
  yield* all(ide.hl(24), ide.showBox(bPulse()));
  yield* atWord(T, 'echo', 1.4, 0.1);
  yield* all(ide.showBox(bEcho()), bPulse().opacity(0, 0.2));
  yield* atWord(T, 'microseconds', 4.3, 0.2);
  yield* all(bEcho().opacity(0, 0.2), popIn(c1.ref(), 0.35));
  yield* atWord(T, 'thirty', 7.0, 0.1);
  yield* all(ide.showBox(bTo()), popIn(c2.ref(), 0.35), c1.ref().opacity(0, 0.2));
  yield* atWord(T, 'returns', 8.7, 0.1);
  yield* all(bTo().opacity(0, 0.2), c2.ref().opacity(0, 0.2), ide.hl(25, 26, 0.3), ide.showBox(bZero()));
  yield* atWord(T, 'zero', 9.1, 0.1);
  yield* popIn(c3.ref(), 0.35);
  yield* until(DUR);
}));
