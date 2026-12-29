Curated by Paata Ivanisvili

# Hostile audit A, supplement: Theorem 1′ and Remarks 1, 2, 3, 7, 8 of the blind reconstruction (N019)

**Target:** `targets/bumps-no-exact/blind_reconstruction_A.md`, md5 8d27d40b4017830120a332338cfe6ca5: Section 7 (7.1–7.5) and Remarks 1, 2, 3, 7, 8 of Section 6. The text was judged on its own, without use of (H3) of my first audit.
**Time:** Tuesday 29 December 2026, start 11:06 PT, end 11:33 PT.
**Read.** The whole file. Line by line: Sections 0, 1, 3.3–3.5, 7 and the five remarks. Section 7 uses from the earlier sections: (0.1), Fact 2, the proof of Lemma 1, κ and the monotonicity argument of 1.3, (1.3) and the proofs of (1.6) and (1.7), and 1.6. I checked all of these; they are correct. In the remaining sections (2, 3.1, 3.2, 4, 8) I saw no error, but they were not part of the task.
**Programs:** `code_audit_A/supplement_section7.py`, `code_audit_A/supplement_remarks.py`, with outputs. They are independent of `code_blind_A/`.

---

## 1. Verdicts

| Item | Verdict |
|---|---|
| Theorem 1′, existence of w, v ∈ L¹ with bounded supports, (i) and (ii′) | **VALID** |
| 7.1 the pair, (7.1), (7.2) | **VALID**; the constant 1/10 is sharp |
| 7.2 (7.3), (7.4) | **VALID** |
| 7.3 the potentials, (7.5) | **VALID** for all cubes with μ°(Q)ν°(Q) > 0, of every size |
| 7.4 proof of (i), choice of θ(n), lower bound on a whole cube B_z, truncations | **VALID**; no circularity in the choice of θ(n) |
| 7.5 Lemma 1 for densities, (ii′) | **VALID** |
| Theorem 1′, last two sentences (pairs, families, 𝓑_𝒯) | **VALID WITH FIXES** (wording only: S1, S2) |
| Remark 1 | **VALID** |
| Remark 2 | **VALID WITH FIXES** (statement correct; two of the three examples need a comment: S3) |
| Remark 3 | **VALID WITH FIXES** (one phrase: S4) |
| Remark 7 | **VALID** |
| Remark 8 | **VALID**; it is stronger than (H6) of my first audit and replaces it (S5, S6) |

No gap and no false statement. No proof has to be changed.

---

## 2. Fixes, in words that can be copied

**S1 (Theorem 1′, last paragraph of the statement).** "Family" and "the same holds for 𝓑_𝒯" should be written out:
"Consequently, let 𝒯 be a set of Calderón–Zygmund operators that contains the Riesz transform in (i). There is no family 𝓕 of pairs of bumps, defined for absolutely continuous measures, such that for all absolutely continuous measures μ and ν: (μ,ν) ∈ 𝓑_𝒯 if and only if [μ,ν]_{β,γ} < ∞ for all (β,γ) ∈ 𝓕. (All conditions of the family are required. For 𝒯 = the set of all operators this is the statement for 𝓑.)"
Optional addition: "For n ≥ 2 the statement has content only if the A₂ condition is necessary for 𝓑_𝒯, for example if 𝒯 contains all n Riesz transforms. For 𝒯 = {R} no pair of bumps is necessary." Proof for densities, n ≥ 2: with p_j = 10^je₁, q_j = p_j+e₁, r_j = 4^{−j}/4 let μ and ν have the mass 2^j uniformly distributed on B(p_j,r_j) and on B(q_j,r_j), j ≥ 1. The kernel (x_n−y_n)|x−y|^{−n−1} is at most 2^{n+2}r_j = 2ⁿ4^{−j} between B(q_j,r_j) and B(p_j,r_j), so the diagonal blocks have norms ≤ 2ⁿ2^{−j}, and the rest is of Hilbert–Schmidt type. So (μ,ν) ∈ 𝓑_{{R}}, but on p_j+[−½,3/2)ⁿ the product of the averages is 4^{j−n}.

