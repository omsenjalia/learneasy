/**
 * Single source of truth for the subject skeleton.
 * Units follow the BVM syllabus as listed in prompt.md section 8.
 * Topic lists are NOT stored here. They arrive later as finished .mdx files.
 */

export type SubjectUnit = {
  number: number;
  name: string;
  slug: string;
};

export type PracticalGroup = {
  name: string;
  slug: string;
  items: {number: number; name: string}[];
};

export type Subject = {
  slug: string;
  name: string;
  code: string;
  /** Short line used on the home page card. */
  blurb: string;
  units: SubjectUnit[];
  /** Only filled when prompt.md gives an official list (EGD). */
  practicals?: PracticalGroup[];
};

export const subjects: Subject[] = [
  {
    slug: 'mathematics-ii',
    name: 'Mathematics-II',
    code: '105BS',
    blurb: 'Matrices, differential equations and complex variables.',
    units: [
      {number: 1, name: 'Matrices', slug: 'matrices'},
      {
        number: 2,
        name: 'Ordinary differential equations of higher order',
        slug: 'ordinary-differential-equations-of-higher-order',
      },
      {
        number: 3,
        name: 'Complex variable: differentiation',
        slug: 'complex-variable-differentiation',
      },
      {
        number: 4,
        name: 'Complex variable: integration',
        slug: 'complex-variable-integration',
      },
    ],
  },
  {
    slug: 'mathematics-ii-tutorials',
    name: 'Mathematics-II Tutorials',
    code: '105BS',
    blurb: 'Worked module notes and tutorial sheets for Mathematics-II.',
    units: [
      {
        number: 1,
        name: 'Matrices: module notes and tutorial sheets',
        slug: 'matrices-tutorial',
      },
    ],
  },
  {
    slug: 'basic-electronics',
    name: 'Basic Electronics',
    code: '113ES',
    blurb: 'Diodes, transistors, op-amps and power supplies.',
    units: [
      {number: 1, name: 'Introduction to electronics', slug: 'introduction-to-electronics'},
      {number: 2, name: 'Current and voltage sources', slug: 'current-and-voltage-sources'},
      {number: 3, name: 'Semiconductor diodes', slug: 'semiconductor-diodes'},
      {number: 4, name: 'Regulated power supply', slug: 'regulated-power-supply'},
      {number: 5, name: 'BJT', slug: 'bjt'},
      {number: 6, name: 'Operational amplifiers', slug: 'operational-amplifiers'},
      {number: 7, name: 'Electronic communication', slug: 'electronic-communication'},
    ],
  },
  {
    slug: 'engineering-graphics-and-design',
    name: 'Engineering Graphics and Design',
    code: '102ES',
    blurb: 'Engineering curves, projections and 3D modelling.',
    units: [
      {number: 1, name: 'Introduction', slug: 'introduction'},
      {number: 2, name: 'Engineering curves', slug: 'engineering-curves'},
      {
        number: 3,
        name: 'Projections of points, lines and planes',
        slug: 'projections-of-points-lines-and-planes',
      },
      {number: 4, name: 'Orthographic projections', slug: 'orthographic-projections'},
      {number: 5, name: '3D geometric modelling', slug: '3d-geometric-modelling'},
      {number: 6, name: 'Assembly and animation', slug: 'assembly-and-animation'},
    ],
    practicals: [
      {
        name: 'Part A: Sketchbook',
        slug: 'part-a-sketchbook',
        items: [
          {
            number: 1,
            name: 'Introduction: geometric constructions, dimensioning, projections',
          },
          {number: 2, name: 'Orthographic views'},
          {number: 3, name: 'Engineering curves'},
          {number: 4, name: 'Projections of points and lines'},
          {number: 5, name: 'Projections of planes'},
          {number: 6, name: 'Isometric views and projections'},
        ],
      },
      {
        name: 'Part B: Fusion 360',
        slug: 'part-b-fusion-360',
        items: [
          {number: 1, name: 'Sketch module'},
          {number: 2, name: '2D sections with constraints'},
          {number: 3, name: 'Extrude'},
          {number: 4, name: 'Revolve'},
          {number: 5, name: 'Holes, ribs, draft, shell'},
          {number: 6, name: 'Pattern and mirror'},
          {number: 7, name: 'Assembly modelling (bottom-up)'},
        ],
      },
    ],
  },
  {
    slug: 'web-technology',
    name: 'Web Technology',
    code: '112SB',
    blurb: 'HTTP, HTML, CSS, JavaScript and XML.',
    units: [
      {number: 1, name: 'Web server and HTTP', slug: 'web-server-and-http'},
      {number: 2, name: 'Web design', slug: 'web-design'},
      {number: 3, name: 'HTML', slug: 'html'},
      {number: 4, name: 'HTML5', slug: 'html5'},
      {number: 5, name: 'Style sheets (CSS, Bootstrap)', slug: 'style-sheets-css-bootstrap'},
      {number: 6, name: 'JavaScript and DHTML', slug: 'javascript-and-dhtml'},
      {number: 7, name: 'XML', slug: 'xml'},
      {number: 8, name: 'HTML/CSS editors', slug: 'html-css-editors'},
    ],
  },
  {
    slug: 'seminar',
    name: 'Seminar',
    code: '116ES',
    blurb: 'Choose a current engineering topic, research it and present it.',
    units: [{number: 1, name: 'Seminar work', slug: 'seminar'}],
  },
  {
    slug: 'english-for-technical-communication',
    name: 'English for Technical Communication',
    code: '101HS',
    blurb: 'Vocabulary, writing skills and common errors.',
    units: [
      {number: 1, name: 'Vocabulary building', slug: 'vocabulary-building'},
      {number: 2, name: 'Basic writing skills', slug: 'basic-writing-skills'},
      {number: 3, name: 'Identifying common errors', slug: 'identifying-common-errors'},
      {
        number: 4,
        name: 'Nature and style of sensible writing',
        slug: 'nature-and-style-of-sensible-writing',
      },
      {number: 5, name: 'Writing practices', slug: 'writing-practices'},
      {number: 6, name: 'Language skills', slug: 'language-skills'},
    ],
  },
];

/** Folder name for a unit, e.g. "01-matrices". */
export function unitFolder(unit: SubjectUnit): string {
  return `${String(unit.number).padStart(2, '0')}-${unit.slug}`;
}

export function subjectFolder(subject: Subject): string {
  return subject.slug;
}

/** Returns the subject for a subject_code like "105BS", if it exists. */
export function subjectByCode(code: string | undefined): Subject | undefined {
  if (!code) return undefined;
  return subjects.find((s) => s.code === code);
}
