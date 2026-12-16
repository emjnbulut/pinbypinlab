/**
 * TURKISH on-screen text copy (for the TR promo Short, 15 Dec 2026) of: Uno Ep3 s17 - two limits: open below 15, close only above 20 (like an automatic door); a calm arm.
 */
import {Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, easeInOutCubic} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Chip, exact, popIn, SeriesTheme as UT, timingUno03, unoDrift, unoHeadline, until} from '../lib/uno';
import {SensorIcon} from '../lib/uno02';
import {BarrierIcon, CarIcon, LimitLine} from '../lib/uno03';
import {FONT} from '../style';

export const TXT = {head: 'İki *sınır*', l15: '15 cm', l20: '20 cm', open: '15 ALTINDA AÇ', close: '20 ÜSTÜNDE KAPAT', gap: 'OLDUĞU GİBİ KALIR', calm: 'HÂLÂ AÇIK'};
const T = timingUno03('two_limits');
const DUR = T.total;
const X = (cm: number) => -640 + cm * 36; // 15 cm -> -100, 20 cm -> 80

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());
  const sensor = createRef<Node>();
  const axis = createRef<Line>();
  const l15 = createRef<Line>();
  const l20 = createRef<Line>();
  const band = createRef<Rect>();
  const car = createRef<Node>();
  const arm = createRef<Node>();
  const bar = createRef<Node>();
  const cOpen = createRef<Rect>();
  const cClose = createRef<Rect>();
  const cGap = createRef<Rect>();
  const cCalm = createRef<Rect>();
  view.add(<SensorIcon refNode={sensor} x={-790} y={90} scale={0.5} hidden />);
  view.add(<Line ref={axis} points={[[-640, 90], [560, 90]]} stroke={UT.line} lineWidth={8} end={0} />);
  view.add(<Rect ref={band} x={(X(15) + X(20)) / 2} y={90} width={X(20) - X(15)} height={180} fill={UT.copperLight + '30'} opacity={0} />);
  view.add(<LimitLine line={l15} x={X(15)} y={90} h={220} label={TXT.l15} />);
  view.add(<LimitLine line={l20} x={X(20)} y={90} h={220} label={TXT.l20} color={UT.bad} />);
  view.add(<CarIcon refNode={car} x={X(28)} y={150} scale={0.7} hidden />);
  view.add(<BarrierIcon root={bar} arm={arm} x={600} y={-230} scale={0.75} len={280} hidden />);
  view.add(<Chip refNode={cOpen} text={TXT.open} color={UT.ok} solid size={44} x={-330} y={-250} hidden />);
  view.add(<Chip refNode={cClose} text={TXT.close} color={UT.bad} solid size={44} x={190} y={-250} hidden />);
  view.add(<Chip refNode={cGap} text={TXT.gap} color={UT.copperLight} solid size={40} x={-10} y={300} hidden />);
  view.add(<Chip refNode={cCalm} text={TXT.calm} color={UT.ok} solid size={48} x={600} y={-60} hidden />);

  yield* h1.in();
  yield* atWord(T, 'two', 0.92, 0.2);
  yield* all(axis().end(1, 0.7, easeInOutCubic), popIn(sensor(), 0.4, 0.5), popIn(bar(), 0.4, 0.75));
  yield* atWord(T, 'below', 2.6, 0.3);
  yield* all(l15().end(1, 0.5, easeInOutCubic), popIn(cOpen(), 0.35));
  yield* atWord(T, 'above', 5.2, 0.5);
  yield* all(l20().end(1, 0.5, easeInOutCubic), popIn(cClose(), 0.35));
  yield* all(band().opacity(1, 0.4), popIn(cGap(), 0.35));
  yield* atWord(T, 'door', 7.58, 0.3);
  yield* popIn(car(), 0.35, 0.7);
  yield* atWord(T, 'opens', 8.92, 0.1);
  yield* all(car().x(X(12), 1.0, easeInOutCubic), arm().rotation(-90, 0.9, easeInOutCubic));
  yield* atWord(T, "doesn't", 10.94, 0.1);
  yield* all(car().x(X(18), 0.8, easeInOutCubic), popIn(cCalm(), 0.35));
  yield* until(DUR);
}));
