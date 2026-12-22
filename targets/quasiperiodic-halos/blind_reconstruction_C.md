Curated by Paata Ivanisvili

# Blind reconstruction C (level 1): Lebesgue constants of dilates of sets in ℝ^n (N223)

Input: `blind_statements_C.md` (md5 cd0aae61abd9708a49feb07c19840c91), opened 02:31 PT, 22 December 2026, and the common rules; nothing else of this project was read for this task. `blind_hints_C.md` was not opened: all proofs below are of level 1. Complete text of all proofs on file: 03:07 PT; Sections 8 and 9 added afterwards; final version after a second reading of the whole text: 03:22 PT.

## 0. Verdicts

| Statement | Verdict | Constant obtained | Where |
|---|---|---|---|
| Theorem A(ii), α = 1 and general α | **VALID** | depends only on n, α | Section 3 |
| Theorem C | **VALID** | c_0(ε/2n)^n, as stated | Section 3 |
| Theorem B | **VALID** | depends only on n, c, respectively n, α | Section 4 |
| Theorem A(i) | **VALID** | depends only on n, c | Section 3 |
| Theorem D(i), D(ii) | **VALID** | D(i): c(n) | Section 5 |
| Theorem F | **VALID** | depends only on n, α, s | Section 7 |
| Theorem E | **VALID** | – | Section 6 |
| Corollary G | **VALID** | – | Section 4 |
| Examples | **VALID** | – | Section 3 |

No counterexample and no correction. All bounds are uniform in the translation b and hold for real N.

**Idea.** Apply the inequality of McGehee, Pigno and Smith in one lattice variable after the other. The only danger are sections that are not empty but *thin*: they contribute little and push the good sections to high ranks. In all the statements the number of thin sections is smaller by a power of N than the number of all sections (a cusp, respectively a corkscrew condition makes the set of thin sections a "graph-like", respectively a porous set). Then the thin sections occupy only the ranks up to N^{1−2δ}, while a good section has at least N^{1−δ} members, and each of the n summations still gives δ ln N.

## 1. The general mechanism

**Conventions.** C_0 ∈ (0,1] is the constant of McGehee–Pigno–Smith (MPS). For a finitely supported a: ℤ^n → ℂ let ‖a‖ = ∫_{𝕋^n}|Σa(k)e(k·x)|dx; ‖S‖ = ‖1_S‖. ℤ^0 is a point, and its indicator has norm 1. C, C′ denote constants that may change from line to line and never depend on N and b; in Section 1.2 and Lemma 4 they also do not depend on the basis.

**1.1. Three elementary facts.**

(1.1) Let m_1 < m_2 < … < m_J be the values of k_n on supp a, and a_j = a(·,m_j): ℤ^{n−1} → ℂ. Then ‖a‖ ≥ C_0Σ_j‖a_j‖/j. (*Proof:* MPS in the variable x_n for fixed (x_1,…,x_{n−1}), then integrate.)

(1.2) If A is an integer n×n matrix with det A ≠ 0 and g ∈ ℤ^n, then ‖{g+Ak: k ∈ S}‖ = ‖S‖, and similarly with coefficients, because x ↦ Aᵀx preserves the measure of 𝕋^n.

(1.3) If Γ′ ⊂ ℤ^n is a subgroup and g ∈ ℤ^n, then ‖a·1_{g+Γ′}‖ ≤ ‖a‖. (*Proof:* let H = {h ∈ 𝕋^n: k·h = 0 for k ∈ Γ′} with its Haar probability measure, f = Σa(k)e(k·x). Then Σ_{k∈g+Γ′}a(k)e(k·x) = ∫_Hf(x+h)e(−g·h)dh.)

**1.2. Setting.** Let v_1,…,v_n be a basis of ℝ^n, Λ = ℤv_1+…+ℤv_n, E_i = span(v_1,…,v_i), π_i: ℝ^n → E_i^⊥ the orthogonal projection (π_0 = id), d_i = |π_{i−1}(v_i)| > 0, u_i = π_{i−1}(v_i)/d_i. So u_1,…,u_n is an orthonormal basis, E_i^⊥ = span(u_{i+1},…,u_n), and Λ_i = π_i(Λ) is a lattice in E_i^⊥ with the basis π_i(v_{i+1}),…,π_i(v_n). The box Q_i = {Σ_{l>i}s_ld_lu_l: 0 ≤ s_l < 1} is a fundamental cell of Λ_i (reduce the coordinates one after the other, beginning with the last one); its volume is V_i = d_{i+1}⋯d_n and its diameter is ≤ R := √n·max_ld_l.

Let U ⊂ ℝ^n be bounded, b ∈ ℝ^n, S = {k ∈ ℤ^n: b+Σk_lv_l ∈ U}, U_i = π_i(U). For p ∈ U_i the *fibre* {τ ∈ ℝ: p+τu_i ∈ U_{i−1}} is not empty. For t > 0 the point p ∈ U_i is called **t-thin** (at level i) if its fibre contains no open interval of length t. Th_i(t) is the set of t-thin points.

**Proposition 1.** Let N ≥ 2 and 1/2 ≥ δ_1 ≥ … ≥ δ_n > 0 with δ_{i+1} ≤ δ_i/4 and N^{δ_n} ≥ 3; let d_i ≤ N^{−2δ_i} for all i, and t_i = 3N^{−δ_i}. Suppose
(T) #(Th_i(t_i)∩(π_i(b)+Λ_i)) ≤ N^{−4δ_{i+1}}/V_i for 1 ≤ i ≤ n−1;
(T_n) U_{n−1} ⊂ ℝu_n contains an interval of length t_n.
Let m_1 < m_2 < … be the values of k_n on S and S^{(m)} = {k′ ∈ ℤ^{n−1}: (k′,m) ∈ S}. Then Σ_j‖S^{(m_j)}‖/j ≥ C_0^{n−1}Π_{i=1}^n(δ_i ln N−1). By (1.1), ‖S‖ ≥ C_0^nΠ_{i=1}^n(δ_i ln N−1).

