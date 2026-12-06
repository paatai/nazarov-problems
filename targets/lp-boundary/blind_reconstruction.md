# Blind reconstruction — ℓ^p-relaxation with boundary (level 1)

Role: blind reconstructor. Level: **1** (only hypotheses + claimed conclusions were given).
Sources consulted for definitions only: the TeX of arXiv:2508.19411 (`data/src/P142/main.tex`, §1.3 and §6) and the TeX of
arXiv:2512.05424 (downloaded to `/tmp`, §1 and §5). **Phase 1 below was written before any other file in
`targets/lp-boundary/` was opened.** Numerical scripts live in `/tmp/blind_lp/` (not committed; evidence only).

## 0. Setting and notation

`G=(V,E)` finite, connected, simple; `V = I ⊔ B`, `I,B ≠ ∅`, `n := |I|`. Initial profile `f_0 : V → [0,1]`. At each step
`t ≥ 1` a vertex `v_t ∈ I` is chosen uniformly and independently, and `f_t(v_t) := argmin_y Σ_{w∼v_t} |y − f_{t−1}(w)|^p`;
other values are unchanged (boundary values never change). `h = h_p` is the unique p-harmonic extension of `f_0|_B`, and
`τ_p(ε) := min{t ≥ 0 : ‖f_t − h‖_∞ ≤ ε}`.

For p = 2: `P(v,w) = 1/deg(v)` for `w ∼ v`; `Q := P_{II}` (killed walk); `K := Id − Q`; `G := (Id − Q)^{−1} = Σ_k Q^k`
(`G(x,y)` = expected number of visits to y before hitting B, started at x). Standard facts used:
(F1) `G(x,y) = P_x(hit y before B) · G(y,y) ≤ G(y,y)`;
(F2) `G(v,v) = deg(v) · R_eff(v ↔ B)` (unit resistances, B shorted to one node);
(F3) the error `e_t := (f_t − h)|_I` satisfies `e_t = A_{v_t} e_{t−1}`, where `A_v` replaces coordinate v by `(Q e)(v)`
(since `h(v) = (Ph)(v)` and the error is 0 on B). Each `A_v` is entrywise nonnegative and substochastic, so the dynamics
are linear and monotone, and `‖e_t‖_∞` is non-increasing in t.

## 1. Claim (1): p = 2, `E τ_2(ε) ≤ 2n Tr(G) ⌈log₂(1/ε)⌉ ≤ 2n⁴ ⌈log₂(1/ε)⌉`

**Reconstruction: PROVED (independently).**

*Step 1 (reduction to the all-ones profile).* Since `f_0, h ∈ [0,1]` (max principle), `|e_0| ≤ 1_I`. Let `M_t := A_{v_t}⋯A_{v_1}`
(nonnegative entries) and `u_t := M_t 1_I`. Then `|e_t| ≤ M_t|e_0| ≤ u_t` entrywise, so `‖e_t‖_∞ ≤ ‖u_t‖_∞`.
`u_t` is the p=2 dynamics with boundary values 0 and interior start 1.

*Step 2 (superharmonicity is preserved).* `K u_0 = K1 = P(·,B) ≥ 0`. If `Ku ≥ 0` and v is updated, then `u'(v) = (Qu)(v)`
(so `(Ku')(v) = 0`), while for `w ≠ v` the value `(Qu')(w)` can only decrease because `u'(v) ≤ u(v)`; hence `Ku' ≥ 0`.
By induction `K u_t ≥ 0` and `u_t ≥ 0` for all t.

*Step 3 (potential).* `Φ(u) := Σ_v G(v,v) u(v) ≥ 0`, `Φ(u_0) = Tr G`. An update at v changes `u(v)` by `−(Ku)(v)`, so
`E[Φ(u_{t+1}) | F_t] = Φ(u_t) − (1/n) Σ_v G(v,v) (Ku_t)(v)`. For every `x ∈ I`, using `Ku_t ≥ 0`, (F1) and `GK = Id`:
`Σ_v G(v,v)(Ku_t)(v) ≥ Σ_v G(x,v)(Ku_t)(v) = u_t(x)`. Hence `E[Φ(u_{t+1})|F_t] ≤ Φ(u_t) − ‖u_t‖_∞ / n`.

