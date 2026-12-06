# Revisions — paper/burgers-continuity

Response to `AUDIT_paper_1.md` (R1–R6, O1–O7) and `AUDIT_paper_2.md` (R1–R3, O1–O7). Both audits returned PASS WITH MINOR
REVISIONS, and neither found a mathematical error. "Old l." refers to the audited `main.tex`; "new l." refers to the revised one.

| | `main.tex` (md5, lines) | `main.pdf` (md5, pages) |
|---|---|---|
| audited | `3a6eda54dd11481e46ee0f998fa2b431`, 654 | `09bbbb7defaa3d3faa8b5a0d4e47355f`, 13 pp. |
| revised | `788ff474be55ba50e316fcf59a0dcd6c`, 662 | `aa975bd7544826a11cd598b77905138c`, 14 pp. |

- Three pdflatex passes give no warnings, no overfull boxes and no undefined references (`main.log`); `pdftotext` shows no "??".
  The auxiliary files were removed.
- PDF metadata: Author "Curated by Paata Ivanisvili", empty Creator and Producer. The `PTEX.Fullbanner` entry is gone (audit 1, O7).
- The extra page comes from the example for every c ≠ 0 in Remark 3.3 and the longer §10.
- The acknowledgment line is unchanged and is still the last line before the bibliography (new l. 608).
- No proof was changed. The mathematical additions are the example for every c ≠ 0 in Remark 3.3 (audit 1, R6), the restatement of
  the sharper bound for (1.1) (audit 1, O2 = audit 2, O1) and the sentence on t > 1 in Proposition 4.2(d) (audit 1, O3).
- Changed lines (old → new): 39 → 40, 46 → 47, 64 → 65, 73 → 74, 83 → 84, 85 → 86, 98 → 99, 120 → 121, 255 → 256, 259 → 260,
  263 → 264–268, 295 → 300, 337 → 342, 554 → 559, 564 → 569, 571 → 576, 575 → 580, 579 → 584, 585 → 590, 589 → 594. New lines are
  l. 1 and l. 626–628. Every other line is unchanged.

## Audit 1

**R1 (credit [AA, Proposition 3.1] for the Oleinik bound).**
- I checked the reference against arXiv:0907.3695v3, §3. Proposition 3.1 ("Oleĭnik's inequality") considers u_0 ∈ L^∞(ℝ) and the
  entropy solution of ∂_t u + ∂_x(u²/2) + L_λ[u] = 0, where L_λ has symbol |ξ|^λ and 0 < λ < 1. It states that
  ∂_x u(t) ≤ 1/t in D′(ℝ) for every t > 0. The proof applies the maximum principle to a viscous regularization.
- New l. 121 (old l. 120) now ends "and \cite{Ol} and \cite[Proposition~3.1]{AA} for the one-sided bound."
- New l. 300 (old l. 295), after Lemma 3.5: "The one-sided bound is classical for the inviscid Burgers equation [Ol]. For entropy
  solutions of the fractal Burgers equation on ℝ with bounded data and dissipation (−∂_xx)^{λ/2}, 0 < λ < 1, it is proved in
  [AA, Proposition 3.1], by the same maximum-principle argument applied to a viscous regularization. The proof above uses only that Λ
  satisfies the maximum principle of Lemma 2.2."

**R2 (numbering of [KNS]).**
- I checked the numbers against the journal PDF, Dyn. Partial Differ. Equ. 5 (2008), no. 3, 211–240. Equation (79) of
  arXiv:0804.3549v1 is (80) there, F is defined in (86), and the displays of Theorem 5.3 are (96)–(98). Theorem 5.3 is on p. 236.
  Remark 1, with the same wording, is on p. 237. Section, theorem, lemma and remark numbers are the same in both versions.
- New l. 47 is the first paragraph of §1, before any equation number of [KNS] is used. It adds: "Equation and page numbers of
  [KNS] refer to its arXiv version, arXiv:0804.3549v1; in the journal version the equations (79), (85) and (95)–(97) cited below
  are numbered (80), (86) and (96)–(98), while sections, theorems, lemmas and remarks have the same numbers in both versions."
- New l. 65 (old l. 64): "(p. 31 of arXiv:0804.3549v1; p. 237 of the journal version)".

**R3 (abstract).** New l. 40 (old l. 39) reads "The proof uses no energy estimate in H^r." This is the shorter of the two suggested
wordings, and it is the wording of audit 2's R1.

**R4 (numerics).**
- (a) New l. 86 (old l. 85): "the experiments of Section 10 indicate that it is not". Comment (2) of §1 (new l. 84) also says "The
  experiments of Section 10 … indicate".
- (b) Both the text (new l. 590, old l. 585) and the caption of Table 1 (new l. 594, old l. 589) now read "over t = 0 and the 48
  times t = kt_s/8, 1 ≤ k ≤ 48". This is what `amplification.py` computes.
