Curated by Paata Ivanisvili

# N017, Part B5: which homogeneous kernels are decided by tests on polynomials

Constructor A. Wednesday 30 December 2026. The negative results (Theorems B12, B13) are self-contained. The dichotomies in Corollary B14 use [A] = `constructor_A.md`, Theorem 2, and [B] = `constructor_B.md`, Corollary B3. [B4] = `constructor_B4.md`.

## B5.0. Claims

n ≥ 2, 1 < p < ∞, 1/p+1/p′ = 1. Ω: S^{n−1} → ℝ is continuous, F(v) = Ω(v/|v|)|v|^{−n}, k(x,y) = F(x−y); T_{a,b} is the operator with the kernel χ(|x−y|/a)χ(b/|x−y|)k(x,y), 0 < a < b < ∞ (χ ∈ C^∞ nondecreasing, χ = 0 on [0,1], χ = 1 on [2,∞)), T_{a,b}f = ∫k_{a,b}(·,y)f(y)dσ(y). *Tests of degree D* for (σ,w,p): with a constant C that does not depend on a, b, for all finite families of cubes R_i and polynomials q_i of degree ≤ D (n variables)
  ‖(Σ_i|T_{a,b}(1_{R_i}q_i)|²)^{1/2}‖_{L^p(w)} ≤ C‖(Σ_i|1_{R_i}q_i|²)^{1/2}‖_{L^p(σ)}, and the same for T*_{a,b}, (w,σ,p′) in place of (σ,w,p). (0.1)
They are necessary for sup_{a,b}‖T_{a,b}‖_{L^p(σ)→L^p(w)} < ∞. We say that *polynomials decide* for (Ω,p) if there is a D such that for ALL pairs σ, w of locally finite measures without common point masses the tests of degree D imply sup_{a,b}‖T_{a,b}‖ < ∞.

Let θ₀, e be orthonormal, t₀ ∈ (0,π/4), and Ω_{θ₀,e}(t) = Ω(cos t θ₀+sin t e), 0 < t < t₀: the values of Ω on one side of θ₀ on a great circle.
(F) *Regular flat zero:* there are C₁ and a concave function f on (0,t₀) with |log|Ω_{θ₀,e}(t)|−f(t)| ≤ C₁ and f(t)/log(1/t) → −∞ (t → 0).
(M) *Zero of order m* (m > 0 real): C₁^{−1}t^m ≤ |Ω_{θ₀,e}(t)| ≤ C₁t^m, 0 < t < t₀.
Examples for (F): Ω_{θ₀,e}(t) = exp(−t^{−α}), α > 0; exp(−(log(1/t))²).

> **Theorem B12.** If Ω has a regular flat zero (F), then polynomials do not decide for (Ω,p), for every p ∈ (1,∞). More precisely: there is ONE pair σ, w (locally finite sums of point masses, no common points) for which the tests of every degree D hold, with C = C(D,p,n,Ω), but sup_{a,b}‖T_{a,b}‖_{L^p(σ)→L^p(w)} = ∞.

> **Theorem B13.** If Ω has a zero of order m as in (M) and at least one of the numbers m(p−1), m/(p−1) is not an integer, then the conclusion of Theorem B12 holds for (Ω,p).

For p = 2 Theorem B13 concerns zeros of non-integer order only (Ω not smooth). For p ≠ 2 and m = 1 it contains [B4], Theorem B10: both numbers are integers only for p = 2.

> **Corollary B14 (dichotomies).**
> (a) *p = 2, n = 2.* Let Ω ∈ C^∞(S¹), Ω ≢ 0, be even or odd, and suppose: if Ω has a zero of infinite order, then it has a regular flat zero. Then polynomials decide for (Ω,2) if and only if Ω has no zero of infinite order. (In this case the degree D = 2+2m is enough, 2m = the number of the zeros on S¹ with multiplicities.)
> (b) *p ≠ 2, all n ≥ 2.* Let Ω ≢ 0 be real-analytic and p−1 irrational. Then polynomials decide for (Ω,p) if and only if Ω has no zero; and then already D = 0, the tests on indicators of cubes, is enough. If p ≠ 2 is rational, this remains true for every Ω that has on some great circle a zero of an order m for which m(p−1), m/(p−1) are not both integers; for example for m = 1.

