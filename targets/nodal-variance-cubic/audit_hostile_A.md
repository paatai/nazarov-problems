Curated by Paata Ivanisvili

# Hostile audit A of `nodal-variance-cubic/constructor_A.md` (N096, N225 Q2, N088)

Audited file: md5 462c9e57a3b615ca1e9f723850774ad1 (223 lines), the same at the end (02:10 PT, 22 December 2026). No `blind_*` file was opened.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| **A**: $\operatorname{Var}N(f_n)\le Cn^3$ | **VALID** |
| **B**: $\operatorname{Var}N(R)\le CR^3$ and $=o(R^3)$ for the random plane wave | **VALID** |
| **C** (reduction to $m_n(L)$), including $a=0$ with $(\log n)^3$ | **VALID** |
| Lemmas 3.1, 3.2, 3.4, 4.1-4.4, 5.1, 7.1-7.3, Corollaries 3.3, 4.5 | **VALID** |
| Section 7, final remark ($o(n^3)$ for $f_n$ if the plane wave has no unbounded nodal component) | plausible, only sketched; **superseded** by Section 3 below |
| Section 1 (comments), Section 8 (literature), Section 10 (sheet text) | **VALID WITH FIXES** F1-F4 (credit and wording; no change in the theorems) |

I found no error in any proof. The file improves $n^{10/3+\gamma}$ by a short argument, so I looked for a hidden gap at each point named in the task; they are discussed one by one in Section 1.

**Addition (mine, needs a second check): the exponent 3 is not the end.** The hypothesis of Theorem C with some $a<1$ is now a theorem, by the companion target `nodal-large-components` (N091, passed hostile audit and blind reconstruction). So
$$\operatorname{Var}N(f_n)\le Cn^{3-c},\qquad\operatorname{Var}N(R)\le CR^{3-c}\qquad\text{with an absolute }c>0,$$
unconditionally. Proof in Section 3. I recommend this as the main statement for the sheets; Theorems A and B remain as the elementary, self-contained versions.

## 1. Line-by-line check of the points named in the task

**The variance inequality, and functionals that jump.** No Poincaré-type inequality is used, so discontinuity is not an issue. The tool is Corollary 3.3: a functional of the modes $|k|\le K$ at $x$ and one of the modes at $y$, both in the chaos of order $q$, have correlation at most $\tau^q$, where $\tau$ is the norm of the cross-covariance matrix. This is standard and is proved correctly (singular value decomposition, Hermite products). The jump enters only in Corollary 4.5, where $\psi_x^L$ is replaced by a functional of finitely many modes. There the truncated field $f_{\le K}$ is again an eigenfunction, so the deterministic bound $0\le\psi\le C$ (Lemma 4.2, Faber-Krahn) holds for it too. This is what makes the bad event harmless without any moment estimate. I checked the exponents in Lemma 4.4: net of spacing $\beta/Q$, $CL^2(Q/\beta)^2\beta^3=CL^2\varepsilon^{1/5}$; the change $CL^{-3}\varepsilon^{3/4}$ of a weight $\chi_Lw^L_\gamma$; the flow also in the direction from $u'$ to $u$.

**Section 3.** I rederived (3.3) from the ladder operators, the initial values $t_{00},t_{10},t_{01},t_{11}$ (from $\kappa''+\frac{\cot\theta}\nu\kappa'+\kappa=0$ and the transversal derivative $-\kappa'/(\nu\sin\theta)$), and both inductions. Numerically, from the definitions: (3.3) and the initial values hold to $10^{-13}$ for $n=40,120$; $\max|t_{kl}|\sqrt D\le0.81$ for $k^2,l^2\le D$; $\lVert(t_{kl})\rVert\le1.64\min(1,KD^{-1/2})$ on the sphere and in the plane; the error in (3.2) is at most $0.32(1+m^2)/D^2$. The case of nearly antipodal points is covered, because $D=\nu\sin\theta$.

**Dependence at a distance.** The covariance $D^{-1/2}$ of the field is not square summable in the plane sense, but the relevant power is the fourth, for $CL$ modes: $\int\min(1,CLD^{-1/2})^4dy\le CL^4(1+\log^+\frac n{L^2})$ (Lemma 3.4). The logarithm does not enter the final bound: with $L=2^{-i}\sqrt n$ it is $O(1+i)$, and $\sum_i2^{-i}(1+i)^{1/2}<\infty$. Correct.

