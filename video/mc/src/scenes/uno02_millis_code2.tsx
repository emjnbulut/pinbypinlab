/**
 * Uno Ep2 s21 - millis() like glancing at a watch: is it time for the next beep? If not, measure again.
 */
import {Line, makeScene2D, Node} from '@motion-canvas/2d';
import {all, createRef, linear} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Chip, codeCam, exact, focusLines, IdeWindow, popIn, SeriesTheme as UT, timingUno02, unoDrift, until, windowIn} from '../lib/uno';
import {chipRight, ClockIcon, jumpTo} from '../lib/uno02';
import {PARKING_SENSOR} from '../lib/unoSketches';

export const TXT = {now: 'NOW', time: 'TIME YET?', again: 'NOT YET: MEASURE AGAIN'};
const T = timingUno02('millis_code2');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 24, code: PARKING_SENSOR, sketch: 'ParkingSensor', status: 'Arduino Uno on COM3'});
  view.add(ide.node());
  ide.setScroll(62);
  const bMillis = ide.box(63, 'millis()');
  const cNow = chipRight(ide, 63, 'unsigned long now = millis();', TXT.now, UT.copperLight, 32);
  view.add(cNow.node);
  const cam = codeCam(view, [grid]);

  const clock = createRef<Node>();
  const hand = createRef<Line>();
  view.add(<ClockIcon refNode={clock} hand={hand} x={620} y={-360} scale={1.0} hidden />);
  const cTime = createRef<any>();
  const cAgain = createRef<any>();
  view.add(<Chip refNode={cAgain} text={TXT.again} color={UT.copperLight} solid size={40} x={500} y={-200} hidden />);
  view.add(<Chip refNode={cTime} text={TXT.time} color={UT.ok} solid size={40} x={620} y={-200} hidden />);

  yield* all(windowIn(ide), focusLines(cam, ide, 62, 69, 1.6, 0.9));
  yield* atWord(T, 'millis', 2.1, 0.2);
  yield* all(ide.hl(63), ide.showBox(bMillis()), popIn(cNow.ref(), 0.35));
  yield* atWord(T, 'watch', 4.0, 0.6);
  yield* all(popIn(clock(), 0.45), hand().rotation(360, 3.0, linear));
  // "is it time for the next beep yet?"
  yield* atWord(T, 'is', 5.6, 0.2);
  yield* all(bMillis().opacity(0, 0.2), cNow.ref().opacity(0, 0.2), ide.hlOff(0.2));
  yield* jumpTo(ide, 82);
  yield* all(focusLines(cam, ide, 87, 93, 1.45, 0.5), ide.hl(89, 89, 0.3), popIn(cTime(), 0.4));
  yield* atWord(T, 'If', 8.9, 0.2);
  yield* all(cTime().opacity(0, 0.2), ide.hlOff(0.2));
  yield* jumpTo(ide, 62);
  yield* all(focusLines(cam, ide, 62, 69, 1.6, 0.5), ide.hl(66, 69, 0.3));
  yield* atWord(T, 'measure', 10.0, 0.2);
  yield* popIn(cAgain(), 0.4);
  yield* until(DUR);
}));
