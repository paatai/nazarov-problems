Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `cube-poincare-even-exponents` (N205, N207)

Monday 21 December 2026, Pacific time. Started 15:30 PT; final version 15:55 PT.

**Read:** the common rules for blind reconstructions, `blind_statements_A.md`, `targets/ROLES.md`, the problem sheets N205, N206, N207, `paper/poincare-cube-lp/main.tex`, and the literature of §5. Nothing else in the target folder and no other folder of `targets/` was opened, and no git history. (Listing the directory of the rules file displayed the names of other scratch files; none of them was opened.)

## Verdicts

| claim | verdict | what is proved here |
|---|---|---|
| **P2** (cube, given (Q)) | **VALID** | complete proof for all `1 < p ≤ 4/3`, all `n`, all real `f` (§1). Extra: given (Q), `c_p = T_p = 1` on `[4/3, 2]`; without (Q), the constant `(π/2)^{2−p}` for all `1 < p ≤ 2` |
| **P1** (Gauss space, all `N`, all `p ∈ [8/7, 2]`, and the dual form for `2 ≤ q ≤ 8`) | **VALID** | complete proof (§2, §3): exact rational sum-of-squares certificate at `q = 8`, interpolation with `q = 2`, duality, Gaussian rearrangement. The smaller claim `q = 6` has its own certificate |
| **P3** (literature) | **VALID as far as the search can tell** | nothing found in print contains P1 for `p < 4/3` or P2 (§5). Caveat: for *non-negative* `φ`, P1 follows from a theorem printed in 2017 |

No correction to the statements is necessary; remarks on them are in §6.

**Imported results:** (1) three lines theorem: a function bounded and continuous on `0 ≤ Re z ≤ 1`, analytic inside and of modulus `≤ 1` on the two boundary lines has modulus `≤ 1` in the strip; (2) the Gaussian isoperimetric inequality for Borel sets (stated in §3 with the source read); (3) Rademacher's theorem: a Lipschitz function on `ℝ^N` is differentiable almost everywhere. Everything else beyond standard measure theory (Hölder, Fatou, Tonelli) is proved below.

---

## 0. Two general lemmas

For complex `c` let `sgn c = c/|c|`, `sgn 0 = 0`, and `|0|^α = 0` for every exponent `α` that occurs.

**Lemma A (complexification).** Let `(X,μ)`, `(Y,ν)` be σ-finite, `1 ≤ q < ∞`, and let `S` be a real-linear map from a real vector space `V ⊂ L^q(μ)` of real functions into real measurable functions on `Y` with `‖Sg‖_q ≤ ‖g‖_q`. Then `S(g_1+ig_2) = Sg_1+iSg_2` satisfies the same bound for `g_1, g_2 ∈ V`.

*Proof.* Let `G_1, G_2` be independent standard normal variables and `κ = E|G_1|^q ∈ (0,∞)`. For real `a, b`, `G_1a+G_2b` is centred normal with variance `a²+b²`, so `E|G_1a+G_2b|^q = κ(a²+b²)^{q/2}`. By Tonelli, `κ‖S(g_1+ig_2)‖_q^q = E‖S(G_1g_1+G_2g_2)‖_q^q ≤ E‖G_1g_1+G_2g_2‖_q^q = κ‖g_1+ig_2‖_q^q`. ∎

(This uses that `S` is scalar-valued. For the vector-valued `T` on the cube it is applied to the scalar operators `g ↦ v·Tg`.)

**Lemma B (interpolation with a weight).** Let `(X,μ)`, `(Y,ν)` be finite measure spaces, `1 < q_0 < q_1 ≤ ∞`, `S` a complex-linear map from bounded measurable functions on `X` to `L^{q_0}(ν)`, and `ω: Y → (0,∞)` measurable with `ω` and `1/ω` bounded. Suppose that for all bounded measurable complex `g`

    ‖Sg‖_{L^{q_0}(ν)} ≤ ‖g‖_{q_0},     ‖ωSg‖_{L^{q_1}(ν)} ≤ ‖g‖_{q_1}.

Let `0 < θ < 1`, `1/q = (1−θ)/q_0 + θ/q_1`. Then `‖ω^θSg‖_{L^q(ν)} ≤ ‖g‖_q` for all simple `g`.

*Proof.* Let `g = Σ_ic_i1_{A_i}`, `k = Σ_ld_l1_{B_l}` be simple (disjoint sets, nonzero coefficients) with `‖g‖_q = ‖k‖_{L^{q'}(ν)} = 1`. Put `α(z) = q((1−z)/q_0+z/q_1)`, `β(z) = q'((1−z)/q_0'+z/q_1')`, `g_z = |g|^{α(z)}sgn g`, `k_z = |k|^{β(z)}sgn k` and

    Φ(z) = ∫_Y ω^z S(g_z) k_z dν = Σ_{i,l} |c_i|^{α(z)}|d_l|^{β(z)} sgn(c_i)sgn(d_l) ∫_{B_l} ω^z S1_{A_i} dν.

