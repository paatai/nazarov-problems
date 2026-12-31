Curated by Paata Ivanisvili

# Audit record: `reflectionless-square-function` (N052, part (a); N047; N055)

Target: non-zero measures μ on R^d that are reflectionless for the s-Riesz transform and satisfy μ(B(x,r)) <= Λr^s for all balls ("nice"), 1 < s < d-1, s not an integer. Do they exist (N052(a))? How fast does μ(B(0,R)) grow (N055)? Does the maximum principle of Eiderman and Nazarov hold (N047)?

## Verdict on part 1 (22 December 2026, 04:51 PT): VERIFIED — partial for all three problems

Notation: k = ceil(s). (P): s <= 3, or s >= d-3, or d <= 11. The number η_d > 0 comes from a compactness argument and is not explicit.

| Statement (`constructor_A.md`) | Hostile audit A (03:05 PT) | Hostile audit B (04:33 PT) | Blind reconstruction A (level 1; final version, 04:38 PT) |
|---|---|---|---|
| Theorem 4 (a), (b): identity with two exponents; its multiplier | VALID | VALID | VALID, own complete proof |
| Theorem 4 (c): the multiplier is positive under (P) | VALID | VALID | VALID with own complete proof for s <= 3 and for s+κ >= d-3. For the other pairs with d <= 11: complete proof for degree l >= 1, only numerical for l = 0; closed below |
| Theorem 1: μ = 0 for 1 < s < 4/3, d >= 3 | VALID | VALID | VALID, own complete proof |
| Theorem 5 (a): μ = 0 also for 4/3 <= s < 4/3+η_d | VALID | VALID | VALID, own complete proof, much shorter for s = 4/3 |
| Theorem 5 (b): estimate with respect to 2-planes, 1 < s < 2 | VALID | VALID | VALID, own complete proof, different |
| Theorem 2 (a): R^{-g}μ(B(0,R)) -> infinity for g < 2k/(3s+3-2k), under (P) | VALID | VALID | VALID, own complete proof, different |
| Theorem 2 (b): limsup R^{-g}μ(B(0,R)) = infinity for g < 2k/3, under (P) | VALID | VALID | VALID, own complete proof, different |
| Theorem 2 (c): μ(B(x,r)) = o(r^t) for μ-a.e. x and t < k, under (P) | VALID | VALID | VALID, own complete proof |
| Theorem 3: maximum principle for 1 < s < 4/3+η_d | VALID | VALID | VALID, own proof |

No fix changes a statement or an argument.

**Independence.** Audit B did not open audit A or any `blind_*` file before its final version. The blind reconstruction used only `blind_statements_A.md`. The recorder is the author of audit B; the other two files were opened after audit B was final.

**Part 2** (`constructor_A2.md`: small scales for all k, and the exponent 2k/3 itself): see "Verdict on part 2" below.

