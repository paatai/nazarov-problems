# Blind reconstruction A — target `plane-wave-level` (N225, random plane wave at levels ℓ ≠ 0)

Curated by Paata Ivanisvili.

Role: blind reconstructor A, **level 1** (statements only). Brief: `blind_statements_A.md` (claims L1–L6).
Reading: the brief, `targets/ROLES.md`, the N225 problem sheet, and the published nodal-level input
`targets/plane-wave-variance/` (`constructor_A.md`, `audit_hostile_A.md`, `AUDIT.md`). Nothing else in
`targets/plane-wave-level/` was opened, listed or searched. Third-party sources only in /tmp.
Code: `code_blind_A/` (evidence only; at most 2 cores, `nice -n 10`).

## 0. Status log
- 2026-12-21 06:04 PT — file created; brief and allowed inputs read. Plan: L2 (reduce to pits and islands), L1 (pits:
  transplant of the nodal proof), then L3, L4, L5, L6.
- 2026-12-21 06:12 PT — §2–§3 (setting, planar topology, oriented stability, measurability) in place; L5 numerics run.
- 2026-12-21 06:18 PT — §4 (L1, VALID) and §5 (L2, NOT RECONSTRUCTED: islands at ℓ > 0 missing) written.
- 2026-12-21 06:22 PT — §6 (L3, VALID with power ε⁶/log^{7/2}) written.
- 2026-12-21 06:25 PT — §7 (L5), §8 (L4), §9 (L6, literature re-checked) written.
- 2026-12-21 06:30 PT — §10 answers and §1 verdict table done; final consistency pass; report sent.

## 1. Verdicts (summary)
| Claim | Verdict | Where |
|---|---|---|
| L1 (pits at ℓ ≥ 0; islands at ℓ ≤ 0) | **VALID**: concentration ε^{3+γ} at speed R and Var ≤ C_γR^{10/3+γ} | §4 |
| L2 (variance at every level) | **NOT RECONSTRUCTED**. Proved: all three counts at ℓ = 0, N^<_ℓ for ℓ ≥ 0, N^>_ℓ for ℓ ≤ 0. Missing: N^>_ℓ for ℓ > 0, hence N_ℓ for ℓ ≠ 0 | §5 |
| L3 (lower tail at speed R) | **VALID**, with the better power: P(X < m_X − εR²) ≤ C exp(−cε⁶R/log^{7/2}(e/ε)) for X ∈ {N^>_ℓ, N_ℓ}, ℓ ≥ 0. Upper tail not obtained | §6 |
| L4 (rectangles; BMM counts) | **NOT RECONSTRUCTED** as stated. VALID: N_ES(RD,ℓ) for ℓ ≤ 0, N_LS(RD,0), and cR³ ≤ Var N_ES ≤ C_γR^{10/3+γ} for ℓ < 0. The BMM22 level ranges are confirmed | §8 |
| L5 (obstruction) | **VALID** (proof, plus numerical evidence) | §7 |
| L6 (literature) | **NEW AS FAR AS WE CAN TELL** (searches listed) | §9 |

## 2. Setting, notation, and the published input used

F is the random plane wave, E F(x)F(y) = J_0(|x − y|). I realize it exactly as in the published nodal-level proof
(`targets/plane-wave-variance/constructor_A.md` §6.1, verified with audit fix M1): coefficient space (ℝ^ℕ, γ_∞), Borel
linear subspace Ω_0 ⊃ ℓ² of full measure, u_ζ = Σ ζ_j e_j entire on ℂ², real on ℝ², Δu_ζ + u_ζ = 0, u_{ζ+a} = u_ζ + h_a
(a ∈ ℓ²), Cameron–Martin space ℓ², closed unit ball B of ℓ². I call that file **[PV]** and use, as published input, its
items (Iso), (Lévy′), (GC′), Lemmas P1, P2, P4, P5, P6(a)–(c), the net {z_i}_{i∈I} with cells D_i = D̄(z_i,1),
multiplicities M_r, (S_r), Lemma 2 (flow box), Lemma 4′, Lemma J, Lemma 8′ (positive definiteness of the J_0 Gram
matrix), Lemma 10′, and the proofs of Lemma G, Lemma 3′, Lemma B, Prop. 5′, Lemmas 7′, 9′, Prop. 11′, Theorem C′,
Corollary V. Every place where a *level* ℓ or the *orientation* of a component changes an argument is re-proved below;
everything else is used verbatim, and I say so each time. (I re-read each of these proofs; the hostile audit of [PV]
re-derived all of them.)

Notation. ℓ ∈ ℝ fixed. For u ∈ 𝒮 := {u_ζ : ζ ∈ Ω_0}:
- Z_ℓ(u) := {u = ℓ}; a **level curve** is a bounded connected component of Z_ℓ(u);
- a **pit** is a bounded component V of {u < ℓ}; an **island** is a bounded component U of {u > ℓ};
- N_ℓ(R;u) := #{components of Z_ℓ(u) contained in D(R)}; N^<_ℓ(R;u) := #{pits V : V̄ ⊂ D(R)};
  N^>_ℓ(R;u) := #{islands U : Ū ⊂ D(R)}. These are defined (possibly +∞) for every continuous u.
- α-critical point **at level ℓ**: |u(x) − ℓ| ≤ α and |∇u(x)| ≤ α.
- E^ℓ_sing := (ℝ^ℕ ∖ Ω_0) ∪ {ζ ∈ Ω_0 : ℓ is a critical value of u_ζ}.

**Lemma 2.1 (regularity at level ℓ).** E^ℓ_sing is a Borel null set. For ζ ∉ E^ℓ_sing, Z_ℓ(u_ζ) is a smooth embedded
1-manifold, each level curve is a smooth Jordan curve, and every compact set meets finitely many components of Z_ℓ(u_ζ).
*Proof.* Null: Bulinskaya's lemma (Azaïs–Wschebor, *Level sets and extrema of random processes and fields*, 2009,
Prop. 6.11–6.12) applied to the C¹ field (F − ℓ, ∂_1F, ∂_2F): ℝ² → ℝ³. Its hypothesis is that the density of
(F(x), ∇F(x)) at (ℓ, 0) is bounded uniformly in x; here (F(x), ∇F(x)) ~ N(0, diag(1, ½, ½)) (since
J_0(r) = 1 − r²/4 + O(r⁴)), with density ≤ (2π)^{−1/2}·π^{−1} everywhere. So a.s. there is no x with u(x) = ℓ and
∇u(x) = 0. Borel: for each n, {ζ ∈ Ω_0 : u_ζ − ℓ has a critical zero in D̄(n)} is the preimage of a closed subset of
C¹(D̄(n)) under the Borel map ζ ↦ u_ζ|_{D̄(n)} (as in audit fix M1(i) of [PV]); take the union over n. The rest is the
implicit function theorem: near Z_ℓ the gradient does not vanish, so Z_ℓ ∩ K is a compact 1-manifold for every closed
disc K, hence has finitely many components; a bounded component is a compact connected 1-manifold, i.e. a smooth Jordan
curve. ∎

## 3. Planar topology: inner signs, and an oriented stability lemma

For a Jordan curve Γ write ins(Γ), ext(Γ) for the bounded and unbounded components of ℝ² ∖ Γ.

