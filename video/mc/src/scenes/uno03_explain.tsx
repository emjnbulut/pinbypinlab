/**
 * Uno Ep3 s27 - say it in your own words: why does the barrier use two distances instead of one? (pad 3 s: countdown)
 */
import {Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, easeOutBack} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Countdown, exact, popIn, SeriesTheme as UT, timingUno03, unoDrift, unoHeadline, until} from '../lib/uno';
import {LimitLine} from '../lib/uno03';
import {FONT} from '../style';

export const TXT = {head: 'Say it in *your* *words*', q: 'Why two distances, not one?', l15: '15 cm', l20: '20 cm'};
const T = timingUno03('explain');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const q = createRef<Txt>();
  const l15 = createRef<Line>();
  const l20 = createRef<Line>();
  const g20 = createRef<Node>();
  const ring = new Countdown({x: 0, y: 330, r: 66});
  view.add(<Txt ref={q} y={-250} text={TXT.q} fontFamily={FONT.ui} fontWeight={800} fontSize={64} fill={UT.copperLight} opacity={0} />);
  view.add(<Line points={[[-500, 60], [500, 60]]} stroke={UT.line} lineWidth={8} />);
  view.add(<LimitLine line={l15} x={-130} y={60} h={200} label={TXT.l15} />);
  view.add(<Node ref={g20}><LimitLine line={l20} x={130} y={60} h={200} label={TXT.l20} color={UT.bad} /></Node>);
  view.add(ring.node());
  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());

  yield* h1.in();
  yield* atWord(T, 'why', 1.94, 0.3);
  q().scale(0.8);
  yield* all(q().opacity(1, 0.3), q().scale(1, 0.4, easeOutBack));
  yield* atWord(T, 'two', 4.14, 0.3);
  yield* all(l15().end(1, 0.4), l20().end(1, 0.4));
  yield* atWord(T, 'one', 5.6, 0.2);
  yield* g20().opacity(0.25, 0.3);
  yield* until(DUR - 3.2);
  yield* ring.run(3);
  yield* until(DUR);
}));
