Curated by Paata Ivanisvili

# N162, B14 and B15: hostile audit

Texts in `n162_B1415_audit_version/`: constructor_B14.md (md5 931eadec…), constructor_B15.md (md5 27b75b61…); used: B9–B13 and the errata in the same folder (md5 compared).
Started Wednesday 30 December 2026, 15:54 PT. STATUS: COMPLETE (16:38 PT).

## 0. Verdicts

| Statement | Verdict |
|---|---|
| B14, Lemma 1 (farthest points are tips) | **VALID** |
| **B14, Theorem** (one full continuum K; every Leja sequence whose first point is a farthest point for any origin, or lies in a residual subset of ∂K, loses e^{−F(n)} infinitely often) | **VALID** |
| B14, Supplement (the same with n^{−A} and bounded turning ≤ A²/c) | **VALID** |
| B15, Section 1 (wedge teeth: Lemmas 3, 4 of B10, Lemma 1 of B14) | **VALID** |
| B15, Section 2 (thick labyrinth, constants independent of the old set) | **VALID** |
| B15, Section 3, Lemma 1 (constant of the boundary curve: max((1+ε)C_G+ε, C_*(p))) | **VALID** |
| **B15, Theorem** (for every A one closed quasidisc with a constant C(A); every such Leja sequence loses n^{−A} infinitely often) | **VALID** |

No false statement and no gap was found. Section 2 lists seven cosmetic completions with exact text (three of them, 1, 2 and 3, add a missing line of proof in B15). The verdicts are relative to B9–B13 and the errata (audited before) and to the computer-assisted inequality (F2) of B10, which I certified earlier. The main theorem of B14 rests on B12, so it inherits the two fixes of my last report (fix 1: index in B12; fix 2: Lemma 3 of B11); the supplement of B14 and all of B15 rest on B13 and do not need them.

## 1. Table: step, what I checked, result

**B14**

| Step | What I checked | Result |
|---|---|---|
| (1.1) | \|z−R_0\| ≥ Re(n̄(z−R_0)) = \|b−R_0\|+Re(n̄(z−b)); b ≠ R_0; b ∈ ∂K_h, because D is subharmonic and has no local maximum in the interior | ok |
| (1.2) | Koebe in B_𝓏(𝓏_b,m/20) ⊂ collar {\|Re 𝓏\| ≤ m/5}: z(𝓏_b+h)−b = ω(h+O(\|h\|²/m)), absolute constant; h = −a is admissible at every point of ∂K_h | ok |
| Lemma 1 (i), (ii) | the admissible h: s±2πi (neighbour tips), s (own tip), ±i, h_1, h_2 (two tips); a is a convex combination of h_1, h_2; the root of a tooth (s = a, y = 2πl) belongs to (i) | ok for m ≥ C_aa² |
| every tip as first point | B10 Lemma 4 (B3), B12 Prop. 5′, 6′, B13 Prop. 3 use of x_0 only that it is a visited tip; n = N+pM−1 counts N tips (x_0 included) and pM−1 second visits, so it is the same number for all x_0 ∈ 𝒯_j; if the tip next to 0 is x_0 itself, take k = 0 | ok |
| Claim | negation gives ≥ 2θ_j‖w‖ > 0 in the limit; farthest points: centres bounded (limit centre) or → ∞ (limit direction, \|z−R_ν\|−\|R_ν\| → Re(ē_0z)); maxima over G_j are maxima over Ĝ_j; then Lemma 1 | ok |
| further condition | on the ray from the tip in the direction of the tooth dist(z,Ĝ_j) = \|z−x\| near x; the rest of the curve has a positive distance from Ĝ_j; 𝒯_j finite | ok |
| (a) | 𝓕(K) ⊂ ∂K ⊂ K_∞, 𝓕(K) ⊂ 𝓕(K_∞); distance of K_∞ from G_j ≤ 2η_{j+1} ≤ 3η_{j+1} | ok |
| (b) | z_0 is in the unbounded component of ℂ∖G_j, so z_0 ∉ Ĝ_j; tip τ with \|τ−x\| < ε/2; k ∈ K_∞, z_τ ∉ K, both in B(τ,3η_{j+1}); boundary point y on [k,z_τ]; Baire in the compact space ∂K | ok |

