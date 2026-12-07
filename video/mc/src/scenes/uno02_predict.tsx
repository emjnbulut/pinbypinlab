/**
 * Uno Ep2 s14 - hand at 20 cm: what will the Serial Monitor show? (pad 3 s: countdown ring)
 */
import {makeScene2D, Line, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, easeInOutCubic, easeInOutSine, loop} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Chip, Countdown, exact, popIn, SeriesTheme as UT, timingUno02, unoDrift, unoHeadline, until} from '../lib/uno';
import {SensorIcon} from '../lib/uno02';
import {FONT} from '../style';

export const TXT = {head: 'What will the *Serial Monitor* show?', hand: 'HAND', cm: '20 cm', mon: 'Distance: ? cm'};
const T = timingUno02('predict');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());
  const sensor = createRef<Node>();
  const hand = createRef<Rect>();
  const dist = createRef<Line>();
  const chip = createRef<Rect>();
  view.add(<SensorIcon refNode={sensor} x={-690} y={-150} scale={0.8} hidden />);
  view.add(
    <Rect ref={hand} x={-130} y={-150} width={170} height={230} radius={50} fill={'#e0b48f'} stroke={'#b98a65'} lineWidth={6} opacity={0} scale={0.6}>
      <Txt text={TXT.hand} fontFamily={FONT.ui} fontWeight={800} fontSize={40} fill={'#5a3b22'} />
    </Rect>,
  );
  view.add(<Line ref={dist} points={[[-540, -150], [-240, -150]]} stroke={UT.copperLight} lineWidth={9} startArrow endArrow arrowSize={20} end={0} />);
  view.add(<Chip refNode={chip} text={TXT.cm} color={UT.copperLight} solid size={56} x={-390} y={-250} hidden />);
  // serial monitor mock
  const mon = createRef<Rect>();
  const q = createRef<Txt>();
  const ring = new Countdown({x: 640, y: 150, r: 90});
  view.add(
    <Rect ref={mon} x={-100} y={170} width={1000} height={220} radius={20} fill={'#12151b'} stroke={'#343d4f'} lineWidth={5} opacity={0} scale={0.6}>
      <Txt x={-440} y={-80} offsetX={-1} text={'Serial Monitor'} fontFamily={FONT.ui} fontWeight={700} fontSize={32} fill={UT.dim} />
      <Txt x={-440} y={20} offsetX={-1} text={'Distance: '} fontFamily={FONT.code} fontSize={84} fill={'#d6dce8'} />
      <Txt ref={q} x={150} y={20} text={'?'} fontFamily={FONT.ui} fontWeight={900} fontSize={140} fill={UT.copperLight} />
      <Txt x={250} y={20} offsetX={-1} text={' cm'} fontFamily={FONT.code} fontSize={84} fill={'#d6dce8'} />
    </Rect>,
  );
  view.add(ring.node());

  yield* h1.in();
  yield* atWord(T, 'hold', 1.3, 0.2);
  yield* all(popIn(sensor(), 0.4, 0.8), popIn(hand(), 0.4));
  yield* atWord(T, 'twenty', 1.9, 0.1);
  yield* all(dist().end(1, 0.5, easeInOutCubic), popIn(chip(), 0.4));
  yield* atWord(T, 'Serial', 5.1, 0.6);
  yield* popIn(mon(), 0.45);
  yield loop(Infinity, () => q().y(-8, 0.5, easeInOutSine).to(40, 0.5, easeInOutSine));
  yield* until(DUR - 3.2);
  yield* ring.run(3);
  yield* until(DUR);
}));
