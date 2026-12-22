import React, {useState} from 'react';
import styles from './styles.module.css';

type Props = {
  /** YouTube video id, e.g. "dQw4w9WgXcQ" */
  id: string;
  /** Short description of the video. Used as the accessible name. */
  title: string;
  /** Optional start time in seconds. */
  start?: number;
};

/**
 * Lazy, privacy-friendly YouTube embed.
 * Nothing is requested from YouTube until the student taps Play.
 * The player uses youtube-nocookie.com.
 */
export default function YouTube({id, title, start}: Props): React.JSX.Element {
  const [playing, setPlaying] = useState(false);

  if (playing) {
    const params = new URLSearchParams({
      autoplay: '1',
      rel: '0',
      modestbranding: '1',
      ...(start ? {start: String(start)} : {}),
    });
    return (
      <div className={styles.wrapper}>
        <iframe
          className={styles.frame}
          src={`https://www.youtube-nocookie.com/embed/${encodeURIComponent(id)}?${params.toString()}`}
          title={title}
          loading="lazy"
          allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
          referrerPolicy="strict-origin-when-cross-origin"
          allowFullScreen
        />
      </div>
    );
  }

  return (
    <div className={styles.wrapper}>
      <button
        type="button"
        className={styles.placeholder}
        onClick={() => setPlaying(true)}
        aria-label={`Play video: ${title}`}>
        <img
          className={styles.thumb}
          src={`https://i.ytimg.com/vi/${encodeURIComponent(id)}/hqdefault.jpg`}
          alt=""
          width="480"
          height="360"
          loading="lazy"
        />
        <span className={styles.playButton} aria-hidden="true">
          ▶
        </span>
        <span className={styles.title}>{title}</span>
      </button>
    </div>
  );
}
