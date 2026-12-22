Curated by Paata Ivanisvili

# AUDIT — target `correlation-dimension-nonhomogeneous` (N188; third run, eighteenth pass; 21 December 2026, PT)

**Question.** F. Nazarov, Y. Peres, P. Shmerkin, *Convolutions of Cantor measures without resonance*, Israel J. Math. 187 (2012), 93–116, Section 5, "General self-similar sets": is Theorem 1.1, D(μ_a∗S_λμ_b) = min(d_a+d_b, 1) for all λ ≠ 0 without resonance (D the correlation dimension), valid for measures on arbitrary, that is non-homogeneous, self-similar sets?

## Verdict (21 December 2026, 21:43 PT): VERIFIED — the answer is NO for the correlation dimension under two readings of "without resonance"; under a third, stronger one the question stays open
Both checks have passed. Let λ_i, λ′_j be the contraction ratios of the two systems. The source does not say which condition is meant when a system has several ratios. The sheet separates three conditions, each implied by the next one:

| Condition | Correlation dimension | Hausdorff and packing dimension |
|---|---|---|
| (N1) log λ_i/log λ′_j ∉ ℚ for some i, j (the condition for sets in Peres–Shmerkin 2009, whose terminology the source uses) | **no**: Theorems 1, 2 | yes, for all λ ≠ 0 (Hochman–Shmerkin 2012; Bárány–Käenmäki–Pyörälä–Wu 2023) |
| (N2) log λ_i/log λ′_j ∉ ℚ for all i, j | **no**: Theorems 3, 3′ | yes |
| (N3) no exact relation Πλ_i^{n_i} = Πλ′_j^{m_j} with integers n_i, m_j ≥ 0, not all zero | **open**; yes under the open set condition and a Diophantine form of (N3) (Shmerkin–Usuki, arXiv:2611.00962, preprint) | yes |

The examples have λ = 1, the systems are strongly separated, and in both cases μ and μ′ can be normalized Hausdorff measures. Every example contains an exact relation: 1/3 = 1/3, or (1/16)(1/36) = (1/24)².
N188 is recorded as *disproved*. The literature status stays PARTIALLY SOLVED. The sheet and the index entry must always say that (N3) is open.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 695db88dd32cd87719bf6c2f197005ba (audited; 20:15 PT); 8131cddb14bcc04c4f295339b03c2dd8 (now) | Theorems 1, 2, 3, 3′, Propositions 3″, 4, 5. Since the audit only the last section, "Errata after the audit", was added |
| `constructor_A2.md` | e39334126e63009335d01bc98ab52085 | second part (general resonances; reduction for (N3); planar analogue); not changed, see "Fixes" |
| `audit_hostile_A.md` | 8198ae4e923b88cb39a6c89e42bd564f | hostile audit of both files |
| `blind_statements_A.md` | c93fc5754a96957dd414e33fb9bde855 | statements given to the blind reconstruction (Theorems 1, 2, 3) |
| `blind_reconstruction_A.md` | a5a376da2a2c85cd13464f5c879de1f2 | blind reconstruction, level 1 |
| `SKETCH.md` | a275f3c77c1803a31e7790b5a888635f | coordinator's sketch, before the constructor's file |

`code_A/`, `code_A2/`, `code_blind_A/`, `code_audit_A/`: constants in exact or interval arithmetic, exact counts of coincidences, numerical tests. `code_record/check_sheet_proof.py` (output `.out`): all formulas and constants in the proof on the sheet, among them the counts of Step 4 for words of length 2, 4, 6 in rational arithmetic.
*Origin.* A first version of the counterexample is in the second literature sweep (`catalog/recheck/sweep2_G.md`, block N188): ratios 1/9, 1/9, 1/10 (or 1/100, with Hausdorff measures) against 1/9, 1/9, and, for (N2), 1/20, 1/21 against 1/420.

## Checks
- **Hostile audit A** (20:16–21:30 PT). `constructor_A.md`: Lemmas A, B, Theorems 1, 2, 3, 3′, Propositions 3″, 4, 5 VALID; the reading of the question, the literature and the proposed sheet text VALID WITH FIXES (F1–F6, wording and hypotheses only). `constructor_A2.md`: Theorems A, B, E, E′, Proposition C, Corollaries D, D′ VALID; Proposition 4.1 with Lemma 4.2 VALID WITH FIXES (one hypothesis to be written out).
  All constants were recomputed with rational interval arithmetic. For Theorems 3 and 3′ there are finite exact certificates that use neither return words nor a limit: all balanced words of length 12, respectively 16.
- **Blind reconstruction A** (level 1, from the statements only; first version 19:50, final version 20:22 PT). Theorems 1, 2, 3 VALID with own complete proofs; no correction. For Theorem 3 it uses all balanced words and the pinned simple random walk, Z_{2k} ≥ ½(9/8)^k, instead of first-return words. Unasked, with proofs (its Section 6):
  Extra 1, the bound of Theorem 3 for an open set of weights, which contains the weights of the Hausdorff measure (this is Proposition 3″ and Theorem 3′); Extra 2, weights for every q > 1 on the same maps; Extra 3, a planar example for q = 2 with eight maps.
