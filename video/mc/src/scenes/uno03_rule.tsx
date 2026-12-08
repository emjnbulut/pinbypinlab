/**
 * Uno Ep3 s15 - the rule: if something is closer than 15 cm, open.
 */
import {Line, makeScene2D, Node, Rect} from '@motion-canvas/2d';
import {all, createRef, easeInOutCubic} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Chip, exact, popIn, SeriesTheme as UT, timingUno03, unoDrift, unoHeadline, until} from '../lib/uno';
import {SensorIcon} from '../lib/uno02';
import {BarrierIcon, CarIcon, LimitLine} from '../lib/uno03';

export const TXT = {head: 'Closer than *15 cm* = open', lim: '15 cm', open: 'OPEN'};
const T = timingUno03('rule');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());
  const bar = createRef<Node>();
  const arm = createRef<Node>();
  const sensor = createRef<Node>();
  const car = createRef<Node>();
  const line = createRef<Line>();
  const chip = createRef<Rect>();
  view.add(<Rect y={190} width={1700} height={8} radius={4} fill={UT.line} />);
  view.add(<BarrierIcon root={bar} arm={arm} x={540} y={125} scale={0.85} len={300} hidden />);
  view.add(<SensorIcon refNode={sensor} x={-700} y={170} scale={0.6} hidden />);
  view.add(<CarIcon refNode={car} x={380} y={150} hidden />);
  view.add(<LimitLine line={line} x={-330} y={130} h={240} label={TXT.lim} />);
  view.add(<Chip refNode={chip} text={TXT.open} color={UT.ok} solid size={64} x={300} y={-120} hidden />);

  yield* h1.in();
  yield* atWord(T, 'barrier', 0.26, 0.1);
  yield* popIn(bar(), 0.45, 0.85);
  yield* atWord(T, 'rule', 1.58, 0.1);
  yield* popIn(sensor(), 0.4, 0.6);
  yield* atWord(T, 'something', 3.22, 0.2);
  yield* popIn(car(), 0.35);
  yield* atWord(T, 'closer', 3.76, 0.05);
  yield* car().x(-120, 0.6, easeInOutCubic);
  yield* atWord(T, 'fifteen', 4.32, 0.1);
  yield* all(line().end(1, 0.5, easeInOutCubic), car().x(-380, 0.9, easeInOutCubic));
  yield* atWord(T, 'open', 5.48, 0.1);
  yield* all(arm().rotation(-90, 0.9, easeInOutCubic), popIn(chip(), 0.4));
  yield* until(DUR);
}));
