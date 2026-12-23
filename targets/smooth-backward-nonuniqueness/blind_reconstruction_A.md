Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): smooth backward non-uniqueness

Read: `blind_statements_A.md`, `targets/ROLES.md`, the common rules, published literature. No other file of the project was opened.

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 (linear, smooth coupling) | **VALID**, complete proof; second independent proof | Sections 1–6; Section 9 |
| Theorem 2 (the question, answer negative) | **VALID**, complete proof from Theorem 1 | Section 7 |
| Theorem 3 (Gevrey classes, every s > 1) | **VALID**, complete proof | Sections 5 and 8 |
| Literature | abstract smooth example not found; close relatives exist and must be cited (Pliś 1960, 1961) | Section 11 |

No correction to the statements is needed. The proof gives a little more: `A` can be compact, the solutions in Theorem 2 can be arbitrarily small, and one and the same `P` and `G` serve for all `s > 1`
(Remarks 7.1, 8.3). Theorem 1 also answers, in the negative, a question of Lions and Malgrange from 1960 (Section 10).

## 0. Idea

Write `v = Ae`, `Λ = A^{-1}`. Then `v' = -(I-P)Λv`. Let `P = P_0 + Q(t)` with `P_0` constant and `Q` tiny.
For constant `P_0` which is **not symmetric**, a solution of `v' = -(I-P_0)Λv` can have an *increasing* decay rate `-(log‖v‖)'` on a long time interval
(for symmetric `P_0` the rate, computed in the right norm, can only decrease). This is used as follows.

* `Λ = N_k` on a finite-dimensional block `V_k`; the numbers `N_k` grow geometrically with a ratio slightly larger than 1. `P_0` is block diagonal, so it does not couple the blocks.
* In block `k` there is an explicit solution `u_k` whose decay rate increases from `(1-θ)N_k` to `(1+θ)N_k` during a time `τ_k ≈ 1/(k+1)²`, which is very long compared with `1/N_k`.
  It is the `n_k`-th tensor power of a solution of a 2×2 system; the tensor power makes the rotation slow compared with `N_k`.
* `N_{k+1} = (1+θ)N_k`. So when block `k` is at the end of its life and block `k+1` at the beginning of its life, block `k` decays *faster* than block `k+1`, although `N_{k+1} > N_k`.
  Therefore `‖c_{k+1}u_{k+1}‖ ≪ ‖c_k u_k‖` shortly before the switching time `t_{k+1}` and `≫` shortly after it, by factors `exp(-c N_k τ_k)`.
* Before `t_{k+1}` one switches block `k+1` on, after `t_{k+1}` one switches block `k` off. Both operations need a force that is exponentially small compared with the dominant block, so they are done by a
  rank-one `Q(t)` of size `exp(-c N_k τ_k)`. This beats all powers of `1/τ_k`, and gives all Gevrey classes `s > 1`.

Throughout, `γ ∈ (0,1/4]` (for larger `γ` use the result for `1/4`), and

    ε := γ/4 ≤ 1/16,      θ := 3ε/5 < 0.04.

`|·|` is the Euclidean norm on R² and C², `⟨·,·⟩` the real inner product, extended **bilinearly** to complexifications (so that `⟨q, f(z)⟩` is holomorphic if `f` is and `q` is fixed). Norms on complexifications are the Hermitian ones.

## 1. The 2×2 model

Let

    J = [ 0  -2 ; 1/2  0 ],     J² = -I,   ‖J‖ = 2,      y(σ) := e^{σJ} (1,0)^T = (cos σ, ½ sin σ)^T,   σ ∈ C.

So `y' = Jy`. With `|cos σ|² = ½(cosh 2 Im σ + cos 2 Re σ)`, `|sin σ|² = ½(cosh 2 Im σ − cos 2 Re σ)` we get

    |y(σ)|² = (5 cosh(2 Im σ) + 3 cos(2 Re σ))/8.                                                     (1.1)

Put `y_± := y(±π/4) = 2^{-1/2}(1, ±½)`, `|y_±|² = 5/8`, `q_± := y_±/|y_±|`. From (1.1) and from the addition formulas, for all `ξ ∈ C`,

    |y(±π/4 + ξ)|² / |y_±|²        = cosh(2 Im ξ) ∓ (3/5) sin(2 Re ξ),                                 (1.2)
    ⟨q_±, y(±π/4 + ξ)⟩ / |y_±|     = cos ξ ∓ (3/5) sin ξ.                                              (1.3)

(For (1.3): `⟨y_+, y(π/4+ξ)⟩ = ½[(cos ξ − sin ξ) + ¼(cos ξ + sin ξ)] = (5/8)cos ξ − (3/8) sin ξ`; the lower sign follows from the symmetry `ξ → −ξ`, second coordinate → −(second coordinate).)

**Lemma 1.** For `ξ ∈ C`, `|ξ| ≤ 1/4`,

    (a)  |y(±π/4 + ξ)|          ≤ |y_±| exp( ∓(3/5) Re ξ + 2|ξ|² ),
    (b)  |⟨q_±, y(±π/4 + ξ)⟩|   ≥ |y_±| exp( ∓(3/5) Re ξ − |ξ|² ).

*Proof.* (a) Let `ξ = a + ib`. For `|u| ≤ 1/2`: `cosh u − 1 ≤ ½u² cosh(1/2) ≤ 0.57u²` and `|sin u − u| ≤ |u|³/6 ≤ u²/12`. So the right side of (1.2) is at most
`1 ∓ (6/5)a + 2.28 b² + 0.2 a² ≤ exp(∓(6/5)a + 4|ξ|²)`. Take the square root.
(b) Let `w := cos ξ ∓ (3/5) sin ξ − 1`. We have `|cos ξ − 1| ≤ cosh|ξ| − 1 ≤ 0.52|ξ|²` and `|sin ξ − ξ| ≤ sinh|ξ| − |ξ| ≤ 0.18|ξ|³ ≤ 0.045|ξ|²`, so
`|w ± (3/5)ξ| ≤ 0.55|ξ|²` and `|w| ≤ 0.74|ξ| ≤ 0.185`. Then `|log(1+w) − w| ≤ |w|²/(2(1−|w|)) ≤ 0.34|ξ|²`, and `|log(1+w) ± (3/5)ξ| ≤ 0.9|ξ|²`. Take real parts and use (1.3). ∎

