Curated by Paata Ivanisvili

# STATUS: `paper/ad-regular-zbar-rigidity/` (problem N053, second paper)

Status: DRAFT, paper audit pending

**Version 0.9 (draft)**, 29 December 2026, 22:55 PT. "Uniform rectifiability and the kernel z̄/z²". 32 pages, 24 references, 3 figures (TikZ), `amsart`. Target: `targets/ad-regular-zbar-4/` (record of the checks: `AUDIT.md` there).

| File | md5 |
|---|---|
| `main.tex` | 353c3a8be2f068a6774946d8cd5373af |
| `main.pdf` (contains a time stamp, changes with every build) | 4792a91488b962fdfdcd138aa23de15b |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, no overfull boxes; auxiliary files removed.

## What the paper proves

Theorem 1.1: for an AD-regular measure μ of dimension 1 in the plane, the operator with the kernel z̄/z² is bounded on L²(μ) if and only if μ is uniformly rectifiable. Corollary 1.2: the same if only T_μ1 is bounded off the support; this is the condition printed in the paper of Jaye and Nazarov, so their question has the answer no. Corollary 1.7: the only AD-regular measures with unbounded support and constant densities of all orders are the multiples of length on lines.

The paper is self-contained up to classical theorems (list below). It does not quote other papers of this collection.

## Theorems, and where the proofs come from

| Paper | Name in the project | Section | Proof taken from |
|---|---|---|---|
| Theorem 1.6 (γ is not entire) | Theorem Y | 3–8 | `targets/ad-regular-zbar-4/constructor_Y.md`, version 3 (md5 8c2708ec56c2238512e74e7e1c41529c) |
| Theorem 1.5 (γ is meromorphic; a pole forces a line) | Theorem G of the sheet | 9 | `targets/ad-regular-zbar-kernel-3/constructor_A.md`, Section 3 (md5 1ab772d2fd27ebf19b11c6bc1f0089f1); the last step is new, see D4 |
| Theorem 1.4 (blow-up limits) | Theorem F of the sheet | 10 | the same file, Section 4, with its errata F1, F2; `targets/ad-regular-zbar-kernel-2/constructor_A.md`, Section 5 (md5 cdf0f05844f390c49dba6694591eed77), with its errata F1, F2 |
| Lemma 3.3 (exponential type) | part of Theorem J | 3 | `constructor_Y.md`, 0.3 (J) |
| Theorem 1.1, Corollaries 1.2, 1.7 | main theorem | 1 | `constructor_Y.md`, 0.2; Corollary 1.2 from the second hostile audit, issue I1 |

Theorems F and G are *not* in `paper/ad-regular-zbar-kernel`; that paper contains only the results on self-similar and Moran sets. This is why they are proved here in full.

## Changes against the audited texts (nothing else was changed in the proofs)

- **D1 (Section 8.2).** The passage from the asymptotic identity to the differential equation (Lemma 8.2) is shorter than in `constructor_Y.md`, 8(b). First the size of D_b gives that the first dm coefficients of R^z vanish; then one integrates by parts and uses Watson's lemma once. This is the remark at the end of 8(b) in the source, used as the proof. γ has no constant term, so the sum begins with k = 1.
- **D2 (Section 8.1).** The bound |u| ≤ A of Lemma 2.2 is used, so (8.1) does not contain u. The lines are numbered by their direction θ at the critical point; this is issue I3 of the second audit.
- **D3 (Lemma 2.3).** The constant C_0 does not change in the limit (issue I2). The lemma is stated also for measures that satisfy the laws up to a finite order, because Section 10 needs this.
- **D4 (Section 9.7, Steps 3 to 5).** The source quotes Theorem D (supports that are smooth arcs off a discrete set). Here the end is elementary: the two boundary values of u on a segment have the sum 0; at a zero of the entire function two half-lines with equal density must meet, because of a logarithm; two parallel lines are impossible, because u is constant between them.
- **D5 (Section 10.7, Step 2).** From the bound of the discrete Cauchy sums to uniform rectifiability by the T(1) theorem and the theorem of Mattila, Melnikov and Verdera. The source uses the β-numbers and a theorem of David and Semmes.
- **D6 (Section 10.5).** The sum over all fat triples, the good scales and the six steps are as in the source, with the erratum "s_{n_1} ≤ c ε²" built in.
- **D7.** The Brownian proof of the end is only indicated (Remark 8.3) and marked as not used.
- **D8.** Notation: η, a for the half-plane (source: n, a_0), q for the number of the points ζ_j, κ(w) = 1/(w − j w̄) in Section 10, 𝔠 for the Menger curvature.

## Classical theorems used

Besicovitch's projection theorem; Radó's theorem; continua of finite length contain rectifiable arcs, boundary bumping; Hausdorff limits, Arzelà–Ascoli, Vitali; Watson's lemma, Phragmén–Lindelöf, the characteristic of Nevanlinna; dyadic cubes of Hytönen and Kairema; the inequality of Azuma and Hoeffding; Melnikov's identity; the T(1) theorem on spaces of homogeneous type; the theorem of Mattila, Melnikov and Verdera; for the easy implication the theorem of David.

## Points that a paper auditor should attack

1. Lemma 5.2 and Lemma 6.1: ω̃ jumps only at lines through points of 𝒵; Y is compact and ω̃ is locally constant on Y, also at points of E.
2. Lemma 6.2: the orientation, and Lemma 6.3: the same numbering of windows and valley lines for all points ζ_j.
3. Proposition 7.1: every term with n ≠ 0 is negative. The order of the choices in Section 5.1.
4. Lemma 8.1 (measurability, injectivity) and Lemma 8.2 (see D1). The half turn from (8.2) to (8.4).
5. Section 9: Lemma 9.3 (Azuma), estimate (9.8) with the exponent 3/4, the analytic continuation in τ in Proposition 9.5, and D4.
6. Section 10: Lemma 10.2 (induction with the logarithmic weights), Lemma 10.4, Lemma 10.7, Claims 1 and 2 in the proof of Lemma 10.9, the counting in Proposition 10.12, and D5.
7. The comparison with the literature in Section 1.3, in particular the ranges of the parameter t.

## Checks so far

- The integrator read the proof of Theorem 1.6 and derived each step again, before the reports of the four readers were opened; no gap. Sections 9 and 10 were checked line by line while they were written out; no gap. The formula for p_K in Lemma 10.5 was tested numerically (20,000 random triples, error 1e-15).
- Checks of the source text of Theorem 1.6: two hostile audits (VALID, no fix required) and one complete blind reconstruction (PROVED at level 2, with several own proofs); a second blind reconstruction was still running. Details: `targets/ad-regular-zbar-4/AUDIT.md`. All remarks of the auditors are carried out in the paper.
- No paper audit yet.
