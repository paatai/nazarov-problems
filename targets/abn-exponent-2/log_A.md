Curated by Paata Ivanisvili

# LOG of Constructor A (working notes; the report is constructor_A.md). N131: the best exponent κ* in the Amrein–Berthier–Nazarov inequality (Constructor A)

Started 4:13 PM PT, Tuesday 29 December 2026. Working file; status at the end of the header is updated as we go.

**Status (first decision, 7:28 PM PT): PARTIAL, a new exact theorem is PROVED; the full question is still open.**
- PROVED (section_M2.md, complete): **Theorem M2.** If one of the two sets is a union of two intervals of equal length (any distance) and the other one is any set of finite measure, then ‖P_SP_Σ‖ ≤ ‖P_JP_I‖ with intervals |J| = |S|, |I| = |Σ|. So for these pairs the exponent is π, with the sharp constant of two intervals.
- PROVED (1.10): a half-page proof of the one-interval theorem (S an interval, Σ arbitrary) with Boole maps.
- PROVED (after 1.13): the theorem on separated pieces of the sheet is false with constants independent of the number of pieces.
- DECISION: the line "Boole map + packing + certificate" works for a junction in the middle. For unequal pieces the statement (D) for arbitrary inner functions is false, so the true structure of the delays must be used. We continue with this and with the exponential-scale relaxation (1.13–1.15, 1.25).

## 0. Notation

f^(ξ) = ∫ f(x) e^{−2πixξ} dx. S (time side; E on the sheet) and Σ (frequency side) have finite measure. δ(S,Σ) = 1 − ‖P_Σ P_S‖² = smallest value of ∫_{ℝ∖S}|f|² over ‖f‖ = 1, supp f^ ⊂ Σ. 1/C ≤ δ ≤ 2/C. κ* = limsup (1/t) sup{log 1/δ : |S||Σ| ≤ t}. Two intervals: δ ≈ e^{−π|S||Σ|}.

Known (sheet): exponent π if one set is an interval (even an exact comparison, Abreu–Speckbacher); 8 log 2 in general.

## 1. Log of ideas (each with a tag)

