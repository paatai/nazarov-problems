Curated by Paata Ivanisvili

# N049, hostile audit B: the counterexample beyond `1/p + 1/q = d/(d-1)` (Sections 4–6 of `blind_reconstruction_A.md`)

Audit of Tuesday 22 December 2026, 00:29–01:11 PT. All times Pacific.

Audited file: `blind_reconstruction_A.md`, final version, md5 `4b6edbdc6081495ea58dc784b9ca9d44` (file of 22 December 2026, 00:30 PT). I began with version 4, md5 `5bc030ec698ef68d882b020701ac6fd4`; the only change in the mathematics is `|F_l| <= CG^2` instead of `2G^2` in 5.3, which is correct. The files `blind_statements_B.md`, `blind_hints_B.md` and `blind_reconstruction_B.md` were not read. "HN" is Hytönen–Nazarov, arXiv:1206.0907, numbers of version 2. The auditor also wrote `audit_hostile_A.md` (positive part).

Notation as in the file: `σ = 1/p + 1/q`, `E = ρ_0^{-(d-1)/p+ε}`, `E' = ρ_0^{-(d-1)/q+ε}`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 3 (`d >= 3`, `p, q < 2`, `σ > d/(d-1)`: the unbuffered theorem is false) | **VALID** |
| Theorem 4 (the same for all `p, q ∈ (1,∞)`) | **VALID** |
| Theorem 5 (`p, q < 2`: false even if test functions are given on all cubes) | **VALID WITH FIXES** (one sentence on uniformity is missing, Section 9, fix 1) |
| Corollary "complete answer" (dyadic cubes: true if `d <= 2`; for `d >= 3` true if and only if `σ <= d/(d-1)`) | **VALID**; the positive half rests on HN Theorem 2.10 |

Overall **VALID WITH FIXES**; no fix changes an argument. The counterexample is the right negative answer to the question of the source (Section 7). Novelty: new as far as I can tell (Section 8).

---

## 2. Section 4.1: the stopped walk

