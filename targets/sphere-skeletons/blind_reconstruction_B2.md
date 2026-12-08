# Blind reconstruction B2 (level 2) — target sphere-skeletons, N = 3: lemmas L1–L4, claims K3, K4, K2

**Status line (2026-12-08, final).** Level 2 (statements of L1–L4 given, no proofs).
Read: `targets/ROLES.md`, `blind_statements_B2.md`, `blind_statements_B.md`, my own `blind_reconstruction_B.md` and
`code_blindB/`, `NOTE.md` §§1–3, `paper/sphere-skeletons/main.tex`. No forbidden file was opened (no constructor file, no
audit, no other blind file, no `AUDIT.md`, no `code_A/`, `code_B/`). Verdicts: **L1 VALID WITH FIXES, L2 VALID, L3 VALID WITH
FIXES, L4 VALID WITH FIXES, K3 VALID, K4 VALID, K2 VALID WITH FIXES (level-1 fix confirmed).** Code: `code_blindB2/`
(single-threaded, evidence only).

## Verdict table

| item | verdict | key point / fix |
|---|---|---|
| L1 (Tube Lemma) | VALID WITH FIXES | Proof: a loop `δ(s)∪{a}` would bound a disc inside the down-set containing an ascending separatrix of `s`, whose α-limit is a second critical point. **Fix:** the hypotheses must exclude critical points on the boundary of the down-set and require `s` in its interior; precise form in §2. |
| L2 | VALID (stronger: for **every** `c` in the open chamber) | New one-line **crossing lemma** (§1): on a mirror circle `C` the normal component of the flow is `−(3/2)(c·n)/(1−c·ξ)`, so the flow crosses `C` strictly, away from the side of `c`. Hence `cl(O2∪O3)` and `cl(O3∪O4∪O5)` are down-sets and L1 applies. For `M = 1` there is then no saddle connection: MS and figure-eight. |
| L3 | VALID WITH FIXES | **Fix (orientation):** in the level-1 chamber `K` (where `s2∈O2, s5∈O5, m′,s′∈O0`) the flow crosses `C_0` **outwards** and `T0 ⊂ {|w|≥1}`; the statement as written ("inwards", "T0 of the unit disc") is the one for the mirror chamber `Ch0 = τ_0(K)`, `τ_0(w)=1/w̄`. The trapping of `δ(s′)`, the table of types and the dumbbell exclusion are proved in §4. |
| L4 (Lemma P, steps 1–5) | VALID WITH FIXES | All five steps hold. **Fixes (minor):** work on `Ω_K = Ω∩K` (labels exist there; `Ω_K` is connected by level-1 K5(d)); step (2) needs only "arrival at a zero is open", while the hyperbolicity statement is the passage lemma used in step (3); the anchor of step (5) lies on the boundary of the chamber, so one uses openness of MS (Prop. 1.6). **Double connections `a→x→b` cannot occur** for any `c ∈ K`: `s2, s5` emit no connection (L2) and `s′` receives none. |
| K3 | VALID (stronger) | **No** Morse–Smale configuration of three points has the dumbbell skeleton; `M = 1` ⇒ figure-eight (every MS configuration); `𝒯₃ ⊆ {(1),(2),(3),(5),(6)}`. |
| K4 | VALID | `E` (the two-maxima parameters with a connection) is closed, locally a union of ≤ 2 analytic zero sets, has empty interior (open–closed argument on the connected `Ω_K` and the dipole anchor), hence is null. **Almost every configuration of three points is Morse–Smale; Conjecture P holds for N = 3** (so Cor. 3.2 is unconditional for N = 3). |
| K2 | VALID WITH FIXES (fix confirmed) | For `w ∈ {0,∞}`: `γ_0 = γ_∞` is the axis and `w` is a nondegenerate maximum (Hessian `−(3/4)Id`) for every `c` on it, so there is no fold point. For all other `w ∉ {1,ω,ω²}` the unique fold point (2.3) of level 1 stands. Nothing else to correct. |

---

## 0. Setting, conventions, dictionary

Paper numbering (main.tex): Def. 1.1 (flow), Def. 1.2 (skeleton), Thm 1.4 (structure), Prop. 1.5 (nondegeneracy a.e.),
Prop. 1.6 (realisation principle: MS is open, type locally constant), Thm 1.8 (small N), Thm 1.9 (families), Lemma 2.3 (arrival
at `A`, trapping discs), Lemma 2.4 (limits of gradient curves), (P1)–(P3) plane topology, Conj. 3.1 (= Conjecture P),
Cor. 3.2, Lemmas 4.2–4.4 (MS structure), Lemma 6.1 (symmetries), Conj. 9.1 (= Conjecture C). The proofs of Lemma 2.4(a),(b)
use only that critical points are isolated (true for every configuration of three points: at most five, level-1 (B1)); (c)
uses only nondegeneracy of the saddle.

**w-sphere and the potential in w-coordinates.** `W(w) = (2Re w, 2Im w, |w|²−1)/(|w|²+1)` identifies `Ĉ_w` with `S²`;
`ζ_k = ω^{k−1}`, `Z_k = W(ζ_k)` (on the equator `{ξ_3 = 0} = W(C_0)`). Parameters `c` lie in the open unit ball `B³` (Klein
model of `H³`); `φ_c` is a Möbius map with `φ_c(c) = o` (unique up to rotations) and `A_c = φ_c(Z)`. For a Möbius map,
chordal distances satisfy `|φ(ξ)−φ(η)| = |ξ−η|(φ^#(ξ)φ^#(η))^{1/2}` (`φ^#` = spherical derivative), and
`φ_c^#(ξ) = √(1−|c|²)/(1−c·ξ)` (level 1, §2.3: Poisson kernel `(1−|c_P|²)/|ξ−c_P|²` in Klein coordinates). Hence
```
U_{A_c}(φ_c(ξ)) = U_c(ξ) + const(c),     U_c(ξ) = Σ_{k=1}^{3} log|ξ − Z_k| − (3/2) log(1 − c·ξ).          (0.1)
```
(Upper half-space form, `c = (z_c,t)`: `U_c(w) = log|w³−1| − (3/2)log(t²+|w−z_c|²) + const`.) `φ_c` is conformal, so it maps
the gradient curves of `U_c` (round metric of the w-sphere) onto those of `U_{A_c}` with the same time orientation, and
critical points (with their type), separatrices, basins, skeletons and zero graphs correspond. Numerically
`U_{A_c}∘φ_c − U_c` is constant to `3·10^{−14}` (`check_crossing.py`). The field `X_c = −∇_S U_c` is real-analytic in
`(ξ, c)` on `(S²∖Z) × B³`.

