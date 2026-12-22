Curated by Paata Ivanisvili

# The number of short nodal components of random spherical harmonics has a variance of order $n^2\log n$ and is asymptotically normal (N088)

Constructor A. Started Tuesday 22 December 2026, 03:00 PT.

**Status: PROVED (audit and blind reconstruction pending).** For the components whose length is close to the smallest possible one the constant $b$ in the variance theorem of `targets/nodal-small-components-clt` is negative. So for these components the variance is of exact order $n^2\log n$ and the central limit theorem holds, without any condition.
**Not claimed:** anything about all components, or about components of bounded length that are not close to the minimal length (there $b<0$ is only supported by simulations); the analogous statement for components of bounded *diameter* (simulations agree with it, see 8.2).

---

## 1. Claims

*Notation.* $f_n$ is the random spherical harmonic of degree $n$ (centred Gaussian on the unit sphere $\mathbb S^2$, covariance $P_n(\cos\angle(x,y))$). $|\gamma|$ is the length of a curve. $j=2.4048\ldots$ is the first zero of $J_0$. For $\eta>0$ let $\chi_\eta:[0,\infty)\to[0,1]$ be $1$ on $[0,2\pi j+\frac\eta2]$, $0$ on $[2\pi j+\eta,\infty)$ and linear between, and
$$N_\eta(f_n)=\sum_\gamma\chi_\eta\big(\sqrt{n(n+1)}\,|\gamma|\big),$$
the sum over all connected components $\gamma$ of $\{f_n=0\}$. So $N_\eta$ counts the components of length at most $(2\pi j+\frac\eta2)/\sqrt{n(n+1)}$, with a continuous cut-off between $2\pi j+\frac\eta2$ and $2\pi j+\eta$. (For large $n$ there are no components of length less than $(2\pi j-o(1))/\sqrt{n(n+1)}$, by the Faber–Krahn and the isoperimetric inequality.) Let $h_n=n(n+1)\int_{\mathbb S^2}(f_n^4-6f_n^2+3)\,d\sigma$, $\sigma$ the area measure of $\mathbb S^2$. Let $g$ be the random plane wave (covariance $J_0(|x-y|)$ on $\mathbb R^2$), and for $T\in\mathbb R$ let $\nu_\eta(T)$ be the mean, per unit area, of $\sum_\gamma\chi_\eta(|\gamma|)$ over the components $\gamma$ of $\{g(y)+T\cos(y_1+\varphi)=0\}$, where $\varphi$ is independent and uniform on $[0,2\pi]$.

> **Theorem 1.** There is an absolute $\eta_0>0$ such that for every $\eta\in(0,\eta_0]$:
> (a) The limit $b_\eta=\frac83\lim_{T\to0}T^{-4}\big(\nu_\eta(T)-\nu_\eta(0)\big)$ exists and $b_\eta<0$. Moreover, with an absolute $c>0$,
> $$b_\eta\le-c\Big(\frac{\log(1/\eta)}{\log\log(1/\eta)}\Big)^2\nu_\eta(0),\qquad\text{so}\quad\frac{b_\eta}{\nu_\eta(0)}\to-\infty\quad(\eta\downarrow0).$$
> (b) $N_\eta(f_n)=\mathbb EN_\eta(f_n)+b_\eta h_n+R_n$ with $\mathbb ER_n^2\le C_\eta n^2$ for $n\ge2$. Hence
> $$\operatorname{Var}N_\eta(f_n)=576\,b_\eta^2\,n^2\log n+O_\eta(n^2),\qquad b_\eta^2>0 .$$
> (c) $\big(N_\eta(f_n)-\mathbb EN_\eta(f_n)\big)/\sqrt{\operatorname{Var}N_\eta(f_n)}$ converges in law to the standard normal law as $n\to\infty$; the Wasserstein distance is at most $C_\eta/\sqrt{\log n}$ for $n\ge n_1(\eta)$.

*Remark.* The proof gives the same for every nonincreasing Lipschitz $\chi:[0,\infty)\to[0,1]$ with $\chi=1$ on $[0,2\pi j+\frac\eta2]$ and $\chi=0$ on $[2\pi j+\eta,\infty)$, $\eta\le\eta_0$.

## 2. Claim ledger and idea

| Claim | Tag |
|---|---|
| Section 3: variance theorem for length functionals (Prop. 3.1) | [proved], from the verified Theorem 1 of `targets/nodal-small-components-clt` |
| Section 4: formula for $b_\eta$ through critical points (Prop. 4.4) | [proved] |
| Section 5: short nodal curves are nearly circular; length as a quadratic form (Lemmas 5.2, 5.3) | [proved] |
| Section 6: law of the modes, exact identity, sign (Props. 6.2, 6.3) | [proved] |
| Theorem 1 (Section 7) | [proved] |
| $b_\eta<0$ for all $\eta>0$; the diameter version | [numerical], 8.1, 8.2 |

