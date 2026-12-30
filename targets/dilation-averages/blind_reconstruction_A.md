Curated by Paata Ivanisvili

# N104, part A (dilation averages): blind reconstruction of Theorems 1 to 5

Started: Wed Dec 30 06:06:10 AM PST 2026. Finished: Wed Dec 30 06:20:46 AM PST 2026. Input: `blind_inputs/n104_A_blind_statements.md`, md5 ba5129420862840d0d36b8cd7fd2754a, and the sheet `problems/N104-*/problem.tex`. No other project file on N104 was opened. Level 1.

| Theorem | Verdict | Level |
|---|---|---|
| 1 (duality) | PROVED | 1 |
| 2 (transport from planar shells) | PROVED, (a) with ε_R = 100kδ^{−2}R^{−1/2} | 1 |
| 3 (any map gives a certificate) | PROVED | 1 |
| 4 (certificate for κ-concave measures) | PROVED | 1 |
| 5 (planar discs imply (1.3)) | PROVED; the hypothesis on discs is not needed logically, see the remark in Section 5 | 1 |
| Prop. 7 (listed after the theorems) | PROVED | 1 |

## 0. Preliminaries
Write μ_J(ψ) = ∫ψdμ_J = ∫_0^1ψ(x+t(y−x))dt for J = (x,y).
**(0.1)** For a Borel set A ⊂ K: A ∈ 𝒜(C) ⟺ μ_J(K∖A) ≤ δ for all J ∈ S.
*Proof.* ⇒: J = (x,x): x ∈ C ⊂ A gives 0. x ≠ y: [x,y] is a segment that contains x ∈ A_δ. ⇐: J = (x,x), x ∈ C, gives 1_{K∖A}(x) ≤ δ < 1, so x ∈ A. If Δ ⊂ K is a segment with x ∈ Δ, it is the union of two segments with the end point x (or one), and for each of them |[x,y]∖A| ≤ δ|x−y|; add. ∎
So 𝒜(C) is monotone: A ∈ 𝒜(C), A ⊂ A* ⊂ K Borel ⇒ A* ∈ 𝒜(C).
**(0.2)** J ↦ μ_J is weakly continuous on K×K. So J ↦ μ_J(E) is upper semicontinuous for closed E and Borel for Borel E (monotone classes); λ_m is a Borel measure on K, |λ_m| = |m|, and m ↦ ∫ψdλ_m is weak*-continuous for ψ ∈ C(K).
**(0.3)** Let E_1 ⊃ E_2 ⊃ … be closed subsets of K, E = ∩E_j, and μ_J(E) < δ' for all J ∈ S. Then μ_J(E_j) < δ' for all J ∈ S and all large j. *Proof.* The sets {J ∈ S : μ_J(E_j) ≥ δ'} are compact and decreasing, with empty intersection. ∎
**(0.4)** (Layers.) If g ≥ 0 is nonincreasing on (0,τ_0) and |B∩(0,τ)| ≤ δτ for 0 < τ < τ_0, then ∫_{B∩(0,τ_0)}g ≤ δ∫_0^{τ_0}g. *Proof.* {g > λ} is an interval with the left end point 0; integrate |B∩{g > λ}| ≤ δ|{g > λ}| over λ. ∎

## 1. Theorem 1: PROVED (level 1)
**Upper bound.** Let A ∈ 𝒜(C), B := K∖A ⊂ K∖C, m a measure on S. w(B) = (w−λ_m)(B)+∫μ_J(B)dm(J) ≤ (w−λ_m)_+(K∖C)+δ|m| = Λ_w(m).

**Lemma 1 (rounding).** Let φ ∈ C(K), 0 ≤ φ ≤ 1−ε (0 < ε < 1), φ = 0 on {x ∈ K : dist(x,C) < 2r}, r > 0, and η > 0. There is a finite union B of closed balls with μ_J(B) ≤ μ_J(φ)+η for all J ∈ S and w(B∩K) ≥ ∫φdw−η.
*Proof.* Extend φ to φ̃ ∈ C_c(ℝ^n), 0 ≤ φ̃ ≤ 1−ε, φ̃ = 0 on {dist(·,C) ≤ r} (take any extension with these bounds and multiply it by min(1,(dist(·,C)/r−1)_+)). ψ := −log(1−φ̃) ∈ C_c(ℝ^n). For small h let ξ_z, z ∈ h²ℤ^n, be independent, ξ_z ∈ {0,1}, P(ξ_z = 1) = q_z := h^nψ(z)/ω_n, ω_n = |B(0,1)|. Only finitely many q_z are not 0. For ρ ∈ {h,h+h²} let B_ρ := ∪_{ξ_z=1}B̄(z,ρ).
(i) *Probabilities.* The ball B̄(x,ρ) contains ω_nρ^nh^{−2n}(1+O(h)) points of h²ℤ^n, so Σ_{|z−x|≤ρ}q_z → ψ(x) uniformly in x (h → 0), and max q_z → 0. Hence P(x ∉ B_ρ) = Π_{|z−x|≤ρ}(1−q_z) → e^{−ψ(x)} = 1−φ̃(x), that is, P(x ∈ B_ρ) → φ̃(x), uniformly in x.
(ii) *Short segments.* If ξ_z = 1, then dist(z,C) > r. For h < r/4 and J = (x,y) ∈ S with |x−y| ≤ r/2 the segment [x,y] does not meet B_h: μ_J(B_h) = 0.
(iii) *Long segments.* Let 𝒩 ⊂ K×K be a finite set with #𝒩 ≤ C_Kh^{−4n} such that for every (x,y) ∈ K×K there is (x',y') ∈ 𝒩 with |x−x'|, |y−y'| ≤ h². If J' = (x',y') is chosen in this way for J, then |x+t(y−x)−x'−t(y'−x')| ≤ h², so μ_J(B_h) ≤ μ_{J'}(B_{h+h²}). Let J' ∈ 𝒩, l := |x'−y'| ≥ r/4. Divide [x',y'] into N = ⌊l/5h⌋ intervals I_i of the same length ∈ [5h,10h). Y_i := |I_i∩B_{h+h²}| ∈ [0,10h] depends only on the ξ_z with dist(z,I_i) ≤ 2h; so the Y_i with even i are independent, and those with odd i too. Hoeffding's inequality for both groups, each with the deviation ηl/4: P(μ_{J'}(B_{h+h²}) ≥ E μ_{J'}(B_{h+h²})+η/2) ≤ 2exp(−2(ηl/4)²/(100h²N)) ≤ 2exp(−cη²r/h). The union bound over 𝒩 gives a probability ≤ 2C_Kh^{−4n}exp(−cη²r/h) → 0.
By (i) and the uniform continuity of φ̃: E μ_{J'}(B_{h+h²}) ≤ μ_{J'}(φ̃)+o(1) ≤ μ_J(φ)+o(1). So for small h, with a probability 1−o(1), μ_J(B_h) ≤ μ_J(φ)+η for all J ∈ S.
(iv) *Mass.* E w(B_h∩K) = ∫_KP(x ∈ B_h)dw = ∫φdw+o(1). As w(B_h∩K) ≤ w(K), the expectation over the good event in (iii) is still ≥ ∫φdw−o(1). So there is an outcome in the good event with w(B_h∩K) ≥ ∫φdw−η. ∎

**The continuous problem.** Let Ψ := {ψ ∈ C(K) : 0 ≤ ψ ≤ 1, ψ = 0 in a neighbourhood of C}, a convex set, Ψ_δ := {ψ ∈ Ψ : μ_J(ψ) ≤ δ for all J ∈ S}, V := sup{∫ψdw : ψ ∈ Ψ_δ}. Clearly V ≤ w(K).

**Lemma 2 (rounding gives the lower bound).** sup{w(K∖A) : A ∈ 𝒜(C), A = K∩(finite union of open balls)} ≥ V.
*Proof.* Let ψ ∈ Ψ_δ, 0 < ε < 1. Lemma 1 for φ = (1−ε)ψ and η = εδ/2 gives a finite union B of closed balls with μ_J(B) ≤ (1−ε)δ+εδ/2 < δ for all J ∈ S and w(B∩K) ≥ (1−ε)∫ψdw−ε. The open set ℝ^n∖B is the union of an increasing sequence V_1 ⊂ V_2 ⊂ … of finite unions of open balls. The sets E_j := K∖V_j are compact and decrease to K∩B. By (0.3) μ_J(E_j) < δ for all J ∈ S and some j, so A := K∩V_j ∈ 𝒜(C) by (0.1), and w(K∖A) = w(E_j) ≥ w(K∩B) ≥ (1−ε)∫ψdw−ε. Let ε → 0 and take the supremum over ψ. ∎

**Lemma 3 (duality).** There is a measure m on S with |m| ≤ w(K)/δ and Λ_w(m) ≤ V.
*Proof.* For a measure m on S and ψ ∈ Ψ let
L(m,ψ) := δ|m|+∫ψd(w−λ_m) = ∫ψdw+∫_S(δ−μ_J(ψ))dm(J).
(1) sup_{ψ∈Ψ}L(m,ψ) = Λ_w(m). Let σ = w−λ_m. "≤": ∫ψdσ ≤ ∫_{K∖C}ψdσ_+ ≤ σ_+(K∖C). "≥": let P be a positive set of a Hahn decomposition of σ. For ε > 0 choose a compact F ⊂ P∖C with σ_+(K∖C) ≤ σ(F)+ε, then a relatively open G ⊃ F with |σ|(G∖F) ≤ ε whose closure does not meet C, and ψ ∈ C(K), 0 ≤ ψ ≤ 1, ψ = 1 on F, ψ = 0 off G. Then ψ ∈ Ψ and ∫ψdσ ≥ σ_+(K∖C)−2ε.
(2) Let R := w(K)/δ and 𝓜_R := {m : |m| ≤ R}, a convex, weak*-compact set of measures on the compact space S. L is affine in ψ, and affine and weak*-continuous in m by (0.2). By the minimax theorem (Kneser 1952, Fan 1953, Sion 1958: one of the two convex sets compact, the function lower semicontinuous and convex on it and concave in the other variable)
 min_{m∈𝓜_R}sup_{ψ∈Ψ}L(m,ψ) = sup_{ψ∈Ψ}min_{m∈𝓜_R}L(m,ψ).
(3) Let ψ ∈ Ψ, s := max(1,max_Jμ_J(ψ)/δ). The minimum of L(·,ψ) over 𝓜_R is ∫ψdw−Rδ(s−1) (all mass R at a J where μ_J(ψ) is maximal, or m = 0 if s = 1). As ψ/s ∈ Ψ_δ, ∫ψdw ≤ sV. So the minimum is ≤ sV−w(K)(s−1) = V−(s−1)(w(K)−V) ≤ V.
(1), (2), (3): min_{𝓜_R}Λ_w ≤ V. ∎

**Conclusion.** By Lemma 3, the upper bound, and Lemma 2, with the m of Lemma 3:
V ≥ Λ_w(m) ≥ inf Λ_w ≥ sup{w(K∖A) : A ∈ 𝒜(C)} ≥ sup{w(K∖A) : A ∈ 𝒜(C) a ball set} ≥ V.
So all these numbers are equal, the infimum is attained by m with |m| ≤ w(K)/δ, and the ball sets suffice. The last sentence of Theorem 1 follows, because the minimum is attained. (No assumption on w was used; K ∈ 𝒜(C), so the supremum is over a non-empty set.) ∎

## 2. Theorem 2: PROVED (level 1)
### (a), with ε_R := 100kδ^{−2}R^{−1/2}
Let σ := Σp_iμ_{J_i}(K∖A) ≤ 1, q := kδ^{−2}R^{−1/2}. If q ≥ 1/(100δ), then σ ≤ 1 ≤ 100δq ≤ δ(1+ε_R). Let now q < 1/(100δ); so R > 10⁴k²δ^{−2}. Let A' := A'_R, V := |D_{R+1}| = π(R+1)², B_i := {s ∈ (0,1] : x_i+s(y_i−x_i) ∉ A}. In polar coordinates
(2.1) |D_{R+1}∖A'| = Σ_i2πp_i∫_{B_i}(R+s)ds ≥ 2πRΣp_i|B_i| = 2πRσ
(if x_i = y_i, then B_i = ∅ and μ_{J_i}(K∖A) = 0).
(2.2) |B_i∩(0,τ)| ≤ δτ for 0 < τ ≤ 1: this is (0.1) for (x_i,x_i+τ(y_i−x_i)) ∈ S.
**Bad points.** Let ϑ_1,…,ϑ_k be the end points of the arcs, W := (2/δ)(2R+1)^{1/2} (< R), and let 𝓑 be the set of all z with R−3/δ < |z| ≤ R and |z−re^{iϑ_j}| ≤ W for some j and some r ∈ [R,R+1]. If z = |z|e^{iφ} is such a point, then |φ−ϑ_j| ≤ π/2 (otherwise |z−re^{iϑ_j}| ≥ r > W) and R·(2/π)|φ−ϑ_j| ≤ r sin|φ−ϑ_j| ≤ W. So |𝓑| ≤ k·(πW/R)·(3R/δ) = 6πkδ^{−2}(2R+1)^{1/2} ≤ 36kδ^{−2}R^{1/2} = 36qR.
**Claim.** D_R∖𝓑 ⊂ A'_δ. Let z ∈ D_R∖𝓑, z ∈ Δ ⊂ D_{R+1}. It suffices to show |[z,z_1]∖A'| ≤ δ|z−z_1| for the end points z_1 of Δ. If z_1 ∈ D_R, then [z,z_1] ⊂ D_R ⊂ A'. Let |z_1| > R. The half-line from z through z_1 leaves D_R at a point u, |u| = R; let e be its direction, L_1 := |z−u|, L := |u−z_1| ≤ L_2 := the length of its part in R < |·| ≤ R+1. Let d ≤ |z| be the distance of its line from 0 and E := (R²−d²)^{1/2} = u·e ≥ 0. Then
 L_2 = ((R+1)²−d²)^{1/2}−E = (2R+1)/(((R+1)²−d²)^{1/2}+E) ≤ min{(2R+1)^{1/2},(2R+1)/(2E)},
 L_1 = E−z·e and L_1(E+z·e) = R²−|z|², where |z·e| = (|z|²−d²)^{1/2} ≤ E; so L_1 ≥ (R²−|z|²)/(2E) ≥ (R−|z|)R/(2E) if E > 0.
*Case 1: L_2 ≤ δL_1.* Then |[z,z_1]∖A'| ≤ L_2 ≤ δL_1 ≤ δ|z−z_1|.
*Case 2: L_2 > δL_1.* Then R−|z| < 3/δ: if E = 0, then |z| ≥ d = R; if E > 0, then (R−|z|)R ≤ 2EL_1 < 2EL_2/δ ≤ (2R+1)/δ ≤ 3R/δ. All points of [u,z_1] have a distance ≤ L_1+L_2 ≤ (1+1/δ)L_2 ≤ W from z. As z ∉ 𝓑, [u,z_1] contains no point re^{iϑ_j}; so its points have their directions in one arc L_i. For 0 ≤ t ≤ L let s(t) := |u+te|−R = (R²+2tE+t²)^{1/2}−R. This function is convex and strictly increasing, s(0) = 0, s(L) ≤ 1. Its inverse t(s) is concave, so t' is nonincreasing. By (2.2) and (0.4)
 |[z,z_1]∖A'| = |{t ∈ (0,L] : s(t) ∈ B_i}| = ∫_{B_i∩(0,s(L))}t'(s)ds ≤ δ∫_0^{s(L)}t'(s)ds = δL ≤ δ|z−z_1|. The claim is proved.
**Conclusion.** Let G := |D_R∖𝓑|, g := 1−G/V. V−G ≤ π(2R+1)+36qR, so g ≤ 3/R+12q/R ≤ 1/2. (1.1) gives |A'| ≥ G^δV^{1−δ}. By (2.1) and the mean value theorem
 2πRσ ≤ V−|A'| ≤ V(1−(1−g)^δ) ≤ δVg/(1−g) ≤ δ(V−G)(1+2g).
So σ ≤ δ(1+1/(2R)+6q)(1+6/R+24q/R). As 1/R ≤ q/100 and q/R ≤ 10^{−4}, this is ≤ δ(1+100q). ∎

### (b)
*The maps.* Let P := m/|m|. For j = 1,2,… divide S into finitely many Borel sets of diameter < 1/j, choose a point of S in each set of positive P-measure and give it this measure as weight. This gives J_i^{(j)} ∈ S, p_i^{(j)} > 0, i ≤ k_j, and P_j := Σ_ip_i^{(j)}δ_{J_i^{(j)}} → P weakly. Let R_j := j²k_j² and let T_j be the map T_{R_j} of (a) for these data. T_j depends only on m. By (0.2) λ_{P_j} → λ_P = λ_m/|m| weakly, and λ_{P_j} = Σ_ip_i^{(j)}μ_{J_i^{(j)}}.
*The sets.* Let A ∈ 𝒜(C), ε > 0, δ < δ' < 1. Choose a compact F ⊂ K∖A with λ_m(F) ≥ λ_m(K∖A)−ε. For η > 0 let F_η := {x ∈ K : dist(x,F) ≤ η} (F_η = ∅ if F = ∅). For η ↓ 0 the compact sets F_η decrease to F, and μ_J(F) ≤ μ_J(K∖A) ≤ δ < δ' for J ∈ S. By (0.3) there is η > 0 with μ_J(F_η) < δ' for all J ∈ S. So by (0.1), used with δ', A* := K∖F_η satisfies C ⊂ A*_{δ'}.
*The limit.* (a) for δ', A* and T_j uses (1.1) only for the disc D_{R_j+1}, the set {|z| ≤ R_j}∪T_j^{−1}(A*) and the parameter δ', and gives
 λ_{P_j}(F_η) ≤ δ'(1+100k_jδ'^{−2}R_j^{−1/2}) = δ'(1+100δ'^{−2}/j).