*Proof.* Let P_i = U_i∩(π_i(b)+Λ_i). The points of π_i(b)+Λ_i correspond to the vectors (k_{i+1},…,k_n) ∈ ℤ^{n−i} by p = π_i(b)+Σ_{l>i}k_lπ_i(v_l). For such p and k_i ∈ ℤ let p[k_i] ∈ π_{i−1}(b)+Λ_{i−1} be the point that belongs to (k_i,k_{i+1},…,k_n); the points p[k_i], k_i ∈ ℤ, lie on the line p+ℝu_i, and consecutive ones have distance d_i. Let Φ_i(p) = {k_i: p[k_i] ∈ P_{i−1}} and S_p = {(k_1,…,k_i): (k_1,…,k_n) ∈ S}. An open interval of length t in the fibre of p gives #Φ_i(p) ≥ t/d_i−1. Put X_i = 1/d_i ≥ N^{2δ_i}, Y_i = X_{i+1}⋯X_n = 1/V_i, Y_n = 1.

*Exceptional points.* E_0 = ∅; for i ≥ 1 let E_i be the set of p ∈ P_i that are t_i-thin or satisfy e_i(p) := #{k_i ∈ Φ_i(p): p[k_i] ∈ E_{i−1}} > X_iN^{−2δ_i}. *Claim:* #E_i ≤ 2Y_iN^{−4δ_{i+1}} for 1 ≤ i ≤ n−1, and E_n = ∅. The points p[k_i] are different for different pairs (p,k_i), so Σ_pe_i(p) ≤ #E_{i−1}. For i = 1 the claim is (T), respectively (T_n) if n = 1. For 2 ≤ i ≤ n−1
  #E_i ≤ Y_iN^{−4δ_{i+1}}+2Y_{i−1}N^{−4δ_i}·N^{2δ_i}/X_i = Y_iN^{−4δ_{i+1}}+2Y_iN^{−2δ_i} ≤ 2Y_iN^{−4δ_{i+1}},
since 2N^{−2δ_i} ≤ N^{−δ_i} ≤ N^{−4δ_{i+1}}. For i = n ≥ 2, P_n is one point, its fibre is U_{n−1}, so it is not thin by (T_n), and the second possibility holds for at most 2Y_{n−1}N^{−4δ_n}N^{2δ_n}/X_n = 2N^{−2δ_n} < 1 points.

*Good points.* *Claim:* if p ∈ P_i∖E_i, then S_p ≠ ∅ and ‖S_p‖ ≥ C_0^iΠ_{l≤i}(δ_l ln N−1). For i = 0 this is clear. Let i ≥ 1. As p is not thin, #Φ_i(p) ≥ 3X_iN^{−δ_i}−1 ≥ 2X_iN^{−δ_i}, because X_iN^{−δ_i} ≥ N^{δ_i} ≥ 1. At most e = e_i(p) ≤ X_iN^{−2δ_i} elements k_i of Φ_i(p) have p[k_i] ∈ E_{i−1}. So at least r_0 = ⌈X_iN^{−δ_i}⌉ elements are good, i.e. p[k_i] ∈ P_{i−1}∖E_{i−1}; then S_{p[k_i]} ≠ ∅ and the claim holds for p[k_i]. The values of the last variable on S_p all belong to Φ_i(p); hence the r-th good value has a rank ≤ r+e among them. By (1.1)
  ‖S_p‖ ≥ C_0·C_0^{i−1}Π_{l<i}(δ_l ln N−1)·Σ_{r=1}^{r_0}1/(r+e), and Σ_{r=1}^{r_0}1/(r+e) ≥ ln((r_0+e+1)/(e+1)).
If e = 0, this is ≥ ln r_0 ≥ δ_i ln N. If e ≥ 1, it is ≥ ln(r_0/2e) ≥ ln(N^{δ_i}/2) ≥ δ_i ln N−1.

For i = n the only point is good and S_p = S; if (1.1) is not used in the last step, the first inequality of the proposition results. ∎

**Remark.** Thin sections are harmful only through their number: they push the good ones to higher ranks. A section of U that is not empty but contains no lattice point does no harm: it is not counted in the ranks.

## 2. Counting thin points

**Lemma 2.** Let T ⊂ ℝ^d, d ≥ 1, be contained in a ball of radius D ≥ 1, T = T^1∪…∪T^L, and let y_l ∈ ℝ^d, |y_l| ≤ 1, α, c_0, h ∈ (0,1], s_0 > 0 be such that
  p ∈ T^l, s_0 ≤ s < h, |w| < ½c_0s^{1/α} imply p+sy_l+w ∉ T.
Let Λ′ ⊂ ℝ^d be a lattice with a bounded fundamental cell of diameter ≤ R ≤ 1 and volume V. Then #(T∩(a+Λ′)) ≤ C_2(s_0+R^α)/V for all a ∈ ℝ^d, C_2 = C_2(d,D,c_0,h,L,α).

*Proof.* Let s_1 = max(s_0,(5R/c_0)^α). If s_1 ≥ h, then s_0+R^α ≥ C^{−1}, and the trivial bound C(D+1)^d/V suffices. Let s_1 < h and fix l. If y_l = 0, take s = s_0, w = 0: then p ∉ T, so T^l = ∅. Let y_l ≠ 0, let Q be the cell and 𝒰 the disjoint union of p+Q, p ∈ T^l∩(a+Λ′); |𝒰| = V·#(T^l∩(a+Λ′)). If u = p+q and u+sy_l = p′+q′ are in 𝒰 and s_1 ≤ s < h, then p′ = p+sy_l+(q−q′), |q−q′| ≤ R < ½c_0s^{1/α}, so p′ ∉ T, a contradiction. Hence on every line {u_0+sy_l: s ∈ ℝ} and in every parameter interval of length h, 𝒰 is contained in an interval of parameter length ≤ s_1. The line meets the ball of radius D+1 in a parameter interval of length ≤ 2(D+1)/|y_l|. So the length of 𝒰 on the line is ≤ (2(D+1)/(h|y_l|)+1)s_1|y_l| ≤ (2(D+1)/h+1)s_1, and Fubini's theorem gives |𝒰| ≤ Cs_1. Sum over l. ∎

**Lemma 3.** Let T ⊂ ℝ^d, d ≥ 1, be contained in a ball of radius D ≥ 1, 0 < c ≤ 1, 0 < s_0 ≤ r ≤ 1, and suppose that for all p ∈ T, s_0 ≤ s ≤ r, the ball B(p,s) contains a ball of radius cs/2 that does not meet T. Let Λ′, R, V be as in Lemma 2. Then #(T∩(a+Λ′)) ≤ C_3(s_0+R)^η/V with η = η(d,c) ∈ (0,1] and C_3 = C_3(d,D,c,r).

