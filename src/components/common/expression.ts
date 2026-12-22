/**
 * Small, safe maths expression evaluator used by the Graph component.
 *
 * Content authors write formulas as text ("x^2 - 2", "sin(x)", "1+2i").
 * We parse that text ourselves instead of using eval(), so a topic file can
 * never run code on a student's phone.
 *
 * Supported: + - * / ^ ( ) unary minus, implicit multiplication (2x, 2i),
 * numbers, pi, e, i, variables, and the functions listed in FUNCTIONS.
 * Results are complex numbers so the same evaluator also plots the complex plane.
 */

export type Complex = {re: number; im: number};

const C = (re: number, im = 0): Complex => ({re, im});

const CONSTANTS: Record<string, Complex> = {
  pi: C(Math.PI),
  e: C(Math.E),
  i: C(0, 1),
};

const FUNCTIONS = new Set([
  'sin',
  'cos',
  'tan',
  'asin',
  'acos',
  'atan',
  'sinh',
  'cosh',
  'tanh',
  'exp',
  'ln',
  'log',
  'sqrt',
  'abs',
  'arg',
  're',
  'im',
  'floor',
  'ceil',
  'round',
]);

type Token =
  | {t: 'num'; n: Complex}
  | {t: 'id'; v: string}
  | {t: 'op'; v: string; unary?: boolean}
  | {t: 'lp'}
  | {t: 'rp'}
  | {t: 'call'; v: string};

const PRECEDENCE: Record<string, number> = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 4};

function tokenize(src: string): Token[] {
  const raw: Token[] = [];
  let i = 0;
  while (i < src.length) {
    const ch = src[i];
    if (ch === ' ' || ch === '\t' || ch === '\n') {
      i += 1;
      continue;
    }
    if (/[0-9.]/.test(ch)) {
      let j = i;
      while (j < src.length && /[0-9.]/.test(src[j])) j += 1;
      const text = src.slice(i, j);
      const value = Number(text);
      if (!Number.isFinite(value)) throw new Error(`Not a number: "${text}"`);
      raw.push({t: 'num', n: C(value)});
      i = j;
      continue;
    }
    if (/[A-Za-z_]/.test(ch)) {
      let j = i;
      while (j < src.length && /[A-Za-z0-9_]/.test(src[j])) j += 1;
      const name = src.slice(i, j).toLowerCase();
      i = j;
      raw.push({t: 'id', v: name});
      continue;
    }
    if (ch === '(') {
      raw.push({t: 'lp'});
      i += 1;
      continue;
    }
    if (ch === ')') {
      raw.push({t: 'rp'});
      i += 1;
      continue;
    }
    if ('+-*/^'.includes(ch)) {
      raw.push({t: 'op', v: ch});
      i += 1;
      continue;
    }
    throw new Error(`Unexpected character "${ch}" in formula`);
  }

  // "2x", "2i", "2(x+1)", "(x+1)(x-1)", "x(x+1)" all mean multiplication.
  const out: Token[] = [];
  const endsValue = (tok?: Token): boolean =>
    !!tok && (tok.t === 'num' || tok.t === 'rp' || (tok.t === 'id' && !FUNCTIONS.has(tok.v)));
  for (const tok of raw) {
    const prev = out[out.length - 1];
    const startsValue =
      tok.t === 'num' || tok.t === 'lp' || (tok.t === 'id' && !FUNCTIONS.has(tok.v));
    if (startsValue && endsValue(prev)) out.push({t: 'op', v: '*'});
    out.push(tok);
  }

  // Mark function calls and unary minus.
  const final: Token[] = [];
  for (let k = 0; k < out.length; k += 1) {
    const tok = out[k];
    if (tok.t === 'id' && FUNCTIONS.has(tok.v) && out[k + 1]?.t === 'lp') {
      final.push({t: 'call', v: tok.v});
    } else if (tok.t === 'op') {
      const prev = final[final.length - 1];
      const unary = !prev || prev.t === 'op' || prev.t === 'lp' || prev.t === 'call';
      final.push({t: 'op', v: tok.v, unary: unary && (tok.v === '-' || tok.v === '+')});
    } else {
      final.push(tok);
    }
  }
  return final;
}

const rpnCache = new Map<string, Token[]>();

function compile(src: string): Token[] {
  const cached = rpnCache.get(src);
  if (cached) return cached;

  const tokens = tokenize(src);
  const output: Token[] = [];
  const stack: Token[] = [];
  for (const tok of tokens) {
    if (tok.t === 'num' || tok.t === 'id') {
      output.push(tok);
    } else if (tok.t === 'call') {
      stack.push(tok);
    } else if (tok.t === 'lp') {
      stack.push(tok);
    } else if (tok.t === 'op') {
      const prec = tok.unary ? 3 : PRECEDENCE[tok.v];
      while (stack.length > 0) {
        const top = stack[stack.length - 1];
        const topPrec = top.t === 'op' ? (top.unary ? 3 : PRECEDENCE[top.v]) : top.t === 'call' ? 10 : 0;
        if (top.t === 'lp' || topPrec < prec || (topPrec === prec && tok.v !== '^' && !tok.unary)) break;
        output.push(stack.pop() as Token);
      }
      stack.push(tok);
    } else if (tok.t === 'rp') {
      while (stack.length > 0 && stack[stack.length - 1].t !== 'lp') {
        output.push(stack.pop() as Token);
      }
      if (stack.length === 0) throw new Error('Unbalanced parenthesis in formula');
      stack.pop();
      if (stack[stack.length - 1]?.t === 'call') output.push(stack.pop() as Token);
    }
  }
  while (stack.length > 0) {
    const top = stack.pop() as Token;
    if (top.t === 'lp') throw new Error('Unbalanced parenthesis in formula');
    output.push(top);
  }

  rpnCache.set(src, output);
  return output;
}

