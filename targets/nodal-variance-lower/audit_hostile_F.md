Curated by Paata Ivanisvili

# Hostile audit of `constructor_A6.md` (Theorem H, Corollary H1) and of `constructor_A7.md` (Theorem I)

Audit 22 December 2026, 02:02–02:50 PT (final version). Audited versions: `constructor_A6.md`, md5 `2cd8557c177cca934d4543257a30d527` (ready file 01:57 PT); `constructor_A7.md`, md5 `c0f4d687f03090871bb2ba1853310fc5` (ready file 02:08 PT). `constructor_A7.md` uses Lemmas 4.1, 5.1, 6.1, 6.2 of `constructor_A5.md` (md5 `e6388307ba8e09618153bb1ac33b9f7d`); I checked these four lemmas, not the rest of that file. (Since then errata were appended to `constructor_A5.md`; the lemmas are unchanged.) No `blind_*` file was read. Code: `code_audit_F/` (numerics only; no verdict depends on it). While I was working, parts D and E were recorded and the sheets N225 and N096 were changed (02:36–02:41 PT); Sections 1 and 6 refer to the sheets with md5 `eaa330d1fbefdfaf9ca75af19d995e14` (N225) and `3dbb88b5e83c774d5ddda1e79b0328bc` (N096).

## 0. Verdicts

| Claim | Verdict |
|---|---|
| A6, Lemma 3.1 (splitting; one and two points; support of the conditional law) | VALID |
| A6, Lemma 4.1 (the count along a path; balls and cubes) | VALID |
| A6, Lemmas 5.1, 5.2 (Chapman–Robbins; the operator $G$) | VALID |
| A6, Lemma 6.1 (number of marked points) | VALID |
| **Theorem H** (variance $\ge cR^d$ at every level, for every field with $C^3$ paths and a non-singular spectral measure) | **VALID** |
| **Corollary H1** ($\sigma^2>0$ in Theorem 3 of Beliaev–McAuley–Muirhead 2025; answer to their Question 1) | **VALID** |
| A6, Sections 2, 10, 11, 13 (idea, match with the sheets, credit, sheet text) | VALID WITH FIXES (F1–F4, wording and credit only) |
| A5, Lemmas 4.1, 5.1, 6.1, 6.2, as far as they are used in A7 | VALID |
| A7, Lemmas 2.1, 3.1, 3.2 | VALID |
| **Theorem I** (regular ensembles on the sphere, $\operatorname{Var}N(f_L)\ge cL^2/(1+Q_L)$; also with antipodal symmetry) | **VALID** |
| A7, Sections 7, 9 (credit, sheet text) | VALID WITH FIXES (F3–F5, wording and credit only) |
| Novelty of Theorem H, Corollary H1, Theorem I | new as far as I can tell (Section 5) |

I found no error in the proofs. The constants can be fixed in the stated orders.

## 1. Required fixes (all minor; no proof is affected)

**F1 (A6, Section 10; ready file: "Contains the lower bounds (3), (4), (8) of the sheet N225 and Theorem F of `constructor_A4.md`").** This is true for (4) and for Theorem F (item (15) of the sheet; $\int|\xi|^{10}\rho<\infty$ gives $C^4$ paths), but not literally for (3) and (8). There $q\in C^3$ with bounds for the derivatives of order $\le3$; this guarantees $C^2$ paths of $q*W$, but not $C^3$ paths. Example: let $\partial_1^3q$ be continuous with compact support and with an $L^2$ modulus of continuity $\ge c(\log\frac1s)^{-1/2}$ in the direction $e_1$ (blocks of Rudin–Shapiro polynomials with frequencies about $2^{2^j}$ and weights $2^{-j/2}$). Then $\partial_1^3(q*W)$ is almost surely unbounded, by Fernique's theorem for stationary processes. Two possible repairs: write "contains (3), (4), (8) for all kernels for which $q*W$ has $C^3$ paths, in particular (4)"; or use the extension of Theorem H to $C^2$ paths in Section 7 below (mine), which contains (3), (4) and (8) completely.

**F2 (A6, Sections 10 and 13: "for all these fields Q2 is answered", "answers … for these fields, Question 2").** Question 2 is about balls $B(R)$; Theorem 3 of Beliaev–McAuley–Muirhead is about boxes. Their 2024 paper remarks that the choice of the domain "could be modified with minimal change", but I know of no written version for balls. So: "in cubes the variance is $\sigma^2R^d+o(R^d)$ with $\sigma^2>0$; in balls Theorem H gives the lower bound $cR^d$".

**F3 (credit; A6 Section 11, A7 Section 7).** "The use of the Chapman–Robbins inequality: Beliaev–McAuley–Muirhead" is not accurate (the same point is item 1 of the errata of `constructor_A5.md`). Their 2022 paper (Section 2.3, Lemma 2.27, Corollary 2.29) uses a lemma of Chatterjee (Ann. Probab. 47 (2019), 2140–2171): the laws of the count under two laws of the field are close in total variation, but the means differ. The second law is a shift of the level along an almost constant Cameron–Martin function, or, for the random plane wave, a *change of the amplitude* of the field, that is, a change of all variances by the same factor. So the strategy is theirs, and even the change of variances has a predecessor there. New is the choice of the second law (variances changed only at marked points, with signs, conditionally on the rest of the field). In A6 also Hirsch–Lachièze-Rey (Ann. Appl. Probab. 36 (2026), arXiv:2411.11429, Theorem 5) should be cited: positivity for $F=q*W$ with very fast decay and $\int q\ne0$, at levels with a percolation assumption.

