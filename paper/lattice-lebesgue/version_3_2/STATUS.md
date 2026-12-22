Curated by Paata Ivanisvili

## Version 3.2 (04:19 PT, 22 December 2026): the later results on sets that are not convex; the paper stays FINAL

New: a dated note at the end of Section 1.3 with the classes of sets for which the conjecture is now proved, a dated note after Problem 13.1 on quasi-periodic sets, one sentence in the abstract, one in the item "Exponent one" of Section 1.2, one at the end of Section 10.3, and one entry of the bibliography ([N223]). This settles the three sentences that the entry for version 3.1 below lists as outdated. **The paper is now much weaker than the sheet N223; a new version with these results would have to be rewritten.**
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 3.2".
Acknowledgments: standard acknowledgment sentence.
40 pages. `main.tex` md5 `d1c20e21d30a21b896d3733713d6f835`, `main.pdf` md5 `2933de5d92fc94ca5a2d5a0b219cf31b`. Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `b4b4c3fa6074e8289d5b61509f14d5fe`, `main.pdf` md5 `5d6b467a6a9862eb7fd94cd4b4531d8a`; its record follows.

## Version 3.1 (01:02 PT, 22 December 2026): one conditional result added to the known results; the paper stays FINAL

A. E. Alsalem (arXiv:2612.03970v1, 2 December 2026, unrefereed), Theorem 3.15, states an inverse theorem for Littlewood's problem. If it is correct, L_N(W)/ln N tends to infinity for every bounded W in R^n, n >= 2, that contains a ball; the derivation is written out on the sheet N223. The item "Exponent one" of the known results says so; one reference added.
No theorem, proof or number changed. The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 3.1".
Not changed: three sentences on quasi-periodic protrusions (lines 1061, 1064 and 1449 of version 3, named in `catalog/recheck/paper_credit_updates_C.md`, Section 5, item 3), which the later target `quasiperiodic-halos` makes outdated.
39 pages. `main.tex` md5 `b4b4c3fa6074e8289d5b61509f14d5fe`, `main.pdf` md5 `5d6b467a6a9862eb7fd94cd4b4531d8a`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
Version 3, the text before: `main.tex` md5 `26ea66f456d9e83f76e481d5bd8f2d88`, `main.pdf` md5 `f68877e5445a36eb2890a18cfa0c299e`; its record follows. The paper stays FINAL.

# Status — paper/lattice-lebesgue

## FINAL (version 3; 2026-12-09 05:26 PT). Version 3, revision 1 passed both paper audits: audit 1 (`AUDIT_paper_1_v3.md`) PASS WITH FIXES → confirmation PASS; audit 2 (`AUDIT_paper_2_v3.md`) PASS WITH FIXES → confirmation PASS. `main.tex` md5 26ea66f456d9e83f76e481d5bd8f2d88, `main.pdf` md5 f68877e5445a36eb2890a18cfa0c299e, 39 pp. History: Version 3: draft (awaiting two paper audits)
- Written 2026-12-09, 12:18–13:00 UTC, in place (`main.tex`, `main.pdf`), from the third-round record in
  `targets/lattice-lebesgue/AUDIT.md` ("Coordinator's verdict, third round", 04:18 PT): `constructor_B2.md` (md5 8b905ae2…),
  `audit_hostile_B2.md` (md5 ef1b26c0…; every fix applied, see the table), `blind_reconstruction_B2.md` (md5 8d819bbb…).
- Files: `main.tex` md5 a15bf8b2e396774f8ffd46d288a494fd, `main.pdf` md5 80d49efdd36eeed161d5dbaab8719e0d, **39 pp.** (version 2: 29 pp.).
  Code: `code/pieces_check.py` (md5 ca7f5bac…), `code/dyadic_pieces.py` (37a72082…) with `code/dyadic_pieces.txt` (2947dfde…),
  `code/theta_check.py` (54526484…) with `code/theta_check.txt` (de20899a…); `example_o.*` and `lemma_q.*` unchanged.
- Build: in /tmp, three pdflatex passes: no LaTeX warnings, no undefined references or citations, **no overfull or underfull boxes**
  (none > 5pt; five found in the first build were removed by rewording). PDF Author "Curated by Paata Ivanisvili", Creator and Producer
  empty (pdfinfo). Author line and the acknowledgment line unchanged; no company names, e-mail addresses or affiliations elsewhere.
- Answer (scope of the third-round verdict): **N223 stays PARTIAL (slightly stronger)**; Conjecture C and (Q*₂) remain open. New: the
  paper's missing lemma ML-B (Problem 10.6) has a **negative answer**; ML-B restricted to ‖R‖ ≤ A ln²N with R-dependent frames is open
  and would still suffice (Problem 13.2); (Q*₂) holds uniformly for unions of m convex sets and for rectilinear sets.
- Changes (details in `REVISIONS.md`, "Version 3"): new §11 "The missing lemma fails; two uniform classes" (Lemmas 11.1, 11.2, 11.5 = the
  constructor's Lemmas 1.1–1.3 in the blind's formulation, Definition 11.3 and Lemma 11.4 from the blind, Theorems 11.6, 11.9, 11.15, 11.17 = the constructor's Theorems 1, 2, 3, 4,
  thin frame = Remark 11.19); abstract; §1.3 (new paragraph); §1.4; §1.5 (novelty exactly as in the audit, Ash–De Carli next to it);
  new §1.6 Verification (three rounds; third round = hostile audit + blind reconstruction); Organization; §10 introduction; §10.4 (S1 replacement text,
  Problem 10.6 retitled "answered negatively"); new §12.3 Dyadic pieces (Table 2); new Problem 13.2 (restricted ML-B); bibliography
  [AD09], [Ho63], [Le01], [St22], [Ta95] (DOIs checked on Crossref). Old §§11–12 are now §§12–13.
- Constants used (stated in the paper): the **blind reconstruction's**, re-verified by the writer: Theorem 11.15 with
  N₀ = (500m√C)^{4·3^{m+1}} and C₀²/(1728·9^m); Theorem 11.17 with 0.00243 (n_N − s_m)₊², s_m = (m−1)(27 + log₂(m−1)) (the blind's
  C(m) = 3 + s_m; renamed because b_n is taken), 0.00126 ln²N for N ≥ 2^{2(s_m+3)}; Theorem 11.6 with A = ⌈log₂(112Λ/c₀²)⌉ and
  |P| ≤ (2A − 1 + 8K(1 + 4/c₀)) n_N; Theorem 11.9 with the constructor's constants as recomputed by the hostile audit (22.4, 104, 26.2, 2746,
  probability 0.4). Checks: δ < 5.86·10⁻⁵, √δ < 0.00766, (0.0174 − 0.00766)/4 > 0.00243, 0.00243/(4 ln²2) > 0.00126; 4.08(2√2)^{1/2} < 6.87,
  64·6.87 < 440, exponent 3^{k−1}β/2, 192·9 = 1728; √(1504/3) < 22.4; 4𝒩 ≤ N⁶ for N ≥ 2¹².