**S2 (Section 7, first lines).** "One may ask whether exact bumps exist at least for weights. They do not." is too short. Write:
"One may ask whether an exact condition of this form exists at least for weights, that is, for all pairs of nonnegative locally integrable functions. It does not. (For smaller classes the answer can be different: if w and v are A_∞ weights, then Σ_{Q∈S,Q⊂R}w(Q) ≤ Cw(R) for all sparse S, and the same for v; so the A₂ condition is necessary and sufficient. The functions w and v below vanish on large sets.)"

**S3 (Remark 2, examples).** Replace the list of examples by:
"Examples: the class 𝓑_𝒯 for every set 𝒯 of operators that contains the Riesz transform of (i) (for n ≥ 2 and this operator alone the statement is true but empty, because the A₂ product is not bounded on this class); the class for all operators that are bounded on L²(dx) and have a Borel kernel K(x,y), defined for all x ≠ y, with |K(x,y)| ≤ C|x−y|^{−n}, without any smoothness. (The class of the pairs without common atoms with N₂(μ,ν) < ∞ is not a new example: by Theorem 1.4 and Proposition 8.1 of the paper it is 𝓑.)"
Reason for "Borel, defined for all x ≠ y": without smoothness a kernel that is given only almost everywhere does not define T_μ for singular μ.

**S4 (Remark 3, last two sentences).** Write "in all cubes Q with σ(Q) > 0" instead of "in all cubes", and instead of "it cannot contain an additional logarithm":
"so for such σ the quotient of β_Q(σ) and Σ_{k≥0}2^{−kn}⟨σ⟩_{2^kQ} is bounded over the cubes with σ(Q) > 0; an additional factor that is unbounded on these cubes, such as a power of log⟨σ⟩_Q when the averages are unbounded, is impossible."

**S5 (Theorem 3 (c), (d), final form).** After Remarks 7 and 8 one can state:
"(c) Let (β,γ) be as in (b). Suppose that β_{λQ+b}(σ^{λ,b}) = λ^{−n}β_Q(σ) for λ > 0, b ∈ ℝⁿ, and that β_Q(σ) ≤ C₀β_{Q′}(σ) if Q ⊂ Q′, ℓ(Q′) ≤ 2ℓ(Q). Then β_Q(δ_a) = ∞ for every cube Q and every interior point a of Q.
(d) Suppose in addition that β_Q(tσ) = tβ_Q(σ) for t > 0 and that β_Q(σ) depends only on the restriction of σ to Q. Then β_Q(m) = ∞ for every cube Q with m(Q) > 0."
Homogeneity and locality cannot be omitted in (d); see Section 6.

**S6 (correction of my first audit).** In F7 replace "see (H6) for all cubes whose interior contains [0,1]ⁿ" by "by Remark 8 of the blind reconstruction (d) holds for every cube Q with m(Q) > 0". (H6) is correct but superseded.

**S7 (optional, 7.4).** The constants can be made explicit, which shows that nothing depends on θ: c_n = 10√n(n+2)2^{n+1}, c′_n = 48√12·10^{n−1/2}Σ_{j≥0}(j+2)2^{−j(n−1/2)}, and θ(n) = n/(20c_nc′_n) satisfies the three conditions (for n = 1: c₁ = 120, c′₁ ≤ 7926, and θ(1) = 5·10^{−8} is admissible). In 7.5 write C = C(β,γ,σ).

**S8 (no fix, a limit of the statement).** w and v vanish on large sets. The source allows this ("non-negative functions"), so Theorem 1′ is a statement about weights in its sense. If one wants w, v > 0 almost everywhere, 7.5 does not apply directly, because it needs points of Q at a positive distance from the support. One would add to both functions a small function such as min(1,dist(x,Ce_n))ⁿ(1+|x|)^{−2n−1} and use, besides the holes, normalized Lebesgue measures on cubes where the density is flat, as in (H3) of my first audit. I have only sketched this; it should not be claimed.

