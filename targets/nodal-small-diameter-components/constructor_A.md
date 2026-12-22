Curated by Paata Ivanisvili

# The number of nodal components of small diameter of random spherical harmonics: variance of exact order $n^2\log n$ and a central limit theorem for diameters close to the minimal one (N088)

Constructor A. Started Tuesday 22 December 2026, 04:34 PT.

**Status: PROVED (audit and blind reconstruction pending), given the verified theorem of `targets/nodal-small-components-clt`.** For the number $N_\rho(f_n)$ of nodal components of diameter at most $\rho/n$ that theorem gives $\operatorname{Var}N_\rho(f_n)=576\,b_\rho^2\,n^2\log n+O(n^2)$, and asymptotic normality if $b_\rho\ne0$. Whether $b_\rho\ne0$ was open. Here it is proved that $b_\rho<0$ for all $\rho$ in an interval $(2j,2j+\eta_0]$; $2j$ is the smallest value for which such components exist for large $n$.
**Not claimed:** $b_\rho\neq0$ for larger $\rho$ (simulations: $b_\rho<0$ for all values that were tried); a value of $\eta_0$ (the proof is asymptotic for $\rho\downarrow2j$); anything about the number of all components.

---

## 1. Claims

*Notation.* $f_n$ is the random spherical harmonic of degree $n$ (centred Gaussian on the unit sphere $\mathbb S^2$, covariance $P_n(\cos\angle(x,y))$), and $N_\rho(f_n)$ is the number of connected components of $\{f_n=0\}$ of diameter at most $\rho/n$ (geodesic distance). $j=2.4048\ldots$ is the first positive zero of $J_0$. $g$ is the random plane wave (covariance $J_0(|x-y|)$ on $\mathbb R^2$). For $T\in\mathbb R$ let $\nu_\rho(T)$ be the mean number, per unit area, of the components of diameter at most $\rho$ of the zero set of $g(y)+T\cos(y_1+\varphi)$, where $\varphi$ is independent of $g$ and uniform on $[0,2\pi]$. For $\rho>2j$ the limit
$$b_\rho=\tfrac83\lim_{T\to0}T^{-4}\big(\nu_\rho(T)-\nu_\rho(0)\big)$$
exists ([S, Theorem 1(a)]; "[S, …]" is `targets/nodal-small-components-clt/constructor_A.md`, verified).

> **Theorem 1.** There is an absolute $\eta_0>0$ such that for every $\rho$ with $2j<\rho\le2j+\eta_0$:
> (a) $b_\rho<0$. Moreover, with $\eta=\rho-2j$ and an absolute $c>0$,
> $$b_\rho\le-c\Big(\frac{\log(1/\eta)}{\log\log(1/\eta)}\Big)^2\nu_\rho(0).$$
> (b) $\operatorname{Var}N_\rho(f_n)=576\,b_\rho^2\,n^2\log n+O_\rho(n^2)$ with $b_\rho^2>0$.
> (c) $\big(N_\rho(f_n)-\mathbb EN_\rho(f_n)\big)/\sqrt{\operatorname{Var}N_\rho(f_n)}$ converges in law to the standard normal law as $n\to\infty$; the Wasserstein distance is at most $C_\rho/\sqrt{\log n}$.

(b) and (c) follow from (a) and [S, Theorem 1(c), (d)]. For $\rho<2j$ and large $n$ there are no components of diameter at most $\rho/n$.

## 2. Claim ledger and idea

| Claim | Tag |
|---|---|
| Section 3: formula for $b_\rho$ through critical points (Prop. 3.4) | [proved] |
| Section 4: components of nearly minimal diameter (Lemmas 4.2–4.4) | [proved] |
| Section 5: law of the modes; averages over rotations; removal of the free modes | [proved] |
| Section 6: sign (Prop. 6.1) | [proved] |
| Theorem 1 | [proved], given [S, Theorem 1] |
| $b_\rho<0$ for all $\rho>2j$ | [numerical], 8.1 |

*Idea.* The method of `targets/nodal-short-components` ([N], the same theorem for the length) is used up to a point: $b_\rho$ is the fourth-order response of the density of small components to a small plane wave; each small component is counted through the critical points inside it; so $3b_\rho/\nu_\rho(0)$ is the mean of a polynomial $\Phi$ of degree $4$ in the Fourier–Bessel modes $a_k$ at a critical point, under the law of the modes given that the point is enclosed by a small component. A component of diameter at most $2j+\eta$ is nearly a circle, and up to a small error its diameter is $2j+2\max_\theta(\delta_e+E_o)$, where $\delta_e$ is linear in the even modes and $E_o$ is quadratic in the odd modes. So even modes with $J_k(j)\gg\eta$ and odd modes with $J_k(j)^2\gg\eta$ are pinned near $0$, and the higher modes are free. In contrast to the length, the constraint is one-sided and couples the phases, and the even mode at the threshold cannot be compared with its free law. Three observations replace this:
(i) *Scale invariance.* If $\mathsf e$ and $\mathsf o$ count the even and the odd modes below the threshold and $\mathsf Y=\mathsf e+\mathsf o$, then $a_0^2+2\sum|a_k|^2\approx2\mathsf Y$, and the mean of $3\Phi$ becomes that of $6(\mathsf o-Z)^2-\frac34a_0^4-\frac94\sum|a_k|^4$ with $Z$ the sum of the odd $|a_k|^2$. Whatever the even threshold mode does, this is at most $6(\mathsf o-Z)^2-\frac97(\mathsf Y-Z)^2-\frac98Z^2$.
(ii) *Twice as many even modes are pinned as odd ones*, so $\mathsf Y\approx3\mathsf o$, and this bound is at most $-\frac{39}7\mathsf o^2$ for $0\le Z\le\mathsf o$.
(iii) *$Z$ is stochastically smaller than in the free field.* For fixed odd modes the admissible even modes form a convex set. Its Gaussian measure is a log-concave function of $E_o$, and it does not change if $E_o$ is rotated. So it increases if $E_o$ is replaced by its mean, and it decreases if the odd modes are multiplied by a factor larger than $1$.

---

## 3. The formula for $b_\rho$

In the rest of the paper we are in the plane. $c,C$ are positive absolute constants that may change. $\rho=2j+\eta$ with $0<\eta\le\eta_1$, $\eta_1<1$ a small absolute constant.

*Modes.* A *solution* is a real function $u\not\equiv0$ on $\mathbb R^2$ with $\Delta u=-u$. For a point $p$ let $a_k(p)$, $k\in\mathbb Z$, be its modes at $p$: $u(p+re^{i\theta})=\sum_ka_k(p)J_k(r)e^{ik\theta}$, $a_{-k}=(-1)^k\overline{a_k}$. For $u=g$, $a_0(p)$ is a real standard Gaussian variable and $a_k(p)$, $k\ge1$, are independent complex Gaussian variables with the density $\frac1\pi e^{-|z|^2}$, independent of $a_0(p)$. We have $\nabla u(p)=(\operatorname{Re}a_1,-\operatorname{Im}a_1)$, and if $\nabla u(p)=0$, then $\det\nabla^2u(p)=\frac14(a_0^2-|a_2|^2)$. For $x=(a_0,(a_k)_{k\ge2})$, $a_0\in\mathbb R$, $a_k\in\mathbb C$, let $u_x=\sum_{k\ne\pm1}a_kE_k$, $E_k=J_k(r)e^{ik\theta}$. $\mathsf P$, with expectation $\mathsf E$, is the law of $x$ under which all $a_k$ are independent and distributed as above. This is the law of the modes of $g$ at $0$ given $\nabla g(0)=0$.

*Curves.* A closed nodal curve $\gamma$ of $u$ is a component of $\{u=0\}$ that is a smooth Jordan curve with $\nabla u\ne0$ on $\gamma$; $D(\gamma)$ is the bounded component of $\mathbb R^2\setminus\gamma$. $\mathcal C_\rho(u)$ is the set of closed nodal curves of diameter at most $\rho$.

**Lemma 3.1.** For every solution $u$ and $\gamma\in\mathcal C_\rho(u)$: $u\neq0$ in $D(\gamma)$ and $\pi j^2\le|D(\gamma)|\le\frac\pi4\rho^2$. The sets $D(\gamma)$, $\gamma\in\mathcal C_\rho(u)$, are pairwise disjoint.

*Proof.* By the isodiametric inequality $|D(\gamma)|\le\frac\pi4\rho^2<2\pi j^2$. Every nodal domain $\Omega\subset D(\gamma)$ has the first Dirichlet eigenvalue $1$, so $|\Omega|\ge\pi j^2$ by the Faber–Krahn inequality; hence there is exactly one. By the mean value property $u$ takes both signs near each of its zeros, so a zero in $D(\gamma)$ would give two nodal domains in $D(\gamma)$. Two curves in $\mathcal C_\rho(u)$ are not nested, since a curve inside $D(\gamma)$ would consist of zeros. $\square$

So there is at most one $\gamma\in\mathcal C_\rho(u_x)$ with $0\in D(\gamma)$; call it $\gamma_0(x)$. Let
$$\mathfrak D(x)=\frac1{4\pi}\big(a_0^2-|a_2|^2\big)\mathbf 1\{\gamma_0(x)\text{ exists}\} .$$
$\mathfrak D$ is invariant under $a_k\mapsto e^{ik\alpha}a_k$ (rotation about $0$), and $\mathfrak D(tx)=t^2\mathfrak D(x)$ for real $t\neq0$.

**Lemma 3.2 (index formula).** Let $w_k=\cos(\varphi+\frac{k\pi}2)$ and $w'=(w_0,(w_k)_{k\ge2})$. For all $T\in\mathbb R$: $\nu_\rho(T)=\mathbb E_\varphi\,e^{-T^2w_1^2}\,\mathsf E\,\mathfrak D(x+Tw')$. In particular $\nu_\rho(0)=\mathsf E\mathfrak D$.

