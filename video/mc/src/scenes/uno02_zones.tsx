/**
 * Uno Ep2 s16 - three zones like a traffic light; farther than 50 cm = green, silence.
 */
import {makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Chip, exact, popIn, SeriesTheme as UT, timingUno02, unoDrift, unoHeadline, until} from '../lib/uno';
import {TrafficLight, ZONE} from '../lib/uno02';
import {ZonesBar} from '../lib/uno02zones';

export const TXT = {head: 'Three *zones*', silent: 'SILENT'};
const T = timingUno02('zones');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());
  const bar = new ZonesBar({y: -10});
  view.add(bar.node());
  bar.root().children()[0].x(-815); // keep the sensor icon >= 60 px inside the frame (was 37 px)
  const tl = createRef<Node>();
  view.add(
    <Node ref={tl} x={760} y={-330} opacity={0} scale={0.6}>
      <TrafficLight scale={0.55} />
    </Node>,
  );
  const silent = createRef<Rect>();
  view.add(<Chip refNode={silent} text={TXT.silent} color={ZONE.green} solid size={64} x={350} y={260} hidden />);

  yield* h1.in();
  yield* atWord(T, 'Split', 1.6, 0.1);
  yield* bar.show('red', 0.3);
  yield* bar.show('yellow', 0.3);
  yield* bar.show('green', 0.3);
  yield* atWord(T, 'traffic', 5.5, 0.2);
  yield* popIn(tl(), 0.45, 1);
  yield* atWord(T, 'Farther', 6.8, 0.1);
  yield* bar.on('green', 0.4);
  yield* atWord(T, 'silence', 9.8, 0.2);
  yield* popIn(silent(), 0.4);
  yield* until(DUR);
}));