*Proof.* Let s_* = max(s_0,R); we may assume s_* ≤ r. Let A ≥ 4 be the least integer > 8√d/c. *Claim: if a half-open cube 𝒬 has side ℓ, 4s_* ≤ ℓ ≤ 4r, and is divided into A^d cubes of side ℓ/A, then one of these does not meet T.* Let 𝒬′ be the concentric cube of side ℓ/2. If there is p ∈ T∩𝒬′, then B(p,ℓ/4) ⊂ 𝒬 contains a ball of radius cℓ/8 that does not meet T; the small cube that contains its centre has diameter √dℓ/A < cℓ/8, so it does not meet T. If T∩𝒬′ = ∅, one of the small cubes lies in 𝒬′, because the side ℓ/2 of 𝒬′ is at least twice ℓ/A. So the claim holds. Cover the ball of radius D by C cubes of side ℓ_0 = 4r and divide them g times, ℓ_g = 4rA^{−g}. Let g be maximal with ℓ_g ≥ 4s_*. By the claim at most C(A^d−1)^{g+1} = CA^{(g+1)(d−η)} cubes of side ℓ_{g+1} meet T, where η = d−log(A^d−1)/log A > 0, and A^g ≤ r/s_*. A cube of side ℓ_{g+1} < 4s_* contains at most (4s_*+2R)^d/V ≤ (6s_*)^d/V points of a+Λ′, because the cells of these points are disjoint and lie in the R-neighbourhood of the cube. The product is ≤ Cs_*^{−(d−η)}s_*^d/V. ∎

**Lemma 4 (from (C) or (K) to few thin points).** In the setting of 1.2 let U ⊂ U_+ ⊂ B(0,D), D ≥ 1, where U = U_+ or U = {x ∈ U_+: x·u_n < τ} for some τ ∈ ℝ. Suppose that one of the following holds.
(C′) There are α, c_0, h ∈ (0,1] and unit vectors ν_1,…,ν_L such that for every x ∈ U there is l with x+{sν_l+w: 0 < s < h, |w| < c_0s^{1/α}} ⊂ U_+.
(K′) There are c, r ∈ (0,1] such that for all x ∈ U, 0 < s ≤ r there is z with B(z,cs) ⊂ U_+∩B(x,s).
Let R = √n·max_ld_l ≤ 1. Then for 1 ≤ i ≤ n−1 and R ≤ t ≤ 1
  #(Th_i(t)∩(a+Λ_i)) ≤ C_4t^η/V_i for all a ∈ E_i^⊥,
where η = α in the case (C′) and η = η(n,c) > 0 in the case (K′). C_4 depends on n, D and on the constants in (C′), (K′), but not on the basis, a, t.

*Proof.* Let T = Th_i(t) ⊂ E_i^⊥ ≅ ℝ^{n−i}. Two remarks.
(2.1) *If p′ ∈ E_i^⊥ and the fibre {τ′: p′+τ′u_i ∈ π_{i−1}(U_+)} contains an open interval of length t, then p′ ∉ T.* This is clear if U = U_+. Otherwise note that u_n ∈ E_i^⊥, since i ≤ n−1; so all x ∈ U_+ above p′ have the same value x·u_n = p′·u_n. If it is < τ, they all belong to U, and U has the same fibre as U_+ over p′; so p′ is not thin. If it is ≥ τ, then p′ ∉ U_i.
(2.2) *If B(z,ϱ) ⊂ U_+, ϱ ≥ t, and |p′−π_i(z)| < ϱ/2, then p′ ∉ T.* For π_{i−1}(B(z,ϱ)) is a ball of radius ϱ in E_{i−1}^⊥, and its section over p′ is an open interval of length ≥ √3ϱ > t.

*Case (C′).* For p ∈ T choose x ∈ U with π_i(x) = p and l as in (C′); this defines T^l. Let y_l = π_i(ν_l) and s_0 = (t/c_0)^α. For s_0 ≤ s < h apply (2.2) to z = x+sν_l and ϱ = c_0s^{1/α} ≥ t: p+sy_l+w ∉ T for |w| < ½c_0s^{1/α}. Lemma 2 with the lattice Λ_i gives #(…) ≤ C(t^α+R^α)/V_i ≤ Ct^α/V_i.

*Case (K′).* Let s_0 = t/c. If s_0 > r, the trivial bound C/V_i suffices. For p ∈ T, x ∈ U above p and s_0 ≤ s ≤ r take z from (K′); by (2.2) with ϱ = cs ≥ t the ball of radius cs/2 about π_i(z) does not meet T, and it lies in B(p,s). Lemma 3 gives the bound with η(n,c) = min_{1≤d≤n−1}η(d,c) (for n = 1 there is nothing to prove; put η(1,c) = 1). ∎

**Corollary 5.** Let ε, η ∈ (0,1]. Put δ_1 = ε/3, δ_{i+1} = ηδ_i/5, and c(n,ε,η) = C_0^nΠ_{i=1}^n(δ_i/2). In the situation of Lemma 4 (with exponent η) let N ≥ 2, d_l ≤ C_5N^{−ε} for all l, and suppose that π_{n−1}(U) contains an interval of length κ_0 > 0. There is N_0, depending on n, ε, D, C_5, κ_0 and the constants in (C′) or (K′), but not on b and the basis, such that for N ≥ N_0
  Σ_j‖S^{(m_j)}‖/j ≥ C_0^{−1}c(n,ε,η)(ln N)^n and ‖S‖ ≥ c(n,ε,η)(ln N)^n.

*Proof.* Check Proposition 1 for large N: d_l ≤ C_5N^{−ε} ≤ N^{−2δ_1}; R ≤ t_i = 3N^{−δ_i}; by Lemma 4 the number in (T) is ≤ C_4(3N^{−δ_i})^η/V_i ≤ CN^{−5δ_{i+1}}/V_i ≤ N^{−4δ_{i+1}}/V_i; t_n ≤ κ_0; N^{δ_n} ≥ 3 and δ_i ln N−1 ≥ ½δ_i ln N. ∎

