Curated by Paata Ivanisvili

# Blind reconstruction A: the sharp constant in Turán's lemma for intervals (N129)

* **Result.** Claims 1–4 of `blind_statements_A.md` are true; a complete proof is given below. Level 1 (statements only).
* **What I read.** `targets/turan-sharp-constant/blind_statements_A.md` (md5 4ab2379b1821c2bbb516fba48f0a04a6) and the problem sheet `problems/N129-sharp-constant-in-tur-n-s-lemma/problem.tex`. No other file on this problem.
* **Date.** Tue Dec 29 2026, 10:21 AM – 11:10 AM PT.
* **Numerics.** `code_blind_A/` (sanity checks only; the proof does not use them).

## Theorem 1 and conventions

For $R\ge1$ put $\varrho(R)=R+\sqrt{R^2-1}=e^{\operatorname{arccosh}R}$. Then $\rho(r)=\varrho(2r-1)$ and $T_m(R)=\frac12(\varrho(R)^m+\varrho(R)^{-m})$ for $R\ge1$.

> **Theorem 1.** There is an absolute constant $C$ such that for all $n\ge2$, all $R>1$, all $\lambda_1,\dots,\lambda_n\in\mathbb C$ with $\operatorname{Im}\lambda_j\ge0$ and all $p(t)=\sum_{j=1}^nc_je^{i\lambda_jt}$
> $$|p(R)|\le C\,n^{7}\,\varrho(R)^{\,n-1}\sup_{-1\le t\le1}|p(t)|.$$

All four claims follow quickly from Theorem 1 (Section 6).

**Conventions.** $z=x+iy$; $\mathbb C_\pm=\{\pm y>0\}$; bars denote closures. $C$ is a positive absolute constant that may change from line to line. $C_*$ is a finite constant that may depend on all fixed data ($n,R,\lambda_1,\dots,\lambda_n$) but not on the variable $z$; such constants occur only in qualitative growth statements and never enter the final bound.

**Standard facts used.**

* (S1) *Maximum principle.* If $H$ is subharmonic and bounded above in an open half-plane and $\limsup H\le m$ at every finite boundary point, with at most finitely many exceptions, then $H\le m$.
* (S2) *Phragmén–Lindelöf.* If $f$ is entire, $|f(z)|\le C_*(2+|z|)^{C_*}e^{\tau|y|}$ on $\mathbb C$ ($\tau\ge0$), and $|f|\le M$ on a line $y=b$, then $|f(z)|\le Me^{\tau|y-b|}$ on $\mathbb C$. (In the half-plane $\pm(y-b)>0$ the function $f(z)e^{\pm i\tau(z-ib)}$ has polynomial growth and is bounded by $M$ on the boundary line. By the Phragmén–Lindelöf theorem for a half-plane, valid for functions of growth $\exp(O(|z|^{\alpha}))$ with some $\alpha<1$, it is bounded by $M$.)
* (S3) *Weierstrass' theorem* (entire functions with prescribed discrete zeros) and *Weyl's lemma*.
* (S4) *Paley–Wiener–Schwartz.* If $F$ is entire and $|F(z)|\le C_*(2+|z|)^{C_*}e^{\tau|y|}$, then $F(z)=\langle\mu,e^{iz\,\cdot}\rangle$ for all $z\in\mathbb C$, with a distribution $\mu$ supported in $[-\tau,\tau]$.

**Idea.** By duality we want an entire function $F$ of type about $1$, bounded on $\mathbb R$ by $Cn^C\varrho^{n-1}$, with $F(\lambda_j)=e^{iR\lambda_j}$. We take an entire function $E$ of type $1$ which vanishes at the $\lambda_j$, is at most $n^C$ on $\mathbb R$, and is as large as possible on a horizontal line $\Gamma$ slightly below $\mathbb R$; then $F$ is given by a contour integral over $\Gamma$ of $e^{iR\zeta}/E(\zeta)$. If all $\lambda_j$ are $0$ (polynomials), the best $E$ is essentially the Bessel function $J_n$, and $\log|J_n(z)|\approx nU(z/n)$ with an explicit $U$. In general we want $\log|E|\approx$ the *average* over $j$ of the translates $nU((z-\lambda_j)/n)$. (Non-real $\lambda_j$ are first replaced by their harmonic measure on $\mathbb R$; this changes nothing below $\mathbb R$.) Two facts make this work without loss: $x\mapsto U(x+iy)$ has its minimum at $x=0$, so on the *same* line $\Gamma$ every translate is at least as large as the untranslated one; and the average has integer mass $1$ at every $\lambda_j$ while the rest of its Riesz measure sits on $\mathbb R$ with density $\le1/\pi$, so it can be replaced by a sum of point masses with an error $O(\log n)$.

---

## 1. The weight $U$

Let $\Omega=\mathbb C\setminus\{x\in\mathbb R:|x|\ge1\}$. For $z\in\Omega$ we have $1-z^2\notin(-\infty,0]$, so $s(z)=\sqrt{1-z^2}$, $\operatorname{Re}s>0$, is holomorphic on $\Omega$; $s(0)=1$. Put
$$G(z)=\operatorname{Re}s(z)-\log|1+s(z)|,\qquad U(z)=\log|z|+G(z).$$