- **Third reading** (21:43–22:00 PT) by the recorder, who is the author of the hostile audit and had not seen the blind reconstruction before the verdicts: Facts A, B, Lemmas 1, 2, Sections 3–5 and Extras 1–3 were checked line by line; no gap. The proof on the sheet uses the sub-system bound of the constructor and, for (3), all balanced words as in the blind reconstruction.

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
| Planar identity D(Π_eμ) = min(D(μ), 1) can fail for q = 2 (question in Shmerkin's survey, arXiv:1501.00875, §4.1) | VALID (A2, Theorem E; two maps) | Extra 3 (eight maps, ratio 1/20) | remark, with the example of A2 |
| **Proposition 4 in general:** all λ = ±λ_w/λ′_v, a dense set; D_− for a residual set of λ | VALID | not covered | remark, marked "checked only once" |

**One check only, not on the sheet** (hostile audit VALID, not covered by the blind reconstruction):
- Proposition 5 for Theorems 3, 3′ (slices under (N2)).
- A2, Theorem A: natural weights and a doubled resonance; the L^q identity fails for large q, and the Frostman exponent drops, at a suitable λ_*.
- A2, Theorem B in general ("pinning": the tilted offset walk returns to resonance almost surely), Lemmas 1–3, Proposition C (which lists of ratios allow a doubled resonance), Corollary D (commensurable ratios: failure for every q and all weights at one λ_*), Corollary D′ in general.
- A2, Theorem E for q ≠ 2 (every q > 1; dense and residual sets of directions) and Theorem E′.
- A2, Proposition 4.1 (for q = 2 the inequality (M) implies the identity for all λ ≠ 0) and Lemma 4.2. (M) itself is open.
- `audit_hostile_A.md`, Section 7: a shorter example for (N2), ratios 1/20, 1/21 against 1/420, in the version for Hausdorff measures. (For equal weights it is in `catalog/recheck/sweep2_G.md`.)

## Fixes
- **F1–F6** (`audit_hostile_A.md`, Section 5): listed as errata at the end of `constructor_A.md`; all applied on the sheet. The most important one is F1: only *some* exact relations are shown to be harmful.
- **`constructor_A2.md`** (the file is not changed; read it with these corrections). (a) Proposition 4.1: for λ < 0 the inequality in (M) is needed also for the pair (μ, S_{−1}μ′). (b) Section 5, "What this answers", item (3), last sentence: read "at least some such relations must be excluded".
- **Sheet, older text.** "Most recent confirmation of openness" quoted a sentence on slices, (1.3) of Shmerkin–Usuki, as if it were about the L^q identity, their (1.2); "What remains open" listed bare non-resonance; the hypotheses of Hochman–Shmerkin, Theorem 1.4, were given as strong separation. All corrected.

## Known and new
- Known: the identity for homogeneous systems (Nazarov–Peres–Shmerkin 2012; Shmerkin 2019, Theorem 7.2, every q > 1), for non-homogeneous systems under a Diophantine form of (N3) (Shmerkin–Usuki 2026, unrefereed), for almost every λ (projection theorem), and for the Hausdorff dimension.
- For the measures of Theorem 2 and large q the failure under (N1) follows at once from Shmerkin 2019, Lemmas 1.7 and 1.8, and C ⊂ E; we found this stated nowhere.
- New as far as we can tell, and elementary: the failure for q = 2 and for every fixed q > 1 under (N1); the failure under (N2). Expectations in print went the other way: "the homogeneity assumption is likely an artifact of the proof" (Shmerkin 2019, remark d) after Corollary 8.3, on slices).
- Relatives for a single measure: Usuki, arXiv:2501.13729, Theorem 1.7; Bárány–Kolossváry–Troscheit, arXiv:2509.07888, §1.2.2.
- Search (21 December 2026): citation lists of the source and of related papers, full texts of 399 arXiv works, web searches. The blind reconstruction searched independently (titles in five citation lists, keyword search in the full texts of 19 works). Not seen: the 2023 book of Bárány, Simon and Solomyak (only its table of contents).

## Open
(1) The question under (N3) without a Diophantine condition. By Shmerkin–Usuki, §7.1, (N3) suffices under the open set condition if all ratios are algebraic. For q = 2 and strong separation the inequality (M) of `constructor_A2.md`, Section 4, would suffice (one check). (2) The same without separation. (3) Which exact relations are harmful; for example, we cannot decide the ratios {1/3, 1/4} against {1/3, 1/5}. (4) The values of D(μ∗μ′) in the examples.

## Recorded
21 December 2026, 22:10 PT: sheet N188 (`problems/N188-dimension-of-convolutions-of-arbitrary-self-simi/`), index entry `/tmp/coord/yaml/N188.yaml`, `catalog/openness/G_prob_comb.md` (P058-Q1). No other sheet and no finished paper of the project quotes N188 or calls this question open. A paper on this result is in preparation (`paper/correlation-dimension-nonhomogeneous/`); it is not covered by this record, and it also uses statements that are listed above under "one check only".