## 3. Theorem A, the examples, Theorem C

**Theorem A: VALID.** *Proof.* For k ∈ ℤ^n, k ∈ NW+b if and only if −b/N+Σk_le_l/N ∈ W. Apply Corollary 5 with v_l = e_l/N, d_l = 1/N, ε = 1, the shift −b/N, and U = U_+ = W. (K) is (K′) with r = r_0, and (C) is (C′) with h = h_0. As W ≠ ∅, W contains a ball, so π_{n−1}(W) contains an interval. The constant is c(n,1,η) with η = η(n,c) in (i) and η = α in (ii); so in (ii) it is C_0^nΠ_{i=1}^n(1/6)(α/5)^{i−1}. It does not depend on r_0, c_0, h_0, L, diam W; only N_0 does. ∎

**Examples: VALID.**
*John domains.* Let every x ∈ W be joined with x_0 by a curve γ ⊂ W, parametrised by arc length, γ(0) = x, γ(ℓ) = x_0, with dist(γ(t),∂W) ≥ c_Jt, c_J ≤ 1. Let r_0 = min(1,dist(x_0,∂W)) and 0 < s ≤ r_0. If ℓ ≥ s/2, z = γ(s/2) satisfies B(z,c_Js/2) ⊂ W∩B(x,s). If ℓ < s/2, then B(x_0,s/2) ⊂ W∩B(x,s). So (K) holds with c = c_J/2.
*Hölder graphs.* If W is near a boundary point {x_n > φ(x′)} with |φ(x′)−φ(y′)| ≤ H|x′−y′|^α in suitable orthonormal coordinates, then x+se_n+w ∈ W for |w| < c_0s^{1/α}, 0 < s < h_0, because s+w_n > H|w′|^α if c_0+Hc_0^α < 1. ∂W is compact, so finitely many directions suffice; points with a positive distance from ∂W are trivial.
*Unions of convex sets.* Let x ∈ A ⊂ W, A convex, B(z,t) ⊂ A, all in a cube of diameter D ≥ t. If |z−x| ≥ t/2 and e = (z−x)/|z−x|, then x+se+w = x+(s/|z−x|)(z+w|z−x|/s−x) ∈ A for 0 < s < |z−x| and |w| < ts/|z−x|, in particular for 0 < s < t/2, |w| < (t/D)s. If |z−x| < t/2, then B(x,t/2) ⊂ A, and every direction is admissible with s < t/4, |w| < s. Choose finitely many unit vectors ν_l such that every unit vector has distance < t/2D from one of them: (C) holds with α = 1, c_0 = t/2D, h_0 = min(1,t/4). The number of convex sets plays no role. {dist(·,E) < t} is a union of balls of radius t.
*Sets W ⊂ W′ ⊂ cl W.* Let x ∈ W′, x_j ∈ W, x_j → x. (K): apply (K) to x_j with s/2, |x_j−x| < s/2; so (K) holds on W′ with c/2. (C): pass to a subsequence with a constant index l; if 0 < s < h_0 and |w| < c_0s^{1/α}, then x+sν_l+w = x_j+sν_l+(w+x−x_j) ∈ W for large j. So (C) holds on W′ with the same constants.

**Theorem C: VALID.** *Proof.* Let q be an integer with N^{1−ε/n} < q ≤ 2N^{1−ε/n}. There are q^n > N^{n−ε} classes a+qℤ^n, so one of them contains no point of R Δ (ℤ^n∩(NW_0+b)). With this a, k = a+qk′ gives R∩(a+qℤ^n) = {a+qk′: k′ ∈ ℤ^n∩(MW_0+b′)}, M = N/q ≥ ½N^{ε/n}, b′ = (b−a)/q. By (1.3), and because x ↦ qx preserves the measure of 𝕋^n, ‖R‖ ≥ ‖ℤ^n∩(MW_0+b′)‖ ≥ c_0(ln M)^n as soon as M ≥ N_0(W_0). If N^{ε/2n} ≥ 2, then ln M ≥ (ε/2n)ln N. ∎

*Remark.* The same proof shows: if W satisfies (N) with the constant c, then so does (with c(ε/2n)^n) every bounded W_1 for which #ℤ^n∩(N(WΔW_1)+b) ≤ N^{n−ε} for all b and all large N, in particular if the upper box dimension of WΔW_1 is < n−ε.

## 4. Theorem B and Corollary G

**4.1. Cut-off.** Let v(t) = max(0,min(1,2−|t|)) = 2Δ(t/2)−Δ(t), Δ(t) = max(0,1−|t|). The Fourier transforms of Δ(t/2), Δ(t) are ≥ 0 with integral 1, so ∫|v̂| ≤ 3, and by Poisson summation
  (4.1) ∫_{𝕋^n}|Σ_kΠ_iv((k_i−a_i)/ϱ)e(k·x)|dx ≤ 3^n for all a ∈ ℝ^n, ϱ > 0.

**Theorem B: VALID.** *Proof.* Let V = W or V = ℝ^n∖W have the good exposed point q, with r_1, ξ. Let ρ_1 = r_1/(5√n) and χ(x) = Π_iv((x_i−q_i)/ρ_1). Then χ = 1 on B(q,ρ_1) and supp χ ⊂ B(q,r_1/2). Let f = Σ_{k∈ℤ^n∩(NW+b)}e(k·x) and g_V = Σ1_V(x_k)χ(x_k)e(k·x), x_k = (k−b)/N. If V = W, g_V is the convolution of f with the kernel 𝒦 = Σ_kχ(x_k)e(k·x); if V = ℝ^n∖W, g_V = 𝒦−𝒦∗f. By (4.1), in both cases

  (4.2) ‖f‖ ≥ 3^{−n}‖g_V‖−1.

*A rational direction.* C_q = cl(V∩B(q,r_1)) is compact, so σ := min{ξ·(x−q): x ∈ C_q, |x−q| ≥ ρ_1/2} > 0 by (E) (σ := 1 if there is no such x). The directions of primitive integer vectors are dense; choose a primitive ζ ∈ ℤ^n such that ζ′ = ζ/|ζ| satisfies |ζ′−ξ| ≤ σ/4. As |x−q| ≤ r_1 ≤ 1 on C_q, ζ′·(x−q) ≥ 3σ/4 for x ∈ C_q, |x−q| ≥ ρ_1/2. Therefore
  U_+ := {x ∈ V∩B(q,r_1): ζ′·(x−q) < 3σ/4} ⊂ B(q,ρ_1/2), U := {x ∈ U_+: ζ′·(x−q) < σ/2}.