**Symmetries.** `G` (order 12) acts on `S²` and `B³` by orthogonal maps preserving `Z`; for `g ∈ G`,
`U_{gc}(gξ) = U_c(ξ)` exactly (because `gc·gξ = c·ξ`), and `φ_{gc}∘g∘φ_c^{−1}` fixes `o`, so it is an isometry of the round
sphere mapping `A_c` onto `A_{gc}`: configurations in one `G`-orbit have the same critical structure and the same skeleton
type. The four reflections of `G` are in the **mirror planes** `Π_ℝ = {ξ_2 = 0}` (mirror circle `ℝ̂`), `Π_0 = {ξ_3 = 0}`
(`C_0`), `Π_60 = {ξ·n_60 = 0}`, `n_60 = (−√3/2, 1/2, 0)` (circle `e^{iπ/3}ℝ̂`) and `Π_120`, `n_120 = (−√3/2, −1/2, 0)`
(circle `e^{2iπ/3}ℝ̂`). Tiles `I_j = {|w|<1, jπ/3 < arg w < (j+1)π/3}`, `O_j` the same with `|w|>1`. **Chamber**
`K = {c ∈ B³ : c_2 > 0, (√3/2)c_1 − c_2/2 > 0, c_3 < 0}` (upper half-space: `0 < arg z_c < π/3`, `|c| < 1`).

**Level-1 K5 (used as proved there, in `K`).** For every `c ∈ K`: (a) no critical point on a mirror circle (reproved by
Lemma C below); (b) `I0` contains exactly one critical point `m0`, a nondegenerate maximum; `O2` exactly one, `s2`, and `O5`
exactly one, `s5`, both nondegenerate saddles; all other critical points (zero or two) lie in `O0`; the other eight tiles
contain none; (c) `Ω_K := Ω ∩ K` = `{c ∈ K: O0 contains a nondegenerate maximum}`; for `c ∈ Ω_K` the tile `O0` contains
exactly `m′` (maximum) and `s′` (saddle), and all five critical points are nondegenerate; for `c ∈ K∖Ω_K` either the critical
points are exactly `m0, s2, s5` (all nondegenerate) or `c ∈ F_0` (a degenerate critical point in `O0`; `F_0` is the image of
`O0` under the real-analytic fold map `c*`, a null set); (d) `Ω_K` is homeomorphic to an open 3-ball (connected, open).
On `Ω_K` the five critical points are real-analytic functions of `c` (implicit function theorem; uniqueness in the tiles).

**Dictionary with the given statements.** The phrases "the flow crosses `C_0` only inwards", "`T0` of the unit disc" (L3) and
"the vertical axis above the plane `Π_C`" (L4(5)) are correct for the mirror chamber `Ch0 := τ_0(K) = {c_2 > 0,
(√3/2)c_1 − c_2/2 > 0, c_3 > 0}`, `τ_0 = ` reflection in `Π_0` (`w ↦ 1/w̄`). `τ_0` fixes `C_0` pointwise and the zeros,
maps every ray from `0` to itself, swaps `I_j ↔ O_j`, and conjugates the flow of `c` to that of `τ_0 c`. Everything below is
proved in `K` (where K5 was proved) and transfers to `Ch0` by exchanging inside/outside of `C_0`; zero pairs are unchanged.

---

## 1. The crossing lemma and the down-sets

**Lemma C (crossing lemma).** Let `Π` be a mirror plane with unit normal `n`, `C = Π ∩ S²`, and `c ∈ B³ ∖ Π`. For every
`ξ ∈ C ∖ Z`,
```
⟨ −∇_S U_c(ξ), n ⟩ = −(3/2) (c·n)/(1 − c·ξ)  ≠ 0.
```
Hence `C` contains no critical point, and at every point of `C∖Z` the flow crosses `C` transversally from the open hemisphere
on the side of `c` (`(ξ·n)(c·n) > 0`) to the opposite one.

*Proof.* `V(ξ) = Σ log|ξ−Z_k|` satisfies `V∘ρ_Π = V` (the reflection `ρ_Π` permutes `Z`). At `ξ ∈ C`, `dρ_Π` fixes
`∇_S V(ξ)`; it is the reflection of `T_ξS²` in `T_ξC`, with `(−1)`-eigenvector `n` (`n ∈ T_ξS²` since `ξ·n = 0`). So
`⟨∇_S V(ξ), n⟩ = 0`. The Euclidean gradient of `−(3/2)log(1−c·ξ)` is `(3/2)c/(1−c·ξ)`; its tangential projection has
`n`-component `(3/2)(c·n)/(1−c·ξ)` because `n` is tangent. Finally `1 − c·ξ ≥ 1 − |c| > 0`. ∎

(For `C_0` in upper half-space coordinates this reads `∂_r U_c = (3/2)(|c|²−1)/(t²+|w−z_c|²)` on `|w| = 1`.)

**Directions for `c ∈ K`.** `c_2 > 0`, `c·n_60 = −((√3/2)c_1 − c_2/2) < 0`, `c·n_120 = −(√3/2)c_1 − c_2/2 < 0` (note
`c_1 > c_2/√3 > 0`), `c_3 < 0`. Hence, at non-zero points:

| mirror circle | the flow crosses it towards |
|---|---|
| `ℝ̂` | `Im w < 0` |
| `C_0` | `|w| > 1` (outwards) |
| `e^{iπ/3}ℝ̂` | the half-plane `π/3 < arg w < 4π/3` |
| `e^{2iπ/3}ℝ̂` | the half-plane `2π/3 < arg w < 5π/3` |

