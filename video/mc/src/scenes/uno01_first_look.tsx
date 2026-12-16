/**
 * Uno Ep1 s13 - first look at the IDE: check mark, arrow, board box, code page.
 */
import {makeScene2D} from '@motion-canvas/2d';
import {all, delay} from '@motion-canvas/core';
import {addUnoBackdrop, atWord, Callout, exact, IdeWindow, timingUno, unoDrift, until, windowIn} from '../lib/uno';

export const TXT = {verify: 'VERIFY', upload: 'UPLOAD', board: 'BOARD', code: 'YOUR CODE'};
const T = timingUno('first_look');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Select Board'}});
  view.add(ide.node());
  // Reserve a strip below the tab for the toolbar labels.
  ide.setScroll(-4);
  ide.tabTxt().x(-664).fontSize(16);
  const p = ide.pos;
  const cVerify = new Callout({label: TXT.verify, at: [-682, -226], to: [p.verify[0], p.verify[1] + 30], size: 38});
  const cUpload = new Callout({label: TXT.upload, at: [-375, -226], to: [p.upload[0], p.upload[1] + 30], size: 38});
  const cBoard = new Callout({label: TXT.board, at: [-260, -226], to: [p.board[0] + 20, p.board[1] + 30]});
  const cCode = new Callout({label: TXT.code, at: [260, 20], to: [-40, ide.lineY(1)]});
  view.add(cVerify.node());
  cVerify.arrow().points([[-763, -261], [p.verify[0], -277], [p.verify[0], -336]]).arrowSize(16);
  view.add(cUpload.node());
  // Route the arrow below the filename and above VERIFY.
  cUpload.arrow().points([[-426, -261], [-476, -278], [p.upload[0] - 18, -278], [p.upload[0] - 18, -336]]).arrowSize(16);
  view.add(cBoard.node());
  view.add(cCode.node());

  yield* windowIn(ide);
  // "On the left, a check mark and an arrow."
  yield* atWord(T, 'left', 2.0, 0.4);
  yield* ide.codeNode().opacity(0.3, 0.3);
  yield* atWord(T, 'check', 2.9, 0.3);
  yield* all(cVerify.in(), ide.pulse(ide.verify()));
  yield* atWord(T, 'arrow', 3.9, 0.3);
  yield* all(cUpload.in(), ide.pulse(ide.upload()));
  // "Next to them, a box for choosing your board."
  yield* atWord(T, 'box', 6.7, 0.9);
  yield* all(cVerify.out(), cUpload.out());
  yield* atWord(T, 'box', 6.7, 0.3);
  yield* all(cBoard.in(), ide.pulse(ide.boardBox(), 1.06));
  // "The big page in the middle is where your code goes."
  yield* atWord(T, 'big', 8.9, 0.5);
  yield* cBoard.out();
  yield* atWord(T, 'page', 9.2, 0.2);
  yield* all(cCode.in(), ide.codeNode().opacity(1, 0.4));
  yield* until(Math.max(0, DUR - 0.8));
  yield* cCode.out();
  yield* until(DUR);
}));
