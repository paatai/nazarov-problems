Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): sharp classes, linear version, and the role of the operator A

Read: `blind_statements_A2.md`, `blind_statements_A.md`, `blind_reconstruction_A.md` (called [R1] below), `targets/ROLES.md`, the common rules, published literature. No other file of the project was opened.

| Claim | Verdict | Where |
|---|---|---|
| Theorem 5 (every class that is not quasi-analytic) | **VALID**, complete proof | Sections 1–3 |
| Theorem 5, consequence ("if and only if") | **VALID**; the quoted fact is also proved here | Section 3, Appendix |
| Theorem 6(a) (few eigenvalues per scale: BU holds) | **VALID**, complete proof; only `D²G` bounded is needed, `C_γ` can be absolute | Section 4 |
| Theorem 7 (many eigenvalues per scale: BU fails) | **VALID**, complete proof, `q_γ = 1 + cγ` | Section 5 |
| Theorem 9 (linear version, forms that are not symmetric) | **VALID**, complete proof | Section 6 |
| Theorem 6(b) (gaps) | **VALID**, complete proof; works for every `γ < 1` | Section 7 |
| Remark 8 | **VALID**, complete proof | Section 8 |

No correction to the statements is needed. Sections 9 and 10: literature, checks, points of least certainty. Version of December 22, 2026, 00:12 PT.

**Routes in brief.** *Theorem 5:* blocks as in [R1], but all cut-offs are holomorphic (error functions of `Λ^{1/2}sinh(w−p)` in a new time variable `w`, `t = t(w)`), all blocks are alive for all times before `t_*`, and the coupling is one rank-one operator `Q = f⊗ℓ/⟨ℓ,e⟩`, where `ℓ` is glued from adjoint solutions of the blocks.
Cauchy's estimate gives `‖Q^{(l)}‖ ≤ l!(C/T_k)^le^{−cN_kT_k}` at scale `N_k`, and `T_k = max(1/λ_{[q^{k/2}]},q^{−k/4})`, `λ_l = M_l/(lM_{l−1})`, is summable exactly because `ΣM_{l−1}/M_l < ∞`.
*Theorem 6(a):* the probability measures `μ_r ∝ e^{2rt}‖e(t)‖²dt` have barycentres `s(r)` with `s' = 2Var(μ_r)`; if `s` moves by less than `e^{−CN_k}` for `r ∈ [2^k,(3/2)2^k]`, then some `μ_r` is concentrated where `P(t)` is almost constant, against the bound `e^{C(N_k+1)}` for the resolvent with constant `P` on most lines `Re λ = r`.
*Theorem 7:* blocks `ε(S+ρ_k(t)^{n_k}E)` with a nilpotent shift `S` and an exact solution whose decay rate increases; `A` not scalar is absorbed in `P`; a clock is made inside `H`. *Theorem 9:* one-sided regularity up to `t = T` in the class `C{M}`, and Theorem 5. *Theorem 6(b):* a monotone quadratic form. *Remark 8:* log-convexity.

## 0. Conventions

`|·|`, `‖·‖` are Hilbert space norms or operator norms. On complexifications `⟨·,·⟩` in Sections 1–3 is the **bilinear** extension of the real inner product (so pairings of holomorphic functions are holomorphic); norms are Hermitian. `C(l,i)` is the binomial coefficient; `C` alone is a constant.
For a weight sequence `M` put `m_l := M_l/l!` (`m_0 = 1`, log-convex) and `λ_l := m_l/m_{l−1}` (`l ≥ 1`), a non-decreasing positive sequence, `M_{l−1}/M_l = 1/(lλ_l)`. We use

    (W1) m_i m_j ≤ m_{i+j};      (W2) m_j ≤ ϰ^l m_l for 0 ≤ j ≤ l, with ϰ := max(1, 1/m_1);
    (W3) if k_1,…,k_j ≥ 1 and k_1+…+k_j = l, then m_j m_{k_1}⋯m_{k_j} ≤ m_1^j m_l.

(W1): log-convexity and `m_0 = 1`. (W2): `m_l ≥ m_jλ_1^{l−j}`. (W3): divide by `λ_1^j`; the left side becomes the product of `λ_p` over the multiset `{1..j} ∪ ∪_i{2..k_i}`, which has `l` elements, and the product of `λ_1,…,λ_l` is on the right. For `1 ≤ r ≤ l` the multiset has at least `r` elements `≤ r`:
clear if `r ≤ j`; if `r > j` their number is `j + Σ_i(min(k_i,r)−1)`, which is `≥ j+r−1` if some `k_i ≥ r`, and is `l` otherwise. So its `r`-th smallest element is `≤ r`, and `λ` is non-decreasing.

Consequences: products of functions of class `C{M}` are of class `C{M}` (Leibniz and (W1)). If `ΣM_{l−1}/M_l < ∞` there is `h ∈ C^∞(R)`, `h = 0` on `(−∞,0]`, `h = 1` on `[1,∞)`, `0 ≤ h ≤ 1`, `|h^{(l)}| ≤ C^{l+1}M_l`:
let `s := (Σ_{l≥1}M_{l−1}/M_l)^{-1}`, `a_j := sM_j/M_{j+1}` (`j ≥ 0`, non-increasing, sum 1), `u := H_{a_0}*H_{a_1}*…` with `H_a := a^{-1}1_{[0,a]}`. By [H1, Theorem 1.3.5] `u ∈ C_c^∞`, `supp u ⊂ [0,1]`, `∫u = 1`, `|u^{(l)}| ≤ 2^l/(a_0⋯a_l) = 2^ls^{−l−1}M_{l+1}`; take `h(x) := ∫_{−∞}^x u`.

## 1. The time change

Let `γ ∈ (0,1/4]` and let `M` be a weight sequence with `ΣM_{l−1}/M_l < ∞`. Fix

    ε := γ/4 ≤ 1/16,   θ := 3ε/5 < 0.04,   q := 1+θ,   β := θ/8,   ω(s) := sup_{l≥0} log(s^l/m_l)   (s > 0).

So `s^l ≤ m_l e^{ω(s)}`; `ω` is non-decreasing and finite, because `λ_l → ∞` (otherwise `Σ1/(lλ_l) = ∞`), and `ω(s) = Σ_{i: λ_i<s} log(s/λ_i)`.

**Why not cut-offs with compact support in a window.** In [R1] block `k` is switched on and off in windows of width `w_k`, `Σw_k < ∞`, by cut-offs that vanish outside the window, and the coupling has size `e^{−cN_kw_k}`, `N_k` geometric. If such a coupling is in `C{M}`, then by Bang's form of the Denjoy–Carleman theorem [B, Theorem I]
`w_k ≥ cΣ_{l>CN_k}M_{l−1}/M_l`, and summation over `k` would need `Σ(log l)M_{l−1}/M_l < ∞`. To reach all classes, the couplings must not vanish between the windows. So we use holomorphic cut-offs, and *all blocks are alive for all times before `t_*`*. (This paragraph is motivation only.)

**Lemma 1.** There is a function `T`, holomorphic in `{|Im w| < 1}`, positive on `R`, such that

    (T1) T(x') ≤ e^{β|x−x'|}T(x) for real x, x';    |T'(x+iy)| ≤ 2βT(x) for |y| < 1;
    (T2) ∫_{−1}^∞ T dx < ∞;      inf_{x≥−1} q^{x/2}T(x) > 0;
    (T3) for every ĉ > 0 there is N_* with ω(1/T(x)) ≤ ĉN_0q^xT(x) for all x ≥ −1 and N_0 ≥ N_*.

*Proof.* Let `h(k) := ⌊q^{k/2}⌋ ≥ 1`, `T_k^0 := max(1/λ_{h(k)}, q^{−k/4})` (`k ≥ 0`), `T(w) := cosh β · Σ_{k≥0} T_k^0/cosh(β(w−k))`.

*Summability.* For large `k` the interval `(q^{(k−1)/2}, q^{k/2}]` contains at least `½(1−q^{−1/2})q^{k/2}` integers `i`; they satisfy `i ≤ h(k)`, so `1/λ_i ≥ 1/λ_{h(k)}`. So `1/λ_{h(k)} ≤ 2(1−q^{−1/2})^{-1}Σ_{q^{(k−1)/2}<i≤q^{k/2}} 1/(iλ_i)`. The intervals are disjoint, hence `Σ_kT_k^0 < ∞`.

*(T1).* `|cosh(a+ib)|² = sinh²a+cos²b ≥ cosh²a cos²b` and `|sinh(a+ib)|² = sinh²a+sin²b ≤ |cosh(a+ib)|²` for `|b| ≤ π/4`. So the series converges locally uniformly in the strip, and each term has a derivative of modulus at most `β` times its own modulus, which is at most `β/cos β` times its value at `x = Re w`.
*(T2).* `∫_R dx/cosh(βx) = π/β`. For `x ∈ [k,k+1]`, and for `k = 0` also for `x ∈ [−1,0]`, we have `T(x) ≥ T_k^0 ≥ q^{−k/4}`.
*(T3).* For the same `x`: if `λ_i < 1/T_k^0 = min(λ_{h(k)}, q^{k/4})`, then `i < h(k) ≤ q^{k/2}`. So `ω(1/T(x)) ≤ ω(1/T_k^0) ≤ q^{k/2}(¼k log q + log⁺(1/λ_1))`, while `N_0q^xT(x) ≥ N_0q^{−1}q^{3k/4}`. ∎

Let `t(w) := ∫_0^w T`, `t_k := t(k)`, `τ_k := t_{k+1}−t_k`, `t_* := ∫_0^∞T < ∞`. On `[−1,∞)` the function `t(·)` is an increasing diffeomorphism onto `[t(−1), t_*)`. From (T1), for integers `m ≥ 0`, `|w−m| ≤ 1`, `|Im w| < 1`, and for `k ≥ 0`,

    t(w) − t_m = T(m)(w−m)(1+κ),  |κ| ≤ 3β|w−m|;       e^{−β} ≤ τ_k/T(k) ≤ e^{β}.                              (1.1)

## 2. Theorem 5, the linear equation

Constants are fixed in this order: `δ := 1/250`; `K := 10^5` (any larger number would do); then `c ∈ (0, δ/100]` with `40Kc² ≤ εδ`; then `N_0`, large depending on everything before and on `T`. `C` is a constant that does not depend on `N_0`, on the indices and on `w`. Let `Σ_c := {w : |Im w| < c, Re w > −1/2}`.

### 2.1. Blocks

`J`, `y(σ) = e^{σJ}(1,0)^T = (cos σ, ½ sin σ)^T`, `y_± = y(±π/4)` are as in [R1, Section 1]: `J = [0 −2; ½ 0]`, `J² = −I`, `‖J‖ = 2`, `|y_±|² = 5/8`, and `⟨Jy_±,y_±⟩ = ∓(3/5)|y_±|²` (because `⟨Jy,y⟩ = −(3/2)y_1y_2`).

**Lemma 2.** For `ξ ∈ C`, `|ξ| ≤ 1/4`: `|e^{ξJ}y_±| ≤ |y_±| exp(∓(3/5)Re ξ + 9|ξ|²)` and `|e^{−ξJ^T}y_±| ≤ |y_±| exp(±(3/5)Re ξ + 9|ξ|²)`.

*Proof.* Let `X = J` or `X = −J^T`, and let `y` be a real unit vector. `|e^{ξX}y − y − ξXy| ≤ ½(2|ξ|)²e^{2|ξ|} ≤ 3.3|ξ|²`. `|y+ξXy|² = 1+2Re ξ⟨Xy,y⟩+|ξ|²|Xy|² ≤ exp(2Re ξ⟨Xy,y⟩+4|ξ|²)`, and `|y+ξXy| ≥ 1/2`. So `|e^{ξX}y| ≤ |y+ξXy|(1+6.6|ξ|²) ≤ exp(Re ξ⟨Xy,y⟩ + 9|ξ|²)`. ∎

For `k ≥ 0` let `N_k := N_0q^k`, `Γ_k := N_kT(k)`. By (T1), (T2)

    1+θ/2 ≤ qe^{−β} ≤ Γ_{k+1}/Γ_k ≤ qe^{β} ≤ 1.05,        Γ_0 → ∞ as N_0 → ∞.                                     (2.1)

