Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Read: paper/sparse-maximal-function/main.tex, md5 c4416490c5317d54d8d26a8e4ad4b3fc, and main.pdf, md5 f5afa75c0e0e7f9c901ed6c25e9bf037 (commit d4ee9bfbe, version 1.0, 28 pages). Started 2026-12-30 03:32 PT, finished 2026-12-30 03:53 PT. The report of the other auditor was not opened.

Theorem 1, Theorem E and Corollary 2 are proved as printed; I found no gap and no wrong constant. No fatal and no major issue. Paper: two minor and two cosmetic issues. Sheet: one minor and one cosmetic issue. The note in the companion paper (different weights) is correct. All replacement texts are written out, each old passage occurs exactly once, and both files compile with them.

*Correction (2026-12-30 04:10 PT, after the end of both audits):* two section numbers in this report were wrong and are corrected here. The list of letters (issue 4) is in Section 1.6, not 1.5; the constants are chosen in Section 1.7, not 1.6. Nothing else was changed.

# N028, paper audit 1: "An L^1 estimate of the bilinear maximal function by a bilinear singular integral on the line"

## 1. Statements

| statement | verdict | what I did |
|---|---|---|
| Theorem 1 | VALID | all steps below |
| Symbol of D, D = (2 pi)^{-1}{(R^(1))^{*2}-(R^(2))^{*2}} | VALID | Fourier transform of s_j/|s|^3; also numerically against the principal value |
| Remark 1 | VALID WITH FIX | issue 2 (real functions) |
| Remarks 2, 3, 4 | VALID | monotone limits; [LN, Theorem 13.2]; Remark 4 is what Section 8.3 proves, with Harnack |
| Corollary 2 and its converse | VALID | duality, (Q7), reduction to f, g in L^2 |
| Theorem E | VALID | arcsine law, rays, (2.6), (2.7), (2.8), Schwarz-Pick, (2.10), weight W, constant pi/2, passage to L^2; (2.6) also numerically, 6 digits |
| (3.1), (S1) Step 2 (new, STATUS 1) | VALID | Green's formula in W_lambda, sign on y = eps, layer cake |
| (S2)-(S5), Proposition 3 (with M = sup f_y g_y, STATUS 3) | VALID | values of the symbols on the three lines; three cases of (S3); half-value argument and chain of balls in (S4); kernel k(z,w) |
| Grid, Section 4.1-4.5 | VALID | lengths, k <= 3, at most two generations, conditional law, 3200 c_1 |
| Lemma 4 (new part j > n_0, STATUS 2) | VALID | Cauchy-Schwarz for A(y); gives smaller powers than stated |
| Lemmas 5, 6, 7 | VALID | atoms, sets E_k, Green on the box, constant c |
| (F0)-(F4) | VALID | exponents in Hoelder, int Delta = int g^ H f^ |
| (N0), (N1), (7.1), (N2) (STATUS 4) | VALID | (a)-(e), other end point e', E(z), I in Q for y <= (4/9)c_1|Q| |
| Lemma 8, Proposition 9 | VALID | all constants of Section 1.7 recomputed |
| Section 8.2, 8.3 | VALID | levels die out, limits, order of choices, growth of A in n_0 |
| Abstract, Introduction | VALID WITH FIX | issues 1, 3 |

## 2. Issues of the paper (old text, new text)

**Issue 1. Minor (too general; it contradicts Corollary 2 for n = 1).** Place: Section 1.3, paragraph "The question that is answered", line 137.

The infinite loss for two weights against the two components is Theorem 4(b) of the report [ML], and there n >= 2 is assumed. As printed, the second half of the sentence is not restricted to n >= 2. For n = 1 it would say the opposite of Corollary 2.

Old:

```latex
For $n\ge2$ and $p=2$ this is attained; for two weights the loss against these two components is infinite.
```

New:

```latex
For $n\ge2$ and $p=2$ this is attained, and for $n\ge2$ there are two weights for which the loss against these two components is infinite.
```

