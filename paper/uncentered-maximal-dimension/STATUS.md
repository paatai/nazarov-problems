# STATUS — paper/uncentered-maximal-dimension

Status: **FINAL (version 1, revision 1; 2026-12-09 15:49 PT). Passed both paper audits: audit 1 (`AUDIT_paper_1.md`) PASS WITH FIXES → confirmation PASS; audit 2 (`AUDIT_paper_2.md`) PASS WITH FIXES → confirmation PASS (sections "Confirmation round (revision 1)"); `main.tex` md5 `37e0613f4a3393bed4ad152c3c01a2e1`, `main.pdf` md5 `023a17b6922abe35f8f6ea74c6e34775`, 12 pp.** Paper 93.

**Version 2 (Revision 1), 2026-12-09.** All required fixes of the two paper audits (`AUDIT_paper_1.md` F1–F11,
`AUDIT_paper_2.md` R1–R14, both PASS WITH FIXES, committed in 7eeef164) are applied; see "Revision 1" below. Version 1 was
written earlier the same day. No git writes were made; the audit files were not touched.

- Title: *Lower bounds for uncentered maximal functions over cubes and balls: dimension dependence and a fractional tiling
  problem*.
- Problem: N029 (= P107-Q1), the dimension dependence of ‖M_λ f‖_p ≥ (1+ε)‖f‖_p for uncentered and almost-centered maximal
  functions (Ivanisvili–Jaye–Nazarov, IMRN 2017, §1.1). Target directory: `targets/uncentered-maximal-dimension/`.
- Outcome stated in the paper: PARTIAL. Cubes: ε*_cube(n,p,1) is non-increasing in n and at most (p/(p−1))^{1/p} − 1; the sharp
  value in every dimension follows from the fractional tiling statement (FPL_{n,1}), which is open (exact tilings fail by
  Trotter 1985). Dimension-free classes (K-radial, fewer variables, products). Balls: the ratio tends to infinity in every tested
  family (not always monotonically: slabs from n = 1 to 2 at p = 1.5, 2), conjecture c_ball → ∞. Question (b): comparison M_λ ≥ ((1+λ)/2)^n M_1 and, for balls, ε* ≤ κ_n(λ) − 1 = (n−2)λ + O(n²λ²) for p > n/(n−2).
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; pdfauthor "Curated by Paata Ivanisvili" (checked with
  `pdfinfo`). Acknowledgment exactly "This work was done with Grok Bot and Cursor agents." No other company or product names,
  no e-mails, addresses, affiliations or `\thanks` (grep of `main.tex` and `code/`; only the acknowledgment matches).

## Revision 1 (version 2)

Inputs, read in full and not modified: `AUDIT_paper_1.md` (md5 `d70c2f1dbd50cc9e4eb06d318705e698`, F1–F11 and optional
suggestions 1–10) and `AUDIT_paper_2.md` (md5 `537135149ec21aa4c92ca7f186d8ecbe`, R1–R14 and O1–O8). Overlapping fixes
were merged: F1 with R2a, F2 with R1, F3 with O4, F5 with R9, F6 = O8, and F7a with R14. Locations refer to version 2.

### Fix table

