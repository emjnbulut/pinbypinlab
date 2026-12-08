/**
 * Uno Ep3 s12 - write(angle): 0 / 90 / 180; write(0) goes before attach so the first signal already says 0.
 */
import {makeScene2D} from '@motion-canvas/2d';
import {all} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, codeCam, exact, focusLines, IdeWindow, popIn, SeriesTheme as UT, timingUno03, unoDrift, until, windowIn} from '../lib/uno';
import {chipAt} from '../lib/uno02';
import {STEP1_SERVO_SWEEP} from '../lib/unoSketches';

export const TXT = {angle: 'ANGLE IN DEGREES', a0: '0°', a90: '90°', a180: '180°', first: '1st SIGNAL = 0°', order: 'BEFORE attach'};
const T = timingUno03('step1_write');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 24, code: STEP1_SERVO_SWEEP, sketch: 'Step1ServoSweep', status: 'Arduino Uno on COM3'});
  view.add(ide.node());
  ide.setScroll(8);
  const b0 = ide.box(14, 'write(0)');
  const b90 = ide.box(16, 'write(90)');
  const b180 = ide.box(18, 'write(180)');
  const bW0 = ide.box(9, 'write(0)', UT.ok);
  const bAtt = ide.box(10, 'attach', UT.ok);
  const cAngle = chipAt(ide, 14, 150, TXT.angle, UT.copperLight, 32);
  const cA0 = chipAt(ide, 14, 150, TXT.a0, UT.copperLight, 36);
  const cA90 = chipAt(ide, 16, 150, TXT.a90, UT.copperLight, 36);
  const cA180 = chipAt(ide, 18, 150, TXT.a180, UT.copperLight, 36);
  const cFirst = chipAt(ide, 11, 60, TXT.first, UT.ok, 34);
  [cAngle, cA0, cA90, cA180, cFirst].forEach(c => view.add(c.node));

  const cam = codeCam(view, [grid]);
  yield* all(windowIn(ide), focusLines(cam, ide, 14, 19, 1.5, 0.9));
  yield* atWord(T, 'write', 0.28, 0.1);
  yield* all(ide.hl(14), ide.showBox(b0()));
  yield* atWord(T, 'angle', 1.26, 0.1);
  yield* popIn(cAngle.ref(), 0.35);
  yield* atWord(T, 'zero', 2.84, 0.1);
  yield* all(cAngle.ref().opacity(0, 0.2), popIn(cA0.ref(), 0.3));
  yield* atWord(T, 'ninety', 3.86, 0.1);
  yield* all(ide.hl(16), ide.showBox(b90()), popIn(cA90.ref(), 0.3));
  yield* atWord(T, 'hundred', 5.0, 0.15);
  yield* all(ide.hl(18), ide.showBox(b180()), popIn(cA180.ref(), 0.3));
  yield* atWord(T, 'We', 6.54, 0.1);
  yield* all(
    ...[cA0, cA90, cA180].map(c => c.ref().opacity(0, 0.2)),
    b0().opacity(0, 0.2), b90().opacity(0, 0.2), b180().opacity(0, 0.2),
    focusLines(cam, ide, 8, 12, 1.6, 0.8),
  );
  yield* all(ide.hl(9), ide.showBox(bW0()));
  yield* atWord(T, 'attach', 7.64, 0.1);
  yield* all(ide.hl(10), ide.showBox(bAtt()));
  yield* atWord(T, 'first', 9.68, 0.2);
  yield* all(ide.hl(9, 10), popIn(cFirst.ref(), 0.4));
  yield* until(DUR);
}));
