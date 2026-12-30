Curated by Paata Ivanisvili

# N052(a), N047: paper audit 2 of `paper/reflectionless-middle-range` and of the sheets N052, N047

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 2 (M1, M2, both outside of the proofs; twins S1 to S3 on the sheet N052). Cosmetic: 6 (C1 to C6). Optional: 2.

- Read: `main.tex` md5 f735696bfdb7ccae0b642996da8e1246 (701 lines), `main.pdf` md5 f8d7d769b64437a671075f84d38e943c (13 pages), draft 1, commit 9d5132c28; the files in EX are the same. Sheets: N052 md5 3989d2e524bf92c88b4a7e75fddf9f26, N047 md5 721f391b7cdbfe18d42b836dad973669, N055 md5 f6f36a3ea6a05a0d8cf0ccb19215d6cf.
- Time: 15:11 PT, 30 December 2026. Automated reader. I did not open `n047_AUDIT_paper_MR_1.md`.
- **All proofs are complete and correct.** I derived every step of Sections 2 to 5 and 7 again with its constants, also (4.5) and (5.5), which only the integrator had read. No theorem, lemma or proof has to be changed.
- **The matrix inequality (Proposition 6.4) rests on a computer.** I ran the three programs of the paper again (Section 5) and tested the inequality with an own program, own formulas, at more than 5 million points (Section 6). My test is evidence, not a proof; the proof is the interval arithmetic.

## 1. Statements

| Statement | Result | What was checked in particular |
|---|---|---|
| Theorem 1.3 | VALID, computer-assisted | (1,4/3] from [CI, Theorem 1], [4/3,7/5] from 6.4 and 5.14, openness at 7/5 |
| Theorem 1.4 | VALID, computer-assisted through 1.3 | nonnegative continuous density, compact support: the class of [EN18, Conjecture 1.1]; bounds uniform in f |
| (2.1), Proposition 2.2 | VALID | [CI, Theorem 5, Proposition 7.3] with kappa = 2(sigma-s), hypotheses there satisfied (k = 2, s <= 3) |
| Lemmas 2.4, 2.6 | VALID | factor 18R; e_0 = s; the constant drops out because the integral of f is 0 |
| (3.1), Lemmas 3.9, 3.10, 3.11, Theorem 3.5 | VALID | exponents at small and large R in the three cases; diagonal; psi -> 1 |
| (4.1) to (4.8), Lemma 4.9 with (4.5), Lemma 4.16 | VALID | see Section 4, item 3 |
| Lemma 5.3, Proposition 5.7 with (5.5), Remark 5.9 | VALID | div_a Z = q computed by hand and with 50 digits; four fluxes |
| (5.11) to (5.13), Theorem 5.14 | VALID | Schur complement; gamma_0 does not depend on rho |
| (6.1) to (6.3), linear condition | VALID | exact rational arithmetic, own program |
| Proposition 6.4 | VALID, computer-assisted | Sections 5 and 6 |
| Section 6.3, table | VALID | finite limits for z from 1e-2 to 1e-24, own matrix |
| Section 6.4, last remark | VALID WITH FIX | C1; the inequality for 7/5 < s <= 1.401 is confirmed (third program again, own scan) |
| Lemma 7.1 | VALID | s_n -> s in [CI, Lemma 2.2] |
| Abstract, Sections 1.1 to 1.6 | VALID WITH FIX | M1, M2, C5, C6 |

## 2. Issues, with exact replacement texts

### M1 (minor). Section 1.5 (credit), line 90

[ROS14] does not contain identities for the extension. In its Section 1 it says about the extension: "For such extension, some Pohozaev type identities are proved in [4, 5, 6]" (Brandle, Colorado and de Pablo; Cabre and Cinti; Cabre and Tan). Its own identity is for the fractional Laplacian in bounded domains and is proved without the extension.

Old:

```latex
are in the work of Ros-Oton and Serra \cite{ROS14}. As far as we know,
```

New:

```latex
are known, see \cite[Section~1]{ROS14} and the references there; Ros-Oton and Serra \cite{ROS14} proved such an identity for the fractional Laplacian in bounded domains, without the extension. As far as we know,
```

