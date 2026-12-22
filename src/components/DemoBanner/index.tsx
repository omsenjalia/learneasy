import React from 'react';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import styles from './styles.module.css';

const TEXT: Record<string, {lead: string; body: string}> = {
  en: {
    lead: 'DEMO TOPIC',
    body: 'This page tests every writing feature. It is not real study content and will be removed later.',
  },
  hi: {
    lead: 'डेमो टॉपिक',
    body: 'यह पेज हर लेखन सुविधा की जाँच करता है। यह असली अध्ययन सामग्री नहीं है और इसे बाद में हटा दिया जाएगा।',
  },
  gu: {
    lead: 'ડેમો ટોપિક',
    body: 'આ પેજ દરેક લેખન સુવિધાની ચકાસણી કરે છે. તે સાચી અભ્યાસ સામગ્રી નથી અને પછી દૂર કરવામાં આવશે.',
  },
};

/** Clearly marks the temporary demo topic. Removed together with the demo topic later. */
export default function DemoBanner(): React.JSX.Element {
  const {i18n} = useDocusaurusContext();
  const text = TEXT[i18n.currentLocale] ?? TEXT.en;
  return (
    <div className={styles.banner} role="note">
      <strong>{text.lead}</strong> — {text.body}
    </div>
  );
}
