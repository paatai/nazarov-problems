Curated by Paata Ivanisvili

# Hostile audit of Theorem 10 (N114): `constructor_A4.md`, `PLANAR_UPPER.md`, `PLANAR_LOWER.md`, (Q)

22 December 2026. Final version of this report; all times are Pacific time. **Part I** audits the frozen texts. **Part II** is my earlier audit of `NOTE_A4.md` (final 11:54), with corrections.

Audited versions (md5): `constructor_A4.md` b3e27777e28de28585e3a8bb67743f33; `PLANAR_UPPER.md` 6c4c62b64b3a8ea095470e3893956ecf; `PLANAR_LOWER.md` cdf7f835bef0376a927fcd99375504a1; `Q_CHECK.md` f27223f2a966cb239490bc872a02382f; `code_PL/lower.cpp` cbd5538c2c3ba9bed9fb4bf488ff270d; `code_PL/cells_56.txt` a398e71bacea7094345eeea0fd408b83; `code_Q2/certificate_56c.txt` bf280bd7bf8de61a302713d69c2a652b; `code_Q2/lower_target_56.txt` f7b344e74fa7f9e6b2c25ec9eb390869. I did not open any `blind_*` file, nor the reports of the other two readers. `PLANAR_LOWER.md` was changed at 12:13 (now md5 0debe1657150233b28e2ae6dd9bc2867): status, results, checks and list of files only; Sections 1–4 are the same, and H1 is not yet inserted there.

# Part I. The frozen proof

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 10** (every origin-symmetric convex body in $\mathbb R^3$ with constant perimeters of central sections is a ball) | **VALID** as a computer-assisted proof, **with two sentences to be added** (H1, H2) |
| Theorem 9, in particular the new Step 3 | **VALID** |
| Section 1: (1.1)–(1.4), the region $\Omega$ | **VALID** |
| Corollary 11 | **VALID** |
| `PLANAR_UPPER.md`, Theorem U | **VALID** (no computation is needed for it) |
| `PLANAR_LOWER.md`, Theorem PL (a): Lemma 1, Proposition 2, Sections 4 and 5 | **VALID WITH FIXES** H1, H2 |
| Finite computation for Theorem PL (a), 291 cells | **CONFIRMED** by my own program on all 291 cells (smallest slack $0.0044$) |
| `PLANAR_LOWER.md`, Section 6 (rounding) | **VALID** |
| (Q) with `certificate_56c.txt`, $L=L_{56}-0.06$, $\mu_*=0.56$ | **CONFIRMED** by my own program on the whole region $\Omega$ |

**Not audited:** Section 6 of `constructor_A4.md` and everything that belongs only to the second route (Lemma M, Theorem PL (b), Proposition I, `certificate_Q.txt`); `verify_q.py`; the source of `qcheck.cpp` (I only ran it: its output is reproduced). Theorem 10 does not need them, because (Q) has its own confirmation.

## 2. Theorem 9 and the assembly

**2.1 Which bound is used where.** I checked that every hypothesis is available when it is used.

| Fact | Used for |
|---|---|
| $\mu_*\le\rho\le M_*$, (1.2) | class $\mathcal S(\rho_0)$; $X\le\rho^2/\mu_*^2-1$; $t_m$ in `PLANAR_LOWER.md` |
| $\beta(\lvert V\rvert)\le\rho(V^\perp)$, (1.3) | $X\le\rho^2/\beta(\rho)^2$ for $\rho\ge1$; the point $P$ (only for the farthest point $V^*$) |
| $\rho(V^\perp)\le b(\lvert V\rvert)$, (1.3) | only in the proof of the lower bound in (1.3) |
| Theorem U | upper half of (P), for every curve of perimeter $2\pi$ and every support slope |
| Theorem PL (a) | lower half of (P), for $0.56\le\rho_0\le M_*$; the last node of the table, $1.2113637$, is larger than $M_*=1.21136332$ |
| (Q) | on all of $\Omega$, including the limit $X\to0$ |

Every section of $K$ through $\theta$ is in $\mathcal S(\rho(\theta))$, for every $\theta$ and every direction. The two verified versions of (Q) use $L_{56}-0.08$ and $L_{56}-0.06$; (P) is proved with $L_{56}-0.06$, and $N$ is monotone in $L$, so both fit. $U$ is finite and continuous for $x^2\le X_{\max}+0.1$.

**2.2 Step 2.** Correct. $l_\bullet+N(z_\bullet)$ is continuous on $\overline\Omega$, and $(1+\mu)(\rho-1)^2/X$ is lower semicontinuous with values in $[0,\infty]$, also at $(1,0)$ with the value $0$; $\Omega$ is compact because $X_{\max}$ is continuous. So the strict inequalities survive in a neighbourhood and for $L-\varepsilon$, $U+\varepsilon$.

