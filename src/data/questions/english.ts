import type {PracticeQuestion} from './types';

const letters = 'Business letter formats';
const autobiography = 'Practical 1: Autobiography';

export const englishQuestions: PracticeQuestion[] = [
  {
    id: '101HS-6-1',
    subject: '101HS',
    unit: 6,
    topic: letters,
    prompt: 'Which date format is correct for a formal business letter?',
    choices: ['12/1/26', '1 Dec 26', '1 December 2026', 'December 1st, 2026 only'],
    answer: 2,
    explanation: 'Write the day, full month and year: 1 December 2026.',
  },
  {
    id: '101HS-6-2',
    subject: '101HS',
    unit: 6,
    topic: letters,
    prompt: 'What is the job of the first body paragraph in the class three-paragraph plan?',
    choices: [
      'Give the complaint only',
      'Introduce the purpose and important details',
      'List the enclosures',
      'Write the signature',
    ],
    answer: 1,
    explanation: 'Paragraph 1 introduces the purpose, details, event information and place names.',
  },
  {
    id: '101HS-6-3',
    subject: '101HS',
    unit: 6,
    topic: letters,
    prompt: 'Where should an Enclosures line be written?',
    choices: [
      'Before the date',
      'After the signature',
      'Inside the salutation',
      'In the receiver’s address',
    ],
    answer: 1,
    explanation: 'List attachments under Enclosures: below the signature and name.',
  },
  {
    id: '101HS-6-4',
    subject: '101HS',
    unit: 6,
    topic: letters,
    prompt: 'In full block style, where does every part of the letter start?',
    choices: ['The middle', 'The right margin', 'The left margin', 'A new page'],
    answer: 2,
    explanation: 'In full block style, every part starts at the left margin.',
  },
  {
    id: '101HS-6-5',
    subject: '101HS',
    unit: 6,
    topic: autobiography,
    prompt: 'What belongs in paragraph 2 of the Autobiography blueprint?',
    choices: [
      'School life, routine and important people',
      'Only medals',
      'Only the date of birth',
      'The Enclosures line',
    ],
    answer: 0,
    explanation: 'Paragraph 2 covers school life, role, daily routine, subjects and important people.',
  },
  {
    id: '101HS-6-6',
    subject: '101HS',
    unit: 6,
    topic: autobiography,
    prompt: 'Why should likes and dislikes include words such as “because” and “so”?',
    choices: [
      'They make the paragraph longer',
      'They give reasons and connect ideas with logic',
      'They replace the heading',
      'They are required only in business letters',
    ],
    answer: 1,
    explanation: 'Reason and result linkers show logic and connect the sentences.',
  },
];
