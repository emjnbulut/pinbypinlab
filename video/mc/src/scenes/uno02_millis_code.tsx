/**
 * Uno Ep2 s20 - the trick: no delay() for the rhythm; with delay the board freezes between beeps
 * and stops measuring. (The sketch has no delay() - the loop keeps running.)
 */
import {Line, makeScene2D, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, easeInOutCubic} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Chip, codeCam, exact, focusLines, IdeWindow, popIn, SeriesTheme as UT, timingUno02, unoDrift, until, windowIn} from '../lib/uno';
import {PARKING_SENSOR} from '../lib/unoSketches';
import {FONT} from '../style';

export const TXT = {head: 'No *delay()*!', frozen: 'FROZEN', measure: 'MEASURE', no: 'NO MEASURING'};
const T = timingUno02('millis_code');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 24, code: PARKING_SENSOR, sketch: 'ParkingSensor', status: 'Arduino Uno on COM3'});
  view.add(ide.node());
  ide.setScroll(62);
  const cam = codeCam(view, [grid]);

  // overlay: timeline of what the board does if we used delay() for the rhythm
  const card = createRef<Rect>();
  const m1 = createRef<Rect>();
  const f1 = createRef<Rect>();
  const strike = createRef<Line>();
  const no = createRef<Rect>();
  view.add(
    <Rect ref={card} x={0} y={110} width={1500} height={420} radius={30} fill={UT.navy2} stroke={UT.copperLight} lineWidth={6} opacity={0} scale={0.6} shadowColor={'rgba(0,0,0,0.6)'} shadowBlur={40}>
      <Txt y={-150} text={'delay(600);'} fontFamily={FONT.code} fontWeight={700} fontSize={84} fill={UT.text} />
      <Line ref={strike} points={[[-230, -150], [230, -150]]} stroke={UT.bad} lineWidth={14} end={0} />
      <Rect ref={m1} x={-560} y={30} width={90} height={110} radius={12} fill={UT.ok} opacity={0} />
      <Rect ref={f1} x={-515} y={30} offsetX={-1} width={0} height={110} radius={12} fill={'#3a4458'} stroke={UT.bad} lineWidth={() => (f1().width() > 6 ? 4 : 0)} />
      <Txt x={-230} y={30} text={TXT.frozen} fontFamily={FONT.ui} fontWeight={900} fontSize={60} fill={UT.bad} opacity={() => Math.min(1, f1().width() / 300)} />
      <Txt x={-560} y={130} text={TXT.measure} fontFamily={FONT.ui} fontWeight={800} fontSize={34} fill={UT.ok} opacity={() => m1().opacity()} />
    </Rect>,
  );
  view.add(<Chip refNode={no} text={TXT.no} color={UT.bad} solid size={48} x={330} y={250} hidden />);

  yield* all(windowIn(ide), focusLines(cam, ide, 62, 69, 1.6, 0.9));
  yield* atWord(T, 'trick', 0.8, 0.2);
  yield* ide.hl(62, 69);
  yield* atWord(T, 'delay', 2.4, 0.3);
  yield* all(popIn(card(), 0.45), strike().end(1, 0.5, easeInOutCubic));
  yield* atWord(T, 'With', 4.6, 0.1);
  yield* all(strike().end(0, 0.01), m1().opacity(1, 0.2));
  yield* atWord(T, 'freeze', 6.1, 0.2);
  yield* all(f1().width(560, 1.0, easeInOutCubic));
  yield* atWord(T, 'stop', 7.5, 0.1);
  yield* popIn(no(), 0.4);
  yield* until(DUR);
}));
