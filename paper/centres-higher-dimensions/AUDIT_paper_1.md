Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 4 (wording and credit), cosmetic 4. Audited: `main.tex` of paper/centres-higher-dimensions, md5 ca0748e54733ba67020b91bb4e8008cb (3471 lines, 72 pages), commit feca9b1ba, with the programs in `code/`. Started 30 December 2026, 04:07 PT; finished 04:48 PT.

# Paper audit 1: centres-higher-dimensions (N121, d ≥ 3)

I read the whole paper and derived every step again from the printed text. I read the eleven programs that Section 10 lists, and `check_N121_d3_sb_boxes.cpp`; in `cert_N121_d3_sb_iv.cpp` the functions that only search for parameters were looked at, not checked (they prove nothing). `theorem2_own.cpp` and `own_h2_BC.cpp` were run, not read. I did not open any report of the second auditor.

**Result.** No theorem, no lemma, no constant and no program has to be changed. The corrections concern two sentences that say slightly more than is proved (1 and 4), the description of an older table (2), a credit (3), and small formal points.

## 1. Table of statements

| Statement | Verdict | What was checked |
|---|---|---|
| Section 2; Lemma 2.1 (thin cones) | VALID | Gaussian formulas, coarea and divergence formula, all limits; γ_3, γ_4, γ_5 and the three constants of Theorem 1 |
| Lemma 3.1; Sections 3.2–3.4 | VALID | (3.1)–(3.11), signs of κ′ and c_*, Chebyshev, oblique bodies in (3.7) |
| Section 3.5 (Theorem 1, d ≥ 5) | VALID | every number recomputed by hand: d ≥ 6, and both cases for d = 5 |
| Section 4: (4.1)–(4.8), Lemma 4.1, Proposition 4.2 | VALID (computer) | measure μ and its moments; both regions cover all (ϱ, σ) with ϱ < 2, T > ϱ/2; programs read |
| Section 5: (F1)–(F3), (e1)–(e4), Lemmas 5.1–5.3 | VALID | formula (5.12), spindle C_λ, bound for J, (I), ranges of m, a, z |
| Lemmas 5.4–5.6, Proposition 5.7 | VALID | all four steps, both cases of the base point, formula (5.28) |
| Statement (C), Lemma 5.9, Section 5.12 (m ≤ 10⁻⁵) | VALID | all constants recomputed; I_+ = 1/18 + 31π/1152; first bracket 0.05147… |
| Lemmas 5.10–5.13, (5.42)–(5.44), Sections 5.18–5.24 | VALID (computer) | set W, table, cells, closed forms; program compared with the text point by point |
| Lemmas 6.1–6.7 | VALID | four cases of (6.3); J tested by integration; min (J−1)/sin²χ = 0.1884 > 0.17; table of I_± |
| Lemmas 6.8–6.11, Section 6.10 (Theorem 3), 6.11, 6.12, Remark 6.12 | VALID | numbers for d = 12 and d ≥ 13; Y ≈ 140 for d = 11; expansion for the cone, d = 3 |
| Proposition 7.1, Lemmas 7.2, 7.3 | VALID (computer) | both cases of the decomposition; W(β, χ) and its derivative |
| Lemmas 7.4–7.8, (7.27) | VALID (computer) | condition (Φ) for φ_1 and φ_2; (7.24)–(7.26); covering in ϱ |
| Sections 7.4–7.7, Lemmas 7.9, 7.10 | VALID | (7.29)–(7.58); also tested on 26,548 cases |
| Lemma 7.11, Proposition 7.12, Lemma 7.13 (Theorem 2) | VALID (computer) | (a)–(h), (7.62), the four patterns of (γ_L, γ_R) |
| Lemma 8.1, (8.1), (8.2), Corollary 8.2 (Theorem 4) | VALID | the proof of Durocher's conjecture; Table 1 recomputed |
| Lemma 8.3, (8.4), Table 3 (Theorem 5) | VALID | all entries recomputed; d = 8 and d ≥ 10 in the remark |
| Lemma 9.1, Sections 9.1, 9.2 (Theorem 6) | VALID | examples (i)–(v), order of the limits |
| Sentence before Theorem 5 on incentres; abstract, sentence on the open entries | VALID WITH FIX | corrections 1 and 4 |

## 2. Corrections in the paper

Each old text occurs exactly once in its file. "Necessary" are 1 to 4 (minor); 5a to 5d are cosmetic.

**1** (minor; Section 1.3, before Theorem 5, line 136). For d ≥ 8 the paper proves only the bounds of Theorem 4 for the suprema (Theorem 5(a) gives Λ ≤ 𝓔_d, not Λ < 𝓔_d).