**Why the chaoses 1, 2, 3 vanish.** For $N_L$, not for $\psi_x^L$: $N_L$ is even, homogeneous of degree 0 and rotation invariant, and $\mathcal H_n$ is irreducible. The passage $J_{\ge4}N_L=\int J_{\ge4}\psi_x^Ldx$ is linear. The martingale decomposition $\Delta_i$ commutes with $J_q$. Correct. In the plane there is no irreducibility; it is replaced by $\sum_k\sigma_k=0$ (Lemma 7.2(c)). I checked its proof (density ratio in $L^2$, $(1-s^2)^{-(2m+1)/2}$, choice $s=2^{-m/24}$) and the consequence: the non-oscillating part $(\sum\sigma_k)^2/(2\pi D)$ of the covariance of the second chaos disappears, and the oscillating part $\sin(2D)/D$ integrates to $O(R^2\mathsf T^2)$ because $B_R$ is convex. All error terms in Lemma 7.3 are right, including $K\ge K_0$ and $|k-l|\le2K\le\sqrt{c_0D}$.

**Components that cross the boundary (Theorem B).** $|N_L-\tilde N_L|$ is at most the number of components of size about $L$ within distance $4L$ of $\partial B_R$; their total length is $O(RL)$ in $L^2$, so the number is $O(R)$, and the sum over $L$ is $O(R\log R)$. Correct. Components that leave $B_R$, and unbounded ones, are not counted in $N(R)$ and enter nowhere else.

**The $o(R^3)$ argument.** $p_L$ is the $L^2$ norm of the length, in a unit disc, that belongs to closed curves of size about $L$. $\sum_Lp_L^2\le4\mathbb E\Lambda^2<\infty$, because each curve is in at most two classes. Then $m^\circ_\infty(L)\le CLp_L$, and dominated convergence in $\sum_i2^{-i}(1+i)^{1/2}p_{2^{-i}L_1}$ gives $o(1)$. Correct, and it uses no percolation input.

**The case $a=0$.** $\sum_{L\le\sqrt n}(1+\log\frac n{L^2})^{1/2}\le C(\log n)^{3/2}$, so $\operatorname{Var}\le CA^2n^2(\log n)^3$. Correct. For $L>\sqrt n$ the trivial bound $\|N_L\|_2\le|X|\|\psi_x^L\|_2$ is used; it is good enough.

**Other points.** $m_n^\circ(L)\le m_n(L)$ (radii $3L/\nu\le4L/n$, diameters $\frac L{2\nu}\ge\frac L{4n}$); $N_>\le Cn^{3/2}$ is deterministic; $L_1\le\nu/40$ needs $n\ge1600$, which is allowed; sizes $L\approx1$ are treated with $m^\circ(1)=1$; in Lemma 4.2 the argument that different closed curves have different inner domains is correct on the sphere, too.

**Consistency.** The dominant sizes are $L\approx\sqrt n$, where the bound is the trivial one ($n^{3/2}$ components, fully correlated). So 3 is the exponent of this method if one uses only "nodal length $\Rightarrow$ at most $CL$ components of size $L$ in a disc of radius $3L$".

## 2. Numerical test of the statement (`code_audit_A/`)

Random plane wave with exact covariance. `simulate_plane_wave.py`: radius 160, grid step $0.25$, 500 samples. `simulate_large_scales.py`: radius 400, grid step $0.5$, 400 samples. Here $m(L)$ is the $L^2$ norm of the number of nodal components of size in $(\frac L2,2L)$ contained in a disc of radius $3L$ (the size is the longer side of the bounding box).

```
samples 500  seed 7
R=  10  mean N/R^2=0.00596  Var N/R^2=0.0052  Var N/R^3=0.000523  (discs per sample 180)
R=  20  mean N/R^2=0.00928  Var N/R^2=0.0084  Var N/R^3=0.000422  (discs per sample 32)
R=  40  mean N/R^2=0.01157  Var N/R^2=0.0111  Var N/R^3=0.000276  (discs per sample 4)
R=  80  mean N/R^2=0.01304  Var N/R^2=0.0119  Var N/R^3=0.000149  (discs per sample 2)
R= 160  mean N/R^2=0.01386  Var N/R^2=0.0145  Var N/R^3=0.000091  (discs per sample 1)
m(L): L=8: 5.89  L=16: 7.32  L=32: 15.56  L=48: 19.03
number of components of size in (L/2,L] in the disc of radius 160, mean and variance: L=4: 0.00, 0.00  L=8: 246.32, 359.47  L=16: 58.94, 56.59  L=32: 35.94, 34.15  L=64: 10.93, 10.29  L=128: 2.37, 2.24
```

