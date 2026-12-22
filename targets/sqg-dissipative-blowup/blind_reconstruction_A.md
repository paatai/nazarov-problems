Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): dissipative SQG with a force (problem N164)

Statements: `blind_statements_A.md`, md5 afd57ce3cc98366bdff839ce6f517315. Final version, 22 December 2026 (first version saved 05:41, final 06:05 Pacific time).

## 0. Verdicts

| Claim | Verdict | Proof |
|---|---|---|
| Theorem 1 (forced blow-up, all α ∈ (0,α₀), all κ > 0) | **VALID** | Sections 2–6 |
| Theorem 1, addition (θ(0,·) = 0 without the condition on κ) | **VALID** | Section 6 |
| Lemma R (global regularity implies uniform H^m bounds) | **VALID** | Section 7 |

The proofs are complete and elementary. The manuscript of Silvestre (permitted black box 2) is **not used**: its permitted Sections 6, 7.1–7.4 and 8 were read, but the route below does not need any instability of shear flows. Only item 1 of the permitted list is used, and only in Lemma R.

**Route for Theorem 1.** θ = Σ_jθ_j, where θ_j lives at frequency N_j = N_1^{2^{j−1}} and has gradient H_j = N_j^β, β small. θ_j is a plane wave packet a_jχ_j cos(ξ_j·x) minus a much weaker wave a_jc_j cos(ξ_j^⊥·x) with the *same* wave number. The sum of two waves with |ξ| = |η| is a steady state of SQG and an eigenfunction of Λ, so neither the self-interaction nor the dissipation destroys it. The weak wave makes the origin a hyperbolic point with rate √c_j·H_j. It is so small that its C^{1,ϵ} norm is N_j^{−β+…}: it can be created, kept orthogonal to ξ_j and of equal wave number by a small force. During the time τ_j = N_j^{−y} the hyperbolic flow multiplies the wave number of the packet θ_{j+1} by at least N_j^{3.5β}. This is enough: the packet can be inserted by a force that is small in C^{1,ϵ}, and at the end it has gradient H_{j+1}. All errors are small in C^{1,ϵ} and are put into f. Dissipation is harmless since N_j^{2α}τ_{j−1} ≪ 1.

## 1. Notation and parameters

v^⊥ := (−v₂,v₁), so (v^⊥)^⊥ = −v; v̂ := v/|v|; (v⊗w)x := v(w·x). For a vector field u, (∇u)_{il} = ∂_lu_i. C denotes absolute constants (they may depend on the order of derivatives considered), never on j, α, κ, N_1.

**Exponents.** β := 10^{−4}, y := ϵ := β/40, q := β/4, A := 25β, **α₀ := y/8**. Let 0 < α < α₀.

**Scales.** N_1 is a large integer, N_{j+1} := N_j², H_j := N_j^β, H_0 := 0, τ_j := N_j^{−y}, t_1 := 0, t_{j+1} := t_j+τ_j, T := Σ_jτ_j. For N_1 large T ≤ 1 and T−t_j ≤ 2τ_j. Further

 c̄_j := (A log N_j · N_j^{y−β})², γ_j := √c̄_j·H_j = A N_j^y log N_j, γ_0 := 0, ℓ_j := N_j^{−3/4}, λ_j := N_j^{−1+q}.

Note γ_jτ_j = A log N_j, c̄_j ≤ 1, √c̄_j ≥ N_j^{−β}, and H_{j−1} = N_j^{β/2} for j ≥ 2. "N_1 large" always means: larger than a number that depends only on κ.

**Wiener norms.** For g on 𝕋² with Fourier coefficients ĝ(k), k ∈ ℤ², and s ≥ 0 let ‖g‖_s := Σ_k(1+|k|)^s|ĝ(k)|. Then

 ‖g‖_{C^{1,ϵ}} ≤ 4‖g‖_{1+ϵ}, ‖gh‖_s ≤ 2^s(‖g‖_s‖h‖_0+‖g‖_0‖h‖_s), ‖𝒰g‖_s ≤ ‖g‖_s, ‖Λ^{2α}g‖_s ≤ ‖g‖_{s+2α}. (1.1)

(For the first: ‖∇e^{ik·x}‖_∞ = |k| and |e^{ik·h}−1| ≤ 2|k|^ϵ|h|^ϵ.)

