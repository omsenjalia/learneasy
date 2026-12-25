import React from 'react';
import Content from '@theme-original/DocItem/Content';
import type ContentType from '@theme/DocItem/Content';
import type {WrapperProps} from '@docusaurus/types';
import TranslationNotice from '../../../components/TranslationNotice';
import LanguageLinks from '../../../components/LanguageLinks';

import StepReveal from '../../../components/StudyTools/StepReveal';
import MarkDone from '../../../components/StudyTools/MarkDone';
import {useLocation} from '@docusaurus/router';

type Props = WrapperProps<typeof ContentType>;

/**
 * Wraps the doc page content:
 * - translation notice above the content
 * - "Read this topic in: ..." links below the content
 */
export default function ContentWrapper(props: Props): React.JSX.Element {
  const {pathname} = useLocation();
  return (
    <>
      <TranslationNotice />
      <StepReveal key={pathname} />
      <Content {...props} />
      <MarkDone />
      <LanguageLinks />
    </>
  );
}