---

## 3. Section 7, line by line

### 7.1
- The points a+(7/5)u, a+(9/5)u, a+(11/5)u, a+(13/5)u divide the gap (a+u,a+3u) into five equal parts of length 2u/5 = 4^{−k}/10. Points of F outside of G_I are farther away than an end point of G_I, and for p, q in different gaps the two distances to the ends add. So (7.1) holds, with equality for neighbours (exact arithmetic for the generations 0–7).
- μ₁(ℝ) = Σ2^{k+1}a_k = 2; Σ2^{k+1}b_k = 2Σ(k+1)4^{(1−2n)k} ≤ 2·16/9 = 32/9. (7.2): an interval of 𝓘_k contains 2^{j−k} intervals of 𝓘_j with two points of Y_j each; the series telescopes. Correct.
- The cubes B_p are disjoint (sides ≤ g(p)/5000, distances of the centres ≥ max g/10), so ν°(B_z) = b_k. w is unbounded near C, but integrable; v is bounded. Both facts are compatible with the statement.

### 7.2
- For r ≥ 1: μ₁ ≤ 2, ν₁ ≤ 32/9, ρ = 1. For 4^{−i−1} < r ≤ 4^{−i}: 4^{−j}/10 ≤ r gives 4^{i−j} ≤ 10 < 16, so j ≥ i−1. At most two intervals of 𝓘_{i′} meet [p−r,p+r], since 2r ≤ 2·4^{−i′}. Number of points ≤ 2·2^{j−i′}·2. Correct.
- 4Σ_{j≥i′}2^{j−i′}a_j = 4·2^{−i′}/(i′+1). Σ_h(i′+1+h)4^{−h} ≤ (16/9)(i′+1), so the constant 64/9 is correct for all n ≥ 1. 2^{−i′} < 4r^{1/2} and 4^{−i′} < 16r hold also for i = 0. i+1 ≤ ρ(r) < i+2 ≤ 3(i′+1) holds for i = 0 (2 ≤ 3), i = 1 (3 ≤ 3) and i ≥ 2. So the constant 48 and C(n) = (64/9)16^{2n−1/2} are correct.
- (7.4): Case 1: at most 4 points in an open interval of length ℓ/3, so a free interval of length ≥ ℓ/15 and distance ≥ ℓ/30, also from the points of F outside of J′. Case 2, ℓ ≥ 6: 3ℓ/10−ℓ/6 = 2ℓ/15. Case 2, ℓ < 6: ℓ/12 ≤ 4^{−k} < ℓ/3; the midpoint of I lies in J because |s−p| ≤ 4^{−k}/2 < ℓ/6; the nearest points of F are z_I^±, at distance u/5 = 4^{−k}/20 ≥ ℓ/240. Correct for every ℓ > 0.

