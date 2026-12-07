/**
 * Uno Ep2 s25 - soft things (pillow, sweater) swallow the sound; a hard wall sends it back.
 */
import {Circle, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, linear, waitFor} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Chip, exact, popIn, SeriesTheme as UT, timingUno02, unoDrift, unoHeadline, until} from '../lib/uno';
import {SensorIcon, sendWaves, WaveArc} from '../lib/uno02';
import {FONT} from '../style';

export const TXT = {head: 'Soft things *hide*', pillow: 'PILLOW', wall: 'WALL', none: 'NO ECHO', soft: 'SOFT = SWALLOWS SOUND', hard: 'HARD = ECHO BACK'};
const T = timingUno02('mistake_soft');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());
  const y1 = -190;
  const y2 = 150;
  const s1 = createRef<Node>();
  const s2 = createRef<Node>();
  view.add(<SensorIcon refNode={s1} x={-700} y={y1} scale={0.6} hidden />);
  view.add(<SensorIcon refNode={s2} x={-700} y={y2} scale={0.6} hidden />);
  const pillow = createRef<Rect>();
  const wall = createRef<Rect>();
  view.add(
    <Rect ref={pillow} x={300} y={y1} width={260} height={200} radius={80} fill={'#c9b6e4'} stroke={'#9d86c4'} lineWidth={6} opacity={0} scale={0.6}>
      <Txt text={TXT.pillow} fontFamily={FONT.ui} fontWeight={800} fontSize={44} fill={'#4a3a66'} />
    </Rect>,
  );
  view.add(
    <Rect ref={wall} x={300} y={y2} width={70} height={230} radius={8} fill={'#3a4458'} stroke={UT.metal} lineWidth={5} opacity={0} scale={0.6} />,
  );
  const wlab = createRef<Txt>();
  view.add(<Txt ref={wlab} x={300} y={y2 + 150} text={TXT.wall} fontFamily={FONT.ui} fontWeight={800} fontSize={44} fill={UT.dim} opacity={0} />);
  const a1 = [createRef<Circle>(), createRef<Circle>(), createRef<Circle>()];
  const a2 = [createRef<Circle>(), createRef<Circle>(), createRef<Circle>()];
  const b2 = [createRef<Circle>(), createRef<Circle>(), createRef<Circle>()];
  a1.forEach(r => view.add(<WaveArc refNode={r} y={y1} r={60} />));
  a2.forEach(r => view.add(<WaveArc refNode={r} y={y2} r={60} />));
  b2.forEach(r => view.add(<WaveArc refNode={r} y={y2} r={60} color={UT.pcbLight} />));
  b2.forEach(r => r().rotation(180));
  const none = createRef<Rect>();
  const soft = createRef<Rect>();
  const hard = createRef<Rect>();
  view.add(<Chip refNode={none} text={TXT.none} color={UT.bad} solid size={38} x={-250} y={y1 + 170} hidden />);
  view.add(<Chip refNode={soft} text={TXT.soft} color={UT.bad} solid size={38} x={330} y={y1 + 170} hidden />);
  view.add(<Chip refNode={hard} text={TXT.hard} color={UT.ok} solid size={44} x={-120} y={y2 + 150} hidden />);

  yield* h1.in();
  yield* atWord(T, 'pillow', 2.5, 0.8);
  yield* all(popIn(s1(), 0.4, 0.6), popIn(pillow(), 0.4));
  yield* atWord(T, 'sweater', 3.6, 0.2);
  yield* pillow().scale(1.08, 0.2).to(1, 0.3);
  yield* atWord(T, 'it', 4.6, 0.1);
  yield* sendWaves(a1, -560, 150, 1.0);
  yield* popIn(none(), 0.4);
  yield* atWord(T, 'Soft', 6.6, 0.1);
  yield* all(popIn(soft(), 0.4));
  yield* atWord(T, 'instead', 8.5, 0.2);
  yield* all(popIn(s2(), 0.3, 0.6), popIn(wall(), 0.3), wlab().opacity(1, 0.3));
  yield* sendWaves(a2, -560, 200, 0.6, false);
  yield* all(...a2.map(r => r().opacity(0, 0.1)));
  yield* atWord(T, 'back', 9.7, 0.1);
  yield* all(popIn(hard(), 0.3), sendWaves(b2, 200, -560, 0.5));
  yield* until(DUR);
}));
