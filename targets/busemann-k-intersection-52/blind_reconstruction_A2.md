Curated by Paata Ivanisvili

# Blind reconstruction A2: stability, dual centroid bodies, Fourier mean bodies, Radon transform (N118, part 2)

**State of this file: final version, 22 December 2026, 09:43 PT** (first version with complete proofs: 09:37 PT). The proofs were read once more line by line after the first version; no argument of Sections 2–5 changed. Statements: `blind_statements_A2.md`, md5 a0c0076662d70c52b2d5bc1f42104c48.

| statement | verdict | level | where |
|---|---|---|---|
| **Theorem 2**, both parts | **PROVED**, given (F1), (F2) | 1 | Section 2 |
| **Theorem 3** | **PROVED**, given (F1) (used for exponents in (−1,0) only) | 1 | Section 3 |
| **Corollary 4** (a), (b) | **PROVED**, given (F1), (F3) | 1 | Section 4 |
| **Corollary 5** | **PROVED**, given (F1) | 1 | Section 5 |

*Corrections to the statements:* none is needed. *Extra:* the Appendix proves (F1) itself for `n = 2, 3, 4`.

## 0. What was read, and the form of (F1) that is used
- Read: the rules, `blind_statements_A2.md`, and `paper/busemann-k-intersection-local/main.tex`. Nothing else in the target folder was opened. The statements file refers to `blind_statements_A.md` for the conventions, for Theorem 1 and for the constant `A_{n,k}`. That file is not on the list of allowed files. I asked at about 08:36 PT whether I may read it, had no answer when this version was written, and did not open it.
- So I use (F1) in the following form. It is the only form with which the constant in Corollary 5 is right (Section 5), so I take it to be Theorem 1.

**(F1).** Let `n >= 2`, `0 < k < n/2`, `P = n/(n-k)`, `Q = n/k`. For every even `f ∈ L^P(S)`: `‖T_k f‖_{L^Q(S)} <= A_{n,k} ‖f‖_{L^P(S)}`, where `A_{n,k}` is the constant that gives equality for `f = 1`. For `f ≠ 0` equality holds if and only if `f = c·f_E` almost everywhere, `c` a constant, `E` a centred ellipsoid.

- What is needed of it: Theorem 2: real functions of any sign. Theorem 3: star bodies only. Corollary 4: only the inequality, for star bodies (it extends to nonnegative functions by density). Corollary 5: complex functions; by Lemma 0 below the case of real functions is enough.
- The message with the task also names "equality cases without Lieb's theorem". There is no such statement in `blind_statements_A2.md`, so there is no verdict on it. In this report Lieb's theorem on the Hardy–Littlewood–Sobolev inequality enters only through (T3) (the inequality, not its equality cases) and through (F3) in Corollary 4(b). Theorem 3, Corollary 4(a) and the Appendix do not use it.

## 1. Conventions and tools
`S`, `dθ`, `ω = |S|`, `B` as in the statements; `κ = |B| = ω/n`. Norms on `S` are taken with respect to `dθ`. Functions on `S` are even. For `0 < k < n`: `f_{[k]}(x) = |x|^{-n+k} f(x/|x|)`, and `T_k f` is the restriction to `S` of the Fourier transform of `f_{[k]}`. For a star body `f_K = ρ_K^{n-k}`, so `(f_K)_{[k]} = F_K = ‖·‖_K^{-n+k}` and
 (1.1) `‖f_K‖_P^P = n|K|`, `‖T_k f_K‖_Q^Q = nV_k(K)`.

**(T1)** (paper, (2.1)) `T_k` is multiplication by `λ_k m_j` on spherical harmonics of degree `2j`, `λ_k = π^{n/2-k}Γ(k/2)/Γ((n-k)/2)`, `m_j = (-1)^j Π_{i<j} (2i+k)/(2i+n-k)`. So `T_k` is real, self-adjoint and injective. For `k = n/2`: `λ_k = |m_j| = 1`, and `T_{n/2}` is an isometry of the even functions in `L^2(S)`.
**(T2)** (paper, Lemma 2.1) For `0 < k < n/2`, `T_k: L^P(S) → L^Q(S)` is bounded, and the Fourier transform of `f_{[k]}` is the function `|ξ|^{-k} T_k f(ξ/|ξ|)` for `f ∈ L^P(S)`. By density `∫ (T_k f) h = ∫ f T_k h` for `f, h ∈ L^P(S)`.
**(T3)** *For `0 < k < n/2`, `T_k: L^P(S) → L^2(S)` is compact.* Proof. By the sharp Hardy–Littlewood–Sobolev inequality on the sphere (Lieb, Beckner; paper, (2.2)) `Σ_l γ_l ‖g_l‖_2^2 <= C‖g‖_P^2`, where `g_l` is the component of degree `l` and `γ_l = Π_{i<l}(i+k-σ)/(i+n-k-1+σ)`, `σ = k/n`. By Stirling's formula `m_j^2` is of the order `j^{2k-n}` and `γ_{2j}` of the order `j^{2k-2σ-n+1}`, so `m_j^2/γ_{2j} → 0`, because `σ < 1/2`. Hence `T_k` is the limit in norm of its restrictions to harmonics of degree at most `2N`, which have finite rank. ∎
**(T4)** (paper, (2.4)) For `A ∈ GL(n)` let `f^A(θ) = |Aθ|^{-n+k}f(Aθ/|Aθ|)`, so `(f^A)_{[k]} = f_{[k]}∘A`. Then `f_{MK} = (f_K)^{M^{-1}}`, and for `A ∈ SL(n)`: `‖f^A‖_P = ‖f‖_P`, `‖T_k f^A‖_Q = ‖T_k f‖_Q`. So `|K|`, `V_k(K)` and `d(K)` do not change under `SL(n)`.
**(BLL)** (Brascamp, Lieb, Luttinger, J. Funct. Anal. 17 (1974), 227–237; Lieb–Loss, *Analysis*, 2nd ed., Theorem 3.8.) For nonnegative measurable `f_1,…,f_M` on `R` whose level sets `{f_j > s}`, `s > 0`, have finite measure, and real numbers `a_{ji}`: `∫_{R^N} Π_j f_j(Σ_i a_{ji}t_i) dt <= ∫_{R^N} Π_j f_j^*(Σ_i a_{ji}t_i) dt`.

**Lemma 0.** *If (F1) holds for real functions, it holds for complex functions.*
*Proof.* Let `f_φ = Re(e^{-iφ}f)`, so `T_k f_φ = Re(e^{-iφ}T_k f)`. For `z ∈ C`, `∫_0^{2π}|Re(e^{-iφ}z)|^P dφ = c_P|z|^P`. By Minkowski's inequality in `L^{Q/P}`
 `c_P^{1/P}‖T_k f‖_Q = ‖(∫|T_k f_φ|^P dφ)^{1/P}‖_Q <= (∫‖T_k f_φ‖_Q^P dφ)^{1/P} <= A_{n,k}(∫‖f_φ‖_P^P dφ)^{1/P} = c_P^{1/P}A_{n,k}‖f‖_P`.
Let equality hold, `f ≠ 0`. If `Re f` and `Im f` are linearly dependent, then `f` is a multiple of a real function, and we are done. Otherwise `f_φ ≠ 0` for all `φ`. Equality in Minkowski's inequality with the exponent `Q/P > 1` gives `|T_k f_φ| = α(φ)β` for almost every `φ`, with one function `β` on `S`. For almost every `φ`, `f_φ = c_φ f_{E_φ}` by the case of real functions, and `T_k f_{E_φ} > 0` by (T4). So `T_k f_φ = ±α(φ)β`, and since `T_k` is injective, almost all `f_φ` are multiples of one function. This contradicts the independence. ∎

## 2. Proof of Theorem 2
Let `0 < k < n/2`. In 2.1–2.3 the constants depend only on `n`, `k` and `c_0`.

