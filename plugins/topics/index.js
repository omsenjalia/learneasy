/**
 * LearnEasy topics plugin.
 *
 * Scans the docs folder at build time and exposes plain data about every topic
 * to the React pages (home page, roadmap) and to the doc page helpers.
 *
 * We scan files ourselves instead of reading the docs plugin output because:
 *  - draft topics are excluded from production builds, but the roadmap must
 *    still show them as "coming soon";
 *  - we need to know whether a Hindi/Gujarati translation exists on disk.
 */
const fs = require('fs');
const path = require('path');
const yaml = require('js-yaml');

const DOC_EXTENSIONS = new Set(['.md', '.mdx']);
const TRANSLATED_LOCALES = ['hi', 'gu'];

function walk(dir, out = []) {
  if (!fs.existsSync(dir)) return out;
  for (const entry of fs.readdirSync(dir, {withFileTypes: true})) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      if (entry.name.startsWith('_')) continue;
      walk(full, out);
    } else if (entry.isFile()) {
      out.push(full);
    }
  }
  return out;
}

function parseFrontMatter(raw) {
  const text = raw.replace(/^\uFEFF/, '');
  if (!text.startsWith('---')) return {data: {}, body: text};
  const end = text.indexOf('\n---', 3);
  if (end === -1) return {data: {}, body: text};
  const yamlText = text.slice(3, end);
  let data = {};
  try {
    data = yaml.load(yamlText) || {};
  } catch (err) {
    throw new Error(`Invalid YAML front matter: ${err.message}`);
  }
  return {data, body: text.slice(end + 4)};
}

/** Match Docusaurus's own number-prefix parser (see numberPrefix.js). */
const ignoredPrefixPattern = /^\d+[-_.]\d+/;
const numberPrefixPattern = /^\d+\s*[-_.]+\s*([^-_.\s].*)$/;

function stripNumberPrefix(segment) {
  // "05-3d-modelling" is not a prefix: Docusaurus keeps it as-is.
  if (ignoredPrefixPattern.test(segment)) return segment;
  const match = numberPrefixPattern.exec(segment);
  return match ? match[1] : segment;
}

/**
 * "01-matrices/02-types.mdx" -> "matrices/types".
 * The topic plugin must build the same URL as Docusaurus or the home page and
 * roadmap link to pages that do not exist.
 */
function routeFor(relPath) {
  const parts = relPath.split('/');
  const file = parts.pop().replace(/\.(md|mdx)$/i, '');
  const clean = [...parts, file].map(stripNumberPrefix).filter(Boolean);
  if (clean[clean.length - 1] === 'index') clean.pop();
  return clean.join('/');
}

function normaliseSources(sources) {
  if (!sources) return [];
  if (Array.isArray(sources)) return sources.map(String);
  return [String(sources)];
}

function translationPath(siteDir, locale, relPath) {
  return path.join(
    siteDir,
    'i18n',
    locale,
    'docusaurus-plugin-content-docs',
    'current',
    relPath,
  );
}

/** Bullet points or lines under "Remember" / "Quick recap", used by /revision. */
function revisionLines(body) {
  const names = ['remember', 'quick recap', 'झटपट दोहराव', 'ઝડપી પુનરાવર્તન'];
  const lines = [];
  let inside = false;
  let fence = false;
  for (const raw of body.split('\n')) {
    const line = raw.trim();
    if (line.startsWith('```')) fence = !fence;
    if (fence) continue;
    if (line.startsWith('## ')) {
      inside = names.includes(line.slice(3).trim().toLowerCase());
    } else if (inside && line && !/^(:::|<|\$\$|\||```)/.test(line)) {
      lines.push(line.replace(/^([-*]|\d+\.)\s+/, ''));
    }
  }
  return lines;
}

function readTopic(absFile, relPath, locale, defaultLocale, siteDir) {
  let {data, body} = parseFrontMatter(fs.readFileSync(absFile, 'utf8'));

  const translations = {en: true, hi: false, gu: false};
  const translationStatuses = {hi: null, gu: null};

  for (const loc of TRANSLATED_LOCALES) {
    const file = translationPath(siteDir, loc, relPath);
    if (fs.existsSync(file)) {
      translations[loc] = true;
      try {
        const translated = parseFrontMatter(fs.readFileSync(file, 'utf8')).data;
        translationStatuses[loc] = translated.translation_status || null;
      } catch {
        translationStatuses[loc] = null;
      }
    }
  }

  // On a hi/gu page, show the translated title when the translation exists.
  let effectiveData = data;
  if (locale !== defaultLocale && translations[locale]) {
    try {
      const parsed = parseFrontMatter(
        fs.readFileSync(translationPath(siteDir, locale, relPath), 'utf8'),
      );
      const translated = parsed.data;
      body = parsed.body;
      effectiveData = {...data, ...translated};
    } catch {
      effectiveData = data;
    }
  }

  const status = effectiveData.status || 'draft';
  const isDraft = effectiveData.draft === true || status === 'draft';
  const routePath = routeFor(relPath);

  return {
    id: routePath,
    relativePath: relPath,
    title: effectiveData.title || path.basename(relPath, path.extname(relPath)),
    subjectCode: effectiveData.subject_code || null,
    unit: effectiveData.unit ?? null,
    status,
    lastChecked: effectiveData.last_checked ? String(effectiveData.last_checked) : null,
    sources: normaliseSources(effectiveData.sources),
    draft: isDraft,
    revision: !isDraft ? revisionLines(body) : [],
    live: !isDraft && (status === 'published' || status === 'checked'),
    isDemo: effectiveData.demo === true || relPath.startsWith('demo/'),
    translations,
    translationStatuses,
    hasTranslation: locale === defaultLocale ? true : translations[locale],
    // Locale-neutral path. Callers add baseUrl / locale prefix.
    permalink: `/docs/${routePath}`,
  };
}

module.exports = function topicsPlugin(context) {
  const {siteDir, i18n} = context;
  const locale = i18n.currentLocale;
  const defaultLocale = i18n.defaultLocale;

  return {
    name: 'topics',

    async contentLoaded({actions}) {
      const docsDir = path.join(siteDir, 'docs');
      const files = walk(docsDir)
        .filter((file) => DOC_EXTENSIONS.has(path.extname(file).toLowerCase()))
        .sort();

      const topics = files.map((absFile) => {
        const relPath = path.relative(docsDir, absFile).split(path.sep).join('/');
        return readTopic(absFile, relPath, locale, defaultLocale, siteDir);
      });

      actions.setGlobalData({
        locale,
        defaultLocale,
        topics,
      });
    },
  };
};