```
samples 400  seed 3  radius 400.0  step 0.5
R= 200  mean N/R^2=0.01412  Var N/R^2=0.0149  Var N/R^3=0.000075
R= 400  mean N/R^2=0.01447  Var N/R^2=0.0161  Var N/R^3=0.000040
L=  32  m(L)=15.30 (standard error 0.06)  mean 14.84  variance 13.60  (discs per sample 9)
L=  48  m(L)=18.41 (standard error 0.20)  mean 17.98  variance 15.31  (discs per sample 1)
L=  64  m(L)=20.30 (standard error 0.20)  mean 19.89  variance 16.58  (discs per sample 1)
L=  96  m(L)=21.92 (standard error 0.22)  mean 21.50  variance 18.48  (discs per sample 1)
L= 128  m(L)=22.52 (standard error 0.24)  mean 22.05  variance 21.01  (discs per sample 1)
size class (L/2,L] in the disc of radius 400, mean number times L^2 / area: L=8: 0.200  L=16: 0.200  L=32: 0.481  L=64: 0.639  L=128: 0.658  L=256: 0.512
```

- *Variance.* $\operatorname{Var}N(R)/R^3$ falls by a factor of 13 between $R=10$ and $R=400$. $\operatorname{Var}N(R)/R^2$ still grows slowly: between $R=80$ and $R=400$ the effective exponent of the variance is $2.19\pm0.05$, that of the mean is $2.06$ (boundary effect), and the ratio variance/mean goes from $0.91$ to $1.11$. So the data are far below $R^3$ and compatible with $R^{2+o(1)}$; they cannot distinguish $R^2$ from $R^2\log R$. They also agree with the Monte Carlo value $\operatorname{Var}N(f_n)/n^2\approx0.12$-$0.13$ on the sheet of N096: since $f_n(-x)=\pm f_n(x)$, the count on the sphere is about twice the count in a hemisphere, which gives $4\cdot2\pi n^2\cdot\frac v\pi=8vn^2$ with $v=\operatorname{Var}N(R)/R^2$, that is $0.116\,n^2$ for $R=160$ and $0.129\,n^2$ for $R=400$.
- *The quantity of Theorem C.* $m(L)$ grows from $5.9$ at $L=8$ to $18$-$19$ at $L=48$, presumably because the small components are single ovals and the scale-invariant regime starts only at $L\approx50$. For $L=64,96,128$ it is $20.3$, $21.9$, $22.5$ (standard errors about $0.2$), so it levels off. The number of components in a size class, times $L^2$ and per unit area, is $0.48$, $0.64$, $0.66$ for $L=32,64,128$ (the value $0.51$ for $L=256$ is reduced by the boundary of the disc). This supports the hypothesis of Theorem C with $a=0$, but the range is too short to exclude a slow growth. The two grid steps give values at $L=32$ and $L=48$ that differ by $1.5$ and $2.3$ standard errors.

## 3. Addition: a power saving below 3

**Theorem D (auditor; needs a second check).** *There are absolute constants $c>0$ and $C$ such that $\operatorname{Var}N(f_n)\le Cn^{3-c}$ for all $n\ge1$ and $\operatorname{Var}N(R)\le CR^{3-c}$ for all $R\ge1$.*

*Input.* `nodal-large-components/constructor_A.md` (mathematical text with md5 efbfffb5bbfb4a27d8b4d9835ca02b25; since then only errata on credit and wording were appended, md5 now 6fba941d597d2fa3b827698840f44862). An arc of $\{g=0\}$ of span $r$ is an arc with endpoints at distance $r$; $M_r$ is the maximal number of pairwise non-overlapping arcs of span $r$, each with an endpoint $x$ in the closed disc of radius $r$ about $0$ and contained in the closed disc of radius $r$ about $x$.
(I1) Theorem 2 there: $\|M_r\|_2\le C_0r^{1-c_0}$ for $r\ge1$ (plane wave). (I2) Display (10.1) there: the same bound on the sphere, for arcs of $\{f_n=0\}$ of span $r/n$, $1\le r\le n^{\delta_0}$, $\delta_0=\frac1{400}$. We may assume $0<c_0<\frac12$.

*Step 1: subdivision.* Let $r\ge1$. If an arc has endpoints at distance at least $\varrho\ge r$, the first exit points from discs of radius $r$ cut it into at least $\lfloor\varrho/r\rfloor\ge\frac\varrho{2r}$ non-overlapping arcs of span $r$ of the kind counted by $M_r$ (triangle inequality). A closed curve of diameter $>\varrho$ contains such an arc.

