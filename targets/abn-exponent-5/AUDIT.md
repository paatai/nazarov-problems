Curated by Paata Ivanisvili

# AUDIT: target `abn-exponent-5` (problem N131; 30 December 2026, PT)

This target continues `targets/abn-exponent-4`. All texts were written by the constructors of N131 (lines A, B, D, E, M, T) and frozen for the readers in one version; every part was then read by a hostile auditor and by a blind reader who had only the statements. Times are PT. "Both checks" means: hostile audit and blind reconstruction.

## Verdict: the main statements below are VERIFIED (both checks). N131 stays partial

* **Short hulls (part H), computer-assisted.** If E, Σ are finite unions with |hull E| ≤ 1.08|E| and |hull Σ| ≤ 1.08|Σ|, then A(E,Σ) ≤ ½|E||Σ|, that is κ(E,Σ) ≤ π|E||Σ|, for any numbers of components. Both checks; each reader has an own rigorous computation.
* **Far parts (part G).** The union of a good set and an interval, or of two good sets, at a large distance is good. Both checks. Also: a multiplier with small spectrum that removes a part of a set, and a thickening lemma that does not depend on the number of components.
* **Removal (part T).** Lemmas for all measurable sets of finite measure that bound the content of small clusters by their own measure. Both checks for T1, T2, T4, T5, T6, T8.
* **An implication for all measurable sets (part V, Theorem U18).** If (MS) and (FC) are true, then the exponent is at most π+ε for all pairs with a range of scales up to exp(T^c). Both checks. **(MS) and (FC) are not proved.** So this is not a result on κ* without hypotheses.

What is still open: question (A) = (FC) for all pairs of finite unions with at least three components each, and constants that are uniform in the numbers of components. See the last sections.

## Texts

Folder `audited/` in each part contains the texts that the readers had. The file `..._v2.md` contains the same text with the fixes of the hostile auditor, marked [FIX ...].

| Part | Text (version 2) | md5 | Audited version | md5 |
|---|---|---|---|---|
| G | `G_far_unions/THICKENING_v2.md` | 9eec4e7646b827523e7669399f2c8723 | `G_far_unions/audited/THICKENING_FINAL_A.md` | dd94552d74e0f97276622b2f6b487d86 |
| G | `G_far_unions/MULTIPLIER_v2.md` | 4d7824b8c372dc3e45e2fa9a3778dc4c | `G_far_unions/audited/MULTIPLIER_FINAL_D.md` | 2c5d72e4a5a88f5e141ea4f95fa60c43 |
| G | `G_far_unions/FAR_UNION_v2.md` | c8446a64abb969daadcb7b102ba03791 | `G_far_unions/audited/FAR_UNION_FINAL_D.md` | 3d14589486991c4a14b8d15785429375 |
| G | `G_far_unions/ANY_PARTNER_v2.md` | ec3dc68bc827aa5dc01379d1a1df9b3c | `G_far_unions/audited/ANY_PARTNER_FINAL_D.md` | cfa1ab8949c3bafda3b817ccb6c4e731 |
| G | `G_far_unions/NEAR_MIRRORS_v2.md` | ae0f05eb4bf3c611f9c3913dbc6393bb | `G_far_unions/audited/NEAR_MIRRORS_FINAL_A.md` | dac6f6dfa8a4090f042deaecfc3e2849 |
| H | `H_short_hulls/FEW_COMPONENTS_v2.md` | 783125026d1f13a3379c98239cf3d2b1 | `H_short_hulls/audited/FEW_COMPONENTS_E.md` | d5a59fa63e8cc3134e85dc86d25ae510 |
| H | `H_short_hulls/TWO_NUMBERS_v2.md` | 910ae28675ef7b35599c93b8d8a82f33 | `H_short_hulls/audited/TWO_NUMBERS_E.md` | 9c222ea336ca94a74d4ef77716f70135 |
| H | `H_short_hulls/LEVELS_ONLY_v2.md` | 7819995c9ee30675b97a0873690aba86 | `H_short_hulls/audited/LEVELS_ONLY_E.md` | 595d1ca30366d9a030159035271085f9 |
| H | `H_short_hulls/SHORT_HULLS_v2.md` | cd689fb4bf133c0badda17b104ade650 | `H_short_hulls/audited/SHORT_HULLS_E.md` | 1dadd2f1725574e56588799310c8712d |
| T | `T_removal/REMOVAL_T_v2.md` | 5603ae7dcbac6ff21254a9194b281859 | `T_removal/audited/constructor_T.md` | a1214fc47d5467772dbfc466a9fa53c5 |
| T | `T_removal/REMOVAL_M_v2.md` | d48b2e3dab30e6db6784fbc4e1dcdb94 | `T_removal/audited/constructor_M.md` | ea7399fce7d6a967f8c27e300e6699d6 |
| V | `V_uniformity_2/UNIFORMITY_2_v2.md` (Sections 10, 12) | eae5c6ed5a6537705ec4398d6345d353 | `V_uniformity_2/audited/uniformity.md` | cf1a2995e82892ba447740ad400c12e5 |

