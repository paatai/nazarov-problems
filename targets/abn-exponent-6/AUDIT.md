Curated by Paata Ivanisvili

# AUDIT: target `abn-exponent-6` (problem N131; 30 December 2026, PT)

This target continues `targets/abn-exponent-4` and `targets/abn-exponent-5`. The texts were written by the constructors of N131 (lines A, D, E) and frozen for the readers in one version; every group was then read by a hostile auditor and by a blind reader who had only the statements. Times are PT. "Both checks" means: hostile audit and blind reconstruction. "(H)" is the hypothesis that A(S′,T′) ≤ ½|S′||T′| for all pairs with fewer components than the pair in question.

## Verdict: the main statements below are VERIFIED (both checks). N131 stays partial

* **Hulls up to 1.2 (part H2), computer-assisted.** If E, Σ are finite unions with |hull E| ≤ 1.2|E| and |hull Σ| ≤ 1.2|Σ|, then κ(E,Σ) ≤ π|E||Σ|, for any numbers of components; for all measurable sets of this kind C(E,Σ) ≤ C(ε)e^{(π+ε)|E||Σ|} (remark R1, checked by the second reader). For finite unions both checks, blind at level 1; the computer part of each of the two proofs was verified by at least two programs. This replaces the number 1.08 of `abn-exponent-5`.
* **One long component (part H2, Proposition 3).** Item (h) of the sheet holds without the two conditions on the gaps next to the long component. Both checks.
* **Pairs that are nearly intervals (part X).** (1) Intervals with small additional parts at bounded distances, any numbers of components. (2) Pairs with at most N components for which max u is close to the value ½|·| of an interval. In both cases κ(E,Σ) ≤ π|E||Σ|. The constructors proved this under (H), that is, for minimal counterexamples; **the blind reader proved it without (H)**, and this proof has a hostile audit of its own. So these are new classes of pairs for which the exponent is π.
* **Structure of a counterexample for finite unions (parts M, X).** Existence of an extremal pair, geometric decay of the measures of clusters, no long gaps, every group of components has at least its share. Both checks. These are statements on pairs that perhaps do not exist.
* **Tools (parts J, X).** Theorem J* (reflections with different ranges on the two sides), a sharp inequality for the flux of a Martin function and a thickening lemma, the removal of a part at a distance (decoupling). Both checks.

What is still open: question (A) for all other pairs of finite unions with at least three components each, and constants that are uniform for all measurable sets. See the last sections.

## Texts

Folder `audited/` in each part contains the texts that the readers had. The file `..._v2.md` contains the same text with the fixes of the hostile auditor, marked [FIX ...]. Every changed place was read again by a second reader (`second_reader.md`, 22:03–22:58 PT, with two follow-ups; no error in the mathematics; all his corrections are carried out).

