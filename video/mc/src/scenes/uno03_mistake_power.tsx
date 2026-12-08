/**
 * Uno Ep3 s24 - restarts / shaking = power problem: servo up to ~800 mA vs ~500 mA from a computer's USB port.
 */
import {Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, easeInOutCubic, easeInOutSine, loop} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Chip, exact, popIn, SeriesTheme as UT, timingUno03, unoDrift, unoHeadline, until} from '../lib/uno';
import {ServoIcon} from '../lib/uno03';
import {FONT} from '../style';

export const TXT = {head: 'Check the *power*', restart: 'BOARD RESTARTS', shake: 'SERVO SHAKES', servo: 'SERVO', usb: 'USB PORT', a800: '800 mA', a500: '500 mA'};
const T = timingUno03('mistake_power');
const DUR = T.total;
const PX = 1.05; // px per mA

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());
  const cR = createRef<Rect>();
  const cS = createRef<Rect>();
  const servo = createRef<Node>();
  const bS = createRef<Rect>();
  const bU = createRef<Rect>();
  const lS = createRef<Txt>();
  const lU = createRef<Txt>();
  const limit = createRef<Line>();
  const rS = createRef<Node>();
  const rU = createRef<Node>();
  view.add(<Chip refNode={cR} text={TXT.restart} color={UT.bad} solid size={46} x={-520} y={-220} hidden />);
  view.add(<ServoIcon refNode={servo} x={40} y={-220} scale={0.6} hidden />);
  view.add(<Chip refNode={cS} text={TXT.shake} color={UT.bad} solid size={46} x={520} y={-220} hidden />);
  const row = (y: number, label: string, ref: any, tref: any, col: string, nref: any) => (
    <Node ref={nref} y={y} opacity={0}>
      <Txt x={-900} offsetX={-1} text={label} fontFamily={FONT.ui} fontWeight={900} fontSize={46} fill={UT.text} />
      <Rect ref={ref} x={-620} offsetX={-1} width={0} height={110} radius={14} fill={col} />
      <Txt ref={tref} x={-620} offsetX={-1} text={''} fontFamily={FONT.ui} fontWeight={900} fontSize={56} fill={UT.text} opacity={0} />
    </Node>
  );
  view.add(row(10, TXT.servo, bS, lS, UT.bad, rS));
  view.add(row(190, TXT.usb, bU, lU, UT.pcbLight, rU));
  view.add(<Line ref={limit} points={[[-620 + 500 * PX, -90], [-620 + 500 * PX, 290]]} stroke={UT.copperLight} lineWidth={8} lineDash={[18, 12]} end={0} />);

  yield* h1.in();
  yield* atWord(T, 'restarts', 0.72, 0.3);
  yield* popIn(cR(), 0.4);
  yield* atWord(T, 'servo', 2.22, 0.3);
  yield* all(popIn(servo(), 0.4, 0.6), popIn(cS(), 0.4));
  yield loop(Infinity, () => servo().x(48, 0.06, easeInOutSine).to(32, 0.06, easeInOutSine));
  yield* atWord(T, 'small', 5.18, 0.1);
  yield* all(rS().opacity(1, 0.3), rU().opacity(1, 0.3));
  yield* atWord(T, 'eight', 6.84, 0.8);
  lS().text(TXT.a800);
  yield* all(bS().width(800 * PX, 1.0, easeInOutCubic), lS().x(-620 + 800 * PX + 20, 1.0, easeInOutCubic), lS().opacity(1, 0.6));
  yield* atWord(T, 'USB', 10.5, 0.3);
  lU().text(TXT.a500);
  yield* all(bU().width(500 * PX, 0.9, easeInOutCubic), lU().x(-620 + 500 * PX + 20, 0.9, easeInOutCubic), lU().opacity(1, 0.6));
  yield* limit().end(1, 0.5, easeInOutCubic);
  yield* until(DUR);
}));
