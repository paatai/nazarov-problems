Curated by Paata Ivanisvili

# N162: hostile audit of `constructor_A.md` (md5 68dcd414f313483fe4bb28aafc45578a)

Started Tuesday 29 December 2026, 15:18 PT. Not read: `constructor_A2.md`, `blind_reconstruction_*`.

STATUS OF THIS FILE: final version (two passes over all sections 1–9 of the proof).

## 0. Verdicts (final)

| Claim | Verdict |
|---|---|
| Theorem 4 | VALID (cosmetic remarks only) |
| Corollary 5 | VALID |
| Theorem 1 | VALID |
| Theorem 1′ | VALID |
| Corollary 2 | VALID |
| Theorem 3 | VALID |
| Theorem 6 | VALID |

## 1. Theorem 4 and Corollary 5

First pass: no gap found. Order of the constants: τ → c_τ (small: 9c_τ ≤ 2, 32e·c_τ ≤ τ, and 4(n+1)δ ≤ d/(8e)) → δ = c_τ d n^{−3} → C_1 absolute, L = C_1(H+1), where H is a finite number that belongs to (K, sequence, n, d) → k → stage radii r(z). No constant depends on K.

| Step | What I checked | Result |
|---|---|---|
| Setting | K regular, diam K = 1, 0 ∈ K, so K ⊂ D̄(0,1); g continuous on ℂ, Δg = 2πμ; l ≥ log 2e > 1 | ok |
| (9.1) | Bernstein–Walsh on B(x,d) (dist ≤ d ≤ 2d), Schwarz lemma, 2e·8δ/d ≤ τ/2; gives \|x_i−x_j\| ≥ 8δ, strict after making c_τ a little smaller | ok (cosmetic) |
| H finite | h_m continuous off the nodes, finite limit at ∞, finitely many m | ok; needed at the end, where one divides by (H+1)^{1/2} |
| Step 0 | maximum principle for h_m on ℂ̂ minus the open δ-discs (disjoint, contain all negative mass), minimum principle for log\|w_m/(·−x_i)\| in B(x_i,3δ): h_m(z) ≤ 1+log 3+h_m(z_0) | ok |
| (9.2) | Δ(h_s−h_t) = 2π(ν_t−ν_s−(t−s)μ); ∫_{B(z,3r)}h_m ≤ 9πr²H+nπδ²/2, since h_m+log(\|·−x_i\|/δ) is subharmonic in B(x_i,δ); valid for all z ∈ ℂ, r ≥ r_*/8, nodes anywhere in K | ok, C_1 absolute |
| (9.3) | Jensen formula for g about a ∈ K, g(a) = 0; B(z,ϱ) ⊂ B(a,2d/e) | ok |
| (9.4) | see Section 5.1 (own derivation); X_{j−1} ≠ X_j has probability ≤ G_j(z_0)/log 7; X_j has distance ≥ 7δ from the zeros of w_j, so all expectations are finite; j = 0 and x_0 arbitrary are covered (w_0 = 1) | ok |
| (9.5) | γ_j−γ_{j−1} = ∫G_{W_j}(·,z)dω, Harnack factor 1/3 in B(x_j,2δ), G_{W_j}(·,x_j) ≤ log(3/δ²) on the δ-circle, γ_{m−1} ≤ log(9/δ), γ_{−1} ≥ log δ | ok, needs only \|z\| ≤ 2 and distance ≥ 2δ |
| Step 4 (a), (b) | windows J_k = [m−2^{k+1}+1, m−2^k] ∩ [0,∞), J_{k−1} complete if J_k ≠ ∅; radii r(z)/4 and ϱ ↓ r(z) are ≥ r_*/8 | ok |
| Stage decomposition | strong Markov formula for G_{W_j}, x_j ∈ D_z or G_{W_j∩D_z}(z,x_j) = 0; Z_i has distance ≥ 2δ from all nodes and ζ, so (9.5) is applicable at every Z_i; the remainder tends to 0 | ok (R(z) should be chosen measurably, e.g. the smallest admissible radius; cosmetic) |
| (9.6) | see Section 5.1; F(s) = s(2Λ_1−s) is C¹ and concave on [0,∞) after the constant extension; D_z ⊂ {\|w\| < 3}; exterior stages by Jensen | ok, bound (2^{12}Λ_1²+8)·2 |
| Step 5 | ≤ log_2n+1 blocks, each ≤ Cl·(3L+2)^{1/2}·Cl²; H+1 ≤ C l⁴(H+1)^{1/2} | ok, H ≤ Cl⁸ |
| Parts 1–3 | minimum principle for w_n/(·−x_k) in B(x_k,δ); \|\|w_n/(·−x_k)\|\|_K ≤ eδ^{−1}\|\|w_n\|\|_K; Λ_n ≤ n e^{1+H} | ok |
| Corollary 5 | d = ½(nA)^{−1/b} gives nG(d) ≤ 1, l ≤ C(A,b)log n for n ≥ 3 | ok |

## 2. Theorem 1