So across tile edges the flow goes `I_j → O_j` (all `j`), `O0 → O1 → O2 → O3 ← O4 ← O5 ← O0`, and
`I0 → I1 → I2 → I3 ← I4 ← I5 ← I0`. At the vertices that are not zeros, `X_c ≠ 0` is transversal to every mirror circle
through the vertex, so it points into one open sector: into `I3` at `0`, into `O3` at `∞` and at `−1`, into `O1` at
`e^{iπ/3}`, into `O4` at `e^{5iπ/3}`. (`I0` is a "source tile", `O3` a "sink tile".)

**Lemma FI (down-sets).** For `c ∈ K` each of the closed discs
```
R_2 := cl(O2 ∪ O3),     R_5 := cl(O3 ∪ O4 ∪ O5),     E_out := {|w| ≥ 1} ∪ {∞}
```
is a *down-set*: every gradient curve starting at a point of `R∖Z` stays in `R` for all forward times (until it reaches `Z`).
Moreover a gradient curve contained in `R` meets `∂R` at most at points of `Z` ("no touching").

*Proof.* `∂R_2` = the segment `[ω,∞]` of `e^{2iπ/3}ℝ̂` (crossed `O1 → O2`), the segment `[∞,ω²]` of `e^{iπ/3}ℝ̂` (crossed
`O4 → O3`), and the arc of `C_0` from `ω` through `−1` to `ω²` (crossed outwards); non-zero vertices on it: `∞, −1`, where
`X_c` points into `O3`. `∂R_5` = `[1,∞] ⊂ ℝ̂` (crossed `O0 → O5`), `[∞,−1] ⊂ ℝ̂` (crossed `O2 → O3`), and the arc of `C_0`
from `−1` through `ω²`, `e^{5iπ/3}` to `1` (outwards); non-zero vertices `∞, −1` (into `O3`), `e^{5iπ/3}` (into `O4`).
`∂E_out = C_0` (outwards), vertices `−1, e^{iπ/3}, e^{5iπ/3}` (into `O3, O1, O4`). In every case `X_c` points strictly into
the interior of `R` at every non-zero boundary point. If a gradient curve `γ` with `γ(0) ∈ R∖Z` had `γ(t_1) ∉ R`, put
`t_0 = sup{t ≤ t_1 : γ(t) ∈ R}`; then `γ(t_0) ∈ ∂R∖Z` and `γ(t) = γ(t_0) + (t−t_0)X_c(γ(t_0)) + o(t−t_0)` lies in the
interior of `R` for small `t−t_0 > 0` (in a chart, `∂R` is a smooth arc or a corner of two smooth arcs there), a
contradiction. No touching: if `γ ⊂ R` passed through `q ∈ ∂R∖Z` at time `t_q`, then `γ(t)` for `t < t_q` close to `t_q` would
lie on the side opposite to `X_c(q)`, outside `R`. ∎

---

## 2. L1 (Tube Lemma) — precise form and proof

**L1 (precise form).** Let `A` be a configuration whose critical points are isolated, and `R ⊂ S²` a closed set such that
(i) `R` is a down-set; (ii) `R` contains exactly one critical point `s`, which is a nondegenerate saddle with `s ∈ int R`;
(iii) `S² ∖ R` is connected. Then the two descending separatrices of `s` end at two **different** points of `R ∩ A`. In
particular, if `R ∩ A = {a, b}`, one ends at `a` and the other at `b`.

*Proof.* Points of `δ_k(s)` close to `s` lie in `int R`, and every point of `δ_k(s)` is a forward image of such points, so
`δ_k(s) ⊂ R` by (i). By Lemma 2.4(b) (isolated critical points suffice), `δ_k(s)` either reaches a point `a_k ∈ A`, which lies in
`R` since `R` is closed, or converges to a critical point `p ∈ R` with `U(p) < U(s)`, which (ii) excludes. Suppose
`a_1 = a_2 = a`. Then `J = δ_1(s) ∪ {s} ∪ δ_2(s) ∪ {a}` is a Jordan curve (Lemma 4.4(c): `U` maps each half homeomorphically
onto `[−∞, U(s)]`), and `J ⊂ R`. The connected set `S²∖R` misses `J`, so it lies in one component of `S²∖J`; let `Δ` be the
other one (either one if `R = S²`). Then `Δ ⊂ R∖J`. No gradient curve enters or leaves `Δ`: it would have to meet `J` at a
point of `δ_1 ∪ δ_2` (distinct gradient curves are disjoint), at `s` (not reached in finite time) or at `a` (only as a forward
endpoint). By Lemma 2.4(c) the curves `δ(s)` and `e_s` cross transversally at `s`, so by (P1) the ascending separatrices
`σ_1(s), σ_2(s)` start in different components of `S²∖J`; let `σ ⊂ Δ` be the one in `Δ`. By Lemma 2.4(a) its α-limit is a
critical point `p` with `U(p) > U(s)`, and `p ∈ cl Δ ⊂ Δ ∪ J`. On `J`, `U ≤ U(s)` with equality only at `s`; so `p ∈ Δ ⊂ R`
and `p ≠ s`, contradicting (ii). ∎

*Comparison with the given statement.* The given L1 uses "a down-set `D`", "`D′` = `D` with small trapping discs attached",
"`cl(D)` contains exactly two zeros", "`D` contains exactly one critical point". As written it does not exclude a critical
point on `∂D` (if `D` is open), which could capture a separatrix; and it needs `s ∈ int D`. With `R = cl(D) ∪ D_a ∪ D_b` and
these two conditions it becomes the form above (attaching trapping discs preserves (i)–(iii)). In every application below the
boundaries lie on mirror circles, which carry no critical point (Lemma C), so nothing else changes. **Verdict: VALID WITH
FIXES** (hypotheses made precise).

---

## 3. L2 and the one-maximum case

