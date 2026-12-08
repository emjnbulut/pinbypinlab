/**
 * Uno Ep3 s18 - Barrier.ino: OPEN_BELOW_CM / CLOSE_ABOVE_CM constants, and CLOSE_DELAY_MS = 2000.
 */
import {makeScene2D} from '@motion-canvas/2d';
import {all} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, codeCam, exact, focusLines, IdeWindow, popIn, SeriesTheme as UT, timingUno03, unoDrift, until, windowIn} from '../lib/uno';
import {chipAt} from '../lib/uno02';
import {BARRIER} from '../lib/unoSketches';

export const TXT = {open: 'OPEN BELOW', close: 'CLOSE ABOVE', wait: 'WAIT 2 s'};
const T = timingUno03('barrier_code');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 24, code: BARRIER, sketch: 'Barrier', status: 'Arduino Uno on COM3'});
  view.add(ide.node());
  ide.setScroll(8);
  const b15 = ide.box(13, 'OPEN_BELOW_CM = 15');
  const b20 = ide.box(14, 'CLOSE_ABOVE_CM = 20');
  const b2s = ide.box(20, 'CLOSE_DELAY_MS = 2000');
  const cOpen = chipAt(ide, 13, 540, TXT.open, UT.ok, 30, -24);   // rows 13 + 14 are adjacent: chips split up/down
  const cClose = chipAt(ide, 14, 540, TXT.close, UT.bad, 30, 24);
  const cWait = chipAt(ide, 20, 540, TXT.wait, UT.copperLight, 34);
  [cOpen, cClose, cWait].forEach(c => view.add(c.node));

  const cam = codeCam(view, [grid]);
  yield* all(windowIn(ide), focusLines(cam, ide, 12, 21, 1.25, 0.9));
  yield* atWord(T, 'those', 0.88, 0.2);
  yield* all(ide.hl(13), ide.showBox(b15()), popIn(cOpen.ref(), 0.35));
  yield* atWord(T, 'two', 1.84, 0.2);
  yield* all(ide.hl(13, 14), ide.showBox(b20()), popIn(cClose.ref(), 0.35));
  yield* atWord(T, 'more', 3.72, 0.1);
  yield* all(cOpen.ref().opacity(0, 0.2), cClose.ref().opacity(0, 0.2), b15().opacity(0, 0.2), b20().opacity(0, 0.2), ide.hl(20), ide.showBox(b2s()));
  yield* atWord(T, 'wait', 6.22, 0.1);
  yield* popIn(cWait.ref(), 0.4);
  yield* until(DUR);
}));
