STATUS: v1 (2026-12-20 21:50 PT) — COMPLETE (main result proved, conditional on hypothesis (H); unconditional reduction + exact numerics through L=11). Main finding: the separated complex Key Lemma CKL_sep (paper Problem prob:ckl) is FALSE on C — indeed on the closed unit disc — for every tau in (0,1], conditional on the same hypothesis (H) the paper already uses. This blocks the route "CKL_sep => (P)"; it does NOT disprove (P) itself. Details and tags below.

# N162 — Constructor B (continuation run): a counterexample to the separated complex Key Lemma

Author: Curated by Paata Ivanisvili.
Role: Constructor B (continuation run), target N162 (`targets/leja-complex/`). Started 2026-12-20 PT.
Assigned mechanism (per ROLES / task): a capacity-density / local-separation (Pouchol rho_{1/n}) attack on CKL_sep for uniformly perfect K, different from Constructor A's Möbius transfer.

> Disclosure (continuation-run rule): this run consulted the third-party sources already present in `/tmp/lit`
> from the previous run (the Andrievskii–Nazarov preprint `arXiv:2111.04607` and the Pouchol real-line
> preprint). No new third-party PDFs were downloaded into the repository; a short arXiv/OpenAlex title
> search was run for novelty only (see §8). All code is original and lives in `code_B/`.

---

## 0. Executive summary

The task's first goal G1 was to **prove** CKL_sep for arbitrary uniformly perfect `K ⊂ C` (which would settle N162 for all regular `K`, by Proposition `prop:ckl-P`). While setting up the capacity-density machinery I instead found that **CKL_sep is false**, and the obstruction is exactly the multi-scale structure that a capacity-density argument would have to control. The result is therefore a **G3 deliverable**: a precise failure of CKL_sep on a blocking class.

