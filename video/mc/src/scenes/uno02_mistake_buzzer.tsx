/**
 * Uno Ep2 s26 - active buzzer (one fixed beep) vs passive buzzer (plays whatever note tone() sends).
 */
import {Line, makeScene2D, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, CheckIcon, Chip, exact, popIn, SeriesTheme as UT, timingUno02, unoDrift, unoHeadline, until} from '../lib/uno';
import {BuzzerIcon} from '../lib/uno02';
import {Card} from '../lib/unoCards';
import {FONT} from '../style';

export const TXT = {head: 'Active or *passive*?', a: 'ACTIVE', p: 'PASSIVE (ours)', fixed: 'ONE FIXED BEEP', any: 'ANY NOTE', code: 'tone(8, 1000)'};
const T = timingUno02('mistake_buzzer');
const DUR = T.total;

function square(x0: number, y: number) {
  const pts: [number, number][] = [];
  for (let i = 0; i < 5; i++) pts.push([x0 + i * 60, y - 30], [x0 + i * 60 + 30, y - 30], [x0 + i * 60 + 30, y + 30], [x0 + i * 60 + 60, y + 30], [x0 + i * 60 + 60, y - 30]);
  return pts.slice(0, -1);
}

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());
  const c1 = createRef<Rect>();
  const c2 = createRef<Rect>();
  const fixed = createRef<Rect>();
  const wave = createRef<Line>();
  const notes = [createRef<Rect>(), createRef<Rect>(), createRef<Rect>()];
  view.add(
    <Card refNode={c1} x={-450} y={30} w={800} h={640} color={UT.bad}>
      <BuzzerIcon y={-150} scale={1.0} />
      <Txt y={-10} text={TXT.a} fontFamily={FONT.ui} fontWeight={900} fontSize={64} fill={UT.bad} />
      <Line ref={wave} points={square(-120, 130)} stroke={UT.bad} lineWidth={8} end={0} />
    </Card>,
  );
  view.add(
    <Card refNode={c2} x={450} y={30} w={800} h={640} color={UT.ok}>
      <BuzzerIcon y={-150} scale={1.0} />
      <Txt y={-10} text={TXT.p} fontFamily={FONT.ui} fontWeight={900} fontSize={64} fill={UT.ok} />
      <Chip refNode={notes[0]} text={'262 Hz'} color={UT.pcbLight} solid size={40} x={-220} y={120} hidden />
      <Chip refNode={notes[1]} text={'440 Hz'} color={UT.copperLight} solid size={40} x={0} y={120} hidden />
      <Chip refNode={notes[2]} text={'1000 Hz'} color={UT.ok} solid size={40} x={220} y={120} hidden />
    </Card>,
  );
  view.add(<Chip refNode={fixed} text={TXT.fixed} color={UT.bad} solid size={44} x={-450} y={290} hidden />);
  const any = createRef<Rect>();
  view.add(<Chip refNode={any} text={TXT.any} color={UT.ok} solid size={44} x={450} y={290} hidden />);

  yield* h1.in();
  yield* atWord(T, 'clicks', 1.1, 0.3);
  yield* popIn(c1(), 0.45);
  yield* atWord(T, 'fixed', 2.4, 0.2);
  yield* all(wave().end(1, 0.6), popIn(fixed(), 0.4));
  yield* atWord(T, 'Ours', 5.5, 0.1);
  yield* popIn(c2(), 0.45);
  yield* atWord(T, 'plays', 7.5, 0.2);
  yield* popIn(notes[0](), 0.3);
  yield* atWord(T, 'note', 8.2, 0.1);
  yield* popIn(notes[1](), 0.3);
  yield* atWord(T, 'sends', 8.8, 0.1);
  yield* all(popIn(notes[2](), 0.3), popIn(any(), 0.4));
  yield* until(DUR);
}));
