Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `cube-poincare-even-exponents` (N205, N207)

Monday 21 December 2026, Pacific time. **Version 1 (15:45 PT), literature section still to be filled in.**

Read: `RULES_BLIND.md`, `blind_statements_A.md`, `targets/ROLES.md`, the problem sheets N205, N206, N207, `paper/poincare-cube-lp/main.tex`. Nothing else in the target folder or in `targets/` was opened, and no git history.

## Verdicts

| claim | verdict | what is proved here |
|---|---|---|
| **P2** (cube, given (Q)) | **VALID** | complete proof, §1; also `c_p = T_p = 1` for `4/3 ≤ p ≤ 2` given (Q) |
| **P1** (Gauss space, all `N`, all `p ∈ [8/7,2]`, and the dual form for `2 ≤ q ≤ 8`) | **VALID** | complete proof, §2–§3; exact rational certificate at `q = 8`, interpolation with `q = 2`, duality, Gaussian rearrangement |
| **P3** (literature) | in progress | §5 |

## Notation

`λ = 2/π`. `q = p' = p/(p−1)`. `γ = γ_1`, `Z` standard normal. All functions are real unless complex values are mentioned.

**Lemma 0 (complexification).** Let `(X,μ)`, `(Y,ν)` be σ-finite measure spaces, `1 ≤ q < ∞`, and let `S` be a linear operator from real `L^q(μ)` to real `L^q(ν)` with `‖Sg‖_q ≤ ‖g‖_q`. Then the same holds for complex `g = g_1 + i g_2`, `Sg = Sg_1 + iSg_2`.

*Proof.* Let `G_1, G_2` be independent standard normal variables and `κ_q = 𝔼|G_1|^q ∈ (0,∞)`. For real `a, b`, `G_1a + G_2b` is a centred normal variable of variance `a²+b²`, so `𝔼_G|G_1a+G_2b|^q = κ_q(a²+b²)^{q/2}`. By Tonelli, `κ_q‖Sg‖_q^q = 𝔼_G‖S(G_1g_1+G_2g_2)‖_q^q ≤ 𝔼_G‖G_1g_1+G_2g_2‖_q^q = κ_q‖g‖_q^q`. ∎

(The scalar range is essential in this proof. For the vector-valued operator `T` on the cube it is applied below to scalar operators `g ↦ v·Tg`.)

---

## 1. Claim P2: the cube, given (Q)

Let `w_S(x) = ∏_{j∈S}x_j`. Then `D_jw_S = 1_{j∈S}w_S`, `Δw_S = |S|w_S`, `D_j` is symmetric in `L²(Ω)` and `D_j² = D_j`.

**Duality identity.** For real `f, g` put `h = Δ^{-1}(g−𝔼g)`. Then `𝔼f(g−𝔼g) = 𝔼 fΔh = Σ_j𝔼 fD_j²h = Σ_j𝔼 D_jf D_jh = 𝔼 ∇f·Tg`, that is

    (1.1)   𝔼 fg = 𝔼f 𝔼g + 𝔼 ∇f·Tg.

**Lemma 1.1 (`L^∞` bound).** For every `g: Ω → ℂ`, every `x ∈ Ω` and every `v ∈ ℝ^n` with `|v| ≤ 1`: `|v·Tg(x)| ≤ (π/2)‖g‖_∞`.

*Proof.* Let `P_t = e^{−tΔ}`, `P_tw_S = e^{−t|S|}w_S`. Since `∫_0^∞e^{−t|S|}dt = 1/|S|` for `S ≠ ∅` and `∇` kills constants, `Tg = ∫_0^∞ ∇P_tg dt` (absolutely convergent, `Ω` is finite). Fix `t > 0` and let `ξ_1,…,ξ_n` be independent with values `±1` and mean `e^{−t}`; put `δ_j = (ξ_j − e^{−t})/(1−e^{−2t})^{1/2}`. The `δ_j` are independent with mean `0` and variance `1`. Claim:

    (1.2)   D_jP_tg(x) = (e^{2t}−1)^{−1/2} 𝔼_ξ[ δ_j g(x_1ξ_1,…,x_nξ_n) ].

