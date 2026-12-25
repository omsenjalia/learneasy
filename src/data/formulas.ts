export type FormulaGroup = {title: string; formulas: [name: string, tex: string][]};

/** Formula sheets by subject slug. Take formulas only from checked topic pages. */
export const formulaSheets: Record<string, FormulaGroup[]> = {
  'basic-electronics': [
    {title: 'Unit 1: Components', formulas: [
      ["Ohm's law", String.raw`V=IR`],
      ['Capacitor charge', String.raw`Q=CV`],
      ['Inductor voltage', String.raw`v=L\,\frac{di}{dt}`],
      ['RC time constant', String.raw`\tau=RC`],
      ['Transformer', String.raw`\frac{V_s}{V_p}=\frac{N_s}{N_p}`],
    ]},
    {title: 'Unit 2: Sources', formulas: [
      ['Terminal voltage (V.D.R.)', String.raw`V_T=\frac{Z_L}{Z_s+Z_L}V_s`],
      ['Source conversion', String.raw`V_s=I_sZ_s`],
      ['Current divider', String.raw`I_2=I\,\frac{R_1}{R_1+R_2}`],
      ['Parallel load', String.raw`Z_L=\frac{Z_1Z_2}{Z_1+Z_2}`],
      ['RMS (sine)', String.raw`V_{rms}=\frac{V_m}{\sqrt2}`],
      ['Reactance', String.raw`X_L=2\pi fL,\quad X_C=\frac{1}{2\pi fC}`],
      ['Series RLC', String.raw`Z=\sqrt{R^2+(X_L-X_C)^2}`],
      ['Resonance', String.raw`f_0=\frac{1}{2\pi\sqrt{LC}}`],
    ]},
  ],
  'mathematics-ii': [
    {title: 'Unit 1: Matrices', formulas: [
      ['Order', String.raw`m\times n\ (\text{rows}\times\text{columns})`],
      ['Addition', String.raw`(A+B)_{ij}=a_{ij}+b_{ij}\ (\text{same order})`],
      ['Product', String.raw`A_{m\times n}B_{n\times p}=C_{m\times p}`],
      ['Symmetric', String.raw`A^T=A`],
      ['Skew-symmetric', String.raw`A^T=-A`],
      ['Linear system', String.raw`AX=B,\quad [A:B]`],
      ['Row moves', String.raw`R_i\leftrightarrow R_j,\ \ R_i\to kR_i\,(k\ne0),\ \ R_i\to R_i+kR_j`],
    ]},
  ],
};
