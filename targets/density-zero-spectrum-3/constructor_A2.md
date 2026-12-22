Curated by Paata Ivanisvili

# N161, indicator version: two rigidity theorems. The tree does not help for indicators

Question (Nazarov–Olevskii, indicator form): is there a set S, 0 < |S| < ∞, such that the
spectrum of 1_S has uniform density zero?

**This file does not answer the question.** It answers the question of the coordinator: does the
tree construction (pieces of unit bandwidth, own frequency for every piece, frequencies chosen
last) help for F = 1_S? The answer is no, by Theorem 1. Theorem 2 is a second, more general
obstruction; it contains the theorem on separated skeletons of `paper/density-zero-spectrum`
(with a weaker hypothesis and a proof of half a page). What remains open is in
`NOTE_indicators.md`.

Notation: f̂(x) = ∫ f(t) e^{−itx} dt. H¹ = H¹(ℝ) is the Sobolev space, ‖f‖²_{H¹} = ‖f‖₂² + ‖f′‖₂²;
functions in H¹ are continuous, tend to 0 at infinity, and ‖f‖_∞ ≤ ‖f‖_{H¹}. ℤ^{(∞)} is the set of
integer sequences N = (N_1, N_2, …) with finitely many nonzero terms, and
N·λ = Σ N_i λ_i for λ ∈ ℝ^ℕ.

## 1. Free frequencies never give an indicator function

**Theorem 1.** Let B_N ∈ H¹(ℝ), N ∈ ℤ^{(∞)}, with Σ_N ‖B_N‖_{H¹} < ∞. Let λ^{(k)} ∈ ℝ^ℕ,
k = 1, 2, …, be such that |N·λ^{(k)}| → ∞ as k → ∞ for every fixed N ≠ 0. Put

  F_k(t) = Σ_N B_N(t) e^{i(N·λ^{(k)})t}.

If there is a finite set D ⊂ ℂ such that every F_k takes its values in D almost everywhere, then
B_N = 0 for all N.

*Proof.* We may assume 0 ∈ D. Let P(z) = Π_{d∈D}(z − d) = Σ_{l=1}^{m} p_l z^l (no constant term as
0 ∈ D). For ω ∈ 𝕋^∞ = (ℝ/2πℤ)^ℕ put Φ(t,ω) = Σ_N B_N(t) e^{iN·ω}. The series converges absolutely in
H¹ for every ω, so Φ(·,ω) ∈ H¹. Fix M ∈ ℤ^{(∞)} and g ∈ C_c(ℝ). Since P(F_k) = 0 a.e.,

  0 = ∫ g e^{−i(M·λ^{(k)})t} P(F_k) dt
    = Σ_{l=1}^{m} p_l Σ_{N_1,…,N_l} ∫ g(t) B_{N_1}(t)⋯B_{N_l}(t) e^{i((N_1+…+N_l−M)·λ^{(k)})t} dt.

The term (N_1,…,N_l) is at most ‖g‖_1 Π‖B_{N_i}‖_∞ ≤ ‖g‖_1 Π‖B_{N_i}‖_{H¹} in modulus, which is
summable and does not depend on k. If N_1+…+N_l ≠ M, the term tends to 0 as k → ∞ by the
Riemann–Lebesgue lemma. By dominated convergence

  0 = ∫ g(t) c_M(t) dt,  c_M(t) = Σ_l p_l Σ_{N_1+…+N_l=M} B_{N_1}(t)⋯B_{N_l}(t).

As g is arbitrary and c_M is continuous, c_M = 0 everywhere. But c_M(t) is the M-th Fourier
coefficient of the continuous function ω ↦ P(Φ(t,ω)). So P(Φ(t,ω)) = 0 for all t and ω, that is,
Φ(t,ω) ∈ D. For fixed ω the function Φ(·,ω) is continuous, has values in the finite set D and tends
to 0 at infinity. So it is identically 0. Hence all its Fourier coefficients B_N(t) are 0. ∎

