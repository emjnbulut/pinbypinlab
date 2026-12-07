/**
 * Uno Ep2 s08 - the sensor only looks straight ahead: ~15 degree cone, 2 cm .. 4 m.
 */
import {Circle, Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, easeInOutCubic} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Chip, exact, popIn, SeriesTheme as UT, timingUno02, unoDrift, unoHeadline, until} from '../lib/uno';
import {SensorIcon} from '../lib/uno02';
import {FONT} from '../style';

export const TXT = {head: 'It only looks *straight ahead*', deg: '15°', near: '2 cm', far: '4 m', range: 'RANGE'};
const T = timingUno02('limit');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());
  const sensor = createRef<Node>();
  view.add(<SensorIcon refNode={sensor} x={-690} y={-110} scale={0.8} hidden />);
  // cone: 15 deg total -> half angle 7.5; drawn wider for readability (stylised)
  const cone = createRef<Line>();
  view.add(
    <Line
      ref={cone}
      points={[[-570, -110], [700, -270], [700, 50]]}
      closed
      fill={UT.copperLight + '30'}
      stroke={UT.copperLight}
      lineWidth={5}
      lineDash={[22, 14]}
      opacity={0}
    />,
  );
  const ctr = createRef<Line>();
  view.add(<Line ref={ctr} points={[[-570, -110], [700, -110]]} stroke={UT.copperLight} lineWidth={8} endArrow arrowSize={22} end={0} />);
  const arc = createRef<Circle>();
  view.add(<Circle ref={arc} x={-570} y={-110} size={520} stroke={UT.text} lineWidth={6} startAngle={-14} endAngle={14} opacity={0} />);
  const deg = createRef<Rect>();
  view.add(<Chip refNode={deg} text={TXT.deg} color={UT.copperLight} solid size={60} x={-20} y={-110} hidden />);
  // range bar
  const bar = createRef<Rect>();
  const near = createRef<Rect>();
  const far = createRef<Rect>();
  view.add(<Rect ref={bar} x={0} y={230} width={1400} height={28} radius={14} fill={UT.pcb} opacity={0} scale={[0.1, 1]} />);
  view.add(<Chip refNode={near} text={TXT.near} color={UT.ok} solid size={54} x={-700} y={310} hidden />);
  view.add(<Chip refNode={far} text={TXT.far} color={UT.ok} solid size={54} x={700} y={310} hidden />);
  const rng = createRef<Txt>();
  view.add(<Txt ref={rng} x={0} y={310} text={TXT.range} fontFamily={FONT.ui} fontWeight={800} fontSize={54} fill={UT.dim} opacity={0} />);

  yield* h1.in();
  yield* atWord(T, 'canyon', 0.9, 0.0);
  yield* popIn(sensor(), 0.4, 0.8);
  yield* atWord(T, 'straight', 3.2, 0.2);
  yield* all(ctr().end(1, 0.8, easeInOutCubic));
  yield* atWord(T, 'narrow', 4.7, 0.2);
  yield* all(cone().opacity(1, 0.5));
  yield* atWord(T, 'fifteen', 6.2, 0.2);
  yield* all(arc().opacity(1, 0.3), popIn(deg(), 0.4));
  yield* atWord(T, 'two', 7.9, 0.2);
  yield* all(bar().opacity(1, 0.2), bar().scale([1, 1], 1.0, easeInOutCubic), popIn(near(), 0.4), rng().opacity(1, 0.4));
  yield* atWord(T, 'four', 9.1, 0.2);
  yield* popIn(far(), 0.4);
  yield* until(DUR);
}));
