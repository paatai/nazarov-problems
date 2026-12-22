Curated by Paata Ivanisvili

# N026, second part: the usual quasi-norm of L^{1,∞}(w) (two-sided level sets)

**Problem:** N026. This file supplements `constructor_A.md` (one-sided level sets) and settles the case left open there. It is self-contained.
**Times (PT):** proof found 21 December 2026, 23:35; this version 23:44.

**Status: PROVED.** For every Q ≥ 1

sup_{[w]_{A_1} ≤ Q} sup_{|ε_J| ≤ 1} ‖T_ε‖_{L¹(w)→L^{1,∞}(w)} = sup_{[w]_{A_1} ≤ Q} sup_{ε_J = ±1} ‖T_ε‖_{L¹(w)→L^{1,∞}(w)},  ‖g‖_{L^{1,∞}(w)} = sup_{λ>0} λ w{|g| > λ}.

**This is the question of the sheet, literally** ("Is C_{[−1,1]}(Q) = C_±(Q) for every Q?"): **yes.** As in the first part, the replacement is possible weight by weight and set by set, after inserting steps in which the mean of the weight does not change. **Not claimed:** equality of the norms for one fixed weight; any value of the constants.

The proof is different from the first part (homogeneity is not available for two levels). It uses that the value functions are *nowhere strictly concave* except at two points, and a dimension count at a hypothetical optimal step with |ε| < 1; to do this without smoothness we use the theorem on sums of Crandall, Ishii and Lions.

---

## 1. Claims

**Notation.** As in `constructor_A.md`: I dyadic interval, 𝒟(I) its dyadic subintervals, J_± halves, h_J Haar functions with ‖h_J‖_2 = 1, ⟨g⟩_J means, w(E) = ∫_E w, [w]_{A_1(I)} = sup_{J∈𝒟(I)}⟨w⟩_J/ess inf_J w, T_ε^Iφ = Σ_{J∈𝒟(I)}ε_J(φ,h_J)h_J; step functions are constant on the dyadic intervals of some generation. For 𝓔 = {−1,1} or [−1,1] let C^{(2)}_𝓔(Q) be the best constant in

w{t ∈ I: |T_ε^Iφ(t)| ≥ λ} ≤ (C/λ)∫_I|φ|w for all dyadic I, [w]_{A_1(I)} ≤ Q, φ ∈ L¹(I,w), ε_J ∈ 𝓔, λ > 0,  (1)

and C^{(2),ℝ}_𝓔(Q) the best constant in the same inequality on ℝ; so C^{(2),ℝ}_𝓔(Q) = sup_{[w] ≤ Q}sup_{ε_J∈𝓔}‖T_ε‖_{L¹(w)→L^{1,∞}(w)}.

> **Theorem 5.** Let w > 0 and φ be step functions on I, |ε_J| ≤ 1, y_0 ∈ ℝ, ψ = y_0+T_ε^Iφ. For every δ > 0 there are step functions w̃ > 0, φ̃ on I and signs ε̃_J ∈ {−1,1} such that, with ψ̃ = y_0+T_ε̃^Iφ̃,
> (a) w̃ has the same distribution as w; ⟨φ̃⟩_I = ⟨φ⟩_I; for every J ∈ 𝒟(I) there is J′ ∈ 𝒟(I) with (⟨w̃⟩_J, min_J w̃) = (⟨w⟩_{J′}, min_{J′}w), J′ = I for J = I; hence [w̃]_{A_1(I)} = [w]_{A_1(I)};
> (b) ⟨|φ̃|w̃⟩_I ≤ ⟨|φ|w⟩_I+δ;
> (c) w̃{|ψ̃| ≥ 1} ≥ w{|ψ| ≥ 1}−δ.

> **Theorem 6.** C^{(2)}_{[−1,1]}(Q) = C^{(2)}_{{−1,1}}(Q) = C^{(2),ℝ}_{[−1,1]}(Q) = C^{(2),ℝ}_{{−1,1}}(Q) for every Q ≥ 1.

> **Theorem 7.** Let 𝐁^{(2)}_𝓔(x), x_3 > |x_1|x_5, 0 < x_5 ≤ x_4 ≤ Qx_5, be the supremum of |I|^{−1}w{|ψ| ≥ 1} over step functions φ, w and ε_J ∈ 𝓔 with [w]_{A_1(I)} ≤ Q, ψ = x_2+T_ε^Iφ, ⟨φ⟩_I = x_1, ⟨|φ|w⟩_I = x_3, ⟨w⟩_I = x_4, min_I w = x_5. Then 𝐁^{(2)}_{[−1,1]} = 𝐁^{(2)}_{{−1,1}}.

