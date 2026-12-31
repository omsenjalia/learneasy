#!/usr/bin/env node
/**
 * LearnEasy content checker.
 *
 * Runs before every build (and in CI). Fails with a clear list of problems if:
 *  - a published/checked topic is missing required front matter
 *  - a published/checked topic is missing a required section
 *  - a formula does not parse in KaTeX
 *  - an image is missing alt text
 *  - a translated topic is missing translation_status
 *
 * Draft topics are only checked for valid YAML front matter.
 */
import fs from 'node:fs';
import path from 'node:path';
import process from 'node:process';
import yaml from 'js-yaml';
import katex from 'katex';
import {createRequire} from 'node:module';

// The KaTeX stylesheet (top-level package) must match the renderer used by rehype-katex.
const requireHere = createRequire(import.meta.url);
const renderer = createRequire(requireHere.resolve('rehype-katex'))('katex').version;
if (renderer !== katex.version) {
  console.error(`KaTeX version mismatch: stylesheet ${katex.version}, renderer ${renderer}.`);
  process.exit(1);
}

const ROOT = process.cwd();
const DOCS_DIR = path.join(ROOT, 'docs');
const I18N_DOCS_DIR = path.join(ROOT, 'i18n');

const REQUIRED_FRONT_MATTER = ['title', 'subject_code', 'unit', 'status', 'last_checked', 'sources'];
const VALID_STATUS = new Set(['draft', 'checked', 'published']);
const VALID_TRANSLATION_STATUS = new Set(['ai-draft', 'checked']);

const REQUIRED_SECTIONS = {
  en: [
    "What you'll learn",
    'Why it matters',
    'Before you start',
    'The core idea',
    'Step by step',
    'Worked examples',
    'See it',
    'Common mistakes',
    'Exam alert',
    'Quick recap',
    'Practice questions',
    'Sources',
  ],
  hi: [
    'आप क्या सीखेंगे',
    'यह क्यों ज़रूरी है',
    'शुरू करने से पहले',
    'मुख्य विचार',
    'कदम दर कदम',
    'हल किए गए उदाहरण',
    'इसे देखें',
    'आम गलतियाँ',
    'परीक्षा अलर्ट',
    'झटपट दोहराव',
    'अभ्यास प्रश्न',
    'स्रोत',
  ],
  gu: [
    'તમે શું શીખશો',
    'આ કેમ મહત્વનું છે',
    'શરૂ કરતાં પહેલાં',
    'મુખ્ય વિચાર',
    'પગલું પગલું',
    'ઉકેલેલા ઉદાહરણો',
    'તેને જુઓ',
    'સામાન્ય ભૂલો',
    'પરીક્ષા ચેતવણી',
    'ઝડપી પુનરાવર્તન',
    'અભ્યાસ પ્રશ્નો',
    'સ્રોત',
  ],
};

const SUBTOPIC_SECTIONS = ['In plain words', 'How to do it', 'Remember'];

const errors = [];
const warnings = [];
let checkedFiles = 0;
let liveTopics = 0;

function rel(file) {
  return path.relative(ROOT, file).split(path.sep).join('/');
}

function walk(dir, out = []) {
  if (!fs.existsSync(dir)) return out;
  for (const entry of fs.readdirSync(dir, {withFileTypes: true})) {
    if (entry.name.startsWith('_')) continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) walk(full, out);
    else if (entry.isFile()) out.push(full);
  }
  return out;
}

function parseFrontMatter(raw, file) {
  const text = raw.replace(/^\uFEFF/, '');
  if (!text.startsWith('---')) {
    errors.push(`${rel(file)}: missing YAML front matter (file must start with ---)`);
    return {data: null, body: text};
  }
  const end = text.indexOf('\n---', 3);
  if (end === -1) {
    errors.push(`${rel(file)}: front matter is not closed with ---`);
    return {data: null, body: text};
  }
  try {
    const data = yaml.load(text.slice(3, end)) || {};
    return {data, body: text.slice(end + 4)};
  } catch (err) {
    errors.push(`${rel(file)}: invalid YAML front matter: ${err.message}`);
    return {data: null, body: text.slice(end + 4)};
  }
}

function normalise(value) {
  return String(value).trim().toLowerCase().replace(/\s+/g, ' ');
}

