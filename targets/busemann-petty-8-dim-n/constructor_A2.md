Curated by Paata Ivanisvili

# N113, Problem 8 in ℝⁿ, n ≥ 6: reduction to a linear programme at the normals ("transport programme")

**Target:** busemann-petty-8-dim-n. **Constructor pass A, second file.** 22 December 2026, started 14:18 PT, this text 15:42 PT. Independent of `constructor_A.md` except where quoted.

**STATUS.** (1) **PROVED, for every n ≥ 3:** all relations of Sections 2–4 and the certificate principle (Section 5): for a cell of four parameters, the positivity of an explicit function of three real variables on an explicit domain excludes all solutions with parameters in this cell. Problem 8 in ℝⁿ would follow from finitely many such certificates outside a neighbourhood of the ball and one certificate of second order at the ball. (2) **NUMERICAL ONLY (floating point, positivity tested on a grid):** for n = 6 such certificates were found for all parameters with λ̂ ≥ 1.10 (the ball has λ̂ = 1; notation of Section 3), in a few minutes on one core; the part λ̂ < 1.10, which contains the ball *and* bodies with a heavy tail, is open; for n = 7 and n = 8 they were found in all parts of the parameter set that were finished (Section 6). (3) **NOT PROVED: Problem 8 in any dimension n ≥ 6.** Missing are the part λ̂ < 1.10, the certificate at the ball, and the verification in interval arithmetic.

**What is new compared with the earlier files.** There the inequality for the law of ρ was separated from the inequality for the pair (section, support function). Here *everything is written at the same normal u*: the law of (ρ, |∇log ρ|) at a random radial direction is a push-forward of the law of (h, |∇h|, density of S_K) at a random normal direction. So the unknown is one law on a three-dimensional set, and all known inequalities for K (Minkowski, Aleksandrov–Fenchel, Blaschke–Santaló, the inequality of the arithmetic and geometric means for the radii of curvature of K, for its curvatures and for the radii of its polar body, spectral gaps for ρ) are linear in it. A second new point is a linear position in which a *truncated* power of ρ has no part of degree 2; it removes the loss that stopped the earlier programmes at n = 6.

---

## 1. Notation

S = S^{n−1}, σ the uniform probability measure on S, κ_m = |B^m|, π = (n+1)/(n−1). K ⊂ ℝⁿ is an origin-symmetric convex body that solves Problem 8: S_K = C·A_K^{n+1}du. Such K has a C^∞ boundary with positive Gauss curvature (`paper/busemann-petty-5/main.tex`, remark on the eighth problem, (a)). Linear images of K are solutions. **K is scaled so that |K| = κ_n.** ρ, h are the radial and the support function. E_u, E_w denote means over S; we write u for a normal and w for a radial direction. X(u) = ∇h(u) ∈ ∂K is the point with the normal u. Put

x = |X(u)|, h = h(u) ≤ x, |∇_S h|² = x²−h²; S_K = nκ_n·s dσ, **A := s^{1/(n+1)}**; J := s·h·x^{−n}; y(w) = |∇log ρ(w)|².

By the equation A is a multiple of the section function: with m := E_wρ^{n−1}, e := E_uA and R f(u) = mean of f over S∩u^⊥,

(1.1) R(ρ^{n−1}) = A_K/κ_{n−1} = (m/e)·A.

f_l is the part of degree l of f in spherical harmonics, d_l = dim H_l, ν_l = (1·3⋯(l−1))/((n−1)(n+1)⋯(n+l−3)) the modulus of the multiplier of R in the even degree l.

## 2. Transport, and the relations that are linear in the law of (h,x,A)

**Lemma 1 (transport).** *For every Borel function F ≥ 0:* E_w F(ρ,y) = E_u[J·F(x, x²/h²−1)].
*Proof.* ∂K has the surface element nκ_nρ^{n−1}sec α dσ(w) at ρ(w)w, α the angle between w and the normal u; cos α = h/x, 1+y = sec²α. The Gauss map carries it to S_K = nκ_ns dσ(u). So E_wF = E_u[s·x^{1−n}cos α·F]. ∎

