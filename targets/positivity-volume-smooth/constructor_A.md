Curated by Paata Ivanisvili

# N084(b), smooth metrics, Part I: existence of stratified profiles (uniform version, all n ≥ 3)

Constructor A. Started 14:04 PT, Tuesday 29 December 2026. Skeleton 14:20 PT, first complete version 14:41 PT, second reading finished 14:48 PT.

## 0. Status

**PROVED (Part I, uniform version, all n ≥ 3).** Theorem 1: for every small τ there is a stratified profile of fineness τ in which the volume outside the islands is ≤ Cτ^c; all constants are independent of τ, only the margin in condition (J) is a power of τ (one interface change, Section 1). The finite version (Corollary 2) is a special case; there is no separate proof for n = 3. The proof is self-contained and elementary (Sections 4–11); no numerical step, no quoted theorem. *Not claimed:* anything about eigenfunctions (this is Part II), explicit values of the exponent, a margin independent of τ.

## 1. Interface changes (for Constructor B)

I use Definition 1.1 of `constructor_B.md` (S1)–(S4). Changes:

1. **(S3), condition (J): the margin is ≥ τ·A/ρ(y) instead of c₀A/ρ(y)** with c₀ independent of τ. All other constants (the C_j, and c₀ in (S4)) are independent of τ. In the finite version nothing changes.
2. **(S4), punctured balls:** I prove J_φ(y) ≥ c₀A_k and c₀A_k|y−p_k| ≤ |∇φ(y)| ≤ C₁A_k|y−p_k| on B_k∖{p_k}, that is, (J) with margin ≥ c₀|∇φ(y)|/(C₁|y−p_k|). (With ρ(y) = c₀|y−p_k| the margin "c₀A/ρ(y)" of Definition 1.1 would be A/|y−p_k|, without a small factor; please use two different constants there.)

Why 1 cannot be avoided: at a concave ridge between two cells the positive second derivative is the old one and the new negative one is larger; their ratio gets worse in every generation on a small set (also in the brief: κ → cκ²). *Heuristic remark (not used):* if the ratio were bounded below uniformly in τ, φ would be a strict subsolution of a uniformly elliptic equation a_ijφ_ij > 0 with ellipticity independent of τ. Inside an island of diameter d, at whose boundary |∇φ| ≈ A, one can put a function w with a_ijw_ij ≥ cA/d and w = φ, |∇w| ≤ ½|∇φ| on the boundary, and the new function is still a subsolution. By the estimates of Krylov and Safonov the oscillation of a subsolution with a_ijφ_ij ≥ N on a set E is ≥ c(|E|)N. So islands with d ≪ A would fill only a small part of the volume. Hence a power of τ in the volume needs a margin that is allowed to tend to 0. For Part II only powers matter: every loss is a fixed power of τ, and H ≥ τ^{−C}.

What B can use in addition: φ is C^∞ on G = G₀ = {r₀/2<|y′|<2, |y″|<2} (also inside the islands); ρ has Lipschitz constant 1/10; all ρ_k are equal to one number ρ_*; the exponent c_V depends only on n.

*Dictionary.* Theorem 1 below gives Definition 1.1 with G = G₀, ρ_k = ρ_*: (S1), (S2) are statements 1 and 2, (S3) is statement 4, (S4) is statement 3. For the last part of (S4) note that the bounds of statement 3 hold on the larger ball B(p_k,2ρ_*) (see 11.2); so for y ∈ B_k∖{p_k} and ρ(y) = ½|y−p_k| the bounds |D^jφ| ≤ C|∇φ(y)|ρ(y)^{1−j} hold on B(y,ρ(y)).

## 2. The construction in brief

A cube Q (side ℓ, centre x_Q, A_Q = |∇φ(x_Q)|, e_Q = ∇φ(x_Q)/A_Q) is *of type G(s)* if |D²φ| ≤ sA_Q/ℓ on Q and D²φ(e_Q,e_Q)+D²φ(ξ,ξ) ≥ s^{3/2}A_Q/ℓ on Q for one unit vector ξ ⊥ e_Q; it is *normal, N(s,δ)*, if D²φ = s(A_Q/ℓ)(ξ⊗ξ+O(δ)) on Q.
1. *Corrugation (Lemma R).* On a cube of type G(s) add A_Qℓ·χ·s^{7/4}g(x·e₂/s^{3/4}) (in units of ℓ), where e₂ ⊥ e_Q, ξ (here n ≥ 3 is used), g is periodic and g″ = 1 except near the integers. Most of the cube is now covered by normal cubes; they are of type G(s^{4/5}). The ridges and the cut-off zone, a fraction ≤ Cs^{1/10}, are divided into cubes of type G(s³). There are no islands in this step, and the corrugation does not depend on other variables than x·e₂ (apart from the cut-off).
2. *Island (Lemma I).* On a normal cube φ is replaced by F(φ, x₂,…,x_n), F(y) = y₁+μ(y″)ψ(y₁,y₂) with an explicit potential ψ. F has exactly two critical points, a minimum and a saddle of index 1; the sublevel set around the minimum is the island. The new function satisfies λ_max(D²)+λ_min(D²) > 0 everywhere, and this implies (J) for every direction ν; so there is nothing to check at the tips of the island or at the saddle. No ridges are needed: the cut-off of ψ is paid by the second derivative of φ in the direction ξ.
3. *Whitney cubes (Lemma W)* around the island and the saddle, of type G(t) with t ≥ c(side)^{2/3}.
4. *Potential.* Σ|Q|s_Q^{−ε}ℓ_Q^{−ε′} is multiplied by a factor ≤ θ < 1 in every generation. After c·log(1/τ) generations the volume outside the islands is ≤ Cτ^c. Cubes with s_Q < τ^{1/20} or ℓ_Q < τ^{1/4} are not touched any more; the potential controls their volume.

## 3. Claims

**Notation.** n ≥ 3; y = (y′,y″) ∈ ℝ²×ℝ^{n−2}; 0 < ε₁ < 1; 0 < r₀ ≤ 1/8; Q₀ = {r₀<|y′|<1, |y″|<1}, G₀ = {r₀/2<|y′|<2, |y″|<2}. For φ of class C² near y with ∇φ(y) ≠ 0 put ν = ∇φ(y)/|∇φ(y)| and J_φ(y) = max{D²φ(y)(ν,ν)+D²φ(y)(v,v) : |v| = 1, v ⊥ ν}. B(y,r) is the open ball, |E| the volume of E.

**Theorem 1.** For n, ε₁, r₀ as above there are constants τ_*, c₀, c_V ∈ (0,1), C_V ≥ 1 and C_j ≥ 1 (j = 1,2,…), depending only on n, ε₁, r₀ (C_j also on j; c_V only on n), such that for every τ ∈ (0,τ_*] there are: a real function φ ∈ C^∞(G₀); finitely many pairwise disjoint compact sets I_i ⊂ Q₀ and numbers ℓ_i; finitely many points p_k ∈ Q₀ and a radius ρ_* ∈ [τ,1]; with the following properties. Put Ω = Q₀∖⋃I_i, B_k = B(p_k,ρ_*).
1. φ = |y′|^{ε₁} on G₀∖Q₀ and in a neighbourhood of ∂Q₀.
2. Each I_i has diameter ≤ r₀ and smooth boundary and is the closure of its interior; φ = ℓ_i and ∇φ ≠ 0 on ∂I_i, φ < ℓ_i in the interior of I_i, φ > ℓ_i at the points of Ω near ∂I_i. The balls B_k are pairwise disjoint and contained in Ω.
3. The points p_k are the only critical points of φ in the closure of Ω. The eigenvalues of D²φ(p_k) are one negative number −a₂ and n−1 positive numbers; if A_k denotes the largest one, all of them have absolute value ≥ c₀A_k, A_k−a₂ ≥ c₀A_k, and τ ≤ A_k ≤ 1/τ. On B_k: |D^jφ| ≤ C_jA_kρ_*^{2−j} for j ≥ 2, c₀A_k|y−p_k| ≤ |∇φ(y)| ≤ C₁A_k|y−p_k|, and J_φ(y) ≥ c₀A_k for y ≠ p_k.
4. There is a function ρ with values in [τ,1] and Lipschitz constant ≤ 1/10 on the closure of Ω minus ⋃B_k such that for every y in this set, with A = |∇φ(y)|: τ ≤ A ≤ 1/τ; B(y,ρ(y)) ⊂ G₀; |D^jφ| ≤ C_jAρ(y)^{1−j} on B(y,ρ(y)) for all j ≥ 1; J_φ(y) ≥ τA/ρ(y).
5. |Ω| ≤ C_Vτ^{c_V}.

**Corollary 2 (finite version).** For every ε > 0 there is a function φ as in Theorem 1, 1–4, for some τ = τ(ε) > 0, obtained from |y′|^{ε₁} by finitely many modifications in cubes, with |Ω| < ε.

**Claim ledger.** Theorem 1, Corollary 2: [proved]. Lemmas R, I, W, 0, P, D (Sections 5–10): [proved]. Remark in Section 1 (a uniform margin is not compatible with a power of τ): [heuristic, not used]. Numerical checks in `code_A/` (inequality (6.3) for n = 3 on random points; inequality (5.2) with 220 digits: min J/s^{3/2} = 0.85 for s = 10^{−60}, 0.9985 for s = 10^{−100}, negative for s = 10^{−40}, so s_* is very small; the explicit function F for n = 3; the elementary inequality in Case 1 of Lemma P for sample constants): [numerical, not used].

