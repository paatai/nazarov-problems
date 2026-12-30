Curated by Paata Ivanisvili

**30 December 2026, 05:42 PT: later preprints.** Abstract, and end of Section 10: dated note that Problem 5 (S. Shao, arXiv:2612.41854) is answered positively in every dimension n ≥ 3 by an unrefereed preprint (sheets N112, N113). One reference added; no theorem and no proof changed. `main.tex` md5 6b712558d7fdcdfe3a48ebc99d8fa903 (before: 91a61c72b321cd756d1ef8d089e40470), `main.pdf` 46 pages (before: 45).

**29 December 2026, 18:40 PT: the repository of the texts of A. Vázquez is no longer public.** The words "(no longer public on 29 December 2026)" were added to the entries [Vaz1], [Vaz2] of the bibliography. No theorem, proof or number of a statement changed, and the new words were not read by the paper auditors. `main.tex` md5 `91a61c72b321cd756d1ef8d089e40470`, `main.pdf` md5 `553e560e614667e6553d558183b4e452`, 45 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes. The text before: `main.tex` md5 `4fda81a631b5e5ae8ce5354bb73ea82b`, `main.pdf` md5 `7cb312556910bb9bf8c32214dfdafb90`. Other md5 sums in this file are older.

**22 December 2026, 17:16 PT: dimension 13.** Preamble (macros `\settledfive`, `\openfive`; they are used in the abstract and in Section 10); end of the note in Section 10; new reference [N112]. Problem 5 is settled for 5 ≤ n ≤ 13 and for n ≥ n₀, open for n = 3, 4 and 14 ≤ n < n₀; for n = 13 the paper refers to the sheet N112 (`targets/busemann-petty-5-linear/AUDIT.md`, part A6). No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 4fda81a631b5e5ae8ce5354bb73ea82b, `main.pdf` md5 7cb312556910bb9bf8c32214dfdafb90, 45 pages (other md5 sums in this file are older).

**22 December 2026, 16:50 PT: credits to earlier texts, and the present dimensions.** Abstract; Section 10, paragraph "The problem" and end of the note. Problem 5 is settled for 5 ≤ n ≤ 12 and for n ≥ n₀, open for n = 3, 4 and 13 ≤ n < n₀ (macros `\settledfive`, `\openfive` in the preamble). The theorems of the two companion papers named in the note had been stated before in unrefereed texts of A. Vázquez (14 December 2026; not checked by this project); the main theorem of this paper, Theorem H, is of 10 December. New references [Iv26c], [Vaz1], [Vaz2]. No theorem, proof or number of a statement changed; the version number is unchanged; not read by the paper auditors. `main.tex` md5 c030c12d3329ffe9996adbff2cd8bc03, `main.pdf` md5 477fad0d4128ca4823b186fc81e907a0, 45 pages (other md5 sums in this file belong to earlier versions).

**22 December 2026, 15:15 PT: outdated status sentences corrected.** Abstract; Section 10, paragraph "The problem" and the end of the note (Problem 5 is settled for all n ≥ n₀, open for 3 ≤ n < n₀); reference [Iv26b]. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 1477964d56eea459edef2be824ebd8b7, `main.pdf` md5 a113ca44b0cfb095fd6715ea8c1a7514, 45 pages (other md5 sums in this file are older).

## Version 5.1 (02:15 PT, 22 December 2026): bodies of revolution are settled in every dimension; the paper stays FINAL

Section 10 and three other places called the problem open, or not decided, for bodies of revolution in ℝ³ and in odd dimensions n ≥ 5. It has been settled since for all bodies of revolution, n ≥ 3, with a positive answer (`paper/busemann-petty-revolution`, Theorem 2; sheet N112, item (viii)). Changed: a sentence in the abstract, Remark 2.11, the end of Section 5.2, four paragraphs of Section 10; a dated note at the end of Section 10; reference [Iv26] added. For bodies without symmetry the problem is still open, and the paper says so.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 5.1".
Acknowledgments: standard acknowledgment sentence.
45 pages. `main.tex` md5 `fbe0ab7f55044d07a8d84ed1604d1569`, `main.pdf` md5 `10bebb7a375ed2d352cc36c9a687d4d6`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `2b7a62ef2be6506523cec196be4fc349`, `main.pdf` md5 `5e6820a74f7eb5ae6940fd307481d693`; its record follows.

## Version 5: FINAL (2026-12-10 16:34 UTC) — both v5 auditors confirmed revision 1 (PASS, PASS)

Audit 2 confirmation (`AUDIT_paper_2_v5.md`): PASS — R1–R4 word for word; the other auditor's credit changes correct; the seven replacements reproduce `main.tex` byte
for byte; `main.pdf` reproduced byte for byte. Audit 1 confirmation (`AUDIT_paper_1_v5.md`): PASS — R1–R3 exact; the numerical changes match an instrumented rerun of
r4_checks.py (283 and 287 polygons; largest ratio 0.927). Final files: `main.tex` md5 `2b7a62ef2be6506523cec196be4fc349`, `main.pdf` md5 `5e6820a74f7eb5ae6940fd307481d693`,
45 pages. Title: 'The fifth Busemann–Petty problem: faces of solutions, and a positive answer for bodies of revolution in even dimensions'.

## Version 5, revision 1 (coordinator, 2026-12-10 16:25 UTC) (confirmed)

Both v5 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v5.md`: R1–R3, credits; audit 2 `AUDIT_paper_2_v5.md`: R1–R4, numerics); no mathematical error (§8
re-derived line by line; the † removal from Lemma 7.3 justified). Revision 1 = 7 exact replacements: credits — Lemma 8.3's proof is the blind reconstruction's (with
Lemma 8.2(b) replacing a mean value inequality) (a1 R1); Lemma 6.5 (lem:intform) added to the lemmas used for Theorem 6.7 with k = 1 (a1 R2); 'checked the numerics
of the write-up' (a1 R3); §9.10 polygon descriptions and printed bounds (a2 R1–R3); §11 'four scripts' (a2 R4). `main.tex` md5 `2b7a62ef2be6506523cec196be4fc349`;
`main.pdf` md5 `5e6820a74f7eb5ae6940fd307481d693`, 45 pages; four pdflatex passes in `/tmp/bp5_v5_rev1_162355`: 0 errors, 0 warnings, 0 overfull or underfull boxes,
no '??'.

## Version 5

Status: **VERSION 5: WRITTEN 2026-12-10 (started 15:34, finished about 15:58 UTC), NOT YET AUDITED.** It supersedes version 4 FINAL
(record below, unchanged) as the current version.

- `main.tex` md5 `2f9adb5f0206ed7afa21ea501c9e490f` (245,898 bytes, 1452 lines).
- `main.pdf` md5 `298a4a07b5e04e514bd9727b8ab0da37` (713,284 bytes), **45 pages**.
- Title, **changed**: "The fifth Busemann--Petty problem: faces of solutions, and a positive answer for bodies of revolution in even
  dimensions" (v4: "... in even dimensions at least six"); same string in `pdftitle`. Author line
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}`; the acknowledgment sentence
  the prescribed acknowledgment sentence occurs once (in `main.tex` and in the PDF text); no other company, product or tool
  names, no e-mail addresses, affiliations or URLs in `main.tex` (a grep over `main.tex` and the nine new code files finds none).
- Base: version 4 FINAL (`main.tex` md5 `c1c14d99784884c5e6d1a36a5f6b6eda`, `main.pdf` md5 `6709cbc4092937bf2e577fa73c372658`, 39 pp.),
  edited in place. Drafts in `/tmp/bp5v5-drafts/` (`main_v4_base.tex`, `main_v5_draft1.tex` … `main_v5_draft4.tex`, `newsec.tex`,
  `main_v5_final.tex`).
- No git write command was run. Nothing under `targets/`, no `AUDIT_paper_*.md` and no audit code folder was touched. Following the owner
  directive in `targets/ROLES.md`, no constant was chased (every estimate uses only the existence of a constant), and no new computation was
  run; the only computations are reruns of existing scripts copied into `code/`.

### Sources (all in `targets/busemann-petty-5-8/` unless noted, read only; md5s rechecked at the end)

| file | md5 | role |
|---|---|---|
| `constructor_E.md` | `7ed52da2daa438332d65ff269c6c62e6` | fifth write-up: Lemmas G1, G2 (with closedness and monotonicity of normals), Lemmas 3.1–3.3, E2 (n = 4 ends), E1 (n = 4 interior, h ∈ C¹), E3 (n = 4 theorem), E4, E5 |
| `audit_hostile_E.md` | `e4dc92cd63c302b248fa730c0c67fe14` | fifth-pass hostile audit: no fatal/serious/moderate error; E2, E3, E4, E5 VALID, E1 VALID WITH FIXES; fixes F1–F4 (presentation); literature search; E3, E4 NEW AS FAR AS WE CAN TELL, G1, G2 KNOWN |
| `blind_statements_E.md` | `01231a9d892dec9984e2d1d8267a0098` | statements R1 (ends), R2 (interior), R3 (n = 4 theorem), R4 (planar: (a) inequality for ρ′(ψ±), (b) local Lipschitz constant), with cautions |
| `blind_reconstruction_E.md` | `9127936d9e338a4d2bf458e59ed7f167` | fifth-pass blind reconstruction: R1–R4 PROVED, no extra hypothesis, only h ∈ C¹; exact formula ρ′(ψ±) = −ρ tan(β± − ψ) |
| `AUDIT.md` | `f3d3edd772fe5b485aba3bf5e247c31e` | coordinator record |
| `NOTE.md` | `0810d708a23305308d574587bd08f5f8` | problem note |
| `targets/ROLES.md` | `75d172d33b685f923181b853a76e43d5` | roles and owner directive (constants, no new computations) |

### Changes (new §8 "Dimension four"; old §8 Numerical → §9, old §9 Open problems → §10, old §10 Computations → §11)

1. **New §8 "Dimension four"** (`sec:dimfour`), with full proofs. Mapping:

   | source | paper | checked by |
   |---|---|---|
   | closedness of normal cones (write-up), blind Lemma 1.1(b) | Lemma 8.1(a) (upper semicontinuity) | both passes |
   | monotonicity at a radial normal (blind Lemma 1.3; write-up: general monotonicity) | Lemma 8.1(b), blind proof (u = ψ₀ − β, v = ψ − ψ₀, sin u sin v ≤ 0), plus the support-point form used in Step 4 of Thm 8.9 | both passes |
   | G1 / R4(a), exact form from the blind | Lemma 8.2(a) ρ′(ψ±) = −ρ tan(β± − ψ), write-up's proof via the gauge and [Sch14, Thm 1.7.2]; (b) Lipschitz bound | both passes |
   | G2 / R4(b), with hostile F3 | Lemma 8.3 (for ψ₀ ∈ B(ψ₀): (a) two-sided, (b) one-sided; angles kept below π/4); remark that a corner side keeps Lip ≥ \|ρ′(ψ₀−)\| > 0 | both passes |
   | Lemma lem:R4, non-ridge | §8.2: equation (8.4), B(π/2) = {π/2} | both passes (via Lemma 3.8) |
   | write-up Lemmas 3.1–3.3, with hostile F1 | Lemma 8.5(a)–(c), one constant C for both base points and both sides | both passes |
   | E2 / R1 | Theorem 8.6, blind's proof (σ located through Lemma 8.5(a), Λ_e from Lemma 8.3(a)); Remark 8.7 | both passes |
   | write-up Remark 2 (pole), with hostile F2 | Remark 8.8 (†): B(0) = {0}; the dropped closing sentence (needs h′(0+) = 0) stays out | hostile only |
   | E1 / R2, with F1 | Theorem 8.9, write-up's five steps (transfer of sides, tangency, no corner on the side of accumulation, one-sided comparison, Gronwall), Lemma 8.1(b) in Step 4; Remark 8.10 (corner on the other side, a = π/4, Zamfirescu) | both passes |
   | E3 / R3 | Theorem H for n = 4: proof in §8.5 and dependency sentence | both passes |
   | E4, E5 | Corollary 8.11: (a) Lemma F, (b) Lemma N₄ of earlier versions | hostile (statements via E3: both) |
   | v4 Prop. 7.15 and Theorem H(b) | **removed**; Remark 8.12 says what they were and why they are special cases | — |

2. **§1.** Title and abstract (main result for every even n ≥ 4; the local ℝ⁴ statements are now "first cases"; the ℝ⁴ method in one
   sentence, including the exact formula). Paragraph after Theorem C: Lemma F is now Corollary 8.11(a). Theorem G paragraph: "would cross
   … Theorem H below excludes this". **Theorem H** restated: "Let n ≥ 4 be even … Then K = E_{R,Z}" (no parts (a), (b), no †); the
   paragraph after it describes the n ≥ 6 method (v4) and the n = 4 method (G1, G2, non-ridge, Theorems 8.6 and 8.9), and what H contains.
   "Results added in version 4": the blind's view is "the case n ≥ 6 of Theorem H" and "Theorem 7.12 for n = 4 under h ∈ C²"; v4's
   Proposition 7.15 / Theorem H(b) are said to be superseded and removed; the † list is now Lemmas 7.9–7.11 and the converse in
   Cor. 7.6(c), and says that Lemma 7.3 has been rechecked by the fifth-pass hostile audit and reproved by its blind reconstruction.
   "Novelty … version 4": "the case n ≥ 6 of Theorem H". New paragraphs **"Results added in version 5"** (both passes, what each verified,
   F1–F4 and where they went, what is adopted from the blind, † only on Remark 8.8, reruns) and **"Novelty of the results added in
   version 5"** (n = 4 case of Theorem H, hence Theorem H, NEW AS FAR AS WE CAN TELL on the basis of the hostile literature search;
   Theorems 8.6, 8.9 new as stated, methods standard in spirit; Lemmas 8.1–8.3 classical convex analysis, new only in their use).
   Organization updated.
3. **§§3, 5.** Remark 3.13(3) (rem:stops): flat perturbations are excluded by Theorem H, whose proof is not local (Corollary 8.11).
   Remark 5.15 (rem:rigid): the reference "(§open)" replaced by the multiplier facts with a pointer to Proposition D. All "Theorem H(a)"
   references → "Theorem H" or "the case n ≥ 6 of Theorem H" (§§1, 5, 7).
4. **§7.** Intro: "we prove Theorem H for n ≥ 6; the case n = 4 is treated in §8". **† removed from Lemma 7.3** (same-angle comparison).
   "Proof of Theorem H for n ≥ 6". Old §7.6 "Dimension four" (Prop. 7.15, proof of Theorem H(b), closing paragraph) deleted.
5. **§9.10 "Dimension four"** (new, \numerical): numbers from the five stored outputs below; the test bodies are not solutions, and the
   uniqueness theorems were not tested.
6. **§10.** Lemma F block and paragraph replaced by "Bodies of revolution in ℝ⁴" (Lemmas F and N₄ now hold, Corollary 8.11; the
   linearized rigidity, Remark 5.15). "Accumulating crossings in ℝ⁴" with **Lemma N₄ removed**. "Higher dimensions": Theorem H. "Odd
   dimensions": §§7 and 8 use (7.5) and (8.4). "The problem": settled for bodies of revolution in every even n ≥ 4; open for bodies not of
   revolution, and for bodies of revolution in ℝ³ and odd n ≥ 5 beyond the Radon case. The theorem environments `lemmaF`, `lemmaN` are
   removed from the preamble.
7. **§11.** Intro sentence (fifth-pass labels), three new list items, rerun paragraph with the times below.

### Code (9 new files in `code/`, copied with `cp -p`, `cmp`-identical to the sources; every file < 1 MB; folder now 120 files)

| file | bytes | md5 | origin |
|---|---|---|---|
| `check_E.py` | 7083 | `9ca2f1bcbfb2419ea8e5e832e0a633b0` | `code_E/` (fifth pass) |
| `check_E.txt` | 1470 | `e77cc6f0686d2882124b25b7d9100c02` | `code_E/` |
| `ell_e_examples.py` | 7489 | `c042375bfbf3937409fd6f7a07652a66` | `code_hostile_E/` (fifth-pass hostile audit) |
| `ell_e_examples.txt` | 1547 | `7c21d69b9fb20f26e862ba156658f1ce` | `code_hostile_E/` |
| `polygons_G1_mon_L.py` | 7588 | `bae5a6e46cd1657a2403d7942cfa83fa` | `code_hostile_E/` |
| `polygons_G1_mon_L.txt` | 310 | `c589820a13f0bdad366afa8a7e04fd33` | `code_hostile_E/` |
| `r4_checks.py` | 9727 | `c692c508d716653661fe61a8380ca0e6` | `code_blind_E/` (fifth-pass blind reconstruction) |
| `r4_checks_seed5.txt` | 500 | `a200efd06a5cd886cf403524979bed76` | `code_blind_E/` (argument `5`) |
| `r4_checks_seed6.txt` | 501 | `baa9edccef1a38a393177e055e641cab` | `code_blind_E/` (argument `6`) |

Reruns: each script from a fresh copy in its own directory under `/tmp/bp5v5-run/`, `python3 -B`, `OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1`,
`timeout 900`, at most three runs at a time. All five outputs agree byte for byte with the stored ones; the two stored `r4_checks_seed*.txt`
end with four lines from the shell's `time` (a blank line, `real`, `user`, `sys`), and the comparison excludes those lines. All scripts
print to stdout and write no files; exit codes 0, stderr empty. Wall times (s, from file timestamps): `ell_e_examples` 0.7, `check_E` 1.2,
`polygons_G1_mon_L` 2.3, `r4_checks 5` 168.4, `r4_checks 6` 170.6 (stored runs: 3m0.9s and 3m4.6s).

### Build

Four pdflatex passes in a fresh `/tmp/bp5v5-final2/`: 0 errors, 0 warnings (the only log line containing "warning" is the `infwarerr`
package banner), 0 overfull and 0 underfull boxes, no undefined references, no "??" in the PDF text. Only `main.pdf` was copied back.

