# Status — paper/sphere-skeletons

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
**Both paper audits PASS WITH MINOR REVISIONS** (audit 1: R1–R5; audit 2: R1–R8); revised in round 1 (see `REVISIONS.md`): `main.tex`
md5 3851a49defb7aaf65a716a345df516d3, `main.pdf` md5 e79b5b8604f8082e5cddf3437ef22ce3 (21 pp.). Re-review round 1: audit 2 PASS (it could not
access Kidambi's thesis to confirm "Proposition 4.3", which audit 1 supplied); audit 1 asked for the hypothesis $r(\infty)\ne\infty$ in the
Khavinson–Neumann sentence, applied in round 2 (`main.tex` md5 7f1e0d2d97ff5b2b4bcfe9795b0962e6, `main.pdf` md5 9057780d406a64a4547025e7fa73d496); audit 2's confirmation running.
