/**
 * Uno Ep2 s28 - during a delay the board does nothing else: it stops measuring and the beeps lag behind the car.
 */
import {makeScene2D, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, easeInOutCubic} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, lit, Chip, exact, popIn, SeriesTheme as UT, timingUno02, unoDrift, unoHeadline, until} from '../lib/uno';
import {MiniCode} from '../lib/unoCards';
import {FONT} from '../style';

export const TXT = {head: 'Because of *delay*', idle: 'DOES NOTHING ELSE', stop: 'NO MEASURING', car: 'CAR', beep: 'BEEP', lag: 'BEEPS LAG BEHIND'};
const T = timingUno02('explain_answer');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const code = new MiniCode({x: -330, y: -200, size: 52, text: 'tone(BUZZER_PIN, TONE_HZ);\ndelay(600);\nnoTone(BUZZER_PIN);'});
  view.add(code.node());
  const idle = createRef<Rect>();
  const stop = createRef<Rect>();
  const lag = createRef<Rect>();
  view.add(<Chip refNode={idle} text={TXT.idle} color={UT.copperLight} solid size={44} x={560} y={-250} hidden />);
  view.add(<Chip refNode={stop} text={TXT.stop} color={UT.bad} solid size={44} x={560} y={-140} hidden />);
  // road: car runs ahead, the beep marker lags
  const car = createRef<Rect>();
  const beep = createRef<Rect>();
  view.add(<Rect x={0} y={250} width={1500} height={8} radius={4} fill={UT.line} />);
  view.add(
    <Rect ref={car} x={-650} y={210} width={190} height={90} radius={26} fill={UT.copper} opacity={0} scale={0.6}>
      <Txt text={TXT.car} fontFamily={FONT.ui} fontWeight={900} fontSize={44} fill={UT.deep} />
    </Rect>,
  );
  view.add(
    <Rect ref={beep} x={-650} y={330} width={190} height={70} radius={20} fill={UT.pcb} opacity={0} scale={0.6}>
      <Txt text={TXT.beep} fontFamily={FONT.ui} fontWeight={900} fontSize={40} fill={UT.text} />
    </Rect>,
  );
  view.add(<Chip refNode={lag} text={TXT.lag} color={UT.bad} solid size={44} x={380} y={330} hidden />);
  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());

  yield* all(h1.in(), popIn(code.panel(), 0.45));
  yield* atWord(T, 'delay', 1.1, 0.1);
  yield* code.code().selection(code.code().findFirstRange(lit('delay(600)')), 0.3);
  yield* atWord(T, 'does', 2.6, 0.2);
  yield* popIn(idle(), 0.4);
  yield* atWord(T, 'stop', 5.2, 0.2);
  yield* popIn(stop(), 0.4);
  yield* atWord(T, 'beeps', 7.4, 0.5);
  yield* all(popIn(car(), 0.3), popIn(beep(), 0.3));
  yield* all(car().x(500, 1.4, easeInOutCubic), beep().x(-150, 1.4, easeInOutCubic), atWord(T, 'behind', 8.5, 0.2));
  yield* popIn(lag(), 0.4);
  yield* until(DUR);
}));
