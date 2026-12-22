# Status — paper/skeleton-topology

- Target: skeleton-topology (P037-Q6; problem N068; twin P067-Q12). Question 12.5 of F. Nazarov, M. Sodin and A. Volberg,
  *Transportation to random zeroes by the gradient flow*, Geom. Funct. Anal. 17 (2007), 887–935, §12.4 "The skeleton topology"
  (arXiv:math/0510654v3, pp. 50–51), quoted verbatim from `data/src/P037/section12.tex`, lines 84–93. The twin in F. Nazarov and
  M. Sodin, *Random complex zeroes and random nodal lines*, ICM 2010, §2.2.3, is quoted verbatim from
  `data/src/P067/ICM2010-final.tex`, lines 875–881. **Question 12.5 remains open**; the paper says so in the abstract, at the end
  of §1.1 and in §10.
- Paper: `main.tex` (971 lines) / `main.pdf`, **25 pp.**, "On the topology of the skeleton of the gradient flow of the Gaussian
  entire function potential". Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`); PDF Author "Curated by Paata
  Ivanisvili", Creator and Producer empty. Three pdflatex passes in `/tmp`, with no warnings, no undefined references or citations
  and no over- or underfull boxes; no auxiliary files in this folder. md5 of the revised version (`REVISIONS.md`): `main.tex`
  d61296e3…, `main.pdf` 16e0ddf2…; of the audited version: `main.tex` 11120c19…, `main.pdf` f76aa724…. One figure, drawn in TikZ
  in the source. The only acknowledgment line is the required last line before the bibliography.
- Written from `targets/skeleton-topology/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md`). Audit fixes applied:
  - F1: Theorem 1.4(a), clopen connectivity argument.
  - F2: Lemma 2.3 and Theorem 1.4(b), via Diestel Lemma 4.2.2.
  - F3: Theorem 1.4(d), outer-block argument.
  - F5: the routine points of the soft realisation, written out in §5.
  - F6–F8: Lemma 7.2; F7 is the disc example in Remark 7.3(ii).
  - F11: Proposition 7.4 and Corollary 7.5, with q ≢ 0, strictness via rigid motions, and the closed-sector condition.
  - F12 concerned the constructor's certificate scripts, which the paper does not use. `code/` contains the audit's independent
    re-certification and the blind reconstruction's checker, with new docstrings.
- Not claimed:
  - the converse of the hot-spot reduction (C4a: genericity step F9 and corner gap); Remark 7.3(iv) says it is unknown;
  - the fold analysis C4d;
  - the absence of loop saddles C4c, which appears only as the second half of Conjecture 1.10.

## Contents and status of the results
Numbering as in the compiled paper. **VERIFIED** means an item of the verdict in `AUDIT.md` (hostile audit and blind
reconstruction).

