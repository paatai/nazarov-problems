Curated by Paata Ivanisvili

# AUDIT — target `nodal-domain-bounded` (N093; third run; 22 December 2026, PT)

**Question.** F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian random functions* (2016), Section 1.1.3: for a stationary Gaussian field on ℝ^m with (ρ1)–(ρ4), (a) is the volume of the nodal domain G_0 of the origin finite almost surely? (b) estimate its tail.

## Verdict (22 December 2026, 01:58 PT): VERIFIED — partial answer for m = 2
Let ρ be the spectral measure of a planar stationary Gaussian field F, and let c₁ρ₀ ≤ ρ ≤ c₂ρ₀ for some ρ₀ with nonnegative Fourier transform. (S): 8 moments, no atoms, density bounded below near 0.
- **Theorem 1.** Under (S) almost surely all nodal domains and all level lines are bounded. The covariance of F may change sign.
- **Corollary 2.** Examples: densities comparable to (1+|ω|²)^(−N), N > 5; h + εM; (b−|x|²)e^(−|x|²/2), b > 2.
- **Theorem 3.** With the symmetries of the square, ∂^ακ → 0 for |α| ≤ 2 and κ = O(|x|^(−β)), β > 4: box-crossing property at level 0, P{diam G_0 > R} ≤ C′R^(−c′), P{vol G_0 > t} ≤ C′t^(−c′/2).
- **Lemma 4**, in the stronger form of the blind reconstruction: P(E₁ ∩ … ∩ E_k) ≥ ∏ P(E_i)^(c₂/c₁) for increasing events.

Both checks have passed. N093 is **partial**; the literature status stays PARTIALLY SOLVED. The random plane wave is not covered.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | e0b84da979de7dca0c84b129af556533 (audited), 3cc904b001394ff25992f1b01e3b2ee3 (before recording), 094a4ff1b86733d638209f90c40f34c5 (now) | between the first two only remarks changed (compared line by line in the audit); since then only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 5e2ce518c1ce609d19fc325dcc65c7d4 | hostile audit |
| `blind_statements_A.md` | 09218f5887320533cfb19a5a2213d938 | statements given to the blind reconstruction |
| `blind_reconstruction_A.md` | b85323c874bee590d84a86a77daabbaa | blind reconstruction, level 1 |

`code_audit_A/`, `code_blind_A/`, `code_record/`: numerical tests, not used in any proof.

## Checks
- **Hostile audit A** (01:00–01:34 PT). Lemma 4, Theorem 1, Corollary 2, Theorem 3 VALID; no gap. Fixes F1–F8 concern credit and wording.
- **Blind reconstruction A** (level 1, from the statements only; proofs on file 01:11 PT, sources opened after that, complete 01:34 PT). All statements VALID with own proofs. One wish: the last sentence of Theorem 3 holds for the explicit covariances, not for all densities of Corollary 2(iii).
- **Third reading** (01:48–01:58 PT) by the recorder, who is the author of the hostile audit and opened the blind report after his verdict was final. The blind proofs of Lemma 4, Theorem 1 and Theorem 3 were read line by line; no gap. The product inequality has a second derivation, found in this reading and in the blind report (Section 9): Theorem 1(ii) of Chen–Dafnis–Paouris for k vectors with a common summand. Exact tests: `code_record/product_inequality.py`.

| Step | `constructor_A.md` | `blind_reconstruction_A.md` |
|---|---|---|
| Lemma 4 | Borell's inequality for two functions; recursion in k; constant η(k,q,c₁/c₂) | limit case of reverse hypercontractivity (L^p to L⁰), Jensen's inequality; product with exponent c₂/c₁ |
| Four arcs | arcs of probability deficit ⅛, case distinction | two arcs with equal deficit, twice; the deficits tend to 0 |
| Theorem 3 | Tassion's scheme, circuits in annuli, up to 68 events for a circuit | the same scheme from memory, rings of four crossings, other geometry of the good scales |

## What was checked twice and what once
| Statement | Hostile audit | Blind reconstruction | On the sheet |
|---|---|---|---|
| Theorem 1, Corollary 2, Theorem 3 | VALID | VALID, own proofs | (1), (2), examples |
| Lemma 4 with a constant η(k,q,c₁/c₂) | VALID | contained in the next line | no |
| Product inequality with exponent c₂/c₁ | checked in the third reading | proved | (3), with proof |
| c(ϱ) depends only on ϱ, c₂/c₁; c′ only on β, c₂/c₁ | read off from the proof | read off from the proof | (2) |
| The inequality fails for the random plane wave | proved (circles of radius 1 and 3) | proved (another example) | yes |
| It fails for b = 2 | numerical; proof checked in the third reading | proved (Section 7.3 (b)) | yes |
| (S) alone does not imply Lemma 4 | proof checked in the third reading | proved (Section 7.3 (c)) | no |
| Lower bound for G_0 under (S) (audit, Section 10, Remark 1) | proposed | not covered | no |

