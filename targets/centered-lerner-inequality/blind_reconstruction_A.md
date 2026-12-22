Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): Lerner's inequality for the centered maximal function

Monday 21 December 2026, PT. First version (verdicts and route) saved 19:33, final version 20:04. Inputs: the statements file, the rules, the role text in
`targets/ROLES.md`, and published literature. Disclosures are in Section 9.

## 0. Verdicts

| Claim | Verdict | Proof |
|---|---|---|
| Theorem 1 (unit ball, n ≥ 3, 1 < p < n/(n−2)), its consequence A = (1+C^{−p})^{1/p}, and "if and only if p < n/(n−2)" | **VALID** | Sections 2–5 |
| Lemma (sets) | **VALID**; true for every symmetric convex K, with c_0 and N independent of K | Sections 2–4 and 6 |
| Theorem 2 (every symmetric convex K, all n ≥ 1, C = C(n,p) independent of K) | **VALID** | Section 6 |

No statement needs a correction. One reading note: "the same holds" in Theorem 2 must not be read as including the "only if" (Section 7, item 5).

**Route.**
1. *Hitting lemma.* If P is convolution with a probability density, Pu ≤ M_0u, and S_J = 1_E + P1_E + … + P^J1_E, then M_0^J1_E ≥ S_J/‖S_J‖_∞.
   (Expected number of visits of a random walk to E, divided by the maximal expected number, bounds the hitting probability from below.)
2. *Local estimate.* Take P = heat kernel at time |E|^{2/n}. If E has density δ in a ball B, then M_0^J1_E ≥ c δ^{(n−2)/n} on B, J = J(n,δ).
   The trivial bound is only c δ.
3. *Covering.* For x ∈ E take the largest ball centred at x in which E has density ≥ 1/(2M). A Vitali argument gives the Lemma.
4. *Integration over level sets.* The Lemma gives ‖M_0^Nf‖_p^p ≥ c M^{1−p(n−2)/n}‖f‖_p^p, hence ‖M_0^Nf‖_p ≥ 2‖f‖_p for some N = N(n,p),
   exactly because p < n/(n−2). Subadditivity turns this into Theorem 1.
5. *General K.* Replace the heat kernel by the uniform density of K. Its convolution powers are log-concave (Brunn–Minkowski), which gives
   two-sided bounds of order j^{−n/2} with constants depending only on n. For n = 1, 2 the sum Σ j^{−n/2} diverges and step 2 gives a constant.

For Theorem 1 and the Lemma the proof is self-contained up to basic measure theory. For Theorem 2 one theorem is imported: the multiplicative
Brunn–Minkowski inequality for compact sets (Lemma 6.2).

## 1. Conventions and elementary facts

K ⊂ ℝⁿ is compact, convex, with nonempty interior, K = −K; ‖·‖_K is the norm with closed unit ball K. A "ball" is a set B = z + ρK with centre z and
radius ρ > 0; λB = z + λρK. A_rf(x) = |rK|^{−1}∫_{x+rK} f and M_0f = sup_{r>0} A_rf for measurable f ≥ 0. M_0^0f = f, M_0^{i+1}f = M_0(M_0^if).
ω_n is the volume of the Euclidean unit ball (ω_0 = 1).

**(F1)** M_0 is monotone; M_0(cf) = cM_0f for c ≥ 0; M_0(f+g) ≤ M_0f + M_0g; 0 ≤ f ≤ 1 implies 0 ≤ M_0f ≤ 1; M_0f depends only on the a.e. class of f.
If f ∈ L¹_loc, every A_rf is continuous, so M_0f is lower semicontinuous, hence measurable. Below M_0 is applied only to bounded functions and to
functions in L^p, 1 < p < ∞, or L¹.

**(F2) Covering.** Let B_i = z_i + ρ_iK, 1 ≤ i ≤ m. There is I ⊂ {1,…,m} such that the balls B_i, i ∈ I, are pairwise disjoint and
B_1 ∪ … ∪ B_m ⊂ ⋃_{i∈I} 3B_i.
*Proof.* Go through the balls in order of decreasing radius; keep a ball if it is disjoint from all balls kept before. If B_k is not kept, it has a common
point w with a kept B_i, ρ_i ≥ ρ_k, and for y ∈ B_k: ‖y−z_i‖_K ≤ ‖y−z_k‖_K + ‖z_k−w‖_K + ‖w−z_i‖_K ≤ 2ρ_k + ρ_i ≤ 3ρ_i. ∎

