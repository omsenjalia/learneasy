import React, {useRef, useState} from 'react';
import {useLabels, type LabelSet} from '../common/labels';
import styles from './styles.module.css';

type Labels = {
  rotate: string;
  first: string;
  third: string;
  front: string;
  top: string;
  side: string;
  angle: string;
};

const LABELS: LabelSet<Labels> = {
  en: {
    rotate: 'Drag the object to turn it',
    first: 'First angle',
    third: 'Third angle',
    front: 'Front view',
    top: 'Top view',
    side: 'Side view',
    angle: 'Projection method',
  },
  hi: {
    rotate: 'वस्तु को घुमाने के लिए खींचें',
    first: 'प्रथम कोण',
    third: 'तृतीय कोण',
    front: 'सामने का दृश्य',
    top: 'ऊपर का दृश्य',
    side: 'बगल का दृश्य',
    angle: 'प्रक्षेपण विधि',
  },
  gu: {
    rotate: 'વસ્તુને ફેરવવા માટે ખેંચો',
    first: 'પ્રથમ કોણ',
    third: 'તૃતીય કોણ',
    front: 'સામેનું દૃશ્ય',
    top: 'ઉપરનું દૃશ્ય',
    side: 'બાજુનું દૃશ્ય',
    angle: 'પ્રક્ષેપણ પદ્ધતિ',
  },
};

type Box = {w: number; h: number; d: number; x: number; y: number; z: number};

// An L-shaped block: a 3 x 1 x 2 base with a 1 x 3 x 1 upright at the back left.
const BLOCKS: Box[] = [
  {w: 3, h: 1, d: 2, x: 0, y: 0, z: 0},
  {w: 1, h: 3, d: 1, x: 0, y: 1, z: 1},
];

const FACE_INDEX: number[][] = [
  [0, 1, 5, 4],
  [1, 2, 6, 5],
  [2, 3, 7, 6],
  [3, 0, 4, 7],
  [4, 5, 6, 7],
  [0, 3, 2, 1],
];

function corners(b: Box): [number, number, number][] {
  return [
    [b.x, b.y, b.z],
    [b.x + b.w, b.y, b.z],
    [b.x + b.w, b.y, b.z + b.d],
    [b.x, b.y, b.z + b.d],
    [b.x, b.y + b.h, b.z],
    [b.x + b.w, b.y + b.h, b.z],
    [b.x + b.w, b.y + b.h, b.z + b.d],
    [b.x, b.y + b.h, b.z + b.d],
  ];
}

/**
 * A 3D object beside its front, top and side views.
 * Views are drawn from the real dimensions, so every line is geometrically correct.
 * Drag the object to turn it; switch between first-angle and third-angle layout.
 */
