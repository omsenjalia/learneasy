/**
 * Practice-test progress, stored in the student's own browser (localStorage).
 * There is no account and no server, so this is the only place progress lives.
 */

export const STORAGE_KEY = 'learneasy-progress-v1';

export type Attempt = {
  /** Subject code, e.g. "112SB". */
  subject: string;
  /** "unit" for a single-unit test, "all" for a full-subject test. */
  scope: string;
  /** Unit number when scope is "unit". */
  unit?: number;
  /** 0-100. */
  score: number;
  correct: number;
  total: number;
  /** ISO date-time of the attempt. */
  at: string;
  /** Per-topic results, used for the insights section. */
  breakdown: {topic: string; correct: number; total: number}[];
};

export type ProgressState = {
  attempts: Attempt[];
};

export function loadProgress(): ProgressState {
  if (typeof window === 'undefined') return {attempts: []};
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    if (!raw) return {attempts: []};
    const data = JSON.parse(raw) as ProgressState;
    if (!Array.isArray(data.attempts)) return {attempts: []};
    return {attempts: data.attempts};
  } catch {
    return {attempts: []};
  }
}

export function saveAttempt(attempt: Attempt): ProgressState {
  const state = loadProgress();
  state.attempts.push(attempt);
  try {
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  } catch {
    // Storage full or blocked: the test still worked, progress just is not saved.
  }
  return state;
}

/** Best score per subject+scope key. */
export function bestScores(attempts: Attempt[]): Map<string, number> {
  const best = new Map<string, number>();
  for (const a of attempts) {
    const key = `${a.subject}:${a.scope}`;
    best.set(key, Math.max(best.get(key) ?? 0, a.score));
  }
  return best;
}

export type BadgeTier = 'none' | 'bronze' | 'silver' | 'gold';

/**
 * A subject earns a badge when every one of its units has been attempted.
 * Bronze: average of the latest unit scores >= 50.
 * Silver: >= 70. Gold: >= 85.
 */
export function subjectBadge(
  subjectCode: string,
  unitCount: number,
  attempts: Attempt[],
): {tier: BadgeTier; average: number; unitsDone: number} {
  const latestByUnit = new Map<number, number>();
  for (const a of attempts) {
    if (a.subject !== subjectCode || a.scope !== 'unit' || a.unit === undefined) continue;
    latestByUnit.set(a.unit, a.score);
  }
  const unitsDone = latestByUnit.size;
  if (unitsDone === 0) return {tier: 'none', average: 0, unitsDone: 0};
  const total = [...latestByUnit.values()].reduce((sum, s) => sum + s, 0);
  const average = Math.round(total / unitsDone);
  let tier: BadgeTier = 'none';
  if (unitsDone >= unitCount) {
    if (average >= 85) tier = 'gold';
    else if (average >= 70) tier = 'silver';
    else if (average >= 50) tier = 'bronze';
  }
  return {tier, average, unitsDone};
}

/** A subject is certifiable once every unit is done and the average is at least 70. */
export function certificateEligible(
  subjectCode: string,
  unitCount: number,
  attempts: Attempt[],
): boolean {
  const badge = subjectBadge(subjectCode, unitCount, attempts);
  return badge.unitsDone >= unitCount && badge.average >= 70;
}

const TIER_LABEL: Record<BadgeTier, string> = {
  none: 'Not yet earned',
  bronze: 'Bronze',
  silver: 'Silver',
  gold: 'Gold',
};

export function tierLabel(tier: BadgeTier): string {
  return TIER_LABEL[tier];
}