### M2a (minor). abstract, last two sentences, line 44

Not all other steps are done by hand: (4.4) and (5.5) for the 309 explicit terms, and the linear condition, are checked by programs in exact arithmetic (Section 6.1). This part is elementary and correct (I checked it with my own program), but the abstract says that only the matrix is checked by a computer.

Old:

```latex
This last fact is verified by a computer with interval arithmetic. All other steps are proved by hand.
```

New:

```latex
This last fact is verified by a computer with interval arithmetic, and some conditions on the exponents of the explicit functions are checked by a computer in exact arithmetic. All other steps are proved by hand.
```

### M2b (minor). Section 1.5, line 90

The same point.

Old:

```latex
This is the only step that is not done by hand.
```

New:

```latex
This, and the comparison of the exponents of the explicit terms in exact arithmetic (Section~\ref{ss:functions}), are the only steps that are not done by hand.
```

### C1 (cosmetic). end of Section 6.4, line 611

At s = 1.402 the matrix fails only for 2.1 <= |p| <= 8.4 (for example at p = 2.7 e_1 and p = 8 e_1). For |p| >= 9 and in the limit |p| -> infinity it is positive definite (numerically); on the axis the smallest eigenvalue of the scaled matrix is about 2e-4 at |p| = 20 and |p| = 1000.

Old:

```latex
the matrix is not positive definite near infinity (numerically),
```

New:

```latex
the matrix is not positive definite at some points with $2<|p|<9$ (numerically),
```

### C2 (cosmetic). Section 6.4, Polynomials, line 594

In verify_S.cpp the coefficient of the second power of s has the order Q3 = 4 in the coordinates, not 8.

Old:

```latex
with respect to the coordinates it has the order $8$, and the remainder is in Lagrange's form:
```

New:

```latex
with respect to the coordinates it has the order $8$ (order $4$ in the term with the second derivative in $s$), and the remainder is in Lagrange's form:
```

### C3 (cosmetic). Section 6.4, Polynomials, line 594

This is right near infinity and in the rest of the half-plane. In the regions at x and at 0 verify_S.cpp uses the factor (w/z)^(s-7/5) (line 154 of the program: the exponents beta are shifted by s-7/5). It has to: w is comparable with z there, so w^(s-7/5) is unbounded for s < 7/5 as z -> 0. The result is not affected, because both factors are positive. I found this by comparing the entries of the program with my own matrix.

Old:

```latex
The matrix $\widehat M$ is multiplied by the positive factor $w^{s-\frac75}$.
```

New:

```latex
The matrix $\widehat M$ is multiplied by the positive factor $w^{s-\frac75}$ near infinity and in the rest of the half-plane, and by $(w/z)^{s-\frac75}$, which is bounded and positive, near $\bx$ and near $0$.
```

### C4 (cosmetic). Section 4.2, proof of Lemma 4.9, line 352

Four bounds follow.

Old:

```latex
We need three bounds for $\alpha$.
```

New:

```latex
We need the following bounds for $\alpha$.
```

### C5 (cosmetic). Section 1.4, first sentence, line 83

For s = 1 the symmetrization is a multiple of the square of the Menger curvature; it is 0 for three points on a line.

Old:

```latex
over the three points is positive (Melnikov \cite{Mel95}; Mateu, Prat and Verdera \cite{MPV05}).
```

New:

```latex
over the three points is nonnegative, and it is positive for $s<1$ (Melnikov \cite{Mel95}; Mateu, Prat and Verdera \cite{MPV05}).
```

### C6 (cosmetic). Section 1.6, line 93

The record of these experiments (targets/riesz-reflectionless-middle-range/constructor_H_check_R10.md, Section 4(b)) has clearly positive margins for s = 1.50 (0.12 to 0.19), a margin of 0.008 for s = 1.55 and negative ones for s = 1.60, and it concludes "about s = 1.55 at most". So the number 1.5 is too small.

Old:

```latex
are not positive any more if $s$ is larger than about $1.5$.
```

New:

```latex
are not positive any more if $s$ is larger than about $1.55$.
```

### Sheet N052

**S1** (minor, twin of M1). N052, Novelty and credit for part (a), line 198.

