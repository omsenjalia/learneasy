import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import Translate from '@docusaurus/Translate';
import {examPapers} from '../data/exam-papers';
import styles from './exam-practice.module.css';

export default function ExamPracticePage(): React.JSX.Element {
  return (
    <Layout
      title="Exam paper practice"
      description="BVM end-semester papers listed by year. Actual paper PDFs are still coming.">
      <main className={styles.page}>
        <h1 className={styles.title}>
          <Translate id="exams.title">Exam paper practice</Translate>
        </h1>
        <p className={styles.intro}>
          <Translate id="exams.intro">
            These are the end-semester papers listed in the BVM index. The question papers themselves have not been supplied yet.
          </Translate>
        </p>
        <p className={styles.note}>
          <Translate id="exams.note">
            Nothing is invented here. When the real PDFs arrive, each row will open the actual paper.
          </Translate>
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
                <span className={styles.soon}>
                  <Translate id="exams.paperSoon">PDF coming soon</Translate>
                </span>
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
