Curated by Paata Ivanisvili

# AUDIT — target `sparse-information-loss-5` (N028, part 5: all m functions carry the same weight; 29 December 2026, PT)

**Question.** A. K. Lerner, F. Nazarov, *Intuitive dyadic calculus: the basics*, Expo. Math. 37 (2019), Section 14: "How much information will be lost on this way?", if m-linear Calderón–Zygmund operators are replaced by the sparse operators A_{𝒮,m}. The status panel of 29 December 2026 (`catalog/recheck/panel_10.md` to `panel_12.md`) named as missing: for m ≥ 2, if all functions carry weights, the exact power of the characteristic against R_1^{(1)}, …, R_1^{(m)} (M1), the same against all components R_j^{(i)} of the m-linear Riesz transforms (M2), and different weights for the different functions (M3). This target treats (M1) and (M2) for one weight.

## Verdict (29 December 2026): VERIFIED (hostile audit and blind reconstruction passed) — partial answer

Text: `constructor_A.md`. Norms L^{mp}(w)×…×L^{mp}(w) → L^p(w), w ∈ A_{mp}, m ≥ 2, 1 < p < ∞, N_1 = largest norm of R_1^{(1)}, …, R_1^{(m)}, N_2 = largest norm of all R_j^{(i)}.

1. **(M1), all p, n ≥ 2.** The best exponent of [w] is γ_1 = 1/(mp+min(1,p−1)), attained; the best power of the norm is 1+1/m (upper bound up to a logarithm). For p = 2: 1/(2m+1).
2. **(M2), p ≥ 2, n ≥ 1.** The best exponent of [w] is 1/(mp+2), attained; the best power of the norm is 1+1/(m+1), attained. For p = 2: 1/(2m+2).
3. **(M2), p < 2.** Bounds from both sides: max(1/(mp+p′), 1/(2mp+p−2)) ≤ γ ≤ max(1/(mp+p′), 1/(2mp−2)); they agree if mp ≥ 2+p′. *(On the line the lower bound is the true value: part A2 at the end of this file.)*
4. **General kernels.** The lower bounds hold for every finite family of homogeneous kernels with common zeros (s_1u, …, s_mu), or with the symmetry K(−e,…,−e) = −K(e,…,e).

*Does this answer the question completely?* No. Different weights (M3), the setting of Theorem 17.1 of the source, are open, and so is (M2) for p < 2 and mp < 2+p′. N028 stays **partial** until readers decide otherwise. *(They did: since the evening of 29 December 2026 the label is solved, by a panel of three readers, 3:0; votes in `targets/sparse-information-loss-5B/AUDIT.md`.)*

## Files

| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 8bf0e039801f336754077cead527b6a8 | audited text (second version of 29 December, with the third example in 7.8) |
| `audit_hostile_A.md` | bd38e01e3fa5c4b05c7d6af9202eb411 | hostile audit, final 16:20 PT |
| `blind_statements_A.md` | 7866bbb4bc4a528dc5cfde777f0cf2c4 | statements given to the blind reader |
| `blind_reconstruction_A.md` | c139ea7a4c7c4ad454117146a6d98906 | level 1, final 16:53 PT |
| `code_integrator/exponents.py` | 87254a8050a7931351041fbfa2099f76 | exact rational check of all exponents in the paper (56,679 checks, no failure); not used in the proofs |
| `code_integrator/zero_weights.cpp` | ba8af5f3137e451b9052c257b1bdc6b9 | numerical check of the weights in Section 7 of the paper with the true kernels; evidence only |
| `code_integrator/majorant.py` | 88b84a363a297c02a74f19180375e59f | the same for the positive majorant in Section 7.3, for k up to 512; evidence only |

Not used in this part: `constructor_A2.md` (see "Part A2" at the end of this file), `constructor_B.md` (see `targets/sparse-information-loss-5B/AUDIT.md`).

## Verdicts, claim by claim

