import React, {useEffect, useMemo, useState} from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import Translate from '@docusaurus/Translate';
import {subjects} from '../data/subjects';
import {unitsWithQuestions} from '../data/questions';
import {
  certificateEligible,
  loadProgress,
  subjectBadge,
  tierLabel,
  type Attempt,
  type ProgressState,
} from '../lib/progress';
import styles from './certificates.module.css';

const NAME_KEY = 'learneasy-practice-name';

export default function CertificatesPage(): React.JSX.Element {
  const [progress, setProgress] = useState<ProgressState>({attempts: []});
  const [name, setName] = useState('');

  useEffect(() => {
    setProgress(loadProgress());
    try {
      setName(window.localStorage.getItem(NAME_KEY) ?? '');
    } catch {
      setName('');
    }
  }, []);

  const rows = useMemo(
    () =>
      subjects
        .filter((subject, index, all) => all.findIndex((s) => s.code === subject.code) === index)
        .filter((subject) => unitsWithQuestions(subject.code).length > 0)
        .map((subject) => {
          const unitCount = unitsWithQuestions(subject.code).length;
          return {
            subject,
            unitCount,
            badge: subjectBadge(subject.code, unitCount, progress.attempts),
            eligible: certificateEligible(subject.code, unitCount, progress.attempts),
            latest: [...progress.attempts]
              .reverse()
              .find((attempt) => attempt.subject === subject.code),
          };
        }),
    [progress.attempts],
  );

  const saveName = (value: string) => {
    setName(value);
    try {
      window.localStorage.setItem(NAME_KEY, value);
    } catch {
      // Name is only for the printed sheet; no need to store it if blocked.
    }
  };

  return (
    <Layout
      title="Certificates and badges"
      description="Practice-only certificates and badges generated from local test attempts.">
      <main className={styles.page}>
        <h1 className={styles.title}>
          <Translate id="certificates.title">Certificates and badges</Translate>
        </h1>
        <p className={styles.intro}>
          <Translate id="certificates.intro">
            These are practice records from tests you took on this device. They are not official college documents.
          </Translate>
        </p>

        <section className={`${styles.card} ${styles.noPrint}`} aria-labelledby="name-heading">
          <h2 id="name-heading" className={styles.sectionTitle}>
            <Translate id="certificates.nameTitle">Your name for the certificate</Translate>
          </h2>
          <label htmlFor="cert-name" className={styles.label}>
            <Translate id="certificates.nameLabel">Name</Translate>
          </label>
          <input
            id="cert-name"
            className={styles.input}
            value={name}
            maxLength={60}
            placeholder="Student name"
            onChange={(e) => saveName(e.target.value)}
          />
          <p className={styles.note}>
            <Translate id="certificates.nameNote">
              The name stays in this browser. It is never sent anywhere.
            </Translate>
          </p>
        </section>

        {rows.map(({subject, unitCount, badge, eligible, latest}) => (
          <section key={subject.code} className={styles.card} aria-labelledby={`cert-${subject.code}`}>
            <h2 id={`cert-${subject.code}`} className={styles.sectionTitle}>
              {subject.name} <span className={styles.code}>{subject.code}</span>
            </h2>
            <p>
              <Translate id="certificates.badgeLine" values={{tier: tierLabel(badge.tier), count: badge.unitsDone, total: unitCount}}>
                {'Badge: {tier}. Units attempted: {count} of {total}.'}
              </Translate>
            </p>
            <p className={styles.note}>
              {eligible ? (
                <Translate id="certificates.eligible">
                  Practice certificate unlocked.
                </Translate>
              ) : (
                <Translate id="certificates.notEligible">
                  Attempt every unit and keep the average at 70% or more to unlock it.
                </Translate>
              )}
            </p>
            <div className={styles.actions}>
              <button
                type="button"
                className={styles.primary}
                disabled={!eligible}
                onClick={() => window.print()}>
                <Translate id="certificates.print">Print certificate</Translate>
              </button>
              <button
                type="button"
                className={styles.secondary}
                disabled={!latest}
                onClick={() => window.print()}>
                <Translate id="certificates.printRemark">Print test remark</Translate>
              </button>
            </div>

            {eligible && (
              <article className={styles.sheet}>
                <p className={styles.sheetKicker}>LearnEasy · BVM IT Sem 2, Div 10</p>
                <h3 className={styles.sheetTitle}>
                  <Translate id="certificates.sheetTitle">Practice certificate</Translate>
                </h3>
                <p>
                  <Translate id="certificates.sheetAward">
                    This practice record is awarded to
                  </Translate>
                </p>
                <p className={styles.sheetName}>{name || '________________'}</p>
                <p>
                  <Translate
                    id="certificates.sheetBody"
                    values={{subject: subject.name, code: subject.code, tier: tierLabel(badge.tier)}}>
                    {'for completing all units of {subject} ({code}) with a {tier} practice badge.'}
                  </Translate>
                </p>
                <p className={styles.sheetDate}>{new Date().toLocaleDateString()}</p>
                <p className={styles.sheetFoot}>
                  <Translate id="certificates.sheetFoot">
                    Practice only · Not an official college certificate
                  </Translate>
                </p>
              </article>
            )}

            {latest && (
              <article className={styles.sheet}>
                <p className={styles.sheetKicker}>LearnEasy · Test remark</p>
                <h3 className={styles.sheetTitle}>
                  <Translate id="certificates.remarkTitle">Test remark</Translate>
                </h3>
                <p className={styles.sheetName}>{name || '________________'}</p>
                <p>
                  <Translate
                    id="certificates.remarkBody"
                    values={{subject: subject.name, score: latest.score, correct: latest.correct, total: latest.total}}>
                    {'{subject}: {score}% ({correct}/{total}) in a practice test on this device.'}
                  </Translate>
                </p>
                {latest.breakdown.length > 0 && (
                  <ul className={styles.sheetList}>
                    {latest.breakdown.map((row) => (
                      <li key={row.topic}>
                        {row.topic}: {row.correct}/{row.total}
                      </li>
                    ))}
                  </ul>
                )}
                <p className={styles.sheetDate}>{new Date(latest.at).toLocaleString()}</p>
                <p className={styles.sheetFoot}>
                  <Translate id="certificates.sheetFoot">
                    Practice only · Not an official college certificate
                  </Translate>
                </p>
              </article>
            )}
          </section>
        ))}

        <p className={styles.footerLink}>
          <Link to="/tests">
            <Translate id="certificates.takeTest">Take a practice test</Translate>
          </Link>
        </p>
      </main>
    </Layout>
  );
}