| Reports | Reader | Time | md5 |
|---|---|---|---|
| `G_far_unions/audit_hostile_D3.md` | hostile auditor | 18:20–18:41 | fafad37a06c8dc11b21ef79318f5923c |
| `G_far_unions/blind_reconstruction_D3.md` | blind reader | 18:19–18:47 | 2bc39ce64e7efce68fe48f5f645bc6c5 |
| `H_short_hulls/audit_hostile_E3.md` | hostile auditor | 18:19–19:02 | 20298696464b57893044d526aa433c8c |
| `H_short_hulls/blind_reconstruction_E3.md` | blind reader | 18:20–19:40 | c405a8a5ff2d91121a3087e909aaf23a |
| `T_removal/audit_hostile_T.md` | hostile auditor | 18:19–18:44 | 4969d260781d31082aaf486317097514 |
| `T_removal/blind_reconstruction_T.md` | blind reader | 18:19–18:34 | 60f007b7813cd3e6e9fb80fe9e3011c1 |
| `V_uniformity_2/audit_hostile_U18.md` | hostile auditor | 18:19–18:56 | 9ff777d6767dd51b92db3e7be7698a43 |
| `V_uniformity_2/blind_reconstruction_U18.md` | blind reader | 18:20–18:57 (U18), 19:42–19:48 (U17, level 2) | e28de8e792a83f326552a60d1e00008f |

Statements for the blind readers: `blind_statements_*.md` (level 1) and `blind_level2_E2.md`, `blind_level2_E3.md` (part H: hints that were given after the work on level 1) in each part. For Lemma U17 the level 2 input was `T_removal/blind_statements_T.md` and `T_removal/blind_reconstruction_T.md`.

## Claims and verdicts

Notation of the texts: A(S,T) = κ(S,T)/(2π); u_T is the Martin function of T; the *level* of a component K is 2 max_K u_T; a finite union G is *good* if lim_{h→0+} sup_T A(G+[−h,h],T)/|T| ≤ ½|G|. "Level 1": proved from the statements alone; "level 2": proved after hints.

