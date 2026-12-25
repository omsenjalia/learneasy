import React, {useEffect, useRef, useState} from 'react';
import {useLabels} from '../common/labels';
import styles from './styles.module.css';

const LABELS = {
  en: {on: 'Try the steps yourself first', off: 'Show all steps', next: 'Show next step'},
  hi: {on: 'पहले खुद कदम हल करें', off: 'सारे कदम दिखाएँ', next: 'अगला कदम दिखाएँ'},
  gu: {on: 'પહેલાં જાતે પગલાં ઉકેલો', off: 'બધાં પગલાં બતાવો', next: 'આગળનું પગલું બતાવો'},
};

const STEP = /^(Step|कदम|चरण|પગલું)\s*\d+/i;
const BOUNDARY = /^(H1|H2|H3|DETAILS|HR)$/;

/** Groups each example's "Step n" paragraphs with the lines that belong to them. */
function findExamples(root: Element): HTMLElement[][][] {
  const examples: HTMLElement[][][] = [];
  let steps: HTMLElement[][] = [];
  let inStep = false;
  const close = () => {
    if (steps.length) examples.push(steps);
    steps = [];
    inStep = false;
  };
  for (const el of Array.from(root.children) as HTMLElement[]) {
    if (BOUNDARY.test(el.tagName)) {
      close();
    } else if (
      el.tagName === 'P' &&
      el.firstElementChild?.tagName === 'STRONG' &&
      STEP.test(el.firstElementChild.textContent || '')
    ) {
      steps.push([el]);
      inStep = true;
    } else if (inStep) {
      steps[steps.length - 1].push(el);
    }
  }
  close();
  return examples;
}

export default function StepReveal(): React.JSX.Element | null {
  const labels = useLabels(LABELS);
  const anchor = useRef<HTMLDivElement>(null);
  const [available, setAvailable] = useState(false);
  const [hiding, setHiding] = useState(false);

  const container = () => anchor.current?.parentElement?.querySelector('.theme-doc-markdown');

  useEffect(() => {
    const root = container();
    setAvailable(!!root && findExamples(root).length > 0);
  }, []);

  useEffect(() => {
    const root = container();
    if (!hiding || !root) return undefined;
    const cleanups: (() => void)[] = [];

    for (const steps of findExamples(root)) {
      const all = steps.flat();
      all.forEach((el) => (el.style.display = 'none'));
      const button = document.createElement('button');
      button.type = 'button';
      button.className = styles.next;
      let shown = 0;
      const label = () => {
        button.textContent = `${labels.next} (${shown + 1}/${steps.length})`;
      };
      label();
      button.addEventListener('click', () => {
        steps[shown].forEach((el) => (el.style.display = ''));
        shown += 1;
        if (shown === steps.length) button.remove();
        else {
          steps[shown - 1][steps[shown - 1].length - 1].after(button);
          label();
        }
      });
      all[0].before(button);
      cleanups.push(() => {
        button.remove();
        all.forEach((el) => (el.style.display = ''));
      });
    }
    return () => cleanups.forEach((fn) => fn());
  }, [hiding, labels]);

  return (
    <div ref={anchor}>
      {available && (
        <button type="button" className={styles.steps} aria-pressed={hiding} onClick={() => setHiding((v) => !v)}>
          {hiding ? labels.off : labels.on}
        </button>
      )}
    </div>
  );
}