**B15**

| Step | What I checked | Result |
|---|---|---|
| 1.1 | wedges disjoint if θ_0a < π; 1−e^{−s} ≤ \|e^𝓏−1\| ≤ min(2,2s); K^a ∪ wedges is a closed Jordan domain (every wedge is attached along a segment of ∂K^a) | ok |
| 1.2 | part of a wedge of depth ≤ s ⊂ B_𝓏(2πil,2s); Beurling with the axis of the wedge; points of K_h outside the discs D_l(1) have depth ≥ 0.99, so V = u+log\|q−1\| ≥ −C_a there | ok, C_0 depends neither on a nor on θ_0 |
| 1.3, (3.2), Case D | \|e^w−1\| ≤ e\|w\| gives V−log\|𝓏−2πil\| ≤ 1 at z_0; the rest does not see the shape of the teeth | ok |
| 1.3, Case C | u^* ≥ 0 on the wedges, hence on the comb with segments, so B10 Lemma 2 applies unchanged; \|∇g\| ≤ C(a) with C(a) independent of θ_0 [(3.2) and C_0 are absolute]; three sub-cases; limit at a tip in C¹ | ok |
| 1.3, Case B | \|∇u(z_1)\| ≤ 2A/a (Harnack), Taylor: u_x(z_1) ≤ −(1−3η−2θ_0)A/(2a); derivative along [z_0,0] ≤ s_0(−1/4+3θ_0)A/a < 0 | ok |
| 1.4 | side of a wedge, body, tip; \|sinψ\| ≤ C_a/m, cosψ ≥ −C_aa/m, so ψ is near 0, not near π | ok |
| 2.1 | conditions for C_2, D_max, s, s_1, ρ_0 at points near 𝒪: only \|z\| ≥ 2, \|arg z\| ≥ π/3 is used, sums over the sites are ≤ C(p)\|c\|/\|z\| | ok, functions of p alone |
| 2.1, T | sides of T_s and T_λ orthogonal; layers disjoint (ρ_1 ≪ log X); T in the 2ρ_1ϱ-neighbourhood of the thin skeleton | ok |
| 2.2 | exterior angles at the junction: π/2−θ_0(1.01+ρ_1) (wedge), π/2+ρ_1 (half-plane), up to o(1) for ϱ → 0; exterior angles of 𝒪: 2π−2arctanθ_0 (tips), π/2+arctanθ_0 (roots) | ok, all ≥ π/2−2θ_0 |
| 2.3 | dist(z,K_0) < ρ_0ϱ/2 ⟹ z ∈ V of the thin skeleton; sin(π/4−1/100) = 0.7000005 > 0.7 | ok |
| 3, model curve | two sides of ∂T at relative distance ≥ cρ_1 unless they meet at a corner; opposite sides of W: r ≥ c_aθ_0·max(…) | ok, C_* ≤ C_a/(θ_0ρ_1) |
| 3, ∂K_0 | (α), (β), (γ); I = (I′∖(∂𝒪∩T)) ∪ J_2 or a part of J_2; C_Gr+5C_G+5 ≤ ((1+ε)C_G+ε)r for r ≥ 30/ε | ok |
| 3, ∂K_h | Φ is a homeomorphism (∂K_h is a graph over Im 𝓏); (a) absolute; (b) harmonic measure ≥ c_a against Beurling; (c) M after ε, C_0 | ok |
| 4 | C_{j+1}+1 ≤ max((1+ε_j)(C_j+1), C_*+1), ∏(1+2^{−j}) = 2.38 < e; normal family of quasiconformal maps; arcs converge | ok |

## 2. Issues (fatal / to be fixed / cosmetic) with the exact text of every fix

