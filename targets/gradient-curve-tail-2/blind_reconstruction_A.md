Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `gradient-curve-tail-2` (problem N064)

Files read: the rules file, `blind_statements_A.md` of this target, and the published sources listed in Section 6. Nothing else of the repository.

## Verdict table

| Claim | Verdict | Remark |
|---|---|---|
| Theorem 1: P{ℓ_z > R} ≤ exp(−cR^{4/3}/(log R)³), R ≥ R_0 | VALID | Complete proof below, with a better power of the logarithm: P{ℓ_z > R} ≤ exp(−cR^{4/3}/(log R)^{1/3}) |
| Corollary 2: Λ(R)/R → ∞ | VALID | Immediate from Theorem 1 |

**Theorem 1⁺ (what is proved here).** There are absolute constants c > 0, R_0 with P{ℓ_z > R} ≤ exp(−cR^{4/3}(log R)^{−1/3}) for all z ∈ ℂ and R ≥ R_0. (One can take c = 1/20.)

Since (log R)^{−1/3} ≥ (log R)^{−3}, this contains Theorem 1.

## 0. Notation and the three facts used about the flow

D(a,t) is the open disc, D̄(a,t) the closed disc, 𝒵 the zero set of f, H¹ the length (one-dimensional Hausdorff measure). For w ∈ ℂ put
 f_w(ζ) = f(w + ζ) e^{−ζw̄ − |w|²/2}. (0.1)
Then log|f_w(ζ)| − ½|ζ|² = U(w + ζ), and f_w is again a Gaussian entire function (it is a Gaussian analytic function with covariance e^{ζη̄}; this is the translation invariance quoted in the setting). Write f_w(ζ) = Σ_k ζ_k^{(w)}ζ^k/√(k!); for each fixed w the ζ_k^{(w)}, k ≥ 0, are independent N_C(0,1). (For different w they are dependent. Only union bounds over w are used below, so no independence for different w is needed.)

(F1) Γ_z ends at a_z after the time τ_z, a.s. for fixed z.
(F2) P{τ_z > t} = e^{−2t} for t ≥ 0. (Source, Section 12.2. *Derivation from Theorem 1.2 of the source:* let B_t(a) be the set of points of the basin B(a) with τ > t. The time-t map of the flow is a bijection of B_t(a) onto B(a)∖{a}: the backward trajectory of a point of B(a)∖{a} stays in the bounded set B(a), U grows along it, so it stays away from 𝒵 where ∇U is unbounded, and it exists for all times. Since div(−∇U) = 2 off 𝒵, the Jacobian is e^{2t}. So area B_t(a) = πe^{−2t}. The mass transport z ↦ a_z and translation invariance give P{τ_0 > t} = E Σ_{a∈𝒵∩[0,1)²} area B_t(a) = (1/π)·πe^{−2t}.)
(F3) Along the flow dU/dτ = −|∇U|² and d(length)/dτ = |∇U|.

By translation invariance let z = 0.

**Parameters.** R is large, L = log R,
 K = R^{2/3}L^{1/3}, s = R^{−1/2}.
All inequalities "for large R" below hold for R ≥ R_0 with an absolute R_0.

## 1. The high part of the curve: U ≥ −K

Let Z(τ), 0 ≤ τ < τ_0, be the trajectory from 0, and σ = inf{τ ≥ 0 : U(Z(τ)) ≤ −K} < τ_0 (U → −∞ at the zero a_0). Let Γ¹ = Z([0,σ]) and Γ² = Z([σ,τ_0)) ∪ {a_0}, b = Z(σ). If U(0) ≤ −K, then σ = 0, b = 0. By (F3) and the Cauchy–Schwarz inequality, if σ > 0,
 length(Γ¹) = ∫_0^σ|∇U|dτ ≤ (σ∫_0^σ|∇U|²dτ)^{1/2} = (σ(U(0) + K))^{1/2}. (1.1)
Let E_1 = {U(0) > L} = {|ζ_0| > R}, P(E_1) = e^{−R²}. Let E_2 = {τ_0 > R²/(8K)}, P(E_2) = e^{−R²/(4K)} = exp(−¼R^{4/3}L^{−1/3}) by (F2). Off E_1 ∪ E_2, since L ≤ K, length(Γ¹) ≤ (R²/(8K)·2K)^{1/2} = R/2. So

**(1.2)** If ℓ_0 > R and E_1 ∪ E_2 does not occur, then Γ² ⊂ {U ≤ −K} (with U(a_0) = −∞) has length > R/2 and starts at a point b ∈ D̄(0,R/2).

No union bound is needed in this part, because the starting point 0 is fixed.

## 2. Reduction of the low part to small discs