### 1.1 Reformulations [proved, standard]
(a) κ* ≤ inf_{0<s<1} γ*(s)/s, where γ*(s) = limsup_n n^{-1} sup log(1/λ_min(P_V 1_{T∖G} P_V)) over n-element K ⊂ ℤ, V = span{e(kt)}_{k∈K}, |G| = s (Nazarov's random lattice with |S| = s). So a sharp Turán lemma for large sets, ‖p‖²_{L²(T)} ≤ C_s e^{(π+ε(s))sn}∫_{T∖G}|p|², ε(s) → 0, would give κ* = π.
(b) Semiclassical exponent: Θ(S,Σ) = lim R^{-2} log 1/δ(RS,RΣ) for finite unions of intervals; it is homogeneous of degree 1 in S and in Σ separately. For Σ an interval Θ = 2π|Σ| max u_S, (−Δ)^{1/2}u_S = 1 on S, u_S = 0 off S (mean exit time of the Cauchy process; max u_S ≤ |S|/2 by Brascamp–Lieb–Luttinger).

### 1.2 Combs with matching periods [heuristic, no counterexample]
S = ∪_{j<M}(j+[0,s]), Σ = ∪_{k<N}(k+[0,σ]). In the Zak picture the problem is a tensor product of two discrete prolate problems: δ ≈ e^{−Mγ(σ)} + e^{−Nγ(s)}, γ(σ) = 2 artanh sin(πσ/2). With a = Ns, b = Mσ (area ab) the exponent is π·min(a,b) (s,σ small), not π·ab. So lattice structure makes δ LARGER than for intervals as soon as a,b ≥ 1. Product structures give the minimum of the exponents, not the product.

### 1.3 Idea W (Wronskians / exterior powers) [under test]
f = Σ_{j≤N} f_j, f_j with spectrum in the j-th interval Σ_j of Σ. The determinant W(x) = det(f_j(x+h_i))_{i,j≤N} (or the Wronskian) has spectrum in Σ_1+…+Σ_N, an interval of length exactly |Σ|. If x+h_i ∉ S for all i, one column may be replaced by (f(x+h_i))_i, which is tiny. So W is a band-limited function with ONE interval of length |Σ|, tiny off a set of measure ≈ |S|: the one-interval theorem gives the exponent π|S||Σ|, provided that sup|W| is not exponentially small. Problem: to control the case when W is small although f is not.

### 1.4 The canonical functions θ_j and the determinant inequality (★) [proved modulo routine details; N fixed]
V = PW_Σ with the norm ‖F‖_{L²(S^c)} (or sup norm on S^c), F = ΣF_j, F_j with spectrum in the interval Σ_j, σ_j = |Σ_j|, j ≤ N. Put e^{θ_j(z)} = norm of F ↦ F_j(z), e^{θ_0(z)} = norm of F ↦ F(z) = ΣF_j(z), e^{θ_{full}(z)} = norm of (F^1,…,F^N) ↦ det(F^i_j(z)) (the N-volume of the functionals ℓ_1,…,ℓ_N ∈ V*). Then (log C error terms, C = C(N))
 (i) θ_j(x) ≤ E_x θ_j(X_T) + πσ_j E_x T for every stopping time T of the Cauchy process X (F_j is band-limited to an interval of length σ_j);
 (ii) θ_full(x) ≤ E_x θ_full(X_T) + π|Σ| E_x T, because det(F^i_j(x)) has its spectrum in Σ_1+…+Σ_N, an interval of length |Σ|;
 (iii) θ_0 = O(1) on S^c and there θ_full ≤ Σ_jθ_j − max_jθ_j; for N = 2: θ_1 = θ_2 =: θ and θ_12 ≤ θ on S^c;
 (iv) for N = 2 and every x: among θ_0,θ_1,θ_2 the largest value occurs twice, and θ_12 = θ_0+θ_1+θ_2 − max if the functionals are "in general position" at x.
The wanted bound is max_{j,x} θ_j ≤ π|Σ||S|/2 + o.
Consequence of (ii),(iii): if one point x_0 maximizes all θ_j simultaneously (and general position holds at x_0), then max θ_j ≤ π|Σ||S|/2. [proved: on S^c with i = argmax_j θ_j(x): Σ_jθ_j(x) − θ_i(x) − Σ_jθ_j(x_0) ≤ −max_jθ_j(x_0).]

### 1.5 Switching/branching process (N = 2) [heuristic, promising]
On S^c, where θ > 0, F_1 = −F_2 up to small errors. In the upper half-plane use the bound of F_2, in the lower one that of F_1: there the cost per unit time is −πg (g = gap between Σ_1 and Σ_2) instead of +πσ_j. In S use "1 → 12 − 2" (θ_1 ≤ θ_12 − θ_2, by (iv)). A unit mass of type 1 starts at x_1 = argmax θ_1, is moved to a measure ρ on S (cost πσ_1 per unit time), converted there; the type-12 mass runs until it leaves S (cost π(σ_1+σ_2)), becomes type 2, and returns to ρ, where it cancels the negative type-2 mass. Occupation densities: L_1 = G_S(x_1,·) − G_Sρ + C_1, L_12 = G_Sρ, L_2 = C_2 − G_Sρ. If ρ is the equilibrium measure of S (relative to S^c) L_2 costs nothing on S and the total cost is ≤ πσ_1 u_S(x_1) + πσ_2 ∫u_S dρ ≤ π|Σ||S|/2 if C_1 = 0. To do: C_1 > 0; the part of S where F_1 ≈ −F_2 (no general position); then N > 2, then uniformity in N.

### 1.6 What the exterior powers give for every N [proved up to C(N)]; where they stop
Cut Σ into N intervals of the same length b (some may be adjacent). Let s_1(x) ≥ … ≥ s_N(x) be the logarithms of the singular values of T_x : V → C^N, F ↦ (F_j(x))_j, and M_k = s_1+…+s_k (norm of the k-th exterior power). Then M_k is "of type kb": M_k(x) ≤ E_xM_k(X_T) + πkb E_xT, and on S^c M_N ≤ M_{N−1} (because Σ_jF_j = F is small there). At x_0 = argmax M_{N−1}: s_N(x_0) ≤ πNb u_S(x_0) ≤ π|Σ||S|/2. So at x_0 the SMALLEST singular value satisfies the wanted bound; the question is about the largest one. With weights w_j (T_x replaced by diag(e^{−w_j})T_x): s_N^w(x_0^w) ≤ −max w_j + π|Σ|u_S(x_0^w). So the wanted bound holds if for some w with max w_j = max θ_j the matrix is balanced at the maximum point x_0^w of M_{N−1}^w. For N = 2 this means: θ_1 and θ_2 have their maxima at the same point.
[proved] So the exponent π|S||Σ| is right for N = 2 if S = −S and Σ = −Σ (then F(x) → F(−x) exchanges θ_1, θ_2 ... only |θ_1(x)| = θ_2(−x); need real F: complex conjugation maps F_1 to conj F_2, so θ_1 = θ_2 on ℝ for Σ = −Σ and EVERY S). 
=> For Σ = J ∪ (−J) (two intervals of equal length, after a modulation this is every pair of intervals of equal length!) θ_1 = θ_2 on ℝ for every S. So for two intervals of EQUAL length at any distance and every S the exponent is π|S||Σ| (general position at x_1 to be checked).

### 1.7 Idea C (convexity) [conjectural; would solve the problem for all finite unions of intervals]
Fix S and the lengths of the gaps of Σ. Let A(σ_1,…,σ_N) be the exponent (log of the best extrapolation constant, δ = e^{−2A}) as a function of the lengths of the N components. If A is convex on [0,∞)^N (σ_j = 0: the piece is absent; up to o(1)), then with Σt_j = 1 and σ = Σ_j t_j(σ_j/t_j)e_j
  A(σ) ≤ Σ_j t_j A((σ_j/t_j)e_j) ≤ Σ_j t_j·π(σ_j/t_j)|S|/2 = π|S||Σ|/2,
because for one interval A ≤ π·length·|S|/2. No loss depending on N. Reason to hope: in the dual problem only the gaps enter (γ_k with spectrum in the k-th gap, Σγ_k = −δ_{x} on S), and with fixed gap lengths the gaps are only TRANSLATED when the σ_j vary, i.e. γ_k is multiplied by e(τ_k x). Checks: N = 1 linear; σ → (σ,0),(σ,σ) consistent with 1.6. To do: numerical test of convexity; proof.
[fails: 1.7] Convexity in the lengths is false. Numerically (code_A/conv_test.py: S = [0,2], Σ-lengths 1.955, 0.755, gap 0.034) and by perturbation theory for a small gap at the relative position p ∈ (−1,1) of an interval: A ≈ (π|S||Σ|/2)(1 − √(1−p²) arccosh(1/|p|)/log(c/g)), concave in p.

### 1.8 Structure for N = 2 [heuristic]
On ℂ put m = largest, l = smallest of θ_0,θ_1,θ_2 (the largest value occurs twice); ω = m + l has type |Σ|. ℂ is divided into D_0 = {θ_1=θ_2>θ_0}, D_1 = {θ_0=θ_1>θ_2}, D_2; crossing an interface exchanges m and l, so (m,l) lives on a double cover branched at the triple points. For equal lengths everything is symmetric with respect to ℝ. For unequal lengths θ_1, θ_2 can have their maxima at different points and (★) alone is not enough.
Next: (M) is λ_max monotone when a gap of Σ is closed, S fixed? This would give κ* = π at once (close all gaps, then use the one-interval theorem). Test numerically.
[numerical, code_A/mono_test.py, mono_scale.py] (M) is false as an exact statement (oscillations of size O(1) in log 1/δ), and [proved by 1.2] false at the exponential scale for sets with many pieces: for S a comb with M ≫ N teeth the comb Σ of N teeth (width σ) has A = Nγ(s)/2, the interval of the same measure only Nσγ(s)/2. So "close the gaps of Σ with S fixed" cannot be a uniform strategy.

### 1.9 Restriction to lattices [proved, simple, useful]
For h > 0 and F ∈ PW_Σ the restriction of F to x+hℤ has its spectrum in Σ mod 1/h. If Σ mod 1/h lies in an arc of length σ < 1/h, then for finite unions S of intervals (semiclassical limit)  A(S,Σ) ≤ ½|S| h^{-1} γ(hσ), γ(q) = 2 artanh sin(πq/2) = πq + O(q³).
Example: Σ = Σ_1∪Σ_2, σ_1 ≥ σ_2, gap g: with 1/h = σ_1+g: A ≤ ½|S|(σ_1+g)γ(σ_1/(σ_1+g)). This is < π|S||Σ|/2 unless g is small compared with σ_2. The same for N equal intervals in arithmetic progression, any N. With the hull bound A ≤ ½π|S|(|Σ|+gaps) this leaves for N = 2 only a small region of (σ_2/σ_1, g/σ_1); total loss there at most a factor 1.36.
Remark: because of the hull bound it is enough to prove A ≤ (1+η)π|S||Σ|/2 for Σ that are NOT η-close to an interval: one may lose a little.

### 1.10 Boole maps: an exact and short proof for one interval; a new structure for two sets
**Lemma B** [proved, elementary]. Let Σ = ∪_{i=1}^N [l_i,r_i] (disjoint), ℓ = |Σ|. Then Π(x−l_i) − Π(x−r_i) = ℓ Π_{k<N}(x−μ_k) with one μ_k in each gap, and with m(x) = ½[Π(x−l_i)+Π(x−r_i)]/Π(x−μ_k) = x + const − Σ_k c_k/(x−μ_k), c_k > 0, we have Σ = m^{-1}([−ℓ/2, ℓ/2]). (m preserves Lebesgue measure on ℝ, N-to-one: Boole.) So EVERY finite union of intervals is the preimage of ONE interval of the same measure under such a map.
Put e_0 = 1, e_k(ξ) = √c_k/(ξ−μ_k); then Σ_{m(ξ)=y} e_k(ξ)e_l(ξ)/m′(ξ) = δ_kl for every y. So (U_k g)(ξ) = e_k(ξ)g(m(ξ)), k = 0..N−1, are isometries of L²(ℝ) with orthogonal ranges, ΣU_kU_k* = 1, and 1_Σ U_k = U_k 1_I, I = [−ℓ/2,ℓ/2].
**Theorem (one interval; Donoho–Stark conjecture, Abreu–Speckbacher)** [new short proof]. If J is an interval, then ‖P_JP_Σ‖ ≤ ‖P_JP_I‖. Proof: let 0 ∈ J (translation), f ∈ L²(J). (U_k* f^)(y) = Σ_{m(ξ)=y} e_k(ξ)f^(ξ)/m′(ξ) is an entire function of y, and since |Im ξ| ≤ |Im y| for all preimages ξ of y it has the exponential type of f^ in both half-planes: U_k* f^ = (f_k)^ with f_k ∈ L²(J). Hence ∫_Σ|f^|² = Σ_k∫_I|f_k^|² ≤ ‖P_JP_I‖² Σ‖f_k‖² = ‖P_JP_I‖²‖f‖². ∎
**Two sets.** Let S = M^{-1}(J), Σ = m^{-1}(I) (M, m Boole maps, |J| = |S|, |I| = |Σ|), X̃ = M(X), Ỹ = m(D), [X,D] = i/2π. Then P_S = 1_J(X̃), P_Σ = 1_I(Ỹ) and formally [X̃,Ỹ] = (i/2π)K with K = 1 + ΣC_k(X−x_k)^{-2} + Σc_l(D−μ_l)^{-2} + ΣC_kc_l |(X−x_k)^{-1}(D−μ_l)^{-1}|² ≥ 1.
Reformulation: ‖P_SP_Σ‖ ≤ ‖P_JP_I‖ iff (up to closure) there is an isometry T : L²(ℝ) → L²(ℝ;𝒦) with T L²(S) ⊂ L²(J;𝒦), T PW_Σ ⊂ PW_I(𝒦). For S = J: T = (U_k*)_k. [open for both sets general]
[numerical, code_A/exact_test.py] Random search + local optimization for areas a = 0.3, 0.7, … with 2–3 components on both sides: no violation of the exact inequality ‖P_SP_Σ‖ ≤ ‖P_JP_I‖; the optimum degenerates to two intervals.

### 1.11 Attempts to build T for two general sets [fails: why]
(a) T = U*V* or V*U*: U* keeps L²(J) only for intervals J ∋ 0, V* keeps PW_I only for intervals I ∋ 0; the order that is needed (V U*) is not the one that occurs (U*V). The braiding Σ V_lU_kV_l*U_k* is not 1.
(b) Infinitesimal Boole maps κ(ξ) = ξ − ε/(ξ−μ), μ in a gap of Σ: T_κ f = (f + O(ε), √ε K_μ f), and K_μ f leaks into each gap of S only through the one function a·e(μt)1_gap, a = (f 1_{beyond the gap})^(μ). The leak is harmless only where |a|² ≲ δ; it is NOT small in the region where F_1 ≈ −F_2 ("ghost" in gap_S × gap_Σ).
(c) Splitting A = b + (A − b) with the ghost level e^{−b} and bounding both parts separately: false in the limit of small gaps (only the sum is bounded).
(Remark on exact_test.py: the "excess" printed for a ≥ 1.5 is a quadrature artefact, λ > 1, for gaps > 20.)
[numerical, code_A/strong_test.py] For Σ = two intervals (gap 0.05–0.2 of the length) an interval S is better than every two-component S; and L = log 1/δ is far below the value for two intervals (factor 0.55–0.8). So away from degenerate gaps there is a lot of room.

### 1.12 Idea G (ghost measure) [heuristic → to be made rigorous; works for ARBITRARY Σ]
Let S = S_1 ∪ … ∪ S_M (clusters, from left to right), distances ≥ h. Let F have spectrum in Σ, ‖F‖ = 1, F = O(e^{−A}) off S. Cut F in the gaps: F = ΣF_(i), F_(i) lives near S_i. Then ΣF_(i)^ = 0 on Σ^c. Put D = {ξ ∉ Σ : max_i |F_(i)^(ξ)| > e^{−A}} ("ghost set"). On D the two largest |F_(i)^| coincide. Let m = max_i log^+(e^{A}|F_(i)^|). In the upper half-plane use the left one of the two functions, in the lower half-plane the right one: Λm ≤ −πh on D, Λm ≤ π|S_i| on Σ (i = the index of the largest one), Λ = (−Δ)^{1/2}, m = 0 off Σ∪D, m ≥ 0. Since ∫_{Σ∪D}Λm = ∫mΛ1_{Σ∪D} ≥ 0:
   (G1)  h|D| ≤ max_i|S_i|·|Σ|   (M = 2: h|D| ≤ ½|S||Σ|).
Every F_(i) has spectrum in Σ∪D up to e^{−A}, and time support S_i up to e^{−A}. For the largest one:
   (G2)  A(S,Σ) ≤ max_i A(S_i, Σ∪D).
So, if A(S_i,Σ′) ≤ ½κ|S_i||Σ′| is known, A(S,Σ) ≤ ½κ s_*(1+s_*/h)|Σ|, s_* = max|S_i|. This is ≤ ½κ|S||Σ| as soon as s_* + s_*²/h ≤ |S|. Example: S = M equal intervals of length s with gaps h: fine if h ≥ s/(M−1); otherwise the hull bound loses at most the factor 1+1/M.

### 1.13 Sharper form of idea G: optimal stopping and rearrangement [heuristic → to be made rigorous]
With f = π(s+h)1_Σ − πh, the function m of 1.12 satisfies Λm ≤ f on {m > 0}, m ≥ 0; so m ≤ v, v(ξ) = sup_T E_ξ∫_0^T f(X_t)dt. Rearrangement (v_{n+1} = (Pv_n + f)^+ increases in the weak majorization order if Σ is replaced by an interval) gives max m ≤ v_{Σ*}(0), and for an interval the free boundary problem is explicit:
  (G3)  A(S,Σ) ≤ ½(s+h) γ(s/(s+h)) |Σ|,  γ(q) = 2 artanh sin(πq/2),
for EVERY Σ of finite measure and every S contained in intervals of length ≤ s with mutual distances ≥ h, any number of them. For h/s → ∞ the right side is ½πs|Σ|(1+O((s/h)²)). This would settle the sheet's open item "unbounded number of widely separated pieces". For periodic S it is the lattice bound 1.9.
Two clusters of lengths s_1 ≥ s_2: A ≤ ½π|Σ|·½(s_1−s_2) + ½(s̄+h)γ(s̄/(s̄+h))|Σ|, s̄ = (s_1+s_2)/2 (after the first exit from Σ the states 1, 2 have probability ½ each).
Two EQUAL intervals S, any gap, any measurable Σ: exponent π|S||Σ| by the determinant (1.6, roles exchanged).
For M = 2 and unequal lengths the bounds obtained so far (hull, G, determinant) leave a loss of a few per cent.
[fails: 1.13 for an unbounded number of pieces] The comb S = ∪_{j<M}[j,j+s], Σ = ∪_{k<N}[k,k+σ], M → ∞, has A → ½Nγ(s), which is larger than ½γ(s)|Σ| = ½γ(s)Nσ. Reason: each passage of the process between Σ and D costs a constant factor; this is negligible only if the number of components of Σ (or of S) is o(|S||Σ|). In particular:
**Fact** [first only heuristic, from 1.2; proof in 1.52]: the sheet's theorem on separated pieces (exponent (π+η)b|E|, distances ≥ K(q,η)b) is FALSE with K, C independent of the number q of pieces: take s = b → 0, σ fixed, M → ∞: log C(S,Σ) ≈ πNs = (π/σ)·b|Σ|. So the dependence on q is necessary. (|S||Σ| is not violated.)

### 1.14 Plan for all sets [heuristic]
(R) If Σ is covered by at most ε′|S||Σ| intervals of length 1/(c|S|), the reduction on the sheet (Turán on the "partial" grid intervals; the number of frequencies on an interval of length c|S| is ≤ (c+ε′)|S||Σ|·C) replaces S by boundedly many intervals with loss e^{η|S||Σ|}; then the same with the roles exchanged. So the problem splits into
 (Core) S and Σ unions of boundedly many intervals, |S||Σ| → ∞ (semiclassical), and
 (Dust) both sets need more than ε′|S||Σ| cells on the natural scales.

### 1.15 KEY REDUCTION: superharmonicity of the canonical functions (SH)
(SH)  θ_j(x) ≥ E_x θ_j(X_τ) − C for x ∈ S (τ = exit time from S), all j.
**(SH) + (★) ⇒ (Core).** (★) (general N): Σ_jθ_j(x) ≤ E_x[Σ_jθ_j − max_jθ_j](X_τ) + π|Σ|u_S(x) + C if ℓ_1(x),…,ℓ_N(x) are in general position. Subtract (SH) for all j ≠ 1: θ_1(x) ≤ E_x[θ_1 − max θ_j](X_τ) + π|Σ|u_S(x) + C ≤ π|Σ|u_S(x) + C ≤ ½π|Σ||S| + C. So the exponent would be π for all finite unions (bounded complexity), even with max u_S in place of |S|/2.
[numerical, code_A/super_test.py] For 60 random pairs (1–3 components in S, 2–3 in Σ, |S||Σ| = 6.5) (SH) holds for ALL x ∈ S and all j (min of θ_j^+ − E θ_j^+ is ≥ −0.06, negative only where θ_j is < 0.4).

### 1.16 The determinant has no loss: reverse of (★) [proved up to details]
Let x ∈ S, ν_j ∈ L²(S^c) with ν_j^ = δ_ij e_x on Σ_i, ‖ν_j‖ = e^{θ_j(x)}. For y ∈ ℂ∖S^c and G ∈ PW_{Σ_i}: ∫G(t)(t−x)/(t−y) ν_j(t)dt = G(y)𝖬_ij(y), 𝖬_ij(y) = δ_ij e_{c_i}(x−y) + (y−x)∫e_{c_i}(t−y)ν_j(t)/(t−y)dt (independent of c_i ∈ Σ_i), 𝖬(x) = 1, 𝖬 analytic in ℂ∖S^c, the i-th row decays like the exponential type −σ_i. Hence log|det 𝖬| is subharmonic with type −|Σ|: E_x log|det 𝖬(X_τ)| ≥ π|Σ|u_S(x), and θ_full(y) ≤ θ_full(x) + C − log|det 𝖬(y)| gives
   θ_full(x) ≥ E_xθ_full(X_τ) + π|Σ|u_S(x) − C,
so θ_full = "harmonic + type" exactly. For N = 2, S′ = {general position}: θ_1+θ_2 = E_xθ(X_τ) + π|Σ|u_S + O(1).
So (SH) for θ_2 at x is EQUIVALENT to θ_1(x) ≤ π|Σ|u_S(x) + C.

### 1.17 A useful normal form [proved]
With Σ = m^{-1}(I) (Lemma B) and the matrix 𝖣(y) = yP_0 + 𝖣_0, P_0 = e_0e_0^T, 𝖣_0 = [[0,√c^T],[√c,diag(μ_k)]] (real symmetric N×N) one has ξ_i(y) = eigenvalues of 𝖣(y), and every F ∈ PW_Σ is F(x) = ∫_I ⟨e_0, e^{2πix(yP_0+𝖣_0)} g(y)⟩ dy with ‖F‖ = ‖g‖_{L²(I;ℂ^N)}. (N = 1: F(x) = ∫_I e^{2πixy}g(y)dy.)

### 1.18 What is missing in the tropical picture (N = 2, σ_1 ≥ σ_2) [heuristic]
On ℂ: ω = m + l = h + π|Σ|v_S (h = harmonic extension of θ|_{S^c} to Ω = ℂ∖S^c, v_S = Martin function), d = m − l ≥ 0, d = 0 on the interfaces, d = 2π(σ_1+g)M_{D_1} in D_1. (SH) at x_1 ⟺ d(x_1) + h(x_1) ≤ π|Σ|u_S(x_1). Monotonicity in the position of the gap (hull and gap length fixed: A increases when the gap moves away from the middle) would also give A ≤ π|Σ| max u_S, because at the end Σ is one interval.
[numerical, code_A/order_test.py] N = 2, |Σ_1| ≥ |Σ_2|, 120 random S with 1–4 components: θ_1 ≥ θ_2 − 0.27 on all of ℝ; and L = log 1/δ increases (up to oscillations O(1)) when the gap of Σ moves from the middle to the edge, for 1–3 components of S.

### 1.19 Packing: S becomes an interval, the gaps become inner functions [proved]
Use 1.17. Let S = S_1 ∪ … ∪ S_M (intervals from left to right, gaps h_i). For f ∈ L²(S) put (Tf)^(y) = ∫_S f(x) e^{−2πix𝖣(y)}e_0 dx (a unitary map L²(ℝ_x) → L²(ℝ_y;ℂ^N) for S = ℝ; ‖P_Σf‖² = ∫_I|(Tf)^|²). In the "clock" variable t (dual to y) only the time spent in the state e_0 is counted. Freeze the clock in the gaps: replace e^{−2πih_i𝖣(y)} by constant unitaries. The new map T_pack is still isometric on L²(S) and T_pack L²(S) ⊂ L²(J;ℂ^N), J an INTERVAL with |J| = |S|. Hence with J = J_1 ∪ … ∪ J_M (adjacent, |J_i| = |S_i|) and 𝒪_i(y) = e^{−2πih_i𝖣(y)} (unitary on ℝ, analytic and contractive in the lower half-plane = "delay"):
  ‖P_Σf‖² = ∫_I |f_1^ + 𝒪_1f_2^ + 𝒪_1𝒪_2f_3^ + …|² dy,  f_i ∈ L²(J_i;ℂ^N), ‖f‖² = Σ‖f_i‖².
So the exact inequality for all pairs (S,Σ) follows from
 **(D)** For all inner (in ℂ_−) matrix functions 𝒪_i and all f_i ∈ L²(J_i;ℂ^N): ∫_I|Σ_i𝒪_1⋯𝒪_{i−1}f_i^|² ≤ λ_0(|J||I|)Σ‖f_i‖². ("Delays do not improve the concentration.")
N = 1, 𝒪_i = e^{−2πih_iy}: this is the one-interval theorem (true).
[numerical, code_A/delay_test.py] (D) for one junction (M = 2), N = 1,2,3, random Blaschke–Potapov products of degree 1–4, areas 0.3–3: 600 tests, NO violation (equality up to 1e−15 when 𝒪 acts trivially on a subspace).

### 1.20 A certificate for (D) [proved: certificate ⇒ (D); existence to be proved]
Let λ_0 = λ_0(|J||I|). Suppose there are functions p_i(y) (scalar or ℓ²-valued), y ∈ ℝ, i = 1..M, with
 (a) |p_i|² = λ_0 − 1_I + w_i, where the Fourier transform of w_i vanishes on (−|J_i|,|J_i|);
 (b) for i < j: p_j·p̄_i = Φ_ij − 1_I with Φ_ij ∈ H^∞(ℂ_−).
Then λ_0Σ‖f_i‖² − ∫_I|Σ_i𝒪_1⋯𝒪_{i−1}f_i^|² = ∫_ℝ|Σ_i𝒪_1⋯𝒪_{i−1}p_if_i^|²dy ≥ 0 for all inner 𝒪_i and f_i ∈ L²(J_i;ℂ^N). [Proof: ∫|p_i|²|f_i^|² = λ_0‖f_i‖² − ∫_I|f_i^|² by (a); for i<j the function ⟨𝒪_i⋯𝒪_{j−1}f_j^, f_i^⟩ is in H¹(ℂ_−), so the Φ_ij-term integrates to 0.]
For M = 2, 0 = the junction, and equality for 𝒪 = 1, f = ψ (prolate ground state on J): p_1 = √κ·b̄-type, p_2 = √κ·ā-type: |p_1|² = κ|b|², |p_2|² = κ|a|², p_2p̄_1 = −κab̄ with a = (ψ1_{J_1})^, b = (ψ1_{J_2})^. Put Υ = Φa^♯b in ℂ_−, = Υ^♯ in ℂ_+; Υ is analytic off I with jump a^♯b − ab^♯, which gives
   Υ(z) = λ_0b(z)b^♯(z) + (2πi)^{-1}[R(z)b^♯(z) − R̃(z)b(z)], R(z) = ∫_IΨ(y)dy/(y−z), R̃ = ∫_IΨ^♯dy/(y−z), Ψ = a + b.
If the junction is the midpoint of J: ψ decreases on J_2, so a^♯b has no zeros in ℂ_− and Φ = Υ/(a^♯b) ∈ H^∞(ℂ_−). To check: κ ≥ 0 and (a).
[numerical, code_A/cert_sym.py] BREAKTHROUGH for M = 2, junction in the middle (|J_1| = |J_2| = c, ψ even): with s_c = ∫_0^cψ sin(2πyt)dt, c_c = ∫_0^cψ cos, s_t = ∫_c^∞ψ_ext sin (ψ_ext = λ_0^{-1}(1_IΨ)^∨) the density is
   |p_1|² = |p_2|² = λ_0(s_c² + 2s_ts_c − c_c²)/(s_c²+c_c²) off I,   = [(1−λ_0)(c_c²−s_c²) + 2λ_0s_ts_c]/(s_c²+c_c²) on I.
It is POSITIVE for all tested areas 0.2–4 (min on I = 1−λ_0), and the moment condition (a) holds numerically (5 test functions, 4 areas, agreement 1e−5 = truncation error). Consequence, once proved: the EXACT inequality ‖P_SP_Σ‖ ≤ ‖P_JP_I‖ for S = two intervals of equal length (any gap) and every Σ of finite measure.

### 1.21 (6:45 PM) Unequal pieces: the certificate for λ = λ_0 is unique, and it has a possible obstruction
Remark 1 of the coordinator (complete contractivity ⟺ certificate) is right: for one junction (D) ⟺ existence of p_1,p_2.
[proved] For M = 2, λ = λ_0 equality holds for 𝒪 = 1, f = ψ; so the certificate matrix has rank one and Φ = Υ/(a^♯b), Υ from 1.20. Hence (D) for ALL inner 𝒪 needs Υ = 0 at every zero of a^♯b in ℂ_−. For a junction not in the middle, b(y) = ∫_τ^cψ(t)e(−(t−τ)y)dt can have zeros in ℂ_−: numerically none for area ≤ 4, two zeros for area 5, 6 and τ/c ≤ −0.8. At such a zero 2πiΥ = R b^♯, R ∝ ∫_c^∞ψ_ext(s)e(−z(s−τ))ds ≠ 0. So (D) for arbitrary inner functions probably FAILS for very unequal pieces and large area (by a tiny amount); consistent with the tropical relaxation (h = 0) for a tiny piece. For the application the 𝒪 are not arbitrary: 𝒪 = e^{−2πih𝖣(y)} has exponential type h (delay between 0 and h).

### 1.22 (written before 1.23; the earlier time label was wrong) THEOREM M2 (two intervals of EQUAL length, arbitrary Σ, exact) — all steps proved, to be written out
Setting: J = [−c,c], I = [−β,β], ψ = ground state of ((c²−t²)ψ′)′ − ω²t²ψ = −ω²M_2ψ, ω = 2πβ; ψ > 0 even, decreasing on (0,c); λ = its eigenvalue for P_JP_IP_J; ψ extended to ℝ as an element of PW_I; Ψ = (ψ1_J)^ > 0 on I. In ℂ_−: b(z) = ∫_0^cψe(−tz)dt (no zeros in the closed half-plane, because ψ decreases), b_t(z) = ∫_c^∞ψe(−tz)dt, b_∞ = b + b_t. Define on ℝ
   w = 2λ Re(b_t/b),  D = λ − 1_I + w,  Φ = λ(1 + b_t/b − b^♯b_t/b²).
(1) b_t/b ∈ e(−cz)·(Smirnov class): so w has the spectral gap (−c,c). (2) Φ − 1_I = −D·b̄/b on ℝ, Φ analytic in ℂ_−. (3) D = λ(|b_∞|² − |b_t|²)/|b|² − 1_I.
(4) D ≥ 0 off I: for y > β, b_t(y) = (2πiλ)^{-1}∫_IΨ(y′)e(−c(y−y′))/(y−y′)dy′, so |b_t| ≤ (2πλ)^{-1}∫_IΨ/(y−y′) = |b_∞|, since Ψ > 0.
(5) D ≥ 1−λ on I: D − (1−λ) = 2S(λT − (1−λ)S)/|b|², S = ∫_0^cψ sin 2πty, T = ∫_c^∞ψ sin 2πty; T/S increases on (0,β) (both divided by C = Ψ/2 are ∫ const·k and ∫ G·k with G decreasing, from the prolate equation in y); at y → 0 the claim is ∫_c^∞tψ/∫_c^∞ψ ≥ ∫_0^ctψ/∫_0^cψ (Abel sums). Both intervals have the same second moment M_2; on (0,c) the mean is < √M_2 (ψ > 0); on (c,∞): ∫(t−√M_2)ψ = ω^{-2}∫_c^∞ω_1′ψ with ω_1′ = 2(√M_2 t + c²)/(t+√M_2)³ completely monotone, and L(s) = ∫_c^∞e^{−st}ψ dt > 0 for s ≥ 0 by the maximum principle for ((s²+ω²)L′)′ = (c²s²+ω²M_2)L.
Consequence (identity, for f_i ∈ L²(S_i), S_1 < S_2 intervals of length c, Σ = m^{-1}(I)):
   λ‖f_1+f_2‖² − ∫_Σ|f_1^+f_2^|² = ∫_ℝ D(m(ξ)) |f_1^(ξ) − (b̄/b)(m(ξ)) f_2^(ξ)|² dξ ≥ 0.
So ‖P_SP_Σ‖ ≤ ‖P_JP_I‖, |J| = |S|, |I| = |Σ|, for S = two intervals of equal length, any gap, every Σ (and with the roles exchanged). For Σ = I, one junction and 𝒪 = 1 this also reproves that λ is the largest eigenvalue.
[numerical] (D) for arbitrary inner 𝒪 FAILS for very unequal pieces: area 4, |J_1|:|J_2| = 0.05:0.95, a Blaschke product of degree 2 gives 1−λ = 0.84·(1−λ_0).

### 1.23 (7:02 PM) Theorem M2 is written out completely in `section_M2.md` (md5 in the final list). Numerical check of the identity (4.1) (three intervals Σ, complex f_i; code_A/check_identity.py): left side 0.1072655, right side 0.10713 + tail ≈ 0.00015. OK.
[fails] (D) for arbitrary inner functions and unequal pieces (see 1.21); so for unequal pieces the special form 𝒪 = e^{−2πih𝖣(y)} must be used.

### 1.24 A symmetric formula for the pair (S,Σ) [proved]
S = M^{-1}(J), Σ = m^{-1}(I) (Boole maps of degree M and N), 𝖷(t) = tP_0 + 𝖷_0 (M×M), 𝖣(y) = yP_0 + 𝖣_0 (N×N) as in 1.17. Then P_ΣP_S is unitarily equivalent to the integral operator L²(J;ℂ^M) → L²(I;ℂ^N) with the matrix kernel
   K(t,y) = (⟨e_0^M| ⊗ 1) exp(−2πi 𝖷(t)⊗𝖣(y)) (1 ⊗ |e_0^N⟩),
to be compared with the scalar kernel e(−ty) on J×I.

### 1.25 Numbers for unequal pieces, exponential scale
[numerical, code_A/delay_unequal.py] (D) with arbitrary Blaschke products fails also at the exponential scale: pieces 0.1:0.9, area 6: 1−λ = 0.21(1−λ_0); 0.25:0.75, area 6: 0.60.
[numerical, code_A/lp_tropical.py] For the TRUE pairs the tropical relaxation (types s_1, s_2 of the two parts, type s_1+s_2 of the determinant, hull type, gain −πh on the ghost set) gives, for Σ an interval (worst case by rearrangement), A/(½π|S||Σ|) ≤ 0.73 (s_2 = 0.5), 0.89 (0.3), 0.94 (0.2), all h ≥ 0.01; for s_2 ≤ 0.1 and h < 0.6 s_2 up to 1.015. So for two intervals of comparable lengths there is a lot of room; only small pieces at small distances are critical, and there the one-interval theorem with the hull of the other set helps: A ≤ π|hull Σ| max u_S.

### 1.26 (7:28 PM, corrected 7:29 PM) A pair-sum form of the relaxation (M = 2) [heuristic]
T_0 = log|f^|, T_i = log|f_i^| (relative to the tail level, positive parts). On Σ^c T_0 = 0 and T_1 = T_2 = m (support D). Besides the types s_1, s_2 of T_1, T_2: |f_1^|² − |f_2^|² has type 2s_1 (s_1 ≥ s_2) and is e^{T_0+T_1} up to constants; the determinant is e^{T_0+T_2}. So
  Λ(T_0+T_1) ≤ 2πs_1,  Λ(T_0+T_2) ≤ π(s_1+s_2),  Λ(T_1+T_2) ≤ −2πh on D,  ΛT_0 ≤ π(s_1+s_2+h).
**Consequence.** Let ξ_1 be the maximum point of T_0 (T_0 = T_1 = A there), τ the exit time from Σ, u = u_Σ(ξ_1) ≤ |Σ|/2. The first inequality gives 2A ≤ E m(X_τ) + 2πs_1u. As T_2 = m on D and T_2 ≤ πs_2u_{Σ∪D}, E m(X_τ) ≤ πs_2(u_{Σ∪D}(ξ_1) − u). Hence 2A ≤ π(2s_1−s_2)u + ½πs_2(|Σ|+|D|) ≤ πs_1|Σ| + ½πs_2|D|, that is
  (P)  A ≤ ½πs_1|Σ| + ¼πs_2|D|,  which is ≤ ½π|S||Σ| as soon as |D| ≤ 2|Σ|.
By (G1) for M = 2, h|D| ≤ ½|S||Σ|, so **h ≥ |S|/4 suffices** (heuristic level: the passage from log|f_i^| to T_i is not written out).
**LP with the pair-sum constraint** (code_A/lp_tropical.py, n = 40, only s_2 ∈ {.1,.05,.03}, h ∈ {.003,.01,.03}, |S| = 1), A/(½π|S||Σ|):
  s_2 = .1: .975/.971/.952;  s_2 = .05: 1.0033/.9988/.9836;  s_2 = .03: 1.0082/1.0052/.994  (h = .003/.01/.03).
Three cautions. (a) Three of these nine values are > 1. (b) The hull constraint alone gives ≤ 1+h, so 1.0082 at h = .003 contains a discretization error ≥ .005; the sign of (value − 1) is therefore undecided there. (c) For h ≤ .01 the best R is 4, the end of the search grid: the values are only lower bounds for the relaxation. A finer grid and larger R are needed before any conclusion.
[withdrawn] The first version of this entry said "≤ 1 for s_2 ≥ 0.05 (h ≥ 0.003)", which contradicts the value 1.0033, and gave the sufficient conditions h ≥ 0.03|S| and s_2 ≥ 0.18|S| without a derivation. Do not use them.

### 1.27 (7:32 PM) Refinement of the LP: the relaxation has no margin for small gaps [numerical, code_A/lp_refine.py]
s_2 = .05, h = .003 (hull bound 1.003), values for R = 2/4/8:  n = 20: .9958/1.0095/1.0153;  n = 40: .9896/1.0033/1.0092;  n = 80: .9865/.9986/1.0036. The values decrease with n (first-order error) and increase with R. So the excess over 1 seen in 1.26 is mostly a discretization error, but the limit (n, R → ∞) lies so close to 1 that these numbers do not decide its sign.
[fails: no margin] So the relaxation cannot be expected to prove exponent π for two unequal intervals when s_2 and h are both small; there one needs more information than types and determinant, for instance (SH) of 1.15.
section_M2.md was re-read line by line: the proof stands; one wording was made precise in Section 4 (the functions q are bounded but not continuous at the real poles μ_k of m; this is a finite set and does not matter).

### 1.28 (7:53 PM) The gap function: what controls (SH) [proved up to local constants]
N = 2, Σ_1 = [a_1,b_1] left of Σ_2 = [a_2,b_2], gap G = (b_1,a_2), g = |G|. Notation of 1.16: ν_j, 𝖬_ij, x ∈ S. Let ℓ_i(y) = the functional F ↦ F_i(y).
For G_0 = (F_1,F_2) ∈ V the function (t−x)/(t−y)·ν_2(t) on S^c represents the functional 𝖬_12(y)ℓ_1(y) + 𝖬_22(y)ℓ_2(y). For y → t ∈ S^c we have ℓ_1(t) + ℓ_2(t) = ℓ_0(t), ‖ℓ_0(t)‖ = O(1). Put **φ = 𝖬_22 − 𝖬_12**. Then
  (GF1)  θ(t) + log|φ(t)| ≤ θ_2(x) + C on S^c,  φ(x) = 1.
**φ is entire with spectrum in the gap G**: φ(y) = e(a_2(x−y)) + (y−x)∫[e(a_2(t−y)) − e(b_1(t−y))]/(t−y)·ν_2(t)dt, and [e(a_2u) − e(b_1u)]/u = 2πi∫_G e(ξu)dξ has no pole.
Consequences. (a) log|φ| has type ≤ πg, so E_x log|φ(X_τ)| ≥ −πg·u_S(x); with (GF1): θ_2(x) ≥ E_xθ(X_τ) − πg u_S(x) − C, and by 1.16 θ_1(x) ≤ π|hull Σ|u_S(x) + C. This is a second proof of the hull bound.
(b) **(SH) for θ_2 at x follows from E_x log|φ(X_τ)| ≥ −C.** So a violation of (SH) needs a function with spectrum in the GAP of Σ which is 1 at x ∈ S and small on S^c, i.e. concentration for the pair (S, G).
(c) With φ_1 = 𝖬_21 − 𝖬_11 (also spectrum in G): det 𝖬 = 𝖬_11φ − 𝖬_12φ_1, |𝖬_ij(t)| ≤ Ce^{θ_j(x)}, |φ_1(t)| ≤ Ce^{θ_1(x)−θ(t)} on S^c, and by 1.16 log|det 𝖬(t)| = θ_1(x)+θ_2(x)−θ(t) in the mean. So for most t one of the two products has maximal size.
For general N: 𝖬_ij − 𝖬_{i+1,j} is entire with spectrum in the gap between Σ_i and Σ_{i+1}.
Open: to exclude E_x log|φ(X_τ)| < −C.

### 1.29 (7:55 PM) (SH) is a statement about the number of zeros (Sturm–Hurwitz type) [heuristic, semiclassical]
N = 2, Ω = ℂ∖S^c, G_Ω its Green function; ∫_S G_Ω(x,t)dt = πu_S(x). D_0, D_1, D_2 as in 1.8 (on D_i the function θ_i is the smallest one for i = 0; D_1 = {θ_0=θ_1>θ_2} ∋ +i∞, D_2 = {θ_0=θ_2>θ_1} ∋ −i∞). Zeros: F_1 on ∂D_1∩∂D_0, F_2 on ∂D_2∩∂D_0, F on Γ_12 = ∂D_1∩∂D_2 (and on S^c). F has type |hull Σ| and θ_0 = 0 on S^c. Hence for x ∈ S with θ_1(x) = θ_0(x):
  θ_1(x) = π(|Σ|+g)u_S(x) − ∫G_Ω(x,w)dμ(w),  μ = zeros of F on Γ_12.
So **(SH) at x ⟺ ∫G_Ω(x,·)dμ ≥ πg·u_S(x)**: seen from x, F has at least as many zeros in Ω as a sequence of density g = |gap of Σ| on S. The gap function φ of 1.28 has the same zeros.
This is the setting of the Sturm–Hurwitz theorem for functions with a spectral gap (a REAL function whose spectrum avoids an interval of length g has sign changes of density ≥ g). Mechanism of that theorem: if F had fewer sign changes, take φ with spectrum in the gap and the same sign changes; then Fφ ≥ 0, but ∫Fφ = 0.
Here: if ∫G_Ω(x,·)dμ < πg u_S(x), there would be a φ with spectrum in G, the zeros of F in Ω, |φ| ≤ 1 on S^c and |φ(x)| exponentially large; then ∫_S Fφ = −∫_{S^c}Fφ would be impossible IF Fφ had no cancellation on S. This is the case for real F (σ_1 = σ_2, gap centred at 0). To do: F complex (σ_1 ≠ σ_2), and N > 2 (several gaps).

### 1.30 (7:56 PM) The free boundary problem behind (SH), N = 2 [heuristic, semiclassical]
Unknown: θ ≥ 0 on S^c and ℂ = D_0 ∪ D_1 ∪ D_2. Let h = harmonic extension of θ to Ω, v_S = Martin function of Ω (v_S = u_S on S, ~|Im y| at ±i∞), ω = h + π|Σ|v_S = m + l, d = m − l ≥ 0.
 (T1) d = 0 on all interfaces and d continues across them as −d;  d = 2π(σ_i+g)M_{D_i} in D_i, i = 1, 2 (M = Martin function at ±i∞).
 (T2) on S^c ∩ D_0: d = ω = θ (that is l = 0), and m = (ω+d)/2 is harmonic across S^c ∩ D_0. On S^c∖D_0: θ = 0.
 (SH) on S ∩ D_1:  d ≤ π|Σ|v_S − h, that is θ_2 = l ≥ h.
Remarks. (a) In D_1 the function θ_2 − h is harmonic, on ∂D_1 it equals ½(π|Σ|v_S − h), and at +i∞ it has slope −2πa_2, which can be changed by a modulation (adding c·Im y changes nothing on ℝ). (b) At g = 0 there is equality in (SH). So (SH) would follow from monotonicity of θ_1(x) in g. All upper bounds by types contain g with a negative sign (gain −πg in D_0) except the hull bound for θ_0. (c) [numerics needed] whether the hull bound is ever needed in the true two-dimensional problem; in the one-dimensional LP of 1.26 it is needed for small gaps.

### 1.31 (8:00 PM) Numerical evidence: θ_i(x) decreases when the gap of Σ opens, for every x ∈ S [numerical, code_A/mono_gap_theta.py, mono_gap_scale.py]
N = 2, S with 2 or 3 components, 6 (coarse grid of g) and 4 (56 values of g ≤ 2) configurations, areas 2 to 13.5. (i) The rises of g ↦ θ_i(x;g) are bounded: at most 0.45 (area 6.5), and they do not grow with the area (at area 13.5: at most 0.31), while max_x θ_1 falls by 0.8 to 2.1 units between g = 0 and g = 2 at area 6.5. So exact monotonicity is false, monotonicity up to O(1) is consistent with the data. (ii) Comparison with g = 0 (this is (SH)): θ_i(x;g) − θ_i(x;0) ≤ 0.18 for areas 3.9 and 6.5, and ≤ 0 for all tested g and x for areas ≥ 8.8. Only four configurations, double precision, no larger areas.

### 1.32 Linearization in g: a comparison of harmonic measures on a Riemann surface [heuristic, semiclassical]
Let R → ℂ be the double cover on which m and l are exchanged at the interfaces, with sheets B (value m) and T (value l). By (T2) the function L = m on B, l on T is harmonic on R′ = R∖(S^c lifted to T only), and L = 0 on this slit: **on the sheet T the set S^c kills, on the sheet B it is invisible.** The four ends are T±, B± (over ±i∞). Let H_e be the positive harmonic function of slope 1 at the end e. In the frame b_1 = 0
  L = 2π[σ_1H_{B+} + σ_2H_{B−} − gK],  K = H_{T+} − H_{B−} (= H_{T−} − H_{B+} on ℝ),  ∂_gL = −2πK.
So monotonicity in g ⟺ **K ≥ 0 over S on both sheets**: a Brownian particle on R′ started over x ∈ S reaches the end T+ with at least the same weight as the end B−.
If σ_1 = σ_2, everything is symmetric with respect to ℝ, Γ_12 ⊂ S, and the reflection principle on Γ_12 gives K ≥ 0. [heuristic proof; this case is already covered by 1.6 and by Theorem M2.]
Open: σ_1 ≠ σ_2, where Γ_12 is not on the real line and the reflection argument does not apply.

### 1.33 (8:02 PM) Unequal lengths σ_1 ≥ σ_2: reduction to the position of the zeros of F_2 [heuristic, semiclassical; uses (O)]
(O) θ_1 ≥ θ_2 on ℝ, i.e. D_2 ⊂ ℂ_−. (Numerically true up to O(1), 1.18.) Then all triple points and Γ_12 lie in the closed lower half-plane, and R′ is: an α-plane (carries θ_0 = log|F|, killed on S^c) and a β-plane (carries λ = min(θ_1,θ_2) in D_1 ∪ D_2, = θ_1 = θ_2 in D_0; killed only on Z = {θ = 0} ⊂ S^c), glued crosswise along the cut Γ_12 ⊂ ℂ_−. The function λ is superharmonic in ℂ∖Z, with mass μ = μ_12 (zeros of F) on Γ_12.
Let ρ = λ|_ℝ (= θ on S^c, = θ_2 on S), U = ℝ∖Z, β = density on ℝ of the balayage of μ from ℂ_− to ℝ. Comparing the normal derivatives from above and below:
  Λρ = π(β − g) on U,  Λ(θ_1|_S·1_S) = π(|Σ| + g − β) on S.
Since D_2 ⊂ ℂ_−, the harmonic measure of D_2 from −i∞ has balayage dt, so β = σ_2 + g − β_2, where β_2 ≥ 0 is the balayage of the zeros of F_2 (on Γ_20 = ∂D_2∩∂D_0). Hence
  **(SH) ⟺ G_S[β_2] ≤ σ_2u_S on S** (G_S = Green operator of the Cauchy process killed off S), and it is enough that **β_2 ≤ σ_2 on S**: the zeros of F_2 have moved away from S, towards the points below D_0 ∩ S^c.
Probabilistic form: β_2(t)/(σ_2+g) = probability that a Brownian particle started at t ∈ ℝ and conditioned to go to −i∞ in ℂ_− enters D_2 for the last time through Γ_20.
Not proved: (O), and β_2 ≤ σ_2 on S. Both can be tested by computing the zeros of F_2 for extremal F.

### 1.34 (8:07 PM) Symmetric case: maximum principle for ∂_gθ_i ≤ 0; what breaks for unequal lengths [heuristic, semiclassical]
Setting of 1.32. K_B, K_T = values of K on the two sheets over ℝ; in the α/β notation of 1.33 K_α, K_β.
**σ_1 = σ_2.** Conjugation is a symmetry, Γ_12 = E ⊂ S, and K_α = K_β = k on E. Comparing normal derivatives:  ΛK_β = ½ on D_0 ∩ ℝ;  K_α = 0 on S^c;  the sum 𝔈 = K_α + K_β satisfies Λ𝔈 = 0 on S, 𝔈 = K_β on S^c.
Suppose min K_β = −ε < 0. It is not attained in D_0 (there ΛK_β = ½ > 0, but Λf ≤ 0 at a minimum), so it is attained at x_0 ∈ E. Then −2ε = 𝔈(x_0) ≥ min(0, min_{S^c}K_β) ≥ −ε, a contradiction. So K_β ≥ 0, then 𝔈 ≥ 0 on S, k ≥ 0 on E: θ_1 = θ_2 decreases in g at every point, and (SH) follows from the case g = 0.
**σ_1 > σ_2 [fails: why].** Γ_12 ⊂ ℂ_− is a curve with two different sides; the values p, q of K on them are independent, only p + q = Im z + e(z) is known (e = harmonic extension of K_β|_{S^c}), and the step "−2ε = 𝔈(x_0)" is lost. A maximum principle can only work if it uses the free boundary condition d = 0, |∂_nd| equal on both sides of Γ_12 (the S-property).
**Coulomb gas picture** (S ⊂ 𝕋, Σ = n integers in two blocks with g missing integers in between): F has n zeros y_i on S^c and g zeros w_j on Γ_12; the rectangular Schur function is s_λ(y) = E_{W∈U(g)} det(W)^{−n_2}∏_i det(1+y_iW), so the w_j are the eigenvalues of W ("one particle for each missing frequency"). For equal blocks the saddle point is real, and (y,w) maximizes the strictly concave energy I(ν,ν) + 2I(ν,μ) + 2I(μ,μ), I = ∬log|z−z′|. For unequal blocks w lies on an S-curve in the complex plane. Taking absolute values under E_W gives the hull bound.

### 1.35 (8:14 PM) Where the one-dimensional relaxation suffices, and where not [numerical, code_A/lp_fine.py, lp_map.py]
Graded mesh (R up to 48), second-order kernel. Test on Λu = 1 on an interval: u(0) is underestimated by 0.47/0.32/0.21 % for n = 20/40/80 (edge effect), so all values below are divided by this factor; remaining error presumably ±0.002. |S| = 1, n = 40, value A/(½π|S||Σ|):
  s_2 = .02: 1.0009 (h=.001), 1.0029 (.003), 1.0004 (.01), .992 (.03), .985 (.1);   s_2 = .05: 1.0009, 1.0029, .993, .977, .963;
  s_2 = .08: .996, .989, .978, .959, .939;   s_2 = .1: .984, .976, .964, .945, .923;   s_2 = .2: .906, .895, .879, .861, .836.
So for s_2 ≥ 0.08|S| the constraints of 1.26 give exponent < π for all tested h; for s_2 ≤ 0.05|S| and h ≤ .003|S| the relaxation is not better than the hull bound 1+h, i.e. **it does not prove π there** (this decides the question left open in 1.27). No dual certificate has been extracted; this is not a proof. **Caveat (added 8:43 PM): all these runs use Σ = ONE INTERVAL. That an interval is the worst Σ for the relaxation is only a rearrangement heuristic (it is not proved for the constraints with T_1 = T_2 = m on D), so the table says nothing rigorous, and not even numerically tested, about other Σ.**

### 1.36 New mechanism: convexity under translations [plan; key estimate open]
(Conv) For S = S′ ∪ (S″+h), S′ left of S″, the function h ↦ A(S′∪(S″+h), Σ) is convex on (0,∞) up to o(|S||Σ|) (bounded number of intervals, semiclassical scaling).
**(Conv) ⇒ exponent π for all finite unions (Core):** a convex bounded function on (0,∞) is non-increasing, so closing the gap does not decrease A; |S| is unchanged and the number of intervals of S drops by one. After M−1 steps S is an interval, and the one-interval theorem applies. 
**Why it is plausible.** K(h) = P_SP_ΣP_S on L²(S′)⊕L²(S″) has the cross terms 1_Σ^(x−y−h), entire in h (Σ bounded). So R(h) = (1−K(h))^{-1} is meromorphic, U(h) = log‖R(h)‖ is subharmonic, and U = 2A on ℝ. If
  (V)  U(h_1+ih_2) ≤ U(h_1) + C for |h_2| ≤ r,
then U(h_1) ≤ mean of U over circles ≤ mean of U(h_1 + r cos φ) + C, that is approximate convexity on ℝ; with r = ε|S| the total error is O(ε^{-2}), independent of |S||Σ|.
Semiclassically A = Re 𝒜 with 𝒜 holomorphic in the end points, so (V) says: moving S″ in the imaginary direction does not increase A.
Checks: Σ an interval, h → 0 (A ≈ A_0 − c/log(1/h)) and h → ∞ (A ≈ A_1 + c/h²) are both convex. For combs (unbounded number of pieces) (Conv) must fail (1.8), because oscillating terms e(h(ξ−ξ′)) grow in the imaginary direction.
Next: test (Conv) and (V) numerically before trying to prove them.

### 1.37 (8:16 PM) First test of (Conv) and (V) [numerical, code_A/conv_shift.py; small sample]
4 shapes (2|2, 2|2, 3|2, 2|3 intervals), 2 scales (areas 6.5 and 11.5), h = .1,…,2 in units of |S|/2.
(Conv): A(h) falls from h = .1 to h = 2 in all 8 runs (for example 8.97 → 8.11, 6.85 → 5.23), with superposed oscillations; largest increase over one step .1: 0.17; most negative second difference: −0.58 (step .1), −0.48 (step .2). So exact convexity is false; the data are compatible with convexity up to O(1).
(V): U(h_1+ih_2) − U(h_1), h_1 ∈ {.2,.6}, h_2 ∈ {.05,.1,.2}, best modulation c: between −2.8 and +1.52, for U(h_1) between about 4 and 17. No clear growth with the area, but two scales are not enough to decide.

### 1.38 Second variation in the end points [heuristic, semiclassical]
Outward coordinates of the end points e_i of S, s_i = +1 (right end), −1 (left end). For fixed x let f = θ_1(x); near e_i, L ~ κ_i√dist and G_{R′}(x_B,·) ~ γ_i√dist on R′; κ_i ≥ 0, γ_i > 0. Then ∂f/∂out_i = c κ_iγ_i and for i ≠ j
  ∂²f/∂out_i∂out_j = c′(κ_iγ_j + κ_jγ_i)B_ij > 0,  B_ij > 0 = coefficient of G_{R′} at (e_i,e_j).
By translation invariance only cross terms between the groups S′ and S″ enter the second derivative in h; with the motion of the maximum point x* included:
  A″(h) = −Σ_{i∈∂S″, j∈∂S′} s_is_j c′(κ_iγ_j+κ_jγ_i)B_ij − ab/(a+b),  a = ∂_x∂_hf, b = −f_xx − a, a+b = −f_xx > 0.
If x* ∈ S′ and a < 0, the last term is > 0. So (Conv) at x* ∈ S′ would follow from Σ s_is_j(κ_iγ_j+κ_jγ_i)B_ij ≤ 0: an alternating double sum over ordered end points, as for a totally positive kernel B.
Open: this sign. First case to do: Σ an interval, where R′ is the slit plane and everything is explicit.

### 1.39 (8:24 PM) (Conv) for Σ an interval: complete monotonicity in the gap [proved]
**Lemma CM.** Let S′ ⊂ (−∞,0], S″ ⊂ [0,∞) be finite unions of bounded intervals, S_h = S′ ∪ (S″+h), h > 0, u_h = u_{S_h} (Λu = 1 on S_h, u = 0 off S_h). For x ∈ S′ the function h ↦ u_h(x) is completely monotone on (0,∞); the same for u_h(x+h), x ∈ S″. Hence it is convex and non-increasing, extends analytically to Re h > 0, and |u_{h_1+ih_2}(x)| ≤ u_{h_1}(x); max u_h is convex and non-increasing.
*Proof.* Let G′, G″ be the Green operators of Λ on S′ and S″ (positive kernels, independent of h) and J_h the operator with kernel 1/(π(h+z−y)²) (y ∈ S′, z ∈ S″), the jump rate between y and z+h. Write u = (u′,u″) on S′ and S″ (shifted back). For y ∈ S′ the equation Λu = 1 reads Λ_{S′}u′ − J_hu″ = 1, so u′ = G′1 + G′J_hu″, and in the same way u″ = G″1 + G″J_h^Tu′. Iteration gives
  u′ = Σ_{n≥0}(G′J_hG″J_h^T)^n(G′1 + G′J_hG″1),
a convergent series with non-negative terms (it counts the crossings between S′ and S″+h before the exit; E_xτ < ∞). Since 1/(h+z−y)² = ∫_0^∞ s e^{−s(z−y)}e^{−sh}ds with z − y ≥ 0, every kernel is completely monotone in h; products and positive combinations are completely monotone, and so is the limit. The supremum of convex non-increasing functions is convex and non-increasing. ∎
**Corollary** [known, new proof]: max u_S ≤ |S|/2: close the gaps one after the other (u_h(x) increases to its limit as h → 0+).
[numerical check, code_A/conv_interval.py] 500 tests, up to 6 components, hyperelliptic formula: no violation of convexity or monotonicity.
**Use.** For N = 1 this is (Conv) and (V) without error term at the level of A = π|Σ|max u_S. For N ≥ 2 the analogue would be: A is a critical value over the branch points z_k of the double cover R′ (1.32); for rigidly attached branch points one expects complete monotonicity, but critical points of a harmonic function of z_k are saddles, so convexity of the critical value needs an additional sign.

### 1.40 (8:26 PM) Moving the gap of Σ to the end: (SH) reduces to the positivity of one function κ [heuristic, semiclassical; uses (O) of 1.33 along the path]
N = 2, |Σ| and g fixed; p = parameter that moves the gap to the end where the smaller piece is: σ_1 → σ_1+p, σ_2 → σ_2−p. At the end σ_2 = 0, Σ is one interval, θ_1 = π|Σ|u_S on S, that is G_S[β−g] = 0, β = g on S (β, U, Z, G_S as in 1.33). So **(SH) follows if β is non-increasing in p on S** (β ≥ g on S then holds along the whole path).
Linearization: ∂_pL = 2πY, Y = H_{α+} − H_{α−} (ends of the α-plane). The double cover of ℂ_− has its deck symmetry, so the jump kernel J(x,y) = 1/(π(x−y)²) of the lower half-plane splits into J = J_e + J_o (even/odd number of crossings of Γ_12), both ≥ 0, symmetric, equal on both sheets; similarly the escape rate to −i∞: 1 = e_e + e_o. With 𝒥w = ∫J_o(·,y)w(y)dy, W = Y_α − Y_β, κ := e_o − 𝒥W:
  2ΛY_α = κ on S (Y_α = 0 off S),  2ΛY_β = −κ on U (Y_β = 0 on Z),
so Y_α = ½G_Sκ, Y_β = −½G_Uκ, W = ½(G_S+G_U)κ, ∂_pβ = −κ, and
  **(1 + ½𝒥(G_S+G_U)) κ = e_o ≥ 0 on U.**
If κ ≥ 0: β decreases, θ_0 increases on S (first version: "θ_1 increases on S"; this is wrong in D_0 ∩ S, where θ_1 = θ_2 decreases, see 1.41), θ_2 decreases, (O) is preserved, and (SH) follows. All kernels in the equation are positive, but this does not give κ ≥ 0 at once (the Neumann series alternates).
For the opening of the gap (∂_g, 1.32) the same computation gives ∂_gβ = 1 − κ′ with κ′ = e_e − 𝒥(K_β−K_α); there κ′ must change sign (negative on S, positive on S^c∩D_0), so the path in p is the better one.
To do: decide the sign of κ, first in a computable geometry.

### 1.41 (8:29 PM) Test of the consequences of κ ≥ 0 [numerical, code_A/gap_position.py, gap_position2.py, gap_position3.py]
|Σ| fixed, g ∈ {.1,.4}, σ_1/|Σ| from .5 to .97, 4 sets S (2 or 3 intervals), areas 6.5, 9.7, 13.5 (24 runs).
- θ_2 decreases on S and off S: largest rise 0.48, while max θ_2 off S falls from up to 4.3 to 0.
- "θ_1 increases on S" is FALSE: drops up to 1.2, growing with the area for g = .1 (0.59, 0.75, 1.20 for S = [1.4,.6]). The four worst points lie at relative distance .03 from an end point of S next to its gap; there θ_1 ≈ θ_2 > θ_0 by 1 to 1.4 at the start (the point is in D_0), θ_1 decreases together with θ_2 until it meets θ_0, then follows θ_0.
- The correct prediction is "θ_0 increases on S": largest drop 0.98 (area 6.5), ≤ 0.28 at area 9.7, ≤ 0.52 at area 13.5, no growth with the area; the total increase is up to 6.5.
So the data support κ ≥ 0 at the exponential scale (4 sets S only). For g small there is little room, so larger areas (multiple precision) would be a better test.

### 1.42 (8:31 PM) Idea V (virial identity at the node of the spectral curve) [plan, semiclassical; constants and signs to be checked]
Let κ_{M,N} = sup of 2A/(|S||Σ|) over semiclassical pairs with at most M, N intervals. If it is > π it is attained (after merging or dropping components) at a pair where A/(|S||Σ|) is stationary; then ALL end-point derivatives are equal:
  ∂A/∂out_e = p := A/|S| for e ∈ ∂S,  ∂A/∂out_b = q := A/|Σ| for b ∈ ∂Σ.
Spectral curve Γ with functions z (position), ξ (momentum): simple poles of ξ over the e_i (z−e_i has a double zero), simple poles of z over the b_j; the ground state sits at a double point (node) (x*,ξ*) of Γ, A is the action ∫ξdz between its two preimages P_±, and Ω = the differential of the third kind with poles at P_±. Then ∂A/∂e_i = residue term k_iω_i, and the trace over the sheets is
  (Tr) Σ_{P: z(P)=z} (ξ(P)−ξ*) Ω(P)/dz = const·Σ_i s_ip_i/(z−e_i),
in the same way with z and ξ exchanged. With p_i = p: Σ_is_i/(z−e_i) = ∫_S ds/(z−s)².
At z = x*: the two node sheets contribute c := |slope dξ/dz| of the branches at the node, the right side is −p·F_S(x*), F_S(x*) = ∫_{S^c}ds/(s−x*)² **≥ 4/|S|** (rearrangement, equality only for an interval centred at x*). On the ξ side the slope is 1/c. Hence
  (p F_S(x*) − o_z)(q F_Σ(ξ*) − o_ξ) = const = 4π² (value for two intervals),
o_z, o_ξ = contributions of the sheets that do not pass through the node. If o_z ≤ p(F_S − 4/|S|) and o_ξ ≤ q(F_Σ − 4/|Σ|), then 16A²/(|S||Σ|)² ≤ 4π², i.e. **A ≤ ½π|S||Σ| for all M, N.**
For N = 1 there are only two sheets over z, so o_z = 0. To do: check (Tr) and the constant numerically for N = 1; find the sign of o_z in general.

### 1.43 (8:33 PM) Idea V tested [numerical, code_A/virial.py; 9 shapes, areas 9.7 and 13.5]
Exact form: with f = θ_1 near its maximum x*, p_i = ∂A/∂out_i, V = Σ_is_ip_i/(e_i−x*):
  V = |f_xx(x*)| + o_z,  o_z = Σ over the other lifts of x* in R′ of (L_xG_x − L_yG_y), frame with L_y(x_B) = 0;  |f_xx||f^_ξξ| = 4π².
- N = 1: o_z/V = .019, .026, .018, .046, .023, decreasing with the area for each shape: the identity V = |f_xx| is confirmed. [It is the variation of A under the vector field 1/(x−x*).]
- |f_xx||f^_ξξ|/4π² = .82 to .93 for the valid runs with N = 1 and M = 1, 2, 3, increasing with the area: compatible with 1. Two runs with N ≥ 2 (3|2 at area 9.7, and [1,1]|[.5,.5] at area 9.7) give 2.9 and 0.10: there the maximum of |ψ| is not a single Gaussian peak and the fit is meaningless; they are not used. The run 1|1 at area 13.5 is invalid (1−λ below double precision).
- **[fails] o ≤ 0 is false**: for N ≥ 2, and on the ξ side for M ≥ 2, o/V is often positive (.10 to .41 in the usable runs), sometimes slightly negative (−.005 to −.15). So the simple version of 1.42 does not work; one needs the quantitative bound o_z ≤ p(F_S − 4/|S|) at stationary pairs, which cannot be tested directly because no stationary pair with M ≥ 2 or N ≥ 2 is known.
**What remains usable** [heuristic]: branch points of R′ are stationary (L ~ w³ in the uniformizer w), so for every meromorphic v on the double of R′, real on the slits, with a simple pole at x_B and at most simple poles (in w) at the branch points, bounded at the ends, the variation z → z + εv gives
  Σ_is_ip_i v(e_i) = −|f_xx|·Res v  (up to the behaviour at the ends).
At a stationary pair this becomes |f_xx| = −p Σ_is_iv(e_i) for ALL such v (Res v = 1). It would be enough to find one v with −Σ_is_iv(e_i) ≥ 4/|S|.

### 1.44 (8:36 PM) Two reformulations; the sub-case named in the sheet [heuristic, semiclassical]
(a) On R′ let B_α, B_β be the positive harmonic functions of slope 1 at both ends of the α- resp. β-plane. Then K = ½(B_β − B_α): θ_i decreases in g at x iff a Brownian particle started at the lift of x escapes at least as easily on the β-plane (killed only on Z) as on the α-plane (killed on all of S^c). For the two lifts of the same point: couple the particles by the same planar path; as long as both live they are on opposite sheets and their contributions cancel, so K(z_α) + K(z_β) = E[K_β at the first hit of S^c∖Z].
(b) For x ∈ S ∩ D_1, σ_1 ≥ σ_2 (D_2 ⊂ ℂ_−):  **(SH) at x ⟺ P̂_x(first exit from D_2 through Γ_20) ≤ σ_2/(σ_2+g)**, where P̂_x is the law of the Brownian motion from −i∞ conditioned to hit x before S^c. [From G_S[β_2] ≤ σ_2u_S and ∫_{∂D_2}G_Ω(x,·)dω^∞_{D_2} = πu_S(x).]
(c) Argument principle in each component of D_0: (zeros of F on S^c∩D_0) = (zeros of F_1 on Γ_10) + (zeros of F_2 on Γ_20).
**The sheet says** (paragraph "What remains open"): the question is open already for Σ = two intervals whose distance is comparable to their lengths, E arbitrary. Theorem M2 settles this for EQUAL lengths. For unequal lengths the relaxation (1.35) suggests exponent π when the shorter interval has at least 8 % of the total length, any distance; a proof (dual certificate) is missing. (The relaxation was computed only for Σ = one interval, see the caveat in 1.35.)

### 1.45 (8:43 PM) Which constraints matter; a first analytic bound for unequal pieces [numerical: code_A/lp_drop.py, n = 30, Σ = one interval; the rest heuristic]
Values with constraints removed (all / no hull / no W / no Q / only Q / only W / only hull):
  s_2=.1, h=.001: .987/1.007/.995/1.001/1.106/1.072/1.001;  h=.01: .967/.972/.974/1.005/1.047/1.014/1.010;  h=.1: .923/.923/.930/.938/.939/.938/.955;
  s_2=.2, h=.001: .909/.937/.922/.983/1.017/1.027/1.001.  (The runs for s_2=.2, h ≥ .01 and s_2=.35 were not finished.)
So in these cases types + ghost gain + hull + pair-sum Q (without the determinant) already give < 1.
**Analytic bound.** Let 𝒬 = "exit from Σ into D, then return to Σ" (sub-Markov operator on functions on Σ), a(ξ) = E_ξm(X_τ), R = Σ_{k≥1}2^{−k}𝒬^k. On D, 2m ≤ (harmonic extension of T_1+T_2 from Σ); T_2 ≤ a + πs_2u; hull: T_1 ≤ π(1+h)u; Q: 2T_1 ≤ a + 2πs_1u. Hence a ≤ π(1+h+s_2)Ru and
  A ≤ ½π[s_1 + (1+h+s_2)·Ru(ξ_0)]  (|S| = |Σ| = 1),
which is ≤ ½π if (1+h+s_2)Ru(ξ_0) ≤ s_2. Ru(ξ_0) = E[Σ_k2^{−k}(k-th later visit time in Σ)]. If Ru ≤ 1/4 this covers s_2 ≥ 1/3 for small h, i.e. ratio of the lengths at most 2; larger h is covered by (P) of 1.26. To do: bound Ru for ARBITRARY Σ.

### 1.46 (8:48 PM) THEOREM U (two UNEQUAL intervals at positive relative distance, ARBITRARY Σ) [proof plan complete; to be written out in section_U.md]
Normalize |S| = 1, lengths s_1 ≥ s_2, gap h, |Σ| = T. V(h) = (1+2h)·artanh sin(π/(2(1+2h))).
Claim: C(S,Σ) ≤ C(1+T)^C e^{πT} for all measurable Σ, C = C(s_2,h), if one of the following holds:
 (U1) V(h) ≤ ½π(1+4s_2) and V(h) ≤ π(1+(½−s_2)/(1+h));   (U2) h ≥ 1/4.
Smallest h by (U1) (code_A/threshold_C1.py; V checked by an independent quadrature): s_2 = .05: .322;  .1: .152;  .2: .055;  .3: .025;  1/3: .020;  .4: .025;  .5: .037.
**Proof idea.** T_i = log⁺(|F_i|/ε), F_i = f_i^, ε² = δ, G = Σ ∪ {|F_1+F_2| > ε}, |G| ≤ T+1; on G^c |T_1−T_2| ≤ log 2. ΛT_i ≤ πs_i everywhere; Q = |F_1|²−|F_2|² has type 2s_1 and |Q| ≤ ε(|F_1|+|F_2|) on G^c.
Ghost inequality, rigorous form: P = F_1·conj F_2 is e(hξ) times an H¹ function of ℂ_+; where |F_1+F_2| ≤ ε and |F_i| > e^Kε, arg P = π + e(ξ), |e| ≤ 2e^{−K}; the inner factor has increasing argument, so Λ(T_1+T_2) ≤ −2πh + e′(ξ) there. The term e′ is integrated by parts against the occupation density; with K = C log T the error is O(1).
Then T_1+T_2 ≤ v + O(log T), v = sup_τ E∫_0^τ(π1_G − 2πh1_{G^c})dt, and max v ≤ v for the interval of measure |G| (rearrangement) = V(h)|G|. At ξ_0 with |F(ξ_0)| maximal, a = E max(T_1,T_2)(X_{τ_G}) ≤ ½(v(ξ_0) − πu_G(ξ_0)) + …
 Case 1 (Q not small at ξ_0): 2A ≤ a + 2πs_1u(ξ_0), hence A ≤ ¼v(ξ_0) + π(s_1−¼)u(ξ_0) ≤ ½πT if V ≤ ½π(1+4s_2).
 Case 2 (|F_1| ≈ |F_2| at ξ_0): A ≤ a + πs_2u and A ≤ π(1+h)u (hull) give A(1+(½−s_2)/(1+h)) ≤ ½V T.
 (U2): |{T_i>K}∖G| ≤ |G|/(2h) (ghost, total mass), T_2 ≤ πs_2u_O; Case 1 gives (P) of 1.26; Case 2 needs a separate check for s_2 > 1/3 (there (U1) applies, since V(1/4) = 1.97 < ½π(1+4/3)).
This settles the sub-case named in the sheet ("two intervals whose distance is comparable to their lengths, arbitrary E") for distance ≥ ¼(total length), and for smaller distances in the range (U1). Not covered: a short second interval at a small distance.

### 1.47 (8:52 PM) THEOREM U is written out in `section_U.md` [proved]
**Theorem U.** S ⊂ J_1 ∪ J_2, intervals of lengths l_1 ≥ l_2 at distance d, l = l_1+l_2, d ≥ l/4 and d ≥ l·l_2/(2l_1); Σ any set of finite measure, T = l|Σ|. Then C(S,Σ) ≤ C(1+T)^C e^{πT}, C = C(d/l).
The proof uses Lebesgue measure for the ghost inequality (no occupation densities), so it is simpler than the plan in 1.46, but weaker than (U1): the second condition on d is needed for the case |F_1| ≈ |F_2| at the maximum. It is satisfied if l_2 ≤ l_1/2 (given d ≥ l/4) or if d ≥ l/2.
Re-read once completely after writing: Lemma 4 was corrected (the bound of the variation is CT²). Relation to the sheet: this settles "two intervals whose distance is comparable to their lengths, arbitrary E" for distance ≥ half the total length, and for ≥ a quarter if one interval is at most half as long as the other; for equal lengths Theorem M2 covers every distance.
Open for two intervals: unequal lengths at smaller distance. Next: (U1) with occupation densities.

### 1.48 (8:56 PM) THEOREM U′ and Corollary (section_U.md, Section 4) [proved]
**Corollary (two intervals of ANY lengths).** S ⊂ J_1 ∪ J_2 with |J_1|+|J_2| = l and dist(J_1,J_2) ≥ l/4, Σ any set of finite measure, T = l|Σ|: C(S,Σ) ≤ C(1+T)^C e^{πT}, C = C(d/l).
**Theorem U′.** The same for smaller distances if (4.1): V(h) ≤ ½π(1+4s_2) and V(h) ≤ π(1+(½−s_2)/(1+h)), h = d/l, s_2 = l_2/l, V(h) = (1+2h)artanh sin(π/(2(1+2h))). Smallest h: s_2 = .1: .152; .2: .055; .3: .025; 1/3: .020; .4: .025; .5: .037 (equal lengths: every distance by Theorem M2).
New points of the proof: (i) optimal stopping bound with rearrangement for ARBITRARY Σ (Lemma 6, full proof including v ≥ 0); (ii) the error ϑ′ in the ghost inequality is removed by ζ_1 = −𝓗(ϑχ_N), whose sup norm is O(Te^{−K}); no occupation densities, no counting of components.
Checked once line by line after writing. This covers the sub-case named in the sheet for all distances ≥ l/4 and a range below. Open for two intervals: unequal lengths at smaller distance than (4.1), in particular a short interval close to a long one.
**Next (Theorem G, plan):** the same method for M intervals of length ≤ s with gaps ≥ h: log C ≤ ((s+h)γ(s/(s+h)) + η)|Σ| + C(M,h/s,η), hence exponent π for |S| as soon as (s+h)γ(s/(s+h)) ≤ π|S|; for M equal intervals of length s this needs only h ≥ x_M·s with x_2 ≈ .073, x_3 ≈ .012. For M ≥ 3 the switching between the top functions costs log M per passage, so coarse-graining in time is needed (loss η|Σ|; the combs of 1.13 show that C must depend on M).

### 1.49 (8:59 PM) Plan of THEOREM G (M intervals, arbitrary Σ) [plan; all steps available]
**Claim.** S ⊂ ∪_{k≤M}J_k, |J_k| ≤ s, mutual distances ≥ h; for every η > 0: C(S,Σ) ≤ C(M,h/s,η)·exp([(s+h)γ(s/(s+h)) + ηs]|Σ|), γ(q) = 2artanh sin(πq/2), for every Σ of finite measure.
As h/s → ∞ the bracket is πs(1+O((s/h)²)): the "separated pieces" theorem of the sheet with an explicit and modest K(η), independent of M.
Exponent π|S||Σ| follows if (s+h)γ(s/(s+h)) ≤ π|S|; for M equal intervals: h ≥ x_M s, x_2 = 0.0731, x_3 = 0.0123, x_4 = 0.00242.
**Proof plan.** s = 1. (a) Turán reduction as in the sheet, applied to F = f^ and G = {|F| > ε}: grid of length cT; G* = union of the cells with |I∩G| > (1−κ)|I| (at most 2/c cells, |G*| ≤ |G|/(1−κ)); outside G*: |F| ≤ ε′ = εe^{ηT}. (b) T_k = log⁺(|F_k|/ε′), m = max T_k; in a neighbourhood G** of G* of width c′T use the T_k with T_k = m at the starting point: rate ≤ π. (c) Outside G**: partial sums L_k = F_1+…+F_k, R_k = F − L_k; for some k, ½(T_{L_k}+T_{R_k}) ≥ m − C; Lemma 3 and the correction of Lemma 7 for the pair (L_k,R_k) give the rate −πh until G* is hit; there m ≥ T_{L_k} − log M. (d) Each cycle costs C + log M and needs a jump over the distance c′T; so the mean number of cycles is ≤ 1 + C·(life time)/(c′T): bounded total cost. (e) Lemma 6 for f = π1 − πh1.
**Two intervals, all cases together.** min(hull bound, Theorem U, Theorem U′) gives for ALL pairs of intervals S and all Σ an exponent ≤ 1.092·π (worst case s_2 = 0.054, h = 0.092 on a grid; the bounds themselves are proved, the maximum was only computed on this grid).

### 1.50 (9:06 PM) THEOREM G is written out in `section_G.md` [proved]
As claimed in 1.49, with one additional step: consecutive intervals at distance > T³ are put into different clusters and the clusters are decoupled with a Gaussian cut-off, because otherwise the zero counts would depend on the length of the hull. So C = C(M,h/s,η) does not depend on the positions. Re-read once step by step.
Exponent π|S||Σ| for M equal intervals of length s, gaps ≥ x_M s: x_2 = .0731, x_3 = .0123, x_4 = .00242, x_5 = .000496 (for M = 2 every gap by Theorem M2).
**Two intervals, all lengths and distances:** the proofs in section_U.md give in general (l = 1, 2A = log 1/δ up to O(log T)) 2A/(πT) ≤ max(s_1 + s_2/(4h), s_2(1+1/(2h))) and ≤ max([V(h)+π(2s_1−½)]/(2π), V(h)/(π(1+(½−s_2)/(1+h)))), and the hull bound is 1+h. The minimum of the three is ≤ 1.0920 on a grid of 2001 × 4000 points, s_2 ∈ [0,½] (step .00025), h ∈ [.08,.3] (ratio 1.00033), maximum at s_2 = .0535, h = .092. For h ≤ .08 the hull bound gives ≤ 1.08, for h ≥ ¼ the value is 1. On h ≥ .08 the five functions have s_2-derivatives ≤ 1+1/(2h) ≤ 7.25 in absolute value and (log h)-derivatives ≤ 3.2, so between grid points the minimum changes by < .002 (a first version of this entry gave wrong derivative bounds). So for EVERY S contained in two intervals and every Σ the exponent is < 1.10·π·(l_1+l_2)|Σ| (the known general bound is 8 log 2 = 1.765·π).
What is still missing for finite unions: small gaps between pieces of different size (two intervals), small gaps for M ≥ 3 (here the hull bound loses only the factor (hull length)/|S|).

### 1.51 (9:07 PM) Literature search for Theorems M2, U, U′, G
Six web searches (one-interval conjecture and extensions; sharp exponent of the Amrein–Berthier–Nazarov inequality; largest eigenvalue for two intervals; general pairs / two intervals; Boole maps and Paley–Wiener spaces; recent improvements of Nazarov's exponent). Full texts searched by key words, main theorems read (not the whole papers):
- Abreu–Speckbacher, arXiv:2607.19192: ‖P_ΣP_S‖ ≤ ‖P_ΣP_I‖ for Σ an INTERVAL (via trigonometric polynomials on the circle and a limit). Baeza-Guasch arXiv:2307.04558 (first version: |S||Σ| ≤ 1; the current abstract requires |Σ|·(essential diameter of S) ≤ 1) [corrected 9:12 PM]; Donoho–Stark (≤ 0.8). Stability for Σ an interval: arXiv:2610.01299.
- K. Oganesyan, arXiv:2406.14921 (quadratic spectral concentration of characteristic functions): for f = 1_{I_1∪I_2} and Σ an interval, bringing I_1, I_2 together increases ∫_Σ|f^|². Only characteristic functions, only Σ an interval. To be credited as an earlier "two intervals" result.
- arXiv:2609.14946, arXiv:2610.32082 (and Landau–Widom 1980, Lakey–Hogan): number of eigenvalues in (ε,1−ε) for unions of intervals; upper bounds of 1−λ_k with non-sharp rates. No lower bound of 1−λ_0 with a sharp exponent.
- Jaming math/0612367, Iosevich–Jaming–Mayeli arXiv:2502.13786, D'Ancona–Fiorletta 2025: constants in higher dimension or with restriction estimates; the one-dimensional exponent is quoted from Nazarov without a sharp constant.
- Boole maps x − Σc_k/(x−μ_k) preserve Lebesgue measure and are inner functions: Boole; Letac; Aaronson. No use for concentration operators was found.
**Verdict:** M2, U, U′, G: NEW AS FAR AS WE CAN TELL. The one-interval comparison itself is KNOWN (Abreu–Speckbacher); the short proof with Boole maps (1.10): no source found, but this was only searched with one query. Not searched: MathSciNet/zbMATH, books, citations of the source.
Tools to be credited: Slepian–Pollak (prolate functions), Brascamp–Lieb–Luttinger / Riesz (rearrangement), Nazarov (Turán lemma, a priori bound), the sheet (reduction to finitely many intervals, submartingale for the Cauchy process), Krein / Cotlar–Sadosky (certificates).

### 1.52 (9:10 PM) Checks of 1.10 and of the Fact in 1.13 [proved]
1.10 re-derived: Σ_{m(ξ)=y}e_ke_l/m′ = δ_kl by residues of e_ke_l/(m−y) (for k = l ≥ 1 the residue at μ_k is −1); U_k*f^ is entire (sum over all N roots; ξ → μ_k only for y → ∞), and for |y| large the N roots are simple, so the exponential bounds pass from f^ to U_k*f^. The proof is correct.
**Fact (the constants in the theorem on separated pieces must depend on the number of pieces).** S = ∪_{j<M}(j+[0,s]), Σ = ∪_{k<N}(k+[0,σ]), 0 < s, σ < 1. Let p = Σ_{k<N}c_ke(kx), ∫_0^1|p|² = 1, with ∫_{[0,1]∖[0,s]}|p|² = δ_N(s) minimal, and G with spectrum in [0,σ], ‖G‖ = 1, ∫_{ℝ∖[0,M]}|G|² = δ′_M → 0 (M → ∞). F = pG has its spectrum in Σ; Σ_j|G(x+j)|² = 1 for all x (σ ≤ 1), so ‖F‖ = 1 and ∫_{ℝ∖S}|F|² ≤ δ_N(s) + Nδ′_M. Hence limsup_{M→∞}δ(S,Σ) ≤ δ_N(s) = e^{−Nγ(s)(1+o(1))} (Slepian 1978, N → ∞), and log C ≥ (π−o(1))Ns = (π/σ − o(1))·s|Σ|. For σ < 1 this exceeds (π+η)s|Σ|, for pieces of length s at distance 1−s, however small s is. ∎

### 1.53 (9:18 PM) Two new tools for unequal lengths at small distance
(The report constructor_A.md is frozen at md5 25a8f21d…; new work is only in this log and in new files.)
**Tool 1 (reduction to an interval by a time change)** [proved for finite unions]. Let Σ = m^{−1}(I), m a Boole map, |I| = |Σ|. m extends to a holomorphic map of each half-plane into itself with m(ξ) ~ ξ at ∞, so for the planar Brownian motion / its trace, the Cauchy process X on ℝ: m(X_t) = Y_{A(t)}, A(t) = ∫_0^t m′(X_s)ds, Y a Cauchy process; equivalently Λ(g∘m) = m′·(Λg)∘m. X_t ∈ Σ ⟺ Y ∈ I, so the exits from Σ and the returns to Σ are those of I, and as m′ ≥ 1 every sojourn time of X in Σ is ≤ the corresponding one of Y in I. Consequences: u_Σ(ξ) ≤ u_I(m(ξ)) ≤ |Σ|/2 (new proof, pointwise); for all c_k ≥ 0, E_ξΣc_kτ_k(Σ) ≤ E_{m(ξ)}Σc_kτ_k(I) (τ_k = k-th sojourn time). So every bound obtained by a strategy with NON-NEGATIVE costs (types; not the ghost gain −πh) is worst for an interval. This removes the caveat of 1.35 for the relaxation without ghost gain.
**Tool 2 (pointwise bound from the x-side)** [proved for finite unions, short]. J an interval ⊃ S, x ∈ J, origin at x: U_0*1 = 1, U_k*1 = 0 (k ≥ 1), and P_ΣP_JP_Σ ≤ (P_IP_JP_I)⊗1 in the coordinates L²(Σ) = ⊕U_kL²(I). Hence (1−P_ΣP_JP_Σ)^{-1} ≤ (1−P_IP_JP_I)^{-1}⊗1 and
  sup{|F(x)| : F ∈ PW_Σ, ‖F‖_{L²(ℝ∖J)} ≤ 1} ≤ the same quantity for I, ≈ exp(π|Σ|u_J(x)).
Applied to P_Σf (f ∈ L²(S), small off J because f = 0 there): ‖f1_{S_2}‖ ≤ ε·exp(τ_2T + C log T) with τ_2 = π√(s_2(1+h−s_2)) (S_2 lies within s_2 of the end of the hull, |S| = 1, T = |Σ|). So **T_2 ≤ τ_2T + C log T everywhere**.
Use: the case |F_1| ≈ |F_2| at the maximum gives A ≤ τ_2T ≤ ½πT if s_2(1+h−s_2) ≤ ¼; this replaces the second condition of (4.1) in Theorem U′.
Next: LP without ghost gain and with the cap m ≤ τ_2, for small h; if it is ≤ 1 for h ≤ h_0(s_2), two intervals are settled for that s_2 at ALL distances.

### 1.54 (9:26 PM) Small distances: Tools 1, 2 are not enough; correction of 1.35; test of the ghost inequality
**[fails] Relaxation without ghost gain** (Σ = one interval, worst case by Tool 1; cap T_2 ≤ τ_2T; code_A/lp_ng.py, n = 20): maximum over r = 1+h (the hull bound) for s_2 = .1, .2, .3, and 1.0196/1.0528 for s_2 = .4, h = .02/.06; 1.0056/1.0341 for s_2 = .45. Reason: on a part r < |ξ| < ½ of Σ one may have T_1 = T_2 > T_0, and there nothing costs anything. So for small distances the ghost gain or the determinant W is indispensable, and neither transfers to a general Σ by the time change (W needs signed masses).
**Correction of 1.35:** the program behind that table (lp_fine.py) only allowed r = ½ (T_1 = T_0 on all of Σ). With the scan r ∈ {.2,.3,.4,.5} (code_A/lp_scan_r.py, n = 20, with ghost gain, W and the cap) the maxima are: s_2 = .1: .983/.956/.933 (h = .003/.02/.06; r = ½); .2: .905/.876/.852 (first one at r = .4); .3: .849/.780/.757; .4: .771/.713/.657. So the conclusion "< 1 for s_2 ≥ .1" survives for these h, with larger values than in 1.35 for s_2 ≥ .2 and h = .003. Still Σ = one interval only.
**Sanity check of Lemmas 3 and 5 of section_U.md** on true extremal functions (code_A/check_ghost.py; 18 pairs, s_2 ∈ {.2,.3,.45}, h ∈ {.05,…,.25}, 1–3 intervals Σ, A up to 9.9). A first run was invalid (too few quadrature nodes: it gave |G| ≈ 90 although |G| ≤ |Σ|+1 must hold) and is discarded. Second run, |G| ≤ |Σ|+1 satisfied in all 18 cases: ΛZ ≤ .76π everywhere (bound: π); |N_K| ≤ 3.1, far below |G|/(2h); ∫_{N_K}ΛZ/(2πh|N_K|) ≤ −1.07 (down to −4.04) for all sets with |N_K| ≥ .6 except one (−.21, K = .4); for smaller sets values up to +1.65 occur, where the boundary term 2|ϑ| per component is not small. The data support the sign in Lemma 3. This is a check at small K (.4 to 1.3), not in the asymptotic regime.

### 1.55 (9:28 PM) Check of Lemma 6 / 6′; other targets
[numerical, code_A/check_stopping.py] Optimal stopping problem solved as an obstacle problem (policy iteration, dx = .02): for G an interval the maximum is .994–.997 of the formula ((α+β)/2π)γ(α/(α+β))|G| in 4 parameter cases, and the length of the continuation interval agrees with 2ρ; for 100 random unions of 2–5 intervals with |G| = 1 the maximum is ≤ .997 of it.
Constructor files of the Turán targets looked at (no blind_* or audit_* files): their best constants for measurable sets refer to an interval; at the ratios needed here they give a worse exponent than 8 log 2. No improvement of the general upper bound from there.
**State at the end of this session.** Proved: Theorems 1–3, Corollary 4, Propositions as in constructor_A.md. Not settled: two intervals of different lengths at small distance (Tools 1, 2 of 1.53 do not suffice), small gaps for M ≥ 3, and general pairs.