| audit | item | location (version 2) | done |
|---|---|---|---|
| 1 | F1 (merged with 2 R2a) | §1.3, paragraph after Theorem B | yes, merged: "elementary and known in substance" (R2a); "the higher-dimensional form of the rising sun argument"; Trotter [§4] records that the problems were proposed by Bennett and Sharpley, who tried to extend the one-dimensional tiling result; "he states no maximal inequality" (F1) |
| 1 | F2 (merged with 2 R1) | §5.1, quotation from Trotter §4 | yes: the quotation is verbatim as given by both audits ("elementary result", "subset $S$", "boundary of $S$"); the next sentence is R1's ("the mechanism of the rising sun proof of Lerner's inequality and of (FPL_{1,1})") with F2's "in substance"; also "we do not know whether Bennett and Sharpley had a maximal inequality in mind" |
| 1 | F3 (merged with 2 O4) | §5.1, Theorem 3 bullet | yes: "Trotter credits an example with two holes to B. Ganter and B. Sands and describes his proof as a simplification of their argument" |
| 1 | F4 | §5.1, Theorems 4–5 bullet | yes, verbatim (proof of Theorem 5 omitted by Trotter) |
| 1 | F5 (merged with 2 R9) | §5.2, last sentence | yes, in R9's wording ("use … ; we do not know whether milder ratios can also obstruct exact tilings"), which has the content of F5 |
| 1 | F6 (= 2 O8) | §5.3, after Table 1 | yes, verbatim ("has about $1.6\cdot10^9$ voxels") |
| 1 | F7a (merged with 2 R14) | Table 1, hostile row | yes: "partitions of 7 sets (2 original, 4 hostile, one further square with two holes), recomputed with an independent enumeration of the admissible cubes and an independent integer program, checked in exact integer arithmetic" (count: see deviation 1) |
| 1 | F7b | §10, hostile bullet | yes, verbatim ("7 recomputed partitions"), followed by the facts of R13: the four hostile LP scripts call `tau` of `fpl_lp_nd.py` (and `rerun_fpl.py` that of `fpl_lp_2d.py`), while `verify_partitions.py` uses `fpl_lp_nd.py` only to build two sets and compare cube lists (checked in the sources) |
| 1 | F8 | §1.3, after Theorem E | yes, with the attribution asked for in the revision request: "The elementary bound (1+λ)^n − 1 for (b), which was noted in the openness check of this project and which we did not find in the literature, follows from … and M_0 f = f for this f." |
| 1 | F9a, F9b, F9c | abstract; §1.3 after Theorem D; §7.1 | yes, verbatim; the n = 2 slab values were recomputed: 4.6747, 2.9835 (and 1.7977 > 5/3 at p = 4) in `code/ball_slab_gl.txt` |
| 1 | F10 | §7.1 | yes, verbatim (rates 1.6109, 1.5325, 1.4469 at n = 320 recomputed in `code/ball_rates.txt`); one sentence added after it, marked ‡: the heuristic limiting radius √(1+(1+√(1−q))²/q) and the limiting rates 1.612, 1.540, 1.466 (recomputed, `code/ball_rates.py`) |
| 1 | F11 | §7.1 | yes, verbatim; my Gauss–Legendre recomputation (`code/ball_slab_gl.py`) gives 2.2119, 1.4066, 0.8350 (n = 10), 2.2249, 1.4059, 0.8203 (n = 100), 2.2274, 1.4064, 0.8188 (n = 800), which round to the audit's values; the version 1 trapezoid values were 0.28–0.32% high at p = 4; §10 lists the new script |
| 2 | R1 | §5.1 | yes, see F2 |
| 2 | R2a | §1.3 | yes, see F1 |
| 2 | R2b | §1.4, credits | yes, verbatim |
| 2 | R3 | §1.2, last sentence | yes, verbatim |
| 2 | R4 | Remark 8.1, last sentence | yes, verbatim (credit to Ivanisvili–Zbarsky [IZ, §1], see also [Zb]) |
| 2 | R5 | §8, last sentence | yes, verbatim |
| 2 | R6 | §1.2, Füredi–Loeb | yes, verbatim ("[FL], as stated in [IJN, §4.2]") |
| 2 | R7a–R7d | §1.2; §1.4; §2 before Lemma 2.2; proof of Theorem A | yes, verbatim: the locator "§4" of [Le10] is dropped in all four places |
| 2 | R8 | §4, after the proof of Theorem B | yes, verbatim |
| 2 | R9 | §5.2 | yes, verbatim (see F5) |
| 2 | R10 | §6, after the proof of Theorem C(c) | yes, verbatim; also audit 1 optional 3 ("a typical point x of {‖x‖₁ = ρ}") |
| 2 | R11 | §5.4 | yes, verbatim |
| 2 | R12 | §1.4 | yes, verbatim |
| 2 | R13 | §5.3, before Table 1 | yes, with "recomputed 7 partitions with its own code, which it checked in exact arithmetic" in place of "checked 7 partitions with its own code", so that the F7 fact (recomputed, not read from storage) is stated (deviation 2) |
| 2 | R14 | Table 1, hostile row | yes, merged with F7a, with the count 2 original + 4 hostile + 1 further set instead of "2 original, 5 hostile" (deviation 1) |
| 2 | O1 | Table 2 caption | yes, with my own Gauss–Legendre values (`code/ball_indicator_gl.txt`): 24.56, 10.99, 4.293 at n = 5 and 2.284·10⁴, 4469, 557.9 at n = 20 |
| 2 | O2 | abstract | yes |
| 2 | O3 | Theorem E(b), display | yes ("0 ≤ λ ≤ 1/(2n)") |
| 2 | O4 | §5.1 | yes, see F3 |
| 2 | O5 | §8 | yes |
| 2 | O6 | Remark 7.1, §7.1 | yes (V renamed ξ) |
| 2 | O7 | proof of Theorem A, Caps | yes |
| 2 | O8 | §5.3 | yes, see F6 |
| 1 | optional 1 | Remark 4.1 | yes: with C = B(n), Theorem B(ii) gives p/((p−1)B(n)), which exceeds 1 only for p < B(n)/(B(n)−1) and is never better than 1 + 1/((p−1)B(n)) of [IJN] |
| 1 | optional 2 | after the proof of Theorem D(b) | yes ("at least √(2/3) ≈ 0.8165") |
| 1 | optional 3 | §6 | yes (with R10) |
| 1 | optional 4 | Problem 9.1 | yes ("voxel approximations of the octahedron") |
| 1 | optional 5 | §5.1, Theorem 6 bullet | yes ("the box [−100,100]²×[0,1001] with the two holes of S drilled from its bottom face up to height 1000") |
| 1 | optional 6 | bibliography [BS79] | yes ("in: Harmonic Analysis in Euclidean Spaces") |
| 1 | optional 7 | §1.4 | yes (R2b keeps the credits consistent with F1) |
| 1 | optional 8 | closed form of κ_n | not applied (optional, not needed for any statement; not checked by me) |
| 1 | optional 9 | reproduction notes | recorded below, not in the paper |
| 1 | optional 10 | remark after Theorem E(b) | yes ("to 6·10⁻⁶") |
| — | consistency | §1.3 after Theorem E | "explicit positive lower bounds only for λ close to 1 when n is large" (the thresholds of Remark 8.1 tend to 1 as n → ∞, but not for small n) |
| — | consistency | §1.4, verification paragraph | made consistent with F7 and R13: floating-point solver output, exact certificates only for the 7 recomputed partitions, the 134 hostile sets run with the code of the original write-up |
| — | consistency | §10, first paragraph and ball bullet | the scripts run for this paper are now `ball_indicator_exact_t.py`, `ball_slab_gl.py`, `ball_indicator_gl.py`, `ball_rates.py` |

### Deviations from the audit texts