Order of the constants in the proof of Theorem 1: Γ (after scaling to diam K = 1) → κ, c_κ, C_κ (absolute) → r_c → λ̃, η̃, c′, C_5, ε_0, (λ_c,η_c) → ρ_1 → Λ_*, η_*, c_* → c_2 (c_2²Λ_* ≤ 1/100) → (λ_c,η_c) for the vertex states with ε_0 = c_c/4 → r_* → c_7, s_0, s_1 → c_6 → c_1 (Δ_n = c_1τn^{−2}, now also small against r_c, ρ_1, r_*, side lengths) → n, m, k. Everything after c_1 depends on n only through log(1/Δ_n), log(1/δ) ≤ C(1+ℓ)log n. So the final exponent C(1+ℓ)² does not depend on n, m, k.

### 2.1 Sections 1–4 of the proof (Lemmas 1–7)

| Step | What I checked | Result |
|---|---|---|
| Topology | Γ = ∂Ω, so polygons lie outside each other and arcs outside the polygons; sector S_p ⊂ Ω of opening θ_p ≥ π at every p ∈ Γ (this is where convexity enters) | ok |
| (1.1), (1.2) | g ≤ C dist^{1/2} (Beurling), Cauchy estimate on discs of radius n^{−2} | ok |
| Lemma 1 | all three parts recomputed; e^κ−1 = 0.2214, log = −1.5078, 0.286e^{−0.4} = 0.1917 > 0.19; (5log 4+1) = 7.93 < 10 | ok |
| Lemma 2 | \|te_2−Ae_1\|² = (t+A)²−2χtA; cases t ≥ A, t < A; end point: −1.508 < −1.2214 | ok |
| Lemma 3 (Hopf) | (a) boundary liminf by the nearest point Y′; u(Y′) finite; no atoms, since u ≥ 0 on Γ; (b) Harnack in D(iR/4,R/4), exponent π/θ_p ≤ 1; (c) Poisson kernel ≤ 3, Jensen mean, κ_p(2r) → 0 | ok |
| Lemma 4 (duality) | continuity of f_{λ,η} at p for η > 0 (also for Y = p); separation from the open cone of strictly negative functions gives ξ_η ≥ 0; weak-* limit with the monotone family k_{Y,η}; f_0 ∈ C(Γ) | ok |
| Lemma 5 (cone) | values at ∞_i; ξ_i = 0 from u(te_j) = o(t) and the independence of e_1, e_2; concavity argument in the sector 2π−ω (z_1+z_2 ≥ Z recomputed); growth argument in the sector ω (means of A_1 over [T,2T] are o(T), Phragmén–Lindelöf with π/ω > 1); step 3 works in either component, since p is an interior point of a ray | ok; no convexity is used here |
| Lemma 6 | −ψ ≤ ε_0/\|x−c\| on [r_c/2,r_c]: the affine function has a steeper slope than the tangent of ε_0/r at r_c/2 | ok; uses θ_c ≥ π |
| Lemma 7 | (a) both cases recomputed, order of constants: angle at c → λ̃,η̃,c′,r̃ → C_5 → ε_0 → (λ_c,η_c) → ρ_1 → η_*,c_*; (b) compactness in y on {ρ(y) ≥ ρ_1} with the kernel multiplied by \|x−y\| | ok, constants depend only on Γ |

### 2.2 Sections 5–7 of the proof

| Step | What I checked | Result |
|---|---|---|
| Good points | at most n intervals of length 2δ on a segment, 2nδ = 2c_6δ_2; the set of good points is compact and h_m is continuous there, so H_m is an attained finite maximum | ok |
| (5.4) | x ∉ I_y: ab/(2t²) (Lemma 1(iii)) against −ab/t² from (4.1); x ∈ I_y: −0.98c_κ+c_κ/4 < 0, uses a, b ≤ ρ | ok |
| Monotonicity, slack | derivative of (1−ab\|λ\|)a/(a+b) recomputed; worst ratio 0.9012/0.98 = 0.92; coinciding atoms (λ′ may charge −a or b) do no harm, since the inequality is needed atom by atom only off x_j | ok |
| (5.6) | corner and end point; for \|x−c\| ≥ r_c only Lemma 2(iii) and N ≤ −Q are used | ok |
| Lemma 8 | V_j is finite on supp π_j and on supp π_{j+1}: π_m charges good points only, later atoms are x_i, i ≥ j; at a switch the loss is \|ν\|(max V_j−V_j(x_j)) ≤ ℓ; j = 0 is never a switch, so x_0 is arbitrary | ok; this is the only place where the τ-Leja property enters |
| Prop. 9 | first state (1−s)π_{a_0,b_0}+sδ_X has non-positive cost off J, since s\|X−y\| ≤ 0.8c_*c_2²ρ (< 0.931c_*c_2²ρ); switch costs telescope to 3C_κlog(1/d); N_s ≤ 2κ^{−1}log(1/d) | ok |
| Prop. 10 | r = min(r_*,\|X−c\|), \|X−c\| ≤ r/r_*; ε_0 ≥ 0.495r; E_c has at most two elements; the comparison of z with c costs ≤ 2/(25n) per node | ok |
| Exact place of the "supremum only" step | ∫h_mdπ_m ≤ (1−s)H_m+sh_m(X): the far references Y′ and the near references enter only through h_m ≤ H_m; nothing else about them is used. X = ζ gives h_m(X) = 0 | ok, this is legitimate, because (6.3) is an inequality for h_m(y) with y the maximum point |
| Prop. 11 | the three cases exhaust all positions of (y,ζ), including y = z, ζ within δ_2 of c, y ∈ V | ok |
| Part 1 | gives even \|w_n(z)\| ≥ C^{−1}n^{−C}min(1,dist)\|\|w_n\|\|_K | ok |
| Part 2 | three cases for x_k; k = 0 with x_0 inside a polygon by harmonic measure, ω(D(x_i,s)) ≤ C(s/Δ_n)^{1/2}, δ/Δ_n = c_6/(100n²) | ok |
| Part 3 | ∫V_ndμ = n log cap K, since g = 0 on K; δ^{1/2} ≤ Cn^{−2} | ok |

