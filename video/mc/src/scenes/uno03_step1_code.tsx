/**
 * Uno Ep3 s11 - Step1ServoSweep: include Servo.h, create a Servo, attach it to pin 6.
 */
import {makeScene2D} from '@motion-canvas/2d';
import {all} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, codeCam, exact, focusLines, IdeWindow, popIn, SeriesTheme as UT, timingUno03, unoDrift, until, windowIn} from '../lib/uno';
import {chipAt} from '../lib/uno02';
import {STEP1_SERVO_SWEEP} from '../lib/unoSketches';

export const TXT = {servo: 'SG90 SERVO', lib: 'LIBRARY', obj: 'OUR SERVO', pin: 'PIN 6'};
const T = timingUno03('step1_code');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 24, code: STEP1_SERVO_SWEEP, sketch: 'Step1ServoSweep', status: 'Arduino Uno on COM3'});
  view.add(ide.node());
  ide.setScroll(0);
  const bInc = ide.box(1, '<Servo.h>');
  const bObj = ide.box(6, 'Servo barrierServo');
  const bAtt = ide.box(10, 'barrierServo.attach(SERVO_PIN)');
  const c0 = chipAt(ide, 3, 250, TXT.servo, UT.copperLight, 34);
  const c1 = chipAt(ide, 1, 250, TXT.lib, UT.copperLight, 34);
  const c2 = chipAt(ide, 6, 250, TXT.obj, UT.copperLight, 34);
  const c3 = chipAt(ide, 10, 250, TXT.pin, UT.ok, 34, 30); // dy 30: keep the chip off the comment on the line above
  [c0, c1, c2, c3].forEach(c => view.add(c.node));

  const cam = codeCam(view, [grid]);
  yield* all(windowIn(ide), focusLines(cam, ide, 1, 11, 1.45, 0.9));
  yield* atWord(T, 'servo', 1.3, 0.2);
  yield* popIn(c0.ref(), 0.35);
  yield* atWord(T, 'Include', 2.3, 0.1);
  yield* all(c0.ref().opacity(0, 0.2), ide.hl(1), ide.showBox(bInc()), popIn(c1.ref(), 0.35));
  yield* atWord(T, 'create', 4.42, 0.1);
  yield* all(c1.ref().opacity(0, 0.2), bInc().opacity(0, 0.2), ide.hl(6), ide.showBox(bObj()), popIn(c2.ref(), 0.35));
  yield* atWord(T, 'attach', 6.24, 0.1);
  yield* all(c2.ref().opacity(0, 0.2), bObj().opacity(0, 0.2), ide.hl(10), ide.showBox(bAtt()));
  yield* atWord(T, 'six', 7.22, 0.1);
  yield* popIn(c3.ref(), 0.35);
  yield* until(DUR);
}));
