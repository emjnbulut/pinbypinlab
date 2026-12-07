/**
 * Uno Ep2 s07 - echo time in microseconds / 58 = centimeters (the sound goes there AND back).
 */
import {Circle, Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, easeInOutCubic, linear, waitFor} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Chip, exact, popIn, SeriesTheme as UT, timingUno02, unoDrift, unoHeadline, until} from '../lib/uno';
import {SensorIcon} from '../lib/uno02';
import {FONT} from '../style';

export const TXT = {head: 'Time *÷ 58* = distance', us: '1160 µs', div: '÷', k: '58', eq: '=', cm: '20 cm', wall: 'WALL', both: 'THERE + BACK', built: '58 already covers it'};
const T = timingUno02('formula');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());
  // diagram: sensor -> wall, out and back arrows
  const sensor = createRef<Node>();
  view.add(<SensorIcon refNode={sensor} x={-680} y={-170} scale={0.8} hidden />);
  const wall = createRef<Rect>();
  view.add(
    <Rect ref={wall} x={640} y={-170} width={60} height={300} radius={8} fill={'#3a4458'} stroke={UT.metal} lineWidth={4} opacity={0} scale={0.6}>
      <Txt y={0} rotation={-90} text={TXT.wall} fontFamily={FONT.ui} fontWeight={800} fontSize={34} fill={UT.text} />
    </Rect>,
  );
  const out = createRef<Line>();
  const back = createRef<Line>();
  view.add(<Line ref={out} points={[[-480, -215], [600, -215]]} stroke={UT.copperLight} lineWidth={10} endArrow arrowSize={22} end={0} />);
  view.add(<Line ref={back} points={[[600, -125], [-480, -125]]} stroke={UT.pcbLight} lineWidth={10} endArrow arrowSize={22} end={0} />);
  const both = createRef<Rect>();
  view.add(<Chip refNode={both} text={TXT.both} color={UT.copperLight} solid size={40} x={80} y={-170} hidden />);
  // formula row
  const mk = (txt: string, x: number, col: string, w: number, ref: any) => (
    <Rect ref={ref} x={x} y={150} width={w} height={170} radius={30} fill={UT.navy} stroke={col} lineWidth={6} opacity={0} scale={0.6}>
      <Txt text={txt} fontFamily={FONT.ui} fontWeight={900} fontSize={96} fill={col} />
    </Rect>
  );
  const us = createRef<Rect>();
  const div = createRef<Txt>();
  const k = createRef<Rect>();
  const eq = createRef<Txt>();
  const cm = createRef<Rect>();
  const usTxt = createRef<Txt>();
  view.add(
    <Rect ref={us} x={-540} y={150} width={500} height={170} radius={30} fill={UT.navy} stroke={UT.copperLight} lineWidth={6} opacity={0} scale={0.6}>
      <Txt ref={usTxt} text={'0 µs'} fontFamily={FONT.ui} fontWeight={900} fontSize={96} fill={UT.copperLight} />
    </Rect>,
  );
  view.add(<Txt ref={div} x={-220} y={150} text={TXT.div} fontFamily={FONT.ui} fontWeight={900} fontSize={110} fill={UT.text} opacity={0} />);
  view.add(mk(TXT.k, -50, UT.pcbLight, 200, k));
  view.add(<Txt ref={eq} x={140} y={150} text={TXT.eq} fontFamily={FONT.ui} fontWeight={900} fontSize={110} fill={UT.text} opacity={0} />);
  view.add(mk(TXT.cm, 400, UT.ok, 420, cm));
  const built = createRef<Rect>();
  view.add(<Chip refNode={built} text={TXT.built} color={UT.pcbLight} solid size={42} x={0} y={330} hidden />);

  yield* h1.in();
  // "The board measures that time" - sensor + wall, a signal goes out
  yield* atWord(T, 'board', 0.1, 0.0);
  yield* all(popIn(sensor(), 0.4, 0.8), popIn(wall(), 0.4));
  yield* atWord(T, 'time', 1.1, 0.3);
  yield* all(popIn(us(), 0.4), usTxt().text('1160 µs', 1.4, linear));
  // "Divide it by fifty-eight"
  yield* atWord(T, 'Divide', 3.1, 0.1);
  yield* all(div().opacity(1, 0.25));
  yield* atWord(T, 'fifty-eight', 3.9, 0.1);
  yield* popIn(k(), 0.4);
  yield* atWord(T, 'and', 5.0, 0.2);
  yield* eq().opacity(1, 0.25);
  yield* atWord(T, 'centimeters', 5.8, 0.15);
  yield* popIn(cm(), 0.45);
  // "The sound goes there and back"
  yield* atWord(T, 'sound', 7.7, 0.1);
  yield* out().end(1, 0.9, easeInOutCubic);
  yield* atWord(T, 'back', 9.5, 0.5);
  yield* all(back().end(1, 0.9, easeInOutCubic), popIn(both(), 0.4));
  yield* atWord(T, 'already', 11.1, 0.2);
  yield* popIn(built(), 0.4);
  yield* until(DUR);
}));