**Fatal: none. To be fixed: none.** No statement in B14 or B15 was found to be false. The following completions are cosmetic: the facts are true and used, but a line is missing.

**1 (B15, Lemma 1 and Section 4: density of the tips).** Part (b) of [B14], Section 2, needs (2.1) of [B14] for every G_j. Lemma 1 of B15 does not list it. *Exact text, new item in Lemma 1:*
> (iv) every point of ∂G̃ has a distance ≤ η from a tip of G̃.

 *and in its proof:*
> (iv) Every point of ∂K_h has a 𝓏-distance ≤ a+π+1 from a tip x_{(l)}, and |dz/d𝓏| ≤ 2δ_l ≤ 2N^{−1/2}ϱ(x_{(l)}) on this way by Koebe's theorem and [B10], (2.3). So the distance is ≤ C_aaN^{−1/2}R_out in K_h, and ≤ η in G̃ for large M.

 *In Section 4, after "by Lemma 1 with A+1, ε_j, η_{j+1}":* "(so (2.1) of [B14] holds for G_{j+1}, because η_{j+1} ≤ 2^{−j−3})".

**2 (B15, Section 4: normalization of the maps f_j).** That f_j(∞) = ∞ is possible with a dilatation depending on C_b only needs an argument. *Exact text (after "By Ahlfors' theorem"):*
> there is a quasiconformal map F of the sphere with F(𝔻) = int G_j, F(0) = 0, whose dilatation is bounded in terms of C_b. Let q := F^{−1}(∞), |q| > 1; if q = ∞, put f_j := F. For ζ_1, ζ_2 ∈ ∂𝔻 the cross-ratio |F(ζ_1)−0||F(ζ_2)−∞|/(|F(ζ_2)−0||F(ζ_1)−∞|) = |F(ζ_1)|/|F(ζ_2)| lies in [1/3,3]. Quasiconformal maps of the sphere distort cross-ratios in a controlled way, so |ζ_2−q|/|ζ_1−q| ≤ C(C_b); with ζ_1 = q/|q|, ζ_2 = −ζ_1 we get |q| ≥ 1+c(C_b). So there is a quasiconformal map h of the sphere with h = id on 𝔻, h(∞) = q, whose dilatation is bounded in terms of C_b. Put f_j := F∘h.

**3 (B15, Section 3, model curve: "The remaining case is similar").** *Exact text:*
> Let a_1 ∈ ∂T∖W, a_2 ∈ ∂W∖T. The closures of ∂T∖W and ∂W∖T meet only in the two points q_± where ∂W crosses ∂T, and there both angles between them are ≥ π/2−2θ_0; W runs through a compact family, and the picture near −3 does not depend on M. So there is c_2 = c_2(p) ∈ (0,1) such that r < c_2 implies |a_1−q|, |a_2−q| ≤ r/c_2 for one q ∈ {q_±}, and then the arc through q has a diameter ≤ C_*r. If r ≥ c_2, then |a_2+3| ≤ r+5, and the arc which contains a part of ∂T∖W and the segment from q_+ or q_− to a_2 has a diameter ≤ |a_2+3|+10 ≤ (1+15/c_2)r.

**4 (B15, 1.1).** Add "θ_0a ≤ 1" to the choice of θ_0 (the wedges must be disjoint; it is also used in 1.3, Case C, for |2πj−y_0| ≤ 2π).

**5 (B15, Section 3, case (a) for ∂K_h).** Add "(or r ≤ c_at(a_2), by symmetry)"; otherwise the cases (a), (b), (c) do not cover r > c_at(a_1), r ≤ c_at(a_2).

**6 (B14, Section 2 and Lemma 1, for the sets of [B12]).** There M is a function of p. *Exact text:* "By choosing M large in each step (for the sets of [B12]: by choosing p large) we also get (2.1)"; in Lemma 1 "M ≥ M_0 (for [B12]: p ≥ p_0(𝒪))". Only m ≥ C_aa² is used.

