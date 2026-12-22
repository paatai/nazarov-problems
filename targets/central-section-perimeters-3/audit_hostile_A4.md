Curated by Paata Ivanisvili

# Hostile audit of NOTE_A4.md (N114: Theorem 9, reduction to a finite verification)

22 December 2026. Audited file: `NOTE_A4.md`, md5 2de855dbe2412ed30572b460cefdca6a. FIRST VERSION. All times are Pacific time. I also read `constructor_A2.md`, `constructor_A3.md` (as far as they are used), `code_A4/`, and, after my own work on Sections 1–6, `ERRATA_A4.md`, `PLANAR_INTERFACE.md` and `PLANAR_UPPER.md`. I did not open any `blind_*` file. Own code: `code_audit_A4/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Section 1, (1.1)–(1.3); bounds $\mu_*=0.56$, $M_*$ | **VALID** |
| Lemma 1 (all constants and signs) | **VALID** |
| Lemma 2 | **VALID** |
| (3.1), (3.2) | **VALID** |
| Section 4: all coefficients $z_\bullet,l_\bullet$; Proposition 3 | **VALID** |
| **Theorem 9** | **VALID WITH FIXES** (F1–F3: only the text of the approximation step) |
| (6.1) | **VALID** |
| 6.2 (upper bound) | **VALID** under its condition "if the extremal exists"; the condition is removed by Theorem U of `PLANAR_UPPER.md` |
| Lemma 4 (without $P$) | **VALID**; the proof becomes simpler (F4) |
| 6.3, "then $P$ is allowed as one more vertex (same proof)" | **INVALID** (G1). Counterexample and corrected lemma in Section 4 |
| Section 7, lower table and certificate | **INVALID** for $\rho_0>1.09$ (G2); corrected by the author in `ERRATA_A4.md`, item 1 |
| Section 8, item 1 (error analysis "looks harmless") | **INCOMPLETE**: two of its statements are false (G3, G4) |

So Theorem 9 is a correct reduction. N114 is not solved by this note, and the note says so. With the corrected lower table the certificate of the note is void; a new one and a proof of the new a priori bound ($\mu_*=0.63$, Lemma M) are needed.

## 2. The reduction (Sections 1–5): what was checked

**2.1 Lemma 1.** $I_0=0$ (analytic continuation of $\int|\cos|^s$, the factor $1/\Gamma(1+\frac s2)$ vanishes at $s=-2$), $I_1=4\pi$, recursion $I_{m+1}+I_{m-1}=-2I_m$, so $I_m=(-1)^{m+1}4\pi m$. With $w=\sin^2r\cos2\varphi$: $Rw=2\pi P_2(0)w=-\pi w$, left side $-1$, right side $8\pi^2c_0$, so $c_0=-1/(8\pi^2)$. The product is $(-1)^m\frac m\pi\int_0^\pi A\cos2m\varphi$, and the rotation by $\pi/2$ from $u$ to $\tau$ gives $(-1)^m$ again. The lemma is an identity for each fixed $\theta$, so $Z$ need not be smooth in $\theta$ (it is not where $X=0$).

**2.2 Lemma 2.** With $n=-se_1+ce_2$: $y_n=-\sqrt Xs$, $H_{n\tau}=-sc(1+X-Q_{11})-(c^2-s^2)Q_{12}+sc(1-Q_{22})$, $H_{nn}=s^2H_{11}-2scH_{12}+c^2H_{22}$; [A3], Lemma 1 gives exactly $Z_h-f\det H+fX$. The right side: $\int\xi^2b\,du=\mathrm{cof}(\nabla^2w+wg)(v,v)$; the integrations by parts use $\mathrm{div}(fJv)=0$, $JHJ=-\mathrm{cof}H$, $\mathrm{div}\,\mathrm{cof}H=-v$ (Ricci curvature $1$), $\langle\mathrm{cof}H,H\rangle=2\det H$. The terms $w(fX-f\det H)$ are the same on both sides. $m[Z_h]+\frac12hXH_{22}=\frac1{16}[h'X^2+hX(4+3X-3Q_{11}-Q_{22})]$.

**2.3 (3.1), (3.2).** Derived again; correct ($Tq=\det q\,g$, $T(v,v)=Xq_{22}$, $\langle T,g\rangle=\mathrm{tr}\,q$).

**2.4 Section 4.** I derived every coefficient again from (1.1)–(1.3), Lemmas 1, 2 and (3.1), (3.2). The terms that are not divisible by $X$ are $w\rho\det Q$, $\pm\frac12\rho w\,\mathrm{tr}Q$ and $(1+\mu)\rho w$; the first two cancel, the last one gives $(1+\mu)[(\rho-1)^2+(\rho-1)]$. On the set $X=0$ the integrand is $(1+\mu)\rho w$, so the division by $X$ loses nothing there, also if this set has positive measure.

**2.5 Numerical test** (`check_identities.py`, formulas typed from the note, not from the author's code; $\rho\in[0.76,1.34]$, $\max X=0.73$, not convex). Lemma 1 pointwise: $8\cdot10^{-15}$. (1.2) pointwise by differences: $3\cdot10^{-8}$. Lemma 2: $10^{-16}$. (3.1), (3.2): $10^{-12}$. Proposition 3 with the certificate and with two random sets of multipliers: difference $6\cdot10^{-12}$, sizes $3.3$–$3.8$.

**2.6 The pointwise inequalities.** $\det Q\ge0$ and (Q2) have the right sign. For fixed $\theta$ the form $(l_{11}+E_{11})Q_{11}+(l_{22}+E_{22})Q_{22}+E_{12}Q_{12}$ is linear in $Q$, and every $Q\ge0$ is a sum of two terms $\lambda\,\beta\otimes\beta$, $\lambda\ge0$; so the rank-one directions are sufficient (and necessary). $E(z)\ge N(z)$ holds because $A\widehat z\ge\frac{U+L}2\widehat z-\frac{U-L}2|\widehat z|$.

**2.7 Sections.** For $\mathrm{per}_K\equiv2\pi$ every section through $\theta$, for every $\theta$ and $\varphi$, is in $\mathcal S(\rho(\theta))$: perimeter $2\pi$, the a priori bounds, and (6.1) with $V$ in the plane of the section. Its slope at $\theta$ is $\sqrt X\cos\varphi$.

## 3. The approximation argument for nonsmooth $K$ (required changes of the text)

**F1.** *No semicontinuity is needed.* $\rho$ is Lipschitz, so $|\rho(\cos r\,\theta+\sin r\,e)-\rho(\theta)|/|\sin r|\le C$ on $|r|\le\frac\pi2$, and the integrand converges for every $r\ne0$ if $(\theta',e')\to(\theta,e)$. By dominated convergence $A_\theta(e)$ is **jointly continuous** on the compact set of pairs $e\perp\theta$, also at points where the tangent plane jumps. $A^{w_\delta}_\theta(e)$ is the mean of $A_{U^{-1}\theta}(U^{-1}e)$, so $A^{w_\delta}\to A$ uniformly. With the strict inequalities (P), the continuity of $L,U$ and the closedness of the set of support slopes, the contradiction argument gives both bounds at once. The sentences on upper semicontinuity, on second differences and on "compactness of $\bigcup\mathcal S(\rho_0)$" should be deleted.

**F2.** *How $w_\delta$ enters.* "Proposition 3 holds for $K_l$ if the local factors $w$ are replaced by $w_\delta$" is not correct as written: (3.1) and (3.2) are used with $\Phi=\frac12\rho w+XF$ and $g=\rho w\,m[\cdot]+Xe$, which must be functions of $(y_l,X_l)$. Correct order: use (1.1)–(1.3) and Lemma 2 with $w_\delta$; replace the local factor $w_\delta$ by $\rho_l-1$ (cost at most $C\|w_\delta-(\rho_l-1)\|_\infty\int(1+\mathrm{tr}Q_l+\det Q_l)$, before any division by $X$); then add (3.1), (3.2) with $w=\rho_l-1$. The last integral is bounded by $\int\mathrm{tr}Q_l=\int(2+X_l)$ and (3.2) with $g=1$. The right side tends to $(1+\mu)\int(w_\delta-(\rho-1))=0$ as $l\to\infty$.

**F3.** *Region of (Q).* $K_l\supset\mu_*B$, so $1+X_l\le\rho_l^2/\mu_*^2$ holds for $K_l$. If the smaller region $X\le\rho^2/\beta(\rho)^2$ of `ERRATA_A4.md`, item 2, is used, this holds for $K$ but for $K_l$ only up to $o(1)$ (uniformly, by the same compactness). Then (Q0)–(Q2) must be used in the form "$\ge t-o(1)$, $\ge-o(1)$, $\ge-o(1)$", which is enough because $\int X_l(1+\mathrm{tr}Q_l+\det Q_l)\le C$.

With F1–F3 the proof of Theorem 9 is complete.

## 4. Section 6

**(6.1).** Correct: the perimeter of the part of the disc of radius $b$ in the strip is $2\pi b-4b(\alpha-\sin\alpha)$. The three values of $\beta$ are right.

**6.2.** The proof is correct. The closed form agrees with the curve (`upper.py`, $10^{-8}$). At the optimal $\lambda$ the extremal does not exist in a small part of the region (for $\mu_*=0.56$: $0.85\le\rho_0\le1.05$ near the largest slopes); a slightly larger $\lambda$ is then admissible, at a cost of at most $0.001$. Theorem U of `PLANAR_UPPER.md` treats all cases; it agrees with my own minimization over $(\lambda,m_+)$ to $3\cdot10^{-15}$.

**F4 (Lemma 4).** Correct. The case distinction for the direction $d$ is not needed and is incomplete as written: for $d=(1,0)$ the second derivative has a sign only if both edges move outwards. $d=(0,1)$ always works, since $\iint\frac{dA}z$ is linear in vertical displacements. (The radial displacement of the errata also works.)

**G1 (gap; the statement is false).** "If the arc must in addition pass above a point $P$, then $P$ is allowed as one more vertex (same proof; the last displacement is along the edge through $P$)." If $P$ lies on the edge from $V$ to the *next* vertex $V_+$, the functional is not convex along the line $V_+P$.
*Example* (`lemma4_counterexample.py`, no grid): $\rho_0=1.0142$, $\rho_e=0.6968$, slope bound $\tan77.7^\circ$, tilt $-0.3$, $R=1.2017$, $\lambda=1.377$, $P=(0.1233,1.0411)$. The chain $A_0,V,E$ with $V=(0.052421,1.169770)$, inside $\mathcal R$ and with $P\in VE$, has the value $2.500036$; the best chain with vertices on $\partial\mathcal R\cup\{P\}$ has $2.497238$. (This slope bound is larger than those of 6.3. Within the parameters of 6.3 I found no violation in about $3000$ critical chains; the closest one was $0.0016$ below.)

> **Lemma 4′ (repair by the auditor).** Let $\mathcal R$ be the intersection of the quadrant, a disc with centre $0$ and the half planes of the support lines at $A_0$ and $E$. Among the convex polygonal arcs from $A_0$ to $E$ in $\mathcal R$ with at most $k$ vertices that pass above or through $P$, let $\Gamma$ maximize $\Phi=\lambda\cdot\mathrm{length}-\int(\rho-\rho_0)\frac{dr}{\sin r}$. Then every vertex of $\Gamma$ is on $\partial\mathcal R\cup\{P\}$, with at most one exception: the first vertex $V_1$, if $P$ is an inner point of $V_1V_2$, $V_2\in\partial\mathcal R\cup\{E\}$, and, with the slope angle $a$ of $A_0V_1$ and the normal angle $b$ of $V_1V_2$,
> $$\lambda\cos a\,\tan\tfrac{a+b}2=1,\qquad\tan a\,\sin(a+b)\ge1 .\tag{E}$$
> In particular the slope of $A_0V_1$ is at least $1$; there is no exception if the slope bound is at most $1$.

*Proof.* Let $V\in\Gamma$ be a vertex not on $\partial\mathcal R\cup\{P\}$ with neighbours $V_\mp$, normal angles $m_1<m_2$ of the edges, $\epsilon=m_2-m_1$.
(1) If $P$ is not an inner point of an adjacent edge, small vertical displacements of $V$ are admissible; the integral is linear and the length strictly convex in them, so $\Phi$ has no maximum.
(2) $P$ inside $V_-V$. Move $V$ along this line. If $\cos m_1\ge0$, $\Phi$ is strictly convex. If $\cos m_1<0$, both edges go back towards the axis, and at a critical point $\Phi''=\sin\epsilon\,[(1+\cos\epsilon)J_1-\frac{|\cos m_1|}{|\cos m_2|}(z_V-z_+)J_2]>0$, where $J_1=\int_0^1\frac{\tau d\tau}{z}$, $J_2=\int_0^1\frac{\tau^2d\tau}{z^2}$ along the edge from $V_+$ to $V$, because $(z_V-z_+)J_2\le J_1$ and $|\cos m_1|<|\cos m_2|$, $\epsilon<\frac\pi2$. So there is no maximum.
(3) $P$ inside $VV_+$. Move $V$ along this line. The derivative of $\Phi$ is $\lambda(1-\cos\epsilon)-|V_-V|\sin\epsilon\,I_1$, and at a critical point $\Phi''=\sin\epsilon\,[(1+\cos\epsilon)I_1-\frac{\cos m_2}{\cos m_1}(z_V-z_-)I_2]$ with the same integrals $I_1,I_2$ along the edge from $V_-$ to $V$, $(z_V-z_-)I_2\le I_1$. If $m_1\ge0$ this is positive (for $m_2\le\frac\pi2$ because $\cos m_2<\cos m_1$ and $\cos\epsilon\ge0$; for $m_2>\frac\pi2$ trivially). So $m_1<0$. Then $V_-$ is not on the circle (from a point of the circle at the angle $r_-\ge0$ an edge into the disc has a normal angle $>r_-$). If $V_-\ne A_0$, then $V_-$ is on the support line at $A_0$ (by (1), (2) and since only the ends of the edge through $P$ can be exceptional). Move $V_-$ along this line: the integral is concave and $|V_-V|$ strictly convex, so there is no maximum. Hence $V_-=A_0$, $I_1=(z_V-z_-)I_2=1/z_V$, and the first and second order conditions are (E). $V_+$ is on $\partial\mathcal R\cup\{E\}$ by (2). ∎

*Use.* Cells with slope bound $\min(\sqrt{\rho_0^2/\mu_*^2-1},\rho_0/\rho_e)\le1$ need no change. In the other cells the dynamic program must also contain, for every node $V_2$ beyond $P$, the chain $A_0,V_1,V_2$ with $V_1$ from (E).

## 5. Sections 7 and 8

**G2 (error, found independently at 11:01; the author's errata are from 10:54).** `lower_table.txt` is not a lower bound for $\rho_0\ge1.10$. At $\rho_0=M_*$ the only admissible curve is the rhombus with half diagonals $M_*$ and $1$, $a=2M_*\ln\frac1{2M_*}=-2.1439$; the table has $-1.82$. Explicit admissible curves (`counterexample_L.py`, direct quadrature, all constraints checked): $a=-1.892,-1.957,-2.035,-2.107$ at $\rho_0=1.15,1.17,1.19,1.205$, against $-1.823,-1.861,-1.852,-1.832$ in the table. Even with the room $0.04$ the inequality (P) fails for $\rho_0\ge1.15$. So the numerical verification of (Q) in Section 7 has no meaning for these $\rho$. (With the old table I reproduced (Q) with own code: minima $0.0165$, $0.0044$, $0.0072$; so the formulas and the transform $\widehat{\ }$ are implemented correctly.)

**G3.** "For fixed vertices the functional is convex in $\rho_e$ and in $\rho_0$ (so the ends of the cells suffice)" is false if the last edge touches $P$: $\rho_e\mapsto\Phi$ then has a concave kink. Example: an excess of $0.0136$ over both ends for $\rho_e\in[0.6683,0.7183]$ (`kinks.txt`). Repair: lower $|P|$ also by the change of the radius of the last edge over the cell.

**G4.** "Vertices on $\partial\mathcal R$ can be moved to neighbouring nodes at a cost of second order" is false at the corners of $\partial\mathcal R$ and for edges that touch $P$; the cost is of first order (up to $0.009$ for one half with nodes every $1^\circ$, `kinks.txt`). Repair: corners as nodes, or node radii of a polygon that contains $\mathcal R$; for $P$ the reduction of $|P|$ by the node distance, as in `lower_cells.c`.

## 6. The new numbers (`PLANAR_INTERFACE.md`), only as far as they touch this note

The new table with $\mu_*=0.63$ is consistent with my direct search so far. For $\mu_*=0.56$ it is violated ($\rho_0=1.13$: $a=-1.8196<L=-1.7854$), so Lemma M is indispensable. The averaging step of Lemma M is correct: for the planes at the tilt $\arcsin b$, $\int_{|y|}^{y_0}\frac{b\,db}{\sqrt{b^2-y^2}}=\sqrt{y_0^2-y^2}$, and equality holds for $\rho\equiv1$. Its numerical claim is not proved yet.
