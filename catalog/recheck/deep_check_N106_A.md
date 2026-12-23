Curated by Paata Ivanisvili

# Deep check A (first independent check): N106, the symmetric Mahler conjecture

**Verdict: SOLVED (preprint), as far as one checker can decide it.** The manuscript contains a complete, short, human-readable proof of $|K||K^\circ|\ge4^n/n!$ for every $n$ and every origin-symmetric convex body. I re-derived every step and found no gap. The inequality uses only textbook tools (Stokes, Sard, Cauchy–Binet, Fatou, Fubini, polarity). The description of the equality cases uses in addition one refereed theorem (Hansen–Lima 1981). The machine-checked formalization was not used.
The status policy asks for two independent checks; this is the first. Until the second one is done the sheet stays UNCLEAR.
Checked on Monday 21 December 2026, 22:01–22:51 PT. Sources and scripts in /tmp only.

## 1. Citation
*The symmetric Mahler conjecture and its equality cases*, manuscript without named human authors, dated 22 September 2026, made public on 6 October 2026, 26 pages; PDF and TeX source are public. One version only: the file of the first release and the present file are identical (md5 `3c90158ddc070a787ad1219f3c007bd4`). Unrefereed, not on arXiv.
The proof depends on no other unrefereed text. The companion manuscript on general convex bodies is mentioned for comparison and never used.

## 2. Match with the question
Theorem 1.1, verbatim: "For every integer $n\ge1$ and every origin-symmetric convex body $K\subset\mathbb R^n$, $|K|\,|K^\circ|\ge\frac{4^n}{n!}$. Equality holds if and only if $K$ is a linear Hanner body."
Convex body = compact, convex, non-empty interior; $K^\circ=\{y:\langle x,y\rangle\le1\ \forall x\in K\}$; linear Hanner body = invertible linear image of a Hanner polytope. Since $\mathcal P(B^n_\infty)=4^n/n!$, this is the question of the sheet word by word (all $n\ge2$, all symmetric bodies, no smoothness), answered by yes, together with the expected equality cases.

## 3. Table of the whole proof
Numbers as in the PDF. $b_1,\dots,b_m$ are non-zero rows that span $\mathbb R^d$, $A=\{X:|b_jX|\le1\ \forall j\}$, $C=A^\circ=\operatorname{conv}\{\pm b_j\}$.