**(F3) Maximal theorem with constants independent of K.**
(i) |{M_0h > λ}| ≤ 3ⁿλ^{−1}‖h‖_1 for 0 ≤ h ∈ L¹, λ > 0. (ii) ‖M_0f‖_p ≤ C_p‖f‖_p for 0 ≤ f ∈ L^p, 1 < p < ∞, with C_p^p = p 2^p 3ⁿ/(p−1).
*Proof.* (i) Let F ⊂ {M_0h > λ} be compact. Each x ∈ F is the centre of a ball B_x with ∫_{B_x} h > λ|B_x|. Finitely many of their interiors cover F, and (F2)
gives disjoint B_i among them with |F| ≤ Σ3ⁿ|B_i| ≤ 3ⁿλ^{−1}Σ∫_{B_i}h ≤ 3ⁿλ^{−1}‖h‖_1. Take the supremum over F.
(ii) For λ > 0 put h = f1_{f>λ/2} ∈ L¹. Then M_0f ≤ M_0h + λ/2, so |{M_0f > λ}| ≤ |{M_0h > λ/2}| ≤ 2·3ⁿλ^{−1}∫_{f>λ/2} f. Multiply by pλ^{p−1} and integrate:
‖M_0f‖_p^p ≤ 2·3ⁿ p ∫ f(x) ∫_0^{2f(x)} λ^{p−2} dλ dx = C_p^p‖f‖_p^p. ∎

**(F4) Differentiation.** For f ∈ L¹_loc, A_rf(x) → f(x) as r → 0 for a.e. x. Hence f ≤ M_0f a.e., and by monotonicity f ≤ M_0f ≤ M_0²f ≤ … a.e.
*Proof.* Assume f ∈ L¹ (localize). For ε > 0 take g continuous with compact support, ‖f−g‖_1 < ε. Then limsup_{r→0}|A_rf − f| ≤ M_0|f−g| + |f−g|, so by (F3)(i) and
Chebyshev |{limsup|A_rf − f| > 2λ}| ≤ (3ⁿ+1)ε/λ for every ε > 0. ∎

**(F5) Heat kernel.** Let K be the Euclidean unit ball and G_t(x) = (4πt)^{−n/2}e^{−|x|²/(4t)}. Then G_t∗u ≤ M_0u everywhere, for every measurable u ≥ 0.
*Proof.* For 0 < s < G_t(0) the set {G_t > s} is an open Euclidean ball B(0,ρ(s)), so
G_t∗u(x) = ∫_0^{G_t(0)} ∫_{B(x,ρ(s))} u dy ds ≤ M_0u(x) ∫_0^{G_t(0)} |{G_t > s}| ds = M_0u(x) ∫G_t = M_0u(x). ∎

## 2. Hitting lemma (any K, any n)

**Lemma 2.1.** Let ψ ≥ 0, ∫ψ = 1, and suppose ψ∗u ≤ M_0u a.e. for every measurable 0 ≤ u ≤ 1. Let 0 < |E| < ∞, J ≥ 1, and
S_i = 1_E + Σ_{j=1}^{i} ψ^{∗j}∗1_E for 0 ≤ i ≤ J. Put H = ‖S_J‖_∞. Then 1 ≤ H ≤ J+1 and

    M_0^J 1_E ≥ S_J / H   a.e.

*Proof.* Each ψ^{∗j}∗1_E lies in [0,1], so 1 = ‖1_E‖_∞ ≤ H ≤ J+1, and 0 ≤ S_0 ≤ S_1 ≤ … ≤ S_J ≤ H a.e. Let Pu = ψ∗u; P is linear and positive, and S_{i+1} = 1_E + PS_i.
Let u_i = M_0^i1_E. By (F1) and (F4), 0 ≤ u_i ≤ 1 and u_i ≥ 1_E a.e., so u_i = 1 a.e. on E.
Claim: S_i ≤ H u_i a.e. for 0 ≤ i ≤ J. For i = 0: S_0 = 1_E = u_0 ≤ H u_0. Let the claim hold for some i < J.
A.e. on E: S_{i+1} ≤ S_J ≤ H = H u_{i+1}. A.e. outside E: S_{i+1} = PS_i ≤ H Pu_i ≤ H M_0u_i = H u_{i+1}. The case i = J is the assertion. ∎