**7 (B15, Remark 2; optional addition, own derivation).** The text says that no explicit C(A) is claimed. The proof gives one. *Exact text:*
> The proof gives C(A) ≤ exp(C_aA⁴). By 2.1 and [B12], 1.2, the condition log(1/(3s_1)) ≥ C_{**}, C_{**} ≲ p², is the strongest one, so log(1/ρ_1) ≤ C_ap² with an absolute C_a. In Section 3 all constants which depend on p come from the thickness ρ_1 (two sides of an arc of T, the angle 2ρ_1 at the vertex 0, the junction), so C_*(p) ≤ C_a/ρ_1; and p ≤ C_aA². Hence the exponent of a polynomial bound for the Leja sequences of quasidiscs must be at least c(log C_b)^{1/4} in the worst case.

 (For bounded turning B13 gives the much better C_b^{1/2}, because its arcs may be thin.)

## 3. The points that decide the validity, own derivations

**3.1 Farthest points (B14 Lemma 1, B15 1.4).** The reason in one line: near a boundary point b the set K_h is, up to O(|h|²/m), the image of the comb {Re 𝓏 ≤ −a} ∪ teeth under h ↦ ωh, and the comb has only one supporting half-plane, {Re 𝓏 ≤ 0}, which touches it exactly at the tips. If b maximizes D, K_h lies in the half-plane Re(n̄(z−b)) ≤ 0, so b must be a tip and n = ω/|ω| up to O(1/m). In detail: with z(𝓏_b+h)−b = ω(h+κh²/2+…), |κ| ≤ C_a/m, the two increments h = ±2πi give |sinψ| ≤ C_a/m, and h = −a gives cosψ ≥ −C_aa/m; hence |ψ| ≤ C_a/m, a little better than the text (measured: ≤ 3.12/m). The errors are uniform, because the radius m/20 of univalence is the same at every point of ∂K_h, on every part of the skeleton.
 *No choice of the domain is needed to put all farthest points on one tooth.* For different origins the farthest points lie on different teeth (in my test up to 792 different ones for one set). This does no harm: every tip is admissible as first point, with the same n = N+pM−1, so one number n_j serves all of them.

**3.2 The residual set (B14, Section 2).** Two facts are needed: tips of G_j are 2^{−j}-dense in ∂Ĝ_j, and near every tip of G_j there is a point of ∂K, not only of K. The second one is the delicate point, because K is a hull and a tip of G_j could be swallowed. It is not, because the point z_τ at the distance (5/2)η_{j+1} in front of the tip has a path to ∞ outside the 2η_{j+1}-neighbourhood of Ĝ_j, and K_∞ lies in this neighbourhood. η_{j+1} is chosen after G_j and n_j, and all three conditions (Claim, η_{j+1} ≤ η_j/2, path) are satisfied for all small η_{j+1}. So the choice is consistent.

**3.3 Wedges in place of slits.** The shape of the teeth enters the potential theory of [B10], [B11] only at the following places.

| Place | What is needed | With wedges |
|---|---|---|
| Lemma 3 (a) | E_zlog\|q(W_{T_h})−1\| ≥ −C_a | hitting probability of the part of depth ≤ s is ≤ C_as^{1/2}, integral of log s converges |
| Case C | u^* > 0 on the teeth | u^* ≥ 0 on a larger set, so the comb lemma for segments applies; then a perturbation of size C(a)θ_0s against the margin c_aa^{−9}s |
| Case B, (B1) | u decreases from z_0 to the tip | main term −s_0A/(4a), error 3θ_0s_0A/a |
| (3.2) of B10; Lemma 2 of B11 | log\|q−1\| ≤ log\|𝓏−2πil\|+1 near a tip; log\|q−1\| ≥ −C_a on K_h outside the discs D_l(1) | both true on the wedges |
| B14, Lemma 1 | supporting half-planes | 3.1 |

 In Case C the only danger is that C(a) depends on θ_0. It does not: C(a) comes from the upper bound (3.2) (Harnack chains outside the unit discs around the unvisited tips) and from C_0; both see only the discs D_l(1). So θ_0 = θ_0(a) is absolute, and then m_0 = m_0(a,θ_0) is absolute, too.

