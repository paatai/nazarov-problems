# Target centers-mean-width — centers of a convex body and natural sizes (problem N121 = catalogue item P139-Q3)

Status: literature verdict PARTIALLY SOLVED (catalog/openness/D_convex.md, P139-Q3 block; OPEN_STATUS.md). Note written
2026-12-07 by the note-writer (who is also constructor A). Claim tags: [proved] (pointer to a written proof; audit pending
unless stated), [conditional on X], [numerical], [failed], [to prove], [open].

**Headline of this note.** The sub-question proposed by the openness check (sharp constant for the mean-width normalization,
d ≥ 3) is *not open modulo the 2026 preprint MRTY*: since the mean width is at least γ_d times the diameter, with equality for
segments, and the extremal bodies of MRTY degenerate to segments, the sharp constant is D_d/γ_d (see §4, O1). The attack is
therefore redirected to the genuinely open part of P139-Q3 that the source names explicitly: *other pairs of distinguished
points*. We fix the pairs (Steiner point, centroid) and (Steiner point, boundary centroid) with the width normalization (§2, Q3).

## 1. Source (verbatim)
F. Nazarov, D. Ryabogin, V. Yaskin (NRY), *On the maximal distance between the centers of mass of a planar convex body and its
boundary*, Discrete Comput. Geom. 73 (2025), no. 4, 1016–1036, DOI 10.1007/s00454-024-00650-0, arXiv:2305.15646 (TeX source
`data/src/P139/Paper.tex`).

§1 Introduction, p. 1:
> Let $\Omega$ be a compact convex set with non-empty interior in ${\mathbb R^d}$, $d\ge 2$. How far apart can the centers of mass
> $c(\Omega)$ and $c(\partial\Omega)$ of the body $\Omega$ and its boundary $\partial\Omega$ be relative to some natural linear size of
> $\Omega$? This question was posed in [CFG, A25, page 36] and still remains mostly unresolved. In this article we consider the case
> when $d=2$ and the "size" is the width $w_{\Omega}(\theta)$ of $\Omega$ in some fixed direction $\theta$.

§"Concluding remarks", p. 18:
> One can also consider other pairs of distinguished points and other notions of "linear size" of a convex body. In [E] and [S],
> for instance, a sharp upper bound for the distance between the center of mass and the circumcenter of a planar convex body was
> found in terms of the diameter and the circumradius respectively. However, as far as we know, many natural questions in this area
> still remain open even in dimension $2$.

[CFG] = H. T. Croft, K. J. Falconer, R. K. Guy, *Unsolved Problems in Geometry*, Springer 1991, Problem A25, p. 36.
[E] = H. G. Eggleston, Compositio Math. 21 (1969) 125–136. [S] = P. R. Scott, Quart. J. Math. Oxford (2) 40 (1989) 111–117.

Openness check (catalog/openness/D_convex.md, P139-Q3): "precision=vague as posed, but the mean-width case for d ≥ 3 is precise
[...] key difficulty=mean width is not compatible with needle localization; suggested angle=test thin cones and double cones as
extremizers for the mean-width normalization in R³."

## 2. Precise statements (notation, fixed interpretation)
A *convex body* is a compact convex K ⊂ ℝ^d with nonempty interior, d ≥ 2. σ = normalized rotation-invariant probability on
S^{d−1}; h_K(u) = max_{x∈K}⟨x,u⟩.
- c(K) = |K|^{-1}∫_K x dx (centroid); c(∂K) = |∂K|^{-1}∫_{∂K} x dH^{d−1}(x) (boundary centroid).
- s(K) = d∫_{S^{d−1}} h_K(u) u dσ(u) (Steiner point). Equivalently s(K) = ∫ x_K(v) dσ(v), x_K(v) the (a.e. unique) point of K
  with outer normal v; for a polytope s(P) = Σ_vertices (external angle at v)·v.
- w_K(u) = h_K(u) + h_K(−u) (width); w̄(K) = ∫ w_K dσ = 2∫ h_K dσ (mean width); diam K; R(K) circumradius; w_min(K) = min_u w_K(u).
- γ_d := ∫_{S^{d−1}} |u_1| dσ(u) = Γ(d/2)/(√π Γ((d+1)/2)) = w̄(segment of length 1); γ_2 = 2/π, γ_3 = 1/2, γ_d ~ √(2/(πd)).
- D_d := max over affine ℓ ≥ 0, ℓ ≢ 0 on [0,1] of I_2/I_1 − I_1/I_0, I_j = ∫_0^1 t^j ℓ(t)^{d−2} dt (MTY constant).

*Fixed interpretation of "size".* A size is a functional F > 0 on convex bodies, invariant under rigid motions and positively
1-homogeneous; the constant is C_F(d) := sup_K |c(K) − c(∂K)|/F(K) (C_F = ∞ allowed: "no bound").