**External result used** (M. G. Crandall, H. Ishii, P.-L. Lions, *User's guide to viscosity solutions of second order partial differential equations*, Bull. Amer. Math. Soc. 27 (1992), 1–67, Theorem 3.2; read in arXiv:math/9207212). For a function u: ℝ²→ℝ let J^{2,+}u(z) be the set of (a,X), a ∈ ℝ², X a symmetric 2×2 matrix, with u(z′) ≤ u(z)+a·(z′−z)+½X(z′−z)·(z′−z)+o(|z′−z|²), and let J̄^{2,+}u(z) be the set of limits of (a_n,X_n) ∈ J^{2,+}u(z_n) with z_n → z, u(z_n) → u(z).

> **(TS)** Let u_1,…,u_k: ℝ²→ℝ be continuous, Φ ∈ C²(ℝ^{2k}), and let ẑ = (ẑ_1,…,ẑ_k) be a local maximum of u_1(z_1)+…+u_k(z_k)−Φ(z). Then for every κ > 0 there are X_1,…,X_k with (D_{z_i}Φ(ẑ),X_i) ∈ J̄^{2,+}u_i(ẑ_i) and diag(X_1,…,X_k) ≤ A+κA², A = D²Φ(ẑ).

## 2. Claim ledger

| claim | tag |
|---|---|
| Theorems 5, 6, 7 | [proved] §3, using (TS) as a black box |
| Property (N) (Proposition 9) on lattices, 22 random trees: max over directions of the second difference ≥ −2·10⁻¹⁴ at every lattice point | [numerical], `code_A/twosided_checks.py`, `.log` |
| Gain of |ε| ≤ 1 moves over ±1 moves on lattices: ≤ 10⁻¹⁵, or of the order of the mesh | [numerical], same file; Bellman functions: `code_A/lattice_bellman.c`, `checks.log` |

## 3. Proof

### 3.1 Coordinates
For a state (x,y) = (value of φ, value of ψ) put p = (1−y−x)/2, q = (1−y+x)/2, so x = q−p, y = 1−p−q; P = (p,q); x(P) = q−p. A step (x,y) → (x±d, y±εd) is P → P_± with Δp·Δq = −(1−ε²)d², where Δ = P_+−P_−. So steps with |ε| ≤ 1 are those with Δp·Δq ≤ 0, and steps with ε = ±1 are the *axis-parallel* ones (Δp = 0 or Δq = 0). Let

C = (0,1)² = {|x|+|y| < 1}, R = ℝ²∖C, O = (0,0) [x = 0, y = 1], O′ = (1,1) [x = 0, y = −1].

If |ψ| ≥ 1, then P ∈ R. A function on ℝ² is called *biconcave* if it is concave in p for each q and concave in q for each p. A locally bounded biconcave function is locally Lipschitz.

**(2)** *If Δp·Δq ≤ 0 and P = ½(P_++P_−) ∈ C, then P_+, P_− ∉ {O,O′}.* Indeed, if P_+ = O, then Δ = −P_− = −2P, so pq ≤ 0 and P ∉ C; if P_+ = O′, then Δ = 2(O′−P), so (1−p)(1−q) ≤ 0 and P ∉ C. The same for P_−.

### 3.2 Stretched copies and minimal costs (as in the first part)
Let w be constant on the intervals of generation N of I, *nodes*: J ∈ 𝒟(I) of generation ≤ N; *leaves*: generation N; w_J = ⟨w⟩_J, m_J = min_J w. 𝒞_J is the family of labelled step weights on dyadic intervals L generated by: (L) for a leaf J the constant w_J, one terminal interval, label J; (S) if J is not a leaf and the restrictions to L_± are in 𝒞_{J_±}, then the weight on L is in 𝒞_J; (W) if both restrictions to L_± are in 𝒞_J, then the weight on L is in 𝒞_J. On a terminal interval with label n the weight is w_n. By induction w̃ ∈ 𝒞_J has mean w_J and minimum m_J, the label n occupies the fraction |n|/|J| of L, and every dyadic subinterval of L is in some 𝒞_{J′}, J′ ⊂ J, or lies in a terminal interval. So every w̃ ∈ 𝒞_I on I satisfies (a).

Let T be the set of leaves on which |ψ| ≥ 1. A *±plan* at J from P ↔ (x,y): w̃ ∈ 𝒞_J on some L, a step function φ̃ with mean x, constant on the terminal intervals, and signs ε̃; ψ̃ = y+T_ε̃^Lφ̃. Its cost is ⟨|φ̃|w̃⟩_L, its defect is the relative measure of the terminal intervals with label in T and |ψ̃| < 1. Let g_J(P) = lim_{δ→0} inf{cost of ±plans at J from P with defect ≤ δ}.

(G1) g_J(P) ≥ m_J|x|, with equality if P ∈ R or if T contains no leaf in J.
*Proof.* ⟨|φ̃|w̃⟩_L ≥ m_J|⟨φ̃⟩_L|. For "≤" take a leaf n ⊂ J with w_n = m_J, a member of 𝒞_J with a terminal interval E of label n and small relative measure η, and φ̃ = x/η on E, 0 off E. The cost is m_J|x|. If T has no leaf in J, the defect is 0. Let P ∈ R. If min(p,q) ≤ 0 and x ≥ 0, then p ≤ 0; take all signs −1: off E, 1−ψ̃ = 1−y+φ̃−x = 2p ≤ 0. If min(p,q) ≤ 0 and x < 0, then q ≤ 0; take all signs +1: off E, 1−ψ̃ = 1−y−φ̃+x = 2q ≤ 0. If max(p,q) ≥ 1, apply this to (x,−y), i.e. to (1−q,1−p), and change the signs of ψ̃ and ε̃. The defect is ≤ η. ∎
(G2) If J is not a leaf and P_± is an axis-parallel pair with midpoint P, then g_J(P) ≤ ½(g_{J_+}(P_+)+g_{J_−}(P_−)); and for every node g_J(P) ≤ ½(g_J(P_+)+g_J(P_−)). *(The first step is a ±1 step; costs and defects are averaged; rules (S), (W).)*
(G3) g_J ≤ m_J on C. *Proof.* From (p,q) ∈ C go on the line q = const from p to 0 or 2p if p ≤ ½ and to 2p−1 or 1 if p > ½, and repeat this k times (rule (W)). With probability 1−2^{−k} we are then at (0,q) or (1,q) ∈ R, where |x| ≤ 1; use (G1). With the rest of the mass use the plan of (G1) that ignores T; its cost is m_J|x| ≤ m_J, and it contributes at most 2^{−k} to the defect. ∎
By (G2), (G1), (G3), −g_J is midpoint concave on axis-parallel lines and locally bounded, so **−g_J is biconcave**.

### 3.3 The functions V_J
Let h_J(P) = −m_J|x(P)| if P ∈ R or if T has no leaf in J, and h_J(P) = −∞ if P ∈ C and T has a leaf in J. Going up from the leaves, define V_J: ℝ²→ℝ as the smallest biconcave function with

V_J ≥ h_J, and, if J is not a leaf, V_J ≥ 𝒲_J, 𝒲_J(P) = sup{½(V_{J_+}(P_+)+V_{J_−}(P_−)): (P_+,P_−) axis-parallel, midpoint P}.

> **Lemma 8.** (i) V_J is well defined and continuous, V_J(P) ≤ −m_J|x(P)| on ℝ², with equality on R, and with equality everywhere if T has no leaf in J. (ii) 𝒲_J is finite and continuous, and the supremum is attained. (iii) g_J ≤ −V_J.

*Proof.* Induction from the leaves. (ii) For an axis-parallel pair |P_+−P_−| = |x(P_+)−x(P_−)|. As V_{J_±}(P_±) ≤ −m_{J_±}|x(P_±)|, the sum tends to −∞ as |P_+−P_−| → ∞, locally uniformly in P, while the pair P_+ = P_− = P gives a locally bounded lower bound. So the supremum is over a compact set of pairs, it is attained and continuous in P.
(i) Let 𝒢 be the set of biconcave g: ℝ²→ℝ with g ≥ h_J, g ≥ 𝒲_J. The function −m_J|x| is in 𝒢: it is concave, ≥ h_J, and ½(V_{J_+}(P_+)+V_{J_−}(P_−)) ≤ −½m_J(|x(P_+)|+|x(P_−)|) ≤ −m_J|x(P)|, because m_J = min(m_{J_+},m_{J_−}). If g ∈ 𝒢 and (p,q) ∈ C, then g(p,q) ≥ (1−p)g(0,q)+pg(1,q) ≥ −m_J, since (0,q), (1,q) ∈ R. So the infimum V_J of 𝒢 is finite and locally bounded; an infimum of biconcave functions is biconcave; so V_J ∈ 𝒢 is the smallest element and it is continuous. −m_J|x| = h_J ≤ V_J ≤ −m_J|x| on R, or everywhere if T has no leaf in J.
(iii) If g_{J_±} ≤ −V_{J_±}, then −g_J is biconcave, −g_J ≥ h_J by (G1), −g_J ≥ 𝒲_J by (G2). So −g_J ∈ 𝒢 and V_J ≤ −g_J. ∎

### 3.4 V_J is nowhere strictly concave, except at O and O′
For a symmetric matrix X let λ_max(X) be its largest eigenvalue. We say that a continuous function u has **property (N) at Z** if λ_max(X) ≥ 0 for all (a,X) ∈ J^{2,+}u(Z).

(E) *If e ≠ 0 and u(Z+se)+u(Z−se) ≥ 2u(Z) for all small s > 0, then Xe·e ≥ 0 for all (a,X) ∈ J^{2,+}u(Z); in particular u has (N) at Z.* (Add the two expansions at Z±se: 2u(Z) ≤ 2u(Z)+s²Xe·e+o(s²).)
(E′) *If u has (N) at all points of an open set U, then λ_max(X) ≥ 0 for all (a,X) ∈ J̄^{2,+}u(Z), Z ∈ U.* (λ_max is continuous.)

> **Proposition 9.** For every node J, V_J has property (N) at every point of ℝ²∖{O,O′}.

*Proof.* Induction from the leaves. If T has no leaf in J, V_J = −m_J|x| is constant on the lines x = const; use (E) with e = (1,1). Let T have a leaf in J, Z ≠ O, O′.

*Z ∈ R.* If Z is an interior point of R: if x(Z) ≠ 0, V_J is affine near Z; if x(Z) = 0, V_J = 0 on the line x = 0 near Z; use (E). If Z ∈ ∂C, Z ≠ O, O′, then Z is on one of the lines p = 0, p = 1, q = 0, q = 1, this line is contained in R, and x(Z) ≠ 0 (on ∂C, x = 0 only at O, O′). So V_J = −m_J|x| is affine on this line near Z; use (E).

*Z ∈ C.* Suppose (a,X) ∈ J^{2,+}V_J(Z) with λ_max(X) < 0. Adding a small multiple of the identity to X we find a polynomial φ of degree 2 with D²φ < 0 (negative definite, constant) and ϵ, r > 0 with B̄_r(Z) ⊂ C, φ(Z) = V_J(Z) and

V_J(Z′) ≤ φ(Z′)−ϵ|Z′−Z|² for |Z′−Z| ≤ r.  (3)

(α) *J is a leaf, or V_J(Z) > 𝒲_J(Z).* By continuity of V_J, 𝒲_J we can make r and then 0 < η < ϵr²/4 so small that V_J−η ≥ 𝒲_J on B_r(Z) (if J is not a leaf). Let g = min(V_J, φ−η) on B_r(Z) and g = V_J elsewhere. For r/2 ≤ |Z′−Z| ≤ r we have φ−η ≥ V_J+ϵr²/4−η > V_J by (3), so g = V_J there. In B_r(Z), g is a minimum of two biconcave functions. So g is locally concave on axis-parallel lines, hence biconcave. On C we have h_J = −∞, and g ≥ min(V_J,V_J−η) ≥ 𝒲_J on B_r(Z) by (3). So g is admissible in the definition of V_J, but g(Z) = V_J(Z)−η < V_J(Z). Contradiction.

(β) *J is not a leaf and V_J(Z) = 𝒲_J(Z).* Then ½(V_{J_+}(Z⁰_+)+V_{J_−}(Z⁰_−)) = V_J(Z) for an axis-parallel pair with midpoint Z; let q_+ = q_− for this pair (the case p_+ = p_− is the same with p and q exchanged). For (Z_+,Z_−) let c = ½(Z_++Z_−). If q_+ = q_− and |c−Z| ≤ r, then by V_J ≥ 𝒲_J and (3)

½V_{J_+}(Z_+)+½V_{J_−}(Z_−)−φ(c) ≤ −ϵ|c−Z|²,  (4)

and there is ρ > max|Z⁰_±| such that the left side of (4) is ≤ −1 if moreover max|Z_±| ≥ ρ (see the proof of Lemma 8 (ii)). Let 0 < η ≤ 1 with 2ηρ² < min(1,ϵr²), and

Θ(Z_+,Z_−) = ½V_{J_+}(Z_+)+½V_{J_−}(Z_−)−φ(c)+η(|Z_+|²+|Z_−|²).

On the compact set 𝒦 = {q_+ = q_−, |c−Z| ≤ r, |Z_±| ≤ ρ} we have max Θ ≥ Θ(Z⁰_+,Z⁰_−) ≥ 0. At a maximum point |Z_±| < ρ (otherwise Θ ≤ −1+2ηρ² < 0) and |c−Z|² ≤ 2ηρ²/ϵ < r². Moreover c ∈ C, so q_+ = q_− ∈ (0,1) and Z_± ∉ {O,O′}. For δ > 0 let (Z^δ_+,Z^δ_−) be a maximum point of Θ−(q_+−q_−)²/(2δ) on 𝒦′ = {|c−Z| ≤ r, |Z_±| ≤ ρ}. As δ → 0 its limit points are maximum points of Θ on 𝒦 (the penalized maximum is ≥ max_𝒦Θ, so (q_+−q_−)² = O(δ), and Θ is continuous). Hence for small δ it is an interior point of 𝒦′ and Z^δ_± ∉ {O,O′}. Apply (TS) with k = 2, u_1 = ½V_{J_+}, u_2 = ½V_{J_−} and

Φ(Z_+,Z_−) = φ(c)−η(|Z_+|²+|Z_−|²)+(q_+−q_−)²/(2δ).

By the induction hypothesis and (E′) the matrices X_1, X_2 have λ_max ≥ 0; let d_± ≠ 0 with X_1d_+·d_+ ≥ 0, X_2d_−·d_− ≥ 0. Choose (α,β) ≠ (0,0) such that ζ = (ζ_+,ζ_−) = (αd_+,βd_−) has equal second components of ζ_+ and ζ_−. Then ζ ≠ 0, and with v = ½(ζ_++ζ_−) and D = D²φ

Aζ·ζ = Dv·v−2η|ζ|² ≤ −2η|ζ|², Aζ = (½Dv,½Dv)−2ηζ, so |Aζ|² ≤ c_0|ζ|² with c_0 independent of κ (and δ).

Therefore 0 ≤ X_1ζ_+·ζ_++X_2ζ_−·ζ_− ≤ Aζ·ζ+κ|Aζ|² ≤ (−2η+κc_0)|ζ|² < 0 for small κ. Contradiction. ∎

### 3.5 Steps with |ε| ≤ 1 do not help
> **Proposition 10.** Let J be a node, not a leaf, P = ½(P_++P_−), Δ = P_+−P_−, Δp·Δq ≤ 0. Then ½(V_{J_+}(P_+)+V_{J_−}(P_−)) ≤ V_J(P).

*Proof.* Let F(P_+,P_−) = ½(V_{J_+}(P_+)+V_{J_−}(P_−))−V_J(P), and suppose D_0 = sup F > 0 over all pairs with Δp·Δq ≤ 0. We know F ≤ 0 if ΔpΔq = 0 (V_J ≥ 𝒲_J), and if P ∈ R (Lemma 8 (i) and m_J ≤ m_{J_±}). If P ∈ C, then F ≤ −½m_J(|x(P_+)|+|x(P_−)|)−min_{C̄}V_J, and ΔpΔq ≤ 0 implies |Δp|+|Δq| = |x(P_+)−x(P_−)|. So there is ρ ≥ 2 with F ≤ −1 if P ∈ C and max|P_±| ≥ ρ. Let 0 < η ≤ 1 with 2ηρ² < ½min(1,D_0), F_η = F+η(|P_+|²+|P_−|²), 𝒦 = {ΔpΔq ≤ 0, |P_±| ≤ ρ}. Then max_𝒦F_η ≥ D_0 (pairs with F > 0 have P ∈ C and |P_±| < ρ), and at every maximum point F ≥ D_0−2ηρ² > 0; hence P ∈ C, ΔpΔq < 0, |P_±| < ρ, and P_± ∉ {O,O′} by (2). So the compact set 𝕄 of these maximum points is contained in the open set of pairs with these four properties.

For δ > 0 let (P^δ_+,P^δ_−,P^δ) maximize

½V_{J_+}(P_+)+½V_{J_−}(P_−)−V_J(P)+η(|P_+|²+|P_−|²)−(1/2δ)|P−½(P_++P_−)|²

over (P_+,P_−) ∈ 𝒦, |P| ≤ ρ. As in the proof of Proposition 9, as δ → 0 the limit points are (P_+,P_−,½(P_++P_−)) with (P_+,P_−) ∈ 𝕄, and there ½(P_++P_−) ∈ C has norm < √2 < ρ. So for small δ this is a local maximum in ℝ⁶ and P^δ_± ∉ {O,O′}. Apply (TS) with k = 3, u_1 = ½V_{J_+}, u_2 = ½V_{J_−}, u_3 = −V_J and Φ = (1/2δ)|P−½(P_++P_−)|²−η(|P_+|²+|P_−|²).

* By Proposition 9 and (E′) there are d_± ≠ 0 with X_1d_+·d_+ ≥ 0, X_2d_−·d_− ≥ 0.
* X_3e·e ≥ 0 for e = (1,0): −V_J is convex in p, so (E) with this e applies to −V_J at every point and gives Xe·e ≥ 0 for all (a,X) ∈ J^{2,+}(−V_J); this passes to the limits in J̄^{2,+}.

Choose (α,β) ≠ (0,0) such that the second component of v = ½(αd_++βd_−) is 0 (**one linear equation for two unknowns**), and put ξ = (αd_+,βd_−,v). The quadratic form of |P−½(P_++P_−)|² vanishes on ξ, so with ζ = (αd_+,βd_−) ≠ 0: Aξ = −2η(ζ,0), Aξ·ξ = −2η|ζ|², |Aξ|² = 4η²|ζ|². Therefore

0 ≤ α²X_1d_+·d_++β²X_2d_−·d_−+X_3v·v ≤ Aξ·ξ+κ|Aξ|² = (−2η+4κη²)|ζ|² < 0 if κ < 1/(2η).

Contradiction. So D_0 ≤ 0. ∎

### 3.6 Proof of Theorem 5
Let φ be constant on the leaves (increase N). For a node J let y_J be the value on J of y_0+Σ_{J′⊋J}ε_{J′}(φ,h_{J′})h_{J′}, x_J = ⟨φ⟩_J, P_J ↔ (x_J,y_J). By 3.1, P_J = ½(P_{J_+}+P_{J_−}) with ΔpΔq ≤ 0. By Proposition 10 and induction V_I(P_I) ≥ 2^{−N}Σ_{leaves n}V_n(P_n). If n ∈ T, then |y_n| ≥ 1, so P_n ∈ R; if n ∉ T, no leaf of T is in n. In both cases V_n(P_n) = −w_n|x_n| by Lemma 8 (i). So V_I(P_I) ≥ −⟨|φ|w⟩_I, and by Lemma 8 (iii) **g_I(P_I) ≤ ⟨|φ|w⟩_I**. By the definition of g_I there is, for δ′ = δ/(1+|I|max w), a ±plan at I from P_I (on L = I after an affine change of variable) with cost ≤ ⟨|φ|w⟩_I+δ′ and defect ≤ δ′. This gives (a), (b), and (c): the terminal intervals with label in T have w̃-measure w{|ψ| ≥ 1}, and those of them with |ψ̃| < 1 have w̃-measure ≤ δ′|I|max w ≤ δ. ∎

### 3.7 Proof of Theorems 6 and 7
C^{(2)}_{{−1,1}} ≤ C^{(2)}_{[−1,1]} < ∞ (Lerner–Ombrosi–Pérez; also Corollary 2 in `targets/weak-type-supersolution/constructor_A.md`).

*Step functions, λ = 1:* Theorem 5 with y_0 = 0 and (1) for (w̃,φ̃,ε̃) give w{|T_ε^Iφ| ≥ 1} ≤ C^{(2)}_{{−1,1}}(Q)(∫_I|φ|w+δ|I|)+δ; δ → 0.
*General φ, w:* let φ_n = E_nφ, w_n = E_nw be the averages over generation n. Then [w_n]_{A_1(I)} ≤ Q; |φ_n|w_n ≤ ⟨|φ|⟩_JQ ess inf_J w ≤ QE_n(|φ|w), which is uniformly integrable, so ∫_I|φ_n|w_n → ∫_I|φ|w; T_ε^Iφ_n is the partial sum of T_ε^Iφ, constant on intervals of generation n, and converges a.e. to it (Burkholder; φ ∈ L¹(I) since w ≥ ⟨w⟩_I/Q). By Fatou w{|T_ε^Iφ| ≥ λ} ≤ liminf_n w_n{|T_ε^Iφ_n| ≥ λ−δ} ≤ C^{(2)}_{{−1,1}}(Q)(λ−δ)^{−1}∫_I|φ|w; δ → 0. So C^{(2)}_{[−1,1]}(Q) ≤ C^{(2)}_{{−1,1}}(Q).
*The line:* C^{(2),ℝ}_𝓔(Q) = C^{(2)}_𝓔(Q) for both 𝓔. "≥": for I = [0,|I|), w, φ, ε as in (1) extend w periodically and φ by 0; then [w]_{A_1} ≤ Q on ℝ, and with the sign +1 for the first dyadic ancestor of I and −1 for all others the ancestors contribute ⟨φ⟩_I(½−Σ_{k≥2}2^{−k}) = 0 on I, so T_εφ = T_ε^Iφ on I. "≤": on I_N = [0,2^N), T_εφ = T_ε^{I_N}φ+r_N with constants r_N → 0, because |⟨φ⟩_{I_k}| ≤ Q∫|φ|w/w(I_k) and w(I_k) ≥ (1−1/(2Q))^{−1}w(I_{k−1}); apply (1) on I_N with λ−|r_N| and let N → ∞; the same on (−∞,0). (Details: `constructor_A.md`, §3.5.) The quasi-norms with > λ and ≥ λ agree. ∎

*Theorem 7:* the argument of Theorem 3 in `constructor_A.md` (§3.6) applies word for word: 𝐁^{(2)}_{{−1,1}} is concave, hence continuous, in x_3 > |x_1|x_5; Theorem 5 gives, for a triple that is admissible for |ε_J| ≤ 1, a triple with signs with the data x_1, x_2, x_4, x_5, x_3′ ≤ x_3+δ and level set smaller by at most δ; a function A(1_{E_+}−1_{E_−}) on a small terminal interval E raises x_3′ to x_3+δ. ∎

## 4. Remarks

1. *Why the corners matter.* At O = (φ,ψ) = (0,1) the functions V_J are strictly concave in every direction (cost 0, target just reached). By (2) an |ε| ≤ 1 step ending there starts in R, where nothing can be improved. If one *prescribes* disjoint sets T^±, on which ψ ≥ 1 resp. ψ ≤ −1 is required, this last point fails, and then ±1 and |ε| ≤ 1 have different costs (numerically). So the argument uses exactly what is true.
2. *Why the unweighted formula had hidden this.* For w ≡ 1, −V = p+q−2pq (T everything), and Proposition 10 is the inequality Δp·Δq ≤ 0 itself.
3. The proof does not use A_1; as in the first part it works for pairs of weights (cost ⟨|φ|v⟩, level set measured by w) and for all classes of dyadic weights defined by conditions on the law of (w,v) on single dyadic intervals.

## 5. What this means for the sheet
N026 is answered in both readings: one-sided level sets (definition of the source; `constructor_A.md`) and the quasi-norm of L^{1,∞}(w) used in the sheet (this file): **C_{[−1,1]}(Q) = C_±(Q) for every Q ≥ 1.** Nothing of the item "What remains" of the sheet is left.

## 6. Literature
Searches as in `constructor_A.md`, §5: no statement about equality with weights was found. **Verdict: NEW AS FAR AS WE CAN TELL.** For w ≡ 1 the one-sided case is Corollary 2.7 of arXiv:1612.03958; the exact two-sided unweighted function is due to Osękowski (Math. Scand. 115 (2014), as quoted in Remark 2.5 there). Functions with λ_max(D²u) ≥ 0 in the viscosity sense are the "subaffine" functions of Harvey and Lawson; the theorem on sums is due to Crandall–Ishii (after Jensen and Ishii). The use of such a non-concavity property to compare ±1 transforms with differential subordination is, as far as we know, new.

## 7. Where an auditor should attack
1. **Proposition 9, case (β)**: the penalization, that the maximum points are interior and avoid O, O′, and the choice of (α,β) (equal second components, since the pair must stay on a line q = const).
2. **Proposition 9, case (α)**: g is biconcave and still admissible (h_J = −∞ on C because T has a leaf in J).
3. **Proposition 10**: F ≤ 0 for P ∈ R and for ΔpΔq = 0; compactness; the dimension count; X_3e·e ≥ 0.
4. Lemma 8 (i): lower bound −m_J on C and that V_J = −m_J|x| on all of R, also for y ≤ −1.
5. (TS) is applied to continuous functions on ℝ² with Φ a polynomial.

## 8. Proposed text for the sheet (LaTeX; replaces the text proposed in the first part)

```latex
\textbf{Our progress:} solved. $C_{[-1,1]}(Q)=C_\pm(Q)$ for every $Q\ge1$.

\begin{theorem*}
For every $Q\ge1$,
\[
\sup_{[w]_{A_1}\le Q}\ \sup_{|\varepsilon_J|\le1}\|T_\varepsilon\|_{L^1(w)\to L^{1,\infty}(w)}
=\sup_{[w]_{A_1}\le Q}\ \sup_{\varepsilon_J=\pm1}\|T_\varepsilon\|_{L^1(w)\to L^{1,\infty}(w)} .
\]
The same holds for the one-sided level sets $\{T_\varepsilon\varphi\ge\lambda\}$ of \cite{NRVV18}, (1.1), and for the corresponding
Bellman functions.
\end{theorem*}
\begin{proof}[Proof in brief]
Let $p=(1-\psi-\varphi)/2$, $q=(1-\psi+\varphi)/2$; $\pm1$ steps move one of $p,q$, steps with $|\varepsilon|\le1$ have
$\Delta p\,\Delta q\le0$; $|\psi|<1-|\varphi|$ is the square $(0,1)^2$. Fix a finite tree for $w$ and the set $T$ of leaves with $|\psi|\ge1$, and allow extra
steps in which $\langle w\rangle$ does not change (they do not change $[w]_{A_1}$). Let $-V_J(p,q)$ be the least value of $\langle|\varphi|w\rangle_J$ for
$\pm1$ strategies started at $(p,q)$ that reach $|\psi|\ge1$ on $T\cap J$ (up to small sets). Outside the square $V_J=-\min_Jw\,|\varphi|$.
\emph{Claim: $V_J$ is nowhere strictly concave except at $(0,0)$ and $(1,1)$}: at every other point every second-order superjet has an
eigenvalue $\ge0$; this passes from $J_\pm$ to $J$ because $V_J$ is the smallest separately concave function above the splits
$\frac12(V_{J_+}(P_+)+V_{J_-}(P_-))$. Suppose that a step with $\Delta p\,\Delta q<0$ gives more than $V_J(P)$; take the best one. There are directions $d_\pm$
in which $V_{J_\pm}$ is not strictly concave at $P_\pm$, and $(\alpha,\beta)\ne0$ such that $\alpha d_++\beta d_-$ is parallel to the $p$-axis, along which $V_J$ is concave;
moving $P_+$ by $\alpha d_+$ and $P_-$ by $\beta d_-$ contradicts maximality. (Rigorously: theorem on sums \cite{CIL}, after adding
$\eta(|P_+|^2+|P_-|^2)$.) The points $(0,0),(1,1)$ cannot be endpoints of such a step from inside the square. For one-sided level sets there
is a shorter proof by homogeneity.
\end{proof}

\bibitem{CIL} M.~G. Crandall, H.~Ishii and P.-L. Lions, \emph{User's guide to viscosity solutions of second order partial differential
equations}, Bull.\ Amer.\ Math.\ Soc.\ (N.S.) \textbf{27} (1992), no.~1, 1--67; arXiv:math/9207212.
```

---

## Errata after the audit (22 December 2026)

Required by `audit_hostile_A.md` (F3, F4) and by `blind_reconstruction_A_twosided.md`. No change in the mathematics.

* **E1.** Theorem 7 defines 𝐁^{(2)} by step functions φ, w; for general A_1 weights see E3 in `constructor_A.md`.
* **E2.** §6: for w ≡ 1 the equality of the two constants for {|T_εφ| ≥ λ} is classical, both are 2 (Burkholder, Ann. Probab. 12 (1984), Theorem 1.3 and §8). The coordinates p, q are those of his zigzag martingales (§3 there).
* **E3.** Theorem 5(a): "for every J there is J′" gives only [w̃]_{A_1(I)} ≤ [w]_{A_1(I)}. Equality holds because every node J′ also occurs for some J.
* **E4.** The theorem on sums (black box of §§3.4, 3.5) is not needed: `blind_reconstruction_A_twosided.md`, Sections 4 and 5, has an elementary proof based on the same non-concavity property.
