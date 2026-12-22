import React, {useEffect, useState} from 'react';
import useBaseUrl from '@docusaurus/useBaseUrl';
import {useLabels, type LabelSet} from '../common/labels';
import styles from './styles.module.css';

export type CircuitPart = 'cell' | 'battery' | 'resistor' | 'switch' | 'lamp' | 'diode' | 'capacitor';

type Labels = {
  diagram: string;
  srcMissing: string;
  loading: string;
};

const LABELS: LabelSet<Labels> = {
  en: {diagram: 'Circuit diagram', srcMissing: 'Drawing is not available yet.', loading: 'Loading diagram…'},
  hi: {diagram: 'परिपथ आरेख', srcMissing: 'चित्र अभी उपलब्ध नहीं है।', loading: 'चित्र लोड हो रहा है…'},
  gu: {diagram: 'પરિપથ આકૃતિ', srcMissing: 'ચિત્ર હજી ઉપલબ્ધ નથી.', loading: 'ચિત્ર લોડ થઈ રહ્યું છે…'},
};

type Props = {
  /**
   * Drawing an existing SVG file from /static, e.g. "/img/basic-electronics/diode/circuit.svg".
   * Use this for any circuit that is not a simple series loop.
   */
  src?: string;
  /** Parts in a series loop, in order, drawn left to right on the top wire. */
  parts?: CircuitPart[];
  /** Labels under each part in `parts`, in the same order. */
  labels?: string[];
  /** Accessible description of the whole diagram. Required. */
  alt: string;
};

/** One consistent drawing style for every part. Uses currentColor, so dark mode works. */
function Part({type}: {type: CircuitPart}) {
  const stroke = {fill: 'none', stroke: 'currentColor', strokeWidth: 2, strokeLinecap: 'round' as const};
  switch (type) {
    case 'cell':
      return (
        <g {...stroke}>
          <line x1="-6" y1="-18" x2="-6" y2="18" />
          <line x1="6" y1="-10" x2="6" y2="10" strokeWidth="4" />
        </g>
      );
    case 'battery':
      return (
        <g {...stroke}>
          <line x1="-12" y1="-18" x2="-12" y2="18" />
          <line x1="-6" y1="-10" x2="-6" y2="10" strokeWidth="4" />
          <line x1="6" y1="-18" x2="6" y2="18" />
          <line x1="12" y1="-10" x2="12" y2="10" strokeWidth="4" />
        </g>
      );
    case 'resistor':
      return (
        <g {...stroke}>
          <rect x="-22" y="-9" width="44" height="18" />
        </g>
      );
    case 'switch':
      return (
        <g {...stroke}>
          <circle cx="-16" cy="0" r="3" fill="currentColor" />
          <circle cx="16" cy="0" r="3" fill="currentColor" />
          <line x1="-16" y1="0" x2="10" y2="-14" />
        </g>
      );
    case 'lamp':
      return (
        <g {...stroke}>
          <circle cx="0" cy="0" r="16" />
          <line x1="-11" y1="-11" x2="11" y2="11" />
          <line x1="-11" y1="11" x2="11" y2="-11" />
        </g>
      );
    case 'diode':
      return (
        <g {...stroke}>
          <line x1="-16" y1="0" x2="16" y2="0" />
          <polygon points="-8,-12 -8,12 8,0" fill="currentColor" stroke="none" />
          <line x1="8" y1="-12" x2="8" y2="12" />
        </g>
      );
    case 'capacitor':
      return (
        <g {...stroke}>
          <line x1="-5" y1="-16" x2="-5" y2="16" strokeWidth="3" />
          <line x1="5" y1="-16" x2="5" y2="16" strokeWidth="3" />
        </g>
      );
    default:
      return null;
  }
}

/**
 * Circuit diagrams in one consistent style.
 *  - `<Circuit src="..." alt="..." />` shows an SVG drawing from /static.
 *  - `<Circuit parts={['cell', 'switch', 'lamp']} alt="..." />` draws a simple series loop.
 * Both adapt to dark mode through currentColor.
 */
