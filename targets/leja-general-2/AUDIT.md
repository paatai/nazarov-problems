Curated by Paata Ivanisvili

# AUDIT — target `leja-general-2` (problem N162; 29 December 2026, PT)

**Subject.** N162 asks for polynomial growth of the Lebesgue constants Λ_n of Leja and τ-Leja sequences on uniformly perfect compact sets K ⊂ ℂ and for a substitute for the Key Lemma of Andrievskii and Nazarov (J. Approx. Theory 275 (2022), arXiv:2111.04607 = [AN]), which fails for complex points. Before this target: polynomial growth for smooth outer boundaries, for all τ-Leja sequences between a circle and its disc, and on convex arcs of turning ≤ π/4; exp(C log^C n) if the equilibrium measure is doubling (squares, all Jordan polygons); exp(C√n log n) for all uniformly perfect K.

## Verdict (integrated on 29 December 2026, 18:40 PT): VERIFIED (hostile audit and blind reconstruction passed) — N162 stays PARTIAL until independent readers decide

Notation: Γ is a finite union of disjoint piecewise C^{1,1} Jordan curves and Jordan arcs without cusps; F is the outer boundary of K; (H) means g(z) ≤ A·dist(z,K)^b near K (true if F = Γ or if F is uniformly perfect).

1. **Theorems 1, 3, 6 (one theorem in the paper).** If F ⊂ Γ, (H) holds and the Jordan curves contained in F have only convex corners, then for every τ-Leja sequence with x_j ∈ F for j ≥ 1 (automatic for τ = 1): Λ_n ≤ Cn^C, |w_n'(x_k)| ≥ C^{-1}n^{-C}‖w_n‖, |w_n(z)| ≥ C^{-1}n^{-C}min(1, dist(z, nodes))‖w_n‖ on K, ‖w_n‖ ≤ Cn^C cap(K)^n.
2. **Theorem 1′.** If F consists of boundaries of convex polygons and polygonal arcs, this holds for every τ-Leja sequence of K; nodes inside the polygons are allowed.
3. **Corollary 2.** So Λ_n grows at most polynomially for Leja sequences on the boundary of a square, the closed square, every convex polygon, every polygonal arc, every bent segment, and disjoint unions of such sets.
4. **Theorem 4.** There is C = C(τ), independent of K, such that for every regular K with diam K = 1, every τ-Leja sequence, n ≥ 2, 0 < d ≤ 1 with nG(d) ≤ 1 and l = log(en/d): Λ_n ≤ e^{Cl⁴}, |w_n'(x_k)| ≥ e^{−Cl⁴}‖w_n‖. (Constructor and hostile audit: l⁸. Blind reconstruction: l⁴.)
5. **Corollary 5.** Λ_n ≤ exp(C log⁴n) for every uniformly perfect K ⊂ ℂ and every τ-Leja sequence. (Constructor and hostile audit: log⁸n.) *(Note of 30 December 2026, 11:32 PT: improved to exp(C log³n · log log n), `../leja-general-3/AUDIT.md`, third part; 14:38 PT: to exp(C log²n · (1 + log log n)⁷), fourth part there.)*
6. **Window estimate** (paper, Theorem 4 (iv); sheet, (1)). In the situation of 4, the number of the nodes with s ≤ i < t in a disc D(a,r), r ≥ d, is at most (t−s)μ(D(a,3r)) + Cl⁴, and the number in D(a,3r) is at least (t−s)μ(D(a,r)) − Cl⁴. This is step (9.2) of the constructor (checked by the hostile auditor) combined with the bound of 4. It was not among the statements for the blind reader.

**What this does not give.** No polynomial growth for general uniformly perfect K, already for polygons with a re-entrant corner (L-shape), cusps, branch points (letter T); no explicit exponents; nothing polynomial for τ < 1 and nodes inside a curved outer boundary other than a circle; no lower bounds.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 68dcd414f313483fe4bb28aafc45578a | the audited text: Theorems 1, 1′, 3, 4, 6, Corollaries 2, 5 |
| `blind_statements_A.md` | 11e45ccb3faabb8f7eacb646219ddc6e | statements given to the blind reader |
| `audit_hostile_A.md` | 7616c76472c67f5f564e8b222a219c31 | hostile audit, final version (two passes); contains a second, constructive proof of the existence of the far references (Section 5.2) |
| `blind_reconstruction_A.md` | d8389e455380c002ce6e8310528c0463 | own complete proofs, level 1 |
| `constructor_A2.md` | 51c21c0f55b3832a33b27663664c7f89 | unfinished work on another question; not audited, not used, nothing from it is on the sheet or in the paper; the file is not stored here |
| `code_A/`, `audit_code_A/`, `blind_code_A/`, `code_integrator/` | – | numerical tests; evidence only, no proof depends on them |