**3.4 The thick labyrinth: one second visit fills a site from both sides.** For a thin arc the point c lies on K_h; for the thick arc T_λ the site c is an interior point, and ∂K_h passes it on both sides at a distance ≈ ρ_1|c|. A second node c′ on one side must also close the other side, otherwise a site could be visited twice and the count n = N+pM−1 would be wrong. It does: for z ∈ B(c,s_1|c|) we have |z−c′| ≤ 2s_1|c|, so −log|1−z/c′| ≥ log(1/(3s_1)) ≥ C_{**} on *both* sides, and this gives ℓ ≥ y^*+5 there. The condition is ρ_1 ≪ s_1, true because ρ_1 = ρ_0/16 ≤ s/(5120D_max) and s = s_1/(11D_max^{1/2}). A small labyrinth with thick arcs shows this directly: every site is visited once, on one side only (Section 5, thick labyrinth).

**3.5 Order of the constants (B15).** No circle:

| Constant | depends on |
|---|---|
| P_0, a, then θ_0, then c_4, ε′, c_1, m_0, C_a′, p_0 | absolute |
| p | A |
| C_2, D_max, s_1, s, ρ_0, ρ_1, the shape of T, C_*(p) | p (2.1: not on 𝒪; this is needed, because T enters the definition of 𝒪 and K_0, and because C_* must be the same at all stages) |
| C_b = e(C_*(p)+1) | p, i.e. A |
| r_ε, R_ε, radius of the model picture, then ϱ | ε_j, C_j ≤ C_b, p, G_j, η_{j+1} |
| 𝒪, e_2, e_3, C(p,𝒪), G_*, M_0 | p, G_j, ϱ |
| M, N, m, n_{j+1} | everything before |
| η_{j+2} | G_{j+1}, n_{j+1} |

 M is the last one in every step, and T for larger M only gets more layers near 0; the outer part, the junction and C_* do not change.

**3.6 The constant of the whole boundary (junctions, accumulation point).** For two points at the distance r in the scaled picture of the step (gadget of size 5) exactly one of three things happens. r ≥ 30/ε: the path is the old one, changed only inside a set of diameter 5 ≤ εr/6; this gives the factor 1+ε. r < 30/ε, far from the gadget: the path is the old one, unchanged. r < 30/ε, near the gadget: the old set looks there like one of the model sets W (half-plane, or a wedge with a *fixed* angle), so the constant is C_*(p) and does not see C_G. Two junctions of different stages never interact, because the old gadget is seen from the new one only through W. The junction is uniform exactly because of 1.4: without it the wedge at b_0 could be almost vertical, and then the exterior angle on one side of the spine could be small.
 The recursion C_{j+1}+1 ≤ max((1+2^{−j})(C_j+1), C_*+1) is bounded by e(C_*+1). At the accumulation point of the gadgets nothing new is needed: all ∂G_j have the constant C_b, and this passes to the limit curve, which is a Jordan curve by the compactness of normalized quasiconformal maps.
 *From ∂K_0 to ∂K_h, case (b)*, own version of the claim: in the coordinate Z the point z has the height Re Z ≈ m over the boundary line. If both a_i are farther than m/10 from z in the direction of Im Z, the shadow I_0 of the arc covers the interval of half-length m/20 under z, so ω(z,I_0) ≥ (2/π)arctan(1/20)·(1−o(1)) > 0.03; but I_0 has a diameter ≤ C_*r and a distance ≥ t(z) from z, so ω(z,I_0) ≤ C_a(C_*r/t(z))^{1/2}. Hence t(z) ≤ C_aC_*r. Otherwise z and a_i are at a bounded hyperbolic distance and t(z) ≤ C_at(a_i) ≤ C_ar. ✓.