### Items for the auditors

1. **Routes.** Theorem 8.6 follows the blind's proof; Lemmas 8.2, 8.3, 8.5 and Theorem 8.9 follow the write-up (with F1, F3) but use the
   blind's Lemma 8.1(b) instead of the write-up's general monotonicity. Please re-derive Lemma 8.1(b) (support-point form), Step 1 (transfer
   of sides, mean value theorem) and Steps 4–5 of Theorem 8.9 (σ(γ) ≥ a, the choice of x after x₀ and C), and steps (ii)–(iv) of Theorem 8.6
   (c₀ independent of y; the order of choices of ε and C_*).
2. **Marks.** † only on Remark 8.8 (pole; hostile only). † removed from Lemma 7.3 because the fifth-pass hostile audit rechecked it and
   the fifth-pass blind reconstruction reproved its local form; please confirm. Lemmas 7.9–7.11 and the converse in Cor. 7.6(c) keep †.
3. **F1–F4.** F1: one constant in Lemma 8.5(c) (s₀); F2: Remark 8.8 omits the write-up's closing sentence; F3: angles < π/4 in Lemma 8.3;
   F4: the novelty paragraph relies on the hostile literature search. Please check each is reflected.
4. **Removed v4 statements.** Proposition 7.15, Theorem H(b), Lemma F and Lemma N₄ (open) are removed; Remark 8.12 and Corollary 8.11 record
   them. A grep finds no surviving reference to `prop:n4`, `thmH}(a)`, `thmH}(b)`, `lemmaF`, `lemmaN`.
5. **Title and claims.** "a positive answer for bodies of revolution in even dimensions" covers n = 4 and all even n ≥ 6; the abstract
   and §10 say the problem stays open for bodies not of revolution, in ℝ³ and in odd n ≥ 5. Please check that this is not overstated.
6. **Novelty.** "NEW AS FAR AS WE CAN TELL" for Theorem H rests on the fifth-pass hostile search (arXiv queries, works citing [ANRY21],
   [MSY25]); Lemmas 8.1–8.3 are credited as classical.

## Version 4: FINAL (2026-12-10 15:20 UTC) — both v4 auditors confirmed revision 1 (PASS, PASS)

Audit 2 confirmation (`AUDIT_paper_2_v4.md`): PASS — fix 2 verbatim, 1 and 3 in substance; the merged polygon sentence agrees with test_D1.txt (299 tested, 6–59 points,
5–37 vertices, one skipped, 5980 arcs); the seven replacements reproduce `main.tex` byte for byte. Audit 1 confirmation (`AUDIT_paper_1_v4.md`): PASS — R1, R2, R3, R5,
R6 exact, R4 and R7 in substance; a same-seed rerun of test_D1.py reproduces the stored output; with the stored date the build is byte-identical. Final files:
`main.tex` md5 `c1c14d99784884c5e6d1a36a5f6b6eda`, `main.pdf` md5 `6709cbc4092937bf2e577fa73c372658`, 39 pages. Title: 'The fifth Busemann–Petty problem: faces of
solutions, and a positive answer for bodies of revolution in even dimensions at least six'.

## Version 4, revision 1 (coordinator, 2026-12-10 15:15 UTC) (confirmed)

Both v4 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v4.md`: R1–R7, wording only; §7 checked line by line, n ≥ 6 enters only in the two absorptions; audit 2
`AUDIT_paper_2_v4.md`: 3 fixes); no mathematical error. Revision 1 = 7 exact replacements: Remark 7.14 'At the polar normal' and 'windows of radius ν about a and about
π/2 − a' (a1 R1, R2); abstract: 'after a linear map that takes the ellipsoid to the ball, … agrees with that of the ball to order k' (a1 R3) and the ℝ⁴ sentence with
'near which and near whose mirror images the support function is twice continuously differentiable' (a2 #2; a1 R4 in substance); introduction: 'an interior
accumulation point a if h is twice continuously differentiable near a and near π/2 − a' (a1 R5 = a2 #3); §9 'after the normalization R = Z = 1' (a1 R6); §8.9
'299 random convex polygons near the unit circle (convex hulls of 6 to 59 random points, with 5 to 37 vertices; one further sample … discarded)' (a1 R7 and a2 #1
merged). `main.tex` md5 `c1c14d99784884c5e6d1a36a5f6b6eda`; `main.pdf` md5 `6709cbc4092937bf2e577fa73c372658`, 39 pages; four pdflatex passes in
`/tmp/bp5_v4_rev1_151418`: 0 errors, 0 warnings, 0 overfull or underfull boxes, no '??'.

# STATUS — paper/busemann-petty-5

## Version 4

Status: **VERSION 4: WRITTEN 2026-12-10 (finished about 14:45 UTC), NOT YET AUDITED.** It supersedes version 3 FINAL (record below,
unchanged) as the current version.

- `main.tex` md5 `e6e9db53a299e2647c5aa483623dec59` (215,395 bytes, 1292 lines).
- `main.pdf` md5 `6301dab084953912c80ff21d0a3fcf83` (669,028 bytes), **39 pages**.
- Title, **changed**: "The fifth Busemann--Petty problem: faces of solutions, and a positive answer for bodies of revolution in even
  dimensions at least six" (v3: "... faces of solutions and bodies of revolution"); same string in `pdftitle`. Author line
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}`; the acknowledgment sentence
  the prescribed acknowledgment sentence occurs once; no other company, product or tool names, no e-mail addresses,
  affiliations or URLs.
- Base: version 3 FINAL (`main.tex` md5 `40a070407ec73e5c3b1cfec6ce112370`, `main.pdf` md5 `f0753e041451d3beea1bf757e26a00be`, 33 pp.),
  edited in place. Drafts were saved in `/tmp/bp5v4-drafts/` (`main_v4_draft1.tex` … `main_v4_draft5.tex`, `newsec.tex`).
- No git write command was run. Nothing under `targets/`, no `AUDIT_paper_*.md` and no audit code folder was touched. Following the owner
  directive in `targets/ROLES.md`, no constant was chased or re-derived (results are stated with constants that merely exist), and no new
  computation was run; the only computations are reruns of existing scripts copied into `code/`.

### Sources (all in `targets/busemann-petty-5-8/` unless noted, read only; md5s rechecked at the end)

| file | md5 | role |
|---|---|---|
| `constructor_D.md` | `2705345a0db095c00d148963433bf00c` | fourth write-up: D1 (same-arc crossing lemma), D1′ (accumulation set), D2 (interior), D3 (ends), D4 (even n ≥ 6) |
| `audit_hostile_D.md` | `dce7f2bf4b830523195174d95514ceae` | fourth-pass hostile audit: VALID WITH FIXES; no fatal/serious/moderate error; minor fixes F1–F7; literature search |
| `blind_statements_D.md` | `d959072006e3f47828153a0edd5775bd` | statements R1–R6 given to the blind pass (R2 = D1′ in the write-up's uncorrected form), with cautions |
| `blind_reconstruction_D.md` | `fcc16f9762d0cb5016fa674d0e4a48d8` | fourth-pass blind reconstruction (level 1): R1–R6 PROVED, sharpness of the constant 2; R6⁺ (n = 4 ends) |
| `AUDIT.md` | `8dac21a90bc3e73a831c5b1d8277a0fa` | coordinator record |
| `NOTE.md` | `5c89609e0b26d0274ea18dc84e322ed9` | problem note |
| `targets/ROLES.md` | `75d172d33b685f923181b853a76e43d5` | roles and owner directive (constants, no new computations) |

### Changes (new §7; old §7 Numerical → §8, old §8 Open problems → §9, old §9 Computations → §10)

1. **New §7 "Accumulating crossings"** (`sec:accumulating`). The main proofs follow the blind reconstruction's route; the write-up's route is
   described in Remarks 7.2(2) and 7.14, with credit. Mapping:

   | source | paper | checked by |
   |---|---|---|
   | D1 / R1 (same-arc crossing lemma, constant 2) | Lemma 7.1, blind proof (via conv(M ∪ B²) and Lemma 6.1) | both passes (statement) |
   | blind: constant 2 attained; write-up's proof of D1 | Remark 7.2: (1) sharpness, with the square example ‡; (2) write-up's route | (1) ‡ new in paper; (2) hostile |
   | blind: same-angle comparison 0 ≤ h − ρ ≤ Λ\|h′\|/h ([Sch14, Thm 1.7.2]) | Lemma 7.3 | † (blind only) |
   | v3 Prop. 6.13 (accumulation point and its reflection) | Proposition 7.4, equation (7.5) now numbered, "converse not proved" removed | now unmarked: rechecked by hostile D, reproved by blind D |
   | D1′ / R2, corrected per hostile F1 | Corollary 7.6: (a) Σ closed, same for ρ − 1, Σ = ∅ ⟺ finitely many sign changes; (b) interior symmetry and jets; (c) 0 ∈ Σ ⟹ π/2 ∈ Σ, and † the converse (blind only) | both passes, except † converse |
   | blind: causal Taylor form, reflected windows, polar estimate | Lemmas 7.9, 7.10, 7.11 (with (7.7) for χ = h − 1 and (7.8), the mean value constant (n−1)ρ_max^{n−2} replacing the false 2(n−1) of F2) | † (blind only) |
   | D2 / R3 | Theorem 7.12 (interior; single absorption with C_* x^{2k−2}) | both passes (statement) |
   | D3 / R4 | Theorem 7.13 (ends; m(ε) ≤ C_* ε^{2k−2} m(ε)) | both passes (statement) |
   | write-up's route for D2, D3; hostile F2–F6 | Remark 7.14 (i)–(v) | hostile |
   | D4 / R5 | Theorem H(a) in §1, proof after Theorem 7.13, followed by the dependency list (hostile F7) | both passes (statement) |
   | R6 (n = 4 interior, h ∈ C²) | Proposition 7.15(a), stated locally (h C² near a and near π/2 − a) | both passes (statement) |
   | R6⁺ (n = 4 ends, ρ′ Lipschitz) | Proposition 7.15(b), Theorem H(b) | † (blind only) |

2. **§1.** Title and abstract (main result: every solution of revolution in even n ≥ 6 is an ellipsoid, no regularity; the two planar facts;
   the n = 4 statement). New **Theorem H** with a paragraph on the method. **Theorem E(c)** is now unconditional for even n ≥ 6 (v3: h
   real-analytic); **E(d)** "or if n is even and n ≤ 122" → "or if n is even", and its trailing † sentence is removed. "Results added in
   version 3" revised: lists the v3 † items that are removed, and says Proposition 7.4 is rechecked. New paragraphs "Results added in
   version 4" (both passes, what each verified, F1–F7, adopted route, † list) and "Novelty of the results added in version 4" (Theorem H(a)
   NEW AS FAR AS WE CAN TELL, from the hostile literature search, which found only local results near the ball; Theorems 7.12, 7.13 and
   Cor. 7.6 new as stated, method standard in spirit; Lemma 7.1 new as stated, possibly folklore). Organization updated.
3. **§5.** The (5.7)/(ellcond) paragraph: (5.7) holds for every solution in even n ≥ 6 (Theorem H(a)); the free-data paragraph and the
   paragraph after Theorem 5.19 (Radon) updated; proof of Theorem E: (c) is Theorem H(a).
4. **§6.** Remark 6.8(2) updated. **Removed (superseded by Theorem H):** Corollary 6.11 (Lemma M₆ under finitely many crossings, †),
   subsection "Where the crossings of a counterexample lie" with Proposition 6.12 (end signs, †), Remark 6.14 (C^∞ meridians, †),
   Proposition 6.15 (Lemma N₆ ⟹ Lemma M₆, †) and the ‡ sentence on n ≥ 8. Proposition 6.13 moved to §7 as Proposition 7.4.
5. **§8.9 "Accumulating crossings"** (new, \numerical): numbers from the nine stored outputs listed below.
6. **§9.** Lemma F paragraph (n = 4: by Prop. 7.15, † ends, Lemma F holds if h ∈ C²(0, π/2); it follows from Lemma N₄). "Higher
   dimensions": even n ≥ 6 settled; (ellcond) open for odd n ≥ 5. **Lemma M₆ (open) removed** (now proved). "Accumulating crossings in
   R⁴" with **Lemma N₄** (open; v3's Lemma N_n for n ≥ 6 is now Theorem 7.12; Zamfirescu; ends without regularity; the blind's unchecked
   C¹ sketch is mentioned at the end of §7.6). "Odd dimensions": the method of §7 also fails (uses (7.5)). "The problem": open for bodies
   not of revolution; for bodies of revolution open in R⁴ without extra regularity, in R³, and for odd n ≥ 5 beyond the Radon case.
7. **§10.** Intro sentence and five new list items; rerun paragraph with the times below. `\raggedbottom` moved from before §10 into the
   preamble (layout only; it removed an underfull page).

### Code (17 new files in `code/`, copied with `cp -p`, `cmp`-identical to the sources; every file < 1 MB; folder now 111 files)

| file | bytes | md5 | origin |
|---|---|---|---|
| `test_D1.py` | 1972 | `c4b081ac8cb04d673e1c6b0629b18058` | `code_D/` (fourth pass) |
| `test_D1.txt` | 118 | `6c408717b14284850eecdfa8fec3cd39` | `code_D/` |
| `exact_D1.py` | 14065 | `3e0946511ec297a2f35d4570a530d42f` | `code_hostile_D/` (fourth-pass hostile audit) |
| `exact_D1.txt` | 2624 | `6a680b2f22fb70d55b05c41bc8f7c7ff` | `code_hostile_D/` |
| `check_D3_operators.py` | 4307 | `e48a422e6ee0359a431cff62f9e40432` | `code_hostile_D/` |
| `check_D3_operators.txt` | 1297 | `eff1445adb7463a88620fd6acfd371b8` | `code_hostile_D/` |
| `check_legendre.py` | 7662 | `80a656392ddcb9e930d0637202931ff4` | `code_hostile_D/` |
| `check_legendre.txt` | 2493 | `b3a9793604f48b170de0f758c568b50b` | `code_hostile_D/` |
| `test_r1_polygons.py` | 10033 | `fda09dc03e0821253c73862f150a4f13` | `code_blind_D/` (fourth-pass blind reconstruction) |
| `test_r1_polygons_seed11.txt` | 1306 | `293c8a6c1e422fd38571d6df30631d8c` | `code_blind_D/` (arguments `4000 11`) |
| `test_r1_polygons_seed12.txt` | 1178 | `554f0ac79961c6a10ed22a784c6b1351` | `code_blind_D/` (arguments `4000 12`) |
| `test_lemma_L.py` | 4646 | `5648221deb801fe96121f5615b56fced` | `code_blind_D/` (imports `test_r1_polygons.py`) |
| `test_lemma_L.txt` | 193 | `1785db3403342feec29c05f2446bc6bf` | `code_blind_D/` |
| `check_conventions.py` | 1154 | `157298087423283b4996b80c1cceff74` | `code_blind_D/` |
| `check_conventions.txt` | 266 | `3c8a4cea094ba4f9e8950c655921fea2` | `code_blind_D/` |
| `check_normalization.py` | 596 | `96b6166907e70674f5b34b065c5f0a7c` | `code_blind_D/` |
| `check_normalization.txt` | 84 | `300e23cff936068784d7858746282e52` | `code_blind_D/` |

Reruns: each script from a fresh copy in its own directory under `/tmp/bp5v4-run2/`, `python3 -B`, `OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1`,
`timeout 900`, at most three runs at a time. All nine outputs are byte-identical to the stored ones (`exact_D1`, `check_D3_operators`,
`check_legendre` write their own `.txt`; for the other five the stored file is the printed output); exit codes 0, stderr empty. Wall
times (s): `check_conventions` 0.2, `check_normalization` 0.4, `check_D3_operators` 1.4, `check_legendre` 4.8, `test_lemma_L` 10.9,
`test_D1` 11.5, `test_r1_polygons 4000 11` 23.7, `test_r1_polygons 4000 12` 23.9, `exact_D1` 38.8 (sum 115.6). An earlier identical
round in `/tmp/bp5v4-run/` gave the same outputs.

### Build

Four pdflatex passes in a fresh `/tmp/bp5v4-final/`: 0 errors, 0 warnings (the only log line containing "warning" is the `infwarerr`
package banner), 0 overfull and 0 underfull boxes, no undefined references, no "??" in the PDF text. Only `main.pdf` was copied back.

### Items for the auditors

1. **Route.** The proofs of Lemma 7.1, Theorems 7.12, 7.13, H(a) and Proposition 7.15(a) are the blind reconstruction's; as written they
   were checked only by their author and by the writer. The hostile audit checked the statements and the write-up's route (Remarks 7.2(2),
   7.14), not these proofs. Please re-derive Lemmas 7.3, 7.9–7.11 (†) and the absorption steps in Theorems 7.12 and 7.13, in particular
   the polar estimate (q and q/γ) and the order of choices of the window and the constants.
2. **Marks.** † on Lemmas 7.3, 7.9, 7.10, 7.11, the converse in Cor. 7.6(c), Prop. 7.15(b) and Theorem H(b); Proposition 7.4 is now
   unmarked (it was † in v3); Proposition 7.15(a) is unmarked although stated locally, which is slightly more than R6 (h ∈ C²(0, π/2));
   the proof is local. Please confirm these choices.
3. **‡** The square example in Remark 7.2(1) (new in the paper, checked by hand): M = [−9/10, 9/10]², U = (3/10, 127/100).
4. **F2.** The write-up's constant 2(n−1) is false for even n ≥ 10 (`check_legendre.txt`); the paper uses only the existence of a
   constant ((7.8)); Remark 7.14(i) records the hostile fix.
5. **Removed v3 statements** (§6 and §9 items in change 4 and 6) and the revised Theorem E(c), (d); please check that no surviving sentence
   still depends on them (a grep for the removed labels finds none).