Let `n_k := ⌈2εN_kτ_k/π⌉`, `ε_k := πn_k/(2N_kτ_k)`, `α_k := ε_kN_k/n_k = π/(2τ_k)`. For large `N_0` we have `ε ≤ ε_k ≤ 1.01ε`. Let `V_k := (R²)^{⊗n_k}`, `H := ⊕_kV_k ≅ ℓ²`, `A := ⊕N_k^{−1}I_{V_k}` (bounded, injective, positive, self-adjoint),

    P_0 := ⊕P_{0,k},   P_{0,k} := (ε_k/n_k)Σ_iJ^{(i)},     ‖P_0‖ ≤ 2.02ε < 0.13,

where `J^{(i)}` acts as `J` on the `i`-th tensor factor. For `z ∈ C` let

    u_k(z)   := e^{−N_k(z−t_k)} ( y(−π/4+α_k(z−t_k)) )^{⊗n_k},
    v_k^−(z) := e^{N_k(z−t_k)} ( e^{−α_k(z−t_k)J^T}y_−/|y_−|² )^{⊗n_k},      v_k^+(z) := e^{N_k(z−t_k)} ( e^{−α_k(z−t_{k+1})J^T}y_+/|y_+|² )^{⊗n_k}.

These are entire functions, `u_k' = −N_k(I−P_{0,k})u_k`, `(v_k^±)' = N_k(I−P_{0,k}^T)v_k^±`. So `⟨v_k^±,u_k⟩` is constant, and

    ⟨v_k^±(z), u_k(z)⟩ = 1  for all z ∈ C;    ‖v_k^−(t_k)‖ = ‖u_k(t_k)‖^{-1},    ‖v_k^+(t_{k+1})‖ = ‖u_k(t_{k+1})‖^{-1}.     (2.2)