## 4. The attack points of the task

1. *All farthest points on the same tooth.* Not needed and not claimed: all farthest points are tips, and all tips are admissible with the same n_j (3.1). Checked for bounded centres, centres in K, and directions (centres → ∞).
2. *The residual set.* ✓ (3.2). S′ is a G_δ set, dense in ∂K, and S ⊂ ∂K; the Claim is uniform over all first points in the 3η_{j+1}-neighbourhood of 𝒯_j.
3. *B15, constant of the whole boundary.* ✓ (3.6): junctions uniform by 1.4, C_G multiplied only by 1+ε, accumulation point by compactness. The toy computation gives C_3 ≈ C_4 ≈ C_5.
4. *Wedge teeth in place of slits.* ✓ (3.3): the comb lemma is used only for the segments inside the wedges; θ_0 is chosen after a, and no constant in the choice of a depends on θ_0.
5. *Order of the constants.* ✓ (3.5): no circle; ρ_0, ρ_1, C_* depend on p only.
6. *The author's lists.* B14 (i)–(iv) ✓. B15: (i) ✓ 3.3; (ii) ✓ 3.1; (iii) ✓: near 𝒪 only |z| ≥ 2 and |arg z| ≥ π/3 are used, Σ_cD_c|Y_c| ≤ C(p)s²; (iv), (v) ✓ 3.6; (vi) ✓ with completion 2.
7. *What [B13] needs from K_0, gone through for the thick K_0:* estimates in V (pointwise) ✓; Lemma 7 of [B9] with exterior angles ≥ π/2−1/50 (the exponent log(3/2)/log1.065 = 6.4 < 8 leaves room) ✓; Q, w, collar (only: K_0 connected, connected complement, capacity ≥ 3/4) ✓; H analytic in the interior of T (poles of Y_c at the distance ≈ s|c| ≫ ρ_1|c|) ✓; hitting time and clock ([−3,0] ⊂ K_0) ✓; 0 ∈ K_0 for δ_l ≤ 8|x_{(l)}|/m ✓; corridor free ✓; visited sites closed from both sides ✓ (3.4).
8. *Consistency.* p is fixed over all stages and M ≈ √p·log n_j up to constants, so the example itself shows only polynomial growth; it does not contradict possible positive theorems for a single quasidisc, nor the conditional theorem of B6.

## 5. Numerical tests

Own programs and outputs in `code_n162_B1415_hostile/`. Evidence, not proof.

- *Farthest points* (`farthest.py`; B14 Lemma 1, B15 1.4). Skeletons: a disc with 1, 8, 25, 60 slits attached one after another at random places, given by an exact exterior map; N = 3000 to 12 000 teeth, m = 150 to 600, a = 3 and 6, segments and wedges (θ_0 = 0.01, 0.1). 18 000 trials with random centres (near, inside, far) and random directions: the maximum is a tip in every trial. The direction of the tooth at the extremal tip differs from the extremal direction by at most 3.12/m in all cases. So the bound of 1.4 holds even with C_a/m instead of C_aa/m.
- *Constant of the whole boundary curve* (`turning.py`; B15 Section 3). Toy gadgets with thick arcs, attached to the unit disc and then again and again to the wedge at the rightmost point; exact maximum over all pairs of vertices (800 to 3800 vertices per curve).

| ρ_1 | θ_0 | ratio of consecutive scales | C_1 | C_2 | C_3 | C_4 | C_5 | 2/(θ_0ρ_1) |
|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.1 | 0.1 | 1 | 13.2 | 189.9 | 190.8 | 190.8 | 250 |
| 0.08 | 0.1 | 0.01 | 1 | 13.2 | 222.0 | 222.1 | 222.1 | 250 |
| 0.04 | 0.1 | 0.01 | 1 | 25.8 | 379.7 | 379.9 | 379.9 | 500 |
| 0.04 | 0.05 | 0.001 | 1 | 25.8 | 887.6 | 887.7 | 887.7 | 1000 |

 The constant jumps once (first gadget on a wedge) and then stays, as the bound max((1+ε)C_G+ε, C_*) says. For one gadget on the disc it is ≈ 1.03/ρ_1 to 1.06/ρ_1 and the same for M = 1, 2, 4, 8 layers. *Limit:* straight wedges and circular arcs, i.e. ∂K_0 and not the curves ∂K_h with N teeth; for these see the next item.
