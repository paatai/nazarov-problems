Curated by Paata Ivanisvili

# N129: the sharp constant in Turán's lemma for intervals is asymptotically 4

Written 29 December 2026, 9:55–10:20 AM PT (proof found between 9:00 and 9:30 AM PT). Problem sheet: `problems/N129-sharp-constant-in-tur-n-s-lemma/`.
Earlier results of this project (small frequency spread, two terms, ratios near 1): `paper/turan-constant`. Nothing below uses them.

## 0. Setting and results

For n ≥ 2 an *exponential sum of order n* is p(t) = Σ_{j=1}^n c_j e^{iλ_j t} with c_j ∈ ℂ, λ_j ∈ ℂ. If all λ_j are real we say that p has real frequencies.

* M_n(r), r ≥ 1: the least M such that sup_I |p| ≤ M sup_J |p| for all exponential sums of order n with real frequencies and all intervals J ⊂ I with |I| = r|J|.
* ρ(r) = 2r − 1 + 2√(r² − r). So T_{n−1}(2r − 1) = ½(ρ(r)^{n−1} + ρ(r)^{−(n−1)}), T_k the Chebyshev polynomial.
* A_n: the least A such that sup_I |p| ≤ (A|I|/|J|)^{n−1} e^{|I| max_j |Im λ_j|} sup_J |p| for all exponential sums of order n and all intervals J ⊂ I.
* A_n^{real}: the same with real frequencies only (this is the A_n of the sheet). A_n^{real} ≤ A_n.

C denotes positive absolute constants, which may change from line to line.

**Theorem 1.** There is an absolute constant C such that for all n ≥ 2 and r ≥ 1

  ½ρ(r)^{n−1} ≤ T_{n−1}(2r − 1) ≤ M_n(r) ≤ C n^C ρ(r)^{n−1}.

**Theorem 2.** Let λ_1, …, λ_n ∈ ℂ and p(t) = Σ c_j e^{iλ_j t}.

(a) If Im λ_j ≥ 0 for all j, J is an interval and t lies to the right of J at distance d, then |p(t)| ≤ C n^C ρ(1 + d/|J|)^{n−1} sup_J |p|. (No other factor, although the terms decay towards t.)

(b) For all intervals J ⊂ I, sup_I |p| ≤ C n^C ρ(|I|/|J|)^{n−1} e^{|I| max_j |Im λ_j|} sup_J |p|.

**Corollary 3.** lim A_n = lim A_n^{real} = 4. More precisely 4·2^{−1/(n−1)} ≤ A_n^{real} ≤ A_n ≤ 4(C n^C)^{1/(n−1)}. So A_∞ = 4 on the sheet N129. For every fixed r > 1, M_n(r)^{1/(n−1)} → ρ(r).

**Corollary 4 (a question of Halász, 1983).** For real frequencies, or for Re-parts as in his Theorem 1 (f(x) = Σ b_j e^{μ_j x}, Re μ_j ≥ 0), |f(0)| ≤ C n^C e^{2n√a} max_{a ≤ x ≤ a+1} |f(x)|, 0 < a ≤ 1. So the constant 6 in his bound 30n²e^{6n√a} can be replaced by 2, the constant that the Chebyshev polynomials give; 2 is best possible.

*Proof of the corollaries from the theorems.* ρ(r) ≤ 4r, because ρ(r) = (√r + √(r−1))² ≤ 4r. So Theorem 2(b) gives A_n ≤ 4(C n^C)^{1/(n−1)}. Lower bound: polynomials of degree n − 1 are limits, uniformly on compact sets, of sums with frequencies kε, 0 ≤ k ≤ n − 1, ε → 0; the polynomial T_{n−1} on J = [−1, 1], I = [−1, 2r − 1] gives M_n(r) ≥ T_{n−1}(2r − 1) ≥ ½ρ(r)^{n−1}, and ρ(r)/r → 4 as r → ∞, so A_n^{real} ≥ 4·2^{−1/(n−1)}. Corollary 4: reflect x → −x and use Theorem 2(a) with |J| = 1, d = a: ρ(1 + a) = (√(1+a) + √a)² = e^{2 arsinh √a} ≤ e^{2√a}. The exponent 2 is best possible because of the lower bound in Theorem 1 and arsinh √a = √a + O(a^{3/2}). ∎

