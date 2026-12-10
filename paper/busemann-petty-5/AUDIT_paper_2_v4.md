# Paper audit 2, version 4: Paper 95, `paper/busemann-petty-5/`

**Verdict: PASS WITH FIXES.**

The new mathematics (§7, Theorem H) is correct as written. Credits, the markers † and ‡, the literature claims, the title,
the code and the build are all in order. Three required fixes, all local: one wrong count in §8.9, and one hypothesis of
Proposition 7.15(a) that is stated too weakly in the abstract and in the introduction (the text claims more than is
proved). Four optional wording suggestions follow.

Audited files: `main.tex` md5 `e6e9db53a299e2647c5aa483623dec59` (commit `db560640`, 215,395 bytes, unchanged during the
audit), working-tree `main.pdf` md5 `6301dab084953912c80ff21d0a3fcf83` (39 pages), `STATUS.md` (section "Version 4"),
`code/`. Sources: `targets/busemann-petty-5-8/{constructor_D,audit_hostile_D,blind_statements_D,blind_reconstruction_D,AUDIT}.md`,
`code_D/`, `code_hostile_D/`, `code_blind_D/`. Version 3 of `main.tex` was compared against version 4 line by line.

Audit scripts and outputs are in `code_audit2_v4/` (each file is under 6 KB):
`rerun_v4.sh` (reruns), `check_testD1_counts.py/.txt` (fix R1), `check_section7.py/.txt` (independent checks of §7),
`check_fixes.py/.txt` (checks that each Old string is unique and builds the fixed copies).

---

## Required fixes

`code_audit2_v4/check_fixes.py` checks that each Old string below occurs exactly once in `main.tex` and each New string
occurs zero times. It then applies the fixes to a copy in a fresh `/tmp` directory and runs four pdflatex passes. With the
three required fixes the result is 0 errors, 0 warnings, 0 overfull and 0 underfull boxes, no undefined references, no
"??" in the PDF text, and 39 pages. The same holds with the required and optional fixes applied together.

### R1. §8.9: number of polygons and their vertex counts in `test_D1.py`

`test_D1.py` makes 300 draws. Each draw takes `rng.integers(6, 60)`, that is 6 to 59, random points near the unit circle
and forms their convex hull. A draw is skipped (`continue`, no arcs) when the hull does not contain the origin in its
interior. `check_testD1_counts.py` replays the same random stream without the 2×10^5-point evaluations. It finds 299
tested polygons, 1 skipped, and 5980 arcs (the stored total, which confirms the replay is faithful), with 5 to 37 hull
vertices. The paper says "300 … polygons with 6 to 60 vertices", which disagrees with the code and with its own
total (300 × 20 = 6000 ≠ 5980).

Old:
```
For $300$ random convex polygons with $6$ to $60$ vertices near the unit circle and $20$ random arcs each,
```
New:
```
For $299$ random convex polygons near the unit circle with $5$ to $37$ vertices (of $300$ drawn, one did not contain the origin in its interior and was skipped) and $20$ random arcs each,
```

### R2. Abstract: the hypothesis of Proposition 7.15(a) is needed at both mirror points

Proposition 7.15(a) assumes that h is C² near a **and near π/2 − a**, and its proof needs both:
- Rolle's theorem is applied twice at b = π/2 − a;
- the local Lipschitz constant ℓ(x) of ρ is taken over windows about a and about b;
- the coupled Gronwall argument for A and B uses both windows.

The hostile audit also checked the write-up's §5 under C² near both points ("covers both a and π/2 − a"), and §9 of the
paper states the condition correctly. The abstract claims exclusion when h is C² near a alone, which is not proved.

Old:
```
In $\R^4$ the same argument excludes interior accumulation points near which the support function is twice continuously differentiable.
```
New:
```
In $\R^4$ the same argument excludes interior accumulation points near which and near whose mirror images the support function is twice continuously differentiable.
```
("mirror image in the bisector of the quadrant" is introduced in the preceding sentence of the abstract.)

