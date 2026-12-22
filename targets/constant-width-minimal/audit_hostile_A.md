Curated by Paata Ivanisvili

# Hostile audit A: bodies of constant width of small volume in high dimensions (N122)

Audited file: `constructor_A.md`, md5 6171a1211f8afe644d5ad52917021be9 (main proof complete 03:18 PT, 22 December 2026). First version of this report: 22 December 2026, 03:41 PT; final version: 03:58 PT. Of the `blind_*` files I opened only `blind_statements_A.md`.

## 1. Verdicts

| claim | verdict | fixes needed |
|---|---|---|
| Theorem 1: r_{kn} ≤ (8n)^{1/n} r_n; r_∞ = lim r_n exists; r_∞ ≤ (8n)^{1/n} r_n | **VALID** | none |
| Theorem 2: r_∞ ≥ 14√2/25 = 0.7919… > √3 − 1 | **VALID** | none |
| Theorem 3: lim σ_n(w) exists for every w ∈ (0,π) | **VALID** | none; one sentence recommended (Section 5) |
| Proposition 4: r_∞ = inf_n inf_K Θ(K) | **VALID** | none |
| Novelty | **NEW AS FAR AS WE CAN TELL** (Section 7) | one neighbouring text to add |
| Match with N122 | partial progress on the high-dimensional part; no statement for a fixed n ≥ 4 (Section 8) | |

I tried to break every step and did not succeed. All four proofs are complete. They use only Brunn–Minkowski, Jung, Meissner–Jessen, the Poincaré inequality on the sphere, the area formula and, for the sphere, the description of bodies of constant width by completeness and polarity.

## 2. Section 3 of the text (facts)

- *Lemma 1.* (a), (b) re-derived. (c): |p(v) − p(−u)| ≤ 2 gives |d|² ≤ −4⟨d,u⟩, the exchange gives |d|² ≤ 4⟨d,v⟩, so |d|² ≤ 2⟨d,v−u⟩ and |d| ≤ 2|v−u|. So ∇h(x) = p(x/|x|) is locally Lipschitz outside 0. At every point where ∇h is differentiable its differential is symmetric. The exceptional set is a cone of measure 0, so it meets the sphere in a null set. R(−u) = 2 − R(u) follows by differentiating p(−u) = p(u) − 2u; the set of good u is symmetric. (d) Jung's theorem with diameter 2 gives R² ≤ 2n/(n+1) < 2. The circumcentre is a convex combination of contact points, so 0 ∈ K.
- *Lemma 2.* Classical; the proof given is correct. I checked the two delicate points. (i) The circle with centre p and radius 2 meets a ball B(q,2), whose centre has projection c' ≠ 0 on the plane, only in points x with ⟨x,c'⟩ ≥ |c'|²/2 > 0; this is less than half of the circle, so it contains the shorter arc. (ii) N has pairwise angles ≤ 60°, so it lies in an open hemisphere, and geodesic convexity makes the cone over N convex.
- *Lemma 3.* log μ is concave on (R,∞) by Brunn–Minkowski. The line with the right slope θ at s = 2 lies above the graph on both sides (on the left because the left slope is ≥ θ). Slope: F(λx) ≤ λ(2+τ)+(1−λ)R = 2 for λ = (2−R)/(2−R+τ). So θ ≤ n/(2−R) < 1.71n. The integral is at most 2t e^{(2−R)/2} Vol K, and 2√e(1.71n + 1/2) < 5.65n + 1.65 < 8n. The factor depends on n only.

## 3. Theorem 1

**Where does an upper bound for the volume of a completion come from?** This is the point to attack, since a completion L of P can be much larger than P. The text does not estimate L from P. It uses that every completion lies in the set P^c of the points at distance ≤ 2 from all of P. Since P is a product set, P^c = k^{−1/2}{(y_i) : ΣF(y_i)² ≤ 4k} exactly. This set is a sublevel set of a sum of convex functions, one for each block, and the exponential Chebyshev inequality bounds its volume by (∫e^{t(2−F)})^k. The loss is only the factor 8n per block, because log Vol{F ≤ s} is concave with slope O(n) at s = 2. The choice of L does not matter.