*Step 4 (halving time).* Let `σ := min{t : ‖u_t‖_∞ ≤ 1/2}`. `Φ(u_t) + (1/n)Σ_{s<t}‖u_s‖_∞` is a nonnegative supermartingale;
optional stopping at `σ∧N` and `N→∞` (monotone convergence) give `E Σ_{s<σ} ‖u_s‖_∞ ≤ n Tr G`, and since
`‖u_s‖_∞ > 1/2` for `s < σ`, we get **`E σ ≤ 2n Tr G`**.

*Step 5 (iterate).* `T_0 := 0`, `T_k := min{t ≥ T_{k−1} : ‖e_t‖_∞ ≤ 2^{−k}}`. At `T_{k−1}`, `|e| ≤ 2^{−(k−1)} 1_I`, so by Step 1
applied to the fresh i.i.d. updates after `T_{k−1}` (strong Markov property), `T_k − T_{k−1}` is dominated by an independent
copy of σ. Thus `E T_k ≤ 2kn Tr G`, and with `k = ⌈log₂(1/ε)⌉`, `τ_2(ε) ≤ T_k`. This proves the first inequality. No log n
appears, and |B| enters only through G.

*Step 6 (`Tr G ≤ n³`).* By (F2): if v has `m ≥ 1` boundary neighbours, `R_eff ≤ 1/m` and `deg v ≤ n−1+m`, so
`G(v,v) ≤ n`. If v has none, let `d = dist(v,B) ≥ 2`. Interior vertices at distance ≥ 2 on a shortest path are not
neighbours of v, so `deg v ≤ n−d+1`, and `R_eff ≤ d`, giving `G(v,v) ≤ d(n−d+1) ≤ (n+1)²/4`. So
`Tr G ≤ n·max(n,(n+1)²/4) ≤ n³`.

Remarks. The normalisation matters: with `L_{II}^{-1} = G D^{-1}` (trace `Σ_v R_eff(v↔B)`) the analogous bound is false, e.g.
on a lollipop (clique of n/2 interior vertices joined by an interior path of length n/2 to B, true time of order n⁴). Numerics
(`check_claims.py`; 6 graphs including paths, lollipops and random graphs; 1000 runs each): `E σ / (2n Tr G) ∈ [0.15, 0.38]` and
`E Σ_{s<σ}‖u_s‖_∞ ≤ n Tr G` in all cases.

## 2. Claim (2): "every interior vertex has interior degree ≤ 2 ⇒ for every p > 1, `E τ_p(ε) ≤ 2n³ ⌈log₂(1/ε)⌉`"

The phrase is ambiguous, and the verdict depends on the reading.

**Reading A: `deg_G(v) ≤ 2` for every v ∈ I (total degree). Reconstruction: PROVED, as a corollary of (1).**
For `deg v = 2` the minimiser of `|y−a|^p+|y−b|^p` is `(a+b)/2` (strict convexity plus symmetry); for `deg v = 1` it is a.
So for every p > 1 the update is the p = 2 update, the p-harmonic extension equals the harmonic one, and τ_p = τ_2 pathwise.
`Tr G ≤ n²`: each component of `G[I]` is a path `x_1…x_k`; a cycle would be cut off from B. Internal path vertices have no
boundary edges, and at least one end touches B. Exact traces via (F2):
- one end attached and the other free: `G(x_j,x_j) = 2j` for `j<k` and `G(x_k,x_k) = k`, so Tr = k²;
- both ends attached: Tr = `k(k+2)/3`;
- k = 1: Tr = 1.

So `Tr G ≤ Σ k_i² ≤ n²`, and (1) gives `E τ_p(ε) ≤ 2n³⌈log₂(1/ε)⌉`.

**Reading B: at most 2 *interior* neighbours, any number of boundary neighbours. Then the claim is FALSE for every
p ∈ (1,2).** Counterexample (the four-vertex example noted in arXiv:2508.19411 §6 and proved in arXiv:2512.05424, Prop. "powerlower"):
- `I = {w_1,w_2}` (adjacent), `B = {a,b}` with `f_0(a)=0`, `f_0(b)=1`, each `w_i ∼ a,b`; `f_0(w_i)=0`.
- Interior degree is 1, n = 2, and `h(w_i) = 1/2`. By monotonicity `f_t ≤ h`.
- Repeated updates at the same vertex do nothing, so every sequence is, effectively, alternating.
- Write `y` for the deviation `1/2 − f` at the other vertex and `x'` for the new deviation. The update solves
  `φ(x') = (y−x')^{p−1}` with `φ(x) = (1/2+x)^{p−1} − (1/2−x)^{p−1} ≤ C_p x` on `[0,1/4]`.
