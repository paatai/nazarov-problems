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
