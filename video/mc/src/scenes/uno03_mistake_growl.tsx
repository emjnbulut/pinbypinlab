/**
 * Uno Ep3 s26 - a servo that growls is pushing against something: lots of current; give the arm room.
 */
import {makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, cancel, createRef, easeInOutCubic, easeInOutSine, loop} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Chip, exact, popIn, SeriesTheme as UT, timingUno03, unoDrift, unoHeadline, until} from '../lib/uno';
import {BarrierIcon} from '../lib/uno03';
import {FONT} from '../style';

export const TXT = {head: 'The servo *growls*', grr: 'GRRRR...', block: 'BLOCKED', cur: 'HIGH CURRENT', room: 'GIVE IT ROOM'};
const T = timingUno03('mistake_growl');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());
  const bar = createRef<Node>();
  const arm = createRef<Node>();
  const block = createRef<Rect>();
  const cGrr = createRef<Rect>();
  const cCur = createRef<Rect>();
  const cRoom = createRef<Rect>();
  const meter = createRef<Rect>();
  // pivot at (-420, 150); arm 300 long; at -45 deg the tip is at about (-208, -62)
  view.add(<BarrierIcon root={bar} arm={arm} x={-420} y={170} scale={1.0} len={300} hidden />);
  view.add(<Rect ref={block} x={-170} y={-150} width={170} height={110} radius={14} fill={'#5a6479'} stroke={UT.metal} lineWidth={5} opacity={0} scale={0.6} />);
  view.add(<Chip refNode={cGrr} text={TXT.grr} color={UT.bad} solid size={60} x={-420} y={-120} hidden />);
  view.add(
    <Rect x={470} y={40} width={300} height={400} radius={26} fill={'#12151b'} stroke={'#343d4f'} lineWidth={5}>
      <Txt y={-175} text={'CURRENT'} fontFamily={FONT.ui} fontWeight={800} fontSize={36} fill={UT.dim} />
      <Rect ref={meter} y={150} offsetY={1} width={110} height={30} radius={10} fill={UT.ok} />
    </Rect>,
  );
  view.add(<Chip refNode={cCur} text={TXT.cur} color={UT.bad} solid size={46} x={470} y={290} hidden />);
  view.add(<Chip refNode={cRoom} text={TXT.room} color={UT.ok} solid size={54} x={-100} y={-300} hidden />);

  yield* h1.in();
  yield* popIn(bar(), 0.4, 1.0);
  yield* atWord(T, 'growls', 0.86, 0.3);
  yield* all(popIn(cGrr(), 0.35), arm().rotation(-6, 0.3, easeInOutCubic));
  yield* atWord(T, 'pushing', 2.06, 0.3);
  yield* all(popIn(block(), 0.35), arm().rotation(-40, 0.9, easeInOutCubic));
  const shake = yield loop(Infinity, () => arm().rotation(-44, 0.07, easeInOutSine).to(-38, 0.07, easeInOutSine));
  yield* atWord(T, 'draws', 4.42, 0.3);
  yield* all(meter().height(270, 0.8, easeInOutCubic), meter().fill(UT.bad, 0.8), popIn(cCur(), 0.4));
  yield* atWord(T, 'room', 6.94, 0.7);
  cancel(shake);
  yield* all(arm().rotation(-90, 0.9, easeInOutCubic), block().x(300, 0.8, easeInOutCubic), block().opacity(0, 0.8), cGrr().opacity(0, 0.2), cCur().opacity(0, 0.2));
  yield* all(meter().height(40, 0.6, easeInOutCubic), meter().fill(UT.ok, 0.6), popIn(cRoom(), 0.4));
  yield* until(DUR);
}));