`log ω` is bounded and `S1_{A_i} ∈ L¹(ν)`, so `Φ` is bounded and continuous on `0 ≤ Re z ≤ 1` and analytic inside. On `Re z = 0`: `|ω^z| = 1`, `|g_z|^{q_0} = |g|^q`, `|k_z|^{q_0'} = |k|^{q'}`, so `|Φ| ≤ ‖Sg_z‖_{q_0}‖k_z‖_{q_0'} ≤ 1`. On `Re z = 1`: `|ω^z| = ω` and `|Φ| ≤ ‖ωSg_z‖_{q_1}‖k_z‖_{q_1'} ≤ 1` in the same way (if `q_1 = ∞`: `|g_z| ≤ 1` and `|k_z| = |k|^{q'}`). By the three lines theorem `|Φ(θ)| ≤ 1`. As `α(θ) = β(θ) = 1`, `Φ(θ) = ∫ω^θSg·k dν`. Take the supremum over `k`. ∎

---

## 1. Claim P2: the cube, given (Q)

`λ = 2/π`, `w_S(x) = ∏_{j∈S}x_j`. Then `D_jw_S = 1_{j∈S}w_S`, `Δw_S = |S|w_S`, `D_j` is symmetric in `L²(Ω)` and `D_j² = D_j`.

**Duality identity.** For real `f, g` put `h = Δ^{-1}(g−𝔼g)`. Then `𝔼f(g−𝔼g) = 𝔼fΔh = Σ_j𝔼fD_j²h = Σ_j𝔼D_jf D_jh`, that is

    (1.1)   𝔼fg = 𝔼f 𝔼g + 𝔼 ∇f·Tg.

**Lemma 1.1 (`L^∞` bound).** For `g: Ω → ℂ`, `x ∈ Ω` and `v ∈ ℝ^n` with `|v| ≤ 1`: `|v·Tg(x)| ≤ (π/2)‖g‖_∞`.

*Proof.* Let `P_t = e^{−tΔ}`. Since `∫_0^∞e^{−t|S|}dt = 1/|S|` for `S ≠ ∅` and `∇` kills constants, `Tg = ∫_0^∞∇P_tg dt` (absolutely convergent, `Ω` is finite). Fix `t > 0`; let `ξ_1,…,ξ_n` be independent, `±1`-valued with mean `e^{−t}`, and `δ_j = (ξ_j−e^{−t})/(1−e^{−2t})^{1/2}`. The `δ_j` are independent with mean `0` and variance `1`. Claim:

    (1.2)   D_jP_tg(x) = (e^{2t}−1)^{−1/2} E_ξ[ δ_j g(x_1ξ_1,…,x_nξ_n) ].

By linearity let `g = w_S`. If `j ∉ S`, both sides vanish. If `j ∈ S`, `E[δ_jξ_j] = (1−e^{−2t})^{1/2}`, so the right side is `(e^{2t}−1)^{−1/2}(1−e^{−2t})^{1/2}e^{−t(|S|−1)}w_S(x) = e^{−t|S|}w_S(x)`, the left side. By (1.2) and Cauchy–Schwarz `|v·∇P_tg(x)| ≤ (e^{2t}−1)^{−1/2}‖g‖_∞E|Σ_jv_jδ_j| ≤ (e^{2t}−1)^{−1/2}‖g‖_∞`. Finally `∫_0^∞(e^{2t}−1)^{−1/2}dt = ∫_0^∞ds/(1+s²) = π/2` with `s = (e^{2t}−1)^{1/2}`. ∎

**Proposition 1.2.** Assume (Q). For `4 ≤ q < ∞`, every `n` and every real `g` on `Ω`:

    (1.3)   |𝔼g|^q + λ^{q−4} 𝔼|Tg|^q ≤ 𝔼|g|^q.

*Proof.* `q = 4` is (Q). Let `q > 4` and fix `g`. Put `v(x) = Tg(x)/|Tg(x)|` (`v(x) = 0` if `Tg(x) = 0`); from now on the vector field `v` is fixed. Let `Y = {*} ∪ Ω` with the measure `ν = δ_* + P`, `P` the uniform probability on `Ω`, and for complex `h` on `Ω`

    Sh(*) = 𝔼h,   Sh(x) = v(x)·Th(x);      ω(*) = 1,   ω(x) = λ   (x ∈ Ω).

*`q_0 = 4`.* For real `h`, `‖Sh‖_4⁴ = |𝔼h|⁴ + 𝔼|v·Th|⁴ ≤ |𝔼h|⁴ + 𝔼|Th|⁴ ≤ 𝔼h⁴` by (Q); by Lemma A, `‖Sh‖_4 ≤ ‖h‖_4` for complex `h`. *`q_1 = ∞`.* By Lemma 1.1, `‖ωSh‖_∞ ≤ max(|𝔼h|, λ(π/2)‖h‖_∞) ≤ ‖h‖_∞`. Lemma B with `1/q = (1−θ)/4`, so `θq = q−4`, gives `|𝔼h|^q + λ^{q−4}𝔼|v·Th|^q ≤ 𝔼|h|^q` for all `h` (all functions on `Ω` are simple). Take `h = g`: `v·Tg = |Tg|`. ∎

