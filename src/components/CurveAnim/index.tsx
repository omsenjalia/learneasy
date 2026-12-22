import React, {useEffect, useMemo, useRef, useState} from 'react';
import {useLabels, type LabelSet} from '../common/labels';
import LazyMount from '../common/LazyMount';
import styles from './styles.module.css';

export type CurveKind = 'cycloid' | 'involute' | 'spiral' | 'ellipse' | 'parabola' | 'hyperbola';

type Labels = {
  play: string;
  pause: string;
  step: string;
  reset: string;
  progress: string;
  loading: string;
};

const LABELS: LabelSet<Labels> = {
  en: {
    play: 'Play',
    pause: 'Pause',
    step: 'Next step',
    reset: 'Start again',
    progress: 'Construction progress',
    loading: 'Animation loads here as you scroll to it.',
  },
  hi: {
    play: 'चलाएँ',
    pause: 'रोकें',
    step: 'अगला कदम',
    reset: 'फिर से शुरू करें',
    progress: 'रचना की प्रगति',
    loading: 'स्क्रॉल करने पर यहाँ रचना दिखेगी।',
  },
  gu: {
    play: 'ચલાવો',
    pause: 'થોભાવો',
    step: 'આગળનું પગલું',
    reset: 'ફરીથી શરૂ કરો',
    progress: 'રચનાની પ્રગતિ',
    loading: 'સ્ક્રોલ કરતાં અહીં રચના દેખાશે.',
  },
};

const CURVE_LABEL: Record<CurveKind, LabelSet<string>> = {
  cycloid: {en: 'Cycloid', hi: 'साइक्लॉयड', gu: 'સાયક્લોઇડ'},
  involute: {en: 'Involute of a circle', hi: 'वृत्त का इनवोल्यूट', gu: 'વર્તુળનું ઇન્વોલ્યુટ'},
  spiral: {en: 'Archimedean spiral', hi: 'आर्किमिडीयन सर्पिल', gu: 'આર્કિમિડિયન સર્પિળ'},
  ellipse: {en: 'Ellipse', hi: 'दीर्घवृत्त', gu: 'દીર્ઘવૃત્ત'},
  parabola: {en: 'Parabola', hi: 'परवलय', gu: 'પરવલય'},
  hyperbola: {en: 'Hyperbola', hi: 'अतिपरवलय', gu: 'અતિપરવલય'},
};