**Lemma 2.** *For a solution with |K| = κ_n:*
(a) E_uJ = 1, E_u[sh] = 1, E_uA = e, E_u[sh/x] = m, E_uh^{−n} ≤ 1, E_us ≥ 1, E_uh ≥ 1, E_u[h²−(x²−h²)/(n−1)] ≥ 1.
(b) *(radii of K)* E_u[(n−1)F(h)(h−A^π) − F′(h)(x²−h²)] ≥ 0,
(c) *(curvatures of K)* E_u[s{(n−1)F(x)+xF′(x)(1−h²/x²)} − (n−1)sA^{−π}hF(x)] ≥ 0,
(d) *(radii of K°)* E_u[J{(n−1)F(x)(1/x−(Ah/x)^{−π})+F′(x)(x²/h²−1)}] ≥ 0,
*for all Lipschitz functions F ≥ 0 of one variable in (b), (c), (d).*
*Proof.* (a) Lemma 1 with F = 1 and F = ρ^{n−1}; |K| = (1/n)∫h dS_K; the inequalities of Blaschke–Santaló (E h^{−n} = |K°|/κ_n), the isoperimetric inequality, Urysohn's inequality, and V(K,K,B,…,B) ≥ |K|^{2/n}κ_n^{1−2/n} (Aleksandrov–Fenchel) with V(K,K,B,…,B) = κ_nE[h²−|∇h|²/(n−1)].
(b) Δh+(n−1)h is the sum of the principal radii, s their product; so it is ≥ (n−1)s^{1/(n−1)} = (n−1)A^π. Multiply by F(h) and integrate by parts.
(c) The first variation formula for the vector field F(|X|)X on ∂K: ∫((n−1)F+F′|X_T|²/|X|)dℋ = ∫H·hF dℋ, H the sum of the principal curvatures, |X_T|² = x²−h²; and H ≥ (n−1)s^{−1/(n−1)}.
(d) q = 1/ρ is the support function of K°, so Δq+(n−1)q ≥ (n−1)f^{1/(n−1)}, f the reciprocal Gauss curvature of K° at the point with the normal w. The Gauss curvatures of K at x and of K° at the polar point have the product cos^{n+1}α, so f = (s·cos^{n+1}α)^{−1} = (Ah/x)^{−(n+1)}. Multiply by F(ρ); −⟨∇F(ρ),∇q⟩ = F′(ρ)y; use Lemma 1. ∎

Proposition 2 of `targets/busemann-petty-5-linear/constructor_A2.md` is (d) without the term (Ah/x)^{−π}.

## 3. The position, and what it gives

Let 0 < x₀ ≤ ∞ and G = min(ρ,x₀)^{n+2}, W_f = (ρ^{n+2}−x₀^{n+2})₊, λ̂ := E_wG, T := E_wW_f.

**Lemma 3.** *Every K has a volume preserving linear image with G₂ = 0.* (x₀ = ∞: the isotropic position.)
*Proof.* Let γ(t) = ∫₀^t min(τ,x₀)^{n+2}τ^{−n−1}dτ; for x₀ < ∞ it is increasing with a finite limit γ(∞). Let Φ(L) = E_w[ρ_{LK}ⁿγ(ρ_{LK})], L ∈ SL(n). Φ(L) < γ(∞). If L → ∞ in SL(n), then LK lies in slabs of width → 0, so |LK∩tB| → 0 for every t, so the part of the measure ρ_{LK}ⁿσ where ρ_{LK} ≤ t tends to 0 and Φ(L) → γ(∞). So Φ has a minimum. (For x₀ = ∞ Φ → ∞.) Let L = Id be the minimum and N symmetric with trace 0, g(t) = tⁿγ(t). ρ_{e^{tN}K}(w) = ρ_K(e^{−tN}w) with ρ_K homogeneous of degree −1; the radial part of Nw is ⟨Nw,w⟩w, and the tangential part has the divergence −n⟨Nw,w⟩ on S. So the derivative of Φ at t = 0 is E[(ρg′−ng)⟨Nw,w⟩] = E[G⟨Nw,w⟩], because ρg′−ng = ρ^{n+1}γ′ = G. It vanishes for all N. ∎