So Theorem 1 stands. No use of n → ∞, of a subsequence or of a limit measure.

## 3. Theorem 1′, Corollary 2, Theorem 3, Theorem 6

### 3.1 Theorem 1′ and Corollary 2 (Section 7′)

| Step | What I checked | Result |
|---|---|---|
| (7.2), (a), (b) | Poisson–Jensen in D; h_j ≥ 0 on ∂D ⊂ K; in (a) take the node of S with the largest index (it is ≥ 1 if S has two nodes); (b) Chebyshev, for ℓ = 0 there are no interior nodes with j ≥ 1 | ok |
| Switches of the second kind | s ∈ 𝒢_j is not a node x_i, i < j, so V_i(s) is finite for all i ≤ j; loss ≤ λ_0ℓ | ok |
| y ∉ ∂D | Φ harmonic in D, ≤ 0 on ∂D (∂D does not meet J_{a,b}) | ok |
| (7.3), (7.4) | recomputed: ∫_{\|s\|<t/2}N^+ds ≤ C/ρ (the term ρ^{−1}∫log(2/s)ds ≤ C(1+log(1/ρ)) ≤ C/ρ); density of ω_x on I_y ∩ D(0,t/2) ≤ C√c_8/t; ω_x(∂D∖P_1) ≤ C√c_8 | ok |
| (A) | without a switch a, b ≤ 2t, cost ≤ C also for t ≥ ρ; number of such nodes per dyadic t: dist(·,∂D) is concave in the convex D, so two such points have bounded hyperbolic distance | ok |
| (B1), (B2) | constants: 0.98·0.055 > (1+C√c_8)·0.0475; e^{0.23}+log(e^{0.23}−1) = −0.094; e^{−0.46} = 0.631; the inequality αp_1+βp_2−u ≤ 16u·ab/(ξ(ξ+a)) in both cases a ≤ ξ, a > ξ; 1.011e^{−κ_1} < e^{−κ} | ok |
| Vertices (A), (B), (C) | density of ω_x at a corner ≤ C\|s\|^{π/ω_c−1}, integrable against 1/\|s\| because ω_c < π; \|x−Ae_1\| ≤ \|te_2−Ae_1\| for x in the sector | ok |
| End of the proof | sum of G_D(x_k,x_j) by hyperbolic separation ≤ C(1+ℓ)(ℓ+log n) | ok |
| Corollary 2 | τ = 1; all listed sets are in class (P); starting point x_0 anywhere in K is covered (0 ∈ E, last case of Part 2) | ok |

### 3.2 Theorem 3 (Section 8)

| Step | What I checked | Result |
|---|---|---|
| Class (S), I_y | two C^{1,1} arcs that meet with ω = π form one C^{1,1} side, so "corner" is well defined; chord-arc inequality \|γ(s)−γ(s′)\| ≥ c\|s−s′\| for \|t\| ≤ \|I\|/2 also for a closed curve with exactly one corner | ok |
| 8.1 | exterior touching disc at non-vertices, exterior straight sector of opening > π at convex corners and at end points; Lemma 3 (a), (c) and Lemma 4 hold for any compact Γ | ok |
| (8.1) | r = log\|P\|, P(σ) = ∫_0^1γ′(s_0+σ+θ(t−σ))dθ; P′ is bounded and Lipschitz with constant C/\|t\| for \|σ\| ≤ \|t\|/2 (γ″ ∈ L^∞ only); Σπ_iσ_i = 0, Σπ_iσ_i² = ab | ok |
| (8.2) | first-order term O(ab)/\|x−y\| ≤ O(ab)/\|x−y\|² | ok |
| (8.3) | \|1−z_0\| ≥ c·max(1,\|z_0\|) since arg z_0 = ±ω_c ≠ 0; error ≤ 2CαA = 2Cε | ok; here ω_c > 0 (no cusps) is needed |
| (8.4), ρ ≥ ρ_1 | B_y ≥ A_y, continuity of ψ_y at the ends of I_y (χ_y = 1), limit −c_κ/(8ρ)+2C_γ ≤ −c_κ/(16ρ) by the choice of ρ_max | ok |
| (8.4), ρ < ρ_1 | s ≤ R by perturbation of (3.2); s ≥ R by the first moments ∫(η̃−(Y−p)·e_i)dλ̃ ≤ −c′ (limit of (3.2) at ∞_i) and \|A−B\| ≤ \|A\|−w·B+\|B\|²/(2\|A\|); order: λ̃ (depends on ω_c, C_8) → R, r_c → C_5 → ε_0 → λ_c → ρ_1 | ok, r_c may be chosen after λ̃, because λ̃ does not depend on r_c |
| 8.5, 8.6 | the errors C_γmin(a,b), Cε in the switching sets are geometric sums; outside they are absorbed by −C_γ/t and by c_c/2 | ok |