(Look at `z = t_k` and `z = t_{k+1}`, where `u_k` equals `y_−^{⊗n_k}` and `e^{−N_kτ_k}y_+^{⊗n_k}`.) This is the reason for using adjoint solutions: *the pairing never vanishes, so there are no poles.* As `‖I−P_{0,k}‖ ≤ 1.13`,

    ‖u_k(z)‖ ≤ e^{2N_k|z−z'|}‖u_k(z')‖,   ‖v_k^±(z)‖ ≤ e^{2N_k|z−z'|}‖v_k^±(z')‖   (z, z' ∈ C);     −1.2N_k ≤ (log‖u_k(t)‖)' ≤ −0.8N_k  (t ∈ R).   (2.3)

Let `c_0 := 1`, `c_{k+1}‖u_{k+1}(t_{k+1})‖ := c_k‖u_k(t_{k+1})‖`, `D_k := c_k‖u_k(t_k)‖`. So `D_{k+1} = c_k‖u_k(t_{k+1})‖` and `−1.2N_kτ_k ≤ log(D_{k+1}/D_k) ≤ −0.8N_kτ_k`.

**Lemma 3 (the gain).** Let `m ≥ 1`, `z = t_m+ζ`, `0 < |Re ζ| ≤ 1.6δT(m)`, `|Im ζ| ≤ 0.1|Re ζ|`. If `Re ζ < 0`, then `X := (c_m/c_{m−1})‖u_m(z)‖‖v_{m−1}^+(z)‖ ≤ exp(−0.4εN_m|Re ζ|)`. If `Re ζ > 0`, then `Y := (c_{m−1}/c_m)‖u_{m−1}(z)‖‖v_m^−(z)‖ ≤ exp(−0.4εN_m|Re ζ|)`.

*Proof.* At `ζ = 0` both are 1 by (2.2) and the normalization. By Lemma 2 (`α_m|ζ|, α_{m−1}|ζ| ≤ 1/4` by (1.1)) and `n_kα_k = ε_kN_k`,

    log X ≤ −(N_m−N_{m−1})Re ζ + (3/5)(ε_mN_m+ε_{m−1}N_{m−1})Re ζ + 9(ε_mN_mα_m+ε_{m−1}N_{m−1}α_{m−1})|ζ|²,
    log Y ≤ +(N_m−N_{m−1})Re ζ − (3/5)(ε_mN_m+ε_{m−1}N_{m−1})Re ζ + 9(ε_mN_mα_m+ε_{m−1}N_{m−1}α_{m−1})|ζ|².

As `ε_k ≥ ε`, `(3/5)ε = θ`, `N_m = (1+θ)N_{m−1}`, we have `(3/5)(ε_mN_m+ε_{m−1}N_{m−1}) − (N_m−N_{m−1}) ≥ N_{m−1}(θ(1+θ)+θ−θ) = θN_m = 0.6εN_m`. By (1.1) `α_m, α_{m−1} ≤ 1.01·π/(2T(m))`, so the last term is at most `29εN_m|ζ|²/T(m) ≤ 29·1.01·1.6δ·εN_m|Re ζ| ≤ 0.19εN_m|Re ζ|`. ∎

### 2.2. Holomorphic cut-offs

Let `𝓔(W) := π^{−1/2}∫_{−∞}^W e^{−s²}ds` (entire), and for `p ∈ R`, `Λ ≥ 2` let `E_{p,Λ}(w) := 𝓔(Λ^{1/2} sinh(w−p))`.

**Lemma 4.** Let `|Im w| ≤ c`, `r := Re w − p`. Then

    (E1)  |E_{p,Λ}(w)| ≤ e^{−Λ(½sinh²r − c²)} if r ≤ 0;   |1−E_{p,Λ}(w)| ≤ e^{−Λ(½sinh²r − c²)} if r ≥ 0;   |E_{p,Λ}|, |1−E_{p,Λ}| ≤ 2e^{Λc²} always;
    (E2)  |E_{p,Λ}'(w)| ≤ Λ^{1/2} e^{−Λ(¼sinh²r − c²)} always.

*Proof.* For `Re W ≤ 0`, integration along the horizontal line gives `|𝓔(W)| ≤ e^{(Im W)²}·½e^{−(Re W)²} = ½e^{−Re W²}`; and `1−𝓔(W) = 𝓔(−W)`. Let `W = Λ^{1/2}sinh(r+iy)`, `|y| ≤ c`. Then `Re W` has the sign of `r` and `Re W² = Λ(sinh²r cos²y − cosh²r sin²y) = Λ(sinh²r cos 2y − sin²y) ≥ Λ(½sinh²r − c²)`. This gives (E1).
`|E'| = π^{−1/2}Λ^{1/2}|cosh(r+iy)|e^{−Re W²}` and `|cosh(r+iy)| ≤ cosh r ≤ e^{½sinh²r} ≤ e^{¼Λsinh²r}`. ∎

The growth `e^{Λ sinh²}` (and not only a Gaussian) is needed, because the blocks `k` must be damped against exponentials `exp(CΣ_{l=k}^mN_lτ_l)`. Let `Λ_k := KΓ_k`; so `Λ_k ≤ Λ_{k+1} ≤ 1.05Λ_k`, and `Λ_0` is large. Put

    a_0 := 1,  a_k := E_{k−δ,Λ_k} (k ≥ 1);      b_k := 1 − E_{k+1+δ,Λ_{k+1}} (k ≥ 0);      χ_k := a_kb_k;
    G_0 := 1,  G_k := E_{k,Λ_k} (k ≥ 1);        H_k := E_{k+1/2,Λ_k} (k ≥ 0);              g_k^− := G_k − H_k,   g_k^+ := H_k − G_{k+1}.

So block `k` is switched on at `w ≈ k−δ` and off at `w ≈ k+1+δ`, and `Σ_k(g_k^−+g_k^+) = 1` (telescoping sum, `G_k(w) → 0` as `k → ∞`).

### 2.3. The solution and the operator Q

For `w ∈ Σ_c` let (`u_k`, `v_k^±` are taken at `t(w)`)

    e(w) := Σ_kχ_kc_kN_ku_k,      f(w) := T(w)^{−1}Σ_kχ_k'c_ku_k,      ℓ(w) := Σ_k(g_k^−v_k^−+g_k^+v_k^+)/(c_kN_k),
    S(w) := ⟨ℓ(w),e(w)⟩ = Σ_k(g_k^−+g_k^+)χ_k,        Q(w)x := S(w)^{−1}⟨ℓ(w),x⟩f(w).                               (2.4)

(For `S` we used (2.2).) By 2.4 the series converge locally uniformly and `S ≠ 0`; so all these functions are holomorphic in `Σ_c`, and real for real `w`. For real `w` we have `d/dt = T(w)^{−1}d/dw`, `Ae = Σχ_kc_ku_k`, and

    (Ae)' = f − Σ_kχ_kc_kN_k(I−P_{0,k})u_k = f − (I−P_0)e,       Qe = f,       so   (Ae)' = −(I − P_0 − Q)e.              (2.5)

### 2.4. Estimates in the strip

Fix `w = x+iy ∈ Σ_c`, let `m ≥ 0` be an integer with `|x−m| ≤ 1/2`, `ξ := x−m`, `η_j := (j+1)2^j`, and

    U_k := c_k‖u_k(t(w))‖/D_m,      V_k^± := D_m‖v_k^±(t(w))‖/c_k,      A_k := |χ_k'(w)|U_k,      B_i := (|g_i^−|V_i^−+|g_i^+|V_i^+)/N_i.

Then `‖f‖ ≤ |T(w)|^{−1}D_mΣA_k`, `‖ℓ‖ ≤ D_m^{−1}ΣB_i`, and therefore

    ‖Q(w)‖ ≤ |S(w)|^{−1}|T(w)|^{−1} (Σ_kA_k)(Σ_iB_i).                                                                  (2.6)

**(i) The solutions.** With `j := |k−m|`,

    U_k, V_k^± ≤ exp(7η_jΓ_k);         U_m, V_m^−, U_{m−1}, V_{m−1}^+ ≤ exp(2.05Γ_m(|ξ|+c)).                              (2.7)

*Proof.* The second claim: these four quantities equal 1 at `t_m`; use (2.3) and `|t(w)−t_m| ≤ 1.01T(m)(|ξ|+c)`. For the first claim note that by (T1)
`|t(w)−t_k| ≤ (0.11+|x−k|)e^{β(j+1)}T(k) ≤ (j+1)2^jT(k)`, `|t(w)−t_{k+1}| ≤ (0.11+j+3/2)e^{β(j+2)}T(k) ≤ (j+2)2^jT(k)`, and `N_lτ_l ≤ 1.01Γ_l`.
Let `k ≥ m`. By (2.2), (2.3): `U_k ≤ (D_k/D_m)e^{2N_k|t(w)−t_k|}` with `D_k ≤ D_m`; `V_k^− ≤ (D_m/D_k)e^{2N_k|t(w)−t_k|}`, `V_k^+ ≤ (D_m/D_{k+1})e^{2N_k|t(w)−t_{k+1}|}` with `D_m/D_{k+1} ≤ exp(1.2Σ_{l=m}^kN_lτ_l) ≤ exp(1.3(j+1)Γ_k)`. All exponents are at most `(1.3(j+1)+2(j+2)2^j)Γ_k ≤ 6η_jΓ_k`.
Let `k ≤ m−1`. Then `U_k ≤ (D_{k+1}/D_m)e^{2N_k|t(w)−t_{k+1}|}` with `D_{k+1}/D_m ≤ exp(1.2Σ_{l=k+1}^{m−1}N_lτ_l) ≤ exp(1.3(j−1)1.05^{j−1}Γ_k)`, while `D_m/D_k, D_m/D_{k+1} ≤ 1` for `V_k^±`. All exponents are at most `6η_jΓ_k`. ∎

**(ii) Far cut-offs.** Call `k` *far* if `k ≥ m+1` or `k ≤ m−2`. Since `sinh²(0.49) > 0.26`, `sinh(r+1) ≥ e·sinh r`, and `η_1/50 = 0.08`, `η_2/50 = 0.24`, `η_{j+1} ≤ 3η_j`, we have `sinh²r ≥ η_j/50` if `|r| ≥ j−0.51`, `j ≥ 1`, and if `|r| ≥ j−1.51`, `j ≥ 2`. By Lemma 4 (and `c² ≤ 1/400`)

    k ≥ m+1:   |a_k|, Λ_k^{−1/2}|a_k'|, ½|g_k^±| ≤ e^{−Λ_kη_j/400};         k ≤ m−2:   |b_k|, Λ_{k+1}^{−1/2}|b_k'|, ½|g_k^±| ≤ e^{−Λ_kη_j/400}.      (2.8)

(For `k ≥ m+1` the centres `k−δ, k, k+½, k+1` are at distance at least `j−0.51` to the right of `x`. For `k ≤ m−2` write `g_k^− = (1−H_k)−(1−G_k)`, `g_k^+ = (1−G_{k+1})−(1−H_k)`; the centres `k+1+δ, k, k+½, k+1` are at distance at least `j−1.51` to the left of `x`.)
All other factors are bounded by `2e^{Λc²}`, resp. `Λ^{1/2}e^{Λc²}`, with `Λ ∈ {Λ_k, Λ_{k+1}}`. With (2.7) and `7Γ_k = 7Λ_k/K`, `2c² ≤ 10^{−4}`, we get for far `k`, `i` (`j = |k−m|`, resp. `|i−m|`)

    A_k ≤ 4Λ_k^{1/2}e^{−Λ_kη_j/500} ≤ 30e^{−Λ_kη_j/1000},        B_i ≤ (4/N_i)e^{−Λ_iη_j/500}.                          (2.9)

For far `k` we have `η_jΓ_k ≥ 2(j+1)Γ_m` (if `k ≥ m+1` because `Γ_k ≥ Γ_m`; if `k ≤ m−2` because `Γ_k ≥ 1.05^{−j}Γ_m` and `(2/1.05)^j ≥ 2`), and `1/N_i ≤ 1.04^j/N_m`. So the sum of all far `A_k` is at most `100e^{−Λ_m/250}`, the sum of all far `B_i` is at most `(20/N_m)e^{−Λ_m/250}`.
For the indices that are not far, `A_k ≤ 5Λ_m^{1/2}e^{29Γ_m}` and `B_i ≤ (9/N_m)e^{29Γ_m}`. Since `29Γ_m = 29Λ_m/K`, the products `A_kB_i` with at least one far index contribute to (2.6) at most

    (C/N_m) e^{−Λ_m/300}.                                                                                                 (2.10)

(These bounds also give the locally uniform convergence in (2.4).)

**(iii) Near products.** Let `k, i ∈ {m−1, m}` (only `k = i = 0` if `m = 0`). Write `Prod ≼ E` if `Prod ≤ C(Λ_m/N_m)e^{EΓ_m}`. We claim `A_kB_i ≼ −0.09εδ`.

*The terms `a_mb_m'` and `a_{m−1}'b_{m−1}`.* Their centres `m+1+δ`, `m−1−δ` have distance at least 1/2 from `x`, `¼sinh²(½) ≥ 1/15`. With the crude bounds `e^{28Γ_m}` from (2.7) they give products `≼ −K/20+60`. For `m = 0` there is no other term (`a_0' = 0`). Let `m ≥ 1`.

*The terms with `a_m'b_m` (centre `m−δ`), belonging to `A_m`.* By (E2), `sinh²r ≥ r²`: `|a_m'| ≤ Λ_m^{1/2}exp(−KΓ_m(¼(ξ+δ)²−c²))`. The terms `c²` of the three cut-off factors add up to at most `4Kc²Γ_m`.

* With `g_m^−`, solutions `U_mV_m^− ≤ exp(4.1Γ_m(|ξ|+c))`. If `ξ ≤ 0`, then `|g_m^−| ≤ |G_m|+|H_m| ≤ 2exp(−KΓ_m(½ξ²−c²))`, and `¼(ξ+δ)²+½ξ² ≥ δ²/12+ξ²/4` (the difference is `½ξ²+½ξδ+δ²/6 ≥ 0`). If `ξ ≥ 0`, then `¼(ξ+δ)² ≥ δ²/12+ξ²/4`. So in both cases the product is
  `≼ −K(δ²/12+ξ²/4)+4Kc²+4.1(|ξ|+c) ≤ −Kδ²/12+17/K+4Kc²+4.1c ≤ −0.1`, because `4.1|ξ| ≤ Kξ²/4+17/K` and `Kδ² = 1.6`.
* With `g_{m−1}^−` (`= (1−H_{m−1})−(1−G_{m−1})`, centre `m−½`, `Λ_{m−1} ≥ Λ_m/1.05`): `¼(ξ+δ)²+0.47(ξ+½)² ≥ 0.04`; the product is `≼ −0.04K+4Kc²+56`.
* With `g_m^+` (`= H_m−G_{m+1}`, centre `m+½`): `¼(ξ+δ)²+½(½−ξ)² ≥ 0.04`; the product is `≼ −0.04K+4Kc²+56`.
* With `g_{m−1}^+` (bounded by `4e^{Λ_mc²}`), solutions `U_mV_{m−1}^+ = X(t(w))` as in Lemma 3. If `|ξ+δ| ≥ δ/2`, use `U_mV_{m−1}^+ ≤ exp(4.1Γ_m(|ξ|+c))`, `|ξ| ≤ 3|ξ+δ|` and `K|ξ+δ| ≥ 200`: the product is
  `≼ −¼K(ξ+δ)²+12.3|ξ+δ|+4Kc²+4.1c ≤ −0.18K(ξ+δ)²+4Kc²+4.1c ≤ −0.18·0.4+0.001 < −0.07`.
  If `|ξ+δ| ≤ δ/2`, then by (1.1) `ζ := t(w)−t_m` satisfies `−1.6δT(m) ≤ Re ζ ≤ −0.49δT(m)` and `|Im ζ| ≤ 0.1|Re ζ|`. Lemma 3 gives `X ≤ exp(−0.4·0.49εδΓ_m)`, and the product is `≼ −0.19εδ+4Kc² ≤ −0.09εδ`.

*The terms with `a_{m−1}b_{m−1}'` (centre `m+δ`), belonging to `A_{m−1}`.* The same with left and right exchanged: `|b_{m−1}'| ≤ Λ_m^{1/2}exp(−KΓ_m(¼(ξ−δ)²−c²))`.

* With `g_{m−1}^+ = (1−G_m)−(1−H_{m−1})`: for `ξ ≥ 0` it is at most `2exp(−KΓ_m(½ξ²−c²))` (note `(ξ+½)²/1.05 ≥ ξ²`); for `ξ ≤ 0` use `¼(ξ−δ)² ≥ δ²/12+ξ²/4`. The product is `≼ −0.1`.
* With `g_{m−1}^−`: `¼(ξ−δ)²+0.47(ξ+½)² ≥ 0.04`. With `g_m^+`: `¼(ξ−δ)²+½(½−ξ)² ≥ 0.04`. The products are `≼ −0.04K+4Kc²+56`.
* With `g_m^−`, solutions `U_{m−1}V_m^− = Y(t(w))`: if `|ξ−δ| ≥ δ/2`, the product is `≼ −0.07`; if `|ξ−δ| ≤ δ/2`, then `Re ζ ≥ 0.49δT(m)` and Lemma 3 gives `≼ −0.09εδ`. This proves the claim.

**(iv) The function S.** `S−1 = Σ_k(G_k−G_{k+1})(χ_k−1)` and `|χ_k−1| ≤ |a_k−1||b_k|+|b_k−1|`. Far `k` contribute at most `Ce^{−Λ_m/250}` by (2.8). `k = m`: `|b_m−1| ≤ e^{−Λ_m/20}`; if `ξ ≥ −δ/2`, then `|a_m−1| ≤ exp(−Λ_m(δ²/8−c²))`, and if `ξ ≤ −δ/2`, then `|G_m−G_{m+1}| ≤ 2exp(−Λ_m(δ²/8−c²))`.
`k = m−1`: `|a_{m−1}−1| ≤ e^{−Λ_m/20}`; if `ξ ≤ δ/2`, then `|b_{m−1}−1| = |E_{m+δ,Λ_m}| ≤ exp(−Λ_m(δ²/8−c²))`, and if `ξ ≥ δ/2`, then `|G_{m−1}−G_m| = |(1−G_m)−(1−G_{m−1})| ≤ 2exp(−Λ_m(δ²/8−c²))`.
The other factors are at most `Ce^{4Λ_mc²}`. As `c ≤ δ/100`, `|S−1| ≤ Ce^{−Λ_mδ²/16} ≤ ½` for large `N_0`.

**Conclusion.** By (2.6), (2.10), (iii), (iv) and `|T(w)|N_m ≥ ½Γ_m`: `‖Q(w)‖ ≤ CK e^{−0.09εδΓ_m}+(C/Γ_m)e^{−Λ_m/300}`, hence for large `N_0`

    ‖Q(w)‖ ≤ e^{−c_1Γ_m}     (w ∈ Σ_c, |Re w − m| ≤ ½),      c_1 := εδ/20.                                             (2.11)

### 2.5. The class of P

Let `w_0 ≥ −1/4` be real, `t_0 := t(w_0)`. In `|w−w_0| ≤ c/2` we have `t(w)−t_0 = (w−w_0)T(w_0)(1+κ)`, `|κ| ≤ ½`. So `|t(w)−t_0| ≥ (c/4)T(w_0)` on the boundary circle, and by Rouché's theorem `w ↦ t(w)` has a holomorphic inverse from `{|t−t_0| < (c/4)T(w_0)}` into `{|w−w_0| < c/2}`.
Therefore `Q`, as a function of `t`, is holomorphic in this disc, and by (2.11) and (T1) it is bounded there by `exp(−½c_1N_0q^{w_0}T(w_0))`. Cauchy's estimate gives

    ‖∂_t^lQ(t_0)‖ ≤ l! (4/(cT(w_0)))^l exp(−½c_1N_0q^{w_0}T(w_0)),        l ≥ 0.                                         (2.12)

By (T3) with `ĉ = c_1/2` (choose `N_0 ≥ N_*`), `T(w_0)^{−l} ≤ m_le^{ω(1/T(w_0))} ≤ m_l exp(½c_1N_0q^{w_0}T(w_0))`. So

    ‖∂_t^lQ(t)‖ ≤ (4/c)^l l! m_l = (4/c)^l M_l       for all t ∈ [t(−1/4), t_*), l ≥ 0.                                  (2.13)

By (2.12) and (T2), for every fixed `l`, `∂_t^lQ(t) → 0` as `t ↑ t_*`. Let `h_1 ∈ C^∞(R)` be of class `C{M}`, `h_1 = 0` for `t ≤ t(−1/4)`, `h_1 = 1` for `t ≥ 0`, `0 ≤ h_1 ≤ 1` (Section 0; note `t(−1/4) < t(0) = 0`), and

    P(t) := P_0 + h_1(t)Q(t) for t(−1/4) < t < t_*,       P(t) := P_0 for all other t.

Then `P ∈ C^∞(R;L(H))`, `P = P_0` outside `[t(−1/4),t_*]`, `‖P^{(l)}(t)‖ ≤ C^{l+1}M_l` for all `t`, `l` (Leibniz, (W1)), and `sup‖P‖ ≤ 2.02ε + e^{−¼c_1Γ_0} ≤ γ` for large `N_0` (`x ↦ q^xT(x)` is increasing by (T1)).

### 2.6. The solution

Let `e(t)`, `0 ≤ t < t_*`, be the function (2.4) with `w ∈ [0,∞)`, `t = t(w)`, and `e(t) := 0` for `t ≥ t_*`. By (2.5) `(Ae)' = −(I−P(t))e` on `[0,t_*)`. **`e(t) ≠ 0` for `0 ≤ t < t_*`**, because `⟨ℓ,e⟩ = S ≠ 0`.

*Smoothness at `t_*`.* In the notation of 2.4, (2.7), (2.8) give `‖e(w)‖ ≤ CN_mD_me^{1.2Γ_m}` for `w ∈ Σ_c`, `|Re w−m| ≤ ½` (near terms: `|χ_k| ≤ 4e^{3Λ_mc²} ≤ 4e^{0.1Γ_m}` and `U_k ≤ e^{1.1Γ_m}`). By (2.1), for `m ≥ 4`, `Σ_{l<m}N_lτ_l ≥ 0.99Γ_mΣ_{i=1}^4 1.05^{−i} ≥ 3.5Γ_m`, so
`D_m ≤ D_0exp(−0.8Σ_{l<m}N_lτ_l) ≤ D_0e^{−2.8Γ_m}` and `‖e(w)‖ ≤ CN_me^{−1.6Γ_m}`. As in 2.5, `‖∂_t^le(t(w_0))‖ ≤ Cl!(4/(cT(w_0)))^lN_me^{−1.6Γ_m}` with `m` the integer next to `w_0` (up to replacing `m` by a neighbour), and this tends to 0 as `w_0 → ∞` by (T2), (2.1).
So `e ∈ C^∞([0,∞);H)`, all derivatives are bounded, and the equation holds on `[0,∞)`. **The part of Theorem 5 that concerns `P` and Theorem 1 is proved.** ∎

## 3. Theorem 5, the nonlinear equation and the consequence

Let `φ := 1 − h((·−1)/3)` with `h` from Section 0: `φ ∈ C^∞(R)`, `φ = 1` on `(−∞,1]`, `φ = 0` on `[4,∞)`, `|φ^{(l)}| ≤ C^{l+1}M_l`. For `R > 0` let `Φ_R(ξ) := φ(‖ξ‖²/R²)ξ`. As in [R1, Section 7], `Φ_R(ξ) = ξ` for `‖ξ‖ ≤ R`, `‖Φ_R‖ ≤ 2R`, `Φ_R(ξ) = 0` for `‖ξ‖ ≥ 2R`,
`sup‖DΦ_R‖ ≤ M_φ := 1+8 sup|φ'|`. Let `A, P, t_*, e` be given by Section 2 for the class `M` and for `γ_1 := γ/(2M_φ)` instead of `γ`; `P` is constant for `t ≤ −T_0` and for `t ≥ T_0`, with value `P_∞` there for `t ≥ T_0`. Let `Π(η) := P(−log η)` for `η > 0`, `Π(η) := P_∞` for `η ≤ 0`; `Π ∈ C^∞(R;L(ℓ²))`,
`sup‖Π‖ ≤ γ_1`. On `ℓ²⊕R ≅ ℓ²` let

    𝐀 := A⊕1,      G(ξ,η) := (Π(η)Φ_R(ξ), 0),     2R sup‖Π'‖ ≤ γ/2,       x_1(t) := (re(t), e^{−t}),   x_2(t) := (0, e^{−t}),     0 < r sup‖e‖ ≤ R.

Then `G(0) = 0`, `‖DG(ξ,η)(h,k)‖ ≤ γ_1M_φ‖h‖+2R sup‖Π'‖|k| ≤ γ‖(h,k)‖`, and `x_1, x_2` are solutions with all the properties in Theorem 2: `(𝐀x_1)' = (−re+P(t)re, −e^{−t})` and `Π(e^{−t}) = P(t)`, `Φ_R(re) = re`. They are equal for `t ≥ t_*` and different for `0 ≤ t < t_*`.

*The class of `G`.* For a smooth map `F` let `T_lF(x)[h] := D^lF(x)[h,…,h]/l!`. By polarization `‖D^lF(x)‖ ≤ e^ll! sup_{‖h‖≤1}‖T_lF(x)[h]‖`. So we need `‖T_lG(x)[h]‖ ≤ C^{l+1}m_l` for `‖h‖ ≤ 1`.

* `Φ_R`: for `‖ξ‖ ≤ 2R`, `‖h‖ ≤ 1`, `‖ξ+λh‖²/R² = ‖ξ‖²/R²+λb+λ²c'` with `|b| ≤ 4/R`, `0 ≤ c' ≤ R^{−2}`. The coefficient of `λ^l` in `φ(‖ξ+λh‖²/R²)` is `Σ_{i+2j=l}(φ^{(i+j)}(‖ξ‖²/R²)/(i+j)!)·C(i+j,i)b^ic'^j`, bounded by `Σ_{i+2j=l}C^{i+j+1}m_{i+j}2^{i+j}(4/R)^iR^{−2j} ≤ C^{l+1}m_l` by (W2).
  Multiplication by `ξ+λh` keeps this form ((W2) for `l−1`). For `‖ξ‖ > 2R` all derivatives vanish.
* `Π`: its derivatives vanish outside `[e^{−T_0},e^{T_0}]`. For `η` in this interval and `|λ| ≤ ρ := ½e^{−T_0}` we have `|log(1+λ/η)| ≤ log 2 < 1`, so by Cauchy the coefficient of `λ^l` in `(−log(1+λ/η))^j` is at most `ρ^{−l}`. Hence `‖T_lΠ(η)[1]‖ = ‖Σ_{j≤l}(P^{(j)}(−log η)/j!)[λ^l](−log(1+λ/η))^j‖ ≤ Σ_{j≤l}C^{j+1}m_jρ^{−l} ≤ C^{l+1}m_l`.
* Product: `T_lG(ξ,η)[(h,k)] = (Σ_{i+j=l}k^iT_iΠ(η)[1]T_jΦ_R(ξ)[h], 0)` is bounded by `(l+1)C^{l+2}max_{i+j=l}m_im_j ≤ C^{l+1}m_l` by (W1).

So `‖D^lG(x)‖ ≤ C^{l+1}M_l` for all `x` and `l ≥ 1`. **Theorem 5 is proved.** ∎

*Consequence.* If `C{M}` is not quasi-analytic, then `ΣM_{l−1}/M_l < ∞` (Denjoy–Carleman) and the example just constructed violates BU for a `G` of class `C{M}` with (1.2). If `C{M}` is quasi-analytic, then BU holds by the fact quoted in the statements file; an independent proof is in the Appendix. ∎

## 4. Theorem 6(a)

Let `γ ∈ [0,1/4]`, `L = 8/(1−γ) ∈ [8, 32/3]`, `d := 1−2/L = (3+γ)/4`; so `d−γ = 3(1−γ)/4 ≥ 9/16`. `C_1` is an absolute constant.

### 4.1. A resolvent estimate

**Lemma 5.** Let `U ⊂ C` be a bounded simply connected domain, `K ⊂ U` compact, `z_0 ∈ U`. There is a constant `C_U ≥ 1` such that for every `B ≥ 0` and every `f` holomorphic in `U` with `|f| ≤ e^B` in `U` and `|f(z_0)| ≥ 1`, the set of all `x ∈ R` for which there is `y` with `x+iy ∈ K` and `|f(x+iy)| < e^{−C_UB}` has (outer) measure at most 1/8.

*Proof.* Let `ψ : U → D` be the Riemann map, `ψ(z_0) = 0`, and `ρ < 1` with `K ⊂ K_1 := ψ^{−1}({|z| ≤ ρ})`, `K` in the interior of `K_1`. Let `z_1,…,z_ν` be the zeros of `f` in `K_1` with multiplicity. Jensen's formula for `f∘ψ^{−1}` gives `ν log(1/ρ) ≤ B − log|f(z_0)| ≤ B`. Let `b_i := (ψ−ψ(z_i))/(1−\overline{ψ(z_i)}ψ)` and `f = g∏b_i`.
By the maximum principle `|g| ≤ e^B` in `U`; `g` has no zeros in `K_1`; `|g(z_0)| ≥ |f(z_0)| ≥ 1`. So `B−log|g|` is a non-negative harmonic function in the interior of `K_1`, at most `B` at `z_0`, and by Harnack's inequality at most `C'B` on `K`. Moreover `|b_i(z)| ≥ ½|ψ(z)−ψ(z_i)| ≥ c'|z−z_i|` for `z ∈ K`,
with `c' > 0` depending only on `U, K, z_0` (`ψ` is injective and `ψ' ≠ 0`). So for `z = x+iy ∈ K`, with `x_i := Re z_i`: `|f(z)| ≥ e^{−C'B}∏_{i≤ν}c'|x−x_i|`. Let `X := {x : ∏|x−x_i| ≤ σ^ν}`, `σ > 0`, `ν ≥ 1`. For every real `a` we have `∫_X log|x−a|dx ≥ |X|(log(|X|/2)−1)`, because the interval of length `|X|` with centre `a` is the worst case.
Summing over `a = x_i` gives `ν|X|(log(|X|/2)−1) ≤ ν|X|log σ`, that is `|X| ≤ 2eσ`. Take `σ := 1/(16e)`. For `x ∉ X`: `|f(z)| ≥ e^{−C'B}(c'σ)^ν` and `ν ≤ B/log(1/ρ)`. If `ν = 0`, no exceptional set is needed. ∎

**Lemma 6.** There is an absolute constant `C_1` with the following property. Let `A` be bounded and self-adjoint on `H`, `k ≥ 1`, `n := N_k < ∞`, and let `P_0 ∈ L(H)` be real with `‖P_0‖ ≤ γ`. Then there is a set `X ⊂ [2^k, (3/2)2^k]` of measure at most `2^k/8` such that for `r ∈ [2^k,(3/2)2^k]∖X`

    sup_{σ∈R} ‖(I − P_0 − (r+iσ)A)^{−1}‖ ≤ R_k := e^{C_1(N_k+1)}         (on the complexification of H).                 (4.1)

*Proof.* Let `Π := 1_{[2^{−k}/L,2^{−k}L]}(A)`, `Π' := I−Π`, `λ = 2^kμ`, `U := {μ : ½ < Re μ < 2, |Im μ| < 33}`. Let `μ ∈ C`, `½ < Re μ < 2`. For `a ∈ σ(A)∖[2^{−k}/L,2^{−k}L]` we have `|1−λa| ≥ d`: if `a ≤ 0`, then `Re(1−λa) ≥ 1`; if `0 < 2^ka < 1/L`, then `Re(1−λa) ≥ 1−2/L = d`; if `2^ka > L`, then `|1−λa| ≥ Re λa−1 ≥ L/2−1 ≥ 3`.
So `F_{22}(μ) := Π'(I−λA−P_0)Π'` is invertible on `Ran Π'`, `‖F_{22}^{−1}‖ ≤ d^{−1}/(1−γ/d) = 1/(d−γ)`, holomorphic in `μ`. By the Schur complement, `I−λA−P_0` is invertible if and only if

    F(μ) := Π(I−λA−P_0)Π − ΠP_0Π'F_{22}(μ)^{−1}Π'P_0Π = I − μ2^kA|_{Ran Π} − P̂(μ),        ‖P̂(μ)‖ ≤ γ+γ²/(d−γ) = γd/(d−γ) ≤ 0.37,

is invertible on `Ran Π`, and then `‖(I−λA−P_0)^{−1}‖ ≤ (1+γ/(d−γ))²‖F(μ)^{−1}‖+1/(d−γ)`. If `n = 0` this is the claim. Let `n ≥ 1`. The numbers `a' = 2^ka`, `a ∈ σ(A|_{Ran Π})`, are in `[1/L,L]`.
If `|Im μ| ≥ 22`, then `|1−μa'| ≥ 22/L ≥ 2`, so `‖F(μ)^{−1}‖ ≤ 1/(2−0.37) < 1`. For `|Im μ| ≤ 22` let `f := det F`, holomorphic in `U`, `|f| ≤ ‖F‖^n ≤ (2+35L)^n ≤ 400^n`. At `μ_0 := 5/4+(55/2)i` we have `|1−μ_0a'| ≥ 27.5/L > 2.5`, so `‖F(μ_0)^{−1}‖ ≤ 1/2` and `|f(μ_0)| ≥ 2^n ≥ 1`.
Lemma 5 with `B = n log 400`, `K = {1 ≤ Re μ ≤ 3/2, |Im μ| ≤ 22}`, `z_0 = μ_0` gives `|f(μ)| ≥ e^{−Cn}` on `K` if `Re μ` is outside a set of measure 1/8. As `‖F^{−1}‖ ≤ ‖F‖^{n−1}/|det F|`, we get `‖F(μ)^{−1}‖ ≤ e^{C'n}` there. ∎

### 4.2. Regularity in time

**Lemma 7.** Let `x ∈ L^∞((0,∞);H)` solve `(Ax)' = −x+G(x)`, `Lip G ≤ γ < 1`, `G(0) = 0`. Then `x ∈ H^1_loc((0,∞);H)`; in particular `x` is locally Hölder continuous of order 1/2.

*Proof.* For `g ∈ L²(R;H)` and `v ∈ L²(R;H)` with `(Av)'+v = g` Plancherel's theorem gives `‖v‖_{L²} ≤ ‖g‖_{L²}`, because `‖(I+iσA)^{−1}‖ ≤ 1`. Let `x_h := x(·+h)−x`, `ζ ∈ C_c^∞((0,∞))`, `|h|` small. Then `(Aζx_h)'+ζx_h = ζ(G(x(·+h))−G(x))+ζ'Ax_h`, so `‖ζx_h‖_{L²} ≤ γ‖ζx_h‖_{L²}+‖ζ'Ax_h‖_{L²}`.
`Ax` is Lipschitz with constant `(1+γ)‖x‖_∞`. Hence `‖ζx_h‖_{L²} ≤ C_ζ|h|`, and `x' ∈ L²_loc`. ∎

### 4.3. Proof of Theorem 6(a)

Let `x_1, x_2` be two bounded solutions that agree on `[t',∞)`, `e := x_1−x_2`, and suppose that `e ≠ 0`. Let `t_* := inf{t : e = 0 a.e. on (t,∞)} ∈ (0,t']` and fix `t_0 ∈ (0,t_*)`. With `P(t) := ∫_0^1DG(x_2(t)+se(t))ds`

    (Ae)' = −(I−P(t))e on (0,∞),      ‖P(t)‖ ≤ γ,      ‖P(t)−P(s)‖ ≤ K_P|t−s|^{1/2} on [t_0, t_*+1],                    (4.2)

where the last bound follows from Lemma 7 and `sup‖D²G‖ < ∞`. For `r ≥ 0` let

    Z(r) := ∫_{t_0}^{t_*} e^{2rt}‖e(t)‖²dt > 0,     dμ_r := Z(r)^{−1}e^{2rt}‖e(t)‖²dt on (t_0,t_*),      s(r) := ∫t dμ_r.

`μ_r` is a probability measure and `s = ½(log Z)'`, so `s'(r) = 2Var(μ_r) ≥ 0`. As `r → ∞`, `μ_r` concentrates at the right end point of the support of `e`: `s(r) → t_*`.

**Claim.** There are `c_0 > 0` (depending on `C_1` only), `k_1` and `c_P > 0` such that for all `k ≥ k_1` with `N_k ≤ c_0k`

    s((3/2)2^k) − s(2^k) ≥ c_P e^{−2C_1(N_k+1)}.                                                                            (4.3)

*Proof.* Let `τ := min{(t_*−t_0)/8, 1/3, 1/(12K_P²R_k²)}` with `R_k` from (4.1). There is `c_P > 0`, independent of `k`, with `τ ≥ c_Pe^{−2C_1(N_k+1)}`. Write `s_k := s(2^k)`, and suppose that `s((3/2)2^k)−s_k < τ`. Let `k_1` be so large that `s_k ≥ (t_0+t_*)/2` for `k ≥ k_1`. Then `I := [s_k−2τ, s_k+3τ] ⊂ [t_0,t_*+1]`.
Let `P_0 := P(s_k)` and let `X` be the set of Lemma 6. Since `∫_{2^k}^{(3/2)2^k}2Var(μ_r)dr < τ`, the set of `r ∈ [2^k,(3/2)2^k]` with `2Var(μ_r) > 8τ2^{−k}` has measure at most `2^k/8`. So there is `r ∈ [2^k,(3/2)2^k]∖X` with `Var(μ_r) ≤ 4τ2^{−k}`. Fix it. By Chebyshev

    μ_r(|t−s(r)| ≥ τ) ≤ 4·2^{−k}/τ.                                                                                         (4.4)

Let `ζ` be piecewise linear, `ζ = 1` on `[s_k−τ,s_k+2τ]`, `ζ = 0` outside `I`, `|ζ'| ≤ 1/τ`. As `s_k ≤ s(r) ≤ s_k+τ`, the set where `ζ < 1` is contained in `{|t−s(r)| ≥ τ}`. Let `w := e^{rt}e`. Then `(Aw)' = rAw−(I−P)w`, so

    (A∂_t + I − P_0 − rA)(ζw) = (P−P_0)ζw + ζ'Aw          on R.

By Plancherel's theorem and (4.1) (the symbol of the operator on the left is `I−P_0−(r−iσ)A`, `σ ∈ R`),
`‖ζw‖_{L²} ≤ R_k(K_P(3τ)^{1/2}‖ζw‖_{L²}+τ^{−1}‖A‖‖w‖_{L²(supp ζ')})`, and `R_kK_P(3τ)^{1/2} ≤ ½` by the choice of `τ`. With (4.4)

    (1−4·2^{−k}/τ)Z(r) ≤ ‖ζw‖²_{L²} ≤ 4R_k²‖A‖²τ^{−2}·(4·2^{−k}/τ)Z(r).                                                   (4.5)

This is impossible if `2^k ≥ 8/τ` and `2^k > 32R_k²‖A‖²τ^{−3}`. Since `R_k²τ^{−3} ≤ Ce^{8C_1(N_k+1)}`, both hold if `N_k ≤ c_0k` with `c_0 := (log 2)/(16C_1)` and `k ≥ k_1`, `k_1` large. ∎

*End of the proof.* The intervals `[2^k,(3/2)2^k]` are disjoint and `s` is non-decreasing with values in `[t_0,t_*]`. So (4.3) gives `Σ_{k≥k_1, N_k≤c_0k}c_Pe^{−2C_1(N_k+1)} ≤ t_*−t_0`. And `Σ_{N_k>c_0k}e^{−2C_1N_k} ≤ Σ_ke^{−2C_1c_0k} < ∞`. Together `Σ_{k≥1}e^{−C_γN_k} < ∞` with

    C_γ := 2C_1,

which contradicts the hypothesis. Hence `e = 0`. If `liminf N_k < ∞`, then infinitely many terms of the series are bounded below. For `A = diag(2^{−n})`, `N_k ≤ 2log_2L+1 < 8`. **Theorem 6(a) is proved.** ∎

(The example `diag(2^{−n})` is also covered by Theorem 6(b), because its gaps have relative size `1/3 > 1/4`. An example that is covered by 6(a) and not by 6(b) is `diag(q^{−n})` with `q > 1`, `(q−1)/(q+1) ≤ γ`.)

**Remarks.** (1) `C_γ` can be chosen independent of `γ ∈ [0,1/4]`. (2) Only `sup‖DG‖ ≤ γ` and `sup‖D²G‖ < ∞` were used; if `DG` is Hölder continuous of order `α`, the same proof works with `C_γ = 2C_1/α`. So for `A = diag(2^{−n})` uniqueness holds for all `G ∈ C^{1,α}`. (3) The proof is linear:
it shows that a function `e ∈ L²` with compact support in `(0,∞)` that satisfies (4.2) vanishes. (4) The size `e^{−CN_k}` of the time that is needed at scale `k` is natural: a change of `P` of size `τ` moves the eigenvalues of an `n×n` block by a relative amount of order at most `τ^{1/n}`, and this is of order 1 only if `τ ≥ e^{−Cn}`. Theorem 7 uses exactly this.

## 5. Theorem 7

Let `γ ∈ (0,1/4]`. Fix `φ_0 ∈ C^∞(R)`, `0 ≤ φ_0 ≤ 1`, `φ_0 = 1` on `(−∞,1]`, `φ_0 = 0` on `[4,∞)`, `Φ_R(ξ) := φ_0(‖ξ‖²/R²)ξ` on `H`, and `M_0 := 1+8 sup|φ_0'|`, so `sup‖DΦ_R‖ ≤ M_0` for all `R`. Put

    ε := γ/(16M_0) ≤ 1/64,        q_γ := q := 1+ε/8.

Let `H_k := Ran 1_{(q^{−k−1},q^{−k}]}(A)`, `A_k := A|_{H_k}`, `N_k := q^k`. **`A_k` need not be scalar and may have no eigenvalues; it is only used that**

    spec(N_kA_k) ⊂ [q^{−1},1],     hence   ‖N_kA_k‖ ≤ 1,   ‖I−N_kA_k‖ ≤ 1−q^{−1} ≤ ε/8.                                  (5.1)

By hypothesis `dim H_k/log k → ∞`. Let `n_k := min(dim H_k, ⌈(log k)²⌉)`; then `n_k/log k → ∞`, `n_k ≤ (log k)²+1`. Let `k_0 ≥ 3` be a large number, fixed below, such that `dim H_k ≥ 1` for `k ≥ k_0−1`. For `k ≥ k_0` let `F_k ⊂ H_k` be a subspace of dimension `n_k` with an orthonormal basis; we identify `F_k` with `R^{n_k}`. Let

    τ_k := k^{−2},    t_{k_0} := 0,    t_{k+1} := t_k+τ_k,    t_* := Σ_{k≥k_0}τ_k,    w_k := τ_{k+1}/16.

### 5.1. Blocks

Let `ϱ ∈ C^∞(R)` be non-increasing, `ϱ = 1/2` on `(−∞,1/4]`, `ϱ = 1/4` on `[3/4,∞)`, and `ρ_k(t) := ϱ((t−t_k)/τ_k)`. On `R^n`, `n = n_k`, let `S` be the shift `(Sx)_i = x_{i+1}` (`i < n`), `(Sx)_n = 0`, and `Ex := x_1e_n` (`e_n` the last basis vector). Let

    P_k°(t) := ε(S+ρ_k(t)^{n_k}E) + N_k^{−1}(ρ_k'(t)/ρ_k(t)) diag(0,1,…,n_k−1),
    y_k(t) := (1,ρ_k,ρ_k²,…,ρ_k^{n_k−1})^T,       u_k(t) := exp(−N_k∫_{t_k}^t(1−ερ_k)ds) y_k(t)          (t ∈ R).

Since `(S+ρ^nE)y = ρy` and `y' = (ρ'/ρ)diag(0,…,n−1)y`,

    u_k' = −N_k(1−ερ_k)u_k + (ρ_k'/ρ_k)diag(0,…,n_k−1)u_k = −N_k(I−P_k°(t))u_k.                                          (5.2)

The decay rate `N_k(1−ερ_k)` increases from `N_k(1−ε/2)` to `N_k(1−ε/4)`. This costs only a perturbation of size `2^{−n_k}` of a constant nilpotent matrix. Precisely, `|∂_t^l(ρ_k^n)| ≤ C_l(n/τ_k)^l2^{−n}`
(each derivative of `ϱ^n` is a sum of terms `n(n−1)⋯(n−j+1)ϱ^{n−j}∏_{i≤j}ϱ^{(l_i)}`, `j ≤ l`, `0 < ϱ ≤ ½`), so for every `l ≥ 0`

    sup_t‖∂_t^l(P_k°−εS)‖ ≤ C_l(n_kk²)^l2^{−n_k} + C_ln_kk^{2l+2}q^{−k} → 0       (k → ∞),                                (5.3)

because `n_k/log k → ∞` and `n_k ≤ (log k)²+1`. **This is the point where the hypothesis is used.**

*Operators that are not scalar.* Let `Π_{F_k}` be the orthogonal projection onto `F_k` and

    P̃_k(t) := [(I−N_kA_k)+N_kA_kP_k°(t)]Π_{F_k} ∈ L(H;H_k),       P̃(t) := Σ_{k≥k_0}P̃_k(t).

Then `(I−P̃_k)x = N_kA_k(I−P_k°)x` for `x ∈ F_k`, and by (5.2) `A_ku_k' = −(I−P̃_k(t))u_k`. As the spaces `H_k` are orthogonal, `‖P̃(t)‖ ≤ sup_k(ε/8+‖P_k°(t)‖) ≤ (5/4)ε` for large `k_0`, and `P̃ ∈ C^∞(R;L(H))` with bounded derivatives
(the blocks have derivatives of every order that are bounded uniformly in `k`, which allows differentiation in operator norm). `P̃` is constant on `(−∞,0]` and on `[t_*,∞)`.

### 5.2. Gluing

Let `c_{k_0} := 1`, `c_{k+1}|u_{k+1}(t_{k+1})| := c_k|u_k(t_{k+1})|`, `û_k^− := u_k(t_k)/|u_k(t_k)|`, `û_k^+ := u_k(t_{k+1})/|u_k(t_{k+1})|`. On `S_k := [t_{k+1}−2w_k,t_{k+1}+2w_k]` we have `ρ_k = 1/4`, `ρ_{k+1} = 1/2` (since `2w_k ≤ τ_k/8, τ_{k+1}/8`), so there

    c_ku_k(t) = c_k|u_k(t_{k+1})|e^{−N_k(1−ε/4)(t−t_{k+1})}û_k^+,       c_{k+1}u_{k+1}(t) = c_k|u_k(t_{k+1})|e^{−N_{k+1}(1−ε/2)(t−t_{k+1})}û_{k+1}^−,
    σ_k := N_k(1−ε/4)−N_{k+1}(1−ε/2) = N_k(1−ε/4−(1+ε/8)(1−ε/2)) = N_k(ε/8+ε²/16) ≥ εN_k/8.                              (5.4)

Let `h_0 ∈ C^∞(R)`, `h_0 = 0` on `(−∞,0]`, `= 1` on `[1,∞)`, `0 ≤ h_0 ≤ 1`; `a_{k_0} := 1`, `a_{k+1}(t) := h_0((t−t_{k+1}+2w_k)/w_k)`, `b_k(t) := 1−h_0((t−t_{k+1}−w_k)/w_k)`, `χ_k := a_kb_k`. The intervals `S_k` are pairwise disjoint and contained in `(0,t_*)`. Outside of them exactly one `χ_k` is 1 and the others vanish; on
`W_k^− := [t_{k+1}−2w_k,t_{k+1}−w_k]` we have `χ_k = 1` and only `a_{k+1}` varies; on `W_k^+ := [t_{k+1}+w_k,t_{k+1}+2w_k]` we have `χ_{k+1} = 1` and only `b_k` varies. Let

    e(t) := Σ_kχ_k(t)c_ku_k(t) (t < t_*),  e(t) := 0 (t ≥ t_*);
    Q(t)x := a_{k+1}'(t)e^{σ_k(t−t_{k+1})}⟨û_k^+,x⟩A_{k+1}û_{k+1}^−  (t ∈ W_k^−),    Q(t)x := b_k'(t)e^{−σ_k(t−t_{k+1})}⟨û_{k+1}^−,x⟩A_kû_k^+  (t ∈ W_k^+),

`Q(t) := 0` for all other `t`, and `P := P̃+Q`. Then `(Ae)' = −(I−P̃)e+Σ_kχ_k'c_kA_ku_k` and, by (5.4), `Qe = Σ_kχ_k'c_kA_ku_k`. So `(Ae)' = −(I−P(t))e` on `[0,t_*)`; and `e(t) ≠ 0` there.

On `W_k^±`: `‖Q^{(l)}(t)‖ ≤ C_l(w_k^{−1}+σ_k)^{l+1}e^{−σ_kw_k} ≤ C_l(k²+q^k)^{l+1}exp(−εq^k/(128(k+1)²))`. This tends to 0 as `k → ∞` for every `l`, so `Q ∈ C^∞(R;L(H))`, all its derivatives are bounded, and `sup‖Q‖ ≤ ε/2` for large `k_0`. So `P ∈ C^∞(R;L(H))` has bounded derivatives, `sup‖P‖ ≤ 2ε`, and `P` is constant on `(−∞,0]` and on `[t_*,∞)`.

*Smoothness of `e`.* `1 ≤ |y_k| ≤ 2`. So `c_k|u_k(t_k)| ≤ 2^{k−k_0}exp(−(1−ε/2)Σ_{l<k}N_lτ_l)·2`, and on `supp χ_k ⊂ [t_k−τ_k/8,t_{k+1}+τ_{k+1}/8]` (`k > k_0`): `c_k|u_k(t)| ≤ C2^k exp(−(1−ε/2)N_{k−1}τ_{k−1}+N_kτ_k/8) ≤ C2^kexp(−½N_{k−1}τ_{k−1})`. By (5.2), (5.3) `|u_k^{(l)}| ≤ C_l(N_k+k²)^{l}|u_k|` there.
As `N_{k−1}τ_{k−1} = q^{k−1}/(k−1)²` beats all other factors, all derivatives of `e` tend to 0 as `t ↑ t_*`, and `e ∈ C^∞([0,∞);H)` with bounded derivatives.

### 5.3. The nonlinear equation, with a clock inside H

Let `f_c ∈ H_{k_0−1}` be a unit vector, `ω_c := N_{k_0−1}`, `H_b := ⊕_{k≥k_0}H_k ⊥ f_c`, `Π_b` the orthogonal projection onto `H_b`. Let `Π(η) := P(−ω_c^{−1}log η)` for `η > 0`, `Π(η) := P(t_*)` for `η ≤ 0`; `Π` is constant for `η ≤ e^{−ω_ct_*}` and for `η ≥ 1`, so `Π ∈ C^∞(R;L(H))` with bounded derivatives. Let `R > 0` with `2R sup‖Π'‖ ≤ γ/4`, and

    G(x) := ⟨f_c,x⟩(I−ω_cA)f_c + Π(⟨f_c,x⟩)Φ_R(Π_bx),        x_2(t) := e^{−ω_ct}f_c,        x_1(t) := x_2(t)+re(t),    0 < r sup‖e‖ ≤ R.

`G ∈ C^∞(H;H)`, `G(0) = 0`, all derivatives of order `≥ 1` are bounded, and by (5.1) `‖DG(x)h‖ ≤ (ε/8+2R sup‖Π'‖+2εM_0)‖h‖ ≤ (γ/128+γ/4+γ/8)‖h‖ ≤ γ‖h‖`. For `t ≥ 0` we have `⟨f_c,x_i⟩ = e^{−ω_ct}`, `Π(e^{−ω_ct}) = P(t)`, `Π_bx_1 = re`, `Π_bx_2 = 0`, hence

    −x_2+G(x_2) = −ω_ce^{−ω_ct}Af_c = (Ax_2)',        −x_1+G(x_1) = (Ax_2)' − re + P(t)re = (Ax_1)'.

Both are bounded and `C^∞` on `[0,∞)`; `x_1 = x_2` for `t ≥ t_*` and `x_1(t)−x_2(t) = re(t) ≠ 0` for `0 ≤ t < t_*`. **Theorem 7 is proved.** ∎

*Examples.* For `A = diag(n^{−a})` the number of `n` with `q^{−k−1} < n^{−a} ≤ q^{−k}` is at least `q^{k/a}(q^{1/a}−1)−1`. The multiplication by `ξ_1/(1+|ξ|²)^{1/2}` on `L²(R³)` has infinite-dimensional spectral subspaces for all intervals in `(0,1)`. No sign of `A` is needed.

**Remark (finite smoothness; how sharp is 6(a)).** If only `dim H_k ≥ C_m log k` for large `k`, with `C_m log 2 > 2m`, then (5.3) still tends to 0 for `l ≤ m`, and the same proof gives `G` with bounded derivatives up to order `m`, `sup‖DG‖ ≤ γ`, for which BU fails. Theorem 6(a) needs only that `D²G` is bounded.
So for `G ∈ C^m`, `m ≥ 2`, the threshold is `log k` up to a constant factor: BU holds if `N_k ≤ c log k` for all large `k`, `cC_γ ≤ 1`, and it can fail if the dimensions are at least `C log k`. For `G ∈ C^∞` the range `N_k ≈ C log k`, `C` large, is not decided by Theorems 6 and 7.

## 6. Theorem 9

In this section `⟨·,·⟩` is the (Hermitian) inner product of `H` (real or complex).

**Lemma 8.** Let `J ⊂ R` be an open interval, `w ∈ L²(J;H)`, `Aw ∈ H^1(J;H)`. Let `B := Aj`, where `j = 1` or `j = sgn(A−α_0)` with `α_0 ∈ R∖σ(A)`. Then `t ↦ ⟨Bw(t),w(t)⟩` agrees a.e. with an absolutely continuous function, whose derivative is `2Re⟨(Aw)',jw⟩` a.e.

*Proof.* For `κ > 0` let `E_κ` be the spectral projection of `A` for `{a : |a| ≥ κ}`. `w_κ := E_κw = A^{−1}E_κAw ∈ H^1(J;H)`, and `Bw_κ = jE_κAw`. So `⟨Bw_κ,w_κ⟩` is absolutely continuous with derivative `2Re⟨(Bw_κ)',w_κ⟩ = 2Re⟨E_κ(Aw)',jw⟩`. Integrate over `[s,t]` and let `κ → 0`. As `Aw`, `(Aw)'` have values in the closure of `Ran A` and `B` vanishes on `ker A`,
we get `⟨Bw,w⟩(t)−⟨Bw,w⟩(s) = ∫_s^t2Re⟨(Aw)',jw⟩` for a.e. `s, t`. ∎

### 6.1. (i) ⇒ (ii)

Let `C{M}` be quasi-analytic and `𝓑, e` as in (ii), `‖𝓑^{(l)}‖ ≤ C_0^{l+1}l!m_l`. *The difficulty is that `𝓑` need not have an extension of class `C{M}` beyond `T`; so all estimates are one-sided.* A tilde denotes extension by 0 to `(T,∞)`. For `0 < r ≤ T` let `I_r := (T−r,T)`.

**Lemma 9.** Let `w ∈ L²_loc((0,T];H)`, `Aw ∈ H^1_loc((0,T];H)`, `(Aw)(T) = 0`, `(Aw)' = −𝓑w+g`, `g ∈ L²_loc((0,T];H)`. Then for `0 < r < r' < T`: `α‖w‖_{L²(I_r)} ≤ (r'−r)^{−1}‖Aw‖_{L²(I_{r'})}+‖g‖_{L²(I_{r'})}`.

*Proof.* Let `ζ` be 0 for `t ≤ T−r'`, 1 for `t ≥ T−r`, linear between. `v := ζw` satisfies `(Av)' = −𝓑v+ζ'Aw+ζg`. As `(Aw)(T) = 0`, `Aṽ ∈ H^1`, and by Lemma 8 `⟨Aṽ,ṽ⟩` is absolutely continuous on `(0,∞)`; it vanishes for `t < T−r'` and for `t > T`. So `0 = ∫2Re⟨(Av)',v⟩`, that is `∫Re⟨𝓑v,v⟩ = ∫Re⟨ζ'Aw+ζg,v⟩`, and `α‖v‖² ≤ (‖ζ'Aw‖+‖ζg‖)‖v‖` in `L²(I_{r'})`. ∎

*Step 1: `e ∈ C^∞((0,T];H)` and `e^{(l)}(T) = 0` for all `l ≥ 0`.* We show by induction on `l ≥ 0`: `w := e^{(l)} ∈ L²_loc((0,T];H)`, `Aw ∈ H^1_loc((0,T];H)`, `(Aw)(T) = 0`, `e^{(j)}(T) = 0` for `j < l`, and

    (Aw)' = −𝓑w+g_l,      g_l := −Σ_{i=1}^lC(l,i)𝓑^{(i)}e^{(l−i)}.                                                         (6.1)

For `l = 0` this is the hypothesis. Suppose it is true for `l`. For small `h > 0` let `w_h(t) := h^{−1}(w̃(t+h)−w̃(t))`, `t ∈ (0,T)`. If `t+h > T`, all terms at `t+h` are 0, so no value of `𝓑` beyond `T` occurs:

    (Aw_h)'(t) = −𝓑(t)w_h(t) − h^{−1}(𝓑(t+h)−𝓑(t))w̃(t+h) + h^{−1}(g̃_l(t+h)−g̃_l(t)),        (Aw_h)(T) = 0

(the second term is read as 0 for `t+h > T`). For `l ≥ 1`, `g_l ∈ H^1_loc((0,T])` and `g_l(T) = 0` because `e^{(j)}(T) = 0` for `j < l`; so `g̃_l ∈ H^1_loc((0,∞))`. Also `Aw̃ ∈ H^1_loc((0,∞))`. So the last two terms and `Aw_h` are bounded in `L²(I_{r'})` uniformly in `h`, and Lemma 9 bounds `‖w_h‖_{L²(I_r)}`. Hence
`w̃ ∈ H^1_loc((0,∞);H)`; in particular `w(T) = 0`. Then `A w' = (Aw)' = −𝓑w+g_l ∈ H^1_loc((0,T])` vanishes at `T`, and differentiation of (6.1) gives (6.1) for `l+1`.

*Step 2: `e` is of class `C{M}` near `T`.* Let `r_0 := min(T/2,1)` and `Y_l := sup_{0<r<r_0}(r_0−r)^l‖e^{(l)}‖_{L²(I_r)}/l! < ∞`. For `l ≥ 1` apply Lemma 9 to (6.1) with `r' := r+(r_0−r)/(l+1)`, and use `Ae^{(l)} = −(𝓑e)^{(l−1)}`. As `r_0−r' = (r_0−r)l/(l+1)` and `(1+1/l)^l ≤ e`, we have `‖e^{(j)}‖_{L²(I_{r'})} ≤ e·j!Y_j(r_0−r)^{−j}` for `j ≤ l`. So

    αY_l ≤ ((l+1)/l)·e·Σ_{i=0}^{l−1}C_0^{i+1}m_iY_{l−1−i} + e·Σ_{i=1}^lC_0^{i+1}m_iY_{l−i}.                                 (6.2)

If `Y_j ≤ E^{j+1}m_j` for `j < l`, `E ≥ 2C_0`, then by (W1) and `m_{l−1} ≤ m_l/m_1` the right side is at most `2e·2C_0E^lm_l/m_1+e·2C_0²E^lm_l`, and this is at most `αE^{l+1}m_l` if `E` is large (independently of `l`). So `Y_l ≤ E^{l+1}m_l` for all `l`, and `‖e^{(l)}‖_{L²(I_{r_0/2})} ≤ C^{l+1}M_l`.

*Step 3.* Let `v ∈ H`, `F := ⟨e(·),v⟩`. Since `F^{(l)}(T) = 0`, `|F^{(l)}(t)| ≤ ∫_t^T|F^{(l+1)}| ≤ C^{l+2}M_{l+1}|v|` on `I_{r_0/2}`. The sequence `M_{l+1}/M_1` is log-convex and `Σ_lM_l/M_{l+1} = ∞`. By the Denjoy–Carleman theorem `F = 0` on `I_{r_0/2}`. So `e = 0` near `T`. If `T_1 := inf{s : e = 0 on (s,T)} > 0`, then `(Ae)(T_1) = 0`, and the same
argument on `[0,T_1]` shows `e = 0` near `T_1`, a contradiction. So `e = 0` on `(0,T)`. ∎

### 6.2. (ii) ⇒ (iii) ⇒ (i)

*(ii) ⇒ (iii).* Let `A ∈ L(V)` be defined by `⟨Au,v⟩_V = (u,v)_H` (bounded, self-adjoint, `≥ 0`), and `𝓑(t) ∈ L(V)` by `⟨𝓑(t)u,v⟩_V = a(t;u,v)+λ(u,v)_H`. Then `Re⟨𝓑(t)v,v⟩_V ≥ α‖v‖_V²` and `‖𝓑^{(l)}(t)‖ ≤ C^{l+1}M_l`. Let `u` be as in (iii) and `w := e^{−λt}u ∈ L²(0,T;V)`. For `v ∈ V`: `(d/dt)⟨Aw,v⟩_V = (d/dt)(w,v)_H = −a(t;w,v)−λ(w,v)_H = −⟨𝓑(t)w,v⟩_V`
in the sense of distributions. So `Aw ∈ H^1(0,T;V)`, `(Aw)' = −𝓑w`, and `(Aw)(T) = 0` because `u(T) = 0` in `H`. By (ii) in the Hilbert space `V`, `w = 0`.

*(iii) ⇒ (i).* Suppose that `C{M}` is not quasi-analytic. Let `A, P, t_*, e` be given by Section 2 for `γ = 1/4`, complexified. `A` is injective and positive. Let `V := ℓ²` and let `H_1` be the completion of `ℓ²` for the norm `⟨Ax,x⟩^{1/2}`; `V ⊂ H_1` densely and continuously. Let `a(t;u,v) := ⟨(I−P(t))u,v⟩`; it is of class `C{M}` in `t` and `Re a(t;v,v) ≥ (3/4)‖v‖_V²`.
For `v ∈ V`, `(d/dt)(e(t),v)_{H_1} = ⟨(Ae)',v⟩ = −a(t;e(t),v)`. So `e ∈ C^∞([0,T];V)`, `T := t_*+1`, satisfies `e'+A(t)e = 0`, `e(T) = 0`, `e ≠ 0`, and (iii) is false. In the same way `𝓑 := I−P(t)` shows directly that (ii) is false. **Theorem 9 is proved.** ∎

## 7. Theorem 6(b)

Let `Lip G ≤ γ < 1`, `G(0) = 0`, let `(α_n,β_n)` be the gaps, `g := inf_n(β_n−α_n)/(β_n+α_n) > γ`, `x_1, x_2` two bounded solutions with `e := x_1−x_2 = 0` on `[t',∞)`. Then `(Ae)' = −e+p`, `p := G(x_1)−G(x_2)`, `|p| ≤ γ|e|` a.e. Fix `n`, write `α, β` for `α_n, β_n`, and let

    ρ := 2/(α+β),      j := sgn(1−ρA) (+1 on the spectral subspace A ≤ α, −1 on A ≥ β),      w := e^{ρt}e.

`(Aw)' = −(I−ρA)w+e^{ρt}p`. For `a ∈ σ(A)`: if `a ≤ α`, then `1−ρa ≥ 1−2α/(α+β) ≥ g`; if `a ≥ β`, then `ρa−1 ≥ g`. So `⟨(I−ρA)w,jw⟩ = ⟨|I−ρA|w,w⟩ ≥ g|w|²`. By Lemma 8 (on bounded intervals; `j = −sgn(A−1/ρ)`), `φ := ⟨Aw,jw⟩` is absolutely continuous and `φ' = 2⟨(Aw)',jw⟩ ≤ −2(g−γ)|w|²`. As `φ = 0` for `t > t'`, for a.e. `t ∈ (0,t')`

    2(g−γ)∫_t^{t'}e^{2ρs}|e(s)|²ds ≤ φ(t) = e^{2ρt}(⟨A1_{(−∞,α]}(A)e(t),e(t)⟩ − ⟨A1_{[β,∞)}(A)e(t),e(t)⟩) ≤ e^{2ρt}α_n|e(t)|².      (7.1)

Hence `2(g−γ)∫_t^{t'}|e(s)|²ds ≤ α_n|e(t)|²` for all `n` and a.e. `t`. Let `n → ∞`: `e = 0` a.e. on `(t,t')`, for a.e. `t > 0`. **Theorem 6(b) is proved.** ∎

(`A` may be indefinite and may have a kernel; `γ ≤ 1/4` is not needed. For `P(t)` that is only measurable in `t` the condition is natural: it is the analogue, for perturbations of the same order as the main term, of the spectral gap condition for inertial manifolds, see Section 9.)

## 8. Remark 8

Let `A ≥ 0`, let `DG(x)` be self-adjoint for all `x`, (1.2), and let `x_1, x_2, e` be as in 4.3, `e = 0` on `[t',∞)`. Then `(Ae)' = −Be`, `B(t) := I−𝓕(x_1(t),x_2(t))`, where `𝓕(x_1,x_2) := ∫_0^1DG(x_2+s(x_1−x_2))ds` is a `C^1` map from `H×H` to the self-adjoint operators, with norm at most 1/4 and with bounded derivative. So `3/4 ≤ B ≤ 5/4`.
By Lemma 7, `x_1, x_2, e ∈ H^1_loc((0,∞);H)`. Hence `B` is locally absolutely continuous in operator norm, differentiable a.e., and `‖B'(t)‖ ≤ C(|x_1'(t)|+|x_2'(t)|) ∈ L^1_loc((0,∞))`. Let

    q(t) := ⟨Ae,e⟩ ≥ 0,        D(t) := ⟨Be,e⟩ ≥ (3/4)|e|².

Almost everywhere `Ae' = −Be`, `q' = 2⟨Ae',e⟩ = −2D`, `D' = ⟨B'e,e⟩+2⟨Be,e'⟩ = ⟨B'e,e⟩−2⟨Ae',e'⟩`. So `q` is non-increasing. Suppose `q(s) > 0` for some `s > 0`, and let `s_1 := min{t > s : q(t) = 0} ≤ t'`. On `[s,s_1)` let `N := D/q`. By the Cauchy–Schwarz inequality for the form `⟨A·,·⟩ ≥ 0`, `D² = ⟨Ae',e⟩² ≤ ⟨Ae',e'⟩q`. Hence

    N' = (⟨B'e,e⟩−2⟨Ae',e'⟩)/q + 2D²/q² ≤ ‖B'‖|e|²/q ≤ (4/3)‖B'(t)‖N       a.e. on [s,s_1).

By Gronwall `N` is bounded on `[s,s_1)`, and `(log q)' = −2N` contradicts `q(s_1) = 0`. So `q = 0` on `(0,∞)`, hence `Ae = 0`, `Be = −(Ae)' = 0` and `e = 0`. ∎ (This is the classical log-convexity argument of Agmon and Nirenberg for symmetric forms.)

## 9. Literature

[R1] is the first reconstruction (`blind_reconstruction_A.md`); from it I use the matrix `J`, the vectors `y_±` (1.1), the cut-off map `Φ_R` and the change of variables `η = e^{−t}` (Section 7 there). Theorems that are used and their exact form:

* **Denjoy–Carleman** [H1, Theorem 1.3.8]: for `M` log-convex the class of all `u ∈ C^∞([a,b])` with `|u^{(l)}| ≤ C^{l+1}M_l` contains no `u ≠ 0` that is flat at some point of `[a,b]` (end points included) if and only if `ΣM_{l−1}/M_l = ∞`. Used in 6.1, Step 3, and in Section 3.
* **Cut-off functions** [H1, Theorem 1.3.5]: if `a_0 ≥ a_1 ≥ … > 0`, `a = Σa_j < ∞`, then `H_{a_0}*…*H_{a_k}` converges to some `u ∈ C_0^∞` with support in `[0,a]`, `∫u = 1`, `|u^{(k)}| ≤ 2^k/(a_0⋯a_k)`. Used in Section 0.
* Jensen's formula, Harnack's inequality, the Riemann mapping theorem, Rouché's theorem, Plancherel's theorem. (Lemma 5 is a lemma of Cartan type; compare Levin, *Lectures on entire functions*, Lecture 11. A proof is given.)

*Relation to known results* (web searches in English and French on December 21–22, 2026; the relevant passages of [B], [H2], [T], [Z] were read, of [KR] only the abstract; the two theorems of [H1] were compared with a text of the book):

* The question "is non-quasi-analyticity the exact threshold?" has been asked for the Cauchy problem. [H2, Theorem 1] constructs `u, a ∈ C^∞`, `(D_t²−2D_xD_y)u+au = 0`, `supp u = {t ≥ 0}`, `|D^νu|+|D^νa| ≤ C^{ν+1}(νL_ν)^ν` if `Σ1/(νL_ν^{1/2}) < ∞`, and says that without the square root this would be the condition for non-quasi-analyticity and that it is not known whether the stronger condition is essential.
  In Theorem 5 (abstract parabolic equations) there is no such loss. I found no paper that contains Theorem 5, 6(a) or 7.
* Theorem 9, (i) ⇒ (iii): regularity of `u' + A(t)u = f` in the classes `{M_k}`, *including the quasi-analytic ones*, is proved in [T] (Banach spaces), under additional conditions on `M` (among them `M_{k+1} ≤ d_0^kM_k` and `M_{j+k} ≤ d_2^{j+k}M_jM_k`). With the Denjoy–Carleman theorem this gives backward uniqueness for such `M`. [KR] treats concrete parabolic equations with quasi-analytic coefficients.
  So this direction should be credited to [T] for regular sequences; the proof in Section 6.1 works for all weight sequences and also for indefinite `A`. The converse (iii) ⇒ (i) seems to be new.
* Theorem 6(b): the relative gap condition is the case of a perturbation of the same order as `A^{-1}` of the spectral gap condition for inertial manifolds, `(λ_{N+1}−λ_N)/(λ_{N+1}^{−β/2}+λ_N^{−β/2}) > L` for perturbations `H → H^β`, `−2 < β ≤ 0` [Z, Theorem 2.15], here formally with `β = −2`. The proof by a monotone quadratic form (cone condition) is standard there. That gaps imply backward uniqueness should be presented as a simple consequence of a known mechanism.
* Remark 8 is the theorem of Agmon–Nirenberg / Lions–Malgrange for symmetric Lipschitz forms.
* The mechanism of Theorem 7 (a perturbed nilpotent block, eigenvalue splitting `τ^{1/n}`) is the one of [P1], where the multiplicity `m+3` gives coefficients in `C^m`; here the multiplicity grows with the frequency.

References. [B] T. Bang, The theory of metric spaces applied to infinitely differentiable functions, Math. Scand. 1 (1953) 137–152. [H1] L. Hörmander, *The Analysis of Linear Partial Differential Operators I*, 2nd ed., Springer 1990. [H2] L. Hörmander, A counterexample of Gevrey class to the uniqueness of the Cauchy problem, Math. Res. Lett. 7 (2000) 615–624.
[T] H. Tanabe, On regularity of solutions of abstract differential equations of parabolic type in Banach space, J. Math. Soc. Japan 19 (1967) 521–542. [KR] Y. Kannai, R. C. Raimondo, Quasi-analytic solutions of linear parabolic equations, J. Anal. Math. 119 (2013) 115–145.
[Z] S. Zelik, Inertial manifolds and finite-dimensional reduction for dissipative PDEs, arXiv:1303.4457. [P1] A. Pliś, J. Math. Mech. 9 (1960) 557–562. S. Agmon, L. Nirenberg, Comm. Pure Appl. Math. 20 (1967) 207–229. J.-L. Lions, B. Malgrange, Math. Scand. 8 (1960) 277–286.

## 10. Checks and points of least certainty

**Numerical checks** (`code_blind_A2/`, evidence only). `check_theorem5_identities.py`: all identities of 2.1 and 2.3 (block solutions, adjoint solutions, `⟨v_k^±,u_k⟩ = 1`, `S = Σg_kχ_k`, the equation) with the tensor products written out as matrices, residual below 1e-38.
`check_theorem5_bounds.py`: `log‖Q(w)‖` in the complex strip, computed from the exact expressions, for `λ_l = (log(l+e))^{1.3}`, `γ = 1/4`, `Γ_0 = 10^8, 10^9` and the parameters `δ, K, c` of Section 2: `sup log‖Q‖/Γ_m = −1.4·10^{−4}` (the proof gives `−2.2·10^{−5}`), attained where the proof predicts it (at `w = m+δ`, on the edge of the strip); `|S−1| ≤ e^{−0.8Γ_m}`.
`check_section24.py`: (2.7) and Lemma 3 on a grid; they hold with factors 13, 2 and 1.4 to spare. `check_theorem7.py`: the equations for `e` and `x_1` of Section 5 with non-scalar `A_k`, random `F_k` and the clock, residual 3e-29. `check_lemma6.py`: `log R_k/(n+1)` stays bounded for Jordan blocks and random `P_0`, `n ≤ 16`.

**Degenerate cases and consistency.** Theorem 6(a) and Theorem 7 do not contradict each other: `N_k ≫ log k` gives `Σe^{−C_γN_k} < ∞`; between them (`N_k ≈ C log k` with large `C`) nothing is claimed. `N_k = 0` for infinitely many `k`: 6(a) and 6(b) both apply. `N_k = ∞` for all `k`: 6(a) is empty. `A ≤ 0`, or `A` with positive part bounded below: `N_k = 0` for large `k`, BU holds.
*Example at the threshold:* `M_l = l!(log(l+e))^{sl}`, `s > 0`, is a weight sequence with `λ_l ≈ (log l)^s`. The class is quasi-analytic for `s ≤ 1` (BU holds for all `A`), and for `s > 1` it is not (BU fails for some compact `A > 0`); [R1, Remark 8.3] reaches only `s = 4`. In finite dimension, or if `σ(A)` has a gap `(0,β)`, BU always holds, in agreement with 6(a), 6(b).
In Theorem 9 the class of `𝓑` on the closed interval `[0,T]` is enough; no extension beyond `T` is needed. In Theorem 5 `M_l/l!` log-convex is used for products and compositions, and through `λ_l` non-decreasing in Lemma 1.

**Where an error would most likely be, if there is one.**
1. Section 2.4: the order of the constants `δ, K, c, N_0`, and the bound for far blocks. The only place where the gain is not huge is the pair `a_m'g_{m−1}^+` (and its mirror image) with `|ξ ± δ| ≤ δ/2`; it is covered by Lemma 3, and the numerical check agrees.
2. Section 4.3: the passage from "small variance" to (4.5). It uses only (4.4), Plancherel and Lemma 6; note that the good `r` depends on the solution, and that `P_0 = P(s_k)` is chosen before `r`.
3. Appendix: the bookkeeping in the majorant argument. This part is not needed for the claims, because the statements file allows the quoted fact.

## Appendix. The quoted fact

**Proposition.** Let `C{M}` be quasi-analytic, `A` bounded and self-adjoint, `G ∈ C^∞(H;H)`, `G(0) = 0`, `sup‖DG‖ ≤ γ < 1`, `sup_x‖D^lG(x)‖ ≤ C_0^{l+1}M_l` for `l ≥ 1`. Then BU holds.

Let `μ_l := m_{l+1}/m_1`, `M̃_l := l!μ_l`. This is a weight sequence, and `ΣM̃_{l−1}/M̃_l = Σ1/(lλ_{l+1}) = ∞`. We have `m_{j+1} = m_1μ_j`, `m_j ≤ μ_j`, and (W3) holds for `μ`.

**Step 1. A bounded solution `x` is in `C^∞((0,∞);H)`.** `x ∈ H^1_loc` by Lemma 7. Let `v := x' ∈ L²_loc`; `(Av)' = −(I−DG(x))v`. For `ζ ∈ C_c^∞((0,∞))` and small `h` let `y_h := h^{−1}(x(·+h)−x)`, `v_h := y_h'`. As in Lemma 7
`(1−γ)‖ζv_h‖_{L²} ≤ ‖ζ'Av_h‖_{L²}+C‖ζy_h‖_{L^∞}‖v‖_{L²(supp ζ)}`. Here `Av = −x+G(x) ∈ H^1_loc`, so the first term is bounded; `‖ζy_h‖²_{L^∞} ≤ 2‖ζy_h‖_{L²}‖(ζy_h)'‖_{L²} ≤ C(1+‖ζv_h‖_{L²})`. So `‖ζv_h‖_{L²}` is bounded for `h → 0`, and `x ∈ H²_loc`.
If `x ∈ H^l_loc`, `l ≥ 2`, then `v := x^{(l)}` satisfies `(Av)' = −(I−DG(x))v+R_l`,

    R_l := (d/dt)^lG(x) − DG(x)x^{(l)} = Σ_{j=2}^lΣ_{l_1+…+l_j=l, l_i≥1} (l!/(j!l_1!⋯l_j!)) D^jG(x)[x^{(l_1)},…,x^{(l_j)}].          (A.1)

`R_l ∈ H^1_loc` (it contains only derivatives of order `≤ l−1`, which are in `H^1_loc ⊂ L^∞_loc`), `x` is locally Lipschitz, `Av ∈ H^1_loc`, and the same difference quotient argument gives `v ∈ H^1_loc`.

**Step 2. `x` is of class `C{M̃}` on every `[a,b] ⊂ (0,∞)`.** Let `0 < ρ_0 ≤ 1`, `ρ_0 < a`, `I_ρ := (a−ρ,b+ρ)`, `|·|_ρ` the norm of `L²(I_ρ;H)`, `d := ρ_0−ρ`, and

    Y_l := sup_{0<ρ<ρ_0} d^{l−1}(|x^{(l)}|_ρ+d|x^{(l+1)}|_ρ)/l!   (l ≥ 1),      Y_0 := Y_1.

Then for `i ≥ 1`: `|x^{(i)}|_ρ ≤ (i−1)!Y_{i−1}d^{−(i−1)}`, and by the one-dimensional Sobolev inequality `sup_{I_ρ}|x^{(i)}| ≤ C i!Y_id^{−i}`. In every term of (A.1) estimate one factor of maximal order `l_*` in `L²` and the others in `L^∞`. The powers of `d` add up to `−(l−1)`, and `l!/l_* ≤ j(l−1)!`. So

    |R_l|_ρ ≤ (l−1)! d^{−(l−1)} 𝓡_l,       𝓡_l := Σ_{j=2}^l C^{j+1}j m_j Σ_{l_1+…+l_j=l} Y_{l_*−1}∏'Y_{l_i}        (∏': without the factor l_*).        (A.2)