6. **Novelty** of Theorem H(a) rests on the hostile literature search of the fourth pass; no new search was made. The title now announces
   the positive answer for bodies of revolution in even n ≥ 6; please check that it is not overstated.

# **VERSION 3 FINAL** (2026-12-10 11:56 UTC): both v3 paper audits confirmed revision 1 (PASS, PASS); `main.tex` md5 `40a070407ec73e5c3b1cfec6ce112370`,
# `main.pdf` md5 `f0753e041451d3beea1bf757e26a00be`, 33 pages; main.pdf committed.

## Version 3, revision 1 (coordinator, 2026-12-10 11:50 UTC) — confirmed by both v3 auditors (PASS, PASS)

Both v3 paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1_v3.md`: R1–R3; audit 2 `AUDIT_paper_2_v3.md`: R1–R2); no mathematical error. Revision 1 = 4 exact
replacements (each Old occurred once), merging the two audits:
- audit 1 R1a + R1b (covers audit 2 R2): DHH14 has been published → key and label DHH17 (Discrete Comput. Geom. 58 (2017), no. 1, 1–29;
  doi:10.1007/s00454-017-9869-8; arXiv:1412.0371), entry moved after DHH16; `\cite{DHH14,DHH16}` → `\cite{DHH16,DHH17}`;
- audit 1 R2 (credit): the novelty paragraph now quotes the footnote in §1.3 of [DHH16] ('is implied by bounding the number of common supporting tangents')
  as a finiteness form of one of the two inequalities of the crossing lemma;
- audit 1 R3 (covers audit 2 R1, same sentence; audit 1's wording): §8 'what is missing for smooth solutions to have, as in $\R^4$, contact of infinite order
  with $E_{R,Z}$ at the pole and the equator (Corollary~\ref{cor:contact}) are the $k-1$ moment identities'.
Optional suggestions not applied. `main.tex` md5 `40a070407ec73e5c3b1cfec6ce112370`; `main.pdf` md5 `f0753e041451d3beea1bf757e26a00be`, 33 pages; four pdflatex
passes in `/tmp/bp5_v3_rev1_115005`: 0 errors, 0 warnings, 0 overfull or underfull boxes, no undefined references, no '??'.

## Version 3

Status: **VERSION 3: WRITTEN 2026-12-10 (about 10:00–11:20 UTC), NOT YET AUDITED.** It supersedes version 2 (record below, unchanged) as the
current version.

- `main.tex` md5 `25c735cede74511b052c06ce73df7c30` (178,236 bytes, 1116 lines).
- `main.pdf` md5 `cba889f22c7d7ba5952aaaf2f18e1d55` (615,645 bytes), **33 pages**.
- Title, unchanged: "The fifth Busemann--Petty problem: faces of solutions and bodies of revolution". The author line is
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, with `pdfauthor={Curated by Paata Ivanisvili}`. The acknowledgment
  sentence the prescribed acknowledgment sentence occurs once.
- Base: version 2 FINAL (`main.tex` md5 `d532c4f5f21ad5882051fa22880051ee`, `main.pdf` md5 `1c08ee832bb9f05894d79fffd4b66677`, 25 pp.), edited in place.
  Drafts were saved in `/tmp/bp5v3-drafts/`.
- No git command was run. Nothing under `targets/`, no `AUDIT_paper_*.md` and no `code_audit*/` folder was touched.

### Sources (all in `targets/busemann-petty-5-8/`, read only; md5s rechecked at the end)

| file | md5 | role |
|---|---|---|
| `constructor_C.md` | `9e42653e5ec472d2c628d9be8f7613eb` | third write-up (crossing lemma, Theorem C1, Cors 4.1–4.3, Props 4.4–4.5, Remark 4.6, §§5–8) |
| `audit_hostile_C.md` | `9178bbaf7b52fae8dd116da3f1b05484` | third-pass hostile audit: VALID WITH FIXES, only MINOR/TRIVIAL fixes F1–F8 |
| `blind_reconstruction_C.md` | `97aeb3e272a2ab830b4cc3e2dab0e0fc` | third-pass blind reconstruction: R1–R4 PROVED; R5 not reconstructed; stopped before its summary |
| `blind_statements_C.md` | `7a1262ae563e62874463e60a78b54106` | statements R1–R5 given to the blind pass (hint for R3; R5 optional) |
| `AUDIT.md` | `9cec2361c4e9595fd2855dc0bad3d332` | coordinator record |
| `NOTE.md` | `186d028122a4e9e4a17de6394eaeb96d` | problem note |

### Changes (old section numbers: §6 Numerical → §7, §7 Open problems → §8, §8 Computations → §9)

1. **New §6 "Finitely many crossings"** (`sec:crossings`). Mapping from the third write-up:

   | write-up | paper | status |
   |---|---|---|
   | §1 definitions, compactness | §6.1, facts (S1)–(S4) | both passes |
   | monotonicity of normals (write-up cited Schneider Thm 1.7.4, F1) | Lemma 6.1, the blind reconstruction's self-contained proof (its Lemma 1.1) | both passes |
   | Lemma 1.1 (crossing lemma) | Lemma 6.2 | both passes |
   | — (hostile R1, star bodies) | Remark 6.3, second half | † |
   | Lemma 1.2 (quadrant) | Lemma 6.4, stated for any two doubly symmetric bodies (hostile F8) | both passes |
   | Lemma 2.1 | Lemma 6.5 (the blind reconstruction's integrated form, no regularity of H) | both passes |
   | Lemma 2.2 (Rolle) | Lemma 6.6 (the blind reconstruction's integrated form) | both passes |
   | Theorem C1 | Theorem 6.7 (normalized), with the dichotomy | both passes |
   | remarks | Remark 6.8 (1), (2); (3) is \numerical | — |
   | Cor. 4.1 | Corollary 6.9 = Theorem G(a) | both passes |
   | Cor. 4.2 | Corollary 6.10 = Theorem G(b) | both passes |
   | Cor. 4.3 | Corollary 6.11 | † |
   | Prop. 4.4 (a)–(c), and (d) from hostile §2.9 (F2) | Proposition 6.12 (a)–(d) | † |
   | Prop. 4.5, wording F3 | Proposition 6.13 ("its reflection is an accumulation point…; the converse is not proved") | † |
   | Remark 4.6 | Remark 6.14 | † |
   | §8 Lemma N₆ ⟹ M₆, analytic open arc | Proposition 6.15 | † |
   | — | sentence after Prop. 6.15: the same proof gives r_e = 1 for even n ≥ 8 | ‡ |
   | §5 odd n, with hostile F7 example | Remark 6.16 | † |

2. **§1.** Abstract: the "determined by R, Z and k−1 moments" sentence is replaced by the finite-crossing theorem, the crossing lemma and
   the analytic corollary. Keywords: "sign changes" added. After Theorem C: smooth flat perturbations must cross infinitely often.
   **Theorem E(c)** now reads "h real-analytic on a neighbourhood of [0, π/2] ⟹ K = E_{R,Z}" (unmarked); the old content survives as a
   † last sentence. New **Theorem G** (letter F is taken by Lemma F) with a paragraph on the method. §1.4: the † list of the second pass
   now names Theorem 5.14(a); new paragraphs "Results added in version 3" and "Novelty of the results added in version 3"
   (DHH14, DHH16 cited). Organization updated.
3. **§5.** After Cor. 5.9: (5.7) holds for solutions with finitely many crossings. **Theorem 5.14**: (a) † "determined by R, Z and the
   free data"; (b) unmarked "K = E_{R,Z}", proved by Corollary 6.10, whose proof does not use (a). The paragraph after it (old
   l. 627) now says that the global count forces the free data. Proof of Theorem E updated.
4. **§7.8 "Crossings"** (new, \numerical): the floating-point and exact tests of §6.
5. **§8.** Lemma F paragraph (infinitely many crossings); "Higher dimensions" and the Lemma M₆ paragraph (old l. 786) are now
   unconditional for analytic solutions; new "Accumulating crossings" with **Lemma N_n** (open; new `lemmaN` environment) and Zamfirescu
   [Zam81]; new "Odd dimensions"; "The problem" states what remains open.
6. **§9.** Two new list items, labels (third pass) and (third-pass hostile audit), and a closing paragraph with the reruns.
   `\raggedbottom` is set before §9 (removes an underfull vbox on the page with the list; layout only).
7. **Bibliography.** Added DHH14 (arXiv:1412.0371, as in the hostile report), DHH16 (Trans. Amer. Math. Soc. 368 (2016), no. 5,
   3271–3303; doi:10.1090/tran/6437; arXiv:1307.0909, checked by a web search) and Zam81 (J. Austral. Math. Soc. Ser. A 31 (1981),
   no. 4, 456–458, checked by a web search).

### Code (`code/`, now 94 files, all < 1 MB; largest `santalo_random.json`, 27,479 bytes)

New files, copied unchanged with `cp -p`:

| file | origin | md5 | bytes |
|---|---|---|---|
| `test_signchanges.py` | `code_C/` | `e28c96350d717060b32e25185d50d69e` | 7927 |
| `test_signchanges.txt` | `code_C/` | `0be22d447cf39820ec3a60b3699637ec` | 941 |
| `test_rolle.py` | `code_C/` | `9e2d256343fc4d4b7f1a0903bba4661b` | 1981 |
| `test_rolle.txt` | `code_C/` | `7dcbe6e4f7a00f98796d9e5415052dae` | 860 |
| `test_endtoend.py` | `code_C/` | `09c1c4f2d17d70021358fdc8ab15bc0f` | 4654 |
| `test_endtoend.txt` | `code_C/` | `2ec5fd1c3a4d3d3d74ea13f0883d3cfa` | 665 |
| `exact_crossing.py` | `code_hostile_C/` | `efc66a94d8833200af706dc03ffdbf49` | 16312 |
| `exact_crossing.txt` | `code_hostile_C/` | `3ffbe4fc89da1e005fbf830a89f46c2a` | 1622 |
| `exact_disc.py` | `code_hostile_C/` | `e5779e31a85932b7f9cf6677b088448c` | 9945 |
| `exact_disc.txt` | `code_hostile_C/` | `62aa2bf0b9fea470768f17fb574e368c` | 872 |
| `exact_rolle.py` | `code_hostile_C/` | `72469c3e96dad364bc7f385e9a2f0a0a` | 4696 |
| `exact_rolle.txt` | `code_hostile_C/` | `a5931594d94a1882f681a6d5ba50b608` | 3131 |
| `abel_half_step.py` | `code_hostile_C/` | `973ba2fba48a663143b7b87ed5e985ba` | 1611 |
| `abel_half_step.txt` | `code_hostile_C/` | `b4efb4c871d87ffac1855329146492f6` | 430 |

Reruns: each script from a fresh copy in its own directory `/tmp/bp5v3-run/<name>/`, `OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1`,
`timeout 900 nice -n 10 python3 -B`, no arguments, at most three at a time. All exit 0, empty stderr, and all seven outputs are
byte-identical (`cmp`) to the stored ones. Wall times: `abel_half_step` 0.2 s, `exact_disc` 15.7 s, `exact_crossing` 28.7 s,
`test_rolle` 32.2 s, `test_signchanges` 63.4 s, `exact_rolle` 96.1 s, `test_endtoend` 242.9 s.

Not included: the ℝ⁶ least-squares search of the third pass (`bp6.py`, `bp6conv.py`, `continuation_mu1.py`, `search_conv.py`,
`polish_best.py`, `refine_check.py` and their outputs). These numerics are optional, no proof uses them, and some reruns exceed 15
minutes. The hostile findings F4–F6, which concern only them, are therefore moot.

### Build

Four `pdflatex -interaction=nonstopmode -halt-on-error` passes in the fresh directory `/tmp/bp5v3-final`. All exit 0, with 0 errors,
0 warnings, 0 undefined references, no "??" in the text, and no overfull or underfull boxes. `pdfinfo`: Title "The fifth
Busemann-Petty problem: faces of solutions and bodies of revolution", Author "Curated by Paata Ivanisvili", Creator and Producer
empty, 33 pages. Only `main.pdf` was copied back. Name scan of `main.tex`, `STATUS.md` and the 14 new code files: the only
company or product names are in the acknowledgment sentence, and there are no e-mail addresses, affiliations or URLs.

### For the paper auditors

1. **† items (hostile audit of the third pass only).** Corollary 6.11, Propositions 6.12, 6.13 and 6.15, Remarks 6.14 and 6.16, and the
   star-body part of Remark 6.3. Also the last sentence of Theorem E(c) and Theorem 5.14(a), which are second-pass † items.
2. **Proofs rewritten for the paper.**
   - Prop. 6.12(b) uses the hostile's (d) argument (a corner at w would force h_M ≤ 1 near w) instead of the write-up's r_e > 0 argument.
   - The proof of Prop. 6.13(b) spells out the hostile's "local mean value" step.
   - (S4) gets a short compactness proof.
   Please check these three.
3. **‡ item.** The sentence after Proposition 6.15 (r_e = 1 for even n ≥ 8 under the hypothesis), repeated in §8 after Lemma N_n.
4. **Restructured statements.** Theorem E(c) and Theorem 5.14(b) are now unconditional, unmarked, and rest on Corollary 6.10, which both
   passes checked. Check that the remaining † marks are right.
5. **Credits.**
   - The disclosure of what the blind reconstruction had seen (`blind_reconstruction_C.md` l. 6–14 and `blind_statements_C.md`).
   - The sentence on Schneider Thm 1.7.4 (hostile F1).
   - The novelty claims, which follow hostile §5 and the brief.
   - The bibliographic data of DHH14 (not checked beyond the hostile report), DHH16 and Zam81.
6. **Numbers in §7.8 and Remark 6.8(3).** They are quoted from the stored outputs: 500/500 pairs; 11,488 pairs including 1,488
   degenerate and 4,500 doubly symmetric; 3,277; 4,500; 900; 1,434 with 1,241 tight; 300.
7. **Theorem letter.** The new theorem is Theorem G, since "Lemma F" already exists.

## Revision 1 of version 2

(Superseded as the current version by version 3 above; this record is unchanged.)

Status: **VERSION 2: FINAL (2026-12-10 01:24 PT). Paper 95, version 2. Both version-2 paper audits passed with fixes; revision 1 (all required fixes) was
confirmed with PASS by both; revision 2 (one clause, audit 2's recommendation) was confirmed with PASS by both (sections "Confirmation round (version 2,
revision 2)" of `AUDIT_paper_1_v2.md` and `AUDIT_paper_2_v2.md`).** `main.tex` md5 `d532c4f5f21ad5882051fa22880051ee`, `main.pdf` md5
`1c08ee832bb9f05894d79fffd4b66677`, **25 pages**. Version 1 (15 pp.) is FINAL; its record follows.

## Revision 2 of version 2 (2026-12-10 01:21 PT, coordinator)

Made in place from revision 1 (`main.tex` md5 `850fe1469e4d78235ab1b0834fdc783a`, commit `23aa78be`). Exactly one change (Proposition 5.20, l. 696; audit 2's
confirmation-round recommendation): "every other real root is less than $-1$ (for $k\le64$ there is exactly one such root if $k$ is even and none if $k$ is odd)." →
"every other real root is less than $-1$." (the count was checked by one verification pass for k ≤ 60 only, and no proof uses it). Build: four passes in `/tmp/bp5v2r2`,
clean, 25 pages.

## Earlier status

Status: **VERSION 2, REVISION 1, written 2026-12-10 (08:57–09:10 UTC), awaiting the confirmation round of both paper
audits.** `main.tex` md5 `850fe1469e4d78235ab1b0834fdc783a`, `main.pdf` md5 `0901e3dea28e74b23d3c423b75e24f08`, **25 pp.**

- **Base.** Version 2 (`main.tex` md5 `d78577e08b2bade4102091f9a07f11a4`, `main.pdf` md5 `9a99b874fb11c6ff9ea273e2f2ab295e`,
  25 pp.), edited in place.
- **Audits.** Both are PASS WITH FIXES, and neither found a mathematical error.
  - `AUDIT_paper_1_v2.md` (md5 `2d5864617318aa4833d8e7262046087a`): required R1–R7, optional O1–O8.
  - `AUDIT_paper_2_v2.md` (md5 `77c80471ace6245f926cfa0851db2a39`): required R1a–R1c, R2a–R2b and R3, which is the wording
    C1–C5 of its §2; optional O1–O6.
- **Ruling applied.**
  - Even n ≤ 122 is stated unmarked (both verification passes), and the extension 124 ≤ n ≤ 130 is marked † (one
    verification pass, the blind reconstruction).
  - Audit 1's † split is used in Theorem E(d) and Theorem 5.23, with its extended definition of †. The abstract, l. 165 and
    l. 685 are made consistent with it.
  - ‡ is kept at l. 622, with a note that both paper audits checked the step.
  - No optional new mathematics is added.
- **Record used.**
  - `targets/busemann-petty-5-8/AUDIT.md` (md5 `ccaa4ae9c040090784e125938497cb12`): the "Coordinator's correction to the
    second-pass verdict" (2026-12-10 00:43 PT, commit `9e7efddb`) and its further note on [AK15, Lemma 5.2] (00:51 PT,
    commit `b624a56e`).
  - `NOTE.md` (md5 `aca658b2ba22b66e8c736cb726dce25c`), whose claim table now reads "VERIFIED (n ≤ 122)".
  - `blind_statements_B.md` (md5 `fe69e47a81c209ded45c0eb42b467b5b`), for what the blind reconstruction had seen (A2 R2b).
- **Housekeeping.**
  - Not committed: no git command that writes was run.
  - The audit files, `code_audit1_v2/`, `code_audit2_v2/`, the version-1 audit files and folders, and everything under
    `targets/` are unchanged.
  - Audit 1's `check_fixes_audit1.py` was not run in place, because it writes into its folder. Its build-and-scan logic
    was reproduced in a scratch script under `/tmp`.
  - `code/` is unchanged (80 files).

### Files

| file | md5 | notes |
|---|---|---|
| `main.tex` | `850fe1469e4d78235ab1b0834fdc783a` | 876 lines, as in version 2. 18 lines changed: the preamble (l. 3) and 17 lines of text. No line was added or removed, so the audits' line numbers still apply. |
| `main.pdf` | `0901e3dea28e74b23d3c423b75e24f08` | **25 pages**, 546804 bytes |
| `code/` | unchanged | 80 files |

### Required fixes and where they are applied

"Verbatim" means that the audit's New text occurs unchanged in `main.tex`. Result numbers are unchanged.

| fix | place | change |
|---|---|---|
| A1 R1 = A2 R3/C2 | Theorem E(d), l. 161 | A1's text, verbatim: "… or if n is even and n ≤ 122, then K = E_{R,Z}. (†) The same holds if n is even and 124 ≤ n ≤ 130." Per the ruling, this replaces A2's C2 wording ("by root computations checked in one pass only"). |
| A1 R2 = A2 R3/C5 | Theorem 5.23, l. 708 | A1's text, verbatim: "In particular K = E_{R,Z} for every even n ≤ 122 and, (†), for every even n with 124 ≤ n ≤ 130 (Remark 5.24)." |
| A1 R3 | §1.4, l. 176 | A1's text, verbatim. The † definition now covers "Statements of §5, and their versions in Theorem E" checked by one pass only. They are Corollary 5.11, Remarks 5.12 and 5.15 and Theorem 5.14 (hostile audit only), and the cases 124 ≤ n ≤ 130 of Theorem 5.23 (blind reconstruction only; the hostile program was rerun for this paper). This also meets A2's remark in §2 that † was defined by "the hostile audit". |
| A2 R3/C1 | abstract, l. 52 | Verbatim: "in every even dimension n ≤ 122 without regularity assumptions". The abstract does not mention the † extension. |
| A2 R3/C3, first pair | after Theorem E, l. 165 | Verbatim: "for n ≥ 26 we use Perron's theorem". |
| A2 R3/C3, second pair | after Theorem E, l. 165 | Adapted to the † split: "The bound 122 comes from exact computations of the roots of an explicit polynomial Q_k that were checked by both the hostile audit and the blind reconstruction of the second pass (§1.4); the extension (†) to 124 ≤ n ≤ 130 rests on computations checked by the blind reconstruction only. The conclusion holds in every even dimension in which Q_k has no purely imaginary root (Theorem 5.23)." |
| A2 R3/C4 | after Theorem 5.19, l. 685 | Adapted to the † split: "at least for n ≤ 122 and, (†), for 124 ≤ n ≤ 130 (Theorem 5.23)". |
| A1 R4 | Remark 5.24, l. 724 | Verbatim: "For 12 ≤ k ≤ 64 this root condition fails". |
| A1 R5 | after Theorem 5.14, l. 627 | Verbatim: "For n = 4 there are no free data, and Theorem C(d) gives K = E_{R,Z} when the radial function of M is real-analytic." |
| A1 R6 | after Theorem 5.14, l. 627 | Verbatim: "Theorem 5.10 is purely formal and does not use analyticity:". |
| A1 R7 | after Theorem E, l. 165 | Verbatim: "For n = 4, Theorem C(a) and part (a) force both radii." |
| A2 R1a | §1.2, l. 88 | Verbatim. [AK15, Lemma 5.2] is cited for C² on (0, π), with "for odd n the proof of that lemma computes its second derivative at the equator". |
| A2 R1b, merged with A1 O5 | after Proposition 5.6, l. 539 | A2's text verbatim, followed by A1 O5's precision: "; for even n its proof refers to [Alf10, Proposition 8]." A2 §4.3 says that the proof does this. |
| A2 R1c, merged with A2 O1 | §1.4, l. 176 | "are in substance in the proof of [AK15, Lemma 5.2] and in [AK15, Theorem 5.4]". This is A2's "in substance in", with the locator of the record's note of 00:51 PT ("in substance in [AK15, proof of Lemma 5.2]"). |
| A2 R2a | §1.4, l. 176 | Verbatim: "working from the statements," ("only" dropped). |
| A2 R2b | §1.4, l. 176 | Verbatim: it had seen "the statements of the claims with the ranges n ≤ 24 and n ≤ 122 of the second pass, an optional hint for Theorem 5.19, the outline of the argument for Theorem 5.23 (…) and the reference [CL55], but no proofs". Checked against `blind_statements_B.md`. |
| ‡ step (A1 §2.3 and §5.2, A2 "For the coordinator" 2; ruling) | proof of Theorem 5.14, l. 622 | ‡ is kept, and the paragraph now ends "Both independent audits of the present version of this paper checked this argument." A1's optional O3 is included; see below. |

Unchanged on purpose: l. 174, which defines ‡ and describes the first-pass checks; the blind reconstruction's own range "for every even n ≤ 130" at l. 176, which A1 confirms; and l. 696, 716 and 726, where "k ≤ 64" describes the computations. A2 says that l. 176 and 726 already state the provenance accurately.

### Optional suggestions

Applied, since they improve accuracy or clarity without new claims:
- **A1 O3 (l. 622).** The covering step of the ‡ argument is spelled out: the curve x(α) is the boundary point with outer normal (sin α, cos α), regular and analytic near π/2, and it covers ∂M near (R, 0). This is A1's text plus the pointer "(Proposition 5.6(a))" for the single outer normal at (R, 0). It makes an implicit step explicit; the argument is unchanged.
- **A1 O5 (l. 539):** merged into A2 R1b.
- **A1 O6 (l. 610):** "The k − 1 identities left open by the jets are therefore".
- **A1 O7 (l. 780):** "the moment ratio r_e of Proposition 5.6 is their curvature radius at the equator whenever the meridian is twice differentiable there".
- **A1 O8 (l. 714):** "Since Y(τ) → 0 and the system is autonomous, …".
- **A2 O1 (l. 165, 172, 731):** "proof of" in the remaining AK15 Lemma 5.2 locators. l. 165 and 172 are verbatim. At l. 731 the text reads "in substance in the proof of [AK15, Lemma 5.2]" (A2: "in substance the proof of"), for grammar.
- **A2 O5 (l. 824):** "no. 1" in Alf10.

Skipped:
- **A1 O1, O2 and O4; A2 O3.** These are new mathematics, declined by the ruling. A1 O1 proves that the root condition fails for every k ≥ 12, A1 O2 proves the real-root statement for every k, and A1 O4 is the stronger ‡ statement for n = 4. A2 O3 drops "k ≤ 64" at l. 696, 704 and 716 by two new arguments.
- **A2 O2.** This is a sentence on the paper audits' recount for k ≤ 64 at l. 726. It would add a claim about a check outside the verification passes, which are what decide the † status. Skipped.
- **A2 O4.** This would extend the sentence on the paper audits at l. 174. A2 marks it as not required, and the sentence is true as it stands. What the version-2 audits checked that matters for a marker is now stated at l. 622.
- **A2 O6.** These are the stale section numbers in `code/` docstrings. §8 says the audit scripts are included unchanged, and changing the docstrings would change no output.
- **A1's minor points without text**, such as the overloaded u and w: not changed.

### Layout

- **The problem.** The first four-pass build after the edits logged two "Underfull \vbox (badness 10000) has occurred while
  \output is active", on p. 5 and p. 24, the pages audit 1 called sensitive.
  - amsart sets `\parskip` to 0 pt and its lists use `\itemsep` 0 pt. A page made only of text lines, such as p. 5 inside
    §1.4 or p. 24 inside the §8 list, therefore has no stretchable glue.
  - With `margin=1in` the text height is 650.43 pt, while 54 lines take 10 pt + 53 × 12 pt = 646 pt, so 4.43 pt cannot be
    filled.
  - The added lines (about 7 in §1, about 13 in all) moved the §1.5 heading from p. 5 to p. 6 and the end of the §8 list
    from p. 24 to p. 25.
  - A text-only fix would have needed about six lines cut from §1.4.
- **The fix.** The preamble now loads `\usepackage[margin=1in,heightrounded]{geometry}` (l. 3).
  - The option rounds the text height down to 646 pt, a whole number of lines, so a page of plain text needs no stretch.
  - No text was changed for layout.
  - Pages 1–3, 6–11, 15, 17–20 and 25 break as they do without the option. On pp. 4–5, 12–14, 16 and 21–24 the break moves
    by about one line.
  - The page count is unchanged.

### Build report

- **Build.** pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian). **Four passes** of `pdflatex -interaction=nonstopmode
  -halt-on-error main.tex` ran in the fresh scratch directory `/tmp/bp5-v2r1-build2`, which held only a copy of `main.tex`.
  Each pass exited with code 0. Only `main.pdf` was copied back.
- **Log.** No LaTeX warnings, no undefined references or citations, no multiply defined labels and no missing characters.
  **No overfull and no underfull boxes.** No "??" in the log or in the text of the PDF.
- **Fonts and metadata.** All 25 fonts are embedded. pdfinfo gives Title "The fifth Busemann-Petty problem: faces of
  solutions and bodies of revolution" and Author "Curated by Paata Ivanisvili", with Creator and Producer empty, and 25
  pages. pdfTeX writes a creation date, so a rebuild changes the md5 of `main.pdf`.
- **Fix check.** A scratch script in `/tmp` took every Old/New pair of both audits.
  - Every required Old text is gone from `main.tex`.
  - A1 R1–R7, A2 R1a, R2a and R2b, C1 and the first pair of C3 occur verbatim.
  - A2 R1b, R1c, C2, the second pair of C3, C4 and C5 were merged or adapted as in the table above.
  - The optional pairs that were not applied still have their Old texts.
- **Proofreading.** The rendered text of every changed passage was read in the PDF (pdftotext), and pages 4–6 and 23–25 were
  inspected as images.
- **Formalities.**
  - The author line, pdfauthor and the acknowledgment are unchanged.
  - A case-insensitive scan for company, product and tool names and for e-mail addresses was run over `main.tex`, all 80
    files in `code/` and this file. Its only hits are the acknowledgment (`main.tex` l. 820) and its quotation in the
    version-1 record below.

### For the confirmation round

1. **The † split** at l. 161, 165, 685 and 708, and the extended † definition at l. 176. At l. 165, in particular, check "the
   extension (†) to 124 ≤ n ≤ 130 rests on computations checked by the blind reconstruction only". The abstract states only
   n ≤ 122.
2. **The merged text at l. 176:** the R1c locator, R2a, R2b and the new † sentences.
3. **l. 622.**
   - A1 O3, with the added pointer to Proposition 5.6(a).
   - The note "Both independent audits of the present version of this paper checked this argument", read next to the
     unchanged ‡ definition at l. 174 ("not checked by any of the passes described here").
4. **l. 539**, where A2 R1b and A1 O5 are merged ("for even n its proof refers to [Alf10, Proposition 8]").
5. **The layout fix**, `heightrounded` in the preamble: the only change that is not a change of text.

### Corrections to the version-2 record below

- **Status line:** marked as audited and superseded.
- **"Range" and flagged item 1.** Both said "The verdict says n ≤ 130". They now describe the record as corrected in commit
  `9e7efddb`, and what revision 1 states.
- **"Disclosure":** says what the blind reconstruction had in fact seen (A2 R2).
- **"One-pass markers" and flagged items 2–3:** the † cases 124 ≤ n ≤ 130, and the paper audits' check of the ‡ step.
- **F1 row:** "after Proposition 5.6 (l. 538)" is corrected to l. 539, with the revision-1 credit to the proof of
  [AK15, Lemma 5.2].
- **Abstract row:** notes n ≤ 122 since revision 1.

---

## Version 2

Status: **VERSION 2, written 2026-12-10 (06:47–07:35 UTC); audited by two independent paper audits, both PASS WITH FIXES
(`AUDIT_paper_1_v2.md`, `AUDIT_paper_2_v2.md`); superseded by revision 1 above.** `main.tex` md5 `d78577e08b2bade4102091f9a07f11a4`,
`main.pdf` md5 `9a99b874fb11c6ff9ea273e2f2ab295e`, **25 pp.**

- **Base.** Made in place from FINAL version 1, revision 3 (`main.tex` md5 `471cf8a6421ac0978aec0d906917375f`, `main.pdf` md5
  `aaff4241bd9b32dc81a348d836e36ce1`, 15 pp.).
- **Target.** The content follows the "Coordinator's verdict, second pass" in `targets/busemann-petty-5-8/AUDIT.md`
  (2026-12-09 22:46 PT): its labels, ranges and required corrections, and Lemma M₆ as the missing piece.
- **Title: kept**, "The fifth Busemann--Petty problem: faces of solutions and bodies of revolution". The new section is about
  bodies of revolution, which the title already names.
- **Unchanged.** The structure, macros, author line, PDF author and acknowledgment of version 1 are unchanged, and so are all
  version-1 audit fixes (revisions 1–3).
- **Housekeeping.** Not committed: the writer ran no git commands that write. Nothing under `targets/` was edited.
  `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `code_audit1/` and `code_audit2/` are unchanged. Files were copied from `targets/`,
  not moved.