- (c) New l. 590: "The tabulated values are not values for ν = 0. Halving ν and doubling n changes the tabulated maxima by less than
  0.02 for r ≤ 0.3 (which still allows a further increase of a few hundredths as ν → 0), but by up to 0.06, 0.12 and 0.17 for
  r = 0.4, 0.45 and 0.48 (the values increase). So for r ≥ 0.4, that is, near r = 1/2, the values are not converged as ν
  decreases, and they should not be read as values for the equation (B)." The caption now ends "For r ≥ 0.4 the values are not
  converged in ν (see the text)."
- New l. 584 (old l. 579) is the first paragraph of §10. It begins "Nothing in this section is used in the proofs; the experiments
  are evidence only." The same paragraph now says "A small viscosity ν > 0 resolves steep fronts; ν = 0 is the equation (B) itself."
- The computations without viscosity that were added under audit 2, O5 are described below.

**R5 (§9.2(3)).** I checked that [KNS, Theorem 6.1] gives a global solution in C([0,∞), H^s) for α > 1/2, s ≥ 3/2 − 2α and s ≥ 0.
New l. 576 (old l. 571): "continuity in H^s for s ≥ 3/2 − 2α follows from [KNS, Theorems 1.1 and 6.1], so the question is of
interest for 1/2 < α < 3/4 and 0 < r < 3/2 − 2α."

**R6 (comparison with a constant c ≠ 0).** I applied both options: the sentence is softened, and the example for general c is added.
- New l. 99 (old l. 98): "The version with a constant c ≠ 0, namely that ∫(u − v − c)_+ does not increase, is not available in
  general: for every c ≠ 0 it fails for some smooth solutions (Remark 3.3). It is not used."
- Remark 3.3, new l. 256 (old l. 255), adds "Here is an example with c = 1; every c ≠ 0 is treated at the end of the remark."
- New l. 264–268 (old l. 263) add the example v_0 = sgn(c) cos 2πx and u_0 = c + v_0 + (|c|/10) sin 2πx, with I(t) = ∫(w(t) − c)_+.
  It gives I′(0+) = 2|c| − |c|/5 = (9/5)|c| > 0. The facts used are stated:
  - w(·,0) − c = (|c|/10) sin 2πx is positive exactly on (0, 1/2);
  - a(0,0) = c/2 + sgn(c) and a(1/2,0) = c/2 − sgn(c);
  - w(0,0) = w(1/2,0) = c;
  - ∫_0^{1/2} Λw(x,0) dx = |c|/5.
- I redid the computation. It agrees with the audit's.

**Optional items applied.**
- O1: new l. 121 reads "the positivity and the maximum principle of Λ, on which (i) and (iii) rest".
- O2: comment (2), new l. 84, adds "For the solution u of (1.1) itself this reads [u(t)]_r² ≤ C(u_0) + K_r R(u_0), because
  R(−f) = C(f)." The proof of Theorem A, new l. 559 (old l. 554), adds "more precisely, [u(t)]_r² ≤ R(−u_0) + K_r C(−u_0) =
  C(u_0) + K_r R(u_0), by (5.2)."
- O3: Proposition 4.2(d), new l. 342 (old l. 337), adds: "The proof of [KNS, Theorem 5.3] constructs u on (0,1] ('it is
  sufficient to work with t ≤ 1', Step II), and for t > 1 the solution is the continuation of u as a smooth solution; by Lemma 3.2,
  two such continuations coincide." It also adds "The function −u is a smooth solution of (B) on [1,T] as well."
- O4: "[KNS, Section 6]" is replaced by "[KNS, Theorem 6.2]" at new l. 47 and new l. 86. In §9.1, new l. 569 (old l. 564) now reads
  "For r = 1/2, continuity in H^{1/2} is proved in [KNS, Theorem 6.2] by different methods; a bound of the form (1.2) with r = 1/2 is
  not stated there."
- O5:
  - Comment (3), new l. 86, adds "and for data in L²(ℝ^N) see [ChCz]". The new bibliography entry [CC10] is at new l. 626–628:
    C. H. Chan and M. Czubak, Ann. Inst. H. Poincaré Anal. Non Linéaire 27 (2010), no. 2, 471–501. I checked the data against
    the publisher's record.
  - New l. 121 adds "(see also [AAO] for an L¹-theory of fractional conservation laws)".
  - The bibliography now has 16 items.
- O7: new l. 1 is `\pdfsuppressptexinfo=-1`.

**Not applied.** O6. I have not checked that the kinetic theory of [AAO] applies on the circle, so the paper makes no claim about
kinetic solutions.

## Audit 2

- **R1 (abstract).** See audit 1, R3. New l. 40 reads "The proof uses no energy estimate in H^r."
- **R2 (numbering of [KNS]).** See audit 1, R2. The journal numbers (80), (86), (96)–(98) and p. 237 are given at new l. 47 and 65.
- **R3 (§9.2(3)).** See audit 1, R5. The citation is "[KNS, Theorems 1.1 and 6.1]". Theorem 6.1 is the result of KNS §6 that
  covers s = 3/2 − 2α.