## 3. Local estimate for the unit ball, n ≥ 3

**Proposition 3.1.** Let n ≥ 3 and K the unit ball. There are c_1 = c_1(n) ∈ (0,1) and, for every δ ∈ (0,1], an integer J = J(n,δ) such that: if |E| < ∞ and B is a
ball with |E∩B| ≥ δ|B|, then M_0^J1_E ≥ c_1δ^{(n−2)/n} a.e. on B.

*Proof.* Let B = B(z,ρ). By monotonicity we may replace E by a subset of E∩B of measure exactly δ|B|. So E ⊂ B and |E| = δω_nρⁿ. Put

    t_0 = |E|^{2/n} = (ω_nδ)^{2/n}ρ²,   ψ = G_{t_0},   m = ⌈ρ²/t_0⌉ = ⌈(ω_nδ)^{−2/n}⌉,   J = 2m.

Then ψ^{∗j} = G_{jt_0}, and Lemma 2.1 applies by (F5).

*Upper bound for S_J.* G_{jt_0}∗1_E ≤ (4πjt_0)^{−n/2}|E| = (4πj)^{−n/2} ≤ (4πj)^{−3/2}, because t_0^{n/2} = |E|, n ≥ 3 and 4πj > 1. Since Σ_{j≥1} j^{−3/2} ≤ 3 and (4π)^{3/2} > 44,
‖S_J‖_∞ ≤ 1 + 3/44 < 2.

*Lower bound on B.* If x ∈ B, y ∈ E, then |x−y| ≤ 2ρ, so for j ≥ m: |x−y|²/(4jt_0) ≤ ρ²/(mt_0) ≤ 1 and G_{jt_0}∗1_E(x) ≥ e^{−1}(4πjt_0)^{−n/2}|E| = e^{−1}(4πj)^{−n/2}. Summing over m < j ≤ 2m,
S_J(x) ≥ e^{−1}m(8πm)^{−n/2} = e^{−1}(8π)^{−n/2}m^{−(n−2)/2}. As δ ≤ 1, m ≤ 1 + (ω_nδ)^{−2/n} ≤ (1+ω_n^{−2/n})δ^{−2/n}.

By Lemma 2.1, M_0^J1_E ≥ S_J/2 ≥ c_1δ^{(n−2)/n} a.e. on B, with c_1 = (2e)^{−1}(8π)^{−n/2}(1+ω_n^{−2/n})^{−(n−2)/2}. ∎

## 4. The Lemma (sets)

Let M ≥ 1, δ = 1/(2M), N = J(n,δ), and let 0 < |E| < ∞. For a.e. x ∈ E the function q_x(ρ) = |E∩(x+ρK)|/|ρK| is continuous on (0,∞), tends to 1 as ρ → 0 by (F4), and is at most
|E|/(ρⁿ|K|). Since δ < 1, for these x there is a largest ρ(x) ∈ (0,∞) with q_x(ρ(x)) ≥ δ, and q_x(ρ) < δ for ρ > ρ(x).

Let F be a compact set of such points x ∈ E with |F| ≥ |E|/2. Finitely many of the open balls x + ρ(x)int K, x ∈ F, cover F. By (F2) there are finitely many pairwise disjoint balls
B_i = x_i + ρ(x_i)K with x_i ∈ F and F ⊂ ⋃3B_i. As F ⊂ E and q_{x_i}(3ρ(x_i)) < δ,

    |E|/2 ≤ |F| ≤ Σ|E∩3B_i| ≤ δ3ⁿΣ|B_i|,   so   |⋃B_i| = Σ|B_i| ≥ |E|/(2·3ⁿδ) = 3^{−n}M|E|.        (4.1)

By Proposition 3.1 applied to E in each B_i (always with the same J = N), M_0^N1_E ≥ c_1(2M)^{−(n−2)/n} ≥ (c_1/2)M^{−(n−2)/n} a.e. on ⋃B_i. With c_0 = min(c_1/2, 3^{−n}),

    |{M_0^N1_E ≥ c_0M^{−(n−2)/n}}| ≥ c_0M|E|.        (4.2)

