/**
 * TURKISH on-screen text copy (for the TR promo Short, 15 Dec 2026) of: Uno Ep3 s16 - a car stops right at 15 cm: the reading flickers 14/15/16, one limit makes the arm twitch.
 */
import {Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, easeInOutCubic, easeInOutSine, linear, loop} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Chip, exact, popIn, SeriesTheme as UT, timingUno03, unoDrift, unoHeadline, until} from '../lib/uno';
import {BarrierIcon, CarIcon} from '../lib/uno03';
import {FONT} from '../style';

export const TXT = {head: 'Ölçüm *titriyor*', lim: 'TEK SINIR: 15 cm', open: 'AÇIK', close: 'KAPALI', cm: ' cm', twitch: 'TİTREME!'};
const T = timingUno03('jitter');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());
  const car = createRef<Node>();
  const card = createRef<Rect>();
  const num = createRef<Txt>();
  const lim = createRef<Rect>();
  const arm = createRef<Node>();
  const bar = createRef<Node>();
  const st = createRef<Rect>();
  const st2 = createRef<Rect>();
  const st3 = createRef<Rect>();
  const tw = createRef<Rect>();
  view.add(<CarIcon refNode={car} x={-560} y={-200} scale={0.8} hidden />);
  view.add(
    <Rect ref={card} x={-340} y={60} width={620} height={330} radius={28} fill={'#12151b'} stroke={'#343d4f'} lineWidth={5} opacity={0} scale={0.6}>
      <Txt y={-120} text={'Mesafe'} fontFamily={FONT.ui} fontWeight={700} fontSize={36} fill={UT.dim} />
      <Txt ref={num} x={-60} y={20} text={'15'} fontFamily={FONT.code} fontWeight={700} fontSize={190} fill={UT.copperLight} />
      <Txt x={150} y={50} text={TXT.cm} fontFamily={FONT.code} fontSize={70} fill={'#d6dce8'} />
    </Rect>,
  );
  view.add(<Chip refNode={lim} text={TXT.lim} color={UT.copperLight} solid size={46} x={-340} y={290} hidden />);
  view.add(<BarrierIcon root={bar} arm={arm} x={380} y={170} scale={0.8} len={300} hidden />);
  view.add(<Chip refNode={st} text={TXT.open} color={UT.ok} solid size={54} x={560} y={-60} hidden />);
  view.add(<Chip refNode={st2} text={TXT.close} color={UT.bad} solid size={54} x={560} y={-60} hidden />);
  view.add(<Chip refNode={st3} text={TXT.open} color={UT.ok} solid size={54} x={560} y={-60} hidden />);
  view.add(<Chip refNode={tw} text={TXT.twitch} color={UT.bad} solid size={64} x={380} y={340} hidden />);

  yield* h1.in();
  yield* atWord(T, 'car', 0.7, 0.2);
  yield* popIn(car(), 0.4, 0.8);
  yield* all(car().x(-380, 1.0, easeInOutCubic), popIn(bar(), 0.4, 0.8));
  yield* atWord(T, 'fifteen', 1.62, 0.1);
  yield* popIn(lim(), 0.4);
  yield* atWord(T, 'flickers', 3.38, 0.2);
  yield* popIn(card(), 0.4);
  yield* atWord(T, 'fourteen', 4.34, 0.1);
  num().text('14');
  yield* num().scale(1.15, 0.1).to(1, 0.2);
  yield* atWord(T, 'fifteen', 5.5, 0.1, 1);
  num().text('15');
  yield* num().scale(1.15, 0.1).to(1, 0.2);
  yield* atWord(T, 'sixteen', 6.22, 0.1);
  num().text('16');
  yield* num().scale(1.15, 0.1).to(1, 0.2);
  // keep flickering while we talk about the arm
  yield loop(Infinity, function* () {
    for (const v of ['15', '14', '15', '16']) {
      num().text(v);
      yield* num().scale(1.1, 0.1).to(1, 0.3);
    }
  });
  yield* atWord(T, 'twitch', 9.38, 0.2);
  yield loop(Infinity, () => arm().rotation(-30, 0.25, easeInOutSine).to(0, 0.25, easeInOutSine));
  yield* popIn(tw(), 0.3);
  yield* atWord(T, 'open', 10.4, 0.1);
  yield* popIn(st(), 0.25);
  yield* atWord(T, 'close', 11.08, 0.1);
  yield* all(st().opacity(0, 0.1), popIn(st2(), 0.25));
  yield* atWord(T, 'open', 12.16, 0.1, 1);
  yield* all(st2().opacity(0, 0.1), popIn(st3(), 0.25));
  yield* until(DUR);
}));