> **Lemma 1.**
> - (a) $G$ extends to a continuous function on $\mathbb C$, harmonic on $\Omega$, with $G(z)=G(\bar z)=G(-z)$. We have $U(x)=0$ for real $|x|\ge1$ and $U(x)<0$ for $0<|x|<1$.
> - (b) $U(z)\le|y|$ on $\mathbb C$.
> - (c) For fixed $y\ne0$ the function $x\mapsto U(x+iy)$ is even, and increasing on $[0,\infty)$. In particular $U(x+iy)\ge U(iy)=U(-iy)$.
> - (d) $-1\le\partial_yG\le0$ on $\mathbb C_-$. In the sense of distributions on $\mathbb C$, $\Delta G=2\pi\sigma_0(x)\,dx$ (a measure on $\mathbb R$), where $\sigma_0(x)=\frac1\pi\sqrt{1-x^{-2}}$ for $|x|>1$ and $\sigma_0(x)=0$ for $|x|\le1$. Thus $0\le\sigma_0\le\frac1\pi$, and $\sigma_0(x)\ge\frac1{2\pi}$ for $|x|\ge2$.
> - (e) If $R>1$ and $\eta=(R^2-1)^{-1/2}$, then $R\eta-U(-i\eta)=\log\varrho(R)$.
> - (f) $|G(z)-G(0)|\le C|z|^2$ for $|z|\le\frac34$.

*Proof.* Locally $U=\operatorname{Re}W$ with $W=s+\log z-\log(1+s)$. Since $s'=-z/s$,
$$W'=-\frac zs+\frac1z+\frac z{s(1+s)}=\frac1z-\frac z{1+s}=\frac{1+s-z^2}{z(1+s)}=\frac{s^2+s}{z(1+s)}=\frac{s(z)}z .$$
Hence
$$\partial_xU-i\,\partial_yU=\frac{s(z)}z,\qquad \partial_xG-i\,\partial_yG=\frac{s(z)-1}z=-\frac z{1+s(z)}\qquad\text{on }\Omega. \tag{1.1}$$

(a) The symmetries follow from $s(-z)=s(z)$, $s(\bar z)=\overline{s(z)}$. For real $x$ with $|x|>1$ the boundary values are $s(x\pm i0)=\mp i\operatorname{sgn}(x)\sqrt{x^2-1}$; so $\operatorname{Re}s\to0$, $|1+s|^2\to1+(x^2-1)=x^2$, and $G\to-\log|x|$ from both sides, also at $x=\pm1$. This gives continuity and $U(x)=0$ for $|x|\ge1$. On $(0,1)$ we have $U'(x)=s(x)/x>0$ and $U(1)=0$, so $U<0$ there.

(b) On $\mathbb C_+$ we have $s(z)=-iz\sqrt{1-z^{-2}}$ (principal root; the two sides have equal squares and agree at $z=iy$). Hence $s(z)=-iz+O(1/|z|)$, $\operatorname{Re}s=y+O(1/|z|)$, $|1+s|/|z|\to1$, and $U(z)-y\to0$ as $|z|\to\infty$ in $\overline{\mathbb C_+}$. So $U-y$ is harmonic in $\mathbb C_+$, bounded above, and has boundary values $U(x)\le0$ on $\mathbb R\setminus\{0\}$ (and tends to $-\infty$ at $0$). By (S1), $U\le y$ on $\mathbb C_+$. Use $U(\bar z)=U(z)$ on $\mathbb C_-$.

(c) Evenness: $U(-\bar z)=U(z)$. Let $x>0$, $y>0$ and $q=s(z)/z$. Then $z^2\in\mathbb C_+$, $1-z^2\in\mathbb C_-$, so $\arg s\in(-\frac\pi2,0)$ and $\arg\frac1z\in(-\frac\pi2,0)$; hence $q\in\mathbb C_-$. Also $z^{-2}\in\mathbb C_-$, so $q^2=z^{-2}-1\in\mathbb C_-$, i.e. $2\operatorname{Re}q\operatorname{Im}q<0$. As $\operatorname{Im}q<0$, we get $\operatorname{Re}q>0$, which is $\partial_xU>0$ by (1.1). For $y<0$ use $U(\bar z)=U(z)$.

(d) Since $\operatorname{Re}s\ge0$, $|1+s|^2\ge1+|s|^2\ge|1-s^2|=|z|^2$. So by (1.1) $\partial_yG=\operatorname{Im}\frac z{1+s}$ is bounded by $1$; it is harmonic in $\mathbb C_-$ and continuous on $\overline{\mathbb C_-}$ with boundary values $0$ for $|x|\le1$ and, for $|x|>1$, where $s(x-i0)=i\operatorname{sgn}(x)\sqrt{x^2-1}$,
$$\partial_yG(x-i0)=\operatorname{Im}\frac x{1+s}=\operatorname{Im}\frac{x(1+\bar s)}{x^2}=-\frac{\sqrt{x^2-1}}{|x|}=-\pi\sigma_0(x).$$
These lie in $[-1,0]$, so $-1\le\partial_yG\le0$ on $\mathbb C_-$ by (S1) applied to $\pm\partial_yG$. The function $G$ is continuous on $\mathbb C$, harmonic off $\mathbb R$, with bounded gradient that is continuous up to $\mathbb R$ from each side, and $G(\bar z)=G(z)$. By Green's formula $\int G\,\Delta\varphi=\int_{\mathbb R}\varphi(x)\,[\partial_yG(x+i0)-\partial_yG(x-i0)]\,dx=\int_{\mathbb R}\varphi\,2\pi\sigma_0\,dx$ for test functions $\varphi$. Finally $\sqrt{1-1/4}>\frac12$.

(e) $1+\eta^2=R^2\eta^2$, so $s(-i\eta)=\sqrt{1+\eta^2}=R\eta$, $U(-i\eta)=R\eta+\log\frac{\eta}{1+R\eta}$, and $R\eta-U(-i\eta)=\log(\eta^{-1}+R)=\log\varrho(R)$.

(f) $s-\log(1+s)$ is holomorphic and even in $|z|<1$. $\square$

---

## 2. Averaging the weight over the frequencies