### 2.1 Determinants
**Lemma 1.** *Let `V > 0`. There is a function `δ_V(η) → 0` (`η → 0`) such that `|{(y_1,…,y_n) ∈ M^n: |det(y_1,…,y_n)| <= η}| <= δ_V(η)` for every measurable `M ⊂ R^n` with `|M| <= V`.*
*Proof.* Let `D(M)` be the left side, and `S_eM` the Steiner symmetral of `M` in the direction `e`. We may assume `e = e_1`, because a rotation changes `det` at most by its sign. Let `y_j = (t_j, y_j')`. For fixed `y_1',…,y_n'` the determinant is a linear form `Σ b_j t_j`. By (BLL), with the functions `1_{M(y_j')}` (`M(y') = {t: (t,y') ∈ M}`) and `1_{[-η,η]}(Σ b_j t_j)`, the integral over `t` does not decrease if every `M(y_j')` is replaced by the centred interval of the same length. So `D(M) <= D(S_eM)`. A suitable sequence of Steiner symmetrizations converges in measure to the centred ball `M^*` with `|M^*| = |M|`, and `|D(M)-D(M')| <= n|M△M'|max(|M|,|M'|)^{n-1}`. Hence `D(M) <= D(M^*) <= D(B_V)`, `B_V` the centred ball of volume `V`. Finally `D(B_V) → |{y ∈ B_V^n: det = 0}| = 0` as `η → 0`. ∎

### 2.2 A body with large `V_k` has a large part in one ellipsoid
**Lemma 2.** *For every `c_0 > 0` there is `c_1 > 0` such that for every origin-symmetric star body `K` with `|K| = κ` and `V_k(K) >= c_0` there is `A ∈ SL(n)` with `∫_S f_{AK} dθ >= c_1`.*

*Proof.* Let `u = T_k f_K` on `S`, and `u(y) = |y|^{-k}u(y/|y|)`, the Fourier transform of `F_K`. Let `ε = sgn u`, `ρ_M = |u|^{1/k}` on `S` and `M = {y ≠ 0: |y| < ρ_M(y/|y|)}`. This is a measurable star-shaped set, `|M| = V_k(K) ∈ [c_0, C_0]`, `C_0 = V_k(B)` by (F1). With `w = |u|^{Q-2}u = ερ_M^{n-k}` we have `∫_S uw dθ = nV_k(K) >= nc_0`.
Fix `g ∈ C_c^∞((0,∞))`, `g >= 0`, with support in `[1/2,1]` and `∫_0^∞ r^{n-k-1}g(r)dr = 1`. Let `a(x) = g(|x|/ρ_K(x/|x|)) = g(‖x‖_K)` and `b(y) = ε(y/|y|)g(|y|/ρ_M(y/|y|))` (`b = 0` on rays with `ρ_M = 0`). These are bounded functions that vanish outside `K` and `M`. For `t > 0` let
 `I(t) = ∫∫ a(x)b(y)e^{-2πit x·y}dx dy = ∫ â(ty)b(y)dy`.

*Step 1:* `∫_S uw dθ = ∫_0^∞ t^{k-1}I(t)dt`. We have `|I(t)| <= ‖a‖_1‖b‖_1 <= C|K||M|` and, by Plancherel, `|I(t)| <= t^{-n/2}‖a‖_2‖b‖_2 <= Ct^{-n/2}(|K||M|)^{1/2}`. As `0 < k < n/2`, the integral converges absolutely.
For `x ≠ 0` the substitution `r = ‖x‖_K/t` gives `∫_0^∞ t^{-n+k-1}a(x/t)dt = F_K(x)`. Let `F_τ(x) = ∫_τ^{1/τ}t^{-n+k-1}a(x/t)dt`, `0 < τ < 1`. Then `0 <= F_τ <= F_K`, `F_τ → F_K` pointwise, and the Fourier transform of `F_τ` is `u_τ(y) = ∫_τ^{1/τ}t^{k-1}â(ty)dt`. Since `F_K1_K ∈ L^1` and `F_K1_{R^n∖K} ∈ L^2` (`2(n-k) > n`), `F_τ → F_K` in `L^1+L^2` by dominated convergence, so `u_τ → u` in `L^∞+L^2`. As `b ∈ L^1∩L^2`, `∫_τ^{1/τ}t^{k-1}I(t)dt = ∫u_τ b dy → ∫ub dy`. In polar coordinates
 `∫ub dy = ∫_S u(ω)ε(ω)∫_0^∞ s^{n-k-1}g(s/ρ_M(ω))ds dω = ∫_S uερ_M^{n-k}dω = ∫_S uw dω`.

*Step 2:* `|I(t)| <= C∫_K∫_M (1+t|x·y|)^{-1}dy dx`. In polar coordinates `I(t) = ∫_S∫_S ε(ω)ρ_K(θ)^nρ_M(ω)^nΦ(tρ_K(θ)ρ_M(ω)θ·ω)dθdω` with
 `Φ(z) = ∫∫g(r)g(s)r^{n-1}s^{n-1}e^{-2πirsz}dr ds`.
The integral over `r` is the Fourier transform of a function in `C_c^∞(R)` at the point `sz`, and `s >= 1/2`, so `|Φ(z)| <= C(1+|z|)^{-1}`. If `r <= ρ_K(θ)` and `s <= ρ_M(ω)`, then `|rθ·sω| <= ρ_K(θ)ρ_M(ω)|θ·ω|`, and `ρ^n = n∫_0^ρ r^{n-1}dr`. This gives the claim. (Here it is used that `K` and `M` are star-shaped: the smooth profile in the radial direction turns the oscillating kernel into a decreasing function of `|x·y|`.)

*Step 3.* By the two bounds in Step 1 we can choose `τ ∈ (0,1)` such that `∫_0^τ+∫_{1/τ}^∞ t^{k-1}|I|dt <= nc_0/2`. Then Step 2 gives `∫_K∫_M(1+τ|x·y|)^{-1}dy dx >= c_2`. Choose `T` with `κC_0/(1+τT) <= c_2/2`. Then `|{(x,y) ∈ K×M: |x·y| <= T}| >= c_2/2`.

*Step 4.* Let `h(x) = |{y ∈ M: |x·y| <= T}|` and `Π(y_1,…,y_n) = {x: |x·y_j| <= T, 1 <= j <= n}`. By Hölder's inequality
 `∫_{M^n}|K∩Π(y_1,…,y_n)|dy_1…dy_n = ∫_K h^n dx >= κ^{1-n}(c_2/2)^n =: 2c_3`.
By Lemma 1 there is `η > 0` such that the `n`-tuples with `|det(y_1,…,y_n)| <= η` contribute at most `κδ_{C_0}(η) <= c_3`. So there are `y_1,…,y_n ∈ M` with `|det(y_1,…,y_n)| > η` and `|K∩Π(y_1,…,y_n)| >= c_3C_0^{-n} =: c_4`. Let `Y` be the matrix with the columns `y_j`. Then `Π ⊂ E = {x: |Y^Tx| <= √n T}`, a centred ellipsoid with `|E| <= κ(√n T)^n/η =: κR^n`. Let `A ∈ SL(n)` map `E` to a centred ball; its radius is at most `R`. Then
 `∫_S f_{AK}dθ = ∫_S ρ_{AK}^{n-k}dθ = (n-k)∫_{AK}|x|^{-k}dx >= (n-k)R^{-k}|AK∩AE| >= (n-k)R^{-k}c_4 =: c_1`. ∎

### 2.3 Compactness
**Proposition 3.** *Let `K_i` be origin-symmetric star bodies with `|K_i| = κ` and `V_k(K_i) → V_k(B)`. Then `d(K_i) → 0`.*

*Proof.* It is enough to find a subsequence with this property. Put `A = A_{n,k}`, `R(f) = ‖T_k f‖_Q/‖f‖_P`. By Lemma 2 with `c_0 = ½V_k(B)`, for large `i`, and (T4) we may assume `∫_S f_{K_i}dθ >= c_1 > 0`. Let `g_i = f_{K_i}` and `N = ‖g_i‖_P = (nκ)^{1/P}`; then `R(g_i) → A`. For a subsequence `g_i → g` weakly in `L^P(S)`; `g >= 0`, and `∫g dθ >= c_1`, so `g ≠ 0`. Let `u_i = T_k g_i`, `u = T_k g ≠ 0`. By (T3), `u_i → u` in `L^2(S)`, and for a subsequence almost everywhere. Moreover `‖u_i‖_Q → AN`.