1. **R14 count.** R14 reads "2 original, 5 hostile". The 7 sets of `code/verify_partitions.json` are `disc_R23.4_N48` and
   `3d_ball_R4.6` (original runs: `fpl_lp_nd_stdout.txt`, `2d_large:disc_R23` with |V| = 1708, and `3d:ball_R4.6`), four
   sets of the hostile LP runs (`sq20_hole_9_9`, `sq20_hole_5_9`, `3d_cube8_hole`, `4d_cube6_hole`, all in
   `fpl_adversarial`), and `sq16_two_holes`, which is in no LP run. So the paper says "2 original, 4 hostile, one further
   square with two holes", as F7 does.
2. **R13 wording.** "checked 7 partitions with its own code" became "recomputed 7 partitions with its own code, which it
   checked in exact arithmetic", to state both facts asked for (recomputed, not read from storage; hostile LP runs on the
   original code).
3. **Merged texts** (F1/R2a, F2/R1, F3/O4, F5/R9, F7a/R14) and **F8** (attribution to the openness check, as requested)
   are not verbatim copies of either audit; their content is the union of the two versions.

### Recomputations for Revision 1 (all single-threaded, `nice -n 10`, BLAS threads 1)

- `code/ball_slab_gl.py` → `code/ball_slab_gl.txt` (4 min 28 s): 2∫p e^{−pL} R_{e^{−L}} dL with Gauss–Legendre panels
  [0, 1e−6, 1e−4, 1e−2, 0.1, 0.5, 1, 2, 3.5, 5, 7.5, 10], m = 20 and m = 40 nodes, and the tail L > 10 with R_t = A/t.
  The constructor's `R_of_t` loses accuracy for L above about 14 (n = 800) to 16 (n = 1), because the slab mass is a
  difference of two CDF values near 1/2; a first run with panels up to L = 60 gave 4.99964 instead of 5 at n = 1,
  p = 1.5, and was discarded. With the tail from L = 10 (where t R_t has converged to about 1e−8): n = 1 exact to 2·10⁻⁷;
  m = 20 and m = 40 agree to 2.5·10⁻⁹ for all n.

  | n | R_p, p = 1.5, 2, 4 | R_p/√(n+2) |
  |---|---|---|
  | 1 | 5.0000, 3.0000, 1.6667 | 2.8868, 1.7321, 0.9623 |
  | 2 | 4.6747, 2.9835, 1.7977 | 2.3373, 1.4918, 0.8988 |
  | 3 | 5.0461, 3.2290, 1.9522 | 2.2567, 1.4441, 0.8730 |
  | 10 | 7.6624, 4.8726, 2.8926 | 2.2119, 1.4066, 0.8350 |
  | 100 | 22.4699, 14.1984, 8.2842 | 2.2249, 1.4059, 0.8203 |
  | 800 | 63.0789, 39.8282, 23.1892 | 2.2274, 1.4064, 0.8188 |

  These agree with the refined values of `code_audit1/slab_quadrature_check.txt` (audit 1, F11; 12 panels × 40 nodes at
  n = 1, 10, 800) to all five printed decimals, and with its first pass (n = 10, 100, 800) to 10⁻⁴.
- `code/ball_indicator_gl.py` → `code/ball_indicator_gl.txt` (O1): R_p(1_B) at n = 1, 5, 20 with Gauss–Legendre panels
  up to L = 40 + 2n log 2 (m = 20 and 40 agree to 5·10⁻¹⁰): n = 1 exact; n = 5: 24.558, 10.987, 4.2926 (Table 2: 24.5,
  10.95, 4.23); n = 20: 22839, 4469.2, 557.88 (Table 2: 2.29·10⁴, 4.47·10³, 554). The constructor's `R_of_t` for the
  ball indicator is stable at small t (t R_t⁵ → 32 = 2⁵ at n = 5). Agrees with audit 2's O1 values (24.6, 10.99, 4.29).
- `code/ball_rates.py` → `code/ball_rates.txt` (F10): R_p(1_B)^{1/n} at n = 320 = 1.6109, 1.5325, 1.4469; successive rates
  (160 → 320) 1.6101, 1.5366, 1.4596; heuristic limits sup_α e^{−pα}R(α) = 1.61185, 1.53960, 1.46581, attained at
  q* = 3/4, 8/9, 48/49 (that is, √(1−q*) = 1/(2p−1)); R(0.05) = 1.70065. Agrees with audit 1 (F10).

### Reproduction notes (audit 1, optional suggestion 9)

- The stored `code/run_fpl.txt` has refinement levels k = 1, 2 only, i.e. it corresponds to `python3 run_fpl.py 1 2`; the
  default arguments also run k = 4 (14 more lines, all with τ = 1).
- Do not pin `code/verify_partitions.py` to one core with `taskset`: HiGHS then stalls on the disc case far past the
  script's 60 s limit; unpinned, the case finishes in about 15 s.

## Files and checksums

| file | md5 | notes |
|---|---|---|
| `main.tex` | `37e0613f4a3393bed4ad152c3c01a2e1` | amsart, 468 lines (version 2) |
| `main.pdf` | `023a17b6922abe35f8f6ea74c6e34775` | **12 pages** (version 2) |
| `STATUS.md` | | this file |
| `code/` | full list at the end | 76 text files (32 `.py`, 27 `.txt`, 16 `.json`, 1 `.md`), 235 KB, largest 33 KB |

Version 1: `main.tex` `e0cb2ad0c73ab104a38942ab3caf643a`, `main.pdf` `48462aefbb859ede9cd0914e49c2e904` (12 pages),
`STATUS.md` `853bbc567a0dffc32a7a5d4b3dbe2bfb`.

- Build (version 2): pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian), four passes in the fresh scratch directory
  `/tmp/umd-build-r1`; only `main.pdf` was copied back. No undefined references or citations, no "??" in the PDF, no
  multiply defined labels, **no overfull or underfull boxes at all**, no LaTeX warnings. Author line and acknowledgment
  unchanged; grep of `main.tex` and the new code files for company or product names matches only the acknowledgment.