### 3.3 Theorem 6 (Section 8′)

| Step | What I checked | Result |
|---|---|---|
| Reduction | F = ∂Ω; a closed curve Γ_i ⊂ F has all other components that meet F outside; a closed curve not contained in F is cut to an arc; after this Γ∖F ⊂ Ω, so K ∩ Γ = F | ok |
| h_m with mg | Ṽ_j = V_j−jg ≤ M_j on all of ℂ, Ṽ_j(x_j) ≥ M_j−ℓ on F; so initial references may be any good points of Γ, no node near them is needed | ok; this answers the question "nodes near every point at every scale": it is not needed |
| (8.5) | maximum principle, H_m attained at distance δ from a node | ok |
| (8.6), Cases 1–3 | the nearest vertex c is in F if ρ_1 is small (depends on F); X_c exists because F has no isolated points (g continuous); base points X near F, not in F, are allowed in (6.3), since the costs are computed on Γ | ok, C depends on K |
| x_0 ∉ F | x_0 in the interior of a closed curve Γ_i ⊂ F | ok |
| (e) | maximum principle in D(x_i,δ), μ(D(x,r)) ≤ Cr^b | ok |


## 4. Issues (fatal / to be fixed / cosmetic) with fixes

Fatal: none. To be fixed: none.
Cosmetic (the statements and the logic do not depend on them):
1. (9.1): the argument gives |x_i−x_j| ≥ 8δ. For the strict inequality take c_τ so small that |w_j| ≥ (τ/2)‖w_j‖_K on B(x_j,9δ).
2. Section 9, stages: R(z) should be a measurable function of z. Take the smallest R ∈ [r(z)/8,r(z)/4] such that ∂B(z,R) has distance ≥ 2δ from the finitely many points ζ, x_i. Since r is 1-Lipschitz and the set of admissible (z,R) is closed, this R(z) is lower semicontinuous.
3. Section 9, Step 2: the case |z_0−ζ| < 2δ does not occur, since |ζ−x_{i_0}| > 8δ and |z_0−x_{i_0}| = 3δ. Harmless.
4. Section 9, proof of (9.6): the case distinction p_h ≤ 1/8, p_h > 1/8 can be dropped, see 5.1(iii).
5. Section 15 (proposed sheet text), first item: write "that meet at angles in (0,π]" instead of "(0,π)". As it stands, a closed C^{1,1} curve without corners, cut into arcs, is formally excluded, although Theorem 3 covers it (two C^{1,1} arcs that meet at the angle π form one C^{1,1} arc).
6. Section 8′, Reduction: replace "by scaling that diam Γ = 1" by "by scaling that diam Γ ≤ 1 and all sides have length ≤ 1, as in Section 8" (a C^{1,1} side can be longer than diam Γ; 8.2 and 8.4 use |t| ≤ 1). Only "distances ≤ 1" and "|t| ≤ 1" are used, so nothing else changes.
7. Constants: the exponent in Theorem 1 is finite but enormous (|λ| contains a factor 2^{k_0}, see 5.2). The text says so in Section 11; a paper should repeat that no explicit exponent is claimed.

Quoted facts. (i) Uniformly perfect ⇒ Hölder: quoted as in Andrievskii–Nazarov from Carleson–Totik, pp. 562–563. Short proof: by Pommerenke (1979) cap(F ∩ D̄(a,r)) ≥ c_1r for a ∈ F, 0 < r ≤ diam F; so from every point of D(a,r/2) ∩ Ω the harmonic measure of F in D(a,r) ∩ Ω is ≥ q > 0, max_{D(a,r/2)}g ≤ (1−q)max_{D(a,r)}g, and iteration gives g ≤ A dist^b with A, b depending only on the constant of uniform perfectness (diam K = 1). (ii) The parts of the sheet that are used in Section 9 (window estimate, representation of h_m by harmonic measure, ΣG_j² ≤ C log²n) were proved again in Sections 1 and 5.1 here for arbitrary regular K; the doubling hypothesis of the sheet is not used in any of them. (iii) Beurling's projection theorem and g ≤ C dist^{1/2} for continua: standard, used correctly (every component of Γ is a continuum of positive diameter).

## 5. The points that decide the validity, own derivations

### 5.1 Theorem 4: why no doubling is needed (own derivation of (9.4), (9.5), (9.6))

Let p_* = ζ and let the later nodes x_i (j < i < m) be the centres of closed δ-discs; W_j is the complement of these discs in the sphere, z_0 ∈ W_{−1}.

