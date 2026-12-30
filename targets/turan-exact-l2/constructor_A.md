Curated by Paata Ivanisvili

# N129: the exact L² form of Turán's lemma for two intervals; the best absolute constant is 4 for every n

Problem sheet: `problems/N129-sharp-constant-in-tur-n-s-lemma/`. Target: (X-int) of `targets/turan-measurable-sharp/NOTE.md`.
Started 11:05 AM PT, Tuesday 29 December 2026; proof found 11:25–11:45 AM PT; first version 11:50 AM–12:10 PM PT; final version (with Section 7 on measurable sets) 1:10 PM PT.

**Status: PROVED** (for intervals, in check). For exponential sums with n real frequencies and an interval J the reproducing kernel at any point outside J is at most its value for polynomials of degree n − 1 (this is (X-int), for every n and R ≥ 1). Hence Turán's inequality sup_I|p| ≤ (4|I|/|J|)^{n−1} sup_J|p| holds for all n and all intervals J ⊂ I; the constant 4 cannot be replaced by a smaller absolute constant. The same for complex frequencies with the factor e^{|I| max|Im λ_j|}. The proof is one page long, elementary and self-contained; it does not use `targets/turan-sharp-constant/constructor_A.md`. For measurable sets (the statement (X)) we prove the case n = 2, the case of polynomials (all n), the case of monotone weights (all n), and a reduction; hence A_2^{meas} = 2. **Not claimed:** (X) for n ≥ 3 and general measurable E, or any bound for A_n^{meas}, n ≥ 3; the exact constant for the sup norm on J for a fixed n.

## 0. Notation

For a list Λ = (λ_1, …, λ_n) ∈ ℂ^n (repetitions allowed) let **H_Λ** be the n-dimensional space spanned by the functions t^k e^{iλt}, λ ∈ Λ, 0 ≤ k < (multiplicity of λ in Λ). If the λ_j are distinct these are the sums Σ c_j e^{iλ_j t}. If all λ_j = 0, H_Λ = 𝒫_{n−1}, the polynomials of degree ≤ n − 1. P_k is the Legendre polynomial. For 0 ≤ a < b put

  κ_n(a, b) = sup{ |q(0)|² / ∫_a^b |q(t)|²dt : 0 ≠ q ∈ 𝒫_{n−1} } = (b − a)^{−1} Σ_{k<n} (2k + 1) P_k((b + a)/(b − a))².

(The functions φ_k(t) = ((2k+1)/(b−a))^{1/2} P_k((2t − a − b)/(b − a)), k < n, are an orthonormal basis of 𝒫_{n−1} in L²(a, b), and the supremum is Σ φ_k(0)².)

## 1. Claims

