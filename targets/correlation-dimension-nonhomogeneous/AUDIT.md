Curated by Paata Ivanisvili

# AUDIT — target `correlation-dimension-nonhomogeneous` (N188; third run, eighteenth pass; 21 December 2026, PT)

**Question.** F. Nazarov, Y. Peres, P. Shmerkin, *Convolutions of Cantor measures without resonance*, Israel J. Math. 187 (2012), 93–116, Section 5, "General self-similar sets": is Theorem 1.1, D(μ_a∗S_λμ_b) = min(d_a+d_b, 1) for all λ ≠ 0 without resonance (D the correlation dimension), valid for measures on arbitrary, that is non-homogeneous, self-similar sets?

## Verdict (21 December 2026; first part 21:43 PT, second part 22:38 PT): VERIFIED — the answer is NO for the correlation dimension under two readings of "without resonance"; under a third, stronger one the question stays open
Both checks have passed. Let λ_i, λ′_j be the contraction ratios of the two systems. The source does not say which condition is meant when a system has several ratios. The sheet separates three conditions, each implied by the next one:

| Condition | Correlation dimension | Hausdorff and packing dimension |
|---|---|---|
| (N1) log λ_i/log λ′_j ∉ ℚ for some i, j (the condition for sets in Peres–Shmerkin 2009, whose terminology the source uses) | **no**: Theorems 1, 2 | yes, for all λ ≠ 0 (Hochman–Shmerkin 2012; Bárány–Käenmäki–Pyörälä–Wu 2023) |
| (N2) log λ_i/log λ′_j ∉ ℚ for all i, j | **no**: Theorems 3, 3′ | yes |
| (N3) no exact relation Πλ_i^{n_i} = Πλ′_j^{m_j} with integers n_i, m_j ≥ 0, not all zero | **open**; yes under the open set condition and a Diophantine form of (N3) (Shmerkin–Usuki, arXiv:2611.00962, preprint) | yes |

The examples have λ = 1, the systems are strongly separated, and in both cases μ and μ′ can be normalized Hausdorff measures. Every example contains an exact relation: 1/3 = 1/3, or (1/16)(1/36) = (1/24)².
N188 is recorded as *disproved*. The literature status stays PARTIALLY SOLVED. The sheet and the index entry must always say that (N3) is open.

**Second part** (`constructor_A2.md`), both checks passed: exact relations in general (Theorems A, B, Proposition C, first half, Corollaries D, D′); planar self-similar measures (Theorems E, E′), which answer the question at the end of Section 4.1 of Shmerkin's survey arXiv:1501.00875 in the negative for every q > 1; a sufficient condition for the case (N3), q = 2 (Proposition 4.1). The bound of Theorem E was sharpened, see "Further remark, two checks".

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 695db88dd32cd87719bf6c2f197005ba (audited; 20:15 PT); 8131cddb14bcc04c4f295339b03c2dd8 (now) | Theorems 1, 2, 3, 3′, Propositions 3″, 4, 5. Since the audit only the last section, "Errata after the audit", was added |
| `constructor_A2.md` | e39334126e63009335d01bc98ab52085 | second part (general resonances; reduction for (N3); planar analogue); not changed, see "Fixes" |
| `audit_hostile_A.md` | 8198ae4e923b88cb39a6c89e42bd564f | hostile audit of both files |
| `blind_statements_A.md` | c93fc5754a96957dd414e33fb9bde855 | statements given to the blind reconstruction (Theorems 1, 2, 3) |
| `blind_reconstruction_A.md` | a5a376da2a2c85cd13464f5c879de1f2 | blind reconstruction of the first part, level 1 |
| `blind_statements_A2.md` | 0c171192121293a9b6a6faa11deaebc3 | statements of the second part given to the blind reconstruction |
| `blind_reconstruction_A2.md` | 9f0eabf408f7a98f862468c200aa1e58 | blind reconstruction of the second part, level 1 |
| `SKETCH.md` | a275f3c77c1803a31e7790b5a888635f | coordinator's sketch, before the constructor's file |

