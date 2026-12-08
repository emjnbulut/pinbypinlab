/**
 * Uno Ep3 s29 - you can now: move a servo to any angle, move it smoothly with millis, stop twitching with two limits.
 */
import {Circle, Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {createRef} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, CheckIcon, exact, popIn, SeriesTheme as UT, timingUno03, unoDrift, unoHeadline, until} from '../lib/uno';
import {ClockIcon} from '../lib/uno02';
import {Card} from '../lib/unoCards';
import {DialIcon} from '../lib/uno03';
import {FONT} from '../style';

export const TXT = {head: 'You can now...', a: 'Move a servo to any angle', b: 'Move it smoothly', c: 'Two limits, no twitching'};
const T = timingUno03('recap');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const cards = [createRef<Rect>(), createRef<Rect>(), createRef<Rect>()];
  const twoLines = (
    <Node>
      <Line points={[[-120, 80], [120, 80]]} stroke={UT.line} lineWidth={8} />
      <Line points={[[-50, -70], [-50, 80]]} stroke={UT.ok} lineWidth={10} lineDash={[16, 10]} />
      <Line points={[[50, -70], [50, 80]]} stroke={UT.bad} lineWidth={10} lineDash={[16, 10]} />
      <Txt x={-50} y={-100} text={'15'} fontFamily={FONT.ui} fontWeight={900} fontSize={40} fill={UT.ok} />
      <Txt x={50} y={-100} text={'20'} fontFamily={FONT.ui} fontWeight={900} fontSize={40} fill={UT.bad} />
    </Node>
  );
  const body: [string, any][] = [
    [TXT.a, <Node y={40}><DialIcon r={120} scale={0.9} labels={false} /></Node>],
    [TXT.b, <Node><ClockIcon scale={0.9} /></Node>],
    [TXT.c, twoLines],
  ];
  body.forEach(([t, icon], i) => {
    view.add(
      <Card refNode={cards[i]} x={-600 + i * 600} y={20} w={540} h={470} color={UT.ok}>
        <Node y={-70}>{icon}</Node>
        <Txt y={130} text={t} fontFamily={FONT.ui} fontWeight={800} fontSize={42} fill={UT.text} width={470} textWrap textAlign={'center'} />
        <Circle x={210} y={-190} size={64} fill={UT.ok}>
          <CheckIcon size={1.3} color={UT.deep} />
        </Circle>
      </Card>,
    );
  });
  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());

  yield* h1.in();
  yield* atWord(T, 'move', 0.56, 0.3);
  yield* popIn(cards[0](), 0.45);
  yield* atWord(T, 'move', 2.66, 0.2, 1);
  yield* popIn(cards[1](), 0.45);
  yield* atWord(T, 'keep', 5.26, 0.2);
  yield* popIn(cards[2](), 0.45);
  yield* until(DUR);
}));