*(i) The cost.* Put u_j(z) := E_z log|X_j−x_j|, the harmonic function in W_j with boundary values log|·−x_j|. The function log|z−x_j|+G_{W_j}(z,x_j)−G_{W_j}(z,∞)−u_j(z) is bounded, harmonic in W_j (the singularities at x_j and at ∞ cancel) and 0 on ∂W_j. So u_j(z_0) ≤ log|z_0−x_j|+G_j(z_0). Going from W_j to W_{j−1} changes the exit point only if the path meets the disc about x_j before it leaves W_j; the probability of this is ≤ G_j(z_0)/log 7. If it happens, log|w_j| changes from at most log‖w_j‖+1 to at least log‖w_j‖−log(2/τ). So
 log‖w_m‖−log 2 ≤ E log|w_m(X_{m−1})| = Σ_{j<m}{E log|X_j−x_j| + E[log|w_j(X_j)|−log|w_j(X_{j−1})|]} ≤ log|w_m(z_0)| + Σ_{j<m}(2+log(2/τ))G_j(z_0),
where for j = 0 the second bracket is absent (w_0 = 1). This is (9.4). Nothing is assumed about the position of the nodes relative to ∂K, and x_0 is arbitrary.

*(ii) Squares.* If ω_j is the probability that the path from z meets the disc about x_j before it leaves W_j, then γ_j−γ_{j−1} ≥ ω_j·min_{|w−x_j|=δ}G_{W_j}(w,z) ≥ ω_jG_j(z)/3 and G_j(z) ≤ ω_j·max_{|w−x_j|=δ}G_{W_j}(w,x_j) ≤ ω_jlog(3/δ²). Hence ΣG_j(z)² ≤ 3log(3/δ²)(γ_{m−1}−γ_{−1}) ≤ 3log(3/δ²)log(9/δ²). It holds with the same constant at every z with |z| ≤ 2 and distance ≥ 2δ from all centres. This uniformity in z is what makes the restart of the path possible.

*(iii) Number of stages.* Let 𝒯 be a finite set in the closed unit disc, U the complement of the closed δ-discs about 𝒯, and let r(·) be a function such that dist(z,𝒯) ≤ 3r(z) ≤ 9 for |z| ≤ 2. From z the path runs until it leaves B(z,R), R ∈ [r/8,r/4]. Let a be a point of 𝒯 nearest to z and s = log(|w−a|/δ). The function F(s) = 2Λs−s² (s ≤ Λ := log(4/δ)), F = Λ² (s ≥ Λ) is C¹, concave, nondecreasing. In B(z,R) one has |w−a| ≤ 13r/4, ½Δ(F∘s) = −|w−a|^{−2} ≤ −(4r)^{−2}, and the mean time in B(z,R)∩U is ≥ R²/2−p·R²/2, where p is the probability to leave U before the end of the stage. So the mean of min_{a∈𝒯}F(log(|w−a|/δ)) goes down by at least R²(1−p)/(32r²) ≥ (1−p)/2^{11} in every stage, and it starts at ≤ Λ². Therefore E Σ_i(1−p_i) ≤ 2^{11}Λ² and E Σ_ip_i ≤ 1 (the events "U is left in stage i" are disjoint), so the mean number of interior stages is ≤ 2^{11}Λ²+1. (This is a shorter form of the argument in the text: the case distinction p ≤ 1/8, p > 1/8 is not needed.) The stages in |w| > 3/2 do not increase the mean (Jensen, log|·−a| is superharmonic there including ∞) and alternate with interior ones.
The only input is dist(z,𝒯) ≤ 3r(z). Here 𝒯 = {x_i: i ∈ J_{k−1}}, and r(z) is the radius at which the window estimate (9.2) produces one node of J_{k−1} but at most 3L+2 nodes of J_k in B(z,r(z)/4). So the ratio "few nodes of J_k in the stage / one node of J_{k−1} within a comparable distance" holds at every point z for every measure μ, and the constant does not see K. The hypothesis on K enters only through nG(d) ≤ 1.

*(iv) Closing.* Σ_{j∈J_k}G_j(z_0) ≤ (3L+2)^{1/2}·max_z(ΣG_j(z)²)^{1/2}·E#stages ≤ C l³(L+1)^{1/2}; at most log_2n+1 blocks; L = C_1(H+1); H < ∞. So H+1 ≤ C(τ)l⁴(H+1)^{1/2}. There is no induction and no starting value: H is one finite number for fixed (K,sequence,n,d), and the inequality is applied once.

### 5.2 Theorem 1: the far measure λ exists (independent, constructive proof of Lemmas 4 and 5; no Hahn–Banach, no Lemma 3)

*(a) Compact Γ (Lemma 4, hence Lemma 6 and Lemma 7(b)).* Let p ∈ Γ. Because Ω contains a sector of opening θ_p ≥ π at p (a touching disc for a curved side), there are a unit vector e and h_0, c_0 > 0 such that for 0 < h ≤ h_0 the points q_h^± = p±he are not on Γ and g(q_h^+)+g(q_h^−) ≥ c_0h, where g := 0 in the bounded components (e = normal at a point of a side; at a convex corner or an end point both q_h^± lie in Ω; g(q) ≥ c h^{π/θ_p} ≥ ch). *This is the only place where θ_p ≥ π is used. At a re-entrant corner (θ_p < π) no such e exists: g(p+he) ≤ Ch^{π/θ_p} = o(h) in every direction.* Let ω_q be harmonic measure on Γ of the component of ℂ̂∖Γ that contains q. For x ∈ Γ
 ∫log|x−Y|dω_q(Y) = log|x−q|−g(q)