By linearity take `g = w_S`. If `j ∉ S`, both sides are `0`. If `j ∈ S`, then `𝔼[δ_jξ_j] = (1−e^{−2t})^{1/2}` and the right side is `(e^{2t}−1)^{−1/2}(1−e^{−2t})^{1/2}e^{−t(|S|−1)}w_S(x) = e^{−t}e^{−t(|S|−1)}w_S(x)`, which is the left side. By (1.2) and Cauchy–Schwarz,
`|v·∇P_tg(x)| ≤ (e^{2t}−1)^{−1/2}‖g‖_∞𝔼|Σ_jv_jδ_j| ≤ (e^{2t}−1)^{−1/2}‖g‖_∞|v|`. Finally `∫_0^∞(e^{2t}−1)^{−1/2}dt = ∫_0^∞ ds/(1+s²) = π/2` with `s = (e^{2t}−1)^{1/2}`. ∎

**Proposition 1.2.** Assume (Q). For every `4 ≤ q < ∞`, every `n` and every real `g` on `Ω`,

    (1.3)   |𝔼g|^q + λ^{q−4} 𝔼|Tg|^q ≤ 𝔼|g|^q ,   λ = 2/π.

*Proof.* `q = 4` is (Q); let `q > 4` and `θ = 1 − 4/q ∈ (0,1)`. Fix the real `g` in (1.3), and put `v(x) = Tg(x)/|Tg(x)|` (`v(x) = 0` if `Tg(x) = 0`). The vector field `v` is now fixed. Let `Y = {*} ∪ Ω` carry the measure `ν = δ_* + P`, `P` the uniform probability, and for `z` in the strip `0 ≤ Re z ≤ 1` and complex `h` on `Ω` let

    S_zh(*) = 𝔼h,     S_zh(x) = λ^z v(x)·Th(x)   (x ∈ Ω).

*Line `Re z = 0`.* `|λ^z| = 1`, so `|S_zh| = |S_0h|`. For real `h`, `‖S_0h‖_{L⁴(ν)}⁴ = |𝔼h|⁴ + 𝔼|v·Th|⁴ ≤ |𝔼h|⁴ + 𝔼|Th|⁴ ≤ 𝔼h⁴` by (Q). `S_0` is a real scalar-valued operator, so by Lemma 0 `‖S_zh‖_{L⁴(ν)} ≤ ‖h‖_4` for complex `h`.

*Line `Re z = 1`.* By Lemma 1.1 `‖S_zh‖_{L^∞(ν)} ≤ max(|𝔼h|, λ·(π/2)‖h‖_∞) ≤ ‖h‖_∞` for complex `h`.

*Three lines.* Normalize `𝔼|g|^q = 1` and let `k` be real on `Y` with `∫|k|^{q'}dν = 1`. With the convention `0^z = 0` put
`g_z = |g|^{(1−z)q/4} sgn g`, `k_z = |k|^{(3+z)q'/4} sgn k`, `Φ(z) = ∫_Y S_z(g_z) k_z dν`.
`Φ` is a finite linear combination of functions `e^{az}`, `a` real, so it is entire and bounded on the strip. On `Re z = 0`: `‖g_z‖_4⁴ = 𝔼|g|^q = 1` and `‖k_z‖_{4/3}^{4/3} = ∫|k|^{q'}dν = 1`, so `|Φ| ≤ 1`. On `Re z = 1`: `‖g_z‖_∞ ≤ 1` and `‖k_z‖_1 = ∫|k|^{q'}dν = 1`, so `|Φ| ≤ 1`. By the three lines theorem `|Φ(θ)| ≤ 1`. Since `(1−θ)q/4 = 1` and `(3+θ)q'/4 = (1−1/q)q' = 1`, `Φ(θ) = ∫_Y S_θg·k dν`. Taking the supremum over `k`, `‖S_θg‖_{L^q(ν)} ≤ 1`, that is `|𝔼g|^q + λ^{θq}𝔼|v·Tg|^q ≤ 1`. Here `v·Tg = |Tg|` and `θq = q−4`. ∎

**Theorem P2.** Assume (Q). For `1 < p ≤ 4/3`, all `n` and all `f: Ω → ℝ`: `𝔼|f|^p − |𝔼f|^p ≤ (π/2)^{4−3p}𝔼|∇f|^p`.

