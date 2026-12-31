Curated by Paata Ivanisvili

# STATUS: paper/riesz-max-principle-integers

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**31 December 2026, 08:25 PT: note on later results; the paper stays FINAL.** Question 1.2(a) of Jaye and Nazarov has a positive answer, and the maximum principle of Eiderman and Nazarov holds, for 1 < s ≤ 1.4012 in every dimension d ≥ 3 (`paper/reflectionless-every-dimension`) and for d = 3 for 1 < s ≤ 1.471 (for s > 1.4012 only in `targets/riesz-reflectionless-middle-range`, not in a paper); computer-assisted for s > 4/3; sheets N047 and N052. Until now only this file said so. No theorem, no proof and no number changed; the version number and the date on the first page stay. **The new text was not read by the paper auditors.** Exact text: below. 22 pages. `main.tex` md5 `26072e7e5d1b1472a40d3eee1a4b74e2` (before: `4cbb302dfb4498c43e8dcb87e2ea7354`), `main.pdf` md5 `020f495080e38e410f3a794a7a1275e5` (before: `50b2cd6769a4333e109c4c497c2fd182`). Build: three runs of pdflatex; no errors, no undefined references, the two overfull boxes of at most 3.4 pt were there before.

1. Section 1.2, after the sentence on the open cases, added: "(\emph{Note added on 31 December 2026.} It is now proved also for $1<s\le1.4012$ in every dimension $d\ge3$, and for $d=3$ for $1<s\le1.471$ (computer-assisted for $s>\frac43$); see the problem sheet N047 of this project.)"

**30 December 2026, 19:47 PT: note on later results; this paper stays FINAL, `main.tex` and `main.pdf` are unchanged.** Question 1.2(a) of Jaye and Nazarov is now answered with yes in every dimension d ≥ 3 for all 1 < s ≤ 1.4012 and slightly beyond (`targets/riesz-reflectionless-all-dimensions/AUDIT.md`; sheet N052, Theorem VII), and for d = 3 for all 1 < s < 1.471 + ε₀, where ε₀ = 0.0005 is possible (`targets/riesz-reflectionless-middle-range/AUDIT.md`, Part III; Theorem VI). For s > 4/3 the proofs are computer-assisted; they have passed hostile audits and blind reconstructions, and they are not in a paper yet, except for d = 3 and s ≤ 7/5. (Added at 23:05 PT: the part s ≤ 1.4012, for every d ≥ 3, is in the final paper `reflectionless-every-dimension` now.) So the maximum principle of Eiderman and Nazarov holds for these s (sheet N047). The list of the known cases in the introduction is longer by these ranges.

**30 December 2026, 14:32 PT: note on a later paper; this paper stays FINAL, `main.tex` and `main.pdf` are unchanged.** For d = 3 Question 1.2(a) of Jaye and Nazarov is now answered with yes for all 1 < s < 7/5 + ε₀, with some ε₀ > 0 that is not explicit (computer-assisted; `paper/reflectionless-middle-range`, draft at that time, final since 15:50 PT; `targets/riesz-reflectionless-middle-range/AUDIT.md`, Part II; sheet N052, Theorem VI). So the maximum principle of Eiderman and Nazarov holds for d = 3 and 1 ≤ s < 7/5 + ε₀ (sheet N047, fifth Theorem). The list of the known cases in the introduction of this paper is longer by this interval.

*The maximum principle for Riesz transforms of integer order*. Version 1.1, 30 December 2026, 07:05 PT. Problems N047 (stays partial) and N052, part (a) (one restriction).