Fix $n\ge2$ and $\lambda_j=x_j+i\beta_j$, $\beta_j\ge0$, $1\le j\le n$. Let $\omega_j$ be the harmonic measure of $\mathbb C_+$ at $\lambda_j$: the unit mass at $x_j$ if $\beta_j=0$, and $d\omega_j(t)=\frac1\pi\frac{\beta_j\,dt}{(t-x_j)^2+\beta_j^2}$ if $\beta_j>0$. Put $\nu=\sum_{j=1}^n\omega_j$, a positive measure on $\mathbb R$ of total mass $n$. We use
$$\int\log|z-t|\,d\omega_j(t)=\log|z-\lambda_j|\qquad(\operatorname{Im}z\le0). \tag{2.1}$$
(Trivial if $\beta_j=0$. If $\beta_j>0$ and $\operatorname{Im}z<0$, the function $t\mapsto\log(t-z)$, principal branch, is holomorphic near $\overline{\mathbb C_+}$ and $O(\log|t|)$ at infinity, so $\int\log(t-z)\,d\omega_j(t)=\log(\lambda_j-z)$ by residues; take real parts. For real $z$ replace $z$ by $z-i\delta$ and let $\delta\downarrow0$; the integrand decreases to its limit.)

Define
$$v(z)=\int\Big[G\Big(\frac{z-t}n\Big)-\log n\Big]d\nu(t)\quad(z\in\mathbb C),\qquad u(z)=\int U\Big(\frac{z-t}n\Big)d\nu(t)\quad(\operatorname{Im}z\le0),$$
$$\sigma(x)=\frac1n\int\sigma_0\Big(\frac{x-t}n\Big)d\nu(t)\quad(x\in\mathbb R).$$
By Lemma 1(b) and $|1+s|\le2+|w|$ we have $|G(w)|\le C+|\operatorname{Im}w|+\log(2+|w|)$, and $\int\log(2+|t|)\,d\nu<\infty$; so the integrals converge, locally uniformly for $v$.

> **Lemma 2.**
> - (a) $v$ is continuous on $\mathbb C$, $v(\bar z)=v(z)$, $\Delta v=2\pi\sigma(x)dx$ as distributions, and $0\le\sigma\le\frac1\pi$.
> - (b) $u(z)=\sum_{j=1}^n\log|z-\lambda_j|+v(z)$ for $\operatorname{Im}z\le0$.
> - (c) $u(z)\le|\operatorname{Im}z|$ for $\operatorname{Im}z\le0$, and $u(x-ih)\ge nU(-ih/n)$ for $x\in\mathbb R$, $h>0$.
> - (d) $v(z)\le v(z-i)\le v(z)+1$ for $\operatorname{Im}z\le0$.
> - (e) $\displaystyle\frac{b-a-4n}{2\pi}\le\int_a^b\sigma(x)\,dx\le\frac{b-a}\pi$ for all real $a<b$.

*Proof.* (a) For fixed $t$ the function $z\mapsto G((z-t)/n)$ has Laplacian $2\pi\cdot\frac1n\sigma_0(\frac{x-t}n)dx$ by Lemma 1(d) and scaling; integrate over $t$ (Fubini). Moreover $\sigma\le\frac1n\cdot\frac1\pi\cdot\nu(\mathbb R)=\frac1\pi$.

(b) $U(\frac{z-t}n)=\log|z-t|-\log n+G(\frac{z-t}n)$; use (2.1).

(c) Lemma 1(b),(c) and $\nu(\mathbb R)=n$.

(d) For $\operatorname{Im}z<0$, $\partial_yv(z)=\int\frac1n(\partial_yG)(\frac{z-t}n)\,d\nu(t)\in[-1,0]$ by Lemma 1(d). Integrate over the segment from $z-i$ to $z$.

(e) The upper bound is (a). By Lemma 1(d), $\sigma(x)\ge\frac1n\cdot\frac1{2\pi}\,\nu(\{t:|x-t|\ge2n\})=\frac1{2\pi}-\frac1{2\pi n}\nu(\{t:|x-t|<2n\})$, and by Fubini $\int_{\mathbb R}\nu(\{t:|x-t|<2n\})dx=4n\cdot n$. $\square$

---

## 3. An entire function $E$ with $\log|E|=u+O(\log n)$ below the real line

> **Lemma 3.** There is an entire function $E$ with the following properties.
> - (a) $E(\lambda_j)=0$ for $1\le j\le n$.
> - (b) $B^{-1}e^{u(z)}\le|E(z)|\le B\,e^{u(z)}$ for all $z$ with $\operatorname{Im}z\le0$, where $B\le Cn^2$. In particular $E$ has no zeros in $\mathbb C_-$.
> - (c) $|E(z)|\le C_*(2+|z|)^{C_*}e^{|y|}$ on $\mathbb C$.

*Proof.* Let $L=4n+2\pi\ (\le8n)$. By Lemma 2(a),(e) the function $x\mapsto\int_0^x\sigma$ is continuous, nondecreasing and has limits $\pm\infty$ at $\pm\infty$. For $k\in\mathbb Z$ choose $\tau_k$ with $\int_0^{\tau_k}\sigma=k$, and put $I_k=[\tau_k,\tau_{k+1}]$. These cells cover $\mathbb R$, do not overlap, and by Lemma 2(e)
$$\int_{I_k}\sigma=1,\qquad\pi\le|I_k|\le L. \tag{3.1}$$
Let $\xi_k=\int_{I_k}x\,\sigma(x)dx$. Then $\tau_k<\xi_k<\tau_{k+1}$ and
$$\int_{I_k}(x-\xi_k)\,\sigma(x)\,dx=0. \tag{3.2}$$
Put
$$\delta_k(z)=\log|z-\xi_k|-\int_{I_k}\log|z-x|\,\sigma(x)\,dx .$$

