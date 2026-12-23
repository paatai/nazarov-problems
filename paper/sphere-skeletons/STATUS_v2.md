# Status — paper/sphere-skeletons

**Current version: 2.1 (credits to Tyurin added; see the last section).** The text down to that section describes versions 1 and 2.

**Version 2: FINAL** (passed two independent version-2 paper audits; both re-reviews of revision 1 PASS on main.tex md5 60028d5b…,
main.pdf md5 5022f862…, 34 pp.). Version 2 supersedes version 1 (commit ceb7129). Credit as recorded in `targets/sphere-skeletons/AUDIT.md`:
Theorems 8.14, 8.19, 8.21 and Proposition 8.23 new as far as we can tell; Conjecture C and N ≥ 4 open (N069 PARTIAL). Marked final 2026-12-07 18:49 PT.

The text from here down to the section "Version 2" is the record of version 1 (final on 2026-12-07; 21 pp.; md5s in "Status"
below), kept unchanged. Its section and theorem numbers are those of version 1. The record of version 2 is the section "Version 2"
at the end.

- Target: sphere-skeletons (P037-Q7; problem N069; ATT-nsv-allocation-maxima-graph). The target is Question 12.6 of Nazarov, Sodin
  and Volberg, *Transportation to random zeroes by the gradient flow* (Geom. Funct. Anal. 17 (2007), no. 3, 887–935;
  arXiv:math/0510654v3), §12.4 "The skeleton topology". It asks for all skeletons of the gradient flow on Ĉ of
  V(z) = Σ log|z − a_i| − (N/2) log(1+|z|²), for N independent uniform points, that are realised with positive probability.
  - The paper quotes the passage verbatim, including Question 12.5 for context, from `data/src/P037/section12.tex`, lines 84–106.
    This is printed pp. 50–51 (PDF pp. 52–53) of `data/pdf/P037.pdf`.
  - It also quotes Holden–Peres–Zhai's sentence on this question verbatim (arXiv:1704.08238v2, §1.1).