### R3. Introduction, paragraph after Theorem H: same point

Old:
```
there it excludes interior accumulation points near which $h$ is twice continuously differentiable (Proposition~\ref{prop:n4}(a))
```
New:
```
there it excludes interior accumulation points $a$ such that $h$ is twice continuously differentiable near $a$ and near $\frac\pi2-a$ (Proposition~\ref{prop:n4}(a))
```

---

## Optional suggestions

Each Old string is checked unique, and the copy with these applied builds cleanly (see above).

- **S1 (abstract).** Theorem H(a) shows that every solution with n ≥ 6 is an ellipsoid. So "the Taylor coefficients **of a
  solution** … leave exactly k−1 parameters free" should now describe the local equations, as Theorem E(b) does.
  Old: `For even $n=2k+2\ge6$ the Taylor coefficients of a solution at the pole and at the equator leave exactly $k-1$ parameters free,`
  New: `For even $n=2k+2\ge6$ the equations for the Taylor coefficients at the pole and at the equator leave exactly $k-1$ parameters free,`
- **S2 (after Theorem E).** Theorem H(a) concerns only n ≥ 6, so "the case n ≥ 6 of" is redundant.
  Old: `Part (c) is the case $n\ge6$ of Theorem~\ref{thmH}(a) below;`  New: `Part (c) is Theorem~\ref{thmH}(a) below;`
- **S3 (Results added in version 3).** "They" can be read as including Proposition 7.4, which was kept.
  Old: `Lemma~M$_6$. They are superseded by Theorem~\ref{thmH} and have been removed.`
  New: `Lemma~M$_6$. These four statements are superseded by Theorem~\ref{thmH} and have been removed.`
- **S4 (Remark 7.14).** In the write-up (`constructor_D.md` §2), F(ν) = max(F_a(ν), F_b(ν)), the maximum over the windows
  about a and about b = π/2 − a.
  Old: `if $F(\nu)$ is the supremum of $|h^{(k)}|$ on the window of radius $\nu$ about $a$,`
  New: `if $F(\nu)$ is the larger of the suprema of $|h^{(k)}|$ on the windows of radius $\nu$ about $a$ and about $\frac\pi2-a$,`
- **S5 (no text).** The novelty claim for Proposition 7.15 and Theorem H(b) is not backed by a separate search. It follows
  from the same search (no global classification of solutions of revolution in any dimension), and the paper could say so.

---

## What was verified

1. **Consistency after the change.**
   - The abstract, introduction (Theorems E and H and the paragraphs after them), §7, §8.9, §9 (Lemmas M₆, N₄ and F) and
     §10 agree, apart from R2 and R3.
   - Theorem E(c) is Theorem H(a). E(d) now goes through (c) for n ≥ 6 and through Theorem C(e) for n = 4.
   - The removed version 3 items (labels `cor:M6finite`, `prop:endsigns`, `rem:Cinfty`, `prop:N6M6`, `sec:accum`) have no
     remaining `\ref`. Every `\ref` resolves, and the numbering matches the brief (Lemmas 7.1, 7.3, 7.9–7.11, Proposition
     7.4, Corollary 7.6, Theorems 7.12–7.13, Remark 7.14, Proposition 7.15, §8.9).
   - The historical mentions are accurate: version 3's Lemma M₆ section was for n ≥ 6, so the four removed statements are
     superseded by H(a).
