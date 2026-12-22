Curated by Paata Ivanisvili

# N082, second folder, constructor A: the uniform linear problem (LIN) is FALSE; consequences for the bi-Lipschitz factorization

Tuesday 22 December 2026, PT. Conventions: $\partial_z=\frac12(\partial_x-i\partial_y)$, $dA$ = area, $\fint_0^{2\pi}=\frac1{2\pi}\int_0^{2\pi}$, $\nabla u=2u_{\bar z}$ for real $u$.

## 0. Status and claims

| # | Claim | Tag |
|---|---|---|
| Theorem 1 | Inequality (1) of `../nodal-bilipschitz/NOTE.md` fails for every constant; hence (LIN) has no solution with a constant independent of $f$ | [proved, Part I] |
| Theorem 2 | (nonlinear) see Part II | see Part II |

This corrects the expectation ("(1) looks TRUE") in the note and in the hints: the one-pole case is true, but harmonic measure of a suitable rough simply connected domain is a counterexample.

---

# Part I. The linear problem

## 1. Statement

For $f$ holomorphic in $\mathbb D$ and real $\psi,\Theta\in C_c^\infty(\mathbb D)$ consider
$$\int_{\mathbb D}|f||\psi|\,dA\ \le\ C\Bigl(\|\Delta\Theta\|_{L^1}+\|f\,\partial_z\psi-\partial_z^2\Theta\|_{L^1}\Bigr).\tag{1}$$
(LIN) with constant $C$: for every $f$ and every real $\rho$ with $|\rho|\le|f|$ there is $V$ with $4\operatorname{Re}\partial_z(V_{\bar z}f)=\rho$ in $\mathcal D'(\mathbb D)$ and $\|V_{\bar z}\|_\infty+\|\operatorname{Re}V_z\|_\infty\le C$.

**Theorem 1.** There is $c>0$ such that for every $a\in(0,\frac12]$ there are a polynomial $f$ and real $\psi,\Theta\in C_c^\infty(\mathbb D)$ with
$$\int|f||\psi|\,dA\ \ge\ \frac ca\,\Bigl(\|\Delta\Theta\|_{L^1}+\|f\,\partial_z\psi-\partial_z^2\Theta\|_{L^1}\Bigr)>0 .$$
So (1) holds with no constant $C$, and (LIN) holds with no constant $C$.

*(LIN) implies (1).* If $V$ solves (LIN) for $\rho=|f|\operatorname{sgn}\psi$, then
$\int|f||\psi|=\int\rho\psi=-4\operatorname{Re}\int V_{\bar z}f\psi_z=-4\operatorname{Re}\int V_{\bar z}(\Theta_{zz}+E)$ with $E=f\psi_z-\Theta_{zz}$, and
$\int V_{\bar z}\Theta_{zz}=-\int V\Theta_{zz\bar z}=\int V_z\Theta_{z\bar z}=\frac14\int V_z\Delta\Theta$. Hence $\int|f||\psi|\le\|\operatorname{Re}V_z\|_\infty\|\Delta\Theta\|_1+4\|V_{\bar z}\|_\infty\|E\|_1$, which is (1) with constant $4C$. So it is enough to prove the first statement.

**Idea.** Let $\Omega$ be simply connected, $\phi:\mathbb D\to\Omega$ conformal, $\Theta$ = Green's function of $\Omega$, extended by $0$. Its cost is $O(1)$ (total mass of harmonic measure), because $\Theta=0$ on $\partial\Omega$. Inside $\Omega$ the term $\partial_\zeta^2\Theta$ is large if $\log\phi'$ oscillates at many scales, and one can choose $\phi$ so that $\partial_\zeta^2\Theta/f$ is $\partial_\zeta$ of a large *real* function $\psi$. With $F=(f\circ\phi)\phi'$ one takes $F=S$, an approximation of a singular inner function with small Bloch norm, $\psi=\Lambda\log\frac1{|S|}$ and $\log\phi'=-\Lambda\int zS'$. Then $\psi$ is of size $\Lambda$ inside and $|f\psi|$ is negligible at the boundary.