### Files

| file | md5 | notes |
|---|---|---|
| `main.tex` | `d78577e08b2bade4102091f9a07f11a4` | 876 lines (v1: 555) |
| `main.pdf` | `9a99b874fb11c6ff9ea273e2f2ab295e` | **25 pages**, 544193 bytes (v1: 15 pages) |
| `code/` | see "Code" below | 80 files: 34 Python scripts, 40 text outputs, 6 JSON outputs (v1: 21, 21, 6). 32 files were added; the 48 files of version 1 are unchanged. |

### Sources (read only)

| file in `targets/busemann-petty-5-8/` | md5 | used for |
|---|---|---|
| `AUDIT.md` | `21342434af1814616d17ca4612c6d147` | "Coordinator's verdict, second pass": labels, ranges, corrections to version 1, Lemma M₆ |
| `NOTE.md` | `0ca1798286e0d44c34c6028d4c29fc51` | background |
| `constructor_B.md` | `37ccde3defcd05c975cd1e2879c9eec7` | statements and proofs of §5 |
| `audit_hostile_B.md` | `d4b5cc6000c2a21900f4e839597384af` | fixes F1–F11 and the optional ones, novelty labels, literature search, the chain of Coddington–Levinson theorems |
| `blind_statements_B.md` | `fe69e47a81c209ded45c0eb42b467b5b` | what the blind pass was asked to prove (R1–R5), which decides the one-pass markers |
| `blind_reconstruction_B.md` | `289eeb41445a7a5b81012c3c55cc03df` | proofs of Lemmas 5.17 and 5.18; R4 for k ≤ 64; the numerics of §6.7 |
| `code_B/`, `code_hostile_B/`, `code_blind_B/` | per file, in "Code" | scripts and outputs copied into `code/` |

### Changes from version 1

Line numbers are those of the version-2 `main.tex`, and result numbers those of the version-2 PDF. §§1–4 keep their version-1
numbers. The new §5 comes after §4, so version-1 §§5–7 (numerical experiments, open problems, computations) are now §§6–8.

| place | change |
|---|---|
| preamble, l. 16 and 35 | New environment `lemmaM` ("Lemma M₆") and new marker `\onepass` (†, "checked by one pass only"). |
| abstract, l. 52 | The second half now states the higher-dimensional results: r_e r_p = RZ for n ≥ 3; for even n = 2k+2 ≥ 6, k−1 free jet parameters, so the ℝ⁴ argument cannot close; analytic solutions are determined by R, Z and k−1 moments; Radon meridians give ellipsoids in every n ≥ 3 if twice differentiable at the equator, and in every even n ≤ 130 with no regularity (n ≤ 122 since revision 1). |
| §1.2, l. 88 | Adds [AK15, Lemma 5.2 and Theorem 5.4] for n ≥ 5, the classical inversion formula [Gar06, Cor. C.2.11], [Alf10, (8)], and the regularity [Alf10, Prop. 8]. |
| §1.3, l. 120 | Lemma 3.5 is introduced as following "by the classical inversion formula for the section function". |
| §1.3, l. 133 | After Theorem C: "for even n ≥ 6 it cannot close (Theorem E(b) below)". |
| §1.3, l. 153–165 (new) | E_{R,Z} is defined in every dimension. Theorem E: (a) r_e r_p = RZ for n ≥ 3; (b) the jet family has dimension k−1; (c)† analytic solutions; (d) Radon meridians. A paragraph follows on the method and on what is known. |
| §1.4, l. 168 | Theorem B: "and for n ≥ 5 also from [AK15, Theorem 5.4]". Lemma 3.5 is KNOWN IN SUBSTANCE, as the even-dimensional case of the classical inversion formula [Gar06, Cor. C.2.11], [Alf10, (8)]. |
| §1.4, l. 170 | Lemma 3.5 is removed from the list of new results. |
| §1.4, l. 172 (new) | Credits and novelty of §5, with the labels of the verdict. |
| §1.4, l. 174 | "not checked by either pass" → "not checked by any of the passes described here". |
| §1.4, l. 176 (new) | The second-pass verification: hostile audit and blind reconstruction, which pass checked what, the † items, the provenance of 124 ≤ n ≤ 130, and the reruns. |
| §1.5, l. 179 | Organization mentions §5. |
| §3.1, l. 333 (new) | After Lemma 3.5: known in substance (classical inversion formula); its regularity is discussed in Proposition 5.4. |
| §3.2, l. 348 | Proof of Theorem B: for n ≥ 5 one may cite [AK15, Theorem 5.4]. Direct proofs come from Lemma 3.8 (n = 4) and Proposition 5.6 (n ≥ 5), which does not use Theorem B. |
| §3.3, l. 442 | Remark 3.13(2): the count of free coefficients is now proved (Theorem 5.10). The indices are corrected to the actual pivots: index m+k at the equatorial normal from index ≤ m at the pole. |
| §5, l. 463–737 (new) | Bodies of revolution in higher dimensions. §5.1 the Euler form (Lemma 5.3, Proposition 5.4). §5.2 the endpoint expansions (Propositions 5.6 and 5.8, Corollary 5.9). §5.3 jets (Theorem 5.10, Corollary 5.11†, Remark 5.12†, Theorem 5.14†, Remark 5.15†). §5.4 Radon meridians (Lemmas 5.16–5.18, Theorem 5.19, Proposition 5.20, Theorem 5.23, Remark 5.24 on the roots). §5.5 odd dimensions, with the n = 5 statements (Remark 5.25). Proof of Theorem E. |
| §6.7, l. 765–768 (new) | Numerical and exact checks of §5. |
| §7, l. 778 | "Dimension three": Proposition 5.8 and Theorem 5.19 hold for n = 3, but Proposition 5.6 needs n ≥ 5. |
| §7, l. 780–786 | "Higher dimensions" rewritten, and Lemma M₆ added (open), with its equivalent forms r_e = 1 and h''(π/2) = 0 and its consequences. |
| §8, l. 795 and 811–815 | The second-pass scripts: their origins and the reruns (l. 795), and five new list items with arguments (l. 811–815). |
| bibliography | Alf10, CL55, Gar06 and Whi43 added. |