- Hence one step lowers the error by at most `(C_p y)^{1/(p−1)}`, and `q = 1/(p−1) > 1`.
- With `s = y^{1−q}`, each step increases s by at most a constant, so `τ_p(ε) ≥ c_p ε^{−(2−p)/(p−1)}` for every update sequence.
- This is polynomial in 1/ε, so it contradicts `16⌈log₂(1/ε)⌉`.

Exact iteration (`check_claim2_k4.py`) with the fastest possible (alternating) sequence:

| p | ε | τ_p(ε) | claimed bound |
|---|---|---|---|
| 1.5 | 1e−3 | 506 | 160 |
| 1.5 | 1e−4 | 5008 | 224 |
| 1.25 | 1e−1 | 611 | 64 |

(Reading B with p ≥ 2 is not settled here.)

## 3. Claim (3): pinned cycle lower bound `E τ_p(ε) ≥ (n³/13) log(1/(2ε)) − 1` for `ε ≥ ½e^{−n²/1510}`

Setting I reconstructed: the cycle `0,1,…,n,0` with `B = {0}`, `I = {1,…,n}`, `f_0 = 1_I`, `f_0(0) = 0`. A lower bound needs a
specific initial profile; for `f_0 ≡ h` we have τ = 0. **Reconstruction: PROVED, with a better constant (≈ n³/6.8).**

Every interior degree is 2, so for all p > 1 the dynamics are the linear ones, `h ≡ 0`, and `e_t = f_t|_I`.
- `K = tridiag(−½,1,−½)` with eigenpairs `μ_k = 1−cos(πk/(n+1))` and `ψ_k(v) = √(2/(n+1)) sin(πkv/(n+1))`.
- `λ := μ_1`, and `μ_2/λ = 4cos²(π/(2(n+1)))`.
- `c(t) := ⟨ψ_1,e_t⟩` and `r_t := e_t − c(t)ψ_1`.
- `W := ⟨r,Kr⟩` and `U := ‖Kr‖²`, so `U ≥ μ_2 W`.

An update at v gives `e' = e − (Ke)(v)1_v`, `c' = c − (Ke)(v)ψ_1(v)`, `r' = r − (Ke)(v)Π^⊥1_v`. Using `Kr ⊥ ψ_1`, so that
`‖Ke‖² = λ²c² + U`, and `ψ_1² ≤ 2/(n+1)`:
- (a) `E[c(t+1)|F_t] = (1−λ/n)c(t)` exactly.
- (b) `E[c'^2|F] = (1−2λ/n)c² + (1/n)Σ_v ψ_1(v)²(Ke)(v)² ≤ (1−2λ/n)c² + (2/(n(n+1)))(λ²c² + U)`.
- (c) `E[W'|F] = W − (2/n)U + (1/n)Σ_v(1−λψ_1(v)²)(Ke)(v)² ≤ W − U/n + λ²c²/n`. Here (c) uses the energy norm on `ψ_1^⊥`;
  the plain ℓ² norm of r is not a Lyapunov function, because the alternating mode is not damped.

*Grönwall.* Set `ρ := (1−λ/n)^{−2}`, `κ := 1 − 2λ/μ_2 > 0` (n ≥ 2), and `X_t, Y_t, Z_t := ρ^t E[c(t)²], ρ^t E W_t, ρ^t E U_t`.
From (b), using `ρ(1−2λ/n) ≤ 1`: `X_{t+1} ≤ (1+2ρλ²/(n(n+1)))X_t + (2ρ/(n(n+1)))Z_t`.
From (c), using `ρ−1 ≤ 2ρλ/n` and `Y ≤ Z/μ_2`: `Y_{t+1} ≤ Y_t − (κρ/n)Z_t + (ρλ²/n)X_t`, hence
`Σ_{s<t} Z_s ≤ nY_0/(κρ) + (λ²/κ)Σ_{s<t} X_s`. Combining gives `X_t ≤ A + βΣ_{s<t}X_s`, so **`X_t ≤ A(1+β)^t`**, where
`A = c_0² + 2W_0/(κ(n+1))` and `β = 2ρλ²(1+1/κ)/(n(n+1))`. Therefore
`δ_t := Var c(t)/(E c(t))² ≤ (A/c_0²)(1+β)^t − 1`.

