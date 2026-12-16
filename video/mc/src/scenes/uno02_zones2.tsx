/**
 * Uno Ep2 s17 - 20..50 cm: yellow + beeps that speed up (map 600 -> 150 ms); < 20 cm: red + one long 1 kHz tone.
 */
import {makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, easeInOutCubic, waitFor} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Chip, exact, popIn, SeriesTheme as UT, timingUno02, unoDrift, unoHeadline, until} from '../lib/uno';
import {ZONE} from '../lib/uno02';
import {ZonesBar} from '../lib/uno02zones';
import {FONT} from '../style';

export const TXT = {head: 'Beeps *speed up*', tone: '1 kHz TONE', slow: 'SLOW', fast: 'FAST'};
const T = timingUno02('zones2');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());
  const bar = new ZonesBar({y: -10});
  view.add(bar.node());
  bar.root().children()[0].x(-815); // keep the sensor icon >= 60 px inside the frame (was 37 px)
  // beep ticks under the yellow zone: gaps shrink 600 -> 150 ms (scaled)
  const gaps = [88, 74, 60, 50, 40, 32, 26, 22];
  const ticks: ReturnType<typeof createRef<Rect>>[] = [];
  let x = -400;
  const xs: number[] = [];
  gaps.forEach(g => { xs.push(x); x += g; });
  xs.push(x);
  xs.forEach(px => {
    const r = createRef<Rect>();
    ticks.push(r);
    view.add(<Rect ref={r} x={px} y={250} width={14} height={90} radius={5} fill={ZONE.yellow} opacity={0} scale={0.5} />);
  });
  const tone = createRef<Rect>();
  const toneChip = createRef<Rect>();
  view.add(<Rect ref={tone} x={-700} y={250} offsetX={-1} width={0} height={90} radius={10} fill={ZONE.red} />);
  view.add(<Chip refNode={toneChip} text={TXT.tone} color={ZONE.red} solid size={52} x={-560} y={350} hidden />);

  bar.seg.red().opacity(0.28); bar.lab.red().opacity(0.6); bar.led.red().opacity(1);
  bar.seg.yellow().opacity(0.28); bar.lab.yellow().opacity(0.6); bar.led.yellow().opacity(1);
  bar.seg.green().opacity(0.28); bar.lab.green().opacity(0.6); bar.led.green().opacity(1);
  bar.led.green().fill(ZONE.green);

  yield* h1.in();
  yield* atWord(T, 'Between', 0.0, 0.0);
  yield* all(bar.off('green', 0.2), bar.on('yellow', 0.35));
  yield* atWord(T, 'beeps', 3.7, 0.1);
  // ticks appear with the shrinking gaps (real rhythm scaled by 1/2)
  const delays = [0.6, 0.5, 0.4, 0.32, 0.25, 0.2, 0.16, 0.13];
  for (let i = 0; i < ticks.length; i++) {
    yield* popIn(ticks[i](), 0.18);
    if (i < delays.length) yield* waitFor(Math.max(0.02, delays[i] - 0.18));
  }
  yield* atWord(T, 'Closer', 6.2, 0.1);
  yield* all(bar.off('yellow', 0.2), bar.on('red', 0.35), ...ticks.map(t => t().opacity(0.25, 0.3)));
  yield* atWord(T, 'one', 9.2, 0.1);
  yield* all(tone().width(280, 1.2, easeInOutCubic), popIn(toneChip(), 0.4));
  yield* until(DUR);
}));