### Fixes from the second-pass hostile audit (`audit_hostile_B.md` §§6–7)

| fix | where it is applied |
|---|---|
| F1 (serious, attribution) | AK15 Lemma 5.2 and Theorem 5.4 are credited for r_e and strict convexity when n ≥ 5: §1.2 l. 88, §1.3 l. 165, §1.4 l. 168, 172 and 176, the proof of Theorem B (l. 348), after Proposition 5.6 (l. 539), and Remark 5.25 (l. 731). Revision 1: the second derivative is credited to the proof of [AK15, Lemma 5.2], for odd n, and the lemma itself to C² regularity (audit 2, R1). |
| F2 (moderate) | Theorem 5.23: Perron's theorem replaced by the chain [CL55, Ch. 13, Theorem 4.1 with (4.12), Theorem 4.3, Theorem 4.5], with the hypotheses checked in the proof (l. 711–721). Remark 5.24 uses Theorems 4.1 and 4.2 for the C¹ manifold S when n ≤ 24. |
| F3 (moderate, attribution) | Proposition 5.4 and §1.4: the inversion formula is [Gar06, Cor. C.2.11], [Alf10, (8)], the regularity is [Alf10, Prop. 8], and Lemma 5.3 is called classical. |
| F4 | Converse in Proposition 5.4 without the factor (k−1)!: D_k[I_k − C′s^{2k−1}/H] = 0 (l. 502). |
| F5 | The moments are μ_j = ∫₀^{π/2} ρ(ψ)^{n−1} sin^{2j−1}ψ dψ, in Remark 5.12 and in Theorem E(c). |
| F6 | Proposition 5.20: every other real root is < −1, with exactly one such root for even k and none for odd k (k ≤ 64). |
| F7 | The partly heuristic Remark 4.2 of `constructor_B.md` is omitted, so `check_linear.py` is not copied. |
| F8 | Theorem 5.23, case μ > −1: Jordan blocks are handled by dividing by τ^d (l. 720). |
| F9 | Theorem 5.19: b₀ = lim b(s) exists in [−∞, ∞]. |
| F10 | Proposition 5.8: notation r_e = 1/κ_e. |
| F11 | After Proposition 5.6 and in the Lemma M₆ paragraph: h ∈ C² by [AK15, Lemma 5.2]. |
| optional item 10 | Remark 5.24: the hostile audit's exact gcd test for k ≤ 60, besides the constructor's test for k ≤ 30. |
| §7 item 1 (novelty) | The labels of §1.4 follow the hostile table and the verdict. The Euler form is a routine reformulation, not counted as a result. Proposition 5.6(b),(c) are listed as new immediate consequences. The qualitative statement behind Proposition 5.8 is credited to [AK15, Remark 5.3]. |
| §7 item 2 (version 1) | Lemma 3.5 is KNOWN IN SUBSTANCE; Theorem B cites AK15 Theorem 5.4 for n ≥ 5 (l. 168, 348). |
| §7 item 3 (tag of T5.7) | Theorem 5.23 is stated as a theorem proved from the cited classical results, as in the verdict. |

### Adopted from the blind reconstruction B (`blind_reconstruction_B.md`)

The coordinator recorded: R1–R5 reconstructed, none false, no extra hypothesis, no constant differs.

- **Range.** The brief asks for the range both passes support, with a statement of which pass checked what. When version 2
  was written the verdict said n ≤ 130, and version 2 stated n ≤ 130 in Theorems E(d) and 5.23, with the provenance in §1.4
  l. 176 and Remark 5.24. The coordinator's correction of the verdict (`AUDIT.md`, 2026-12-10 00:43 PT, commit `9e7efddb`)
  puts the VERIFIED range at even n ≤ 122, with 124 ≤ n ≤ 130 checked by one verification pass (blind) only. Revision 1
  (above) states n ≤ 122 unmarked and 124 ≤ n ≤ 130 with †. The facts behind both:
  - k ≤ 60 (n ≤ 122) was checked by both passes;
  - 61 ≤ k ≤ 64 was checked by the blind reconstruction (R4, k ≤ 64), and by the hostile audit's program, rerun for this
    paper with k ≤ 64.

  So both programs support n ≤ 130, but within the hostile audit itself only n ≤ 122 was checked (flagged item 1).
- **Proofs.** Its closed-form proof of Lemma 5.17 (also given by the hostile audit) and its form of Lemma 5.18.
- **Exact data.** Its root computations for k ≤ 64 (Routh, gcd, squarefreeness, 60-digit roots), in Remark 5.24.
- **Numerics in §6.7.** Its non-elliptic Radon curve, which misses (BP5) by 4–12 % for n = 3..8, and its stable-manifold numerics
  for k = 2, 3, 4.
- **Jets.** Its symbolic check of Theorem 5.10 for n = 6, 8, 10 (§1.4, §6.7).
- **Disclosure.** Its independence caveat is stated in §1.4. Version 2 said that it saw the claim names and ranges, but no
  proofs. In fact it had seen the full statements with their ranges, an optional hint for R3, the outline of the argument for
  R4 and the reference [CL55] (`blind_statements_B.md`), and revision 1 says so (audit 2, R2).
- **One-pass markers.** Results that R1–R5 do not cover are marked † as checked by the hostile audit only: Theorem E(c),
  Corollary 5.11, Remark 5.12, Theorem 5.14 and Remark 5.15. Revision 1 also marks with † the cases 124 ≤ n ≤ 130 of
  Theorems E(d) and 5.23, which only the blind reconstruction checked (audit 1, R1–R3).

### Code

All 32 files were copied with `cp -p`, unchanged, and each is under 15 kB. `cmp` against the originals: identical. Their labels in §8
are "(second pass)" (`code_B/`), "(second-pass hostile audit)" (`code_hostile_B/`), "(second-pass blind reconstruction)"
(`code_blind_B/`) and "(this paper)".

**How they were rerun.** For this paper all 13 scripts were rerun with the arguments given in §8:
- from copies in `/tmp/bp5-v2-run/src`, single-threaded (thread variables set to 1), with `nice -n 10 python3 -B`;
- every run exited with code 0 and wrote nothing to stderr;
- all 18 outputs are byte-identical to the stored ones;
- the times come from file timestamps, because `bc` was missing and the timing column of the run script failed.

| file | origin | md5 | used in the paper | rerun |
|---|---|---|---|---|
| `check_basic.py` | `code_B/` | `c82f2197eca4825e2fe8e2ba84c8c20f` | | |
| `check_basic.txt` | `code_B/` | `7aa84b23d04567cbcb01f070d321c05c` | Lemma 5.3; E_{R,Z} in (3.3); moments; r_e of E_{R,Z} | identical, 0.9 s |
| `check_endpoints.py` | `code_B/` | `08ace55c51ec8feeaa6e161fcdc324e3` | | |
| `check_endpoints.txt` | `code_B/` | `bd3878cb487a3e6902e8b8de16f87972` | Propositions 5.6, 5.8; b ≥ −R⁻² on perturbed ellipses (§6.7) | identical, 1.3 s |
| `radon_roots.py` | `code_B/` | `15f86aaf924fc04d216418b11682bd18` | | |
| `radon_roots.txt` | `code_B/` | `ac1c99a2a23482f8182a3e031b4e20be` | Remark 5.24 (Routh k ≤ 60, gcd k ≤ 30, roots k ≤ 40); Lemma 5.17 | identical, 15.1 s |
| `jets_even.py` | `code_B/` | `caedd13f04adb805c45aa87f0bc54fff` | | |
| `jets_even.txt` | `code_B/` | `262b1b728314dae0969f0c01241e752d` | Theorem 5.10 and the example after it (arguments `28 1 2 3 4`) | identical, 34.2 s |
| `jets_graph.py` | `code_hostile_B/` | `2b85fb28c805b23ad746bb2a7d53303b` | | |
| `jets_graph.txt` | `code_hostile_B/` | `49b10927a7202f0f36fa6ca3a3d15cd5` | Theorem 5.10 in graph coordinates | identical, 7.2 s |
| `misc_checks.py` | `code_hostile_B/` | `c2bd30c50045161bb5d13e8f67020a03` | | |
| `misc_checks.txt` | `code_hostile_B/` | `bfd706fe5ad0bdb29a3ee0631b67a847` | Lemma 5.17; Propositions 5.6, 5.8; multipliers of Remark 5.15 | identical, 1.2 s |
| `roots_check.py` | `code_hostile_B/` | `bfb6ce41b84bfa66810882df9717bbdc` | | |
| `roots_check.txt` | `code_hostile_B/` | `d9ec055fd5b4a339b9d95f68d91eaa1a` | Remark 5.24, k ≤ 60 (argument `60`) | identical, 352.0 s |
| `roots_check_k64.txt` | this paper (`/tmp/bp5-v2-run/ext`) | `1cdfec2ac92896967839464c1129cd27` | Remark 5.24, 61 ≤ k ≤ 64 (argument `64`) | new, 8 min 18 s |
| `r1_euler.py` | `code_blind_B/` | `0b313321e7b9ddb90d41029c7f8a304f` | | |
| `r1_euler.txt` | `code_blind_B/` | `7cdb7703568aa3f6da17cfebf9fd6c85` | Lemma 5.3, Proposition 5.4, Q_k | identical, 9.7 s |
| `r2_r3_numerics.py` | `code_blind_B/` | `d71d61b3fd9050e9c555803e92f45b65` | | |
| `r2_r3_numerics.txt` | `code_blind_B/` | `6b56a587ce4f2748b57250e5e33efc11` | ellipsoids, u_b, r_e = Z²/R for n = 5..14, polar expansion | identical, 2.2 s |
| `r3_radon_curve.py` | `code_blind_B/` | `336512b58eaf3f563c6090dc98ec281f` | | |
| `r3_radon_curve.txt` | `code_blind_B/` | `197309a09e464d61903391971dbd7077` | non-elliptic Radon curve (§6.7) | identical, 6.8 s |
| `r4_ode_numerics.py` | `code_blind_B/` | `698828a147238b9802a2e5a2cfca569d` | | |
| `r4_ode_numerics.txt` | `code_blind_B/` | `9e96f047e85a391c27c16c22d1dfe990` | stable manifold, k = 2, 3, 4 (§6.7) | identical, 8.9 s |
| `r4_roots.py` | `code_blind_B/` | `0d47e411a0874003820f2fad6d5d0514` | | |
| `r4_roots_k16.txt` | `code_blind_B/` | `7c8907fd313c87d780632d28755a41cd` | Remark 5.24 (argument `16`) | identical, 0.7 s |
| `r4_roots_k64.txt` | `code_blind_B/` | `e07b1f11b5816f77e46cd22d8f343f2b` | Remark 5.24, k ≤ 64 (argument `64`) | identical, 92.3 s |
| `r5_jets.py` | `code_blind_B/` | `4fbf08f662bb2e72783b942c113c3400` | | |
| `r5_jets_n6_N4_symbolic.txt` | `code_blind_B/` | `dd94e08bdd2539863a12a5915dbbe6d4` | Theorem 5.10, n = 6, symbolic R, Z (`2 4 sym`) | identical, 4.2 s |
| `r5_jets_n6_N8_R5o4_Z2o3.txt` | `code_blind_B/` | `d0334634489231e4a50f2360df500375` | Theorem 5.10, n = 6 (`2 8 5/4 2/3`) | identical, 47.8 s |
| `r5_jets_n6_N10_R2_Z3.txt` | `code_blind_B/` | `b0a9553ab3b4f8f041bde25204a7257d` | Theorem 5.10, n = 6 (`2 10 2 3`) | identical, 131.6 s |
| `r5_jets_n8_N7_R2_Z3.txt` | `code_blind_B/` | `24b0d83cd076ac20868dbc483472c6b7` | Theorem 5.10, n = 8 (`3 7 2 3`) | identical, 52.1 s |
| `r5_jets_n10_N6_R2_Z3.txt` | `code_blind_B/` | `8a8df415b6b048aa86b5b1887ac0f962` | Theorem 5.10, n = 10 (`4 6 2 3`) | identical, 30.2 s |

**The k ≤ 64 extension.** `roots_check.py 64` was run single-threaded in `/tmp/bp5-v2-run/ext` and took 8 min 18 s.
- Its output equals `roots_check.txt` plus four new rows, for k = 61..64.
- In those rows: 5 roots with positive real part; no root on the imaginary axis; certified disjoint discs; simple roots; one real
  root < −1 for even k and none for odd k; dist(Θ_k, 2πℤ) between 0.47 and 0.72.
- The minimum over k ≤ 64 is still 0.0186, at k = 12.

`check_linear.py` and `check_linear.txt` from `code_B/` were not copied: they concern the omitted Remark 4.2.

### Build report

- **Build.** pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian). **Four passes** of `pdflatex -interaction=nonstopmode
  -halt-on-error main.tex` ran in the fresh scratch directory `/tmp/bp5-v2-build`, each with exit code 0. Only `main.pdf` was
  copied back.
- **Log.** No LaTeX warnings, no undefined references or citations, no multiply defined labels. **No overfull and no underfull
  boxes.** No "??" in the log or in the text of the PDF.
- **Fonts and metadata.** All 25 fonts are embedded. pdfinfo: Title "The fifth Busemann-Petty problem: faces of solutions and
  bodies of revolution", Author "Curated by Paata Ivanisvili"; Creator and Producer are empty. pdfTeX writes a creation date, so
  a rebuild changes the md5 of `main.pdf`.
- **Intermediate builds** had two box warnings, both fixed:
  - an underfull hbox in the §8 list, caused by long file names in the blind-code item, which was split into three items;
  - an underfull vbox (badness 1902) at the bottom of page 5, removed by lengthening two sentences, in Organization and at the
    end of the second-pass verification paragraph.
- **Proofreading.** The pdftotext rendering of §1, §5, §6.7, §7 and §8 was read in full. The numbers quoted in §§5–6.7 were
  checked against the outputs.
- **Formalities.**
  - Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; `pdfauthor={Curated by Paata Ivanisvili}`. The
    acknowledgment is the required sentence, unchanged.
  - A case-insensitive scan for company, product and tool names and for e-mail addresses was run over `main.tex`, all 80 files
    in `code/` and this file. Its only hits are the acknowledgment (`main.tex` l. 820) and its quotation in the version-1
    record below.
  - There are no affiliations or addresses.

### Items flagged for the paper auditors

1. **Range n ≤ 130.** When version 2 was written the verdict said n ≤ 130, and so did the paper. Since then the coordinator's
   correction (`AUDIT.md`, 2026-12-10 00:43 PT, commit `9e7efddb`) puts the VERIFIED range at even n ≤ 122, with
   124 ≤ n ≤ 130 checked by the blind reconstruction only; revision 1 states n ≤ 122 unmarked and 124 ≤ n ≤ 130 with †.
   - For k ≤ 60 (n ≤ 122) both second-pass checks did the root computations.
   - For 61 ≤ k ≤ 64 they come from the blind reconstruction and from a rerun of the hostile program for this paper
     (`roots_check_k64.txt`), not from the hostile audit itself.
   - This is disclosed in §1.4 (l. 176) and Remark 5.24.
   - If the auditors prefer the range checked within both passes, n ≤ 122, the bound has to change in: the abstract (l. 52),
     Theorem E(d) (l. 161), l. 165, l. 176, the paragraph after Theorem 5.19 (l. 685), Proposition 5.20 (l. 696, "k ≤ 64"),
     Theorem 5.23 (l. 708), its proof (l. 716) and Remark 5.24 (l. 724, 726). Revision 1 changed l. 52, 161, 165, 176, 685,
     708 and 724; at l. 696, 716 and 726 "k ≤ 64" describes the computations and stays.
2. **One-pass items (†).** Theorem E(c), Corollary 5.11, Remark 5.12, Theorem 5.14 and Remark 5.15 were checked by the hostile
   audit only. The verdict lists the analytic statement as VERIFIED. Revision 1 adds the cases 124 ≤ n ≤ 130 of Theorems E(d)
   and 5.23 (blind reconstruction only).
3. **‡ argument.** The smoothness step in the proof of Theorem 5.14 (l. 622: curvature radius h + h″ at the endpoints) was
   written for this paper and has not been checked by any pass. Both version-2 paper audits checked it; revision 1 keeps ‡
   and says so at l. 622.
4. **Citations added for this paper.**
   - [Whi43] is cited in the proof of Theorem 5.10 for the fact that an even C^∞ function of y is a C^∞ function of y².
   - The bibliographic data of Whi43 and CL55 come from memory and were not checked against the sources.