**Main theorem (C-B5, conditional on (H)).** Let (H) be the hypothesis of the paper's Remark on (H) /
Proposition `prop:unbounded` (there is `ρ>1` with `P_N((√5−1)/2) ≥ ρ^{z(N)}` for all `N≥1`, `z` = Zeckendorf length; the paper argues this follows from Hauke's work). Then for **every** `τ∈(0,1]` and **all** `A≥0`, `C>0`, the statement `CKL_sep(τ; A, C)` of Definition `def:ckl` **fails on `C`**, and in fact already **on the closed unit disc `D̄`**. Equivalently: the answer to Problem `prob:ckl` is **no**.

The counterexample is an explicit family of mutually `Δ`-separated configurations — **concentric "golden rings"** — with `Δ` fixed and `D/Δ → ∞`, for which
`I_1(y) ≥ exp( c·(log(D/Δ))² )` with `c>0`, i.e. super-polynomial (quasi-polynomial `(D/Δ)^{Θ(log(D/Δ))}`) in `D/Δ`.

**What this does and does not say.**
- It **blocks the main proposed route** to N162. By Proposition `prop:ckl-P` the authors (and Constructor A) reduce N162 for every regular `K` to proving CKL_sep; §5 shows that lemma is simply false in the generality stated, so N162 cannot be settled this way. A sufficient condition for (P) must be *strictly weaker* than CKL_sep.
- It **does not disprove (P)** (Question `q:main`). The ring points are an *arbitrary* separated configuration, not a Leja or `τ`-Leja sequence; CKL_sep is only a *sufficient* condition for (P). In fact (P) **holds** on `D̄` (Constructor A's Theorem C) while CKL_sep **fails** on `D̄` — a clean demonstration that CKL_sep is strictly stronger than what N162 needs.
- It **does not** refute the special cases the paper lists next (Problems `prob:2c` two circles, `prob:curve` one analytic curve): the counterexample needs `L→∞` circles of *distinct* radii, so a fixed finite union of circles, or one curve, is untouched. Those remain genuinely open (see §7).

**Claims ledger (full statements + tags in the sections cited).**

| id | statement | tag | where |
|----|-----------|-----|-------|
| C-B1 | Reduction `I_1(y^{(L)}) ≥ 3^{−L} ∏_{i=1}^L g(N_i)` (explicit Sudler composition-minimum `g`) | **[proved]** | §3 |
| C-B2 | The rings `y^{(L)}` satisfy Definition `def:ckl` with `Δ=3`, `D=3^{L+1}`, `D/Δ=3^L`; and `m_i≥2i` | **[proved]** | §2 |
| C-B3 | `I_τ ≥ I_1` for `τ∈(0,1]`, and `I_τ` is invariant under similarities `z↦λz+c` | **[proved]** | §1 |
| C-B4 | Under (H): `g(F'_m) ≥ e^{c m}`, hence `log I_1(y^{(L)}) ≥ c'L² − L log 3 → ∞` | **[conditional on (H)]** | §4 |
| C-B5 | CKL_sep (Problem `prob:ckl`) fails on `C` and on `D̄`, for every `τ∈(0,1]`, all `A,C` | **[conditional on (H)]** | §5 |
| C-B6 | Consequences: route `CKL_sep⇒(P)` is dead; G1 impossible (`D̄` is uniformly perfect); CKL_sep ⊋ (P) | **[proved given C-B5]** | §5 |
| C-B7 | Exact DP: `log I_1 ≈ 0.47 L²` through `L=11` (`D/Δ=177147`); reduction tight to ~1.5 in log; (H) holds numerically with `ρ=P_1=1.864…` for `N≤10^5` | **[numerical]** | §6 |

All code is in `targets/leja-complex/code_B/` (`itau.py`, `rings.py`, `ringcost.py`, `analyze.py`, `separation.py`, `growth_ext.py`); single-threaded, standard `numpy`/`mpmath`; each script runs in seconds except `growth_ext.py` (about 75 s for `L=10,11`).

---

## 1. Setup, notation, and two elementary reductions

I use the notation of `NOTE.md` and the paper `paper/leja-complex/main.tex`. For distinct `y_0,…,y_q ∈ C` and `τ∈(0,1]`,
```
I_τ(y_0,…,y_q) = min over switching sequences  n=(0=n_0<n_1<…<n_m=q)  of  τ^{−m} R_n(y),
R_n(y) = [ ∏_{l=0}^{m−1} ∏_{n_l ≤ j < n_{l+1}} |y_{n_{l+1}} − y_j| ] / [ ∏_{j=1}^{q} |y_0 − y_j| ].
```

**Target-function reformulation (used throughout).** A switching sequence is equivalent to the *non-decreasing target map* `t:{0,…,q−1}→{1,…,q}`, `t(j) = min{ n_k : n_k > j }` (the next switch point after `j`); then `t(j)>j`, `t` is non-decreasing, `m = |image(t)|`, and
```
I_τ(y) = min_t  τ^{−m(t)} · ( ∏_{j=0}^{q−1} |y_{t(j)} − y_j| ) / ( ∏_{j=1}^{q} |y_0 − y_j| ).          (1)
```
Indeed `∏_l ∏_{n_l≤j<n_{l+1}}|y_{n_{l+1}}−y_j| = ∏_{j=0}^{q−1}|y_{t(j)}−y_j|`, since each `j∈[n_l,n_{l+1})` has `t(j)=n_{l+1}`. The denominator does not depend on `t`.

**Definition `def:ckl` (recalled).** `CKL_sep(τ;A,C)` holds on `E⊂C` iff `I_τ(y_0,…,y_q) ≤ C (D/Δ)^A` for all `q≥1`, all `D≥Δ>0`, and all distinct `y_0,…,y_q∈E` with `|y_i−y_j|≥Δ` for `0≤i<j≤q−1` and `|y_i−y_0|≤D` for `1≤i≤q`. (Separation is required among the *first* `q` points `y_0,…,y_{q−1}`; the last point `y_q` need not be separated but must still lie within `D` of `y_0`.)

**Lemma C-B3 (monotonicity in `τ` and scale-invariance).** **[proved]**
*(i)* For `τ∈(0,1]`, `I_τ(y) ≥ I_1(y)`. *(ii)* `I_τ` is invariant under every similarity `y↦λy+c` (`λ∈C*`, `c∈C`).

*Proof.* (i) In (1), `τ^{−m(t)} ≥ 1` since `τ≤1`, so each term is `≥` its value at `τ=1`; taking the min, `I_τ(y) ≥ min_t (\text{numer})/(\text{denom}) = I_1(y)`. (ii) Replacing `y_j` by `λy_j+c` multiplies every factor `|·−·|` by `|λ|`. The numerator of (1) has `∑_l (n_{l+1}−n_l)=q` factors and the denominator has `q` factors, so the ratio is unchanged; `τ^{−m}` is unaffected. ∎

Consequence of (i): **to refute `CKL_sep(τ;A,C)` for every `τ∈(0,1]` at once, it suffices to make `I_1` super-polynomial in `D/Δ`.** Consequence of (ii): a configuration may be rescaled into any disc without changing `I_1`.

I also use, verbatim from the paper, **Proposition `prop:sudler`** (for `y_0=0`, `y_j = r e^{2πi(j−1)α}`, `j≥1`, on a circle of radius `r` centred at `y_0`: `I_1 = f_α(q−1)` where `f_α(N)=min` over compositions `(ℓ_1,…,ℓ_s)` of `N` of `∏_k P_{ℓ_k}(α)`, with Sudler products `P_ℓ(α)=∏_{d=1}^ℓ |2\sin(πdα)|`, `P_0=1`); **Lemma `lem:zeck`** (Zeckendorf length is subadditive: `z(a+b)≤z(a)+z(b)`, and `z(F_k−1)=⌊k/2⌋`); and the hypothesis **(H)** of Proposition `prop:unbounded`.

---

## 2. The construction: concentric golden rings (Lemma C-B2)

Fix `α = (√5−1)/2` (so `φ := 1/α = (1+√5)/2`, `log φ = 0.481211…`, `log3/log φ = 2.28320…`). Let `F'_1=1, F'_2=2, F'_{m+1}=F'_m+F'_{m−1}` (so `F'_m` = standard `F_{m+1}`).

For an integer `L≥1` define the configuration `y^{(L)} = (y_0,…,y_q)`:
- `y_0 = 0` (the common centre);
- for `i=1,…,L`, **ring `i`** carries the `N_i := F'_{m_i}` points `3^i · e^{2πi a α}`, `a=0,1,…,N_i−1`, listed in this order, where
  `m_i := \min\{ m : 3^i α^{m+1} < 1 \}` (equivalently the largest `m` with `3^i α^{m} ≥ 1`);
- `y_q := 3^{L+1}` (a single far point on the positive axis).

So `q = 1 + ∑_{i=1}^L N_i`, and the rings are listed inside-out, each immediately followed by the next ring, and finally by `y_q`.

**Lemma C-B2.** **[proved]** `y^{(L)}` is a valid configuration for Definition `def:ckl` with
`Δ=3`, `D=3^{L+1}`, hence `D/Δ = 3^L`. Moreover `m_i ≥ 2i` for all `i≥1` (so `∑_{i≤L} m_i ≥ L(L+1)`), and `q ≤ 9(D/Δ)^2` (Proposition `prop:packing`).

*Proof.* **Separation `Δ=3`.** The three distances to compare:
1. *centre to ring `i`:* `|0 − 3^i e^{iθ}| = 3^i ≥ 3`, with equality for `i=1`.
2. *between ring `i` and a later ring `i'>i`:* `≥ 3^{i'} − 3^i ≥ 3^{i+1} − 3^i = 2·3^i ≥ 6`.
3. *within ring `i`:* two ring-`i` points at offsets `a≠b` are at chord `|3^i e^{2πi aα} − 3^i e^{2πi bα}| = 2·3^i|\sin(π(a−b)α)| = 2·3^i\sin(π\|(a−b)α\|)`, so the minimal chord equals `2·3^i\sin(π g_{m_i})` with `g_{m_i} := \min_{1≤d≤N_i−1}\|dα\|`. By the theory of continued fractions for `α` (convergent denominators are the Fibonacci numbers), `\|F_k α\| = α^{k}` exactly for `k≥2` (a one-line Binet computation, since `(1+α²)/√5 = α`; verified in `separation.py`); the smallest `\|dα\|` for `1≤d<F_{m+1}` is attained at `d=F_m`, so for the `N_i=F'_{m_i}=F_{m_i+1}` points of ring `i`, `g_{m_i}=\|F_{m_i}α\|=α^{m_i}`. Thus the within-ring minimal chord is `2·3^i\sin(π α^{m_i})`. Using `\sin x ≥ (2/π)x` on `[0,π/2]` and `3^i α^{m_i} ≥ 1` (definition of `m_i`),
   `2·3^i\sin(π α^{m_i}) ≥ 2·3^i·(2/π)(π α^{m_i}) = 4·3^i α^{m_i} ≥ 4 > 3.`
Hence the minimum over all pairs among `y_0,…,y_{q−1}` is exactly `3` (attained by the centre and ring 1). The last point `y_q=3^{L+1}` is excluded from the separation requirement; it satisfies `|y_q−y_0| = 3^{L+1} = D`.

**Diameter.** `\max_{1≤i≤q}|y_i−y_0| = \max(3^L, 3^{L+1}) = 3^{L+1} =: D` (the outer ring has radius `3^L<3^{L+1}=|y_q|`). So `D/Δ = 3^{L+1}/3 = 3^L`.

**`m_i ≥ 2i`.** It suffices that `3^i α^{2i} ≥ 1` (then `m=2i` still satisfies `3^iα^{m}≥1`, so the largest such `m` is `≥2i`). Now `3^i α^{2i} = (3α²)^i` and `3α² = 3·0.381966… = 1.145898… > 1`, so `(3α²)^i ≥ 1` for all `i≥1`. ∎

*(Numerically `separation.py` reports within-ring chords `≥5.59`, `Δ=3.000000` exactly, and `m_i/i → 2.28`; `analyze.py` reports `Δ=3.000000` for `1≤L≤9`.)*

---

## 3. The reduction lemma (Lemma C-B1) — unconditional

Write the within/escape cost of each ring point. For `j` in ring `i` (so `|y_j| = 3^i`) and target `t(j)>j`, set `c_j := |y_{t(j)} − y_j| / 3^i`.

**Lemma C-B1.** **[proved]** With `g(N) := \min_{1≤e≤N} f_α(N−e)\,2^{e}` (and `f_α` the Sudler composition-minimum of Proposition `prop:sudler`, `f_α(0)=1`),
```
I_1(y^{(L)}) ≥ 3^{−L} ∏_{i=1}^{L} g(N_i).
```

*Proof.* Fix any target map `t` (equivalently any switching sequence) and evaluate (1). The denominator is fixed:
`∏_{j=1}^q |y_0−y_j| = (∏_{i=1}^L (3^i)^{N_i})·3^{L+1}` (the last factor from `y_q`). Split the numerator `∏_{j=0}^{q−1}|y_{t(j)}−y_j|` into `j=0` and the ring blocks `B_i` (`|B_i|=N_i`, the indices of ring `i`):
```
∏_{j=0}^{q−1}|y_{t(j)}−y_j| = |y_{t(0)}| · ∏_{i=1}^L ( (3^i)^{N_i} · ∏_{j∈B_i} c_j ),
```
because for `j∈B_i`, `|y_{t(j)}−y_j| = 3^i c_j` by definition of `c_j`, and for `j=0`, `|y_{t(0)}−0| = |y_{t(0)}|`. Dividing by the denominator, the `(3^i)^{N_i}` cancel and
```
I_1(y^{(L)}) = \min_t \; ( |y_{t(0)}| / 3^{L+1} ) · ∏_{i=1}^L ∏_{j∈B_i} c_j .          (2)
```
Two facts finish the proof.

*(a) `|y_{t(0)}|/3^{L+1} ≥ 3^{−L}`.* `t(0)≥1`, so `y_{t(0)}` is a ring point or `y_q`, whence `|y_{t(0)}| ≥ 3^1 = 3`; divide by `3^{L+1}`.

*(b) `∏_{j∈B_i} c_j ≥ g(N_i)` for every ring `i` and every `t`.* Because `t` is non-decreasing and `t(j)>j`, targets only move forward. Call `j∈B_i` an **escape** if `t(j)` lies in a ring `i'>i` or is `y_q`, and **internal** otherwise (then `t(j)∈B_i`). Escapes form a *suffix* of `B_i` (an up-set under `t` non-decreasing), of some length `e_i`. The **last** index of `B_i` is always an escape (its target exceeds the first index of `B_{i+1}`, which lies in ring `i+1`, or is `y_q`), so `e_i≥1`.
  - *Escape cost.* If `j∈B_i` escapes to ring `i'≥i+1` (or `y_q`), then `|y_{t(j)}−y_j| ≥ 3^{i'}−3^i ≥ 2·3^i`, so `c_j ≥ 2`.
  - *Internal cost = Sudler.* The internal points of `B_i` are the first `N_i − e_i` points (a prefix). They are covered by switching blocks whose reference lies in ring `i`. A block consisting of the `ℓ` consecutive internal points at ring-offsets `a, a+1, …, a+ℓ−1`, with reference at offset `a+ℓ`, contributes to `∏ c_j` the factor
    `∏_{s=0}^{ℓ−1} |e^{2πi(a+ℓ)α} − e^{2πi(a+s)α}| = ∏_{s=0}^{ℓ−1} |e^{2πi(ℓ−s)α} − 1| = ∏_{d=1}^{ℓ} 2|\sin(πdα)| = P_ℓ(α)`
    (the radius `3^i` was already divided out in `c_j`; this is exactly the block computation of Proposition `prop:sudler`). The block lengths `ℓ_k` form a composition of `N_i − e_i`, so the product of the internal `c_j` equals `∏_k P_{ℓ_k}(α) ≥ f_α(N_i − e_i)`.
  Therefore `∏_{j∈B_i} c_j ≥ f_α(N_i − e_i)·2^{e_i} ≥ \min_{1≤e≤N_i} f_α(N_i−e)2^{e} = g(N_i)`.

Plugging (a),(b) into (2), `I_1(y^{(L)}) ≥ 3^{−L}∏_i g(N_i)`. ∎

This is purely geometric + Sudler combinatorics; **no hypothesis on Sudler products is used**. (A direct check that the bound holds and is tight to `≤1.6` in log is in `analyze.py`, columns "exact logI_1 / reduction LB / gap".)

---

## 4. Super-polynomial growth under (H) (Lemma C-B4)

**(H)** (paper's hypothesis): there is `ρ>1` with `P_N(α) ≥ ρ^{z(N)}` for all `N≥1`, where `z` is the Zeckendorf length (`z(0)=0`). As in Proposition `prop:unbounded`, (H) and `lem:zeck` give, for any composition `(ℓ_k)` of `M`, `∏_k P_{ℓ_k} ≥ ρ^{∑_k z(ℓ_k)} ≥ ρ^{z(M)}`, hence
```
f_α(M) ≥ ρ^{z(M)}  (M≥0),   so   g(N) ≥ e^{B(N)},   B(N) := \min_{1≤e≤N}[ z(N−e)\log ρ + e\log 2 ].
```

**Lemma C-B4.** **[conditional on (H)]** There are `c>0` and `m_0` with `B(F'_m) ≥ c\,m` for `m≥m_0`. Consequently
`log I_1(y^{(L)}) ≥ c'\,L² − L\log 3 − O(1)` for a constant `c'>0`, and `I_1(y^{(L)}) → ∞` super-polynomially in `D/Δ=3^L`.

*Proof.* **`B(F'_m)≥cm`.** Recall `z(F'_m−1)=z(F_{m+1}−1)=⌊(m+1)/2⌋` (by `lem:zeck`). Let `E:=φ^{m/4}`.
- If `1≤e≤E`: by subadditivity `z(F'_m−1) ≤ z(F'_m−e)+z(e−1)`, and crudely `z(e−1) ≤ \log_φ(e)+1 ≤ m/4+1`. Hence `z(F'_m−e) ≥ ⌊(m+1)/2⌋ − m/4 − 1 ≥ m/4 − 2`, so the bracket is `≥ (m/4−2)\log ρ`.
- If `E<e≤N`: the bracket is `≥ e\log2 > φ^{m/4}\log 2`, which exceeds `(m/4)\logρ` once `m≥m_0`.
So `B(F'_m) ≥ (m/4−2)\log ρ ≥ c\,m` for `m≥m_0`, with `c=\logρ/8` (say).

**Summation.** By Lemma C-B2, `m_i ≥ 2i`, and `B≥0`. Dropping the finitely many `i` with `m_i<m_0`,
`∑_{i=1}^L B(F'_{m_i}) ≥ c∑_{i:\,m_i≥m_0} m_i ≥ c∑_{i≥m_0/2}^{L} 2i ≥ c\,L² − O(1).`
With Lemma C-B1 and `g(N)≥e^{B(N)}`,
`log I_1(y^{(L)}) ≥ −L\log3 + ∑_i B(N_i) ≥ c\,L² − L\log3 − O(1) = c'L² − L\log3 − O(1).`

**Super-polynomial in `D/Δ`.** Put `R=D/Δ=3^L`, so `L=\log R/\log 3` and
`log I_1 ≥ c'(\log R)²/(\log3)² − \log R − O(1)`. For any fixed `A≥0`, `C>0`,
`log I_1 − A\log R − \log C ≥ \frac{c'}{(\log3)^2}(\log R)^2 − (A+1)\log R − \log C − O(1) → +∞` as `R→∞`.
Thus `I_1(y^{(L)}) > C R^A` for all large `L`. ∎

*(With the **proved** value `ρ_H≈1.13` of (H) argued from Hauke in the paper, `analyze.py` part (4) tabulates the certified bound `∑_i B(N_i) − L\log3`: `−0.28,−0.44,−0.48,−0.40,−0.19,0.13,0.58,1.28,2.10` for `L=1..9`, visibly convex/super-linear — a certified, (H)-conditional proof that the exponent is unbounded even with the weak `ρ_H`.)*

---

## 5. Main theorem and consequences

**Theorem C-B5 (CKL_sep is false).** **[conditional on (H)]** For every `τ∈(0,1]` and all `A≥0`, `C>0`, `CKL_sep(τ;A,C)` of Definition `def:ckl` **fails on `E=C`**. Hence the answer to **Problem `prob:ckl` is "no"** (conditional on (H)).

*Proof.* The rings `y^{(L)}` are admissible configurations (Lemma C-B2) with `D/Δ=3^L→∞`. By Lemma C-B4, `I_1(y^{(L)}) > C(D/Δ)^A` for `L` large, so `CKL_sep(1;A,C)` fails. By Lemma C-B3(i), `I_τ(y^{(L)}) ≥ I_1(y^{(L)})`, so `CKL_sep(τ;A,C)` fails for every `τ∈(0,1]`. ∎

**Corollary C-B5′ (failure on the closed unit disc).** **[conditional on (H)]** `CKL_sep(τ;A,C)` fails on `E=D̄ = \{|z|≤1\}` as well.

*Proof.* Rescale each `y^{(L)}` by `λ=3^{−(L+1)}` (Lemma C-B3(ii) leaves `I_τ` unchanged): the centre stays `0`, the rings move to radii `3^{−L},…,3^{−1}∈(0,1)`, and `y_q` lands on the unit circle. All points lie in `D̄`; separation and diameter scale together, so still `D/Δ=3^L`. Apply Theorem C-B5. ∎

**Corollary C-B6 (consequences).** **[proved, given C-B5]**
1. *The route is blocked.* Proposition `prop:ckl-P` deduces (P) for every regular `K⊂C` **from** `CKL_sep`. Since `CKL_sep` is false (C-B5), this implication cannot settle N162; any sufficient condition for (P) must be **strictly weaker** than `CKL_sep`.
2. *Goal G1 is impossible as posed.* G1 asked to prove `CKL_sep` for arbitrary **uniformly perfect** `K`. The closed disc `D̄` is uniformly perfect and regular, yet `CKL_sep` fails on it (C-B5′). So no proof of G1 can exist.
3. *`CKL_sep` is strictly stronger than (P).* On `D̄`, (P) **holds** (Constructor A's Theorem C: `τ=1` Leja sequences of `D̄` started at an interior point have polynomial Lebesgue constants), while `CKL_sep` **fails** (C-B5′). So `CKL_sep` ⟹ (P) but not conversely; the gap is exactly the multi-scale configurations that are not Leja sequences.

**Important caveat (what is NOT claimed).** Theorem C-B5 says nothing about Question `q:main`/(P) directly: the ring points are an arbitrary mutually separated configuration, **not** a Leja or `τ`-Leja sequence, and the polynomial-hull reduction (R3) is not invoked. Whether some genuine (`τ`-)Leja sequence can realize a comparable multi-scale configuration (which *would* bear on (P)) is open and, in my judgement, unlikely under the Leja maximization/R3 constraints; I have no evidence for it. See §7.

---

## 6. Numerical evidence (C-B7) — unconditional

`I_1` is computed exactly by an `O(q²)` dynamic program (`itau.py`, `log_itau`), independently cross-checked three ways: against a brute-force enumeration over all switching sequences (`log_itau_brute`) — agreement `1.8·10^{−15}` on 300 random configurations and **exact** on the ring configurations `L=1,2`; and against the Andrievskii–Nazarov/Pouchol closed form `I_1=(3/2)^{q−1}` for `x_j=(−2)^{j−1}`.

Exact `I_1` of the rings (`analyze.py`, `growth_ext.py`), with `D/Δ=3^L`:

| `L` | `q` | `D/Δ=3^L` | `log I_1` | `log I_1 / log(D/Δ)` | `log I_1 / L²` |
|----:|----:|----------:|----------:|---------------------:|---------------:|
| 1 | 3 | 3 | 0.859 | 0.782 | 0.859 |
| 3 | 21 | 27 | 3.841 | 1.165 | 0.427 |
| 5 | 220 | 243 | 11.385 | 2.073 | 0.455 |
| 7 | 1584 | 2187 | 22.421 | 2.916 | 0.458 |
| 9 | 16711 | 19683 | 37.884 | 3.832 | 0.468 |
| 10 | 45368 | 59049 | 46.933 | 4.272 | 0.469 |
| 11 | 166761 | 177147 | 57.284 | 4.734 | 0.473 |

The **effective exponent** `log I_1/log(D/Δ)` grows without bound (`0.78 → 4.73`) — the signature of super-polynomial growth — while `log I_1/L²` is stable at `≈0.47` (quadratic fit `0.50 L² − 0.42 L + 0.73` through `L=9`). The reduction bound of Lemma C-B1 (`3^{−L}∏g(N_i)`, exact `f_α` by its recursion) sits just below the exact value (gap `0.64→1.55` in log over `L=1..9`): the decoupling is nearly tight. Finally (`ringcost.py`, `analyze.py`), in 50-digit arithmetic `min_{1≤N≤17711} P_N(α)^{1/z(N)} = P_1(α) = 1.8640…`, i.e. (H) holds numerically with `ρ=P_1(α)`, matching the paper's Remark.

These computations are evidence, not proof; the proof of super-polynomiality is Lemma C-B4, conditional on (H).

---

## 7. What remains open

- **(P) itself** (Question `q:main`) is untouched by this note and remains open for general regular / uniformly perfect `K`. CKL_sep was only a sufficient condition; a *weaker* sufficient condition is now required. Pouchol's local machinery (`est_spacing`: `\min_{k<j}|x_k−x_j| ≳ ρ_{1/n,K}(x_k)`; the sum-to-integral estimates `sum_to_int`, `estimate_rho`) controls Leja configurations through the equilibrium measure **scale by scale** — precisely the structure the rings exploit — and seems to me the right place to look for a *Leja-specific* bound that evades the counterexample (the rings are not Leja).
- **Problem `prob:2c` (two circles) and `prob:curve` (one analytic curve)** are **not** refuted here: the counterexample needs `L→∞` circles of distinct radii. A fixed finite union of circles, or one curve, supports only `O(1)` independent scales, so the `L²` mechanism collapses. These remain the natural positive targets, and Constructor A's Möbius transfer plus a *bounded-number-of-scales* localization is a plausible route.
- **Realizability by Leja sequences.** The decisive open question for N162 is whether a genuine (`τ`-)Leja sequence on some uniformly perfect `K` can produce a configuration with the rings' multi-scale Sudler structure. If yes, (P) would fail; if no (as I expect), (P) may well hold and the task is to prove it without CKL_sep.
- **Removing (H).** The reduction (Lemma C-B1) and the exact numerics are unconditional; only Lemma C-B4's lower bound on `f_α` uses (H). An unconditional lower bound `f_α(F'_m−1) ≥ e^{cm}` (equivalently a quantitative lower bound on Sudler composition-minima at Fibonacci lengths) would make the whole theorem unconditional. This is exactly the content of (H)/Hauke.

---

## 8. Literature check (novelty)

Short arXiv title search (`export.arxiv.org/api`) on *Leja + Lebesgue + complex*, *pseudo-Leja*, *Sudler product*, *Leja Lebesgue constant*: the Leja–Lebesgue literature treats the disc, the real line / `ℜ`-Leja, specific sets (Julia sets), and multivariate grids (Białas-Cież–Calvi, Chkifa, Calvi–Phung, Taylor–Totik, Irigoyen, Pouchol 2026 = "…a universal lower bound and improved upper bounds on the real line"); the Sudler-product literature (Grepstad–Neumüller–Zafeiropoulos, Aistleitner–Technau, Hauke, Mestel–Verschueren, …) studies the order of magnitude of a *single* `P_N`. I found **no** prior construction stacking Sudler costs across geometric scales, and none addressing a *separated-configuration* Key Lemma in `C` (`CKL_sep` is defined only in the in-repo paper). The ingredients (Sudler products, Zeckendorf length, (H)/Hauke, Proposition `prop:sudler`) are standard / from the paper; the concentric-rings combination and the resulting refutation of `prob:ckl` appear to be new.

---

## 9. Relation to Constructor A and the paper

Constructor A (Möbius transfer) proved CKL_sep on lines (AN) and **circles** (`prop:circle`/`prop:ckl-known`), and (P) on circles (Thm A/B) and the disc with interior start (Thm C). The paper then isolates `CKL_sep` on all of `C` as the key open problem `prob:ckl`, remarking only that the **single-circle** golden/Sudler configuration (`prop:sudler`, `cor:q3`, `prop:unbounded`) refutes the *un-separated* Key Lemma — and explicitly notes that configuration is *not* mutually separated (`rem:golden-num`: "`D/Δ ≥ (q−1)/2π` … compatible with `CKL_sep(1;1,C)`"). The new point here is that **restoring mutual separation by spreading the Sudler mass over `Θ(L)` geometric scales keeps the growth super-polynomial** — one circle gives `I_1 ≈ q^{0.9}` (polynomial in `D/Δ≈q`), but `L` concentric circles give `I_1 ≈ (D/Δ)^{Θ(\log(D/Δ))}`. This is consistent with everything A and the paper proved (those results are about single circles / lines / the disc, where the number of scales is bounded) and resolves `prob:ckl` in the negative. I did not modify any shared file; this note and `code_B/` are my only writes.