## 2. Blocks and parameters

Let `N_0 ≥ 1` be a large number that is fixed in Section 5. For `k = 0,1,2,…` put

    N_k := N_0 (1+θ)^k,    n_k := ⌈N_k/(k+1)²⌉ ∈ N,    α_k := εN_k/n_k,    τ_k := π/(2α_k) = π n_k/(2εN_k),
    t_0 := 0,  t_{k+1} := t_k + τ_k,   t_* := Σ_k τ_k,      w_k := min(τ_k, τ_{k+1})/100.

Since `N_k/(k+1)² ≤ n_k ≤ N_k/(k+1)² + 1`,

    π/(2ε(k+1)²) ≤ τ_k ≤ (π/2ε)( (k+1)^{-2} + N_k^{-1} ),       hence 0 < t_* < ∞,                     (2.1)
    w_k ≥ π/(200 ε (k+2)²),      εN_k w_k ≥ π N_k/(200 (k+2)²),                                        (2.2)
    α_k w_k ≤ π/200,     α_{k+1} w_k ≤ π/200.                                                           (2.3)

Let `V_k := (R²)^{⊗ n_k}` with the tensor product inner product (`dim V_k = 2^{n_k} < ∞`), and `H := ⊕_{k≥0} V_k`, which is isometric to ℓ². For a 2×2 matrix `M` let `M^{(i)}` be the operator on `V_k`
that acts as `M` on the `i`-th factor and as the identity on the other factors; `‖M^{(i)}‖ = ‖M‖`. Define

    A := ⊕_k N_k^{-1} I_{V_k},          P_0 := ⊕_k P_{0,k},     P_{0,k} := (ε/n_k) Σ_{i=1}^{n_k} J^{(i)}.

`A` is bounded, self-adjoint, positive, injective (and compact). `‖P_0‖ ≤ ε‖J‖ = 2ε = γ/2`.

**The explicit solution in block k.** For `z ∈ C` let

    u_k(z) := e^{-N_k(z−t_k)} · y( −π/4 + α_k(z−t_k) )^{⊗ n_k}.

This is an entire function with values in the complexification of `V_k`, real for real `z`. Because `y' = Jy` and `α_k = εN_k/n_k`, the product rule gives

    u_k' = −N_k u_k + α_k Σ_i J^{(i)} u_k = −N_k (I − P_{0,k}) u_k.                                    (2.4)

For real `t` we have `|y(σ)|² ≥ 1/4`, so `u_k(t) ≠ 0`, and `‖P_{0,k}‖ ≤ 1/8` gives

    −(9/8)N_k ≤ (d/dt) log‖u_k(t)‖ ≤ −(7/8)N_k,       ‖u_k^{(m)}(t)‖ ≤ (9N_k/8)^m ‖u_k(t)‖.            (2.5)

The angle `−π/4 + α_k(z−t_k)` equals `−π/4` at `t_k` and `+π/4` at `t_{k+1}`.

**Normalization.** Let `c_0 := 1` and define `c_{k+1} > 0` by `c_{k+1}‖u_{k+1}(t_{k+1})‖ = c_k‖u_k(t_{k+1})‖`, that is,

    c_{k+1}/c_k = e^{-N_kτ_k} |y_+|^{n_k} / |y_-|^{n_{k+1}}.                                            (2.6)

## 3. The two quotients

Let `p_k^± := q_±^{⊗ n_k} ∈ V_k`, unit vectors. Define the meromorphic functions

    B_k(z) := c_{k+1} u_{k+1}(z) / ( c_k ⟨p_k^+, u_k(z)⟩ ),         B̃_k(z) := c_k u_k(z) / ( c_{k+1} ⟨p_{k+1}^-, u_{k+1}(z)⟩ ).

**Lemma 2.** Let `ζ ∈ C`, `|Im ζ| ≤ w_k/2`, `w_k/2 ≤ |Re ζ| ≤ 5w_k/2`, and `g_k := (3/20) ε N_k w_k`.
If `Re ζ < 0`, then `B_k` is holomorphic at `t_{k+1}+ζ` and `‖B_k(t_{k+1}+ζ)‖ ≤ e^{-g_k}`. If `Re ζ > 0`, then `B̃_k` is holomorphic at `t_{k+1}+ζ` and `‖B̃_k(t_{k+1}+ζ)‖ ≤ e^{-g_k}`.

*Proof.* At `z = t_{k+1}+ζ` the angle in block `k` is `π/4 + α_kζ` and the angle in block `k+1` is `−π/4 + α_{k+1}ζ`. We use `‖y^{⊗n}‖ = |y|^n`, `⟨q^{⊗n}, y^{⊗n}⟩ = ⟨q,y⟩^n` and (2.6):

    ‖B_k(t_{k+1}+ζ)‖ = e^{−(N_{k+1}−N_k)Re ζ} · ( |y(−π/4+α_{k+1}ζ)|/|y_-| )^{n_{k+1}} · ( |y_+| / |⟨q_+, y(π/4+α_kζ)⟩| )^{n_k},
    ‖B̃_k(t_{k+1}+ζ)‖ = e^{+(N_{k+1}−N_k)Re ζ} · ( |y(π/4+α_kζ)|/|y_+| )^{n_k} · ( |y_-| / |⟨q_-, y(−π/4+α_{k+1}ζ)⟩| )^{n_{k+1}}.

Since `|Im ζ| ≤ |Re ζ|`, we have `|ζ|² ≤ 2|Re ζ|² ≤ 5w_k|Re ζ|` and `|ζ| ≤ 3.6 w_k`; by (2.3), `α_k|ζ|, α_{k+1}|ζ| ≤ 3.6π/200 < 1/4`. So Lemma 1 applies (in particular the denominators do not vanish).
With `n_kα_k = εN_k` and `(3/5)ε = θ`,

    log‖B_k(t_{k+1}+ζ)‖ ≤ −(N_{k+1}−N_k)Re ζ + θN_{k+1}Re ζ + θN_kRe ζ + ε(2N_{k+1}α_{k+1} + N_kα_k)|ζ|²
                        = [ (1+θ)N_k − (1−θ)N_{k+1} ] Re ζ + ε(2N_{k+1}α_{k+1} + N_kα_k)|ζ|²,
    log‖B̃_k(t_{k+1}+ζ)‖ ≤ −[ (1+θ)N_k − (1−θ)N_{k+1} ] Re ζ + ε(2N_kα_k + N_{k+1}α_{k+1})|ζ|².