Theorem 1 is the case of real frequencies in Theorem 2(b) (upper bound). Theorem 2(b) follows from (a): let t ∈ I ∖ J, say t to the right of J (else reflect; reflection replaces λ_j by −λ_j). Put B = max|Im λ_j| and q(x) = e^{−Bx}p(x) = Σ c_j e^{i(λ_j + iB)x}. By (a), |q(t)| ≤ C n^C ρ(1 + d/|J|)^{n−1} sup_J |q|, and for x ∈ J we have |q(x)|/|p(x)| = e^{−Bx}, so |p(t)| ≤ C n^C ρ^{n−1} sup_{x∈J} e^{B(t−x)}|p(x)| ≤ C n^C ρ^{n−1}e^{B|I|} sup_J|p|. Also 1 + d/|J| ≤ |I|/|J| and ρ is increasing.

**So it remains to prove Theorem 2(a).** By translation and dilation J = [−1, 1] and t = R := 1 + 2d/|J| ≥ 1 (dilation multiplies all λ_j by a positive number and keeps Im λ_j ≥ 0). With r = 1 + d/|J| we have R = 2r − 1 and

  log ρ(r) = log(R + √(R² − 1)) = arcosh R =: E(R).

So the claim is

  (0.1)  |p(R)| ≤ C n^C e^{(n−1)E(R)} sup_{[−1,1]} |p|  (R ≥ 1, Im λ_j ≥ 0).

We may assume that the λ_j are distinct (continuity, or drop equal ones and use fewer terms). Put **N = n − 1 ≥ 1** and **ε = n^{−2}**.

**Idea.** By duality one needs an entire function F of exponential type about 1 with F(λ_j) = e^{iRλ_j} for all j and with L²(ℝ)-norm at most n^C e^{NE(R)}. It is found from the ∂̄-equation. The weight is a sum of translates of the function that is extremal for polynomials (all λ_j equal). Because of a monotonicity property (Lemma 1(d)), a sum of translates is on every horizontal line at least as large as the value for coinciding points, so coinciding frequencies are the worst case.


## 1. The building block

Let Γ = (−∞, −1] ∪ [1, ∞). For s ∈ ℂ ∖ Γ let w = w(s) = √(1 − s²) with Re w > 0. Put

  φ_0(s) = Re w − log|(1 + w)/s| (s ∉ Γ), φ_0 = 0 on Γ, φ_0(0) = −∞;  v(s) = φ_0(s) − log|s|, that is v = Re w − log|1 + w| off Γ and v = −log|s| on Γ.

**Lemma 1.**
(a) v is continuous on ℂ, v(0) = 1 − log 2, and |v(s) − v(s′)| ≤ |s − s′| for all s, s′.
(b) φ_0 and v are subharmonic on ℂ.
(c) φ_0(s) ≤ |Im s|.
(d) For fixed η > 0 the function x ↦ φ_0(x − iη) on ℝ is even and nondecreasing in |x|. So φ_0(x − iη) ≥ φ_0(−iη) = √(1 + η²) − arsinh(1/η).
(e) For η > 0 and x ∈ ℝ: exp{−(φ_0(x − iη) − φ_0(−iη))} ≤ min{1, e(η/√(x² + η²) + η)}.
(f) Let R > 1 and x_0 = (R² − 1)^{−1/2}. Then min_{x>0} [Rx − φ_0(−ix)] = E(R) = arcosh R, it is attained at x_0, and for θ ≥ 0
  R x_0(1 + θ) − φ_0(−ix_0(1 + θ)) ≤ E(R) + θ²/2.

*Proof.* (a) When s tends to a point x of Γ, w tends to a purely imaginary number with |w|² = x² − 1, so Re w → 0 and |1 + w| → |x|. So v is continuous. Off Γ, w′ = −s/w, hence (w − log(1 + w))′ = (w/(1 + w))·(−s/w) = −s/(1 + w), so |∇v| = |s|/|1 + w|. As s² = (1 − w)(1 + w) and |1 − w| ≤ |1 + w| (because Re w ≥ 0), |∇v| ≤ 1. A segment that is not contained in ℝ meets Γ in at most one point, so the Lipschitz bound follows by integration, and for real segments by continuity.

(b) The map z = ξ + iτ ↦ s = sin z is conformal from {|ξ| < π/2} onto ℂ ∖ Γ, and there w = cos z, Re w = cos ξ cosh τ, (1 + w)/s = cot(z/2), |cot(z/2)|² = (cosh τ + cos ξ)/(cosh τ − cos ξ). So

  (1.1) φ_0 = cos ξ cosh τ − artanh(cos ξ/cosh τ), Im s = cos ξ sinh τ.