**2.3 Step 3 (non-smooth bodies).** Correct. I checked:
* the order of the choices ($\delta$ first, then $l$ large) and the negation of the claim that gives the sequences;
* the local factors are $w_\delta$ in (i)–(iv) and $\rho_l-1$ in (v), (vi); they are exchanged before the division by $X_l$, and $\int(1+\mathrm{tr}Q_l+\det Q_l)$ is bounded;
* the right side is $2\pi(1+\mu)\int k_\delta-(1+\mu)\int w_\delta=0$ in the limit $l\to\infty$, for fixed $\delta$;
* limits of tangent planes of $K_l$ are supporting planes of $K$, so $(\rho(\theta),|v_*|^2)\in\Omega$ and $\langle v_*,e\rangle$ is a support slope;
* the lower bound uses (P) for $K$ itself at the points $\gamma\theta_n$, the upper bound the semicontinuity of $A$. (In fact $A_\theta(e)$ is jointly continuous, by dominated convergence; the argument in the text is also correct.)

**2.4 Identities.** Unchanged since Part II, Section 2. The identity (2.6) with `certificate_56c.txt` holds in my own code with a difference of $1.2\cdot10^{-11}$ (sizes $5.2$; `check_identities.txt`).

**2.5 Convexity is really used.** There are non-convex star bodies near the ball with constant perimeters (sheet N114). They are no contradiction: $Q\ge0$ is used in Step 1, and both planar bounds are for convex curves.

**2.6 Corollary 11.** Correct: $K\cap E$ is a convex body in every three-dimensional $E$, its central sections are the two-dimensional sections of $K$ in $E$, and the radius is the perimeter divided by $2\pi$.

## 3. Theorem U

I checked every line of Section 2 of `PLANAR_UPPER.md`: the sum formula for $G_+(m)+G_-(\pi-m)$ and its derivative in $\alpha$; the choice of $m_\pm$ in both cases; $z'=\lambda z\cos m$, $s'=-\lambda z\sin m$; both formulas for $H$ and $H>0$; $\frac{dr}{dm}>0$; $|\zeta|<\frac\pi2$; the calibration with $\rho\le\rho_\ell$ on $0<r\le r_\pm$; the end terms, which cancel because $m_++m_-=\pi$ and $\rho(\frac\pi2)=\rho(-\frac\pi2)$; and case (b), where the left arc is the point $(\rho_0/x,0)$. All are correct. Case (a) agrees with my own minimization over $(\lambda,m_+)$ to $3\cdot10^{-15}$ (Part II).

## 4. Theorem PL (a)

**4.1 Reduction.** Correct: (1.1); the reduction to $0\le r^*\le\frac\pi2$; (a)–(d); the monotonicity of $\beta$; all parts of Lemma 1, including (2.1) and $\ell''\ge-\ell/4$; convexity in $\rho_0$ and in the common radius, also for type (C) with fixed $\zeta$.

**4.2 Proposition 2.** The list of cases is complete. A maximizer exists ($\mathcal K$ is compact and $F_\lambda$ is continuous on it). Every corner that is not on the circle is $P$, or $P$ is inside an adjacent edge, or it is on one of the lines $(\ast)$, $(\ast\ast)$; Steps 1–4 treat all combinations with the position before or after $P$. In Step 3 the two conditions for a maximum give $\theta_2\ge\frac{3\pi}4$, and (3.1) excludes every possible neighbour $Y$.

> **H1 (required; already announced in `MAIN_READY_4.txt`).** Step 4 needs the sentence: *if the edge $E$ itself lies on the line $s=-\rho_0-z$, its free end point $V$ can be moved along the line while $P$ stays on $E$, so the argument of Step 1 excludes this case.* The sentence is correct: there $d\times e_2=0$, $d_z>0$ and $d\times e_1=\frac{\rho_0+z(V_-)+s(V_-)}{\sqrt2}>0$.

**4.3 Section 4 (rounding of the angles).** Correct, with one missing sentence.

> **H2 (required, no effect on the numbers).** In type (C) $\zeta$ is replaced by an upper bound. Then $V=(\zeta,-\rho_0-\zeta)$ can have a *smaller* angle than $P$, and (2.1), which was proved for $\sin(r_+-r)\ge0$, does not apply to the motion of $P$. Add: *if $P\times V<0$ and the second summand of $T_+$ is not negative, then $T_+\ge-|P\times V|/z_P\ge-\rho_0\zeta/z_P$ by $(\ast)$. As $V$ is in the disc, $\rho_0\zeta\le\frac12\rho_0\big(\sqrt{2R^2-\rho_0^2}-\rho_0\big)\le\frac{\sqrt2-1}2R^2\le0.304<\mu_*^2\le\beta'^2$, so $T_+\ge-\beta'/\sin w$, and this is covered by the term $\beta'(\sin w'+|w-w'|)/\sin^2w$ in the program.* (If the second summand is negative, the proof of (2.1) does not use the order. When $P$ is moved, $(\ast)$ can fail by at most $\sqrt2\beta'|w-w'|$; this is covered by the summand $|w-w'|$, because $P\times V<0$ is possible only for $\sin w<\frac1{\sqrt2}$.)