This is the Lemma. ∎

## 5. Theorem 1

**5.1 Growth of the iterates.** Let n ≥ 3, 1 < p < n/(n−2), 0 ≤ f ∈ L^p, M ≥ 1, N = N(n,M) and κ = c_0M^{−(n−2)/n}. For λ > 0 the set E_λ = {f > λ} has finite measure, and f ≥ λ1_{E_λ} gives
M_0^Nf ≥ λM_0^N1_{E_λ}. By (4.2), |{M_0^Nf ≥ κλ}| ≥ c_0M|{f > λ}| for every λ > 0 (trivially if |E_λ| = 0). Multiply by pλ^{p−1} and integrate over λ ∈ (0,∞): κ^{−p}‖M_0^Nf‖_p^p ≥ c_0M‖f‖_p^p, that is

    ‖M_0^Nf‖_p^p ≥ c_0^{p+1} M^θ ‖f‖_p^p,   θ = 1 − p(n−2)/n > 0.        (5.1)

Fix M = M(n,p) with c_0^{p+1}M^θ ≥ 2^p. Then N = N(n,p) and ‖M_0^Nf‖_p ≥ 2‖f‖_p for all 0 ≤ f ∈ L^p.

**5.2 From the iterates to M_0f − f.** Let g = M_0f − f; by (F3), (F4) it is ≥ 0 a.e. and in L^p. By induction M_0^kf ≤ f + Σ_{i=0}^{k−1}M_0^ig a.e.: for k = 1 this is the definition of g, and
M_0^{k+1}f ≤ M_0f + Σ_{i=0}^{k−1}M_0^{i+1}g = f + g + Σ_{i=1}^{k}M_0^ig. Since M_0^Nf ≥ f a.e.,

    ‖f‖_p ≤ ‖M_0^Nf‖_p − ‖f‖_p ≤ ‖M_0^Nf − f‖_p ≤ Σ_{i=0}^{N−1}‖M_0^ig‖_p ≤ C‖M_0f − f‖_p,   C = Σ_{i=0}^{N−1}C_p^i.        (5.2)

C depends only on n and p. This is the inequality of Theorem 1. ∎

**5.3 Lerner's inequality.** (a+b)^p ≥ a^p + b^p for a, b ≥ 0, p ≥ 1. Hence ‖M_0f‖_p^p = ‖f+g‖_p^p ≥ ‖f‖_p^p + ‖g‖_p^p ≥ (1+C^{−p})‖f‖_p^p. ∎

**5.4 Failure for p ≥ n/(n−2) (unit ball).** Let h(x) = min(|x|^{2−n},1). The mean of |y|^{2−n} over the sphere |y−x| = s is max(|x|,s)^{2−n} ≤ |x|^{2−n}, so A_rh ≤ h for all r, and M_0h = h because h is continuous.
If p > n/(n−2), then h ∈ L^p, and both inequalities fail.

Let ε = n − (n−2)p with 0 ≤ ε ≤ 1 (this includes the endpoint ε = 0), R ≥ 1 and f_R = h1_{B(0,R)}. Then M_0f_R ≤ h, so M_0f_R = f_R a.e. in B(0,R). If |x| ≥ 2R and B(x,r) meets B(0,R), then r ≥ |x|/2, and
∫f_R ≤ nω_nR², so M_0f_R(x) ≤ n2ⁿR²|x|^{−n}. Therefore, using 2p + n − np = ε, p − 1 ≥ 1/(n−2) and p ≤ n/(n−2),

    ∫_{|x|≥R}(M_0f_R)^p ≤ nω_n∫_R^{2R}s^{ε−1}ds + (n2ⁿR²)^p nω_n∫_{2R}^∞ s^{n−1−np}ds ≤ C_nR^ε,   ‖f_R‖_p^p ≥ nω_n∫_1^R s^{ε−1}ds.        (5.3)

For ε = 0 the first quantity stays bounded while ‖f_R‖_p^p ≥ nω_n log R → ∞. So ‖M_0f_R‖_p/‖f_R‖_p → 1 and ‖M_0f_R − f_R‖_p/‖f_R‖_p → 0: both inequalities fail at p = n/(n−2). With 5.2 and 5.3 this proves
"if and only if p < n/(n−2)" for balls. ∎