- *Definition.* At most `N` branchings (`δ(j,n) <= 2^{N-n}`), at most `N+1` runs; every run has length at most `L` (toward: at most `δ`; away or exit: the new distance is at most `2^{N-n-1}`). So `N_s = (N+2)(L+2)` steps suffice.
- *Martingale.* `(1-π)g_- + πg_+ = g` by definition. After a toward move `A = g(W-a)`; runs keep this, and at the next branchings `g_- = g_+ = g`. Correct.
- *Entrance data.* I recomputed (a), (b), (c): direct exit `(v,w) → (w/π - v, 2v)`; exit after a toward move `(v,w) → (-v, 2v)` with probability at most `(1-π)(π/(1-π))^2 = π^2/(1-π) <= 2π^2` (gambler's ruin, two levels down); stop with `|g|, |A| <= |v|+|w|`. An exit needs `δ > 1`, so the new `Λ''` is at least one. Correct.
- *The bracket (4.3).* With `B = 2^sπ^{1-s}`: the coefficient of `|w|^s` is `2^{s-1}π^{1-s} = B/2`, that of `|v|^s` is `2^{s-1}π + 2^{2s}π^{2-s} + 2π^2 + 2^{2s+1}π^{3-s}`. **`s < 2` enters only through `π^{2-s} → 0`.** Correct.
- *Every start state.* For `j = 0` a point of a run is `W = a+σx`, `0 <= x <= δ`, `δ >= 1`, and the pair continues as if it had entered with `A = A_0-σx`: `|w| <= 2`, `|v| <= 3`. For `j >= 1` one has `x ∈ [2δ/r, 2rδ]`, so `|q_0| <= 1+2r`. The recursion `Δ_{m+1} = (1/π)(2/r)Δ_m = Δ_m/2` for successive away moves is correct (`r = 4/π`), hence `|g_m|, |q_m| <= C(s)`. All endings of the first visit (stop, exit after a toward move, exit at `j = 0` without one) give bounded data. If `δ <= 1`: `|A| <= 1+2r`. Correct, with `C` independent of `N`.
- *Numerics (`walk_moments.py`).* An exact recursion that uses only the definitions, compared with direct enumeration of the walk (relative difference `6e-15`). The supremum of `E(|g_end|^s+|A_end|^s)` over **all** reachable start states is the same number for `N = 40, 80, 160` (`s = 1.1, 1.3, 1.5, 1.8`); for `s = 2` and `s = 2.1` it grows exponentially in `N`.

## 3. Section 4.2: `T_0` and the functions `b_Q^0`

- *Standard estimates.* `T_k = Σ_P T_k^P` has a `2^{-m_k}`-kernel: the supports `P×P` are disjoint and `|∇ζ_P| <= C2^{n_{k-1}}/η <= C2^{m_k}`. Summation over distinct `m_k` gives constants that do not depend on `N`, `η` or the scales. As `α = 1`, the Hölder condition holds for every `α ∈ (0,1]`.
- *Dead cubes.* In a step they have proportion at most `C_dη` of `P`; with `η = c_d/(N_sG^s)` their total contribution to (B2) is at most `|S|`. `G` depends on `N, s` only, so there is no circularity: `N`, `G`, `η`, scales.
- *(B1), (B2).* Every `P` keeps the mean `g(P)` (all children have the value `g(P)` in a run step, dead or not; exact proportions at a branching). The measure of the cubes that follow a given path is at most `|S|` times its probability, so Lemma A applies with the start state of `S`, `|A_0(S)| <= 1`. Correct.
- *Intermediate cubes, `2^{-n_k} <= ℓ(Q) < 2^{-n_{k-1}}`.* `Q` is a union of cubes `S ∈ D_{n_k}`, all inside one `P ∈ D_{n_{k-1}}`. Steps `l < k`: `Σ2^{m_ld}∫_Q|b| <= C`, since `ℓ(Q) < 2^{-m_{k-1}}`. Step `k`: `T_k^Pb_Q^0 = T_k^P1_Q + O(G2^{m_k-n_k}) = A_0(S) + O(G2^{m_k-n_k})`, because the mean of `b_Q^0` on every `S` is one; this is why the pairs must start with `A_0(S) ≠ 0` and why Lemma A is needed for all `|A_0| <= 1`. If `P` branches, dies or has stopped, then `A_0 = 0`. Correct.
- *(B3).* In a run step `T_l^Pb = g(P)c_Pτ_P + O(G2^{m_l-n_l})`; the errors add up to `CN_sG max 2^{m_l-n_l} <= C`. Correct.
- *(B6).* After `L` steps `W = L`. With probability at least `1-π-2π^2` the walk then ends in its first visit, where `|W| <= 1`. So `|T_01_{P_0}| >= L-C` on at least half of `P_0`. Correct.
- *Numerics (`step_checks.py`).* One step with genuine convolution kernels, `d = 1, 2`: `T_k1`, the step (E) of Section 5, the error `O(2^{m-n})` for functions with mean zero on the small cubes, and `T_k1_Q` for an intermediate `Q`.

## 4. Sections 4.3–4.5: Lemma C, the links, `T_1`

- *Lemma C.* `T_Kf_c = β_c + Σ_b n'_b(⟨β'_b,f_c⟩ - ⟨β_c,f'_b⟩)`. Only the pairings are used; `f_a, f'_b` may be unbounded or discontinuous. Sizes and gradients are as claimed.
- *Sizes.* `EE'ρ_0^d = ρ_0^{d-(d-1)σ+2ε} >= 1` for small `ε`: this is the only place where `σ > d/(d-1)` is used, and it is needed. `t_{i-1} <= CE` on the necklace, `t_{i-1} <= C2^{iα}` on the shells (from `α+α' >= d`); at `i = J` the two match because `E <= ρ_0^{-α}`. `β_i` is at most `C` times the size of `e_2` on `B_i`, where the dual functions live. Correct.
- *(L0), (Li).* All compatibility conditions recomputed; `⟨χ_P,e_1'^{per}⟩ = |P|` by periodicity. `T_{K_0^P}f = β_0⟨n_2,f⟩ + n'_2⟨β'_0,f⟩`; so for `P ⊄ Q` the result is supported in `B_0^P`, outside `Q`.
- *(X).* The five conditions for the third pair recomputed. `⟨β_3,f'_3⟩ = Ag|P| = ⟨f_3,β'_3⟩` holds **because the coefficients `(g,A)` of `b_Q^1` and `b_Q^2` are the same**; with `(g,A)` and `(h,B)` the difference would be `(hA-gB)|P|`. This is the flux that Section 5 has to transport. The sizes `E|V|`, `E'|V|` and the dual function `n_3` are correct. If `p = q`, then `T = T*` and `b_Q^1 = b_Q^2`.
- *The curves.* `R_{i+1}` is the dyadic parent of `R_i`, so `R_i` has `d` faces inside `R_{i+1}`, and `R_{i+1}∖R_i` is connected and touches every face of `R_{i+1}`. The curves can be chosen one after another: for `d >= 3` a connected open set stays connected if finitely many arcs and disjoint compact convex sets are removed. They cross each `∂R_i` once, at different points; this is what makes the exit links of different `Q` different. The forbidden sets are the convex hulls of **all** balls `B_i^{P'}`, `i >= 0`, so the curves do not depend on `J`. For small `ρ` the spacing `3ρ…6ρ` leaves room to keep the balls away from `∂R_i` at an orthogonal crossing. Correct. `d >= 3` is used only for the disjointness.
- *Order of the choices.* `N`; `G`; `η`; `m_k, n_k`; `m_*`; curves; `J`. The number of necklace balls is at most `C'/ρ_0` with `C'` independent of `J`, and `E^pρ_0^{d-1} = ρ_0^{εp} → 0`. For Theorem 3 there are only finitely many `Q` with necklaces, so `o(1)` is uniform.
- *`T_1f_Q^1` on `Q`.* For good `P ⊂ Q` the links telescope to `-A_Q(P)χ_P`; the exit link contributes `-A_Q(P)t_{i-1}θ_i` inside `Q` and `A_Qt_iθ_{i+1}-ψ` outside. Links of other cubes `R ∋ P` see `g_Qe_1+A_Qe_2` on both balls (if `R ⊊ Q`) or zero. For bad `P` everything is at most `CG` and lives on `3P`; these sets have measure at most `C2^{n_*-m_*}|Q|`, and `G^u2^{n_*-m_*} <= 1`. Correct.
- *All dyadic cubes.* `ℓ(Q) < 2^{-n_*}`: `b = 1_Q`, (B5) and (4.5). `Q` disjoint from `Q_0` (also in other quadrants, also inside `2Q_0`): `T_01_Q = 0` on `Q`, `|T_11_Q| <= C`. `Q ⊋ Q_0`: `|Q∖2Q_0| >= (1-(3/4)^d)|Q|` and `Tb_Q = 0`. Correct.
- *Is `||T||` still large?* Yes. By (4.5) and Schur's test `||T_1||_{2→2} <= C(d,p,q)`, so `||T|| >= ||T_0|| - C >= cL - C`. The constant `C` is very large (about `5·10^4` in the finite model for `d = 3`, because of the small shells), so the bound says something only for large `N`; this is harmless.
- *Numerics.* `links_model.py`: all identities for `T` and `T*` up to rounding, also for several nested exits; `sup|K_i|ρ_i^d` stays bounded as `ρ_0 → 0` if `(d-1)σ > d` and grows like `ρ_0^{(d-1)σ-d}` otherwise. `end_to_end.py`, part A: complete operator `T_0+T_1` on a probability tree, no localization, every node of the tree is a cube `Q` with its own exit link. For all 1279 cubes at once `|Tb_Q|, |T*b_Q| <= 0.7` on `Q`, while `|Tb_Q|` outside `Q` grows from `10^4` to `10^{14}` with `J`: the systems are not buffered, and the kernel constant is the same for all `N, J`.

## 5. Section 5: all exponents

- *(5.1).* `(p-1)(q-1) < 1` is equivalent to `σ > 1`. Both exponents recomputed.
- *Extra steps.* `e = -2B/t'` is constant, `B` ends at zero, `E z = 0`, `E z^2 = 1/2` (all `M >= 3`). `E|G|^m <= C_m` (Khintchine). First side: `(v,w) → (v+σgG, w-σgG)`; second side: `(v',w') → (h+2σw'G, 0)`. Correct.
- *Lemma A'.* Symmetric visit: factor `Cπ^{1-p/2}` for `Φ_p = |v|^p+π^{-p/2}|w|^p`, for every exponent (growth if `q > 2`). One-sided visit: `Cπ^{1-p}` for the first side, `Cπ` for the second. The super-cycle gives `π^{k_1(1-p)+k_2(2-p)-p/2}` and `π^{k_1+k_2(2-q)-q/2}`, both at most `1/2` for small `π`. A start in the middle of a super-cycle costs a factor `C(π)`. Start states with remaining extra steps: `E|w|^p <= C`, `|h-1| <= 2`. Correct.
- *Numerics.* The supremum over all start states (mid-run, `j >= 1`, any number of remaining extra steps) is the same number for `N = 120` and `240` for both sides (three pairs `p, q`; also `N = 360` in a longer run). With only symmetric or only one-sided visits one side explodes, as it should.
- *Step (E).* `φ̂(e_1) = φ̂(2e_1) = 0` for the given `φ`, so `T_k^P1 = cos`, `T_k^{P*}1 = 0`, `T_k^{P*}cos = 1/2` in the core. `z_{P'}` has the exact law inside every cube of `D_{m_k}`, and these cubes are alive or dead as a whole. Correct.
- *Normalisation.* `∫_Q(b^2T_0b^1 - b^1T_0*b^2) = 0` by Fubini; with (B2), (B3) this gives `|α_Q| <= C`. After the shift `∫_QN_Q = 0`, because `∫_Qh_Q = |Q|`. Correct.
- *Horizontal necklaces and (X').* `|s_l| <= CG^2/(E'ρ^d) <= E` for large `J`, since `EE'ρ_0^d = ρ_0^{-c_0} → ∞`. All nine compatibility conditions of (X') recomputed; the last one is `F_l-F_{l-1} = N_Q(P)|P|`. The dual functions for `|V| <= 1` (on `H^±`; there are at least two `P` in `Q`) and `|V| > 1` are correct. On the balls of `H^Q_l` the terms `±s_lθ_H` cancel completely; `T*` produces nothing there. For `R ≠ Q` the function `b_R` vanishes on these balls, so it does not matter that they cross boundaries of other cubes. Correct.
- *Numerics.* `end_to_end.py`, part B: tree of the mixed walk with `T_0 ≠ T_0*`, the actual `(g,A)`, `(h,B)` and horizontal necklaces for all 119 cubes at once: `T_0b = A`, `T_0*b' = B`, `∫N_Q = 0` and all links up to rounding.