| Part | Text (version 2) | md5 | Audited version | md5 |
|---|---|---|---|---|
| H2 | `H2_hulls_1_2/HULLS_12_v2.md` | 15f7f4f0a356f9d6d915f155e1470844 | `audited/HULLS_12_E.md` | c0affedd6a182c11bcb271bf93ff3cb9 |
| M | `M_minimal_pairs/MASS_CONTENTS_v2.md` | 4c1377d8ccf4b43819601deda226fa85 | `audited/MASS_CONTENTS_FINAL_D.md` | a3f0e7d5b5ecb76c1940522e86187a0e |
| M | `M_minimal_pairs/CLUSTER_GAPS_v2.md` | dd48ee85b8a0c058b936d35a33d5cbfb | `audited/CLUSTER_GAPS_FINAL_D.md` | dee61895dbc7e3cde5283e123502642a |
| M | `M_minimal_pairs/MINIMAL_PAIR_REDUCTION_v2.md` | 62bfa69f195acde656c1ed0a2742c505 | `audited/MINIMAL_PAIR_REDUCTION_FINAL_D.md` | 2c913e82ce8aaa0732c0010f97bb64f6 |
| J | `J_reflection_ranges/REFLECTION_RANGES_v2.md` | 0560830f65a93ad9c87dee53abd793eb | `audited/REFLECTION_RANGES_FINAL_A.md` | 19ba3bf8852a00f5ea49bce41a9bfd18 |
| J | `J_reflection_ranges/SHARP_THICKENING_v2.md` | 5c4ec56e429be3a4ac623812a353a502 | `audited/SHARP_THICKENING_FINAL_A.md` | 6551f426b12051251e1b6c7b2bfd3c20 |
| X | `X_extremal_pairs/DECOUPLING_v2.md` | dc23ce4c946f8f229f31d7297bedd433 | `audited/DECOUPLING_FINAL_D.md` | f2343d35125444de39678b61c0894336 |
| X | `X_extremal_pairs/SMALL_PARTS_v2.md` | ee181e0044f57e5dd96fb8aeb5cb971c | `audited/SMALL_PARTS_FINAL_D.md` | 8887b27dab8aebc4c384ff6bef9a147d |
| X | `X_extremal_pairs/NEAR_PAIRS_v2.md` | 991b714f9b58694d4328871f6a5dd4ab | `audited/NEAR_PAIRS_FINAL_A.md` | 1680eb49f8656fe71e8047fe18e3f798 |
| X | `X_extremal_pairs/EXTREMAL_PAIR_v2.md` | 97dd1d2e9ce1c7843b8909470f6237da | `audited/EXTREMAL_PAIR_FINAL_A.md` | 8a5dd8576724de611caf7e0ef5f887ec |
| X | `X_extremal_pairs/NEAR_PAIRS_WITHOUT_H_v2.md` | ddf8e978af257eea529b49721d17005a | `blind_reconstruction_near_pairs.md` (blind report) | a6d70366f304dadc5d9f93fd36ff2232 |

| Reports | Reader | Time | md5 |
|---|---|---|---|
| `H2_hulls_1_2/audit_hostile_hulls12.md` | hostile auditor | 20:46–21:10 | 6bc8aa6d7706dd0d2694c404825866c8 |
| `H2_hulls_1_2/blind_reconstruction_hulls12.md` | blind reader | 20:46–21:29 | c78485786b4d67bfc993aba42f25d789 |
| `M_minimal_pairs/audit_hostile_minimal_pairs.md` | hostile auditor | 20:46–21:03 | 5030c646e276e9bc2ca8d3e71226b8af |
| `M_minimal_pairs/blind_reconstruction_minimal_pairs.md` | blind reader | 20:46–21:04 | ffc04acb3d61c9d58f681a0578070820 |
| `J_reflection_ranges/audit_hostile_jstar.md` | hostile auditor | 20:46–21:17 | e943555a456d78c703efb75237453c62 |
| `J_reflection_ranges/blind_reconstruction_jstar.md` | blind reader | 20:46–20:54 | c7799710cea32809a58e12a08c5554e2 |
| `X_extremal_pairs/audit_hostile_near_pairs.md` | hostile auditor | 20:46–21:50 | 0c374ed6059970c018d9b74c4d5ca4a1 |
| `X_extremal_pairs/blind_reconstruction_near_pairs.md` | blind reader | 20:46–21:46 | a6d70366f304dadc5d9f93fd36ff2232 |
| `X_extremal_pairs/audit_hostile_without_H.md` | hostile auditor of the proof without (H) | 21:48–22:17 | 36457574e751be23d100b71eba87aef5 |
| `second_reader.md` | second reader of the changed places, of the remarks, of the sheet and of the programs in H2_hulls_1_2/code_integration | 22:03–22:58 | c3542abac9d5348522a4eab26c228a03 |

In the published copy of `blind_reconstruction_hulls12.md` one path of the reader's machine was removed (md5 of the original: 8efaa86b0c3a7a11498cc4071afdb101).

Statements for the blind readers: `blind_statements_*.md` in each part. No blind reader of this package needed level 2.

## Claims and verdicts