- (4.1): the maximum over a product set is the sum of the maxima. Correct; tested by enumeration.
- Cauchy–Schwarz gives ΣF(y_i) ≤ √k·√(4k) = 2k.
- Measurability: F is continuous (convex and finite), and {ΣF(y_i) ≤ 2k} is compact.
- k^{−1/2}(Bⁿ)^k ⊂ B^{nk}, so k^{−nk/2}κ_n^k ≤ κ_{nk}. The direction is the needed one.
- (4.3): for (x,z) ∈ L one has |x−q|² + z² ≤ 4 for all q ∈ K, so F_K(x) ≤ 2, x ∈ K and |z| ≤ 2. The ratio κ_M/κ_{M+1} ≤ ((M+2)/(2π))^{1/2} follows from Γ(x+½) ≤ √x Γ(x).
- From kn to N: at most n−1 steps, each with a factor ≤ 2√(N+2) in r_N^N. The product of these factors has N-th root tending to 1. The step does not use monotonicity of r_n, which is Schramm's open Problem 1.
- limsup_N r_N ≤ (8n)^{1/n} r_n holds for each fixed n; then n → ∞ along a sequence that realizes the liminf. Correct.

## 4. Theorem 2

- (5.1), (5.2): (5.2) is the triangle inequality |u−zq| ≤ |u−zp| + z|p−q| squared and divided by z > 0; for z = 0 it is −⟨u,q⟩ ≤ h(−u). The coefficient 1−β−αz of b is positive for z ≤ 1 because α+β < 1, so b may be replaced by 2.
- (5.3), the choice z(s), the identity 1−2z+sz² = 16Y², G(s), the constant 192/625, T and the quartic: recomputed in exact arithmetic. The quartic has no root in [0,1] (Sturm) and its minimum there is 0.229. The estimate by hand in the text is also correct.
- *Direct test of Lemma 4.* u, p, q span at most three dimensions. I maximized |αu+βp−q|² over all admissible triples (h = 1; |p|², |q|² ≤ 2; |p−q| ≤ 2; ⟨q,u⟩ ≥ −1): the maximum is 3.9783 < 4, equal to the bound of the proof.
- *Uniformity.* η depends on nothing. The constant C in the general case is absolute, because all quantities are bounded by absolute constants. So ε is absolute, and so is n_0.
- *Volume.* S(u) is the boundary point of L = αBⁿ+βK with normal u. S is injective, because the ball βp(u)+αBⁿ touches ∂L at S(u). The map (λ,u) ↦ λS(u) is injective, because 0 is an interior point of L. Its Jacobian is λ^{n−1}(α+βh(u))det(α+βR(u)) at almost every u, and h ≥ 0. By Lemma 4 and 0 ∈ K the image of E lies in K; this is used for u and for −u, and E = −E since h(−u) = 2−h(u).
- *Pairing.* (α+βρ)(α+2β−βρ) = α²+2αβ+β²ρ(2−ρ) ≥ α²+2αβ, then the inequality between arithmetic and geometric means. No information on R(u) beyond 0 ≤ R ≤ 2 is used.
- *Measure of E.* Mean of h equal to 1; |∇h|² = |p|²−h² ≤ 2; first eigenvalue n−1. So σ(E) ≥ 1−2/((n−1)ε²).
- *Limit or subsequence?* (5.4) holds for every n ≥ n_0 and every K. So it bounds r_n for all large n, that is liminf r_n ≥ 14√2/25, without Theorem 1.
- Remarks (not used in the proof): 0.763 and 0.8207 agree with my computation. For the best constant of the method I get 0.7985 (α = 0.576, β = 0.265, critical value |p|² = 1.444), not "about 0.7989" as in the ledger. Cosmetic.

## 5. Theorem 3

*The classes.* The source defines constant width by supporting hemispheres and lunes. I checked the two facts at the sources: M. Lassak, *Complete spherical convex bodies*, J. Geom. 111 (2020), Theorem 2 (complete of diameter δ if and only if of constant width δ); H. Han, D. Wu, Aequationes Math. 95 (2021), Theorem 1 and Lemma 2.3 (constant diameter τ if and only if constant width τ, 0 < τ < π; K has constant width τ if and only if K* has constant width π−τ). I also have a direct proof, so Theorem 3 does not depend on them:

> Write K* for the polar. For x ∈ ∂K* the hemisphere H_x supports K, and the width there is π − max_{y∈K*} d(x,y). So K has constant width w if and only if every x ∈ ∂K* has a farthest point y ∈ K* at distance exactly π−w.
> (A) *If y is a farthest point from x in a spherical convex body C, D = d(x,y) ∈ (0,π), then (x − cos D · y)/sin D ∈ C*.* Reason: along each geodesic from y into C the function ⟨·,x⟩ cannot decrease at y.
> (B) *Complete ⇒ constant width* (w ≤ π/2, c = cos w). Let q ∈ K, x ∈ K*, ⟨x,q⟩ = 0. As in Lemma 2, x is a positive combination of the vectors z−cq, z ∈ K, ⟨z,q⟩ = c. These directions form a geodesically convex set with pairwise angles ≤ 90°. So cq + sin w · x ∈ K. For y ∈ K* this gives ⟨x,y⟩ ≥ −cos w; and y = sin w · q − cos w · x belongs to K*, with ⟨x,y⟩ = −cos w.
> (C) *Constant width w < π/2 ⇒ complete.* If q_1, q_2 ∈ K have distance D = diam K > w, put x = (q_2−cos D q_1)/sin D ∈ K* by (A) and choose y ∈ K* with ⟨x,y⟩ = −cos w. Then ⟨y,q_1⟩ ≤ sin w and ⟨y,q_2⟩ = cos D⟨y,q_1⟩ − sin D cos w < 0, a contradiction. So diam K ≤ w. If p ∉ K has distance ≤ w to all of K, let q be the nearest point of K, ρ = d(p,q), p = cos ρ q − sin ρ x. Then x ∈ ∂K*. With y as before, q' = (x+cos w · y)/sin w ∈ K by (A), and ⟨p,q'⟩ ≤ cos(ρ+w) < cos w, a contradiction.
> (D) *w = π/2.* If K has constant width π/2, then diam K* = π/2, so K* ⊂ K** = K. If K* ≠ K, some x ∈ ∂K* is an interior point of K; then ⟨x,y⟩ > 0 for all y ∈ K*, a contradiction. So K = K*. Conversely, if K = K*, each x ∈ ∂K has y ∈ K with ⟨x,y⟩ = 0. *w > π/2.* K has constant width w if and only if K* has constant diameter δ = π−w < π/2, and this means that K* is complete of diameter δ: if p ∉ K* had distance ≤ δ to all of K*, the same would hold for conv(K* ∪ {p}), and a boundary point of K* that is interior to this hull would have no point of K* at distance δ. Conversely, if all distances from a boundary point of a complete body to the body were < δ, a point outside could be added.

- *Lemma 5.* (i) c_1 ≥ 1/(N+1), and δ ≥ (1−c)/(4√(N+1)) for w ≤ π/2, δ ≥ 1/√(N+1) for w > π/2: correct. (ii) Covering by caps: correct; δ ≤ 1 since ψ(y) ≤ |y|. (iii) g is finite and concave (Prékopa–Leindler); superadditivity of ψ gives the inclusion {ψ ≥ −s} ⊂ C − (s/δ)p_0; |G| and G/|G| are independent; t_0 ≤ E|G|/δ. (iv) Three ranges of s: tAv, (e−1)tAv, and at most v for s < −A by the choice of A. All constants are at most powers of N for fixed w.
- *Both cases.* For w ≤ π/2 the condition c ≥ 0 is used twice: concavity of −c|y| and the Cauchy–Schwarz step. For w > π/2 it would fail, and the text passes to the polar: L is the completion of the product set of K ∈ 𝒞_N(π−w), and L* ⊂ {Σm_K(x_i) ≥ 0}. The polar reverses inclusions in the needed direction.
- *(6.4) and the conclusion.* V_{N+1} ≤ V_N, so every M ≥ N is covered by k = ⌊M/N⌋. Correct. The change from V_N^{1/N} to exponent 1/n with n = N−1 is harmless.
- *Recommended sentence.* The proof gives existence of the limit in [0,∞); that it is positive and < 1 is the theorem of Hall, Prymak and Sujsuntinukul (arXiv:2606.30960v2, Theorem 1.1).

## 6. Proposition 4

(4.1) gives r_{nk}^{nk}κ_{nk} ≤ k^{−nk/2}(∫e^{t(4−F²)})^k for every t > 0. With κ_m^{1/m} ~ (2πe/m)^{1/2} the limit k → ∞ gives r_∞ ≤ Θ(K); here Theorem 1 is used (the limit along the subsequence nk is r_∞). Conversely 4−F² = 4(2−F) − (2−F)² ≤ 4(2−F), so Lemma 3 with t/4 gives Θ(K) ≤ (8n)^{1/n}(Vol K/κ_n)^{1/n}. Correct. Values: Θ([−1,1]) = 1.117, Θ(Reuleaux triangle) = 1.006, Θ(Bⁿ) → 1.

## 7. Novelty