**Proposition L2.** For **every** `c ∈ K` (no exceptional set; `F_0` included):
(a) `δ(s2)` joins `ω` and `ω²`, and `δ(s5)` joins `1` and `ω²`;
(b) `α_2 := cl δ(s2) ⊂ R_2` with `α_2 ∩ ∂R_2 = {ω, ω²}`, and `α_5 := cl δ(s5) ⊂ R_5` with `α_5 ∩ ∂R_5 = {1, ω²}`; in particular
`α_2, α_5` are cross-cuts of the disc `E_out` (they meet `C_0` only at their endpoints) and `α_2 ∩ α_5 = {ω²}`.

*Proof.* (a) Apply L1 to `R_2`: (i) Lemma FI; (ii) by K5(b) and Lemma C the only critical point in `R_2` is `s2`, a
nondegenerate saddle in the open tile `O2 ⊂ int R_2`; (iii) `R_2` is a closed disc, so `S²∖R_2` is an open disc. Since
`R_2 ∩ Z = {ω, ω²}`, `δ(s2)` joins `ω` and `ω²`. The same with `R_5`, `R_5 ∩ Z = {1, ω²}`. (Critical points are isolated:
at most five.) (b) The containment is (i); the boundary statement is "no touching" in Lemma FI; `C_0 ∩ R_2` and
`C_0 ∩ R_5` are boundary arcs. `δ(s2) ∩ δ(s5) = ∅` (distinct gradient curves), so `α_2 ∩ α_5` is the common endpoint `ω²`. ∎

**Corollary (one maximum).** Every `c ∈ K ∖ (Ω_K ∪ F_0)` is Morse–Smale, its skeleton is the figure-eight, and its zero graph is
the path `ω — ω² — 1`. *Proof.* The critical points are `m0, s2, s5`, all nondegenerate (K5(c)); a saddle connection would be
a descending separatrix of `s2` or `s5` converging to a saddle, but by L2 they end at zeros. A Morse–Smale configuration with
`M = 1` has the figure-eight (one vertex, two loops, three disc faces; paper, proof of Thm 1.8(c); level-1 K3). ∎

**Remark (no chains).** For every `c ∈ K` the saddles `s2, s5` emit no saddle connection (L2). On `Ω_K`, a connection into
`s′` would be a descending separatrix of `s2`, `s5` or `s′` itself; the first two end at zeros and `U` decreases strictly. So
**no saddle both receives and emits a connection, and no double connection `a → x → b` exists for any `c ∈ K`.**

---

## 4. L3 and K3

**Proposition L3.** Let `c ∈ Ω_K`.
(a) Every saddle connection is a descending separatrix of `s′` converging to `s2` or `s5` (Remark above).
(b) The set `Q := {|w| > 1, 0 < arg w < 2π/3} = O0 ∪ O1 ∪ (open ray at angle π/3 beyond e^{iπ/3})` is open, connected and
disjoint from `R_2 ∪ R_5 ⊃ α_2 ∪ α_5`. Let `T_0` be the component of `G := int(E_out) ∖ (α_2 ∪ α_5)` containing `Q`. Then
`T_0` contains `m′, s′` and no other critical point, contains no zero, `Γ_0 := {e^{iθ}: 0 ≤ θ ≤ 2π/3} ⊂ cl T_0`,
`∂T_0 ⊂ α_2 ∪ α_5 ∪ C_0`, and every gradient curve starting in `T_0` stays in `T_0` until it reaches `Z`.
(By the θ-curve theorem `T_0` is the Jordan domain bounded by `α_5 ∪ α_2 ∪ Γ_0`, the region of the statement; this
description is not needed below.)
(c) If `c` is Morse–Smale, `δ_1(s′), δ_2(s′) ⊂ T_0` and they end at points `x_1, x_2 ∈ {1, ω, ω²}`, and the type is:
`{1,ω}` → (2) theta; `{1,ω²}` or `{ω,ω²}` → (3); `{ω²,ω²}` → (5); `{1,1}` or `{ω,ω}` → (6).
(d) If `c` is Morse–Smale and `x_1 = x_2 = x`, the component of `S²∖(δ(s′) ∪ {s′, x})` contained in `T_0` contains no zero;
consequently the skeleton is not the dumbbell (4).

*Proof.* (b) `R_2 = {|w| ≥ 1, 2π/3 ≤ arg w ≤ 4π/3} ∪ {∞}` and `R_5 = {|w| ≥ 1, π ≤ arg w ≤ 2π} ∪ {∞}` miss `Q`. Critical
points: `m′, s′ ∈ O0 ⊂ T_0`; `m0 ∈ I0` is not in `E_out`; `s2 ∈ α_2`, `s5 ∈ α_5`. Zeros lie on `C_0`, outside
`int(E_out)`. `Γ_0 ⊂ cl Q`. The boundary of a component of the open set `G` lies in `∂G ⊂ C_0 ∪ α_2 ∪ α_5`. A gradient curve
starting in `T_0` cannot meet `α_2 ∪ α_5` (points of `δ(s2), δ(s5)`: distinct gradient curves are disjoint; `s2, s5`: not
reached in finite time; zeros: only as forward endpoints) and cannot meet `C_0 ∖ Z` (by Lemma C a gradient curve reaching
`q ∈ C_0∖Z` comes from `|w| < 1`). So it stays in `G`, and by connectedness in `T_0`.