`code_A/`, `code_A2/`, `code_blind_A/`, `code_blind_A2/`, `code_audit_A/`: constants in exact or interval arithmetic, exact counts of coincidences, numerical tests. `code_record/check_sheet_proof.py` (output `.out`): all formulas and constants in the proof on the sheet, among them the counts of Step 4 for words of length 2, 4, 6 in rational arithmetic. `code_record/check_mirror_pairs.py` (output `.out`): hostile check of the sharper bound in Theorem E.
*Origin.* A first version of the counterexample is in the second literature sweep (`catalog/recheck/sweep2_G.md`, block N188): ratios 1/9, 1/9, 1/10 (or 1/100, with Hausdorff measures) against 1/9, 1/9, and, for (N2), 1/20, 1/21 against 1/420.

## Checks
- **Hostile audit A** (20:16–21:30 PT). `constructor_A.md`: Lemmas A, B, Theorems 1, 2, 3, 3′, Propositions 3″, 4, 5 VALID; the reading of the question, the literature and the proposed sheet text VALID WITH FIXES (F1–F6, wording and hypotheses only). `constructor_A2.md`: Theorems A, B, E, E′, Proposition C, Corollaries D, D′ VALID; Proposition 4.1 with Lemma 4.2 VALID WITH FIXES (one hypothesis to be written out).
  All constants were recomputed with rational interval arithmetic. For Theorems 3 and 3′ there are finite exact certificates that use neither return words nor a limit: all balanced words of length 12, respectively 16.
- **Blind reconstruction A** (level 1, from the statements only; first version 19:50, final version 20:22 PT). Theorems 1, 2, 3 VALID with own complete proofs; no correction. For Theorem 3 it uses all balanced words and the pinned simple random walk, Z_{2k} ≥ ½(9/8)^k, instead of first-return words. Unasked, with proofs (its Section 6):
  Extra 1, the bound of Theorem 3 for an open set of weights, which contains the weights of the Hausdorff measure (this is Proposition 3″ and Theorem 3′); Extra 2, weights for every q > 1 on the same maps; Extra 3, a planar example for q = 2 with eight maps.
- **Third reading** (21:43–22:00 PT) by the recorder, who is the author of the hostile audit and had not seen the blind reconstruction before the verdicts: Facts A, B, Lemmas 1, 2, Sections 3–5 and Extras 1–3 were checked line by line; no gap. The proof on the sheet uses the sub-system bound of the constructor and, for (3), all balanced words as in the blind reconstruction.
- **Blind reconstruction A2, second part** (level 1: from `blind_statements_A2.md`, by the same reader as reconstruction A; first draft 22:17, final version 22:38 PT, 21 December 2026; md5 9f0eabf408f7a98f862468c200aa1e58). Theorem A (i)–(iii), Theorem B, Proposition C (first half), Corollaries D, D′, Theorems E, E′ and Proposition F (this is Proposition 4.1 with the fix of the audit) VALID, with own complete proofs; no correction and no further hypothesis. The proofs differ from the constructor's:
  one merging lemma for countable families of maps (Lemma 3) replaces the stopping sets of Theorems B and E′; Proposition C is proved by adding exact relations, without primitive roots; the recurrence statements are proved from scratch (Lemma 6).
- **Third reading of the second report** (22:39–22:51 PT) by the recorder, who is the author of the hostile audit: Facts A, B, Lemmas 1–6 and Sections 2–7 were checked line by line; no gap. Its extras 8.3 (drops persist for nearby weights and q), 8.4 (one residual set for all q) and 8.5 (the bound in Theorem A (i) is attained for two equal systems with two maps) are correct as well; they are not on the sheet.

