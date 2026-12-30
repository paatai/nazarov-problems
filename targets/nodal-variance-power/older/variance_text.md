Curated by Paata Ivanisvili

# N096 (also N088, N225): lower bound for the variance of the number of nodal components with an exponent above 1, and the four-arm bound. Theorems 1, 2, 3: complete text for the hostile check

Compiled 29 December 2026, 22:56 PT from the notes of the literature readers. **Source:** `catalog/recheck/sweep_2026_12_29_older/notes_K.md` (md5 64fe3c80080b12f1601b91c80d8bae29), lines 7–78 and 91–125, and `report.md` (md5 b1b02e59c75fd362f850c2ab907cafeb), Section 1.20, lines 533–543. Every passage with a tag "[file, lines a–b]" is an unchanged copy; only the order was changed. Sentences without a tag are by the compiler. The last version of the notes is the proof together with the repairs R1–R5 of the third reading; the repairs are placed here behind the part of the proof to which they belong.

**Credits given in the notes.** Theorems 1–3 are marked as own results (29 December 2026). Method of Theorem 1: the counting argument of M. Aizenman, H. Kesten, C. M. Newman (1987; "AKN"), also Gandolfi–Grimmett–Russo 1988 and Cerf 2015, in the form of B. Chen, *Zero saddles and differentiability of component densities for the random plane wave* (public text of 26 December 2026, unrefereed, commit 0f580b33; address on the sheet N225); he proved π₄(R) → 0 without a rate. According to the notes no theorem of his text is used; the entropy argument, the directions V_p and the conjugation by B are his. Input from this project: the arc bound of sheet N091, item (2) (complete proofs in `targets/nodal-large-components/`, files `blind_reconstruction_A.md` and `constructor_A.md`).

**Contents.** 1 Statements. 2 Definitions and notation. 3 Proof of Theorems 2 and 3, given Theorem 1; repairs. 4 Proof of Theorem 1; repairs. 5 Details added by the second and third reader. 6 What is not written out, and remarks that are not part of the proof.

## 1. Statements

*[notes_K.md, lines 19–22]*

**Theorem 1 (four arms at a zero saddle, with a rate).** *There are a > 0, C, κ₀ > 0 such that for 1 ≤ R ≤ κ₀n: if f_n is conditioned to have a saddle with the value 0 at x (Palm law, weight |det ∇²f(x)|), then the probability π₄(R) that no two of the four sectors at x are joined inside the disc B(x,R/n) in {f>0} or in {f<0} is at most CR^{−a}. The same for the random plane wave and all R ≥ 1.*
**Theorem 2.** *There are κ > 0, c > 0 and n₀ with Var N(f_n) ≥ c n^{1+κ} for n ≥ n₀. For the random plane wave Var N(R;F) ≥ cR^{1+κ}, R ≥ R₀.* So the exponent 1 of Theorem 1 on sheet N096 and of (11) on sheet N225 is not the truth.
**Theorem 3 (what the method gives in general).** *For every ε > 0: Var N(f_n) ≥ c_ε n^{2−ε}/max_{1≤L≤κ₀n}(L·π₄(L)).* So the lower half of the Bogomolny–Schmit prediction, n^{2−o(1)}, follows if the four-arm exponent is at least 1 (critical percolation: 5/4). With Theorem 1: Var N(f_n) ≥ n^{1+a−ε}.
The numbers a, κ are not explicit (they come from the constant c₀ of sheet N091, (1)–(2)).

## 2. Definitions and notation

*(From the sheets N096, N225, N091; the notes only refer to them.)* f_n is the random spherical harmonic of degree n on the unit sphere S²: the centred Gaussian function with covariance E f_n(x)f_n(y) = P_n(cos Θ(x,y)), P_n the Legendre polynomial, Θ the angular distance. N(f_n) is the number of connected components of {f_n = 0}. The random plane wave F is the centred isotropic Gaussian field on ℝ² with covariance J₀(|x−y|) (on N225 with J₀(2π|x−y|); this changes only constants), and N(R;F) is the number of connected components of {F = 0} contained in the open disc {|x| < R}. A saddle x with f(x) = 0 has, in a small disc about x, two sectors with f > 0 and two with f < 0.

Notation of the notes:

*[notes_K.md, lines 26–27]*

**Notation.** X is the sphere of radius n, f(x) = f_n(x/n), P(x,y) its covariance, P_x = P(x,·) ∈ ℋ (the space of spherical harmonics of degree n with the norm for which P is the reproducing kernel, ‖P_x‖ = 1). Up to the antipodal symmetry |∂^αP(x,y)| ≤ C_α(1+d(x,y))^{−1/2}. All critical points of f at the level 0 are saddles, because Δf = −(1+1/n)f. 𝔼_x[·] = E[|det∇²f(x)|·(·) | f(x) = 0, ∇f(x) = 0], p₀ = density of (f(x),∇f(x)) at 0. u, v: independent copies of f; α²+δ² = 1; f := αu+δv, g := −δu+αv. So f and g are independent copies, u = αf−δg, v = δf+αg.
**Types.** Let f(x) = 0 at a saddle x and let ε_x be the change of N when f(x) increases through 0 (on the sphere the saddles x, −x cross together; ε_x is then half of the common change). ε_x = +1 if the two positive sectors at x are joined in {f>0}, −1 if the negative ones are joined; one of the two happens. Write ε_x = ε_x^{≤Y}+ε_x^{>Y}, where ε_x^{≤Y} = ε_x if two sectors are joined already in B(x,Y), and 0 otherwise. So |ε_x^{>Y}| ≤ 1 lives on the four-arm event A_Y(x), and 𝔼_x1_{A_Y(x)} ≤ Cπ₄(Y).

*Correction to "Types" for the sphere (third reading):*

*[notes_K.md, line 121]*