*Proof.* Let `f ≠ 0`, `q = p' ≥ 4`, `g = |f|^{p−1}sgn f`, so `fg = |g|^q = |f|^p`. By (1.1), Hölder in `Ω`, Hölder for two summands, and (1.3),

    𝔼|f|^p = 𝔼f𝔼g + 𝔼∇f·Tg ≤ |𝔼f||𝔼g| + 𝔼[ λ^{−(q−4)/q}|∇f| · λ^{(q−4)/q}|Tg| ]
           ≤ ( |𝔼f|^p + λ^{−(q−4)p/q}𝔼|∇f|^p )^{1/p} ( |𝔼g|^q + λ^{q−4}𝔼|Tg|^q )^{1/q}
           ≤ ( |𝔼f|^p + λ^{−(q−4)p/q}𝔼|∇f|^p )^{1/p} ( 𝔼|f|^p )^{1/q}.

Divide by `(𝔼|f|^p)^{1/q}` and raise to the power `p`. Since `p/q = p−1`, `(q−4)p/q = p − 4(p−1) = 4−3p`. ∎

**Consequences.** `c_p ≥ (2/π)^{4−3p}`. Applying the theorem to `f − 𝔼f` gives `T_p ≥ (2/π)^{4−3p}`. The function `f = x_1` has `𝔼|f|^p = 1`, `𝔼f = 0`, `|∇f| ≡ 1`, so `c_p, T_p ≤ 1`. Hence `c_p, T_p → 1` as `p ↑ 4/3`, and `c_{4/3} = T_{4/3} = 1`.

---

## 2. Claim P1 in one variable

For `g ∈ L²(γ)` with mean `m = ∫g dγ` let `Bg(x) = e^{x²/2}∫_x^∞(g(y)−m)e^{−y²/2}dy` for every `x ∈ ℝ`.

**Theorem 2.1.** For `2 ≤ q ≤ 8` and every real `g ∈ L^q(γ)`: `|m|^q + ∫|Bg|^qdγ ≤ ∫|g|^qdγ`.

### 2.1 The null Lagrangian and the pointwise inequality
For a function `F(x,u)` of class `C¹` (depending also on the parameter `m`) put

    (2.1)   P_F(x,u,w,m) = w^q − u^q − m^q + F_x + F_u·(m + xu − w) − xF     (q even).

**Lemma 2.2.** Let `q` be even, let `F` be `C¹` with `|F|,|F_x|,|F_u| ≤ C(1+|x|+|u|)^C` for each fixed `m`, and suppose `P_F ≥ 0` for all real `x,u,w,m`. Then `|m|^q + ∫|Bg|^qdγ ≤ ∫|g|^qdγ` for all bounded continuous `g`.

*Proof.* Let `u = Bg`. Since `∫(g−m)e^{−y²/2}dy = 0`, also `u(x) = −e^{x²/2}∫_{−∞}^x(g−m)e^{−y²/2}dy`, and `e^{x²/2}∫_{|x|}^∞e^{−y²/2}dy ≤ min((π/2)^{1/2}, 1/|x|)` gives `|u(x)| ≤ 2‖g‖_∞min((π/2)^{1/2},1/|x|)`. `u` is `C¹` with

    (2.2)   u' = xu − (g−m),   that is   g = m + xu − u',

so `u'` is bounded. The function `F(x,u(x))e^{−x²/2}` tends to `0` at `±∞` and its derivative `(F_x + F_uu' − xF)e^{−x²/2}` is integrable, so `∫(F_x+F_uu'−xF)dγ = 0`. Add this to `∫(g^q − u^q − m^q)dγ` and use (2.1) with `w = g(x)`, `u'(x) = m + xu − w`: `∫(g^q−u^q−m^q)dγ = ∫P_F(x,u(x),g(x),m)dγ ≥ 0`. ∎

### 2.2 `q = 2`
`F = xu² + 2mu` gives `P_F = (w−m−xu)² ≥ 0`: with `s = m+xu−w`, `w² − u² − m² + u² + (2xu+2m)s − x²u² − 2mxu = (m+xu)² − m² −2mxu − x²u² + s² = s²`.