*Step 1 (a better sequence).* Let `h_i = |u_i|^{Q-2}u_i`, `h = |u|^{Q-2}u ≠ 0`. As `(Q-1)P = Q`, `‖h_i‖_P = ‖u_i‖_Q^{Q-1} → (AN)^{Q-1}`. By (T2) and Hölder's inequality
 (2.1) `‖u_i‖_Q^Q = ∫(T_k g_i)h_i = ∫g_iT_k h_i <= ‖g_i‖_P‖T_k h_i‖_Q`, *hence* `R(h_i) >= R(g_i) → A`.
Now `h_i → h` almost everywhere, and `h_i` is bounded in `L^P`; so `h_i → h` weakly in `L^P`, and by (T3) `T_k h_i → T_k h` almost everywhere for a subsequence. By the lemma of Brezis and Lieb (Proc. Amer. Math. Soc. 88 (1983), 486–490), in `L^P` and in `L^Q`,
 `‖h_i‖_P^P = ‖h‖_P^P+‖h_i-h‖_P^P+o(1)`, `‖T_k h_i‖_Q^Q = ‖T_k h‖_Q^Q+‖T_k(h_i-h)‖_Q^Q+o(1)`.
Let `t = lim ‖h‖_P^P/‖h_i‖_P^P ∈ (0,1]`. By (F1) for `h` and `h_i-h`, division by `A^Q‖h_i‖_P^Q` gives in the limit `1 <= t^{Q/P}+(1-t)^{Q/P}`. Since `Q/P > 1` and `t > 0`, `t = 1`. So `h_i → h` in `L^P`, and `‖T_k h‖_Q = A‖h‖_P`.

*Step 2 (back to `g_i`).* Let `χ = T_k h`. Then `T_k h_i → χ` in `L^Q`, `‖χ‖_Q = A‖h‖_P = A(AN)^{Q-1}`, and by (2.1) `∫g_iχ → (AN)^Q = N‖χ‖_Q`. Let `ψ ∈ L^P` be the function with `‖ψ‖_P = N`, `∫ψχ = N‖χ‖_Q`. Then `∫½(g_i+ψ)χ → N‖χ‖_Q`, so `liminf‖½(g_i+ψ)‖_P >= N`, and by the uniform convexity of `L^P` `g_i → ψ` in `L^P`. So `ψ = g`, `‖g‖_P = N`, `R(g) = A`.

*Step 3.* By (F1) `g = cf_E`; as `g >= 0`, `c > 0`, and `g = f_{E'}` with a centred ellipsoid `E'`. By `|x^P-y^P| <= P|x-y|(x+y)^{P-1}` for `x,y >= 0` and Hölder's inequality
 `n|K_i△E'| = ∫_S|ρ_{K_i}^n-ρ_{E'}^n|dθ = ∫_S|g_i^P-g^P|dθ <= P‖g_i-g‖_P‖g_i+g‖_P^{P-1} → 0`. So `d(K_i) → 0`. ∎

### 2.4 Conclusion
*First part.* `V_k(K)/V_k(B_K)` and `d(K)` do not change under dilations, so let `|K| = κ`. Let `δ_0, c_0` be as in (F2). By Proposition 3 and (F1) there is `η ∈ (0,1)` with `V_k(K) <= (1-η)V_k(B_K)` whenever `d(K) > δ_0`. Always `d(K) <= lim_{ε→0}|K△εB|/|K| = 1`. So the inequality holds with `c = min(c_0, log(1/(1-η)))`.

*Second part.* Let `n/2 < k <= n-1` be an integer, let `L = I_kK` exist, and `m = n-k ∈ [1,n/2)`. By definition `|L∩H|_k = |K∩H^⊥|_{n-k}` for all `k`-dimensional subspaces `H`. With `H = H'^⊥` this says `|K∩H'|_m = |L∩H'^⊥|_{n-m}` for all `m`-dimensional `H'`. So `I_mL` exists and is `K`. The first part for `L` and `m` gives `|K| = |I_mL| <= e^{-c d(L)^2}|I_mB_L|`.
Let `κ_j` be the volume of the unit ball of `R^j`, and `r_K, r_L` the radii of `B_K, B_L`. The radius `R_1` of `I_mB_L` satisfies `κ_mR_1^m = κ_{n-m}r_L^{n-m}`, and the radius `R_2` of `I_kB_K` satisfies `κ_kR_2^k = κ_{n-k}r_K^{n-k}`. Hence
 `κ_kR_2^k = κ_m r_K^m <= e^{-c(m/n)d(L)^2}κ_mR_1^m = e^{-c(m/n)d(L)^2}κ_k r_L^k`,
and `|I_kK|/|I_kB_K| = (r_L/R_2)^n >= e^{c(m/k)d(L)^2}`. ∎

## 3. Proof of Theorem 3
Let `X, X_0, X_1, X_2, …` be independent and uniformly distributed on `K`. For `y ∈ R^n` let `N_p(y) = (E|X·y|^p)^{1/p}` (`p ≠ 0`), `N_0(y) = exp(E log|X·y|)`. These functions are homogeneous of degree one, and they are finite and positive for `y ≠ 0`, because the density of `X·y` is bounded with bounded support. As `ρ_{Γ_pK} = 1/N_p` on `S`,
 (3.1) `n|Γ_pK| = ∫_S N_p(θ)^{-n}dθ`.
`Γ_p(λK) = λ^{-1}Γ_pK`, so `|K||Γ_pK|` does not change under dilations, and `|B_K||Γ_pB_K| = |B||Γ_pB|`. So we have to show: `|Γ_pK| <= |Γ_pB_K|`, with equality only for centred ellipsoids. For centred ellipsoids there is equality, since `Γ_p(AK) = A^{-T}Γ_pK` for `A ∈ SL(n)`.

### 3.1 The case −1 < p < 0
Let `k = -p ∈ (0,1)`; then `k < n/2`. For even continuous `f` on `S`
 (3.2) `T_k f(ξ) = C_k∫_S f(θ)|θ·ξ|^{-k}dθ`, `C_k = (2π)^{-k}Γ(k)cos(πk/2) > 0`.
Indeed, for `ψ ∈ S(R^n)` we have `∫f_{[k]}ψ̂ dx = ½∫_S f(θ)∫_R |r|^{k-1}ψ̂(rθ)dr dθ`, the function `r ↦ ψ̂(rθ)` is the Fourier transform of `s ↦ ∫_{x·θ=s}ψ`, and the Fourier transform of `|r|^{k-1}` on `R` is `2C_k|s|^{-k}`.

*Symmetric K.* By (3.2), `∫_K|x·θ|^{-k}dx = (n-k)^{-1}∫_Sρ_K(ω)^{n-k}|ω·θ|^{-k}dω = T_kf_K(θ)/((n-k)C_k)`. So (3.1) and (1.1) give `|Γ_pK| = c|K|^{-n/k}V_k(K)`, where `c` depends only on `n, k`. Hence `|Γ_pK|/|Γ_pB_K| = V_k(K)/V_k(B_K)`, and the claim is (F1).

*General K.* Let `K'` be the origin-symmetric star body with `ρ_{K'}(θ)^{n-k} = ½(ρ_K(θ)^{n-k}+ρ_K(-θ)^{n-k})`. Then `∫_{K'}|x·θ|^{-k}dx = ∫_K|x·θ|^{-k}dx =: J(θ)` for all `θ`. As `t ↦ t^{n/(n-k)}` is strictly convex, `|K'| <= |K|`, with equality only if `ρ_K` is even. By (3.1), `|K||Γ_pK| = (1/n)|K|^{1-n/k}∫_SJ^{n/k}dθ`, and `1-n/k < 0`. So `|K||Γ_pK| <= |K'||Γ_pK'| <= |B||Γ_pB|`, with equality only if `K = K'` is a centred ellipsoid. ∎

### 3.2 A random determinant
In 3.2–3.4 `K` need not be symmetric. For a finite or infinite sequence `w = (w_1,w_2,…)` of positive numbers with `Σw_i < ∞` let
 `Σ_w = Σ_i w_iX_iX_i^T`, `Δ_K(w) = E[(det Σ_w)^{-1/2}]`.