(c) Points of `δ_k(s′)` near `s′` lie in the open set `T_0`, so `δ_k(s′) ⊂ T_0` by (b), and as `c` is MS it ends at a zero
(Lemma 4.2(M1)). The zero graph `G_A` has the edges `δ(s2) = {ω,ω²}`, `δ(s5) = {1,ω²}`, `δ(s′) = {x_1,x_2}`; by Thm 1.4(d),
`e_s` is an isthmus iff `s` is a loop saddle, and two non-loop edges form an edge cut iff their `δ`'s are parallel. The maps
with `M = 2` are (2)–(6) (Thm 1.8(c)); (2) has no isthmus and no 2-edge cut, (3) has no isthmus and a 2-edge cut (its two
parallel non-loop edges), (4)–(6) have exactly one isthmus.
- `{1,ω}`: `G_A` is a triangle, so `K_A` has neither ⇒ (2).
- `{1,ω²}` or `{ω,ω²}`: one pair of parallel edges, no loop ⇒ (3).
- `{x,x}`: `s′` is the only loop saddle ⇒ exactly one isthmus `e_{s′}` ⇒ (4), (5) or (6); (4) is excluded by (d). In (5)/(6)
  the two loops are `e_{s2}` (faces `B(ω), B(ω²)` on its sides, Thm 1.4(b)) and `e_{s5}` (faces `B(1), B(ω²)`), so the face
  bounded by both loops is `B(ω²)`; the pendant edge `e_{s′}` has `B(x)` on both sides, i.e. it hangs in `B(x)`. Hence
  `x = ω²` ⇒ (5) and `x ∈ {1, ω}` ⇒ (6).

(d) `J := δ(s′) ∪ {s′, x}` is a Jordan curve with `J ⊂ T_0 ∪ {x}`. *Claim:* `F := S² ∖ (T_0 ∪ {x})` is connected. It
contains `L := (closed unit disc ∪ α_2 ∪ α_5) ∖ {x}`, which is connected (the closed disc minus a boundary point is
connected, and `α_2∖{x}`, `α_5∖{x}` are connected and each contains an endpoint `≠ x` on `C_0`). Every other point of `F`
lies in a component `T ≠ T_0` of `G`; `T ∪ (∂T∖{x})` is connected (it lies between `T` and `cl T`), and `∂T∖{x}` is non-empty
(else `T = S²∖{x}`) and contained in `L` (as `∂T ⊂ C_0 ∪ α_2 ∪ α_5`). So `F` is connected. As `F ∩ J = ∅`, `F` lies in one
component of `S²∖J`, and the other component `Δ` satisfies `Δ ⊂ S²∖(F ∪ J) ⊂ T_0`, so `Δ ∩ Z = ∅`.
In the dumbbell, both components of `S²∖J` contain a zero other than `x`: the isthmus is `e_{s′}`, and `K_A − e_{s′}` consists
of two vertices `u, v`, each with a loop `ℓ_u`, `ℓ_v`; the ascending separatrices of `s′` start on different sides of `J`
(transversality at `s′` and (P1)) and lead to `u` resp. `v` without meeting `J` (`K_A ∩ J = {s′}`, Thm 1.4(b)), so `u` and
`v` lie on different sides of `J`. The Jordan curve `cl ℓ_u` misses `J`; by Thm 1.4(f) both components of `S²∖cl ℓ_u`
contain a zero; the one, `Q′`, not containing the connected set `J` satisfies `Q′ ∪ cl ℓ_u` connected and disjoint from `J`,
so it lies on the side of `u`; its zero is `≠ x`. Likewise for `v`. This contradicts `Δ ∩ Z = ∅`. ∎

*On the given L3:* correct up to the orientation dictionary of §0 (in `K` the flow crosses `C_0` outwards and
`T0 ⊂ E_out`); the justification "the flow crosses `C_0` only inwards … and trajectories cannot cross `δ(s2), δ(s5)`" is
exactly Lemma C + Lemma FI + (b). **Verdict: VALID WITH FIXES.**

**Theorem (K3).** (i) Every Morse–Smale configuration of three points with `M = 1` has the figure-eight skeleton.
(ii) **No** Morse–Smale configuration of three points has the dumbbell skeleton. (iii) `𝒯₃ ⊆ {(1),(2),(3),(5),(6)}`.

*Proof.* (i) is level-1 K3 (rotation systems). (ii) Let `A` be MS with parameter `c`. If `c` lies in no mirror plane, then
`gc ∈ K` for some `g ∈ G`, and `A_{gc}` is MS of the same type (§0). If `M = 2`, `gc ∈ Ω_K` and L3(c),(d) exclude (4); if
`M = 1` the type is (1). If `c` lies on a mirror plane, Prop. 1.6 gives a neighbourhood of MS configurations of the same type,
which contains parameters off the mirror planes. (iii) follows from (i), (ii) and Thm 1.8(c). ∎ **K3: VALID** (stronger
than claimed: "every MS configuration", not "almost every").

---

## 5. L4 and K4 (Lemma P for N = 3)

On `Ω_K` the five critical points are nondegenerate and real-analytic in `c`. Put
`E := {c ∈ Ω_K : some descending separatrix of s′(c) converges to s2(c) or s5(c)}`. By L3(a), `E` is exactly the set of
non-MS parameters in `Ω_K`.

**Lemma A (analytic dependence).** For a hyperbolic saddle `s(c_0)` of `X_{c_0}`, there are a neighbourhood `N` of `c_0`,
a real-analytic continuation `s(c)` (implicit function theorem), and real-analytic maps `(θ, c) ↦ K^u_c(θ), K^s_c(θ)`
(`|θ| < 1`) with `K_c(0) = s(c)`, `∂_θK_c(0) ≠ 0`, parametrising the local unstable and stable curves of `s(c)`.
The flow `Φ^c_t(ξ)` is real-analytic in `(t, ξ, c)` away from `Z`. *Reference:* the stable-manifold part is
[CFL03, Remark 1 after Thm 1.1] applied to the time-one map and its inverse, exactly as in the paper's proof of Cor. 3.2
(for 1-dimensional invariant manifolds of a planar saddle there are no resonances: `nλ_u ∉ {λ_u, λ_s}` for `n ≥ 2`).

**Lemma O (arrival is open).** If the `X_{c_0}`-curve through `ξ_0` reaches `Z_k`, then all `(ξ, c)` near `(ξ_0, c_0)` have
`X_c`-curves through `ξ` reaching `Z_k`. *Proof.* In a conformal chart centred at the fixed point `Z_k`,
`U_c = log|z| + h_c(z)` with `h_c` real-analytic in `(z, c)` (from (0.1)); the trapping-disc condition `1 + r∂_rh_c ≥ 1/2`
on `|z| ≤ r_0` of Lemma 2.3 is open in `c`, so one disc `D` traps for all `c` near `c_0`; the `c_0`-curve is in `int D` at some
finite time `T`, and by continuous dependence so are the nearby curves. ∎

