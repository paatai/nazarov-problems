Curated by Paata Ivanisvili

# Second literature sweep, batch D (N101, N104, N105, N106, N108, N109, N110, N112, N113, N114, N115, N116, N118, N121, N122, N230)

Working time: 21 December 2026, 19:20 PT to the time given at the end of the file. Verdicts are proposals. Everything other than NO CHANGE needs a second, independent check before a sheet is changed.

| Problem | Verdict | One line |
|---|---|---|
| N112 | PARTIAL – NEW RESULT (conditional reduction); the problem stays open | n = 3: with a December 2026 manuscript on the sixth Busemann–Petty problem, a solution in R³ is an ellipsoid as soon as its constant satisfies C ≤ (3/4)\|K\|. The refereed inequality that would give this bound for free (Martini–Mustafaev 2011, Theorem 4) is false: explicit polytope with 38 vertices below. All n: a solution is an ellipsoid as soon as ΠK = CK° (Zhang, November 2026). |
| N230 | PARTIAL – NEW RESULT (claimed, no manuscript found); 7 ∈ S stays open | A web catalogue (revision of 17 Dec 2026) reports a 2026 proof that every straight polyiamond with an odd number of cells tiles some triangle. Corollary: every n has a multiple n·k² in S. |
| N121 | PARTIAL (older results missing in the sheet); the open part is unchanged | Dutkevich 1976 has the sharp planar bound OG/R ≤ 0.4278…, 13 years before Scott; Baronti–Casini–Papini 1997 treat normed spaces. |
| N122 | CLAIMED for n = 3 (unchanged); n ≥ 4 open | No independent verification of the December 2026 manuscript found. |
| N101 | CLAIMED (unchanged) | Nothing refereed, nothing new since 15 December. |
| N106 | CLAIMED (unchanged) | Human expository notes exist, no complete human verification found. |
| N116 | NO CHANGE (plane) | New: exact counterexample in R⁴ (arXiv:2612.32525, 19 Dec 2026). An older local theorem (Makai–Martini 2016) is missing in the sheet. Lead 1 below proposes an exact planar counterexample. |
| N108 | NO CHANGE | Missing in the sheet: Saroglou 2015 (6V ≤ c ≤ 8V in R³), McMullen 1987 (complementary projections), AIM Problem 1.44. |
| N118 | NO CHANGE | The non-integer case is stated as open in a November 2026 preprint too. |
| N113 | NO CHANGE | |
| N114, N115 | NO CHANGE | The question is also Problem 20 of the 2010 AIM workshop; Rusu's thesis is freely available. |
| N109, N110 | NO CHANGE | |
| N104, N105 | NO CHANGE | |

**New postings.** arXiv API, everything submitted 14–22 December 2026: math.MG 87, FA 153, CA 88, DG 213, PR 250, CO 499, OC 223, AP 403, DS 171, NT 247, CV 78, SG 34, math-ph 271, cs.CG 36, GM 8, HO 3, GN 21, SP 43, RT 104. All 2286 title lines were scanned with about 36 keywords (body, bodies, section, projection, ellipsoid, volume product, floating, Mahler, constant width, tiling, polyiamond, congruent, chord, caustic, billiard, zonoid, isoperimetrix, Santaló, dilation, Khinchine, …) and the hits were opened. Relevant for this batch: arXiv:2612.32525 (N116) only.
Outside this batch, for N123: A. Stancu, *The Homothety Conjecture for Centrally Symmetric Bodies of Revolution*, arXiv:2612.31613 (18 Dec 2026). A centrally symmetric convex body of revolution in Rⁿ, n ≥ 3, that is homothetic to one of its floating bodies K_t, 0 < t < |K|/2, is an ellipsoid; in the plane the same holds for centrally symmetric bodies with an axis of symmetry.

---

## N112. The fifth Busemann–Petty problem (h_K(u)·|K∩u^⊥| = C for all u; is K an ellipsoid? n ≥ 3)