**Lemma 4.** *Let `w` have at least `n+1` terms.*
(a) `Δ_K(w) < ∞`. (b) `Δ_K(w) <= Δ_{B_K}(w)`. (c) *Let `m >= n+1`, `v ∈ (0,∞)^m`, and let `w^{(j)}` consist of `v_1^{(j)},…,v_m^{(j)}` and further terms `z_1^{(j)},z_2^{(j)},…`. If `v^{(j)} → v` and `Σ_iz_i^{(j)} → 0`, then `Δ_K(w^{(j)}) → Δ_K(v)`.*

*Proof.* (a) `det` is monotone on positive semidefinite matrices, so `det Σ_w >= min_{i<=n+1}w_i^n · det(Σ_{i<=n+1}X_iX_i^T)`. The density of `X_i` is at most a constant times the Gaussian density `π^{-n/2}e^{-|x|^2}`, because `K` is bounded. For independent Gaussian vectors the determinant of `Σ_{i<=n+1}X_iX_i^T` is distributed like `2^{-n}` times a product of independent `χ^2` variables with `2,3,…,n+1` degrees of freedom, and `E(χ_ν^2)^{-1/2} < ∞` for `ν >= 2`.
(c) `det Σ_{w^{(j)}} >= c·det(Σ_{i<=m}X_iX_i^T)` with `c > 0` independent of `j`, and `Σ_{w^{(j)}} → Σ_v` almost surely, as `K` is bounded. Use (a) and dominated convergence.
(b) If `w` is infinite, let `w^{(N)} = (w_1,…,w_N)`. Then `det Σ_{w^{(N)}}` increases to `det Σ_w`, and `Δ_K(w^{(N)}) → Δ_K(w)` by (a) and dominated convergence. So let `w` have `N` terms, `n+1 <= N < ∞`. We have to compare the integrals
 `I(K) = ∫_{K^N}D(x_1,…,x_N)^{-1/2}dx_1…dx_N`, `D = det(Σ_{i<=N}w_ix_ix_i^T)`.
*Steiner symmetrization does not decrease `I`.* `D` is invariant under rotations, so let the direction be `e_1`, and `x_i = (t_i,x_i')`. By the Cauchy–Binet formula `D = Σ_{|J|=n}(Π_{i∈J}w_i)det(x_i)_{i∈J}^2`. For fixed `x_1',…,x_N'` every determinant is a linear form in `t = (t_1,…,t_N)`. So `D` is a nonnegative quadratic form in `t`, and for `s > 0` the set `{t: D^{-1/2} >= s}` is closed, convex and symmetric about `0`. It is the intersection of countably many slabs `{|b_j·t| <= c_j}`. By (BLL), applied to finitely many slabs, and passage to the limit, the measure of its intersection with `Π_iK(x_i')`, `K(x') = {t: (t,x') ∈ K}`, does not decrease if every `K(x_i')` is replaced by the centred interval of the same length. Integrate over `s` and over `x_1',…,x_N'`.
*Convergence.* Let `K ⊂ R_0B`. There are Steiner symmetrizations that transform `K` successively into sets `K_j` with `|K_j△B_K| → 0`; all `K_j` lie in `R_0B`. By (a), `D^{-1/2}` is integrable on `(R_0B)^N`. So `I(K_j) → I(B_K)` along a subsequence, by dominated convergence, and `I(K) <= I(B_K)`. ∎

### 3.3 Three formulas
**Lemma 5.** (i) *Let `0 < p < 2`, let `a_p > 0` be the constant with `|s|^p = a_p∫_0^∞(1-e^{-ws^2})w^{-1-p/2}dw`, and let `w` be the points of a Poisson process on `(0,∞)` with intensity `a_pw^{-1-p/2}dw`. Then* `(Γ(n/p)/p)∫_SN_p^{-n}dθ = π^{n/2}E_wΔ_K(w)`.
(ii) *Let `w` be the points of a Poisson process on `(0,1)` with intensity `(n/2)dw/w`, and `(1,w)` the sequence with one more term `1`. Then* `e^{-nγ/2}∫_SN_0^{-n}dθ = nπ^{n/2}E_wΔ_K(1,w)`, *`γ` Euler's constant.*
(iii) *Let `m >= n+1` be an integer and `q = -n/m ∈ (-1,0)`. Then* `∫_SN_q^{-n}dθ = c∫_{σ}Δ_K(v)Π_{i<=m}v_i^{n/(2m)-1}dv`, *where `σ = {v ∈ (0,∞)^m: Σv_i = 1}` and `c > 0` depends only on `n, m`.*

*Proof.* For a Poisson process with intensity measure `μ` and independent marks `X_i`, `E exp(-Σ_iw_i(X_i·y)^2) = exp(-∫E[1-e^{-w(X·y)^2}]dμ(w))`. The integral over `y ∈ R^n` of `exp(-Σw_i(X_i·y)^2) = exp(-y^TΣ_wy)` is `π^{n/2}(det Σ_w)^{-1/2}`.
(i) Here `Σw_i < ∞` almost surely, since `∫min(1,w)w^{-1-p/2}dw < ∞`, and there are infinitely many points. So `π^{n/2}E_wΔ_K(w) = ∫exp(-E|X·y|^p)dy = ∫_S∫_0^∞r^{n-1}e^{-r^pN_p(θ)^p}dr dθ = (Γ(n/p)/p)∫_SN_p^{-n}dθ`.
(ii) Let `ℓ(z) = ∫_0^1(1-e^{-vz})dv/v = ∫_0^z(1-e^{-t})dt/t`. Then `zℓ'(z) = 1-e^{-z}`, and `ℓ(z)-log z` decreases to `γ` as `z → ∞`. Let `Ξ(y) = E exp(-Σw_i(X_i·y)^2) = exp(-(n/2)Eℓ((X·y)^2))`. For `y ≠ 0` and `r > 0`
 `d/dr[r^nΞ(ry)] = nr^{n-1}Ξ(ry)(1-E[1-e^{-r^2(X·y)^2}]) = nr^{n-1}Ξ(ry)E[e^{-(X_0·ry)^2}]`.
As `r → 0`, `r^nΞ(ry) → 0`. As `r → ∞`, `r^nΞ(ry) = exp(-(n/2)E[ℓ(r^2(X·y)^2)-log r^2]) → e^{-nγ/2}N_0(y)^{-n}` by monotone convergence. Integrate over `r ∈ (0,∞)` and `y = θ ∈ S`: `e^{-nγ/2}∫_SN_0^{-n}dθ = n∫_{R^n}E[e^{-(X_0·y)^2}]Ξ(y)dy = nπ^{n/2}E[det(X_0X_0^T+Σw_iX_iX_i^T)^{-1/2}]`.
(iii) Let `k = n/m`. Then `N_q^{-n} = (E|X·θ|^{-k})^m = E Π_{i<=m}|X_i·θ|^{-k}`, and `|s|^{-k} = Γ(k/2)^{-1}∫_0^∞w^{k/2-1}e^{-ws^2}dw`. So `∫_SN_q^{-n}dθ = c'E∫_S∫_{(0,∞)^m}Πw_i^{k/2-1}exp(-θ^TΣ_wθ)dw dθ`. Put `w = λv`, `v ∈ σ`, `λ > 0`: `Πw_i^{k/2-1}dw = λ^{n/2-1}dλ Πv_i^{k/2-1}dv`, the integral over `λ` is `Γ(n/2)(θ^TΣ_vθ)^{-n/2}`, and `∫_S(θ^TΣ_vθ)^{-n/2}dθ = ω(det Σ_v)^{-1/2}`. ∎

### 3.4 The case 0 <= p < 2
*Inequality.* By Lemma 5 (i), (ii) and Lemma 4(b), `∫_SN_p^{-n}dθ` is at most the value for `B_K`. By (3.1) this is `|Γ_pK| <= |Γ_pB_K|`.

*Equality.* Let `|Γ_pK| = |Γ_pB_K|`. This number is finite, so by Lemma 4(b) and Lemma 5, `Δ_K(w) = Δ_{B_K}(w)` for almost every realization `w` of the process if `p > 0`, and `Δ_K(1,w) = Δ_{B_K}(1,w)` for almost every `w` if `p = 0`. We claim that
 (3.3) `Δ_K(v) = Δ_{B_K}(v)` *for every `m >= n+1` and every `v ∈ (0,∞)^m` with distinct coordinates.*
