/**
 * "Arduino Made Simple" Ep3 (automatic barrier) - shared drawing blocks for the MC scenes:
 * SG90 servo icon, barrier (post + striped arm), angle dial, distance axis marker.
 */
import {Circle, Line, Node, Rect, Txt} from '@motion-canvas/2d';
import {createRef, Reference} from '@motion-canvas/core';
import {SeriesTheme as UT} from './uno';
import {FONT} from '../style';

/** SG90 micro servo: blue case, mounting tabs, white horn on the right. */
export function ServoIcon(props: {refNode?: Reference<Node>; x?: number; y?: number; scale?: number; hidden?: boolean}) {
  return (
    <Node ref={props.refNode} x={props.x ?? 0} y={props.y ?? 0} scale={(props.scale ?? 1) * (props.hidden ? 0.6 : 1)} opacity={props.hidden ? 0 : 1}>
      <Rect x={-10} width={290} height={36} radius={8} fill={UT.pcbLight} />
      <Rect x={-30} width={190} height={130} radius={14} fill={UT.pcb} stroke={UT.pcbLight} lineWidth={4} />
      <Circle x={100} size={86} fill={UT.pcb} stroke={UT.pcbLight} lineWidth={4} />
      <Circle x={100} size={54} fill={UT.text} />
      <Rect x={100} y={-34} width={20} height={64} radius={8} fill={UT.text} />
      <Circle x={100} size={14} fill={UT.navy} />
      <Txt x={-70} text={'SG90'} fontFamily={FONT.ui} fontWeight={800} fontSize={34} fill={UT.text} />
      <Line points={[[-125, 20], [-190, 20]]} stroke={'#a9744f'} lineWidth={9} lineCap={'round'} />
      <Line points={[[-125, 0], [-190, 0]]} stroke={'#ff5d5d'} lineWidth={9} lineCap={'round'} />
      <Line points={[[-125, -20], [-190, -20]]} stroke={'#f0a030'} lineWidth={9} lineCap={'round'} />
    </Node>
  );
}

export interface BarrierRefs {
  root?: Reference<Node>;
  arm?: Reference<Node>;
}

/** Barrier: post at (0,0) base, striped arm lying to the right; arm.rotation = -90 means open. */
export function BarrierIcon(props: BarrierRefs & {x?: number; y?: number; scale?: number; len?: number; hidden?: boolean}) {
  const len = props.len ?? 300;
  const n = 6;
  const seg = len / n;
  const stripes: any[] = [];
  for (let i = 0; i < n; i++) stripes.push(<Rect x={i * seg + seg / 2} width={seg} height={30} fill={i % 2 === 0 ? '#f4f4f4' : UT.bad} />);
  return (
    <Node ref={props.root} x={props.x ?? 0} y={props.y ?? 0} scale={(props.scale ?? 1) * (props.hidden ? 0.6 : 1)} opacity={props.hidden ? 0 : 1}>
      <Rect y={10} width={74} height={110} radius={12} fill={'#1a2233'} stroke={UT.line} lineWidth={5} />
      <Node ref={props.arm} y={-20}>{stripes}</Node>
      <Circle y={-20} size={34} fill={UT.copperLight} stroke={UT.deep} lineWidth={5} />
    </Node>
  );
}

/** Half-circle angle dial: servo 0 deg = left, 90 = up, 180 = right. Needle rotation = 180 + angle. */
export function DialIcon(props: {needle?: Reference<Node>; x?: number; y?: number; r?: number; scale?: number; labels?: boolean; hidden?: boolean}) {
  const r = props.r ?? 300;
  const lab = (t: string, x: number, y: number) => <Txt x={x} y={y} text={t} fontFamily={FONT.ui} fontWeight={800} fontSize={44} fill={UT.dim} />;
  return (
    <Node x={props.x ?? 0} y={props.y ?? 0} scale={(props.scale ?? 1) * (props.hidden ? 0.6 : 1)} opacity={props.hidden ? 0 : 1}>
      <Circle size={r * 2} startAngle={180} endAngle={360} stroke={UT.line} lineWidth={22} lineCap={'round'} />
      <Line points={[[-r, 0], [r, 0]]} stroke={UT.line} lineWidth={6} />
      {props.labels === false ? null : (
        <Node>
          {lab('0°', -r - 10, 56)}
          {lab('90°', 0, -r - 60)}
          {lab('180°', r + 10, 56)}
        </Node>
      )}
      <Node ref={props.needle} rotation={180}>
        <Line points={[[0, 0], [r - 20, 0]]} stroke={UT.copperLight} lineWidth={20} lineCap={'round'} />
      </Node>
      <Circle size={44} fill={UT.copperLight} stroke={UT.deep} lineWidth={6} />
    </Node>
  );
}

/** Little toy car (copper box with wheels). */
export function CarIcon(props: {refNode?: Reference<Node>; x?: number; y?: number; scale?: number; hidden?: boolean}) {
  return (
    <Node ref={props.refNode} x={props.x ?? 0} y={props.y ?? 0} scale={(props.scale ?? 1) * (props.hidden ? 0.6 : 1)} opacity={props.hidden ? 0 : 1}>
      <Rect width={190} height={70} radius={22} fill={UT.copper} />
      <Rect y={-44} x={10} width={100} height={46} radius={16} fill={UT.copperLight} />
      <Circle x={-52} y={36} size={44} fill={'#10151e'} stroke={UT.metal} lineWidth={5} />
      <Circle x={52} y={36} size={44} fill={'#10151e'} stroke={UT.metal} lineWidth={5} />
    </Node>
  );
}

/** Vertical limit line with a label above it (e.g. "15 cm"). Returns refs for animating `end`. */
export function LimitLine(props: {line?: Reference<Line>; x: number; y: number; h?: number; color?: string; label: string; size?: number}) {
  const h = props.h ?? 220;
  const col = props.color ?? UT.copperLight;
  return (
    <Node x={props.x} y={props.y}>
      <Line ref={props.line} points={[[0, -h / 2], [0, h / 2]]} stroke={col} lineWidth={10} lineDash={[22, 14]} end={0} />
      <Txt y={-h / 2 - 44} opacity={() => (props.line ? props.line().end() : 1)} text={props.label} fontFamily={FONT.ui} fontWeight={900} fontSize={props.size ?? 52} fill={col} />
    </Node>
  );
}

export {createRef};
