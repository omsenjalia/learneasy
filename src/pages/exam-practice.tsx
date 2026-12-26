import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import Translate from '@docusaurus/Translate';
import useBaseUrl from '@docusaurus/useBaseUrl';
import {examPapers, paperSubjects} from '../data/exam-papers';
import styles from './exam-practice.module.css';

export default function ExamPracticePage(): React.JSX.Element {
  const papersBase = useBaseUrl('/papers/');
  return (
    <Layout
      title="Exam paper practice"
      description="BVM end-semester question papers, listed by year.">
      <main className={styles.page}>
        <h1 className={styles.title}>
          <Translate id="exams.title">Exam paper practice</Translate>
        </h1>
        <p className={styles.intro}>
          <Translate id="exams.available">
            Open any of the 14 question papers we have, from Winter 2024 to Summer 2026. Older papers are not added yet.
          </Translate>
        </p>
        <p className={styles.note}>
          <Link to="/pyq">
            <Translate id="exams.pyqLink">See the questions chapter by chapter, with solutions</Translate>
          </Link>
        </p>

        <section className={styles.card} aria-labelledby="papers-heading">
          <h2 id="papers-heading" className={styles.sectionTitle}>
            <Translate id="exams.listTitle">Paper list since 2015-16</Translate>
          </h2>
          <ul className={styles.list}>
            {examPapers.map((paper) => (
              <li key={`${paper.academicYear}-${paper.exam}`} className={styles.item}>
                <span className={styles.year}>{paper.academicYear}</span>
                <span>{paper.exam}</span>
                {paper.codes ? (
                  <ul className={styles.papers}>
                    {paper.codes.map((code) => (
                      <li key={code}>
                        <a
                          href={`${papersBase}${code}-${paper.exam.toLowerCase().replace(' ', '-')}.pdf`}
                          target="_blank"
                          rel="noopener">
                          {paperSubjects[code]} ({code})
                        </a>
                      </li>
                    ))}
                  </ul>
                ) : (
                  <span className={styles.soon}>
                    <Translate id="exams.notAdded">Not added yet</Translate>
                  </span>
                )}
              </li>
            ))}
          </ul>
        </section>

        <p className={styles.footerLink}>
          <Link to="/tests">
            <Translate id="exams.takeTest">Practise with generated tests instead</Translate>
          </Link>
        </p>
      </main>
    </Layout>
  );
}