## Fixes
- F1–F7 of the audit and the wish of the blind reconstruction: listed as errata at the end of `constructor_A.md`; applied on the sheet. F2 needs no text on the sheet, since nothing is claimed about lower bounds.
- F8 (harmonization with `nodal-domain-tail`) is due when that target is recorded. The sheet uses the numbers (1)–(3); the results of `nodal-domain-tail` can follow as (4), (5).
- **Correction to the audit itself.** Its accepted wording says that "spectral densities with a jump" are not covered. This is too strong (example in Section 7.1 of the blind report). Correct, and on the sheet: bounded densities that jump *to 0* at the boundary of their support are not covered.

## Known and new
- New as far as we can tell: Theorem 1 and Corollary 2 for sign-changing covariances that tend to 0; the product inequality as a substitute for the FKG inequality. Theorem 3: new in print as far as we can tell; it may overlap with an unpublished result of H. Vanneuville (2024), which Beffara and Gayet report in version 3 of *Percolation without FKG*.
- Known: the case κ ≥ 0 (Alexander 1996; box-crossing property for β > 4: Rivera–Vanneuville 2019); additive fields (Muirhead 2022); levels ≠ 0 (Muirhead–Rivera–Vanneuville 2023). Known ingredients: Pitt, Borell, Zhang, Tassion, Severo, Beliaev–Muirhead–Rivera.
- Searches of 22 December 2026: arXiv, 34 works citing Muirhead–Rivera–Vanneuville, web. The lists of works citing Severo 2024 and Muirhead 2022 could not be loaded.

## Open
Part (a) for the random plane wave and for all other sign-changing planar covariances outside this class and the additive fields; exponents; Theorem 3 without the symmetries of the square; whether Theorem 3(a) overlaps with Vanneuville's unpublished result.

## Recorded
22 December 2026, 01:58 PT: sheet N093, index entry `/tmp/coord/yaml/N093.yaml`, `/tmp/coord/log/N093.md`, `/tmp/coord/progress/N093.md`, `catalog/openness/C2_nodal.md`.

## Credits added after the paper audits (22 December 2026, 04:33 PT)
Paper: `paper/nodal-domains-bounded` (final). The omissions were found in `AUDIT_paper_1.md` (M1), `AUDIT_paper_2.md` (m6) of the paper and in `targets/nodal-whole-plane/audit_hostile_A.md` (F14). The sources were opened; the paper and the sheet N093 are corrected. No verdict changes.
- **Box-crossing property for κ ≥ 0.** β > 4 (Rivera–Vanneuville 2019) is not the best known condition. L. Köhler-Schindler, V. Tassion, *Crossing probabilities for planar percolation*, Duke Math. J. 172 (2023), no. 4, 809–838, Theorem 1: for all positively associated percolation processes on ℤ² with the symmetries of ℤ², long crossings are bounded below in terms of short ones, uniformly in the scale and without decay; by their Comment 1 the proof applies to level lines of random fields. The theorem needs positive association, so Theorem 3 here is not contained in it.
- **Box-crossing without positive association.** Theorem 1.8 of Muirhead 2022 for additive fields holds if and only if the two variances are equal. Also known: Gaussian ensembles with asymptotically nonnegative correlations (D. Beliaev, S. Muirhead, I. Wigman, Ann. Inst. Henri Poincaré Probab. Stat. 57 (2021), no. 4, 2189–2218).
- **Product inequality.** An inequality of the same form is known in another setting: B. Bollobás, O. Riordan, *Percolation on self-dual polygon configurations* (2010), arXiv:1001.4674, Lemma 3.1: P(A∩B) ≥ (P(A)P(B))^C for increasing events and product measures on products of partially ordered sets whose factors have a greatest element of probability ≥ p, C = C(p). They use it in place of the Harris inequality in a Russo–Seymour–Welsh argument. New here: Gaussian fields whose spectral measure is comparable to that of a nonnegative covariance, any number of events, exponent c₂/c₁.