This case does occur in the program, but rarely: 284 of about 2 million evaluations for $\rho_0\in[0.66,0.665]$, none in five other rows; the necessary term is at most $8\cdot10^{-7}$ there.

**4.4 The program `lower.cpp`.** I compared it line by line with Sections 3–5: nodes, edges, the terms (4.1) and (2.1), the bounds for the radius of a chord (also for $\pm A_0$ and the removed vertices), the extra terms for a change of order with $P$, the bound for $\zeta$, the empty cells, `voidP`, the corners in $(\rho_0,R)$, the bisection in $R$. I found no error. The rows of `cells_56.txt` contain all nodes of the table, and their $L$ is $L_{56}-0.06$ up to $10^{-10}$. The ten rows with the smallest slack ($0.0010$–$0.0076$) are reproduced exactly.

**4.5 Section 6 (rounding).** The estimate is sufficient: at most $700$ edges with errors below $10^{-10}$, and $10^{-6}$ is subtracted. My own program gives the same slacks in double and in 80-bit arithmetic.

**4.6 Own program** (`own_lower.cpp`, written from Sections 1–3 of the text). It uses Proposition 2, but it treats $P$ differently: in every cell of $r^*$ the point $P$ is replaced by *one* fixed point below all arcs of the cell, at a node. So $P$ is never rounded, and neither the extra terms nor H2 are needed. Nodes, cells and rounding terms are different too.
*Result:* **all 291 cells are accepted**; the smallest slack is $0.0044$, at $\rho_0\in[1.1415,1.142]$, $r^*=0$, $\lambda=1.95$ (`own_lower_56a.txt`). The critical cells are the same as in the author's run. The three most critical rows give the same digits in 80-bit arithmetic.
*Soundness test* (`dirmax.cpp`): $F_\lambda$ is maximized directly over free convex arcs of the class $\mathcal K$ for random $(\rho_0,R,r^*,\lambda)$ and compared with the upper bound of the program: $17\,000$ cases, no violation, smallest difference $0.0007$ (`dirmax.txt`). An earlier version of my program failed this test (three violations of $5$–$7\cdot10^{-4}$, caused by a wrong monotonicity in *my* bound for edges that end at $-A_0$); the author's program treats these edges correctly.
*Test of Proposition 2* (`prop2_test.cpp`): for random parameters $F_\lambda$ is maximized over free arcs with structured moves, and every corner of the best arc is classified: $1400$ cases (half of them in the box $\rho_0\in[0.75,1]$, $R\ge1.15$, $r^*\ge57^\circ$): $1126$ arcs of type (A), $268$ of type (B), $6$ with a corner on the line $(\ast)$ as in type (C), no other corner.

**4.7 Direct search** (`search_lower.py`, `compare_L.txt`, no proof): over admissible polygons with $\mu_*=0.56$ the smallest value of $a(S)-L$ is $0.049$, at $\rho_0=1.14$. This agrees with the search of the other reader.

## 5. (Q)

**Own program** (`own_q.cpp`, written from Sections 2.4, 3.2 and 4 of `constructor_A4.md`). Method: on every cell $l$ and $-(U_\lambda-L)\widehat z$ are expanded to second order at the centre, with bounds for the remainder; the maximum of the convex linear part is taken at the corners. The other two programs interpolate between corners.

| | (Q0) | (Q1) | (Q2) | cells |
|---|---|---|---|---|
| own program, $\Omega$, $L_{56}-0.06$ | $\ge0.0014$ | $\ge0.0010$ | $\ge0.0061$ | 25560, all accepted |

* $\Omega$ is covered completely: $\rho$ from $0.56$ to $M_*$, $X$ from $0$ to $X_{\max}$ of each $\rho$-cell, with a lower bound for $\beta$.
* The functions $l_\bullet$, $\widehat{z_\bullet}$ agree with my earlier Python version to $10^{-12}$; that version satisfies (2.6).
* *Soundness test* (`test_own_q.py`): at $1218$ random points of random cells the values, computed with other code and the exact $U$, are above the bounds of the program, with no exception; the smallest differences are about $10^{-5}$.
* *Rounding:* double precision; $10^{-8}$ is subtracted. Four critical boxes give the same digits in 80-bit arithmetic.
* All discretization errors are bounded by proved estimates (Taylor terms computed at the centre, Cauchy bounds for the tails, $\frac{h^2}{12}\sup|\partial_\varphi^2|$ for the trapezoidal rule, and a bound for the interpolation in $\beta$).
* `qcheck` with `certificate_56c.txt` and $L_{56}-0.08$: output reproduced (3588 cells, all proved).