**Lemma 1 (packets).** Let χ₀ ∈ C_c^∞(ℝ²) be supported in the unit ball, B an invertible real 2×2 matrix with ‖B‖ ≤ 1, ℓ' := ‖B^{−1}‖^{−1}, χ(x) := χ₀(B^{−1}x), ξ ∈ ℝ², |ξ| ≥ 1, |ξ|ℓ' ≥ 1, g := χe^{iξ·x} (extended periodically). The constants depend only on χ₀, s, n.
(a) Σ_k|k−ξ|^s|ĝ(k)| ≤ C_sℓ'^{−s}, and ‖g‖_s ≤ C_s|ξ|^s.
(b) Let m ∈ C^∞(ℝ²∖0) be homogeneous of degree d ∈ [0,1], m(0) := 0. Then ‖m(D)g−m(ξ)g‖_s ≤ C|ξ|^{d+s}(|ξ|ℓ')^{−1}, where C depends on s and on bounds for m and ∇m on the unit circle.
(c) If moreover χ₀ = 1 near 0, then |(m(D)g)(0)−m(ξ)| ≤ C_n|ξ|^d(|ξ|ℓ')^{−n} for every n.

*Proof.* (a) ĝ(k) = (2π)^{−2}|det B| \hat χ₀(B^T(k−ξ)) with the rapidly decreasing function \hat χ₀(p) = ∫χ₀e^{−ip·x}dx. As ‖B‖ ≤ 1, (1+|B^T(k−ξ)|)^{−n} changes at most by the factor 3^n if k is replaced by a point of the unit square centred at k. So Σ_k|det B|(1+|B^T(k−ξ)|)^{−n} ≤ 3^n∫(1+|p|)^{−n}dp for n ≥ 3. Now use |k−ξ| ≤ ℓ'^{−1}|B^T(k−ξ)| and 1+|k| ≤ 2|ξ|+|k−ξ|.
(b) If |k−ξ| ≤ |ξ|/2, then |m(k)−m(ξ)| ≤ C|ξ|^{d−1}|k−ξ| and 1+|k| ≤ 3|ξ|; by (a) these k contribute at most C|ξ|^{d−1+s}ℓ'^{−1}. If |k−ξ| > |ξ|/2, then |m(k)−m(ξ)|(1+|k|)^s ≤ C|k−ξ|^{d+s} ≤ C|k−ξ|^{d+s+1}|ξ|^{−1}, and by (a) the sum is ≤ C|ξ|^{−1}ℓ'^{−d−s−1} ≤ C|ξ|^{d+s}(|ξ|ℓ')^{−1}.
(c) Let P be the Taylor polynomial of m at ξ of degree n−1. As in (b), |m(k)−P(k−ξ)| ≤ C|ξ|^{d−n}|k−ξ|^n for all k ∈ ℤ² (n ≥ 2), so |Σ_kĝ(k)(m(k)−P(k−ξ))| ≤ C|ξ|^{d−n}ℓ'^{−n}. And Σ_kĝ(k)(k−ξ)^γ = (−i∂)^γχ(0) = 0 for γ ≠ 0, = 1 for γ = 0. ∎

**Lemma 2 (cut-offs).** Let ϖ₀ ∈ C_c^∞ be supported in the ball of radius 2, 0 < L ≤ 1/2, F smooth near the ball {|x| ≤ 2L}, i ∈ {0,1,2,3}, ∂^γF(0) = 0 for |γ| < i, and |∂^γF| ≤ K L^{i−|γ|} on this ball for i ≤ |γ| ≤ 6. Then ‖ϖ₀(x/L)F‖_s ≤ CK L^{i−s} for 0 ≤ s ≤ 2.
*Proof.* By Taylor's formula |∂^γF| ≤ CKL^{i−|γ|} also for |γ| < i. So ϖ₀(z)F(Lz) = KL^iF₁(z) with F₁ bounded in C^6; its Fourier transform is O((1+|p|)^{−6}), and the sum over k is estimated as in Lemma 1(a) with B = L·Id. ∎

## 2. The construction

Fix a radial χ₀ ∈ C_c^∞(ℝ²), 0 ≤ χ₀ ≤ 1, supported in the unit ball, χ₀ = 1 on the ball of radius 1/2, a function ϖ₀ as in Lemma 2 with ϖ₀ = 1 on the unit ball, and a nondecreasing ρ ∈ C^∞(ℝ) with ρ = 0 on (−∞,0], ρ = 1 on [1,∞).

*Time profiles.* ϑ_1 := 1; ϑ_j(t) := ρ(4(t−t_{j−1})/τ_{j−1}) for j ≥ 2 (0 for t ≤ t_{j−1}, 1 for t ≥ t_{j−1}+τ_{j−1}/4); c_j(t) := c̄_jρ(4(t−t_j)/τ_j−1) (0 for t ≤ t_j+τ_j/4, c̄_j for t ≥ t_j+τ_j/2).

*First term.* ξ_1 := (N_1,0), a_1(t) := H_1N_1^{−1}exp(−N_1^{2α}t), θ_1 := a_1(t)[cos(N_1x_1) − c_1(t)cos(N_1x_2)].

*Recursion.* Let j ≥ 2 and let θ_1,…,θ_{j−1} be smooth even functions on [0,T]×𝕋². Put u_i := 𝒰θ_i, θ_{<j} := Σ_{i<j}θ_i, u_{<j} := Σ_{i<j}u_i (odd), M_i(t) := ∇u_i(t,0), M_{<j} := Σ_{i<j}M_i(t) (trace 0, smooth in t); similarly u_{≤j}, M_{≤j}. Let

- ξ_j solve dξ_j/dt = −M_{<j}(t)^Tξ_j with ξ_j(t_{j−1}) = P_j \hat ξ_{j−1}(t_{j−1}), where P_j > 0 is chosen such that |ξ_j(t_j)| = N_j (possible, since the equation is linear);
- Φ_j solve dΦ_j/dt = M_{<j}Φ_j, Φ_j(t_{j−1}) = Id; B_j := ℓ_jΦ_j; χ_j(t,x) := χ₀(B_j(t)^{−1}x); κ_j(x) := χ₀(x/λ_j);
- a_j(t) := H_jN_j^{−1}exp(−∫_{t_{j−1}}^t|ξ_j|^{2α}ds);
- θ_j := θ_j'+θ_j'', θ_j' := a_jϑ_jχ_j cos(ξ_j·x), θ_j'' := −a_jc_jκ_j cos(ξ_j^⊥·x) for t ≥ t_{j−1}, and θ_j := 0 for t ≤ t_{j−1}.

By Lemma 3 the supports lie in {|x| < 1}, so θ_j is a function on 𝕋². It is smooth on [0,T]×𝕋² and even. Finally

 θ := Σ_jθ_j, f_j := ∂_tθ_j+Λ^{2α}θ_j+u_j·∇θ_j+u_{<j}·∇θ_j+u_j·∇θ_{<j}, f := Σ_jf_j.

For t < T the sums are finite, and f = θ_t+𝒰θ·∇θ+Λ^{2α}θ.

*Plane waves.* 𝒰cos(ξ·x) = −\hat ξ^⊥sin(ξ·x), 𝒰cos(ξ^⊥·x) = \hat ξ sin(ξ^⊥·x). So a[cos(ξ·x)−c cos(ξ^⊥·x)] has at 0 the velocity gradient

 −a|ξ|(\hat ξ^⊥⊗\hat ξ + c \hat ξ⊗\hat ξ^⊥), in the basis (\hat ξ,\hat ξ^⊥): −a|ξ|·(0 c; 1 0), a hyperbolic matrix with eigenvalues ±√c·a|ξ|. (2.1)

## 3. The wave vectors

Let g_j := (d/dt)log|ξ_j| and h_j := a_jϑ_j|ξ_j|.

**Lemma 3.** If N_1 is large, then for all j ≥ 1:
(3.1) on [t_j,T]: 0.9N_j ≤ |ξ_j| ≤ 1.1N_j, 0.8H_j ≤ h_j ≤ 1.2H_j, |g_j| ≤ 20γ_{j−1};
and, for j ≥ 2, on [t_{j−1},T]:
(3.2) N_jN_{j−1}^{−101β} ≤ P_j ≤ N_jN_{j−1}^{−7β}; P_j/2 ≤ |ξ_j| ≤ 1.5N_j; |ξ_j| ≤ 2P_j if ϑ_j ≠ 1;
(3.3) ‖Φ_j‖ = ‖Φ_j^{−1}‖ ≤ N_{j−1}^{67β}; consequently L_j := max_t‖B_j‖ ≤ N_j^{−0.74}, ℓ_j' := min_t‖B_j^{−1}‖^{−1} ≥ N_j^{−0.76}, |ξ_j|ℓ_j' ≥ N_j^{0.2};
(3.4) M_j = −h_j(\hat ξ_j^⊥⊗\hat ξ_j+c_j\hat ξ_j⊗\hat ξ_j^⊥)+E_j, |E_j| ≤ N_j^{−5}, |M_{≤j}| ≤ 3H_j (for j = 1: on [0,T], with E_1 = 0).

*Proof.* Induction on j. For j = 1: ξ_1 is constant, (2.1) is exact, and N_1^{2α}T ≤ 2N_1^{2α−y} is small, as 2α < y/4. Let the lemma hold for all indices ≤ j. We prove it for j+1 on [t_j,T]; note T−t_j ≤ 2τ_j.

*The equation in the moving frame.* Let R(t) be the rotation with columns \hat ξ_j,\hat ξ_j^⊥. If ζ solves dζ/dt = −M_{≤j}^Tζ and ζ = Rp, then dp/dt = −(R^TM_{<j}^TR+R^TṘ)p−R^TM_j^TRp. The matrix R^TM_{<j}^TR+R^TṘ has trace 0, and since ξ_j = |ξ_j|Re_1 solves dξ_j/dt = −M_{<j}^Tξ_j, its first column is (−g_j,0)^T. Its remaining entry n in the upper right corner satisfies |n| ≤ 2|M_{<j}| ≤ 6H_{j−1}, because |R^TṘ| = |d\hat ξ_j/dt| ≤ |M_{<j}|. With (3.4), and writing g = g_j, h = h_j, c = c_j(t), c̄ = c̄_j,

 p_1' = g p_1+(h−n)p_2+e_1, p_2' = hc p_1−g p_2+e_2, |e_1|+|e_2| ≤ 2N_j^{−5}|p|. (3.5)

For N_1 large |g| ≤ 20γ_{j−1} ≤ γ_j/100, |g|·2τ_j ≤ 1/100, |n| ≤ H_j/100, √c̄ ≤ 1/10, and 0.8H_j ≤ h ≤ 1.2H_j.

*(i) Slope.* Let ζ = ξ_{j+1}, so p(t_j) = (P_{j+1},0), and σ := p_2/p_1. As long as p_1 > 0,

 σ' = hc−2gσ−(h−n)σ²+O(8N_j^{−5}) if |σ| ≤ 1. (3.6)

*Claim: p_1 > 0 and −N_j^{−3} ≤ σ ≤ 3√c̄ on [t_j,T].* At σ = 3√c̄ the right side is at most hc̄(1+0.08−8.8)+8N_j^{−5} < 0, since 6|g|√c̄ ≤ 0.06c̄H_j ≤ 0.08c̄h and hc̄ ≥ 0.8N_j^{−β}. For negative σ, s := −σ satisfies s' ≤ 2|g|s+1.3H_js²+8N_j^{−5} ≤ (2|g|+1)s+8N_j^{−5} while s ≤ N_j^{−3}; so s ≤ 8N_j^{−5}·2τ_j·e^{3} < N_j^{−3}/2. While these bounds hold, p_1'/p_1 is bounded, so p_1 stays positive. On [t_j,t_j+τ_j/4], where c = 0, the same argument for |σ| gives |σ| ≤ N_j^{−4}.

*(ii) Rates.* p_1'/p_1 = g+(h−n)σ+O(4N_j^{−5}) lies between −|g|−N_j^{−2} and 4γ_j. And |g_{j+1}| = |p·p'|/|p|² ≤ |g|+2.5H_j|σ|+4N_j^{−5} ≤ 8γ_j.

*(iii) Size of ξ_{j+1}.* By (ii), p_1(t) ≥ 0.9p_1(s) for t_j ≤ s ≤ t ≤ T. As p_1 ≤ |ξ_{j+1}| ≤ 1.05p_1 and |ξ_{j+1}(t_{j+1})| = N_{j+1}, this gives |ξ_{j+1}| ≤ 1.2N_{j+1} on [t_j,t_{j+1}] and |ξ_{j+1}| ≥ 0.9P_{j+1} on [t_j,T]. On [t_{j+1},T], |log(|ξ_{j+1}|/N_{j+1})| ≤ 8γ_j·2τ_{j+1} = 16A log N_j·N_j^{−y}, which is small. On [t_j,t_j+τ_j/4], |ξ_{j+1}| ≤ 2P_{j+1}, since |σ| ≤ N_j^{−4}. Finally N_{j+1} ≤ 1.05p_1(t_{j+1}) ≤ 1.05P_{j+1}e^{4γ_jτ_j} = 1.05P_{j+1}N_j^{100β}.

*(iv) Growth.* On [t_j+τ_j/2,t_{j+1}] c = c̄. Let Q := √c̄p_1+p_2. By (i), Q ≥ ½√c̄p_1 > 0. From (3.5),

 Q' = √c̄h Q+g(√c̄p_1−p_2)−√c̄n p_2+(√c̄e_1+e_2) ≥ (0.8−0.02−0.02−0.01)γ_jQ ≥ 0.7γ_jQ,

since |√c̄p_1−p_2| ≤ 2Q, |p_2| ≤ 2Q and |p| ≤ 4Q/√c̄ ≤ 4N_j^βQ. So Q(t_{j+1}) ≥ N_j^{0.35A}·½√c̄·p_1(t_j+τ_j/2) ≥ 0.4N_j^{0.35A−β}P_{j+1}, and N_{j+1} = |p(t_{j+1})| ≥ Q(t_{j+1})/2 ≥ 0.2N_j^{7.75β}P_{j+1}. This and (iii) prove (3.2).

*(v) The matrix Φ_{j+1}.* The columns of Φ_{j+1}^{−T} solve dζ/dt = −M_{≤j}^Tζ. For every solution of (3.5) let |p|_* := √c̄|p_1|+|p_2|. As c ≤ c̄, the upper right derivative of |p|_* is at most (1.25√c̄H_j+|g|+N_j^{−4})|p|_* ≤ 1.3γ_j|p|_*. So |p(t)| ≤ |p|_*(t)/√c̄ ≤ 2N_j^{β+2.6A}|p(t_j)| = 2N_j^{66β}|p(t_j)|. As det Φ_{j+1} = 1, ‖Φ_{j+1}‖ = ‖Φ_{j+1}^{−1}‖ ≤ N_j^{67β} = N_{j+1}^{33.5β}. The consequences in (3.3) follow with β = 10^{−4} and (3.2).

*(vi) Amplitude.* ∫_{t_j}^T|ξ_{j+1}|^{2α}dt ≤ 2N_{j+1}^{2α}·2τ_j = 4N_j^{4α−y} ≤ 4N_j^{−y/2}, as α < y/8. So a_{j+1} ∈ [0.99,1]H_{j+1}/N_{j+1}, and (3.1) holds for j+1.

*(vii) (3.4) for j+1.* ∂_l𝒰_i has the symbol −k_l(k^⊥)_i/|k|, homogeneous of degree 1. Apply Lemma 1(c) to θ_{j+1}' with n = 60: the relative error is C N_{j+1}^{−12}. Apply it to θ_{j+1}'' (which vanishes for t ≤ t_{j+1}) with B = λ_{j+1}Id, |ξ_{j+1}|λ_{j+1} ≥ 0.9N_{j+1}^q and n ≥ 10/q: relative error C N_{j+1}^{−10}. The main terms are (2.1). The bound of M_{≤j+1} follows by summation. ∎

## 4. Size of the pieces

By Lemma 1(a), (3.1), (3.2) and (3.3), on [t_{j−1},T] (for j = 1 on [0,T]) and for 0 ≤ s ≤ 7

 ‖θ_j‖_s+‖u_j‖_s ≤ C H_jN_j^{s−1}, hence sup_x|∇^iθ_{≤j}|+sup_x|∇^iu_{≤j}| ≤ C H_jN_j^{i−1} (1 ≤ i ≤ 7). (4.1)

Moreover θ_{<j} is even and u_{<j} is odd, so ∇θ_{<j}, u_{<j} and ∇²u_{<j} vanish at x = 0. The numbers L_jN_{j−1} ≤ N_j^{−0.24} and λ_jN_{j−1} = N_j^{−1/2+q} are ≤ 1. So Lemma 2 gives for 0 ≤ s ≤ 2 (j ≥ 2)

 ‖ϖ₀(x/L_j)(u_{<j}−M_{<j}x)‖_s ≤ C H_{j−1}N_{j−1}²L_j^{3−s}, ‖ϖ₀(x/L_j)∇θ_{<j}‖_s ≤ C H_{j−1}N_{j−1}L_j^{1−s}, ‖ϖ₀(x/λ_j)u_{<j}‖_s ≤ C H_{j−1}λ_j^{1−s}. (4.2)

(For the first one i = 3, K = C H_{j−1}N_{j−1}²; for the others i = 1 and K = C H_{j−1}N_{j−1}, K = C H_{j−1}.)

## 5. The force

**Lemma 4.** If N_1 is large, then sup_{0≤t≤T}‖f_j(t)‖_{1+ϵ} ≤ N_j^{−β/10} for all j.

*Proof.* *j = 1.* cos N_1x_1 and cos N_1x_2 are eigenfunctions of Λ with the same eigenvalue N_1, so 𝒰θ_1 = N_1^{−1}∇^⊥θ_1, u_1·∇θ_1 = 0 and ∂_t a_1 θ_1/a_1+Λ^{2α}θ_1 = 0. So f_1 = −a_1c_1'(t)cos(N_1x_2), and ‖f_1‖_{1+ϵ} ≤ C H_1N_1^ϵ c̄_1N_1^y ≤ N_1^{−β/10}.

*j ≥ 2.* f_j = 0 for t ≤ t_{j−1}. Let t ≥ t_{j−1}, φ := ξ_j·x, ψ := ξ_j^⊥·x and drop the index j of a, c, ϑ, χ, κ, ξ. Note θ_j'' ≠ 0 only if t ≥ t_j, and then ϑ = 1. "s" is used with 0 ≤ s ≤ 1+ϵ.

*(1) Linear terms of θ'.* φ and χ are transported by the linear flow: (∂_t+M_{<j}x·∇)(χcos φ) = 0. With a' = −|ξ|^{2α}a,

 ∂_tθ'+u_{<j}·∇θ'+Λ^{2α}θ' = aϑ'χcos φ + (Λ^{2α}−|ξ|^{2α})θ' + (u_{<j}−M_{<j}x)·∇θ'.

First term: |ϑ'| ≤ C N_{j−1}^y and |ξ| ≤ 2P_j ≤ 2N_jN_{j−1}^{−7β} where ϑ' ≠ 0; so its norm is ≤ C H_jN_j^{−1}N_{j−1}^yP_j^{1+ϵ} ≤ C N_{j−1}^{2β+2ϵ+y−7β} ≤ N_j^{−2β}. Second term: by Lemma 1(b), ≤ C H_jN_j^{−1}·N_j^{1+ϵ+2α}·N_j^{−0.2} ≤ N_j^{−0.1}. Third term: supp θ' ⊂ {|x| ≤ L_j}, so by (4.2) and (1.1) it is ≤ C H_{j−1}N_{j−1}²(L_j³·H_jN_j^{1+ϵ}+L_j^{2−ϵ}·H_j) ≤ C H_j²N_j·N_j^{−2.22}N_j^{1+ϵ} ≤ N_j^{−0.1}.

*(2) Self-interaction of θ'.* By Lemma 1(b), 𝒰θ' = aϑ(−χ sin φ \hat ξ^⊥+r) with ‖r‖_s ≤ C N_j^{s−0.2}. And ∇θ' = aϑ(−χ sin φ ξ+cos φ∇χ), where ‖cos φ∇χ‖_s ≤ C ℓ_j'^{−1}N_j^s ≤ C N_j^{s+0.8} by Lemma 1(a) (applied with ∇χ₀). Since \hat ξ^⊥·ξ = 0, only products with r or ∇χ remain: ‖𝒰θ'·∇θ'‖_{1+ϵ} ≤ C a²N_j^{2+ϵ−0.2} ≤ C H_j²N_j^{ϵ−0.2} ≤ N_j^{−0.1}.

*(3) Linear terms of θ''.* We have |(ac)'| ≤ C a c̄(N_j^{2α}+N_j^y), |ξ'| ≤ |M_{<j}||ξ| ≤ C H_{j−1}N_j, and ‖x κ sin ψ‖_{1+ϵ} ≤ Cλ_jN_j^{1+ϵ}. With (4.2) for u_{<j}·∇θ'' (supp κ ⊂ {|x| ≤ λ_j}),

 ‖∂_tθ''‖_{1+ϵ}+‖Λ^{2α}θ''‖_{1+ϵ}+‖u_{<j}·∇θ''‖_{1+ϵ} ≤ C a c̄N_j^{1+ϵ}(N_j^{2α}+N_j^y+H_{j−1}λ_jN_j) ≤ C H_jN_j^ϵ c̄_jN_j^{β/2+q}
 ≤ C(log N_j)²N_j^{β+ϵ+2y−2β+β/2+β/4} = C(log N_j)²N_j^{−7β/40}.

*(4) Interaction of θ' and θ''.* By Lemma 1(b) with B = λ_jId, 𝒰θ'' = −ac(κ sin ψ \hat ξ+r'') with ‖r''‖_s ≤ C N_j^{s−q}; ∇θ'' = −ac(−κ sin ψ ξ^⊥+cos ψ∇κ) with ‖cos ψ∇κ‖_s ≤ C N_j^{s+1−q}. The main terms cancel:

 (−aχ sin φ \hat ξ^⊥)·(acκ sin ψ ξ^⊥)+(−acκ sin ψ \hat ξ)·(−aχ sin φ ξ) = a²c|ξ|χκ sin φ sin ψ·(−1+1) = 0.

In all other products one factor is smaller by N_j^{−q} or N_j^{−0.2}. So

 ‖𝒰θ'·∇θ''+𝒰θ''·∇θ'‖_{1+ϵ} ≤ C a²c̄N_j^{2+ϵ−q} ≤ C(log N_j)²N_j^{2β+ϵ+2y−2β−β/4} = C(log N_j)²N_j^{−7β/40},

and ‖𝒰θ''·∇θ''‖_{1+ϵ} ≤ C a²c̄²N_j^{2+ϵ} ≤ C(log N_j)^4N_j^{2β+ϵ+4y−4β} ≤ N_j^{−β}.

*(5) u_j·∇θ_{<j}.* The part −aϑχ sin φ \hat ξ^⊥ of 𝒰θ' is supported in {|x| ≤ L_j}; by (4.2) its product with ∇θ_{<j} is ≤ C H_jN_j^ϵ·H_{j−1}N_{j−1}L_j ≤ C N_j^{2β+ϵ−0.24} ≤ N_j^{−0.1}. The part aϑr gives ≤ C H_jN_j^{ϵ−0.2}H_{j−1} ≤ N_j^{−0.1}, by (4.1). And ‖𝒰θ''·∇θ_{<j}‖_{1+ϵ} ≤ C a c̄N_j^{1+ϵ}H_{j−1} is smaller than the bound in (3).

The sum of (1)–(5) is ≤ C(log N_j)^4N_j^{−7β/40} ≤ N_j^{−β/10} for N_1 large. ∎

## 6. Proof of Theorem 1

*Regularity.* Each θ_j is smooth on the closed set [0,T]×𝕋²: all coefficients solve linear equations with smooth coefficients on [0,T], and |ξ_j| > 0. As θ_j = 0 for t ≤ t_{j−1} and t_{j−1} → T, we have θ, f ∈ C^∞([0,T)×𝕋²). Each f_j is in C([0,T];C^{1,ϵ}) and Σ_jsup_t‖f_j‖_{C^{1,ϵ}} ≤ 4Σ_jN_j^{−β/10} ≤ κ for N_1 large, by (1.1) and Lemma 4. So f ∈ C([0,T];C^{1,ϵ}) and sup_t‖f(t)‖_{C^{1,ϵ}} ≤ κ. The functions θ_j are even, 𝒰 maps even to odd functions, so f is even.

*Blow-up.* Let t_j ≤ t ≤ t_{j+1}, j ≥ 2, and x_j := (π/2)ξ_j/|ξ_j|². Then |x_j| ≤ 2/N_j < ℓ_j'/2, so χ_j = 1 near x_j and |∇θ_j'(t,x_j)| = a_j|ξ_j| ≥ 0.8H_j. Further |∇θ_j''| ≤ C c̄_jH_j, |∇θ_{<j}| ≤ C H_{j−1}, θ_{j+1} = 0 near x_j since L_{j+1},λ_{j+1} ≤ N_{j+1}^{−0.74} = N_j^{−1.48} < 1/N_j ≤ |x_j|, and θ_i(t) = 0 for i ≥ j+2. So ‖∇θ(t)‖_∞ ≥ H_j/2 for N_1 large, and

 ∫_0^T‖∇θ(t)‖_∞dt ≥ Σ_{j≥2}½H_jτ_j = Σ_{j≥2}½N_j^{β−y} = ∞. ∎

*The addition.* Near t = 0 only θ_1 is present and c_1 = 0, so θ(t,x) = a_1(t)cos(N_1x_1), a function that is defined for t < 0 as well. For N_1 large T ≤ 1/2. Put \tilde θ(t,x) := ρ(4t)a_1(t−1/2)cos(N_1x_1) for 0 ≤ t ≤ 1/2 and \tilde θ(t,x) := θ(t−1/2,x) for 1/2 ≤ t < T+1/2. Since 𝒰cos(N_1x_1)·∇cos(N_1x_1) = 0, on [0,1/2] this solves the equation with the smooth force 4ρ'(4t)a_1(t−1/2)cos(N_1x_1), and \tilde θ(0,·) = 0. All other properties are kept, except the bound of the force by κ. ∎

**Theorem 1 is VALID.** (α₀ = β/320 with β = 10^{−4}, ϵ = β/40; N_1 depends only on κ.)

## 7. Lemma R

**Lemma R is VALID**, for every α > 0. Norms are those of H^m on functions with mean value 0 (the mean value is preserved). Let A, T > 0.

*(a) Local bound.* For smooth solutions, the commutator estimate ‖∂^γ(u·∇θ)−u·∇∂^γθ‖_2 ≤ C(‖∇u‖_∞‖θ‖_{H^m}+‖∇θ‖_∞‖u‖_{H^m}), |γ| ≤ m, with u = 𝒰θ, and H²(𝕋²) ⊂ L^∞ give (d/dt)‖θ‖²_{H^m}+2‖Λ^αθ‖²_{H^m} ≤ C(‖∇θ‖_∞+‖∇𝒰θ‖_∞)‖θ‖²_{H^m} ≤ C‖θ‖³_{H^m}, as m ≥ 3. So there is T_1 = T_1(A) ∈ (0,T] with ‖θ(t)‖_{H^m} ≤ 2A for t ≤ T_1 if ‖θ₀‖_{H^m} ≤ A.

*(b) Smoothing.* Let s > m be an integer and Y := ‖θ‖²_{\dot H^s}. On [0,T_1], as in (a), Y'+2‖Λ^{s+α}θ‖² ≤ C_sA Y. By interpolation between \dot H^m and \dot H^{s+α}, ‖Λ^{s+α}θ‖² ≥ Y^{1+δ}(2A)^{−2δ} with δ := α/(s−m). So Y' ≤ C_sAY−2(2A)^{−2δ}Y^{1+δ}, hence Y(T_1) ≤ C(s,A,α,T_1): the bound does not depend on Y(0).

*(c) Stability.* Let Ψ ∈ C^∞([0,T]×𝕋²) be a solution, K := sup_t‖Ψ(t)‖_{H^{m+1}}, θ a smooth solution, w := θ−Ψ. Then w_t+𝒰θ·∇w+𝒰w·∇Ψ+Λ^{2α}w = 0, and by the same estimates (d/dt)‖w‖_{H^m} ≤ C(K+‖w‖_{H^m})‖w‖_{H^m}. So if ‖w(0)‖_{H^m} ≤ e^{−2C(K+1)T}, then ‖w‖_{H^m} ≤ 1 on [0,T]. The case w(0) = 0 (more simply in L²) shows that smooth solutions are unique.

*(d) Conclusion.* Suppose that the supremum is infinite: there are smooth data with ‖θ₀^n‖_{H^m} ≤ A, mean value 0, and t_n ∈ [0,T] with ‖θ^n(t_n)‖_{H^m} → ∞. By (a) t_n > T_1 for large n. By (b) and Rellich's theorem a subsequence of θ^n(T_1) converges in every H^s to some Ψ₀ ∈ C^∞(𝕋²) with mean value 0. By hypothesis there is a solution Ψ ∈ C^∞([0,∞)×𝕋²) with Ψ(0) = Ψ₀. By (c), applied to θ^n(T_1+·) and Ψ, ‖θ^n(T_1+t)‖_{H^m} ≤ 1+sup_{[0,T]}‖Ψ‖_{H^m} for 0 ≤ t ≤ T and large n. This contradicts ‖θ^n(t_n)‖_{H^m} → ∞. ∎

## 8. Checks

*Exponents.* `code_blind_A/check_exponents.py` verifies all power counts of Sections 3–6 in exact rational arithmetic (all hold; the smallest margin is the final one, −7β/40 < −β/10).

*Signs and error sizes* (`check_fft.py`, FFT on the torus): (2.1) holds to 5·10^{−14} for ξ = (3,4), with eigenvalues ±√c|ξ|; 𝒰θ·∇θ = 0 for two waves of equal wave number (7·10^{−13}) and not for different ones; the interaction term of (4) in Lemma 4, divided by c|ξ|, decreases like 1/(|ξ|λ) while the single terms stay of size 1; the self-interaction of a packet decreases at least like 1/(|ξ|ℓ). For a packet χcos(mx_1) in the flow of cos x_1−¼cos x_2 (linearized SQG) the local wave vector at 0 follows m(cosh(t/2), ½sinh(t/2)): growth 1.049, 1.204, 1.392, 1.590 against 1.039, 1.157, 1.358, 1.651 at t = 0.5,…,2 for m = 40, with larger deviations for m = 20. This confirms the direction of the hyperbolic stretching.

*Lemma 3* (`check_ode.py`): the cascade of the equations (3.5), four levels, for larger toy exponents (the true ones need log N_1 of order 10^7). The slope σ stays in [0,√c̄_j], log(N_{j+1}/P_{j+1}) and log‖Φ_{j+1}‖ lie in the proved ranges, |ξ_{j+1}| is constant after t_{j+1} up to 2·10^{−3} for j = 1 and 3·10^{−8} for j = 2.

*Special cases.* (i) If the weak wave is omitted (c_j = 0), the flow of θ_j is a pure shear; it stretches only linearly, by a factor ≤ CH_jτ_j, and the insertion of the next packet would need a force of C^{1,ϵ} norm at least cH_{j+1}N_{j+1}^ϵ/(τ_j(H_jτ_j)^{1+ϵ}), which is at least c if H_{j+1} ≥ H_j. So the weak wave is essential for this scheme. (ii) The force cannot create the packet with its final wave number: ‖θ_j‖_{C^{1,ϵ}} is of size H_jN_j^ϵ → ∞. (iii) Conservation laws are not violated: ‖θ_j‖_∞ ≤ 2H_j/N_j is created by the force and never grows; only the wave number grows.

## 9. Remarks

(a) *Black boxes.* Theorem 1 is proved here without any result of the manuscript of Silvestre and without Lemma R. So it does not depend on unrefereed work.

(b) *Where α < α₀ is used.* Only in Lemma 3(vi) (the packet must not be damped while it is stretched, N_{j+1}^{2α}τ_j ≪ 1) and in the term N_j^{2α} of Lemma 4(3), which is smaller than N_j^y.

(c) *Corrections to the statements:* none are needed. In Lemma R the restriction α < 1/2 is not needed (the proof works for every α > 0).

(d) *Not claimed.* Nothing follows for f = 0: the force is used at every step (insertion of the packets, upkeep of the weak waves).

## 10. Literature (searched after the proofs were written, from 05:54 Pacific time)

arXiv searches for SQG or quasi-geostrophic with force, blow-up, singularity, supercritical, hypodissipative, and for the authors of the multi-layer constructions. I found no paper with Theorem 1. Closest:

* Córdoba–Martínez-Zoroa–Zheng, arXiv:2407.06776: blow-up for the 3D hypodissipative Navier–Stokes equations, dissipation of small order, with a force in L^1_tC_x^{1,ϵ} ∩ L^∞_tL^2_x (Theorem 1). Same type of statement for another equation.
* Córdoba–Domínguez–Lucas-Manchón–Martínez-Zoroa, arXiv:2608.17192: blow-up for the inviscid generalized SQG equation with velocity more singular than θ by γ ∈ (0,1) derivatives and a force in L^1_tH^κ. The authors state that SQG itself (γ = 0) is out of the scope of their approach: they use the linear stretching by a shear, and "at γ = 0 the growth becomes too slow to give finite time blow-up". This agrees with item (i) of Section 8; the weak orthogonal wave used here turns the shear into a hyperbolic flow and gives exponential growth.
* L. Silvestre's manuscript (December 2026; home page file, md5 bac21976bf7f10e9092c22ad02768911): only the permitted Sections 6, 7.1–7.4 and 8 were read; not used.

I did not find any discussion of forced dissipative SQG with a force in C([0,T];C^{1,ϵ}). No text from an older copy of this repository was met. No hints or roadmap file was opened.