| Item | Statement | Status |
|---|---|---|
| §1.1, Question 1.3, Remark 4.3 | Question 12.5 and its twin quoted; read as "is some admissible configuration excluded almost surely?"; an almost sure restriction on unmarked finite subgraphs of K answers Question 1.3 affirmatively | quotations verbatim; Remark 4.3 elementary, written for the paper; **Question 12.5 open** |
| Definitions 1.1, 1.2 | skeleton, loop, loop saddle, bulb, finite plane multigraph, configuration, admissibility (T1), (T2), patch, occurrence | definitions, as in `NOTE.md` |
| §2 | the almost sure sets 𝒫₀, 𝒫₁ (Definition 2.1, Lemma 2.2; no long gradient curves, from [NSV07, Thm 1.4]); facts (F1)–(F5) from [Iva1]; plane topology (P1)–(P4), with Euler's formula for plane multigraphs; Lemma 2.3: an edge of a finite plane multigraph is a cut edge iff it has the same face on both sides | cited or standard (F2) |
| Theorem 1.4(a) (Lemma 3.1) | a.s. K is a closed, connected, locally finite plane multigraph whose faces are exactly the basins; every basin is a bounded open disk whose boundary is connected and is the union of finitely many closed edges | **VERIFIED** (verdict item 1; F1) |
| Theorem 1.4(b) | the two sides of e_s lie in the same face ⇔ s is a loop saddle ⇔ e_s is an isthmus | **VERIFIED** (item 2; F2) |
| Theorem 1.4(c) (Lemma 3.2) | deg m = 1 ⇒ the edge at m belongs to a loop saddle s, m lies in its bulb Ω, K ∩ Ω̄ is an arc, and Ω contains no zero | **VERIFIED** (item 2) |
| Theorem 1.4(d) | a vertex carrying a loop has degree ≥ 4 or is incident to an isthmus | **VERIFIED** (item 3; F3) |
| Proposition 3.3 = Theorem 1.8(a) | Ω contains a zero ⇔ K ∩ Ω̄ contains a cycle; a zero-free bulb contains a vertex of degree 1; hence K has a vertex of degree 1 iff some loop saddle has a zero-free bulb | **beyond the verified list; blind check by paper audit 1: VALID** (constructor §1.3(ii); hostile VALID); one sentence of the proof corrected (audit 1 R1) |
| Lemmas 4.1, 4.2 | an interior vertex of a patch has the same degree in K and in the patch; an edge of a patch is a cut edge iff it is an isthmus of K | elementary, written for the paper |
| Theorem 1.5 (§5: Lemmas 5.1–5.3, Corollary 5.4) | soft realisation under (S1)–(S4) | **VERIFIED** (item 4); the routine points R1–R10 of F5 are written out; both paper audits read the written proof, and their corrections are applied (audit 1 R3–R6, audit 2 R2–R4, R6; `REVISIONS.md`) |
| Theorem 1.6, §6 | (a) wheels W_N, N ≥ 4 (Proposition 6.3, g = z^N − 1; the hub has degree N); (b) the monogon (Proposition 6.4, g = z e^z); (c) all finite patches of the square (Proposition 6.5), hexagonal (Proposition 6.6) and triangular (Proposition 6.8) tilings; vertices of every degree d ≥ 3 | **VERIFIED** (item 5). Propositions 6.3–6.6 and Lemmas 6.1, 6.2, 6.7 are proved analytically, written out for the paper along the lines of the blind reconstruction, with constants checked by `code/constants.py`. Proposition 6.8 is computer-assisted (`code/cert_tilings.py`, `code/cert_triangular_theta.py`). **Flag:** the verdict says "vertices of every degree"; the paper claims every d ≥ 3, with d ≥ 4 from the wheels and d = 3 from three hexagons at a vertex (Proposition 6.6 with Lemma 4.1). Degrees 1 and 2 are not covered (§1.3, §1.4). |
| Definition 7.1, Lemma 7.2, Theorem 1.8(b) | class 𝒟 and the hot-spot property (H); (H) for every pair in 𝒟 ⇒ a.s. no vertex of degree 1 | **beyond the verified list; blind check by paper audit 2: VALID** (forward direction of C4a; hostile VALID WITH FIXES F6–F8); the remark after Definition 7.1 completed (audit 2 R1) |
| Remark 7.3 | area of the bulb θ/2; the disc example (F7); formal narrow-escape heuristic; converse open | elementary, or heuristic and labelled as such |
| Proposition 7.4, Corollary 7.5 | vector field criterion (C4b in the audited form): there is no holomorphic q ≢ 0 with Re q′ ≥ 0, ⟨q, v⟩ ≤ 0 on δ₁ ∪ δ₂ and the closed-sector condition at a₀; the special cases q = z − c and q ≡ d | **beyond the verified list; blind check by paper audit 1: VALID** (hostile VALID WITH FIXES F11; also checked by paper audit 2: VALID) |
| Proposition 7.6, Theorem 1.8(c) | if V has a critical point p, then D is not star-shaped with respect to p, so convex pairs have (H); a zero-free bulb is not star-shaped with respect to any critical point and not convex, and the distance to a₀ is not nonincreasing along both separatrices | **beyond the verified list; blind check by paper audit 1 and hostile line-by-line check by paper audit 2: both VALID** (Proposition H of the hostile auditor; proof reconstructed for the paper from a nodal-domain argument with Hopf's lemma, attributed to Hatcher's Neumann-convexity argument) |
| Lemmas 8.1, 8.2 | gaps: G(e) is a gap of B(a_out(e)), and e ↦ G(e) is injective; \|ℒ_b\| ≤ r_b − 1, hence deg(m) − M(m) ≥ the number of loops at m | **beyond the verified list; blind check by paper audit 2: VALID** (new proof via a last-exit path lemma; extends [Iva1, Lemma 7.5(iii)]) |
| Proposition 1.9 (§8), Figure 1(d) | a degree-3 vertex on two bigon faces has its three edges going to one vertex m with deg(m) − M(m) > the number of loops at m; if [Iva1, Question 12.4] has an affirmative answer, the configuration Θ, which has no cut edge, is excluded a.s. | **beyond the verified list; blind check by paper audit 2: VALID** (C6; hostile VALID; proof completed for the paper with an Euler count, bigons via (P4) and an extra gap at m) |
| Conjecture 1.10 | every admissible configuration without cut edges occurs with positive probability, and a.s. K has no isthmus | conjecture; by Proposition 1.9 its first half and an affirmative answer to [Iva1, Question 12.4] cannot both hold |
| §9 | numerics: no bridge vertex of degree 3 among 441 (6437 maxima; 18.1 expected under independence); deg − M = number of loops at 12,796 further maxima (25,734 together with [Iva1]); no theta configuration at 3018 degree-3 maxima (4.7 expected under independence, P ≈ 0.009) | evidence, labelled as such; outputs in `code/numerics/` |
| §10 | open: Question 12.5; Question 1.7 and (H); Θ; vertices of degree two; general realisation; the sphere version [NSV07, Question 12.6] | — |

## Beyond the verified list: blind checks by the paper audits
1. Proposition 3.3 = Theorem 1.8(a) (a zero-free bulb contains a vertex of degree 1): blind check by paper audit 1, VALID.
2. Lemma 7.2 and Theorem 1.8(b): the hot-spot reduction, with fixes F6–F8: blind check by paper audit 2, VALID.
3. Proposition 7.4 and Corollary 7.5: C4b with F11: blind check by paper audit 1, VALID; also checked by paper audit 2, VALID.
4. Proposition 7.6 and Theorem 1.8(c): Proposition H: blind check by paper audit 1 and hostile line-by-line check by paper
   audit 2, both VALID.
5. Lemmas 8.1, 8.2 (gaps) and Proposition 1.9: (R2) ⇒ no theta, C6: blind check by paper audit 2, VALID.

All five items received blind checks: items 1, 3 and 4 by paper audit 1, items 2 and 5 by paper audit 2; item 4 also received a
hostile check by paper audit 2.