For `l ≥ 1` apply the energy estimate `(1−γ)|v|_ρ ≤ (ρ'−ρ)^{−1}|Av|_{ρ'}+|R_{l+1}|_{ρ'}` to `v = x^{(l+1)}` with `ρ'−ρ = d/(l+1)`; `Av = (−x+G(x))^{(l)} = −(I−DG(x))x^{(l)}+R_l`. As in 6.1, Step 2, this gives

    Y_l ≤ C(Y_{l−1}+𝓡_l+𝓡_{l+1})        (l ≥ 2),                                                                            (A.3)

and the right side contains only `Y_i` with `i ≤ l−1` (for `𝓡_{l+1}`: `l_*−1 ≤ l−1`, and the other `l_i ≤ (l+1)/2`). *Claim:* `Y_l ≤ BE^{(l−1)^+}μ_l(l+1)^{−2}` for all `l ≥ 0`, if `B` is chosen so that this is true for `l = 0, 1`, and then `E` large. Induction: let `p ∈ {l,l+1}` and consider a term of `𝓡_p` with `j` factors.

* Powers of `E`: `(l_*−2)^++Σ'(l_i−1)`. If `l_* ≥ 2`, this is `p−1−j ≤ (l−1)−(j−1)`. If `l_* = 1`, then all `l_i = 1`, `j = p ≤ l+1`, and it is `0 = (l−1)−(l−1)`, `l−1 ≥ max(1,j−2)`. In all cases it is at most `l−1−j/3`.
* Weights: if `l_* ≥ 2`, then `m_jμ_{l_*−1}∏'μ_{l_i} ≤ μ_1^jμ_{p−1}` by `m_j ≤ μ_j` and (W3). If `l_* = 1`, then `m_j = m_1μ_{p−1}`, and the product is `m_1μ_1^{j−1}μ_{p−1}`. And `μ_{p−1} ≤ Cμ_l`.
* Sums: `Σ_{l_1+…+l_j=p}l_*^{−2}∏'(l_i+1)^{−2} ≤ 4Σ∏(l_i+1)^{−2} ≤ C^j(p+1)^{−2}`, because `Σ_{a+b=p}(a+1)^{−2}(b+1)^{−2} ≤ C(p+1)^{−2}`.

