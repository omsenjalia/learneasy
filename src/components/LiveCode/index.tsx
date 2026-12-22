import React, {useEffect, useId, useMemo, useState} from 'react';
import {useLabels, type LabelSet} from '../common/labels';
import LazyMount from '../common/LazyMount';
import styles from './styles.module.css';

type Labels = {
  editor: string;
  preview: string;
  run: string;
  reset: string;
  changed: string;
  loading: string;
};

const LABELS: LabelSet<Labels> = {
  en: {
    editor: 'Code editor',
    preview: 'Live preview',
    run: 'Run',
    reset: 'Reset code',
    changed: 'Code changed. Tap Run to see it.',
    loading: 'Code editor loads here as you scroll to it.',
  },
  hi: {
    editor: 'कोड संपादक',
    preview: 'लाइव झलक',
    run: 'चलाएँ',
    reset: 'कोड वापस पहले जैसा करें',
    changed: 'कोड बदल गया है। देखने के लिए चलाएँ दबाएँ।',
    loading: 'स्क्रॉल करने पर यहाँ कोड संपादक दिखेगा।',
  },
  gu: {
    editor: 'કોડ સંપાદક',
    preview: 'લાઇવ ઝલક',
    run: 'ચલાવો',
    reset: 'કોડ પહેલાં જેવો કરો',
    changed: 'કોડ બદલાઈ ગયો છે. જોવા માટે ચલાવો દબાવો.',
    loading: 'સ્ક્રોલ કરતાં અહીં કોડ સંપાદક દેખાશે.',
  },
};

type Lang = 'html' | 'css' | 'js';
const LANG_LABEL: Record<Lang, string> = {html: 'HTML', css: 'CSS', js: 'JavaScript'};

type Props = {
  /** Starting HTML. Used by the Reset button. */
  html?: string;
  /** Starting CSS. Used by the Reset button. */
  css?: string;
  /** Starting JavaScript. Used by the Reset button. */
  js?: string;
  /** Preview height in pixels. Default 240. */
  height?: number;
};

const DEFAULT_HTML = '<h1>Hello, BVM!</h1>\n<p>Edit the code and tap Run.</p>';
const DEFAULT_CSS = 'h1 { color: #0d6e5c; }\nbody { font-family: system-ui, sans-serif; padding: 12px; }';
const DEFAULT_JS = "document.querySelector('h1').textContent = 'Hello from JavaScript!';";

function buildDocument(html: string, css: string, js: string): string {
  const safeJs = js.replace(/<\/script/gi, '<\\/script');
  return `<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><style>${css}</style></head><body>${html}<script>${safeJs}</script></body></html>`;
}

/**
 * Editable HTML / CSS / JavaScript with a live preview placed BELOW the editor,
 * so it stays usable on a phone. The preview runs in an isolated sandbox:
 * student code cannot touch the rest of the site.
 */
export default function LiveCode(props: Props): React.JSX.Element {
  const labels = useLabels(LABELS);
  const height = props.height ?? 240;
  // Start the editor and preview only when it scrolls into view.
  return (
    <LazyMount height={height + 330} label={labels.loading}>
      <LiveCodeEditor {...props} />
    </LazyMount>
  );
}

function LiveCodeEditor({html, css, js, height = 240}: Props): React.JSX.Element {
  const labels = useLabels(LABELS);
  const initial = useMemo(
    () => ({
      html: html ?? DEFAULT_HTML,
      css: css ?? DEFAULT_CSS,
      js: js ?? DEFAULT_JS,
    }),
    [html, css, js],
  );

  const editorId = useId();
  const [lang, setLang] = useState<Lang>('html');
  const [code, setCode] = useState(initial);
  // The preview changes only when the student taps Run (or Reset), as the
  // instructions say. Typing does not run half-written code.
  const [runCount, setRunCount] = useState(0);
  const [doc, setDoc] = useState(() => buildDocument(initial.html, initial.css, initial.js));
  const [dirty, setDirty] = useState(false);

  useEffect(() => {
    setCode(initial);
    setDoc(buildDocument(initial.html, initial.css, initial.js));
    setDirty(false);
  }, [initial]);

  const run = () => {
    setDoc(buildDocument(code.html, code.css, code.js));
    setRunCount((n) => n + 1);
    setDirty(false);
  };

  const reset = () => {
    setCode(initial);
    setDoc(buildDocument(initial.html, initial.css, initial.js));
    setRunCount((n) => n + 1);
    setDirty(false);
  };

  return (
    <figure className={styles.liveCode}>
      <div className={styles.tabs} role="tablist" aria-label={labels.editor}>
        {(Object.keys(LANG_LABEL) as Lang[]).map((name) => (
          <button
            key={name}
            type="button"
            role="tab"
            aria-selected={lang === name}
            className={lang === name ? styles.tabActive : styles.tab}
            onClick={() => setLang(name)}>
            {LANG_LABEL[name]}
          </button>
        ))}
      </div>

      <label className={styles.visuallyHidden} htmlFor={editorId}>
        {LANG_LABEL[lang]}
      </label>
      <textarea
        id={editorId}
        className={styles.editor}
        value={code[lang]}
        spellCheck={false}
        autoCapitalize="off"
        autoCorrect="off"
        onChange={(event) => {
          setCode((c) => ({...c, [lang]: event.target.value}));
          setDirty(true);
        }}
      />

      <div className={styles.actions}>
        <button type="button" className={styles.run} onClick={run}>
          ▶ {labels.run}
        </button>
        <button type="button" className={styles.button} onClick={reset}>
          {labels.reset}
        </button>
      </div>

      {dirty && <p className={styles.dirty}>{labels.changed}</p>}

      <div className={styles.previewHead}>{labels.preview}</div>
      <iframe
        key={runCount}
        className={styles.preview}
        style={{height}}
        title={labels.preview}
        sandbox="allow-scripts"
        srcDoc={doc}
      />
    </figure>
  );
}