| Claim (`blind_statements_A.md`) | hostile audit | blind reconstruction (level 1) | integrator (third reader) |
|---|---|---|---|
| 1: exponent γ_1 against R_1^{(1)}, R_1^{(2)} | VALID | PROVED | correct |
| 2: sharpness of γ_1 and of 1+1/m, n ≥ 2 | VALID | PROVED | correct |
| 3: ‖A‖ ≤ CN^{1+1/m}(log(e+N))² | VALID, one slip in (5.16), harmless | PROVED, with the first power of the logarithm | correct, also with the first power |
| 4(a): exponents against all components | VALID | PROVED | correct |
| 4(b): ‖A‖ ≤ CN_2^{1+1/(m+1)}log(e+N_2), p ≥ 2 | VALID | PROVED, without the logarithm for all p ≥ 2 | correct, also without the logarithm |
| 4(c): lower bounds, s = max(2,p′) | VALID | PROVED, with (log)^{−1/(mp+s)} in place of (log)^{−1} | correct, also in the stronger form |
| 4(d): lower bound 1/(2mp+p−2), p < 2 | VALID | PROVED | correct |
| 5(a), (b), (c): general kernels | VALID | PROVED; (a) for p < 2 also with the exponent 1/(mp+p−1) | correct |
| "Consequences" | VALID for Λ > 1 | confirmed | correct |

Nothing looked wrong in the third reading. No statement had to be weakened.

## Issues of the hostile audit and where they are carried out in the paper

Paper: `paper/sparse-information-loss-multilinear/main.tex`.

| Issue | Where |
|---|---|
| 1. (5.16): the sum over the other pairs is ≤ CX_1·log(e+N), not ≤ CX_1 | The paper takes the proof of the blind reconstruction, in which this step does not occur (Section 6). The logarithm there comes only from the number of the levels. |
| 2. [w] ≤ CN^{p(m+1)/m} needs only R_1^{(1)} | Lemma 2.3 is stated and proved for one component |
| 3. "Consequences" need Λ > 1 | Corollary 4 (Λ > 1); Section 8.5 (splitting for 1 < Λ < 2, remark on Λ = 1) |
| 4. Subadditivity of τ_1, τ_2 in 5.6 | The paper does not use τ_1, τ_2. The step that needs a splitting is written out: Section 2.1 (‖A_{𝒮∪𝒮′,m}‖ ≤ ‖A_{𝒮,m}‖+‖A_{𝒮′,m}‖) and the first lines of the proof of Theorem 1(a), (b) |
| 5. n = 1 in Claim 1: true, but not sharp | the sentence before Theorem 2, and Remark 5.5 |
| 6. The best power of the norm needs N_1(w_J) → ∞ | Section 8.5 |
| Credit to Meskhi 2019, Theorem 3.2 | Section 1.4 and after Lemma 2.3; sheet |

## Which proof was taken for each step

C = constructor, B = blind reconstruction, I = integrator.