| Statement | Hostile audit | Blind reconstruction |
|---|---|---|
| **G.** Thickening lemma: \|P+[−δ,δ]\| ≤ \|T\|v/(v−K_0δ) for P = {u_T ≥ v}, any number of components of T | valid | proved, level 1, with the better constant 2 instead of K_0 < 3.711 |
| MULTIPLIER, Theorem 1 (a part C ⊂ [m−c,m+c] is removed at the price ψ, spectrum enlarged by γ) | valid (one wording, M4) | proved, level 1 |
| MULTIPLIER, Corollary 2 (with a reflection) | valid | proved, level 1, for S_0 = one component |
| MULTIPLIER, Lemma 3 (outer points) | valid with fix M1 | proved, level 1, from the reflection theorem |
| MULTIPLIER, Corollary 4 | valid with fix M2 | not in the list of statements |
| ANY_PARTNER, Lemma 1, Theorems 2, 3, Corollary 4 | valid, Theorem 2 with fixes AP1, AP2 | **none** (the removal step is also in Proposition 4.1 of the blind report) |
| FAR_UNION, Lemmas 1–3, Theorems A, A′, B: good ∪ far interval, good ∪ far good set | valid (FU1 cosmetic) | Lemma 2, Theorems A, A′, B proved, level 1, from Theorem 1 of part D of `abn-exponent-4` |
| NEAR_MIRRORS, Theorem J⁺⁺, Corollaries 1, 2 | valid | **none** |
| **H.** FEW_COMPONENTS: levels are Laplace transforms of positive measures in the gaps; reduction to few components | valid | Theorems 1, 3, Corollary 4 proved, level 1 |
| TWO_NUMBERS, Theorems 1, 2 | valid | not in the list of statements |
| LEVELS_ONLY, Theorem 1: 2max u_S ≤ M\|S\| and \|hull S\| ≤ H\|S\| imply A(S,T) ≤ ½\|S\|\|T\| for every finite union T; nine pairs (M,H), and (.89,1.08), (.90,1.06) | valid with fixes F1–F3; all eleven pairs in interval arithmetic. **Version 1 was not a complete proof** | proved, level 2, for (.89,1.08) only, in ball arithmetic |
| **SHORT_HULLS, Theorem: both hulls ≤ 1.08 times the measures imply A(S,T) ≤ ½\|S\|\|T\|** | valid with fixes F4–F6; F4 is necessary | proved, level 2, with an own certificate |
| **T.** T1, T2 (splitting a pair), T4, T5 (removal of light clusters), T6 (light clusters next to one long one), T8 (two classes of clusters) | valid, T8 with fixes TF1, TF2 | proved, level 1 |
| T7, T9 (corollaries of T6, T8), T10 | valid | not in the list of statements |
| M: Lemmas 1, 2, 3, 5; Theorem 4 (transfer from the circle to the line, **if** (DR) holds) | valid, Lemma 3 with MF1, Lemma 5 with MF2; Theorem 4 valid as an implication. (DR) as a statement about all pairs on the circle is false (resonant pairs, counterexample in the text); the proof needs it for generic v, θ only, and this is open | **none** |
| **V.** Lemma R′, Proposition U15 | valid | **none** |
| Theorem U16 (**if** (FC) holds) | valid with fix V1 | **none** |
| Lemma U17 (content of a short cluster near a long one) | valid with fix V2 | proved, level 2 (19:42–19:48; input: statement and blind proof of T6) |
| **Theorem U18: (MS) and (FC) imply the exponent π+ε for pairs with a range of scales ≤ exp(T^c)** | valid with fixes V3–V8, as an implication; (MS) is open (V9) | proved, level 1; a weaker form (MS*) suffices |

The numerical sections of all texts (tables, examples, "[numerical]") are not part of the claims.

## Fixes of the hostile audits (all carried out in version 2 with the texts of the auditors)

No theorem was changed. Important are F1–F6; without them the text of part H was not a complete proof.