*(C′) or (K′).* Let x ∈ U; then x ∈ V∩B(q,r_1/2) and (G) applies. In the case (C) let h = min(h_0,σ/8,ρ_1/4): for 0 < s < h and |w| < c_0s^{1/α} ≤ s the point x+sν_l+w is in V, has distance < 2s ≤ ρ_1/2 from x, so it is in B(q,r_1), and its value of ζ′·(·−q) is < σ/2+2s ≤ 3σ/4; so it is in U_+. In the case (K) let r = min(r_1/2,σ/4,ρ_1/2): for 0 < s ≤ r the ball B(z,cs) ⊂ V∩B(x,s) is contained in U_+ for the same reason. Since q ∈ cl V, there is x ∈ V with |x−q| < min(σ/4,ρ_1/2); it is in U, and (C′) or (K′) with small s gives a ball in U.

*Basis.* Let v_1^0,…,v_n^0 be a basis of ℤ^n with ζ·v_l^0 = 0 for l < n and ζ·v_n^0 = 1, v_l = v_l^0/N. Then E_{n−1} = ζ^⊥, u_n = ζ′, d_l ≤ C_5/N, and U = {x ∈ U_+: x·u_n < τ} with τ = q·ζ′+σ/2. Write k = Σk′_lv_l^0, so k′_n = ζ·k and x_k·u_n = (k′_n−ζ·b)/(N|ζ|). By (1.2) ‖g_V‖ = ‖a‖ with a(k′) = 1_V(x_k)χ(x_k). If a(k′) ≠ 0 and x_k·u_n < τ, then x_k ∈ U and χ(x_k) = 1, because U ⊂ B(q,ρ_1); conversely a(k′) = 1 if x_k ∈ U. So the first values m_1 < m_2 < … of k′_n on supp a are those with x_k·u_n < τ, and the corresponding sections of a are the indicators of the sections of S = {k′: −b/N+Σk′_lv_l ∈ U}. By (1.1) and Corollary 5 (ε = 1)
  ‖g_V‖ ≥ C_0Σ_j‖S^{(m_j)}‖/j ≥ c(n,1,η)(ln N)^n for N ≥ N_0, uniformly in b,
with η = α, respectively η = η(n,c). With (4.2), W satisfies (N) with the constant ½3^{−n}c(n,1,η), which depends only on n and α, respectively on n and c. ∎

*Remark.* The basis v_l^0 depends on W. This does not spoil the constant, because Lemma 4 uses orthogonal projections in ℝ^n: the exponent η is the same for all bases, and the basis enters only into N_0.

**Corollary G: VALID.** *Proof.* Let V_0 = W_0 or ℝ^n∖W_0 have the good exposed point q, and let V = W, respectively ℝ^n∖W; so (VΔV_0)∩B = (WΔW_0)∩B. Choose ε ∈ (0,1] such that the upper box dimension of this set is < n−ε. Then at most N^{n−ε} points k ∈ ℤ^n have (k−b)/N in it, for N ≥ N_1 and all b. As in the proof of Theorem C there are q_0 ∈ ℕ and a ∈ ℤ^n with M = N/q_0 ≥ ½N^{ε/n}, b′ = (b−a)/q_0, ‖ℤ^n∩(NW+b)‖ ≥ ‖ℤ^n∩(MW+b′)‖, such that for all k ∈ ℤ^n with x = (k−b′)/M ∈ B we have x ∈ V ⟺ x ∈ V_0. Apply the proof of Theorem B to M, b′. The function g_V for W is equal to g_{V_0}, because supp χ ⊂ B(q,r_1/2) ⊂ B, and the lower bound for ‖g_{V_0}‖ uses only V_0∩B(q,r_1). So ‖ℤ^n∩(NW+b)‖ ≥ c(ln M)^n ≥ c(ε/2n)^n(ln N)^n for large N. ∎

## 5. Theorem D

**(i): VALID.** *Proof.* Let H_1,…,H_m be the boundary hyperplanes of the half-spaces. On each open cell of ℝ^n∖∪H_j the indicator of W is constant. Let W_0 be the union of the open cells contained in W. W_0 ≠ ∅, because W has interior points, and int W is not contained in ∪H_j. W_0 is a finite union of bounded open convex sets, so by the third example (C) holds with α = 1, and by Theorem A(ii) W_0 satisfies (N) with a constant c(n,1). WΔW_0 is a bounded subset of ∪H_j, so at most CN^{n−1} ≤ N^{n−1/2} lattice points are in N(WΔW_0)+b. Theorem C with ε = ½ gives (N) for W with the constant c(n,1)(1/4n)^n. ∎

**(ii): VALID.** Fix a polynomially bounded o-minimal expansion of the real field; *definable* refers to it.

**Lemma 6.** Let d ≥ 1 and let 𝒜 ⊂ ℝ^p×[0,1]^d be definable such that every 𝒜_y = {x: (y,x) ∈ 𝒜} has empty interior. There is C such that for all y ∈ ℝ^p, 0 < ε ≤ 1, a ∈ ℝ^d at most Cε^{−(d−1)} of the closed cubes a+ε(k+[0,1]^d), k ∈ ℤ^d, meet 𝒜_y.

*Proof.* Induction on d, for all p. For d = 1, 𝒜_y is finite with a uniformly bounded number of points. Let d ≥ 2 and let a cube 𝒬 meet A = 𝒜_y. If A∩∂𝒬 = ∅, then A∩𝒬 is open and closed in A, so 𝒬 contains a connected component of A in its interior; there are at most K such cubes, K independent of y. Otherwise a face of 𝒬 meets A; it lies in a hyperplane {x_i = h}, h ∈ a_i+εℤ. For fixed i, y the set of h for which the section A∩{x_i = h} has interior points relative to the hyperplane is definable and contains no interval, since otherwise A would have interior points; so it has at most K′ elements, K′ independent of y. For all other h the induction hypothesis (parameters (y,h)) shows that at most Cε^{−(d−2)} faces in {x_i = h} meet A; for the exceptional h there are at most C(1/ε+2)^{d−1} faces that meet [0,1]^d. At most 1/ε+2 values h matter for each i, and every face belongs to two cubes. So the number of cubes is ≤ Cε^{−(d−1)}. ∎

