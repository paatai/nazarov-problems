Curated by Paata Ivanisvili

# N104: hostile audit of the text A (Theorems 1 to 5: duality, planar discs, averages of the definition of the core)

**Verdict:** no fatal gap. Theorems 1, 2, 5, Corollary 6 and Proposition 7: VALID. Theorems 3 and 4: VALID WITH FIXES (description of the result, credit, one reference; no change in a theorem or a proof). Audited text: n104_A_audit_version.md, md5 88ed4c2abc6c8136e8000c13b06beb65.
Started: Wednesday, 30 December 2026, 6:06 AM PT. The report of the blind reader was not opened. Finished: 6:27 AM PT.

## 1. Verdict per theorem

| claim | verdict |
|---|---|
| Theorem 1 (duality, attainment, sets that are finite unions of balls) | **VALID** |
| Theorem 3 (a)–(d) (bounds obtained from (1.1), (1.2) are averages) | **VALID WITH FIXES**: the statements (a)–(d) and their proof are correct; the line in the table of Section 0 and the last sentence of Section 10 say more than (a)–(d) (F1, F2) |
| Theorem 2 (a), (b) (planar discs return every average) | **VALID** |
| Theorem 4 (an average that gives (1.3), (1.5) for −∞ < κ ≤ 1/2, and n = κ = 1) | **VALID WITH FIXES**: the proof is complete and correct; the credit and one reference have to be corrected (F3, F4) |
| Theorem 5 ((1.3) in all dimensions through planar discs) | **VALID** as a statement and as a proof; the reading "the answer is yes" needs the qualification F2, because the proof contains a proof of (1.3) without (1.1) |
| Corollary 6, Proposition 7 | **VALID** |

There is no fatal gap. Nothing has to be changed in a theorem or in a proof; all fixes concern the description of the results, the credit and one reference.

## 2. Table: step, what I checked, result