Let `p > 0`, `ε > 0` small and `0 < δ < min v_i-ε`. The restrictions of the process to `(δ,∞)` and to `(0,δ]` are independent. With positive probability there are exactly `m` points in `(δ,∞)`, one in each interval `(v_i-ε,v_i+ε)`. If `δ` is small, the sum of the points in `(0,δ]` has expectation less than `ε/2`, so it is less than `ε` with positive probability. So there are realizations `w^{(j)}` with `Δ_K(w^{(j)}) = Δ_{B_K}(w^{(j)})` that converge to `v` as in Lemma 4(c), and (3.3) follows. For `p = 0` the same argument gives (3.3) if the largest coordinate of `v` is `1`; since `Δ_K(λv) = λ^{-n/2}Δ_K(v)`, it holds for all `v`.
By (3.3) and Lemma 5(iii) with `m = n+1`, `|Γ_qK| = |Γ_qB_K|` for `q = -n/(n+1) ∈ (-1,0)`. By 3.1, `K` is a centred ellipsoid. ∎

*Remark.* For `0 <= p < 2` the inequality is proved for all bounded measurable sets `K`, without (F1). (F1) is used in the equality case only through the exponent `q = -n/(n+1)`, that is `k = n/(n+1) < 1`.

## 4. Proof of Corollary 4
Let `0 < p <= n/2`, `P = n/(n-p)`, `Q = n/p`, `s = 2n/(2n-p) ∈ (1,4/3]`. For `p = n/2` we have `P = Q = 2`, and `T_{n/2}` is an isometry by (T1). So in all cases
 (4.1) `‖T_pH‖_Q <= A_{n,p}‖H‖_P` *for even `H ∈ L^P(S)`, `H >= 0`, with equality if `H` is constant* (`A_{n,n/2} = 1`).
For `p < n/2` this is the inequality in (F1); it is needed only for star bodies, since the functions `ρ_K^{n-p}` are dense in the cone of nonnegative even functions of `L^P(S)`.

### 4.1 The two mean bodies of a function
For `χ ∈ L^s(R^n)`, real, let `χ̃(x) = χ(-x)`, `g_χ = χ*χ̃`, that is `g_χ(z) = ∫χ(x)χ(x+z)dx`, and for `θ ∈ S`
 `H_χ(θ) = ∫_0^∞t^{n-p-1}g_χ(tθ)dt`, `Φ_χ(θ) = ∫_0^∞r^{p-1}|χ̂(rθ)|^2dr`.
**Lemma 6.** *`H_χ ∈ L^P(S)`, `‖H_χ‖_P <= C‖χ‖_s^2`, and `Φ_χ = T_pH_χ` almost everywhere on `S`.*
*Proof.* *Bounds.* For `χ, η ∈ L^s` let `H_{χ,η}(θ) = ∫_0^∞t^{n-p-1}(χ*η̃)(tθ)dt`. For `q ∈ L^{n/p}(S)`, `q >= 0`,
 `∫_S H_{|χ|,|η|}q dθ = ∫∫|χ(x)||η(y)||x-y|^{-p}q((x-y)/|x-y|)dx dy <= C‖χ‖_s‖η‖_s‖q‖_{L^{n/p}(S)}`,
by the weak Young inequality, because `|z|^{-p}q(z/|z|)` belongs to `L^{n/p,∞}(R^n)` and `2/s+p/n = 2`. So `‖H_{χ,η}‖_P <= ‖H_{|χ|,|η|}‖_P <= C‖χ‖_s‖η‖_s`.
*Schwartz functions.* Let `χ ∈ S(R^n)`. Then `g_χ ∈ S(R^n)` and `ĝ_χ = |χ̂|^2`. The function `G(x) = ∫_0^∞t^{n-p-1}g_χ(tx)dt` is homogeneous of degree `-(n-p)` and equals `(H_χ)_{[p]}`. For `ψ ∈ S(R^n)`, by Fubini's theorem and Parseval's formula,
 `∫Gψ̂ dx = ∫_0^∞t^{n-p-1}∫t^{-n}|χ̂(ξ/t)|^2ψ(ξ)dξ dt = ∫ψ(ξ)∫_0^∞r^{p-1}|χ̂(rξ)|^2dr dξ`.
So the Fourier transform of `G` is the homogeneous extension of `Φ_χ`, that is `T_pH_χ = Φ_χ`.
*The general case.* Let `χ_j ∈ S(R^n)`, `χ_j → χ` in `L^s`. By the bilinear bound `H_{χ_j} → H_χ` in `L^P(S)`, so `Φ_{χ_j} = T_pH_{χ_j} → T_pH_χ` in `L^Q(S)`. By the Hausdorff–Young inequality `χ̂_j → χ̂` in `L^{s'}(R^n)`; so for a subsequence `χ̂_j(rθ) → χ̂(rθ)` for almost all `r`, for almost every `θ`. By Fatou's lemma, for every `η ∈ L^s` and `η_j ∈ S(R^n)` with `η_j → η`, `‖Φ_η‖_Q <= liminf‖Φ_{η_j}‖_Q <= C‖η‖_s^2`. Now `Φ_η(θ)^{1/2}` is the norm of `r ↦ η̂(rθ)` in `L^2(r^{p-1}dr)`. Hence `|Φ_χ^{1/2}-Φ_{χ_j}^{1/2}| <= Φ_{χ-χ_j}^{1/2}`, and `‖Φ_{χ-χ_j}‖_Q <= C‖χ-χ_j‖_s^2 → 0`. So `Φ_{χ_j} → Φ_χ` almost everywhere for a subsequence, and `Φ_χ = T_pH_χ`. ∎

The two sides of (a) and (b) are therefore `‖T_pH_χ‖_Q^Q` and `‖T_pH_χ‖_Q`.

### 4.2 Part (a)
Let `χ = 1_E` and `χ_* = 1_{E^*}`, `E^*` centred at `0` (the left side does not change under translations of `E`). `H_{E^*} := H_{χ_*}` is a constant `h_*`.
**Lemma 7** (the argument of Haddad and Ludwig for sets). *`‖H_{1_E}‖_P <= ‖H_{E^*}‖_P`, with equality only if `E` is an ellipsoid up to a null set.*
*Proof.* Let `L` be the star-shaped set with `ρ_L^{n-p} = H_{1_E}` on `S`; `0 < |L| < ∞` by Lemma 6. Let `L^*` be the centred ball with `|L^*| = |L|` and `r_*` its radius. In polar coordinates
 `∫_E∫_E‖x-y‖_L^{-p}dx dy = ∫g_χ(z)‖z‖_L^{-p}dz = ∫_Sρ_L^pH_{1_E}dθ = ∫_Sρ_L^n dθ = n|L| = ωr_*^n`.
The sets `{‖z‖_L^{-p} > τ}` are the dilates `τ^{-1/p}L`. By the Riesz rearrangement inequality for every `τ`
 `ωr_*^n = ∫_0^∞∫_E∫_E1_{τ^{-1/p}L}(x-y)dx dy dτ <= ∫_0^∞∫_{E^*}∫_{E^*}1_{τ^{-1/p}L^*}(x-y)dx dy dτ = r_*^p∫_{E^*}∫_{E^*}|x-y|^{-p}dx dy = r_*^pωh_*`.
So `r_*^{n-p} <= h_*`, and `‖H_{1_E}‖_P = (n|L|)^{1/P} = ω^{1/P}r_*^{n-p} <= ω^{1/P}h_* = ‖H_{E^*}‖_P`.
If there is equality, then Riesz's inequality is an equality for almost every `τ > 0`. For `τ` in a nonempty open interval the radii of `E^*`, `E^*` and `τ^{-1/p}L^*` satisfy the strict triangle inequalities. By Burchard's theorem on the cases of equality for characteristic functions (Ann. of Math. 143 (1996), 499–527; Theorem 1 of the preprint version) `E` is an ellipsoid up to a null set. ∎