| | |
|---|---|
| Pages | 22, 11 references, `amsart` |
| `main.tex` | md5 26072e7e5d1b1472a40d3eee1a4b74e2 (before the note of 31 December 2026: 4cbb302dfb4498c43e8dcb87e2ea7354); before the correction of one symbol on page 14 after the last reading: 316de5210a36c9b044bb8ec25decb39f (audited version 1: bc86d446ddfdbda28a85e6e5168a4b11, commit 502ef3c31) |
| Build | `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs: no errors, no warnings, no undefined references, largest overfull box 3.4 pt |
| Audit 1 | `AUDIT_paper_1.md`, md5 a553e101aeecce7bde36f31b2a35af54: ACCEPT WITH FIXES (1 major, 2 minor, 3 cosmetic); programs and outputs in `code_audit1/` |
| Audit 2 | `AUDIT_paper_2.md`, md5 48ea93b8ad75b02bb6c259393bcbfdd0: ACCEPT WITH FIXES (1 major, 3 minor); programs and outputs in `code_audit2/` |

## The major issue: Lemma 4.4 (windows)

Lemma 4.4 of version 1 was **false** for a_1 > 1/2, and Proposition 4.5, Theorem 2 and Theorem 1 depended on it. In step (2) of its proof the slowly varying weight was replaced by a pure power; for pairs of points that are much closer to each other than the scale of the window the pure power is much larger than the weight, and this part was not controlled. Both auditors found this independently of each other, gave the same kind of counterexample to the lemma (small balls at the points of a lattice in an n-plane), and gave the same repair: the measure is averaged over small random dilations and rotations before the positivity of the form is used. Proposition 4.5 and all later statements are unchanged. The source has the same gap (`targets/riesz-max-principle-integers/blind_reconstruction_2.md`, C5, step (2)). Theorem 3 does not depend on this lemma. The first proof of Theorem 1 (`constructor_A.md`) does not use this step.

The merged text of Section 4.5 is the text of audit 1 with one shorter step of audit 2. The merger (auditor 1) checked every step of both versions, and tested the bound for the gradient of the kernel of the pure power in step (2) numerically (`code_audit1/kernel_gradient_test.py`). Auditor 2 then read the merged Section 4.5 and Section 5.1 once more line by line (`AUDIT_paper_final_look.md`, 07:20 PT): correct, no change necessary; one symbol on page 14 was corrected.

## What is proved, and by whom it was checked

| Statement | Checks |
|---|---|
| Theorem 3, all real 1 < s <= d-2 | hostile audit of the source (VALID WITH FIXES, all three fixes built in), third reading, both paper audits: VALID |
| Theorem 2 | both paper audits: VALID with the repair |
| Theorem 1, n <= s < n+eta | first proof (`constructor_A.md`, hostile audit) and the proof of this paper, both paper audits: VALID with the repair |

## What is new (as far as we can tell)

1. Theorem 1 for s = n: the maximum principle for integers 2 <= n <= d-2 with (1.2). For n < s < n+eta it was known (`paper/reflectionless-near-integers`); the proof here covers these s, too.
2. Theorem 2: the density is bounded by the field on the support.
3. Theorem 3 for all real 1 < s <= d-2. For integers with (1.2): `paper/reflectionless-near-integers`, Proposition 8.1. For 1 < s < 4/3+eta_d and n < s < n+eta the measure is zero without the condition (1.4) (`paper/reflectionless-cubic-identity`, `paper/reflectionless-near-integers`).

## Fixes of the two paper audits

Old and new texts: `code_audit1/merged_fixes.diff`. A1, A2 = audit 1, audit 2. No number of a statement or formula has changed.

| Item | Place | What was done |
|---|---|---|
| A1 no. 1 = A2 no. 1 (major) | Section 4.5, Lemma 4.4, steps (2) to (4); proof of Proposition 4.5 | smoothing by dilations and rotations of size e^{-L}; the smoothed kernel satisfies (4.7); see above |
| A1 no. 2 (minor) = A2 optional 1 | Section 1.2 | d-1 < s < d: [ENV14] for smooth densities, [MP, Proposition 3.7] for continuous ones |
| A1 no. 3 (minor, credit) | Section 1.2 | non-integer s for which Theorem 3 was known without (1.4) |
| A2 no. 2 (minor, attribution) | abstract, Section 1.1 | "well-known conjecture", stated in [EN18] |
| A2 no. 3 (minor) | Lemma 6.3, Step 4 | the bound that follows from (i), with the factor M(x_m,t'-h); it gives the exponent 7/4 |
| A2 no. 4 (minor) | end of Section 6.4 | convergence around all points of B(0,1) |
| A1 no. 4 (cosmetic) | Section 2.2 (i) | hypothesis E_R(x) > 0 |
| A1 no. 5 (cosmetic) | Section 5.1, proof of Theorem 2 | g = 1 also near supp f_0 |
| A1 no. 6 (cosmetic) | Section 2.4 | de Bruijn's identity is quoted for d = 1 |
| A2 optional 2 | abstract | "of s-dimensional growth" |
| both | sheet N047 | paper final |

Not applied: A2, item W7 (L >= L(zeta,k)), because the text of audit 1 does not need it; the numbered formulas of A2 (they would change the numbers); A1 optional 1 (s > 1 is not used in Section 2: only one auditor checked this), 2 ("not given here"), 3 (sheet N052: name of this paper), 4 (a second letter for nu_i).

Merged by paper auditor 1. Every changed place was read again in the compiled PDF, with the text before and after it.

---

## Record of version 1 (30 December 2026, 05:12 PT)

| | |
|---|---|
| Source | `targets/riesz-max-principle-integers/blind_reconstruction_2.md`, md5 7021941ed8b23b3ce79429e9d043f69a (second proof) |
| Checks of the source | `targets/riesz-max-principle-integers/AUDIT.md`: Theorem 1 has two independent proofs (hostile audit of the first one); Theorem 3 for all real s: hostile audit VALID WITH FIXES (audit_hostile_T.md); third reading of the whole second proof by the integrator (he did not see the gap in C5) |

Numbers in the paper and in the source: Section 2 = Part A (Lemma 2.1 = A3, 2.2 = (A7), 2.3 = Lemma A, 2.4 = (A8), Section 2.7 = A9). Section 3 = Part B (3.1 = B1, 3.2 = B2, 3.3 = B3, 3.4 = B4). Section 4 = Part C (4.1 = C1, 4.2 = C2, 4.3 = C4, 4.4 = C5, 4.5 = C6). Section 5 = Part D (Proposition 5.1 = D1, Lemma 5.2 = D3, 5.3 = D4 and D5). Section 6 = Part P (6.1 = P3, 6.2 = P4, 6.3 = P5, 6.4 = Steps 1 and 2 of P6). Section 7 = Part E.

Differences of version 1 from the source:
- The three fixes of the hostile audit of Part A are built in (Lemma 2.3, Sections 2.6 and 2.7), and its two cosmetic remarks.
- Lemma 2.2: the error is C(k,N) eta + C k^3/N. Section 4.5, (3): the condition 2a_1 < d-s is stated. Lemma 6.3, Step 4: the tails of the heights are treated with the definition of the optimal plane and with the convergence to a flat measure.
- Notation: the codimension is s*, the weights of the test functions are `\varpi`, the length of the cut-off in Section 6 is Lambda.
Version 1.1 differs from the source also in the repair of C5 described above.
