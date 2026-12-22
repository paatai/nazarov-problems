Curated by Paata Ivanisvili

# Regular Gaussian ensembles on the sphere: $\operatorname{Var}N(f_L)\ge c\,L^2/(1+\int K_L^2)$ (N096, goal (b) for all regular ensembles)

Constructor A, seventh file. Written 22 December 2026, 01:50–02:06 PT. It combines the methods of `constructor_A5.md` and `constructor_A6.md`. **From `constructor_A5.md` the Lemmas 4.1, 5.1, 6.1, 6.2 are used**; they are statements on functions, on paths of functions and on Hilbert spaces with a normalized reproducing kernel, and their proofs do not use the equation $\Delta u=-u$. Everything else is proved here.

**Status: PROVED, given the four lemmas of `constructor_A5.md` (audit and blind reconstruction pending).** For every regular ensemble in the sense of Nazarov and Sodin (2020) with decay exponent $\gamma$ the variance of the number of nodal components is at least $cL^{2\gamma}$ for $\gamma<1$, $cL^2/\log L$ for $\gamma=1$ and $cL^2$ for $\gamma>1$. Nazarov and Sodin proved $L^\sigma$ with an unquantified $\sigma>0$. The theorem also covers ensembles with the antipodal symmetry $f_L(-x)=\pm f_L(x)$; for spherical harmonics it gives the bound $cn$ of `constructor_A5.md` again.
**Not claimed:** optimality, upper bounds, levels other than $0$.

---

## 1. Claim

$S=S^2(L)$ is the sphere of radius $L$ with the geodesic distance $d$ and the area measure; $L$ runs through an unbounded subset of $[1,\infty)$. $f_L$ is a centred Gaussian function on $S^2(L)$ whose law is invariant under isometries, $\mathbb Ef_L(x)^2=1$, $K_L(x,y)=\mathbb Ef_L(x)f_L(y)=k_L(d(x,y))$, and (1) $K_L\in C^{3+\nu,3+\nu}$ uniformly in $L$, with some $\nu>0$. We consider two cases, with some $\gamma>0$:

* **(A)** *regular ensembles* (Nazarov–Sodin): $|k_L(d)|\le C_0(1+d)^{-\gamma}$ for $0\le d\le\pi L$.
* **(B)** *symmetric regular ensembles*: $f_L(-x)=\sigma_Lf_L(x)$ with $\sigma_L\in\{\pm1\}$, and $|k_L(d)|\le C_0(1+\min(d,\pi L-d))^{-\gamma}$ for $0\le d\le\pi L$.

Put $\bar d(x,y)=d(x,y)$, $m_0=1$ in case (A), $\bar d(x,y)=\min(d(x,y),d(x,-y))$, $m_0=2$ in case (B), and
$$Q_L=\int_{S^2(L)}K_L(x_0,y)^2dy .$$
$N(f_L)$ is the number of components of $\{f_L=0\}$.

> **Theorem I.** In both cases there are $c>0$ and $L_0$ such that $\operatorname{Var}N(f_L)\ge\dfrac{c\,L^2}{1+Q_L}$ for all $L\ge L_0$. In particular $\operatorname{Var}N(f_L)\ge cL^{2\gamma}$ if $\gamma<1$, $\ge cL^2/\log L$ if $\gamma=1$, and $\ge cL^2$ if $\gamma>1$.

The second statement follows from the first one, since $Q_L\le C\int_0^{\pi L}(1+r)^{-2\gamma}r\,dr$.

*Examples of case (B).* Random spherical harmonics of degree $n$: $L=\sqrt{n(n+1)}$, $K_L=P_n(\cos\frac dL)$, $\gamma=\frac12$, $Q_L=\frac{4\pi L^2}{2n+1}$; the theorem gives $\operatorname{Var}N(f_n)\ge cn$. Kostlan's ensemble of degree $n$: $L=\sqrt n$, $K_L=\cos^n\frac dL$, $Q_L\le C$; the theorem gives $\operatorname{Var}N\ge cn$. (Both are known, from `constructor_A5.md` and from sheet N094.)

*Idea.* $f_L=\alpha f_1+\delta f_2$ with independent copies and $\delta=c_1/(1+Q_L)$. As in `constructor_A5.md` the variances of the values of $f_2$ at the marked saddles of $f_1$ are changed. The gain is $c(\delta L^2)^{1/2}$, all other events have a mean number of at most $C\delta(L^2Q_L)^{1/2}\le C\sqrt{c_1}\,(\delta L^2)^{1/2}$. The events near the marked saddles are counted with signs, as in `constructor_A6.md`, so that all errors have the factor $\tau=(\delta L^2)^{-1/2}$; this is needed if $Q_L$ is bounded or grows slowly.

---

## 2. Local properties, uniformly in $L$

$C,c$ denote positive constants that depend only on the ensemble (that is, on $\gamma,C_0,\nu$ and the bounds in (1)), not on $L$ and not on $c_1$. Derivatives of a function $u$ at $x\in S$ are those of $u\circ\exp_x$ at $0$. For $x\in S$ let $A_f(x)=(f,\nabla f)(x)\in\mathbb R^3$.