**R5 (types on the sphere).** "One of the two happens" is not always right: x and −x are zero saddles at the same time, and all four nodal branches of x may end at −x. Then no two sectors of x are joined; raising f(x) does not change N, so ε_x = 0. Harmless: ε_x (half of the common change) satisfies |ε_x| ≤ 1, ε_x = ε_x^{≤Y} if the type is decided in B(x,Y), and otherwise ε_x^{>Y} = ε_x lives on A_Y(x). Nothing else is used.

Input used, sheet N091, item (2) ("arc bound"), as printed there: *Let F be the random plane wave, or any isotropic centred Gaussian field on ℝ² with spectral measure in an annulus {a ≤ |ω| ≤ b}, 0 < a ≤ b < ∞. Let u ∈ ℝ and Z = {F = u}. The largest number of pairwise non-overlapping arcs of Z whose endpoints have distance R and which start in the disc of radius R about 0 has second moment at most CR^{2−2c} for R ≥ 1. Here c > 0 and C depend only on a and b.* For the sphere see R2 in Section 4.

## 3. Proof of Theorems 2 and 3, given Theorem 1

*[notes_K.md, lines 29–43]*

### Proof of Theorems 2 and 3, given Theorem 1
**Step 1: an exact identity.** Let m ≥ 5 be odd, H_m the Hermite polynomial. Let q run over the critical points of u, and let w_q = w_q(u) be bounded, w_q = 0 unless |u(q)| < δ. Put Z = Σ_qw_qH_m(v(q)). Then E Z = 0 and
(I) E[N(f)Z] = δp₀∫_X𝔼_x[ε_xY(x)]dx, Y(x) = Σ_qw_qP(x,q)H_{m−1}(v(q)).
*Proof.* Fix u and q, and write v = yP_q+v^⊥ with y = v(q), independent of v^⊥. As a function of y the number N(αu+δ(yP_q+v^⊥)) is piecewise constant with finitely many jumps J_j at y_j. As (H_{m−1}φ)′ = −H_mφ (φ the normal density), its integral against H_mφ is Σ_jJ_jH_{m−1}(y_j)φ(y_j). A jump occurs when αu+δ(yP_q+v^⊥) has a critical point x with the value 0; the Jacobian of (y,x) ↦ (value, gradient) there is δP(x,q)det∇²f(x), and J = ε_x sign P(x,q). The Kac–Rice formula for the pairs (y,x) gives E_v[N H_m(v(q))] = δ∫E_v[|det∇²f(x)|ε_xP(x,q)H_{m−1}(v(q)) | f(x) = 0, ∇f(x) = 0]p(x)dx. Multiply by w_q, sum over q, average over u. ∎
**Step 2: the test.** Fix a constant Y₀. Let ε̂_q = +1 (−1) if the two positive (negative) sectors of u−u(q) at q are joined in B(q,Y₀) by a curve that leaves a small neighbourhood of q and on which u > δ^{1/2} (u < −δ^{1/2}), and 0 otherwise. Let h ≥ 0 be an even bump function, h(0) = 1, with support so close to 0 that H_{m−1} has a constant sign on it (H_{m−1}(0) ≠ 0). Put w_q = ε̂_qh(u(q)/δ).
*Variance.* E[H_m(v(q))H_m(v(q′)) | u] = m!P(q,q′)^m. The expected number of q with |u(q)| < δ is ≤ Cδn², that of pairs at distance about D is ≤ Cδ²n²D², and ∫(1+D)^{−m/2}D dD < ∞. With the antipodal pairs, E Z² ≤ C_mδn² (for δ ≤ 1).
*Main term of (I): q next to x.* Under 𝔼_x the field g is independent of f. The critical point q(x) of u = αf−δg next to x has distance O(δ) from x; so u(q(x))/δ = −g(x)+O(δ), v(q(x)) = g(x)+O(δ), P(x,q(x)) = 1+O(δ²) (O with random constants that have moments, off an event whose probability tends to 0 with δ). If the type of x is decided in B(x,Y₀), then ε̂_{q(x)} = ε_x with probability 1−o(1), δ → 0. So this term is c₁+o(1), c₁ = E[h(g(x))H_{m−1}(g(x))]·𝔼_x[1{two sectors at x are joined in B(x,Y₀)}] ≠ 0 (ε_x² = 1: all these x contribute with the same sign; for n → ∞ the second factor tends to its value for the plane wave, which is positive for large Y₀). The point next to −x gives the same contribution, because m is odd: for odd n, w_{−q} = −w_q, P(x,−q) = −P(x,q).
Let Y′(x) be the sum over all other q.
**Step 3: types decided in B(x,Y), Y = n^y.** |𝔼_x[ε_x^{≤Y}Y′(x)]| ≤ C_mδY^{9/2}+C e^{−cY}n^C.
*Points q with d(q,±x) ≤ Y³:* given the event at x the density of the critical points q with |u(q)| < δ is ≤ Cδ (also next to x, by the usual repulsion estimate), and |P(x,q)| ≤ CD^{−1/2}: at most Cδ∫^{Y³}D^{1/2}dD. *Points with D = d(q,±x) > Y³:* let 𝒜 be the σ-algebra of the coefficients of u and v in polar coordinates about x with angular order ≤ K = C₀Y. In B(x,Y) the rest of f is smaller than e^{−cK}; so ε_x^{≤Y} is 𝒜-measurable, off an event of probability ≤ e^{−cY}n^C (a critical point of f in B(x,Y), or a tangency on its boundary, with a value below e^{−cK}). Write v(q) = a+b, a the 𝒜-measurable part, θ² = Var a ≤ CY/D. Given u and 𝒜, E H_{m−1}(v(q)) = θ^{m−1}H_{m−1}(a/θ). So the sum over these q is at most C∫_{Y³}^∞δD·D^{−1/2}(CY/D)^{(m−1)/2}dD ≤ C_mδY^{1/2} (m ≥ 5).
**Step 4: other types.** |𝔼_x[ε_x^{>Y}Y′(x)]| ≤ (𝔼_x1_{A_Y})^{1/2}(𝔼_xY′(x)²)^{1/2} ≤ C(π₄(Y)·δn)^{1/2} if δn ≥ 1.
*Second moment.* Condition on u and on the jet (v(x),∇v(x)); v(q) = a_q+b_q with |a_q| ≤ C|jet|D_q^{−1/2} and |E b_qb_{q′}| ≤ |P(q,q′)|+C(D_qD_{q′})^{−1/2}. So |E[H_{m−1}(v(q))H_{m−1}(v(q′)) | …]| ≤ C(1+|jet|)^{2m}(|P(q,q′)|+(D_qD_{q′})^{−1/2})^{m−1}. The sum over q, q′ of |P(x,q)P(x,q′)| times this is, in the mean, at most C[Σ_q1/D_q + Σ_{q≠q′}(D_qD_{q′})^{−1/2}|P(q,q′)|^{m−1} + (Σ_qD_q^{−m/2})²] ≤ C[δn+δn·δ log n+δ²].
**Step 5: Theorem 2.** By Steps 2–4 |E[N Z]| ≥ δn²·4πp₀(|c₁|−o(1)−CδY^{9/2}−C(π₄(Y)δn)^{1/2}). Let Y = n^{1/5}, δ = n^{−1+κ} with 0 < κ < min(a/5, 1/20). By Theorem 1 the bracket tends to |c₁|. By the Cauchy–Schwarz inequality Var N(f_n) ≥ (E[N Z])²/E Z² ≥ c(δn²)²/(δn²) = cδn² = c n^{1+κ}. ∎
**Step 6: Theorem 3.** Let δ = n^{−ε}/max_L(Lπ₄(L)), Y = n^{ε/10}; split ε_x^{>Y} by the scale L = 2^jY at which the type is decided. For q in B(±x,L^{1+η}) argue as in Step 4 with these q only: C(π₄(L)·δL^{1+η})^{1/2}. For the other q argue as in Step 3 with L in place of Y: C_mδL^{3/2+η(3/2−(m−1)/2)}, which is small if m is large in terms of η. With η = ε/4 the sum over the O(log n) scales tends to 0. ∎
**Plane wave.** Take only the q in the disc of radius R/2. New are the jumps when a nodal line touches the circle |x| = R; they add at most CδR·(δR)^{1/2} to (I), and the x with distance ≤ Y from the circle at most CδRY(δR)^{1/2}; both are o(δR²).

