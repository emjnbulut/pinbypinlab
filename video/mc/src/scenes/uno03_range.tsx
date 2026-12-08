/**
 * Uno Ep3 s07 - the servo turns about 180 degrees, and it is fast: 90 degrees in under 0.2 s.
 */
import {makeScene2D, Node, Rect} from '@motion-canvas/2d';
import {all, createRef, easeInOutCubic, easeOutCubic} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Chip, exact, popIn, SeriesTheme as UT, timingUno03, unoDrift, unoHeadline, until} from '../lib/uno';
import {DialIcon, ServoIcon} from '../lib/uno03';

export const TXT = {head: 'About *180°* of turn', total: '180° TOTAL', fast: 'FAST!', snap: '90° in < 0.2 s'};
const T = timingUno03('range');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());
  const needle = createRef<Node>();
  const dial = createRef<Node>();
  const servo = createRef<Node>();
  const cTotal = createRef<Rect>();
  const cFast = createRef<Rect>();
  const cSnap = createRef<Rect>();
  view.add(<Node ref={dial} x={-330} y={170} scale={0.6} opacity={0}><DialIcon needle={needle} r={330} /></Node>);
  view.add(<ServoIcon refNode={servo} x={560} y={110} scale={1.2} hidden />);
  view.add(<Chip refNode={cTotal} text={TXT.total} color={UT.copperLight} solid size={56} x={-330} y={-310} hidden />);
  view.add(<Chip refNode={cFast} text={TXT.fast} color={UT.ok} solid size={56} x={560} y={-120} hidden />);
  view.add(<Chip refNode={cSnap} text={TXT.snap} color={UT.copperLight} solid size={52} x={560} y={300} hidden />);

  yield* h1.in();
  yield* all(popIn(dial(), 0.45), popIn(servo(), 0.45, 1.2));
  yield* atWord(T, 'turns', 1.66, 0.1);
  yield* needle().rotation(360, 1.0, easeInOutCubic);
  yield* all(popIn(cTotal(), 0.4), needle().rotation(180, 0.7, easeInOutCubic));
  yield* atWord(T, 'fast', 4.46, 0.2);
  yield* popIn(cFast(), 0.35);
  yield* atWord(T, 'snaps', 6.88, 0.0);
  yield* needle().rotation(270, 0.17, easeOutCubic);
  yield* atWord(T, 'fifth', 9.24, 0.1);
  yield* popIn(cSnap(), 0.4);
  yield* until(DUR);
}));