Old:

```latex
identities of Pohozaev type for it are in the work of Ros-Oton and Serra \cite{ROS14}.
```

New:

```latex
identities of Pohozaev type for it are known, see \cite[Section~1]{ROS14} and the references there.
```

**S2** (minor, twin of M2). N052, paragraph after Theorem VI, line 134.

Old:

```latex
it was verified by computer with interval arithmetic. All other steps are proved by hand.
```

New:

```latex
it was verified by computer with interval arithmetic. Some conditions on the exponents of the explicit functions were checked by computer in exact arithmetic. All other steps are proved by hand.
```

**S3** (minor, twin of M2). N052, outline, step (4), line 194.

Old:

```latex
This is the only computer-assisted step.
```

New:

```latex
This step, with some conditions on the exponents of the terms (exact arithmetic), is the only computer-assisted one.
```

The sheets N047 and N055 need no change. Each old text occurs exactly once in its file; the patched paper and the patched sheet compile without warnings, and no number of a statement or formula changes.

## 3. Optional

**O1.** Section 1.6, line 93. The target folder (AUDIT.md, Status) mentions two further texts for s up to 1.471 that are not checked yet; then "did not try" is not exact.

Old:

```latex
and we did not try to find the largest interval.
```

New:

```latex
and we do not claim that the interval is the largest possible one.
```

**O2.** Section 4.2, end of the proof of Lemma 4.9, line 383. Two of the five exponents that occur are not mentioned.

Old:

```latex
As $A=s+s'+2\ell$, this is the definition of $\theta$.
```

New:

```latex
As $A=s+s'+2\ell$, this is the definition of $\theta$. (The other two exponents that occur above, $-2\ell+1-s'$ and $-\ell-s$, are not smaller than one of these.)
```

## 4. The points to attack

1. *From "reflectionless and growth s" to mu = 0.* The chain is complete. (a) A typical point becomes the origin (Proposition 2.2(a)). (b) Lemma 2.6: the difference integrals of K converge absolutely for almost all pairs, because the integral of |x-y|^(-s) over bounded sets is finite (2.5), and they are 0. (c) Lemma 3.9: the majorant is integrable over mu x mu x mu; at infinity only mu(B(0,R)) <= R^s and 3s < A are used, near 0 only (a) and A < 2+2s, for close points (2.3) with sigma < 2. (d) Lemma 3.10: the integral of b is 0 by Fubini and antisymmetry. (e) Lemma 3.11: positivity passes from densities to mu. So 0 >= a positive number.
   *Truncated integrals* are not used anywhere. *Limits:* only of mollifiers and cut-offs in (e); weak limits of measures occur only in Lemma 7.1 and Theorem 1.4. *The measure* may have unbounded support and infinite mass; only the growth condition is used.