- Answer, with the scope of `targets/sphere-skeletons/AUDIT.md` (coordinator's conclusion, 2026-12-07 11:07 PT): **partial**.
  - Structure. For every Morse–Smale configuration (all critical points nondegenerate, no saddle connection), the skeleton K_A is a
    connected multigraph embedded in S², and its faces are the N basins, which are open discs of area 4π/N. Moreover:
    - S = N + M − 2;
    - an edge is an isthmus exactly when it belongs to a loop saddle;
    - two non-isthmus edges form a cut exactly when their saddles are parallel edges of the zero graph;
    - a vertex of degree 1 hangs in a point-free region of area 2θ/N;
    - a vertex of degree 2 that carries a loop forces N = 2.
  - Bounds. For N ≥ 3: M ≤ 2N − 4, S ≤ 3N − 6 and at most 5N − 10 critical points. These bounds are sharp for N = 3, 4, 6, 12.
  - Small N. 𝒯₁ and 𝒯₂ have one type each. The figure-eight and the theta graph lie in 𝒯₃, and 𝒯₃ is contained in the six maps of
    Figure 1.
  - Families. The following are realised: dipoles; the 1-skeletons of the tetrahedron, cube and dodecahedron; petal bouquets; and
    nested bouquets.
  - **Open:**
    - whether almost every configuration is Morse–Smale (Conjecture 3.1 = Lemma P of the target; Corollary 3.2 is conditional on it);
    - Conjecture 9.1 (𝒯₃ = {figure-eight, theta}; numerical evidence only);
    - 𝒯_N for N ≥ 4 (Questions 9.3, 9.4).
  - The abstract, §1.5 and §9 all say this.
  - Question 12.6 is answered for Morse–Smale configurations only, and the paper says so (Remark 1.3(b), end of §3).
- Paper: `main.tex` / `main.pdf`, **21 pp.**, titled "Skeletons of gravitational allocation for random points on the sphere".
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`). PDF Author is "Curated by Paata Ivanisvili", with
    Creator and Producer empty.
  - Built with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. The build was done in /tmp;
    there are no auxiliary files in the paper folder.
  - The only mention of companies or software agents is the required last line before the bibliography.
  - Structure:
    - §1: question, setting, Definitions 1.1–1.2, Remark 1.3, main results (Theorems 1.4, 1.7–1.9, Propositions 1.5, 1.6,
      Figure 1), relation to known results, open problems;
    - §2: preliminaries (formulas, the polynomial field Y_A, arrival at the points of A, limits of gradient curves, plane topology);
    - §3: genericity and realisation (Conjecture 3.1, Corollary 3.2);
    - §4: the structure theorem;
    - §5: critical points;
    - §6: small N;
    - §7: families, and Theorem 1.7(d);
    - §8: numerical evidence;
    - §9: open problems.
- Written from `targets/sphere-skeletons/`: `NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md` and
  `blind_reconstruction.md`. Conventions and the plane-topology facts follow the project paper `paper/skeleton-topology/` [Iva3].
  - Numbering from the target to the paper:
    - Theorem 1 → Theorem 1.4 (§4);
    - Propositions 2, 3 → Propositions 1.5, 1.6 (§3);
    - Lemmas 3.1, 3.2 → Lemmas 5.1, 5.2 (Theorem 1.7(a), (b));
    - Lemma 3.3 → Lemma 5.5;
    - Theorem 4 → Theorem 1.7(c), (d), with Lemma 5.4 and §7.2;
    - Theorem 5 → Theorem 1.8 (§6);
    - families → Theorem 1.9 (§7);
    - Lemma P → Conjecture 3.1;
    - Conjecture C → Conjecture 9.1.
  - Fixes applied:
    - F1 and F2 (Theorem 1.4(e)); F2 is proved by Lemma 2.3(b);
    - F3 (the proof of Corollary 3.2 is indexed by the saddle connection);
    - F4 (Lemmas 5.1 and 5.2 allow a point of A at ∞; used for N = 3 and for the petals);
    - F5 (petals are not nested, §7.3);
    - F6 (local degrees in Lemma 5.4);
    - the blind correction ("nondegenerate" in Theorem 1.7(b); counterexample in Remark 5.3).
  - For N = 3 the paper uses the constructor's family {t, −t, ∞}. The blind reconstruction used {−t, 0, t}; the two are related by
    the rotation z ↦ 1/z.
  - Literature tags follow `audit_hostile.md` (§0 and §4):
    - Theorem 1.4(c) is KNOWN (HPZ, Proposition 1);
    - Proposition 1.5 is KNOWN (Sun, Theorem 1.4);
    - Proposition 1.6 is standard (Peixoto);
    - the local criterion of Theorem 1.7(b) is KNOWN in an equivalent form (CGS18, Theorem 2);
    - Theorem 1.7(c) uses the Khavinson–Neumann method and is partly KNOWN: the bound (N − 1)² + 1 from Kidambi's thesis covers
      N = 3, 4;
    - "new as far as we can tell": Theorem 1.7(c) for N ≥ 5, Theorem 1.4(f), Theorem 1.8(c) and Theorem 1.9;
    - the paper also says that the Platonic critical points may be known in the point-vortex literature, which was not searched
      exhaustively.
- Numerics:
  - §8 quotes the experiments of `constructor_A.md` §6 (the first program; Table 1) and `audit_hostile.md` §3.2, §3.4 (the second
    program: N = 3, 4 sampling, and the best-M search for 4 ≤ N ≤ 20). They were not re-run for the paper.
  - They are labelled as evidence only. The near-tie re-runs of the second program and the small size of its best-M search are
    stated.

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to the coordinator's conclusion in `AUDIT.md`, where "hostile + blind" and
"hostile only" are as there. "BEYOND" means beyond the verified list: these items need a blind check by the paper audits.

| Item | Statement | Status |
|---|---|---|
| §1.1–1.2, Defs. 1.1–1.2, Rem. 1.3 | Verbatim quotations; Morse–Smale, skeleton K_A, zero graph G_A, type, 𝒯_N; reading "all possible skeletons" as types; mirror images; 𝒯_N = types of MS configurations | from the sources; definitions as in `NOTE.md` §2 and [Iva3]. Remark 1.3 BEYOND (elementary) |
| Thm 1.4(a) | S = N + M − 2 if all critical points are nondegenerate | verified (hostile + blind); Poincaré–Hopf |
| Thm 1.4(b) | K_A connected embedded multigraph, M vertices, S edges; faces = the N basins (open discs); G_A the geometric dual | verified (hostile + blind) |
| Thm 1.4(c), Lemma 4.1 | Every basin is open, homeomorphic to ℝ², of area 4π/N (every configuration) | KNOWN (HPZ Prop. 1); verified (hostile + blind) |
| Thm 1.4(d) | isthmus ⇔ same face on both sides ⇔ loop saddle; for non-loop saddles s ≠ t, {e_s, e_t} disconnects ⇔ δ(s), δ(t) parallel | verified (hostile + blind) |
| Thm 1.4(e) | Degree-1 vertex: loop saddle, Jordan curve J, point-free component D of area 2θ/N | verified with F1, F2. BEYOND: F2 proved by Lemma 2.3(b) (polar ODE), not by Hartman's C¹ linearisation |
| Thm 1.4(f) | Both sides of a loop contain points of A; degree 2 ⇒ N = 2 and K_A = the loop; degree 3 ⇒ the other edge is an isthmus | verified (hostile + blind); NEW as far as we can tell. First clause proved by Liouville's formula (constructor: Green's formula) |
| Lemmas 2.1–2.4, (P1)–(P3), Lemma 2.5 | Formulas; Y_A = Ψ_A X_A; trapping discs; limits of gradient curves; plane topology; isthmus ⇔ same face | standard tools of the verified proofs and [Iva3]. Lemma 2.3(b) BEYOND |
| Lemmas 4.2–4.4 | (M1)–(M3); the two sides of an edge (Hartman–Grobman); K_A is an embedded multigraph, every maximum has degree ≥ 1 | part of the verified proof of Theorem 1 |
| Prop. 1.5 | Almost every configuration has only nondegenerate critical points | KNOWN (Sun Thm 1.4 via roots ↔ coefficients); verified (hostile + blind). The direct Sard proof is the blind's S2 argument |
| Prop. 1.6 | MS configurations are open, the type is locally constant, 𝒯_N = types of MS configurations | standard (Peixoto); verified (hostile only) |
| Conj. 3.1, Cor. 3.2 | No persistent saddle connection (= Lemma P); conditionally, a.e. configuration is MS | Conjecture 3.1 open. Corollary 3.2: covering indexed by the connection (F3). BEYOND: the written proof, with the real-analytic splitting function via [CFL03] |
| Thm 1.7(a) = Lemma 5.1 | Critical points = fixed points of f = conj ∘ R in Ĉ; deg R = N − 1; a point of A may be at ∞ (F4) | verified (hostile + blind) |
| Thm 1.7(b) = Lemma 5.2 | det Hess = φ₀²(1 − \|R′\|²), tr = −2φ₀; a nondegenerate critical point is a maximum iff \|R′\| < 1 | verified with the blind correction; local criterion KNOWN (CGS18 Thm 2) |
| Remark 5.3 | A = {±1/√3, ±i}: z = 0 is a degenerate strict local maximum with \|R′(0)\| = 1 | example from the blind reconstruction. BEYOND: the expansion and the strictness argument (checked in `code/check_exact.py`) |
| Lemma 5.4 | At most 2n − 2 points with r(z) = z̄ and \|r′(z)\| < 1 (Fatou) | verified (hostile + blind; F6) |
| Thm 1.7(c) | M ≤ 2N − 4, S ≤ 3N − 6, M + S ≤ 5N − 10 (N ≥ 3) | verified (hostile + blind); partly KNOWN (KN/LSL method; Kidambi for N = 3, 4); NEW for N ≥ 5 as far as we can tell |
| Lemma 5.5 | k nondegenerate critical points and one more ⇒ k + 1 ≤ 5N − 10 | verified (hostile only). BEYOND: index count by winding numbers in the plane (constructor: Lefschetz number on Ĉ) |
| Remark 5.6 | (a) bounds for every configuration from [LSL15, Thm 1.1]; (b) (N − 1)² + 1 [Kid99]; (c) M ≤ 2N − 4 ⇔ Σ(deg − 3) ≥ 0, and the Euler bound if G_A were simple | (b) KNOWN (`audit_hostile.md` L9). (a), (c) BEYOND |
| Lemmas 6.1, 6.2 | Symmetry: rotations give critical points (scalar Hessian if the angle ≠ π); mirror circles are invariant; arcs of mirror circles are separatrices | tools of the verified family proofs, stated as lemmas |
| Thm 1.8(a), (b) | 𝒯₁: one vertex; 𝒯₂: one vertex with one loop | verified (hostile + blind). BEYOND: antipodal pairs are not MS |
| Thm 1.8(c), Thm 1.7(d) for N = 3 | {t, −t, ∞}: theta for t² < 2/3 (M + S = 5), figure-eight for t² > 2/3; 𝒯₃ within the six maps of Figure 1 | verified (hostile with F4; blind with {−t, 0, t}); NEW as far as we can tell. BEYOND: the case analysis as written (corners of faces) |
| Thm 1.9(a) | Dipoles D_N (N points on a circle of latitude) | verified (hostile only) |
| Thm 1.9(b), Thm 1.7(d) for N = 4, 6, 12 | Platonic: maxima at face centres, saddles at edge midpoints (eigenvalues in (7.1)), nothing else; K_A = tetrahedron, cube, dodecahedron | verified (hostile only); eigenvalues re-derived exactly in `code/check_exact.py` |
| Thm 1.9(c) | Petal bouquets under (7.2) | verified with F4, F5 (hostile only). BEYOND: the sector argument for the adjacency of the loop ends |
| Thm 1.9(d) | Nested bouquets from real clusters εb | verified (hostile only). BEYOND: the direct proof of the cyclic order (graphs Θ_k), instead of duality |
| §8, Table 1 | Random samples N = 3–8, sampling for N = 3, 4, best-M search for N ≤ 20 | quoted from `constructor_A.md` §6 and `audit_hostile.md` §3; evidence only, not re-run |
| §9 | Conjecture 9.1, Remark 9.2, Questions 9.3, 9.4, closing remark | Conjecture 9.1 = Conjecture C (open). Remark 9.2, the discussion after Question 9.3 and the closing remark BEYOND (elementary) |

## Statements beyond the verified list (each needs a blind check by the paper audits)
1. Lemma 2.3(b). Arrival directions via the polar equation dφ/dr = g(r, φ): every gradient curve that reaches a_i arrives in a
   direction, distinct curves arrive in distinct directions, and q ↦ direction is a homeomorphism of ∂D_i onto the circle. This is
   used for F2 in Theorem 1.4(e) and for θ ∈ (0, 2π).
2. Theorem 1.4(f), first clause: the proof by Liouville's formula (the flow of X_A would expand areas on a point-free invariant
   component).
3. Corollary 3.2. The written proof:
   - continuous labelling of the separatrix branches on balls;
   - a flow box with a transversal Σ that every orbit crosses at most once;
   - real-analytic dependence of the local stable and unstable manifolds on A by [CFL03, Remark 1 after Theorem 1.1], applied to
     the time-one map and its inverse in A-dependent coordinates that straighten the eigenlines;
   - Lindelöf covering.
   This item also covers the remark that saddle connections do not occur for N ≤ 2.
4. Remark 5.3: the expansion U_A(z) − U_A(0) = −4x² + 32x²y² − 4x⁴ − 4y⁴ + O(|z|⁶), and the conclusion that 0 is a strict local
   maximum.
5. Lemma 5.5: the index count by winding numbers. The index sum is n − 1, from winding −1 at ∞ and −k_p at each pole, so
   n₊ − n₋ = n − 1.
6. Remark 5.6(a), (c):
   - the bounds for every configuration (at most 3N − 6 nondegenerate saddles, at most 2N − 4 critical points that are degenerate
     or nondegenerate maxima, at most 5N − 10 critical points), from [LSL15, Theorem 1.1] with Lemmas 5.1, 5.2;
   - the equivalence M ≤ 2N − 4 ⇔ Σ(deg v − 3) ≥ 0.
7. Theorem 1.8(b): antipodal pairs are not Morse–Smale (R(z) = −z, so the critical points fill a great circle).
8. Theorem 1.8(c). The six-map case analysis as written (corners of faces and Euler's formula), Figure 1, and the distinction of
   maps (5) and (6) by their face walks. `code/six_maps.py` enumerates the rotation systems and confirms the six maps.
9. Theorem 1.9(c): adjacency of the two ends of each loop at the maximum, via the 2m invariant sectors (in addition to F5).
10. Theorem 1.9(d): the cyclic order c₁, …, c_{N−1}, c̄_{N−1}, …, c̄₁ at the maximum, via the graphs Θ_k = R̂ ∪ γ_k and their
    faces P_k^L, P_k^R.
11. §1.4, statements beyond the hostile audit's literature check:
    - the description of [LSL15] (a new proof that handles singular zeros, with the refined bounds);
    - that [Kid99, Proposition 4.1] also describes the possible numbers of stagnation points for three vortices (taken from
      `audit_hostile.md` L9; the thesis was not re-read);
    - the phrasing of the CGS18 criterion "in terms of the coefficients of the Majorana polynomial".
12. Remark 1.3(a), (b): types up to orientation-preserving homeomorphisms are closed under mirror images; 𝒯_N is the set of types of
    Morse–Smale configurations.
13. §9:
    - Remark 9.2 (each side of a Jordan curve in K_A has area 4πk/N);
    - the discussion after Question 9.3 (G_A simple ⇔ K_A 3-edge-connected ⇒ minimum degree 3 ⇒ M ≤ 2N − 4; this would give
      Conjecture 9.1 and |𝒯₄| ≤ 6);
    - Question 9.4 phrased as average degree 3;
    - the closing remark: the average degree tends to infinity in probability, by Markov's inequality and [HPZ21, Theorem 4].

## References
Seventeen items.
- Checked against sources kept in /tmp (not in the repository):
  - [NSV07]: the quotation, against `data/src/P037/section12.tex` (lines 84–106) and `data/pdf/P037.pdf` (printed pp. 50–51).
  - [HPZ21] (arXiv:1704.08238v2):
    - Proposition 1 (fair allocation for any n distinct points);
    - Theorem 4 (n/(C log n) ≤ E[N] ≤ Cn/log n);
    - the quotation in §1.1;
    - §2 (the proof of Proposition 1 via the exponential volume decay of Lemma 12).
  - [Sun15] (arXiv:1303.5349): Theorem 1.4.
  - [LSL15]: Theorem 1.1, Theorem 3.1 (the analogue of Lemma 5.5), and Remark 2.8.
  - [CGS18] (arXiv:1710.11326): Theorem 2.
  - [CFL03] (the authors' preprint in the UPC repository): Theorem 1.1 (parameter version; X₁ fixed, non-resonance conditions) and
    Remark 1 after it (jointly analytic F gives an invariant manifold analytic in both variables).
  - [Iva1] Theorem B and [Iva3] Theorem 1.4, §2.4: the project papers `paper/gef-basins/` and `paper/skeleton-topology/` (compiled
    PDF for the numbering).
- Bibliographic data checked on Crossref:
  - [HPZ21] Ann. Probab. 49 (2021), no. 1, 287–321.
  - [KhN06] Proc. AMS 134 (2006), no. 4, 1077–1085 (online 2005).
  - [LSL15] CMFT 15 (2015), no. 3, 439–448.
  - [CGS18] J. Phys. A 51 (2018), no. 16, 165202.
  - [Sun15] J. Geom. Anal. 25 (2015), no. 1, 269–280.
  - [KiN00] Phys. D 140 (2000), no. 1–2, 95–125.
  - [Pei62] Topology 1 (1962), no. 2, 101–120.
  - [NSV07] GAFA 17 (2007), no. 3, 887–935.
  - [CFL03] Indiana Univ. Math. J. 52 (2003), no. 2, 329–360.
- Not re-checked here:
  - [Kid99] Proposition 4.1: as reported in `audit_hostile.md` L9 (thesis read there via OCR).
  - [KhN06]: the statement is as quoted in [LSL15].
  - Books, cited as in the target files and the project papers: [Die17] Lemma 4.2.2 and Theorem 4.2.9; [Hat02] Proposition 2B.1;
    [Mil06] Theorem 8.6 (cited so by both the constructor and the blind reconstruction); [MT01] §3.2; [PdM82] Chapters 2 and 4.

## Reproducibility (`code/`)
Both scripts are single-threaded; all checks pass.
- `code/check_exact.py` (sympy) runs in about 6 minutes; its output is `code/check_exact.txt`. It checks:
  - the edge-midpoint and face-centre Hessians of the Platonic configurations in exact arithmetic: tetrahedron −1 − √3 and √3 − 1;
    octahedron −4 and 1; icosahedron −3 ∓ 11√5/5; face centres −N/4;
  - Remark 5.3 (R(0) = 0, R′(0) = −1, the quartic expansion);
  - the N = 3 family (critical points and |R′|);
  - the dipole for N = 5 (|R′(s_k)| = N − 1);
  - the petals for m = 2, …, 5 (ρ₀ > r and |R′(s_k)| = ρ₀² − m + 1).
- `code/six_maps.py` runs in well under a second; its output is `code/six_maps.txt`. It enumerates the rotation systems with
  M ≤ 2 vertices, M + 1 edges and three faces, up to relabelling and reflection, and finds exactly the six maps of Figure 1. It also
  prints their vertex degrees and face lengths.

## Status
**FINAL** (passed two independent paper audits; audit 2 PASS on round 1 and on the round-2 change; audit 1 PASS conditional on the
round-2 change it asked for (r(∞) ≠ ∞ in the Khavinson–Neumann sentence), applied verbatim; main.tex md5 7f1e0d2d…, main.pdf md5 9057780d…,
21 pp.). All required changes of both audits are applied (see `REVISIONS.md`). Kidambi's thesis (Proposition 4.3) could be checked by audit 1
only. Marked final 2026-12-07 13:08 PT.

## Version 2 (2026-12-08)
Version 2: awaiting confirmation of revision 1 by both paper auditors.

- Files (version 2, revision 1):
  - `main.tex` md5 60028d5b8ed80f9eea9f6fd60255381f;
  - `main.pdf` md5 5022f8623b7a56da73436d5b706e79dc;
  - **34 pp.** The target was about 26–32 pp., so this is two pages over; v1 had 21 pp.
  - Version 2 before revision 1 (the text both audits read): `main.tex` md5 b4731d9b65e4a6b82fa95e8f0de60fef, `main.pdf` md5
    2e18083d472d602b970d77b0c07ca3f4, 33 pp. Copies are in /tmp/ss_v2r1/main_v2.tex and /tmp/ss_v2r1/main_v2.pdf.
  - Copies of v1 are in /tmp/ss_v2/main_v1.tex and /tmp/ss_v2/main_v1.pdf (v1 md5s as in "Status" above).
- Build: three pdflatex passes in /tmp/ss_v2r1/build. There are no warnings, no undefined references and no over- or
  underfull boxes, and there are no auxiliary files in the paper folder. The section, theorem and equation numbers are those
  of version 2 before revision 1; only page numbers moved.
- Audit record (version 2):
  - `AUDIT_paper_1_v2.md`: PASS WITH FIXES. It has five required fixes:
    - M1, write out the proof of Theorem 1.10, including the step from configurations to E = ∅ in part (c);
    - S1, §10: the numerics "indicate" that a comparison of critical values "would not suffice";
    - C1, §1.4: the Kidambi sentence;
    - P1, the step pointer in the Conclusion of the proof of Theorem 8.21;
    - P2, the justification of ∂Ω ∩ Ch ⊂ Σ₀ after Proposition 8.23.

    The optional suggestions are O1–O4.
  - `AUDIT_paper_2_v2.md`: PASS WITH FIXES. It has one required fix: M1, the case −x ∈ A in the proof of Proposition 8.1. The
    assumption ∞ ∉ A is deleted, and §8.1 gains the formula h_A = z − Np/p′ = −1/R for ∞ ∈ A, with deg p = N − 1. The
    optional suggestions are O1 and O2.
  - Apart from these fixes, both audits found no error. They found the scope, the credits, the references, the numerics of
    Remark 8.24 and the hygiene in order.
  - Revision 1 (2026-12-08) applies all six required fixes, using the auditors' exact replacement texts. No optional
    suggestion was taken, and no other sentence was changed. The fix-by-fix table is in `REVISIONS.md`, "Version 2, revision 1".
- Author-line check:
  - the source has `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`;
  - `pdfinfo main.pdf` reports Author "Curated by Paata Ivanisvili", with Creator and Producer empty;
  - there is no affiliation, address or e-mail;
  - the only mention of companies or software agents is the required last line before the bibliography, unchanged from v1.
- What is new. Version 2 adds §8, "Three points", and Theorem 1.10 in the introduction, which summarises it:
  - (a) for N = 3, one local maximum gives the figure-eight; the dumbbell is never a skeleton; 𝒯₃ ⊆ {(1), (2), (3), (5), (6)};
  - (b) almost every configuration of three points is Morse–Smale, and Conjecture 3.1 holds for N = 3;
  - (c) if no configuration of three points with two maxima, three distinct mutual distances and not on a great circle has a
    saddle connection, then Conjecture 10.1 holds.
  - Since revision 1, Theorem 1.10 has a written proof in §8.6, after Proposition 8.22 (audit 1, M1).
- What stays open. The answer is still **partial**:
  - Conjecture 10.1 (= Conjecture C, the old Conjecture 9.1) is open; the paper never writes "B ⇔ C";
  - almost-every Morse–Smale for N ≥ 4 is open (Conjecture 3.1 for N ≥ 4; Corollary 3.2 is still conditional there);
  - 𝒯_N for N ≥ 4 is open.
- Sources. All in `targets/sphere-skeletons/`:
  - `AUDIT.md`: the coordinator's verdict VERIFIED for the N = 3 package, with Conjecture C open;
  - `constructor_B.md`;
  - `audit_hostile_B.md`, whose Fixes 1–6 are applied;
  - `blind_reconstruction_B.md`;
  - `blind_reconstruction_B2.md`, for Lemmas C, FI, L1 (the Tube Lemma), L2, L3 (T₀ and the dumbbell), L4 Steps 1–5, and
    Lemmas A, O, H.
- Numbering from `constructor_B.md` to the paper:
  - Proposition 1 → Proposition 8.1;
  - Barrier Lemma 5.1 → Lemma 8.2;
  - Proposition 2 → Lemma 8.3;
  - Proposition 2′ and the moduli space H³ → Proposition 8.4 and Remark 8.5;
  - the group D_{3h}, its walls and the chamber Ch0 → the group 𝒟, the chamber Ch, Lemma 8.6 and Remark 8.7;
  - Lemma 4.1 → Lemma 8.8;
  - Corollary 5.2 → Lemma 8.9 and (8.7);
  - Key Lemma 4.2 and Σ0 → Lemma 8.10;
  - Lemma 6.1 → Lemma 8.11;
  - Lemma 6.2 → Lemma 8.12;
  - Theorem A → Theorem 8.14 (with Fix 2 and the new Lemma 8.13);
  - B2 Lemma FI → Lemma 8.15;
  - the Tube Lemma, in B2's form → Lemma 8.16;
  - Corollary 8.2 → Corollary 8.17;
  - B2 Lemma L3 (T₀ and the dumbbell) → Lemma 8.18;
  - Theorem 8.3 → Theorem 8.19;
  - B2 Lemma H → Lemma 8.20;
  - Theorem P3 → Theorem 8.21 (with Fix 3);
  - Statement B, B′ and the reduction → (B), (B′) and Proposition 8.22 (with Fix 1);
  - Proposition 10.1 → Proposition 8.23;
  - the numerics of §11 → Remark 8.24.
  - The old §8 and §9 become §9 and §10: Conjecture 9.1, Remark 9.2 and Questions 9.3, 9.4 become 10.1, 10.2, 10.3 and 10.4.
- Orientation. The paper uses the chamber Ch = {c₃ > 0, c₂ > 0, √3c₁ − c₂ > 0}, as `constructor_B.md` does: C₀ is crossed from
  outside to inside, and T₀ lies in the unit disc. B2's chamber K = τ₀(Ch) is not used.
- Literature. The tags follow `audit_hostile_B.md` §4 and Fix 6:
  - Proposition 8.1 is known in substance (Laguerre's centre of mass [Mar66 §13, Pra04 Thm 1.1.6]; Bôcher [Boc04, Theorems I
    and II]); the paper says the formula was not found stated;
  - Lemma 8.3 is a direct consequence of Möbius covariance;
  - the count of three or five critical points follows from Kidambi's count of the stagnation points of three vortices
    [Kid99, Proposition 4.3], since U_A has a local maximum. The v1 audit read Proposition 4.3 as listing 1, 3 or 5. The
    sentence was rephrased in revision 1 (audit 1, C1) so that it is correct whichever way the proposition is phrased.
  - [KiN00] classifies streamline topologies, not skeletons;
  - "new as far as we can tell": Theorem 8.14, Theorem 8.19, Theorem 8.21 and Proposition 8.23.
  - The three new references were not re-read for v2:
    - [Boc04], Proc. Amer. Acad. Arts Sci. 40 (1904), no. 11, 469–484;
    - [Mar66], 2nd ed., Math. Surveys 3, AMS, 1966;
    - [Pra04], Algorithms Comput. Math. 11, Springer, 2004.
    The section and theorem numbers come from `audit_hostile_B.md` §4, and the volume and page data from the drafting notes.
    Both version-2 paper audits read the three sources. They confirmed the bibliographic data and the cited statements
    (audit 1, Check 5; audit 2, §9).
- Claims weakened: none.
  - The v1 statements and proofs are unchanged, except for sentences that only describe what is open: the abstract, §1.1,
    Remark 1.3(b), the caption of Figure 1, §1.5, §3 and §10. In these, "we do not know whether a.e. configuration is
    Morse–Smale" is now said for N ≥ 4, and the N = 3 results are added.
  - The abstract now says that every realised skeleton for N = 3 is one of five maps; this is a consequence of Theorem 1.10(a).
- Numerics. Remark 8.24 quotes the computations of constructor_B §11, audit_hostile_B §3, blind B and blind B2 §7. They are
  evidence only and were not re-run for the paper.
  - A scratch script in /tmp (not in the repository) re-checked the formulas: Proposition 8.1, the identity of Proposition
    8.4(b), Lemma 8.9, the chord criterion with ν, and Lemma 8.10.
  - No `code/` file was added for v2.

### Version 2: statements beyond the verified lists
Both version-2 paper audits checked items 1–16 (audit 1, Check 3; audit 2, §5) and found them valid or clearly labelled.
Items 2, 12, 14 and 15 are valid only with the fixes applied in revision 1, which are noted under each item.
1. Lemma 8.13 (ridge lemma): an isolated critical point with Hessian eigenvalues 0 and −κ < 0 that is a local maximum has
   index 1. Theorem 8.14(b) uses it to show that the degenerate point on Σ0 is not a maximum, so M = 1 on Σ0 (Fix 2). The index
   0 itself comes from Lemma 8.12.
2. Proposition 8.1. The proof is new: rotate to x = −e₃ and compute in the chart. The constructor used a different computation;
   Bôcher's route is only cited. Revision 1 (audit 2, M1): the proof no longer assumes ∞ ∉ A, so it covers −x ∈ A, and §8.1
   states h_A = z − Np/p′ = −1/R in every chart.
3. Lemma 8.3. It is proved only from the Möbius covariance (8.1) of the centre of mass. The constructor used multipliers
   (Lemma 3.1).
4. Proposition 8.4. The proof is new:
   - the parameter c(μ) comes from M*M, with Q(w) = X₀(1 + |w|²)(1 − c·w);
   - the identity |μξ − μη|² = μ^#(ξ)μ^#(η)|ξ − η|² and the formula for U_c;
   - the bijection Conf₃/SO(3) → B³ by polar decomposition;
   - the submersion property via the section c ↦ H_c^{1/2}(Z);
   - formula (8.5) for ν_c.
5. Formula (8.6), X_c(ξ) = (3/2)(F_ξ(h₀ξ) − F_ξ(c)), and the proofs derived from it:
   - of Lemma 8.8 (the chord criterion, ν = kλ/(1 − λ), the fold point, and no fold point for w ∈ {0, ∞});
   - of Lemma 8.9 (the exact normal component on mirror circles), which replaces the cap/barrier route of Corollary 5.2.
6. The proof of Lemma 8.2 (barrier): n·P_x(y) ≥ κ(1 − x·y).
7. Lemma 8.6 (the conjugate of a symmetry fixing c is an isometry), and Remark 8.7 in both directions: the walls are exactly
   great-circle or isosceles configurations, and the vertical axis is the equilateral ones.
8. Lemma 8.11 (exclusion), proved by convexity of half-spaces instead of the constructor's barrier argument.
9. Lemma 8.12, as written: Poincaré–Hopf for −Y_c on enlarged down-sets D′, including points of Z in the interior (Fix 5).
10. Theorem 8.14 as written:
    - (i) local constancy of the region counts on the convex chamber;
    - (ii) the reference values from the dipole on the axis;
    - (iii) Fix 2 via Remark 5.6(a), moving c along the chord past the fold, and Lemma 8.13;
    - (iv) connectedness of Ω via the open set D₂ with interval fibres.
11. Lemma 8.18(b): the type table derived from Theorem 1.4(d) and the proof of Theorem 1.8(c), including the distinction between
    maps (5) and (6) through the basin of ω².
12. Theorem 8.21 restructured. Step 3 shows directly that int E is open and closed in Ω; Step 4 anchors it at the dipole; then
    E is null and Conjecture 3.1 for N = 3 is deduced. Fix 3 is applied: Δ_k is tied to the labelled ascending separatrix
    σ_{j(k)} through Lemma 8.20. B2's gap at the null set Σ0 does not arise, because Ω ∩ Σ0 = ∅. Revision 1 (audit 1, P1):
    the Conclusion now cites Steps 3 and 4, which give V = ∅.
13. Proposition 8.22:
    - the proof that B′ ⇒ B, by the anchor at the dipole's saddle on the ray at 60°;
    - the equivalence of Conjecture C with B on Ω \ E;
    - the remark that C is not known to imply B (Fix 1).
14. Proposition 8.23 rewritten in the orientation of Ch:
    - the preliminary paragraph on points of the closure of Ω with nondegenerate critical points;
    - the transfer of endpoints from nearby parameters;
    - (b), the alternation argument on R̂ \ {1};
    - (c), the order m′, s′, m₀ on the ray at 60°.
    The closing paragraph on where a non-theta open set could approach ∂Ω is also beyond the lists. Revision 1 (audit 1, P2):
    it now says why ∂Ω ∩ Ch ⊂ Σ₀, and that Π₁₂₀ meets the closure of Ch only on the vertical axis.
15. Theorem 1.10(c), phrased through configurations with three distinct mutual distances that are not on a great circle (via
    Remark 8.7). Revision 1 (audit 1, M1): the proof of Theorem 1.10 is written out. Part (c) goes from configurations to
    E = ∅ through Remark 8.7, Proposition 8.4(b) and Proposition 8.22.
16. Remark 8.24: the counts were compiled from the four sources and were not re-run.

## Version 2.1 (2026-12-21 23:15 PT): credits only
- Current version: **2.1**, 34 pp., `main.tex` md5 1b3e96fe8ac357b976d45b2a1213bb2e, `main.pdf` md5 cab661f8554c5822f2b34371cc2fc433. Version 2 (revision 1): `main.tex` md5
  60028d5b8ed80f9eea9f6fd60255381f, `main.pdf` md5 5022f8623b7a56da73436d5b706e79dc.
- Added: the skeleton is the Weinstein skeleton of ℂP¹ minus N points, studied by Tyurin (arXiv:1508.06804; Izv. Math. 87 (2023); Russian Math. Surveys 80
  (2025)). He describes it for N = 2 and for N equally spaced points on a great circle; so Theorem 1.8(b), the dipole of Theorem 1.9(a) and the theta graph
  in Theorem 1.8(c) are his examples, and the sentence on novelty in §1.4 now excepts them. His statement on generic sections for N = 3 holds only
  for a part of the configurations.
- Read for this: arXiv:1508.06804 (Section 3) and arXiv:2104.12461 (Section 4) in full text, the published version of the Example of 2023, and
  the passages on ℂP¹ of the survey of 2025.
- Acknowledgment sentence replaced. Version and date on the first page.
- Results, proofs, numerics and all numbers of sections, statements, equations, figures and tables are those of version 2 (the label tables of the two
  builds agree).
- Build: four runs of pdflatex, no warnings, no undefined references, no overfull or underfull boxes.
- Status: **FINAL** (version 2 passed two independent paper audits; the new sentences were not read by the auditors). Old and new sentences:
  `REVISIONS.md` and `catalog/recheck/paper_credit_updates_A.md`.