## Checks, claim by claim

| Claim | Hostile audit (15:18–16:00 PT) | Blind reconstruction (level 1; started 15:40 PT, finished in the evening) |
|---|---|---|
| Theorem 1 | VALID | PROVED (Part II), with the stronger lower bound for \|w_n(z)\| (linear in the distance) |
| Theorem 1′ | VALID | PROVED (Part IV) |
| Corollary 2 | VALID | PROVED |
| Theorem 3 | VALID | PROVED (Part III, as the case F = Γ of Theorem 6) |
| Theorem 6 | VALID | PROVED (III.0–III.6 for uniformly perfect F, III.7 for general F with (H)) |
| Theorem 4 | VALID with l⁸ | PROVED with l⁴ (Part I) |
| Corollary 5 | VALID with log⁸n | PROVED with log⁴n (Part I) |

No statement was corrected. The two sets of proofs are different throughout. All checks were made by automated readers.

## Remarks of the hostile audit and where they were carried out

Fatal: none. To be fixed: none. The audit has seven cosmetic remarks (its Section 4).

| Remark | Carried out |
|---|---|
| 1. (9.1) gives ≥ 8δ, not > 8δ | not needed: the paper uses the proof of the blind reconstruction, with the separation 3σ (Lemma 2.1, (8.1)) |
| 2. measurable choice of the stage radius | not needed, same reason |
| 3. a case that does not occur in Section 9, Step 2 | not needed, same reason |
| 4. shorter proof of (9.6) | not needed, same reason |
| 5. "angles in (0,π]" in place of "(0,π)" in the sheet text | done: sheet, result (a); in the paper two arcs that together form a C^{1,1} arc count as one side |
| 6. scaling: diam Γ ≤ 1 and all sides of length ≤ 1 | done: paper (3.1) and Section 6.1 |
| 7. say that no explicit exponent is claimed and that the constant is very large | done: paper, after Theorem 1; sheet, result (a) |

Also taken over: the short proof that uniform perfectness implies (H) (paper, Section 2.2).

## Which proofs are in the paper `paper/leja-planar-sets`

| Paper | Target | Proof in the paper |
|---|---|---|
| Theorem 1, Corollary 2 | Theorems 1, 3, 6, Corollary 2 | constructor's proof (states, descent, absorption by H, reduction to nodes), written once for curved sides and for F ⊂ Γ; **the existence of the far references is proved in a new way** (see below) |
| Theorem 3 | Theorem 1′ | constructor's Section 7′, shortened with the new far references |
| Theorem 4 (i)–(iii), Corollary 5 | Theorem 4, Corollary 5 | **blind reconstruction, Part I**, with the exponent 4; the hostile auditor has not read this proof |
| Theorem 4 (iv), last sentence of Corollary 5 | constructor's Remark 1 in Section 9, from (9.2) | the window estimate (9.2) of the constructor (step checked by the hostile audit), here with the error C·l⁴; not in the statements for the blind reader |

