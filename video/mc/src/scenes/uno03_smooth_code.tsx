/**
 * Uno Ep3 s19 - move the arm smoothly with millis(): 1 degree every 10 ms, 90 degrees take ~0.9 s.
 */
import {makeScene2D} from '@motion-canvas/2d';
import {all} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, codeCam, exact, focusLines, IdeWindow, popIn, SeriesTheme as UT, timingUno03, unoDrift, until, windowIn} from '../lib/uno';
import {chipAt} from '../lib/uno02';
import {BARRIER} from '../lib/unoSketches';

export const TXT = {smooth: 'SMOOTH, NOT A SNAP', step: '1° STEP', ten: 'EVERY 10 ms', total: '90 x 10 ms = 0.9 s'};
const T = timingUno03('smooth_code');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 24, code: BARRIER, sketch: 'Barrier', status: 'Arduino Uno on COM3'});
  view.add(ide.node());
  ide.setScroll(80);
  const bNow = ide.box(87, 'now - lastStepMs >= SERVO_STEP_MS');
  const bUp = ide.box(90, 'currentAngle++');
  const bDown = ide.box(93, 'currentAngle--');
  const cSmooth = chipAt(ide, 84, -250, TXT.smooth, UT.copperLight, 34);
  const cTen = chipAt(ide, 87, 300, TXT.ten, UT.ok, 34);
  const cStep = chipAt(ide, 90, 300, TXT.step, UT.ok, 34);
  const cTotal = chipAt(ide, 93, 300, TXT.total, UT.copperLight, 36);
  [cSmooth, cTen, cStep, cTotal].forEach(c => view.add(c.node));

  const cam = codeCam(view, [grid]);
  yield* all(windowIn(ide), focusLines(cam, ide, 85, 96, 1.4, 0.9));
  yield* atWord(T, 'real', 1.66, 0.2);
  yield* all(ide.hl(85, 86), popIn(cSmooth.ref(), 0.4));
  yield* atWord(T, 'millis', 4.02, 0.1);
  yield* all(cSmooth.ref().opacity(0, 0.2), ide.hl(87), ide.showBox(bNow()));
  yield* atWord(T, 'one', 5.56, 0.1);
  yield* all(ide.hl(89, 95), ide.showBox(bUp()), ide.showBox(bDown()), popIn(cStep.ref(), 0.35));
  yield* atWord(T, 'ten', 6.58, 0.1);
  yield* all(ide.hl(87), popIn(cTen.ref(), 0.35));
  yield* atWord(T, 'ninety', 8.28, 0.1);
  yield* all(ide.hl(87, 95), popIn(cTotal.ref(), 0.4));
  yield* until(DUR);
}));
