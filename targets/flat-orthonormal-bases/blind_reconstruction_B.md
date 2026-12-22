Curated by Paata Ivanisvili

# Blind reconstruction B — bounded orthonormal bases for arbitrary frequency sets (problem N187), level 2

Written from `blind_statements_B.md` and from my own report `blind_reconstruction_A.md` (quoted as [A]) alone. All four statements are proved below, without extra hypotheses.

## 0. Verdicts

| Statement | Verdict | Remark |
|---|---|---|
| Theorem 6 (splitting into groups) | **VALID**, complete proof in Section 3 | holds for every ε > 0; (a) with the constant 12π |
| Theorem 5 (all frequency sets) | **VALID**, complete proof in Section 5 | I_1 = [−½,3/2] |
| Theorem 7 (few groups, L²(3I)) | **VALID**, complete proof in Section 6 | C_7(K) = C(1+K)^{1/2}, and k can be replaced by k^{1/2} |
| Corollary 8 (two polynomial clusters) | **VALID**, Section 6 | case k = 2, K = 1 of Theorem 7 |

**Route.**
1. Let α = ε/2 and let u be the *largest* subharmonic function on ℂ with u ≤ α|Im z| and logarithmic poles of order m(ξ) at the points ξ of Ξ. Its Riesz measure is Σm(ξ)δ_ξ + ρdx with 0 ≤ ρ ≤ α/π. The missing density η = α/π − ρ ≥ 0 has total mass at most N.
2. Let G be the open set where the centred maximal function of η exceeds α/(2π). Then |G| ≤ 6πN/α, Ξ ⊂ G, and u(b+it) ≥ α|t|/2 for all t if b ∉ G. The groups are the sets Ξ ∩ (component of G).
3. Atomization of (ρ+α/π)dx gives an entire function W vanishing on Ξ with |W(z)| ≤ Ce^{2α|Im z|} and |W(z)| ≥ ce^{α|Im z|} on vertical strips near every b ∉ G.
4. The Cauchy integral of 1/W over such a vertical line gives an entire function S_b of exponential type 2α = ε which is 1 on Ξ to the left of b, 0 on Ξ to the right of b (with multiplicities), and differs from 1_{(−∞,b)} by O(1/(1+α|x−b|)) on ℝ. Differences of such functions are the Fourier multipliers that cut out the groups; they are convolutions with functions supported in [−ε,ε], and the sum of their squares is bounded.
5. Theorem 5: orthonormal bases in the single groups have sup_I|f|² ≤ C max(1, diam Ξ_i/#Ξ_i). By (a) the average over all N functions is bounded. Absorption finishes the proof.
6. Theorem 7: merge the groups into at most k groups of total diameter ≤ C(1+K)N; apply Theorem 1 in L²(3I) to the local functionals of all groups together, each normalized by the size of its group.

## 1. Conventions and tools

z = x+iy, ℍ = {y > 0}, D(a,r) is the open disc. μ = Σ_ξ m(ξ)δ_ξ is the counting measure of Ξ, μ(ℝ) = N. C, c are absolute positive constants, which may change from line to line; γ_1,…,γ_5 are fixed absolute constants, and C_6 is the constant of Theorem 6. |E| is Lebesgue measure on ℝ. PI_D[f] is the Poisson integral in a disc D. For a subharmonic function u ≢ −∞ on ℂ, ν_u = (1/2π)Δu is its Riesz measure. For u = α|y| it is (α/π)dx on ℝ.

Standard facts. (S1)–(S5) are in T. Ransford, *Potential Theory in the Complex Plane*, London Math. Soc. Student Texts 28, Cambridge Univ. Press 1995: Section 3.4 (S1), Section 3.6 (S2), Section 4.1 (S3), Section 3.7 (S4), Section 4.5 (S5). (S6) is the Herglotz representation in the half-plane; see J. B. Garnett, *Bounded Analytic Functions*, Academic Press 1981, Section I.3.

- **(S1)** (Brelot–Cartan) If a family 𝓕 ≠ ∅ of subharmonic functions on ℂ is locally uniformly bounded above, the upper semicontinuous regularization of sup 𝓕 is subharmonic.
- **(S2)** (Removable singularities) A function that is subharmonic in D(ξ,r)∖{ξ} and bounded above near ξ extends to a subharmonic function in D(ξ,r).
- **(S3)** (Poisson modification) Let u ≢ −∞ be subharmonic near a closed disc D̄. The function which is PI_D[u] in D and u outside D is subharmonic, harmonic in D, and ≥ u.
- **(S4)** Two subharmonic functions on ℂ with the same Riesz measure differ by a harmonic function.
- **(S5)** (Poisson–Jensen) If u ≢ −∞ is subharmonic near D̄, D = D(a,R), then for z ∈ D: u(z) = PI_D[u](z) − ∫_D g_D(z,w)dν_u(w), where g_D ≥ 0 is Green's function. For z = a: (1/2π)∫_0^{2π}u(a+Re^{iθ})dθ = u(a) + ∫_0^R ν_u(D(a,t))dt/t.
- **(S6)** (Herglotz) A non-negative harmonic function h in ℍ has the form h(x+iy) = βy + (y/π)∫_ℝ dτ(s)/((x−s)²+y²), β ≥ 0, τ ≥ 0.

Two consequences of (S6), for a non-negative harmonic function h in ℍ:

**(H1)** h(x+iy) ≤ (1+|x−b|/y)² h(b+iy). Indeed |b+iy−s| ≤ |x+iy−s|+|x−b| ≤ (1+|x−b|/y)|x+iy−s|.

**(H2)** h(b+ir) ≤ (π/2)·(1/π)∫_0^π h(b+re^{iθ})dθ. Indeed for s−b = σ, 0 < |σ| ≠ r,

∫_0^π r sin θ dθ/|re^{iθ}−σ|² = (1/|σ|) log|(r+|σ|)/(r−|σ|)| ≥ 2 min(1/r, r/σ²) ≥ 2r/(r²+σ²),

because log((1+t)/(1−t)) ≥ 2t for 0 ≤ t < 1. (For σ = 0 the integral is 2/r.) Integrate over τ; for the term βy we have ∫_0^π βr sin θ dθ = 2βr.

## 2. Attempts to refute

- *Cutting at points of low density is not enough.* A natural first idea is to cut Ξ at points b for which μ([b−r,b+r]) ≤ cεr for all r > 0. This fails, however small c is. Let 0 < c ≤ 1/8, ε = 1, b = 0, and let Ξ consist of the points ±2^j, j_0 ≤ j < j_0+J, with multiplicities m_j = ⌈c2^j⌉, where c2^{j_0} ≥ 1. Then μ([−r,r]) ≤ 8cr for all r > 0. Suppose that S is entire of exponential type ≤ 1, |S| ≤ C_0 on ℝ (C_0 ≥ 1), and that S has a zero of order m_j at every 2^j and S−1 has one at every −2^j. By Taylor's formula and Bernstein's inequality |S(2^j+s)| ≤ C_0|s|^{m_j}/m_j! ≤ C_0e^{−m_j} for |s| ≤ m_j/e². Since log|S(i)| ≤ 1 + (1/π)∫log|S(x)|dx/(1+x²), we get |S(i)| ≤ eC_0e^{−c′c²J} with an absolute c′ > 0. In the same way |1−S(i)| ≤ e(C_0+1)e^{−c′c²J}. For large J this is a contradiction. So no uniformly bounded multiplier separates the two halves of Ξ at 0, although the density at 0 is small at all scales: the loss is quadratic in the density and adds up over the scales. One has to cut at better points. The set G of Section 3, defined by the swept-out mass η and not by μ, takes this into account.
- *One point of multiplicity N, equally spaced points, N independent frequencies with huge gaps.* In these cases there is one group, or all groups are single points; everything is explicit and consistent.
- *Theorem 5, hidden growth in the number of groups.* The basis functions of the final basis are combinations of functions from many groups. The absorption matrix has row sums that are bounded with the weights sup_I|f_j|, so this costs only a constant. For the inner product of L²(3I) itself the groups are not orthogonal; this is why the bound in Theorem 7 depends on k.

## 3. Theorem 6

Fix α > 0. (At the end α = ε/2.)

### 3.1 The extremal function

**Lemma M1.** *There is a subharmonic function u on ℂ such that*
- (a) u(z) ≤ α|y|, u(z̄) = u(z), *and u is harmonic in ℂ∖ℝ;*
- (b) *the set A = {x ∈ ℝ : u(x) = 0} is closed and A ∩ Ξ = ∅;*
- (c) ν_u = μ + ρ(x)dx, *where 0 ≤ ρ ≤ α/π almost everywhere and ρ = 0 almost everywhere on ℝ∖A;*
- (d) *the function η = α/π − ρ satisfies 0 ≤ η ≤ α/π, η = α/π almost everywhere on ℝ∖A, and ∫_ℝ η dx ≤ N.*

*Proof.* **Step 1 (the family).** Let 𝓕 be the set of all subharmonic functions v on ℂ with v(z) ≤ α|y| such that v(z) − m(ξ)log|z−ξ| is bounded above near ξ, for every ξ ∈ Ξ. Let L = N/α,

q(z) = |y|/L + log|z| − log|x+i(|y|+L)|, v_*(z) = Σ_ξ m(ξ)q(z−ξ).

The function q − log|z| is continuous, harmonic off ℝ, and its derivative in y at y = 0+ is 1/L − L/(x²+L²) ≥ 0; so it is subharmonic, and so is q. Since |z| ≤ |x+i(|y|+L)|, q ≤ |y|/L and v_* ≤ N|y|/L = α|y|. So v_* ∈ 𝓕. Because |x−ξ+i(|y|+L)|² = |z−ξ|²+2|y|L+L² and log(1+t) ≤ t,

0 ≤ α|y| − v_*(z) ≤ Σ_ξ m(ξ)(2|y|L+L²)/(2|z−ξ|²) → 0 uniformly on |z| = R as R → ∞. (3.1)

**Step 2 (the maximal element).** Let v ∈ 𝓕. By (S2) the function v − m(ξ)log|z−ξ| extends to a subharmonic function in D(ξ,2). On |z−ξ| = 1 it is at most α. By the maximum principle

v(z) ≤ m(ξ)log|z−ξ| + α for |z−ξ| ≤ 1, for all v ∈ 𝓕. (3.2)

Let u be the upper semicontinuous regularization of sup 𝓕. By (S1) it is subharmonic; since α|y| is continuous, u ≤ α|y|; and by (3.2) u satisfies (3.2). So u ∈ 𝓕, and u is the largest element of 𝓕. The family is invariant under v ↦ v(z̄), so u(z̄) = u(z). In particular u ≥ v_*.

**Step 3 (u off A).** u ≤ 0 on ℝ and u is upper semicontinuous, so {x ∈ ℝ : u(x) < 0} is open in ℝ, A is closed, and u = −∞ on Ξ.
(i) Let D be a disc with D̄ ∩ ℝ = ∅. The Poisson modification of u in D is in D at most PI_D[α|y|] = α|y|. So it belongs to 𝓕, it is ≥ u, hence it equals u: u is harmonic in D.
(ii) Let a ∈ ℝ∖Ξ and u(a) < 0. Choose D = D(a,r) with D̄ ∩ Ξ = ∅ and u < 0 on D̄. In D the Poisson modification is at most max_{∂D}u < 0 ≤ α|y|. As before, u is harmonic in D.
(iii) Let a = ξ ∈ Ξ. By (3.2) there is D = D(ξ,r), r < 1, with D̄ ∩ Ξ = {ξ} and u < 0 on D̄. The function u_1 = u − m(ξ)log(|z−ξ|/r) extends to a subharmonic function near D̄ by (S2). Let ũ_1 be its Poisson modification in D and ũ = ũ_1 + m(ξ)log(|z−ξ|/r). Then ũ is subharmonic, ũ ≥ u, ũ = u outside D, and in D: ũ = PI_D[u] + m(ξ)log(|z−ξ|/r) ≤ max_{∂D}u < 0. So ũ ∈ 𝓕 and ũ = u. Hence u − m(ξ)log|z−ξ| is harmonic in D.
By (i)–(iii), ν_u = μ on ℂ∖A.

**Step 4 (ν_u on A).** Let a ∈ A and r > 0. By (S5) and u(a) = 0

∫_0^r ν_u(D(a,t))dt/t = (1/2π)∫_0^{2π}u(a+re^{iθ})dθ ≤ (αr/2π)∫_0^{2π}|sin θ|dθ = 2αr/π. (3.3)

Let ν_A be the restriction of ν_u to A. If Q is an interval of length ℓ which contains a point a ∈ A, then Q ⊂ [a−ℓ,a+ℓ] and ν_u(Q)log 2 ≤ ∫_ℓ^{2ℓ}ν_u(D(a,t))dt/t ≤ 4αℓ/π. Covering a subset of A by short intervals we see that ν_A is absolutely continuous, ν_A = ρdx, with ρ = 0 off A. For almost every a ∈ A we have ν_A([a−t,a+t]) = 2t(ρ(a)+o(1)) as t → 0. Inserting this into (3.3) and letting r → 0 we get 2ρ(a) ≤ 2α/π. This proves (a), (b), (c), and the first part of (d).

**Step 5 (the mass of η).** Let h = α|y| − u ≥ 0. Since (1/2π)Δh = ηdx − μ, (S5) for the two functions α|y| and u gives for D = D(0,R), R > 1+max|ξ|,

h(i) = PI_D[h](i) − ∫_{−R}^R g_D(i,s)η(s)ds + Σ_ξ m(ξ)g_D(i,ξ), g_D(i,s) = log(|R²−is|/(R|i−s|)).

By (3.1) and u ≥ v_*, PI_D[h](i) → 0 as R → ∞. Let 0 < κ < 1. For |s| ≤ R^κ, g_D(i,s) ≥ log R − log(1+|s|) ≥ (1−κ)log R − log 2. Moreover g_D(i,ξ) ≤ log(2R). Since h(i) ≥ 0 and all terms are non-negative,

((1−κ)log R − log 2)∫_{|s|≤R^κ}η ds ≤ N log(2R) + o(1).

Divide by log R and let R → ∞, then κ → 0. This gives ∫η ≤ N. ∎

(In fact ∫η = N. For one point of multiplicity N one finds u = α|Im(z²−L²)^{1/2}| − N log|(L+(L²−z²)^{1/2})/z|, L = N/α, and η = α/π for |x| < L, η = (α/π)(1−(1−L²/x²)^{1/2}) for |x| > L.)

### 3.2 The good points

Let h = α|y| − u ≥ 0 as in Step 5; it is harmonic in ℍ, h(z̄) = h(z). For a ∈ ℝ, D = D(a,r) and z ∈ D, z ∉ Ξ, (S5) gives

h(z) = PI_D[h](z) − ∫_{D∩ℝ}g_D(z,s)η(s)ds + ∫_D g_D(z,s)dμ(s), (3.4)

(1/2π)∫_0^{2π}h(a+re^{iθ})dθ = h(a) + ∫_0^r(∫_{a−t}^{a+t}η ds − μ((a−t,a+t)))dt/t if a ∉ Ξ. (3.5)

Let G = {x ∈ ℝ : there is t > 0 with ∫_{x−t}^{x+t}η ds > αt/π}.

**Lemma M2.**
- (a) *G is open, Ξ ⊂ ℝ∖A ⊂ G, and |G| ≤ 6πN/α.*
- (b) *If b ∈ ℝ∖G, then |b−ξ| ≥ π/(eα) > 1.15/α for all ξ ∈ Ξ.*
- (c) *If b ∈ ℝ∖G and |x−b| ≤ 1/(4α), then h(x+iy) ≤ ½α|y| + 2 for all y ∈ ℝ.*

*Proof.* (a) For fixed t the integral is a continuous function of x, so G is open. If x ∉ A, then η = α/π almost everywhere near x, and for small t the integral is 2αt/π > αt/π; so x ∈ G. Let K ⊂ G be compact. It is covered by finitely many intervals I_j = (x_j−t_j,x_j+t_j) with |I_j| = 2t_j < (2π/α)∫_{I_j}η. By Vitali's lemma there are disjoint ones among them whose triples cover K. So |K| ≤ 3Σ|I_j| ≤ (6π/α)∫η ≤ 6πN/α.

(b) Let b ∉ G. Then b ∈ A, so h(b) = 0, and ∫_{b−t}^{b+t}η ≤ αt/π for all t > 0. By (3.5)

0 ≤ (1/2π)∫_0^{2π}h(b+re^{iθ})dθ ≤ αr/π − ∫_0^r μ((b−t,b+t))dt/t for all r > 0. (3.6)

If d = |b−ξ| for some ξ ∈ Ξ, then for r = ed the last integral is at least log(r/d) = 1, so 1 ≤ αed/π.

(c) By (H2), the symmetry of h, and (3.6), h(b+ir) ≤ (π/2)(αr/π) = αr/2 for all r > 0. Let Y = α|y|. If Y ≥ 0.48, then (H1) gives h(x+iy) ≤ (1+1/(4Y))²Y/2 = Y/2 + 1/4 + 1/(32Y) ≤ Y/2+1. If Y < 0.48, then |x+iy−b| ≤ (1/16+0.48²)^{1/2}/α < 0.55/α. Let D = D(b,1.1/α). By (b) it contains no point of Ξ, so by (3.4), η ≥ 0 and (3.6), using that the Poisson kernel at points of D(b,0.55/α) is at most 3 times that of the centre, h(x+iy) ≤ PI_D[h](x+iy) ≤ 3·(1/2π)∫_0^{2π}h(b+(1.1/α)e^{iθ})dθ ≤ 3·1.1/π < 2. ∎

### 3.3 An entire function

**Lemma M3.** *There are an absolute constant γ_1 and an entire function W such that*
- (a) *W vanishes at every ξ ∈ Ξ at least to the order m(ξ);*
- (b) |W(z)| ≤ γ_1e^{2α|y|} *for all z ∈ ℂ;*
- (c) *for every b ∈ ℝ∖G there is b′ ∈ ℝ, |b′−b| ≤ 1/(8α), with |W(z)| ≥ γ_1^{−1}e^{α|y|} for |x−b′| ≤ 1/(16α).*

*Proof.* Let ρ_1 = ρ + α/π, so α/π ≤ ρ_1 ≤ 2α/π. Divide ℝ into consecutive intervals Q_k = [e_k,e_{k+1}], k ∈ ℤ, with ∫_{Q_k}ρ_1 = 1. Then π/(2α) ≤ |Q_k| ≤ π/α. Let s_k = ∫_{Q_k}sρ_1(s)ds be the centre of mass. Since ρ_1 ≤ 2α/π, the distance of s_k to the end points of Q_k is at least π/(4α). So

s_{k+1} − s_k ≥ π/(2α). (3.7)

Let d_k(z) = log|z−s_k| − ∫_{Q_k}log|z−s|ρ_1(s)ds.

*Far cells.* Let |z−s_k| ≥ 2π/α. For s ∈ Q_k put ζ = (s−s_k)/(z−s_k), |ζ| ≤ ½. Then log|z−s| − log|z−s_k| = log|1−ζ| = −Re ζ + O(|ζ|²), with the constant 1 in O(·), and ∫_{Q_k}ζρ_1ds = 0. So |d_k(z)| ≤ (π/α)²/|z−s_k|².

*Near cells.* Let |z−s_k| < 2π/α. By (3.7) there are at most 9 such k. Since log|z−s| ≥ log|x−s| and ρ_1 ≤ 2α/π, ∫_{Q_k}log|z−s|ρ_1ds ≥ ∫_{|s|<π/(4α)}log|s|(2α/π)ds = log(π/(4α)) − 1. So d_k(z) ≤ log(2π/α) − log(π/(4α)) + 1 = 1+log 8. If moreover |z−s_k| ≥ 1/(16α), then d_k(z) ≥ log(1/(16α)) − log(3π/α) = −log(48π).

By (3.7) the sum of (π/α)²/|z−s_k|² over the far cells is at most an absolute constant. So d = Σ_kd_k converges, on every bounded set uniformly after omitting finitely many terms, the omitted tail being harmonic there, and

d(z) ≤ C for all z; d(z) ≥ −C if |z−s_k| ≥ 1/(16α) for all k. (3.8)

The distribution Laplacian of u + α|y| + d is 2π(μ + ρ_1dx + Σ_k(δ_{s_k} − ρ_1 1_{Q_k}dx)) = 2π(μ+Σ_kδ_{s_k}). So this function is equal almost everywhere to a subharmonic function U with Riesz measure μ+Σ_kδ_{s_k}. Let W_1 be a Weierstrass product with exactly these zeros (with multiplicities). By (S4) U − log|W_1| is harmonic in ℂ, so it is the real part of an entire function g. For W = W_1e^g we get (a) and

|W(z)| = exp(u(z)+α|y|+d(z)) for almost every z ∈ ℂ. (3.9)

Since u ≤ α|y|, (3.8) gives (b) for almost every z, hence for every z by continuity.

(c) By (3.7) the interval (b−1/(8α),b+1/(8α)) contains at most one of the points s_k. If it contains none, let b′ = b; if it contains s_k ≥ b, let b′ = b−1/(8α); if it contains s_k < b, let b′ = b+1/(8α). Then |b′−s_k| ≥ 1/(8α) for all k. Let |x−b′| ≤ 1/(16α). Then |z−s_k| ≥ 1/(16α) for all k and |x−b| ≤ 1/(4α). By Lemma M2(c), u+α|y| = 2α|y|−h ≥ (3/2)α|y|−2. With (3.8) and (3.9) this gives (c) almost everywhere in the strip, hence everywhere by continuity. ∎

### 3.4 Switch functions

**Lemma M4.** *Let b ∈ ℝ∖G and let b′ be as in Lemma M3(c). There is an entire function S = S_b such that, with an absolute constant γ_2,*
- (a) *S vanishes at least to the order m(ξ) at every ξ ∈ Ξ with ξ > b, and S−1 vanishes at least to the order m(ξ) at every ξ ∈ Ξ with ξ < b;*
- (b) |S(z)| ≤ γ_2e^{2α|y|} *for all z ∈ ℂ;*
- (c) |S(x) − 1_{(−∞,b′)}(x)| ≤ γ_2/(1+α|x−b′|) *for x ∈ ℝ.*

*Proof.* Let Σ = {|x−b′| ≤ 1/(16α)}. By Lemma M3(c) W has no zeros in Σ. By Lemma M2(b) and |b′−b| ≤ 1/(8α), a point ξ ∈ Ξ lies to the left (right) of Σ if ξ < b (ξ > b). For |c−b′| ≤ 1/(16α) and Re z ≠ c let

Φ_c(z) = (1/2πi)∫_{c+iℝ}dζ/(W(ζ)(ζ−z)) = (1/2π)∫_ℝ dt/(W(c+it)(c+it−z)).

By Lemma M3(c) the integral converges absolutely, Φ_c is analytic off the line, and

|Φ_c(z)| ≤ (γ_1/2π)∫e^{−α|t|}dt/|Re z−c| = γ_1/(πα|Re z−c|). (3.10)

Let c_1 < c_2 be two such numbers. By Cauchy's theorem in the strip c_1 < Re ζ < c_2, in which 1/W is analytic and O(e^{−α|Im ζ|}), Φ_{c_1}(z) = Φ_{c_2}(z) if Re z ∉ [c_1,c_2], and Φ_{c_2}(z) − Φ_{c_1}(z) = 1/W(z) if c_1 < Re z < c_2. Define

S(z) = 1 − W(z)Φ_c(z) if Re z < c, S(z) = −W(z)Φ_c(z) if Re z > c.

This does not depend on c: for c_1 < Re z < c_2, 1 − WΦ_{c_2} = 1 − W(Φ_{c_1}+1/W) = −WΦ_{c_1}. For every z there is an admissible c ≠ Re z, so S is entire. (a) is clear from the definition and Lemma M3(a). For (b) choose c ∈ {b′−1/(16α),b′+1/(16α)} with |Re z−c| ≥ 1/(16α); then |S(z)| ≤ 1+γ_1e^{2α|y|}·16γ_1/π. For (c) take c = b′: |S(x)−1_{(−∞,b′)}(x)| = |W(x)Φ_{b′}(x)| ≤ γ_1²/(πα|x−b′|) for x ≠ b′; for α|x−b′| ≤ 1 use (b). ∎

### 3.5 End of the proof of Theorem 6

Let ε > 0 and α = ε/2.

**The groups.** Since |G| < ∞, the components of G are bounded open intervals; their end points are not in G. Let G_1 < … < G_r be the components that meet Ξ, and Ξ_i = Ξ ∩ G_i. By Ξ ⊂ G this is a partition of Ξ, max Ξ_i < min Ξ_{i+1}, and Σ_i diam Ξ_i ≤ |G| ≤ 6πN/α = 12πN/ε. This is (a).

**The multipliers.** Let b_0 = inf G_1 and b_i = sup G_i, 1 ≤ i ≤ r. These points are not in G. G_i contains a point of Ξ, whose distance to b_i and to inf G_i ≥ b_{i−1} is at least 1.15/α by Lemma M2(b). So b_i − b_{i−1} ≥ 2.3/α and b_i′ − b_{i−1}′ ≥ 2/α. Let S_i = S_{b_i} and F_i = S_i − S_{i−1}, 1 ≤ i ≤ r. Let ξ ∈ Ξ_j. Then ξ < b_i if j ≤ i and ξ > b_i if j > i. By Lemma M4(a), for all i, j

F_i − δ_{ij} vanishes at every ξ ∈ Ξ_j at least to the order m(ξ). (3.11)

By Lemma M4(c), |F_i(x)| ≤ 1_{[b_{i−1}′,b_i′)}(x) + γ_2/(1+α|x−b_{i−1}′|) + γ_2/(1+α|x−b_i′|). Since the points αb_i′ have mutual distances at least 2,

Σ_{i=1}^r|F_i(x)|² ≤ 3 + 6γ_2²Σ_{i=0}^r(1+α|x−b_i′|)^{−2} ≤ γ_3 for all x ∈ ℝ, γ_3 absolute. (3.12)

F_i is entire, |F_i(z)| ≤ 2γ_2e^{2α|y|} = 2γ_2e^{ε|y|}, and F_i ∈ L²(ℝ). By the Paley–Wiener theorem (W. Rudin, *Real and Complex Analysis*, Theorem 19.3) there is φ_i ∈ L²(ℝ), φ_i = 0 off [−ε,ε], with F_i(z) = ∫φ_i(t)e^{−izt}dt.

**The components.** *For v ∈ H(Ξ), v_i(x) = (φ_i*v)(x) = ∫_{−ε}^εφ_i(t)v(x−t)dt.* It is enough to check this for v(x) = x^re^{iξx}, ξ ∈ Ξ_j, 0 ≤ r < m(ξ). We have ∫φ_i(t)e^{iζ(x−t)}dt = e^{iζx}F_i(ζ). Apply (−i d/dζ)^r at ζ = ξ. The left side becomes (φ_i*v)(x). By (3.11) the right side becomes δ_{ij}x^re^{iξx}.

**(b), first inequality.** Let J be a Borel set. (J^ε is the union of the open set J+(−ε,ε) and a set of end points of its components, which is countable; so J^ε is a Borel set.) Let g = v·1_{J^ε}; we may assume g ∈ L²(ℝ). For x ∈ J only the values of v on J^ε enter φ_i*v(x), so v_i = φ_i*g on J. By Plancherel's theorem and (3.12)

Σ_i∫_J|v_i|² ≤ Σ_i‖φ_i*g‖_2² = (1/2π)∫Σ_i|F_i|²|ĝ|² ≤ γ_3∫_{J^ε}|v|².

**Second inequality.** Let g_i = v_i·1_{J^ε}; we may assume g_i ∈ L²(ℝ). By the formula for the components, applied to v_i ∈ H(Ξ), φ_i*v_i = v_i. So v = Σ_iφ_i*g_i on J, and by the Cauchy–Schwarz inequality

∫_J|v|² ≤ (1/2π)∫|Σ_iF_iĝ_i|² ≤ (1/2π)∫(Σ_i|F_i|²)(Σ_i|ĝ_i|²) ≤ γ_3Σ_i∫_{J^ε}|v_i|².

This proves Theorem 6 with C_6 = max(12π,γ_3), for every ε > 0. ∎

## 4. A local Bessel system

Let I_1 = [−½,3/2].

**Lemma M5.** *There is an absolute constant γ_4 with the following property. Let Λ be a multiset of n ≥ 1 real numbers contained in an interval of length ℓ ≥ 0, and T = max(n,ℓ). There is a finite set Ψ of linear functionals on H(Λ) with*

Σ_{ψ∈Ψ}|ψ(f)|² ≤ γ_4T∫_{I_1}|f|²dx and sup_I|f| ≤ 4 max_{ψ∈Ψ}|ψ(f)| for all f ∈ H(Λ).

*Proof.* (This is Section 5 of [A] on a smaller scale.) Multiplication by e^{−icx}, c the centre of the interval, maps H(Λ) onto H(Λ−c) and does not change |f| on ℝ. So let |λ| ≤ T/2 for λ ∈ Λ.

*Interpolation.* Let h = 1/(8T), x_1 ∈ ℝ, |z−x_1| ≤ 1/8. There are q_0,…,q_{n−1}, depending only on z−x_1 and Λ, with f(z) = Σ_jq_jf(x_1+jh) for all f ∈ H(Λ) and Σ|q_j| ≤ e^{6T}. This is Lemma L6 of [A] for the multiset Λ/4, for K = T/n, and for the function f(x/4). For completeness: let w_λ = e^{iλh}, so |w_λ−1| ≤ |λh| ≤ 1/16; let E(ζ) = exp(((z−x_1)/h)Log ζ) and χ(ζ) = Π_λ(ζ−w_λ)^{m(λ)}. The polynomial Q(w) = Σ_{j<n}q_jw^j = (1/2πi)∮_{|ζ−1|=3/4}(E(ζ)/χ(ζ))(χ(ζ)−χ(w))/(ζ−w)dζ interpolates E at the points w_λ with multiplicities m(λ), and E(e^{iζ′h}) = e^{iζ′(z−x_1)}; differentiating Σ_jq_je^{iζ′(x_1+jh)} − e^{iζ′z} at ζ′ = λ we get the formula for x^re^{iλx}, r < m(λ). On |ζ−1| = 3/4, |E| ≤ 4^T (since |z−x_1|/h ≤ T and |Log ζ| ≤ log 4) and |χ| ≥ 2^{−n}; for |w| = 2, |χ(w)| ≤ 3^n and |ζ−w| ≥ ¼. So |Q| ≤ (3/4)4^T·2·6^n·4 on |w| = 2, and Σ|q_j| ≤ 12·6^n4^T ≤ e^{6T}.

*Growth.* For −¼ ≤ x_1 ≤ 5/4 and |t| < 1/8,

∫_{x_1−1/8}^{x_1+1/8}|f(x+it)|²dx ≤ e^{128T|t|}∫_{I_1}|f|²dx. (4.1)

Let F(z) = f(z+·) ∈ L²[−1/8,1/8] and M² = ∫_{I_1}|f|² > 0. For real x ∈ [x_1−1/8,x_1+1/8], ‖F(x)‖ ≤ M. The nodes x_1+jh lie in [x_1,x_1+1/8]. Applying the interpolation formula to f(·+s), |s| ≤ 1/8 (the q_j do not depend on s), we get ‖F(z)‖ ≤ e^{6T}M for |z−x_1| ≤ 1/8. The function log(‖F(z)‖/M) is subharmonic, ≤ 0 on the real diameter of D(x_1,1/8) and ≤ 6T on the disc. Comparing it in the upper half-disc with 6T times the harmonic measure of the half-circle, which at x_1+it is (4/π)arctan(8t) ≤ 32t/π, we get log(‖F(x_1+it)‖/M) ≤ 192Tt/π ≤ 64Tt; similarly for t < 0.

*The functionals.* Let r_0 = 1/(64T) ≤ 1/64 and 𝒫 = {jr_0/2 : j ∈ ℤ, 0 ≤ jr_0/2 ≤ 1+r_0/2}, and ψ_{p,k}(f) = (r_0/2)^kf^{(k)}(p)/k! for p ∈ 𝒫, k ≥ 0. By orthogonality of the powers of z−p in the disc D(p,r_0) and (k+1)4^{−k} ≤ 1,

Σ_{k≥0}|ψ_{p,k}(f)|² ≤ (πr_0²)^{−1}∫_{D(p,r_0)}|f|²dA.

The discs lie in {−¼ ≤ x ≤ 5/4, |y| < r_0}, and every point is in at most 4 of them, because 𝒫 has spacing r_0/2. By (4.1), for x_1 = −1/8, 1/8, …, 9/8, ∫_{−1/4}^{5/4}|f(x+it)|²dx ≤ 6e²M² for |t| ≤ r_0. So Σ_{p,k}|ψ_{p,k}(f)|² ≤ (πr_0²)^{−1}·4·2r_0·6e²M² = (3072e²/π)TM².

For x ∈ I choose p ∈ 𝒫 with |x−p| ≤ r_0/4. By Taylor's formula |f(x)| ≤ Σ_k2^{−k}|ψ_{p,k}(f)|. Since H(Λ) has finite dimension, there is C_Λ with |f(z)| ≤ C_Λ sup_I|f| for −1 ≤ x ≤ 2, |y| ≤ 1, so |ψ_{p,k}(f)| ≤ 2^{−k}C_Λ sup_I|f| by Cauchy's estimate on |z−p| = r_0. Choose R = R(Λ) so large that Σ_{k>R}4^{−k}C_Λ ≤ ½. Then sup_I|f| ≤ 2 max_pΣ_{k≤R}2^{−k}|ψ_{p,k}(f)| ≤ 4 max_{p,k≤R}|ψ_{p,k}(f)|. Take Ψ = {ψ_{p,k} : p ∈ 𝒫, 0 ≤ k ≤ R}. (The number of functionals depends on Λ; the constants do not.) ∎

**Consequence of Theorem 1 of [A].** *Let ℋ be a Hilbert space of dimension N and (ψ) a finite family of linear functionals with Σ_ψ|ψ(v)|² ≤ B_0|v|² for all v ∈ ℋ. Then ℋ has an orthonormal basis (v_j) with |ψ(v_j)| ≤ γ_5(B_0/N)^{1/2} for all j and ψ, γ_5 absolute.* (Write ψ(v) = B_0^{1/2}⟨v,a_ψ⟩. The a_ψ satisfy (ii) of Theorem 1 with B = 1, hence also |a_ψ| ≤ 1.) (4.2)

## 5. Theorem 5

Apply Theorem 6 with ε = ¼. Let n_i = #Ξ_i, T_i = max(n_i,diam Ξ_i). By (a)

Σ_iT_i ≤ Σ_i(n_i+diam Ξ_i) ≤ (1+4C_6)N. (5.1)

Let ⟨v,u⟩_* = Σ_{i=1}^r∫_{I_1}v_iū_idx, I_1 = [−½,3/2]. This is an inner product on H(Ξ), since restriction to I_1 is injective on each H(Ξ_i). We have I^{1/4} ⊂ I_1 and I_1^{1/4} ⊂ 3I. Theorem 6(b) for J = I and for J = I_1 gives

∫_I|v|² ≤ C_6Σ_i∫_{I_1}|v_i|² = C_6⟨v,v⟩_* and ⟨v,v⟩_* = Σ_i∫_{I_1}|v_i|² ≤ C_6∫_{3I}|v|².

*Bases in the groups.* Let Ψ_i be the set of functionals of Lemma M5 for Λ = Ξ_i, ℓ = diam Ξ_i, T = T_i. By (4.2) for ℋ = H(Ξ_i) with the inner product of L²(I_1), N replaced by n_i and B_0 = γ_4T_i, there is an orthonormal basis (f_{i,j})_{1≤j≤n_i} of H(Ξ_i) in L²(I_1) with |ψ(f_{i,j})| ≤ γ_5(γ_4T_i/n_i)^{1/2} for ψ ∈ Ψ_i, so

sup_I|f_{i,j}|² ≤ 16γ_5²γ_4T_i/n_i.

*Absorption.* Different groups are orthogonal for ⟨·,·⟩_*. So the N functions f_{i,j} together form an orthonormal basis of (H(Ξ),⟨·,·⟩_*), and by (5.1)

(1/N)Σ_{i,j}sup_I|f_{i,j}|² ≤ (16γ_5²γ_4/N)Σ_iT_i ≤ 16γ_5²γ_4(1+4C_6) =: A².

By Theorem 2 of [A], for the set X = I and the inner product ⟨·,·⟩_* (restriction to I is injective on H(Ξ)), there is an orthonormal basis u_1,…,u_N of (H(Ξ),⟨·,·⟩_*) with sup_I|u_j| ≤ 8A. All constants are absolute. ∎

The form of ⟨·,·⟩_* and of the partition is the one claimed in the second part of Theorem 5.

## 6. Theorem 7 and Corollary 8

*Proof of Theorem 7.* **Merging.** Overlapping intervals can be replaced by their union, and intervals can be shrunk to the convex hull of the points of Ξ which they contain. So let Q_1 < … < Q_k be disjoint closed intervals whose end points belong to Ξ, Ξ ⊂ ∪Q_j, Σ|Q_j| ≤ KN (with a possibly smaller k). Let Ξ = Ξ_1 ∪ … ∪ Ξ_r be the partition of Theorem 6 for ε = ¼. Call the gap between Q_j and Q_{j+1} uncut if max Q_j and min Q_{j+1} belong to the same group Ξ_i; then the gap is contained in the convex hull of Ξ_i. The uncut gaps are disjoint, so their total length is at most Σ_idiam Ξ_i ≤ 4C_6N. If a group Ξ_i contains points on both sides of a gap, then it contains the two neighbouring points of Ξ at this gap, because the groups are consecutive; so the gap is uncut. Join the intervals Q_j along the uncut gaps. This gives a partition of Ξ into sets Λ_1 < … < Λ_{k′}, k′ ≤ k, such that every Λ_l is a union of groups Ξ_i, and

Σ_l diam Λ_l ≤ KN + 4C_6N. (6.1)

For v ∈ H(Ξ) let v_{(l)} be the component of v in H(Λ_l); it is the sum of the v_i with Ξ_i ⊂ Λ_l. Use Theorem 6(b) twice, the second inequality for v_{(l)} and then the first one for v; since I_1^{1/2} = [−1,2] = 3I,

Σ_l∫_{I_1}|v_{(l)}|² ≤ C_6Σ_i∫_{I_1^{1/4}}|v_i|² ≤ C_6²∫_{3I}|v|². (6.2)

**The basis.** Let n_l = #Λ_l and T_l = max(n_l,diam Λ_l). By (6.1), Σ_lT_l ≤ (1+K+4C_6)N. Let Ψ_l be the set of functionals of Lemma M5 for Λ_l. On ℋ = H(Ξ) with the inner product of L²(3I) consider the functionals v ↦ T_l^{−1/2}ψ(v_{(l)}), ψ ∈ Ψ_l, 1 ≤ l ≤ k′. By Lemma M5 and (6.2)

Σ_lΣ_{ψ∈Ψ_l}T_l^{−1}|ψ(v_{(l)})|² ≤ γ_4Σ_l∫_{I_1}|v_{(l)}|² ≤ γ_4C_6²∫_{3I}|v|².

By (4.2) with B_0 = γ_4C_6² there is an orthonormal basis u_1,…,u_N of H(Ξ) in L²(3I) with |ψ((u_j)_{(l)})| ≤ C(T_l/N)^{1/2} for all j, l and ψ ∈ Ψ_l. By Lemma M5, sup_I|(u_j)_{(l)}| ≤ 4C(T_l/N)^{1/2}. Since u_j = Σ_l(u_j)_{(l)}, the Cauchy–Schwarz inequality gives

sup_I|u_j| ≤ 4CΣ_{l≤k′}(T_l/N)^{1/2} ≤ 4C(k′Σ_lT_l/N)^{1/2} ≤ C′(1+K)^{1/2}k^{1/2}.

This is Theorem 7, even with k^{1/2} in the place of k. ∎

*Proof of Corollary 8.* For D ≠ 0 the space is H(Ξ), where Ξ consists of 0 with multiplicity n and D with multiplicity m. Ξ is contained in the union of the two intervals {0} and {D} of total length 0 ≤ N. (If one prefers non-degenerate intervals, take two intervals of length ½.) Theorem 7 with k = 2, K = 1 gives C_8 = 2C_7(1). ∎

## 7. Numerical checks (folder `code_blind_B/`)

They are sanity checks; no proof depends on them.

- `check_groups.py`: Section 3 step by step. The extremal function is computed from its obstacle problem (−u|_ℝ = w ≥ 0, |D|w ≥ πμ − α, minimal) on a grid; then G, the zeros s_k, W, the contour integrals S_b and the multipliers F_i. 18 sets Ξ with N ≤ 208: one cluster, two clusters at several distances, a cluster of multiplicity 40 near a single point, equally spaced points, points ±2^j with multiplicities c2^j (the example of Section 2), random points of several densities, random clusters with heavy-tailed multiplicities. Results: ∫η/N between 0.97 and 1 (the rest is outside the grid); |G|α/N ≤ 5.6 (proved 6π); h(b+it)/(αt/2) ≤ 0.57 at the tested points b ∉ G (proved 1); α·dist(b,Ξ) ≥ 1.45 (proved 1.15); |S_b| ≤ 1.2; (1+α|x−b′|)|S_b(x)−1_{x<b′}| ≤ 1.1; Σ_i|F_i|² ≤ 1.7. The formula for S_b gives the values 0 and 1 on Ξ up to 10^{−9}.
- `check_split.py`: Theorem 6(b) directly, J = [0,1], ε = ¼ and ε = 1, N ≤ 15, Gram matrices in closed form with 60 digits. For the groups of Section 3 the best constants in both inequalities are ≤ 1.0001 in all 22 cases. For the partition into single points the constant can be large (278 in one case).
- `check_theorem5.py`: Theorem 5 end to end for 11 sets with N ≤ 192 and up to 20 groups (clusters with heavy-tailed multiplicities, random points): Σ_iT_i/N ≤ 40, mean of sup_I|f|² ≤ 0.7, final sup_I|u_j| ≤ 1.1. In these examples the recursively computed bases of the groups are already bounded, so the absorption step has nothing to do.

## 8. Literature

I searched only after the complete proofs were on file (23:41 PT on 21 December 2026).

- I found no published source for Theorem 5 or Theorem 6.
- Dividing frequencies into groups of close points and controlling the groups by L²-norms on an interval is classical in control theory: S. Avdonin, W. Moran, *Ingham-type inequalities and Riesz bases of divided differences*, Int. J. Appl. Math. Comput. Sci. 11 (2001), 803–820; C. Baiocchi, V. Komornik, P. Loreti, *Ingham–Beurling type theorems with weakened gap conditions*, Acta Math. Hungar. 97 (2002), 55–95. There the number of points in a group is bounded, or the constants depend on the frequency set. Theorem 6 is uniform over all finite sets and multiplicities.
- The function u of Lemma M1 belongs to the circle of ideas of extremal subharmonic functions, partial balayage and comb functions; compare A. Eremenko, P. Yuditskii, *Comb functions*, Contemp. Math. 578 (2012), 99–118. I found no statement there that could be quoted in place of Lemmas M1–M4. The proofs above are self-contained apart from (S1)–(S6) and the Paley–Wiener theorem.
- No preprint of 2026 was used or opened for this part.

## 9. Comments on the statements

1. No correction is needed. Theorem 6 holds for all ε > 0, not only for ε ≤ 1.
2. In Theorem 5 only the bound sup_I|f|² ≤ C max(1,diam/#) in the single groups is needed, not the logarithmic form of C_1(B) or C_3(K).
3. In Theorem 7 one can take C_7(K) = C(1+K)^{1/2}, and the factor k can be replaced by k^{1/2}.
4. The proof of Theorem 5 uses that different groups are orthogonal for ⟨·,·⟩_*. It gives nothing for inner products ∫vūw dx with a weight; this agrees with the section "What is not claimed".