*The regularity condition in (a)* holds for every Ω that is definable in an o-minimal expansion of the real field, in particular for all functions built from analytic functions, exp and log. Proof: such an expansion may be enlarged by exp (Speissegger, J. reine angew. Math. 508 (1999)), and Ω has finitely many isolated zeros and arcs of zeros. If Ω has a zero of infinite order, take an isolated one or an endpoint of an arc of zeros; on one side Ω ≠ 0, and f = log|Ω_{θ₀,e}| is definable, so f″ has a constant sign near 0. f″ ≥ 0 would make f bounded from below, but f → −∞; so f is concave, and f(t)/log(1/t) → −∞ because the zero has infinite order. ∎

*Not claimed:* p = 2 for smooth Ω with a zero θ₀ of finite order such that −θ₀ is no zero (or has another order); irregular flat zeros; for n ≥ 3 zeros of finite order that are not of the form Ω_mΩ′ of [B], Corollary B3; the exceptional rational p for zeros of higher order.

*Idea.* In all examples cancellation plays no role: on suitable finite sets the kernel has one sign and is, up to constants, a product h(x)u(y). Its norm is ‖h‖_{L^p(w)}‖u‖_{L^{p′}(σ)}, and the extremal functions are u^{p′−1} and h^{p−1}. If these are exponential functions, or powers with an exponent that is not an integer ≥ 0, and if all points contribute equally to the norms, then every polynomial lives on boundedly many points and does not see the norm.

## B5.1. Two lemmas

**Lemma 1.** *Let Λ ⊂ ℝ∖{0} be finite, D ≥ 0, and 𝒱 = span{k^se^{λk} : λ ∈ Λ, 0 ≤ s ≤ D} (complex sequences on ℤ). There is C = C(Λ,D) with Σ_{k∈I}|v_k| ≤ C(Σ_{k∈I}|v_k|²)^{1/2} for all v ∈ 𝒱 and all finite intervals I ⊂ ℤ.*
*Proof.* dim 𝒱 = d < ∞; 𝒱 is invariant under shifts, and v ∈ 𝒱 is determined by its values at d consecutive integers (v satisfies a linear recursion of order d with constant coefficients and nonzero last coefficient). Let v⁺, v⁻ be the parts of v with λ > 0 and λ < 0, and 0 < δ < min|λ|. As all norms on 𝒱 are equivalent, shift invariance gives, with C independent of the integers a, b, |v⁺_k| ≤ Ce^{−δ(b−k)}max_{b−d<l≤b}|v_l| for k ≤ b and |v⁻_k| ≤ Ce^{−δ(k−a)}max_{a≤l<a+d}|v_l| for k ≥ a. Let I = [a,b]. If I has at most d elements, use the Cauchy–Schwarz inequality; otherwise sum the two inequalities over k ∈ I. ∎

**Lemma 2 (the block).** *Let 1 < p < ∞. For every K ≥ 1 let integers K₁, K₂ be given by K₁ = K, K₂ = ⌈K^{p/2}⌉ if p ≥ 2, and K₂ = K, K₁ = ⌈K^{p′/2}⌉ if p < 2. Let y_i (1 ≤ i ≤ K₁) and x_j (1 ≤ j ≤ K₂) be points on two lines, numbered monotonically along the lines, all different, u_i, h_j > 0, and suppose that for some c₂ ∈ (0,1], ε₀ ∈ {1,−1}*
  c₂h_ju_i ≤ ε₀k(x_j,y_i) ≤ c₂^{−1}h_ju_i for all i, j, (1.1)
*and that for every D there is C_D with*
  Σ_{i∈I}|v_i| ≤ C_D(Σ_{i∈I}|v_i|²)^{1/2} for v_i = u_i^{1−p′}q(y_i) and for v_i = h_i^{1−p}q(x_i), deg q ≤ D, (1.2)
