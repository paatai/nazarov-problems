# Constructor J (tenth pass) — reflectionless-products (N060): the statement (NS) is false

Curated by Paata Ivanisvili

Tenth pass, 2026-12-11. Version 2. Everything in this file is UNAUDITED. Tags: **[proved]** (complete proof here, from the
listed inputs), **[conditional on X]**, **[numerical]** (evidence only), **[failed]**, **[open]**. Constants are not tracked
(owner directive). Notation as in NOTE §2.1 and the paper (version 7): k(t) = sign(t)|t|^{−β}, k(0) = 0, β ∈ (0,1); Lip_0 =
Lipschitz functions with compact support; ℓ_ν, restricted growth and "k-reflectionless" as in paper §2.1; S = supp ν;
A = set of atoms; A′ = Ā∖A; A″ = set of points that are limits of atoms of ν from the left and from the right;
d(z) = dist(z, ℤ); |·| = Lebesgue measure m_1.

(NS) (paper, §Problems): *if ν is k-reflectionless, then ν(A″) = 0.*

## 0. Summary

The target was Lemma C_unif (uniform bounds for periodic multiscale configurations, to be fed into Theorem I.4). **Lemma
C_unif is not proved here.** Its purpose — a k-reflectionless measure that charges A″ — is reached directly, by a different
route that needs no uniform bounds, no limit of a multiscale scheme, no Theorem I.4 and no weak-limit lemma.

**Theorem J.1 [proved; inputs: paper Lemma periodic (i)–(iv) and Lemma local (b) only, for (a)–(c); (d) also uses
Theorem IP\* (two-pass)].**
Let C ⊂ ℝ be closed, nowhere dense and 1-periodic (C + 1 = C), with θ := |C ∩ [0,1)| > 0 (e.g. C = K + ℤ for a
Smith–Volterra–Cantor set K ⊂ [0,1] with 0, 1 ∈ K and |K| = θ). Call the components of ℝ∖C the *s-holes*. Then there is a
1-periodic k-reflectionless measure ν with ν([x,x+1)) = 1 for all x, such that

* (a) the atoms of ν are in bijection I ↦ q_I with the s-holes, ν({q_I}) = |I|, q_{I+1} = q_I + 1, and I < I′ ⇒ q_I < q_{I′};
* (b) the non-atomic part ν^c of ν has mass θ in every interval [x, x+1), and ν^c(ℝ∖A″) = 0;
* (c) consequently ν(A″ ∩ [x,x+1)) ≥ θ > 0 for every x (with equality, by IP\*): **(NS) is false**;
* (d) supp ν has empty interior; so ν is not of the form Σ_{a∈A}ν({a})δ_a + ρ·1_{int supp ν}dt;
* (e) ν = Q_#m_1, where Q is the minimiser, unique up to additive constants and null sets, of the periodic interaction
  energy E(Q) = ½∫₀¹∫₀¹ Ṽ(Q(s′) − Q(s)) ds′ ds over the convex class 𝒦_C of non-decreasing Q with Q(s+1) = Q(s) + 1 that are
  constant on every s-hole; Ṽ is the 1-periodic potential with Ṽ′ = −Φ_1 (§2).