2. **Credits and markers against `AUDIT.md` (fourth pass), the hostile findings F1–F7 and the blind report.**
   - Every factual claim in "Results added in version 4" checks out: the valid-with-fixes verdict, the seven minor
     findings, F1 leading to the corrected Corollary 7.6(c), F2 leading to (7.8) and Remark 7.14(i), F3–F6 leading to
     Remark 7.14(ii)–(v), and F7 leading to the dependency list.
   - So do the claims about what the blind reconstruction saw, proved and added (Proposition 7.15(b), sharpness of the
     constant 2), and the statement that its route was adopted.
   - The † items are exactly those checked by one pass: Lemmas 7.3 and 7.9–7.11, the converse in 7.6(c), Proposition
     7.15(b) and Theorem H(b). The ‡ marker on the square example in Remark 7.2(1) is correct.
   - Removing the † from Proposition 7.4 is justified: the hostile audit judged "C Prop. 4.5 VALID", and the blind
     reconstruction reproved it as part of R2.
   - The proof of H(a) does not use the † converse of 7.6(c).
3. **Literature.**
   - The bibliography is unchanged from version 3. Crossref metadata for ANRY21, ANRY23, MSY25, AK15, Alf10 and Zam81 is
     correct.
   - OpenAlex lists 9 works citing ANRY21. None of them, and none of the arXiv searches, classifies solutions of
     revolution, so the novelty claims are consistent.
4. **Mathematics of §7, line by line.** All correct.
   - **Lemma 7.1.** The lift to gaps under 2π, the witnesses in conv(M ∪ B²), the monotone angles from Lemma 6.1
     (`lem:normals`) and the loss of at most 2 endpoints all check; the polar body gives the second inequality.
   - **Lemma 7.3.** Uses Schneider Theorem 1.7.2, and the gauge argument gives the Lipschitz constant R₀²/r.
   - **(7.5), (7.7) and (7.8)** check.
   - **Lemmas 7.9–7.11.** The integral bases, the mirror windows and the powers x^{k−1}, y^{2k}, y^{2k−1} and q/γ all
     check.
   - **Theorems 7.12 and 7.13.** The single absorption with C_* x^{2k−2} and C_* ε^{2k−2} works because k ≥ 2. The
     hypothesis O(β^{2k}) is equivalent to the vanishing derivatives of Φ at t = 1, and for n = 6 it means exactly r_e = 1.
   - **Proposition 7.15(a).** dρ/dσ = ρh'/h, ℓ(x) → 0, and the coupled Gronwall step with constant 5/4 then 2 all check
     (this is where C² at both points is needed; see R2 and R3).
   - **Proposition 7.15(b) and Theorem H(b).** The Lipschitz constants 2Ly and 2Lγ check, and the regularity transfers
     under T.
   - **Remark 7.14(iv).** The resolvent identity checks.
   - **Independent checks** (`check_section7.py`): the square example (60 digits plus concavity), (7.7) with sympy, the
     operator identity behind (7.5) for k ≤ 6, failure of the bound 2(n−1)|φ| at φ = 1/5 exactly for even n ≥ 10 (exact,
     n ≤ 40), and Lemma 7.3 on three ellipses and a rounded square.
5. **Code.**
   - The 17 new files match STATUS in md5 and size and are `cmp`-identical to the sources. `code/` has 111 files; the
     largest is 27,479 bytes.
   - All nine fourth-pass scripts were rerun single-threaded from fresh copies (`rerun_v4.sh`). All outputs are
     byte-identical, with exit code 0 and empty stderr. Wall times were 0.2, 0.4, 1.4, 4.8, 11.1, 11.9, 24.0, 24.0 and
     38.9 s, matching §10. No run came near 5 minutes, so none was skipped.
   - Every number in §8.9 traces to a stored output, except R1: 60/796/4380/703/41 and 5980; 19333, 55 and 53;
     51472/51424 arcs with 613 = 279+334 and 609 = 311+298; 89999 and 8400 directions with 0.9996 and 0.6812; exactness for
     k ≤ 7; 3.09e−31 ≤ 3.1e−31 for n = 6, 8, 10; the precisions of 60, 50 and 30 digits; even n from 10 to 20.
6. **Title.** It matches `pdftitle` and is accurate and not overstated. Theorem H(a) assumes no regularity, applies to all
   even n ≥ 6, and its statement was checked by both passes. "Faces of solutions" refers to Theorem A.
