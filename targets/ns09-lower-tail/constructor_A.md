Curated by Paata Ivanisvili

# N095 credit check: the lower-deviation half of NS09 for general stationary fields (constructor A)

STATUS (08:01 PT, Mon Dec 21 2026): COMPLETE (constructor A; not yet audited). Theorem 1 (criterion (CM) ⇒ lower tail at volume
speed, every level, every $S$) [proved]; Proposition 2 [proved]; Theorem 3 (Kostlan, every $m\ge1$, every level, every open $U$)
[proved]; Theorem 4: (a) [proved], (b) [conditional on the Kac–Rice inequality], (c) [heuristic]. Verdicts: the lower-tail
inequalities of items (1), (8), (11) are reproved completely by the lower-deviation half of NS09 (§5.1, §7); the results stay
NEW AS FAR AS WE CAN TELL, but their credit lines should name that route (§9). Literature (§6): the step is KNOWN for eigenfunction
ensembles and the volume-speed lower tail is KNOWN for $m=1$ (BDFZ20 Prop. 1.3); its exceptional-set-free use for non-eigenfunction
fields in $m\ge2$ is NEW AS FAR AS WE CAN TELL.

Conventions. Every claim carries one tag: [proved] (complete proof here, standard facts cited), [conditional] (proof complete
modulo a named statement that is not proved here), [heuristic], [numerical], [failed]. "Item (k)" is item (k) of the N095 sheet
`problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex` (as of 07:30 PT today). Third-party sources were read
from copies in `/tmp/ns09lit/` only; nothing third-party is stored in the repository. Constants are not chased.

## Claim ledger