By Theorem A of the paper, for every d ≥ 2 and s ∈ (d−1, d) with β = s − d + 1, μ = m_{d−1}⊗ν is reflectionless for the
s-Riesz transform; μ charges ℝ^{d−1}×A″, and every hyperplane ℝ^{d−1}×{p}, p ∈ A″, is a limit from both sides of
hyperplanes that carry positive multiples of their surface measure. So (NS) fails in its product form too. This is exactly
the scenario that the paper says no result excludes ("a closed nowhere dense set, possibly of positive length, that carries a
part of ν without atoms, with isolated atoms in its complementary intervals that accumulate at each of its points from both
sides").

Mechanism, in one paragraph. Parametrise a 1-periodic measure of mass 1 per period by its quantile function Q (ν = Q_#m_1).
The interaction energy is a convex functional of Q, because the periodic pair potential Ṽ is convex on [0,1] (this is
Φ_1′ < 0). Requiring Q to be constant on a prescribed periodic family of intervals (s-holes) is a closed convex constraint
which forces an atom of weight |I| for each s-hole I; a minimiser exists by Helly's theorem. Its first variation along
displacements (id + εφ)∘Q vanishes, and a periodisation identity (Lemma J.B, no (H1) needed) shows that this is exactly the
reflectionless condition. A splitting argument shows that the minimiser has no atoms other than the planned ones: an
unplanned atom can be split, pushing the mass just to its right along; the split gains ≍ δ^{1−β}, while the push costs
o(δ^{1−β}) because ν of a punctured δ-neighbourhood tends to 0. If C is nowhere dense of positive measure, the planned
atoms accumulate from both sides at Q(s) for almost every s ∈ C, and the mass θ carried by C becomes a non-atomic part of ν
on A″.

Further results.

* **Theorem J.2 [proved; inputs: §§2–6 and the two-pass results IP\*, T\*(iii), AC\*, FE].** For n ≥ 1 and m_1, …, m_n, c_1, …, c_n > 0 with
  Σ(m_i + c_i) = 1 there is a 1-periodic k-reflectionless ν whose support in a period is [a_1,b_1] ∪ {p_1} ∪ … ∪ [a_n,b_n] ∪ {p_n}
  (a_1 < b_1 < p_1 < a_2 < … < p_n < a_1 + 1), with ν({p_i}) = c_i, ν([a_i,b_i]) = m_i, and ν = ρ dt on (a_i,b_i) with ρ
  continuous and positive; ν satisfies (H1) (Proposition FE, as A′ = ∅). For n = 1 it can be taken even: these are
  measures of the form in Lemma slabatom (without the boundedness of ρ, which is not needed). So **periodic mixed
  reflectionless measures exist**, also under (H1) (the remaining question in Problem mixed, and the existence question
  after Lemma slabatom, for the slab half-widths l that occur).
* **Theorem J.3 [proved; inputs: paper Corollary periodic and Lemma periodic].** Remark rem:global(b) holds: for every
  n ≥ 1, P > 0 and c_0, …, c_{n−1} > 0, the P-periodic discrete measures Σ_r c_r Σ_m δ_{q_r + mP} with
  q_0 < … < q_{n−1} < q_0 + P that are k-reflectionless form exactly one orbit of translations. Hence the local description of
  Theorem D(ii) holds globally.
* **Remark J.4 [proved, same inputs as J.1].** If |C| = 0 (C uncountable), the same construction gives 1-periodic purely
  atomic k-reflectionless measures with infinitely many atoms per period whose set A″ is uncountable (and ν(A″) = 0).
* **Proposition J.5 [proved].** For a Cantor scheme C_L ↓ C, the finite-level minimisers (the measures of J.2) converge to
  the measure of J.1. If their continuous densities are bounded by M uniformly in L (the density half of Lemma C_unif, in
  the mass-prescribed setting), then ν^c ≤ M·m_1 in J.1.
* **Proposition J.6 [proved].** The punctured energy per period, ℰ = ∬ 1[d(t−τ) > 0] d(t−τ)^{−β} over one period, is lower
  semicontinuous along this convergence, and ℰ < ∞ implies (H1). So if the finite-level energies are bounded uniformly in
  L, the measure of J.1 satisfies (H1), and (NS) fails also under (H1).
* **Numerics [numerical].** For β ∈ {0.3, 0.5, 0.8}, θ = ½ and levels L ≤ 6 (L ≤ 7, i.e. 704 point masses, for β = ½), the finite-level
  minimisers have maximal density ≈ 0.93–0.98 independent of L, and support length ≈ 0.54, 0.57, 0.61 respectively, stable
  in L. This is evidence that ν^c in J.1 is absolutely continuous with bounded density, on a nowhere dense S of positive
  length. The punctured energies per period also stabilise (β = ½: 1.75 → 2.08 over L = 1, …, 6, with geometrically
  shrinking increments; β = 0.8: 2.83 → 4.13, more slowly), evidence that the measure of J.1 satisfies (H1) (by J.6).

Not reached / open: Lemma C_unif itself (now unnecessary for (NS)); whether ν^c in J.1 is absolutely continuous or singular
(i.e. whether the singular part of a k-reflectionless measure can fail to be purely atomic; the numerics point to
absolutely continuous); whether the measures of J.1 satisfy (H1) near A′ (a failure would refute (H1-loc)); uniqueness of ν
among the k-reflectionless measures Q_#m_1, Q ∈ 𝒦_C, that have exactly the planned atoms (without that restriction,
uniqueness fails: §10, O3). See §10 for the smallest missing lemmas.

## 1. Cited results (exact hypotheses)

From the paper (version 7):

* **Lemma periodic** (P = 1). (i) Φ_1(y) = lim_n Σ_{|m|≤n} k(y+m) exists for all y, vanishes on ℤ, and for y ≡ y_0 ∈ (0,1),
  Φ_1(y) = Σ_{n≥0}[(y_0+n)^{−β} − (1−y_0+n)^{−β}], the n-th term bounded by β n^{−1−β} for n ≥ 1.
  (ii) Φ_1 is 1-periodic and odd. (iii) Φ_1 is real-analytic on ℝ∖ℤ with Φ_1′ < 0 there. (iv) Φ_1 − k − k(·−1) is bounded on
  (0,1).
* **Lemma local (b).** If ν is locally finite with restricted growth, g ∈ Lip_0, ∫g dν = 0, and J is a bounded open set with
  dist(supp g, ℝ∖J) > 0, then k(gν) is ν-integrable on ℝ∖J and
  ℓ_ν(g) = ½∬_{J×J} k(t−τ)[g(τ) − g(t)] dν(t)dν(τ) + ∫_{ℝ∖J} k(gν) dν, the double integral converging absolutely.
* **Theorem IP\*** (two-pass; no (H1)). Every atom of a k-reflectionless ν ≠ 0 is an isolated point of S.
* **Theorem T\*(iii)** (two-pass; no (H1)). If ν is k-reflectionless and not a single atom, every bounded component (a,b) of
  ℝ∖S has ν({a}) > 0 or ν({b}) > 0.
* **Corollary AC\*** (two-pass; no (H1)). If J ⊂ S is an open interval, then J contains no atom and ν|_J = ρ dt with ρ
  continuous and positive on J.
* **Corollary periodic** (P > 0). For q_0 < … < q_{n−1} < q_0 + P and c_σ > 0, Σ_σ c_σ Σ_m δ_{q_σ+mP} is k-reflectionless iff
  E(q_0) = … = E(q_{n−1}), where E(q) = Σ_σ c_σ Φ_P(q − q_σ); and Φ_P(y) = P^{−β}Φ_1(y/P).
* **Proposition FE** (two-pass section; no (H1)). If ν is k-reflectionless, then ∬_{K×K}|k(t−τ)| dν dν < ∞ for every
  compact K ⊂ ℝ∖A′; in particular ν satisfies (H1) if every bounded set contains only finitely many atoms.
* **Theorem A.** μ = m_{d−1}⊗ν is reflectionless for the s-Riesz transform iff ν is k-reflectionless.

## 2. The periodic potential

Let V(z) = −|z|^{1−β}/(1−β), so V′ = −k on ℝ∖{0}, and for m ≥ 1 let h_m(z) = V(z+m) + V(z−m) − 2V(m). Put
Ṽ(z) = V(z) + Σ_{m≥1} h_m(z).

**Lemma J.A [proved].**
(a) The series converges locally uniformly on ℝ; Ṽ is continuous, even and 1-periodic.
(b) Ṽ is C¹ on ℝ∖ℤ with Ṽ′ = −Φ_1 there, and Ṽ is strictly convex on [0,1].
(c) |Ṽ′(z)| ≤ C_0 d(z)^{−β} for z ∉ ℤ.
(d) Ṽ(δ) − Ṽ(0) ≤ −δ^{1−β}/(1−β) + C_1 δ for 0 < δ ≤ ½.
(e) |Ṽ(a) − Ṽ(b)| ≤ C_H |a − b|^{1−β} for all a, b ∈ ℝ.

*Proof.* (a) Fix M ≥ 1. For |y| ≤ M and m ≥ M + 1, h_m′(y) = (m−y)^{−β} − (m+y)^{−β}, so |h_m′(y)| ≤ 2βM(m−M)^{−1−β} by the
mean value theorem, and |h_m(z)| ≤ 2βM²(m−M)^{−1−β} for |z| ≤ M since h_m(0) = 0. These bounds are summable, and the finitely
many terms with m ≤ M are continuous. So the series converges uniformly on [−M, M] and Ṽ is continuous. V and every h_m
are even, so Ṽ is even.
(b) On a compact interval L ⊂ ℝ∖ℤ, |z| ≤ M, the derivatives of the terms with m ≥ M+1 converge uniformly by the bound above,
and the finitely many other terms are C¹ on L because z ± m ≠ 0. Hence Ṽ ∈ C¹(L) and
Ṽ′(z) = −[k(z) + Σ_{m≥1}(k(z+m) + k(z−m))] = −lim_n Σ_{|m|≤n} k(z+m) = −Φ_1(z) by Lemma periodic (i). The function
D(z) = Ṽ(z+1) − Ṽ(z) is continuous on ℝ, and on ℝ∖ℤ it is C¹ with D′ = −Φ_1(·+1) + Φ_1 = 0 (Lemma periodic (ii)); so D is
constant on ℝ, and D(−½) = Ṽ(½) − Ṽ(−½) = 0 by evenness. So Ṽ is 1-periodic. On (0,1), Ṽ′ = −Φ_1 is strictly increasing
by Lemma periodic (iii), so Ṽ is strictly convex on (0,1); by continuity Ṽ is convex on [0,1], and if a chord inequality were
an equality for some a < b in [0,1] then Ṽ would be affine on [a,b], contradicting strict convexity on (a,b).
(c) By Lemma periodic (iv), |Φ_1(z)| ≤ z^{−β} + (1−z)^{−β} + C_2 ≤ (2 + C_2) d(z)^{−β} for z ∈ (0,1) (d(z) ≤ ½), and Φ_1 is
1-periodic.
(d) G = Ṽ − V = Σ_{m≥1} h_m is C¹ on [−½, ½]: h_1 is C¹ there since z ± 1 ≠ 0, and Σ_{m≥2} sup_{|y|≤1/2}|h_m′(y)| ≤
Σ_{m≥2} β(m − ½)^{−1−β} < ∞. With C_1 = sup_{[0,1/2]}|G′|, Ṽ(δ) − Ṽ(0) = V(δ) + G(δ) − G(0) ≤ −δ^{1−β}/(1−β) + C_1δ.
(e) Let a < b, h = b − a ≤ ½. If [a, b] contains no integer, it lies in some [j, j+1], and by (c)
|Ṽ(b) − Ṽ(a)| ≤ C_0∫_a^b [(z−j)^{−β} + (j+1−z)^{−β}] dz ≤ 2C_0 h^{1−β}/(1−β); otherwise split [a, b] at the integer it
contains. If h > ½, use |Ṽ(b) − Ṽ(a)| ≤ 2 max|Ṽ| ≤ 2^{2−β} max|Ṽ| h^{1−β}. ∎

## 3. The periodisation identity

For g ∈ Lip_0 put φ_g(t) = Σ_{m∈ℤ} g(t+m) (locally a finite sum); φ_g is 1-periodic and Lipschitz, with constant L_g say.
For a 1-periodic Lipschitz φ with constant L, |φ(t) − φ(τ)| ≤ L d(t−τ) (apply the Lipschitz bound to t and τ + j for the
best j ∈ ℤ).

**Lemma J.B (periodisation) [proved; inputs: Lemma local (b), Lemma periodic (i),(iv)].** Let ν be a 1-periodic locally
finite Borel measure (hence of restricted growth), a ∈ ℝ with ν({a}) = 0, and ν_0 = ν|_{[a,a+1)}. For every g ∈ Lip_0 with
∫ g dν = 0,
  ℓ_ν(g) = −½ ∬ Φ_1(t−τ) (φ_g(t) − φ_g(τ)) dν_0(t) dν_0(τ),
where the integrand is bounded by C_0 L_g (Lemma J.A(c) and the bound above), so the integral converges absolutely.

*Proof.* Let supp g ⊂ [−r, r], and for integers R ≥ |a| + r + 4 put J_R = (a − R, a + R); then dist(supp g, ℝ∖J_R) ≥ 1. By
Lemma local (b),
  ℓ_ν(g) = ½ ∬_{J_R×J_R} k(t−τ)[g(τ) − g(t)] dν(t)dν(τ) + ∫_{ℝ∖J_R} k(gν) dν,       (3.1)
and the last term tends to 0 as R → ∞ by dominated convergence (k(gν) is ν-integrable on ℝ∖J_{R_0}). Since ν({a + j}) = 0
for all j, J_R coincides ν-a.e. with the union of [a,a+1) + m, −R ≤ m ≤ R−1. The double integral in (3.1) converges
absolutely, so we may substitute t ↦ t + m, τ ↦ τ + m′ and use periodicity:
  ½∬_{J_R²} … = ½∬ S_R(t,τ) dν_0(t)dν_0(τ),   S_R(t,τ) = Σ_{m,m′=−R}^{R−1} k(t−τ+m−m′)[g(τ+m′) − g(t+m)].
Fix t, τ ∈ [a,a+1) and z = t − τ ∈ (−1,1). Let 𝒩(z) = {j ∈ ℤ : |z + j| < 1} (this is {0,−1}, {0,1}, {0} for z > 0, z < 0,
z = 0). Split S_R = N_R + F_R, where N_R collects the terms with m − m′ ∈ 𝒩(z).

*Near terms.* N_R = Σ_{j∈𝒩(z)} k(z+j) Σ_{m′} [g(τ+m′) − g(t+j+m′)], the inner sum over the m′ with m′, m′ + j ∈ [−R, R−1].
Both g-terms vanish when |m′| ≥ R − 2 (then |τ + m′|, |t + j + m′| > r), so the inner sum is over all m′ ∈ ℤ and equals
φ_g(τ) − φ_g(t+j) = φ_g(τ) − φ_g(t). Hence N_R(t,τ) = (φ_g(τ) − φ_g(t)) Σ_{j∈𝒩(z)} k(z+j) for all large R, and
|N_R| ≤ Σ_{j∈𝒩(z)} |z+j|^{−β} L_g |z+j| ≤ 2L_g (the term with z + j = 0 vanishes).

*Far terms.* F_R = Σ_{m′} g(τ+m′) T_{−R−m′, R−1−m′}(z) − Σ_m g(t+m) T_{m−R+1, m+R}(z), where
T_{p,q}(z) = Σ_{p≤j≤q, j∉𝒩(z)} k(z+j). Only m, m′ with |m|, |m′| ≤ M_0 := r + |a| + 2 contribute (at most 2M_0 + 1 of each),
and for them p + q ∈ {−1−2m′, 2m+1} is bounded by 2M_0 + 1 while min(−p, q) ≥ R − M_0 − 1 → ∞.
Claim: for p ≤ −3, q ≥ 3, |T_{p,q}(z)| ≤ βζ(1+β) + |p+q| + 3, and T_{p,q}(z) → Φ_1(z) − Σ_{j∈𝒩(z)} k(z+j) as
min(−p,q) → ∞ with |p+q| bounded. For z ∈ (0,1): pair j = l ≥ 1 with j = −l−1; the pair contributes
(z+l)^{−β} − (1−z+l)^{−β}, bounded by β l^{−1−β} (Lemma periodic (i)); at most |p+q+1| terms are unpaired, each of modulus
≤ min(−p−1, q)^{−β} ≤ 1. Since Φ_1(z) − k(z) − k(z−1) = Σ_{l≥1}[(z+l)^{−β} − (1−z+l)^{−β}], both statements follow. For
z ∈ (−1,0) write z = z_0 − 1, z_0 ∈ (0,1); then 𝒩(z) = 𝒩(z_0) + 1 and T_{p,q}(z) = T_{p−1,q−1}(z_0). For z = 0 the terms
j and −j cancel, at most |p+q| terms remain, each ≤ min(−p,q)^{−β}, and Φ_1(0) = 0.
Hence |F_R| ≤ 2(2M_0+1)‖g‖_∞(βζ(1+β) + 2M_0 + 6) uniformly in R, t, τ, and
F_R(t,τ) → (φ_g(τ) − φ_g(t))(Φ_1(z) − Σ_{j∈𝒩(z)} k(z+j)).

So S_R is bounded uniformly and S_R(t,τ) → Φ_1(t−τ)(φ_g(τ) − φ_g(t)) pointwise (also on the diagonal, where both sides tend
to 0). ν_0 is finite, so dominated convergence and (3.1) give the identity. ∎

The right-hand side does not depend on a, because its integrand is 1-periodic in t and in τ.

## 4. Quantile functions and the energy

Let 𝒬 be the set of non-decreasing Q: ℝ → ℝ with Q(s+1) = Q(s) + 1 for all s, and ν_Q = Q_#m_1, ν_Q(B) = |Q^{−1}(B)|.
𝒬 is convex. For Q ∈ 𝒬 and s ∈ ℝ write Q(s±) for the one-sided limits.

**Lemma J.C1 [proved].** Let Q ∈ 𝒬.
(i) ν_Q is a 1-periodic locally finite Borel measure with ν_Q([x,x+1)) = 1 for all x; in particular it has restricted growth.
(ii) ν_Q({x}) = |Q^{−1}(x)|, and Q^{−1}(x) is an interval (possibly empty or a point).
(iii) If Q̃ ∈ 𝒬 and Q̃ = Q a.e., then ν_Q̃ = ν_Q.
(iv) Q(s+) and Q(s−) belong to supp ν_Q for every s.
(v) For every bounded Borel F: ℝ² → ℝ that is 1-periodic in each variable and every a ∈ ℝ,
∬_{[0,1)²} F(Q(s), Q(s′)) ds ds′ = ∬_{[a,a+1)²} F dν_Q dν_Q.

*Proof.* (i) Q(s) ∈ B + 1 iff Q(s−1) ∈ B, so Q^{−1}(B+1) = Q^{−1}(B) + 1 and ν_Q is periodic. The sets Q^{−1}([x+j, x+j+1)),
j ∈ ℤ, are intervals (monotonicity), integer translates of each other, pairwise disjoint and cover ℝ; so each has length 1.
(ii), (iii) are clear. (iv) Let y = Q(s+) and ε > 0. There is η > 0 with y ≤ Q(u) < y + ε for u ∈ (s, s+η), so
ν_Q((y−ε, y+ε)) ≥ η > 0. The same for Q(s−). (v) F∘(Q×Q) is ℤ²-periodic, and both [0,1)² and D_a² with
D_a = Q^{−1}([a,a+1)) (an interval of length 1 by (i)) are fundamental domains of ℤ² acting on ℝ²; so the integral of
F∘(Q×Q) over [0,1)² equals its integral over D_a², which is the right-hand side by the definition of the image measure. ∎

The energy: E(Q) = ½ ∬_{[0,1)²} Ṽ(Q(s′) − Q(s)) ds ds′. By J.C1(v), E(Q) = ½∬_{[a,a+1)²} Ṽ(x′ − x) dν_Q(x) dν_Q(x′), and,
since the integrand is 1-periodic in s and in s′, the square [0,1)² may be replaced by U² for any interval U of length 1.

Let C ⊂ ℝ be closed and 1-periodic, C ≠ ℝ. The components of ℝ∖C are the *s-holes*; they form a 1-periodic family.
𝒦_C = {Q ∈ 𝒬 : Q is constant on every s-hole}. (No continuity is imposed on Q.)

**Proposition J.C2 [proved].**
(i) |E(Q)| ≤ ½ max_{[−1,1]} |Ṽ| on 𝒬.
(ii) E is convex on 𝒬, and E((1−λ)Q_0 + λQ_1) < (1−λ)E(Q_0) + λE(Q_1) for λ ∈ (0,1) unless Q_1 − Q_0 is a.e. constant.
(iii) 𝒦_C is convex, and E attains its infimum on 𝒦_C. Two minimisers differ a.e. by a constant.

*Proof.* (i) For s, s′ ∈ [0,1), |Q(s′) − Q(s)| ≤ Q(1) − Q(0) = 1. (ii) By periodicity in s′,
E(Q) = ½∫₀¹∫_s^{s+1} Ṽ(Q(s′) − Q(s)) ds′ ds, and for s ≤ s′ < s + 1, Q(s′) − Q(s) ∈ [0, 1]. The map Q ↦ Q(s′) − Q(s) is
linear and Ṽ is convex on [0,1] (Lemma J.A(b)), so E is convex. If equality holds for some λ ∈ (0,1), strict convexity of Ṽ
on [0,1] gives Q_0(s′) − Q_0(s) = Q_1(s′) − Q_1(s) for a.e. (s,s′) in {0 ≤ s < 1, s ≤ s′ < s+1}; by Fubini there is s with
h(s′) = h(s) for a.e. s′ ∈ [s, s+1), where h = Q_1 − Q_0 is 1-periodic, so h is a.e. constant.
(iii) Convexity of 𝒦_C is clear. Let Q_n ∈ 𝒦_C with E(Q_n) → inf_{𝒦_C} E; replacing Q_n by Q_n − Q_n(0) (still in 𝒦_C) we
may assume Q_n(0) = 0, so that ⌊s⌋ ≤ Q_n(s) ≤ ⌊s⌋ + 1. By Helly's selection theorem on [−M, M] for every M and a diagonal
argument, a subsequence converges pointwise on ℝ to a non-decreasing Q; then Q(s+1) = Q(s) + 1, and Q is constant on every
s-hole (a pointwise limit of functions constant there), so Q ∈ 𝒦_C. By dominated convergence (Ṽ is bounded and continuous on
[−1,1]), E(Q_n) → E(Q). So Q is a minimiser. If Q_0, Q_1 are minimisers, (Q_0+Q_1)/2 ∈ 𝒦_C and convexity force equality in
(ii), so Q_1 − Q_0 is a.e. constant. ∎

## 5. The Euler–Lagrange equation is the reflectionless condition

**Proposition J.D [proved; inputs: Lemmas J.A, J.B, J.C1].** If Q minimises E on 𝒦_C, then ν_Q is k-reflectionless.

*Proof.* Let φ be 1-periodic and Lipschitz with constant L > 0, and |ε| ≤ 1/(2L). Then T_ε = id + εφ is strictly increasing
with T_ε(x+1) = T_ε(x) + 1, so T_ε∘Q ∈ 𝒦_C and e(ε) := E(T_ε∘Q) ≥ e(0). For s, s′ ∈ [0,1) put z = Q(s′) − Q(s) and
Δ = φ(Q(s′)) − φ(Q(s)); then |Δ| ≤ L d(z). If d(z) = 0, then Δ = 0 and Ṽ(z + εΔ) does not depend on ε. If d(z) > 0, the
segment between z and z + εΔ stays at distance ≥ d(z)/2 from ℤ, so by Lemma J.A(c) and the mean value theorem
|Ṽ(z+εΔ) − Ṽ(z)| ≤ |ε| L d(z) C_0 (d(z)/2)^{−β} ≤ 2^β C_0 L |ε|, and the difference quotient tends to Ṽ′(z)Δ = −Φ_1(z)Δ.
By dominated convergence e is differentiable at 0, and, using J.C1(v) with the bounded periodic integrand
F(x,x′) = Φ_1(x′−x)(φ(x′) − φ(x)) (bounded by C_0 L), with a chosen so that ν_Q({a}) = 0,
  e′(0) = −½ ∬_{[a,a+1)²} Φ_1(x′ − x)(φ(x′) − φ(x)) dν_Q(x) dν_Q(x′).
Since e has an interior minimum at 0, e′(0) = 0. Now let g ∈ Lip_0 with ∫ g dν_Q = 0 and take φ = φ_g. By Lemma J.B (with
t = x′, τ = x), ℓ_{ν_Q}(g) = e′(0) = 0 (if φ_g is constant, Lemma J.B gives ℓ_{ν_Q}(g) = 0 directly). ν_Q has restricted growth (J.C1(i)), so it is k-reflectionless. ∎

Remark. The same proof shows: a minimiser of E over any class that is invariant under Q ↦ T∘Q for all increasing periodic
bi-Lipschitz T gives a k-reflectionless measure. Over all of 𝒬 the minimisers are Q = id + c (by J.C2(ii), since E is
invariant under s-translations), i.e. ν = m_1, consistent with Proposition B of the paper.

## 6. The minimiser has exactly the planned atoms

*Normalisation.* If Q minimises E on 𝒦_C, so does Q^r(s) = Q(s+): Q^r ∈ 𝒦_C (it is non-decreasing, Q^r(s+1) = Q^r(s) + 1, and
it is constant on every open s-hole), Q^r = Q off the countable set of discontinuities, so E(Q^r) = E(Q) and ν_{Q^r} = ν_Q
(J.C1(iii)), and the level sets of Q^r and Q differ only by endpoints, so they have the same interiors. In §§6–8 minimisers
are taken right-continuous; all conclusions about interiors of level sets hold for every minimiser.

**Lemma J.E [proved; inputs: J.C1, J.C2, Lemma J.A(c),(d),(e) (hence Lemma periodic); not J.D, and no structural result
of the paper, in particular not Theorem IP\*].** Let Q be a right-continuous minimiser of E on 𝒦_C, ν = ν_Q, and let x be an atom of ν. Then
F = Q^{−1}(x) satisfies int F = I for some s-hole I; in particular ν({x}) = |I|.

*Proof.* F is an interval with |F| = ν({x}) > 0 (J.C1(ii)); let α = inf F. By right-continuity α ∈ F. F + 1 = Q^{−1}(x+1)
is disjoint from F, so F ⊂ U := [α, α+1), and Q(u) < x + 1 for u ∈ U. Put N(r) = ν({t : 0 < |t − x| ≤ r}); N(r) → 0 as
r ↓ 0 since ν is locally finite.

Suppose int F is not contained in an s-hole. int F is a nonempty open interval; if it did not meet C it would lie in one
component of ℝ∖C. So there is s\* ∈ int F ∩ C. Let F_1 = [α, s\*) and F_2 = F ∩ [s\*, ∞); both have positive length. For
0 < δ < ¼ define Q_δ on U by Q_δ = Q (= x) on F_1 and Q_δ(u) = max(Q(u), x + δ) for u ∈ [s\*, α+1), and extend it by
Q_δ(u + 1) = Q_δ(u) + 1. Then Q_δ ∈ 𝒦_C: it is non-decreasing on U with values in [x, x + 1), hence non-decreasing on ℝ; an
s-hole cannot contain s\* ∈ C, and cannot contain α (it would lie in the level set F and contain points < α), so every s-hole
meeting U lies in [α, s\*) or in [s\*, α+1), where Q_δ is a function of Q, hence constant on it.

Let G_δ = {u ∈ U : x < Q(u) < x + δ} and R_δ = {u ∈ U∖F : Q(u) ≥ x + δ}, so that U = F_1 ∪ F_2 ∪ G_δ ∪ R_δ, |G_δ| =
ν((x, x+δ)) ≤ N(δ), Q_δ − Q = δ on F_2, 0 ≤ Q_δ − Q ≤ δ on G_δ, and Q_δ = Q on F_1 ∪ R_δ. Compute E over U². Pairs in
(F_1 ∪ R_δ)² and in F_2² do not change. Pairs F_1 × F_2 and F_2 × F_1 contribute |F_1||F_2|[Ṽ(δ) − Ṽ(0)]. A pair with a
member in G_δ changes the argument of Ṽ by at most δ, hence Ṽ by at most C_Hδ^{1−β} (J.A(e)); these pairs have measure
≤ 2N(δ). The pairs F_2 × R_δ and R_δ × F_2 contribute, by evenness,
  T := |F_2| ∫_{R_δ} [Ṽ(y(u) − δ) − Ṽ(y(u))] du,   y(u) = Q(u) − x ∈ [δ, 1).
So E(Q_δ) − E(Q) ≤ |F_1||F_2|[Ṽ(δ) − Ṽ(0)] + C_H N(δ) δ^{1−β} + |T|.
Bound for T. Since (Q|_U)_#m_1 = ν|_{[x, x+1)} (J.C1(i)), the u ∈ R_δ with y(u) in a set B have measure
ν(x + B). If y ∈ [δ, 2δ) or y ∈ (1 − δ, 1), use |Ṽ(y−δ) − Ṽ(y)| ≤ C_Hδ^{1−β}; these u have measure
≤ ν((x, x+2δ)) + ν((x+1−δ, x+1)) ≤ 2N(2δ) (periodicity). If y ∈ [2δ, 1−δ], every point of [y − δ, y] has distance
≥ min(y/2, 1−y) ≥ d(y)/2 from ℤ, so |Ṽ(y−δ) − Ṽ(y)| ≤ 2^β C_0 δ d(y)^{−β} by J.A(c). By periodicity of ν, these u
contribute at most 2^β C_0 δ ∫_{δ≤|t−x|≤1/2} |t−x|^{−β} dν(t) = 2^β C_0 δ ∫_{[δ,1/2]} r^{−β} dν̂(r), where ν̂ is the image
of ν|_{(x−½, x+½]} under t ↦ |t − x|, so that ν̂((0, r]) = N(r). Thus
  |T| ≤ |F_2| [ 2C_H N(2δ) δ^{1−β} + 2^β C_0 δ ∫_{[δ, 1/2]} r^{−β} dν̂(r) ].
Writing r^{−β} = 2^β + ∫_r^{1/2} βρ^{−1−β} dρ and using Tonelli, ∫_{[δ,1/2]} r^{−β} dν̂ ≤ 2^β + β ∫_δ^{1/2} ρ^{−1−β} N(ρ) dρ,
and the last integral is o(δ^{−β}) as δ ↓ 0: if N ≤ ε on (0, r_0], it is ≤ εδ^{−β}/β + r_0^{−β}/β. Hence
|T| = o(δ^{1−β}), and by J.A(d)
  E(Q_δ) − E(Q) ≤ −|F_1||F_2| δ^{1−β}/(1−β) + C_1|F_1||F_2| δ + o(δ^{1−β}) < 0
for small δ, contradicting minimality.

So int F lies in an s-hole I. Q is constant on I and I meets F, so Q = x on I and I ⊂ F; since I is open, I ⊂ int F, hence
int F = I. ∎

(Version 1 of this file proved J.E using Theorem IP\* to obtain an empty gap next to x; the argument above makes room by
pushing the mass of (x, x+δ) along, at a cost o(δ^{1−β}), and needs nothing beyond §2.)

## 7. Proof of Theorem J.1

Let C be as in J.1, Q a right-continuous minimiser of E on 𝒦_C (J.C2(iii) and the normalisation in §6), ν = ν_Q,
S = supp ν. By J.C1(i) and J.D, ν is 1-periodic, ν([x,x+1)) = 1, and ν is k-reflectionless.

(a) For an s-hole I let q_I be the value of Q on I. Q^{−1}(q_I) ⊃ I has positive length, so q_I is an atom, and by J.E
int Q^{−1}(q_I) is an s-hole containing I, i.e. equal to I. So ν({q_I}) = |I|, and q_I = q_{I′} implies I = I′. Every
atom is some q_I by J.E. q_{I+1} = q_I + 1 by periodicity of Q, and I < I′ gives q_I ≤ q_{I′}, with q_I ≠ q_{I′}.

(b) ℝ is the disjoint union of C and the s-holes, so for every Borel B,
ν(B) = |Q^{−1}(B) ∩ C| + Σ_I |I| 1_B(q_I). Thus ν = ν^C + Σ_I |I| δ_{q_I} with ν^C = Q_#(m_1|_C). ν^C has no atoms:
ν^C({y}) = |Q^{−1}(y) ∩ C|, which is 0 if y is not an atom, and if y = q_I then Q^{−1}(y) ⊂ Ī by (a) and Ī ∩ C ⊂ ∂I.
So ν^c = ν^C. Since C is 1-periodic and Q^{−1}([x,x+1)) is an interval of length 1, ν^c([x,x+1)) = |C ∩ [0,1)| = θ.

Let E_1 be the set of endpoints of s-holes and E_2 the set of discontinuity points of Q; both are countable. Let
s ∈ C∖(E_1 ∪ E_2) and x = Q(s).
(1) x is not an atom: otherwise x = q_I and s ∈ Q^{−1}(q_I) ⊂ Ī, so s ∈ Ī ∩ C ⊂ ∂I ⊂ E_1.
(2) Let r > 0. C is nowhere dense, so (s, s+r) meets an s-hole I = (α′, γ′). Since s ∈ C, s ∉ I, so α′ ≥ s, and α′ ≠ s since
s ∉ E_1. Hence I ∩ (s, s+r) ⊃ (α′, min(γ′, s+r)) ≠ ∅, and for u in this set q_I = Q(u) ∈ [x, Q(s+r)]; q_I ≠ x by (1). As
r ↓ 0, Q(s+r) → x (s ∉ E_2). So x is a limit of atoms from the right.
(3) In the same way x is a limit of atoms from the left.
So Q(C∖(E_1 ∪ E_2)) ⊂ A″ and ν^c(ℝ∖A″) ≤ |C ∩ (E_1 ∪ E_2)| = 0.

(c) ν(A″ ∩ [x,x+1)) ≥ ν^c([x,x+1)) = θ > 0 (equality, since atoms are isolated by IP\* and so are not in A″).

(d) Let J ⊂ S be a nonempty open interval. Then ν(J) > 0, so the interval Q^{−1}(J) has positive length; C is nowhere dense,
so Q^{−1}(J) meets an s-hole I, and q_I ∈ J. But q_I is an isolated point of S (IP\*), while every point of J is a limit of
other points of S ⊃ J. Contradiction; so int S = ∅, and a measure of the form Σ_a ν({a})δ_a + ρ1_{int S}dt would be purely
atomic, whereas ν^c ≠ 0.

(e) is J.C2(iii). The statement in ℝ^d follows from Theorem A, since m_{d−1}⊗ν^c is carried by ℝ^{d−1}×A″ and the atoms of ν
give the hyperplanes carrying multiples of surface measure. ∎

Remarks. (1) (a), (b) and the inequality in (c) use only the definitions, Lemma periodic and Lemma local (through
J.A–J.E). Theorem IP\* is used only for the equality in (c) and for (d). (2) No (H1) is assumed or proved. (3) Q is injective on C∖E_1: if Q(s_1) = Q(s_2) with
s_1 < s_2 in C, then [s_1, s_2] lies in a level set of positive length, whose interior is an s-hole I by J.E, so
s_1, s_2 ∈ Ī ∩ C ⊂ ∂I. (4) **Remark J.4 [proved].** If C is closed, 1-periodic, uncountable and |C| = 0 (so C is nowhere
dense), the proofs of (a), (b) apply verbatim: ν is purely atomic with atoms of weights |I| (Σ_I |I| = 1 per period), and
Q(C∖(E_1∪E_2)) ⊂ A″ is uncountable by (3). Here ν(A″) = 0, consistent with (NS); these are periodic purely atomic
k-reflectionless measures with infinitely many atoms per period and uncountable A′.

## 8. Finite levels: Theorem J.2

**Theorem J.2 [proved; inputs: §§2–6, Theorems IP\*, T\*(iii), Corollary AC\*, and Proposition FE for (H1)].** Let n ≥ 1, m_1, …, m_n > 0, c_1, …, c_n > 0
with Σ_i (m_i + c_i) = 1. Then there are a 1-periodic k-reflectionless ν and points a_1 < b_1 < p_1 < a_2 < b_2 < p_2 < … <
a_n < b_n < p_n < a_1 + 1 such that, in [a_1, a_1+1), S = ⋃_i ([a_i,b_i] ∪ {p_i}), ν({p_i}) = c_i, ν([a_i, b_i]) = m_i,
ν({a_i}) = ν({b_i}) = 0, and ν|_{(a_i,b_i)} = ρ dt with ρ continuous and positive on (a_i, b_i). Moreover ν satisfies (H1).
If n = 1, ν can be chosen even (after a translation), with slab (−l, l), l ∈ (0, ½), and atom at ½.

*Proof.* Let t_0 = 0, t_i = t_{i−1} + m_i + c_i (t_n = 1), Γ_i = [t_{i−1}, t_{i−1} + m_i], H_i = (t_{i−1} + m_i, t_i), and
C = ⋃_i Γ_i + ℤ; the s-holes are the H_i + ℤ. §§4–6 did not use nowhere density. Let Q be a right-continuous minimiser of
E on 𝒦_C and ν = ν_Q. By J.E
the atoms are exactly p_i = Q(H_i), with ν({p_i}) = c_i and int Q^{−1}(p_i) = H_i.

Q is not constant on any subinterval of int Γ_i of positive length (that subinterval would lie in a level set whose interior
is an s-hole). Q is continuous on int Γ_i: if u ∈ int Γ_i and Q(u−) < Q(u+), then ν((Q(u−), Q(u+))) ≤ |{u}| = 0 and
Q(u±) ∈ S (J.C1(iv)), so (Q(u−), Q(u+)) is a bounded component of ℝ∖S. By T\*(iii) one endpoint is an atom p_j. If
Q(u−) = p_j: the points Q(v+) ∈ S, v < u, tend to p_j from below or equal it; p_j is isolated (IP\*), so Q(v+) = p_j for v
close to u, i.e. Q = p_j on an interval (v, u) ⊂ int Γ_i, which lies in Q^{−1}(p_j) and hence in the closure of H_j,
impossible. The case Q(u+) = p_j is symmetric (use the points Q(v−) ∈ S, v > u). So Q is continuous and strictly increasing
on int Γ_i and maps it onto (a_i, b_i), a_i = Q(t_{i−1}+), b_i = Q((t_{i−1}+m_i)−), and, by monotonicity,
Q^{−1}((a_i, b_i)) = int Γ_i. Hence ν|_{(a_i,b_i)} = Q_#(m_1|_{int Γ_i}) has mass m_i and no atoms, and (a_i, b_i) ⊂ S
(J.C1(iv)). By AC\*, ν|_{(a_i,b_i)} = ρ dt with ρ continuous and positive. Indices are mod n with p_0 = p_n − 1. We have
p_{i−1} ≤ a_i ≤ b_i ≤ p_i, and p_{i−1} ≠ a_i, b_i ≠ p_i, because p_{i−1}, p_i are isolated in S (IP\*) while a_i, b_i ∈ S are
limits of points of (a_i, b_i). Then Q^{−1}(a_i) ⊂ {t_{i−1}} and Q^{−1}(b_i) ⊂ {t_{i−1} + m_i}, so a_i, b_i are not atoms.
Q maps ℝ minus the countable set {t_{i−1}, t_{i−1} + m_i : i} + ℤ into X = ⋃_i([a_i, b_i] ∪ {p_i}) + ℤ, so ν(ℝ∖X) = 0 and
S ⊂ X; conversely X ⊂ S. So S ∩ [a_1, a_1+1) is as stated. The set of atoms {p_i} + ℤ is locally finite, so A′ = ∅, and
Proposition FE of the paper (finite energy on compact subsets of ℝ∖A′) gives (H1).

For n = 1 take Γ_1 = [−m_1/2, m_1/2]; then C = −C. For Q ∈ 𝒦_C, Q̃(s) = −Q(−s) is in 𝒦_C (Q̃(s+1) = −Q(−s−1) = Q̃(s) + 1) and
E(Q̃) = E(Q) (Ṽ is even). By uniqueness (J.C2(iii)), Q̃ = Q + c a.e. Since ν_{Q̃} is the reflection of ν under x ↦ −x
(m_1 is reflection invariant) and ν_{Q+c} is the translate of ν by c, ν is invariant under x ↦ −x − c. The single atom
per period and the single slab per period are then each symmetric about −c/2 modulo ½, so one is centred at −c/2 and the
other at −c/2 + ½ (mod 1); after a translation the slab is (−l, l) and the atom is at ½. ∎

So the measures of Lemma slabatom exist (with b = c_1 after scaling ν ↦ λν, which preserves the reflectionless property) for
every mass ratio m_1/c_1, with a half-width l = l(m_1/c_1) ∈ (0, ½); whether every l ∈ (0, ½) occurs is not proved here
(it would follow from continuity of l in the ratio and the limits l → 0, l → ½, which are plausible but not written).

**Proposition J.5 (finite levels converge to the Cantor minimiser) [proved; inputs: §§4–6].** Let C_L, L ≥ 1, and C be closed
1-periodic proper subsets of ℝ with C_L ⊃ C_{L+1} ⊃ C, such that every s-hole of C_L is an s-hole of C and every s-hole of
C is an s-hole of C_L for all large L (this holds for the Smith–Volterra–Cantor scheme: holes, once created, are never
enlarged). Let Q_L be minimisers on 𝒦_{C_L} and Q the minimiser on 𝒦_C, all normalised by ∫₀¹(Q(s) − s) ds = 0. Then
Q_L(s) → Q(s) at every continuity point of Q, and ν_{Q_L} → ν_Q vaguely. If, in addition, the non-atomic parts satisfy
ν_{Q_L}^c ≤ M·m_1 for all L, then ν_Q^c ≤ M·m_1; in particular ν_Q^c is absolutely continuous with density ≤ M.

*Proof.* 𝒦_C ⊂ 𝒦_{C_L} (an s-hole of C_L is an s-hole of C), so E(Q_L) ≤ E(Q). For Q ∈ 𝒬, h(s) = Q(s) − s is
1-periodic and |h(s′) − h(s)| ≤ 1 whenever s ≤ s′ < s + 1 (both Q(s′) − Q(s) and s′ − s lie in [0,1]); so the oscillation
of h is ≤ 1 and the normalisation gives |Q_L(s) − s| ≤ 1. Any subsequence has a further subsequence converging pointwise to some non-decreasing Q\*
with Q\*(s+1) = Q\*(s) + 1 (Helly). Q\* is constant on every s-hole of C (Q_L is, for large L), so Q\* ∈ 𝒦_C, and
E(Q\*) = lim E(Q_L) ≤ E(Q) by dominated convergence. Hence Q\* is a minimiser on 𝒦_C, Q\* − Q is a.e. constant
(J.C2(iii)), and the constant is 0 by the normalisation (dominated convergence). Two non-decreasing functions that agree
a.e. agree at the continuity points of either; so every subsequence has a further subsequence with Q_L(s) → Q(s) at the
continuity points of Q, which gives the first claim. For f ∈ C_c(ℝ), ∫ f dν_{Q_L} = ∫ f(Q_L(s)) ds → ∫ f(Q(s)) ds by
dominated convergence. For the last claim: by the proof of J.1(b) (which uses only J.E), ν_{Q_L}^c = (Q_L)_#(m_1|_{C_L}) ≥
(Q_L)_#(m_1|_C), and (Q_L)_#(m_1|_C) → Q_#(m_1|_C) = ν_Q^c vaguely; vague limits preserve the inequality ≤ M·m_1 against
non-negative test functions. ∎

So a uniform density bound for the finite-level minimisers, i.e. the density half of Lemma C_unif in the mass-prescribed
setting, would show that ν^c in J.1 is absolutely continuous with bounded density (question O1 in §10). The numerics of §11
support such a bound.

**Proposition J.6 (an energy bound passes to the limit and gives (H1)) [proved; inputs: J.C1, J.5].** For Q ∈ 𝒬 put
  ℰ(Q) = ∬_{[0,1)²} 1[d(Q(s′) − Q(s)) > 0] · d(Q(s′) − Q(s))^{−β} ds ds′ ∈ [0, ∞]
(the punctured energy of one period of ν_Q, measured with the distance d to ℤ; by the fundamental-domain argument of
J.C1(v), applied to non-negative integrands, it equals ∬_{[a,a+1)²} 1[d(t−τ) > 0] d(t−τ)^{−β} dν_Q dν_Q).
(1) If ℰ(Q) < ∞, then ν_Q satisfies (H1).
(2) In the setting of Proposition J.5, ℰ(Q) ≤ liminf_L ℰ(Q_L). Hence, if sup_L ℰ(Q_L) < ∞, the measure ν of Theorem J.1
satisfies (H1).

*Proof.* (1) Let I be a bounded interval, covered by N cells C_i = [a+i, a+i+1). For t ≠ τ in I, either |t−τ| ≥ ½ and
|k(t−τ)| ≤ 2^β, or |t−τ| < ½ and then |t−τ| = d(t−τ) > 0. Translating τ ∈ C_j by the integer i − j into C_i preserves
d(t−τ), and ν is 1-periodic, so each pair of cells contributes at most ℰ(Q) to the second kind of pairs. Hence
∬_{I×I}|k| dν dν ≤ 2^β ν(I)² + N² ℰ(Q) < ∞ (k(0) = 0, so the diagonal does not contribute).
(2) By J.5, Q_L → Q at every continuity point of Q, so for a.e. (s, s′). Where d(Q(s′) − Q(s)) > 0, the integrand of
ℰ(Q_L) converges to that of ℰ(Q), because d(Q_L(s′) − Q_L(s)) → d(Q(s′) − Q(s)) > 0; elsewhere the integrand of ℰ(Q) is 0.
Fatou's lemma gives the inequality, and (1) gives (H1). ∎

So the smallest missing lemma for O2 is a uniform bound on the punctured energies of the finite-level minimisers (each of
which is finite, by J.2 and Proposition FE). The numerics of §11 support it.

## 9. Discrete configurations: Theorem J.3 (Remark rem:global(b))

**Theorem J.3 [proved; inputs: Corollary periodic, Lemma periodic, Lemma J.A].** Let n ≥ 1, P > 0, c_0, …, c_{n−1} > 0, and
Ω_n = {q ∈ ℝ^n : q_0 < q_1 < … < q_{n−1} < q_0 + P}. The set of q ∈ Ω_n for which ν_q = Σ_r c_r Σ_m δ_{q_r + mP} is
k-reflectionless is exactly one orbit {q\* + λ(1, …, 1) : λ ∈ ℝ}.

*Proof.* By Remark dilation (and Φ_P(y) = P^{−β}Φ_1(y/P)) we may take P = 1. Let E_n(q) = ½ Σ_{r,σ} c_r c_σ Ṽ(q_r − q_σ).
On the closure Ω̄_n, for r > σ, q_r − q_σ ∈ [0, 1] depends linearly on q; so E_n is convex on Ω̄_n, continuous, invariant
under adding λ(1,…,1), and strictly convex in directions not parallel to (1,…,1) (Ṽ strictly convex on [0,1], and the
differences determine q up to translation). On Ω_n, E_n is C¹ and, Ṽ′ being odd,
∂E_n/∂q_r = c_r Σ_{σ≠r} c_σ Ṽ′(q_r − q_σ) = −c_r E(q_r), with E(q) = Σ_σ c_σ Φ_1(q − q_σ) as in Corollary periodic. By
Corollary periodic, ν_q is k-reflectionless iff E(q_0) = … = E(q_{n−1}) =: e; since Σ_r c_r E(q_r) = 0 by oddness of Φ_1,
e = 0. So ν_q is k-reflectionless iff ∇E_n(q) = 0, iff q minimises E_n on the open convex set Ω_n. By strict convexity the
minimisers form at most one orbit. Existence: E_n attains its minimum on the compact set Ω̄_n ∩ {q_0 = 0}, hence on Ω̄_n, at
some q̄. If q̄ ∉ Ω_n, some cyclic gaps q̄_{r+1} − q̄_r (with q̄_n = q̄_0 + 1) vanish, but not all (they add up to 1). Take a
maximal cyclic block of ≥ 2 coinciding consecutive points, with last index r_2, followed by a positive gap. Moving q̄_{r_2}
to the right by small δ > 0 stays in Ω̄_n and changes E_n by
c_{r_2} (Σ_{σ in the block, σ≠r_2} c_σ)(Ṽ(δ) − Ṽ(0)) + O(δ), because the other points are at distance (mod 1) bounded below
from q̄_{r_2}; by Lemma J.A(d) this is negative for small δ. So q̄ ∈ Ω_n. ∎

Consequently, for every N and every positive N-periodic weight sequence there is, up to translation, exactly one
k-reflectionless N-periodic discrete measure with these weights in this order; the zero set Z of Theorem D is globally the
graph described in Theorem D(ii) over (translation, weights), as Remark rem:global(b) suggested. This is consistent with the
paper's numerical observation that Newton's method from random starts converges to the same configuration.

## 10. Relation to the target, and what remains

* **Lemma C_unif [not proved].** No uniform density bound or prescribed-support statement is obtained. It is not needed
  for (NS) any more. Theorem I.4 and constructor A's weak-limit lemma are not used and were not re-checked in this pass.
* **Theorem J.2 vs Lemma C_unif.** J.2 gives the finite-level configurations (intervals alternating with one atom per hole)
  with prescribed masses, not prescribed supports; the supports are only known qualitatively. J.2 with n = 1 is the
  "rigorous level 0" that constructor I §6 lists as not reached.
* **Why the variational route works here, although constructor I §6 recorded it as [failed].** The two obstructions noted
  there are (i) atoms are saddle points of the energy (splitting an atom lowers it) and (ii) energy minimisers with a
  prescribed support carry t^{σ−1} edge layers, which are not reflectionless (Lemma defect). In quantile coordinates, (i) the
  planned atoms are held by the linear constraint "Q constant on the s-holes", so they cannot split, and the splitting
  direction is used only against unplanned atoms, which it excludes (Lemma J.E); (ii) only the cyclic order and the
  distribution of mass between atoms and continuum are prescribed, not the support, and the class 𝒦_C is invariant under all
  displacements T∘Q; so the Euler–Lagrange equation holds in every displacement direction, and by Lemma J.B it is exactly
  the reflectionless condition. So no edge layer ≍ t^{σ−1} (not reflectionless, by Lemma defect) can form: the minimiser
  is reflectionless (J.D), and the support adjusts to the prescribed masses instead.
* **Theorem I.4 and the weak-limit lemma** are replaced, for this purpose, by Proposition J.5: limits of finite-level
  minimisers are minimisers, hence reflectionless by J.D, with no limit theorem for the reflectionless property.
* **[open] O1 (absolute continuity).** Is ν^c in J.1 absolutely continuous, or singular continuous? Since every bounded gap of
  S has an atom endpoint (T\*(iii)) and atoms are isolated, ℝ∖S is the union of the two gaps adjacent to each atom; if their
  total length per period is 1, then |S| = 0 and ν^c is singular continuous (this would answer "examples whose singular part
  is not purely atomic" in Problem mixed). The numerics (§11) point the other way. Smallest missing lemma, by Prop J.5:
  *the continuous densities of the finite-level minimisers of J.2 for the Smith–Volterra–Cantor scheme are bounded
  uniformly in the level*; then ν^c ≪ m_1 with bounded density.
* **[open] O2 ((H1) for these measures).** Does ν of J.1 satisfy (H1) on intervals meeting A′? By Proposition FE it does away
  from A′. A failure would be a counterexample to (H1-loc); a proof would show that J.1 refutes (NS) also under (H1) (the
  form in which (NS) was stated in the sixth version). Smallest missing lemma, by Prop J.6: *the punctured energies ℰ(Q_L)
  of the finite-level minimisers of J.2 for the Smith–Volterra–Cantor scheme are bounded uniformly in the level*. (A
  sufficient pointwise condition is linear growth on punctured intervals, ν({τ : 0 < |τ − t| < r}) ≤ M r, which bounds the
  punctured potential uniformly by dyadic shells.) The energy E(Q) gives no such control: Ṽ is bounded, and k is its
  derivative. The numerics (§11) support the uniform energy bound.
* **[open] O3 (uniqueness).** Let 𝒦_C^♭ be the set of Q ∈ 𝒦_C such that int Q^{−1}(x) is an s-hole for every atom x of ν_Q
  (exactly the planned atoms, as in J.E). Is ν_Q the minimiser for every Q ∈ 𝒦_C^♭ with ν_Q k-reflectionless? Without the
  restriction the answer is no **[proved]**: for C = [0,½] + ℤ, the function Q = 0 on [0,½], Q = ½ on (½,1), extended by
  Q(s+1) = Q(s) + 1, lies in 𝒦_C, and ν_Q = ½Σ_j δ_{j/2} is k-reflectionless (Corollary periodic with n = 1) with ν_Q^c = 0,
  whereas the minimiser has a non-atomic part of mass ½ per period (Theorem J.2). For finite C (and Q ∈ 𝒦_C^♭) the answer
  is yes, by Theorem J.3, J.D and J.E. In general the Euler–Lagrange identity is available only in the directions φ∘Q with φ
  Lipschitz, while a direction Q_1 − Q, Q_1 ∈ 𝒦_C, is ψ∘Q − Q with ψ monotone but not Lipschitz; passing to it needs a
  finite-energy bound of the kind in O2.
* **Impact on the paper.** (NS) and the "possible structure" Σ atoms + ρ1_{int S} dt (Corollary structureH1free) are false in
  general; the singular continuous question O1 and (H1-loc) remain; Theorems J.2 and J.3 answer the periodic-mixed existence
  question and Remark rem:global(b).

## 11. Numerics [numerical; evidence only, not used in any proof]

Code: `code_J/qmin.py`; outputs `code_J/run*.txt` (a few kB). Scheme: on the circle ℝ/ℤ, level 1 removes one hole of length
h_1 = (1−θ)/1.5, and level n ≥ 2 removes a middle hole of length h_1·4^{−(n−1)} from each of the 2^{n−2} intervals. So C_L
has 2^{L−1} intervals and 2^{L−1} holes per period, every hole of C_L is a hole of C = ⋂C_L, and |C_L| ↓ θ (the setting of
Prop J.5). Each hole is one atom (weight = hole length); each interval is discretised into K equal point masses. By
Theorem J.3 the minimiser of the discrete energy is the unique k-reflectionless configuration with these weights in this
order. It is computed by Newton's method, using convexity and keeping the order. Φ_1 is the Euler–Maclaurin routine of
code_I, Φ_1′ uses Hurwitz zeta values, and Ṽ is obtained by termwise integration (Ṽ′ = −Φ_1 is checked by finite
differences to 1e−8). Reported quantities: the field max_r |Σ_σ c_σ Φ_1(q_r − q_σ)| at the particles (0 for an exact
critical point); len(S_L), the total length of the images of the intervals (with a half-spacing edge correction); and ρ_max,
the maximum of the discrete density (weight / local spacing) over all intervals, excluding the extreme particle at each
end.

θ = ½, K = 10:

| β | L | m(C_L) | field at particles | len(S_L) | ρ_max |
|---|---|---|---|---|---|
| 0.5 | 1 | 0.667 | 1.5e−8 | 0.695 | 0.981 |
| 0.5 | 2 | 0.583 | 2.6e−10 | 0.626 | 0.966 |
| 0.5 | 3 | 0.542 | 2.0e−10 | 0.593 | 0.964 |
| 0.5 | 4 | 0.521 | 1.8e−10 | 0.578 | 0.964 |
| 0.5 | 5 | 0.510 | 1.4e−7 | 0.572 | 0.964 |
| 0.5 | 6 | 0.505 | 5.0e−7 | 0.570 | 0.964 |
| 0.5 | 7 | 0.503 | 3.5e−10 | 0.570 | 0.964 |
| 0.3 | 1 | 0.667 | 7.5e−16 | 0.684 | 0.990 |
| 0.3 | 2 | 0.583 | 2.4e−10 | 0.609 | 0.981 |
| 0.3 | 3 | 0.542 | 2.4e−10 | 0.572 | 0.980 |
| 0.3 | 4 | 0.521 | 2.4e−10 | 0.555 | 0.981 |
| 0.3 | 5 | 0.510 | 2.4e−10 | 0.547 | 0.981 |
| 0.3 | 6 | 0.505 | 2.4e−10 | 0.544 | 0.981 |
| 0.8 | 1 | 0.667 | 1.5e−13 | 0.712 | 0.965 |
| 0.8 | 2 | 0.583 | 4.3e−10 | 0.651 | 0.940 |
| 0.8 | 3 | 0.542 | 4.3e−10 | 0.623 | 0.935 |
| 0.8 | 4 | 0.521 | 4.3e−10 | 0.613 | 0.934 |
| 0.8 | 5 | 0.510 | 4.3e−10 | 0.610 | 0.933 |
| 0.8 | 6 | 0.505 | 4.3e−10 | 0.612 | 0.932 |

For β = ½ and L ≤ 6, K = 6 and K = 12 give len(S_L) within 0.01 of these values (`run_b05_t05.txt`). The field between
consecutive particles (a discretisation residual, not an error of the minimisation) is ≤ 8e−3 (β = ½), ≤ 3e−3 (β = 0.3)
and ≤ 3.5e−2 (β = 0.8), against fields of order 1 produced by single atoms at unit distance.

Reading [numerical]. (1) ρ_max does not grow with the level: the finite-level minimisers appear to have uniformly bounded
densities. By Prop J.5 this would make ν^c in J.1 absolutely continuous with density ≤ M, so the singular part of these
measures would be purely atomic (O1 would be answered: absolutely continuous). (2) len(S_L) stabilises, at about 0.54
(β = 0.3), 0.57 (β = ½) and 0.61 (β = 0.8), consistent with |S| > 0: S would be a nowhere dense set of positive length
carrying ν^c. (3) The
smallest atoms at the deepest levels have gaps comparable to the particle spacing, so they are under-resolved; this does not
affect (1)–(2), which are dominated by the large intervals. Heuristically, by scaling, an atom of weight w in a medium of
density ρ opens a gap of length ≍ w/ρ, which is consistent with (1)–(2) and suggests that (H1) holds for these measures (O2).

*Energies (question O2).* `code_J/pot.py` (outputs `pot_b05.txt`, `pot_b08.txt`; θ = ½, K = 10) reports, for the same
minimisers, the discrete punctured energy per period ℰ_L = Σ_{i≠j} c_i c_j d(q_i − q_j)^{−β} (the quantity of Prop J.6),
and the maxima of the punctured potential Σ_{j≠i} c_j d(q_i − q_j)^{−β} over atoms (P_atom) and over interval particles
(P_slab).

| β | L = 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| 0.5: ℰ_L | 1.750 | 1.882 | 1.966 | 2.020 | 2.055 | 2.079 |
| 0.5: P_atom | 1.207 | 1.948 | 2.361 | 2.558 | 2.655 | 2.704 |
| 0.5: P_slab | 2.038 | 2.283 | 2.437 | 2.539 | 2.608 | 2.656 |
| 0.8: ℰ_L | 2.828 | 3.217 | 3.524 | 3.767 | 3.964 | 4.129 |
| 0.8: P_atom | 1.772 | 3.239 | 4.412 | 5.273 | 5.886 | 6.331 |
| 0.8: P_slab | 3.408 | 4.122 | 4.699 | 5.176 | 5.579 | 5.926 |

Reading [numerical]. For β = ½ the increments of ℰ_L shrink by factors 0.64–0.68 per level, and those of P_atom by ≈ ½;
for β = 0.8 the factors are 0.79–0.83 (ℰ_L), ≈ 0.73 (P_atom) and 0.81–0.86, slowly increasing (P_slab). Geometric decay
at such rates is what self-similarity predicts if the limit is finite: the nearest-atom term w^{1−β}ρ^β of a level-n atom decays like 4^{−n(1−β)}
(0.5 and 0.76), and the energy of the 2^{n−1} intervals of level n like 2^{−n(1−β)} (0.71 and 0.87). This supports a uniform
bound on ℰ_L, hence (H1) for the measure of J.1 by Prop J.6; for β = 0.8 the convergence is slow and the evidence is weaker.
The linear-growth ratio at atoms, max_r ν({0 < |τ − p| ≤ r})/r, still grows slowly at L = 6 (from 1.4 to 3.2), plausibly
because the smallest atoms are under-resolved; it is inconclusive.

## 12. Ledger

| Claim | Tag | Inputs |
|---|---|---|
| Lemma J.A (periodic potential) | [proved] | Lemma periodic (i)–(iv) |
| Lemma J.B (periodisation identity, no (H1)) | [proved] | Lemma local (b), Lemma periodic |
| Lemma J.C1, Prop J.C2 (existence, convexity, uniqueness) | [proved] | J.A, Helly |
| Prop J.D (minimiser is k-reflectionless) | [proved] | J.A–J.C |
| Lemma J.E (exactly the planned atoms) | [proved] | J.A, J.C (no IP\*) |
| Theorem J.1 (a)–(c): (NS) is false | [proved] | J.A–J.E only (Lemma periodic, Lemma local) |
| Theorem J.1 (d): int S = ∅ | [proved] | J.1(a), Theorem IP\* (two-pass) |
| Remark J.4 (C null: atomic, A″ uncountable) | [proved] | J.A–J.E |
| Theorem J.2 (finite levels, periodic mixed examples, with (H1)) | [proved] | J.A–J.E, IP\*, T\*(iii), AC\*, FE |
| Prop J.5 (finite levels converge; density bound passes to the limit) | [proved] | J.A–J.E, Helly |
| Prop J.6 (energy bound passes to the limit; ℰ < ∞ ⇒ (H1)) | [proved] | J.C1, J.5, Fatou |
| Theorem J.3 (Remark rem:global(b)) | [proved] | Cor periodic, Lemma periodic, J.A |
| Lemma C_unif | not proved (not needed) | — |
| Uniform density bound at finite levels; len(S_L) stable | [numerical] | code_J/qmin.py |
| Punctured energies ℰ(Q_L) stabilise (evidence for (H1) of J.1) | [numerical] | code_J/pot.py |
| Uniqueness over all of 𝒦_C fails (example in O3) | [proved] | Corollary periodic |
| O1–O3 | [open] | — |