const STEP_TEXT: Record<CurveKind, LabelSet<string[]>> = {
  cycloid: {
    en: [
      'Draw the base line and the rolling circle of radius r.',
      'Divide the circle into 12 equal parts and number them 1 to 12.',
      'Mark the 12 positions of the centre, one circle radius above the base line.',
      'From each centre position, draw an arc of the rolling circle.',
      'Each point sits on its arc, at the same height as the matching point on the rolling circle.',
      'Join the points to get the cycloid. One turn gives an arch of width 2πr.',
    ],
    hi: [
      'आधार रेखा और त्रिज्या r वाला घूमने वाला वृत्त बनाएँ।',
      'वृत्त को 12 बराबर भागों में बाँटें और 1 से 12 तक क्रमांक दें।',
      'केंद्र की 12 स्थितियाँ अंकित करें, आधार रेखा से एक त्रिज्या ऊपर।',
      'हर केंद्र-स्थिति से घूमने वाले वृत्त का चाप बनाएँ।',
      'हर बिंदु अपने चाप पर उसी ऊँचाई पर होता है जितनी वृत्त पर उसका संगत बिंदु।',
      'बिंदुओं को मिलाएँ — साइक्लॉयड बनता है। एक चक्कर में 2πr चौड़ाई का एक चाप।',
    ],
    gu: [
      'આધાર રેખા અને ત્રિજ્યા r વાળું ફરતું વર્તુળ દોરો.',
      'વર્તુળને 12 સમાન ભાગમાં વહેંચો અને 1 થી 12 સુધી ક્રમાંક આપો.',
      'કેન્દ્રની 12 સ્થિતિઓ દર્શાવો, આધાર રેખાથી એક ત્રિજ્યા ઉપર.',
      'દરેક કેન્દ્ર-સ્થિતિથી ફરતા વર્તુળનો ચાપ દોરો.',
      'દરેક બિંદુ પોતાના ચાપ પર એટલી જ ઊંચાઈએ હોય છે જેટલી વર્તુળ પરના તેના બિંદુની હોય.',
      'બિંદુઓ જોડો — સાયક્લોઇડ બને છે. એક ફેરામાં 2πr પહોળાઈનો એક ચાપ.',
    ],
  },
  involute: {
    en: [
      'Draw the circle and divide it into 12 equal parts.',
      'Draw tangents at each division point.',
      'On tangent 1 mark one twelfth of the circumference, on tangent 2 two twelfths, and so on.',
      'Join the marked points with a smooth curve.',
      'The curve unwinds from the circle — that is the involute.',
    ],
    hi: [
      'वृत्त बनाएँ और उसे 12 बराबर भागों में बाँटें।',
      'हर विभाजन बिंदु पर स्पर्श रेखा खींचें।',
      'स्पर्श रेखा 1 पर परिधि का एक-बारहवाँ, स्पर्श रेखा 2 पर दो-बारहवाँ भाग अंकित करें।',
      'चिह्नित बिंदुओं को चिकने वक्र से मिलाएँ।',
      'वक्र वृत्त से खुलता जाता है — यही इनवोल्यूट है।',
    ],
    gu: [
      'વર્તુળ દોરો અને તેને 12 સમાન ભાગમાં વહેંચો.',
      'દરેક વિભાજન બિંદુ પર સ્પર્શરેખા દોરો.',
      'સ્પર્શરેખા 1 પર પરિઘનો એક-બારમો ભાગ, સ્પર્શરેખા 2 પર બે-બારમો ભાગ દર્શાવો.',
      'ચિહ્નિત બિંદુઓને ચિકણ વક્રથી જોડો.',
      'વક્ર વર્તુળમાંથી ખૂલતું જાય છે — એ જ ઇન્વોલ્યુટ છે.',
    ],
  },
  spiral: {
    en: [
      'Draw six radii at equal angles.',
      'Divide the largest radius into six equal parts.',
      'The curve passes through 1/6 of the radius on ray 1, 2/6 on ray 2, and so on.',
      'Join the points with a smooth curve.',
      'The distance from the centre grows steadily at every turn — that is the Archimedean spiral.',
    ],
    hi: [
      'बराबर कोणों पर छह त्रिज्याएँ खींचें।',
      'सबसे बड़ी त्रिज्या को छह बराबर भागों में बाँटें।',
      'किरण 1 पर त्रिज्या का 1/6, किरण 2 पर 2/6, इसी तरह अंकित करें।',
      'बिंदुओं को चिकने वक्र से मिलाएँ।',
      'हर चक्कर में केंद्र से दूरी बराबर बढ़ती है — यही आर्किमिडीयन सर्पिल है।',
    ],
    gu: [
      'સમાન ખૂણાઓ પર છ ત્રિજ્યાઓ દોરો.',
      'સૌથી મોટી ત્રિજ્યાને છ સમાન ભાગમાં વહેંચો.',
      'કિરણ 1 પર ત્રિજ્યાનો 1/6, કિરણ 2 પર 2/6, એમ દર્શાવો.',
      'બિંદુઓને ચિકણ વક્રથી જોડો.',
      'દરેક ફેરામાં કેન્દ્રથી અંતર સરખું વધે છે — એ જ આર્કિમિડિયન સર્પિળ છે.',
    ],
  },
  ellipse: {
    en: [
      'Draw the major axis AB and minor axis CD meeting at the centre O.',
      'Draw the rectangle around the axes.',
      'Divide half of the major and minor axes into the same number of equal parts.',
      'Join these points to the far ends of the opposite axis.',
      'Where these lines cross, the smooth curve through them is the ellipse.',
    ],
    hi: [
      'दीर्घ अक्ष AB और लघु अक्ष CD केंद्र O पर मिलाते हुए खींचें।',
      'अक्षों के चारों ओर आयत बनाएँ।',
      'दीर्घ और लघु अक्ष के आधे भागों को बराबर संख्या में बाँटें।',
      'इन बिंदुओं को विपरीत अक्ष के दूर वाले सिरों से मिलाएँ।',
      'जहाँ ये रेखाएँ मिलती हैं, उनसे गुजरने वाला चिकना वक्र दीर्घवृत्त है।',
    ],
    gu: [
      'મુખ્ય અક્ષ AB અને ગૌણ અક્ષ CD કેન્દ્ર O પર મળે તેમ દોરો.',
      'અક્ષોની આસપાસ લંબચોરસ બનાવો.',
      'મુખ્ય અને ગૌણ અક્ષના અડધા ભાગને સરખી સંખ્યામાં વહેંચો.',
      'આ બિંદુઓને વિરુદ્ધ અક્ષના દૂરના છેડા સાથે જોડો.',
      'જ્યાં આ રેખાઓ મળે છે, તેમાંથી પસાર થતું ચિકણ વક્ર દીર્ઘવૃત્ત છે.',
    ],
  },
  parabola: {
    en: [
      'Draw the base line and mark the axis and the vertex V.',
      'Draw the rectangle, then divide its sides into equal parts.',
      'Number the parts on the two sides of the rectangle.',
      'Join points on the base line to the vertex, and drop verticals from the rectangle.',
      'The crossings of these lines lie on the parabola.',
    ],
    hi: [
      'आधार रेखा बनाएँ और अक्ष तथा शीर्ष V अंकित करें।',
      'आयत बनाएँ, फिर उसकी भुजाओं को बराबर भागों में बाँटें।',
      'आयत के दोनों ओर के भागों को क्रमांक दें।',
      'आधार रेखा के बिंदुओं को शीर्ष से मिलाएँ, और आयत से लंब खींचें।',
      'इन रेखाओं के प्रतिच्छेद बिंदु परवलय पर होते हैं।',
    ],
    gu: [
      'આધાર રેખા દોરો અને અક્ષ તથા શીર્ષ V દર્શાવો.',
      'લંબચોરસ બનાવો, પછી તેની બાજુઓને સરખા ભાગમાં વહેંચો.',
      'લંબચોરસની બંને બાજુના ભાગોને ક્રમાંક આપો.',
      'આધાર રેખાના બિંદુઓને શીર્ષ સાથે જોડો, અને લંબચોરસથી લંબ દોરો.',
      'આ રેખાઓના છેદબિંદુ પરવલય પર આવે છે.',
    ],
  },
  hyperbola: {
    en: [
      'Mark the two vertices V1 and V2 and the focus F.',
      'Mark points on the axis beyond the focus.',
      'For each point P, measure PV2 − PV1.',
      'Draw arcs from both vertices with that distance to find a point on the curve.',
      'Repeat on both sides and join smoothly — that is the hyperbola.',
    ],
    hi: [
      'दो शीर्ष V1 और V2 तथा नाभि F अंकित करें।',
      'अक्ष पर नाभि से आगे के बिंदु अंकित करें।',
      'हर बिंदु P के लिए PV2 − PV1 मापें।',
      'उसी दूरी से दोनों शीर्षों से चाप काटकर वक्र पर बिंदु पाएँ।',
      'दोनों ओर दोहराएँ और चिकने वक्र से मिलाएँ — यही अतिपरवलय है।',
    ],
    gu: [
      'બે શીર્ષ V1 અને V2 તથા નાભિ F દર્શાવો.',
      'અક્ષ પર નાભિથી આગળના બિંદુઓ દર્શાવો.',
      'દરેક બિંદુ P માટે PV2 − PV1 માપો.',
      'એ જ અંતરથી બંને શીર્ષમાંથી ચાપ કાપીને વક્ર પર બિંદુ મેળવો.',
      'બંને બાજુ પુનરાવર્તન કરો અને ચિકણ વક્રથી જોડો — એ જ અતિપરવલય છે.',
    ],
  },
};

