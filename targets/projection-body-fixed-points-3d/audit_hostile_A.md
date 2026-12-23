Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (target `projection-body-fixed-points-3d`, problem N108)

Audited file: `constructor_A.md`, md5 b3102e54ab2de36213786b4329c0e18b (checked before and after). Also read: `LITERATURE.md`, `code_A/check_identities.py`, the sheet N108. Not opened: `blind_statements_A.md` and `blind_reconstruction_A.md` (the latter appeared in the folder during the audit, 02:31 PT). Own programs: `code_audit_A/`. Audit of 22 December 2026, 02:13–02:44 PT, interrupted 02:25–02:35 for a record.

## 1. Verdict
| Claim | Verdict |
|---|---|
| Lemmas 1–3 (S_L on a great circle; facets; A_i, B_j ≤ 1 with equality only for prisms) | VALID (one trivial case to be named, R1) |
| (4.1)–(4.4), Proposition 6 (no facet of a non-prism has a diffuse part) | VALID |
| Proposition 7 (one atom ⇒ S_K and S_{ΠK} purely atomic) | VALID |
| Lemma 8 (near-pencil, or infinitely many points on every line and dually) | VALID |
| Lemma 9 (laws of sides and vertices), Lemma 10 (finite entropies) | VALID |
| **Theorem 3** (entropy form of the de Bruijn–Erdős theorem, with the case of equality) | **VALID** |
| **Theorem 1**, **Corollary 2** (n = 3: not strictly convex ⇒ prism; otherwise strictly convex, smooth, full support) | **VALID** |
| **Proposition 4** (all d ≥ 2), **Corollary 5** (n = 3, uses item (ix) of the sheet) | **VALID** |
| (9.1), (9.2) and the correction to lead 5 of the second sweep | VALID |
| Proposed sheet text, items (x), (xi) | VALID, with the small changes of Section 7 |

**Overall: VALID. No mathematical fix is required.** N108 stays partial: open are the strictly convex solutions that are not of revolution for n = 3, and the classification for d ≥ 4.