**Lemma 7.** Let d ≥ 1, X ⊂ ℝ^d bounded and definable, g: X → (0,∞) definable. There are C and η ∈ (0,1] such that #{k ∈ ℤ^d: x = (k−a)/N ∈ X, g(x) ≤ t} ≤ CN^dt^η for all N ≥ 1, 1/N ≤ t ≤ 1, a ∈ ℝ^d.

*Proof.* We may assume X ⊂ [0,1]^d (a similarity changes only C). By cell decomposition X is a finite union of cells on which g is continuous. A cell that is not open has empty interior, and by Lemma 6 (ε = 1/N) it contains at most CN^{d−1} ≤ CN^dt of the points. Let 𝒞 be an open cell. For 0 < s < 1 the set {x ∈ 𝒞: dist(x,∂𝒞) ≥ s} is compact; let m(s) ∈ (0,1] be the minimum of 1 and of g on this set. m is definable, positive and non-decreasing. By polynomial boundedness (applied to 1/m(1/·) at ∞) and monotonicity there are C, R′ ≥ 1 with m(s) ≥ C^{−1}s^{R′} on (0,1). If x ∈ 𝒞 and g(x) ≤ t, then s = dist(x,∂𝒞) satisfies m(s) ≤ t, so s ≤ (Ct)^{1/R′}. ∂𝒞 ⊂ [0,1]^d is definable with empty interior. Let ϵ = max((Ct)^{1/R′},1/N); we may assume ϵ ≤ 1. By Lemma 6 the points x in question lie in at most C3^dϵ^{−(d−1)} cubes of side ϵ, each of which contains at most C(ϵN)^d of them. Together CN^dϵ ≤ CN^dt^{1/R′}. ∎

*Proof of D(ii).* Semialgebraic sets are definable in the real field, bounded subanalytic sets in ℝ_an. Let W be definable, W_0 = int W ≠ ∅. W∖W_0 is definable with empty interior; by Lemma 6 at most CN^{n−1} ≤ N^{n−1/2} points of ℤ^n lie in N(W∖W_0)+b. By Theorem C (ε = ½) it suffices to prove (N) for the open set W_0. Let v_l = e_l/N, 1 ≤ i ≤ n−1. π_i(W_0) is open and definable, and the fibre of π_{i−1}(W_0) over p ∈ π_i(W_0) is a non-empty open subset of ℝ. Let g_i(p) > 0 be the supremum of the lengths of the open intervals in it; g_i is definable, and a t-thin point has g_i(p) ≤ t. By Lemma 7 with d = n−i, #(Th_i(t)∩(a+Λ_i)) ≤ CN^{n−i}t^{η_i} = Ct^{η_i}/V_i for 1/N ≤ t ≤ 1. This is the conclusion of Lemma 4 with η = min η_i, and the proof of Corollary 5 uses nothing else (R = √n/N ≤ t_i). So W_0 satisfies (N) with c(n,1,η). ∎

## 6. Theorem E

**Theorem E: VALID.** *Proof.* By (1.2), applied to a basis of ℤ^n whose dual basis has ξ as its last element, we may assume ξ·x = x_n (W is replaced by its image under an element of GL_n(ℤ)). Let S = ℤ^n∩(NW+b), I = cl{x_n: x ∈ W}, which is compact, J = {x_n: x ∈ int W}, which is open and not empty; |I∖J| = 0. For h ∈ J let ϱ(h) > 0 be the supremum of the sides of the closed cubes contained in the open set (int W)_h = {x′ ∈ ℝ^{n−1}: (x′,h) ∈ int W} ≠ ∅. If 𝒬 ⊂ (int W)_h is a closed cube, then 𝒬 ⊂ (int W)_{h′} for h′ near h, by compactness; so J_κ := {h ∈ J: ϱ(h) > κ} is open, and I_κ := I∖J_κ is compact. As κ ↓ 0, I_κ decreases to I∖J, so |I_κ| → 0.

*One section.* For every finite S′ ⊂ ℤ^d, d ≥ 1, we have ‖S′‖ ≥ C_0ln#S′ (order S′ lexicographically, i.e. apply MPS to the exponents k_1+𝓜k_2+…+𝓜^{d−1}k_d and let 𝓜 → ∞). If m ∈ ℤ and (m−b_n)/N ∈ J_κ, the section S^{(m)} = {k′: (k′,m) ∈ S} contains all lattice points of a cube of side ≥ κN; so ‖S^{(m)}‖ ≥ C_0(n−1)ln(κN−1) for κN > 1.

*Summation.* All m with S^{(m)} ≠ ∅ satisfy (m−b_n)/N ∈ I. Let e be the number of m ∈ ℤ with (m−b_n)/N ∈ I_κ and g the number of those with (m−b_n)/N ∈ J_κ. The intervals of length 1/N that begin at the points (m−b_n)/N ∈ I_κ are disjoint and lie in the 1/N-neighbourhood of the compact set I_κ, so e ≤ N(|I_κ|+o(1)), uniformly in b. J_κ contains a finite union of intervals of total length ≥ |J_κ|/2, so g ≥ N(|J_κ|/2−o(1)), uniformly in b. The r-th good m has a rank ≤ r+e. By (1.1), for fixed κ and N → ∞
  ‖S‖ ≥ C_0·C_0(n−1)ln(κN−1)·Σ_{r=1}^g1/(r+e) ≥ C_0²(n−1)ln(κN−1)·ln((g+e+1)/(e+1)).
Since |J_κ| → |J| > 0 as κ ↓ 0, for small κ this gives liminf_{N→∞}inf_b‖S‖/ln N ≥ C_0²(n−1)ln(|J|/(4|I_κ|)) (read +∞ if |I_κ| = 0). Let κ ↓ 0. ∎

*The example.* If G is a bounded connected open set and G ⊂ W ⊂ cl G, then {ξ·x: x ∈ G} is an open interval, contained in {ξ·x: x ∈ int W}, and cl{ξ·x: x ∈ W} is its closure. The difference has at most two points.

## 7. Theorem F