## 6. Section 6: test functions on all cubes

- *Geometry.* All coordinates increase along `Γ_P`, so a cube is left once, through an upper face; two consecutive centres differ by at least `3ρ` in every coordinate, hence only one ball can meet `∂Q`. The function is zero on this ball, and the zone kernel shifts by two indices. This is the right idea.
- *Zones.* (6.3) and (6.4) recomputed by telescoping. The flux form `x_2x'_1-x_1x'_2` is invariant under simultaneous rotations, so the connecting kernels exist. `t_{J-1} <= CE` holds because `(d-1)σ >= d+2ε`.
- *Lemma D.* Correct. In the model (`links_model.py`) it fails only for the first ball and the last two balls of an inner zone; the text excludes five on each side.
- *`κ(P,Q) >= k(Q)`.* `D(P,Q) <= √d ℓ(Q)+O(ℓ) < C_3ℓ(Q) < τ_k`. Correct.
- *(6.1).* In the second case `F` has mean one on every `S' ∈ D_{n_{k+1}}`, so step `k+1` gives `O(1)`. Correct.
- *Few irregular cubes.* The five sets cover all cases (also `P` whose cube `S` contains exits in zones `k` and `k+1`, and `κ >= k+2`), with measure at most `C|Q|/M_0`; `M_0 = C_4G^u` absorbs the bound `CG` there. Correct. `M_0` is fixed before the scales.
- *Small and large cubes, cubes that meet the boundary of `Q_0`.* Correct.
- `p, q < 2` is needed, since for different coefficients the flux `N_Q` would have to be transported horizontally for a continuum of cubes.