**Lemma 3.1 (inner sign; pits and islands ↔ level curves).** Let u ∈ C^∞(ℝ²) and let ℓ be a regular value of u.
(a) For each level curve Γ there is σ(Γ) ∈ {+1, −1} (the *inner sign*) such that, for some r > 0, the inner collar
C^−_r(Γ) := {x ∈ ins(Γ) : d(x,Γ) < r} is connected and σ(Γ)(u − ℓ) > 0 on it, while σ(Γ)(u − ℓ) < 0 on the outer collar
C^+_r(Γ) := {x ∈ ext(Γ) : d(x,Γ) < r}.
(b) Let V(Γ) be the component of {σ(Γ)(u − ℓ) > 0} containing C^−_r(Γ). Then V(Γ) ⊂ ins(Γ) (so V(Γ) is a pit if
σ(Γ) = −1 and an island if σ(Γ) = +1), Γ ⊂ ∂V(Γ), and Γ is the *outer boundary* of V(Γ): the boundary of the unbounded
component of ℝ² ∖ cl V(Γ).
(c) Conversely, every pit (island) V has exactly one outer boundary curve Γ_out(V), it has inner sign −1 (+1), and
V(Γ_out(V)) = V. Hence Γ ↦ V(Γ) is a bijection from {level curves with σ = −1} onto {pits} and from {level curves with
σ = +1} onto {islands}.
(d) For convex open G (e.g. G = D(R)): V̄ ⊂ G ⟺ Γ_out(V) ⊂ G. Consequently
N^<_ℓ(R;u) = #{level curves Γ ⊂ D(R) : σ(Γ) = −1}, N^>_ℓ(R;u) = #{level curves Γ ⊂ D(R) : σ(Γ) = +1}, and
**N_ℓ(R;u) = N^<_ℓ(R;u) + N^>_ℓ(R;u).**
(e) Components of {u ≥ ℓ} are exactly the closures Ū of the components U of {u > ℓ}; so the number of components of
{u ≥ ℓ} contained in D(R) equals N^>_ℓ(R;u) (BMM's N_ES), and likewise for {u ≤ ℓ} and N^<_ℓ.
*Proof.* (a) Γ is a compact smooth curve with ∇u ≠ 0 on it. By the tubular neighbourhood theorem, for small r the set
{d(·,Γ) < r} is an annulus in which Z_ℓ(u) = Γ (implicit function theorem; flow box of [PV] Lemma 2 Step 1) and
{d(·,Γ) < r} ∖ Γ has exactly two components, each connected; one lies in ins(Γ), the other in ext(Γ) (every point of a
Jordan curve is a boundary point of both complementary components, and a small disc around p ∈ Γ minus Γ consists of
two half-discs, one on each side). u − ℓ has no zero on either collar, so it has a constant sign on each, and the two
signs are opposite because ∂_n(u − ℓ) = ±|∇u| ≠ 0 across Γ.
(b) V(Γ) is connected, disjoint from Γ and meets ins(Γ), so V(Γ) ⊂ ins(Γ); Γ ⊂ cl C^−_r(Γ) ⊂ cl V(Γ) and Γ ∩ V(Γ) = ∅.
ext(Γ) is connected, unbounded and disjoint from cl V(Γ) ⊂ ins(Γ) ∪ Γ, so ext(Γ) ⊂ E, the unbounded component of
ℝ² ∖ cl V(Γ). Every point of Γ is a limit of points of ext(Γ) ⊂ E and lies in cl V(Γ), so Γ ⊂ ∂E. Finally ∂E is a
single component of ∂V(Γ) (proof of (c)), so ∂E = Γ.
(c) Let V be a pit (islands: same with signs reversed); ∂V ⊂ Z_ℓ(u) is compact, so it is a finite union of level curves
(Lemma 2.1). Let E be the unbounded component of ℝ² ∖ V̄. ∂E ⊂ ∂V. If p ∈ ∂E lies on the level curve Γ ⊂ ∂V, then near
p the set {u < ℓ} is one half-disc, contained in V (it is connected and p ∈ V̄), and the other half-disc lies in
{u > ℓ} ⊂ ℝ² ∖ V̄ and meets E, hence lies in E; so a neighbourhood of p in Γ lies in ∂E. Thus ∂E ∩ Γ is open and closed
in Γ, and ∂E is a union of level curves. ∂E consists of exactly one level curve (proved in the remark below without
citing unicoherence); call it Γ_out(V). Near p ∈ Γ_out the V-side and the E-side are opposite sides of
Γ_out; E ⊂ ext(Γ_out) (connected, unbounded, disjoint from Γ_out), so the V-side is ins(Γ_out), and V ⊂ ins(Γ_out),
σ(Γ_out) = −1, and the inner collar of Γ_out lies in V, i.e. V(Γ_out(V)) = V. Together with (b) this gives the bijection.
*Remark on connectedness of ∂E (to avoid citing unicoherence).* Suppose ∂E contained two different level curves Γ_1, Γ_2.
Both are ⊂ ∂V and, by the half-disc argument, E lies on one side of each of them and V on the other. V is connected and
disjoint from Γ_1, so V lies in one complementary component of Γ_1, and so does E; they lie on opposite sides near
points of Γ_1, so V and E are in different components of ℝ² ∖ Γ_1, and since E is unbounded, V ⊂ ins(Γ_1),
E ⊂ ext(Γ_1); likewise V ⊂ ins(Γ_2), E ⊂ ext(Γ_2). Γ_2 ⊂ V̄ ⊂ ins(Γ_1) ∪ Γ_1, so Γ_2 ⊂ ins(Γ_1), whence
ext(Γ_1) ∪ Γ_1 ⊂ ext(Γ_2) (connected, unbounded, disjoint from Γ_2), so Γ_1 ⊂ ext(Γ_2); but Γ_1 ⊂ V̄ ⊂ ins(Γ_2) ∪ Γ_2.
Contradiction. So ∂E is one level curve (it is non-empty because V̄ is a non-empty compact set).
(d) ⇒: Γ_out ⊂ ∂V ⊂ V̄ ⊂ G. ⇐: V̄ ⊂ ins(Γ_out) ∪ Γ_out ⊂ conv(Γ_out) ([PV] P6(c)), and the convex hull of a compact
subset of an open convex set is a compact subset of it. A component of Z_ℓ contained in D(R) is compact, i.e. a level
curve, and it has a sign; so N_ℓ = N^< + N^>.
(e) Since ℓ is a regular value, {u ≥ ℓ} = cl{u > ℓ}; closures of distinct components of {u > ℓ} are disjoint (a common
boundary point p has ∇u(p) ≠ 0, and near p the set {u > ℓ} is one connected half-disc); the family of closures is locally
finite (each compact set meets finitely many level curves, Lemma 2.1); so each Ū is open and closed in {u ≥ ℓ}, hence a
component. Unbounded U have unbounded closures. ∎

**Lemma 3.2 (winding).** Let Γ be a level curve with flow box Ψ = Ψ_Γ: Γ × (−μ, μ) → A_Γ of [PV] Lemma 2 (so
u(Ψ(p,s)) = ℓ + s, Ψ is a homeomorphism onto the open set A_Γ, A_Γ ∩ Z_ℓ(u) = Γ). For s ∈ (−μ, μ) ∖ {0} put
Γ_s := Ψ(Γ × {s}) (a Jordan curve). Write "s inner" if σ(Γ)s > 0 and "s outer" if σ(Γ)s < 0. Then:
(i) Ψ(Γ × (0,s]) ⊂ ins(Γ) for s inner and ⊂ ext(Γ) for s outer (here (0,s] means the interval between 0 and s);
(ii) for s outer: ins(Γ) ⊂ ins(Γ_s) and ins(Γ_s) ⊂ ins(Γ) ∪ Γ ∪ Ψ(Γ × (0,s]) ⊂ ins(Γ) ∪ A_Γ.
*Proof.* (i) Ψ(Γ × (0,s]) is connected and disjoint from Γ (u ≠ ℓ on it), so it lies in one component of ℝ² ∖ Γ; for
small t the point Ψ(p,t) lies in the collar where sign(u − ℓ) = sign(t), which is the inner collar iff σ(Γ)t > 0.
(ii) Parametrize Γ by γ: S¹ → Γ and put γ_t := Ψ(γ(·), t). For z ∉ Ψ(Γ × [0,s]), (θ,τ) ↦ Ψ(γ(θ), τs) is a homotopy from
γ to γ_s in ℝ² ∖ {z}, so wind(γ_s, z) = wind(γ, z). For a Jordan curve the winding number is ±1 at interior points and
0 at exterior points (standard consequence of the Jordan curve theorem, e.g. via the Schoenflies theorem). If
z ∈ ins(Γ) then z ∉ Ψ(Γ × [0,s]) ⊂ Γ ∪ ext(Γ) (by (i)), so wind(γ_s, z) = ±1 and z ∈ ins(Γ_s). If z ∈ ext(Γ) ∖ Ψ(Γ × (0,s])
then wind(γ_s, z) = 0, and z ∉ Γ_s, so z ∈ ext(Γ_s). ∎

**Lemma 3.3 (oriented stability; replaces [PV] Lemma 2 for pits and islands).** Let f ∈ C^∞(ℝ²), g ∈ C(ℝ²), μ, ν > 0,
ℓ ∈ ℝ, σ ∈ {±1}. Let 𝒢 be a set of level curves Γ of f with σ(Γ) = σ such that, with W_Γ := {x : d(x,Γ) < μ/ν},
(a) every x ∈ W_Γ has |f(x) − ℓ| > μ or |∇f(x)| > ν, and (b) μ'_Γ := sup_{W_Γ}|g| < μ. For Γ ∈ 𝒢 let
I_Γ := Ψ_Γ(Γ × σ(μ'_Γ, μ)) (the inner ring) and let V'_Γ be the component of {σ(f + g − ℓ) > 0} containing I_Γ. Then:
(1) V'_Γ is bounded and cl V'_Γ ⊂ ins(Γ_s) ∪ Γ_s ⊂ conv(W_Γ ∪ ins(Γ)) for every outer s with |s| ∈ (μ'_Γ, μ); in
particular, if W_Γ ⊂ G for a convex open G, then cl V'_Γ ⊂ G. So V'_Γ is a pit (σ = −1) or an island (σ = +1) of f + g.
(2) Γ ≠ Γ' in 𝒢 ⟹ V'_Γ ≠ V'_{Γ'}.
No regularity of f + g is needed.
*Proof.* [PV] Lemma 2 Steps 1–2 apply to F_1 := f − ℓ (they use only (a)): the flow box exists, A_Γ ⊂ W_Γ, and the A_Γ
(Γ ∈ 𝒢) are distinct components of {|f − ℓ| < μ}, hence pairwise disjoint. On I_Γ, σ(f − ℓ) = |s| > μ'_Γ ≥ |g|, so
I_Γ ⊂ {σ(f + g − ℓ) > 0}; I_Γ is connected (image of Γ × interval). On O_Γ := Ψ_Γ(Γ × −σ(μ'_Γ, μ)) we have
σ(f + g − ℓ) < 0.
(1) Fix an outer s with |s| ∈ (μ'_Γ, μ). I_Γ ⊂ ins(Γ) ⊂ ins(Γ_s) (Lemma 3.2). V'_Γ is connected, contains I_Γ and is
disjoint from Γ_s ⊂ O_Γ, so V'_Γ ⊂ ins(Γ_s), and cl V'_Γ ⊂ ins(Γ_s) ∪ Γ_s ⊂ conv(Γ_s) ([PV] P6(c)); Γ_s ⊂ A_Γ ⊂ W_Γ, and if
W_Γ ⊂ G convex open then conv(Γ_s) ⊂ G (Γ_s compact). Being a bounded component of {σ(f+g−ℓ) > 0}, V'_Γ is a pit or an
island of f + g.
(2) Suppose V' := V'_Γ = V'_{Γ'}. By (1) and Lemma 3.2(ii), V' ⊂ ins(Γ_s) ⊂ ins(Γ) ∪ A_Γ. I_{Γ'} ⊂ V' and
I_{Γ'} ⊂ A_{Γ'}, which is disjoint from A_Γ; so I_{Γ'} ⊂ ins(Γ). A_{Γ'} is connected, disjoint from Γ ⊂ A_Γ and meets
ins(Γ), so A_{Γ'} ⊂ ins(Γ), in particular Γ' ⊂ ins(Γ). By symmetry Γ ⊂ ins(Γ'). From Γ' ⊂ ins(Γ): ext(Γ) ∪ Γ is
connected, unbounded and disjoint from Γ', so it lies in ext(Γ'); i.e. Γ ⊂ ext(Γ'), a contradiction. ∎

**Corollary 3.4 (measurability of the counts).** For each R and ℓ, the maps ζ ↦ N_ℓ(R;u_ζ), N^<_ℓ(R;u_ζ),
N^>_ℓ(R;u_ζ) are Borel on the Borel set Ω_0 ∖ E^ℓ_sing, and finite there (each compact set meets finitely many level
curves). Hence they are random variables (E^ℓ_sing is null), their medians exist, and for the Lévy argument the target
sets U_+ := {ζ ∈ Ω_0 ∖ E^ℓ_sing : N^σ(R; u_ζ) > m} ∪ E^ℓ_sing are Borel with γ_∞(U_+) = P(N^σ > m).
*Proof.* Let u_0 = u_{ζ_0}, ζ_0 ∈ Ω_0 ∖ E^ℓ_sing, and let Γ_1,…,Γ_k ⊂ D(R) be level curves of u_0 with inner sign σ. Choose
r_0 > 0 and ν > 0 with |∇u_0| > ν on the r_0-neighbourhood of ∪Γ_i (compactness), and μ := ν·min(r_0, ½ d(∪Γ_i, ∂D(R)))
> 0. Then W_{Γ_i} ⊂ D(R) and (a) holds, and for every continuous u with sup_{D̄(R)}|u − u_0| < μ, Lemma 3.3 (g := u − u_0,
G := D(R)) gives k distinct pits/islands of u (as σ dictates) with closure in D(R). For regular u these are counted by
N^σ(R;u) (Lemma 3.1(d)). Hence {ζ ∈ Ω_0∖E^ℓ_sing : N^σ(R;u_ζ) ≥ k} = (Ω_0∖E^ℓ_sing) ∩ Φ^{−1}(O_k), where Φ: ζ ↦ u_ζ|_{D̄(R)}
∈ C(D̄(R)) is Borel ([PV] §6.1) and O_k is the union of the open balls B(u_0, μ(u_0)) over regular u_0 with
N^σ(R;u_0) ≥ k. N_ℓ = N^< + N^> on Ω_0 ∖ E^ℓ_sing. ∎

## 4. L1 (pits at ℓ ≥ 0): VALID — proof

### 4.1 The only place where ℓ ≥ 0 is used
**Lemma 4.1 (Faber–Krahn for pits at ℓ ≥ 0).** Let u ∈ C²(ℝ²) solve Δu + u = 0, ℓ ≥ 0, and let V be a pit
(bounded component of {u < ℓ}). Then λ_1(V) ≤ 1, hence |V| ≥ A_0 := π j_{0,1}² (> 18.16).
*Proof.* Put w := ℓ − u > 0 on V, w = 0 on ∂V, and −Δw = Δu = −u = w − ℓ. For δ > 0 let v_δ := (w − δ)_+ on V, 0 outside.
{x ∈ V̄ : w(x) ≥ δ} is compact and contained in V, so v_δ is Lipschitz with compact support in V, v_δ ∈ H¹_0(V), and
∇v_δ = 1_{w>δ}∇w a.e. Green's identity gives
∫|∇v_δ|² = ∫∇w·∇v_δ = ∫(−Δw)v_δ = ∫(w − ℓ)v_δ **≤ ∫ w v_δ** = ∫v_δ² + δ∫v_δ,
where the marked inequality is exactly ℓ∫v_δ ≥ 0, i.e. ℓ ≥ 0. As δ ↓ 0, ∫v_δ² → ∫_V w² > 0 and δ∫v_δ → 0, so the Rayleigh
quotient tends to ≤ 1 and λ_1(V) ≤ 1. Faber–Krahn (for open sets of finite measure: Chavel, *Eigenvalues in Riemannian
Geometry*, Ch. IV; V is bounded) gives λ_1(V) ≥ π j_{0,1}²/|V|. ∎

**Corollary 4.2 (counting pits by area).** For u ∈ 𝒮, ℓ ≥ 0 regular, and every open G:
#{level curves Γ with σ(Γ) = −1 and ins(Γ) ⊂ G} ≤ |G|/A_0. In particular #{σ = −1 level curves Γ ⊂ G} ≤ |G|/A_0 for
convex open G, and **N^<_ℓ(R;u) ≤ R²/j_{0,1}² < 0.18 R²**.
*Proof.* The pits V(Γ) ⊂ ins(Γ) ⊂ G are pairwise distinct (Lemma 3.1(c)), hence disjoint, each of area ≥ A_0. For convex
G, Γ ⊂ G ⟹ ins(Γ) ⊂ conv(Γ) ⊂ G. ∎

This is the exact analogue of [PV] Lemmas P3 + P6 (there for nodal domains). For islands at ℓ > 0 the marked inequality
reverses (v := u − ℓ satisfies −Δv = v + ℓ, so ∫|∇v_δ|² = ∫v_δ² + (δ + ℓ)∫v_δ), and no area bound holds: near a
non-degenerate local maximum x_0 with u(x_0) = ℓ + t, t ↓ 0, the island containing x_0 has diameter O(√t). L5 (§7) puts
arbitrarily many such islands in one disc of radius 2.

### 4.2 Level-ℓ versions of the counting lemmas (pits)
Fix ℓ ≥ 0. All constants below depend on ℓ only through an upper bound for |ℓ| (so they are uniform on compacts).

**Lemma 4.3 (grid zeros at level ℓ; [PV] Lemma G).** Let Z^ℓ_grid(R;u) count the points of Z_ℓ(u) on the lines
{x_1 = k}, {x_2 = k} (k ∈ ℤ, |k| < R) inside D(R), and
E^ℓ_grid(R) := {ζ ∈ Ω_0 : |u_ζ(k,0) − ℓ| ≤ e^{−2R} or |u_ζ(0,k) − ℓ| ≤ e^{−2R} for some k ∈ ℤ, |k| < R}
∪ {ζ ∈ Ω_0 : ∫_{D(526R)} u_ζ² > e^{2R}}.
Then Z^ℓ_grid ≤ 3100R² off E^ℓ_grid(R), and P(E^ℓ_grid(R)) ≤ e^{−R}, for R ≥ R_0(|ℓ|).
*Proof.* [PV]'s proof with G(w) := u(k,w) − ℓ: off E^ℓ_grid, |G(w)| ≤ 2C_0e^{523R} + |ℓ| on |w| ≤ 2R and |G(0)| > e^{−2R};
Jensen gives n(R) log 2 ≤ 525R + log(2C_0 + |ℓ|) ≤ 526R for R ≥ R_0(|ℓ|), so ≤ 760R zeros per line. Probability: F(k,0) − ℓ
is N(−ℓ,1), and P(|N(−ℓ,1)| ≤ t) ≤ 2t/√(2π) for every ℓ; the Markov term is unchanged. ∎

**Lemma 4.4 (pits near a finite set; [PV] Lemma 3′).** For ζ ∉ E^ℓ_sing ∪ E^ℓ_grid(R) and finite P, #P = m ≥ 1:
#{level curves Γ ⊂ D(R), σ(Γ) = −1, d(Γ,P) < 2} ≤ C_7 m^{1/3}R^{4/3}.
*Proof.* (Large) unchanged: a level curve of diameter ≥ L ≥ 4 inside D(R) meets ≥ L/4 grid lines twice each, the curves
are disjoint, so there are ≤ 2·3100R²/L of them — this part needs no sign and no area. (Small) diam Γ < L, d(Γ,z) < 2
⟹ ins(Γ) ⊂ conv(Γ) ⊂ D(z, L+2), and Corollary 4.2 bounds these by π(L+2)²/A_0 per z. (Choice) unchanged; for m > R²/64 use
N^<_ℓ(R) ≤ πR²/A_0. ∎

**Lemma 4.5 (boundary layer for pits; [PV] Lemma B).** Off E^ℓ_sing ∪ E^ℓ_grid(R):
N^<_ℓ(R;u) − N^<_ℓ(R−1;u) ≤ C_BR^{3/2}.
*Proof.* By Lemma 3.1(d) the difference counts σ = −1 level curves Γ ⊂ D(R) with Γ ⊄ D(R−1). Large ones (L = √R) by the
grid; small ones have ins(Γ) ⊂ conv(Γ) ⊂ {R − 1 − L < |x| < R}, of area ≤ 4πR^{3/2}, and Corollary 4.2 (open G). ∎

**Lemma 4.6 (exceptional set at level ℓ; [PV] Prop. 5′).** With α-critical points taken at level ℓ, the statement of
[PV] Prop. 5′ holds verbatim (same absolute constants): P(E^ℓ_nd(α,δ)) ≤ 3exp(−c_5δ³R/log²(e/δ)) for α ≤ α_*(δ).
*Proof.* Steps 1–3 do not involve ℓ (Step 1 concerns local L² amplitudes of u, Steps 2–3 the selection of separated
cells and the shift h). Step 4 is Taylor's formula for v − ℓ: |v(y) − ℓ| ≤ A, |∇v(y)| ≤ B with the same A, B. Step 5:
P(|F(0) − ℓ| ≤ A, |∇F(0)| ≤ B) = P(|F(0) − ℓ| ≤ A)·P(|∇F(0)| ≤ B) ≤ A·B² (F(0) ⊥ ∇F(0); the N(0,1) density is ≤ 1/√(2π),
so P(|F(0) − ℓ| ≤ A) ≤ A for every ℓ; P(|∇F(0)| ≤ B) = 1 − e^{−B²} ≤ B²). So P(U) ≤ ½ exactly as in [PV]; (Lévy′) gives
the bound. Borel measurability of E^ℓ_nd and of U: as in [PV] / audit §2 (closed conditions on u|_{D_i} in C¹; Fubini). ∎

**Lemma 4.7 (local Bezout for pits at ℓ ≥ 0; [PV] Lemma 7′).** There are absolute C_10, C_11 such that for
ζ ∉ E^ℓ_sing, u = u_ζ, z ∈ ℝ² and r ∈ [2,3] with m_r := max_{∂D(z,r)}|u − ℓ| > 0:
K^<_0(u;z) := #{level curves Γ, σ(Γ) = −1, d(Γ,z) < 2} ≤ C_10 + C_11 log((sup_{D(z,20)}|u| + |ℓ|)/m_r).
*Proof.* (i) σ = −1 curves Γ ⊂ D(z,r): their pits are disjoint subsets of D(z,r) of area ≥ A_0, and 2A_0 > 36 > 9π ≥ πr²,
so there is at most one. **This is the step that needs pits (and ℓ ≥ 0).** (ii) Every other level curve meeting D(z,2)
⊂ D(z,r) is connected and not contained in D(z,r), so it meets ∂D(z,r); distinct curves are disjoint, so their number is
≤ #(Z_ℓ(u) ∩ ∂D(z,r)). (iii) G(w) := u(z + r(cos φ, sin φ)) − ℓ (w = e^{iφ}) is holomorphic on 𝒜 = {e^{−0.02} < |w| <
e^{0.02}}, and by [PV] Lemma P4 (as in [PV] Lemma 7′) |G| ≤ 2e^{16}sup_{D(z,20)}|u| + |ℓ| ≤ (2e^{16}+1)(sup|u| + |ℓ|) =: M on
𝒜, max_{|w|=1}|G| = m_r. Lemma J: ≤ C_J log(M/m_r) zeros on the circle. ∎

**Lemmas 4.8–4.9 (small ball and few small annular maxima at level ℓ; [PV] Lemmas 8′, 9′).** With
s^ℓ_A(u;z) := max_{2≤|x−z|≤3}|u(x) − ℓ|: P(s^ℓ_A(F;z) ≤ η) ≤ C^{sb}_m η^m with the same C^{sb}_m, and
E^ℓ_small(θ′) := {#{i : s^ℓ_A(u_ζ;z_i) ≤ η_m(θ′)} ≥ θ′R²} has P ≤ 2exp(−c′θ′η_m(θ′)²R).
*Proof.* The Gaussian vector (F(x_j))_{j≤m} has density ≤ (2π)^{−m/2}(det Σ)^{−1/2} everywhere, so the box
∏[ℓ − η, ℓ + η] has probability ≤ (2η)^m(2π)^{−m/2}(det Σ)^{−1/2}, the same bound as at ℓ = 0 (Σ is positive definite by
[PV] Lemma 8′). Lemma 9′'s proof uses only s^ℓ_A(u + h; z) ≤ s^ℓ_A(u; z) + max_{D̄(z,3)}|h| and Markov. ∎

**Lemma 4.10 ([PV] Lemma 10′).** Unchanged (it concerns sup|u|, not ℓ): E_big(θ′) has P ≤ exp(−c_{10}θ′R).

**Proposition 4.11 (multiplicity for pits; [PV] Prop. 11′).** Fix m ≥ 1, θ ∈ (0,½], R ≥ R_0, and
E^ℓ_ML(θ) := E^ℓ_small(θ³) ∪ E_big(θ³) ∪ E^ℓ_grid(R) ∪ E^ℓ_sing. Then
P(E^ℓ_ML(θ)) ≤ 2exp(−c_mθ^{3+6/m}R) + exp(−c_{10}θ³R) + e^{−R}, and for ζ ∉ E^ℓ_ML(θ) and every S ⊂ I with |S| ≤ θR²:
#{σ = −1 level curves Γ ⊂ D(R) : d(Γ,z_i) < 2 for some i ∈ S} ≤ C^{ML}_{m,ℓ} θ log(e/θ) R².
*Proof.* [PV]'s proof with Lemma 4.7 in place of Lemma 7′ (k_0 := C_10 + C_11 log((C_0K_3(θ³) + |ℓ|)/η_m(θ³)) ≤
C′_{m,ℓ} log(e/θ)) and Lemma 4.4 in place of Lemma 3′ for S ∩ Bad. ∎

### 4.3 Concentration and variance for pits
**Theorem 4.12 (L1, concentration).** Fix ℓ ≥ 0. For every integer m ≥ 3 there are c_m, C′_m > 0 (depending on m and
an upper bound for ℓ) such that for all R ≥ 1, ε ∈ (0,1), and every median m^<_R of N^<_ℓ(R):
P(|N^<_ℓ(R) − m^<_R| > εR²) ≤ C′_m exp(−c_m ε^{3+6/m}R/log⁵(e/ε)).
Hence, for every γ > 0, P(|N^<_ℓ(R) − m^<_R| > εR²) ≤ C_γ exp(−c_γ ε^{3+γ}R).
*Proof.* [PV] Theorem C′ with the following replacements. Parameters θ, δ, α, ρ as there; E := E^ℓ_nd(α,δ) ∪ E^ℓ_ML(θ).
*Stability claim:* for ζ ∈ Ω_0 ∖ E and ‖a‖ ≤ ρ, N^<_ℓ(R; u_ζ + h_a) ≥ N^<_ℓ(R; u_ζ) − εR²/2. Indeed, with f = u_ζ, g = h_a,
B = B_f ∪ B_g (B_f: cells containing an α-critical point of f at level ℓ, |B_f| < δR²; B_g as in [PV], |B_g| ≤ θR²/2),
every σ = −1 level curve Γ ⊂ D(R−1) of f with d(Γ,z_i) ≥ 2 for all i ∈ B satisfies (a), (b) of Lemma 3.3 with
μ = ν = α and W_Γ = {d(·,Γ) < 1} ⊂ D(R) (word for word as in [PV]); Lemma 3.3 gives pairwise distinct pits of f + g
with closure in D(R). So
N^<_ℓ(R; f+g) ≥ N^<_ℓ(R−1; f) − C^{ML}θlog(e/θ)R² ≥ N^<_ℓ(R; f) − C_BR^{3/2} − εR²/4 ≥ N^<_ℓ(R;f) − εR²/2
(Prop. 4.11 with S = B, Lemma 4.5, ε ≥ ε_R := 4C_BR^{−1/2}). Note that N^<_ℓ(R; f+g) counts pits of the possibly singular
function f + g; the inequality is between these (possibly infinite) counts.
*Concentration:* F_+ := {N^< > m^<_R + εR²}, F_− := {N^< < m^<_R − εR²} (Borel subsets of Ω_0 ∖ E^ℓ_sing). By the claim,
(F_+ ∖ E) + ρB ⊂ U_+ := {ζ ∉ E^ℓ_sing : N^< > m^<_R} ∪ E^ℓ_sing (Borel, measure ≤ ½; Corollary 3.4 — this is [PV]'s audit fix
M1(ii) at level ℓ), so P(F_+ ∖ E) ≤ 2e^{−ρ²/8} by (Lévy′). For ζ ∈ F_−, ‖a‖ ≤ ρ, ζ + a ∉ E, the claim at ζ + a with shift
−a gives N^<(R; u_ζ) ≥ N^<(R; u_{ζ+a}) − εR²/2, so F_− + ρB ⊂ {N^< < m^<_R} ∪ E; if P(E) ≤ ¼ this has measure ≤ ¾ and
P(F_−) ≤ 2e^{−ρ²/8}. So P(|N^< − m^<_R| > εR²) ≤ 4e^{−ρ²/8} + 4P(E). The exponents (ρ², P(E^ℓ_nd), P(E^ℓ_ML)) are those of
[PV], and the small-ε / small-R ranges are handled as there. ∎

**Corollary 4.13 (L1, variance).** For ℓ ≥ 0 and γ > 0: Var N^<_ℓ(R) ≤ E(N^<_ℓ(R) − m^<_R)² ≤ C_γ R^{10/3+γ}, R ≥ 1.
*Proof.* [PV] Corollary V verbatim, using |N^< − m^<_R| ≤ 0.18R² a.s. (Corollary 4.2) and Theorem 4.12. ∎

**Corollary 4.14 (L1, islands at ℓ ≤ 0).** −F is a random plane wave, and the islands of F at level ℓ are the pits of
−F at level −ℓ. For ℓ ≤ 0, Theorem 4.12 and Corollary 4.13 at level −ℓ ≥ 0 give the same bounds for N^>_ℓ(R), which by
Lemma 3.1(e) is the number of components of {F ≥ ℓ} contained in D(R). ∎

So **L1 is VALID** (both the concentration and the variance), for every ℓ ≥ 0, uniformly for ℓ in compact subsets of
[0, ∞), and equivalently for islands at ℓ ≤ 0. At ℓ = 0 both N^<_0 and N^>_0 are covered.

## 5. L2 (variance at every level): NOT RECONSTRUCTED (reconstructed except for islands at positive levels)

### 5.1 Reduction
By Lemma 3.1(d), a.s. N_ℓ = N^<_ℓ + N^>_ℓ, so Var N_ℓ ≤ 2Var N^<_ℓ + 2Var N^>_ℓ, and by F ↦ −F,
N^>_ℓ(R;F) = N^<_{−ℓ}(R;−F). Hence L2 at all levels is **equivalent** to:

(I) Var N^<_ℓ(R) ≤ C_γR^{10/3+γ} for ℓ ≥ 0 (pits at non-negative levels), and
(II) Var N^>_ℓ(R) ≤ C_γR^{10/3+γ} for ℓ > 0 (islands at positive levels; equivalently pits at negative levels).

(I) is Corollary 4.13. So I have proved:
- at ℓ = 0: Var N_0 (published, [PV] Corollary V), Var N^<_0, Var N^>_0 (Corollaries 4.13, 4.14) — **all of L2 at ℓ = 0**;
- at ℓ > 0: Var N^<_ℓ; at ℓ < 0: Var N^>_ℓ (= Var of the number of components of {F ≥ ℓ} contained in D(R)).

What remains is exactly (II), and with it Var N_ℓ for ℓ ≠ 0. I could not prove (II).

### 5.2 Where the transplant breaks for islands (exact failing steps)
Running the proof of §4 for σ = +1 curves at ℓ > 0, every step goes through **except** those that count components
by area:
1. Corollary 4.2 (no area bound; the a.s. bound N^>_ℓ ≤ CR² must be replaced, e.g. by the number of local maxima);
2. Lemma 4.4 (Small) and Lemma 4.5 (small components in the boundary layer);
3. Lemma 4.7 (i): "at most one component inside D(z,r)". **This step is false for islands**: by L5 (proved in §7), for
   every n ≥ 20 the function u_n ∈ 𝒮 has sup|u_n| ≤ 1.1c and annular maximum of |u_n − ℓ| ≥ 0.6c, so the right-hand
   side of Lemma 4.7 is bounded, while at least n/17 − 2 island boundaries lie inside D(z,2). So no deterministic local
   Bezout bound in terms of sup|u| and the annular maximum of |u − ℓ| exists for islands, and Prop. 4.11 (multiplicity)
   cannot be transplanted.

The multiplicity lemma is what gives ε^{3+γ} (with only the area-free global count one gets far worse exponents, see
§6), so it is the heart of the matter.

### 5.3 What would suffice (the smallest missing lemmas I can isolate)
Write Q_i(u) := #{islands of u contained in D(z_i,3)} (≤ the number of local maxima of u in D(z_i,3)).
- **(M_exp)** (sufficient for the full two-sided concentration, hence for (II)): for ℓ > 0 and every γ > 0 there are
  c, C with P(∃ S ⊂ I, |S| ≤ θR², Σ_{i∈S} Q_i(F) > θ^{1−γ}R²) ≤ C exp(−c θ^{3+γ}R), *and* the same for the
  perturbed point in the Lévy argument (i.e. an event that is Lévy-robust, as Lemma 9′ is for small annular maxima).
  With (M_exp) the proof of §4 goes through for islands: in Prop. 4.11 add Σ_{i∈S}Q_i to k_0θR².
- **(M_mom)** (sufficient for (II) only, not for concentration): E[Q_0^p] < ∞ for every p, where
  Q_0 := #{critical points of F in D(0,3)}. Bookkeeping (a sketch, not claimed as a theorem): put T := R^τ and
  E_T := {Σ_i Q_i 1(Q_i > T) > εR²/16}, with P(E_T) ≤ 144 E[Q_0^p]T^{1−p}/ε (Markov) for ε ≤ 1 and a q-th moment Markov
  bound for ε ≥ 1. Off E_T every cell contributes ≤ k_0 + T lost islands, so θ ≍ ε/T, ρ² ≍ ε³R/(T³log²), and the Lévy
  argument runs in **both** branches with P(F_±) ≤ P(E_T) + P(E_exp) + 2e^{−ρ²/8}. Integrating,
  Var N^>_ℓ ≲ R⁴(T²R^{−2/3+γ} + T^{1−p}), optimal at T = R^{2/(3(p+1))}: **Var N^>_ℓ ≲ R^{10/3 + 4/(3(p+1)) + γ}.** So
  all moments would give (II), and p > 7 would already beat R^{7/2}.
  **Status in the literature:** p = 2 is known for the RPW: BMM22, Proposition `p:vb` (from Muirhead 2019, Thm 1.3, under
  BMM22's Assumption `a:minimal`, which the RPW satisfies) gives E N_crit(D_R,[a,b])² ≤ c·min{R⁴(b−a)² + R²(b−a), R⁴}. With
  p = 2 the bookkeeping gives R^{34/9 + γ}, which is worse than BMM25's R^{7/2}. (The same exponent 34/9 comes from using
  this second moment directly for the shallow islands of §6 in both branches.) Higher moments: the general finiteness
  theorem (Gass–Stecconi, arXiv:2305.17586, Theorem `thm1`) needs a non-degenerate jet and **explicitly excludes** the
  Berry random wave: "Note that Theorem 1 is not applicable to the Berry random wave model … The adaptation of the proof
  to this model is still a work in progress" (TeX, read in /tmp). So (M_mom) for p ≥ 3 is, as far as I found, open for
  the RPW.

### 5.4 Verdict on L2
**NOT RECONSTRUCTED.** Proved here: L2 at ℓ = 0 for all three counts; Var N^<_ℓ for ℓ ≥ 0 and Var N^>_ℓ for ℓ ≤ 0 at
every level. Missing: Var N^>_ℓ(R) ≤ C_γR^{10/3+γ} for ℓ > 0 (islands at positive levels), equivalently
Var N^<_ℓ for ℓ < 0, and hence Var N_ℓ for ℓ ≠ 0. The precise obstruction is the island multiplicity (§5.2, L5);
(M_exp) or (M_mom) would close it. I do **not** claim L2 is false: heuristically the variance is ≍ R³ at generic ℓ ≠ 0
(BMM22), and the R^{7/2} bound of BMM25 holds at every level.

## 6. L3 (lower tail at speed R): VALID, with the better power ε⁶/log^{7/2}

**Theorem 6.1.** Fix ℓ ≥ 0 (constants uniform for ℓ in compacts). There are c, C > 0 such that for all R ≥ 1,
ε ∈ (0,1) and X ∈ {N^>_ℓ(R), N_ℓ(R)} with any median m_X:
P(X < m_X − εR²) ≤ C exp(−c ε⁶ R / log^{7/2}(e/ε)).
Since ε⁶/log^{7/2}(e/ε) ≥ ε⁸/log⁴(e/ε) on (0,1), this implies L3 as stated. **The power I get is ε⁶ (times
log^{−7/2}).** (For islands the proof never uses the sign of ℓ; ℓ ≥ 0 enters only through the pits in N_ℓ.)

### 6.1 Deterministic ingredients
Depth of an island U: dep(U) := max_Ū u − ℓ > 0. Shallow: dep(U) < β; deep: dep(U) ≥ β. Put
K(p) := sup_{D(p,1)}‖∇²u‖ and K̃(x) := sup_{D(x,2)}‖∇²u‖.

**Lemma 6.2 (a deep island contains a disc).** If dep(U) ≥ β and u(p) = max_Ū u, then D(p, r) ⊂ U with
r := min(1, (2β/K(p))^{1/2}) (r := 1 if K(p) = 0).
*Proof.* u = ℓ on ∂U and u(p) ≥ ℓ + β, so p ∈ U is an interior maximum and ∇u(p) = 0. For |x − p| < r, Taylor gives
u(x) ≥ u(p) − K(p)|x−p|²/2 > ℓ + β − K(p)r²/2 ≥ ℓ (non-strict middle step if K(p) = 0). So D(p,r) ⊂ {u > ℓ} is connected
and contains p, hence D(p,r) ⊂ U. ∎

**Lemma 6.3 (counting deep islands).** For every open G and β ∈ (0,1]:
#{islands U ⊂ G : dep(U) ≥ β} ≤ (2πβ)^{−1}∫_G (K̃ + 2).
*Proof.* Take p_U, r_U from Lemma 6.2. The discs D(p_U, r_U) lie in distinct islands, so they are disjoint and lie in G.
For x ∈ D(p_U, r_U), D(p_U,1) ⊂ D(x,2), so K̃(x) ≥ K(p_U) =: K. In both cases K ≤ 2β (r_U = 1) and K > 2β
(r_U² = 2β/K), πr_U²·max(K, 2β) = 2πβ. Hence ∫_{D(p_U,r_U)} max(K̃, 2β) ≥ 2πβ; sum over U and use max(K̃,2β) ≤ K̃ + 2. ∎

**Lemma 6.4 (Hessian in L²).** For u ∈ 𝒮: K̃(x) ≤ C_0H^{(3)}_u(x) ([PV] Lemma P1, D(y,1) ⊂ D(x,3) for y ∈ D(x,2)), so
∫_G K̃² ≤ C_0²∫_G∫_{D(x,3)}u²(y)dydx ≤ 9πC_0²∫_{G+D(3)}u². With E_L2(R) := {∫_{D(3R)}u² > 100R²}: off E_L2, for every
G ⊂ D(2R), ∫_G K̃ ≤ |G|^{1/2}·30√π C_0R (R ≥ 3). And P(E_L2) ≤ e^{−R/8}: ζ ↦ H^{(3R)}_{u_ζ}(0) is √(21R)-Lipschitz along
ℓ² ([PV] Lemma P2), its median is ≤ (2E H²)^{1/2} = √(18π)R < 7.6R, and (GC′) gives
P(H > 10R) ≤ e^{−(2.4R)²/(42R)} ≤ e^{−R/8}. ∎

### 6.2 Shallow islands: a first-moment (Kac–Rice) bound
Crit_I(G; u) := #{x ∈ G : ∇u(x) = 0, u(x) ∈ I}. Each island U has a maximum point p_U ∈ U, distinct islands give distinct
points, and a shallow island with Ū ⊂ D(R) gives p_U ∈ D(R) with u(p_U) ∈ (ℓ, ℓ+β). So
#{shallow islands with Ū ⊂ D(R)} ≤ Crit_{(ℓ,ℓ+β)}(D(R); u).

**Lemma 6.5.** For β ∈ (0,1]: E Crit_{(ℓ,ℓ+β)}(D(R); F) ≤ C_ℓβR², with C_ℓ := ((|ℓ|+1)² + 1)/10.
*Proof (self-contained upper-bound Kac–Rice).* (i) *A.s. all critical points are non-degenerate:* X := (∂_1F, ∂_2F,
det∇²F): ℝ² → ℝ³ has C¹ paths; ∇F(x) ~ N(0, I/2) is independent of ∇²F(x) (third derivatives of J_0(|·|) vanish at 0);
writing ∇²F(x) via a = tr/2, b = (H_11 − H_22)/2, c = H_12 (independent centred Gaussians, variances ¼, ⅛, ⅛ from
E H_11² = 3/8, E H_11H_22 = E H_12² = 1/8), det = a² − (b² + c²) with b² + c² exponential of mean ¼, so det∇²F(x) has
density ≤ 4. Hence X(x) has density ≤ (1/π)·4 at 0, uniformly in x, and the Bulinskaya lemma (Azaïs–Wschebor, Prop. 6.12;
d = 2 < 3) gives that a.s. X has no zero. (ii) For a C² map with only non-degenerate zeros, the inverse function theorem
gives, for every zero x_0 ∈ D(R) with u(x_0) ∈ I (I open), (πε²)^{−1}∫_{near x_0}1(|∇u| < ε)|det∇²u|1_I(u) → 1. So
Crit_I(D(R)) ≤ liminf_{ε→0}(πε²)^{−1}∫_{D(R)}1(|∇F| < ε)|det∇²F|1_I(F)dx a.s., and by Fatou and independence,
E Crit_I ≤ liminf (πε²)^{−1}·πR²·P(|∇F(0)| < ε)·E[|det H|1(−tr H ∈ I)] ≤ R²E[(a² + b² + c²)1(F(0) ∈ I)]
(P(|∇F| < ε) = 1 − e^{−ε²} ≤ ε²; F(0) = −tr H = −2a ~ N(0,1)). The last expectation is
≤ E[(F(0)²/4)1(F(0) ∈ I)] + ¼P(F(0) ∈ I) ≤ |I|((|ℓ|+1)²/4 + ¼)/√(2π) ≤ C_ℓ|I| for I = (ℓ, ℓ+β). ∎
*Measurability.* The set of ζ for which u_ζ has a degenerate critical point in D̄(n) is closed in the C³(D̄(n)) topology
(compactness), hence Borel. Off it, {Crit_I(D(R); u_ζ) ≥ k} is relatively open (non-degenerate critical points persist
under C²-small perturbations, with continuous values). So Crit_I is Borel on a Borel set of full measure.

### 6.3 Parameters and exceptional sets (all Borel)
Given ε, take β := ε/(2^{10}C_ℓ) and fix m := 3. Let θ ∈ (0, ½] be the largest number with
(P1) θ(k_0 + 1 + 2C_7 + 10C_0²K/β) ≤ ε/16, (P2) C_*θ^{3/4}β^{−1/2} ≤ ε/16,
where K = K(θ) := 53 + (294 log(288/θ³))^{1/2}, η = η(θ) := (θ³/(288C^{sb}_3))^{1/3},
k_0 := C_10 + C_11 log((C_0K + |ℓ|)/η) and C_* := 2C_G + 60C_0 + 8 (C_G = 3100 from Lemma 4.3). Then θ ≥ c_ℓε²/log^{1/2}(e/ε). Put δ := θ/2,
α := α_*(δ) ([PV] Prop. 5′) and ρ² := θRα²/(28M_2C_0²), so ρ² ≥ cε⁶R/log^{7/2}(e/ε). Exceptional sets:
- E_nd := E^ℓ_nd(α, δ): P ≤ 3exp(−c_5δ³R/log²(e/δ)) ≤ 3exp(−c′ρ²) (Lemma 4.6);
- E_sh := {Crit_{(ℓ,ℓ+β)}(D(R); u) ≥ εR²/16}: P ≤ 16C_ℓβ/ε = 1/64 (Markov, Lemma 6.5);
- E_sm := {#{i : s^ℓ_A(u;z_i) ≤ η} ≥ θ³R²}: P ≤ 9R²C^{sb}_3η³/(θ³R²) = 1/32 (Markov, Lemma 4.8);
- E_bg := {#{i : sup_{D(z_i,20)}|u| ≥ C_0K} ≥ θ³R²}: P ≤ 1/32 (Markov; per cell, sup_{D(z_i,20)}|u| ≤ C_0H^{(21)}_u(z_i),
  H^{(21)} is √147-Lipschitz with median < 53, so (GC′) gives probability ≤ θ³/288);
- E_L2 (Lemma 6.4), E^ℓ_grid(R) (Lemma 4.3) and E^ℓ_sing.
E := union of these. Then P(E) ≤ ¼ as soon as ρ² ≥ C_1 and R ≥ R_0. **Only the F_− branch is run, and it only needs
P(E) ≤ ¼; this is why Markov bounds suffice here.**

### 6.4 Stability from below
**Proposition 6.6.** Let ζ ∈ Ω_0 ∖ E, f = u_ζ, ‖a‖ ≤ ρ, g = h_a, and ε ≥ ε′_R := C_2R^{−1/6}. Then
N^>_ℓ(R; f+g) ≥ N^>_ℓ(R; f) − εR²/2 and N_ℓ(R; f+g) ≥ N_ℓ(R; f) − εR²/2.
*Proof.* B := B_f ∪ B_g as in §4.3 (|B| < θR²). Bad := {i : s^ℓ_A(f;z_i) ≤ η or sup_{D(z_i,20)}|f| ≥ C_0K}
(|Bad| < 2θ³R²). By Lemma 3.3, every level curve Γ ⊂ D(R−1) of f with d(Γ, z_i) ≥ 2 for all i ∈ B gives a component of
the same type for f + g, injectively and with closure in D(R). So it is enough to bound the islands (resp. level curves)
of f with closure in D(R) that are *not* of this kind. For islands, these are:
1. shallow islands: ≤ Crit_{(ℓ,ℓ+β)}(D(R); f) < εR²/16 (ζ ∉ E_sh);
2. deep islands with Γ := ∂U near a good cell i ∈ B ∖ Bad (d(Γ,z_i) < 2): fix r_i ∈ [2,3] with
   max_{∂D(z_i,r_i)}|f − ℓ| = s^ℓ_A(f;z_i) > η. Either Γ meets ∂D(z_i,r_i): ≤ k_0 such Γ (Lemma 4.7 (ii)–(iii), which
   holds for level curves of both signs). Or Γ ⊂ D(z_i,r_i), so U ⊂ ins(Γ) ⊂ D(z_i,3): by Lemma 6.3 with
   K̃ ≤ C_0√π sup_{D(z_i,6)}|f| ≤ √πC_0²K on D(z_i,3), there are ≤ (9/(2β))(√πC_0²K + 2) ≤ 10C_0²K/β of them. In total
   ≤ θR²(k_0 + 10C_0²K/β) ≤ εR²/16 by (P1);
3. deep islands near i ∈ B ∩ Bad: with L := θ^{−3/4}β^{1/2} (L > C_* by (P2), and L ≤ R/2 for ε ≥ ε′_R), those of
   diameter ≥ L are ≤ 2C_GR²/L = 2C_Gθ^{3/4}β^{−1/2}R² (grid lines, Lemma 4.3); the others lie in
   G_B := ∪_{i∈B∩Bad}D(z_i, L+2) ⊂ D(2R), with |G_B| ≤ 2πθ³R²(L+2)². By Lemmas 6.3 and 6.4 they number
   ≤ (2πβ)^{−1}(2|G_B| + 30√πC_0R|G_B|^{1/2}) ≤ (8θ^{3/2} + 43C_0θ^{3/2}L/β)R² ≤ (8 + 43C_0)θ^{3/4}β^{−1/2}R². Together
   ≤ C_*θ^{3/4}β^{−1/2}R² ≤ εR²/16 by (P2);
4. deep islands with Ū ⊄ D(R−1): those of diameter ≥ L′ := R^{1/3} are ≤ 2C_GR²/L′; the others lie in
   𝒜 := {R−1−L′ < |x| < R} (convexity), and Lemmas 6.3–6.4 give ≤ (2πβ)^{−1}(2|𝒜| + 30√πC_0R|𝒜|^{1/2}) ≤ C R^{5/3}/ε.
   With ε ≥ ε′_R this is ≤ εR²/16.
So N^>_ℓ(R; f+g) ≥ N^>_ℓ(R; f) − 4εR²/16. For N_ℓ = N^< + N^>, the extra pits lost are
≤ θ(k_0+1)R² + C_7(2θ³R²)^{1/3}R^{4/3} + C_BR^{3/2} (good cells: Lemma 4.7, which uses ℓ ≥ 0; bad cells: Lemma 4.4;
layer: Lemma 4.5). This is ≤ εR²/16 + C_BR^{3/2} ≤ εR²/8 by (P1) and ε ≥ ε′_R. ∎

### 6.5 Proof of Theorem 6.1
If ρ² < C_1, or R < R_0, or ε < ε′_R (then ε⁶R ≤ C_2⁶), the bound holds trivially once C is large. Otherwise let
F_− := {X < m_X − εR²} (Borel, Corollary 3.4 and Lemma 2.1). For ζ ∈ F_−, ‖a‖ ≤ ρ and ζ + a ∉ E, Proposition 6.6 at the base
point ζ + a with shift −a gives X(u_{ζ+a}) ≤ X(u_ζ) + εR²/2 < m_X. So F_− + ρB ⊂ {X < m_X} ∪ E, a Borel set of measure
≤ ½ + ¼, and (Lévy′) gives P(F_−) ≤ 2e^{−ρ²/8} ≤ 2exp(−cε⁶R/log^{7/2}(e/ε)). ∎

### 6.6 Small or shallow islands, and the upper tail
- *Small but deep* islands are counted through the disc of Lemma 6.2 (radius ≍ (β/K)^{1/2}) against ∫K̃ — near good cells
  with sup|f| ≤ C_0K, and near the few bad cells and in the boundary layer by Cauchy–Schwarz against ∫_{D(3R)}u² ≤ 100R².
- *Shallow* islands (depth < β ≍ ε) are not localized at all. They are bounded globally by the number of critical points
  with value in (ℓ, ℓ+β), whose mean is ≤ CβR² (Lemma 6.5), and Markov makes the bad event have probability ≤ 1/64.
- **The upper tail is not obtained.** In the F_+ branch the exceptional set enters additively,
  P(F_+) ≤ P(E) + 2e^{−ρ²/8}, so P(E) would have to be exponentially small in R. For E_sh I only have Markov or, with the
  second moment (BMM22 Prop. `p:vb`), Chebyshev bounds P(E_sh) ≲ (β/ε)², which are polynomial in ε and do not decay in R.
  Optimizing β in that route gives Var ≲ R^{34/9} (§5.3), worse than BMM25. The deterministic alternative (a local
  multiplicity bound) is ruled out by L5.

## 7. L5 (the obstruction): VALID — proof

Notation: j := j_{1,2} = 7.01558667…, J_0(j) = 0.30011575… and J_0(j_{1,1}) = −0.40275939…, j_{1,1} = 3.83170597…
(tabulated values: Abramowitz–Stegun, Table 9.5). Facts used: |J_k(r)| ≤ 1 and |J_0^{(k)}(r)| ≤ 1 for all k, r
(integral representations); 0 ≤ J_n(r) ≤ (r/2)^n/n! for 0 ≤ r ≤ n, and J_n > 0 on (0, j_{n,1}) with j_{n,1} > n
(A–S 9.1.62 and 9.5.2). u_n ∈ 𝒮, because J_n(r)cos nθ solves Δv + v = 0. Put δ := 0.1, c := ℓ/J_0(j) > 0.

**(1) sup|u_n| ≤ 1.1c**, since |J_0|, |J_n| ≤ 1.

**(2) max_{2≤|x−z|≤3}|u_n − ℓ| ≥ 0.6c.** Take x = z − (3,0), i.e. r = j − 3 = 4.0156 and θ = 0. Since J_0′ = −J_1,
|J_1′| ≤ 1 and J_1(j_{1,1}) = 0, |J_0(j−3) − J_0(j_{1,1})| ≤ (j − 3 − j_{1,1})²/2 < 0.017, so J_0(j−3) < −0.385. Also
|J_n(j−3)| ≤ 2.01^n/n! < 10^{−10} for n ≥ 20. Hence |u_n(x) − ℓ| ≥ c(0.385 + 0.300) − 10^{−11}c > 0.68c.

**(3) At least n/17 − 2 components of {u_n = ℓ} lie in D(z,2).** For k ∈ ℤ let θ_k := 2πk/n and
B_k := {(r,θ) : |r − j| < δ, |θ − θ_k| < π/n} (polar coordinates).
- *Arcs r = j ± δ:* J_0′(j) = 0, J_0″ = −J_0 + J_1/r, so J_0″(j) = −J_0(j) < −0.300 and J_0″ ≤ −0.200 on [j−δ, j+δ]
  (|J_0‴| ≤ 1). Hence J_0(j ± δ) ≤ J_0(j) − 0.001, and u_n − ℓ ≤ c(−0.001 + |J_n(j±δ)|/10) < 0, as
  |J_n(r)| ≤ 3.56^n/n! < 10^{−7} there.
- *Radial sides θ = θ_k ± π/n:* cos nθ = −1, and u_n − ℓ = c(J_0(r) − J_0(j)) − (c/10)J_n(r) < 0, because J_0 ≤ J_0(j) on
  [j−δ, j+δ] (concave there with J_0′(j) = 0) and J_n(r) > 0 (r < j + δ < 20 < j_{n,1}).
- *Centre p_k = (j, θ_k):* u_n(p_k) − ℓ = (c/10)J_n(j) > 0.
So u_n < ℓ on ∂B_k and u_n(p_k) > ℓ. The component U_k of {u_n > ℓ} containing p_k is connected and disjoint from ∂B_k,
so U_k ⊂ B_k. Its boundary is non-empty, contained in {u_n = ℓ} ∩ B_k. A component C_k of {u_n = ℓ} meeting ∂U_k is
connected, meets B_k and misses ∂B_k, so C_k ⊂ B_k. (This needs no regularity of the level ℓ.)
- *Containment:* for |r − j| ≤ δ, |x − z|² = (r − j)² + 4rj sin²(θ/2) < 4 whenever
  |θ| < φ_max := 2 arcsin(((4 − δ²)/(4j(j+δ)))^{1/2}) = 0.28366… So B̄_k ⊂ D(z,2) if |θ_k| + π/n < φ_max, i.e.
  |k| < A := nφ_max/(2π) − ½. Since A < n/2, distinct such k give disjoint boxes, hence distinct C_k. The number of
  integers with |k| < A is 2⌈A⌉ − 1 ≥ 2A − 1 = nφ_max/π − 2 ≥ 0.0902n − 2 ≥ n/17 − 2 (and A > 0 for n ≥ 20). ∎

**Consequence.** In the right-hand side of Lemma 4.7, sup_{D(z,20)}|u_n| + |ℓ| ≤ 1.1c + 0.31c and the annular maximum is
≥ 0.6c. So it is bounded, while the number of island components in D(z,2) is ≥ n/17 − 2 → ∞. No local Bezout bound in
terms of these two quantities holds for islands at ℓ > 0.
**Numerical evidence** (`code_blind_A/l5_check.py`, output `l5_check.out`; mpmath, 30 digits): for
n ∈ {20, 21, 25, 30, 40, 60, 100, 200}, (r/2)^n/n!/10 ≤ 4.4·10^{−9} on the arcs, against the gap
J_0(j) − J_0(j ± 0.1) ≥ 1.49·10^{−3}. Also J_n(j) > 0, |u_n − ℓ|/c = 0.6962 at z − (3,0), and the numbers of boxes inside
D(z,2) are 1, 1, 1, 1, 3, 5, 9, 17, each ≥ n/17 − 2. All checks OK.

## 8. L4 (rectangles; BMM22's counts): NOT RECONSTRUCTED as stated; VALID for N_ES at ℓ ≤ 0 and for N_LS at ℓ = 0

**Identification of the counts.** Let D be an open rectangle centred at 0. A.s. ℓ is a regular value (Lemma 2.1). The
components of {F ≥ ℓ} contained in RD are the closures of the islands U with Ū ⊂ RD (Lemma 3.1(e)), and the components
of {F = ℓ} contained in RD are the level curves Γ ⊂ RD. BMM22 (line 321 of the TeX) counts components that meet RD but
not ∂(RD), which is the same as being contained in RD. So N_ES(RD,ℓ) = N^>_ℓ(RD) and N_LS(RD,ℓ) = N_ℓ(RD) a.s.

**Transfer of §4 to rectangles.** Everything in §4 (and [PV]) uses about D(R) only: (a) convexity
(ins Γ ⊂ conv Γ ⊂ D(R)); (b) D(R) ⊂ D(R′) with R′ ≍ R, for the net, the grid lines |k| < R′ and the L² events;
(c) the shrunken domain D(R−1), with the 1-neighbourhood of a curve in it contained in D(R); and (d) the boundary layer
D(R) ∖ D(R−1−L), of area ≲ RL. For RD use (RD)⊖1 := {x : D(x,1) ⊂ RD} (a rectangle) for (c), the layer
RD ∖ (RD)⊖(1+L), of area ≤ |∂(RD)|(1+L) ≍ RL, for (d), and R′ := diam(D)R for (b). The proofs go through verbatim, with
constants depending on D. Hence:
- **N_ES(RD, ℓ) for ℓ ≤ 0:** islands at ℓ ≤ 0 are pits of −F at −ℓ ≥ 0, so Theorem 4.12 and Corollary 4.13 give
  Var ≤ C_γR^{10/3+γ}, and also concentration ε^{3+γ};
- **N_LS(RD, 0):** the nodal count; [PV] transfers in the same way;
- **N_ES(RD, ℓ) for ℓ > 0, and N_LS(RD, ℓ) for ℓ ≠ 0:** this is exactly the missing case (II) of §5, so NOT RECONSTRUCTED.

**Check of BMM22.** Corollary `c:Variance RPW` (TeX read in /tmp; arXiv:1908.10708) says: "Let f be the Random Plane
Wave and let D ⊂ ℝ² be an open rectangle centred at the origin. If ℓ ∈ (−∞,0) ∪ (0,0.87) ∪ [1,∞) then (N_ES(D_R,ℓ))_{R≥0}
has fluctuations of order at least R^{3/2} and hence variance of order at least R³. If |ℓ| ≥ 1 then (N_LS(D_R,ℓ))_{R≥0}
has fluctuations of order at least R^{3/2} …". So the level ranges in L4 match. Here D_R = RD, f satisfies their
Assumption `a:minimal` (the RPW is their main example), and "fluctuations of order at least u_R" (Definition
`d:fluctuations`, for every sequence R_n → ∞) gives Var ≥ cR³ for all R ≥ R_0 (if not, a sequence with Var/R³ → 0 would
contradict the definition along that sequence). The input is the Dini-derivative condition on c_ES, c_LS, verified in
Beliaev–McAuley–Muirhead "smoothness" (their Prop. 2.20), which I did not re-check.

**Verdict on L4.** Combined: **cR³ ≤ Var N_ES(RD,ℓ) ≤ C_γR^{10/3+γ} for ℓ < 0 (R ≥ R_0): VALID** (upper bound proved here,
lower bound cited from BMM22). For N_ES at ℓ ∈ (0, 0.87) ∪ [1,∞) and N_LS at |ℓ| ≥ 1 the lower bound is BMM22's, but my
upper bound is missing, so these are NOT RECONSTRUCTED. The general L4 upper bound is NOT RECONSTRUCTED for ℓ > 0 (N_ES)
and ℓ ≠ 0 (N_LS).

## 9. L6 (literature): NEW AS FAR AS WE CAN TELL — for the parts proved here

Searches (2026-12-21): two web searches ("random plane wave" + excursion set / level set components + variance upper
bound / exponential concentration + non-zero level, 2025–2026), the arXiv API (rate-limited, no usable result), and the
introductions and bibliographies of the papers below, whose sources I read in /tmp: BMM22 (1908.10708, TeX), BMM25
(2303.07823, TeX and current HTML version), Priya (2012.10302, TeX), McAuley (2601.04002, TeX), Gass–Stecconi
(2305.17586, TeX), Rivera–Vanneuville (1711.05009, text) and Beliaev–Muirhead–Rivera (1811.08169, text).
- **BMM25** (TeX label `t:vub` and the corollary after it; Corollary 1.12(2) in arXiv v1) proves
  Var N_⋆(R) ≤ cR^{(3d+1)/2} = cR^{7/2} for the monochromatic
  wave at every level, ⋆ ∈ {ES, LS}. It states that this improves the previous nodal bound cR^{4−1/8} of Priya "and
  moreover is valid at all levels", and that Priya's proof "does not extend to general levels/fields". It has no
  concentration at speed R.
- **Priya** proves exponential concentration (ε^{16} at speed R) for the *nodal* component count only (ℓ = 0).
- **Rivera–Vanneuville 2019** and **Beliaev–Muirhead–Rivera 2020** (the "weaker concentration bounds" BMM25 cites):
  lower concentration for counts. Exponential speed needs Gaussian or exponential decay of κ; under |κ(x)| ≤ C|x|^{−α}
  they give only P(N ≤ (c − ε)s²) ≤ Cs^{4−α+δ}, which is trivial for the RPW (α = ½).
- **BMM22** gives lower bounds only (fluctuations ≥ R^{3/2} for the RPW, Corollary 2.17).
- **McAuley (2601.04002)**, "Limit theorems for non-local functionals of smooth Gaussian fields via
  quasi-association": it assumes K̃(x) = sup_{|y−x|≤1}|K(y)| integrable, which excludes the RPW (|J_0(r)| ≍ r^{−1/2}).
- **Gass–Stecconi** (moments of critical points and nodal volumes) explicitly exclude the Berry random wave.
- The problem sheet states that at ℓ ≠ 0 BMM25 "remains the best upper bound".
**Verdict on L6:** I found no prior variance bound below R^{7/2} and no prior concentration at speed R for N_ℓ, N_ES or
N_LS of the RPW at any ℓ ≠ 0. So it is **NEW AS FAR AS WE CAN TELL**. The new results proved here at ℓ ≠ 0 are:
- N^<_ℓ (ℓ > 0) and N_ES(·, ℓ) = N^>_ℓ (ℓ < 0), with two-sided concentration ε^{3+γ} and variance R^{10/3+γ};
- the lower tail of N^>_ℓ and N_ℓ at speed R, with power ε⁶.

## 10. Answers to the brief's questions

**Where does the proof of L1 use ℓ ≥ 0? Does it work for islands at ℓ > 0?** It is used in exactly one place:
Lemma 4.1, the Faber–Krahn bound λ_1(V) ≤ 1 for a pit. There w = ℓ − u satisfies −Δw = w − ℓ ≤ w, and the inequality
is ℓ∫v_δ ≥ 0. Everything that counts components by area inherits this: the a.s. bound N^< ≤ 0.18R² (Corollary 4.2), the
small-component parts of Lemmas 4.4 and 4.5, and step (i) of the local Bezout Lemma 4.7 (at most one pit inside a disc of
radius 3). For islands at ℓ > 0 the equation is −Δv = v + ℓ with v = u − ℓ, there is no area bound, and islands can be
arbitrarily small and numerous. Step (i) of Lemma 4.7 is then false: L5 gives functions with bounded sup and annular
maximum and ≥ n/17 − 2 islands in D(z,2). So the multiplicity Proposition 4.11 fails for islands, and the argument does
**not** carry over. The other steps (grid/Jensen, the exceptional set E_nd, small-ball, Lemma 3.3 stability, Lévy) do
carry over to islands unchanged.

**Islands have no area lower bound. How does the proof of L2 control N^>_ℓ and N_ℓ?** It controls them only where the
islands are pits of −F at a non-negative level, i.e. N^>_ℓ for ℓ ≤ 0 (Corollary 4.14), plus N_0 (published). For ℓ > 0
I could **not** control N^>_ℓ, so N_ℓ = N^<_ℓ + N^>_ℓ at ℓ ≠ 0 is also open in my reconstruction (L2: NOT
RECONSTRUCTED). §5.3 isolates what is missing: a Lévy-robust exponential multiplicity bound for islands near ≤ θR² cells
(M_exp), or all moments of the number of critical points in a unit disc (M_mom). The known second moment gives only
R^{34/9}.

**In L3, how are small or shallow islands handled? Is the upper tail obtained?** Fix a depth β ≍ ε.
- *Deep* islands (depth ≥ β), however small, contain a disc of radius min(1, (2β/K)^{1/2}) about their maximum
  (Lemma 6.2). They are counted by (2πβ)^{−1}∫(K̃ + 2) (Lemma 6.3): via sup|f| on good cells, and via Cauchy–Schwarz
  with ∫_{D(3R)}u² ≤ 100R² near bad cells and in the boundary layer.
- *Shallow* islands (depth < β) are counted globally by critical points with value in (ℓ, ℓ+β). Their mean is ≤ CβR²
  (Lemma 6.5, a self-contained Kac–Rice upper bound), and Markov makes the bad event have probability ≤ 1/64. This is
  allowed because the lower tail uses only the F_− branch of the Lévy argument, which needs only P(E) ≤ ¼.
- The resulting power is **ε⁶/log^{7/2}(e/ε)**, better than the claimed ε⁸/log⁴.
- **The upper tail is not obtained**: the F_+ branch needs P(E) exponentially small in R, and nothing I have makes the
  shallow-island event, or a multiplicity event, that small.

## 11. Inputs not re-derived here
- [PV] items used verbatim (listed in §2), as published, audited and blind-reconstructed input.
- Faber–Krahn (Chavel), Bulinskaya (Azaïs–Wschebor), and tabulated Bessel values and zero bounds (Abramowitz–Stegun).
- For L4, the BMM22 lower bound and the Dini-derivative input from their earlier paper. I checked the statement and the
  level ranges, not the proof.
