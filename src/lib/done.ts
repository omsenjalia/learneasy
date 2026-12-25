/** Topics the student marked as done. Stored only in this browser. */
import {useCallback, useEffect, useState} from 'react';

const KEY = 'learneasy-done-v1';
const EVENT = 'learneasy-done-changed';

function read(): string[] {
  try {
    const data = JSON.parse(window.localStorage.getItem(KEY) || '[]');
    return Array.isArray(data) ? data : [];
  } catch {
    return [];
  }
}

export function useDone() {
  // Empty on the server and first render, so the page hydrates cleanly.
  const [done, setDone] = useState<string[]>([]);

  useEffect(() => {
    const sync = () => setDone(read());
    sync();
    window.addEventListener(EVENT, sync);
    window.addEventListener('storage', sync);
    return () => {
      window.removeEventListener(EVENT, sync);
      window.removeEventListener('storage', sync);
    };
  }, []);

  const toggle = useCallback((id: string) => {
    const current = read();
    const next = current.includes(id) ? current.filter((x) => x !== id) : [...current, id];
    try {
      window.localStorage.setItem(KEY, JSON.stringify(next));
    } catch {
      // Storage blocked: nothing to save.
    }
    setDone(next);
    window.dispatchEvent(new Event(EVENT));
  }, []);

  return {done, toggle};
}
