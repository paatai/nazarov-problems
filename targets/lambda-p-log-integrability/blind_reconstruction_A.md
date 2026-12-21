Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `lambda-p-log-integrability`, problem N127

Read: `blind_statements_A.md`, `targets/ROLES.md`, the problem sheets N127, N129, N132. No other file of the target, no other
target folder, no planning file and no git history was opened.

## Verdicts

| claim | verdict | where |
|---|---|---|
| C1 gluing of finite sets, both constants, all p > 2 at once | **VALID** (complete proof) | Sections 1, 2 |
| C2 (a), (b) finite form of the conjecture | **VALID** | Section 3 |
| C3 (a), (b), (c) | **VALID** | Section 4 |
| C4 (a), (b) | **VALID**, with the stated constants (slightly better ones come out) | Section 5 |
| C5 general orthonormal system | **VALID** | Section 6 |
| C6 test family (a conditional statement) | **VALID**; its hypothesis on K_p(F_r) is not decided | Section 7 |
| C7 literature | **VALID as far as searches can show**, with three precisions (C1 for λ_p alone, C4(b) qualitatively, a precedent for C6) | Section 8 |

**Route for C1 in brief.** Put the blocks Λ_j = m_j+n_jF_j in different dyadic intervals; Littlewood–Paley and Minkowski give λ_p. For K_p compare f = c + Σe^{im_jx}g_j(n_jx) with the independent model X = c + Σω_jg_j(x_j) (random phases ω_j, independent points x_j). In the model, a small-ball bound for sums of random phases reduces
the problem to the square function (Σ|g_j(x_j)|²)^{1/2}; the hypothesis on K_p(F_j) makes each |g_j| ≥ e^{−θ}‖g_j‖_2 with probability ≥ 3/4, Hoeffding's inequality handles many small blocks, and the largest block handles the exceptional event. Then the blocks are replaced by independent ones, one at a time from the last to the first. One replacement
costs a factor 1−η_j inside the logarithm and an error η_jC_p(1+K_p(previous blocks)+K_p(F_j)), for all p simultaneously, by equidistribution, Nazarov's form of Turán's lemma and a lower bound for K_p of finite sets. A discrete Gronwall inequality sums the errors.

## 0. Conventions and imported results

Throughout s = (p−2)/2 ∈ (0,∞), so p = 2s+2, and L(t) = log(1+1/t) for 0 < t < ∞, L(0) = +∞, L(∞) = 0. Thus
K_p(Λ) = sup{∫L(|f|)^s dμ : f ∈ L²_Λ, ‖f‖_2 = 1}. "Uniform" random variables: x, x_j, z uniform on 𝕋, ω, ω_j uniform on the unit circle.
C_s denotes a finite constant ≥ 1 depending only on s; it may change from line to line. V is a uniform random variable on (0,1).

**Elementary facts.**
- (E1) L is decreasing and L(ab) ≤ L(a) + L(b) for a, b > 0, because 1 + 1/(ab) ≤ (1+1/a)(1+1/b). Hence L(V^k) ≤ kL(V) for k ∈ ℕ.
- (E2) (a+b)^s ≤ 2^s(a^s+b^s) and (a+b+c)^s ≤ 3^s(a^s+b^s+c^s) for a, b, c ≥ 0 (compare with the maximum).
- (E3) v^s ≤ Γ(s+1)e^v for v ≥ 0, because Γ(s+1) ≥ ∫_v^∞ w^s e^{−w}dw ≥ v^s e^{−v}.
- (E4) c_s := 𝔼L(V)^s = ∫_0^1 L(v)^s dv < ∞ for every s > 0.
- (E5) If φ is C¹ and decreasing on (0,∞), φ(∞) = 0, φ(0) := φ(0+), and T ≥ 0 is a random variable, then 𝔼φ(T) = ∫_0^∞ P(T<t)(−φ′(t))dt
  (Tonelli applied to φ(T) = ∫_T^∞(−φ′)). In particular, if P(T<t) ≤ C·P(T′<t) for all t > 0, then 𝔼φ(T) ≤ C·𝔼φ(T′).
- (E6) *Invariance and exhaustion.* If n ≠ 0 and f(x) = e^{imx}g(nx), then |f| and |g| have the same distribution (x ↦ nx preserves μ) and
  f ∈ L²_{m+nF} iff g ∈ L²_F. So λ_p(m+nF) = λ_p(F) and K_p(m+nF) = K_p(F). Both constants are monotone in the set. Moreover
  λ_p(Λ) and K_p(Λ) are the suprema of λ_p(F), K_p(F) over the finite nonempty F ⊂ Λ: for f ∈ L²_Λ, ‖f‖_2 = 1, the normalized partial sums
  f_N/‖f_N‖_2 converge to f in L², hence a.e. along a subsequence, and Fatou's lemma applies to |·|^p and to the continuous function
  L^s : [0,∞) → (0,∞].

**Imported results.**
- (I1) *Nazarov's form of Turán's lemma* (Nazarov, Algebra i Analiz 5 (1993), Theorem 1.4, as stated on the sheet N129): if p(z) = Σ_{k=1}^N c_kz^{m_k} with distinct
  integers m_k and E ⊂ 𝕋 is measurable with μ(E) > 0, then Σ|c_k| ≤ (14/μ(E))^{N−1} sup_E|p|. Since ‖p‖_2 ≤ Σ|c_k|, applying this to E = {|u| ≤ t‖u‖_2} gives

  (0.1)  μ{|u| ≤ t‖u‖_2} ≤ 14t^{1/(N−1)} for all t > 0 and every u ≠ 0 with at most N frequencies, N ≥ 2.

  The constant and the exponent do not depend on the frequencies. This is the only property of trigonometric polynomials used for small values, and any absolute constant in place of 14 would do. (Cross-check: the lemma is quoted with exponent
  "number of terms minus one", an absolute constant, arbitrary measurable E ⊂ J and arbitrary real frequencies in Nazarov–Nishry–Sodin, arXiv:1301.0529, §2.3.1; with |J| = 2π and ‖u‖_2 ≤ max|u| this gives (0.1) again.)