*Proof.* Let $G=g+T\cos(y_1+\varphi)$. The function $\cos(y_1+\varphi)$ has the modes $w_k$ at $0$ (Jacobi–Anger). Almost surely $0$ is a regular value of $G$ and all critical points of $G$ are non-degenerate. Let $\gamma\in\mathcal C_\rho(G)$. On $\gamma$ the field $\nabla G$ is normal to $\gamma$, without zeros, and points into $D(\gamma)$ at all points of $\gamma$ or out of it at all points. By the Poincaré–Hopf theorem $\sum\operatorname{sgn}\det\nabla^2G(p)=1$, the sum over the critical points $p$ of $G$ in $D(\gamma)$. So the density of $\mathcal C_\rho(G)$ (per unit area, averaged over $\varphi$; then $G$ is stationary) equals the density of $\sum_p\operatorname{sgn}\det\nabla^2G(p)\,\mathbf 1\{p\in D(\gamma)\text{ for one }\gamma\in\mathcal C_\rho(G)\}$, because both sums attribute the mass $1$ to each $\gamma$, within bounded distance of $\gamma$. By the Kac–Rice formula for the critical points with a bounded mark (Azaïs, Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Theorem 6.4) this density is $\mathbb E_\varphi\,p_{\nabla G(0)}(0)\,\mathbb E[\det\nabla^2G(0)\mathbf 1\{0\in D(\gamma)\text{ for one }\gamma\in\mathcal C_\rho(G)\}\,|\,\nabla G(0)=0]$. Here $\nabla G(0)=(\operatorname{Re}A_1,-\operatorname{Im}A_1)$, $A_1=a_1+Tw_1$, has the density $\frac1\pi e^{-T^2w_1^2}$ at $0$, and given $A_1=0$ the other modes of $G$ at $0$ are $a_k+Tw_k$. $\square$

**Lemma 3.3 (stability).** Let $M\ge2$, let $x$ have the law $\mathsf P$, possibly shifted by $T(w_k)_{k<M}$, $|T|\le1$, and let $\tilde x$ be obtained from $x$ by replacing $a_k$, $k\ge M$, by an independent copy, by $0$, or by $a_k+Tw_k$. Then $\mathsf E|\mathfrak D(x)-\mathfrak D(\tilde x)|^2\le Ce^{-cM\log M}$. In particular $\|\mathfrak D-\mathsf E[\mathfrak D|(a_k)_{k<M}]\|_2\le Ce^{-cM\log M}$.

*Proof.* We may assume that $M\ge M_0$; then $a_0,a_2$ are the same for $x$ and $\tilde x$. Let $\delta=e^{-c_0M\log M}$ with a small $c_0$, $\beta=\delta^{1/4}$, $Q=\delta^{-1/40}$, $r_0=\delta^{c_1}$ with a small $c_1$. Let $u=u_x$, $\tilde u=u_{\tilde x}$, $B=B(0,12)$. Since $\|E_k\|_{C^2(B)}\le C^k/k!$, (0) $\|u-\tilde u\|_{C^2(B)}\le\delta$ holds with probability at least $1-\delta$. Consider also (1) $\|u\|_{C^2(B)}\le Q$; (2) $|a_0|\ge2Qr_0^2$; (3) $|u|+|\nabla u|\ge\beta$ on $B\setminus B(0,r_0)$; (4) there are no $p,q\in B\setminus B(0,r_0)$ with $\big||p-q|-\rho\big|\le\delta^{1/2}$ and $u(p)=u(q)=\partial_\perp u(p)=\partial_\perp u(q)=0$, where $\partial_\perp$ is the derivative orthogonal to $p-q$.
*Probabilities.* (1) fails with probability $\le Ce^{-cQ^2}$, (2) with probability $\le2Qr_0^2$. For distinct points $p,q\ne0$ the Gaussian vector $(g(p),g(q),\partial_\perp g(p),\partial_\perp g(q),\nabla g(0))$ is non-degenerate: otherwise $e^{ip\cdot\xi}\ell_1(\xi)+e^{iq\cdot\xi}\ell_2(\xi)+\ell_3(\xi)=0$ for all $\xi$ on the unit circle, with $\ell_1=s_1+it_1\,\mathsf n\cdot\xi$, $\ell_2=s_2+it_2\,\mathsf n\cdot\xi$, $\ell_3=it\cdot\xi$ not all zero. This extends to complex $\xi=(\cos\vartheta,\sin\vartheta)$; as $\operatorname{Im}\vartheta\to\infty$ with $\operatorname{Re}\vartheta$ fixed (generic), the moduli of the three exponentials grow at different doubly exponential rates, so $\ell_1=\ell_2=\ell_3=0$ on the circle, a contradiction. The same argument applies to $(g(p),\nabla g(p),\nabla g(0))$, $p\ne0$. The determinants of the covariance matrices are real-analytic, so by Łojasiewicz' inequality they are at least $c(|p||q|)^{C}$ on the compact set $\{p,q\in\overline B,\,3\le|p-q|\le6\}$, and at least $c|p|^C$ on $\overline B$. Therefore the conditional densities given $\nabla g(0)=0$ are at most $Cr_0^{-C}$ for $|p|,|q|\ge r_0$; deterministic shifts do not matter. If (1) holds and (3) fails, then $|u|,|\nabla u|\le3\beta$ at a point of a $\beta/Q$-net: probability $\le C(Q/\beta)^2\beta^3r_0^{-C}\le\delta^{1/6}$. If (1) holds and (4) fails, then the four quantities are at most $CQ\delta^{1/2}$ at one of $C\delta^{-3/2}$ points $(p,q)$ (a $\delta^{1/2}$-net of a set of volume $\le C\delta^{1/2}$ in $\mathbb R^4$): probability $\le C\delta^{-3/2}(Q\delta^{1/2})^4r_0^{-C}\le\delta^{1/4}$. (Take $c_1$ small.)
*On the event (0)–(4)*: since $\nabla u(0)=0$, $|u-a_0|\le\frac12Qr_0^2$ on $B(0,r_0)$, so $|u|\ge Qr_0^2\ge\beta$ there and $|u|+|\nabla u|\ge\beta$ on $B$. So the zero sets of $u+s(\tilde u-u)$, $0\le s\le1$, move in $B(0,11)$ with speed at most $2\delta/\beta$. The closed nodal curves of $u$ of diameter at most $6$ that enclose $0$ correspond to those of $\tilde u$; they stay outside $B(0,\frac{r_0}2)$, and their diameters change by at most $4\delta^{3/4}<\delta^{1/2}$. If $\operatorname{diam}\gamma=|p-q|$, $p,q\in\gamma$, then $\partial_\perp u(p)=\partial_\perp u(q)=0$; so by (4) no such curve of $u$ has a diameter in $[\rho-\delta^{1/2},\rho+\delta^{1/2}]$. Hence $\gamma_0(x)$ exists if and only if $\gamma_0(\tilde x)$ exists, and $\mathfrak D(x)=\mathfrak D(\tilde x)$. On the complement, of probability at most $\delta^{c}$, use the Cauchy–Schwarz inequality and $|\mathfrak D|\le a_0^2+|a_2|^2$. $\square$

**Proposition 3.4.** For $m\ge2$ let
$$X_{\varphi,m}=w_0a_0+\sum_{2\le k\le m}2w_k\operatorname{Re}a_k,\qquad Y_{\varphi,m}=\tfrac12w_0^2+\sum_{1\le k\le m}w_k^2,\qquad:\!X^4\!:\;=X^4-12X^2Y+12Y^2 .$$
Then $L_m=\mathbb E_\varphi\mathsf E[\mathfrak D:\!X_{\varphi,m}^4\!:]$ converges as $m\to\infty$, $|L_m-L_\infty|\le Ce^{-cm\log m}$, and $b_\rho=\frac19L_\infty$.

*Proof.* This is [N, Prop. 4.4] with Lemma 3.3 in place of [N, Lemma 4.3]; we repeat the argument. Let $\sum_q\frac{T^q}{q!}:\!X^q\!:$ be the expansion of $\exp(TX-T^2Y)$. The variance of $X=X_{\varphi,m}$ is $2Y_{\varphi,m}-2w_1^2$; so $\exp(TX-T^2Y)=e^{-T^2w_1^2}\sum_q\frac{T^q}{q!}X^{:q:}$ with the Wick (Hermite) powers $X^{:q:}$ with respect to $\mathsf P$, and $:\!X^2\!:\;=X^{:2:}-2w_1^2$, $:\!X^4\!:\;=X^{:4:}-12w_1^2X^{:2:}+12w_1^4$. Let $|T|\le\frac14$ and $T^2(2m+3)\le\frac12$. By Lemma 3.2, Lemma 3.3 with $M=m+1$ and the Cameron–Martin formula for $a_0,a_2,\dots,a_m$,
$$\nu_\rho(T)=\mathbb E_\varphi\mathsf E[\mathfrak D\exp(TX_{\varphi,m}-T^2Y_{\varphi,m})]+O(e^{-cm\log m}).$$
The terms with $q\ge6$ contribute $O((T^2m)^3)$, because $\|X^{:q:}\|_2\le\sqrt{q!}(2Y)^{q/2}$ and $2Y\le2m+1$; odd $q$ contribute $0$, since $X_{\varphi+\pi,m}=-X_{\varphi,m}$.
*$q=2$.* By the invariance under rotations and $\mathbb E_\varphi w_k^2=\frac12$, $\mathbb E_\varphi\mathsf E[\mathfrak D:\!X_{\varphi,m}^2\!:]=\mathsf E[\mathfrak D(\frac12a_0^2+\sum_{2\le k\le m}|a_k|^2-m-\frac12)]$. For $m'>m$ let $\mathfrak D^{(m')}$ be $\mathfrak D$ with $a_k$ replaced by $0$ for $k>m'$. It is homogeneous of degree $2$ in $2m'-1$ real standard Gaussian coordinates $y$ with $|y|^2=a_0^2+2\sum_{2\le k\le m'}|a_k|^2$, so $\mathsf E[\mathfrak D^{(m')}(|y|^2-2m'-1)]=0$. By Lemma 3.3 $\mathsf E[\mathfrak D(\frac12a_0^2+\sum_{2\le k\le m'}|a_k|^2-m'-\frac12)]\to0$ as $m'\to\infty$. So the coefficient equals $-\sum_{k>m}\mathsf E[\mathfrak D(|a_k|^2-1)]=O(e^{-cm\log m})$, since $|a_k|^2-1$ is orthogonal to the functions of $(a_l)_{l<k}$.
*$q=4$.* For $m<m'$ the difference $:\!X_{\varphi,m'}^4\!:-:\!X_{\varphi,m}^4\!:$ is a combination with bounded coefficients of Wick products of two or four modes, at most $CM^3$ of them with the largest index $M$, for each $M\in(m,m']$; each is orthogonal to the functions of $(a_l)_{l<M}$. So $|L_{m'}-L_m|\le\sum_{M>m}CM^3e^{-cM\log M}$.
Altogether $\nu_\rho(T)=\nu_\rho(0)+\frac{T^4}{24}L_\infty+O(e^{-cm\log m})+O((T^2m)^3)$; take $m=\lceil\log\frac1{|T|}\rceil$. So $b_\rho=\frac83\cdot\frac1{24}L_\infty$. $\square$