Notation of the texts: A(S,T) = κ(S,T)/(2π); u_T is the Martin function of T, m(T) = max u_T, d(T) = |T|−2m(T) ≥ 0 the defect; #S the number of components. A pair (S,T) of finite unions is *minimal* if A(S,T) > ½|S||T| and (H) holds.

| Statement | Hostile audit | Blind reconstruction |
|---|---|---|
| **H2.** HULLS_12, Theorem: both hulls ≤ 1.2 times the measures imply A(S,T) ≤ ½\|S\|\|T\| | valid with fix H1 (one definition); all computer claims verified again in interval arithmetic by an own program | proved, level 1; reduction to a statement on one set, own certificate in ball arithmetic |
| HULLS_12, Proposition 3: if S reaches at most α, β beyond the window J, 2α+β ≤ \|J\|, α+2β ≤ \|J\|, then A(S,T) ≤ \|T\|max_J u_{S∪J} for every finite union T | valid (cosmetic change C1) | proved, level 1 |
| HULLS_12, Lemmas 1, 2, 4, Proposition 5, (2.1)–(3.4), claims (Q0)–(Q2), (N2)–(N5) | valid, (N2) with H1 | own proof with other steps |
| **M.** MASS_CONTENTS, Theorem 1 (exceptional set with at most #S components), Corollaries 2, 3 (contents by mass in a minimal pair) | valid | proved, level 1 |
| CLUSTER_GAPS, Theorem 1 (gaps of a minimal pair) | valid with fix F1 (the case P = ∅) | proved, level 1, with the stated constants |
| MINIMAL_PAIR_REDUCTION, Lemma 1 (nested contents), Proposition 1′ (tail sums) | valid, Lemma 1 with fix F2 | proved, level 1; Lemma 1 without the additional hypothesis of F2 |
| MINIMAL_PAIR_REDUCTION, Theorem 2 (reduction of (A) to (G_m)) | valid with fix F3; **(G_m) is open** | **not in the list of statements** |
| **J.** REFLECTION_RANGES, Theorem J* | valid | proved, level 1, from Theorem P of `abn-exponent-4` |
| REFLECTION_RANGES, Corollaries 1–5 | valid, Corollary 4 with fix F1 if K is only a hull | **not in the list of statements** |
| SHARP_THICKENING, Theorem 1 (flux inequality, constant 1 optimal), Theorem 2 (thickening) | valid | proved, level 1, by a different proof |
| SHARP_THICKENING, formula (3.1) | valid | **not in the list of statements** |
| **X.** DECOUPLING, Theorem 1, Corollary 2 | valid | proved, level 1 |
| DECOUPLING, Corollary 3 | valid with fix F1 | **not in the list of statements** |
| SMALL_PARTS, Lemmas 1–3, 5 | valid | proved, level 1 (Lemma 5 in interval arithmetic) |
| SMALL_PARTS, Theorem, under (H) | valid with fixes F2–F4 | proved, level 1, **without (H)** |
| NEAR_PAIRS, Theorems 1, 2, under (H) | valid (F5) | proved, level 1, **without (H)** |
| NEAR_PAIRS, Theorem 3 (extremal pairs exist; (a), (b), (c)) | valid | proved, level 1 |
| the Theorem of SMALL_PARTS and Theorems 1, 2 of NEAR_PAIRS **without (H)**: `NEAR_PAIRS_WITHOUT_H_v2.md`, Sections 1.1, 1.2, 2.0–2.2, 2.4–2.6, 3.1–3.3 | **valid**, Theorem 2 with fixes E2, E6; separate hostile audit `audit_hostile_without_H.md`; the other fixes are editorial | this is the proof of the blind reader, level 1 |
| EXTREMAL_PAIR, Propositions 1, 2, Corollary 3 | valid (F6: wording) | proved, level 1 |
| EXTREMAL_PAIR, Proposition 4: each of (P1), (P2), (P3) would imply (A) | valid; **(P1), (P2), (P3) are open** | **not treated** |

The numerical sections and remarks of all texts are not part of the claims.

## Without the hypothesis (H)

The constructors' theorems SMALL_PARTS and NEAR_PAIRS, Theorems 1 and 2, have the hypothesis (H). So they say that certain pairs are not minimal counterexamples. The blind reader found a proof that does not use (H) (`X_extremal_pairs/NEAR_PAIRS_WITHOUT_H_v2.md`, Proposition M in Section 2.5; this is the blind report with the fixes of its audit). The difference: a far part R of S is not removed at the price of its content, for which one needs (H), but at the price of the size of the transform of F·1_R outside of tT. This size is at most exp(2πt(.471|R|+…)), and .471 < ½. Contents are needed only up to constants, and for this Nazarov's inequality is sufficient. The result:

1. *For every X there is η_0(X) > 0:* if K, K′ are components of S, T, |K| = |K′| = 1, S ⊂ K+[−X,X], T ⊂ K′+[−X,X], |S∖K| ≤ η_0, |T∖K′| ≤ η_0, then A(S,T) ≤ ½|S||T|−.005(f+f′), f, f′ = the measures of the parts at distances > 1/2000. η_0 does not depend on the numbers of components.
2. *For every N there is η_*(N) > 0:* if #S+#T ≤ N, |S| = |T| = 1, d(S), d(T) ≤ η_*(N), then A(S,T) ≤ ½, with equality only if S and T are intervals.

Checks of this proof: a hostile audit of its own by another reader (`X_extremal_pairs/audit_hostile_without_H.md`, 21:48–22:17 PT): VALID in all parts, Theorem 2 of NEAR_PAIRS with the fixes E2 and E6 (one line each, no estimate changes); the other fixes are editorial; E1–E7 are carried out in `NEAR_PAIRS_WITHOUT_H_v2.md`. His answers to the two main questions: (H) is used nowhere; η_0 depends on X only, η_*(N) on N only. He remarks that (H) was known for #S+#T ≤ 6, by the theorem on two intervals (`abn-exponent-4`), because then every pair with fewer components contains a set with at most two components; so for Theorems 1, 2 of NEAR_PAIRS the new form says more from #S+#T = 7 on. The integrator read Sections 2.5, 2.6 and 3.1–3.3 line by line, too, and found no error and no use of (H).

## Fixes of the hostile audits (all carried out in version 2 with the texts of the auditors)

No theorem was changed.

* **H1 (HULLS_12), necessary.** Ξ(e) was defined as an infimum that is at least 9·10⁻⁴ for every e > 0; with this definition the claim (N2) is false for e < 10⁻²⁴⁰. For e ≤ 10⁻¹⁴ one has to put Ξ(e) = 8e^{2/3}, and this is what the proof "by hand" in the text gives. C1 (β = 0 in Proposition 3), C2 (a gap in the exact middle), C3, C4 (verification of the computer claims, size of a constant): cosmetic. C5: the heads of two programs name a claim (N1) and another text; the programs are unchanged.
* **MC-F1 (CLUSTER_GAPS):** the case that {u_T ≥ v} is empty. **MC-F2 (MINIMAL_PAIR_REDUCTION, Lemma 1):** the hypothesis is made for small thickenings of K_i, too; the proof of the blind reader does not need this. **MC-F3:** a new text of the rule (K5), so that the open statement (G_m) depends on S only. F4 to F6: cosmetic, and a remark.
* **JS-F1 (Theorem J*, Corollary 4):** if K is only the hull of several components, the comparison is true for the bounds of the theorem, not for the exponents themselves (counterexample in the audit). C1: four printed numbers belonged to another length. C3, C4 (thickening): an exact definition of the function M, credit to Volberg and Yuditskii. C2, C5: remarks.
* **NP-F1 (DECOUPLING, Corollary 3):** a missing condition r+ε < R+½. **NP-F2, F3, F4 (SMALL_PARTS):** β_k ≤ Y is stated and proved; ≤ in the definition of g; uniformity in the point x_1. **NP-F5 (NEAR_PAIRS, Lemma 3):** isolated points. **NP-F6 (EXTREMAL_PAIR):** "every end point has the same force" is replaced by the two inequalities that are proved.
* *Changed by the integrator:* in the proof of Theorem 3 of NEAR_PAIRS a quotation of a text that has no check (HEAVY_PIECES, Lemma 1) is replaced by Lemma 1(a) of SMALL_PARTS, which gives the same bound.
* *Three remarks of a reader of the same line (30 December; entered here on 31 December 2026, 15:00 PT; the texts are not changed, and no theorem is concerned).* (1) `X_extremal_pairs/SMALL_PARTS_v2.md`, "The expectation", case p_k < ¼: for x_1 ≠ 0 the term P(q)−P(p) in the middle needs the factor 1/(1−2|x_1|). The bound at the end stays, because P(q)−P(p) ≤ (2/π)(q−p)^{1/2} and x_1 is close to 0. (2) `X_extremal_pairs/DECOUPLING_v2.md`, first paragraph: 2ε = (2/π)c/dist(x,S_1) has to be read as a limit from above, for S_1 on one side of x (2ε is larger than this number, and as close to it as one likes); Theorem 1 and the paragraph "The size of ε" say it correctly. (3) The same text, "Compare the gain": the fraction C/(πd) is right if T is an interval and |S_0| ≈ 1; in general it is at most C|S_0|·#T/(πd), where #T is the number of the components of T, because |T+[−ε,ε]| ≤ |T|+2ε·#T.
* *A remark of the author on the numerical Section 3 of `M_minimal_pairs/MINIMAL_PAIR_REDUCTION_v2.md` (30 December, 23:19 PT; entered here on 31 December 2026, 18:28 PT; the text is not changed, and no theorem is concerned).* The largest values of w/d(S) there are −.23 for sets with at most six further components and −.25 for clouds of tiny components (7 to 15 components). A later search came closer to 0: −.13 with 10 further components (w(S) = −.031, d(S) = .245), −.16 with 12, and −.08 with 14 (w(S) = −.020, d(S) = .246; a short search). Such a set has a long component, a second one of about a fifth of its length at a distance of about .4, and light pieces between and behind the two. The set with 10 further components is [0,1], [1.08177,1.10501], [1.22686,1.23332], [1.25227,1.27250], [1.33291,1.34975], [1.36042,1.37552], [1.40499,1.59092], [1.59672,1.60746], [1.61067,1.65575], [1.66514,1.66893], [1.69050,1.69800]. The contents can be bounded better: by the minimum over all partitions into clusters, and by Theorem 1 of `../abn-exponent-7/K_short_clusters/SHORT_CLUSTERS_v2.md`. Theorem 2 holds with every valid bound for the contents, so (G_m) should be used with these. Then the sets above are not critical any more, and the largest values found are −.18 with 10 and −.17 with 12 further components. For this entry the author's programs were run again at the sets that he had recorded, with the same values. No exception to (G_m) is known. But the numbers show no margin that is independent of the number of components, and a proof of (G_m) has to treat such chains.
* *An article that `X_extremal_pairs/audit_hostile_near_pairs.md`, Section 8, names for problem N130 as not read* was looked at on 31 December 2026, 18:28 PT. It is on another question and changes nothing for N130 or N131 (`catalog/openness/E1_uncertainty.md`, last line on P004-Q6).

## What the integrator did

1. Compared the statements of the readers with the texts; made the versions 2 with a program that checks that every changed passage occurs exactly once, so that nothing else is changed.
2. Repeated the computations of part H2 on another machine (30 December, 21:50–21:59 PT; outputs in `H2_hulls_1_2/code_integration/`): the interval program of the hostile auditor (15 seconds), all claims verified, the same numbers as in his report; the constructor's programs (6 minutes), the same table and the same numbers as in the frozen log. The programs and certificates of the blind reader are in his own store and were not accessible to the integrator; so they are not in this folder. Instead the integrator verified the computer part of the blind proof with own programs in interval arithmetic, written after the description in the report (`code_integration/`: `check_levels_X.c`, `phi_table.c`, `elimination.c`; `run_own_check.sh`, one minute): the six levels (X1)–(X6) agree with his five printed digits; an own table Φ (for λ_0 = .6944, 1.067 to 1.11 times the solution for one block for μ ≥ .005, as good as his) satisfies (Q0)–(Q2); the elimination of Section 4 closes for all 170 cells of D ∈ [.03,.2] with 390 boxes. Two controls (Φ larger by 30 %, hulls up to 1.3) are not closed, as it should be. The second reader read these programs (logic right) and tested them with weakened constraints.
3. Read the proof without (H), see above.
4. Compared Proposition 3 of HULLS_12 (and Statement 1 of the blind report) with item (h) of the sheet: the hypotheses (W2) on the gaps in Corollary W1 of `../abn-exponent-4/R_reflection/weighted_reflection.md` are not needed. The sheet is changed accordingly.
5. In the programs only first lines and absolute paths of the readers' machines were changed; five helper modules of the constructor were added to `J_reflection_ranges/code_constructor/`. No proof in the parts M, J, X uses a program, except for Lemma 5 of SMALL_PARTS (a table of 16 values; certified by the blind reader in interval arithmetic; not needed for the proof without (H)).

## Remarks of the integrator

**R1. Uniform constants for short hulls.** *For every ε > 0 there is C(ε) with C(E,Σ) ≤ C(ε)e^{(π+ε)|E||Σ|} for all measurable E, Σ of finite measure with |hull E| ≤ 1.2|E|, |hull Σ| ≤ 1.2|Σ|.* Proof. Scale to |E| = 1, |Σ| = T; for bounded T use Nazarov's inequality. By the reduction to finitely many intervals (its proof is on the sheet) E may be replaced, at the cost of a factor Ce^{2ε′T}, by the union E* of those intervals of a grid of mesh c = c(ε′) in which E has a density of more than 1−ε′; c may be taken as small as we like, and |E*| ≤ 1+2ε′. Add to E* further intervals of the grid that meet hull E until the measure is at least 1+2c, or until all of them are taken; in the second case we get an interval. The new set E** has |hull E**| ≤ 1.2+2c ≤ 1.2|E**| in the first case and |hull E**| = |E**| in the second one, |E**| ≤ 1+2ε′+3c. The same for Σ with exchanged roles, with a grid of mesh cT. So C(E,Σ) ≤ C′e^{4ε′T}C(E**,Σ**), and up to translations and the factor T there are only finitely many pairs (E**,Σ**). For each of them the theorem of part H2 gives log C(E**,Σ**) ≤ (π(1+2ε′+3c)²+ε′)T for large T. ∎ (Read line by line by the second reader: valid.)

**R2. Which sets are good.** (Definition in `../abn-exponent-5/AUDIT.md`: lim_{h→0+} sup_T A(G+[−h,h],T)/|T| ≤ ½|G|.) To the list there (unions of two intervals; components of at least a quarter of the length; equal lengths and equal gaps; class (e) of the sheet) one can add the sets of class (h) in its new form: if 2e_R+e_L ≤ l and 2e_L+e_R ≤ l hold for S, then they hold for S+[−h,h], with l+2h in the place of l and the same e_R, e_L. (Second reader: valid.)

**R3. Minimal pairs.** Property (iv) of the theorem on minimal pairs on the sheet (a group R of components with content β has β > ½|R||T|) is stated in NEAR_PAIRS and EXTREMAL_PAIR for extremal pairs. For every minimal pair it follows from the same line: ½|S||T| < A(S,T) ≤ β+A(S∖R,T) ≤ β+½|S∖R||T|. (Second reader: valid.)

**R4. Hulls of minimal pairs.** By part H2 at least one of the two hulls of a minimal pair is longer than 1.2 times the measure; by the theorem on two intervals (`abn-exponent-4`) both sets have at least three components; by "Without the hypothesis (H)" max{d(S)/|S|,d(T)/|T|} > η_*(N). (Second reader: valid.)

## Not audited, not claimed

* **(FC), question (A) of the sheet, is not proved.** (G_m), (P1), (P2), (P3) are open statements; each of them would be sufficient.
* One check only (hostile audit): MINIMAL_PAIR_REDUCTION, Theorem 2; Corollaries 1–5 of Theorem J*; formula (3.1) of SHARP_THICKENING; DECOUPLING, Corollary 3; EXTREMAL_PAIR, Proposition 4; SMALL_PARTS, Proposition 4, and NEAR_PAIRS, Lemmas 3 and 4 (steps of the first proofs). They are not on the sheet.
* One reader only: the remarks in Section 4 of `audit_hostile_without_H.md` (a version for compact sets, the size of η_0), and the additional results in Section 7 of `audit_hostile_near_pairs.md` (η_* independent of N if one of the two hulls is bounded; η_*(N) ≥ c/(N log 2N); a bound for contents without hulls; the sufficient statement (W)). They are not on the sheet.
* GEOMETRIC_REDUCTION (`M_minimal_pairs/quoted/`) has no check of its own. Only its definitions and the steps (i)–(iii) of its proof are used, and the hostile auditor of part M checked them there. Its Section 3 is numerical.
* The number 1.2 is not optimal. The numbers η_0(X), η_*(N) are not explicit.

## What this means for the question

For pairs of finite unions the exponent π is now known, besides the classes in which one set is special and the other one arbitrary, for all pairs with both hulls at most 1.2 times as long as the measures and for all pairs that are nearly intervals in the two senses above. A counterexample to (A) with the smallest number of components, if there is one, can be chosen extremal; it has no long gaps, its clusters have geometrically decreasing measures, at least one hull is longer than 1.2 times the measure, and not both sets are close to intervals. Everything else in (A) is open. For arbitrary measurable sets nothing new is claimed here except for R1; the list of what is missing for κ* = π is unchanged (Section 3.6 of the sheet).

## Known and new

*Known, used here:* Nazarov's inequality; the theorem on one interval; the tools of `abn-exponent-4` and `abn-exponent-5`; polarization (Dubinin, Betsakos, Brock and Solynin); the L² theorem of Hörmander for ∂̄; the obstacle problem with the Lewy–Stampacchia inequality; the theorem of Boole; standard facts on the Cauchy process. *Related:* if an external field is convex on an interval, the support of the equilibrium measure meets this interval in an interval (Mhaskar and Saff; Saff and Totik, Logarithmic potentials with external fields, Chapter IV; D. Benko, Acta Sci. Math. (Szeged) 70 (2004), 35–55); positivity sets of fractional obstacle problems with quadratic forcing (S. Kitano, arXiv:2609.00703); quotients of harmonic measures and Martin functions in Denjoy domains (A. Volberg, P. Yuditskii, arXiv:1406.7737); existence of optimal sets for the concentration problem of Donoho and Stark (F. Nicola, F. Riccardi, P. Tilli, arXiv:2607.20965); one interval against a measurable set, exact inequality (L. D. Abreu, M. Speckbacher, arXiv:2607.19192, quoted on the sheet) and its stability (D. Zelent, arXiv:2610.01299).

*New as far as we can tell* (short searches of the hostile auditors on 30 December 2026): the theorems named in the verdict. If a reader knows an earlier source, it should be added here and on the sheet.

## Names in the texts

"Line A, C, D, E" are the names of the constructors in the working notes. File names in the texts: see the first paragraph of each text. Folder names such as `../energy/`, `../one_set_D/`, `../one_set_E/`, `code_D/` belong to the working notes and do not exist here.

## Recorded

30 December 2026, 23:05 PT. Published at 23:00 PT in commit 6e33c1498, with the sheet N131 (tex and pdf). Entered: `problems.yaml` (N131), `catalog/openness/E1_uncertainty.md` (P005-Q1), `PROGRESS.md`, `STATE.md`, `catalog/recheck/LOG.md`, pointers in `targets/abn-exponent-4/STATUS.md` and `targets/abn-exponent-5/STATUS.md`. N131 stays **partial**, literature status STILL OPEN; no count changed.