## 2. Riesz products

**Lemma 1.** Let $0<a\le\frac12$. There are integers $0<N_1<N_2<\dots$ (each $N_{j+1}$ may be taken as large as one likes, depending on $N_1,\dots,N_j$) such that $\mu_n(\theta)=\prod_{j=1}^n(1+a\cos N_j\theta)$ and its Poisson extension $P_n$ satisfy for all $n$:
(i) $\mu_n>0$, $\fint_0^{2\pi}\mu_n=1$; (ii) $(1-|z|^2)\,|\nabla P_n(z)|\le5a\,P_n(z)$ in $\mathbb D$; (iii) $\fint_0^{2\pi}\mu_n^{1/2}\le(1-\frac{a^2}{20})^n$.

*Proof.* Induction; $\mu_0=1$. Let $\mu_n$ be constructed, $d$ its degree, $\tilde\mu_n(z)=\sum_{|k|\le d}\hat\mu_n(k)z^k$, and let $N=N_{n+1}>d+2$. All frequencies of $\mu_n(\theta)e^{iN\theta}$ are positive, so
$$P_{n+1}(z)=P_n(z)+a\operatorname{Re}\bigl(z^N\tilde\mu_n(z)\bigr).$$
In particular (i). Write $z=re^{i\theta}$. Since $|r^{N+k}-r^N|\le|k|(1-r)r^{N-d}$ for $|k|\le d$, and $\sup_r N(1-r)^2r^{N-d-1}+\sup_r(1-r)r^{N-d-1}=O(1/N)$, we get, with $C_n$ depending on $\mu_n$ only,
$$\bigl|z^N\tilde\mu_n(z)-r^Ne^{iN\theta}\mu_n(\theta)\bigr|\le\tfrac{C_n}N,\qquad(1-r^2)\bigl|\partial_z(z^N\tilde\mu_n(z))\bigr|\le(1-r^2)Nr^{N-1}\mu_n(\theta)+\tfrac{C_n}N .$$
Moreover $(1-r^2)Nr^{N-1}\le2$, and $(1-r^2)Nr^{N-1}\le2Ke^{-K/2}$ if $N(1-r)\ge K\ge2$. Let $q_n=\sup_{\mathbb D}(1-|z|^2)|\nabla P_n|/P_n$ and let $\eta>0$. Recall that $|\nabla\operatorname{Re}\beta|=|\beta'|$ for holomorphic $\beta$, and that $P_n$ is smooth on $\overline{\mathbb D}$ and bounded below by $\min\mu_n>0$.
*If $N(1-r)\ge K$:* $(1-r^2)|\nabla P_{n+1}|\le q_nP_n+2aKe^{-K/2}\max\mu_n+C_n/N$ and $P_{n+1}\ge P_n-ae^{-K/2}\max\mu_n-C_n/N$. For $K$ large and then $N$ large the quotient is $\le q_n+\eta$.
*If $N(1-r)\le K$:* $(1-r^2)|\nabla P_n|=O(K/N)$ and $P_n(z)=\mu_n(\theta)+O(K/N)$, so the quotient is at most $\frac{2a\mu_n(\theta)+O(K/N)}{(1-a)\mu_n(\theta)-O(K/N)}\le4a+\eta$ for $N$ large.
So $q_{n+1}\le\max(q_n,4a)+\eta$; choosing $\eta=2^{-n-1}a$ at step $n$ gives (ii). For (iii): by Fejér's lemma $\fint(\mu_n(1+a\cos N\theta))^{1/2}\to\fint\mu_n^{1/2}\cdot\fint(1+a\cos t)^{1/2}dt$ as $N\to\infty$, and $(1+x)^{1/2}\le1+\frac x2-\frac{x^2}8+\frac{x^3}{16}$ gives $\fint(1+a\cos t)^{1/2}dt\le1-\frac{a^2}{16}$. $\square$

