# Blind reconstruction (level 1) — target `lpp-weights` (P121-Q2)

Role: blind reconstructor, **level 1** (only the hypotheses and the claimed conclusions were given).
Phase 1 inputs: `targets/ROLES.md`, the DKNPS source `data/src/P121/exponentially-many-paths-finite5.tex`
(Duminil-Copin, Kesten, Nazarov, Peres, Sidoravicius, Ann. Probab. 48 (2020); arXiv:1801.05777), and standard facts
(Chernoff bounds, binomial estimates). Before Phase 1 was saved, no file of `targets/lpp-weights/` other than this one was opened.
Scratch code lives in `/tmp/lpp_blind/` (outside the repository); it is evidence only.

Summary of Phase 1: **(A) [proved]**, **(B) [proved]** (independent proofs below, with the case split requested).

---------------------------------------------------------------------------------------------------------------------------

# PHASE 1

## 0. Conventions and basic facts

* `d ≥ 2`. For `x ∈ Z_+^d` put `n := ‖x‖` (ℓ¹ norm). A directed path from 0 to x is `π = (π_0,…,π_n)`, `π_0 = 0`, `π_n = x`,
  `π_{i+1} − π_i ∈ {e_1,…,e_d}`; it has `n+1` sites and `‖π_i‖ = i` (index = level). DKNPS call `n+1` the length. A path of
  length `n` from 0 (point-to-anywhere) is `(π_0,…,π_{n−1})`. `B_x := {z : 0 ≤ z ≤ x}` (coordinatewise).
* Turn: `π_k` with `0<k<n` and `π_{k+1}−π_k ≠ π_k−π_{k−1}`. Its partner `π_k^* := π_{k−1}+π_{k+1}−π_k`. Then `π_k^* ∉ π`,
  `‖π_k^*‖ = k`, `π_{k−1} ≤ π_k^* ≤ π_{k+1}` coordinatewise, and both `π_{k−1}→π_k^*` and `π_k^*→π_{k+1}` are unit steps.
  Bifurcation: a turn with `ω_{π_k} = ω_{π_k^*}`.
* `Π^{(x)}` = maximal paths 0→x, `Π^{(n)}` = maximal paths of length n. `W_π = Σ_{z∈π} ω_z`; `W'` refers to `ω'`.
  For a path π and `u,v ∈ π`: `π(u,v)` = sites strictly between.
* `F̄(s) := P(ω_0 > s)`, `p(v) := P(ω_0 = v)`, `m_1 := E ω_0`. `h(u) := −u log u − (1−u) log(1−u)`;
  `Σ_{j ≤ uN} C(N,j) ≤ e^{N h(u)}` for `u ≤ 1/2`. The number of directed paths 0→x is at most `d^n`.
* **Affine invariance.** `ω ↦ αω + c` (`α>0`) changes every competing path weight by the same map (all competitors have the same
  number of sites), so `Π^{(x)}` and `Π^{(n)}` are unchanged.

Facts used repeatedly (none depends on the law):

* **(F1)** If `π ∈ Π^{(x)}` has `m` bifurcations then `|Π^{(x)}| ≥ 2^{⌈m/2⌉}`: switching `π_k → π_k^*` at any set of bifurcations
  with pairwise index distance ≥ 2 gives distinct directed paths of the same weight.
* **(F2)** DKNPS Lemma 2.4 (multi-valued map principle) is proved by rearranging sums of non-negative terms; it holds verbatim on a
  countable probability space. For point-to-point problems every event below is measurable with respect to `(ω_z)_{z∈B_x}`
  (transformations only touch sites of `B_x`), and under a purely atomic law `supp^{B_x}` is countable with
  `P(ω) = Π_z p(ω_z) > 0`.
* **(F3)** DKNPS Lemma 2.5 (local `T`, `|Π(ω)| ≤ 2^{δn}` and `|S| ≤ δn` on `E` ⇒ `|𝒯(ω')| ≤ 2^{5δn}`) uses only (F1) and the
  definition of locality.
* **(F4) Monotone site operations.** For an atom `v` and a site `z` let `Set_v: ω'_z = v`, `Raise_v: ω'_z = max(ω_z, v)`,
  `Lower_v: ω'_z = min(ω_z, v)`. *Lemma.* Let `M` be a finite set of sites, each `z ∈ M` carrying one such operation with atom
  `v_z`, all other sites unchanged; call the result `O(ω)`. Then for every `ω'` and every event `A`,
  `P({ω ∈ A : O(ω) = ω'}) ≤ P(ω') · Π_{z∈M} p(v_z)^{−1}`.
  *Proof.* The preimage lies in the product set `{ω_z = ω'_z, z ∉ M} × Π_{z∈M} A_z`, `A_z = {u : O_z(u) = ω'_z}`. If
  `ω'_z ≠ v_z` then `A_z = {ω'_z}` (Raise/Lower) or `A_z = ∅` (Set); if `ω'_z = v_z` then `P(ω_z∈A_z) ≤ 1 = p(ω'_z)/p(v_z)`. ∎
  When `M` and the operations depend only on `F = (π,S)` (not on ω), condition (2.4) of DKNPS holds with
  `ε = (min_{z∈M} p(v_z))^{|M|}`. This replaces "set to 0 = min Θ / set to 1 = max Θ": `Lower_a` never increases and `Raise_b`
  never decreases a weight, whatever the atoms `a, b` are.

**Negations.** Thm 1 fails ⇔ for every `δ>0`, `P(|Π^{(n)}| ≤ 2^{δn}) > e^{−δn}` for infinitely many `n`. Thm 2 fails ⇔ for some
`β>0` and every `δ>0` there are `x ∈ C_β` with `‖x‖` arbitrarily large and `P(|Π^{(x)}| ≤ 2^{δ‖x‖}) > e^{−δ‖x‖}`
(Thm 2 is vacuous for `β > 1−1/d`, since then `C_β = {0}`).

## 1. Exactly where DKNPS use that Θ is finite (and the replacement)

* **(U1)** Prop. 2.1 and Prop. 2.2: "large deviations for bounded i.i.d. variables". Replacement: Chernoff bounds; Prop. 2.1
  needs only `E e^{tω^−} < ∞`, Prop. 2.2 only `E e^{tω^+} < ∞` (Section 2.1).
* **(U2)** Normalisation `min Θ = 0`, `max Θ = 1`, `p = min{P(0),P(1)} > 0`: used (a) for the cost `ε` and (b) for monotonicity
  (setting to 0 lowers, setting to 1 raises). Replacement: (F4) with two atoms `a < b`.
* **(U3)** Lemma 3.1, Claim 1: `W_max = n+1` forces every maximal path of `ω'` to use only sites of weight `max Θ`. Needs the
  top of the support to be an atom (Case II below); in Case I the lemma is not needed.
* **(U4)** Lemma 3.2: the gap `c` between `1` and the second largest element of Θ bounds the number of non-top sites on a path of
  weight `> (1−δ)n` by `δn/c + 1`. Fails if atoms accumulate at the top. Replacement: atoms near the top are rare along every path
  (event `H_θ`, Lemma 2.6).
* **(U5)** Claim 2 (proof of Thm 2): uses `ω_{y_0} − ω_{y_0^*} ≤ 1 = max Θ − min Θ`. Fails for unbounded support. Replacement:
  the good-turn conditions (g1) `ω_y ≤ b`, (g2) `ω_{y^*} ≥ a'`, and the deficit threshold `D = b − a'` (Section 2.2); turns with
  `ω_{y^*} < a'` are rare along every path.