type Props = {
  kind?: CurveKind;
  /** Construction steps shown beside the drawing. One step per string. */
  steps?: string[];
  /** Radius or size of the figure, in pixels. Default 340. */
  height?: number;
};

type Point = {x: number; y: number; move?: boolean};

// One point per step, so each step reveals the next part of the construction.
function curvePoints(kind: CurveKind, size: number): Point[] {
  const r = size / 6;
  const cx = size / 2;
  const cy = size / 2;
  const points: Point[] = [];
  if (kind === 'cycloid') {
    // One arch is 2πr wide, so r is chosen to leave a margin on both sides.
    const cr = size / 7.5;
    const archWidth = Math.PI * 2 * cr;
    const x0 = (size - archWidth) / 2;
    const baseline = size / 2 + cr; // equal space above and below the arch
    const stepCount = 48;
    for (let i = 0; i <= stepCount; i += 1) {
      const theta = (Math.PI * 2 * i) / stepCount;
      points.push({
        x: x0 + cr * (theta - Math.sin(theta)),
        y: baseline - cr * (1 - Math.cos(theta)),
      });
    }
  } else if (kind === 'involute') {
    // The thread unwinds 1.5 turns (3π). Its end is r·√(1+θ²) from the centre at the
    // last point, about 9.5r, so r is kept small enough for the whole curve to fit.
    const ir = size / 21;
    const mid = size / 2;
    const stepCount = 72;
    for (let i = 0; i <= stepCount; i += 1) {
      const theta = (Math.PI * 3 * i) / stepCount;
      points.push({
        x: mid + ir * (Math.cos(theta) + theta * Math.sin(theta)),
        y: mid - ir * (Math.sin(theta) - theta * Math.cos(theta)),
      });
    }
  } else if (kind === 'spiral') {
    const stepCount = 120;
    for (let i = 0; i <= stepCount; i += 1) {
      const theta = (Math.PI * 5 * i) / stepCount;
      const radius = (r * 1.6 * i) / stepCount;
      points.push({x: cx + radius * Math.cos(theta), y: cy + radius * Math.sin(theta)});
    }
  } else if (kind === 'ellipse') {
    const a = r * 2;
    const b = r * 1.1;
    const stepCount = 96;
    for (let i = 0; i <= stepCount; i += 1) {
      const theta = (Math.PI * 2 * i) / stepCount;
      points.push({x: cx + a * Math.cos(theta), y: cy + b * Math.sin(theta)});
    }
  } else if (kind === 'parabola') {
    const stepCount = 72;
    for (let i = 0; i <= stepCount; i += 1) {
      const x = -r * 1.9 + (r * 3.8 * i) / stepCount;
      points.push({x: cx + x, y: cy - r * 1.4 + (x * x) / (r * 3)});
    }
  } else {
    const a = r * 0.9;
    const b = r * 1.5;
    const stepCount = 96;
    // Draw each branch on its own, one after the other. Interleaving them
    // would join the right branch to the left one and cross the middle.
    for (let i = 0; i < stepCount; i += 1) {
      const t = -1.15 + (2.3 * i) / stepCount;
      points.push({x: cx + a * Math.cosh(t) - r * 0.3, y: cy + (b * Math.sinh(t)) / 2});
    }
    for (let i = 0; i < stepCount; i += 1) {
      const t = -1.15 + (2.3 * i) / stepCount;
      // move: true starts a new line, so the pen lifts instead of crossing the middle.
      points.push({x: cx - a * Math.cosh(t) + r * 0.3, y: cy + (b * Math.sinh(t)) / 2, move: i === 0});
    }
  }
  return points;
}

