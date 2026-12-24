import {subjects} from '../subjects';
import {egdQuestions} from './egd';
import {electronicsQuestions} from './electronics';
import {englishQuestions} from './english';
import {mathsQuestions} from './maths';
import {seminarQuestions} from './seminar';
import type {PracticeQuestion} from './types';

export type {PracticeQuestion} from './types';

/** AI-prepared questions from checked topic material, stored in the site. */
export const questions: PracticeQuestion[] = [
  ...mathsQuestions,
  ...electronicsQuestions,
  ...egdQuestions,
  ...englishQuestions,
  ...seminarQuestions,
];

export function unitsWithQuestions(subject: string): number[] {
  const units = new Set(
    questions.filter((q) => q.subject === subject).map((q) => q.unit),
  );
  return [...units].sort((a, b) => a - b);
}

export function subjectsWithQuestions(): string[] {
  return subjects
    .map((s) => s.code)
    .filter((code, index, all) => all.indexOf(code) === index)
    .filter((code) => questions.some((q) => q.subject === code));
}

/** Pick up to `limit` questions, in a random order, for a subject and optional unit. */
export function pickQuestions(subject: string, unit: number | 'all', limit = 10): PracticeQuestion[] {
  const pool = questions.filter(
    (q) => q.subject === subject && (unit === 'all' || q.unit === unit),
  );
  const shuffled = [...pool];
  for (let i = shuffled.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1));
    [shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]];
  }
  return shuffled.slice(0, limit);
}
