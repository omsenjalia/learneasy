import React, {useEffect, useRef, useState} from 'react';
import Mermaid from '@theme-original/Mermaid';
import styles from './styles.module.css';

type Props = React.ComponentProps<typeof Mermaid>;

/**
 * Lazy wrapper around the official Mermaid theme component.
 * The Mermaid library is large, so it is only downloaded and rendered when the
 * diagram is about to scroll into view. Pages without diagrams never load it.
 */
export default function MermaidLazy(props: Props): React.JSX.Element {
  const frameRef = useRef<HTMLDivElement>(null);
  const [visible, setVisible] = useState(false);

  useEffect(() => {
    if (visible) return undefined;
    const frame = frameRef.current;
    if (!frame) return undefined;

    if (typeof IntersectionObserver === 'undefined') {
      setVisible(true);
      return undefined;
    }

    const observer = new IntersectionObserver(
      (entries) => {
        if (entries.some((entry) => entry.isIntersecting)) {
          setVisible(true);
          observer.disconnect();
        }
      },
      {rootMargin: '300px 0px'},
    );
    observer.observe(frame);
    return () => observer.disconnect();
  }, [visible]);

  return (
    <div ref={frameRef} className={styles.frame}>
      {visible ? (
        <Mermaid {...props} />
      ) : (
        <div className={styles.placeholder} aria-hidden="true">
          <span />
          <span />
          <span />
        </div>
      )}
    </div>
  );
}