**New in the paper, not read by the auditor or the blind reader: Lemmas 3.3–3.5 (far references).** The constructor gets the measure λ_y from the Hahn–Banach theorem, the minimum principle and Hopf's lemma on Γ and on a limiting cone (Lemmas 3–7, 8.4). The hostile auditor gave a constructive second proof: the mean of the harmonic measures of two points y ± h·ν, summed over dyadic h, and for the cone an explicit conformal map. The paper keeps the auditor's idea and uses it directly on Γ. Near a corner v it changes the measure: a part c·h/ρ of the harmonic measure of y + hν is replaced by the harmonic measure of the point v − ρe/2 in place of v − ρe. This gives the gain c·h/(ρ+|x−y|) for all nodes x ∈ Γ at once, also for curved sides, so that the cone, the compactness argument and the perturbation of the cone (constructor's Lemmas 3, 4, 5, 7 and Section 8.4) are not needed. So the statement (the existence of λ_y with the properties used) has three proofs: the constructor's, the auditor's and the one in the paper. Numerical tests (evidence only): `code_integrator/far_reference_square.py` (square, ρ from 0.2 to 0.0004: the constant in the gain stays ≥ 0.024; without the change it tends to 0), `far_reference_polygons.py` (triangle with an angle of 20°, bent segments, end points: the same picture), `interior_estimate_square.py` ((7.3) of the paper), `elementary_inequalities.py` (Lemma 4.1, (4.6), (7.5)).

**By-products, NOT verified by an audit** (read by one helper of the integrator, who found them correct): (1) Remark 7.4 of the paper, Theorem 3 for all K with (H) whose outer boundary lies in a finite union of disjoint polygons and polygonal arcs, if the polygons contained in it are convex; (2) Proposition 6.3 of the paper, Λ_n ≤ n[diam(K)/d · e^{nG(d)}]^C for every regular K whose outer boundary F lies in a union Γ as in Theorem 1, for all 0 < d ≤ diam K and all τ-Leja sequences with x_j ∈ F for j ≥ 1. This is the form of the bound that the question gives as an example. The sheet mentions (2) only as not audited, and it does not mention (1).

**Third reading.** While writing the paper the integrator re-derived, in the form in which they are used there, the constructor's Sections 1, 2, 5, 6, 7, 7′, 8 (without 8.1 and 8.4) and 8′, and Part I of the blind reconstruction. No error was found. The constructor's Section 9 (exponent 8) and Parts II–IV of the blind reconstruction were read, not re-derived.

## Known and new

- *Known.* Λ_n^{1/n} → 1 for every τ-Leja sequence of every compact set of positive capacity: Totik, J. Approx. Theory 287 (2023), Theorem 1 (the statement was read on the page of the publisher on 29 December 2026); this answers the first part of the question on the sheet. No rate for general plane sets and no polynomial bound for a set with corners was found in the literature (searches of the constructor, the auditor and the integrator on 29 December 2026: web, arXiv, Crossref). Near misses: Pouchol, arXiv:2607.01836v2 (real line, lower bounds in ℂ); arXiv:2610.40177 (multivariate grids, images of disc Leja points); arXiv:2311.06511 (numerics).
- *Credit.* Moving references and Elementary Inequality 1: [AN]. Two reference points with random or balanced weights: [AN], Pouchol. Reference measures given by the hitting distribution of discs about the later nodes: `leja-complex-5` (paper `leja-doubling`).
- *New as far as we can tell:* Theorems 1, 3 and 4 of the paper, apart from the known cases named in its Section 1.3.

## What stays open

Polynomial growth of Λ_n for general uniformly perfect K ⊂ ℂ. Simplest open cases: polygons with a re-entrant corner (the far references do not exist there; paper, Section 9.1), cusps, branch points. (Dated note, 30 December 2026, 04:30 PT: re-entrant corners and branch points are settled for all finite unions of line segments, for instance the L-shape and the letter T, and polynomial growth holds also for C^(1,α) curves and for quasiconformal Cantor sets; see `targets/leja-general-3/AUDIT.md`. Cusps, quasicircles and Lipschitz graphs stay open.) Polynomial growth for τ < 1 with nodes inside a curved outer boundary other than a circle. Explicit exponents. The bound in the form Λ_n ≤ Cn[diam(K)e^{nG(δ)}/δ]^C of the question is verified only on lines ([AN]), circles, between a circle and its disc, and on convex arcs of turning ≤ π/4.

## Record

Integration of 29 December 2026 (files in `INTEGRATION.md`): new paper `paper/leja-planar-sets` (final, passed two independent paper audits (29 December 2026, 20:13 PT)); sheet N162 rewritten: new results (a) and (b); the older results (b) smooth boundaries, (d) doubling measures and the bound for Λ_n in (e) are contained in them and are now in one short paragraph; (a), (c), (e)+(f), (g), (h) of the version of 22 December are now (c), (d), (e), (f), (g). Texts written before use the old letters. Literature status PARTIALLY SOLVED and progress partial are unchanged by this record.

**Added on 30 December 2026, 10:09 PT.** The general question for uniformly perfect K has the answer no (`targets/leja-general-2/constructor_A2_up.md`, Theorem 12). Record: `targets/leja-general-2/AUDIT_U.md`. For connected K it is open. (Note of 30 December 2026, 14:38 PT: for connected K and tau <= e^{-6} the answer is no, too, `targets/leja-general-3/AUDIT.md`, fifth part; for tau = 1 it is open. 16:25 PT: for tau = 1 the answer is no, too, for a suitable first point, sixth part there.)