*Problem.* Schramm, Israel J. Math. 63 (1988), p. 181 (text of the reprint checked): "PROBLEM 2. Show that lim r_n exists and compute it"; "any value between √3−1 and 1 is a possible candidate". Hall–Prymak–Sujsuntinukul, arXiv:2606.30960v2 (11 August 2026), Section 1: "existence of the limit lim σ_n(w) is not known, which is also the case for the Euclidean situation (see [22, Problem 2])". Artstein-Avidan–Florentin, arXiv:2505.09200, Section 6.3: the best known lower bound is Schramm's.

*Searches of 22 December 2026, 03:25–03:45 PT.* arXiv interface, 16 queries (constant width, Blaschke–Lebesgue, effective radius, completeness, ball-bodies, isodiametric, authors; 338 different texts, all titles since June 2023 read); full texts of the neighbouring papers (2512.04023, 2411.10302, 2602.15352, 2602.14090, 2505.09200, 2406.18428, 2610.38257 and the five Hexagon texts on constant width); Hexagon (all 6064 saved records and the records added since); Zenodo (8 queries); World Research State (7 queries; one hit, for n = 3); the list of notes curated by A. Prymak; the public table of optimization constants; citations of the source in Semantic Scholar (7) — OpenAlex gave no answer today; web search (4 phrasings; Jin–Guo and Bezdek treat asymmetry and spherical bodies, not this question). **No proof of the existence of the limit, no improvement of √3−1 in high dimensions.**

*A neighbouring text that the file does not mention:* A. R. Pullagurla, *Exponential rate for spherical polars and constant-width illumination*, Zenodo 24733815 (2 December 2026, unrefereed): a better lower bound for liminf σ_n(2π/3), better illumination and Borsuk bounds. It says nothing about the existence of limits or about the Euclidean volume. It should be named next to the note on Borsuk's problem.

**Verdict: NEW AS FAR AS WE CAN TELL**, all four statements. Credits: the question and the case β = 0 are Schramm's; the upper bound is due to the five authors.

## 8. What may be claimed for N122

- The problem asks for m_n(w) and the minimizers for n ≥ 3. Nothing is proved here for a fixed n ≥ 4. The status word PARTIALLY SOLVED (n = 3, literature) does not change. The progress of this project is *partial*: the high-dimensional part, which is the subject of the source.
- "The limit exists" answers the first half of Schramm's Problem 2. The value stays open, and so does his Problem 1.
- The words "first improvement of Schramm's bound in high dimensions" need "as far as we know".

*Accepted text for the sheet:* Section 11 of the audited file, with two changes: add "as far as we know" as above, and say for the sphere "the same proof gives the limit for every width; its existence was also not known \cite{HPS26}".

## 9. List of recommended changes (none concerns a proof)

1. Ledger: "about 0.7989" should read "about 0.7985".
2. Section 6: add that the limit is positive and < 1 by Theorem 1.1 of arXiv:2606.30960v2.
3. Section 9: add the text Zenodo 24733815 (Section 7 above).
4. Sheet text: the two changes in Section 8 above.

## 10. Computations (evidence only)

`code_audit_A/check_theorem2.py` (exact identities, Sturm count, worst case of Lemma 4, best constants), `code_audit_A/check_lemma4_bodies.py` (Lemma 4 for 40 random planar bodies: F_K(S(u)) ≤ 1.879 < 2), `code_audit_A/check_theorems_1_3_4.py` (Lemma 3 and the product step for the Reuleaux triangle, volume ratio of balls, Θ, Lemma 5 for three spherical bodies on S²); outputs in the `.txt` files. All agree with the text.

## 11. Addendum (03:59 PT, written after I had read `blind_reconstruction_A.md`)

Sections 1–10 were final at 03:58 PT, before I opened the blind report. Reading it changes one point of the novelty verdict and nothing else.

- *Theorem 3 for w = π/2.* D. Radchenko, *The solid angle of a self-dual cone*, Hexagon 2612.02091v1 (14 December 2026, unrefereed), proves that a self-dual cone in R^N contains at least the part 2^{−N} of the sphere, with equality for orthants. So V_N(π/2) = 2^{−N}, and for this width the limit is known: 1/2, that is lim σ_n(π/2) = 1/√2. The audited text says so in the last line of its Section 6; my Section 7 did not. The novelty verdict for Theorem 3 is therefore: new as far as we can tell for w ≠ π/2. The sheet must cite the preprint.
- *A second proof of Theorem 2.* The blind report has a different proof (averages in Gauss space) with the constant 0.7959. I read Section 4 of that report line by line and recomputed its numbers; no gap. It confirms Theorem 2 independently. I do not propose to change the constant on the sheet.
