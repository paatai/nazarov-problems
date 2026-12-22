Curated by Paata Ivanisvili

# STATUS — paper/jlm-constants

**Status: draft 1 of version 2, before the paper audits** (22 December 2026, 03:25 PT).

- Title: "The exact constants in the Jancovici–Lebowitz–Manificat law for the zeros of the Gaussian entire function". 22 pages, `amsart`. (Version 1.1 had the title "Gaussian moderate deviations for the number of zeros of the Gaussian entire function"; other files still cite it under this title.)
- Problem: N076 (question of Nazarov and Sodin, ICM survey 2010, arXiv:1003.4237, Section 1.4.3, p. 8 of the arXiv PDF; quoted in Section 1.1 of the paper).
- Result: the limit in the question for every α ∈ [1/2, 2] and δ > 0 (Theorem 1.1).
- Targets: `targets/jlm-critical-scale` (α = 1), `targets/jlm-constants-2` (1 < α ≤ 2), `targets/jlm-constants` (1/2 < α < 1).

| File | md5 |
|---|---|
| `main.tex` (1018 lines) | b6c28e3c86f8e0e4302d645790259c76 |
| `main.pdf` (22 pages) | da0174c8dd163d0d72834c284a3e8f27 |
| version 1.1, the text before (16 pages, passed two paper audits): `main.tex` | 7131acadc779e19bd5352fe584b6601a |
| version 1.1: `main.pdf` | 996fec94738679a28d66f86b66d84341 |

Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. Only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
`AUDIT_paper_1.md` and `AUDIT_paper_2.md` in this folder belong to version 1; they were not touched. The changes against version 1.1 are listed in `REVISIONS.md`, section "Version 2.0".

## Sources (md5)

| Report | md5 |
|---|---|
| `targets/jlm-critical-scale/blind_reconstruction_A.md` | 13a92e39c91698784adf4cf9b315569b |
| `targets/jlm-critical-scale/blind_reconstruction_A2.md` | 645b5c2390b72d9f97ca465b46219970 |
| `targets/jlm-critical-scale/constructor_A.md` | 69154eefd9b084cd4115d265baf1b801 |
| `targets/jlm-critical-scale/constructor_A2.md` | 4f580f1ede1048d58563a31e03018ee4 |
| `targets/jlm-critical-scale/audit_hostile_A.md` | 6b5b123e22e8e6a0fa1e86b39700db57 |
| `targets/jlm-critical-scale/AUDIT.md` | 16945098293ed60ef3f27f5ae01a1419 |
| `targets/jlm-constants-2/constructor_A.md` | db4557ccbccf2356107d1958192f8baf |
| `targets/jlm-constants-2/audit_hostile_A.md` | e32c666ff6c33e7110dbebca1ef0f30f |
| `targets/jlm-constants-2/blind_reconstruction_A.md` | bc088a23eb2a5a212d3548926b8aa29e |
| `targets/jlm-constants-2/AUDIT.md` | db066c32dccbdc5e71ed82e03751af0a |
| sheet `problems/N076-exact-constants-in-the-jancovici-lebowitz-manifi/problem.tex` | 8cc53cbadb2aa0ea711b9208b111caa1 |

## Statements, sources and checks

| Statement in the paper | Source | Checked before |
|---|---|---|
| Theorem 1.1 (the answer for α ∈ [1/2, 2]) | the three targets | twice |
| Theorem 1.2 (α = 1: limit p, large deviation principle, J at 0 and at ∞) | `jlm-critical-scale`, Theorems 1–3 | twice |
| Theorem 1.3 (moderate deviations) for t (log r)^15 / r → 0 | `jlm-constants` | twice |
| **Theorem 1.3 in the full range √r ≪ t ≪ r** | supplement S1(i) of `audit_hostile_A.md` | **once** |
| Theorem 1.4 for t = δr^α, 1 < α ≤ 2 (error O(r^α log r)) and for t = δr | `jlm-constants-2`; `jlm-critical-scale`, Theorem 3 | twice |
| **Theorem 1.4 as stated (all t with Cr ≤ t ≤ Kr², error Ct log(t/r))** | supplement S1(iii) had o(1) for t ≤ r log r; the uniform form is new in this draft | **not yet** |
| **Corollary 1.5 (all scales √r ≪ t ≪ r²)** | supplement S1 | **once** |
| Theorem 1.6 (variational formula, rate T^{−1/8}) | `blind_reconstruction_A2.md`, Theorems 4 and 5 | twice (the exponents 9/2 and 1/8 are those of the blind reconstruction; read line by line by the auditor) |
| Theorem 1.7 (J ≤ J_G) | Proposition 11 of `constructor_A2.md` and Section 5 of `blind_reconstruction_A2.md` | twice (shorter proof here, see below) |
| Proposition 5.1 (exact variance, two terms of the expansion) | Proposition 2.4 of version 1 | twice (other proof here) |