## The one step that is numerical in the blind reconstruction: a second complete proof
*Claim.* Let d <= 11, 0 <= κ < 2, 3 < s < d-3-κ. Then the argument θ of k_l(ξ) lies in (0,π) for all l >= 0 and ξ > 0.
The first proof is 3.3 of `constructor_A.md` (Chebyshev's inequality and values of the digamma function), checked by both hostile audits. The second proof below is the argument of an earlier independent reader for κ = 0 (`targets/riesz-square-function/blind_reconstruction_A.md`, Section 3, Case II), extended to κ > 0 by the recorder.

Let t = ξ/2, Θ(a) = Im ψ(a+it) = Σ_{n>=0} t/((a+n)^2+t^2) with ψ = Γ'/Γ, a_0 = (l-1+κ/2)/2 >= -1/2, A = (s+1)/2 > 2, B = (d+1-s-κ)/2 > 2. By (3.4) of `constructor_A.md`,

    θ = θ(a_0;A,B) = ∫_0^A [Θ(a_0+u) - Θ(a_0+B+u)] du,   symmetric in A and B,   A+B = (d+2-κ)/2 <= 13/2.

Facts: Θ decreases on [0,∞); Θ(b) < Θ(a) if a > -1/2 and b >= a+1; ∫_a^{a+1} Θ = arg(a+it).
1. By these facts θ > 0, and θ increases in A and in B. Let A <= B (symmetry). Replace B by 13/2-A. The derivative in A is then Θ(a_0+A)-Θ(a_0+13/2-A) >= 0. So θ <= θ(a_0;13/4,13/4).
2. *l >= 1.* Now a_0 >= 0, and θ <= θ(a_0;4,4) = Σ_{j=0}^{3} arctan( 4t/((a_0+j)(a_0+j+4)+t^2) ). This decreases in a_0. For a_0 = 0 it is at most π/2+4t(1/5+1/12+1/21) < π/2+0.67 if t <= 1/2, and at most π/2-arctan(1/8)+arctan(2/√5)+π/6+arctan(2/√21) < π/2+1.541 if t >= 1/2. Both bounds are < π.
3. *l = 0.* Let δ = κ/4, a_0 = -1/2+δ. Then ∫_{a_0}^{a_0+2} Θ = arg(a_0+it)+arg(a_0+1+it) <= π, because both arguments decrease in a_0 and their sum is π for a_0 = -1/2. As Θ decreases,

       π-θ >= ∫_{11/4+δ}^{6+δ} Θ - ∫_{3/2+δ}^{11/4+δ} Θ
           >= arctan(t/(4+δ)) + arctan(t/(5+δ)) + (5/4)arctan(t/(3+δ)) - (5/4)arctan(t/(3/2+δ)).

   For u > v > 0 the quotient arctan(t/u)/arctan(t/v) increases with t. So the last line is positive for all t > 0 if its derivative at t = 0 is positive. With c = 3/2+δ this is c/(c+5/2)+c/(c+7/2)+(5/4)c/(c+3/2) > 5/4. The left side increases with c, and it is 1.3 for c = 3/2. This also gives π-θ >= ct for small t, uniformly in κ, as needed for the uniform lower bound (3.6). QED

Numerical check (evidence only): `code_record/check_d11_shift.py`.
So every statement of the table has two complete proofs in its full range, and the sheets state them under (P).

## Files
| File | md5 | Remarks |
|---|---|---|
| `constructor_A.md` | 457dd5fbacb906f890c05e96dba47a9b | audited version 5b7bfee3ee863cacacdef634796fd4ee; after that only the section "Errata after the audit" was added |
| `audit_hostile_A.md` | 0490b35fcc79ac360a37711c8686a476 | final |
| `audit_hostile_B.md` | 9faaa6b9b6745834b35ee050fa6d4205 | final, 04:33 PT |
| `blind_statements_A.md` | 372dd10820dda346bbd44a9047553cc9 | level 1: definitions, quoted facts, statements |
| `blind_reconstruction_A.md` | 9628ec033f619775e37b2c6153b98ff6 | final version, 04:38 PT; no statement had to be corrected |
| `code_A/`, `code_audit_A/`, `code_audit_B/`, `code_blind_A/`, `code_record/` | | numerical checks; no proof depends on them |

## Black boxes
- Jaye–Nazarov, J. Anal. Math. 135 (2018), arXiv:1409.8556: definition (Section 4), formulas (3.16), (3.18), (4.1), Lemmas 5.2, 7.1, 8.2–8.4. Compared with the source by both audits and by the blind reader. In Lemma 7.1 the bound holds at every point and no boundedness on L^2(μ) is assumed.
- Eiderman–Nazarov, arXiv:1701.04500, Lemma 2.2 (for Theorem 3 only).
- Classical: Hecke's formula for Fourier transforms with spherical harmonics; Stirling's formula.
No result of another target of this project is used.

## How the two proofs differ
1. *Mollification.* First proof: symmetrization and Schur's test. Second proof: dyadic decomposition of a trilinear form, with a second order cancellation.
2. *Cut-off.* First proof: the regularized transforms S_δ stay in the estimate, and two terms with S_δ cancel. Second proof: an explicit formula for the transform of χ_Rμ on its support, with one bounded constant vector.
3. *Lower bound.* First proof: good and bad pairs (x,r). Second proof: only the averages E_r over the measure; localization to one cube.
4. *Small scales.* First proof: induction on κ, by integration of a two-ended inequality. Second proof: a lemma on sequences (growth slower than a fixed power implies summability), then the supremum of the admissible exponents.
5. *Theorem 2 (a), (b).* First proof: one optimized parameter, or the iteration R -> 4R. Second proof: iteration over finitely many scales, and in (a) an intermediate radius R^α, α = (1+g)/(1+s).
6. *s = 4/3.* First proof: a distance to 2-planes and a heat kernel inequality (Lemmas A–C). Second proof: the bound for the square functions passes to σ = 2; for s = 4/3 its right side is bounded, and scaling finishes the proof. The sheet N052 follows the second proof.
7. *Theorem 5 (b).* First proof: Lemmas A–C. Second proof: one compactness lemma with a small multiple of the neighbouring scales; no heat kernel.
8. *Theorem 3.* The same compactness argument (Eiderman–Nazarov); different proofs of the Cotlar type inequality.

## Third reading of the second proof (22 December 2026, 04:33–04:42 PT)
Object: `blind_reconstruction_A.md`, version of the table above, all sections. The reader is the recorder. **No gap and no error.**

| Section | What was checked | Result |
|---|---|---|
| 2 | (2.1)–(2.3): densities against increments, Schur weights, range 0 < a < σ | correct |
| 3 | identity; continuation in the Mellin variable; phase as an angle; the cases s <= 3 and s' >= d-3; uniform lower bound for κ -> 0 | correct |
| 4 | trilinear pieces for p <= q and p > q; second order cancellation; pieces of size ε; convergence for p -> 0 | correct |
| 5 | localization to a cube; no atoms in the limit; good points; homogeneity from two functions without a common zero of the Fourier transform; translations | correct |
| 6 | formula for the transform of χ_Rμ, bound of the constant C_R, modulus of continuity, (6.2) | correct |
| 7 | right maxima of the partial sums, peaks, choice of the constants; the passage to all σ < k | correct |
| 8 | absorption with (2.3); lower bound; refined error (8.2)–(8.4); choice of radii in 8.4 and 8.5; exponents | correct |
| 9 | Cotlar type inequality with averaging over radii; compactness | correct |
| 10.1–10.3 | uniformity for σ -> 2; scaling for s = 4/3; convergence of the pairings for s_n -> 4/3 | correct |
| 10.4 | Lemma 6 in both cases (bounded and unbounded leading coefficient), equation (10.8), constant f and affine H, uniformity (B4), bad points | correct |

## Fixes required by the audits
| Fix | Where it is done |
|---|---|
| A-F1, B-R1: credit Jaye–Nazarov (arXiv:1604.02014), Jaye–Nazarov–Tolsa (Adv. Math. 339 (2018)), Chousionis–Prat–Tolsa (IMRN 2016) for the scheme of the lower bound | errata 1; sheet N052 |
| A-F2, B-R2: no unaudited notes and no target names on the sheets; for s < 4/3+η_d the statement of N055 is empty | errata 2; sheets N052, N055 |
| A-F3: union of the known ranges; hypothesis of Prat–Tolsa | errata 3; sheets N052, N055 |

All fixes are applied.

## Numerical parts (not part of any theorem)
Multiplier formula to 14 digits; identity for non-radial densities; sign of the multiplier on grids; ratio of the two sides of the lower bound for sums of 75 Gaussians; estimates (4.3) and (4.5) for multi-scale measures; first variations at a plane. The decimal values 1.808, 2.561, 3.288 on the sheets are roundings of exact numbers.

## Known and new
- *Known:* N052(a) for s in (0,1) (Prat–Tolsa 2015, with bounded transform) and s in (d-1,d) (Jaye–Nazarov 2013, 2019); AD-regular measures for all non-integer s (Vihtilä 1996). The reduction of N047 to N052(a) (Eiderman–Nazarov 2018). The scheme of the lower bound for κ = 0. That the set of admissible s is open follows from the compactness lemmas of Jaye and Nazarov.
- *New as far as we can tell:* Theorems 1, 2, 3, 5, and the identity of Theorem 4 for κ > 0. For κ = 0 it is the identity of `targets/riesz-square-function`.
- *Searches (22 December 2026, three readers):* arXiv, OpenAlex (works that cite the sources), Zenodo, web. Nothing on 1 < s < d-1. The newest related paper, arXiv:2609.32179, treats integer dimension.

## Open
- N052(a): non-integer s in [4/3+η_d, d-1), for measures without a lower mass bound.
- N047: s = 1, and s in [4/3+η_d, d-1).
- N055: an exponent above s/2 for all large R if s is not in the three ranges; also along a sequence of radii for integer s and for non-integer s with d >= 12, 3 < s < d-3; the strong form. *(Added on 30 December 2026: only the strong form is left; the answer is yes for all d ≥ 3 and all s ∈ (1, d − 1), integer or not, see `targets/riesz-growth-remaining-orders/AUDIT.md`.)*

## Checked by the two audits only, not on the sheets
1. The lower bound of Section 5 fails at κ = 2(k-s); k-planes with s-1 < k < s+1 are reflectionless for the s-Riesz transform in the sense of Jaye–Nazarov 2018, although they are not nice (`constructor_A.md`, 10.1, 10.2).
2. Proposition 10.1 of `constructor_A.md` (conditional).

## Outdated sentences in earlier papers (not changed)
*Update (22 December 2026, 21:36 PT):* both papers were corrected on 22 December 2026, 15:15 PT; see the first lines of their `STATUS.md`. The line numbers below belong to the older versions.
- `paper/riesz-max-principle/main.tex`: line 44 (abstract: "open for 1 <= s < d-1; the first open case is d = 3, 1 <= s < 2"), lines 143, 618 and 674 ("we do not know whether C*(3,s) < infinity for any s in [1,2)"); line 143 also says that the compactness step is not verified for s >= 1.
- `paper/reflectionless-growth/main.tex`: line 66 (abstract), lines 125, 151, 268 and 1091 ("Question 10.4 remains open"; it now has a positive answer for the s in three intervals).

## Recorded
Part 1 recorded at 04:51 PT. Sheets N052 (Theorems I and II), N047 (Theorem at the beginning of the progress section) and N055 (Theorem and Corollary); status partial on all three; literature status unchanged. N051 is not affected. One dated line each in `catalog/openness/B_riesz.md` (P082-Q2/P083-Q3/P118-Q1; P092-Q2/P104-Q1; P104-Q3).

---

# Part 2: planarity at small scales, and the exponent 2k/3 (N052(a), N055)

## Verdict on part 2 (22 December 2026, 05:38 PT): VERIFIED — N052 and N055 stay partial

Object: `constructor_A2.md` with the corrections in `errata_A2.md`. Notation as above; δ_ν(x,r) is the distance between r^{-k}ν(x+r·) and the multiples of H^k on k-planes through 0 (plus a second moment term), χ_R a smooth cut-off.

| Statement | Hostile audit A2 (05:23 PT) | Blind reconstruction A2 (level 1; 05:28 PT) |
|---|---|---|
| Theorem A2.1, under (P): ∫∫ δ_ν(x,r)^2 (dr/r) dν <= C R^{-2(k-s)} μ(B(0,2R)) for ν = χ_Rμ; δ_μ(x,r) -> 0 as r -> 0 for μ-a.e. x | VALID | VALID, own complete proof, different |
| Theorem A2.2, under (P): limsup R^{-2k/3} μ(B(0,R)) = infinity for every nice reflectionless μ != 0 | VALID; a further, shorter proof is in the report, Section 4 | VALID, own complete proof, different; it does not use Theorem A2.1 |
| Section 4 of `constructor_A2.md` (notes) | not audited as a proof | not part of the statements |

**Theorem A2.1 now has two proofs, Theorem A2.2 has three.** No statement had to be corrected.

**Independence.** The blind reader opened only `blind_statements_A2.md` and `blind_statements_A.md`. The audit was final before the recorder opened the blind reconstruction. The facts (F1)–(F7) given to the blind reader are results of part 1: Lemma 6.2 and Proposition 6.3(a); Proposition 6.3(b) with every C_1 > 0 (checked in the audit of part 2); (3.8), 4.1(a), 6.1; 4.4; 4.5; 5.1; Theorems 1 and 5(a). All of them are verified above.

## How the proofs differ
1. *Theorem A2.1.* First proof: all estimates carry a weight r^{2τ}. The square functions with the moment condition at the exponent k-τ are bounded; the change of the moment condition costs a factor τ^2, and an inequality for the heat kernels of k-planes loses only 1/τ (Lemmas A–C). Second proof: the square functions with the moment condition at the exponent k are bounded directly (Fatou's lemma as κ -> 2(k-s)). Then a one-scale estimate, δ^2 <= C·(averages of the square functions) + η·(averages of δ^2), is proved by compactness and linearization at a plane, and the last term is absorbed. No heat kernel is used.
2. *Linearization.* Both proofs find that harmonics of degree 3 are needed: with degree at most 2 all harmonic height functions remain, with degree 3 only affine ones. Checked numerically and in exact arithmetic for k = 2, 3, 4 (`code_audit_A2/kernel_k.py`, `code_blind_A2/check_linear.py`).
3. *Theorem A2.2.* All proofs use that at the growth exponent 2k/3 the critical bound is invariant under scaling, so that only the third power of M_* = limsup R^{-2k/3}μ(B(0,R)) enters. First proof: the integral of δ_μ^2 is finite, so blow-downs of μ are multiples of H^k on planes, and M_* = 0. Second proof: if M_* > 0, there are sets of measure about R^{2k/3} at arbitrarily large distance from 0, and each contributes a fixed amount to a finite integral. Third proof: the scales r >= R/A contribute little for large R, which gives M_*^3 <= o(1)·M_*^3 as A -> infinity.
The sheet N052 follows the second proof of Theorem A2.1, the sheet N055 the second proof of Theorem A2.2.

## Third reading of `blind_reconstruction_A2.md` (22 December 2026, 05:32–05:36 PT)
The reader is the recorder, who also wrote the audit. **No gap and no error.**

| Section | What was checked | Result |
|---|---|---|
| 1 | admissible functions, number κ', passage κ -> κ_c, scaling (1.4) | correct |
| 2.1–2.4 | growth of h_κ; uniform bound of J with Hardy's inequalities; finite critical square function with the constant Λ_0^3 | correct |
| 2.5, 2.6 | mass far from 0; lower bound at one scale, with the factor 2^{i(k-1)} that compensates the number of scales; upper bound at large scales; rigidity | correct |
| 3.1–3.3 | bound (3.1); averaging operator (3.2) with a cut-off weight; Lemmas 3.1, 3.2 (stability of planes) | correct |
| 3.4 | finiteness of I_ε, absorption, limit ε -> 0; pointwise statement | correct |
| 3.5–3.7 | normalization; growth (3.6); the limit is a plane through 0 (one homogeneity at the centre excludes other planes and point masses); comparison of planes; tails | correct |
| 3.8 | Lemma 3.4: one fine scale t with mollification at t^2; gain t^{2-τ/2} | correct |
| 3.9, 3.10 | uniform convergence of the functionals; heights in L^2; form of the limit | correct |
| 3.11–3.13 | equations (3.17), (3.18); constant density from degree 1, affine heights from degrees 1 and 3; contradiction | correct |

**Added on 31 December 2026: one slip was overlooked.** The norm ‖f‖ of Section 3.3 is defined with the partial derivatives, so it is not invariant under rotations. The sentence in 3.4 that δ is "compatible with rotations", and the rotation of the measures λ_i in 3.6, need an invariant norm. Repair: use the norms of the multilinear forms D^j f, j ≤ 2. The two norms are comparable, so only constants change, and Theorem A2.1 stays true. In the paper, whose Section 10 is a condensed version of this proof, every other step was checked with the new norm and holds without change. Found by auditor 1 of `paper/reflectionless-cubic-identity` (issue M1); the paper has the invariant norm in Section 10.1. `blind_reconstruction_A2.md` is not changed.

## Files of part 2
| File | md5 | Remarks |
|---|---|---|
| `constructor_A2.md` | 0e40260663450aaac7385bf7bb3955ff | audited version ebcc6b8b38eeb5d1f73425a7f20267aa; after that only the section "Errata after the audit" was added |
| `errata_A2.md` | 269473946f2b0de7ddc70cdae18f4ba1 | corrections by the author; read by the auditor, all correct |
| `blind_statements_A2.md` | da8c18580e30a138db6b29bd641a7def | level 1 |
| `audit_hostile_A2.md` | 60fc39393268ca47649851a13670eef3 | final, 05:23 PT |
| `blind_reconstruction_A2.md` | 6b0cb1a680647f87476f36a4b73f0192 | final, 05:28 PT |
| `code_A2/`, `code_audit_A2/`, `code_blind_A2/` | | checks; no proof depends on them |

## Fixes required by the audit
| Fix | Where it is done |
|---|---|
| F1 (title), F3 (last sentence of Theorem A2.2) | errata 2, 3 of `constructor_A2.md` |
| F2 (credits: Jaye–Nazarov–Tolsa, Theorem 3.2; Tolsa's α-coefficients) | errata 4; sheet N052 |
| F4 (the multiple of H^k may tend to 0; both theorems are empty for k = 2, s < 4/3+η_d) | sheets N052 and N055 |
| F5 (definitions on the sheets) | sheet N052, Theorem III; δ is not used on N055 |

All fixes are applied.

## Known and new (part 2)
Both theorems are new as far as we can tell (searches by the author, the auditor and the blind reader, 22 December 2026). Related: Jaye–Nazarov–Tolsa 2018, Theorem 3.2 (β-coefficients, integer dimension); Tolsa 2009; Chousionis–Garnett–Le–Tolsa 2016; Azzam–David–Toro 2016 (doubling measures).

## Open after part 2
The list "Open" above is unchanged. Not treated: the critical exponent 2k/(3s+3-2k) for all large R.

## Not part of this record
`constructor_A3.md` (gaps in the support, 05:23 PT) has not been checked by anybody.

`constructor_A4.md` (md5 956ed415a93798baf34228778c3875a1) and `constructor_A5.md` (md5 a67490f27527c3dee01c391e91d8ebab): limits of the method for s >= 4/3. State of the checks:
- Hostile audit (`audit_hostile_A4.md`, 12:16 PT, md5 cd557e621c4b1e334ab5c4c9909dde88): all theorems VALID, no error in a proof. The comments on what they mean are too strong; required changes of wording W1–W3 (null planes and positivity are *not* shown to exclude each other; the exclusion concerns kernels with κ_1 < κ_2 and corrections of natural size only; N047 is concerned only as far as it is deduced from N052(a)) and R1–R3 (absolute convergence in Proposition A4.3, an interval in Comment 4, credit to H. Farag and L. Prat). They are not entered in the constructor files; whoever quotes these files has to use the wording of the audit. This also concerns item 1 of `errata_A.md`.
- Blind reconstruction (`blind_reconstruction_A4.md`, 12:53 PT, md5 4e684bf147b9719d59ddb2ac51370629): complete proof of Theorem A4.1 only. Theorem A4.2, Proposition A4.3 and Corollary A4.4 were not reconstructed. Of Theorem A5.1 the convergence and the sign of Δ are proved, the identity itself was only confirmed numerically; Corollary A5.2 is conditional on it. No statement was found to be false.
- So only Theorem A4.1 has passed both checks. The others are *not* recorded as results; nothing of this is on a sheet or in the paper. They say nothing about N052(a), N047 or N055.

## Recorded
Part 2 recorded at 05:38 PT. Sheets N052 (Theorem III, step (vii) of the outline, credits, 2 new references) and N055 (part (b) of the Theorem now for every g <= 2k/3, outline), one sentence on N047. Status partial on all three; literature status unchanged. One dated line each in `catalog/openness/B_riesz.md` (P092-Q2/P104-Q1; P104-Q3).

## Correction to the blind report of part 1 (added 22 December 2026, 21:22 PT)
The reader of `blind_reconstruction_A.md` corrected two statements about his own work after the report was final; the file is not changed.
1. The header says that Lemmas 7.1, 8.2 and 8.4 of arXiv:1409.8556 had been compared with the source. When the report was written he had read the paper only up to Section 6 and had taken these lemmas from the statements file. He read Sections 7 and 8 at 04:45 PT, before part 1 was recorded: the lemmas (and Corollary 8.5) are as quoted, with the same hypotheses. The paper leaves to the reader that sequences of Λ-nice measures are uniformly diffuse with uniformly restricted growth.
2. The search of the literature (Section 12 of the report) was made at about 04:36–04:37 PT and not at 04:40–04:45 PT; it came after the proofs were written.

No proof and no verdict changes. Both hostile audits compared the lemmas with the source on their own.