## 7. Is this the right negative answer to the question of the source?

**Yes.**
1. *The question.* HN, arXiv version 1, Remark 2.10: "Whether one can remove the word 'buffered' from Theorem 2.9 for general exponents remains open." That theorem (2.10 in version 2) says: for a standard kernel that is bounded *qualitatively*, buffered `(p,q')`- and `(q,p')`-systems on all dyadic cubes imply a bound for `||T||_{2→2}` that depends only on the implied constants. Theorems 3 and 4 give such kernels with uniform implied constants and norms that tend to infinity. So for `d >= 3`, `σ > d/(d-1)` the word cannot be removed. The quantifiers are the same.
2. *Hofmann's formulation* (arXiv:0705.0840, Theorem 1.3) also has dyadic cubes, `K ∈ L^∞`, and a bound that is independent of `||K||_∞`.
3. *One operator (addition of mine).* The answer does not depend on how "bounded" is quantified: *for `d >= 3`, `σ > d/(d-1)` there is one standard kernel with `|K| <= 1` such that `T` and `T*` have accretive systems as in the problem, but `T` is not bounded on `L^2(R^d)`.* Proof: let `T_j` be as in Theorem 4 with `||T_j|| >= j`, with kernel `K_j` supported in `2Q_0×2Q_0`. Move it by dilation and translation to a dyadic cube `Q_j` of side `λ_j = 2^{k_j}`, that is, take `λ_j^{-d}K_j(x/λ_j-v_j, y/λ_j-v_j)`; this keeps the standard constants and the norm, and the kernel is at most one if `λ_j` is large. Choose `v_j` such that the distance of `2Q_j` to all `2Q_i`, `i < j`, is at least `C_dΣ_{i<=j}λ_i`. Let `K` be the sum. The supports `2Q_j×2Q_j` are disjoint, so the standard estimates hold with the same constant. Test functions: for `Q ⊂ Q_j` the transported ones; for `Q` disjoint from all `Q_j` take `1_Q`; if `Q` strictly contains some `Q_j`, take a multiple of the indicator of `Q∖∪_i2Q_i`, a set of measure at least `c|Q|`, for which `Tb_Q = 0`. For systems on all cubes (Theorem 5) the same construction works: if `Q` meets only one of the blocks, use the functions of `T_j`; if it meets at least two, their part of `Q` is small, and the indicator of the rest will do. ∎
4. *What it does not answer* (Remark 3 of the file is correct; this must be on the sheet).
   - *All truncations at once.* Martikainen–Mourgoglou–Tolsa (Theorem 4.6) and Merlo–Mourgoglou–Puliatti (Corollary 1.5) assume `sup_{ε>0} ∫_Q|T_εb_Q|^{q'} <= C|Q|` with one `b_Q` for all `ε`. This is stronger, and it fails here: for `Q = Q_0` and `ε` between the scales of the steps `L` and `L+1` one has `T_εb_{Q_0} = L+O(1)` on most of `Q_0`. For this version the range `σ > d/(d-1)`, `d >= 3`, stays open.
   - *All cubes* instead of dyadic cubes if `max(p,q) >= 2`.
   - Antisymmetric kernels.