*Far cells.* Let $z=x_0+iy\in\mathbb C$ and let $d_k=\operatorname{dist}(x_0,I_k)\ge L$. The function $f(x)=\log|z-x|$ satisfies $|f''(x)|\le|z-x|^{-2}\le d_k^{-2}$ on $I_k$. By Taylor's formula at $\xi_k$, (3.1) and (3.2), $|\delta_k(z)|=|\int_{I_k}(f(\xi_k)-f(x))\sigma(x)dx|\le\frac12|I_k|^2d_k^{-2}$. For $x\in I_k$ we have $|x-x_0|\le d_k+|I_k|\le2d_k$, so $d_k^{-2}\le4(x-x_0)^{-2}$; averaging this over $I_k$,
$$|\delta_k(z)|\le2|I_k|\int_{I_k}\frac{dx}{(x-x_0)^2}\le2L\int_{I_k}\frac{dx}{(x-x_0)^2},\qquad\sum_{k:\,d_k\ge L}|\delta_k(z)|\le4L\int_L^\infty\frac{dx}{x^2}=4. \tag{3.3}$$

*The function $E_1$.* By (3.3), $\sum_k\delta_k$ converges uniformly on compact subsets of $\mathbb C$ after finitely many terms are omitted. So $V=v+\sum_k\delta_k$ is defined on $\mathbb C\setminus\{\xi_k\}$, continuous there, locally integrable, and by Lemma 2(a)
$$\Delta V=2\pi\sigma\,dx+2\pi\sum_k\big(\delta_{\xi_k}-1_{I_k}\sigma\,dx\big)=2\pi\sum_k\delta_{\xi_k}$$
(here $\delta_{\xi_k}$ is the unit mass at $\xi_k$). The points $\xi_k$ are distinct and have no finite accumulation point. Let $E_0$ be entire with simple zeros exactly at the $\xi_k$. Then $V-\log|E_0|$ has zero Laplacian, so it is the real part of an entire function $g$, and $E_1=E_0e^{g}$ is entire with
$$\log|E_1|=V=v+\sum_k\delta_k. \tag{3.4}$$

*Near cells, $|\operatorname{Im}z|\ge1$.* If $d_k<L$, then $I_k\subset[x_0-2L,x_0+2L]$. For $|y|\ge1$ we have $|f'(x)|\le|z-x|^{-1}\le(1+(x-x_0)^2)^{-1/2}$, so $|\delta_k(z)|\le\max_{I_k}f-\min_{I_k}f\le\int_{I_k}(1+(x-x_0)^2)^{-1/2}dx$. Summing over these cells and adding (3.3), we get from (3.4)
$$\big|\log|E_1(z)|-v(z)\big|\le4+2\operatorname{arcsinh}(2L)\qquad(|\operatorname{Im}z|\ge1). \tag{3.5}$$

*Near cells, all $z$ (crude upper bound).* There are at most $4L/\pi$ cells with $d_k<L$, and for each of them $|z-\xi_k|\le2L+|y|$ and $-\int_{I_k}\log|z-x|\,\sigma(x)dx\le\frac1\pi\int_{|x-x_0|<1}\log\frac1{|x-x_0|}dx<1$. Hence for all $z\in\mathbb C$
$$\log|E_1(z)|\le v(z)+4+\tfrac{4L}\pi\big(\log(2L+|y|)+1\big). \tag{3.6}$$
Also $v(z)\le|y|+1$ on $\mathbb C$: by symmetry let $y\le0$; then $v(z)\le v(z-i)=u(z-i)-\sum_j\log|z-i-\lambda_j|\le|y|+1$ by Lemma 2(b)–(d), because $|z-i-\lambda_j|\ge1$. So, by (3.6), $|E_1(z)|\le C_*(2+|z|)^{C_*}e^{|y|}$ on $\mathbb C$.

*The function $E$.* Put
$$E(z)=E_1(z-i)\prod_{j=1}^n(z-\lambda_j).$$
(a) and (c) are clear. Let $\operatorname{Im}z\le0$. Then $\operatorname{Im}(z-i)\le-1$, and by (3.5) and Lemma 2(b),(d)
$$\log|E(z)|=\sum_j\log|z-\lambda_j|+v(z-i)+\theta_1=u(z)+\theta_1+\theta_2,\qquad|\theta_1|\le4+2\operatorname{arcsinh}(2L),\quad0\le\theta_2\le1$$
(both sides are $-\infty$ if $z$ is one of the real $\lambda_j$). So (b) holds with $B=\exp(5+2\operatorname{arcsinh}(2L))\le e^5(4L+1)^2\le e^5(33n)^2$. Since $u$ is finite in $\mathbb C_-$, $E\ne0$ there. $\square$

*Remark.* The zeros of $E$ other than the $\lambda_j$ are $\xi_k+i$. They were moved off $\mathbb R$ on purpose: (b) then holds up to the real line, with no small-scale loss near the zeros. This matters when the contour below is exponentially close to $\mathbb R$.

---

## 4. The interpolating function

> **Proposition 4.** Let $n\ge2$, $\varepsilon=n^{-2}$, $R\ge1+2\varepsilon$, and $\operatorname{Im}\lambda_j\ge0$ for $1\le j\le n$. There is an entire function $F$ with
> - (a) $F(\lambda_j)=e^{iR\lambda_j}$ for $1\le j\le n$;
> - (b) $|F(z)|\le M\,e^{(1+\varepsilon)|\operatorname{Im}z|}$ on $\mathbb C$, where $M\le C\,n^5\log n\;\varrho(R)^{n-1}$.

*Proof.* Let $u,E,B$ be as in Sections 2 and 3, $\varrho=\varrho(R)$, and
$$h=\frac n{\sqrt{R^2-1}}.$$
Since $R^2-1\ge4\varepsilon$, $h\le n^2/2$. Lemma 1(e) with $\eta=h/n$, multiplied by $n$, reads
$$e^{Rh-nU(-ih/n)}=\varrho^{\,n}. \tag{4.1}$$
Let $k(w)=\frac{\sin(\varepsilon w)}{\varepsilon w}$, $k(0)=1$. Since $k(w)=\frac12\int_{-1}^1e^{i\varepsilon ws}ds$,
$$|k(w)|\le e^{\varepsilon|\operatorname{Im}w|}\min\Big(1,\frac1{\varepsilon|w|}\Big). \tag{4.2}$$