By Lemma 6, (4.1) and Lemma 7
 `∫_SΦ_{1_E}^{n/p}dθ = ‖T_pH_{1_E}‖_Q^Q <= A_{n,p}^Q‖H_{1_E}‖_P^Q <= A_{n,p}^Q‖H_{E^*}‖_P^Q = ‖T_pH_{E^*}‖_Q^Q = ∫_SΦ_{1_{E^*}}^{n/p}dθ`.
This is (a). Equality implies equality in Lemma 7, so `E` is an ellipsoid. Conversely let `E = x_0+ME^*` with `|det M| = 1`. Then `|1̂_E(ξ)| = |1̂_{E^*}(M^Tξ)|`, so `Φ_{1_E}(θ) = Φ(M^Tθ)`, where `Φ` is the homogeneous extension of `Φ_{1_{E^*}}` of degree `-p`. The function `Φ^{n/p}` has degree `-n`, and its integral over `S` does not change under composition with `M^T`. So there is equality. ∎

### 4.3 Part (b)
(F3) with `α = n-p` says: for `0 <= χ ∈ L^s(R^n)`, `‖H_χ‖_P <= γ‖χ‖_s^2` with a constant `γ` depending on `n, p`, and for `χ ≠ 0` equality holds if and only if `χ = aχ_0∘φ`, `a > 0`, `φ` an invertible affine map. (I compared this with the text of Theorem 1 in version 3 of arXiv:2212.12194; there `2n/(n+α) = s` and `(1+|·|^2)^{-(n+α)/2} = χ_0`.) So by Lemma 6 and (4.1)
 `‖Φ_χ‖_Q = ‖T_pH_χ‖_Q <= A_{n,p}‖H_χ‖_P <= A_{n,p}γ‖χ‖_s^2`.
For `χ = χ_0`, `H_{χ_0}` is constant, and both inequalities are equalities. So `D_{n,p} = A_{n,p}γ`. If there is equality for `χ ≠ 0`, then there is equality in (F3), and `χ = aχ_0∘φ`. Conversely, let `χ = aχ_0∘φ`, `φ(x) = Mx+x_0`. Then `|χ̂(ξ)| = a|det M|^{-1}|χ̂_0(M^{-T}ξ)|`, so `‖Φ_χ‖_Q = a^2|det M|^{-2}|det M|^{1/Q}‖Φ_{χ_0}‖_Q`, `‖χ‖_s^2 = a^2|det M|^{-2/s}‖χ_0‖_s^2`, and `-2+1/Q = -2+p/n = -2/s`. So there is equality. ∎

## 5. Proof of Corollary 5
Let `n = d+1 >= 2`; then `0 < k < n/2`, and `P = n/(n-k)`, `Q = n/k` are the exponents of (F1). Points of `R^n` are written `x = (x_0,x')`, `x_0 ∈ R`, `x' ∈ R^d`.

**Lemma 8.** *Let `h >= 0` be measurable on `R^n∖{0}`, even and homogeneous of degree `-n`. Then `∫_S h dθ = 2∫_{R^d}h(1,y)dy = ∫_{S^{d-1}}∫_R h(s,ω)ds dω`.*
*Proof.* Let `N(x)` be `|x_0|` or `|x'|`. In polar coordinates `∫_{1<N(x)<e}h dx = ∫_Sh(θ)∫_{1/N(θ)}^{e/N(θ)}dr/r dθ = ∫_Sh dθ`. For `N = |x_0|` put `x = (t,ty)`, `dx = |t|^ddt dy`, `h(x) = |t|^{-n}h(1,y)`: the left side is `2∫h(1,y)dy`. For `N = |x'|` put `x = (rs,rω)`, `r > 0`, `dx = r^ddr ds dω`, `h(x) = r^{-n}h(s,ω)`: the left side is `∫∫h(s,ω)ds dω`. ∎

**The transformation.** For a function `g` on `R^d` let `f(θ) = |θ_0|^{-n+k}g(θ'/θ_0)`, `θ ∈ S`, `θ_0 ≠ 0`. This is an even function, `f_{[k]}(x) = |x_0|^{-n+k}g(x'/x_0)`, and `|f_{[k]}|^P` has the degree `-n`. By Lemma 8
 (5.1) `‖f‖_{L^P(S)} = 2^{1/P}‖g‖_{L^P(R^d)}`.
So `g ↦ f` maps `L^P(R^d)` onto the even functions in `L^P(S)`.

**The Fourier transform.** Let `g ∈ S(R^d)`. Then `f` vanishes to infinite order at `θ_0 = 0`, so `f ∈ C^∞(S)`, and the Fourier transform `u` of `f_{[k]}` is continuous on `R^n∖{0}`. We claim that for `ξ' ≠ 0`
 (5.2) `u(ξ_0,ξ') = ∫_R|t|^{k-1}ĝ(tξ')e^{-2πitξ_0}dt`.
Let `ψ ∈ S(R^n)` vanish for `|ξ'| < δ`. With `x' = x_0y`
 `∫uψ dξ = ∫f_{[k]}ψ̂ dx = ∫_R|x_0|^{k-1}∫_{R^d}g(y)ψ̂(x_0,x_0y)dy dx_0 = ∫_R|t|^{k-1}∫ψ(ξ)e^{-2πitξ_0}ĝ(tξ')dξ dt`.
Since `k > 0` and `ĝ(tξ')` decays rapidly in `t`, uniformly for `|ξ'| >= δ`, we may exchange the integrals, and (5.2) follows. For `ξ' = ω ∈ S^{d-1}` it says `R_kg(ω,s) = (2π)^{k-1}u(-s,ω)`. The function `|u|^Q` is even and has the degree `-kQ = -n`, so by Lemma 8
 (5.3) `‖R_kg‖_{L^Q(S^{d-1}×R)} = (2π)^{k-1}‖T_kf‖_{L^Q(S)}`.

**Conclusion.** By (5.1), (5.3) and (F1), for `g ∈ S(R^d)`
 `‖R_kg‖_Q = (2π)^{k-1}‖T_kf‖_Q <= (2π)^{k-1}A_{n,k}‖f‖_P = (2π)^{k-1}2^{1/P}A_{d+1,k}‖g‖_P`.
`S(R^d)` is dense in `L^P(R^d)`, so `R_k` extends to `L^P(R^d)`, and by (T2), (5.1) the formula (5.3) holds for all `g ∈ L^P(R^d)`. For `g ≠ 0` equality in the corollary is equality in (F1) for `f`, that is `f = c f_E` almost everywhere with a centred ellipsoid `E = {⟨Mx,x⟩ <= 1}`. This means `f_{[k]}(x) = c⟨Mx,x⟩^{-(n-k)/2}`, or `g(y) = f_{[k]}(1,y) = c⟨M(1,y),(1,y)⟩^{-(d+1-k)/2}` for almost every `y`. ∎

*Remark (the form of (F1)).* The computation shows that the constant in Corollary 5 is right if and only if `A_{n,k}` is the norm of `T_k: L^P(S) → L^Q(S)` on even functions, both norms with respect to the surface measure `dθ`. This is the form of (F1) in Section 0. *Test:* `d = 2`, `k = 1`, `g(y) = (1+|y|^2)^{-1}`: `R_1g(ω,s) = π(1+s^2)^{-1/2}`, the left side is `(4π^4)^{1/3}`; `A_{3,1} = π(4π)^{-1/3}`, `‖g‖_{3/2} = (2π)^{2/3}`, and the right side is `2^{2/3}π(4π)^{-1/3}(2π)^{2/3} = (4π^4)^{1/3}`.

