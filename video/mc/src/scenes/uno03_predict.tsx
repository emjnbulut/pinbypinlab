/**
 * Uno Ep3 s13 - change write(90) to write(45): where will the arm point? (pad 3 s: countdown ring)
 */
import {makeScene2D, Node, Txt} from '@motion-canvas/2d';
import {all, createRef, easeInOutSine, loop} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Countdown, exact, popIn, SeriesTheme as UT, timingUno03, unoDrift, unoHeadline, until} from '../lib/uno';
import {MiniCode} from '../lib/unoCards';
import {DialIcon} from '../lib/uno03';
import {FONT} from '../style';

export const TXT = {head: 'Where will the *arm* point?', was: 'barrierServo.write(90);', now: 'barrierServo.write(45);', q: '?'};
const T = timingUno03('predict');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());
  const code = new MiniCode({x: -380, y: -60, size: 46, text: TXT.was});
  const dial = createRef<Node>();
  const q = createRef<Txt>();
  const needle = createRef<Node>();
  const ring = new Countdown({x: -380, y: 250, r: 80});
  view.add(code.node());
  view.add(<Node ref={dial} x={440} y={200} scale={0.6} opacity={0}><DialIcon r={300} needle={needle} /></Node>);
  view.add(<Txt ref={q} x={440} y={20} text={TXT.q} fontFamily={FONT.ui} fontWeight={900} fontSize={170} fill={UT.copperLight} opacity={0} />);
  view.add(ring.node());
  needle().opacity(0);

  yield* h1.in();
  yield* atWord(T, 'change', 0.94, 0.2);
  yield* popIn(code.panel(), 0.45);
  yield* atWord(T, 'forty-five', 1.7, 0.1);
  code.code().code(TXT.now);
  yield* code.panel().scale(1.06, 0.15).to(1, 0.25);
  yield* atWord(T, 'Where', 2.96, 0.2);
  yield* all(popIn(dial(), 0.45), q().opacity(1, 0.3));
  yield loop(Infinity, () => q().y(-10, 0.5, easeInOutSine).to(40, 0.5, easeInOutSine));
  yield* until(DUR - 3.2);
  yield* ring.run(3);
  yield* until(DUR);
}));