**F4 (wrong reason; A6 Sections 2 and 13).** "As the covariance of $g$ is square integrable, the new law is at bounded $\chi^2$-distance from the old one." The distance is bounded for arbitrary correlations, because $\|G\|_{HS}^2\le3n_I$ (Lemma 5.2(a); the projection $P$ does this) and $n_I\le K_0\delta R^d$ on $\mathcal A$. The square integrability is needed for the effect: for the size of the error terms $E_p$ near the marked points and for the bound of the number of all other events. Also, the *standard deviations* of the values $g(p)$ change by the relative amount $\pm\tau$ to first order, the *variances* by $\pm2\tau$.

**F5 (consistency of the sheets).** *N096:* when Theorem I is recorded, these sentences have to be changed: "(General regular ensembles are not treated, …)" in Theorem 1; "Also open is goal (b) for general regular ensembles" in "What remains open"; the headline and the first lines of "Our progress". The phrase "for spherical harmonics … one obtains the bound $cn$ again" is right (Theorem 1 of the sheet). *N225:* the headline should start the part on fields with a spectral density with Theorem H, which contains the statements on $q*W$ with $\beta>d$ (for $C^3$ paths) and on planar fields with a regular density; the remark after (15), "It is restricted to the plane, and it does not cover spectral densities with a jump", should point to the new item.