## 4. Conventions, two facts about (J), types of cubes

**4.1 Conventions.** Matrices are symmetric, |H| is the operator norm, λ_max(H), λ_min(H) the extreme eigenvalues, H(u,v) = u·Hv, (u⊗v)w = u(v·w). Cubes are closed dyadic cubes 2^{−j}(m+[0,1]^n), j ≥ 0, m ∈ ℤ^n; ℓ_Q is the side, x_Q the centre; a *subcube* of Q is a dyadic cube contained in Q. C, C_k ≥ 1 are constants that depend only on n (and k) and on auxiliary functions that are fixed once and for all; they may change from line to line. "s is small" means s ≤ c(n).

**4.2 Fact 1 (the strong condition).** *Let λ_max(H)+λ_min(H) ≥ β. Then for every unit vector ν there is a unit vector v ⊥ ν with H(ν,ν)+H(v,v) ≥ β.*
Proof. Let z be a unit eigenvector for λ_max. If ν = ±z, every v ⊥ ν is good. Otherwise let P be the plane spanned by ν and z, and v ∈ P, v ⊥ ν, z′ ∈ P, z′ ⊥ z unit vectors. The trace of H on P is H(ν,ν)+H(v,v) = H(z,z)+H(z′,z′) ≥ λ_max+λ_min. ∎
So if λ_max+λ_min ≥ β holds for D²φ(y), then J_φ(y) ≥ β whatever the direction of ∇φ(y) is. The function λ_max+λ_min is Lipschitz with constant 2 in H.

**4.3 Fact 2 (one good direction and a ridge direction).** *Let e₁, e₂, ξ be orthonormal, H = B e₂⊗e₂+R, ν a unit vector, |ν−e₁| ≤ z ≤ 1/4, and let v be the normalized projection of ξ to ν^⊥. Then*
 H(ν,ν)+H(v,v) ≥ R(e₁,e₁)+R(ξ,ξ) − 6z|R| − 3B⁻z², B⁻ = max(−B,0).  (4.1)
Proof. b := ξ·ν = ξ·(ν−e₁), |b| ≤ z, v = (ξ−bν)/(1−b²)^{1/2}. |v−ξ|² = 2−2(1−b²)^{1/2} ≤ 2b²·(1/(1+(1−b²)^{1/2})) ≤ 1.1b², so |v−ξ| ≤ 1.1z. Hence |R(ν,ν)−R(e₁,e₁)| ≤ 2z|R| and |R(v,v)−R(ξ,ξ)| ≤ 2.2z|R|. Moreover |ν·e₂| ≤ z and |v·e₂| = |b||ν·e₂|/(1−b²)^{1/2} ≤ 1.1z², so B((ν·e₂)²+(v·e₂)²) ≥ −3B⁻z². ∎
We also use: |a/|a|−e| ≤ 2|a−e| for a ≠ 0 and a unit vector e.  (4.2)

**4.4 Types.** Let φ be C^∞ in a neighbourhood of the cube Q, A_Q := |∇φ(x_Q)| > 0, e_Q := ∇φ(x_Q)/A_Q. The *normalized function* is
 φ_Q(z) = (φ(x_Q+ℓ_Qz)−φ(x_Q))/(A_Qℓ_Q), z ∈ U := [−½,½]^n; φ_Q(0) = 0, ∇φ_Q(0) = e_Q, D²φ_Q = (ℓ_Q/A_Q)D²φ.
- Q is **of type G(s)** (for φ), 0 < s ≤ 1, if |D²φ_Q| ≤ s on U and there is a unit vector ξ ⊥ e_Q with D²φ_Q(z)(e_Q,e_Q)+D²φ_Q(z)(ξ,ξ) ≥ s^{3/2} for all z ∈ U.
- Q is **of type N(s,δ)** if |D²φ_Q(z)−sξ⊗ξ| ≤ δs for all z ∈ U, for one unit vector ξ ⊥ e_Q.

The vector ξ is the same for all points of Q. On a cube of type G(s): |∇φ_Q−e_Q| ≤ √n s/2 on U, so
 (1−√n s)A_Q ≤ |∇φ| ≤ (1+√n s)A_Q on Q,  (4.3)
and, if s ≤ 1/(144n), by (4.2) and (4.1) with B = 0, z = √n s, |R| ≤ s:
 J_φ ≥ ½s^{3/2}A_Q/ℓ_Q on Q.  (4.4)

## 5. The corrugation

**Fixed functions.** ϑ ∈ C_c^∞((−1,1)), ϑ ≥ 0, ∫ϑ = 1. For 0 < σ ≤ 1/4 let G_σ(t) = 1−Σ_{k∈ℤ}σ^{−1}ϑ((t−k)/σ), a 1-periodic function with mean value 0, and let g = g_σ be the 1-periodic function with g″ = G_σ and mean value 0. Then
 g″ = 1 if dist(t,ℤ) ≥ σ; g″ ≥ −C/σ; |g|, |g′| ≤ 1; |g^{(k)}| ≤ C_kσ^{1−k} for k ≥ 2.  (5.1)
(∫_0^1|G_σ| ≤ 2 and g′ has mean value 0, so |g′| ≤ sup g′−inf g′ ≤ 1; in the same way |g| ≤ 1.) Let χ_σ ∈ C_c^∞(int U), 0 ≤ χ_σ ≤ 1, χ_σ = 1 on (1−σ)U, χ_σ = 0 outside (1−σ/2)U, |D^kχ_σ| ≤ C_kσ^{−k}.

**Lemma R.** *There is s_* = s_*(n) ∈ (0,1/(144n)] such that the following holds. Let 0 < s ≤ s_*, let q_c = q_c(s) and q_r = q_r(s) be the largest powers of 2 (with integer exponents) with q_c ≤ s^{9/10}, q_r ≤ s^{29/10}. Let Q be of type G(s) for φ. Then there is p ∈ C_c^∞(int Q) such that φ′ = φ+p has the following properties.*
- (R1) |∇φ′/A_Q−e_Q| ≤ Cs ≤ ½ on Q.
- (R2) |D^kp| ≤ C_kA_Q(q_cℓ_Q)^{1−k} on Q for all k ≥ 1.
- (R3) *Among the q_c^{−n} subcubes of Q of side q_cℓ_Q there are some, called* cells, *which are of type N(s^{1/4}q_c, Cs^{3/4}) and of type G(s^{4/5}) for φ′. The other ones have total volume ≤ Cs^{1/10}|Q|.*
- (R4) *Every subcube of side q_rℓ_Q is of type G(s³) for φ′.*

Proof. Normalize: Q = U, x_Q = 0, ℓ_Q = A_Q = 1; e₁ = e_Q, ξ from the definition of the type. Since n ≥ 3, there is a unit vector e₂ ⊥ e₁, ξ. Put
 σ = s^{1/10}, w = s^{3/4}, P(x) = s^{7/4}g_σ(x·e₂/w), p = χ_σP.
By (5.1): |P| ≤ s^{7/4}, ∇P = s g′e₂, D²P = s^{1/4}g″e₂⊗e₂.

*(R2).* |D^kP| ≤ C_ks^{7/4}(σw)^{−k}, |D^kχ_σ| ≤ C_kσ^{−k} ≤ C_k(σw)^{−k} and σw = s^{17/20}, so |D^kp| ≤ C_ks^{7/4}s^{−17k/20} = C_ks^{9/10}(s^{17/20})^{1−k} ≤ C_kq_c^{1−k} for k ≥ 1, as q_c ≤ s^{9/10} ≤ s^{17/20}.

*(R1).* |∇p| ≤ s+Cs^{7/4−1/10} ≤ 2s for small s, and |∇φ−e₁| ≤ √n s/2.

*The main inequality.* D²φ′ = B e₂⊗e₂+R with B = χ_σs^{1/4}g″ and
 R = D²φ+(∇χ_σ⊗∇P+∇P⊗∇χ_σ)+P D²χ_σ, |R| ≤ s+Cs^{9/10}+Cs^{7/4−1/5} ≤ Cs^{9/10}, B⁻ ≤ Cs^{1/4−1/10} = Cs^{3/20}.
Since ∇P is parallel to e₂ ⊥ e₁, ξ, the bracket vanishes on (e₁,e₁) and on (ξ,ξ). Hence
 R(e₁,e₁)+R(ξ,ξ) ≥ s^{3/2}−Cs^{31/20} at every point of U.
Let e′ be any unit vector with |e′−e₁| ≤ C₁s =: z (C₁ = 2·(constant in (R1))) and ξ′ the normalized projection of ξ to e′^⊥. By (4.1)
 D²φ′(x)(e′,e′)+D²φ′(x)(ξ′,ξ′) ≥ s^{3/2}−Cs^{31/20}−Cs^{19/10}−Cs^{43/20} ≥ ½s^{3/2} for all x ∈ U,  (5.2)
if s is small. (The four exponents: 3/2 < 31/20 < 19/10 < 43/20.) By (R1) and (4.2) this applies to e′ = e_{Q′} for every subcube Q′ (e_{Q′} taken for φ′).

*(R4).* Let Q′ have side q_r, A′ = |∇φ′(x_{Q′})| ∈ [½,2]. |D²φ′| ≤ |B|+|R| ≤ Cs^{3/20} ≤ ½s^{1/10} ≤ s³A′/q_r, as q_r ≤ s^{29/10}. And (5.2) gives ½s^{3/2} ≥ 4s^{8/5} ≥ s^{9/2}A′/q_r, since q_r > ½s^{29/10}. These are the two conditions of type G(s³) for Q′.