**Theorem P2.** Assume (Q). For `1 < p ≤ 4/3`, all `n` and all `f: Ω → ℝ`: `𝔼|f|^p − |𝔼f|^p ≤ (π/2)^{4−3p}𝔼|∇f|^p`.

*Proof.* Let `f ≠ 0`, `q = p/(p−1) ≥ 4` and `g = |f|^{p−1}sgn f`, so `fg = |g|^q = |f|^p`. By (1.1), Hölder on `Ω`, Hölder for two summands, and (1.3),

    𝔼|f|^p = 𝔼f𝔼g + 𝔼∇f·Tg ≤ |𝔼f||𝔼g| + 𝔼[ λ^{−(q−4)/q}|∇f| · λ^{(q−4)/q}|Tg| ]
           ≤ ( |𝔼f|^p + λ^{−(q−4)p/q}𝔼|∇f|^p )^{1/p} ( |𝔼g|^q + λ^{q−4}𝔼|Tg|^q )^{1/q}
           ≤ ( |𝔼f|^p + λ^{−(q−4)p/q}𝔼|∇f|^p )^{1/p} ( 𝔼|f|^p )^{1/q}.

Divide by `(𝔼|f|^p)^{1/q}` and take the power `p`. Since `p/q = p−1`, `(q−4)p/q = p−4(p−1) = 4−3p`. ∎

**Consequences.** `c_p ≥ (2/π)^{4−3p}`; applying the theorem to `f−𝔼f` gives `T_p ≥ (2/π)^{4−3p}`. For `f = x_1`: `𝔼|f|^p = 1`, `𝔼f = 0`, `|∇f| ≡ 1`, so `c_p, T_p ≤ 1`. Hence `c_p, T_p → 1` as `p ↑ 4/3`.

**Two by-products (same proof, other endpoints).** For `q = 2`, orthogonality gives without any hypothesis `|𝔼g|² + 𝔼|Tg|² = ĝ(∅)² + Σ_{S≠∅}ĝ(S)²/|S| ≤ 𝔼g²`.
(i) Given (Q), Lemma B with `q_0 = 2`, `q_1 = 4`, `ω ≡ 1` gives (1.3) without the power of `λ` for `2 ≤ q ≤ 4`, hence `𝔼|f|^p−|𝔼f|^p ≤ 𝔼|∇f|^p` and `c_p = T_p = 1` for `4/3 ≤ p ≤ 2`.
(ii) Without (Q), Lemma B with `q_0 = 2`, `q_1 = ∞` gives `𝔼|f|^p−|𝔼f|^p ≤ (π/2)^{2−p}𝔼|∇f|^p` for all `1 < p ≤ 2`.

---

## 2. Claim P1 in one variable

`γ = γ_1`. For real `g ∈ L²(γ)` with mean `m = ∫g dγ` let `Bg(x) = e^{x²/2}∫_x^∞(g(y)−m)e^{−y²/2}dy`, `x ∈ ℝ`.

**Theorem 2.1.** For `2 ≤ q ≤ 8` and real `g ∈ L^q(γ)`: `|m|^q + ∫|Bg|^qdγ ≤ ∫|g|^qdγ`.

### 2.1 A null Lagrangian
For `F(x,u)` of class `C¹`, depending also on the parameter `m`, and even `q` put

    (2.1)   P_F(x,u,w,m) = w^q − u^q − m^q + F_x + F_u·(m + xu − w) − xF.

**Lemma 2.2.** Let `q` be even and let `F, F_x, F_u` be bounded by `C(1+|x|+|u|)^C` for each fixed `m`. If `P_F ≥ 0` for all real `x,u,w,m`, then `m^q + ∫|Bg|^qdγ ≤ ∫|g|^qdγ` for all bounded continuous `g`.

*Proof.* Let `u = Bg`. As `∫(g−m)e^{−y²/2}dy = 0`, also `u(x) = −e^{x²/2}∫_{−∞}^x(g−m)e^{−y²/2}dy`, and `e^{x²/2}∫_{|x|}^∞e^{−y²/2}dy ≤ min((π/2)^{1/2}, 1/|x|)`; so `|u(x)| ≤ 2‖g‖_∞min((π/2)^{1/2}, 1/|x|)`. `u` is `C¹` and

    (2.2)   u' = xu − (g−m),   that is   g = m + xu − u',

so `u'` is bounded. `F(x,u(x))e^{−x²/2}` tends to `0` at `±∞` and has the integrable derivative `(F_x+F_uu'−xF)e^{−x²/2}`; hence `∫(F_x+F_uu'−xF)dγ = 0`. With `w = g(x)`, (2.2) says `u' = m+xu−w`, so `∫(g^q−u^q−m^q)dγ = ∫P_F(x,u(x),g(x),m)dγ(x) ≥ 0`. ∎