> **Theorem 1.** Let n ≥ 1, 0 ≤ a < b, and let λ_1, …, λ_n be complex numbers with Im λ_j ≤ 0 (for example real numbers), repetitions allowed. Then for every p ∈ H_Λ
>
>   |p(0)|² ≤ κ_n(a, b) ∫_a^b |p(t)|² dt.
>
> The constant is attained for λ_1 = … = λ_n = 0 and is the best possible one also for real distinct frequencies. If the λ_j are real and not all equal, the inequality is strict for p ≠ 0.
>
> In particular (X-int): for real Λ and R ≥ 1, K_{Λ,[−1,1]}(R, R) = sup{|p(R)|²/∫_{−1}^1|p|² : p ∈ H_Λ} ≤ Σ_{k<n} (k + ½) P_k(R)².
>
> **Theorem 2 (one polynomial for all left ends).** Let n, Λ be as in Theorem 1 and b > 0. For every p ∈ H_Λ there is a polynomial q of degree ≤ n − 1 with q(0) = p(0) and ∫_a^b |q|² ≤ ∫_a^b |p|² for all a ∈ [0, b). Consequently ∫_0^b |q|²ϱ ≤ ∫_0^b |p|²ϱ for every nondecreasing weight ϱ ≥ 0 on (0, b).
>
> **Theorem 3 (Turán's lemma with the exact constant).** Let n ≥ 1, Λ ∈ ℂ^n, p ∈ H_Λ, B = max_j|Im λ_j|, let J ⊂ I be bounded intervals, |J| > 0, r = |I|/|J|. Then
>
>   (1.1) sup_I |p|² ≤ e^{2B|I|} Σ_{k<n} (2k + 1) P_k(2r − 1)² · |J|^{−1}∫_J |p|² dt,
>
> and for n ≥ 2
>
>   (1.2) sup_I |p| ≤ (49/60)^{1/2} (4|I|/|J|)^{n−1} e^{B|I|} sup_J |p|.
>
> So for the constant A_n of the sheet N129 (real frequencies, two intervals): 4·2^{−1/(n−1)} ≤ A_n ≤ 4·(49/60)^{1/(2(n−1))} < 4 for every n ≥ 2, and sup_n A_n = lim_n A_n = 4: the inequality with A = 4 holds for all n, and no smaller absolute constant is possible.
>
> **Corollary 4.** Real frequencies: (a) ‖p‖²_{L^∞(J)} ≤ (n²/|J|) ‖p‖²_{L²(J)}, and n² is best possible. (b) With ρ(r) = 2r − 1 + 2√(r² − r): sup_I|p| ≤ n ρ(r)^{n−1} sup_J|p|. (c) If f(x) = Σ_{j=1}^n b_j e^{μ_j x}, Re μ_j ≥ 0, then |f(0)| ≤ n e^{2(n−1)√a} max_{a≤x≤a+1}|f(x)| for every a > 0 (Halász 1983 has 30n²e^{6n√a} for 0 < a ≤ 1).
>
> **Theorem 5 (power sums).** Let z_1, …, z_n ∈ ℂ, |z_j| ≥ 1, S_k = Σ_j b_j z_j^k, and let m ≥ 0, N ≥ n be integers. Then |S_0|² ≤ κ Σ_{k=m+1}^{m+N} |S_k|², where κ = max{|q(0)|²/Σ_{k=m+1}^{m+N}|q(k)|² : 0 ≠ q ∈ 𝒫_{n−1}}, the value for z_1 = … = z_n = 1.

> **Theorem 6 (measurable sets, special cases of (X)).** Let E ⊂ [0, T] be measurable, |E| = δ > 0, x ∈ [0, T], Λ ∈ ℝ^n, p ∈ H_Λ. The inequality
>
>   (X) |p(x)|² ≤ δ^{−1}Σ_{k<n}(2k + 1)P_k(2T/δ − 1)² ∫_E|p|²
>
> holds (a) for polynomials (Λ = 0) and every n, (b) for n = 2. (c) For a given n it holds for all Λ, E, T, x if it holds in the case x = 0, |p(t)| < |p(0)| for 0 < t ≤ T. (d) For every n, if Im λ_j ≤ 0 and x = 0, it holds with ∫_0^T|p|²ϱ in place of ∫_E|p|² for every nondecreasing ϱ : (0, T) → [0, 1] with ∫ϱ = δ.
>
> **Corollary 7.** For n = 2, real frequencies and measurable E ⊂ I: sup_I|p| ≤ (2|I|/|E| − 1)sup_E|p|, best possible. So A_2^{meas} = 2.

## 2. Claim ledger

| claim | tag |
|---|---|
| Theorem 1 (contains (X-int)) | [proved], Section 3 |
| Theorem 2 | [proved], Section 4 |
| Theorem 3, Corollary 4 | [proved], Section 5 |
| Theorem 5 | [proved], Section 6 |
| Theorem 6, Corollary 7 (measurable sets: n = 2, polynomials, monotone weights, reduction) | [proved], Section 7 |
| rank inequality (Section 7, item 5) | [proved], not used |
| (X) for n ≥ 3 and measurable E | open; [numerical] evidence for it, Section 7 |
| numerical checks of Theorems 1, 5, 6 and of the identity (3.4) | [numerical], `code_A/` (sanity checks only) |

**The idea in three sentences.** Let F be the Fourier transform of the extremal function h for polynomials; F(z) = 1 + O(z^n) at 0. For weights θ_j ≥ 0, Σθ_j = 1, the function m_θ(s) = (Σ_j θ_j/(s − λ_j))^{−1} maps the upper half-plane into itself, m_θ(s) = s + O(1) at ∞, so F ↦ F∘m_θ does not increase the norm in H² (for real λ_j it is Boole's measure preserving map of the line), and m_θ(λ_j) = 0. The function F∘m_θ has essential singularities, but its mean over θ (uniform on the simplex) is entire, by Feynman's formula 1/(v_1⋯v_n) = ∫(Σθ_jv_j)^{−n}dθ; so the mean is the Fourier transform of a function on the same interval, with norm ≤ ‖h‖, and it equals 1 at every λ_j.

## 3. Proof of Theorem 1

**3.1. The function F.** Let h ∈ 𝒫_{n−1} (restricted to [a, b]) be the function with ∫_a^b h q dt = q(0) for all q ∈ 𝒫_{n−1}. It exists by the Riesz theorem, it is real, and ‖h‖²_{L²(a,b)} = κ := κ_n(a, b). Put

  F(z) = ∫_a^b h(t) e^{izt} dt, z ∈ ℂ.

F is entire. Since ∫ h t^k dt = δ_{k0} for 0 ≤ k ≤ n − 1,

  (3.1) F(z) = 1 + Σ_{k≥n} a_k z^k (z ∈ ℂ).

Let ‖h‖_1 = ∫_a^b|h|. Because 0 ≤ a < b,

  (3.2) |F(z)| ≤ ‖h‖_1 e^{−a Im z} if Im z ≥ 0; |F(z)| ≤ ‖h‖_1 e^{b|Im z|} for all z.

**3.2. The maps m_θ.** Let Δ = {θ ∈ [0,1]^n : Σθ_j = 1} with the uniform probability measure; 𝔼 is the mean over θ ∈ Δ. ℂ_+ = {Im s > 0}. Let L = max_j|λ_j| and 𝒟 = ℂ_+ ∪ {s : |s| > 3L}. For s ∈ 𝒟 put

  v_j = v_j(s) = 1/(s − λ_j), W_θ(s) = Σ_j θ_j v_j(s), m_θ(s) = 1/W_θ(s).

*The points v_1, …, v_n lie in an open half-plane {v : Re(cv) > 0} with some c = c(s) ≠ 0.* If s ∈ ℂ_+, then Im(s − λ_j) ≥ Im s > 0 and Im v_j = −Im(s − λ_j)|v_j|² < 0; take c = i. If |s| > 3L, then |s v_j − 1| = |λ_j|/|s − λ_j| ≤ L/(|s| − L) < ½; take c = s. So W_θ(s) ≠ 0 for all θ ∈ Δ, and m_θ(s) is continuous in (θ, s) ∈ Δ × 𝒟 and holomorphic in s.

**Lemma 1.** (i) If s ∈ ℂ_+, then Im m_θ(s) ≥ Im s. (ii) If |s| > 3L, then |m_θ(s) − s| ≤ 3L.

*Proof.* (i) −Im W_θ = Σθ_j Im(s − λ_j)|v_j|² ≥ Im s Σθ_j|v_j|² ≥ Im s |W_θ|² by the Cauchy–Schwarz inequality, and Im m_θ = −Im W_θ/|W_θ|². (ii) |sW_θ − 1| ≤ max_j|sv_j − 1| ≤ L/(|s| − L) < ½, hence |m_θ − s| = |s||1 − sW_θ|/|sW_θ| ≤ 2|s|L/(|s| − L) ≤ 3L. ∎

**Lemma 2 (Feynman's formula).** Let v_1, …, v_n lie in an open half-plane {Re(cv) > 0}. Then for every integer k ≥ n

  (3.3) 𝔼[(Σ_jθ_jv_j)^{−k}] = C(k−1, n−1)^{−1} · Π_j v_j^{−1} · h_{k−n}(1/v_1, …, 1/v_n),

where h_m is the complete homogeneous symmetric polynomial of degree m (the sum of all monomials of degree m; h_0 = 1).

*Proof.* Both sides are homogeneous of degree −k, so we may assume c = 1, Re v_j > 0. For k = n: Π v_j^{−1} = ∫_{(0,∞)^n} e^{−Σx_jv_j}dx = ∫_0^∞ (ϱ^{n−1}/(n−1)!) 𝔼[e^{−ϱΣθ_jv_j}] dϱ = 𝔼[(Σθ_jv_j)^{−n}] (polar coordinates x = ϱθ; the simplex {x_j ≥ 0, Σx_j = ϱ} has measure ϱ^{n−1}/(n−1)! with respect to dx/dϱ). In general let x ∈ ℝ, |x| < min_j Re v_j and |x| < min_{θ}|Σθ_jv_j|. As Σθ_j = 1, Σθ_jv_j − x = Σθ_j(v_j − x), and by the case k = n

  𝔼[(Σθ_jv_j − x)^{−n}] = Π_j (v_j − x)^{−1} = Π_j v_j^{−1}(1 − x/v_j)^{−1} = Π_j v_j^{−1} Σ_{l≥0} h_l(1/v_1, …, 1/v_n) x^l.

The left side is Σ_{l≥0} C(n−1+l, n−1) x^l 𝔼[(Σθ_jv_j)^{−n−l}]. Compare the coefficients of x^{k−n}. ∎

**3.3. The averaged function.** Let ω(s) = Π_j(s − λ_j) and define

  F_Λ(s) = 1 + ω(s) Σ_{k≥n} a_k C(k−1, n−1)^{−1} h_{k−n}(s − λ_1, …, s − λ_n), s ∈ ℂ.

h_{k−n} has C(k−1, n−1) monomials, so the k-th term of the sum is at most |a_k| (|s| + L)^{k−n} in modulus, and the series converges locally uniformly by (3.1). So F_Λ is entire, and F_Λ − 1 is divisible by ω. For s ∈ 𝒟 the set {m_θ(s) : θ ∈ Δ} is compact, so (3.1) may be integrated term by term, and (3.3) with 1/v_j = s − λ_j gives

  (3.4) F_Λ(s) = 𝔼[F(m_θ(s))], s ∈ 𝒟.

**3.4. The norm.** *For every y > 0,*

  (3.5) ∫_ℝ |F_Λ(x + iy)|² dx ≤ ∫_ℝ |F(t)|² dt = 2πκ.

*Proof.* The equality is Plancherel's theorem. By (3.4), |F_Λ|² ≤ 𝔼|F(m_θ)|² on ℂ_+, so it is enough to show ∫_ℝ|F(m_θ(x + iy))|²dx ≤ ∫_ℝ|F|² for every fixed θ. By (3.2), F is bounded in the closed upper half-plane (a ≥ 0), so F is in ℂ_+ the Poisson integral of its boundary values, and by the Cauchy–Schwarz inequality

  |F(z)|² ≤ (1/π)∫_ℝ |F(t)|² Im z/|z − t|² dt, z ∈ ℂ_+.

Let z = m_θ(s), s = x + iy; by Lemma 1(i), z ∈ ℂ_+. For fixed t ∈ ℝ the function g(s) = −1/(m_θ(s) − t) is holomorphic in ℂ_+ and Im g = Im m_θ/|m_θ − t|² > 0. By Lemma 1(ii), g(s) = −1/s + O(|s|^{−2}) as |s| → ∞, s ∈ ℂ_+. Cauchy's theorem for the half-disc {|s − iy| < X, Im s > y} gives, as X → ∞, ∫_{−X}^X g(x + iy)dx = ∫_{arc}ds/s + O(1/X) → iπ (the arc runs from X + iy to −X + iy). So ∫_ℝ Im g(x + iy)dx = π, the integrand being positive. By Tonelli's theorem

  ∫_ℝ|F(m_θ(x + iy))|²dx ≤ (1/π)∫_ℝ|F(t)|² (∫_ℝ Im g(x + iy)dx) dt = ∫_ℝ|F(t)|²dt. ∎

Since F_Λ is continuous on ℂ, Fatou's lemma (y → 0+) gives

  (3.6) ∫_ℝ|F_Λ(x)|²dx ≤ 2πκ.

**3.5. The support.** If s ∈ ℂ_+, then by (3.4), (3.2), Lemma 1(i) and a ≥ 0

  |F_Λ(s)| ≤ ‖h‖_1 𝔼 e^{−a Im m_θ(s)} ≤ ‖h‖_1 e^{−a Im s}.

(*Here R ≥ 1, that is a ≥ 0, is used.*) If Im s ≤ 0 and |s| > 3L, then |F_Λ(s)| ≤ ‖h‖_1 e^{b(|Im s| + 3L)} by (3.4), (3.2) and Lemma 1(ii). On {|s| ≤ 3L} F_Λ is bounded. So with a constant C

  |F_Λ(s)| ≤ C e^{−a Im s} (Im s ≥ 0), |F_Λ(s)| ≤ C e^{b|Im s|} (Im s ≤ 0),

and G(s) = e^{−i(a+b)s/2}F_Λ(s) is entire, |G(s)| ≤ C e^{(b−a)|Im s|/2}, and G ∈ L²(ℝ) by (3.6). By the Paley–Wiener theorem G is the Fourier transform of a function in L²(−(b−a)/2, (b−a)/2). So there is h_Λ ∈ L²(a, b) with

  (3.7) F_Λ(s) = ∫_a^b h_Λ(t)e^{ist}dt (s ∈ ℂ), ∫_a^b|h_Λ|²dt = (1/2π)∫_ℝ|F_Λ|² ≤ κ.

**3.6. End of the proof.** Let λ ∈ Λ have multiplicity μ and let 0 ≤ k < μ. Since F_Λ − 1 is divisible by (s − λ)^μ, ∫_a^b h_Λ(t)t^ke^{iλt}dt = (−i d/ds)^kF_Λ(λ) = δ_{k0}, which is the value of t^ke^{iλt} at t = 0. By linearity

  (3.8) p(0) = ∫_a^b h_Λ(t)p(t)dt for all p ∈ H_Λ,

and |p(0)|² ≤ κ∫_a^b|p|² by the Cauchy–Schwarz inequality and (3.7).

*Best constant.* For Λ = (0, …, 0) equality holds for some p ≠ 0 by the definition of κ_n. The polynomials of degree ≤ n − 1 are limits, uniformly on compact sets, of sums with frequencies 0, ε, …, (n−1)ε, ε → 0; so the constant is best possible for real distinct frequencies too.

*Strictness.* Let the λ_j be real and not all equal. For x ∈ ℝ ∖ Λ, m_θ(x) = (Σθ_j/(x − λ_j))^{−1} is defined and real for almost every θ (all θ outside a hyperplane), and by letting y → 0+ in (3.4) (bounded convergence, (3.2)) F_Λ(x) = 𝔼F(m_θ(x)). For real frequencies m_θ preserves Lebesgue measure (Remark 1 below; equal λ_j are combined, their weights added), so 2πκ − ∫|F_Λ|² = ∫_ℝ𝔼|F(m_θ(x)) − F_Λ(x)|²dx. If this were 0, then for some x the function θ ↦ F(m_θ(x)) would be constant almost everywhere; but m_θ(x) takes all values of some interval, and F would be constant, which is impossible for a nonzero function of L²(ℝ). So ‖h_Λ‖² < κ, and the inequality is strict. ∎

**Proof of (X-int).** Substitute t = R − x: for p ∈ H_Λ the function t ↦ p(R − t) lies in H_{−Λ}, and x ∈ [−1, 1] corresponds to t ∈ [R − 1, R + 1], (b + a)/(b − a) = R, b − a = 2. So |p(R)|² ≤ ½Σ_{k<n}(2k + 1)P_k(R)²∫_{−1}^1|p|². ∎

**Remark 1 (Boole).** For real distinct λ_j and θ_j > 0 the map m_θ preserves Lebesgue measure on ℝ: on each of the n intervals between consecutive poles it increases from −∞ to ∞, and the n solutions x_i(y) of m_θ(x) = y are the roots of ω(x) − yΣ_jθ_jΠ_{k≠j}(x − λ_k) = 0, so Σx_i(y) = y + Σλ_j and Σdx_i/dy = 1. So for real frequencies (3.5) holds on the real line with an elementary proof: ∫|F(m_θ(x))|²dx = ∫|F|².

**Remark 2 (the function h_Λ).** Let ψ_Λ be the solution of Π_j(d/dt + iλ_j)ψ_Λ = δ_0 with support in [0, ∞) (for Λ = 0: t^{n−1}/(n−1)!) and let g be defined by t^{n−1}g(t)/(n−1)! = w(t), w^{(n)} = δ_0 − h, w = 0 for t < 0. Then h_Λ = −Π_j(d/dt + iλ_j)[gψ_Λ] for t > 0: the fundamental solution is cut off by a function of t alone, which is the optimal one for polynomials. (This is how the proof was found; it is not used.)

## 4. Proof of Theorem 2

For h ∈ L²(0, ∞) let ĥ(z) = ∫_0^∞h(t)e^{izt}dt, a function of the Hardy space H²(ℂ_+), and F_{Λ,h}(s) = 𝔼[ĥ(m_θ(s))], s ∈ ℂ_+. The proof of (3.5) used only that F is the Poisson integral of its boundary values in L²; so ∫_ℝ|F_{Λ,h}(x + iy)|²dx ≤ 2π‖h‖² for y > 0, F_{Λ,h} ∈ H²(ℂ_+), and F_{Λ,h} is the transform of a function 𝒞h ∈ L²(0, ∞) with ‖𝒞h‖ ≤ ‖h‖. So 𝒞 is a linear contraction of L²(0, ∞).

(i) *𝒞 maps L²(a, ∞) into L²(a, ∞) for a ≥ 0.* Let h ∈ L²(a, ∞) and let e^{−iaz}ĥ(z) = k̂(z), k(t) = h(t + a). For s ∈ ℂ_+ the function E_θ(s) = e^{ia(m_θ(s) − s)} has modulus ≤ 1 by Lemma 1(i), and e^{−ias}F_{Λ,h}(s) = 𝔼[E_θ(s)k̂(m_θ(s))]. As before the right side belongs to H²(ℂ_+). So 𝒞h ∈ L²(a, ∞).

(ii) *If h ∈ L²(0, b) and ∫_0^bh t^kdt = 0 for 1 ≤ k ≤ n − 1, then 𝒞h ∈ L²(0, b) and ∫_0^b(𝒞h)p dt = p(0)∫_0^bh dt for p ∈ H_Λ.* This is what was proved in 3.3, 3.5 and 3.6 with a = 0 for F = ĥ = c + Σ_{k≥n}a_kz^k, c = ∫h, instead of (3.1).

Let p ∈ H_Λ. The functional h ↦ ∫_0^b(𝒞h)p dt on L²(0, b) is bounded, so it is h ↦ ∫_0^bhq dt with some q ∈ L²(0, b). By (ii), ∫_0^bh(q − p(0))dt = 0 for all h ∈ L²(0, b) orthogonal to t, …, t^{n−1}; so q − p(0) is a linear combination of t, …, t^{n−1}. So q ∈ 𝒫_{n−1} and q(0) = p(0). If 0 ≤ a < b and h ∈ L²(a, b), then by (i) |∫_a^bhq| = |∫_a^b(𝒞h)p| ≤ ‖h‖(∫_a^b|p|²)^{1/2}. So ∫_a^b|q|² ≤ ∫_a^b|p|². The statement on weights follows by integration in a, because a nondecreasing ϱ ≥ 0 is (almost everywhere) ϱ(0+) + ν((0, t]) with a positive measure ν. ∎

## 5. Proof of Theorem 3 and Corollary 4

**(1.1).** Let t_0 ∈ I. *Case 1: t_0 is not an interior point of J.* We may assume that t_0 is to the left of J (reflection t → −t replaces λ_j by −λ_j and keeps B). Let J = [t_0 + a, t_0 + b], 0 ≤ a < b ≤ |I|. The function q(t) = e^{Bt}p(t_0 + t) belongs to H_{Λ′} with λ_j′ = λ_j − iB, Im λ_j′ ≤ 0. By Theorem 1

  |p(t_0)|² = |q(0)|² ≤ κ_n(a, b)∫_a^be^{2Bt}|p(t_0 + t)|²dt ≤ κ_n(a, b)e^{2B|I|}∫_J|p|².

Here (b + a)/(b − a) = 1 + 2a/|J| ≤ 1 + 2(|I| − |J|)/|J| = 2r − 1, and P_k is ≥ 1 and nondecreasing on [1, ∞). *Case 2: t_0 is an interior point of J = [c, d].* By Case 1 with J replaced by [t_0, d] and by [c, t_0] (and I by the same interval; r = 1, P_k(1) = 1, Σ_{k<n}(2k + 1) = n²)

  (d − t_0)|p(t_0)|² ≤ n²e^{2B|J|}∫_{t_0}^d|p|², (t_0 − c)|p(t_0)|² ≤ n²e^{2B|J|}∫_c^{t_0}|p|².

Add the two inequalities: |J||p(t_0)|² ≤ n²e^{2B|J|}∫_J|p|², and n² ≤ Σ_{k<n}(2k + 1)P_k(2r − 1)². ∎

**(1.2).** All zeros of P_k(2x − 1) lie in (0, 1) and its leading coefficient is C(2k, k). So 0 < P_k(2r − 1) ≤ C(2k, k)r^k for r ≥ 1. Let c_k = (2k + 1)C(2k, k)²16^{−k}. Then c_0 = 1, c_1 = ¾, c_{k+1}/c_k = (2k + 1)(2k + 3)/(2k + 2)² < 1. With X = 16r² ≥ 16 and n ≥ 2

  Σ_{k<n}(2k + 1)P_k(2r − 1)² ≤ Σ_{k<n}c_kX^k ≤ X^{n−1}(c_{n−1} + Σ_{i≥1}X^{−i}) ≤ X^{n−1}(¾ + 1/15) = (49/60)(4r)^{2(n−1)}.

Insert this in (1.1) and use |J|^{−1}∫_J|p|² ≤ sup_J|p|². ∎

**The constants A_n.** The upper bound is (1.2) with B = 0. The lower bound is classical (see the sheet): the polynomial T_{n−1} on J = [−1, 1], I = [−1, 2r − 1] is a limit of sums with n real frequencies, T_{n−1}(2r − 1) ≥ ½(2r − 1 + 2√(r² − r))^{n−1}, and (2r − 1 + 2√(r² − r))/r → 4 as r → ∞. ∎

**Corollary 4.** (a) is (1.1) with I = J, B = 0; for polynomials and t_0 an end of J there is equality in κ_n(0, b) = n²/b. (b) By Laplace's integral P_k(cosh η) = (1/π)∫_0^π(cosh η + sinh η cos φ)^kdφ ≤ e^{kη} (η ≥ 0), and with cosh η = 2r − 1 we have e^η = ρ(r); so Σ_{k<n}(2k + 1)P_k(2r − 1)² ≤ n²ρ(r)^{2(n−1)}. (c) f(x) = p(x) with λ_j = −iμ_j, Im λ_j = −Re μ_j ≤ 0; Theorem 1 with [a, a + 1] gives |f(0)|² ≤ Σ_{k<n}(2k + 1)P_k(2a + 1)² max_{[a,a+1]}|f|² ≤ n²e^{2(n−1)η}max|f|² with cosh η = 1 + 2a, that is η = 2 arsinh√a ≤ 2√a. ∎

## 6. Proof of Theorem 5

Let h(k), m < k ≤ m + N, be the vector with Σ_kh(k)q(k) = q(0) for q ∈ 𝒫_{n−1} and Σ_k|h(k)|² = κ (as N ≥ n, |q(0)|² ≤ κΣ|q(k)|² with a finite κ, and h is the representing vector). F(u) = Σ_kh(k)u^k is a polynomial of degree ≤ m + N, and (u d/du)^iF(1) = δ_{i0} for i < n, so F(u) = 1 + Σ_{k=n}^{m+N}β_k(1 − u)^k. For |u| < 1 put v_j = 1/(1 − u/z_j). As |u/z_j| < 1, Re v_j > ½. Let W_θ = Σθ_jv_j, b_θ(u) = 1 − 1/W_θ(u). Re W_θ > ½ gives |b_θ(u)| < 1; b_θ is holomorphic in the unit disc and b_θ(0) = 0, so |b_θ(u)| ≤ |u|. Define the polynomial

  F_z(u) = 1 + Π_j(1 − u/z_j)·Σ_{k=n}^{m+N}β_kC(k−1, n−1)^{−1}h_{k−n}(1 − u/z_1, …, 1 − u/z_n)

of degree ≤ m + N. By Lemma 2, F_z(u) = 𝔼[F(b_θ(u))] for |u| < 1. By Littlewood's subordination theorem ∫_0^{2π}|F(b_θ(ϱe^{iφ}))|²dφ ≤ ∫_0^{2π}|F(ϱe^{iφ})|²dφ for ϱ < 1; so the sum of the squares of the moduli of the coefficients of F_z is at most κ. Since |F(w)| ≤ C|w|^{m+1} for |w| ≤ 1, also |F_z(u)| ≤ C|u|^{m+1}. So F_z(u) = Σ_{k=m+1}^{m+N}h_z(k)u^k, Σ|h_z(k)|² ≤ κ, and F_z(z_j) = 1 for all j, that is Σ_kh_z(k)S_k = S_0. ∎

## 7. Measurable sets: what is proved, and what is missing for (X)

Put ϕ_n(δ, T) = 1/κ_n(T − δ, T) = δ/S_n(2T/δ − 1), S_n(R) = Σ_{k<n}(2k + 1)P_k(R)², 0 < δ ≤ T. So (X) says: |p(x)|²ϕ_n(δ, T) ≤ ∫_E|p|² for p ∈ H_Λ, Λ real, E ⊂ [0, T] measurable, |E| = δ, x ∈ [0, T].

**Lemma 3.** ϕ_n is homogeneous of degree 1, nonincreasing in T, and subadditive: ϕ_n(δ_1 + δ_2, T_1 + T_2) ≤ ϕ_n(δ_1, T_1) + ϕ_n(δ_2, T_2). The function f(d) = ϕ_n(d, 1) is convex on (0, 1], f(0+) = 0.

*Proof.* The first two statements are clear (P_k is positive and nondecreasing on [1, ∞)). f(d) = min{∫_{1−d}^1 q² : q ∈ 𝒫_{n−1} real, q(0) = 1}; the minimum is attained at a unique q_d that depends smoothly on d, so f′(d) = q_d(1 − d)². After the affine map [1 − d, 1] → [−1, 1] and with R = 2/d − 1, q_d(1 − d) = c(R) := Σa_kP_k(R)/Σa_kP_k(R)², a_k = 2k + 1, k < n. We show that c is nonincreasing on [1, ∞); then f′ is nondecreasing in d. Let ℓ_k = P_k′/P_k = Σ_i 1/(R − x_{i,k}), x_{i,k} the zeros of P_k. As the zeros of P_k and P_{k+1} interlace, 0 ≤ ℓ_j ≤ ℓ_k for j ≤ k, and by integration from 1 (P_k(1) = 1) 1 ≤ P_j ≤ P_k. The numerator of c′ is, after symmetrization,

  (Σa_jP_j′)(Σa_kP_k²) − (Σa_jP_j)(Σ2a_kP_kP_k′) = ½Σ_{j,k}a_ja_kP_jP_k[ℓ_jP_k + ℓ_kP_j − 2ℓ_kP_k − 2ℓ_jP_j],

and for j ≤ k the bracket is ≤ ℓ_kP_k + ℓ_kP_j − 2ℓ_kP_k − 2ℓ_jP_j ≤ ℓ_k(P_j − P_k) ≤ 0. So f is convex. Finally ϕ_n(δ, T) = T f(δ/T) and T_1f(d_1) + T_2f(d_2) ≥ (T_1 + T_2)f((T_1d_1 + T_2d_2)/(T_1 + T_2)). ∎

**Theorem 6.** (a) (X) holds for polynomials, Λ = (0, …, 0), for every n. (b) (X) holds for n = 2. (c) *Reduction.* For a given n, (X) for all real Λ follows from the case x = 0, |p(t)| < |p(0)| for 0 < t ≤ T. (d) If Im λ_j ≤ 0, ϱ : (0, T) → [0, 1] is nondecreasing and ∫_0^Tϱ = δ > 0, then |p(0)|²ϕ_n(δ, T) ≤ ∫_0^T|p|²ϱ dt for p ∈ H_Λ.

*Proof of (a) for x = 0.* For n = 1 this is trivial; let n ≥ 2. Let q minimize ∫_E|q|² over q ∈ 𝒫_{n−1}, q(0) = 1. Then q is real and ∫_E q(t)r(t) t dt = 0 for r ∈ 𝒫_{n−2}. If q had fewer than n − 1 sign changes in (0, T), we could take for r the product of the factors t − (sign change) and get a contradiction. So q(t) = Π_{i=1}^{n−1}(1 − t/z_i) with z_i ∈ (0, T). Let φ(t) = T − |E ∩ [t, T]|. Then t ≤ φ(t) ≤ T, |φ(t) − φ(s)| ≤ |t − s|, and φ maps the measure 1_E dt to Lebesgue measure on [T − δ, T]. Put q̃(u) = Π(1 − u/φ(z_i)). As φ(z_i) ≥ z_i,

  |1 − φ(t)/φ(z_i)| = |φ(z_i) − φ(t)|/φ(z_i) ≤ |z_i − t|/z_i (0 ≤ t ≤ T),

so |q̃(φ(t))| ≤ |q(t)| and ϕ_n(δ, T) ≤ ∫_{T−δ}^T|q̃|² = ∫_E|q̃∘φ|²dt ≤ ∫_E|q|².

*Proof of (c), and of (a) for all x.* Let x = 0, |p(0)| = 1, and let A = {t ∈ [0, T] : |p(t)| ≥ 1}. A is closed, 0 ∈ A, and [0, T] ∖ A is a union of disjoint intervals with left ends y_i ∈ A, |p(y_i)| = 1, lengths T_i, and |p| < 1 in them. Let δ_i be the measure of E in the i-th interval. The special case, applied to t ↦ p(y_i + t) on [0, T′], T′ ↑ T_i, gives ∫|p|² ≥ ϕ_n(δ_i, T_i) over the part of E in this interval. On E ∩ A we have |p| ≥ 1, so ∫_{E∩A}|p|² ≥ |E ∩ A| ≥ ϕ_n(|E ∩ A|, |E ∩ A|) ≥ ϕ_n(|E ∩ A|, |A|). By Lemma 3 (finitely many intervals first, then the limit) the sum is at least ϕ_n(δ, T). For x ∈ (0, T) apply this to t ↦ p(x + t) on [0, T − x] and to t ↦ p(x − t) on [0, x] and add, again by Lemma 3.

*Proof of (b).* By (c) let x = 0, p(0) = 1, |p| < 1 on (0, T]. If λ_1 = λ_2, then |p| = |1 + bt| and (a) applies. Otherwise let y = |λ_1 − λ_2|/2 > 0; after multiplication by e^{−i(λ_1+λ_2)t/2}, p(t) = cos yt + b sin yt with b ∈ ℂ. Let p_1 = Re p = cos yt + β sin yt, β = Re b. Then |p_1| ≤ |p|. Write β = −cot(yz), 0 < z < π/y; so p_1(t) = sin(y(z − t))/sin(yz). As |p_1| < 1 for small t > 0, p_1′(0) = −y cot(yz) ≤ 0 and yz ≤ π/2. As |p_1(2z)| = 1, T < 2z. So |z − t| ≤ z and y|z − t| ≤ yz ≤ π/2 for 0 ≤ t ≤ T, and since (sin s)/s decreases on (0, π/2],

  |p(t)| ≥ |p_1(t)| = sin(y|z − t|)/sin(yz) ≥ |1 − t/z| (0 ≤ t ≤ T).

By (a), ∫_E|p|² ≥ ∫_E(1 − t/z)²dt ≥ ϕ_2(δ, T).

*Proof of (d).* Let q ∈ 𝒫_{n−1} be the polynomial of Theorem 2 for b = T. Then ∫|p|²ϱ ≥ ∫|q|²ϱ = ∫_0^1(∫_{{ϱ>s}}|q|²dt)ds ≥ |q(0)|²∫_0^1ϕ_n(|{ϱ > s}|, T)ds ≥ |p(0)|²ϕ_n(δ, T) by (a) and Jensen's inequality for the convex function δ ↦ ϕ_n(δ, T) (with the value 0 at δ = 0). ∎

**Corollary 7.** For n = 2, real frequencies and measurable E ⊂ I, |E| > 0: sup_I|p| ≤ (2|I|/|E| − 1) sup_E|p|, and this is best possible. So A_2^{meas} = A_2 = 2.

*Proof.* Let |p| attain its maximum over I at x. On one side of x the density of E is at least |E|/|I|; let this side be [0, T] with x = 0, |p(0)| = 1. If E meets A (as in the proof of (c)) there is nothing to prove. Otherwise one of the intervals of [0, T] ∖ A has δ_i/T_i ≥ |E|/|I|, and by the proof of (b) |p(y_i + t)| ≥ |1 − t/z| there. For polynomials of degree 1 Remez' inequality gives sup|1 − t/z| ≥ (2T_i/δ_i − 1)^{−1} over any set of measure δ_i in [0, T_i]. Polynomials of degree 1 show that the constant is best possible. ∎

**What is missing for (X) with n ≥ 3.** Ideas tried, and the points where they stop:

1. *The averaging of Section 3 does not respect gaps.* If h is supported in E, 𝒞h is supported in the convex hull of E; on a gap of E it equals Σ_{k=1}^{n−1}κ_k(t)∫_{E∩[0,t]}τ^kh(τ)dτ with functions κ_k that depend on Λ. It vanishes only if the partial moments vanish, that is, if every component of E is used separately. This must be so: for a fixed set with gaps coinciding frequencies are not the worst case (NOTE.md, remark 2).
2. *Pointwise comparison after the reduction (c)*, which gives n = 2, fails for n ≥ 3 even for intervals: it would give the Chebyshev value in the sup norm, which is false (paper `turan-constant`, Proposition H).
3. *Theorem 2 for all pairs (x, b)* (one polynomial for the running maximum of |p| to the left of b) does not suffice: a function log|p| with bumps at many scales, the bumps of scale 2^{−k} having height h − kη and relative width ≈ η², seems to be compatible with all these inequalities (heuristic computation), although such p should not exist.
4. *Merging two frequencies.* With K(a, b, …) = K_{Λ,[−1,1]}(R, R): K(a, b, …)² ≤ K(a, a, …)K(b, b, …) is false in general for R ≥ 2, n ≥ 4 (numerically); K(a, b, …) ≤ max{K(a, a, …), K(b, b, …)} fails when a heavy cluster lies between a and b. The positivity approach (K, or ∫|h_Λ|², as a positive definite function of Λ) fails for K at n = 2 and for ∫|h_Λ|² at n = 4.
5. *A rank inequality* [proved, not used]. Let p ∈ H_Λ (n terms), x ∈ ℝ, w > 0, and let a_1, …, a_r be real numbers with |p| ≤ A on x + a_i − a_j + [−w, w] for all i ≠ j. Then the operator B on L²(0, w) with kernel p(x + s − t) has at most n/r singular values larger than (r − 1)wA. (The operator on the sum of r copies of L²(0, w) with blocks p(x + a_i − a_j + s − t) has rank ≤ n; its diagonal blocks are B and its off-diagonal part has norm ≤ (r − 1)wA; use Weyl's inequality.) So bumps of |p| of comparable width share the n degrees of freedom. This excludes the example in 3 for small η when consecutive scales are comparable. A proof of (M), or of problem N234, from it would have to sum over an unbounded number of scales without losing a factor n at each scale; we did not succeed.

*Numerical evidence for (X)* (`code_A/check_measurable.py` and a search with n = 5, δ/T = 0.5 and 0.85, optimization over Λ and E): no ratio above 1; values near 1 occur only for nearly coinciding frequencies, and there the optimal E is [T − δ, T]. For frequencies in a progression with period < T the ratio is far below 1.

## 8. What this means for the question of the sheet; what stays open

* For two intervals the question "is A_∞ = 4?" and the determination of the best absolute constant in Nazarov's inequality (∗) (also with the factor e^{|I|max|Im λ_j|}) are answered: the inequality holds with A = 4 for every n and not with any smaller A. `targets/turan-sharp-constant/constructor_A.md` gave A_n → 4 with a factor Cn^C; here there is no loss, and the proof is independent of it.
* Open: the exact value of A_n for each finite n in the sup norm (only 4·2^{−1/(n−1)} ≤ A_n ≤ 4(49/60)^{1/(2(n−1))}), and measurable sets E in place of J for n ≥ 3. There (X) would give A_n^{meas} ≤ 4 for all n in the same way as (1.2) follows from (1.1), and by Theorem 6(c) it is enough to prove it for sums whose modulus on [0, T] is largest at 0 only. For n = 2 the measurable constant is settled (Corollary 7).

## 9. Literature

Read (full text or the relevant sections):

* T. Erdélyi, *Inequalities for exponential sums*, Sb. Math. 208 (2017), no. 3, 433–464 (Russian original: Mat. Sb. 208 (2017), no. 3), DOI 10.1070/SM8670, arXiv:1602.02315v1 and the author's version of 8 November 2016. Section 1 records for f ∈ ℰ_n^+ (n exponentials e^{λt}, Re λ_j ≥ 0): |f(0)| ≤ cn⁵‖f‖_{L^∞[0,1]} (Halász, quoted from Turán's book), |f(0)| ≤ 2n‖f‖_{L²[0,1]} (G. Kós, *Two Turán type inequalities*, Acta Math. Hungar. 119 (2008), 219–226), |f(0)| ≤ (πn/2)‖f‖_{L²[0,1]} (S. Denisov; (1.5) there), the lower bound n for real frequencies, and the constant n for real exponents λ_j ≥ 0 and real coefficients. After (1.7): "We suspect that the above inequality [|f(0)| ≤ n‖f‖_{L²[0,1]}] holds for all f ∈ 𝒯_n or perhaps for all f ∈ ℰ_n^+ at least with n replaced by (1 + ε_n)n". **The case [a, b] = [0, 1] of Theorem 1 proves this for all f ∈ ℰ_n^+, with n itself.**
* R. Zhang, *Optimal extrapolation bounds for sparse Fourier sums*, arXiv:2607.10501v2 (13 October 2026). Theorem 1.1: |g(x)| ≤ Ck e^{4k arcosh x}‖g‖_{L²[−1,1]} for k real frequencies, x ≥ 1. At the end of Section 1.2.4: the frequency collision limit gives sup|g(x)|²/‖g‖² ≥ Σ_{m<k}((2m+1)/2)P_m(x)², "the sharp comparison remains open in general", "A natural question is whether equality holds." **Theorem 1 (that is (X-int)) answers this question: equality holds for all k and x ≥ 1.** The author proves the analogous exact statement for the norm with weight e^{α(t−1)} on (−∞, 1] (his (18), Laguerre polynomials); that weight is infinite in length and the frequencies decouple there step by step (Takenaka–Malmquist basis); the method does not give the interval.
* An unrefereed preprint of December 2026 on leverage scores of sparse Fourier sums (found by web search) has the end-point bound 2500s²/σ on [−σ, σ]; not sharp.
* O. Friedland, arXiv:2606.24823, F. Nazarov's paper of 1993 and Halász's paper of 1983 as quoted on the sheet.

Searches (29 December 2026): arXiv API (abstracts: exponential sums and extrapolation / Nikolskii / Turán / real frequencies; Fourier-sparse; exponential polynomials and sharp; power sums and Turán) and eight web searches for the exact constants, for a proof of Erdélyi's or Zhang's question, and for the use of measure preserving rational maps in this context. Nothing found that contains Theorems 1, 2, 3 or 5.

Verdicts. Theorem 1 with [a, b] = [0, b], real λ-exponents and real coefficients: KNOWN (Erdélyi). Theorem 1 in general, Theorem 2, Theorem 3, Corollary 4, Theorem 5: NEW AS FAR AS WE CAN TELL. Theorem 6 and Corollary 7 (elementary) were not searched for separately; part (a), the L² Remez inequality for polynomials, may well be known. Kós, Denisov, Turán's book, Boole, Letac and Littlewood are cited from secondary sources and were not read.

Credit for the tools: Boole's theorem on rational functions x − Σc_k/(x − μ_k) (G. Boole, Phil. Trans. Roy. Soc. London 147 (1857), 745–803; G. Letac, Proc. Amer. Math. Soc. 67 (1977), 277–286); the norm of a composition operator on H² of a half-plane is the square root of the angular derivative at ∞ (S. J. Elliott, M. T. Jury, Bull. London Math. Soc. 44 (2012), 489–495) – our (3.5) is the easy half of this theorem and is proved in the text; Littlewood's subordination theorem (1925); Feynman's parametrisation formula (a Dirichlet average, equivalent to the Hermite–Genocchi formula for v ↦ 1/v). The dual formulation (interpolate e^{iRλ} at the frequencies by functions of small norm with spectrum in J) is standard since Turán and Halász. We did not find the combination "average the compositions over the simplex so that the essential singularities cancel" anywhere.

## 10. The steps an auditor should attack hardest

1. (3.4) on both parts of 𝒟: the half-plane condition in Lemma 2 and the interchange of the series and the mean. In particular F_Λ is *defined* by a series and is entire; the representation by the mean is claimed only on 𝒟 (and almost everywhere on ℝ).
2. (3.5): the normalisation m_θ(s) = s + O(1) at ∞ uniformly in θ, and the contour integral.
3. 3.5: the bound in the lower half-plane, where Im m_θ(s) may be larger in modulus than Im s; only the uniform bound |m_θ(s) − s| ≤ 3L for |s| > 3L is used.
4. The use of a ≥ 0 (point outside J).

## 11. Proposed sheet text (LaTeX)

```latex
\begin{itemize}
\item \emph{Two intervals: the best absolute constant is $4$, for every $n$} (Theorem E). Let $\lambda_1,\dots,\lambda_n\in\mathbb C$,
$p(t)=\sum_{j=1}^nc_je^{i\lambda_jt}$ (polynomial coefficients are allowed for multiple frequencies, the total number of terms being $n$),
$B=\max_j|\operatorname{Im}\lambda_j|$, $J\subset I$ intervals, $r=|I|/|J|$, and let $P_k$ be the Legendre polynomials. Then
\[
\sup_I|p|^2\le e^{2B|I|}\sum_{k=0}^{n-1}(2k+1)P_k(2r-1)^2\,\frac1{|J|}\int_J|p|^2,
\qquad
\sup_I|p|\le\Bigl(\frac{4|I|}{|J|}\Bigr)^{n-1}e^{B|I|}\sup_J|p| .
\]
The first inequality is sharp for every $n$ and $r$ (equality for polynomials of degree $n-1$, $B=0$). So
$4\cdot2^{-1/(n-1)}\le A_n\le4\,(49/60)^{1/(2(n-1))}<4$ for every $n\ge2$ and $\sup_nA_n=\lim_nA_n=4$: inequality $(*)$ holds with $A=4$ for two intervals
and all $n$, and with no smaller absolute constant. For $I=J$ this is the sharp Nikolskii-type inequality
$\|p\|_{L^\infty(J)}\le n|J|^{-1/2}\|p\|_{L^2(J)}$ for real frequencies.

\emph{Proof in brief.} It is enough to show $|p(0)|^2\le\kappa\int_a^b|p|^2$, $0\le a<b$, $\operatorname{Im}\lambda_j\le0$, where $\kappa$ is the constant for
polynomials of degree $n-1$. Let $h$ represent $q\mapsto q(0)$ on these polynomials in $L^2(a,b)$, $F(z)=\int_a^bh(t)e^{izt}dt=1+O(z^n)$,
$\|h\|^2=\kappa$. For $\theta$ in the simplex $\Delta=\{\theta_j\ge0,\sum\theta_j=1\}$ put $m_\theta(s)=(\sum_j\theta_j/(s-\lambda_j))^{-1}$. This map takes the upper
half-plane into itself, $\operatorname{Im}m_\theta(s)\ge\operatorname{Im}s$, and $m_\theta(s)=s+O(1)$ at infinity; so $\|F\circ m_\theta\|_{H^2}\le\|F\|_{H^2}$ (for real
$\lambda_j$ the map preserves Lebesgue measure on the line: Boole, 1857). Let $F_\Lambda$ be the mean of $F\circ m_\theta$ over $\Delta$. By Feynman's formula
$(n-1)!\int_\Delta(\sum_j\theta_jv_j)^{-n}d\theta=1/(v_1\cdots v_n)$ the mean of $m_\theta^k$, $k\ge n$, is $\prod_j(s-\lambda_j)$ times a polynomial, hence
$F_\Lambda$ extends to an entire function, $F_\Lambda-1$ is divisible by $\prod_j(s-\lambda_j)$, and by the Paley--Wiener theorem $F_\Lambda$ is the Fourier transform of a
function $h_\Lambda\in L^2(a,b)$ with $\|h_\Lambda\|^2\le\kappa$. Since $F_\Lambda(\lambda_j)=1$, $p(0)=\int_a^bh_\Lambda p$, and the Cauchy--Schwarz inequality finishes the
proof. The second inequality follows from $(2k+1)\binom{2k}k^2\le16^k$.

\emph{Novelty.} T.~Erd\'elyi \cite[Section~1, after (1.7)]{Erd} suspected $|f(0)|\le n\|f\|_{L^2[0,1]}$ for $f(t)=\sum_{j=1}^na_je^{\lambda_jt}$,
$\operatorname{Re}\lambda_j\ge0$ (known before with $2n$ (K\'os \cite{Kos}) and $\pi n/2$ (Denisov, in \cite{Erd})); R.~Zhang \cite[Section~1.2.4]{Zh} asked whether the
bound by $\sum_{m<k}\frac{2m+1}2P_m(x)^2$ holds on $[-1,1]$ for $x\ge1$. Theorem~E proves both. Not found in the literature (search of 29 December 2026).
\end{itemize}
\noindent For measurable $E\subset I$ and two real frequencies, $\sup_I|p|\le(2|I|/|E|-1)\sup_E|p|$; so $A_2^{\rm meas}=2$.

\noindent\emph{Open:} the exact values $A_n$ in the sup norm for finite $n\ge3$ ($A_3=2\sqrt2$ is known), and the constants $A_n^{\rm meas}$, $n\ge3$, for measurable sets;
is $\sup_nA_n^{\rm meas}=4$?
```

Bibliography entries: 
`\bibitem{Erd} T.~Erd\'elyi, \emph{Inequalities for exponential sums}, Sb. Math. \textbf{208} (2017), no.~3, 433--464, DOI 10.1070/SM8670, arXiv:1602.02315.`
`\bibitem{Kos} G.~K\'os, \emph{Two Tur\'an type inequalities}, Acta Math. Hungar. \textbf{119} (2008), no.~3, 219--226, DOI 10.1007/s10474-007-6176-5.`
`\bibitem{Zh} R.~Zhang, \emph{Optimal extrapolation bounds for sparse Fourier sums}, arXiv:2607.10501v2 (2026).`
`\bibitem{Boo} G.~Boole, \emph{On the comparison of transcendents, with certain applications to the theory of definite integrals}, Philos. Trans. Roy. Soc. London \textbf{147} (1857), 745--803.`
`\bibitem{EJ} S.~J.~Elliott, M.~T.~Jury, \emph{Composition operators on Hardy spaces of a half-plane}, Bull. Lond. Math. Soc. \textbf{44} (2012), no.~3, 489--495, DOI 10.1112/blms/bdr110.`