- *From ∂K_0 to the toothed curve ∂K_h* (`turning_Kh.py`; Section 3, cases (a)–(c)). K_0 = level domain of a random dendrite with an exact exterior map, N = 150 to 1000 wedges. If the constant of ∂K_0 is small (1.2 to 1.7), the constant of ∂K_h is the one of the comb alone (5.04 to 5.12; comb 5.09 for θ_0 = 0.1). If ∂K_0 dominates (constants 5.2 to 21.7, θ_0 = 0.3), the constant of ∂K_h increases to the one of ∂K_0 from below when m/N → 0 (e.g. 9.4, 13.1, 16.3 against 21.7) and never exceeds it. This agrees with max(C_*, (1+ε)C_0+ε).
- *Comb lemma with wedges* (`domination_wedge.py`; 1.3, Case C). All periodic visited sets with odd period n ≤ 11, hill climbing for n = 24, 60; a = 1, 3, 6; θ_0 = 0, 0.01, 0.1, 0.3: the maximum of |w| over the comb with wedges is always at an unvisited tip. The smallest quotient (gap in log|w|)/(depth s) is 1/(2n), for a single visited tip in the period, i.e. exactly where the lemma allows a small constant (checked separately). For dense mixtures (every 3 consecutive tips contain a visited and an unvisited one; n = 24, a = 3, θ_0 = 0.3, 20 000 random sets) the quotient is ≥ 0.118.
- *True Leja process, τ = 1, wedges on a thick body* (`wedge_leja.cpp`). K_0 = filled ellipse (so the sites are interior points), three wells, wedges with θ_0 = 0, 0.01, 0.1, 0.3; N = 3000, 6000, 12 000; a = 3, 6; −log|w| agrees with Re H−log|q−1| to 3·10^{−9}. The first maximum that is not an unvisited tip has a distance of 17, 48 (47 for a = 6), 120 spacings from the nearest unvisited tip, the same number for all four wedge angles; it lies in a well. *Targeted attack on the local lemma* (all tips visited except 1, 2 or 5 near a well): with one unvisited tip the first failure is at the distance 18, 40, 120–121 spacings for N = 3000, 6000, 12 000, again independent of θ_0; with 2 or 5 tips no failure up to N/12 spacings. So the wedges behave like the segments, and the distance grows with N, as the lemma requires.
 *Limits:* one arc, no labyrinth. In this toy one second visit does not fill a well on both sides of the thick body (the wells are too wide and the body too thick: half thickness 0.03 to 0.04, s = 0.08); for the correct proportions see the next item. A first run with a body thicker than the wells was discarded, because the identity for log|w| failed there.