function stripCode(body) {
  return body
    .replace(/```[\s\S]*?```/g, '')
    .replace(/~~~[\s\S]*?~~~/g, '')
    .replace(/`[^`\n]*`/g, '');
}

function checkFormulas(body, file) {
  const text = stripCode(body);
  const display = [];
  const withoutDisplay = text.replace(/\$\$([\s\S]+?)\$\$/g, (_, expr) => {
    display.push(expr);
    return ' ';
  });
  const inline = [];
  for (const match of withoutDisplay.matchAll(/\$([^$\n]+?)\$/g)) {
    inline.push(match[1]);
  }

  const check = (expr, displayMode) => {
    try {
      katex.renderToString(expr, {throwOnError: true, strict: 'ignore', displayMode});
    } catch (err) {
      errors.push(
        `${rel(file)}: broken formula (${displayMode ? 'display' : 'inline'}): ${JSON.stringify(
          expr.trim().slice(0, 80),
        )} -> ${err.message}`,
      );
    }
  };

  display.forEach((expr) => check(expr, true));
  inline.forEach((expr) => check(expr, false));
}

function checkImages(body, file) {
  const text = stripCode(body);
  for (const match of text.matchAll(/!\[([^\]]*)\]\([^)]+\)/g)) {
    if (!match[1].trim()) {
      errors.push(`${rel(file)}: image is missing alt text: ${match[0]}`);
    }
  }
  for (const match of text.matchAll(/<img\b[^>]*>/gi)) {
    if (!/\balt\s*=\s*["'][^"']+["']/i.test(match[0])) {
      errors.push(`${rel(file)}: <img> is missing alt text: ${match[0].slice(0, 80)}`);
    }
  }
}

/**
 * Locked owner rule for Mathematics-II (105BS):
 * every example/numerical sent by the owner must appear as its own numbered
 * heading, in order, with no skipped or merged examples, and must be solved
 * step by step. Tutorial questions keep the PDF's own Q1(a), Q2, Q3 labels.
 * This fails the build rather than relying on memory.
 */
function checkMathsExamples(body, data, file) {
  if (String(data.subject_code || '').trim() !== '105BS') return;

  const lines = body.split('\n');
  const exampleHeading = /^###\s+Example\s+(\d+)\b/i;
  const questionHeading = /^###\s+Q(\d+)(?:\(([a-z])\))?/i;
  const starts = [];
  lines.forEach((line, index) => {
    const example = exampleHeading.exec(line);
    const question = questionHeading.exec(line);
    if (example) {
      starts.push({kind: 'example', number: Number(example[1]), index});
    } else if (question) {
      starts.push({
        kind: 'question',
        number: Number(question[1]),
        part: question[2] ? question[2].toLowerCase() : null,
        index,
      });
    }
  });

  const label = (item) => item.kind === 'example'
    ? `Example ${item.number}`
    : `Q${item.number}${item.part ? `(${item.part})` : ''}`;

  if (data.layout !== 'subtopic' && starts.length < 3) {
    errors.push(
      `${rel(file)}: 105BS topic needs at least 3 numbered "### Example N — ..." or "### Q1(a) — ..." headings (found ${starts.length})`,
    );
  }

  const examples = starts.filter((item) => item.kind === 'example');
  examples.forEach((item, position) => {
    // Subtopic pages continue the chapter's numbering instead of restarting at 1.
    const first = data.layout === 'subtopic' ? examples[0].number : 1;
    // Subtopic pages only need increasing numbers: the chapter is split by idea.
    const expected = data.layout === 'subtopic'
      ? Math.max(item.number, position ? examples[position - 1].number + 1 : first)
      : first + position;
    if (item.number !== expected) {
      errors.push(
        `${rel(file)}: example numbers must start at 1 and run consecutively; found Example ${item.number} where Example ${expected} was expected`,
      );
    }
  });

  const questions = starts.filter((item) => item.kind === 'question');
  let currentMajor = null;
  let expectedMajor = 1;
  let expectedPart = null;
  // Tutorial pages keep the sheet's own numbers, which can skip (Q5, then Q10).
  (data.layout === 'tutorial' ? [] : questions).forEach((item) => {
    if (currentMajor === null || item.number !== currentMajor) {
      if (item.number !== expectedMajor) {
        errors.push(
          `${rel(file)}: question numbers must start at Q1 and run consecutively; found Q${item.number} where Q${expectedMajor} was expected`,
        );
      }
      currentMajor = item.number;
      expectedMajor = item.number + 1;
      expectedPart = null;
    }
    if (item.part) {
      if (expectedPart === null) expectedPart = 'a';
      if (item.part !== expectedPart) {
        errors.push(
          `${rel(file)}: parts of Q${item.number} must run consecutively from (a); found Q${item.number}(${item.part}) where Q${item.number}(${expectedPart}) was expected`,
        );
      }
      expectedPart = String.fromCharCode(expectedPart.charCodeAt(0) + 1);
    }
  });

  starts.forEach((item, position) => {
    const end = starts[position + 1]?.index ?? lines.length;
    const section = lines.slice(item.index + 1, end);
    const stepNumbers = section
      .map((line) => /^\*\*Step\s+(\d+)[.:]/.exec(line))
      .filter(Boolean)
      .map((match) => Number(match[1]));

    if (stepNumbers.length === 0) {
      errors.push(
        `${rel(file)}: ${label(item)} has no step-by-step working (use "**Step 1.**" or "**Step 1:" ...)`,
      );
      return;
    }
    stepNumbers.forEach((step, index) => {
      if (step !== index + 1) {
        errors.push(
          `${rel(file)}: ${label(item)} skips or repeats steps; found Step ${step} where Step ${index + 1} was expected`,
        );
      }
    });
  });
}

function checkTopic(file, locale, isTranslation) {
  const raw = fs.readFileSync(file, 'utf8');
  const {data, body} = parseFrontMatter(raw, file);
  if (!data) return;
  checkedFiles += 1;

  const status = data.status;
  if (status !== undefined && !VALID_STATUS.has(status)) {
    errors.push(`${rel(file)}: status must be draft, checked or published (got "${status}")`);
  }

  const isDraft = data.draft === true || status === 'draft' || status === undefined;
  if (isDraft) return;
  liveTopics += 1;

  for (const field of REQUIRED_FRONT_MATTER) {
    const value = data[field];
    const missing =
      value === undefined ||
      value === null ||
      value === '' ||
      (Array.isArray(value) && value.length === 0);
    if (missing) {
      errors.push(`${rel(file)}: published topic is missing front matter field "${field}"`);
    }
  }

  if (data.last_checked !== undefined && !/^\d{4}-\d{2}-\d{2}$/.test(String(data.last_checked))) {
    errors.push(`${rel(file)}: last_checked must be a quoted date like "2026-12-22"`);
  }

  if (isTranslation) {
    if (!VALID_TRANSLATION_STATUS.has(data.translation_status)) {
      errors.push(
        `${rel(file)}: translated topic must have translation_status: ai-draft or checked`,
      );
    }
  }

  const headings = new Set();
  for (const match of body.matchAll(/^##\s+(.+?)\s*$/gm)) {
    headings.add(normalise(match[1].replace(/\s*\{#[^}]+\}\s*$/, '')));
  }
  // EGD Practicals follow the lab manual: its theory, questions and solutions only.
  const isManualPractical = file.includes('engineering-graphics-and-design-practicals');
  const expected = isManualPractical
    ? ['Theory', 'From the lab manual', 'Solutions']
    : data.layout === 'tutorial'
      ? ['Questions and solutions', 'Remember']
      : data.layout === 'subtopic' && locale === 'en'
      ? SUBTOPIC_SECTIONS
      : REQUIRED_SECTIONS[locale] || REQUIRED_SECTIONS.en;
  for (const section of expected) {
    if (!headings.has(normalise(section))) {
      errors.push(`${rel(file)}: published topic is missing required section "## ${section}"`);
    }
  }

  if (['subtopic', 'tutorial'].includes(data.layout) && !body.includes(':::info[LearnEasy:]')) {
    errors.push(`${rel(file)}: missing the blue ":::info[LearnEasy:]" box`);
  }

  checkFormulas(body, file);
  checkImages(body, file);
  if (!isTranslation) checkMathsExamples(body, data, file);
}

function main() {
  const docFiles = walk(DOCS_DIR).filter((f) => /\.(md|mdx)$/i.test(f));
  for (const file of docFiles) {
    checkTopic(file, 'en', false);
  }

  for (const locale of ['hi', 'gu']) {
    const localeDir = path.join(I18N_DOCS_DIR, locale, 'docusaurus-plugin-content-docs', 'current');
    const files = walk(localeDir).filter((f) => /\.(md|mdx)$/i.test(f));
    for (const file of files) {
      checkTopic(file, locale, true);
    }
  }

  console.log(`Content checker: scanned ${checkedFiles} file(s), ${liveTopics} live topic(s).`);
  for (const warning of warnings) console.warn(`  warning: ${warning}`);

  if (errors.length > 0) {
    console.error(`\nContent checker FAILED with ${errors.length} problem(s):`);
    for (const error of errors) console.error(`  - ${error}`);
    process.exit(1);
  }

  console.log('Content checker passed.');
}

main();
