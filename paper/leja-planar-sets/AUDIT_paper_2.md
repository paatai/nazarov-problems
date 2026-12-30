Curated by Paata Ivanisvili

# Paper audit 2 of paper/leja-planar-sets (problem N162)

VERDICT: ACCEPT WITH FIXES
main.tex md5 34faaf8dda9f57f854094d9a16e6ccd1 (commit f71943fef); time 29 Dec 2026, 19:58 PT

## 1. Table of statements

All proofs were derived again twice (first from the end to the beginning, then in order). "Valid" means: true as printed, and the printed proof is complete. Not read before this report was finished: the report of the other auditor, `READING_0.md`, `code_reading/`, `targets/leja-general-2/`.

| Statement | Result | What was recomputed |
|---|---|---|
| Theorem 1 (i)-(iv) | VALID | from Prop. 6.2 and Lemma 2.2; (iv) by (6.3); exponent C(1+log(1/tau))^2 as stated |
| Corollary 2 (a)-(e) | VALID | all corners convex; in (d) the hulls do not separate the plane; starting point inside covered by Lemma 6.1 |
| Theorem 3 | VALID | Lemmas 7.1-7.3 and (7.6) |
| Theorem 4 (i)-(iii) | VALID | exponent 4, C depends only on tau; see Section 3 of this report |
| Theorem 4 (iv) | VALID | n eps^2 <= sigma^4 <= r^2, integral of h_N over B_i at most pi eps^2 (T+2) |
| Corollary 5 | VALID | G(d) <= 1/n for the chosen d; l <= C log n for n >= 2 |
| Section 2.2 (uniformly perfect implies (1.2)) | VALID | same constant for the outer boundary; Pommerenke's theorem quoted |
| Lemma 2.1, 2.2 | VALID | sigma d/e; Lambda_n <= n e^(1+H) |
| Lemma 2.3 (descent) | VALID | cost l' theta_j of a switch; finiteness by going down from j = m |
| Lemma 3.1 (a), (c), (d) | VALID | kappa = max pi/psi_v < 1; c in (c), (d) does not depend on rho_* |
| Lemma 3.1 (b), (e) | VALID WITH FIX 1 | (e) is false for one of the two normals that (b) allows at a corner of an arc |
| Lemma 3.2 | VALID | also for x on Gamma (circular means) and x in another component |
| Lemma 3.3 | VALID | (3.5); positivity and mass 1; B(x) >= c rho/(rho+abs(x-v)) near and far from v; constants independent of rho |
| Lemma 3.4, 3.5 | VALID | (3.7): 1/t + 4 log 2/t < 4/t; (3.8) also for x inside a polygon |
| Lemma 4.1 | VALID | 1/2-8u >= 1/4; bracket -0.173, -0.097; 0.09*16/25 > 1/20 |
| Lemma 4.2 | VALID | t >= 2c_0 rho: total <= -ab/(rho t); t < 2c_0 rho: -0.0346 <= -3/100; (c): 0.905 <= 0.95; no circularity in M, k_0, c_3 |
| Lemma 4.3 | VALID | (4.6) for curved sides; -0.1475 c_5 <= -c_5/8; end points with a = infinity |
| Lemma 5.1 | VALID | n (delta/delta_1)^(1/2) <= C c_6^(1/2) |
| Lemma 5.2, 5.3 | VALID | s_0 <= c_3^2/(200 C_1); s_1 <= 0.4 c_4 r_1; eps_0 >= 0.495 r |
| Section 6.1, Lemma 6.1 | VALID | (3.1) after the reduction; nodes within delta of the boundary |
| Prop. 6.2 | VALID | Cases 1-3: all hypotheses of Lemmas 5.2, 5.3 hold at each use, also for references in Gamma minus F; factor 1-s_0 s_1 |
| Prop. 6.3 (read before only by the first reader) | VALID, wording: FIX 6 | Q >= 2n; separation 2 Delta; log Q <= L; (1.2) is used elsewhere only to make delta_1, Delta small |
| (7.1), (I1)-(I3) | VALID | concavity of dist in a convex polygon, Harnack |
| Lemma 7.1 | VALID | (7.3) in the three cases t < 2c_0 rho, eta >= t/8, eta < t/8 |
| Lemma 7.2, 7.3 | VALID | Cases 1-5; both references may move at one index; (7.5): -0.09 beta <= -0.07 eps/t |
| (7.6), Remark 7.4 | VALID | hyperbolic counting; after the reduction only (1.2), (3.1) and "boundary of W in K" are used |
| (G1), (G2), Lemma 8.1, 8.2 | VALID | constants 2T+2 and 4(T+1); error 1/n per node; p_m <= gamma_m |
| Lemma 8.3 (exponent 4) | VALID | see Section 3 |
| Section 9.1 | VALID | mean zero of the costs over mu; density abs(x-v)^(1/theta-1) |
| Sections 9.2, 9.3 | correct | |

