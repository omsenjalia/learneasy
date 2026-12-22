import React from 'react';
import {useLocation} from '@docusaurus/router';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import {useTopics, type LocaleCode} from '../../types/topics';
import styles from './styles.module.css';

const LABELS: Record<LocaleCode, {prompt: string; coming: string}> = {
  en: {prompt: 'Read this topic in:', coming: 'coming soon'},
  hi: {prompt: 'यह विषय इस भाषा में पढ़ें:', coming: 'जल्द आ रहा है'},
  gu: {prompt: 'આ વિષય આ ભાષામાં વાંચો:', coming: 'ટૂંક સમયમાં આવી રહ્યું છે'},
};

const NAMES: Record<LocaleCode, string> = {
  en: 'English',
  hi: 'हिन्दी',
  gu: 'ગુજરાતી',
};

/**
 * "Read this topic in: हिन्दी | ગુજરાતી" shown at the bottom of every topic.
 * A language with no translation yet is shown greyed out with "coming soon".
 * Never renders a broken link or an empty page.
 */
export default function LanguageLinks(): React.JSX.Element | null {
  const {pathname} = useLocation();
  const {i18n, siteConfig} = useDocusaurusContext();
  const {topics} = useTopics();
  const locale = i18n.currentLocale as LocaleCode;
  const basePrefix = siteConfig.baseUrl.replace(/\/+$/, '');

  const clean = decodeURIComponent(pathname).replace(/\/+$/, '');
  const topic = topics.find((t) => clean.endsWith(t.permalink.replace(/\/+$/, '')));
  if (!topic) return null;

  const labels = LABELS[locale] ?? LABELS.en;
  const others: LocaleCode[] = (['en', 'hi', 'gu'] as LocaleCode[]).filter((l) => l !== locale);

  return (
    <nav className={styles.box} aria-label={labels.prompt}>
      <span className={styles.prompt}>{labels.prompt}</span>
      <span className={styles.list}>
        {others.map((loc, index) => {
          const available = topic.translations[loc];
          const prefix = loc === 'en' ? '' : `/${loc}`;
          const href = `${basePrefix}${prefix}/docs/${topic.id}`;
          return (
            <React.Fragment key={loc}>
              {index > 0 && (
                <span className={styles.sep} aria-hidden="true">
                  |
                </span>
              )}
              {available ? (
                <a className={styles.link} href={href} hrefLang={loc} lang={loc}>
                  {NAMES[loc]}
                </a>
              ) : (
                <span
                  className={styles.coming}
                  lang={loc}
                  aria-disabled="true"
                  title={labels.coming}>
                  {NAMES[loc]} <span className={styles.comingNote}>({labels.coming})</span>
                </span>
              )}
            </React.Fragment>
          );
        })}
      </span>
    </nav>
  );
}