Every step was derived twice, the second time with the list of attacks in Section 3. All constants were recomputed (16 in A_i, B_j; 24V; 4/(3V); the constant 1 in S_K = Φ_#(|v×w|S_L⊗S_L)).

## 2. Recommendations (not needed for correctness)
- **R1.** Lemma 2 applies Lemma 1 to L', which may have empty interior. Then L' lies in a plane that does not contain the direction e (L has interior points), so ℓ_{L'} = 0 on the boundary of the shadow and S_{L'} vanishes on e^⊥; the formula holds with β'_ij = 0. One sentence.
- **R2.** The two laws of Lemma 9 have a name. For a solution, P(i) = 2α_ih_K(e_i)/(3|K|) is the normalised *cone-volume measure* of K at ±e_i, and P(j) = 2β_jh_L(w_j)/(3|L|) that of L = ΠK. More generally, for every zonotope Z = Σβ_j[−w_j,w_j] a side of the random triangle has as its law the normalised cone-volume measure of Z, and a vertex has the law 2β_jh_{ΠZ}(w_j)/(3|Z|). So Section 7 says: the cone-volume measures of K and of ΠK have the same entropy, hence K is a prism. This is easier to understand than the weights A_i, B_j.
- **R3.** (7.1) is an identity: **H(XY) − H(X) = I(XY; YZ | X)**, the conditional mutual information. Indeed H(XY)−H(X) = H(XY|X)−H(X|XY), and H(X|XY) = H(Y|YZ) = H(Y|X,YZ) = H(XY|X,YZ). Lemma 11, with the case of equality, is a consequence.

## 3. The points of attack
**Infinitely many atoms; H(X) may be infinite.** For weights such as β_j ~ 1/(j log²j) the entropy is infinite and Theorem 3 says nothing, so Lemma 10 is needed. It uses both equations K = ΠL and L = ΠK. Checked:
 (a) *Order of the choices*: c₀, then m, then m' and δ; none of them depends on the truncation level M, and Λ, Ξ ≤ M are finite when they are subtracted.
 (b) (6.1): the two events exclude each other, so the probability is Σ_{i'∌x}P(YZ=i'|X=x)c'_{i',i∩i'}. The maximum θ_g is attained because Σ_yc'_gy = 2, and it is < 1 because by (5.2) every line has at least three points.
 (c) (6.3): the left side is computed under p' (x = b∩c), and all lines through x ∉ J_m are small; the sums factorise.
 (d) Step 3: |e_i×e_g| = |w_Y·e_g|/|w_x×w_Y| is correct, since w_x·e_g = 0; the expected number of good lines is at least 1+c₀−3c₀/8.
 (e) Step 4 gives (3c₀/8)(Λ+Ξ) ≤ 2C with C independent of M.

**Atoms together with a diffuse part.** Everything rests on two facts: D_i is the *same* set in F_i and in G_i, and A_i ≤ c_ij. The first holds because S_{L'} is purely atomic on e_i^⊥: if ℓ_{L'} > 0 at a boundary point with normal u, the face F(L',u) contains a segment parallel to e_i; were it one-dimensional, S_K would have a further atom at ±e_i; so it is a facet, and there are countably many facets. The second is the summand relation G'_j ⊂ Q_j evaluated at v_ij. In (4.4) all series converge absolutely (bounds 2ΣA_i, 2ΣB_j ≤ 48V). If S_K has atoms and S_L has none, then η_i = 1 = A_i and K is a prism; so this case is covered too.

**Atoms on great circles; charged great circles.** If S_K charges u^⊥, the face F(L,u) = Z(½S_K|_{u^⊥}) is not a point. It is two-dimensional, and then u is an atom of S_L; or it is a segment, and then the mass on u^⊥ sits in one pair of atoms of S_K. So a charged great circle always produces an atom of S_K or of S_L, also if the mass on it is diffuse, and Step 1 applies. There is no third case.

**Case of equality.** In an abstract linear space equality also occurs for finite projective planes. They are excluded only by the real coordinates: Lemma 12 leads to (C1)–(C3), and Lemma 8(i) uses the Sylvester–Gallai theorem. For infinitely many points the constant κ > 0 on a line with infinitely many points gives a contradiction. In Lemma 12 all probabilities in the conditional laws are positive, because every non-collinear triple has positive probability. Lemma 8(ii) was checked for lines with two points and for the choice of j_1.

**From "no mass on great circles" to strict convexity and smoothness of both bodies.** Faces are points for K and for L, by the symmetry of (3.1) and because L is a prism if and only if K is one. Full support: Σ = supp S_L contains four points of the projective plane in general position, because S_L does not charge great circles; if x, y, z, t ∈ Σ, then x×y and z×t represent points of supp S_K, and (x×y)×(z×t) a point of Σ; the points obtained from a quadrangle in this way form the projective plane over ℚ, which is dense. Smoothness from full support: correct (u' = −u is excluded because the origin is an interior point).

**Section 8.** The equality case of Minkowski's inequality, T^{−t}TK = K, the transformation of T and of W under linear maps, the normality of T and V²K = K were recomputed. In dimension 3 one of ±V is a rotation. The alternatives in Corollary 5 are complete; n = 1 with a rotation by π is contained in the second one. For prisms the remark (V = R_{90}) is right.

**Section 9.** For the cube and e = (1,1,1)/√3 one gets 4R_K(e) = 6.179 < 8 = c/|K|. So lead 5 (equality in every direction) is false, as stated. (9.3) is heuristic and not used.

## 4. Relation to the earlier results on the sheet
Theorem 1 contains items (iii) and (vi)–(viii) (finitely many atoms, only ΠK = TK) and Weil's theorem for n = 3, without a computer certificate, and it settles the open item "infinitely many segment summands", also for Π²K = cK. The cylinder in (iv), (ix) is the prism over a disc. About the strictly convex bodies in (v) and (ix) it says only that they are smooth and that S_K has full support. It is consistent with Saroglou's bounds: in the normalisation c = 1, ΣA_i ≤ 24|K| ∈ [3,4], and 24|K| = 3 exactly for prisms.

## 5. Numerics (evidence only)
- `entropy_attack.py`: for eight point sets with many collinear triples (the reflection arrangements A₃, B₃, H₃, grids, and others; incidences in exact arithmetic) H(side) − H(vertex) was minimised over all weights, 480 starts. Smallest value −2·10^{−16}, that is 0 up to rounding; it is approached only when the mass outside a near-pencil tends to 0.
- `cone_measure.py`: 400 random zonotopes; R2 and R3 hold up to 10^{−13}; the difference of the entropies is 0 for the 64 near-pencils and positive for all others. The constant in S_K = Φ_#(|v×w|S_L⊗S_L) was tested with a smooth density: 47.97157 against 47.97160.
- `geometry_check.py`: Lemma 2 and (3.5)–(3.7) for random zonotopes that are *not* solutions; (4.1)–(4.4) and Lemma 3 for three prisms whose base is bounded by segments *and arcs*, so with a true diffuse part (η up to 0.38), errors below 3·10^{−14}. (The script of the constructor tests polygonal prisms only.) In a first run my own formula for the area of a zonogon had a wrong factor 2; corrected.
- The script of the constructor was run: same output as claimed.

## 6. Novelty
Searched on 22 December 2026: nine web searches; sixteen queries of the DOI registry (titles and abstracts: projection body with fixed points, homothetic, Weil; second projection body; zonoid with fixed point; Petty; de Bruijn–Erdős with entropy or near-pencil); the full texts, searched for facets, strict convexity, homothety and Weil, of Saroglou (arXiv:1409.4347), Saroglou–Zvavitch (arXiv:1511.03381), Milman–Shabelman–Yehudayoff (arXiv:2408.08171) and Ortega-Moreno (arXiv:2112.03729).
- *The equation Π²K = cK.* Weil (1971): polytopes. Schneider (1987): class reduction, no classification. Saroglou (2015): c = 8|K| exactly for prisms; his argument for equality starts from c = 8|K| and does not extend to other c. Saroglou–Zvavitch (2017), Ivaki (2018), Ortega-Moreno–Schuster (2021): near the ball. Saroglou–Zvavitch write that "no other description of fixed points of projection body operator is known" than Weil's; Milman–Shabelman–Yehudayoff (2025, §9.2) ask for the classification and call the equation inaccessible to their method.
- *Intersection bodies.* I²K = cK holds only for ellipsoids (Milman–Shabelman–Yehudayoff). Lin–Tang (arXiv:2611.23812, November 2026) classify the fixed and periodic shapes of the bi-dual intersection operators of integer index: balls or ellipsoids. Nothing there corresponds to the prisms. Lin–Xing (arXiv:2605.25666) treat the operator Γ_pΠ_p^*, another equation.
- *Entropy.* No entropy form of the de Bruijn–Erdős theorem was found. (The automatic summary of a search engine attributes one to Csóka–Harangi–Virág, *Entropy and expansion*, arXiv:1811.09560; the text does not contain it.) The argument is short and close to standard proofs with entropy; so the claim should be "we have not found it stated".

**Verdict: Theorem 1, Corollary 2 and Corollary 5 are new as far as I can tell. Theorem 3 and Proposition 4 are elementary; I did not find them stated.**

## 7. Accepted wording for the sheet
Items (x) and (xi) of Section 12 as proposed, with these changes.
1. In item (x) the part from "In the purely atomic case" to "K is a prism" is better replaced by: "In the purely atomic case K = Σβ_j[−w_j,w_j] (after a dilation c = 1). Choose three summands with probability proportional to β_xβ_yβ_z|det(w_x,w_y,w_z)|. Two of them span the plane of a facet of K, and the law of this facet is the normalised cone-volume measure of K; the law of one summand is the normalised cone-volume measure of ΠK. A short argument with conditional entropies shows that the first law has at least the entropy of the second, with equality only if all w_j but one lie in one plane (an entropy form of the de Bruijn–Erdős theorem). Since K and ΠK can be exchanged, equality holds, and K is a prism."
2. Add: "The entropies are finite; for infinitely many atoms this needs a separate argument." The proposed text does not mention this step, and without it the proof is incomplete.
3. "Still open": "whether every strictly convex solution in ℝ³ is an ellipsoid (known for bodies of revolution and near the ball); in dimension d ≥ 4 the classification beyond polytopes and bodies of revolution."
4. Status word: **partial**. Head line: "in ℝ³ every solution of Π²K = cK that is not strictly convex is a linear image of a prism".
