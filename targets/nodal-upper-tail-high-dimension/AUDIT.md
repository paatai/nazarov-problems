Curated by Paata Ivanisvili

# AUDIT — target `nodal-upper-tail-high-dimension` (N095; 22 December 2026, PT)

The upper tail of the number of nodal components at the speed of the volume in every dimension $m\ge2$, for analytic Gaussian fields and for the ensembles named in the source (Nazarov–Sodin 2016, §1.6.3); the cost of many components in one cell.

## Files

| File | md5 |
|---|---|
| `constructor_A.md` as audited (04:21 PT) | 787f0bdc6da11fdc647491c8c8d28988 |
| `constructor_A.md` with the section "Errata after the audit" (07:09 PT) | b9c2e39e348e1c56a22492d9d50e1c52 |
| `constructor_A2.md` (05:12 PT: simpler proofs of some steps; check of the supplements S1–S4 of the audit) | 5bbc08042e1840b7170e61bd6ee8da2a |
| `blind_statements_A.md` | 1d9688302affafd93623a846baf9f532 |
| `audit_hostile_A.md` (05:07 PT) | 5b8de4bd41a7f9f65f42ebca86887bc6 |
| `blind_reconstruction_A.md` (06:55 PT) | 559dd3378d231b4a9758e184f64a09b4 |

Used from earlier audited files: `paper/nodal-upper-tail-ensembles/main.tex` (properties (P1)–(P5), Section 7.4, the lower tail), `targets/natural-upper-tail-bf/constructor_A.md` (§11.3–11.5, §12), `targets/natural-upper-tail-bandlimited/constructor_A.md` (§8.7, §10), `targets/natural-upper-tail-tube/constructor_A.md`.

## Verdict (22 December 2026, 07:09 PT): VERIFIED

- **Hostile audit A** (05:07 PT): Lemmas 2.1–2.6, Theorems 1, 2, 3, 5, 6, 7 and Corollary 4 VALID. Every line recomputed; the quoted passages compared with the four files; numerical tests of Lemmas 2.1, 2.2, 3.3, Corollary 2.3, of formula (6.4) and of the lower bound in Theorem 5. The fixes F1–F4 concern credit and wording.
- **Blind reconstruction A** (06:55 PT): Claims A–F VALID, with own proofs, no correction of the statements. Level 1 (statements only): the lower bound in Claim C (Theorem 5) and the implication from the core estimate to the upper tail for the fields holomorphic in a strip. Level 2 (a list of intermediate statements without proofs, opened at 05:52 PT): the core estimates for all fields and ensembles and the upper bound in Claim C. The upper tails in Claims D and F follow from the core estimates by the reductions recorded earlier. The main lemma is proved in a slightly stronger form (threshold $\sqrt2\eta^2$ without the factor $(t+1)^{M/2}$), and the core estimate for the band-limited stationary fields at every level.
- **Fixes:** F1–F4 and E1 are in the errata of `constructor_A.md` and in the text of the sheet.

## What is proved

- Theorems 1 and 7: $\mathbb P\{N(F-\ell;RS)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^m}$ at every level for the Bargmann–Fock field and all spectral densities between two Gaussians, and for $q*W$ with $q$ holomorphic in a strip and $\int e^{-b|\xi|}|\hat q|^{-2}<\infty$. Theorem 3: the same at the level $0$ and for cubes for bounded spectral densities with compact support that are bounded below on a ball.
- Theorem 2: the upper tail at the speeds $n^{m/2}$ (Kostlan's ensemble on $\mathbb S^m$) and $T^m$ (trigonometric ensembles on $\mathbb T^m$, band-limited ensembles on $\mathbb S^m$), at every level.
- Corollary 4: with the recorded lower tails, concentration in both directions at these speeds.
- Theorem 5: for the fields of Theorems 1 and 7, $-\log\mathbb P\{N(F-\ell;U)\ge\kappa\}=\kappa^{1+1/m}$ up to powers of $\log\kappa$.

## Supplements of the hostile audit (its Section 8)

They have an author's proof and the checks named here, but no blind reconstruction. The sheet says so in its line on audit records.

| Supplement | Checks | On the sheet |
|---|---|---|
| S3: Theorem 3 at every level and for all bounded open convex sets | second independent proof by the constructor (`paper/nodal-upper-tail-every-dimension`, Section 8.1), read by both paper audits; core estimate at every level also in the blind reconstruction | (30)(a) |
| S4: joint tails for the counts in unit cells, without separation | `constructor_A2.md`, part 2; derived again in paper audit 1, Section 9 | (30)(d) |
| S1: $\mathbb P\{N(f_n-\ell)\ge\alpha n^m\}\le\exp(-cn^{m+1}(\log n)^{-p})$ for Kostlan's ensemble, and the lower bound | the same two checks | (30)(e) |
| S2: large deviations far above the mean | `constructor_A2.md`, part 2, only | no |

The upper bound of Theorem 5 for the band-limited stationary fields (remark at the end of Section 9 of `constructor_A.md`; last sentence of (30)(c)) was read by both paper audits. The simpler proofs in part 1 of `constructor_A2.md` are used in the paper and were checked there; the sheet does not use them.

## Known and new

New as far as we can tell (searches of the constructor, of the auditor, of the blind reader and of paper audit 1 on 22 December 2026). Known: exponential concentration for ensembles of eigenfunctions (Nazarov–Sodin 2009, Rozenshein, Lakshmi Priya) and for $m=1$ (Basu–Dembo–Feldheim–Zeitouni; Nguyen–Zeitouni); the bulk by Gaussian isoperimetry (Nazarov–Sodin 2009); the exact algebraic form of the main lemma (Macaulay); the Jacobian formula for Lagrange functions (Jacobi, Kronecker); for S1 the bound $\gamma_1e^{-\gamma_2n}$ (Diatta–Lerario). Earlier results of this project had the speeds $R^2$, $n$, $T^2$ for $m\ge3$.

## Open

The upper tail at the natural speed for real sections of $L^d$ over other real projective manifolds, for band-limited ensembles on other closed manifolds, with a potential, for windows and for eigenvalue clusters of $-\Delta+V$; for kernels holomorphic in a strip without the condition on $\hat q$ and for the derivatives in the last part of item (25) of the sheet ($m\ge3$); for finite-range fields with a $C^\infty$ kernel, Gevrey kernels, and fields of finite smoothness outside item (29). A necessary and sufficient condition on the spectral measure in part (a). Lower bounds for the upper tail of the trigonometric and band-limited ensembles; constants and the exact power of the logarithm in Theorem 5.

Recorded on the sheet N095 as item (30) at 07:10 PT (status there: solved for the ensembles that the question names and for their limit fields; before: partial).