**Lemma 4.** *Let G₂ = 0, q_u² = |K|^{−1}∫_K⟨x,u⟩²dx, q₋² = λ̂/(n+2), q₊² = (λ̂+nT)/(n+2).*
(a) q₋ ≤ q_u ≤ q₊ *for all u.* (b) √3·q₋ ≤ h ≤ x ≤ ((n+1)(n+2)/2)^{1/2}q₊.
(c) *Let φ = f_u(0)q_u, f_u(0) = (κ_{n−1}m/(κ_ne))·A(u). Then 12^{−1/2} ≤ φ ≤ n/(2(n+1)(n+2))^{1/2} and t_lo(φ) ≤ h/q_u ≤ t_hi(φ), where t_lo, t_hi are the increasing functions given by the profiles (1−τx)^{n−1} and k_β^{n−1} (k_β = 1 on [0,β], linear to 0 on [β,1]) with the value φ.*
(d) *With c_j as in `constructor_A.md`, (F4):* E_wρ^{n+j} ≤ c_j(λ̂+nT)^{(j−2)/2}(λ̂+T) *for j > 2, and* E_wρ^{n+1} ≥ c₁λ̂^{1/2}.
(e) *Let λ_iso = (n+2)(det Cov K)^{1/n} be the value of λ in the isotropic position. If λ_iso ≤ Λ₀, then λ̂ ≤ Λ₀ and T ≤ (Λ₀ⁿλ̂^{1−n}−λ̂)/n.*
(f) m ≥ (λ̂+T)^{−1/2}, m ≤ 1, e ≤ 1, λ̂ ≥ (1−(n/((n+2)x₀²))T)^{(n+2)/n}; *and* e ≥ (m√λ̂/M_n)^{n/(n+1)}, M_n < √π.
(g) *If λ_iso ≤ Λ₀ < x₀², then λ̂ ≥ (1−V)^{(n+2)/n} with the largest V ∈ [0,1) such that x₀²V+(1−V)^{(n+2)/n} ≤ Λ₀. So by (e) all parameters lie in a bounded set.*
*Proof.* (a) (n+2)q_u² = nE_w[ρ^{n+2}⟨w,u⟩²] = nE[G⟨w,u⟩²]+nE[W_f⟨w,u⟩²] = λ̂+(a number in [0,nT]). (b), (c): `constructor_A.md`, (F2), (F5), Lemma 2 and the proof of Lemma 3 there (h < H′ for the flat-top density with the same f_u(0) and q_u). (d) E_wρ^{n+j} is a constant times the mean over u of |K|^{−1}∫|⟨x,u⟩|^j, which is ≤ (≥) the value for the cone with the same q_u; E_u(n+2)q_u² = λ̂+T. (e) The eigenvalues of (n+2)Cov K are ≥ λ̂, their product is λ_isoⁿ, their mean is λ̂+T; for a given product the sum is largest if n−1 of them equal λ̂. (f) Hölder's inequality 1 = Eρⁿ ≤ m^{2/3}(Eρ^{n+2})^{1/3}; Young: s h+h^{−n}/n ≥ ((n+1)/n)Aⁿ, so E Aⁿ ≤ 1; Eρⁿ1 = 1 and ρⁿ−min(ρ,x₀)ⁿ ≤ (n/((n+2)x₀²))W_f. By (c) (m/e)A√λ̂ ≤ M_n, and 1 ≤ E A^{n+1} ≤ (max A)ⁿe. (g) By minimality Φ(Id) ≤ Φ(isotropic position) ≤ ½λ_iso, since γ(t) ≤ t²/2. With V = E[ρⁿ; ρ ≥ x₀] and P(ρ ≥ x₀) ≤ V/x₀ⁿ one has Φ(Id) ≥ x₀²(½+1/n)V−x₀²V/n+½E[ρ^{n+2}; ρ < x₀] ≥ ½x₀²V+½(1−V)^{(n+2)/n}, and λ̂ ≥ E[ρ^{n+2}; ρ < x₀] ≥ (1−V)^{(n+2)/n} by Hölder's inequality. The function x₀²V+(1−V)^{(n+2)/n} is convex in V with the value x₀² > Λ₀ at V = 1. ∎

