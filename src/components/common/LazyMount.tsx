import React, {useEffect, useRef, useState} from 'react';
import styles from './lazyMount.module.css';

type Props = {
  /** Height reserved while waiting, so the page does not jump when it loads. */
  height?: number;
  /** Text shown inside the reserved box until the component loads. */
  label?: string;
  children: React.ReactNode;
};

/**
 * Mounts heavy children (3D, animation, code editor) only when they scroll into view.
 * Keeps pages on weak phones and mobile data light: nothing downloads until needed.
 * The placeholder keeps the exact height, so the page never jumps.
 */
export default function LazyMount({height = 320, label, children}: Props): React.JSX.Element {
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
    <div ref={frameRef} className={styles.frame} style={{minHeight: height}}>
      {visible ? (
        children
      ) : (
        <div className={styles.placeholder}>
          <span>{label ?? ''}</span>
        </div>
      )}
    </div>
  );
}