/**
 * Drawings that arrive as SVG files are inlined into the page, not shown as an <img>.
 * Inlined SVG can use currentColor, so one file looks right in light AND dark mode.
 * Only the drawing itself is kept; scripts and event handlers are dropped.
 */
function SvgFile({src, alt}: {src: string; alt: string}): React.JSX.Element {
  const text = useLabels(LABELS);
  const url = useBaseUrl(src);
  const [state, setState] = useState<{status: 'loading' | 'ready' | 'missing'; viewBox?: string; body?: string}>(
    {status: 'loading'},
  );

  useEffect(() => {
    let cancelled = false;
    setState({status: 'loading'});
    fetch(url)
      .then((response) => {
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        return response.text();
      })
      .then((source) => {
        const doc = new DOMParser().parseFromString(source, 'image/svg+xml');
        const svg = doc.querySelector('svg');
        if (!svg) throw new Error('Not an SVG drawing');
        svg.querySelectorAll('script, foreignObject').forEach((node) => node.remove());
        svg.querySelectorAll('*').forEach((node) => {
          for (const attr of [...node.attributes]) {
            if (attr.name.toLowerCase().startsWith('on')) node.removeAttribute(attr.name);
          }
        });
        const viewBox = svg.getAttribute('viewBox') || '0 0 480 260';
        if (cancelled) return;
        setState({status: 'ready', viewBox, body: svg.innerHTML});
      })
      .catch(() => {
        if (!cancelled) setState({status: 'missing'});
      });
    return () => {
      cancelled = true;
    };
  }, [url]);

  if (state.status === 'loading') {
    return (
      <figure className={styles.figure}>
        <p className={styles.message}>{text.loading}</p>
      </figure>
    );
  }
  if (state.status === 'missing') {
    return (
      <figure className={styles.figure}>
        <p className={styles.message}>
          {alt} — {text.srcMissing}
        </p>
      </figure>
    );
  }
  return (
    <figure className={styles.figure}>
      <svg
        viewBox={state.viewBox}
        className={styles.svg}
        role="img"
        aria-label={alt}
        // Inlined drawing: the art file is local and scripts were stripped above.
        dangerouslySetInnerHTML={{__html: state.body ?? ''}}
      />
    </figure>
  );
}

export default function Circuit({src, parts, labels: partLabels = [], alt}: Props): React.JSX.Element {
  const text = useLabels(LABELS);

  if (src) {
    return <SvgFile src={src} alt={alt} />;
  }

  const list: CircuitPart[] = parts && parts.length > 0 ? parts : ['cell', 'switch', 'lamp'];
  const spacing = 110;
  const width = Math.max(280, list.length * spacing + 80);
  const height = 200;
  const left = 40;
  const right = width - 40;
  const top = 60;
  const bottom = height - 40;
  const gap = (right - left) / (list.length + 1);
  const positions = list.map((_, index) => left + gap * (index + 1));

  return (
    <figure className={styles.figure}>
      <svg
        viewBox={`0 0 ${width} ${height}`}
        className={styles.svg}
        role="img"
        aria-label={`${text.diagram}: ${alt}`}>
        <g className={styles.wire}>
          {/* Loop: wires broken where each part sits on the top edge. */}
          <line x1={left} y1={top} x2={right} y2={top} />
          <line x1={left} y1={top} x2={left} y2={bottom} />
          <line x1={right} y1={top} x2={right} y2={bottom} />
          <line x1={left} y1={bottom} x2={right} y2={bottom} />
        </g>
        {list.map((part, index) => (
          <g key={`${part}-${index}`} transform={`translate(${positions[index]} ${top})`}>
            {/* White-out over the wire behind the part, then the symbol. */}
            <rect x="-34" y="-26" width="68" height="52" className={styles.cover} />
            <Part type={part} />
            {partLabels[index] && (
              <text x="0" y="38" textAnchor="middle" className={styles.partLabel}>
                {partLabels[index]}
              </text>
            )}
          </g>
        ))}
        {/* Direction of current, once, on the bottom wire */}
        <polygon
          points={`${width / 2 - 6},${bottom - 7} ${width / 2 + 6},${bottom - 7} ${width / 2},${bottom + 1}`}
          className={styles.arrow}
        />
      </svg>
    </figure>
  );
}
