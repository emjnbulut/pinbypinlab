/**
 * Uno Ep2 s27 - say it in your own words: why can't we use delay() for the beep rhythm? (pad 3 s: countdown)
 */
import {makeScene2D, Txt} from '@motion-canvas/2d';
import {all, createRef, easeOutBack} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, lit, Countdown, exact, popIn, SeriesTheme as UT, timingUno02, unoDrift, unoHeadline, until} from '../lib/uno';
import {MiniCode} from '../lib/unoCards';
import {FONT} from '../style';

export const TXT = {head: 'Say it in *your* *words*', q: 'Why not delay() for the beeps?'};
const T = timingUno02('explain');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const code = new MiniCode({y: 40, size: 58, text: 'tone(BUZZER_PIN, TONE_HZ);\ndelay(600);\nnoTone(BUZZER_PIN);'});
  const q = createRef<Txt>();
  const ring = new Countdown({x: 0, y: 330, r: 66});
  view.add(<Txt ref={q} y={-250} text={TXT.q} fontFamily={FONT.ui} fontWeight={800} fontSize={64} fill={UT.copperLight} opacity={0} />);
  view.add(code.node());
  view.add(ring.node());
  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());

  yield* h1.in();
  yield* atWord(T, 'why', 2.4, 0.3);
  q().scale(0.8);
  yield* all(q().opacity(1, 0.3), q().scale(1, 0.4, easeOutBack));
  yield* atWord(T, 'delay', 3.4, 0.3);
  yield* popIn(code.panel(), 0.45);
  yield* all(code.code().selection(code.code().findFirstRange(lit('delay(600)')), 0.3));
  yield* until(DUR - 3.2);
  yield* ring.run(3);
  yield* until(DUR);
}));