### 2.3 `q = 8`: the certificate
**Proposition 2.3.** Let `D = 1 + 4x²` and `F = N/D`, where `N = 8m⁷u·D + Σ_{j=2}^8 b_j(x)u^jm^{8−j}` with

| `j` | `b_j(x)` |
|---|---|
| 2 | `28.39 x³ + 9.21 x` |
| 3 | `44.06 x⁴ + 66.43 x² + 13.67` |
| 4 | `91.05 x⁵ + 315.89 x³ + 42.05 x` |
| 5 | `118.4 x⁶ + 572.53 x⁴ + 221.3 x² + 41.73` |
| 6 | `81.61 x⁷ + 478.27 x⁵ + 330.65 x³ + 85.42 x` |
| 7 | `27.86 x⁸ + 187.07 x⁶ + 196.41 x⁴ + 67.02 x² + 2.5` |
| 8 | `3.74 x⁹ + 27.96 x⁷ + 41.79 x⁵ + 18.44 x³ + 1.42 x` |

(finite decimals, exact rational numbers). Then `P_F ≥ 0` for `q = 8` and all real `x,u,w,m`.

*Proof (computer-assisted, exact arithmetic).* Let `t = w − m`. The file `code_blind_A/certificate_q8.json` contains two lists `z_1` (35 entries), `z_2` (27 entries) of monomials `m^at^bu^ex^d` with `a+b+e = 4`, `b+e ≥ 1`, `d ≤ e+2`, and two symmetric matrices `G_1`, `G_2` with rational entries such that

    (2.3)   D²·P_F = z_1ᵀG_1z_1 + z_2ᵀG_2z_2     (identity of polynomials in m,t,u,x with rational coefficients),
    (2.4)   G_1 and G_2 are positive definite.

Both statements were verified in exact rational arithmetic by two programs that share no code: `verify_exact.py` (own polynomial arithmetic on fractions; exact `LDLᵀ`, all 62 pivots positive) and `verify_sympy.py` (symbolic differentiation of the quotient `F`; all leading principal minors positive integers after clearing denominators). As `D > 0`, `P_F ≥ 0`. ∎

By Lemma 2.2 (`D ≥ 1`, so `F` and its derivatives grow polynomially) Theorem 2.1 holds for `q = 8` and `g` bounded and continuous.

### 2.4 From bounded continuous `g` to `L^q`, and interpolation
Let `q ∈ {2,8}` and `g ∈ L^q(γ)` real. Choose bounded continuous `g_k → g` in `L^q(γ)`. Then `m_k → m`, and for every `x`, `|Bg_k(x)−Bg(x)| ≤ e^{x²/2}∫_ℝ(|g_k−g|+|m_k−m|)e^{−y²/2}dy → 0`. By Fatou's lemma the inequality passes to `g`. So the linear operator

    𝒯g(*) = ∫g dγ,  𝒯g(x) = Bg(x),   𝒯: L^q(γ) → L^q(ν),   ν = δ_* + γ on {*} ∪ ℝ,

is a contraction for `q = 2` and `q = 8` on real functions, hence on complex functions by Lemma 0. By the Riesz–Thorin theorem it is a contraction for `1/q = (1−θ)/2 + θ/8`, `0 ≤ θ ≤ 1`, that is for all `2 ≤ q ≤ 8`. This is Theorem 2.1. ∎

### 2.5 The primal inequality for Lipschitz functions on ℝ
**Proposition 2.4.** Let `8/7 ≤ p ≤ 2` and let `φ: ℝ → ℝ` be Lipschitz. Then `∫|φ|^pdγ − |∫φdγ|^p ≤ ∫|φ'|^pdγ`.