- (I2) *Littlewood–Paley inequality* for dyadic blocks: for 1 < p < ∞ and a trigonometric polynomial f with positive spectrum,
  ‖f‖_p ≤ C_p‖(Σ_k|Δ_kf|²)^{1/2}‖_p, where Δ_k is the projection onto the frequencies in [2^k,2^{k+1}). (Classical; used in exactly this form in the proof of Theorem 1.2 of arXiv:2504.18533.)
- (I3) *Hoeffding's inequality*: independent Z_j ∈ [0,c_j] satisfy P(Σ𝔼Z_j − ΣZ_j ≥ τ) ≤ exp(−2τ²/Σc_j²).
- (I4) |J_0(r)| ≤ C r^{−1/2} for r > 0, where J_0(r) = (2π)^{−1}∫_0^{2π}e^{ir cos θ}dθ (van der Corput's lemma).

## 1. Four lemmas

**Lemma 1 (Steinhaus sums).** Let (b_j) be a finite or infinite sequence with b² = Σ|b_j|² ∈ (0,∞) and S = Σb_jω_j, ω_j independent. Then P(|S| ≤ tb) ≤ C_0t^{1/2} for t > 0
with an absolute constant C_0, and 𝔼L(|S|)^s ≤ C_s(1 + L(b)^s).

*Proof.* Let b = 1. First, there is an absolute c_0 ∈ (0,1] with

(1.1)  |J_0(r)| ≤ (1 + c_0r²)^{−1/4}, r ≥ 0.

Indeed q(r) = (|J_0(r)|^{−4} − 1)/r² ∈ (0,∞] is continuous and positive on (0,∞) because |J_0(r)| < 1 for r > 0; q(r) → 1 as r → 0 because J_0(r) = 1 − r²/4 + O(r⁴); and
liminf_{r→∞}q(r) ≥ C^{−4} by (I4). So c_0 = min(1, inf q) > 0.

Let G be a complex Gaussian variable with density (2π)^{−1}e^{−|ζ|²/2}, independent of S. Then e^{−|w|²/2} = 𝔼_G e^{i Re(wḠ)}, so by independence and (1.1)

𝔼e^{−|S|²/(2t²)} = 𝔼_G Π_jJ_0(|b_j||G|/t) ≤ 𝔼_G Π_j(1 + c_0|b_j|²|G|²/t²)^{−1/4} ≤ 𝔼_G(1 + c_0|G|²/t²)^{−1/4} ≤ c_0^{−1/4}t^{1/2}𝔼|G|^{−1/2},

because Π(1+y_j) ≥ 1 + Σy_j for y_j ≥ 0. (For an infinite sum pass to the limit by dominated convergence.) Since 1{|S| ≤ t} ≤ e^{1/2}e^{−|S|²/(2t²)} and 𝔼|G|^{−1/2} < ∞, the first claim follows, with C_0 ≥ 1.
So P(|S| < t) ≤ C_0 min(1,t^{1/2}) = C_0P(V² < t), and (E5) with φ = L^s and (E1) give 𝔼L(|S|)^s ≤ C_0𝔼L(V²)^s ≤ C_02^sc_s. For general b use L(|S|) ≤ L(|S|/b) + L(b) and (E2). ∎

**Lemma 2 (the independent model).** Let F_1,…,F_J be finite nonempty sets of integers with K_p(F_j) ≤ 𝒦, where 𝒦 ≥ 1. Let c ∈ ℂ, g_j ∈ L²_{F_j}, |c|² + Σ_j‖g_j‖_2² = 1, and
X = c + Σ_{j=1}^Jω_jg_j(x_j), all ω_j, x_j independent. Then 𝔼L(|X|)^s ≤ C_s𝒦.

*Proof.* Multiply X by an independent uniform ω_0: |X| = |ω_0c + Σ(ω_0ω_j)g_j(x_j)|, and (ω_0, ω_0ω_1, …, ω_0ω_J) are again independent and uniform. So we may assume
X = Σ_{j=0}^Jω_jg_j(x_j), where g_0 = c ∈ L²_{F_0}, F_0 = {0}, K_p(F_0) = (log 2)^s ≤ 1 ≤ 𝒦. Drop the zero g_j. Put a_j = ‖g_j‖_2, Q = Σ_j|g_j(x_j)|². The set where Q = 0 is null.
Conditioning on (x_j) and using Lemma 1,

(1.2)  𝔼L(|X|)^s ≤ C_s(1 + 𝔼L(Q^{1/2})^s).

Let a_* = a_{j_*} = max a_j. For every j, by (E1), (E2) and the definition of K_p,

(1.3)  𝔼L(|g_j(x_j)|)^s ≤ 2^s(L(a_j)^s + 𝒦).

*Case a_*² ≥ 1/2.* Q^{1/2} ≥ |g_{j_*}(x_{j_*})| and (1.3) gives 𝔼L(Q^{1/2})^s ≤ 2^s(L(2^{−1/2})^s + 𝒦) ≤ C_s𝒦.

*Case a_*² < 1/2.* Let θ = (4𝒦)^{1/s} and ξ_j = 1{L(|g_j(x_j)|/a_j) < θ}. By Chebyshev P(ξ_j = 0) ≤ 𝒦/θ^s = 1/4, and ξ_j = 1 implies |g_j(x_j)| > a_j/(e^θ−1) > a_je^{−θ}. Put W = Σ_{j≠j_*}a_j²ξ_j. Then Q ≥ e^{−2θ}W, the terms
a_j²ξ_j ∈ [0,a_j²] are independent, 𝔼W ≥ (3/4)(1−a_*²) ≥ 3/8, and Σ_{j≠j_*}a_j⁴ ≤ a_*². By (I3), P(W < 1/8) ≤ P(𝔼W − W ≥ 1/4) ≤ exp(−1/(8a_*²)).
On {W ≥ 1/8}: L(Q^{1/2}) ≤ L(e^{−θ}) + L(8^{−1/2}) ≤ θ + 3, so L(Q^{1/2})^s ≤ 2^s(θ^s + 3^s) = 2^s(4𝒦 + 3^s) ≤ C_s𝒦.
On {W < 1/8} use Q^{1/2} ≥ |g_{j_*}(x_{j_*})|, which is independent of W: by (1.3)

𝔼[1{W<1/8}L(Q^{1/2})^s] ≤ exp(−1/(8a_*²))·2^s(L(a_*)^s + 𝒦) ≤ C_s𝒦,

since sup_{0<a≤1}e^{−1/(8a²)}L(a)^s < ∞. Insert both estimates in (1.2). ∎

**Lemma 3 (lower bound for finite sets, uniform in p).** For every finite nonempty F ⊂ ℤ there is H_F ∈ [1,∞), depending only on F, with (|F|−1)^s ≤ H_FK_p(F) for all s > 0 with |F| ≥ 2 (for |F| = 1 the left side is 0; put H_F = 1).

*Proof.* Let |F| = ν+1 ≥ 2, D = max_{k∈F}|k| ≥ 1. The ν linear conditions f(0) = f′(0) = … = f^{(ν−1)}(0) = 0 have a solution f ∈ L²_F with ‖f‖_2 = 1. By Taylor's formula
|f(x)| ≤ (|x|^ν/ν!)·D^ν·Σ|f̂(k)| ≤ (ν+1)^{1/2}(D|x|)^ν/ν! ≤ (2D|x|)^ν. For |x| ≤ 1/(2eD) this is ≤ e^{−ν}, so L(|f(x)|) ≥ ν there, and K_p(F) ≥ ν^s/(2πeD). ∎

**Lemma 4 (one step, simultaneously for all s).** Let A, F ⊂ ℤ be finite and nonempty and 0 < η ≤ 1/2. There is an integer M, depending only on (A,F,η), such that for all integers n > M, m > M(n+1), for **all**
s > 0 and all f ∈ L²_A, g ∈ L²_F with R := (‖f‖_2² + ‖g‖_2²)^{1/2} > 0,

∫L(|f(x) + e^{imx}g(nx)|)^s dμ(x) ≤ 𝔼L((1−η)|f(x) + ωg(z)|)^s + ηC_s(1 + L(R)^s + K_p(A) + K_p(F)),  p = 2s+2,

where x, ω, z are independent and uniform, and C_s depends only on s.

*Proof.* Let N = |A|+|F|, ν = N−1 ≥ 1, H = max(H_A,H_F) (Lemma 3). Choose, in this order, κ ∈ (0,1) with 14κ^{1/(2ν)} ≤ η/H and δ = ηκ/2; both are independent of s.
Let 𝕊 = {(f,g) ∈ L²_A×L²_F : ‖f‖_2²+‖g‖_2² = 1}, a compact set. For (f,g) put u(x) = f(x)+e^{imx}g(nx), U = f(x)+ωg(z).

*Step 1 (equidistribution).* There is M such that for n > M, m > M(n+1), (f,g) ∈ 𝕊 and t ≥ 0

(1.4)  μ{|u| ≤ t} ≤ P{|U| ≤ t+δ} + δ.

By Cauchy–Schwarz |u|, |U| ≤ N^{1/2}, so only t ∈ [0,N^{1/2}] matters. Let h_t(v) = min(1, max(0,(t+δ−v)/δ)); then 1{v≤t} ≤ h_t(v) ≤ 1{v≤t+δ}. The functions Ψ_{t,f,g}(x,ω,z) = h_t(|f(x)+ωg(z)|),
(t,f,g) ∈ [0,N^{1/2}]×𝕊, form a compact set in C(𝕋³), so there is M such that each of them is within δ/2 (uniformly) of a trigonometric polynomial of degree at most M in each of the three
variables. We take M ≥ max_A|k| + max_F|k| as well. If n > M, m > M(n+1), |a|,|b|,|c| ≤ M and a+bm+cn = 0, then |b|m ≤ M(1+n) < m gives b = 0, and then |c|n ≤ M < n gives c = 0, a = 0. Hence
∫T(x,mx,nx)dμ(x) = ∫_{𝕋³}T for such polynomials T, and |∫Ψ_{t,f,g}(x,mx,nx)dμ(x) − ∫_{𝕋³}Ψ_{t,f,g}| ≤ δ. This gives (1.4). Also A ∩ (m+nF) = ∅ since m − nM > M; so ‖u‖_2 = 1 on 𝕊 and u has at most N frequencies.

*Step 2.* Let (f,g) have norm R and write f = Rf′, g = Rg′, u = Ru′, U = RU′ with (f′,g′) ∈ 𝕊. Put φ(t) = L(Rt)^s. By (E5) ∫L(|u|)^sdμ = ∫_0^∞μ{|u′|<t}(−φ′(t))dt = I_0 + I_1, the integrals over (0,κ) and (κ,∞).

For t ≥ κ: t+δ ≤ t(1+η/2) ≤ t/(1−η). So by (1.4) μ{|u′| ≤ t} ≤ P{(1−η)|U′| ≤ t} + δ and I_1 ≤ 𝔼φ((1−η)|U′|) + δφ(κ) = 𝔼L((1−η)|U|)^s + δL(Rκ)^s. By (E1)–(E3),
L(Rκ)^s ≤ 2^s(L(R)^s + L(κ)^s) and L(κ)^s ≤ Γ(s+1)(1+1/κ); as δ ≤ η and δ(1+1/κ) ≤ η, we get δL(Rκ)^s ≤ η2^s(L(R)^s + Γ(s+1)).

For t < κ: by (0.1) μ{|u′| ≤ t} ≤ 14t^{1/ν} ≤ 14κ^{1/(2ν)}t^{1/(2ν)} ≤ (η/H)P(V^{2ν} < t). By (E5), (E1), (E2)

I_0 ≤ (η/H)𝔼L(RV^{2ν})^s ≤ (η/H)𝔼(L(R) + 2νL(V))^s ≤ (η/H)2^s(L(R)^s + (2ν)^sc_s).

Finally ν = (|A|−1)+(|F|−1)+1, so ν^s ≤ 3^s((|A|−1)^s + (|F|−1)^s + 1) ≤ 3^sH(K_p(A)+K_p(F)+1) by Lemma 3. The factor H cancels, and the lemma follows. ∎

*Remark (why this works for all p at once).* For a fixed gluing and p → ∞ the small values of u do matter: K_p(F) grows like (|F|−1)^sΓ(s+1), and the union has more terms. The error is kept
relative to K_p(A)+K_p(F) because (i) the exponent 1/(N−1) in (0.1) is sharp, (ii) half of this exponent is given away, which costs only a factor 2^s but produces the small factor κ^{1/(2ν)}, and (iii) this small factor beats
the constant H of Lemma 3, which does not depend on p.

## 2. Proof of C1

**Choice of n_j, m_j.** Put Λ_0 = {0}, k_0 = 0, η_j = 2^{−j−1} (j ≥ 1), so Ση_j ≤ 1/2 and Π(1−η_j) ≥ 1/2. Suppose Λ_0,…,Λ_{j−1}, k_{j−1} are chosen; let A_j = Λ_0∪…∪Λ_{j−1} and let M_j be the integer of Lemma 4 for (A_j,F_j,η_j). Put
n_j = M_j+1 and choose k_j > k_{j−1} so large that 2^{k_j} > n_j diam F_j and m_j := 2^{k_j} − n_j min F_j > M_j(n_j+1). Then Λ_j = m_j+n_jF_j ⊂ [2^{k_j},2^{k_j+1}). The sets Λ_j (j ≥ 1) are pairwise disjoint, do not contain 0, lie in different dyadic
intervals, and no p was used. Let Λ = ⋃_{j≥1}Λ_j.

**Lower bounds.** By (E6) λ_p(Λ) ≥ λ_p(Λ_j) = λ_p(F_j) and K_p(Λ) ≥ K_p(Λ_j) = K_p(F_j).

**Upper bound for λ_p.** By (E6) we may take a trigonometric polynomial f ∈ L²_Λ; let f_j be its part with spectrum in Λ_j. The Λ_j lie in different dyadic intervals, so by (I2) and Minkowski's inequality in L^{p/2} (p > 2),
‖f‖_p ≤ C_p‖Σ_j|f_j|²‖_{p/2}^{1/2} ≤ C_p(Σ_j‖f_j‖_p²)^{1/2} ≤ C_p sup_jλ_p(F_j)·‖f‖_2.

**Upper bound for K_p.** Fix s > 0, p = 2s+2, and suppose 𝒦 := 1 + sup_jK_p(F_j) < ∞. For J ≥ 0 let B_J = K_p(A_{J+1}) = K_p({0}∪Λ_1∪…∪Λ_J); it is finite by (0.1), and B_0 = (log 2)^s ≤ 1.

*Claim.* There is C = C_s ≥ 1 with

(2.1)  B_J ≤ C𝒦 + CΣ_{i=1}^Jη_i(𝒦 + B_{i−1}) for all J ≥ 0.

*Proof of the claim.* Let f ∈ L²_{A_{J+1}}, ‖f‖_2 = 1, f = c + Σ_{j=1}^Jf_j, f_j(x) = e^{im_jx}g_j(n_jx), g_j ∈ L²_{F_j}, a_j = ‖g_j‖_2; so |c|²+Σa_j² = 1. Take independent uniform x, x_1,…,x_J, ω_1,…,ω_J and for 0 ≤ i ≤ J put

Y_i = Σ_{j>i}ω_jg_j(x_j), U_i = c + Σ_{1≤j≤i}f_j(x) + Y_i, θ_i = Π_{i<j≤J}(1−η_j) ∈ [1/2,1], D_i = 𝔼L(θ_i|U_i|)^s.

So D_J = ∫L(|f|)^sdμ, and U_0 is the model of Lemma 2.

(i) *From i to i−1.* Fix 1 ≤ i ≤ J and condition on Y_i = y. Then θ_iU_i = f̃(x) + e^{im_ix}g̃(n_ix) with f̃ = θ_i(c + y + Σ_{1≤j<i}f_j) ∈ L²_{A_i} and g̃ = θ_ig_i ∈ L²_{F_i}, while θ_{i−1}U_{i−1} = (1−η_i)(f̃(x) + ω_ig̃(x_i)).
Since 0, Λ_1,…,Λ_{i−1} are disjoint, ‖f̃‖_2²+‖g̃‖_2² = θ_i²ρ_i², ρ_i² = |c+y|² + Σ_{1≤j≤i}a_j². Lemma 4 applies because n_i > M_i and m_i > M_i(n_i+1). Taking the expectation over Y_i,

(2.2)  D_i ≤ D_{i−1} + η_iC_s(1 + B_{i−1} + K_p(F_i) + 𝔼L(θ_iρ_i)^s), ρ_i = (|c+Y_i|² + Σ_{1≤j≤i}a_j²)^{1/2}.

(ii) *𝔼L(θ_iρ_i)^s ≤ C_s𝒦, and ρ_i > 0 almost surely.* Since θ_i ≥ 1/2 it is enough to bound 𝔼L(ρ_i)^s. If Σ_{1≤j≤i}a_j² ≥ 1/2, then ρ_i ≥ 2^{−1/2}. Otherwise r² := |c|²+Σ_{j>i}a_j² > 1/2, and (c+Y_i)/r is a sum as in Lemma 2 (with the sets F_j, j > i); so
𝔼L(ρ_i)^s ≤ 𝔼L(|c+Y_i|)^s ≤ 2^s(L(2^{−1/2})^s + C_s𝒦).

(iii) *Start.* D_0 = 𝔼L(θ_0|U_0|)^s ≤ 2^s(L(1/2)^s + C_s𝒦) by Lemma 2.

Adding (2.2) over i = 1,…,J gives ∫L(|f|)^sdμ = D_J ≤ C𝒦 + CΣη_i(𝒦+B_{i−1}); take the supremum over f. ∎

*Conclusion.* As Ση_i ≤ 1/2, (2.1) gives B_J ≤ 2C𝒦 + CΣ_{i=1}^Jη_iB_{i−1}. With P_J = Π_{i≤J}(1+Cη_i) we have P_J = 1 + Σ_{i≤J}Cη_iP_{i−1}, and induction gives B_J ≤ 2C𝒦P_J ≤ 2Ce^{C/2}𝒦 for all J. Every finite subset of Λ lies in some A_{J+1}, so by (E6)
K_p(Λ) ≤ sup_JB_J ≤ C_p(1+sup_jK_p(F_j)), where C_p depends only on p. ∎

*Remarks.* The numbers n_j, m_j may be taken as large as one likes at every step (Lemma 4 holds for all n > M and m > M(n+1)), and the point 0 may be added to Λ. The summand 1 in the upper bound can be absorbed: K_p(F) ≥ L(1)^s = (log 2)^s for every
nonempty F (take f = e^{ikx}), so K_p(Λ) ≤ C′_p sup_jK_p(F_j).

## 3. Proof of C2

"Finite" means finite and nonempty.

(a) (⇐) Let Ψ(C) = sup{K_q(F) : F finite, λ_p(F) ≤ C} < ∞ for all C, and let λ_p(Λ) = C < ∞. Every finite F ⊂ Λ has λ_p(F) ≤ C, so K_q(F) ≤ Ψ(C), and K_q(Λ) ≤ Ψ(C) by (E6).
(⇒) If the supremum is infinite for some C, take finite F_j with λ_p(F_j) ≤ C and K_q(F_j) ≥ j. The set Λ of C1 has λ_p(Λ) ≤ C_pC < ∞ and K_q(Λ) ≥ sup_jK_q(F_j) = ∞, so (b)_p holds and (c)_q fails for Λ.
Only the upper bound for λ_p and the trivial lower bound for K_q are used here.

(b) (⇐) As in (a), with the roles exchanged; (E6) for λ_q. (⇒) If the supremum is infinite for some C, take finite F_j with K_p(F_j) ≤ C and λ_q(F_j) ≥ j. By C1 K_p(Λ) ≤ C_p(1+C) < ∞ and λ_q(Λ) ≥ sup_jλ_q(F_j) = ∞, so (c)_p holds and (b)_q
fails for Λ. This direction uses the upper bound for K_p. ∎

## 4. Proof of C3

(a) Let f ∈ L²_Λ, ‖f‖_2 = 1, K = K_p(Λ), θ = (2K)^{1/s} = (2K)^{2/(p−2)}. By Chebyshev μ{L(|f|) ≥ θ} ≤ K/θ^s = 1/2. On the complement, of measure at least 1/2, 1+1/|f| < e^θ, that is |f| > 1/(e^θ−1).
Hence ‖f‖_1 ≥ (1/2)/(e^θ−1), which is the claim: ‖f‖_2 = 1 ≤ 2(e^θ−1)‖f‖_1.

(b) Immediate from (a).

(c) Suppose the conclusion fails for some p > 2 and C < ∞. Then for every j ≥ 1 (with q = 2+1/j, C′ = j) there is Λ^{(j)} ⊂ ℤ with K_p(Λ^{(j)}) ≤ C and λ_{2+1/j}(Λ^{(j)}) > j. By (E6) there is a finite F_j ⊂ Λ^{(j)} with λ_{2+1/j}(F_j) > j, and
K_p(F_j) ≤ C. Let Λ be the set of C1. Then K_p(Λ) ≤ C_p(1+C) < ∞, so Λ is a Λ(2)-set by (a). If q > 2 and 2+1/j ≤ q, then λ_q(Λ) ≥ λ_{2+1/j}(Λ) ≥ λ_{2+1/j}(F_j) > j, because L^q norms increase in q on a probability space. So λ_q(Λ) = ∞ for every q > 2:
Λ is a Λ(2)-set that is not a Λ(q)-set for any q > 2, against the hypothesis. ∎

## 5. Proof of C4

(a) Let P be a progression with |P| = M and difference d ≠ 0, and |Λ∩P| = ν+1; we may assume ν ≥ 1. By (E6) K_p(G) ≤ K_p(Λ) for a set G ⊂ {0,…,M−1} with |G| = ν+1. Take f ∈ L²_G, ‖f‖_2 = 1, with f^{(l)}(0) = 0 for 0 ≤ l < ν (ν linear conditions on ν+1
coefficients). The function e^{−i(M−1)x/2}f(x) on ℝ has frequencies in [−(M−1)/2,(M−1)/2] and also vanishes to order ν at 0, so by Taylor's formula, Σ|f̂(k)| ≤ (ν+1)^{1/2} and ν! ≥ (2πν)^{1/2}(ν/e)^ν ≥ (ν+1)^{1/2}(ν/e)^ν,

|f(x)| ≤ (ν+1)^{1/2}(M|x|/2)^ν/ν! ≤ (eM|x|/(2ν))^ν.

For |x| ≤ 2ν/(e²M) (< π) this is at most e^{−ν}, so L(|f(x)|) ≥ ν on a set of measure 2ν/(πe²M). Hence K_p(Λ) ≥ 2ν^{s+1}/(πe²M), and since s+1 = p/2,

|Λ∩P| = 1+ν ≤ 1 + (πe²K_p(Λ)|P|/2)^{2/p},

which is stronger than the claim. ∎

(b) Let the cube {a+Σε_id_i} of dimension k ≥ 1 lie in Λ and put f(x) = e^{iax}Π_{i=1}^k(1+e^{id_ix}) ∈ L²_Λ. The coefficient f̂(n) = r(n) is the number of ε with a+Σε_id_i = n, a nonnegative integer, so ‖f‖_2² = Σr(n)² ≥ Σr(n) = 2^k. Thus
b := log‖f‖_2 ≥ (k/2)log 2. (Coinciding sums do no harm.) Let h(x) = log|1+e^{ix}| = Σ_{n≥1}(−1)^{n+1}cos(nx)/n; ∫h dμ = 0 and ‖h‖_2² = π²/12. As d_i ≠ 0, Z := log|f| = Σ_ih(d_ix) has ∫Z dμ = 0 and ‖Z‖_2 ≤ kπ/√12.
Let T = (b−Z)⁺. Then L(|f|/‖f‖_2) ≥ T ≥ 0, ∫T ≥ ∫(b−Z) = b, and

∫T² ≤ ∫(b−Z)² = b² + ‖Z‖_2² ≤ ρb², ρ = 1 + (π²/12)/((log 2)²/4) = 7.847… < 8.

If s ≥ 1, then K_p(Λ) ≥ ∫T^s ≥ (∫T)^s ≥ b^s. If 0 < s < 1, Hölder's inequality ∫T ≤ (∫T^s)^{1/(2−s)}(∫T²)^{(1−s)/(2−s)} gives K_p(Λ) ≥ ∫T^s ≥ (∫T)^{2−s}(∫T²)^{−(1−s)} ≥ b^sρ^{−(1−s)} ≥ b^s/8.
In both cases ((k/2)log 2)^s ≤ 8K_p(Λ), i.e. k ≤ (2/log 2)(8K_p(Λ))^{1/s}. ∎

## 6. Proof of C5

Let M_k = k+1, δ_k = 3/(4M_k²−1) ∈ (0,1), and let ω_k, h_k (k ≥ 1) be independent, ω_k uniform on the unit circle, P(h_k = M_k) = δ_k, P(h_k = 1/2) = 1−δ_k. Then 𝔼h_k² = 1/4 + δ_k(M_k²−1/4) = 1. Put ψ_k = ω_kh_k. The sequence is orthonormal (𝔼ψ_kψ̄_l = 𝔼ω_kω̄_l·𝔼h_kh_l = 0 for k ≠ l), each
ψ_k is bounded, and 𝔼|ψ_k|^q ≥ δ_kM_k^q ≥ (3/4)M_k^{q−2} → ∞ for every q > 2. Let f = Σc_kψ_k, Σ|c_k|² = 1. Given (h_k), f is a.s. the Steinhaus sum with coefficients b_k = c_kh_k, and 1/4 ≤ Σ|b_k|² < ∞ a.s. By Lemma 1
𝔼L(|f|)^s ≤ C_s(1+L(1/2)^s) < ∞ for every s > 0, uniformly in f. ∎

So for general orthonormal systems the statement "(c)_p ⇒ (b)_q" fails for all p, q > 2; a proof for characters has to use more than orthogonality and the small-value bounds. (The system is not uniformly bounded; for uniformly bounded systems this example says nothing.)

## 7. Proof of C6

**Lemma 5 (transfer to integers).** Let F ⊂ ℤ^r be finite, N = |F| ≥ 1, π_M(n) = Σ_{i=1}^rM^{i−1}n_i. For large M π_M is injective on F, and λ_q(π_M(F)) → λ_q(F), K_p(π_M(F)) → K_p(F) as M → ∞, for all p, q > 2.

*Proof.* If |n|_∞ ≤ D on F and M > 2D+1, then π_M is injective on F (look at the largest index where n and n′ differ). For f ∈ L²_F(𝕋^r) put f^M(x) = f(x,Mx,…,M^{r−1}x) = Σf̂(n)e^{iπ_M(n)x}; f ↦ f^M is an isometry of L²_F onto L²_{π_M(F)}. For Ψ ∈ C(𝕋^r)
we have ∫Ψ(x,Mx,…,M^{r−1}x)dμ → ∫Ψ, uniformly on compact subsets of C(𝕋^r) (check it on characters and approximate, as in Step 1 of Lemma 4). With Ψ = |f|^q, ‖f‖_2 = 1, this gives the first limit. For K_p (N ≥ 2; N = 1 is trivial) use Ψ = min(L(|f|),Q)^s for fixed Q; the remainders
∫(L^s − min(L,Q)^s)(|f^M|) tend to 0 as Q → ∞ uniformly in M and f, because of (0.1), and the same holds for |f| on 𝕋^r because P(|f|<t) ≤ liminf_Mμ{|f^M|<t} ≤ 14t^{1/(N−1)}. ∎

*Number of additive quadruples.* Let 𝒬 be the set of ordered quadruples (a,b,c,d) of pairwise distinct points of {0,1}^r with a+b = c+d. In one coordinate a+b = c+d has 6 solutions in {0,1}⁴; the quadruples with a coincidence have {a,b} = {c,d} (if a = b then c+d = 2a forces c = d = a), and there are at most 2·4^r of them. So
6^r − 2·4^r ≤ |𝒬| ≤ 6^r. If one entry is fixed there are at most 3^r quadruples (3 solutions per coordinate), if two entries are fixed at most 2^r, if three are fixed at most 1.

*The energy of F_r.* Let Q be the number of members of 𝒬 with all entries in F_r. Then 𝔼Q = |𝒬|δ⁴ ~ 6^rδ⁴, and only pairs of quadruples with a common point contribute to the variance, so with an absolute constant C

Var Q ≤ C(18^rδ⁷ + 12^rδ⁶ + 6^rδ⁵ + 6^rδ⁴),
Var Q/(6^rδ⁴)² ≤ C((2^rδ)^{−1} + (3^rδ²)^{−1} + (6^rδ³)^{−1} + (6^rδ⁴)^{−1}) → 0,

because δ = 2^{−(1−α)r}, α > log_4(8/3) > 0.7, so that 2^rδ = 2^{αr}, 3^rδ² ≥ (3/2^{0.6})^r, 6^rδ⁴ ≥ (6/2^{1.2})^r. By Chebyshev Q ≥ (1/4)6^rδ⁴ with probability tending to 1. Also 𝔼|F_r| = 2^rδ = 2^{αr} and Var|F_r| ≤ 2^{αr}, so 1 ≤ |F_r| ≤ 2·2^{αr} with probability tending to 1.
For f = Σ_{n∈F_r}e^{in·x}: ‖f‖_2² = |F_r|, ‖f‖_4⁴ = #{(a,b,c,d) ∈ F_r⁴ : a+b = c+d} ≥ Q. So on both events

λ_4(F_r)⁴ ≥ Q/|F_r|² ≥ (1/16)6^r2^{−4(1−α)r}2^{−2αr} = (1/16)(6·4^α/16)^r = (1/16)(3·4^α/8)^r → ∞, since 4^α > 8/3.

*Progressions.* If a+k_1d, a+k_2d, a+k_3d ∈ {0,1}^r with d ≠ 0 and distinct k_i, then in a coordinate with d_c ≠ 0 the three values a_c+k_id_c are distinct elements of {0,1}, which is impossible.

*Hilbert cubes.* Let a+Σε_id_i ∈ {0,1}^r for all ε ∈ {0,1}^k, all d_i ≠ 0. In a coordinate c, if a_c = 0 then all d_{i,c} ∈ {0,1} and at most one is nonzero (otherwise a sum equals 2); if a_c = 1 then all d_{i,c} ∈ {0,−1} and at most one is nonzero. So there are at most (2k+2)^r such (a,d_1,…,d_k). The supports of the
d_i are disjoint, so the 2^k points are distinct, and the cube lies in F_r with probability δ^{2^k}. The expected number of k-dimensional cubes in F_r is at most (2k+2)^rδ^{2^k} = 2^{r(log_2(2k+2) − (1−α)2^k)}, which tends to 0 if (1−α)2^k > log_2(2k+2).
All such k at once: the condition fails for k = 0, 1 (as α > 0), and 2^k/log_2(2k+2) is increasing for k ≥ 1 (since (2k+2)² > 2k+4), so the admissible k are exactly k ≥ k_0 for some k_0; a cube of dimension k ≥ k_0 contains one of dimension k_0. So one event of probability tending to 1 serves all of them.

*The conclusion.* Suppose P(K_p(F_r) ≤ C) ≥ c > 0 for infinitely many r. For all large r among them the event {K_p(F_r) ≤ C} meets the event {λ_4(F_r)⁴ ≥ (1/16)(3·4^α/8)^r}. Take such realizations and use Lemma 5 to get finite sets F′_r ⊂ ℤ with K_p(F′_r) ≤ C+1 and λ_4(F′_r) ≥ λ_4(F_r) − 1 → ∞. By C2(b) with q = 4
the implication (c)_p ⇒ (b)_4 fails for some Λ ⊂ ℤ. (The argument works for every p > 2; p > 4 is the range where the conjecture predicts the implication.) ∎

C6 is a conditional statement. I did not decide whether K_p(F_r) stays bounded, and nothing above says that it does.

**Additional remark (not part of the claims; for orientation only).** *With probability tending to 1 every S ⊂ F_r with |S| ≤ r/2 is a union of at most ⌈2/(1−α)⌉ sets that are linearly independent over ℚ.* Proof: with probability 1−δ → 1 we have 0 ∉ F_r. If S has J points and rank ϱ, choose a basis S_0 ⊂ S; the other
J−ϱ points lie in span(S_0) ∩ {0,1}^r, which has at most 2^ϱ elements. So the expected number of S ⊂ F_r with |S| = J ≤ r/2 and rank ϱ ≤ (1−α)J/2 is at most 2^{rϱ}·2^{ϱ(J−ϱ)}·2^{−(1−α)rJ} ≤ 2^{−(1−α)rJ/4}, and the sum over J ≥ 1, ϱ ≤ J tends to 0. Hence |S′| ≤ (2/(1−α))·rank S′ for all S′ ⊂ S, and
the Rado–Horn theorem (a finite set of vectors is a union of k linearly independent sets iff |S′| ≤ k·rank S′ for every subset S′) gives the decomposition. The characters of a linearly independent set are independent Steinhaus variables. So a function with at most r/2 frequencies cannot show that K_p(F_r) → ∞ unless K_p is unbounded on
unions of k = k(α) independent Steinhaus sequences, which is a question of the type of N132 (there for two sets). So small configurations alone cannot refute the hypothesis of C6 without first answering a question of this type.

## 8. C7 (literature)

Searches made on Dec 21, 2026: web search, arXiv listings 2024–2026 (Λ(p), Λ(2), lacunary spectra, logarithmic integrability, annihilating pairs, Turán–Nazarov, thin sets), and the papers named below. I read Hare 1988 completely and the relevant passages of the others in full-text versions; items marked "(quoted)" I know only through these papers. No access to the reviewing databases. Verdict: VALID as far as these
searches can show, with the following precisions, which should go into any novelty statement.

- **C1.** For λ_p alone the gluing is standard: finite sets in different dyadic blocks, Littlewood–Paley and Minkowski. This is how Bourgain's Theorem 2 (Acta Math. 162 (1989)) follows from his Theorem 1; it is written out in arXiv:2504.18533, proof of Theorem 1.2. I found no result of any kind on K_p of a union, so the bound
  for K_p, and the choice of one gluing for all p, are the new part.
- **C2, C3(b), C3(c).** Not found. (No paper after Nazarov's note was found that restates the conjecture.)
- **C4(a).** Known in substance, as claimed. Let me record the derivation. Let J be an arc with μ(J) = h, f ∈ L²_Λ, ‖f‖_2 = 1, A = ∫_J|f|²dμ. On a subset of J of measure ≥ h/2 we have |f|² ≤ 2A/h, so if 2A < h then K_p(Λ) ≥ (h/2)((1/2)log(h/(2A)))^s, i.e. 1/A ≤ (2/h)exp(2(2K_p(Λ)/h)^{2/(p−2)}). This is condition (c) of
  Mandelbrojt's theorem on the sheet with α = 2/p (α/(1−α) = 2/(p−2)), and (c) ⇒ (a) gives card(Λ∩[k−N,k+N]) ≤ Const·N^{2/p}. For progressions apply this to {k : a+kd ∈ Λ}. The exponent is the one of Rudin's Theorem 3.5 for Λ(p)-sets: α_E(N) ≤ 4B²N^{2/p} (J. Math. Mech. 9 (1960)).
- **C4(b).** The *qualitative* statement is a corollary of C3(a) and a known theorem: a Λ(p)-set with any p > 0 contains no parallelepipeds of arbitrarily large dimension (Miheev, Anal. Math. 9 (1983), for ℤ (quoted); Fournier–Pigno, Pacific J. Math. 105 (1983), for Λ(1); Hare, Pacific J. Math. 131 (1988), Theorem 1.2, for all
  discrete abelian groups, with a bound depending only on the constant). What I did not find is the explicit bound in terms of K_p and the short direct proof. ("Parallelepiped" there means that the 2^k sums are distinct; the claim here allows coincidences.)
- **C5.** Not claimed as new in the brief, rightly: Astashkin, J. Funct. Anal. 266 (2014), Example 2, has a Λ(2)-space spanned by independent functions that lies in no rearrangement invariant space strictly smaller than L²; C5 is a logarithmic variant of such examples.
- **C6.** There is a precedent that should be cited: Hare 1988, Section 4, Proposition 4.1: for each p > 8/3 random sets (method of Erdős–Rényi) contain no parallelepipeds of dimension d and are not Λ(p)-sets. Those sets are not Λ(p) because of their density in [1,N] (|E∩[1,N]| is of larger order than N^{2/p}), so by C4(a) they
  also have K_p = ∞ for the same p, and this failure gives no information on direction (ii). The family F_r inside {0,1}^r, which passes both tests C4(a) and C4(b), and its link with K_p were not found.
- **The Λ(2)-set problem is open.** Astashkin 2014, Introduction: whether any Λ(2)-set is a Λ(q)-set for some q > 2 "remains still open (the so-called Λ(2)-set problem)". The same is said by Bonami–Demange, Collect. Math. 2006 (after Definition 2.11: no example of a Λ(2)-set that is not Λ(2+ε) for some ε > 0) and by Fournier, Colloq. Math. 51 (1987)
  (every set known to be Λ(2) is uniformizable). For 1 < p < 2 the answer to the analogous question is positive (Bachelis–Ebenstein 1974 (quoted)), for p > 2 negative (Bourgain 1989). No solution for p = 2 was found in 2024–2026: arXiv:2504.18533 (exposition, 2025), arXiv:2505.00155 (random subsets in Orlicz spaces u²log^α u, 2025)
  and arXiv:2609.12566 (selection theorem for p > 2, 2026) do not settle it; the first and the third do not mention the case p = 2.

## 9. Numerics (evidence only)

`code_blind_A/checks.py` (about 5 minutes on one core) and `code_blind_A/gluing_test.py` (under 2 minutes).
- (1.1): inf_r(|J_0(r)|^{−4}−1)/r² = 1.000 on (0,5000], approached as r → 0, so c_0 = 1 is consistent; sup_tP(|S| ≤ t)/t^{1/2} is between 0.73 and 1.00 in five test cases.
- Lemma 4: A = {0,1,2,3}, F = {0,1,3}, seven pairs (f,g), one of them with zeros of maximal order. The largest ratio (glued integral)/(model integral) for s = 4 is 2.33 at (n,m) = (5,31), 1.016 at (41,1801), 1.005 at (201,90001); for s ≤ 1 it is below 1.006 in all cases.
- Lemma 2: for g_j with a zero of order 5 the model integral decreases in the number J of equal blocks (s = 2: 28.2 for one block, 5.3, 1.5, 0.98, 0.97 for J = 2, 4, 16, 64).
- C1: maximizing ∫log^s(1+1/|f|) numerically for F = {0,1,2} gives 1.10, 1.44, 4.45, 24.4 for s = 1/2, 1, 2, 3; for three sparse copies 1.10, 1.46, 4.73, 30.5; for three crowded copies ({0,…,8}) 1.81, 4.58, 47.7, 630. These are lower bounds found by local search.
- C4(b): ∫L(|f|/‖f‖_2)^s/(log‖f‖_2)^s ≥ 0.80 for all tested d and s ∈ {0.1, 0.5, 1, 2}; the proof needs 1/8. C4(a): the inequality holds in all nine tests.
- C6: the counts 6^r, 3^r, 2^r and (2k+2)^r are confirmed by enumeration for r ≤ 3; the energy ratio of random F_r exceeds the claimed bound in all cases (r ≤ 14).

## 10. Corrections and remarks on the claims

1. No claim had to be corrected in substance. No proof above uses a result that is not proved here or listed in Section 0 (the additional remark at the end of Section 7 also uses the Rado–Horn theorem).
2. C1: the summand 1 can be absorbed (K_p(F) ≥ (log 2)^s for every nonempty F); 0 may be added to Λ; n_j and m_j may be arbitrarily large. The point to state carefully is that C_p does not depend on the sets F_j although one gluing serves all p; the proof of this uses the sharp exponent in Nazarov's form of Turán's lemma. A softer
   small-value bound (exponent c_N not comparable to 1/N) gives the theorem for each fixed p, but not with one gluing for all p by this argument.
3. C4(a) holds with (πe²K_p|P|/2)^{2/p} in place of 2(πe²K_p|P|)^{2/p}. C4(b): for p ≥ 4 the factor 8 can be replaced by 1.
4. C6: the restriction p > 4 is not used in the deduction. The hypothesis on K_p(F_r) is open here.
5. C7 needs the three precisions of Section 8: the λ_p half of C1 is standard, the qualitative form of C4(b) follows from Miheev and Hare, and C6 has a precedent in Hare's Section 4.

**Imported results and where they are used.** (I1) Nazarov's Theorem 1.4: hypotheses are distinct integer frequencies and μ(E) > 0; used for u with A ∩ (m+nF) = ∅ (Lemma 4) and for π_M(F), M large (Lemma 5). (I2): positive spectrum, 1 < p < ∞; used for p > 2 and Λ ⊂ [2,∞). (I3): independent bounded variables; used for a_j²ξ_j. (I4): used in Lemma 1 only.

**Disclosure.** Only the allowed files were opened. One web search result showed, unasked, a few lines of this project's public README (table rows on N127–N134; for N127 it says "no progress yet"). It contained nothing about the claims or their proofs, and I did not open the page. The sheet N132 (allowed) mentions a gluing of finite configurations along
sparse dilations for another problem, without details. Level of the reconstruction: 1.