- **Optional items.**
  - O1 is audit 1's O2, applied at new l. 84 and 559.
  - O2 applied. Theorem A, new l. 74 (old l. 73), now reads: "let u be the solution of (1.1) with datum u_0 (for data of mean zero,
    the solution given by Theorem 5.3 of [KNS]; in general, in the sense of the convention after Proposition 4.2)".
  - O3 applied. Remark 3.3, new l. 260 (old l. 259), now reads: "Since the data are trigonometric polynomials, Lemma 2.6 and its
    proof ([KNS, Theorem 3.1] with s = 3 and its uniqueness part, after the Galilean reduction to mean zero) show that
    u, v ∈ C([0,∞); H³)".
  - O4 not applied.
    - Karch–Miao–Xu (SIAM J. Math. Anal. 39 (2008), 1536–1549; arXiv:math/0702088) prove convergence to rarefaction waves for
      non-decreasing data, for dissipation of order α ∈ (1, 2). This is not the one-sided bound u_x ≤ 1/t for arbitrary data.
    - Phan–Stefanov (arXiv:2610.42125) is an unrefereed preprint.
    - [AA, Proposition 3.1] now covers the fractional case (audit 1, R1).
  - O5 applied, all three points, at new l. 590:
    - "changes the tabulated maxima by less than 0.02 for r ≤ 0.3 (which still allows a further increase of a few hundredths as
      ν → 0)".
    - Fronts without viscosity. The suggested sentence covers A = 40, which I did not check. Instead the text reports a computation
      (`inviscid_A10.txt`) for A = 10 and ν = 0 on the grids of Table 1 (n = 8192 and 16384).
      - At t = 1.15 t_s the computation is still resolved. The two grids agree to within 4·10⁻¹², and the ratio is already 1.130
        for r = 0.45 and 1.183 for r = 0.48.
      - From t = 1.2 t_s on, it violates the Oleinik bound t max_x u_x ≤ 1, with values from 1.4 up to 460. This is "a sign that
        the front is no longer resolved".
    - A resolved example with ν = 0, reproduced independently (`inviscid_A7.txt`): u_0 = 7 sin 2πx, n = 16384 and 32768. At
      t = 1.3 t_s:
      - the Fourier coefficients with |k| ≥ n/4 are below 2·10⁻⁸ times the largest one (2.0·10⁻⁸ and 1.2·10⁻¹¹ on the two grids);
      - the two grids give the same ratios to within 2·10⁻¹² (1.5·10⁻¹²);
      - t max_x u_x = 0.516;
      - [u(t)]_r²/[u_0]_r² = 1.041 for r = 0.48 and 1.061 for r = 0.49.
      This is consistent with the audit's 1.067 at r = 0.49 and t = 1.31 t_s. Comment (2) of §1 (new l. 84) now refers to
      "resolved computations without viscosity".
  - O6 applied in part. §9.1, new l. 569, says that optimizing θ and M in Theorem 7.1 gives about 0.94 K_r for 0.1 ≤ r ≤ 0.45. It
    adds that the ratio to K_r tends to 8/9 as r ↑ 1/2, because min_{0<θ<1} (1+θ)²/(θ(1−θ)) = 8, attained at θ = 1/3, while the
    value at θ = 1/2 is 9. The minimization is in `constants.py`, and the first paragraph of §10 (new l. 584) mentions it. The smaller
    constant of the verification record is not mentioned, because that argument is not in the paper.
  - O7 applied in part. §9.3, new l. 580 (old l. 575), adds "Nor do we claim that the convergence u(t) → u_0 in H^r as t → 0 is
    uniform on bounded subsets of H^r." The heuristic rate t^{1/2−r} for jump data is not stated, because it is not proved.

## Code changes (`code/`, all files < 1 MB)

| File | Change | md5 |
|---|---|---|
| `inviscid.py` | new: the equation (B) with ν = 0 and u_0 = A sin 2πx on two grids; at t = k t_s/20, 20 ≤ k ≤ 30, prints the relative spectral tail, t max_x u_x and [u(t)]_r²/[u_0]_r², and the largest difference between the grids; arguments A and the two grids (default 7, 16384, 32768) | `515252ce92adb3db63ad9163c60b28b4` |
| `inviscid_A7.txt` | output of `OMP_NUM_THREADS=2 python3 inviscid.py` | `1485b501d1ce3022f98443725a452195` |
| `inviscid_A10.txt` | output of `OMP_NUM_THREADS=2 python3 inviscid.py 10 8192 16384` | `ab68f8ab2c8affaf94ff1459248eda91` |
| `constants.py` | appends the minimization of (1+1/M)^{1+2r} + (A_1+A_2)/2 over 0 < θ < 1, M ≥ θ (Nelder–Mead from several starts) | `27fda294f027b542115d6fe20a4c2274` |
| `constants.txt` | its output; the earlier lines are unchanged | `42ae65169ea86a6ec3b195ffab61fa6c` |

The other scripts and outputs (`burgers.py`, `amplification.py`, `checks.py`, `checks2.py`, `counterexample_c.py` and their `.txt`
files) are unchanged.