*Proof.* `q = p' ∈ [2,8]`. Let `g = |φ|^{p−1}sgn φ`; `φ` has at most linear growth, so `g ∈ L^q(γ)` and `φg = |g|^q = |φ|^p`. The function `E(x) = Bg(x)e^{−x²/2} = ∫_x^∞(g−m)e^{−y²/2}dy = −∫_{−∞}^x(g−m)e^{−y²/2}dy` is `C¹` with `E' = −(g−m)e^{−x²/2}`, and `|φE| → 0` at `±∞` because `g−m` has at most polynomial growth. Integrating by parts, `∫φ(g−m)dγ = ∫φ'Bg dγ`. So, by Hölder and Theorem 2.1,
`∫|φ|^p = m∫φ + ∫φ'Bg ≤ (|∫φ|^p + ∫|φ'|^p)^{1/p}(|m|^q + ∫|Bg|^q)^{1/q} ≤ (|∫φ|^p+∫|φ'|^p)^{1/p}(∫|φ|^p)^{1/q}` (integrals with respect to `γ`). Divide by `(∫|φ|^p)^{1/q}` if it is not `0`. ∎

**Equivalence in one variable.** Conversely, suppose the primal inequality holds for some `p ∈ (1,2]` and all Lipschitz `φ` on `ℝ`. Let `g` be bounded and continuous, `c ∈ ℝ` and `v` bounded and measurable, and let `φ` be Lipschitz with `φ' = v` and `∫φdγ = c`. Then `cm + ∫vBg dγ = ∫φg dγ ≤ ‖φ‖_p‖g‖_q ≤ (|c|^p+∫|v|^p)^{1/p}‖g‖_q`; the supremum over `(c,v)` gives `|m|^q+∫|Bg|^q ≤ ∫|g|^q`. So the two forms are equivalent for `N = 1`.

---

## 3. Claim P1 in every dimension