*(R3).* Call a subcube Q′ of side q_c a cell if Q′ ⊂ (1−σ)U and dist(x·e₂/w,ℤ) ≥ σ for all x ∈ Q′. In a cell χ_σ = 1 and g″ = 1, so D²φ′ = s^{1/4}e₂⊗e₂+D²φ, |D²φ| ≤ s. Let e′ = e_{Q′}, A′ = |∇φ′(x_{Q′})|, ξ′ the normalized projection of e₂ to e′^⊥; |A′−1| ≤ Cs, |ξ′−e₂| ≤ Cs. The normalized Hessian on Q′ is (q_c/A′)D²φ′ = q_cs^{1/4}(ξ′⊗ξ′+E), |E| ≤ Cs+Cs^{3/4} ≤ Cs^{3/4}: type N(s^{1/4}q_c, Cs^{3/4}). With s₁ = s^{1/4}q_c ∈ (½s^{23/20}, s^{23/20}] and δ = Cs^{3/4} ≤ 1/8 it follows that |(q_c/A′)D²φ′| ≤ 2s₁ ≤ 2s^{23/20} ≤ s^{4/5} and the sum over e′, ξ′ is ≥ s₁(1−2δ) ≥ ¼s^{23/20} ≥ s^{6/5} for small s: type G(s^{4/5}).
If a subcube Q′ of side q_c is not a cell, it contains a point at distance ≤ Cσ from ∂U or a point x with dist(x·e₂/w,ℤ) ≤ σ. As √n q_c/w ≤ √n s^{3/20} ≤ √n σ, Q′ is contained in {x ∈ U: dist(x,∂U) ≤ Cσ} ∪ {x ∈ U: dist(x·e₂/w,ℤ) ≤ (1+√n)σ}. The second set consists of at most C/w slabs of width ≤ Cσw. So the volume is ≤ Cσ. ∎

*Remark.* The slopes of the corrugation are ≤ s, so a ridge costs only the square of s times the large negative second derivative −Cs^{3/20}, that is s^{43/20}, and the old margin s^{3/2} pays for it. In the cells the second derivative s^{1/4}e₂⊗e₂ dominates the old Hessian.

## 6. One island in a normal cube

**Fixed functions.** χ₀ ∈ C^∞(ℝ), 0 ≤ χ₀ ≤ 1, χ₀ = 1 on (−∞,1], χ₀ = 0 on [2,∞). On ℝ^{n−2}: μ(y″) = exp(1−1/(1−64|y″|²)) for |y″| < 1/8, μ = 0 otherwise. Then μ ∈ C_c^∞, 0 ≤ μ ≤ 1 = μ(0), ∇μ ≠ 0 for 0 < |y″| < 1/8, D²μ(0) = −128·Id, |D²μ| ≤ C, and |∇μ| ≤ Cμ^{1/2} (true for every nonnegative function with bounded second derivatives). For 0 < ε₂ ≤ 1/2 let
 k(t) = 2χ₀(t)((t²+ε₂²)^{1/4}−1), κ(t) = (t²+ε₂²)^{−3/4}.
For 0 ≤ t ≤ 1: k′ = tκ, k″ = κ·(ε₂²−t²/2)/(t²+ε₂²) ∈ [−½κ, κ], |k| ≤ 2, t²κ ≤ t^{1/2} ≤ 1.  (6.1)
So for |y′| ≤ 1 the Hessian of k(|y′|) has the eigenvalues κ (tangential) and k″ ≥ −κ/2 (radial). For 1 ≤ |y′| ≤ 2 the function k(|y′|) and its derivatives of order ≤ 2 are bounded by a constant C₀ ≥ 1 that does not depend on ε₂. Let
 a = 1/(20C₀), ψ(y′) = aR²s₁k(|y′|/R), **F(y) = y₁+μ(y″)ψ(y′)**, y′ = (y₁,y₂), y″ = (y₃,…,y_n).  (6.2)
R ∈ (0,1/20] will depend only on n; ε₂ will depend on n and s₁.

**Lemma I.** *Let δ₀ = 1/4000. There is s₂ ∈ (0,1/(144n)], depending only on n, such that for every s₁ ∈ (0,s₂] there are parameters R, ε₂ in (6.2), a compact set I_F ⊂ ℝ^n, a number c_F, a point y⁺ ∉ I_F and constants c₃, c₄, c₅, c₈ ∈ (0,1), C₅ ≥ 1, depending only on n and s₁, with the following property. Let Q be of type N(s₁,δ₀) for φ, let e₁ = e_Q, e₃ = ξ and let (e₁,…,e_n) be an orthonormal basis. On U put y(z) = (φ_Q(z), z·e₂,…,z·e_n), and let φ′ be the function on Q with normalization F∘y, that is φ′(x_Q+ℓ_Qz) = φ(x_Q)+A_Qℓ_QF(y(z)). Then y is a diffeomorphism of U onto its image, which contains I_F and y⁺; with I = x_Q+ℓ_Qy^{−1}(I_F), q = x_Q+ℓ_Qy^{−1}(y⁺):*
- (I0) φ′−φ ∈ C_c^∞(int Q).
- (I1) λ_max(D²φ′)+λ_min(D²φ′) ≥ (s₁/80)A_Q/ℓ_Q on Q. *If W ⊂ Q is a cube with ℓ_W ≤ c₈ℓ_Q and e a unit vector, there is a unit vector v ⊥ e with D²φ′(x)(e,e)+D²φ′(x)(v,v) ≥ (s₁/160)A_Q/ℓ_Q for all x ∈ W.*
- (I2) *I is compact, connected, the closure of its interior, and has smooth boundary. For some number c_I: φ′ = c_I on ∂I, φ′ < c_I in int I, φ′ > c_I on N∖I for a neighbourhood N of I. |I| ≥ c₃|Q|, dist(I∪{q},∂Q) ≥ ℓ_Q/4, dist(q,I) ≥ c₃ℓ_Q, and |{x ∈ Q∖I: dist(x,I∪{q}) ≤ tℓ_Q}| ≤ C₅t|Q| for 0 < t ≤ 1.*
- (I3) |∇φ′(x)| ≥ c₄A_Q min(1,|x−q|/ℓ_Q) *for x ∈ Q∖int I;* ∇φ′(q) = 0; |∇φ′| ≤ C₅A_Q *and* |D²φ′| ≤ C₅A_Q/ℓ_Q *on Q.*
- (I4) *D²φ′(q) has one negative and n−1 positive eigenvalues, all of absolute value ≥ c₅A_Q/ℓ_Q.*
- (I5) *For k ≥ 2: sup_U|D^k(F∘y)| ≤ sup|∂₁F|·sup_U|D^kφ_Q|+P_k, where P_k depends only on n, s₁, k and on bounds for |D^iφ_Q| on U, i < k.*

Proof. *Step 1 (coordinates).* |D²φ_Q| ≤ 2s₁, so |ζ| ≤ √n s₁ for ζ = ∇φ_Q−e₁. We take s₂ ≤ 1/(100√n); then Dy = Id+e₁⊗ζ differs from Id by at most 1/100 and U is convex, so y is injective, |y(z)−y(z̃)| ∈ [0.99,1.01]|z−z̃|, and, since y(0) = 0 and |y(z)−z| ≤ 1/100·|z|, the image contains B(0,0.4) (contraction z ↦ b−(y(z)−z) on the closed ball of radius 0.45). F(y) = y₁ unless |y′| < 2R ≤ 1/10 and |y″| < 1/8, and there |y| < 0.17. This gives (I0). (I5) follows from the chain rule: in D^k(F(φ_Q(z),z·e₂,…)) the only term with D^kφ_Q is ∂₁F·D^kφ_Q.

*Step 2 (the strong condition).* Let H₀ = s₁e₃⊗e₃+μΣ_{i,j≤2}ψ_ije_i⊗e_j, evaluated at y = y(z). Put b = μas₁κ(|y′|/R) if |y′| ≤ R, b = 0 if |y′| > R, and β = max(s₁,b). *Claim:* λ_max(H₀)+λ_min(H₀) ≥ β/40.
If |y′| > R: |μD²ψ| ≤ as₁C₀ = s₁/20, so λ_max ≥ s₁, λ_min ≥ −s₁/20. If |y′| ≤ R, the first part of H₀ and the second one act on orthogonal spaces, the eigenvalues of the second one are b and μas₁k″ ≥ −b/2. So λ_min ≥ −b/2 and λ_max ≥ max(s₁,b). If b ≤ s₁/20, the sum is ≥ s₁(1−1/40) and β = s₁. If b > s₁/20, the sum is ≥ b/2 ≥ β/40. This proves the claim.

Let E = D²(F∘y)−H₀. As D²y_j = 0 for j ≥ 2, D²(F∘y) = F₁D²φ_Q+ΣF_ij∇y_i⊗∇y_j with F₁ = 1+μψ₁, ∇y₁ = e₁+ζ, ∇y_j = e_j. Estimates (with a ≤ 1, R ≤ 1):
 |μ∇ψ| ≤ Rβ (for |y′| ≤ R: μaRs₁tκ = Rtb; for |y′| > R: aRs₁C₀ ≤ Rs₁); |F₁₁|, |F₁₂| ≤ β; |ψ| ≤ 2R²s₁;
 |∇μ||∇ψ| ≤ CRβ: for |y′| ≤ R the square is ≤ C²μ(aRs₁tκ)² = C²aR²(t²κ)(bs₁) ≤ C²R²β²; for |y′| > R it is clear.