## 6. Tests (evidence only; programs in `code_blind_A2/`)
1. *Corollary 5, `d = 1`.* Here `R_kg(±1,·)` is a constant multiple of `|·|^{-k}*g` (up to the reflection `s → -s`), and the corollary is the sharp Hardy–Littlewood–Sobolev inequality on the line. Its constant agrees with Lieb's constant `π^{k-1/2}Γ((1-k)/2)/Γ(1-k/2)`, by an exact computation and numerically (`check_cor45.py`, (1)). So the form of (F1) in Section 0 is right for `n = 2`.
2. *Corollary 5, `d = 2`, `k = 1`:* equality for `(1+|y|^2)^{-1}` (Section 5, Remark), `1.5365 < 1.6370` for a Gaussian.
3. *Lemma 6* for Gaussians, `(n,p) = (2,0.7), (5,2), (6,3)`: `Φ_χ = T_pH_χ` to 12 digits.
4. *Corollary 4(a)*, `n = 2`, `p = 1`, sets of area `π`: disc 44.76, square 43.72, an L-shaped set 41.06.
5. *Lemma 5*, `n = 2`, for the disc and for a star body that is neither convex nor symmetric. Monte Carlo (`check_poisson.py`): (i) with `p = 1` agrees within one standard error; (ii) agrees for the disc, but for the star body the estimate is `28.75 ± 0.08` against `28.98`, which is 2.8 standard errors too small. The variable `det^{-1/2}` has a heavy tail, so I checked (ii) also without random numbers: a quadrature of the identity `e^{-γ}∫_SN_0^{-2}dθ = 2∫E[e^{-(X·y)^2}]Ξ(y)dy` gives `28.9950` on both sides for the star body and `38.3786` for the disc (`check_log_formula.py`).
6. *Theorem 3:* for the same star body `|Γ_pK|/|Γ_pB_K|` is `0.834, 0.795, 0.763, 0.755, 0.736, 0.700, 0.666` for `p = -0.9, -0.5, -0.1, 0, 0.3, 1, 1.9`.
7. *(F1), functions of any sign* (`check_F1.py`; `n = 2`, and zonal functions for `n = 3, 4, 5`). The map `f ↦ |T_kf|^{Q-2}T_kf` never decreases the ratio `R` of 2.3 (this is (2.1)). From 60 random starts that change sign, for each of nine pairs `(n,k)`, among them `(5,2)`, the iteration ends with `0.99998 <= R/A_{n,k} <= 1.000000`. (With a quadrature rule that does not fit the weight for `n = 4` the values were up to `1.00002`; with the right rule this disappears.)

## 7. Literature (searched 09:37–09:40 PT, after the proofs were on file; four web searches; no result came from a copy of this repository)
- *Theorem 3.* E. Lutwak, G. Zhang, J. Differential Geom. 47 (1997), 1–16: `1 <= p <= ∞` (quoted here from the next paper and from `paper/busemann-k-intersection-local`). R. Adamczak, G. Paouris, P. Pivovarov, P. Simanjuntak, *From intersection bodies to dual centroid bodies* (J. Eur. Math. Soc., published online 2024; arXiv:2211.16263): Theorem 2.1 for `0 < p < 1`, Theorem 2.2 for `p >= 0` (including `p = 0`, with a volume formula of its own), Theorem 2.3 for `-1 < p < 0` *if `n/|p|` is an integer*; for probability densities instead of bodies. Langharst, Manui and Zvavitch (next item) state in their Theorem G that ellipsoids are known to be the only case of equality for `p >= 1`; they claim this for no `p < 1`.
 So the inequality for `0 <= p < 2` is known, and the idea in 3.2 (random determinants, Steiner symmetrization, Gaussian mixtures) is the one of that paper and of earlier work of Paouris and Pivovarov. New as far as I can tell: `-1 < p < 0` with `n/|p|` not an integer (from (F1)), and the equality cases for `-1 < p < 1`.
- *Corollary 4.* D. Langharst, A. Manui, A. Zvavitch, *On the Fourier Mean Bodies of a Convex Body*, arXiv:2601.20117v3 (2026): the star-shaped sets with the radial function `((p/|K|)Φ_{1_K})^{1/p}`. Their Theorem 15 is (a) for convex bodies `K` if `0 < p <= 1` and `n/p` is an integer, with the equality case. After it: "We do not know if (20) can hold for any p > 1." Corollary 4(a) says that (20) holds for all `0 < p <= n/2`, also for measurable sets. (Both sides scale in the same way: `∫_SΦ_{1_K}^{n/p}` is homogeneous of degree `(2n-p)n/p` under dilations.) They also remark that an extension of the `L^p` Blaschke–Santaló inequality to `p > -1` would extend their Theorem 14 (polar mean zonoids) to the same range; Theorem 3 is such an extension.
 The body `H_χ` and Lemma 7 are from Haddad and Ludwig (F3). I found no version of (b).
- *Corollary 5.* `k = 1`: D. M. Oberlin, E. M. Stein (boundedness); M. Christ, arXiv:1106.0719 (sharp constant and extremal functions); for `k`-plane transforms A. Drouot, Anal. PDE 7 (2014), and T. C. Flock, arXiv:1307.6551. `d = 1`: Lieb's inequality on the line. For real `k`, boundedness between the same spaces is in the range of B. Rubin, arXiv:2208.09080 (`p = (n+1)/(n+α_0)`, `q = (n+1)/(1-α_0)`, `(1-n)/2 <= α_0 <= 1`; with `n = d`, `α_0 = 1-k` these are `P` and `Q`); "sharp" means there the range of exponents, not the constant. I found no sharp constant for `k ≠ 1`, `d >= 2`.
- *Theorem 2.* `k = 1`: A. Drouot, J. Funct. Anal. 268 (2015), arXiv:1205.3251, Theorem 2 (a quadratic remainder for the Radon transform). I know no global result for other `k`.
- *Verdict.* New as far as I can tell, given (F1): Theorem 2 for `k ≠ 1`; the parts of Theorem 3 named above; Corollary 4 except the cases of Theorem 15 of Langharst, Manui and Zvavitch; Corollary 5 for `d >= 2`, `k ≠ 1`. All of this rests on (F1).

## Appendix. A proof of (F1) for `n <= 4` (extra; not needed for the verdicts)
All verdicts rest on (F1). For `n = 2, 3, 4` I can prove it, with its equality cases, from Plancherel's formula, Riesz's inequality and Burchard's theorem. By Lemma 0 let `f` be real. Let `‖f‖_P = ‖1‖_P`, that is `∫_S|f|^P dθ = ω`, and let `F = f_{[k]}`, `u = F̂`, `F_0(x) = |x|^{-n+k}`, `u_0(ξ) = λ_k|ξ|^{-k}`, `ϱ = ‖T_kf‖_Q/‖T_k1‖_Q > 0`. We show `ϱ <= 1`.

**A.1. The case `n/4 < k < n/2`.** Let `G(r) = r^{-(n/2-k)}/(1+r^{n/2})`. Then
 (A.1) `F_0(x) = (1+|x|^{-n/2})G(|x|)`.
With `s = r^{n/2}` and `β = 1-2k/n ∈ (0,1)`, `G = s^{-β}/(1+s)` is a mixture of the functions `e^{-ts}`, `t > 0`. As `n/2 <= 2`, each function `e^{-t|x|^{n/2}}` is a mixture of Gaussians `e^{-πv|x|^2}`. So `G(|x|) = ∫e^{-πv|x|^2}dm(v)` with a positive measure `m`, and `G(|·|) = φ̂_0` with `φ_0(ξ) = ∫v^{-n/2}e^{-π|ξ|^2/v}dm(v)`, a positive, continuous, strictly decreasing function of `|ξ| > 0`. From the behaviour of `G` at `∞` and at `0`, `φ_0` is at most of the order `|ξ|^{-k}` at `0` and `|ξ|^{-n/2-k}` at `∞`. Hence, by `n/4 < k < n/2`, `φ_0 ∈ L^2∩L^{4/3}` and `∫φ_0u_0 < ∞`.
Let `Ψ` be the odd increasing function with `Ψ(u_0(ξ)) = φ_0(ξ)`, and `φ = Ψ(u/ϱ)`. As `u` is homogeneous of degree `-k`, `|{|u| > τ}| = τ^{-n/k}‖T_kf‖_Q^Q/n`. So `|u|/ϱ` and `u_0` are equimeasurable, `|φ|^* = φ_0`, and `∫φu dξ = ϱ∫φ_0u_0dξ`.