5. *One truncation.* If `T_δ` alone is tested, the answer is the same: `T_δb → Tb` uniformly as `δ → 0` for the bounded kernels here, with an error at most `C sup|K| δ^d sup|b|`.

## 8. Literature and novelty

The search for `audit_hostile_A.md` (all 125 works citing the six main sources) contained no counterexample to a local Tb theorem. New searches of 22 December 2026: two web searches (counterexample, exponents, failure without buffer) and six arXiv searches (Tb theorem, accretive, testing conditions, each with "counterexample"; "local Tb"): nothing relevant. Auscher–Routin (arXiv version 2, p. 2) *expected* the statement to fail "for exponents close to 1"; for `d >= 3` they were right, for `d = 1, 2` not. Auscher–Hofmann–Muscalu–Tao–Thiele remark after the proof of their Theorem 6.8 that dual exponents "are necessary to control such expressions as `⟨Tb^1_P,b^2_P⟩`"; no example is given.

*By-product.* `T_0` alone shows, in every dimension, that `(s,s)`-systems for `T` and `T*`, `s < 2`, do not imply boundedness, also if they are given on all cubes (use `F_Q` of 6.5 without `T_1`). So the main theorem of the withdrawn preprint arXiv:1206.2861v1 (`(u,u)`-systems for all `u > 1`) is false for `u < 2`, not only unproved. Checked by me; it agrees with the numerical evidence in `audit_hostile_A.md`, Section 3.

