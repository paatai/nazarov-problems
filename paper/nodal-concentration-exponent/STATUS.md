Curated by Paata Ivanisvili

# STATUS — paper/nodal-concentration-exponent

Status: draft 1, before the paper audits. Tuesday 22 December 2026, 03:37 PT.

- Title: "The optimal exponent in the exponential concentration of the number of nodal domains of random spherical harmonics". 15 pages, `amsart`, 14 references.
- Target: `targets/nodal-concentration-exponent` (problem N087, recorded as solved on 22 December 2026; `AUDIT.md` there).

| File | md5 |
|---|---|
| `main.tex` | 9458f8917d99197b66423a1abf834e75 |
| `main.pdf` | e49c0a0bf31760f6d32730d3fe582890 |
| `targets/nodal-concentration-exponent/constructor_A.md` (with errata) | 479e412e8611cf9109a8bc2b212df520 |
| `targets/nodal-concentration-exponent/audit_hostile_A.md` | d5fe5ad90f019cdae1fb7cae42c409b1 |
| `targets/nodal-concentration-exponent/blind_reconstruction_A.md` | ee3da2a620507c8d55d260b9a96f8698 |

## Contents
- Theorem 1: P{|N(f_n)/n² − a| > ε} ≤ 2 exp(−cεn/log^(5/2)(1/ε)) for n ≥ n₀(ε), 0 < ε ≤ ε₀.
- Theorem 2: P{N(f_n)/n² < a − ε} ≥ e^(−Cεn) for n ≥ n₀(ε), 0 < ε ≤ ε₀.
- Corollary 3: p_* = 1 (every p > 1 is admissible, no p < 1).
- Theorem 4: relative entropy at most η(2n+1) changes the mean of N by at most Cη log^(5/2)(1/η) n², n ≥ n₁(η).
- Proposition 3.3: the second-order entropy inequality for averages of discontinuous local functionals.

## Which proof is used for which step
| Step | Source |
|---|---|
| Averages, local entropies, second-order inequality (Section 3) | constructor, Sections 3.1–3.4; stated for functionals that are homogeneous of degree 0, for which the first two orders vanish exactly (this observation is from the blind reconstruction, (4.5)) |
| Nodal lines of diameter about L (Section 4) | constructor, Section 4 (weights by the distance to the line; Jensen's formula on finitely many geodesics), but the modes of order > K are dropped and not averaged, as in the blind reconstruction (S1 of the errata). So Lemma 4.5 of the constructor (second chaos of the truncated functional) is not needed |
| Theorems 4 and 1 (Section 5) | constructor, Section 5 |
| Theorem 2 (Section 6) | blind reconstruction, Section 1 (nodal domains counted by 1/area, Markov's inequality, explicit density), with a Lipschitz cut-off, so that no non-degeneracy at two points is needed |

## Deviations from the reports (to be checked by the paper auditors)
1. Lemma 2.3 (decay of the modes of high order) has a new short proof: Fourier coefficients of P_n(1 − 2s² sin²(φ/2)) and a shift of the contour.
2. Lemma 2.4 (correlation of the modes at two points) is derived from the bound of Erdélyi, Magnus and Nevai for orthonormal Jacobi polynomials (Theorem 1 there; the paper itself was not accessible, the statement was compared with its quotation in arXiv:1602.08626, p. 3). A weaker constant than in the constructor's Lemma 3.3 (K^(9/2) in place of K³), which is enough. Checked numerically for K = 2, 5 and n ≤ 3200.
3. Lemma 6.1 (number of nodal domains of large diameter) has a new elementary proof.
4. Lemma 6.2 (continuity of the functional) is proved in full; the reports only state it.
5. Remark 5.1 (explicit range n ≥ ε^(−13), centred at the mean) was checked only by the hostile audit (there with ε^(−5)). It is a remark; the proof consists of the conditions on n that are written in (4.1).
6. Remark 3.4 (functionals with a second chaos) and Remark 6.5 (sharpness of Theorem 4) are contained in the constructor's report (Proposition 3.4; Step 1 of Section 6 together with Theorem 2).
7. Not in the paper: the strategy with the Kac–Rice formula, the numerics, the remark on the random plane wave (a plan only).

## What a referee should check first
1. Proposition 3.3: Itô's formula along the drift, the factor d/D twice, the time integrals, and that only ∫E|b_t|² dt is used.
2. Lemma 4.4(d): the factor 1/ℓ of Lemma 3.2(c) cancels the factor ℓ of the height M = Aℓ/L.
3. Lemma 4.1: the correspondence of the nodal lines and the size of the change.
4. Lemma 6.3: the weak limit of the measures μ_n, the boundary points ±cos ϱ, and the passage from the sphere to the plane.
5. Section 6.3: the order of the choices κ, A, R₀, ϱ₀, ε, then n.
6. Section 1.3: credits.

## Compilation
`TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`, three runs in a scratch directory: no errors, no warnings, no undefined references, no overfull or underfull boxes. Only `main.tex`, `main.pdf` and this file are in the folder. No code belongs to the paper.

Bibliographic data: Crossref and arXiv (22 December 2026), except [NS10], [Sze75] and [Vil68] (data of the publishers) and [Roz17] (volume data from the earlier audited paper `paper/nodal-concentration`).