The set {x ∈ K : dist(x,F) < η} is relatively open, contains F and is contained in F_η. By weak convergence λ_P(F) ≤ liminf_jλ_{P_j}(F_η) ≤ δ'. Hence λ_m(K∖A) ≤ δ'|m|+ε. Let δ' ↓ δ and ε ↓ 0: λ_m(K∖A) ≤ δ|m|. ∎
**Remark (what Theorem 2 says).** The conclusions of (a) and (b) are also immediate from (0.1), without (1.1). The derivation above uses A ∈ 𝒜(C) in (2.2), in order to show that the core of A'_R is large, and (2.2) with τ = 1 already contains μ_{J_i}(K∖A) ≤ δ. So Theorem 2 is correct as a statement about a derivation from (1.1); it gives no information about A that is not in the definition of 𝒜(C).

## 3. Theorem 3 and Proposition 7: PROVED (level 1)
(γ ≥ 0 is understood.)
**One map.** Let A ∈ 𝒜(C). M' and T^{−1}(K∖A) ⊂ D are disjoint and their union is K'∖A'. By (1.2) for μ', δ', A'
 μ'(M')+ν(K∖A) = 1−μ'(A') ≤ 1−μ'(A'_{δ'})^{δ'} ≤ 1−γ^{δ'}, that is, ν(K∖A) ≤ β for all A ∈ 𝒜(C).
A = K gives β ≥ 0. Theorem 1 with w = ν, c = β gives m. (If C' ⊂ A'_{δ'}, μ'(C') = γ, then μ'(A'_{δ'}) ≥ γ.) ∎
**Several maps** T_i : D_i → K, i = 1,2,… (finitely or countably many, D_i Borel, not necessarily disjoint). Let A_1 ∈ 𝒜(C), D^1 := ∪_iT_i^{−1}(K∖A_1)∖M'. For z ∈ D^1 let i(z) be the least i with z ∈ D_i, T_i(z) ∉ A_1, and T^1(z) := T_{i(z)}(z). T^1 : D^1 → K∖A_1 is Borel. ν_1 := T^1_*(μ'|_{D^1}). Then ν_1(K∖A_1) = μ'(D^1), as claimed. For every A ∈ 𝒜(C) {z ∈ D^1 : T^1(z) ∉ A} ⊂ ∪_iT_i^{−1}(K∖A)∖M' = (K'∖A')∖M', so by (1.2) ν_1(K∖A) ≤ 1−μ'(A')−μ'(M') ≤ β. ∎ (By Theorem 1 ν_1 has a certificate m_1 with the value ≤ β.)
**Proposition 7.** (a) Apply Theorem 1 in K' to C', δ', w = μ': if C' ⊂ A°_{δ'} for a Borel set A° ⊂ K', then by (1.2) μ'(K'∖A°) ≤ 1−μ'(C')^{δ'}. (b) Let J' ∈ C'×K' and w := T_*(μ_{J'}|_D). For A ∈ 𝒜(C) we have C' ⊂ A'_{δ'}, so (0.1) in K' with δ' gives w(K∖A) = μ_{J'}(T^{−1}(K∖A)) = μ_{J'}(K'∖A') ≤ δ'. Theorem 1 with c = δ' gives m_{J'}. ∎

## 4. Theorem 4: PROVED (level 1)
Φ(v) := (δv^κ+1−δ)^{1/κ} (κ = 0: v^δ), 0 < v ≤ 1. For κ ≤ 1: Φ(v) ≥ v (a mean of v and 1), Φ' = δ(Φ(v)/v)^{1−κ} ≥ δ. So
(4.1) v ↦ Φ(v)−δv is nondecreasing on (0,1].
**Lemma 4 (needles).** Let κ ≤ 1 be real, ν a κ-concave probability measure on a segment I ⊂ K of positive length, with a monotone density p with respect to length, and ν(C) = θ > 0. Then ν(K∖A) ≤ 1−Φ(θ) for all A ∈ 𝒜(C).
*Proof.* Identify I with [α,β] so that p is nonincreasing. F := C∩I is closed, B := I∖A, B∩F = ∅. For x ∈ F, y ∈ I (0.1) gives |[x,y]∩B| ≤ δ|x−y|. Let e := min F, N(t) := ν([t,β]), Y := N(e) ≥ θ.
*Right of e:* [e,β]∖F is a countable union of disjoint intervals with left end points c ∈ F. For such an interval (c,c') |B∩(c,t)| ≤ δ(t−c), c < t < c', so by (0.4) ν(B∩(c,c')) ≤ δν((c,c')). Sum: ν(B∩[e,β]) ≤ δ(Y−θ).
*Left of e:* |B∩[α,e]| ≤ δ(e−α) and p is nonincreasing, so ν(B∩[α,e]) ≤ ν([α,α+δ(e−α)]) = 1−N(α+δ(e−α)). As (1−δ)[α,β]+δ[e,β] = [α+δ(e−α),β], the κ-concavity gives N(α+δ(e−α)) ≥ ((1−δ)·1+δY^κ)^{1/κ} = Φ(Y).
Together with (4.1): ν(B) ≤ 1−Φ(Y)+δ(Y−θ) ≤ 1−Φ(θ). ∎
**Proposition 5.** For w as in Theorem 4: w(K∖A) ≤ 1−Φ(w(C)) for all A ∈ 𝒜(C).
*Proof for κ ≤ 1/2.* θ := w(C), f := 1_C−θ, upper semicontinuous. 𝒫 := {κ-concave probability measures ν on K with ∫fdν ≥ 0} ∋ w is weak*-compact (the κ-concave probability measures on K form a weak*-compact set by Borell, and the constraint is weak*-closed because f is upper semicontinuous; this is also noted in the paper quoted below). Let Q be its closed convex hull, compact and metrizable. By Choquet's theorem w = ∫νd𝐏(ν) with a probability measure 𝐏 on ext Q, so w(E) = ∫ν(E)d𝐏(ν) for Borel E. By Milman's theorem ext Q ⊂ 𝒫, hence ext Q ⊂ ext conv 𝒫. Fradelizi and Guédon, Discrete Comput. Geom. 31 (2004), 327–335, Theorem 1 (I checked the wording): for a compact convex K ⊂ ℝ^n, s ∈ [−∞,1/2], f : K → ℝ upper semicontinuous, the extreme points of conv 𝒫 are exactly the Dirac measures at x with f(x) ≥ 0, and the s-affine probabilities ν supported by a segment [a,b] ⊂ K with ∫fdν = 0 and ∫_a^xfdν > 0 on (a,b) or ∫_x^bfdν > 0 on (a,b). Use it with s = κ. In the first case x ∈ C ⊂ A and ν(K∖A) = 0. In the second case ν ∈ 𝒫 is κ-concave, its density p is monotone (p^{κ/(1−κ)}, or log p if κ = 0, is affine), and ν(C) = θ; Lemma 4 applies. So w(K∖A) ≤ 1−Φ(θ).
*Proof for n = 1, κ = 1.* N(t) = w([t,∞)) and w((−∞,t]) are concave where they are positive. So if w is not a point mass, w has no atoms, N is concave and convex between the end points of the support, and w is the uniform measure on an interval: Lemma 4 with constant p. If w = δ_x, then x ∈ C and w(K∖A) = 0. ∎
**Theorem 4** follows from Proposition 5 and Theorem 1 with c = 1−Φ(w(C)) ≥ 0. ∎ (The inequality (1.3) was not used.)

## 5. Theorem 5: PROVED (level 1)
Let K ⊂ ℝ^n be a convex body, A ⊂ K Borel, |A_δ| > 0. By the proof of (0.1) A∖A_δ is the set of all x ∈ A for which there is y ∈ K with μ_{(x,y)}(K∖A) > δ. This is the projection of a Borel set by (0.2), hence analytic, so A_δ is Lebesgue measurable. Let C ⊂ A_δ be compact with |C| > 0; then A ∈ 𝒜(C). Let w := |·|/|K| on K. By the Brunn–Minkowski inequality w is 1/n-concave.
*Certificate.* Theorem 4 with κ = 1/n (κ ≤ 1/2 if n ≥ 2, κ = 1 if n = 1) gives a measure m on S = C×K, which depends on K, C, δ only, with
 δ|m|+(w−λ_m)_+(K∖C) ≤ 1−(δw(C)^{1/n}+1−δ)^n.
*Use of (1.1) for discs.* If m ≠ 0, Theorem 2(b) gives λ_m(K∖A) ≤ δ|m|, and its proof uses (1.1) only for discs in the plane, for Borel subsets and parameters δ' ∈ (δ,1).
*Conclusion.* K∖A ⊂ K∖C, so w(K∖A) ≤ λ_m(K∖A)+(w−λ_m)_+(K∖C) ≤ 1−(δw(C)^{1/n}+1−δ)^n, that is, |A|^{1/n} ≥ δ|C|^{1/n}+(1−δ)|K|^{1/n}. Let |C| ↑ |A_δ| (inner regularity). This is (1.3). ∎
**Remark (what the hypothesis does).** By (0.1) the inequality λ_m(K∖A) ≤ δ|m| holds for A ∈ 𝒜(C) by definition. If it is taken from (0.1), the same lines prove (1.3) without (1.1). So Theorem 5 is a correct implication, but logically its hypothesis is not needed. The exponent 1/n comes from Proposition 5 (localization, Lemma 4, Brunn–Minkowski), which already is a complete proof of (1.3); it is close to the known proofs by localization that the sheet cites. What Theorem 5 adds is the form of the derivation: a certificate m that is fixed before A is chosen, and (1.1) in the plane as the only inequality that is applied to A.

## 6. What was used, remarks for the paper
Quoted: (1.2) in Theorem 3 and Proposition 7(a); (1.1) for discs in Theorem 2; the minimax theorem; Hoeffding's inequality; the theorems of Choquet and Milman; Borell's compactness; the theorem of Fradelizi and Guédon; Brunn–Minkowski. (1.3) and its κ-concave form were not quoted.
1. No statement was found to be false. Small conventions: γ ≥ 0 in Theorem 3; K' may be any convex set for which (1.2) is known.
2. The restriction κ ≤ 1/2 enters only through the theorem of Fradelizi and Guédon; Lemma 4 holds for all real κ ≤ 1.
3. In Theorem 2(a) the arcs may be very short: ε_R does not depend on the p_i, because only the points near the k separating rays, at the depth < 3/δ, are lost.
4. The two remarks above (after Theorem 2 and after Theorem 5) should be visible in a paper, because they limit what the theorems say about the question of the sheet.
5. Independence. The sheet, which the task allowed me to read, contains a proof of (1.3) by localization with a one-dimensional step for κ = 1/n. Lemma 4 and Proposition 5 follow the same route, for all real κ ≤ 1 and for κ ≤ 1/2. So for Theorems 4 and 5 this reconstruction is not independent of the sheet. The proofs of Theorems 1, 2, 3 and Proposition 7 do not come from the sheet.

## 7. Checks
After writing I read all proofs a second time line by line. One computer test (not part of the proof) of the claim D_R∖𝓑 ⊂ A'_δ in Theorem 2(a): k = 3, (δ,R) = (0.3,3000), (0.1,20000), (0.7,1000), (0.5,5000), 40000 random chords each (many of them grazing, or near the separating rays), sets B_i with equality in (2.2), lengths computed from the exact formula for t(s). The largest value of |[z,z_1]∖A'|/|z−z_1| was δ (six digits) for z ∉ 𝓑, attained by radial chords from the circle |z| = R, and up to 1.59δ for z ∈ 𝓑. So the points near the separating rays really have to be removed. Two earlier versions of the test gave larger values outside 𝓑; these were errors of the program (a grid that was too coarse for the dyadic sets, and rounding errors at the lengths 2^{−40}).