7. **Build and formalities.**
   - Four pdflatex passes in a fresh `/tmp` directory: 0 errors, 0 warnings, 0 overfull and 0 underfull boxes, no
     undefined references, no "??", 39 pages. The text is identical to the working-tree `main.pdf`.
   - `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor` are correct. The acknowledgment sentence appears
     exactly once. There are no other company names, e-mail addresses, affiliations, or URLs other than DOIs.

---

## Confirmation of revision 1

**Verdict: PASS.** Revision 1 (commit `845004c2`) is confirmed. `main.tex` md5 is `c1c14d99784884c5e6d1a36a5f6b6eda`, and the
working-tree `main.pdf` md5 is `6709cbc4092937bf2e577fa73c372658` (39 pages). Script and output:
`code_audit2_v4/confirm_rev1.py` and `confirm_rev1.txt`. Git was used read-only (`git show`, `git diff`).

**(a) My fixes are in place.**
- Fix 2 (abstract) is applied verbatim.
- Fix 3 (introduction) is applied in substance: "excludes an interior accumulation point $a$ if $h$ is twice continuously
  differentiable near $a$ and near $\frac\pi2-a$". This is exactly the hypothesis of Proposition 7.15(a).
- Fix 1 (§8.9) is applied in substance. The merged sentence matches `code/test_D1.txt` (md5 `6c408717…`, unchanged), which
  reports 5980 tests, and the replay in `check_testD1_counts.txt`:
  - 299 polygons were tested and 1 of 300 samples was skipped, so 299 × 20 = 5980 arcs;
  - the tested polygons are convex hulls of 6 to 59 random points (`rng.integers(6, 60)`) and have 5 to 37 vertices;
  - the skipped sample failed `min(c) <= 0` in `body()`, that is, its hull did not contain the origin in its interior;
  - the histogram 60/796/4380/703/41 is unchanged.

**(b) The other changes are correct.**
- **Remark 7.14, "At the polar normal".** In the write-up (`constructor_D.md` §3), the resolvents
  $\prod_j(x\partial_x+c_j)^{-1}$ and the partial fractions of $z^i/P_k(z)$ invert (E1),
  $W_p=P_k(0)P_k(x\partial_x)^{-1}G_e$. This is the Fuchsian end, on the support side at the polar normal. The equatorial
  normal is the regular end (E2). So "equatorial" was wrong and "polar" is right.
- **Remark 7.14, windows about $a$ and about $\frac\pi2-a$.** The write-up sets $F=\max(F_a,F_b)$ (my S4 in substance).
- **Abstract, "after a linear map that takes the ellipsoid to the ball … with that of the ball".** The pairing
  $a\leftrightarrow\frac\pi2-a$ and the flatness $h-1=O(|\gamma-a|^{k+1})$ hold for the normalized body
  ($R=Z=1$, Corollary 7.6(b)). Before normalization the paired point is not the mirror image in the bisector, so the
  correction is genuine.
- **§9, "or, after the normalization $R=Z=1$, at points near which, or near whose mirror images, …".** This is the
  contrapositive of Proposition 7.15(a) for the normalized body, combined with Theorem G. It is correct.

**(c) Nothing else changed.**
- The seven replacements listed in `STATUS.md` ("Version 4, revision 1") each occur exactly once in the audited source.
  Applied to `db560640`, they reproduce the revision 1 `main.tex` byte for byte: 5 lines and 15 word-level changes, all
  accounted for.
- `code/` is unchanged between the two commits.

**(d) Fresh build.** Four pdflatex passes in a fresh `/tmp` directory give:
- 39 pages, 0 errors and 0 warnings (the only log line containing "warning" is the `infwarerr` package banner);
- 0 overfull and 0 underfull boxes, no undefined references, and no "??";
- a PDF whose `pdftotext` output is identical to that of the working-tree `main.pdf`, with the same size (669,417 bytes).

All seven new phrases appear in the PDF text.