### 2.2 `q = 2`
Take `F = xu²+2mu` and `s = m+xu−w`. Then `P_F = w²−u²−m²+u²+(2xu+2m)s−x²u²−2mxu = (m+xu−s)²+2(m+xu)s−(m+xu)² = s² ≥ 0`.

### 2.3 `q = 8`: the certificate
**Proposition 2.3.** Let `q = 8`, `D = 1+4x²`, `F = N/D`, `N = 8m⁷u·D + Σ_{j=2}^8b_j(x)u^jm^{8−j}`, where the `b_j` have the following coefficients (finite decimals, that is exact rational numbers):

| `j` | `b_j(x)` |
|---|---|
| 2 | `28.39 x^3 + 9.21 x` |
| 3 | `44.06 x^4 + 66.43 x^2 + 13.67` |
| 4 | `91.05 x^5 + 315.89 x^3 + 42.05 x` |
| 5 | `118.4 x^6 + 572.53 x^4 + 221.3 x^2 + 41.73` |
| 6 | `81.61 x^7 + 478.27 x^5 + 330.65 x^3 + 85.42 x` |
| 7 | `27.86 x^8 + 187.07 x^6 + 196.41 x^4 + 67.02 x^2 + 2.5` |
| 8 | `3.74 x^9 + 27.96 x^7 + 41.79 x^5 + 18.44 x^3 + 1.42 x` |

Then `P_F ≥ 0` for all real `x,u,w,m`.

*Proof (computer-assisted, in exact arithmetic).* As `F_x = N_x/D − 8xN/D²` and `F_u = N_u/D`,

    (2.3)   D²P_F = D²(w⁸−u⁸−m⁸) + D N_x − 8x N + D N_u·(m+xu−w) − x D N,

a polynomial in `x,u,w,m` with rational coefficients. Put `t = w−m`. Let `z_1` (35 entries) and `z_2` (27 entries) be the lists of the monomials `m^at^bu^ex^d` with `a+b+e = 4`, `b+e ≥ 1`, `0 ≤ d ≤ e+2` and `e+d` even, respectively odd. The file `code_blind_A/certificate_q8.json` contains symmetric matrices `G_1`, `G_2` with rational entries such that

    (2.4)   D²P_F = z_1ᵀG_1z_1 + z_2ᵀG_2z_2   (identity of polynomials),
    (2.5)   G_1 and G_2 are positive definite.

