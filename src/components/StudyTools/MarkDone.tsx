import React from 'react';
import Link from '@docusaurus/Link';
import {useLocation} from '@docusaurus/router';
import useBaseUrl from '@docusaurus/useBaseUrl';
import {useDone} from '../../lib/done';
import {useTopics} from '../../types/topics';
import {useLabels} from '../common/labels';
import styles from './styles.module.css';

const LABELS = {
  en: {mark: 'Mark as done', done: '✓ Done (tap to undo)', sheet: 'Revision sheet for this unit →'},
  hi: {mark: 'पूरा हुआ चिह्नित करें', done: '✓ पूरा (हटाने के लिए दबाएँ)', sheet: 'इस यूनिट की रिविज़न शीट →'},
  gu: {mark: 'પૂર્ણ તરીકે નોંધો', done: '✓ પૂર્ણ (હટાવવા દબાવો)', sheet: 'આ યુનિટની રિવિઝન શીટ →'},
};

export default function MarkDone(): React.JSX.Element | null {
  const labels = useLabels(LABELS);
  const {pathname} = useLocation();
  const {topics} = useTopics();
  const {done, toggle} = useDone();
  const revision = useBaseUrl('/revision');
  const clean = pathname.replace(/\/+$/, '');
  const topic = topics.find((t) => t.live && !t.isDemo && clean.endsWith(t.permalink));
  if (!topic) return null;
  const isDone = done.includes(topic.id);
  const subject = topic.relativePath.split('/')[0];

  return (
    <div>
      <button type="button" className={styles.done} aria-pressed={isDone} onClick={() => toggle(topic.id)}>
        {isDone ? labels.done : labels.mark}
      </button>
      <Link className={styles.sheetLink} to={`${revision}?subject=${subject}&unit=${topic.unit}`}>
        {labels.sheet}
      </Link>
    </div>
  );
}