- PDF metadata: Title as above, Author "Curated by Paata Ivanisvili", Creator and Producer empty. The PDF md5 changes with every
  build (creation date); the value above is that of the copied file.
- No PDF or third-party source is stored in the paper directory. Scratch work: `/tmp/umd-work` (the exact-t rerun and the
  Revision 1 logs).

## Contents (paper numbering)

- §1.1 the question, IJN §1.1 quoted verbatim (from `data/src/P107/main.tex`, line 208; "Lemma 1" = `\ref{either}`, the first
  `lemma` environment). §1.2 known results (IJN Thm 1 with B(n), Füredi–Loeb, Lerner, IJN Cor 1 and N024, fixed points,
  Zbarsky, Ivanisvili–Zbarsky, Pérez Lázaro, Pan–Dong, Lerner 2026, KLS). §1.3 Theorems A–E, Definition 1.1 (FPL),
  Problem 1.2, Conjecture 1.3. §1.4 credits, novelty, verification (marks legend). §1.5 organization.
- §2 Lemma 2.1 (density/continuity), Lemma 2.2 (level-set lemma, KNOWN), Remark 2.3 † (indicator bound 1 + C^{−p}/(p−1)).
- §3 proofs of Theorem A and Theorem C(b) †.
- §4 (F1)–(F3), proof of Theorem B (i)–(iii) and (FPL_{1,1}); Remark 4.1 † (Besicovitch), Remark 4.2 † (duality, heuristic).
- §5 Bennett–Sharpley problem: §5.1 Trotter's Theorems 1–6; §5.2 why the fractional version can survive (Trotter's set
  satisfies (FPL_C) with C = 1 + ε²/|V| †); §5.3 Table 1 (LP evidence, three passes); §5.4 KLS local vs global.
- §6 proofs of Theorem C(a), (c); remarks (λ^n p/(p−1) for λ < 1; ρ numerics; cross-polytope heuristic).
- §7 proofs of Theorem D(a), (b), (c) †; Remark 7.1 † (exact slab formula with limit argument); Table 2 (ball indicator,
  R_t at exact t ‡); §7.1 numerical evidence for Conjecture 1.3 (growth rate of R_p(1_B) with its heuristic limit ‡,
  Gauss–Legendre slab values), mechanism and obstacle (heuristic).
- §8 proof of Theorem E(a); Remark 8.1 † (thresholds, corrected per m7); proof of Theorem E(b) with the size of κ_n ∗; c_2
  expansion †; κ_n numerics; n = 1, 2 and the range p ≤ n/(n−2).