φ_0 is harmonic off Γ ∪ {0}. Near a point of Γ ∖ {±1} we have cos ξ → 0 and cosh τ → a number > 1, so (1.1) gives φ_0 = cos ξ (cosh τ − 1/cosh τ) + O(cos³ξ) ≥ 0 = the value on Γ; so the sub-mean value inequality holds at the points of Γ ∖ {±1}. φ_0 is continuous at ±1, and a function that is continuous in a disc and subharmonic in the punctured disc is subharmonic. Near 0, φ_0 = log|s| + v with v harmonic. So φ_0 is subharmonic on ℂ. v is harmonic near 0 and differs from φ_0 by a harmonic function elsewhere; so v is subharmonic.

(c) On Γ and at 0 this is clear. Else, by (1.1) and artanh u ≥ u (0 ≤ u < 1), φ_0 ≤ cos ξ (cosh τ − 1/cosh τ) = cos ξ sinh²τ/cosh τ ≤ cos ξ |sinh τ| = |Im s|.

(d) Evenness: w(−s̄) is the conjugate of w(s). The complex derivative of w − log(1 + w) + log s is −s/(1 + w) + 1/s = w/s. So ∂_xφ_0 = Re(w/s) = Re(w s̄)/|s|². Let s = x − iη and w = a + ib, a > 0. From w² = 1 − x² + η² + 2ixη we get ab = xη and a² − b² = 1 − x² + η². So Re(w s̄) = ax − bη = x(a² − η²)/a. The number T = a² is the positive root of T² − (1 − x² + η²)T − x²η² = 0, and at T = η² the left side is −η² < 0. So a² > η², and ∂_xφ_0 has the sign of x. The value at x = 0: w = √(1 + η²), |(1 + w)/s| = (1 + √(1 + η²))/η = e^{arsinh(1/η)}.

(e) The bound by 1 is (d). For |x| ≤ 1, by (a), φ_0(x − iη) − φ_0(−iη) = log(√(x² + η²)/η) + v(x − iη) − v(−iη) ≥ log(√(x² + η²)/η) − 1. For |x| > 1, by (d) and the case x = 1, φ_0(x − iη) − φ_0(−iη) ≥ log(√(1 + η²)/η) − 1 ≥ log(1/η) − 1.

(f) Let h(x) = Rx − √(1 + x²) + arsinh(1/x). Then h′(x) = R − √(1 + x²)/x and h″(x) = 1/(x²√(1 + x²)) > 0. So the minimum is at x_0, where √(1 + x_0²) = R x_0, and h(x_0) = arsinh √(R² − 1) = arcosh R. For x ≥ x_0, h″ ≤ x_0^{−2}; so h(x_0(1 + θ)) ≤ h(x_0) + θ²/2. ∎

**Lemma 2 (poles in the upper half-plane).** For β > 0 let P_β(x) = β/(π(x² + β²)), v_β(s) = ∫_ℝ v(s − x)P_β(x)dx, and v_0 = v. For β ≥ 0 let φ_β(s) = log|s − iβ| + v_β(s). Let π_β be the probability measure P_β(x)dx if β > 0 and the unit mass at 0 if β = 0. Then
(a) v_β is subharmonic and |v_β(s) − v_β(s′)| ≤ |s − s′|; φ_β is subharmonic;
(b) φ_β(s) ≤ |Im s|;
(c) for η > 0, φ_β(x − iη) ≥ φ_0(−iη), and for κ ∈ {1, 2}
  exp{−κ(φ_β(x − iη) − φ_0(−iη))} ≤ ∫ min{1, e(η/√((x − x′)² + η²) + η)}^κ dπ_β(x′).

*Proof.* For β = 0 this is Lemma 1. Let β > 0. By Lemma 1(a) and v(x) = −log|x| (|x| ≥ 1), |v(s)| ≤ C + |Im s| + log(1 + |s|). So the integral converges locally uniformly, and (a) follows from Lemma 1(a), (b). For Im s ≤ 0 the function ζ ↦ log|s − ζ| is harmonic in Im ζ > 0 (with logarithmic growth, integrable singularity on the boundary if s is real), so ∫ log|s − x′|P_β(x′)dx′ = log|s − iβ|. For Im s > 0 we use log|s − x′| = log|s̄ − x′| and get log|s̄ − iβ| = log|s + iβ|. So

  φ_β(s) = ∫ φ_0(s − x′)P_β(x′)dx′ (Im s ≤ 0),  φ_β(s) = log|(s − iβ)/(s + iβ)| + ∫ φ_0(s − x′)P_β(x′)dx′ (Im s > 0).