*Repairs of the third reading that belong to this section are (γ), (δ), (ε) of R4:*

*[notes_K.md, line 119]*

**R4 (wording).** (α) A critical point of f with |f| ≤ 2Mδ has |u| ≤ 3Mδ/α+…, which can exceed 3Mδ. Define S with 4Mδ, or say |f| ≤ Mδ; only |s| ≤ 3c₂ is used. (β) θ should control v on D_{2R+1}. (γ) Step 4: the Palm weight |det∇²f(x)| contains ∇²v(x); condition on the 2-jet of v at x (five variables, same bound CD^{−1/2}). (δ) Step 3: next to x the density of the other critical points q with |u(q)| < δ is about Cδ/D, not Cδ; its integral over a disc of radius 1 is Cδ, which is all that is used (argument as in R1, pairs of critical points of u). (ε) Steps 4 and 6: the second moment needs *pairs* q, q′; next to x this would be a statement about three close critical points, which nobody proves. Avoid it: for D ≤ 1 use the first moment (cost Cδ, as in Step 3), and the second moment only for D ≥ 1, where Chen's pair estimate "away from the extra point" is enough.

## 4. Proof of Theorem 1

*[notes_K.md, lines 44–46]*

### Proof of Theorem 1
Lengths are in the unit of X; D_r = B(o,r); R₀ ≤ R ≤ κ₀n. Let c₀ be the constant of sheet N091, (2) (it holds on the sphere for spans up to κ₀n and at every level): the mean number of disjoint nodal arcs that cross the annulus D_R∖D_{R/2} is ≤ CR^{1−c₀}. Parameters: c = c₂ = R^{−c₀/4}, δ = c/R, M = log R, λ = R^{−0.3}, λ₁ = R^{−ζ} with a small constant ζ > 0. Again f = αu+δv.
**1. Near-critical points.** Let 𝒰 be the event, in terms of u only, that on D_{2R} (U1) the derivatives of u of order ≤ 4 are ≤ M; (U2) nowhere |u| ≤ 4Mδ, |∇u| ≤ λ² and |∇²u| ≤ λ; (U3) two critical points with |u| ≤ 4Mδ have distance ≥ d₀ (a constant). P(𝒰^c) ≤ CR^{−κ₁} for some κ₁ > 0: (U2) by a mesh of width λR^{−0.01} and the bounded density of the jet (cost R^{2.02}λ⁷), (U3) by the two-point density of critical points (cost R²(Mδ)² = c²M²). [Both estimates are in Chen's Section 3, also conditioned on a saddle at x.] Let θ(v) be a Lipschitz cut-off, θ = 1 if the derivatives of v of order ≤ 4 on D_{2R} are ≤ M/2, θ = 0 if one of them is ≥ M; |Dθ| ≤ C, and θ ≠ 1 has probability ≤ R^{−10}.

*(Compiler: the sentence in square brackets at the end of part 1, on Chen's Section 3, is corrected by R1 below: the conditioned version is proved there.)*

*[notes_K.md, lines 47–58]*

Let S = S(u) be the set of the critical points p of u in D_{2R} with |u(p)| ≤ 3Mδ. On 𝒰∩{θ > 0} the critical points of f in D_R with |f| ≤ 2Mδ are the points y_p, p ∈ S, |y_p−p| ≤ CMδ/λ, smooth in v; the Hessian has the eigenvalues ±A_p(1+o(1)), A_p ≥ λ/2, since the trace is O(Mδ). Put s_p = f(y_p)/δ. Then
Ds_p = P_{y_p}, D(P_{y_p}) = U_p := −δΣ_{jk}(∇²f(y_p)^{−1})_{jk}∂_jP_{y_p}⊗∂_kP_{y_p}, |U_p| ≤ Cδ/A_p, (D: derivative in v),
and s_p = v(p)−t_p+o(1), t_p = −αu(p)/δ. Given u, the joint density of up to four of the s_p is ≤ C (separated points). Q := Σ_{p≠p′∈S}(1+d(p,p′))^{−1} has the mean ≤ C(MδR²)²/R = Cc²M²R.
**2. Switches.** S* = {p ∈ S∩D_{R/4}: |u(p)| ≤ δ, A_p ≥ λ₁}; it depends on u only. Let U°_p be the rectangle |w₁| ≤ r_p, |w₂| ≤ 2r_p in the axes of ∇²u(p), r_p = ζ₀A_p/M (ζ₀ a small constant). For θ > 0, f is C²-close there to f(y_p)+½A_p(w₁²−w₂²); so the two positive intervals on the sides w₁ = ±r_p, which contain the midpoints, are joined in {f>0}∩U°_p if and only if s_p > 0. Let ω ∈ C_c^∞(−1,1) be even, w = ω² ≤ ½, ∫₀¹w > 0. Given (u,v), select every p ∈ S* independently with probability π_p = θw(s_p/c₂); Λ is the set of selected points, σ_p = −sign s_p. N := E[1_𝒰|Λ|] ≍ c₂δR² = c₂cR. Graph Γ: vertices are the components of {f>0} in the closed disc D_R without the interiors of the U°_p, p ∈ Λ, that contain a midpoint; every p ∈ Λ is an edge between its two midpoints, open if s_p > 0; a vertex is a terminal if it meets ∂D_R. b_p = number of clusters (after opening the open edges) that contain an end of p and a terminal. The number k of terminals is at most 1 + the number of nodal arcs crossing D_R∖D_{R/2}, since no U°_p meets this annulus; so E k ≤ CR^{1−c₀}.
**3. Counting (AKN; Chen (1), (2)).** For fair independent signs, a graph with l edges and k terminals, and a set T of terminals let D(T) = Σσ_i over the edges that touch a cluster of T. Exploring the clusters edge by edge, E e^{tD(T)} ≤ e^{lt²/2}. With random colours, Σσ_ib_i = 4E_{col}D(T_{red})−D(all). Hence, for signs with relative entropy 𝔇 with respect to fair ones, |EΣσ_ib_i| ≤ 5(2l[(k+1)log 2+𝔇])^{1/2}, and for the random graph E𝔇 ≤ (log 2)E Σ_i|E[σ_i | Γ, the other signs]|. So
(1) |E1_𝒰Σ_{p∈Λ}σ_pb_p| ≤ C(N(E k+1+E𝔇))^{1/2}.
**4. Claim.** Let err = C(c₂+c^{1/2}c₂^{1/2}M+cM²)+R^{−κ₂}, κ₂ > 0. For all functions F_p of Γ and of the signs σ_{p′}, p′ ≠ p, |F_p| ≤ 2:
(2) |E1_𝒰Σ_{p∈Λ}σ_pF_p| ≤ err·N;
(3) E1_𝒰Σ_{p∈Λ}σ_pb_p ≥ h(0)c₂·E1_𝒰θΣ_{p∈S*}δ₀(s_p)1{A_R at y_p} − err·N, h(0) = ∫₀¹w > 0,
A_R: the positive sectors at the saddle lie in two different components of {f>0}∩D_R that both reach ∂D_R.
**5. Conclusion.** By (2), with F_p the sign of E[σ_p | Γ, the others], E𝔇 ≤ err·N. By Kac–Rice and the independence of f and g (|u(y)| ≤ δ/2 at a zero saddle y of f if |g(y)| ≤ ¼) the expectation in (3) is at least cδR²(π₄(2R)−CR^{−κ₃}); the last term contains the Palm probabilities of 𝒰^c and of A < 2λ₁ (≤ Cλ₁⁴). With (1): c₂δR²(π₄(2R)−CR^{−κ₃}) ≤ C(N(R^{1−c₀}+err·N))^{1/2}+err·N. Divide by N ≍ c₂δR² = R^{1−c₀/2}:
π₄(2R) ≤ C(R^{−c₀/4}+err^{1/2}+err)+CR^{−κ₃} ≤ CR^{−a}, for example with every a < min(c₀/8, κ₂/2, κ₃). ∎ (Plane wave: let n → ∞.)

*[notes_K.md, lines 59–65]*

**6. Proof of (2) and (3): directions.** u ∈ 𝒰 is fixed; E_v is the mean over v. h(s) = −∫_{−∞}^s sign(r)w(r)dr, so h is Lipschitz with support in [−1,1] and σ_pw(s_p/c₂) = h′(s_p/c₂). Dyadic scales τ = c₂2^{−j} ≥ τ₀ := c₂/R; α_τ a smooth partition with Σα_τ(s) = 1 for 2τ₀ ≤ |s| ≤ c₂, = 0 for |s| ≤ τ₀, supp α_τ ⊂ {τ/2 ≤ |s| ≤ 2τ}, |α_τ′| ≤ C/τ. Chen's weights: m_y = m^τ_y = ψ(s_y/τ)((s_y/τ)²+R^{−6})^{−1/3} for y ∈ S (ψ a squared bump, 1 on [−2,2], 0 off [−3,3]). A = I+Σ_{y∈S}m_yP_y⊗P_y, A_{−p}, A_{−p,−y}: without the terms of p, resp. p, y (P_y stands for P_{y_p} with p = y). B_p = A_{−p}^{−1}, h_p = h_p^τ = B_pP_p, and
V_p = P_p+Σ_τα_τ(s_p)(h_p^τ−P_p), ‖V_p‖ ≤ 1.
Facts: (F1) G_p := Σ_{y≠p}m_y⟨P_y,P_p⟩²; 1−⟨P_p,h_p⟩ ≤ G_p, and d_y := ⟨P_y,A_{−y}^{−1}P_y⟩ ∈ [(1+G_y)^{−1},1]. (F2) If s_y = 0, then m_y = R², and |⟨P_y,h_p⟩| ≤ √d/(1+R²d) ≤ 1/R, d = ⟨P_y,A_{−p,−y}^{−1}P_y⟩. (F3) If s_p ∈ supp α_τ, then m_p ≍ 1, and for every y: Σ_{p≠y, s_p∈supp α_τ}⟨P_y,h_p⟩² ≤ C min(d_y,G_y)(1+m_yd_y)^{−2}, because h_p = (1+m_pd_p)A^{−1}P_p and Σm_pP_p⊗P_p ≤ A_{−y}−I. (F4) E_vm_ym_z1 ≤ Cτ² for y ≠ z, since ∫m^τ(s)ds ≤ Cτ; so E_vΣ_{s_p∈supp α_τ}G_p^τ ≤ Cτ²Q, E_vΣ_yG_y^τ1{|s_y| ≤ c₂} ≤ Cc₂τQ.
**7. Integration by parts.** For a set J ⊂ S*∖{p} let Π_J = Π_{p′∈J}π_{p′}Π_{p′∉J∪p}(1−π_{p′}), and let F_p^J be F_p (or b_p) for Λ = J∪{p}. It is piecewise constant in v; it jumps only when f has a critical zero in D_R, or f restricted to ∂D_R has one. Let δ(V) = ⟨v,V⟩−tr DV be the divergence. The Gaussian integration by parts for the function θh(s_p/c₂)Π_JF_p^J and the field V_p, times c₂, summed over J and p, gives
E_vΣ_{p∈Λ}σ_pF_p⟨P_p,V_p⟩ = c₂E_vΣ_pθh(s_p/c₂)ΣΠ_JF_p^Jδ(V_p) − c₂E_vΣ_ph(s_p/c₂)Σ_JF_p^J⟨D(θΠ_J),V_p⟩ − c₂E_vΣ_pΣ_Jθh(s_p/c₂)Π_JΣ_y⟨P_y,V_p⟩[F_p^J]_yδ₀(s_y),
[F]_y the jump when s_y increases through 0. (The jump terms are the Kac–Rice formula, as in Step 1 of Theorem 2.) *The own zero y = y_p:* V_p = P_p near s_p = 0, so ⟨P_p,V_p⟩ = 1. For F_p as in (2) the jump is 0. For b_p it is −1 if the two ends belong to different clusters with terminals, and 0 otherwise; this gives the first term on the right of (3).
It remains to show that all other terms are ≤ err·N in the mean over u (recall N ≍ c₂|S*|, E|S*| ≍ cR, E Q ≤ Cc²M²R).

*[notes_K.md, lines 66–69]*

(a) *⟨P_p,V_p⟩ replaced by 1:* ≤ 2ΣE_vΣ_{s_p∈supp α_τ}G_p^τ ≤ Cc₂²Q ≤ N·Cc₂cM².
(b) *Other critical zeros y ≠ y_p:* c₂·4·E_vΣ_pΣ_{y∈S}1{|s_p| ≤ c₂}δ₀(s_y)|⟨P_y,V_p⟩| ≤ Cc₂|S*||S|(c₂/R+τ₀) by (F2) (and |⟨P_y,V_p⟩| ≤ 1 if |s_p| ≤ 2τ₀); |S| is about cMR, so ≤ N·CcM. *Tangencies on ∂D_R:* the density of the critical zeros of f/δ restricted to the circle is ≤ CδR = Cc: ≤ N·Cc.
(c) *Derivative of Π_J:* by the Cauchy–Schwarz inequality for the score of a product measure and (w′)² ≤ Cw it is ≤ CE_vΣ_{p}1{|s_p| ≤ c₂}(Σ_{p′≠p}1{|s_{p′}| ≤ c₂}⟨P_{p′},V_p⟩²)^{1/2} ≤ CN^{1/2}(c₂²Q)^{1/2} by (F3), (F4): ≤ N·C(c₂c)^{1/2}M. (Dθ is negligible.)
(d) *Divergence.* δ(P_p) = v(y_p)−tr U_p is bounded by 4 for |s_p| ≤ c₂; this gives Cc₂N. For Z_{p,τ} = α_τ(s_p)(h_p^τ−P_p) we show E_vΣ_p|δ(Z_{p,τ})|² ≤ C(τ|S*|+Q). Then, since the number of p with s_p ∈ supp α_τ has the mean ≤ Cτ|S*|, c₂Σ_τE_vΣ_p|δZ_{p,τ}| ≤ Cc₂Σ_τ(τ|S*|)^{1/2}(τ|S*|+Q)^{1/2} ≤ N·C(c₂+(c₂c)^{1/2}M).

*[notes_K.md, lines 70–74]*

**8. The estimate for δ(Z_{p,τ})** (Chen, Section 4.2, simplified). E_v|δ(Z)|² = E_v(‖Z‖²+tr((DZ)²)) and tr(T²) ≤ ‖B^{−1/2}TB^{1/2}‖²_HS for every positive B; take B = B_p. The part ‖Z‖² gives Cτ|S*|. With c_y = ⟨P_y,h_p⟩
DZ_{p,τ} = α_τ′(s_p)(h_p−P_p)⊗P_p + α_τ(s_p)[(B−I)U_p − BΣ_{y≠p}m_y′c_yP_y⊗P_y − BΣ_{y≠p}m_yc_yU_y − BΣ_{y≠p}m_yP_y⊗U_yh_p].
(i) ‖B^{−1/2}(B−I)P_p‖² = ⟨P_p,(I−B)(B^{−1}−I)P_p⟩ ≤ G_p: the first term costs Cτ^{−2}E_vΣG_p1 ≤ CQ.
(ii) *Height term.* With L_{yz} = ⟨P_y,BP_z⟩ its square is Σ_{y,z}m_y′c_ym_z′c_zL_{yz}² ≤ Σ_y(m_y′c_y)²(L_{yy}²+m_y^{−1}Σ_{z≠y}m_zL_{yz}²) ≤ Σ_y(m_y′c_y)²(d′²+d′/m_y)(1+m_yd′)^{−2}, d′ = ⟨P_y,A_{−p,−y}^{−1}P_y⟩ ∈ [d_y,Cd_y]. Sum over p with (F3): at most CΣ_y(m_y′)²(d_y²+d_y/m_y)min(d_y,G_y)(1+m_yd_y)^{−4}. If m_y ≥ 1, then |m_y′| ≤ (C/τ)m_y^{5/2} and the last fraction is ≤ CG_y/m_y⁴ (use d_y ≥ (1+G_y)^{−1}); if m_y < 1, then (m_y′)² ≤ Cτ^{−2}m_y and the fraction is ≤ G_y/m_y. So the sum is ≤ Cτ^{−2}Σ_y(1+m_y)G_y1{|s_y| ≤ 3τ}, in the mean ≤ CQ by (F4).
(iii) The three terms with U carry (δ/A)². (B−I)U_p: ≤ C(δ/λ₁)²Σ_ym_y(1+d(p,y))^{−1}. Third term: |m_yc_y| ≤ (1+G_y)^{1/2}, |tr(U_yU_z)| ≤ C(δ/λ)²(1+d(y,z))^{−1} for y ≠ z, so ≤ C(δ/λ)²[Σ_y(1+G_y)+Σ_{y≠z}(1+G_y)(1+d(y,z))^{−1}], y, z in the window |s| ≤ 3τ. Last term: Σm_yB^{1/2}P_y⊗P_yB^{1/2} ≤ I gives ≤ C(δ/λ)²Σ_ym_y. In the mean over u and v (densities of at most four points) all three are ≤ Cτ|S*|·(δ/λ)²cMR ≤ Cτ|S*|R^{−0.3}. ∎

*Repairs of the third reading for the proof of Theorem 1:*

*[notes_K.md, line 105]*

A third reader derived all inequalities of Theorem 1 again and read the rest twice. **He could not break Theorems 1–3 or the plane wave.** One step was not proved as written (R1, repaired below), one input is not on the sheets in the form that is used (R2, proved below; the file named under "Arcs" above contains it directly, with the constant of the plane). R3–R5 are wording. The text above is unchanged; read it with these repairs. "Chen" = B. Chen's text of 26 December 2026 (commit 0f580b33). No theorem of Chen is used; the idea of Theorem 1 (entropy, the directions V_p, the conjugation by B) is his.

*[notes_K.md, lines 107–112]*

**R1 (Palm law).** Part 1 says that (U2), (U3) are "in Chen's Section 3, also conditioned on a saddle at x". This is not so. Chen proves the conditioned version only on the support of his local test: "For the Palm estimates, restrict to the local support in (3). There is a fixed ball around the saddle with no other critical point and Hessians uniformly close to a fixed invertible matrix." Here the saddles of S* have only A ≥ λ₁ = R^{−ζ}, so the neighbourhood of the conditioned saddle y has to be treated.
*Repair.* Let K be the event that the derivatives of order ≤ 4 of f and g on D_{2R+1} are ≤ M/4 (then (U1) holds and θ(v) = 1); its complement has Palm probability ≤ R^{−9} (Gaussian law with smaller covariance, polynomial weight). Let A_y ≥ 2λ₁ (cost Cλ₁⁴: the Palm density of A is A²·A dA). p(y) is the critical point of u = αf−δg next to y.
 (U3), *both points at distance ≥ 2d₀ from y:* ≤ CR²(Mδ)²; this is in Chen ("remains true under the stated conditioning away from the extra point"). *One point within 2d₀ of y:* then u has a critical point x₁ ≠ p(y) with |u(x₁)| ≤ 4Mδ within 3d₀ of y. Let ν_y be the number of these x₁. By Kac–Rice for f, and since E_vδ₀(f(y_p)) = δ^{−1}E_vδ₀(s_p) ≤ C/δ for fixed u, for a disc D′ of radius 1
 p₀∫_{D′}𝔼_y[ν_y1_K1{A_y ≥ 2λ₁}]dy ≤ (C/δ)·E_u#{pairs of critical points of u with |u| ≤ 4Mδ, distance ≤ 4d₀, near D′} ≤ (C/δ)(Mδ)²,
 so this case has Palm probability ≤ CM²δ. Only the *unconditioned* pair estimate is used.
 (U2), *distance h ≥ 1 from y:* bounded densities, R^{2.02}λ⁷ as before. *h ≤ ρ := λ₁/(4M):* there |∇²u| ≥ λ₁/2 > λ, (U2) holds. *ρ ≤ h ≤ 1:* the density of the eight variables (f,∇f)(y), (f,∇f,∇²f)(x) is ≤ Ch^{−8} (divided differences: ∇f(y)−∇f(x)−h∂₁∇f(x) ~ h²(f₁₁₁,f₁₁₂)/2 and one combination ~ −h⁴f₁₁₁₁/72; the limits 1, cos, sin, cos², cos·sin, cos³, cos²·sin, cos⁴ are independent on the circle). So the cost is ≤ M²·λ^{−2}R^{0.02}·ρ^{−8}·Cλ⁹ = R^{−2.08+8ζ+o(1)}. For ζ ≤ 1/10 all this is ≤ R^{−κ₃} with κ₃ < min(0.08, 4ζ, c₀/2). ∎

*[notes_K.md, lines 114–115]*

**R2 (arc bound on the sphere).** What exists: sheet N091 (1): *components* of diameter ≥ R/n on the sphere; sheet N091 (2) and Theorem "arcs" of the paper on bounded nodal domains: *arcs*, but only for isotropic fields *in the plane*. The needed statement (mean number of disjoint nodal arcs of f_n that cross D_R∖D_{R/2} at most CR^{1−c₀}, 1 ≤ R ≤ κ₀n) is on neither. It follows in three lines from (10.1) of `constructor_A.md`: E M^{(n)}_r(q)² ≤ Cr^{2−2c} for 1 ≤ r ≤ n^{1/400}, all q and all levels; M^{(n)}_r(q) = largest number of non-overlapping arcs of span r/n that start in B(q,r/n) and stay in the disc of radius r/n about their start. (Its proof is correct: coupling of f_n with the plane wave F in C² on discs of radius r₀ ≤ n^{1/3}, E‖f_n−F‖² ≤ Cr₀⁵n^{−1/2}; stability of arcs off an event of probability ≤ Cr⁵n^{−1/40}, which contributes ≤ Cr^{9/2}n^{−1/80} ≤ C for r ≤ n^{1/400}; then the theorem in the plane.) The *theorem in the plane* I read line by line in the paper on bounded nodal domains (appendix "Long nodal arcs"): concentration of averages with the constant n/ℓ (Schur test for the kernel ŵ·D_n), reduction to angular modes, first recursion, Claims 1–4 (almost straight arcs; crossing lemma with ρ₂ ≤ 20pLt, L′ = 300pL; disjoint middle parts for separated directions), and the contraction Φ_{Kr} ≤ (1−δ/2)Φ_r. No gap.
*Proof.* Let r = min(R/2, n^{1/400}). A crossing arc, taken inside the closed annulus, has span ≥ R/2. Walking along it with steps of span r (each step ends at the first point at distance r) gives ≥ ⌊R/2r⌋ ≥ R/4r non-overlapping arcs of the kind counted by M_r, all starting in D_R. Cover D_R by C(R/r)² discs of radius r. So the mean number of crossing arcs is ≤ (4r/R)·C(R/r)²·Cr^{1−c} = CRr^{−c} ≤ CR^{1−c/400}, because n ≥ R/κ₀. ∎ So c₀ = c/400, c the constant for the plane. Only the first moment and the level 0 are needed.

*[notes_K.md, line 117]*

**R3 (cut-off).** In (d) the identity E|δ(Z)|² = E(‖Z‖²+tr(DZ)²) needs a field that is defined everywhere. Take Z = θ̃α_τ(s_p)(h_p−P_p), θ̃ a second cut-off that is 1 on the support of θ (constants M, 2M). The extra term (h_p−P_p)⊗Dθ̃ costs ≤ CG_p1{θ̃ ≠ 1} ≤ R⁴·1{θ̃ ≠ 1}, and P(θ̃ ≠ 1) ≤ CR²e^{−c log²R}. In (c) the part of DΠ_J that comes from Dθ is not covered by "score and (w′)² ≤ Cw" (θ is not a square); use Σ_J|∂Π_J| ≤ 2Σ_{p′}|∂π_{p′}| for it, or take θ = θ₁². Negligible in both ways.

(R4, parts (α) and (β), also belong here; the text of R4 stands in Section 3.)

## 5. Details added by the second reader

*[notes_K.md, lines 93–99]*

*Derived again completely:* identity (I) and Steps 2–5 (Theorem 2, sphere and plane wave); Step 6 (Theorem 3); in the proof of Theorem 1 the counting argument of part 3, parts 4, 5, 6 (F1)–(F4), the integration by parts and the estimates (a)–(d) of part 7, the terms (i)–(iii) of part 8, and the exponents. Details that are short in the text:
- *Part 3.* The set of red terminals depends on the signs. So one needs the maximum over all sets T of terminals: |Σσ_ib_i| ≤ 5·max_T|D(T)|, log E e^{t·max|D(T)|} ≤ (k+1)log 2+lt²/2 for fair signs, and the variational formula for the relative entropy gives 5(2l[(k+1)log 2+𝔇])^{1/2}. For 𝔇: H(σ_i | σ_1,…,σ_{i−1}) ≥ H(σ_i | all others), and log 2−H ≤ m²·log 2 for a sign with mean m.
- *Part 5.* The four-arm event in B(x,2R) is contained in A_R for x ∈ D_{R/4}: if the component of a positive sector in D_R did not reach ∂D_R, the two negative sectors would be joined along its outer boundary.
- *Part 1, (U2).* On a mesh of width λR^{−0.01} the value is controlled only up to λ³R^{−0.01}, which is larger than Mδ; this gives the cost R^{2.02}λ⁷ = R^{−0.08}.
- *Part 1, (U3).* For two critical points at the distance d with |u| ≤ ε the Hessians are O(d), because the trace is small; so the pairs at the distances d ≤ d₀ cost R²∫(min(ε,ε²/d³)·d³)dd, about R²ε², and there is no loss for d → 0.
- *Arcs.* The bound R^{1−c₀} for the number of crossing arcs on the sphere, for 1 ≤ R ≤ κ₀n, is (7.3) in `targets/nodal-large-components/blind_reconstruction_A.md`, the file to which the sheet N091 refers for the proof.
- *Conditional result on N091:* derived again; correct as stated.

## 6. What is not written out, and remarks that are not part of the proof

*[notes_K.md, line 101]*

**[SKETCH]** *(marked by the compiler: these points are treated only in outline in the notes; for the Palm law see the repair R1)*

*Checked only in outline:* (U1)–(U3) under the Palm law (near x one uses that the Hessian at x is ≥ 2λ₁, and that the density of the jet at a point at the distance ≥ λ₁/M is at most a power R^{Cζ}); the smooth cut-offs that make the fields V_p globally defined, and the approximation in the integration by parts with jumps.

*[notes_K.md, line 125]*

**[SKETCH]** *(marked by the compiler: on the sphere the compactness argument for two coalescing critical points is not written out)*

*Not checked by the third reader:* The estimates for two coalescing points (pairs of critical points at distance h → 0, factor h^{−5}; the factor h^{−8} in R1) are computed for the plane; on the sphere they follow for n ≥ n₀ by the same compactness argument for divided differences, which I did not write out. Standard facts used without proof: Kac–Rice formulas with marks, the decay of the covariance and its derivatives, convergence of f_n to the plane wave. No numerics.

*[notes_K.md, line 24]*

**Literature.** B. Chen (public text, 26 December 2026, on the sheets N093 and N225) proved π₄(R) → 0 without a rate. His proof is quantitative except for one input, the number of crossing components of an annulus, for which he uses o(R) (ergodic theorem). With the bound R^{1−c₀} of sheet N091, (2), it gives a rate. Below is a shorter proof: after a splitting f = αu+δv and conditioning on u all near-critical points are fixed, which removes most of his derivative terms. From Chen's theorem alone (no rate) the proof of Theorem 2 gives Var N(f_n)/n → ∞.

*[notes_K.md, line 76]*

**What was checked.** The identity (I), Steps 2–6 and the estimates (a)–(d), (i)–(iii) were derived twice by me; the constant c₂ and the exponents were recomputed; I tried to break the proof at these places: antipodal pairs (sign of w_{−q}, P(x,−q): contributions add up); saddles with a nearly degenerate Hessian (Palm weight A³dA, so they are rare: ≤ Cλ₁⁴); bias of the signs given u (contained in the term v(y_p) of (d)); number of zeros y in (b) (needs the weights R² at s_y = 0). *Points for the audit:* (U1)–(U3) under the Palm law; the arc bound N091 (2) on the sphere (it is in `targets/nodal-large-components/`, Section 7 of the blind reconstruction, "Theorem 2 holds on the sphere too"); regularity of the integration by parts (Chen, Section 5).

*[notes_K.md, line 77]*

**[SKETCH]** *(marked by the compiler: the last sentence is called a sketch in the notes; it is not part of Theorems 1–3)*

**What remains open.** The exponent 2 (needs four-arm exponent ≥ 1); the upper half needs m_n(L) ≤ L^{1/2+o(1)}. If m_n(L) ≤ CL^b with some b < ½, then with test functionals of high order the same method gives cn² ≤ Var N(f_n), and with the reduction on the sheet Var N(f_n) ≤ Cn²log n (sketch only).

*[notes_K.md, line 123]*

**Without a rate** (only π₄(Y) → 0 in the plane). Fix K, take δ = K/n and Y fixed. By local convergence π₄ of f_n at the fixed distance Y tends to the plane value. Steps 2, 4: OK. In Step 3 the error e^{−cY}n^C is useless for fixed Y; but the exceptional event has probability ≤ CY²e^{−cY} (no power of n), and by Cauchy–Schwarz with the second moment of Step 4 it contributes ≤ C(Y²e^{−cY}K)^{1/2}. (Or let Y = C log n and K → ∞ slowly.) So liminf Var N(f_n)/n ≥ cK for every K. OK.

State of the result according to the report:

*[report.md, line 539]*

*Idea* (complete text in `notes_K.md`). Write f = αu+δv with independent copies u, v and test N with Z = Σ_qw_qH_5(v(q)), summed over the critical points q of u with |u(q)| < δ; w_q is the type of the small loop at q. An exact identity (integration by parts in v(q), then the Kac–Rice formula) gives E[N·Z] = c·δn² with an error of relative size (π₄(Y)·δn)^{1/2}, while E Z² ≤ Cδn²; so Var N ≥ cδn², as long as π₄(Y)·δn → 0. Theorem 1 is the counting argument of Aizenman, Kesten and Newman in the form of B. Chen (public text, 26 December 2026, unrefereed), with the arc bound R^{1−c₀} of sheet N091, item (2), in place of his o(R).

*[report.md, line 541]*

**What it settles.** The lower bound with an exponent > 1, which the sheet names as open. The order n² of the variance stays open; its lower half would follow from a four-arm exponent ≥ 1, by Theorem 3.

*[report.md, line 543]*

**What was checked.** Three readers: the author; I derived Theorems 1–3 and the plane wave again (29 December, 16:50 PT); a third reader made a hostile check (16:53 PT) and could not break the proof. He found one step that was not proved as written, the probability of three exceptional events under the Palm law, and repaired it (R1 at the end of `notes_K.md`); four other remarks are wording. On the sphere the estimates for two coalescing critical points rest on a compactness argument that is not written out. Inputs: the arc bound with the exponent 1−c₀ (sheet N091, item (2); on the sphere: (7.3) in `targets/nodal-large-components/blind_reconstruction_A.md`, or R2) and the *method* of B. Chen's unrefereed text; no theorem of it is used. **Confidence:** high for a proof of this length that has not been audited by the project; I recommend an audit before it goes on a sheet. By-products: π₄(R) → 0 without a rate would already give Var N(f_n)/n → ∞; a lower bound π₄(R) ≥ cR^{−C} and its consequence for N091 are in 1.22.
