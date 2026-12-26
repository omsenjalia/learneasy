import path from 'node:path';
import {themes as prismThemes} from 'prism-react-renderer';
import type {Config} from '@docusaurus/types';
import type * as Preset from '@docusaurus/preset-classic';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';
import katexStrict from './plugins/katex-strict';

// This file runs in Node.js. Do not use browser APIs here.

const config: Config = {
  title: 'LearnEasy',
  tagline: 'Free study notes for BVM IT, Semester 2, Division 10.',
  favicon: 'img/favicon.svg',

  future: {
    v4: true,
  },

  url: 'https://learneasy.omsenjalia.workers.dev',
  baseUrl: '/',

  organizationName: 'omsenjalia',
  projectName: 'learneasy',

  onBrokenLinks: 'throw',

  i18n: {
    defaultLocale: 'en',
    locales: ['en', 'hi', 'gu'],
  },

  presets: [
    [
      'classic',
      {
        docs: {
          sidebarPath: './sidebars.ts',
          remarkPlugins: [[remarkMath, {}], katexStrict],
          rehypePlugins: [[rehypeKatex, {throwOnError: true, strict: 'warn'}]],
          breadcrumbs: true,
          showLastUpdateTime: false,
          showLastUpdateAuthor: false,
        },
        pages: {
          remarkPlugins: [[remarkMath, {}], katexStrict],
          rehypePlugins: [[rehypeKatex, {throwOnError: true, strict: 'warn'}]],
        },
        blog: false,
        theme: {
          customCss: './src/css/custom.css',
        },
      } satisfies Preset.Options,
    ],
  ],

  themes: ['@docusaurus/theme-mermaid'],

  markdown: {
    mermaid: true,
  },

  clientModules: ['./src/clientModules/fonts.ts'],

  plugins: [
    './plugins/topics',
    './plugins/mermaid-chunk',
    [
      '@docusaurus/plugin-pwa',
      {
        // Installed app and ?offlineMode=true use full precaching.
        // A normal browser uses src/sw-custom.js to save only pages it visits.
        offlineModeActivationStrategies: ['appInstalled', 'standalone', 'queryString'],
        swCustom: path.resolve(process.cwd(), 'src/sw-custom.js'),
        pwaHead: [
          {tagName: 'link', rel: 'manifest', href: '/manifest.json'},
          {tagName: 'meta', name: 'theme-color', content: '#0d6e5c'},
          {tagName: 'link', rel: 'apple-touch-icon', href: '/img/icons/apple-touch-icon.png'},
          {tagName: 'link', rel: 'icon', href: '/img/icons/icon-192.png', sizes: '192x192'},
        ],
      },
    ],
    [
      '@easyops-cn/docusaurus-search-local',
      {
        hashed: true,
        language: ['en'],
        indexDocs: true,
        indexBlog: false,
        indexPages: true,
        docsRouteBasePath: '/docs',
        highlightSearchTermsOnTargetPage: true,
        searchResultLimits: 8,
        searchResultContextMaxLength: 60,
      },
    ],
  ],

  themeConfig: {
    colorMode: {
      defaultMode: 'light',
      disableSwitch: false,
      respectPrefersColorScheme: true,
    },
    navbar: {
      title: 'LearnEasy',
      logo: {
        alt: 'LearnEasy logo',
        src: 'img/logo.svg',
      },
      items: [
        {
          to: '/',
          label: 'Home',
          position: 'right',
          activeBaseRegex: '^/$',
        },
        {
          to: '/roadmap',
          label: 'Roadmap',
          position: 'right',
        },
        {
          to: '/pyq',
          label: 'PYQ',
          position: 'right',
        },
        {
          to: '/exam-practice',
          label: 'Exam papers',
          position: 'right',
        },
        {
          to: '/certificates',
          label: 'Certificates',
          position: 'right',
        },
        {
          type: 'docSidebar',
          sidebarId: 'subjectsSidebar',
          label: 'Subjects',
          position: 'right',
        },
        {
          type: 'localeDropdown',
          position: 'right',
        },
      ],
    },
    footer: {
      style: 'light',
      links: [
        {
          title: 'LearnEasy',
          items: [
            {label: 'Home', to: '/'},
            {label: 'Roadmap', to: '/roadmap'},
            {
              label: 'GitHub',
              href: 'https://github.com/omsenjalia/learneasy',
            },
          ],
        },
      ],
      copyright: 'LearnEasy — free study notes for BVM IT, Semester 2, Division 10.',
    },
    prism: {
      theme: prismThemes.github,
      darkTheme: prismThemes.dracula,
    },
    tableOfContents: {
      minHeadingLevel: 2,
      maxHeadingLevel: 3,
    },
    docs: {
      sidebar: {
        hideable: true,
        autoCollapseCategories: false,
      },
    },
    mermaid: {
      options: {
        flowchart: {
          useMaxWidth: false,
        },
        sequence: {
          useMaxWidth: false,
        },
      },
    },
  } satisfies Preset.ThemeConfig,
};

export default config;