*for all intervals I of indices. Then there are s, r > 0 such that for σ = Σ_isu_i^{−p′}δ_{y_i}, w = Σ_jrh_j^{−p}δ_{x_j} the inequalities (0.1) hold for all D and all kernels k̃ with |k̃| ≤ |k| in place of k_{a,b}, with C = C(p,c₂,C_D), and the operator T with the kernel k has ‖T‖_{L^p(σ)→L^p(w)} ≥ c(p,c₂)K^{1/2}.*
*Proof.* The assumptions and the claims do not change if (T,p,σ,w,u,h) is replaced by (T*,p′,w,σ,h,u). So let p ≥ 2, and take s = 1/K, r = 1. A cube meets each line in an interval.
*T.* Let f_l = 1_{R_l}q_l and H_i² = Σ_l|f_l(y_i)|². By (1.1), |T̃f_l(x_j)| ≤ Ch_jΣ_iu_isu_i^{−p′}|f_l(y_i)|; with (1.2), Σ_l|T̃f_l(x_j)|² ≤ Ch_j²s²Σ_i(u_i^{1−p′}H_i)². As Σ_jrh_j^{−p}h_j^p = K₂, Hölder's inequality on K terms and (1−p′)p = −p′ give for the left side of (0.1) the bound
  CK₂^{1/p}sK^{1/2−1/p}(Σ_iu_i^{−p′}H_i^p)^{1/p} = CK₂^{1/p}s^{1−1/p}K^{1/2−1/p}(Σ_isu_i^{−p′}H_i^p)^{1/p} = CK₂^{1/p}K^{−1/2}‖(Σ_l|f_l|²)^{1/2}‖_{L^p(σ)} ≤ C‖(Σ_l|f_l|²)^{1/2}‖_{L^p(σ)}.
*T\*.* Let g_l = 1_{R_l}q_l, H_j² = Σ_l|g_l(x_j)|². Then Σ_l|T̃*g_l(y_i)|² ≤ Cu_i²Σ_j(h_j^{1−p}H_j)², Σ_isu_i^{−p′}u_i^{p′} = 1, and since p′ ≤ 2 and (1−p)p′ = −p
  (Σ_j(h_j^{1−p}H_j)²)^{1/2} ≤ (Σ_j(h_j^{1−p}H_j)^{p′})^{1/p′} = ‖(Σ_l|g_l|²)^{1/2}‖_{L^{p′}(w)}.
*Norm.* For f(y_i) = u_i^{p′−1}: ‖f‖^p_{L^p(σ)} = Σ_isu_i^{−p′}u_i^{p′} = 1, |Tf(x_j)| ≥ c₂h_jΣ_isu_i^{−p′}u_i^{p′} = c₂h_j, so ‖Tf‖_{L^p(w)} ≥ c₂K₂^{1/p} ≥ c₂K^{1/2}. ∎