Sub-questions fixed for this target:
- **Q1 (mean width, the openness check's precise case).** Determine M_d := sup_K |c(K) − c(∂K)| / w̄(K), d ≥ 3.
- **Q2 (order in d).** Asymptotics of M_d as d → ∞.
- **Q3 (other pairs of centers, width normalization) — main attack.** Determine
  S_d := sup_{K,u} ⟨s(K) − c(K), u⟩ / w_K(u) and B_d := sup_{K,u} ⟨s(K) − c(∂K), u⟩ / w_K(u).
  (K ↦ −K shows these equal the suprema of the absolute values.)
- Q4 (stated, not attacked): diameter / mean-width normalizations of the pairs in Q3; centroid versus circumcenter in ℝ^d.

## 3. Known results (with sources; key ones re-checked)
- NRY (refereed), d = 2: |⟨c(∂K) − c(K), θ⟩| ≤ w_K(θ)/6, |c(∂K) − c(K)| ≤ diam K/6 ≤ length(∂K)/12; all sharp (thin isosceles
  triangles, §2 of NRY). Re-checked: the triangle computation in Paper.tex lines 104–130.
- MRTY = Myroshnychenko, Ryabogin, Tatarko, Yaskin, *The sharp bound on the distance between the centers of mass of a convex body
  and its boundary*, arXiv:2611.11635 (Nov 2026, **unrefereed**). Thm 1.1: for every convex body K ⊂ ℝ^n, n ≥ 2, and u ∈ S^{n−1},
  |⟨c(∂K) − c(K), u⟩| ≤ D_n w_K(u), hence |c(∂K) − c(K)| ≤ D_n diam K; D_n optimal in both. Sharpness family (§3):
  K_ε = {(t,y,z) ∈ ℝ×ℝ^{n−2}×ℝ : 0 ≤ t ≤ 1, ‖y‖_∞ ≤ εℓ(t), 0 ≤ z ≤ ε²t}, ℓ a maximizer in the definition of D_n.
  Proof: chord decomposition + Cauchy-type formula for c(∂K) + KLS localization with weights ℓ^{n−2} + one-dimensional
  comparison (Prop. 4.5). Read in full by the note-writer (source /tmp/attr/src/2611.11635/); no error found on reading; the
  sharpness computation re-derived (constructor_A.md §1).
- MTY = Myroshnychenko, Tatarko, Yaskin, Math. Ann. 390 (2024) 1155–1169: D_n is sharp for |P_H c(K) − c(P_H K)| ≤ D_n w_K(u);
  D_2 = 1/6, D_3 = 1 − √(2/3) ≈ 0.183503, D_n increasing, D_n → 0.2016… (values re-computed, constructor_A.md §1).
- Minkowski–Radon: if K ⊂ {0 ≤ ⟨x,u⟩ ≤ w} touches both planes then w/(d+1) ≤ ⟨c(K),u⟩ ≤ dw/(d+1) (equality: cones).
- Eggleston [E], Scott [S]: sharp planar bounds for |c(K) − circumcenter| via diameter, resp. circumradius (constants not
  re-checked here).
- Steiner point: continuous in the Hausdorff metric, Minkowski additive, equivariant under rigid motions (not under affine maps),
  s(K) ∈ relint K (Schneider, *Convex Bodies*, 2nd ed., §1.7 and §5.4).
- Openness-check remarks (unaudited): circumradius constant 2D_d; no bound in terms of surface area or volume for d ≥ 3.

## 4. Case split / what is settled
- **O1 (Q1 reduced; constructor A).** w̄ is monotone under inclusion and every K contains a segment of length diam K, so
  w̄(K) ≥ γ_d diam K. With MRTY: |c − c_∂| ≤ D_d diam ≤ (D_d/γ_d) w̄. The MRTY bodies K_ε converge to a unit segment, so
  w̄(K_ε) → γ_d and |c − c_∂| → D_d. Hence **M_d = D_d/γ_d**, i.e. M_2 = π/12, **M_3 = 2D_3 = 2 − (2/3)√6 ≈ 0.367007**, and
  M_d ~ D_∞ √(πd/2). The lower bound M_d ≥ D_d/γ_d is unconditional; the upper bound rests on MRTY (unrefereed).
  Unconditionally M_d ≍ √d: (1/6)/γ_d ≤ M_d ≤ (d/(d+1))/γ_d. Thin cones give only 1/6 in ℝ³, double cones less.
- O2 (other sizes): circumradius, L^p-means of the width (p > −1) reduce in the same way; minimal width, inradius, V_k (k ≥ 2),
  surface area^{1/(d−1)} (for d ≥ 3; for d = 2 the sharp perimeter bound |c − c_∂| ≤ perimeter/12 of NRY holds), volume^{1/d},
  L^p-means with p ≤ −1 admit no bound.
- **Q3 split.** (a) d = 2: S_2, B_2. (b) d ≥ 3: lower bounds by explicit families; upper bounds.
  (Outcome, see §6: S_d = (d−1)/d settled for all d (C8); B_2 = 1/2 (C6); B_d for d ≥ 3 open (C9).)

## 5. Forbidden / false routes
- "Cones or double cones are extremal for the mean width in ℝ³": false (ratio 1/6 and ≤ 1/6, versus 2D_3 ≈ 0.367).
- "Mean width needs a new localization": unnecessary; w̄ ≥ γ_d diam reduces Q1 to the diameter case.
- Bounds of |c − c_∂| by w_min, inradius, V_k (k ≥ 2), volume (area for d = 2) and, for d ≥ 3, surface area: impossible (needles).
- Steiner point: it does not commute with orthogonal projections (s(P_E K) ≠ P_E s(K) in general: wide triangles) and is not
  affine equivariant; do not normalize by affine maps.
- For d ≥ 3 in Q3, the planar centroid step c_x ≥ x_0/2 does not extend as c_x ≥ T/2 (T = largest peak time of the widths of
  the cross-sections): the wedges (constructor_A.md §5) have T = 1 and c_x → 1/d. Bounds on s − c from the set of growing
  directions alone are not sharp; the sharp proof combines it with the decay rate (T − t)^{d−2} of the section volume.
  [Corrected 2026-12-07: the earlier wording of this bullet could be read as excluding the route of constructor_A.md §6.]

## 6. Claims ledger
(Updated 2026-12-07 from constructor_A.md; every [proved] item is audit pending.)
- C1 M_d = D_d/γ_d; M_3 = 2 − (2/3)√6 ≈ 0.3670068. Lower bound [proved] (constructor_A.md Lemma A1, Theorem A2(i)); upper bound
  [conditional on MRTY Thm 1.1] (Theorem A2(ii)); unconditional for d = 2 (NRY): M_2 = π/12.
- C2 (1/6)/γ_d ≤ M_d ≤ (d/(d+1))/γ_d [proved] (Proposition A3); M_d/√d → D_∞√(π/2) ≈ 0.25269 [conditional on MRTY and on
  D_d → D_∞ (MTY)].
- C3 circumradius 2D_d and L^p-mean widths D_d/γ_{d,p} (p > −1): lower bounds [proved], upper bounds [conditional on MRTY]
  (Proposition A4(a),(b)); no bound for the sizes listed in O2 [proved] (Proposition A4(c), thin cones).
- C4 mean-width ratio limits in ℝ³ [proved] (Proposition A5): thin cone 1/6, thin double cone |2β−1|/6, centrally symmetric
  bodies 0, thin tetrahedron 1/3, MRTY family 2D_3.
- C5 Steiner cross-section formula [proved] (Theorem B1; antipodal pairing Lemma B1''); [numerical] check to 9 digits.
- C6 S_2 = B_2 = 1/2 [proved] (Theorem B2), not attained; sharp by the trapezoids T_{H,δ}.
- C7 d ≥ 3: S_d ≥ (d−1)/d and B_d ≥ (2d−3)/(2d−2) [proved] (Proposition B3, wedges).
- C8 **S_d = (d−1)/d for every d ≥ 2** [proved] (Lemma B5 + Theorem B6): |⟨s(K) − c(K),u⟩| < ((d−1)/d) w_K(u), sharp, not attained;
  refined: s at relative position ≤ (1+T)/2 and c at relative position ≥ T/d, T = largest peak time of the section widths.
- C9 B_d for d ≥ 3 [open]: (2d−3)/(2d−2) ≤ B_d ≤ 1 [proved]; B_d ≤ (d−1)/d + D_d [conditional on MRTY Thm 1.1] (Proposition B7; B_3 ≤ 5/3 − √(2/3) = 0.8501701),
  so 0.75 ≤ B_3 < 0.8502. Conjecture B_d = (2d−3)/(2d−2) reduces [proved] (Lemma B8) to the missing lemma MLB: T = 1 ⟹
  ⟨c(∂K), e_1⟩ ≥ 1/(2(d−1)); MLB [open], true for d = 2, tight on wedges, [numerical] support in ℝ³ (constructor_A.md §7).
- C10 Q4 (diameter / mean-width normalizations of the Steiner pairs; centroid versus circumcenter in ℝ^d) [open], not attacked.

## Fixes after the hostile audit (2026-12-07 09:48 PT)
- F1: the "no bound by surface area^{1/(d−1)}" statement (O2, §5, Proposition A4(c)) holds only for d ≥ 3; for d = 2 the perimeter bound
  |c − c_∂| ≤ perimeter/12 (NRY, refereed) is sharp.
- F2: Proposition B7 gives B_d ≤ (d−1)/d + D_d for the supremum (strict only for each body); B_3 ≤ 5/3 − √(2/3) = 0.8501701 < 0.8502
  (conditional on MRTY Thm 1.1, width form); "B_3 < 0.85017" is not proved.
- F3 (cosmetic): B3 numerical line should read 0.5850, 0.6584, 0.66584, 0.666584, 0.6666584, 0.6666658 for k = 10,…,10^6; 0.749239 → 0.749238.