*Step 2: the plane.* Let $L\ge2$. Every closed nodal curve in $B(x,3L)$ of diameter $>\frac L2$ contains an arc of span $\frac L2$. Cover $B(x,3L)$ by $C$ discs of radius $\frac L2$ and use (I1): $m_\infty^\circ(L)\le CL^{1-c_0}$. In the same way the number $N_>$ of components in $B_R$ of diameter $>L_1$, where $\sqrt R<2L_1$, satisfies $\|N_>\|_2\le CR\cdot\|M_{\sqrt R/2}\|_2\le CR^{(3-c_0)/2}$ (cover $B_R$ by $CR$ discs of radius $\frac12\sqrt R$; $R\ge4$). Insert this in the proof of Theorem B. Part (ii) is $O(R\log R)$. In part (iii), Lemma 7.3 gives
$$\sum_{L\le L_1}\|\tilde N_L-\mathbb E\tilde N_L\|_2\le CR\sum_{2\le L\le L_1}L^{1-c_0}\Bigl(1+\log\frac R{L^2}\Bigr)^{1/2}+CR(1+\log R)^{1/2}\Bigl(1+\sum_{L\le L_1}L^{1/2-c_0}\Bigr)\le CR^{(3-c_0)/2},$$
since $c_0<\frac12$. Hence $\operatorname{Var}N(R)\le CR^{3-c_0}$.

*Step 3: the sphere.* We show $m_n(L)\le CL^{1-c_1}$ for $1\le L\le\frac n{40}$ with $c_1=c_0\delta_0$. For $L<4$ this is the trivial bound. Let $L\ge4$, $\varrho=\frac L4$, $r=\min(\varrho,n^{\delta_0})$. A component counted in $m_n(L)$ lies in a fixed disc $B'$ of radius $\frac{4L}n$ and has diameter at least $\varrho/n$. By Step 1 it contains at least $\frac\varrho{2r}$ non-overlapping arcs of span $r/n$ with an endpoint in $B'$. Cover $B'$ by $C(L/r)^2$ discs of radius $r/n$. By (I2)
$$\frac\varrho{2r}\,m_n(L)\le C\Bigl(\frac Lr\Bigr)^2C_0r^{1-c_0},\qquad\text{so}\quad m_n(L)\le CL\,r^{-c_0}.$$
If $r=\varrho$, this is $CL^{1-c_0}$. If $r=n^{\delta_0}$, then $r^{-c_0}=n^{-c_1}\le L^{-c_1}$. So the hypothesis of Theorem C holds with $a=1-c_1$ and an absolute $A$, and $\operatorname{Var}N(f_n)\le Cn^{3-c_1}$. $\square$

*Remarks.* (1) The constants $c_0,c_1$ are not explicit. (2) On the sphere (I2) is needed only for $r$ up to some power of $n$; a direct proof of the arc theorem on the sphere for all $r\le\kappa n$ would give the exponent $3-c_0$. (3) Theorem D contains Theorems A and B and makes the final remark of Section 7 unnecessary. (4) At the nodal level this confirms, with a power saving, that the variance is of lower order than at the levels $|\ell|\ge1$.

## 4. Literature check

