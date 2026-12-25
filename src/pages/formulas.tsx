import React, {useState} from 'react';
import Layout from '@theme/Layout';
import katex from 'katex';
import 'katex/dist/katex.min.css';
import {subjects} from '../data/subjects';
import {formulaSheets} from '../data/formulas';
import styles from './revision.module.css';

export default function Formulas(): React.JSX.Element {
  const available = subjects.filter((s) => formulaSheets[s.slug]);
  const [slug, setSlug] = useState(available[0].slug);

  return (
    <Layout title="Formula sheets" description="Formulas only, one sheet per subject.">
      <main className={styles.page}>
        <h1>Formula sheets</h1>
        <div className={styles.controls}>
          <select aria-label="Subject" value={slug} onChange={(e) => setSlug(e.target.value)}>
            {available.map((s) => (
              <option key={s.slug} value={s.slug}>
                {s.name}
              </option>
            ))}
          </select>
          <button type="button" onClick={() => window.print()}>
            Print or save PDF
          </button>
        </div>
        {formulaSheets[slug].map((group) => (
          <section key={group.title}>
            <h2>{group.title}</h2>
            <ul>
              {group.formulas.map(([name, tex]) => (
                <li key={name}>
                  <strong>{name}:</strong>{' '}
                  <span dangerouslySetInnerHTML={{__html: katex.renderToString(tex)}} />
                </li>
              ))}
            </ul>
          </section>
        ))}
      </main>
    </Layout>
  );
}