## 2. Issues

No fatal and no major issue. Four minor (1-4), three cosmetic (5-7), one on the sheet (8). Fixes 1-7 were compiled together in a copy: 23 pages, no undefined references, no overfull boxes (program `n162_code_audit2/apply_fixes.py`).

**Issue 1 (minor). Lemma 3.1(b), (e), line 264.** Near a corner v of an arc both unit normals at y have the property stated in (b), since both sides of the arc lie in Omega_Gamma. For the normal that points into the angle, (e) is false. Example: Gamma = [0,1] u [0,i], v = 0, y = rho, nu = i, u = g_Gamma. Then u(y+c_0 rho nu) is of the order rho^2 and u(v-rho e_v) of the order rho^(2/3); the exact conformal map gives the ratio 2.8e-3, 1.3e-4, 5.9e-6, ... for rho = 0.1, 0.01, 0.001, ... The right choice is made only inside the proof of (b). Lemma 3.3 uses "nu as in (b)", so the choice belongs to the statement. Replace the item (b) by
```latex
\item There is a unit normal vector $\nu$ of $\Gamma$ at $y$ such that $D(y+c_0\rho\nu,c_0\rho)\subset\Omega_\Gamma$ and $D(y-c_0\rho\nu,c_0\rho)\cap\Gamma=\emptyset$. If $\rho<\rho_*$ and the vertex $v$ next to $y$ is a corner, then $\nu$ can be chosen such that it also points away from the angle between the sides at $v$, that is, $\nu\cdot e_v<0$. We always choose $\nu$ in this way.
```
The proof of (b) already contains this; (e) and Lemma 3.3 need no change.

**Issue 2 (minor). Section 1.3, "General sets", line 140.** Theorem 1 of \cite{PD} has two hypotheses, uniform perfectness of the outer boundary (its (1.3)) and doubling (its (1.4)), and q depends on both constants. The paper names only the second. Replace the sentence "If in addition the equilibrium measure is doubling ... depends on the doubling constant." by
```latex
If the outer boundary is uniformly perfect, the equilibrium measure is doubling on it and the points $x_j$ lie there, then $\Lambda_n\le\exp(C(\log n)^q)$ and a local law as in Theorem~\ref{thm:reg}\,(iv) are proved in \cite{PD}, with an exponent $q$ that depends on the constants in the first two of these hypotheses.
```

**Issue 3 (minor, credit). Section 1.4, line 152.** The two moving references form a probability measure with two atoms. For the line this form of the argument of \cite{AN}, with the same weights, is written out by Pouchol \cite[Section~3.1]{Po}. The sheet N162 and \cite[Section~1.3]{PD} say so, this paper does not. Replace "On the line one uses two reference points $y-a$, $y+b$ with the weights $\frac b{a+b}$ and $\frac a{a+b}$." by
```latex
On the line one uses, as in \cite{AN}, two reference points $y-a$, $y+b$ with the weights $\frac b{a+b}$ and $\frac a{a+b}$; a random choice between two reference points, as a reformulation of this averaging argument, was used by Pouchol \cite[Section~3.1]{Po}.
```

**Issue 4 (minor, credit). Section 1.3, end of "General sets", line 140.** Theorem 4 (iv) is a result on the distribution of the nodes, but no earlier result on this is named. \cite{PL} and \cite{PD} name Pritsker (sets with a Hoelder continuous Green function) and Goetz (quasiconformal curves). Replace the last sentence of the paragraph, "This is better than what follows from Theorem~\ref{thm:reg}.", by
```latex
This is better than what follows from Theorem~\ref{thm:reg}. For earlier results on the distribution of Leja points, due to Pritsker and to G\"otz, see \cite[Section~1.3]{PD}.
```

