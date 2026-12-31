Curated by Paata Ivanisvili

# N131, KAPPA_F_B.md (Theorems C and K, Section 5): hostile audit

Target: `n131_late_audit_version/KAPPA_F_B.md` (md5 faeeb6128abaf0a4855041e473536c16). Started: 00:33 PT, Thursday 31 December 2026. No other report on this text was opened.

STATUS: FINAL, 00:47 PT, Thursday 31 December 2026. **Theorem C (a), (b) is correct and unconditional. Addition (d) is correct, but only sketched (complete text F1). Theorem K is correct as an implication from the two files that are still under audit. No fatal point, no gap; three fixes of texts (F1, F2, F3).**

## 1. Verdicts

| Statement | Verdict |
|---|---|
| **Theorem C (a)** | VALID, without hypothesis, one constant C(ε) for all measurable sets |
| **Theorem C (b)** | VALID, without hypothesis, Σ any measurable set |
| **Addition (d)** | VALID WITH FIXES (F1: the text is a sketch; complete statement and proof given) |
| **Section 5**, "for every H the same exponent" | VALID (H ≥ 1) |
| Section 5, general rule for one tight set; list of rows | VALID WITH FIXES (F2: thickening in (L); F3: wrong source for two intervals, two rows missing) |
| **Theorem K** (κ* = κ_f) | VALID as an implication from ASSEMBLY_5_B.md and all_sets_C.md; the table of Section 2 is complete and its numbers are right |
| Quoted statements (R), (L), (H), (P3), 8 log 2 | quoted correctly (cosmetic C1 to C3) |

**Answers to the attack list**

| Point | Result |
|---|---|
| order of the constants in C | ε → η, κ′ → c_1, c_2, Q → c_3 → ε′ → L → finite list of shapes → C(ε); nothing depends on the pair |
| (R) within its hypotheses | yes, four uses: one set in 1, 1, 1, Q intervals; every c ≤ c_0(q,η,κ′) and every grid is allowed |
| S° in the class (a); S′, S′+[0,x] in the class (b) | yes, also in the case of equality 2α+β = \|K\| |
| number of shapes | depends on ε only |
| A ≤ ½ ⇒ E ≤ (π+…)T+C, uniformly | yes: finitely many fixed shapes, all T ≥ 1; T ≤ 1 by (N) |
| exchange of roles, small T | correct |
| completeness of the table (Theorem K) | all places found by a search in both files are in the table |
| margin in Theorem 10 | κ_f ≤ 5.75 is needed, 8 log 2 = 5.545 is available |

## 2. Quoted statements