| statement | verdict | what was checked |
|---|---|---|
| (2)–(4) gauges, polarity | VALID | $x\in tA\iff\langle x,y\rangle\le t$ on $A^\circ$; gauges $\max$ and sum of the two sums re-derived, also with a zero coordinate |
| Lemma 2.1 (polars and volumes of $\oplus_1,\oplus_\infty$) | VALID | fibre of $A\oplus_1A'$ over $x$ is $(1-p_A(x))A'$; $k\int_0^1t^{k-1}(1-t)^l\,dt=\frac{k!\,l!}{(k+l)!}$ |
| Lemma 2.2 (Hanner bodies: $P=4^d/d!$) | VALID | $\frac{4^k}{k!}\frac{4^l}{l!}\binom{k+l}k^{-1}=\frac{4^{k+l}}{(k+l)!}$; interval: $2a\cdot\frac2a=4$ |
| Lemma 3.1 (planar lens) | VALID | $F'=\frac8{\pi^2}\frac wz$, $w=\arctan z$, $1+\frac{zF''}{F'}=\frac{zw'}w=\frac{\sin2w}{2w}$, positive real part since $\lvert\operatorname{Re}w\rvert<\frac\pi4$; turning tangent gives a simple convex curve, maximum and argument principle give univalence; $\partial D=F(\partial\mathbb D)$; $\frac{1+iz}{1-iz}=\frac{i\cos s}{1+\sin s}$ on $z=e^{is}$, so $\frac d{ds}F(e^{is})=-\frac4{\pi^2}\operatorname{artanh}(\sin s)+\frac{2i}\pi$. Confirmed with 30 digits, both branches |
| Lemma 3.2 (end points of the lens) | VALID | $\lambda(1-\eta)=\frac2\pi\int_0^\eta\log\cot\frac{\pi s}4ds=\frac2\pi\eta\log\frac1\eta+O(\eta)$ (constant $\frac2\pi(1+\log\frac4\pi)$); the ratio limit is uniform on compact subsets of $(0,\infty)$ |
| **Lemma 4.1** (holomorphic mass) | VALID | $d^cv(\xi)=-\frac14dv(i\xi)$, $dd^c\lvert z\rvert^2=\sum dx_j\wedge dy_j$; on $\{\tau=s\}$: $\gamma=\tau^{-1}d^c\tau$, $d\gamma=\tau^{-1}dd^c\tau$ after restriction, factor $s^{-d}$; $\partial(E_s\setminus\overline{B_\varepsilon})=\partial E_s-S_\varepsilon$; $C^2$ limit of $\varepsilon^{-2k}\tau(\varepsilon z)$; $\alpha_0(V)=\frac12$, $\beta(V)=0$, $\iota_Vd\alpha_t=0$, so $\beta\wedge(d\alpha_t)^{d-1}=0$ and the flux is constant in $t$; flux of $k\log\lvert z\rvert^2$ is $k^d\,d!\,\frac{\pi^d}{d!}$; Sard, monotone convergence, Cauchy–Binet. $d=1$ and disconnected $\mathcal U$ cause no problem |
| **Lemma 5.1** ($S\ge1$) | VALID | all three hypotheses of Lemma 4.1 for $f_k=(g(b_jz)^k)_j$ ($g=0$ only at $0$; leading part $((cb_jz)^k)_j$, $c=g'(0)\neq0$; $\{\tau_k\le s\}$ is closed and sits over a compact subset of $D$); dependent rows give zero minors; $u=\rho^{1/k}e^{i\theta}$ gives $k^2\lvert u\rvert^{2k-2}dV_2(u)=k\rho\,d\rho\,d\theta$; total mass $\pi^d/d!$; only an upper bound of the limit is needed, so ties on $\partial D$ do no harm |
| Reduction to pairwise non-parallel rows | VALID | keep the longest row on each line; $A$ and $C$ do not change |
| Lemma 5.2 (extra equalities have probability $0$) | VALID | $b_jB_I^{-1}$ has at least two non-zero entries $c_a,c_b$; the Jacobian $c_ac_b\det(\gamma'(\theta_a),\gamma'(\theta_b))$ vanishes for at most two $\theta_b$; the inverse image of the null set $\partial D$ under local diffeomorphisms is null (countable cover), then Fubini |
| **Proposition 6.1** ($S=\frac{d!}{4^d}\int_A\lvert\Sigma_X\rvert dX\le\frac{d!}{4^d}\lvert A\rvert\lvert C\rvert$) | VALID | each sign pattern has measure $4^{-d}dt_I$, $dt_I=\lvert\det B_I\rvert dX$; for $X\in\operatorname{int}A$ all widths are positive (also for redundant rows); outside a null set different feasible pairs give different vertices of $L_X$; $e=\sum\alpha_i\varepsilon_ib_i$, $\alpha_i>0$, is maximal on $L_X$ only at its own vertex, so the interiors are disjoint; volume $\lvert\det B_I\rvert/d!$; $\{(X,e):e\in\Sigma_X\}$ is a finite union of Borel products |
| Example with Figure 2 | VALID | $\lambda(0.9)<\frac{\log(40/\pi)+1}{5\pi}=0.2256$, $\lambda(0)=0.7425$; missing area $\sqrt3/2$ |
| **Corollary 6.2** (all symmetric bodies) | VALID | $h_{Q_j}\ge h_Q-\varepsilon_j\ge(1-\varepsilon_j/a)h_Q$, so $(1-\delta_j)Q\subset Q_j\subset Q$ and $K\subset Q_j^\circ\subset(1-\delta_j)^{-1}K$; both volumes converge |
| (32)–(38) (lifting to $B=K\oplus_1[-1,1]$) | VALID | $\lvert B\rvert\lvert C\rvert=\frac4{n+1}P(K)$; rows of $C_j=Q_j\times[-1,1]$ are vertices $(q,\pm1)$; the missing volume $D_j$ tends to $0$ |
| (39)–(41), **Proposition 7.1** (one witness $Y$ for all representations) | VALID | if $\Sigma_{j,Z}$ missed the ball $V_k$ for all $Z\in U_k$, then $D_j\ge\lvert U_k\rvert\lvert V_k\rvert$; feasibility passes from vertices to $C_j$ because $\lambda$ is concave; $Y_k\in\lambda(0)B_{j_k}$ is bounded although the bases may degenerate; $1=p_C(e)\le\sum\theta_i\le1$ |
| **Proposition 8.1** (metric medians) | VALID | $A_++A_-=p$, $c+A_\pm=p_{1,2}$; total weight $p$ because $\lvert p_1-p_2\rvert\le p$; costs $p-\langle r_+-r_-,u\rangle$ and $s-\langle x+y,u\rangle$; support function of $D_0+(s-p)Q$; $A_\pm=0$ and $c=0$ allowed |
| Lemma 8.2 (medians give the three-ball property) | VALID | $t=d_1-r_1>0$ implies $d_j+t\le r_j$, $j=2,3$ |
| Theorem 8.3 (cited) | statement confirmed in the source | A. B. Hansen, Å. Lima, Acta Math. 146 (1981), Corollary 7.4: "Every finite dimensional Banach space with the 3.2.I.P. can be obtained by forming $l_1$- and $l_\infty$-sums of the real line" (real spaces, closed balls, any radii). Refereed; its proof was not re-derived. Needed for the equality cases only |
| Proposition 8.4, Theorem 1.1 | VALID | $Q=TH$ gives $K=T^{-\top}H^\circ$, and $H^\circ$ is a Hanner polytope |
| Corollary 1.2 (even functions, constant $4^n$; not part of N106) | VALID | proved again directly: apply Theorem 1.1 to $\{(x,s)\in\mathbb R^{n+m}:\lVert s\rVert_1\le1-\varphi(x)/m\}$, let $m\to\infty$ |
| Corollary 1.3 (entropy and transport; not part of N106) | follows from the cited equivalence | definitions and statement compared in arXiv:2109.00871v3 (Theorem 1.3) and arXiv:1304.0630 (Lemma 4, proof of Proposition 7); the proof of the equivalence was not checked |

## 4. The proof in my own words
**Step 1: a lens whose boundary has a uniformly distributed height.** Let $F(z)=\frac8{\pi^2}\sum_{j\ge0}\frac{(-1)^jz^{2j+1}}{(2j+1)^2}$, so $zF'(z)=\frac8{\pi^2}\arctan z$. $F$ maps the disc conformally onto a convex domain $D$, $F(0)=0$. For $z=e^{is}$, $|s|<\frac\pi2$, one has $\arctan z=\frac\pi4+\frac i2\operatorname{artanh}(\sin s)$, hence $\operatorname{Im}F(e^{is})=\frac{2s}\pi$; the left half circle is the mirror image. So for a uniform angle $\theta$
$$F(e^{i\theta})=\varepsilon\lambda(t)+it,\quad t\ \text{uniform on }[-1,1],\ \varepsilon=\pm1\ \text{an independent fair sign},\qquad \overline D=\{v+it:|t|\le1,\ |v|\le\lambda(t)\},$$
with $\lambda$ even, concave, positive inside, $\lambda(\pm1)=0$.

**Step 2: mass at an isolated zero.** Let $f:\mathcal U\subset\mathbb C^d\to\mathbb C^N$ be holomorphic with $0$ as its only zero, with leading part $H$ homogeneous of degree $k$ and $H\ne0$ off $0$, and let $\{|f|^2\le s\}$ be compact for $s<1$. Then
$$\int_{|f|<1}\sum_{|I|=d}|\det\partial f_I|^2\,dV\ \ge\ \frac{(\pi k)^d}{d!}.$$
The left side is $\frac1{d!}\int(dd^c\tau)^d$, $\tau=|f|^2$. By Stokes, $s^{-d}\int_{\tau<s}(dd^c\tau)^d$ is the flux of $\gamma\wedge(d\gamma)^{d-1}$, $\gamma=d^c\log\tau$, through $\{\tau=s\}$. As $\log\tau$ is plurisubharmonic, this is at least the flux through a small sphere, and for radius $\to0$ that is the flux belonging to $\log|H|^2$. The function $\log|H|^2-k\log|z|^2$ is invariant under $z\mapsto\zeta z$ ($\zeta\in\mathbb C\setminus\{0\}$); contraction with the field $iz$ shows that it does not change the flux. So the flux is that of $k\log|z|^2$, which is $(\pi k)^d$. (This is the inequality "volume of an analytic set in the unit ball $\ge$ multiplicity at the centre times $\pi^d/d!$".)

**Step 3: high powers.** $g=F^{-1}$, $\Omega=\{z\in\mathbb C^d:b_jz\in D\ \forall j\}$, $f_k=(g(b_jz)^k)_{j\le m}$. Take $d$ independent rows $I$, substitute $u_i=g(b_iz)$ and $u_i=\rho_i^{1/k}e^{i\theta_i}$. The integral of the minor $I$ over $\{|f_k|<1\}$ is at most $k^d$ times the $\prod\rho_id\rho_id\theta_i$-measure of the set of $(\rho,\theta)$, $\sum\rho_i^2<1$, for which $z=B_I^{-1}(F(\rho_i^{1/k}e^{i\theta_i}))_i$ satisfies $b_jz\in D$ for all $j$. For $k\to\infty$, $z\to Z_I(\theta)=B_I^{-1}(F(e^{i\theta_i}))_i$. The total measure is $\pi^d/d!$. With Step 2 and Fatou's lemma,
$$S:=\sum_IP_I\ge1,\qquad P_I=\operatorname{Prob}\{b_jZ_I(\theta)\in\overline D\ \ \forall j\}.$$

**Step 4: back to real volumes.** Write $Z_I=Y+iX$. By Step 1, $b_iX=t_i$ and $b_iY=\varepsilon_i\lambda(t_i)$ for $i\in I$. With $L_X=\{Y:|b_jY|\le\lambda(b_jX)\ \forall j\}$ and $Y_{I,\varepsilon}(X)=B_I^{-1}(\varepsilon_i\lambda(b_iX))_i$ this gives
$$P_I=\frac{|\det B_I|}{4^d}\int_A\#\{\varepsilon:\ Y_{I,\varepsilon}(X)\in L_X\}\,dX.$$
For almost every $X$ the points $Y_{I,\varepsilon}(X)\in L_X$ are pairwise different vertices of the polytope $L_X$ at which exactly the rows $\varepsilon_ib_i$, $i\in I$, are tight. The simplices $T_{I,\varepsilon}=\operatorname{conv}(0,\varepsilon_ib_i:i\in I)$ lie in the normal cones of these vertices, so they have disjoint interiors. Their volumes are $|\det B_I|/d!$, and they are contained in $C=A^\circ$. For $\Sigma_X=\bigcup T_{I,\varepsilon}$,
$$1\ \le\ S=\frac{d!}{4^d}\int_A|\Sigma_X|\,dX\ \le\ \frac{d!}{4^d}\,|A|\,|A^\circ|.$$

**Step 5: general $K$.** Approximate $K^\circ$ from inside by symmetric polytopes, $(1-\delta)K^\circ\subset Q_\delta\subset K^\circ$; then $K\subset Q_\delta^\circ\subset(1-\delta)^{-1}K$, and both volumes converge. This proves the conjecture.

**Equality.** If $P(K)=4^n/n!$, then $B=K\oplus_1[-1,1]$, with $B^\circ=K^\circ\times[-1,1]$, is extremal in dimension $n+1$. For polytopes $B_j\to B$ the uncovered volume $\int_{B_j}(|B_j^\circ|-|\Sigma_{j,X}|)dX$ tends to $0$. By compactness, for all $X\in\operatorname{int}B$ and $\xi\ne0$ there is a representation $\xi=\sum\alpha_ic_i$, $c_i\in K^\circ\times\{\pm1\}$, $\sum\alpha_i=p_{B^\circ}(\xi)$, which minimizes $\sum\alpha_i\lambda(c_i\cdot X)$ among all positive representations. Let $X=(\delta u,1-\delta)\to(0,1)$: as $\lambda(1-\delta c)/\lambda(1-\delta)\to c$, the comparison with $(x-y,\|x\|-\|y\|)=\|x\|(\frac x{\|x\|},1)+\|y\|(-\frac y{\|y\|},-1)$ becomes linear in $u$. Convex separation gives a point $m$ between each two of $0,x,y$ in the norm with unit ball $K^\circ$. So three balls that meet pairwise have a common point, and the theorem of Hansen and Lima says that $K^\circ$ is a linear Hanner body.

## 5. A second derivation of the inequality (cross-check; uses only Steps 1 and 2)
This is the volume version of the fibre map that one of the public illustrations describes; the estimates below are mine. It avoids Lemma 5.2 and the combinatorics of Proposition 6.1. Write $\zeta=v+it\in D$ and $J_k(v,t)=\int_0^vk^2|g|^{2k-2}|g'|^2(v'+it)\,dv'$; for $z=Y+iX\in\Omega$ let $\Phi_k(X,Y)=\sum_jJ_k(b_jY,b_jX)\,b_j\in\mathbb R^d$, $\tau_k=\sum_j|g(b_jz)|^{2k}$.
1. $dd^c|g|^{2k}=\frac14\Delta|g|^{2k}\,dv\wedge dt=dJ_k\wedge dt$, so $dd^c\tau_k=\sum_id\Phi_{k,i}\wedge dX_i$ and $\frac1{d!}(dd^c\tau_k)^d=\det(\partial_Y\Phi_k)\,dV$. For fixed $X$, $Y\mapsto\Phi_k(X,Y)$ is the gradient of a convex function, hence injective where the determinant is positive. So $\frac1{d!}\int_E(dd^c\tau_k)^d=\int_A|\Phi_k(X,E_X)|\,dX$ for $E\subset\Omega$.
2. Since $g'/g=\pi^2/(8\arctan g)$, one has, for $v>0$, $k^2|g|^{2k-2}|g'|^2=\frac k2\,\partial_v|g|^{2k}\cdot\frac{\pi^2}{8\operatorname{Re}\arctan g}$, and $\operatorname{Re}\arctan g\to\frac\pi4$ when $|g|\to1$, uniformly for $|t|\le1-\delta$. Hence $|J_k|\le\frac{\pi k}4(1+\epsilon)|g|^{2k}+\epsilon$ for $|t|\le1-\delta$ and $k\ge k_0(\delta,\epsilon)$. Here $\pi/4$ is exactly the constant that the lens produces.
3. On $\{\tau_k<1\}$ and for $\max_j|b_jX|\le1-\delta$: $\Phi_k\in\big(\sum_j|J_k(b_jz)|\big)C\subset\big(\frac{\pi k}4(1+\epsilon)+m\epsilon\big)C$.
4. The part $\max_j|b_jX|>1-\delta$ contributes at most $k^d(\omega(\delta)+o(1))$ with $\omega(\delta)\to0$: use the substitution of Step 3; $X_I=B_I^{-1}t$ has a density.

With Step 2: $\frac{(\pi k)^d}{d!}\le|A|\,|C|\big(\frac{\pi k}4(1+\epsilon)+m\epsilon\big)^d+k^d(\omega(\delta)+o(1))$. Let $k\to\infty$, then $\epsilon,\delta\to0$: $\frac{4^d}{d!}\le|A||A^\circ|$. The two derivations share only the lens and Lemma 4.1, which is the classical Lelong bound.

## 6. Gaps and repairs
No gap, nothing to repair. Routine points that the manuscript leaves to the reader (all correct): $\overline{\{\tau<s\}}=\{\tau\le s\}$ for a regular value $s$; $M_{I,k}<\infty$; vertices of $Q_j\times[-1,1]$ are $(q,\pm1)$; the lens law for a fixed sign pattern is an affine change of the angles, so null sets of angles give null sets of $X$.
*Points where an error would have been most harmful,* and why I trust them: the constant in Lemma 4.1 (classical; exact numerical test below); the limit in Lemma 5.1 (only an upper bound is needed); the measure $4^{-d}|\det B_I|dX$ in Proposition 6.1 (four-digit test); the passage to one common $Y$ in Proposition 7.1 (compactness, no uniform bound on the bases is needed). The only step of the equality part that rests on a source instead of a derivation is the theorem of Hansen and Lima.

## 7. Attempts to refute
*Known cases.* $n=1$: $S=1$. $n=2$: equality only for parallelograms (Mahler, Reisner). $n=3$: Hanner polytopes are the linear images of cube and octahedron, as in Iriyeh–Shibata. Unconditional bodies (Saint-Raymond, Meyer, Reisner) and zonoids (Reisner; the only Hanner zonoids are parallelepipeds): no conflict. $S$, $\Sigma_X$ and $P$ are covariant under $b_j\mapsto b_jT^{-1}$.
*Limits and constructions.* The only constructed object is the explicit map $F$; there are no flows, transport maps or capacities, and measurability is trivial (finitely many closed conditions). There are three limits: $k\to\infty$ (bounded functions on a finite measure space), polytopes to $K$ (homothetic sandwich, so no smoothness or general position is needed), and $j\to\infty$ in the equality part (compactness, with the full inequality $|h\cdot Y|\le\lambda(h\cdot X)$ preserved for all $h$).
*Non-symmetric bodies.* The method cannot give the false bound $8$ for a triangle ($P=27/4$). It needs $F(0)=0$ and a uniform height on $[-\alpha,\beta]$; the mean value property forces $\alpha=\beta$, so all strips must have a common centre. For a non-symmetric $A$ it only gives the symmetric statement for $A\cap(-A)$. The simplices use $\pm b_i$, which again needs symmetry.

*Numerical tests* (one process; $d=2,3,4$):

| test | result |
|---|---|
| homogeneous flux in Lemma 4.1, 9 random maps, $d\le3$, $k\le5$ | equal to $(\pi k)^d/d!$ within 3 standard errors (at most 0.8 %) |
| Lemma 4.1 for $f_k$, $k=1,2,4,10,40$, 6 polytopes, $d=2,3$ | normalized mass between $1.000$ and $1.063$ ($\pm0.008$), never below $1$; it approaches $S$ |
| Lemma 5.1 with the disc instead of the lens ($\max_j\log\lvert b_jz\rvert$ is homogeneous, so no mass is lost and $S=1$ exactly) | 16 cases, $d\le4$: $S=1$ within 2.5 standard errors (one is about $0.002$); a sharp test of all constants in Lemmas 4.1 and 5.1 |
| $S$ for 42 random polytopes, two independent computations (random angles; $\int\lvert\Sigma_X\rvert$) | they agree within 3 standard errors; $1\le S\le P\,d!/4^d$ in all cases, largest $S=1.14$; $S=1$ for parallelepipeds |
| the same to four digits, two hexagons | $1.0541(4)$ and $1.0540$; $1.0311(4)$ and $1.0314$ |
| all symmetric hexagons (grid on the 2-parameter family) | $1.0059\le S\le1.0540$, always $S\le P/8$ |
| bodies close to Hanner polytopes (most dangerous case), $d=2$ (16 cases, all degenerate directions) and $d=3$ (18 cases) | $S-1$ positive in every case, from $5\cdot10^{-2}$ down to $2.1(2)\cdot10^{-5}$; for a perturbation of size $h$ of the square $S-1\approx c\,h^{3/2}$ |
| all types of Hanner polytopes, $d\le4$, 400 points $X$ each | $\lvert\Sigma_X\rvert=\lvert A^\circ\rvert$ to $10^{-9}$ for every $X$, as the theorem forces |
| unconditional polytopes, zonotopes, polars of zonotopes, $d=3,4$ | 12 cases: $1.018<S<1.137$, $S\le P\,d!/4^d$ |
| estimate 2 of Section 5 | total $J_k/(\pi k/4)=1.001$–$1.010$ at $k=320$ for $t=0,\,0.5,\,0.9,\,0.99$ |

Remark for the next reader: for $d\ge3$ the set $\Sigma_X$ is in general not convex (random examples). The manuscript does not claim convexity; one public illustration describes the limiting fibre as a convex hull, which is right only in the plane. The proof needs only $\Sigma_X\subset A^\circ$.

## 8. Provenance and reception
Manuscript without named human authors; automated assistance disclosed at the release. No revision, erratum or withdrawal up to 21 December 2026 (withdrawals of other manuscripts of the same release do not concern this one). A machine-checked formalization accompanies it, and third parties report successful re-runs; not used here. The curator is not an author.
*Expository.* R. Assouline had public notes (October 2026) that follow the whole argument and said that he had not completely verified it; the page was not reachable at the time of this check (HTTP 404). E. Kienzle illustrates the related symplectic construction and says that he did not check the details. B. Grechuk's web note (2 December 2026) reports the theorem as proved, without a check. G. Kalai (blog, 7 October 2026): the results need to be verified by human mathematicians.
*Citing papers.* M. Winter, arXiv:2610.09990 (if the theorem is correct, Kalai's flag conjecture follows); Y. Lian, F. Xue, arXiv:2610.34396 (Makai's inequality in all dimensions and other consequences, stated as implications); H. Li, Y. Wan, Y. Zhang, arXiv:2612.28784 (mention); D. M. Jimenez Cuevas, arXiv:2612.27953 ("currently undergoing community verification").
*Objections.* None found: arXiv listings "Mahler conjecture" (45), "volume product" (89), "Hanner" (43), "symmetric Mahler" (5), eleven web searches, the issue lists of the release and of a community copy. No refereed version and no other complete human verification found.

## 9. Comparison with earlier files
`E.md` and `sweep2_D.md` record the claim and contain no check of the proof; their verdict CLAIMED was correct at that time. This file is the first line-by-line check. A parallel file `deep_check_N106_B.md` appeared in the folder while I was working; I did not open it; the comparison is left to the second checker.

## 10. Proposed text for the sheet (to be used after the second check)
Literature status: `SOLVED (preprint, 2026; proof checked independently twice by this project)`.

```latex
\item \textbf{Solution for all $n$ (preprint, 2026).} The unrefereed manuscript \cite{SM26} (without named human
authors; automated assistance disclosed; dated September 22, 2026, public since October 6, 2026; one version) proves
$\mathcal P(K)\ge4^n/n!$ for all $n$ and all origin-symmetric convex bodies, with equality exactly for the linear images
of Hanner polytopes. The proof is short and human-readable: a conformal map of the disc onto a lens whose boundary points
have uniformly distributed height, a lower bound for the complex Monge--Amp\`ere mass at an isolated zero, and an identity
that turns boundary probabilities into volumes of simplices contained in $K^*$. The equality cases use a theorem of Hansen
and Lima \cite{HL81}. The proof was checked independently twice by this project; the machine-checked formalization that
accompanies the manuscript was not used.
\item \textbf{Consequences} (preprints, not checked here). Kalai's flag conjecture \cite{Win26}, Makai's inequality \cite{LX26}.
```
```latex
\bibitem[SM26]{SM26} (no named human authors) \emph{The symmetric Mahler conjecture and its equality cases}, unrefereed
manuscript dated September 22, 2026, made public October 6, 2026.
\bibitem[HL81]{HL81} A.~B.~Hansen, \AA.~Lima, \emph{The structure of finite dimensional Banach spaces with the 3.2.
intersection property}, Acta Math. \textbf{146} (1981), 1--23, DOI 10.1007/BF02392457.
\bibitem[Win26]{Win26} M.~Winter, \emph{A relation between Mahler volume and flag number for convex polytopes},
arXiv:2610.09990 (2026).
\bibitem[LX26]{LX26} Y.~Lian, F.~Xue, \emph{A note on consequences of Mahler's inequalities}, arXiv:2610.34396 (2026).
```
Until then: status UNCLEAR, with the sentence "a first independent check of the complete proof by this project found no gap". The bullet "Why UNCLEAR rather than SOLVED" and the words "expected equality cases" in the restatement should be changed together with the status.