Also written out for the paper and worth a careful read:
- the analytic proofs in §6 (Lemmas 6.1, 6.2, 6.7, Propositions 6.3–6.6);
- the soft-realisation proof in §5;
- Lemmas 4.1, 4.2 and Remark 4.3.

## Code (`code/`, every file < 1 MB, at most 2 cores)
- Certificates in Arb ball arithmetic, all single-threaded:
  - `constants.py` → `constants.txt` (ALL CHECKS PASSED; the wheel inequality for N = 4, 5, 6 and the constants of Propositions 6.5, 6.6);
  - `cert_tilings.py all` → `cert_tilings.txt` (CERTIFIED for square, hex and tri);
  - `cert_triangular_theta.py` → `cert_triangular_theta.txt` (ALL CHECKS PASSED).
- All three were re-run on the final version, and the outputs agree with the stored files apart from timing lines.
- `numerics/` uses the read-only Monte Carlo pipeline of `paper/gef-basins/code/montecarlo`, run with at most 2 worker
  processes:
  - `bridge_degrees.py` (seeds 500000–500299);
  - `cut_vertices.py` (seeds 700000–700599);
  - `theta_search.py` (seeds 700000–700599 and 701000–703999).
  - Outputs are the `.txt` files there; they are evidence, not proof.

## References
30 items, all cited.
- Journal and proceedings items, checked against the DOI metadata (volume, issue, pages, year):
  - BB99, BW99, CS19, Fle75, GW16, Hat25, HS14, Joh17, NSV07, OS98, Pei73, PWPK10, SSH06, ST04, SW19;
  - JM20, together with its erratum, Ann. of Math. 195 (2022), 337–362;
  - NS10, pp. 1450–1484; the DOI metadata list the distribution year 2011, while the volume is dated 2010.
- Books (Arn88, Die17, GrTu87, GT01, Har82, Hat02, HKPV09, HPS77, MT01, Per01) carry standard bibliographic data. The
  locators were cited from the standard editions and not re-read against a copy, so the paper audits should confirm them:
  - Diestel, Lemma 4.2.2 and Theorem 4.2.9;
  - Hatcher, Proposition 2B.1;
  - Gilbarg–Trudinger, Lemma 3.4;
  - Arnold, Chapter 5;
  - Perko, §2.7.
- DLMF §§20.2, 20.5 and 23.2 were checked against the online pages.
- Hat25, Definition 1.4 and Proposition 1.5, was checked against the arXiv version.
- NSV07: Theorems 1.2 and 1.4, §12.3 and Questions 12.5, 12.6 were checked against `data/src/P037`.
- [Iva1] = `paper/gef-basins` and [Iva2] = `paper/basin-tails` are the project's companion papers, cited with the author line
  "Curated by Paata Ivanisvili". Their statement numbers and counts were checked against their `main.tex`: 2,506,802 saddles,
  12,938 maxima, Questions 12.1 and 12.4, Remark 12.3, Theorem B, and Theorem 1 of [Iva2].

## Status
**FINAL** (passed two independent paper audits; both round-1 re-reviews PASS on main.tex md5 d61296e3…, main.pdf md5 16e0ddf2…;
`REVISIONS.md`). All required changes are applied (audit 1 R1–R8, audit 2 R1–R6, duplicates merged), together with seven of the
twelve optional suggestions; `REVISIONS.md` lists each change with old and new line numbers, and the reasons for the five declined
suggestions.

## Audits
- 2026-12-06 22:06 PT: paper audit 1 (bc-b49d69b1…) and paper audit 2 (bc-3b6c38bd…) launched (time box ~3 h, incremental saving). Blind checks of the statements
  beyond the verified list: audit 1 re-derives items 1 (Prop. 3.3), 3 (Prop. 7.4/Cor. 7.5) and 4 (Prop. 7.6, Proposition H); audit 2 re-derives items 2 (hot-spot
  reduction) and 5 (gaps lemmas, theta proposition) and checks item 4 line by line as a hostile referee (item 4 had no previous check).
