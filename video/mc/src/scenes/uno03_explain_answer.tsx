/**
 * Uno Ep3 s28 - answer: near a single limit the reading flickers and the arm twitches; a gap keeps it calm.
 */
import {Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, cancel, createRef, easeInOutCubic, easeInOutSine, loop} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Chip, exact, popIn, SeriesTheme as UT, timingUno03, unoDrift, unoHeadline, until} from '../lib/uno';
import {BarrierIcon, LimitLine} from '../lib/uno03';
import {FONT} from '../style';

export const TXT = {head: 'A gap keeps it *calm*', l15: '15 cm', l20: '20 cm', flick: '14 · 15 · 16', twitch: 'TWITCH!', gap: 'GAP', calm: 'CALM'};
const T = timingUno03('explain_answer');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());
  const l15 = createRef<Line>();
  const l20 = createRef<Line>();
  const band = createRef<Rect>();
  const cFlick = createRef<Rect>();
  const cTw = createRef<Rect>();
  const cGap = createRef<Rect>();
  const cCalm = createRef<Rect>();
  const bar = createRef<Node>();
  const arm = createRef<Node>();
  view.add(<Line points={[[-760, 90], [100, 90]]} stroke={UT.line} lineWidth={8} />);
  view.add(<Rect ref={band} x={-290} y={90} width={250} height={190} fill={UT.copperLight + '30'} opacity={0} />);
  view.add(<LimitLine line={l15} x={-415} y={90} h={220} label={TXT.l15} />);
  view.add(<LimitLine line={l20} x={-165} y={90} h={220} label={TXT.l20} color={UT.bad} />);
  view.add(<BarrierIcon root={bar} arm={arm} x={420} y={160} scale={0.85} len={300} hidden />);
  view.add(<Chip refNode={cFlick} text={TXT.flick} color={UT.copperLight} solid size={52} x={-415} y={-210} hidden />);
  view.add(<Chip refNode={cTw} text={TXT.twitch} color={UT.bad} solid size={56} x={420} y={-90} hidden />);
  view.add(<Chip refNode={cGap} text={TXT.gap} color={UT.copperLight} solid size={46} x={-290} y={290} hidden />);
  view.add(<Chip refNode={cCalm} text={TXT.calm} color={UT.ok} solid size={56} x={420} y={-90} hidden />);

  yield* h1.in();
  yield* atWord(T, 'single', 0.92, 0.2);
  yield* all(l15().end(1, 0.5, easeInOutCubic), popIn(bar(), 0.4, 0.85));
  yield* atWord(T, 'flickers', 2.48, 0.2);
  yield* popIn(cFlick(), 0.35);
  yield* atWord(T, 'arm', 3.74, 0.1);
  const tw = yield loop(Infinity, () => arm().rotation(-35, 0.25, easeInOutSine).to(0, 0.25, easeInOutSine));
  yield* popIn(cTw(), 0.3);
  yield* atWord(T, 'gap', 5.44, 0.2);
  yield* all(l20().end(1, 0.5, easeInOutCubic), band().opacity(1, 0.4), popIn(cGap(), 0.35));
  yield* atWord(T, 'calm', 7.66, 0.3);
  cancel(tw);
  yield* all(cTw().opacity(0, 0.15), cFlick().opacity(0, 0.15), arm().rotation(-90, 0.6, easeInOutCubic), popIn(cCalm(), 0.35));
  yield* until(DUR);
}));