## 4. Spectral relations

Let p̂ = min(ρ,x₀)^{n−1}, v̂ = min(ρ,x₀)ⁿ, p_f = ρ^{n−1}−p̂, and let D = (D_ij) ≥ 0 be the 2×2 Gram matrix of p̂₂, v̂₂. For a ∈ ℝ³ put F = a₀p̂+a₁v̂+a₂G, D[a] = Σ_{i,j≤1}a_ia_jD_ij = ‖F₂‖².

**Lemma 5.** *If G₂ = 0:*
(E) E_w[(ρF′(ρ))²y; ρ < x₀] ≥ 4(n+2)(E F²−(E F)²) − (2n+8)D[a]; (S) E F²−(E F)² ≥ D[a].
(R) *for ε > 0:* (m/e)²·E_u(A−e)² ≤ (1+ε)[ν₄²(E p̂²−(E p̂)²)+(ν₂²−ν₄²)D₀₀] + (1+1/ε)𝒯, *with* 𝒯 ≤ κ_f·E p_f *and* 𝒯 ≤ (E p_f)²Σ_{2≤l<L}ν_l²d_l+ν_L²E p_f² (L = 4, 6, 8, …; l even). *κ_f is the bound for sup R²p_f of `busemann-petty-8-small-n/constructor_A2.md`, 6(d).*
(FK) *for x₁ > x₀ and k > 0, F = (ρ^k−x₁^k)₊:* E|∇F|² ≥ Λ(μ₁)E F², μ₁ = T/(x₁^{n+2}−x₀^{n+2}), Λ(μ) *the first Dirichlet eigenvalue of a cap of measure μ.*
(N) *for x₁ > x₀, 0 < θ < π/2, C_θ a cap of radius θ, r = √3q₋:* P_u(h ≥ x₁cos θ) and P_w(ρ ≥ r/cos(arccos(r/x₁)−θ)) *are at least* (2σ(C_θ)/μ₁)·P_w(ρ ≥ x₁).
*Proof.* (E), (S): the eigenvalues of −Δ on even harmonics are 0, 2n, 4(n+2), …, and F₂ = a₀p̂₂+a₁v̂₂. (R): (m/e)(A−e) = R(p̂−E p̂)+R(p_f−E p_f), the square of the sum of two norms, and p̂ as in `constructor_A.md`, Lemma 5. For the second bound of 𝒯: ‖f_l‖² ≤ d_l(E|f|)², since the zonal kernel of degree l is bounded by d_l. (FK): the set {ρ > x₁} has measure ≤ μ₁; Faber–Krahn inequality on the sphere. (N): if the set {ρ ≥ x₁} is empty, there is nothing to prove; its measure is ≤ μ₁. If ρ(w₀) ≥ x₁, then h(u) ≥ x₁⟨w₀,u⟩, and K contains the convex hull of rB and ±x₁w₀; both statements hold on the caps of radius θ about ±w₀. ∎

**Lemma 6.** (D) P_u(h ≥ t) ≥ P_w(ρ ≥ t) *for all t.* (G) *for κ > 0:* E_uh−E_wρ ≤ (κ/2)E_wy+(1/(2κ))E_u(x²−h²). (L) *for x₁ > x₀, θ > 0, μ₁ as in (FK), β the radius of a cap of measure μ₁:* P_u(h ≥ x₁cos θ) and P_w(ρ ≥ r/cos(arccos(r/x₁)−θ)) *are at least* (σ(C_{β+θ})/μ₁)·P_w(ρ ≥ x₁).
*Proof.* (D) ρ(v) ≤ h(v) for every v ∈ S. (G) ⟨∇log ρ,∇log h⟩ ≥ 1−ρ/h at almost every v (`targets/busemann-petty-5-linear`, (3.1)); multiply by h: h−ρ ≤ ⟨∇log ρ,∇h⟩. (L) Lévy's isoperimetric inequality for the θ-neighbourhood of {ρ ≥ x₁}; μ ↦ σ(C_{β(μ)+θ}) is concave, because its derivative is (sin(β+θ)/sin β)^{n−2}, a decreasing function of β; so on [0,μ₁] it is at least its chord through the origin. ∎