- 2026-12-06 22:39 PT: paper audit 2 finished (`AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS** — no mathematical error; Question 12.5 stated as open; build,
  metadata, credit, references and code reruns pass. Beyond-the-list items, each derived before reading the proofs: item 2 (Lemma 7.2 / Thm 1.8(b)) VALID,
  item 4 (Prop. 7.6 / Thm 1.8(c), hostile check) VALID, item 5 (Lemmas 8.1–8.2 / Prop. 1.9) VALID, item 3 (also checked) VALID. Required (none alters a statement):
  R1 (l. 693) the justification also needs DΨ = I + o(1); R2 (l. 442) delete the unused ν₂; R3 (l. 415, 461) the Gronwall estimate is applied outside its
  domain — take η < 1/4 and a compact neighbourhood of the orbit; R4 (l. 500) one sentence on why p_∞ lies on the face containing ∞; R5 (l. 282) 'meets the two
  components' → 'meets one of'; R6 (§5) X_g names both a set and a vector field. Paper audit 1 pending.
- 2026-12-06 22:46 PT: paper audit 1 finished (`AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS** — no error affects any stated result. Beyond-the-list items,
  derived before reading the proofs: Prop. 3.3 VALID, Prop. 7.4 / Cor. 7.5 VALID, Prop. 7.6 / Thm 1.8(c) VALID (Proposition H now has a blind derivation and a
  hostile check); 'every degree d ≥ 3 occurs' VALID; both certificates rerun with identical output; quotations, references, build, metadata fine. Required:
  R1 (l. 353) a false sentence about the edges at m_in; R2 (l. 377) Remark 4.3 needs Γ₀ without isolated vertices; R3 X_g used for a set and a vector field (=
  audit 2 R6); R4 (l. 442) delete ν₂ (= audit 2 R2); R5 (l. 456, 461) Gronwall bound used outside N′ — weaken to distance η (cf. audit 2 R3); R6 (l. 498, 500)
  choose p_∞ on the unbounded face (cf. audit 2 R4); R7 (l. 631) concavity holds only on [0, π√3/2); R8 (l. 642) Lemma 6.7 needs the p_j pairwise
  incongruent mod Λ.
- 2026-12-06 23:10 PT: revisions applied (`REVISIONS.md`): all required changes (audit 1 R1–R8, audit 2 R1–R6, duplicates merged; the Gronwall item reconciled as η < 1/4, y_{s,j} the first point at distance 4η, (5.1) applied on a compact neighbourhood N″ ⊂ D(0,R₀+1) ∖ 𝒵_g; the set renamed 𝓑_g) and optional audit 1 O2, O5 and audit 2 O1–O4, O6; declined audit 1 O1, O3, O4, O6 and audit 2 O5, with reasons; only Lemma 6.7 and Remark 4.3 gain a hypothesis (each is weakened); certificates unaffected; `main.tex` d61296e3… (971 lines), `main.pdf` 16e0ddf2… (25 pp.). Awaiting confirmation by both auditors.
- 2026-12-06 23:24 PT: re-reviews (round 1, main.tex md5 d61296e3…, main.pdf md5 16e0ddf2…): paper audit 2 **PASS** — its R1–R6 and audit 1's R1–R8 applied correctly, including the Gronwall fix (η < 1/4, first point at distance 4η, the estimate applied on N″) and the pairwise-incongruence hypothesis in Lemma 6.7; optional changes correct, no new claims; clean three-pass build, PDF current, metadata and writing rule fine (three non-blocking remarks in `AUDIT_paper_2.md`). Paper audit 1 **PASS** — R1–R8 and audit 2's required items correct; the reworked R5 Gronwall argument holds step by step; every use of Lemma 6.7, in the paper and in the certificate script, meets the new hypothesis; nothing new claimed; rebuild clean, PDF and metadata current. Optional notes not applied to the final text (DLMF 20.5.1 for simple zeros; the letter N′ at l. 408); in `STATUS.md`/`REVISIONS.md` the DOI agency's name is replaced by "the DOI metadata". Status: **FINAL** (passed two independent paper audits).

# Version 2

## Summary
- Title unchanged: "On the topology of the skeleton of the gradient flow of the Gaussian entire function potential". Author line and PDF
  Author "Curated by Paata Ivanisvili" (`\author{\NoCaseChange{…}}`, `pdfauthor`); Creator and Producer empty.
- Paper (version 2, revision 1): `main.tex` (1193 lines) / `main.pdf`, **33 pp.** (version 1: 971 lines, 25 pp.). md5: `main.tex`
  dfc8bf41a9472a4df3626cd78c689622, `main.pdf` 966be0d2b9fb36ac6de09de354789859 (audited version 2: `main.tex` 322fe5a9faf5ce22c354b5c1e39ca9e2,
  `main.pdf` f34ca6d61c5ec27a098d192ae884146f). Four pdflatex passes in `/tmp`: no warnings, no undefined references or citations, no over- or
  underfull boxes; no auxiliary files in this folder. The acknowledgment line is unchanged and is still the only mention of software tools; the
  certification names the open-source libraries it uses (Arb through python-flint, mpmath, NumPy, SciPy).
- **Version 2: FINAL** (2026-12-08 17:28 PT; both version-2 paper audits passed with fixes and both confirmed version 2, revision 1 with PASS: `AUDIT_paper_1_v2.md` and `AUDIT_paper_2_v2.md`, sections "Confirmation round (version 2, revision 1)"; `main.tex` md5 dfc8bf41a9472a4df3626cd78c689622, `main.pdf` md5 966be0d2b9fb36ac6de09de354789859, 33 pp., commit 547201d3; certification CERTIFIED with every check rigorous). (History:) Version 2, revision 1 was awaiting confirmation by both paper auditors. Both version-2 audits returned PASS WITH FIXES;
  revision 1 applies their required fixes (see "Revision 1" below and `REVISIONS.md`, "Version 2, revision 1").
- N068 stays PARTIAL (stronger): Question 12.5 of [NSV07] and Conjecture 1.10 (= Conjecture A, including "almost surely K has no isthmus") remain
  open. The paper says so in the abstract, at the end of §1.1, after Theorem 1.11 and in §10.
- Written from `targets/skeleton-topology/AUDIT.md` (md5 ff3c2053…; second pass and coordinator's verdict of 2026-12-08 15:17 PT),
  `constructor_B.md` (0734c592…), `code_B/`, `audit_hostile_B.md` (e1752c9e…) and `blind_reconstruction_B.md` (81a6e5f4…).

## New results
| Item | Statement | Status and sources |
|---|---|---|
| Theorem 1.11 (= Theorem B) [computer-assisted] | g = Σ_{k=0}^{199} c_k z^k, where c_k are the real binary64 numbers of `code/g125_coeffs.txt`. Then g has simple zeros a, ā, b with \|a − (4.465769 + 0.731926i)\| < 10⁻⁶ and \|b − 6.273705\| < 10⁻⁶; (S1)–(S4) of Theorem 1.5 hold for F = {a, ā, b}; and (Γ_g, {B_g(a), B_g(ā), B_g(b)}) is equivalent to Θ (Figure 1(d)). Hence Θ occurs with positive probability | **VERIFIED** (coordinator's verdict, second pass). Constructor: `constructor_B.md`. Hostile audit `audit_hostile_B.md`: VALID WITH FIXES (rerun; all 7 negative controls give NOT CERTIFIED; own re-verification of (C1)–(C6) in Arb with different enclosures and its own region W ⊇ ours; mpmath for the Krawczyk tests, the signs of w(s₂), w(t₂) and the 12 tightest tube walls, smallest margin 9.2·10⁻⁵). Independent re-certification `blind_reconstruction_B.md`: VALID (blind to the constructor's scripts; own complex disk arithmetic and Krawczyk tests in mpmath.iv, no Arb; 15,917 segment inequalities; faces by exact rational winding numbers). Rerun for version 2 below |
| Corollary 1.12 (= Corollary B) | with positive probability K has a vertex of degree 3 on the boundary of two faces each bounded by exactly two edges, hence a local maximum m with deg(m) − M(m) > the number of loops at m; [Iva1, Question 12.4] has a negative answer | **VERIFIED** (same verdict); Theorem 1.11 with Proposition 1.9 |
| §1.5, after Corollary 1.12 | in an occurrence of Θ the marked faces are bounded by 2, 2 and 5 edges, so faces bounded by exactly 2 and by exactly 5 edges occur with positive probability | immediate from Theorem 1.11; new in the paper, not in the verdict (flag 1) |
| Proposition 8.3, (C1)–(C6) [computer-assisted] | the certified facts. (C1): Krawczyk squares for the 7 critical points and disks for the 2 zeros, with types, order on ℝ, w(s₂) > 2.05 and w(t₂) < −4.31. (C2): trap disks at m, v, u. (C3): cones at s₁, t₁, t₂ with (8.2). (C4): admissible tubes with 151, 529, 254, 656 and 256 pieces after P₁; P₁ and the pieces avoid the ten critical points. (C5): the only zeros of g in W⁺ ⊃ W (W: 41,024 squares of side 1/64) are a, ā, b, and the only critical points of U there are the ten. (C6): the segment from Re a to a misses E_{s₁} | `code/cert_theta.py` → `code/cert_theta.txt`, RESULT: CERTIFIED (below); since revision 1 the (C4) test, the marking of (C5) and (C6) are decided exactly, in rational arithmetic; constructor_B (C1)–(C6); both independent checks (Remark 8.9) |
| Lemma 8.4 (φ-form enclosure); Lemmas 8.5–8.7 (trap disk, cone, tube); Lemma 8.8 (symmetric Jordan curve) | error control, and the lemmas that turn (C1)–(C6) into statements about gradient curves. Since revision 1, Lemma 8.7 assumes only that the tube contains no critical point of U: the hypothesis "no zero of g", which (C4)–(C5) do not give, was removed, since the gradient curve stays in {U ≥ U(γ(0))}, which contains no zero | written for the paper from constructor_B §3 and the hostile audit's re-derivation (its §1.3); Lemma 8.6 contains the L1 argument; Lemma 8.7 revised after R1 of both version-2 audits |
| §8.5, Steps 1–8, and the proof of Corollary 1.12 | identification of the faces: separatrices from cones and tubes; the Jordan curve T with closure(int T) ⊂ W (flood fill); the real edge [m, v]; the theta inside T; Euler count (4 faces); faces = basins; (S1)–(S4); equivalence with Θ by rotation systems [MT01, §3.2] | written for the paper from constructor_B §4, Steps 1–9 (checked one by one in hostile audit §1.4); Step 4 and the final comparison with Θ are argued differently (flags 3, 4) |
| Remark 8.9 | the two independent checks | summary of `audit_hostile_B.md` §3 and `blind_reconstruction_B.md` (flag 7) |
| Remark 8.10 | how g was found; real coefficients favour thetas (reflection argument) | heuristic, labelled as such; constructor_B §1 and Lemma 1 |

## Fixes applied
Paper (hostile audit B, §5 items 1–8 and §1 items L1–L3):
1. Abstract: the last sentences now state the computer-assisted result for a polynomial of degree 199 and the negative answer to the
   loop-count question. "This question remains open." (Question 12.5) is kept.
2. Theorem 1.11 and Corollary 1.12 are in §1.5, directly after Conjecture 1.10, which follows Proposition 1.9; so no version-1 number
   changes. They state g, the coefficient file and F = {a, ā, b}, and are followed by a proof outline. The full proof is in §§8.2–8.5, with
   the code pointer in §8.3.
3. Version-1 l. 222: "We do not know which, if either, is true." is replaced. The 3018-vertex count now shows that thetas are rare in
   complex samples, followed by "Nevertheless, they occur." and Theorem 1.11. The paragraph after Corollary 1.12 says that Conjecture 1.10
   remains open and that Question 1.3 is not answered. The frequencies in real-coefficient samples (constructor_B §5) are not included
   (flag 9).
4. Version-1 l. 846: the paragraph "We do not know whether Θ occurs …" is replaced by a lead-in to §§8.2–8.5, and "Conversely, …" is
   deleted. The version-1 text of §8 is now §8.1 "Gaps".
5. Version-1 l. 858–860 (§9): replaced by "Nevertheless, they occur with positive probability by Theorem 1.11, and by Corollary 1.12 the
   equality deg(m) − M(m) = ℓ(m), which held at all 25,734 local maxima tested, fails with positive probability; these samples suggest
   that this probability is small."
6. §10(2) is now "Thetas and certified configurations" (density of thetas per unit area; systematic certificates for further
   configurations without cut edges). "Question 12.5 of [NSV07] remains open." is kept in the preamble of §10. §10(4) now says that the
   model of Theorem 1.11 was found by a numerical search.
7. Figure 1(d): `bend left=40`/`bend right=40` → `bend left=20`/`bend right=20`. Page 4 of the final PDF was rendered to PNG in `/tmp` and
   inspected: the three m–v arcs stay inside the triangle. The caption now says that Θ occurs with positive probability by Theorem 1.11.
8. §1.6: Theorem 1.11 is described as a second computer-assisted application of Theorem 1.5, with trust base Arb through python-flint, the
   validated-numerics tools [Tuc11, Kra69, Moo77, Neu90] and the independent re-verification (Remark 8.9). Credit: "Question 12.4 of the
   companion paper [Iva1] is answered by Corollary 1.12." §1.7 (organisation) is updated.
- L1: the proof of Lemma 8.6 (cone lemma) includes the auditor's argument that the exact unstable eigenvector at the true saddle lies in
  the interior of the linear cone (strict inflow through its sides), so that one ascending separatrix enters the cone.
- L2: (C1) states w(s₂) > 2.05 and w(t₂) < −4.31 as certified from the Arb enclosures (code fix K1). Step 4 obtains the edge [m, v] by
  monotonicity of U on the intervals (m, s₂) and (s₂, v), which contain no critical point; the sign of w(s₂) is then a consistency check
  (flag 3).
- L3: (C4) requires P₁ and the pieces to avoid the ten critical points (code fix K2). The paragraph after Proposition 8.3 says that P₁
  comes within 0.0128 of s₁ and 0.0425 of t₁ and t₂.

Code (`code/`, copied from `targets/skeleton-topology/code_B/`; `ballg.py` and `g125_coeffs.txt` unchanged):
- K1 (`cert_theta.py`): the types of s₂ and t₂ are certified from the Arb ball of w over the Krawczyk square
  (`w(s2) >= 2.050690 > 1, w(t2) <= -4.317652 < -1`) instead of by a float comparison. A missing Krawczyk enclosure is reported as a failure.
- K2 (`cert_theta.py`): the distance check against the ten critical points runs over P₁ and the pieces, not over the pieces only.
- K3 (`cert_theta_W.py`): `box_in_disk` decides "closed square ⊂ open disk" exactly, in rational arithmetic on the binary64 corners,
  centre and radius. Before, the corner differences were formed in floats and then passed to Arb.
- The docstrings now refer to Proposition 8.3 and Theorem 1.11 and give the usage.

## Revision 1 (response to the version-2 paper audits)
Full record, with every old and new text and the exact code changes: `REVISIONS.md`, "Version 2, revision 1". `main.tex` changed in 11
lines (918, 921, 951, 955, 957, 959, 994, 998, 1014, 1026, 1042), all in place. The only statement that changed is that of Lemma 8.7,
which loses a hypothesis; no theorem, proposition or corollary and no number changed.
- R1 of both audits (text only): Lemma 8.7 no longer assumes that the tube contains no zero of g (l. 994); its proof (l. 998, audit 2's
  text) keeps the gradient curve in the compact set P_i ∩ {U ≥ U(γ(0))}, which contains no zero; Step 1 (l. 1014) no longer claims that
  the tubes are zero-free.
- Exact checks (audit 2 R2, R3; audit 1 R2 = audit 2 R4), code and §8.3:
  - (C4): `cert_theta.py` decides exactly, in `Fraction` arithmetic, that the centre p̃ of each of the ten points lies outside every
    polygon of the tubes, at squared distance more than (10⁻⁶)² (l. 955 rewritten);
  - (C5): `cert_theta_W.py` computes the enlarged bounding boxes, with δ = 10⁻⁹ for every piece including the disks, and the square
    indices exactly; the frame condition is a `check` instead of an `assert` (audit 1 O5) (l. 957 rewritten);
  - (C6): audit 1's exact test, verbatim: every piece of E_{s₁,v} ∪ E_{s₁,m} is disjoint from the rectangle
    [Re ã − ρ₀, Re ã + ρ₀] × [0, Im ã + 2ρ₀] (l. 959, audit 1's text). Audit 2's alternatives (a bounding-box strip test, or a counting
    argument in Step 7) were not used.
  - §8.3 (l. 921) now says that every quantity that depends on g is computed in Arb, lists the exact rational decisions, describes the
    exit-face check, lists the remaining binary64 steps with their margins, explains decimal constants, and ends "So every check of the
    certification is rigorous."
- Optional corrections adopted: the location of the 4 squares of W⁺ ∖ W (l. 918, audit 1 O1 = audit 2 O3); t₂ ∉ e₂ in Step 5 (l. 1026,
  audit 1 O2); b is real (l. 951, audit 1 O3); "by (C1) and symmetry" in Step 8 (l. 1042, audit 2 O4); the §8.3 items above (audit 1
  O4, audit 2 O2, O5); the corrections to this part of `STATUS.md` (audit 1 O6, audit 2 §G).
- Not adopted: audit 2 O1 (it would change the wording of (C5) in Proposition 8.3), audit 2 O3's wording (the separatrices do not meet;
  their enclosures overlap), the zero disks in (C4) (alternative of R1), audit 2 R4 (a) and (b), audit 2 flags 10 (appendix) and 11
  (`paper/gef-basins` is outside this paper's files). Neumaier 1990 is confirmed by both audits; no change.

## Certification run (version 2, revision 1)
- Revision 1, 2026-12-08 16:53 and 16:59 PT: `nice -n 10 timeout 900 python3 cert_theta.py` (single-threaded), in a copy in /tmp of the
  four files of `code/` that it uses; the output was copied to `code/cert_theta.txt`. Wall time 72.8 s and 76.1 s on one core of a shared
  machine (load average about 5), exit code 0, empty stderr. The output ends with `ALL FAILURES: []` and **`RESULT: CERTIFIED`**; the two
  outputs are byte-identical.
- Versions: Python 3.12.3, python-flint 0.9.0 (Arb, 128-bit precision), NumPy 2.5.5, SciPy 1.18.1; Linux x86_64.
- md5: `cert_theta.txt` (output) a2d4c7905e9a4dc506a61ec79bd15d46; `cert_theta.py` a0978b2b41ba63b1692f31d0573ba3dd; `cert_theta_W.py`
  742a10dbab676d0c7601affec252e350; `ballg.py` a3f381d65e0f7abd5eafbaa7d65ee6ba; `g125_coeffs.txt` 0dda6dd7caf7f0ee48e6beac6e1f28a5,
  identical to `code_B/g125_coeffs.txt`. Every file is under 20 kB.
- Against the version-2 output (md5 135a5eca…), only six lines changed: the five (C4) distance lines, now exact (0.012750, 0.012750,
  0.042500, 0.042500, 0.042500), and the (C6) line. Every certified bound and count is unchanged (8480 segment checks, 4168 marked
  squares, W = 41,024 squares, 4 squares in W⁺ ∖ W, 20,604 box evaluations).
- Negative controls, each in its own copy in /tmp: the (C4) threshold raised to 0.013 fails `tube s1->v` and `tube s1->m`; a grid frame
  at x = 8.109375, which meets an enclosure, fails `enclosure leaves the grid` (twice) and `frame outside W`; (C6) moved to the line
  through s₁ fails `segment from Re a to a avoids e1`. All three end with `RESULT: NOT CERTIFIED`.
- The output has one timing field, "time 10s" in the (C5) line (l. 68). Both auditors' reruns and both runs of revision 1 reproduced it.
  (Corrected in revision 1: this part said before that the output has no timing lines.)
- Version 2, before revision 1 (2026-12-08 about 15:30 PT): the same command, in `code/`, about 67 s, exit code 0, CERTIFIED; md5 of
  the output 135a5ecae49039912505a46eb905f076, of `cert_theta.py` 37d6dc47e6864a11981a2361d85655f2 and of `cert_theta_W.py`
  db393cba43d1f8821c92798e072d6d32. Against the constructor's log `code_B/cert_theta_log.txt` (md5 dc6db712…), that output differed
  only in the new K1 line and in the K2 lines. The minimum distances, to P₁ and the pieces, were 0.0128, 0.0128, 0.0425, 0.0425, 0.0425;
  before, to the pieces only, they were 0.0210, 0.0210, 0.0700, 0.0475, 0.0700. Every other line, including all certified bounds, was
  identical.
- Coefficient provenance (not used in the proof): all 200 lines of `g125_coeffs.txt` are reproduced exactly as
  `float(xi[k]*math.exp(-0.5*math.lgamma(k+1)))` with `xi = numpy.random.default_rng(125).standard_normal(260)` (NumPy 2.5.5), as stated
  in constructor_B §1. Remark 8.10 says only that c_k is a binary64 approximation of ξ_k/√k!.

## Numbering map (version 1 → version 2)
- Every version-1 number is unchanged: all 64 labels were compared through `main.aux`. This covers §§1–10, Theorems 1.4–1.6 and 1.8,
  Proposition 1.9, Conjecture 1.10, Lemmas 8.1 and 8.2, equation (8.1), Figure 1 and all numbered statements of §§2–7, 9 and 10.
- New:
  - Theorem 1.11 and Corollary 1.12 (§1.5);
  - §8.1 "Gaps" (only the heading is new: it holds the version-1 text of §8, up to the proof of Proposition 1.9);
  - §8.2 "An explicit model of the theta": Table 1, Proposition 8.3, equation (8.2);
  - §8.3 "Verification of Proposition 8.3": Lemma 8.4;
  - §8.4 "Three lemmas": Lemmas 8.5–8.7;
  - §8.5 "Proof of Theorem 1.11 and Corollary 1.12": Lemma 8.8, Remarks 8.9 and 8.10;
  - references Kra69, Moo77, Neu90 and Tuc11 (now 34 items, all cited).
- Names from the sources:
  - Theorem B → Theorem 1.11; Corollary B → Corollary 1.12;
  - constructor's (C1)–(C6) → Proposition 8.3; constructor's Lemma 1 → Remark 8.10;
  - constructor's §4, Steps 1–9 → §8.5, Steps 1–8;
  - constructor's faces Φ, Ψ → Ω₊, Ω₋, Ω₀ (Φ_F and Ψ_s are taken in version 1);
  - cones → 𝒞 (K is the skeleton, Λ a lattice in §6); the rectangle → 𝓡 (R₀ is used in §5).

## Flags for the paper auditors
The outcome of the version-2 audits is added after each flag ("Audits:").
1. New consequence in §1.5: faces bounded by exactly 2 and by exactly 5 edges occur with positive probability. It is immediate from
   Theorem 1.11 and the definition of equivalence, but it is not in the verdict. Audits: valid, kept (audit 1 §1.2(e), audit 2 C.5).
2. Trust base: every proof-relevant inequality is checked in Arb through python-flint 0.9.0, or in exact rational arithmetic (convexity,
   box-in-disk). In version 2, three steps were floating-point bookkeeping with stated margins: the conversion of bounding boxes to grid
   indices in (C5), the check of (C6), and the distances in (C4) between the tubes and the ten points. Audits: audit 2 required all three
   to become exact (R2–R4); audit 1 required it for (C6) (R2) and found the other two sound in substance (§1.2(b)); the other binary64
   steps use sound margins (audit 2 C.4). Revision 1: the three steps are now decided exactly, in rational arithmetic on the binary64
   data, and §8.3 lists the remaining binary64 steps with their margins.
3. Step 4 (the real edge [m, v]) is argued by monotonicity of U on ℝ, not from the sign of w(s₂) as in constructor_B and hostile L2.
   w(s₂) > 1 is still certified, and is used only as a consistency check. Audits: verified (audit 1 §1.2(a), audit 2 C.2).
4. The final comparison with Θ (end of §8.5) uses rotation systems and [MT01, §3.2]. At m, counterclockwise: ē₂, ē₁, f̄₁, f̄₃, ē₃; at v:
   ē₂, ē₃, ē₁. Please check this against the drawing of Figure 1(d). Audits: verified against the drawing (audit 2 C.2).
5. New text written for the paper: the L1 argument in Lemma 8.6, Lemma 8.8 (symmetric Jordan curve lemma), and Step 3
   (closure(int T) ⊂ W by the flood fill). Audits: verified (audit 2 C.1, C.2).
6. P₁ comes within 0.01275 of s₁ (printed as 0.012750 since revision 1). The enclosures E_{s₁,m} and E_{t₁,m} overlap, which gives the 4
   squares of W⁺ ∖ W. These squares lie at distance about 0.3 to 0.4 from s₁ and s̄₁ (centres 5.2266 ± 1.0547i and 5.2578 ± 0.9609i),
   about 2.65 from m, and not near m, as this flag said before revision 1 (corrected after audit 1 O1 and audit 2 C.6; §8.2 now says
   so too). The hostile audit judged this harmless, because Step 5 never uses the grid to locate e₁ relative to T; audit 2 agrees.
7. Remark 8.9 describes two independent checks that are project reports, not publications. It says that they are not needed for the proof.
   Audits: fine as a remark that the proof does not use (audit 2 §G).
8. New references: Kra69 and Moo77 were checked against the DOI metadata; Tuc11 and Neu90 carry standard book data. For Neu90 the DOI
   metadata give 1991, while the cited year is 1990 (copyright year of Encyclopedia Math. Appl. vol. 37). Audits: 1990 is correct (the
   copyright page reads 1990, and 1991 is a later print date; audit 1 §1.2(f), audit 2 B); no change.
9. The real-coefficient frequencies of constructor_B §5 (7 thetas in seeds 1–6000) are not quoted. Only the reflection argument
   (Remark 8.10) is given, together with the 3018-vertex count for complex samples. This item was optional in the hostile audit, §5 item 3.
   Audits: fine (audit 2 §G).
10. Length grew from 25 to 33 pp., mostly in §8. Lemma 8.4 and the verification paragraphs of §8.3 could move to an appendix if a shorter
    version is preferred. Audits: the length is acceptable, the move is optional (audit 2 §G); not done.
11. Cross-paper consistency: Corollary 1.12 answers Question 12.4 of the companion paper [Iva1] = `paper/gef-basins`, which still poses
    it as open. Audits: true; worth recording in the status of `paper/gef-basins` (audit 2 §G), which is outside this paper's files.

## Audits (version 2)
- 2026-12-08 16:10 PT: version 2 written (this part). `main.tex` 322fe5a9…, `main.pdf` f34ca6d6… (33 pp.); certification rerun CERTIFIED.
  Awaiting two independent paper audits.
- 2026-12-08 16:32 PT (file time): paper audit 2 (version 2), `AUDIT_paper_2_v2.md` (md5 acd02b00…): **PASS WITH FIXES**. Theorem 1.11
  and Corollary 1.12 are correct. 4 required fixes: R1, the zero hypothesis of Lemma 8.7 (text only); R2–R4, exact versions of the
  (C4) distances, the (C5) marking and (C6), or for (C6) a counting argument in Step 7. 5 optional suggestions.
- 2026-12-08 16:43 PT (file time): paper audit 1 (version 2), `AUDIT_paper_1_v2.md` (md5 8eb42937…): **PASS WITH FIXES**. Theorem 1.11
  and Corollary 1.12 are correct. 2 required fixes: R1, the same gap as audit 2 R1 (text only); R2, an exact test of (C6), with code
  given and tested. 6 optional suggestions.
- 2026-12-08 17:15 PT: version 2, revision 1: R1 of both audits (text), exact (C4), (C5) marking and (C6) (code and §8.3), and the
  optional corrections listed in `REVISIONS.md`, "Version 2, revision 1". `main.tex` dfc8bf41…, `main.pdf` 966be0d2… (33 pp.);
  certification rerun CERTIFIED (76 s), output `cert_theta.txt` a2d4c790…. Status: **Version 2: FINAL** (was: Version 2, revision 1 — awaiting confirmation by
  both paper auditors.**
