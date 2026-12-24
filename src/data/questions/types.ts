export type PracticeQuestion = {
  id: string;
  /** Subject code used by the progress store, e.g. "113ES". */
  subject: string;
  /** Syllabus unit number. */
  unit: number;
  /** Exact English topic title, used to link back for revision. */
  topic: string;
  prompt: string;
  choices: string[];
  /** Zero-based index of the correct choice. */
  answer: number;
  explanation: string;
};
