# STATUS — paper/uncentered-maximal-dimension

**Version 1 (draft), written 2026-12-09. Awaiting the two paper audits.** No git writes were made.

- Title: *Lower bounds for uncentered maximal functions over cubes and balls: dimension dependence and a fractional tiling
  problem*.
- Problem: N029 (= P107-Q1), the dimension dependence of ‖M_λ f‖_p ≥ (1+ε)‖f‖_p for uncentered and almost-centered maximal
  functions (Ivanisvili–Jaye–Nazarov, IMRN 2017, §1.1). Target directory: `targets/uncentered-maximal-dimension/`.
- Outcome stated in the paper: PARTIAL. Cubes: ε*_cube(n,p,1) is non-increasing in n and at most (p/(p−1))^{1/p} − 1; the sharp
  value in every dimension follows from the fractional tiling statement (FPL_{n,1}), which is open (exact tilings fail by
  Trotter 1985). Dimension-free classes (K-radial, fewer variables, products). Balls: growth in every tested family, conjecture
  c_ball → ∞. Question (b): comparison M_λ ≥ ((1+λ)/2)^n M_1 and, for balls, ε* ≤ κ_n(λ) − 1 = (n−2)λ + O(n²λ²) for p > n/(n−2).
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; pdfauthor "Curated by Paata Ivanisvili" (checked with
  `pdfinfo`). Acknowledgment exactly "This work was done with Grok Bot and Cursor agents." No other company or product names,
  no e-mails, addresses, affiliations or `\thanks` (grep of `main.tex` and `code/`; only the acknowledgment matches).

## Files and checksums

| file | md5 | notes |
|---|---|---|
| `main.tex` | `e0cb2ad0c73ab104a38942ab3caf643a` | amsart, 468 lines |
| `main.pdf` | `48462aefbb859ede9cd0914e49c2e904` | **12 pages** |
| `STATUS.md` | | this file |
| `code/` | full list at the end | 70 text files (29 `.py`, 24 `.txt`, 16 `.json`, 1 `.md`), 225 KB, largest 33 KB |

- Build: pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian), four passes in the fresh scratch directory `/tmp/umd-build`;
  only `main.pdf` was copied back. No undefined references or citations, no "??" in the PDF, no multiply defined labels,
  **no overfull or underfull boxes at all**, no LaTeX warnings.
- PDF metadata: Title as above, Author "Curated by Paata Ivanisvili", Creator and Producer empty. The PDF md5 changes with every
  build (creation date); the value above is that of the copied file.
- No PDF or third-party source is stored in the paper directory. Scratch work: `/tmp/umd-work` (the exact-t rerun).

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
  R_t at exact t ‡); §7.1 numerical evidence for Conjecture 1.3, mechanism and obstacle (heuristic).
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
| m4: MILP exactness verified only on a sample | §1.4 ("exact certificates only where checked in exact arithmetic"); Table 1 ("floating-point solver output"; "7 partitions … checked in exact integer arithmetic") | yes |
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
λ ≤ 1/6 and the 2n²λ² error for λ ≤ min{1/6, 1/(2n)} ∗; the slab-fraction remark (≥ 0.8165 for n ≤ 200) ∗; the FPL evidence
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
| Conjecture 1.3, Problems 1.2, 9.1, §9 | open |

## Flagged items for the auditors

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