| Step (section of the paper) | Taken from | Why; differences from the source |
|---|---|---|
| Tests with random signs (Lemma 2.1) | B, Lemma 1 | one lemma for all tests; the same idea as C, Lemma 4 (two signs, kernel (y_2−y_1)_1\|…\|^{−mn−1}) |
| Pieces of a cube, [w] ≤ C‖R_1^{(1)}‖^{p(m+1)/m} (2.2, 2.3) | B, II.1, Lemma 6 | one component is enough (issue 2 of the audit) |
| Reduction (Lemma 3.1) | B, Lemma 2 | half a page; it replaces the testing conditions (T1), (T2), Lemma 1 and Lemma 3 of C |
| Dual sum, two components (Section 4) | B, Proposition 4 | shorter than C, Section 3; the function f_2 lives on all of P_σ (B removes the smaller cubes; this is not needed) |
| All components, upper bounds (Section 5) | **new combination, I**: C, Lemma 5 (cubes that split) with B, Lemma 2, (4.8), (4.9) and the bound for the w-Carleson constant (p > 2) | no absorption argument and no concentrated cubes as in B, IV.1; one Hölder inequality with two factors in place of the one with four factors in C, Proposition 3(b); no logarithm; one argument for the direct part for all p |
| Power of the norm for p < 2 (Theorem 2(b)) | C, remark at the end of Section 4; proof I | the second bound in (5.2) avoids a logarithm |
| Direct part, two components (Section 6) | B, II.3, II.4 | the left-right argument replaces the two distances of C, Lemma 6; bad cubes are absorbed by the number X, so Lemma 2 of C (dilated cubes) is not needed; first power of the logarithm. Simplified (I): for the cubes outside of the slab case one argument for all p, with the trivial bound κ_a ≤ C2^{a/(r−1)} |
| Kernels with common zeros (Section 7) | B, Part III | one construction for both cases, self-contained. C, Section 6, has another weight and quotes part 4 of the target for p ≤ 2. Observation (I): the case with the core of σ needs only K(u,…,u) = 0; so Theorem 3(a) contains Theorem 3(b) of part 4 |
| Odd kernels (Section 8) | C, Section 7 (tree of nodes, both examples) | changes (I): the peaks have the profile max(\|v\|,δ)^{−n−1} (C: n+½; B has n+1), and small balls around the peaks are nodes as well; so (6.8) of C is replaced by one application of Hölder's inequality for each ball, as in B; exterior points and characteristic are treated once for both examples; Lemma 8.1 counts the nodes between two levels with the weight 2^{−(L−i)n/2}, which gives the better power of the logarithm of B |
| Corollary 4 | C, B, audit issues 3, 6 | written out in Section 8.5 |

**Stronger than the audited claims** and read by two people only (blind reader, who found them, and the integrator): the first power of the logarithm in Theorem 1(b); no logarithm in Theorem 2(a) for p > 2; the power 1/(mp+s) of the logarithm in the first inequality of Theorem 2(c). They are marked in STATUS.md of the paper and on the sheet (the third one is not on the sheet). *(Added on 31 December 2026: both auditors of `paper/sparse-information-loss-multilinear` derived all three again: valid. The paper is final since 29 December 2026, 20:00 PT.)*

**Not claimed anywhere:** different weights; the exact exponent for all components if p < 2 and mp < 2+p′; that the logarithms are necessary.

## Third reading

Every proof that is printed was derived again by the integrator while writing. Points that took the most care: (a) in Lemma 2.1(b) the terms are nonnegative for every x, also far from the cube, and the random functions f_2, …, f_m may overlap; (b) in Section 6 the constant of the slab case does not depend on λ, while C_2 and ε_0 do; (c) in Proposition 5.4 the Carleson condition for w comes from the disjoint sets F_P; (d) in Section 8.3 the symmetry w(D_{I+}) = w(D_{I−}) holds with the peaks. Consistency tests: a single chain of K nested cubes on one level 2^a gives K ≤ min((N^p2^{−a})^{2/(p−2)}, …) and the loss min(K^{1/2}, (2^a/K)^{1/r}) ≤ 2^{a/(r+2)}, in agreement with the example of Section 8.3 (K = J, 2^a ≈ J^{(mp+2)/2}); for m = 1 all formulas give the known values of `paper/sparse-loss-one-weight`, Corollary 3.

After the text was finished, it was read once more from the first to the last page, and all computations were repeated (18:10–18:20 PT). Three places were reworded: in Section 8.3 the means over small nodes carry the factor λ^{n/2} in place of t_ν (not in addition to it); the remark on Λ = 1 in Section 8.5 says what Lemmas 2.3 and 5.1 give; Section 9, item 4, mentions the case of an additional symmetry. No estimate changed.