const add = (a: Complex, b: Complex): Complex => C(a.re + b.re, a.im + b.im);
const sub = (a: Complex, b: Complex): Complex => C(a.re - b.re, a.im - b.im);
const mul = (a: Complex, b: Complex): Complex =>
  C(a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re);
const div = (a: Complex, b: Complex): Complex => {
  const d = b.re * b.re + b.im * b.im;
  if (d === 0) return C(Number.NaN, Number.NaN);
  return C((a.re * b.re + a.im * b.im) / d, (a.im * b.re - a.re * b.im) / d);
};
const expC = (a: Complex): Complex =>
  C(Math.exp(a.re) * Math.cos(a.im), Math.exp(a.re) * Math.sin(a.im));
const logC = (a: Complex): Complex =>
  C(Math.log(Math.hypot(a.re, a.im)), Math.atan2(a.im, a.re));
const powC = (a: Complex, b: Complex): Complex => {
  if (a.re === 0 && a.im === 0) return C(0);
  if (b.im === 0) {
    // integer powers keep exact sign for negative bases
    if (Number.isInteger(b.re)) {
      let result = C(1);
      const n = Math.abs(b.re);
      for (let k = 0; k < n; k += 1) result = mul(result, a);
      return b.re < 0 ? div(C(1), result) : result;
    }
  }
  return expC(mul(b, logC(a)));
};
const isReal = (a: Complex): boolean => Math.abs(a.im) < 1e-12;

function applyFunction(name: string, z: Complex): Complex {
  if (isReal(z) && name !== 're' && name !== 'im') {
    const x = z.re;
    switch (name) {
      case 'sin':
        return C(Math.sin(x));
      case 'cos':
        return C(Math.cos(x));
      case 'tan':
        return C(Math.tan(x));
      case 'asin':
        return C(Math.asin(x));
      case 'acos':
        return C(Math.acos(x));
      case 'atan':
        return C(Math.atan(x));
      case 'sinh':
        return C(Math.sinh(x));
      case 'cosh':
        return C(Math.cosh(x));
      case 'tanh':
        return C(Math.tanh(x));
      case 'floor':
        return C(Math.floor(x));
      case 'ceil':
        return C(Math.ceil(x));
      case 'round':
        return C(Math.round(x));
      default:
        break;
    }
  }
  switch (name) {
    case 'exp':
      return expC(z);
    case 'ln':
    case 'log':
      return logC(z);
    case 'sqrt': {
      const r = Math.hypot(z.re, z.im);
      const theta = Math.atan2(z.im, z.re) / 2;
      return C(Math.sqrt(r) * Math.cos(theta), Math.sqrt(r) * Math.sin(theta));
    }
    case 'sin':
      return C(Math.sin(z.re) * Math.cosh(z.im), Math.cos(z.re) * Math.sinh(z.im));
    case 'cos':
      return C(Math.cos(z.re) * Math.cosh(z.im), -Math.sin(z.re) * Math.sinh(z.im));
    case 'abs':
      return C(Math.hypot(z.re, z.im));
    case 'arg':
      return C(Math.atan2(z.im, z.re));
    case 're':
      return C(z.re);
    case 'im':
      return C(z.im);
    default:
      return C(Number.NaN, Number.NaN);
  }
}

function evalRpn(rpn: Token[], vars: Record<string, Complex>): Complex {
  const stack: Complex[] = [];
  for (const tok of rpn) {
    if (tok.t === 'num') {
      stack.push(tok.n);
    } else if (tok.t === 'id') {
      const value = CONSTANTS[tok.v] ?? vars[tok.v];
      if (!value) throw new Error(`Unknown name "${tok.v}" in formula`);
      stack.push(value);
    } else if (tok.t === 'op') {
      if (tok.unary) {
        const a = stack.pop();
        if (!a) throw new Error('Formula is incomplete');
        stack.push(tok.v === '-' ? C(-a.re, -a.im) : a);
      } else {
        const b = stack.pop();
        const a = stack.pop();
        if (!a || !b) throw new Error('Formula is incomplete');
        if (tok.v === '+') stack.push(add(a, b));
        else if (tok.v === '-') stack.push(sub(a, b));
        else if (tok.v === '*') stack.push(mul(a, b));
        else if (tok.v === '/') stack.push(div(a, b));
        else stack.push(powC(a, b));
      }
    } else if (tok.t === 'call') {
      const a = stack.pop();
      if (!a) throw new Error('Formula is incomplete');
      stack.push(applyFunction(tok.v, a));
    }
  }
  if (stack.length !== 1) throw new Error('Formula is incomplete');
  return stack[0];
}

/** Evaluates one formula. Throws with a short message when the text is not valid. */
export function evaluate(src: string, vars: Record<string, Complex> = {}): Complex {
  return evalRpn(compile(src), vars);
}

/** True when the formula parses; used to show a clear message instead of a blank plot. */
export function isValidFormula(src: string): boolean {
  try {
    compile(src);
    return true;
  } catch {
    return false;
  }
}

/** "1+2i" -> {re: 1, im: 2}. Accepts any formula the evaluator understands. */
export function toComplex(src: string): Complex {
  return evaluate(src);
}
