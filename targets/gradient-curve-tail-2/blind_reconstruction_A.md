Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `gradient-curve-tail-2` (problem N064)

Files read: the rules file, `blind_statements_A.md` of this target, and the published sources listed in Section 6. Nothing else of the repository.

## Verdict table

| Claim | Verdict | Remark |
|---|---|---|
| Theorem 1: P{ℓ_z > R} ≤ exp(−cR^{4/3}/(log R)³), R ≥ R_0 | VALID | Complete proof below, with a better power of the logarithm: P{ℓ_z > R} ≤ exp(−cR^{4/3}/(log R)^{1/3}) |
| Corollary 2: Λ(R)/R → ∞ | VALID | Immediate from Theorem 1 |
| *Supplement (not claimed in the statement file)*: P{ℓ_z > R} ≤ exp(−cR^{3/2}/(log R)^{5/2}) | PROVED here, Part II | Exponent 3/2 instead of 4/3. With the lower bound exp(−R^{3/2+o(1)}) quoted in the statement file this gives Λ(R) = R^{3/2+o(1)} |

The report has two parts. Part I (Sections 0–5) is a short complete proof of the two claims. Part II (Sections 7–11) is a longer proof of the stronger bound; the verdicts on the claims do not depend on it.

**Theorem 1⁺ (what is proved here).** There are absolute constants c > 0, R_0 with P{ℓ_z > R} ≤ exp(−cR^{4/3}(log R)^{−1/3}) for all z ∈ ℂ and R ≥ R_0. (One can take c = 1/20.)

Since (log R)^{−1/3} ≥ (log R)^{−3}, this contains Theorem 1.

# Part I. Proof of the claims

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

**Where the exponents come from.** The curve needs length ~R at height ≥ −K: cost of time R²/K. Or it goes below −K along a connected set of diameter at least a power of 1/R: cost K²/log R. Equality at K³ = R² log R gives R^{4/3}(log R)^{−1/3}. The third possibility, a long curve in a tiny disc, needs complexity ≥ R/s and costs a power R^{4/3} as soon as s ≤ R^{−1/3−ε}. The estimate K² for the low part is wasteful, because a curve of length R cannot stay in a disc of bounded size without many zeros of f nearby; this is used in Part II.

## 6. Literature

- F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, GAFA 17 (2007), arXiv:math/0510654v3. Read: Theorems 1.2–1.5, Sections 8 and 12.2 (Question 12.2 and the formula P{τ_z > t} = e^{−2t}). The length and area estimate of Section 8 and the threshold at a negative level of U in Section 8.2 are close to Section 1 above; there the threshold gives the exponent 8/5 for the distance |z − a_z|. The length ℓ_z is only mentioned in the question.
- D. D'Acunto, K. Kurdyka, *Bounding the length of gradient trajectories*, Ann. Polon. Math. 127 (2021), 13–50: the talweg method for polynomials and definable functions. Not needed as a black box; Lemma 2 is self-contained.
- T. Ransford, *Potential Theory in the Complex Plane*, Theorems 5.3.2 and 5.5.7.

I found no published bound for P{ℓ_z > R}. Theorem 1.5 of the source bounds the distance |z − a_z|, not the length, and Theorem 1.4 bounds only curves that travel far.

*Match with the question of the sheet.* Theorem 1 supplies the missing step "is Λ(R)/R → ∞?": yes. Theorem 1 itself leaves the order of Λ(R) open. Theorem 2⁺ of Part II together with the lower bound for the probability quoted in the statement file (which I did not check) would give Λ(R) = R^{3/2+o(1)}, i.e. the answer to Question 12.2 on the level of exponents.

# Part II. A stronger bound: the exponent 3/2

**Theorem 2⁺.** There are absolute constants c > 0 and R_0 such that P{ℓ_z > R} ≤ exp(−cR^{3/2}(log R)^{−5/2}) for all z ∈ ℂ and R ≥ R_0.