**Numerical check of the weights in Section 7 (evidence only, not used in a proof).** For n = m = p = 2 the program `zero_weights.cpp` estimates from below, by alternating maximization, the norms of the separated parts of R_1^{(1)} (its kernel has the common zeros) and of R_2^{(1)} (its kernel has not), for the weights of the cases (a) and (b). Proposition 7.1 says: ‖R_1^{(1)}‖ ≤ Ck², while the sparse operators have norms ≥ ck³.

| | k = 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|
| (a) ‖R_1^{(1)}‖/k² | 7.3 | 7.6 | 8.9 | 10.4 | 11.8 |
| (a) ‖R_2^{(1)}‖/k³ | 4.1 | 3.4 | 3.5 | 3.8 | – |
| (a) sparse form/k³ | 0.94 | 0.69 | 0.61 | 0.58 | 0.57 |
| (b) ‖R_1^{(1)}‖/k² | 8.5 | 13.4 | 19.0 | 23.7 | 27.2 |
| (b) ‖R_2^{(1)}‖/k³ | 4.9 | 5.9 | 7.0 | 7.7 | – |
| (b) sparse form/k³ | 0.76 | 0.70 | 0.66 | 0.63 | 0.61 |

The first and the fourth row converge slowly. This is expected: the corrections have the relative size k^{−1/2}. For instance the leading part K(x,x)∫f_1∫f_2 of R_1^{(1)} in the case (a) has the norms 6.1, 7.1, 8.0, 8.6, 9.2, 9.6, 9.9, 10.1 times k² for k = 4, 8, …, 512. For the positive majorant P_0+P_1+P_2 of Section 7.3 (`majorant.py`, k = 4, 8, …, 512) norm/k² stays between 467 and 490 in the case (a) and between 612 and 720 in the case (b), and the local exponents tend to 2.

## Known and new; citations

Checked at the source (arXiv version or open full text) on 29 December 2026, 17:10–18:05 PT: Lerner–Nazarov (Definition 2.1, Theorem 3.1, Remark 3.2, Lemma 6.6, Theorem 13.2, Section 14, Theorem 17.1); Li–Moen–Sun (Theorems 1.4, 3.2, Section 4); Damián–Hormozi–Li (Theorem 3.6, Section 4); Li–Sun (Theorem 1.1); Lerner–Ombrosi (introduction); Kakaroumpas–Nieraeth (Theorem 6.13, Example 6.19; now published: Adv. Math. 486 (2026), 110744); Cao (Theorem 1.4); Nieraeth (Theorem A); Lerner–Ombrosi–Pérez–Torres–Trujillo-González (Definition 3.10, Corollary 3.9, Theorem 3.11); Meskhi (Theorem 3.2, Corollary 3.4, full text in the Library of Science). Abstract page and bibliographic data only: Hytönen–Lacey, Hytönen–Pérez, Zorin-Kranich (also the introduction), Conde-Alonso–Rey (also Theorem B), Damián–Lerner–Pérez, Grafakos–Torres (bibliographic data; the two theorems used, boundedness without weights and the weak type endpoint, are quoted in Lerner et al. 2009), Burkholder, Fefferman–Stein.
Further searches (17:10 and 18:00 PT) for lower bounds of norms of multilinear Riesz transforms by sparse operators found no paper with such a comparison. New as far as we can tell: Theorems 1–3 of the paper, except for the case of Theorem 3(a), which is known from part 4 of this target.

## Sheet

`problems/N028-*/problem.tex`: item (5) of the header, one paragraph in Section 2, new Theorem 11 with an outline of the proof, credits, two items in "What remains open", audit records, three references. No earlier result was removed. Theorem 10(c) (the earlier bounds) stays.

Recorded 29 December 2026, 18:28 PT, by the integrator.

---

# Part A2: one weight, all components, p < 2 (29 December 2026, 21:32 PT)

## Verdict: VERIFIED (hostile audit and blind reconstruction passed) — closes item 3 above on the line

Text: `constructor_A2.md`. Paper: `paper/multilinear-llogl/main.tex` (8 pages; final: version 1.0, 29 December 2026, 22:57 PT, two independent paper audits). Let n = 1, m ≥ 2, f ≥ 0, and let R^{(1)} be the first component of the m-linear Riesz transform.