(for x′ in the component, log|·−x′|+G(·,x′)−g is bounded and harmonic; let x′ → x and use ω_q(D(x,s)) ≤ C_qs^{1/2}, which makes the potential continuous). With λ_h := ½(ω_{q_h^+}+ω_{q_h^−}), T = |x−p|, z = he/(x−p):
 ∫log(|x−Y|/T)dλ_h(Y) = ½log|1−z²|−½(g(q_h^+)+g(q_h^−)) ≤ ½log(1+h²/T²)−½c_0h.
The first-order terms cancel for every x, on whatever side it lies. Put h_k = 2^{−k}h_0 and λ := (M/k_0)Σ_{k=1}^{k_0}h_k^{−1}λ_{h_k}. Since Σ_kh_k^{−1}·½log(1+h_k²/T²) ≤ 4/T,
 N(x) = ∫log(|x−Y|/|x−p|)dλ(Y) ≤ 4M/(k_0T)−½c_0M for all x ∈ Γ∖{p}. (E1)
If ψ ≤ −b_1/T for T ≤ r_1 and ψ ≤ B for T ≥ r_1, take ½c_0M ≥ B+b_1/r_1+1 and k_0 ≥ 8M/b_1; then ψ+N ≤ −min(b_1/(2T),1). Replacing log|x−Y| by log(|x−Y|+η) and λ by a finitely supported measure of the same mass changes N by an arbitrarily small amount, uniformly on Γ. This is Lemma 4, with |λ| ≤ 2^{k_0+1}M/(k_0h_0). It also shows why the constants are so large (k_0 scales, weight 2^{k_0}), in agreement with the linear programmes.

*(b) The cone (Lemma 5, hence Lemma 7(a)).* Let 0 < ω < π, θ = 2π−ω, α = θ/π ∈ (1,2), p = e_2, and for R > 2 let 𝒞_R be the part of 𝒞 in D̄(0,R), g_R and G_R(x,q) the Green functions of Ω_R = ℂ̂∖𝒞_R, q_h^± = p±he with e normal to R_2 and q_h^+ in the sector of opening θ. As in (a), for all x ∈ 𝒞 (also outside 𝒞_R)
 ∫log(|x−Y|/T)dλ_h(Y) ≤ ½log(1+h²/T²)−½D_h(x), D_h(x) := Σ_±[g_R(q_h^±)−G_R(x,q_h^±)].
*Claim:* for some R and c_R > 0, D_h(x) ≥ c_Rh·min(1,1/|x|) for all x ∈ 𝒞 and small h. For x ∈ 𝒞_R, G_R(x,·) = 0 and the claim is Hopf's lemma. Let x = te_i, t > R. The exterior map of 𝒞_1 (bisector of the small sector = positive axis) is ψ(w) = C(w+1)^α(w−1)^{2−α}/w, |w| > 1; w = −1 is the vertex seen from the large sector, w = 1 the vertex seen from the small one, the tips are w = (α−1)±i(1−(α−1)²)^{1/2}. The ray beyond a tip is a curve in {Im w > 0} on which α·arg(w+1)+(2−α)·arg(w−1)−arg w = (2−α)π/2. If w = iy were on it, y > 1, β = arctan y, then 2(α−1)β+(2−α)π−π/2 = (2−α)π/2, so β = π/4 and y = 1, a contradiction. At ∞, arg w → (2−α)π/2 = ω/2 < π/2. Hence Re w > 0 on the whole curve, and for the Poisson kernel K(w,ξ) = (|w|²−1)/|w−ξ|²
 1−K(w,−1) = (2+2Re w)/|w+1|² ≥ c_ω/|w|, |1−K(w,1)| = |2−2Re w|/|w−1|² ≤ C_ω/|w|.
After scaling by R, p/R tends to the vertex, so q_h^+ corresponds to boundary points near w = −1 and q_h^− to points near w = 1; g_R(q_h^±) ~ κ_R^±h with κ_R^−/κ_R^+ ≍ R^{π/θ−π/ω} → 0. So D_h(x) ≥ h(½c_ωκ_R^+−2C_ωκ_R^−)R/|x| > 0 for R large and h ≤ h_0(R). For one ray (α = 2) the ray beyond the tip is {w > 1}, both q_h^± are near w = −1, and the claim is immediate. The sum over scales as in (a) gives N(x) ≤ 4M/(k_0T)−½c_RM·min(1,1/|x|) on 𝒞∖{p}, and this dominates every ψ with ψ ≤ −b_1/T near p and |x|ψ(x) → 0 at ∞. ∎ (The same M-choice; the discretization is uniform also at ∞, because the masses are equal and the supports lie in 𝒞_R.)

So the existence of λ_y with (4.1), (4.2) and |λ_y| ≤ Λ_*ρ^{−2} is confirmed by a second proof that is independent of the duality argument.
Numerical test of the cone inequality (`audit_code_A/lp_cone.py`, `lp_cone_narrow.py`; linear programme, atoms at distance ≥ lo from p, right side c_s/(T(T+1)) near p, c′ = largest constant in (3.2)): ω = π/2: c_s = 0.4 is infeasible for lo = 10^{−3} (c′ = −0.02) and feasible for 10^{−4} (0.035); ω = 2.6: feasible for c_s = 0.3; ω = π/6: c_s = 0.6 infeasible for lo = 10^{−3} (−0.36), feasible for 10^{−9} (0.027) and 10^{−12} (0.59). This is the behaviour predicted by (E1): the number of scales has to grow when c_s decreases. Evidence only.