*Variant (only square summable pieces).* Let all B_N have spectrum in [−W,W] and Σ‖B_N‖₂² < ∞, let
the intervals N·λ^{(k)} + [−W,W] (over the N with B_N ≠ 0) be pairwise disjoint for every k, and let
every F_k be {0,1}-valued. Then again all B_N = 0. *Proof.* Given ε > 0 let 𝒩_0 be a finite set of
indices with Σ_{N∉𝒩_0}‖B_N‖₂² ≤ ε², and let F_k^{0} be the sum over 𝒩_0. By Plancherel
‖F_k − F_k^0‖₂ ≤ ε for all k, so ‖F_k² − (F_k^0)²‖₁ ≤ 2ε(Σ‖B_N‖₂²)^{1/2}. Test F_k² − F_k = 0 with
g e^{−i(M·λ^{(k)})t}, g ∈ C_c(ℝ), let k → ∞ in the finite sum and then ε → 0. This gives
B_M = Σ_{N+N′=M} B_N B_{N′} a.e. for every M (the sum converges absolutely in L¹). So
Φ ∈ L²(ℝ×𝕋^∞) satisfies Φ² = Φ a.e. For a.e. ω the function Φ(·,ω) is in L²(ℝ) and has its spectrum in
[−W,W]; so it is (a.e. equal to) a continuous function that tends to 0 at infinity, and it is
{0,1}-valued. Hence it is 0. ∎

**What it means for the tree.** In `blind_reconstruction_A.md` all sizes (η_p, the polynomials V_{η_p},
the numbers γ^p_q, α_p) are fixed first and do not depend on the frequencies. Then the frequencies
λ_p are chosen one after the other, each of them being *any* number above a bound that depends on the
earlier ones; we take them in 2πℤ, so that the phases e^{−inλ_p j_p} there are 1. The function is
F_λ = Σ_N B_N(t) e^{iN·λt}, where N ∈ ℤ^{(∞)} counts the λ_p and B_N is a sum of pieces c e^{imt}ψ(t−j) that
do not depend on λ. Here Σ‖B_N‖_{H¹} < ∞: the node p contributes at most Cα_p(1+|m_p|)K(η_p), where m_p
is the sum of the numbers m along the branch; 1+|m_p| ≤ η_p^{−1/2} by the definition of the weights w,
the degree K(η) of V_η is at most Cη^{−3/2}, and Σ_p α_p η_p^{−2} ≤ 2. Choosing the λ_p larger and larger
we get admissible λ^{(k)} with |N·λ^{(k)}| → ∞ for every N ≠ 0. So by Theorem 1 no scheme with these two
features

 (a) pieces of bounded bandwidth, summable;
 (b) frequencies that can be chosen freely after all other data,

produces an indicator function, or any nonzero function with finitely many values. The feature that
makes the tree work for the linear problem (own free frequency for every piece) is exactly what is
forbidden for indicators. (In the construction of Nazarov and Olevskii for indicators (b) holds, and
the bandwidths double at every step; so (a) fails, as it must.)

## 2. A rigidity theorem for the spectrum of an indicator function

**Theorem 2.** Let S ⊂ ℝ, 0 < |S| < ∞, F = 1_S, Q = {x : F̂(x) ≠ 0}. Let α: Q → ℝ be a measurable
function with α(0) = 0 and

(2.1)  α(x) + α(y) = α(x′) + α(y′) whenever x, y, x′, y′ ∈ Q and x + y = x′ + y′.

If

(2.2)  ∫_Q |x − α(x)| |F̂(x)|² dx < ∞,

then α(x) = x for almost every x ∈ Q.

(F̂ is continuous, Q is open and symmetric, and 0 ∈ Q as F̂(0) = |S|.)

*Proof.* Step 1. Taking y′ = 0 in (2.1): α(x+y) = α(x)+α(y) if x, y, x+y ∈ Q; in particular
α(−x) = −α(x). For s ∈ ℝ let F_s ∈ L² be the function with F̂_s = e^{isα}F̂ on Q and F̂_s = 0 off Q.
It is real, since F̂_s(−x) is the complex conjugate of F̂_s(x). We claim that F_s² = F_s a.e. For every z

  (F_s²)^(z) = (1/2π) ∫ F̂_s(y) F̂_s(z−y) dy.

The integrand vanishes unless y ∈ Q and z−y ∈ Q. By (2.1) the number α(y)+α(z−y) is the same for all
these y; call it α₂(z). So (F_s²)^(z) = e^{isα₂(z)} (F²)^(z) = e^{isα₂(z)} F̂(z) if z ∈ Q+Q, and
(F_s²)^(z) = 0 = F̂(z) if z ∉ Q+Q. If z ∈ Q, then z = z+0 gives α₂(z) = α(z). If z ∉ Q, then
F̂(z) = 0. In all cases (F_s²)^(z) = F̂_s(z). This proves the claim: F_s is {0,1}-valued.

