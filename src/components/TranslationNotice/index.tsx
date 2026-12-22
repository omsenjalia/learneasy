import React from 'react';
import {useLocation} from '@docusaurus/router';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import {useTopics} from '../../types/topics';
import styles from './styles.module.css';

const TEXT = {
  hi: {
    untranslated:
      'यह विषय अभी हिन्दी में उपलब्ध नहीं है। नीचे अंग्रेज़ी संस्करण दिखाया गया है।',
    aiDraft: 'AI-अनुवादित, अभी प्रूफ़रीड नहीं हुआ',
  },
  gu: {
    untranslated:
      'આ વિષય હજી ગુજરાતીમાં ઉપલબ્ધ નથી. નીચે અંગ્રેજી આવૃત્તિ બતાવી છે.',
    aiDraft: 'AI-અનુવાદિત, હજી પ્રૂફરીડ થયું નથી',
  },
} as const;

/**
 * Shown at the top of a topic page on Hindi/Gujarati routes.
 * - If the translation is missing: explains that English is shown below.
 * - If the translation exists but is an AI draft: shows the AI-draft label.
 */
export default function TranslationNotice(): React.JSX.Element | null {
  const {pathname} = useLocation();
  const {i18n} = useDocusaurusContext();
  const {topics} = useTopics();
  const locale = i18n.currentLocale;

  if (locale !== 'hi' && locale !== 'gu') return null;

  const clean = decodeURIComponent(pathname).replace(/\/+$/, '');
  const topic = topics.find((t) => clean.endsWith(t.permalink.replace(/\/+$/, '')));
  if (!topic) return null;

  const text = TEXT[locale];

  if (!topic.hasTranslation) {
    return (
      <div className={styles.banner} role="note">
        <span className={styles.icon} aria-hidden="true">
          i
        </span>
        <span>{text.untranslated}</span>
      </div>
    );
  }

  if (topic.translationStatuses[locale] === 'ai-draft') {
    return (
      <div className={styles.aiDraft} role="note">
        <span aria-hidden="true">✦</span> {text.aiDraft}
      </div>
    );
  }

  return null;
}