By Lemma 1 all means over w in Section 4 are means over u with the weight J. **So all relations are linear in the law of (h,x,A) and in D**, except for the terms (E F)², e², m², which are products of parameters.

## 5. Certificates

A *cell* is a product of intervals for (λ̂,T,m,e). In a cell the products are replaced by linear bounds in the right direction: a square t², t ∈ [t₁,t₂], is ≤ (t₁+t₂)t−t₁t₂ and ≥ 2t₀t−t₀². So every relation becomes E_uφ_k + ⟨c_k,D⟩ ≤ b_k with explicit functions φ_k(h,x,A), matrices c_k and numbers b_k. Let 𝒟 be the domain of all (h,x,A) that satisfy Lemma 4 (b), (c) for some parameters of the cell.

> **Theorem 1 (certificate principle, all n ≥ 3).** Let numbers y_k ≥ 0 be given such that the matrix Σy_kc_k is positive semidefinite and
> Ψ(h,x,A) := Σ_ky_kφ_k(h,x,A) > Σ_ky_kb_k for all (h,x,A) ∈ 𝒟.
> Then no solution of Problem 8 with |K| = κ_n, in the position of Lemma 3, has its parameters in the cell.

*Proof.* Otherwise Σy_kb_k ≥ E_uΨ+⟨Σy_kc_k,D⟩ > Σy_kb_k, as D ≥ 0. ∎

*Two stages.* Stage 1: x₀ = ∞ (then T = 0, λ̂ = λ_iso ∈ [1,(n+2)/3]); it is used to prove λ_iso < Λ₀. Stage 2: x₀ < ∞ with x₀² > Λ₀; then all parameters are in a bounded set by Lemma 4 (e)–(g). (In the experiments x₀ = 1.3, so Λ₀ < 1.69; for n = 7, 8 a slightly larger x₀ has to be taken, or a smaller Λ₀.)

*Verification.* s = A^{n+1} enters linearly in all terms except A^π, A^{−π}; J-terms are s times functions of (h,x). So for fixed (h,x) Ψ is an elementary function of A, and the check is essentially two-dimensional.

*Near the ball* Ψ−Σy_kb_k must vanish at h = x = A = 1. As m ≤ 1, e ≤ 1 and, for T = 0, λ̂ ≥ 1, one has (1−m)² ≤ δ(1−m) etc. for parameters within δ of 1, so the relations stay linear without cells, and one needs Ψ ≥ ε·(quadratic distance) as in `constructor_A.md`, 5(b). This has not been done. (The local theorem, `volume-product-global/constructor_A5.md`, Theorem 10, needs max ρ/min ρ ≤ 1+ε_n; parameters close to 1 do not give this directly.)

## 6. Numerical results (floating point; not a proof)

`code_A2/p8_transport.py` sets up the programme for a cell: about 200 fixed rows (hinge functions for F in Lemma 2, several x₁, θ, ε, L in Lemmas 5 and 6); the relations (E), (S), D ≥ 0 are added as cutting planes for the most violated a ∈ ℝ³; columns are generated. `code_A2/run_cover.py` divides the parameter set.

A cell is called *closed* if on the grid Ψ > Σy_kb_k + 2·10⁻⁴ (all rows scaled to size about 1, Σy_k ≤ 1). Grid: 24 values each for h and x, 22 for A, and more near 1. Everything ran on one core; all numbers are in `code_A2/cover_results.txt`.

