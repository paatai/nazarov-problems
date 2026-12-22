Curated by Paata Ivanisvili

# Hostile audit of NOTE_A4.md (N114: Theorem 9, reduction to a finite verification)

22 December 2026. Audited file: `NOTE_A4.md`, md5 2de855dbe2412ed30572b460cefdca6a. All times are Pacific time; the first version of this report is from 11:11. I also read `constructor_A2.md` and `constructor_A3.md` (as far as they are used), `code_A4/` and, after my own work on Sections 1–6, `ERRATA_A4.md`, `PLANAR_INTERFACE.md`, `PLANAR_UPPER.md`. I did not open any `blind_*` file. Own code: `code_audit_A4/`.

## 1. Verdicts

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

**Not covered by this audit:** the new texts and programs for (P), (Q) and Lemma M (`constructor_A4.md`, `PLANAR_LOWER.md`, `PLANAR_UPPER.md` except its Section 2, `Q_CHECK.md`). Section 8 says how the points of this report are treated there.

## 2. The reduction (Sections 1–5): what was checked

**2.1 Lemma 1.** $I_0=0$ (in the continuation of $\int|\cos|^s$ the factor $1/\Gamma(1+\frac s2)$ vanishes at $s=-2$), $I_1=4\pi$, $I_{m+1}+I_{m-1}=-2I_m$, so $I_m=(-1)^{m+1}4\pi m$. For $w=\sin^2r\cos2\varphi$: $Rw=2\pi P_2(0)w=-\pi w$; the left side is $-1$, the right side $8\pi^2c_0$. The product is $(-1)^m\frac m\pi\int_0^\pi A\cos2m\varphi\,d\varphi$, and the rotation by $\pi/2$ from $u$ to $\tau$ gives $(-1)^m$ again. The lemma holds for each fixed $\theta$, so $Z$ need not be smooth in $\theta$ (it is not where $X=0$).