Old:
```latex
If $x$ is an incentre, better bounds hold.
```
New:
```latex
If $x$ is an incentre and $3\le d\le7$, better bounds hold.
```

**2** (minor; Section 1.1, line 79). 15 entries of that table contain a dash ("A dash means that we do not know the sharp constant"); this paper fills some of them.

Old:
```latex
In \cite{Five} there is a table of the sharp constants for all pairs of the five centres and for these four sizes;
```
New:
```latex
In \cite{Five} there is a table of the known sharp constants for all pairs of the five centres and for these four sizes;
```

**3** (minor, credit; Section 1.3, after Theorem 4, line 134). The body with equality for d = 3 is already in the proof of the lower bound in the thesis ("P is the convex hull of a spherical cap and its opposite pole"); for d = 2 it is in Theorem 4.20 there, which is the theorem of Durocher and Kirkpatrick. The paper calls the bodies "a suitable cap" without saying this.

Old:
```latex
Theorem~\ref{t:any} confirms the conjecture. We found no earlier proof.
```
New:
```latex
Theorem~\ref{t:any} confirms the conjecture. For the circumradius the body with equality, the convex hull of a cap and of the opposite point of the sphere, is the example in his Theorem~4.22, and for $d=2$ it is the one of Durocher and Kirkpatrick. We found no earlier proof.
```

**4** (minor; abstract, line 70). The open entry g, o and the diameter for d ≥ 4 has no bound in this paper (the bounds are in the paper on five centres); all other open entries have one (Theorems 4, 5(a), 6).

Old:
```latex
For the entries that remain open we give explicit bounds, and we show that
```
New:
```latex
For the entries that remain open we give explicit bounds (except for the centroid, the circumcentre and the diameter), and we show that
```

**5a** (cosmetic; bibliography, [Dur], line 3431). The title is shortened.

Old:
```latex
S. Durocher, \emph{Geometric facility location under continuous motion}, Ph.D. thesis,
```
New:
```latex
S. Durocher, \emph{Geometric facility location under continuous motion: bounded-velocity approximations to the mobile Euclidean $k$-centre and $k$-median problems}, Ph.D. thesis,
```

**5b** (cosmetic; Section 3.5, end, line 412). The program treats d = 5 and d = 6 only, for d = 6 with smaller bounds than the printed ones (which hold for all d ≥ 6).

Old:
```latex
The numbers of this subsection were also checked in ball arithmetic \cite{Joh} by the program \prog{thm1\_numbers.py}.
```
New:
```latex
The case $d=5$, and the case $d=6$ with its own numbers, were also checked in ball arithmetic \cite{Joh} by the program \prog{thm1\_numbers.py}.
```

**5c** (cosmetic; `code/README.md`, line 15). My run wrote 208 MB and 552 MB; the head of the second program says 0.8 GB.

Old:
```latex
(some 100 MB; not kept)
```
New:
```latex
(0.8 GB; not kept)
```

**5d** (cosmetic; line 63). `\date{Draft, version 0.1, \today}` changes with every build. In the final version: a fixed date.
## 3. Sheet N121 (problem.tex, md5 81b6156653f5372b846d7ecb52bd04df) and a record

I read the whole sheet. Table 2, Theorems on (s, b), (b, o), on points of the body and incentres, on bounds and limits, and (g, o) for d = 3 agree with the paper; so do the ideas of the proofs and the exact list of open entries (10, 11, 13 and 12 open entries for d = 3, 4–7, 8–11, ≥ 12: counted again).

**S1** (cosmetic; line 434, "Higher dimensions, mean width", (a)). The weight t − κ is positive for t > κ; only its total mass is negative, and Chebyshev's inequality is used.

Old:
```latex
For $d\ge6$ the first weight is negative.
```
New:
```latex
For $d\ge6$ the total mass of the first weight is negative, and the first mean is at most $0$.
```

**S2** (after both audits; last paragraph before the references). "draft, paper audit pending" → version, number of pages, "paper final, passed two independent paper audits".

**R1** (record; `targets/centroid-circumcentre-2/AUDIT.md`, line 93). The line says that "Conjecture 4.23" is wrong and has no source. This is not right: the full text of the thesis has it (printed page 86). Add at the end of the line: "(30 December 2026: withdrawn. The full text of the thesis contains Conjecture 4.23: the three-dimensional Steiner centre has eccentricity (405+51√17)/512. It is proved now, see sheet N121 and `paper/centres-higher-dimensions`, Theorem 4.)"