*Local limits.* Let $L_j\to\infty$. By (1) and the Arzelà–Ascoli theorem a subsequence of the functions $K_{L_j}(\exp_xy,\exp_xy')$ converges in $C^{3+\nu',3+\nu'}$, $\nu'<\nu$, locally uniformly in $y,y'\in\mathbb R^2$; by isotropy the limit is $k_\infty(|y-y'|)$, the covariance of an isotropic stationary Gaussian field $F_\infty$ on $\mathbb R^2$ with $C^3$ paths, $k_\infty(0)=1$, $|k_\infty(r)|\le C_0(1+r)^{-\gamma}$, and $f_{L_j}\circ\exp_x\to F_\infty$ in law in $C^3$ on every disc (the third derivatives satisfy a uniform Hölder condition in $L^2(\mathbb P)$, which gives tightness). We call such a field a *limit field*. By Bochner's theorem $k_\infty(r)=\int_{[0,\infty)}J_0(tr)\,dm(t)$ with a probability measure $m$ on $[0,\infty)$, and $\int t^6dm\le C$.

*There are $0<a\le1\le b$ that depend only on the ensemble such that $m([a,b])\ge\frac12$ for every limit field.* In fact $m((b,\infty))\le Cb^{-6}\le\frac14$ for large $b$. For $T>0$ the mean of $k_\infty(|\cdot|)$ over the disc $\{|y|<T\}$ is $\int\frac{2J_1(tT)}{tT}dm(t)$. Since $\frac{2J_1(s)}s\ge0.88$ for $0\le s\le1$ and $\ge-0.14$ for all $s\ge0$, it is at least $0.88\,m([0,\frac1T])-0.14$; on the other hand it tends to $0$ as $T\to\infty$, at a rate given by $C_0,\gamma$. So $m([0,\frac1T])\le\frac14$ for a suitable $T\ge1$; let $a=\frac1T$.

**Lemma 2.1.** The following holds for $L\ge L_0$, where $L_0$ may depend on $r$ in (b) and on $\epsilon_1$ in (c).
(a) $\operatorname{Cov}A_{f_L}(x)=\operatorname{diag}(1,s_L^2,s_L^2)$ with $c\le s_L^2\le C$.
(b) Let $r>0$. For $\bar d(x,y)\ge r$ the vector $(A_{f_L}(x),A_{f_L}(y))$ has a density bounded by $C(r)$, and $\mathbb E[|\nabla^2f_L(x)|^q\,|\,A_{f_L}(x)=a',A_{f_L}(y)=a'']\le C(r)(1+|a'|+|a''|)^q$ for $q\le16$. The same holds for one point $x$ and the vector $A_{f_L}(x)$, with constants $C$.
(c) Let $\mathsf u,\epsilon_0$ be as in Lemma 4.1 of `constructor_A5.md`, $\mathsf u_\varrho(y)=\mathsf u(\varrho y)$, $\epsilon_1>0$, and let $\mathcal P_x$ be the event that
$$\|\varsigma f_L\circ\exp_x-\mathsf u_\varrho\|_{C^3(\{|y|\le10/a\})}<\epsilon_1\quad\text{for some }\varrho\in[a,b],\ \varsigma\in\{\pm1\}\text{ and some orthonormal basis at }x .$$
There are $c>0$, $\delta_1>0$, which depend on $\epsilon_1$, with $\mathbb P(\mathcal P_x|f_L(x)=s,\nabla f_L(x)=0)\ge c$ for $|s|\le\delta_1$.

