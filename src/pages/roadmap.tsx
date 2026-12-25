import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import Translate from '@docusaurus/Translate';
import useBaseUrl from '@docusaurus/useBaseUrl';
import {subjects} from '../data/subjects';
import {useTopics} from '../types/topics';
import styles from './roadmap.module.css';

export default function Roadmap(): React.JSX.Element {
  const {topics} = useTopics();
  const base = useBaseUrl('/').replace(/\/+$/, '');
  const live = topics.filter((t) => t.live && !t.isDemo);
  const demo = topics.filter((t) => t.live && t.isDemo);

  return (
    <Layout
      title="Roadmap"
      description="Which LearnEasy topics are live and which are coming next.">
      <main className={styles.page}>
        <h1 className={styles.title}>
          <Translate id="roadmap.title">Roadmap</Translate>
        </h1>
        <p className={styles.intro}>
          <Translate id="roadmap.intro">
            Every topic in the BVM syllabus, in one place. Live topics are ready to read. The rest
            are coming soon.
          </Translate>
        </p>

        {subjects.map((subject) => {
          const subjectLive = live.filter((t) => t.relativePath.startsWith(`${subject.slug}/`));
          return (
            <section key={subject.slug} className={styles.subject} aria-labelledby={subject.slug}>
              <h2 id={subject.slug} className={styles.subjectTitle}>
                {subject.name} <span className={styles.code}>{subject.code}</span>
              </h2>
              <ul className={styles.unitList}>
                {subject.units.map((unit) => {
                  const unitLive = subjectLive.filter((t) => Number(t.unit) === unit.number);
                  return (
                    <li key={unit.number} className={styles.unit}>
                      <div className={styles.unitHead}>
                        <span className={styles.unitName}>
                          <span className={styles.unitNum}>{unit.number}</span>
                          {unit.name}
                        </span>
                        {unitLive.length > 0 ? (
                          <span className={styles.badgeLive}>
                            <Translate
                              id="roadmap.liveCount"
                              values={{count: unitLive.length}}>
                              {'{count} live'}
                            </Translate>
                          </span>
                        ) : (
                          <span className={styles.badgeSoon}>
                            <Translate id="roadmap.comingSoon">Coming soon</Translate>
                          </span>
                        )}
                      </div>
                      {unitLive.length > 0 && (
                        <ul className={styles.topicList}>
                          {unitLive.map((topic) => (
                            <li key={topic.id}>
                              <Link to={`${base}${topic.permalink}`}>{topic.title}</Link>
                            </li>
                          ))}
                        </ul>
                      )}
                    </li>
                  );
                })}
              </ul>

              <h3 className={styles.practicalsTitle}>
                <Translate id="roadmap.practicals">Practicals</Translate>
              </h3>
              {subject.practicals ? (
                <ul className={styles.unitList}>
                  {subject.practicals.map((group) => (
                    <li key={group.slug} className={styles.unit}>
                      <div className={styles.unitHead}>
                        <span className={styles.unitName}>{group.name}</span>
                        <span className={styles.badgeSoon}>
                          <Translate id="roadmap.comingSoon">Coming soon</Translate>
                        </span>
                      </div>
                      <ul className={styles.topicList}>
                        {group.items.map((item) => (
                          <li key={item.number} className={styles.practicalItem}>
                            {item.number}. {item.name}
                          </li>
                        ))}
                      </ul>
                    </li>
                  ))}
                </ul>
              ) : (
                <p className={styles.empty}>
                  <Translate id="roadmap.practicalsSoon">
                    Practical list will be added later.
                  </Translate>
                </p>
              )}
            </section>
          );
        })}

        {demo.length > 0 && (
          <section className={styles.subject} aria-labelledby="demo">
            <h2 id="demo" className={styles.subjectTitle}>
              <Translate id="roadmap.demoTitle">Demo (temporary)</Translate>
            </h2>
            <ul className={styles.topicList}>
              {demo.map((topic) => (
                <li key={topic.id}>
                  <Link to={`${base}${topic.permalink}`}>{topic.title}</Link>
                </li>
              ))}
            </ul>
          </section>
        )}
      </main>
    </Layout>
  );
}
