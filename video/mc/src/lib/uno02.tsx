/**
 * "Arduino Made Simple" Ep2 (parking sensor) - shared drawing blocks for the MC scenes:
 * sensor / buzzer / clock / traffic-light icons, the three-zone bar, wave arcs, IDE chip helpers.
 */
import {Circle, Line, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, easeInOutCubic, linear, Reference, ThreadGenerator, waitFor} from '@motion-canvas/core';
import {Chip, IdeWindow, SeriesTheme as UT} from './uno';
import {FONT} from '../style';

/** HC-SR04 drawn as icon: blue board, two silver cans. */
export function SensorIcon(props: {refNode?: Reference<Node>; x?: number; y?: number; scale?: number; hidden?: boolean}) {
  const can = (x: number) => (
    <Circle x={x} size={110} fill={'#8d98a8'} stroke={UT.metal} lineWidth={6}>
      <Circle size={70} fill={'#2a313d'} />
      <Circle size={26} fill={'#12161d'} />
    </Circle>
  );
  return (
    <Node ref={props.refNode} x={props.x ?? 0} y={props.y ?? 0} scale={(props.scale ?? 1) * (props.hidden ? 0.6 : 1)} opacity={props.hidden ? 0 : 1}>
      <Rect width={290} height={176} radius={14} fill={UT.pcb} stroke={UT.pcbLight} lineWidth={4} />
      {can(-72)}
      {can(72)}
      <Txt y={-70} text={'HC-SR04'} fontFamily={FONT.ui} fontWeight={800} fontSize={20} fill={UT.text} />
    </Node>
  );
}

/** Passive buzzer seen from above (black can, + mark, hole). */
export function BuzzerIcon(props: {x?: number; y?: number; scale?: number}) {
  return (
    <Node x={props.x ?? 0} y={props.y ?? 0} scale={props.scale ?? 1}>
      <Circle size={170} fill={'#15181e'} stroke={'#3a424f'} lineWidth={6} />
      <Circle size={34} fill={'#07090c'} />
      <Txt x={-52} y={-52} text={'+'} fontFamily={FONT.ui} fontWeight={900} fontSize={42} fill={UT.copperLight} />
    </Node>
  );
}

/** Clock face; the minute hand ref lets scenes spin it. */
export function ClockIcon(props: {refNode?: Reference<Node>; hand?: Reference<Line>; x?: number; y?: number; scale?: number; hidden?: boolean}) {
  return (
    <Node ref={props.refNode} x={props.x ?? 0} y={props.y ?? 0} scale={(props.scale ?? 1) * (props.hidden ? 0.6 : 1)} opacity={props.hidden ? 0 : 1}>
      <Circle size={200} fill={UT.navy} stroke={UT.copperLight} lineWidth={10} />
      <Line points={[[0, 0], [0, -66]]} stroke={UT.text} lineWidth={9} lineCap={'round'} rotation={-60} />
      <Line ref={props.hand} points={[[0, 0], [0, -84]]} stroke={UT.copperLight} lineWidth={7} lineCap={'round'} />
      <Circle size={20} fill={UT.text} />
    </Node>
  );
}

/** Traffic light icon (three lamps). */
export function TrafficLight(props: {x?: number; y?: number; scale?: number}) {
  return (
    <Rect x={props.x ?? 0} y={props.y ?? 0} scale={props.scale ?? 1} width={130} height={310} radius={40} fill={'#10151e'} stroke={UT.line} lineWidth={6}>
      <Circle y={-100} size={80} fill={UT.bad} />
      <Circle y={0} size={80} fill={'#ffd45e'} />
      <Circle y={100} size={80} fill={UT.ok} />
    </Rect>
  );
}

export const ZONE = {red: '#ff5d5d', yellow: '#ffd45e', green: UT.ok} as const;

/** A sound-wave arc (ring segment) at x. */
export function WaveArc(props: {refNode?: Reference<Circle>; x?: number; y?: number; r?: number; color?: string; lw?: number; opacity?: number}) {
  const r = props.r ?? 70;
  return (
    <Circle
      ref={props.refNode}
      x={props.x ?? 0}
      y={props.y ?? 0}
      size={r * 2}
      stroke={props.color ?? UT.copperLight}
      lineWidth={props.lw ?? 10}
      startAngle={-45}
      endAngle={45}
      lineCap={'round'}
      opacity={props.opacity ?? 0}
    />
  );
}

/** Pulse of 3 arcs travelling from x0 to x1 (and fading out at the end unless keep). */
export function* sendWaves(arcs: Reference<Circle>[], x0: number, x1: number, dur: number, fadeEnd = true): ThreadGenerator {
  yield* all(
    ...arcs.map((a, i) =>
      (function* (): ThreadGenerator {
        yield* waitFor(i * dur * 0.14);
        a().x(x0);
        a().opacity(1);
        yield* all(a().x(x1, dur * 0.72, linear), fadeEnd ? (function* () { yield* waitFor(dur * 0.42); yield* a().opacity(0, dur * 0.3); })() : waitFor(0));
      })(),
    ),
  );
}

/** Chip right behind the text `text` on code row `row` (call after ide.setScroll). */
export function chipRight(ide: IdeWindow, row: number, text: string, label: string, color: string, size = 30, gap = 36, dx = 0) {
  const [cx, cy, w] = ide.spanBox(row, text);
  const cw = label.length * size * 0.56 + 56;
  const ref = createRef<Rect>();
  const node = <Chip refNode={ref} text={label} color={color} solid size={size} x={cx + w / 2 + gap + cw / 2 + dx} y={cy} hidden />;
  return {ref, node};
}

/** Chip at an absolute view x on code row `row`. */
export function chipAt(ide: IdeWindow, row: number, x: number, label: string, color: string, size = 30, dy = 0) {
  const ref = createRef<Rect>();
  const node = <Chip refNode={ref} text={label} color={color} solid size={size} x={x} y={ide.lineY(row) + dy} hidden />;
  return {ref, node};
}

/** Instant scroll of the code to a new first line, hidden by a quick cross-fade. */
export function* jumpTo(ide: IdeWindow, line: number): ThreadGenerator {
  yield* ide.edit().opacity(0, 0.12);
  ide.setScroll(line);
  yield* ide.edit().opacity(1, 0.18);
}

export {easeInOutCubic};