*Lower bound.* `Z_t := c(t)/‖ψ_1‖_1 ≤ ‖e_t‖_∞`, `Z_0 = 1`, `E Z_t = (1−λ/n)^t`. Because `‖e_t‖_∞` is non-increasing,
`{τ > t} = {‖e_t‖_∞ > ε} ⊇ {Z_t > ε}`. For `t ≤ T := ⌊L/(−log(1−λ/n))⌋` with `L := log(1/(2ε))` we have `E Z_t ≥ 2ε`, so
Chebyshev gives `P(τ>t) ≥ 1 − 4δ_t`. Hence `E τ ≥ (T+1)(1 − 4 max_{t≤T} δ_t)` and `T+1 ≥ (1−λ/n)(n/λ)L ≥ (1−λ/n)(2n(n+1)²/π²)L`.

*Constants (n ≥ 8, L ≤ n²/1510).*
- For `f_0 = 1_I`: `c_0 = √(2/(n+1)) cot(π/(2(n+1)))` and `W_0 = 1 − λc_0² ≤ 1`, so `(n+1)c_0² ≥ 0.786(n+1)²`.
- `κ ≥ 0.4844`, so `A/c_0² ≤ 1.0649`.
- `βT ≤ 30.71 L/(n+1)³ ≤ 0.0023`, so `δ ≤ 0.0673` and `1−4δ ≥ 0.730`.
- `T+1 ≥ 0.2011 n³ L`, so **`E τ_p(ε) ≥ 0.1469 n³ L ≥ (n³/13)L`**.
- For n ≤ 7 the claimed right-hand side is negative (`n⁵/19630 < 1`), and for ε > 1/2 it is negative as well.

So the claim holds as stated, with room to spare. The argument works up to `L ≲ n³` (relative variance `O(L/n³)`), so the
restriction `L ≤ n²/1510` is stronger than necessary.

Numerics (`check_claim3.py`):
- The exactly iterated second-moment matrix `S_{t+1} = S_t − (KS_t+S_tK)/n + diag(KS_tK)/n` stays below the Grönwall bound
  for n = 8, 16, 32 over 5 e-folds. For example, n = 32 after 5 e-folds: exact relative variance 1.4e−3 against a bound of 8.1e−3.
  The exact value scales like n^{−3}.
- Monte Carlo E τ is far above `(n³/13)L − 1`. For example, n = 24, L = 4: E τ ≈ 15025 against a claimed right-hand side of 4253.
- The natural sharp constant is `2/π² ≈ 0.2026` (principal Dirichlet eigenvalue). Claim (1) gives the matching upper bound
  `(2/3)n²(n+2)⌈log₂(1/ε)⌉`, since `Tr G = n(n+2)/3` here.

## Phase 1 summary (before reading the constructor's file)
- (1) proved (`E σ ≤ 2n Tr G` via the potential `Σ_v G(v,v)u(v)` and preserved superharmonicity; then halving).
- (2) proved under reading A (total degree ≤ 2; corollary of (1) with `Tr G ≤ n²`); FALSE under reading B (the K_4 example,
  p ∈ (1,2)).
- (3) proved for `f_0 = 1_I` with constant 0.1469 > 1/13 (second-moment control of the principal Fourier coefficient).

---

# Phase 2 — comparison with `constructor_A.md` (read only after Phase 1 was written)

Level 1 throughout. Constructor labels: T1 = claim (1), C1 = claim (2), L = claim (3), and T2, T3, T4 = claims (4)–(6).

**Claim (1) / T1 — VALID.** Same mechanism as my reconstruction:
- domination by the process from `1_I`;
- preserved superharmonicity;
- potential `M_t = Σ_v 𝒢(v,v)G_t(v)` with drift `≥ max G_t / n`, via `𝒢(x,v) ≤ 𝒢(v,v)`;
- optional stopping, then halving by homogeneity and the strong Markov property.

Every step checks. The trace bound `𝒢(v,v) ≤ n(n−1)` when `k_v = 0` is correct (mine is slightly sharper, `(n+1)²/4`).
`t_B ≤ Tr 𝒢 ≤ n t_B` is correct. No issues.