**1.3. Superposition.** *Suppose that for K = 4^l, l = 1, 2, …, there are configurations as in Lemma 2 with c₂ and all C_D independent of l. Then there is one pair σ, w as in Theorem B12.*
*Proof.* Let (σ^l,w^l) be the pair of Lemma 2 for K = 4^l, translated by z_l ∈ ℝⁿ; k and the class of polynomials of degree ≤ D are translation invariant. The masses do not depend on z_l. Choose |z_l| → ∞ inductively so fast that Σ_{l≠l′}D_{l,l′}^{−n}σ^l(ℝⁿ)^{1/p′}w^{l′}(ℝⁿ)^{1/p} ≤ 1, D_{l,l′} the distance of the two configurations. Let σ = Σσ^l, w = Σw^l. The positive operator with the kernel |k(x,y)|, x and y in different configurations, has norm ≤ C, so it satisfies (0.1) (Minkowski's inequality in ℓ²). The rest of T_{a,b} is a direct sum, to which Lemma 2 applies (|k_{a,b}| ≤ |k|); take p-th powers and sum over l. Finally T_{a,b} coincides with T on the l-th configuration if a is small and b is large (finitely many distances). So sup‖T_{a,b}‖ ≥ c2^l for all l. ∎

## B5.2. Proof of Theorem B13

By duality we may assume that m(p′−1) is not an integer: the kernel of T*_{a,b} is F̃(y−x) (times the cut-offs), F̃(v) = F(−v), Ω̃ has the zero −θ₀ with Ω̃_{−θ₀,−e} = Ω_{θ₀,e}, and p is replaced by p′. (m(p−1) = m((p′)′−1), m/(p−1) = m(p′−1).) Let i₀ be so large that 2^{−i₀} ≤ tan t₀, and
  y_i = −2^{−i₀−i}e, x_j = 2^jθ₀, u_i = 2^{−im}, h_j = 2^{−i₀m}2^{−j(n+m)}, i, j ≥ 1.
Then x_j−y_i = 2^j(θ₀+τe), τ = 2^{−i₀−i−j}, has the angle t = arctan τ with θ₀, τ/2 ≤ t ≤ τ, and length ≈ 2^j. As Ω_{θ₀,e} is continuous and has no zero on (0,t₀), it has one sign, and (M) gives (1.1) with c₂ independent of the number of points. (1.2): u_i^{1−p′}q(y_i) = 2^{im(p′−1)}q(−2^{−i₀−i}e) is a linear combination of the sequences 2^{i(m(p′−1)−l)}, 0 ≤ l ≤ D, with exponents ≠ 0; h_j^{1−p}q(x_j) is one of the sequences 2^{j((n+m)(p−1)+l)} with positive exponents. So Lemma 1 gives (1.2), and 1.3 completes the proof. ∎

## B5.3. Proof of Theorem B12

**Lemma 3.** *Let f be concave on (0,η₀) and f(z)/log(1/z) → −∞ for z → 0. For all κ ≥ 2 and η > 0 there are z₀ ∈ (0,η) and λ > 0 with z₀+κ/λ < η and*
  f(z₀)+λζ−1 ≤ f(z₀+ζ) ≤ f(z₀)+λζ for 0 ≤ ζ ≤ κ/λ. (3.1)
*Proof.* Let f′ be the right derivative, a nonincreasing function; f′ > 0 near 0, since f(z) → −∞ for z → 0. Decrease η so that η < η₀ and f′ > 0 on (0,η), and let g = 1/f′, a nondecreasing positive function on (0,η). For z ∈ (0,η) with z+κg(z) < η put z₀ = z, λ = f′(z) = 1/g(z). By concavity f(z)+ζf′(z+κ/λ) ≤ f(z+ζ) ≤ f(z)+λζ for 0 ≤ ζ ≤ κ/λ. So if f′(z+κ/λ) ≥ (1−1/κ)λ, then (3.1) holds. Suppose that this is never the case. Then
  g(z+κg(z)) > qg(z), q = κ/(κ−1), for all z ∈ (0,η) with z+κg(z) < η. (3.2)
Let z_0 ∈ (0,η) be arbitrary, z_{i+1} = z_i+κg(z_i) as long as this is < η; let z_I be the last point (I < ∞ by (3.2)). For i ≤ I, z_i−z_0 = κΣ_{l<i}g(z_l) ≤ κg(z_i)Σ_{l≥1}q^{−l} = κ(κ−1)g(z_i). Every z ∈ [z_0,η) lies in some [z_i,z_i+κg(z_i)), i ≤ I; so z−z_0 ≤ κ²g(z_i) ≤ κ²g(z). Let z_0 → 0: g(z) ≥ κ^{−2}z on (0,η), that is f′(z) ≤ κ²/z, and f(z) ≥ f(η/2)−κ²log(η/(2z)) for z < η/2. This contradicts the assumption. ∎

*Proof of Theorem B12.* Let f be as in (F) and f̃(z) = f(arctan z), 0 < z < tan t₀. Near 0 f is nondecreasing and concave, and arctan is concave; so f̃ is concave near 0, and f̃(z)/log(1/z) → −∞. For v = θ₀+ze, 0 < z < tan t₀ < 1, we have 1 ≤ |v| ≤ √2, and the angle of v with θ₀ is arctan z. So
  |F(v)| = e^{f̃(z)+O(1)}, O(1) bounded by C₁+n, and F has one sign on these v. (3.3)
Given K, let K₁, K₂ be as in Lemma 2, κ = K₁+K₂, and z₀, λ as in Lemma 3 for f̃ (on a small interval). Let
  x_j = θ₀+(z₀+j/λ)e, y_i = −(i/λ)e, h_j = e^{f̃(z₀)+j}, u_i = e^{i}, 1 ≤ i ≤ K₁, 1 ≤ j ≤ K₂.
Then x_j−y_i = θ₀+(z₀+(i+j)/λ)e, and (3.1), (3.3) give (1.1) with c₂ = c₂(C₁,n). (1.2): u_i^{1−p′}q(y_i) = e^{−(p′−1)i}Q(i) and h_j^{1−p}q(x_j) = const·e^{−(p−1)j}Q̃(j) with polynomials Q, Q̃ in one variable of degree ≤ D; Lemma 1 with Λ = {−(p′−1)}, {−(p−1)} gives (1.2) with C_D = C(D,p). The points are different, and 1.3 completes the proof. ∎

## B5.4. Proof of Corollary B14

(a) If all zeros have finite order, this is [B], Corollary B3: for even or odd Ω the zeros come in pairs ±θ_i with equal orders m_i; if L_i is a linear form with L_i(θ_i) = 0, then Ω = (∏_iL_i^{m_i})Ω′ on S¹, Ω′ ∈ C^∞ without zeros; m = Σm_i, and polynomials of degree ≤ n+2m are enough. If Ω has a zero of infinite order, use the assumption and Theorem B12.
(b) If Ω has no zero, then k is non-degenerate, |k(x,y)| ≥ c₀|x−y|^{−n}, and [A], Theorem 2 applies. Let Ω(θ₀) = 0. As Ω ≢ 0 is analytic, there are points near θ₀ with Ω ≠ 0; the great circle through θ₀ and such a point gives e with Ω_{θ₀,e} ≢ 0, an analytic function of t. So Ω_{θ₀,e}(t) = ct^m(1+O(t)), c ≠ 0, with an integer m ≥ 1, and m(p−1) is irrational. Use Theorem B13. The last statement is Theorem B13 again; for m = 1 both p−1 and 1/(p−1) are integers only if p = 2. ∎

## B5.5. What is decided now for homogeneous kernels and two arbitrary measures

| Ω | p = 2 | p ≠ 2 |
|---|---|---|
| no zero, all n | indicators decide ([A], Theorem 2) | indicators decide ([A], Theorem 2) |
| one Riesz transform | 1_R, (y_i−c)1_R decide ([B3], Theorem B8); 1_R alone does not ([B4], B11) | polynomials do not decide ([B4], B10) |
| Ω_mΩ′ (all higher Riesz transforms; n = 2: even or odd, finite order) | polynomials decide ([B], B3) | polynomials do not decide if m(p−1) or m/(p−1) is not an integer (order m on some great circle) |
| regular flat zero, all n | polynomials do not decide (B12) | polynomials do not decide (B12) |
| n = 2, zero of finite order at θ₀ but not at −θ₀; irregular flat zeros | open | finite order: as above; irregular: open |

*Which test functions could decide in the cases "do not decide"?* In all examples the norm is seen by the test functions 1_R(y)|k(x₀,y)|^{p′−2}k(x₀,y) for T (x₀ not in 2R) and the corresponding ones for T*. They are necessary for every kernel; for polynomials P and p = 2 they are essentially the polynomials P(x₀−y). Whether they are sufficient in general is open.

## B5.6. Ledger

| Claim | Status | Depends on |
|---|---|---|
| Lemmas 1-3, Theorems B12, B13 | proved | nothing |
| Corollary B14 (a) | proved | [B], Corollary B3; for "definable": Speissegger's theorem (quoted) |
| Corollary B14 (b) | proved | [A], Theorem 2 |
| B5.5, last paragraph | heuristic | |

*Points to attack.* (1) Lemma 2: the reduction to p ≥ 2 by duality, the powers of K. (2) Lemma 3: the iteration with z_0 → 0. (3) (3.3): concavity of f(arctan z). (4) 1.3: for each D the constants are uniform in l. (5) (1.1) for (M): the angle t between τ/2 and τ.
