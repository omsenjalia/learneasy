/**
 * Index from ref/Exam Papers.pdf. `codes` lists the subjects whose paper is in
 * static/papers/ (copied from ref/exam-papers/) as <code>-<season>-<year>.pdf.
 */
export type ExamPaper = {
  academicYear: string;
  exam: string;
  codes?: string[];
};

export const paperSubjects: Record<string, string> = {
  '105BS': 'Mathematics-II',
  '113ES': 'Basic Electronics',
  '102ES': 'Engineering Graphics and Design',
  '112SB': 'Web Technology',
  '101HS': 'English for Technical Communication',
};

const ALL = ['105BS', '113ES', '102ES', '112SB', '101HS'];

export const examPapers: ExamPaper[] = [
  {academicYear: '2025-26', exam: 'Summer 2026', codes: ALL},
  {academicYear: '2025-26', exam: 'Winter 2025', codes: ['113ES', '101HS']},
  {academicYear: '2024-25', exam: 'Summer 2025', codes: ALL},
  {academicYear: '2024-25', exam: 'Winter 2024', codes: ['113ES', '101HS']},
  {academicYear: '2023-24', exam: 'Summer 2024'},
  {academicYear: '2023-24', exam: 'Winter 2023'},
  {academicYear: '2022-23', exam: 'Summer 2023'},
  {academicYear: '2022-23', exam: 'Winter 2022'},
  {academicYear: '2021-22', exam: 'Summer 2022'},
  {academicYear: '2021-22', exam: 'Winter 2021'},
  {academicYear: '2020-21', exam: 'Summer 2021'},
  {academicYear: '2020-21', exam: 'Winter 2020'},
  {academicYear: '2019-20', exam: 'Summer 2020'},
  {academicYear: '2019-20', exam: 'Winter 2019'},
  {academicYear: '2018-19', exam: 'Summer 2019'},
  {academicYear: '2018-19', exam: 'Winter 2018'},
  {academicYear: '2017-18', exam: 'Summer 2018'},
  {academicYear: '2017-18', exam: 'Winter 2017'},
  {academicYear: '2016-17', exam: 'Summer 2017'},
  {academicYear: '2016-17', exam: 'Winter 2016'},
  {academicYear: '2015-16', exam: 'Summer 2016'},
  {academicYear: '2015-16', exam: 'Winter 2015'},
];
