Curated by Paata Ivanisvili

# N162, second step: what separates exp(C log^C n) from polynomial growth on polygons — note with a comparison lemma

Constructor A2. 11:46–12:17 PT, Tuesday 22 December 2026, after the checks of Theorem A (`AUDIT.md`). Notation of `constructor_A.md` (Sections 1–2): cap K = 1, V_m = log|w_m|, h_m = M_m + m g − V_m, H the maximal smoothed deficit for times ≤ n, δ_1 = n^{−κ_1}, D(z,r) discs, (D) doubling with constant B. ℓ = log(1/τ).

**STATUS: OBSTRUCTION for polynomial growth; two small statements PROVED.**
- *Lemma S:* on a polygon with interior angles < 3π/2 (for example a convex polygon), log|w_m| has a small modulus of continuity along every side, in the metric |dx|/d(x), d(x) the distance to the other sides, up to C√s·H + C log n. This is the comparison inequality of `leja-smooth-curves` (Lemma 7 there), now for sides of polygons.
- *Remark V:* at a vertex as base point the Key Lemma of [AN] holds for the two adjacent sides, for every angle.
- *The obstacle:* what is left for the square is a statement about vertices only, (P) in Section 4: no deep plateaus of log|w_m| near a vertex at times when M_m is small. No bound for Λ_n better than Theorem A is claimed.
- *Opposite direction:* no candidate for superpolynomial growth. One quick test on polygons with re-entrant corners (interior angle 3π/2; `code_A/leja_polygon.py`, n ≤ 1000) shows no growth: max_k log(‖w_n‖/|w_n′(x_k)|) ≤ 1.61.

---

## 1. Remark V (vertices)

**Remark V.** Let R_1, R_2 be two segments with common end point x_0 = 0, at any angle. If x_1, …, x_q ∈ R_1 ∪ R_2, 0 < |x_j| ≤ D for 1 ≤ j ≤ q, and |x_j| ≥ Δ for 1 ≤ j < q, then I_τ(0,x_1,…,x_q) satisfies the bound of the Key Lemma of [AN] with the same D and Δ.

*Proof.* Let t_j = |x_j| if x_j ∈ R_1 and t_j = −|x_j| otherwise, t_0 = 0. Then |x_i − x_j| ≤ |t_i − t_j|: with equality for two points on one segment, and by |x_i − x_j| ≤ |x_i| + |x_j| for two points on different segments. The denominators |x_j − x_0| of I_τ are |t_j − t_0|, and the numerators are products of mutual distances. So I_τ(0,x_1,…,x_q) ≤ I_τ(0,t_1,…,t_q), and the Key Lemma for real points applies. ∎

---

## 2. Lemma S (comparison along a side)

**Lemma S.** Let the outer boundary Γ of K be a Jordan polygon with all interior angles < 3π/2, and let (x_j) be a τ-Leja sequence of K with x_j ∈ Γ for all j. There are n_0 and C, depending only on K and τ, with the following property for n ≥ n_0. Let S be a side of Γ, x ∈ S, let d be the distance from x to the union of the other sides (with their end points), and suppose d ≥ 100nδ_1. Let 1 ≤ m ≤ n, let k ∈ {∅} ∪ {0,…,m−1}, and let d_* := min(d, min{|x − x_j| : j < m, j ≠ k, x_j ∈ S}) > 0. If x_* ∈ S is not one of the nodes x_j, j < m, and |x − x_*| = s d with 0 < s ≤ 1/6, then (for x_* = x_j, j < m, (2.1) is trivial)
 V_m(x_*) ≤ V_m^{(k)}(x) + C√s·(H+1) + C(1+ℓ)(1 + log(d/d_*)). (2.1)