Let Λ = sℤ[i] ∩ D(0,R). Then #Λ ≤ C(R/s)² = CR³, and there is λ ∈ Λ with |b − λ| ≤ s/√2. There are two cases.

*Case A (tiny disc): Γ² ⊂ D̄(λ,2s).* Then D̄(λ,2s) contains an arc of a gradient curve of U with length > R/2.

*Case B: Γ² ⊄ D̄(λ,2s).* Then the part of Γ² from b to the first point on ∂D(λ,2s) is a compact connected set E ⊂ D̄(λ,2s) with diam E ≥ 2s − s/√2 ≥ s and U ≤ −K on E.

For each λ I show that Case A and Case B are contained in explicit measurable events that depend only on the coefficients ζ_k^{(λ)}, whose probabilities do not depend on λ. So for the estimates let λ = 0, and write ζ_k for ζ_k^{(0)}. Let
 E_3 = {there is k ≥ 0 with |ζ_k| > R2^k}, P(E_3) ≤ Σ_k exp(−R²4^k) ≤ 2e^{−R²}.

## 3. Case B: a deep connected set of diameter ≥ s

**Lemma 1.** Let R ≥ R_0. If E_3 does not occur and there is a compact connected set E ⊂ D̄(0,2s) with diam E ≥ s and U ≤ −K on E, then the event E_4 = {|ζ_k| ≤ e^{−K/4} for all 0 ≤ k ≤ m}, m = ⌊K/(8L)⌋, occurs. Moreover P(E_4) ≤ exp(−K²/(16L)) = exp(−R^{4/3}L^{−1/3}/16).

*Proof.* On E, |f(z)| ≤ e^{−K+2s²} ≤ 2e^{−K}. Let n = ⌈8K/L⌉, f = p + t, p = Σ_{k≤n}. For |z| ≤ 2s, off E_3 and with 4s ≤ R^{−1/4},
 |t(z)| ≤ Σ_{k>n}R2^k(2s)^k ≤ 2R·R^{−(n+1)/4} ≤ 2Re^{−2K} ≤ e^{−K}.
So |p| ≤ 3e^{−K} on E. A connected compact set has logarithmic capacity ≥ diam/4 (Ransford, *Potential Theory in the Complex Plane*, Theorem 5.3.2), so cap E ≥ s/4. By the Bernstein–Walsh inequality (same book, Theorem 5.5.7) |p(z)| ≤ max_E|p|·e^{n g_E(z)}, and for |z| ≤ 2s, g_E(z) ≤ log(4s) − log cap E ≤ log 16. (If z is in a bounded component of ℂ∖E, use the maximum principle.) Hence
 max_{|z|≤2s}|p| ≤ 3·16^n e^{−K} ≤ e^{−K/2},
since n log 16 + log 3 ≤ K/2 for large R. By Cauchy's inequalities |ζ_k| ≤ √(k!)(2s)^{−k}e^{−K/2} for k ≤ n. For k ≤ m we have √(k!) ≤ k^{k/2} ≤ R^{k/2}, (2s)^{−k} ≤ R^{k/2} and R^k = e^{kL} ≤ e^{K/8}, so |ζ_k| ≤ e^{−3K/8} ≤ e^{−K/4}. This is E_4. Finally P{|ζ_k| ≤ t} ≤ t² and independence of the ζ_k give P(E_4) ≤ (e^{−K/2})^{m+1} ≤ e^{−K²/(16L)}, because m + 1 ≥ K/(8L). ∎

(Heuristic check: E_4 is the event that f is almost divisible by z^m, i.e. about K/L zeros in a disc of radius R^{−1/2}.)

## 4. Case A: a long curve in a tiny disc

This is the case that needs a deterministic bound for the length of gradient curves. The method is the comparison with the "talweg" (D. D'Acunto, K. Kurdyka); zeros are counted by Jensen's formula on complex lines through a point where the relevant function is not small.

**4.1 The talweg function.** Off 𝒵 let g = f'/f − z̄. Then ∇U = U_x + iU_y = ḡ and |∇U|² = |g|². With G = (f'/f)' = (f''f − f'²)/f², ∇(|g|²) = 2∂_{z̄}(gḡ) = 2(−ḡ + gḠ). So
 J := det(∇U, ∇|∇U|²) = Im(g·2(−ḡ + gḠ)) = 2 Im(g²Ḡ).
Put
 H(z) = Im[ (f' − z̄f)²·conj(f''f − f'²) ] = ½|f|⁴J.
H is real-analytic on all of ℂ. Off 𝒵: H(z) = 0 if and only if ∇U and ∇|∇U|² are linearly dependent at z.