*Idea.* As in Part I, a long curve must descend to the level −K, or time is lost: cost R²/K. The new point is a local estimate for the length: because ΔU = −2 off 𝒵, the set {|∇U| ≤ δ} is a thin strip near curves, so its image under U is short, and U is monotone along the curve. This gives length ≤ C(1 + number of zeros nearby)·(log R)⁴ in a unit disc (Lemma 7). So a piece of length R/2 on the level ≤ −K visits unit discs with (number of discs) + (number of zeros in them) ≥ R/(log R)⁴, and every such disc and every such zero costs K up to a logarithm. Total cost KR/(log R)⁵. The choice K = R^{1/2}(log R)^{5/2} gives the theorem.

## 7. Set-up

L = log R, K = R^{1/2}L^{5/2}, ν = counting measure of 𝒵, Λ = ℤ[i] ∩ D(0,R+1), D_λ = D(λ,1). The discs D_λ, λ ∈ ℤ[i], cover ℂ. C, c are absolute constants that may change; "for large R" is as before. f_λ and ζ_k^{(λ)} are as in (0.1). E_1 = {U(0) > L}, E_2 = {τ_0 > R²/(8K)}, and P(E_1) + P(E_2) = e^{−R²} + exp(−¼R^{3/2}L^{−5/2}).

As in Section 1: if ℓ_0 > R and E_1 ∪ E_2 does not occur, then the part Γ² of the trajectory below the level −K has length > R/2, starts in D̄(0,R/2), and τ_0 ≤ R²/(8K) ≤ R^{3/2}. Let Γ³ be the initial arc of Γ² of length exactly R/2. Then
 Γ³ ⊂ D̄(0,R) ∩ {U ≤ −K}, Γ³ ∩ 𝒵 = ∅, the flow spends on Γ³ a time ≤ R^{3/2}. (7.1)
In particular the part of Γ³ where |∇U| < R^{−3} has length ≤ R^{−3/2} ≤ 1.

*Good event.* 𝒢: for all λ ∈ Λ, |ζ_k^{(λ)}| ≤ R(k+1) for all k ≥ 0, and |ζ_0^{(λ)}| ≥ e^{−R²}. P(𝒢^c) ≤ CR²·3e^{−R²}. On 𝒢, for λ ∈ Λ and t ≥ 0,
 M_t := max_{|z|≤t}|f_λ| ≤ CR(1+t)⁴e^{t²/2} (Cauchy–Schwarz), |f_λ(0)| ≥ e^{−R²}, (7.2)
and by Jensen's formula f_λ has at most N_8 ≤ log₂(M_16/|f_λ(0)|) ≤ 2R² zeros in D(0,8).

## 8. The local length estimate

