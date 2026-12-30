Curated by Paata Ivanisvili

# N141 / N142 (duality for large spaces; finite subsystems): report of constructor A

**Problem ids:** N141, N142, in particular the finite-dimensional core FD-Q3 of N141.
**Times:** started Tuesday 29 December 2026, 16:20 PT; first decision 29 December, 19:23 PT; extended at the request of the coordinator from 20:55 PT on; this version: see MAIN_READY.txt.
**Status: PARTIAL.** Positive answers without any loss for large classes: UMD spaces (Theorem A), real scalars and duals of C*-algebras (Theorem G; the "natural open case" of the sheet of N141), all spaces for which some norm between the dual norm and the ℓ²-norm has one
of two martingale properties (Theorems E, F, with corollaries for C(T;Y), Y UMD, and for real Banach lattices). For all bodies the bound in FD-Q3 is improved from a power of ln m that depends on c to the first power (Theorem B). For general bodies FD-Q3 remains open.
The working log with the ideas that failed is LOG_A.md in the same folder; it is not part of the report.

## 2. Claims (self-contained)

> **Setting.** X is a real or complex Banach space, J a finite or countable set, x_j ∈ X* for j ∈ J, 0 < c ≤ 1, and
>   (B)   Σ_j |x_j(f)|² ≤ ‖f‖² for all f ∈ X;
>   (D_c) sup_{‖f‖≤1} Σ_j b_j|x_j(f)| ≥ c(Σ b_j²)^{1/2} for all finitely supported b_j ≥ 0.
> (Example: X ⊂ L²(μ), ‖f‖_2 ≤ ‖f‖_X, x_j = (·,ψ_j) for a Bessel system ψ_j.) (D_c) implies ‖x_j‖ ≥ c for all j. Z is the closed linear span of the x_j in X*. We say that *the coefficient problem is solvable with the bound L* if for all a_j ≥ 0 with Σa_j² ≤ 1 and all
> scalars z_j there is F ∈ X with |z_j + x_j(F)| ≥ a_j for ALL j ∈ J and ‖F‖ ≤ L. C, C(·) denote constants that depend only on the listed quantities.
> *Martingale constants.* The UMD constant β(E) of a Banach space E is the least β with E‖Σ±d_k‖² ≤ β²E‖Σd_k‖² for all finite E-valued martingale difference sequences and all signs. For a seminorm N on R^m: β_+(N) is the least constant with
> E N(Σε_kd_k)² ≤ β_+²E N(Σd_k)² (ε_k independent random signs, independent of the martingale differences d_k ∈ R^m), γ(N) the largest one with γΣE N(d_k)² ≤ E N(Σd_k)². κ(E) is the Gaussian K-convexity constant: the least κ with
> E‖Σ_{j≤m}g_jE[g'_jf(g')]‖² ≤ κ²E‖f(g)‖² for all m and all bounded Borel f: R^m → E.
>
> **Theorem A.** If (B), (D_c) hold and Z is a UMD space, the coefficient problem is solvable with the bound Cβ(Z)²c^{-4}, C absolute. So N141 and N142 have positive answers for every UMD space X and every Bessel system, and L(K) ≤ Cβ²d(K)^{-4} for every m and every compact symmetric
> convex K ⊂ B_2^m, d(K) > 0, where β is the UMD constant of the dual norm h_K(x) = max_{v∈K}⟨x,v⟩ (modulo its null space; it equals the UMD constant of the norm of K).
>
> **Theorem B.** Let (B), (D_c) hold, X arbitrary. For all a_j ≥ 0 with Σa_j² ≤ 1, all scalars z_j and 0 < V ≤ 1 there is F ∈ X with Σ{a_j²: |z_j + x_j(F)| < a_j} ≤ V, ‖F‖ ≤ Cc^{-6}ln(e/V), C absolute. Consequently L(K) ≤ Cd(K)^{-6}ln(em) for every m and every compact
> symmetric convex K ⊂ B_2^m with d(K) > 0.
>
> **Theorem C.** If κ = κ(Z) < ∞, Theorem B holds with ‖F‖ ≤ Cc^{-4}κ(ln(e/V))^{1/2}; so L(K) ≤ Cd(K)^{-4}κ(ln(em))^{1/2} if κ is the K-convexity constant of h_K.
>
> **Proposition D.** Let Z be reflexive, a_j ≥ 0, z_j scalars. If for every finite J_0 ⊂ J some F ∈ X with ‖F‖ ≤ C_* has |z_j + x_j(F)| ≥ a_j for j ∈ J_0, then for every C' > C_* some F ∈ X with ‖F‖ ≤ C' has |z_j + x_j(F)| ≥ a_j for all j ∈ J. So N142 has a positive answer whenever Z
> is reflexive.
>
> **Theorem E (interpolation criterion, finite systems).** Let x_1,…,x_m satisfy (B), 0 ≤ θ < 1, A ≥ 1, and let N be a seminorm on R^m with ‖Σy_jx_j‖ ≤ N(y) ≤ A‖Σy_jx_j‖^{1−θ}|y|^θ for all y ∈ R^m (|y| the Euclidean norm).
> (a) If (D_c) holds, the coefficient problem is solvable with the bound (CA²β_+(N)²c^{-4})^{1/(1−θ)}. (b) If ‖x_j‖ ≥ c for all j and γ(N) > 0, it is solvable with the bound (CA²γ(N)^{-1}c^{-2})^{1/(1−θ)}. C is absolute.
>
> **Theorem F (infinite systems).** Let x_1,x_2,… satisfy (B), 0 < b ≤ 1. Suppose that for every k there are a finite-dimensional normed space V_k and T_k: V_k → X, ‖T_k‖ ≤ 1, with ‖T_k*x‖ ≥ b‖x‖ for x ∈ span{x_1,…,x_k}, and for every M a seminorm N_{k,M} on R^M with
> ‖Σ_{j≤M}y_jT_k*x_j‖ ≤ N_{k,M}(y) ≤ A‖Σ_{j≤M}y_jT_k*x_j‖^{1−θ}|y|^θ. (a) If (D_c) holds and β_+(N_{k,M}) ≤ β_+ for all k, M, the coefficient problem is solvable for the whole system with the bound (CA²β_+²b^{-2}c^{-4})^{1/(1−θ)}. (b) If ‖x_j‖ ≥ c for all j and
> γ(N_{k,M}) ≥ γ > 0 for all k, M, it is solvable for the whole system with the bound (CA²γ^{-1}b^{-2}c^{-2})^{1/(1−θ)}.
>
> **Theorem G (duals of C*-algebras, real scalars).** Let X be a real Banach space, let (B) hold and ‖x_j‖ ≥ c > 0 for all j, and let Z be C_0-isomorphic to a real subspace of 𝔄*_sa, 𝔄 a C*-algebra. Then for all a_j ≥ 0 with Σa_j² ≤ 1 some F ∈ X with ‖F‖ ≤ C·C_0^{15}c^{-6} has
> |x_j(F)| ≥ a_j for all j ∈ J. So N141 and N142 have positive answers for X = 𝔄_sa, 𝔄 any C*-algebra (for instance the self-adjoint compact operators on ℓ²), and for every X for which X* is isomorphic to a real subspace of the predual of a von Neumann algebra.
>
> **Corollary 1.** (a) If (B), (D_c) hold, J is finite and Z is C_0-isomorphic to a subspace of L¹(ν;E), E a UMD space, the coefficient problem is solvable with the bound C(E)C_0^8c^{-8}. (b) If X = C(T;Y), T compact, Y a UMD space, and (B), (D_c) hold (J finite or countable), it is solvable
> with the bound C(Y)c^{-8}; so N141 and N142 have positive answers for these X.
> **Corollary 2 (real scalars).** (a) If (B) holds, ‖x_j‖ ≥ c, J is finite and Z is C_0-isomorphic to a subspace of a real Banach lattice Y of cotype 2, the coefficient problem is solvable with the bound C(Y,C_0)c^{-4}. (b) If X is a real Banach lattice and X* has cotype 2, it is solvable for all
> finite and countable systems with (B) and ‖x_j‖ ≥ c, with the bound C(X)c^{-4}; so N141 and N142 have positive answers for these X.
> **Corollary 3.** Let μ be a probability measure, P an orthogonal projection in L²(μ) whose transpose P' is of weak type (1,1) with the constant C_1 ≥ 1, X = {f ∈ L^∞(μ): Pf = f}, x_j(f) = ∫fψ_jdμ for a Bessel system (ψ_j), ‖x_j‖ ≥ c. Then the coefficient problem is solvable with the bound
> C·C_1²c^{-4}. (X = H^∞ is an example.)

Notation of the sheet: d(K) = inf_b max_{v∈K} Σ b_j|v_j|, L(K) = sup_a inf{λ > 0: ∃ v ∈ λK, |v_j| ≥ a_j ∀j}, a and b positive unit vectors in R^m; the norm of K is the norm of span K with the unit ball K. For complex scalars see 4.15; Theorem G and Corollary 2 are stated for real scalars, since for
complex scalars the sheet has the corresponding results with better constants.

## 3. Claim ledger

| no. | claim | status | where |
|---|---|---|---|
| L1 | (B), (D_c) ⟹ E‖Σ ε_jy_jx_j‖ ≥ (c²/32)·|y| for all y (random signs, all weights) | proved | 4.1 |
| L2 | the walk on signs: a martingale bounded in the norm, with the energy Λ in ℓ² | proved | 4.2 |
| E | interpolation criterion for finite systems | proved | 4.3 |
| A, D | UMD: no loss; N142 for reflexive Z | proved (cited: UMD spaces are reflexive) | 4.3, 4.4 |
| F | interpolation criterion for infinite systems | proved | 4.5 |
| Cor. 1 | Z ⊂ L¹(ν;E); X = C(T;Y) | proved (cited: L^p(E) is UMD, independence of p) | 4.6 |
| Cor. 2 | real Banach lattices of cotype 2 | proved (cited: [LT79] 1.b.6, 1.d.4, 1.d.8, 1.f.16) | 4.7 |
| Cor. 3 | projections of weak type (1,1), H^∞ | proved | 4.8 |
| G | real scalars, duals of C*-algebras, all systems | proved (cited: [Ha83, Theorem 3.2]; item (ix), Step 1, of the sheet of N141) | 4.9 |
| L6–L8 | functions with values in the ball; occupation times; weights by Brouwer's theorem | proved | 4.10–4.12 |
| B | all bodies, logarithmic cost, exceptional mass V; L(K) ≤ C d^{-6} ln(em) | proved | 4.13 |
| C | K-convex Z: square root of the logarithm | proved | 4.14 |
| – | complex scalars | proved | 4.15 |
| – | FD-Q3 for all K without a loss | OPEN | 5 |

## 4. Complete proofs

### 4.0 Setting and notation

X is a real Banach space, J is finite or countable, x_j ∈ X* (j ∈ J), 0 < c ≤ 1, |b| = (Σ b_j²)^{1/2}.

(B)   Σ_j |x_j(f)|² ≤ ‖f‖² for all f ∈ X.
(D_c) sup_{‖f‖≤1} Σ_j b_j|x_j(f)| ≥ c|b| for all finitely supported b = (b_j), b_j ≥ 0.

