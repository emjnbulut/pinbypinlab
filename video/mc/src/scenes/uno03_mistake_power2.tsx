/**
 * Uno Ep3 s25 - the fix: own 5 V supply for the servo, and connect that supply's ground to the Arduino's ground.
 */
import {Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, easeInOutCubic} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Chip, exact, popIn, SeriesTheme as UT, timingUno03, unoDrift, unoHeadline, until} from '../lib/uno';
import {ServoIcon} from '../lib/uno03';
import {FONT} from '../style';

export const TXT = {head: 'Own supply, *common GND*', uno: 'ARDUINO', sup: 'SERVO SUPPLY', v5: '5 V', sig: 'SIGNAL', gnd: 'COMMON GND', gnd1: 'GND', gnd2: 'GND'};
const T = timingUno03('mistake_power2');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());
  const uno = createRef<Rect>();
  const sup = createRef<Rect>();
  const servo = createRef<Node>();
  const sig = createRef<Line>();
  const red = createRef<Line>();
  const gnd = createRef<Line>();
  const cGnd = createRef<Rect>();
  const cV = createRef<Rect>();
  view.add(
    <Rect ref={uno} x={-600} y={110} width={340} height={230} radius={22} fill={UT.pcb} stroke={UT.pcbLight} lineWidth={5} opacity={0} scale={0.6}>
      <Txt text={TXT.uno} fontFamily={FONT.ui} fontWeight={900} fontSize={52} fill={UT.text} />
    </Rect>,
  );
  view.add(
    <Rect ref={sup} x={20} y={-230} width={420} height={150} radius={22} fill={UT.navy} stroke={UT.ok} lineWidth={6} opacity={0} scale={0.6}>
      <Txt text={TXT.sup} fontFamily={FONT.ui} fontWeight={900} fontSize={46} fill={UT.ok} />
    </Rect>,
  );
  view.add(<ServoIcon refNode={servo} x={560} y={110} scale={1.0} hidden />);
  view.add(<Line ref={sig} points={[[-430, 90], [370, 90]]} stroke={'#f0a030'} lineWidth={10} lineCap={'round'} end={0} />);
  view.add(<Line ref={red} points={[[230, -230], [560, -230], [560, 40]]} stroke={'#ff5d5d'} lineWidth={10} lineCap={'round'} end={0} />);
  view.add(<Line ref={gnd} points={[[-190, -230], [-600, -230], [-600, -10]]} stroke={'#b07a50'} lineWidth={10} lineCap={'round'} end={0} />);
  view.add(<Chip refNode={cV} text={TXT.v5} color={UT.ok} solid size={46} x={410} y={-290} hidden />);
  view.add(<Chip refNode={cGnd} text={TXT.gnd} color={UT.copperLight} solid size={50} x={-420} y={-300} hidden />);

  yield* h1.in();
  yield* all(popIn(uno(), 0.4), popIn(servo(), 0.4, 1.0));
  yield* all(sig().end(1, 0.7, easeInOutCubic));
  yield* atWord(T, 'own', 2.36, 0.4);
  yield* popIn(sup(), 0.45);
  yield* all(red().end(1, 0.8, easeInOutCubic), popIn(cV(), 0.4));
  yield* atWord(T, 'connect', 4.28, 0.1);
  yield* gnd().end(1, 1.0, easeInOutCubic);
  yield* atWord(T, 'ground', 6.56, 0.3);
  yield* popIn(cGnd(), 0.4);
  yield* until(DUR);
}));
