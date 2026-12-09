# AUDIT — target sphere-skeletons (P037-Q7, problem N069)

## Claims under audit (constructor A, finished 2026-12-07 09:21 PT; `constructor_A.md`; classification open even for N = 3)
- Theorem 1: structure on the sphere for MS configurations (connected skeleton, N disc faces of area 4π/N, S = N + M − 2, isthmus ⇔ loop saddle;
  (f) a degree-2 loop vertex forces N = 2). Proposition 2 (a.s. nondegenerate critical points); Proposition 3 (realisation principle).
- Lemmas 3.1–3.2, Theorem 4: critical points = fixed points of z ↦ conj(R(z)), R = p′/(Np − zp′), maxima attracting; M ≤ 2N − 4, S ≤ 3N − 6,
  #crit ≤ 5N − 10 (Khavinson–Neumann argument), sharp for N = 3, 4, 6, 12.
- Theorem 5: 𝒯₁, 𝒯₂ exactly; figure-eight and theta in 𝒯₃ (𝒯₃ ⊂ six maps; = {figure-eight, theta} conditional on Conjecture C).
- Families: dipoles, Platonic configurations, petals, nested chains. Open: Lemma P (no persistent saddle connection), Conjecture C.

## Launched (2026-12-07 09:21 PT)
- Hostile audit (all claims + literature): bc-797d7d24… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: S1 = Thm 1, S2 = Prop. 2, S3 = Lemmas 3.1–3.2 + Thm 4, S4 = Thm 5): bc-d11255dd… →
  `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-d11255dd…, `blind_reconstruction.md`), finished 2026-12-07 10:04 PT — recorded by the coordinator
From `blind_statements.md`, `NOTE.md` §§1–5 and [Iva3] only, own proofs. **S1, S2, S4 VALID; S3 VALID WITH ONE CORRECTION**:
- S1 (Thm 1): the flow modelled by a polynomial vector field with sinks at the points; basins are discs swept from small discs around the
  points, area 4π/N from div(−∇V) = N/2 and Green's formula; faces and connectedness from connected basin boundaries; S = N + M − 2 by
  Poincaré–Hopf; isthmus ⇔ loop saddle by the Jordan curve theorem and Euler's formula.
- S2 (Prop. 2): ∂_zV is a submersion in the point positions; Sard.
- S3 (Lemmas 3.1–3.2, Thm 4): at critical points R′ = −∂²V/∂∂̄V, so nondegenerate maxima are attracting fixed points of z ↦ conj(R(z)); Fatou
  puts a critical point of R in each immediate basin, giving M ≤ 2N − 4 (hence S ≤ 3N − 6, #crit ≤ 5N − 10); Platonic cases by symmetry and
  exact counts. **Correction:** "a local maximum iff |R′(z₀)| < 1" (constructor's Lemma 3.2, and the blind statement) fails at a degenerate
  maximum (a = {±1/√3, ±i}, z = 0, where |R′| = 1); the correct statement is "a nondegenerate local maximum iff |R′(z₀)| < 1", which is all
  the bounds need (they concern MS configurations).
- S4 (Thm 5): a = {−t, 0, t} gives the figure-eight at t = 1 and the theta at t = √3; positive probability by structural stability; the
  six-map list from M ≤ 2 and rotation systems.
Blindness incident (disclosed in the file): at 17:57 UTC a keyword search displayed nine lines of `NOTE.md` §6 (one-line statements and tags of
items L4, L6, L7, L7′, L9, L10; no proofs), after §§1–5 of the reconstruction, including the six-map list and its enumeration, were written;
nothing there was changed afterwards (later edits: rigor and citation fixes, listed in its §6). Coordinator's assessment: independence intact;
the reconstruction counts as level 1.
Status: S1–S4 blind-verified (S3 with the correction); hostile audit (bc-797d7d24…) running.

## Hostile audit (all claims + literature; bc-797d7d24…, `audit_hostile.md`), finished 2026-12-07 11:07 PT — recorded by the coordinator
**No fatal error.** VALID: Theorem 1(a)–(d), (f); Propositions 2, 3; Lemmas 3.1–3.3 (3.3 avoids the gap in Khavinson–Neumann noted by
Luce–Sète–Liesen); Theorem 4; Theorem 5(i), (ii); dipoles; Platonic configurations (tetrahedron, octahedron, icosahedron; cube and
dodecahedron numerical, reproduced); nested chains. VALID WITH FIXES: Theorem 1(e) (F1 wording; F2 the argument that distinct separatrices reach
a zero from distinct directions), Theorem 5(iii) and petals (F4: Lemmas 3.1–3.2 hold with a zero at ∞), petals (prove the loops are not
nested); Lemma P correctly tagged missing (F3: index the covering sentence by the saddle connection); F6 cosmetic. Numerics (own code): all
explicit configurations reproduced; no configuration with M > 2N − 4 for N = 4–20; random sampling for N = 3, 4 finds only the types
Conjecture C predicts. Literature: Theorem 1(c) is Holden–Peres–Zhai Prop. 1; Proposition 2 is Sun 2013, Thm 1.4 (equivalent form); Theorem 4
uses the Khavinson–Neumann method, Lemma 3.2's test appears in local form in a 2017 paper on spin coherent states, and Kidambi–Newton
(Physica D, 2000) bound the critical points by (N−1)² + 1 = 5N − 10 for N = 3, 4 (so Theorem 4 is partly known); new as far as we can tell:
Theorem 4 for N ≥ 5, Theorem 1(f), and the skeleton results of Theorem 5 and §5.

## Coordinator's conclusion (2026-12-07 11:07 PT)
- **VERIFIED (hostile + blind):** Theorem 1 (structure on the sphere: connected skeleton, N disc faces of area 4π/N, S = N + M − 2, isthmus ⇔
  loop saddle; (e) with F1, F2; (f)), Proposition 2 (a.s. nondegenerate critical points), Lemmas 3.1–3.2 (critical points = fixed points of
  z ↦ conj(R(z)); a NONDEGENERATE critical point is a maximum iff |R′| < 1 — blind correction), Theorem 4 (M ≤ 2N − 4, S ≤ 3N − 6,
  #crit ≤ 5N − 10; sharp for N = 3, 4, 6, 12), Theorem 5 (𝒯₁, 𝒯₂ exact; figure-eight and theta in 𝒯₃; 𝒯₃ within six maps). Hostile-only:
  Proposition 3 (realisation principle), Lemma 3.3, families (dipoles, Platonic, petals with fixes, nested chains).
- **N069: PARTIAL** — open: 𝒯₃ = {figure-eight, theta} (conditional on Conjecture C) and 𝒯_N for N ≥ 4; Lemma P.

## Second pass: constructor B (bc-2e664e62…, `constructor_B.md`, finished 2026-12-07 15:45 PT) — claims under audit
- Proposition 1 (gradient formula via the relaxed Newton map, all N); for N = 3, h = φ∘h_0∘φ^{−1} with h_0 = 1/w²; moduli ≅ H³ (symmetry D_3h);
  Lemma 4.1 (critical points ⇔ geodesics γ_w; fold point c*(w)); barriers (§5); exclusion and counts (§6).
- Theorem A (positions of all critical points off a null surface; the two-maxima region Ω open, connected, nondegenerate).
- Theorem 8.3 (weaker form of Conjecture C): 𝒯₃ ⊆ {figure-eight, theta, digon with a loop, map (5), map (6)}; the dumbbell excluded; M = 1 ⇒ figure-eight.
- Theorem P3: Conjecture P holds for N = 3, so almost every three-point configuration is Morse–Smale.
- Proposition 10.1: Statement B on parts of the boundary of Ω. Open: Statement B on all of Ω (⇔ Conjecture C; ⇐ no saddle connection on Ω), numerical
  evidence only (no interval arithmetic).

## Launched (2026-12-07 15:45 PT)
- Hostile audit B (all [proved] claims + literature): bc-c8e63999… → `audit_hostile_B.md`.
- Blind reconstruction B, level 1 (`blind_statements_B.md`: K1 = Prop. 1 + conjugacy, K2 = Lemma 4.1, K3 = Theorem 8.3, K4 = Theorem P3, K5 = Theorem A):
  bc-ca093614… → `blind_reconstruction_B.md`.

## Blind reconstruction B, level 1 (bc-ca093614…, `blind_reconstruction_B.md`), finished 2026-12-07 16:23 PT — recorded by the coordinator
No forbidden file opened. K1 VALID (R = −1/h; X from the chordal distances to h(x) and −h(x); h_0 = 1/w² since h has fixed points a_k with multiplier −2).
K2 VALID WITH FIXES (explicit fold point c*(w) = (kW + W′)/(1 + k) in the Klein model, k = 2|w|(1 + |w|²)/(1 + |w|⁴); false as written for w = 0, ∞, which
are maxima along the whole axis, with no fold). K3 INCONCLUSIVE ("one maximum ⇒ figure-eight" proved for every Morse–Smale configuration; the dumbbell
exclusion not proved; samples show only maps (1), (2)). K4 INCONCLUSIVE (proved for one-maximum configurations; for two maxima the propagation argument
can break at double connections a → x → b; missing lemma stated in §4.3; one isosceles family always has a saddle connection — measure zero, consistent
with K4). K5 VALID (own explicit version: one maximum in I0, one saddle each in O2 and O5, plus 0 or 2 more critical points in O0; Ω open, connected,
nondegenerate).

## Level 2 launched (2026-12-07 16:23 PT)
Per protocol (level 1 inconclusive on K3, K4): blind reconstruction B2, level 2 (`blind_statements_B2.md`: the key lemmas L1 Tube Lemma, L2 fixed
separatrices, L3 trapping of δ(s′) and the endpoint table, L4 the five steps of the Lemma P proof, statements only): bc-9b4cc496… →
`blind_reconstruction_B2.md`. Hostile audit B (bc-c8e63999…) still running.

## Hostile audit B (bc-c8e63999…, `audit_hostile_B.md`), finished 2026-12-07 16:55 PT — recorded by the coordinator
No fatal error; every [proved] claim VALID or VALID WITH FIXES (no fix changes a statement used later). VALID: Propositions 1, 2, 2′; Lemma 3.1; moduli ≅ H³,
D_3h, Ch0; Lemma 4.1 and Key Lemma 4.2; the barrier lemma and Corollary 5.2; Lemmas 6.1–6.2; the Tube Lemma; Corollary 8.2; Theorem 8.3 (dumbbell excluded);
Proposition 10.1; the §10 crossing criteria. VALID WITH FIXES: Theorem A (whether a degenerate maximum counts in M — the auditor supplies the three-line
argument that M = 1 on Σ0); Theorem P3 (tie the splitting function to one labelled ascending separatrix; one sentence); §10 ("Statement B ⇔ Conjecture C" is
an overclaim: proved are B ⇔ B′ ⇒ C, and C ⇔ B on Ω ∖ E). Statement B correctly [open]; no proof uses §11 numerics.
Independent numerics (evidence only): 8000 configurations with two solvers (tolerance flags disappear in 50-digit arithmetic); on the wall Π_60, 17,678 grid
points with five critical points all give theta (never map (5)); Statement B held in every case.
Literature: h is Laguerre's centre of mass of the zeros; Proposition 1 follows from Bôcher (1904), Proposition 2 from Möbius covariance (known in substance);
the 3-or-5 count is known (Kidambi 1999); Theorem A, Theorem 8.3, Theorem P3 and Proposition 10.1 new as far as we can tell.
Status: hostile B passed; blind B level 2 (bc-9b4cc496…) running for K3 (Theorem 8.3) and K4 (Theorem P3).

## Blind reconstruction B2, level 2 (bc-9b4cc496…, `blind_reconstruction_B2.md`), finished 2026-12-07 16:59 PT — recorded by the coordinator
Given the statements of the key lemmas only (no proofs), own proofs: L1 (Tube Lemma) VALID WITH FIXES (closed down-set, saddle in the interior, no critical
point on the boundary); L2 (fixed separatrices) VALID (at every chamber parameter: the flow crosses each mirror circle strictly, away from c's side);
L3 (trapping of δ(s′), endpoint table, dumbbell excluded) VALID WITH FIXES (orientation: in the level-1 chamber convention the flow crosses C_0 outwards, so
T0 lies outside the disc); L4 (five steps of Lemma P) VALID WITH FIXES (all steps hold on the two-maxima region; double connections a → x → b never occur
since L2 holds everywhere). **K3 VALID** (no Morse–Smale configuration is a dumbbell; one maximum ⇒ figure-eight; 𝒯₃ ⊆ {(1), (2), (3), (5), (6)});
**K4 VALID** (almost every three-point configuration is Morse–Smale: Conjecture P holds for N = 3); K2 fix confirmed (no fold point for w ∈ {0, ∞}).
Numerics (evidence only): all 3,100 two-maxima samples gave theta.

## Coordinator's verdict on the second pass (2026-12-07 16:59 PT)
**VERIFIED (passed hostile audit B and blind reconstruction B at levels 1–2):** Proposition 1 and the conjugacy h = φ∘h_0∘φ^{−1}, h_0 = 1/w² (known in
substance: Laguerre's centre of mass, Bôcher 1904, Möbius covariance); Lemma 4.1 (critical points ⇔ geodesics; fold point, none for w = 0, ∞); Theorem A
(positions of all critical points; Ω open, connected, nondegenerate; degenerate-maximum convention fixed); Theorem 8.3 (the dumbbell never occurs;
𝒯₃ ⊆ {figure-eight, theta, digon with a loop, map (5), map (6)}; M = 1 ⇒ figure-eight); **Theorem P3: Conjecture P holds for N = 3, so almost every
configuration of three points is Morse–Smale** (removes the conditional status of the paper's Corollary cor:conditional for N = 3); Proposition 10.1
(Statement B on parts of ∂Ω). New as far as we can tell: Theorem A, Theorem 8.3, Theorem P3, Proposition 10.1. Open: Conjecture C (only figure-eight and
theta for N = 3), reduced to Statement B (B ⇔ B′ ⇒ C; C ⇔ B on Ω ∖ E), and N ≥ 4. N069 stays PARTIAL (stronger). Next: version 2 of
`paper/sphere-skeletons/` with a section on N = 3, then two paper audits.


## Constructor C (Statement B on parts of Ω; finished 2026-12-08 16:03 PT; `constructor_C.md`, md5 see git) — recorded by the coordinator (not audited)
Statement B proved on two explicit parts of Ω (unaudited): 2514 parameter boxes in the coordinates (k = w_cρ², log ρ), computer-assisted (Lemma C1: one
barrier polygon implies c ∈ Ω and B; each polygon checked in ball arithmetic and re-verified independently by the constructor, 0 failures; about 78% of
Ω by volume, numerical estimate), and an explicit neighbourhood of the ideal point (ρ ≥ √10, Re(e^{−iπ/3}k) < 1/4 − ε) via the blow-up model with error
bounds. Not covered: a neighbourhood of the fold Σ₀ (no finite barrier cover can reach it — proved), the thin strip ρ < 0.8, parts near the wall Π₀ and
the collision boundary. Missing lemma: at every fold point the strong-unstable branches end at 1 and ω (numerically at 30 of 30 fold points).
Decision: not audited — Statement B and Conjecture C remain open, the problem's status and the final version-2 paper are unchanged; the file stays as the
attack record (an audit would be worthwhile only together with a proof of the fold lemma).