## What was checked twice and what once
| Statement | Hostile audit | Blind reconstruction | On the sheet |
|---|---|---|---|
| Theorem 1 (q = 2; every q > 1 with suitable weights) | VALID | VALID, own proof | (1), with proof |
| **Theorem 2** (Hausdorff measures, (N1)); the decisive one | VALID | VALID, own proof | (2), with proof |
| Theorem 3 (special weights, (N2)) | VALID | VALID, own proof | contained in the last sentence of (3), q = 2 |
| Theorem 3′ and Proposition 3″ (Hausdorff measures, (N2)) | VALID | not among the statements given to it; proved as Extra 1 | (3), with proof |
| (N2), every q > 1, suitable weights, λ = 1 | VALID (A2, Theorem B with u_1 = a_0b_0, u_2 = a_1b_0, v_1 = g_1g_0, v_2 = g_0g_0, for which λ_* = 1) | proved as Extra 2 | (3), last sentence, with proof |
| The same bounds for λ = ±3^k (Theorems 1, 2) and λ = ±24^k (Theorems 3, 3′), k ∈ ℤ | VALID (Proposition 4 (a)) | stated with the reason in Section 6 | (4), with proof |
| Slices, Theorems 1, 2 (C ⊂ E) | VALID (Proposition 5) | Section 8, verdict (i) | remark |
| Proposition 4 in general: all λ = ±λ_w/λ′_v, a dense set; D_− for a residual set of λ | VALID | proved in general form in the second report: Fact B, the density argument in its Section 3 (iii) and Lemma 4 hold for all weights and for every λ_0 ≠ 0 with a bound for D_q^+(μ∗S_{λ_0}μ′). For the examples take λ_0 = 1; S_{−1}μ′ is a translate of μ′ | remark |
| A2, Theorem A (natural weights, doubled resonance); (iv) is Theorem B for natural weights | VALID | VALID, own proof (second report, Section 3) | remark, case (a): part (i), with proof |
| A2, Theorem B ("pinning") | VALID | VALID, own proof (Section 4) | used in the remark, case (b) |
| A2, Proposition C, first half (exact relations without a doubled resonance) | VALID | VALID, own proof (Section 5) | remark |
| A2, Corollary D (commensurable ratios: failure for every q and all weights at one λ_*) | VALID | VALID, own proof (Section 5) | remark, case (b) |
| A2, Corollary D′ | VALID | VALID, own proof (Section 5) | no |
| **A2, Theorem E** (planar measures, every q > 1; dense set of directions for D_q^+, residual set for D_q^−) | VALID | VALID, own proof (Section 6); for q = 2 a second example in the first report, Extra 3 | remark, with the sharper bound below and its proof |
| A2, Theorem E′ (general form of Theorem E) | VALID | VALID, own proof (Section 6) | no |
| A2, Proposition 4.1 (for q = 2 the inequality (M) implies the identity for all λ ≠ 0) | VALID WITH FIXES; the fix is in the statement given to the blind reader | VALID, own proof (Section 7, Proposition F) | item (i) of "What remains open" |

**One check only, not on the sheet** (hostile audit VALID, not covered by the blind reconstructions):
- Proposition 5 for Theorems 3, 3′ (slices under (N2)).
- A2, Proposition C, second half: without a doubled resonance, for all translations with strong separation and all λ ≠ 0, the maps that belong to different resonant pairs are different; so sub-systems of resonant pairs never give a bound below D_q(μ)+D_q(μ′).
- A2, Lemma 4.2 (first divergence) and its consequence. The inequality (M) itself is open.
- `audit_hostile_A.md`, Section 7: a shorter example for (N2), ratios 1/20, 1/21 against 1/420, in the version for Hausdorff measures. (For equal weights it is in `catalog/recheck/sweep2_G.md`.)