The logarithm in the second formula is ≤ 0. So (b) follows from Lemma 1(c), the first part of (c) from Lemma 1(d), and the second part from Jensen's inequality for the exponential function and Lemma 1(e). ∎

## 2. The weight

*Reductions.* We may assume min_j Im λ_j = 0. Indeed let β = min_j Im λ_j ≥ 0 and p̃(t) = e^{βt}p(t); its frequencies λ_j − iβ have minimal imaginary part 0. If (0.1) holds for p̃, then |p(R)| = e^{−βR}|p̃(R)| ≤ C n^C e^{NE(R)} e^{−βR} sup_{[−1,1]} e^{βt}|p(t)| ≤ C n^C e^{NE(R)} e^{−β(R−1)} sup_{[−1,1]}|p|. We number the frequencies so that **a := λ_n is real**. All λ_j are distinct. Write λ_j = α_j + iβ_j, β_j ≥ 0.

Put

  ω(s) = Π_{j=1}^N (s − λ_j),  Φ(s) = Σ_{j=1}^N φ_{β_j/N}((s − α_j)/N),  V(s) = Σ_{j=1}^N v_{β_j/N}((s − α_j)/N) − N log N.

**Lemma 3.**
(a) Φ is subharmonic, Φ = log|ω| + V, V is subharmonic, and |V(s) − V(s′)| ≤ |s − s′|.
(b) Φ(s) ≤ |Im s|.
(c) For y > 0 and x ∈ ℝ, Φ(x − iy) ≥ Nφ_0(−iy/N).
(d) There is a probability measure π on ℝ such that for y > 0, x ∈ ℝ, κ ∈ {1, 2}
  exp{−κ(Φ(x − iy) − Nφ_0(−iy/N))} ≤ ∫ min{1, e(y/√((x − x′)² + y²) + y/N)}^κ dπ(x′).

*Proof.* log|(s − α_j)/N − iβ_j/N| = log|s − λ_j| − log N gives Φ = log|ω| + V. Each of the N terms of V is (1/N)-Lipschitz. (b): Σ_j |Im s|/N = |Im s|. (c) and (d): Lemma 2(c) with η = y/N; in (d) we use the bound of Lemma 2(c) for j = 1 only and the bound 1 for the others; π is the image of π_{β_1/N} under x′ ↦ α_1 + Nx′. ∎

*This is the point of the proof:* the lower bound in (c) does not depend on the λ_j, and it is an equality for x = 0 if all λ_j are 0.

## 3. Three auxiliary facts

**Lemma 4 (a multiplier).** There is κ ∈ L²(−ε, 0) with ‖κ‖² ≤ C n² log(2n)/ε such that k(s) := ∫_{−ε}^0 κ(t)e^{ist}dt satisfies k(λ_j) = 1 for j = 1, …, n. Consequently, for y ∈ ℝ and y₊ = max(y, 0),
  ∫_ℝ |k(x + iy)|²dx ≤ C n^C e^{2εy₊}, |k(x + iy)| ≤ C n^C e^{εy₊}.

*Proof.* (i) *A polynomial.* For every integer l ≥ 2 there is a polynomial Q_1 of degree ≤ 2l − 2 with Q_1(0) = 1, Q_1(1) = 0 and |Q_1| ≤ e^{C/l} on the closed unit disc. (Halász; the sharp constant is due to Lachance, Saff and Varga. Here is a proof.) Let F(θ) = (sin(lθ/2)/(l sin(θ/2)))² = l^{−1}Σ_{|j|<l}(1 − |j|/l)cos jθ. For |θ| ≤ π/l we have 1 − cos jθ ≥ 2j²θ²/π² (|j| < l), so 1 − F(θ) ≥ (4θ²/(π²l))Σ_{j=1}^{l−1}(j² − j³/l) = θ²(l² − 1)/(3π²) ≥ l²θ²/(4π²). For π/l ≤ |θ| ≤ π we have F(θ) ≤ (l sin(π/(2l)))^{−2} ≤ ½ and F(θ) ≤ (π/(lθ))². So T := 1 − F² is a nonnegative trigonometric polynomial of degree 2l − 2 with T ≤ 1, T(0) = 0, and since T ≥ 1 − F for all θ and −log(1 − u) ≤ 2u for 0 ≤ u ≤ ¼,
  −(1/2π)∫_{−π}^{π} log T dθ ≤ (1/π)∫_0^{π/l} 2 log(2π/(lθ))dθ + (1/π)∫_{π/l}^π 2(π/(lθ))⁴dθ ≤ C/l.