5. **Bibliographic data to check.**
   - Alf10: journal data from memory; the arXiv number 1303.3880 is from the hostile audit.
   - Gar06: place of publication.
   - AK15: journal numbering of Theorem 3.5 (n ≥ 4), Lemma 5.2, Remark 5.3 and Theorem 5.4 (n ≥ 5), as given by the hostile
     audit.
   - CL55: Ch. 13, Theorems 4.1–4.3, 4.5 and (4.12).
6. **Novelty wording.** The Euler form: the hostile audit's label is "new as far as we can tell (routine reformulation)". The
   paper says "which we have not found in the literature, is a routine reformulation …; we do not count it as a result".
   Proposition 5.6(b),(c) are listed as new, as immediate consequences.
7. **Placement and numbering.** The new section is §5, after §4. Version-1 §§5–7 are now §§6–8, and §§1–4 keep their numbers.
8. **Omissions.** Remark 4.2 of `constructor_B.md` (partly heuristic, hostile F7) is omitted, and `check_linear.*` is not
   included.
9. **Lemma M₆** (open, §7) was added from the verdict's "Missing" item. Its equivalent forms r_e = 1 and h″(π/2) = 0 use
   [AK15, Lemma 5.2] for h ∈ C².
10. **E_{R,Z}** is now defined in every dimension (§1.3 l. 153); the ℝ⁴ definition of version 1 at l. 120 is kept.
11. **Layout.** Two sentences were lengthened only for page layout: Organization (l. 179), and the last sentence of l. 176.

---

## Earlier record: version 1, revisions 1–3 and draft (unchanged)

Status: **FINAL (version 1, revision 3; 2026-12-09 20:06 PT). Paper 95. Passed both paper audits: audit 1 (`AUDIT_paper_1.md`) and audit 2 (`AUDIT_paper_2.md`) PASS WITH FIXES on version 1 → revision 1 (all 20 required fixes) confirmed PASS by both → revision 2 (four optional clarifications) confirmed PASS by both → revision 3 (one clause) confirmed PASS by both (sections "Confirmation round (revision 3)").** `main.tex` md5 `471cf8a6421ac0978aec0d906917375f`, `main.pdf` md5 `aaff4241bd9b32dc81a348d836e36ce1`, **15 pp.**

Earlier status: Status: **Revision 3 (2026-12-09 20:04 PT; coordinator, one clause), awaiting confirmation by both paper auditors.** `main.tex` md5 `471cf8a6421ac0978aec0d906917375f`,
`main.pdf` md5 `aaff4241bd9b32dc81a348d836e36ce1`, **15 pp.** Both auditors confirmed revision 2 with PASS and both proposed the same optional correction of the §7 clause
added in revision 2 (audit 1 O4, endorsed by audit 2).

## Revision 3 (2026-12-09 20:04 PT, coordinator)

Made in place from revision 2 (`main.tex` md5 `c772e961d8d288908c33310c04043729`, commit `0412635e`). Exactly one change (§7, l. 497):
"…from the conical points described in §5.4, which are among the sampled directions." → "…, which `polytope3d_all.py` samples exactly and the circle
samples of `polytope3d_check.py` approach to within 1.6·10⁻⁴ radians." Build: four passes in `/tmp/bp5-r3`, clean, 15 pages.

Status: **Revision 2 (2026-12-09 19:50 PT; coordinator, four optional clarifications), awaiting confirmation by both paper auditors.** `main.tex` md5
`c772e961d8d288908c33310c04043729`, `main.pdf` md5 `25138a5dc7c8086ff098149d0d4383c9`, **15 pp.** Both auditors confirmed revision 1 with PASS and no
required change (sections "Confirmation round (revision 1)" of `AUDIT_paper_1.md` and `AUDIT_paper_2.md`); revision 2 applies their optional wording only.

## Revision 2 (2026-12-09 19:50 PT, coordinator)

Made in place from revision 1 (`main.tex` md5 `911fa3274be5d995b36e42207f362549`, commit `9d973297`). Exactly four changes:

| source | place | change |
|---|---|---|
| audit 1, confirmation O1 | Remark 2.8, l. 230 | "…the left half of [MM12, (3)], which Martini and Mustafaev use for double cones…" → "…, whose right half Martini and Mustafaev use for double cones…" |
| audit 1 O2 = audit 2 C6.2 | §5.4, l. 456 | "refining the grid changes the values by less than 1.5·10⁻⁴" → "the last refinement of the grid changes the values by less than 1.5·10⁻⁴" |
| audit 1, confirmation O3 | §7, l. 497 | sentence added: the comments in `polytope3d_check.py`, `polytope3d_all.py` call the circles v^⊥ ridges of IK; the section function is differentiable at every u with no edge in u^⊥, and the first-order error comes from the conical points of §5.4, which are sampled |
| audit 2, confirmation C6.1 | §5.3, l. 451 | "but a restart with 600 evaluations lowers it to 7.5·10⁻³" → "whereas restarting helps: a first restart with 600 evaluations ends at 7.5·10⁻³" |

Build: four passes in `/tmp/bp5-r2`, all exit 0; 15 pages; no warnings, undefined references, overfull or underfull boxes, no "??"; pdfinfo Author
"Curated by Paata Ivanisvili". Only `main.pdf` was copied back; `code/` unchanged.

## Earlier status

Status: **Revision 1 (2026-12-10, 03:21 UTC); awaiting the confirmation round of the paper audits.** `main.tex` md5
`911fa3274be5d995b36e42207f362549`, `main.pdf` md5 `33a229b224bec8450d7304aa04eba0ce`, **15 pp.** Version 1 was audited twice
(`AUDIT_paper_1.md`, `AUDIT_paper_2.md`: both PASS WITH FIXES, no theorem changed). Every required fix of both audits is
applied. Not committed: the writer ran no git commands that write. Nothing under `targets/` or `problems/` was edited. The two
audit reports and `code_audit1/`, `code_audit2/` are unchanged: files were copied from them, not moved.

## Revision 1

"A1" and "A2" are paper audits 1 and 2; "F" marks required fixes and "S" optional suggestions. Line numbers "l." refer to the
Revision 1 `main.tex` unless marked "v1".

### Files, build and formalities

| file | md5 | notes |
|---|---|---|
| `main.tex` | `911fa3274be5d995b36e42207f362549` | 555 lines (v1: 546) |
| `main.pdf` | `33a229b224bec8450d7304aa04eba0ce` | **15 pages**, 445175 bytes (v1: 14 pages) |
| `code/` | see "Files copied into `code/`" | 21 Python scripts, 21 text outputs, 6 JSON outputs (v1: 15, 14, 6); no `__pycache__`, no `.out` |

- **Build.** pdfTeX (TeX Live, Debian), **four passes** in the fresh scratch directory `/tmp/bp5-r1-build`, each with exit
  code 0. Only `main.pdf` was copied back.
  - No LaTeX warnings, no undefined references or citations, no multiply defined labels.
  - **No overfull boxes and no underfull boxes.** An intermediate build had one underfull box in the §7 list, caused by an
    unbreakable file name; that item was reworded.
  - All 25 fonts are embedded. pdfTeX writes a creation date, so a rebuild changes the md5 of `main.pdf`.
- **PDF metadata.** Title "The fifth Busemann-Petty problem: faces of solutions and bodies of revolution", Author "Curated by
  Paata Ivanisvili". Creator, Producer, Subject and Keywords are empty.
- **Formalities.** The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and the PDF author is `pdfauthor={Curated by Paata Ivanisvili}`.
  - The acknowledgment is exactly the required sentence, unchanged from v1. It is the only place in `main.tex` and the PDF
    where a company or product name appears.
  - There are no affiliations, addresses or e-mail addresses in `main.tex`, in `code/` or in this file. All 48 files in `code/`
    were scanned, including the 13 copied ones.

### Required fixes of both audits

| fix | issue (v1 line) | change in Revision 1 |
|---|---|---|
| A1 F1 | AK15 locator (v1 l. 86, 152, 324, 504) | The paper now cites Theorem 3.5 (journal numbering) at l. 86, 152 and 324, in place of "Theorem 1" (arXiv numbering). The bibitem (l. 511) adds "no. 1" and arXiv:1304.3359. |
| A1 F2 | KYZ11 entry (v1 l. 528) | The bibitem (l. 535) is exactly as ruled: Adv. Math. 226 (2011), no. 6, 5320–5337; doi:10.1016/j.aim.2011.01.011; arXiv:1006.1546. §5.5 (l. 463) cites "[KYZ11, Theorem 5 of the arXiv version]". This also covers A2 S1. |
| A1 F3 | Banach–Mazur neighbourhood (v1 l. 80) | Merged with A2 F1 (see that row). |
| A1 F4 | typo (v1 l. 198) | l. 198 now reads "t ↦ \|⟨ξ, w + tv⟩\|". |
| A1 F5 | MM12 attribution (v1 l. 230) | Remark 2.8 (l. 230): its inequality is the left half of [MM12, inequality (3)], which Martini and Mustafaev use for double cones [MM12, Theorem 8]. For the Holmes–Thompson isoperimetrix they exclude cylinders with the analogous inequality for projections and maximal chords [MM12, inequality (2) and Theorem 3]. This merges the wording of A1 F5 and A2 F4. |
| A1 F6 | dependence of 𝓕_k (v1 l. 396) | l. 396: "depend on K only through R, Z and the indicated coefficients". This merges A1 F6 and A2 S5. |
| A1 F7 | five rounded-down bounds (v1 l. 445, 448, 454, 462) | The new bounds are 1.1·10⁻⁷ (l. 445), 4.1·10⁻⁶ and 7.1·10⁻¹⁰ (l. 448), 5.3·10⁻⁹ (l. 454) and 2·10⁻⁴ (l. 466). l. 448 also adds "from step 10 on" for the five-step ratios 0.23–0.24. Merged with A2 F9. |
| A1 F8 | ℝ³ values, the cylinder, c₃ and §7 (v1 l. 454, 456, 156, 491) | §5.4 is rewritten (l. 456–460, see "ℝ³ values" below). §1.4 (l. 156) now says "the sample value of the constant c₃". §7 gets new items (l. 496–498) stating which old outputs are superseded. Merged with A2 F6 and F7. |
| A1 F9 | least-squares follow-up (v1 l. 451, 483, 488) | §5.3 (l. 451) gives the reproduction, §7 is updated (l. 487, 493), and both scripts are copied into `code/`. Merged with A2 F10. Following the ruling, A1's "We read it as a local minimum" is not used. |
| A1 F10 | credit for the Spektor 2026 preprint | Added at §1.2 (l. 82), §1.4 (l. 152, 154) and in the proof of Proposition D (l. 430). §5.2 (l. 448) adds "which is the contraction rate of [Spe26, Corollary 1.5]". The bibitem Spe26 (l. 549) reads "preprint, arXiv:2607.09412, 2026". Merged with A2 F5 and F8. |
| A2 F1 | Banach–Mazur neighbourhood (v1 l. 80) | l. 80: "Since the Banach–Mazur distance is invariant under GL(n), this neighbourhood contains every ellipsoid, and the ellipsoids are the only solutions in it." |
| A2 F2 | ANRY21 locator (v1 l. 80) | l. 80: "this is the main theorem of [ANRY21, §1]". The arXiv source declares `\newtheorem*{theorem}`, so the theorem is unnumbered there (`data/src/P130/BP58-arxiv.tex`, l. 33 and 892–916). The published numbering could not be checked. |
| A2 F3 | typo (v1 l. 198) | Same change as A1 F4. |
| A2 F4 | MM12 attribution (v1 l. 230) | Same change as A1 F5. |
| A2 F5 | spectral input of Proposition D (v1 l. 152, 154) | §1.4 (l. 152): the multipliers (n−1)λ_k, k ≥ 4, are up to sign those of [ANRY21, §9]. Their largest modulus 3/(n+1), the gap 1 − 9/(n+1)² = (n−2)(n+4)/(n+1)² of the linearization of I², and the contraction rate 3/(n+1) are in the preprint [Spe26]. "What Proposition D adds is the second-order expansion of the volume product." §1.2 (l. 82) states both results. l. 154 lists "the second-order expansion of Proposition D" as new. |
| A2 F6 | the cylinder is of revolution (v1 l. 454) | l. 456: "For 15 bodies in ℝ³, all except the cylinder not of revolution". |
| A2 F7 | biased polytope values (v1 l. 454, 456, 156, 491) | Same change as A1 F8. The explanation of the bias is A2's (conical points of IK, l. 458). |
| A2 F8 | 9/(n+1)² is only an upper bound (v1 l. 456) | l. 460: Proposition D "predicts that to leading order the ratio is a weighted average of the numbers (n−1)²λ_k² over the even degrees k ≥ 4 present, hence at most 9/(n+1)², …, with equality for perturbations of degree 4". |
| A2 F9 | five rounded-down bounds (v1 l. 445, 448, 451, 462) | Same changes as A1 F7, plus 4.5·10⁻¹⁶ at l. 451 (stored value 4.441·10⁻¹⁶). |
| A2 F10 | least-squares follow-up (v1 l. 451, 483, 489) | Same change as A1 F9. |

The writer applied the same rounding rule in three more places:
- l. 445 now gives 7.8·10⁻⁸, up from 7.7·10⁻⁸ (stored 7.711·10⁻⁸, `test_rev.txt`).
- l. 458 gives the old method's control as 2.2·10⁻⁴, up from 2.1·10⁻⁴ (stored 2.120·10⁻⁴).
- The largest exponent, 0.63507, is stated as a value ("its largest value in ℝ³, 0.635"). Both audits proposed "at most 0.635",
  which is below 0.63507.

### ℝ³ values (A1 F8, A2 F6, A2 F7)

**Polytopes.** Ψ̄(K) is exact. Both audits computed Ψ̄(IK):
- A1, `polytope3d_all.txt`: N = 8·10⁵, with the vertex circles;
- A2, `santalo3d_polytopes.txt`: the second Richardson extrapolation.

The two agree to 10⁻⁵ (largest difference 9·10⁻⁶). Refining the grid changes the values by at most 6.2·10⁻⁵ within A1 and at
most 1.45·10⁻⁴ within A2 (random polytope 1); the paper says "less than 1.5·10⁻⁴". Only the four-decimal values both
computations support are quoted.

| body | Ψ̄(K) | Ψ̄(IK), A1 | Ψ̄(IK), A2 | quoted | margin |
|---|---|---|---|---|---|
| cube | 0.60793 | 0.806218 | 0.806220 | 0.8062 | 0.1983 |
| octahedron | 0.60793 | 0.729002 | 0.729004 | 0.7290 | 0.1211 |
| cuboctahedron | 0.75991 | 0.857533 | 0.857536 | 0.8575 | 0.0976 |
| hexagonal prism | 0.68392 | 0.868881 | 0.868879 | 0.8689 | 0.1850 |
| random polytopes 0–5 | 0.64477–0.70349 | | agree to 9·10⁻⁶ | margins only | 0.1286–0.1733 |

**The other five bodies.** Only A1 computed them (`smooth3d_check.txt`, 1/N extrapolation); the paper attributes them in §5.4
and §7. Ψ̄(K) is from the closed form.

| body | Ψ̄(K) | Ψ̄(IK), A1 | quoted | margin |
|---|---|---|---|---|
| ℓ₁.₂ | 0.8230453 | 0.890828 | 0.8908 | 0.0678 |
| ℓ₁.₅ | 0.9554169 | 0.974569 | 0.9746 | 0.01915 |
| ℓ₃ | 0.9554169 | 0.977425 | 0.9774 | 0.0220 |
| ℓ₆ | 0.8230453 | 0.913607 | 0.9136 | 0.0906 |
| cylinder | 0.75 | 0.896249 | 0.8962 | 0.1462 |

For the cylinder there are two cross-checks. The paper's revolution code gives 0.8962440 (`lyapunov_test.json`); the paper
says the two agree to 10⁻⁵. A2's closed-form cylinder value is 0.89624934 (`code_audit2/santalo_check.txt`, not copied).

**Margins reconciled.** The two audits' figures refer to different sets:
- A2's "at least 0.097" is the minimum over the ten polytopes (the cuboctahedron, 0.0976 in both audits).
- A1's "0.0191" is the minimum over all 15 bodies: the ℓ₁.₅-ball, 0.974569 − 0.9554169 = 0.019152. The fourth decimal of that
  margin is not determined at the accuracy of the extrapolation, so the paper says it "exceeds 0.019".
- The random-polytope margins, 0.1286–0.1733, are quoted as "between 0.12 and 0.18". A1's proposed "0.13 and 0.17" does not
  enclose them.

**Statistics.**
- The largest deficit ratio is 0.69119 (octahedron), quoted as 0.691, so c₃ ≈ 0.69.
- The largest exponent is 0.63507 (octahedron), quoted as 0.635.
- Bias of the old grid method: from +0.00136 (prism) to +0.00821 (octahedron) for the polytopes, quoted as "1.3·10⁻³ to
  8.3·10⁻³"; from +8.5·10⁻⁵ (ℓ₃) to +6.6·10⁻⁴ (ℓ₁.₂) for the other five bodies, quoted as "8·10⁻⁵ to 7·10⁻⁴".
- The new ball control, 4·10⁻⁶, is A1's (`polytope3d_check.txt`: 0.9999967 at N = 8·10⁵).

**Superseded outputs.** §7 (l. 496) states which outputs the new values replace. The files themselves are unchanged.
- `santalo_3d.txt` and `santalo_3d.json`: the values for the 15 bodies. The ball and ellipsoid controls stay, as controls of
  the old method.
- `deficit_ratio_check.txt`: line 7.
- `writer_checks.txt`: lines 14, 15, 18–27 and 32.

**Mechanism.** A1's F8 text and the docstring of `polytope3d_all.py` speak of "ridges" of IK over the great circles v^⊥. The
paper does not use that description:
- Across v^⊥ the section function is C¹, since a vertex crossing contributes a term of order t₊².
- By Lemma 2.2 the kinks are at the directions u with an edge in u^⊥. A1's samples of the circle intersections include these
  directions, so A1's values are unaffected.