### 5.3 Theorem 1: the absorption inequality (own derivation)

For a probability measure π on good points of Γ and every m, by definition of the cost,
 h_m(y) = ∫h_mdπ + Σ_{j<m}Φ_π(x_j), if y and supp π avoid the nodes. (E2)
This is an identity (M_m cancels). If π is changed to π′ at the index j (mass is moved only to x_j), then for the remaining product w_j the integral ∫log|w_j|dπ decreases by at most ℓ, because log|w_j(x_j)| ≥ max log|w_j|−ℓ. So h_m(y) ≤ ∫h_mdπ_m+Σ_jΦ_{π_{j+1}}(x_j)+ℓN_s, where π_m is the *initial* measure. The nodes x_j with small j see the late measures, but h_m is evaluated only at the initial references. Now three facts are enough: (1) Φ ≤ 0 at every node that causes no switch: this is where λ is needed, since the number of such nodes is not bounded; (2) the costs at the switches telescope to C log(1/d), because a and b only decrease, by a factor ≤ e^{−1/5} each time, and stay ≥ d; (3) ∫h_mdπ_m ≤ (1−s)H_m+sh_m(X), where H_m = max of h_m over good points. If y is a maximum point of h_m on the good set and X = ζ, then H_m ≤ (1−s)H_m+C(1+ℓ)log(1/δ). The mass s at X = ζ costs s·log(|x−ζ|/|x−y|) ≤ s|ζ−y|/|x−y| at a node x, and this is paid by the reserve −c_*ab/(ρ|x−y|) ≤ −c_*c_2²ρ/(2|x−y|) as long as |ζ−y| ≤ Cρ. If |ζ−y| ≫ ρ(y), one goes through the vertex: two steps, no iteration in n and no loss that depends on n. So the depth at the far references is used only through h_m ≤ H_m, in (3), with total weight ≤ 1−s; this is legitimate.
*Consistency check.* If no node lies within 0.8c_2ρ of y, (E2) gives h_m(y) ≤ (1−s)H_m without any error term. This is plausible: h_m is subharmonic off the nodes.

### 5.4 Answers to the points named in the task

*1. Theorem 4.*
- *H:* supremum of h_m(z) over all 0 ≤ m ≤ n and all z ∈ ℂ with |z−x_i| ≥ δ for all i < m. This set is needed in full: (9.2) uses h_s, h_t at all points of a disc B(z,3r) and for all s, t ≤ n. H < ∞ because h_m is continuous there and has a finite limit at ∞.
- *Self-improving inequality:* H+1 ≤ C(τ)l⁴(H+1)^{1/2}, used once. No induction in n or m, so no starting value.
- *Point y replaced by a disc:* only in Step 0 and at the end, by the minimum principle for the zero-free function w_m/(·−x_i) in B(x_i,8δ); cost 1+log 3 and a factor δ^{−1}.
- *Interior nodes, nearly coinciding nodes:* ∂K is never used, only g = 0 on K and dist(·,K). Nodes cannot nearly coincide: (9.1) follows from the τ-Leja property and nG(d) ≤ 1.
- *τ < 1:* τ enters through c_τ, i.e. log(1/δ) ≤ C(τ)l, and through 3+log(1/τ) in (9.4).
- *Independence of K:* constants in (9.2) absolute, in (9.5) only log(1/δ), in (9.6) 2^{12} and log(4/δ).
*2. Theorem 1.* λ: Section 5.2 (second proof). Uniformity in m: all inequalities are for one fixed m ≤ n, with constants from Γ; in k: Part 2 applies (6.2) or (6.4) once with y = x_k; in n: see the order of constants in Section 2. Vertices: Proposition 10 has base point c itself (the potential does not know whether c is a node, E_c removes the nodes within Δ_n/4), and points within δ_2 of c are compared with c. Supremum: Section 5.3 (3).
*3. Theorems 3, 6.* Scales at which the curve is not flat: the error of the two references is C_γab/t at every distance t; for t+ρ > c_κ/(4C_γ) it is not dominated by the gain c_κab/(t(t+ρ)), and it is then paid by the far measure, which is asked to give −C_γ/t in (8.4). This is possible because near y only −c_κ/(8ρ)+2C_γ < 0 is needed, which holds for ρ ≤ ρ_max. Uniformly perfect subsets: no node near a given point is needed, because the initial references are arbitrary good points of Γ (also outside F) and h_m is defined with the term mg; the Hölder condition is used only for the separation of the nodes and for μ(D(x,r)) ≤ Cr^b.
*4. Passage to Λ_n and to ‖w_n‖_K:* ‖w_n/(·−x_k)‖_K ≤ Cn²‖w_n‖_K (n^{1/b} in Theorem 6, eδ^{−1} in Theorem 4) by the maximum principle in a small disc about x_k; then Λ_n ≤ Σ_k‖w_n/(·−x_k)‖_K/|w_n′(x_k)|. For ‖w_n‖_K ≤ Cn^C cap(K)^n: ∫log|w_n|dμ = n log cap(K), because every x_j ∈ K satisfies g(x_j) = 0, and the depth is ≤ C log n off the δ-discs, whose total contribution is O(1). Both are correct.
*5. Tests.* Disc, circle, τ = 1: Λ_n ≤ n is known, the claim is weaker. Interval: Andrievskii–Nazarov have an exponent linear in log(1/τ), the claim has C(1+log(1/τ))². Pouchol's lower bound (n^{1/2} along a subsequence for connected K, up to a logarithm) is compatible. The configurations on the sheet with I_τ ≥ exp(c log²(D/Δ)) are no contradiction to Theorem 4 (quasi-polynomial is allowed) and none to Theorem 1 (I_τ is not bounded there; the far references are not nodes).