## Further remark, two checks: a sharper bound in Theorem E
**Statement.** Let μ be the planar measure of Theorem E: f_1(z) = λR_γz, f_2(z) = λR_{−γ}z+t, weights ½, ½, 0 < λ < 1/3, t ≠ 0; s = log 2/log(1/λ) = D_q(μ). Let e_0 be orthogonal to (λR_γ−1)t; equivalently, e_0 is orthogonal to the line through the fixed points of f_1 and f_2.
(a) For every q > 1: D_q^+(Π_{e_0}μ) ≤ log(2^q−1)/(2(q−1)log(1/λ)) < s. The bound is smaller than that of Theorem E for every q > 1. It holds also for the directions R_{kγ}e_0, k ∈ ℤ, and for D_q^− in a dense G_δ set of directions if γ/π ∉ ℚ.
(b) For q = 2, every fixed λ ≤ 1/40 and Lebesgue-almost every γ, D(Π_{e_0}μ) exists and equals log 3/(2 log(1/λ)), the bound in (a).

**First proof:** `blind_reconstruction_A2.md`, Sections 8.1 (a) and 8.2 (b), found there unasked.
**Second check: hostile reading by the recorder, 22:39–22:51 PT, 21 December 2026. Verdict: (a) and (b) CONFIRMED, no fix.**
- (a) Recomputed: with z_2 = t/(1−λe^{−iγ}) and σ(z) = z_2−(z_2/z̄_2)z̄ one gets σf_1σ = f_2; z_2 is a real multiple of (λe^{iγ}−1)t, so Π_{e_0}σ = Π_{e_0}; hence exchanging the letters 1 and 2 in a word with equally many of both does not change its projected map. The sum over the first-return words, merged in pairs, is 2^{q−1}(1−(1−z²)^{1/2}), and it is 1 at λ^{−2T} = 2^q−1. The bound is < s because (2^q−2)² > 0.
  I also derived it in another way, with words of fixed length and the simple bound (A) of the sheet; this is the proof on the sheet. `code_record/check_mirror_pairs.py`, in exact arithmetic (rotations (3+4i)/5, (5+12i)/13, (−7+24i)/25, so γ/π ∉ ℚ): for all words of length n ≤ 14 the classes of equal maps are exactly the paths |S|, their number is the Catalan number, and a class with L returns has 2^L words. So in these examples no coincidence is missed.
- (b) Checked step by step: the projection depends only on the path |S|; ρ_n ≤ C·3^{−n/2} with the eigenfunction 3^{−k/2}; the expansion F = −sin kγ+G. The constants are safe: at λ = 1/40 I get |G| ≤ 3.11λ and |G′| ≤ 7.37λk instead of the 5λ and 11λk in the text, and |F′| ≥ k/2 on {|F| ≤ λ} follows; F is monotone on each of the 2k arcs; the law of the pair of words does not depend on γ, so Fubini's theorem applies; Borel–Cantelli along r = 2^{−m}.
  Tests that could have refuted it: for 60 random triples (k,v,v′) the measure of {|F| ≤ ρ} is at most 4.3ρ (claimed: 8ρ); for λ = 1/40 and 1/100 and random γ the correlation integral at the scales λ^n, n ≤ 12, times 3^{n/2}, is bounded and stabilizes, and its local exponents agree with those of ρ_n.
- *Scope.* (b) is a statement for almost every γ. It is not claimed for any explicit γ, for λ > 1/40 or for other q.

## Fixes
- **F1–F6** (`audit_hostile_A.md`, Section 5): listed as errata at the end of `constructor_A.md`; all applied on the sheet. The most important one is F1: only *some* exact relations are shown to be harmful.
- **`constructor_A2.md`** (the file is not changed; read it with these corrections). (a) Proposition 4.1: for λ < 0 the inequality in (M) is needed also for the pair (μ, S_{−1}μ′); the statement given to the blind reader (Proposition F) contains this. (b) Section 5, "What this answers", item (3), last sentence: read "at least some such relations must be excluded".
- **Sheet, older text.** "Most recent confirmation of openness" quoted a sentence on slices, (1.3) of Shmerkin–Usuki, as if it were about the L^q identity, their (1.2); "What remains open" listed bare non-resonance; the hypotheses of Hochman–Shmerkin, Theorem 1.4, were given as strong separation. All corrected.