| id | claim | tag |
|----|-------|-----|
| L1 | Witness count $S^\mu_U$: finite, monotone in $\mu$, $S^\mu_U\le N(\cdot;U)$, persistence under perturbations with $\sup\lvert h\rvert\le\mu$ (Lemma 2.2) | [proved] |
| L2 | $S^\mu_U$ is lower semicontinuous on $C(\bar U)$ in the sup norm, hence Borel (Lemma 2.3) | [proved] |
| L3 | Recovery: $S^\mu_U(g)\uparrow N(g;U)$ as $\mu\downarrow0$ when every zero of $g$ in $U$ is regular (Lemma 2.4) | [proved] |
| L4 | Hölder Bulinskaya: under $(\rho1')$, $(\rho3)$, a.s. no point with $F=\ell$, $\nabla F=0$ (Lemma 3.1) | [proved] |
| L5 | Measurability of $N_S(R;F-\ell)$ under $(\rho1')$, $(\rho3)$ (Lemma 3.2) | [proved] |
| L6 | $\nu(\ell)=\sup_t=\lim_t$ of $t^{-m}\E N(F-\ell;\Lambda_t)$; $\nu^\sharp(\ell)=\nu(\ell)$ under $(\rho1')$, $(\rho3)$; $\nu(0)=\nu_{NS}$ under $(\rho1)$–$(\rho3)$ (Lemma 3.4) | [proved] (last part cites NS16) |
| T1 | **Theorem 1** (criterion): (CM) implies the lower tail $\P^*\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\le e^{-c\operatorname{vol}(RS)}$ for every $\kappa<\nu^\sharp(\ell)$, every level, every bounded open convex $S\ni0$; $c$ does not depend on $S$ | [proved] |
| P2a | $q^\sharp(x)=\sup_{\lvert y\rvert\le 1}\lvert q(x+y)\rvert\in L^1$ implies (CM) for $q*W$ | [proved] |
| P2b | spectral density in the Wiener amalgam $W(L^\infty,\ell^1)$ implies (CM); in particular $p\le C(1+\lvert\lambda\rvert)^{-m-\eta}$, or $p$ bounded with compact support | [proved] |
| P2c | (CM) implies $\rho\ll d\lambda$ with density $\le C_{CM}$ (up to a $2\pi$ factor) | [proved] |
| P2d | a bounded spectral density with $(\rho1)$ does not imply (CM) | [proved] |
| V1 | Theorem 1 + P2a reprove the lower-tail inequality of item (1) completely (every $S$, $c=c(\varepsilon,q)$, $R_0=R_0(\varepsilon,q,S)$, prefactor 1 instead of 2), under weaker hypotheses | [proved] |
| V11 | Same for item (11) at every level $\ell$ (same $\nu(\ell)$); not the other parts of (11) ($0<\nu(\ell)<\infty$, sharpness, optimality for Bargmann–Fock, McAuley's identification) | [proved] |
| LK | Lemma K: $\sum_j\sup_{C_j}\lvert P\rvert^2\le K\|P\|_B^2$ for Kostlan polynomials on separated cells of size $n^{-1/2}$, $K$ independent of $n$ (Fock-space mean value) | [proved] |
| N1 | Lemma K's scaling checked for $m=1$ on $(x_0^2+x_1^2)^{n/2}$ up to $n=1024$ (`code_A/lemmaK_check.py`) | [numerical] |
| T3 | **Theorem 3**: Kostlan on $\mathbb S^m$, every $m\ge1$, every level $\ell$, every open $U$: $\P\{N(f_n-\ell;U)<\kappa\operatorname{vol}(U)n^{m/2}\}\le e^{-c\operatorname{vol}(U)n^{m/2}}$, $\kappa<\nu_{BF}(\ell)$ | [proved] |
| V8 | Theorem 3 reproves the lower-tail inequality of item (8) completely, every $m\ge1$; not its optimality statements, not item (10) | [proved] |
| R7.3 | Trigonometric ensembles (item (13)) by the same route | [heuristic] (sketch only; item (13) is recorded independently) |
| R7.4 | BMW19's band-limited limit fields, $\alpha<1$: lower tail at volume speed, every level (BMW's (1.11) in exponential form) | [proved] |
| R7.5 | BMW19's band-limited ensembles $\Phi_T$ on compact manifolds, $\alpha<1$: lower tail at speed $T^d$ | [conditional] on a Plancherel–Pólya inequality for spectral subspaces and a uniform $C^1$ local Weyl law |
| L8 | Cameron–Martin shift inequality; spectral-bump shifts (Lemmas 8.1, 8.2) | [proved] |
| T4a | **Theorem 4(a)**: $\rho(B_r(0))/(r^m\log\frac1r)\to\infty$ $\Rightarrow$ $\P\{N_S(R;F)=0\}\ge e^{-o(R^m)}$; reproduces item (11)'s sharpness bounds | [proved] |
| T4b | **Theorem 4(b)**: $m\ge2$, $C^2$ paths, no bounded density on some bounded open set $\Rightarrow$ $\P\{N_S(R;F)<\varepsilon\operatorname{vol}(RS)\}=e^{-o(R^m)}$ for every $\varepsilon>0$ | [conditional] on the Kac–Rice inequality (KR) |
| T4c | **Theorem 4(c)**: the $m=1$ analogue, with the threshold $\lvert\lambda_\infty\rvert/\pi$ | [heuristic] |
| MRW | Monochromatic random wave on $\R^d$, $d\ge2$: lower tail $\ge e^{-CR^{d-1}}$ (speed $R$ sharp for $d=2$, known from Lakshmi Priya) | [conditional] on (KR) |
| LIT | Literature (§6.3): the lower-deviation step is KNOWN for eigenfunction ensembles (NS09, Rozenshein, Lakshmi Priya), the volume-speed lower tail is KNOWN for $m=1$ (BDFZ20 Prop. 1.3); its use without exceptional set for non-eigenfunction fields in $m\ge2$ is NEW AS FAR AS WE CAN TELL | (search record, §6) |

## 0. Reading record

Read in the repository: `targets/ROLES.md`; the N095 sheet (statement, items (1)–(14), the credit paragraph); `STATE.md`
(entries for items (8), (11), (12), (13) and this target); `targets/trig-lower-tail/blind_reconstruction_A.md` (allowed;
its Lemmas were *not* relied on: every lemma used below is proved here); `targets/rm-lower-tail/constructor_A.md` (item (11));
`targets/kostlan-lower-tail/constructor_A.md` §5–§12 (item (8)). Not opened: every in-flight folder and planning note listed
in the task, and `targets/trig-lower-tail/AUDIT.md`.

Read in `/tmp/ns09lit/` (arXiv sources; numbering below is that of the arXiv versions, checked by compiling where stated):
NS09 = Nazarov–Sodin arXiv:0706.2409v1 (Amer. J. Math. 131 (2009) 1337–1357; compiled: Claims 2.2–2.4, 2.11, Lemma 4.1,
Claim 4.2, Corollary 4.3); NS16 = arXiv:1507.02017; Rozenshein arXiv:1604.00638; Lakshmi Priya arXiv:2012.10302 (only v1 exists
on arXiv); Rivera–Vanneuville arXiv:1711.05009; Beliaev–Muirhead–Rivera arXiv:1811.08169; Beliaev–Muirhead–Wigman
arXiv:1901.09000; McAuley arXiv:2601.04002 (v2); Wigman's survey arXiv:2206.10020 (v3); Basu–Dembo–Feldheim–Zeitouni
arXiv:1709.06760 (compiled: Theorem 1.1, Proposition 1.3, Theorem 1.4); Sodin, *Lectures on random nodal portraits* (PDF from the
author's web page, 40 pages; Theorem 6, Lemma 15, Lemma 19, Question 7). Search logs are in §6.

## 1. Setting and notation

$F$ is a centred stationary Gaussian field on $\R^m$, $m\ge1$, with continuous sample paths, covariance
$K(x)=\E F(x)F(0)=\int e^{i\lambda\cdot x}\,d\rho(\lambda)$ and spectral measure $\rho$ (finite, symmetric). Its Cameron–Martin
space (= reproducing kernel Hilbert space of $K$) is
$$H=\Bigl\{h_g(x)=\int e^{i\lambda\cdot x}g(\lambda)\,d\rho(\lambda):\ g\in L^2(\rho),\ g(-\lambda)=\overline{g(\lambda)}\Bigr\},\qquad
\|h_g\|_H=\|g\|_{L^2(\rho)}$$
(standard: the map $g\mapsto h_g$ is the isometry of the closed span of $\{e^{-i\lambda\cdot y}\}_y$, which is all of
$L^2_{\rm herm}(\rho)$, onto the RKHS; see Aronszajn 1950 and Bogachev, *Gaussian Measures*, 1998, Ch. 2–3). For $F=q*W$
($W$ white noise on $\R^m$, $q\in L^2$) one has equivalently $H=\{q*\Phi:\Phi\in L^2(\R^m)\}$, $\|q*\Phi\|_H=\min\|\Phi'\|_2$ over
$\Phi'$ with $q*\Phi'=q*\Phi$.

Hypotheses used (not all at once):

* $(\rho1)$ $\int\lvert\lambda\rvert^4d\rho<\infty$ (NS16); $(\rho1')$ $\int\lvert\lambda\rvert^{2+2\alpha}d\rho<\infty$ for some
  $\alpha\in(\frac m{m+1},1]$ (weaker than $(\rho1)$);
* $(\rho3)$ $\rho$ is not supported on a linear hyperplane; $(\rho2)$, $(\rho4)$ as in NS16 (only quoted);
* **(CM)** there is $C_{CM}<\infty$ with
  $$\sum_{k\in\Z^m}\ \sup_{x\in k+[0,1]^m}\lvert h(x)\rvert^2\ \le\ C_{CM}\,\|h\|_H^2\qquad(h\in H).$$

For a bounded open set $U$ and $g\in C(\bar U')$, $U'\supset\bar U$ (or $g\in C(\R^m)$), $N(g;U)$ is the number of connected
components of $Z(g)=\{g=0\}$ that are contained in $U$. (Whether $Z(g)$ is taken in $\R^m$ or in a compact $D\supset\bar U$ with
$\bar U\subset\operatorname{int}D$ does not matter: a component $C$ of $Z(g)\cap D$ with $C\subset U$ has, by the Šura-Bura
lemma, a clopen neighbourhood in $Z(g)\cap D$ inside $U$, which is then clopen in $Z(g)$, so $C$ is a component of $Z(g)$.)
$\Lambda_t=(-\frac t2,\frac t2)^m$. $S$ is a bounded open convex set with $B(0,r_S)\subset S$; $N_S(R;g)=N(g;RS)$.
Superadditivity: if $U_1,\dots,U_n\subset U$ are disjoint open sets then $N(g;U)\ge\sum_iN(g;U_i)$ (components contained in
different $U_i$ are different).

## 2. Deterministic lemmas: the witness count

**Definition 2.1.** Let $U$ be a bounded open set, $g\in C(\bar U)$, $\mu>0$. A *$\mu$-witness* for $g$ in $U$ is a connected
open set $V$ with $\bar V\subset U$ such that

* (w1) $\lvert g\rvert>\mu$ on $\partial V$;
* (w2) there are $x_+,x_-\in V$ with $g(x_+)>\mu$ and $g(x_-)<-\mu$.

$S^\mu_U(g)$ is the largest $n$ for which there are $n$ pairwise disjoint $\mu$-witnesses for $g$ in $U$ ($0$ if none).

**Lemma 2.2 (finiteness, monotonicity, persistence).** [proved]
(i) $S^\mu_U(g)<\infty$; $S^{\mu'}_U(g)\ge S^\mu_U(g)$ for $\mu'<\mu$.
(ii) If $h\in C(\bar U)$ and $\sup_{\bar U}\lvert h\rvert\le\mu$, then $N(g+h;U)\ge S^\mu_U(g)$. In particular $S^\mu_U(g)\le N(g;U)$.

*Proof.* (ii) Let $V$ be a $\mu$-witness. On $\partial V$, $\lvert g+h\rvert\ge\lvert g\rvert-\mu>0$ by (w1). By (w2),
$(g+h)(x_+)>0>(g+h)(x_-)$; $V$ is open and connected, hence path connected, so $g+h$ vanishes somewhere in $V$. Let $C$ be the
component of $Z(g+h)$ through such a zero. $C$ is connected, meets $V$ and misses $\partial V$, so $C\subset V$ (otherwise $V$
and $\R^m\setminus\bar V$ would disconnect $C$). Thus each witness contains a whole component of $Z(g+h)$, contained in
$V\subset U$; disjoint witnesses give different components. Taking $h=0$ gives $S^\mu_U(g)\le N(g;U)$.
(i) Monotonicity is clear from the definition. Finiteness: let $\omega$ be a modulus of continuity of $g$ on $\bar U$ and
$\delta>0$ with $\omega(\delta)\le\mu$. By (w2) and connectedness every witness $V$ contains a zero $x_V$ of $g$. If
$B(x_V,\delta)\not\subset V$, some $y\in\partial V$ has $\lvert y-x_V\rvert<\delta$, so $\lvert g(y)\rvert\le\omega(\delta)\le\mu$,
contradicting (w1). So disjoint witnesses contain disjoint balls of radius $\delta$, and there are at most
$\operatorname{vol}(U)/(\omega_m\delta^m)$ of them. $\square$

No smoothness and no non-degeneracy of $g$ is needed for persistence; this is what removes the exceptional set of NS09 (see §6).

**Lemma 2.3 (lower semicontinuity).** [proved] $g\mapsto S^\mu_U(g)$ is lower semicontinuous on $C(\bar U)$ with the sup norm;
so is $g\mapsto\min(S^\mu_U(g),M)$, and finite sums of such functions over disjoint $U_j$. In particular these maps are Borel.

*Proof.* For a fixed family $V_1,\dots,V_n$ of disjoint connected open sets with closures in $U$, the set of $g$ for which every
$V_i$ is a $\mu$-witness is open: (w1) says $\min_{\partial V_i}\lvert g\rvert>\mu$ ($\partial V_i$ is compact and non-empty), and
(w2) is an open condition at finitely many points. $\{S^\mu_U\ge n\}$ is the union of these open sets over all families. $\square$

**Lemma 2.4 (recovery).** [proved] Let $U$ be bounded open and $g\in C^1$ on a neighbourhood of $\bar U$. Let
$C_1,\dots,C_n$ be distinct components of $Z(g)$ contained in $U$ with $\nabla g\ne0$ on $C_1\cup\dots\cup C_n$. Then there is
$\mu_0>0$ with $S^\mu_U(g)\ge n$ for $0<\mu<\mu_0$. Consequently, if $\nabla g\ne0$ on $Z(g)\cap U$, then
$S^\mu_U(g)\uparrow N(g;U)$ as $\mu\downarrow0$ (including the value $+\infty$).

*Proof.* Each $C_i$ is compact (closed, inside the bounded $U$). Near each point of $C_i$, $Z(g)$ is a connected $C^1$ graph,
hence contained in $C_i$; by compactness there is $d>0$ such that the closed $d$-neighbourhoods $C_{i,d}$ are contained in $U$,
pairwise disjoint, satisfy $Z(g)\cap C_{i,d}=C_i$, and $\nabla g\ne0$ on $C_{i,d}$. (If $x_k\in Z(g)\setminus C_i$ with
$\operatorname{dist}(x_k,C_i)\to0$, a subsequence converges to $x\in C_i$, and near $x$ the zero set lies in $C_i$, a
contradiction.) Put $2\mu_0=\min_i\min\{\lvert g(y)\rvert:\operatorname{dist}(y,C_i)=d\}>0$ and let $V_i$ be the component
containing $C_i$ of the open set $\{y:\operatorname{dist}(y,C_i)<d,\ \lvert g(y)\rvert<2\mu_0\}$. Boundary points of $V_i$ either
have distance $d$ from $C_i$ (then $\lvert g\rvert\ge2\mu_0$) or satisfy $\lvert g\rvert=2\mu_0$; so (w1) holds for every
$\mu<2\mu_0$. The maximum of $g$ over the compact $\bar V_i$ is attained at some $z$; $z\notin V_i$ because $\nabla g(z)\ne0$
there would contradict an interior maximum; so $z\in\partial V_i$ and $g(z)\ge0$ (as $g=0$ on $C_i\subset V_i$), whence
$g(z)\ge2\mu_0$ and $\sup_{V_i}g=\max_{\bar V_i}g\ge2\mu_0>\mu$. Likewise $\inf_{V_i}g\le-2\mu_0<-\mu$: (w2) holds. The $V_i$ are
disjoint with closures in $C_{i,d}\subset U$. With Lemma 2.2, $S^\mu_U(g)\le N(g;U)$ and monotonicity give the last claim. $\square$

## 3. Probabilistic lemmas

**Lemma 3.1 (regularity at a fixed level).** [proved] Assume $(\rho1')$ and $(\rho3)$. Then $F$ has a $C^1$ version whose
gradient is locally $\beta$-Hölder for every $\beta<\alpha$, and for every fixed $\ell\in\R$, almost surely there is no
$x\in\R^m$ with $F(x)=\ell$ and $\nabla F(x)=0$.

*Proof.* $\E\lvert\partial_jF(x)-\partial_jF(y)\rvert^2=2\int\lambda_j^2(1-\cos\lambda\cdot(x-y))\,d\rho\le
C\lvert x-y\rvert^{2\alpha}\int\lvert\lambda\rvert^{2+2\alpha}d\rho$ (use $1-\cos t\le2\lvert t\rvert^{2\alpha}$); Gaussian
moments and Kolmogorov–Chentsov give a $C^{1}$ version with locally $\beta$-Hölder gradient, $\beta<\alpha$ (NS16 §1.1.1 and
Appendix A state the case $(\rho1)$, "$F\in C^{2-}$"). Fix $\beta\in(\frac m{m+1},\alpha)$. $G=(F-\ell,\nabla F)$ is locally
$\beta$-Hölder. $G(x)$ is Gaussian with $F(x)$ independent of $\nabla F(x)$ ($\E F(x)\partial_jF(x)=-\partial_jK(0)=0$ since
$K$ is even), $\operatorname{Var}F(x)=\rho(\R^m)>0$ and $\operatorname{Cov}\nabla F(x)=\int\lambda\lambda^{\mathsf T}d\rho$
positive definite by $(\rho3)$; so $G(x)$ has a density bounded by some $p_*$, uniformly in $x$. Fix a unit cube $D$ and
$L<\infty$; split $D$ into $\delta^{-m}$ cubes of side $\delta$ with centres $x_i$. On the event that the Hölder constant of $G$
on $D$ is at most $L$, a zero of $G$ in the $i$-th cube forces $\lvert G(x_i)\rvert\le L(\sqrt m\delta)^\beta$, which has
probability at most $C p_*L^{m+1}\delta^{\beta(m+1)}$. Summing, the probability of a zero in $D$ together with Hölder constant
$\le L$ is $\le Cp_*L^{m+1}\delta^{\beta(m+1)-m}\to0$ ($\delta\to0$). Let $L\to\infty$ and take a countable union of cubes. $\square$

**Lemma 3.2 (measurability).** [proved] Under $(\rho1')$, $(\rho3)$, for every bounded open $U$ and $\ell$,
$N(F-\ell;U)=\lim_{\mu\downarrow0}S^\mu_U(F-\ell)$ almost surely; each $S^\mu_U(F-\ell)$ is a random variable (Lemma 2.3), so
$N(F-\ell;U)$ is measurable for the completed σ-field. Without $(\rho1')$, $(\rho3)$ we use outer probability $\P^*$.

*Proof.* Lemmas 3.1 and 2.4. $\square$

**Lemma 3.3 (Gaussian isoperimetry in the Cameron–Martin space).** [proved; standard results cited] Let $D$ be a closed cube,
$X=C(D)$ (separable Banach), $\gamma$ the law of $F|_D$. Then $\gamma$ is a centred Gaussian Radon measure, its Cameron–Martin
space is $H_D=\{h|_D:h\in H\}$ with $\|h|_D\|_{H_D}=\min\{\|\tilde h\|_H:\tilde h|_D=h|_D\}$ (restriction of an RKHS,
Aronszajn 1950, §I.5), and for every Borel $A\subset X$ and $r\ge0$
$$\gamma_*(A+rU_{H_D})\ \ge\ \Phi\bigl(\Phi^{-1}(\gamma(A))+r\bigr),$$
$U_{H_D}$ the closed unit ball of $H_D$, $\Phi$ the standard normal distribution function (Borell, Invent. Math. 30 (1975)
207–216; Sudakov–Tsirelson, Zap. Nauchn. Sem. LOMI 41 (1974) 14–24; in this form Bogachev 1998, Theorem 4.3.3, as quoted in
Lakshmi Priya arXiv:2012.10302, §3, subsection "Isoperimetric inequality and the concentration result" (her numbering of that
Result was not checked), whose appendix also identifies the Cameron–Martin space of a
stationary process on a square). In particular, if $\gamma(A)\ge p_0$ and $r\ge a_0:=-\Phi^{-1}(p_0)$, then
$1-\gamma_*(A+rU_{H_D})\le\bar\Phi(r-a_0)\le\frac12e^{-(r-a_0)^2/2}$.

**Lemma 3.4 (the constants).** [proved; the last sentence cites NS16] Put
$\nu(\ell)=\sup_{t>0}t^{-m}\E N(F-\ell;\Lambda_t)$ and $\nu^\sharp(\ell)=\sup_{t>0,\mu>0}t^{-m}\E S^\mu_{\Lambda_t}(F-\ell)$, both in
$[0,\infty]$. (i) $\nu(\ell)=\lim_{t\to\infty}t^{-m}\E N(F-\ell;\Lambda_t)$, and the same for $\E S^\mu_{\Lambda_t}$ at fixed $\mu$.
(ii) $\nu^\sharp(\ell)\le\nu(\ell)$, with equality under $(\rho1')$, $(\rho3)$. (iii) Under $(\rho1)$–$(\rho3)$, $\nu(0)$ is the
Nazarov–Sodin constant of $F$.

*Proof.* (i) For $t'\ge t$, $\Lambda_{t'}$ contains $\lfloor t'/t\rfloor^m$ disjoint translates of $\Lambda_t$; superadditivity
(also for $S^\mu$: witnesses in disjoint subcubes are witnesses in the big cube) and stationarity give
$\E N(F-\ell;\Lambda_{t'})\ge\lfloor t'/t\rfloor^m\E N(F-\ell;\Lambda_t)$, so $\liminf_{t'}\ge$ every $t^{-m}\E N(\Lambda_t)$, i.e.
$\liminf\ge\sup\ge\limsup$. (ii) $S^\mu\le N$; equality by Lemma 3.2 and monotone convergence in $\mu$. (iii) The
integral-geometric sandwich of NS16 (Lemma 1 there) applied to cubes instead of balls gives, for $0<r<t/2$,
$(t-2r)^m\E N(B_r)/\operatorname{vol}B_r\le\E N(\Lambda_t)\le(t+2r)^m\E N^*(B_r)/\operatorname{vol}B_r$ ($N^*$ counts components
meeting the ball); NS16 (Theorem 1 and its proof) show that both ratios tend to $\nu_{NS}$ as $r\to\infty$. (Item (11) records the
same identification.) $\square$

## 4. Theorem 1 (the criterion)

**Theorem 1.** [proved] Let $F$ be a centred stationary Gaussian field on $\R^m$, $m\ge1$, with continuous paths, satisfying
(CM). Fix $\ell\in\R$ and a bounded open convex $S\ni0$. For every real $\kappa<\nu^\sharp(\ell)$ there are
$c=c(\kappa,\ell,F)>0$, not depending on $S$, and $R_0=R_0(\kappa,\ell,F,S)<\infty$ with
$$\P^*\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\le e^{-c\operatorname{vol}(RS)}\qquad(R\ge R_0).$$
If moreover $(\rho1')$ and $(\rho3)$ hold, the event is measurable and $\nu^\sharp(\ell)=\nu(\ell)$; so for every $\varepsilon>0$
(and $\nu(\ell)<\infty$), $\P\{N_S(R;F-\ell)<(\nu(\ell)-\varepsilon)\operatorname{vol}(RS)\}\le e^{-c\operatorname{vol}(RS)}$ for
$R\ge R_0(\varepsilon,\ell,F,S)$, with $c=c(\varepsilon,\ell,F)$; if $\nu(\ell)=\infty$ the bound holds for every $\kappa$. Under
$(\rho1)$–$(\rho3)$ and $\ell=0$, $\nu(0)=\nu_{NS}$.

No decay of correlations, no law of large numbers, no ergodicity and no positivity of $\nu$ is used. A law of large numbers is
needed only to say that $\nu(\ell)$ is the typical value; positivity only to make the statement non-void.

*Proof.* If $\kappa\le0$ the event is empty. Let $0<\kappa<\nu^\sharp(\ell)$, $g=F-\ell$.

*Step 1 (one cube).* Pick $\eta>0$, $T>0$, $\mu_1>0$ with $T^{-m}\E S^{\mu_1}_{\Lambda_T}(g)>\kappa+2\eta$. Replacing $T$ by
$kT$ (superadditivity, Lemma 3.4(i)) we may take $T\ge1$. By monotone convergence choose $M\in\N$ with
$T^{-m}\E\min(S^{\mu}_{\Lambda_T}(g),M)>\kappa+\eta$, where $\mu=\mu_1$.
(When $(\rho1')$, $(\rho3)$ hold and one starts from $\nu(\ell)$, use Lemma 3.4(ii) to find $T,\mu_1$.)

*Step 2 (tiles and the good set).* Let $Q_j=Tj+(0,T)^m$, $j\in\Z^m$, and $J=J_R=\{j:\bar Q_j\subset RS\}$, $n=\lvert J\rvert$.
Since $(1-\theta)RS+\theta RB(0,r_S)\subset RS$ by convexity, every point $y$ of $(1-\theta)RS$, $\theta=2\sqrt mT/(Rr_S)$,
satisfies $B(y,2\sqrt mT)\subset RS$, so every closed tile containing $y$ lies in $RS$ and is in $J$:
$(1-\theta)^m\operatorname{vol}(RS)\le nT^m\le\operatorname{vol}(RS)$.
Let $D\supset\overline{RS}$ be a closed cube and, for $f\in C(D)$,
$\Sigma(f)=\sum_{j\in J}\min(S^\mu_{Q_j}(f-\ell),M)$; $\Sigma$ is lower semicontinuous (Lemma 2.3) and integer valued, so
$A=\{f\in C(D):\Sigma(f)\ge a\}$, $a=n(\kappa+\frac\eta2)T^m$, is open. By stationarity $\E\Sigma(F)\ge n(\kappa+\eta)T^m$, and
$\Sigma\le nM$; hence (reverse Markov) $\E\Sigma\le a+nM\,\P(\Sigma\ge a)$ gives
$$\P(F|_D\in A)\ \ge\ p_0:=\frac{\eta T^m}{2M}.$$

*Step 3 (persistence on most tiles).* Let $f\in A$ and $h\in H_D$ with $\|h\|_{H_D}\le r$; let $\tilde h\in H$ be the minimal
extension. Every closed unit cube meets at most $3^m$ of the closed tiles $\bar Q_j$ ($T\ge1$), so by (CM)
$\sum_j\sup_{\bar Q_j}\lvert h\rvert^2\le3^mC_{CM}\|\tilde h\|_H^2\le3^mC_{CM}r^2$, and the set $B$ of tiles with
$\sup_{\bar Q_j}\lvert h\rvert>\mu$ has $\lvert B\rvert\le3^mC_{CM}r^2/\mu^2$. By superadditivity and Lemma 2.2(ii),
$$N_S(R;f+h-\ell)\ \ge\sum_{j\in J\setminus B}N(f+h-\ell;Q_j)\ \ge\sum_{j\in J\setminus B}S^\mu_{Q_j}(f-\ell)\ \ge\ a-M\lvert B\rvert .$$
Take $r^2=s^2n$ with $s^2=\eta T^m\mu^2/(4\cdot3^mC_{CM}M)$. Then $M\lvert B\rvert\le n\eta T^m/4$ and
$N_S(R;f+h-\ell)\ge n(\kappa+\frac\eta4)T^m\ge(\kappa+\frac\eta4)(1-\theta)^m\operatorname{vol}(RS)\ge\kappa\operatorname{vol}(RS)$
once $R$ is so large that $(1-\theta)^m\ge\kappa/(\kappa+\frac\eta4)$.

*Step 4 (isoperimetry).* By Step 3 the event $\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}$ is contained in
$\{F|_D\notin A+rU_{H_D}\}$. By Lemma 3.3, its outer probability is at most $\frac12e^{-(r-a_0)^2/2}$ with
$a_0=-\Phi^{-1}(p_0)$. For $R$ large, $r\ge2a_0$ and $(1-\theta)^m\ge\frac12$, so
$(r-a_0)^2/2\ge r^2/8=s^2n/8\ge s^2\operatorname{vol}(RS)/(16T^m)$. Hence the claim with
$$c=\frac{s^2}{16T^m}=\frac{\eta\mu^2}{64\cdot3^mC_{CM}M},$$
which depends on $\kappa,\ell,F$ only (through $\eta,T,\mu,M$), not on $S$; $R_0$ depends on $S$ through $r_S$ and
$\operatorname{vol}(S)$. Measurability and $\nu^\sharp=\nu$ under $(\rho1')$, $(\rho3)$: Lemmas 3.2 and 3.4. $\square$

**Remarks.** (a) The proof is the lower-deviation step of NS09 (§4 there, see §6) with three changes: the exceptional set of
"unstable" functions and the uniform lower continuity lemma (NS09 Lemma 4.1) are replaced by the witness count, which is
persistent by definition (Lemma 2.2) and needs no non-degeneracy; the median is replaced by a set $A$ of probability bounded
below obtained from the mean by reverse Markov; the mean-value inequality for spherical harmonics (NS09 Claim 2.2) is
replaced by (CM). [proved]
(b) The proof gives a scale-dependent version: if on a family of tiles of a domain $\Omega$ one has
$\sum_j\sup_{\bar Q_j}\lvert h\rvert^2\le C(\Omega)\|h\|_H^2$, the bound becomes $e^{-c\,\#\{\text{tiles}\}/C(\Omega)}$. For
spherical harmonics of degree $n$ on $\mathbb S^2$ with tiles of size $1/n$, NS09 Claim 2.2 gives $C\asymp n$ (with the
normalisation $\E\xi_k^2=1/(2n+1)$), so the speed is $n^2/n=n=\dim$, NS09's speed; for monochromatic waves on balls $B(R)$,
Lakshmi Priya's relation $\|h\|^2_{L^2(B(R))}\le CR\|h\|_H^2$ gives the speed $R^2/R=R$, hers. So for eigenfunction ensembles the
lower-tail speeds of NS09, Rozenshein and Lakshmi Priya are exactly what this scheme yields. [proved for the abstract
statement; the two eigenfunction instances are consistency checks, not re-proofs, since the mean bounds per tile for those
ensembles are not redone here]
(c) Constant 1 in front of the exponential (items (1), (11) have 2). [proved]

## 5. Proposition 2 (sufficient and necessary conditions for (CM)) and the verdicts on items (1) and (11)

For a function $q$ and $c>0$ put $q^\sharp_c(x)=\sup_{\lvert y\rvert\le c}\lvert q(x+y)\rvert$. If $q^\sharp_1\in L^1$ then
$q^\sharp_c\in L^1$ for every $c$ (cover $B(0,c)$ by $N(c)$ unit balls $B(z_i,1)$; $q^\sharp_c(x)\le\sum_iq^\sharp_1(x+z_i)$), $q$ is
locally bounded, and $q\in L^1\cap L^\infty\subset L^2$.

**Proposition 2.**
(a) [proved] If $F=q*W$ with $q^\sharp_1\in L^1(\R^m)$, then (CM) holds with $C_{CM}\le\|q\|_1\|q^\sharp_{2\sqrt m}\|_1$.
(b) [proved] If $\rho=p\,d\lambda$ with $\|p\|_W:=\sum_{j\in\Z^m}\operatorname{ess\,sup}_{j+[0,1)^m}p<\infty$ (Wiener amalgam
$W(L^\infty,\ell^1)$), then (CM) holds with $C_{CM}\le C_m\|p\|_W$. In particular (CM) holds if $p(\lambda)\le C(1+\lvert\lambda\rvert)^{-m-\eta}$
for some $\eta>0$, or if $p$ is bounded with compact support.
(c) [proved] Conversely, (CM) implies $\rho=p\,d\lambda$ with $p\le(2\pi)^{-m}C_{CM}$ a.e.
(d) [proved] There is $\rho=p\,d\lambda$ with $0\le p\le1$, $\int\lvert\lambda\rvert^Nd\rho<\infty$ for every $N$, and $(\rho3)$, for
which (CM) fails. So (CM) sits strictly between "bounded spectral density" and the amalgam condition (whether the lower tail at
volume speed holds for such $\rho$ is not decided here).

*Proof.* (a) For $h=q*\Phi$, Cauchy–Schwarz gives $\lvert h(x)\rvert^2\le\|q\|_1\int\lvert q(x-y)\rvert\lvert\Phi(y)\rvert^2dy$.
For $x\in\bar Q_k=k+[0,1]^m$, $\lvert q(x-y)\rvert\le q^\sharp_{\sqrt m}(k-y)$, and for $z\in(k-y)+[0,1]^m$,
$q^\sharp_{\sqrt m}(k-y)\le q^\sharp_{2\sqrt m}(z)$; the unit cubes $(k-y)+[0,1)^m$ are disjoint, so
$\sum_kq^\sharp_{\sqrt m}(k-y)\le\|q^\sharp_{2\sqrt m}\|_1$. Hence
$\sum_k\sup_{\bar Q_k}\lvert h\rvert^2\le\|q\|_1\|q^\sharp_{2\sqrt m}\|_1\|\Phi\|_2^2$; minimise over $\Phi$.

(b) Let $h=h_g$, $P_j=j+[0,1)^m$, $h_j(x)=\int_{P_j}e^{i\lambda\cdot x}g p\,d\lambda=e^{ij\cdot x}u_j(x)$ with
$u_j(x)=\int_{[0,1)^m}e^{i\lambda\cdot x}G_j(\lambda)d\lambda$, $G_j=(gp)(\cdot+j)$. Fix a Schwartz $\varphi$ with
$\hat\varphi=1$ on $[-1,2]^m$; then $u_j=u_j*\varphi$, so as in (a) (with $\varphi$ for $q$, and $\varphi^\sharp$ rapidly decreasing)
$\sum_k\sup_{\bar Q_k}\lvert u_j\rvert^2\le C_m\|u_j\|_2^2=C_m(2\pi)^m\int_{P_j}\lvert g\rvert^2p^2\le
C_m(2\pi)^ms_j\int_{P_j}\lvert g\rvert^2p$, $s_j=\operatorname{ess\,sup}_{P_j}p$ (Plancherel–Pólya). Since
$\sup_{\bar Q_k}\lvert h\rvert\le\sum_j\sup_{\bar Q_k}\lvert h_j\rvert$, Minkowski in $\ell^2(k)$ and Cauchy–Schwarz in $j$ give
$(\sum_k\sup_{\bar Q_k}\lvert h\rvert^2)^{1/2}\le\sum_j(C's_j\int_{P_j}\lvert g\rvert^2p)^{1/2}\le(C'\|p\|_W)^{1/2}\|g\|_{L^2(\rho)}$.
The two special cases have $\|p\|_W<\infty$.

(c) $\int\lvert h\rvert^2dx\le\sum_k\sup_{\bar Q_k}\lvert h\rvert^2\le C_{CM}\|h\|_H^2$. For a bounded symmetric Borel $E$ and
$g=1_E$, $h_g$ is the Fourier transform of the finite measure $1_E\rho$ and lies in $L^2$; a finite measure with
square-integrable Fourier transform is absolutely continuous with an $L^2$ density (Plancherel for tempered distributions). So
$\rho\ll d\lambda$, $\rho=p\,d\lambda$ ($p$ symmetric), and $(2\pi)^m\int_Ep^2\le C_{CM}\int_Ep$ for all such $E$; with
$E=\{p>(2\pi)^{-m}C_{CM}\}\cap B(0,N)$ this forces $\lvert E\rvert=0$.

(d) For $k\ge1$ let $L_k=k$, $r_k=\frac1{10}L_k^{-1}2^{-k/m}$, $c_k=10k^2e_1\in\Z^m$, $E_k^+=\bigcup_{v\in\{0,\dots,L_k-1\}^m}B(c_k+v,r_k)$,
$E_k=E_k^+\cup(-E_k^+)$, $p=\sum_k1_{E_k}$ (disjoint balls, $p\le1$, $\rho(E_k)\asymp2^{-k}$, all moments finite since
$\lvert\lambda\rvert\le20k^2$ on $E_k$). For $g=1_{E_k}$: $h(x)=2\operatorname{Re}\bigl(e^{ic_k\cdot x}D_k(x)b_k(x)\bigr)$ with
$D_k(x)=\sum_ve^{iv\cdot x}$ and $b_k(x)=\int_{B(0,r_k)}e^{i\lambda\cdot x}d\lambda$. At $x\in2\pi\Z^m$ with
$\lvert x\rvert\le1/(10r_k)$, $e^{ic_k\cdot x}=1$, $D_k(x)=L_k^m$ and $\operatorname{Re}b_k(x)\ge\frac12\lvert B(0,r_k)\rvert$, so
$h(x)\ge L_k^m\lvert B(0,r_k)\rvert$. These $\asymp r_k^{-m}$ points lie in different unit cubes, so
$\sum_k\sup\lvert h\rvert^2\gtrsim r_k^{-m}L_k^{2m}r_k^{2m}=L_k^{2m}r_k^m$, while $\|h\|_H^2=\lvert E_k\rvert\asymp L_k^mr_k^m$.
The ratio $\gtrsim L_k^m\to\infty$. $\square$

### 5.1 Comparison with items (1) and (11); verdicts

Item (11) assumes (W1$_m$) $q\in C^3$, $\partial^\alpha q\in L^2$ ($\lvert\alpha\rvert\le3$); (W2$_m$)
$\lvert q(x)\rvert\le A(1+\lvert x\rvert)^{-\beta}$, $\beta>m$; (W3) $q\not\equiv0$; item (1) is the case $m=2$. Then:

* (W2$_m$) gives $q^\sharp_1(x)\le2^\beta A(1+\lvert x\rvert)^{-\beta}\in L^1$, hence (CM) by Proposition 2(a). [proved]
* (W1$_m$) gives $\int\lvert\lambda\rvert^4\lvert\hat q\rvert^2d\lambda<\infty$, i.e. $(\rho1)\Rightarrow(\rho1')$. [proved]
* (W3) and $q\in L^1$ give $\hat q$ continuous and $\not\equiv0$, so $\lvert\hat q\rvert^2>0$ on an open set: $(\rho3)$. [proved]
* $\nu(\ell)$ of item (11) is $\lim_t t^{-m}\E N(F-\ell;\Lambda_t)=\sup_t$, the same as in Lemma 3.4; item (1) uses
  $\nu=\nu_{NS}=\nu(0)$. The sets $S$ are the same (bounded open convex, $0\in S$).
* Smoothness, and what it is needed for. Theorem 1 itself needs only continuous paths and (CM), if stated with outer probability
  and $\nu^\sharp(\ell)$. $(\rho1')$ and $(\rho3)$ (via the Hölder Bulinskaya Lemma 3.1) make the count measurable and give
  $\nu^\sharp=\nu$. The identification $\nu(0)=\nu_{NS}$ and the law of large numbers of NS16 use $(\rho1)$–$(\rho3)$ (and $(\rho2)$,
  ergodicity, for the almost-sure form); $\nu(\ell)<\infty$ uses NS16's moment bound for critical points under $(\rho1)$; positivity
  uses $(\rho4)$; McAuley's almost-sure law at level $\ell$ needs the $C^5$ hypothesis recorded in item (11). None of these enters
  the tail bound itself. [proved, as a bookkeeping statement about the proofs above]

**Verdict V1/V11.** [proved] Theorem 1 with Proposition 2(a) gives, for every $q$ satisfying (W1$_m$)–(W3), every level $\ell$,
every $\varepsilon>0$ and every bounded open convex $S\ni0$:
$\P\{N_S(R;F-\ell)<(\nu(\ell)-\varepsilon)\operatorname{vol}(RS)\}\le e^{-c\operatorname{vol}(RS)}$ for $R\ge R_0$, with
$c=c(\varepsilon,\ell,q)$ independent of $S$ and $R_0=R_0(\varepsilon,\ell,q,S)$, i.e. the displayed inequality of item (11) and
(at $m=2$, $\ell=0$) of item (1), with prefactor $1$ instead of $2$. So the lower-tail inequalities of (1) and (11) are
**reproved completely**, by a shorter argument (no finite-range truncation, no Hoeffding over residue classes, no Borell–TIS
count of bad tiles, no Morrey inequality, no stability lemma along gradient lines; the decay hypothesis enters only through
$q^\sharp\in L^1$), and under weaker hypotheses: (W2$_m$) can be replaced by $q^\sharp_1\in L^1$ (e.g.
$\lvert q(x)\rvert\le(1+\lvert x\rvert)^{-m}\log^{-2}(2+\lvert x\rvert)$, which fails (W2$_m$) for every $\beta>m$), or by a spectral
density in $W(L^\infty,\ell^1)$ with no kernel decay at all (e.g. the band-limited fields with $p=1_{\{\alpha\le\lvert\lambda\rvert\le1\}}$,
$\alpha<1$, whose covariances decay like $\lvert x\rvert^{-(m+1)/2}$); and (W1$_m$) by $(\rho1')$.

Not reproved by Theorem 1: $0<\nu(\ell)<\infty$ (item (11), via NS16's Lemmas 10 and 11 at level $\ell$); the identification with
McAuley's a.s. law of large numbers; the sharpness of $\beta>m$ (but see Theorem 4(a) below, which reproduces the two persistence
bounds of item (11) by the same argument); the optimality of the speed for the Bargmann–Fock field. The $L^1$ law of large numbers of (11) does follow
from Theorem 1 once $\nu(\ell)<\infty$ is known: with $X_t=N(F-\ell;\Lambda_t)/t^m$, $\E X_t\to\nu(\ell)$ (Lemma 3.4(i)) and
$\E(X_t-\nu)^-\le\varepsilon+\nu\P\{X_t<\nu-\varepsilon\}\to0$, so $\E\lvert X_t-\nu\rvert\to0$. [proved]

## 6. Literature (task 5): is the lower-deviation half of NS09 for non-eigenfunction fields in print?

### 6.1 What NS09 actually does (read in full, §4 of arXiv v1, numbering checked by compiling)

NS09 prove two-sided concentration of $N(f_n)/n^2$ around its median $a_n$ for random spherical harmonics. The engine is
**Lemma 4.1**: for every $\varepsilon$ there are $\rho>0$ and an *exceptional set* $E\subset\mathcal H_n$ with
$\P(E)\le C(\varepsilon)e^{-c(\varepsilon)n}$ such that $N(f+g)\ge N(f)-\varepsilon n^2$ for all $f\notin E$ and
$\|g\|\le\rho$. The lower deviation is then one line: for $G=\{N<(a_n-\varepsilon)n^2\}$,
"$G_{+\rho}\subset\{N<a_nn^2\}\cup E$", so $\P(G_{+\rho})<\frac34$ and Lévy's concentration (Claim 2.11, from
Sudakov–Tsirelson and Borell) gives $\P(G)\le2e^{-c\rho^2n}$. The proof of Lemma 4.1 uses, besides the stability Claim 4.2 /
Corollary 4.3 (a general statement for $C^1$ functions on a disc): the mean-value inequality Claim 2.2 (a band-limitation
property); the length estimate Claim 2.3 (to discard components of diameter $>R/n$) and the area (Faber–Krahn) estimate Claim 2.4
(to bound the number of small components per disc), which use that $f$ is an eigenfunction; and, to show that $E$ is exponentially
rare, Claims 2.10 (concentration of the norm) and 2.12 (independence of $f$ and $\nabla f$) with a *second* application of Lévy's
concentration (§4.2, "Unstable spherical harmonics are exponentially rare"). So in NS09 the lower-deviation step is **not** free
of eigenfunction input: it goes through Lemma 4.1, i.e. through the exceptional set and the control of small components. NS09's introduction says that the tools
"may work in a more general setting of random functions of several real variables" (end of §1), without a statement.

Theorem 1 keeps Claim 2.11 (in the Cameron–Martin form), replaces Claim 2.2 by its summed form (CM), replaces Corollary 4.3 by
the persistence of witnesses (Lemma 2.2, which needs no gradient bound), and removes the exceptional set, the length estimate and
the area estimate altogether, by (i) truncating the count per tile at $M$ and (ii) taking as the "good set" the event that the
truncated witness count is large, whose probability is bounded below by reverse Markov from the mean. These two devices are
elementary; they are exactly what removes the "small components" obstacle for the lower tail. [proved, by reading and §4]

### 6.2 The record, source by source

* **NS16**, §1.6.3 (quoted verbatim in the sheet): exponential concentration could not be proved for the other ensembles; "the
  difficulty is caused by the small components, which do not exist when $f_L$ is an eigenfunction"; open even for $m=1$. No
  distinction between the tails.
* **Sodin, *Lectures on random nodal portraits*** (notes of a mini-course at the St. Petersburg Summer School in Probability and
  Statistical Physics, June 2012; PDF from the author's page): Theorem 6 is
  NS09; Lemma 15 is NS09's Lemma 4.1 ("uniform lower semi-continuity of $N(f_n)/n^2$ outside a small exceptional set"), the lower
  deviation is deduced from it exactly as in NS09; Lemma 19 is the rarity of exceptional harmonics. **Question 7**: "Is it
  possible to extend the exponential concentration result to random functions that do not solve the Helmholtz equation? This
  question is open even in the one-dimensional case, that is, for zero crossings of sufficiently smooth Gaussian stationary
  processes on $\R^1$ ... The principal obstacle are small nodal domains." No remark that the lower tail is easier.
* **Rozenshein**, arXiv:1604.00638 (arithmetic random waves on $\mathbb T^d$): NS09's scheme for eigenfunctions, with the
  isoperimetric proposition and an exceptional set ($\P(F\setminus E)\le Ce^{-c\rho^2\dim}$ in the source).
* **Lakshmi Priya**, arXiv:2012.10302 (only v1 on arXiv; published AIHP 2026, not re-checked): a common theorem for Gaussian
  fields satisfying $\Delta_{g_n}F_n+F_n=0$ (her assumption A2), via an abstract concentration lemma ("essentially the argument
  following Lemma 4.1 in [NS]") that again requires uniform lower semicontinuity off an exceptional set, Bogachev's Theorem 4.3.3,
  and a Cameron–Martin vs. $L^2(B(R))$ relation ($\|h\|^2_{L^2(B(R))}\le CR\|h\|^2_{\mathcal H}$ for the plane wave). Her §2
  explains that the obstacle is semi-locality (nodal length bounds), which she obtains probabilistically for eigenfunctions. No
  statement for non-eigenfunction fields; no remark on the lower tail alone. Her other arXiv papers (2012.10857 overcrowding,
  2303.14808 with N. and O. Feldheim, 2303.07165 harmonic functions) are not about lower concentration of component counts in
  $m\ge2$. A thesis was not found by these searches (not checked further).
* **Rivera–Vanneuville**, arXiv:1711.05009 (RV19), Theorem 1.4: lower concentration for planar fields with
  $\lvert\kappa(x)\rvert\le Ce^{-c\lvert x\rvert^2}$ at speed $s$ (side length), and polynomial speed for power decay $\alpha>4$,
  via quasi-independence; for Kostlan polynomials the concentration "is not known (neither from below nor from above)", and they
  "hope that the proof of Theorem 1.4 can be adapted" to the lower tail. No isoperimetric argument.
* **Beliaev–Muirhead–Rivera**, arXiv:1811.08169 (BMR20), Corollary 1.6 (Euclidean: $s^{2d-\alpha+\delta}$ for power decay,
  $\exp(-\gamma s^{d\alpha/(d+\alpha)})$ for stretched-exponential decay) and the Kostlan corollary (speed $n^{d/(d+2)}$; Corollary
  2.18 of arXiv v3 per the sheet); "our proof ... essentially follows the proof of [RV19, Theorem 1.4]". The only Cameron–Martin
  remark concerns approximations of the field in the proof of their covariance formula.
* **Beliaev–Muirhead–Wigman**, arXiv:1901.09000 (BMW19): Definition of the *nodal lower concentration property*,
  $\P(\mathcal N(F;R)/\operatorname{vol}B(R)<c_{NS}-\epsilon)=o(R^{-d})$ (eq. (1.11) in the source), which "quantifies the decay of
  the lower tail"; known under covariance decay $r_F(x)\le\lvert x\rvert^{-3d-\delta}$ [RV19, BMR20]; "it is plausible that all
  Gaussian fields satisfying $(\rho1)$–$(\rho4)$ satisfy the nodal lower concentration property"; and for band-limited ensembles
  (spectral window $[\alpha T,T]$, limit spectral measure the annulus $\alpha\le\lvert y\rvert\le1$): "it is not known ... whether the
  nodal lower concentration property (1.11) holds. We believe that the nodal lower concentration property should hold for both $F$
  and $\{\Phi_T\}_T$ for all $\alpha\in[0,1]$, in all dimensions $d\ge2$". (Supplied by the coordinator from the hostile audit of
  the trig target; checked here against the source.) This shows that the field did not regard even a polynomial lower tail for
  these ensembles as easy.
* **McAuley**, arXiv:2601.04002 (v2), introduction: [NS09] and [pri20] "rely heavily on specific properties of Laplace
  eigenfunctions. For general Gaussian fields, somewhat weaker lower concentration bounds were proven [rv19, bmr20]", with the
  speeds $O(R^{2d-\beta+\delta})$ and $O(\exp(-c'R^{d\alpha/(d+\alpha)}))$.
* **Wigman's survey**, arXiv:2206.10020 (v3): no discussion of exponential or lower concentration of component counts (searched
  for "concentrat", "isoperim", "Cameron", "Borell", "Tsirelson").
* **Basu–Dembo–Feldheim–Zeitouni**, arXiv:1709.06760 (BDFZ20), **Proposition 1.3** ($m=1$): if $X$ has absolutely continuous
  paths and a **bounded, continuous spectral density** $p$ with $\int\lambda^2p<\infty$, then
  $\P(N_X([0,T])-\alpha T\le-\eta T)\le Ce^{-c(\eta)T}$. Proof: zeros dominate sign changes of a lattice average, and Theorem 1.4
  (sign changes of a stationary sequence with continuous spectral density) by an $m$-dependent Fejér approximation, Hoeffding,
  and an exponential moment of $\sum\lvert Z_k\rvert$; no isoperimetry. So **for $m=1$, $\ell=0$ the volume-speed lower tail under a
  bounded (continuous) spectral density is KNOWN** (the sheet's "$m=1$: solved" entry already says the lower tail holds under
  weaker assumptions). Feldheim–Feldheim–Lakshmi Priya (arXiv:2303.14808) study undercrowding for $m=1$ with spectral measure on
  $\pm[B,A]$ (a transition to Gaussian decay below $\eta=B/\pi$), not the general lower tail in $m\ge2$.
* Others citing NS09 and screened (titles/abstracts): Nguyen arXiv:2008.04111 (intersections of toral eigenfunctions with a curve),
  Nguyen–Zeitouni arXiv:1912.12051 ($m=1$ trigonometric), Rivera arXiv:1602.08324 (hole probability, cut-off GFF), real-root
  papers for random polynomials ($m=1$), Sartori-type and chaos papers; none states a lower-tail bound at volume speed for a
  non-eigenfunction field in $m\ge2$, and none observes that the lower-deviation step of NS09 survives without the exceptional set.

Searches done (07:20–08:00 PT): arXiv API `all:"lower concentration" AND all:nodal` (only RV19), `abs:"Cameron-Martin" AND
abs:nodal` (none), `all:"Cameron-Martin" AND all:"nodal domains"` (none), `all:isoperimetric AND all:nodal` (only spectral-geometry
papers), `all:Kostlan AND all:"lower tail"` (none), `all:"nodal lower concentration"` (none), author queries "Priya M E" /
"Lakshmi Priya"; Semantic Scholar: all 234 works citing NS09 screened by title and
abstract for concentrat|lower tail|large deviation|isoperim|Cameron|undercrowd|deviation (22 hits, listed in the log above, none
relevant beyond those discussed); the 18 works citing BDFZ20 (same screen; only $m=1$ polynomial results, BMR20, FFP23, Nguyen,
Nguyen–Zeitouni); works citing BMW19 (only 2 returned). OpenAlex was rate-limited today and was not used; the trig-lower-tail blind
reports an OpenAlex screen of the 164 works citing NS16 with the same outcome (not repeated here).

### 6.3 Verdict (literature)

* **KNOWN**: (i) the lower-deviation *step* itself (isoperimetry + persistence), in NS09 §4 (Lemma 4.1 and the two lines after
  it), Sodin's notes (Lemma 15 and the proof of Theorem 6), Rozenshein, Lakshmi Priya — always for eigenfunction ensembles and
  always through an exceptional set; (ii) for $m=1$, $\ell=0$: the volume-speed lower tail under a bounded continuous spectral
  density, BDFZ20 Proposition 1.3 (different proof); (iii) the stability of components under sup-small perturbations away from
  near-critical points, NS09 Claim 4.2 / Corollary 4.3 (the paper of item (1) already credits its Lemma as a localized form of it).
* **NEW AS FAR AS WE CAN TELL**: that the lower-deviation step works for **non-eigenfunction** fields in every dimension, with no
  exceptional set and no decay of correlations, once the count is replaced by the truncated witness count and the median by a
  reverse-Markov set (Theorem 1), together with the Cameron–Martin criterion (CM) and Proposition 2; its application to Kostlan's
  ensemble (Theorem 3, a short proof of the result of item (8)) and to the band-limited limit fields of BMW19 (Remark 7.4); and the
  converse direction (Theorem 4(b), conditional; Theorem 4(a) is the argument of item (11)'s sharpness). The ingredients are all
  classical; the novelty is the observation. None of the sources above makes it, and several of them (NS16 §1.6.3, Sodin's
  Question 7, RV19, BMW19, McAuley) list the lower tail for non-eigenfunction fields as open, or as known only at weaker speeds.
* Consequence for the sheet: the recorded results (1), (8), (11) keep "new as far as we can tell"; their credit lines should add that
  the lower tail also follows from the lower-deviation half of NS09 (§9). Item (13) already says so.

## 7. Theorem 3: Kostlan's ensemble on $\mathbb S^m$, every $m\ge1$ (task 3)

$f_n(x)=\sum_{\lvert\alpha\rvert=n}\xi_\alpha\sqrt{n!/\alpha!}\,x^\alpha$ on $\mathbb S^m\subset\R^{m+1}$, $\xi_\alpha$ i.i.d. $N(0,1)$, so
$\E f_n(x)f_n(y)=(x\cdot y)^n$. Its Cameron–Martin space is the space $\mathcal H_n$ of real homogeneous polynomials of degree $n$
with the Bombieri norm $\|P\|_B^2=\sum_\alpha a_\alpha^2\,\alpha!/n!$ for $P=\sum a_\alpha x^\alpha$ (the $\sqrt{n!/\alpha!}\,x^\alpha$ are
orthonormal); $f_n$ is the standard Gaussian vector of $(\mathcal H_n,\|\cdot\|_B)\cong\R^{D_n}$. With $\gamma_{\C}$ the standard
complex Gaussian measure $\pi^{-m-1}e^{-\lvert z\rvert^2}dA(z)$ on $\C^{m+1}$ one has $\int\lvert z^\alpha\rvert^2d\gamma_\C=\alpha!$ and
orthogonality of monomials, hence $\|P\|_B^2=\frac1{n!}\int_{\C^{m+1}}\lvert P\rvert^2d\gamma_\C$. Write
$\mu_P(E)=\frac1{n!}\int_E\lvert P\rvert^2d\gamma_\C$, a measure of total mass $\|P\|_B^2$. Distances on $\mathbb S^m$ are geodesic,
$B(x,s)$ is a geodesic ball.

**Lemma K (uniform (CM) on cells of size $n^{-1/2}$).** [proved] Let $0<\rho'\le\rho$, $n\ge1$, and let $C_j\subset\mathbb S^m$ be sets
with $C_j\subset\bar B(x_j,\rho/\sqrt n)$ such that the balls $B(x_j,\rho'/\sqrt n)$ are pairwise disjoint. Then for every
$P\in\mathcal H_n$
$$\sum_j\sup_{C_j}\lvert P\rvert^2\ \le\ K\,\|P\|_B^2,\qquad K=e^2(m+1)!\,N_0,\quad N_0=2\bigl(\tfrac\pi2\bigr)^{m-1}\Bigl(\frac{\pi(1+\rho)+\rho'}{\rho'}\Bigr)^m,$$
with $K$ independent of $n$.

*Proof.* (i) Sub-mean value in Fock space: for $G$ entire on $\C^{m+1}$ and $w\in\C^{m+1}$, $H(z)=G(z)e^{-z\cdot\bar w+\lvert w\rvert^2/2}$ is
entire and $\lvert H(z)\rvert^2=\lvert G(z)\rvert^2e^{-\lvert z\rvert^2}e^{\lvert z-w\rvert^2}$; the mean-value inequality for the
subharmonic $\lvert H\rvert^2$ on the unit ball $B(w,1)\subset\C^{m+1}\cong\R^{2m+2}$ (volume $\pi^{m+1}/(m+1)!$) gives
$\lvert G(w)\rvert^2e^{-\lvert w\rvert^2}\le\frac{e\,(m+1)!}{\pi^{m+1}}\int_{B(w,1)}\lvert G\rvert^2e^{-\lvert z\rvert^2}dA$.
(ii) For $x\in\mathbb S^m$ and $w=\sqrt n\,e^{i\varphi}x$, homogeneity gives $\lvert P(w)\rvert^2e^{-\lvert w\rvert^2}=n^ne^{-n}\lvert P(x)\rvert^2$.
Average (i) over $\varphi\in[0,2\pi)$: a fixed $z$ lies in $B(\sqrt ne^{i\varphi}x,1)$ only for $\varphi$ in an arc of length
$\le4\arcsin(1/\sqrt n)\le2\pi/\sqrt n$ (two such $\varphi$ satisfy $2\sqrt n\lvert\sin\frac{\varphi_1-\varphi_2}2\rvert<2$). With
$n^{-n}e^n\le e\sqrt n/n!$ (Stirling, $n!\le e\,n^{n+1/2}e^{-n}$) this gives
$$\lvert P(x)\rvert^2\le e^2(m+1)!\ \mu_P(\mathcal T(x)),\qquad\mathcal T(x)=\bigcup_\varphi B(\sqrt ne^{i\varphi}x,1).$$
(iii) Hence $\sup_{C_j}\lvert P\rvert^2\le e^2(m+1)!\,\mu_P(\mathcal T(C_j))$, $\mathcal T(C_j)=\bigcup_{x\in C_j}\mathcal T(x)$, and it suffices
that every $z$ lies in at most $N_0$ of the sets $\mathcal T(C_j)$. If $z\in\mathcal T(C_j)\cap\mathcal T(C_k)$, there are $x\in C_j$,
$y\in C_k$, $\theta$ with $\lvert x-e^{i\theta}y\rvert<2/\sqrt n$, i.e. $2-2\cos\theta\,(x\cdot y)<4/n$, so $\lvert x\cdot y\rvert>1-2/n$
and $\min(\lvert x-y\rvert,\lvert x+y\rvert)<2/\sqrt n$; then $x_k$ is within chordal distance $(2+2\rho)/\sqrt n$, hence geodesic
distance $\pi(1+\rho)/\sqrt n$, of $x_j$ or of $-x_j$. Fix $j_0$ with $z\in\mathcal T(C_{j_0})$; the disjoint balls
$B(x_k,\rho'/\sqrt n)$ of all $k$ with $z\in\mathcal T(C_k)$ lie in $B(\pm x_{j_0},(\pi(1+\rho)+\rho')/\sqrt n)$, and
$(\frac2\pi)^{m-1}\frac{s^m}m\le\frac{\operatorname{vol}B(x,s)}{\lvert\mathbb S^{m-1}\rvert}\le\frac{s^m}m$ ($s\le\pi$) bounds their number by
$N_0$. $\square$

(The antipodal pairing is forced: $\mathcal T(x)=\mathcal T(-x)$ since $-x=e^{i\pi}x$, matching $P(-x)=(-1)^nP(x)$.)

*Numerical sanity check* [numerical] (`code_A/lemmaK_check.py`, evidence only, exact rational arithmetic for the norm): for $m=1$ the
polynomial $P=(x_0^2+x_1^2)^{n/2}$ equals $1$ on $\mathbb S^1$, so the sum over $\approx2\pi\sqrt n$ unit cells of $\sup\lvert P\rvert^2$ is
$\approx2\pi\sqrt n$; its Bombieri norm is $\|P\|_B^2=5.09,\ 10.07,\ 20.07,\ 40.12$ for $n=16,64,256,1024$ ($\approx\sqrt{\pi n/2}$), so the
ratio tends to $\approx5.01$: bounded, as Lemma K requires, and not small, so the $n$-independence in Lemma K cannot be improved to
decay. For random Kostlan polynomials the ratio is much smaller ($\le0.59$ at $n=256$ in three samples).

**Theorem 3.** [proved] Let $m\ge1$, $\ell\in\R$, $U\subset\mathbb S^m$ open and non-empty, and let $\nu_{BF}(\ell)$ be the constant
$\nu(\ell)$ of Lemma 3.4 for the Bargmann–Fock field $F_{BF}$ on $\R^m$ (covariance $e^{-\lvert x-y\rvert^2/2}$; $\nu_{BF}(0)$ is its
Nazarov–Sodin constant). For every $\kappa<\nu_{BF}(\ell)$ there are $c=c(\kappa,\ell,m)>0$ and $n_0=n_0(\kappa,\ell,m,U)$ with
$$\P\{N(f_n-\ell;U)<\kappa\operatorname{vol}(U)\,n^{m/2}\}\ \le\ e^{-c\operatorname{vol}(U)n^{m/2}}\qquad(n\ge n_0),$$
where $N(f_n-\ell;U)$ counts the components of $\{f_n=\ell\}\subset\mathbb S^m$ contained in $U$ (a random variable: for each $n$,
$f_n(x)\sim N(0,1)$ is independent of $\nabla_{\mathbb S^m}f_n(x)\sim N(0,nI_m)$, so Bulinskaya's lemma excludes critical points on
$\{f_n=\ell\}$ a.s., and Lemmas 2.3–2.4 apply on the sphere).

*Proof.* We may take $\kappa>0$. Everything in §2 is local and holds verbatim for open subsets of $\mathbb S^m$.

*Step 1 (the Bargmann–Fock target).* $F_{BF}$ satisfies $(\rho1')$ and $(\rho3)$, so $\nu^\sharp=\nu$ (Lemma 3.4). Choose $\eta>0$ with
$\kappa+4\eta<\nu_{BF}(\ell)$, then $T_0\ge1$, $\mu>0$, $M$ with $\E\min(S^\mu_{\Lambda_{T_0}}(F_{BF}-\ell),M)>(\kappa+3\eta)T_0^m$, and
$T=(1+\theta)T_0$ with $\theta>0$ so small that $(\kappa+3\eta)T_0^m\ge(\kappa+2\eta)T^m$. These depend only on $\kappa,\ell,m$.

*Step 2 (local limit).* For $x\in\mathbb S^m$ and an orthonormal frame $E$ of $T_x\mathbb S^m$ put
$g_{n}^{x,E}(u)=f_n(\exp_x(Eu/\sqrt n))$, $u\in\bar\Lambda_{T_0}$. By rotation invariance its law does not depend on $(x,E)$. Its
covariance is $\cos(d_n(u,v))^n$ with $d_n(u,v)=\frac{\lvert u-v\rvert}{\sqrt n}(1+O(T_0^2/n))$, which tends to
$e^{-\lvert u-v\rvert^2/2}$ uniformly on $\bar\Lambda_{T_0}^2$; and $\E\lvert g_n(u)-g_n(v)\rvert^2=2(1-\cos^nd_n)\le2n(1-\cos d_n)\le
nd_n^2\le C\lvert u-v\rvert^2$, so by Gaussian moments and Kolmogorov's criterion the laws are tight in $C(\bar\Lambda_{T_0})$, and
$g_n\to F_{BF}$ in law there. The functional $\min(S^\mu_{\Lambda_{T_0}}(\cdot-\ell),M)$ is bounded and lower semicontinuous
(Lemma 2.3), so by the portmanteau theorem there is $n_1$ with $\E\min(S^\mu_{\Lambda_{T_0}}(g_n-\ell),M)\ge(\kappa+2\eta)T^m$ for
$n\ge n_1$.

*Step 3 (cells).* Let $\eta_3>0$ with $(\kappa+\eta/2)(1-\eta_3)^2\ge\kappa$, and $s_*\in(0,1]$ with $\sqrt mT\,s_*^2\le\theta T_0/4$. By the Vitali covering theorem (for the doubling measure $\operatorname{vol}$ on $\mathbb S^m$) there are finitely many
pairwise disjoint closed balls $\bar B(y_i,s_i)\subset U$, $s_i\le s_*$, with $\sum_i\operatorname{vol}B(y_i,s_i)\ge(1-\eta_3)\operatorname{vol}(U)$.
In the normal chart $\exp_{y_i}$ take the cells $Q=\exp_{y_i}(w_k+\Lambda_T/\sqrt n)$, $w_k=Tk/\sqrt n$, $k\in\Z^m$, for all $k$
with $w_k+\bar\Lambda_T/\sqrt n\subset B(0,s_i)$. They are pairwise disjoint, lie in $U$, and their number $n_c$ satisfies
$n_cT^mn^{-m/2}\ge\sum_i(1-\sqrt mT/(s_i\sqrt n))^m\operatorname{vol}B(y_i,s_i)\ge(1-\eta_3)^2\operatorname{vol}(U)$ for large $n$ (use
$\operatorname{vol}_{\mathbb S^m}B(y,s)\le\omega_ms^m$). For the cell $Q$ with centre $x_k=\exp_{y_i}(w_k)$, let
$G_k=\exp_{y_i}^{-1}\circ\exp_{x_k}$ and $\psi_k(u')=\sqrt n\,(G_k(u'/\sqrt n)-w_k)$, so that $\exp_{x_k}(u'/\sqrt n)\in Q$ iff
$\psi_k(u')\in\Lambda_T$. $DG_k(0)=(D\exp_{y_i}(w_k))^{-1}$ has singular values $1$ and $\lvert w_k\rvert/\sin\lvert w_k\rvert\in[1,1+s_*^2]$,
so it is within $s_*^2$ of an orthogonal map $O_k$, and the second derivatives of $G_k$ on $\{\lvert a\rvert\le\frac12\}$ are bounded by
a constant $C_2$ (compactness). Hence for $\lvert u'\rvert\le\sqrt mT$:
$\lvert\psi_k(u')-O_ku'\rvert\le C_2mT^2/\sqrt n+s_*^2\sqrt mT\le\delta':=\theta T_0/2$ for $n$ large, and
$\exp_{x_k}(O_k^{-1}\Lambda_{T-2\delta'}/\sqrt n)\subset Q$ with $T-2\delta'=T_0$. A witness of $g_n^{x_k,E_k}-\ell$ in $\Lambda_{T_0}$, for the
frame $E_k$ that $O_k^{-1}$ defines, is mapped by the chart onto a witness of $f_n-\ell$ in $Q$. By Step 2,
$$\E\min(S^\mu_Q(f_n-\ell),M)\ \ge\ (\kappa+2\eta)T^m\qquad(n\ge n_2,\ \text{every cell }Q).$$

*Step 4 (good set).* For $f\in C(\mathbb S^m)$ let $\Sigma(f)=\sum_Q\min(S^\mu_Q(f-\ell),M)$ (lower semicontinuous) and
$A=\{P\in\mathcal H_n:\Sigma(P)\ge a\}$, $a=n_c(\kappa+\eta)T^m$. Then $\E\Sigma(f_n)\ge n_c(\kappa+2\eta)T^m$ and $\Sigma\le n_cM$
give $\P(f_n\in A)\ge p_0:=\eta T^m/M$.

*Step 5 (isoperimetry).* $\bar Q\subset\bar B(x_k,\sqrt mT/(2\sqrt n))$ ($\exp_{y_i}$ is 1-Lipschitz), and the centres of distinct cells
are at distance $\ge(\sin1)T/\sqrt n$ (geodesic balls of radius $\le1$ are convex and $\exp_{y_i}^{-1}$ is $(1/\sin1)$-Lipschitz there)
and at distance $\ge T/(2\sqrt n)$ from the boundary of their patch; so Lemma K applies with $\rho=\sqrt mT$, $\rho'=0.4T$, giving $K=K(m,T)$.
For $P\in A$ and $h\in\mathcal H_n$ with $\|h\|_B\le r$, at most $Kr^2/\mu^2$ cells have $\sup_{\bar Q}\lvert h\rvert>\mu$, and by Lemma
2.2(ii) and superadditivity $N(P+h-\ell;U)\ge a-MKr^2/\mu^2$. With $r^2=s_0^2n_c$, $s_0^2=\eta T^m\mu^2/(2MK)$, this is
$\ge n_c(\kappa+\frac\eta2)T^m\ge\kappa\operatorname{vol}(U)n^{m/2}$. Gaussian isoperimetry in $\R^{D_n}$ (Lemma 3.3, finite-dimensional
case) gives $\P\{N(f_n-\ell;U)<\kappa\operatorname{vol}(U)n^{m/2}\}\le\frac12e^{-(r-a_0)^2/2}$, $a_0=-\Phi^{-1}(p_0)$, which is
$\le e^{-c\operatorname{vol}(U)n^{m/2}}$ with $c=s_0^2/(8T^m)$ for $n\ge n_0$ (use $n_cT^m\ge\frac12\operatorname{vol}(U)n^{m/2}$). $\square$

**Verdict V8 (item (8)).** [proved] Theorem 3 with $U=\mathbb S^m$, $\ell=0$, $\kappa=\nu_{BF}-\varepsilon$ is the lower-tail inequality
of item (8), for every $m\ge1$, with $c=c(\varepsilon,m)$ and (after enlarging $C$ to cover $n<n_0$) any prefactor; it also gives every
level $\ell$ and every open $U\subset\mathbb S^m$, which item (8) does not state. It needs neither the white-noise representation of
Kostlan's ensemble, nor the cut-off, nor the uniform bounds for the complexified kernel, nor Borell–TIS, nor the law of large numbers
of NS16 (the latter only identifies $\nu_{BF}\operatorname{vol}(\mathbb S^m)$ as the limit of the mean). It does **not** reprove the
optimality statements of item (8) (even degrees via Pitt / Esary–Proschan–Walkup, odd degrees $Z(f_n)\cong\mathbb S^{m-1}$), nor item (10).
The one Kostlan-specific input, Lemma K, is the Fock-space form of the classical fact that Bombieri-normalized polynomials have no
more "mass" in an $n^{-1/2}$-cell than their norm allows; NS09's Claim 2.2 plays the same role for spherical harmonics.

**Remark 7.3 (trigonometric ensembles; sketch).** [heuristic] For $f_L$ of item (13), the Cameron–Martin norm is
$\|P\|^2=D(2\pi)^{-m}\|P\|_{L^2(\mathbb T^m)}^2$ on trigonometric polynomials with frequencies in $\Lambda_L$, and the torus
Plancherel–Pólya inequality (reproduce $P=P*\Phi_L$ with a de la Vallée-Poussin kernel, $\lvert\Phi_L(x)\rvert\le CL^m(1+L\lvert x\rvert)^{-m-1}$,
then argue as in Proposition 2(b)) gives $\sum_{\text{cells of side }1/L}\sup\lvert P\rvert^2\le CL^m\|P\|_{L^2}^2\le C'\|P\|^2$
uniformly in $L$ (as $D\asymp L^m$). Translation invariance replaces rotation invariance, flat charts replace normal charts (no
distortion), and the local limit has covariance $\lvert B\rvert^{-1}\int_Be^{i\lambda\cdot x}d\lambda$. This is the blind's route for
item (13), already recorded with credit to NS09; not written out here.

**Remark 7.4 (band-limited fields, BMW19).** [proved] For $0\le\alpha<1$ let $F_\alpha$ be the stationary field on $\R^d$, $d\ge2$,
whose spectral measure is normalized Lebesgue measure on the annulus $\{\alpha\le\lvert\lambda\rvert\le1\}$ (the scaling limit of the
band-limited ensembles of BMW19; $\alpha=0$ is the flat-torus ball ensemble's limit). Its density is bounded with compact support, so
(CM) holds (Proposition 2(b)); $(\rho1)$–$(\rho3)$ hold, and $(\rho4)$ holds by Majer's interior-point criterion (NS16, Appendix C),
so $\nu(0)>0$. Theorem 1 gives, at every
level and for every $S$, $\P\{N_S(R;F_\alpha-\ell)<(\nu(\ell)-\varepsilon)\operatorname{vol}(RS)\}\le e^{-c\operatorname{vol}(RS)}$, i.e. the
nodal lower concentration property (1.11) of BMW19 for $F_\alpha$, $\alpha<1$, in the much stronger exponential form. (For $\alpha=1$,
the monochromatic wave, the field is an eigenfunction field and its density is not bounded; Lakshmi Priya treats it on $\R^2$.)

**Remark 7.5 (the ensembles $\Phi_T$ themselves).** [conditional] For BMW's band-limited ensembles on a compact manifold
(eigenfunctions with frequencies in $[\alpha T,T]$, $\alpha<1$, normalized to unit variance), the proof of Theorem 3 runs with Lemma K
replaced by the Marcinkiewicz–Zygmund / Plancherel–Pólya inequality for spectral subspaces
($\sum_{\text{cells of size }1/T}\sup\lvert P\rvert^2\le CT^m\|P\|_{L^2}^2$ for $P$ in the span of eigenfunctions with frequency $\le T$;
Filbir–Mhaskar, Ortega-Cerdà–Pridhnani), rotation invariance replaced by local convergence in law uniform in the base point (the
$C^1$ local Weyl law for the window $[\alpha T,T]$), and $\operatorname{vol}$ of the manifold in place of $\operatorname{vol}(\mathbb S^m)$.
Conditional on these two inputs (whose exact published forms were not checked here), BMW's lower concentration for $\Phi_T$, $\alpha<1$,
holds with speed $T^d$. On $\mathbb S^d$ and $\mathbb T^d$ both inputs are classical.

## 8. Theorem 4: the converse (task 4)

Notation: $\rho_S=\max_{x\in\bar S}\lvert x\rvert$, $d_S=\operatorname{diam}S$, $\lvert B_r\rvert=\omega_mr^m$,
$M_\Lambda(r)=\sup_{\lvert\lambda\rvert\le\Lambda}\rho(B_r(\lambda))/\lvert B_r\rvert$.

**Lemma 8.1 (Cameron–Martin shift).** [proved] For $h\in H$ and every set $E\subset C(D)$ measurable for the completed law of
$F|_D$: $\P(F\in E)\ge\P(F+h\in E)^2e^{-\|h\|_H^2}$.
*Proof.* The laws of $F$ and $F+h$ are equivalent with density $e^{\xi_h-\|h\|^2/2}$, $\xi_h\sim N(0,\|h\|^2)$ the Paley–Wiener
functional (Cameron–Martin theorem); Cauchy–Schwarz gives $\P(F+h\in E)\le\P(F\in E)^{1/2}(\E e^{2\xi_h-\|h\|^2})^{1/2}
=\P(F\in E)^{1/2}e^{\|h\|^2/2}$. $\square$ (This is the inequality used for the sharpness part of item (11), Proposition D of
`targets/rm-lower-tail/constructor_A.md`, there in white-noise form.)

**Lemma 8.2 (spectral bumps).** [proved] Let $B=B_r(\lambda_0)$ with $\rho(B)>0$. (i) If $\lvert\lambda_0\rvert\ge r$, then for every
$\varphi$ the function $h(x)=\operatorname{Re}\bigl(e^{i(\lambda_0\cdot x+\varphi)}\psi(x)\bigr)$,
$\psi(x)=\rho(B)^{-1}\int_Be^{i(\lambda-\lambda_0)\cdot x}d\rho(\lambda)$, lies in $H$ with $\|h\|_H^2=1/(2\rho(B))$, and
$\lvert\psi-1\rvert\le r\lvert x\rvert$, $\lvert\nabla\psi\rvert\le r$, $\lvert\nabla^2\psi\rvert\le r^2$. (ii) If $\lvert\lambda_0\rvert<r$, then
$h_0(x)=\rho(B')^{-1}\int_{B'}\cos(\lambda\cdot x)\,d\rho(\lambda)$, $B'=B_{2r}(0)\supset B$, lies in $H$ with
$\|h_0\|_H^2=1/\rho(B')\le1/\rho(B)$ and $h_0\ge\cos(2r\lvert x\rvert)$.
*Proof.* $h=h_g$ with $g=\frac1{2\rho(B)}(e^{i\varphi}\mathbf 1_B+e^{-i\varphi}\mathbf 1_{-B})$ (Hermitian; $B\cap(-B)=\emptyset$), using the
symmetry of $\rho$; $\|g\|_{L^2(\rho)}^2=2\rho(B)/(4\rho(B)^2)$. (ii) $g=\mathbf 1_{B'}/\rho(B')$. $\square$

**Theorem 4.** Let $F$ satisfy $(\rho1)$–$(\rho3)$, and let $S$ be a bounded open convex set containing $0$.

(a) [proved] *(Concentration at the origin, logarithmic scale.)* If $\rho(B_r(0))/(r^m\log\frac1r)\to\infty$ as $r\to0$, then
$$\P\{N_S(R;F)=0\}\ \ge\ \P\{\min_{R\bar S}F>0\}\ \ge\ \tfrac14\exp\Bigl(-\frac{C\log R}{\rho(B_{1/(8\rho_SR)}(0))}\Bigr)=e^{-o(R^m)},$$
so no bound $\P\{N_S(R;F)<(\nu-\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-c\operatorname{vol}(RS)}$ holds, for any $\varepsilon\in(0,\nu]$.

(b) [conditional on the Kac–Rice inequality (KR) below] *(Concentration in a bounded region.)* Let $m\ge2$, let $F$ have $C^2$
paths (e.g. $\int\lvert\lambda\rvert^{4+\delta}d\rho<\infty$), and suppose that the restriction of $\rho$ to some bounded open set is not
absolutely continuous with a bounded density. Then for **every** $\varepsilon>0$,
$$\lim_{R\to\infty}R^{-m}\log\P\{N_S(R;F)<\varepsilon\operatorname{vol}(RS)\}=0 .$$
In particular a lower tail at the volume speed (at any $\varepsilon<\nu$) forces $\rho$ to have a locally bounded density.

(c) [heuristic] *($m=1$.)* If $\rho$ concentrates (in the sense of (b)) at frequencies $\lambda_0\to\lambda_\infty$, the same shift gives
$\P\{N_S(R;F)<(\lvert\lambda_\infty\rvert/\pi+\varepsilon)\operatorname{vol}(RS)\}\ge e^{-o(R)}$: the shifted process has about
$\lvert\lambda_0\rvert/\pi$ zeros per unit length. This contradicts a speed-$R$ lower tail only if $\lvert\lambda_\infty\rvert<\pi\nu$.

*Proof of (a).* Let $r=1/(8\rho_SR)$, so $\lvert\lambda\cdot x\rvert\le\frac18$ for $\lambda\in B_{2r}(0)$, $x\in R\bar S$, and $h_0\ge\cos\frac14>0.96$
on $R\bar S$ (Lemma 8.2(ii) with $\lambda_0=0$). As in Proposition D of item (11): $\E\sup_{[0,1]^m}\lvert F\rvert<\infty$, Borell–TIS on each of the
$\le(2\rho_SR+2)^m$ unit cubes meeting $R\bar S$ and a union bound give $H\le C\sqrt{\log R}$ with $\P\{\sup_{R\bar S}\lvert F\rvert\le H\}\ge\frac12$.
With $h=(2H/0.96)h_0$, $F+h\ge H>0$ on $R\bar S$ on that event, and Lemma 8.1 with $E=\{\min_{R\bar S}w>0\}$ gives the bound with
$\|h\|_H^2\le C\log R/\rho(B_{2r}(0))\le C\log R/\rho(B_r(0))$. $\square$

*Examples (consistency with item (11)).* For $q_\beta=(1+\lvert x\rvert^2)^{-\beta/2}$, $\frac m2<\beta\le m$, the spectral density
$\lvert\hat q_\beta\rvert^2$ behaves like $\lvert\lambda\rvert^{2\beta-2m}$ ($\beta<m$) or $\log^2\frac1{\lvert\lambda\rvert}$ ($\beta=m$) at $0$, so
$\rho(B_r(0))\asymp r^{2\beta-m}$ or $r^m\log^2\frac1r$, and (a) gives exactly the bounds $\frac14e^{-CR^{2\beta-m}\log R}$ and
$\frac14e^{-CR^m/\log R}$ of the sharpness statement of item (11). (a) is that argument written spectrally; no novelty is claimed for
it. Its hypothesis is a little stronger than "unbounded density at $0$"; (b) removes the logarithm at the price of Kac–Rice and of
proving "few components" instead of "no component".

*Proof of (b).* *Reduction.* If $\rho|_{B_\Lambda(0)}$ has no bounded density, then $\sup_{r\le1,\lvert\lambda\rvert\le\Lambda}\rho(B_r(\lambda))/\lvert B_r\rvert=\infty$
(otherwise $\rho\le M\,d\lambda$ on $B_\Lambda(0)$ by Besicovitch covering and Lebesgue differentiation), and covering $B_{r'}(\lambda)$ by $C_m(r'/r)^m$ balls of radius $r$ shows
$M_{\Lambda+1}(r)\ge C_m^{-1}\sup_{r\le r'\le1,\lvert\lambda\rvert\le\Lambda}\rho(B_{r'}(\lambda))/\lvert B_{r'}\rvert\to\infty$ as $r\to0$.
Given $R$, put $r=c_1/R$, $c_1=1/(80\rho_S)$, and pick $\lvert\lambda_0\rvert\le\Lambda+1$ with
$\rho(B_r(\lambda_0))\ge\frac12M_{\Lambda+1}(r)\lvert B_r\rvert$. Let $A\ge1$ (fixed below) and $h=A\,h_*$, where $h_*=h_0/0.9$ if
$\lvert\lambda_0\rvert<r$ and $h_*=$ the $h$ of Lemma 8.2(i) otherwise. Then
$\|h\|_H^2\le3A^2/(M_{\Lambda+1}(c_1/R)\,\omega_mc_1^mR^{-m})=o(R^m)$ for fixed $A$. By Lemma 8.1 with
$E_\varepsilon=\{N(\cdot\,;RS)<\varepsilon\operatorname{vol}(RS)\}$ (measurable for the completed laws, Lemma 3.2 applied to $F+h$) it suffices to show
$\P(F+h\in E_\varepsilon)\ge\frac12$ for one $A=A(\varepsilon,F,S,\Lambda)$ and all large $R$; by Markov's inequality it suffices that
$$\E N(F+h;RS)\le\delta(A)\operatorname{vol}(RS),\qquad\delta(A)\to0\ (A\to\infty),\ \text{uniformly in }R\ge R_0(A)\text{ and }\lvert\lambda_0\rvert\le\Lambda+1.\qquad(\ast)$$

*Proof of $(\ast)$.* Take coordinates with $e_2=\lambda_0/\lvert\lambda_0\rvert$ (any $e_2$ if $\lambda_0=0$) and $e_1\perp e_2$ ($m\ge2$). Let
$G=F+h$ and $Y=(G,\partial_2G,\dots,\partial_mG)$. $G$ is a.s. regular on $\{G=0\}$ (Lemma 3.1's proof, as $(G,\nabla G)(x)$ is a shifted
non-degenerate Gaussian). Each component of $Z(G)$ contained in $RS$ is compact, and its point of maximal $x_1$ is a zero of $Y$ in $RS$;
so $N(G;RS)\le\#\{x\in RS:Y(x)=0\}$.

(KR) $\E\#\{x\in RS:Y(x)=0\}\le\int_{RS}\E\bigl[\lvert\det DY(x)\rvert\,\big|\,Y(x)=0\bigr]\,p_{Y(x)}(0)\,dx$.
This is the Rice formula (as an upper bound) for the $C^1$ field $Y:\R^m\to\R^m$ with non-degenerate Gaussian values (Azaïs–Wschebor,
*Level Sets and Extrema of Random Processes and Fields*, 2009, Ch. 6); its precise hypotheses in the inequality form were not checked here,
which is why (b) is tagged [conditional].

$Z(x)=(F,\partial_2F,\dots,\partial_mF)(x)\sim N(0,\Sigma)$ is non-degenerate ($(\rho3)$; $F(x)\perp\nabla F(x)$), so
$p_{Y(x)}(0)=p_Z(-v(x))\le c\,e^{-\lvert v(x)\rvert^2/(2\|\Sigma\|)}$, $v=(h,\partial_2h,\dots,\partial_mh)$. On $\{Y=0\}$ the first row of $DY$
is $(\partial_1G,0,\dots,0)$, so $\lvert\det DY\rvert=\lvert\partial_1G\rvert\lvert\det(\partial_{ij}G)_{i,j\ge2}\rvert$; given $Z(x)=-v(x)$,
$\partial_1F$ has mean linear in $\nabla_{2..m}h$ and $\nabla^2F$ (independent of $\nabla F$, since $K$ is even) has mean linear in $h$, with
bounded covariances. Hence $\E[\lvert\det DY\rvert\mid Y=0]\le C(1+\lvert\nabla h\rvert)(1+\lvert h\rvert+\lvert\nabla^2h\rvert)^{m-1}$.

Case $\lvert\lambda_0\rvert\le1/(8\rho_SR)$ (this includes $\lvert\lambda_0\rvert<r$): the phase $\lambda_0\cdot x+\varphi+\arg\psi$ (with
$\varphi=0$) stays in $[-0.2,0.2]$ on $R\bar S$, so $h\ge0.9A$ there, $p_{Y(x)}(0)\le ce^{-0.4A^2/\|\Sigma\|}$, and the integrand is
$\le C(1+A(\Lambda+2)^2)^me^{-0.4A^2/\|\Sigma\|}$.
Case $\lvert\lambda_0\rvert>1/(8\rho_SR)$ (then $r\le\lvert\lambda_0\rvert/10$): write $e^{i(\lambda_0\cdot x+\varphi)}\psi=a+ib$, $a^2+b^2\ge0.9$.
Then $h=Aa$, $\partial_2h=-A\lvert\lambda_0\rvert b+O(Ar)$, $\lvert\nabla h\rvert\le A(\lvert\lambda_0\rvert+r)$,
$\lvert\nabla^2h\rvert\le A(\lvert\lambda_0\rvert^2\lvert a\rvert+2\lvert\lambda_0\rvert r+r^2)$. Let $t=\sqrt{4m\|\Sigma\|\log A}/A$. On
$\{\lvert a\rvert\ge t\}$ the integrand is $\le C(1+A(\Lambda+2)^2)^mA^{-2m}$. On $X_2=\{\lvert a\rvert<t\}$ we have $\lvert b\rvert\ge0.9$,
$\lvert\partial_2h\rvert\ge0.8A\lvert\lambda_0\rvert$, and for $R\ge R_0(A)$ (so that $Ar\le1$) the integrand is
$\le C(1+A\lvert\lambda_0\rvert)e^{-0.3A^2\lvert\lambda_0\rvert^2/\|\Sigma\|}(1+C\sqrt{\log A})^{m-1}\le C'(\log A)^{(m-1)/2}$. Finally
$\operatorname{vol}(X_2)\le C_St\operatorname{vol}(RS)$: on each line parallel to $e_2$ the phase $\Theta=\lambda_0\cdot x+\varphi+\arg\psi$ has
derivative in $[0.89,1.11]\lvert\lambda_0\rvert$, the chord has length $\le Rd_S$, and per period of $\cos$ the set $\{\lvert\cos\Theta\rvert<t/0.95\}$
has $\Theta$-length $\le\pi t/0.95$; with $1/\lvert\lambda_0\rvert<8\rho_SR\le8d_SR$ this gives $\le Ct\,Rd_S$ per chord, and $C_S=Cd_S^m/\operatorname{vol}S$.
Altogether $(\ast)$ holds with $\delta(A)=C(F,m,S,\Lambda)\bigl((\log A)^{m/2}/A+A^{-m}\bigr)$. $\square$

**Consistency and gaps.** [proved, as statements about the results above]
* Theorem 1 needs (CM), which implies a bounded density (Proposition 2(c)); Theorem 4(b) shows that for $m\ge2$ and $C^2$ fields a
  locally bounded density is necessary for the volume speed. Between the two: densities that are bounded but not in the amalgam class
  (Proposition 2(d)), and densities locally bounded but unbounded at infinity ("escaping mass": $M_\Lambda$ bounded for every $\Lambda$,
  $\sup_\lambda$ infinite). Neither direction is decided there.
* $m=1$: BDFZ20 Proposition 1.3 (bounded continuous density $\Rightarrow$ speed $R$) is consistent with (c); Feldheim–Feldheim–Lakshmi
  Priya (arXiv:2303.14808) show, for spectral measures supported on $\pm[B,A]$, a change of the undercrowding behaviour at $\eta=B/\pi$,
  which is the threshold $\lvert\lambda_\infty\rvert/\pi$ of (c) in another guise. Spectral measures with atoms (e.g. $\cos$-type
  components) are the extreme case of (b)/(c).
* For the band-limited limit fields $F_\alpha$, $\alpha<1$, the density is bounded and Theorem 1 applies; for the monochromatic wave
  ($\alpha=1$) the spectral measure is singular, so Theorem 4(b) **does** apply to it in $d\ge2$, if $C^2$ — it does: the random wave
  is analytic. Hence for the monochromatic random wave on $\R^d$, $d\ge2$, $\P\{N_S(R;F)<\varepsilon\operatorname{vol}(RS)\}=e^{-o(R^d)}$
  for every $\varepsilon>0$ [conditional on (KR)]; the cost of the shift is $\asymp A^2R^{d-1}$ (a cap of radius $1/R$ on the
  sphere $\lvert\lambda\rvert=1$ has mass $\asymp R^{1-d}$), so the lower tail is at least $e^{-CR^{d-1}}$. This is consistent with Lakshmi
  Priya's speed $R$ for the planar wave on a ball of radius $R$, which she proves is sharp (the sheet cites [Pri26, Theorems 1.6 and
  1.8]); for $d=2$ the two speeds agree, and no novelty is claimed for this consequence.

## 9. Credit (task 6): proposed wording. Nothing here has been put into the sheet or the paper.

### 9.1 Verdicts on the recorded items

* **Item (1)** (planar $q*W$, (W1)–(W3), speed $R^2$). The lower-tail inequality is reproved completely by Theorem 1 + Proposition 2(a)
  (V1), with prefactor 1, under weaker hypotheses. The *result* stays **new as far as we can tell** (no source states a volume-speed lower
  tail for a non-eigenfunction field in $m\ge2$; RV19, BMR20, BMW19 and McAuley state weaker speeds or list it as open). The *method* of
  the shorter proof is the lower-deviation half of NS09, so the credit line should say that the lower tail also follows from it.
  The paper's own proof (BDFZ scheme) is correct as recorded and is still the one whose finite-range decomposition feeds items (3)–(6).
* **Item (8)** (Kostlan, every $m\ge1$, speed $n^{m/2}$). The lower-tail inequality is reproved completely by Theorem 3 (V8), with every
  level and every open $U\subset\mathbb S^m$ in addition; the optimality statements of (8) are not reproved. Result: **new as far as we
  can tell for $m\ge2$** (unchanged); method of the shorter proof: NS09's lower-deviation step plus the Fock-space Lemma K.
* **Item (11)** ($\R^m$, every level, $\beta>m$). The lower-tail inequality at every level is reproved completely (V11); the existence and
  positivity of $\nu(\ell)$, McAuley's almost-sure law, and the sharpness statement are not (Theorem 4(a) reproduces the sharpness bounds by
  the same argument as Proposition D). Result: **new as far as we can tell** (unchanged), with the same qualification as (1).
* No recorded item is shown to be **known**; none of the recorded proofs is shown to be wrong.

### 9.2 Proposed credit sentences (sheet style)

For (1), to follow "(1) is new as far as we can tell when the covariance is not compactly supported; ...":
> The lower tail in (1) also follows from the lower-deviation half of the argument of \cite{NS09} (Gaussian isoperimetry in the
> Cameron--Martin space), as we noticed after (1) and (11) were verified: if $\sum_{k\in\Z^m}\sup_{k+[0,1]^m}|h|^2\le C\|h\|^2_H$ for $h$ in
> the Cameron--Martin space $H$ (true for $q*W$ whenever $\int\sup_{|y|\le1}|q(x+y)|\,dx<\infty$), then components witnessed by a sign
> change inside a set on whose boundary $|F|>\mu$ survive every shift of Cameron--Martin norm $\le s\sqrt{\operatorname{vol}}$ except on a
> small fraction of tiles; this gives speed $\operatorname{vol}(RS)$ at every level, with no decay of correlations. In \cite{NS09} this step
> goes through an exceptional set that uses the eigenfunction property; for the lower tail alone the exceptional set is not needed. No new
> method is claimed for this route.

and replace "the new ingredients are the stability lemma and the Borell--TIS bound" by "the new ingredients of the paper's proof are ...".

For (8), after "(8) is new for $m\ge2$ as far as we can tell: ...":
> The lower tail in (8) also follows, for every level and every open subset of $\mathbb S^m$, from the lower-deviation half of the
> argument of \cite{NS09}, as we noticed after (8) was verified: Gaussian isoperimetry for the Bombieri norm, a Fock-space mean-value
> inequality that bounds the sum of $\sup|P|^2$ over cells of size $n^{-1/2}$ by a constant times the Bombieri norm, uniformly in $n$, and
> the local convergence of $f_n$ to the Bargmann--Fock field. That route does not use the white-noise representation, the cut-off or the
> complexified kernel bounds, which remain needed for (10). No new method is claimed for it.

For (11), after "... the consequence for the component count: $\beta>m$ is sharp in (11), and $\beta>2$ cannot be replaced by $\beta\ge2$ in (1).":
> As for (1), the lower tail in (11) also follows from the lower-deviation half of the argument of \cite{NS09}, as we noticed after (1)
> and (11) were verified; that route needs $\int\sup_{|y|\le1}|q(x+y)|\,dx<\infty$ and $\int|\lambda|^{2+2\alpha}|\hat q(\lambda)|^2d\lambda<\infty$
> for some $\alpha>\frac m{m+1}$ instead of (W1$_m$), (W2$_m$). No new method is claimed for it.

For the "Previous results" bullet "$m\ge2$, general stationary fields: weaker bounds", no change is proposed (it describes the literature,
which is accurate as written).

### 9.3 Proposed remark for the introduction of `paper/nodal-concentration-bf`

> *An alternative route to the lower tail.* After this paper was written we noticed that Theorem 1.1 also follows from the
> lower-deviation half of the argument of Nazarov and Sodin \cite{NS09} for random spherical harmonics, namely Gaussian isoperimetry in
> the Cameron--Martin space. In \cite{NS09} that step is combined with the lower semicontinuity of the count outside an exceptional set,
> which relies on the eigenfunction property (it excludes small components). For the lower tail alone no exceptional set is needed.
> Count only the components of $Z(F)$ that are witnessed by a connected open set $V$ with $|F|>\mu$ on $\partial V$ and $F$ taking
> values above $\mu$ and below $-\mu$ in $V$; such components survive every perturbation of sup norm at most $\mu$. The witnessed count,
> truncated per tile, has mean close to $\nu\operatorname{vol}$, so by reverse Markov the set where it exceeds $(\nu-\varepsilon/2)
> \operatorname{vol}$ has probability bounded below. If $\sum_k\sup_{k+[0,1]^2}|h|^2\le C\|h\|_H^2$ on the Cameron--Martin space, which for
> $F=q*W$ holds whenever $\int\sup_{|y|\le1}|q(x+y)|\,dx<\infty$ and in particular under (W2), then a shift of Cameron--Martin norm
> $s\sqrt{\operatorname{vol}}$ changes the sign pattern on few tiles, and isoperimetry gives the bound $e^{-c\operatorname{vol}(RS)}$. This
> route uses no finite-range truncation and no decay of correlations, works at every level and in every dimension, and also gives the
> lower tail for Kostlan's ensemble at speed $n^{m/2}$. We keep the proof below because its finite-range decomposition is the one we use
> for the upper tail.

(Checked: §7 of the paper, "The upper tail", works with the truncation $F_r$, the remainder $G_r$ and the stability lemma.)

### 9.4 Proposed sheet text for Theorems 1, 3, 4 (to be recorded only after audit, per `targets/ROLES.md`)

> (15) *Lower tail under a Cameron--Martin condition.* Let $F$ be a stationary Gaussian field on $\R^m$, $m\ge1$, with spectral measure
> $\rho$, $\int|\lambda|^{2+2\alpha}d\rho<\infty$ for some $\alpha>\frac m{m+1}$, $\rho$ not supported on a hyperplane, and Cameron--Martin
> space $H$ with $\sum_{k\in\Z^m}\sup_{k+[0,1]^m}|h|^2\le C_{CM}\|h\|_H^2$ ($h\in H$). This holds for $q*W$ when
> $\int\sup_{|y|\le1}|q(x+y)|\,dx<\infty$, and when $\rho$ has a density in the amalgam space $W(L^\infty,\ell^1)$ (for instance
> $\le C(1+|\lambda|)^{-m-\eta}$, or bounded with compact support); it implies that $\rho$ has a bounded density. Let
> $\nu(\ell)=\sup_tt^{-m}\E N(F-\ell;(-\frac t2,\frac t2)^m)<\infty$. Then for every $\ell$, $\varepsilon>0$ and bounded open convex $S\ni0$,
> $\P\{N_S(R;F-\ell)<(\nu(\ell)-\varepsilon)\operatorname{vol}(RS)\}\le e^{-c\operatorname{vol}(RS)}$ for $R\ge R_0$, with $c=c(\varepsilon,\ell,F)$.
> In particular the band-limited limit fields of \cite{BMW19} with $\alpha<1$ satisfy the nodal lower concentration property in exponential
> form.
>
> (16) *Kostlan's ensemble: every level and every open set.* For every $m\ge1$, $\ell\in\R$, open $U\subset\mathbb S^m$ and
> $\kappa<\nu_{BF}(\ell)$: $\P\{N(f_n-\ell;U)<\kappa\operatorname{vol}(U)n^{m/2}\}\le e^{-c\operatorname{vol}(U)n^{m/2}}$ for $n\ge n_0$,
> with $c=c(\kappa,\ell,m)$.
>
> (17) *The density must be bounded.* Let $F$ satisfy $(\rho1)$--$(\rho3)$. (a) If $\rho(B_r(0))/(r^m\log\frac1r)\to\infty$, then
> $\P\{N_S(R;F)=0\}\ge\frac14\exp(-C\log R/\rho(B_{c/R}(0)))=e^{-o(R^m)}$. (b) [conditional on the Kac--Rice inequality] If $m\ge2$, $F$
> has $C^2$ paths and $\rho$ has no bounded density on some bounded open set, then
> $R^{-m}\log\P\{N_S(R;F)<\varepsilon\operatorname{vol}(RS)\}\to0$ for every $\varepsilon>0$.
>
> Credit: (15) and (16) are the lower-deviation half of \cite{NS09}; new as far as we can tell is the observation that it needs no
> exceptional set (witnessed components, truncation per tile, reverse Markov), the Cameron--Martin criterion, and the uniform Fock-space
> bound for Kostlan's ensemble. (17)(a) is the shift argument of the sharpness part of (11); (17)(b) is new as far as we can tell.

## 10. Open points and limits of this note

* (KR): Theorem 4(b) uses the Kac–Rice formula as an upper bound for $Y=(G,\partial_2G,\dots,\partial_mG)$; a hostile check should fix
  the exact reference and hypotheses (or replace it by a direct count of $x_1$-extremal points).
* Gaps between Theorem 1 and Theorem 4: bounded densities outside the amalgam class (Proposition 2(d)); locally bounded densities with
  mass escaping to infinity; $m=1$ with $\lvert\lambda_\infty\rvert\ge\pi\nu$.
* The upper tail is untouched: the upper-deviation half of NS09 needs the uniform semicontinuity off an exceptional set, and that is
  exactly where small components enter (NS16 §1.6.3, Sodin's Question 7).
* Remark 7.3 (trigonometric) is a sketch; Remark 7.5 (band-limited ensembles on manifolds) is conditional on two inputs whose published
  forms were not checked.
* Literature: OpenAlex was unavailable today, a thesis of Lakshmi Priya was not located, and the published version of her paper was not
  re-read; the Semantic Scholar screen is by title and abstract only.