| n | stage | parameters covered | cells | closed | not closed |
|---|---|---|---|---|---|
| 6 | 1 | 1.34 ≤ λ_iso ≤ 8/3 | 432 programmes | 376 | 0 |
| 6 | 2, Λ₀ = 1.34 | 1.10 ≤ λ̂ ≤ 1.34, all T, m, e | 418 | 401 | 0 |
| 7 | 1 | 1.70 ≤ λ_iso ≤ 3 | 378 | 365 | 0 |
| 7 | 2, Λ₀ = 1.70 | λ̂ in [1.58,1.70], [1.30,1.32], [1.16,1.18] | 470 | 467 | 0 |
| 8 | 1 | 1.98 ≤ λ_iso ≤ 10/3 | 374 | 371 | 0 |
| 8 | 2, Λ₀ = 1.86 | λ̂ in [1.80,1.86], [1.40,1.42] | 288 | 288 | 0 |

(The difference between programmes and closed cells is the number of cells that were divided. The table is for 0.6 ≤ e ≤ 1. For n = 6 the cells with 0.4 ≤ e ≤ 0.6 were closed in a separate run, 352 of 352; smaller e is impossible in this range by Lemma 4 (f). For n = 7, 8 smaller e was not run.) So for n = 6 the whole parameter set with λ̂ ≥ 1.10 is covered on the grid. **Not covered: λ̂ < 1.10.** By Lemma 4 (g) this means about 0.25 ≤ λ̂ < 1.10 for Λ₀ = 1.34, with T up to Λ₀⁶λ̂^{−5}/6. Short tests at λ̂ = 0.7, 0.9, 0.98 (n = 6) closed only 4 of 11, 2 of 10 and 0 of 8 cells before the time ran out: heavy tails are the hard case for this version. For n = 7 and n = 8 stage 2 was only sampled, because of the time; no slab that was finished had a cell that could not be closed. The unfinished ones: n = 6, λ̂ in [1.08,1.10]; n = 7, [1.56,1.58]; n = 8, [1.20,1.22] and stage 1 between 1.86 and 1.98.

*Closer to the ball, n = 6, weaker evidence.* An older run (criterion 10⁻⁷ instead of 2·10⁻⁴, coarser grid, without Lemma 6, Λ₀ = 1.16) closed all cells with 1.02 ≤ λ̂ ≤ 1.16. But on a finer grid 3 of 84 of its cells with λ̂ ≥ 1.04 and 6 of 75 cells of its stage 1 were no longer closed, all with a margin below 3·10⁻⁵; and for λ̂ ≤ 1.005, T ≈ 0.09 cells stayed open. For the runs in the table 45 of 47 cells of a sample (n = 6, stage 2) reached the margin again on a grid with 36 and 34 values; the median margin was 0.006.

*Why stage 2.* In the isotropic position a small set of far points (ρ ≈ 2) can hide a part of degree 2 of the bulk of the body, because ρ^{n+2} is large there. This costs a factor of 2–3 in (R). In the position of Lemma 3 with x₀ = 1.3 this effect is absent. In the isotropic position alone the programme fails for n = 6 at λ_iso ≈ 1.12–1.14, for n = 7 at about 1.1–1.25, for n = 8 at about 1.74.

*Checks of the relations themselves.* `code_A2/check_rows.py` (`check_rows.txt`): for ellipsoids of revolution (which are solutions) and for h = 1+ε·(zonal harmonic of degree 4 or 6) in ℝ⁶, ℝ⁷, ℝ⁸, all rows that do not use the position hold, with violations below 10⁻⁹. `code_A2/check_sym.py` (`check_sym.txt`): for three bodies with the symmetries of the cube in ℝ⁶ and in ℝ⁸ (all parts of degree 2 vanish), which are not solutions, all rows and all cutting planes hold within the Monte Carlo error (one row of one body was 4.3 standard errors above its bound with 4·10⁵ samples; with 1.5·10⁶ samples and three seeds no row was more than 1.7 above); only (R), the relation that uses the equation (1.1), is violated, as it must be.