The paper uses A2's description, conical points of IK.

### Least-squares restarts (A1 F9, A2 F10)

| statement in §5.3 (l. 451) | value | source |
|---|---|---|
| n = 3: a restart from the end point reaches the ball | after 57 evaluations, residual 2.2·10⁻¹⁶ | both audits (the original record says 64) |
| n = 4: single runs of 3000 and 6000 further evaluations | 5.936·10⁻³ and 5.418·10⁻³ | A1 (equal to the original record) and A2 |
| n = 4: a restart with 600 evaluations | 7.549·10⁻³ | both audits |
| n = 4: a second restart, from that point | the ball after 47 evaluations (1.1·10⁻¹⁶) | A2 |
| T from the bodies of both end points, 40 steps | 3.360·10⁻⁸ (n = 3) and 8.861·10⁻¹² (n = 4) | A2; A1 has 3.696·10⁻⁵ after 10 steps for n = 4 |

The v1 reading "local minimum" is removed: "So neither run stopped at a local minimum of the penalized problem."

### Proposition D literature (A1 F10, A2 F5, A2 F8)

- **ANRY21 §9**, read in the arXiv source (`BP58-arxiv.tex`, l. 892–916). The operator is
  𝔐Z_m = −(n−1)𝓡Z_m = −(n−1)(−1)^{m/2}·1·3⋯(m−1)/((n−1)(n+1)⋯(n+m−3))·Z_m for even m ≥ 4, and 0 otherwise; it is shown to be
  "a strong contraction". This is the paper's formula for (n−1)λ_k, with the opposite sign.
- **Spe26**, checked by the writer on arXiv.
  - Title as in the bibitem.
  - Theorem 1.2: the linearization of I at the ball multiplies degree-d harmonics by (n−1)μ_d, with (n−1)μ₄ = 3/(n+1). The
    multipliers σ_d of I² decrease strictly for d ≥ 4, and the gap is (n−2)(n+4)/(n+1)².
  - Corollary 1.5: in an H^s-neighbourhood of the ball the non-ellipsoidal part contracts with ratio at most 3/(n+1) + o(1) per
    application of I.
  - It is cited neutrally as a preprint. Both audits report that it does not treat the volume product.
- **Placement.**
  - l. 82: the known results.
  - l. 152: the credit, and the sentence that the second-order expansion is new.
  - l. 154: the novelty list and the search list.
  - l. 430: "see also" in the proof of Proposition D.
  - l. 448: the rate in §5.2.
  - l. 460: Proposition D as an upper bound.
  - l. 549: the bibitem.

### Optional suggestions

Applied:
- **A1 S1 = A2 S4** (abstract, l. 50): "… with a real-analytic meridian is an ellipsoid; so is one whose meridian is a Radon
  curve". The Radon case has its own proof.
- **A1 S2** (§5.6, l. 466): "with u normal to the plane through the origin and an edge, so that the edge lies in u^⊥".
- **A1 S5, applied in §7 instead of the script** (l. 496): §7 says that the error estimate in the docstring of `santalo_3d.py`
  does not hold for polytopes. The original script stays byte-identical.
- **A1 S6** (§5.3, l. 451): "a penalty for h″+h < 0 at 400 points". Verified in `newton_rev.py`, where `a2 = np.linspace(0,
  np.pi/2, 400)`.
- **A2 S1**: merged into A1 F2.
- **A2 S2** (l. 58): "(equation tag renamed)". Verified in `BP58-arxiv.tex` (l. 314–322): the quoted problem contains no
  reference, and its equation label `as1` becomes (BP5).
- **A2 S3** (l. 74): the opening words "Lastly, it is worthwhile mentioning", verified by the writer in the arXiv HTML of MSY25
  (§9.2).