| Quoted as | Source, what I compared | Result |
|---|---|---|
| E ≤ log C ≤ E+log 2 | C = 1/(1−n), δ = (1−n)(1+n), n = ‖P_SQ_Σ‖ ≤ 1 | correct |
| **(R)** | sheet, "Reduction to finitely many intervals": κ′ ∈ (0,¼], η ∈ (0,1], one set in ≤ q intervals of length ≤ b, E measurable, 0 < \|E\| < ∞. The form with cells is not in the statement but in its proof: E* = union of the cells I with \|E∩I\| > (1−κ′)\|I\|. The proof needs Lc = η/(2qΛ) and L ≥ L_0(q,η,κ′); so EVERY c ≤ c_0(q,η,κ′) is allowed (put L = η/(2qΛc)), every partition into intervals of length c\|E\|, and C depends on q, η, κ′ only (2qMΛ ≤ ηT+2qΛ), not on c | correct; proof read again (Taylor polynomials, Turán's lemma with Λ = log(632/κ′), \|I∖E\| ≥ κ′\|I\| in every cell that is not dense, (N)) |
| (R), small points | if no cell is dense, E* = ∅ and E ≤ ηb\|E\|+C | harmless |
| **(L)** | round 3, Lemma 4: S with ≤ M components, Σ any set of finite measure, S_1 a union of components with hull ≤ L\|S\|, δ(S,Σ) ≥ C^{−1}e^{−ε\|S\|\|Σ\|}δ(S_1,Σ+[0,ε\|Σ\|]). The text uses it with S and Σ exchanged; the exchange is δ(S,Σ) = δ(Σ,−S), so S+[0,x] may become S+[−x,0] | correct; the sign is harmless, because the class (b) is symmetric (cosmetic C3) |
| **(H)** | HULLS_12_E, Theorem: finite unions, \|hull\| ≤ 1.2·measure for both (closed condition, any numbers of components) ⇒ A ≤ ½\|S\|\|T\| | correct |
| **(P3)** | HULLS_12_E, Proposition 3: J a window of the finite union S, S reaches ≤ α, β beyond J, 2α+β ≤ \|J\|, α+2β ≤ \|J\| (closed): 2A(S,T) ≤ 2max_Ju_{S∪J} for all finite unions T, \|T\| = 1. For J = K a component S∪J = S, and 2max u_S ≤ \|S\| (needed in addition, known) | correct; one word is missing (cosmetic C2) |
| A(S,T) and E | A = inf of the B with \|F\|² ≤ C_εe^{2πt(B+ε)}‖F‖²_{L²(ℝ∖S)} for all t ≥ 1, F ∈ PW_{tT}; so E(S,tT) ≤ (2πA+ε)t+C(S,T,ε) for all t ≥ 1 | correct; C depends on the fixed shape only |

## 3. Theorem C (a), (b)

| Step | What I checked | Result |
|---|---|---|
| order of the constants | ε → η = ε/10, κ′ = ε/200 ≤ ¼ → c_1, c_2 (from q = 1), Q → c_3 (from q = Q(ε)) → ε′ = εc_3/100 → L(M,ε′) → the finite list of shapes → C(ε). No constant depends on S, Σ, T | correct |
| (a), first use of (R) | Σ (measurable) lies in ONE interval of length b = 1.2T, E = S: cost .12εT. S* ⊂ S°, E(S*,Σ) ≤ E(S°,Σ) | correct |
| **(a), S° in the class** | S° ⊂ I⁺ (an interval, \|I⁺\| ≤ 1.2+c_1), \|S°\| ≥ 1+c_1: hull ≤ 1.2+c_1 ≤ 1.2(1+c_1) ≤ 1.2\|S°\|. If \|S*\| ≥ 1+c_1 already: \|S*\| ≤ 1/(1−κ′) ≤ 1+.0051ε; otherwise \|S°\| ≤ 1+2c_1 | correct, both ≤ 1+ε/50 |
| (a), second use | S° in one interval of length ≤ 1.3, E = Σ: cost .13εT; Σ° as S° (cells c_2T) | correct |
| **(a), number of shapes** | S° = union of some of the ≤ 1.2/c_1+2 cells of I⁺; T^{−1}Σ° the same with c_2: ≤ 2^{1.2/c_1+1.2/c_2+4} pairs up to translations | depends on ε only |
| (a), sum | π(1+ε/50)² ≤ π+.127ε; +.1ε+.25ε | ≤ π+.48ε: correct |
| (b), S in one interval | 3(α+β) ≤ 2\|K\|, \|K\| ≤ \|S\| = 1: length ≤ 5/3 | correct |
| (b), (R) for Σ, then for S | b = 5/3: cost ε/6; Σ* = Q cells of length c_2T ≤ T, b = T, \|S\| = 1: cost ε/10 | correct; Σ may be any measurable set |
| **(b), S′ in the class** | all cells inside K are dense; S* ⊂ [a−β−c_3,b+α+c_3]; ≤ 10 new cells: \|S′\| ≤ 1+.016ε; K″ ⊃ [a−2c_3,b+2c_3], reach beyond K″ ≤ (α−c_3)^+, (β−c_3)^+, \|K″\| ≥ \|K\| | correct |
| **(b), S′+[0,x]** | the component of K″+[0,x] has length ≥ \|K″\|+x; right end of the whole set +x and right end of K″ +x: the same reach; on the left the end points do not move | in the class (b): correct, also for [−x,0] |
| (b), (L) | S′ has ≤ 2/c_3 components: \|S″\| ≤ \|S′\|(1+(2/c_3)ε′) ≤ 1+ε/20 | correct |
| (b), number of shapes | S″: cells of length c_3 in an interval of length ≤ 2, and ε′\|S′\| takes finitely many values; T^{−1}Σ_1: ≤ Q cells of length c_2 with hull ≤ 1.01L | finite, depends on ε only |
| (b), sum | ε/6+ε/10+ε′+π·.0605ε+ε/10 (from the definition of A) = .56ε | ≤ .6ε: correct |
| exchange of the roles | (a) is symmetric; (b): δ(S,Σ) = δ(Σ,−S), the class (b) is invariant under reflection | correct |
| **small T** | the bound with fixed shapes holds for T ≥ 1; for T ≤ 1 (or ≤ C(ε)) (N): E ≤ C_0T+C | correct; in (a) the sentence is only written at the end of (b) (cosmetic C4) |

## 4. Addition (d)

The idea is right, the text is a sketch. I went through the proof of Theorem U4 again: (FC) is used only in its last lines (5.7), for the pair (S^♯,Σ^♯) of finite unions with ≤ Q, B_* components; 5.1 to 5.6 use (N), (TN), (NT), (Z).

| Step | What I checked | Result |
|---|---|---|
| hypotheses of U4 | S lies in one interval of length ≤ (5/3)\|S\|; so U4 applies with the number 2 in the place of its K; θ depends on ε only | correct |
| "every dense block meets S up to the part 2θ_1" | a block u of b_3 = ⌊c_3n⌋ integers is dense if #(Λ_a∩u) > (1−θ_1)b_3; the frequencies that come from S_2 (and the added 0) are ≤ C_κ(θn+1) ≤ θ_1b_3 for θ ≤ θ(c_3,θ_1,κ), n ≥ n_0 | correct |
| "contains the blocks inside K" | if u/v ⊂ K, all integers of u belong to Λ_1 | correct |
| "with a slightly longer K it is as in (b)" | one has to add an interval of relative length O(c_3+θ_1) at both ends of K; c_3 may be made smaller, because α, θ, B_* are chosen after it | correct, not written: **fix F1** |
| use of (b) | (b) is a theorem for all measurable partners, so no localization of S^♯ is needed; no circle, since (b) is proved without U4 | correct |

## 5. Section 5: which classes are possible

| Statement | What I checked | Result |
|---|---|---|
| **for every H: same exponent for measurable sets and finite unions with hulls ≤ H × measure, constant C(ε,H)** | κ_H := 2π sup A(S,T)/(\|S\|\|T\|) over these finite unions, κ_H ≤ 8 log 2. Proof of (a) with η = ε/(10(H+1)), κ′ = ε/400, c_i ≤ ε/1000: \|I⁺\| ≤ H+c_1 ≤ H(1+c_1), so hull S° ≤ H\|S°\| if \|S°\| ≥ 1+c_1; if I⁺ is full (possible only for H < 1+c_1), S° is an interval. Areas ≤ (1+ε/100)², sum κ_H+.12ε+.2ε+.1ε. H enters in η, hence in c_1, c_2 | VALID, H ≥ 1 |
| "(a) improves at once to every h for which the finite case is closed" | the finite case must be known for both hulls ≤ h (closed) | correct |
| general rule, two tight sets | cells, filling, finitely many shapes | correct |
| general rule, ONE tight set and arbitrary partner | (L) replaces S′ by S′+[0,x]. So the class must be stable under S′ ↦ S′+[0,x] for small x (true in (b)), or Lemma 5 of round 3 has to be used for the finitely many shapes S′. This condition is missing in the rule | **fix F2** |
| "One set a union of ≤ 2 intervals, the other one arbitrary: known (paper on two intervals)" | the paper `abn-two-intervals` proves this only for two intervals of EQUAL length and calls different lengths open (Introduction). The general statement is the Main Theorem of `abn-exponent-4/energy/constructor_A.md` (row C1 of FINITE_CASE.md; computer-assisted) | true statement, wrong source: **fix F3** |
| C14 | U with hull ≤ 1.065\|U\|, V contains an interval K_V and lies within .9\|K_V\| of it: both sets are tight; U as in (a), V as in (b) without (L) (reach ≤ .9\|K\|−c_3 ≤ .9\|K″\|) | correct, relative to C14 |
| list "not possible" | C6, C7, C12, C13, C18, C19, C20 (first part) use the induction hypothesis: agrees with FINITE_CASE.md (version 3, md5 6363fb9995118fc7cc3895e7f96a616b). C9 (its proof uses (H_{#S+#T})) and C11 ("closed by (E1)") are missing in the list; C3, C4, C8, C10, C15 are not mentioned at all | **fix F3** |

## 6. Theorem K

| Place | What I checked | Result |
|---|---|---|
| κ_f, minimum | the set of admissible κ is closed (ε/2) | correct |
| κ_f = 2π sup A/(\|S\|\|T\|) | round 3, Theorem 5(ii) for κ_{M,N}, sup over M, N; "≥" by fixed pairs (S,tT) | correct |
| κ* ≥ κ_f | E ≤ C_0T+C and E−(κ+ε)T → ∞ force T → ∞ | correct |
| κ* here and in the sheet | sheet: smallest κ with C ≤ A_δe^{(κ+δ)T} for all pairs; here a limsup for T → ∞. The same number, because bounded T is covered by (N) | correct |
| **completeness of the table** | I searched both files for every "(FC)", "π+", "(π", "exponent π", "ω_*", "κ". ASSEMBLY_5_B.md: lines 3, 6–8, 10, 21 (definition), 77, 81 (Theorem A), 88, 137, 138 (Theorem 9), 143, 148, 150, 155 (Theorem 10), 157, 158, 161, 163, 168. all_sets_C.md: lines 3, 5–8, 55, 89, 150, 151, 181–190. All other π are types, kernels, measures of the Cauchy process. No further place | the table is complete |
| Theorem A | κ_f/15+1/4+ε/60+1/8 ≤ 1 for κ_f ≤ 9.1; with κ_f ≤ 5.55 a margin ≥ .23εT remains for T^{2/3} | correct |
| Theorem 9 | (κ_f+ε/4)(1+o(1))T+(ε/4)T | correct |
| **Theorem 10** | κ_f/8+1/4+ε/32 ≤ 1 ⟺ κ_f ≤ 5.75 (ε = 1); 8 log 2 = 5.545: value .975 | correct, narrow; the bound 8 log 2 of the sheet is really needed here (or a smaller number in (7.2)) |
| case T″ ≤ T/C_0 | E ≤ T+C ≤ κ_fT+C | correct |
| Parts 3, 4: "only 1 ≤ κ ≤ C_0" | every use of κ (lines 56, 58, 68, 74, 82, 84, 91, 119, 139) is a lower bound κT\|𝒦\| ≤ … or κT ≤ E ≤ C_0T+C; in line 82 s is chosen with "exponent ≤ κT/4", possible with an absolute constant because κ ≥ 1 | correct |
| Part 5 | ε = min{1,(κ−κ_f)/2}: κT ≤ ½(κ_f+κ)T+C(ε) | correct |
| all_sets_C.md quotes ASSEMBLY_4_B.md, not ASSEMBLY_5_B.md | I compared the two files: no statement and no number has changed | harmless; say it (cosmetic C5) |
| Section 3 | 4 log 2/π = .8825 | correct |

## 7. Fixes (complete texts) and cosmetic remarks

No fatal point, no false statement about exponents.

**F1 (addition (d): replace the bracket by a statement with proof).**

> **Proposition (d).** *For ε ∈ (0,1] there are θ > 0, C < ∞, depending on ε only: let Σ = Σ_1∪Σ′ be measurable, K = [a,b] ⊂ Σ_1 ⊂ [a−β,b+α], 2α+β ≤ b−a, α+2β ≤ b−a, |Σ′| ≤ θ|Σ_1|. Then C(S,Σ) ≤ Ce^{(π+ε)|S||Σ|} for every measurable S of finite measure; the same with S and Σ exchanged.*
> *Proof.* α+β ≤ (2/3)(b−a), so Σ_1 lies in one interval of length ≤ (5/3)|Σ_1|. We use the proof of Theorem U4 with its number K equal to 2, up to the definition of S^♯, Σ^♯ in 5.7; (FC) is not used there. In 5.0 take θ_1 and c_3 so small that 8c_3+2θ_1 ≤ ε/400 (a smaller c_3 is allowed: α, θ, B_*, n_0 are chosen after it, and 5.5, 5.6 need only ℓb_3 ≤ c_1c_3T and α small), and then θ, n_0 such that C_κ(θn+1) ≤ θ_1b_3 for n ≥ n_0. Let v be the dilation number of 5.1.
> (i) Let u be a dense block. #(Λ_a∩u) > (1−θ_1)b_3 and #Λ′ ≤ θ_1b_3, so u contains a point of Λ_1 ⊂ [va−vβ,vb+vα]. Hence Λ* ⊂ [va−vβ−b_3,vb+vα+b_3]. (ii) If u ⊂ [va,vb], then u ⊂ Λ_1, so u is dense; hence Λ* contains all integers of [va+b_3,vb−b_3]. (iii) As 1 ≤ b_φ ≤ θ_1n, Σ^♯ = Λ*+[−b_φ/2,b_φ/2] contains the interval [va+2b_3,vb−2b_3] and lies in [va−vβ−b_3−b_φ,vb+vα+b_3+b_φ]. Put w := 2b_3+b_φ, Σ^{♯♯} := Σ^♯∪[va−w,vb+w]. The added measure is ≤ 2(w+2b_3) ≤ (8c_3+2θ_1)n. The component of Σ^{♯♯} that contains [va−w,vb+w] is longer than v(b−a), and Σ^{♯♯} reaches beyond it at most vα on the right and vβ on the left. So Σ^{♯♯} is a set as in (b).
> (iv) Theorem C(b), with S and Σ exchanged and with ε_1, gives Cδ_3 ≥ δ(S^♯,Σ^♯) ≥ δ(S^♯,Σ^{♯♯}) ≥ c(ε)e^{−(π+ε_1)|S^♯||Σ^{♯♯}|}, and |S^♯||Σ^{♯♯}| ≤ (1+ε/20)T+2(8c_3+2θ_1)T+C ≤ (1+ε/15)T+C. With δ_3 = Ce^{3ε_1T}δ and ε_1 ≤ ε/20 this is δ ≥ ce^{−(π+ε/2)T}, as at the end of U4. ∎

**F2 (Section 5, rule).** Add after "only one of the sets has to be tight": "In this case the partner has ≤ Q cells at unbounded positions, and (L) is needed, which replaces S′ by S′+[0,x]. So either the class is stable under S′ ↦ S′+[0,x] for small x > 0 (as in (b)), or one uses Lemma 5 of round 3 for the finitely many shapes S′: E(S′+[0,x],Σ_1) ≤ E(S′,Σ_1)+ηT+C for 0 < x ≤ x_0(ε) and all Σ_1 with ≤ Q components."

**F3 (Section 5, two items of the list).** (i) "One set a union of ≤ 2 intervals, the other one arbitrary: known (FINITE_CASE.md, row C1 = Main Theorem of `abn-exponent-4/energy/constructor_A.md`, computer-assisted; the paper on two intervals treats equal lengths only)." (ii) "*Not possible:* rows C6, C7, C9, C11, C12, C13, C18, C19 and the first part of C20 … *Not examined:* C3, C4, C8, C10, C15."

**Cosmetic.**
- C1 ((R)): "[sheet; the form with cells is in its proof: every c ≤ c_0(q,η,κ′) is allowed, κ′ ≤ ¼, and the constant does not depend on c]".
- C2 ((P3)): "2A(S,T) ≤ 2max_Ku_S|T| ≤ |S||T|, since 2max u_S ≤ |S|".
- C3 ((L)): "S+[0,ε′|S|] or S+[−ε′|S|,0]; (b) is symmetric".
- C4 ((a)): "or until I⁺ is full" cannot occur for 1.2 (|I⁺| ≥ 1.2 > 1+c_1); it is needed in Section 5 for H < 1+c_1. The sentence "For T ≤ C(ε) use (N)" belongs to (a) as well.
- C5 (Theorem K): all_sets_C.md quotes ASSEMBLY_4_B.md; add "ASSEMBLY_5_B.md has the same statements and numbers".

## 8. Decisive points, own derivation

**8.1 From A ≤ ½ to one constant.** For a FIXED pair (S°,Σ_0) of finite unions E(S°,TΣ_0) ≤ (2πA(S°,Σ_0)+ε/10)T+C(S°,Σ_0,ε) for all T ≥ 1; this is the definition of A (limit T → ∞) together with (N) on bounded intervals of T. After (R), (R) the pair is (S°,TΣ_0) with (S°,Σ_0) in a list 𝓛(ε): subsets of the cells of fixed length c_1, resp. c_2, in a window of ≤ 1.3 (respectively ≤ 1.01L). The list does not depend on T, because the cells of Σ have the length c_2|Σ| = c_2T. So C(ε) = max over 𝓛(ε) is finite. A continuous family of shapes would not allow this step; the cells are essential.

**8.2 Why S° stays in the class (a).** The only danger is that the dense cells have smaller measure than S while the hull does not shrink. Filling up to measure ≥ 1+c_1 inside I⁺ repairs this: |hull| ≤ 1.2+c_1 ≤ 1.2(1+c_1). The same inequality H+c ≤ H(1+c) holds for every H ≥ 1, and this is the whole proof of the rule in Section 5.

**8.3 Why the new cells in (b).** The grid is not adapted to K: S* may reach c_3 farther than S, and its long component may be shorter than K by 2c_3. Covering [a−2c_3,b+2c_3] makes K″ longer than K by ≥ 4c_3 and reduces the reach by ≥ c_3 on both sides. So the closed conditions 2α+β ≤ |K|, α+2β ≤ |K| are not lost, even with equality.

**8.4 What Theorem C depends on.** (N), (R), (L), the definition of A, and (H) or (P3). It uses neither (FC) nor ASSEMBLY_5_B.md nor all_sets_C.md. (H) and (P3) rest on the reflection theorem (limit_theorem.md) and, for (H), on a verified computation.

## 9. Test, closing remarks

*Own test* (`check_C.py`; exact largest eigenvalues, hill climbing, T = 4 and 7). (a): 145 000 pairs with both hulls ≤ 1.2·measure (2 to 5 pieces, Σ 1 to 5 pieces): E(S,Σ) is always smaller than for two intervals (by ≥ .008, .052). (b): 184 000 pairs, S = K plus 1 to 4 pieces in the allowed reach, Σ 1 to 5 pieces anywhere: never larger than for two intervals; equality only when the pieces touch and S is an interval. [Two errors of my first version, a wrong output line and too few quadrature nodes for long Σ, were corrected.]

**(1) What is proved.** For the classes (a), (b), (d) the exponent is π with ONE constant C(ε) for all measurable sets, without hypothesis. This does not answer the question of the sheet (all pairs). Theorem K: κ* = κ_f, given the two files that are still under audit; it gives no new number today.

**(2) Novelty and credit.** No new search of the literature. The tools are credited in the text. Earlier results of this project for measurable sets with one constant: one interval, two intervals (row C1), one set that almost fills its hull (near_intervals.md, Theorem 12); (a) and (b) are not contained in them.

**(3) What was not checked.** The proofs of ASSEMBLY_5_B.md (Parts II, III) and of all_sets_C.md; the statements C1, C14 themselves; the proof of round 3, Lemma 4 (read, not audited again). HULLS_12_E.md and uniformity.md were audited by me before.

*Own program:* `EX/n131_kappaC_audit_code/check_C.py`, output `check_C.txt`.
