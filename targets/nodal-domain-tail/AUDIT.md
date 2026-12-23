Curated by Paata Ivanisvili

# AUDIT — target `nodal-domain-tail` (N093; third run; 22 December 2026, PT)

**Question.** F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian random functions* (2016), Section 1.1.3: for a stationary Gaussian field on ℝ^m with (ρ1)–(ρ4), (a) is the volume of the nodal domain G_0 of the origin finite almost surely? (b) estimate its tail.

## Verdict (22 December 2026, 04:36 PT): VERIFIED — partial answer to (b) for m = 2
Put η = (5 − √(13+4√5))/2 = 0.15776….
- **Theorem A.** F(x₁,x₂) = g₁(x₁) + g₂(x₂), g_i = q_i * W_i independent stationary Gaussian processes with **equal variances**, W_i white noise on ℝ, q_i ∈ C³, |q_i^(j)(t)| ≤ C(1+|t|)^(−β) for j ≤ 3 and some β > 1/2; no sign condition. Then P{diam G_0 > R} = R^(−η+o(1)) and P{vol G_0 > t} = t^(−η/(2−η)+o(1)), η/(2−η) = 0.0856….
- **Proposition B.** (i) For every centred stationary Gaussian field with (ρ1)–(ρ3), m ≥ 2, the unit ball meets some nodal domain of diameter ≥ R with probability ≥ 1/(4R). (ii) For isotropic planar fields with spectral measure in an annulus, in particular the random plane wave: P{diam G_0 > R} ≥ c_ε R^(−1−ε), P{vol G_0 > t} ≥ c_ε t^(−1−ε). The case that G_0 is unbounded is not excluded here.
- **Proposition C.** Lattice model (site (i,j) open if α_i > γ_j, i.i.d. rows and columns): P{n(𝒞) ≥ k} has the exact order k^(−η).

Both checks have passed. N093 is **partial**; the literature status stays PARTIALLY SOLVED. The fields of Theorem A satisfy (ρ1)–(ρ4), but they are degenerate: the spectral measure is carried by two lines. The random plane wave has only the lower bounds B.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 1240c689eee06f8043f60b46ef891d68 (audited), 3c48ec8473a1817fa73e933e8c186d62 (compared in the audit), db7a682464d8a1b28f44a234ed1b815b (before recording), 70ef7ee9d95839f7fce35b98870ef3ae (now) | between the first three only sentences on context and status changed; since then only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | ada783659ca9beda3c915b6645c7a719 | hostile audit |
| `blind_statements_A.md` | 07c5b80a558e3ec68360d636076b8d07 | statements given to the blind reconstruction |
| `blind_reconstruction_A.md` | 069d9bbd19ee30938bb9b5062bf8a696 (final, 04:52 PT) | blind reconstruction, level 1. This record was made with the version of 04:14 PT (md5 507398c141ab14d4301be89c0c099d52), which has all proofs (Sections 1–9). Added since then: Section 10 (literature), tests and small corrections of wording; no verdict changed |
| `NOTE_credit_corner_percolation.md` | 2f34c145423a0986faf6a7af52826edb | a credit |

`code_A/`, `code_audit_hostile_A/`, `code_blind_A/`, `code_record/`: numerical tests, not used in any proof.

## Checks
- **Hostile audit A** (00:18–00:52 PT). Theorem A, Propositions B and C VALID; no gap. Fixes F1–F7 concern hypotheses to be verified, credit and wording. A simulation of genuine Gaussian additive fields gives local slopes between 0.150 and 0.169, also for a strongly sign-changing covariance.
- **Blind reconstruction A** (level 1, from the statements only; started 03:23 PT, all proofs on file 04:14 PT). All statements VALID with own proofs; no correction. Its own search of the literature (04:39–04:50 PT) came after this record; it found the paper of Dalang and Mountford, see "Known and new".
- **Third reading** (04:16–04:36 PT) by the recorder, who is the author of the hostile audit and opened the blind report after his own verdict was final. The proofs of the blind report were read line by line; no gap. The two forms of the harmonic function agree up to the factor Γ(6−η), and the martingale identity holds to 27 digits (`code_record/harmonic_function.py`).

| Step | `constructor_A.md` | `blind_reconstruction_A.md` |
|---|---|---|
| Exact solution | harmonic function as a double integral, homogeneous of degree η | the same function as a finite sum with Gamma factors; martingale property from one derivative |
| Upper bound, diameter | Poisson limit of high maxima and deep minima at each scale; induction over scales | independent blocks on a random grid; restart at every scale; one-step constant independent of the length of the step |
| Lower bound, diameter | crosses at growing scales | crosses at growing scales (annuli), Poisson limit |
| Volume | two arm events; first moment for the points of a square | two explorations from two points; count of the components that cross a square |
| Proposition B(i) | duality in a square | nested boundary curves around a point |
| Proposition C | chain of order statistics, 6×6 matrix | the chain of Theorem A itself |

## Fixes
F1–F7 are listed as errata at the end of `constructor_A.md` and are applied on the sheet. On the sheet the results have the numbers (4) and (5), after (1)–(3) of `nodal-domain-bounded`; the two texts were harmonized.

## Known and new
- New as far as we can tell: the exponents in Theorem A for stationary additive fields, for the diameter and for the volume. The statement on the lattice model in the whole plane (Proposition C) was not found in print, but it follows from a known chain (next item).
- Known: the number η, with the explicitly solvable chain behind it. R. C. Dalang and T. Mountford (Dissertationes Math. 570 (2021), DOI 10.4064/dm811-9-2021; arXiv:1702.08183, 2017), Theorem 2.1: an additive Brownian motion with the value x ∈ (0,1) at the origin reaches 1 before 0 along some path from the origin with probability Σ α_i x^(λ_i), {λ_i} = {(5 ± √(13 ± 4√5))/2}, λ₁ = η; Theorem 3.1: the exploration started at the origin with the value x₀ leaves [−a,a]² with probability of the order (x₀/√a)^η. The exploration is an algorithm of R. C. Dalang and J. B. Walsh (Probab. Theory Related Fields 96 (1993), 475–501). According to the blind report, Section 10, the transition law of their chain is the one of the lattice model. The proofs in this folder were found without this paper and are different.
- Known: boundedness of G_0 for these fields (Muirhead 2022), who also conjectured that the exponents differ from those of Bernoulli percolation. For the lattice model in one quadrant: Moseman–Winkler 2008 (critical exponent (3−√5)/2 of the percolation probability). Corner percolation, another class: Pete 2008; Jandhyala 2026 (unrefereed; the record of the preprint was opened, the proof was not checked). Proposition B(i) is standard.
- Not accessible: E. Moseman's thesis (Dartmouth College, 2007).

## Open
Upper bounds for the tail for the random plane wave; exact exponents for planar fields whose covariance tends to 0; additive fields with different variances.

## Recorded
22 December 2026, 04:36 PT: sheet N093, index entry `/tmp/coord/yaml/N093.yaml`, `/tmp/coord/log/N093.md`, `/tmp/coord/progress/N093.md`, `catalog/openness/C2_nodal.md`.

22 December 2026, 20:05 PT: credit to Dalang–Mountford and Dalang–Walsh added here, on the sheet, in the index entry and in `catalog/openness/C2_nodal.md`. The section on literature of the blind report was finished after the record of 04:36 PT and had been overlooked. No statement and no verdict changes.