1. **m-linear L log L theorem.** ∫_I f log(e+f/⟨f⟩_I) ≤ C(m)(∫_I|R^{(1)}(f,…,f)|^{1/m}+∫_I f) for f supported in I. *(Added on 31 December 2026: the final paper has this without the condition on the support, for all bounded f ≥ 0 with bounded support and ∫_I f > 0.)*
2. **Exact exponents for p < 2, n = 1.** The best exponent of [w] is max(1/(mp+p′), 1/(2mp+p−2)), the best power of N_2 is 1+max(1/(m−1+p′), 1/(2m)). Both upper bounds have no logarithm. With the first part all p > 1 are decided on the line.
3. **n ≥ 2:** the same for sparse families whose cubes have gaps ("porous"); the extremal examples are of this kind. Families without gaps are open if mp < 2+p′.

| File | md5 | Remark |
|---|---|---|
| `constructor_A2.md` | af538a486fa1a83abbbf6b4660fe3648 | audited text |
| `audit_hostile_A2.md` (= `EX/n028_A2_audit_hostile.md`) | 441548aa4b42f0d594a6b3874b86f4b6 | final 19:38 PT |
| `blind_statements_A2.md` | 697de82753f751ffa9f9eb0e620075ba | |
| `blind_reconstruction_A2.md` (= `EX/n028_A2_blind_reconstruction.md`) | ddfa40f2710b4dd64f379d40c74f1f8a | level 1, final 20:39 PT |

| Claim (`blind_statements_A2.md`) | paper | hostile audit | blind reconstruction | integrator |
|---|---|---|---|---|
| 1: L log L estimate, n = 1 | Theorem 1 | VALID (double interval on the right side) | PROVED, with the same interval on both sides | correct, in the stronger form |
| 2: packing, n = 1 | Proposition 5.1 | VALID | PROVED | correct |
| 3: packing, n ≥ 1, porous | Proposition 5.1 | VALID, thinness not needed | PROVED, thinness not needed | correct |
| 4: upper bounds γ, β for p < 2 | Theorem 4(a), (b) | VALID | PROVED | correct |
| 5: sharpness | Theorem 4(c) | VALID | PROVED, with own examples | correct (examples of the first part) |

## Part A2: which proof was taken

| Step | Taken from | Why |
|---|---|---|
| Theorem 1, Corollary 2, Theorem 3(a), Sections 2 and 3 | blind reconstruction, 1.3, 1.4, Theorem L, 3.1, 3.2 | One page instead of three area integrals. The same interval on both sides. It isolates the reason: f+\|R^{(1)}(f,…,f)\|^{1/m} ≥ c⟨f⟩_J on 99 percent of every interval J |
| Theorem 3(b), Lemma 4.1 | blind reconstruction, Lemma 4.1, 4.2 | holds for every cube E ⊂ J of comparable size, not only for gaps of f; so the choice of generations in the constructor's proof of his Theorem 3 is not needed |
| Proposition 5.1 | blind reconstruction, 3.3, 3.4, 4.2 | follows at once from Theorem 3; the constructor's Steps 2 and 3 for intervals at an end point are not needed |
| Theorem 4(a), (b) | constructor, Section 4, on the basis of the final one-weight paper ((5.6), Proposition 5.3); the sum over the levels for the power of the norm as in the blind reconstruction, 5.8 | short |
| Theorem 4(c) | first part, Theorem 2(c); the porosity is written out by the integrator | |
| Remark 5.2 | hostile auditor, Section 6 of his report | proof shortened with Theorem 3(b) |

**Consequence for the checks.** The hostile audit covers the constructor's proofs. The printed proofs of Theorems 1 and 3 are those of the blind reader. They have been read line by line by the integrator only. *(Added on 31 December 2026: both auditors of `paper/multilinear-llogl` derived them again, line by line: valid.)* The statements are confirmed by two different proofs. A numerical control of Proposition 3.1 for m = 2 (random search, also with large masses far away) found no small values: `code_integrator/a2_proposition31.py`, evidence only.