*Cosmetic, no action needed.*
- A6, Section 4: finiteness of the boundary events uses that there are none on the faces of dimension $\le d-2$ (true by Bulinskaya's lemma: $d-1$ parameters, $d$ conditions). In the paragraph "Without interior events" one should add that a component counted at times $t_n\to t_*$ belongs to such a family $\gamma_t$: a limit point lies on a component that cannot leave $\overline{D_R}$, because this would persist.
- A6, Section 4: if several events happen at the same time, $j(\mathsf e)$ depends on the order in which they are treated; the rule for maxima does not.
- A6, Section 3: the constants depend on $\ell$; they are positive for every $\ell$, but tend to $0$ as $|\ell|\to\infty$.
- A7: $C_6$ depends on $r_1$ through Lemma 2.1(b); $r_1$ is chosen before, so this is harmless. The same holds for $C_6$ in A6 (Lemma 3.1(b) with $r=r_1$).

## 2. Theorem H and Corollary H1, by attack point

**2.1 The absolutely continuous part is tiny, far from $0$, or lives on a set without interior.** The proof makes no local surgery with an "almost independent" field, and this is why the case is harmless. In law $F-\ell=\Phi+\delta g$ exactly, with $\Phi$ and $g$ independent; only a piece $\min(\rho,M)\mathbf 1_{\{|\xi|\le M\}}$ of the density is used. $g$ has a covariance $k$ with $\partial^\gamma k\in L^2$, because $\xi^\gamma\rho_1$ is bounded with compact support; no pointwise decay is needed. The set $\{\rho_1>0\}$ enters in two places, both times only through its positive measure and analyticity: (a) $\det\operatorname{Cov}(g(x),\nabla g(x),g(y),\nabla g(y))>0$ for $x\ne y$, since $\lambda_0+i\lambda\cdot\xi+(\lambda_0'+i\lambda'\cdot\xi)e^{i\xi\cdot(y-x)}$ would vanish on a set of positive measure, hence identically; it tends to $(\det\Lambda)^2$ at infinity by the Riemann–Lebesgue lemma. (b) The Cameron–Martin space contains $\int h\rho_1e^{i\xi\cdot y}d\xi$ and is dense in $C^3(\{|y|\le1\})$: an annihilating functional is a compactly supported distribution, its Fourier transform is real-analytic and vanishes on a set of positive measure. So a local maximum of standard shape with any value has a positive density, however small the piece is. $F_2$ has a $C^3$ version, since $F_2+\sqrt{\kappa_1}\,g'$ has the law of $F$ and $g'$ is smooth. All one-point and two-point bounds come from the piece $\sqrt{\kappa_1-\delta^2}\,g'$ of $\Phi$ and are uniform for $\delta\le\frac12\sqrt{\kappa_1}$. The passage $\delta\to0$, $s\to0$ in Lemma 3.1(d) is a correct use of the portmanteau theorem in $\{v:v(0)=0,\nabla v(0)=0\}$, also with the mean $-\ell$.

**2.2 No ergodicity, atoms.** Only first and second moments of numbers of critical points are used (Kac–Rice with one and two points), and these need only the independent piece $g'$. No law of large numbers is used: the event $\mathcal A=\{n_I\le K_0\delta R^d\}$ and $\mathbb E[n_I\mathbf 1_{\mathcal A}]\ge c_4\delta R^d$ are enough. A random constant or finitely many plane waves in $F_2$ do no harm.

**2.3 Every level; rare components.** $\ell$ enters only through the mean $-\ell$ of $\Phi$. The density of $(\Phi,\nabla\Phi)(x)$ at $(s,0)$, $|s|\le\delta_0$, and the conditional probability in Lemma 3.1(d) are positive for each fixed $\ell$ and bounded from below for $\delta\le\delta_0$. So $c$ depends on $\ell$, as it must. For LS and ES the same events (local maxima with value near $\ell$) are used, with the same sign: one component more after the value has become positive. The choice $d_p=\operatorname{sgn}\theta_p$ is right in both cases: for $\theta_p>0$ a larger variance of $g(p)$, for $\theta_p<0$ a smaller one makes $\{g(p)>\theta_p\}$ more likely.

**2.4 Balls and cubes; components at the boundary.** A component stops or starts to be counted without an interior event only if it touches $\partial D_R$ from inside. Its tangent plane at the point of contact lies in the tangent cone of $\overline{D_R}$, which contains no hyperplane at points of faces of dimension $\le d-2$. So edges and corners give no events; I tested this numerically in dimension $3$ (Section 4). For ES a component $\{u\ge0\}$ that touches $\partial D_R$ has $u=0$ there, so the argument applies. Different components have different points of contact. Components that cross $\partial D_R$ are never counted. The mean number of boundary events is $\le C\delta^{1/2}R^{d/2-1}$; I redid the powers: density $\delta^{-d}$, Jacobian $\delta\tau$, Gaussian factor $\delta^d$, area $R^{d-1}$. At a saddle the count changes by at most $1$ in every dimension, for LS and ES; the case $d=2$, LS, where two arcs are replaced by two arcs, is treated separately and correctly.

**2.5 Measurability and finiteness.** $N$ is locally constant on the open set of $C^3$ functions for which $0$ is a regular value and $\{u=0\}$ is transversal to $\partial D_R$ (to all faces); it has full measure. The count is finite there. $N(U_1)$ is well defined almost surely, because the law of $(1+\tau G)g$ is absolutely continuous with respect to that of $g$. If $\operatorname{Var}N=\infty$, there is nothing to prove; otherwise $\mathbb E[N(U_0)^2|\Phi]<\infty$ almost surely and Lemma 5.1 applies given $\Phi$. $I$, $d_p$, $G$, $\mathcal A$ depend on $\Phi$ only.

**2.6 Genericity and Kac–Rice.** Given $\Phi$, $Y=(U_t,\nabla U_t)$ has $C^2$ paths and bounded densities (for fixed $\delta$), so Azaïs–Wschebor, Proposition 6.5, applies. The Kac–Rice formula with signs follows from Theorem 6.4 there by approximation, since the mean number of events is finite. The degenerate case $I=\emptyset$, $G=0$ is harmless ($U_t=U_0$, no events).

**2.7 The two laws.** $\|G\|_{op}\le\sqrt3$, $\|G\|_{HS}^2\le3n_I$; $S=\tau(G+G^*)+\tau^2GG^*$ has $\|S\|_{op}\le0.27$ and $\|S\|_{HS}\le\frac{17}8\tau\|G\|_{HS}$; $(1-\sigma^2)^{-1/2}\le e^{\sigma^2}$ for $\sigma^2\le\frac34$. So $\chi^2\le e^{15K_0}$ on $\mathcal A$. The algebra of Lemma 5.2(c) is right: $w_p=P\mathsf D(\Gamma_P^{-1}-1)\mathbf e_p-(1-P)\mathsf D\mathbf e_p$, the cross terms vanish because $\Gamma$ commutes with $P$, $\operatorname{tr}(1-P)\le4\mathcal E$, and the sums are $\le12\mathcal E$ and $\le6\mathcal E$. $k^*\in L^2$ by Sobolev's inequality.

**2.8 The gain near a marked point (the critical step, because $\delta$ is a constant).** An error $C\delta$ per marked point without the factor $\tau$ would destroy the proof. There is none. By the Kac–Rice formula with signs the whole contribution of $V_p$ carries the factor $\partial_tU_t=\delta\tau\,Gg$; $(Gg)(x)=d_pg(p)k(x-p)+E_p(x)$, and under the condition $Y(t,x)=0$ one has $g(p)=\theta_p+\zeta$ with $\mathbb E\zeta^2\le C(\delta+\tau)^2(1+|w|)^4$, $x=p+\delta w$. So the main term is $\ge\tau\,(c-C\delta-C\tau)$, with $c$ independent of $\delta$. Events in $V_p$ with a Hessian that is not negative definite are at most $C\tau e^{-c/\delta^2}$ on average. Here $r_1$ is chosen before $\delta_0$, because the conditional mean of $\delta\nabla^2g_t(x)$ is $O(\delta+r_1)$.

**2.9 All other events.** $\mathcal I_1\le C\delta R^d$, $\mathcal I_2\le C\delta^{-d}\cdot\delta\cdot\delta^{d+1}R^d\|k\|_2^2$, so $\mathbb E\mathcal N_1\le C\tau(\mathcal I_1\mathcal I_2)^{1/2}=C\delta R^{d/2}$. For $\mathcal I_2$ one needs $|x-q|\ge r_1$ for $x\in D^*$ and *all* $q\in I$; this holds by the definition of $D^*$. The sum over $p$ of $\sup_{V_p}b_p$ gives the same order. So gain $c_4c_5\sqrt\delta R^{d/2}$ against losses $C_6\delta R^{d/2}+C_6\sqrt\delta R^{d/2-1}$; $c_4,c_5,C_6,K_0$ do not depend on $\delta\le\delta_0$. Correct.

**2.10 Corollary H1 and Question 1.** I compared with arXiv:2303.07823v2. Their Assumption 1: (1) $f$ is $C^3$; (2) $\max_{|\alpha|\le2}\partial^\alpha K(x)\to0$; (3) the support of $\mu$ contains an open set or a sphere $aS^{d-1}$. Theorem 3: under Assumption 1 and $K\in L^1$ ("short-range correlated"; no supremum over unit balls), for $\star\in\{\mathrm{ES},\mathrm{LS}\}$ and $\ell\in\mathbb R$, $\operatorname{Var}N_\star(R)=\sigma^2R^d+o(R^d)$, where $N_\star(R)$ counts the components that intersect $\Lambda_R=[-\frac R2,\frac R2]^d$ but not its boundary. This is the count of A6 for $D=(-\frac12,\frac12)^d$. Question 1: "Is the constant $\sigma^2\ge0$ in Theorem 3 strictly positive in general?" If $K\in L^1$, the spectral density is continuous and not $0$; so Theorem H applies to *every* field in Theorem 3, at every level and for both counts. The answer is complete and affirmative. Conversely, for $K\in L^1$ and $C^3$ paths, conditions (2) and (3) hold automatically, as A6 says. The quotation "At present we only know how to verify $\sigma^2>0$ for a restricted class of fields …" is correct.

**2.11 Remark 3 of Section 8 (a condition on $\mu$ is necessary).** Correct: for $d=2$ and $\mu$ on four points, $\{F=0\}$ is $\{r_1\cos a+r_2\cos b=0\}$ with $r_1\ne r_2$ almost surely in linear coordinates $a,b$; each component is an unbounded graph. (If $\xi_1,\xi_2$ are parallel, $F$ depends on one variable only.)

## 3. Theorem I, by attack point

**3.1 The four lemmas of A5 do not use $\Delta u=-u$.** Correct. Lemma 4.1 is about one explicit function on $\mathbb R^2$ and its $C^3$ neighbourhood; I checked the interpolation argument (different rates $|z|\sin(\zeta_0-\arg z)$ after continuation to $\zeta_0+it$; the affine term has rate $0$ and is $O(e^t)$), the positions and values of the critical points of $\mathsf u=w_0+\eta w$, and the loop around the square $\{|y_1-\pi|+|y_2|<\pi\}$. Lemma 5.1 is about paths of $C^3$ functions; the rule for a saddle with a loop does not depend on other events at the same time, because the loop does not meet them. Lemmas 6.1, 6.2 are Hilbert space statements for a kernel with $K(x,x)=1$.

**3.2 Uniformity over the local limits.** The constants $a$, $b$ depend only on the ensemble: the mean of $k_\infty$ over a disc of radius $T$ is $\int\frac{2J_1(tT)}{tT}dm(t)\ge0.88\,m([0,\frac1T])-0.14$, and it tends to $0$ at a rate given by $C_0$ and $\gamma$ ($2J_1(1)=0.8801$, minimum of $2J_1(s)/s$ is $-0.1323$). In particular $m(\{0\})=0$. All constants in Lemma 2.1 are obtained by contradiction along sequences $L_j\to\infty$; this gives uniform constants for $L\ge L_0$. The limit field may be the random plane wave, or have several or infinitely many frequencies; one point $\varrho\in[a,b]$ of the support of $m$ is enough, and thin annuli around $|\xi|=\varrho$ give Cameron–Martin functions that converge to all sums of plane waves of frequency $\varrho$. So $\mathsf u_\varrho$ is in the support of $F_\infty$ and, because $\mathsf u_\varrho(0)=0$, $\nabla\mathsf u_\varrho(0)=0$, also in the support of the conditional law. The two-point bounds hold for $\bar d\ge r$: bounded distances by linear independence on circles, large distances by decay and interpolation with the uniform $C^{3+\nu,3+\nu}$ bounds.

**3.3 The marked saddles.** Different points of $I$ have $\bar d\ge9/b$, in case (B) also from the antipodes of each other. $\mathbb Ek\asymp\delta L^2$, $\mathbb E\mathcal E\le C\delta^2L^2Q_L$: correct. $\delta L^2\to\infty$ in all cases.

**3.4 The sign and the errors.** At a good event $j=\beta_p\operatorname{sgn}\partial_tU_t(x)$, $\beta_p=-\varsigma_p$, and $\beta_p(Gf_2)(x)=\operatorname{sgn}(\theta_p)f_2(p)K_L(p,x)+\beta_pE_p(x)$; so the main term is $|\theta_p|$ times a positive factor for all four combinations of signs. All errors carry the factor $\tau$; this is needed, because $\delta$ is a constant for $\gamma>1$. The Borell–TIS bound for events that are not good is correct: the conditional mean of $\delta g_t$ is $O(\delta+r_1)$ in $C^3$, and the centred part has bounded mean norm, since the third derivatives satisfy a uniform Hölder condition in $L^2(\mathbb P)$.

**3.5 Integration in $p$ first (Step 4).** Correct: the point of evaluation $x$ is averaged with the density $\delta^{-2}e^{-cd(x,p)^2/\delta^2}$, and $\int\delta^{-2}e^{-cd(x,p)^2/\delta^2}dp\le C$. This avoids a supremum of $K_L(q,\cdot)$ over $V_p$, which is not controlled by $Q_L$ directly.

**3.6 Powers, and the choice of $\delta$.** Gain $c_4c_5(\delta L^2)^{1/2}$; losses $C\delta(L^2Q_L)^{1/2}\le C\sqrt{c_1}(\delta L^2)^{1/2}$, because $\delta(1+Q_L)=c_1$. $c_4,c_5,C_6,K_0$ do not depend on $c_1$. $Q_L\le C\int_0^{\pi L}(1+r)^{-2\gamma}r\,dr$ gives $L^{2\gamma}$, $L^2/\log L$, $L^2$ in the three cases.

**3.7 Antipodal symmetry.** $f_1$, $f_2$, $Gf_2$ and $U_t$ have the same parity $\sigma_L$. The events come in pairs $\pm x$ with the same $j$, since $\varsigma_{-p}=\sigma_L\varsigma_p$ and $\partial_tU_t(-x)=\sigma_L\partial_tU_t(x)$. Correct. Spherical harmonics satisfy the hypotheses with $\gamma=\frac12$: $|P_n(\cos\theta)|\le(\frac2{\pi n\sin\theta})^{1/2}$, and $P_n(\cos\frac dL)$ is smooth uniformly in $n$. So Theorem I contains Theorem G of A5 (Theorem 1 of the sheet N096).

**3.8 Definition of a regular ensemble.** I compared with Nazarov–Sodin 2020, Section 2: $K_L\in C^{3+\nu,3+\nu}(\mathbb S^2(L))$ with estimates uniform in $L$, and $K_L(x,y)\lesssim(1+d_L(x,y))^{-\gamma}$, equivalently $|k_L(d)|\lesssim(1+d)^{-\gamma}$. Case (A) is exactly this. Their theorem: $\operatorname{Var}[N(f_L)]\ge L^\sigma$ for $L\ge L_0$ with some $\sigma>0$.

## 4. Numerical tests (`code_audit_F/`)

| File | Test | Result |
|---|---|---|
| `lemma5.py` | Lemmas 5.1, 5.2 of A6 (= 6.1, 6.2 of A5, 3.2 of A7): 300 random point sets in $d=2,3$, spectral densities near $0$ and far from $0$; in 250 sets $\Gamma$ has eigenvalues outside $[\frac12,\frac32]$ | all inequalities hold; largest ratio (left side)/(right side): $\|G\|_{op}/\sqrt3$: $0.97$; $\|G\|_{HS}^2/3n$: $0.46$; $b^2/6\sum k^2$: $0.76$; $b_p^2$: $0.56$; $\sum\langle\Gamma w_p,w_p\rangle/18\mathcal E$: $0.26$; trace: $0.49$; second moment of the density against $e^{5\tau^2\|G\|_{HS}^2}$: $\le1$ |
| `path_events.py` | Lemma 4.1 of A6 on random paths; all events found by Newton's method, counts recomputed between all consecutive events; also tangencies to edges and passages through corners | 7 squares, 7 discs, 5 cubes: 285 single events (126 interior, 108 boundary, 30 edges, 21 corners) and 63 events in close clusters: no violation. All passages through edges and corners leave both counts unchanged; at maxima the sign is as claimed |
| `pattern.py` | Lemma 4.1 of A5: explicit pattern, critical points in $\{|y|\le9\}$, loop, random $C^3$ perturbations | 25 critical points; $|\mathsf u|\ge0.0074$ at all of them except $0$. 17 functions $v$ with $\|v-\mathsf u\|_{C^3}\le\frac14c_3$: always exactly one critical point with $|v|\le c_3$, a saddle; always exactly one closed component more if its value is negative than if it is positive |
| `var_scaling.py` | $d=2$: $\operatorname{Var}N(R)/R^2$ for an annulus spectrum ($\int K=0$) and for a mixture with atoms (not ergodic), levels $0$ and $1.5$, squares of side $12.8$ to $102.4$, 200 samples | annulus: LS, $\ell=0$: $0.0014,0.0026,0.0035,0.0040$; $\ell=1.5$: $0.0069,0.0082,0.0092,0.0101$. Mixture: grows like $R^2$ ($0.0003\to0.023$ and $0.008\to0.50$), as expected for a non-ergodic field. Consistent with Theorem H |

## 5. Comparison with the literature, novelty

*What was known about positivity for these counts.*
- Beliaev–McAuley–Muirhead, Probab. Math. Phys. 3 (2022), arXiv:1908.10708: $d=2$, $\int K\ne0$, levels with a non-zero derivative of the mean density.
- Beliaev–McAuley–Muirhead, Ann. Probab. 52 (2024), arXiv:2205.09085, Theorem 1.3: $F=q*W$, decay exponent $\beta>9d$, $\int q>0$, all levels.
- Hirsch–Lachièze-Rey, Ann. Appl. Probab. 36 (2026), arXiv:2411.11429, Theorem 5: topological functionals, $\int q\ne0$, very fast decay, levels with a percolation assumption.
- Beliaev–McAuley–Muirhead, Ann. Inst. Henri Poincaré 61 (2025), arXiv:2303.07823: existence of $\sigma^2$, positivity asked (Question 1); they expect it "to be true in general".
- McAuley, arXiv:2601.04002v2 (February 2026): existence of $\sigma^2$ and a central limit theorem for bounded topological functionals if $\sup_{|y-x|\le1}|K(y)|$ is integrable; for positivity he refers to the three papers above. So the question was open in February 2026.
- Items (3), (4), (8) and (15) of the sheet N225 (this project).
- Gass, arXiv:2501.07356 (2025): positivity of the limiting variance for *local* functionals; nothing on component counts.

*Regular ensembles on the sphere.* Only Nazarov–Sodin 2020 ($L^\sigma$, $\sigma$ not quantified).

*Searches (22 December 2026).* All works that cite arXiv:2303.07823 (3), 2205.09085 (12), 1908.10708 (17), 2006.07730 (14), with a look into the relevant ones; arXiv listings of Beliaev, McAuley, Muirhead, Hirsch, Lachièze-Rey, Gass, Stecconi up to December 2026 (in particular 2606.15630, 2606.07842, 2606.06489, 2607.09946, 2610.37240, 2512.17076: volumes, critical points, unbounded component, no lower bounds for component counts); arXiv and web searches for "limiting variance", "positivity", "component count", "nodal components", "regular Gaussian ensemble". No earlier proof of Theorem H, Corollary H1 or Theorem I, and no announcement, was found.

*Novelty verdict.* Theorem H and Corollary H1 are new as far as I can tell, and Question 1 of Beliaev–McAuley–Muirhead is answered affirmatively. Theorem I is new as far as I can tell; it gives the first explicit exponents for general regular ensembles. The main new ideas are to resample only a piece of the field with a square integrable covariance, and the second law with changed variances at marked points together with a signed Kac–Rice count. The overall strategy (two laws at bounded distance under which the mean count differs) is from the 2022 paper; see F3.

## 6. Accepted wording

*Sheet N225*, items (16), (17), to be placed before "What remains" (test-compiled in a temporary copy of the current sheet: no overfull boxes, no undefined references):

```latex
\begin{quote}
\textbf{Partial result (Q2, every field with a non-singular spectral measure, in every dimension): volume-order lower bound at every level,
and positivity of the limiting variance.}

Let $d\ge2$, and let $F$ be a stationary centred Gaussian field on $\R^d$ with $C^3$ paths whose spectral measure is not singular with
respect to Lebesgue measure. For $\ell\in\R$ let $N_{\mathrm{LS}}(R)$ and $N_{\mathrm{ES}}(R)$ be the numbers of connected components of
$\{F=\ell\}$ and of $\{F\ge\ell\}$ that are contained in the open cube $(-R,R)^d$, or in the open ball $B(R)$.
\begin{itemize}
\item[(16)] \emph{Lower bound.} For every $\ell\in\R$, for $\star\in\{\mathrm{LS},\mathrm{ES}\}$ and for both kinds of domains there are
$c>0$ and $R_0<\infty$ such that $\operatorname{Var}N_\star(R)\ge cR^d$ for all $R\ge R_0$. No decay of the covariance is assumed. The
spectral measure may also have atoms and a singular part, and there is no condition on it near the origin.
\item[(17)] \emph{Positivity of the limiting variance.} If in addition the covariance is integrable, then for the cube
$\operatorname{Var}N_\star(R)=\sigma_\star^2(\ell)\,(2R)^d+o(R^d)$ by \cite[Theorem~3]{BMM25}, and $\sigma_\star^2(\ell)>0$ for every
$\ell$ and $\star$. This answers Question~1 of \cite{BMM25} (``Is the constant $\sigma^2\ge0$ in Theorem~3 strictly positive in
general?''): it is positive for every field in that theorem.
\end{itemize}
So for the fields in (17) the variance in cubes is of exact volume order at every level, including the nodal one, as expected in
Question~2; in balls (16) gives the lower bound. Statement (16) contains (15) and, for all kernels for which $q*W$ has $C^3$ paths, also (3),
(4) and (8), the last one without the hypothesis on $\tilde q$; in (4) the paths are always $C^3$. Some condition on the spectral measure is
necessary: if $d=2$ and it is carried by four points $\pm\xi_1$, $\pm\xi_2$, then almost surely no component of $\{F=0\}$ is bounded, and the
variance is $0$ at the level $\ell=0$.
\end{quote}

\noindent\emph{Proof in brief of (16)--(17).} The method is that of (11). Here only a piece of the field with a square integrable covariance
is resampled, and $\delta$ is a constant.
\begin{itemize}
\item \emph{Splitting.} The spectral measure contains a piece with a bounded density of compact support. So in law
$F=\ell+\Phi+\delta g$, where $\Phi$ and $g$ are independent, $g$ is a stationary field whose covariance $k$ is square integrable, and
$\delta>0$ is a small constant.
\item \emph{Marked points.} Condition on $\Phi$. Let $I$ be the set of the local maxima $p$ of $\Phi$ in the domain, at distance at least
$1$ from its boundary, with a fixed standard shape and $\frac\delta2\le|\Phi(p)|\le\delta$. By the Kac--Rice formula and the support
theorem $I$ has on average at least $c\,\delta R^d$ elements. When the value of $\Phi+\delta g$ at the maximum near $p$ passes from
negative to positive values, a new small component appears.
\item \emph{A second law.} Compare $g$ with $(1+\tau G)g$, $\tau=(\delta R^d)^{-1/2}$, where the operator $G$ depends on $\Phi$ only and is
chosen such that the standard deviation of $g(p)$ changes by a relative amount of about $\pm\tau$ for most $p\in I$, with the sign for which
the component at $p$ becomes more likely. By construction the Hilbert--Schmidt norm of $\tau G$, and so the $\chi^2$-distance of the two laws,
is bounded as long as $I$ has at most $K\delta R^d$ elements. That the standard deviations change as intended uses that the values $g(p)$ are
almost uncorrelated on average: the mean of the sum of $k(p-q)^2$ over the pairs in $I$ is at most $C\delta^2R^d$.
\item \emph{Counting with signs.} Along the straight path between the two fields the count changes only at critical points with value $0$, in
the interior of the domain or on a smooth part of its boundary, each time by at most $1$, and at a local maximum by the sign of the derivative in
time. By the Kac--Rice formula with signs the points near $I$ increase the conditional mean of the count by at least
$c(\delta R^d)^{1/2}$, with errors that all carry the factor $\tau$; this is essential, because $\delta$ does not tend to $0$. The mean number of all
other changes is at most $C\delta R^{d/2}+C\delta^{1/2}R^{d/2-1}$. For small $\delta$ and large $R$ the gain is larger, and the
Hammersley--Chapman--Robbins inequality \cite{Ham50,CR51} gives (16).
\item \emph{(17).} An integrable covariance has a continuous spectral density, which is not identically $0$. The other hypotheses of
\cite[Theorem~3]{BMM25} (decay of the covariance and of its derivatives of order at most $2$, a spectral measure whose support contains an
open set) then hold automatically.
\end{itemize}

\noindent\emph{Novelty and credit for (16)--(17).} The existence of the limit and the question of its positivity are due to
Beliaev--McAuley--Muirhead \cite{BMM25}. Positivity was known for $F=q*W$ with rapidly decaying $q$ and $\int q\ne0$
(\cite[Theorem~1.3]{BMM24}; \cite{HLR24} at levels with fast decay of the connection probabilities); in the plane, for $\int K\ne0$ at levels
where the mean density has a non-zero derivative \cite{BMM22}; and, in our work, in the situations of (3), (4), (8) and (15). The comparison with a
second law and the count of the changes along a path are those of \cite[\S2.3 and \S4]{BMM22}; there the second law is a shift of the level or, for the
random plane wave, a change of the amplitude of the field. New as far as we can tell: (16) and (17) in this generality, the idea to
resample only a piece of the field with a bounded spectral density, and the count with signs for a constant $\delta$. No values of the
constants are given.
```

*Sheet N096*, Theorem 4, to be placed before the Remark (test-compiled in the same way), together with the changes in F5:

```latex
\begin{quote}
\textbf{Theorem 4 (regular ensembles).} Let $(f_L)$ be a regular Gaussian ensemble in the sense of \cite{NS20} (see the precise
restatement above), with covariance kernel $K_L$ and decay exponent $\gamma>0$, and let $Q_L=\int_{\mathbb S^2(L)}K_L(x_0,y)^2\,dy$. There are
$c>0$ and $L_0$ such that
\[
\operatorname{Var}N(f_L)\ge\frac{c\,L^2}{1+Q_L}\qquad(L\ge L_0).
\]
Consequently $\operatorname{Var}N(f_L)\ge cL^{2\gamma}$ if $\gamma<1$, $\ge cL^2/\log L$ if $\gamma=1$, and $\ge cL^2$ if $\gamma>1$. So goal (b)
holds for every regular ensemble, with an explicit exponent. The same bound holds for ensembles with $f_L(-x)=\pm f_L(x)$ whose covariance
satisfies the decay condition up to the antipodal symmetry, $|k_L(d)|\lesssim(1+\min(d,\pi L-d))^{-\gamma}$; for the spherical harmonics
($L=\sqrt{n(n+1)}$, $\gamma=\frac12$, $Q_L=4\pi L^2/(2n+1)$) it is Theorem~1 again. No values of $c$ and $L_0$ are given, and no upper bounds are
claimed.
\end{quote}
\emph{Idea of the proof of Theorem 4.} The method is that of Theorem 1, now with $\delta=c_1/(1+Q_L)$ and $\tau=(\delta L^2)^{-1/2}$: in law
$f_L=\alpha u+\delta v$, and the law of $v$ is changed at the saddles of $u$ with $\frac\delta2\le\alpha|u(p)|\le\delta$ at which a small loop can be cut
off. The gain is at least $c\,(\delta L^2)^{1/2}$, and the mean number of all other changes of the topology is at most
$C\delta(L^2Q_L)^{1/2}\le C\sqrt{c_1}\,(\delta L^2)^{1/2}$. Two points are different. First, that such saddles have a positive density is shown by
compactness: every limit of $f_L$ in discs of fixed radius is an isotropic Gaussian field on $\R^2$ whose spectral measure charges circles with radii in
a fixed compact subset of $(0,\infty)$, and one such circle is enough for the local construction. Second, $\delta$ need not tend to $0$ (it is of constant order if
$\gamma>1$), so an error of order $\delta$ for each saddle would exceed the gain $c\tau$. Therefore the changes near these saddles are counted with the
Kac--Rice formula with signs, in which every term has the factor $\tau$. The bound is of the order of (trace)$^2$/(Hilbert--Schmidt norm)$^2$ for the
covariance operator; this ratio is at most the dimension of the space of functions in which $f_L$ lives.

\smallskip\noindent\emph{Credit for Theorem 4.} The notion of a regular ensemble, the lower bound $L^\sigma$ with an unquantified $\sigma>0$ and the
compactness argument for the local limits are due to Nazarov and Sodin \cite{NS20}; for the method see the credit for Theorem~1. New as far as we can
tell: the explicit bound for all regular ensembles.
```

*Not accepted:* "answers Question 2" without "in cubes"; "contains (3) and (8)" without the condition on the paths (unless Section 7 is used and has been checked); "for every stationary Gaussian field" without "whose spectral measure is not singular"; any statement on the exact order for long-range fields, for balls, or for general regular ensembles; "optimal".

## 7. An extension (mine; not needed for the verdicts, and not yet checked by anybody else): $C^2$ paths are enough in Theorem H

**Proposition.** Theorem H holds with "$C^2$ paths" instead of "$C^3$ paths".

This covers items (3), (4), (8), (15) of the sheet completely: if $q\in C^3$ and $|\partial^\alpha q|\le A(1+|x|)^{-\beta}$ for $|\alpha|\le3$, $\beta>\frac d2$, then $\|\partial^\alpha q(\cdot+h)-\partial^\alpha q\|_{L^2}\le C|h|$ for $|\alpha|\le2$, so $q*W$ has $C^2$ paths (Kolmogorov). The cumbersome hypothesis on $\tilde q$ in (8) is then superfluous. It also covers the smoothness in Theorem 1 of Sodin's lectures: $\int|\lambda|^pd\rho<\infty$ with $p>4$ gives $C^2$ paths. So under the assumptions of that theorem, and if $\rho$ is not singular, $\operatorname{Var}N(R;F)\ge c\operatorname{vol}B(R)$. This fits the words of Question 2, "under some assumptions, similar to those of Theorem 1".

*Changes in the proof.*

1. *Section 3 and marked points.* $C^2$ paths give $\int|\xi|^4d\mu<\infty$. In Lemma 3.1(d), in the definition of marked points and in Lemma 6.1 replace $C^3$ by $C^2$; the proofs are the same. Of (6.1) only $|\nabla\Phi(p+y)|\ge|y|$, $|\nabla^2\Phi(p+y)|\le3$ and $|\Phi(p+y)-\Phi(p)|\le C|y|^2$ are used in Step 3.

2. *Genericity.* Now $Y$ has only $C^1$ paths, and Azaïs–Wschebor, Proposition 6.5 in its first form does not apply. Use Sard's theorem instead. Let $g$ be the Gaussian process on $\mathcal H$ (the elements of $\mathcal H$ are $C^\infty$), let $y_0:M\to\mathbb R^m$ be a fixed $C^1$ map on an $m$-dimensional manifold $M$, and $Y(s)=y_0(s)+T_sg$, where $h\mapsto T_sh$ is linear from $\mathcal H$ *onto* $\mathbb R^m$ for every $s$ and $C^1$ in $s$. *Then almost surely $0$ is a regular value of $Y$.* Proof: let $K\subset M$ be compact. There are orthonormal $h_1,\dots,h_N\in\mathcal H$ such that $T_sh_1,\dots,T_sh_N$ span $\mathbb R^m$ for all $s$ in a neighbourhood of $K$. Write $g=\sum_i\xi_ih_i+g^\circ$ with independent $N(0,1)$ variables $\xi_i$, independent of $g^\circ$. Given $g^\circ$, the map $\Psi(s,\xi)=y_0(s)+T_sg^\circ+\sum_i\xi_iT_sh_i$ is $C^1$ with a surjective derivative in $\xi$, so $\Psi^{-1}(0)$ is a $C^1$ manifold of dimension $N$. By Sard's theorem for $C^1$ maps between manifolds of equal dimension almost every $\xi$ is a regular value of the projection $\Psi^{-1}(0)\to\mathbb R^N$, and for such $\xi$ the value $0$ is regular for $\Psi(\cdot,\xi)$. $\square$ Apply this given $\Phi$ to $(U_t,\nabla U_t)$ on $[0,1]\times\mathbb R^d$, to $U_t$ with its tangential derivatives on $[0,1]\times$(face or sphere), and given $F_2$ to $\nabla\Phi$ on $\mathbb R^d$. The maps are onto because the covariance matrices are non-degenerate. The Kac–Rice formulas (Azaïs–Wschebor, Theorems 6.2–6.4) need only $C^1$ paths of the field whose zeros are counted, once this is known. Bulinskaya's lemma also needs only $C^1$ paths.

3. *Lemma 4.1 for $C^2$ functions.* $C^3$ was used only for the Morse lemma with a parameter. Let $(0,0)$ be an interior event, $H=\nabla^2u_0(0)$, $c=\partial_tu_t(0)\ne0$, $q_t(x)=ct+\frac12\langle Hx,x\rangle$, $r_t=u_t-q_t$. As $u_t$ is affine in $t$, $|r_t(x)|\le\omega(|x|)|x|^2+C|t||x|$ and $|\nabla r_t(x)|\le\omega(|x|)|x|+C|t|$ with $\omega(\epsilon)\to0$. Let $\chi$ be a cut-off function, $\chi=1$ on $B_{\epsilon/2}$, $\chi=0$ outside $B_\epsilon$, $|\nabla\chi|\le C/\epsilon$, and $v_{t,s}=u_t-s\chi r_t$, $0\le s\le1$. If $v_{t,s}(x)=0$ and $\nabla v_{t,s}(x)=0$ with $x\in B_\epsilon$, then $|Hx|\le C\omega(\epsilon)|x|+C|t|$, so $|x|\le C|t|$ for small $\epsilon$, and then $0=v_{t,s}(x)=ct+O(t^2)$; so $t=0$ if $|t|\le t_0$. Hence for $0<|t|\le t_0$ the zero sets of $v_{t,s}$, $0\le s\le1$, are regular in $B_\epsilon$ and unchanged outside, and the counts of $u_t=v_{t,0}$ and $v_{t,1}$ agree. The path $t\mapsto v_{t,1}$ has in $B_\epsilon$ only the event $(0,0)$, and near it $v_{t,1}=q_t$ exactly. So the change of the count is that of the quadratic model, and the rest of the proof of Lemma 4.1 applies. The isotopies between events use only the vector field $-\partial_tu_t\nabla u_t/|\nabla u_t|^2$, which is $C^1$.

Everything else in Sections 5–7 of A6 is unchanged. $\square$

*A consequence (mine).* If $F$ is normalized with $C^4$ paths and $\sup_{|y-x|\le1}|K(y)|$ is integrable, then by McAuley, arXiv:2601.04002, Theorem 2.3, $R^{-d/2}(N_\star(R)-\mathbb EN_\star(R))$ converges in law to $N(0,\sigma^2)$, and by Theorem H the limit is non-degenerate at every level. In his Theorem 2.7 (rate of convergence) the assumption $\sigma>0$ is automatic for the two counts.