### 7.3
- *Existence of x.* J is the projection of Q, s ∈ J, so there is x ∈ Q with x_n = s; for n ≥ 2 the other coordinates do not matter, because only |x−x′| ≥ |s−x′_n| is used. Q need not meet the axis.
- *g(p) and |p−s|.* For p ∈ Y ∪ Z one of y, z is different from p. max(g(p),g(q))(1/10−θ/2) ≤ |p−s|+ℓ, so g(p) ≤ 10.02(|p−s|+ℓ), better than the factor 20 in the text. With the factor 20 and ℓ ≤ 240|p−s| the inequality θg(p) ≤ |p−s| follows from θ ≤ 1/4820, so θ ≤ 1/5000 is sufficient. (7.5) and dist(x,supp μ° ∪ supp ν°) ≥ ℓ/480 follow; the supports are the closures, C included, and s has distance ≥ ℓ/240 from C.
- *Q meets B_y and B_z in one gap only.* This is the critical case for small cubes. y ≠ z are neighbours at the least, |y−z| ≥ 4^{−k}/10, so ℓ ≥ (1/10−θ)4^{−k}. The hole has size ≥ ℓ/240 ≥ 4^{−k}/2405, and the cubes B_p of this gap have half side θ4^{−k}/2 ≤ 4^{−k}/10000. So the argument covers this case; it is included in the general estimate because q is chosen among y, z. Tested with cubes that just touch B_y and B_z.
- *The point p₀.* g(y) ≤ ℓ/(1/10−θ) ≤ 20ℓ; p₀ is an end point of the interval of 𝓘 that contains y; |s−p₀| ≤ ℓ+θg(y)/2+20ℓ ≤ 22ℓ. ℓ ≤ R_j ≤ (2+5280)r_j, R_j ≤ (22+1/120)2^jℓ ≤ 2^{j+5}ℓ. ρ is nonincreasing and r ↦ ρ(r) changes by at most log₄ of the quotient; ρ(R_j)+(j+5)/2 ≤ (j+4)ρ(R_j) because ρ ≥ 1. Correct.
- *Sums.* Σ_j(j+4)2^{j(1/2−2n)} and Σ_j2^{−j/2} converge for n ≥ 1. The factors 1/ρ(ℓ) and ρ(ℓ) cancel, and ℓ^{2n}ℓ^{1/2−2n}ℓ^{−1/2} = 1.
- *Very large cubes:* ρ = 1, (7.3) for r ≥ 1 is the bound by the total mass; the hole is outside of [0,1] or, in Case 2 with ℓ ≥ 6, at distance ≥ 2ℓ/15. *Very small cubes:* they meet only B_y, B_z with g ≤ 10.02ℓ, so they lie at distance ≤ 22ℓ from C. Nothing depends on the size. Correct.

### 7.4
- |∇K(ξ)| ≤ (n+2)|ξ|^{−n−1} (the sharp constant is n). |(x−x′)−(z−p)e_n| ≤ √nθ(g(z)+g(p))/2 ≤ 10√nθ|z−p|. On the segment |ξ| ≥ |z−p|/2, so c_n = 10√n(n+2)2^{n+1}. Correct.
- |z−p₀| ≤ 4^{−k} = 10r₀ ≤ 10r_j, so (7.3) is used with the radius 12r_j. ρ(4^{−k}) = k+1 ≤ ρ(12r_j)+(j+1)/2 ≤ (j+2)ρ(12r_j). r_j^{1/2−n} = 2^{−j(n−1/2)}10^{n−1/2}4^{nk}2^{−k}; the sum converges since n > 1/2. This gives c′_nH_k. Correct.
- *Main term.* κ′ = −n|t|^{−n−1} on both half-lines; z_I^±−p have the same sign for every p ∈ Y; the difference is ≥ n·(4^{−k}/10)·4^{k(n+1)} for p ∈ Y ∩ I and positive for the other p. With (7.2): (n/10)4^{nk}·2·2^{−k}/(k+1) = (n/5)H_k. Correct.
- *Choice of θ(n).* c_n and c′_n are computed from μ₁ alone and do not depend on θ. The three conditions θ ≤ 1/5000, 10√nθ ≤ 1/2, 2c_nc′_nθ ≤ n/10 can be satisfied at the same time; A(n) in 7.3 is uniform for θ ≤ 1/5000. No circularity.
- *Whole cube.* For all x ∈ B_{z_I^−}, x̃ ∈ B_{z_I^+}: U(x)−U(x̃) ≥ (n/10)H_k. If |U| < (n/20)H_k at one point of each cube, the difference would be smaller. So |U| ≥ (n/20)H_k on one of the two cubes, entirely. Its ν°-measure is b_k. Correct.
- 2^kb_kH_k² = 1/(k+1). The series diverges. Correct.
- *Truncations.* |x−x′| ≥ |z−p|/2 ≥ 4^{−k}/20 ≥ 2δ for δ ≤ 4^{−k}/40, so χ = 1 on supp μ°, for all x ∈ B_z. f = 1_{[−2,2)ⁿ} is bounded with bounded support and ‖f‖²_{L²(μ°)} = 2. Fatou's lemma gives sup_δ‖R_{μ°,δ}f‖_{L²(ν°)} = ∞. Correct for both readings of "bounded".

