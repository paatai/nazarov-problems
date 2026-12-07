# Hostile audit (with literature duty) — random-sparse-zygmund (W001-Q5, N233)

Auditor: hostile auditor, first pass. Version audited: `constructor_A.md` and `NOTE.md` as of 2026-12-07 (first versions).
Status of this file: IN PROGRESS (interim save; line-by-line checks of A0–A5 done, numerics and literature in progress).

## Interim findings (to be consolidated)
- A0.1–A0.5: checked line by line against [ZU] Lemma 2.1, 2.4, Prop. 3.4, Thm 1.7 proof. No error found. (A0.5: the
  sign-alternation sentence is loose but the count "at most n-1 components" is correct; see detailed checks.)
- A1: B89 Thm 1 = "n mutually orthogonal functions, uniformly bounded by 1 ... generic S of size [n^{2/p}]"; Bourgain
  notes "Theorem 1 need only be proven in the real context". T95: Thm 1.1 [B] (orthogonal, sup norm <= 1, functions on
  [0,1]); Prop. 2.3 and (2.4)-(2.6) with selectors of mean n^{2/p-1}; the combined expectation bound in L^{p,1} is (2.7),
  not (2.4)-(2.6). T95 works with real-valued functions and real coefficients; the constructor's remark only handles
  complex coefficients, not complex-valued e_j. Fix: doubling reduction (see Required fixes). Otherwise valid.
- A2, A3, A4.0, A4.1, A4.2, A4.3, A4.4, A5.1-A5.3: checked; no error found so far.
- A6: "(ML) equivalent to Q" holds only up to probability level ((ML) asks 0.995, Q gives 0.99). Fix needed.
- NOTE §2: "Q ⟺ for every m, sup_n q_0.99(...) < ∞" — the direction ⟸ is asserted without proof. Not used anywhere.

## Summary
(in progress)

## FINAL VERDICT per claim
(in progress)

## Detailed checks
(in progress)

## Literature
(in progress)

## Required fixes
(in progress)