*Proof.* **Growth of μ.** Let ρ be the density of μ with respect to arc length. By (7.1) of `constructor_A.md`, ρ(z) ≍ ∏_l|z − c_l|^{e_l}, e_l = 1/α_l − 1, where α_lπ is the angle of Ω at the vertex c_l; since the interior angles are < 3π/2, α_l > 1/2 and η := max(0, max_l e_l) < 1. We claim, for 0 < b ≤ d/3 and r ≥ d,
 μ(D(x,r)) ≤ C(r/b)(r/d)^η μ(D(x,b)). (2.2)
All vertices have distance ≥ d ≥ 3b from x. So ρ ≍ ρ(x) on Γ∩D(x,b), and μ(D(x,b)) ≥ c b ρ(x). Let r ≤ c_Γ, c_Γ a small constant. Then at most one vertex c_l has |c_l − x| < 4r; for the others the factor |z − c_l|^{e_l} varies on D(x,r) by a bounded factor. For this c_l: if e_l ≤ 0, the integral of (|z − c_l|/|x − c_l|)^{e_l} over Γ∩D(x,r) is ≤ Cr, because the singularity at c_l is integrable; if e_l > 0, the factor is ≤ C(r/d)^{e_l}. So μ(D(x,r)) ≤ Cρ(x) r (r/d)^η, which gives (2.2). For r ≥ c_Γ the left side is ≤ 1, and the right side is ≥ c r ρ(x) d^{−η} ≥ c, since ρ(x) ≥ c d^η.

**States.** Let S lie on ℝ and x = 0. Then S ∩ D(0,d) = (−d, d), and all points of Γ off the line of S have modulus ≥ d. By reflection x_* = −a_0, a_0 = s d. Choose b_0 ∈ [d/4, d/3] with |b_0 − x_i| ≥ 2δ_1 for all i < m; the excluded set has length ≤ 4nδ_1 < d/12. By Lemma 1(b) and g(b_0) = 0, V_m(b_0) = M_m − h_m(b_0) ≥ −H.
A state is a pair (a,b), a, b > 0, with the law π = αδ_{−a} + βδ_b, α = b/(a+b), β = a/(a+b). We start with (a_0,b_0) and go down in j = m−1, …, 0. If j ≠ k and x_j ∈ S lies in (−e^{−κ}a, e^{−κ}b), κ = 1/5, we switch: b := x_j if x_j > 0, a := −x_j if x_j < 0 (x_j ≠ 0 because d_* > 0); this moves mass only onto x_j. Let π_{j+1} be the law before step j. Since V_{j+1} = V_j + log|· − x_j|, V_j(x_j) ≥ M_j − ℓ ≥ V_j − ℓ on K for j ≥ 1, and V_0 = 0, we get by induction, with N_s the number of switches,
 αV_m(−a_0) + βV_m(b_0) ≤ Σ_{j<m}∫log|z − x_j|dπ_{j+1}(z) + ℓN_s ≤ V_m^{(k)}(0) + Σ_{j<m, j≠k}Φ_j + C + ℓN_s, (2.3)
where Φ_j := ∫log|z − x_j|dπ_{j+1}(z) − log|x_j|; for j = k the integral is ≤ log diam K.

**Nodes on the line of S.** For real x_j, Φ_j is the function Φ of `leja-smooth-curves`, Lemma 5: Φ_j ≤ 0 if there is no switch at j (this is Elementary Inequality 1 of [AN] with κ = 1/5), and at a switch Φ_j ≤ C[log(ab/(a′b′)) + log(min(a,b)/min(a′,b′))] with the new state (a′,b′). Both sums telescope. Every reference is an initial one or a node on S at distance ≥ d_*, so a_f ≥ min(a_0,d_*) and b_f ≥ min(b_0,d_*) for the final state, the sum is ≤ C(1 + log(d/d_*)), and N_s ≤ κ^{−1}log(a_0b_0/(a_fb_f)) has the same bound.