Hence |F₁D²φ_Q−s₁e₃⊗e₃| ≤ δ₀s₁+2s₁Rβ; replacing ∇y₁ by e₁ in ΣF_ij∇y_i⊗∇y_j costs ≤ Cs₁(|F₁₁|+|F₁₂|+|∇μ||∇ψ|) ≤ Cs₁β; the terms with i ≤ 2 < j give ≤ 2|∇μ||∇ψ| ≤ CRβ, those with i, j ≥ 3 give |D²μ||ψ| ≤ CR²s₁. Together |E| ≤ (δ₀+C₂(R+s₁))β with C₂ = C₂(n). Fix R = R(n) ≤ 1/20 with C₂R ≤ 1/1000 and s₂ with C₂s₂ ≤ 1/1000. Then |E| ≤ 0.0023β and λ_max+λ_min of D²(F∘y) is ≥ β/40−0.0046β ≥ β/80 ≥ s₁/80.  (6.3)
This holds for every ε₂ ∈ (0,1/2].

*Step 3 (second part of (I1)).* Let W ⊂ U be a cube of side ≤ c₈ with centre w, β_w the value of β at y(w). By (6.3) and Fact 1 there is v ⊥ e with sum ≥ β_w/80 at w. For z ∈ W: |D²(F∘y)(z)−D²(F∘y)(w)| ≤ |F₁(y(w))||D²φ_Q(z)−D²φ_Q(w)|+C_Fc₈, where C_F = C_F(n,s₁) (the functions F₁∘y, F_ij∘y, ∇y_i are Lipschitz with constants depending on n, s₁). By the definition of the type, |D²φ_Q(z)−D²φ_Q(w)| ≤ 2δ₀s₁, and |F₁(y(w))| ≤ 1+β_w. So the first term is ≤ 2δ₀(s₁+s₁β_w) ≤ 4δ₀β_w, and the sum at z is ≥ β_w/80−8δ₀β_w−2C_Fc₈ ≥ 0.0105s₁−2C_Fc₈ ≥ s₁/160 if c₈ = c₈(n,s₁) is small.

*Step 4 (critical points of F).* Let Λ = 1/(aRs₁) ≥ 20 and ε₂ = (4Λ)^{−2}. Let ∇F(y) = 0. Then ∂₁F = 1+μψ₁ = 0, so μ > 0 and |∇ψ| ≥ 1. For t = |y′|/R ≥ 1 we have |∇ψ| ≤ Rs₁ < 1; so 0 < t < 1 and ∇ψ = aRs₁k′(t)y′/|y′| with k′(t) = tκ(t) > 0. From ∂₂F = 0 we get y₂ = 0, and then ∂₁F = 0 gives y₁ = −Rt and μ(y″)k′(t) = Λ. If k(t) were 0, then t²+ε₂² = 1 and k′(t) = t ≤ 1 < Λ, impossible; so ψ ≠ 0, and ∂_jF = ψ∂_jμ = 0 for j ≥ 3 gives ∇μ = 0, y″ = 0, μ = 1. Hence
 y = (−Rt,0,…,0), k′(t) = Λ, 0 < t < 1.
By (6.1) k′ increases on [0,√2ε₂] and decreases on [√2ε₂,1]; k′(0) = 0, k′(√2ε₂) = √2·3^{−3/4}ε₂^{−1/2} > 0.6·4Λ > Λ, k′(1) ≤ 1 < Λ. So there are exactly two critical points y^± = (−Rt_±,0,…,0), 0 < t₋ < √2ε₂ < t₊ < 1. As k′(t) ≤ t^{−1/2}, t₊ ≤ Λ^{−2}, so t_±²+ε₂² < 1 and ψ(y^±) < 0. Since ∇μ(0) = 0,
 D²F(y^±) = as₁(k″(t_±)e₁⊗e₁+κ(t_±)e₂⊗e₂)−128ψ(y^±)Σ_{j≥3}e_j⊗e_j,
with k″(t₋) > 0 > k″(t₊): y⁻ is a nondegenerate minimum, y⁺ is nondegenerate with exactly one negative eigenvalue.

*Step 5 (the island of F).* Let N_F = {|y′| < Rt₊, |y″| < 1/8}. On ∂N_F we have F ≥ F(y⁺), with equality only at y⁺: if |y′| = Rt₊, then F = y₁+μ(y″)ψ(y⁺) ≥ −Rt₊+ψ(y⁺) = F(y⁺), because ψ(y⁺) < 0 and μ ≤ 1, with equality only if y₁ = −Rt₊ and μ(y″) = 1; if |y″| = 1/8, then F = y₁ ≥ −Rt₊ > F(y⁺). Moreover y⁻ ∈ N_F and F(y⁻) < F(y⁺), since the derivative of f(t) = F(−Rt,0,…,0) = −Rt+aR²s₁k(t) is R(k′(t)/Λ−1) > 0 for t₋ < t < t₊. Let
 c_F = ½(F(y⁻)+F(y⁺)), I_F = {y ∈ closure(N_F): F(y) ≤ c_F}.
I_F is compact, contained in the open set N_F, and y⁺ ∉ I_F. The only critical point of F in N_F is y⁻, and F(y⁻) < c_F. So c_F is a regular value of F on N_F, {y ∈ N_F: F = c_F} is a smooth hypersurface and the boundary of I_F, F < c_F in int I_F, F > c_F in N_F∖I_F, and I_F is the closure of its nonempty interior. On every component of I_F the function F attains its minimum in the interior, at a critical point, that is at y⁻; so I_F is connected.

*Step 6 (end of the proof).* (I2): transport by y (Step 1), c_I = φ(x_Q)+A_Qℓ_Qc_F. For y ∈ I_F∪{y⁺} we have |y| ≤ 0.14, hence |z| ≤ 0.15 and the distance to ∂U is ≥ ¼. The last statement of (I2) holds since ∂I_F is a compact smooth hypersurface and y^{±1} is Lipschitz. (I3): ∇(F∘y)(z) = Dy(z)^T∇F(y(z)), so |∇(F∘y)| ≥ 0.99|∇F(y(z))|; on the compact set {|y| ≤ 2√n}∖int I_F, which contains y(U)∖int I_F, the function ∇F vanishes only at y⁺, and D²F(y⁺) is invertible, so |∇F(y)| ≥ c·min(1,|y−y⁺|) there. The upper bounds are clear. (I4): at z = y^{−1}(y⁺) the gradient of F vanishes, so D²(F∘y) = Dy^TD²F(y⁺)Dy has the same signature as D²F(y⁺), and the norm of its inverse is ≤ 1.1|D²F(y⁺)^{−1}|. ∎

*Remark.* By (I1) and (I4) the largest eigenvalue a₁ of D²φ′(q) and the negative one −a₂ satisfy a₁−a₂ ≥ (s₁/80)A_Q/ℓ_Q. A numerical check of (6.3) for n = 3 on random points (not part of the proof) gave a minimum of (λ_max+λ_min)/β between 0.34 and 0.49 for a = 0.02–0.05, R = 0.02–0.05, s₁ = 10^{−4}–10^{−2}; for a = 0.2 the condition fails, as expected (then the cut-off of ψ is too expensive).

## 7. Whitney cubes; the initial cubes

**Lemma W.** *Let s₁ ∈ (0,s₂], s₀ ∈ (0,1/(144n)], κ₁ ∈ (0,1]. There are K ≥ 1, κ₀ = 2^{−i₀} ≤ κ₁, c₆ ∈ (0,1) and C₆ ≥ 1, depending only on n, s₁, s₀, κ₁, such that the following holds. Let Q be of type N(s₁,δ₀) for φ, and φ′, I, q as in Lemma I. Let 𝒲 = 𝒲(Q) be the family of the maximal cubes among all subcubes W of Q with ℓ_W ≤ κ₀ℓ_Q and dist(W,I∪{q}) ≥ Kℓ_W. Then:*
- (W1) *The cubes of 𝒲 have disjoint interiors, their union is Q∖(I∪{q}), and for i ≥ 1 those of side 2^{−i}κ₀ℓ_Q have total volume ≤ C₆2^{−i}|Q|.*
- (W2) *Every W ∈ 𝒲 is, for φ′, of type G(s_W) with a number s_W ∈ [c₆(ℓ_W/ℓ_Q)^{2/3}, s₀] such that s_W^{3/2}A_W/ℓ_W = (s₁/160)A_Q/ℓ_Q.*
- (W3) c₄(ℓ_W/ℓ_Q)A_Q ≤ A_W ≤ C₅A_Q.

Proof. Normalize Q = U, A_Q = 1. (W1): every point of Q∖(I∪{q}) lies in arbitrarily small admissible subcubes, and dyadic cubes are nested or have disjoint interiors. If ℓ_W < κ₀, the parent of W is not admissible, so all points of W have distance ≤ 2Kℓ_W+2√nℓ_W from I∪{q}; use (I2). (If (2K+2√n)2^{−i}κ₀ > 1, the estimate is trivial.)
(W3): by (I3) A_W ≥ c₄min(1,|x_W−q|) ≥ c₄min(1,Kℓ_W) ≥ c₄ℓ_W.
(W2): let ω = ℓ_W/A_W and η = s₁/160. Then ℓ_W/C₅ ≤ ω ≤ max(κ₀/c₄, 1/(Kc₄)). Put s_W = (ηω)^{2/3}. The normalized Hessian on W is ωD²φ′; by (I3) it is bounded by C₅ω, and C₅ω ≤ s_W if ω ≤ η²/C₅³. By (I1) with e = e_W, if κ₀ ≤ c₈, there is one vector v ⊥ e_W with sum ≥ ωη = s_W^{3/2} on W. Finally s_W ≤ s₀ if ηω ≤ s₀^{3/2}. All conditions hold if κ₀ and 1/K are small enough. And s_W ≥ (ηℓ_W/C₅)^{2/3}. ∎