**Translations.** Minkowski geometry: "the unit ball is homothetic to its Busemann isoperimetrix, d ≥ 3" (Thompson's book, Problem 7.4.4), Radon curves in higher dimension, inner and outer radii of the ball with respect to the isoperimetrix. Dynamics: fixed points of K ↦ (IK)°. Affine geometry: inscribed cones, minimax inequalities. PDE: a Monge–Ampère type equation for the support function.

**Searches.** arXiv API: "isoperimetrix" 3; "Radon curves" 18; "characterization of ellipsoids" 25; "Busemann–Petty problems" 40. OpenAlex, citing works: ANRY21 10; Milman–Shabelman–Yehudayoff 19; Martini–Mustafaev 2012 9; Martini–Mustafaev 2011 1. Zenodo and figshare for December 2026: 2 relevant items. Web: talks of Yaskin (MCA 2025), Martini–Mustafaev 2020–2026.

**Papers opened.**
- Y. Zhang, *A solution to Petty's polar projection problem*, arXiv:2611.17926 (November 2026; AI assistance disclosed). Theorem 1.1: if Π°K is homothetic to K, then K is an ellipsoid (n ≥ 3). The proof is short; I read it and found it convincing.
- F. D. Fei, *The sixth Busemann–Petty problem in dimension three*, Zenodo, 15 December 2026, DOI 10.5281/zenodo.25217521 (all versions: …25217520), unrefereed, AI assistance disclosed. Full proof read, no gap found. Theorem 2: |K|²·|(IK)°| ≤ 64/27 for origin-symmetric K ⊂ R³, equality iff K is an ellipsoid. Theorem 1: max_u h_K(u)A_K(u) ≥ (3/4)|K|, equality iff K is an ellipsoid (A_K(u) = |K∩u^⊥|). Proposition 3: ∫_K h_{Π(IK)°} ≤ 1.
- H. Martini, Z. Mustafaev, *Estimates on inner and outer radii of unit balls in normed spaces*, Colloq. Math. 123 (2011), 211–217, DOI 10.4064/cm123-2-5, Theorem 4: for every centred convex body B ⊂ R^d, d ≥ 3, some u has λ_{d−1}(B∩u^⊥)·λ_1(B|l_u)/λ(B) ≤ 2ε_{d−1}/ε_d. **This theorem is false for d = 3, see (c).** The error in the proof: it normalises λ(B°) = ε_d and then uses Î_{B°} = I_{B°}, which needs λ(B) = ε_d. The corrected argument gives only Lutwak's inequality min_u h_KA_K ≤ ε_{d−1}ε_d/|K°| (J. Math. Anal. Appl. 176 (1993), 148–155, DOI 10.1006/jmaa.1993.1205).
- H. Martini, Z. Mustafaev, S. M. Zarbaliev, *Some new minimax inequalities for centered convex bodies*, Aequationes Math. 99 (2025), 1143–1152, DOI 10.1007/s00010-024-01109-6. Theorem 3 is the corrected statement (Lutwak's). In Section 1 the maximin value max_K min_u λ_{d−1}(K∩u^⊥)λ_1(K|l_u)/λ(K) is now "a challenging open problem", with the comment "It is reasonable to conjecture that the ellipsoid is the answer to this question as well." The same paper says that only Problem 1 of the Busemann–Petty list "has been solved completely".
- Also seen: Mustafaev, *A minimax inequality for inscribed cones revisited*, Canad. Math. Bull. 67 (2024), 215–221, DOI 10.4153/S000843952300067X (abstract and references only); Martini–Mustafaev, Colloq. Math. 127 (2012), 133–142, DOI 10.4064/cm127-1-10; Mustafaev, Math. Inequal. Appl. 25 (2022), 903–911; *Busemann self-area below the Euclidean value in dimension three*, DOI 10.6084/m9.figshare.35184340 (2 December 2026, unrefereed); Lin–Xiong arXiv:2510.26381; Lin–Tang arXiv:2611.23812. None answers the question.

**What follows.**
- **(a) All n ≥ 3.** Let IK = CK°. Since IK ⊆ ΠK (see Makai–Martini 1996, cited under N109), CK° ⊆ ΠK, that is ψ := h_{ΠK} − C‖·‖_K ≥ 0. If ψ ≡ 0, then K is homothetic to Π°K, and K is an ellipsoid by Zhang's theorem. Moreover ∫_K D²ψ(x)dx = 0: with D²h_{ΠK}(x) = ∫δ(⟨x,v⟩)v⊗v dS_K(v) one gets ∫_K D²h_{ΠK} = ∫A_K(v)v⊗v dS_K = C∫v⊗v/h_K dS_K, and by the divergence theorem this is also C∫_K D²‖·‖_K. So the fifth problem is equivalent to: ψ ≡ 0 for every solution.
- **(b) n = 3.** For a solution, |K|²|(IK)°| = |K|³/C³ ≤ 64/27, so C ≥ (3/4)|K| with equality iff K is an ellipsoid. **Hence the fifth problem in R³ is equivalent to C ≤ (3/4)|K| for every solution.** From the other side, Busemann's intersection inequality gives C ≤ (3/4)|K|·(ω₃²/(|K||K°|))^{1/3}, so by the theorem of Iriyeh and Shibata a solution has 3/4 ≤ C/|K| ≤ (3/4)(π²/6)^{1/3} < 0.886.
- **(c) The maximin conjecture is false in R³.** Take K = conv{(±40,±40,±40); all permutations of (±70,0,0); all permutations of (±53,±27,±27)}: 38 vertices, 36 facets (12 hexagons, 24 triangles), |K| = 965680. At the 12 hexagon normals, such as (1,1,0), h_KA_K/|K| = 9060/12071 = 0.75056; at the 24 triangle normals, such as (27,17,0), h_KA_K/|K| = 2191455/2921182 = 0.75019. The minimum over all u is attained at a facet normal: on the normal cone of a vertex w, h_K(u) = ⟨u,w⟩ is linear, and |u|/A_K(u/|u|) is a norm (Busemann), so {h_KA_K ≥ c} is a convex cone there. Hence **min_u h_K(u)A_K(u) ≥ 0.75019·|K| > (3/4)|K|**, against Theorem 4 of Martini–Mustafaev (2011) and against the conjecture of 2025.
  Check by hand. K is a member of the family obtained from the rhombic dodecahedron D = {|x_i|+|x_j| ≤ 2} by lowering the six pyramids cut off by |x_i| = 2−p from height p to height p−q, 0 < q < p < 1 (here p = 27/40, q = 1/4, scale 40). Then |K| = 16−8p²q. At (1,1,0): h_KA_K = 12−4pq, so the ratio is (3−pq)/(4−2p²q), which exceeds 3/4 exactly when p > 2/3. At (p,p−q,0), with m = 1−q/p and Y = min{(2−q)/(1+m²), 2/(1+m)} ≤ 2−p: the ratio is (2−q)(4Y−Y²−pq)/(8−4p²q). The numbers were also confirmed in exact rational arithmetic from the vertex list, and numerically at 20000 random directions.
  Background: for D itself h_KA_K/|K| = 3/4 on the whole normal cones of the eight cube vertices, and 1 at the coordinate axes. In the plane the same phenomenon is classical (the regular hexagon, a Radon curve, has 2/3 > 2/π).
- **(d) Averages do not help either.** For h_K = 1+εφ with φ a spherical harmonic of degree k on S², λ = k(k+1), c = P_k(0): the average of h_KA_K/|K| over the cone-volume measure is (3/4)(1+ε²⟨φ²⟩(1−λ/2+8c−2cλ)+O(ε³)), and ∫A_KdS_K/(|K|∫dS_K/h_K) is (3/4)(1+ε²⟨φ²⟩(−1−λ/2+4c−2cλ)+O(ε³)). Both brackets vanish for k = 2 and are negative for k = 4, but for k = 6 they are +3.75 and +3 (confirmed numerically). So these averaged inequalities, which hold for all polytopes that I tried, fail near the ball.

**Verdict.** The problem stays open. PARTIAL – NEW RESULT for the two conditional reductions (a), (b), which depend on two unrefereed manuscripts with AI assistance disclosed; (c) is a new observation of this sweep and should be checked independently before use.

---

## N113. The eighth Busemann–Petty problem (f_K = C·|K∩θ^⊥|^{n+1}; is K an ellipsoid? n ≥ 3)

**Translations.** Monge–Ampère equation for h_K with the Radon transform on the right-hand side; curvature images of star bodies (K is a dilate of the curvature image of IK); by injectivity of the cosine transform the condition is equivalent to ΠK = c·Γ(IK), Γ the centroid body operator.

**Searches.** As for N112; arXiv API "curvature image" with "intersection" 2 (irrelevant), "Monge–Ampère" with "Radon transform" 0. The 2025 paper of Martini, Mustafaev and Zarbaliev (see N112) says that of the ten Busemann–Petty problems only the first has been solved completely.

**Verdict.** NO CHANGE. No global result found; the project's theorem on bodies of revolution is not anticipated.

---

## N116. The planar Barker–Larman problem (two convex bodies around the unit disc with equal chords on all its tangent lines)

**Translations.** Billiards and caustics (a circle as a caustic with prescribed string lengths), outer length billiards, twist maps and rational invariant curves, bicycle tracks and Zindler curves, equichordal problem, exponentially small separatrix splitting, tomography with non-central sections.

**Searches.** arXiv API: "Barker" with "Larman" 8; equichordal 13; rational caustics 8; bicycle tracks 14; non-central sections 3; outer length billiard 3; twist map with uniqueness of curves 1; chords tangent to a circle 1; Zindler 2.

**Papers opened.**
- **New:** J. Haddad, *A convex counterexample to the Barker–Larman problem in dimension 4*, arXiv:2612.32525 (19 December 2026). Theorem 1.1: there is an origin-symmetric convex body of revolution K ⊂ R⁴ with B⁴ ⊂ int K, not a ball, all of whose sections by hyperplanes tangent to B⁴ have the same volume λ* = 22.75629…; the meridian is real-analytic and the radial function lies in [1.8896, 2.0651]. Computer-assisted KAM proof, established author, AI assistance disclosed. It answers the one-body question (compare with a ball) in R⁴ in the negative. It says nothing about two planar bodies: in the plane a single body with constant tangent chords is a disc.
- **Older, missing in the sheet:** E. Makai Jr., H. Martini, *Unique local determination of convex bodies*, Acta Math. Hungar. 150 (2016), 176–193, DOI 10.1007/s10474-016-0640-z, arXiv:1602.00959. For the measures of sections tangent to an inner C²₊ body, local uniqueness holds under small C² perturbations of the inner body: a positive answer of a different kind (the inner body varies), not the sheet's question.
- G. Xiong, Y. Ma, W.-S. Cheung: polygons in the plane are determined (cited in the survey of Ryabogin–Yaskin–Zvavitch as earlier than Yaskin 2011); the sheet mentions only the later polytope theorem.
- M. Bialy, S. Tabachnikov, *Remarks on the outer length billiards*, arXiv:2603.05998; C. Fierobe, A. Sorrentino, *On the existence of periodic invariant curves for analytic families of twist maps and billiards*, arXiv:2407.17090: related dynamics, no uniqueness theorem for two bodies.
- The survey ANRY23, Problem 5, is freely available (first sweep: "not freely accessible"): https://www.math.ualberta.ca/~vladyaskin/papers/SurveyANRY.pdf. After its Problems 1–5 (N110, N109, N114, N115, N116) it says: "We do not know the answer to any of these questions even in a small neighborhood of the unit ball."

**Verdict.** NO CHANGE in the plane. Record arXiv:2612.32525 for R⁴ on the sheet, where only Haddad's approximate counterexample (arXiv:2609.10257) is mentioned. The dynamical reformulation gives a concrete plan for the step that the sheet calls missing ("a tame right inverse, of the kind a Nash–Moser scheme requires"), see lead 1.

---

## N108. Fixed points of the projection body operator (Π²K homothetic to K)

**Translations.** Volumes of complementary projections, zonoid algebra and cross products of random vectors, the isoperimetrix of the isoperimetrix (Holmes–Thompson measure), Poisson hyperplane processes, homothety of a polytope to its second projection body.

**Searches.** arXiv API: "projection bodies" since June 2026 22; "projection body" with "fixed points" 3; "zonoid" since September 2026 9. OpenAlex, citing works: Saroglou 2015 6; McMullen 1987 4.

**Papers opened.**
- C. Saroglou, *On the shape of a convex body with respect to its second projection body*, Adv. Appl. Math. 67 (2015), 55–74, DOI 10.1016/j.aam.2015.03.004, arXiv:1409.4347. Theorem 1.2: for a zonoid K ⊂ R³, Π²K ⊆ 8V(K)K, with equality iff K is a centrally symmetric cylinder. Theorem 1.4: h_{Π²K} ≥ 6V(K)h_K for centrally symmetric K ⊂ R³.
- P. McMullen, *Volumes of complementary projections of convex polytopes*, Monatsh. Math. 104 (1987), 265–272, DOI 10.1007/BF01294650. Theorem 3: for centrally symmetric polytopes and d ≥ 3, ΠP = 2P iff P is an orthogonal product of (VP)-polygons and unit segments. (An equation of first order in Π, stronger than Π²P = cP.)
- W. Weil's version of the question is AIM Problem 1.44, http://aimpl.org/fourierconvex/1/.
- Consequence for solutions in R³. If Π²K = cK, then K is a zonoid and c ≤ 8|K|, with equality iff K is a cylinder. With the unrefereed three-dimensional case of Petty's conjectured inequality (Chen–Feng–Li–Xi–Xu, August 2026, DOI 10.5281/zenodo.21828434, Theorem 1.1) also c ≥ (3π²/4)|K|, with equality iff K is an ellipsoid. So **3π²/4 ≤ c/|K| ≤ 8, and both extreme values are settled**; only 7.40 < c/|K| < 8 remains.
- A machine-generated page on a public problem-list site rederives only the product formula.

**Verdict.** NO CHANGE. The three references should be added to the sheet.

---

## N109, N110. Bonnesen and Klee: maximal sections M_K together with projections P_K, in odd dimensions (uniqueness; M_K and P_K both constant)

**Translations.** HA-measurement, cross-section bodies CK, bodies of constant brightness, k-homothetic measurements, "maximal parallel section" functions.

**Searches.** arXiv API: "HA-measurement" 593 (noise, none relevant), "cross-section body" 1, maximal sections of convex bodies 4, constant brightness 27, constant width with constant brightness 6, "Bonnesen" with "Klee" 0. MathOverflow 70391 (2011): "We are still stuck with Bonnesen's question … in odd dimensions".

**Papers opened.** E. Makai Jr., H. Martini, *On bodies associated with a given convex body*, Canad. Math. Bull. 39 (1996), 448–459, DOI 10.4153/CMB-1996-053-7: IK ⊆ CK ⊆ ΠK; if IK and CK are both balls, then K is a ball; for d ≥ 3 generically CK ⊂ int ΠK. E. Makai Jr., H. Martini, T. Ódor, *Maximal sections and centrally symmetric bodies*, Mathematika 47 (2000), 19–30, DOI 10.1112/S0025579300015680: if all maximal sections pass through one point, the body is symmetric about it. Neither treats the pair (M_K, P_K) of the question in odd dimensions.

**Verdict.** NO CHANGE.

---

## N114, N115. Gardner's Problem 7.6: central sections of origin-symmetric convex bodies in R³ with constant, or equal, perimeters

**Translations.** Metrics on S² all of whose great circles have the same length (Zoll type, projective Finsler metrics), nonlinear Funk transform, local stereology, geometric tomography.

**Searches.** arXiv API: perimeters of sections of convex bodies 6 (irrelevant); great circles, metric, length 4; Finsler with Zoll and projective 3; local stereology 2; "nonlinear Funk" 0.

**Papers opened.**
- A. Rusu, *Determining starlike bodies by their curvature integrals*, thesis, University of South Carolina, free at https://people.math.sc.edu/howard/Theses/rusu.pdf. Theorem 7: analytic deformations of the ball with the same k-th section function are trivial, all k; her Problem 8 is N114.
- Gardner's update, version 3.0 (14 September 2026): "The problem as stated, in all its versions, is still open."
- The question is also Problem 20 (R. Gardner) of the AIM workshop *Mahler's conjecture and duality in convex geometry* (August 2010); the PDF on aimath.org is now 404, the text was read on a public problem-list site. That site also carries a machine-generated note with local injectivity on finite-dimensional families, weaker than the project's C² theorem.
- A. Giannopoulos, A. Koldobsky, *Tomography of Measures on Convex Bodies*, De Gruyter 2026, DOI 10.1515/9783111360508: not accessible; Chapter 7 should be looked at when a copy is available.

**Verdict.** NO CHANGE for both.

---

## N118. The Koldobsky–Paouris–Zymonopoulou conjecture (Busemann's intersection inequality for k-intersection bodies, 1 < k < n/2; open when k does not divide n)

**Translations.** Sharp Hausdorff–Young inequalities for homogeneous functions, SL(n)-intertwining operators and Cos^λ transforms, extremizers of the k-plane transform, affine Hardy–Littlewood–Sobolev inequalities, L_p Blaschke–Santaló inequality for −1 < p < 0.

**Searches.** arXiv API: k-intersection bodies 9; L_p intersection bodies 3; intersection inequality 7; k-plane transform extremizers 5; affine HLS 3. OpenAlex, citing works: Adamczak–Paouris–Pivovarov–Simanjuntak 2024 11; Haddad–Ludwig 2025 16; Yaskin 2024 4.

**Papers opened.**
- D. Langharst, A. Manui, A. Zvavitch, *On the Fourier mean bodies of a convex body*, arXiv:2601.20117 (v3, November 2026). Theorem 15 gives the sharp affine inequality for F_pK only for 0 < p ≤ 1 with n/p ∈ N, and "We do not know if (19) can hold for any p > 1". The paper calls n/|p| ∈ N the state of the art for the L_p Blaschke–Santaló inequality with −1 < p < 0. F_pK is, for indicator functions, the quantity that remains on our sheet, so the case of non-integer n/k is open there too.
- G. Paouris, P. Pivovarov, P. Simanjuntak, *Empirical dual volumes*, arXiv:2608.06081 (among other things a new proof of Busemann's intersection inequality); S. Ellmeyer, G. C. Hofstätter, *Complex L_p-intersection bodies*, arXiv:2304.00794; B. Rubin, Adv. Math. 2019 (norm estimates for k-plane transforms, a different inequality). None covers the non-integer case.

**Verdict.** NO CHANGE.

---

## N121. Other size functionals and other pairs of centres (centroid, centroid of the boundary, circumcentre, …)

**Translations.** Chebyshev centre against mean and median in normed spaces, Klamkin–Neuman type problems, robust statistics (distance of mean and midrange), asymmetry measures.

**Searches.** OpenAlex, citing works: Scott 1989 3; Nazarov–Ryabogin–Yaskin 2025 4; Myroshnychenko–Tatarko–Yaskin 2024 5. arXiv API: several queries, 0–10 hits each. Web and Math-Net.Ru: the paper of Dutkevich.

**Papers opened.**
- **Yu. G. Dutkevich**, *Deviation of the centroid of a convex figure from the center of the circumscribed disk*, Mat. Zametki 19 (1976), no. 2, 161–164; English: Math. Notes 19 (1976), 97–99, DOI 10.1007/BF01098739. Sharp planar bound OG/R ≤ 0.4278…. This is Scott's planar theorem (1989), 13 years earlier. Match check: maximising over h the height of the centroid of conv({±p} ∪ {x ∈ B² : ⟨x,u⟩ ≥ h}), p ⊥ u, gives 0.427873 at h = 0.6418.
- M. Baronti, E. Casini, P. L. Papini, *Centroids, Centers, Medians: What is the Difference?*, Geom. Dedicata 68 (1997), 157–168, DOI 10.1023/A:1004934900506. Finite sets in normed spaces: ‖c−g‖ ≤ r; ‖m−c‖ ≤ 2r in strictly convex spaces and ≤ r in Hilbert spaces (c Chebyshev centre, g mean, m median, r radius).
- A. S. Tokmachev, *Inequalities for convex functions of random points inside and on the boundary of convex bodies*, arXiv:2607.08869: related, does not give new sharp constants for the pairs on the sheet.

**Verdict.** PARTIAL: two older results are missing in the sheet (credit for the planar centroid–circumcentre bound goes to Dutkevich). Nothing found on the mean width for d ≥ 3 or on other pairs; what the sheet lists as open stays open.

---

## N122. The Blaschke–Lebesgue problem in dimension n ≥ 3

**Translations.** Optimal control and shape optimisation of bodies of constant width, isodiametric-type inequalities, Meissner bodies, ball polyhedra, spindle convexity.

**Searches.** arXiv API "Blaschke–Lebesgue" 15; new postings 14–22 December: none. Status pages of 13–16 December 2026 say that Liu's proof awaits independent verification. A label "conflicting claims" on one of them concerns only the separate statement about tetrahedral symmetry and is not a refutation.

**Papers opened.** M. Liu, *The minimum volume of a body of constant width in three dimensions*, Zenodo, 12 December 2026, DOI 10.5281/zenodo.25122121, Theorem 1.1 (Meissner's conjecture with equality cases), unrefereed, AI assistance disclosed (already in the first sweep). Related, not decisive: B. Bogosel, arXiv:2608.26395 (extremal diameter graphs in 3D); A. Hall, A. Prymak, C. Sujsuntinukul, arXiv:2606.30960 (spherical version, exponential bounds); M. G. Mercado-Flores, M. Raggi, E. Roldán-Pensado, arXiv:2510.16672 (a four-dimensional body of constant width).

**Verdict.** CLAIMED for n = 3 (unchanged); n ≥ 4 open.

---

## N101. Reinhardt's conjecture

**Translations.** Critical determinants of centrally symmetric convex domains, optimal control in the hyperbolic plane, worst flat Finsler torus for the Busemann area, minimal lattice packing density.

**Searches.** arXiv API: Reinhardt with packing 5; "smoothed octagon" 3; nothing new since 15 December.

**Papers.** The four 2026 items of the first sweep: Vu-Le (machine-checked formal proof, "No person has checked it"); F. Xue, arXiv:2611.21470, Theorem 1.1; L. Schmutz, DOI 10.5281/zenodo.24268922, Theorem 1.1; T. C. Hales, *Streamlining Three Recent Proofs of the Reinhardt Conjecture* (25 November 2026). All are unrefereed and declare substantial AI involvement. New detail: Schmutz notes that two statements of Hales–Vajjha (arXiv:2405.04331) need corrections.

**Verdict.** CLAIMED (unchanged).

---

## N106. Symmetric Mahler conjecture

**Translations.** Symplectic capacities (Viterbo-type inequality), volume product, Hanner polytopes, matrix Mahler inequalities, flag numbers.

**Searches.** arXiv API since October 2026: "Mahler" with "convex" 6; "Hanner" 2; "volume product" 6. Web: expository notes and verification reports.

**New since the first sweep.** R. Assouline has public expository notes on the October 2026 proof (updated 23 October 2026) and says that he has not completely verified it; E. Kienzle has a public illustration of the argument. No complete human verification found. D. M. Jimenez Cuevas, arXiv:2612.27953 (17 December 2026; flag numbers against volume), does not concern the inequality of N106.

**Verdict.** CLAIMED (unchanged): the unrefereed manuscript of 22 September 2026, made public on 6 October 2026, with a formalisation (reference in the first sweep, `E.md`).

---

## N104, N105. Sharp dilation-type inequalities (Bobkov–Nazarov): from the dimension-free form to the sharp form; a proof by transport

**Translations.** Remez-type inequalities, the geometric Kannan–Lovász–Simonovits lemma, weak functional inequalities, needle decomposition against optimal transport, isoperimetry for "ε-interiors", distributional inequalities for polynomials on convex bodies.

**Searches.** OpenAlex, citing works: Bobkov–Nazarov 2008 21; Fradelizi 2009 33; Tsuji 2021 1; Tsuji 2024 0. arXiv API: "dilation inequality" 10 (only Tsuji's papers are relevant), other queries 0–5.

**Papers opened.** Kalinin, Funct. Anal. Appl. 2021, DOI 10.1134/S0016266321040031; M. I. Ganzburg, J. Anal. Math. 2018, DOI 10.1007/s11854-018-0044-9: both use localisation, not transport. J. Melbourne's thesis (University of Minnesota 2015, hdl 11299/175262) says that transport gives only a slightly weaker variant.

**Verdict.** NO CHANGE for both.

---

## N230. Cutting an equilateral triangle into n congruent pieces (S = the set of such n; is 7 ∈ S?)

**Translations.** Tilings by polyiamonds, tiling groups, tiling numbers of triangles and elliptic curves, Russian olympiad and Kvant literature, integer sequences.

**Searches.** arXiv API: "polyiamond" 16; "congruent polygons" with triangle 4; "congruent pieces" 4; "congruent parts" 3; heptiamond or pentiamond 2; monohedral with triangle 2; "mutually congruent" with partition 2. Zenodo "polyiamond" 5. MathOverflow: questions 424893, 471038 and the 60 latest posts of T. Chow.

**Papers and pages opened.**
- G. Sicherman, *Tiling a Triangle with a Polyiamond*, https://www.sicherman.net/mtriangle/index.html (revised 17 December 2026; also /mirtriangle/index.html): in 2026 Timothy Chow, with AI help, proved M. Reid's conjecture that every straight polyiamond with an odd number of cells tiles some equilateral triangle. **I found no manuscript.** P. Kagey's Problem 78 (https://peterkagey.com/problems/078/) is the same question.
- **Corollary, if the claim is right.** Let m be odd and squarefree. The straight polyiamond with m cells is a trapezoid with a mirror axis. If it tiles the triangle of side N, the number of tiles is N²/m, so N = mj and mj² ∈ S; cutting every tile along its axis gives 2mj² ∈ S. Since S is closed under multiplication by squares, **for every n there is k with n·k² ∈ S.** Without the claim, the known heptiamond tilings already give 14j² ∈ S for j ≥ 36 (not in the sheet).
- OEIS A397706 (A. Ferudun, 29 September 2026; also A399345): tilings of the triangle of side n by n congruent *connected* polyiamonds. a(n) = 0 for n ≡ 2 mod 4 (proof); for n ≤ 32 only n = 1, 3, 4, 9, 12, 16, 24, 25, 27 occur; conjecture a(p) = 0 for primes p > 3 (checked for p ≤ 31). This anticipates the part of the project's side-7 and side-11 computations that concerns connected tiles made of cells; the results on disconnected and barycentric tiles are not anticipated.
- Z. He, DOI 10.5281/zenodo.25121319 (12 December 2026, unrefereed): counting of tilings, no new existence result.
- Openness: Kvant 2025, no. 7, 59–60, DOI 10.4213/kvant4664: «Можно ли разрезать равносторонний треугольник на 7 или, скажем, на 11 равных частей – никто не знает!»; MathOverflow 471038.
- **Correction to the first sweep:** MathOverflow 424893 ("5 is possible, and 13, but 7 is elusive") is about cutting *some* triangle, not the equilateral one. So 13 is not known for the equilateral triangle.

**Verdict.** PARTIAL – NEW RESULT (claimed; no manuscript located). The question 7 ∈ S and the description of S stay open.

---

## Promising leads (for the constructors)

**1. N116: an exact counterexample in the plane, near the disc of radius √2.** Let ∂K = {(1+iR(u))e^{iu}} with R > 0 of period π (R(u) is the length of the tangent segment from the point of ∂K to the point e^{iu}; R ≡ 1 is the disc of radius √2). Put g(S) = 2arctan S − π/2 and D[S](u) = S(θ) − S(u), where θ+g(S(θ)) = u.
- *Exact reduction.* The chord of K touching the unit circle at e^{iu} has length ℓ(u) = R(u)+R(θ'), θ'+2arctan R(θ') = u, and ℓ(u+π/2)−ℓ(u) = D[R](u) − D[R(·−π/2)](u) (checked numerically to 10⁻¹¹). So K and its rotation K' by π/2 have the same tangent chords iff D[R] = D[R(·−π/2)] =: f; then f has period π/2. And D[R] = f iff the graph of R is invariant under the exact symplectic twist map F_f(u,S) = (u−g(S+f(u)), S+f(u)).
- *What is needed.* A small f of class C^r and period π/2, with one hyperbolic fixed point (P,1) per period (f(P) = 0, f'(P) < 0), such that the upper and the lower separatrix between neighbouring hyperbolic points are both unsplit. Then let R be the upper separatrix over [P,P+π/2] and the lower one over [P+π/2,P+π]. R is C^r (at the hyperbolic points it runs along one invariant manifold), D[R] = f, and R(·−π/2) ≠ R.
- *Size of the error.* For analytic f = δ²v' both splittings are exponentially small in 1/δ (upper bounds of Fontich and Simó, Ergodic Theory Dynam. Systems 10 (1990), 295–318, DOI 10.1017/S0143385700005563). For f = −δ²sin 4u the upper and lower splittings are 2.1·10⁻⁶ and 1.9·10⁻⁴ (δ = 0.3), 9.7·10⁻⁸ and 9.6·10⁻⁶ (0.25), 5.7·10⁻¹⁰ and 1.2·10⁻⁷ (0.2).
- *Linearised equation.* Correct f by f₁ = V₁' with V₁ supported in [a,b] away from the hyperbolic points; this is possible iff ∫f₁ = 0, and the invariant manifolds near P do not change. Let x be the time along the lower separatrix, u = u(x), and w(x) = V₁(u(x)). To first order the two loops close iff
  Σ_n w(x+n) = p(x)+const and Σ_{x: x+ζ(x) ≡ t mod 1} w(x) = q(t)+const, with ζ(x) = (2/3)u(x)+O(δ),
  for given exponentially small p, q. (The times along the two loops add up to −2u/3 because the kinetic energy G(1+s) = s²/2−s³/6+…, G' = g, is not even in s; I derived this from the interpolating flow and it agrees with the numerics.)
- **Lemma to prove (this is the "tame right inverse" that the sheet calls missing).** The map from w ∈ C_c^r to the pair of sums in (C^r(R/Z)/const)² is onto, with a right inverse bounded by a power of 1/δ, for every r. *Not proved.* Evidence, for low frequencies only: with 256 test functions on [0.04,1.53] and output frequencies k ≤ 7 (δ = 0.3, 0.2, 0.15) or k ≤ 15 (δ = 0.3), all singular values of the linearised map are at least 0.31, apart from at most one, which belongs to the constraint ∫f₁ = 0, and the norm of the right inverse does not grow with k. With 64 test functions the map is badly conditioned, so many functions are needed. High frequencies were not tested. Sketch: moving a bump of w by n periods does not change the first sum and moves its contribution to the second one by ζ(x+n)−ζ(x). These shifts fill [0,π/3] with gaps O(δ), and π/3 > 1/2, so for every frequency 1 ≤ k ≲ 1/δ there are shifts s with ks ≡ 1/2, which gives solvability there. For higher frequencies use that ζ' is not constant: compositions of about 1/δ shifts contain maps with a hyperbolic fixed point, and transport along expanding branches should give a Lasota–Yorke inequality, so a closed range of finite codimension; it then remains to see that the codimension is 0.
- *Conclusion.* With the lemma, also for f near f₀, a Nash–Moser scheme (Hamilton, Bull. AMS 7 (1982), 65–222) should close, because the error is exponentially small and the constants should be powers of 1/δ. A fixed-point argument with frozen orbits does not close directly: the orbits react to f₁ at first order.
- *Test.* δ = 0.25, correction = bump function times a Chebyshev series on [0.04,1.53]: the defect of the chord condition falls from 8.3·10⁻⁶ to 8.9·10⁻¹³, while sup|ρ_K−ρ_{K'}| = 0.346 and ρ_K ∈ [1.254,1.611].
- *Statement to prove.* For every r and every small δ > 0 there is a centrally symmetric strictly convex planar body K of class C^r, Cδ-close to √2B² in C^r, with B² ⊂ int K, such that K and its rotation by π/2 have equal chords along every tangent of B², and K is not invariant under this rotation. This would answer Problem 5 of ANRY23 (two different bodies with equal chords exist, even close to a disc), so uniqueness in N116 would fail.

**2. N112, n = 3: the sign of C − (3/4)|K| for solutions.** By (b) the problem in R³ is equivalent to C ≤ (3/4)|K| for every solution of IK = CK°. By (c), (d) this cannot come from an inequality valid for all bodies, neither for min_u h_KA_K nor for the two natural averages; the equation must be used. Two ways: (i) show ψ ≡ 0 in (a) from ψ ≥ 0 and ∫_K D²ψ = 0; (ii) a counterexample: let c(K) be the largest c with c|K|K° ⊆ IK. The maximum of c over all origin-symmetric K ⊂ R³ exists by affine invariance and is larger than 3/4, so a maximiser is not an ellipsoid; if c(K)|K|K° = IK for a maximiser, the fifth problem has a negative answer in R³. Best value found: c ≥ 0.754 for a polytope with the symmetry group T_h and 8 orbits of facets (floating point, not certified; there h_KA_K/|K| still varies between 0.754 and 0.804, so this body is not a solution). A Newton search for solutions without rotational symmetry was started and stopped before it gave statistics; it supports no conclusion.

**3. N112, all n ≥ 3.** Statement to prove: if IK = CK° and ψ = h_{ΠK} − C‖·‖_K, then ψ ≡ 0. Known: ψ ≥ 0, ψ is even and 1-homogeneous, ∫_K D²ψ = 0. Then K is an ellipsoid by Zhang's theorem.

**4. N230: a readable proof that every square class meets S.** For odd m = 2k+1 show that from the vector (1,3,…,2R−1) ∈ (Z/m)^R, for some R divisible by m, a constant vector can be reached by the following moves on k+1 consecutive entries: [a,a+2,…,a+2k] → [a+2,…,a+2k,a+2k+1]; [a+1,a+2,a+4,…,a+2k] → [a+2,a+4,…,a+2k+2]; [a,…,a] → [a+1,a+2,…,a+2]; [a,…,a,a+1] → [a+2,…,a+2]. (The entries are the lengths, mod m, of the rows of the uncovered part; the moves are the ways to place a tile.)

**5. N108, n = 3.** For a solution of Π²K = cK, c/|K| = 4R_K(e) for every direction e, with R_K(e) = (∫A_e^{1/2})²/(h_K(e)|K|), A_e the areas of the sections orthogonal to e. Show that this in a single direction e forces a body of revolution or a cylinder (compare Saroglou, Corollary 5.5), and then use the project's classification for bodies of revolution.

**6. N121.** The sharp constant for |centroid − circumcentre|/R in R^d is conjecturally the maximum over h of the height of the centroid of conv({±p} ∪ {x ∈ B^d : ⟨x,u⟩ ≥ h}), as in Dutkevich's theorem for d = 2.

---

## Corrections and additions proposed for the sheets
- N112: add Fei (n = 3), Zhang, Martini–Mustafaev–Zarbaliev 2025; do not cite Theorem 4 of Martini–Mustafaev 2011.
- N116: add arXiv:2612.32525 (R⁴) and Makai–Martini 2016.
- N108: add Saroglou 2015, McMullen 1987, AIM Problem 1.44.
- N121: add Dutkevich 1976 and Baronti–Casini–Papini 1997.
- N230: add the report on Reid's conjecture, OEIS A397706 and Kvant 2025; correct the reading of MathOverflow 424893.
- N109, N110, N114, N115, N116, N118: the survey ANRY23 is freely available (link in the N116 block).

## Links checked (21 December 2026)
- HTTP 200: arXiv 2612.32525, 2612.31613, 2611.17926, 1409.4347, 1602.00959, 2601.20117, 2608.06081, 2304.00794, 2510.26381, 2607.08869, 2611.23812, 2603.05998, 2407.17090, 2608.26395, 2606.30960, 2510.16672, 2612.27953; DOI 10.1007/BF01098739, 10.1023/A:1004934900506, 10.1007/BF01294650, 10.1016/j.aam.2015.03.004, 10.1007/s10474-016-0640-z, 10.4213/kvant4664, 10.1007/s00010-024-01109-6, 10.4153/S000843952300067X, 10.1134/S0016266321040031; the Sicherman pages, Kagey 78, aimpl.org, Rusu's thesis, the ANRY survey, MathOverflow 70391.
- Read in the browser tool because the command line gets 403: oeis.org, the Zenodo records. 10.1112/S0025579300015680: 403, read from the authors' PDF. 10.4064/cm123-2-5 and 10.4064/cm127-1-10: the resolver answered 502 today; the metadata agree with Crossref, and the first paper was read in full. 10.1515/9783111360508 and 10.6084/m9.figshare.35184340: 202; 10.1007/s11854-018-0044-9: 302.
- 404: the problem list of the 2010 AIM workshop on aimath.org.

Scripts behind N112 (c), (d) and lead 1 (temporary files, outside the repository): `/tmp/sweep2D/bp5/exact_cex.py` (exact rational check of the polytope), `/tmp/sweep2D/bp5/smooth6.py`, `/tmp/sweep2D/n116/`.

The 2011 theorem that fails (N112 (c)) is not used in any text of this repository (text search over all .tex, .md and .yaml files).

Finished: 21 December 2026, 21:10 PT.
