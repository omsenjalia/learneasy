import useDocusaurusContext from '@docusaurus/useDocusaurusContext';

export type LocaleKey = 'en' | 'hi' | 'gu';
export type LabelSet<T> = Record<LocaleKey, T>;

/**
 * Every button and status text a component shows, in all three site languages.
 * Components use this instead of hard-coded English so Hindi and Gujarati
 * topic pages get translated controls.
 */
export function useLabels<T>(sets: LabelSet<T>): T {
  const {i18n} = useDocusaurusContext();
  return sets[(i18n.currentLocale as LocaleKey)] ?? sets.en;
}