**Lemma 6.** Let F = (f'/f)' and let D_0 = D(z_0,ϱ) contain no zero of f. Suppose |F(z) − F(z_0)| ≤ ¼(1 + |F(z_0)|) for z ∈ D_0. Then for every δ > 0 and every gradient curve Γ of U (or arc of it)
 length(Γ ∩ D_0 ∩ {δ/2 < |∇U| ≤ δ}) ≤ 252ϱ.

*Proof.* In D_0 the Hessian of U is D²U = M(F) − Id, where M(F) is the Hessian of Re φ, φ'' = F; M(F) is symmetric with trace 0, eigenvalues ±|F|, and F ↦ M(F) is real-linear. So with a = 1 + |F(z_0)|, D²U(z_0) has the eigenvalue −a, ‖D²U(z_0)‖ = a, and ‖D²U(z) − D²U(z_0)‖ = |F(z) − F(z_0)| ≤ a/4 in D_0. Choose coordinates such that (0,1) is an eigenvector for −a. In D_0: ∂₂₂U ≤ −¾a, ‖D²U‖ ≤ (5/4)a.
 Let W = {z ∈ D_0 : |∇U| ≤ δ}. Claim: |U(W)| ≤ 126ϱδ (Lebesgue measure). Let W ≠ ∅. Then |∇U| ≤ δ + (5/2)aϱ in D_0. If δ ≥ aϱ, the oscillation of U on D_0 is at most 2ϱ·(7/2)δ, which proves the claim. Let δ < aϱ. Cover the projection of D_0 to the first axis by at most 2ϱa/δ + 1 ≤ 3ϱa/δ intervals X of length δ/a. Let z = (x,y), z' = (x',y') ∈ W, x, x' ∈ X, y' > y. The segment [z,z'] lies in D_0, so −2δ ≤ ∂₂U(z') − ∂₂U(z) ≤ (5/4)a·(δ/a) − ¾a(y' − y). Hence y' − y ≤ (13/3)δ/a, |z − z'| ≤ 5.4δ/a, and |U(z) − U(z')| ≤ 5.4(δ/a)·(δ + (5/4)·5.4δ) ≤ 42δ²/a. So |U(W)| ≤ (3ϱa/δ)·42δ²/a = 126ϱδ.
 Let Z(τ) be the parametrization of Γ and Θ = {τ : Z(τ) ∈ D_0, δ/2 < |∇U(Z(τ))| ≤ δ}. As U∘Z is strictly monotone with derivative −|∇U|², the length in question is ∫_Θ|∇U|dτ ≤ (2/δ)∫_Θ|∇U|²dτ = (2/δ)|U(Z(Θ))| ≤ (2/δ)|U(W)| ≤ 252ϱ. ∎

Note that Γ may visit D_0 many times, and that no non-degeneracy of f is needed.

**Lemma 7.** On 𝒢, for every λ ∈ Λ, with n_λ = ν(D(λ,4)),
 length(Γ³ ∩ D_λ ∩ {|∇U| ≥ R^{−3}}) ≤ C(1 + n_λ)L⁴.

*Proof.* Translate λ to 0; f stands for f_λ, and n for n_λ. We cover [−1,1]² ⊃ D(0,1) up to 𝒵 by dyadic squares to which Lemma 6 applies.

*Step 1 (a subharmonic function).* Let P(z) = ∏(z − a_i), over the n zeros of f in D(0,4). f = Pf̃ with f̃ zero-free in D(0,4), so FP² = P''P − P'² + P²(f̃'/f̃)' is analytic in D(0,4), and
 w = log(|P|² + |FP²|) is subharmonic in D(0,4), ψ := log(1 + |F|) = w − 2log|P| off the zeros.
 Upper bound: choose r_1 ∈ (3.7,3.9) such that the circle |z| = r_1 has distance ≥ 0.1/(N_8+1) from the zeros. Differentiate the Poisson–Jensen formula in D(0,8) twice. For |z| ≤ 4 it gives
 |f'/f(z)| ≤ Σ_{|a|<8}|z − a|^{−1} + CN_8 + C∫|log|f(8e^{iθ})||dθ, |F(z)| ≤ Σ_{|a|<8}|z − a|^{−2} + CN_8 + C∫|log|f(8e^{iθ})||dθ, (8.1)
 and ∫|log|f(8e^{iθ})||dθ ≤ 4π log⁺M_8 + 2πR² ≤ CR² by (7.2) and Jensen's inequality. So |F| ≤ CR⁶ on |z| = r_1, and w ≤ 2n log 8 + 6L + C ≤ B := C(n + L) on D_1 := D(0,r_1).
 Lower bound: P is monic, so max_{D̄(0,1)}|P| ≥ 1 and there is a point z_*, |z_*| ≤ 1, with w(z_*) ≥ 2log|P(z_*)| ≥ 0.
 Let μ = Δw/2π, and let g be the Green function of D_1. By the Riesz decomposition w = h_1 − ∫_{D_1}g(·,ζ)dμ(ζ), h_1 ≤ B harmonic, h_1(z_*) ≥ 0. So ∫g(z_*,ζ)dμ(ζ) ≤ B, and μ(D(0,3)) ≤ CB, since g(z_*,ζ) is bounded from below by a positive absolute constant for |z_*| ≤ 1, |ζ| ≤ 3. Let μ_2 = μ|_{D(0,3)} + 2Σ_{|a_i|<3}δ_{a_i}, total mass |μ_2| ≤ C(n + L). Then in D(0,3)
 ψ(z) = ∫_{D(0,3)}log|z − ζ|d(μ − 2Σ_{|a_i|<3}δ_{a_i})(ζ) + h_2(z), h_2 harmonic in D(0,3), |∇h_2| ≤ C_1(n + L) on D(0,2). (8.2)
 (h_2 is the sum of h_1, of −∫_{D(0,3)}(g(z,ζ) + log|z−ζ|)dμ(ζ), which has a smooth kernel, of −∫_{3≤|ζ|<r_1}g(z,ζ)dμ(ζ), and of −2Σ_{|a_i|≥3}log|z − a_i|. The gradients of h_1 and of the third term are estimated by Harnack's inequality for the positive harmonic functions B − h_1 on D_1 and g(·,ζ) on D(0,3): the value of the first one at z_* is ≤ B, and the values of the second ones at z_*, integrated in dμ(ζ), give ≤ B.)

*Step 2 (quiet squares).* Let Q ⊂ [−1,1]² be a dyadic square with side s = 2^{−k} and centre z_Q, k ≥ 0. Let η > 0 be a small absolute constant. Q is *quiet* if
 (Q1) sC_1(n + L) ≤ η, (Q2) Σ_{j≥0}2^{−j}μ_2(D(z_Q,2^js)) ≤ η.
 *Claim. If Q is quiet, then D(z_Q,4s) contains no zero of f, and |F(z) − F(z')| ≤ ¼(1 + |F(z')|) for z, z' ∈ D(z_Q,2s).*
 Let J be the power of 2 in (½η^{−1/2}, η^{−1/2}]; J ≥ 16 if η is small, and Js ≤ ¼ by (Q1) for large R. By (Q2), μ_2(D(z_Q,Js)) ≤ Jη ≤ √η < 2; so there is no zero of f in D(z_Q,Js). Write z = z_Q + sξ and ψ = p + h in D(z_Q,Js), p(z) = ∫_{D(z_Q,Js)}log(|z − ζ|/s)dμ(ζ), h harmonic. For |ξ| ≤ J/2, by (8.2), (Q1), (Q2), |∇h| ≤ ∫_{|ζ−z_Q|≥Js}|z − ζ|^{−1}dμ_2(ζ) + C_1(n+L) ≤ Cη/s. So |h − κ| ≤ Cη for |ξ| ≤ 4, κ := h(z_Q). Let η_2 = √η log(2J). For |ξ| ≤ 4, p ≤ √η log(J+4) ≤ Cη_2, and the mean of |p| over |ξ| ≤ 1 is ≤ Cη_2. So with A_0 := exp(κ + C(η + η_2)): 1 + |F| ≤ A_0 on D(z_Q,4s) (hence A_0 ≥ 1), and 1 + |F(z_1)| ≥ A_0(1 − ε_1) at some z_1 with |z_1 − z_Q| ≤ s, where ε_1 = ε_1(η) → 0 as η → 0. Let b = A_0 − 1, so |F| ≤ b on D(z_Q,4s) and |F(z_1)| ≥ b − ε_1A_0. If b ≤ ε_1A_0, then A_0 ≤ 1/(1−ε_1) and |F(z) − F(z')| ≤ 2ε_1A_0 ≤ ¼. Otherwise apply the Schwarz–Pick lemma to Φ = F/b, |Φ(z_1)| ≥ 1 − t, t = ε_1A_0/b < 1: for z ∈ D(z_Q,2s) the pseudohyperbolic distance of z and z_1 in D(z_Q,4s) is ≤ 2/3, so |Φ(z) − Φ(z_1)| ≤ (2/3)|1 − conj(Φ(z_1))Φ(z)| ≤ (2/3)(2t + |Φ(z) − Φ(z_1)|), hence |Φ(z) − Φ(z_1)| ≤ 4t and |F(z) − F(z_1)| ≤ 4ε_1A_0. So |F(z) − F(z')| ≤ 8ε_1A_0, while 1 + |F(z')| ≥ A_0(1 − 5ε_1). For small η the claim follows.

*Step 3 (few squares are not quiet).* Let k_1 be the least k with 2^{−k}C_1(n+L) ≤ η, and for k ≥ k_1 let N_k be the number of squares of level k that are not quiet. If (Q2) fails, then for some j ≥ 0, μ_2(D(z_Q,2^js)) > η2^j/(2(j+1)²), because Σ_j 1/(2(j+1)²) < 1. For fixed j the number of such squares is at most (2(j+1)²/(η2^j))Σ_Qμ_2(D(z_Q,2^js)) ≤ C(j+1)²2^{−j}·4^j|μ_2|, and j can occur only if 2^j ≤ 2(j+1)²|μ_2|/η; in particular j ≤ CL. Summing over j, N_k ≤ C|μ_2|²L⁴ ≤ C(n+L)²L⁴, for every k ≥ k_1. Also N_k ≤ 4·4^k.

*Step 4 (summation).* Let 𝒬 be the set of the maximal quiet squares among the squares of levels k ≥ k_1. Every point x ∈ [−1,1]²∖𝒵 lies in one of them: the sum in (Q2) is at most C∫s/(s+|x−ζ|)dμ_2(ζ) → 0 as s → 0, because μ_2 has no atom at x (w is finite off 𝒵). The number of squares of level k in 𝒬 is ≤ 4·4^{k_1} for k = k_1 and ≤ 4N_{k−1} for k > k_1. By the claim and Lemma 6 with D_0 = D(z_Q,2s) ⊃ Q, for each δ the part of Γ³ in Q with δ/2 < |∇U| ≤ δ has length ≤ 504s. By (8.1) and since dist(Q,𝒵) ≥ 3s, |∇U| ≤ |f'/f| + |z| ≤ CR²2^k on Q. So C(L + k) dyadic values of δ are enough to cover R^{−3} ≤ |∇U|, and
 length(Γ³ ∩ D(0,1) ∩ {|∇U| ≥ R^{−3}}) ≤ C2^{k_1}(L + k_1) + C Σ_{k>k_1}2^{−k}min(4^k, (n+L)²L⁴)(L + k) ≤ C(n+L)L³.
 (2^{k_1} ≤ C(n+L), k_1 ≤ CL; split the sum at 2^k = (n+L)L².) Finally n + L ≤ (1+n)L. ∎

## 9. What a long low arc forces

Suppose that 𝒢 holds, ℓ_0 > R, and E_1 ∪ E_2 does not occur. Let V = {λ ∈ ℤ[i] : Γ³ ∩ D_λ ≠ ∅} ⊂ Λ. By (7.1) and Lemma 7, R/2 = length(Γ³) ≤ 1 + Σ_{λ∈V}C(1+n_λ)L⁴, so
 Σ_{λ∈V}(1 + n_λ) ≥ S := c_0R/L⁴. (9.1)
V is connected in the graph on ℤ[i] in which λ, λ' are joined if |λ − λ'| < 2 (8 neighbours): otherwise Γ³ would be covered by two disjoint open sets, both meeting it.

**Lemma 8 (depth).** Let λ ∈ V and Γ³ ⊄ D(λ,3). Then |f_λ| ≤ e^{−K/10} on D(0,½).
*Proof.* An arc of Γ³ − λ joins the circles |z| = 1 and |z| = 3 inside the closed annulus. Call it E. On E, log|f_λ| ≤ −K + 9/2. E is connected with diameter ≥ 2, so cap E ≥ ½. Let m_E be its equilibrium measure, G the Green function of D(0,6), v = ∫G(·,ζ)dm_E(ζ). For |z|, |ζ| ≤ 3, G(z,ζ) ≤ log(45/6) − log|z−ζ|, so by Frostman's theorem (∫log(1/|z−ζ|)dm_E(ζ) ≤ log(1/cap E) for all z) v ≤ log 7.5 + log 2 < 2.71 for |z| ≤ 3. Since v is harmonic in D(0,6)∖E and vanishes on |z| = 6, the maximum principle shows that v/2.71 ≤ the harmonic measure of E in D(0,6)∖E. For |z| ≤ ½ and |ζ| ≤ 3 the pseudohyperbolic distance in D(0,6) is ≤ 0.56, so v(z) ≥ 0.57. So the harmonic measure ω of E at z is ≥ 1/5 (and ω := 1 if z ∈ E). The two-constants theorem gives log|f_λ(z)| ≤ −(K − 9/2)/5 + log⁺M_6 ≤ −K/10. ∎

If Γ³ ⊂ D(λ,3) for some λ ∈ V, then V has at most 49 elements, so n_{λ'} ≥ cS for some λ' ∈ V. This is **case (s)**. Otherwise Lemma 8 holds for all λ ∈ V. Let A be a large absolute constant (chosen below) and V_c = {λ ∈ V : n_λ ≥ A}. Then either

 **case (a):** |V| ≥ m_0 := ⌈S/(4(1+A))⌉, or **case (b):** Σ_{λ∈V_c}n_λ ≥ S/4.

(If |V| < m_0, then Σ_{λ∈V∖V_c}(1+n_λ) ≤ (1+A)|V| ≤ S/4, so by (9.1) Σ_{λ∈V_c}(1+n_λ) ≥ 3S/4 and Σ_{λ∈V_c}n_λ ≥ S/4.)

## 10. The probabilities of the three cases

**A Gaussian bound.** Let x_1,…,x_I ∈ ℂ, k_1,…,k_I ≥ 1 integers, |x_i − x_{i'}| ≥ 12(√k_i + √k_{i'}) for i ≠ i'. Then for all ε_i > 0
 P{ |ζ_l^{(x_i)}| ≤ ε_i for all i and all 0 ≤ l < k_i } ≤ ∏_i(2ε_i²)^{k_i}. (10.1)
*Proof.* For fixed i the variables are orthonormal. With d = x_i − x_{i'}, E f_{x_i}(z)conj(f_{x_{i'}}(w)) has modulus e^{−|d|²/2}|exp(zw̄ − zd̄ + w̄d)|. By Cauchy's inequalities on |z| = t = √k_i, |w| = t' = √k_{i'}, for l < k_i, l' < k_{i'},
 |E ζ_l^{(x_i)}conj(ζ_{l'}^{(x_{i'})})| ≤ √(l!)t^{−l}√(l'!)t'^{−l'}exp(tt' + (t+t')|d| − |d|²/2) ≤ e^{−|d|²/4},
 since √(l!)t^{−l} ≤ (l/k_i)^{l/2} ≤ 1 and t + t' ≤ |d|/12. The discs D(x_i, 12√k_i) are disjoint. For y ∈ D(x_{i'}, 6√k_{i'}), |y − x_i| ≤ (3/2)|x_i − x_{i'}|, so k_{i'}e^{−|x_i−x_{i'}|²/4} ≤ (36π)^{−1}∫_{D(x_{i'},6√k_{i'})}e^{−|y−x_i|²/9}dA(y). So the sum of the moduli of the off-diagonal entries in each row of the covariance matrix is ≤ 9π/(36π) = ¼. By Gershgorin's theorem all eigenvalues are ≥ ¾, so the density of the vector is ≤ (4/3)^mπ^{−m}, m = Σk_i. Multiply by the volume ∏(πε_i²)^{k_i}. ∎

**Case (s).** Here some f_{λ'}, λ' ∈ Λ, has at least N := ⌈cS⌉ zeros in D(0,4); N ≤ R. Let q_0 = 3e. In general, if f_x (x ∈ Λ, on 𝒢) has at least N zeros in D̄(0,ϱ), 4 ≤ ϱ ≤ R, then dividing by the Blaschke product of D(0,q_0ϱ) (each factor is ≤ 2q_0/(q_0²−1) ≤ 3/q_0 = e^{−1} on D̄(0,ϱ)) and (7.2) give
 |f_x| ≤ M_{q_0ϱ}e^{−N} ≤ CR⁵exp(½q_0²ϱ² − N) on D̄(0,ϱ). (10.2)
With ϱ = 4, x = λ': |f_{λ'}| ≤ e^{−N/2} on D(0,4) (N is much larger than L), so |ζ_l^{(λ')}| ≤ √(l!)e^{−N/2} ≤ e^{−N/4} for l ≤ N/(4L), and the probability of this is ≤ (e^{−N/2})^{N/(4L)} = e^{−N²/(8L)}. Summing over λ' ∈ Λ, P(case (s), 𝒢) ≤ CR²exp(−cS²/L) ≤ exp(−R^{1.9}).

**Case (a).** V contains a connected subset V_1 with exactly m_0 elements, and V_1 contains a subset V_2 (chosen by a fixed rule from V_1) with |V_2| ≥ cm_0 whose points have mutual distances ≥ 24. The number of possible V_1 is ≤ #Λ·64^{m_0} (closed walks along a spanning tree). By Lemma 8, |ζ_0^{(λ)}| = |f_λ(0)| ≤ e^{−K/10} for λ ∈ V_2. By (10.1) with all k_i = 1, P(case (a), 𝒢) ≤ CR²64^{m_0}(2e^{−K/5})^{cm_0} ≤ exp(−cKS).

**Case (b).** Let θ = 67 ≥ q_0² and A = 16θ. For x ∈ V_c let ϱ(x) = sup{ϱ ≥ 4 : ν(D̄(x,ϱ)) ≥ θϱ²}; the set contains 4. By Jensen's formula and (7.2), ν(D̄(x,ϱ)) ≤ log(M_{eϱ}/|f_x(0)|) ≤ ½e²ϱ² + 4log(1+eϱ) + L + C + R² < θϱ² for ϱ ≥ R. So 4 ≤ ϱ(x) < R, ν(D̄(x,ϱ(x))) ≥ θϱ(x)², and ν(D̄(x,ϱ)) < θϱ² for ϱ > ϱ(x).
 Take the discs D(x,3ϱ(x)), x ∈ V_c, in the order of decreasing radii and select greedily a disjoint subfamily D(x_i,3ϱ_i), i ≤ I. Every x ∈ V_c satisfies |x − x_i| ≤ 6ϱ_i, hence D(x,4) ⊂ D(x_i,7ϱ_i), for some i. A zero of f lies in at most 81 discs D(x,4). So S/4 ≤ Σ_{x∈V_c}n_x ≤ 81Σ_iν(D(x_i,7ϱ_i)) ≤ 81·49θΣ_iϱ_i². Put k_i = ⌊ϱ_i²/16⌋ ≥ 1. Then ϱ_i²/32 ≤ k_i ≤ ϱ_i²/16 ≤ R², so
 Σ_ik_i ≥ cS, |x_i − x_{i'}| ≥ 3(ϱ_i + ϱ_{i'}) ≥ 12(√k_i + √k_{i'}). (10.3)
 *Smallness of the coefficients.* Let l < k_i. If k_i ≤ K/(40L), use Lemma 8: |ζ_l^{(x_i)}| ≤ 2^l√(l!)e^{−K/10} ≤ e^{−K/20} =: ε(k_i). If k_i > K/(40L), use (10.2) with ϱ = ϱ_i, N = N_i := ν(D̄(x_i,ϱ_i)) ≥ θϱ_i² ≥ 16θk_i: as ½q_0²ϱ_i² ≤ N_i/2 and N_i ≥ cK/L is much larger than L, |f_{x_i}| ≤ e^{−N_i/4} on D(0,ϱ_i), so |ζ_l^{(x_i)}| ≤ √(l!)ϱ_i^{−l}e^{−N_i/4} ≤ e^{−4θk_i} =: ε(k_i). In both cases
 (2ε(k_i)²)^{k_i} ≤ exp(−cKk_i/L). (10.4)
 *Union bound.* By (10.1), (10.3), (10.4), summing over all finite sets of pairs (x_i,k_i) ∈ Λ × {1,…,R²} with (10.3),
 P(case (b), 𝒢) ≤ Σ∏_ie^{−cKk_i/L} ≤ e^{−c'KS/L}Σ_{I≥0}(1/I!)(Σ_{x∈Λ}Σ_{k≥1}e^{−cKk/(2L)})^I ≤ 2e^{−c'KS/L},
 because K/L is much larger than L.

## 11. End of the proof

S = c_0R/L⁴ and K = R^{1/2}L^{5/2}, so KS/L = c_0KR/L⁵ = c_0R^{3/2}L^{−5/2}. Up to a null set
 {ℓ_0 > R} ⊂ E_1 ∪ E_2 ∪ 𝒢^c ∪ (s) ∪ (a) ∪ (b),
where (s), (a), (b) stand for the explicit events on the coefficients used in Section 10 (measurable, finite unions). So P{ℓ_0 > R} ≤ e^{−R²} + exp(−¼R^{3/2}L^{−5/2}) + CR²e^{−R²} + exp(−R^{1.9}) + exp(−cKS) + 2exp(−cKS/L) ≤ exp(−cR^{3/2}(log R)^{−5/2}). ∎

**Remarks.** 1. The power of the logarithm was not optimized. 2. Lemma 6 is where ΔU = −2 enters: at every point off 𝒵 the Hessian has an eigenvalue −1 − |F| = −‖D²U‖. 3. The balance is R²/K (time) against KR (depth times length); both equal R^{3/2} for K = R^{1/2}. A lower bound for the probability of the same order needs a ridge of U of length R in a region of area about R on the levels between 0 and −R^{1/2}, so the exponent 3/2 is natural.