## 6. Theorem 2 (every symmetric convex K, every n ≥ 1)

Put γ_n = max(0, (n−2)/n), so γ_1 = γ_2 = 0.

**6.1 Normalization.** For an invertible linear map T one has M_0^{TK}(f∘T^{−1}) = (M_0^Kf)∘T^{−1} (change of variables), and T multiplies all volumes by |det T|. So all claims are invariant under K → TK, and we may assume
that the covariance matrix |K|^{−1}∫_K x x^⊤dx is the identity (T = its inverse square root).

**Lemma 6.1.** Let h: ℝⁿ → [0,∞) be even and log-concave, ∫h = 1, ∫x_ix_kh(x)dx = σ²δ_{ik}, σ > 0. There are a_n, β_n, β'_n > 0 depending only on n such that
(a) h(0) = max h and β_nσ^{−n} ≤ h(0) ≤ β'_nσ^{−n}; (b) h(y) ≥ e^{−1}h(0) whenever |y| < a_nσ.

*Proof.* Replacing h by σⁿh(σ·) we may take σ = 1. By log-concavity and evenness h(0) ≥ h(x)^{1/2}h(−x)^{1/2} = h(x), so h(0) = max h > 0. Let L = {h ≥ e^{−1}h(0)}; L is convex, L = −L, 0 ∈ L, and
e^{−1}h(0)|L| ≤ ∫h = 1, i.e. h(0)|L| ≤ e.

*Decay.* Let q(x) = inf{λ > 0 : x ∈ λL} ∈ [0,∞]. If 1 ≤ λ < q(x), then x/λ ∉ L, so e^{−1}h(0) > h(x/λ) ≥ h(x)^{1/λ}h(0)^{1−1/λ}, i.e. h(x) ≤ e^{−λ}h(0). Letting λ ↑ q(x), and using h ≤ h(0) if q(x) ≤ 1,
h(x) ≤ h(0)e^{1−q(x)} for all x (so h(x) = 0 if q(x) = ∞). Since q is positively homogeneous of degree 1 and {q < 1} ⊂ L,
∫_{q<∞}q²e^{−q}dx = |{q<1}| n∫_0^∞λ^{n+1}e^{−λ}dλ ≤ n(n+1)!|L|.

*(b).* Let y ∉ L. There is a unit vector θ with ⟨x,θ⟩ ≤ ⟨y,θ⟩ for all x ∈ L. (Separation of a point from a nonempty convex set in ℝⁿ, closed or not: if y ∉ L̄ use the nearest point of L̄; if y ∈ L̄∖L, then y is not interior to L̄, because a convex
set and its closure have the same interior, so there are y_k → y with y_k ∉ L̄, and one passes to the limit in the unit vectors θ_k.) As L = −L, |⟨x,θ⟩| ≤ ⟨y,θ⟩ ≤ |y| on L, hence |⟨x,θ⟩| ≤ |y|q(x) if q(x) < ∞. Therefore
1 = ∫⟨x,θ⟩²h(x)dx ≤ e|y|²h(0)∫_{q<∞}q²e^{−q}dx ≤ e|y|²n(n+1)!h(0)|L| ≤ e²n(n+1)!|y|². So |y| ≥ a_n := (e²n(n+1)!)^{−1/2}. Equivalently, |y| < a_n implies y ∈ L.

*(a).* By (b), |L| ≥ ω_na_nⁿ, so h(0) ≤ e/|L| ≤ e/(ω_na_nⁿ) =: β'_n. Since ∫|x|²h = n, Chebyshev gives ∫_{|x|²≤2n}h ≥ 1/2, so h(0)ω_n(2n)^{n/2} ≥ 1/2, i.e. h(0) ≥ β_n := (2ω_n(2n)^{n/2})^{−1}. ∎

**Lemma 6.2.** Let K have identity covariance and φ = 1_K/|K|. With the constants of Lemma 6.1 and some b_n ≥ a_n depending only on n:
(i) β_n ≤ 1/|K| ≤ β'_n, and |x| ≤ b_n for x ∈ K; (ii) φ^{∗j} ≤ β'_nj^{−n/2} for all j ≥ 1; (iii) φ^{∗j}(y) ≥ e^{−1}β_nj^{−n/2} for all j ≥ 1 and |y| < a_n√j.