**Definition of $F$.** For $a>0$ let $\Gamma_a=\mathbb R-ia$, oriented from left to right, and
$$\Psi_a(z)=\frac1{2\pi i}\int_{\Gamma_a}\frac{e^{iR\zeta}\,k(\zeta-z)}{E(\zeta)\,(\zeta-z)}\,d\zeta\qquad(z\notin\Gamma_a).$$
On $\Gamma_a$ we have, by Lemma 3(b) and Lemma 2(c),
$$\Big|\frac{e^{iR\zeta}}{E(\zeta)}\Big|\le B\,e^{Ra-u(\zeta)}\le B\,e^{Ra-nU(-ia/n)}, \tag{4.3}$$
so by (4.2) the integrand is $O(|\zeta|^{-2})$, locally uniformly in $z$ and in $a$, and $\Psi_a$ is holomorphic off $\Gamma_a$. As a function of $\zeta\in\mathbb C_-$ the integrand is meromorphic with a single pole, at $\zeta=z$ (if $z\in\mathbb C_-$), with residue $e^{iRz}/E(z)$. Hence for $0<a<b$
$$\Psi_b(z)-\Psi_a(z)=\begin{cases}e^{iRz}/E(z),&-b<\operatorname{Im}z<-a,\\0,&\operatorname{Im}z>-a\ \text{ or }\ \operatorname{Im}z<-b.\end{cases}$$
Consequently the formulas
$$F(z)=e^{iRz}-E(z)\Psi_a(z)\quad(\operatorname{Im}z>-a),\qquad F(z)=-E(z)\Psi_a(z)\quad(\operatorname{Im}z<-a) \tag{4.4}$$
for all $a>0$ agree wherever two of them apply, and they define one entire function $F$.

**(a)** $\operatorname{Im}\lambda_j\ge0>-a$ and $E(\lambda_j)=0$, so the first formula gives $F(\lambda_j)=e^{iR\lambda_j}$.

**Growth.** If $|\operatorname{Im}z+h|\ge1$, then $|\Psi_h(z)|\le C_*e^{\varepsilon|y|}$ by (4.2), (4.3); by (4.4) and Lemma 3(c), $|F(z)|\le e^{Rh}+C_*(2+|z|)^{C_*}e^{(1+\varepsilon)|y|}$. In the strip $|\operatorname{Im}z+h|<1$ use $a=h+2$ in the same way. So $|F(z)|\le C_*(2+|z|)^{C_*}e^{(1+\varepsilon)|y|}$ on $\mathbb C$. By (S2), a bound $|F|\le M_0$ on one line $\operatorname{Im}z=-c$ with $0\le c\le1$ implies $|F(z)|\le M_0e^{(1+\varepsilon)(|y|+1)}\le e^2M_0e^{(1+\varepsilon)|y|}$. It remains to find such a line with $M_0\le Cn^5\log n\,\varrho^{n-1}$. We take
$$\text{Case 1: }h\ge\tfrac12,\ \text{the line }\operatorname{Im}z=0;\qquad\text{Case 2: }h<\tfrac12,\ \text{the line }\operatorname{Im}z=-1.$$

**The kernel.** In both cases, for $z$ on the line and $\zeta\in\Gamma_h$ we have $\frac12\le|\operatorname{Im}(\zeta-z)|\le n^2$. With $\tau=\operatorname{Re}(\zeta-z)$, (4.2) gives
$$\frac{|k(\zeta-z)|}{|\zeta-z|}\le\frac{e\,\min(1,(\varepsilon|\tau|)^{-1})}{\sqrt{\tau^2+1/4}}\le2e, \tag{4.5}$$
$$I(z):=\int_{\Gamma_h}\frac{|k(\zeta-z)|}{|\zeta-z|}|d\zeta|\le2e\Big[\int_0^{1/\varepsilon}\frac{d\tau}{\sqrt{\tau^2+1/4}}+\int_{1/\varepsilon}^\infty\frac{d\tau}{\varepsilon\tau^2}\Big]=2e\,[\operatorname{arcsinh}(2n^2)+1]\le C\log n. \tag{4.6}$$

**Case 1.** Let $x\in\mathbb R$. By Lemma 3(b) and Lemma 2(c), $|E(x)|\le Be^{u(x)}\le B$. By (4.3), (4.1), (4.6), $|\Psi_h(x)|\le CB\varrho^n\log n$. So $|F(x)|\le1+CB^2\varrho^n\log n\le Cn^4\log n\,\varrho^n$. Since $h\ge\frac12$, $R^2-1\le4n^2$ and $\varrho\le\sqrt{4n^2+1}+2n\le5n$. Hence $|F(x)|\le Cn^5\log n\,\varrho^{n-1}$.

