/**
 * Ep2 zones bar: distance axis split into red (<20), yellow (20-50), green (>50) with LEDs above and labels below.
 */
import {Circle, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, easeOutBack, ThreadGenerator} from '@motion-canvas/core';
import {SeriesTheme as UT} from './uno';
import {SensorIcon, ZONE} from './uno02';
import {FONT} from '../style';

type Z = 'red' | 'yellow' | 'green';
// 14 px per cm, axis starts at x = -700 (0 cm)
const SEG: Record<Z, {x0: number; x1: number; label: string; led: string}> = {
  red: {x0: -700, x1: -420, label: '< 20 cm', led: ZONE.red},
  yellow: {x0: -420, x1: 0, label: '20 - 50 cm', led: ZONE.yellow},
  green: {x0: 0, x1: 700, label: '> 50 cm', led: ZONE.green},
};
const ORDER: Z[] = ['red', 'yellow', 'green'];

export class ZonesBar {
  public readonly seg: Record<Z, ReturnType<typeof createRef<Rect>>> = {red: createRef<Rect>(), yellow: createRef<Rect>(), green: createRef<Rect>()};
  public readonly led: Record<Z, ReturnType<typeof createRef<Circle>>> = {red: createRef<Circle>(), yellow: createRef<Circle>(), green: createRef<Circle>()};
  public readonly lab: Record<Z, ReturnType<typeof createRef<Txt>>> = {red: createRef<Txt>(), yellow: createRef<Txt>(), green: createRef<Txt>()};
  public readonly root = createRef<Node>();
  public constructor(private readonly o: {y?: number} = {}) {}

  public node() {
    const y = this.o.y ?? -20;
    return (
      <Node ref={this.root} y={y}>
        <SensorIcon x={-850} y={0} scale={0.5} />
        {ORDER.map(z => {
          const s = SEG[z];
          const cx = (s.x0 + s.x1) / 2;
          return (
            <Node>
              <Rect ref={this.seg[z]} x={cx} y={0} width={s.x1 - s.x0 - 8} height={110} radius={14} fill={s.led} opacity={0} />
              <Circle ref={this.led[z]} x={cx} y={-130} size={84} fill={'#10151e'} stroke={s.led} lineWidth={6} opacity={0} />
              <Txt ref={this.lab[z]} x={cx} y={96} text={s.label} fontFamily={FONT.ui} fontWeight={800} fontSize={58} fill={s.led} opacity={0} />
            </Node>
          );
        })}
      </Node>
    );
  }
  /** Segment + label visible but dim. */
  public *show(z: Z, dur = 0.35): ThreadGenerator {
    yield* all(this.seg[z]().opacity(0.28, dur), this.lab[z]().opacity(0.6, dur), this.led[z]().opacity(1, dur));
  }
  /** Light the zone: full colour, LED on. */
  public *on(z: Z, dur = 0.3): ThreadGenerator {
    yield* all(
      this.seg[z]().opacity(1, dur),
      this.lab[z]().opacity(1, dur),
      this.led[z]().opacity(1, dur),
      this.led[z]().fill(SEG[z].led, dur),
      this.seg[z]().scale(1.05, dur / 2, easeOutBack).to(1, dur),
    );
  }
  public *off(z: Z, dur = 0.25): ThreadGenerator {
    yield* all(this.seg[z]().opacity(0.28, dur), this.lab[z]().opacity(0.6, dur), this.led[z]().fill('#10151e', dur));
  }
}
export {UT};