## Deviations from the reports (all proofs are complete in the paper)

1. *One set of estimates for all sets S* (Lemmas 2.2, 2.3, 2.5). The function F_S is built from the white noise in S. The estimates are stated for every Borel set S that contains a disc of radius 1/4 next to each point in question. This contains the Gaussian entire function (blind reconstruction A), strips (A2) and sectors (constructor). The proofs are those of the blind reconstruction A2, Lemma 1, and A, Lemma 3.3.
2. *Decomposition* (Proposition 3.2). The blocks are the fluxes of F_S for disjoint strips or sectors S, as in the constructor's file; the binary tree and Hölder's inequality between the levels are those of the blind reconstruction A. No additional independent noises are needed. For sectors the means are subtracted.
3. *Large deviations without differentiability* (Lemma 4.1): constructor's Lemma 7.
4. *Lemma 4.2 (new short proof).* J(δ) ≤ ∫(s−1−log s) is proved on the circle: the coefficients ζ_k get the variances s((k−r²)/r), the mean of n(r) is computed by Jensen's formula and the central limit theorem for the Poisson law, and the entropy inequality is combined with the existence of p. No concentration estimate is needed. It gives the finiteness of J and Theorem 1.7.
5. *Theorem 1.4, lower bound for the probability (new proof).* Instead of a Gaussian change of measure (reports) or one dominant coefficient (`jlm-constants-2`) the coefficients on one side of m are conditioned to be small, |ζ_k|² ≤ a^{−6}λ_m/λ_k with a = t/r, and n(r) is compared with m by Jensen's formula for two circles at distance 1/a and by E|log|1+b/g|| ≤ C|b| (Lemma 6.4). One argument covers C ≤ t/r ≤ Kr and gives the cost log(t/r) per coefficient.
6. *Theorem 1.4, upper bound:* as in `jlm-constants-2`, with the level 2 log(t/r) in place of 3 log r.
7. *Proposition 5.1:* direct proof by the covariance of the circular means of log|F|; it does not use the formula of Nazarov and Sodin for linear statistics.
8. The proof of version 1 for 1/2 < α < 1 (almost independence lemma, long arcs and gaps) is replaced by the decomposition of Section 3.

## What a referee should check first

1. Lemma 2.2, negative moments: the lower bound τ_J for the covariance matrix, the choice of R and J, and that the result is exp(C(1+q)^4 n).
2. Lemma 2.5: the events B_j, the largest index i, independence of the constant of the length of the chain.
3. Lemma 3.1 for sectors of large opening, and Lemma 3.3 (sectors become strips as r → ∞).
4. Section 6.4 (lower bound in Theorem 1.4): Lemmas 6.2 and 6.3 for both signs, also for t of order r² (then k may be near 0), and that the constant B does not enter into C_6.
5. Section 6.3: that no factor log r is lost for t of order r.
6. Lemma 4.2: the Riemann sum for the entropy and the limit of the mean.
7. Section 7.4: the entropy of the averaged block measure and the mean flux under it.
8. The credits in Section 1.3 (Ghosh–Nishry, Tsirelson, Krishnapur, Buckley–Nishry–Peled–Sodin, Fenzl–Lambert, Le Doussal–Etzioni–Horovitz).

## Numerical checks made for this draft (evidence only; nothing in the paper depends on them)

- The formula of Proposition 5.1 agrees with the series of version 1 and with c_1 r + c_2/r; r³ times the remainder tends to 0.01397 = 45ζ(7/2)/(2048√π).
- Section 6: for r ∈ {20, 60, 200, 600}, t/r from 3 to 300 and both signs, (−log P(𝓔) − r⁴Z)/(t log(t/r)) lies between 10 and 24, ε(u)(t/r)⁴ stays bounded, and the upper bound from Lemma 6.1 exceeds −r⁴Z by at most 12 t log(t/r). In simulations with r = 8, 12, 20 the event n(r) − r² > t (resp. < −t) occurred in all of 200 samples of the conditional law.
- Lemma 4.2: exact and simulated means of n(r) for the optimal s with δ = 0.05, 1, 2, 4 and r = 10, 30; J_G(4) = 72.1 as in the audit.

## Record of version 1.1

Version 1.1 (22 December 2026, 01:34 PT; 16 pages) was a final version: two independent paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`: PASS after revisions, 6 December 2026) had read version 1; the sentences added in version 1.1 were not read by them. It contained Theorem 1.3 for t (log r)^15 / r → 0 and the variance expansion, and said that α = 1 is open.