2. *Kernel identity.* G' is symmetric in y, z, G'' = Phi is antisymmetric in x, y; Q[m] is the double integral of b(e_1;y,z), and the scaling exponent s'-s-2 is right. The factors in (3.1) agree with [1/16,16] in (4.10) and |y| <= |x|/2 in (4.11).
3. *(4.5).* Together with (4.1) the four conditions give exactly the ranges that Section 3.1 requires for eta, e_0, theta and tau: j_0 < 1, j_d < s' and l+s' > s+1 mean theta > s; max(j_0,j_d) < l+s'-s means tau < A-2s. I went through the cases (I), (II), (III) with every choice of the points x, y, z. For the numbers of Section 6 they hold for s < 1.675. Numerical test: (|G'|+|G''|)/majorant <= 9 for 2.4 million triples with scales down to 1e-6, not growing.
   *(5.5).* These are exactly the conditions under which the second line of (5.8) has no flux: the half-sphere has the weight r^(s'), W = O(rho) at x, W = O(1) at 0, W = O(1/|p|) at infinity. The first line needs only j_0 < 1, j_d < s', and kappa < 2, l < s/2, which follow from (4.1). For the data (5.5) holds with margins >= 0.2 in the exponents.
4. *N047.* Theorem 1.4 follows: [MP, Theorem E] gives Theta_n in [1/(2C_1), C_2], and the pairings of nu_n are at most C_2 T^(s+1)/n, uniformly in f, as [CI, Lemma 2.2] requires. Class: rho >= 0 continuous with compact support, nothing else. The constant depends on s only and is not explicit.
5. *Sheets.* N052 (Theorem VI, outline, list of what is open, status lines), N047 (fifth Theorem, list of what is open, status lines) and N055 say exactly what is proved. For d = 3 the open part is [7/5+eps, 2-eta(3)] on both sheets. The computer-assisted step is named in the status lines, in the title of Theorem VI and in the text. Only "All other steps are proved by hand" is not exact (M2, S2, S3).

## 5. The programs of the paper, run again (one core)

| Program | Result | Printed values |
|---|---|---|
| `verify_S.cpp` | 25494 cells, 212792 evaluations, 18393115 boxes, 0 failures (17.5 minutes) | the same in every region |
| `second_program` | 68666 boxes (12836+19153+36677), 116 strips, 0 failures | the same |
| `third_program`, s in [1.333,1.4] | 4682625 boxes, 0 failures | the same |
| `third_program`, s in [1.4,1.401] | 436081 boxes, 0 failures | the same |
| `check_matrix.py`, `check_identity.py` | output identical | the same |

In `verify_S.cpp` I read the arithmetic, the Taylor calculus, the covering, the remainders and the corner test against Section 6.4: the cells cover the half-plane (317 x 26 = 8242 cells in each of the three polar regions, 768 in the rectangle), the test is right, and "exponents zero or positive" does imply (4.4) and (5.5). The long lines that build the entries I did not read; instead I compared all entries with my own matrix (`entries.py`): at 2986 random points in the four regions they lie in the intervals of the program up to 1.3e-10, and the intervals are at most 4e-8 wide, as Section 6.4 says. The other two programs I compared with their description only. The README does not say that `check_matrix.py` needs the arguments `cert_S_1333_1400.txt 60 1` and `check_identity.py` the data file; one line each would help.

## 6. My own programs (folder `n047_AUDIT_paper_MR_2_code`, evidence only)

- `mat.py`: the matrix from own formulas (logarithmic derivatives, H_0 from its definition, normalized by its own diagonal). `scan.py`, `grid.py`, `mini.py`: more than 5 million points, near x and 0 down to 1e-25, up to |p| = 1e25, end points of I, axis, circle |p| = 1: no failure for s in I and for s = 1.401 (outside, at s = 1.3 and s = 1.402, the matrix does fail, so the test can see failures). The smallest normalized eigenvalue is 6.2e-4 (s = 1.4, |p| about 2.02 on the axis); on the grid it changes by at most 43 percent between neighbours.
- `ident.py`: div_a Z of (5.8), differentiated numerically with 50 digits for explicit solutions U, equals the form of `mat.py` up to 5e-12.
- `kern.py`, `kern3d.py`: the form (4.15) computed from the kernel only, without the extension, for 64 bumps on the axis and 70 in general position: positive definite, infimum of Q[m]/u(e_1)^2 on the span 0.07 to 0.19. Control with H = 0: eigenvalue -0.37. This tests the whole Section 5 from outside.
- `cond.py` (exact conditions), `major.py` (condition (M)), `limits.py` (Section 6.3), `fail.py` (s = 1.402), `entries.py` with `drv.cpp` (entries of `verify_S.cpp`).

## 7. Literature and formal points

- Opened: [JN19] (Question 1.2 verbatim, Proposition 3.3), [JN18] (Lemma 7.1), [EN18] (Conjecture 1.1, Theorem 2.3), [PT15], [ROS14] (see M1), [CBFG23], and the companion papers CI, MP, BC, NI, MI, CB: described correctly except for M1. Not opened: [CS07], [ENV14], [Mel95], [MPV05], [NTV03], [Vih96]; Lemma 5.3 proves directly what is needed from [CS07]. Crossref confirms the data of all journal articles.
- Own build: the same text, 13 pages, no warnings; with all changes 14 pages (the sheets say 13). Author line, pdfauthor and acknowledgments sentence correct; no names of companies or products elsewhere; no e-mail addresses; 18 references, all cited.