**Lemma H (passage near `s2`, `s5`; uniform in the parameter).** Let `c_0 ∈ K`, `s(c) ∈ {s2(c), s5(c)}`, and let
`δ_±(s(c_0))` end at the zeros `a_±` (L2). There are a neighbourhood `N` of `c_0` and, for each ascending branch `σ_j`
(`j = 1,2`), a real-analytic family of transversal arcs `Σ_j(c)` meeting `σ_j(s(c))` in one point `v_j(c)`, such that for
`c ∈ N` every `X_c`-curve crossing `Σ_j(c)` at a point `≠ v_j(c)` reaches `a_+` or `a_−` (so it converges to no saddle).

*Proof.* In linear coordinates adapted to the eigenvectors of `DX_c(s(c))` (analytic in `c`) the local stable and unstable
curves are graphs `b = g_c(a)` and `a = f_c(b)`, analytic in `(·, c)` (Lemma A), tangent to the axes. In the analytic
coordinates `ξ = a − f_c(b)`, `η = b − g_c(a)` (`Ψ_c`, tangent to the identity at `s(c)`) the unstable curve is `{ξ = 0}`
and the stable curve `{η = 0}`; invariance gives the field the form `(ξ·α, η·β)` with `α, β` analytic,
`α(0,0,c) = −λ_s(c) < 0`, `β(0,0,c) = λ_u(c) > 0`. Choose `ε_2 > 0` and `N_0` with `α ≤ −λ_s(c_0)/2` and
`β ≥ λ_u(c_0)/2` on `[−ε_2, ε_2]²` for `c ∈ N_0`. In this square `|ξ|` strictly decreases (if `ξ ≠ 0`), `|η|` grows at
least like `e^{λ_u(c_0)t/2}` (if `η ≠ 0`) and the signs of `ξ, η` are preserved; so a curve entering through
`{ξ = ±ε_1, 0 < |η| ≤ ε_2}` (`ε_1 ≤ ε_2`) leaves through `{η = ±ε_2}·sign η` at a point with `|ξ| ≤ ε_1`. The points
`Ψ_{c_0}^{−1}(0, ±ε_2)` lie on `δ_±(s(c_0))` and reach `a_±`; by Lemma O and continuity of `(ξ, c) ↦ Ψ_c^{−1}(ξ, ±ε_2)`
there are `ε_1 ∈ (0, ε_2]` and `N ⊂ N_0` such that for `c ∈ N` all points `Ψ_c^{−1}(ξ, ±ε_2)`, `|ξ| ≤ ε_1`, reach `a_±`.
Take `Σ_{1,2}(c) = Ψ_c^{−1}({±ε_1} × (−ε_2, ε_2))`, `v_{1,2}(c) = Ψ_c^{−1}(±ε_1, 0)`. ∎

**The steps of L4.**

(1) *Reduction* (as stated). If connections persisted on a nonempty open `W ⊂ Conf_3`: the parameter map
`π: Conf_3 → B³` is a submersion (quotient by the free action of `SO(3)`), so `π(W)` is open; the four mirror planes are
nowhere dense, so `π(W)` meets an open chamber `gK`; by `G`-invariance (§0) `W′ := g^{−1}(π(W) ∩ gK)` is a nonempty open
subset of `K` with persisting connections; the set of parameters with only nondegenerate critical points is open and dense
(Prop. 1.5), and on it, off `Ω_K`, there are no connections (Corollary of §3); so `W′ ∩ Ω_K` contains a nonempty open set
inside `E`. **VALID.**

(2) *`E` is closed in `Ω_K`.* If `c ∈ Ω_K ∖ E`, both `δ_k(s′(c))` reach zeros (L3(a): the only alternative is a connection to
`s2` or `s5`). By Lemma A a point of `δ_k(s′(c′))` depends continuously on `c′`, and by Lemma O both separatrices still reach
zeros for `c′` near `c`. So `Ω_K ∖ E` is open. **VALID**; the parenthetical "hyperbolicity of `s2, s5` and L2: a separatrix
passing near `s_j` either converges to `s_j` or follows a descending separatrix of `s_j` to a zero" is not needed for
closedness — it is Lemma H, needed in (3).

(3) *Local analytic structure.* Let `c_0 ∈ E` and `P = {k : δ_k(s′(c_0))` converges to a saddle `s_{i(k)}(c_0)` along
`σ_{j(k)}`}, `1 ≤ |P| ≤ 2`. For `k ∉ P`, `δ_k(s′(c))` reaches a zero for `c` near `c_0` (Lemma O). For `k ∈ P`, the curve
`δ_k(s′(c_0)) = σ_{j(k)}(s_{i(k)}(c_0))` crosses `Σ_{j(k)}(c_0)` transversally at `v_{j(k)}(c_0)` (Lemma H for
`s_{i(k)}`); by Lemma A and the implicit function theorem (in the crossing time), for `c` near `c_0` the curve `δ_k(s′(c))`
crosses `Σ_{j(k)}(c)` at a point `u_k(c)` depending real-analytically on `c`. Let `Δ_k(c)` be the `η`-coordinate of
`u_k(c)` in `Ψ_c` (real-analytic). If `Δ_k(c) = 0`, then `u_k(c) = v_{j(k)}(c)` and `δ_k(s′(c)) = σ_{j(k)}(s_{i(k)}(c))`;
if `Δ_k(c) ≠ 0`, Lemma H shows that `δ_k(s′(c))` reaches a zero. Hence, on a ball `N` around `c_0`,
```
E ∩ N = ⋃_{k ∈ P} {Δ_k = 0}.
```
**VALID.** This is where the double-connection issue of level 1 would enter, and by the Remark of §3 it does not: the
receiving saddle is always `s2` or `s5`, whose unstable branches reach zeros at **every** `c ∈ K` (L2), so Lemma H applies at
every point of `E`. With L2 only "off a null set", as stated, step (3) would have a gap at the points of `E` in that null set
(a chain `s′ → s2 → s5` would make `E` locally larger than `⋃{Δ_k = 0}`). The everywhere-version of L2 (§3) closes this gap.
So the issue is handled by L2 together with (3), not by (2).