export default function Projections(): React.JSX.Element {
  const labels = useLabels(LABELS);
  const [yaw, setYaw] = useState(0.7);
  const [thirdAngle, setThirdAngle] = useState(false);
  const drag = useRef<{x: number; yaw: number} | null>(null);

  const scale = 38;
  const elevation = 0.5;
  const centre = [1.5, 1, 1];

  const project = ([x, y, z]: [number, number, number]): [number, number, number] => {
    const px = x - centre[0];
    const py = y - centre[1];
    const pz = z - centre[2];
    const cosY = Math.cos(yaw);
    const sinY = Math.sin(yaw);
    const x1 = px * cosY - pz * sinY;
    const z1 = px * sinY + pz * cosY;
    const cosE = Math.cos(elevation);
    const sinE = Math.sin(elevation);
    const y2 = py * cosE - z1 * sinE;
    const z2 = py * sinE + z1 * cosE;
    return [x1 * scale, -y2 * scale, z2];
  };

  const faces = BLOCKS.flatMap((box) => {
    const pts = corners(box);
    return FACE_INDEX.map((face) => {
      const poly = face.map((i) => pts[i]);
      const depth =
        poly.reduce((sum, p) => sum + (p[0] - centre[0]) * Math.sin(yaw) + (p[2] - centre[2]) * Math.cos(yaw), 0) / 4;
      return {poly, depth};
    });
  }).sort((a, b) => a.depth - b.depth);

  const onPointerDown = (event: React.PointerEvent<SVGSVGElement>) => {
    (event.target as Element).setPointerCapture?.(event.pointerId);
    drag.current = {x: event.clientX, yaw};
  };
  const onPointerMove = (event: React.PointerEvent<SVGSVGElement>) => {
    if (!drag.current) return;
    setYaw(drag.current.yaw - (event.clientX - drag.current.x) * 0.01);
  };
  const onPointerUp = () => {
    drag.current = null;
  };

  // One small SVG per view, drawn in real dimensions (units = object units).
  const views = {
    front: BLOCKS.map((b, i) => <rect key={i} x={b.x} y={4 - b.y - b.h} width={b.w} height={b.h} />),
    top: BLOCKS.map((b, i) => <rect key={i} x={b.x} y={b.z} width={b.w} height={b.d} />),
    side: BLOCKS.map((b, i) => <rect key={i} x={b.z} y={4 - b.y - b.h} width={b.d} height={b.h} />),
  };

  const viewBoxes = {
    front: '0 0 3 4',
    top: '0 0 3 2',
    side: '0 0 2 4',
  };

  const View = ({name}: {name: 'front' | 'top' | 'side'}) => (
    <div className={styles.viewBox}>
      <svg
        viewBox={viewBoxes[name]}
        className={styles.view}
        role="img"
        aria-label={labels[name]}>
        <g fill="none" stroke="currentColor" strokeWidth="1.4" strokeLinejoin="round" vectorEffect="non-scaling-stroke">
          {views[name]}
        </g>
      </svg>
      <span className={styles.viewLabel}>{labels[name]}</span>
    </div>
  );

  return (
    <figure className={styles.projections}>
      <div className={styles.toolbar}>
        <div className={styles.segmented} role="group" aria-label={labels.angle}>
          <button
            type="button"
            className={thirdAngle ? styles.segment : styles.segmentActive}
            aria-pressed={!thirdAngle}
            onClick={() => setThirdAngle(false)}>
            {labels.first}
          </button>
          <button
            type="button"
            className={thirdAngle ? styles.segmentActive : styles.segment}
            aria-pressed={thirdAngle}
            onClick={() => setThirdAngle(true)}>
            {labels.third}
          </button>
        </div>
        <span className={styles.hint}>{labels.rotate}</span>
      </div>

      <svg
        viewBox="0 0 360 250"
        className={`${styles.canvas} ${styles.object}`}
        aria-label={labels.rotate}
        role="img"
        onPointerDown={onPointerDown}
        onPointerMove={onPointerMove}
        onPointerUp={onPointerUp}
        onPointerCancel={onPointerUp}>
        <g transform="translate(180 125)">
          {faces.map((face, index) => {
            const shade = 30 + Math.min(Math.max((face.depth + 2) * 9, 0), 55);
            return (
              <polygon
                key={index}
                points={face.poly.map((p) => project(p).slice(0, 2).join(',')).join(' ')}
                style={{
                  fill: `color-mix(in srgb, var(--ifm-color-primary) ${shade + 15}%, var(--ifm-background-surface-color))`,
                  stroke: 'var(--ifm-color-primary-darkest)',
                  strokeWidth: 1,
                  strokeLinejoin: 'round',
                }}
              />
            );
          })}
        </g>
      </svg>

      <div className={thirdAngle ? styles.thirdLayout : styles.firstLayout}>
        <div className={styles.areaFront}>
          <View name="front" />
        </div>
        <div className={styles.areaTop}>
          <View name="top" />
        </div>
        <div className={styles.areaSide}>
          <View name="side" />
        </div>
      </div>
    </figure>
  );
}