**Lemma 0 (start).** *Let φ₀(y) = |y′|^{ε₁} on G₀ and s₀ ∈ (0,1/(144n)]. There are κ₂ = 2^{−i₂} with √nκ₂ ≤ r₀, and constants c₇ ∈ (0,1), C₇ ≥ 1, depending only on n, ε₁, r₀, s₀, such that for the family 𝒫₀ of the maximal cubes among all dyadic cubes W ⊂ Q₀ with ℓ_W ≤ κ₂ and dist(W,∂Q₀) ≥ ℓ_W: they have disjoint interiors and union Q₀; those of side 2^{−i}κ₂ have total volume ≤ C₇2^{−i} (i ≥ 0); every W ∈ 𝒫₀ is of type G(s_W) for φ₀ with c₇ℓ_W^{2/3} ≤ s_W ≤ s₀ and s_W^{3/2}A_W/ℓ_W = ε₁²/2; and ε₁ ≤ A_W ≤ ε₁/r₀.*
Proof. With r = |y′| and the orthonormal vectors r̂ = y′/r and θ̂ in the plane of y′: ∇φ₀ = ε₁r^{ε₁−1}r̂, D²φ₀ = ε₁r^{ε₁−2}((ε₁−1)r̂⊗r̂+θ̂⊗θ̂). At x_W, with e_W = r̂(x_W) and ξ = θ̂(x_W), the sum D²φ₀(e_W,e_W)+D²φ₀(ξ,ξ) is ε₁²r^{ε₁−2} ≥ ε₁². As |D³φ₀| is bounded on Q₀, the sum with the same two vectors is ≥ ε₁²/2 on W if κ₂ is small. The rest is as in Lemma W with ω = ℓ_W/A_W ≤ κ₂/ε₁, η = ε₁²/2 (for the volumes: |{y ∈ Q₀: dist(y,∂Q₀) ≤ t}| ≤ C(n)t). ∎

## 8. One generation; the potential

**8.1 The numbers s₀, s₀₀ and the set S₁.** Let C₁₀ be the constant in (R3) for the volume, X(s) = log(1/s). Fix s₀, depending only on n, so small that with s₀₀ := s₀^{5/4} and X₀ := X(s₀₀):
 (a) s₀ ≤ s_*, s₀^{23/20} ≤ s₂, C₁₀s₀^{1/10} ≤ ½, 2q_c(s)² ≤ ½ for s ≤ s₀; (b) the constant Cs^{3/4} in "N(s^{1/4}q_c,Cs^{3/4})" of (R3) is ≤ δ₀/2 for s ≤ s₀;
 (c) X₀ ≥ 7, and 2.4C₁₀e^{−0.077X} ≤ 0.01 and 2.4C₁₀Xe^{−0.077X} ≤ 10 for all X ≥ X₀.
For s ∈ [s₀₀,s₀] the number s^{1/4}q_c(s) lies in the interval [½s₀₀^{23/20}, s₀^{23/20}] ⊂ (0,s₂]. Let S₁ be a finite subset of this interval such that for every s₁′ in it there is s₁ ∈ S₁ with |s₁′/s₁−1| ≤ δ₀/4. Then type N(s₁′,δ₀/2) implies type N(s₁,δ₀). S₁ depends only on n. *From now on the constants c₃, c₄, c₅, c₈, C₅ of Lemma I and K, κ₀, c₆, C₆ of Lemma W are chosen for all s₁ ∈ S₁ simultaneously*, with κ₁ := min(1, c₄/M), M := max_{s₁∈S₁}sup|∂₁F_{s₁}|. They depend only on n.

**8.2 The operation on a cube Q of type G(s), 0 < s ≤ s₀, for a function φ.**
- *If s < s₀₀:* apply Lemma R. *New cubes:* the cells Q′, with s_{Q′} := s^{4/5} (< s₀), and the subcubes Q′ of side q_rℓ_Q of the other subcubes of side q_cℓ_Q, with s_{Q′} := s³ (*ridge cubes*).
- *If s ≥ s₀₀:* apply Lemma R; the ridge cubes are new cubes as before. Every cell Q′ is of type N(s₁,δ₀) for some s₁ ∈ S₁; apply Lemma I to it. *New cubes:* the W ∈ 𝒲(Q′), with s_W from (W2). *New island* I(Q′), *new saddle point* q(Q′).
In both cases the function changes by an element of C_c^∞(int Q); the new cubes are subcubes of Q, have disjoint interiors, are of type G(s_{Q′}) for the new function, 0 < s_{Q′} ≤ s₀, and their union is Q minus the new islands and saddle points. The numbers A of the new cubes satisfy
 ½c₄(ℓ_{Q′}/ℓ_Q)A_Q ≤ A_{Q′} ≤ 2C₅A_Q  (8.1)
by (R1) and (W3).

**8.3 Lemma P.** *There are ε ∈ (0,1/100] and θ ∈ (0,1), depending only on n, such that for w(Q) := |Q|s_Q^{−ε}ℓ_Q^{−ε/10} the operation satisfies Σ_{Q′ new}w(Q′) ≤ θw(Q).*

Proof. Let f ≤ C₁₀s^{1/10} be the fraction of the volume of Q in the ridge cubes.

*Case 1: s < s₀₀.* Since q_c > ½s^{9/10}, q_r > ½s^{29/10},
 Σw(Q′)/w(Q) = (1−f)s^{ε/5}q_c^{−ε/10}+f s^{−2ε}q_r^{−ε/10} ≤ (1−f)𝐚+f𝐛, 𝐚 = 2^{ε/10}s^{0.11ε}, 𝐛 = 2^{ε/10}s^{−2.29ε}.
With X = log(1/s) ≥ X₀ ≥ 7 we have 2^{ε/10} ≤ e^{0.01εX}, so 𝐚 ≤ e^{−0.1εX}, 𝐛 ≤ e^{2.3εX}, and
 Σw(Q′)/w(Q) ≤ e^{−0.1εX}+f(e^{2.3εX}−e^{−0.1εX}) ≤ e^{−0.1εX}+C₁₀e^{−0.1X}·2.4εXe^{0.023X} = e^{−0.1εX}+ε·2.4C₁₀Xe^{−0.077X}
(mean value theorem, and ε ≤ 1/100). If 0.1εX ≤ 1, then e^{−0.1εX} ≤ 1−0.063εX and by (c) the sum is ≤ 1−0.063εX+0.01εX ≤ 1−0.05εX₀. If 0.1εX > 1, it is ≤ e^{−1}+10ε ≤ ½. So θ₁ = max(½, 1−0.05εX₀) works for every ε ≤ 1/100.

*Case 2: s₀₀ ≤ s ≤ s₀.* Here w(Q) ≥ |Q|ℓ_Q^{−ε/10}. There is D = D(n) ≥ 1 such that every ridge cube has s_{Q′}^{−ε}ℓ_{Q′}^{−ε/10} ≤ D^εℓ_Q^{−ε/10}, and every W ∈ 𝒲(Q′), Q′ a cell, with ℓ_W = 2^{−i}κ₀ℓ_{Q′}, has
 s_W^{−ε}ℓ_W^{−ε/10} ≤ c₆^{−ε}(2^{−i}κ₀)^{−(2/3+1/10)ε}ℓ_{Q′}^{−ε/10} ≤ D^ε2^{iε}ℓ_Q^{−ε/10}.
Let V_i be the total volume of the W ∈ 𝒲(Q′) of side 2^{−i}κ₀ℓ_{Q′}. By (I2) and (W1), Σ_{i≥0}V_i = |Q′|−|I(Q′)| ≤ (1−c₃)|Q′| and V_i ≤ C₆2^{−i}|Q′| for i ≥ 1. So
 Σ_iV_i2^{iε} ≤ (1−c₃+C₆h(ε))|Q′|, h(ε) = Σ_{i≥1}2^{−i}(2^{iε}−1) → 0 as ε → 0.
Summing over the cells (fraction 1−f ≥ ½ of |Q|) and the ridge cubes,
 Σw(Q′)/w(Q) ≤ D^ε[f+(1−f)(1−c₃+C₆h(ε))] ≤ D^ε[1−½c₃+C₆h(ε)],
which is ≤ 1−c₃/4 if ε is small, depending on n. Take such an ε that also satisfies the conditions of Case 1, and θ = max(θ₁, 1−c₃/4). ∎

## 9. The iteration

**9.1 Definition.** Let n, ε₁, r₀ be given, φ₀ and 𝒫₀ as in Lemma 0 (with the s₀ of Section 8), τ ∈ (0,1) small. For j = 0,1,2,… there will be a function φ_j ∈ C^∞(G₀) and a countable family 𝒫_j of cubes in Q₀ with numbers s_Q ∈ (0,s₀] such that Q is of type G(s_Q) for φ_j for every Q ∈ 𝒫_j, the interiors are disjoint, and ⋃𝒫_j is Q₀ minus the islands and the saddle points that have been constructed. The *active* cubes are
 𝒜_j = {Q ∈ 𝒫_j: s_Q ≥ τ^{1/20} and ℓ_Q ≥ τ^{1/4}};