(4) *`V := int E` is open and closed in `Ω_K`.* Let `c_0 ∈ Ω_K ∩ cl V`. Then `c_0 ∈ E` by (2); with `N` as in (3), the
nonempty open set `V ∩ N` lies in `⋃_{k∈P}{Δ_k = 0}`; if `{Δ_{k_1} = 0}` has empty interior, the nonempty open set
`(V ∩ N) ∖ {Δ_{k_1} = 0}` lies in `{Δ_{k_2} = 0}`; so some `Δ_k` vanishes on a nonempty open subset of the ball `N`, hence on
`N` (identity theorem), so `N ⊂ E` and `c_0 ∈ V`. As `Ω_K` is connected (K5(d)), `V = ∅` or `V = Ω_K`. **VALID** (with `Ω`
replaced by `Ω_K`, where the labels `s2, s5, s′` are defined).

(5) *A point of `Ω_K ∖ E`.* For `c_0 = (0, 0, τ)`, `−1 < τ < 0` (axis, below `Π_0` in `K`; "above" in `Ch0`),
`A_{c_0}` is the dipole configuration `{rω_3^k}`: it is Morse–Smale with `M = 2` (paper, Thm 1.9(a): each saddle lies on a
half-meridian carrying its ascending separatrices, and the invariant sectors between consecutive half-meridians contain one
zero each). By Prop. 1.6 a neighbourhood `N_0` of `c_0` in `B³` consists of MS parameters, and `N_0 ∩ K ≠ ∅` (points
`(ε cos π/6, ε sin π/6, τ)`). For `N_0` small, every `c ∈ N_0` has two nondegenerate maxima, because the maxima at `0, ∞`
of `c_0` persist, so `N_0 ∩ K ⊂ Ω_K`. Hence `N_0 ∩ K ⊂ Ω_K ∖ E`, `V ≠ Ω_K`, and `V = ∅`. (`N_0` must be taken small: `Ω_K` is
thin near the axis when `c_3` is close to `−1`, §7.)
The given argument (reflection `w ↦ ωw̄` exchanging the descending separatrices of the saddle on the 60° ray, so the
endpoints are `{1, ω}` or `{ω², ω²}`, the latter excluded by the rotation `w ↦ ωw` and connectedness of `G_A`) is also
correct: the axis configuration has no saddle connection, because every saddle lies on a mirror line which carries its
ascending separatrices, while its descending separatrices leave that line; so `G_A` is defined and connected (Thm 1.4(b)).
**VALID.**

**Theorem (K4).** `E` is a null set; almost every configuration of three points is Morse–Smale; Conjecture P (Conj. 3.1)
holds for `N = 3`.

*Proof.* Since `V = ∅`, no `Δ_k` in (3) vanishes identically on its ball, so `E ∩ N` is a finite union of zero sets of
non-trivial real-analytic functions on a ball, which are null; countably many balls cover `E`. The non-MS configurations are
contained in
```
{degenerate critical point}  ∪  π^{−1}(Π_ℝ ∪ Π_0 ∪ Π_60 ∪ Π_120)  ∪  ⋃_{g∈G} π^{−1}(gE),
```
because off the mirror planes every parameter is `G`-equivalent to one in `K`, where nondegenerate non-MS parameters lie in
`E` (Corollary of §3). The first set is null (Prop. 1.5), the others are null since `π` is a submersion. Conjecture P: a
nonempty open `W ⊂ Conf_3` has positive measure, so it contains an MS configuration, at which no descending separatrix of any
saddle is an ascending separatrix of another. ∎ **K4: VALID.** (So Cor. 3.2 is unconditional for N = 3.)

**The exceptional null sets, complete list (N = 3).** Mirror planes (relabelled/isosceles configurations, where saddle
connections do occur on a 2-dimensional family, level-1 §4.4); `G·F_0` (a degenerate critical point; `F_0 = c*(O0)` is a real-
analytic surface); `G·E` (two maxima and a connection `s′ → s2/s5`; a locally finite union of proper analytic subsets of
`Ω_K`). Off these, the configuration is MS and its type is (1) if `M = 1` and one of (2), (3), (5), (6) if `M = 2`.

---

## 6. K2

The level-1 fix is confirmed. For `w ∈ {0, ∞}`, `h_0(0) = ∞`, `h_0(∞) = 0`, so `γ_0 = γ_∞` is the axis; for every `c` on the
axis the rotation `w ↦ ωw` is a symmetry fixing `φ_c(0)` and `φ_c(∞)` (not points of `A_c`) with angle `2π/3 ≠ π`, so by
Lemma 6.1(b) both are nondegenerate maxima with Hessian `−(3/4)Id` (equivalently `|R′| = 0`: `h_0` is superattracting there).
So no fold point exists on `γ_0`. For `w ∉ {0, ∞, 1, ω, ω²}`, `|R′(w)| = k(w)λ/(1−λ)` along `γ_w` (level-1 (2.2)) increases
strictly from `0` to `∞`, and the unique fold point is `c*(w) = (kW + W′)/(1+k)`; equivalently, in upper half-space,
`|R′(w)| = (2/|w|³)|w−z_c|²/t²` at a critical point `w` (from `|σ_c′| = t²/|v−z_c|²` and the fixed-point relation
`|w−z_c||h_0(w)−z_c| = t²`), which agrees with the level-1 form `(2/|w|³)|c−w|²/|c−h_0w|²`. Nothing else in K2 needs
correction. **VALID WITH FIXES (the fix as at level 1).**

---

## 7. Numerics (evidence only; `code_blindB2/`)