**Theorem F: VALID.** *Proof.* Let |F(y)−F(y′)| ≤ H|y−y′|^α, H ≥ 1, Z = max F ∈ (0,1], supp F ⊂ B(0,ρ), ρ ≥ 1, c_F = Z/(8ρ). dist is the Euclidean distance.

**Step 1 (a rational point near θ whose multiples are well separated).** *Claim: for large N there are j_1 ∈ ℕ and p_1 ∈ ℤ^n such that ρ_0 = p_1/j_1 satisfies*
(7.1) |θ−ρ_0| ≤ c_F/N; (7.2) dist(jρ_0,ℤ^n) ≥ r′ := ½c_0^{1/(s+1)}(c_F/N)^{s/(s+1)} for 0 < j < j_1; (7.3) j_1 ≥ (c_0N/c_F)^{1/(s+1)}.

Let 1 = j^{(0)} < j^{(1)} < … be the best approximation denominators of θ: η^{(i)} = dist(j^{(i)}θ,ℤ^n) is strictly decreasing, and dist(jθ,ℤ^n) ≥ η^{(i)} for 1 ≤ j < j^{(i+1)}. All η^{(i)} are > 0 and η^{(i)} → 0 (Dirichlet), so the sequence is infinite. Let i be the first index with η^{(i)} ≤ c_Fj^{(i)}/N; it exists, because the right side tends to ∞. For large N, i ≥ 1, since η^{(0)} ≥ c_0. Put j_1 = j^{(i)}, j_0 = j^{(i−1)}, and let p_1 be the point of ℤ^n nearest to j_1θ. Then |θ−ρ_0| = η^{(i)}/j_1 ≤ c_F/N. By the choice of i, η^{(i−1)} > c_Fj_0/N, and by hypothesis η^{(i−1)} ≥ c_0j_0^{−s}; hence η^{(i−1)} ≥ (c_Fj_0/N)^{s/(s+1)}(c_0j_0^{−s})^{1/(s+1)} = 2r′. If 1 ≤ j ≤ j_1/2, then
  dist(jρ_0,ℤ^n) ≥ dist(jθ,ℤ^n)−j|θ−ρ_0| ≥ η^{(i−1)}−(j/j_1)η^{(i)} ≥ ½η^{(i−1)} ≥ r′.
If j_1/2 < j < j_1, use dist(jρ_0,ℤ^n) = dist((j_1−j)ρ_0,ℤ^n). (7.3) follows from c_0j_1^{−s} ≤ η^{(i)} ≤ c_Fj_1/N.

**Step 2 (the sublattice).** Let Γ′ = {k ∈ ℤ^n: k·ρ_0 ∈ ℤ} = {k: k·p_1 ≡ 0 mod j_1}. Its dual lattice is ℤ^n+ℤρ_0. By (7.2) the non-zero vectors of the dual lattice have length ≥ min(1,r′) = r′ for large N. By the transference theorem the largest successive minimum of Γ′ is ≤ C/r′, and Γ′ has a basis w_1,…,w_n with |w_l| ≤ C/r′ (Cassels, *An Introduction to the Geometry of Numbers*, Section VIII.5, Theorem VI, and Section V.4, Lemma 8). Put v_l = w_l/N. With ε := 1/(s+1),
  (7.4) d_l ≤ |v_l| ≤ C/(r′N) = C_5N^{−ε}.

**Step 3 (R_N on cosets of Γ′).** By (7.2) j_1 is the exact order of ρ_0 modulo ℤ^n, so gcd(j_1,p_{1,1},…,p_{1,n}) = 1, and {a·ρ_0 mod 1: a ∈ ℤ^n} = (1/j_1)ℤ/ℤ. Let 𝔅 = (1/j_1)ℤ∩(Z/2,3Z/4). For β ∈ 𝔅 choose a_β ∈ ℤ^n with a_β·ρ_0 ≡ β mod 1. Let λ = N(θ−ρ_0), |λ| ≤ c_F. For k ∈ a_β+Γ′ we have k·θ = k·ρ_0+k·(θ−ρ_0) ≡ β+λ·(k/N) mod 1. If |k/N| ≤ ρ, then |λ·(k/N)| ≤ Z/8, so β+λ·(k/N) ∈ (0,1) is the fractional part {k·θ}. If |k/N| > ρ, then F(k/N) = 0 and k ∉ R_N. Consequently
  R_N∩(a_β+Γ′) = {k ∈ a_β+Γ′: k/N ∈ D_β}, D_β = {y: |y| ≤ ρ, G(y) > β}, G(y) = F(y)−λ·y.
On |y| = ρ, G ≤ Z/8 < Z/2 < β; so D_β is an open set with closure in B(0,ρ). By (1.3), (1.2)

  (7.5) ‖R_N‖ ≥ ‖S‖, S = {k′ ∈ ℤ^n: a_β/N+Σk′_lv_l ∈ D_β}.

**Step 4 (a good β).** We apply Proposition 1 to U = D_β, b = a_β/N, with δ_1 = ε/3, δ_{i+1} = αδ_i/6, t_i = 3N^{−δ_i}. Let R = √n·max d_l ≤ CN^{−ε} and κ_i = 2H(t_i^α+R^α) (note |λ| ≤ 1 ≤ H, so |G(y)−G(y′)| ≤ 2H|y−y′|^α for |y−y′| ≤ 1). For p ∈ π_i(cl B(0,ρ)) let G_i(p) = max{G(y): |y| ≤ ρ, π_i(y) = p}. Then π_i(D_β) = {p: G_i(p) > β}. N is large in what follows.

(7.6) *If y ∈ cl B(0,ρ), G(y) > β−κ_i and |y′−y| ≤ t with t ≤ 1, 2Ht^α ≤ κ_i, then y′ ∈ B(0,ρ) and G(y′) ≥ G(y)−2Ht^α.* On the segment from y to y′, as long as it stays in cl B(0,ρ), G > β−2κ_i > Z/4, while G ≤ Z/8 on |y| = ρ. So the segment stays in B(0,ρ).