By the Fejér–Riesz theorem T = |Q|² on |z| = 1 with a polynomial Q of degree 2l − 2 without zeros in |z| < 1, and log|Q(0)|² = (1/2π)∫log T ≥ −C/l. Q_1 = Q/Q(0) has the properties.

(ii) *Duality.* Let p(t) = Σ_{j=1}^n c_j e^{iλ_j t}. We show |p(0)|² ≤ (C n² log(2n)/ε) ∫_{−ε}^0 |p|². Let h > 0, z_j = e^{−iλ_j h}, so |z_j| = e^{β_j h} ≥ 1. Take Q_1 with l = n and Q(z) = Π_{j=1}^n Q_1(z/z_j) = Σ_{m=0}^D q_m z^m, D ≤ n(2n − 2) ≤ 2n². Then q_0 = Q(0) = 1, Q(z_j) = 0 and |Q| ≤ e^{C} on |z| ≤ 1, so Σ|q_m|² ≤ C. Further Σ_{m=0}^D q_m p(−mh) = Σ_j c_j Q(z_j) = 0. So |p(0)|² ≤ C Σ_{m=1}^D |p(−mh)|². We average over h ∈ [ε/(2D), ε/D]: the average of |p(−mh)|² is at most (2D/(εm)) ∫_{−ε}^0 |p|². This gives |p(0)|² ≤ C (D/ε)(1 + log D) ∫_{−ε}^0 |p|².

(iii) So p ↦ p(0) is a linear functional on the n-dimensional space spanned by the functions e^{iλ_j t} in L²(−ε, 0), of norm ≤ (C n² log(2n)/ε)^{1/2}. By the Riesz theorem p(0) = ∫_{−ε}^0 κp with a function κ of the same norm, and p = e^{iλ_j t} gives k(λ_j) = 1. The estimates of k follow from Plancherel's theorem and the Cauchy–Schwarz inequality, since |e^{ist}| = e^{−yt} ≤ e^{εy₊} for −ε ≤ t ≤ 0. ∎