Method (`flow_w.py`): the flow of `U_c` on the w-sphere (round metric, formula (0.1)); critical points by the level-1
polynomial method in upper half-space coordinates, polished by Newton's method on the sphere and classified by the
Riemannian Hessian; separatrices integrated at unit speed (`solve_ivp`, `rtol = 1e−10`, `atol = 1e−12`, step `≤ 0.01`)
with terminal events at trapping discs of the zeros (radius chosen so that the flow points inwards, Lemma 2.3) and at small
discs around the other saddles. All runs single-threaded; no failure, no degenerate sample, no "L2 FAILURE" line in any log.

| check | samples | result |
|---|---|---|
| `check_crossing.py` (Lemma C and (0.1), computed on the **configuration** sphere with the paper's field `X_A`, independent of `flow_w.U`) | 400 parameters (300 uniform in `K`, 100 uniform in `|c| < 0.99`), 4 mirror circles, 39 971 points | `U_{A_c}∘φ_c − U_c` constant to `3.0·10^{−14}`; **0** violations of the predicted crossing side; min `|cos(X_A, normal)| = 4.1·10^{−5}` (points next to zeros) |
| `check_L2L3.py K 3000 101` (uniform in `K`) | 3000 | K5 tile pattern 3000/3000; `δ(s2) = {ω,ω²}` and `δ(s5) = {1,ω²}` 3000/3000; `δ(s2) ⊂ R_2`, `δ(s5) ⊂ R_5` 3000/3000; `M = 1`: 2915, `M = 2`: 85 |
| `check_L2L3.py Omega 1500 102` (`Ω_K` via the `(w, ν)` chart of level-1 K5(d), `|w|−1` log-uniform in `(e^{−4}, e^{2.5})`) | 1500 | everything above 1500/1500; `δ(s′) ⊂ {|w| ≥ 1}` 1500/1500; crossings of `δ(s′)` with `α_2 ∪ α_5`: **0**; endpoints `{1, ω}` (theta) 1500/1500 |
| `check_L2L3.py OmegaU 800 103` (uniform in `K`, kept iff `M = 2`) | 800 | as above, 800/800; theta 800/800 |
| `check_L2L3.py OmegaF 800 104` (`ν` within `e^{−9}…e^{−2}` of the fold value `1/2`, i.e. next to `F_0`) | 800 | as above, 800/800; theta 800/800 |
| `saddle_heights.py 7 300` | 300 in `Ω_K` | `U(s′) > U(s2)` and `U(s′) > U(s5)` in **300/300** |
| `check_anchor.py` | axis `τ ∈ {−0.2,−0.5,−0.8}`, offsets `ε ∈ {0, 10^{−3}, 10^{−2}}` | see below |

Comments.
- Crossings were tested on polylines in the chart `v = 1/w` (in which `E_out` is the closed unit disc), ignoring the last 2 %
  of each separatrix next to the common endpoint. The smallest chordal distance from `δ(s′)` to `{s2, s5}` was `0.054`
  (Omega; at `c ≈ (0.9987, 0, 0)`, next to the boundary point `W(1)`, where two points of the configuration collide), `0.28`
  (OmegaU) and `0.014` (OmegaF; at `c ≈ (0.017, 0, −0.80)`, next to the fold surface and the wall `Π_ℝ`). These are far above
  the integration tolerances.
- Saddle heights: energy alone never forbids a connection `s′ → s2` or `s′ → s5`. So K4 really needs the analytic
  open–closed argument of §5; a comparison of critical values cannot replace it.
- Anchor: on the axis the saddles lie on the rays at `60°, 180°, 300°` with descending endpoints `{1,ω}`, `{ω,ω²}`, `{1,ω²}`.
  The root finder misses the second maximum `w = ∞` there (`z_c = 0`); it exists by Lemma 6.1(b). Perturbed into `K`
  (direction `π/6`), `M = 2` and the same endpoints (theta), except `(τ, ε) = (−0.8, 10^{−2})`, which already lies outside `Ω_K`
  (`M = 1`). This agrees with the `(w, ν)` chart, by which `Ω_K` has width `O((1+c_3)^2)` near the axis as `c_3 → −1`.
  Bisection on `M` in direction `π/6` gives widths `0.0066` at `c_3 = −0.8` and `0.049` at `c_3 = −0.5`.
- **On Conjecture C (evidence only).** All 3 100 two-maxima samples, including those next to the fold surface, have type (2).
  `Ω_K` is connected, the type is locally constant on `Ω_K ∖ E`, and `E` is locally the union of the zero sets of at most two
  non-trivial analytic functions `Δ_k` (§5). Where some `Δ_k` changes sign the type changes: if `δ_k(s′)` passes `s5`, its endpoint switches between `1` and `ω²`,
  giving type (3). So a second type would fill an open region of `Ω_K` bounded by `E`, and none was met. This is consistent
  with `𝒯₃ = {(1),(2)}` (Conjecture C for N = 3) but is not a proof; the proofs above exclude only the dumbbell.

---

## 8. Summary of fixes to the given statements

1. **L1**: closed down-set `R`; `s ∈ int R`; no other critical point in `R` (including `∂R`); `S²∖R` connected.
2. **L2**: holds for every `c` in the open chamber (no null set needed); proof = Lemma C + Lemma FI + L1.
3. **L3**: orientation — the statement is for `Ch0 = τ_0(K)`; in the level-1 chamber `K` the flow crosses `C_0` outwards and
   `T0 ⊂ {|w| ≥ 1}`. `T0` is best defined as a component of `int(E_out) ∖ (α_2 ∪ α_5)`; the dumbbell exclusion needs the
   connectedness argument of L3(d) and Thm 1.4(f).
4. **L4**: run the open–closed argument on `Ω ∩ Ch0 = τ_0(Ω_K)` (connected by K5(d)); step (2) needs only Lemma O; step (3) needs
   Lemma H, available at every point of `E` because of L2 (no double connections in the open chamber); step (5) needs
   Prop. 1.6, since the anchor lies on the boundary of the chamber.
5. **K2**: no fold point for `w ∈ {0, ∞}` (confirmed).