**The function $S$.** Let $\mathcal H_n(z)=1+2\sum_{k\ge1}\hat\mu_n(k)z^k$, a polynomial with $\operatorname{Re}\mathcal H_n=P_n$, and $S=S_n:=e^{-\mathcal H_n}$. Then $|S|=e^{-P_n}<1$, $S(0)=e^{-1}$, and since $|\mathcal H_n'|=|\nabla P_n|$ and $xe^{-x}\le e^{-1}$,
$$(1-|z|^2)|S'(z)|\le5aP_ne^{-P_n}\le2a\qquad(z\in\mathbb D).\tag{2}$$

## 3. Proof of Theorem 1

*The domain.* Put $\Lambda=\frac1{4a}$, $b(z)=-\Lambda\int_0^zwS'(w)\,dw$, $\phi(z)=\int_0^ze^{b}$. By (2), $(1-|z|^2)\,|z\phi''/\phi'|=(1-|z|^2)\Lambda|z|^2|S'|\le\frac12$, so $\phi$ is univalent in $\mathbb D$ (Becker's criterion). Moreover $|b'(z)|\le\frac{|z|}{2(1-|z|^2)}$, so $|b(z)|\le\frac14\log\frac1{1-|z|^2}$,
$$|\phi'(z)|\le(1-|z|^2)^{-1/4},\qquad|\phi(z)|\le\int_0^1(1-t)^{-1/4}dt=\tfrac43,\qquad|\phi'|\ge(\tfrac34)^{1/4}\ \text{for}\ |z|\le\tfrac12.$$
Let $\Omega=\phi(\mathbb D)\subset D(0,\frac43)$ and $f=\frac S{\phi'}\circ\phi^{-1}$, holomorphic in $\Omega$.

*Transfer to the disc.* For real functions $\psi,\Theta$ on $\Omega$ put $\Psi=\psi\circ\phi$, $\Xi=\Theta\circ\phi$. Then $\Xi_{zz}=(\Theta_{\zeta\zeta}\circ\phi)\phi'^2+b'\Xi_z$ and $(f\psi_\zeta)\circ\phi\;\phi'^2=S\Psi_z$. So
$$\int_\Omega|f\psi_\zeta-\Theta_{\zeta\zeta}|dA=\int_{\mathbb D}|S\Psi_z-\Xi_{zz}+b'\Xi_z|dA,\quad\int_\Omega|\Delta\Theta|dA=\int_{\mathbb D}|\Delta\Xi|dA,\quad\int_\Omega|f\psi|dA=\int_{\mathbb D}|S\Psi||\phi'|dA.\tag{3}$$

*The test functions.* Let $\chi\in C^\infty([0,1])$ with $\chi(r)=\log\frac1r$ for $r\ge\frac12$, $\chi$ constant near $0$; $\Xi=\chi(|z|)$, $\Psi=\Lambda P_n=-\Lambda\log|S|$. Below, $C$ denotes absolute constants.
For $|z|\ge\frac12$: $\Xi_z=-\frac1{2z}$, $\Xi_{zz}=\frac1{2z^2}$, $\Psi_z=-\frac\Lambda2\frac{S'}S$, $b'=-\Lambda zS'$, hence
$$S\Psi_z-\Xi_{zz}+b'\Xi_z=-\tfrac\Lambda2S'-\tfrac1{2z^2}+\tfrac\Lambda2S'=-\tfrac1{2z^2}:$$
the terms of size $\Lambda|S'|$ cancel exactly. For $|z|\le\frac12$, $\Lambda|S'|\le\frac{2a\Lambda}{3/4}<1$ and all terms are bounded by $C$. So $|S\Psi_z-\Xi_{zz}+b'\Xi_z|\le C$ and $|\Delta\Xi|\le C1_{|z|\le1/2}$ in $\mathbb D$.

*Cut-off.* For small $t>0$ let $\beta=\beta_t(|z|)$ be smooth, $\beta=1$ for $|z|\le1-2t$, $\beta=0$ for $|z|\ge1-t$, decreasing in $|z|$. Put $\Psi^t=\beta\Psi$ and $\Xi^t=-\int_{|z|}^1\chi'(s)\beta_t(s)ds$. Both are in $C_c^\infty(\mathbb D)$, $\Xi^t_z=\beta\Xi_z$, $\Delta\Xi^t=\beta\Delta\Xi+\nabla\beta\cdot\nabla\Xi$, and
$$S\Psi^t_z-\Xi^t_{zz}+b'\Xi^t_z=\beta\,(S\Psi_z-\Xi_{zz}+b'\Xi_z)+\beta_z\,(S\Psi-\Xi_z).$$
Since $\int|\nabla\beta|dA\le C$ and $|\Xi_z|\le1$ near the circle, both right-hand quantities in (3) for $\Psi^t,\Xi^t$ are at most $C+\int|\nabla\beta_t||S\Psi|dA$, and as $t\to0$ (all functions are smooth on $\overline{\mathbb D}$)
$$\int|\nabla\beta_t||S\Psi|dA\ \to\ \int_0^{2\pi}|S\Psi|d\theta=\Lambda\int_0^{2\pi}\mu_ne^{-\mu_n}d\theta\le\Lambda\int_0^{2\pi}\mu_n^{1/2}d\theta\le2\pi\Lambda\bigl(1-\tfrac{a^2}{20}\bigr)^n .$$
Choose $n$ so that the last quantity is $\le1$, then $t\le\frac18$ small. So the two terms on the right of (1) are together at most $C$.

*Left side.* By Harnack, $\frac13\le P_n\le3$ on $|z|\le\frac12$. There $|S|\ge e^{-3}$, $|\phi'|\ge\frac9{10}$, $\Psi^t=\Psi\ge\frac\Lambda3$. So $\int_\Omega|f\psi|dA\ge\frac\pi4\cdot\frac\Lambda3\cdot\frac9{10}e^{-3}=c_0\Lambda$.

*Conclusion.* $\psi^t=\Psi^t\circ\phi^{-1}$ and $\Theta^t=\Xi^t\circ\phi^{-1}$ belong to $C_c^\infty(\Omega)$. By Runge's theorem ($\Omega$ is simply connected) $f$ is a uniform limit, on a neighbourhood of their supports, of polynomials. So there is a polynomial with left side $\ge\frac{c_0}2\Lambda$ and right side $\le2C$, on the disc $D(0,\frac43)$. Scaling $D(0,\frac43)$ to $\mathbb D$ ($f(R\cdot),\psi(R\cdot),R^{-1}\Theta(R\cdot)$, $R=\frac43$) changes the quotient by the factor $R^{-1}$. Since $\Lambda=\frac1{4a}$, Theorem 1 follows. $\blacksquare$

**Remark 1 (where the positive heuristics fail).** The mass $\Delta\Theta=2\pi(\omega_\Omega-\delta)$ sits on the rough curve $\partial\Omega$ and is spread over all scales; $\int|\Theta_{\zeta\zeta}|dA=\infty$ in the limit. The one-pole multiplier of the hints works for each point of $\partial\Omega$ separately, but the multipliers are incompatible. The number of scales is about $a^{-2}\log\frac1a$, the gain is $\frac1a$.

**Remark 2 (smooth right-hand sides).** For the application only $\rho=\nabla\eta\cdot\nabla u=2\operatorname{Re}(\eta_{\bar z}f)$ with a fixed smooth $\eta$ is needed. If $\nabla\eta(\zeta_0)\ne0$, put a copy of $\Omega$ of a small fixed size $r$ at $\zeta_0$ and multiply $f$ by a unimodular constant $e^{i\alpha}$ and $\Theta$ accordingly is not needed: rotate the copy instead. Then $\bigl|\int\rho\psi\bigr|\ge cr\Lambda|\nabla\eta(\zeta_0)|$ while the right side of (1) is $O(1)$ in the scale of the copy. So for a fixed $\eta$ with $\nabla\eta\not\equiv0$ the linearized problem has no solution bounded independently of $u$ either.
