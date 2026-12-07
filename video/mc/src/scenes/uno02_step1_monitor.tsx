/**
 * Uno Ep2 s15 - Serial Monitor: "Distance: 20 cm", the number follows the hand, five readings per second.
 */
import {makeScene2D} from '@motion-canvas/2d';
import {all, waitFor} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, codeCam, exact, focusAt, focusReset, IdeWindow, popIn, SeriesTheme as UT, timingUno02, unoDrift, until, windowIn, WY} from '../lib/uno';
import {chipAt} from '../lib/uno02';
import {STEP1_DISTANCE} from '../lib/unoSketches';

export const TXT = {rate: '200 ms = 5 per second'};
const T = timingUno02('step1_monitor');
const DUR = T.total;
// one reading every READ_INTERVAL_MS = 200 ms; the hand holds still, then moves away and back
const READS = [20, 20, 21, 20, 20, 20, 20, 20, 20, 21, 24, 28, 33, 38, 43, 46, 41, 36, 31, 26, 22, 20, 20, 19, 20, 20, 20, 21, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20];

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 24, code: STEP1_DISTANCE, sketch: 'Step1Distance', status: 'Arduino Uno on COM3', baud: '9600 baud'});
  view.add(ide.node());
  ide.setMonitorOpen();
  ide.setScroll(3);
  const bInt = ide.box(6, '200');
  const c = chipAt(ide, 7, -330, TXT.rate, UT.copperLight, 32, 24);
  view.add(c.node);
  const cam = codeCam(view, [grid]);

  const shown: string[] = [];
  yield (function* () {
    for (const v of READS) {
      shown.push(`Distance: ${v} cm`);
      ide.monitorLines(...shown.slice(-4));
      yield* waitFor(0.2);
    }
  })();
  yield* all(windowIn(ide), focusAt(cam, -400, 250 + WY + 20, 1.7, 0.8));
  yield* atWord(T, 'five', 4.9, 0.8);
  yield* all(focusAt(cam, -400, ide.lineY(6), 1.7, 0.7));
  yield* all(ide.showBox(bInt()), popIn(c.ref(), 0.35));
  yield* until(DUR);
}));