### 5.5 Second pass: attempts to refute single steps

- `audit_code_A/refute_elementary.py` (2·10⁶ random parameters each, cancellation-free logarithms): Lemma 1(i): largest value of Φt(t+a)/(ab) = −0.19208 (claimed ≤ −0.19); Lemma 1(ii), 2(ii): ratios ≤ 0.68 (claimed ≤ 10); Lemma 1(iii), 2(iii): ≤ 1; Lemma 2(i): −3.86 (claimed ≤ −1); (B2) of Section 7′: −0.0593 (claimed ≤ −0.055) and 8.00 (claimed ≤ 16); (8.1) on curves with curvature jumping between ±3: C_γ ≈ 1.1. No violation.
- `audit_code_A/check_sec9.py`: (9.4) and (9.5) for Leja and τ-Leja sequences (n ≤ 120, δ = 10^{−8}) on a Cantor dust and a square: both hold with a large margin (ΣG_j² is about 0.2 of the bound). This tests signs and normalizations.
- `audit_code_A/adversary_shapes.py`: τ-Leja sequences that always take the admissible point nearest to a target y (τ = 0.3, 0.05), n ≤ 400, on the square, a triangle with an angle of 10° and a bent segment with β = 30°: D_n/log n does not increase from n = 100 to n = 400 (values 0.6–2.0). In the control runs it increases slightly in some cases: τ = 1: 0.03 → 0.05 (triangle), 0.04 → 0.08 (bent segment); random admissible choices with τ = 0.3: 0.43 → 0.57 and 0.44 → 0.49. All these values stay far below those of the adversarial runs with τ = 0.05. With n ≤ 400 and 4 runs per case this shows no conflict with the theorem and proves nothing. Evidence only.
- The explicit exterior map in 5.2(b) was checked numerically for five angles (`explicit_cone.py`): Re w ≥ α−1 > 0 on the ray beyond the tip.

## 6. Does it answer the question; novelty and credit

**(1) The question.** Andrievskii and Nazarov ask for an extension of their bound to complex sets and for a substitute for the Key Lemma (quotation on the sheet compared with arXiv:2111.04607, Section 2: correct). The sheet asks for polynomial growth of Λ_n on all uniformly perfect K ⊂ ℂ. This is proved here for sets whose outer boundary consists of boundaries of convex polygons, polygonal arcs, and more generally piecewise C^{1,1} curves with convex corners and piecewise C^{1,1} arcs without cusps, and for their uniformly perfect subsets. For all uniformly perfect K the bound is exp(C log⁸n), which is weaker than polynomial, but with a constant that depends only on (A,b,τ). So the question is answered for a large class, and in general up to the power of the logarithm. Open: polynomial growth for general uniformly perfect K, already for a polygon with a re-entrant corner, for cusps and for branch points; τ-Leja sequences with nodes inside a curved outer boundary; explicit exponents. The text claims no more than this.

**(2) Novelty and credit.** Searches on 29 December 2026 (web, arXiv): Taylor–Totik 2010 and Totik 2023 (subexponential, no rate), Andrievskii 2017, Białas-Cież–Kosek–Stawiska 2018 (subexponential on quasiconformal arcs), Andrievskii–Nazarov 2022 and Pouchol, arXiv:2607.01836 (polynomial bounds for K ⊂ ℝ; lower bound limsup Λ_n(W_n(K)/n)^{1/2} ≥ 2^{−1/2} for all nonpolar K, which is compatible with all claims). No polynomial bound for Leja sequences on a set with corners in ℂ and no rate exp(C log^C n) for general uniformly perfect K was found. New as far as I can tell. Credit in the text is correct: moving references and the two weighted references come from Andrievskii–Nazarov, (9.4), (9.5) and the self-bounding of H from the doubling case of the sheet; new are the far references of weight ab|λ|, the absorption (6.3), and the decomposition into stages.

## 7. What was not checked, log

Not checked: the numerical programs in `code_A/` (they are not used in the proofs); explicit values of constants; Section 10.4 and Section 13 of the text only by a short search. The numerical tests in `audit_code_A/` are evidence, not proof; `adversary_shapes.py` was stopped after three of five shapes because the machine was overloaded.

- 15:20 PT skeleton; 15:27 first reading of Sections 1–9 complete; 15:46 first version of the report; until 16:00 second pass, tests, final version.