**Nodes off the line of S.** For these |x_j| ≥ d, while a ≤ d/6 and b ≤ d/3 for every state, so a + b ≤ |x_j|/2. As αa = βb and αa² + βb² = ab, Taylor's formula gives Φ_j = −½ab Re(1/x_j²) + O(ab(a+b)|x_j|^{−3}) ≤ C ab/|x_j|².
*Counting.* Let W be a maximal interval of indices during which the state is (a,b) (the index of a switch belongs to the old state), of length q, and let b̂ = max(a,b); say b̂ = b, the other case is the mirror image. Suppose b̂ ≥ 100δ_1. The disc D(b/2, 0.315b) meets Γ only in (0.185b, 0.815b) ⊂ (0, e^{−κ}b), so at most two indices j ∈ W have x_j in it: the switching index and k. By the window law (Lemma 2 of `constructor_A.md`, z = b/2, r = 0.15b), qμ(D(b/2, 0.135b)) ≤ 3H + 2, and by (D), q ≤ C(H+1)/μ(D(0,b)). For i ≥ 0 the number of j ∈ W with 2^i d ≤ |x_j| < 2^{i+1}d is, by the window law and (2.2), at most qμ(D(0, 4.7·2^i d)) + 3H ≤ C(H+1)2^{i(1+η)} d/b + 3H, and each of these nodes costs at most C ab/(4^i d²). Summing over i (η < 1), the nodes of W off the line of S cost at most C(H+1)·a/d = C(H+1)min(a,b)/d.
The windows with b̂ < 100δ_1 contain at most n nodes off the line, each costing ≤ C(100δ_1)²/d² ≤ C/n².
At every switch ab decreases by a factor ≤ e^{−κ}, so min(a,b) ≤ √(ab) ≤ e^{−κt/2}√(a_0b_0) in the t-th window, and all nodes off the line cost at most C(H+1)√(a_0b_0)/d ≤ C√s(H+1).

**Conclusion.** Insert these bounds in (2.3). Since V_m(x_*) ≤ M_m ≤ H (Lemma 1(a)), V_m(b_0) ≥ −H and β ≤ 4s, we get V_m(x_*) = αV_m(x_*) + βV_m(x_*) ≤ αV_m(x_*) + βV_m(b_0) + 8sH, and (2.1) follows. ∎

*Remarks.* (1) The number of nodes off S is not bounded in the proof; their total cost is, because the products ab decrease geometrically and the window law with error O(H) controls the length of each window. (2) If an interior angle is 3π/2, then η = 1, and the sum over i gives an extra factor log(1/d) ≤ C log n; for larger angles the bound becomes a negative power of d. (3) Lemma S concerns log|w_m| at two points of one side at relative distance ≤ 1/6. It says nothing about points on different sides near a vertex.

---

## 3. Where the proof of Theorem A loses powers of log n
1. *Positive costs.* Theorem A bounds the costs by Green functions G_j(x_j) ≥ 0 and sums them with Cauchy–Schwarz against ΣG_j(x_j)² = O(log²n). On the line [AN] pay O(1) per change of reference, because all other costs are ≤ 0, whatever the number of nodes. Lemma S does the same for the nodes on the line of a side; the nodes on the other sides cost at most C√s(H+1) in total.
2. *Small near-maximum discs.* References may only be moved to points where |w_j| ≥ c‖w_j‖. Near x_j the Leja property gives this only up to the spacing of the nodes at time j (localized separation, used by C. Pouchol, arXiv:2607.01836, and V. V. Andrievskii, arXiv:1612.00519). In the descent the discs of the most recent nodes, of size s_m (spacing at time m), have to screen blocks of 2^k nodes with the coarse spacing s_{2^k}; each such block costs ≈ log(s_{2^k}/s_m) ≈ log(m/2^k), in total ≈ log²m. So the harmonic-measure method seems to stop at exp(C log²n), even with an ideal local law. [heuristic] *Correction (22 December 2026, 23:24 PT):* "even with an ideal local law" is too strong. The estimate holds only if the negative term −G_j(∞) is dropped, as in the proof of Theorem A; with this term the costs of a block cancel on the average. See Section 8.1 of `paper/leja-doubling`.
3. *Sets without segments.* On a doubling set such as a planar Cantor set with four corners the two-reference inequality of [AN] has no analogue at any scale, and only the method of Theorem A applies.

