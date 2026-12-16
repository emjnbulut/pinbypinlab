/**
 * Uno Ep1 s41 - troubleshooting card: not in sync
 */
import {makeScene2D, Node, Rect} from '@motion-canvas/2d';
import {exact, until} from '../lib/uno';
import {timingUno} from '../lib/uno';
import {troubleCard} from '../lib/unoCards';
import {SyncIcon} from '../lib/uno';

export const TXT = {title: 'Not in sync', chips: ['Tools: right board + port?', 'Close other apps, press RESET', 'Pins 0 and 1: nothing attached']};
const T = timingUno('trouble_sync');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  yield troubleCard(view, {
    dur: DUR,
    num: '2',
    title: TXT.title,
    icon: () => <SyncIcon size={1.9} /> as any,
    chips: TXT.chips,
    times: [3.7, 6.8, 11.5],
    pulses: [[1, 9.8], [2, 15.6]],
  });
  // Scale the chip column as a group so its 1.1x pulses still fit after assembly.
  const column = new Node({scale: 0.92});
  const chips = view.children().filter(n => n instanceof Rect && n.layout());
  view.add(column);
  column.add(chips);
  yield* until(DUR);
}));