this is a finite family. Apply the operation of 8.2 to every Q ∈ 𝒜_j; φ_{j+1} is φ_j plus the sum of the changes, 𝒫_{j+1} consists of 𝒫_j∖𝒜_j (with unchanged numbers s_Q) and of all new cubes. All changes are supported in the interiors of active cubes. So φ_{j+1} is smooth, φ_{j+1} = φ_j on every non-active cube together with all derivatives, and the assertions about 𝒫_{j+1} hold. A non-active cube stays in all later families and is never active again.
Let J = ⌈c₉log(1/τ)⌉, where c₉ ∈ (0,1) depends only on n and satisfies c₉log(2C₅) ≤ 1/100, c₉log(2/c₄) ≤ 1/100. The profile is **φ := φ_J**; I_i and p_k are the islands and the saddle points constructed in the generations 0,…,J−1; Ω = Q₀∖⋃I_i.

**9.2 Volume.** Φ₀ := Σ_{Q∈𝒫₀}w(Q) ≤ C(n,ε₁,r₀)Σ_i2^{−i}2^{i(2ε/3+ε/10)} < ∞ by Lemma 0. By Lemma P, Σ_{𝒫_j}w is nonincreasing in j, and Σ_{𝒜_{j+1}}w ≤ θΣ_{𝒜_j}w, because every cube of 𝒜_{j+1} is a new cube in a cube of 𝒜_j. Since s_Q, ℓ_Q ≤ 1, |Q| ≤ w(Q); and if Q ∈ 𝒫_J∖𝒜_J, then s_Q^{−ε} ≥ τ^{−ε/20} or ℓ_Q^{−ε/10} ≥ τ^{−ε/40}, so |Q| ≤ τ^{ε/40}w(Q). Hence
 |Ω| = Σ_{Q∈𝒫_J}|Q| ≤ τ^{ε/40}Φ₀+θ^JΦ₀ ≤ 2Φ₀τ^{c_V}, c_V := min(ε/40, c₉log(1/θ)).  (9.1)
c_V depends only on n. This is statement 5 of Theorem 1.

**9.3 Size of the gradient.** By (8.1) and Lemma 0, for Q ∈ 𝒫_j, j ≤ J: (c₄/2)^jε₁ℓ_Q ≤ A_Q ≤ (2C₅)^jε₁/r₀ (in the lower bound the factors ℓ_{Q′}/ℓ_Q multiply to at least ℓ_Q). By the choice of c₉
 cτ^{1/100}ℓ_Q ≤ A_Q ≤ Cτ^{−1/100} for all Q ∈ 𝒫_j, j ≤ J,  (9.2)
with c, C > 0 depending only on n, ε₁, r₀.

## 10. Derivatives of all orders

For Q ∈ 𝒜_j let r_Q := q_c(s_Q)ℓ_Q. This is the scale of the change made in Q; it is the side of the cells.

**Lemma D.** *There are constants C_k* (k ≥ 1), depending only on n, ε₁, r₀, k, such that for all j ≤ J*
 |D^kφ_j| ≤ C_k*A_Qℓ_Q^{1−k} on every Q ∈ 𝒫_j,  (10.1)
 |D^kφ_{j+1}| ≤ C_k*A_Qr_Q^{1−k} on every Q ∈ 𝒜_j; |D^kφ_{j+1}| ≤ C_k*A_{Q′}ℓ_{Q′}^{1−k} on every cell Q′ of Q ∈ 𝒜_j to which Lemma I was applied.  (10.2)

Proof. For k = 1, 2, (10.1) follows from the definition of type G (constants 2 and 1). Let k ≥ 3, assume that (10.1) is known for all orders < k, and let 𝐂(j) = sup_{Q∈𝒫_j}sup_Q|D^kφ_j|ℓ_Q^{k−1}/A_Q. 𝐂(0) < ∞, since φ₀ has bounded derivatives on G₀, A_Q ≥ ε₁ and ℓ_Q ≤ 1. We estimate the same quantity for a new cube in Q ∈ 𝒜_j.
*After Lemma R:* if Q′ ⊂ Q is a subcube with ℓ_{Q′} ≤ r_Q, then A_{Q′} ≥ ½A_Q, and by (R2)
 sup_{Q′}|D^kφ′|ℓ_{Q′}^{k−1}/A_{Q′} ≤ 2(𝐂(j)(ℓ_{Q′}/ℓ_Q)^{k−1}+C_k(ℓ_{Q′}/r_Q)^{k−1}) ≤ ½𝐂(j)+2C_k,  (10.3)
as 2(ℓ_{Q′}/ℓ_Q)^{k−1} ≤ 2q_c² ≤ ½.
*After Lemma I on a cell Q′:* let D_i bound |D^iφ′_{Q′}| on U; D_k = ½𝐂(j)+2C_k, and D_i, i < k, are bounded by constants that do not depend on j. By (I5) the normalized new function satisfies |D^k(F∘y)| ≤ MD_k+P_k. On W ∈ 𝒲(Q′), by (W3) and ℓ_W ≤ κ₀ℓ_{Q′},
 sup_W|D^kφ_{j+1}|ℓ_W^{k−1}/A_W ≤ (MD_k+P_k)(ℓ_W/ℓ_{Q′})^{k−1}·ℓ_{Q′}/(c₄ℓ_W) ≤ (MD_k+P_k)κ₀/c₄ ≤ D_k+P_k/c₄,
because k ≥ 3 and κ₀ ≤ κ₁ ≤ c₄/M, κ₀ ≤ 1. In all cases the new value is ≤ ½𝐂(j)+M_k with M_k independent of j. So 𝐂(j+1) ≤ max(𝐂(j), ½𝐂(j)+M_k), hence 𝐂(j) ≤ max(𝐂(0),2M_k) for all j. This is (10.1).
The first part of (10.2): on Q, φ_{j+1} = φ_j+p with (R2) outside the cells treated by Lemma I (there ℓ_Q ≥ r_Q is used), and on such a cell |D^k(F∘y)| ≤ C, so |D^kφ_{j+1}| ≤ CA_{Q′}ℓ_{Q′}^{1−k} with A_{Q′} ≤ 2A_Q, ℓ_{Q′} = r_Q; for k = 1, 2 use (R1), (R2) and (I3). ∎

## 11. The scale function and the end of the proof of Theorem 1

φ = φ_J, 𝒜 = ⋃_{j<J}𝒜_j. Constants c, C in this section depend on n, ε₁, r₀ (and on the order of the derivative), not on τ; τ ≤ τ_* small.

**11.1 Two functions A^♯, r^♯.** Let x ∈ G₀, x not a saddle point.
 (i) If x lies in no active cube, put A^♯(x) = r^♯(x) = 1. Then φ = φ₀ near x.
 (ii) Otherwise let j be the largest index such that x lies in a cube of 𝒜_j, and choose Q = Q_x ∈ 𝒜_j with x ∈ Q. The later changes vanish near x, so all derivatives of φ and φ_{j+1} at x coincide. If s_Q < s₀₀ or x lies in no cell of Q, put A^♯(x) = A_Q, r^♯(x) = r_Q.
 (iii) If in (ii) s_Q ≥ s₀₀ and x lies in the cell Q′ of Q, with saddle point q, put d = min(1,|x−q|/ℓ_{Q′}), A^♯(x) = A_{Q′}d, r^♯(x) = ℓ_{Q′}d; ℓ_{Q′} = r_Q.
Then
 (A1) |D^kφ(x)| ≤ CA^♯(x)r^♯(x)^{1−k} for all k ≥ 1;
 (A2) |∇φ(x)| ≥ cA^♯(x) if x is not in the interior of an island.
Proof. (i) is clear (|∇φ₀| = ε₁|y′|^{ε₁−1} ≥ ε₁/2 on G₀). (ii): (10.2) and (R1). (iii): (A2) is (I3). By (10.2), |D^kφ(x)| ≤ CA_{Q′}ℓ_{Q′}^{1−k} ≤ CA_{Q′}d(ℓ_{Q′}d)^{1−k} for k ≥ 2, since d^{2−k} ≥ 1. For k = 1 use |∇φ_{j+1}| ≤ C₅A_{Q′}, ∇φ_{j+1}(q) = 0 and |D²φ_{j+1}| ≤ C₅A_{Q′}/ℓ_{Q′} on Q′.

