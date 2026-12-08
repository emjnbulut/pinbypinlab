/**
 * Uno Ep3 s20 - there is no delay() anywhere in loop(): the sensor keeps measuring ~15 times a second, even while the arm moves.
 */
import {makeScene2D} from '@motion-canvas/2d';
import {all} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Chip, codeCam, exact, focusLines, IdeWindow, popIn, SeriesTheme as UT, timingUno03, unoDrift, until, windowIn} from '../lib/uno';
import {chipAt, jumpTo} from '../lib/uno02';
import {BARRIER} from '../lib/unoSketches';

export const TXT = {no: 'NO delay()!', measure: 'MEASURES ~15x / s', arm: 'WHILE THE ARM MOVES'};
const T = timingUno03('smooth_code2');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 24, code: BARRIER, sketch: 'Barrier', status: 'Arduino Uno on COM3'});
  view.add(ide.node());
  ide.setScroll(62);
  const cNo = chipAt(ide, 63, 520, TXT.no, UT.bad, 40);
  const cMeasure = chipAt(ide, 67, 520, TXT.measure, UT.ok, 34);
  view.add(cNo.node);
  view.add(cMeasure.node);

  const cam = codeCam(view, [grid]);
  yield* all(windowIn(ide), focusLines(cam, ide, 62, 79, 1.25, 0.9));
  yield* atWord(T, 'delay', 0.48, 0.2);
  yield* all(ide.hl(62, 84, 0.4, false), popIn(cNo.ref(), 0.4));
  yield* atWord(T, 'sensor', 2.36, 0.2);
  yield* all(cNo.ref().opacity(0, 0.2), ide.hl(66, 69), popIn(cMeasure.ref(), 0.4));
  yield* atWord(T, 'even', 5.46, 0.1);
  yield* all(cMeasure.ref().opacity(0, 0.2), ide.hlOff(0.2));
  yield* jumpTo(ide, 80);
  const cArm = chipAt(ide, 89, 330, TXT.arm, UT.copperLight, 34);
  cam().add(cArm.node);
  yield* focusLines(cam, ide, 85, 96, 1.4, 0.5);
  yield* all(ide.hl(87, 95), popIn(cArm.ref(), 0.4));
  yield* until(DUR);
}));