**Novelty verdict: NEW AS FAR AS I CAN TELL** (Theorems 3, 4, 5).

## 9. Fixes (all minor)

1. *6.5.* Theorem 5 speaks of infinitely many cubes `Q`, so the terms `o(1)` must be uniform in `Q`. They are: necklaces are used only for `|Q| >= (M_02^{-n_*})^d`, and `|𝒩|`, `Σ_{B⊂𝒩}E^p|B|` and `Σ_{B⊂𝒩}E'^q|B|` do not depend on `Q`. Add this sentence.
2. *6.2.* Say why lower faces cause no trouble: every centre lies at least `3ρ` above `x_P` in each coordinate.
3. *4.4, 5.3.* Say that `R_{i+1}` is the parent of `R_i` and that the curves are chosen one after another (Section 4 above).
4. *Theorems 3–5.* Add "for every `α ∈ (0,1]`"; the source has a general `α`.
5. *Remark 2.* `T_#b_Q >= cL`: give the example `Q = Q_0` of Section 7, item 4.
6. *Sheet.* State the three limits of Section 7, item 4.

## 10. Wording that I accept for the sheet

```latex
\begin{theorem*}[Answer to the problem]
Let $d\ge1$ and $p,q\in(1,\infty)$.
\textup{(a)} If $d\le2$, or if $d\ge3$ and $\frac1p+\frac1q\le\frac d{d-1}$, then the answer is yes: if $T$ is as in the restatement
above, $T$ has a $(p,q')$-accretive system and $T^*$ has a $(q,p')$-accretive system, not necessarily buffered, then $T$ is bounded
on $L^2(\R^d)$, with norm controlled by $d,\alpha,p,q$ and the implied constants.
\textup{(b)} If $d\ge3$ and $\frac1p+\frac1q>\frac d{d-1}$, then the answer is no: there is a constant $C$, and for every $\Lambda$
there is a kernel $K\in C_c^\infty(\R^d\times\R^d)$, such that $K$ satisfies the kernel estimates with constant $C$ (for every
$\alpha\in(0,1]$), $T$ has a $(p,q')$-accretive system and $T^*$ has a $(q,p')$-accretive system, both with constant $C$, and
$\|T\|_{L^2\to L^2}\ge\Lambda$. There is also a single standard kernel $K$ with $|K|\le1$ for which $T$ and $T^*$ have such systems and
$T$ is not bounded on $L^2(\R^d)$.
\textup{(c)} If in \textup{(b)} also $p,q<2$, then the test functions can be given on all cubes, not only on the dyadic ones.
\end{theorem*}
\noindent So the buffer in \cite[Theorem~2.10]{HN20} can be removed for all $p,q$ if $d\le2$, and exactly for
$\frac1p+\frac1q\le\frac d{d-1}$ if $d\ge3$.

\noindent\textbf{What is not covered by \textup{(b)}.} The stronger hypothesis of \cite{MMT18,MMP26} that the same functions $b_Q$
satisfy the testing conditions for all truncations $T_\varepsilon$ with uniform constants (for this version the range
$\frac1p+\frac1q>\frac d{d-1}$, $d\ge3$, remains open); test functions on all cubes if $\max\{p,q\}\ge2$; antisymmetric kernels.
```

"Solved" may be used without restriction for the problem in the sheet's restatement, once a second independent check of (b) is positive. If only Theorem 3 is confirmed, the problem is solved for `d <= 3` (for `d = 3` the condition `σ > 3/2` forces `p, q < 2`); for `d >= 4` the case `max(p,q) >= 2`, `σ > d/(d-1)` is then open, and the status should stay *partial*, because the restatement asks about each pair `p, q`.

## 11. Code (`code_audit_B/`)

`walk_moments.py` (walks of 4.1 and 5.1), `step_checks.py` (one step with convolution kernels), `links_model.py` (links (X), (X'), (H), zone and connecting kernels, Lemma D), `end_to_end.py` (complete finite models for Theorems 3 and 4). Own code; no verdict depends on it.