## Known and new
- Known: the identity for homogeneous systems (Nazarov–Peres–Shmerkin 2012; Shmerkin 2019, Theorem 7.2, every q > 1), for non-homogeneous systems under a Diophantine form of (N3) (Shmerkin–Usuki 2026, unrefereed), for almost every λ (projection theorem), and for the Hausdorff dimension.
- For the measures of Theorem 2 and large q the failure under (N1) follows at once from Shmerkin 2019, Lemmas 1.7 and 1.8, and C ⊂ E; we found this stated nowhere.
- New as far as we can tell, and elementary: the failure for q = 2 and for every fixed q > 1 under (N1); the failure under (N2). Expectations in print went the other way: "the homogeneity assumption is likely an artifact of the proof" (Shmerkin 2019, remark d) after Corollary 8.3, on slices).
- Second part: Theorems A, B, E, E′ and Proposition C are new as far as we can tell. Corollary D is the expected L^q version, for all weights, of Peres–Shmerkin 2009, Theorem 4, on sets.
- *Match of Theorem E with the question in the survey* (arXiv:1501.00875, end of Section 4.1: "The problem of whether Theorem 4.1 remains valid in this setting, for any values of q, remains open"). The setting is that of arbitrary planar self-similar measures "of irrational type", which means that some composition of the maps contains an irrational rotation; Theorem 4.1 is D_q(Π_αμ) = min(D_qμ, 1) for all α; D_q is defined there for q > 1 as a lower limit. In Theorem E both maps contain an irrational rotation, and the bound for D_q^+ is also one for the lower limit. So Theorem 4.1 is false in this setting for every q > 1. Confirmed independently by the hostile auditor and by the blind reader. No answer was found in the literature; Shmerkin–Usuki, Theorem 1.5 (preprint), is positive under a Diophantine condition on the rotation angles that excludes the example.
- Relatives for a single measure: Usuki, arXiv:2501.13729, Theorem 1.7; Bárány–Kolossváry–Troscheit, arXiv:2509.07888, §1.2.2.
- Search (21 December 2026): citation lists of the source and of related papers, full texts of 399 arXiv works, web searches. The blind reconstruction searched independently (titles in five citation lists, keyword search in the full texts of 19 works; for the second part, web and preprint searches for failures of the L^q projection formula in the plane: nothing found). Not seen: the 2023 book of Bárány, Simon and Solomyak (only its table of contents).

## Open
(1) The question under (N3) without a Diophantine condition. By Shmerkin–Usuki, §7.1, (N3) suffices under the open set condition if all ratios are algebraic. For q = 2 and strong separation the inequality (M) of `constructor_A2.md`, Section 4, would suffice (Proposition 4.1, two checks). (2) The same without separation. (3) Systems with exact relations but without a doubled resonance; for example, we cannot decide the ratios {1/3, 1/4} against {1/3, 1/5}. (4) The values of D(μ∗μ′) in the examples.

## Recorded
21 December 2026, 22:10 PT: sheet N188 (`problems/N188-dimension-of-convolutions-of-arbitrary-self-simi/`), index entry `/tmp/coord/yaml/N188.yaml`, `catalog/openness/G_prob_comb.md` (P058-Q1). No other sheet and no finished paper of the project quotes N188 or calls this question open. The paper on this result (`paper/correlation-dimension-nonhomogeneous/`, final since 21 December 2026, 23:33 PT) is not covered by this record.
Update, 21 December 2026, 22:51 PT: second part. Sheet N188 (remarks on exact relations, on more values of λ and on the plane; no statement on the sheet has one check only), index entry (one sentence on the question in the survey), this file.