## 6. What the proof depends on

Two finite computations (Theorem PL (a), and (Q)), each now done by at least two independent programs, and one inequality in one variable for $\mu_*=0.56$ ([A2], (1.4); audited before; checked again in closed form on a grid with steps $10^{-5}$ in $c$: the maximum is $3.12978<\pi$). The programs for Theorem PL (a), the author's and mine, share Lemma 1 and Proposition 2. So these two statements carry the most weight; I checked every step of their proofs, and tested them numerically (4.6, `check_small.py`).

## 7. Novelty and wording

*Search* (12:50, two searches). R. J. Gardner's file *Geometric Tomography, Second Edition: Corrections and Update*, version 3.0 of 14 September 2026, says about Problem 7.6: "The problem as stated, in all its versions, is still open." I found no later solution. *Verdict:* NEW AS FAR AS I CAN TELL.

*Does it answer the sheet?* Yes. The sheet asks whether there is an origin-symmetric convex body in $\mathbb R^3$ that is not a ball and whose central sections all have the same perimeter. Theorem 10 says: no.

*Wording that I accept* (after H1 and H2 are added, and after the two blind reconstructions and the other two readings are positive): the text in Section 11 of `constructor_A4.md`, with "The proof is computer-assisted: two finite computations, each confirmed by independent programs". It should say in addition:
* that the statement is for $\mathbb R^3$ and, in $\mathbb R^n$, for sections by two-dimensional subspaces; hyperplane sections in $\mathbb R^n$, $n\ge4$, remain open globally;
* that convexity is essential.

# Part II. Earlier audit of `NOTE_A4.md` (Theorem 9 as a reduction), 11:54, with corrections

Audited file: `NOTE_A4.md`, md5 2de855dbe2412ed30572b460cefdca6a.

**Corrections made in the final version.** (1) The curve with $\mu_*=0.56$, $\rho_0=1.13$, $a=-1.8196$, which I gave at 11:54, is **not convex** (the reader who wrote `Q_CHECK.md` found this; a turn of $-2.9^\circ$ was hidden by edges of length $10^{-4}$, because my constraint used cross products that were not normalized). The correct smallest value found there is $-1.7741$. (2) So my statement that the lower table with $\mu_*=0.62$ is violated for $\mu_*=0.56$, and that Lemma M is therefore indispensable, is **withdrawn**. The main line of `constructor_A4.md` uses $\mu_*=0.56$ and another table. (3) The search and `counterexample_L.txt` were repeated with a test of the turning angles; the other entries of the table in G2 do not change.

I also read `constructor_A2.md` and `constructor_A3.md` (as far as they are used), `code_A4/` and, after my own work on Sections 1–6, `ERRATA_A4.md`, `PLANAR_INTERFACE.md`, `PLANAR_UPPER.md`. I did not open any `blind_*` file. Own code: `code_audit_A4/`.

## II.1. Verdicts

| Claim | Verdict |
|---|---|
| Section 1: (1.1)–(1.3), bounds $\mu_*=0.56$ and $M_*$ | **VALID** |
| Lemma 1 (constants $I_m$, $c_0$, both factors $(-1)^m$) | **VALID** |
| Lemma 2 | **VALID** |
| (3.1), (3.2) | **VALID** |
| Section 4: all coefficients $z_\bullet$, $l_\bullet$; Proposition 3 | **VALID** |
| **Theorem 9** | **VALID WITH FIXES** (F1–F3; they concern only the text of the approximation step) |
| (6.1) | **VALID** |
| 6.2, upper bound | **VALID** under its condition "if the extremal exists"; Theorem U of `PLANAR_UPPER.md` removes the condition |
| Lemma 4, without $P$ | **VALID**, with a simpler proof (F4) |
| 6.3: "then $P$ is allowed as one more vertex (same proof)" | **INVALID** (G1). Counterexample and repaired lemma in Section 4 |
| Section 7: lower table, and the certificate that uses it | **INVALID** for $\rho_0$ near $M_*$ (G2); already withdrawn in `ERRATA_A4.md`, item 1 |
| Section 8, item 1: error analysis of the lower bound "looks harmless" | **INCOMPLETE**: two of its statements are false (G3, G4) |

Theorem 9 is a correct reduction. The note does not solve N114, and it says so.

The new texts for (P) and (Q) are audited in Part I.

## II.2. The reduction (Sections 1–5): what was checked