**Issue 2. Minor (the sheet states more than the paper proves).** Place: Section 1.1, Remark 1, line 66.

The sheet says after Theorem 14 that the inequality is false "for functions with arbitrary signs". Remark 1 proves this for complex functions only. For real functions it is true as well, with a simpler example. (Numerically, with a bump phi and c = 5, the quotient of the right side and the left side is 2.0, 0.29, 0.081 for N = 2, 6, 12.) Proof of the new sentence: an interval Q that contains both supports gives the left side at least (int |f|)(int g)/|Q| > c; and since |x-u| >= c' on the supports, one has |kappa|+|d_u kappa| <= C d^{-2} and int d^{-2} dz <= C/|x-u|.

Old:

```latex
because the symbol vanishes on the line $\eta=-2\xi$.
```

New:

```latex
because the symbol vanishes on the line $\eta=-2\xi$. For real functions with changing signs the inequality is false, too. Let $f(x)=\varphi(x)\cos Nx$ and $g(x)=\varphi(x-c)$, where $c$ is so large that the supports of $f$ and $g$ are disjoint. Then the left side is bounded from below for $N\to\infty$, and $\|D[f,g]\|_1=O(1/N)$ by partial integration in $u$, because $|x-u|$ is bounded from below on the supports.
```

**Issue 3. Cosmetic (misleading term).** Place: Abstract, line 39, and keywords, line 32.

A "random dyadic grid" usually is a translated dyadic lattice. The grid of Section 4.1 is not of this kind: its intervals have lengths between (3/4)2^{-n} and (9/4)2^{-n}, and every new end point is chosen at random by itself. This is essential for Lemma 4.

Old (1):

```latex
with a stopping time argument in a random dyadic grid.
```

New:

```latex
with a stopping time argument in a random grid of nested intervals.
```

Old (2):

```latex
stopping time, random dyadic grid}
```

New:

```latex
stopping time, random grid}
```

**Issue 4. Cosmetic (notation).** Place: Section 1.6, "Letters with more than one meaning".

kappa is the kernel, but kappa_Q in Section 8 is the factor of the gain in (PI). The list does not mention it.

Old:

```latex
$Mf$ is the maximal function; $M$ and $M_j$ are defined at their place.
```

New:

```latex
$\kappa$ is the kernel, but $\kappa_Q$ in Section~\ref{s:8} is a number. $Mf$ is the maximal function; $M$ and $M_j$ are defined at their place.
```

## 3. The sheet N028 (Theorem 14 and the changed sentences)

**Issue S1. Minor (the hypothesis "bounded" is missing).** Place: sheet, summary, paragraph "Functions without weight", line 58.

Theorem 10(b) and the new Theorem 14(b) treat a second function in L^infinity. For exponents p_2 < infinity Theorem 14 does not give the statement "for n = 1 nothing is lost": one would need the inequality of Theorem 14(a) with the weight Mh on the left side.

Old:

```latex
If $m=2$ and one function carries no weight, the loss against
```

New:

```latex
If $m=2$ and one function is bounded and carries no weight, the loss against
```

**Issue S2. Cosmetic (the same).** Place: sheet, first sentence of the subsection "Bilinear operators on the line, one function without weight", line 401.

See S1.

Old:

```latex
\noindent If $m=2$ and one function carries no weight, Theorem~\ref{t:mlin}(b) has a logarithm.
```

New:

```latex
\noindent If $m=2$ and one function is bounded and carries no weight, Theorem~\ref{t:mlin}(b) has a logarithm.
```