### 7.5
- x_j+[0,ε_j)ⁿ ⊂ Q_j for small ε_j, because Q_j is half-open and contains x_j. P_σ ≤ 4ⁿP_σ(x_j) on this cube. ν′ has a locally integrable density: the cubes that meet B(0,R) have |x_j| ≤ R+√n, and there P_σ(x_j) ≥ κ_{R+√n}. ∬|x−y|^{−2n}dσdν′ ≤ 4ⁿ, so (σ,ν′), (ν′,σ) ∈ 𝓗 ⊂ 𝓑, and both measures have densities. ν′(Q_j) ≥ 2^{−j}P_σ(x_j)^{−1}. The contradiction 2^j < A is unchanged. If P_σ(x) = ∞, there is nothing to prove. Correct.
- (ii′): the same point x of 7.3 is used for σ = μ° and σ = ν°; it has a positive distance from both supports. So β_Q(μ°)γ_Q(ν°) ≤ C²A(n). Correct.
- *Families, 𝓑_𝒯.* If a family describes the absolutely continuous pairs in 𝓑_𝒯, then each member is finite on the absolutely continuous pairs in 𝓑 ⊂ 𝓑_𝒯, so (ii′) applies, (μ°,ν°) ∈ 𝓑_𝒯, and R_{μ°} would be bounded. The empty family is included. Correct. Only absolutely continuous measures occur, so the bumps need not be defined for other measures.
- A pair of bumps that is necessary for 𝓑 satisfies the hypothesis of (ii′). So Theorem 1 follows from Theorem 1′, with one pair of integrable densities for each n.

---

## 4. The remarks

**Remark 1.** Only the terms with 2^i > |x−y|_∞/4 are different from 0; H ≤ C(n)|x−y|^{−n} and |∇H| ≤ C(n)|x−y|^{−n−1}. The L²(dx) bound follows as in Section 2, Step 3, with the disjoint sets 2^i[−1,1)ⁿ∖2^{i−1}[−1,1)ⁿ. If 2^{i−1} < max(|x|_∞,|y|_∞) ≤ 2^i, the i-th term alone is 2^{−in} > 2^{−n}max(|x|,|y|)^{−n}. For |x| < R, 3R < |y| < R′ the truncation is not active because |x−y| > 2R > 2δ, and max(|x|,|y|) = |y|. So T_{μ,δ}f ≥ 2^{−n}‖f‖²_{L²(μ)} on B(0,R), and (0.2) gives ‖f‖² ≤ 4ⁿN²/ν(B(0,R)), uniformly in R′. The transfer to other x and δ, the convergence T_{μ,δ}f_i(x) → T_{μ,δ}f(x) for every x (dominated convergence) and Fatou's lemma are correct. The function f is bounded with bounded support, as (0.2) requires. **VALID.** Its scope (all operators, not one) is stated correctly.

**Remark 2.** If a family describes 𝓧 ⊃ 𝓗, its members are finite on 𝓗, and this is all that Lemma 1 uses; so [μ°,ν°]_{β,γ} < ∞ for all members and (μ°,ν°) ∈ 𝓧. Correct. For the third example the bound Σ{|Q|^{−1}: x,y ∈ Q ∈ 𝒟} ≤ C(n)|x−y|^{−n} is correct (one cube per generation, ℓ(Q) ≥ |x−y|_∞), and the Cauchy–Schwarz inequality in L²(μ×ν) gives N₂ < ∞ on 𝓗. **VALID WITH FIXES** (S3).