Both were verified in exact rational arithmetic by two programs that share no code and only read the same data: `verify_exact.py` (own polynomial arithmetic with fractions; exact `LDLᵀ`, all `62` pivots positive) and `verify_symbolic.py` (symbolic differentiation of the quotient `F`; Sylvester's criterion with integer leading principal minors). The right side of (2.4) is `≥ 0` and `D > 0`. ∎

The polynomials were found by a semidefinite program (`search_certificate.py`) and then rounded; how they were found plays no role in the proof. A second, different certificate (`D = 1+3x²`, one-decimal coefficients, `certificate_q8_alt.json`) and certificates for `q = 6` and `q = 4` with polynomial `F` (no denominator) pass the same verifications.

By Lemma 2.2 (`D ≥ 1`, so `F, F_x, F_u` grow polynomially) Theorem 2.1 holds for `q = 8` and bounded continuous `g`; by §2.2 also for `q = 2`.

### 2.4 Proof of Theorem 2.1
*All of `L^q`, `q ∈ {2,8}`.* Let `g ∈ L^q(γ)` be real, `g_i` bounded continuous, `g_i → g` in `L^q(γ)`. Then the means converge, and for every `x`, `|Bg_i(x)−Bg(x)| ≤ e^{x²/2}∫_ℝ(|g_i−g|+|m_i−m|)e^{−y²/2}dy → 0`. By Fatou's lemma the inequality passes to `g`.

*`2 < q < 8`.* Let `Y = {*} ∪ ℝ`, `ν = δ_*+γ`, `𝒯g(*) = ∫g dγ`, `𝒯g(x) = Bg(x)`. By the first step and Lemma A, `‖𝒯g‖_{L^{q_i}(ν)} ≤ ‖g‖_{q_i}` for complex bounded `g` and `q_0 = 2`, `q_1 = 8`. Lemma B with `ω ≡ 1` gives the inequality for simple `g`, and the approximation argument of the first step (simple functions are dense in `L^q(γ)`) gives it for all real `g ∈ L^q(γ)`. ∎

### 2.5 The primal inequality on ℝ
**Proposition 2.4.** Let `8/7 ≤ p ≤ 2` and let `φ: ℝ → ℝ` be Lipschitz. Then `∫|φ|^pdγ − |∫φdγ|^p ≤ ∫|φ'|^pdγ`.

*Proof.* `q = p/(p−1) ∈ [2,8]`. Let `φ ≢ 0` and `g = |φ|^{p−1}sgn φ`. `φ` has at most linear growth, so `g ∈ L^q(γ)`, and `φg = |g|^q = |φ|^p`. The function `E(x) = Bg(x)e^{−x²/2} = ∫_x^∞(g−m)e^{−y²/2}dy = −∫_{−∞}^x(g−m)e^{−y²/2}dy` is `C¹`, `E' = −(g−m)e^{−x²/2}`, and `φE → 0` at `±∞` since `g−m` grows at most polynomially. So `∫φ(g−m)dγ = ∫φ'Bg dγ`, and with Hölder and Theorem 2.1 (all integrals with respect to `γ`)

    ∫|φ|^p = m∫φ + ∫φ'Bg ≤ (|∫φ|^p+∫|φ'|^p)^{1/p} (|m|^q+∫|Bg|^q)^{1/q} ≤ (|∫φ|^p+∫|φ'|^p)^{1/p} (∫|φ|^p)^{1/q}.

Divide by `(∫|φ|^p)^{1/q}` and take the power `p`. ∎

**Equivalence for `N = 1`.** Conversely let the primal inequality hold for a `p ∈ (1,2]` and all Lipschitz `φ` on `ℝ`; let `g` be bounded and continuous, `c ∈ ℝ`, `v` bounded and measurable, and let `φ` be the Lipschitz function with `φ' = v`, `∫φdγ = c`. Then `cm+∫vBg dγ = ∫φg dγ ≤ ‖φ‖_p‖g‖_q ≤ (|c|^p+∫|v|^pdγ)^{1/p}‖g‖_q`, and the supremum over `(c,v)` is the dual inequality. So the two forms in the claim are equivalent in one variable.

---

## 3. Claim P1 in every dimension

**Gaussian isoperimetric inequality** (Sudakov–Tsirel'son 1974, Borell 1975; read in M. Ledoux, *Proofs of the Gaussian isoperimetric inequality*, display (5)). Let `𝒩(s) = γ((−∞,s])`. For every Borel `A ⊂ ℝ^N` and `r > 0`, `𝒩^{−1}(γ_N({x: dist(x,A) ≤ r})) ≥ 𝒩^{−1}(γ_N(A))+r`. Letting `r' ↑ r`, the same holds for the open neighbourhood `A_r = {x: dist(x,A) < r}`:

    (3.1)   γ_N(A_r) ≥ 𝒩(𝒩^{−1}(γ_N(A))+r),    𝒩^{−1}(0) = −∞,  𝒩^{−1}(1) = +∞.

For measurable `φ: ℝ^N → ℝ` let `φ^♯(s) = inf{t: γ_N(φ>t) ≤ 1−𝒩(s)}`. It is nondecreasing, and `φ^♯(s) > t ⇔ γ_N(φ>t) > 1−𝒩(s)`; so `γ(φ^♯>t) = γ_N(φ>t)` for all `t`: `φ^♯` has the law of `φ`.

**Proposition 3.1 (Ehrhard).** Let `φ: ℝ^N → ℝ` be Lipschitz with constant `L`, `1 < p < ∞`. Then `φ^♯` is `L`-Lipschitz and `∫|(φ^♯)'|^pdγ ≤ ∫|∇φ|^pdγ_N`.

This is a case of Théorème 3.1 of Ehrhard 1984 (§5; `F(t) = t^p`) and of Theorem 8.1 (`thm:ehrhard`) of `paper/poincare-cube-lp/main.tex`. A complete proof from (3.1):

*(a) `φ^♯` is `L`-Lipschitz.* Let `r > 0`, `t < φ^♯(s+r)`. Then `γ_N(φ>t) > 1−𝒩(s+r) = 𝒩(−s−r)`. As `{φ>t−Lr} ⊇ {φ>t}_r`, (3.1) gives `γ_N(φ>t−Lr) > 𝒩(−s) = 1−𝒩(s)`, so `φ^♯(s) > t−Lr`. Let `t ↑ φ^♯(s+r)`.

*(b) `∫(f^♯)'dγ ≤ ∫|∇f|dγ_N` for bounded Lipschitz `f`.* Let `Q_rf(x) = sup_{|y−x|<r}f(y)`, so `{Q_rf>t} = {f>t}_r`. The set `{f^♯>t}` is a half-line with left end `s_t ∈ [−∞,∞]` and measure `𝒩(−s_t) = γ_N(f>t)`, and `{s: f^♯(s+r)>t}` has measure `𝒩(−s_t+r)`. By (3.1), `γ_N(Q_rf>t) ≥ γ(f^♯(·+r)>t)` for all `t`; since `f` is bounded, `∫Q_rf dγ_N ≥ ∫f^♯(s+r)dγ(s)`. Subtract `∫f dγ_N = ∫f^♯dγ`:

    ∫ (Q_rf−f)/r dγ_N ≥ ∫ (f^♯(s+r)−f^♯(s))/r dγ(s).

Both integrands lie between `0` and the Lipschitz constant. As `r ↓ 0` the left one tends to `|∇f(x)|` at every point of differentiability, hence a.e. (Rademacher), the right one to `(f^♯)'(s)` a.e. Use dominated convergence.

*(c) On level sets.* Let `h = φ^♯`, `ν_1(A) = ∫_{φ∈A}|∇φ|dγ_N`, `ν_2(A) = ∫_{h∈A}h'dγ` for Borel `A ⊂ ℝ` (finite measures). For `a < b` let `f = min(max(φ,a),b)`. Then `f^♯ = min(max(h,a),b)`, because two continuous nondecreasing functions on `ℝ` with the same law under `γ` coincide; and `∇f = 1_{a<φ<b}∇φ`, `(f^♯)' = 1_{a<h<b}h'` a.e. By (b), `ν_2((a,b)) ≤ ν_1((a,b))`. Hence `ν_2 ≤ ν_1` on open sets, by outer regularity on Borel sets, and `∫ψdν_2 ≤ ∫ψdν_1` for Borel `ψ ≥ 0`.

*(d) `h'` is a function of `h`.* The set `T_0` of all `t` for which `h^{−1}(t)` contains an open interval is countable. For `t ∈ h(ℝ)∖T_0`, `h^{−1}(t)` is one point `σ(t)`, and `σ` is increasing, hence Borel. Let `k(t) = limsup_{i→∞}i(h(σ(t)+1/i)−h(σ(t)))` for these `t` and `k = 0` elsewhere; `k` is Borel with values in `[0,L]`. Then `h' = k∘h` a.e.: inside `h^{−1}(t)`, `t ∈ T_0`, both sides are `0`; the end points of these countably many intervals are a null set; at all other `s`, `σ(h(s)) = s`, and the equality holds if `h` is differentiable at `s`.

*(e)* By (c), (d), Hölder and equimeasurability,

    ∫(h')^pdγ = ∫k^{p−1}dν_2 ≤ ∫k^{p−1}dν_1 = ∫k(φ)^{p−1}|∇φ|dγ_N ≤ (∫k(φ)^pdγ_N)^{1−1/p}(∫|∇φ|^pdγ_N)^{1/p}
             = (∫(h')^pdγ)^{1−1/p}(∫|∇φ|^pdγ_N)^{1/p},     and ∫(h')^pdγ ≤ L^p < ∞.  ∎

**Theorem P1.** For `8/7 ≤ p ≤ 2`, `N ≥ 1`, `φ ∈ W^{1,p}(γ_N)`: `∫|φ|^pdγ_N − |∫φdγ_N|^p ≤ ∫|∇φ|^pdγ_N`.

*Proof.* If `φ` is Lipschitz, `φ^♯` is Lipschitz with the law of `φ`, and Propositions 2.4 and 3.1 give
`∫|φ|^pdγ_N−|∫φdγ_N|^p = ∫|φ^♯|^pdγ−|∫φ^♯dγ|^p ≤ ∫|(φ^♯)'|^pdγ ≤ ∫|∇φ|^pdγ_N`.
In general, `C_c^∞(ℝ^N)` is dense in `W^{1,p}(γ_N)`: multiply by `χ(x/R)`, where `R^{−1}φ∇χ(x/R) → 0` in `L^p(γ_N)`, then mollify (the density of `γ_N` is bounded above and below on balls). Both sides are continuous for the norm of `W^{1,p}(γ_N)`. ∎

---

## 4. Checks

*Special cases.* Constants give `0 = 0` in P1 and P2, and `u = 0`, `w = m` gives `P_F = 0` for all `x`; by (2.4), (2.5) these are the only zeros of `P_F` at `q = 8`, so at `q = 8` the dual inequality is strict for non-constant bounded continuous `g`. For `p = 2` P1 is the Poincaré inequality. For `φ = x`, P1 reads `E|Z|^p ≤ 1`. For `n = 1` and `f = a+bx_1`, P2 holds with constant `1`.

*The claims are not trivial.* P1 fails for `p` near `1`: for smoothed `φ = sgn x` at `p = 1` the left side tends to `1` and the right side to `(2/π)^{1/2} < 1`. In P2 the constant tends to `1` as `p ↑ 4/3`, while the best bound for `c_{4/3}` in the problem sheets is `s_4^{4/3} = 0.6717…`, `s_4 = (3−6^{1/2})^{1/2}`.

*Numerics (evidence only, `numerics.py`, `numerics_output.txt`).* (1) The largest value found of `(|m|^q+∫|Bg|^q)/∫|g|^q` is `1` for `q = 4, 6, 8, 9, 9.5` (over odd `g`: `0.728, 0.734, 0.843, 0.931, 0.983`) and `1.042` for `q = 10`. So the dual inequality seems to fail between `q = 9.5` and `q = 10`, which agrees with the crossover `p ≈ 1.1156` recorded in N205; so `q = 8` appears to be the last even exponent for which it holds. (2) (Q): the largest ratio found for `n ≤ 5` is `1`. (3) The smallest value found of `𝔼|∇f|^p/(𝔼|f|^p−|𝔼f|^p)` for `n ≤ 4`, `p = 1.05, 1.2, 1.3` is `1`, above the bound of P2. (4) Formula (1.2) holds to rounding error, and no violation of (1.3) was found for `q = 5, 6, 8`, `n ≤ 4`.

---

## 5. Claim P3: literature

Searches of 21 December 2026: arXiv (Hamming cube, discrete cube, hypercube, Gauss space with Poincaré, Beckner, Ehrhard, Riesz, `L^p`), works citing the two Ivanisvili–Nazarov–Volberg papers, Beckner 1989, Ivanisvili–Volberg 2017 and Durcik–Ivanisvili–Roos in a citation database, and web searches for the primal, dual (Stein equation) and cube forms.

| source (version read) | what it contains | relation |
|---|---|---|
| Ehrhard, Ann. Sci. ENS 17 (1984), Théorème 3.1 | for a Gaussian 1-symmetrization, `F` convex increasing on `ℝ_+` and Lipschitz `f`: `∫_{f∈B}F(‖∇f‖)dγ_n ≥ ∫_{f*∈B}F(‖∇f*‖)dγ_n` for all Borel `B` | the reduction to `N = 1`. The applications in his Section 4 are for functions supported in an open set; no `L^p` inequality with the mean |
| Beckner, Proc. AMS 105 (1989), Theorem 1 | `∫f² − (∫|f|^p)^{2/p} ≤ (2−p)∫|∇f|²` | gradient in `L²`; not P1 |
| Ivanisvili–Volberg, Analysis & PDE 10 (2017), arXiv:1606.08500v3, Theorem 1, (8), (10); arXiv:1511.06895v3, (1.25) | for `f ≥ 0`: `∫f^pF_{1/(p−1)}(|∇f|/f)dγ_n ≤ (∫f)^p`; at `p = 3/2`: `∫f^{3/2}−(∫f)^{3/2} ≤ 2^{−1/2}∫|∇f|^{3/2}` | **implies P1 for non-negative `φ`** (see below); nothing for functions that change sign |
| Ivanisvili–Nazarov–Volberg, Discrete Anal. 2018:1, arXiv:1706.01930v2, Theorem 1.1, Corollary 3.5 (47), §3.5.1 | P1 and the cube inequality with the constant `s_{p'}^p < 1`; "the constants `c_p, T_p` are unknown for `p ∈ [1,2)`" | weaker constants |
| Ben-Efraim–Lust-Piquard, PTRF 141 (2008), arXiv:math/0702233v1, Theorem 1.1(1) | `‖f−𝔼f‖_p ≤ (π/2)‖∇f‖_p` on the cube, `1 ≤ p ≤ 2` (in our normalization; their gradient is twice ours) | `T_p ≥ (2/π)^p`, weaker than P2 for every `p > 1` |
| Ivanisvili–Li–van Handel–Volberg, arXiv:1811.05584v5, §2, §3, (12.1), §14 | the operator `T` on `L^∞`: `‖T‖_{L^∞→L^∞} < π/2`; `p = 1` | Lemma 1.1 is known; no `1 < p < 2` |
| Bobkov–Volzone, arXiv:2311.03506v1, after (1.5) | Gaussian `L^p` Poincaré with Pisier's constants; "the best constants `c_p` are unknown except for `p = 1, 2`" | not P1 |
| Durcik–Ivanisvili–Roos, arXiv:2407.12674 (Adv. Math. 2026), §1.5; Durcik–Ivanisvili–Roos–Xie, arXiv:2602.20462, Theorem 1.3 | sharp constants for Boolean `f`; "The value of `C_p` remains unknown except for `p = 2`" | not P2 |
| Han–Wang, arXiv:2611.09620v1, Theorem 1.1; Tomar, 2026 (both unrefereed) | sharp `L¹` inequality on the cube, also with other `ℓ^q` norms of the gradient | `L¹` only |
| Hariya, arXiv:2604.12462v2, (1.3), (1.4) | improved Beckner inequality for `4/3 ≤ p < 2` | positive functions, `∫f^{p−2}|∇f|²` on the right |
| Lam–Lu–Russanov, arXiv:2604.16791v1, Theorem 1.1 | `‖f‖_q²−‖f‖_p² ≤ (q−p)‖∇f‖_q²`, stated for `1 ≤ p < q` | contains `‖f‖_1`, not `|∫f|`, so says nothing on P1 for sign-changing `φ`. The proof uses Hölder with exponent `q/(q−2)`, so `q > 2`; for `p = 1`, `q ↓ 1` and a smoothed half-line indicator the statement would give `0.347 ≤ 0.159` |
| Arras–Houdré, arXiv:2204.01088, Prop. 2.2; Gao–Junge–Xu–Zhang, arXiv:2610.25277v1; Domelevo et al., arXiv:2606.20289v1; D'Emilio, arXiv:2609.12238v1 | `L^p` Poincaré and Riesz (`∇Δ^{−1/2}`) bounds for `p ≥ 2`, with constants above `1` for `p > 2` | not P1, P2, (Q) |
| `paper/poincare-cube-lp` (this project), Theorem G, Corollary H | P1 for `p` close to `2`, exponent not explicit in the main theorem | P1 is much stronger |

**Verdict.** No source found contains or implies P1 for `p < 4/3` (for all real `φ`) or P2. P1 for `4/3 ≤ p < 2` was not found in print either, apart from this project's result near `p = 2`. Limits: a search cannot prove absence; Ledoux's Saint-Flour notes were not accessible and are known here only through the papers that quote them. By-product (ii) of §1 was not searched for separately.

**The non-negative case is in print.** Let `k = 1/(p−1) ≥ 1`, `H_k` the Hermite function, `R_k ≥ 0` its largest zero, and `M(x,y) = x^pF_k(y/x)`, so that Theorem 1 of the 2017 paper reads `∫M(f,|∇f|)dγ_n ≤ (∫f)^p` for `f ≥ 0`. With `x = sH_k(τ)`, `y = sH_k'(τ)`, `τ > R_k`, one has `M = s^pH_{k+1}(τ)`, and `H_k' = kH_{k−1}`, `H_{k+1} = τH_k−H_k'` and Hermite's equation `H_k''−τH_k'+kH_k = 0` give `M_x = ps^{p−1}τ`, `M_y = −ps^{p−1}`. So `∂_x(M−x^p) = ps^{p−1}(τ−H_k(τ)^{1/k}) ≥ 0`, because `H_k(τ) ≤ τ^k` for `τ > R_k` (the logarithmic derivative of `H_k/τ^k` is `kH_{k−1}'/(τH_k) ≥ 0`, and the quotient tends to `1`). Hence `x^p−M(x,y) ≤ lim_{x↓0}(x^p−M(x,y)) = H_k'(R_k)^{1−p}y^p`, and

    ∫f^p − (∫f)^p ≤ H_k'(R_k)^{1−p} ∫|∇f|^p      (f ≥ 0, 1 < p ≤ 2).

The constant is `0.707, 0.550, 0.396, 0.318` for `p = 3/2, 4/3, 6/5, 8/7` (numerically). So the content of P1 beyond the literature is in functions that change sign, and there the range of `p` is a real restriction (§4).

---

## 6. Remarks on the statements

1. P2 needs (Q) only through `L⁴`; everything else is unconditional. By-products (i), (ii) of §1 could be added to the claim.
2. In P2, `π/2` can be replaced by any bound `K` of `T` from `L^∞(Ω)` to `L^∞(Ω;ℓ²)`: the constant is `K^{4−3p}`. By (1.2), `K ≤ sup_{|v|=1}∫_0^∞(e^{2t}−1)^{−1/2}E|Σ_jv_jδ_j(t)|dt`; an unrefereed 2026 preprint (Tomar) states that this supremum is `(π/2)^{1/2}`. Not used here.
3. "Equivalent dual form": the equivalence is exact for `N = 1` (§2.5); for `N ≥ 2` the passage is Ehrhard's rearrangement (§3), not duality.
4. For P3 the restriction to functions that change sign should be mentioned: for `φ ≥ 0`, P1 is known for all `1 < p ≤ 2`, with better constants.
5. For `q = 8` the ansatz with polynomial `F` did not work numerically (multipliers `(1+cx²)^K`, `K ≤ 2`); the denominator `D` is what makes the certificate exist. For `q = 4, 6` polynomial `F` suffices.

## 7. Files (`code_blind_A/`)

Run in that directory (a few seconds): `python3 verify_exact.py certificate_q8.json` and `python3 verify_symbolic.py certificate_q8.json`. The first needs only the standard library, the second a computer algebra library.

| file | md5 |
|---|---|
| `certificate_q8.json` (used in the proof) | `7d0b5dca785cd06f9ae4eeb48a8dfde5` |
| `certificate_q8_alt.json` | `f36898639efe7e968ac4c67269b0366b` |
| `certificate_q6.json` | `97435f9af07b413aa0f7e4cb175df6f8` |
| `certificate_q4.json` | `964424b8be4cb08ab263704f1e0e84b9` |
| `verify_exact.py` | `5364ee923423e181f60d8ed327b3ddd3` |
| `verify_symbolic.py` | `92d51ef3bc8714634e3ebcd0ef55ee97` |
| `verification_output.txt` | `1ad60e80d0269407fe434931fa9faf8c` |
| `search_certificate.py` (how the certificates were found; not part of the proof) | `aeede73a6085a6706eb77ff79926eb6f` |
| `numerics.py`, `numerics_output.txt` (evidence only) | `76d3d468babf8a3e45953e8329c6fe0b`, `622a692c9c1d524bd868e1f845e17923` |