- **Best earlier bounds.** Nazarov-Sodin 2020, Introduction: $n^\sigma\lesssim\operatorname{Var}\lesssim n^{4-\sigma}$, $\sigma=\frac2{15}$ from the concentration of 2009 (read). Beliaev-McAuley-Muirhead, AIHP 61 (2025), Corollary 2 (arXiv v3): $cR^{(3d+1)/2}$ for monochromatic waves, so $R^{7/2}$, at all levels; they call it the best known bound and expect $R^{d+1}$ "for most levels, with the possibility of anomalous levels with lower-order variance" (read). Priya: $R^{4-1/8}$ at level 0. The bounds $n^{10/3+\gamma}$, $R^{10/3+\gamma}$ are from this collection. All as stated in the file.
- **Lower bound at other levels.** BMM, PMP 3 (2022), Theorem 2.15 and Corollary 2.17: $\operatorname{Var}\ge cR^3$ in rectangles for *level sets* at $|\ell|\ge1$ (for excursion sets at $\ell\in(-\infty,0)\cup(0,0.87)\cup[1,\infty)$), and at every $\ell\ne0$ where the mean density has a non-zero one-sided Dini derivative of the right sign. "For most levels" is an expectation there, not a theorem (F1).
- **What BMM 2022 asks.** Question 2.26: the order of the variance at level 0, and whether it is $R^2$ (quoted correctly). Conjecture 2.22 says that there is a finite, possibly empty set $\mathcal L$ of anomalous levels; Question 2.23(1) asks whether $\mathcal L$ is non-empty. So Conjecture 2.22 does not "imply" that level 0 is anomalous. On the other hand Theorem B *answers Question 2.23(1) positively for level sets of the plane wave* (for discs instead of rectangles, see F2).
- **Vanishing of the second chaos.** arXiv:2512.17076, Theorem A and Corollaries 2.18-2.20: as quoted; Corollary 2.18 has exactly the hypotheses used here.
- **Missing credit.** M. McAuley, S. Muirhead, arXiv:2501.14707 (2025, version 2 of October 2026; read): chaos expansion of the number of sign and level-set clusters of the Gaussian free field on $\mathbb Z^d$, $d\ge3$. At generic levels the first-order term dominates; at level $0$ it vanishes by symmetry ($\mu'(0)=0$), so the count of sign clusters has suppressed fluctuations ("Berry cancellation"). By their own words this is, to their knowledge, the first use of chaos expansions for a non-local functional of a strongly correlated Gaussian field. The method (percolation input away from the critical levels) is different, and for the plane wave it is the second-order term that has to vanish. But the idea "expand the component count in chaoses; the leading term cancels at the symmetric level" has to be credited (F3).
- **2024-2026.** McAuley arXiv:2601.04002, Gass arXiv:2501.07356, Stecconi-Todino arXiv:2607.09946 (nodal volume), and web and arXiv searches of 22 December 2026: no upper bound better than $R^{7/2}$, resp. $n^{4-2/15}$, for these counts.

**Novelty verdict.** Theorems A, B, C (and D) are new as far as I can tell.

## 5. Required fixes (all minor)

- **F1.** Section 1, comment (i): replace "is known to be at least $cR^3$ for most levels" by "is known to be at least $cR^3$ for $|\ell|\ge1$, in rectangles (Beliaev-McAuley-Muirhead 2022, Corollary 2.17), and is expected to be of this order for most levels".
- **F2.** Section 8: replace "and Conjecture 2.22 implies that it is of lower order than $R^3$ there; Theorem B proves this" by "and Question 2.23(1) asks whether there are levels at which the variance is of lower order than $R^3$. Theorem B shows that $0$ is such a level for the level-set count". Add that BMM count components in rectangles $D_R$; the proof of Theorem B works for the dilates of a convex domain with the same boundary estimate, since only convexity (Lemma 7.3) and $|\partial D_R|=O(R)$ are used.
- **F3.** Section 8 and the sheet text: add the credit to McAuley-Muirhead, arXiv:2501.14707.
- **F4.** Section 8, "Sharpness of the method": the claims about levels $\ell\ne0$ are not proved in the file; keep them only with a reference to the target `level-count-clt` (which I have not audited), or delete them. Section 7, final remark: delete it or replace it by Theorem D.

## 6. Accepted wording for the sheets

*N096 (and N088 with the obvious changes):*

> **Theorem.** There are absolute constants $c>0$ and $C$ such that the number $N(f_n)$ of nodal components (equivalently, nodal domains) of the random spherical harmonic of degree $n$ satisfies $\operatorname{Var}N(f_n)\le Cn^{3-c}$; so goal (a) holds with some $\sigma>1$. (The bound $Cn^3$ has a short self-contained proof; the gain $n^{-c}$ uses the theorem on large nodal components of problem N091. The constant $c$ is not explicit.)
> **Reduction.** For $1\le L\le n/40$ let $m_n(L)$ be the $L^2$ norm of the number of nodal components of $f_n$ contained in a fixed disc of radius $4L/n$ with diameter between $\frac L{4n}$ and $\frac{4L}n$. If $m_n(L)\le AL^a$ for all these $L$, then $\operatorname{Var}N(f_n)\le C_aA^2n^{2+a}$ for $0<a\le1$, and $\operatorname{Var}N(f_n)\le CA^2n^2(\log n)^3$ for $a=0$ and $n\ge2$. In critical percolation the corresponding quantity is bounded.

*N225, Question 2:*

> For the random plane wave at the nodal level $\operatorname{Var}N(R)\le CR^{3-c}$ with an absolute $c>0$. In particular the variance is of lower order than at the levels $|\ell|\ge1$, where it is at least $cR^3$ (Beliaev-McAuley-Muirhead, for rectangles). The order at the nodal level (conjecturally $R^{2+o(1)}$) remains open.

Until Theorem D has had its second check, use "$Cn^3$" and "$o(R^3)$" in these texts.

*Mechanism:* the paragraph in Section 10 of the file is accurate; add the credits of F3.
