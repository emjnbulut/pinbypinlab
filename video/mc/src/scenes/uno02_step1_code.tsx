/**
 * Uno Ep2 s12 - Step1Distance: pulse TRIG high for 10 microseconds, the sensor starts a measurement.
 */
import {makeScene2D} from '@motion-canvas/2d';
import {all} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, codeCam, exact, focusLines, IdeWindow, popIn, SeriesTheme as UT, timingUno02, unoDrift, until, windowIn} from '../lib/uno';
import {chipAt} from '../lib/uno02';
import {STEP1_DISTANCE} from '../lib/unoSketches';

export const TXT = {ten: '10 µs HIGH', go: 'MEASURE!'};
const T = timingUno02('step1_code');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 24, code: STEP1_DISTANCE, sketch: 'Step1Distance', status: 'Arduino Uno on COM3'});
  view.add(ide.node());
  ide.setScroll(14);
  const bTrig = ide.box(19, 'HIGH');
  const bTen = ide.box(20, 'delayMicroseconds(10)');
  const c1 = chipAt(ide, 20, 90, TXT.ten, UT.copperLight, 34);
  const c2 = chipAt(ide, 20, 90, TXT.go, UT.ok, 34);
  view.add(c1.node);
  view.add(c2.node);

  const cam = codeCam(view, [grid]);
  yield* all(windowIn(ide), focusLines(cam, ide, 17, 21, 1.8, 0.8));
  yield* atWord(T, 'Pulse', 1.9, 0.2);
  yield* ide.hl(17, 21);
  yield* atWord(T, 'high', 2.7, 0.1);
  yield* ide.showBox(bTrig());
  yield* atWord(T, 'ten', 3.4, 0.1);
  yield* all(ide.showBox(bTen()), popIn(c1.ref(), 0.35));
  yield* atWord(T, 'starts', 5.4, 0.1);
  yield* all(c1.ref().opacity(0, 0.2), popIn(c2.ref(), 0.35));
  yield* until(DUR);
}));