Step 2. Put β(x) = x − α(x), and let G_s ∈ L² be the function with Ĝ_s = e^{isβ}F̂. As
e^{isβ(x)} = e^{isx} e^{−isα(x)}, we have G_s(t) = F_{−s}(t+s), so every G_s is {0,1}-valued. For a
difference of two {0,1}-valued functions the L¹ norm is the square of the L² norm. Hence

  ∫|G_s − G_r| dt = ∫|G_s − G_r|² dt = (1/2π) ∫_Q |e^{i(s−r)β(x)} − 1|² |F̂(x)|² dx =: v(s−r).

The triangle inequality in L¹ along the points 0, s/n, 2s/n, …, s gives v(s) ≤ n v(s/n).

Step 3. |e^{iu} − 1|² ≤ min(4, u²) ≤ 2|u|. So v(r)/|r| is at most (1/2π) times the integral of
min(4/|r|, |r|β²)|F̂|². The integrand is at most 2|β||F̂|², which is integrable by (2.2), and tends to 0
as r → 0. So v(r)/|r| → 0. By Step 2, v(s) ≤ |s| · v(s/n)/(|s|/n) → 0 as n → ∞. So v(s) = 0 for all
s. With s = 1 and s = √2 we get β(x) ∈ 2πℤ and √2 β(x) ∈ 2πℤ for a.e. x ∈ Q, that is, β = 0 a.e. ∎

**Corollary 3** (the theorem on separated skeletons, with a weaker hypothesis). Let W > 0 and
Λ ⊂ ℝ be such that any two distinct elements of Λ+Λ differ by more than 4W. If |S| < ∞ and
spec 1_S ⊂ Λ + [−W,W], then |S| = 0.

*Proof.* Let |S| > 0. As 0 ∈ Q, there is λ_0 ∈ Λ with |λ_0| ≤ W. Distinct elements of Λ differ by more
than 4W (add λ_0). So every x ∈ Q is x = λ(x) + r(x) with unique λ(x) ∈ Λ, |r(x)| ≤ W, and λ(0) = λ_0.
Put α(x) = λ(x) − λ_0. If x+y = x′+y′ in Q, then |λ(x)+λ(y)−λ(x′)−λ(y′)| ≤ 4W, so
λ(x)+λ(y) = λ(x′)+λ(y′), and (2.1) holds. |x−α(x)| = |r(x)+λ_0| ≤ 2W, so (2.2) holds. By Theorem 2,
x = λ(x) − λ_0 for a.e. x ∈ Q. This is a countable set of x (Λ is discrete), but |Q| > 0. ∎

(In `paper/density-zero-spectrum`, Theorem 1, the set Λ ∪ (Λ+Λ) is assumed to be 4W-separated.)

**Remarks.**
1. α = 0 is always allowed in (2.1). Then Theorem 2 is the known fact that no nontrivial indicator
   function is in H^{1/2}. In general (2.2) is the H^{1/2} condition for the part x − α(x) of the
   frequency.
2. If α satisfies (2.1) and is not the identity a.e. on Q, then v is not identically 0. As v is
   continuous and v(s) ≤ n v(s/n), there is c > 0 with v(r) ≥ c|r| for all small r. For α = 0 this is
   the trivial bound |S Δ (S+r)| ≥ c|r|. So the part x − α(x) of the frequency carries at least as much
   energy as the frequencies of a function with one jump, for every admissible α.
3. On an interval J ⊂ Q condition (2.1) makes α affine, and the slope is the same on all components of
   Q (compare with the component of 0). So every admissible α is α(x) = cx + d(x) with a constant c and
   a step function d that is constant on every component of Q, vanishes on the component of 0 and is
   again admissible: d respects the addition of the components.
4. The same proof works for functions with values in a finite set D ∋ 0, if (2.1) is assumed for sums
   of m = |D| terms.

## 3. Consequence for constructions

By Theorem 2 a construction of an indicator function with components of bounded length must create
near-coincidences λ + λ′ ≈ λ″ (or λ+λ′ ≈ λ″+λ‴) between its frequencies, with offsets
λ+λ′−λ″ that are not bounded and that cannot be removed by any additive correction of finite energy
(2.2). Rapidly increasing frequencies are excluded. See `NOTE_indicators.md`.