**2.2 Lemma 2.** With $n=-se_1+ce_2$: $y_n=-\sqrt Xs$, $H_{n\tau}=-sc(1+X-Q_{11})-(c^2-s^2)Q_{12}+sc(1-Q_{22})$. Lemma 1 of [A3] gives exactly $Z_h-f\det H+fX$. On the other side $\int\xi^2b\,du=\mathrm{cof}(\nabla^2w+wg)(v,v)$. The integrations by parts use $\mathrm{div}(fJv)=0$, $JHJ=-\mathrm{cof}H$, $\mathrm{div}\,\mathrm{cof}H=-v$ (Ricci curvature $1$), $\langle\mathrm{cof}H,H\rangle=2\det H$. The terms $w(fX-f\det H)$ are equal on both sides, and $m[Z_h]+\frac12hXH_{22}=\frac1{16}[h'X^2+hX(4+3X-3Q_{11}-Q_{22})]$.

**2.3 (3.1), (3.2).** Derived again: $Tq=\det q\,g$, $T(v,v)=Xq_{22}$, $\langle T,g\rangle=\mathrm{tr}\,q$. Correct.

**2.4 Section 4.** I derived every coefficient again. The terms that are not divisible by $X$ are $\pm w\rho\det Q$, $\pm\frac12\rho w\,\mathrm{tr}Q$ and $(1+\mu)\rho w$. The first two cancel; the third is $(1+\mu)[(\rho-1)^2+(\rho-1)]$. On the set $X=0$ the integrand is $(1+\mu)\rho w$, so nothing is lost there, also if this set has positive measure. $C=\sqrt{1+\xi^2}$, $m[\frac2{C(1+C)}]$, $F$, $e$, $g_j$ are smooth functions of $(y,X)$ or $(y,\xi)$ up to $X=0$.

**2.5 Numerical test** (`check_identities.py`; formulas typed from the note, not from the author's code). Two random bodies, not convex, $\max X=0.73$ and $0.50$: Lemma 1 pointwise $10^{-14}$; (1.2) pointwise by differences $3\cdot10^{-8}$; Lemma 2, (3.1), (3.2) $10^{-12}$; Proposition 3 with `certificate.txt`, with `certificate_Q.txt` and with two random sets of multipliers: difference at most $1.3\cdot10^{-11}$, sizes $3$–$5$.

**2.6 The pointwise inequalities.** $\det Q\ge0$ and (Q2) have the right sign. For fixed $\theta$ the form $(l_{11}+E_{11})Q_{11}+(l_{22}+E_{22})Q_{22}+E_{12}Q_{12}$ is linear in $Q$, and every $Q\ge0$ is a sum of two terms $\kappa\,\beta\otimes\beta$, $\kappa\ge0$. So the rank-one directions are equivalent to all $Q\ge0$. $E(z)\ge N(z)$, because $A\widehat z\ge\frac{U+L}2\widehat z-\frac{U-L}2|\widehat z|$.

**2.7 Are all sections admissible?** Yes. If $\mathrm{per}_K\equiv2\pi$, the section through $\theta$ in the direction $\varphi$ has perimeter $2\pi$, satisfies the a priori bounds and (6.1), and has the slope $\sqrt X\cos\varphi$ at $\theta$, for every $\theta$ and $\varphi$.

**2.8 A priori bounds.** $M_*$: rhombus argument, correct. $\mu_*=0.56$: the largest half perimeter of the regions $\Pi_c$ is $3.1294<\pi$ (`check_tables.py`). For $0.57$ this argument fails ($3.147$).

## 3. The approximation argument for nonsmooth $K$: required changes

**F1. Continuity of $A$.** No semicontinuity is needed. $\rho$ is Lipschitz, so $|\rho(\cos r\,\theta+\sin r\,e)-\rho(\theta)|/|\sin r|\le C$ for $|r|\le\frac\pi2$, and the integrand converges for every $r\ne0$ if $(\theta',e')\to(\theta,e)$. By dominated convergence $A_\theta(e)$ is **jointly continuous** on the compact set of pairs $e\perp\theta$, also where the tangent plane jumps. $A^{w_\delta}_\theta(e)$ is the mean of $A_{U^{-1}\theta}(U^{-1}e)$, so $A^{w_\delta}\to A$ uniformly. With the strict inequalities (P), the continuity of $L$, $U$ and the closedness of the set of support slopes, the contradiction argument gives both bounds at once. Delete the sentences on upper semicontinuity, second differences and compactness of $\bigcup\mathcal S(\rho_0)$.

**F2. How $w_\delta$ enters.** "Proposition 3 holds for $K_l$ if the local factors $w$ are replaced by $w_\delta$" is not correct as written: (3.1) and (3.2) are used with $\Phi=\frac12\rho w+XF$ and $g=\rho w\,m[\cdot]+Xe$, which must be functions of $(y_l,X_l)$. Correct order:
1. use (1.1)–(1.3) and Lemma 2 with $w_\delta$;
2. replace the local factor $w_\delta$ by $\rho_l-1$, before any division by $X$; this costs at most $C\|w_\delta-(\rho_l-1)\|_\infty\int(1+\mathrm{tr}Q_l+\det Q_l)$;
3. add (3.1), (3.2) with $w=\rho_l-1$.

The last integral is bounded by $\int\mathrm{tr}Q_l=\int(2+X_l)$ and (3.2) with $g=1$. The right side tends to $(1+\mu)\int(w_\delta-(\rho-1))=0$ as $l\to\infty$.

**F3. Region of (Q).** $K_l\supset\mu_*B$, so $1+X_l\le\rho_l^2/\mu_*^2$ holds exactly. The smaller region $X\le\rho^2/\beta(\rho)^2$ of `ERRATA_A4.md`, item 2, is correct for $K$, but for $K_l$ it holds only up to $o(1)$, uniformly in $\theta$ (same compactness argument). Then (Q0)–(Q2) are used in the form $\ge t-o(1)$, $\ge-o(1)$, $\ge-o(1)$; this is enough, because $\int X_l(1+\mathrm{tr}Q_l+\det Q_l)\le C$. The final text must say this.

With F1–F3 the proof of Theorem 9 is complete.

## 4. Section 6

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

## 5. Sections 7 and 8

**G2 (the lower table is wrong near $M_*$).** Found independently at 11:02; the author's errata, which I had not seen, are from 10:54. At $\rho_0=M_*$ the only admissible curve is the rhombus with half diagonals $M_*$ and $1$: $a=2M_*\ln\frac1{2M_*}=-2.1439$, while the table has $-1.82$. Explicit admissible curves, all constraints checked, $a$ by direct quadrature (`counterexample_L.py`):

| $\rho_0$ | 1.10 | 1.13 | 1.15 | 1.17 | 1.19 | 1.205 | $M_*$ |
|---|---|---|---|---|---|---|---|
| $a(S)$ | −1.578 | −1.820 | −1.892 | −1.957 | −2.035 | −2.107 | −2.144 |
| `lower_table.txt` | −1.562 | −1.740 | −1.823 | −1.861 | −1.852 | −1.832 | −1.823 |

Even with the room $0.04$, (P) fails with this table from $\rho_0=1.13$ on. So the check of (Q) in Section 7 has no meaning for these $\rho$, and the sentence that a direct minimization "found nothing outside these bounds" is not correct. (With the old table I reproduced (Q) with own code: minima $0.0165$, $0.0044$, $0.0072$. So the formulas and the transform $\widehat{\ }$ were implemented correctly.)

**G3.** "For fixed vertices the functional is convex in $\rho_e$ and in $\rho_0$ (so the ends of the cells suffice)" is false if the last edge touches $P$: then $\rho_e\mapsto\Phi$ has a concave kink. Example with an excess of $0.0136$ over both ends: $\rho_e\in[0.6683,0.7183]$, $V=(0.071,1.147)$, $P=(0.634,0.111)$, $\lambda=1.54$ (`kinks.txt`). In $\rho_0$ I found no excess. Repair: lower $|P|$ also by the change of the radius of the last edge over the cell.

**G4.** "Vertices on $\partial\mathcal R$ can be moved to neighbouring nodes at a cost of second order" is false at the corners of $\partial\mathcal R$ and for edges that touch $P$; there the cost is of first order. With nodes every $1^\circ$ the missing corners change the supremum by up to $0.0097$ in one half, while `lower_cells.c` has a slack of $0.002$. Repair: corners as nodes, or node radii of a polygon that contains $\mathcal R$; for $P$ the reduction by the node distance (`tolQ`).

G3 and G4 are gaps in the error analysis. They are not evidence that the new lower bound is wrong.

## 6. The new numbers (`PLANAR_INTERFACE.md`), only as far as they touch this note

* *(Q), floating point, own code* (`check_Q2.py`; `certificate_Q.txt` md5 6e63648d5abed33996233a8d17210947, `planar_tables.txt` md5 1ca79f1801ba0df3be96c57dd51009f6, $\mu_*=0.62$, the smaller region): minima $0.0068$, $0.0037$, $0.0051$ over $8100$ points and $360$ directions. They are larger than the lower bounds in `verify_q.out` ($0.0035$, $0.0014$, $0.0048$), as they should be. I did not audit the interval arithmetic.
* *(P).* With $\mu_*=0.62$ imposed, all curves that I found for $1\le\rho_0\le1.2$ lie at least $0.03$ above the new $L$ (`compare_L.txt`). With $\mu_*=0.56$ the new $L$ is violated ($\rho_0=1.13$: $a=-1.8196$, $L=-1.796$), so **Lemma M is indispensable**.
* *Lemma M.* The averaging step is correct: $\int_{|y|}^{y_0}\frac{b\,db}{\sqrt{b^2-y^2}}=\sqrt{y_0^2-y^2}$, equality for $\rho\equiv1$, and the identity holds to $10^{-12}$ for a random $\rho$ (`lemma_m_search.py`). A direct search over polygons of the class for the smallest value of $\frac12\int\rho_SW/\frac{\pi y_0^2}4-1$ gives, for $y_0=0.66$: $0.064$, $0.010$, $0.0020$, $-0.0072$ at $\mu'=0.58$, $0.61$, $0.6199$, $0.63$. So the claim is plausible up to $0.62$ with very little room, and false at $0.63$. The lower limit $a_{\min}$ in `constructor_A4.md`, 6.2, is right for all tilts numerically (`check_amin.txt`); the text gives a reason only for tilts for which the circle does not cut the corner, and one sentence is missing there. The program was not audited.

## 7. Novelty and wording

*Search* (two web searches, 11:06; the earlier audits have longer ones). The question is open in the literature: it is Problem 3 in the survey of Alfonseca, Nazarov, Ryabogin and Yaskin, "even in a small neighborhood of the unit ball". Known: bodies of revolution (Howard, Nazarov, Ryabogin, Zvavitch), analytic deformations of the ball (Rusu), polytopes (Yaskin). I found nothing like Theorem 9 or Proposition 3. *Verdict:* NEW AS FAR AS I CAN TELL.

*Wording that I accept for the sheet now:*
"*A reduction (not a solution).* Suppose $\mathrm{per}_K\equiv2\pi$. Pairing $\mathrm{per}_K$ and $\Delta\mathrm{per}_K$ with $R^{-1}(\rho_K-1)$ and adding identities that hold for every body gives an integral over $S^2$ of an expression that is linear in $1$, $Q$, $\det Q$ ($Q\ge0$ the curvature tensor); its coefficients depend only on $\rho_K$, $|\nabla\log\rho_K|$ and on the integrals $\int(\rho_K-\rho_K(\theta))\,dr/|\sin r|$ over the sections through $\theta$. So a positive answer follows from two bounds for planar convex curves of perimeter $2\pi$ and three inequalities in two real variables. The verification of these is in progress."
Not acceptable before (P), (Q) and Lemma M have rigorous proofs and a second reader: "N114 is solved".

## 8. Status of these points in the current texts

Seen at 11:41: `constructor_A4.md` (md5 c62f317105299ce8a0deb1254e1749d5), `ERRATA_A4.md` (3e530905ac2683b2b46d6688f678b809), `PLANAR_LOWER.md` (f0bc7a8d6e3573bcac3d3c8ea7d28bca). I read them only for the points of this report; this is not an audit of them.

| Point | Status |
|---|---|
| F1 | Theorem 9, Step 3, still argues with upper semicontinuity. This is correct but not needed. |
| F2, F3 | Done (Theorem 9, Steps 2 and 3). |
| G1 | Found independently by the author of `PLANAR_LOWER.md`. Its Proposition 2, type (C), is the exceptional arc of Lemma 4′ in other coordinates (a line of slope $1$ through $\pm A_0$). The errata and `constructor_A4.md` now refer to it. |
| G2 | New tables. |
| G3, G4 | The new program (circle vertices, admission of an arc for the whole cell, explicit rounding terms) is built in a different way, and the two false statements are no longer used. |

At 11:41 `PLANAR_LOWER.md` had placeholders for the result of its computation. A version of 11:54 (md5 6a5d8603c769c4e929ccd8e9f39cf25c) fills them in. I have not audited it.

## 9. Files (`code_audit_A4/`)

`coeffs.py`, `check_identities.py/.txt` (Sections 1–4); `check_Q.py`, `check_Q2.py/.txt` ((Q), old and new certificate); `upper.py`, `check_tables.py/.txt` (6.2, tables, a priori bound); `search_lower.py`, `counterexample_L.py/.txt`, `compare_L.py/.txt` (G2, new table); `lemma4.c`, `lemma4_example.py`, `lemma4_targeted.py`, `lemma4_range.py/.txt`, `lemma4_counterexample.py/.txt`, `lemma4_inrange_hp.py/.txt`, `test_lemma4prime.py/.txt` (G1, Lemma 4′); `kinks.py/.txt` (G3, G4); `lemma_m_search.py/.txt`, `check_amin.py/.txt` (Lemma M).
