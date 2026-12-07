/**
 * Uno Ep2 s18 - map(distanceCm, FAR_CM, CLOSE_CM, SLOW_BEEP_MS, FAST_BEEP_MS): 50 cm -> 600 ms, 20 cm -> 150 ms.
 */
import {makeScene2D} from '@motion-canvas/2d';
import {all} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, codeCam, exact, focusLines, IdeWindow, popIn, SeriesTheme as UT, timingUno02, unoDrift, until, windowIn} from '../lib/uno';
import {chipAt} from '../lib/uno02';
import {PARKING_SENSOR} from '../lib/unoSketches';

export const TXT = {slow: '50 cm = 600 ms', fast: '20 cm = 150 ms'};
const T = timingUno02('map_code');
const DUR = T.total;
const ROW = 83;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 24, code: PARKING_SENSOR, sketch: 'ParkingSensor', status: 'Arduino Uno on COM3'});
  view.add(ide.node());
  ide.setScroll(76);
  const bMap = ide.box(ROW, 'map');
  const bFar = ide.box(ROW, 'FAR_CM');
  const bSlow = ide.box(ROW, 'SLOW_BEEP_MS');
  const bClose = ide.box(ROW, 'CLOSE_CM');
  const bFast = ide.box(ROW, 'FAST_BEEP_MS');
  const c1 = chipAt(ide, ROW + 1, -280, TXT.slow, UT.ok, 32, 18);
  const c2 = chipAt(ide, ROW + 1, 200, TXT.fast, UT.copperLight, 32, 18);
  view.add(c1.node);
  view.add(c2.node);

  const cam = codeCam(view, [grid]);
  yield* all(windowIn(ide), focusLines(cam, ide, ROW - 1, ROW + 1, 1.35, 0.9));
  yield* atWord(T, 'One', 0.0, 0.0);
  yield* ide.hl(ROW);
  yield* atWord(T, 'map', 3.4, 0.2);
  yield* ide.showBox(bMap());
  yield* atWord(T, 'fifty', 4.1, 0.1);
  yield* all(bMap().opacity(0, 0.2), ide.showBox(bFar()));
  yield* atWord(T, 'six', 6.3, 0.1);
  yield* all(ide.showBox(bSlow()), popIn(c1.ref(), 0.35));
  yield* atWord(T, 'twenty', 8.0, 0.1);
  yield* all(bFar().opacity(0, 0.2), bSlow().opacity(0, 0.2), ide.showBox(bClose()));
  yield* atWord(T, 'hundred', 9.9, 0.1);
  yield* all(ide.showBox(bFast()), popIn(c2.ref(), 0.35), bClose().opacity(0, 0.2));
  yield* until(DUR);
}));