## 4. The obstacle at the vertices
In `leja-smooth-curves` the comparison inequality is combined with an energy recursion: the energy 𝓔_m of the smoothed discrepancy grows only at times when M_m is small, and at such times the comparison inequality bounds it by a small multiple of H². On a polygon the comparison (Lemma S) holds only in the metric |dx|/d(x), and the energy argument then fails for one reason:
- **Plateaus near a vertex c.** At a time m with M_m small, nothing excludes that V_m ≈ −H on a whole neighbourhood D(c,ρ) while V_m ≈ 0 elsewhere. The transition needs only a bounded length in the metric |dx|/d(x), and μ(D(c,ρ)) can be tiny (≈ ρ^{2/3} for the square), so ∫V_m dμ = 0 does not see it. The energy of such a plateau is ≈ H² [heuristic], as large as the energy that has to be excluded. On a smooth curve a plateau of depth S needs length ≥ cS/H, hence μ-measure ≥ cS/H, and this excludes it.

> **(P)** (missing statement) There are K_0, C such that for all n, all m ≤ n with M_m ≤ H/K_0, every vertex c and every ρ ≥ n^{−C}: the mean of V_m over Γ ∩ D(c,ρ) is ≥ −H/K_0 − C log n.

With (P) one can try to run the energy argument of `leja-smooth-curves` in the metric |dx|/d(x); this has not been worked out. [heuristic] The interaction of the two sides at c contains the term (α−1)log max(|x−c|,|y−c|) (up to bounded terms), απ the exterior angle at c. So V_m ≈ −H near c means an excess ≈ H/(α−1) of nodes near c, on the average over the scales between ρ and 1. If α > 1 (convex vertex), an excess lowers V_m near c; since the next node is a point where |w_m| is maximal, one expects that no node falls near c until the excess is gone. So for convex polygons (P) is a statement about this self-correction over time, which the energy recursion does not see. If α < 1 (re-entrant vertex) the effect has the opposite sign.

Two routes that do not work: (i) a deterministic Key Lemma for all configurations on the square. Nodes seen from x_0 under an angle in (π/4, 3π/4) with the side cost up to ab/|y−x_0|², and their number is not bounded; extra references with small weights elsewhere could cancel this, but in an arbitrary configuration such references need not exist. (ii) Using Theorem A.1 to place these extra references at any point: a weight θ costs θH, and near a vertex, for reference scales comparable to d(x_0), the required weight is ≳ 1/μ(D(x_0,d(x_0))) ≫ 1. [heuristic]

## 5. Next steps
1. (P) for convex vertices: follow the excess D_m(ρ) = #{j < m: |x_j − c| < ρ} − mμ(D(c,ρ)) over time, using that no node falls near c while V_m is low there.
2. If (P) can be proved: run the energy argument with smoothing radius ≈ d(x); the hope is polynomial growth for convex polygons.
3. Re-entrant vertices: the test in `code_A/leja_polygon.py` (n ≤ 1000) shows no growth. A longer run and the potential near the re-entrant vertex would show whether plateaus occur there.

## 6. Checks and literature
- Lemma S is proved here and not yet audited; it uses only Section 1, Lemmas 1 and 2 and (7.1) of `constructor_A.md`, (E1) and (E2) of `leja-smooth-curves`, and (D). No separate literature search was made for it; its smooth analogue is in `leja-smooth-curves`.
- `code_A/leja_polygon.py`: L-shaped polygon and a comb-like polygon with two re-entrant vertices, τ = 1, n ≤ 1000, two starting points each: max_k log(‖w_n‖/|w_n′(x_k)|) ≤ 1.61 and no trend. [numerical]