**2.1 Lemma 1.** $I_0=0$ (in the continuation of $\int|\cos|^s$ the factor $1/\Gamma(1+\frac s2)$ vanishes at $s=-2$), $I_1=4\pi$, $I_{m+1}+I_{m-1}=-2I_m$, so $I_m=(-1)^{m+1}4\pi m$. For $w=\sin^2r\cos2\varphi$: $Rw=2\pi P_2(0)w=-\pi w$; the left side is $-1$, the right side $8\pi^2c_0$. The product is $(-1)^m\frac m\pi\int_0^\pi A\cos2m\varphi\,d\varphi$, and the rotation by $\pi/2$ from $u$ to $\tau$ gives $(-1)^m$ again. The lemma holds for each fixed $\theta$, so $Z$ need not be smooth in $\theta$ (it is not where $X=0$).

**2.2 Lemma 2.** With $n=-se_1+ce_2$: $y_n=-\sqrt Xs$, $H_{n\tau}=-sc(1+X-Q_{11})-(c^2-s^2)Q_{12}+sc(1-Q_{22})$. Lemma 1 of [A3] gives exactly $Z_h-f\det H+fX$. On the other side $\int\xi^2b\,du=\mathrm{cof}(\nabla^2w+wg)(v,v)$. The integrations by parts use $\mathrm{div}(fJv)=0$, $JHJ=-\mathrm{cof}H$, $\mathrm{div}\,\mathrm{cof}H=-v$ (Ricci curvature $1$), $\langle\mathrm{cof}H,H\rangle=2\det H$. The terms $w(fX-f\det H)$ are equal on both sides, and $m[Z_h]+\frac12hXH_{22}=\frac1{16}[h'X^2+hX(4+3X-3Q_{11}-Q_{22})]$.

**2.3 (3.1), (3.2).** Derived again: $Tq=\det q\,g$, $T(v,v)=Xq_{22}$, $\langle T,g\rangle=\mathrm{tr}\,q$. Correct.

**2.4 Section 4.** I derived every coefficient again. The terms that are not divisible by $X$ are $\pm w\rho\det Q$, $\pm\frac12\rho w\,\mathrm{tr}Q$ and $(1+\mu)\rho w$. The first two cancel; the third is $(1+\mu)[(\rho-1)^2+(\rho-1)]$. On the set $X=0$ the integrand is $(1+\mu)\rho w$, so nothing is lost there, also if this set has positive measure. $C=\sqrt{1+\xi^2}$, $m[\frac2{C(1+C)}]$, $F$, $e$, $g_j$ are smooth functions of $(y,X)$ or $(y,\xi)$ up to $X=0$.

**2.5 Numerical test** (`check_identities.py`; formulas typed from the note, not from the author's code). Two random bodies, not convex, $\max X=0.73$ and $0.50$: Lemma 1 pointwise $10^{-14}$; (1.2) pointwise by differences $3\cdot10^{-8}$; Lemma 2, (3.1), (3.2) $10^{-12}$; Proposition 3 with `certificate.txt`, with `certificate_Q.txt` and with two random sets of multipliers: difference at most $1.3\cdot10^{-11}$, sizes $3$–$5$.

**2.6 The pointwise inequalities.** $\det Q\ge0$ and (Q2) have the right sign. For fixed $\theta$ the form $(l_{11}+E_{11})Q_{11}+(l_{22}+E_{22})Q_{22}+E_{12}Q_{12}$ is linear in $Q$, and every $Q\ge0$ is a sum of two terms $\kappa\,\beta\otimes\beta$, $\kappa\ge0$. So the rank-one directions are equivalent to all $Q\ge0$. $E(z)\ge N(z)$, because $A\widehat z\ge\frac{U+L}2\widehat z-\frac{U-L}2|\widehat z|$.

**2.7 Are all sections admissible?** Yes. If $\mathrm{per}_K\equiv2\pi$, the section through $\theta$ in the direction $\varphi$ has perimeter $2\pi$, satisfies the a priori bounds and (6.1), and has the slope $\sqrt X\cos\varphi$ at $\theta$, for every $\theta$ and $\varphi$.

**2.8 A priori bounds.** $M_*$: rhombus argument, correct. $\mu_*=0.56$: the largest half perimeter of the regions $\Pi_c$ is $3.1294<\pi$ (`check_tables.py`). For $0.57$ this argument fails ($3.147$).

## II.3. The approximation argument for nonsmooth $K$: required changes

**F1. Continuity of $A$.** No semicontinuity is needed. $\rho$ is Lipschitz, so $|\rho(\cos r\,\theta+\sin r\,e)-\rho(\theta)|/|\sin r|\le C$ for $|r|\le\frac\pi2$, and the integrand converges for every $r\ne0$ if $(\theta',e')\to(\theta,e)$. By dominated convergence $A_\theta(e)$ is **jointly continuous** on the compact set of pairs $e\perp\theta$, also where the tangent plane jumps. $A^{w_\delta}_\theta(e)$ is the mean of $A_{U^{-1}\theta}(U^{-1}e)$, so $A^{w_\delta}\to A$ uniformly. With the strict inequalities (P), the continuity of $L$, $U$ and the closedness of the set of support slopes, the contradiction argument gives both bounds at once. Delete the sentences on upper semicontinuity, second differences and compactness of $\bigcup\mathcal S(\rho_0)$.

**F2. How $w_\delta$ enters.** "Proposition 3 holds for $K_l$ if the local factors $w$ are replaced by $w_\delta$" is not correct as written: (3.1) and (3.2) are used with $\Phi=\frac12\rho w+XF$ and $g=\rho w\,m[\cdot]+Xe$, which must be functions of $(y_l,X_l)$. Correct order:
1. use (1.1)–(1.3) and Lemma 2 with $w_\delta$;
2. replace the local factor $w_\delta$ by $\rho_l-1$, before any division by $X$; this costs at most $C\|w_\delta-(\rho_l-1)\|_\infty\int(1+\mathrm{tr}Q_l+\det Q_l)$;
3. add (3.1), (3.2) with $w=\rho_l-1$.

The last integral is bounded by $\int\mathrm{tr}Q_l=\int(2+X_l)$ and (3.2) with $g=1$. The right side tends to $(1+\mu)\int(w_\delta-(\rho-1))=0$ as $l\to\infty$.

**F3. Region of (Q).** $K_l\supset\mu_*B$, so $1+X_l\le\rho_l^2/\mu_*^2$ holds exactly. The smaller region $X\le\rho^2/\beta(\rho)^2$ of `ERRATA_A4.md`, item 2, is correct for $K$, but for $K_l$ it holds only up to $o(1)$, uniformly in $\theta$ (same compactness argument). Then (Q0)–(Q2) are used in the form $\ge t-o(1)$, $\ge-o(1)$, $\ge-o(1)$; this is enough, because $\int X_l(1+\mathrm{tr}Q_l+\det Q_l)\le C$. The final text must say this.

With F1–F3 the proof of Theorem 9 is complete.

## II.4. Section 6

**(6.1).** Correct: the part of the disc of radius $b$ in the strip has perimeter $2\pi b-4b(\alpha-\sin\alpha)$. The printed values of $\beta$ are right.

**6.2.** The proof is correct, including the use of the support line for $r\le r_*$ and the cancellation of the end terms. The closed form agrees with the curve to $10^{-7}$ (`upper.py`). *Existence:* for $\mu_*=0.56$ the extremal for the best $\lambda$ does not exist near the largest slopes for $0.85\le\rho_0\le1.05$; a slightly larger $\lambda$ is admissible and costs at most $0.001$. Theorem U of `PLANAR_UPPER.md` treats all cases. I checked its Section 2; its case (a) agrees with my own minimization over $(\lambda,m_+)$ to $3\cdot10^{-15}$.

**F4 (Lemma 4).** Correct. For $d=(1,0)$ the second derivative has a sign only if both edges move outwards, which is not stated; but $d=(0,1)$ always works, since $\iint\frac{dA}z$ is linear in vertical displacements. The radial displacement of the errata works as well.

**G1 (the statement about $P$ is false).** If $P$ lies on the edge from $V$ to the *next* vertex $V_+$, the functional is not convex along the line $V_+P$.
*Example* (`lemma4_counterexample.py`, no grid): $\rho_0=1.0142$, $\rho_e=0.6968$, slope bound $\tan77.7^\circ$, tilt $-0.3$, $R=1.2017$, $\lambda=1.377$, $P=(0.1233,1.0411)$. The arc $A_0,V,E$ with $V=(0.052421,1.169770)$ inside $\mathcal R$ and $P\in VE$ has the value $2.500036$. The best arc with vertices on $\partial\mathcal R\cup\{P\}$ has $2.491887$. (This slope bound is larger than those of 6.3.)
*Within the parameters of 6.3* the statement is false as well, but by very little (`lemma4_inrange_hp.py`, 50 digits): the excess is $1.4\cdot10^{-4}$ for a right arc with $\rho_0=1.0684$, $\rho_e=0.593$, tilt $-0.114$, $R=1.1451$, $\lambda=1.012$, $P=(0.0544,1.1235)$, $V=(0.049116,1.134522)$, and $9\cdot10^{-6}$ for a left arc with $|P|\approx\beta(R)$. In random tests the largest excess was $1.5\cdot10^{-4}$ for right arcs ($632$ critical arcs, $|P|\ge R-0.03$) and $10^{-5}$ for left arcs ($3034$ critical arcs, $|P|=\beta(R)$); see `lemma4_range.txt`. So the numbers are hardly affected, but the proof is. *(Correction: an interim message of 10:54 gave $2.497238$ for the first example and said that there is no violation within the parameters of 6.3. Both were wrong, because of a cancellation error in my formula for very short edges.)*

> **Lemma 4′ (repair by the auditor).** Let $\mathcal R$ be the part of the quadrant in a disc with centre $0$ and in the half planes of the support lines at $A_0$ and $E$. Among the convex polygonal arcs from $A_0$ to $E$ in $\mathcal R$ with at most $k$ vertices that pass above or through $P$, let $\Gamma$ maximize $\Phi=\lambda\cdot\mathrm{length}-\int(\rho-\rho_0)\frac{dr}{\sin r}$. Then the vertices of $\Gamma$ lie on $\partial\mathcal R\cup\{P\}$, with at most one exception: the first vertex $V_1$, if $P$ is an inner point of $V_1V_2$ and $V_2\in\partial\mathcal R\cup\{E\}$. In this case, with the slope angle $a$ of $A_0V_1$ and the normal angle $b$ of $V_1V_2$,
> $$\lambda\cos a\,\tan\tfrac{a+b}2=1,\qquad\tan a\,\sin(a+b)\ge1 .\tag{E}$$
> So the slope of $A_0V_1$ is at least $1$, and there is no exception if the slope bound is less than $1$.

*Proof.* Let $V\notin\partial\mathcal R\cup\{P\}$ be a vertex of $\Gamma$ with neighbours $V_\mp$, normal angles $m_1<m_2$ of its edges, $\epsilon=m_2-m_1$.

(1) *$P$ is not an inner point of an adjacent edge.* Small vertical displacements of $V$ are admissible. The integral is linear and the length strictly convex in them, so $\Phi$ has no maximum.

(2) *$P$ is inside $V_-V$.* Move $V$ along this line. If $\cos m_1\ge0$, $\Phi$ is strictly convex. If $\cos m_1<0$, both edges go back towards the axis. With $J_i=\int_0^1\tau^iz(\tau)^{-i}d\tau$ along the edge from $V_+$ to $V$, at a critical point
$\Phi''=\sin\epsilon\,\big[(1+\cos\epsilon)J_1-\frac{|\cos m_1|}{|\cos m_2|}(z_V-z_+)J_2\big]>0$, because $(z_V-z_+)J_2\le J_1$, $|\cos m_1|<|\cos m_2|$ and $\epsilon<\frac\pi2$. So there is no maximum.

(3) *$P$ is inside $VV_+$.* By (2), $V_+\in\partial\mathcal R\cup\{E\}$. Move $V$ along this line. If $m_2\ge\frac\pi2$, $\Phi$ is strictly convex. Let $m_2<\frac\pi2$. Then $\Phi'=\lambda(1-\cos\epsilon)-|V_-V|\sin\epsilon\,I_1$, and at a critical point
$\Phi''=\sin\epsilon\,\big[(1+\cos\epsilon)I_1-\frac{\cos m_2}{\cos m_1}(z_V-z_-)I_2\big]$, with $I_i=\int_0^1\tau^iz(\tau)^{-i}d\tau$ along the edge from $V_-$ to $V$ and $(z_V-z_-)I_2\le I_1$. If $m_1\ge0$, this is positive. So $m_1<0$.
Then $V_-$ is not on the circle, since a chord of the disc that starts on the circle at the angle $r_-\ge0$ has a normal angle $>r_-$. By (1), $V_-$ is $A_0$ or on $\partial\mathcal R$; it is not on the support line at $E$, since then the rest of the arc would be on this line. If $V_-\ne A_0$, it is on the support line at $A_0$. Move it along this line: the integral is concave and $|V_-V|$ strictly convex, so there is no maximum. Hence $V_-=A_0$, $I_1=(z_V-z_-)I_2=1/z_V$, and $\Phi'=0$, $\Phi''\le0$ are the conditions (E). ∎

*Test* (`test_lemma4prime.py`): the derivative formulas agree with differences. In $2258$ converged local maximizations over all admissible polygons with $1$–$4$ vertices, $6$ interior vertices were of type (E); the only other two (one run) were not local maxima.
*Use.* Cells with $\min(\sqrt{\rho_0^2/\mu_*^2-1},\rho_0/\rho_e)<1$ need no change. In the other cells the dynamic program must also contain, for every node $V_2$ beyond $P$, the arc $A_0,V_1,V_2$ with $V_1$ from (E).

## II.5. Sections 7 and 8

**G2 (the lower table is wrong near $M_*$).** Found independently at 11:02; the author's errata, which I had not seen, are from 10:54. At $\rho_0=M_*$ the only admissible curve is the rhombus with half diagonals $M_*$ and $1$: $a=2M_*\ln\frac1{2M_*}=-2.1439$, while the table has $-1.82$. Explicit admissible curves, all constraints checked, $a$ by direct quadrature (`counterexample_L.py`):

| $\rho_0$ | 1.10 | 1.14 | 1.15 | 1.17 | 1.19 | 1.205 | $M_*$ |
|---|---|---|---|---|---|---|---|
| $a(S)$ | −1.578 | −1.842 | −1.892 | −1.957 | −2.035 | −2.107 | −2.144 |
| `lower_table.txt` | −1.562 | −1.798 | −1.823 | −1.861 | −1.852 | −1.832 | −1.823 |

Even with the room $0.04$, (P) fails with this table from $\rho_0=1.14$ on. So the check of (Q) in Section 7 has no meaning for these $\rho$, and the sentence that a direct minimization "found nothing outside these bounds" is not correct. (With the old table I reproduced (Q) with own code: minima $0.0165$, $0.0044$, $0.0072$. So the formulas and the transform $\widehat{\ }$ were implemented correctly.)

**G3.** "For fixed vertices the functional is convex in $\rho_e$ and in $\rho_0$ (so the ends of the cells suffice)" is false if the last edge touches $P$: then $\rho_e\mapsto\Phi$ has a concave kink. Example with an excess of $0.0136$ over both ends: $\rho_e\in[0.6683,0.7183]$, $V=(0.071,1.147)$, $P=(0.634,0.111)$, $\lambda=1.54$ (`kinks.txt`). In $\rho_0$ I found no excess. Repair: lower $|P|$ also by the change of the radius of the last edge over the cell.

**G4.** "Vertices on $\partial\mathcal R$ can be moved to neighbouring nodes at a cost of second order" is false at the corners of $\partial\mathcal R$ and for edges that touch $P$; there the cost is of first order. With nodes every $1^\circ$ the missing corners change the supremum by up to $0.0097$ in one half, while `lower_cells.c` has a slack of $0.002$. Repair: corners as nodes, or node radii of a polygon that contains $\mathcal R$; for $P$ the reduction by the node distance (`tolQ`).

G3 and G4 are gaps in the error analysis. They are not evidence that the new lower bound is wrong.

## II.6. The new numbers (`PLANAR_INTERFACE.md`), only as far as they touch this note

* *(Q), floating point, own code* (`check_Q2.py`; `certificate_Q.txt` md5 6e63648d5abed33996233a8d17210947, `planar_tables.txt` md5 1ca79f1801ba0df3be96c57dd51009f6, $\mu_*=0.62$, the smaller region): minima $0.0068$, $0.0037$, $0.0051$ over $8100$ points and $360$ directions. They are larger than the lower bounds in `verify_q.out` ($0.0035$, $0.0014$, $0.0048$), as they should be. I did not audit the interval arithmetic.
* *(P).* Superseded by Part I, 4.6 and 4.7. (See correction 2 above.)
* *Lemma M.* The averaging step is correct: $\int_{|y|}^{y_0}\frac{b\,db}{\sqrt{b^2-y^2}}=\sqrt{y_0^2-y^2}$, equality for $\rho\equiv1$, and the identity holds to $10^{-12}$ for a random $\rho$ (`lemma_m_search.py`). A direct search over polygons of the class for the smallest value of $\frac12\int\rho_SW/\frac{\pi y_0^2}4-1$ gives, for $y_0=0.66$: $0.064$, $0.010$, $0.0020$, $-0.0072$ at $\mu'=0.58$, $0.61$, $0.6199$, $0.63$. So the claim is plausible up to $0.62$ with very little room, and false at $0.63$. (The lower limit $a_{\min}$ of the version of 11:38, for which one sentence was missing, is no longer used in the frozen text.) The program was not audited.

## II.7. Later versions

The points F1–F3 and G1–G4 are treated in the frozen texts: F2, F3 are done; F1 is optional; G1 is replaced by Proposition 2 of `PLANAR_LOWER.md` (type (C) there is the exceptional arc of Lemma 4′ in other coordinates); G2 by new tables; G3, G4 do not occur in the new program, see `PLANAR_LOWER.md`, Section 5. Novelty and wording: Part I, Section 7.

# Files (`code_audit_A4/`)

*Part I:* `own_lower.cpp`, `own_lower_56a.txt`, `own_lower_longdouble.txt`, `dirmax.cpp`, `dirmax.txt` (Theorem PL (a)); `own_q.cpp`, `own_q_56c.txt`, `own_q_longdouble.txt`, `test_own_q.py`, `test_own_q.txt` ((Q)); `check_identities.py/.txt`, `coeffs.py` (identities, coefficients); `search_lower.py`, `search_lower_56.txt`, `compare_L.py/.txt` (direct search); `prop2_test.cpp/.txt`, `check_small.py/.txt` (Lemma 1, Proposition 2, H2, a priori bound).
*Part II:* `check_Q.py`, `check_Q2.py/.txt`; `upper.py`, `check_tables.py/.txt`; `counterexample_L.py/.txt`; `lemma4.c`, `lemma4_example.py`, `lemma4_targeted.py`, `lemma4_range.py/.txt`, `lemma4_counterexample.py/.txt`, `lemma4_inrange_hp.py/.txt`, `test_lemma4prime.py/.txt`; `kinks.py/.txt`; `lemma_m_search.py/.txt`, `check_amin.py/.txt`.
