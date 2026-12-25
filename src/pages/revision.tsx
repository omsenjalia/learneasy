import React, {useEffect, useState} from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import Translate from '@docusaurus/Translate';
import useBaseUrl from '@docusaurus/useBaseUrl';
import {useLocation} from '@docusaurus/router';
import katex from 'katex';
import 'katex/dist/katex.min.css';
import {subjects} from '../data/subjects';
import {useTopics} from '../types/topics';
import styles from './revision.module.css';

/** Renders the few markdown marks used in recap lines: $maths$, **bold**, `code`. */
function rich(text: string): React.ReactNode {
  const plain = text.replace(/\[([^\]]+)\]\([^)]+\)/g, '$1');
  return plain.split(/(`[^`]+`|\$[^$]+\$|\*\*[^*]+\*\*)/g).map((part, i) => {
    if (part.startsWith('`')) return <code key={i}>{part.slice(1, -1)}</code>;
    if (part.startsWith('**')) return <strong key={i}>{rich(part.slice(2, -2))}</strong>;
    if (part.length > 2 && part.startsWith('$')) {
      const html = katex.renderToString(part.slice(1, -1), {throwOnError: false});
      return <span key={i} dangerouslySetInnerHTML={{__html: html}} />;
    }
    return part;
  });
}

export default function Revision(): React.JSX.Element {
  const {topics} = useTopics();
  const {search} = useLocation();
  const base = useBaseUrl('/').replace(/\/+$/, '');
  const [slug, setSlug] = useState(subjects[0].slug);
  const [unit, setUnit] = useState(1);

  useEffect(() => {
    const params = new URLSearchParams(search);
    const wanted = params.get('subject');
    if (wanted && subjects.some((s) => s.slug === wanted)) setSlug(wanted);
    const n = Number(params.get('unit'));
    if (n) setUnit(n);
  }, [search]);

  const subject = subjects.find((s) => s.slug === slug) ?? subjects[0];
  const inSubject = topics.filter(
    (t) => t.live && !t.isDemo && t.relativePath.startsWith(`${slug}/`) && t.revision.length > 0,
  );
  const shown = inSubject.filter((t) => Number(t.unit) === unit);

  return (
    <Layout title="Revision sheets" description="One-page revision sheets for each unit.">
      <main className={styles.page}>
        <h1>
          <Translate id="revision.title">Revision sheets</Translate>
        </h1>
        <p>
          <Link to={`${base}/formulas`}>Formulas only sheets</Link>
        </p>
        <div className={styles.controls}>
          <select
            aria-label="Subject"
            value={slug}
            onChange={(e) => {
              setSlug(e.target.value);
              setUnit(1);
            }}>
            {subjects.map((s) => (
              <option key={s.slug} value={s.slug}>
                {s.name}
              </option>
            ))}
          </select>
          <select aria-label="Unit" value={unit} onChange={(e) => setUnit(Number(e.target.value))}>
            {subject.units.map((u) => (
              <option key={u.number} value={u.number}>
                {u.number}. {u.name}
              </option>
            ))}
          </select>
          <button type="button" onClick={() => window.print()}>
            <Translate id="revision.print">Print or save PDF</Translate>
          </button>
        </div>
        {shown.length === 0 && (
          <p>
            <Translate id="revision.empty">No revision points for this unit yet.</Translate>
          </p>
        )}
        {shown.map((t) => (
          <section key={t.id}>
            <h2>
              <Link to={`${base}${t.permalink}`}>{t.title}</Link>
            </h2>
            <ul>
              {t.revision.map((line, i) => (
                <li key={i}>{rich(line)}</li>
              ))}
            </ul>
          </section>
        ))}
      </main>
    </Layout>
  );
}