---

## 4. Components of nearly minimal diameter

*Constants.* $J_k(j)=\frac{(j/2)^k}{k!}(1+O(\frac1k))$ is decreasing in $k\geq2$. Let
$$K=K(\eta)=\max\{k\ge2:J_k(j)\ge\eta\},\qquad K_1=K^3 .$$
Then $K\log K=(1+o(1))\log\frac1\eta$ and $K=(1+o(1))\frac{\log(1/\eta)}{\log\log(1/\eta)}$ as $\eta\downarrow0$. From now on $\eta$ is small, and $K_1^C$ stands for a power of $K_1$ that may change; so $K_1^C\eta^{0.01}\le1$. For $k\ge2$ let
$$\Lambda_k=\frac{J_k'(j)}{J_k(j)},\qquad\mu_k=\frac{2\pi}j\big(k^2+1+2j\Lambda_k\big)\Big(\frac{J_k(j)}{J_1(j)}\Big)^2 .$$
$J_k$ increases on $[0,j]$ for $k\ge2$ and $rJ_k'=kJ_k-rJ_{k+1}$; so $0<\Lambda_k\le\frac kj$ and
$$\tfrac{2\pi}jk^2\Big(\frac{J_k(j)}{J_1(j)}\Big)^2\le\mu_k\le Ck^2J_k(j)^2 . \tag{4.1}$$
For $x$ with $a_0\ne0$ and $2\le k\le K_1$ put $d_k=\frac{a_k}{a_0}\frac{J_k(j)}{J_1(j)}$, and
$$\delta_e=\sum_{k\text{ even}}2\operatorname{Re}(d_ke^{ik\theta}),\quad\delta_o=\sum_{k\text{ odd}}2\operatorname{Re}(d_ke^{ik\theta}),\quad E(\delta)=\delta\,\delta^\Lambda+\frac{\delta^2+\delta'^2}{2j},\quad E_o=E(\delta_o),\ E_e=E(\delta_e),$$
where $\delta^\Lambda=\sum2\operatorname{Re}(\Lambda_kd_ke^{ik\theta})$ for $\delta=\sum2\operatorname{Re}(d_ke^{ik\theta})$; all sums are over $2\le k\le K_1$. $E(\delta)$ is a quadratic form in $\delta$. With $\|\delta\|_\sharp=\max_\theta(|\delta|+|\delta'|+|\delta^\Lambda|)\le C\sum k|d_k|$ we have
$$|E(\delta)|\le C\|\delta\|_\sharp^2,\qquad|E(\delta+\hat\delta)-E(\delta)|\le C(\|\delta\|_\sharp+\|\hat\delta\|_\sharp)\|\hat\delta\|_\sharp,\qquad k|d_k|\le C\sqrt{\mu_k}\,\Big|\frac{a_k}{a_0}\Big| .\tag{4.2}$$
By Parseval the mean over $\theta$ of $E(\delta)$ is $\sum|d_k|^2(2\Lambda_k+\frac{1+k^2}j)=\frac1{2\pi}\sum\mu_k|\frac{a_k}{a_0}|^2$. Let
$$\mathcal Q(x)=\sum_{2\le k\le K_1}\mu_k\Big|\frac{a_k}{a_0}\Big|^2,\qquad\mathcal W(x)=2\max_\theta\big(\delta_e(\theta)+E_o(\theta)\big).$$

**Lemma 4.1.** Let $\delta_e+E_o\le\frac s2$ on $[0,2\pi]$. Then the mean of $E_o$ is at most $\frac s2$, i.e. $\sum_{k\text{ odd}}\mu_k|\frac{a_k}{a_0}|^2\le\pi s$; $\sum_{k\text{ odd}}k^2|d_k|^2\le Cs$; and $|d_k|\le Cs$ for even $k$.

*Proof.* $\psi=\frac s2-\delta_e-E_o\ge0$ has the mean $\hat\psi_0=\frac s2-\hat E_{o,0}\ge0$. This gives the first claim, and (4.1) gives the second. As $\psi\ge0$, all its Fourier coefficients satisfy $|\hat\psi_k|\le\hat\psi_0\le\frac s2$. For even $k$, $\hat\psi_k=-d_k-\hat E_{o,k}$, and $|\hat E_{o,k}|$ is at most the mean of $|E_o|$, which is at most $C\sum_{k\text{ odd}}k^2|d_k|^2\le Cs$. $\square$

$x$ is *typical* if $|a_0|\ge e^{-K_1}$ and $|a_k|\le(k+1)K_1$ for $k=0$ and all $k\ge2$. $\mathsf P\{x\text{ not typical}\}\le2e^{-K_1}$. For typical $x$ let $P=u_x/a_0-J_0(|\cdot|)=\sum_{k\ge2}2\operatorname{Re}(\frac{a_k}{a_0}J_k(r)e^{ik\theta})$. For $2\le k\le K_1$ we have $(\log J_k)'\le\frac kr$, so $J_k(r)\le CJ_k(j)$ for $r\le j+\frac1{K_1}$, and $\|J_k(r)e^{ik\theta}\|_{C^4(B(0,j+1/K_1))}\le CK_1^4J_k(j)$; and $\sum_{k>K_1}(k+1)K_1e^{K_1}\frac{C^k}{k!}\le e^{-K_1}$. Hence
$$\|P\|_{C^4(B(0,j+1/K_1))}\le K_1^C\max_{2\le k\le K_1}|d_k|+e^{-K_1}\qquad(x\text{ typical}).\tag{4.3}$$

**Lemma 4.2 (nearly circular).** Let $x$ be typical and suppose that $\gamma=\gamma_0(x)$ exists. Then $\|P\|_{C^4(B(0,j+1/K_1))}\le\eta^{1/8}$ and $\gamma=\{r=j+\delta(\theta)\}$ with $\|\delta\|_{C^3}\le C\eta^{1/8}$.

*Proof.* Let $u=u_x$, $D=D(\gamma)$.
*Step 1 (discs).* The convex hull $\mathcal K$ of $\gamma$ has diameter at most $2j+\eta$, so its perimeter, $\pi$ times its mean width, is at most $\pi(2j+\eta)$; its area is at least $\pi j^2$. By Bonnesen's inequality its circumradius is at most $j+C\sqrt\eta$. So $D\subset B^+:=B(c,j+C\sqrt\eta)$ for some $c$. The function $v=u\mathbf 1_D$ is Lipschitz, belongs to $H^1_0(B^+)$, and $\int|\nabla v|^2=\int v^2$. Let $\phi=J_0(j|\cdot-c|/(j+C\sqrt\eta))$ on $B^+$ be the first Dirichlet eigenfunction of $B^+$; its eigenvalue $\lambda_1$ satisfies $1-C\sqrt\eta\le\lambda_1\le1$, and the second eigenvalue is at least $2$. Write $v=\alpha\phi+z$ with $z\perp\phi$ in $L^2$. Then $\alpha^2(1-\lambda_1)\|\phi\|_2^2=\|\nabla z\|_2^2-\|z\|_2^2\ge\frac12\|\nabla z\|_2^2$, so $\alpha\ne0$ and $\|z\|_{H^1}\le C\eta^{1/4}|\alpha|$.
We claim that $B(c,j-s)\subset D$ for $s=\eta^{1/7}$. Suppose that $y\in B(c,j-s)\setminus D$. The set $\mathbb R^2\setminus D$ is closed, connected and unbounded. So the component of $(\mathbb R^2\setminus D)\cap\overline{B(y,s/2)}$ that contains $y$ meets $\partial B(y,s/2)$. Its projection to one of the coordinate axes is an interval of length at least $s/4$. On each line $\ell$ orthogonal to this axis over this interval there is a point where $v=0$, that is, $|z|=|\alpha|\phi\ge c|\alpha|s$; and $z^2\le\int_\ell(z^2+|\nabla z|^2)$ at every point of $\ell$. Integration over the interval gives $c\alpha^2s^3\le\|z\|_{H^1}^2\le C\eta^{1/2}\alpha^2$, which is false for small $\eta$.
So $\|u/\alpha-J_0(|\cdot-c|)\|_{L^2(B(c,j-s))}\le C\eta^{1/4}$. This function solves $\Delta h+h=0$, so its $C^4$ norm on $B(c,j-\frac14)$ is at most $C\eta^{1/4}$.
*Step 2 (critical points).* Since $J_0'<0$ on $(0,j-\frac14]$ and $J_0''(0)=-\frac12$, $u$ has exactly one critical point $p$ in $B(c,j-\frac14)$, and $|p-c|\le C\eta^{1/4}$. Let $a_k(p)$ be the modes of $u$ at $p$; $a_1(p)=0$. Then
$$|a_k(p)|\le C(k+1)K_1\ (k\ge0),\qquad|a_0(p)|\ge ce^{-K_1}. \tag{4.4}$$
The first bound follows from the addition theorem $a_k(p)=\sum_l\pm e^{i(\dots)}J_{k-l}(|p|)a_l$ and $|p|\le3j$. For the second one, $|a_0(p)|=|u(p)|\ge\frac12|\alpha|$ by Step 1, and $\sup_D|u|\le e\sup_y\|p_1(y,\cdot)\|_{L^2(\mathbb R^2)}\|u\|_{L^2(D)}\le C|\alpha|$ with the heat kernel $p_1$, because $u|_D=e\cdot e^{\Delta_D}u|_D$; finally $|u(0)|=|a_0|\ge e^{-K_1}$ and $0\in D$.
*Step 3 (all modes at $p$).* In polar coordinates at $p$, $h=u/a_0(p)-J_0(r)=\sum_{k\ge2}2\operatorname{Re}(\sigma_ke^{ik\theta})J_k(r)$, $\sigma_k=a_k(p)/a_0(p)$. By Steps 1 and 2, $B(p,r_*)\subset D$ with $r_*=j-2\eta^{1/7}$, and $u/a_0(p)>0$ in $D$ by Lemma 3.1. So $h\ge-J_0(r_*)$ on the circle of radius $r_*$ about $p$; since $h$ has mean $0$ there, $\frac1{2\pi}\int|h|d\theta\le2J_0(r_*)$, and therefore $|\sigma_k|J_k(r_*)\le2J_0(r_*)\le C\eta^{1/7}$ for every $k\ge2$.
*Step 4.* For $2\le k\le K_1$ and $r_*\le r\le j+\frac1{K_1}$ we have $J_k(r)\le J_k(r_*)(r/r_*)^k\le CJ_k(r_*)$; for $k>K_1$ we use (4.4) and $\|J_ke^{ik\theta}\|_{C^4(B(p,3))}\le C^k/k!$. As for (4.3), $P_p=u/a_0(p)-J_0(|\cdot-p|)$ satisfies $\|P_p\|_{C^4(B(p,j+1/K_1))}\le K_1^C\eta^{1/7}+e^{-K_1}\le\eta^{1/8}$. As $\nabla P_p(p)=0$ and $|\nabla J_0(|\cdot-p|)|\ge c|\cdot-p|$ on this disc, $p$ is the only critical point of $u$ in it. The disc contains $D$, so it contains the critical point $0$ of $u$. Hence $p=0$ and $P=P_p$.
*Step 5.* $\gamma\subset\{|r-j|\le C\eta^{1/7}\}$ by Steps 1 and 2. There the equation $J_0+P=0$ has exactly one solution $r=j+\delta(\theta)$ for each $\theta$, and $\|\delta\|_{C^3}\le C\eta^{1/8}$. This graph is a closed curve in the zero set, so it is $\gamma$. $\square$

**Lemma 4.3 (length and diameter).** Let $x$ be typical and $\|P\|_{C^4(B(0,j+1/K_1))}\le\varepsilon\le\eta^{1/9}$. In $\{|r-j|\le\frac1{2K_1}\}$ the zero set of $u_x$ is one closed curve $\gamma=\{r=j+\delta(\theta)\}$, $\gamma$ is convex, and
$$|\gamma|=2\pi j+\mathcal Q(x)+O(\varepsilon^3+e^{-K_1}),\qquad\operatorname{diam}\gamma=2j+2\max_\theta\big(\delta_e+E_o+E_e\big)+O(\varepsilon^3+e^{-K_1}).$$

*Proof.* The first statements follow from the implicit function theorem ($\|\delta\|_{C^3}\le C\varepsilon$). Let $\delta_1=P(j,\cdot)/J_1(j)$; up to $O(e^{-K_1})$ this is $\delta_e+\delta_o$, and $\partial_rP(j,\cdot)/J_1(j)$ is $\delta_1^\Lambda$. Since $J_0'(j)=-J_1(j)$ and $J_0''(j)=\frac{J_1(j)}j$, the equation $J_0(j+\delta)+P(j+\delta,\theta)=0$ gives in $C^1$
$$\delta=\delta_1+\delta_1\delta_1^\Lambda+\frac{\delta_1^2}{2j}+O(\varepsilon^3+e^{-K_1}).$$
*Diameter.* The support function of $\gamma$ is $h(\theta)=\max_\phi(j+\delta(\phi))\cos(\phi-\theta)=j+\delta(\theta)+\frac{\delta'(\theta)^2}{2j}+O(\varepsilon^3)$ (the maximum is attained at $\phi=\theta+\frac{\delta'(\theta)}j+O(\varepsilon^2)$). So $h(\theta)=j+\delta_1+E(\delta_1)+O(\varepsilon^3+e^{-K_1})$. Now $\delta_1(\theta+\pi)=(\delta_e-\delta_o)(\theta)$, and $E$ is a quadratic form, so $h(\theta)+h(\theta+\pi)=2j+2(\delta_e+E(\delta_e)+E(\delta_o))+O(\varepsilon^3+e^{-K_1})$. The diameter is the maximum over $\theta$ of this width.
*Length.* The length is the integral of $h$ over $[0,2\pi]$, and the mean of $E(\delta_1)$ is $\frac1{2\pi}\mathcal Q(x)$. $\square$

**Lemma 4.4 (comparison).** Let $x$ be typical and $\varepsilon_1=\eta^{1/10}$. (a) If $\gamma_0(x)$ exists, then $\mathcal W(x)\le(1+\varepsilon_1)\eta$. (b) If $\mathcal W(x)\le(1-\varepsilon_1)\eta$, then $\gamma_0(x)$ exists.

*Proof.* (a) By Lemma 4.2, Lemma 4.3 applies with $\varepsilon=\eta^{1/8}$. The length of a convex curve is at most $\pi$ times its diameter, so $\mathcal Q\le\pi\eta+C(\varepsilon^3+e^{-K_1})$. By (4.1) $|d_k|\le C\mathcal Q^{1/2}$, so (4.3) gives $\|P\|_{C^4}\le K_1^C\mathcal Q^{1/2}+e^{-K_1}$, and we can repeat with this smaller $\varepsilon$: the successive bounds for $\varepsilon$ are $\eta^{1/8}$, $K_1^C\eta^{3/16}$, $K_1^C\eta^{9/32}$, $K_1^C\eta^{27/64}$, and then $\varepsilon^3\le\eta^{1.2}$, so $\mathcal Q\le4\eta$ and $\varepsilon\le K_1^C\eta^{1/2}$, $\varepsilon^3\le\eta^{1.4}$. By (4.1) $\sum k^2|d_k|^2\le C\eta$. By Lemma 4.3 $\psi=\frac\eta2+C\eta^{1.4}-(\delta_e+E_o+E_e)\ge0$, and its mean is at most $\eta$, because the means of $E_o$ and $E_e$ are non-negative. So $|\hat\psi_k|\le\eta$; for even $k\ge2$, $|d_k|\le|\hat\psi_k|+|\hat E_{o,k}|+|\hat E_{e,k}|\le\eta+C\sum k^2|d_k|^2\le C\eta$. Hence $|E_e|\le C(\sum_{k\text{ even}}k|d_k|)^2\le K_1^C\eta^2$, and $\mathcal W(x)\le\eta+C\eta^{1.4}+K_1^C\eta^2\le(1+\varepsilon_1)\eta$.
(b) By Lemma 4.1 $|d_k|\le C\sqrt\eta$ for all $2\le k\le K_1$ and $|d_k|\le C\eta$ for even $k$. By (4.3) $\varepsilon=\|P\|_{C^4}\le\eta^{0.45}$, and $|E_e|\le K_1^C\eta^2$. The curve $\gamma$ of Lemma 4.3 has the diameter $2j+2\max_\theta(\delta_e+E_o+E_e)+O(\eta^{1.35})\le2j+\mathcal W(x)+C\eta^{1.35}\le2j+\eta$. It encloses $0$, and $\nabla u_x\neq0$ on it. So it is $\gamma_0(x)$. $\square$

---

## 5. The law of the modes

*Index sets.* Let
$$k_e=\max\{k\text{ even}:J_k(j)\ge K^{-1.9}\eta\},\qquad k_o=\max\{k\text{ odd}:\mu_k\ge K^{-5.9}\eta\},$$
$$\mathcal E=\{2,4,\dots,k_e\},\quad\mathcal O=\{3,5,\dots,k_o\},\quad\mathcal S_0=\mathcal E\cup\mathcal O,\quad\mathcal T=\{k_e,k_o-2,k_o\},\quad\mathcal P=\mathcal S_0\setminus\mathcal T,\quad\mathcal S_*=\{2,\dots,K_1\},$$
$$\mathsf e=\tfrac12+|\mathcal E|=\tfrac12(k_e+1),\qquad\mathsf o=1+|\mathcal O|=\tfrac12(k_o+1),\qquad\mathsf Y=\mathsf e+\mathsf o .$$
The modes in $\mathcal P$ are *pinned*, those in $\mathcal T$ are at the *threshold*, those in $\mathcal S_*\setminus\mathcal S_0$ are *free*. For $k\ge\frac K4$ we have $J_{k+2}(j)/J_k(j)\le CK^{-2}$ and $\mu_{k+2}/\mu_k\le CK^{-4}$, and for $\frac K4\le k\le4K$ these ratios are at least $cK^{-2}$ and $cK^{-4}$. Since $J_K(j)\ge\eta>J_{K+1}(j)$, $k_e=K+O(1)$. By (4.1) $\log\frac1{J_{k_o}(j)}=\frac12\log\frac1\eta+O(\log K)$, and $\log\frac1{J_k(j)}=(1+o(1))k\log k$; so $k_o=(\frac12+o(1))K$ and
$$\mathsf e=(\tfrac12+o(1))K,\qquad\mathsf o=(\tfrac14+o(1))K,\qquad\mathsf Y=(3+o(1))\,\mathsf o\qquad(\eta\downarrow0).\tag{5.1}$$
For $k<\frac K4$ we have $J_k(j)\ge\eta^{0.3}$ and $\mu_k\ge\eta^{0.6}$. So
$$\sum_{k\in\mathcal P\text{ even}}\frac\eta{J_k(j)}+\sum_{k\in\mathcal P\text{ odd}}\Big(\frac\eta{\mu_k}\Big)^{1/2}\le CK^{-0.1},\qquad J_{k_e}(j)\le CK^{0.1}\eta,\quad\mu_{k_o},\mu_{k_o-2}\le CK^{2.1}\eta,\tag{5.2}$$
$$J_k(j)\le K^{-1.9}(CK^{-2})^{(k-k_e-2)/2}\eta\ (k>k_e\text{ even}),\qquad\mu_k\le K^{-5.9}(CK^{-4})^{(k-k_o-2)/2}\eta\ (k>k_o\text{ odd}).\tag{5.3}$$
(For (5.2): $J_{k_e-2}(j)\ge cK^2J_{k_e}(j)\ge cK^{0.1}\eta$ and $\mu_{k_o-4}\ge cK^8\mu_{k_o}\ge cK^{2.1}\eta$.)

*Functionals.* For $\mathcal S\subset\mathcal S_*$ let $x_{\mathcal S}$ be $x$ with $a_k$ replaced by $0$ for $k\notin\mathcal S$, $\mathcal W_{\mathcal S}(x)=\mathcal W(x_{\mathcal S})$, and for $t>0$
$$\mathfrak D_{\mathcal S,t}(x)=\frac1{4\pi}(a_0^2-|a_2|^2)_+\mathbf 1\{\mathcal W_{\mathcal S}(x)\le t\},\qquad\Sigma_{\mathcal S}=a_0^2+2\sum_{k\in\mathcal S}|a_k|^2 .$$
We always assume $\mathcal S_0\subset\mathcal S$. By Lemma 4.1 (for $x_{\mathcal S}$) and (5.2), on $\{\mathcal W_{\mathcal S}\le2\eta\}$
$$|a_2|^2\le\tfrac12a_0^2,\qquad\sum_{k\in\mathcal P}|a_k|\le CK^{-0.1}|a_0| .\tag{5.4}$$

**Lemma 5.1 (scaling).** Let $0<t\le2\eta$. (a) Under the probability measure with density $\mathfrak D_{\mathcal S,t}/\mathsf E\mathfrak D_{\mathcal S,t}$ with respect to $\mathsf P$, $\Sigma_{\mathcal S}$ has the $\chi^2$ law with $3+2|\mathcal S|$ degrees of freedom, and the $a_k$, $k\notin\mathcal S$, are independent of $(a_k)_{k\in\mathcal S\cup\{0\}}$ and standard. (b) $\mathsf E\mathfrak D_{\mathcal S,\lambda t}\ge\lambda^{2|\mathcal S|}\,\mathsf E\mathfrak D_{\mathcal S,t}$ for $0<\lambda\le1$.

*Proof.* (a) In the $1+2|\mathcal S|$ real coordinates with $|\cdot|^2=\Sigma_{\mathcal S}$ the law $\mathsf P$ is standard Gaussian, $\{\mathcal W_{\mathcal S}\le t\}$ is a cone and $(a_0^2-|a_2|^2)_+$ is homogeneous of degree $2$. So the radius $r=\Sigma_{\mathcal S}^{1/2}$ has a density proportional to $r^{2+2|\mathcal S|}e^{-r^2/2}$. (b) For fixed $a_0$ the map $a_k\mapsto\lambda a_k$ ($k$ even), $a_k\mapsto\lambda^{1/2}a_k$ ($k$ odd) multiplies $\delta_e$ and $E_o$ by $\lambda$; so it maps $\{\mathcal W_{\mathcal S}\le t\}$ into $\{\mathcal W_{\mathcal S}\le\lambda t\}$. Its Jacobian is at least $\lambda^{2|\mathcal S|}$, and it does not decrease the density $(a_0^2-|a_2|^2)_+e^{-\sum|a_k|^2}$. $\square$

**Lemma 5.2 (averages over rotations).** Let $\mathcal I$ be a finite set of even numbers $\ge2$, $\varkappa_k>0$, $\delta_h(\theta)=\sum_{k\in\mathcal I}\varkappa_k2\operatorname{Re}(h_ke^{ik\theta})$ for $h\in\mathbb C^{\mathcal I}$, and let $w\geq0$ be a bounded log-concave function on $\mathbb C^{\mathcal I}$ that is invariant under $h_k\mapsto e^{ik\alpha}h_k$, $\alpha\in\mathbb R$. For a real trigonometric polynomial $G$ with mean $\bar G$ and fixed $s\in\mathbb R$ let
$$\mathcal V(G)=\int w(h)\,\mathbf 1\{\delta_h+G\le s\text{ on }[0,2\pi]\}\,dh .$$
(a) $\mathcal V(G)\le\mathcal V(\bar G)$. (b) If $\bar G\ge0$, then $\mu\mapsto\mathcal V(\mu G)$ is non-increasing on $[0,\infty)$.

*Proof.* $\mathcal V(G)<\infty$, because $\delta_h\le s-\min G$ and mean $0$ imply that $h$ is bounded. The function $(h,G)\mapsto w(h)\mathbf 1\{\delta_h+G\le s\}$ is log-concave on the product of $\mathbb C^{\mathcal I}$ with any finite dimensional space of trigonometric polynomials, so $\mathcal V$ is log-concave there (Prékopa). Let $G_\alpha=G(\cdot+\alpha)$. The change of variables $h_k\mapsto e^{ik\alpha}h_k$ gives $\mathcal V(G_\alpha)=\mathcal V(G)$. If $m$ exceeds the degree of $G$, then $\bar G=\frac1m\sum_{l<m}G_{2\pi l/m}$, and log-concavity gives (a). (b) Let $\tilde G=G-\bar G$, $0\le\mu_1<\mu_2$. $\mathcal V$ is non-increasing in $G$. So $\mathcal V(\mu_1\bar G+\mu_1\tilde G)\ge\mathcal V(\mu_2\bar G+\mu_1\tilde G)$. The function $\mu\mapsto\mathcal V(\mu_2\bar G+\mu\tilde G)$ is log-concave on $[0,\infty)$, and by (a) it is maximal at $\mu=0$; so it is non-increasing, and $\mathcal V(\mu_2\bar G+\mu_1\tilde G)\ge\mathcal V(\mu_2\bar G+\mu_2\tilde G)$. $\square$

**Lemma 5.3 (odd modes).** Let $0<t\le2\eta$, and let $\langle\cdot\rangle$ be the expectation with respect to the probability measure with density $\mathfrak D_{\mathcal S_0,t}/\mathsf E\mathfrak D_{\mathcal S_0,t}$. For every non-decreasing $F\ge0$ on $[0,\infty)$ we have $\langle F(\sum_{k\in\mathcal O}|a_k|^2)\rangle\le\mathbb EF(\Gamma)$, where $\Gamma$ has the Gamma law with density $\frac{r^{|\mathcal O|-1}e^{-r}}{(|\mathcal O|-1)!}$.

*Proof.* Fix $a_0\ne0$ and the direction $\omega$ of $(a_k)_{k\in\mathcal O}=\sqrt R\,\omega$, $\sum|\omega_k|^2=1$. Then $E_o=R\,G$, where $G$ is $E_o$ for $(a_k)=\omega$, and the mean of $G$ is non-negative. By Lemma 5.2(b) with $\mathcal I=\mathcal E$, $h=(a_k)_{k\in\mathcal E}$ (multiplied by the sign of $a_0$), $s=\frac t2$ and $w=(a_0^2-|a_2|^2)_+e^{-\sum_{\mathcal E}|a_k|^2}$, which is log-concave because $a_0^2-|a_2|^2$ is concave, the integral over $h$ is a non-increasing function $\mathcal V(RG)$ of $R$. So given $a_0$ and $\omega$ the density of $R$ is proportional to $R^{|\mathcal O|-1}e^{-R}\,\mathcal V(RG)$, and $R$ is stochastically smaller than $\Gamma$. $\square$

*Crude bounds.* Let $m=|\mathcal P|$, and for $t>0$
$$\mathfrak U_t=\frac{\pi^{-m}}{4\pi}\operatorname{Leb}\Big\{(b_k)\in\mathbb C^{\mathcal P}:\ \sum_{k\text{ even}}2\operatorname{Re}\Big(\frac{J_k(j)}{J_1(j)}b_ke^{ik\theta}\Big)+\frac1{2\pi}\sum_{k\text{ odd}}\mu_k|b_k|^2\le\frac t2\ \ \forall\theta\Big\}.$$

**Lemma 5.4.** Let $\frac\eta2\le t\le2\eta$. (a) $\mathsf E[\mathfrak D_{\mathcal S,t}\,|\,a_0,(a_k)_{k\notin\mathcal S_0}]\le\mathfrak U_t\,|a_0|^{2m+2}$ for every $\mathcal S\supset\mathcal S_0$. (b) $\mathsf E\mathfrak D_{\mathcal S_0,t}\ge e^{-CK}\,\mathfrak U_t\,\mathsf E|a_0|^{2m+2}$.

*Proof.* (a) Fix $a_0=s$, the $a_k$ with $k\in\mathcal S\setminus\mathcal S_0$, and the $a_k$, $k\in\mathcal O$. The condition $\mathcal W_{\mathcal S}\le t$ has the form $\delta_h+G\le\frac t2$ with $h=(a_k)_{k\in\mathcal E}$ and $G=E_o+\delta_e^{\rm free}$, where $E_o$ is formed with all odd modes in $\mathcal S$ and $\delta_e^{\rm free}$ with the free even modes. The mean of $G$ is the mean of $E_o$, which is at least $\bar E:=\frac1{2\pi}\sum_{k\in\mathcal P\text{ odd}}\mu_k|a_k|^2/s^2$. By Lemma 5.2(a), applied to all $h$ and then, with $w=1$, to $(a_k)_{k\in\mathcal E\setminus\{k_e\}}$ for fixed $a_{k_e}$, the integral of $(s^2-|a_2|^2)_+$ over the admissible $h$ with respect to the Gaussian law is at most
$$s^2\,\pi^{-|\mathcal E|+1}\operatorname{Leb}\{(a_k)_{k\in\mathcal E\setminus\{k_e\}}:\delta+\bar E\le\tfrac t2\},$$
$\delta$ the part of $\delta_e$ with the modes in $\mathcal E\setminus\{k_e\}$. Now integrate over $a_k$, $k\in\mathcal O$: the threshold modes have total mass $1$, the pinned ones have densities at most $\frac1\pi$. Substitute $a_k=sb_k$ for $k\in\mathcal P$.
(b) *Odd pinned modes.* Let $c_3>0$ be small, let $n_1=|\mathcal P\cap\{\text{odd}\}|\le K$, and let $\mathcal Y$ be the set of all $(b_k)_{k\in\mathcal P\text{ odd}}$ for which $\delta=\sum2\operatorname{Re}(\frac{J_k(j)}{J_1(j)}b_ke^{ik\theta})$ satisfies $\|\delta\|_\sharp\le c_3\sqrt t$. We claim
$$\operatorname{Leb}(\mathcal Y)\ge e^{-CK}\operatorname{Leb}\Big\{\frac1{2\pi}\sum_{k\in\mathcal P\text{ odd}}\mu_k|b_k|^2\le\frac t2\Big\}.\tag{5.5}$$
In the coordinates $y_k=(\mu_k/t)^{1/2}b_k$ the set on the right is the ball $\sum|y_k|^2\le\pi$, of volume $\pi^{2n_1}/n_1!\le(e\pi^2/n_1)^{n_1}$. By (4.1), $\delta,\delta',\delta^\Lambda$ are $\sqrt t$ times trigonometric polynomials $\sum2\operatorname{Re}(\zeta_{i,k}y_ke^{ik\theta})$, $i=1,2,3$, of degree at most $K$, with $|\zeta_{i,k}|\le C$. By Bernstein's inequality it is enough to bound them by $\frac{c_3}6$ on a set of at most $7K$ equidistant points. If $y=\zeta G/\sqrt{n_1}$, where $G$ has independent complex standard Gaussian components, then the values at these points are centred Gaussian with variance at most $C\zeta^2$. For a small absolute $\zeta$ each of them is at most $\frac{c_3}6$ in modulus with probability at least $e^{-1/21}$, and by Šidák's inequality all of them are with probability at least $e^{-K}$. As the density of $y$ is at most $(n_1/(\pi\zeta^2))^{n_1}$, $\mathcal Y$ has in these coordinates a volume of at least $e^{-K}(\pi\zeta^2/n_1)^{n_1}$. This proves (5.5).
*The bound.* Let $a_0=s$, $1\le s^2\le C_2K$, and consider the set of all $(a_k)_{k\in\mathcal S_0}$ such that: $|a_k|\le z_0:=c_2K^{-1.1}$ for $k\in\mathcal T$; $(a_k/s)_{k\in\mathcal P\text{ odd}}\in\mathcal Y$; the part of $\delta_e$ with the modes in $\mathcal E\setminus\{k_e\}$ is at most $\frac t4$. By (5.2) the mode $k_e$ changes $\delta_e$ by at most $CK^{0.1}\eta z_0\le\frac t{16}$, and by (4.2) the modes $k_o,k_o-2$ change $\|\delta_o\|_\sharp$ by at most $CK^{1.05}\sqrt\eta z_0\le c_3\sqrt t$. So $E_o\le C(2c_3)^2t\le\frac t{16}$ if $c_3$ is small, $\delta_e+E_o\le\frac t2$, and $\mathcal W_{\mathcal S_0}\le t$ on this set. By (5.4) $a_0^2-|a_2|^2\ge\frac12s^2$ and $\sum_{k\in\mathcal P}|a_k|^2\le CK^{-0.2}s^2\le CK$ there. Substituting $a_k=sb_k$ for $k\in\mathcal P$, and halving the even $b_k$, we see that $\mathsf E[\mathfrak D_{\mathcal S_0,t}|a_0=s]$ is at least
$$\frac{s^2}{8\pi}\,e^{-CK}(cz_0^2)^3\,\pi^{-m}s^{2m}\,2^{-2m}\operatorname{Leb}\{(b_k)_{\rm even}:\delta\le\tfrac t2\}\operatorname{Leb}(\mathcal Y)\ge e^{-CK}\,\mathfrak U_t\,s^{2m+2},$$
because the set in the definition of $\mathfrak U_t$ is contained in $\{\delta\le\frac t2\}\times\{\frac1{2\pi}\sum\mu_k|b_k|^2\le\frac t2\}$. Finally $\mathsf E|a_0|^{2m+2}\mathbf 1\{1\le a_0^2\le C_2K\}\ge\frac12\mathsf E|a_0|^{2m+2}$ for a suitable $C_2$, since $m\le2K$. $\square$

*The good event.* For a large absolute $C_3$ let
$$\mathcal G=\{a_0^2\ge K^{-0.1}\}\cap\{|a_k|\le C_3\sqrt K\text{ for all }k\in\mathcal S_*\setminus\mathcal S_0\}.$$
The free modes are independent of $a_0$, and $\mathsf E|a_0|^{2m+2}\mathbf 1\{a_0^2\le K^{-0.1}\}\le K^{-0.1(m+1)}$ with $m\ge\frac K2$. So Lemma 5.4 gives, for large $C_3$ and small $\eta$,
$$\mathsf E[\mathfrak D_{\mathcal S,t}\mathbf 1_{\mathcal G^c}]\le e^{-10K}\,\mathsf E\mathfrak D_{\mathcal S_0,t}\qquad(\mathcal S_0\subset\mathcal S\subset\mathcal S_*,\ \tfrac\eta2\le t\le2\eta).\tag{5.6}$$

*Removing the free modes.* For $\mathcal S_0\subset\mathcal S\subset\mathcal S_*$ let
$$X_{\mathcal S}=w_0a_0+\sum_{k\in\mathcal S}2w_k\operatorname{Re}a_k,\qquad Y_{\mathcal S}=\tfrac12w_0^2+w_1^2+\sum_{k\in\mathcal S}w_k^2,\qquad\Phi_{\mathcal S}=\tfrac13\mathbb E_\varphi\big(X_{\mathcal S}^4-12X_{\mathcal S}^2Y_{\mathcal S}+12Y_{\mathcal S}^2\big).$$

**Proposition 5.5.** For small $\eta$, with $\mathfrak D_*=\mathfrak D_{\mathcal S_*,\eta}$ and $\mathfrak D_0=\mathfrak D_{\mathcal S_0,\eta}$,
$$|\mathsf E\mathfrak D_*-\mathsf E\mathfrak D_0|\le CK^{-0.3}\,\mathsf E\mathfrak D_0,\qquad\big|\mathsf E[\mathfrak D_*\Phi_{\mathcal S_*}]-\mathsf E[\mathfrak D_0\Phi_{\mathcal S_0}]\big|\le CK^{1.85}\,\mathsf E\mathfrak D_0 .$$

*Proof.* *Order.* For a free mode $f$ let $\kappa(f)=K^{0.55}J_f(j)/\eta$ if $f$ is even and $\kappa(f)=K^{1.05}(\mu_f/\eta)^{1/2}$ if $f$ is odd. Let $f_1,f_2,\dots$ be the free modes ordered so that $\kappa(f_i)$ decreases, and $\mathcal S_i=\mathcal S_0\cup\{f_1,\dots,f_i\}$. By (5.3), in each of the two parity classes $\kappa$ is at most $K^{-1.35}$ and decreases by a factor of at most $CK^{-2}$ from one element to the next. At least $\lceil i/2\rceil$ of $f_1,\dots,f_i$ have the same parity; so $\sum_{l\ge i}\kappa(f_l)\le CK^{-1.35}(CK^{-2})^{\lfloor(i-1)/2\rfloor}$. Let $\kappa_i=K^{-1.3-1.8\lfloor(i-1)/2\rfloor}$.
*Effect.* We claim: on $\mathcal G$, if $\min(\mathcal W_{\mathcal S_*},\mathcal W_{\mathcal S_{i-1}})\le2\eta$, then $|\mathcal W_{\mathcal S_*}-\mathcal W_{\mathcal S_{i-1}}|\le\kappa_i\eta$. On $\mathcal G$, $|a_f/a_0|\le CK^{0.55}$ for free $f$. The even modes $f_l$, $l\ge i$, change $\delta_e$ by at most $C\sum K^{0.55}J_{f_l}(j)$. By Lemma 4.1 $\sum_{k\in\mathcal O}k^2|d_k|^2\le C\eta$, so by (4.2) $\|\delta_o\|_\sharp\le C\sqrt{K\eta}+C\sum_{f\text{ odd}}K^{0.55}\sqrt{\mu_f}\le C\sqrt{K\eta}$ for all these $x_{\mathcal S}$, and the odd modes $f_l$, $l\ge i$, change $E_o$ by at most $C\sqrt{K\eta}\sum K^{0.55}\sqrt{\mu_{f_l}}$. Together this is at most $C\eta\sum_{l\ge i}\kappa(f_l)$, which proves the claim.
*Shells.* Let $\mathfrak D_{i}=\mathfrak D_{\mathcal S_i,\eta}$ and $t_i=(1+\kappa_i)\eta$. By the claim and (5.4), on $\mathcal G$
$$|\mathfrak D_*-\mathfrak D_{i-1}|\le2\,\mathfrak D_{\mathcal S_{i-1},t_i}\,\mathbf 1\{\mathcal W_{\mathcal S_{i-1}}>(1-\kappa_i)\eta\}=:\mathfrak s_i .$$
$|\mathcal S_{i-1}|\le2K+i$ and $\kappa_i(K+i)\le CK^{-0.3}$ for $i\le K_1$. So by Lemma 5.1(b) $\mathsf E\mathfrak D_{\mathcal S_{i-1},t_i}\le2\mathsf E\mathfrak D_{i-1}$ and $\mathsf E\mathfrak s_i\le C\kappa_i(K+i)\,\mathsf E\mathfrak D_{i-1}$. With (5.6), $|\mathsf E\mathfrak D_*-\mathsf E\mathfrak D_{i-1}|\le CK^{-0.3}\mathsf E\mathfrak D_{i-1}+2e^{-10K}\mathsf E\mathfrak D_0$ for all $i\geq1$. For $i=1$ this is the first assertion, and then $\mathsf E\mathfrak D_{i-1}\le4\mathsf E\mathfrak D_0$ for all $i$.
*Moments.* On $\{\mathcal W_{\mathcal S_{i-1}}\le2\eta\}$ we have by (5.4) $|X_{\mathcal S_{i-1}}|\le C|a_0|+2\sum|a_k|$ with the sum over $k\in\mathcal T\cup\{f_1,\dots,f_{i-1}\}$, so $X_{\mathcal S_{i-1}}^2\le C(i+3)\Sigma_{\mathcal S_{i-1}}$; also $Y_{\mathcal S_{i-1}}\le C(K+i)$. Let $\Delta_i=\Phi_{\mathcal S_i}-\Phi_{\mathcal S_{i-1}}$ and $T_i=2w_{f_i}\operatorname{Re}a_{f_i}$. Since $\exp(TX_{\mathcal S_i}-T^2Y_{\mathcal S_i})=\exp(TX_{\mathcal S_{i-1}}-T^2Y_{\mathcal S_{i-1}})\exp(TT_i-T^2w_{f_i}^2)$ and $\operatorname{Var}T_i=2w_{f_i}^2$,
$$\Delta_i=\tfrac13\mathbb E_\varphi\sum_{l=1}^4\tbinom4l:\!X_{\mathcal S_{i-1}}^{4-l}\!:T_i^{:l:},$$
where $:\!X^q\!:$ is formed with $Y_{\mathcal S_{i-1}}$ and $T_i^{:l:}$ is the Wick power. As $a_{f_i}$ is independent of $\mathfrak D_{\mathcal S_{i-1},t}$ and of $X_{\mathcal S_{i-1}}$, we get $\mathsf E[\mathfrak D_{i-1}\Delta_i]=0$, and with Lemma 5.1(a)
$$\mathsf E[\mathfrak D_{\mathcal S_{i-1},t_i}\Delta_i^2]\le C(i+3)^3(K+i)^3\,\mathsf E\mathfrak D_{i-1},\qquad\mathsf E[\mathfrak D_{\mathcal S_0,t_1}\Phi_{\mathcal S_0}^2]\le CK^4\,\mathsf E\mathfrak D_0 .$$
*Conclusion.* $\mathsf E[\mathfrak D_*\Phi_{\mathcal S_*}]-\mathsf E[\mathfrak D_0\Phi_{\mathcal S_0}]=\mathsf E[(\mathfrak D_*-\mathfrak D_0)\Phi_{\mathcal S_0}]+\sum_{i\ge1}\mathsf E[(\mathfrak D_*-\mathfrak D_{i-1})\Delta_i]$. On $\mathcal G$ we use $\mathfrak s_1$, $\mathfrak s_i$ and the Cauchy–Schwarz inequality. The first term is at most $C(\kappa_1K)^{1/2}K^2\,\mathsf E\mathfrak D_0\le CK^{1.85}\mathsf E\mathfrak D_0$, and the sum is at most
$$C\sum_i\big(\kappa_i(K+i)\big)^{1/2}(i+3)^{3/2}(K+i)^{3/2}\,\mathsf E\mathfrak D_0\le CK^{1.35}\,\mathsf E\mathfrak D_0 .$$
On $\mathcal G^c$ we use (5.6), the Cauchy–Schwarz inequality and the bounds $\mathsf E[(\mathfrak D_*+\mathfrak D_{i-1})(\Delta_i^2+\Phi_{\mathcal S_0}^2)]\le K_1^C\,\mathsf E\mathfrak D_0$, which follow from Lemma 5.1(a), because $\Delta_i$ and $\Phi_{\mathcal S_0}$ are polynomials of degree $4$ in the modes $k\le K_1$ with coefficients at most $K_1^C$; this part is at most $e^{-4K}\mathsf E\mathfrak D_0$. $\square$

---

## 6. The sign

**Proposition 6.1.** For small $\eta$, $\mathsf E[\mathfrak D_0\Phi_{\mathcal S_0}]\le-\frac43\,\mathsf o^2\,\mathsf E\mathfrak D_0$.

*Proof.* Let $\langle\cdot\rangle$ be the expectation with respect to the probability measure with density $\mathfrak D_0/\mathsf E\mathfrak D_0$. Write $R_k=|a_k|^2$, $\Sigma=\Sigma_{\mathcal S_0}$, $\mathsf Y_\varphi=Y_{\mathcal S_0}$. As $w_k^2=\cos^2\varphi$ for even $k$ and $w_k^2=\sin^2\varphi$ for odd $k$, $\mathsf Y_\varphi=\mathsf e\cos^2\varphi+\mathsf o\sin^2\varphi$. By Lemma 5.1(a) $\Sigma$ has the $\chi^2$ law with $3+2|\mathcal S_0|=2\mathsf Y$ degrees of freedom; so $\langle\Sigma\rangle=2\mathsf Y$, $\langle(\Sigma-2\mathsf Y)^2\rangle=4\mathsf Y$, $\langle\Sigma^2\rangle\le CK^2$.

*Step 1: only the threshold modes and $a_0$ matter.* Let $X_{\mathcal T}=w_0a_0+\sum_{k\in\mathcal T}2w_k\operatorname{Re}a_k$. By (5.4) $|X_{\mathcal S_0}-X_{\mathcal T}|\le CK^{-0.1}|a_0|$, and both are at most $C\Sigma^{1/2}$. So
$$3\langle\Phi_{\mathcal S_0}\rangle=\mathbb E_\varphi\big\langle X_{\mathcal T}^4-12X_{\mathcal T}^2\mathsf Y_\varphi+12\mathsf Y_\varphi^2\big\rangle+O(K^{1.9}).$$

*Step 2: phases.* The law $\langle\cdot\rangle$ is invariant under $a_k\mapsto e^{ik\alpha}a_k$. So $\langle a_0^i\prod_{k\in\mathcal T}a_k^{p_k}\overline{a_k}^{q_k}\rangle=0$ unless $\sum_{k\in\mathcal T}kr_k=0$, $r_k=p_k-q_k$. *Claim: for small $\eta$, $\sum_{k\in\mathcal T}kr_k=0$ and $\sum|r_k|\le4$ imply $r=0$.* Let $r_e=r_{k_e}$, $s=r_{k_o}+r_{k_o-2}$; the condition is $r_ek_e+sk_o=2r_{k_o-2}$. By (5.1) $k_e/K\to1$, $k_o/K\to\frac12$, so $2r_e+s=0$ for small $\eta$. Since $|r_e|+|s|\le4$, either $r_e=s=0$, and then $r_{k_o-2}=0$ and $r=0$; or $r_e=\pm1$, $s=\mp2$, and then $k_e\in\{2k_o,2k_o-2,2k_o-4\}$. But (4.1) and $\mu_{k_o+2}<K^{-5.9}\eta$ give $J_{k_o}(j)^2\le CK^4J_{k_o+2}(j)^2\le CK^{-3.9}\eta$, and
$$J_{2k_o-4}(j)\le CK^4J_{2k_o}(j)\le CK^4\frac{(k_o!)^2}{(2k_o)!}J_{k_o}(j)^2\le CK^{5}4^{-k_o}\eta<K^{-1.9}\eta\le J_{k_e}(j)$$
for small $\eta$; as $J_k(j)$ decreases in $k$, $k_e<2k_o-4$, a contradiction. This proves the claim.
So $\langle X_{\mathcal T}^2\rangle$ and $\langle X_{\mathcal T}^4\rangle$ have the same values as if the phases of $a_k$, $k\in\mathcal T$, and the sign of $a_0$ were independent, uniform, and independent of the moduli (monomials with an odd power of $a_0$ and $r=0$ have odd degree and do not occur in $X_{\mathcal T}^2$, $X_{\mathcal T}^4$). In that case $2w_k\operatorname{Re}a_k$ has, given the moduli, the second moment $2w_k^2R_k$ and the fourth moment $6w_k^4R_k^2$. With $A_\varphi=w_0^2a_0^2+2\sum_{k\in\mathcal T}w_k^2R_k$ we get $\langle X_{\mathcal T}^2\rangle=\langle A_\varphi\rangle$ and $\langle X_{\mathcal T}^4\rangle=\langle3A_\varphi^2-2w_0^4a_0^4-6\sum_{k\in\mathcal T}w_k^4R_k^2\rangle$. As $\mathbb E\cos^4\varphi=\mathbb E\sin^4\varphi=\frac38$,
$$3\langle\Phi_{\mathcal S_0}\rangle=\Big\langle3\,\mathbb E_\varphi(A_\varphi-2\mathsf Y_\varphi)^2-\tfrac34a_0^4-\tfrac94\sum_{k\in\mathcal T}R_k^2\Big\rangle+O(K^{1.9}).\tag{6.1}$$

*Step 3: scale invariance.* Let $Z=R_{k_o}+R_{k_o-2}$, $L=a_0^2+2R_{k_e}+2Z$ and $s=L-2\mathsf Y$. By (5.4) $|L-\Sigma|\le CK^{-0.2}a_0^2$, so $\langle s^2\rangle\le CK^{1.6}$. We have
$$A_\varphi-2\mathsf Y_\varphi=\cos^2\varphi\,(L-2Z-2\mathsf e)+\sin^2\varphi\,(2Z-2\mathsf o)=2(\mathsf o-Z)\cos2\varphi+s\cos^2\varphi .$$
Hence $3\mathbb E_\varphi(A_\varphi-2\mathsf Y_\varphi)^2\le6(1+K^{-0.1})(\mathsf o-Z)^2+CK^{0.1}s^2$. By the Cauchy–Schwarz inequality $(a_0^2+2R_{k_e})^2\le(\frac34a_0^4+\frac94R_{k_e}^2)(\frac43+\frac{16}9)$, that is,
$$\tfrac34a_0^4+\tfrac94R_{k_e}^2\ge\tfrac9{28}(L-2Z)^2=\tfrac9{28}\big(2(\mathsf Y-Z)+s\big)^2\ge\tfrac97(1-K^{-0.1})(\mathsf Y-Z)^2-K^{0.1}s^2 ,$$
and $R_{k_o}^2+R_{k_o-2}^2\ge\frac12Z^2$. By Lemma 5.3 $\langle Z^2\rangle\le CK^2$. So (6.1) gives
$$3\langle\Phi_{\mathcal S_0}\rangle\le\langle\mathsf p(Z)\rangle+O(K^{1.9}),\qquad\mathsf p(z)=6(\mathsf o-z)^2-\tfrac97(\mathsf Y-z)^2-\tfrac98z^2 .$$

*Step 4: conclusion.* The coefficient of $z^2$ in $\mathsf p$ is $6-\frac97-\frac98>0$, so $\mathsf p$ is convex, and on $[0,1.1\,\mathsf o]$ it is at most $\max(\mathsf p(0),\mathsf p(1.1\,\mathsf o))$. By (5.1) $\mathsf Y/\mathsf o\to3$; so $\mathsf p(0)/\mathsf o^2\to6-\frac{81}7=-\frac{39}7<-5.5$ and $\mathsf p(1.1\,\mathsf o)/\mathsf o^2\to0.06-\frac97(1.9)^2-\frac98(1.1)^2<-5.9$. For $z\ge1.1\,\mathsf o$, $\mathsf p(z)\le6z^2$. By Lemma 5.3, $Z\le\sum_{k\in\mathcal O}R_k$ and $|\mathcal O|=\mathsf o-1$, the probability of $\{Z>1.1\,\mathsf o\}$ is at most $e^{-c\mathsf o}$ and $\langle Z^2\mathbf 1\{Z>1.1\,\mathsf o\}\rangle\le C\mathsf o^2e^{-c\mathsf o}$. So $3\langle\Phi_{\mathcal S_0}\rangle\le-5\,\mathsf o^2(1-e^{-c\mathsf o})+C\mathsf o^2e^{-c\mathsf o}+CK^{1.9}\le-4\,\mathsf o^2$ for small $\eta$. $\square$

---

## 7. Proof of Theorem 1

Let $\eta$ be small and $m=K_1$ in Proposition 3.4, so $L_{K_1}=3\,\mathsf E[\mathfrak D\,\Phi_{\mathcal S_*}]$.

*Comparison of $\mathfrak D$ and $\mathfrak D_*$.* If $x$ is typical, then by Lemma 4.4 and (5.4) $|\mathfrak D-\mathfrak D_*|\le2\,\mathfrak D_{\mathcal S_*,(1+\varepsilon_1)\eta}\mathbf 1\{\mathcal W>(1-\varepsilon_1)\eta\}$, $\varepsilon_1=\eta^{1/10}$. By Lemma 5.1(b) the mean of the right side is at most $CK_1\varepsilon_1\mathsf E\mathfrak D_*$, and by Lemma 5.1(a) $\mathsf E[\mathfrak D_{\mathcal S_*,(1+\varepsilon_1)\eta}\Phi_{\mathcal S_*}^2]\le K_1^C\mathsf E\mathfrak D_*$. The atypical $x$ contribute at most $\mathsf E[(a_0^2+|a_2|^2)(1+|\Phi_{\mathcal S_*}|)\mathbf 1\{x\text{ not typical}\}]\le K_1^Ce^{-K_1/2}$. On the other hand
$$\mathsf E\mathfrak D_0\ge e^{-CK^2\log K}.\tag{7.1}$$
Indeed, on the set $\{1\le|a_0|\le2\}\cap\{|d_k|\le\frac{c\eta}K,k\in\mathcal E\}\cap\{k|d_k|\le\frac{c\sqrt\eta}K,k\in\mathcal O\}$ we have $\mathcal W_{\mathcal S_0}\le\eta$ by (4.2), and each of the at most $2K$ conditions has a probability of at least $\eta^{C}\ge e^{-CK\log K}$. As $K_1=K^3$, $K_1^Ce^{-K_1/2}\le\eta\,\mathsf E\mathfrak D_0$. With the Cauchy–Schwarz inequality and Proposition 5.5
$$\mathsf E\mathfrak D=(1+O(\eta^{1/25}))\,\mathsf E\mathfrak D_*=(1+O(K^{-0.3}))\,\mathsf E\mathfrak D_0,\qquad\mathsf E[\mathfrak D\Phi_{\mathcal S_*}]=\mathsf E[\mathfrak D_*\Phi_{\mathcal S_*}]+O(\eta^{1/25})\,\mathsf E\mathfrak D_0 .$$

*Conclusion.* By Propositions 5.5 and 6.1 $\mathsf E[\mathfrak D\Phi_{\mathcal S_*}]\le(-\frac43\mathsf o^2+CK^{1.85})\,\mathsf E\mathfrak D_0\le-\mathsf o^2\,\mathsf E\mathfrak D_0$. By Proposition 3.4 and (7.1) $|L_\infty-L_{K_1}|\le Ce^{-cK_1\log K_1}\le\mathsf E\mathfrak D_0$. So
$$b_\rho=\tfrac19L_\infty\le-\tfrac13\,\mathsf o^2\,\mathsf E\mathfrak D_0+\tfrac19\,\mathsf E\mathfrak D_0\le-\tfrac14\,\mathsf o^2\,\nu_\rho(0)<0 ,$$
because $\nu_\rho(0)=\mathsf E\mathfrak D>0$. By (5.1) $\mathsf o=(\frac14+o(1))\frac{\log(1/\eta)}{\log\log(1/\eta)}$, which gives (a). (b) and (c) are [S, Theorem 1(c), (d)]. $\square$

---

## 8. Remarks (not part of the claims)

**8.1. Numerics [numerical].** A Markov chain on the conditional law of the modes $a_0,a_2,\dots,a_{10}$, given a component around $0$ of diameter at most $2j+\eta$ (found from the full function, without the approximations of Section 4; `targets/nodal-short-components/code_A/threshold_sign_mcmc.py`, output `mcmc_threshold.txt`), gave $3b_\rho/\nu_\rho(0)=-7.2\pm0.5$, $-10.1\pm0.4$, $-12.4\pm0.5$, $-18.3\pm0.4$, $-20.9\pm0.4$ for $\eta=0.3$, $0.1$, $0.03$, $0.01$, $0.003$. So the sign is negative far outside the range of the proof. For larger $\rho$ see [S, 9.1]. The script `code_A/check_algebra.py` compares (6.1) with a direct simulation of $\langle X^4-12X^2\mathsf Y_\varphi+12\mathsf Y_\varphi^2\rangle$ for four choices of the moduli, and lists $k_e,k_o,\mathsf e/\mathsf o$ and $\max_{0\le z\le1.02\mathsf o}\mathsf p(z)$ for $\log\frac1\eta$ between $50$ and $10^6$: $\mathsf e/\mathsf o$ grows slowly from $1.25$ to $1.88$, the maximum is negative in all cases, and $2k_o-k_e\ge14$. The script `code_A/model_law_mcmc.py` (output `model_law_mcmc.txt`) runs a Markov chain for the comparison law with density proportional to $\mathfrak D_0$, with the exact constraint $2\max_\theta(\delta_e+E_o)\le\eta$ and all modes in $\mathcal S_0$. The mean of $3\Phi_{\mathcal S_0}$, computed directly from its definition and from the right side of (6.1) (with all modes of $\mathcal S_0$ in the last sum), is

| $\log\frac1\eta$ | $\mathsf e$, $\mathsf o$ | directly | from (6.1) | mean of $\sum_{k\in\mathcal O}\lvert a_k\rvert^2$ (bound of Lemma 5.3: $\mathsf o-1$) |
|---|---|---|---|---|
| $20$ | $7.5$, $7$ | $-237.9\pm0.5$ | $-238.5\pm0.3$ | $2.03\pm0.01$ |
| $50$ | $12.5$, $10$ | $-839.8\pm1.2$ | $-839.7\pm1.1$ | $1.99\pm0.01$ |

So the mean is even smaller than the upper bound $\mathsf p$ of Step 3, because in the simulation the even threshold mode is not large.

**8.2. Length and diameter.** For the length ([N]) the odd and the even modes are pinned at the same index, $\mathsf Y\approx2\mathsf o$, and then $\mathsf p(0)>0$: the bound of Step 3 is too weak, because the worst case in it is an even threshold mode with $|a_{k_e}|^2$ of order $K$. There this case is excluded because the constraint is a quadratic form. For the diameter it need not be excluded. The condition for $\mathsf p(0)<0$ is $\mathsf Y/\mathsf o>\sqrt{14/3}=2.16\ldots$.

**8.3. A wording in [N].** In the proof of [N, Prop. 4.4] the powers $:\!X^q\!:$ are called Wick powers with respect to $\mathsf P$. As in Proposition 3.4 here, they are formed with $Y$, which contains the term $w_1^2$, so they are the true Wick powers up to lower ones with bounded coefficients. The orthogonality and the bounds used there are not affected.

## 9. Match with the sheet, literature, novelty

*N088* asks for $\operatorname{Var}N(f_n)\sim bn^2$ and for the asymptotic normality of the number of all nodal components. The verified local version ([S]) treats the components of diameter at most $\rho/n$ and leaves open whether $b_\rho\ne0$. Theorem 1 decides this for $\rho$ close to the minimal value $2j$: $b_\rho<0$. So for these $\rho$ the variance has the exact order $n^2\log n$ and the fluctuations are Gaussian, without any condition. The original question remains open.

*Known.* See [S, Section 10] and [N, Section 9]: the laws of large numbers for the numbers of nodal domains of given size (Beliaev–Wigman 2018), $\operatorname{Var}N(f_n)\ge n^\sigma$ (Nazarov–Sodin 2020), variance and limit theorems for the nodal length and for critical points. That the small nodal domains are slightly deformed discs of radius $j$ is known in the physics literature (Elon, Gnutzmann, Joas, Smilansky, J. Phys. A 40 (2007) 2689, for domains with one extremum). We found no result on the variance or on the limit law of the number of nodal components in a size window (searches of 22 December 2026 recorded there, and two more at 04:46 PT). Tools with classical proofs: Faber–Krahn, isodiametric and Bonnesen inequalities, Kac–Rice, Poincaré–Hopf, Prékopa's theorem, Šidák's inequality. *New as far as we can tell:* Theorem 1; the reduction of the sign to the inequality for $\mathsf p$; the comparison of the odd modes with the free field through log-concavity and averages over rotations (Lemmas 5.2, 5.3).

## 10. Steps an auditor should attack hardest

1. Lemma 4.3: the second-order formula for the diameter, in particular that the odd modes enter through $E(\delta_o)$ and that $\delta'^2/(2j)$ comes from the support function.
2. Lemma 4.2, Step 1: the inner disc $B(c,j-\eta^{1/7})\subset D$, which is not a consequence of the convex hull argument.
3. Lemma 4.4(a): $|d_k|\le C\eta$ for the even modes from the non-negativity of $\psi$, and hence that $E_e$ is negligible.
4. Lemma 5.2 and its use in Lemma 5.3: log-concavity of $(h,G)\mapsto w(h)\mathbf 1\{\delta_h+G\le s\}$, invariance under rotations, monotonicity along rays.
5. Lemma 5.4: the exponential factor $e^{CK}$ must not contain $\log K$ in the exponent; this is why (5.5) is needed.
6. Proposition 5.5: the order in which the free modes are removed, and the exponents $K^{-1.9}$, $K^{-5.9}$.
7. Proposition 6.1, Step 2: the exclusion of $k_e\in\{2k_o,2k_o-2,2k_o-4\}$; Step 3: the constants $\frac9{28}$, $\frac97$, $\frac98$.
8. (5.1): $\mathsf e/\mathsf o\to2$, slowly; the theorem is asymptotic and gives no explicit $\eta_0$.

## 11. Proposed text for the sheet N088

```latex
\begin{quote}
\textbf{The coefficient is not zero for small diameters.} Let $N_\rho(f_n)$ be the number of nodal components of $f_n$ of
diameter at most $\rho/n$ and let $j$ be the first zero of $J_0$. There is $\eta_0>0$ such that $b_\rho<0$ for
$2j<\rho\le2j+\eta_0$. Hence for these $\rho$
\[
\operatorname{Var}N_\rho(f_n)=576\,b_\rho^2\,n^2\log n+O_\rho(n^2),\qquad b_\rho^2>0,
\]
and $(N_\rho(f_n)-\mathbb EN_\rho(f_n))/\sqrt{\operatorname{Var}N_\rho(f_n)}$ converges to a standard normal variable. (For
$\rho<2j$ and large $n$ there are no components of diameter at most $\rho/n$.)
\end{quote}
\noindent\emph{Proof in brief.} Count the small components through the critical points inside them. Given that a critical point is
enclosed by a component of diameter at most $2j+\eta$, the component is nearly a circle, and its diameter is
$2j+2\max_\theta(\delta_e+E_o)$ up to a small error, $\delta_e$ linear in the even and $E_o$ quadratic in the odd Fourier--Bessel modes at
the point. So about $\frac12K$ even and $\frac14K$ odd modes are pinned near $0$, $K\sim\log(1/\eta)/\log\log(1/\eta)$, and the higher modes
are free. By scale invariance the fourth-order response is at most a constant times $6(o-Z)^2-\frac97(3o-Z)^2-\frac98Z^2$,
$o\sim\frac14K$, whatever the even mode at the threshold does; here $Z\ge0$ comes from the odd modes at the threshold, and $Z\le(1+o(1))o$ by
a log-concavity argument (average over rotations). This is negative. \emph{Open:} the sign of $b_\rho$ for larger $\rho$ (simulations:
negative), and the number of all components.
```