**Imported theorem (Gaussian isoperimetric inequality, Sudakov–Tsirel'son 1974, Borell 1975).** Let `𝒩(s) = γ((−∞,s])`. If `A ⊂ ℝ^N` is Borel, `γ_N(A) = 𝒩(a)` with `a ∈ [−∞,∞]`, and `r > 0`, then the open neighbourhood `A_r = {x: dist(x,A) < r}` satisfies `γ_N(A_r) ≥ 𝒩(a+r)`.

For `φ: ℝ^N → ℝ` measurable let `φ^♯(s) = inf{t ∈ ℝ: γ_N(φ>t) ≤ 1−𝒩(s)}`, `s ∈ ℝ`. It is nondecreasing, and `φ^♯(s) > t` if and only if `γ_N(φ>t) > 1−𝒩(s)`; so `γ(φ^♯>t) = γ_N(φ>t)` for all `t`, and `φ^♯` has the same law as `φ`.

**Proposition 3.1 (Ehrhard, for Lipschitz functions).** Let `φ: ℝ^N → ℝ` be Lipschitz with constant `L` and `1 < p < ∞`. Then `φ^♯` is Lipschitz with constant `L` and `∫|(φ^♯)'|^pdγ ≤ ∫|∇φ|^pdγ_N`.

This is the reduction used in `paper/poincare-cube-lp/main.tex`, Theorem 7.1 (`thm:ehrhard`). The following proof is self-contained apart from the isoperimetric inequality and Rademacher's theorem.

*Proof.* *(a) `φ^♯` is `L`-Lipschitz.* Let `r > 0` and `t < φ^♯(s+r)`. Then `γ_N(φ>t) > 1−𝒩(s+r) = 𝒩(−s−r)`, and `{φ > t−Lr} ⊇ {φ>t}_r`, so `γ_N(φ>t−Lr) > 𝒩(−s) = 1−𝒩(s)`, that is `φ^♯(s) > t−Lr`. Let `t ↑ φ^♯(s+r)`: `φ^♯(s+r) ≤ φ^♯(s)+Lr`.

*(b) The `L¹` inequality.* For bounded Lipschitz `f` on `ℝ^N`: `∫(f^♯)'dγ ≤ ∫|∇f|dγ_N`. Let `Q_rf(x) = sup_{|y−x|<r}f(y)`. Then `{Q_rf>t} = {f>t}_r`, so `γ_N(Q_rf>t) ≥ 𝒩(𝒩^{−1}(γ_N(f>t))+r)`. The set `{f^♯>t}` is a half-line `(s_t,∞)` or `[s_t,∞)`, `s_t ∈ [−∞,∞]`, of measure `𝒩(−s_t) = γ_N(f>t)`, and `{s: f^♯(s+r)>t}` has measure `𝒩(−s_t+r)`. So `γ_N(Q_rf>t) ≥ γ(f^♯(·+r)>t)` for all `t`, and since `f` is bounded, `∫Q_rf dγ_N ≥ ∫f^♯(s+r)dγ(s)`. Subtracting `∫f dγ_N = ∫f^♯dγ`,

    ∫ (Q_rf−f)/r dγ_N ≥ ∫ (f^♯(s+r)−f^♯(s))/r dγ(s).

Both integrands lie between `0` and the Lipschitz constant. As `r ↓ 0` the left one tends to `|∇f(x)|` at every point of differentiability of `f`, hence a.e. by Rademacher's theorem, and the right one to `(f^♯)'(s)` a.e. Dominated convergence gives the claim.

*(c) Localization on level sets.* Let `h = φ^♯` and let `ν_1(A) = ∫_{φ∈A}|∇φ|dγ_N`, `ν_2(A) = ∫_{h∈A}h'dγ` for Borel `A ⊂ ℝ`; these are finite measures. For `a < b` let `f = min(max(φ,a),b)`. Then `f^♯ = min(max(h,a),b)` (both are continuous, nondecreasing and have the law of `f`), `∇f = 1_{a<φ<b}∇φ` a.e. and `(f^♯)' = 1_{a<h<b}h'` a.e. By (b), `ν_2((a,b)) ≤ ν_1((a,b))`. Hence `ν_2(O) ≤ ν_1(O)` for open `O` (countable disjoint unions of intervals, monotone limits for unbounded intervals), and `ν_2 ≤ ν_1` on Borel sets by outer regularity. So `∫ψdν_2 ≤ ∫ψdν_1` for Borel `ψ ≥ 0`.

*(d) `h'` is a function of `h`.* The set `T_0` of `t` for which `h^{−1}(t)` contains an open interval is countable. For `t ∈ h(ℝ)∖T_0`, `h^{−1}(t)` is one point `σ(t)`; `σ` is increasing, hence Borel. Let `k(t) = limsup_{i→∞} i(h(σ(t)+1/i)−h(σ(t)))` for such `t` and `k(t) = 0` for all other `t`. `k` is Borel with values in `[0,L]`, and `h'(s) = k(h(s))` for a.e. `s`: in the interior of `h^{−1}(t)`, `t ∈ T_0`, both sides are `0`; the endpoints of these countably many intervals form a null set; for other `s`, `σ(h(s)) = s` and the equality holds if `h` is differentiable at `s`.

*(e) Conclusion.* By (c), (d), Hölder's inequality and equimeasurability,

    ∫(h')^pdγ = ∫k^{p−1}dν_2 ≤ ∫k^{p−1}dν_1 = ∫k(φ)^{p−1}|∇φ|dγ_N ≤ (∫k(φ)^pdγ_N)^{1/p'}(∫|∇φ|^pdγ_N)^{1/p}
             = (∫(h')^pdγ)^{1/p'}(∫|∇φ|^pdγ_N)^{1/p},

and `∫(h')^pdγ ≤ L^p < ∞`. ∎

**Theorem P1.** For `8/7 ≤ p ≤ 2`, `N ≥ 1` and `φ ∈ W^{1,p}(γ_N)`: `∫|φ|^pdγ_N − |∫φdγ_N|^p ≤ ∫|∇φ|^pdγ_N`.

*Proof.* For Lipschitz `φ`: `φ^♯` is Lipschitz with the law of `φ`, so by Propositions 2.4 and 3.1
`∫|φ|^pdγ_N − |∫φdγ_N|^p = ∫|φ^♯|^pdγ − |∫φ^♯dγ|^p ≤ ∫|(φ^♯)'|^pdγ ≤ ∫|∇φ|^pdγ_N`.
For general `φ`, `C_c^∞(ℝ^N)` is dense in `W^{1,p}(γ_N)` (multiply by `χ(x/R)`; `R^{-1}φ∇χ(x/R) → 0` in `L^p(γ_N)`; then mollify, the density of `γ_N` being bounded above and below on balls), and both sides are continuous for the norm of `W^{1,p}(γ_N)`. ∎

---

## 4. Checks
(to be completed)

## 5. Claim P3: literature
(in progress)
