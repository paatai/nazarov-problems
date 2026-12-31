Curated by Paata Ivanisvili

# N131, package "abn-exponent-6": second reading of the changed places

STATUS: FINAL, 30 December 2026, 22:16 PT (started 30 December 2026, 22:03 PT); follow-up FINAL, 30 December 2026, 22:21 PT (section "Follow-up"); second follow-up FINAL, 30 December 2026, 22:57 PT (section "Second follow-up" at the end)

**Result.**
- *Task 1:* in all ten texts every difference is the top paragraph or a marked passage. All fixes agree with the texts of the hostile auditors and are right in their places. The replacement of HEAVY_PIECES by Lemma 1(a) of SMALL_PARTS is right. The remark on 4.1 of the blind report is right. One false sentence on programs in two top paragraphs (N1, corrected meanwhile).
- *Task 2:* R1 VALID, R2 VALID, R3 VALID, R4 VALID.
- *Task 3:* every statement on the sheet agrees with its source: hypotheses, constants, conditions, attributions of checks. One false word in the idea of a proof (N2). Some wordings (W1 to W10).
- No serious error.

Short names: K = integration/n131v6; T6 = K/targets/abn-exponent-6; the sheet = K/problems/N131-.../problem.tex.
A(S,T) = kappa(S,T)/(2 pi); d(S) = |S| - 2 max u_S.

## Task 1. The changed places in the ten texts "_v2"

**Method.** The files in `audited/` are identical with the frozen files that the readers had (compared byte by byte). Every text "_v2" was compared with its audited text, first by lines, then word by word. Result: every difference is the paragraph at the top or belongs to a marked passage. The only unmarked change is a deletion in the proof of Lemma 1 of MINIMAL_PAIR_REDUCTION ("for K_i (stable under small thickenings, as always)"); it belongs to the fix F2 and is right.