* **(U6)** Lemma 3.3: "`W^{x_{j−1},x_j}` ≤ maximal weight from `x_{j−1}` to `x_j`" uses `ω_{x_j} ≥ 0`. Replacement: an
  "endpoint excluded" version of Lemma 3.2 obtained by conditioning on `ω_y = 1` (Lemma 2.6').
* **(U7)** (Not about finiteness; recorded for the auditor.) In Claim 2, first bullet, the sites of `π'(z_0, y_0^*)` need not lie
  in the ℓ¹-ball of radius R about `y_0`: for `d = 2`, `y_0 = 0`, `π` arriving along `e_1` and leaving along `e_2`,
  `z_0 = −R e_1`, the site `z_0 + e_2` lies at distance `R+1`. So "composed of sites of weight 0" is literally false. In their
  `[0,1]` setting the conclusion survives (at most one such site, weight ≤ 1 < R−1), and a brute-force test of the ball version
  found no failure. Below I use the box `D(y)`, which contains every directed path between its sites, and the issue disappears.
  Minor: the number of increments `a ∈ Z_+^d` with `‖a‖ = r` is `C(r+d−1,d−1) ≤ (r+1)^{d−1}`, not `r^{d−1}`.

## 2. Claim (A) — **[proved]**

Hypotheses (H_A): the law of `ω_0` is purely atomic, non-degenerate, and `E e^{t_0|ω_0|} < ∞` for some `t_0 > 0`.
Conclusion: Thm 2 (for every `β>0` some `δ(β)>0`) and Thm 1 hold.

### 2.1 Every maximal path has many turns

**Prop 2.1'.** For every `β>0` there are `μ > m_1` and `c>0` with `P(W^{(x)}_max < μ‖x‖) ≤ e^{−c‖x‖}` for `x ∈ C_β`, `‖x‖` large.

*Proof.* Let `M = max_i x_i ≤ (1−β)n`. There is a path 0→x with at least `βn` turns: if `M ≥ n−M`, write the most frequent
direction `L` alternately with the `n−M` other letters, `L u_1 L u_2 … L u_{n−M} L^{2M−n}` (≥ `2(n−M) ≥ 2βn` changes); if
`M < n−M`, no letter exceeds half the word, and the letters can be arranged with no two equal neighbours (`n−1` changes). Take
such a path `γ` and a set `S` of at least `βn/2` of its turns with pairwise index distance ≥ 2. For every `S' ⊂ S`, switching
at `S'` gives a directed path, so `W_max ≥ V := Σ_{y∈S} max(ω_y,ω_{y^*}) + Σ_{z∈γ\S} ω_z`, a sum of `n+1` independent variables
(the `y^*` are distinct and off γ). Put `m_2 := E max(ω,ω') > m_1` (strict by non-degeneracy). Then
`EV ≥ (n+1)m_1 + (βn/2)(m_2−m_1)`. Both summand types `X` satisfy `E e^{λX^−} ≤ E e^{λω^−} < ∞` for `λ ≤ t_0`, so
`log E e^{−λ(X−EX)} ≤ Cλ²` for `λ ≤ λ_0`, and Chernoff gives `P(V ≤ EV − εn) ≤ e^{−(λε − 2Cλ²)n}`. With
`ε = β(m_2−m_1)/8` and `μ := m_1 + β(m_2−m_1)/4`, `P(W_max < μn) ≤ e^{−cn}` for large n (the `O(1)` from `(n+1)m_1` is absorbed). ∎

**Prop 2.2'.** For every `μ > m_1` there is `κ>0` such that for all `x ∈ Z_+^d` with `‖x‖` large,
`P(∃ path π: 0→x with |turn_π| < κ‖x‖ and W_π ≥ μ‖x‖) ≤ e^{−κ‖x‖}`.

*Proof.* `Λ(λ) := log E e^{λω} = λm_1 + O(λ²)` for small `λ>0` (upper exponential moment). Pick `λ` with
`Λ(λ) ≤ λ(m_1 + (μ−m_1)/2)`; for a fixed path, `P(W_π ≥ μn) ≤ e^{−λμn + (n+1)Λ(λ)} ≤ C e^{−c'n}`, `c' = λ(μ−m_1)/2`. Paths
with `< κn` turns: at most `d · e^{n h(κ)} (d−1)^{κn}`. Choose `κ` with `h(κ) + κ log(d−1) + κ < c'`. ∎

**Cor 2.3'.** For every `β>0` there is `κ = κ(β) > 0` with `P(∃π ∈ Π^{(x)} : |turn_π| < κ‖x‖) ≤ e^{−κ‖x‖}` for `x ∈ C_β`,
`‖x‖` large. (Combine 2.1' and 2.2' with `μ = μ(β)`.) **[proved]**

### 2.2 The final transformation in general form **[proved]**

Parameters: atoms `a < b`, a real `a' < b`, an integer `R ≥ 2`; `D := b − a' > 0`.

**Good turns.** For a path π from 0 to x, a turn `y = π_k` is *(a',b,R)-good* if `R ≤ k ≤ n−R` and
(g1) `ω_y ≤ b`; (g2) `ω_{y^*} ≥ a'`; (g3) `Σ_{j=k−R+1}^{k−1} (b−ω_{π_j})^+ > D` and `Σ_{j=k+1}^{k+R−1} (b−ω_{π_j})^+ > D`.

**Boxes.** `D(y) := {z : π_{k−R} ≤ z ≤ π_{k+R}}` (coordinatewise), `D°(y) := D(y) \ {π_{k−R}, π_{k+R}}`; `|D(y)| ≤ (2R+1)^d`.
(B1) `D(y) ∩ π = {π_{k−R},…,π_{k+R}}`; the levels of `D(y)` form `[k−R, k+R]`; `D(y)` meets level `k−R` only in `π_{k−R}` and
level `k+R` only in `π_{k+R}`. (B2) `y^* ∈ D°(y)`, and for every turn `π_l` with `k−R<l<k+R`, `π_l^* ∈ D°(y)` (because
`π_{l−1} ≤ π_l^* ≤ π_{l+1}` and `π_l^* ∉ π`). (B3) Every directed path between two sites of `D(y)` stays in `D(y)`.
(B4) If the elements of `S` have pairwise index distance `≥ 2R+1`, the boxes `D(y)`, `y∈S`, have disjoint level ranges, hence are
disjoint.

**Transformation.** For `π ∈ Π^{(x)}(ω)` and `S` a set of good turns of π with pairwise index distance `≥ 2R+1`, let
`ω' = T(ω,π,S)` be: for each `y = π_k ∈ S`: `Set_b` on `y` and on `y^*`; `Raise_b` on `π_j`, `k−R<j<k+R`, `j≠k`; `Lower_a` on
every other site of `D°(y)`; all other sites unchanged. Write `S^* := {y^* : y ∈ S}`.

Observations. (O1) `ω' ≥ ω` on π (Raise; and `Set_b` on `y` is a raise by (g1)). (O2) `ω' ≤ ω` on every site off `π ∪ S^*`.
(O3) `ω'_y = ω'_{y^*} = b` for `y ∈ S`. (O4) For `y = π_k ∈ S`: `ω'_{π_j} ≥ b` for `k−R<j<k+R`, and `ω'_z ≤ a < b` for
`z ∈ D°(y) \ (π ∪ {y^*})`. (O5) For `y = π_k ∈ S`: `Σ_{j=k−R+1}^{k−1}(ω'−ω)(π_j) = Σ_{j=k−R+1}^{k−1}(b−ω_{π_j})^+ > D ≥ ω_y − ω_{y^*}`
by (g1)–(g3); the same for `j = k+1,…,k+R−1`.

**Prop 2.2 (locality).** `T` is local in the sense of DKNPS Def. 2.6.

*Proof.* Let `π' ∈ Π(ω')` and let `(z_0,z_1)` be an excursion: `z_0,z_1 ∈ π`, `π'[z_0,z_1] ∩ π = {z_0,z_1}`, with
`E := π'(z_0,z_1) ≠ ∅`; put `P := π(z_0,z_1)` (same number of sites). Replacing `E` by `P` in `π'` gives a directed path 0→x;
call this operation "substitution". I show: either (i) `E ∩ S^* = ∅` and `W_E = W_P`, `W'_E = W'_P`; or (ii) `E = {y^*}` with
`y ∈ S` and `z_0, z_1` the neighbours of `y` on π (then `W'_E = b = W'_P`).

*Case 1: `E ∩ S^* = ∅`.* `W'_E ≤ W_E ≤ W_P ≤ W'_P` by (O2), maximality of π in ω (substitution in π), and (O1). Maximality of π'
in ω' gives `W'_E ≥ W'_P`. Hence equality throughout, in particular `W_E = W_P`.

*Case 2: `E ∩ S^* ≠ ∅`.* Let `y_0 = π_k` be such that `y_0^*` is the first site of `E` (in path order) lying in `S^*`.
Since `‖z_0‖ < k`, `z_0 = π_j` with `j ≤ k−1`. Suppose `j ≤ k−2`. Put `E_0 := π'(z_0, y_0^*) ≠ ∅` and
`P_0 := π(z_0,y_0) = {π_{j+1},…,π_{k−1}}` (same cardinality). Replacing `E_0` by `P_0` in `π'` gives a directed path (the step
`π_{k−1} → y_0^*` is a unit step), so maximality of π' forces `W'_{E_0} ≥ W'_{P_0}`. But:
- (2a) if `j ≥ k−R`: by (B3) `E_0 ⊂ [z_0, y_0^*] ⊂ D(y_0)` (as `π_{k−R} ≤ z_0` and `y_0^* ≤ π_{k+1} ≤ π_{k+R}`), and `E_0` avoids
  `π ∪ {y_0^*}`, so by (O4) `W'_{E_0} ≤ a|E_0| < b|P_0| ≤ W'_{P_0}`;
- (2b) if `j < k−R`: `E_0` avoids π and `S^*` (choice of `y_0`), so `W'_{E_0} ≤ W_{E_0}` (O2). The path
  `z_0 → E_0 → y_0^* → π_{k+1}` is directed, so maximality of π in ω gives `W_{E_0} + ω_{y_0^*} ≤ W_{P_0} + ω_{y_0}`. Since
  `P_0 ⊃ {π_{k−R+1},…,π_{k−1}}`, (O1) and (O5) give `W'_{P_0} − W_{P_0} > D ≥ ω_{y_0} − ω_{y_0^*}`. Hence
  `W'_{E_0} ≤ W_{P_0} + ω_{y_0} − ω_{y_0^*} < W'_{P_0}`.

Both contradict maximality, so `z_0 = π_{k−1}`. Symmetrically, if `y_1^* ` is the last site of `E` in `S^*`, `y_1 = π_l`, then
`z_1 = π_{l+1}`. Suppose `E` contains two sites of `S^*`; take two consecutive ones `y_2^*, y_3^*` along `E`, `y_2 = π_k`,
`y_3 = π_l`, `l ≥ k+2R+1`. Put `E_1 := π'(y_2^*, y_3^*)`, `P_1 := π(y_2,y_3)`. `E_1` avoids π and `S^*`, so `W'_{E_1} ≤ W_{E_1}`;
the path `π_{k−1} → y_2^* → E_1 → y_3^* → π_{l+1}` is directed, so `ω_{y_2^*} + W_{E_1} + ω_{y_3^*} ≤ ω_{y_2} + W_{P_1} + ω_{y_3}`;
`P_1` contains the two disjoint windows `{π_{k+1},…,π_{k+R−1}}` and `{π_{l−R+1},…,π_{l−1}}`, so
`W'_{P_1} − W_{P_1} > 2D ≥ (ω_{y_2}−ω_{y_2^*}) + (ω_{y_3}−ω_{y_3^*})`. Hence `W'_{E_1} < W'_{P_1}`; replacing `E_1` by `P_1` in
`π'` is a directed path (`y_2^* → π_{k+1}` and `π_{l−1} → y_3^*` are unit steps) of larger ω'-weight: contradiction. So `E`
contains exactly one site `y_0^*` of `S^*`, `z_0 = π_{k−1}`, `z_1 = π_{k+1}`, and `E = {y_0^*}`.

*Locality, item 2* is exactly the dichotomy (i)/(ii). *π is maximal in ω'*: for `π' ∈ Π(ω')`, `W'_{π'} − W'_π` is the sum over
excursions of `W'_E − W'_P = 0`. *Locality, item 1 (bifurcations)*: let `z = π_l ∉ S` be a turn that is a bifurcation in ω'. If
`k−R<l<k+R` for some `y = π_k ∈ S`, then `ω'_z ≥ b` (O4) while `z^* ∈ D°(y) \ (π ∪ {y^*})` (B2; `z^* ≠ y^*` since their levels
differ), so `ω'_{z^*} ≤ a < b`: impossible. Otherwise, by (B1)/(B4), neither `z` nor `z^*` lies in any `D°(y)` (at levels
`k±R` the box contains only `π_{k±R} ∈ π`, and `z^* ∉ π`), so both are unchanged and `z` was a bifurcation in ω. ∎

[numerical] A brute-force test in `d = 2` (grids up to 13×12, several atomic laws, `R ∈ {2,3}`, about 1,160 non-trivial trials)
checked maximality of π in ω', item 1 and item 2 on every maximal path of ω': no failure. A deliberately broken variant (no
`Lower_a`) was caught by the same checker. Evidence only.

**Prop 2.3 (conclusion from many good turns).** Fix `β, a<b, a'<b, R`. Suppose there are `δ_3 > 0` and `n_0` with, for
`x ∈ C_β`, `n = ‖x‖ ≥ n_0`:
`P(|Π^{(x)}| ≤ 2^{δ_3 n} and ∃π ∈ Π^{(x)} with fewer than δ_3 n good turns) ≤ e^{−δ_3 n}`. Then there is `δ>0` with
`P(|Π^{(x)}| ≤ 2^{δn}) ≤ e^{−δn}` for `x ∈ C_β`, `n` large.

*Proof.* Apply (F2) with `E := {|Π| ≤ 2^{δn}} ∩ {every π ∈ Π has ≥ δ_3 n good turns}`, `E'` = everything,
`𝒮(ω) := {(π,S) : π ∈ Π(ω), S ⊂ good turns of π, |S| = ⌊δn⌋, pairwise index distance ≥ 2R+1}`, `T` as above.
(a) `ε = p_*^{(2R+1)^d ⌊δn⌋}`, `p_* := min(p(a),p(b))`, by (F4): the modified set `∪_{y∈S} D°(y)` and the operations depend only
on `(π,S)`. (b) Taking every `(2R+1)`-th good turn gives `≥ δ_3 n/(2R+1)` admissible turns, so
`|𝒮(ω)| ≥ (δ_3/((2R+1)δ))^{⌊δn⌋}`. (c) `|𝒯(ω')| ≤ 2^{5δn}` by (F3) and Prop 2.2. Hence, using `2^{5δn} ≤ 2^{6⌊δn⌋}`
for large n, `P(E) ≤ 2^{5δn} ε^{−1} / min|𝒮| ≤ [2^6 p_*^{−(2R+1)^d} (2R+1)δ/δ_3]^{⌊δn⌋} ≤ e^{−⌊δn⌋}` once
`δ ≤ δ_3 p_*^{(2R+1)^d} / (2^6 e (2R+1))`. Finally, for `δ ≤ δ_3`,
`P(|Π| ≤ 2^{δn}) ≤ P(E) + e^{−δ_3 n}`. ∎

Union-bound fact used below: if each site of `B_x` is "marked" independently with probability `≤ q`, then
`P(some path 0→x has ≥ θn marked sites) ≤ d^n 2^{n+1} q^{θn} ≤ 2e^{−n}` whenever `q ≤ q_0(θ) := (2ed)^{−1/θ}`. The same bound
holds for "≥ θn turns `y` with `y^*` marked", because for a fixed path the partners of distinct turns are distinct sites
(distinct levels).

### 2.3 Case I: the top of the support is not an atom **[proved]**

(`s_+ := sup supp = +∞`, or `s_+ < ∞` is not an atom.) This case is *simpler* than DKNPS: the "supercritical percolation" regime
(U3) cannot occur, and Lemmas 3.1–3.3 are replaced by union bounds.

**Lemma 2.4.** Under (H_A) and Case I, for every `β>0` there are atoms `a<b`, a real `a'<b`, `R`, and `c>0` such that, for
`x ∈ C_β`, `n` large, `P(∃π ∈ Π^{(x)} with fewer than κn/4 good turns) ≤ e^{−cn}` (`κ = κ(β)` from Cor 2.3').

*Proof.* Let `θ := κ/12`, `q_0 := q_0(θ)`. Choose: an atom `b` with `P(ω ≥ b) ≤ q_0/2` (if `s_+ = ∞` take atoms `b → ∞`; if
`s_+<∞` is not an atom there are atoms `b_m ↑ s_+` and `P(ω ≥ b_m) ↓ P(ω = s_+) = 0`); `γ>0` with `P(b−γ ≤ ω < b) ≤ q_0/2`
(continuity of measure); `a' < b` with `P(ω < a') ≤ q_0`; any atom `a < b` (exists since `P(ω<b) > 0` and the law is atomic);
`D := b−a'`, `L := ⌊D/γ⌋+1` (so `Lγ > D`), `R := max(2L, 2)`. Call a site *high* if `ω ≥ b−γ`, *low* otherwise.
Let `H_1` = {every path 0→x has ≤ θn high sites}, `H_2` = {every path 0→x has ≤ θn turns `y` with `ω_{y^*} < a'`}; by the
union-bound fact, `P(H_1^c), P(H_2^c) ≤ 2e^{−n}`. On `H_1 ∩ H_2 ∩ {every π ∈ Π has ≥ κn turns}`, take `π ∈ Π^{(x)}`. Its non-good
turns are of the following kinds: (i) `k < R` or `k > n−R`: ≤ 2R; (ii) `ω_y > b` (then `y` is high): ≤ θn; (iii)
`ω_{y^*} < a'`: ≤ θn; (iv) the window `{k−R+1,…,k−1}` contains `< L` low sites (if it contains `≥ L` low sites its deficit is
`≥ Lγ > D`). For (iv): taking every R-th such `k` gives `≥ |K_iv|/R` indices whose windows are pairwise disjoint, each with
`≥ (R−1)−(L−1) ≥ R/2` high sites; hence `θn ≥ |K_iv|/2`, i.e. `|K_iv| ≤ 2θn`; (v) the same for `{k+1,…,k+R−1}`: ≤ 2θn.
So π has `≥ κn − 6θn − 2R ≥ κn/4` good turns for large n. Cor 2.3' finishes. ∎

**Thm 2 in Case I.** Lemma 2.4 gives the hypothesis of Prop 2.3 with `δ_3 = min(κ/4, c)/2`. **[proved]**

### 2.4 Case II: the top of the support is an atom **[proved]**

By affine invariance, `max supp = 1`, `p_1 := p(1) ∈ (0,1)` (non-degeneracy). Fix any atom `a < 1`; here `b := 1`.
`η(γ) := P(1−γ < ω < 1) → 0` as `γ ↓ 0`.

**Lemma 2.5 (DKNPS L3.1 adapted).** For every `β>0` there is `δ_1>0` with
`P(W^{(x)}_max = n+1 and |Π^{(x)}| ≤ 2^{δ_1 n}) ≤ e^{−δ_1 n}` for `x ∈ C_β`, `n` large.

*Proof.* (F2) with `E := {W_max = n+1} ∩ {|Π| ≤ 2^{δn}} ∩ {all π ∈ Π have ≥ κn turns}`, `E'` = everything,
`𝒮(ω) := {(π,S): π ∈ Π(ω), S ⊂ turn_π, |S| = ⌊δn⌋, pairwise index distance ≥ 2}`, and `T`: `Set_1` on `y^*`, `Lower_a` on
`Sh(y) := {z ∈ B_x \ π : ‖z − y^*‖ = 1}` (at most `2d−2` sites), for `y ∈ S`. No conflict: `Sh(y)` lies on levels `‖y‖ ± 1`,
where `S` has no element. Cost `ε = min(p_1,p(a))^{(2d−1)⌊δn⌋}` by (F4).
*Locality.* π is untouched, `W'_π = n+1` = the largest possible value, so `π ∈ Π(ω')` and `Π(ω')` = paths all of whose sites
have `ω' = 1`. Bifurcations: for a turn `z ∉ S`, `ω'_z = 1`; if `ω'_{z^*} = 1` then `z^* ∉ Sh(·)` (there `ω' ≤ a`) and `z^* ∉ S^*`
(levels), so `ω_{z^*} = 1 = ω_z`. Item 2: for `π' ∈ Π(ω')` and an excursion `E` with complement segment `P`, `W_E ≤ W_P`
(substitution in π). If `W_E < W_P`, some `u ∈ E` has `ω_u < 1 = ω'_u`, so `u = y^*`, `y ∈ S`; the two neighbours of `u` on `π'`
have `ω' = 1`, so they are not in `Sh(y)`; being neighbours of `y^*` inside `B_x`, they lie on π, hence equal `z_0, z_1`; so
`E = {y^*}`.
*Count.* `|𝒮(ω)| ≥ (κ/(2δ))^{⌊δn⌋}`, `|𝒯(ω')| ≤ 2^{5δn}` (F3), so `P(E) ≤ e^{−⌊δn⌋}` for `δ` small, and
`P(W_max = n+1, |Π| ≤ 2^{δn}) ≤ P(E) + e^{−κn}`. ∎

**Lemma 2.6 (DKNPS L3.2 adapted, no gap needed).** There is `δ_2 > 0` such that for all `x ∈ Z_+^d`, `n` large,
`P(W^{(x)}_max > (1−δ_2)n and |Π^{(x)}| ≤ 2^{δ_2 n}) ≤ e^{−δ_2 n}`.

*Proof.* Constants, in this order: `β_0 ∈ (0,1/4)` and `θ_0 ∈ (0,1/8)` with
`Λ_1 := β_0 log(d−1) + h(β_0) + h(2θ_0) + (1−2θ_0) log p_1 < 0`; `δ_1 := δ_1(β_0)` (Lemma 2.5); `θ ≤ θ_0` with
`h(2θ) + 2θ log(1/p_1) ≤ δ_1/4`; `γ` with `η(γ) ≤ q_0(θ)`; `δ_2 ≤ min(θγ/2, δ_1/8, −Λ_1/4)`.
Let `H_θ` = {every path 0→x has ≤ θn sites with `ω ∈ (1−γ,1)`}; `P(H_θ^c) ≤ 2e^{−n}`. If `W_π > (1−δ_2)n` then
`Σ_{z∈π}(1−ω_z) < 1 + δ_2 n`, so fewer than `(1+δ_2 n)/γ ≤ θn` sites of π have `ω ≤ 1−γ`; on `H_θ`, fewer than `2θn` sites of π
have `ω < 1`.
(i) `x ∉ C_{β_0}`: there are at most `e^{n h(β_0)} (d−1)^{β_0 n}` paths 0→x, and each must have `≥ n+1−2θn` sites equal to 1:
`P ≤ 2e^{−n} + e^{nΛ_1 + o(n)}`.
(ii) `x ∈ C_{β_0}`: (F2) with `E := {W_max > (1−δ_2)n} ∩ {|Π| ≤ 2^{δ_2 n}} ∩ H_θ`, `E' := {W_max = n+1} ∩ {|Π| ≤ 2^{δ_1 n}}`,
`𝒮(ω) := {(π, S_π) : π ∈ Π(ω)}`, `S_π := {z ∈ π: ω_z < 1}` (`|S_π| < 2θn`), `T := Set_1` on `S_π`. For any path `π''`,
`W'_{π''} = W_{π''} + Σ_{z ∈ π''∩S_π}(1−ω_z) ≤ W'_π`, with equality iff `π'' ∈ Π(ω)` and `π'' ⊃ S_π`; so `Π(ω') ⊂ Π(ω)`,
`W'_max = n+1`, `ω' ∈ E'`. (F4): `ε = p_1^{2θn}`. `|𝒯(ω')| ≤ |Π(ω')| · #{S ⊂ π: |S| < 2θn} ≤ 2^{δ_2 n} e^{(n+1)h(2θ)}`.
`P(E') ≤ e^{−δ_1 n}`. Hence `P(E) ≤ e^{n(δ_2 log 2 + h(2θ) + 2θ log(1/p_1) − δ_1) + O(1)} ≤ e^{−δ_1 n/2}`, and the event of the
lemma has probability `≤ P(E) + 2e^{−n}`. ∎

**Lemma 2.6' (endpoint excluded).** For `y ∈ Z_+^d`, `r = ‖y‖` large, with `W^−(y) := W^{(y)}_max − ω_y`:
`P(W^−(y) > (1−δ_2)r and |Π^{(y)}| ≤ 2^{δ_2 r}) ≤ p_1^{−1} e^{−δ_2 r}`.
*Proof.* `(W^−(y), Π^{(y)})` is a function of `(ω_z)_{z ∈ B_y\{y}}`, independent of `ω_y`; condition on `ω_y = 1` and apply
Lemma 2.6. ∎

**Lemma 2.7 (DKNPS L3.3 adapted).** For every `β>0` there are `a'<1`, `R`, `δ_3>0` with
`P(|Π^{(x)}| ≤ 2^{δ_3 n} and ∃π ∈ Π^{(x)} with fewer than δ_3 n (a',1,R)-good turns) ≤ e^{−δ_3 n}` for `x ∈ C_β`, n large.

*Proof.* `κ = κ(β)`; `θ_2 := κ/16`; `a' < 1` with `P(ω < a') ≤ q_0(θ_2)` and `H_2` as in Lemma 2.4; `D := 1−a'`; `r` large
(`δ_2 r > D`, `p_1^{−1}e^{−δ_2 r} < 1`, `2(r+1)^{d−1}(p_1^{−1}e^{−δ_2 r})^{κ/4} < e^{−1}`); `R := 2r+1`; `m := ⌊n/r⌋`;
`δ ≤ δ_2κ/16`. For a chain `0 = x_0, x_1, …, x_m` with `‖x_j − x_{j−1}‖ = r` let
`A_j := {W^−(x_{j−1}→x_j) ≥ r−D and N(x_{j−1},x_j) < 2^{δ_2 r}}` (`N` = number of maximal paths `x_{j−1}→x_j`). `A_j` depends only
on the weights at levels `[(j−1)r, jr−1]`, and `r − D > (1−δ_2)r`, so `P(A_j) ≤ p_1^{−1}e^{−δ_2 r}` (Lemma 2.6', translation
invariance). Let `E_slab` := {some chain and some `J ⊂ [m]`, `|J| > κm/4`, with `A_j` for all `j ∈ J`}. By independence across
slabs and the union bound, `P(E_slab) ≤ (r+1)^{(d−1)m} 2^m (p_1^{−1}e^{−δ_2 r})^{κm/4} ≤ e^{−m}`.
On `E_slab^c ∩ {|Π| ≤ 2^{δn}} ∩ H_2 ∩ {all π ∈ Π have ≥ κn turns}` take `π ∈ Π^{(x)}`, `x_j := π_{jr}`. Slab `j` is of type
(α) if `A_j` holds (≤ κm/4 slabs), (β) if `N(x_{j−1},x_j) ≥ 2^{δ_2 r}` (≤ `δn/(δ_2 r)` slabs, since `|Π| ≥ Π_j N(x_{j−1},x_j)`),
(γ) otherwise; then (π being maximal on each segment) `Σ_{i=(j−1)r}^{jr−1}(1−ω_{π_i}) > D`. A turn `y = π_k` at a level of slab
`j ∈ [4, m−3]` whose neighbouring slabs `j±1` are of type (γ) and with `ω_{y^*} ≥ a'` is `(a',1,R)`-good: (g1) is automatic, the
window `{k−2r,…,k−1}` contains the levels of slab `j−1` and `{k+1,…,k+2r}` those of slab `j+1`, all deficit terms are `≥ 0`,
and `R ≤ k ≤ n−R`. Non-good turns: `≤ 8r` near the ends, `≤ 2r(κm/4 + δn/(δ_2 r)) ≤ κn/2 + 2δn/δ_2` next to (α)/(β) slabs,
`≤ θ_2 n` with `ω_{y^*} < a'`. So π has `≥ κn/4` good turns for large n. Collect the exceptional probabilities and take
`δ_3 := min(δ, κ/4, 1/(2r))/2`. ∎

**Thm 2 in Case II.** Lemma 2.7 and Prop 2.3 (with `b = 1`). **[proved]**

### 2.5 Thm 1 from Thm 2 (as in DKNPS §2.2) **[proved]**

Choose `x_n ∈ C_{1/3}` with `‖x_n‖ = n−1`; `W^{(n)}_max ≥ W^{(x_n)}_max`, so Prop 2.1' gives `μ > m_1`, `c` with
`P(W^{(n)}_max < μ(n−1)) ≤ e^{−c(n−1)}`. Let `κ = κ(μ)` from Prop 2.2' and `β_* := κ/3`: every path to `x ∉ C_{β_*}` has at most
`2β_*(n−1)+1 < κ(n−1)` turns, so `P(W^{(x)}_max ≥ μ(n−1)) ≤ e^{−κ(n−1)}` for such x. Let `δ_*` be given by Thm 2 for `β_*`.
If `|Π^{(n)}| ≤ 2^{δ_*(n−1)}` and `W^{(n)}_max ≥ μ(n−1)`, some `x` at level `n−1` with `W^{(x)}_max = W^{(n)}_max` either lies
outside `C_{β_*}` or satisfies `|Π^{(x)}| ≤ |Π^{(n)}| ≤ 2^{δ_*‖x‖}`. Summing over the `≤ n^{d−1}` sites of level `n−1`:
`P(|Π^{(n)}| ≤ 2^{δ_*(n−1)}) ≤ e^{−c(n−1)} + n^{d−1}(e^{−κ(n−1)} + e^{−δ_*(n−1)})`, which gives Thm 1 with any
`δ < min(c,κ,δ_*)/2`. ∎

**Remark on the moment hypothesis.** In this proof the lower exponential moment is used only in Prop 2.1' (hence in Cor 2.3' and
§2.5); the upper one only in Prop 2.2'. The purely atomic hypothesis is used through (F2) and the positive masses `p(a), p(b), p_1`.

## 3. Claim (B) — **[proved]**

Hypothesis (H_B): `E e^{tω_0^+} = ∞` for every `t > 0`. Equivalently `liminf_{s→∞} (−log F̄(s))/s = 0` (if the liminf is
`2c > 0`, `F̄(s) ≤ e^{−cs}` for large s and `E e^{tω^+} < ∞` for `t < c`; if it is 0, then for each `t` there are arbitrarily large
`s` with `F̄(s) ≥ e^{−ts/2}`, so `E e^{tω^+} ≥ e^{ts/2} → ∞`). Nothing is assumed about the lower tail, about atoms, or about
non-degeneracy beyond (H_B) itself.

**Theorem B.** Under (H_B): (B1) for every `ε>0`, `P(|Π^{(n)}| = 1) > e^{−εn}` for infinitely many `n`; (B2) for every
`β ∈ (0, 1−1/d)` and every `ε>0`, `P(|Π^{(x)}| = 1) > e^{−ε‖x‖}` for `x ∈ C_β` with `‖x‖` arbitrarily large. Hence neither DKNPS
statement holds for any `δ>0` (for Thm 2: it fails for every such β).

### 3.1 The defeating event and its probability

Let `Z_n := max{Σ_{z∈π} ω_z^+ : π a path of length n from 0}` (last-passage value of the positive parts; `Z_n ≤ n · max_{Δ_n} ω^+`,
`Δ_n := {z ∈ Z_+^d : ‖z‖ ≤ n−1}`, `|Δ_n| ≤ n^d`).

*Point-to-anywhere.* `γ := (0, e_1, …, (n−1)e_1)`, `v_n := (n−1)e_1`. Every path of length n ends at level `n−1`, and the only one
ending at `v_n` is γ. Let `Z_n^∘ := max_π Σ_{z∈π\γ} ω_z^+` (a function of the weights off γ, `Z_n^∘ ≤ Z_n`). For `K>0`, `y ≥ 4Kn`:

`G_n(y,K) := {ω_{v_n} > y} ∩ {|ω_{ke_1}| < K for 0 ≤ k ≤ n−2} ∩ {Z_n^∘ < y/2}`.

On `G_n`, for every path `π ≠ γ` of length n (so `v_n ∉ π`):
`W_γ − W_π = ω_{v_n} + Σ_{(γ\{v_n})\π} ω − Σ_{π\γ} ω > y − (n−1)K − y/2 > 0`. So `|Π^{(n)}| = 1`. The three events involve disjoint
sets of sites, hence

(1) `P(|Π^{(n)}| = 1) ≥ F̄(y) · P(|ω_0| < K)^{n} · P(Z_n < y/2)`  for all `y ≥ 4Kn`.

*Point-to-point.* For `x ∈ C_β` with `‖x‖ = n−1` let `γ_x` be the staircase (`x_1` steps `e_1`, then `x_2` steps `e_2`, …) and
`C_x` its set of turns: `1 ≤ |C_x| ≤ d−1` (`x ∈ C_β`, `β > 0`, has two non-zero coordinates). Between consecutive points of
`{0} ∪ C_x ∪ {x}` the displacement is a multiple of one unit vector, so γ_x is the only path 0→x through all of `C_x`. With
`Z_x^∘ := max_{π:0→x} Σ_{π\γ_x} ω^+ ≤ Z_n` and
`G_x(y,K) := {ω_c > y ∀c ∈ C_x} ∩ {|ω_z| < K ∀z ∈ γ_x \ C_x} ∩ {Z_x^∘ < y/2}`, for `π ≠ γ_x` one has `C_x \ π ≠ ∅` and
`W_{γ_x} − W_π ≥ Σ_{C_x\π} ω_c − nK − Z_x^∘ > y − nK − y/2 ≥ 0` (`y ≥ 2nK`). Hence

(2) `P(|Π^{(x)}| = 1) ≥ F̄(y)^{d−1} · P(|ω_0| < K)^{n} · P(Z_n < y/2)`  for all `y ≥ 4Kn`.

In words: one huge weight at the far end of a straight line (point-to-anywhere), or `d−1` huge weights at the corners of a
staircase (point-to-point), each of size of order `n` when the last-passage value is linear. Its cost is
`F̄(Cn)^{d−1} e^{−εn/2}`, which beats `e^{−εn}` along the scales where `F̄(s) ≥ e^{−ε s/(2(d−1)C)}`, and (H_B) supplies such scales
for every ε. The two lemmas below make this rigorous without knowing in advance that `Z_n` is linear (it need not be: for very
heavy tails `Z_n/n → ∞`, and then the same event works with a larger `y`).

### 3.2 Two lemmas on `ξ := ω^+ ≥ 0`

Write `F̄(s) = P(ξ > s)` (`= P(ω > s)` for `s ≥ 0`), `Q(u) := inf{q ≥ 0 : F̄(q) ≤ u}` (finite for `u>0`, `F̄(Q(u)) ≤ u`, Q
non-increasing).

**Lemma B.1 (bootstrap).** Suppose there are `C_1, δ_1, K > 0` and `n_0` with

(CH) `F̄(y) · P(Z_n < y/2) ≤ C_1 e^{−δ_1 n}` for all `n ≥ n_0`, `y ≥ 4Kn`.

Then `F̄(s) ≤ exp(−s^{1/2})` for all large s.

*Proof.* `P(max_{Δ_n} ξ ≤ q) ≥ 1 − n^d F̄(q) ≥ 1/2` for `q := Q(1/(2n^d))`, so `P(Z_n < y/2) ≥ 1/2` for
`y := 2nq + 4Kn + 1`. Put `g(n) := Q(1/(2n^d)) + 2K + 1` (non-decreasing); then `y ≤ 2n g(n)` and (CH) gives

(**) `F̄(2n g(n)) ≤ 2C_1 e^{−δ_1 n}`  for `n ≥ n_0`.

For `m ≥ 2` let `ν(m) := ⌈δ_1^{−1} log(4C_1 m^d)⌉`. If `ν(m) ≥ n_0`, (**) at `n = ν(m)` gives
`F̄(2ν(m)g(ν(m))) ≤ 1/(2m^d)`, so `Q(1/(2m^d)) ≤ 2ν(m)g(ν(m))` and `g(m) ≤ 3ν(m) g(ν(m))`. Fix `m_*` such that
`n_0 ≤ ν(m) ≤ √m` and `ν(m) ≤ C_2 log m` for `m ≥ m_*`. Iterating `m → ν(m)` from `m` until the argument drops below `m_*`
takes `J ≤ log_2 log m + 1` steps (the argument is at most `m^{2^{−i}}` after i steps), so
`g(m) ≤ g(m_*) (3C_2 log m)^{log_2 log m + 1} = exp(O((log log m)^2)) = m^{o(1)}`. Given large `s`, let `n` be the largest integer
`≥ n_0` with `2n g(n) ≤ s`; since `2(n+1)g(n+1) = (n+1)^{1+o(1)} > s`, `n ≥ s^{2/3}` for large s, and by (**)
`F̄(s) ≤ F̄(2ng(n)) ≤ 2C_1 e^{−δ_1 s^{2/3}} ≤ e^{−s^{1/2}}`. ∎

**Lemma B.2 (linear growth by chain counting).** If `F̄(s) ≤ e^{−s^{1/2}}` for `s ≥ s_0`, there is `C_0 < ∞` with
`P(Z_n ≤ C_0 n) ≥ 1/2` for all large n.

*Proof.* `ξ ≤ 1 + Σ_{k≥0} 2^{k+1} 1{ξ > 2^k}`, so for every path, `Σ_π ξ ≤ n + Σ_k 2^{k+1} N_k(π)`,
`N_k(π) := #{z ∈ π : ξ_z > 2^k}`; put `p_k := F̄(2^k)`. If `max_π N_k(π) ≥ m`, there is a chain `z_1 < … < z_m` in `Δ_n` of sites
with `ξ > 2^k`; chains are encoded by increments `(a_1,…,a_m) ∈ (Z_+^d)^m` with `Σ‖a_i‖ ≤ n−1`, at most
`C(n−1+md, md) ≤ (e(n/(md)+1))^{md}` of them, so `P(max_π N_k ≥ m) ≤ C(n−1+md,md) p_k^m`. For `m ≥ θn` with `θ ≤ 1/d` this is
`≤ [(2e/(θd))^d p_k]^m ≤ 2^{−m}` as soon as `θ ≥ (2e/d)(2p_k)^{1/d}`.
Let `k_0 := min{k : p_k ≤ (2e)^{−d}/2}`, `k_1 := min{k : n^d p_k ≤ 1/4}` (so `2^{k_1} = O((log n)^2)` by the tail bound), and for
`k_0 ≤ k < k_1`: `θ_k := max{(2e/d)(2p_k)^{1/d}, 2^{−k}(k+1)^{−2}/d} ≤ 1/d`, `m_k := ⌈θ_k n⌉`. On
`A := {max_{Δ_n} ξ ≤ 2^{k_1}} ∩ ⋂_{k_0≤k<k_1} {max_π N_k < m_k}` (where `N_k ≡ 0` for `k ≥ k_1`):
`Z_n ≤ n(1 + 2^{k_0+1}) + 2n Σ_k 2^k θ_k + 2^{k_1+1}`, and `Σ_k 2^k θ_k ≤ (2e/d)2^{1/d} Σ_k 2^k p_k^{1/d} + Σ_k (k+1)^{−2} < ∞`
because `p_k ≤ exp(−2^{k/2})` for large k. Moreover `P(A^c) ≤ 1/4 + Σ_{k<k_1} 2^{−n 2^{−k}(k+1)^{−2}/d} ≤ 1/2` for large n, since
`2^k ≤ 2^{k_1} = O((log n)^2)` and there are `O(log log n)` terms. ∎

(Lemma B.2 is a special case of the known linear growth of greedy lattice animals/paths under `∫_0^∞ F̄(s)^{1/d} ds < ∞`; the
self-contained proof above avoids relying on the exact hypotheses of those results.)

### 3.3 Proof of Theorem B

(B1) Suppose `P(|Π^{(n)}| = 1) ≤ e^{−ε_0 n}` for all `n ≥ n_0`. Choose `K` with `P(|ω_0| < K) ≥ e^{−ε_0/2}`. By (1), (CH) holds
with `C_1 = 1`, `δ_1 = ε_0/2`. Lemmas B.1 and B.2 give `P(Z_n ≤ C_0 n) ≥ 1/2` for large n; then (CH) with
`y = (2C_0+4K)n + 1` gives `F̄((2C_0+4K)n+1) ≤ 2e^{−δ_1 n}` for all large n, i.e. `F̄(s) ≤ C e^{−cs}` with
`c = δ_1/(2C_0+4K+1)`, so `E e^{tω^+} < ∞` for `t < c`, contradicting (H_B).

(B2) Fix `β < 1−1/d`; for large n the most balanced `x_n` with `‖x_n‖ = n−1` (coordinates `⌊(n−1)/d⌋` or `⌈(n−1)/d⌉`) lies in
`C_β`. Suppose `P(|Π^{(x)}| = 1) ≤ e^{−ε_0‖x‖}` for `x ∈ C_β`, `‖x‖ ≥ r_0`. With K as above, (2) gives
`F̄(y)^{d−1} P(Z_n < y/2) ≤ e^{ε_0} e^{−ε_0 n/2}` for `y ≥ 4Kn`; since `P(Z_n<y/2) ≤ P(Z_n<y/2)^{1/(d−1)}`,
`F̄(y) P(Z_n < y/2) ≤ e^{ε_0/(d−1)} e^{−ε_0 n/(2(d−1))}`, which is (CH). Conclude as in (B1). ∎

*Size of the effect.* The proof gives more than failure of the exponential rate: `|Π| = 1` (not merely `≤ 2^{δn}`) with
probability `> e^{−εn}` infinitely often, for every ε. It does not give this for all large n, and it should not be expected to:
(H_B) only controls `F̄` along a sequence of scales (e.g. `F̄(s) = e^{−s^2}` except on sparse plateaus `[s_k, s_k^3]` where it equals
`e^{−s_k^2}` satisfies (H_B)).

**Not covered by either claim:** laws with `E e^{tω^+} < ∞` for some t but `E e^{tω^−} = ∞` for all t, and laws with a
continuous component and light upper tail.

## 4. Tags (Phase 1)

| item | tag |
|---|---|
| (F1)–(F4), §1 list of uses of finiteness | [proved] |
| Prop 2.1', 2.2', Cor 2.3' (exponential moments replace boundedness) | [proved] |
| Prop 2.2 (locality of the general box transformation), Prop 2.3 | [proved]; brute-force check [numerical] |
| Case I (top of support not an atom): Lemma 2.4, Thm 2 | [proved] |
| Case II (top atom): Lemmas 2.5, 2.6, 2.6', 2.7, Thm 2 | [proved] |
| Thm 1 from Thm 2 under (H_A) | [proved] |
| **Claim (A)** | **[proved]** |
| (1), (2), Lemma B.1, Lemma B.2, Theorem B | [proved] |
| **Claim (B)** | **[proved]** |

*End of Phase 1 (saved before opening any other file of `targets/lpp-weights/`).*

---------------------------------------------------------------------------------------------------------------------------

# PHASE 2 — comparison with `constructor_A.md` and `NOTE.md` (read only after Phase 1 was saved)

## P2.0 Versions of the claims

* (A): the task statement, NOTE "Statement A" and constructor A's "Theorem A" coincide.
* (B): the task statement has **no integrability hypothesis**. NOTE "Statement B" and constructor A's "Proposition B" assume in
  addition `E|ω_0| < ∞`. See discrepancy D1 below.

## P2.1 Label correspondence

Phase 1 cites DKNPS by section-style labels that I inferred from the TeX; the compiled paper numbers results consecutively
(the NOTE's numbering is the right one). No mathematical consequence.

| DKNPS (compiled) | name used in my Phase 1 | constructor A | my own counterpart |
|---|---|---|---|
| Prop 3, Prop 4, Cor 5 | "Prop 2.1", "Prop 2.2", "Cor 2.3" | Prop 3', 4', Cor 5' | Prop 2.1', 2.2', Cor 2.3' |
| Lemma 6 (multi-valued maps) | "Lemma 2.4" | Lemma 6 | (F2), (F4) |
| Def 7, Lemma 8 | "Def. 2.6", "Lemma 2.5" | Def 7, Lemma 8 | (F3) |
| Claim 2 (final surgery) | "Claim 2" | L3, Claim L3.1 | Prop 2.2 (locality), Prop 2.3 |
| Lemma 9 | "Lemma 3.1" | Lemma 9' | Lemma 2.5 |
| Lemma 10 | "Lemma 3.2" | Lemma 10' (endpoint excluded) | Lemma 2.6 + 2.6' |
| Def 11, Lemma 12 | "Lemma 3.3" | Lemma 12' | Lemma 2.7 |
| — | — | L4 (Case T1) | Lemma 2.4 |
| — | — | L1, L1' (chain bound) | union-bound fact (§2.3), Lemma B.2 |
| — | — | Prop B | Theorem B, Lemma B.1 |

## P2.2 Claim (A): line-by-line

1. *Uses of finiteness.* NOTE §4 lists normalisation, gap, bounded large deviations, `|ω_y − ω_{y^*}| ≤ 1`. These are my
   (U1)–(U5). My (U6) (the slab bound needs `ω_{x_j} ≥ 0`) is handled in constructor A by the endpoint-excluded quantity `W̃`
   (Lemma 10', Lemma 12', checklist item 4). **Agree.**
2. *Many turns.* Same Chernoff route under two-sided exponential moments. Constructor A's alternating path in Prop 3' is a simpler
   construction than mine. Both note that the lower exponential moment enters only here (NOTE sub-question C). **Agree.**
3. *Final surgery.* Same operations: `y, y^* ↦ b`; path sites near `y` ↦ `max(ω,b)`; other nearby sites ↦ `min(ω,a)`. Differences
   are cosmetic. Their neighbourhood is the ℓ¹-ball of radius `R+2` with separation `2R+5`; mine is the box `D(y)` with separation
   `2R+1`. Their (g2) reads `ω_y − ω_{y^*} ≤ D_0`; mine reads `ω_{y^*} ≥ a'`. Their windows have R sites; mine have R−1.
   Both versions avoid the off-by-one (U7) in DKNPS Claim 2, theirs through (G-b) (a detour from `π_{k−j}` to `y^*` stays within
   distance `j+1` of y), mine through (B3). The case analysis is the same: detour starting inside or outside the window, then two
   consecutive partners in one excursion. I re-checked (G-a), (G-b), the bifurcation part of item 1, the cost (`ε = p_min^{(2R+5)^d k_n}`,
   since the ℓ¹-ball lies in the cube of side `2R+5`) and the choice of `δ_4`. **Agree; no gap found.**
4. *Case T1 (top not an atom).* Same idea: above a suitable level, sites are sparse along every path, so the "saturated" DKNPS
   regime disappears. Their version uses two atoms `a < b` close to `s*`, with "high" meaning `ω > a` and `D_0 = a + K`; mine uses
   one atom `b` and a window of width γ below it. Their count of bad windows by double counting (`≤ R|A|/m`) is equivalent to my
   disjoint-window selection. Their `G_3` (chain bound plus parity) is equivalent to my union bound over paths. The argument for
   `s* > −K` is correct. **Agree.**
5. *Case T2 (top atom).* Lemma 9': they lower only the shield sites of weight 1 to `a` (cost ratio `p_a/(p_a+p_1)`), while I apply
   `min(ω,a)` to all shield sites; both are valid. Lemma 10': they prove the endpoint-excluded version directly, and part (i) uses
   `ρ_0 = P(ω > 1−η_0) < 1`; I prove the full version and condition on `ω_y = 1`. The near-top atoms are controlled in the same way
   (their `H_η` is my `H_θ`), and I re-checked their exponents. Lemma 12' has the same slab structure (their `R = 2r` with closed
   windows corresponds to my `R = 2r+1` with open windows), and the counts `≤ 5κm/16` saturated slabs and `≥ κn/4 − 7r − 6` good
   turns are correct. **Agree.**
6. *Thm 1 from Thm 2.* Identical. **Agree.**
7. *Order of constants* (Case T1: `κ → ε → K → a_0, a → b → D_0 → m → R → δ_4`; Case T2: `β_* → δ_1 → s_0 → s_1 → η → δ → δ_2`,
   then `κ → ε → K → r → δ_3`): no circularity, and nothing depends on n. **Agree.**

Discrepancies for (A): none of substance.

## P2.3 Claim (B): line-by-line

1. *Event.* Identical: one large weight at the endpoint `(n−1)e_1` of the straight path, or `d−1` large weights at the corners
   of the staircase, with uniqueness because only that path contains all the corners. **Agree.**
2. *Control of the competitors.* Constructor A takes `A := max Σ_{π\C} ω^+ + Σ_{L\C} ω^−` and applies Markov's inequality, with
   `E A ≤ C_1(n+1)` when `I := ∫_0^∞ F̄(s)^{1/d} ds < ∞` (by L1') and `E A ≤ C_2(n+1)^d` otherwise. When `I = ∞`, the tail satisfies
   `F̄(s) ≥ e^{−c s^{1/d}}` for arbitrarily large s, which matches the scale `(n+1)^d`. I re-checked L1(a), L1(b), L1' and both
   cases; they are correct under their hypothesis. My proof instead conditions on `|ω| < K` along the line and replaces Markov by
   a contradiction argument with a bootstrap (Lemma B.1) and linear growth from chain counting (Lemma B.2).
3. **D1 (hypothesis).** Constructor A's proof uses `E|ω_0| < ∞` in both cases: `E ω^−` for the line term, and `E ω^+ < ∞` for the
   crude bound when `I = ∞`. It does not extend verbatim to `E|ω_0| = ∞`: Markov is unavailable, and a quantile replacement gives
   the competitor scale `n^d q_N`, which need not match the tail when the tail is irregular. Phase 1 (Theorem B) proves the claim
   **as posed, with no integrability assumption**; when `E ω^+ = ∞` the contradiction already appears in Lemma B.1. So NOTE
   Statement B and Proposition B are correct, but their hypothesis `E|ω_0| < ∞` is superfluous. Their split at `I < ∞` versus
   `I = ∞` is shorter than my bootstrap whenever `E|ω_0| < ∞`.
4. NOTE §5 ("polynomial moments with the rate `e^{−δn}`: false") and remark (1) after Prop B (the theorem forces
   `P(ω_0 > Cn) ≤ e^{−δ'n}`) match Theorem B and the contrapositive form of its proof. **Agree.**

## P2.4 Verdicts (level 1)

* **(A): VALID.** The independent reconstruction succeeded (Phase 1 §2) and agrees with constructor_A.md §3–§7 and NOTE §4:
  same case split by the top of the support, same monotone surgery, same replacements of the gap and of bounded large
  deviations. No gap found.
* **(B): VALID.** The independent reconstruction succeeded (Phase 1 §3) and agrees with constructor_A.md §2 on the event and the
  conclusion (`|Π| = 1` with probability `> e^{−εn}` infinitely often). It also removes the hypothesis `E|ω_0| < ∞` that is
  present in NOTE Statement B and in Proposition B, which the claim as posed to me does not contain.

Issues for the coordinator:
1. Statement B can drop `E|ω_0| < ∞`, citing Phase 1 §3 (Lemmas B.1, B.2). Lemma B.1 has not been audited and should go to the
   hostile auditor before the ledger is updated.
2. DKNPS Claim 2 (U7): the ℓ¹-ball sentence is literally inaccurate (a detour site can lie at distance R+1). This is harmless in
   DKNPS and avoided by both reconstructions; it is worth one line in the NOTE.
3. Phase 1 uses inferred labels for DKNPS results; the table in P2.1 gives the correspondence.
