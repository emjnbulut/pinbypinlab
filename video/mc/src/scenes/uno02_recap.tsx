/**
 * Uno Ep2 s29 - you can now: measure distance with sound, turn it into lights + a beep rhythm, keep the board responsive with millis.
 */
import {Circle, Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, CheckIcon, exact, popIn, SeriesTheme as UT, timingUno02, unoDrift, unoHeadline, until} from '../lib/uno';
import {ClockIcon, SensorIcon, TrafficLight, WaveArc} from '../lib/uno02';
import {Card} from '../lib/unoCards';
import {FONT} from '../style';

export const TXT = {head: 'You can now...', a: 'Measure distance', b: 'Lights + beeps', c: 'Stay responsive'};
const T = timingUno02('recap');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const cards = [createRef<Rect>(), createRef<Rect>(), createRef<Rect>()];
  const body: [string, any][] = [
    [TXT.a, <Node><SensorIcon x={-50} scale={0.7} /><WaveArc x={105} r={40} opacity={1} /><WaveArc x={150} r={70} opacity={0.6} /></Node>],
    [TXT.b, <Node><TrafficLight scale={0.62} /></Node>],
    [TXT.c, <Node><ClockIcon scale={0.9} /></Node>],
  ];
  body.forEach(([t, icon], i) => {
    view.add(
      <Card refNode={cards[i]} x={-600 + i * 600} y={20} w={540} h={470} color={UT.ok}>
        <Node y={-70}>{icon}</Node>
        <Txt y={130} text={t} fontFamily={FONT.ui} fontWeight={800} fontSize={46} fill={UT.text} />
        <Circle x={210} y={-190} size={64} fill={UT.ok}>
          <CheckIcon size={1.3} color={UT.deep} />
        </Circle>
      </Card>,
    );
  });
  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());

  yield* h1.in();
  yield* atWord(T, 'measure', 0.8, 0.3);
  yield* popIn(cards[0](), 0.45);
  yield* atWord(T, 'turn', 2.2, 0.2);
  yield* popIn(cards[1](), 0.45);
  yield* atWord(T, 'keep', 6.7, 0.2);
  yield* popIn(cards[2](), 0.45);
  yield* until(DUR);
}));