Now `N_{k+1} = (1+θ)N_k`, so the square bracket is `θ(1+θ)N_k ≥ θN_k = 0.6 εN_k`. By (2.3) and `θ < 0.04` the last terms are at most `εN_k · 3.08 · (π/200)w_k^{-1} · 5w_k|Re ζ| ≤ 0.25 εN_k|Re ζ|`.
In the first case `Re ζ = −|Re ζ|`, in the second `Re ζ = |Re ζ|`; in both cases the logarithm is at most `−0.35 εN_k|Re ζ| ≤ −0.35 εN_kw_k/2 ≤ −g_k`. ∎

## 4. Definition of P and e; the equation

Let `h ∈ C^∞(R)`, `h = 0` on `(−∞,0]`, `h = 1` on `[1,∞)`, `0 ≤ h ≤ 1`. For `k ≥ 0` let

    a_{k+1}(t) := h( (t − t_{k+1} + 2w_k)/w_k ),      b_k(t) := 1 − h( (t − t_{k+1} − w_k)/w_k ),      a_0 := 1,      χ_k := a_k b_k.

`a_{k+1}` rises from 0 to 1 on `W_k^- := [t_{k+1}−2w_k, t_{k+1}−w_k]` (block `k+1` is switched on), `b_k` falls from 1 to 0 on `W_k^+ := [t_{k+1}+w_k, t_{k+1}+2w_k]` (block `k` is switched off).
The intervals `S_k := [t_{k+1}−2w_k, t_{k+1}+2w_k]`, `k ≥ 0`, lie in `(0,t_*)` and are pairwise disjoint, because `2w_k + 2w_{k+1} ≤ τ_{k+1}/25` and `2w_0 ≤ τ_0/50`. Hence, for `0 ≤ t < t_*`:

* on `S_k` only `χ_k` and `χ_{k+1}` can be non-zero, `χ_k = b_k`, `χ_{k+1} = a_{k+1}`; and `χ_k = 1` on `W_k^-`, `χ_{k+1} = 1` on `W_k^+`, `χ_k = χ_{k+1} = 1` between them;          (4.1)
* on `[t_k,t_{k+1}]` minus the `S_j`'s, `χ_k = 1` and all other `χ_j` vanish.

Define

    e(t) := Σ_k χ_k(t) c_k N_k u_k(t)   for 0 ≤ t < t_*,         e(t) := 0  for t ≥ t_*,

`P(t) := P_0 + Q(t)`, where, with `x_{(k)}` the `V_k`-component of `x ∈ H`,

    Q(t)x := a_{k+1}'(t) N_k^{-1} ⟨p_k^+, x_{(k)}⟩ B_k(t) ∈ V_{k+1}          for t ∈ W_k^-,
    Q(t)x := b_k'(t) N_{k+1}^{-1} ⟨p_{k+1}^-, x_{(k+1)}⟩ B̃_k(t) ∈ V_k        for t ∈ W_k^+,              (4.2)
    Q(t)  := 0                                                               for all other t ∈ R.

(By Lemma 2 with real `ζ` the functions `B_k`, `B̃_k` are smooth in a neighbourhood of these windows.)

**The equation.** On `[0,t_*)` the sum defining `e` is locally finite, `Ae = Σχ_kc_ku_k`, and by (2.4)

    (Ae)' = −Σ_k χ_kc_kN_k(I−P_{0,k})u_k + Σ_k χ_k'c_ku_k = −(I−P_0)e + f,       f := Σ_k χ_k'c_ku_k.

On `W_k^-`: `f = a_{k+1}'c_{k+1}u_{k+1}` and `e_{(k)} = c_kN_ku_k` by (4.1), so `Qe = a_{k+1}' c_k⟨p_k^+,u_k⟩B_k = a_{k+1}'c_{k+1}u_{k+1} = f`.
On `W_k^+`: `f = b_k'c_ku_k` and `e_{(k+1)} = c_{k+1}N_{k+1}u_{k+1}`, so `Qe = b_k'c_{k+1}⟨p_{k+1}^-,u_{k+1}⟩B̃_k = b_k'c_ku_k = f`. Elsewhere `f = 0` and `Q = 0`. Hence

    (Ae)' = −(I − P(t))e       on [0,t_*), and trivially on (t_*,∞).                                    (4.3)

**e(t) ≠ 0 for t < t_*.** For every `t ∈ [0,t_*)` some `χ_k(t) = 1`, and `u_k(t) ≠ 0`; the blocks are orthogonal.

## 5. Q is small, smooth, and in every Gevrey class s > 1

Let `t ∈ W_k^-`. The closed disc of radius `w_k/2` around `t` is contained in `{t_{k+1}+ζ : |Im ζ| ≤ w_k/2, −5w_k/2 ≤ Re ζ ≤ −w_k/2}`. By Lemma 2 and Cauchy's estimates `‖B_k^{(j)}(t)‖ ≤ j!(2/w_k)^j e^{-g_k}`.
In the same way `‖B̃_k^{(j)}(t)‖ ≤ j!(2/w_k)^je^{-g_k}` on `W_k^+`. Since `|a_{k+1}^{(l)}|, |b_k^{(l)}| ≤ w_k^{-l} sup|h^{(l)}|`, the Leibniz rule gives, for all `t ∈ W_k^- ∪ W_k^+` and `m ≥ 0`,

    ‖Q^{(m)}(t)‖ ≤ N_k^{-1} w_k^{-m-1} e^{-g_k} Σ_{j=0}^m C(m,j) j! 2^j sup|h^{(m−j+1)}| =: H_m · e^{-g_k}/(N_kw_k^{m+1}).       (5.1)

Here `C(m,j)` is the binomial coefficient; `H_m` depends only on `m` and `h`.

