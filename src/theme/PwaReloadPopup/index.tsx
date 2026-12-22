import React, {useEffect, useRef} from 'react';
import type {LabelSet} from '@site/src/components/common/labels';
import styles from './styles.module.css';

type Labels = {message: string; button: string};

const LABELS: LabelSet<Labels> = {
  en: {message: 'New pages are ready. Update to see them.', button: 'Update now'},
  hi: {message: 'नए पेज तैयार हैं। उन्हें देखने के लिए अपडेट करें।', button: 'अभी अपडेट करें'},
  gu: {message: 'નવા પેજ તૈયાર છે. જોવા માટે અપડેટ કરો.', button: 'હમણાં અપડેટ કરો'},
};

/**
 * Shown when a newer build is waiting in the service worker.
 *
 * Docusaurus renders this popup in its own React root, outside the site's
 * layout, so React context hooks (useLocation / useDocusaurusContext) are not
 * available here. The page language comes from <html lang>, and navigation is
 * watched through the browser address bar.
 *
 * There is no "close" button on purpose: a student must be able to get the
 * new pages. If they open another topic first, the update is installed at
 * that moment, so an old cached copy cannot hold them on old content.
 */
export default function PwaReloadPopup({onReload}: {onReload: () => void}): React.JSX.Element {
  const locale = (document.documentElement.lang as keyof LabelSet<Labels>) || 'en';
  const labels = LABELS[locale] ?? LABELS.en;
  const lastPath = useRef(window.location.pathname);

  useEffect(() => {
    // Docusaurus changes pages without a full reload; watch the address bar
    // so an update is applied the moment the student moves to another topic.
    const timer = window.setInterval(() => {
      const current = window.location.pathname;
      if (current !== lastPath.current) {
        lastPath.current = current;
        onReload();
      }
    }, 700);
    const onPopState = () => {
      const current = window.location.pathname;
      if (current !== lastPath.current) {
        lastPath.current = current;
        onReload();
      }
    };
    window.addEventListener('popstate', onPopState);
    return () => {
      window.clearInterval(timer);
      window.removeEventListener('popstate', onPopState);
    };
  }, [onReload]);

  return (
    <div className={styles.popup} role="status">
      <p className={styles.text}>{labels.message}</p>
      <button type="button" className={styles.button} onClick={onReload}>
        {labels.button}
      </button>
    </div>
  );
}