*Thin points.* Let p ∈ Th_i(t_i) for D_β, and let y be a maximum point for G_i(p) > β. If G(y) > β+2Ht_i^α, then by (7.6) y+τ′u_i ∈ D_β for |τ′| < t_i, and the fibre of p contains an interval of length 2t_i, a contradiction. So β < G_i(p) ≤ β+2Ht_i^α. If p″ ∈ p+Q_i, then |p″−p| ≤ R; by (7.6), applied to y and y+(p″−p), G_i(p″) ≥ G_i(p)−2HR^α, and in the same way (interchange p and p″) G_i(p) ≥ G_i(p″)−2HR^α. So |G_i(p″)−β| ≤ κ_i on the whole cell p+Q_i. The cells of different lattice points are disjoint; hence, with τ_i(β) the number of points in (T),
  V_iτ_i(β) ≤ |{p″ ∈ π_i(B(0,ρ)): |G_i(p″)−β| ≤ κ_i}|.
*Average over β.* For fixed p″ at most 2κ_ij_1+1 elements β ∈ 𝔅 satisfy |G_i(p″)−β| ≤ κ_i, and #𝔅 ≥ Zj_1/8. So by (7.3)
  (1/#𝔅)Σ_{β∈𝔅}V_iτ_i(β) ≤ C(κ_i+1/j_1) ≤ C(N^{−αδ_i}+N^{−αε}+N^{−ε}) ≤ CN^{−αδ_i} = CN^{−6δ_{i+1}}.
Hence Σ_{i=1}^{n−1}N^{4δ_{i+1}}·(mean of V_iτ_i) ≤ CΣN^{−2δ_{i+1}} < 1 for large N, and there is β ∈ 𝔅 with V_iτ_i(β) ≤ N^{−4δ_{i+1}} for all 1 ≤ i ≤ n−1. This is (T).

*The other hypotheses.* d_l ≤ C_5N^{−ε} ≤ N^{−2δ_1}. If F(y_0) = Z, then G(y_0) ≥ 7Z/8, so by continuity D_β contains a ball about y_0 whose radius depends only on F; this gives (T_n). δ_{i+1} ≤ δ_i/4 and N^{δ_n} ≥ 3 are clear. Proposition 1 and (7.5) yield ‖R_N‖ ≥ C_0^nΠ(δ_i ln N−1) ≥ C_0^nΠ(δ_i/2)(ln N)^n for N ≥ N_0(F,θ); δ_i depends only on n, α, s. ∎

*Remark.* The proof includes n = 1 (then (T) is void). Hölder continuity is used only for the polynomial bound of κ_i.

## 8. Remarks and tests

1. *Attempts to find a counterexample.* (a) Thin parts, dust, infinitely many pieces: they are harmful only if the thin sections are not polynomially few, and (C), (K) exclude this. (b) The constants in A do not depend on c_0, h_0, L or diam W, although these numbers enter into the number of thin sections; they can be absorbed in N_0, since only the exponent η matters. (c) A thin curved cusp such as {|y−x^{3/2}| < x^6, 0 < x < 1} violates (C) for every α and every finite set of directions; it is covered by D(ii), not by A. (d) In F the set {0 < F < t} may have a measure that does not decay like a power of t. So rows near the edge of the support can be thin in large number, and a direct summation over R_N fails. The coset a_β+Γ′ avoids this region: on D_β we have F > β+λ·y > 3Z/8. (e) For the condition in F it matters that Γ′ = {k: k·p_1 ≡ 0 mod j_1} and not j_1ℤ^n is used: j_1 may be larger than N.
2. *What is used of W.* The proofs of A, B, D, F use only the number of thin sections. So (N) holds, with a constant that depends on n and η, for every bounded W with interior points for which the conclusion of Lemma 4 holds (v_l = e_l/N, 1/N ≤ t ≤ 1).
3. *Numerical tests* (`code_blind_C/`, evidence only). `theoremF_step.py`: for four θ ∈ ℝ^2, among them (√2,0), (g,g/2+1/3) with g = (√5−1)/2 and a point close to (1/7,2/7), and N = 200, 777.7, 1400, the inequalities (7.1), (7.2) hold, the identity R_N∩(a_β+Γ′) = (a_β+Γ′)∩ND_β holds for all β ∈ 𝔅 without exception, and for the best β there are no thin rows (rows with fewer points than the square root of the longest row). `small_norms.py`: for a disc, a cusp, sixty small discs, a corkscrew set and the curved cusp in (c), N = 32, …, 512, the sum L(S) that results from (1.1) is between 0.45 and 1.6 times (ln N)^2.

## 9. Literature (searched after the proofs were on file, from 03:16 PT on 22 December 2026; interfaces of arXiv and Crossref, texts from arXiv and from the publisher of the survey)

- *The conjecture* is quoted in E. Liflyand, *Lebesgue constants of multiple Fourier series*, Online J. Anal. Comb. 1 (2006), #5, Section 4.2: Yudin's lower bound ln^nN needs convexity; "his [Nazarov's] conjecture is that the only, in a sense, assumption should be the one that a ball is contained in a generating set. […] This problem is still open."
- *Convex sets.* V. A. Yudin, Math. Notes 25 (1979), 63–65: ≥ c(W)ln^nN for closed bounded convex sets that contain a ball. For convex polyhedra Yu. Kolomoitsev and T. Lomako, Trans. Amer. Math. Soc. 370 (2018), 6909–6932, prove a lower bound with a constant c(n) and upper bounds of the same order. If ∂W contains a smooth piece with non-vanishing curvature, the norms grow like a power N^{(n−1)/2} (Liflyand; Liflyand, Ramm, Zaslavsky, J. Fourier Anal. Appl. 2 (1995), 287–301), so Theorems A–G are of interest for other sets.
- *The iteration of MPS.* Inequality (1.1) is Theorem 1.2 of B. Hanson, *Littlewood's problem for sets with multidimensional structure*, Int. Math. Res. Not. IMRN 2021, 16736–16750, and must be credited to him. His Theorem 1.3 gives C_0^nΠ ln n_i if **all** non-empty fibres are large; G. Petridis, Math. Proc. Cambridge Philos. Soc. 154 (2013), 381–392, has earlier, weaker bounds of this type. Neither covers sets with thin non-empty sections.
- I found none of the statements A, B, C, D(ii), E, F, G in the literature; D(i) is known for convex polyhedra. As far as I can tell the counting of thin sections (Lemmas 2–4 with Proposition 1) and the reduction of Theorem F are new. The conjecture itself (every bounded W with interior points) is not decided here.