## 4. Optional improvements

1. Section 9.2: why f is Lipschitz on L. In (i) f(y) = 1 − |y−z|²/(2⟨y−z, e⟩), in (ii) f(y) = 1 − |y|, and for a simplex and a vertex z f is affine.
2. Section 1.7: Theorem 3 also uses explicit numbers (d = 12, 13), not only Theorem 1 for d = 5.
3. Section 2.3: a reference for Jung's inequality.
4. Section 11: for d = 3 and b, o the constant is larger than 1/3; my search found polytopes with |b−o| = 0.356 w̄(K) (not rigorous).

## 5. Sources

- **Durocher, thesis 2006** (full text, 260 pages, from the author's page): Theorem 4.22 (at least (405+51√17)/512), Conjecture 4.23 (printed page 86), trivial bound 2 (Lemma 4.4), "remains open" in the last chapter. The paper quotes all of this correctly. Two searches found no later proof of the conjecture (evidence only).
- **Durocher–Kirkpatrick 2006**: abstract read; the PDF of the paper has no text layer, so I compared with Theorem 4.20 and Corollary 4.21 of the thesis.
- **Böröczky–Hug**, Theorem 1.4 (arXiv version): as quoted, constants depend on n and are not given. **Nazarov–Ryabogin–Yaskin**, pages 1 and 18: as quoted. **MRTY**: title, authors, number and abstract checked on arXiv; the proof was not read.
- **Companion papers** of the project: Theorems 2, 3, 4, 5(a), 5(b), Remark 9.4, Section 10 and the table of the paper on five centres, and the constants for d = 2 in the planar paper, agree with the citations. Theorem 6(a) uses Theorem 5(b) there (strict form of McMullen's inequality).
- **Not opened:** Linhart, McMullen, Steinhagen, Sz.-Nagy, Schneider's book, Croft–Falconer–Guy. The facts used from them are standard; Linhart's inequality is also proved in Lemma 6.6.

## 6. Programs

All programs were run completely (8 cores, g++ 13.3.0, options of `README.md`, 04:11 to 04:38 PT). Everything is proved, no box is open.

- d = 4: 102,822 and 2,190,796 boxes; second program 122,511 and 2,232,116. `nu_table.h` is reproduced exactly.
- d = 3: the 17 parts of the table in Section 5.23, one thread each: **all 17 rows are reproduced exactly** (3,310,128 start boxes, 743,945 boxes with (P), all smallest values). In one piece with 7 threads: 733,579 boxes. Second program on a list of my own run: "STATEMENT (C) CONFIRMED", 728,281 boxes, smallest bound 0.0012 m_2².
- d = 3, cover and rounding: the start grid covers 𝒟 (10⁻⁶ and 1/6 are rounded down, 1.6 and 4.9 up; last z is 1/3+0.05585 − 7.8·10⁻¹⁸); the outward step 2.3·10⁻¹⁶ is sufficient; the set W between β_* and −0.2279, the threshold of ε̃_λ, μ_1⁻ ≤ μ_1 and (E2) are treated correctly.
- Theorem 2: 6000 intervals; 32 intervals; 5,091 and 218,082 boxes; second programs 4,832 and 263,574. Table 3 and the 34 inequalities for Section 5: verified.

## 7. Own tests (evidence only; `n121_AUDIT_paper_hd_1_code/`)

- Polytopes in ℝ³ with exact formulas, hill climbing for each bound (7 runs of 170 starts with 700 steps): no bound is violated; near a segment 1 − (R²+|s−o|²)/w̄² stays positive (8·10⁻⁹ at thickness 10⁻⁴). Largest quotients: Theorem 1 0.9992, Theorem 2 0.9993, Theorem 4 0.975 (R) and 0.965 (diameter). For b, o the quotient with 1/3 reaches 1.068, as the paper says for d = 3.
- Bodies of revolution, d = 3 to 20: no violation of Theorems 1, 3, 6; none for b, o with 4 ≤ d ≤ 11 either.
- Formula (5.12) for z and S(c−z) ≥ 2π𝒜_λ (after (5.19)) on random polytopes; (7.49) and (7.54) on 26,548 cases: no violation.
- Remark 4.3: my smallest gap is 0.107 with a right side of 0.38; this agrees with "at least about 0.09" and "about 0.37".

## 8. Formal points

Three runs: 72 pages, no undefined reference, one overfull box of 1.1 pt. First page and pdfauthor correct. The acknowledgments sentence is there; no other such name, no e-mail address. All 16 references are cited. All corrections of Sections 2 and 3 were applied to copies: both files compile, and no number changes.
