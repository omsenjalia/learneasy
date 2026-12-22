import React, {useEffect, useMemo, useRef, useState} from 'react';
import {evaluate, type Complex} from '../common/expression';
import {useLabels, type LabelSet} from '../common/labels';
import LazyMount from '../common/LazyMount';
import styles from './styles.module.css';

type Props = {
  /** One formula or a list of formulas, e.g. "x^2 - 2" or ["sin(x)", "2x + 1"]. */
  expr: string | string[];
  /** Plot complex points instead of curves, e.g. ["1+2i", "3-1i"]. */
  points?: string[];
  xMin?: number;
  xMax?: number;
  yMin?: number;
  yMax?: number;
  /** Plot height in pixels. Defaults to a phone-friendly 340. */
  height?: number;
};

type Labels = {
  zoomIn: string;
  zoomOut: string;
  reset: string;
  formula: string;
  invalid: string;
  canvas: string;
  loading: string;
};

const LABELS: LabelSet<Labels> = {
  en: {
    zoomIn: 'Zoom in',
    zoomOut: 'Zoom out',
    reset: 'Reset view',
    formula: 'Formula',
    invalid: 'This formula cannot be read. Check the spelling.',
    canvas: 'Graph. Drag to move, pinch or scroll to zoom.',
    loading: 'Graph loads here as you scroll to it.',
  },
  hi: {
    zoomIn: 'ज़ूम इन करें',
    zoomOut: 'ज़ूम आउट करें',
    reset: 'वापस पहले जैसा करें',
    formula: 'सूत्र',
    invalid: 'यह सूत्र पढ़ा नहीं जा सका। वर्तनी जाँचें।',
    canvas: 'ग्राफ़। खींचकर घुमाएँ, पिंच या स्क्रॉल से ज़ूम करें।',
    loading: 'स्क्रॉल करने पर यहाँ ग्राफ़ दिखेगा।',
  },
  gu: {
    zoomIn: 'ઝૂમ ઇન કરો',
    zoomOut: 'ઝૂમ આઉટ કરો',
    reset: 'પહેલાં જેવું કરો',
    formula: 'સૂત્ર',
    invalid: 'આ સૂત્ર વાંચી શકાયું નહીં. જોડણી તપાસો.',
    canvas: 'ગ્રાફ. ખેંચીને ખસેડો, પિંચ અથવા સ્ક્રોલથી ઝૂમ કરો.',
    loading: 'સ્ક્રોલ કરતાં અહીં ગ્રાફ દેખાશે.',
  },
};

const COLORS = ['#0d6e5c', '#1d6fd6', '#c0392b', '#a86a00', '#7b3fb3'];

const toNumber = (value: number | undefined, fallback: number): number =>
  typeof value === 'number' && Number.isFinite(value) ? value : fallback;

/**
 * Interactive function and complex-plane plot.
 * Drag to pan, pinch or scroll (mouse wheel) to zoom, buttons for keyboard users.
 * Formulas are text, evaluated by a small safe parser (no eval).
 */
export default function Graph(props: Props): React.JSX.Element {
  const labels = useLabels(LABELS);
  const height = toNumber(props.height, 340);
  // Heavier components only start once they scroll into view (slow phones, mobile data).
  return (
    <LazyMount height={height + 110} label={labels.loading}>
      <GraphCanvas {...props} />
    </LazyMount>
  );
}