*Proof.* The covariance matrix in (a) is diagonal by isotropy. All three statements are proved by contradiction: if one of them fails, there is a sequence $L_j\to\infty$ for which it fails, and we pass to a subsequence with a limit field $F_\infty$. (a) $s_L^2\to\frac12\int t^2dm\ge\frac{a^2}4$. (b) In case (B) we may replace $y$ by $-y$, since $A_{f_L}(-y)=\sigma_LA_{f_L}(y)$ in suitable bases; so let $\bar d(x_j,y_j)=d(x_j,y_j)$. If these distances are bounded, we may assume $d(x_j,y_j)\to h\in[r,\infty)$. The covariance matrices converge to that of $(F_\infty,\nabla F_\infty)(0),(F_\infty,\nabla F_\infty)(he_1)$. This is non-degenerate: the spectral measure of $F_\infty$ is isotropic, $m((0,\infty))>0$, and for every $t>0$ the functions $1,\xi,e^{ih\xi_1},\xi e^{ih\xi_1}$ are linearly independent on the circle $|\xi|=t$ (proof of Lemma 3.1(c) of `constructor_A5.md`, after scaling). If $\bar d(x_j,y_j)\to\infty$, the off-diagonal blocks tend to $0$, by the decay of $k_L$ and interpolation with (1). In both cases the determinants stay away from $0$. The conditional moments are bounded because the second derivatives have bounded variances. (c) If the assertion fails, there are $L_j\to\infty$, $s_j\to0$ such that the conditional probabilities tend to $0$. By the regression formula the conditional laws of $f_{L_j}\circ\exp_x$ converge in $C^3$ to the law of $F_\infty$ given $F_\infty(0)=0$, $\nabla F_\infty(0)=0$. The set of functions in the definition of $\mathcal P_x$ is open; so by the portmanteau theorem it is enough that it has positive probability in the limit. Let $\varrho\in[a,b]$ belong to the support of $m$, and let $\rho_\infty$ be the spectral measure of $F_\infty$. For continuous $h$ on the unit circle with $h(-\omega)=\overline{h(\omega)}$ the functions $\frac1{m((\varrho-\eta,\varrho+\eta))}\int h(\frac\xi{|\xi|})\mathbf 1\{||\xi|-\varrho|<\eta\}e^{i\xi\cdot y}d\rho_\infty(\xi)$ belong to the Cameron–Martin space of $F_\infty$, and they converge in $C^3$ on discs to $\frac1{2\pi}\int h(\omega)e^{i\varrho\omega\cdot y}d\omega$ as $\eta\to0$. Finite real sums of plane waves with frequency $\varrho$ are limits of such functions. So $\mathsf u_\varrho$ is in the support of the law of $F_\infty$. The conditional law is the image of this law under a continuous linear projection that fixes the functions $v$ with $v(0)=0,\nabla v(0)=0$; so $\mathsf u_\varrho$ is also in the support of the conditional law. $\square$

*Lemma 4.1 of `constructor_A5.md` for $\mathsf u_\varrho$.* Apply that lemma to $v(\cdot/\varrho)$, $\varrho\in[a,b]$. If $\epsilon_1\le a^3\epsilon_0$, then for every $v\in C^3(\{|y|\le10/a\})$ with $\|v-\mathsf u_\varrho\|_{C^3}\le2\epsilon_1$: $v$ has exactly one critical point $y_v$ with $|y_v|\le9/\varrho$ and $|v(y_v)|\le c_3$; it is a saddle, and if $v(y_v)=0$, then $\{v=0\}$ contains a loop at $y_v$ in $\{|y|\le8/\varrho\}$. Moreover, if $\epsilon_1$ and $r_2$ are small, $|\nabla^2v|\le C$ and $|\det\nabla^2v|\ge c$ on $\{|y|\le r_2\}$, and $|\nabla v(y)-\nabla v(0)|\ge c|y|$ for $|y|\le r_2$, because the Hessian of $\mathsf u_\varrho$ at $0$ is close to $\varrho^2\operatorname{diag}(1,-1)$. We fix such $\epsilon_1,r_2$.

---

## 3. Marked saddles and the second law