| place | what I checked | result |
|---|---|---|
| HULLS_12, H1, definition of Ξ for e ≤ 10^{−14} (Section 3) and Section 5 (iii) | text = text of the auditor. (3.2) again with m = 2e_1 ≤ 2·10^{−14}, g ↓ 100e_1: 1/M_T−1 = e(J′)+(Γ(J′)−η) ≤ 201e_1+3.1(2e_1)^{2/3} ≤ 4.93e_1^{2/3}. The jump at 10^{−14} is upwards (3.7·10^{−9} < 9.3·10^{−4}), so Ξ is nondecreasing. (3.4) follows from (3.2) as before; (N2) for e ≤ 10^{−14} is (iv); (N5) is used only for e_1 > e_* | right, necessary, placed at the right point |
| HULLS_12, C1 (β = 0) | α ≤ ½; A′ = ε needs x_1 ≤ X−ε/2. x_1 < X gives x = x_1; x_1 = X−ε/2 gives x ≥ max{X−ε/2, α−X+ε/2}. So all x ≥ 0 except x = X for α = ½. The points x < 0 come from the next sentence of the text | right; the words "x ≥ 0" of the integrator are right and better than the text of the auditor |
| HULLS_12, C2 | mirror image: the gap in the exact middle is the innermost right gap of S and of the image, so y̌ ≥ x > y ≥ x̌ | right |
| HULLS_12, C3, C4 | same text; the last sentence of C4 (rounding, `code_audit/hull12_iv.c`) is from Section 5.3 of the audit. (N2) was computed for e ≥ 10^{−14} only | right (wording W1) |
| HULLS_12, top paragraph | md5, file names, folders (compared with the repository), "false for e < 10^{−240}" | right |
| MASS_CONTENTS, F4 and the related work | F4 = text of the auditor; ∫_Z ẽ ≤ Vs\|S\|+o(1) gives \|Z\| ≤ (Vs+1)\|S\|/(g−κ). Related work: the same references as in the audit | right |
| CLUSTER_GAPS, F1 (P empty) | with v = γ/4+(½\|R\|γ/(4H))^{1/2} one has Hv = ¼Hγ+½(½\|R\|Hγ)^{1/2}; this is below the right side of (1.1); single points of P do not count in the L² norm | right; the words "with the value of v chosen below" of the integrator are needed, because v is chosen later |
| MINIMAL_PAIR_REDUCTION, F2 | statement = text of the auditor. The deletion in the proof is right; the bound there should read c(κ) | right (wording W2) |
| the same, remark of the integrator on 4.1 of the blind report | I read 4.1 line by line. Step 1 cuts f^ to tΣ and thickens only the partner S to S^h; the kernel in Step 2 has a symbol that is 1 on tK_i and 0 on the other clusters; in Step 3 F_i·1_Z is a competitor for the pair (K_i, cl Z) itself; Step 4 is the passage to points of C. So only the hypothesis for κ = 0 is used (for all partners Z with #Z ≤ #T) | **the remark is right** |
| the same, F3 (K5) | text = text of the auditor. For a partner Z, #Z ≤ #T, all rules for (K_i,Z) need the inequality only for pairs with at most #K_i+#Z < #S+#T components; ζ_{d(T)} ≤ ζ_δ; the recursion ends, since #K_i < #S. So the numbers depend on S only | right |
| the same, F5, F6 | each number of the form is a bound for A(S,T)/\|T\|, so the infimum is one, too. F6: (S∖R,T) has fewer components | right |
| top paragraphs of the three texts | "both checks" / "hostile audit only" against both verdict tables: agree. Folders: agree with the repository | right |
| REFLECTION_RANGES, F1 (Corollary 4, hull) | text = text of the auditor, last sentence of the integrator = example of the auditor. For c < 0, z < c: z lies in J, then 2c−z lies in J; or z is left of J, where φ = 0 (no left components). ℓ ≥ b gives A^b ≤ A^ℓ | right |
| the same, C1, C2 | four numbers as in the audit; C2 as in 1.2(a) of the audit. In "What is new" the number .46β is now .47β (.467) | right (wording W3) |
| SHARP_THICKENING, C3, C4, C5 | C3: Re(z−p+δ)^{1/2} minus the harmonic extension of its values on E is ≥ 0, is 0 on K_1 and ~ x^{1/2}. C5: T = [0,L], P = [s,L−s], δ = 2s: quotient ((L−s)/(L+s))^{1/2}, computed again | right |
| top paragraphs of the two texts of part J | the verdicts agree with both reports. **But**: "they need further modules (jq, jq2, flux, one_set_test) that are not published, and jopt.py is not published" is false: all five files are in `code_constructor/` (AUDIT.md says so, too) | **to be corrected (N1)** |
| DECOUPLING, F1 | text of the auditor, fitted into the sentence. (T_1)_ε has the distance ≥ R+½−r−ε from ξ, which must be > 0 | right |
| SMALL_PARTS, F2 | e(¼) < 5.9: (4/π)I(5.9) = .24940 < ¼, computed again. β_k ≤ ½f(5.9+.1) = 3f ≤ HC_rf | right |
| SMALL_PARTS, F3, F4 | F3: at dist = ρ(p′_j)+ω both bounds of Proposition 4(ii) hold. F4: w ≤ max{ℓ,g} for every x_1, and all bounds for F_B off S_0 are bounds by w; so one class of functions serves all x_1 | right, placed at the end of 4.2 |
| NEAR_PAIRS, F4, F5, wording | (f) refers to the new paragraph of SMALL_PARTS. F5: an isolated point lies at distance ρ/2 from Q and is an end point of an interval of S_1 | right |
| NEAR_PAIRS, **replacement of HEAVY_PIECES by Lemma 1(a) of SMALL_PARTS** | Lemma 1(a) for the set S*_h∪P_h (measure ≤ 1+2h(#S*+#P) ≤ 2) with M = S*_h, 0 < s ≤ 1: for y ∈ P_h dist(y,M) ≥ dist(P,S*)−2h ≥ 4s−2h ≥ 2s if h ≤ s; V ⊂ P_h; so u(y) ≤ (1+C_1/s)·½\|P_h\| ≤ (1+C_1/s)h#P by (F1). dist(P,S*) > 0, because P is finite, S* closed, P∩S* = ∅. Then A_x ≤ \|hull\|·u ≤ C′h (hulls bounded by (i)) | **right** ("h small" contains h ≤ s) |
| EXTREMAL_PAIR, F6 | from Proposition 1(b), (c): h > 0: a(h) ≤ ½Θ\|T\|h; h < 0: a(h) ≤ −½Θ\|T\|\|h\|. Text of the auditor | right |
| top paragraphs of the four texts of part X | verdicts agree with both reports. SMALL_PARTS does not say that its Proposition 4 has only the hostile audit; NEAR_PAIRS does not say it for Lemmas 3, 4 | right (wording W4) |

**Result of Task 1:** no error in the mathematics of the changed places. One false sentence in two top paragraphs (N1).

## Task 2. The remarks R1 to R4 of the integrator

### R1 (uniform constants for all measurable sets with both hulls at most 1.2 times the measures): **VALID**

| step | what I checked | result |
|---|---|---|
| bounded T | C ≤ 130e^{66T} | right |
| first use of the reduction | the reduction on the sheet with q = 1, b = \|hull Σ\| ≤ 1.2T, \|E\| = 1, κ = ε′ ≤ ¼, η = ε′: the factor is Ce^{ηb\|E\|} ≤ Ce^{1.2ε′T}, below the stated Ce^{2ε′T}. \|E*\| ≤ 1/(1−ε′) ≤ 1+2ε′ | right |
| **mesh as small as we like** | in the proof on the sheet only the product Lc = η/(2qΛ), Λ = log(632/κ), is fixed; the condition on L is 2Lc·log(L/(2πe)) ≥ 66q+η, true for all large L. So c = η/(2qΛL) may be any small number. The constant C′ depends on q, η, κ only (Turán's lemma and the rounding M ≤ LcT+1), not on c; only the number 2/c of the intervals grows | right |
| the grid intervals that meet hull E | their union G is an interval with \|G\| ≤ 1.2+2c. Each interval of E* contains points of E, so E* ⊂ G | right |
| **first case** (measure ≥ 1+2c reached, or \|E*\| ≥ 1+2c from the start) | \|hull E**\| ≤ \|G\| ≤ 1.2+2c < 1.2(1+2c) ≤ 1.2\|E**\|; \|E**\| ≤ max{1+2ε′, 1+3c} | right |
| **second case** (all intervals taken) | E** = G, an interval, ratio 1; \|E**\| < 1+2c | right |
| "1 ≤ \|E**\|+2ε′" | true, even \|E**\| ≥ 1 in both cases; it is not used | right, may be deleted |
| monotonicity | E* ⊂ E**, so C(E*,Σ) ≤ C(E**,Σ) | right |
| **the order: E first, then Σ** | C(E**,Σ) = C(Σ,−E**). Second use: q = 1, b = \|hull E**\| ≤ 1.2+2c, "\|E\|" = T, mesh cT, factor Ce^{(1.2+2c)ε′T} ≤ Ce^{2ε′T} for c ≤ .4. For the first step only hull Σ is needed, for the second one only hull E**; Σ** satisfies the same two cases after the scaling by T | right; the other order works as well |
| **number of shapes** | after a translation by a multiple of c, E** is a union of intervals of the grid cℤ in a window of at most 1.2/c+3 intervals; the same for Σ**/T. So finitely many pairs, the number depends on c only. C is invariant under translations of both sets | right |
| the end | for each of these pairs κ(E**,Σ**/T) ≤ π(1+2ε′+3c)² by the theorem of part H2 (its hypothesis holds exactly); limsup and finiteness give one T_0(ε′,c). Then 4ε′+ε′+π(1+2ε′+3c)² ≤ π+ε for small ε′, c | right |

So the exponent is π with a constant that depends on ε only, for all these measurable sets. (Suggestion, not a correction: this is stronger than (i) of the theorem on special pairs for the pairs considered; it could be added there.)

### R2 (sets of class (h) in the new form are good): **VALID**

For small h the components of S_h = S+[−h,h] are the thickened components of S. The long one is [a−h,b+h], of length l+2h, and S_h ⊂ [(a−h)−e_L,(b+h)+e_R]: the same e_L, e_R, and both conditions become easier. Proposition 3 of HULLS_12 with J = this component (so S_h∪J = S_h) gives sup_T A(S_h,T)/|T| ≤ max u_{S_h} ≤ ½|S_h| ≤ ½(|S|+2h#S). Let h → 0: S is good. The definition and the old list agree with `abn-exponent-5/AUDIT.md` (Section on good sets and R2 there).

### R3 (property (iv) for every minimal pair): **VALID**

R ≠ ∅, R ≠ S: (S∖R,T) has fewer components, removal for the fixed partner T gives A(S,T) ≤ β+A(S∖R,T). So β > ½(|S|−|S∖R|)|T| = ½|R||T|. For R = S the claim is A(S,T) ≤ β, also true. The same for T, since A(S,T) = A(T,S).

### R4 (hulls of minimal pairs): **VALID**

First claim: contraposition of the theorem of part H2. Second claim: `abn-exponent-4` (two intervals against every set); so #S, #T ≥ 3. Third claim: d(S/|S|) = d(S)/|S|, and Theorem 2 without (H). It also follows from the version with (H), because (H) holds for a minimal pair; so this claim does not depend on the audit that is still running.

## Task 3. The new parts of the sheet

Version that I read: problem.tex, md5 add2be52bfd39805979bdb64e0a85de9 (22:05 PT). It was compared with the published sheet (md5 581c4b65f1d6b03521f6d6db1046d07c); every changed place is in the tables below. It compiles without errors and without overfull lines (28 pages). Dictionary: κ = 2πA, max u_S = ½(|S|−d(S)).

### 3a. The theorem on special pairs (block SHORT-FAR-STATEMENTS)

| place | source | what I checked | result |
|---|---|---|---|
| (i), both hulls ≤ 1.2 | HULLS_12_v2, Theorem | κ ≤ π\|E\|\|Σ\| is A ≤ ½\|S\|\|T\|; hypothesis and constant | agrees |
| (i), second sentence: 1.08 and max u ≤ .445 | `abn-exponent-5`, LEVELS_ONLY_v2, Theorem 1, pair (M,H) = (.89,1.08) | 2max u_S ≤ .89\|S\| is max u_S ≤ .445\|S\|; every finite union as partner | agrees |
| (ii) | blind report 2.6 | distances ≤ X\|K\| is S ⊂ K+[−X,X] for \|K\| = 1; A(λS,μT) = λμA(S,T); X < 2 is contained in X = 2; no hypothesis on pairs with fewer components; η depends on X only | agrees |
| (iii), with the case of equality | blind report 3.3 | d(S) ≤ η_*\|S\| is max u_S ≥ (½−½η_*)\|S\|, so η_N = ½η_*(N); "together at most N components"; equality only if S = S^+, T = T^+ are intervals (Case 1) | agrees |
| (iv) | `abn-exponent-5`, FAR_UNION_v2, Theorems A′, B | \|C\| ≤ h_0, \|C\| ≤ 4\|S_0\|, distance ≥ 2h_0; 10^{−5}h_0 ≤ \|G\| ≤ 8\|S_0\|, \|hull G\| ≤ h_0, distance ≥ 10h_0; definition of "good" | agrees |
| the text after the theorem | `abn-exponent-5/AUDIT.md` (good sets), R2 above, Lemma 23 of many_intervals.md | list of good sets with (h); "two proofs with different certificates"; sets as in (ii) have max u_E ≥ ½\|K\| ≥ (½−½η)\|E\| | right |
| (h) of the theorem on fixed shapes | HULLS_12_v2, Proposition 3, and Statement 1 of the blind report | 2α+β ≤ \|J\|, α+2β ≤ \|J\| with α = e_R, β = e_L; example l/3; for all measurable E by R2 and Lemma 23; as a cluster in (g) by R2 | agrees, no condition is missing |

*Second version of the sheet (md5 4cfe496812f005d16d10de76f2a58991, 22:13 PT), made while I was reading: the consequence R1 for measurable sets is now in (i), on page 1 and in the table of checks. I read the changed places: agree with R1; the condition is on both hulls, the constant depends on ε only.*

### 3b. Question (A), page 1, Sections 3.3 and 3.4

| place | what I checked | result |
|---|---|---|
| (A) in "What is open" | the list: at least three components in both sets, none of the kinds (a) to (e), (g), (h), the bound (ii) for the gaps not sufficient, not a pair of (i) to (iii), not covered by (iv). Each excluded class has a source | right |
| "Our progress", page 1 | (i) and (ii) in words; "single intervals up to small parts at bounded distances" is (ii); (iii) is not mentioned, no claim is too strong | right |
| Section 3.3, row (h) | HULLS_12_v2, Proposition 3: hostile "valid" (one cosmetic change), blind: level 1, from Theorem P (reflection to one point) | right |
| Section 3.4, "One long component: (h)" | mirrors: p at the reflected point is at most e^{o(t)} times p at the image, x ≤ c; x_1 is any point to which all points outside [a,b] are carried (Proposition 3 of HULLS_12); determinant: \|F(x_1)\|² ≤ e^{2πt\|Σ\|u_E(x_1)+o(t)}, exponent agrees with the principle in the notation of the section; the old conditions (3e_R ≤ l+2g_R, 3e_L ≤ l+2g_L) are named as not needed | right |
| Section 3.5, reflection to one point: "It need not be a maximum point, as in the proof of (h)" | in the old proof of (h) the point was a maximum point, in the new proof it is not; the sentence now has two meanings | wording W5 |

### 3c. Section on special pairs, ideas and checks (block SHORT-FAR)

| place | what I checked against the source | result |
|---|---|---|
| Short hulls (i) | levels = Laplace transforms in the gaps (FEW_COMPONENTS, Theorem 1); 2\|J\|max u_Σ+\|hull Σ\|ω(J) > 1 is (2.2) of HULLS_12; filling of J is (2.4), with 2α+β, α+2β ≤ \|J\|; central gaps: more than .12 on both sides; 1−2max u_Σ ≤ 1/M_T−1 ≤ Ξ(e), order e^{2/3}; loss of order 1/log(1/e); at most four components; both descriptions of the computations and of the second proof | right |
| Small parts (ii) | blind report 2.5: cut at p ≈ ¼; condition X_T(ξ) < 2x_c = 1+2p; X of [−½,½] at ½+a is (½+a)/(a(1+a))^{1/2}, equal to 1+2p exactly for a(1+a) = 1/(16p(1+p)) (computed again); price \|R\|(a(1+a))^{1/2} = \|R\|/(4(p(1+p))^{1/2}) = .447\|R\| at p = ¼ | right |
| the same, last sentence | the light parts are compared with f, the measure of the parts at distances > 1/2000 from K, not with \|E∖K\|. With \|E∖K\| the price could not be paid by the gain .005(f+f′) | wording W6 |
| Nearly maximal u (iii) | Lemma G: d ≥ l/(40 log(2+l/g)); filling rule; the two cases | right |
| Parts far away (iv) | multiplier: bounds e^{πt(ψ(x)−β)} on G and e^{πtψ(x)} off S∪G follow from (c) in the proof of MULTIPLIER, Theorem 1, and E_xψ−γu(x) ≤ ψ(x) | right |
| (thick) and the inequality for u_T(p) | SHARP_THICKENING, Theorems 1, 2 with \|T\| = 1; μ, s in the right places; optimality T = [−s,L], p = 0 is the example of the text, translated | right |
| table of checks | each row against `abn-exponent-6` and `abn-exponent-5/AUDIT.md`. "valid" for (ii), (iii) rests on the audit of the proof without (H), which was not finished when I read (its verdict table already says "valid" everywhere) | right, if that audit ends as it stands |

### 3d. Section on a counterexample (block MINIMAL-PAIRS)

| place | source | result |
|---|---|---|
| definitions | "minimal" with the smallest N is the same as A > ½\|S\|\|T\| and (H); "extremal" is the maximum in NEAR_PAIRS, Theorem 3. A(S,T) = A(T,S), so the exchange is allowed | agree |
| existence of extremal pairs | NEAR_PAIRS, Theorem 3: (H_N) and Θ_N > 1 hold for this N | agrees |
| (i) | R4; η_N is the number of (iii) in the theorem on special pairs, N the same number | agrees |
| (ii) | MINIMAL_PAIR_REDUCTION, Proposition 1′: ζ, order of the measures, exponent j−1 | agrees |
| (iii) | CLUSTER_GAPS, Theorem 1: h_1 = the longer hull, ϑ = density of the part with the smaller measure, 4+½log^+(1/(100ϑ)) | agrees |
| (iv) | R3; NEAR_PAIRS, Theorem 3(b) is for extremal pairs only | right; attribution W7 |
| translations | NEAR_PAIRS, Theorem 3(c), for extremal pairs only, no overlaps | agrees |
| idea of (ii): "The obstacle is convex in every gap" | in MASS_CONTENTS and in the blind report the obstacle is 0; the RIGHT SIDE f (forcing) is given by a convex function in every gap. The hostile auditor names this as the difference from the literature | **false word, to be corrected (N2)** |
| idea of (ii), rest; (iii); (iv); existence | content ½ζ\|K\|\|Σ\| in the exponent 2πt; removal of all groups j,…,P for the largest bound; b ≥ 40\|hull E\| in CLUSTER_GAPS | right |
| removal of a part at a distance | DECOUPLING, Theorem 1; example: 2ε > (2/π)c/d is ε > c/(πd) | agrees |
| different ranges | Theorem J*; Proposition 3 | agrees |
| table of checks | rows against both reports | right (W7) |

## Corrections

### Necessary

**N1.** REFLECTION_RANGES_v2.md and SHARP_THICKENING_v2.md, top paragraph (false sentence on the programs; no mathematics). *Carried out by the integrator while I was reading (new md5 6ed3708a4f78e8a8aa87fb1b7deb53a1, 5c4ec56e429be3a4ac623812a353a502; checked: nothing else changed).*
- old: `The programs of the constructor are in `code_constructor/`; they need further modules (jq, jq2, flux, one_set_test) that are not published, and jopt.py is not published.`
- new: `The programs of the constructor are in `code_constructor/`, together with the modules that they need (jq, jq2, flux, one_set_test) and jopt.py.`

**N2.** Sheet, block N131-MINIMAL-PAIRS, "Ideas of the proofs", (ii) (false word: the obstacle is 0; the right side is convex).
- old: `The obstacle is convex in every gap of $\Sigma$, and therefore every component of $Z$ contains a component of $\Sigma$.`
- new: `The obstacle is $0$, and in every gap of $\Sigma$ the right side of the problem is a convex function that is cut off from above; therefore every component of $Z$ contains a component of $\Sigma$.`

### Wording

- **W1.** HULLS_12_v2, Status, [FIX H12-C3]. old: `All claims (Q0)–(Q2), (N2)–(N5) were verified a second time` new: `All claims (Q0)–(Q2), (N2) for e ≥ 10^{−14}, (N3)–(N5) were verified a second time`
- **W2.** MINIMAL_PAIR_REDUCTION_v2, proof of Lemma 1. old: `by exp(πt(c|Z|+o(1)))` new: `by exp(πt(c(κ)|Z|+o(1)))`
- **W3.** REFLECTION_RANGES_v2, "What is new". old: `at x_1 = −1/6 from .68β to .46β` new: `at x_1 = −1/6 from .68β to .47β`
- **W4.** Top paragraphs. SMALL_PARTS_v2, after `Both checks: Lemmas 1, 2, 3, 5 and the Theorem.` add ` Hostile audit only: Proposition 4.` NEAR_PAIRS_v2, after `Both checks: Theorems 1, 2, 3.` add ` Hostile audit only: Lemmas 3, 4.`
- **W5.** Sheet, Section 3.5. old: `It need not be a maximum point, as in the proof of (h), and the weight may depend on it.` new: `As in the proof of (h), it need not be a maximum point, and the weight may depend on it.`
- **W6.** Sheet, block N131-SHORT-FAR, small parts. old: `components on which $u_E$ is much smaller than $|E\setminus K|$ are removed at once` new: `parts of $E$ on which $u_E$ is much smaller than the measure of all parts that are not very close to $K$ are removed at once`
- **W7.** Sheet, table in the block N131-MINIMAL-PAIRS. old: `Theorem~3 & valid & proved, level~1\\` (row "existence of extremal pairs, (iv), translations") new: `Theorem~3; (iv) for all minimal pairs: \texttt{AUDIT.md}, R3 & valid & proved, level~1\\`
- **W8.** AUDIT.md, first item of the verdict. old: `(remark R1). Both checks, blind at level 1;` new: `(remark R1, checked by the second reader). For finite unions both checks, blind at level 1;`
- **W9.** AUDIT.md, R1 (optional). old: `1 ≤ |E**|+2ε′ and |E**| ≤ 1+2ε′+3c` new: `|E**| ≤ 1+2ε′+3c`
- **W10.** Sheet, Section 3.3 (optional), row "(h) for all $E$; the kinds (b), (c), (h) in (g)". old: `remark of the integrator (\texttt{AUDIT.md}) & -- & --\\` new: `remarks of the integrator (\texttt{AUDIT.md} of \texttt{abn-exponent-4}, R1, R2, and of \texttt{abn-exponent-6}, R2) & the last one: valid (second reader) & --\\`

## What I did not check

The proofs themselves, except for the changed passages, R1 to R4, Section 4.1 of the blind report on minimal pairs, and the places that are needed for them. The proof of the theorems without (H) has its own audit; I compared only the statements. The programs were not run again. The published texts of `abn-exponent-4` and `abn-exponent-5` were read only for the statements that are quoted.

## Follow-up

Versions read: NEAR_PAIRS_WITHOUT_H_v2.md 508a645f069e3c2ccaa34e0a2df9e530, audit_hostile_without_H.md 0079c1d89e63a4bff9fa2442222780ca, problem.tex 2d4709f16522050572d834d00ee4168a, AUDIT.md 138d1741be0113060288c4d7a037ac32, STATUS.md 24c330b135419d2d07af0425c72829b1.

### 1. NEAR_PAIRS_WITHOUT_H_v2.md

Compared with the blind report word by word: eight changed places, nothing else. The texts of E1 to E7 were searched as exact strings in both files: all agree.

| place | place in the text, mathematics | result |
|---|---|---|
| top paragraph | md5, sections, folders, meaning of "unconditional": right. "all of them are VALID": the audit says for Theorem 2 (Section 3.3) "VALID WITH FIXES (E2, E6)" | exact verdict: N3 |
| E1, (2a) | g_0 lives on J_r, its transform is estimated in the domain of T: this is the method of (1.2) and of the bound with the hull | right |
| E2, (G1) | l/log(2+l/g) increases in l, g^{1/4}/log(2+g^{−3/4}) increases in g (proved in one line, tested); l(E) ≥ \|E\|^{1/4}, \|E\| ≥ ga_S/N; for ga_S ≤ ½ log(2+(N/ga_S)^{3/4}) ≤ C_N log(1/ga_S). This is the form that Case 2 uses | right |
| E3, after (T8) in 2.0 | (W1) 3/8 ≤ 1/2, (W2) 3/4 ≤ 1+2g; Lemma S: product of the masses on both sides decreases in \|x\|, so ≤ (1/6+η_0)(5/6+η_0), root < .4 for η_0 ≤ .02; for x in N the product is ≤ η_0(1+η_0). So Step 3 works with m(S_1) in the place of m_0. The two sentences added by the integrator are right. Lemma S (3.2) uses only (T1): no circle | right (wording F5) |
| E4, end of Step 1 | dist(·,K) is monotone and continuous on a component ≠ K | right |
| E5, in 1.2, for Lemma C and 2.6, too | null sets | right |
| E6, (3.1) | \|K_S\|\|K_T\|·.007 d(S^+)/\|K_S\| = .007\|K_T\|d(S^+) ≥ .005 d(S^+) for \|K_T\| ≥ 5/7 | right |
| E7, Lemma 3 | u_S ≤ ½\|S\| is quoted in (T1) | right |

### 2. Corrected places in the texts

HULLS_12_v2 (W1), MINIMAL_PAIR_REDUCTION_v2 (W2), REFLECTION_RANGES_v2 (W3, with the right numbers .663, .220 in the bracket), top paragraphs of SMALL_PARTS_v2 and NEAR_PAIRS_v2 (W4, reference to the new text): right. I put the old words back and got the old md5 in all five files, so nothing else was changed. The other five texts are unchanged. The md5 table in AUDIT.md agrees with the files.

### 3. The sheet

N2, W5, W6, W7: carried out with the exact texts, each once. The statement for measurable sets in (i) agrees with R1; row "(i), measurable sets": right. Row "(ii), (iii)": source and attribution right; for the exact verdict see F1. Compiles, 28 pages, no overfull line.

### 4. AUDIT.md and STATUS.md

"Without the hypothesis (H)": the description of the proof, both results and the dependence of η_0, η_* are right. Two sentences are not right (N3, N4). "Not audited, not claimed": right, not complete (F2). STATUS.md: right except for N5 and F3; its time 23:00 is later than the time of my reading. The word PENDING in item 2 of "What the integrator did" can go (N6): the output files are complete and agree with the frozen log and with the hostile report. I also ran two of the programs of part H2 on my machine: `verify_out_rig.c` gives a table that is identical with `rig_6944.txt` (21 s), `hull12_iv.c` ends with ALL CLAIMS VERIFIED and the same numbers (19 s).

### 5. Corrections of the follow-up

**Necessary**

- **N3** (exact verdict of the audit; Theorem 2 is "VALID WITH FIXES (E2, E6: one line each, no estimate changes)").
  - NEAR_PAIRS_WITHOUT_H_v2.md, top. old: `all of them are VALID, and none of them uses the hypothesis (H)` new: `all of them are VALID, Section 3.3 (Theorem 2) with the fixes E2 and E6 of one line each, and none of them uses the hypothesis (H)`
  - AUDIT.md, "Without the hypothesis (H)". old: `VALID in all parts; the fixes E1–E7 are editorial and are carried out in` new: `VALID in all parts, Theorem 2 of NEAR_PAIRS with the fixes E2 and E6 (one line each, no estimate changes); the other fixes are editorial; E1–E7 are carried out in`
  - AUDIT.md, table. old: `**valid**; separate hostile audit `audit_hostile_without_H.md`, editorial fixes E1–E8` new: `**valid**, Theorem 2 with fixes E2, E6; separate hostile audit `audit_hostile_without_H.md`; the other fixes are editorial`
- **N4** (AUDIT.md, "Without the hypothesis (H)"; the final report says something else, with another number).
  - old: `He remarks that (H) is empty for #S+#T ≤ 4, because then every pair with fewer components contains an interval; so the new form says more only for larger numbers of components.`
  - new: `He remarks that (H) was known for #S+#T ≤ 6, by the theorem on two intervals (`abn-exponent-4`), because then every pair with fewer components contains a set with at most two components; so for Theorems 1, 2 of NEAR_PAIRS the new form says more from #S+#T = 7 on.`
- **N5** (STATUS.md, "Programs"; forgotten placeholder). old: `(6 minutes){{BLINDPROG}}.` new: `(6 minutes).`
- **N6** (AUDIT.md, "What the integrator did", item 2). old: `the same table and the same numbers as in the frozen log. PENDING` new: `the same table and the same numbers as in the frozen log.`

**Wording**

- **F1.** Sheet, row "(ii), (iii)" in Section 3.7 (as in the other rows). old: `Sections~2, 3 & valid & this is the proof of the blind reader` new: `Sections~2, 3 & valid; in (iii) two lines were completed & this is the proof of the blind reader`
- **F2.** AUDIT.md, "One check only". old: `EXTREMAL_PAIR, Proposition 4. They are not on the sheet.` new: `EXTREMAL_PAIR, Proposition 4; SMALL_PARTS, Proposition 4, and NEAR_PAIRS, Lemmas 3 and 4 (steps of the first proofs). They are not on the sheet.` At the end of R3 and of R4 add: ` (Second reader: valid.)`
- **F3.** STATUS.md, first paragraph, after ``in `AUDIT.md`.`` add: `` The remarks R1 to R3 of the integrator, which are used on the sheet, were checked by the second reader (`second_reader.md`).``
- **F4.** AUDIT.md, table, row "without (H)". old: `Sections 1.1, 1.2, 2, 3.1–3.3` new: `Sections 1.1, 1.2, 2.0–2.2, 2.4–2.6, 3.1–3.3` (2.3, Lemma 5, was not read in this audit and is not used).
- **F5.** NEAR_PAIRS_WITHOUT_H_v2.md, E3 (optional). old: `because for 1/3 <= |x| <= 1/2 Lemma S gives` new: `because for all x in S_1 (S_1 as in 2.5) with |x| >= 1/3 Lemma S gives`
- **W10** of the first part is still open, and it is more than a matter of taste: in Section 3.3 of the sheet the row "(h) for all $E$" refers to `AUDIT.md` of `abn-exponent-4`, where R1 treats (h) only with the old conditions (W1), (W2). For the new form one needs R2 of `abn-exponent-6`.
- After this follow-up the copy `second_reader.md`, its md5 and its time in AUDIT.md have to be renewed.

## Second follow-up

Logic of the integrator's programs for the computer part of the blind proof (`H2_hulls_1_2/code_integration/`; md5 elimination.c e79d95f77d44fa2889dc0bb4e5ca8c1d, phi_table.c 48265bc582fc75e0e1e4d4d2ef6c7e46, check_levels_X.c 6f7179d24ebc312d751fd258872d653d, phi_own.txt 000310d358f534d9e688ff172486b1d1). **Result: the logic is right.** Every deduction follows from the constraints in Sections 2 to 4 of the blind report, with rounding to the safe side.

### 1. elimination.c, prop

| place | why it follows | result |
|---|---|---|
| D cells, thr | (D) and Section 2: D in (.03,.2), covered with 10^{−12} to spare; M = 1/(1+D) ≥ 1/(1+D1), thr is smaller by 10^{−12} | right |
| monotonicity, (H) | R(x_i) ≤ R(x_{i−1}); R(0)+L(0) ≤ 1/5; D < R(0)+L(0) | right |
| (E), index 7 | X[7] = .12 as a double is < .12, so R(.12)+L(.12) ≤ R(X[7])+L(X[7]) ≤ 10^{−6}, excluded by Section 3 (e ≤ 10^{−4}). Conversely e > 10^{−6} gives D > .03 by (D), so no set is lost | right |
| rs[i], (B1) | rs[i] ≥ 1.2·10^{−7} ≥ 1/(10^7+1), and W1(x_i,rs[i]) < thr ≤ M is tested at rs[i] itself. So R(x_i) ≥ rs[i] is impossible. No use of monotonicity; i = 0 is not used; no test passed: .2 | right |
| (C) | D−R(x_i)−L(x_j) = Γ−η ≤ Φ(μ(J)) ≤ Φ(x_i+x_j+TI); Φ(0) = 0 only for i = j = 0; beyond the table 10^9, no conclusion | right |
| m1, m2 in (Z) | 2r+min(la,.2−r) increases in r, so c = 0 gives the maximum m1; for m2 the case c = 2 gives 2la+(.2−la) without the bound r ≤ ra. This is ≥ the maximum, so the test for "central" only becomes stricter | right |
| (Z) | left side with m1, m2, right side with the lower bounds a: holds for all values in the box | right |
| (A), gstar | e = upper bounds of R(x_i)+L(x_j), rounded up once more (5.0000001·10^{−5}·i > e); level increases in e, decreases in g; W3(x_k,E,g) ≤ 1 is tested for the returned g. So R(x_k)−R(x_i) < g: both UP and LO; x_k ≤ 1+e−x_i holds; "e ≤ 0" contradicts e > 0. gs does not depend on D | right |
| (B2) | order of the arguments: [x_j\|l\|1−x_i−x_j\|r\|x_i], middle block, r ≤ R(x_i), l ≤ L(x_j), both ≥ 1/1001. The cuts: R(x_i) ≥ h and L(x_j) ≥ l would give M ≤ level < thr | right |
| .19999 in the place of .2 | the constraints hold for all real m ≤ 1/5, the grid is free; .2 as a double is > 1/5, so .19999 is the clean choice; .39998 < μ_K = .4201 | right |

### 2. rec

P = {value ≤ m}, Q = {value ≥ m}: they cover the box, also at m. One half empty: the box is replaced by the other half (already made smaller by prop, which loses no solution). Both empty: closed. Otherwise both halves P0, Q0 of the best cut have to be closed. Skipped cuts, depth, number of boxes: only "NOT CLOSED". Right.

### 3. phi_table.c, check_levels_X.c

- (Q0): tested with c slightly below Φ_0/4, for the final value. (Q1): c2 at c = Φ_k. c2: [1−x\|c\|x] ⊂ [1−x1\|c\|x2]; halves cover (x1,x2].
- c3: enlarge the left block to 1−x1−y1 and the right one to y2, enlarge the middle block from x to x2 into one of the two gaps, then shorten this gap to c′−(x2−x1), resp. c−(x2−x1): levels do not decrease. y2 is cut at μ_k−x1; boxes without a point x+y ≤ μ_k are dropped; halves cover the box. Right.
- ok: cells [cl,ch] follow each other from below ζΦ_k up to Φ_k; in a cell c ≥ cl and c′ ≥ P−ch−Φ(m) ≥ cp_ > 0, m in {0,μ_0,…,μ_{k−1}}, x ≤ μ_k−m; the exit by c2(0,X,cl) covers all larger c. The step is only refined after a failure, without a jump. n_k: lower bound of λ_0((1−2ζ)Φ_k+μ_j), μ_j ≤ μ_k^−, as in Proposition 5. ζ is the number 10.000000000000002/1000, the same for all k. Φ is nondecreasing. Right.
- (X1) to (X6): sets, blocks and limits as in the report.

### 4. Runs in /tmp

- `run_own_check.sh`: ALL SIX VERIFIED, table identical, ALL CELLS CLOSED (390 boxes), 56 seconds.
- Own test of prop: constraints made weaker (four choices of the changes in thr, in Φ and in the number 1 of (A)), so that solutions exist; the constraints were written again from the report. 104 solutions, 4160 boxes around them: prop never lost a solution; rec never closed a cell with a solution (44 runs, with a limit for the number of boxes). Two of five planted errors were found by this test (wrong bound in (A), wrong side in (C)); it does not see errors in (Z), in the order in (B2) and in rec, so these three rest on the reading above.