**Theorem H (Hörmander's estimate in one variable).** Let u_1 ≢ −∞ be subharmonic on ℂ, u_2 ∈ C²(ℂ) with Δu_2 > 0, u = u_1 + u_2, and let f ∈ L²_loc(ℂ) with ∫ |f|²e^{−u}/Δu_2 dA < ∞. Then there is g ∈ L²_loc(ℂ) with ∂g/∂s̄ = f and ∫ |g|²e^{−u}dA ≤ 4 ∫ |f|²e^{−u}/Δu_2 dA.

(For u_1 ∈ C² this is the usual form of the theorem, with Δu ≥ Δu_2 in the denominator. In general take smooth subharmonic u_{1,δ} = u_1 ∗ (mollifier) decreasing to u_1 as δ ↓ 0. The solutions g_δ satisfy ∫|g_δ|²e^{−u_{1,δ₀}−u_2} ≤ 4∫|f|²e^{−u}/Δu_2 for δ ≤ δ₀; a weak limit g satisfies this for every δ₀, and δ₀ ↓ 0 gives the claim by monotone convergence.)

We use it with u_2 = ϑ, ϑ(s) = 4√(1 + ε²y²), y = Im s:
  (3.1) 4 ≤ ϑ(s) ≤ 4 + 4ε|y|, Δϑ = 4ε²(1 + ε²y²)^{−3/2} ≥ ε²/3 for |y| ≤ 2/ε.

**Lemma 5.** Let b > 0 and let F be entire with ∫_ℂ |F|²e^{−2b|y|}dA < ∞. Then F(s) = ∫_{−b}^b h(t)e^{ist}dt with h ∈ L²(−b, b) and ‖h‖² ≤ (e^{2b}/2π)∫_{0<y<1}|F|²dA.

*Proof.* By the mean value property |F(s)|² ≤ π^{−1}∫_{D(s,1)}|F|², so |F(s)| ≤ C_F e^{b|y|}, and ∫_ℝ|F(x)|²dx ≤ (2/π)∫_{|y|<1}|F|²dA < ∞. The Paley–Wiener theorem gives h. For 0 < y < 1, ∫_ℝ |F(x + iy)|²dx = 2π∫|h(t)|²e^{−2ty}dt ≥ 2πe^{−2b}‖h‖². Integrate over y. ∎

## 4. Interpolation at N points

In Sections 4 and 5 let **R ≥ 1 + ε**. Put x_0 = (R² − 1)^{−1/2}, η_0 = Nx_0, E = E(R). As R² − 1 ≥ 2ε = 2n^{−2}, we have η_0 ≤ Nn/√2 ≤ n² = 1/ε. Let χ ∈ C^∞(ℝ), 0 ≤ χ ≤ 1, χ(y) = 1 for y ≥ −η_0, χ(y) = 0 for y ≤ −η_0(1 + N^{−1/2}), |χ′| ≤ 2√N/η_0. Let S = {−η_0(1 + N^{−1/2}) ≤ Im s ≤ −η_0} and

  f = ∂/∂s̄ [χ(y)e^{iRs}k(s)] = (i/2)χ′(y)e^{iRs}k(s), supp f ⊂ S.

*Pointwise bound.* Let s = x − i|y| ∈ S, |y| = η_0(1 + θ), 0 ≤ θ ≤ N^{−1/2}. By Lemma 1(f), R|y| − Nφ_0(−i|y|/N) = N[Rx_0(1 + θ) − φ_0(−ix_0(1 + θ))] ≤ NE + Nθ²/2 ≤ NE + ½. So with

  Θ(s) := exp{−(Φ(s) − Nφ_0(−i|y|/N))} ≤ 1

we have

  (4.1) |f|e^{−Φ} ≤ C(√N/η_0) e^{NE} Θ |k| on S.

*L²-bound.* For fixed y with η_0 ≤ |y| ≤ 2η_0 we have, by Θ ≤ 1 and Lemma 4, ∫_ℝ Θ²|k|²dx ≤ C n^C; and by Lemma 3(d) with κ = 2 and (u + v)² ≤ 2u² + 2v²,
  ∫_ℝ Θ²|k|²dx ≤ C∫dπ(x′)[sup|k|²∫_ℝ y²/((x − x′)² + y²)dx + (y²/N²)∫_ℝ|k|²dx] ≤ C n^C(η_0 + η_0²).
So ∫_ℝ Θ²|k|²dx ≤ C n^C min{1, η_0}. The strip S has height η_0N^{−1/2}. So

  (4.2) ∫|f|²e^{−2Φ}dA ≤ C n^C (N/η_0²) e^{2NE} η_0 min{1, η_0} ≤ C n^C e^{2NE}.

*Solution of the ∂̄-equation.* Put ψ = 2Φ + ϑ. On S, |y| ≤ 2η_0 ≤ 2/ε, so Δϑ ≥ ε²/3 there. Theorem H (u_1 = 2Φ, u_2 = ϑ) gives g with ∂g/∂s̄ = f and

  (4.3) ∫|g|²e^{−ψ}dA ≤ 12ε^{−2}∫|f|²e^{−2Φ}dA ≤ C n^C e^{2NE}.

g is smooth because f is smooth, and g is holomorphic in {Im s > −η_0}. For j ≤ N, e^{−ψ} ≥ c|s − λ_j|^{−2} near λ_j by Lemma 3(a), so (4.3) forces g(λ_j) = 0. So g/ω is holomorphic in {Im s > −η_0} (the zeros of ω are simple and lie in Im s ≥ 0). Put

  F_1 = χ(y)e^{iRs}k(s) − g(s).

F_1 is entire, F_1(λ_j) = e^{iRλ_j} for j ≤ N, and F_1(a) = e^{iRa} − g(a) (recall a = λ_n and k(a) = 1).

*Size.* By Lemma 3(b) and (3.1), ψ ≤ 2(1 + 2ε)|y| + 4. So ∫|g|²e^{−2(1+2ε)|y|}dA ≤ e⁴∫|g|²e^{−ψ}dA < ∞. The function χe^{iRs}k has finite norm in the same weighted space: for y > 0 we have |e^{iRs}|² = e^{−2Ry} and ∫|k(x + iy)|²dx ≤ C n^C e^{2εy}; for −2η_0 ≤ y ≤ 0 everything is bounded by a number depending on R and n. On 0 < y < 1 we have |e^{iRs}| ≤ 1 and ψ ≤ 10. So

  (4.4) ∫|F_1|²e^{−2(1+2ε)|y|}dA < ∞, ∫_{0<y<1}|F_1|²dA ≤ C n^C e^{2NE}.

## 5. The last point

**Lemma 6.** |g(a)| ≤ C n^C e^{Φ(a) + NE}.

*Proof.* Let ζ be a smooth cutoff, 0 ≤ ζ ≤ 1, ζ = 1 on D(a, 1), ζ = 0 outside D(a, 2), |∇ζ| ≤ 2. ω has no zeros on S, so ζf/ω is smooth with compact support. Let

  u(s) = (1/π)∫ ζ(z)f(z)/(ω(z)(s − z)) dA(z), ∂u/∂s̄ = ζf/ω.

Then g/ω − u is holomorphic in D(a, 1): at the points where ω ≠ 0 its ∂̄-derivative is f/ω − ζf/ω = 0, and near the zeros of ω in the disc f = 0 and g/ω is holomorphic. So by the mean value property

  |g(a)/ω(a)| ≤ |u(a)| + (2/π)^{1/2}(∫_{D(a,1)}|g/ω|²dA)^{1/2} + (2/π)^{1/2}(∫_{D(a,1)}|u|²dA)^{1/2}.

By Lemma 3(a), |ω|^{−1} = e^{V−Φ} ≤ e^{V(a)+2}e^{−Φ} on D(a, 2). a is real, so ϑ ≤ 4 + 8ε ≤ 12 there.

*Second term.* ∫_{D(a,1)}|g/ω|² ≤ C e^{2V(a)}∫|g|²e^{−ψ} ≤ C n^C e^{2V(a)+2NE} by (4.3).

*Third term.* For s ∈ D(a, 1) only |s − z| ≤ 3 matters, and ∫_{|z|≤3} dA/(π|z|) = 6. By Young's inequality ∫_{D(a,1)}|u|² ≤ 36∫_{D(a,2)}|f/ω|² ≤ C e^{2V(a)}∫|f|²e^{−2Φ} ≤ C n^C e^{2V(a)+2NE} by (4.2).

*First term.* By (4.1), Lemma 4 (|k| ≤ C n^C on S) and |a − z| ≥ max(|x − a|, η_0) ≥ ½(|x − a| + η_0) for z = x + iy ∈ S,

  |u(a)| ≤ C n^C e^{V(a)+NE} (√N/η_0) ∫_{S∩D(a,2)} Θ(z)/(|x − a| + η_0) dA(z).

By Lemma 3(d) with κ = 1, and since |y|/√((x − x′)² + y²) ≤ 2|y|/(|x − x′| + |y|) ≤ 4η_0/(|x − x′| + η_0) for η_0 ≤ |y| ≤ 2η_0,

  ∫_{|x−a|≤2} Θ/(|x − a| + η_0) dx ≤ C∫dπ(x′)∫_ℝ η_0 dx/((|x − x′| + η_0)(|x − a| + η_0)) + C(η_0/N)∫_{|x−a|≤2} dx/(|x − a| + η_0).

The inner integral in the first term is at most ½∫_ℝ[η_0/(|x − x′| + η_0)² + η_0/(|x − a| + η_0)²]dx = 2, and the second term is at most C(η_0/N)·2 log(1 + 2/η_0) ≤ 4C/N. So the integral over S ∩ D(a, 2), a set of height at most η_0N^{−1/2}, is ≤ Cη_0N^{−1/2}, and |u(a)| ≤ C n^C e^{V(a)+NE}.

Together |g(a)| ≤ C n^C |ω(a)|e^{V(a)+NE} = C n^C e^{Φ(a)+NE}. ∎

**Lemma 7.** There is an entire function G with G(a) = 1, G(λ_j) = 0 for j ≤ N, ∫|G|²e^{−2(1+3ε)|y|}dA < ∞ and ∫_{0<y<1}|G|²dA ≤ C n^C e^{−2Φ(a)}.

*Proof.* Let G_0 = ζω/ω(a) and f_2 = ∂G_0/∂s̄ = (∂ζ/∂s̄)ω/ω(a), supported in 1 ≤ |s − a| ≤ 2. Take in Theorem H u_1 = 2Φ + 2φ_0(ε(s − a)), u_2 = ϑ, ψ_2 = u_1 + u_2. On supp f_2: |ω|²e^{−2Φ} = e^{−2V} ≤ e^{−2V(a)+4}, ϑ ≥ 0, and φ_0(ε(s − a)) = log|ε(s − a)| + v(ε(s − a)) ≥ log ε − C. So |f_2|²e^{−ψ_2} ≤ C ε^{−2}|ω(a)|^{−2}e^{−2V(a)} = C ε^{−2}e^{−2Φ(a)}, and Δϑ ≥ ε²/3 there. So there is g_2 with ∂g_2/∂s̄ = f_2 and ∫|g_2|²e^{−ψ_2} ≤ C ε^{−4}e^{−2Φ(a)}. g_2 is smooth, and since e^{−ψ_2} ≥ c|s − λ_j|^{−2} near λ_j (j ≤ N) and near a = λ_n, g_2 vanishes at all points λ_1, …, λ_n. Put G = G_0 − g_2. G is entire, G(a) = 1, G(λ_j) = ζ(λ_j)ω(λ_j)/ω(a) = 0 for j ≤ N. By Lemma 3(b), Lemma 1(c) and (3.1), ψ_2 ≤ 2(1 + 3ε)|y| + 4, which gives the first integral (G_0 has compact support) and ∫_{0<y<1}|g_2|² ≤ C n^C e^{−2Φ(a)}. Finally |ω| = e^{Φ−V} ≤ e^{2−V(a)+2} on D(a, 2), so ∫|G_0|² ≤ C e^{−2V(a)}|ω(a)|^{−2} = C e^{−2Φ(a)}. ∎

## 6. End of the proof

Put F = F_1 + g(a)G. By Section 4 and Lemma 7, F(λ_j) = e^{iRλ_j} for j ≤ N and F(a) = e^{iRa} − g(a) + g(a) = e^{iRa}. By (4.4), Lemma 6 and Lemma 7, ∫|F|²e^{−2b|y|}dA < ∞ with b = 1 + 3ε, and ∫_{0<y<1}|F|²dA ≤ C n^C e^{2NE}. Lemma 5 gives h ∈ L²(−b, b) with F(s) = ∫h(t)e^{ist}dt and ‖h‖ ≤ C n^C e^{NE}. So

  p(R) = Σ_j c_j e^{iRλ_j} = Σ_j c_j F(λ_j) = ∫_{−b}^b h(t)p(t)dt,

  (6.1) |p(R)| ≤ C n^C e^{NE(R)} sup_{[−b,b]}|p|, R ≥ 1 + ε, b = 1 + 3ε,

for all p with distinct frequencies in the closed upper half-plane whose least imaginary part is 0.

*Removing b.* Let R ≥ 1 + ε and q(t) = p(t/b). Its frequencies λ_j/b satisfy the same conditions, p(R) = q(bR), sup_{[−b,b]}|q| = sup_{[−1,1]}|p|. So |p(R)| ≤ C n^C e^{NE(bR)}sup_{[−1,1]}|p|. Here

  E(bR) − E(R) = ∫_R^{bR} du/√(u² − 1) ≤ 3εR/√(R² − 1) ≤ 3ε(1 + ε)/√(2ε) ≤ 5√ε = 5/n,

because R/√(R² − 1) decreases in R. So NE(bR) ≤ NE(R) + 5, which proves (0.1) for R ≥ 1 + ε.

*R near 1.* Let 1 ≤ R < 1 + ε, ϱ = R/(1 + ε) ≤ 1, q(t) = p(ϱt). Then p(R) = q(1 + ε) and sup_{[−1,1]}|q| ≤ sup_{[−1,1]}|p|. By the case already proved |p(R)| ≤ C n^C e^{NE(1+ε)}sup_{[−1,1]}|p|, and E(1 + ε) ≤ √(2ε) = √2/n. So |p(R)| ≤ C n^C sup_{[−1,1]}|p| ≤ C n^C e^{NE(R)}sup_{[−1,1]}|p|.

This proves (0.1), hence Theorem 2(a), and with it Theorem 2(b), Theorem 1 and the corollaries. ∎

## 7. Remarks

1. The proof gives more: |p(t)| ≤ C n^C ρ(1 + d/|J|)^{n−1}|J|^{−1/2}‖p‖_{L²(J)} in Theorem 2(a), since only ‖h‖_{L²} is used.
2. The exact value T_{n−1}(2r − 1) is not the best constant for every r (`paper/turan-constant`, Proposition H: it fails for each n ≥ 3 when r is close to 1). So a factor in front of ρ^{n−1} is needed in general; we did not try to find its true size.
3. What this does not settle on the sheet N129: the exact values A_n for finite n (Corollary 3 gives 4·2^{−1/(n−1)} ≤ A_n ≤ 4(1 + O(log n/n))), and the constants A_n^{meas} for measurable sets E in place of J.
4. Numerical check (`code_A/num1.py`, `code_A/opt1.py`): for the L²(J)-version, whose extremal value for given frequencies is a quadratic form, the value for coinciding frequencies (polynomials) was never exceeded in random tests with n = 3, 6, 10 and in an optimization over the frequencies for n = 2, 3, 4 (up to rounding).