**11.2 The balls B_k and statement 3.** Let p_k = q(Q′), Q′ a cell of Q ∈ 𝒜_j, s_Q ≥ s₀₀. Then ℓ_{Q′} = r_Q ≥ ½s₀₀^{9/10}τ^{1/4}. Let ρ_* = c₁₆τ^{1/4}, c₁₆ = c₃s₀₀^{9/10}/8. By (I2), B(p_k,2ρ_*) lies in int Q′ and does not meet I(Q′). A cube that is active in a later generation and lies in Q′ is contained in some W ∈ 𝒲(Q′) with ℓ_W ≥ τ^{1/4}, and dist(W,p_k) ≥ Kℓ_W ≥ τ^{1/4} > ρ_*. So on B(p_k,2ρ_*) the function φ is the function φ_{j+1} given by Lemma I (note 2ρ_* < τ^{1/4}), B_k = B(p_k,ρ_*) contains no later saddle point and does not meet the balls and islands constructed later in Q′ (they lie in the cubes W). Balls and islands in cells with disjoint interiors are disjoint, and Q′ is disjoint from the interiors of the islands constructed before. So the B_k are pairwise disjoint and contained in Ω.
Eigenvalues of D²φ(p_k): (I4), and A_k−a₂ ≥ (s₁/80)A_{Q′}/ℓ_{Q′} by (I1); c₅A_{Q′}/ℓ_{Q′} ≤ A_k ≤ C₅A_{Q′}/ℓ_{Q′}; so all are ≥ c₀A_k in absolute value and A_k−a₂ ≥ c₀A_k. By (9.2), A_{Q′}/ℓ_{Q′} ≥ ½A_Q/ℓ_Q ≥ cτ^{1/100} and A_{Q′}/ℓ_{Q′} ≤ Cτ^{−1/100−1/4}, so τ ≤ A_k ≤ 1/τ. On B_k, and also on B(p_k,2ρ_*): |D^iφ| ≤ CA_{Q′}ℓ_{Q′}^{1−i} ≤ CA_kρ_*^{2−i} for i ≥ 2 by (10.2) and ρ_* ≤ ℓ_{Q′}; the bounds for |∇φ| are (I3) and ∇φ(p_k) = 0; J_φ ≥ (s₁/80)A_{Q′}/ℓ_{Q′} ≥ c₀A_k by (I1) and Fact 1. There are no other critical points in closure(Ω): ∇φ ≠ 0 on every Q ∈ 𝒫_J by (4.3), on ∂I_i by (I3), on ∂Q₀ since φ = φ₀ there; and closure(Ω) is contained in the union of the cubes of 𝒫_J, of ⋃∂I_i∪∂Q₀ and of {p_k}. This proves 3.

**11.3 The function ρ.** On closure(Ω)∖⋃B_k let
 ρ(y) = c₁₅·min{1, inf_{Q∈𝒜}(r_Q+dist(y,Q)), min_k|y−p_k|},
with a constant c₁₅ ≤ min(1/10, r₀/4) that is chosen below (independent of τ). ρ is Lipschitz with constant c₁₅ ≤ 1/10, ρ ≤ 1. For Q ∈ 𝒜: r_Q ≥ ½s_Q^{9/10}ℓ_Q ≥ ½τ^{9/200+1/4}, and |y−p_k| ≥ ρ_* = c₁₆τ^{1/4}; so
 ρ(y) ≥ cτ^{0.3} ≥ τ.  (11.1)
B(y,ρ(y)) ⊂ G₀, because ρ ≤ r₀/4.
*Claim 1: ρ(y) ≤ 2c₁₅r^♯(x) for all x ∈ B(y,ρ(y)) that are not saddle points.* In case (i) this is clear. In the cases (ii), (iii): ρ(y) ≤ c₁₅(r_{Q_x}+|x−y|) ≤ c₁₅r_{Q_x}+c₁₅ρ(y), so ρ(y) ≤ 2c₁₅r_{Q_x}. In case (iii) also ρ(y) ≤ c₁₅|y−q| ≤ c₁₅|x−q|+c₁₅ρ(y), so ρ(y) ≤ 2c₁₅|x−q|; and r^♯(x) = min(ℓ_{Q′},|x−q|).
*Claim 2: |∇φ(y)| ≥ c₂₀𝖠, where 𝖠 = sup{A^♯(x): x ∈ B(y,ρ(y))} and c₂₀ > 0 does not depend on τ and y.* (By Claim 1 the ball contains no saddle point: x → p_k would give r^♯(x) → 0.) By (A1) and Claim 1, |D²φ| ≤ CA^♯/r^♯ ≤ 2c₁₅C𝖠/ρ(y) on the ball, so ∇φ varies by at most 4c₁₅C𝖠 on it. Choose x* in the ball with A^♯(x*) ≥ ½𝖠. If x* is not in the interior of an island, |∇φ(x*)| ≥ ½c𝖠 by (A2). If x* ∈ int I(Q′), then no later active cube meets I(Q′), so x* belongs to case (iii) with this Q′, and A^♯(x*) ≤ A_{Q′}. As y ∉ int I(Q′), the segment from x* to y contains a point x** ∈ ∂I(Q′); it belongs to the same case (iii), and |x**−q| ≥ c₃ℓ_{Q′} by (I2), so A^♯(x**) ≥ c₃A_{Q′} ≥ ½c₃𝖠 and |∇φ(x**)| ≥ ½cc₃𝖠 by (A2). In both cases |∇φ(y)| ≥ (½cc₃−4c₁₅C)𝖠. Now choose c₁₅ ≤ cc₃/(16C); then Claim 2 holds with c₂₀ = ¼cc₃.
*Derivatives.* Let A = |∇φ(y)|. For x ∈ B(y,ρ(y)) and k ≥ 1, by (A1), Claim 1 and Claim 2,
 |D^kφ(x)| ≤ CA^♯(x)r^♯(x)^{1−k} ≤ C𝖠(ρ(y)/(2c₁₅))^{1−k} ≤ C_kAρ(y)^{1−k}.
*Size of A.* A ≤ CA^♯(y) ≤ Cτ^{−1/100} by (A1), (9.2). By (A2) A ≥ cA^♯(y); in case (iii) d ≥ min(1,ρ_*) ≥ c₁₆τ^{1/4}, and A_Q ≥ cτ^{1/100}ℓ_Q ≥ cτ^{0.26} for active cubes. So A ≥ cτ^{0.51} ≥ τ, and A ≤ 1/τ.

**11.4 Condition (J).** Let y ∈ closure(Ω)∖⋃B_k and A = |∇φ(y)|. *Claim: J_φ(y) ≥ cτ^{9/40}A.*
If y ∈ Q_f ∈ 𝒫_J, then by (4.4) J_φ(y) ≥ ½s_f^{3/2}A_f/ℓ_f with s_f = s_{Q_f} etc. There are three kinds of cubes. If Q_f ∈ 𝒫₀, this is ε₁²/4 by Lemma 0, and A ≤ C. If Q_f ∈ 𝒲(Q′), it is (s₁/320)A_{Q′}/ℓ_{Q′} ≥ cA_{Q′} by (W2), and A ≤ 2A_f ≤ 2C₅A_{Q′}. If Q_f was created by Lemma R from an active cube Q, then s_f ≥ s_Q³ ≥ τ^{3/20}, so J_φ(y) ≥ ½τ^{9/40}A_f ≥ ¼τ^{9/40}A. If y lies in no cube of 𝒫_J, then y ∈ ∂I_i or y ∈ ∂Q₀. In the first case J_φ(y) ≥ (s₁/80)A_{Q′}/ℓ_{Q′} by (I1) and Fact 1; in the second case φ = φ₀ near y and J = ε₁²|y′|^{ε₁−2}. The claim is proved.
With (11.1): J_φ(y) ≥ cτ^{0.225}ρ(y)·A/ρ(y) ≥ c′τ^{0.525}A/ρ(y) ≥ τA/ρ(y) for small τ. This completes the proof of statement 4.

**11.5 Statements 1, 2, 5 and Corollary 2.** 1: a cube of 𝒫₀ that is active has side ≥ τ^{1/4} and distance ≥ τ^{1/4} from ∂Q₀; all changes are made inside such cubes. So φ = φ₀ on G₀∖Q₀ and at all points of Q₀ with distance < τ^{1/4} from ∂Q₀. 2: (I2) and (I3) at the generation when I_i is constructed; later changes have supports in cubes W ∈ 𝒲(Q′), which do not meet I_i, so near I_i the function is not changed any more; the diameter is ≤ √nκ₂ ≤ r₀ by Lemma 0; for the balls see 11.2. 5 is (9.1). This proves Theorem 1. Corollary 2: take τ with C_Vτ^{c_V} < ε; there are J generations with finitely many active cubes in each. ∎

*Remark (short way to the finite version).* If the constants of the profile may depend on ε, Sections 9.3, 10, 11.1 and 11.3 are not needed: fix τ with 2Φ₀τ^{c_V} < ε. The function φ = φ_J is smooth, closure(Ω)∖⋃B(p_k,r) is compact for every r > 0, and there ∇φ ≠ 0 and J_φ > 0 (by (4.4) on the cubes of 𝒫_J, by (I1) on ∂I_i, directly on ∂Q₀). So |∇φ| and J_φ have positive lower bounds, the derivatives of φ are bounded, and (S3) holds with a small constant ρ. At p_k use (I1) and (I4). For the volume only Lemmas R, I, W, 0 and P are used.

## 12. Check of the plan of the brief (Section 4 there)