function GraphCanvas({
  expr,
  points,
  xMin,
  xMax,
  yMin,
  yMax,
  height: heightProp,
}: Props): React.JSX.Element {
  const labels = useLabels(LABELS);
  const height = toNumber(heightProp, 340);
  const formulas = useMemo(
    () => (Array.isArray(expr) ? expr : [expr]).filter((f) => f.trim() !== ''),
    [expr],
  );
  const complexPoints = useMemo(() => points ?? [], [points]);

  const initial = useMemo(
    () => ({
      xMin: toNumber(xMin, -5),
      xMax: toNumber(xMax, 5),
      yMin: toNumber(yMin, -5),
      yMax: toNumber(yMax, 5),
    }),
    [xMin, xMax, yMin, yMax],
  );

  const [view, setView] = useState(initial);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const [badFormula, setBadFormula] = useState(false);

  useEffect(() => setView(initial), [initial]);

  // Check every formula once so a typo shows a clear message, not a blank plot.
  useEffect(() => {
    let ok = true;
    for (const f of formulas) {
      try {
        evaluate(f, {x: {re: 0, im: 0}});
      } catch {
        ok = false;
      }
    }
    for (const p of complexPoints) {
      try {
        evaluate(p);
      } catch {
        ok = false;
      }
    }
    setBadFormula(!ok);
  }, [formulas, complexPoints]);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return undefined;
    const ctx = canvas.getContext('2d');
    if (!ctx) return undefined;

    const draw = () => {
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const width = canvas.clientWidth;
      const cssHeight = canvas.clientHeight;
      canvas.width = Math.round(width * dpr);
      canvas.height = Math.round(cssHeight * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, width, cssHeight);

      const dark = document.documentElement.dataset.theme === 'dark';
      const gridColor = dark ? '#2a3742' : '#e2e7ea';
      const axisColor = dark ? '#8aa0b0' : '#5a6a78';
      const textColor = dark ? '#b3c0cc' : '#4a5568';

      const {xMin: xa, xMax: xb, yMin: ya, yMax: yb} = view;
      const sx = (x: number) => ((x - xa) / (xb - xa)) * width;
      const sy = (y: number) => cssHeight - ((y - ya) / (yb - ya)) * cssHeight;

      // Grid at a "nice" step so labels stay readable.
      const stepFor = (range: number) => {
        const rough = range / 8;
        const power = 10 ** Math.floor(Math.log10(rough));
        const candidate = [1, 2, 5, 10].find((m) => m * power >= rough) ?? 10;
        return candidate * power;
      };
      const stepX = stepFor(xb - xa);
      const stepY = stepFor(yb - ya);

      ctx.lineWidth = 1;
      ctx.strokeStyle = gridColor;
      ctx.beginPath();
      for (let x = Math.ceil(xa / stepX) * stepX; x <= xb; x += stepX) {
        const px = Math.round(sx(x)) + 0.5;
        ctx.moveTo(px, 0);
        ctx.lineTo(px, cssHeight);
      }
      for (let y = Math.ceil(ya / stepY) * stepY; y <= yb; y += stepY) {
        const py = Math.round(sy(y)) + 0.5;
        ctx.moveTo(0, py);
        ctx.lineTo(width, py);
      }
      ctx.stroke();

      // Axes
      ctx.strokeStyle = axisColor;
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      if (ya <= 0 && yb >= 0) {
        const py = Math.round(sy(0)) + 0.5;
        ctx.moveTo(0, py);
        ctx.lineTo(width, py);
      }
      if (xa <= 0 && xb >= 0) {
        const px = Math.round(sx(0)) + 0.5;
        ctx.moveTo(px, 0);
        ctx.lineTo(px, cssHeight);
      }
      ctx.stroke();

      // Tick labels
      ctx.fillStyle = textColor;
      ctx.font = '11px system-ui, sans-serif';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'top';
      for (let x = Math.ceil(xa / stepX) * stepX; x <= xb; x += stepX) {
        if (Math.abs(x) < stepX / 2) continue;
        // Keep labels fully inside the box, never half cut off at the edges.
        const labelX = Math.min(Math.max(sx(x), 14), width - 14);
        const labelY = Math.min(Math.max(sy(0) + 3, 2), cssHeight - 15);
        ctx.fillText(`${Number(x.toFixed(6))}`, labelX, labelY);
      }
      ctx.textAlign = 'right';
      ctx.textBaseline = 'middle';
      for (let y = Math.ceil(ya / stepY) * stepY; y <= yb; y += stepY) {
        if (Math.abs(y) < stepY / 2) continue;
        const labelY = Math.min(Math.max(sy(y), 7), cssHeight - 7);
        ctx.fillText(`${Number(y.toFixed(6))}`, Math.min(Math.max(sx(0) - 4, 24), width - 2), labelY);
      }

      // Curves
      const samples = Math.min(1200, Math.max(400, Math.round(width)));
      formulas.forEach((formula, index) => {
        ctx.strokeStyle = COLORS[index % COLORS.length];
        ctx.lineWidth = 2;
        ctx.beginPath();
        let penDown = false;
        for (let k = 0; k <= samples; k += 1) {
          const x = xa + ((xb - xa) * k) / samples;
          let value: Complex;
          try {
            value = evaluate(formula, {x: {re: x, im: 0}});
          } catch {
            penDown = false;
            continue;
          }
          if (!Number.isFinite(value.re) || !Number.isFinite(value.im) || Math.abs(value.im) > 1e-9) {
            penDown = false;
            continue;
          }
          const py = sy(value.re);
          if (py < -cssHeight * 2 || py > cssHeight * 3) {
            penDown = false;
            continue;
          }
          if (penDown) ctx.lineTo(sx(x), py);
          else {
            ctx.moveTo(sx(x), py);
            penDown = true;
          }
        }
        ctx.stroke();
      });

      // Complex points
      if (complexPoints.length > 0) {
        ctx.fillStyle = COLORS[3];
        for (const p of complexPoints) {
          try {
            const z = evaluate(p);
            ctx.beginPath();
            ctx.arc(sx(z.re), sy(z.im), 4, 0, Math.PI * 2);
            ctx.fill();
          } catch {
            /* handled by the formula warning above */
          }
        }
      }
    };

    // Draw now, then again on the next frame. A hidden tab (background tab,
    // restored session) never runs requestAnimationFrame, so draw straight
    // away or the plot would stay blank.
    let pending = 0;
    const schedule = () => {
      draw();
      window.clearTimeout(pending);
      pending = window.setTimeout(draw, 120);
    };
    schedule();

    const observer = new ResizeObserver(schedule);
    observer.observe(canvas);
    const themeObserver = new MutationObserver(schedule);
    themeObserver.observe(document.documentElement, {attributes: true, attributeFilter: ['data-theme']});

    return () => {
      window.clearTimeout(pending);
      observer.disconnect();
      themeObserver.disconnect();
    };
  }, [view, formulas, complexPoints]);

  // Pan with drag, zoom with wheel or pinch.
  const pointers = useRef(new Map<number, {x: number; y: number}>());
  const pinchStart = useRef<{distance: number; view: typeof view} | null>(null);

  const zoomAt = (factor: number, cx = 0.5, cy = 0.5) => {
    setView((v) => {
      const xc = v.xMin + (v.xMax - v.xMin) * cx;
      const yc = v.yMax - (v.yMax - v.yMin) * cy;
      const halfW = ((v.xMax - v.xMin) / 2) * factor;
      const halfH = ((v.yMax - v.yMin) / 2) * factor;
      return {xMin: xc - halfW, xMax: xc + halfW, yMin: yc - halfH, yMax: yc + halfH};
    });
  };

  const onPointerDown = (event: React.PointerEvent<HTMLCanvasElement>) => {
    (event.target as Element).setPointerCapture?.(event.pointerId);
    pointers.current.set(event.pointerId, {x: event.clientX, y: event.clientY});
    if (pointers.current.size === 2) {
      const [a, b] = [...pointers.current.values()];
      pinchStart.current = {distance: Math.hypot(a.x - b.x, a.y - b.y), view};
    }
  };

  const onPointerMove = (event: React.PointerEvent<HTMLCanvasElement>) => {
    const previous = pointers.current.get(event.pointerId);
    if (!previous) return;
    pointers.current.set(event.pointerId, {x: event.clientX, y: event.clientY});

    if (pointers.current.size === 2 && pinchStart.current) {
      const [a, b] = [...pointers.current.values()];
      const distance = Math.hypot(a.x - b.x, a.y - b.y);
      if (pinchStart.current.distance > 0) {
        const factor = pinchStart.current.distance / distance;
        const start = pinchStart.current.view;
        setView({
          xMin: start.xMin * factor + (1 - factor) * ((start.xMin + start.xMax) / 2),
          xMax: start.xMax * factor + (1 - factor) * ((start.xMin + start.xMax) / 2),
          yMin: start.yMin * factor + (1 - factor) * ((start.yMin + start.yMax) / 2),
          yMax: start.yMax * factor + (1 - factor) * ((start.yMin + start.yMax) / 2),
        });
      }
      return;
    }

    const canvas = canvasRef.current;
    if (!canvas) return;
    const dx = ((event.clientX - previous.x) / canvas.clientWidth) * (view.xMax - view.xMin);
    const dy = ((event.clientY - previous.y) / canvas.clientHeight) * (view.yMax - view.yMin);
    setView((v) => ({xMin: v.xMin - dx, xMax: v.xMax - dx, yMin: v.yMin + dy, yMax: v.yMax + dy}));
  };

  const endPointer = (event: React.PointerEvent<HTMLCanvasElement>) => {
    pointers.current.delete(event.pointerId);
    if (pointers.current.size < 2) pinchStart.current = null;
  };

  const onWheel = (event: React.WheelEvent<HTMLCanvasElement>) => {
    event.preventDefault();
    const canvas = canvasRef.current;
    if (!canvas) return;
    const rect = canvas.getBoundingClientRect();
    zoomAt(event.deltaY > 0 ? 1.12 : 0.89, (event.clientX - rect.left) / rect.width, (event.clientY - rect.top) / rect.height);
  };

  const onKeyDown = (event: React.KeyboardEvent<HTMLCanvasElement>) => {
    const step = 0.08;
    const pan = (dx: number, dy: number) =>
      setView((v) => {
        const wx = (v.xMax - v.xMin) * dx;
        const wy = (v.yMax - v.yMin) * dy;
        return {xMin: v.xMin + wx, xMax: v.xMax + wx, yMin: v.yMin + wy, yMax: v.yMax + wy};
      });
    if (event.key === 'ArrowLeft') pan(-step, 0);
    else if (event.key === 'ArrowRight') pan(step, 0);
    else if (event.key === 'ArrowUp') pan(0, step);
    else if (event.key === 'ArrowDown') pan(0, -step);
    else if (event.key === '+' || event.key === '=') zoomAt(0.85);
    else if (event.key === '-') zoomAt(1.18);
    else return;
    event.preventDefault();
  };

  return (
    <figure className={styles.graph}>
      <div className={styles.graphToolbar} role="group" aria-label={labels.canvas}>
        <button type="button" className={styles.iconButton} onClick={() => zoomAt(0.75)} aria-label={labels.zoomIn}>
          +
        </button>
        <button type="button" className={styles.iconButton} onClick={() => zoomAt(1.33)} aria-label={labels.zoomOut}>
          −
        </button>
        <button type="button" className={styles.textButton} onClick={() => setView(initial)}>
          {labels.reset}
        </button>
      </div>

      <canvas
        ref={canvasRef}
        className={styles.canvas}
        style={{height}}
        tabIndex={0}
        role="img"
        aria-label={`${labels.canvas} ${formulas.join(' ; ')}`}
        onPointerDown={onPointerDown}
        onPointerMove={onPointerMove}
        onPointerUp={endPointer}
        onPointerCancel={endPointer}
        onWheel={onWheel}
        onKeyDown={onKeyDown}
      />

      <figcaption className={styles.caption}>
        {badFormula && <p className={styles.warning}>{labels.invalid}</p>}
        <ul className={styles.legend}>
          {formulas.map((formula, index) => (
            <li key={formula} className={styles.legendItem}>
              <span className={styles.swatch} style={{background: COLORS[index % COLORS.length]}} aria-hidden="true" />
              <span className={styles.formula}>{formula}</span>
            </li>
          ))}
          {complexPoints.length > 0 && (
            <li className={styles.legendItem}>
              <span className={styles.swatch} style={{background: COLORS[3]}} aria-hidden="true" />
              <span className={styles.formula}>{complexPoints.join(', ')}</span>
            </li>
          )}
        </ul>
      </figcaption>
    </figure>
  );
}