| step | what I checked | result |
|---|---|---|
| (1) | splitting of a segment at x; x = y gives x ∈ A because δ < 1 | correct |
| Thm 1, Step 1 | λ_m is a measure (J ↦ μ_J(E) is Borel for Borel E); w ≤ λ_m+(w−λ_m)_+; holds for every Borel A | correct |
| Thm 1, Step 2 | S compact, 𝓜 compact, L affine and weak* continuous in m; formula for the left side by a Hahn decomposition and regularity; penalty B·max(0,·) and the scaling g' = δg/(δ+τ); attainment (a supremum of continuous functions of m is lower semicontinuous) | correct; one slip of notation (C1) |
| Step 3, (3), (α) | uniform limit (ln(1/q) is uniformly continuous, q ≥ εδ/2), q ≤ (1−2ε)g+εδ/2 | correct |
| Step 3, (β) | pieces of equal parity have distance 2r, so they use disjoint parts of the process; Σ(2r/L)² ≤ 1.5r/d for L ≥ d ≥ 8r; Hoeffding | correct |
| Step 3, (γ), (δ) | {t : a ≤ L²(t−t_0)²+h < b} has measure ≤ 2((b−a)/L²)^{1/2}; number of points O(r^{−n}); s = r^{2n+1}; union bound over O(s^{−2n}) segments | correct |
| Step 3, w | mean value on supp g, event (4) of probability → 1, w(K∖A) ≤ w(K); w may have atoms or be singular (Fubini only) | correct |
| Thm 3 (a), (b), (d) | reduction to Theorem 1; the class of sets A may be restricted to finite unions of balls | correct |
| Thm 3 (c) | Σ is Borel (smallest index); ν_1(K∖A) ≤ q(K∖A) for all A; equality for A_1 | correct, for each A_1 separately |
| Thm 2 (a), (8), (i), (ii) | both inequalities in (8), t ≤ δs, layer cake with the concave inverse function τ(ρ), case x_i = y_i | correct |
| Thm 2 (a), exceptional set | the directions of e(τ) form an interval, so a start point of an arc is met; t > δ(s+t); angle; area b_R; the exceptional set is contained in a set that does not depend on A | correct |
| Thm 2 (a), conclusion | X, 1−(1−X)^δ ≤ δX/(1−X), lower bound of the area of the shell, order of ε_R | correct; needs R ≥ const·k²δ^{−4} |
| Thm 2 (b) | reverse Fatou lemma for F_{r_j}, also for x = y; à is Borel and satisfies (1) with δ+ε < 1; portmanteau theorem for the relative interior of F_r; the maps T_k do not depend on A, ε | correct |
| Thm 4, Step 1 | (α), (β), the identity 1−N(δb_0), inclusion (δb_0,l] ⊃ δ(b_0,l]+(1−δ)(0,l], monotonicity of Φ_κ(r)−δr for all κ ≤ 1, b_0 = 0, infinitely many gaps, density unbounded at 0 | correct |
| Thm 4, Step 2 | 𝒫 compact, Milman, Choquet, theorem of Fradelizi–Guédon compared with the source, point masses, monotone density | correct; reference F4 |
| Example | recomputed: the value is the volume of the part of K outside the ball of radius u | correct |
| Thm 5 | A∖A_δ is a projection of a Borel set; inner regularity; chain (2), (10) | correct |
| Cor 6, Prop 7 | all implications; the mass of m_{J'} is at most δ'/δ, because δ times the mass is at most Λ_w(m) ≤ δ' | correct (C3: m = 0) |

## 3. Issues

**Fatal:** none.

**To be fixed (wording, credit, one reference; no proof changes)**

**F1. Table of Section 0, line "Theorem 3": more than Theorem 3 (c) says.** The table claims that every bound obtained through "any Borel map (also several maps, …)" *is* an average. With several maps, (1.2) gives q(K∖A) ≤ β with a set function q that is not additive, and (c) proves only: for every single A_1 there is an average, which depends on A_1, and which gives this inequality for A = A_1. *Replacement for the line:* "Every bound w(K∖A) ≤ c for all A with C ⊂ A_δ, with a fixed measure w and a fixed number c, follows from such an average, however it is proved. This covers every application of (1.1) or (1.2) through one Borel map, with added points and with core points that depend on A, if the lower bound for the measure of the core does not depend on A. An application with several maps gives a bound q(K∖A) ≤ β with a set function q that is not additive; for each single A it follows from an average, which depends on A."

**F2. The two sentences that give the answer (Section 0, "Answer …", and the end of Section 10).** The sentence "So a derivation in which (1.1) gives more than the definition does not exist for bounds of this kind" is not proved, and it goes beyond the correct paragraph "What Theorem 3 says and what it does not say": Theorem 1 speaks about results and not about derivations. Also "(1.1) … gives in the limit |K∖A| ≤ …" omits that C ⊂ A and (10) are used. *Replacement for Section 10:* "Can one go in the opposite direction? In a formal sense, yes. Let C be a compact part of A_δ. There are a measure m on the segments from C to K and maps from large planar discs to K, which depend only on K, C and δ, such that (1.1) for these discs, applied to preimages of A (slightly changed, see Theorem 2(b)) with a disc added, gives in the limit λ_m(K∖A) ≤ δ|m|; together with C ⊂ A and (10) this is |K∖A| ≤ |K|−(δ|C|^{1/n}+(1−δ)|K|^{1/n})^n, and for C → A_δ it is (1.3), in all dimensions (Theorem 5). But (1.1) can be left out of this proof: the inequality λ_m(K∖A) ≤ δ|m| is also an immediate consequence of the definition of A_δ, and the exponent comes from (10), a statement about the pair (K,C) which is proved with the Brunn–Minkowski inequality and needles. This is not special to our proof: every bound |K∖A| ≤ c that holds for all A with C ⊂ A_δ follows from one average of the definition over segments that start in C and from C ⊂ A (Theorem 1). So (1.1) is never needed for a bound of this kind. This is a statement about the bounds, not about the possible ways to prove them." *In Section 0* replace "but in this derivation, and in the result of every other one, (1.1) gives only averages …" by "but in this derivation (1.1) gives only averages of the definition of A_δ over segments that start in C, and it can be replaced by the definition; every bound of this kind, however it is proved, follows from such an average and from C ⊂ A; the exponent 1/n comes from a fact about the pair (K,C)."

**F3. Credit for Theorem 4.** Section 8 says only that "the estimate on the gaps … is in both papers in the language of the set A". In fact the whole proof is the dual form of the proof in [Fra09, proof of Theorem 1] for s ≤ 1/2 (read by me in arXiv:0807.0080, Section 4 there): the same theorem of Fradelizi and Guédon reduces to s-affine measures on segments, only the monotonicity of the density is used, the gaps are treated by an integration by parts (here: a mixture of segments that start in C) and the first gap by s-concavity. *Replacement for this half-sentence:* "Theorem 4 is the dual form of the proof of [Fra09, Theorem 1] for s ≤ 1/2: there, too, the theorem of [FG04] reduces to measures with monotone density on segments, the gaps are treated by an integration by parts, and the first gap by s-concavity; [BN07, Sections 4 and 5] treats general densities on an interval with one exceptional gap and a decreasing rearrangement. New is that the estimate is written as a measure m that does not depend on A."

**F4. Reference for the weak\* compactness.** Fradelizi and Guédon quote it from C. Borell, Convex measures on locally convex spaces, Ark. Mat. 12 (1974), 239–252, Theorem 2.2, and not from Period. Math. Hungar. 6 (1975), which they use for the densities. (I read their paper, not the two papers of Borell.) *Replacement:* cite "[Ark. Mat. 12 (1974), Theorem 2.2], as in [FG04]", or add the proof: Let ν_j → ν weak\*, ν_j κ-concave on K, κ > −∞, E, F compact with ν(E), ν(F) > 0, H = τE+(1−τ)F. Let E_ε, F_ε be the open ε-neighbourhoods and H_ε the closed one. Then τE_ε+(1−τ)F_ε ⊂ H_ε and ν(H_ε) ≥ limsup ν_j(H_ε) ≥ liminf (τν_j(E_ε)^κ+(1−τ)ν_j(F_ε)^κ)^{1/κ} ≥ (τν(E)^κ+(1−τ)ν(F)^κ)^{1/κ}, because liminf ν_j(E_ε) ≥ ν(E) and the mean is increasing and continuous. Let ε → 0.

**Cosmetic**

C1. Step 2 of Theorem 1: "δ|m| > w(K) = Λ_w(0)" must read "δ|m| > w(K) ≥ w(K∖C) = Λ_w(0)".
C2. Theorem 4 mentions (1.5), which is not defined. Add: "(1.5) is the inequality μ(A) ≥ Φ_κ(μ(A_δ)) for κ-concave μ, [BN07, Theorem 1.1]".
C3. Corollary 6, (ii) ⟹ (iii): for m = 0 take β_0 = 0; nothing is to be proved.
C4. Theorem 4, Step 2: begin with "If w(C) = 1, take m = 0". Then for n = κ = 1 the measure w is not a point mass and is uniform on a segment.
C5. Theorem 1 could say that the supremum need not be attained: K = [0,1], C = {0,1}, w = dx has the value δ (g = δ, m = the segment [0,1]), but |K∖A| = δ would force |(K∖A)∩[0,h]| = δh for all h, which no set satisfies.
C6. Theorem 2 (a): the certified core points form one set for all A, C'_R = {z ∈ D_R : |z| ≤ R−3/δ, or the angle between z and every α_j is larger than πℓ/(2|z|)}. This is worth a sentence, because the sheet says of its own derivation (insertion of a ball) that the core points are known only after A.
C7. Theorem 2 (a): add "for R ≥ c_0k²δ^{−4}" (only then is b_R small compared with R).

## 4. The points that decide the validity, own derivations

**D1. Theorem 1, Step 3 (from functions to sets, for all segments at once): a second proof, without probability and without nets.** Let g ∈ 𝒞, μ_J(g) ≤ δ for all J ∈ S, 0 < ε < 1, g' = (1−ε)g, and let 2d > 0 be the distance of supp g from C. With the fractional part {·} put, for j ≥ 1 and θ ∈ [0,1),
G_θ = {x ∈ K : {j|x|²+θ} < g'(x)}, A = K∖G_θ.
A is Borel and C ⊂ A. If |x−y| ≤ d, x ∈ C, then [x,y]∩G_θ = ∅. Let |x−y| ≥ d. On the segment the phase is φ(t) = at²+bt+c with a = j|x−y|² ≥ jd².

*Claim.* If a ≥ 1, then for every interval I ⊂ [0,1] and λ ∈ [0,1] the measure of {t ∈ I : {φ(t)} < λ} differs from λ|I| by at most 7a^{−1/3}. *Proof.* Let M = a^{1/6}. The set |φ'| < M√a is an interval of length at most M/√a = a^{−1/3}. The rest of I consists of at most two intervals on which φ is monotone with |φ'| ≥ M√a. A full period of φ there has a length T ≤ 1/(M√a); φ' changes on it by at most 2aT ≤ 2√a/M, so the quotient of the largest and the smallest value of |φ'| is at most 1+2/M², and the share of {φ} < λ in this period differs from λ by at most 2/M² = 2a^{−1/3}. At most four periods are incomplete, each of length at most a^{−2/3}. ∎

Cut [0,1] into N equal intervals; let ω_N be the largest oscillation of g' on sets of diameter diam(K)/N. The claim with λ = max g' on each piece gives
μ_J(G_θ) ≤ μ_J(g')+ω_N+7N(jd²)^{−1/3} ≤ (1−ε)δ+ω_N+7N(jd²)^{−1/3}.
Choose N with ω_N ≤ εδ/2 and then j so large that the last term is ≤ εδ/2. Then μ_J(K∖A) ≤ δ for all J ∈ S and all θ, so A ∈ 𝒜(C) for every θ. By Fubini ∫_0^1w(G_θ)dθ = ∫g'dw. Hence some θ has w(K∖A) ≥ (1−ε)w(g). ∎

This holds for every finite measure w, also with atoms. So the most delicate step of Theorem 1 is confirmed in two independent ways. The proof could replace Step 3 of the text (then one loses only the addition that A may be a finite union of balls).

**D2. Theorem 3: which procedures are covered, and in which sense.** Let an application of (1.2) give μ'(M')+(measure of the part of K' that is removed because of K∖A) ≤ 1−μ'(core)^{δ'}.
(i) One Borel map and a lower bound γ for the core for all A: the bound is linear in 1_{K∖A}, and one average serves for all A.
(ii) Several maps, union of the preimages removed: for each A_1 there is an average that gives the inequality for A_1. I see no reason why one average should serve for all A, and the text does not claim it in (c); see F1.
(iii) Other constructions, for example K' = K×K and the removed set (K∖A)×(K∖A): the inequality is ν(K∖A)² ≤ β. Neither (b) nor (c) applies to it, but its consequence ν(K∖A) ≤ β^{1/2} is of the form (6), and (a) applies.
(iv) If the lower bound for the core depends on A, only a bound with a fixed number that is finally derived is covered, by (d).
(v) Final inequalities that are not of the form w(K∖A) ≤ c are not covered at all. (1.3) for all A is the family of the bounds of this form over all compact C, so it is covered.
In all cases the reason is Theorem 1 alone: *every true* bound of the form (6) is an average. (1.1) and (1.2) play no role in the proof of (a) and (d); this is why Theorem 3 says nothing about derivations (F2).

**D3. Theorem 4: the needle and the use of the theorem of Fradelizi and Guédon.**
(a) *Needle, own derivation.* Let ψ be nonincreasing on [0,l], F = C∩[0,l], b_0 = min F, N(u) = ν((u,l]). To the right of a point a' ∈ F the function ψ is on the whole gap a mixture of the functions 1_{(a',h)}, that is, of densities of segments that start at a' ∈ C; so ν itself is the average on all these gaps, with the cost δ(N(b_0)−ν(F)). To the left of b_0 put a segment [0,b_0] with constant density h; the cost is δb_0h+∫_0^{b_0}(ψ−h)_+. It is minimal if |{ψ > h}| = δb_0, i.e. h = ψ(δb_0), and then equal to ν([0,δb_0]) = 1−N(δb_0). This is the number in the text, and it shows that the choice in (β) is the best one of this form. Convexity of ν is used once: (δb_0,l] ⊃ δ(b_0,l]+(1−δ)(0,l] gives N(δb_0) ≥ Φ_κ(N(b_0)). The last step (Φ_κ(r)−δr is nondecreasing) also follows without calculation: Φ_κ(r) is the κ-mean of r and 1, for κ ≤ 1 it is concave in r, and Φ_κ'(1) = δ, so Φ_κ' ≥ δ on (0,1].
(b) *The quoted theorem, compared with the source* (Discrete Comput. Geom. 31 (2004), Theorem 1): K compact and convex, s ∈ [−∞,1/2], f: K → R upper semicontinuous, 𝒫_f the s-concave probability measures on K with ∫f ≥ 0; the extreme points of conv 𝒫_f are exactly the point masses with f(x) ≥ 0 and the s-affine measures on segments with ∫f = 0 and a sign condition. Here f = 1_C−z is upper semicontinuous because C is closed; "s-affine" means for a segment that ψ^{s/(1−s)} (or lnψ) is affine on the support, so ψ is monotone; the sign condition is not needed. The source speaks about conv 𝒫_f and not about its closure; the text closes this gap correctly by Milman's theorem (as the source does in the proof of its Theorem 2). The restriction κ ≤ 1/2 is harmless: (1.3) needs κ = 1/n, and n = 1 is treated directly. The range 1/2 < κ < 1 (only n = 1) is not claimed.
(c) *Measurability.* Ψ is a supremum of weak\* continuous functions ν ↦ ν(g), so it is lower semicontinuous and the integral ∫Ψ dP makes sense. It is not even needed: ν(g) ≤ 1−Φ_κ(z) holds for every extreme point ν and every admitted g.

## 5. Tests (linear programs, examples)

Programs and outputs are in `code_n104_A_hostile/`. They decide nothing; every step was checked by hand.

1. `lp_theorem1.py` (K = [0,1], C = one or two of 12 cells, random weights w, δ from 0.1 to 0.85; 12 cases). Primal and dual linear programs were solved separately: they agree up to 6·10^{−16}. The same problem for honest sets (unions of cells of length 1/12, 1/24, 1/48, 1/96, integer programs with a time limit, so the values belong to admissible sets) gives values that increase to the value of the linear program, e.g. 0.2423, 0.2482, 0.2921, 0.2921 against 0.2921, or 0.5972, 0.6673, 0.6988, 0.7038 against 0.7168.
2. `plane_sets_discs.py`, part P1 (unit square, 10×10 cells, exact lengths of segments in cells, volume and random weights; 6 cases): primal = dual; for w = volume the values are below 1−Φ_{1/2}(|C|). P2: random unions of balls made from the optimal g, r from 0.016 to 0.001: the volume of K∖A tends to the value of the linear program; the largest excess of μ_J(K∖A) over δ is 0.03–0.09 and decreases slowly, as expected from the order (r/|J|)^{1/2}. This is an illustration, not a confirmation; the confirmation is the proof and D1.
3. P3: Theorem 2 (a) for δ = 1/2, two arcs, E_1 = (1/2,1], E_2 = (1/4,1/2]: the points of D_R outside the core were searched on a grid; area about 0.2–0.45·R^{1/2} for R = 100, 400, 1600, far below b_R; (7) holds.
4. `needles_and_balls.py`: (A) 120 random needles, κ from −3 to 1/2, δ from 0.02 to 0.97: the explicit measure m of Step 1 has a value ≥ the linear program (up to 3·10^{−15}) and ≤ 1−Φ_κ(Z). (C) 120 densities on a line that need not be monotone: Ψ ≤ 1−Φ_κ. (B) unit ball in dimensions 2, 3, 5 with C a union of spherical shells (here the optimal g is radial, so Ψ is a linear program for g(r); only finitely many of the conditions were used, 40 radii and 41 angles for each starting radius): Ψ ≤ 1−Φ_{1/n} in 12 cases, and equality for the concentric ball C (four cases, six digits).
5. `quadratic_phase.py`: the uniform estimate in D1; the largest error over segments of length ≥ 0.1 decreases from 0.22 (j = 100) to 0.02 (j = 30000).

## 6. Order of the constants, end points

- *Theorem 2 (a).* b_R/(2πR) = 3kδ^{−2}(2R+1)^{1/2}/(2R), so ε_R = O(kδ^{−2}R^{−1/2}) is right for R ≥ c_0k²δ^{−4}. For δ → 0 only R has to grow; for δ → 1 nothing happens.
- *Theorem 1.* |m| ≤ w(K)/δ is right; even |m| ≤ w(K∖C)/δ, since δ|m| ≤ Λ_w(m) ≤ Λ_w(0). The number w(K)/δ tends to infinity for δ → 0; δ = 0 is excluded. For δ = 1 the theorem is trivial (m = 0). In Theorem 2 (b) the parameter δ+ε stays below 1. All statements are for a fixed δ ∈ (0,1); no uniformity in δ is claimed or used.
- *Degenerate cases of Theorem 1.* C = K: both sides are 0. x = y: μ_J is a point mass in C and is not seen by K∖C. C a point, n = 1, atoms of w outside of C (the value is then the full mass of the atoms) and atoms in C (value 0): correct. That K has interior points is not used in Theorem 1.
- *Degenerate needles.* Point masses occur only in C (z > 0 and z < 1 are both used here) and have Ψ = 0. b_0 = 0: treated. b_0 = l is impossible, since ν(C) > 0. Infinitely many gaps: the masses add up. The density may be unbounded only at 0, and only ψ(δb_0) with δb_0 > 0 is used; for κ < 0 a density (affine)^{(1−κ)/κ} is bounded on [a,b], because otherwise it is not integrable. A constant density is monotone in both directions; either orientation is admitted.
- *Values of κ.* Φ_κ is defined for κ < 0, since r > 0. κ = 0 is the limit. For κ = −∞ the inequality would be the trivial one.

## 7. Answer to the question of the source; what is open

The source has no precise question, only the remark (Introduction, pp. 54–55, before the general inequality (1.5)): "it is not clear whether one can go in the opposite direction", with a comparison with the two forms of the Brunn–Minkowski inequality. The text gives three things.

1. *A complete derivation of (1.3) in which (1.1) is used as a black box* (Theorem 5), for all n and all convex bodies, even with planar discs only. In this formal sense the answer is yes. It does not contradict Theorems A and B of the sheet: the maps T_R are not affine, and infinitely many applications are used (a limit k → ∞). In contrast to the insertion of a ball on the sheet the core points can be fixed before A (C6).
2. *But (1.1) can be removed from it.* Theorem 4, the definition of A_δ and C ⊂ A give (1.3) at once; this is Fradelizi's proof in dual form (F3). So Theorem 5 is not a proof that the dimension-free inequality "contains" the sharp one.
3. *Theorem 1 explains why:* for a fixed C the bound |A|^{1/n} ≥ δ|C|^{1/n}+(1−δ)|K|^{1/n} for all A with C ⊂ A_δ is equivalent to the statement (10) with κ = 1/n about the pair (K,C), in which no set A occurs. Hence every proof of (1.3), with or without (1.1), proves (10) for all pairs. This is, in my opinion, the real content of the text, and the sheet should be formulated in this way (wording in F2).

*What is still open.* Theorem 3 excludes no derivation, it only describes the results. Whether there is a derivation in which (1.1) cannot be replaced by the definition, or in which the exponent 1/n arises from a change of scale as in the Brunn–Minkowski case, without localization or an equivalent proof of (10), is not decided; it is also not a precise question. I recommend the status "answered in a precise sense (duality); the word 'derive' has no canonical meaning" instead of an unqualified "yes".

## 8. Novelty and credit

Read by me: [FG04] (Theorem 1, Theorem 2 and its proof, definitions), [Fra09] in arXiv:0807.0080 (Section 4 there: reduction and the case s ≤ 1/2), [BN07] (Introduction, Theorem 1.1, Section 4, beginning of Section 5), the first section of [NSV02] in arXiv:math/0108212 (the remark on end points is there, as the text says). Three searches (dilation inequality with duality, minimax or linear programming; derivation of the sharp inequality from the dimension-free one; sets with prescribed density on segments and extremal problems) and a search for the words "dual", "minimax", "linear program" in arXiv:2512.10848, arXiv:2104.04705 and in Bobkov–Melbourne, Probab. Surveys 13 (2016): no result like Theorems 1, 2, 3. The "dual form" in the paper of Bobkov and Melbourne (Section 5) is only the passage to complements. This was a short search, not a systematic one.

*Credit.* Known: linear programming duality with a minimax theorem; localization; the proof of (1.3), (1.5) for κ ≤ 1/2 by [FG04] and monotone densities ([Fra09], see F3). New, as far as I can see: the formulation of A ↦ A_δ as a linear program and the passage from functions to sets for all segments at once (Theorem 1), the certificate that does not depend on A (Theorem 4 as a statement), and the disc maps (Theorem 2), which generalize the insertion of a ball (Remark 6.1 of the paper on segments). The paper of Bobkov and Melbourne, which extends (1.5) to infinite-dimensional spaces, could be added to the references.

## Log
- 6:06 AM PT skeleton saved, md5 of the text checked
- 6:06 AM PT text read completely once
- 6:09 AM PT sheet read ((1.1)-(1.3), definition of the core, question). First derivation by hand: Theorem 1 (Steps 1-3), Theorem 3 (a)-(d), Theorem 2 (a), (b), Theorem 4 (Steps 1, 2, example), Theorem 5, Corollary 6, Proposition 7: no error found; to do: wording of Theorem 3, statement of the theorem of Fradelizi-Guedon, tests
- 6:10 AM PT lp_theorem1.py: 12 random cases on a line: |LP - dual| <= 6e-16; honest sets (integer programs) increase to the LP value. Fradelizi-Guedon 2004, Theorem 1 opened: s in [-infinity,1/2], K compact convex, f upper semicontinuous, extreme points of conv P_f exactly as quoted
- 6:11 AM PT needles_and_balls.py: 120 random needles (kappa from -3 to 1/2, delta from 0.02 to 0.97) and 12 rotation-invariant examples in the ball: Theorem 4 confirmed, equality for the concentric ball
- 6:11 AM PT second reading, part 1 (lines 1-62: setting, Theorem 1, Steps 1, 2, 3 (alpha)-(gamma)): every line confirmed; one slip in Step 2 (= instead of >=)
- 6:12 AM PT second reading, part 2 (lines 62-112: Theorem 1 (delta), measure w, remarks; Theorem 3; Theorem 2 (a)): every line confirmed
- 6:13 AM PT second reading, part 3 (lines 112-152: Theorem 2 (b), remarks 4-6, Theorem 4 Steps 1 and 2, example): every line confirmed; smallest supplements: point masses in the case kappa = 1
- 6:15 AM PT second reading, part 4 (Theorem 5, Corollary 6, Proposition 7, Sections 7-11): mathematics confirmed; wording to be corrected in the table of Section 0 (several maps), in Section 10 (last sentence); (1.5) not defined
- 6:16 AM PT plane_sets_discs.py, first run: P1 and P3 as expected; P2 mixes short and long segments (excess of order sqrt(r/|x-y|)), so I separate the lengths and go to smaller r
- 6:17 AM PT plane_sets_discs.py final run: planar LP = dual, volume below 1-Phi_{1/2}; random unions of balls: excess over delta small, slow decay (order sqrt(r)); discs: area outside the core of order sqrt(R), far below b_R. Source BN07 opened (text of the article): definition of the core, (1.1)-(1.3), (1.5)
- 6:17 AM PT literature: two searches (dilation inequality with duality / linear programming / minimax; derivation of the sharp inequality from the dimension-free one): nothing that contains Theorems 1-3; next: compare Step 1 of Theorem 4 with the one-dimensional proofs in BN07 and Fra09
- 6:17 AM PT Fra09 opened (arXiv 0807.0080): for s <= 1/2 the same reduction (Fradelizi-Guedon, s-affine needles, only the monotonicity of the density is used)
- 6:19 AM PT Fra09, Section 3 read: for s <= 1/2 the proof is the primal form of Theorem 4 (same needles, same gaps, first gap by s-concavity); credit to be made explicit. In Theorem 2 (a) the certified core points form a set C'_R that does not depend on A (own remark)
- 6:19 AM PT reference: Fradelizi-Guedon take the weak* compactness from Borell, Ark. Mat. 12 (1974), Theorem 2.2, not from the paper of 1975 named in the text. Remark 6.1 of the paper on segments: number confirmed. Test (A) of the needles made exact at delta*b_0, new part (C): densities that are not monotone
- 6:20 AM PT needles_and_balls.py final run: certificate >= LP up to 3e-15 on 120 needles; bound 1-Phi confirmed on 120 densities that need not be monotone and on 12 examples in the ball
- 6:21 AM PT Section 2 saved
- 6:21 AM PT Section 3, first part (F1, F2) saved
- 6:22 AM PT Section 3, second part (F3, F4, C1-C7) saved
- 6:24 AM PT own second proof of Step 3 of Theorem 1 found: sets {frac(j|x|^2+theta) < g(x)}, uniform along all segments because the phase is quadratic; small test quadratic_phase.py
- 6:24 AM PT Section 4, first part (D1, D2) saved
- 6:25 AM PT Section 4 (D3) and Section 5 saved
- 6:25 AM PT Section 6 saved; survey 2512.10848 and the paper 2104.04705 searched for the words dual, minimax, linear program
- 6:25 AM PT paper of Bobkov and Melbourne (Probab. Surveys 13, 2016): the 'dual form' there is checked
- 6:26 AM PT Sections 7 and 8 saved, verdict line written; third search made
- 6:27 AM PT proofread completely; corrected: title, section number in Fra09, wording of F2; report finished