**Remark 3.** For every x ∈ Q: |Q|P_σ(x) ≥ c(n)P_Q(σ), and at a point with distance ≥ κℓ(Q) from supp σ also |Q|P_σ(x) ≤ C(n,κ)P_Q(σ), where P_Q(σ) = |Q|∫(ℓ(Q)+|y−c_Q|)^{−2n}dσ(y). And Σ_{k≥0}2^{−kn}⟨σ⟩_{2^kQ} = |Q|^{−1}Σ_k4^{−kn}σ(2^kQ) is comparable with P_Q(σ). So the comparison is correct. The bound cannot be improved up to constants: a multiple of (P,P) is itself a necessary pair ((H2) of my first audit, not yet checked by a second reader). **VALID WITH FIXES** (S4).

**Remark 7.** The proof of (c) uses the second property for λ > 0 and for translations, and (3.3); not β_Q(tσ) = tβ_Q(σ). *Example:* third property with C₀ = 2ⁿ: if σ|_{Q′} has a density, so has σ|_Q; if σ|_{Q′} = tδ_a with a ∈ Q′ ∩ ∂Q′ and σ(Q) > 0, then a ∈ Q, and a ∉ int Q because int Q ⊂ int Q′; in all other cases β_{Q′}(σ) = ∞. Sufficiency: for all Q ⊃ Q₀ with μ(int Q₀) > 0, ν(Q₀) > 0 both factors are finite, so both measures have densities, and the condition is the Orlicz condition. γ satisfies the hypothesis of (b). β_{[0,1)ⁿ}(δ₀) = 1. The example is also local, so "interior" is needed even for local bumps. **VALID.**

**Remark 8.** m(∂Q) = 0, because the hyperplanes are null sets; so m(int Q) > 0. For x ∈ supp m ∩ int Q the cubes Q″ = 4^{−j}(a+[−1,2)ⁿ) of the cells that contain x shrink to x, so Q″ ⊂ Q for large j. Different elements of A_j differ by at least 3, so the other cells do not meet Q″ and m = 2^{−jn}m^{4^{−j},4^{−j}a} on Q″. Locality, homogeneity and the second property give β_{Q″}(m) = 2^{−jn}4^{jn}β_{[−1,2)ⁿ}(m) = ∞ by (d); I also checked the proof of (d) in 3.5 for Q* = [−1,2)ⁿ. (3.3) with R = Q″, R′ = Q, m(Q″) > 0 gives ∞ ≤ C₀^Nβ_Q(m). **VALID**, for every n and every cube Q with m(Q) > 0.

---

## 5. Numerical checks (evidence only)

`supplement_section7.py`: generations 0–11 exactly, the later ones by their exact masses; n = 1, 2, 3.

| Constant | Text | Extreme value found |
|---|---|---|
| (7.1) | 1/10 | 1/10 (exact arithmetic) |
| (7.3), μ₁ | 48 | 6.3 |
| (7.3), ν₁, n = 1, 2, 3 | 455; 1.2·10⁵; 3.0·10⁷ | 13.4; 253; 6137 |
| (7.4) | 1/240 | 0.046 |
| g(p)/(∣p−s∣+ℓ) | 20 | 10.00 |
| θg(p)/∣p−s∣ for θ = 1/5000 | 1 | 0.004 |
| g(y)/ℓ | 20 | 10.02 |
| dist(s,C)/ℓ | 22 | 1.5 |
| (G(z⁻)−G(z⁺))/H_k, k ≤ 7, n = 1, 2, 3 | ≥ 0.2; 0.4; 0.6 | 2.8; 27; 249 |
| ∣U−G∣/(θH_k) | c_nc′_n = 9.5·10⁵; 9.4·10⁶; 2.0·10⁸ | 67; 1160; 1.6·10⁴ |
| ∣U∣/H_k on the better of the two cubes, θ = 1/5000 | ≥ 0.05; 0.10; 0.15 | 1.4; 13.9; 124 |