Let $0<c_1\le1$,
$$\delta=\frac{c_1}{1+Q_L},\qquad\alpha=\sqrt{1-\delta^2},\qquad\tau=(\delta L^2)^{-1/2}.$$
Since $Q_L\le CL^{2-2\gamma'}$ with $\gamma'=\min(\gamma,\frac12)$, $\delta L^2\ge cc_1L^{2\gamma'}\to\infty$ and $\tau\to0$. Let $f_1,f_2$ be independent copies of $f_L$. A point $p\in S$ is *marked* if $\nabla f_1(p)=0$, $\frac\delta2\le\alpha|f_1(p)|\le\delta$, and $\|\varsigma f_1\circ\exp_p-\mathsf u_\varrho\|_{C^3(\{|y|\le10/a\})}<\epsilon_1$ for some $\varrho=\varrho_p\in[a,b]$, some sign $\varsigma=\varsigma_p$ (we fix one choice) and some orthonormal basis. In case (B) fix a Borel set $S_+\subset S$ that contains exactly one of the points $x,-x$ for every $x$. Let $I$ be the set of the marked points, in case (B) of those in $S_+$. By Section 2 a marked point $p$ is the only critical point $q$ of $f_1$ in $B(p,9/\varrho_p)$ with $|f_1(q)|\le c_3$; so $\bar d(p,q)\ge r_3:=9/b$ for different $p,q\in I$ (in case (B) $-q$ is a critical point with the same $|f_1|$). Let $k=\#I$, $\Gamma=(K_L(p,q))_{p,q\in I}$, $\mathcal E=\sum_{p\ne q\in I}K_L(p,q)^2$, and
$$\theta_p=-\frac{\alpha f_1(p)}\delta,\quad\beta_p=-\varsigma_p,\quad d_p=\operatorname{sgn}(\beta_p\theta_p),\qquad\tfrac12\le|\theta_p|\le1 .$$
Let $G$ be the operator (6.1) of `constructor_A5.md` for $\mathcal H$ (the space with reproducing kernel $K_L$), $I$ and $(d_p)$; it depends on $f_1$ only, and by Lemma 6.2 there $\|G\|_{op}\le\sqrt3$, $\|G\|_{HS}^2\le3k$ and $\mathbb E(Gf_2)(x)^2\le6\sum_{q\in I}K_L(q,x)^2$. Let
$$g_t=(1+t\tau G)f_2,\qquad U_t=\alpha f_1+\delta g_t,\qquad0\le t\le1 .$$
$U_0$ has the law of $f_L$. $\mathbb P_1,\mathbb E_1$ denote conditional probability and expectation given $f_1$.

**Lemma 3.1.** There is $c_4>0$, independent of $c_1$, such that for large $L$ (depending on $c_1$) and $\delta\le\frac12\delta_1$
$$2c_4\delta L^2\le\mathbb Ek\le C\delta L^2,\qquad\mathbb Ek^2\le C(\delta L^2)^2,\qquad\mathbb E\mathcal E\le C\delta^2L^2Q_L .$$
More generally $\mathbb E\sum_{p\ne q\in I}w(p,q)\le C\delta^2\iint_{S\times S}w$ for every Borel function $w\ge0$.

*Proof.* Kac–Rice formulas for the critical points of $f_1$ with $|f_1|\le2\delta$ (Azaïs–Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Theorems 6.2–6.4), with Lemma 2.1(b) for $r=r_3$, give the upper bounds; the area of $S$ is $4\pi L^2$, $\iint K_L^2=4\pi L^2Q_L$, and $\delta L^2\ge1$ for large $L$. The lower bound follows from Lemma 2.1(c), as in the proof of Lemma 7.1 of `constructor_A5.md`: the determinant of the Hessian at a marked point is at least $c$ in modulus, and the density of $A_{f_1}(x)$ at $(s,0)$ is at least $c$ for $|s|\le1$ (in case (B) $k$ is half of the number of the marked points). $\square$

**Lemma 3.2.** For $p\in I$ let $E_p(x)=(Gf_2)(x)-d_pf_2(p)K_L(p,x)$ and $b_p(x)^2=\mathbb E_1E_p(x)^2$. There are numbers $\omega_p\ge0$ (depending on $f_1$ only) with $\sum_{p\in I}\omega_p\le36\,\mathcal E$ and $b_p(x)^2\le12\sum_{q\in I,q\ne p}K_L(q,x)^2+\omega_p$ for all $x\in S$.

*Proof.* Let $P,\Gamma_P^{-1},D$ be as in Section 6 of `constructor_A5.md`, $\mathbf e_p$ the unit vectors of $\mathbb R^I$, $K_x=(K_L(q,x))_{q\in I}$ and $\kappa_x=K_x-K_L(p,x)\mathbf e_p$. Then $E_p(x)=\langle v,(f_2(q))_q\rangle$ with $v=PDP\Gamma_P^{-1}\kappa_x+K_L(p,x)w_p$ and $w_p=PDP\Gamma_P^{-1}\mathbf e_p-D\mathbf e_p=PD(\Gamma_P^{-1}-1)\mathbf e_p-(1-P)D\mathbf e_p$. So $b_p(x)^2=\langle\Gamma v,v\rangle\le2\cdot6|\kappa_x|^2+2\langle\Gamma w_p,w_p\rangle$. On the range of $1-P$ the eigenvalues $\lambda$ of $\Gamma$ satisfy $(\lambda-1)^2>\frac14$; so $\operatorname{tr}(1-P)\le4\mathcal E$ and $\operatorname{tr}((1-P)\Gamma)\le\operatorname{tr}(1-P)+(\operatorname{tr}(1-P)\,\mathcal E)^{1/2}\le6\mathcal E$. As $\Gamma$ commutes with $P$,
$$\sum_p\langle\Gamma w_p,w_p\rangle=\sum_p\langle\Gamma PD(\Gamma_P^{-1}-1)\mathbf e_p,PD(\Gamma_P^{-1}-1)\mathbf e_p\rangle+\operatorname{tr}\big(D(1-P)\Gamma(1-P)D\big)\le\tfrac32\|\Gamma_P^{-1}-1\|_{HS}^2+6\mathcal E\le18\,\mathcal E,$$
because $|\lambda^{-1}-1|\le2|\lambda-1|$ for $\lambda\ge\frac12$, hence $\|\Gamma_P^{-1}-1\|_{HS}^2\le4\mathcal E+\operatorname{tr}(1-P)\le8\mathcal E$. Put $\omega_p=2\langle\Gamma w_p,w_p\rangle$. $\square$

---

## 4. Proof of Theorem I

**Step 1 (the two laws).** By Lemma 3.1 there is $K_0$, independent of $c_1$, such that $\mathcal A=\{k\le K_0\delta L^2\}$ satisfies $\mathbb E[k\mathbf 1_{\mathcal A}]\ge c_4\delta L^2$. On $\mathcal A$, $5\tau^2\|G\|_{HS}^2\le15K_0$, and $\tau\|G\|_{op}\le\frac18$ for large $L$. By the Chapman–Robbins inequality (Lemma 6.1 of `constructor_A5.md`), applied given $f_1$ to $f_2\mapsto N(\alpha f_1+\delta f_2)$, for $\mathsf Q=\mathbb E_1[N(U_1)-N(U_0)]$
$$\mathsf Q^2\le e^{15K_0}\operatorname{Var}(N(U_0)|f_1)\quad\text{on }\mathcal A.\tag{4.1}$$
(We may assume $\operatorname{Var}N(f_L)<\infty$.)

**Step 2 (Kac–Rice given $f_1$).** The covariance matrix of $(g_t,\nabla g_t)(x)$ given $f_1$ differs from $\operatorname{diag}(1,s_L^2,s_L^2)$ by at most $C\tau$. Let $z(x)=-\frac\alpha\delta A_{f_1}(x)$. Given $f_1$, the field $Y(t,x)=(U_t,\nabla U_t)(x)$ is Gaussian with $C^2$ paths, $Y(t,x)=0$ means $(g_t,\nabla g_t)(x)=z(x)$, and its density at $0$ satisfies
$$\mathsf p_{t,x}=\delta^{-3}p_{(g_t,\nabla g_t)(x)}(z(x))\le C\delta^{-3}e^{-c|z(x)|^2}.\tag{4.2}$$
So given $f_1$ the path $(U_t)$ is almost surely generic (Section 5 of `constructor_A5.md`; there is no boundary), and the Kac–Rice formula, also with signs and marks, holds for its events. The Jacobian has the modulus $|\partial_tU_t||\det\nabla^2U_t|$, $\partial_tU_t=\delta\tau\,Gf_2$. Given $f_1$ and $Y(t,x)=0$, a variable $\langle f_2,h\rangle$ has a variance $\le\|h\|^2$ and a mean of modulus $\le C\|h\||z(x)|$.

**Step 3 (events near a marked saddle).** *Let $V_p=B(p,r_1)$. If $r_1$ and then $\delta$ are small enough (independently of $L$), then for large $L$ and all $p\in I$*
$$\mathbb E_1\sum_{\mathsf e\in[0,1]\times V_p}j(\mathsf e)\ge c_5\tau-C\tau\int_{V_p}\delta^{-2}e^{-cd(x,p)^2/\delta^2}b_p(x)\,dx,\qquad c_5>0 .\tag{4.3}$$
We take $r_1\le\min(r_2,\frac{r_3}4)$. Call an event $\mathsf e=(t,x)$, $x\in V_p$, *good* if $\|\delta g_t\|_{C^3(B(p,10/a))}\le\frac{\epsilon_1}2$. At a good event $\varsigma_pU_t\circ\exp_p$ has $C^3$-distance at most $2\epsilon_1$ from $\mathsf u_{\varrho_p}$ (for small $\delta$); so by Section 2 $x$ is a saddle of $U_t$, $\varsigma_pU_t$ has a loop at $x$ in $B(p,8/\varrho_p)$, and there is no other event $(t,x')$ with $x'\in B(p,9/\varrho_p)$. By Lemma 5.1 of `constructor_A5.md` $j(\mathsf e)=1$ if $\varsigma_p$ times the critical value decreases at $t$, i.e. $j(\mathsf e)=j'(\mathsf e):=\beta_p\operatorname{sgn}\partial_tU_t(x)$. Hence
$$\mathbb E_1\sum j(\mathsf e)\ge\mathbb E_1\sum j'(\mathsf e)-2\,\mathbb E_1\#\{\mathsf e\in[0,1]\times V_p\text{ not good}\}.$$
Let $x=\exp_p(\delta w)$, $|w|\le r_1/\delta$. As $\nabla f_1(p)=0$ and $f_1$ is close to $\pm\mathsf u_{\varrho_p}$ near $p$: $z(x)=(\theta_p+O(\delta|w|^2),\,O(|w|))$ and $c|w|\le|z(x)|\le C(1+|w|)$.

*The sum of $j'$.* By the Kac–Rice formula with signs it is
$$\mathbb E_1\sum j'=\int_0^1\!\!\int_{V_p}\delta\tau\,\mathbb E_1\big[\beta_p(Gf_2)(x)\,|\det\nabla^2U_t(x)|\,\big|\,Y(t,x)=0\big]\,\mathsf p_{t,x}\,dx\,dt,\quad\beta_p(Gf_2)(x)=\operatorname{sgn}(\theta_p)f_2(p)K_L(p,x)+\beta_pE_p(x).$$
Under the condition $g_t(x)=\theta_p+O(\delta|w|^2)$, and $f_2(p)-g_t(x)=\langle f_2,h\rangle$ with $\|h\|\le C(\delta|w|+\tau)$; so $f_2(p)=\theta_p+\zeta$, and $\zeta$ has a conditional second moment at most $C(\delta+\tau)^2(1+|w|)^4$. $\nabla^2U_t(x)=\alpha\nabla^2f_1(x)+\delta\nabla^2g_t(x)$, where $|\nabla^2f_1(x)|\le C$ and $|\det\nabla^2f_1(x)|\ge c$ on $V_p$. So the conditional moments of $\det\nabla^2U_t(x)$ are at most $C(1+|w|)^C$, and for $|w|\le1$ and small $\delta$ the conditional mean of its modulus is at least $\frac c2$. For small $r_1$, $K_L(p,x)\ge\frac12$ on $V_p$. Since $\operatorname{sgn}(\theta_p)\theta_p\ge\frac12$, the first term contributes to the integrand at least $\delta\tau\,\mathsf p_{t,x}\,(c\mathbf 1\{|w|\le1\}-C(\delta+\tau)(1+|w|)^C)$. By (4.2), $\delta\,\mathsf p_{t,x}dx\le Ce^{-c|w|^2}dw$, and $\delta\,\mathsf p_{t,x}dx\ge c\,dw$ for $|w|\le1$. So the first term contributes at least $c\tau-C(\delta+\tau)\tau$. The second term contributes at most $C\tau\int_{V_p}\delta^{-2}b_p(x)(1+|w|)^Ce^{-c|w|^2}dx$ in modulus, because the conditional second moment of $E_p(x)$ is at most $Cb_p(x)^2(1+|w|)^2$.

*Events that are not good.* Given $f_1$ and $Y(t,x)=0$, the field $g_t\circ\exp_p$ on $\{|y|\le10/a\}$ is Gaussian; its mean has a $C^3$-norm of at most $C|z(x)|\le C(1+|w|)$, and the centred part $g^\circ$ satisfies $\mathbb E\|g^\circ\|_{C^3}\le C$, with variances of the derivatives at most $C$ (uniform Hölder bounds for the third derivatives, by (1) and $\|G\|_{op}\le\sqrt3$). $\delta$ times the mean is at most $C(\delta+r_1)\le\frac{\epsilon_1}4$ if $r_1$ and $\delta$ are small. By the Borell–TIS inequality $\|\delta g_t\|_{C^3}>\frac{\epsilon_1}2$ has conditional probability at most $Ce^{-c/\delta^2}$. With $\mathbb E_1(Gf_2)(x)^2\le3$ and the Cauchy–Schwarz inequality the Kac–Rice formula gives $\mathbb E_1\#\{\text{not good}\}\le C\tau e^{-c/\delta^2}\le C\tau\delta$. This proves (4.3).

In case (B) all functions $u\in\mathcal H$ satisfy $u(-x)=\sigma_Lu(x)$, hence also $f_1,f_2,Gf_2,U_t$. So near $-p$ the function $f_1$ has the pattern with the sign $\varsigma_{-p}=\sigma_L\varsigma_p$, the events in $V_{-p}=-V_p$ are the points $(t,-x)$ with $(t,x)$ an event in $V_p$, and $-\varsigma_{-p}\partial_tU_t(-x)=\beta_p\partial_tU_t(x)$. Hence (4.3) holds also for $V_{-p}$ with the same right-hand side.

**Step 4 (sum over the marked saddles).** Let $\Sigma=\sum_{p\in I}\mathbb E_1\sum_{\mathsf e\in[0,1]\times V_p}j(\mathsf e)$. The integral in (4.3) is at most $C(\int_{V_p}\delta^{-2}e^{-cd(x,p)^2/\delta^2}b_p^2dx)^{1/2}$. By the Cauchy–Schwarz inequality for the sum and Lemma 3.2
$$\Sigma\ge c_5\tau k-C\tau k^{1/2}\Big(\sum_{p\ne q\in I}w(p,q)+\mathcal E\Big)^{1/2},\qquad w(p,q)=\int_S\delta^{-2}e^{-cd(x,p)^2/\delta^2}K_L(q,x)^2dx .$$
$\iint w\,dp\,dq\le C\iint K_L(q,x)^2dx\,dq=CL^2Q_L$ (integrate first in $p$). So by Lemma 3.1 $\mathbb E[\sum w(p,q)+\mathcal E]\le C\delta^2L^2Q_L$, and
$$\mathbb E[\Sigma\mathbf 1_{\mathcal A}]\ge c_5\tau c_4\delta L^2-C\tau(\delta L^2)^{1/2}(\delta^2L^2Q_L)^{1/2}=c_4c_5(\delta L^2)^{1/2}-C\delta(L^2Q_L)^{1/2}.\tag{4.4}$$

**Step 5 (all other events).** Let $S^*=S\setminus\bigcup_{p\in I}V_p$, in case (B) $S^*=S\setminus\bigcup_{p\in I}(V_p\cup V_{-p})$, and let $\mathcal N_1$ be the number of the events with $x\in S^*$. With $b(x)^2=6\sum_{q\in I}K_L(q,x)^2\ge\mathbb E_1(Gf_2)(x)^2$, Step 2 and the Cauchy–Schwarz inequality
$$\mathbb E_1\mathcal N_1\le\int_{S^*}\delta\tau\,Cb(x)(1+|z|)(|\nabla^2f_1(x)|+1+|z|)^2\delta^{-3}e^{-c|z|^2}dx\le C\tau\int_{S^*}\delta^{-2}b\,(1+|\nabla^2f_1|)^2e^{-c'|z|^2}dx,$$
$$\mathbb E\mathcal N_1\le C\tau(\mathcal I_1\mathcal I_2)^{1/2},\quad\mathcal I_1=\mathbb E\int_S\delta^{-2}(1+|\nabla^2f_1|)^4e^{-c'|z|^2}dx,\quad\mathcal I_2=\mathbb E\int_{S^*}\delta^{-2}b^2e^{-c'|z|^2}dx .$$
By Lemma 2.1(b) for one point $\mathcal I_1\le C\delta^{-2}L^2\int_{\mathbb R^3}(1+|a'|)^4e^{-c'\alpha^2|a'|^2/\delta^2}da'\le C\delta L^2$. For $x\in S^*$ and $q\in I$, $\bar d(x,q)\ge r_1$. By the Kac–Rice formula for the critical points $q$ of $f_1$ with $|f_1(q)|\le2\delta$ and the mark $a'=A_{f_1}(x)$, and by Lemma 2.1(b) with $r=r_1$,
$$\mathcal I_2\le C\delta^{-2}\iint K_L(q,x)^2\int_{|s|\le2\delta}\int_{\mathbb R^3}(1+|a'|)^2e^{-c'\alpha^2|a'|^2/\delta^2}da'\,ds\,dq\,dx\le C\delta^{-2}\cdot\delta\cdot\delta^3L^2Q_L=C\delta^2L^2Q_L .$$
So $\mathbb E\mathcal N_1\le C\tau(\delta L^2)^{1/2}(\delta^2L^2Q_L)^{1/2}=C\delta(L^2Q_L)^{1/2}$.

**Step 6 (conclusion).** By Lemma 5.1 of `constructor_A5.md` $N(U_1)-N(U_0)$ is the sum of $j$ over all events, and $|j|\le1$. The discs $V_p$ (in case (B): $V_p,V_{-p}$), $p\in I$, are disjoint. So $\mathsf Q$ is at least $m_0$ times the right-hand side of the inequality for $\Sigma$ in Step 4, minus $\mathbb E_1\mathcal N_1$. By (4.4), Step 5 and $\delta Q_L^{1/2}\le\delta(1+Q_L)^{1/2}=\sqrt{c_1}\,\delta^{1/2}$
$$\mathbb E[\mathsf Q\mathbf 1_{\mathcal A}]\ge c_4c_5(\delta L^2)^{1/2}-C_6\,\delta(L^2Q_L)^{1/2}\ge\big(c_4c_5-C_6\sqrt{c_1}\big)(\delta L^2)^{1/2}.$$
The constants $c_4,c_5,C_6,K_0$ do not depend on $c_1$. Fix $c_1$ so small that $\delta\le c_1$ satisfies all smallness conditions in Lemma 3.1 and Step 3 and $C_6\sqrt{c_1}\le\frac12c_4c_5$. By (4.1) for $L\ge L_0$
$$\operatorname{Var}N(f_L)\ge\mathbb E\operatorname{Var}(N(U_0)|f_1)\ge e^{-15K_0}\big(\mathbb E[\mathsf Q\mathbf 1_{\mathcal A}]\big)^2\ge c\,\delta L^2=\frac{c\,c_1L^2}{1+Q_L}.\qquad\square$$

*Order of the choices:* $a,b$; $\epsilon_1,r_2$; $r_1$; $\delta_1$ and the smallness of $\delta$ in Step 3; $c_4,K_0,c_5,C_6$; $c_1$; $L_0$.

---

## 5. Remarks and sanity checks

1. *Consistency.* For spherical harmonics ($Q_L\asymp n$) the theorem gives $cn$, as Theorem G of `constructor_A5.md`; the choice $\delta=c_1/(1+Q_L)$ is then the choice $\delta\asymp1/n$ made there. For Kostlan's ensemble it gives $cn=cL^2$, which is the exact order (sheet N094).
2. *Why (4.3) is signed.* The count near a marked saddle in `constructor_A5.md` has an error of order $\delta$ without the factor $\tau$. This is smaller than the gain $c\tau$ only if $\delta^{3/2}L$ is small, that is, if $Q_L$ is much larger than $L^{2/3}$. For ensembles with $\gamma\ge\frac23$ this fails.
3. *Meaning of the formula.* $Q_L\ge c$, since $K_L(x_0,y)\ge\frac12$ for $d(x_0,y)\le c$. So $L^2/(1+Q_L)$ is of the order of $(4\pi L^2)^2/\iint K_L^2$, the participation ratio of the eigenvalues of the covariance operator. This is at most the dimension of the space in which $f_L$ lives. For this reason the theorem cannot reach the conjectured order $L^{2+o(1)}$ for spherical harmonics.
4. *Powers of $\delta$ and $L$.* Gain $(\delta L^2)^{1/2}$, errors $\delta(L^2Q_L)^{1/2}$. They are of the same order for $\delta=1/Q_L$.
5. *Other levels.* The proof uses level $0$ only in Section 2, where a critical point with the value $0$ and a loop is produced for every limit field. For a level $\ell\ne0$ and a monochromatic limit field one would need another pattern. This is not worked out.

## 6. Match with the sheet N096, and what stays open

The sheet: "Intermediate goals: … (b) $\operatorname{Var}N(f_n)\gtrsim n^\sigma$ with an explicit, larger $\sigma$. The same questions apply to every regular ensemble of [NS20]: an isometry-invariant Gaussian ensemble $(f_L)$ on the sphere $\mathbb S^2(L)$ of radius $L$, normalised, with covariance kernel $C^{3+\nu}$-smooth uniformly in $L$ and $|k_L(d)|\lesssim(1+d)^{-\gamma}$". Theorem I gives goal (b) for every regular ensemble with $\sigma=2\gamma$ if $\gamma<1$, every $\sigma<2$ if $\gamma=1$, and $\sigma=2$ if $\gamma>1$. *Open:* the conjectured order for spherical harmonics, and the true order for long-range ensembles.

## 7. Novelty and credit

*Known.* F. Nazarov, M. Sodin, J. Math. Phys. 61 (2020), 123302 (arXiv:2006.07730): $\operatorname{Var}N(f_L)\ge L^\sigma$ for every regular ensemble, with an unquantified $\sigma>0$; the notion of a regular ensemble, the resampling, the role of the near-critical saddles, the additive term at a saddle where a nodal arc returns to itself, and the compactness argument for local limits (their Lemma 2) are theirs. The Chapman–Robbins inequality and Kac–Rice bounds for changes of the topology along a path: Beliaev, McAuley, Muirhead (2020–2025).
*New as far as I can tell:* Theorem I.
*Searches:* those listed in `constructor_A2.md`, `constructor_A5.md`, `constructor_A6.md` and in `audit_hostile_B.md` (works that cite Nazarov–Sodin 2020 up to December 2026); no explicit exponent for regular ensembles was found.

## 8. Steps an auditor should attack hardest

1. Section 2: that $a,b$ and all constants are uniform over all limit fields, and that $\mathsf u_\varrho$ belongs to the support of the conditional law (Lemma 2.1(c)).
2. That Lemmas 4.1, 5.1, 6.1, 6.2 of `constructor_A5.md` do not use $\Delta u=-u$.
3. Step 3: the sign of $j$ at good events; the bound for events that are not good (Borell–TIS for the conditional field); that all errors carry the factor $\tau$.
4. Step 4: the integration in $p$ first, which replaces a supremum over $V_p$.
5. Step 6: $\delta\sqrt{Q_L}\le\sqrt{c_1\delta}$, and the order of the choices.
6. Case (B): that the symmetric events contribute with the same sign.

## 9. Proposed sheet text for N096 (LaTeX)

```latex
\textbf{Theorem (regular ensembles).} Let $(f_L)$ be a regular Gaussian ensemble on $\mathbb S^2(L)$ in the sense of \cite{NS20}, with covariance
$K_L$ and decay exponent $\gamma>0$, and let $Q_L=\int K_L(x_0,y)^2\,dy$. There are $c>0$ and $L_0$ with
\[
\operatorname{Var}N(f_L)\ge\frac{c\,L^2}{1+Q_L}\qquad(L\ge L_0).
\]
So $\operatorname{Var}N(f_L)\ge cL^{2\gamma}$ if $\gamma<1$, $\ge cL^2/\log L$ if $\gamma=1$, and $\ge cL^2$ if $\gamma>1$: goal (b) holds for every
regular ensemble with an explicit exponent. The same is true for ensembles with $f_L(-x)=\pm f_L(x)$ whose correlations decay in this way up to the antipodal
symmetry; for spherical harmonics $Q_L\asymp n$, and one obtains the bound $cn$ again. The proof is that of the bound $\operatorname{Var}N(f_n)\ge cn$, with
$\delta=c_1/(1+Q_L)$ and a compactness argument for the local limits of the ensemble.
```

## Errata after the audit

Added on 22 December 2026, 03:02 PT, when parts F and G were recorded. The text above is unchanged (md5 c0f4d687f03090871bb2ba1853310fc5). No theorem, lemma or proof is affected.

1. (F3 of `audit_hostile_F.md`; Section 7.) Beliaev, McAuley and Muirhead do not use the Chapman–Robbins inequality. The scheme (compare the mean count under two laws of the field that are close to each other) is theirs (Probab. Math. Phys. 3 (2022), 105–144, Section 2.3), with the total variation distance and a lemma of S. Chatterjee (Ann. Probab. 47 (2019), 2140–2171).
2. (Section 4.) The constant $C_6$ depends on $r_1$ (through Lemma 2.1(b)), which is chosen before; so the order of the choices is correct.
3. (Section 1, remark.) The bound depends on the decay only through $Q_L$. For the normalised sum of all spherical harmonics of degree between $aL$ and $L$, $0\le a<1$, with independent standard Gaussian coefficients, one has $Q_L=4\pi L^2/D_L$ with the number $D_L\sim(1-a^2)L^2$ of the coefficients. So $Q_L$ is bounded and the bound is $cL^2$, although the decay exponent is $\gamma=1$ because of the antipodal point.
4. (Section 9.) The proposed text is replaced by Theorem 4 of the sheet N096 and item (10) of the sheet N094.