- **A2 S5**: merged into A1 F6.
- **A2 S7** (Corollary 2.7(b), l. 226): one w with F(B, w) a point, which exists for almost every w by almost-everywhere
  differentiability and [Sch14, Corollary 1.7.3]. The same claim was adjusted in 2.7(c) ("a unit vector w ∈ H chosen as in
  (b)") and in Remark 2.8 ("as in the proof of Corollary 2.7(b)").
- **A2 S8** (§6, l. 474): the linearized Lemma F is now proved by the multipliers: f + (n−1)𝓡f = const multiplies degree k by
  1 + (n−1)λ_k, which vanishes only for k = 2. The unproved clause "Its smooth solutions are analytic" is removed. The remark
  that the Taylor recursion of the ODE system terminates after the quadratic term is kept; A1 S4 derived that recursion.
- **A2 S9** (§6, l. 476): "is stated for n ≥ 4 and fails in general for n = 3 [AK15, Remark 3.6]". This uses the journal
  numbering from A1's reading; A2 gave the arXiv "Remark 1".
- **A2 S10** (§5.5, l. 463): "Numerically, the answer is also negative for convex bodies of revolution close to the ball."

Skipped:
- **A1 S3 = A2 S6** (a reference for "the ℓ_{3/2}-ball in ℝ³ is not a zonoid"): no locator could be checked against a source
  here, and A1's "[Sch14, §3.5 and its notes]" is unverified. The example stays as stated.
- **A1 S4** (the explicit Taylor recursion for the linearized Lemma F): superseded by the multiplier proof of A2 S8.
- **A1 S5 in the script itself**: it was applied in §7 instead (above), so that the original script stays unchanged.

The writer also added one provenance sentence to §1.4 (l. 156): two further audits of a first version led to the corrected
ℝ³ values, the citation corrections and the reproduced restarts, and their scripts are in §7.

### Files copied into `code/`

The 13 files were copied with `cp -p`, unchanged. Their labels in §7 are "(paper audit 1)" and "(paper audit 2)".

| file | origin | md5 |
|---|---|---|
| `polytope3d_check.py` | `code_audit1/` | `71f4655f7dfad5807cb200cf05c4860f` |
| `polytope3d_check.txt` | `code_audit1/` | `ae80a7440329dfa9c4f19e7c60300faf` |
| `polytope3d_all.py` | `code_audit1/` | `1e12ebb19435a5be1d3727d1b6ced199` |
| `polytope3d_all.txt` | `code_audit1/` | `3f673aa88d1c649b8d92dd425193a267` |
| `smooth3d_check.py` | `code_audit1/` | `1e71146b263f4d2cec0624009f22a965` |
| `smooth3d_check.txt` | `code_audit1/` | `e024a36bc6eea671f58f4c25135bf5ec` |
| `ls_followup_check.py` | `code_audit1/` | `70b37378533c2fa3be5d10bb04d29d7d` |
| `ls_followup_check.txt` | `code_audit1/` | `9e3602d6e0b83f77000b36e0100c7a78` |
| `santalo3d_polytopes.py` | `code_audit2/` | `097b78acde43ffed2025edf3768a4732` |
| `santalo3d_polytopes.txt` | `code_audit2/` | `8975a74bde919760af186231ffa1f807` |
| `santalo3d_polytopes_fine_random_polytope_1.txt` | `code_audit2/` | `d6aa9df39a6c768f4d673cc69f5cd466` |
| `ls_restart.py` | `code_audit2/` | `5a46a0d2de038fb48fd223ce712cf7a5` |
| `ls_restart.txt` | `code_audit2/` | `b6f01037b5095e3ee3805aee0418d554` |

- **Rerun from inside `code/`.** The writer reran all six scripts in a copy of `code/` with the 13 files added
  (`/tmp/bp5-r1-run/code`), single-threaded, six in parallel. `santalo3d_polytopes.py` was run twice: without arguments, and
  with `fine random_polytope_1 128 512`.
  - Wall times under that load: `polytope3d_check.py` 100 s, `smooth3d_check.py` 150 s, `santalo3d_polytopes.py` (both runs)
    157 s, `ls_restart.py` 372 s, `polytope3d_all.py` 404 s, `ls_followup_check.py` 413 s. So §7's "longest runs" sentence
    stands.
  - All outputs are byte-identical to the stored ones except `ls_restart.txt`, line 14: 8.860·10⁻¹² against the stored
    8.861·10⁻¹², the rounding-level difference A2 reported.
  - No bytecode was written.
- **Not copied:**
  - A1's `check_fixes`, `conjS_sample_check`, `propD_check` and `verify_numbers`;
  - A2's `kink_check`, `propD_check`, `santalo3d_refine*` and `santalo_check`.

  The paper quotes no number that only these files contain.

### For the confirmation round

1. **AK15 numbering.** The journal numbering "Theorem 3.5" and "Remark 3.6" comes from A1's reading of the published version,
   which the writer did not see. A2 quoted the arXiv numbering (Theorem 1, Remark 1).
2. **§5.3 merges both reproductions** (table above). The second run is now said not to have stopped at a local minimum, against
   A1's proposed wording.
3. **§5.4 rewrite.** Please check:
   - the attribution of the polytope values to both audits and of the other five bodies to A1;
   - "less than 1.5·10⁻⁴" and "agree to 10⁻⁵";
   - "exceeds 0.019";
   - the conical-point explanation, and that A1's "ridges" wording is not used.
4. **Writer-initiated changes:** the rounding at l. 445 and 458; "largest value 0.635"; the a.e. adjustment in Corollary 2.7(c)
   and Remark 2.8; the provenance sentence in §1.4.
5. **Spektor's statements and title** were checked on arXiv by the writer. The new §1.2 sentence says that the linearization of
   I multiplies even harmonics by (n−1)λ_k. This is the computation in the proof of Proposition D.

### Version 1 flagged items, updated

- Item 1 ("not seen by the writer").
  - AK15 is now cited in the journal numbering, from A1. KYZ11 Theorem 5 is in the arXiv numbering, verified by both audits.
  - The writer has now checked the MSY25 §9.2 sentence and Spe26 on arXiv.
- Item 2 (the KYZ11 arXiv number) is **resolved**. A1 checked the arXiv record and the DOI metadata: arXiv:1006.1546 is Kim,
  Yaskin and Zvavitch. The other attribution in `targets/intersection-twisted/audit_hostile.md` is wrong.
- Item 3 (the restart was not reproduced) is **resolved** by `ls_followup_check.py` and `ls_restart.py`.
- Item 7: c₃ ≈ 0.69, not 0.67.
- The record below refers to v1 line numbers and v1 locators. Where it differs from this section, this section applies.

---

## Version 1 record

Version 1 status (superseded): Version 1 (draft, 2026-12-10, 01:25 UTC). `main.tex` md5 `acb3b45dc8d9e1ca294b4bb3d2bbfc88`,
`main.pdf` md5 `f3bec709d01d1fe8ac8ea54cc48ab7b6`, 14 pp.

- Title: *The fifth Busemann–Petty problem: faces of solutions and bodies of revolution*
- Problem: N112, the fifth Busemann–Petty problem: if h_K(θ)·vol_{n−1}(K ∩ θ^⊥) is constant, must K be an ellipsoid?
  ([ANRY21, §1, Problem 5]; equivalently IK = CK°). **The problem is not solved** (verdict PARTIAL (modest) in `AUDIT.md`).
  **N113 (the eighth problem): no progress is claimed.** The relations in Remark 4.1 are labelled known in substance. The paper proves:
  - Theorem A (restated as Theorem 2.4): the kink-balance identity. Every face is a point or a translate of an explicit
    (n−1)-dimensional strictly convex zonoid, and a facet with normal u occurs iff σ_u{ω_u > 0} > 0.
  - Theorem B: for n ≥ 4, solutions that are bodies of revolution are strictly convex (Theorem A + [AK15, Theorem 1]).
  - Theorem C: bodies of revolution in R⁴.
    - (a), (b): the support-function expansions at the equatorial and polar normals, with curvature radii Z²/R and R²/Z at
      points where the meridian is twice differentiable.
    - (c): a meridian that is C^∞ near the pole and the equator has infinite-order contact with E_{R,Z} there.
    - (d): a real-analytic meridian gives E_{R,Z}. (e): a Radon meridian gives E_{R,Z}.
  - Proposition D, **[formal]**: the second-order expansion of Ψ(IK) − Ψ(K) at the ball has positive coefficients.
  - Conjecture S (Ψ(IK) ≥ Ψ(K)) is supported by **[numerical]** evidence: 271 computed cases, 266 of them distinct.
- Credited:
  - known: polytopes [Cam99, Zha99] and double cones [MM12, Theorem 8];
  - known in substance: cylinders (Brunn, Remark 2.8), "the equator is not a ridge" ([AK15, Theorem 1] + (1.1)), and Remark 4.1(a)–(c);
  - the Banach–Mazur question of §5.5 is from [KYZ11].
- Open (§6): Lemma F; n = 3 (a polar disc with an equatorial ridge); curvature for n ≥ 5; odd n and n ≥ 6; regularity
  (strict convexity and C¹) of general solutions; Conjecture S and its quantitative form; the problem itself.
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`. The
  acknowledgment is exactly the prescribed acknowledgment sentence. It is the only place in `main.tex` and
  the PDF text where a company or product name appears; there are no affiliations, addresses or e-mail addresses.

## Sources (md5)

| source | md5 | use |
|---|---|---|
| `targets/busemann-petty-5-8/AUDIT.md` | `3e9b5399fa3fae5673dab6499fef48cb` | coordinator's verdict (N112 PARTIAL (modest); N113 no progress); list of fixes |
| `targets/busemann-petty-5-8/NOTE.md` | `fdcdd2f4bca637c4288fe391d94a4723` | problem, literature, results table, Lemma F |
| `targets/busemann-petty-5-8/constructor_A.md` | `a8cf70e6205359e1eedd20ff713304a2` | original write-up ("C" below) |
| `targets/busemann-petty-5-8/audit_hostile_A.md` | `912cb03fb34aeff130ba779da899d9d1` | hostile audit; every fix applied (table below) |
| `targets/busemann-petty-5-8/blind_reconstruction_A.md` | `a926475c32e722f482e89311296b7964` | blind reconstruction ("R" below); adopted arguments (below) |
| `targets/busemann-petty-5-8/blind_statements_A.md` | `18a098b5af7dfb4b7e59b2c7ff96b470` | statements R1–R6 given to the blind pass |
| `problems/N112-the-fifth-busemann-petty-problem/problem.tex` | `586b8bb5f26369656c822f512520e169` | problem source; MSY quotation (§1.1); bibliographic data |
| `data/src/P130/BP58-arxiv.tex` | `b238a3e28ad1a0e0e7bdf381b474c22d` | ANRY21 arXiv source: Problem 5 quotation, (1.1), [ANRY21, Theorem 1]; Bir35, FNRZ11 data |
| `paper/projection-body-fixed-points/STATUS.md` | `a1eb5d548eb0baf9c03470e2a3e6dd02` | house style (this file) |
| `paper/projection-body-fixed-points/main.tex` | `5551037452e18bcca0cd0db5039bd6e1` | house style |
| `paper/central-section-perimeters/main.tex` | `3df6f5019e1f845581e63ec0bb321f58` | house style |
| `code_A/`, `code_hostile_A/`, `code_blind_A/` | per file, see Code | scripts copied into `code/` |

Bibliographic data (20 entries, all cited):
- from `problem.tex`: ANRY21, ANRY23, BP56, Day47, Lut93 and MSY25;
- from the hostile audit: AK15, Cam99, MM12 and KYZ11 (KYZ11 without its arXiv number; see Flagged items);
- from the blind reconstruction: MdP14, Caf90a and Caf90b; from `constructor_A.md`: Zha99 and Pet85;
- from `BP58-arxiv.tex` (commented bibitems): Bir35 and FNRZ11 (FNRZ11 is also identical to the entry in other papers in `paper/`);
- as in other papers in `paper/`: Sch14, Gar26 and Bus49.
- Written from memory: the editors of ANRY23 (Koldobsky and Volberg), "Vol. A" in Lut93 and the proceedings title in Pet85.

## Files and checksums

| file | md5 | notes |
|---|---|---|
| `main.tex` | `acb3b45dc8d9e1ca294b4bb3d2bbfc88` | amsart, house style, 546 lines |
| `main.pdf` | `f3bec709d01d1fe8ac8ea54cc48ab7b6` | **14 pages**, 434618 bytes |
| `STATUS.md` | | this file |
| `code/` | see "Code" | 15 Python scripts, 14 text outputs, 6 JSON outputs; no `.out`, no `__pycache__` |

- **Build.** pdfTeX (TeX Live, Debian), **four passes** in the scratch directory `/tmp/bp5-build`, each with exit code 0. Only
  `main.pdf` was copied back.
  - No LaTeX warnings, no undefined references or citations, no multiply defined labels.
  - **No overfull boxes** and no underfull boxes. All fonts are embedded.
  - pdfTeX writes a creation date into the PDF, so a rebuild changes the md5 of `main.pdf`.
- **PDF metadata.** Title "The fifth Busemann-Petty problem: faces of solutions and bodies of revolution", Author "Curated by
  Paata Ivanisvili". Creator, Producer, Subject and Keywords are empty.
- **Numbering.** Theorem-like environments share the equation counter within each section.
  - Theorems A, B, C and Proposition D carry letters. Conjecture S and Lemma F ("open") are unnumbered.
  - (BP5) is a tagged display.

## Contents and numbering map

Paper ↔ original write-up (`constructor_A.md`, "C") ↔ blind reconstruction ("R") ↔ hostile verdict.

| paper | content | C | R | hostile verdict | status in paper |
|---|---|---|---|---|---|
| (BP5), (1.1) | problem; IK = CK° | NOTE §1 | — | — | quoted from [ANRY21, §1, §2] |
| Thm A = Thm 2.4, (1.2), (1.3) | kink-balance identity; faces are points or translates of strictly convex zonoids | Thm 1.2 | R1 | VALID WITH FIXES (M1) | new as far as we can tell |
| Lemma 2.2, (2.1), (2.3) | one-sided derivatives of the section function | Lemma 1.1 | R1 (map φ_t adopted) | VALID | elementary; new as far as we can tell |
| Rem. 2.5 | cube | Rem. 1.3 | — | VALID | closed form checked by the writer |
| Cor. 2.6 | no faces of dimension 1, …, n−2; non-exposed faces | Thm 1.2(ii) | R1 | M1 applied | new as far as we can tell |
| Cor. 2.7 | exclusions (a)–(e) | Cor. 1.4, Rem. 2.5 | R1 (polytopes) | VALID; credit S1, S2; (d) from M7 | (a) [Cam99, Zha99]; (b) [MM12, Thm 8]; (c) known in substance; ‡ proofs of (b), (c) via Thm A |
| Rem. 2.8 | Brunn argument for cylinders | — | — | S2 | known in substance |
| Cor. 2.9 | C¹ ⇒ strictly convex; strictly convex ⇒ ω_u = 0 a.e. | Cor. 1.5 | R1 | VALID; Mo2 | elementary proof added |
| Cor. 2.10 | revolution: only polar facets; polar facet ⟺ equatorial ridge; r_F = (4/π) Z tan ν₀ (n = 3) | Cor. 1.6 (n = 3) | — | VALID WITH FIXES (M3); general n from S3 | new as far as we can tell |
| Rem. 2.11 | what Thm A leaves for n = 3 | Cor. 1.6 text | — | M7 | "one scalar condition" |
| Lemma 3.1, (3.2), (3.3) | section function; Volterra form; formal n ↓ 2 limit | Lemma 3.1, (3.1) | R3 (n = 4) | VALID | standard computation; n ↓ 2 remark formal |
| Lemma 3.4 | Birkhoff-conjugate pairing | Lemma 3.2 | — | VALID | new as far as we can tell |
| Lemma 3.5, (3.6) | even dimensions: local form | Lemma 3.3 | — | VALID | new as far as we can tell |
| Prop. 3.7 | endpoint identities | Prop. 3.4 | R3 (n = 4) | VALID | new as far as we can tell |
| Thm B, §3.2 | strict convexity, n ≥ 4 | Thm 3.5(b) (n = 4 only) | R3 (n = 4) | VALID; S3 | Thm A + [AK15]; key step known in substance |
| Lemma 3.8, (3.9) | R⁴ reduction HG = ZR³s; no ridge | Thm 3.5, (3.2) | R3 | VALID | |
| Lemma 3.10 | curvature from the support function (flat point allowed) | — | R3 (the κ > 0 / κ = 0 argument) | M2 | R's argument, stated as a lemma |
| Thm C(a), (b) | curvature radii Z²/R and R²/Z | Thm 3.5(a), (c) | R3 | VALID; (c) VALID WITH FIXES (M2) | new; R's proofs adopted |
| Lemmas 3.11, 3.12 | jet structure; relations (i)_k, (ii)_k | Thm 3.6 proof | R4 | VALID WITH FIXES | form from R; support coefficients affine only for k ≥ 2 |
| Thm C(c), (d) | infinite-order contact; analytic case | Thm 3.6 | R4 | VALID WITH FIXES (M2) | positive-curvature hypothesis dropped (R) |
| Thm C(e) | Radon meridians | Prop. 3.8 | R5 | VALID | R's proof adopted |
| Rem. 3.13 | why the method stops | Rem. 3.7; "Why only n = 4" | — | no claim | item (2) is a formal count, stated as such |
| Prop. D, §4 | second-order expansion of Ψ | Prop. 2.7 | R6 | VALID WITH FIXES (M4) | **[formal]**; new as far as we can tell |
| Conj. S, §4 | Santaló monotonicity of I; consequences | Conj. S | — | correctly labelled; M5 | conjecture |
| Rem. 4.1 | (a) BP8 regularity, (b) BP5 + BP8, (c) K and K° both BP5 | Prop. 2.1, 2.2, Cor. 2.3, 2.4 | R2 | VALID; Mo3 | known in substance; no progress on BP8 |
| §5.1–5.4 | model, iteration, least squares, volume product | §4 | — | VALID WITH FIXES (M6) | **[numerical]** |
| §5.5 | Banach–Mazur distance | Prop. 2.6 | — | VALID as labelled; Mo1 | **[numerical]**; question from [KYZ11] |
| §5.6 | checks of the proofs | — | R1, R3, R4, R6 scripts | hostile scripts | **[numerical]** / exact computer algebra |
| Lemma F, §6 | flat perturbations in R⁴ | Lemma F (§6) | — | — | **open**; linearized version from C §3, checked by the hostile |
| §7 | computations | — | — | — | file list |

## Hostile fixes (`audit_hostile_A.md`)

Line numbers refer to `main.tex` (546 lines).

| fix | item | where applied |
|---|---|---|
| S1 | polytopes known for all n ≥ 3: Campi (n = 3), Zhang (n ≥ 4) | abstract (l. 50); §1.2 (l. 84); §1.4 (l. 152); Cor. 2.7(a) (l. 217); bib Cam99 |
| S2 | double cones known [MM12, Thm 8]; cylinders known in substance (Brunn) | abstract; §1.2 (l. 84); §1.4 (l. 152); Cor. 2.7(b), (c) (ll. 218–219); Rem. 2.8 (l. 230), with [MM12, Theorem 3] and [MM12, inequality (3)] |
| S3 | strict convexity for all n ≥ 4 via Thm A + [AK15, Thm 1]; "equator not a ridge" known in substance | abstract; §1.2 (l. 86); Thm B (l. 114); §1.4 (ll. 152, 154); §3.2 (l. 324); §6 "Dimension three" (l. 472) |
| Mo1 | Banach–Mazur question from [KYZ11], with their Thm 5 | §1.4 (l. 152); §5.5 (l. 459) |
| Mo2 | elementary proof of C¹ ⇒ strictly convex | Cor. 2.9 proof (l. 238) |
| Mo3 | Cor. 2.4 of C known in substance (the MSY Cor. 1.2 step) | Rem. 4.1(c) (l. 438), with "see also [Gar26, Problem 8.7]" (the hostile read Gar26 in full) |
| M1 | non-exposed faces | Cor. 2.6 proof (l. 211) |
| M2 | possible flat point at the pole | Lemma 3.10 (l. 343); proof of Thm C(b) (l. 364); proof of Thm C(c) uses (a), (b) for positive curvature (l. 367) |
| M3 | face classification for bodies of revolution | Cor. 2.10 proof (l. 248): countably many facets, then rotation invariance |
| M4 | Prop. D is a formal second-order expansion, not local monotonicity | Prop. D tagged [formal], with the explanation after it (ll. 135–144); §4 title |
| M5 | Conjecture S ⇒ MSY only for origin-symmetric convex bodies | §1.3 (l. 148); §4 (l. 435) |
| M6 | c₃ ≈ 0.67 (deficit ratio), not 0.62 (which is the exponent q) | §5.4 (l. 456): 0.670 (octahedron), 0.601, 0.392, 0.282, 0.216 for revolution, q ≤ 0.613 |
| M7 | "one scalar relation"; facets are translates of zonoids; ℓ_{3/2} facet excluded for n = 4 | Rem. 2.11 (l. 256); Thm A (l. 95) and l. 112; Cor. 2.7(d) (l. 220) |

Blind items adopted (all named in §1.4):
- the map φ_t(y) = y − t⟨y,w⟩u in the proof of Lemma 2.2;
- the proofs of Theorem C(a), (b): no smoothness is needed for the expansion in (a), a flat point is allowed in (b), and "twice
  differentiable at a point" replaces C²;
- the positive-curvature hypothesis of C's Theorem 3.6 is redundant;
- the form of the jet recursion (Lemmas 3.11, 3.12) and its exact computer-algebra check (`r4_jets.py`);
- the proof of Theorem C(e);
- the regularity-free Petty theorem [MdP14, Theorem 1.1], and Caffarelli's results in the form stated in [MdP14] (Remark 4.1(a), (b)).

## Writer's checks and corrections

- Re-derived by the writer:
  - Lemma 2.2, Theorem 2.4, Corollaries 2.6, 2.7 (including both ‡ proofs) and 2.10 (including r_F);
  - Lemmas 3.1, 3.5 and 3.8, Theorem C(a)–(e), and Proposition D.
- `writer_checks.py` checks, in closed form:
  - c_n;
  - (3.9) and Theorem C(a) for the ellipse (H·G − ZR³s = 0);
  - the multipliers λ_k;
  - Remark 2.5 and the radius in Corollary 2.10.

  It also extracts every summary number of §§5.2–5.5 from the JSON files.
- The closed form A(θ_t) = (4 − |ε|)√(2 + ε²) of Remark 2.5 also matches exact convex-hull section areas of the cube at
  t = 0, ±0.05, 0.2, −0.3 and 0.5, to about 10⁻¹⁵. This was a one-off check outside the repository, so the paper says "small |t|".
- Lemma 3.11: the support-function Taylor coefficients are affine in a_k only for k ≥ 2, because the k = 1 dependence goes
  through r_e = −1/(2a₁). The lemma is stated that way, and the k = 1 values come from Theorem C(a), (b).
- Numbers in the sources corrected in the paper (§5.4, §5.2):
  - C §4.3 reports "Ψ(IK) > Ψ(K) in all 256 bodies-of-revolution cases; the smallest margin is 7.1·10⁻⁶". The value 7.1·10⁻⁶ is
    the minimum within `santalo_random` only. Over all 256 cases the minimum is **3.8·10⁻⁷**, for the band ε = 2·10⁻⁴, w = 0.08
    in R³ from `lyapunov_test`, whose own deficit is 4.5·10⁻⁷.
  - "271/271" counts the cylinder and the double cone in R³ and R⁴ twice: they appear in both `lyapunov_test` and
    `santalo_random`, with identical values. It also counts the R³ cylinder in both codes. So there are 252 distinct
    bodies-of-revolution cases and **266 distinct pairs of a body and a dimension**; the paper gives both counts.
  - `code_A/README.md` says "every iterate is convex to 10⁻⁸". The stored data show that the discrete test passes after 5 and
    after 40 steps in all 30 runs. At step 0 it fails for seven starting bodies in each dimension, among them the non-convex
    bump. The paper says this.

## Code (`code/`; rerun for this paper)

Every script was rerun single-threaded in `/tmp/bp5-run`. The longest were `r4_jets.py` (about 11 min) and `rev_iterate.py`
(about 10 min). Every output that existed before is byte-identical to the stored one in `code_A/`, `code_hostile_A/` or
`code_blind_A/`, with one exception: `lyapunov_test.json`, where two numbers differ by at most 3.7·10⁻¹⁶ relative. The rerun
copy is the one included. `test_rev.txt` (the printed output of `test_rev.py`) and `writer_checks.txt` are new.

| script (source) | md5 | output (md5) |
|---|---|---|
| `rev_tools.py` (C; module, no output) | `71e8cb8f57bbe1e21e7ca9cb51f3d5b6` | — |
| `test_rev.py` (C) | `1a7092b7f151c38803b78275ae90755c` | `test_rev.json` (`c217b93dc4d491edba123f1546fc4374`), `test_rev.txt` (`cc25351fdffd430ae7ae8b3b7957613f`) |
| `rev_iterate.py` (C) | `ff7b1c77e9c88ada3506d2575ed7d1b0` | `rev_iterate_3_4.txt` (`32b1d06b594cbafad241e240756eaad1`), `rev_iterate_3.0_4.0.json` (`67e254b32fa2bcb5fe71eb3291e69bb4`) |
| `newton_rev.py` (C) | `fe9ed43460cefa7f59072d60d2b4286f` | `newton_rev.txt` (`f3c561fc16fe8426ae8219f8ec27b120`), `newton_rev.json` (`20c095d87b018e3f71d028bb9e056d77`) |
| `lyapunov_test.py` (C) | `a7c1c217bc5644b9dc1c1596a51dc143` | `lyapunov_test.txt` (`b198f2a5a2c3fa40ce0e241ce5fe6275`), `lyapunov_test.json` (`da58934748d9d6d7ae1cf391abb3dd3a`; rerun) |
| `santalo_random.py` (C) | `f219a7ff44f62e4f20a339d47ca2676c` | `santalo_random.txt` (`cf1034cf681c552d1d7ec865dff46c36`), `santalo_random.json` (`6efb6deebacb25e7729143e44d6fc77e`) |
| `santalo_3d.py` (C) | `508bcf6264bda2b298b0c51c94a12b25` | `santalo_3d.txt` (`05d2259d3405f91ba5feece62d797f0c`), `santalo_3d.json` (`4ee9401c2119cf08a5328180924dc194`) |
| `kink_formula_check.py` (hostile) | `acca839e8c92740c7a7e583311262bdf` | `kink_formula_check.txt` (`4acbc1fa768f00bfa3fd4d8d597db6cf`) |
| `jet_recursion_check.py` (hostile) | `60166e2aeaa40e16c826e472916f6b90` | `jet_recursion_check.txt` (`3409d05480657f667a708bd1c5a3ef38`) |
| `deficit_ratio_check.py` (hostile; one line changed: reads the JSON files from its own directory instead of `../code_A/`) | `370301e649e22933248d8a49d871a980` | `deficit_ratio_check.txt` (`75aa22b7a8efc3b9e0ac674f333f9cf6`) |
| `r1_check.py` (blind) | `45bcbcdf91a9f5aeb46f3f80acfad3ab` | `r1_check.txt` (`c7ded3b66948096eea0eb8e4950abee1`) |
| `r3_reduction_check.py` (blind) | `b2ec073332b702fcc1da2e6bbd92bab5` | `r3_reduction_check.txt` (`7c9b0730cf213cf1ac61c9bfe1c24446`) |
| `r4_jets.py` (blind) | `221bd8cee08b602d420b23802d8dbff1` | `r4_jets.txt` (`f44dbd22d8cd7f4d79c8f746f2140b4e`) |
| `r6_check.py` (blind) | `91e45cafded002c9032cb51026f8c79b` | `r6_check.txt` (`e03c7b5098b2b56c34dafdbee5cf71ba`) |
| `writer_checks.py` (this paper) | `4987fd34c26ba3019d02161b18dc4fa0` | `writer_checks.txt` (`8f220b91a5a68038aeff45fe6ad3f3c8`) |

Not copied:
- `code_A/README.md`, superseded by the corrections above;
- `code_A/newton_rev_restart.txt`, which has no script;
- the hostile's rerun directory `code_hostile_A/rerun_A/`.

## Flagged items

1. **Not seen by the writer.** These are cited as quoted or described by the audits or the sources:
   - AK15 (Theorem 1), MM12 (Theorems 3 and 8, inequality (3)), Cam99 (abstract), Zha99, KYZ11 (Theorem 5) and Gar26
     (Problem 8.7);
   - MdP14 (Theorem 1.1 and its use of Caffarelli), Pet85, Caf90a and Caf90b;
   - MSY25: Theorem 1.1 and Corollary 1.2, and the §9.2 quotation, which is taken from `problem.tex`;
   - FNRZ11, Bus49, Lut93, Day47, Bir35, BP56 and ANRY23.

   ANRY21 was read in its arXiv source. The Sch14 locators (Theorem 1.7.2, Corollary 1.7.3) are standard and are used the same way
   in other papers in `paper/`.
2. **KYZ11 arXiv number.** The hostile audit gives arXiv:1006.1546, but `targets/intersection-twisted/audit_hostile.md` (l. 418)
   attributes the same number to Koldobsky–Yaskin–Zymonopoulou. The bibitem therefore has no arXiv number.
3. **Least-squares restart not reproduced.** The follow-up computation for the two stalled runs (`code_A/newton_rev_restart.txt`:
   one run reaches the ball after a restart, the other stalls at residual 8.1·10⁻³ and its convex body is iterated to the ball
   by T) has no stored script. It was not rerun and is not included; §5.3 says so.
4. **Source numbers corrected:** the smallest margin (3.8·10⁻⁷, not 7.1·10⁻⁶), the 266 distinct cases among the 271, and the
   convexity test at step 0 (details above).
5. **Hostile S3, wrong parenthetical (not used).** The hostile writes that in R³, I(cylinder) "has a cylindrical equatorial band",
   citing the closed form 1/cos α.
   - That closed form holds for normals within π/4 of the axis, so it describes a **polar facet** of I(cylinder).
   - Near the equator, A(α) sin α < 4 = A(π/2) for α < π/2, so there is no band.
   - The paper does not repeat the claim. The n = 3 case is open either way.
6. **‡ items** (written for the paper; checked by the writer only): the proofs of Corollary 2.7(b) (double cones: the face
   [p, b]) and 2.7(c) (oblique cylinders: the face b + [−v, v]) via Theorem A. Both statements are also known (S2).
7. **Numerical only:**
   - Conjecture S in 271 cases (266 distinct);
   - the iteration and least-squares searches find only the ball;
   - the Banach–Mazur counterexample near the ball (§5.5);
   - c₃ ≈ 0.67 and the other deficit ratios.
8. **Formal only:**
   - Proposition D;
   - the n ↓ 2 limit after (3.3);
   - Remark 3.13(2), a count that is not written out.
9. **Open:**
   - Lemma F;
   - n = 3 (a polar disc with an equatorial ridge);
   - curvature for n ≥ 5;
   - odd n and n ≥ 6;
   - strict convexity and C¹ regularity of general solutions;
   - Conjecture S and its quantitative form;
   - the fifth problem itself.

## Page count (version 1)

14 pages (`main.pdf`, md5 `f3bec709d01d1fe8ac8ea54cc48ab7b6`; `main.tex` md5 `acb3b45dc8d9e1ca294b4bb3d2bbfc88`). Revision 1: 15 pages
(`main.pdf` md5 `33a229b224bec8450d7304aa04eba0ce`; `main.tex` md5 `911fa3274be5d995b36e42207f362549`).