What was right: islands from a radial potential with M(s) = m(s/w)^{ε₂} (here the exponent is ½), the use of the old direction at the ridges, the potential Σ(volume)·(quality)^{−ε}(scale)^{−ε′}, and that the constants C_k do not grow (Lemma D). What had to be changed:
1. *Uniform margin in (c).* Not possible, see Section 1. The brief itself gets quality cκ² on the ridges.
2. *Ridges.* In the brief the unit cube has |Hess φ| ≤ h₀ with a fixed h₀, and κ = β/h₀ may be small. The direction of ∇φ varies by h₀ in this cube, so the ridge term is (a/σw)(a+h₀)², not a³/(σw); with a ≤ cκ, σ ≈ a, w = Ca²/β it is ≤ β only if h₀ ≤ cκ. So either x₂ is replaced by a first integral of ∇φ (as in [A1]), or the cube has to be so small that |Hess φ| ≤ c·(quality). The second way is simpler and is built into the type G(s): Hessian ≤ s, quality s^{1/2}.
3. *Iteration without stopping.* κ → cκ² in J ≈ c log(1/τ) generations gives margins like exp(−2^J), which is not a power of τ. Cubes with quality below a small power of τ must be left alone; the potential shows that their volume is ≤ Cτ^c.
4. *Two tasks, two lemmas.* Improving the quality (Lemma R) needs no poles, and making islands (Lemma I) needs no ridges: on a normal cube the cut-off of the potential of one pole costs O(m/R²), which is less than the second derivative in the direction ξ if m ≤ cs₁R². So the Green function of the strip, the bumps m_j, the periodicity in x₁, the "switching on" and the tips do not have to be discussed. One island per cube is enough, because only a fixed fraction of the volume is needed.
5. *Critical points.* With the composition F(φ, x₂,…,x_n) the critical points and the sublevel sets are those of an explicit function F, whatever φ is.

## 13. What this gives for the question of the sheet

Theorem 1 is the input of Part II (`constructor_B.md`). I have read the draft of Part II (14:45 PT) for the use of the interface: Definition 1.1, Lemmas 4.1–4.6, 6.2, 8.1, 10.1, 13.1 and Proposition 14.2 use only the statements 1–5 of Theorem 1 (G = G₀, all ρ_k = ρ_*, V ≤ |Ω|, a sequence τ_i → 0); this is not an audit of Part II. Together with Part II Theorem 1 gives: *for n ≥ 3 every C^∞ neighbourhood of the round metric on S^n contains a smooth metric with eigenfunctions f_j, λ_j → ∞, and balls D_j centred at zeros of f_j such that Vol({f_j>0}∩D_j) ≤ λ_j^{−c}Vol(D_j)* [conditional on Part II]. Part I alone is a statement about real functions; it says nothing about eigenfunctions. Corollary 2 is the input for the finite version (ratio < ε, or → 0 for one metric).
In dimension 2 the construction does not start: Lemma R needs a vector e₂ orthogonal to e_Q and ξ. This agrees with the bound c/log λ (up to a log log factor) of Nazarov, Polterovich and Sodin for surfaces.

## 14. Literature and credit

- *Method.* Envelopes that satisfy a strict Hessian inequality on a two-plane containing the gradient, and corrugations that preserve it, are due to the two manuscripts of 23 September 2026: "Smooth counterexamples to Yau's nodal upper bound in dimensions three and four", DOI 10.83295/duty-da3s ([A1]), and "Power-law violations of Yau's nodal upper bound", DOI 10.83295/pfjx-26d3 ([A2]); both unrefereed. The first half of Lemma R (add a function of one variable whose differential annihilates the gradient and the good direction; the good direction survives, and where the second derivative is large a new good direction appears) is the idea of [A1, Lemma 2.4 "Preparation"]; there the constants depend on the profile, here all constants are powers of one parameter. The bookkeeping over many generations (each change is measured at its own scale, increments are added, each point keeps the margin of its last change) follows [A2, Lemma 3.2, Proposition 3.3]. No statement of these manuscripts is used in the proof.
- *New as far as I can tell:* the islands (Lemma I), the condition λ_max+λ_min > 0 as a sufficient condition that does not see the direction of the gradient, the one-parameter family of types and the potential that exhausts the volume at a power rate, the bounds of Lemma D along the whole iteration, and the use for signs of eigenfunctions.
- *Read:* the source (Section 7.4), the brief, [A1, Sections 1–3], [A2, Sections 1–3], `targets/local-asymmetry-smooth/NOTE.md`, the sheet. *Searched* (29 December 2026, web): local asymmetry and positivity sets of eigenfunctions for smooth metrics in dimension ≥ 3; envelope/corrugation constructions of eigenfunctions; subsolutions of truncated Laplacians. Found: Mangoubi's bound λ^{−(n−1)/2}; Wang, arXiv:2609.11444 (harmonic functions, Euclidean metric only); Charron, arXiv:2608.01345 (inner radius of nodal domains, dimension ≥ 3; for one nodal domain, no statement about the volume of {f>0} in a ball); Muirhead–Wigman, arXiv:2604.22567 (random eigenfunctions); Birindelli–Galise–Ishii, arXiv:1612.01700, and related papers on truncated Laplacians (degenerate operators that are sums of some eigenvalues of the Hessian; maximum principle, Dirichlet problem; no construction of this kind). Verdict: NEW AS FAR AS WE CAN TELL.
- The heuristic remark in Section 1 refers to N. V. Krylov, M. V. Safonov, Math. USSR Izv. 16 (1981), 151–164; it is not used.

## 15. Where an auditor should attack

1. (5.2): all error exponents (31/20, 19/10, 43/20) must be > 3/2; the bracket ∇χ⊗∇P+∇P⊗∇χ must vanish on e₁ and ξ. The numbers w = s^{3/4}, σ = s^{1/10}, amplitude s^{7/4}, q_c = s^{9/10}, q_r = s^{29/10} are used in (R2)–(R4).
2. (6.3): the bound |∇μ||∇ψ| ≤ CRβ near the edge of the support of μ (it uses |∇μ| ≤ Cμ^{1/2} and β ≥ (bs₁)^{1/2}), and that R and a do not depend on s₁, ε₂.
3. Step 3 of Lemma I and (W2): one vector v for the whole cube W, although only |D²φ_Q−s₁ξ⊗ξ| ≤ δ₀s₁ is known (no modulus of continuity of D²φ_Q).
4. Order of the constants: n → R, s₂ → s_* → s₀, S₁ → F, c₃, c₄, c₅, c₈, C₅, M → κ₁ → K, κ₀, c₆, C₆ → ε, θ → c₉ → (ε₁, r₀:) κ₂, c₇, Φ₀, C_k*, c₁₅ → τ_*. In Lemma P, s₀ is fixed before ε; Case 1 must hold for all s < s₀₀ with one ε.
5. Lemma D: the coefficient of the highest derivative is < 1 (this is why κ₀ ≤ c₄/M), also near the saddle, where A_W is small.
6. Claim 2 in 11.3 (lower bound of |∇φ(y)| by the size of φ in the whole ball B(y,ρ(y))), when the ball enters an island or comes close to a saddle.

## 16. Proposed text for the sheet (Part I only, to be merged with Part II)

```latex
\emph{Profiles.} Let $n\ge3$, $0<\varepsilon_1<1$, $0<r_0\le\frac18$ and
$Q_0=\{(y',y'')\in\mathbb R^2\times\mathbb R^{n-2}: r_0<|y'|<1,\ |y''|<1\}$. For a function $\varphi$ with
$\nabla\varphi(y)\ne0$ let $J_\varphi(y)$ be the maximum of $D^2\varphi(\nu,\nu)+D^2\varphi(v,v)$ over the unit vectors
$v\perp\nu=\nabla\varphi/|\nabla\varphi|$. \emph{For every small $\tau>0$ there is a smooth function $\varphi$, equal to
$|y'|^{\varepsilon_1}$ near $\partial Q_0$, and there are finitely many disjoint compact sets $I_i\subset Q_0$ (``islands''),
components of sublevel sets $\{\varphi\le\ell_i\}$, such that outside the islands $\varphi$ has only nondegenerate critical points,
all of index one, $J_\varphi>0$ holds at all other points with a margin that is a power of $\tau$, and}
\[
\operatorname{Vol}\bigl(Q_0\setminus\textstyle\bigcup_iI_i\bigr)\le C\tau^{c}.
\]
\emph{Proof in brief.} All changes are made in dyadic cubes. A cube has type $s$ if, in units of its side and of $|\nabla\varphi|$, the
Hessian is at most $s$ and the sum of the second derivatives in the direction of the gradient and in one orthogonal direction $\xi$ is
at least $s^{3/2}$. (i) One adds $s^{7/4}g(x\cdot e_2/s^{3/4})$ with $e_2\perp\nabla\varphi,\xi$ ($n\ge3$) and a periodic $g$ with $g''=1$ off
a small neighbourhood of $\mathbb Z$. At the ridges, where $g''<0$, the direction $\xi$ still works, since the slopes are at most $s$; these
places are cut into cubes of type $s^3$ and have volume fraction $O(s^{1/10})$. Elsewhere $e_2$ is a new good direction, and the cubes
have type $s^{4/5}$ and an almost constant Hessian $s_1\xi'\otimes\xi'$. (ii) When $s$ has reached a fixed size, one replaces $\varphi$ by
$\varphi+\mu(x'')\psi(\varphi,x_2)$ with a radial potential $\psi\approx s_1(|\cdot|^{1/2}-1)$, cut off at a distance where its Hessian is small
compared with $s_1$. The new function has $\lambda_{\max}(D^2)+\lambda_{\min}(D^2)>0$ everywhere, and its critical points are a minimum, whose
sublevel component is the island, and a saddle point of index one. (iii) The rest of the cube is divided into Whitney cubes. The sum
$\sum|Q|s_Q^{-\varepsilon}\ell_Q^{-\varepsilon/10}$ over the remaining cubes decreases by a constant factor in each generation; after
$c\log\frac1\tau$ generations the volume outside the islands is at most $C\tau^c$.

\emph{Credit.} Envelopes with a strict Hessian inequality and corrugations that preserve it come from two manuscripts of September 2026
(DOI 10.83295/duty-da3s and 10.83295/pfjx-26d3); the islands and the exhaustion of the volume are new as far as we can tell.
```