- *Thick labyrinth in miniature* (`lab_thick_setup.py`, `lab_thick_run.cpp`, `dsum.cpp`, `lab_order.py`; Section 2.3, 3.4 above, and "every tip as first point"). K_0 = disc with interior ∪ T with thick arcs, one closed Jordan curve; M = 2 arcs, p = 4 sites, X = 4, α = 1.5, prescribed drop 0.5 per layer, wells of depth 5.0 to 5.4 on both sides of the arcs, ρ_1 = 0.01 and 0.02, N = 80 000 zeros at the quantiles of the computed charge along the curve; −log|w| agrees with the prescribed landscape up to ±0.1 (ρ_1 = 0.01) and −0.1 … 0.3 (ρ_1 = 0.02) at 98% of the midpoints. Rule: unvisited zeros with τ = e^{−5}; if none is admissible, the exact maximum point on the curve. Four runs, four different first zeros, random and lowest admissible first visits: the 8 second visits come layer by layer, each site exactly once, on one of its two sides (sometimes the inner, sometimes the outer one), at the boundary point next to the site (distance 0.99 to 1.06 times ρ_1|c|); all zeros with index ≤ λ+7/4 are visited before. So one visit does close both sides, here with log(1/(2ρ_1)) = 3.9 and 3.2.
 *A run with the wrong order, explained:* for X = 3, α = 1.7, drop 1 two second visits came in the wrong layer. There the gain of a layer (Lemma 4 of B9, which needs p ≥ P_0) is negative (−0.12), and the landscape formula itself predicts this order: from the fourth visit on the observed order is the mirror image of the predicted one. Each site was again visited once. *Limits:* no teeth (their number would have to be much larger), M = 2; a first setup with negative charge was discarded.
- *Two numerical remarks of the texts* (`out_wedge_remarks.txt`). B14, Remark 1: with a first point on a wedge side or on the body (four runs, N = 3000) the first maximum that is not an unvisited tip is again 17 to 23 spacings away from the unvisited tips and in a well; so the remark is plausible. B15, Remark 1 ("538 to 539 of 600 steps"): not comparable, because the text does not say which landscape was used; without wells all 600 (2400) tips are visited first, for θ_0 = 0, 0.05, 0.3, 1.

## 6. Does it answer the question; novelty and credit

(1) *The question.* N162 asks for polynomial growth of the Lebesgue constants of Leja sequences beyond the real line. B14 removes the objection that the counterexamples depend on an artificial first point: the classical normalization |x_0| = max_K|z| is covered, for every origin, and so is a residual set of first points. B15 shows that for quasidiscs, a natural class with possibly rough boundary, a polynomial bound cannot have an exponent independent of the quasiconformality constant. *Open:* whether S can be all of K; whether each single quasidisc has polynomial growth; the true dependence of the exponent on the constant (the proof gives at least c(log C_b)^{1/4}, see completion 7).

(2) *Novelty and credit.* Two short web searches now (Leja points on quasidiscs and quasicircles; dependence on the first point) and those of 15:04 PT for my last report (superpolynomial growth; John domains). Nothing comparable was found. One automatic summary said that a polynomial rate depending on the quasiconformality constant is known; I opened the cited paper (V. Andrievskii, arXiv:1612.00519): it proves only subexponential growth, for quasiconformal arcs. To be cited: this paper; R. Taylor, V. Totik, IMA J. Numer. Anal. 30 (2010); V. Totik, J. Approx. Theory (2023); V. Andrievskii, F. Nazarov, arXiv:2111.04607; for quasidiscs also their arXiv:1802.06948 (bounded Widom factors); L. Ahlfors for the arc condition. New as far as I can tell. Inside the project: everything from B9 to B13; new here are the observation on supporting half-planes of the comb, the residual set, the wedges, and the uniform junction.

## 7. Not checked, log

*Not checked:* the proofs of B9 to B13 again (audited before by me; reread only where B14, B15 use or change them); numerical values of the absolute constants; the author's programs. The supplement to B15 (`constructor_B15_supplement.md`, md5 71e28802…, condition (NC) of B6 fails for some quasidiscs) is not part of the task; I read it once and found no error, which is not an audit. No blind report was opened.

*Log (Pacific time, 30 December 2026):* 15:54 start, md5 sums, skeleton; 15:55–16:01 first pass B14, B15 by hand; 16:02 farthest points; 16:03–16:04 boundary constants; 16:05–16:07 Leja process with wedges (first run discarded: body thicker than the wells); 16:08–16:10 second pass, comb lemma with wedges; 16:11–16:12 toothed curves; 16:13 literature; 16:13–16:14 Sections 2, 3; 16:15 remarks of the texts; 16:16 complete version; 16:17–16:36 thick labyrinth in miniature; 16:38 proofread, this version.
