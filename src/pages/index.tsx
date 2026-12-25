import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import Translate from '@docusaurus/Translate';
import useBaseUrl from '@docusaurus/useBaseUrl';
import {subjects} from '../data/subjects';
import {useTopics} from '../types/topics';
import {useDone} from '../lib/done';
import styles from './index.module.css';

export default function Home(): React.JSX.Element {
  const {topics} = useTopics();
  const {done} = useDone();
  const base = useBaseUrl('/').replace(/\/+$/, '');
  const live = topics.filter((t) => t.live);

  // Match by folder: two subjects can share a code (Mathematics-II and its Tutorials).
  const liveForSubject = (slug: string) =>
    live.filter((t) => !t.isDemo && t.relativePath.startsWith(`${slug}/`));

  const recent = [...live]
    .sort((a, b) => (b.lastChecked || '').localeCompare(a.lastChecked || ''))
    .slice(0, 5);

  return (
    <Layout
      title="LearnEasy"
      description="Free study notes for BVM IT, Semester 2, Division 10.">
      <main className={styles.page}>
        <section className={styles.hero}>
          <h1 className={styles.title}>LearnEasy</h1>
          <p className={styles.promise}>
            <Translate id="home.promise">
              Free, plain-language study notes for BVM IT Semester 2, Division 10. Made for your
              phone.
            </Translate>
          </p>
        </section>

        <section aria-labelledby="subjects-heading">
          <h2 id="subjects-heading" className={styles.sectionTitle}>
            <Translate id="home.subjects">Subjects</Translate>
          </h2>
          <div className={styles.grid}>
            {subjects.map((subject) => {
              const liveTopics = liveForSubject(subject.slug);
              const count = liveTopics.length;
              const first = liveTopics[0];
              const finished = liveTopics.filter((t) => done.includes(t.id)).length;
              const inner = (
                <>
                  <div className={styles.cardTop}>
                    <span className={styles.code}>{subject.code}</span>
                    <span className={count > 0 ? styles.badgeLive : styles.badgeSoon}>
                      {count > 0 ? (
                        <Translate
                          id="home.count.other"
                          values={{count}}
                          description="Number of live topics on a subject card">
                          {'{count} topics live'}
                        </Translate>
                      ) : (
                        <Translate id="home.comingSoon">Coming soon</Translate>
                      )}
                    </span>
                  </div>
                  <h3 className={styles.cardTitle}>{subject.name}</h3>
                  <p className={styles.cardBlurb}>{subject.blurb}</p>
                  <span className={styles.cardMeta}>
                    {subject.units.length}{' '}
                    <Translate id="home.units">units</Translate>
                  </span>
                  {count > 0 && (
                    <span className={styles.progress}>
                      <progress max={count} value={finished} aria-label={`${subject.name}: ${finished}/${count}`} />
                      <span>
                        {finished}/{count} ✓
                      </span>
                    </span>
                  )}
                </>
              );

              return first ? (
                <Link key={subject.slug} to={`${base}${first.permalink}`} className={styles.card}>
                  {inner}
                </Link>
              ) : (
                <div key={subject.slug} className={`${styles.card} ${styles.cardDisabled}`}>
                  {inner}
                </div>
              );
            })}
          </div>
        </section>

        {recent.length > 0 && (
          <section aria-labelledby="recent-heading" className={styles.recent}>
            <h2 id="recent-heading" className={styles.sectionTitle}>
              <Translate id="home.recent">Recently added</Translate>
            </h2>
            <ul className={styles.recentList}>
              {recent.map((topic) => (
                <li key={topic.id} className={styles.recentItem}>
                  <Link to={`${base}${topic.permalink}`} className={styles.recentLink}>
                    {topic.title}
                  </Link>
                  {topic.isDemo && (
                    <span className={styles.demoTag}>
                      <Translate id="home.demoTag">Demo</Translate>
                    </span>
                  )}
                </li>
              ))}
            </ul>
          </section>
        )}

        <p className={styles.roadmapLink}>
          <Link to="/roadmap">
            <Translate id="home.roadmapLink">See the full roadmap</Translate> →
          </Link>
          <br />
          <Link to="/revision">
            <Translate id="home.revisionLink">One-page revision sheets</Translate> →
          </Link>
        </p>
      </main>
    </Layout>
  );
}