### Items of version 3 (numbering as in the compiled paper)
"Both" = proved in the hostile audit B2 (verdict given) and in the blind reconstruction B2 (R1–R4); "hostile-only", "blind-only" as
named; "new" = written by the paper writer, not literally in either (needs the paper audits' check).

| Item | Statement | Round-3 status |
|---|---|---|
| Lemma 11.1 | L² control; Π ≤ 16/3 | both (constructor Lemma 1.1, VALID; used in blind R1) |
| Lemma 11.2 | frozen column: product formula + δ^{1/2}; windowed interval ≤ 1/(2(‖s‖ − 1/(8L₂))), ∫ ≤ 2^{−b}/d | both (constructor Lemma 1.2, VALID, M4; blind Lemmas 1.3, 1.4) |
| Def. 11.3 | Λ-doubly Lipschitz (blind's form, no "+2") | both (blind §1.2; constructor's form with +2 audited) |
| Lemma 11.4(a) | diamond, Q_N ⊂ R ⊂ [−(N−1)/2, 3(N−1)/2]², 1-doubly Lipschitz | both (blind Lemma 1.2; constructor Theorem 1) |
| Lemma 11.4(b) | polygons without horizontal/vertical edges are (Λ_P + 1)-doubly Lipschitz | **new** (claim in constructor Theorem 1 and in the audit's S1; constant and proof by the writer) |
| Lemma 11.5 | pinning: (a) θ₁ + S_a near 0, (b) d ≤ 2^{1−b}/c₀, (c) E ⊃ I × J | both (blind Lemma 1.5; constructor Lemma 1.3 "axis lemma", VALID) |
| Thm 11.6 | doubly Lipschitz: |P| ≤ (2A − 1 + 8K(1 + 4/c₀)) n_N, any subset of pairs, overlap a.e. | both (Theorem 1, VALID WITH FIXES M1, M2: arbitrary subsets; a.e. reading; blind Theorem 1.6) |
| Cor. 11.7 | ML-B fails (diamond) for every C ≥ 3/2; ‖R^◇_N‖ ≥ a₂ ln²((N−1)/(64√2)) | both (C = 2 in the constructor; C ≥ 3/2 and the Yudin bound: **new**, one line each) |
| Rem. 11.8 | (a) literal N ≤ 7; (b) octagons, 1 < C < 3/2; (c) C = 1, c = 0.0089 | **blind-only** (blind §1.1, Remarks 1.8, 1.9); labelled "outside the audited results", with proofs |
| Thm 11.9 | random halos: pieces ≤ A_φ max L/N + 26.2(ln N/(L₁L₂))^{1/2}, ‖R‖ ≥ σ_φN/4, probability ≥ 0.4 | **hostile-only** (Theorem 2, VALID WITH FIXES M3); Bernstein step with the integer shift n₀ = ⌊N/2⌋: **new** wording |
| Cor. 11.10 | halo count K + 2n_N(log₂(2A_φ/c) + 1) + ½log₂²(2746 ln N/c²); 4K a.e. | **hostile-only** (M3); one-sided-neighbourhood argument for 4K: **new** wording |
| Rem. 11.11 | halos are not counterexamples to (Q*₂); frames (sketch, not used) | hostile-only (B2-4 "sketch, as tagged"; S1 point 1) |
| (11.2), Cor. 11.12 | frame inequality; fixed finite frame sets fail for an irrationally rotated square | **hostile-only** (S1 points 2 and "What is true"); side-2 square and proof via Lemma 11.4(b): **new** |
| Lemma 11.13 | thin convex sets lie on 4(ρ′D)^{1/2} + 1 lines (Steinhagen + Minkowski) | both (constructor Lemma 4.1, M5, M6; blind Lemma 2.1) |
| Lemma 11.14 | Yudin's step with superset fibres | both (hostile §5 "Lemma 4.2 against lem:yudin-step"; blind Lemma 2.2); stated as a modification of Lemma 4.2: new wording |
| Thm 11.15 | unions of m convex sets, C₀²/(1728·9^m), N ≥ (500m√C)^{4·3^{m+1}} | both (Theorem 3 with 1344, VALID WITH FIXES M5–M7; blind Theorem 2.3 with 500) |
| Def. 11.16, Thm 11.17 | rectilinear, 0.00243(n_N − s_m)₊², no upper containment | both (Theorem 4 with 0.00218, VALID WITH FIXES M8, M9; blind Theorem 3.2 with 0.00243); M8 is moot: the blind's corner is literally S(v, (1,1)) |
| Cor. 11.18 | ML-B holds for rectilinear sets, N ≥ 2^{2(s_m+3)}, c = 0.0097, K = 4, θ = 0 | both for the claim (M9: only N ≥ N₀(m)); constant 0.0097 and 0.52 ln²N: **new** |
| Rem. 11.19 | thin frame on one side, C₀² ln(N+1) ln((N+w+1)/(w+1)) | both (B2-9, VALID; blind Theorem 4.1, no upper containment) |
| Rem. 11.20 | credits: fixed configurations classical (Tr93 Thm 1 / Podkorytov; NP95; thm:fat + cor:protrusions(ii)); uniformity; ML-B answer new | hostile-only (M7, §6) |
| §10.4 | ML-B refuted as stated; restricted form open and sufficient | hostile-only (S1 replacement text, adapted; no claim that one-matched-witness statements cannot prove (Q*₂)) |
| Prob. 13.2 | restricted ML-B (‖R‖ ≤ A ln²N, R-dependent frames) | hostile-only (S1); formulation **new** |
| §12.3, Table 2 | dyadic pieces, θ = 0 and axis-avoiding maxima | hostile-confirmed values (`code_hostile_B2/`), recomputed: identical (n = 10 vs 20 differ ≤ 0.0009) |
| §1.5 | novelty of §11; Ash–De Carli unsupported | hostile-only (§6) |
| §1.6 | Verification (rounds 1–3) | **new** (from `AUDIT.md` and this file) |

### Flagged items (version 3)
1. Numbering: the task calls the thin frame "B2-8"; in `constructor_B2.md` and `audit_hostile_B2.md` B2-8 is the robust version of
   Theorem 4 and B2-9 the thin frame. The paper includes the thin frame (Remark 11.19) and omits the robust version, so fix M10 does
   not apply.
2. Hostile-only results in the paper: Theorem 11.9 and Corollary 11.10 (halos), Corollary 11.12 (fixed frames; the rotated-square
   example is from S1, the proof is the writer's), Problem 13.2 and the §10.4 text.
3. Blind-only: Remark 11.8 (a)–(c), outside the theorems, labelled, with proofs; nothing depends on it.
4. New in the paper (please check): Lemma 11.4(b) with Λ_P + 1; Corollary 11.7 for C ≥ 3/2 and its Yudin bound; the 4K a.e. count in
   Corollary 11.10; the shifted Bernstein step (frequencies < 3N/2, grid M = ⌈6πN⌉); Corollary 11.18's c = 0.0097; §1.6.
5. Not re-read against the sources (statements as quoted by the audits): Ledoux, Corollary 4.10 (Talagrand's inequality in the form
   4e^{−r²/4} for convex 1-Lipschitz functions of [0,1]-valued independent variables); Steinhagen's planar inequality w ≤ 3r;
   Ash–De Carli §1.3 (wording from `audit_hostile.md` l. 406 and `audit_hostile_B2.md` l. 241). Bibliographic data and DOIs of all five
   new items checked on Crossref.
6. `theta_check.py` searches only 15 spatial centres near the constructor's maximizing centres (stated in the paper and the script).
7. Not reported: the checkerboard values, diamond N = 128 at (4,6), (5,6), the constructor's periodized-window values and halo numerics
   (N1–N5).
8. N₀(φ) in Theorem 11.9 is not explicit (as in the source). The title is unchanged.

## Version 2 record (FINAL 2026-12-07 10:47 PT; kept as history, numbering of version 2)

- Target: lattice-lebesgue (problem N223; catalogue entry ATT-nazarov-lebesgue-constants-ball-lower-bound). The conjecture of Nazarov,
  recorded by E. Liflyand, *Lebesgue constants of multiple Fourier series*, Online J. Anal. Comb. 1 (2006), Art. 5 (doi:10.61091/ojac-105),
  §4 "Generalizations of the Bochner–Riesz means", item 4.2, p. 38: L_N(W) ≥ c(W) lnⁿ N for every bounded W ⊂ ℝⁿ containing a ball.
  The paper quotes item 4.2 verbatim (checked against the rendered page of the journal PDF, kept in /tmp only) and uses the literal
  reading of `targets/lattice-lebesgue/NOTE.md` §2: no regularity of W, integer N, c may depend on W. `NOTE.md` gives p. 37; in the
  journal PDF item 4.2 is at the top of p. 38 (§4 starts on p. 37, which ends before item 4.2), so the paper cites p. 38.
- Answer, with the scope of `targets/lattice-lebesgue/AUDIT.md` (coordinator's conclusions of 06:51 PT and, for constructor B, 09:17 PT):
  **VERIFIED partial; the conjecture remains open** in every dimension n ≥ 2.
  - In each dimension the conjecture is equivalent to the lattice statement (Q*_n). If (Q*_n) fails, W = [0,1)ⁿ ∪ Z with Z ⊂ ℚⁿ countable
    is a counterexample. The conjecture in dimension n implies it in dimension n − 1.
  - n = 2: L_λ(W) ≥ (C₀²/(48γ)) ln² λ, uniformly over translates, under condition (H), a fat extreme point in one lattice direction. This
    covers sets star-shaped with respect to a disc, Lipschitz domains (Ω ⊂ W ⊂ Ω̄), polygons (known) and polynomial cusps (in their own
    direction only).
  - n ≥ 2: convexity in a slab next to an extreme point gives c lnⁿ λ (partly known: Yudin's method). Protrusions whose lattice points
    lie on at most N^{1−ε} hyperplanes are removable.
  - n = 2, localization (constructor B, verified): one clean corner of an admissible cone, or one convex cap of the lattice set, anywhere,
    gives (C₀²/16) ln² r − O(ln r) with explicit constants, uniformly over real dilations and translations. Consequences: the conjecture
    for tame planar sets (curved case known by Liflyand–Ramm–Zaslavsky, polygons known) and for **Example O (W_O satisfies the conjecture**,
    in substance Travaglini's remark on partially polygonal sets).
  - n = 2, multiscale (constructor B, verified): dyadic multiscale localization; clean right angles survive protrusions that are sparse,
    lie on few lines, or form thin wedges or cusps at many scales; the structure of a counterexample to (Q*_2); quasi-periodic protrusions
    with a concave profile are removed by a coset (proved for frequencies (θ, θ²), θ cubic; conditional on Schmidt's theorem otherwise).
  - **Open:** (Q*_2), that is, the planar conjecture. The open case is now that of protrusions of positive weighted density near every
    corner of Q_N at almost all dyadic scales that are not of the quasi-periodic form of Proposition 10.3 (concave profile, frequency
    satisfying (BA)); these include quasi-periodic protrusions with a non-concave profile. The missing lemma ML-B (Problem 10.6), which would imply (Q*_2),
    is open. W_O is no longer an open case; the heuristic that the fibre and coset methods give only ln N · ln ln N on W_O is kept as a
    remark about those methods (Heuristic 8.4).
  - The abstract, §1.4, §8, §10 and Problem 12.1 all say this.
- Paper: `main.tex` / `main.pdf`, **29 pp.**, titled "Lower bounds for Lebesgue constants of dilates of non-convex sets: a lattice
  reformulation, fat extremes, and localization in the plane".
  - Author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`), no affiliation or e-mail. PDF Author is "Curated by Paata
    Ivanisvili", with Creator and Producer empty.
  - Built in /tmp with three pdflatex passes: no warnings, no undefined references, no over- or underfull boxes. No auxiliary files are in
    the paper directory.
  - The only mention of companies or software agents is the required last line before the bibliography (unnumbered Acknowledgments).
  - Sections: 1 Introduction (verbatim quote, Conjecture 1.1, known results, all statements, what remains open, credits and novelty);
    2 Preliminaries; 3 The lattice reformulation; 4 Yudin's decomposition (and Theorem 1.7); 5 A fat extreme point in the plane;
    6 Protrusions on few hyperplanes; 7 Localization at a corner or a convex cap; 8 Example O: a set that defeats the fibre and coset
    methods; 9 Multiscale localization and a perturbation theorem; 10 The open case; 11 Numerical experiments; 12 Open problems.
- Written from `targets/lattice-lebesgue/`: version 1 from `NOTE.md`, `constructor_A.md`, `audit_hostile.md`, `AUDIT.md`,
  `blind_reconstruction_A.md`, `blind_reconstruction_B.md`; version 2 in addition from `constructor_B.md` (v3), `audit_hostile_B.md`,
  `blind_reconstruction_C.md`, `blind_reconstruction_D.md` and the coordinator's conclusion on constructor B in `AUDIT.md`. The
  constructors' direction π is called ξ in the paper, constructor B's γ, γ′ are ω, ω′, and its ε (complementary type) is ι.
  - Version-1 fixes applied. F1: explicit λ₀ in Theorem 1.5. F2: open segments allowed in (H), counted by Lemma 2.7(b). F3: in Corollary
    1.6(b) the sector at the boundary point comes from the Lipschitz chart (Definition 5.3), constants recorded. F4: the class of polygons
    is stated, and NP's larger class is noted. F5 together with blind B's fix C4.1: (H) in every direction only for (a)–(c), in the
    direction ξ for (d), with the example of Remark 5.4(c). F6: hyperplanes without lattice points are discarded (proof of Lemma 6.1).
    F7 (i)–(iii): Lemma 8.1(b); "at least of order ln² N" for each cusp (§8.4); "equivalent to (Q*_2)" (Remark 10.7). L1: Lemma 2.8 is
    stated and used for finite index only. L2: the uniform form of Yudin's theorem is attributed to DEKL (1.10) and presented as known.
    L3: the exponent-one bound is presented as standard (Corollary 2.6). L4: Remark 5.4(b). Blind A: ε ≤ 1 in Corollary 1.9(iii); the
    added subsets of lines are bounded.
  - Version-2 fixes applied (hostile B, blind C): C3(a) a smaller s₀ so that the cap section has positive length (Corollary 7.8(a));
    C3(c) regular embedded C² arcs (Corollary 7.8(c)); C4(i) with r ≤ N (Corollary 7.9(i), with the counterexample R = Q_N in Remark
    7.10(d)); Proposition D item 2 without "for L₁ = 8 and every L₂" and "at every scale" (Proposition 10.1(2)); B3's cusp remark reworded
    (after Corollary 9.8); novelty wording as in hostile B; constructor B's false sentence "≤ 1.5 for a, b ≤ 4" not used.
  - Literature tags, version 1, as in `AUDIT.md`: Proposition 4.1 and Corollary 4.3 KNOWN (Yudin 1979; uniform form DEKL 2017, (1.10));
    Corollary 1.6(c) KNOWN (NP 1995, §0 item 1; Travaglini 1993, Theorem 1, attributed there to Podkorytov; Belinsky's bound for polyhedra
    as recorded in [Li06, (6.1)]); Theorem 1.7 partly known (Yudin's method; localisation at a vertex in Travaglini 1993; statement not
    found); Lemma 2.8 standard. "New as far as we can tell": Theorem 1.2, Corollary 1.3, Theorem 1.5, Corollary 1.6(a), (b), (d), Theorem
    1.8, Corollary 1.9 (with the caveat that for many sets in Corollary 1.6(a), (b) the order ln² N also follows from Travaglini's remark
    or from LRZ, for integer N and without translations).
  - Literature tags, version 2, as in `audit_hostile_B.md`: Lemma 7.1 standard (Liflyand's Lemma 4.2, LRZ; Travaglini's cut-off at a
    vertex, p. 107); Theorem 7.4 partly known (Travaglini's sketch, p. 107); Corollary 8.2 in substance Travaglini's remark on partially
    polygonal sets (p. 110, no written proof, integer N about the origin); the curved case of Corollary 7.8 KNOWN in the stronger form
    ≳ N^{1/2} (LRZ; [Li06, Theorems 1.3, 4.2]); polygons KNOWN; Corollary 7.9(ii) KNOWN (Kolomoitsev–Lomako, Trans. AMS 370 (2018),
    Theorem 4.2); Theorem 9.1 a routine extension of Lemma 7.1; Proposition 10.2 standard. "New as far as we can tell": Theorem 7.6,
    Theorems 9.2 and 9.4, Lemma 9.3, Corollaries 9.6–9.9, Propositions 10.1 and 10.3.
- Literature correction (no result affected): `NOTE.md` (line 47) and `audit_hostile.md` (lines 411–413) quote Belinsky's bound from
  [Li06, §6.1, (6.1)] as C₁ ln N ≤ L_N(E) ≤ C₂ lnⁿ N. On the rendered page 57 of the journal PDF, (6.1) reads C₁ lnⁿ N ≤ L_N(E) ≤ C₂ lnⁿ N
  "for each polyhedron E" (the text extraction misplaces the exponent n). The paper states the latter (§1.2) and lists it as a third
  source for Corollary 1.6(c).
- Bibliographic flag: `AUDIT.md` and `audit_hostile_B.md` date Liflyand–Ramm–Zaslavsky 1996. Crossref (doi:10.1007/s00041-001-4033-4)
  gives J. Fourier Anal. Appl. 2 (1995), no. 3, 287–301, published June 1995; the paper uses 1995 ([LRZ95]).
- Not cited: Ash–De Carli (2009). According to `audit_hostile_B.md` they assert the p = 1 lower bound for every bounded set without proof;
  treated as unsupported, as there.
- Not reported: constructor A's greedy and annealing searches (`constructor_A.md` §8, `code_A/`) and all of constructor B's numerics
  (`constructor_B.md` §8, `code_B/`: halos, sampled zero-frequency terms, the false sentence "≤ 1.5 for a, b ≤ 4"). The paper reports only
  numbers recomputed by its own scripts: `code/example_o.py` (Table 1, single-point additions) and `code/lemma_q.py` (quadrant model;
  it reproduces constructor B's "[numerical] true value ≈ 0.049" for T_{a,b}).

## Contents and status of the results (version 2)
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md`: for version 1 the hostile audit and blind reconstructions A, B; for
version 2 hostile audit B and blind reconstructions C (localization, C1–C6) and D (multiscale, D1–D7). "BEYOND" refers to the two lists
below: v1-k is item k of the version-1 list (already checked by the paper audits), v2-k is item k of the version-2 list (needs a blind check).

| Item | Statement | Status |
|---|---|---|
| §1.1, Conj. 1.1 | Verbatim quote [Li06, §4, item 4.2, p. 38]; literal reading (W bounded and contains a ball, nothing else; integer N) | from the source; reading of `NOTE.md` §2 |
| §1.2 | Known results: MPS and Konyagin; Yudin; DEKL; Belinsky; Travaglini (Theorem 1 and the partially polygonal remark, p. 110); NP; Liflyand Thms 1.1, 1.3, 6.1; LRZ; Kolomoitsev–Lomako Thm 4.2; Petridis; Hanson | literature (see References) |
| Thm 1.2, Cor. 1.3 | (Q*_n) ⟺ Conjecture 1.1 ⟺ its form (a′); W = [0,1)ⁿ ∪ Z if (Q*_n) fails; dimension descent | verified (Theorem 1, Corollary 1.1); explicit constants v1-1, v1-2 |
| Def. 1.4, Thm 1.5, Cor. 1.6 | Condition (H); (C₀²/(48γ)) ln² λ; star-shaped, Lipschitz, polygons (known), cusps | verified (Theorem 4, Corollary 4.1 with fixes); constants v1-7 |
| Thm 1.7 | Convexity in a slab next to an extreme point | verified (Theorem 4′); partly known; explicit form v1-6 |
| Thm 1.8, Cor. 1.9 | Protrusions on few hyperplanes | verified (Theorem 5, Corollary 5.1); v1-9 |
| Thm 1.10 | Localization, qualitative: (a) an admissible cone at any point (convex or complementary), (b) a convex boundary piece not in a line, ⇒ (C₀²/17) ln² λ uniformly | summary of Corollaries 7.7(i), 7.8(a); the formulation and its proof BEYOND (v2-7) |
| §1.3, two new paragraphs | Localization and multiscale localization; W_O bound displayed | summaries of §§7–9 |
| §1.4 | What remains open | as in `AUDIT.md` (09:17 PT); wording v2-19 |
| §1.5 | Methods, credits and novelty | per `AUDIT.md`, `audit_hostile.md`, `audit_hostile_B.md`; the caveat on Corollary 1.6(a), (b) v2-19 |
| Lemma 2.1, Thm 2.2, (2.1), Thm 2.3, Lemma 2.4, Rem. 2.5, Cor. 2.6, Lemma 2.7, Lemma 2.8 | Preliminaries, MPS, Hanson, fibres above a level, coset restriction | as in version 1 (cited; standard; Lemma 2.8 = Lemma 2, verified); v1-3, v1-4 |
| §3, Rem. 3.1 | Proof of Theorem 1.2; remarks | verified; v1-1, v1-2, v1-5 |
| Prop. 4.1, Lemma 4.2, Cor. 4.3 | Yudin's theorem, uniform form | verified; KNOWN; v1-6 |
| Lemma 5.2, Def. 5.3, Rem. 5.4 | Sector lemma; Lipschitz domains; remarks | v1-7, v1-8; the new sentence in Remark 5.4(b) (partially polygonal) v2-18 |
| Lemma 6.1, Rem. 6.2 | A free residue class; examples | verified; v1-9, v1-10 |
| Lemma 7.1 | Localization: ‖f μ̂(· − v)‖ ≤ ‖f‖ | = constructor B Lemma 1; verified (hostile B; blind C1); standard |
| Fejér windows, Lemma 7.2 | ‖w‖ = 1, w ≥ ¼ on the inner box; weighted fibres (MPS and Hanson for complex coefficients) | constructor B's (F2)–(F4); the written-out statement and proof v2-1 |
| Def. 7.3 | Cones, admissibility (⟺ C ∖ {0} in an open half-plane), clean corners of convex and complementary type | = constructor B §2; the justification of "⟺" v2-2 |
| Thm 7.4 | Clean corners: ‖R‖ ≥ (C₀²/16)[ln₊²(ℓ_Cω′r/(12κ)) − ln²(q + e + ℓ_C)] − ι for r ≥ 17κ/ω′ | = Theorem C; verified (hostile B; blind C2); partly known (Travaglini); ln₊ v2-2 |
| Cor. 7.5 | Right angles: (C₀²/16)[ln₊²(0.0318r) − 2.41] − ι for all r > 0 | constructor B's right-angle case (r ≥ 45), verified; "all r > 0" v2-3 |
| Thm 7.6 | Convex caps: (C₀²/16)[ln₊²(λ(H − 2)) − ln²(e + λ)] − ι | = Theorem C′; verified (hostile B; blind C3); new as far as we can tell; details v2-4 |
| Cor. 7.7 | Geometric form: (i) cones, (ii) caps, for all real N ≥ N₀ and all b | = Corollary C1; verified; ι = 0 for the convex type and the thresholds v2-5 |
| Cor. 7.8 | Tame planar sets (a) convex arc not in a line, (b) cone at a vertex of conv W̄, (c) cl(int W) with boundary a finite union of regular embedded C² arcs ⇒ (C₀²/17) ln² N | = Corollary C3 with hostile B's fixes; verified (hostile B; blind C5); curved case KNOWN (LRZ); proof details v2-6 |
| Cor. 7.9 | One corner of Q_N: (i) R ∖ Q_N avoids B(v, r), 0 < r ≤ N; (ii) R ⊂ ℤ²_{≥0} | = Corollary C4 with blind C's fix r ≤ N; verified (hostile B; blind C6 with fix); (ii) KNOWN (Kolomoitsev–Lomako) |
| Rem. 7.10 | Credits (Travaglini, LRZ, Kolomoitsev–Lomako); what is not covered by earlier results | literature per `audit_hostile_B.md`; the coverage list v2-21 |
| §8.1 | Why the fibre and coset methods stop | commentary (constructor A §7); last sentence summarizes Corollary 8.2 |
| Lemma 8.1, after it | W_O: properties of g; position of the tips; (H) fails in every direction; Theorem 1.7 does not apply | constructor A §7 with F7(i); v1-11, v1-12 |
| Cor. 8.2 | W_O: ‖ℤ² ∩ (NW_O + b)‖ ≥ (C₀²/16)[ln²(0.0041N) − 2.41] for real N ≥ 343 and all b | = Corollary C2; verified (hostile B; blind C4; paper audit 1, R5); in substance Travaglini's remark; proof via Cor. 7.5 and "positive only for N > 1151" v2-8 |
| Rem. 8.3 | Credit: the closure of W_O − (½, ½) is partially polygonal | literature (audit 1 R5); the check of Travaglini's definition v2-8 |
| §8.4, Heur. 8.4 | Fibre and coset methods give ln N · ln ln N on W_O (about those methods only); the triangle inequality does not help | heuristic, labelled; v1-13; the introductory sentence v2-22 |
| Thm 9.1 | General form (A₀), for windows μ̂_i(k − v_i) and f ∈ ℓ¹ | special case of Theorem A₀; verified (hostile B; blind D1) |
| Thm 9.2 | Dyadic multiscale localization, K = 4, optional frequency centres θ_{a,b} with overlap ≤ 4 | = Theorem A; verified (hostile B; blind D1); frequency centres v2-9 |
| Lemma 9.3 | Quadrant model: Re g_L = ½, \|Im g_L\| ≥ ½ cot(9π/(8L)) ≥ 0.1321L on S_L; T_{a,b} ≥ 0.1321² > τ₀ = 0.0174 | = Lemma Q; verified (hostile B; blind D2) |
| Thm 9.4 | Perturbation of a quadrant: ‖R‖ ≥ ¼ Σ[τ₀ − δ_{a,b}^{1/2}]₊; 0.00217 per pair with δ ≤ 7.5·10⁻⁵ | = Theorem B; verified (hostile B; blind D3); complements of quadrants v2-10 |
| Lemma 9.5 | Window sums 16/3, 28.04(1 + 3/T)L⁴T⁻³, 7.2, 14, 47 | = Lemma W; verified (hostile B; blind D4, D5) |
| Cor. 9.6 | Clean right angles without C₀: 0.00217 n(r)², (0.0045 − o(1)) ln² r | = Corollary B1; verified |
| Cor. 9.7 | Protrusions on m lines: 0.00217 n²; ε-form 0.004 ε² ln² r for m ≤ r^{1−ε}, ε ln r ≥ 460 | = Corollary B2; verified; ε-form v2-11 |
| Cor. 9.8 | Wedges and quadratic cusps at a corner | = Corollary B3; verified; explicit cusp range and the remark after it v2-12 |
| Cor. 9.9 | Sparse protrusions: δ ≤ 51.9ε₁; ε₁ ≤ 7·10⁻⁷ | = Corollary B4; verified |
| Rem. 9.10 | Credits | novelty per `audit_hostile_B.md` |
| Prop. 10.1 | Structure of a counterexample to (Q*_2), items (1)–(4) | = Proposition D with item 2 weakened (hostile B); verified; formulation and constants v2-13 |
| Prop. 10.2 | Fractional relaxation: ‖f_N‖ ≤ ‖θ̂‖₁ | = Fact F; verified (hostile B; blind D6); standard; consequences (i)–(iii) follow constructor B, v2-14 |
| Prop. 10.3 | Quasi-periodic dithering under (BA): ‖R_N‖ ≥ (C₀²/12) ln²(N^{2/3}/(1344Λ²)) | = Proposition E; verified (hostile B; blind D7); threshold N ≥ 48 and the example after the statement v2-15 |
| Lemma 10.4 | (BA) for α = (θ, θ²), θ real cubic | verified (hostile B; blind D7) |
| Rem. 10.5 | General α conditionally on (S) (Schmidt's theorem not re-checked): (C₀²/27 − O(δ)) ln² N | conditional, as in constructor B; the explicit formulas v2-16 |
| Problem 10.6 | Missing lemma ML-B; would imply (Q*_2) with c(C) = c²/K | open; the paragraph after it v2-17 |
| Rem. 10.7 | Where the fibre inequality loses; (Q*_2) with a block I × J | old Remark 7.3; v1-14 |
| Rem. 10.8 | One-sided supersets: C₀ⁿH_Nⁿ and π⁻ⁿH_Nⁿ | old Remark 7.4; v1-15; the Kolomoitsev–Lomako and Corollary 7.9(ii) sentences v2-20 |
| §11, Table 1 | L_N and fibre sums for the square, W_O and linear cusps, 16 ≤ N ≤ 384; single-point additions, N = 8, 12 | evidence only; `code/example_o.py`; v1-17 |
| §11, quadrant model | I(L) = ∫_{S_L}\|g_L\| for L = 2³, …, 2¹²; T_{a,b} ∈ [0.049, 0.051] | evidence only; `code/lemma_q.py`; v2-23 |
| Problems 12.1–12.5 | 12.1 positive-density protrusions not of the form of Proposition 10.3 (replaces the old problem on W_O); 12.2 (Q*_2); 12.3 closed sets; 12.4 weighted MPS; 12.5 n ≥ 3 | open; 12.1 v2-24; 12.4, 12.5 v1-16 |

## Statements beyond the verified list (version 1)
Statuses from the paper audits of version 1 (`AUDIT_paper_1.md`: items 1–9; `AUDIT_paper_2.md`: items 10–17); the fixes they required are
applied (`REVISIONS.md`, round 1). Locations are given in the version-2 numbering.
1. Theorem 1.2(i): the explicit threshold λ ≥ max{1, √n N₀(C)/r, n/r²} and the factor 2^{−n}, for all b ∈ ℝⁿ and real λ. — VALID.
2. Theorem 1.2(ii): the details of the construction (Z ⊂ ℚⁿ ∩ [−2C, 2C]ⁿ, Bertrand primes p_i with N/2 < p_i ≤ N, the exceptional set E_i with
   |E_i| ≤ (4C + 1)ⁿ, W Borel and containing B̄((½,…,½), ⅓)). — VALID.
3. Corollary 2.6: ‖A‖ ≥ C₀ ln(1 + |A|) for every finite A ⊂ ℤⁿ by Kronecker substitution, and ‖ℤⁿ ∩ (λW + b)‖ ≥ nC₀ ln⌊2λr/√n⌋. — VALID
   WITH FIXES ("if W is bounded", audit 1 R1; applied).
4. Remark 2.5: Lemma 2.4 also follows from the Hardy–Littlewood inequality, as in DEKL (2.62)–(2.67). — VALID.
5. Remark 3.1(a): an argument that sees W only up to null sets and proves the conjecture would prove ‖R‖ ≥ c lnⁿ N for all finite R ⊃ Q_N,
   with c independent of R. — VALID.
6. Lemma 4.2 in its general form (only the fibres below the centre of the ball are prescribed) and the explicit form of Theorem 1.7,
   ‖ℤⁿ ∩ (λW + b)‖ ≥ a_n lnⁿ(λρ₁/b_n) for λ ≥ b_n/ρ₁, with ρ₁ = r₁/‖U⁻¹‖, and (a_n/2) lnⁿ λ for λ ≥ max{1, (b_n/ρ₁)^{1/(1−2^{−1/n})}}. — VALID.
7. Lemma 5.2 (sector lemma) and the constants in Corollary 1.6: (a) κ = min{1, r/d}, s₀ = min{1, d/2} with d = ξ·x₀ − u₋;
   (b), (c) κ = min{1, α/|ξ|}, s₀ = min{1, ½|ξ|ρ sin(α/2)}; (d) min{κ, 1}, γ, min{s₀, 1}. — VALID.
8. Remark 5.4(b), second part (Lipschitz domains bounded by polygonal lines with infinitely many corners are covered by (b) and not by the
   polygon results or [Li06, Theorem 1.3]), and the example of Remark 5.4(c). — VALID. (Version 2 adds to (b) that such domains are partially
   polygonal in Travaglini's sense; see v2-18.)
9. Lemma 6.1 and Theorem 1.8 for every integer q > p, and Corollary 1.9 with q = p_N + 1 and its explicit bounds, including
   (a_n εⁿ/2) lnⁿ N and (C₀²/(48γ))(ε ln N − ln 2)² in (iii). — VALID (also for composite q).
10. Remark 6.2(a): the divisor example (p_N ≤ d(N) ≤ 2√N ≤ N^{2/3} for N ≥ 64, so ε = ⅓). — VALID.
11. Lemma 8.1 (version 1: Lemma 7.1): the bounds of (a), the statement of (b), and the explicit bound of (c) with C₁ = √2/(1 − 2/e). — VALID.
12. §8.2 (version 1: §7.2): Theorem 1.7 does not apply to W_O, for any direction ξ and any s₀ > 0 (midpoint argument at the nodes of g).
    — VALID.
13. §8.4 (version 1: §7.2): each cusp satisfies (H) with κ = 2e⁻², γ = 1, s₀ = ½, so ‖ℤ² ∩ NT_ν‖ ≥ (C₀²/48) ln² N for N ≥ 4e⁴ (also for
    T_ν ∖ [0,1]²). — VALID.
14. Remark 10.7 (version 1: Remark 7.3): the weight computation (if at least cN nonempty columns lie on each side of I, the N columns of I
    contribute at most 1/c times the largest of their norms). — VALID.
15. Remark 10.8 (version 1: Remark 7.4): Q_N ⊂ R ⊂ ℤⁿ_{≥0} implies ‖R‖ ≥ C₀ⁿ H_Nⁿ ≥ C₀ⁿ lnⁿ(N + 1), and ‖R‖ ≥ π⁻ⁿ Σ_{k∈R} Π_j (k_j + 1)⁻¹
    ≥ π⁻ⁿ H_Nⁿ by the Hardy–Littlewood inequality (DEKL (2.62)) applied in each variable. — VALID.
16. Problems 12.4 and 12.5 (version 1: Problems 9.4 and 9.5; new questions; the sentence that a rough count suggests Problem 12.4 would not
    suffice for W_O is labelled as such). — VALID (as questions).
17. §11 (version 1: §8): the method (grid sizes, the Gauss–Legendre check ‖Q₈‖ = 3.3576 against the grid values 3.3550 (M = 256) and 3.3575
    (M = 1024), exact integer arithmetic for the linear cusps), the reading of Table 1, and the single-point additions (smallest increase
    0.245 for N = 8 and 0.248 for N = 12 after round 1). — Reproduced by audit 2; the two digit problems it found (Table 1 rows N = 256, 384;
    the single-point minima) are fixed (round 1), and the script prints all checks (round 2, part 1).

## Statements beyond the verified list (version 2; each needs a blind check by the version-2 paper audits)
Everything below is not literally in `constructor_B.md` as verified (with the fixes of `AUDIT.md`), or is the paper's own addition.
1. Lemma 7.2 and the Fejér-window paragraph, written out: ‖w‖ = 1, 0 ≤ w ≤ 1, w ≥ ¼ on |k_i − v_i| ≤ M/2; the weighted fibre inequality
   ‖f‖ ≥ C₀ Σ_i ‖f_{m₀+i}‖/(i + 1) for complex f, and ‖f_m‖ ≥ C₀θ ln(1 + N_m) when the N_m nonzero values have modulus ≥ θ.
2. Definition 7.3 and Theorem 7.4: the justification that C is admissible if and only if C ∖ {0} lies in an open half-plane; ln₊ in place
   of ln in Theorem 7.4 (constructor B's ln² needs its argument ≥ 1, which may fail when ℓ_C < 12/17; the proof now treats I < i₁
   separately); the step-by-step constants (M = ⌊r′/√2⌋ ≥ 12; I = ⌊ω′(M − 1)/2⌋ − 1 ≥ ω′r′/6 since ω′r′(1/(2√2) − 1/6) > 3).
3. Corollary 7.5 for every r > 0 (constructor B: r ≥ 45): for r < 44.51 the right side is negative, since ln₊²(0.0318·44.51) < 0.13 < 2.41;
   1/(12φ²) > 0.0318, ln²(2 + e) < 2.41, 17φ² < 44.51.
4. Theorem 7.6: ln₊ in place of ln; the window M = ⌈2ρ⌉ + 2 with supp w ⊂ B(p, 3ρ + 4) (√2(2ρ + 5/2) < 3ρ + 4); the line {x₁ = m} meets int K
   for 0 < h < H; σ concave (Brunn) with σ(0) ≥ 0, so σ(h) ≥ λh; the complementary type.
5. Corollary 7.7: ι = 0 for the convex type in (i) and (ii) (constructor B writes −1 in both); ln₊; in (ii) ρ = Nε/(4κ) ≥ 4, 3ρ + 4 ≤ 4ρ,
   B(p, Nε/κ) ⊂ U(B(Nx₁ + b, Nε)).
6. Corollary 7.8, details of the proof: (a) half-planes and strips excluded; the set J of outer normals along Γ′ is connected; the boundary
   near Γ′ has finite length, so some primitive ξ has a face of length < ε/(8|ξ|²); a second row τ with |τ| ≤ |ξ|, so κ‖U‖ ≤ 2|ξ|²; the
   choice s₀ = min{s₁, ½(ξ·y − ξ·x₁)} (hostile B's fix); (b) admissibility by Carathéodory's theorem (constructor B uses the arc of
   directions); (c) Case 1 (nonzero curvature at an interior point of an arc: a local convex set K with B₀ ∖ ∂W split into two connected
   pieces) and Case 2 (all arcs segments: a vertex of conv W, with sectors split into convex ones).
7. Theorem 1.10 (formulation) and its proof from Corollaries 7.7(i) and 7.8(a), with the constant C₀²/17; the examples listed after it.
8. Corollary 8.2 proved via Corollary 7.5 (valid for all r), with radius 0.13N and 0.0318·0.13 > 0.0041; the remark that its right side is
   positive only for N > 1151; Remark 8.3: the closure of W_O − (½, ½) is compact, the closure of its interior, contains 0 in its interior,
   has a boundary of finite length (hence of finite upper Minkowski measure) and agrees with an angle on a disc.
9. Theorem 9.2 with frequency centres: the bound holds whenever the sets θ_{a,b} + S′_a × S′_b cover each point at most four times (via
   Theorem 9.1 with D = θ + D_{a,b}, E = θ + S′_a × S′_b).
10. Theorem 9.4 with S_{a,b} equal to a quadrant or to its complement (T_{a,b}(ℤ² ∖ S) = T_{a,b}(S), since the windowed plane vanishes on
    D_{a,b}).
11. Corollary 9.7, ε-form: if 0 < ε ≤ 1, m ≤ r^{1−ε} and ε ln r ≥ 460, then ‖R‖ ≥ 0.004 ε² ln² r (n ≥ ε log₂ r − 26.4 ≥ 0.96 ε log₂ r;
    0.00217·0.96²/ln² 2 > 0.004).
12. Corollary 9.8: the explicit ranges (wedge: L₂ ≥ max{2.2·10⁵, 1.2·10⁶ϑL₁}, L_i ≤ 3·10⁻³r; cusp: 8 ≤ L₁ ≤ L₂, 2.2·10⁵ ≤ L₂ ≤
    min{2.6·10⁻⁷N, 3·10⁻³r}) and the counts (½ − o(1)) log₂² r, resp. log₂² N for r ≍ N; the remark after it (two wedges: only O(log r)
    pairs satisfy both conditions; if R △ S is near v exactly two thin sectors around the edges, Theorem 7.4 applies to a cone of three
    sectors).
13. Proposition 10.1, formulation and constants: (1) radius at least N^ε, caps with λ ∈ [λ₀⁻¹, λ₀] only for H < N^ε, and R_N ∖ Q_N meets
    B(v, N^ε) (via Corollary 7.9(i) with r = min{N^ε, N}); (2) fewer than ε ln² N pairs with δ_{a,b}(R_N ∖ Q_N, v) < 3.6·10⁻⁵, using
    δ(S ∖ Q_N) < 2.31·10⁻⁵ and 3.6 + 2.31 = 5.91 < 7.5 (·10⁻⁵); (4) via Corollary 1.9(i) at the single scale N with r = ⅓, giving
    a₂ ln²(N^ε/384); constructor B's "no fat extreme" is only remarked, not formalized.
14. Proposition 10.2: the three consequences as worded in the paper ((i) integrality; Theorem 9.4 cannot reach positive density without a new
    ingredient; (ii) protrusions of positive density can erase a corner; (iii) pointer to Remark 10.7).
15. Proposition 10.3: the threshold N ≥ 48 for the disc radius N^{2/3}/(21Λ²) (constructor B: N ≥ 50; (96√2)^{1/3} < 5.14); the Haar-measure
    argument in Step 4; the example after the statement (φ = 1 − 2 dist(x, [0, N − 1]²)/N: density decreasing linearly from 1 to 0; near every
    corner most lattice points outside Q_N at distance o(N) belong to R_N, so Theorem 9.4 does not apply at small scales); the sentence after
    Remark 10.5 restricted to frequencies satisfying (BA).
16. Remark 10.5: the explicit conditional formulas (Λ_T ≤ C′_δ T^δ, T = (C′_δ³·96√2N)^{1/(3−3δ)}, disc radius of order N^{1−(1+δ)/(3−3δ)}),
    and the statement that (S) should follow from Schmidt's theorem when q₁q₂ ≠ 0 and from Roth's theorem when q₁q₂ = 0 (not checked;
    marked conditional).
17. §10.4 and the paragraph after Problem 10.6: the description of the open case; "random protrusions of positive density are not
    plausible candidates, since heuristically their norm is of order N" (heuristic); ML-B with θ = 0 and K = 4 holds whenever Theorem 9.4
    applies at c′ ln² N pairs; by Proposition 10.2(ii), frequency centres or centres away from the corners are needed in general.
18. Remark 5.4(b), new sentence: such domains and their closures have isolated corners, so they are partially polygonal and their bound is
    known in substance [Tr, p. 110]; for Ω ⊂ W ⊂ Ω̄ with an arbitrary part of the boundary, lattice points on the edges can spoil a
    localization by a smooth cut-off, and clean corners (Corollary 7.7(i)) handle this case (audit 1, R5(e)).
19. §1.4 and §1.5 wording: the summary of the open case, and the caveat that for many sets in Corollary 1.6(a), (b) the order ln² N also
    follows from Travaglini's remark or from LRZ, for integer N and without translations.
20. Remark 10.8, new sentences: for n = 2, Corollary 7.9(ii) gives the same order by localization; Kolomoitsev–Lomako [KL18, Theorem 4.2]
    prove L(P) ≳ Π_j ln(n_j + 1) for bounded convex polyhedra P with [0, n₁] × ⋯ × [0, n_d] ⊂ P ⊂ [0, ∞)^d by the polydisc Hardy inequality,
    and their proof does not use the convexity of P (hence "Corollary 7.9(ii) is known: it follows from the proof of [KL18, Theorem 4.2]" in
    §1.5 and Remark 7.10(d); the same hypothesis is stated in §1.2).
21. Remark 7.10: (a) the attribution of Lemma 7.1 ([Li06, Lemma 4.2], LRZ, Travaglini p. 107) and what Theorem 7.4 adds; (b) the aspect-ratio
    comment on Theorem 7.6; (c) the coverage statement: LRZ covers Case 1 of Corollary 7.8(c) and every set in (c) with a cusp; not covered by
    earlier results are hull vertices at which W is a union of several sectors, convex arcs that are not straight but contain no piece of
    non-vanishing curvature (for example convex C¹ arcs with zero curvature almost everywhere, in non-convex W), and uniformity over real N
    and translations; (d) the counterexample R = Q_N for r > N in Corollary 7.9(i).
22. §8.4, introductory sentences: Corollary 8.2 uses a corner of the square, which is not an extreme point of W_O in any direction; the
    count of Heuristic 8.4 concerns only the methods of Sections 4–6 and is not a statement about L_N(W_O). §8.1, last sentence.
23. §11, the quadrant model (evidence only): I(L) = ∫_{S_L}|g_L| decreases from 0.2250 (L = 8) to 0.2219 (L ≥ 512), min_{S_L} Im g_L / L increases
    from 0.151 to 0.160, and T_{a,b} = I(2^a) I(2^b) lies between 0.049 and 0.051 for 3 ≤ a, b ≤ 12 (bound used: τ₀ = 0.0174); checked for
    L = 8, 16 against partial sums of the series.
24. Problem 12.1 (new question, replacing the old Problem 9.1 on W_O) and its test cases (Proposition 10.3 with a non-concave profile, or with
    a frequency without (BA)).

## References
Sixteen items.
- Checked against sources kept in /tmp (not in the repository):
  - [Li06]: journal PDF; the quotation of §4, item 4.2, p. 38; (1.1); Theorems 1.1, 1.3, 4.2, 6.1 and Lemma 4.2; §6.1 and (6.1) (Belinsky's
    two-sided lnⁿ N bound for each polyhedron, "nothing new was added", checked on the rendered page 57); §6.4 (Skopina's asymptotics).
  - [DEKL17]: arXiv:1608.03451 text; (1.10) (uniform Yudin bound, attributed there to Yudin) and Proposition 2.16 with (2.62)–(2.67).
  - [Ha21]: arXiv:2003.01561 text; Theorem 1.1 (the MPS inequality), Theorem 1.2 (fibre inequality with the same constant), Lemma 3.4.
  - [JS23]: arXiv:2311.17714 text; Theorem B (MPS) and "C_MPS = 1/30 would do".
  - [KL18]: arXiv:1801.00608 text; Theorem 4.2 (stated for bounded convex polyhedra P with [0, n₁] × ⋯ × [0, n_d] ⊂ P ⊂ ℝ^d₊; proved with
    a multidimensional Hardy inequality, without using convexity).
  - [Tr93]: text copy kept by paper audit 1; page numbers from its running heads. p. 107: after the smooth cut-off at a vertex, "Now
    Yudin's proof works for the polynomial ψ_N ∗ D_N with minor changes". p. 110: the definition of partially polygonal sets (closure of an
    open set, origin strictly in the interior, boundary of finite upper Minkowski measure, agreement with an angle W̃ with vertex a on a disc
    B(a, ε)), reproduced in §1.2, and "The Lebesgue constants of D_N range from log²(N) to N^{1/2} (see the proof of Theorem 1 and [18])",
    where [18] is Yudin, Mat. Zametki 17 (1975); the paper mentions only the reference to the proof of Theorem 1.
- [NP95]: checked against its TeX source in `data/pdf/arch_kkr.tex`: §0, item 1) and the class of polygons.
- Bibliographic data checked on Crossref (DOIs resolve; title, journal, volume, issue, pages and year match): [Li06], [MPS81], [Ko81], [Yu79],
  [Tr93], [Pe13], [DEKL17], [Ha21], [JS23] (journal version), [KL18], [LRZ95] (year 1995 on Crossref; see the flag above), [Sch70]. [NP95]
  was not found on Crossref; its data are those of the constructor's bibliography.
- Taken from the audits and the constructors' bibliographies, not re-read: [Be77] (cited after [Li06, §6.1]), [Ko81], [Pe13], [Yu79],
  [Po81] (cited after [Tr93] and [Li06]), [Gr85] (Definition 1.2.1.1), [LRZ95] (content as in [Li06, Theorem 4.2] and `audit_hostile_B.md`),
  [Sch70] (cited only for the conditional Remark 10.5; its precise statement not checked, as the paper says).
- Not cited: the recent works listed in `audit_hostile.md` §4 (Konyagin 2025, Liflyand–Podkorytov 2026, Liflyand 2026,
  Nursultanov–Tikhonov–Weisz 2026, Burgin–Mao 2026, Bloom–Green 2026); Ash–De Carli 2009 (see above).

## Reproducibility (`code/`)
- `code/example_o.py` (numpy only) runs single-threaded in about 3 min and prints `code/example_o.txt`; a rerun reproduces the file exactly
  (both paper audits). Version 2 changed only the section numbers in its docstring. It computes the norms ‖{0,…,N−1}‖ and ‖Q_N‖ by
  Gauss–Legendre quadrature, L_N for the closed square, W_O and the square with linear cusps by FFT (grid factor 8), the fibre sums H(A), the
  square's grid errors, ‖Q₈‖ on the grid M = 256, and the single-point additions to Q_N (N = 8, 12; grid factors 64 and 128).
- `code/lemma_q.py` (numpy only, new in version 2) runs single-threaded in about 90 s and prints `code/lemma_q.txt`. It computes
  I(L) = ∫_{S_L}|g_L| for L = 2^a, 3 ≤ a ≤ 12, from Re g_L = ½ and Im g_L(s) = ½∫ρ_L(u) cot π(s − u) du (Gauss–Legendre, 64 nodes on
  64 subintervals and on each half of supp ρ_L), the minimum of Im g_L / L on S_L, a check for L = 8, 16 against partial sums of the
  series (400 000 terms, midpoint rule; agreement to six digits), and the range of T_{a,b} = I(2^a) I(2^b).

## Audits
- 2026-12-07 07:48 PT: paper audit 1 (bc-97987381…) and paper audit 2 (bc-37e3fb48…) launched (time box ~3 h). Blind checks of the statements beyond
  the verified list, derived before reading the paper's proofs: audit 1 items 1–9; audit 2 items 10–17. Both also check the two ledger
  corrections reported by the writer (Liflyand item 4.2 on p. 38; Liflyand (6.1) two-sided lnⁿN for polyhedra).
- 2026-12-07 08:17 PT: paper audit 1 (bc-97987381…, `AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS.** No mathematical error. Items 1–9: eight VALID,
  item 3 (Corollary 2.6) VALID WITH FIXES; item 9 (Lemma 6.1) holds also for composite q. Proofs follow the verified arguments with all fixes;
  `example_o.py` byte-identical; both ledger corrections hold (quote on p. 38; Liflyand (6.1) two-sided lnⁿN); clean build. Required R1
  (Corollary 2.6: "if W is bounded"), R2 (after Corollary 1.6: (H) asserted only in ξ, may fail in other directions), R3 (Table 1: 6.29 → 6.28,
  16.01 → 16.00), R4 (Travaglini's theorem assumes the origin in the interior and credits Podkorytov 1981); optional O1–O8.
- 2026-12-07 08:33 PT: paper audit 2 (bc-37e3fb48…, `AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS.** Items 10–16 all VALID; item 17 reproduced
  (incl. ‖Q₈‖ = 3.3576) but with two digit problems; verified core correct with every listed fix; `example_o.py` rerun exact; Liflyand quote verbatim
  on p. 38, (6.1) two-sided; Hanson Thm 1.2, MPS and Crossref data match; clean build. Required R1 (Table 1 rows N = 256, 384 computed with grid
  factor 4 are off by up to 0.025 — rerun with f = 8), R2 (single-point minima from a coarse grid; converged 0.245 and 0.248; restate "grid
  factor 16"), R3 (= audit 1 R4: Travaglini's hypothesis and the attribution to Podkorytov 1981); optional O1–O9. Travaglini [Tr93] has now
  been read by both audits (hypothesis: origin in the interior; Theorem 1 attributed to Podkorytov).
- 2026-12-07 08:35 PT: revision round 1 applied by the coordinator (all required changes of both audits, with the numerics rerun; optional changes
  except audit 1 O2, O3 and audit 2 O2, O8, O9); see `REVISIONS.md`. Re-reviews by both auditors launched.
- 2026-12-07 08:47 PT: re-review by paper audit 1 (round 1): all round-1 revisions correct; `example_o.py` reproduces `example_o.txt` byte for byte; clean
  build. **Required R5: Example O is not an open case** — the cusps have half-width ≤ 1/e < ½, so W_O coincides with the square near each corner,
  and Travaglini's localisation at a vertex (Colloq. Math. 65 (1993), pp. 107 and 110, "partially polygonal" sets) gives L_N(W_O) ≳ ln² N uniformly
  over translates (checked by proof and numerically). The abstract, §1.4, §7 and Problem 9.1 must change (texts and optional O9–O11 in
  `AUDIT_paper_1.md`). This agrees with constructor B's Corollary C2 (`targets/lattice-lebesgue/constructor_B.md`, under audit). Plan: version 2
  of the paper with the localization results (Lemma 1, Theorems C, C′, Corollaries C2–C4) once hostile B and blind C pass.
- 2026-12-07 08:52 PT: re-review by paper audit 2 (round 1): all revisions of both audits correct, numbers match its own computations, rerun reproduces
  `code/example_o.txt` byte for byte (162 s); clean build. Required RR1 (§8: "about ten seconds" outdated; the script did not print the M = 256 value
  and the exact square values) — fixed in round 2 part 1 (see `REVISIONS.md`). R5 (audit 1) pending for version 2.
- 2026-12-07 09:17 PT: constructor B VERIFIED with fixes (hostile B, blind C, blind D; `AUDIT.md`). Version 2 of the paper requested at 09:18 PT.
- 2026-12-07 10:15 PT: version 2 written by the paper writer (R5 (a)–(f), O9, O11; constructor B's verified results as §§7–10; see
  `REVISIONS.md`, "Version 2"). Blind checks needed: the 24 items of "Statements beyond the verified list (version 2)".

## Status of version 2 (history; version 3 is at the top)
- Version-2 files: `main.tex` md5 a479075d0649d2d1f0b6be8298df9da3, `main.pdf` md5 1654a485d485c0b7067ddc0744d18597 (29 pp.); `code/example_o.py`, `code/example_o.txt`
  (unchanged output), `code/lemma_q.py`, `code/lemma_q.txt` (new).

**FINAL** (version 2; passed two independent paper audits; both version-2 re-reviews PASS on main.tex md5 a479075d…, main.pdf md5
1654a485…, 29 pp.). Every required change of both version-2 audits is applied (audit 1: R6, R7; audit 2: R1–R3), plus optional O12, O13,
O15 (audit 1) and O2, O3 (audit 2); see `REVISIONS.md`. Marked final 2026-12-07 10:47 PT.
