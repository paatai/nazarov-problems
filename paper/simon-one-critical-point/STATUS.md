Curated by Paata Ivanisvili

# STATUS: `paper/simon-one-critical-point/` (problem N149, third paper)

Status: DRAFT, paper audit pending

Version 1, draft 1. "Simon's higher-order Szegő conjecture for one critical point of any order, and its Jacobi counterpart at the ends of the spectrum". 29 pages, 23 references, `amsart`. Target: `targets/simon-one-critical-point/` (record of the checks: `AUDIT.md` there).

| File | md5 |
|---|---|
| `main.tex` | 17a60f4e9055729e758b1bad5843afb2 |
| `main.pdf` (contains a time stamp, changes with every build) | 50860bd8e096f4ea8380018595858ed0 |

Time of this version: 29 December 2026, 04:07 PM PT. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.

**Why a new paper.** The result for one critical point on the circle stands on its own, and the proof is different from those of the first two papers. The first two papers (`paper/jacobi-higher-order-szego`, `paper/jacobi-higher-order-szego-2`) are quoted only for comparison, never in a proof.

## 1. Sources (md5 when the paper was written)

| File | md5 |
|---|---|
| `targets/simon-one-critical-point/constructor_A.md` | b3f1553dd0c0452291a3b92a82da1425 |
| … `audit_hostile_A.md` | 99a706341c119e8cfa5d788cb68b7cac |
| … `blind_reconstruction_A.md` | 180fc9a6fb63d01e0ad39f5dea48e2aa |
| … `blind_statements_A.md` | e3fc23562ad32ca65996c0f5c00e2f91 |

## 2. Statements, and how often they were checked before the paper