**Smoothness.** `Q` is `C^∞` on `(−∞,t_*)`: the windows are locally finite there, and at the end points of the windows all derivatives of `a_{k+1}'`, `b_k'` vanish. By (2.2), `w_k^{-1} ≤ 200ε(k+2)²/π` and
`g_k ≥ (3π/4000) N_0(1+θ)^k/(k+2)²`; so for each fixed `m` the bound (5.1) tends to 0 as `k → ∞`. Hence all derivatives of `Q` tend to 0 as `t ↑ t_*`, and `Q`, being 0 for `t ≥ t_*`, belongs to `C^∞(R; L(H))`.
Moreover `Q = 0` outside `[0,t_*]`, so `P = P_0` outside `[0,t_*]`.

**Size.** For `m = 0`, (5.1) and (2.2) give `‖Q(t)‖ ≤ H_0/(N_kw_k) ≤ (200εH_0/(πN_0)) sup_k (k+2)²(1+θ)^{-k}`. Fix `N_0` so large that this is at most `γ/2`. Then `sup_t‖P(t)‖ ≤ γ/2 + γ/2 = γ`.

**Gevrey bound.** Let `s > 1` be given, `s' := (1+s)/2`, `β := (s−1)/2 > 0`. Choose `h` with `sup|h^{(m)}| ≤ C^{m+1}(m!)^{s'}` (for example the normalized primitive of
`exp(−x^{−1/(s'−1)} − (1−x)^{−1/(s'−1)})` on `(0,1)`). Because `C(m,j) j! ((m−j+1)!)^{s'} ≤ (m+1)^{s'} m! ((m−j)!)^{s'−1} ≤ (m+1)^{s'}(m!)^{s'}`, we have `H_m ≤ C_1^{m+1}(m!)^{s'}`.
Put `X_k := (k+2)²`. Then `w_k^{-1} ≤ CX_k`, and `g_k ≥ κX_k^{1/β}` with a constant `κ > 0`, because `(1+θ)^k(k+2)^{−2−2/β}` has a positive minimum over `k ≥ 0`. Therefore, for all `t` and `m`,

    ‖Q^{(m)}(t)‖ ≤ C_2^{m+1}(m!)^{s'} sup_{X>0} X^{m+1}e^{−κX^{1/β}} = C_2^{m+1}(m!)^{s'} ( β(m+1)/(eκ) )^{β(m+1)} ≤ C_3^{m+1}(m!)^{s'+β} = C_3^{m+1}(m!)^s.

Since `P_0` is constant, `‖P^{(m)}(t)‖ ≤ C^{m+1}(m!)^s` for all `t` and `m`. This is the part of Theorem 3 that concerns `P`.

## 6. Smoothness of e; end of the proof of Theorem 1

By (2.5) and the normalization, `c_k‖u_k(t_k)‖ = c_{k−1}‖u_{k−1}(t_k)‖ ≤ e^{−(7/8)N_{k−1}τ_{k−1}} c_{k−1}‖u_{k−1}(t_{k−1})‖`, so `c_k‖u_k(t_k)‖ ≤ ‖u_0(0)‖e^{−(7/8)N_{k−1}τ_{k−1}}` for `k ≥ 1`.
On the support of `χ_k` (`k ≥ 1`) we have `t ≥ t_k − 2w_{k−1}`, and `(9/8)N_k·2w_{k−1} ≤ (9/4)(1.04)N_{k−1}τ_{k−1}/100 ≤ N_{k−1}τ_{k−1}/8`. So by (2.5) and (2.1)

    c_k‖u_k(t)‖ ≤ ‖u_0(0)‖ e^{−(3/4)N_{k−1}τ_{k−1}} ≤ ‖u_0(0)‖ exp( −3πN_{k−1}/(8εk²) )      on supp χ_k ∩ [0,t_*), k ≥ 1.

By (2.5), (2.2) and the Leibniz rule, `‖(χ_kc_kN_ku_k)^{(m)}(t)‖ ≤ C_m N_k(N_k + (k+2)²)^m exp(−3πN_{k−1}/(8εk²))`, which tends to 0 as `k → ∞` because `N_k` grows geometrically. At every time at most two terms of the sum are non-zero.
So `e ∈ C^∞([0,t_*);H)` and every derivative of `e` tends to 0 as `t ↑ t_*`. Therefore `e`, extended by 0, is in `C^∞([0,∞);H)`, all its derivatives are bounded, and (4.3) holds on `[0,∞)`. **Theorem 1 is proved.** ∎

## 7. Theorem 2

Fix `φ ∈ C^∞(R)` with `φ = 1` on `(−∞,1]`, `φ = 0` on `[4,∞)`, `0 ≤ φ ≤ 1`. For `R > 0` let `Φ_R(ξ) := φ(‖ξ‖²/R²)ξ` on `ℓ²`. Then `Φ_R(ξ) = ξ` for `‖ξ‖ ≤ R`, `Φ_R = 0` for `‖ξ‖ ≥ 2R`, `‖Φ_R‖ ≤ 2R`,
`DΦ_R(ξ)h = φh + 2φ'R^{-2}⟨ξ,h⟩ξ`, so `sup‖DΦ_R‖ ≤ M := 1 + 8 sup|φ'|`, which does not depend on `R`. All derivatives of `Φ_R` are bounded (it is a smooth function of a quadratic polynomial, times a linear map, with bounded support; see also 8.1).

Given `γ ∈ (0,1/4]`, apply Theorem 1 with `γ_1 := γ/(2M)`; let `A, P, t_*, e` be the result. `P` is constant for `t ≤ −T` and for `t ≥ T`, for some `T`; let `P_∞` be its value for `t ≥ T`. Define `Π(η) := P(−log η)` for `η > 0` and `Π(η) := P_∞` for `η ≤ 0`.
Then `Π` is constant for `η ≤ e^{−T}` and for `η ≥ e^{T}`; so `Π ∈ C^∞(R; L(ℓ²))`, all derivatives are bounded, `sup‖Π‖ ≤ γ_1`.

On `H := ℓ² ⊕ R ≅ ℓ²` let

    𝐀 := A ⊕ 1,          G(ξ,η) := ( Π(η)Φ_R(ξ), 0 ),         R > 0 so small that 2R sup‖Π'‖ ≤ γ/2.

`𝐀` is bounded, injective, positive and self-adjoint. `G ∈ C^∞(H;H)`, `G(0) = 0`, all derivatives `D^kG`, `k ≥ 1`, are bounded, and
`‖DG(ξ,η)(h,k)‖ ≤ γ_1M‖h‖ + 2R sup‖Π'‖|k| ≤ (γ/2)(‖h‖+|k|) ≤ γ‖(h,k)‖`.
For `x = (ξ,η)` equation (1.1) of the statements (with `𝐀` in place of `A`) reads

    (Aξ)' = −ξ + Π(η)Φ_R(ξ),        η' = −η.

Let `r > 0` with `r sup‖e‖ ≤ R` and

    x_1(t) := ( r e(t), e^{−t} ),        x_2(t) := ( 0, e^{−t} ),        t ≥ 0.

Since `Π(e^{−t}) = P(t)`, `Φ_R(re) = re` and `Φ_R(0) = 0`, both are solutions. They are bounded and `C^∞` on `[0,∞)`, belong to `H^1(0,∞)` and decay like `e^{−t}` (`e` vanishes for `t ≥ t_*`).
Finally `x_1(t) = x_2(t)` for `t ≥ t_*` and `x_1(t) − x_2(t) = (re(t),0) ≠ 0` for `0 ≤ t < t_*`. **Theorem 2 is proved**, and the answer to the question is negative. ∎

**Remark 7.1 (small solutions).** With `ρ > 0`, `Π(η/ρ)` instead of `Π(η)`, `ρe^{−t}` instead of `e^{−t}` and `2R sup‖Π'‖ ≤ γρ/2`, everything above remains true and `sup‖x_i‖ ≤ R + ρ` is as small as we like. So the "preliminary question"
in Section 5 of Nazarov–Zumbrun (can backward uniqueness of *small* bounded solutions fail for `G` with *small* Lipschitz norm?) has the answer yes, even for smooth `G`.

## 8. Theorem 3 for G

Let `s > 1`. Take `P` as in Section 5 with `‖P^{(m)}‖ ≤ C^{m+1}(m!)^s` and `φ` with `sup|φ^{(m)}| ≤ C^{m+1}(m!)^s`. Constants `C` may change from line to line but do not depend on `m`, `x`.
For a smooth map `F` between Hilbert spaces let `T_mF(x)[h] := D^mF(x)[h,…,h]/m!` (the `m`-th Taylor coefficient of `λ ↦ F(x+λh)` at `λ = 0`). By polarization `‖D^mF(x)‖ ≤ (m^m/m!)·m!·sup_{‖h‖≤1}‖T_mF(x)[h]‖ ≤ e^m m! sup_{‖h‖≤1}‖T_mF(x)[h]‖`.
So it suffices to show `‖T_mG(x)[h]‖ ≤ C^{m+1}(m!)^{s−1}` for `‖h‖ ≤ 1`.

**8.1. `Φ_R`.** Let `‖ξ‖ ≤ 2R`, `‖h‖ ≤ 1`. Then `‖ξ+λh‖²/R² = ‖ξ‖²/R² + λb + λ²c` with `|b| ≤ 4/R`, `0 ≤ c ≤ 1/R²`. The Taylor coefficient of `λ ↦ φ(‖ξ+λh‖²/R²)` of order `m` is
`Σ_{i+2j=m} φ^{(i+j)}(‖ξ‖²/R²)/(i+j)! · C(i+j,i) b^i c^j`, and is bounded by `Σ_{i+2j=m} C^{i+j+1}((i+j)!)^{s−1}2^{i+j}(4/R)^i R^{−2j} ≤ C^{m+1}(m!)^{s−1}`. Multiplication by `ξ+λh` preserves this form of the bound.
For `‖ξ‖ > 2R` all derivatives vanish. So `‖T_mΦ_R(ξ)[h]‖ ≤ C^{m+1}(m!)^{s−1}`.

**8.2. `Π`.** Here `P` is constant outside `[0,t_*]`. Outside `[e^{−t_*},1]` all derivatives of `Π` vanish. Let `η ∈ [e^{−t_*},1]` and `ρ := ½e^{−t_*}`. For complex `|λ| ≤ ρ` we have `|λ/η| ≤ ½` and `|log(1+λ/η)| ≤ log 2 < 1`. So by Cauchy's estimates the coefficient of `λ^m` in `(−log(1+λ/η))^j`
is at most `ρ^{−m}` in modulus. The composition of Taylor expansions gives `T_mΠ(η)[1] = Σ_{j=0}^m (P^{(j)}(−log η)/j!)·[λ^m](−log(1+λ/η))^j`, so `‖T_mΠ(η)[1]‖ ≤ Σ_{j≤m}C^{j+1}(j!)^{s−1}ρ^{−m} ≤ C^{m+1}(m!)^{s−1}`.

**Product.** `T_mG(ξ,η)[(h,k)] = ( Σ_{i+j=m} k^i T_iΠ(η)[1] T_jΦ_R(ξ)[h], 0 )`, which is bounded by `(m+1)C^{m+2}(m!)^{s−1} ≤ C^{m+1}(m!)^{s−1}` for `‖h‖,|k| ≤ 1`. Hence `‖D^mG(x)‖ ≤ C^{m+1}(m!)^s` for all `x` and `m ≥ 1`. **Theorem 3 is proved.** ∎

**Remark 8.3 (one example for all s > 1).** There are step functions `h` as in Section 4 with `sup|h^{(m)}| ≤ C^{m+1}m!(log(m+2))^{2m}` (Hörmander, *The Analysis of Linear Partial Differential Operators I*, Theorem 1.3.5, with `a_j = c/((j+2)log²(j+2))`; take the primitive),
and then `φ(x) := 1 − h((x−1)/3)`. These functions are Gevrey of every order `> 1`, and the parameters `N_k, n_k, τ_k` do not depend on `s`. So the same `P` and `G` satisfy the bounds of Theorem 3 for every `s > 1`, with constants depending on `s`.
More precisely `‖P^{(m)}‖ ≤ C^{m+1}m!(log(m+2))^{4m}`: in `sup_k X_k^{m+1}e^{−g_k}` the indices `k+2 ≤ K log(m+2)` give at most `(K log(m+2))^{2m+2}`, and for `k+2 > K log(m+2)`, `K` large, we have `g_k ≥ 2(m+1)log(k+2)`, so these terms are at most 1.

## 9. A second construction (2×2 blocks), independent of Sections 1–3

This proves Theorems 1 and 2 once more. It is the abstract form of Pliś's elliptic operator (Section 11). Here the large part of `P(t)` is affine in `t` near `[0,t_*]` instead of constant, and all blocks are two-dimensional.

**Parameters.** `ε := γ/4`, `τ_k := (k+40)^{−4/3}`, `t_0 := 0`, `t_{k+1} := t_k+τ_k`, `t_* := Στ_k`, `w_k := τ_k/80`, `δ_k := t_k+2τ_k`, `N_0 ≥ 1` large, `N_{k+1} := N_k(1+(ε/5)τ_k^{1/2})`, `μ_k := εN_k`. Then

    τ_{k+1} ≥ (9/10)τ_k,     t_* ≤ τ_0 + 3·40^{−1/3} < 0.9,     0 < δ_k ≤ t_*+2τ_0 < 1,     N_{k+1} ≤ 1.02 N_k,
    log(N_k/N_0) ≥ (ε/10) Σ_{j<k} (j+40)^{−2/3} ≥ (3ε/10)( (k+40)^{1/3} − 40^{1/3} ).

So `N_k` grows faster than every power of `k`, and for every `M` there is `c_M > 0` with `N_kτ_k^M ≥ c_MN_0` for all `k`, and `N_kτ_k^M → ∞`.     (9.1)

**Block solution.** For `Re z < δ_k` let `ψ_k(z) := (δ_k−z)^{1/2}`, `G_k(z) := −N_k(z−t_k) − (2/3)μ_k(δ_k−z)^{3/2}`, `u_k := e^{G_k}(1,ψ_k)^T`. Then `G_k' = −N_k+μ_kψ_k`, `ψ_k' = −1/(2ψ_k)`, and therefore

    u_k' = −N_k(I − P_k°(t))u_k,        P_k°(t) := ε [ 0  1 ; δ_k−t  0 ] − (2N_kψ_k(t))^{-1} [ 0  0 ; 1  0 ].           (9.2)

The decay rate is `N_k(1−εψ_k(t))`: it increases, because `ψ_k` decreases from `(2τ_k)^{1/2}` at `t_k` to `τ_k^{1/2}` at `t_{k+1}`.

**Operators.** `H := ⊕_kR²`, `A := ⊕N_k^{-1}I_2`. Let `h, a_k, b_k, χ_k, W_k^±` be as in Section 4 with the new `t_k, w_k` (again the intervals `[t_{k+1}−2w_k,t_{k+1}+2w_k]` are disjoint). Let `ϰ ∈ C_c^∞(R)`, `ϰ = 1` on `[−1/8,9/8]`, `supp ϰ ⊂ [−1/4,5/4]`, `0 ≤ ϰ ≤ 1`,
and let `ℓ ∈ C^∞(R)`, `ℓ(t) = t` on `[0,t_*]`, `|ℓ| ≤ 1`, `ℓ` constant outside a compact interval. Let `c_0 := 1`, `c_{k+1}e^{G_{k+1}(t_{k+1})} := c_ke^{G_k(t_{k+1})}`, and

    B_k := c_{k+1}u_{k+1}/(c_ke^{G_k}),        B̃_k := c_ku_k/(c_{k+1}e^{G_{k+1}}),
    P(t) := ε ⊕_k [ 0  1 ; δ_k−ℓ(t)  0 ] + Q_1(t) + Q_2(t),        Q_1(t) := −⊕_k ϰ((t−t_k)/τ_k) (2N_kψ_k(t))^{-1} [ 0  0 ; 1  0 ],
    Q_2(t)x := a_{k+1}'(t)N_k^{-1} (x_{(k)})_1 B_k(t)  on W_k^-,      Q_2(t)x := b_k'(t)N_{k+1}^{-1} (x_{(k+1)})_1 B̃_k(t)  on W_k^+,      Q_2 := 0 elsewhere,
    e := Σ_k χ_kc_kN_ku_k on [0,t_*),   e := 0 on [t_*,∞),

`(·)_1` being the first coordinate. On `supp χ_k ∩ [0,t_*) ⊂ [t_k−τ_k/8, t_{k+1}+τ_k/8]` block `k` of `P−Q_2` equals `P_k°(t)`. As in Section 4, `(Ae)' = −(I−P+Q_2)e + Σχ_k'c_ku_k` and `Q_2e = Σχ_k'c_ku_k`, so `(Ae)' = −(I−P)e`; and `e(t) ≠ 0` for `t < t_*`.

**Lemma 3.** For `ζ` as in Lemma 2, `‖B_k(t_{k+1}+ζ)‖ ≤ 2e^{−g_k}` if `Re ζ < 0`, `‖B̃_k(t_{k+1}+ζ)‖ ≤ 2e^{−g_k}` if `Re ζ > 0`, where now `g_k := (1/30)μ_kτ_k^{1/2}w_k`.

*Proof.* `B_k(t_{k+1}+ζ) = e^{E_k(ζ)}(1,ψ_{k+1})^T` and `B̃_k(t_{k+1}+ζ) = e^{−E_k(ζ)}(1,ψ_k)^T` with `E_k(ζ) := [G_{k+1}(t_{k+1}+·) − G_k(t_{k+1}+·)]_0^ζ`; the vectors have norm at most 2.
Note `δ_k − t_{k+1} = τ_k`, `δ_{k+1} − t_{k+1} = 2τ_{k+1}`, and `|ζ| ≤ 3.6w_k = 0.045τ_k`. Taylor's formula with `|ψ_k'|,|ψ_{k+1}'| ≤ ½(0.9τ_k)^{−1/2} ≤ 0.53τ_k^{−1/2}` on the segment gives

    E_k(ζ) = D_kζ + R_k(ζ),    D_k = −(N_{k+1}−N_k) + μ_{k+1}(2τ_{k+1})^{1/2} − μ_kτ_k^{1/2} ≥ μ_kτ_k^{1/2}( −1/5 + 1.8^{1/2} − 1 ) ≥ (1/8)μ_kτ_k^{1/2},
    |R_k(ζ)| ≤ ½·0.53(μ_k+μ_{k+1})τ_k^{−1/2}|ζ|² ≤ 0.6μ_kτ_k^{−1/2}·5w_k|Re ζ| = 0.0375 μ_kτ_k^{1/2}|Re ζ|.

So `Re(±E_k(ζ)) ≤ −0.0875 μ_kτ_k^{1/2}|Re ζ| ≤ −0.0437μ_kτ_k^{1/2}w_k ≤ −g_k`, with the sign `+` if `Re ζ < 0` and `−` if `Re ζ > 0`. ∎

**End of the proof.** As in Section 5, `‖Q_2^{(m)}(t)‖ ≤ 2H_me^{−g_k}/(N_kw_k^{m+1})` on `W_k^±`. On the support of the `k`-th term of `Q_1` we have `δ_k−t ≥ (3/4)τ_k`, so `ψ_k^{-1}` is holomorphic and bounded by `2τ_k^{−1/2}` in the disc of radius `τ_k/4` around `t`;
hence the `m`-th derivative of this term is at most `K_m/(N_kτ_k^{m+1/2})`, with `K_m` depending only on `m, ϰ`. By (9.1) all these bounds tend to 0 as `k → ∞`, and for `m = 0` they are at most `C/N_0`. So `P ∈ C^∞(R;L(H))`, `P` is constant outside a compact interval, and `‖P(t)‖ ≤ ε max(1, sup_k|δ_k−ℓ(t)|) + C/N_0 ≤ 2ε + C/N_0 ≤ γ` for large `N_0`.
On `supp χ_k ∩ [0,t_*)` we have `εψ_k ≤ 0.01`, so `−N_k ≤ G_k' ≤ −0.99N_k` and `c_ke^{G_k(t)} ≤ C exp(−0.99N_{k−1}τ_{k−1} + 2N_kw_{k−1}) ≤ C exp(−½N_{k−1}τ_{k−1})` for `k ≥ 1`; by (9.1) this beats all powers of `N_k` and of `1/τ_k`. By (9.2) (the derivatives of `P_k°` are bounded there uniformly in `k`) `‖u_k^{(m)}‖ ≤ C_mN_k^m‖u_k‖`.
So `e ∈ C^∞([0,∞);H)` with bounded derivatives. This proves Theorem 1 again, and Section 7 gives Theorem 2. ∎

(The term `Q_1` has only the size `1/N_k`, so this version gives Gevrey classes of large order only. For Theorem 3 I use Sections 1–6.)

## 10. Consequence: a question of Lions and Malgrange

Let `A, P, e` be as in Theorem 1, `V := D(A^{−1/2})` with `‖u‖_V := ‖A^{−1/2}u‖` (dense and continuously embedded in `H = ℓ²`), and

    a(t;u,v) := ⟨ (I−P(t)) A^{−1/2}u, A^{−1/2}v ⟩,        u,v ∈ V;        u(t) := A^{1/2}e(t).

Then `t ↦ a(t;·,·)` is `C^∞` (even Gevrey of every order `s > 1`) with values in the bounded forms on `V`, `|a(t;u,v) − ((u,v))_V| ≤ γ‖u‖_V‖v‖_V`, `Re a(t;v,v) ≥ (1−γ)‖v‖_V²` (also after complexification), `u ∈ C^∞([0,∞);V)`, and for `v ∈ V`

    a(t;u(t),v) = ⟨(I−P)e, A^{−1/2}v⟩ = −⟨Ae', A^{−1/2}v⟩ = −⟨A^{1/2}e', v⟩ = −⟨u'(t),v⟩.

So `u(t)` is in the domain of the operator `A(t)` associated with the form `a(t;·,·)`, `u' + A(t)u = 0`, `u(t) ≠ 0` for `t < t_*` and `u(t) = 0` for `t ≥ t_*`. This answers in the negative Problem 3.4 of Lions–Malgrange (1960), who ask whether their backward uniqueness theorem remains true
if `a(t;u,v)` is sufficiently regular in `t` but only satisfies `Re a(t;v,v) + λ|v|² ≥ α‖v‖²` (no symmetry of the principal part). The deviation from the symmetric, time-independent form can be as small as we like.
(For every finite smoothness `C^m` in `t` such an example is already contained implicitly in Pliś 1960, see Section 11.)

## 11. Literature

Checked in the sources: [LM], [P1], [A1] in full; the relevant passages of [NZ], [J1], [J2], [DLS], [N], [M], [DP]. The originals of [P2], [H], [A2], [Z] were not accessible to me; I use them as quoted in [A1] and in the seminar notes of Watanabe–Zuily (Séminaire EDP, Polytechnique, 1976–77, exp. 15).
Searches: web and arXiv searches in English and French; titles of the 104 works that cite [LM] in an open citation database; no citing work of [NZ] is recorded there today.

**The question itself.** [NZ, Section 5] asks exactly what is stated. I found no paper that answers it.

**The linear abstract problem.** Is a counterexample known for abstract parabolic equations with sectorial, non-symmetric, `C^∞` time-dependent forms? *I found none.* The question is Problem 3.4 of [LM].
For `t`-independent forms uniqueness holds (injectivity of analytic semigroups); [J1, Remark 8] and [J2, Remark 11] recall Problem 3.4 and state that this gives an affirmative answer in the `t`-independent case; the `t`-dependent case is not treated there. For analytic dependence on `t` uniqueness follows from analyticity of the solutions (Komatsu 1961, Kato–Tanabe 1967).
[DLS, before Proposition 3.9] cite only Miller's example for non-injective parabolic evolution operators and call the description of the kernel an important open problem; a related problem of Lunardi is in the lists [N].
The known abstract and second order parabolic counterexamples have a *symmetric* principal part that is *not smooth* in `t`: [M] (Hölder 1/6), Mandache 1998, [DP] (every modulus of continuity that violates the Osgood condition).

**Close relatives, which must be cited.** Smooth non-uniqueness is classical for the Cauchy problem of *elliptic* equations with multiple complex characteristics, and the mechanism is the same.

* [P1]: for every finite `m` an elliptic system in two variables with constant leading part `−I+N` (`N` nilpotent of order `m+3`), lower order coefficients in `C^m`, and a non-trivial `C^∞` solution that vanishes for `t ≥ 0`. The solution contains only the modes `e^{iζ_nx}`, `e^{iζ_{n+1}x/2}` with positive frequencies.
  On these modes the system is an equation `(Ae)' = −(I−P(t))e` with `A > 0` and `P ∈ C^m`, `P − N` small for high frequencies, and a constant diagonal change of variables makes `N` small. So *a `C^m` version of Theorem 1, for every finite `m`, is contained in [P1]*. The gluing scheme (consecutive waves exchange their dominance, the switching is done by
  exponentially small coefficients) is also there. In [P1] the multiplicity `m+3` limits the smoothness; Sections 1–6 correspond to letting the multiplicity grow with `k`.
* [P2], as quoted in [A1]: the fourth order elliptic operator `(D_t²+D_1²+D_2²)² + t(D_1²+D_2²)² − ½D_1⁴` loses uniqueness across `{t = 0}` after adding a suitable `C^∞` zero order term `a(t,x)`. For frozen `t` its solutions `e^{λt+ix·ξ}` have `λ = ±|ξ|(1 ∓ ½(δ−t)^{1/2}+…)`, `δ = ½(ξ_1/|ξ|)⁴`; Section 9 is the abstract version of one half of this operator.
  General theorems: [H], [A1], [A2], [Z].
* Such an elliptic equation is itself an equation `(𝐀z)' = −(I−P(t))z` with *indefinite* `𝐀`. Put `X := ∂_t²−|D|²`, `y_1 := |D|²u`, `y_2 := ε^{-1}Xu`, `z_j^± := ½(y_j ± |D|^{-1}∂_ty_j)`. Then `|D|^{-1}∂_tz_1^± = ±z_1^± ± (ε/2)(z_2^++z_2^-)` and
  `|D|^{-1}∂_tz_2^± = ±z_2^± ± (2ε)^{-1}(δ(D) − t − |D|^{-2}a|D|^{-2})(z_1^++z_1^-)`, and the coupling is small and smooth in `t` for high frequencies with `δ` and `t` small. So for indefinite `𝐀` a linear smooth counterexample seems to be available in principle from [P2] (I did not check the original, and it is not needed here).

**Verdict.** Known: the phenomenon for elliptic Cauchy problems with `C^∞` coefficients, and, implicitly, the linear statement with `P ∈ C^m` for every finite `m` ([P1]). Not found anywhere: the linear example with `A > 0` and `P ∈ C^∞` or Gevrey, the nonlinear statement (Theorem 2), and any explicit answer to Problem 3.4 of [LM] for time-dependent forms.
A paper on these theorems should credit Pliś for the mechanism and should mention [LM, 3.4].

References. [NZ] F. Nazarov, K. Zumbrun, Kinet. Relat. Models 15 (2022) 729–752, arXiv:2203.14862. [LM] J.-L. Lions, B. Malgrange, Math. Scand. 8 (1960) 277–286. [P1] A. Pliś, J. Math. Mech. 9 (1960) 557–562. [P2] A. Pliś, Comm. Pure Appl. Math. 14 (1961) 599–617.
[A1] S. Alinhac, Opérateurs elliptiques et problème de Cauchy, Journées EDP 1981, exp. 7. [A2] S. Alinhac, Ann. of Math. 117 (1983) 77–108. [H] L. Hörmander, Lecture Notes in Math. 459 (1975) 36–72. [Z] C. Zuily, Uniqueness and non-uniqueness in the Cauchy problem, Birkhäuser 1983.
[M] K. Miller, Bull. Amer. Math. Soc. 79 (1973); Arch. Rational Mech. Anal. 54 (1974) 105–117. [DP] D. Del Santo, M. Prizzi, J. Math. Pures Appl. 84 (2005), arXiv:math/0402138. [J1] J. Johnsen, Electron. Res. Arch. 27 (2019) 20–36, arXiv:1906.03117. [J2] J. Johnsen, Integral Equations Operator Theory 92 (2020), arXiv:1912.09372.
[DLS] D. Di Giorgio, A. Lunardi, R. Schnaubelt, Proc. London Math. Soc. 91 (2005). [N] Open problems in one-parameter operator semigroups theory, arXiv:2410.00416, Problem 27.
N. Mandache, Math. Phys. Anal. Geom. 1 (1998) 273–292. H. Komatsu, J. Fac. Sci. Univ. Tokyo Sect. I 9 (1961) 1–11. T. Kato, H. Tanabe, Osaka J. Math. 4 (1967) 1–4.

## 12. Checks

* **Numerical** (`code_blind_A/`, evidence only). `check_identities.py`: formulas (1.1)–(1.3) for complex arguments, and the equation `(Ae)' = −(I−P)e` of Section 4 with all tensor products written out as matrices for `n = 2,3,4` (relative residual below 1e-55 in 60-digit arithmetic).
  `check_bounds.py`: the exact expressions for `log‖B_k‖`, `log‖B̃_k‖` on the complex discs of Section 5 for ε = 1/8, 0.05, 0.01 and several `N_0`; the bound of Lemma 2 holds with a factor about 2 to spare. `check_second_construction.py`: the equation and Lemma 3 for Section 9.
* **Degenerate cases.** Uniqueness holds if `H` is finite-dimensional or `A ≥ c > 0` (ODE with bounded coefficients); if all `P(t)` commute with `A` (apply the spectral projections of `A` on `[c,∞)` and let `c → 0`); if `P(t)` is symmetric and Lipschitz (log-convexity); if `P` is constant or analytic. The example respects all this: `A` is compact, `P_0` is not symmetric,
  `P_0` commutes with `A` and only the exponentially small, non-analytic `Q(t)` does not, and `Q` does not vanish in any left neighbourhood of `t_*`.
* **Not trivial.** A rank-one `P(t)` that carries the state from one eigenvector of `A` to the next is easily made Hölder continuous of every order `< 1`, but this simplest construction is never Lipschitz: the relative step of the frequency in time `τ` is at most `C‖P'‖τ`, and the times are summable while the relative steps are not.
  The increase of the decay rate inside one block, which needs the non-symmetric part of `P`, removes this obstruction.