The inequalities for ρ(R_j) held for all tested cubes and 0 ≤ j < 60. The product ℓ^{2n}∫|s−p|^{−2n}dμ₁∫|s−p|^{−2n}dν₁, for cubes that meet some B_y and some B_z (half of them in one gap, a third of them just touching both cubes), is at most 3.1·10⁴, 1.6·10⁹, 1.1·10¹⁴ for n = 1, 2, 3 and shows no growth over the scales 4^0 to 4^{−9}.
`supplement_remarks.py`: Remark 1: 2ⁿmax(|x|,|y|)ⁿH ≥ 3.4 and |x−y|ⁿH ≤ 4.7; 10.6; 38.8 for n = 1, 2, 3. Remark 3 for the Cantor measure: quotient of the two sides between 0.88 and 11.1. Remark 8: about 9000 random cubes in exact arithmetic, n = 1, 2, 3, no violation. The example in S1 (n = 2): norm 0.081 for 2, 4, 6, 8 pairs of balls, while the A₂ product is 4^{J−2}.

---

## 6. Two examples of the auditor: homogeneity and locality are needed in Theorem 3 (d) (need a second check)

Let γ be an Orlicz bump (∞ if σ has a singular part on Q) and ψ(t) = (1+|log t|)³.
1. *Without locality.* If σ = c·m^{λ,b} with c, λ > 0, put β_Q(σ) = ⟨σ⟩_Qψ(ℓ(Q)/λ); for all other σ put β_Q(σ) = γ_Q(σ). (λ is the side of the smallest closed cube that contains supp σ.)
2. *Without homogeneity.* If σ = m^{λ,b} on Q for some λ, b, put β_Q(σ) = ⟨σ⟩_Qψ(ℓ(Q)/λ); otherwise put β_Q(σ) = γ_Q(σ). This β is local. (λ is determined by σ|_Q: near a point of supp σ in int Q the chain components of supp σ for a small step s are cells; for λ4^{−j}/2 < s < 2λ4^{−j} their diameter in the maximum norm is λ4^{−j} and their mass is 2^{−jn}, and these two numbers determine j and λ.)
Both bumps are invariant under translations and dilations and have the third property, because ψ(ℓ/λ) ≤ (1+log 2)³ψ(ℓ′/λ) for ℓ ≤ ℓ′ ≤ 2ℓ. Both pairs (β,γ) are sufficient: let μ, ν ≠ 0 and [μ,ν]_{β,γ} < ∞. Then γ_Q(ν) < ∞ and β_Q(μ) < ∞ for all large Q. So ν has a density. Either μ has a density, too, and the Orlicz theorem applies, or μ = c·m^{λ,b} (c = 1 in the second example: there μ = m^{λ,b_Q} on every large cube Q, with the same λ for all Q; as these supports have the diameter λ, μ is one of these measures). In the last case ⟨μ⟩_Q⟨ν⟩_Q ≤ Aψ(ℓ(Q)/λ)^{−1} for all Q, the sum over k of sup_{ℓ(Q)=2^k}(⟨μ⟩_Q⟨ν⟩_Q)^{1/2} converges, and (μ,ν) ∈ 𝓑 by the triangle inequality over the scales. But β_Q(m) = ⟨m⟩_Qψ(ℓ(Q)) < ∞ for every cube Q with m(Q) > 0. The first β is homogeneous but not local, the second is local but not homogeneous.
In (c), too, no hypothesis can be omitted: for the third property see 8.3, item 2, of the blind reconstruction, for "interior" Remark 7, for the dilations the bump with ψ₀(ℓ(Q)) in F1 of my first audit, and for the translations put β_Q(tδ_a) = t|Q|^{−1}ψ(ℓ(Q)/|a|) for a ≠ 0, t > 0, and β_Q(σ) = γ_Q(σ) for all other σ.

Finished: Tuesday 29 December 2026, 11:33 PT.