**Case 2.** Let $\operatorname{Im}z=-1$. This line lies below $\Gamma_h$, so $F(z)=-E(z)\Psi_h(z)$, and $|E(z)|\le Be^{u(z)}\le eB$. By the first inequality in (4.3),
$$|F(z)|\le\frac{eB^2}{2\pi}\,e^{Rh}\int_{\Gamma_h}e^{-u(\zeta)}\,\frac{|k(\zeta-z)|}{|\zeta-z|}\,|d\zeta| . \tag{4.7}$$
Now $-u(\zeta)=\int\big[-nU(\tfrac{\zeta-t}n)\big]\frac{d\nu(t)}n$ and $\nu/n$ is a probability measure. By Jensen's inequality
$$e^{-u(\zeta)}\le\int e^{-nU((\zeta-t)/n)}\,\frac{d\nu(t)}n . \tag{4.8}$$
Fix $t\in\mathbb R$ and write $\zeta=t+x-ih$. We claim
$$e^{-nU((\zeta-t)/n)}\le C\,e^{-nU(-ih/n)}\Big(1+\frac{x^2}{h^2}\Big)^{-1}\ (|x|\le1),\qquad e^{-nU((\zeta-t)/n)}\le C\,e^{-nU(-ih/n)}\,h\ (|x|\ge1). \tag{4.9}$$
For $|x|\le1$ the points $(x-ih)/n$ and $-ih/n$ have modulus at most $\frac12\sqrt{5/4}<\frac34$ and at most $2/n$, so by Lemma 1(f)
$$nU\Big(\frac{x-ih}n\Big)-nU\Big(\frac{-ih}n\Big)\ge n\log\frac{|x-ih|}h-\frac Cn=\frac n2\log\Big(1+\frac{x^2}{h^2}\Big)-\frac Cn ,$$
and $n\ge2$ gives the first bound. For $|x|\ge1$, Lemma 1(c) and the first bound at $|x|=1$ give $e^{-nU((x-ih)/n)}\le e^{-nU((1-ih)/n)}\le Ce^{-nU(-ih/n)}h^2$, and $h<1$.

By (4.9), (4.5) and (4.6), for every real $t$,
$$\int_{\Gamma_h}e^{-nU((\zeta-t)/n)}\frac{|k(\zeta-z)|}{|\zeta-z|}|d\zeta|\le Ce^{-nU(-ih/n)}\Big[2e\int_{-1}^1\frac{dx}{1+x^2/h^2}+h\,I(z)\Big]\le C\,e^{-nU(-ih/n)}\,h\log n .$$
Average over $t$ with respect to $\nu/n$ and insert into (4.8), (4.7); with (4.1),
$$|F(z)|\le CB^2\,\varrho^n\,h\log n\le Cn^4\log n\;\varrho^n\,h .$$
Finally $h<\frac12$ means $R^2-1>4n^2\ge16$, so $R\le1.04\sqrt{R^2-1}$, $\varrho\le2.04\sqrt{R^2-1}=2.04\,n/h$, i.e. $\varrho h\le2.04\,n$. Hence $|F(z)|\le Cn^5\log n\,\varrho^{n-1}$ on the line $\operatorname{Im}z=-1$. $\square$

---

## 5. From $F$ to the inequality; proof of Theorem 1

> **Lemma 5** (well known). Let $\mathcal V=\operatorname{span}\{e^{i\lambda_jt}:1\le j\le n\}$, $\lambda_j\in\mathbb C$. For $p\in\mathcal V$, $t\in\mathbb R$ and $\delta>0$: $\ |p(t)|^2\le\frac n\delta\int_{t-\delta}^{t+\delta}|p(s)|^2ds$.

*Proof.* Let $e_1,\dots,e_m$ ($m\le n$) be an orthonormal basis of $\mathcal V$ in $L^2(0,\delta)$ and $K=\sum|e_l|^2$. As $\int_0^\delta K=m$, there is $t_0\in[0,\delta]$ with $K(t_0)\le m/\delta$, so $|q(t_0)|^2\le\frac m\delta\int_0^\delta|q|^2$ for all $q\in\mathcal V$. The space $\mathcal V$ is translation invariant; apply this to $q(s)=p(s+t-t_0)$ and note $[t-t_0,t-t_0+\delta]\subset[t-\delta,t+\delta]$. $\square$

> **Lemma 6.** Let $n\ge2$, $\varepsilon=n^{-2}$, and let $F$ satisfy (a), (b) of Proposition 4. Then for all $p=\sum_{j=1}^nc_je^{i\lambda_jt}$: $\ |p(R)|\le2n^{3/2}M\sup_{|t|\le1+3\varepsilon}|p(t)|$.

*Proof.* By (S4), $F(z)=\langle\mu,e^{iz\,\cdot}\rangle$ with a distribution $\mu$ supported in $[-1-\varepsilon,1+\varepsilon]$. For $g\in C^\infty(\mathbb R)$ let $(Tg)(t)=\langle\mu,g(t+\cdot)\rangle$.

1. $T(e^{i\lambda\,\cdot})(t)=F(\lambda)e^{i\lambda t}$ for $\lambda\in\mathbb C$. By (a), $Tp(t)=\sum_jc_je^{iR\lambda_j}e^{i\lambda_jt}=p(t+R)$.
2. $(Tg)(t)$ depends only on $g$ in a neighbourhood of $[t-1-\varepsilon,t+1+\varepsilon]$.
3. If $g\in C_c^\infty$ and $\hat g(\xi)=\int g(t)e^{-i\xi t}dt$, then $Tg(t)=\frac1{2\pi}\int F(\xi)\hat g(\xi)e^{i\xi t}d\xi$, so $\|Tg\|_{L^2(\mathbb R)}\le\sup_{\mathbb R}|F|\,\|g\|_{L^2}\le M\|g\|_{L^2}$.

Let $\chi\in C_c^\infty(\mathbb R)$, $0\le\chi\le1$, $\chi=1$ near $[-1-2\varepsilon,1+2\varepsilon]$, $\chi=0$ off $[-1-3\varepsilon,1+3\varepsilon]$, and $g=\chi p$. For $|t|\le\varepsilon$, 1 and 2 give $Tg(t)=Tp(t)=p(t+R)$. By 3,
$$\int_{-\varepsilon}^{\varepsilon}|p(R+t)|^2dt\le M^2\int|\chi p|^2\le M^2(2+6\varepsilon)\sup_{|t|\le1+3\varepsilon}|p|^2 .$$
By Lemma 5 with $\delta=\varepsilon$, $|p(R)|^2\le n^3\cdot M^2(2+6\varepsilon)\sup_{|t|\le1+3\varepsilon}|p|^2$, and $2+6\varepsilon\le\frac72<4$. $\square$