*Parseval's formula* `∫φu dξ = ∫φ̂F dx`. The right side converges absolutely by the estimates below. Let `a = sgn(F)g(|F|^{-1/(n-k)})` with `g` as in 2.2, and `F_τ(x) = ∫_τ^{1/τ}t^{-n+k-1}a(x/t)dt`. Then `|F_τ| <= |F|`, `F_τ → F`, `F_τ ∈ L^1∩L^2`, so `∫φF̂_τ = ∫φ̂F_τ → ∫φ̂F`. Moreover `|F̂_τ(ξ)| <= U(ξ) := ∫_0^∞t^{k-1}|â(tξ)|dt`. For `θ ∈ S` let `e(θ) = ∫_0^∞t^{n-1}|â(tθ)|^2dt`; `∫_Se dθ = ‖a‖_2^2`. By `|â| <= C` for `t < λ` and the Cauchy–Schwarz inequality for `t > λ`, `U(θ) <= C(λ^k+e(θ)^{1/2}λ^{k-n/2})`, and with `λ^n = e(θ)`: `U <= Ce^{k/n}` on `S`, so `U ∈ L^Q(S)`. By homogeneity `∫|φ|U dξ = C∫_S|u|^{Q-1}U dθ < ∞`. As in 2.2, `F̂_τ → u` almost everywhere for a sequence `τ → 0`. So `∫φF̂_τ → ∫φu`.

*The inequality.* Let `W = |F|^{n/(2(n-k))}`. This is `w_{[n/2]}` with `w = |f|^{P/2}`, `‖w‖_2^2 = ω`. So
 (A.2) `ϱ∫φ_0u_0dξ = ∫φ̂F dx <= ½∫|φ̂|^2(1+W)dx + ½∫F^2/(1+W)dx`.
The last integral depends only on the distribution function of `|F|`, that is only on `‖f‖_P`; so it does not change if `F, W` are replaced by `F_0, W_0 = |x|^{-n/2}`. It is finite, because `n/4 < k < n/2`. By Plancherel `∫|φ̂|^2 = ∫φ_0^2`. By (T1) the Fourier transform `Ŵ` is homogeneous of degree `-n/2` with `‖Ŵ‖_{L^2(S)}^2 = ‖w‖_2^2 = ω`, so `|Ŵ|^* = |ξ|^{-n/2} = Ŵ_0`. As `φ ∈ L^{4/3}` and `W, Ŵ ∈ L^{2,∞}`, by Riesz's inequality
 (A.3) `∫|φ̂|^2W dx = ∫∫φ(ξ)φ(η)Ŵ(ξ-η)dξdη <= ∫∫|φ(ξ)||φ(η)||Ŵ(ξ-η)|dξdη <= ∫∫φ_0(ξ)φ_0(η)|ξ-η|^{-n/2}dξdη = ∫φ̂_0^2W_0dx`.
(The first equality holds for Schwartz functions. Both sides are continuous on `L^{4/3}`: the right one by the weak Young inequality, the left one because the Fourier transform maps `L^{4/3}` into the Lorentz space `L^{4,4/3}`.)
So the right side of (A.2) is at most `½∫φ̂_0^2(1+W_0)+½∫F_0^2/(1+W_0) = ∫φ̂_0F_0dx = ∫φ_0u_0dξ`, by (A.1) and Parseval's formula for `f = 1`. Hence `ϱ <= 1`.

*Equality.* If `ϱ = 1`, both inequalities in (A.3) are equalities. The level sets of `|φ|` are dilates of `L = {|u| > 1}`, those of `|Ŵ|` are dilates of `M = {|Ŵ| > 1}`. In the layer-cake formula Riesz's inequality is an equality for almost all triples of levels, and for an open set of triples the radii satisfy the strict triangle inequalities. By Burchard's theorem, and since `L = -L`, `M = -M`, the sets `L` and `M` are homothetic centred ellipsoids up to null sets. So `|u| = ‖·‖_D^{-k}` with a centred ellipsoid `D`, and `Ŵ ≠ 0` almost everywhere. Let `ε = sgn u = sgn φ`, `ε' = sgn Ŵ`. Equality in the first inequality of (A.3) gives `ε(ξ)ε(η) = ε'(ξ-η)` for almost all `(ξ,η)`. As `ε` is homogeneous of degree `0`, `ε(ξ)ε(η) = ε'(ξ-tη)` for every `t > 0`. For `t → 0` we get `ε(ξ)ε(η) = ε'(ξ)`, so `ε` is constant. Hence `u = ±‖·‖_D^{-k}`. By (T4) this is a multiple of `T_kf_E` for a centred ellipsoid `E`, and `f = cf_E`, because `T_k` is injective.

**A.2. From `2k` to `k`, for every `n >= 2` and `0 < k <= n/4`.** *If (F1) holds for `2k`, then it holds for `k`. (For `2k = n/2` the isometry `T_{n/2}` takes the place of (F1), with `A_{n,n/2} = 1`.)*
Let `v = |u|^{Q-2}u` on `S`. Then `v ∈ L^P(S)`, `‖v‖_P = ‖u‖_Q^{Q-1}`. Let `b = |f|^{2-P}` on `S`. Then `∫_Sb^{n/(n-2k)}dθ = ∫_S|f|^Pdθ`, because `(2-P)n/(n-2k) = P`. By (T2) and the Cauchy–Schwarz inequality
 (A.4) `‖u‖_Q^Q = ∫_Suv dθ = ∫_SfT_kv dθ <= (∫_S|f|^Pdθ)^{1/2}(∫_Sb(T_kv)^2dθ)^{1/2}`.
Since `2(n-k) > n`, the convolution `v_{[k]}*v_{[k]}` converges absolutely almost everywhere (O'Neil's inequality in `L^{P,∞}`). It is homogeneous of degree `n-2(n-k) = -(n-2k)`, so it is `c_{[2k]}` with a function `c` on `S`. In the same way let `|v_{[k]}|*|v_{[k]}| = c̃_{[2k]}`; so `|c| <= c̃`. We have `T_{2k}c = (T_kv)^2`; for smooth `v` this is the convolution theorem, and the general case follows by density. By self-adjointness, Hölder's inequality and (F1) for `2k`
 (A.5) `∫_Sb(T_kv)^2dθ = ∫_S(T_{2k}b)c dθ <= ‖T_{2k}b‖_{n/(2k)}‖c‖_{n/(n-2k)} <= A_{n,2k}‖b‖_{n/(n-2k)}‖c̃‖_{n/(n-2k)}`.
Let `V = |v_{[k]}|` and `M = {V*V > 1}`. By homogeneity and Riesz's inequality `(n/(2k))|M| = ∫_MV*V dξ <= ∫_{M^*}V^**V^* dξ`, and `V^*` is a multiple of `|ξ|^{-n+k}` that depends only on `‖v‖_P`. As in the proof of Lemma 5.1 of the paper this gives `‖c̃‖_{n/(n-2k)} <= C_*‖v‖_P^2`, where `C_*` is the constant that gives equality for `v = 1`.
All these inequalities are equalities for `f = 1`. Together, `‖u‖_Q^Q <= C(∫_S|f|^P)^{1/2+(n-2k)/(2n)}‖u‖_Q^{Q-1}`, that is `‖u‖_Q <= C‖f‖_P`, and `C = A_{n,k}`.
*Equality.* If `‖u‖_Q = A_{n,k}‖f‖_P`, then all inequalities are equalities. Riesz's inequality for `M` is then an equality for almost all pairs of level sets of `V`, and by Burchard's theorem the level sets of `V` are centred ellipsoids. So `|u| = c‖·‖_D^{-k}`. From `|c| <= c̃` and equality of the norms, `|v_{[k]}*v_{[k]}| = V*V` almost everywhere. So with `ε = sgn u` for almost every `ξ` the product `ε(η)ε(ξ-η) =: ε''(ξ)` does not depend on `η`. `ε''` is homogeneous of degree `0`, so `ε(η)ε(tξ-η) = ε''(ξ)` for every `t > 0`, and for `t → 0` we get `ε''(ξ) = ε(η)ε(-η) = 1`. Hence `ε(η) = ε(ξ-η) = ε(η-ξ)` for almost all `(ξ,η)`, and `ε` is constant. As in A.1, `f = cf_E`. ∎

By A.1 and repeated use of A.2, (F1) holds for `n = 2, 3, 4` and all `0 < k < n/2`. For `n >= 5` the function `φ_0` in A.1 need not be positive (`n/2 > 2`), and the argument does not apply in this form.