* **F1–F3 (LEVELS_ONLY).** The programs of version 1 used monotonicities in the lengths that had been tested only. *Closed* by Lemma A (if mass is moved from the middle block to an outer block that stays shorter, the level of the middle block does not increase; proof by polarization) and by boxes for the other parameters; the whole computation was repeated by the auditor in interval arithmetic for all pairs.
* **F4 (SHORT_HULLS).** Version 1 used that one outer block helps the long block more than two blocks with the same total length. *This is false for extremely small gaps:* the blind reader found a counterexample (4.4 of his report), and the auditor had marked the step as not proved. Now all splittings are admitted in the definition of G*.
* **F5** (≤ instead of < for an infimum); **F6** (the inequality (Q4) by hand for e ≤ 2·10⁻⁵, in interval arithmetic above; before only floating point).
* **M1, M2 (MULTIPLIER).** Lemma 3: the reflection is used for thickened sets, one missing step. Corollary 4: uniformity near the end points of K. **M3, M4:** heading of a numerical table; wording.
* **AP1, AP2 (ANY_PARTNER).** A reference for a_0 ≤ C|S_0| (Nazarov's inequality); uniformity near the end points. **FU1:** cosmetic.
* **TF1, TF2, C1–C3 (part T).** Order of the constants in T8; exact relation of T8 to T6; three short additions. **MF1, MF2, C4 (M).** Existence of the minimizer with compact support; how a multiplier on the circle is used on the line; an addition.
* **V1, V2 (part V).** One line each in U16 and U17. **V3–V8 (Theorem U18).** V3: the range of scales is measured relative to |S| and |Σ| (otherwise the repetition stops after the first round); V5: order of filling and thickening; V8: the product |S||Σ| stays large in all rounds; V4, V6, V7: precise wording. **V9:** the header now says that U18 is an implication.

## What the integrator did

1. Compared each statement of the readers with the texts, word for word; made the versions 2 with a program that checks every place of a change (`[FIX ...]`), so that nothing else is changed. Only the first paragraphs ("Version 2 ...") and remarks marked "Integrator" are new.
2. **Repeated both rigorous computations of part H on another machine** (30 December, 19:45–19:56 PT; outputs in `H_short_hulls/code_integration/`):
   * the hostile auditor's `verify.sh` (interval arithmetic, 5 minutes): all eleven pairs (M,H) "PROVED", (Q4) in all 281 cells; the output agrees with his `results.txt` line by line, times excepted;
   * the blind reader's `verify_ball.py` (ball arithmetic, 5 minutes): conditions (C0), (C1)(i)–(iii) for 121 + 1651 + 112916 + 34209 levels, no failure; `final_ball.py`: (1) contradiction in round 8, 118 levels; (2) 84 + 16 cells, 959 levels, no failure, the same margins as in the report.
   The two computations use different closure conditions, different tables and different arithmetic. The numbers were not compared with each other.
3. Ran the short programs of the readers in the parts T and V again (no difference to the reports). Changed in the programs only: first lines, absolute paths of the readers' machines.
4. Read the level 2 proof of Lemma U17 (it was finished while this package was made) and checked the arithmetic of its last step.

## Remarks of the integrator (short, one reader only)

**R1. Uniform constants for short hulls.** *For every ε > 0 there is C(ε) with C(E,Σ) ≤ C(ε)e^{(π+ε)|E||Σ|} for all measurable E, Σ of finite measure with |hull E| ≤ 1.08|E|, |hull Σ| ≤ 1.08|Σ|.* Proof. Scale to |E| = 1, |Σ| = T; for bounded T use Nazarov's inequality. By the reduction to finitely many intervals (its proof is on the sheet; it is used in the same way in Proposition 13 of `near_intervals.md` in `abn-exponent-4`), at the cost of a factor Ce^{ε'T}, E may be replaced by the union E* of the intervals of a grid of mesh c = c(ε') in which E has a density of at least 1−ε'; c may be taken as small as we like. Add to E* further grid intervals that meet hull E until the measure is at least 1+2c, or until all of them are taken; in the second case we get an interval. In both cases |hull| ≤ 1.08+2c ≤ 1.08 × measure, the measure is at most 1+2ε'+3c, and the number of components is bounded. The same for Σ with exchanged roles. After a translation both sets are unions of intervals of a finite grid in an interval of relative length 1.2; enlarge them to one of finitely many shapes in the same way, and apply the theorem to these finitely many pairs of shapes with τ → ∞. C(E,Σ) increases with both sets. ∎

**R2. Which sets are good.** Intervals, unions of two intervals, unions with components of at least a quarter of the total length, unions of intervals of equal lengths with equal gaps, and the sets of class (e) of the sheet are good: for small h the set K+[−h,h] belongs to the same class. For a good set G and every measurable E of finite measure C(E,tG) ≤ C(ε,G)e^{(π+ε)|E|t|G|}, uniformly in E, by Lemma 23 of `many_intervals.md` in `abn-exponent-4`.

**R3.** The inequality for the multiplier on the sheet (χ ≤ e^{πt(ψ−β)} on G, ≤ e^{πtψ} elsewhere) is part (b) of the proof of Theorem 1 of MULTIPLIER: −v ≤ −V_0 = ψ.

**R4. A correction to a report.** The header and the last lines of `V_uniformity_2/audit_hostile_U18.md` say that Sections 1–9 and 11 of the text had been audited before. This is right for Sections 1–8 (part U of `abn-exponent-4`) but not for **Section 9 (Theorem U14: blind reconstruction only, no hostile audit)** and **Section 11 (Lemma M: read, no verdict)**. Both are not used here, and not on the sheet.

**R5.** The statement (MS) on the sheet is the reading of the blind reader (1.0 of his report, class 𝒫_R, T ≥ p^{40}). It does not change under scaling and agrees with the text after V3.

## Not audited, not claimed

* **(FC), question (A) of the sheet, is not proved**, and (MS), (MS*) are not proved. (DR) in the text M of part T is false as a statement about all pairs and open for generic ones, so Theorem 4 there gives no result at present.
* One check only (hostile audit): ANY_PARTNER, NEAR_MIRRORS, TWO_NUMBERS, MULTIPLIER Corollary 4 (part G, H); T7, T9, T10 and all of M (part T); Lemma R′, U15, U16 (part V). They are not on the sheet.
* No verdict: Lemma T11, Corollary T12, Section 9 (U14, blind reconstruction only) and Section 11 (Lemma M) of the uniformity text. The hostile auditor of part V proved some additional statements (weaker forms of (MS), Lemma F, a larger class of measurable sets, 4.1); they have one reader only.
* Seven further texts of the lines A and D in the frozen version (extremal pairs, heavy pieces, near pairs, decoupling, good sets, separated sets, small parts) have no report and are not contained here.
* The remarks R1–R5 above have one reader only. R1 is on the sheet and is called a remark there.
* The nine other pairs (M,H) of LEVELS_ONLY have one rigorous computation (the auditor's, repeated by the integrator); only (.89,1.08) has two independent ones. Only this pair is used for the theorem on short hulls and on the sheet.
* The numbers 1.08, 2, 4, 8, 10 are not optimal. No attempt was made to improve them.

## What this means for the question

For pairs of finite unions the exponent π is now also known if both sets nearly fill their hulls, with an explicit bound that does not depend on the numbers of components. So a hypothetical pair with a larger exponent is not close to a pair of intervals: at least one of its sets has a hull longer than 1.08 times its measure. Part G reduces question (A) further: far parts of comparable size can be separated. For arbitrary measurable sets part V says which removal lemma would be sufficient, if (A) is given; part T contains the strongest removal lemmas that are proved. N131 stays partial.

## Known and new

*Known, used here:* Nazarov's inequality; the theorem on one interval (Tikhonov–Yuditskii's sharp Remez inequality) and the results of `abn-exponent-4`; Martin functions and the fractional Laplacian (−Δ)^{1/2}; subharmonic multipliers with Hörmander's estimate; the elliptic integral of an obstacle with two points; polarization (compare Betsakos, Trans. Amer. Math. Soc. 2003, for stable processes) and Beurling's shove theorem as relatives of the monotonicity in the gaps; Brascamp–Lieb–Luttinger; the large sieve (Selberg, Montgomery–Vaughan); Kato's inequality; the obstacle problem with the Lewy–Stampacchia inequality; Poisson–Jensen estimates. The exponent ½ for one long neighbour is the square root behaviour of a Martin function at the end of an interval.

*New as far as we can tell* (a short search by the hostile auditor of part G on 30 December 2026, no other search): the theorem on short hulls; the reduction of inequalities for levels to few components; the theorem on far unions; the use of a multiplier for the removal of a part of a set; the thickening lemma; the removal lemmas; the implication U18. If a reader knows an earlier source, it should be added here and on the sheet.

## Names in the texts

"Line A, B, C, D, E, M, T" are the names of the constructors in the working notes. File names in the texts: see the first paragraph ("Version 2") of each text. Folder names such as `../energy/`, `../one_set_D/`, `code_D/` belong to the working notes and do not exist here.

## Recorded

30 December 2026, 20:37 PT. Published at 20:10 PT in commit d98966856, with the sheet N131 (tex and pdf). Entered: `problems.yaml` (N131), `catalog/openness/E1_uncertainty.md` (P005-Q1), `PROGRESS.md`, `STATE.md`, `catalog/recheck/LOG.md`, a pointer in `targets/abn-exponent-4/STATUS.md`. N131 stays **partial**, literature status STILL OPEN; no count changed.