Everything else in the changed text of the sheet is correct: Theorem 14(a), (b); "the single component R^(1) is not enough" (Theorem 10(d) contains R_1^(1) for n = 1); the converse; the larger maximal function; the description of the checks (it agrees with the target's AUDIT.md); the outline of the proof; the credits; the new form of the open point (n >= 2). With issue 2 the sentence on arbitrary signs is proved in the paper.

**Companion paper** (paper/sparse-information-loss-different-weights, note at the end of Section 8, reference [BMF]): correct, with the word "bounded" and with n >= 2 as the open case. No change.

## 4. Optional improvements

1. After Corollary 2: "The single component $R^{(1)}$ is not enough: $R^{(1)}[1,h]=0$, and by \cite[Theorem~4(a)]{ML} there are two weights for which it is bounded, while a sparse operator is not." (The sheet says this; the paper does not.)
2. (S1), Step 2: say that only finitely many components of $\Omega_\lambda$ are longer than $2\varepsilon$, so that Green's formula is used in a bounded domain with a Lipschitz boundary.
3. End of Section 8.3: after "$\int \mathcal M[f,g] \le C\|D[f,g]\|_1$" add "(this is Remark~\ref{r:nt})".

## 5. References

| reference | checked how | result |
|---|---|---|
| [LN], Lemma 6.3, Theorem 13.2, Section 14 | arXiv 1508.05639 | exact, also the question |
| [Ste], Theorems 1, 2, 3 | scan of the journal | exact: Theorem 3(b) is "stated without proof", Theorem 2 is periodic and for all n, the case n = 1 was known before |
| [ML] | targets/sparse-information-loss-4/constructor_A.md | title and results correct, except issue 1 |
| [LiS], [CAR], [DP], [KN] | arXiv, abstracts | agree with Section 1.3 |
| [CM], [CMS], [CW], [DY], [FS], [GT], [GT2], [LOPTT], [LW], [Zyg] | data base only | data correct; full texts not opened by me (the target's AUDIT.md records who opened the quoted theorems) |
| books [Con], [Doo], [Gar] | not opened | standard facts |

*Formal points.* First page and pdfauthor "Curated by Paata Ivanisvili"; the acknowledgments sentence is the prescribed one; no other company or product names, no e-mail addresses; all labels and citations resolve, all 20 references are cited; one overfull box of 2.3 pt.

## 6. Own computations

Programs own1.py, own2.py, own3.py in n028M_AUDIT_paper_1_code; numbers in the log. They test the constant of D, the identity (2.6), Theorem E and Theorem 1 (random pairs, hill climbing, homogeneous pairs). No contradiction; the largest quotient ||M||_1/||D||_1 that I found is about 1.2. Sections 4 to 8 cannot be tested in this way; there I rely on reading.

## Log
- 2026-12-30 03:32 PT: rules read, md5 confirmed.
- 03:33 PT, Section 1 (symbol, adjoints, D = (2 pi)^{-1}{(R^1)^{*2}-(R^2)^{*2}}, Remarks 1-4 as statements, Corollary 2 with proof, quoted results, notation, (1.1)) and Sections 2.1, 2.2, (2.2): correct.
- 03:35 PT, Theorem E (Sections 2.3-2.8: arcsine law, (2.4), (2.5), interchange, (2.6)-(2.12), constant pi/2, L^2 limit) derived again: correct. (S1) Step 1, (3.1); (S1) Step 2 (new, STATUS item 1: regions W_lambda, boundary term on y = eps has the good sign, layer-cake with (1-s) lambda^{-s}): correct. (S2), (3.2), (3.3), symbols on the three lines: correct.
- 03:35 PT, (S3) (three cases, kernel bounds, (3.4), (3.5), sum over r with (r+1)2^{-r}), (S4)(i),(ii) (cases (1),(2), (3.6), (3.7), chain of balls, (3.8), net), (S5) Step 1 with (3.9): correct.
- 03:36 PT, (S5) Steps 2-4 (Riesz decomposition, k(z,w) in three ranges, absorption), so Proposition 3; Section 4.1-4.5 (lengths, k <= 3, two generations, conditional law, 3200 c_1, remark on means), third sum of Lemma 4: correct.
- 03:37 PT, Lemma 4 ((i)-(iii), P_{y_j} <= 2^j P_l, new paragraph j > n_0 of STATUS item 2: maximum S, Cauchy-Schwarz, sums; second statement), Lemma 5(a),(b), Lemma 6 up to case 2 (atoms, delta >= l, delta < l, the sets E_k): correct.
- 03:37 PT, Lemma 6 (cases 3, 4, last integral), Lemma 7 (Green, top, sides, constant c, pairs of atoms with (x-u)^{-1}), Section 6: (F0)-(F4), (6.1), Hoelder exponents, int Delta = int g^ H f^: correct.
- 03:38 PT, Section 7.1 (stops, F_n-measurability, Q is not a stop of its own period), (N0), (N1), (7.1) parts (a)-(d), decomposition G = gamma 1 + sum mu_e, (7.2): correct.
- 03:39 PT, end of (e) (|Q'| <= 1.5 |Q''|, so 7Q'' is enough), (N2) (alpha) with (7.3), (7.4), (beta) with (7.5)-(7.7), also the reason for I in Q (STATUS item 4): correct.
- 03:39 PT, (N2) (gamma), Lemma 8 (three parts), Proposition 9 (all constants of Section 1.7 recomputed: exits 2C_9 r_2^{-s} = 1/4, windows with v, K, A; FAR 1/4+1/8+1/8), Section 8.2 up to the sum over levels, (8.1), pieces <= 3/4 |P|: correct.
- 03:40 PT, end of Section 8 ((8.2)-(8.5), levels die out, Q_0 -> R, V(Q_0)|Q_0| -> 0, choice of Lambda, c_1, n_0, growth of v and A, general f, g): correct. So Theorem 1 is proved. Remaining: introduction against the sources, sheet, companion paper, references, small computations.
- 03:41 PT, sheet (Theorem 14, outline, credits, open list) and the note in the companion paper read against the paper: consistent. [LN] opened (Lemma 6.3, Theorem 13.2, question in Section 14: exact). [ML] = targets/sparse-information-loss-4/constructor_A.md: Theorem 4(b) (infinite loss for two weights against R_1^(1), R_1^(2)) is for n >= 2 only; Section 1.3 of the paper says it without this restriction (for n = 1 it would contradict Corollary 2). Issue.
- 03:44 PT, own computations (n028M_AUDIT_paper_1_code/own1.py, own2.py; periodic model of the line). Direct principal value of D at 4 points against the symbol: agreement to 4e-5 (constant 1/2pi, sign). Theorem E: (pi/2)||D||_1/int g|f+iHf| >= 1.86 over 200 random pairs of sums of Poisson kernels and 700 steps of hill climbing (period 160); ||M||_1/||D||_1 <= 0.89. My first run had a ratio 0.945 < 1: two bumps at half a period; on the periods 160 and 320 the same pair gives 1.61 and 1.81, so this was an artefact of the periodic model. Real functions with signs: f = cos(nx) b(x), g = b(x-5): ||D||_1/||M(|f|,|g|)||_1 = 2.0, 0.29, 0.081 for n = 2, 6, 12.
- 03:48 PT, sources: Stein 1969 opened (Studia Math. 32, 305-310): Theorems 1, 2, 3 and the remarks on proofs and priority exactly as in Section 1.3. Crossref/arXiv: data of 16 journal references correct (Li-Sun: arXiv 1305.4267, Houston J. Math. 42 (2016), 977-990). Abstracts of [LiS], [CAR], [DP], [KN] agree with the text.
- 03:53 PT, own3.py: (A) identity (2.6) integrated with omega against the principal value Pi(0), four random analytic functions F: equal to 6 digits; the area part is positive for all angles. (My first run differed by 0.22 per cent because of a wrong sampling of phi; corrected.) (B) homogeneous pairs f = A_{+-}|u|^{-a}, g = B_{+-}|x|^{-(1-a)}, a = 0.1,...,0.9, 41 x 41 weights: largest quotient M/|D| = 1.22, so no zero of D.
- 03:53 PT, all replacement texts inserted in copies of the paper and the sheet: 28 and 26 pages, no undefined references. Report finished.