(The condition (D) of the sheet with constant c gives (D_{c'}) for every c' < c, by approximation.) Z is the closed linear span of the x_j in X*.
g, g' are independent standard Gaussian vectors, γ is the standard Gaussian measure on R^m, ε_j are independent random signs. C, C_0, C_1, … are positive
constants; C without index is absolute. P, E are probability and expectation.

*Reduction to a finite system in a finite-dimensional space.* Let x_1,…,x_m ∈ X*, E = span{x_1,…,x_m} with the norm of X*, and X_0 = E*. Let N be the
common kernel of the x_j. Then (X/N)* = N^⊥ = E isometrically, so X/N = X_0, and f ↦ (x ↦ x(f)) maps the open unit ball of X onto the open unit ball of X_0.
So x_1,…,x_m, as functionals on X_0, satisfy (B) and (D_c); and every F_0 ∈ X_0 is the image of some F ∈ X with ‖F‖ ≤ 2‖F_0‖ and x_j(F) = x_j(F_0) for j ≤ m
(also with ‖F‖ < ‖F_0‖ + δ, δ > 0 arbitrary). In 4.1 and 4.10–4.14 the system is finite, dim X < ∞, and the x_j span X*. We also assume in 4.13 and 4.14 that a_j > 0 for all j and
Σ a_j² = 1 (indices with a_j = 0 are dropped, and enlarging the a_j makes the problem harder).

### 4.1 From absolute values to random signs

**Lemma 1.** For all y ∈ R^m:  E‖Σ_j ε_j y_j x_j‖_{X*} ≥ c_0|y|, c_0 = c²/32;  and  E‖Σ_j g_j y_j x_j‖_{X*} ≥ c_1|y|, c_1 = c²/41.

*Proof.* The second inequality follows from the first one, since E|g_j| = (2/π)^{1/2} and therefore E‖Σ g_jy_jx_j‖ = E‖Σ ε_j|g_j|y_jx_j‖ ≥ (2/π)^{1/2}E‖Σ ε_jy_jx_j‖ by Jensen's inequality.
For the first one we may assume y_j ≥ 0, |y| = 1. Let R be the left side and δ = c²/8. By (D_c) for a unit vector b, ‖x_j‖ ≥ c. If y_j > √δ for some j, then, by Jensen's inequality in the other
signs, R ≥ y_j‖x_j‖ ≥ √δ c > c²/32. So let y_j² ≤ δ for all j.

Let η_j be independent, P(η_j = 1) = δ = 1 − P(η_j = 0), and S = Σ η_j y_j². Then ES = δ and ES² ≤ δ² + δ Σ y_j⁴ ≤ 2δ². By Hölder's inequality ES ≤ (ES^{1/2})^{2/3}(ES²)^{1/3}, so ES^{1/2} ≥ (δ/2)^{1/2}.
By (D_c) for b = (η_j y_j),
  c(δ/2)^{1/2} ≤ E sup_{‖f‖≤1} Σ η_j y_j|x_j(f)| ≤ δ sup_{‖f‖≤1} Σ y_j|x_j(f)| + E sup_{‖f‖≤1} |Σ (η_j − δ) y_j|x_j(f)||.
The first term is at most δ, by (B). For the second one we symmetrize and use the contraction principle of Ledoux and Talagrand ([LT, Theorem 4.12]: if φ_j: R → R are contractions with φ_j(0) = 0 and
T ⊂ R^m is bounded, then E sup_{t∈T}|Σ ε_jφ_j(t_j)| ≤ 2E sup_{t∈T}|Σ ε_j t_j|), with φ_j = |·|: it is at most
  2E sup_f |Σ ε_jη_j y_j|x_j(f)|| ≤ 4E‖Σ ε_jη_j y_j x_j‖ ≤ 4E‖Σ ε_j y_j x_j‖ = 4R.
Since c(δ/2)^{1/2} = c²/4, we get 4R ≥ c²/4 − c²/8, so R ≥ c²/32. ∎

### 4.2 A random walk on signs

For a seminorm N on a finite-dimensional real space E let β_+(N) be the least constant with E N(Σε_kd_k)² ≤ β_+(N)²E N(Σd_k)² for all finite square-integrable E-valued martingale difference sequences (d_k), the ε_k
being independent random signs that do not depend on (d_k); let γ(N) ≥ 0 be the largest constant with γ(N)Σ_kE N(d_k)² ≤ E N(Σd_k)² for all these sequences. For the norm of a Banach space E we write β_+(E) (all
martingales in E); clearly β_+(E) ≤ β(E). These constants do not get worse for subspaces, or if N is composed with a linear map.

**Lemma 2.** Let V be a reflexive Banach space, u_1,…,u_M ∈ V*, a_j, A_j > 0, z_j ∈ R, Λ ≥ 1, and ‖Σ_jη_jA_ju_j‖ ≤ 2^{1/2} whenever |η_j| ≤ 1. Suppose that no v ∈ V with ‖v‖ ≤ Λ has |z_j + u_j(v)| ≥ a_j for all j ≤ M.
Then there are a random vector W ∈ R^M and random integers n_j ≥ 0 (j ≤ M) with
(W1) ‖Σ_jW_ju_j‖ ≤ 11;   (W2) E W_j² = 4A_j²E n_j for every j, and ¾Λ ≤ E Σ_ja_jA_jn_j ≤ Λ;
(W3) for every seminorm N on R^M:  E N((A_jξ_j)_j)² ≤ ¼β_+(N)²E N(W)²  and  γ(N)E Σ_jn_jA_j²N(e_j)² ≤ ¼E N(W)².
Here, given (n_j), the ξ_j are independent and ξ_j is a sum of n_j independent random signs; e_j is the j-th unit vector.

*Proof.* *The witness.* Let τ ∈ {±1}^M. The compact convex set {(u_j(v))_j: ‖v‖ ≤ Λ} and the closed convex set {w: τ_j(z_j + w_j) ≥ a_j ∀j} are disjoint; so there is y ∈ R^M with
sup_{‖v‖≤Λ}Σy_ju_j(v) < inf{Σy_jw_j: τ_jw_j ≥ a_j − τ_jz_j ∀j}. The infimum is finite, so y_j = τ_jb_j with b_j ≥ 0, and it equals Σb_j(a_j − τ_jz_j). As y ≠ 0, we may assume Σa_jb_j = 1. So for every τ there is b^τ ∈ [0,∞)^M with
  Σ_ja_jb^τ_j = 1,   Λ‖Σ_jτ_jb^τ_ju_j‖ < q(τ) := 1 − Σ_jτ_jb^τ_jz_j.                                                                           (A1)

*The walk.* Let τ(t), t ≥ 0, be the Markov chain on {±1}^M in which the j-th sign changes at the rate b^τ_j/A_j, started at τ_j(0) = 1 if z_j ≥ 0, τ_j(0) = −1 if z_j < 0. Let n_j(t) be the number of changes of the j-th sign up
to the time t, and
  S(t) = (τ_j(t)A_j)_j,   D(t) = 2∫_0^t(τ_jb^τ_j)_jds,   W(t) = S(t) − S(0) + D(t).
A change of the j-th sign adds −2τ_jA_je_j to S; so W is a martingale. Its paths have finite variation, so W_j² − 4A_j²n_j is a martingale. The compensator of Σa_jA_jn_j is ∫_0^tΣ_ja_jb^τ_jds = t.
Let r(t) = ∫_0^tq(τ(s))ds; it is increasing by (A1). Since Σ_jτ_j(t)A_jz_j is largest at t = 0,
  E∫_0^t2Σ_jτ_jb^τ_jz_jds = E Σ_j(τ_j(0) − τ_j(t))A_jz_j ≥ 0,   so   E r(t) ≤ t.
Let σ be the minimum of Λ and the first time with r = 4Λ. Then P(σ < Λ) ≤ E r(Λ)/(4Λ) ≤ ¼, so ¾Λ ≤ Eσ ≤ Λ. Let W = W(σ), n_j = n_j(σ). By optional stopping we get (W2), since E Σa_jA_jn_j = Eσ. For t ≤ σ, (A1) gives
‖Σ_jD_j(t)u_j‖ ≤ 2r(t)/Λ ≤ 8, and ‖Σ_jS_j(t)u_j‖ ≤ 2^{1/2}. This gives (W1).

*Randomization.* Let 0 = t_0 < … < t_k = Λ, d_i = W(t_i∧σ) − W(t_{i−1}∧σ). Then E N(Σε_id_i)² ≤ β_+(N)²E N(W)². Let the mesh of the partition tend to 0. Almost every path has finitely many jump times T_1 < T_2 < … in [0,σ],
which finally lie in different intervals, and D is Lipschitz, so that Σ_iε_i(D(t_i∧σ) − D(t_{i−1}∧σ)) → 0 in L²(ε). Hence E_εN(Σε_id_i)² → E_εN(Σ_iε_iΔS(T_i))² for almost every path, and by Fatou's lemma
E N(Σ_iε_iΔS(T_i))² ≤ β_+(N)²E N(W)². If the j-th sign changes at T_i, then ΔS(T_i) = ±2A_je_j; so, given the walk, Σ_iε_iΔS(T_i) has the law of 2(A_jξ_j)_j. This is the first part of (W3). In the same way
Σ_iN(d_i)² → Σ_iN(ΔS(T_i))² = 4Σ_jn_jA_j²N(e_j)², which gives the second part. ∎

### 4.3 The interpolation criterion (Theorem E); Theorem A for finite systems

**Theorem E.** Let x_1,…,x_m ∈ X* satisfy (B), let a_j > 0, Σa_j² = 1, z_j ∈ R, 0 ≤ θ < 1, A ≥ 1, and let N be a seminorm on R^m with
  ‖Σ_jy_jx_j‖ ≤ N(y) ≤ A‖Σ_jy_jx_j‖^{1−θ}|y|^θ for all y ∈ R^m.                                                                              (E1)
(a) If (D_c) holds, there is F with |z_j + x_j(F)| ≥ a_j for all j and ‖F‖ ≤ (CA²β_+(N)²c^{-4})^{1/(1−θ)}.
(b) If ‖x_j‖ ≥ c for all j and γ(N) > 0, there is F with |z_j + x_j(F)| ≥ a_j for all j and ‖F‖ ≤ (CA²γ(N)^{-1}c^{-2})^{1/(1−θ)}.

*Proof.* By 4.0 we may take X = X_0, finite-dimensional. Let Λ ≥ 1 and suppose that no F with ‖F‖ ≤ Λ solves the problem. We bound Λ. By (B), ‖Ση_ja_jx_j‖ ≤ 1 for |η_j| ≤ 1; so Lemma 2 applies with V = X_0, u_j = x_j,
A_j = a_j. Let Q = Σ_ja_j²n_j. By (W2), ¾Λ ≤ E Q ≤ Λ and E|W|² = 4E Q ≤ 4Λ. By (E1), (W1) and Jensen's inequality
  E N(W)² ≤ A²E‖ΣW_jx_j‖^{2(1−θ)}|W|^{2θ} ≤ 121A²(E|W|²)^θ ≤ 121A²(4Λ)^θ.                                                                 (E2)
(a) Fix (n_j). Since Eξ_j² = n_j, Eξ_j⁴ ≤ 3n_j² and E|ξ_j| ≥ (Eξ_j²)^{3/2}(Eξ_j⁴)^{-1/2}, we have E|ξ_j| ≥ (n_j/3)^{1/2}. The ξ_j are independent and symmetric; so by (E1), Jensen's inequality and Lemma 1
  E_ξN((a_jξ_j)_j)² ≥ (E_ξ‖Σ_ja_jξ_jx_j‖)² ≥ (E‖Σ_jε_ja_jE|ξ_j|x_j‖)² ≥ c_0²Σ_ja_j²(E|ξ_j|)² ≥ c_0²Q/3.                               (E3)
With (W3) and (E2): c_0²Λ/4 ≤ ¼β_+(N)²·121A²(4Λ)^θ. So Λ^{1−θ} ≤ 484A²β_+(N)²/c_0², and c_0 = c²/32.
(b) N(e_j) ≥ ‖x_j‖ ≥ c. So by (W3) and (E2): ¾γ(N)c²Λ ≤ ¼·121A²(4Λ)^θ, that is, Λ^{1−θ} ≤ 162A²/(γ(N)c²).
In both cases the right side is ≥ 1 (β_+(N) ≥ 1 and γ(N) ≤ 1, by sequences of length one), so there is a solution with ‖F‖ ≤ Λ for all Λ beyond the stated bound, and by compactness for the bound itself. ∎

*Remarks.* 1. The trivial estimate of the randomized sum is of order Λ^{1/2}, by (B) alone, and (E3) is a lower bound of the same order. So every gain in the upper bound decides the matter; (E1) gives the gain
Λ^{θ/2} in place of Λ^{1/2}. 2. In (b) the condition (D) is used only through ‖x_j‖ ≥ c.

**Corollary (Theorem A for finite systems).** If (B) and (D_c) hold for x_1,…,x_m, then there is F with |z_j + x_j(F)| ≥ a_j for all j and ‖F‖ ≤ Cβ_+²c^{-4}, β_+ = β_+(span{x_1,…,x_m}).
*Proof.* Take N(y) = ‖Σy_jx_j‖, θ = 0, A = 1. ∎

### 4.4 Reflexive Z (Proposition D); end of the proof of Theorem A

**Proposition D.** Let X be a Banach space, x_1,x_2,… ∈ X*, and let the closed span Z of the x_j in X* be reflexive. Let a_j ≥ 0, z_j scalars, C_* > 0, and suppose that for every m some F_m ∈ X with
‖F_m‖ ≤ C_* has |z_j + x_j(F_m)| ≥ a_j for j ≤ m. Then for every C' > C_* some F ∈ X with ‖F‖ ≤ C' has |z_j + x_j(F)| ≥ a_j for all j.

*Proof.* Let R: X → Z*, (RF)(x) = x(F). For x ∈ Z = Z** we have sup{|(RF)(x)|: ‖F‖ ≤ 1} = ‖x‖; so by the Hahn–Banach theorem in Z* (whose dual is Z) the closure of R(B_X) is the unit ball of Z*.
Since X is complete, R maps the open unit ball of X onto the open unit ball of Z* (the argument of the open mapping theorem). The sequence (RF_m) has a weak* cluster point ψ ∈ Z*, ‖ψ‖ ≤ C_*, and
|z_j + ψ(x_j)| ≥ a_j for all j, because |z_j + (RF_m)(x_j)| ≥ a_j for m ≥ j. Take F ∈ X with RF = ψ, ‖F‖ ≤ C'. ∎

*End of the proof of Theorem A.* If J is finite, the Corollary in 4.3 and 4.0 give the assertion (indices with a_j = 0 are dropped, and the a_j may be enlarged). Let J = N and let Z be a UMD space. For every m, the Corollary for the
system x_1,…,x_m and the weights a_j/A_m, A_m = (Σ_{j≤m}a_j²)^{1/2} ≤ 1 (indices with a_j = 0 are dropped), gives with 4.0 an element F_m ∈ X, ‖F_m‖ ≤ 2Cβ_+(Z)²c^{-4}, with |z_j + x_j(F_m)| ≥ a_j/A_m ≥ a_j for j ≤ m.
UMD spaces are superreflexive ([Mau], [Al]; see [HNVW1, Theorem 4.3.3]), so Z is reflexive, and Proposition D applies. ∎

### 4.5 Infinite systems in the approximable case (Theorem F)

**Theorem F.** Let x_1,x_2,… ∈ X* satisfy (B), 0 < b ≤ 1, A ≥ 1, 0 ≤ θ < 1. Suppose that for every k there are a finite-dimensional normed space V_k and a linear map T_k: V_k → X with ‖T_k‖ ≤ 1 and ‖T_k*x‖ ≥ b‖x‖ for
x ∈ span{x_1,…,x_k}, and for every M a seminorm N_{k,M} on R^M with
  ‖Σ_{j≤M}y_jT_k*x_j‖ ≤ N_{k,M}(y) ≤ A‖Σ_{j≤M}y_jT_k*x_j‖^{1−θ}|y|^θ for all y ∈ R^M.                                                        (F1)
Let a_j ≥ 0, Σa_j² ≤ 1, z_j ∈ R. (a) If (D_c) holds and β_+(N_{k,M}) ≤ β_+ for all k, M, there is F ∈ X with |z_j + x_j(F)| ≥ a_j for ALL j and ‖F‖ ≤ (CA²β_+²b^{-2}c^{-4})^{1/(1−θ)}.
(b) If ‖x_j‖ ≥ c for all j and γ(N_{k,M}) ≥ γ > 0 for all k, M, the same is true with ‖F‖ ≤ (CA²γ^{-1}b^{-2}c^{-2})^{1/(1−θ)}.

*Proof.* We may assume that all a_j > 0 (replace a_j by 2^{-1/2}max(a_j,2^{-j}), and z_j by 2^{-1/2}z_j). Fix Λ ≥ 1.

*The auxiliary space.* For fixed k, Σ_j‖T_k*x_j‖² < ∞: if v_1,…,v_d is a basis of V_k with ‖v*‖ ≤ C_kΣ_l|v*(v_l)| for v* ∈ V_k*, then Σ_j‖T_k*x_j‖² ≤ C_k²dΣ_lΣ_j|x_j(T_kv_l)|² < ∞ by (B). So we can choose, one after another, integers
0 = k_0 < k_1 < k_2 < … such that, with T^{(n)} = T_{k_n},
  Σ_{j>k_i}a_j² ≤ 8^{-i} (i ≥ 1),   Σ_{j>k_i}‖T^{(n)}*x_j‖² ≤ 4^{-i}/Λ for all 1 ≤ n < i.                                                       (F2)
Let D_j = 2^{-i} for k_i < j ≤ k_{i+1}, i ≥ 0. Then
  Σ_{n≥1: k_n≥j}2^{-n} = D_j,   Σ_{n≥1: k_{n+1}≥j}2^{-n} ≤ 2D_j,   Σ_{j>k_{n+1}}D_j^{-1}‖T^{(n)}*x_j‖² ≤ Σ_{i>n}2^i4^{-i}/Λ ≤ 1/Λ.               (F3)
Let V be the ℓ²-sum of the spaces V_{k_n}, n ≥ 1; it is reflexive. T(v_n)_n = Σ_n2^{-n/2}T^{(n)}v_n defines an operator T: V → X with ‖T‖ ≤ 1. Let u_j = T*x_j = (2^{-n/2}T^{(n)}*x_j)_n ∈ V*. By (B), Σ_j|u_j(v)|² ≤ ‖v‖², so
‖Σy_ju_j‖ ≤ |y|. We take A_j = a_j/D_j. By (F2), ΣA_j² ≤ 1 + Σ_{i≥1}4^i8^{-i} = 2. So the assumption on the A_j in Lemma 2 holds for every M.

*Claim: if Λ is greater than the bound in the theorem, then for every M some v ∈ V with ‖v‖ ≤ Λ has |z_j + u_j(v)| ≥ a_j for j ≤ M.* Then a weak limit v of these elements for M → ∞ has ‖v‖ ≤ Λ and |z_j + u_j(v)| ≥ a_j for all j, and
F = Tv ∈ X is a solution, because x_j(Tv) = u_j(v).

*Proof of the claim.* Suppose that for some M there is no such v, and let W, n_j, ξ_j be as in Lemma 2. We may assume M = k_{r} for some r (enlarge M). Put Q = Σ_ja_jA_jn_j = Σ_jD_jA_j²n_j; so ¾Λ ≤ E Q ≤ Λ and
E Σ_jD_jW_j² = 4E Q ≤ 4Λ by (W2). For n ≥ 1 let M_n = min(k_{n+1},M), let N_n(y) = N_{k_n,M_n}((y_j)_{j≤M_n}), a seminorm on R^M, and w_n = Σ_{j≤M_n}W_jT^{(n)}*x_j ∈ V_{k_n}*.

*Upper bound.* By (F1), Hölder's inequality (for the sum over n with the weights 2^{-n} and the expectation) and (F3)
  Σ_n2^{-n}E N_n(W)² ≤ A²(Σ_n2^{-n}E‖w_n‖²)^{1−θ}(Σ_n2^{-n}E Σ_{j≤M_n}W_j²)^θ,   Σ_n2^{-n}E Σ_{j≤M_n}W_j² ≤ 2E Σ_jD_jW_j² ≤ 8Λ.
Moreover w_n = Σ_{j≤M}W_jT^{(n)}*x_j − Σ_{k_{n+1}<j≤M}W_jT^{(n)}*x_j. By (W1) Σ_n2^{-n}‖Σ_{j≤M}W_jT^{(n)}*x_j‖² = ‖ΣW_ju_j‖² ≤ 121, and by the Cauchy–Schwarz inequality and (F3) the mean square of the norm of the last sum is at most
E Σ_jD_jW_j²·Σ_{j>k_{n+1}}D_j^{-1}‖T^{(n)}*x_j‖² ≤ 4Λ/Λ = 4. So Σ_n2^{-n}E‖w_n‖² ≤ 2·121 + 2·4 = 250, and
  Σ_n2^{-n}E N_n(W)² ≤ 250A²(8Λ)^θ.                                                                                                              (F4)
*Lower bound in (a).* Fix (n_j). By (F1), Jensen's inequality (we omit the independent symmetric terms with j > k_n), the lower bound for T_{k_n}*, and Lemma 1 as in (E3), with k_n∧M = min(k_n,M):
  E_ξN_n((A_jξ_j)_j)² ≥ (E_ξ‖Σ_{j≤k_n∧M}A_jξ_jT^{(n)}*x_j‖)² ≥ b²(E_ξ‖Σ_{j≤k_n∧M}A_jξ_jx_j‖)² ≥ (b²c_0²/3)Σ_{j≤k_n∧M}A_j²n_j.
Hence by (F3) Σ_n2^{-n}E N_n((A_jξ_j)_j)² ≥ (b²c_0²/3)E Σ_jD_jA_j²n_j = (b²c_0²/3)E Q ≥ b²c_0²Λ/4. By (W3) and (F4) this is at most ¼β_+²·250A²(8Λ)^θ. So Λ^{1−θ} ≤ 2000A²β_+²b^{-2}c_0^{-2}.
*Lower bound in (b).* For j ≤ k_n∧M we have N_n(e_j) ≥ ‖T^{(n)}*x_j‖ ≥ b‖x_j‖ ≥ bc. So by (W3), (F3), (F4)
  ¾γb²c²Λ ≤ γb²c²E Q ≤ Σ_n2^{-n}γE Σ_jn_jA_j²N_n(e_j)² ≤ ¼·250A²(8Λ)^θ,   Λ^{1−θ} ≤ 700A²/(γb²c²). ∎

*Remark.* The space V depends on the sequence (a_j) and on Λ. The finite dimension of the V_k is used in (F2): in the n-th component the indices j > k_{n+1} are almost invisible, and those with j ≤ k_n are seen with the full lower bound;
so the ℓ²-norm that enters through (F1) and the lower bound are counted with the same weights D_j, up to a factor 2. For θ = 0 the finite dimension is not needed. The scheme (an ℓ²-sum of operators T_k) is that of item (viii) on the sheet of N142.

### 4.6 Subspaces of L¹(ν;E) with a UMD space E; X = C(T;Y)

**Lemma 3 (a density; Nikishin, Maurey, Pisier [Pi86, Section 1]).** Let E be a Banach space, f_1,…,f_m ∈ L¹(ν;E), u(y) = Σy_jf_j and ‖u(y)‖_1 ≤ C_0|y| for y ∈ R^m. There is φ ≥ 0 with ∫φdν ≤ 1 and
  ∫_S‖u(y)‖_Edν ≤ 2^{1/2}C_0|y|(∫_Sφdν)^{1/2} for all measurable S and all y ∈ R^m.                                                          (L1)
*Proof.* Let C be the least constant with ∫max_i‖u(y_i)‖_Edν ≤ C(Σ|y_i|²)^{1/2} for all finite families (y_i) in R^m. Then C ≤ C_0: we have max_i‖e_i‖ ≤ E‖Σε_ie_i‖ in E, so the left side is at most
E‖u(Σε_iy_i)‖_1 ≤ C_0E|Σε_iy_i| ≤ C_0(Σ|y_i|²)^{1/2}. We may assume C > 0. For δ > 0 take a family with Σ|y_i|² = 1 for which ψ_δ = max_i‖u(y_i)‖_E has integral at least C − δ. If t > 0, S is measurable and y ∈ R^m, then
  C(1 + t²|y|²)^{1/2} ≥ ∫max(ψ_δ,t‖u(y)‖_E)dν ≥ ∫ψ_δdν − ∫_Sψ_δdν + t∫_S‖u(y)‖_Edν,   so   t∫_S‖u(y)‖_Edν ≤ ∫_Sψ_δdν + δ + ½Ct²|y|².
Since 0 ≤ ψ_δ ≤ (Σ_j‖f_j‖_E²)^{1/2} ∈ L¹(ν), some sequence ψ_{δ_k}, δ_k → 0, converges weakly in L¹(ν) to a function ψ, ∫ψdν ≤ C, and t∫_S‖u(y)‖dν ≤ ∫_Sψdν + ½Ct²|y|² for all t > 0. The best t gives
∫_S‖u(y)‖dν ≤ (2C∫_Sψdν)^{1/2}|y|. Take φ = ψ/C. ∎

**Corollary 1.** Let E and Y be UMD spaces.
(a) Let x_1,…,x_m ∈ X* satisfy (B), (D_c), and let R: span{x_j} → L¹(ν;E) be linear with C_0^{-1}‖x‖ ≤ ‖Rx‖_1 ≤ C_0‖x‖, C_0 ≥ 1. If a_j ≥ 0, Σa_j² ≤ 1 and z_j ∈ R, there is F ∈ X with |z_j + x_j(F)| ≥ a_j for all j ≤ m and
‖F‖ ≤ C(E)C_0^8c^{-8}.
(b) Let X = C(T;Y), T a compact space. For every finite or infinite system x_j ∈ X* with (B), (D_c), all a_j ≥ 0 with Σa_j² ≤ 1 and all z_j ∈ R there is F ∈ X with |z_j + x_j(F)| ≥ a_j for ALL j and ‖F‖ ≤ C(Y)c^{-8}.

*Proof.* (a) Let f_j = Rx_j, φ as in Lemma 3, P = φν (total mass ≤ 1), g_y = ‖u(y)‖_E/φ. By (L1) with S = {φ = 0}, u(y) = 0 a.e. on this set. Let s = ‖u(y)‖_1 = ∫g_ydP and q = 2C_0²|y|². By (L1) with S = {g_y > t} we get
P(g_y > t) ≤ min(s/t, q/t²). So
  ∫g_y^{4/3}dP = (4/3)∫_0^∞t^{1/3}P(g_y > t)dt ≤ (4/3)(3s(q/s)^{1/3} + (3/2)q(q/s)^{-2/3}) = 6s^{2/3}q^{1/3},   ‖g_y‖_{L^{4/3}(P)} ≤ 5(C_0s|y|)^{1/2}.
Let N(y) = C_0‖u(y)/φ‖_{L^{4/3}(P;E)} = C_0‖g_y‖_{L^{4/3}(P)}. Then ‖Σy_jx_j‖ ≤ C_0s ≤ N(y) ≤ 5C_0²‖Σy_jx_j‖^{1/2}|y|^{1/2}, which is (E1) with θ = ½, A = 5C_0². The space L^{4/3}(P;E) is a UMD space, with a constant that depends only on E
([HNVW1, Proposition 4.2.15] and the independence of the UMD property of the exponent, [HNVW1, Theorem 4.2.7]). So β_+(N) ≤ C(E), and Theorem E(a) gives the assertion; if Σa_j² < 1 or some a_j = 0, enlarge the a_j.

(b) We verify the hypotheses of Theorem F with b = ½, θ = ½. Given k, let e_1,…,e_r be a finite ⅛-net of the unit sphere of span{x_1,…,x_k} and h_i ∈ X, ‖h_i‖ ≤ 1, e_i(h_i) ≥ 7/8. Take a finite partition of unity (φ_l) on T and points t_l such that
‖h_i(t) − h_i(t_l)‖ ≤ ⅛ if φ_l(t) ≠ 0, for all i, l. Let Y_0 = span{h_i(t_l)} ⊂ Y, V_k = ℓ_∞(Y_0) (one coordinate for each l), T_k(y_l)_l = Σφ_ly_l. Then ‖T_k‖ ≤ 1 and ‖h_i − T_k(h_i(t_l))_l‖ ≤ ⅛. For ‖x‖ = 1 choose i with ‖x − e_i‖ ≤ ⅛; then
‖T_k*x‖ ≥ x(T_k(h_i(t_l))_l) ≥ x(h_i) − ⅛ ≥ e_i(h_i) − ¼ ≥ ½. The space V_k* = ℓ_1(Y_0*) is L¹(ν;Y_0*) with a counting measure ν, and ‖Σ_{j≤M}y_jT_k*x_j‖ ≤ |y| by (B). So as in (a), with C_0 = 1 and E = Y_0*, there are seminorms N_{k,M}
with (F1), A = 5, θ = ½. Since β(Y_0*) = β(Y_0) ≤ β(Y), the numbers β_+(N_{k,M}) are bounded by a constant that depends only on β(Y). Theorem F(a) gives the assertion. ∎

### 4.7 Real Banach lattices of cotype 2

**Lemma 4.** If N is a seminorm on R^m with ½(N(x+y)² + N(x−y)²) ≥ N(x)² + κN(y)² for all x, y, then γ(N) ≥ κ/2.
*Proof.* Let g = N² and let ℓ be a subgradient of g at x. For the points x+d and x the inequality gives g(x+d) ≥ 2g(x+½d) − g(x) + ½κg(d) ≥ g(x) + ℓ(d) + ½κg(d). So E g(x+d) ≥ g(x) + ½κE g(d) if E d = 0. Use this conditionally for each term
of a martingale difference sequence. ∎

**Lemma 5.** Let Ω be a compact space and ‖·‖_Y a seminorm on C(Ω) with ‖z‖_Y ≤ ‖z'‖_Y if |z| ≤ |z'|, and Σ‖z_i‖_Y² ≤ ‖(Σz_i²)^{1/2}‖_Y² for all finite families. Let h_1,…,h_m ∈ C(Ω), Σ|h_j| > 0 everywhere, h(y) = Σy_jh_j, and
‖(Σ_ih(y_i)²)^{1/2}‖_Y² ≤ K²Σ|y_i|² for all finite families in R^m. Let 0 < θ < 1 and 1/p = 1 − θ/2. There is a seminorm N on C(Ω) with ‖z‖_Y ≤ N(z) for all z, N(h(y)) ≤ ‖h(y)‖_Y^{1−θ}(K|y|)^θ for y ∈ R^m, and
½(N(z+w)² + N(z−w)²) ≥ N(z)² + (p−1)N(w)² for all z, w ∈ C(Ω).
*Proof.* All measures are positive Radon measures on Ω. For k ∈ C_+(Ω) = {k ≥ 0} let Φ(k) = ‖k^{1/2}‖_Y²; Φ is monotone, homogeneous and superadditive, hence concave. Let 𝓛 = {λ': Φ(k) ≤ ∫k dλ' for all k ∈ C_+(Ω)}.
*Step 1: if 𝒦 ⊂ C_+(Ω) is convex and contains a strictly positive function, and Φ ≤ K² on 𝒦, there is λ ∈ 𝓛 with ∫k dλ ≤ K² for k ∈ 𝒦.* The convex sets 𝒜 = {(k,s): k ∈ C_+(Ω), s < Φ(k)} and 𝒦×[K²,∞) in C(Ω)×R are disjoint, and 𝒜 has interior points
(near k = 1, since Φ(k) ≥ (min k)Φ(1)). So there are a signed measure λ and numbers μ, α, (λ,μ) ≠ 0, with ∫k dλ − μs ≥ α ≥ ∫k'dλ − μs' for (k,s) ∈ 𝒜, k' ∈ 𝒦, s' ≥ K². Letting s → −∞ we get μ ≥ 0. As 𝒜 is a cone, ∫k dλ ≥ μΦ(k) for
k ∈ C_+(Ω), and α ≤ 0. So λ ≥ 0 and ∫k'dλ ≤ μK² on 𝒦. If μ = 0, then λ = 0, because 𝒦 contains a strictly positive function; so μ > 0, and we may take μ = 1.
We fix λ for 𝒦 = {Σ_ih(y_i)²: Σ|y_i|² ≤ 1}; this set is convex and contains m^{-1}Σh_j². So ∫h(y)²dλ ≤ K²|y|². With 𝒦 = {k+δ}, δ → 0, Step 1 gives Φ(k) = inf_{λ'∈𝓛}∫k dλ' for all k ∈ C_+(Ω).
*Step 2.* Let 𝒲 be the set of all ω with ∫|z|dω ≤ ‖z‖_Y for all z. By the Hahn–Banach theorem ‖z‖_Y = max_{ω∈𝒲}∫|z|dω (replace a norming functional by its absolute value). So λ' ∈ 𝓛 if and only if (∫|z|dω)² ≤ ∫z²dλ' for all z and all ω ∈ 𝒲,
that is, ω ≪ λ' and ∫(dω/dλ')²dλ' ≤ 1 for all ω ∈ 𝒲. For λ_i = l_im with a common measure m this reads ∫w²l_i^{-1}dm ≤ 1 for all ω = wm ∈ 𝒲 (w = 0 a.e. on {l_i = 0}). Hence, if λ_1, λ_2 ∈ 𝓛, then
  λ_1^{1−θ}λ_2^θ := l_1^{1−θ}l_2^θm ∈ 𝓛 (Hölder),   and (s_1l_1^{-1} + s_2l_2^{-1})^{-1}m ∈ 𝓛 for s_1, s_2 > 0, s_1 + s_2 = 1.                                  (Y1)
*Step 3.* Write λ = l m and let N(z)² = inf_{λ'∈𝓛}∫z²dλ'^{1−θ}λ^θ.
(i) By Hölder's inequality ∫z²dλ'^{1−θ}λ^θ ≤ (∫z²dλ')^{1−θ}(∫z²dλ)^θ. So N(z)² ≤ ‖z‖_Y^{2(1−θ)}(∫z²dλ)^θ, and N(h(y)) ≤ ‖h(y)‖_Y^{1−θ}(K|y|)^θ. By (Y1) N(z)² ≥ Φ(z²) = ‖z‖_Y².
(ii) k ↦ N(k^{1/2})² is an infimum of linear functionals, hence superadditive: N((z²+w²)^{1/2})² ≥ N(z)² + N(w)².
(iii) *N((|z|^p+|w|^p)^{1/p})^p ≤ N(z)^p + N(w)^p.* Let k_1 = |z|^p, k_2 = |w|^p, n_1 > N(z)^p, n_2 > N(w)^p. Since 2/p = 2−θ, there are λ_i = l_im ∈ 𝓛 with I_i := ∫k_i^{2−θ}l_i^{1−θ}l^θdm ≤ n_i^{2−θ}. Let s_i = n_i/(n_1+n_2) and
l_3 = (s_1l_1^{-1}+s_2l_2^{-1})^{-1}. By Hölder's inequality with the exponents 2−θ and (2−θ)/(1−θ), (k_1+k_2)^{2−θ} ≤ (Σk_i^{2−θ}(s_il_i^{-1})^{−(1−θ)})(Σs_il_i^{-1})^{1−θ}, that is, (k_1+k_2)^{2−θ}l_3^{1−θ} ≤ Σs_i^{−(1−θ)}k_i^{2−θ}l_i^{1−θ}. By (Y1)
  N((k_1+k_2)^{1/p})² ≤ ∫(k_1+k_2)^{2−θ}l_3^{1−θ}l^θdm ≤ Σs_i^{−(1−θ)}n_i^{2−θ} = (n_1+n_2)^{2−θ},
and 2−θ = 2/p. This proves (iii).
(iv) N is a seminorm: |z+w| ≤ (s^{1−p}|z|^p + (1−s)^{1−p}|w|^p)^{1/p} for 0 < s < 1; by (iii) N(z+w)^p ≤ s^{1−p}N(z)^p + (1−s)^{1−p}N(w)^p, and s = n/(n+n') with n > N(z), n' > N(w) gives N(z+w) ≤ n+n'.
(v) For real numbers s, t we have (½(|s+t|^p + |s−t|^p))^{2/p} ≥ s² + (p−1)t² (the two-point inequality; [BCL, Proposition 3]). So by (iii) and (ii)
  ½(N(z+w)²+N(z−w)²) ≥ (½(N(z+w)^p+N(z−w)^p))^{2/p} ≥ N((½(|z+w|^p+|z−w|^p))^{1/p})² ≥ N((z²+(p−1)w²)^{1/2})² ≥ N(z)² + (p−1)N(w)². ∎

*Remark.* N is the norm of the Calderón product Y^{1−θ}L²(λ)^θ. Lemma 5 replaces the factorization theorems of Krivine and Maurey for operators from ℓ² into a 2-concave lattice.

**Corollary 2** (real scalars). (a) Let x_1,…,x_m ∈ X* satisfy (B) and ‖x_j‖ ≥ c > 0, let Y be a real Banach lattice of cotype 2 and R: span{x_j} → Y linear with C_0^{-1}‖x‖ ≤ ‖Rx‖ ≤ C_0‖x‖. If a_j ≥ 0, Σa_j² ≤ 1, z_j ∈ R, there is F ∈ X with
|z_j + x_j(F)| ≥ a_j for all j ≤ m, ‖F‖ ≤ C(Y,C_0)c^{-4}.
(b) Let X be a real Banach lattice such that X* has cotype 2 (that is, X is 2-convex). For every finite or infinite system x_j ∈ X* with (B) and ‖x_j‖ ≥ c > 0, all a_j ≥ 0 with Σa_j² ≤ 1 and all z_j ∈ R there is F ∈ X with |z_j + x_j(F)| ≥ a_j for ALL j,
‖F‖ ≤ C(X)c^{-4}. In particular (D), inf‖x_j‖ > 0 and largeness are equivalent for these X.
*Proof.* (a) A Banach lattice of cotype 2 is 2-concave [LT79, Theorem 1.f.16], and it has an equivalent lattice norm whose 2-concavity constant is 1 [LT79, Proposition 1.d.8]; this changes C_0 by a factor that depends on Y only. Let f_j = Rx_j,
u(y) = Σy_jf_j and e = Σ|f_j| (we may assume a_j > 0 and Σa_j² = 1). The ideal {f ∈ Y: |f| ≤ te for some t} with the gauge norm is a Banach lattice with the strong unit e, so by Kakutani's theorem [LT79, Theorem 1.b.6] it is C(Ω) for a compact space Ω, with
e ↔ 1, f_j ↔ h_j, Σ|h_j| = 1. The norm of Y restricted to C(Ω) satisfies the first two conditions of Lemma 5. The last one holds with K² = (π/2)C_0²: since E|Σ_ig_is_i| = (2/π)^{1/2}(Σs_i²)^{1/2} for real s_i,
  ‖(Σ_iu(y_i)²)^{1/2}‖_Y = (π/2)^{1/2}‖E|Σ_ig_iu(y_i)|‖_Y ≤ (π/2)^{1/2}E‖u(Σg_iy_i)‖_Y ≤ (π/2)^{1/2}C_0E|Σg_iy_i| ≤ (π/2)^{1/2}C_0(Σ|y_i|²)^{1/2}.
Let N be the seminorm of Lemma 5 for θ = ½, p = 4/3, and N_1(y) = C_0N(h(y)). Then ‖Σy_jx_j‖ ≤ C_0‖u(y)‖_Y ≤ N_1(y) ≤ C_0‖u(y)‖_Y^{1/2}(K|y|)^{1/2} ≤ 2C_0²‖Σy_jx_j‖^{1/2}|y|^{1/2}, and γ(N_1) ≥ (p−1)/2 = 1/6 by Lemma 4.
Theorem E(b) gives ‖F‖ ≤ (C·C_0⁴c^{-2})².
(b) X* is 2-concave [LT79, Theorem 1.f.16], so X is 2-convex, with a constant M [LT79, Proposition 1.d.4]. We verify the hypotheses of Theorem F with b = ½, θ = ½. Given k, let e_1,…,e_r be a ⅛-net of the unit sphere of span{x_1,…,x_k}, h_i ∈ X,
‖h_i‖ ≤ 1, e_i(h_i) ≥ 7/8. Let e = Σ|h_i| and identify the ideal generated by e with C(Ω) as above. Let δ > 0, δ‖e‖ ≤ 1/16, and take a finite partition of unity (φ_l) on Ω and points t_l with |h_i(t) − h_i(t_l)| ≤ δ if φ_l(t) ≠ 0. Let V_k be
R^d (d the number of the φ_l) with the norm ‖(s_l)‖ = ‖(Σ_ls_l²φ_l)^{1/2}‖_X, and T_k(s) = Σs_lφ_l ∈ C(Ω) ⊂ X. By the Cauchy–Schwarz inequality |T_ks| ≤ (Σs_l²φ_l)^{1/2}, so ‖T_k‖ ≤ 1. For s^i = (h_i(t_l))_l we have
‖s^i‖ ≤ ‖|h_i| + δe‖ ≤ 17/16 and ‖h_i − T_ks^i‖ ≤ 1/16. If ‖x‖ = 1 and ‖x − e_i‖ ≤ ⅛, then x(T_ks^i) ≥ e_i(h_i) − ⅛ − 1/16 ≥ 11/16; so ‖T_k*x‖ ≥ 11/17 ≥ ½. The space V_k with the order of the coordinates is a Banach lattice, and it is
2-convex with the constant M, because for s^a ∈ R^d
  ‖(Σ_a|s^a|²)^{1/2}‖_{V_k} = ‖(Σ_a[(Σ_l(s^a_l)²φ_l)^{1/2}]²)^{1/2}‖_X ≤ M(Σ_a‖s^a‖²_{V_k})^{1/2}.
So V_k* is 2-concave with the constant M. By (B), ‖Σy_jT_k*x_j‖ ≤ |y|. As in (a) (with the renorming of [LT79, Proposition 1.d.8], whose constants depend on M only) we get seminorms N_{k,M'} with (F1), θ = ½, A ≤ C(M), γ ≥ 1/6. Theorem F(b) gives the
assertion. If X is large, then ‖x_j‖ ≥ c for some c > 0 (sheet of N141, Section 1). ∎

### 4.8 Spaces defined by a projection of weak type (1,1); H^∞

**Corollary 3.** Let (T,μ) be a probability space and P a (real or complex) linear orthogonal projection in L²(μ) such that its transpose P' (∫(Pf)g dμ = ∫f(P'g)dμ) satisfies μ(|P'g| > t) ≤ C_1‖g‖_1/t for g ∈ L²(μ), t > 0; C_1 ≥ 1. Let X = {f ∈ L^∞(μ): Pf = f}
with the sup norm, and let ψ_1,ψ_2,… ∈ L²(μ) satisfy ‖Σy_jψ_j‖_2 ≤ |y|. Put x_j(f) = ∫fψ_jdμ and suppose ‖x_j‖_{X*} ≥ c > 0 for all j. Then for all a_j ≥ 0 with Σa_j² ≤ 1 and all scalars z_j there is F ∈ X with |z_j + x_j(F)| ≥ a_j for ALL j and
‖F‖_∞ ≤ C·C_1²c^{-4}.

*Example.* T = the circle, P = the Riesz projection, X = H^∞ (complex scalars). By Kolmogorov's theorem P' is of weak type (1,1). Here X* ⊃ L¹/H¹_0, and N below is the norm of L^p/H^p_0. For H^∞ the result is on the sheet of N140; the proof here is different and short.

*Proof.* Let first the system be finite and the scalars real (for complex scalars see 4.15; the seminorm N below is used for real coefficients and Re x_j). Let S = {k ∈ L²(μ): P'k = 0}. Then X = {f ∈ L^∞: ∫fk = 0 for all k ∈ S}; so X is the dual of L¹/S̄ (closure
in L¹), and for g ∈ L² the functional x_g: f ↦ ∫fg on X has the norm dist_{L¹}(g,S). For g ∈ L²(μ) we have
  ‖x_g‖ ≤ ‖P'g‖_1 (since ∫fg = ∫fP'g for f ∈ X),   ‖P'g‖_2 ≤ ‖g‖_2,   μ(|P'g| > t) ≤ 2C_1‖x_g‖/t                                          (P1)
(choose k ∈ S with ‖g−k‖_1 ≤ 2‖x_g‖ and use P'g = P'(g−k); if x_g = 0, then P'g = 0). Let N(y) = ‖P'(Σy_jψ_j)‖_{L^{4/3}(μ)}. As in the proof of Corollary 1, with s = 2C_1‖Σy_jx_j‖ and q = |y|², (P1) gives
  ‖Σy_jx_j‖ ≤ N(y) ≤ (6s^{2/3}q^{1/3})^{3/4} ≤ 6C_1^{1/2}‖Σy_jx_j‖^{1/2}|y|^{1/2}.
By the two-point inequality for L^{4/3} [BCL, Proposition 3] and Lemma 4, γ(N) ≥ 1/6. Theorem E(b) with θ = ½, A = 6C_1^{1/2} gives ‖F‖ ≤ C·C_1²c^{-4}. For an infinite system take solutions F_m for the first m indices; since X is weak* closed in L^∞ and
ψ_j ∈ L¹, a weak* cluster point is a solution. ∎

### 4.9 Real scalars and duals of C*-algebras (Theorem G)

For a C*-algebra 𝔄 let 𝔄_sa be the real Banach space of its self-adjoint elements; its dual 𝔄*_sa consists of the self-adjoint functionals.

**Theorem G.** Let X be a real Banach space, x_j ∈ X* (j ∈ J, finite or countable) with (B) and ‖x_j‖ ≥ c > 0, Z the closed span of the x_j, and R: Z → 𝔄*_sa linear with C_0^{-1}‖x‖ ≤ ‖Rx‖ ≤ C_0‖x‖, C_0 ≥ 1. Then for all a_j ≥ 0 with Σa_j² ≤ 1 there is
F ∈ X with |x_j(F)| ≥ a_j for ALL j and ‖F‖ ≤ C·C_0^{15}c^{-6}, C absolute.

*Examples.* X = 𝔄_sa for every C*-algebra 𝔄, for instance the self-adjoint compact operators on ℓ²; every X for which X* is isomorphic to a real subspace of the predual 𝔐_* of a von Neumann algebra (x ↦ φ_x, φ_x((b_kl)) = ½(x(b_12) + x*(b_21)), is a real-linear isometry of
𝔐_* onto a subspace of the self-adjoint part of M_2(𝔐)_* ⊂ M_2(𝔐)*). So for these X and real scalars (D), inf‖x_j‖ > 0, largeness and finite largeness are equivalent.

*Proof.* Let 𝔐 = 𝔄**, a von Neumann algebra with the predual 𝔄*; y_j = Rx_j ∈ 𝔄*_sa. Let f(t) = 1 − (1−t²)^{1/2} on [−1,1] and dμ(λ) = π^{-1}(1−λ²)^{1/2}dλ on (−1,1). Then for |t| ≤ 1
  g(t) := ∫(1−λt)^{-1}dμ(λ) = f(t)/t² ∈ [½,1],   ∫(1−λt)^{-2}dμ(λ) = (tg(t))' = g(t)(1−t²)^{-1/2} ≤ 1 + |f'(t)|,   f(t) = ∫λ^{-2}((1−λt)^{-1} − 1 − λt)dμ(λ).       (G0)
*Step 0: a state.* The map 𝔄_sa → ℓ², b ↦ (y_j(b))_j, has norm ≤ C_0 by (B); its complex-linear extension to 𝔄 has norm ≤ 2^{1/2}C_0. By Haagerup's theorem [Ha83, Theorem 3.2] (a bounded linear map T from a C*-algebra to a Hilbert space satisfies
‖T(b)‖² ≤ ‖T‖²(ω_1(b*b) + ω_2(bb*)) with two states ω_1, ω_2) and by Kaplansky's density theorem there is a normal state ψ on 𝔐 with
  |Σ_js_jy_j(b)| ≤ K|s|ψ(b²)^{1/2} for all b ∈ 𝔐_sa and s ∈ ℓ²,   K = 2C_0.                                                                      (G1)
*The functional.* U(y) = sup{y(a) − ψ(f(a)): a ∈ 𝔐_sa, ‖a‖ ≤ 1} for y ∈ 𝔄*_sa. It is convex and has the Lipschitz constant 1.

**Claim.** Let κ = c²/(256C_0^6). If y = Σs_iy_i, |s| ≤ 1, 0 < τ ≤ 1, then ½(U(y+τy_j) + U(y−τy_j)) ≥ U(y) + κ_0τ² for all j, with κ_0 = c²κ²/(256C_0²).

*Step 1: the maximum is attained.* By (G0) f is operator convex on [−1,1], since b ↦ b^{-1} is operator convex on positive operators. So a ↦ ψ(f(a)) is convex; it is σ-strongly continuous on the unit ball of 𝔐_sa, hence σ-weakly lower semicontinuous. So the supremum is
attained at some a. We fix it.
*Step 2: ψ(f'(a)²) ≤ K²; in particular ψ(1_{|a|=1}) = 0.* Let k(t) = max(−n,min(n,f'(t))). For small s > 0 we have |t − sk(t)| ≤ |t| on [−1,1]; so a − sk(a) is admissible, and the maximality of a and (G1) give ψ(s^{-1}(f(a) − f(a−sk(a)))) ≤ y(k(a)) ≤ Kψ(k(a)²)^{1/2}.
Since f is convex, the left side increases for s ↓ 0 to ψ((f'k)(a)) ≥ ψ(k(a)²). So ψ(k(a)²) ≤ K²; let n → ∞.
*Step 3: the direction.* Let e = 1_{[−1+κ,1−κ]}(a) and e' = 1−e. For |t| > 1−κ we have f'(t)² ≥ (1−κ)²/(2κ) ≥ 1/(4κ); so ψ(e') ≤ 4κK² by Step 2. Choose d_0 ∈ 𝔐_sa, ‖d_0‖ ≤ 1, y_j(d_0) = ‖y_j‖ ≥ c/C_0, and d = d_0 − e'd_0e' = d_0e + ed_0e'.
Since (e'd_0e')² ≤ e', (G1) gives |y_j(e'd_0e')| ≤ Kψ(e')^{1/2} ≤ 2K²κ^{1/2} = c/(2C_0). So y_j(d) ≥ c/(2C_0).
*Step 4: a ± td stays in the ball after a small change of scale.* Let 0 < t ≤ κ/4, r = (1+8t²/κ)^{-1} ≥ ½. Then ‖r(a±td)‖ ≤ 1. Indeed, with respect to e, e' the operator r^{-1} − (a+td) has the blocks P = r^{-1} − a_1 − td_11 ≥ κ − t ≥ ¾κ, Q = r^{-1} − a_2 ≥ 8t²/κ
and −td_12, −td_21, where ‖d_kl‖ ≤ 1, d_22 = 0. Since t²d_21P^{-1}d_12 ≤ 4t²/(3κ) ≤ Q, it is ≥ 0 (Schur complement). The other three cases (−d; −a) are the same.
*Step 5: the second difference.* Let b = ra, v = rtd, so ‖b±v‖ ≤ 1, and G_λ = (1−λb)^{-1}, R_λ = ½((1−λ(b+v))^{-1} + (1−λ(b−v))^{-1}) ≥ 0 for |λ| < 1. The resolvent identity, used twice, gives (1−λ(b+v))^{-1} = G_λ + λG_λvG_λ + λ²G_λv(1−λ(b+v))^{-1}vG_λ. With (G0)
  ½(f(b+v) + f(b−v)) − f(b) = ∫G_λvR_λvG_λdμ(λ).                                                                                                (G2)
Let ψ(x) = ⟨xξ,ξ⟩ in the GNS representation. Then ψ of (G2) is r²t²∫⟨R_λζ_λ,ζ_λ⟩dμ, ζ_λ = dG_λξ = ζ'_λ + ζ''_λ, ζ'_λ = d_0eG_λξ, ζ''_λ = ed_0e'G_λξ, and ⟨R_λζ_λ,ζ_λ⟩ ≤ 2⟨R_λζ'_λ,ζ'_λ⟩ + 2⟨R_λζ''_λ,ζ''_λ⟩.
(i) ζ'_λ = Σ_{n≥0}λ^nζ_n with ζ_n = d_0(ra)^neξ, ‖ζ_n‖ ≤ (1−κ)^n; and ∫R_λdμ = ½(g(b+v) + g(b−v)) ≤ 1 by (G0). By Minkowski's inequality (∫⟨R_λζ'_λ,ζ'_λ⟩dμ)^{1/2} ≤ Σ_n(∫⟨R_λζ_n,ζ_n⟩dμ)^{1/2} ≤ Σ_n(1−κ)^n = 1/κ.
(ii) ζ''_λ lies in the range of e, and eR_λe ≤ (2/κ)e: the e-corner of (1−λ(b±v))^{-1} is (P_λ − λ²v_12Q_λ^{-1}v_21)^{-1} with P_λ = 1 − λb_1 ∓ λv_11 ≥ κ − t ≥ ¾κ and Q_λ = 1 − λb_2 ≥ 1−r ≥ 4t²/κ, so that λ²v_12Q_λ^{-1}v_21 ≤ κ/4. Hence, by (G0) and Step 2,
  ∫⟨R_λζ''_λ,ζ''_λ⟩dμ ≤ (2/κ)∫‖G_λξ‖²dμ ≤ (2/κ)(1 + ψ(|f'(ra)|)) ≤ (2/κ)(1 + ψ(|f'(a)|)) ≤ 2(1+K)/κ.
Since κ ≤ 1/(256C_0^6), this gives ½ψ(f(r(a+td)) + f(r(a−td))) ≤ ψ(f(ra)) + t²(2κ^{-2} + 4(1+K)/κ) ≤ ψ(f(a)) + 3κ^{-2}t².
*Step 6: the gain.* We use the points r(a±td) in the definition of U(y±τy_j). Since |y(a)| ≤ ‖y‖ ≤ C_0 and 1−r ≤ 8t²/κ,
  ½(U(y+τy_j) + U(y−τy_j)) ≥ r y(a) + rτt y_j(d) − ψ(f(a)) − 3κ^{-2}t² ≥ U(y) + τtc/(4C_0) − (8C_0/κ + 3κ^{-2})t² ≥ U(y) + τtc/(4C_0) − 4κ^{-2}t².
With t = τcκ²/(32C_0) ≤ κ/4 the last two terms give τ²c²κ²/(256C_0²). This proves the claim.

*End of the proof.* Item (ix), Step 1, on the sheet of N141 says (for M = 1 and real scalars): *if there are L, κ_0 > 0 such that for all a_j > 0 with Σa_j² ≤ 1 there is a convex function W: Z → R, Lipschitz with the constant L on the ball of radius 2, with
½(W(z+a_jx_j) + W(z−a_jx_j)) ≥ W(z) + κ_0a_j² for all j and all z = Σ_{i≠j}±a_ix_i, then for all b_j ≥ 0 with Σb_j² ≤ 1 some F ∈ X with ‖F‖ ≤ 3L/κ_0 has |x_j(F)| ≥ b_j for all j.* By the Claim W(z) = U(Rz) has this property with L = C_0, for all (a_j) at once. So
‖F‖ ≤ 3C_0/κ_0 = C·C_0^{15}c^{-6}. ∎

### 4.10 Functions of Gaussian variables with values in the ball

**Lemma 6.** (a) For every b ∈ (0,∞)^m there is a Borel function V: R^m → X, ‖V‖ ≤ 1, with E g_j x_j(V(g)) ≥ c_1 b_j/|b| for all j.
(b) For every compact set 𝔅 ⊂ (0,∞)^m there are Borel functions f_b: R^m → X (b ∈ 𝔅), such that b ↦ f_b is continuous from 𝔅 to L²(γ;X) and
   ‖f_b‖ ≤ Λ_b := 4|b|/c_1 everywhere,   E g_j x_j(f_b(g)) ≥ b_j for all j.                                                      (1)

*Proof.* (a) Let 𝒱 be the set of all Borel V with ‖V‖ ≤ 1 (modulo null sets). It is convex, and it is compact for the weak* topology of L^∞(γ;X) = L¹(γ;X*)*. So
D = {(E g_jx_j(V))_j : V ∈ 𝒱} is a compact convex set in R^m. If no element of D is ≥ p := c_1b/|b| coordinatewise, then D and p + [0,∞)^m can be strictly
separated: there is y with max_{d∈D}⟨y,d⟩ < inf{⟨y,q⟩: q ∈ p + [0,∞)^m}. Then y ≥ 0, y ≠ 0, and max_D⟨y,d⟩ < ⟨y,p⟩ ≤ c_1|y|. But
max_D⟨y,d⟩ = sup_{V∈𝒱} E⟨Σ g_jy_jx_j, V(g)⟩ = E‖Σ g_jy_jx_j‖ ≥ c_1|y| by Lemma 1, a contradiction.

(b) For b⁰ ∈ 𝔅 let V_{b⁰} be as in (a) and U(b⁰) = {b: b_j < 2b⁰_j for all j, |b⁰| < 2|b|}, an open neighbourhood of b⁰. For b ∈ U(b⁰) we have
c_1b⁰_j/|b⁰| ≥ c_1b_j/(4|b|). Finitely many sets U(b^k) cover 𝔅; let ψ_k be a continuous partition of unity on 𝔅 with ψ_k = 0 outside U(b^k). Take
f_b = Λ_b Σ_k ψ_k(b)V_{b^k}. ∎

### 4.11 Occupation times

All processes are adapted to a filtration (F_t) (usual conditions) with respect to which B_1,…,B_m are independent Brownian motions. **1** = (1,…,1).

**Lemma 7.** Let M ≥ 1, and let P = (P_ij) be an m×m matrix with P_ij ≥ 0 for which the series S := M Σ_{l≥0} 2^l P^l **1** converges. Let
  u_i(t) = u_i(0) + Σ_j ∫_0^t τ_ij χ_j^{1/2} dB_j   (i ≤ m),
where τ_ij, χ_j are bounded and progressively measurable, 0 ≤ χ_j ≤ 1, and
  χ_i(t) = 0 if |u_i(t)| ≥ 2;   τ_ii(t)² ≥ 1/4 if χ_i(t) > 0.                                                                        (2)
Fix k, let λ = Σ_{l≥0} (P^T)^l e_k, so that λ_j − (P^Tλ)_j = δ_jk, and put
  G_j² = M^{-1} Σ_i λ_i τ_ij²,   Z = Σ_j χ_j (G_j² − (P^Tλ)_j)_+ .
Then for every stopping time σ
  E[∫_σ^∞ χ_k dt | F_σ] ≤ 80 S_k + E[∫_σ^∞ Z dt | F_σ].                                                                                 (3)
If ζ = E∫_0^∞ Z dt, then for n = 1, 2, …
  P(∫_0^t χ_k ds ≥ 162 n S_k for some t < ∞) ≤ 2^{-n} + ζ/S_k .                                                                        (4)

*Proof.* Let φ: R → [0,∞) be the even C¹ function with φ' (0) = 0, φ'' = −1 on (0,2), φ'' = 1/(4M) on (2, 2+8M) and φ = 0 on [2+8M, ∞). (So φ'(2) = −2,
φ'(2+8M) = 0, φ(2) = 8M.) It is decreasing on [0,∞) and φ ≤ φ(0) = 8M + 2 ≤ 10M. Since φ' is Lipschitz, Itô's formula holds for φ(u_i) with the second derivative
defined almost everywhere ([RY, Ch. VI, Theorem 1.5 and Corollary 1.6]). The drift of φ(u_i) is ½φ''(u_i) Σ_j τ_ij²χ_j. If |u_i| < 2, this is at most
−½τ_ii²χ_i ≤ −χ_i/8, by (2). If |u_i| ≥ 2, then χ_i = 0, and it is at most (8M)^{-1} Σ_j τ_ij²χ_j. So in both cases it is at most −χ_i/8 + (8M)^{-1}Σ_j τ_ij²χ_j.
Hence the drift of Φ = Σ_i λ_iφ(u_i) is at most
  −(1/8) Σ_j χ_j(λ_j − G_j²) ≤ −(1/8) Σ_j χ_j(λ_j − (P^Tλ)_j) + Z/8 = −χ_k/8 + Z/8.
The stochastic integrals in Φ have bounded integrands, so they are martingales. Moreover 0 ≤ Φ ≤ 10M Σ_i λ_i = 10M Σ_l (P^l**1**)_k ≤ 10S_k. Taking conditional
expectations between σ∧T and T and letting T → ∞ we get (3).

For (4) we may assume ζ < S_k. Let Y_t be a right-continuous version of the martingale E[∫_0^∞ Z ds | F_t], and T' = inf{t: Y_t ≥ S_k}. By Doob's inequality
P(T' < ∞) ≤ ζ/S_k. Let σ_r = inf{t: ∫_0^t χ_k ds ≥ 162 r S_k}, r = 0,…,n. On the event {σ_r < ∞, σ_r < T'} the right side of (3) for σ = σ_r is at most 81S_k,
so by Markov's inequality P(σ_{r+1} < ∞ | F_{σ_r}) ≤ 1/2 there. Hence P(σ_{r+1} < ∞, σ_r < T') ≤ ½P(σ_r < ∞, σ_r < T') ≤ ½P(σ_r < ∞, σ_{r−1} < T') for r ≥ 1, and
P(σ_1 < ∞, σ_0 < T') ≤ ½. So P(σ_n < ∞, σ_{n−1} < T') ≤ 2^{-n}, and (4) follows. ∎

*Remark.* The function φ says how far a coordinate has to be moved away from the critical interval before it is safe: u_i is a martingale, so its own noise lowers φ
only while |u_i| < 2; the long flat tail makes φ insensitive (factor 1/(8M)) to the noise of the other coordinates.

### 4.12 The weights: a fixed point

**Lemma 8.** Let a ∈ (0,∞)^m, |a| = 1, C_0 ≥ 1, K_2 ≥ 1, C_1 = 4C_0², M = 8C_1, r² = 15K_2C_1, and 𝔅 = {b ∈ R^m: b_j ≥ a_j for all j, |b| ≤ r}. Let H_ij: 𝔅 → [0,∞)
(i, j ≤ m) be continuous with Σ_{i,j} H_ij(b)² ≤ C_0²|b|². Then there is b ∈ 𝔅 such that
(i)  Σ_i H_ij(b)² ≤ C_1 b_j² for all j;
(ii) for W_ij = H_ij(b)² a_j²/(a_i² b_j²), P = M^{-1}W, the series S = M Σ_{l≥0} 2^l P^l **1** converges, and K_2 a_j² S_j ≤ b_j² for all j.
Note that 2PS = S − M**1** ≤ S coordinatewise, so (P^l S)_k ≤ 2^{-l}S_k.

*Proof.* For b ∈ 𝔅 let h_j² = Σ_i H_ij(b)², W'_ij = H_ij(b)² min(1, C_1b_j²/h_j²) a_j²/(a_i²b_j²) (W'_ij = 0 if h_j = 0) and P' = M^{-1}W'. The W'_ij are continuous in b, and
Σ_i a_i²W'_ij ≤ C_1a_j². So for x ∈ [0,∞)^m and |x|_a := Σ_k a_k²x_k we have |P'x|_a ≤ (C_1/M)|x|_a = |x|_a/8. Hence S' = M Σ_l 2^l P'^l **1** converges uniformly on 𝔅,
S' is continuous in b, and Σ_k a_k²S'_k ≤ M Σ_l 4^{-l} = 4M/3 = 32C_1/3. Let
  Θ(b)_j = (h_j²/C_1 + K_2a_j²S'_j)^{1/2}.
Since S'_j ≥ M ≥ 1, Θ(b)_j ≥ a_j; and |Θ(b)|² ≤ C_0²|b|²/C_1 + 32K_2C_1/3 ≤ r²/4 + 32K_2C_1/3 ≤ r². So Θ maps the compact convex set 𝔅 continuously into itself, and by
Brouwer's theorem b = Θ(b) for some b ∈ 𝔅. Then h_j² ≤ C_1b_j², which is (i); so W' = W, S' = S, and (ii) holds. ∎

### 4.13 Proof of Theorem B

**Parameters.** Let 0 < V ≤ 1 and
  n = ⌈log_2(8/V)⌉ ≤ 4 ln(e/V),  p = 12 ln(e/V),  C_0 = 4·2^{1/2}e/c_1,  C_1 = 4C_0²,  ε = 1/(8C_1p),  K_2 = 162 n/ε,  M = 8C_1.
Then 652 n e^{-p} ≤ V/8, because e^p ≥ e^{10}(e/V)² ≥ 652·8·4·ln(e/V)/V.

**The function F.** Let 𝔅 be the set of Lemma 8 for these C_0, K_2, and let f_b (b ∈ 𝔅) be as in Lemma 6(b). For s ∈ [0,1)^m, w ∈ R^m let
  F_b(s,w) = E f_b(w + (1−s)^{1/2}g)   (coordinatewise: w_j + (1−s_j)^{1/2}g_j),   D_ij = ∂_{w_j} x_i(F_b).
F_b is the conditional expectation of f_b(W_1(1),…,W_m(1)), W_j independent Brownian motions, if W_j is known on [0,s_j] and W_j(s_j) = w_j. We have ‖F_b‖ ≤ Λ_b, and F_b is
smooth, with bounded derivatives of all orders on [0,½]^m × R^m, and
  ∂_{s_j}F_b + ½∂²_{w_j}F_b = 0,   ∂_{w_j}F_b(s,w) = (1−s_j)^{-1/2} E g_j f_b(w + (1−s)^{1/2}g).                                       (5)
In particular D_jj(0,0) = E g_jx_j(f_b(g)) ≥ b_j. By Bessel's inequality for the orthonormal system (g_j) in L²(γ) and by (B), with ½ = (½,…,½),
  Σ_{i,j} D_ij(½,w)² ≤ 2 Σ_i E|x_i(f_b(w + 2^{-1/2}g))|² ≤ 2Λ_b² = 32|b|²/c_1².
Let H_ij(b) = e (E D_ij(½, 2^{-1/2}g)²)^{1/2}. Then Σ H_ij(b)² ≤ C_0²|b|², and H_ij is continuous in b, because b ↦ f_b ∈ L²(γ;X) is continuous and the map f ↦ D_ij(½, 2^{-1/2}·)
is linear and bounded from L²(γ;X) to L²(γ). Let b be as in Lemma 8, with W, P, S. We drop the index b of f, F, and put
  θ_j = a_j/b_j ≤ 1,   N_j = 162 n S_j;   by Lemma 8(ii)  θ_j²N_j ≤ 162n/K_2 = ε ≤ 1/16.                                                  (6)

**The process.** Let η(y) = min(1, (2−|y|)_+). We consider s(t) ∈ [0,ε]^m, w(t) ∈ R^m with s(0) = w(0) = 0 and
  ds_j = θ_j²χ_j dt,  dw_j = θ_jχ_j^{1/2}dB_j,  χ_j = η(u_j)² 1_{t<ρ_j},  u_j = a_j^{-1}(z_j + x_j(F(s,w))),
where ρ_j ≤ ∞ is the first time at which s_j = θ_j²N_j or D_jj(s,w) = b_j/2. So a coordinate w_j moves only while the j-th inequality fails, and it is stopped for good
("j is lost") when its budget is used up or its own coefficient has become too small. Between the times ρ_j this is a stochastic differential equation with bounded Lipschitz
coefficients, and s_j ≤ θ_j²N_j ≤ ε; so there is a strong solution, constructed in at most m+1 steps. We write F(t) = F(s(t),w(t)), D_ij(t) = D_ij(s(t),w(t)).

By (5) and Itô's formula, for G = F and for G = ∂_{w_j}F the process G(s(t),w(t)) is a bounded martingale with d G = Σ_j ∂_{w_j}G θ_jχ_j^{1/2}dB_j. Hence ‖F(t)‖ ≤ Λ_b, and
  du_i = Σ_j τ_ij χ_j^{1/2} dB_j,   τ_ij(t) = a_i^{-1}θ_jD_ij(t).
If χ_i(t) > 0, then t < ρ_i, so D_ii(t) > b_i/2 and τ_ii(t)² = D_ii(t)²/b_i² ≥ 1/4. So (2) holds.

**Hypercontractive bounds.** Let G be F, or a derivative ∂_{w_j}F, followed by a linear map to a Euclidean space, and q² = E|G(½, 2^{-1/2}g)|². Then
  E sup_t |G(s(t),w(t))|^p ≤ 4q^p,   E sup_t |G(s(t),w(t)) − G(0,0)|^p ≤ 4(4C_1)^{-p/2}q^p.                                              (7)
*Proof.* Fix t and let w̄ = w(t) + (ε−s(t))^{1/2}g', g' independent of the B_j. Since s_j ≤ ε, the martingale exp(i⟨ξ,w(t)⟩ + ½Σξ_j²s_j(t)) is bounded, so
E e^{i⟨ξ,w̄⟩} = E exp(i⟨ξ,w(t)⟩ − ½Σξ_j²(ε−s_j(t))) = e^{-ε|ξ|²/2}: the vector w̄ has the law of ε^{1/2}g. Moreover G(s,w) = E G(ε**1**, w + (ε−s)^{1/2}g'), so
G(s(t),w(t)) = E[G(ε**1**,w̄) | F_t], and E|G(s(t),w(t))|^p ≤ E|G(ε**1**,ε^{1/2}g)|^p. By Doob's inequality, and since (p/(p−1))^p ≤ 4 for p ≥ 2, the left side of (7) is at most
4E|G(ε**1**,ε^{1/2}g)|^p. Let h(y) = G(½,2^{-1/2}y) and T_ρh(y) = E h(ρy + (1−ρ²)^{1/2}g'). Then G(ε**1**,ε^{1/2}y) = T_ρh(y) with ρ² = 2ε = ρ_1²ρ_2², ρ_1² = 1/p, ρ_2² = 1/(4C_1),
and T_ρ = T_{ρ_1}T_{ρ_2}. By Nelson's theorem [Ne], T_{ρ_1} maps L²(γ) to L^p(γ) with norm 1, since (p−1)ρ_1² ≤ 1; this holds also for vector-valued functions, since
|T_ρh| ≤ T_ρ|h|. So E|T_ρh(g)|^p ≤ (E|T_{ρ_2}h(g)|²)^{p/2} ≤ q^p. This is the first bound. For the second one replace h by h − Eh(g), Eh(g) = G(0,0); then
E|T_{ρ_2}(h−Eh)(g)|² ≤ ρ_2²E|h(g)|² = q²/(4C_1). ∎

**The coefficients D_jj.** For G = D_jj we have q = H_jj/e ≤ C_1^{1/2}b_j/e by Lemma 8(i). So by (7) and Chebyshev's inequality
  P(D_jj(t) = b_j/2 for some t) ≤ P(sup_t|D_jj(t) − D_jj(0)| ≥ b_j/2) ≤ (2/b_j)^p·4(4C_1)^{-p/2}(C_1^{1/2}b_j/e)^p = 4e^{-p}.                  (8)

**The budgets.** Fix k. Let λ, G_j, Z, ζ be as in Lemma 7 and π_j = (P^Tλ)_j. G_j(t) is the Euclidean norm of the vector (θ_j(λ_i/M)^{1/2}a_i^{-1}D_ij(t))_{i≤m}, and for this
vector-valued function q² = θ_j²M^{-1}Σ_i λ_ia_i^{-2}e^{-2}H_ij² = e^{-2}M^{-1}Σ_iλ_iW_ij = e^{-2}π_j. If π_j > 0, then by (7)
  E sup_t (G_j² − π_j)_+ ≤ π_j^{1−p/2} E sup_t G_j^p ≤ 4π_j^{1−p/2}(e^{-2}π_j)^{p/2} = 4e^{-p}π_j;
if π_j = 0, then G_j = 0. Since ∫_0^∞χ_jdt ≤ N_j,
  ζ ≤ Σ_j N_j·4e^{-p}π_j = 648 n e^{-p} Σ_j S_jπ_j = 648 n e^{-p} Σ_{l≥1}(P^lS)_k ≤ 648 n e^{-p}S_k,
by the note in Lemma 8. So (4) gives P(∫_0^tχ_k = N_k for some t < ∞) ≤ 2^{-n} + 648ne^{-p}. With (8) we get, for every k,
  P(k is lost) = P(ρ_k < ∞) ≤ 2^{-n} + 652 n e^{-p} ≤ V/8 + V/8 = V/4.                                                                       (9)

**Conclusion.** The bounded martingale F(t) converges almost surely; let F_∞ be its limit, ‖F_∞‖ ≤ Λ_b. If ρ_j = ∞, then χ_j(t) = η(u_j(t))² converges and ∫_0^∞χ_jdt < ∞, so the limit
of u_j(t) is a zero of η, that is, |z_j + x_j(F_∞)| ≥ 2a_j. By (9) the expectation of Σ{a_j²: ρ_j < ∞} is at most V/4. So for some ω the vector F = F_∞(ω) satisfies
  ‖F‖ ≤ Λ_b,   Σ{a_j²: |z_j + x_j(F)| < 2a_j} ≤ V.                                                                                             (10)
Finally Λ_b = 4|b|/c_1 ≤ (4/c_1)(15K_2C_1)^{1/2} = (4/c_1)(15·1296·np)^{1/2}C_1 ≤ C c_1^{-3} ln(e/V), since C_1 = 128e²/c_1² and np ≤ 48(ln(e/V))². This proves Theorem B for finite
systems with Σa_j² = 1.

*Infinite systems.* Let Σ_J a_j² ≤ 1. Take a finite J_0 ⊂ J with Σ_{J∖J_0}a_j² ≤ V/2, drop the indices with a_j = 0, and apply (10) with V/2 to the system (x_j)_{j∈J_0} and the weights
a_j/A, A = (Σ_{J_0}a_j²)^{1/2} ≤ 1 (if A = 0 there is nothing to prove). By 4.0 the solution lifts to X with at most twice the norm. ∎

*Finite dimension.* Let K ⊂ B_2^m, d(K) ≥ c, |a| = 1, a_j > 0. Apply (10) to X = span K with the unit ball K, the coordinate functionals, z_j = 0, a'_j = max(a_j,m^{-1/2})/A',
A' = |(max(a_j,m^{-1/2}))_j| ≤ 2^{1/2}, and V = 1/(4m). Since a'_j² ≥ 1/(2m) > V, no index is exceptional, and |x_j(F)| ≥ 2a'_j ≥ a_j for all j. So L(K) ≤ C c^{-6} ln(em). ∎

### 4.14 Linear corrections; proof of Theorem C

**The process.** Let now C_0 = 4/c_1, K_2 = 1, C_1 = 4C_0² = 64/c_1², M = 8C_1, let 𝔅 be the set of Lemma 8, f_b as in Lemma 6(b), and
  f_j = f_j(b) = E g_jf_b(g) ∈ X,   H_ij(b) = |x_i(f_j)|.
By Bessel's inequality in L²(γ) and (B), Σ_{i,j}H_ij² ≤ E Σ_i|x_i(f_b(g))|² ≤ Λ_b² = C_0²|b|²; H_ij is continuous in b. Let b be as in Lemma 8. Then
  x_j(f_j) ≥ b_j,   θ_j := a_j/x_j(f_j) ≤ a_j/b_j ≤ S_j^{-1/2},   Λ_b ≤ (4/c_1)(15C_1)^{1/2} ≤ 124 c_1^{-2} ≤ C c^{-4}.                             (11)
Let X(t) = (X_1,…,X_m) be the solution of
  dX_j = θ_jχ_j^{1/2}dB_j,  X_j(0) = 0,  χ_j = η(u_j)²1_{t<ρ_j},  u_i = a_i^{-1}(z_i + Σ_j x_i(f_j)X_j),
η as in 4.13; here ρ_j is the first time with ∫_0^tχ_j = 162nS_j, n = ⌈log_2(4/V)⌉. Lemma 7 applies with τ_ij = a_i^{-1}x_i(f_j)θ_j: τ_ii = 1 and
τ_ij² ≤ W_ij, so G_j² ≤ (P^Tλ)_j and Z = 0. By (4) and (11)
  P(ρ_k < ∞) ≤ 2^{-n} ≤ V/4,   ⟨X_k⟩_∞ = θ_k²∫_0^∞χ_kdt ≤ 162n =: D.                                                                          (12)
So the martingales X_k are bounded in L² and converge a.s.; let F_∞ = Σ_j X_j(∞)f_j. As in 4.13, |z_j + x_j(F_∞)| ≥ 2a_j a.s. for all j with ρ_j = ∞,
and P(Σ{a_j²: ρ_j < ∞} > V) ≤ ¼ by (12).

**The norm.** Let g' be independent of the B_j. As in the proof of (7), Y_j = X_j(∞) + (D − ⟨X_j⟩_∞)^{1/2}g'_j are independent normal variables with variance D, and
F_∞ = E[Σ Y_jf_j | F_∞]. Hence, with the Gaussian K-convexity constant κ of X, that is, (E‖Σg_jE g_jf(g)‖²)^{1/2} ≤ κ(E‖f(g)‖²)^{1/2},
  E‖F_∞‖² ≤ D E‖Σ g_jf_j‖² ≤ Dκ²E‖f_b(g)‖² ≤ Dκ²Λ_b².
So P(‖F_∞‖ > 2D^{1/2}κΛ_b) ≤ ¼, and with probability at least ½ both estimates hold: ‖F_∞‖ ≤ C c^{-4}κ(ln(e/V))^{1/2}, and |z_j + x_j(F_∞)| ≥ 2a_j outside a set of a²-mass V. For the space
X = X_0 = E* of 4.0, E ⊂ Z, we have κ(X_0) = κ(E) ≤ κ(Z) (the projection f ↦ Σg_jE g_jf is self-adjoint). The passage to infinite systems and the bound for L(K) are as in 4.13. ∎

### 4.15 Complex scalars

Let X be a complex Banach space, x_j ∈ X* complex linear, with (B) and (D_c) for the complex moduli |x_j(f)|, and let z_j ∈ C. Consider X as a real space and y_j = Re x_j. Then (B) holds for (y_j). For ‖f‖ ≤ 1 the mean of Σb_j|y_j(e^{iϑ}f)| over ϑ is
(2/π)Σb_j|x_j(f)|; so (y_j) satisfies (D_{2c/π}). The map x ↦ Re x is a real-linear isometry of X* onto the dual of the real space X; so ‖Σs_jy_j‖ = ‖Σs_jx_j‖ for real s_j, and the closed real span of the y_j is isometric to a real subspace of Z. Its constants β, β_+
(defined with the signs ±1) and κ are not larger than those of Z. Finally |z_j + x_j(F)| ≥ |Re z_j + y_j(F)|. Hence Theorems A, B, C, E, F, G and Corollaries 1 and 3 hold for complex scalars, with c replaced by 2c/π (in Theorems E(b), F(b), G and in Corollary 3 with the
same c); the seminorms in Theorems E and F are needed for real coefficients only. ∎

## 5. Bearing on the question of the sheet, and what stays open

1. *The "natural open case" of the sheet of N141* (real scalars, Z of cotype 2, for example X = the self-adjoint compact operators on ℓ²) is settled for all duals of C*-algebras (Theorem G) and for X a 2-convex real Banach lattice (Corollary 2(b)), for finite and infinite systems.
   For Z a subspace of a real Banach lattice of cotype 2 and arbitrary X the finite-dimensional question is settled (Corollary 2(a)), the infinite one is open if X is not as in Theorem F.
2. *Classes without cotype 2.* UMD spaces (Theorem A): L^p, Sobolev, Besov and Triebel–Lizorkin spaces with parameters in (1,∞), Schatten classes and non-commutative L^p, 1 < p < ∞, their closed subspaces and quotients. X = C(T;Y) with Y UMD (Corollary 1): for example C(T;ℓ^q), 1 < q < ∞;
   for q < 2 the space L¹(ν;ℓ^{q'}) has no cotype 2, and the convex functionals of the sheet are not available. If Z is a UMD space of cotype 2, Theorem A is already contained in items (iv), (ix), (xii) of the sheet.
3. *All bodies.* L(K) ≤ Cd(K)^{-6}ln(em). On the sheet: L(K) ≤ C(c,γ)(ln em)^{γ/2} with γ/2 > 1 + 2log_2(1/c). For fixed V the exceptional-mass statement (c) of the sheet is improved in the same way.
4. *Restrictions on a counterexample to FD-Q3* (bodies K_m with d(K_m) ≥ c, L(K_m) → ∞): L(K_m) = O(ln m), and O((ln m)^{1/2}) if the K-convexity constants stay bounded; and for all θ < 1, A, B there are only finitely many m for which some seminorm N_m with
   h_{K_m} ≤ N_m ≤ A h_{K_m}^{1−θ}|·|^θ has β_+(N_m) ≤ B or γ(N_m) ≥ 1/B. In particular the complex interpolation spaces between h_{K_m} and ℓ² must have unbounded constants β_+. (They always have martingale cotype 2/θ with a constant that depends on θ only; this is not enough.)
5. *N142:* yes if Z is reflexive (Proposition D), and in the cases of Theorems F and G. A counterexample needs a non-reflexive Z.
6. *Open:* FD-Q3 for general bodies, and N142 in general. In the proof of Theorem B the obstacle is one point: the diffusion of 4.13 stays in ΛK for free, for every body, but a fixed fraction e^{−cΛ} of the coordinates needs more activity than its budget. In the proof of Theorem E
   the obstacle is the upper bound o(Λ^{1/2}) for the randomized sum of one martingale that is bounded in the norm and has energy Λ in ℓ².

## 6. Literature

Read for this report: the sheets of N141 and N142, the working files of targets/large-spaces-3 and large-spaces-4. Searched on 29 December 2026 (web and arXiv): coefficient problem / large spaces / UMD; proofs of plank theorems by diffusions; decoupling in UMD spaces; the non-commutative
little Grothendieck inequality; factorization of (q,1)-summing operators; convexity in Banach lattices. Nothing on N141, N142 for the classes in Theorems A, G and Corollaries 1, 2 and no logarithmic bound with an absolute exponent was found.

*Known, with credit.* The contraction principle [LT, Theorem 4.12]. The witness and the walk of 4.2 (for z = 0, a_j = A_j): item (xii) on the sheet of N141. One-sided randomized UMD constants: Garling; see [HNVW1, Section 4.2]. Superreflexivity of UMD spaces: Maurey [Mau], Aldous [Al];
[HNVW1, Theorem 4.3.3]. Lemma 3: Nikishin, Maurey, Pisier [Pi86]. Lemma 5: the space is the Calderón product of a 2-concave lattice and an L²-space; the factorization of operators from ℓ² through L² into 2-concave lattices is due to Krivine and Maurey (see [LT79, Section 1.d and
Theorem 1.f.14]); convexity of such products: Pisier [Pi79]. The two-point inequality: Gross, Bonami; see [BCL]. The little Grothendieck inequality for C*-algebras: Pisier [Pi78], Haagerup [Ha83, Theorem 3.2]; it is quoted in this form in [Ha85, Section 1]. The scheme "functional
sup{y(a) − Ψ(a)}" is Nazarov's functional ∫s(y/φ)φ in dual form; for L¹ see item (ix) on the sheet. The ℓ²-sum of operators in Theorem F: item (viii) on the sheet of N142. For H^∞ see the sheet of N140. Nelson's theorem [Ne].
*NEW AS FAR AS WE CAN TELL.* Lemma 1 (the condition (D), which concerns the best signs, implies the same lower bound for random signs, for all weights); its combination with the walk on signs; Theorems A, E, F, G and Corollaries 1, 2; the finite second difference in 4.9 (Steps 4, 5); Theorems B and C with the
diffusion that moves only the failing coordinates (Lemma 7), the choice of the weights by Brouwer's theorem (Lemma 8) and the martingales E[f(g) | partial information], which stay in a multiple of an arbitrary convex body. Proposition D is elementary; we did not find it on the sheets.

References. [Al] D. J. Aldous, Unconditional bases and martingales in L_p(F), Math. Proc. Cambridge Philos. Soc. 85 (1979), 117–123. [BCL] K. Ball, E. A. Carlen, E. H. Lieb, Sharp uniform convexity and smoothness inequalities for trace norms, Invent. Math. 115 (1994), 463–482.
[Ha83] U. Haagerup, Solution of the similarity problem for cyclic representations of C*-algebras, Ann. of Math. 118 (1983), 215–240. [Ha85] U. Haagerup, The Grothendieck inequality for bilinear forms on C*-algebras, Adv. Math. 56 (1985), 93–116. [HNVW1] T. Hytönen, J. van Neerven, M. Veraar, L. Weis,
Analysis in Banach Spaces, Vol. I, Springer, 2016. [LT] M. Ledoux, M. Talagrand, Probability in Banach Spaces, Springer, 1991. [LT79] J. Lindenstrauss, L. Tzafriri, Classical Banach Spaces II, Springer, 1979. [Mau] B. Maurey, Système de Haar, Séminaire Maurey–Schwartz 1974–1975, Exp. I–II, École
Polytechnique, Paris, 1975. [Ne] E. Nelson, The free Markoff field, J. Funct. Anal. 12 (1973), 211–227. [Pi78] G. Pisier, Grothendieck's theorem for noncommutative C*-algebras, with an appendix on Grothendieck's constants, J. Funct. Anal. 29 (1978), 397–415. [Pi79] G. Pisier, Some applications of the complex
interpolation method to Banach lattices, J. Analyse Math. 35 (1979), 264–281. [Pi86] G. Pisier, Factorization of operators through L_{p∞} or L_{p1} and non-commutative generalizations, Math. Ann. 276 (1986), 105–136. [RY] D. Revuz, M. Yor, Continuous Martingales and Brownian Motion, 3rd ed., Springer, 1999.

## 7. Steps an auditor should attack hardest

1. Lemma 1: symmetrization and contraction (factor 2·2), and the case of a large y_j.
2. Lemma 2: the witness with shifts and the choice of the starting signs (E r(t) ≤ t); the limit of fine partitions in (W3); E W_j² = 4A_j²E n_j at the stopping time.
3. Theorem F: the order of the choices in (F2) (k_i after T^{(1)},…,T^{(i−1)}), the weights D_j, and that the ℓ²-norm in the n-th component contains only the indices j ≤ k_{n+1}.
4. Lemma 5: log-convexity and harmonic convexity of 𝓛 in (Y1); the two directions of (E1).
5. Theorem G: Step 4 (the change of scale costs O(t²)), Step 5(ii) (the corner of the resolvent for |λ| close to 1), Step 2 (the bound for f'(a)), and the hypotheses of the criterion that is quoted from the sheet.
6. Lemma 7: the sign of the drift; the function φ; M is the same for all coordinates and no bound of the row sums of P is needed. Lemma 8: K_2a_j²S_j ≤ b_j² with S built from the same b.
7. Section 4.13: hypercontractivity at the terminal usage (the law of w̄ is exactly N(0,ε)), and the estimate ζ ≤ 648ne^{−p}S_k, which replaces a union bound over m. Section 4.14: the law of Y and the conditional expectation.

## 8. Proposed text for the sheets (LaTeX)

For the sheet of N141, after item (xii) (and, shortened, for the sheet of N142):

```latex
\item[(xiii)] \emph{Random signs.} If (D) holds with the constant $c$, then
$\E\|\sum_j\varepsilon_jy_jx_j\|_{X^*}\ge\frac{c^2}{32}(\sum_jy_j^2)^{1/2}$ for all finitely supported $(y_j)$
and independent random signs $\varepsilon_j$.
\item[(xiv)] \emph{An interpolation criterion.} Let $x_1,\dots,x_m\in X^*$ satisfy Bessel's inequality and (D) with the constant $c$, and let $N$ be a
seminorm on $\R^m$ with $\|\sum_jy_jx_j\|\le N(y)\le A\|\sum_jy_jx_j\|^{1-\theta}|y|_2^\theta$ for all $y$, $0\le\theta<1$. If
$\E N(\sum_k\varepsilon_kd_k)^2\le\beta^2\,\E N(\sum_kd_k)^2$ for all martingale differences $d_k$ in $\R^m$, or if $\beta^{-2}\sum_k\E N(d_k)^2\le\E N(\sum_kd_k)^2$ for
these, then the coefficient problem for $x_1,\dots,x_m$ is solvable in $X$ with a bound that depends only on $c,A,\beta,\theta$. For infinite systems the same holds if $X$ can be approximated by
finite-dimensional spaces with these properties.
\item[(xv)] \emph{UMD spaces.} If the closed span $Z$ of the $x_j$ in $X^*$ is a UMD space with the constant $\beta$, then (D) implies largeness, with the bound $C\beta^2c^{-4}$. So N141 and N142 have positive answers for all UMD spaces $X$, for example for
$L^p$, Sobolev and Besov spaces with parameters in $(1,\infty)$ and for the Schatten classes $S_p$, $1<p<\infty$. The same is true for $X=C(T;Y)$ with a compact space $T$ and a UMD space $Y$.
\item[(xvi)] \emph{Real scalars.} Let $Z$ be isomorphic to a real subspace of the dual of a $C^*$-algebra, or let $X$ be a real Banach lattice such that $X^*$ has cotype~$2$. Then $\inf_j\|x_j\|>0$, (D) and largeness are equivalent. This applies to the space of self-adjoint
elements of any $C^*$-algebra, for example to the self-adjoint compact operators on $\ell^2$.
\item[(xvii)] \emph{All bodies.} $L(K)\le C\,d(K)^{-6}\ln(em)$ for every compact symmetric convex $K\subset B_2^m$ with $d(K)>0$, with an absolute constant $C$; and $L(K)\le C\,d(K)^{-4}\kappa(\ln(em))^{1/2}$ if
$\kappa$ is the constant of $K$-convexity of the norm.
```

Replace in the paragraph "Open": *"A natural open case is that Z has cotype 2 but is not as in (ix). … For real scalars the dual of the space of self-adjoint compact operators on ℓ² is of this type."* by: "By (xvi) this is settled for real scalars if Z embeds into the dual of a C*-algebra. By (xiv) a
counterexample to FD-Q3 needs bodies for which no norm between the dual norm and the ℓ²-norm has uniform martingale constants." On the sheet of N142 add: "The answer is yes if the closed span Z of the ψ_j in X* is reflexive: weak* limits in Z* of finite solutions lift to X."

Bibliography to be added: [Ha83], [HNVW1], [LT], [LT79], [Pi78], [Pi86] as in Section 6.