| Paper | Target | Checked by |
|---|---|---|
| Theorem 1.1 (circle, regular N-gon, equal multiplicity m; N = 1: Simon's conjecture for one critical point) | Theorem A | hostile audit; blind reconstruction |
| Theorem 1.2 (zeros of A in [−2,2] exactly ±2, both of multiplicity 2k) | Theorem B | hostile audit; blind reconstruction |
| Corollary 1.3 (spectrum in [−2,2]) | Corollary | both; the convention for even m is a fix of both |
| Theorem 1.4 (A = (y(4−y²))^{2k}, k ≥ 2: not sufficient) | Theorem C | both |
| Theorem 1.5 (two-sided estimates) | Proposition (coercivity) | both, by two different proofs |
| Proposition 11.1 (equal multiplicities m ≥ 3: only regular polygons) | Remark (c) | hostile audit only, and the writer; not in the blind statements |
| Proposition 11.2 (a zero of multiplicity ≥ 6 at one end only) | Remark (b), k ≥ 3 | proof by the hostile auditor, checked by the writer only; not in the blind statements |
| Remark 11.3 (second proof of Theorem 1.5) | proof of the constructor | hostile audit; only the idea is described |

## 3. Which proof was taken, and what is new in the presentation

- Sections 3–6, 8, 10: blind reconstruction, Sections 1–4, 7, 9.
- **Lemma 2.3 (two-sided sum rule, one measure for all A): hostile audit, Lemma 1 (this is F2).** Step 2 (perturbation determinant by finite sections) was written out by the writer. It replaces Lemma 6.1 of the blind reconstruction.
- **Lemma 2.6 (Geronimus relations, two-sided): proof of the writer.** K² − 2 with K = Jacobi matrix with zero diagonal and off-diagonal entries ((1−α_{n−1})(1+α_n))^{1/2}. Paper II has another proof by the half-line sum rule. Checked numerically: `targets/simon-one-critical-point/code_integration/check_sumrule_geronimus.py`.
- Lemma 2.2 (truncation on the circle), Lemma 2.5 (truncation on the line): as in paper II, Lemmas 2.1 and 5.1, repeated so that the paper is self-contained.
- Proposition 11.1: the normal form argument of the hostile audit, with the coefficient of the third wave computed by summation by parts.
- Proposition 11.2: hostile audit, Section 9(b), with all error terms written out.
- Quoted without proof: Szegő–Geronimus theory of Schur functions, Rakhmanov's and Denisov's theorems, the sum rule and semicontinuity of Nazarov–Peherstorfer–Volberg–Yuditskii (Theorem 1.4, (10), Corollary 2.3, Lemma 6.8), the Geronimus relations for half-line matrices (Corollary 1.3 only), Wiener's lemma.

## 4. Points that a paper auditor should attack first

1. Lemma 2.3, Steps 2–4: orientation of the contour, the branch of √(E²−4), multiplicities of the zeros of 𝔞, behaviour at z = ±1.
2. Lemma 2.6: new proof; the three-term recursion and the identification of 𝔞_x with 𝔞, also at n → −∞.
3. Theorem 3.1: Step 2 (stationarity of V_+ + V_− at the midpoint) and the use of homogeneity; the cells in Step 1 (existence, finiteness); (R) is used for functions that are not controlled outside [0,1].
4. Lemma 4.1: the exact cancellation for alternating sums of odd length; the count of the terms; uniformity in s.
5. Lemma 4.2(b): polarization for forms that are antilinear in half of the arguments; critical tuples on the two resonance sets of type (R).
6. Lemma 5.1: weak-* convergence of boundary values and the conclusion "analytic and antianalytic"; only the behaviour of q_j on [0,1] is used.
7. Section 6, terms (b) and (c): Θ is closed under resonances; constants that do not depend on δ_0; the order in which δ_0 and δ are chosen.
8. Lemma 8.1, Step 3: vanishing of the Euler–Lagrange expression on the image of the Miura map implies that it is 0.
9. Lemma 8.2: Euler's method near the end points; the variational bound for the largest eigenvalue. Lemma 8.3: exponential representation of the Green function, (W2) uniformly in j.
10. Lemma 10.1: convergence to the Zakharov–Shabat system after removal of the oscillating term; the direction of the limits μ → ∞, t → 0 in the proof of Theorem 1.4.
11. **Proposition 11.1 had only one check before the paper, and Proposition 11.2 had none (its proof was written by the hostile auditor); after that only the writer has checked them.** For 11.1: the normal form to third order and the case 3Δ ≡ 0. For 11.2: the lower bound for −⟨J_xu,u⟩ − 2‖u‖², and the choice η = μ², Λ ≈ μ^{−11}.
12. Section 1.4: the description of arXiv:2605.06722 (Proposition 8.4, the step with Hölder's inequality), of Kupin 2005 (Theorem 3, Corollary 4, Section 6.2; the remark that the further series converge automatically) and of Yan 2018 (Lemma 5).

## 5. Checks by the writer (29 December 2026)

- All steps were derived again by hand while the paper was written. One more reading of the whole final text, with all computations, was finished on 29 December 2026, 04:19 PM PT (version with the md5 above); no error was found and nothing was changed.
- Lemmas 2.3 and 2.6: `check_sumrule_geronimus.py` (10 digits; four weights, matrices with up to four eigenvalues outside [−2,2]).
- The counterexample to Proposition 8.4 of arXiv:2605.06722: by hand and with `preprint_prop_8_4.py`.
- The normalization of the energies after Propositions 5.2 and 8.4: `check_energies.py` (scattering side against the local densities; 5 digits).
- Proposition 11.1, Step 2: `check_third_wave.py` (the amplitude of the third wave for three pairs of points, among them 0, π/2 and an equilateral pair; convergence to the predicted limit).
- Proposition 11.2, Step 1: `check_one_edge.py` (shift of the lower edge η²μ²/32, number of eigenvalues proportional to Λημ).

The programs and their outputs are in `targets/simon-one-critical-point/code_integration/`. They are evidence only; no proof depends on them.

## 6. Literature: what was opened

- Opened at the statements used: Nazarov–Peherstorfer–Volberg–Yuditskii (arXiv version 3: Sections 1–3, 6.3), Kupin 2005 (journal version: introduction, Sections 3, 6.1, 6.2), Kupin 2004 (Theorem 0.1), Yan 2018 (arXiv: Theorem 4, Lemmas 4–6), Lukic 2013 and 2016 (introductions), Simon–Zlatoš 2005 (Theorems 1.2–1.4), Golinskii–Zlatoš 2007 (introduction), Breuer–Simon–Zeitouni 2018 (Theorems 2.5, 7.1), Du 2023 (Theorem 4.52), Piao 2026 (arXiv:2605.06722, Sections 1, 3, 8; arXiv:2604.23032, Section 5), Yan 2026 (abstract), Laurens 2023 ((1.10), (2.7)).
- Bibliographic data of the new entries (Kupin 2005, Koch–Tataru, Laurens, Molchanov–Novitskii–Vainberg) from Crossref; the other entries are those of paper II.
- Denisov–Kupin 2006 in the arXiv version math/0404506 (introduction, Theorem 2.3).
- Not opened: Simon's two books (as in papers I and II), Denisov 2004, Laptev–Naboko–Safronov 2003, Koch–Tataru 2018 (abstract only), Molchanov–Novitskii–Vainberg 2001 (quoted after Kupin 2005).
- Search for newer work on 29 December 2026 (arXiv: "higher-order Szegő", "Lukic conjecture", "Verblunsky coefficients", "Killip–Simon"): nothing that contains the theorems.

## 7. Open points of the paper (Section 1.6 there)

(1) Interior zeros of multiplicity ≥ 6 without dj ∈ ℓ⁶. (2) Zeros at ±2 together with other zeros, different multiplicities at 2 and −2, a zero of multiplicity ≥ 4 at one end only; simplest case A = (2−y)⁴. (3) Kupin's conditions for the weights (4−y²)^{j−1/2} with even j and general J. (4) On the circle: several critical points with some multiplicity ≥ 3 that are not as in Theorem 1.1, for α ∉ ℓ⁶.