/**
 * Animated construction of a standard engineering curve.
 * Steps advance automatically; Step pauses and moves one step forward.
 * Steps are plain numbers: step 1 draws the first part, the last step draws the curve.
 */
export default function CurveAnim(props: Props): React.JSX.Element {
  const labels = useLabels(LABELS);
  const height = props.height ?? 340;
  // Start the animation only when it scrolls into view.
  return (
    <LazyMount height={height + 160} label={labels.loading}>
      <CurveAnimPlayer {...props} />
    </LazyMount>
  );
}

function CurveAnimPlayer({kind = 'cycloid', steps, height = 340}: Props): React.JSX.Element {
  const labels = useLabels(LABELS);
  const curveName = useLabels(CURVE_LABEL[kind]);
  const defaultSteps = useLabels(STEP_TEXT[kind]);
  const stepTexts = steps && steps.length > 0 ? steps : defaultSteps;
  const [step, setStep] = useState(1);
  const [playing, setPlaying] = useState(false);
  const timer = useRef<number | null>(null);
  const points = useMemo(() => curvePoints(kind, height), [kind, height]);

  const total = stepTexts.length;
  useEffect(() => {
    if (!playing) return undefined;
    timer.current = window.setTimeout(() => {
      setStep((s) => {
        if (s >= total) {
          setPlaying(false);
          return s;
        }
        return s + 1;
      });
    }, 1400);
    return () => {
      if (timer.current) window.clearTimeout(timer.current);
    };
  }, [playing, step, total]);

  const reveal = Math.min(1, step / total);
  const count = Math.max(2, Math.round(points.length * reveal));
  const shown = points.slice(0, count);
  const path = shown
    .map((p, i) => `${i === 0 || p.move ? 'M' : 'L'}${p.x.toFixed(1)} ${p.y.toFixed(1)}`)
    .join(' ');

  return (
    <figure className={styles.curve}>
      <div className={styles.head}>
        <strong>{curveName}</strong>
        <span className={styles.counter}>
          {step} / {total}
        </span>
      </div>

      <svg viewBox={`0 0 ${height} ${height}`} className={styles.canvas} role="img" aria-label={curveName}>
        <g stroke="var(--le-border)" strokeWidth="1">
          {Array.from({length: 9}, (_, i) => (
            <line key={`v${i}`} x1={(i * height) / 8} y1="0" x2={(i * height) / 8} y2={height} />
          ))}
          {Array.from({length: 9}, (_, i) => (
            <line key={`h${i}`} x1="0" y1={(i * height) / 8} x2={height} y2={(i * height) / 8} />
          ))}
        </g>
        <path d={path} fill="none" stroke="var(--ifm-color-primary)" strokeWidth="2.5" strokeLinecap="round" />
        {shown.length > 0 && (
          <circle cx={shown[shown.length - 1].x} cy={shown[shown.length - 1].y} r="4" fill="var(--ifm-color-danger)" />
        )}
      </svg>

      <div className={styles.controls}>
        <button
          type="button"
          className={styles.button}
          onClick={() => setPlaying((p) => !p)}
          aria-label={playing ? labels.pause : labels.play}>
          {playing ? '❙❙' : '▶'}
        </button>
        <button
          type="button"
          className={styles.button}
          onClick={() => {
            setPlaying(false);
            setStep((s) => Math.min(total, s + 1));
          }}
          aria-label={labels.step}>
          ›|
        </button>
        <button
          type="button"
          className={styles.button}
          onClick={() => {
            setPlaying(false);
            setStep(1);
          }}
          aria-label={labels.reset}>
          ↺
        </button>
        <progress className={styles.progress} value={step} max={total} aria-label={labels.progress} />
      </div>

      <figcaption className={styles.stepText} aria-live="polite">
        {stepTexts[step - 1]}
      </figcaption>
    </figure>
  );
}