- §9 open problems (fractional tiling problem, Problem 9.1 Trotter's set, balls, question (b)). §10 computations.

## Numbering map (paper ↔ verification passes)

Constructor = `constructor_A.md`; blind = `blind_reconstruction_A.md` (statements R1–R7 in `blind_statements_A.md`);
hostile = `audit_hostile_A.md`.

| paper | constructor A | blind | hostile verdict | proof followed |
|---|---|---|---|---|
| Theorem A | Prop. 2.1 | R1 reconstructed | VALID | blind (slab + caps, o(T)) |
| Definition 1.1 (FPL_C), (FPL_{n,C}) | §3.2 | R2 (same definition) | m2 (one name) | — |
| Theorem B(i), (ii), FPL_{1,1} | Thm 3.3 | R2 reconstructed; ∂{Mf>t} null for all but countably many t | VALID as an implication; S1, m2 | blind (outer dyadic approximations V_j, non-exceptional t, then t_k ↓ t) |
| Theorem B(iii) † | Thm 3.3 (restricted bound), Step 4 | — | VALID | constructor Step 4 |
| Problem 1.2, §9 item 1 | §10 "smallest missing lemma" | "FPL_{n,1} plausible" | S1 fix 4, m2 | — |
| Lemma 2.1 | §1 conventions | used | — | standard |
| Lemma 2.2 | Lemma 3.1 | used in R2 | VALID (i1) | standard (Lerner, IJN) |
| Remark 2.3 † | Lemma 3.1 (indicator bound) | — | VALID (i1) | constructor |
| Remark 4.1 † | Remark 3.3(i) / §3.4 | — | i2 | hostile i2 |
| Remark 4.2 † (heuristic) | Remark 3.3(ii) | — | correctly labelled; easy direction VALID (i3) | constructor + i3 |
| §5.1 Trotter's theorems | — (missed) | — | S1 | hostile's reading of Trotter |
| §5.2, (FPL_C) for Trotter's set † | — | — | S1 ("consequences") | hostile |
| §5.3 Table 1 | §6.4 | R2 evidence (846 + 8 sets, `code_blind_A`) | §3 (134 sets), m4 | data of all three passes |
| §5.4 KLS | §3.5, §6.5 | — | VALID (i4), m9 label | constructor's numbers, hostile's reruns |
| Theorem C(a) | Prop. 4.1 | R3 reconstructed | VALID | blind (integration by parts, then truncation) |
| Theorem C(b) † | Remark 2.1(ii), §4.2 | — | VALID WITH FIXES (m1) | hostile m1 |
| Theorem C(c) | Prop. 4.3 | R4 reconstructed | VALID | blind |
| §6 cross-polytope (heuristic) | §4.4 | — | m10 | constructor, labelled heuristic |
| Theorem D(a), (b) | Props. 5.1, 5.2 | R5 (a), (b) proved; slab fraction ≥ 0.8165 ∗ | VALID | blind |
| Theorem D(c) † | §5.3 | — | VALID WITH FIXES (m6) | hostile m6 |
| Remark 7.1 † | §5.2 (level-set formula) | — | VALID WITH FIXES (m5) | hostile m5 |
| Conjecture 1.3, §7.1 | Conj. 5.4, §5.4, §6.1, §6.2 | — | m9 ("every tested family") | constructor's data; R_t at exact t ‡ |
| Theorem E(a) | Lemma 7.2 | R6 reconstructed | VALID | blind |
| Remark 8.1 † | asides after Lemma 7.2 | — | m7 (thresholds corrected) | hostile m7 |
| Theorem E(b) | Prop. 7.3 | R7 reconstructed; redundant term; bounds 1+(n−2)λ ≤ κ_n ≤ e^{(n−2)(λ+λ²)} ∗ | VALID (m8) | Newton/superposition as constructor; size of κ_n blind |
| c_2 expansion, maximizer † | — | — | m8 (optional), `check_constants` | hostile |
| §8 n = 1, 2; p ≤ n/(n−2) | §7.1, §7.4 | — | VALID (citations checked) | constructor (only the trivial direction of §7.4 kept) |
| Problem 9.1 (Trotter's set) | — | — | S1 fix 4 | — |

## Hostile-audit fixes (`audit_hostile_A.md`)

| fix | where in the paper | done |
|---|---|---|
| S1 fix 1: reduction "boundary-touching tilings ⟹ sharp level-set inequality" KNOWN IN SUBSTANCE (Bennett–Sharpley, as recorded by Trotter §4); fractional relaxation, voxel reduction with C, proof, LP NEW AS FAR AS WE CAN TELL | §1.3 after Theorem B; §1.4 credits; §5.1 | yes |
| S1 fix 2: (PL) false (Trotter Thm 3, Thm 6); true for simply connected and annular planar sets (Thms 1, 2) and for boxes (Thms 4, 5) | §5.1 bullets and closing sentence; abstract | yes |
| S1 fix 3: evidence far smaller than Trotter's counterexamples, evidence only at tested scales | §5.3 after Table 1; abstract ("no counterexample among more than 1400 tested sets"); §1.3 ("survived every test we made, at the scales tested") | yes |
| S1 fix 4: missing lemma stated as (FPL_{n,1}); why the fractional version can survive; test FPL on Trotter's set | Problem 1.2; §5.2; Problem 9.1 | yes |
| S1 fix 5: "[known failure] exact tilings" | §5.1 last paragraph ("the tiling version of (FPL_{n,1}) … is false for every n ≥ 2") | yes |
| m1: truncation argument for functions of fewer variables | proof of Theorem C(b) (§3), lower bound, upper bound, density | yes |
| m2: one name for the approximate statement | Definition 1.1 only; exact fractional partitions and tilings described as special cases after it | yes |
| m3: "polyominoes" overclaim | not used; Trotter Thms 1–2 stated instead | yes (via S1 fix 2) |
| m4: MILP exactness verified only on a sample | §1.4 ("exact certificates only where checked in exact arithmetic"); Table 1 ("floating-point solver output"; "7 partitions … checked in exact integer arithmetic") | yes (refined in Revision 1: F7, R13, R14) |
| m5: slab level-set formula labelled, limit argument | Remark 7.1 † with D_t, sandwich, dominated convergence, weak (1,1) | yes |
| m6: ball-indicator justification (annuli) | proof of Theorem D(c) | yes |
| m7: thresholds | Remark 8.1: λ > 1 − (2+o(1))/(np(p−1)B(n)); 2(1−1/p)^{1/(np)} − 1 = 1 − (2/(np))log(p/(p−1)) + O(n^{−2}) | yes |
| m8: redundant second term; c_2 | Theorem E(b) defines κ_n by the single max; c_2 and maximizer after the proof † | yes |
| m9: numerics labels | Table 2 R_t at exact t = 1/2, 1/10 (recomputed ‡); "every family we tested"; §5.4 "numerical lower bounds up to the quadrature of the level-set area" | yes |
| m10: cross-polytope heuristic | §6 after Theorem C(c) ("a law-of-large-numbers heuristic … Monte Carlo check") | yes |
| m11: unlabelled IJN-type sentence in §10 | not used in the paper | n/a |
| i1: Lemma 3.1 needs less | not used (Lemma 2.2 kept in the standard form) | n/a |
| i2: (FPL_{n,B(n)}) unconditional, useless for the constant | Remark 4.1 † | yes |
| i3: duality, easy direction | Remark 4.2 †, proof of the easy direction written out | yes |
| i4: KLS example confirmed | §1.2 (f, Q_0, A = 7/8 stated), §5.4 | yes |

Blind-reconstruction items adopted: |∂{Mf>t}| = 0 for all but countably many t (F3) and the outer-approximation proof of
Theorem B(i); κ_n without the redundant term (n/2)λ^{n−2}; the explicit bounds 1 + (n−2)λ ≤ κ_n(λ) ≤ e^{(n−2)(λ+λ²)} for
λ ≤ 1/6 and the 2n²λ² error for λ ≤ min{1/6, 1/(2n)} = 1/(2n) ∗ (written λ ≤ 1/(2n) since Revision 1, O3); the slab-fraction remark (≥ 0.8165 for n ≤ 200) ∗; the FPL evidence
of `code_blind_A` (846 planar and 8 spatial sets, 3 integral partitions) in Table 1.

## Item table

Marks in the paper: † = checked by the hostile audit only; ∗ = checked by the blind reconstruction only; ‡ = new in the paper
(neither pass saw it); unmarked = established by both passes. Numerical statements are evidence only.

| item | status |
|---|---|
| Theorems A, B(i)–(ii) with (FPL_{1,1}), C(a), C(c), D(a), D(b), E(a), E(b) (pointwise bound κ_n and ε* ≤ κ_n − 1); Lemmas 2.1, 2.2 | **both** |
| Theorem B(iii), Theorem C(b), Theorem D(c), Remarks 2.3, 4.1, 4.2 (heuristic), 7.1, 8.1; (FPL_C) for Trotter's set with C = 1 + ε²/|V|; c_2 expansion and maximizer | **hostile-only** † |
| Size of κ_n (1 + (n−2)λ ≤ κ_n ≤ e^{(n−2)(λ+λ²)}, 2n²λ² error); slab fraction ≥ 0.8165 | **blind-only** ∗ |
| R_{1/2}, R_{1/10} at exact t (Table 2, `ball_indicator_exact_t.py`) | **new in the paper** ‡ |
| Heuristic limiting radius √(1+(1+√(1−q))²/q) and limiting rates 1.612, 1.540, 1.466 of R_p(1_B)^{1/n} (§7.1, from audit 1 F10, recomputed in `ball_rates.py`) | **new in the paper** ‡ (Revision 1) |
| Conjecture 1.3, Problems 1.2, 9.1, §9 | open |

## Flagged items for the auditors

These are the version 1 flags; the paper audits resolved them (Trotter checked against his text: F1–F4, R1–R2; LP
exactness: F7, R13–R14), and Revision 1 applies their fixes (see the fix table above).

1. **Trotter and Bennett–Sharpley not seen by the writer.** §5.1 (statements of Trotter's Theorems 1–6, the Theorem 3 set, the
   Theorem 6 construction, the octahedron remark, and the quoted sentence from Trotter's §4) is taken from the hostile audit's
   reading of Trotter's paper (S1). Please check against Trotter's text. The Bennett–Sharpley reference is cited as in Trotter
   and marked "not seen by us" in the bibliography; the paper says we do not know which maximal inequality they had in mind.
2. **Bibliography.** Verified online (DOI registry or arXiv metadata) during writing: Trotter (Ann. NY Acad. Sci. 440 (1985),
   304–322, so the page range is 304–322), Renaud (Bull. Austral. Math. Soc. 34 (1986), no. 2, 225–232), Füredi–Loeb (Proc. AMS
   121 (1994), no. 4, 1063–1073), KLS (Proc. AMS 133 (2005), no. 5, 1437–1440), Ivanisvili–Zbarsky (C. R. Math. 357 (2019),
   no. 4, 339–344), Zbarsky (J. Geom. Anal. 31 (2021), no. 1, 817–824), Pérez Lázaro (JMAA 486 (2020), no. 2, 123928), titles of
   the arXiv preprints 1807.04399, 1908.08487, 1908.08425, 2210.00526, math/0308211, 2601.19272. Lerner 2010, Lerner 2026,
   Riesz, Pan–Dong as in `paper/maximal-lower-bound/main.tex`. **Not verified:** the title of Bergh–Burenkov–Persson (journal,
   volume and pages from the target notes; title from memory; the DOI registry has no record of the volume).
3. **‡ computation.** Table 2's R_{1/2}, R_{1/10} were recomputed at exactly t = 1/2, 1/10 (`ball_indicator_exact_t.py`, using the
   constructor's `R_of_t`), replacing the constructor's grid values at t = 0.5048, 0.1024 (m9). They are lower bounds up to the
   search tolerance; at n = 1 they reproduce the exact values 3 and 19. Rerun in `/tmp/umd-work` reproduced the stored output
   byte for byte.
4. **Exactness of the LP/MILP data.** The constructor's MILP partitions are floating-point solver outputs (m4); 7 partitions were
   checked in exact integer arithmetic by the hostile. The blind's certificates were re-checked with admissibility exact and
   coverage and cost in floating point. Table 1 says this.
5. **Writer's sentences not in either pass** (elementary, unmarked; please check): the remark after Theorem C(a) that equality
   in reverse Hardy for g = 1_{[0,1]} limits the comparison with centred bodies to p/(p−1); the equality case of the kernel
   bound in §8 (|c| = s < 1, x = c + λc/|c|); "Trotter's theorems say nothing about exact fractional partitions" (§5.1); the
   description of the three LP formulations (cubes in V for the original and hostile runs, all lattice squares of a padded grid
   for the blind) and τ(V) in §5.3; "largest sets tested: side 64 in the plane, 13 in ℝ³, 8 in ℝ⁴" (from the hostile's table).
6. **§8, range p ≤ n/(n−2).** The constructor's §7.4 states an equivalence between uniformity in λ and the centered inequality;
   the paper keeps only the trivial direction ("would follow from") and the known range 1 + 1/((p−1)B(n)) > 2^{np}.
7. **Proof of Theorem A** follows the blind's slab-plus-caps estimate; the cap bound O(1 + log T + T^{n+1−np}) = o(T) was
   written out here from that sketch.
8. **Numerics are evidence only**; no numerical statement is used in a proof.

## Sources read

| file | md5 | use |
|---|---|---|
| `targets/uncentered-maximal-dimension/AUDIT.md` | `4040958a085b402b6ddc4ca5fcbd0b69` | coordinator's verdict |
| `targets/uncentered-maximal-dimension/NOTE.md` | `00d7bf4334379410f171b8c0689e8f2f` | question, interpretation, known results |
| `targets/uncentered-maximal-dimension/constructor_A.md` | `dd8e6c155cebfc920ccb5ad54bb80080` | results, proofs, numerics |
| `targets/uncentered-maximal-dimension/audit_hostile_A.md` | `109565ebd75f6bda7a4e93e1ea01b25d` | S1, m1–m11, i1–i4, Trotter, FPL attack |
| `targets/uncentered-maximal-dimension/blind_reconstruction_A.md` | `cfe05df57f7c1af1e6ca702c4e24decb` | R1–R7 proofs, FPL evidence |
| `targets/uncentered-maximal-dimension/blind_statements_A.md` | `05813ce6bdf310863734327014095426` | R1–R7 statements |
| `paper/maximal-lower-bound/main.tex` (N024) | `a0eaa2dd77b6a217892f3ca617d80e40` | Theorem 1.1, Theorem 1.2, Problem 6.2, bibliography |
| `data/src/P107/main.tex` (IJN source) | `74a8593051b2bff86a07d090f2fbb388` | verbatim quote (line 208), Füredi–Loeb remark, numbering |
| `problems/N029-the-true-dependence-of-a-n-p-1-on-the-dimension/problem.tex` | `5556c7143653d43ee91117e87c8a9b9f` | problem statement |
| `targets/ROLES.md` | `29591905c29f7e8ce274ec770f358e29` | writer rules |
| `paper/heat-smoothing-real/main.tex` | `4309da2201f54557b8a723c7a3421dbd` | format template (preamble, marks, structure) |
| `paper/heat-smoothing-real/STATUS.md`, `paper/bergman-angular-mass/STATUS.md` | — | STATUS format |
| `targets/uncentered-maximal-dimension/code_A/`, `code_blind_A/`, `code_hostile_A/` | per file below | copied into `code/` |

## Code checksums (`code/`, md5) and origin

Origin: [C] constructor (`code_A/`), [B] blind (`code_blind_A/`), [H] hostile (`code_hostile_A/`, `.out` renamed to `.txt`),
[W] written for this paper. All files are byte-identical to their originals except those marked "changed":
- 5 hostile scripts (`fpl_adversarial.py`, `fpl_deep.py`, `rerun_fpl.py`, `trotter_test.py`, `verify_partitions.py`): the line
  `sys.path.insert(0, os.path.join(HERE, "..", "code_A"))` became `sys.path.insert(0, HERE)`, since the constructor's
  `fpl_lp_nd.py`, `fpl_lp_2d.py` now sit in the same directory (import checked);
- 7 hostile scripts (`check_constants.py`, `fpl_adversarial.py`, `fpl_deep.py`, `kls_check.py`, `kls_check_refined.py`,
  `trotter_test.py`, `verify_partitions.py`): docstring mentions `*.out` → `*.txt` (one each);
- `README_code_A.md` (= `code_A/README.md`): "Section numbers refer to `../constructor_A.md`" now names
  `targets/uncentered-maximal-dimension/constructor_A.md`.

| file | md5 | origin |
|---|---|---|
| `README_code_A.md` | `6f55ffd4fb6c9ba687aca75436c5f502` | [C] changed |
| `ball_common.py` | `ad55ed3cf43e1ea9d30b1659736f0541` | [C] |
| `ball_indicator.py` | `0b84435087885385200469f58d0bd492` | [C] |
| `ball_indicator.json` | `5265e94cf8457ae65a08bfce01e368aa` | [C] |
| `ball_indicator_stdout.txt` | `438f6f3f06b01e7358242d0f6b27a6ec` | [C] |
| `ball_indicator_exact_t.py` | `e4717b5d62c546106a134db98152c4cf` | [W] ‡ |
| `ball_indicator_exact_t.txt` | `d98ea5803eeb721a7659782b31e28ca0` | [W] ‡ |
| `ball_indicator_gl.py` | `37306ef75fe429bdc7ca6c13bde856c1` | [W] Revision 1 (O1) |
| `ball_indicator_gl.txt` | `483287e857bc52e1a8763ab8358d4c81` | [W] Revision 1 (O1) |
| `ball_rates.py` | `4bbccfd8d3eac2fe4798d2520c0c61ac` | [W] Revision 1 (F10) ‡ |
| `ball_rates.txt` | `eb4829be8759b58a4b448d2777243efc` | [W] Revision 1 (F10) ‡ |
| `ball_slab_gl.py` | `c0227520ef5478f0dacd17fda07d70db` | [W] Revision 1 (F9, F11) |
| `ball_slab_gl.txt` | `42cbba5f6610b94d70e6e18b57e38012` | [W] Revision 1 (F9, F11) |
| `ball_slab.py` | `759f327a5457288091e81286957a9131` | [C] |
| `ball_slab.json` | `d55e8e6072cf6f75790996e5d893f8f6` | [C] |
| `ball_slab_stdout.txt` | `31006d5e4042d8fff44bdaadfee9f71e` | [C] |
| `check_lens.py` | `d2776f3682ed4a1dabe0ba0b5987be19` | [C] |
| `check_lens.json` | `640a9a43b601385e968b2f2bfcc90a6d` | [C] |
| `crosspolytope_cube.py` | `a13d10192699810e05e9414c7bdbd7b4` | [C] |
| `crosspolytope_cube.json` | `3f34f403223277dee084da761e6ce139` | [C] |
| `cube_products.py` | `451512b505e8387dcb5a0831cae17cca` | [C] |
| `cube_products.json` | `c38a54f268fc19515e16503acf9d569d` | [C] |
| `fpl_lp_2d.py` | `7720dea287c1080e36ab224b885dac99` | [C] |
| `fpl_lp_2d.json` | `f93b8273835d769ce00e0c2df5a4cd87` | [C] |
| `fpl_lp_2d_stdout.txt` | `9c6eca26112bdbe66084ff695c08ecd5` | [C] |
| `fpl_lp_nd.py` | `4df32459fd3e7d9a22de9bc38e759ff5` | [C] |
| `fpl_lp_nd.json` | `f6754930c8e35e562c11a0ab07f16dd4` | [C] |
| `fpl_lp_nd_stdout.txt` | `c65178faadb86b0dcea982423247d35f` | [C] |
| `kls_local_vs_global.py` | `7e9481261fa68ca2ec0b2b55c4581bb9` | [C] |
| `kls_local_vs_global.json` | `806d30a1be2165df787b744dac19ffe6` | [C] |
| `kls_local_vs_global_stdout.txt` | `bb195bf0dfe42c6b84285558ddab596f` | [C] |
| `lambda_newton.py` | `f34bb7639a05fd1fcfe3a72db137fe80` | [C] |
| `lambda_newton.json` | `b95b6c53fecf8027ebf9194758aac773` | [C] |
| `const_checks.py` | `2bdc7f18a063f6d0a52f30911efba7b7` | [B] |
| `const_checks.txt` | `af3c7c446df7e17191dab7f1865a2274` | [B] |
| `fpl3d.py` | `013a8f0f45d8bff49eaa59836fcb32d5` | [B] |
| `fpl3d.txt` | `8732af96e5055156457723352d6c2d26` | [B] |
| `fpl_lp.py` | `cfd6dc24606ca703c7f1e435df3a00a8` | [B] |
| `milp_integral.py` | `33f90406af5f3da4202cc0fe8a556154` | [B] |
| `milp_integral.txt` | `56ec520b474a89ec4e99aa4689377f65` | [B] |
| `run_fpl.py` | `6dc9d3dcde351986bfebc4f03eee41d9` | [B] |
| `run_fpl.txt` | `8af1e013401d4a37f9b0bc883a978f89` | [B] |
| `run_fpl2.py` | `9a041b5a275826e99ee49595ba69165b` | [B] |
| `run_fpl2.txt` | `782df81bb17f241d050631ff74e85d20` | [B] |
| `run_fpl3.py` | `4c59d9cec2445855f5c3a74666f83848` | [B] |
| `run_fpl3.txt` | `e3952df194457265365d26a408b5ddf2` | [B] |
| `run_fpl4.py` | `832bb142e12518f28078587e64e4aff2` | [B] |
| `run_fpl4.txt` | `5b30b6f4901d42069c7ced85ec831126` | [B] |
| `run_fpl5.py` | `3b798d273dd76ed9b3c504af14360fc6` | [B] |
| `run_fpl5.txt` | `0ea1fea313856a8a867ce922b09bb508` | [B] |
| `search_fpl.py` | `0e1a88bda1b76fbcbc186b03de823761` | [B] |
| `search_fpl_seed0.txt` | `2748ce11322ac1eb2ff6b6dc2e57bcd9` | [B] |
| `check_constants.py` | `d7ea4616bbd4a27e3e025c681d02430a` | [H] changed (docstring) |
| `check_constants.json` | `fe36b29fdff7914480aa2c209df15ac7` | [H] |
| `check_constants.txt` | `b4b798c18c55ebe9c5e7c98da0e30a3b` | [H] (was `.out`) |
| `fpl_adversarial.py` | `6acf425a14e6b7f5c338061180ece47a` | [H] changed (import path, docstring) |
| `fpl_adversarial.json` | `1e373f88bb2a15635c6a4867f340fb5a` | [H] |
| `fpl_adversarial.txt` | `16eca1244a7477e6d00e5e0ffe502d32` | [H] (was `.out`) |
| `fpl_deep.py` | `9bb075949328c3ebcfcbbba1f6b2fb3f` | [H] changed (import path, docstring) |
| `fpl_deep.json` | `439f1b08b05d0ecf8a25a5978749ef17` | [H] |
| `fpl_deep.txt` | `1a02bc3f13b565ea64fc4b77b8ecdccc` | [H] (was `.out`) |
| `kls_check.py` | `c340b9d764804b561952223018d89800` | [H] changed (docstring) |
| `kls_check.json` | `6370d95c8ad2fbcd71d28fb5759939f0` | [H] |
| `kls_check.txt` | `d4c647d00a4b2901d7e7c1941941086d` | [H] (was `.out`) |
| `kls_check_refined.py` | `a1c24b8a5e67142aff745195f289e783` | [H] changed (docstring) |
| `kls_check_refined.txt` | `27d0927e23cd456db609af5b2b8c39e0` | [H] (was `.out`) |
| `rerun_fpl.py` | `353f4e75ed593130199f373ffeea1854` | [H] changed (import path) |
| `rerun_fpl.json` | `9c4724e4ea58109a7c0eaab38e311f9c` | [H] |
| `rerun_fpl.txt` | `45a9b5b12a683e755f8ad47a58f9b233` | [H] (was `.out`) |
| `trotter_test.py` | `59c70807fd60ef57af87861fdc646618` | [H] changed (import path, docstring) |
| `trotter_test.json` | `95ceffb4da79ce387a3fc3548c154bf7` | [H] |
| `trotter_test.txt` | `3bf807fb85b1e119d882ed978f88c408` | [H] (was `.out`) |
| `trotter_test_lp64.txt` | `3918d909034ef30867297981594308c9` | [H] (was `.out`) |
| `verify_partitions.py` | `51dfa9f0d8d769e0b81cb0626135ff8f` | [H] changed (import path, docstring) |
| `verify_partitions.json` | `58ff05332d72ac6b7f78130b1cf8c605` | [H] |
| `verify_partitions.txt` | `fb10ade054baa08d3909ba91218d92ff` | [H] (was `.out`) |