**Issue 5 (cosmetic). Section 5.1, line 540.** The sentence is true, but (5.2) needs more: Lemma 2.1 is used with d = 6 Delta/tau, so n g_K <= 1 is needed up to the distance 2d = 12 Delta/tau. This holds, since A(12 Delta/tau)^b = 1/n. Replace "If $\dist(z,K)\le12\Delta$, then $n\,g_K(z)\le1$." by
```latex
If $\dist(z,K)\le12\Delta/\tau$, then $n\,g_K(z)\le1$.
```

**Issue 6 (cosmetic). Proof of Proposition 6.3, line 707.** "with $1$ in place of $\log Q$ in (5.3) and in Step 1" can be read the wrong way round. Replace "this holds at all points at which $n\,g_K\le1$ was used before, with $1$ in place of ... Proposition~\ref{prop:H}." by
```latex
this holds at all points at which $n\,g_K\le1$ was used before. So in \eqref{eq:hD} and in Step~1 of the proof of Proposition~\ref{prop:H} the bound $1$ for $m\,g_K$ is replaced by $\log Q\le L$, and nothing else changes there.
```

**Issue 7 (cosmetic). Section 1.4, line 160.** Lemma 8.2 gives gamma_m + 1/n, not gamma_m. Replace "Then the cost of $x_m$ is at most $\gamma_m$, the value at $x_m$ of the Green function with pole $y$ of the complement of these discs." by
```latex
Then the cost of $x_m$ is at most $\gamma_m+\frac1n$, where $\gamma_m$ is the value at $x_m$ of the Green function with pole $y$ of the complement of these discs.
```

**Issue 8 (cosmetic, sheet N162, line 388, "Still open").** The sheet says that Proposition 6.3 "has not been audited". I derived it again and it is correct. When the paper is accepted, replace "it is stated and proved in the draft \texttt{paper/\allowbreak leja-planar-sets} (Proposition~6.3), which has not been audited." by
```latex
it is Proposition~6.3 of \texttt{paper/\allowbreak leja-planar-sets}; this proposition was read in the paper audit, but not in the hostile audit and not by the blind reader.
```
and change "draft, paper audit pending" in the audit records. Apart from this, the head line, the results (a), (b), both proof outlines and "Still open" agree with the paper. I did not check the older results (c)-(g) of the sheet again.

## 3. The statements that few readers have seen (STATUS.md)

**Theorem 4 (i)-(iii), exponent 4 (Lemma 8.3).** Own derivation: Lemma 8.1 gives sum over I of g_E(x_i,y) <= 4(T+1) when abs(I) <= abs(J). Adding B_m lowers Psi by at least p_m a_m/2 >= gamma_m a_m/(8 kappa_1), so sum gamma_m a_m <= 32 kappa_1 (T+1). For a_m < h: P(F_i and F_m) <= (2/kappa_1) p_i g(x_m,x_i) by the strong Markov property, since B_m lies in E_(i+1); with p_i <= 2 p_m on a class, E X^2 <= (1+8h/kappa_1) E X, so E X <= 1+8h/kappa_1. There are at most kappa_2 classes with p_m > 1/n. The choice of h gives 64 (kappa_1 kappa_2 (T+1))^(1/2) + 8 kappa_1 kappa_2 per block. The blocks cover [0,N), and abs(I_r) <= abs(J) also for the truncated block. T <= C(l^2 (T+1)^(1/2) + l^3), T finite, hence T <= C l^4. Every constant in the text is right.

**Lemmas 3.3-3.5 (integrator).** The gain is c_2 (h/rho) B(x) with B(x) = g(z_0) + log(abs(x-z_0)/abs(x-z_1)); the first term is needed only for abs(x-v) > 2r_*, and there g(z_0) >= c rho^kappa with kappa < 1 beats rho/r_*. The order of the constants (kappa, r_*, rho_*, c_0, c_1) has no circle.

**Prop. 6.3, Remark 7.4, Section 9.1.** Correct; no other use of (1.2) in Sections 5, 6.1-6.3 than the ones named in the proof (I went through all places where Delta, delta_1, delta or g_K occur).

## 4. Attempts to refute (numerical, evidence only; programs in n162_code_audit2/)

