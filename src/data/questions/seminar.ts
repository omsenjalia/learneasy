import type {PracticeQuestion} from './types';

const seminar = 'How to run your seminar';

export const seminarQuestions: PracticeQuestion[] = [
  {
    id: '116ES-1-1',
    subject: '116ES',
    unit: 1,
    topic: seminar,
    prompt: 'What is the first step in a seminar assignment?',
    choices: [
      'Print the final report',
      'Choose a current engineering topic',
      'Book a presentation room',
      'Vote for a speaker',
    ],
    answer: 1,
    explanation: 'The seminar starts with choosing a suitable current engineering topic.',
  },
  {
    id: '116ES-1-2',
    subject: '116ES',
    unit: 1,
    topic: seminar,
    prompt: 'Why is a weekly report useful during a seminar?',
    choices: [
      'It replaces the presentation',
      'It records progress and keeps the work on schedule',
      'It gives extra marks without work',
      'It is only for the teacher',
    ],
    answer: 1,
    explanation: 'A weekly report tracks what was done and what remains, so the final submission is not rushed.',
  },
];
