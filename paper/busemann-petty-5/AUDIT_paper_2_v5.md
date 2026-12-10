# Paper audit 2, version 5: Paper 95, `paper/busemann-petty-5/` (N112)

Title under audit: *The fifth Busemann-Petty problem: faces of solutions, and a positive answer for bodies of revolution in even dimensions*.

Files audited:

- `main.tex`: md5 `2f9adb5f0206ed7afa21ea501c9e490f`, last changed in commit `7bdacedb`.
- `main.pdf` (working tree): md5 `298a4a07b5e04e514bd9727b8ab0da37`, 45 pages.
- `STATUS.md`, section "Version 5".
- The nine new files in `code/`.
- The fifth-pass sources in `targets/busemann-petty-5-8/`: `constructor_E.md`, `audit_hostile_E.md`, `blind_statements_E.md`, `blind_reconstruction_E.md`, `AUDIT.md` (the coordinator's verdict on the fifth pass), and `code_E/`, `code_hostile_E/`, `code_blind_E/`.

I wrote only this file and the scripts in `code_audit2_v5/`. I ran no git write command.

## Verdict: PASS WITH FIXES

The mathematics of the new Section 8 is correct; I checked it at referee level and found no gap. The case n = 4 of Theorem H is proved, so Theorem H now covers every even n ≥ 4. The credits and markers match the fifth-pass record, and all four findings F1–F4 of the hostile audit are carried out. The bibliography is unchanged, and the novelty claim agrees with my own literature search. The build is clean. Rebuilding with the stored creation date reproduces `main.pdf` byte for byte. All five reruns of the new scripts agree byte for byte with the stored outputs.

The four required fixes all concern the accuracy of reported numbers in §9.10 and §11. Three statements there do not match the scripts or their outputs, and one count in §11 is wrong. None of them affects a proof, because the numerics are evidence only and Theorems 8.6, 8.9 and H are not tested numerically.

## Required fixes

Each Old string below occurs exactly once in `main.tex`, and no New string occurs there yet. A copy of `main.tex` with all four fixes applied builds cleanly: four pdflatex passes, no errors, no warnings, no overfull or underfull boxes, no undefined references, no `??`, and 45 pages. `code_audit2_v5/check_fixes_v5.py` checks all of this. Its output:

```
R1: Old occurs 1 time(s), New occurs 0 time(s) in main.tex
R2: Old occurs 1 time(s), New occurs 0 time(s) in main.tex
R3: Old occurs 1 time(s), New occurs 0 time(s) in main.tex
R4: Old occurs 1 time(s), New occurs 0 time(s) in main.tex
pass 1..4: exit code 0
errors 0, warnings 0, over/underfull boxes 0, 'undefined' 0, '??' in PDF text 0, pages 45
ALL CHECKS PASSED
```

### R1 (§9.10): the polygons of `check_E.py`

There are three inaccuracies in this sentence:

- **Number of edges.** `part_A` intersects 5 to 11 random half-planes, given by `rng.integers(5, 12)`, and most of these polygons have a redundant half-plane. I replayed the same random stream (`code_audit2_v5/trace_v5.py`). The 200 polygons have 5 to 9 edges, with distribution {5: 12, 6: 57, 7: 81, 8: 44, 9: 6}. 187 of them have a redundant half-plane. So "with 5 to 11 edges" is wrong.
- **Type of difference quotient.** At random directions the script uses central difference quotients, `(rho(psi+t) - rho(psi-t))/(2t)`, not one-sided ones.
- **Which vertices.** At most six vertex directions per polygon are tested (`idx[:6]`). The count 1188 = 200·6 − 12, where the twelve 5-gons contribute five each. So these are "1188 vertex directions", not "the" vertex directions.

Old:
```latex
On $200$ random convex polygons with $5$ to $11$ edges, the one-sided difference quotients of $\rho$ agree with Lemma~\ref{lem:G1}(a) to relative error $2.2\times10^{-9}$ at random directions and $1.2\times10^{-6}$ at the $1188$ vertex directions.
```
New:
```latex
On $200$ random convex polygons, each the intersection of $5$ to $11$ random half-planes, the central difference quotients of $\rho$ at random directions and the one-sided ones at $1188$ vertex directions agree with Lemma~\ref{lem:G1}(a) to relative errors $2.2\times10^{-9}$ and $1.2\times10^{-6}$.
```

### R2 (§9.10): counts and maxima of `r4_checks.py`

There are two problems in this passage:

- **Number of polygons.** For each seed the script draws 300 polygons (`npoly=300`). It then discards every polygon with an edge within distance 0.05 of the origin (`return None` / `continue`). My replay keeps 283 polygons for seed 5 and 287 for seed 6. The replay reproduces the printed counts of 10000 and 10112 one-sided derivatives exactly.
- **Rounding in the wrong direction.** The stored maximum for seed 5 is `1.32e-19`, so "at most 1.3×10⁻¹⁹" is false. "At most 2.6×10⁻³¹" is a true bound, but the stored values are `2.1e-31` and `2.53e-31`. The New text uses the printed values throughout.

If the authors prefer counts that can be read directly from the script, "of up to $300$ random polygons" is also acceptable.

Old:
```latex
one-sided derivatives of $300$ random polygons, with discrepancies of at most $1.3\times10^{-19}$ and $4.2\times10^{-20}$, and for $240$ derivatives of $40$ random smooth bodies, with discrepancies of at most $2.6\times10^{-31}$;
```
New:
```latex
one-sided derivatives of $283$ and $287$ random polygons, with discrepancies of at most $1.32\times10^{-19}$ and $4.19\times10^{-20}$, and for $240$ derivatives of $40$ random smooth bodies, with discrepancies of at most $2.53\times10^{-31}$;
```

### R3 (§9.10): step (ii) of the proof of Theorem 8.6

The text claims the largest ratio for each body lies between 0.54 and 0.93. The printed per-body maxima are:

- from `ell_e_examples.txt`: 0.927 (p = 1.1), 0.737 (p = 1.3), 0.541 (p = 1.6) and 0.828 (the logarithmic example);
- from `check_E.txt`: only the overall maximum, 0.837, for p ∈ {1.2, 1.5, 1.8, 2.5, 4}.

With audit lines inserted that leave the random stream and every stored line unchanged, the per-p maxima in `check_E.py` are 0.8368, 0.5814, 0.5035, 0.5154 and 0.5724. So the bodies with p = 1.8 and p = 2.5 fall below 0.54, and the claimed range is false. The New text states only what the outputs print.

Old:
```latex
showed no violation, with largest ratios of the two sides between $0.54$ and $0.93$.
```
New:
```latex
showed no violation; the largest ratio of the two sides was $0.93$.
```

### R4 (§11): number of scripts

The fifth pass has four scripts: `check_E.py`, `ell_e_examples.py`, `polygons_G1_mon_L.py` and `r4_checks.py`. All four print their output, and none writes a file; my reruns found no new files.

Old:
```latex
for these three scripts the output is the printed output.
```
New:
```latex
for these four scripts the output is the printed output.
```

## Optional suggestions (not required)

Each Old string below also occurs exactly once.

- **O1 (§11, `r4_checks.py` item).** On smooth bodies the script tests only Lemma 8.2(a); Lemma 8.1(b) and Lemma 7.3 are tested on polygons only.
  - Old: `Lemmas~\ref{lem:G1}(a) and~\ref{lem:mono}(b) and the local form of Lemma~\ref{lem:sameangle} on random polygons and smooth bodies, and \eqref{eq:R4} for ellipses;`
  - New: `Lemma~\ref{lem:G1}(a) on random polygons and smooth bodies, Lemma~\ref{lem:mono}(b) and the local form of Lemma~\ref{lem:sameangle} on random polygons, and \eqref{eq:R4} for ellipses;`
- **O2 (Remark 8.10(1)).** By the end, the proof shows that no such configuration exists. "is not excluded a priori" says what is meant more precisely than "may occur".
  - Old: `(1) A corner of $\partial M$ at the point of tangency $e(a)$ may occur on the side from which the crossings do not accumulate.`
  - New: `(1) A corner of $\partial M$ at the point of tangency $e(a)$ is not excluded a priori on the side from which the crossings do not accumulate.`
- **O3 (credits for version 5).** The credits say the proof of Lemma 8.3 states that the angles at which tan is evaluated "stay below π/2". The proof in fact keeps them below π/4 (δ < π/8). The statement is true as written; this is for information only.
- **O4 (§9.10).** The "relative errors" of the polygon tests are the scaled errors |q − p|/(1 + |p|), which the hostile output calls "scaled error". Either word is acceptable.

## What I verified

### 1. Consistency

- **Abstract and introduction.** The abstract and Theorem H agree: every even n ≥ 4, no regularity assumed. Theorem E is unchanged; part (b), for even n ≥ 6, is consistent with the new text in the introduction ("the method of Theorem C … cannot close"). The paragraph after Theorem L now says Theorem H excludes the flat perturbations and that Lemma F holds (Corollary 8.11).
- **Removed results.** Proposition 7.15 of version 4 and Theorem H(b) are gone. Remark 8.12 describes them accurately and correctly calls them superseded.
- **Leftover references.** No reference to Theorem H(a) or H(b), to Lemma F or N₄ as open results, or to `prop:n4` remains. The two former lemmas appear only as Corollary 8.11(a),(b), "of the earlier versions", and in Remark 8.12 and §10.
- **Open problems.** §10 lists bodies that are not of revolution, and R³ and odd n ≥ 5 beyond the Radon case. This matches the "open" list of AUDIT.md, where N112 stays PARTIAL.
- **Cross-references.** Every `\ref`, `\eqref` and `\cite` resolves. A few labels are never referenced, which is harmless. Numbering in §8 runs from 8.1 to 8.12 without gaps, and §§9.10 and 11 are consistent with §8.

### 2. Credits and markers, against AUDIT.md and the fifth-pass files

- **F1.** One constant serves both base points in Lemma 8.5(c), with s₀ = min(sin(a − x₀), sin(b − x₀)).
- **F2.** The constructor's sentence "Hence Step 4 could use the local constant at the pole instead" is dropped from Remark 8.8, and the credits say so accurately.
- **F3.** The proof of Lemma 8.3 states the bound on the angles.
- **F4.** The version-5 novelty paragraph matches §5 of the hostile audit: arXiv searches, the works citing ANRY21, and recent preprints.
- **Routes.** The ends argument comes from the blind reconstruction: its proof of R1 has the same structure as the proof of Theorem 8.6. The interior argument follows the write-up, with the blind's Lemma 1.3 as Lemma 8.1(b). The exact formula in Lemma 8.2(a) comes from the blind reconstruction.
- **Blind reconstruction.** The paper describes accurately the statements the blind saw, the cautions it was given and its reading list (the first four passes and version 4, but not the write-up or the hostile audit of the fifth pass).
- **Classical lemmas.** Lemmas 8.1–8.3 (G1 and G2 in AUDIT.md) are credited as classical: [Sch14, Thm 1.7.2], applied to the gauge function, which is the support function of K°, together with the semicontinuity of normal cones and Lemma 6.1.
- **Markers.** The dagger appears only on Remark 8.8, which the hostile audit alone checked. Removing the dagger from Lemma 7.3 is justified: blind D wrote it, hostile E rated it VALID, and blind E's Lemma 1.5 reproves it independently. The paper says so in its credits. This is the same practice as for Proposition 7.4 (`prop:accum`), whose dagger was removed in version 4.

### 3. Literature search (my own, brief)

Queries covered: the fifth Busemann–Petty problem in general and for bodies of revolution; recent arXiv work on the Busemann–Petty problems; work by Alfonseca, Kim, Nazarov, Ryabogin, Yaskin and Zvavitch; and fixed points of the intersection body operator.

Findings:

- ANRY21 (Adv. Math. 390, 107920; arXiv:2101.08384) gives the local result near the ball. The ANRY23 survey presents it as a local version of the problem.
- The same four authors announced, in a 2024 workshop talk, a local result for the *dual* problem.
- MSY25 (Invent. Math. 241 (2025) 509–558; arXiv:2408.08171) proves that I²K = cK iff K is a centered ellipsoid, and that IK = cK iff K is a ball. (BP5) is IK = cK°, so the paper's phrase "the different equation I²K = cK" is accurate.
- A 2024 paper in Aequationes Math. restates the fifth problem as open, with only the local result known.
- The 2026 preprints arXiv:2608.29505, arXiv:2608.05621 and arXiv:2512.13555 concern other Busemann–Petty-type problems.

I found no global result on (BP5) and none for bodies of revolution. This is consistent with the claim "as far as we can tell, the case n = 4 of Theorem H is new". G1 and G2 are rightly called classical.

### 4. Bibliography

The bibliography is byte-identical to version 4; there are no new or changed entries. I spot-checked ANRY21 and MSY25 again: volume, pages and arXiv numbers are correct. The only DOIs are the three of version 4.

### 5. Section 8 at referee level

I checked the following and found no error:

- **Lemma 8.1(a),(b)**, including the form with support points.
- **Lemma 8.2(a),(b).** The gauge argument gives ρ′(ψ±) = −ρ tan(β± − ψ), consistent with equation (2.1) and [Sch14, Thm 1.7.2].
- **Lemma 8.3.** With δ < π/8 all angles stay below π/4.
- **B(π/2) = {π/2}**, from Lemma 3.8.
- **Equation (8.4)**: sη = ∫₀ˢ(g − 1) and η + sη′ = g − 1.
- **Lemma 8.5(a)–(c).**
- **Theorem 8.6.** c₀ does not depend on y. The constants are chosen in the order c₀, then C\*, then ε, so the absorption with factor ε + Λ_e((1 + c₀)ε) is not circular.
- **Remark 8.8**, including the computation of η and g.
- **Theorem 8.9:**
  - Step 1: the mean value theorem and the decreasing homeomorphism.
  - Step 3: B(a) on the accumulating side.
  - Step 4: σ(γ) ≥ a from Lemma 8.1(b), and x₀ + δ(x₀) < π/2.
  - Step 5: κ ≤ 1/4, then the factor 5/3, then Gronwall.
  - The final one-sided transfer under α ↦ π/2 − α.
- **The proof of Theorem H for n = 4 (§8.5), Corollary 8.11 and Remark 8.12.**

### 6. Code

- **md5s and sizes.** All nine new files match the STATUS table: check_E.py 7083 bytes, `9ca2f1bc…`; check_E.txt 1470, `e77cc6f0…`; ell_e_examples.py 7489, `c042375b…`; ell_e_examples.txt 1547, `7c21d69b…`; polygons_G1_mon_L.py 7588, `bae5a6e4…`; polygons_G1_mon_L.txt 310, `c589820a…`; r4_checks.py 9727, `c692c508…`; r4_checks_seed5.txt 500, `a200efd0…`; r4_checks_seed6.txt 501, `baa9edcc…`.
- **Sources.** Each file is byte-identical (`cmp`) to its source in `code_E/`, `code_hostile_E/` or `code_blind_E/`.
- **File sizes.** `code/` has 120 files; the largest is 27,479 bytes, so none exceeds 1 MB.
- **Reruns** (`code_audit2_v5/rerun_v5.sh`): one thread, sequential, each from a fresh copy. All five outputs are IDENTICAL to the stored ones, with empty stderr and no new files. For `r4_checks.py` the comparison drops the four shell timing lines at the end of each stored output. Wall times were 0.7, 1.2, 2.3, 178 and 192 s, so all runs were under 5 minutes and none was skipped. The first run's timing column failed because `bc` is missing, so the two r4_checks times come from file timestamps. The script now uses awk, and a second run of the three quick scripts printed 0.7, 1.2 and 2.3 s.
- **Traceability.** Every number in §9.10 and §11 traces to the stored outputs, except the four items fixed by R1–R4. The extra numbers behind those fixes come from `code_audit2_v5/trace_v5.py`, which runs in about 8 s and leaves `code/` untouched.

### 7. Title

The title is accurate and not overstated. "Faces of solutions" refers to Theorem A and its corollaries. "A positive answer for bodies of revolution in even dimensions" is Theorem H, for every even n ≥ 4, which is the range in which (BP5) is posed. The odd case n ≥ 5 is correctly left open in §10.

### 8. Build and formalities

- **Build.** Four pdflatex passes in a fresh `/tmp` directory: no errors; the only log line containing "warning" is the infwarerr package banner; no overfull or underfull boxes, no undefined references, no `??` in the PDF text; 45 pages.
- **Reproducibility.** The PDF text equals that of the stored `main.pdf`. With `SOURCE_DATE_EPOCH` set to the stored creation date, the build reproduces `main.pdf` byte for byte (md5 `298a4a07…`).
- **Formalities:**
  - `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is present.
  - `pdfauthor={Curated by Paata Ivanisvili}` is set, with pdfcreator and pdfproducer empty.
  - The required acknowledgment sentence occurs exactly once, in both the source and the PDF.
  - There are no other company names, e-mail addresses or affiliations.
  - There are no URLs; besides the three DOIs, only arXiv identifiers appear.

## Scripts written (`code_audit2_v5/`, each under 5 KB)

- `rerun_v5.sh`: reruns the five stored outputs on one thread and compares them.
- `trace_v5.py`: computes the edge counts and per-p maxima in `check_E.py`, and the number of polygons kept by `r4_checks.py`.
- `check_fixes_v5.py`: checks that each Old string occurs exactly once and that the patched copy builds cleanly with four passes.

## Confirmation of revision 1

**Result: PASS.** Revision 1 is commit `d668d8d3`: `main.tex` md5 `2b7a62ef2be6506523cec196be4fc349`, and the working-tree `main.pdf` md5 `5e6820a74f7eb5ae6940fd307481d693`, 45 pages. Both md5s are confirmed. The new script `code_audit2_v5/confirm_rev1.py` checks (a), (c) and (d) below and prints "ALL CHECKS PASSED".

- **(a) My fixes are in place.** I took the audited source (commit `7bdacedb`) and applied exactly the seven listed replacements: my R1–R4, word for word as in this report, and R1–R3 of audit 1. The result equals the current `main.tex` byte for byte. Each Old string occurs once in the audited source, and each New string occurs once in `main.tex`.

- **(b) The other auditor's changes are correct against the sources.**
  - *Proof of Lemma 8.3.* The paper's proof follows the blind reconstruction's proof of R4(b) (`blind_reconstruction_E.md`, "Theorem R4(b)") step for step:
    - δ < π/8;
    - r₀ from upper semicontinuity, which is Lemma 8.1(a);
    - r ≤ min(r₀, δ), with the bounds ρ_max tan 2δ and ρ_max tan δ;
    - β ≥ ψ₀ from the blind's Lemma 1.3, which is Lemma 8.1(b).

    The only difference is that Lemma 8.2(b) replaces the blind's exact formula (its Lemma 1.2) combined with its mean value inequality for right derivatives (its Lemma 1.4). The write-up's proof (`constructor_E.md`, Lemma G2 and its "Consequence") is different: it uses closedness and (Mon), and gives the bound ρ_max tan(β⁽²⁾(r) + r). So the new credit sentence is accurate.

    The rest of the sentence, "with the fixes above and with Lemma 8.1(b) in place of the general monotonicity of normals", still holds for Lemmas 8.2 and 8.5 and Theorem 8.9. The F3 statement also remains true: the adopted proof keeps the angles below π/4.
  - *Dependency list.* The proof of Theorem 6.7 uses Lemma 6.5 ("By Lemma 6.5, F_k(1) = 0 …"), so adding Lemma 6.5 to the list for n = 4 is correct. The list for n ≥ 6 already names Lemma 6.5.
  - *Hostile audit wording.* `audit_hostile_E.md` records reading `code_E/check_E.py` with its output and judging Numerics A–D "accurate as labelled; confirmed by independent code (§3)". It records no rerun of that script. So "checked the numerics of the write-up" is correct.

- **(c) Nothing else changed in `main.tex`.** The diff between `7bdacedb` and `d668d8d3` consists of exactly these seven replacements.

- **(d) Build.** A fresh four-pass build in `/tmp` gives:
  - 45 pages and 0 errors;
  - 0 warnings (the only log line containing "warning" is the infwarerr banner);
  - 0 overfull or underfull boxes, no undefined references and no `??`.

  Its PDF text equals that of the working-tree `main.pdf`. With `SOURCE_DATE_EPOCH` set to the PDF's creation date, the build reproduces `main.pdf` byte for byte.