So `𝓡_p ≤ E^{l−1}μ_l(l+1)^{−2}Σ_{j≥2}(C'BE^{−1/3})^j ≤ 2(C'B)²E^{−2/3}·E^{l−1}μ_l(l+1)^{−2}` for large `E`, and `Y_{l−1} ≤ (C'/E)BE^{l−1}μ_l(l+1)^{−2}`. By (A.3) the claim follows for `l` if `E` is large depending on `B`. Hence `sup_{[a,b]}|x^{(l)}| ≤ C^{l+1}l!μ_l` for all `l`.

**Step 3. End of the proof.** Let `x_1, x_2` be bounded solutions with `e := x_1−x_2 = 0` on `[t',∞)`, `0 < a < t'`. By Step 2 the functions `z_s := x_2+se`, `s ∈ [0,1]`, satisfy `|z_s^{(l)}| ≤ C^{l+1}l!μ_l` on `[a,t']` uniformly in `s`. By the formula of Faà di Bruno, `‖D^{j+1}G‖ ≤ C^{j+2}(j+1)!m_1μ_j` and (W3) for `μ`,
`‖(d/dt)^lDG(z_s)‖ ≤ l!Σ_{j=1}^lΣ_{l_1+…+l_j=l}C^{j+2}(j+1)m_1μ_j∏C^{l_i+1}μ_{l_i} ≤ C^{l+1}l!μ_l`. So `𝓑(t) := I−∫_0^1DG(z_s(t))ds` is of class `C{M̃}` on `[a,t']`, `⟨𝓑v,v⟩ ≥ (1−γ)|v|²`, `(Ae)' = −𝓑e`, `(Ae)(t') = 0`. By Theorem 9, (i) ⇒ (ii), for the quasi-analytic class `C{M̃}`, `e = 0` on `(a,t')`. As `a > 0` is arbitrary, `e = 0`. ∎