**Proof of Theorem 1.** Let $q(t)=\sum_jc_je^{i\mu_jt}$ with $\operatorname{Im}\mu_j\ge0$, and $R_0>1$. Put $\theta=3\varepsilon=3n^{-2}$, $p(t)=q(t/(1+\theta))$, $\lambda_j=\mu_j/(1+\theta)$, $R=(1+\theta)R_0>1+2\varepsilon$. Proposition 4 and Lemma 6 give
$$|q(R_0)|=|p(R)|\le C\,n^{13/2}\log n\;\varrho((1+\theta)R_0)^{n-1}\sup_{[-1,1]}|q| .$$
Moreover
$$\log\frac{\varrho((1+\theta)R_0)}{\varrho(R_0)}=\int_1^{1+\theta}\frac{d\tau}{\sqrt{\tau^2-R_0^{-2}}}\le\int_1^{1+\theta}\frac{d\tau}{\sqrt{\tau^2-1}}=\operatorname{arccosh}(1+\theta)\le\sqrt{2\theta}=\frac{\sqrt6}n$$
(the last inequality is $\cosh a\ge1+a^2/2$). So $\varrho((1+\theta)R_0)^{n-1}\le e^{\sqrt6}\varrho(R_0)^{n-1}$, and $n^{13/2}\log n\le Cn^7$. $\blacksquare$

---

## 6. Proof of the claims

**Claim 2(a).** Let $J=[a_0-\ell,a_0+\ell]$ and $t=a_0+\ell+d$, $d\ge0$. If $d=0$ there is nothing to prove. Otherwise apply Theorem 1 to $\tilde p(s)=p(a_0+\ell s)=\sum_jc_je^{i\lambda_ja_0}e^{i\ell\lambda_js}$, whose frequencies $\ell\lambda_j$ have $\operatorname{Im}\ge0$, at the point $R=1+d/\ell=1+2d/|J|$. With $r=1+d/|J|$ we have $R=2r-1$ and $\varrho(R)=\rho(r)$. So $|p(t)|\le Cn^7\rho(1+d/|J|)^{n-1}\sup_J|p|$. $\square$

**Claim 2(b).** Let $\kappa=\max_j|\operatorname{Im}\lambda_j|$, $J\subset I$, $t\in I$. If $t\in J$ there is nothing to prove, since all factors on the right are $\ge1$ (we may take $C\ge1$). First let $t$ lie to the right of $J$, at distance $d$. The sum $q(s)=e^{-\kappa s}p(s)$ has frequencies $\lambda_j+i\kappa\in\overline{\mathbb C_+}$. By (a), $e^{-\kappa t}|p(t)|\le Cn^7\rho(1+d/|J|)^{n-1}\sup_{s\in J}e^{-\kappa s}|p(s)|$, hence $|p(t)|\le Cn^7\rho(1+d/|J|)^{n-1}e^{\kappa(t-\min J)}\sup_J|p|$. Here $t-\min J=|J|+d\le|I|$ and $\rho$ is increasing, so $\rho(1+d/|J|)\le\rho(|I|/|J|)$. If $t$ lies to the left of $J$, apply this to $p(-s)$, whose frequencies are $-\lambda_j$. $\square$

**Claim 1.** The upper bound is Claim 2(b) with real frequencies. The first inequality is $T_{n-1}(2r-1)=\frac12(\rho(r)^{n-1}+\rho(r)^{-(n-1)})$. For $T_{n-1}(2r-1)\le M_n(r)$: for a polynomial $P$ of degree $\le n-1$ the function $P\big(\frac{e^{i\epsilon t}-1}{i\epsilon}\big)$ is an exponential sum with the $n$ real frequencies $0,\epsilon,\dots,(n-1)\epsilon$, and it converges to $P(t)$ locally uniformly as $\epsilon\to0$. With $P=T_{n-1}$, $J=[-1,1]\subset I=[-1,2r-1]$, $|I|=r|J|$, we get $T_{n-1}(2r-1)\le\sup_I|P|\le M_n(r)\sup_J|P|=M_n(r)$. $\square$

**Claim 3.** *Upper bound.* $2\sqrt{r^2-r}\le2r-1$, so $\rho(r)\le4r-2<4r$, and Claim 2(b) gives $\sup_I|p|\le\big(4(Cn^7)^{1/(n-1)}|I|/|J|\big)^{n-1}e^{|I|\max|\operatorname{Im}\lambda_j|}\sup_J|p|$, i.e. $A_n^{real}\le A_n\le4(Cn^7)^{1/(n-1)}\to4$. *Lower bound.* $M_n(r)\le(A_n^{real}r)^{n-1}$ for all $r\ge1$, so by Claim 1 $A_n^{real}\ge\lim_{r\to\infty}T_{n-1}(2r-1)^{1/(n-1)}/r=(2^{n-2}2^{n-1})^{1/(n-1)}=4\cdot2^{-1/(n-1)}\to4$. *Fixed $r$.* Take $(n-1)$-th roots in Claim 1. $\square$

**Claim 4.** *Upper bound.* $p(t)=f(-t)=\sum_jb_je^{i(i\mu_j)t}$ has frequencies $i\mu_j$ with $\operatorname{Im}(i\mu_j)=\operatorname{Re}\mu_j\ge0$. Apply Claim 2(a) with $J=[-a-1,-a]$, $t=0$, $d=a$: $|f(0)|\le Cn^7\rho(1+a)^{n-1}\max_{[a,a+1]}|f|$. Here $\rho(1+a)=\varrho(1+2a)$, and $\cosh(2b)=1+2\sinh^2b$ gives $\log\rho(1+a)=\operatorname{arccosh}(1+2a)=2\operatorname{arcsinh}\sqrt a\le2\sqrt a$. (This holds for all $a>0$.)

