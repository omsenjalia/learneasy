import React, {useEffect, useMemo, useState} from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import Translate from '@docusaurus/Translate';
import useBaseUrl from '@docusaurus/useBaseUrl';
import {subjects} from '../data/subjects';
import {
  pickQuestions,
  subjectsWithQuestions,
  unitsWithQuestions,
  type PracticeQuestion,
} from '../data/questions';
import {
  certificateEligible,
  loadProgress,
  saveAttempt,
  subjectBadge,
  tierLabel,
  type Attempt,
  type ProgressState,
} from '../lib/progress';
import {useTopics} from '../types/topics';
import styles from './tests.module.css';

type Phase = 'setup' | 'running' | 'done';

export default function TestsPage(): React.JSX.Element {
  const {topics} = useTopics();
  const base = useBaseUrl('/').replace(/\/+$/, '');
  const available = subjectsWithQuestions();
  const [subject, setSubject] = useState(available[0] ?? '');
  const units = useMemo(() => (subject ? unitsWithQuestions(subject) : []), [subject]);
  const [unit, setUnit] = useState<number | 'all'>('all');
  const [phase, setPhase] = useState<Phase>('setup');
  const [testQuestions, setTestQuestions] = useState<PracticeQuestion[]>([]);
  const [current, setCurrent] = useState(0);
  const [choice, setChoice] = useState<number | null>(null);
  const [answers, setAnswers] = useState<Record<string, number>>({});
  const [progress, setProgress] = useState<ProgressState>({attempts: []});
  const [lastAttempt, setLastAttempt] = useState<Attempt | null>(null);

  useEffect(() => setProgress(loadProgress()), []);

  const unitCount = units.length || 1;
  const badge = subjectBadge(subject, unitCount, progress.attempts);
  const eligible = certificateEligible(subject, unitCount, progress.attempts);

  const start = () => {
    const picked = pickQuestions(subject, unit, 10);
    if (picked.length === 0) return;
    setTestQuestions(picked);
    setAnswers({});
    setCurrent(0);
    setChoice(null);
    setLastAttempt(null);
    setPhase('running');
  };

  const finish = (finalAnswers: Record<string, number>) => {
    let correct = 0;
    const breakdownMap = new Map<string, {correct: number; total: number}>();
    testQuestions.forEach((q) => {
      const got = finalAnswers[q.id] === q.answer;
      if (got) correct += 1;
      const row = breakdownMap.get(q.topic) ?? {correct: 0, total: 0};
      row.total += 1;
      if (got) row.correct += 1;
      breakdownMap.set(q.topic, row);
    });
    const attempt: Attempt = {
      subject,
      scope: unit === 'all' ? 'all' : 'unit',
      unit: unit === 'all' ? undefined : unit,
      score: Math.round((correct / testQuestions.length) * 100),
      correct,
      total: testQuestions.length,
      at: new Date().toISOString(),
      breakdown: [...breakdownMap].map(([topic, row]) => ({topic, ...row})),
    };
    setProgress(saveAttempt(attempt));
    setLastAttempt(attempt);
    setPhase('done');
  };

  const next = () => {
    if (choice === null) return;
    const q = testQuestions[current];
    const finalAnswers = {...answers, [q.id]: choice};
    setAnswers(finalAnswers);
    if (current + 1 === testQuestions.length) {
      finish(finalAnswers);
      return;
    }
    setCurrent(current + 1);
    setChoice(
      finalAnswers[testQuestions[current + 1].id] ?? null,
    );
  };

  const weak = lastAttempt
    ? lastAttempt.breakdown.filter((row) => row.correct < row.total)
    : [];

  const topicLink = (title: string) =>
    topics.find((t) => t.live && t.title === title)?.permalink;

  return (
    <Layout
      title="Practice tests"
      description="Short practice tests from checked LearnEasy notes. No account needed.">
      <main className={styles.page}>
        <h1 className={styles.title}>
          <Translate id="tests.title">Practice tests</Translate>
        </h1>
        <p className={styles.intro}>
          <Translate id="tests.intro">
            Pick a subject and answer ten questions. Your result stays in this browser only.
          </Translate>
        </p>
        <p className={styles.note}>
          <Translate id="tests.englishNote">
            Questions are in English because your exams are in English. No internet or login is needed.
          </Translate>
        </p>

        {phase === 'setup' && (
          <section className={styles.card} aria-labelledby="setup-heading">
            <h2 id="setup-heading" className={styles.sectionTitle}>
              <Translate id="tests.setupTitle">Set up your test</Translate>
            </h2>
            <div className={styles.field}>
              <label htmlFor="test-subject">
                <Translate id="tests.subject">Subject</Translate>
              </label>
              <select
                id="test-subject"
                value={subject}
                onChange={(e) => {
                  setSubject(e.target.value);
                  setUnit('all');
                }}>
                {available.map((code) => (
                  <option key={code} value={code}>
                    {subjects.find((s) => s.code === code)?.name ?? code} ({code})
                  </option>
                ))}
              </select>
            </div>
            <div className={styles.field}>
              <label htmlFor="test-unit">
                <Translate id="tests.unit">Unit</Translate>
              </label>
              <select
                id="test-unit"
                value={unit}
                onChange={(e) => setUnit(e.target.value === 'all' ? 'all' : Number(e.target.value))}>
                <option value="all">
                  <Translate id="tests.allUnits">All available units</Translate>
                </option>
                {units.map((n) => (
                  <option key={n} value={n}>
                    <Translate id="tests.unitNumber" values={{n}}>
                      {'Unit {n}'}
                    </Translate>
                  </option>
                ))}
              </select>
            </div>
            <p className={styles.note}>
              <Translate id="tests.aiNote">
                Questions are prepared in advance from checked notes by AI. There is no live AI call.
              </Translate>
            </p>
            <button type="button" className={styles.primary} onClick={start}>
              <Translate id="tests.start">Start test</Translate>
            </button>
          </section>
        )}

        {phase === 'running' && testQuestions[current] && (
          <section className={styles.card} aria-labelledby="question-heading">
            <p className={styles.progressText}>
              <Translate id="tests.questionCount" values={{current: current + 1, total: testQuestions.length}}>
                {'Question {current} of {total}'}
              </Translate>
            </p>
            <div
              className={styles.progressTrack}
              role="progressbar"
              aria-valuenow={current + 1}
              aria-valuemin={1}
              aria-valuemax={testQuestions.length}>
              <div
                className={styles.progressFill}
                style={{width: `${((current + 1) / testQuestions.length) * 100}%`}}
              />
            </div>
            <fieldset className={styles.question}>
              <legend id="question-heading" className={styles.questionText}>
                {testQuestions[current].prompt}
              </legend>
              {testQuestions[current].choices.map((choiceText, index) => (
                <label key={choiceText} className={styles.choice}>
                  <input
                    type="radio"
                    name={`q-${testQuestions[current].id}`}
                    checked={choice === index}
                    onChange={() => setChoice(index)}
                  />
                  <span>{choiceText}</span>
                </label>
              ))}
            </fieldset>
            <div className={styles.actions}>
              <button
                type="button"
                className={styles.secondary}
                disabled={current === 0}
                onClick={() => {
                  setCurrent(current - 1);
                  setChoice(answers[testQuestions[current - 1].id] ?? null);
                }}>
                <Translate id="tests.back">Back</Translate>
              </button>
              <button type="button" className={styles.primary} disabled={choice === null} onClick={next}>
                {current + 1 === testQuestions.length ? (
                  <Translate id="tests.finish">Finish</Translate>
                ) : (
                  <Translate id="tests.next">Next</Translate>
                )}
              </button>
            </div>
          </section>
        )}

        {phase === 'done' && lastAttempt && (
          <section className={styles.card} aria-labelledby="result-heading">
            <h2 id="result-heading" className={styles.sectionTitle}>
              <Translate id="tests.resultTitle">Your result</Translate>
            </h2>
            <p className={styles.score}>
              {lastAttempt.score}% ({lastAttempt.correct}/{lastAttempt.total})
            </p>
            <h3 className={styles.subTitle}>
              <Translate id="tests.summaryTitle">Summary</Translate>
            </h3>
            <p>
              {lastAttempt.score >= 85 ? (
                <Translate id="tests.summaryStrong">
                  Strong work. You answered most questions correctly.
                </Translate>
              ) : lastAttempt.score >= 50 ? (
                <Translate id="tests.summaryMiddle">
                  You are on the right track. Revise the topics below and try again.
                </Translate>
              ) : (
                <Translate id="tests.summaryWeak">
                  Start with the revision links below, then take a shorter unit test.
                </Translate>
              )}
            </p>
            <h3 className={styles.subTitle}>
              <Translate id="tests.insightTitle">Insights</Translate>
            </h3>
            {weak.length === 0 ? (
              <p>
                <Translate id="tests.noWeak">
                  No weak topic in this test. Keep practising to stay ready.
                </Translate>
              </p>
            ) : (
              <ul className={styles.list}>
                {weak.map((row) => {
                  const href = topicLink(row.topic);
                  return (
                    <li key={row.topic}>
                      {row.topic}: {row.correct}/{row.total}
                      {href && (
                        <>
                          {' — '}
                          <Link to={`${base}${href}`}>
                            <Translate id="tests.revise">Revise this topic</Translate>
                          </Link>
                        </>
                      )}
                    </li>
                  );
                })}
              </ul>
            )}
            <p className={styles.note}>
              <Translate id="tests.badgeStatus" values={{tier: tierLabel(badge.tier), count: badge.unitsDone, total: unitCount}}>
                {'Badge: {tier}. Units attempted: {count} of {total}.'}
              </Translate>
            </p>
            <p className={styles.note}>
              {eligible ? (
                <Translate id="tests.certificateReady">
                  You can now print a practice certificate.
                </Translate>
              ) : (
                <Translate id="tests.certificateNotReady">
                  Certificates open after every unit is attempted with an average of at least 70%.
                </Translate>
              )}
            </p>
            <div className={styles.actions}>
              <button type="button" className={styles.primary} onClick={start}>
                <Translate id="tests.retake">Take another test</Translate>
              </button>
              <Link className={styles.secondaryLink} to="/certificates">
                <Translate id="tests.openCertificates">Open certificates</Translate>
              </Link>
            </div>
          </section>
        )}
      </main>
    </Layout>
  );
}