| Statement | Test | Outcome |
|---|---|---|
| Theorems 1, 3 | Leja sequences, n = 400, two starting points each: square, triangle, bent segments 60 and 10 degrees, Cantor set on a side of a square, square with one side replaced by a Cantor set | Lambda_400 between 17.5 and 102.1; log Lambda_n/log n < 0.8 |
| same, tau = 0.5 and 0.1 | five sets (also the closed square with inner nodes), three rules that choose bad admissible points, n <= 240 | log Lambda_n/log n <= 1.82 |
| Lemma 3.3 | exact conformal maps of the exterior: square, triangle, bent 60, 120, 10 degrees; rho = 1e-1, ..., 1e-10 | the gain constant c_1 tends to 0.0232, 0.0213, 0.0213, 0.0234, 0.0185; without the restart at z_1 it tends to 0 like rho^(pi/(2pi-omega)), as the paper says |
| Lemma 4.1 | 400-digit arithmetic, 40000 samples | (a) sup -0.0872 (bound -0.05); (c) sup 0.999999997 (bound 1) |
| (4.4), (4.6) | curvature jumping between -1 and 1; five angles with curved sides | error at most 0.064 min(ab/abs(sigma),1); at most 0.51 eps |
| Lemma 4.2(a) | M (about 1.3e4) and k_0 (about 1e7) from the formulas of the paper with the measured c_1 and c_0 = 1/16, limit a,b -> 0, five sets, rho >= 1e-8 | sup of rho t cost/(ab) = -24.8 (needed: -0.01) |
| Lemma 4.3(a) | M_v, k_v from the formulas of the paper with r_* = 1/4, limit a,b -> 0; also x inside the polygon | sup of t cost/eps = -0.499 (needed: -0.0031) |
| (7.3) in Lemma 7.1 | exact Green function of the square | constant C between 1.47 and 1.97 for all tested rho and h |
| Lemmas 8.1, 8.2 | Leja sequences on four sets, n = 96 | largest ratio left side/right side: 0.50 and 0.39 |
| Lemma 8.3 | same; the bound itself and each step of the proof | the final bound is too generous to be tested at this n (ratio 0.009), so the steps were tested one by one: (8.5) 0.64 and 0.57; growth of Psi 0.50; P(F_i and F_m) 0.32; second moment on classes with at least two nodes 0.65; E X 0.30 |

These tests cannot confirm the theorems: n is small and the constants of the paper are astronomically large. False alarms of my programs, all explained: `test_line.py` prints a positive value for Lemma 4.1(a) (cancellation in double precision); a first version of the vertex test used the tail bound h/(2t^2) for scales h larger than t.

## 5. Sources

Opened and compared with the use in the paper: \cite{AN} (quotation verbatim; Theorem 1; weights of the two references), \cite{Po} v2 (Theorem 1.1, Section 3.1), \cite{BKS} Theorem 3.9, \cite{Ou} Theorem 1, \cite{An}, \cite{PL}, \cite{PD}, \cite{PC}. \cite{To}: only the published abstract (positive capacity, tau-Leja points); it agrees. Not opened: \cite{CT}, \cite{GM}, \cite{Pom}, \cite{TT}, \cite{BC}; the pages 562-563 of \cite{CT} are quoted as in \cite{AN}. The bibliographic data of the journal papers agree with Crossref (not checked there: \cite{CT}, \cite{GM}). Web searches found no competing result for plane sets.

## 6. Formal points

First page and pdfauthor "Curated by Paata Ivanisvili": yes. Acknowledgments sentence: verbatim as prescribed. No other product or company names, no e-mail addresses. All 14 references are cited, no undefined references, no overfull boxes; the PDF agrees with a rebuild from main.tex. The question of \cite{AN} is quoted verbatim; the authors name no special case, and the paper says correctly that general uniformly perfect sets stay open (only exp(C log^4 n)). Every sentence of the abstract follows from Theorems 1, 3, 4 and Corollary 5.

## 7. Optional improvements

1. Abstract: "unless this is a union of convex polygons and polygonal arcs" - better "unless this is a union of boundaries of convex polygons and of polygonal arcs".
2. Section 1.3, line 138: "with a reference to unpublished notes" - better "with a reference to the problem sheet N162", because \cite{PC} cites it under this name.
3. Section 1.3: Irigoyen, and Calvi and Phung, treat images of Leja sequences of the disc under exterior conformal maps (named in \cite{PL} and on the sheet); half a sentence would be enough.
4. After Lemma 3.3: the limit of the gain constant for rho -> 0 is about 0.02 for the square, the triangle and bent segments (exact maps). A remark would show that the lemma is not empty.
