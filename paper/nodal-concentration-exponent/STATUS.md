Curated by Paata Ivanisvili

# STATUS — paper/nodal-concentration-exponent

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Title:** The optimal exponent in the exponential concentration of the number of nodal domains of random spherical harmonics. **Version 1.1, pages:** 15, `amsart`, 17 references. **Date:** 22 December 2026, 04:49 PT.
- **Problem:** N087 (solved). **Target:** `targets/nodal-concentration-exponent`, recorded there after a hostile audit and a blind reconstruction of level 1 (`AUDIT.md`).
- **Paper audits:** `AUDIT_paper_1.md` a041ed246e3ddd3b00b67a18baf0518a (ACCEPT WITH FIXES, 0 fatal, 0 major, 4 minor); `AUDIT_paper_2.md` 7e0ca6e92c705dcb6b0e1ba7966c3a89 (ACCEPT WITH FIXES, 0 fatal, 0 major, 5 minor). Both read all of draft 1, `main.tex` 9458f8917d99197b66423a1abf834e75, and found all statements correct and all proofs complete.
- **Changes against draft 1:** `REVISIONS.md` d0750ed3a828edd803b029a64bed473e (all 9 points). Optional improvement of audit 2: used after a complete second check, `SECOND_CHECK_optional.md` aa71fa2b8d7f87605dd53e1464bd7fe8.
- **Compilation:** three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here.

| File | md5 |
|---|---|
| `main.tex` | 8a945c8d748943f3613450640d97bb32 |
| `main.pdf` | 1fcd95a0dbfc42d089c2d1157510cc5e (changes with every build) |

## Contents

- Theorem 1: P{|N(f_n)/n² − a| > ε} ≤ 2 exp(−cεn/log^(3/2)(1/ε)) for 0 < ε ≤ ε₀, n ≥ n₀(ε).
- Theorem 2: P{N(f_n)/n² < a − ε} ≥ e^(−Cεn) for 0 < ε ≤ ε₀, n ≥ n₀(ε).
- Corollary 3: p_* = 1 (every p > 1 is admissible, no p < 1). For the lower tail alone the optimal power is 1 as well; for the upper tail alone only "at most 1" is known; p = 1 itself is open.
- Theorem 4: relative entropy at most η(2n+1) changes the mean of N by at most Cη log^(3/2)(1/η) n², 0 < η ≤ η₀, n ≥ n₁(η) = η^(−12).
- Proposition 3.3: the second-order entropy inequality for averages of discontinuous local functionals.

## Deviations from the audits

None in the fixes. Where both audits treat the same point (the two tails), the text of audit 2 is used, with one more sentence on p = 1. In Section 1.3 the words "the same scheme" became "the scheme of [NS09]", because a new sentence stands before them.

## Statements and their sources

| Paper | Source | Checked before in |
|---|---|---|
| Theorems 1 and 4 with log^(5/2) | constructor, Sections 3–5; the first two orders vanish exactly for functionals homogeneous of degree 0 (this form is from the blind reconstruction) | sheet N087, Theorems A and B; hostile audit; blind reconstruction (own proof) |
| the power 3/2 of the logarithm | Section 5 of `AUDIT_paper_2.md` | `SECOND_CHECK_optional.md` (one independent check) |
| Theorem 2, Corollary 3 | blind reconstruction, Section 1 | the same files |

**First written in this paper, checked line by line by both paper auditors:** Lemmas 2.3, 2.4, 6.1, 6.2, Remarks 3.4, 5.1 and 6.5. The bound of Erdélyi, Magnus and Nevai in Lemma 2.4 was compared with the original paper by auditor 2.

**Not in the paper:** the random plane wave and arithmetic random waves (question (4) of Section 1.5); numerics; a lower bound for the upper tail (question (2)).

## Links

- Sheet N087: one sentence with the link; the theorems there keep the power 5/2.
- `paper/nodal-concentration` (version 1.4) quotes this paper for p_* = 1. Its own theorem (exponent 3 + γ, uniform in n) is not contained here and is quoted here as [Iva26].
