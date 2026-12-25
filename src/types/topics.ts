import {usePluginData} from '@docusaurus/useGlobalData';

export type LocaleCode = 'en' | 'hi' | 'gu';

export type Topic = {
  id: string;
  relativePath: string;
  title: string;
  subjectCode: string | null;
  unit: number | string | null;
  status: string;
  lastChecked: string | null;
  sources: string[];
  draft: boolean;
  revision: string[];
  live: boolean;
  isDemo: boolean;
  translations: Record<LocaleCode, boolean>;
  translationStatuses: Record<'hi' | 'gu', string | null>;
  hasTranslation: boolean;
  permalink: string;
};

export type TopicsData = {
  locale: LocaleCode;
  defaultLocale: LocaleCode;
  topics: Topic[];
};

/** Reads the data produced by plugins/topics at build time. */
export function useTopics(): TopicsData {
  return usePluginData('topics') as TopicsData;
}