## Part A2: remarks of the hostile audit and where they are carried out

| Remark | Where |
|---|---|
| C1: f = 0 | "not identically zero" in Theorem 1 |
| C2: credits for m = 1 (Stein; Jodeit–Kenig–Shaw) | Section 1.3; sheet, credits. Corrected by the integrator after reading Stein's note: he says that the case n = 1 was known before |
| C3: thinness is not needed for the packing | Proposition 5.1 |
| C4: "on the line", p > 1 | abstract, Theorem 1, Theorem 4; sheet |
| C5: what the first part had already | after Theorem 4 |

## Part A2: known and new

Known: the case m = 1 (Stein 1969, and for n = 1 before him; Jodeit–Kenig–Shaw 1983). Of a similar type, with another method: Müller, J. Reine Angew. Math. 412 (1990), for nonnegative Jacobians. New as far as we can tell: Theorems 1 and 3 and the exponents. The inequality (9.2), which the one-weight paper leaves open, is proved for n = 1.

**Not claimed:** Theorem 1 or Theorem 3(a) for n ≥ 2; anything for different functions f_1, …, f_m; that the logarithms in the examples are necessary.

Recorded 29 December 2026, 21:32 PT, by the integrator (who did not take part in the checks of part A2).

## Later parts (30 December 2026)

`constructor_A4.md` (n = m = 2, p < 2, all sparse families): hostile audit VALID (computer-assisted), no blind reconstruction. The report, an erratum (`erratum_A4.md`; no proof is affected) and the fifth and sixth part (A5: flat weights, all n and m, verified; A6: n = 3, m = 2, all sparse families, verified, computer-assisted; `note_descent.md`: A6 implies the exponents of A4, not yet read by a second reader) are in `targets/sparse-information-loss-6`.

31 December 2026, 05:27 PT: N028 is **partial** again (it was "solved" from 29 to 31 December). No theorem of this folder changes. Two new readers applied the strict rule of 30 December, 75:25 and 85:15 (`catalog/recheck/strict_1231_2.md`, `strict_1231_6.md`): the question on the sheet names classes that are not covered, above all the most usual bilinear case (all components together, different weights, m = 2, n ≥ 2), and also target exponents p ≤ 1, weak-type and endpoint bounds, and matrix weights.

31 December 2026, 13:33 PT: nine programs that the texts name were missing in `code_A/` and are there now. No theorem changes.

- *Lemma 4 of `constructor_A4.md` (computer-assisted).* `cert22_verify.py` is the certificate, in exact arithmetic. It was run again today: "certificate verified", with the values of the table in the text. `cert22_indep.py` computes the matrices again without the rules (4.1), `cert22_test.py` tests inequality (3.4) with random data, and `identity_check.py` tests Lemmas 2 and 3; these three are floating point tests and were run again, too. The check of Lemma 4 did not depend on these files: the hostile auditor computed the matrices himself and counted the zeros with his own program (`../sparse-information-loss-6/audit_code/a4_cert.py`).
- *Section 7 of `constructor_A2.md` (numerical; no proof uses it).* `lmi_check.py`, `harm_check.py`, `convex_check.py`, `step_check.py`, `step_fix.py`.
- *Not stored:* two working notes that the texts name, `NOTE_FOR_A.md` (its content is in Section 6 of `../sparse-information-loss-5B/constructor_B.md`) and `notes_A_n2.md` (numerical experiments for n ≥ 2, p < 2). No proof uses them.
- *`constructor_A3.md`* (Theorem 4: for p > 2 the bound N_2^(1+1/(m+1)) without a logarithm). Its proof was read by nobody but its author. The statement is the second inequality of Theorem 2(a) of the final paper `sparse-information-loss-multilinear`, where it has a different proof that was checked.