*Sharpness.* Suppose $|f(0)|\le C'n^{C'}e^{cn\sqrt a}\max_{[a,a+1]}|f|$ for all $n$, all $0<a\le1$ and all such $f$. Apply it to the exponential sums that converge to $P(x)=T_{n-1}(2x-2a-1)$ as in the proof of Claim 1 (their exponents are purely imaginary, so $\operatorname{Re}\mu_j=0$): $\frac12e^{2(n-1)\operatorname{arcsinh}\sqrt a}\le T_{n-1}(1+2a)=|P(0)|\le C'n^{C'}e^{cn\sqrt a}$. Let $n\to\infty$ with $a$ fixed: $2\operatorname{arcsinh}\sqrt a\le c\sqrt a$ for every $a\in(0,1]$. Let $a\to0$: $c\ge2$. $\square$

---

## 7. Remarks

1. **Where the sharp base comes from.** Up to powers of $n$ the only estimate that costs anything is $u(x-ih)\ge nU(-ih/n)$ in Lemma 2(c), an equality at $x=0$ when all $\lambda_j$ are equal to $0$. The choice $h=n/\sqrt{R^2-1}$ minimizes $Rh-nU(-ih/n)$ (indeed $\frac d{d\eta}U(-i\eta)=\sqrt{1+\eta^2}/\eta=R$ there), and the minimum is $n\log\varrho(R)$.
2. **Why $n-1$ and not $n$.** For $R\lesssim n$ one factor $\varrho$ is absorbed by $n^C$. For $R\gtrsim n$ the contour is at the small height $h\approx n/R$; near a cluster of frequencies $1/|E|$ is large only on a piece of $\Gamma_h$ of length about $h$, and this gains the factor $h\approx2n/\varrho$. Jensen's inequality (4.8) makes this uniform in the position of the frequencies.
3. **Uniformity in the frequencies.** Only $0\le\sigma\le1/\pi$ and Lemma 2(d),(e) enter the error terms, so nothing depends on the distances between the $\lambda_j$.
4. **Closed form.** For $\operatorname{Im}z\le0$ one has $u(z)=\sum_jU(\frac{z-\lambda_j}n)-\frac1n\sum_j\operatorname{Im}\lambda_j$ (the function $t\mapsto G(\frac{z-t}n)-\frac{\operatorname{Im}t}n$ is harmonic in $\mathbb C_+$ with logarithmic growth). This is used in the code, not in the proof.
5. **No effort was made to optimize the power of $n$** (the proof gives $n^{13/2}\log n$).

## 8. Numerical sanity checks

All scripts and outputs are in `code_blind_A/`. They use ordinary floating-point arithmetic (high precision in item 5) and are not part of the proof.

1. `check_weight.py` (`check_weight_output.txt`). Lemma 1 on 800 000 random points of scales $10^{-6}$ to $10^4$, the density $\sigma_0$, and the identity (e): all correct up to rounding.
2. `check_construction.py` (`check_construction_output.txt`). $E$ and $F$ were built as in Sections 2–4 for seven configurations ($n=5,\dots,10$; equal, clustered, spread, and complex frequencies) and $R$ between $1.1$ and $40$. On the lines $\operatorname{Im}z=0,-0.001,-0.3,-1,-5,-40$ one finds $|\log|E|-u|\le1.2$ (Lemma 3 allows about $15$). On the line used in the proof $\sup|F|\le0.83\,\varrho^{n-1}$, with the largest ratio for equal frequencies.
3. `check_construction.py continuation` (`check_continuation_output.txt`). An independent test of $F(\lambda_j)=e^{iR\lambda_j}$: $F$ is computed only below $\Gamma_h$, where $F=-E\Psi_h$ and $e^{iR\lambda_j}$ does not occur in the formula, and is continued up to the $\lambda_j$ by a sampling series for band-limited functions. The errors are between $10^{-9}$ and $5\cdot10^{-7}$ for real and complex $\lambda_j$.
4. `check_large_ratio.py` (`check_large_ratio_output.txt`). The integral in (4.7) (Case 2) for $R$ up to $10^{30}$: divided by $\varrho^{n-1}n\log n$ it stays below $11.1$ for all tested frequencies and does not grow with $R$; with $\varrho^{n-2}$ in place of $\varrho^{n-1}$ it blows up. So the exponent $n-1$ comes out exactly.
5. `check_inequality.py` (`check_inequality_output.txt`). The final inequality itself, in the $L^2$ form $\sqrt2\,|p(R)|/(\varrho^{n-1}\|p\|_{L^2(-1,1)})$, maximized over $p$ by high-precision linear algebra, for $2\le n\le16$, $1.0001\le R\le10^8$, for random real and complex frequencies on many scales, and after a local maximization for $3\le n\le6$. In these tests the maximum never exceeds the value for polynomials (to the four printed decimals), and that value is at most $13.1$.

## 9. Verdict

* Claim 1: **VALID** (independent proof complete).
* Claim 2: **VALID** (independent proof complete), both (a) and (b).
* Claim 3: **VALID** (independent proof complete).
* Claim 4: **VALID** (independent proof complete).

Level: 1 (statements only). In all claims one may take $C\,n^{C}$ to be $C\,n^7$.

**Corrections to the statements.** None is needed. One clarification: in Claim 4 the optimality of the constant $2$ is to be read uniformly in $0<a\le1$ (it is attained only in the limit $a\to0$). For a fixed $a$ the proof gives the smaller exponent $2(n-1)\operatorname{arcsinh}\sqrt a$, and this one is optimal for that $a$.