*An error that was found.* In a first version numerical failures of the solver were counted as closed cells; this gave a false covering for n = 6, 7, 8. The numbers above are from the corrected program.

## 7. How this scales with n

Put h = 1+H/n, x²/h²−1 = Z/n, A = 1+α/n. For fixed H, Z, α and n → ∞ all rows have limits: s → e^α, ρ^{n−1} → e^{H+Z/2}, J → e^{α−H−Z/2}; Lemma 2 (b) becomes E[F(H)(H−α)−F′(H)Z] ≥ 0; the eigenvalue of −Δ/n in degree l tends to l, so the spectral gaps become 2 and 4 (Gaussian space). Only (R) keeps a power of n: n²E(A−e)² ≤ (9/n²)E p̂²+…, so in the limit A is constant as soon as E p̂² is bounded, and then H is constant by the uniqueness in Minkowski's problem. So **the programme has a formal limit, and the only relation that uses the equation gets stronger by the factor 1/n²**. What does not scale is the a priori information: ρ ranges over an interval [√3q₋,√(n/2)], and bounds for E p̂² and T that do not depend on n have to come from Stage 1. In the numbers this is visible only in part: the bound that stage 1 reaches gets worse with n (about 1.14, 1.25, 1.8 for n = 6, 7, 8), while stage 2 closed with cells of the same size for n = 6, 7, 8 (32–96 cells for a slab of width 0.02). **I see no obstruction in stage 2 for these n, but no uniform argument either;** the truncation level x₀ should probably depend on n (x₀−1 of order 1/n in the limit), and this was not tested.

## 8. What is missing for a proof, in the order of difficulty

1. *Interval arithmetic for Theorem 1:* write out the multipliers with a margin (the search now stops at the first certificate on the grid), and verify Ψ > Σy_kb_k on 𝒟. Routine for the cells in the table; three variables, about 800 cells for n = 6.
2. *The part λ̂ < 1.10* for n = 6. It has two pieces: the ball itself (T → 0: a certificate with a double zero, Section 5), and bodies with a tail, 0.25 ≤ λ̂ < 1.10. The laws that remain have a round bulk and a moderately far tail (for example ρ ≈ 1.4–1.5 on a set of measure 0.005). Stage 1 down to Λ₀ ≈ 1.15 reduces T and is feasible for n = 6. A second truncation level, or relations between ρ(v), h(v) and A(v) at the same point v (as in the programme for Problem 5), should help; only (D) and (G) of Lemma 6 were used so far.
3. *n = 7, 8:* finish stage 2 (about 40 slabs of 20–60 seconds each), then 1 and 2. This is only worth while after 2 is solved for n = 6.

## 9. Claim ledger

| item | status |
|---|---|
| Lemmas 1–6, Theorem 1 | [proved], all n ≥ 3 (used: smoothness of solutions, Blaschke–Santaló, Aleksandrov–Fenchel, Brunn–Minkowski, Faber–Krahn on the sphere, Funk–Hecke) |
| Section 6 | [numerical] |
| Section 7 | [formal] |
| Problem 8 for n ≥ 6 | not proved here |

**Literature.** The relations (a)–(d) are standard inequalities of convex geometry written at the normals; the identity for the product of the Gauss curvatures of polar bodies is classical. The use of all of them in one linear programme, and Lemma 3 for x₀ < ∞: NEW AS FAR AS WE CAN TELL (no separate search was made for this file). The idea to combine diagonal quadratic relations with pointwise inequalities by duality is that of `targets/busemann-petty-5-linear/constructor_A2.md`; cells for the tail and Faber–Krahn come from `targets/busemann-petty-8-small-n/constructor_A2.md`.

**What an auditor should attack.** Lemma 2 (c), (d) (signs; the exponent of cos α); Lemma 3 (existence of the minimum, the divergence −n⟨Nw,w⟩); Lemma 4 (a), (e); Lemma 5 (R) for x₀ < ∞ (the tail also has a part of degree 2, which is inside 𝒯); the direction of the linear bounds in Section 5.
