Curated by Paata Ivanisvili

# STATUS: paper/sampling-continuous-part

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied).**

"Sampling formulas with a continuous part, and explicit Remez inequalities in L²". **Version 1.0**, 04:41 PT, 31 December 2026. Problem N131 (stays PARTIAL: the paper treats one interval against an arbitrary set, where the exponent was known; it settles no new case of the open question). Target `targets/abn-exponent-8`, part Q.

| | |
|---|---|
| Pages | 11, `amsart` |
| `main.tex` | md5 `2c5794e37a894009e54733df6eb8f870` |
| `main.pdf` | md5 `a1f54df7ba90120b898002b9babb4f35` (contains a time stamp, changes with every build) |
| `AUDIT_paper_1.md` | md5 `042e8787854f841d1213418ddd74302e` (programs in `code_audit1/`) |
| `AUDIT_paper_2.md` | md5 `00302caaf9735d38bebed2494a3cd19c` (programs in `code_audit2/`) |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no undefined references, no overfull boxes. No proof uses a computer. The numerical search in Section 6 (c): `code/search_question.py` (local search in all variables), `code/search_question_2.py` (alternating minimization, by an internal reader).

## The two paper audits
Both auditors derived every statement again and tested the formulas with own programs. Both read version 0.3 (md5 4cb0e9c5f09a51baeb55b7e2658ef9be), then the new Proposition 3.1 with its surroundings, and at the end version 1.0 in the state with md5 e9e986e646e2fd5b88c898ab8f218468 (Audit 1: all changed places; Audit 2: the whole paper). Their last points were then inserted in their words.

| | Audit 1 | Audit 2 |
|---|---|---|
| Version 0.3 | ACCEPT WITH FIXES: 0 fatal, 0 major, 7 minor, 10 cosmetic points | ACCEPT WITH FIXES: 0 fatal, 0 major, 6 minor, 8 cosmetic points |
| Proposition 3.1 and new text | correct; 2 minor, 8 cosmetic points | correct; 1 minor, 3 cosmetic points |
| Version 1.0 | ACCEPT after the change of one sentence in Section 6 (a) (R1: made); R2 to R4 are made, too | ACCEPT after one correction (V1, the same sentence: made); V2 to V5 are made, too |

## Fixes
A1 = Audit 1 (numbers of its Section 2; A1 to A10 of its Section 7; R1 to R4 of its Section 8), A2 = Audit 2 (M1 to M6, C1 to C8; N1 to N4; V1 to V5). All points are applied. Where the two reports have different texts for the same place, the clearer one or a combination was taken.

| Place | Fix | Source |
|---|---|---|
| Abstract | "if E is one interval that shrinks to a point"; "countable set"; poles outside the closed disc; c = πab; the extremal functions are the Fourier transforms of the window | A1: 9, 10, 14, A10; A2: M5, M6 |
| Section 1.1 | bounded intervals, their order; the points of Λ accumulate if N ≥ 2 | A1: 11, 12; A2: C2 |
| After Corollary 1.2 | Kaiser's window is the function with I₀, and what it replaces; the extremal problem of Logan, with his paper of 1971 | A1: 7, 14; A2: V2, V3 |
| After Theorem 1.5 | the window of Saramäki | A1: 5 |
| Section 1.3 (i), (iv) | the simple estimate is better for b·abs(E) ≤ 0.88; other explicit bounds in both directions, with the papers of Bonami, Jaming and Karoui and of Mori | A1: A3, R3; A2: M2, C6 |
| Section 1.3 (v) | Clark: constant M₁; on the line no term c·Im z | A1: 3, A2 |
| Propositions 2.2, 2.3 | κ ≤ 1; the total masses are bounded; abs(M) < 1 in the domain | A1: 1, 13; A2: C1, C3 |
| Proof of Corollary 1.2 | the sign for x → −∞ | A1: 8; A2: M4 |
| Proposition 3.1 (new since version 0.3) | relation to classical formulas for spheroidal functions and to the report of 1985; both integrals in closed form; the factor (1/π+o(1))·log c; two steps of the proof with their reasons. The second bound of the abstract of 1985 is now printed, with a proof: it is (3.7) | A1: 17, A1, A4 to A7, R4; A2: N1, N2, N4, V4 |
| Section 4, Theorem 4.2 | abs(E) < 1 (the circle without one point was not excluded) | A1: 2; A2: M3 |
| Proof of Corollary 1.9 | in which sense the series converges | A2: C7 |
| Section 6 (a) | the classical bound with u_E for the supremum norm, for a spectrum with the centre 0; "not always" | A1: 4, R1; A2: C4, V1 |
| Section 6 (c) | the answer is yes for arithmetic progressions and for n(1−γ) ≤ 0.88; quantifiers of the weaker form, and a proof that it implies the exponent π; the maximum in the numerical search is not unique; "quotient" | A1: 6, 15, 16, A8, A9, R2; A2: M1, C5, N3, V5 |
| Bibliography | [Al], [BJK], [Fla], [Log71], [Mor1], [Sar], [SP] | A1: 5, 7, R3; A2: M2, C8, N1 |

One change is not from the reports: the date of [Mor] is now "2026", because the registry has the date 8 November 2026 for the current version.

## Results
1. Theorem 1.1: exact formula for ∫|F|², F with spectrum in an interval of length b, with the weight coth(πb·v) on a finite union E of intervals and an explicit countable set outside E; formula (1.4) for one interval; for a → 0 the classical sampling formula.
2. Corollary 1.2: the inequality without the discrete part; equality only for one interval and the Fourier transform of the Kaiser window.
3. Theorem 1.3: ∫_E|F|² ≤ tanh(πb|E|/2)·∫|F|² for all measurable sets E of finite measure.
4. Theorems 1.4, 1.5, 4.2: polynomials and rational functions with prescribed poles on the circle; bounds with harmonic measure; exact formulas.
5. Corollaries: even exponents and the supremum norm; C(E,Σ) ≤ 1+e^{π|E||Σ|} if one set is an interval; slabs in higher dimensions; periodic sets.
6. Proposition 3.1: the largest eigenvalue λ₀(c) of time and band limiting as a mean value of tanh(c√(1−x²)), with two explicit bounds.

**What is known (credit in the paper).** The measures are special cases of the isometric measures of de Branges, Aleksandrov and Baranov (Clark for constant M₁). The bound with tanh for one interval, and the first bound in Proposition 3.1, are stated in the abstract of a report of Bell Laboratories of 1985. Extremal sets: Abreu and Speckbacher; Gorbachev and Tikhonov (preprints of 2026). Supremum norm: Tikhonov and Yuditskii.

**Origin.** The function M for the line comes from the work on N131 (`targets/abn-exponent-8/Q_one_interval`); an internal reader of a first draft found the sharp factor 1/2 and the short proof in Section 2; the exact formulas, the circle and the rational functions are by the integrator.

## What stays open
The question in Section 6 (c) (arbitrary frequencies); a positive answer, even in a weak form, would settle the exponent π in the Amrein–Berthier–Nazarov inequality for all sets.

## Not checked
Some old sources were seen only in quotations, reviews or abstracts (de Branges, Clark, Flammer, Kaiser, Logan 1971, Nazarov 1993 and 2000, Volberg; the report of 1985: abstract only). No proof in the paper depends on them, except for the formula C(E,Σ) = 1/(1−‖P_ΣP_E‖) in Corollary 1.7, which both auditors derived again.