**Claim (2) / C1 — VALID, as the constructor states it.** C1 assumes `deg v ≤ 2` for all v ∈ I, i.e. total degree (my reading A).
The proof (p-independence by (P4); path components; traces m², m(m+2)/3, 1) is identical to mine.
*Required wording fix in NOTE/ledger:* the hypothesis must be "every interior vertex has degree ≤ 2 in G". The paraphrase
"interior degree ≤ 2" (number of interior neighbours) makes the statement false for p ∈ (1,2): K_4 with two boundary
vertices, §2 above.

**Claim (3) / Prop. L — VALID.** The constructor's proof differs from mine and is simpler; I checked each line.
- Concavity of the superharmonic profile on the path gives deterministic bounds: `ψ(v)LG_t(v) ≤ πM_t/(n+1)` (via
  `LG(v) ≤ G(v)/m_v` from monotone slopes) and `Y_t ≥ nM_t/24` (via `Σ m_x² ≥ n³/12`, checked for n even and odd).
- Hence the conditional variance satisfies `≤ 24πμY_t²/(n²(n+1))`, so `E Z_t² ≤ S²(1+η)^t` with `η = 48πμ/(n²(n+1))`, using
  `(1−μ/n)^{−2} ≤ 2` for n ≥ 2.
- `ηt_ε ≤ 48πL/(n(n+1)) < 48π/1510 = 0.0999`; this is where 1510 comes from.
- Chebyshev gives `P(τ ≤ t_ε) ≤ 4(e^{0.1}−1) = 0.421`.
- `t_ε ≥ (3n(n+1)²/(2π²))L − 1 ≥ (n³/7)L − 1`, so `0.57((n³/7)L − 1) ≥ (n³/13)L − 1`.

Their relative-variance control is O(L/n²), which explains the `L ≤ n²/1510` restriction. Mine is O(L/n³) and gives
constant 0.147. The two independent proofs agree on the statement. Minor: their statement requires ε ≤ 1/4, but neither proof
uses more than ε ≤ 1/2.

**Claims (4)–(6), brief (not reconstructed blind; I spot-checked the written proofs).**
- **(4) T2** (p ≥ 2, interior-only bound `2nH_n + C_pF_*^{-1}log(2n/ε)`) — **INCONCLUSIVE.** I checked:
  - Lemma 3.1: boundary-edge Bregman terms bounded through the first-order conditions by `2p d_I(v)` after the warm-up; correct.
  - Lemma 3.2; correct.
  - Lemma 3.3: the cut inequality (R), the Hölder/rank-gap count for α < 1/2, the Chebyshev-sum step for α ≥ 1/2, and
    `m(S) ≤ 5n w(S,V∖S)`; all correct.
  - The Prop. 3.4 chain (i)–(iii), the two cases, the rate comparisons with `F_*`, and the Markov step; all correct.

  It rests on cited GPZ Prop. 3.9 (`λ ≥ Φ_B/|I|`) and inequalities (U), (Br), which I did not re-derive. No error found.
- **(5) T3** (per-scale reduction) — **VALID.** Elementary. `h+δ1_I` is superharmonic by (P2)+(P3), and monotone coupling plus
  the strong Markov property give the dominations. `τ ≤ max(τ⁺,τ⁻)` because the two envelope errors are monotone in t.
- **(6) T4** (constant data, p ≥ 2) — **INCONCLUSIVE.** I checked:
  - the reduction to `G_t` (no doubling needed);
  - Lemma 5.1: both Q-bounds, including `(3p)^{2/p}+2^{1−2/p} ≤ 3p+2`, and `P ≤ min(2n^pD𝓔, A+𝓔)`;
  - Lemma 5.2: the concave-Ψ supermartingale;
  - the crossover integrals, where n cancels in the Case-1 ratio `≤ C_pDε^{−p}` and Case 2 gives a ratio `≤ ((1+3p)/2)ε^{−p}`.

  No error found, but it depends on Lemma 3.3 / GPZ Prop. 3.9 and (U), (Br) as above.

**Summary of verdicts (level 1):** (1) VALID · (2) VALID with the hypothesis read as total degree ≤ 2 (INVALID if read as
"≤ 2 interior neighbours"; K_4, p ∈ (1,2)) · (3) VALID · (4) INCONCLUSIVE · (5) VALID · (6) INCONCLUSIVE.