**Lemma 2 (deterministic).** Let B̄ = D̄(0,2s), H ≢ 0, Σ = {z ∈ B̄ : H(z) = 0}. Every arc γ ⊂ B̄ of a gradient curve of U satisfies length(γ) ≤ H¹(Σ) + 4πs.

*Proof.* We may delete the end point of γ if it is a zero of f. Along γ the function U is strictly monotone; let (t_0,t_1) be the interior of its range. For a.e. t (Sard's theorem) t is a regular value of U on ℂ∖𝒵. For such t ∈ (t_0,t_1) let m(t) > 0 be the minimum of |∇U| on the set B̄ ∩ {U = t}, which is compact and nonempty, and let x_t be a minimum point. Changing variables, dt = −|∇U|²dτ, so
 length(γ) = ∫_{t_0}^{t_1} dt/|∇U(γ at level t)| ≤ ∫_{t_0}^{t_1} dt/m(t). (4.1)
If |x_t| < 2s, then |∇U|² restricted to the smooth curve {U = t} has a local minimum at x_t, so ∇|∇U|² is parallel to ∇U at x_t, and H(x_t) = 0. So x_t ∈ T := (Σ ∪ ∂B̄)∖𝒵 for a.e. t. The zero set in a compact disc of a real-analytic function H ≢ 0 of two real variables is a finite union of points and of analytic arcs of finite length. So T is rectifiable, and the area formula for U on T with the weight 1/|∇U| gives
 H¹(T) ≥ ∫_{T∖{∇U=0}} |∂_TU|/|∇U| dH¹ = ∫_ℝ Σ_{x∈T, U(x)=t, ∇U(x)≠0} 1/|∇U(x)| dt ≥ ∫_{t_0}^{t_1} dt/m(t).
With (4.1), length(γ) ≤ H¹(T) ≤ H¹(Σ) + 4πs. ∎

**Lemma 3 (length of Σ).** Let c_1 = 20s, c_2 = 20is, 80s ≤ 1, H(c_1) ≠ 0 ≠ H(c_2), and M_j = max_{D̄(0,1)}|f^{(j)}|, M_* = (M_1 + M_0)²(M_2M_0 + M_1²). Then
 H¹(Σ) ≤ 10s·( log(M_*/|H(c_1)|) + log(M_*/|H(c_2)|) ).

*Proof.* Fix i and a direction θ. For real t put z(t) = c_i + te^{iθ}. For real t, H(z(t)) = (1/2i)(A(t)B*(t) − A*(t)B(t)), where A(t) = (f'(z(t)) − (c̄_i + te^{−iθ})f(z(t)))² and B(t) = f''(z(t))f(z(t)) − f'(z(t))² are entire functions of t ∈ ℂ, and A*(t) = conj A(t̄), B*(t) = conj B(t̄). So t ↦ H(z(t)) extends to an entire function h_θ(t), h_θ(0) = H(c_i) for every θ, and |h_θ(t)| ≤ M_* for |t| ≤ 60s, since |c_i| + 60s ≤ 1. By Jensen's formula the number of zeros of h_θ in |t| ≤ 22s is at most N_i := log(M_*/|H(c_i)|), because 22e < 60. This bound is uniform in θ.
 For x ∈ B̄, let π_i(x) be the argument of x − c_i. |x − c_i| ≤ 22s, and the direction of x − c_1 (of x − c_2) differs from −1 (from −i) by an angle at most arcsin(1/10). ∇π_i(x) is normal to x − c_i and has length 1/|x − c_i|. So for every unit vector e, |e·∇π_1(x)| + |e·∇π_2(x)| ≥ (1 − 4 sin(½arcsin(1/10)))/(22s) ≥ 1/(44s). Integrating over the arcs of Σ (isolated points do not matter) and using the change of variables θ = π_i(x),
 H¹(Σ) ≤ 44s Σ_i ∫_Σ|∂_Σπ_i|dH¹ = 44s Σ_i ∫_{π_i(B̄)} #(Σ ∩ {x : π_i(x) = θ}) dθ ≤ 44s·2arcsin(1/10)·(N_1 + N_2) ≤ 10s(N_1 + N_2). ∎

**Lemma 4 (H is not small at a fixed point).** For every c ∈ ℂ and 0 < t < 1, P{|H(c)| ≤ t} ≤ 4t^{1/4}.

*Proof.* By (0.1) f(c+ζ) = f_c(ζ)e^{ζc̄+|c|²/2}. The function g and G of f at c + ζ are those of f_c at ζ, so H_f(c) = |f(c)|⁴J/2 = e^{2|c|²}H_{f_c}(0), and |H_f(c)| ≥ |H_{f_c}(0)|. As f_c is a Gaussian entire function, it is enough to take c = 0. There f(0) = ζ_0, f'(0) = ζ_1, f''(0) = √2ζ_2, so
 H(0) = Im[ζ_1²·conj(√2ζ_2ζ_0 − ζ_1²)] = √2 Im(ζ_1²ζ̄_0ζ̄_2).
Given ζ_0, ζ_1, this has the law of √2|ζ_1|²|ζ_0|X with X ~ N(0,½). Now P{|ζ_1|² ≤ t^{1/4}} ≤ t^{1/4}, P{|ζ_0| ≤ t^{1/4}} ≤ t^{1/2}, P{|X| ≤ t^{1/2}} ≤ 2t^{1/2}/√π, and if none of these events occurs, then |H(0)| > t. ∎

**Lemma 5.** Let E_5 = {|H(c_1)| ≤ exp(−R^{4/3}) or |H(c_2)| ≤ exp(−R^{4/3})}. Then P(E_5) ≤ 8exp(−R^{4/3}/4), and for R ≥ R_0, if neither E_3 nor E_5 occurs, every arc of a gradient curve of U in D̄(0,2s) has length < R/2.

*Proof.* The probability is bounded by Lemma 4. Off E_3, M_j ≤ Σ_kR2^kk²/√(k!) ≤ CR for j = 0,1,2, so M_* ≤ CR⁴. Off E_5, log(M_*/|H(c_i)|) ≤ R^{4/3} + 5 log R ≤ 2R^{4/3}. By Lemmas 2 and 3, the length is at most 40sR^{4/3} + 4πs = 40R^{5/6} + 4πR^{−1/2} < R/2. ∎

The exponent of s matters only here: any s = R^{−κ} with fixed κ > 1/3 works.

## 5. End of the proof

By (1.2), Section 2, Lemma 1 and Lemma 5, up to a null set,
 {ℓ_0 > R} ⊂ E_1 ∪ E_2 ∪ ⋃_{λ∈Λ}( E_3^{(λ)} ∪ E_4^{(λ)} ∪ E_5^{(λ)} ),
where the upper index means that the event is formed with the coefficients ζ_k^{(λ)} of f_λ. All events on the right are measurable; the existence of curves or connected sets is used only on the left side of inclusions, so there is no measurability problem. Hence, for R ≥ R_0,
 P{ℓ_0 > R} ≤ e^{−R²} + exp(−¼R^{4/3}L^{−1/3}) + CR³( 2e^{−R²} + exp(−(1/16)R^{4/3}L^{−1/3}) + 8exp(−¼R^{4/3}) ) ≤ exp(−(1/20)R^{4/3}(log R)^{−1/3}).
This proves Theorem 1⁺, hence Theorem 1. Corollary 2: Λ(R)/R ≥ cR^{1/3}(log R)^{−3} → ∞ (indeed ≥ cR^{1/3}(log R)^{−1/3}). ∎

**Where the exponents come from.** The curve needs length ~R at height ≥ −K: cost of time R²/K. Or it goes below −K along a connected set of diameter at least a power of 1/R: cost K²/log R. Equality at K³ = R² log R gives R^{4/3}(log R)^{−1/3}. The third possibility, a long curve in a tiny disc, needs complexity ≥ R/s and costs a power R^{4/3} as soon as s ≤ R^{−1/3−ε}.

## 6. Literature

- F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, GAFA 17 (2007), arXiv:math/0510654v3. Read: Theorems 1.2–1.5, Sections 8 and 12.2 (Question 12.2 and the formula P{τ_z > t} = e^{−2t}). The length and area estimate of Section 8 and the threshold at a negative level of U in Section 8.2 are close to Section 1 above; there the threshold gives the exponent 8/5 for the distance |z − a_z|. The length ℓ_z is only mentioned in the question.
- D. D'Acunto, K. Kurdyka, *Bounding the length of gradient trajectories*, Ann. Polon. Math. 127 (2021), 13–50: the talweg method for polynomials and definable functions. Not needed as a black box; Lemma 2 is self-contained.
- T. Ransford, *Potential Theory in the Complex Plane*, Theorems 5.3.2 and 5.5.7.

I found no published bound for P{ℓ_z > R}. Theorem 1.5 of the source bounds the distance |z − a_z|, not the length, and Theorem 1.4 bounds only curves that travel far.

*Match with the question of the sheet.* Theorem 1 supplies the missing step "is Λ(R)/R → ∞?": yes. The order of Λ(R) stays open: between R^{4/3}(log R)^{−1/3} (this file) and R^{3/2+o(1)} (quoted in the statement file, not checked here).