*Proof.* φ^{∗j} is a probability density, even, with covariance jI (sum of j independent centred vectors with covariance I). It is log-concave. For j = 1 this is the convexity of K. For j ≥ 2,

    φ^{∗j}(x) = |K|^{−j}|K_x|,   K_x = {(y_1,…,y_{j−1}) ∈ K^{j−1} : x − y_1 − … − y_{j−1} ∈ K} ⊂ ℝ^{(j−1)n},

K_x is compact, and (1−t)K_x + tK_{x'} ⊂ K_{(1−t)x+tx'} for 0 < t < 1 because K is convex. If K_x and K_{x'} are nonempty, the multiplicative Brunn–Minkowski inequality |(1−t)A+tB| ≥ |A|^{1−t}|B|^t for nonempty compact sets A, B
[K. Ball, An elementary introduction to modern convex geometry, in: Flavors of Geometry, MSRI Publ. 31 (1997), Theorem 5.2 and (5.1); hypotheses checked in the source] gives φ^{∗j}((1−t)x+tx') ≥ φ^{∗j}(x)^{1−t}φ^{∗j}(x')^t; otherwise the right side is 0. Now Lemma 6.1 with h = φ^{∗j}, σ = √j, gives
(ii), (iii); with j = 1 it gives the first part of (i), because φ(0) = 1/|K|. For the second part let 0 ≠ x ∈ K and 0 < a < a_n. By Lemma 6.1(b) for h = φ, K contains {|y| ≤ a}, hence also the cone with apex x over the disc {y ⊥ x, |y| ≤ a}. Its volume
n^{−1}|x|ω_{n−1}a^{n−1} is at most |K| ≤ 1/β_n; let a ↑ a_n: |x| ≤ b_n := n/(β_nω_{n−1}a_n^{n−1}). Since {|y| < a_n} ⊂ K, a_n ≤ b_n. ∎

**Proposition 6.3.** There are c_1 = c_1(n) > 0 and, for δ ∈ (0,1], integers J = J(n,δ) such that for every K, every E with |E| < ∞ and every ball B = z + ρK with |E∩B| ≥ δ|B|: M_0^J1_E ≥ c_1δ^{γ_n} a.e. on B.

*Proof.* Assume, by 6.1 and monotonicity, that K has identity covariance, E ⊂ B and |E| = δ|B|. Let r = δ^{1/n}ρ, so |E| = |rK| = rⁿ|K|, and ψ = 1_{rK}/|rK|. As K = −K, ψ∗u = A_ru ≤ M_0u, so Lemma 2.1 applies. Also ψ^{∗j}(x) = r^{−n}φ^{∗j}(x/r).
Put D = β'_n/β_n ≥ 1, d = e^{−1}β_n/β'_n, and m = 1 + ⌈4b_n²a_n^{−2}δ^{−2/n}⌉ ≥ 5.

Upper bound: ψ^{∗j}∗1_E ≤ r^{−n}β'_nj^{−n/2}|E| = β'_n|K|j^{−n/2} ≤ Dj^{−n/2}. Hence ‖S_J‖_∞ ≤ 1 + DΣ_{j≤J}j^{−n/2}.
Lower bound on B: if x ∈ B, y ∈ E, then x−y ∈ 2ρK, so |x−y|/r ≤ 2b_nδ^{−1/n} < a_n√j for j ≥ m, and by 6.2(iii) ψ^{∗j}∗1_E(x) ≥ e^{−1}β_n|K|j^{−n/2} ≥ dj^{−n/2}. Hence S_J ≥ dΣ_{m≤j≤J}j^{−n/2} on B.

By Lemma 2.1, a.e. on B,   M_0^J1_E ≥ dΣ_{m≤j≤J}j^{−n/2} / (1 + DΣ_{1≤j≤J}j^{−n/2}).

* n ≥ 3, J = 2m: the numerator is ≥ dm(2m)^{−n/2} = d2^{−n/2}m^{−(n−2)/2}, the denominator is ≤ 1+3D, and m ≤ (2+4b_n²a_n^{−2})δ^{−2/n}. So the quotient is ≥ c_1δ^{(n−2)/n}.
* n = 2, J = m²: Σ_{m≤j≤m²}1/j ≥ log m, and 1 + D(1+2log m) ≤ (1+3D)log m since log m ≥ log 5 > 1. The quotient is ≥ d/(1+3D).
* n = 1, J = 4m: Σ_{m≤j≤4m}j^{−1/2} ≥ 2√m, and 1 + D·2√(4m) ≤ (1+4D)√m. The quotient is ≥ 2d/(1+4D). ∎

**6.4 Conclusion.** Section 4 used only (F2), (F4) and the local estimate, so it holds word for word for K-balls with Proposition 6.3 instead of 3.1. It gives, for every n ≥ 1, every K and every M ≥ 1,

    |{M_0^N1_E ≥ c_0M^{−γ_n}}| ≥ c_0M|E|   whenever 0 < |E| < ∞,   c_0 = c_0(n) > 0, N = N(n,M), both independent of K.        (6.1)

Sections 5.1–5.3 then hold word for word with θ = 1 − pγ_n, which is positive exactly for p < n/(n−2) if n ≥ 3 and equals 1 for n = 1, 2. The constants c_0, N and C_p in (F3) do not depend on K. So
‖f‖_p ≤ C(n,p)‖M_0f − f‖_p, and Lerner's inequality holds with A = (1+C^{−p})^{1/p}, for all K, for 1 < p < n/(n−2) if n ≥ 3 and for all 1 < p < ∞ if n = 1, 2. This is Theorem 2. For n ≥ 3 and K the ball it is a second proof of Theorem 1. ∎

## 7. Special and degenerate cases

1. *The exponent in the Lemma is sharp.* For E the unit ball, M_0^N1_E ≤ h = min(|x|^{2−n},1) for all N by 5.4, so |{M_0^N1_E ≥ t}| ≤ t^{−n/(n−2)}|E|. With t = c_0M^{−(n−2)/n} this is a constant times M|E|.
2. *N must grow with M, so the Lemma is not trivial.* For E the unit ball and fixed N, M_0^N1_E(x) ≤ C_N(1+|x|)^{−n}(log(e+|x|))^{N−1}. For |x| ≤ 1 this is clear. For |x| > 1 use induction on N: averages over radii r ≤ |x|/2 are at most a constant times
   the bound at x, and for r > |x|/2 the average is at most r^{−n} times the integral of the previous bound over B(0,3r), i.e. at most C r^{−n}(log(e+r))^{N−1} (one more logarithm in each step after the first). Hence, for small t,
   |{M_0^N1_E ≥ t}| ≤ C'_N t^{−1}(log(1/t))^{N−1} = o(t^{−n/(n−2)}), and (4.2) with a fixed N fails for large M. The proof above gives N ≤ C_nM^{2/n}.
3. *C(n,p) → ∞ as p ↑ n/(n−2).* By (5.3) with ε = n − (n−2)p ∈ (0,1] and R → ∞, C(n,p)^p ≥ c_n/ε. So no constant works uniformly up to the endpoint.
4. *Multi-scale sets* (tiny far apart balls, Cantor-type sets, mixtures of different radii) are covered: in Section 4 the radius ρ(x), hence the step of the random walk, is chosen separately for each x, while the number of steps N is the same.
5. *Reading note for Theorem 2.* For general K the range p < n/(n−2) is not claimed to be sharp and the "only if" does not transfer from balls: by Zbarsky's Theorem 3(2), for generic K (cube and cross-polytope included)
   there is q > n/(n−2) such that M_0 has no nonzero fixed point in L^p for p ≤ q.
6. *p = 1 and p = ∞.* For p = 1 the inequality is empty (M_0f ∉ L¹ unless f = 0). For p = ∞ it fails (f = 1).
7. *Where p < n/(n−2) is used.* Only in θ > 0 in (5.1). The gain from the trivial bound cδ to cδ^{(n−2)/n} in Section 3 is essential: with cδ one would get θ = 1 − p < 0.
8. *A slightly stronger form.* Sections 2–5 use only G_t∗u ≤ M_0u. So for the unit ball Theorem 1 also holds with M_0 replaced by the smaller heat maximal operator sup_{t>0}G_t∗f.

## 8. Literature

**Is Theorem 1 known? I found no proof or statement of it in the published literature (search on 21 December 2026).**

* The question is quoted correctly from the poster "Lerner's inequality in arbitrary dimension" (2013; checked in an archived copy, box "Conclusions and Questions").
* Ivanisvili–Jaye–Nazarov, IMRN 2017, 2464–2479: uncentered and almost centered operators, all p. For the centered operator only the counterexample for p > n/(n−2) and the absence of fixed points for p ≤ n/(n−2).
* Korry, Collect. Math. 52 (2001), 289–294: for balls, nonconstant fixed points in L^p exist if and only if n ≥ 3 and p > n/(n−2). This does not give a uniform bound; at p = n/(n−2) there are no fixed points, but the inequality fails (5.4).
* Ivanisvili–Zbarsky, C. R. Math. 357 (2019), 339–344: n = 1, p < 2. They note that for every n the inequality holds for p close to 1 and ask for the maximal p_0(n). Theorem 1 answers this for n ≥ 3: p_0(n) = n/(n−2).
* Zbarsky, J. Geom. Anal. 31 (2021), 817–824: n = 1, 2, all p, all K, with ε = ε(K,p). His Remark 2 says it seems likely that ε does not depend on K "but it is not clear how to show this". Theorem 2 gives this independence. For n ≥ 3 the paper treats only fixed points.
  His proof goes through ‖M^{n+1}f‖_p ≥ (1+ε)‖f‖_p and the same telescoping as in 5.2, which is therefore standard.
* Pérez Lázaro, arXiv:1908.08425 (J. Math. Anal. Appl. 2020): n = 1, all p.
* Kinnunen–Martio, Maximal operator and superharmonicity (2000): the iterates of the centered operator converge to the least superharmonic majorant. This is the qualitative background of the Lemma; no uniform N and no measure estimate.
* Martín–Soria, arXiv:math/0409017: rearrangement invariant spaces that contain nonconstant fixed points; again no norm inequality.
* I checked the papers which a citation index lists as citing the papers of Ivanisvili–Jaye–Nazarov, Ivanisvili–Zbarsky, Zbarsky and Pérez Lázaro (besides each other: Ostrovsky–Sirota 2017, Pan 2022, Pan–Dong 2022, Lerner 2026; abstracts, and full text where the topic was close) and
  recent arXiv listings on maximal operators. None treats a lower bound for the centered operator for n ≥ 3 and p < n/(n−2).

## 9. Numerics and disclosures

`code_blind_A/checks.py` (floating point, for sanity only; no proof uses it). The four tests were run separately, `python3 checks.py A` etc.

* A. n = 3 (critical exponent 3), ratio ‖M_0f_R − f_R‖_p^p/‖f_R‖_p^p for R = 10, 10³, 10⁵: p = 2: 0.125, 0.118, 0.118; p = 2.5: 0.035, 0.027, 0.026; p = 2.9: 0.013, 0.0060, 0.0044; p = 3: 0.0101, 0.0037, 0.0023 (like 1/log R), as in 5.4.
* B. Lemma 2.1 for a ball, a shell and a ball with shells in ℝ³, J = 12: ‖S_J‖_∞ ≤ 1.05 and M_0^J1_E ≥ S_J/‖S_J‖_∞ at all grid points.
* C. Lower bound for t³|{M_0^N1_E ≥ t}|/|E| (n = 3, M = t^{−3}) for eight sets on a grid (ball, random balls, Cantor-type, disc, tube, sphere, mixtures), t = 1/2, 1/4, 1/8: all values lie between 0.12 and 4.3, as the Lemma predicts.
* D. Lemma 6.2 for an interval and a cube: j^{n/2}φ^{∗j}(0) is nearly constant for j ≤ 8 and φ^{∗j}(a_n√j) ≥ 0.89φ^{∗j}(0).

Disclosures. (1) No other file of this folder and no forbidden folder or file was opened or listed; no git command was used. (2) One web search during the literature check (after 19:33, when the complete route was already saved) returned, among other hits,
three lines of a public progress log of this project. They concern a different target (the uncentered maximal function) and contain nothing about the claims treated here. I did not open that file or its cached copy, and later searches used only citation and arXiv listings.