*Idea.* The constant $b_\eta$ is the fourth-order response of the density of short components to a small plane wave $T\cos(y_1+\varphi)$. Count each short component through the critical points inside it, with their indices (the sum of the indices is $1$). By the Kac–Rice formula the density is an integral over the Fourier–Bessel modes $a_k$ of the field at a critical point ($a_1=0$). A component of length at most $2\pi j+\eta$ encloses an area at least $\pi j^2$ (Faber–Krahn). By Bonnesen-type inequalities it lies in an annulus of width $C\sqrt\eta$, and then its length is $2\pi j+\sum_{k\ge2}\mu_k|a_k/a_0|^2$ up to a small error, with explicit $\mu_k>0$; there is no linear term, because circles are optimal. So under the conditional law the numbers $|a_k|^2$, $k\ge2$, are independent exponential variables conditioned on a linear inequality, and the phases are independent and uniform. All modes $2\le k\le K$, $K\sim\frac{\log(1/\eta)}{2\log\log(1/\eta)}$, are forced to be tiny, the modes $k\ge K+14$ are practically free, and there are at most $13$ in between. An exact scaling identity then gives $3b_\eta/\nu_\eta(0)=-\frac12K^2+O(K)$.

---

## 3. The variance theorem for functions of the length

References "[S, …]" are to `targets/nodal-small-components-clt/constructor_A.md` (Theorem 1 there is verified, see its `AUDIT.md`). "[C, …]" is `targets/nodal-variance-cubic/constructor_A.md`. For $n<\infty$ let $X=X_n$ be the sphere of radius $\nu=\sqrt{n(n+1)}$ and $f(x)=f_n(x/\nu)$, so $\Delta f=-f$; lengths on $X$ are $\nu$ times the lengths on $\mathbb S^2$. For $n=\infty$ let $X=\mathbb R^2$ and $f=g$. A *solution* is a real function $u\not\equiv0$ on $X$ with $\Delta u=-u$. A *closed nodal curve* of $u$ is a connected component $\gamma$ of $\{u=0\}$ that is a smooth Jordan curve with $\nabla u\ne0$ on $\gamma$.

**Proposition 3.1.** Let $\chi:[0,\infty)\to[0,1]$ be Lipschitz with compact support, $N^\chi(f_n)=\sum_\gamma\chi(\nu|\gamma|)$, and let $\nu^\chi(T)$ be defined as $\nu_\eta(T)$ with $\chi$ in place of $\chi_\eta$. Then $b^\chi=\frac83\lim_{T\to0}T^{-4}(\nu^\chi(T)-\nu^\chi(0))$ exists, $N^\chi(f_n)=\mathbb EN^\chi(f_n)+b^\chi h_n+R_n$ with $\mathbb ER_n^2\le C_\chi n^2$, $\operatorname{Var}N^\chi(f_n)=576(b^\chi)^2n^2\log n+O_\chi(n^2)$, and if $b^\chi\ne0$ the central limit theorem of Theorem 1(c) holds for $N^\chi$.

*Proof.* Let $\chi=0$ on $[L_0,\infty)$; a closed nodal curve $\gamma$ with $\chi(|\gamma|)>0$ has diameter less than $\rho:=\frac{L_0}2$. In the proof of [S, Theorem 1] replace $\psi_x(u)=\sum_{\operatorname{diam}\gamma\le\rho_n}w_\gamma(x)$ by
$$\psi_x(u)=\sum_\gamma\chi(|\gamma|)\,w_\gamma(x),\qquad w_\gamma(x)=\frac{(1-d(x,\gamma))_+}{\int_X(1-d(z,\gamma))_+dz},$$
$|\gamma|$ the length in $X$. The proof uses the functional only through [S, Lemma 4.1, Lemma 4.3, Corollary 4.4] and [S, (6.3)].
*Lemma 4.1* (boundedness, invariance under isometries and under $u\mapsto tu$, $\int_X\psi_xdx=N^\chi$) has the same proof.
*Lemma 4.3 (stability).* Let $F=f+v$ and $u'$ be as there. Consider the events (1) $\|F\|_{C^2(B)}\le Q=\varepsilon^{-1/40}$, (2) $|F|+|\nabla F|\ge\beta=\varepsilon^{1/4}$ on $B''$, (4) $\|F-u'\|_{C^2(B)}\le\varepsilon$ of its proof; event (3) (about the diameters) is not needed. As there, on these events the zero sets of $u_s=F+s(u'-F)$, $0\le s\le1$, move in $B''$ with normal speed at most $2\varepsilon/\beta$, and the closed nodal curves of $F$ and of $u'$ that can contribute to $\psi_x$ correspond to each other, with $|w_\gamma(x)-w_{\gamma'}(x)|\le C\varepsilon^{3/4}$. Along the flow the curvature of the curve $\gamma_s$ is at most $C\|u_s\|_{C^2}/|\nabla u_s|\le CQ/\beta$, so $\big|\frac d{ds}\log|\gamma_s|\big|\le\frac{CQ}\beta\cdot\frac{2\varepsilon}\beta=C\varepsilon^{19/40}$ and $||\gamma|-|\gamma'||\le C\varepsilon^{0.4}$ for curves of length at most $L_0+1$. Hence $|\psi_x(F)-\psi_x(u')|\le C_\chi\varepsilon^{0.4}$ on these events, and the conclusion of [S, Lemma 4.3] holds (with a constant $C_\chi$).
*Corollary 4.4* follows as there. *(6.3)* (comparison of $X_n$ with the plane): in the coordinates $\exp_x$ lengths on $X_n$ and Euclidean lengths differ by a factor $1+O(n^{-2})$ on bounded sets; so the corresponding curves have lengths that differ by at most $C\varepsilon^{0.4}+Cn^{-2}$, and the rest of the argument is unchanged. The other parts of the proof ([S, Sections 5, 7, 8]) do not depend on the functional. $\square$

So Theorem 1 follows from Proposition 3.1 as soon as $b_\eta<0$ is proved. This is the subject of Sections 4–6; from now on $n=\infty$ and $X=\mathbb R^2$.

---
