Curated by Paata Ivanisvili

# N082, second folder, constructor A: a negative answer for every fixed $\varphi$; the uniform linear problem (LIN) is false

Tuesday 22 December 2026, PT. Conventions: $\partial_z=\frac12(\partial_x-i\partial_y)$, $dA$ = area, $\fint_0^{2\pi}=\frac1{2\pi}\int_0^{2\pi}$, $\nabla u=2u_{\bar z}$ for real $u$.

## 0. Status and claims

**Status.** Complete written proofs, read twice by the author as a hostile reader; no outside check yet. No numerics are used (two small sanity checks of formulas, Section 12).

| # | Claim | Tag |
|---|---|---|
| Theorem 1 | Inequality (1) of `../nodal-bilipschitz/NOTE.md` fails for every constant; hence (LIN) has no solution with a constant independent of $f$ | [proved, Part I] |
| Theorem 2 | Let $\varphi>0$ be a given nonconstant solution of $\Delta\varphi+q\varphi=0$ (for example the one of NPS, Lemma 3.3, $q\equiv\lambda\ne0$). For every $L$ there is a solution $F$ such that no $h$ with $F=\varphi(U\circ h)$, $U$ harmonic, is $L$-bi-Lipschitz on $\frac12\mathbb D$ | [proved, Part II] |
| Theorem 3 | Boundary structures can force the flux of $\nabla U$ to be at most the flux of $\nabla u$ up to $\varepsilon$, for all $L$-bi-Lipschitz $h$ with $U\circ h=u$ ($\mathcal N\equiv0$) | [proved, Part II] |
| Theorem 4 | If $\varphi$ may depend on $F$, $|\varphi-1|\le C_0\|q\|$: no bound $L\le1+M\|q\|$ | [proved, Section 10] |
| Open | Theorem 2 with $\varphi$ depending on $F$; the one-sided bound (Q2-Lip) for all admissible maps | [open] |

So the answer to the question of Nazarov, Polterovich and Sodin (Section 7.1) is **negative** for the function $\varphi$ of their Lemma 3.3: $\|dh\|,\|dh^{-1}\|\le C(\|q\|)$ cannot be achieved by any choice of $h$, already for constant $q$. The earlier result (`../bilipschitz-factorization`) excluded only the map $h$ constructed by NPS.

This also corrects the expectation ("(1) looks TRUE") of the note and of the hints. The one-pole case of (1) is true; harmonic measure of a suitable rough simply connected domain is a counterexample.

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

**Remark 2 (smooth right-hand sides).** For the factorization only $\rho=\nabla\eta\cdot\nabla u$ with a fixed smooth $\eta$ is needed. This does not help: rotated copies of $\Omega$ of a small fixed size at a point where $\nabla\eta\ne0$ give the same conclusion; see the proof of Theorem 4.

---

# Part II. The nonlinear problem

## 4. Statement

**Theorem 2.** Let $q\in C^\infty(\overline{\mathbb D})$ be real and let $\varphi>0$ be a solution of $\Delta\varphi+q\varphi=0$ in $\mathbb D$ that is not constant in $\frac12\mathbb D$. For every $L<\infty$ there is a real solution $F$ of $\Delta F+qF=0$ in $\mathbb D$ such that no homeomorphism $h$ of $\mathbb D$ onto a domain with $F=\varphi\,(U\circ h)$, $U$ harmonic in $h(\mathbb D)$, is $L$-bi-Lipschitz on $\frac12\mathbb D$.

For $q\equiv\lambda\ne0$ no positive solution is constant on a disc, so the theorem applies to every $\varphi$, in particular to the function $\varphi$ of Lemma 3.3 of Nazarov, Polterovich and Sodin: for this $\varphi$ no choice of $h$ in $F=\varphi(U\circ h)$ gives a bound $\|dh\|,\|dh^{-1}\|\le C(\|q\|)$. **Order of the quantifiers:** $\varphi$ is given first, then $F$ is chosen. A function $\varphi$ that depends on $F$ is not covered (Section 10).

*Conventions.* $\mathbb H$ upper half plane, $z=x+iy$. $h$ is $L$-bi-Lipschitz if $L^{-1}|\zeta_1-\zeta_2|\le|h(\zeta_1)-h(\zeta_2)|\le L|\zeta_1-\zeta_2|$. Replacing $h,U$ by $\bar h$, $U(\bar\cdot)$ we may assume that $h$ preserves orientation. $L$ is fixed; $C$ denotes constants that depend on $L$ only, unless said otherwise.

**Idea.** Compare the flux of $\nabla U$ with the flux of $\nabla u$, $u=F/\varphi$. The total flux of $\nabla U$ through a closed curve is $0$, that of $\nabla u$ is $\int\Delta u=-\int\nabla\eta\cdot\nabla u$, $\eta=2\log\varphi$. So there must be a mismatch of fluxes on every closed curve around a place where $\nabla\eta\ne0$. We construct boundary structures (rough domain and oscillating $u$) that force the mismatch to be $\le\varepsilon$ in the mean, for every $L$-bi-Lipschitz $h$. The minimal mismatch that can be forced is a function $\mathcal N$ of the direction of the flow; it is subharmonic, and at a point where it is positive and twice differentiable the construction of Part I improves it. So $\mathcal N\equiv0$.

## 5. Data, responses, compactness

**Data.** A pair $(b,F)$ of bounded holomorphic functions in $\mathbb H$ with $\sup_{\mathbb H}2y|b'(z)|\le\frac12$. Let $\phi$ be a primitive of $e^b$, $\mathbf w=\mathbf u+i\mathbf v$ a primitive of $F$, $\Omega=\phi(\mathbb H)$, $u=\mathbf u\circ\phi^{-1}$. By Becker's criterion (in the discs $|z-iR|<R$, where $R^{-1}(R^2-|z-iR|^2)\le2y$, and $R\to\infty$) $\phi$ is univalent and extends to a $3$-quasiconformal homeomorphism of $\mathbb C$. $\phi$ is Lipschitz on $\overline{\mathbb H}$. Note $|\nabla u|\circ\phi=|F|/|\phi'|$.

**Response** to $(b,F)$: an $L$-bi-Lipschitz orientation preserving homeomorphism $h$ of $\overline\Omega$ onto the closure of a domain $\Omega'=h(\Omega)$ such that $U=u\circ h^{-1}$ is harmonic in $\Omega'$. The identity is a response. Let $V$ be a harmonic conjugate of $U$, $\tilde{\mathbf v}=V\circ h\circ\phi$. Since $h^{\pm1}$ are $L$-Lipschitz, $L^{-1}|\nabla u|\le|\nabla U|\circ h\le L|\nabla u|$, and along a segment $[z_1,z_2]\subset\mathbb H$
$$|\tilde{\mathbf v}(z_1)-\tilde{\mathbf v}(z_2)|\le\int_{h\phi[z_1,z_2]}|\nabla U|ds\le L^2\int_{[z_1,z_2]}|F||dz|.$$
So $\tilde{\mathbf v}$ is Lipschitz on $\overline{\mathbb H}$. The **mismatch** is $\mathbf m=\tilde{\mathbf v}-\mathbf v$ on $\mathbb R$; $|\mathbf m'|\le(L^2+1)|F|$ a.e. (The flux of $\nabla u$ through $\phi([x_1,x_2])$, in the direction out of $\Omega$, is $\mathbf v(x_2)-\mathbf v(x_1)$; that of $\nabla U$ through the image is $\tilde{\mathbf v}(x_2)-\tilde{\mathbf v}(x_1)$.)

**Lemma 2 (compactness).** Let $(b_i,F_i)$ be data, uniformly bounded, converging locally uniformly in $\mathbb H$ to $(b,F)$, $\phi_i(0)=0$, and let $h_i$ be responses with $h_i(0)=0$. A subsequence satisfies: $\phi_i\to\phi$ and $h_i\circ\phi_i\to h\circ\phi$ locally uniformly on $\overline{\mathbb H}$, $h$ is a response to $(b,F)$, and $\mathbf m_i-\mathbf m_i(0)\to\mathbf m-\mathbf m(0)$ locally uniformly on $\mathbb R$.
The same holds if $u_i$ is not harmonic but $|\Delta u_i|\le\epsilon_i\to0$, $\nabla u_i$ is bounded, and $u_i\circ\phi_i\to\mathbf u$ locally uniformly, if $\mathbf v$ is replaced by $\int\operatorname{Im}(2\partial_z(u_i\circ\phi_i))dx$ on $\mathbb R$ and these functions converge.
*Proof.* $\phi_i$, $h_i\circ\phi_i$, $\mathbf u_i$, $\tilde{\mathbf v}_i$ are uniformly Lipschitz on $\overline{\mathbb H}$, so they converge along a subsequence. The $\phi_i$ have $3$-quasiconformal extensions, so the limit $\phi$ is injective on $\overline{\mathbb H}$. The limit $H$ of $h_i\circ\phi_i$ satisfies $L^{-1}|\phi(z_1)-\phi(z_2)|\le|H(z_1)-H(z_2)|\le L|\phi(z_1)-\phi(z_2)|$, so $h=H\circ\phi^{-1}$ is $L$-bi-Lipschitz; it is open by invariance of domain. On compact subsets of $h(\Omega)$ the functions $U_i=\mathbf u_i\circ(h_i\phi_i)^{-1}$ converge uniformly to $u\circ h^{-1}$, which is therefore harmonic, and the normalized conjugates converge to its conjugate. $\square$

**Structures.** $\mathcal S$ is the set of pairs $(b,g)$ of $2\pi$-periodic functions, holomorphic in $\mathbb H$, smooth on $\overline{\mathbb H}$, tending to $0$ as $y\to\infty$ (then they and their derivatives are $O(e^{-y})$), with $\sup2y|b'|<\frac12$. For $F_0\in\mathbb C^*=\mathbb C\setminus\{0\}$ a structure gives the data $(b,F_0e^g)$. For $R\in\mathbb N$ let $A_R(b,g;F_0)$ be the supremum of $\mathbf m(x+2\pi R)-\mathbf m(x)$ over all responses to $(b,F_0e^g)$ and all $x\in\mathbb R$. Then $0\le A_R<\infty$ and $A_{R+R'}\le A_R+A_{R'}$, so
$$\mathfrak s(b,g;F_0):=\lim_{R\to\infty}\tfrac{A_R}{2\pi R}=\inf_R\tfrac{A_R}{2\pi R},\qquad\mathcal N(F_0):=\inf_{(b,g)\in\mathcal S}\mathfrak s(b,g;F_0).$$
$0\le\mathcal N(F_0)\le(L^2+1)|F_0|$ (structure $(0,0)$), and $\mathcal N(tF_0)=t\mathcal N(F_0)$ for $t>0$. By Lemma 2 (and periodicity in $x$) $A_R(b,g;F_0)$ is upper semicontinuous in $F_0$, more generally under locally uniform convergence of bounded data. So $\mathcal N$ is upper semicontinuous.

**Theorem 3.** $\mathcal N\equiv0$ on $\mathbb C^*$.

## 6. Composition of structures

**Lemma 3.** Let $(b_1,g_1)\in\mathcal S$, $F_0\in\mathbb C^*$, $F_1=F_0e^{g_1}$, $\varepsilon>0$. There are a bounded $2\pi$-periodic function $\mathfrak M\ge0$ with $\int_0^{2\pi}|\mathfrak M-\mathcal N\circ F_1|dx\le\varepsilon$ and $(b^N,g^N)\in\mathcal S$, $N\ge N_0$, such that $b^N\to b_1$, $g^N\to g_1$ locally uniformly in $\mathbb H$ and boundedly, and every limit (Lemma 2) of responses to $(b^N,F_0e^{g^N})$ belongs to
$$\mathcal L:=\{h\text{ response to }(b_1,F_1):\ \mathbf m'\le\mathfrak M\ \text{a.e. on }\mathbb R\}.$$
Moreover, for all $R\in\mathbb N$: $\ \sup_{h\in\mathcal L,\,x\in\mathbb R}[\mathbf m(x+2\pi R)-\mathbf m(x)]\ge2\pi R\,\mathcal N(F_0)$. Consequently
$$\mathcal N(F_0)\le\frac1{2\pi}\int_0^{2\pi}\mathcal N(F_1(x))\,dx .\tag{4}$$

*Proof.* Let $\varepsilon'>0$. For every $x_0$ there are $(b,g)\in\mathcal S$ and $R$ with $A_R(b,g;F_1(x_0))<2\pi R(\mathcal N(F_1(x_0))+\varepsilon')$; by upper semicontinuity this holds with $F_1(x)$ in place of $F_1(x_0)$ on the left for $x$ near $x_0$. By Vitali's covering theorem (at Lebesgue points of $\mathcal N\circ F_1$) there are finitely many disjoint closed arcs $J_1,\dots,J_n$ of $\mathbb R/2\pi$ with $|(\mathbb R/2\pi)\setminus\bigcup J_k|\le\varepsilon'$, points $x_k\in J_k$, structures $(b_{(k)},g_{(k)})$ and numbers $R_k$ with
$$A_{R_k}(b_{(k)},g_{(k)};F_1(x))\le2\pi R_k(\mathcal N(F_1(x_k))+\varepsilon')\ \ (x\in J_k),\qquad\int_{J_k}|\mathcal N(F_1(x))-\mathcal N(F_1(x_k))|dx\le\varepsilon'|J_k|.$$
Let $J_k^-\subset\operatorname{int}J_k$ be closed arcs with $|J_k\setminus J_k^-|\le\varepsilon'/n$. Let $T_k$ be $2\pi$-periodic, holomorphic in $\mathbb H$, smooth on $\overline{\mathbb H}$, $\operatorname{Re}T_k=P[\xi_k]$, where $\xi_k$ is smooth, $0\le\xi_k\le1$, $\xi_k=0$ on $J_k^-$, $\xi_k=1$ outside $J_k$. Put $\tau_k=(\log N)T_k$ and
$$b^N(z)=b_1(z)+\sum_kb_{(k)}(Nz+i\tau_k(z)),\qquad g^N(z)=g_1(z)+\sum_kg_{(k)}(Nz+i\tau_k(z)),\qquad N\in\mathbb N.$$
The arguments lie in $\overline{\mathbb H}$, with imaginary part $Ny+\log N\operatorname{Re}T_k(z)$; the functions are $2\pi$-periodic and tend to $0$ as $y\to\infty$.
*$(b^N,g^N)\in\mathcal S$ for large $N$.* The derivative of the $k$-th term of $b^N$ is $b_{(k)}'(w)(N+i\tau_k')$, $w=Nz+i\tau_k$, so $2y|\cdot|\le(1+\frac{C\log N}N)\min\bigl(2\operatorname{Im}w|b_{(k)}'(w)|,\ C'Ny\,e^{-\operatorname{Im}w}\bigr)$. If $Ny\ge K$, all these terms together are $\le nC'Ke^{-K}(1+o(1))$ and $2y|b_1'|$ is bounded by a number $<\frac12$; so the sum is $<\frac12$ for $K$ large. If $Ny\le K$, then $2y|b_1'|=O(K/N)$ and, since the $J_k$ are disjoint, $\operatorname{Re}T_k(z)\ge\frac12$ for all $k$ with at most one exception; the terms with $\operatorname{Re}T_k\ge\frac12$ are $O(KN^{-1/2})$ and the exceptional one is at most $\sup2y|b_{(k)}'|+o(1)<\frac12$.
*Convergence* $b^N\to b_1$, $g^N\to g_1$ is clear, all functions are bounded uniformly in $N$.
*Blow-up.* Let $x_N\in J_k^-+2\pi\mathbb Z$, $z=x_N+\hat z/N$. On $J_k^-$, $i\tau_k$ is real. So, along a subsequence, $b^N(x_N+\frac{\hat z}N)\to b_1(x_*)+b_{(k)}(\hat z+s_*)$, $F_0e^{g^N}(x_N+\frac{\hat z}N)\to F_1(x_*)e^{g_{(k)}(\hat z+s_*)}$ with $x_*\in J_k^-$, $s_*\in\mathbb R$. The rescaled responses $N(h_N(\cdot)-\cdot)$ converge by Lemma 2 to a response to this limit; the constant $b_1(x_*)$ is removed by a similarity in the source and in the image, which does not change $\mathbf m$. Hence, by contradiction: for large $N$ and every interval $[x,x+2\pi R_k/N]\subset J_k^-+2\pi\mathbb Z$, every response to $(b^N,F_0e^{g^N})$ satisfies $\mathbf m(x+\frac{2\pi R_k}N)-\mathbf m(x)\le\frac{2\pi R_k}N(\mathcal N(F_1(x_k))+2\varepsilon')$. Covering intervals by such windows and passing to a limit $h$ gives $\mathbf m'\le\mathcal N(F_1(x_k))+2\varepsilon'$ a.e. on $J_k^-+2\pi\mathbb Z$. Let $\mathfrak M$ be this number on $J_k^-+2\pi\mathbb Z$, and $(L^2+1)|F_1|$ elsewhere. For $\varepsilon'$ small, $\mathfrak M$ has the required properties.
*The last claims.* $A_R(b^N,g^N;F_0)\ge2\pi R\,\mathfrak s(b^N,g^N;F_0)\ge2\pi R\,\mathcal N(F_0)$; take responses with $\mathbf m(x+2\pi R)-\mathbf m(x)\ge2\pi R\mathcal N(F_0)-\frac1N$, $x\in[0,2\pi]$ (translate by multiples of $2\pi$), and pass to the limit. With $R=1$ this gives $2\pi\mathcal N(F_0)\le\int_0^{2\pi}\mathfrak M\,dx$, and (4) follows as $\varepsilon\to0$. $\square$

**Corollary.** $\mathcal N$ is subharmonic in $\mathbb C^*$: take $b_1=0$, $g_1=\log(1+\kappa e^{iz}/F_0)$, $|\kappa|<|F_0|$, in (4). So $\mathcal N(re^{i\vartheta})=r\,\nu(\vartheta)$ with $\nu''+\nu\ge0$ in the sense of distributions. Hence $\nu+C\vartheta^2$ is locally convex; $\nu$ is locally Lipschitz and for a.e. $\vartheta_0$ twice differentiable. At $F_0=e^{i\vartheta_0}$ for such $\vartheta_0$ there are $\ell\in\mathbb C$ and $K<\infty$ with
$$\mathcal N(F)\le\mathcal N(F_0)+\operatorname{Re}(\bar\ell(F-F_0))+K|F-F_0|^2\quad(|F-F_0|\le\tfrac12),\qquad\operatorname{Re}(\bar\ell F_0)=\mathcal N(F_0)\ \text{(Euler)}.\tag{5}$$

## 7. Large scales

For a response $h$ to $(b_1,F_1)$ let $\phi_1:\mathbb H\to\Omega'$ be conformal, $\phi_1(\infty)=\infty$, and
$$\mathbf h=\phi_1^{-1}\circ h\circ\phi|_{\mathbb R},\quad p=\mathbf h',\quad\mathbf W=(U+iV)\circ\phi_1,\quad\mathfrak F=\mathbf W'.$$
$\partial\Omega=\phi(\mathbb R)$ is a quasicircle through $\infty$ with an absolute constant, $\partial\Omega'=h(\partial\Omega)$ is one with constant $C$ (three-point condition), so $\phi_1$ extends $C$-quasiconformally and $\mathbf h$ is quasisymmetric with constants $C$ (depending on $L$ only).

**Lemma 4.** Let $\operatorname{Re}F_0\ne0$, let $(b_1,g_1),F_1,\mathcal L$ be as in Lemma 3, and $\mathfrak s'=\inf_R\frac1{2\pi R}\sup_{h\in\mathcal L,x}[\mathbf m(x+2\pi R)-\mathbf m(x)]\ \ (\ge\mathcal N(F_0))$. There are $h_j\in\mathcal L$ and $R_j\in2\pi\mathbb N$, $R_j\to\infty$, such that with a suitable normalization of $\phi_{1}=\phi_{1,j}$:
(a) $\mathbf h_j(0)=0$, $\mathbf h_j(R_j)=R_j$, $R_j^{-1}\mathbf h_j(R_jx)\to x$ locally uniformly on $\mathbb R$; (b) $R_j^{-1}(\mathbf m_j(R_jx)-\mathbf m_j(0))\to\mathfrak s'x$ locally uniformly; (c) $\mathfrak F_j(R_jz)\to F_0+i\mathfrak s'$ locally uniformly in $\mathbb H$; (d) $\bigl|\log|\phi_{1,j}'(\frac{R_j}2+iR_j)|\bigr|\le C$.

*Proof.* Let $a_R$ be the supremum in the definition of $\mathfrak s'$; $\mathcal L$ is closed under limits and under translations by $2\pi$, $a_R$ is subadditive, $a_R=2\pi R(\mathfrak s'+\epsilon_R)$, $0\le\epsilon_R\to0$. Choose $R_j\in2\pi\mathbb N$ with $\epsilon_R\le j^{-2}$ for $2\pi R\ge j^{-2}R_j$, and $h_j\in\mathcal L$ whose increment of $\mathbf m$ over some interval of length $2jR_j$ is at least $2jR_j\mathfrak s'-1$; after a translation the centre of this interval is in $[0,2\pi]$. All increments over intervals of length $\ge j^{-2}R_j$ are at most (length)$\cdot(\mathfrak s'+j^{-2})+C$; subtracting from the total we get (b). By Lemma 2 for the rescaled data $(b_1(R_j\cdot),F_1(R_j\cdot))\to(0,F_0)$ the maps $R_j^{-1}h_j\phi(R_j\cdot)$ converge (subsequence) to a response $\hat h$ to the data $(0,F_0)$ of the half plane, with $\hat{\mathbf m}(x)=\mathfrak s'x$. Normalize $\phi_{1,j}$ by $\mathbf h_j(0)=0$, $\mathbf h_j(R_j)=R_j$; by the uniform quasisymmetry $R_j^{-1}\phi_{1,j}(R_j\cdot)\to\hat\phi_1$ locally uniformly on $\overline{\mathbb H}$, $\hat\phi_1:\mathbb H\to\hat h(\mathbb H)$ conformal, $\hat{\mathbf h}(0)=0$, $\hat{\mathbf h}(1)=1$. On $\mathbb R$: $\hat{\mathbf W}(\hat{\mathbf h}(x))=\operatorname{Re}(F_0)x+i(\operatorname{Im}(F_0)x+\mathfrak s'x)=(F_0+i\mathfrak s')x$ up to a constant. So $\hat{\mathbf W}/(F_0+i\mathfrak s')$ is real and strictly increasing on $\mathbb R$; by reflection it is entire. Since $|\nabla U|\le L|F_0|$ and $|\hat\phi_1(z)|\le C(1+|z|)^2$, it is a polynomial of degree $\le2$, and injectivity on $\mathbb R$ gives degree $1$. Hence $\hat{\mathbf h}(x)=x$ and $\hat{\mathfrak F}=F_0+i\mathfrak s'$, which is (a), (c). (d) follows from $|\hat\phi_1(1)-\hat\phi_1(0)|=|\hat h(1)-\hat h(0)|\in[L^{-1},L]$, quasisymmetry and Koebe's theorem. $\square$

## 8. Proof of Theorem 3

Assume $\mathcal N\not\equiv0$. By continuity and the Corollary there is $F_0=e^{i\vartheta_0}$ with $\varrho:=|\operatorname{Re}F_0|>0$, $\mathfrak n_0:=\mathcal N(F_0)>0$ and (5). We assume $\operatorname{Re}F_0>0$ (otherwise replace $\mathbf W$ by $-\mathbf W$ in 8.2). Put
$$\mathbf F_0=F_0+i\mathfrak n_0,\quad\mathfrak r=\tfrac1{\mathbf F_0}=\mathfrak r_1+i\mathfrak r_2,\quad\mathfrak c_2=-i\bar\ell\,\bar{\mathfrak r},\quad\mathfrak c_3=\mathfrak r+i\mathfrak r_1\bar\ell,\quad\hat{\mathfrak c}=\mathfrak c_2/|\mathfrak c_2| .$$
$\ell\ne0$ because $\operatorname{Re}(\bar\ell F_0)=\mathfrak n_0>0$; so $\mathfrak c_2\ne0$. **From now on $C$ depends on $L,F_0,\ell,K$ only**; it does not depend on $\kappa,a,M,n,(N_k),j$ below.

**8.1 The structure.** Let $a\in(0,\frac12]$, $n=\lceil40a^{-2}\rceil$, $S_k$ as in Section 2 with frequencies $N_1<\dots<N_n$ to be chosen, $\mathcal G(z)=S_n(e^{iz})-e^{-1}$. Then $|\mathcal G|\le2$; by (2), $2y|\mathcal G'(z)|\le2ye^{-y}\frac{2a}{1-e^{-2y}}=\frac{2ay}{\sinh y}\le2a$; over a period $\fint\mathcal G=\fint\mathcal G^2=0$, and by Lemma 1(iii), $e^{-2t}\ge1-2\sqrt t$: $\mathfrak g:=\fint|\mathcal G|^2=\fint e^{-2\mu_n}-e^{-2}\ge1-3e^{-2}\ge\frac12$. So $\fint\operatorname{Re}(c\mathcal G)\operatorname{Re}(c'\mathcal G)=\frac12\operatorname{Re}(c\bar c')\mathfrak g$. Let $\Lambda=\frac1{8a}$, $0<\kappa\le\kappa_0(F_0)$,
$$b_1=-\Lambda\hat{\mathfrak c}\,\mathcal G,\qquad g_1=\log(1+\kappa\mathcal G/F_0),\qquad F_1=F_0+\kappa\mathcal G .$$
$(b_1,g_1)\in\mathcal S$, as $2y|b_1'|\le\frac14$. Apply Lemma 3 with $\varepsilon=\kappa^2$ and Lemma 4. Let $h=h_j$, $\mathfrak n=\mathbf m'$, and $\langle f\rangle=R_j^{-1}\int_0^{R_j}f\,dx$. $o(1)$ is meant for $j\to\infty$, the other parameters being fixed. Note $\langle fp\rangle=R_j^{-1}\int_0^{R_j}f\circ\mathbf h^{-1}dx'$, in particular $\langle p\rangle=1$. $\partial\Omega_1$ is smooth and periodic, so $\partial\Omega'$ is a chord-arc curve; hence $\mathbf h$ is locally absolutely continuous, $\log\phi_1'\in BMO$ and boundary derivatives exist a.e. (qualitative facts; only the constants below matter).

**8.2 Relations on $\mathbb R$.** Differentiating $\mathbf W\circ\mathbf h=\mathbf u+i\tilde{\mathbf v}$ and $h\circ\phi=\phi_1\circ\mathbf h$: a.e.
$$p\,\mathfrak F\circ\mathbf h=\mathbf F:=F_1+i\mathfrak n,\qquad\log|\phi_1'\circ\mathbf h|+\log p=\operatorname{Re}b_1+\mathfrak l,\quad|\mathfrak l|\le\log L.\tag{6}$$
Here $\operatorname{Re}\mathbf F=\operatorname{Re}F_1\in[\frac\varrho2,2]$ and $|\mathfrak n|\le C$.
*Claim: $|\arg\mathfrak F|\le\omega_0<\frac\pi2$ in $\mathbb H$, $\omega_0=\omega_0(L,\varrho)$.* The map $\mathbf w=\int F_1$ is a homeomorphism of $\overline{\mathbb H}$ onto the closed region above a Lipschitz graph ($\operatorname{Re}F_1>0$; $\operatorname{Re}\mathbf w$ is increasing on $\mathbb R$). In the coordinates $(\mathbf u,\mathbf v)$ the map $\tilde w=(U+iV)\circ h$ has the form $(\mathbf u,\mathbf v)\mapsto(\mathbf u,\tilde{\mathbf v})$. $U$ has no critical points, since its level sets are locally single arcs ($h$ is a homeomorphism and $\nabla u\ne0$); so $\tilde w$ is a local homeomorphism, $\tilde{\mathbf v}$ is strictly increasing on every fibre $\{\mathbf u=c\}$, and it is unbounded there since $|\nabla U|$ is bounded below. So $D=\mathbf W(\mathbb H)$ is the region above the graph with boundary $(\mathbf u(x),\tilde{\mathbf v}(x))$, whose slope is $|\operatorname{Im}\mathbf F/\operatorname{Re}\mathbf F|\le\tan\omega_0$, and $\mathbf W$ is injective. For $\omega\in[\omega_0,\pi-\omega_0]$ and $s>0$, $D+se^{i\omega}\subset D$, and $T_s=\mathbf W^{-1}(\mathbf W+se^{i\omega})$ is a holomorphic self-map of $\mathbb H$ whose iterates tend to $\infty$. By the Denjoy-Wolff theorem $\operatorname{Im}T_s(z)\ge\operatorname{Im}z$; as $s\to0$, $\operatorname{Im}(e^{i\omega}/\mathfrak F)\ge0$. Taking $\omega=\omega_0$ and $\pi-\omega_0$ proves the claim.
*Consequence ($A_q$ with $q<2$).* Choose $s=s(\omega_0)>1$ with $s\omega_0<\frac\pi2$ and $q=1+\frac1s<2$. $\operatorname{Re}\mathfrak F^{\pm s}$ and $\operatorname{Re}\mathfrak F$ are positive harmonic functions, so they dominate the Poisson integrals of their boundary values, and $|\mathfrak F|^{\pm s}\le C\operatorname{Re}\mathfrak F^{\pm s}$. With $z_j=\frac{R_j}2+iR_j$ and $|\mathfrak F(z_j)|\to|F_0+i\mathfrak s'|\in[\varrho,C]$ this gives $R_j^{-1}\int_0^{R_j}|\mathfrak F|^{-s}dx'\le C$. By Hölder and $|\mathfrak F|dx'=|\mathbf F|dx\le C\,dx$, for measurable $f\ge0$ and $j$ large
$$\langle fp\rangle=\tfrac1{R_j}\int_0^{R_j}f\circ\mathbf h^{-1}dx'\le\Bigl(\tfrac1{R_j}\int_0^{R_j}(f\circ\mathbf h^{-1})^q|\mathfrak F|dx'\Bigr)^{1/q}\Bigl(\tfrac1{R_j}\int_0^{R_j}|\mathfrak F|^{-s}dx'\Bigr)^{1-1/q}\le C\langle f^q\rangle^{1/q}.\tag{7}$$

**8.3 Mean values.** (i) $\langle\mathfrak n\rangle\to\mathfrak s'$. (ii) $\langle p\log(\mathbf F/p)\rangle\to\log(F_0+i\mathfrak s')$, also with $[0,R_j]$ replaced by $[\alpha R_j,\beta R_j]$. (iii) $\langle p\operatorname{Re}b_1\rangle\ge-C_L$ for large $j$, with $C_L$ depending on $L$ only.
*Proof.* (i) is Lemma 4(b). (ii) The left side is the mean of $\log\mathfrak F_j$ over $\mathbf h_j([\alpha R_j,\beta R_j])$, an interval with end points $R_j(\alpha+o(1)),R_j(\beta+o(1))$. $\log\mathfrak F_j(R_j\cdot)$ has imaginary part bounded by $\frac\pi2$, so its gradient is $\le C/y$, and it converges locally uniformly in $\mathbb H$ to $\log(F_0+i\mathfrak s')$. By Cauchy's theorem on a rectangle of height $\delta$ its mean over an interval of $\mathbb R$ differs from the mean at height $\delta$ by at most $C\delta\log\frac1\delta$. Let $j\to\infty$, then $\delta\to0$. (iii) $\phi_1$ is univalent, so $2y|\phi_1''/\phi_1'|\le6$; by Cauchy's theorem on the square over $[0,R_j]$ and Lemma 4(d), $\bigl|R_j^{-1}\int_0^{R_j}\log|\phi_1'|dx'\bigr|\le C_L$. By (6) $\langle p\operatorname{Re}b_1\rangle=\langle p\log p\rangle-\langle p\,\mathfrak l\rangle+R_j^{-1}\int_0^{R_j}\log|\phi_1'|dx'$, and $\langle p\log p\rangle\ge0$ by Jensen's inequality. $\square$

**8.4 First consequences of extremality.** Let $\mathfrak e=\mathfrak n-\mathfrak n_0-\kappa\operatorname{Re}(\bar\ell\mathcal G)$. Since $\mathfrak n\le\mathfrak M$ and by (5), $\mathfrak e_+\le4K\kappa^2+|\mathfrak M-\mathcal N\circ F_1|$, so $\langle\mathfrak e_+\rangle\le C\kappa^2$; and $\langle\mathfrak e\rangle=\mathfrak s'-\mathfrak n_0+o(1)\ge-o(1)$. Hence
$$\langle|\mathfrak e|\rangle\le C\kappa^2+o(1),\quad0\le\mathfrak s'-\mathfrak n_0\le C\kappa^2,\quad|\mathfrak e|\le C,\quad\langle p|\mathfrak e|\rangle\le C\kappa^{2/q}+o(1)=:C\kappa^{1+2\delta}+o(1),\ \delta>0,\tag{8}$$
the last by (7). By (6) $\mathbf F=\mathbf F_0(1+\kappa\mathcal Y)+i\mathfrak e$ with $\mathcal Y=\mathfrak r(\mathcal G+i\operatorname{Re}(\bar\ell\mathcal G))$; one computes
$$\operatorname{Im}\mathcal Y=\operatorname{Im}(\mathfrak c_3\mathcal G),\qquad\operatorname{Re}\mathcal Y=\operatorname{Re}((\mathfrak c_2+\mathfrak c_3)\mathcal G),\qquad\log(\mathbf F/\mathbf F_0)=\kappa\mathcal Y+O(\kappa^2+|\mathfrak e|),\tag{9}$$
the last because $\mathbf F,\mathbf F_0$ stay in a compact part of the right half plane. *Entropy.* Let $E=\langle p\log p\rangle\ge0$. By 8.3(ii) and (8), $E=\langle p\log|\mathbf F/\mathbf F_0|\rangle+O(\kappa^2)+o(1)=\kappa\langle(p-1)\operatorname{Re}\mathcal Y\rangle+O(\kappa^{1+2\delta})+o(1)$ ($\delta\le\frac12$). By Pinsker's inequality $\langle|p-1|\rangle\le\sqrt{2E}$. So $E\le C\kappa\sqrt E+C\kappa^{1+2\delta}+o(1)$ and
$$E\le C\kappa^{1+2\delta}+o(1),\qquad\langle|p-1|\rangle\le C\kappa^{\frac12+\delta}+o(1);\tag{10}$$
the same holds on $[\alpha R_j,\beta R_j]$ for fixed $\alpha<\beta$.

**8.5 The conjugate function on the second line.** Write $\mathfrak c_3\mathcal G=\mathcal K_1+i\mathcal K_2$, $\hat{\mathcal K}=\operatorname{Re}(\hat{\mathfrak c}\mathcal G)$; these are $2\pi$-periodic, bounded by $C$, with mean $0$ over a period. For a bounded function $f$ on $\mathbb R$ let
$$\mathcal Qf(x')=-\frac1\pi\,\mathrm{p.v.}\!\int_0^{R_j}\frac{f(t)}{x'-t}\,dt,\qquad B(f,g)=\frac1{R_j}\int_0^{R_j}\mathcal Q(f\circ\mathbf h^{-1})\;g\circ\mathbf h^{-1}\,dx'.$$
($-$Hilbert transform: it maps the imaginary part of a holomorphic function in $\mathbb H$ to the real part, e.g. $\sin\mapsto\cos$.) $B$ is antisymmetric and $|B(f,g)|\le\langle pf^2\rangle^{1/2}\langle pg^2\rangle^{1/2}$.
Let $X=\operatorname{Re}\log(\mathfrak F/\mathbf F_0)$ on $\mathbb R$, so that $\log p=\log|\mathbf F/\mathbf F_0|-X\circ\mathbf h$. Then
$$\langle p\,(X\circ\mathbf h)\,\hat{\mathcal K}\rangle=\kappa B(\mathcal K_2,\hat{\mathcal K})+O(\kappa^{1+\delta'})+o(1)\qquad\text{for some }\delta'=\delta'(\delta)>0.\tag{11}$$
*Proof.* By (9) $\arg(\mathbf F/\mathbf F_0)=\kappa\mathcal K_2+\vartheta_2$ with $|\vartheta_2|\le C$ and $\langle p|\vartheta_2|\rangle\le C\kappa^{1+2\delta}+o(1)$. Put $\gamma_2=\mathcal K_2\circ\mathbf h^{-1}$, $\gamma_3=\vartheta_2\circ\mathbf h^{-1}$, so $\operatorname{Im}\log(\mathfrak F/\mathbf F_0)=\kappa\gamma_2+\gamma_3$ on $\mathbb R$, and define $Z=X-\kappa\mathcal Q\gamma_2-\mathcal Q\gamma_3$ on $(0,R_j)$.
($\gamma_3$) For $1<q'<1+2\delta$ the $L^{q'}$-bound of the Hilbert transform gives $\frac1{R_j}\int_0^{R_j}|\mathcal Q\gamma_3|dx'\le C(\frac1{R_j}\int_0^{R_j}|\gamma_3|^{q'}dx')^{1/q'}\le C\langle p|\vartheta_2|\rangle^{1/q'}=O(\kappa^{1+\delta'})+o(1)$.
($Z$) $Z$ is the real part of a holomorphic function near $(0,R_j)$ in $\mathbb H$ with imaginary part $0$ on $(0,R_j)$ and $\operatorname{Im}\log(\mathfrak F/\mathbf F_0)$ on $\mathbb R\setminus[0,R_j]$. After rescaling by $R_j$ these boundary values converge weak-$*$ to the constant $\vartheta_\infty=\arg((F_0+i\mathfrak s')/\mathbf F_0)=O(\kappa^2)$ (Lemma 4(c)). So, with $c_j=Z(R_j/2)$, $Z(R_jx')-c_j$ converges locally uniformly on $(0,1)$ to $\pm\frac{\vartheta_\infty}\pi\log\frac{x'}{1-x'}$. Since $\log\mathfrak F(R_j\cdot)$ is bounded in $BMO$ with bounded means and $\mathcal Q$ is bounded in $L^4$, $\int_{(0,\epsilon)\cup(1-\epsilon,1)}|Z(R_jx')|^2dx'\to0$ as $\epsilon\to0$ uniformly in $j$, and $c_j$ is bounded. Therefore $\frac1{R_j}\int_0^{R_j}|Z-c_j|dx'\le C\kappa^2+o(1)$.
($c_j$) By 8.3(ii), $\frac1{R_j}\int_0^{R_j}X\,dx'=O(\kappa^2)+o(1)$. Next $\int_0^{R_j}\mathcal Q\gamma_2\,dx'=-\int_0^{R_j}\gamma_2\,\mathcal Q1\,dx'$, where $\mathcal Q1(R_jx')=-\frac1\pi\log\frac{x'}{1-x'}$ is a fixed function in $L^1(0,1)$, and the mean of $\gamma_2$ over $\mathbf h([\alpha R_j,\beta R_j])$ is the mean of $p\mathcal K_2$ over $[\alpha R_j,\beta R_j]$ up to $o(1)$, that is, that of $(p-1)\mathcal K_2$, which is $O(\kappa^{\frac12+\delta})+o(1)$ by (10). So $\frac1{R_j}\int_0^{R_j}\mathcal Q\gamma_2dx'=O(\kappa^{\frac12+\delta})+o(1)$ and $|c_j|\le C\kappa^{1+\delta'}+o(1)$.
Collecting the terms and using $|\hat{\mathcal K}|\le2$ gives (11). $\square$

**Lemma 5.** Let $M\ge1$. The frequencies $N_1,\dots,N_n$ can be chosen (depending on $a,M$ and $C$, but not on $h$ and $j$) such that
$$|B(\mathcal K_2,\hat{\mathcal K})-\langle\mathcal K_1\hat{\mathcal K}\rangle|\le C(M\sqrt E+M^{-1/2})+o(1),\qquad E=\langle p\log p\rangle .$$

*Proof.* *Scales.* Let $m=\lceil M/a\rceil$; let $m\mid N_1$ and $m^2N_k\mid N_{k+1}$. $\eta$ denotes quantities which are as small as we like, uniformly in $h,j$, if $N_k$ is chosen large after $N_1,\dots,N_{k-1}$, for each $k\le n$; we take $n\eta\le M^{-1}$. Let $\mathcal P_k$ be the partition of $[0,R_j]$ into intervals of length $\ell_k=2\pi m/N_k$ and $\mathcal P_k^\flat$ the one into intervals of length $2\pi/(mN_k)$; $\mathcal P_1,\mathcal P_1^\flat,\mathcal P_2,\mathcal P_2^\flat,\dots$ are successive refinements. For $I\in\mathcal P_k$ write $p(I)=\int_Ip=|\mathbf h(I)|$, $I'=\mathbf h(I)$, and let $e_k(I)=\sum_{I^\flat\subset I}\frac{p(I^\flat)}{p(I)}\log\bigl(\frac{p(I^\flat)}{p(I)}m^2\bigr)\ge0$. By the chain rule for the relative entropy
$$\sum_{k=1}^n\bar e_k\le E,\quad\bar e_k=\sum_{I\in\mathcal P_k}\tfrac{p(I)}{R_j}e_k(I);\qquad\sum_{I^\flat\subset I}\Bigl|\tfrac{p(I^\flat)}{p(I)}-m^{-2}\Bigr|\le\sqrt{2e_k(I)}\ \ (\text{Pinsker}).\tag{12}$$
Let $A_I:I\to I'$ be the increasing affine bijection. By (12) and monotonicity $|\mathbf h-A_I|\le2(\sqrt{2e_k(I)}+m^{-2})p(I)$ on $I$, hence
$$N_k|\mathbf h^{-1}-A_I^{-1}|\le\omega_k(I):=C(m\sqrt{e_k(I)}+m^{-1})\quad\text{on }I'.\tag{13}$$
*Layers.* $\mathcal G=\sum_{k=1}^nD_k$, $D_k(z)=S_k(e^{iz})-S_{k-1}(e^{iz})$. By Section 2, $\mathcal H_k(z)=\mathcal H_{k-1}(z)+az^{N_k}\tilde\mu_{k-1}(z)$, so on $\mathbb R$
$$D_k(x)=\Phi_k(x,N_kx),\qquad\Phi_k(x,\xi)=S_{k-1}(e^{ix})\bigl(\exp(-a\mu_{k-1}(x)e^{i\xi})-1\bigr).$$
For fixed $x$, $\Phi_k(x,\cdot)$ is the boundary function of a bounded holomorphic function in $\{\operatorname{Im}\xi>0\}$ that vanishes at $i\infty$; $|\partial_\xi^i\Phi_k|\le Ca$, $i\le2$ (as $\mu^ie^{-(1-a)\mu}\le C$); the dependence on $x$ is smooth with bounds depending on $N_1,\dots,N_{k-1}$ only. So $\Phi_k(x,\cdot)=\Phi_k(x_I,\cdot)+\eta$ for $x\in I\in\mathcal P_k$. All partial sums $\sum_{i\le k}D_i=S_k-e^{-1}$ are bounded by $2$. Let $f_1^k+if_2^k=\mathfrak c_3D_k$, $\hat f^k=\operatorname{Re}(\hat{\mathfrak c}D_k)$, and let $G_2^{k-1},\hat G^{k-1}$ be the partial sums of $f_2^i$, $\hat f^i$ over $i\le k-1$. By bilinearity and antisymmetry
$$B(\mathcal K_2,\hat{\mathcal K})=\sum_{k=1}^n\bigl[B(f_2^k,\hat f^k)-B(\hat G^{k-1},f_2^k)+B(G_2^{k-1},\hat f^k)\bigr].\tag{14}$$
*Off-diagonal terms.* Let $f\in\{f_2^k,\hat f^k\}$, $G\in\{G_2^{k-1},\hat G^{k-1}\}$, $c=\mathcal Q(G\circ\mathbf h^{-1})$. For $I\in\mathcal P_k$: $f$ varies by $\le Ca/m$ on each $I^\flat$ and has mean $\eta$ on $I$, so by (12)
$$\Bigl|\int_{I'}f\circ\mathbf h^{-1}dx'\Bigr|=\Bigl|\int_Ifp\,dx\Bigr|\le\bigl(Ca\sqrt{e_k(I)}+Ca/m+\eta\bigr)p(I).$$
$G$ is Lipschitz with a constant depending on $N_1,\dots,N_{k-1}$, $|G|\le C$, and $\mathbf h$ is quasisymmetric; so if $J$ is an interval of length $1$ with the same centre as $I$, $J\subset[0,R_j]$, then $|G\circ\mathbf h^{-1}(x')-G\circ\mathbf h^{-1}(t')|\le C_{k-1}(|x'-t'|/|\mathbf h(J)|)^\alpha$ on $\mathbf h(J)$, and the usual estimate of singular integrals gives $\operatorname{osc}_{I'}c\le C_{k-1}'\ell_k^{\alpha'}=\eta$. The intervals $I$ at distance $<1$ from $0$ or $R_j$ carry a part $o(1)$ of the length $R_j$ of $[0,R_j]$ in $x'$ and contribute $o(1)$. Since $\frac1{R_j}\int_0^{R_j}c^2dx'\le C$, the Cauchy-Schwarz inequality gives
$$|B(G,f)|\le\eta+C\bigl(a\sqrt{\bar e_k}+a/m\bigr)+o(1).$$
Summed over $k$: $\le n\eta+Ca\sqrt n\sqrt E+Cna/m+o(1)\le C(\sqrt E+M^{-1})+o(1)$, because $na^2\le50$ and $m\ge M/a$.
*Diagonal terms.* For $I\in\mathcal P_k$ let $\gamma_I=\Phi_k(x_I,N_kA_I^{-1}(\cdot))$ on $I'$, with $x_I$ the left end point. By (13), $|D_k\circ\mathbf h^{-1}-\gamma_I|\le Ca\,\omega_k(I)+\eta$ on $I'$. So replacing $D_k\circ\mathbf h^{-1}$ by $\sum_I\gamma_I1_{I'}$ in $B(f_2^k,\hat f^k)$ costs at most $Ca^2(m\sqrt{\bar e_k}+m^{-1})+\eta$, in the sum over $k$ at most $Ca^2m\sqrt n\sqrt E+Cna^2/m+n\eta\le C(M\sqrt E+M^{-1})$.
On $I'$ the function $\gamma_I$ has exactly $m$ periods, of length $\lambda_I=|I'|/m$, and mean $0$ over each; let $\gamma_I^{per}$ be its periodic extension to $\mathbb R$. $-$(Hilbert transform on $\mathbb R$) maps $\operatorname{Im}(\mathfrak c_3\gamma_J^{per})$ to $\operatorname{Re}(\mathfrak c_3\gamma_J^{per})$. The Hilbert transform at $x'$ of a function of size $a$ with mean $0$ over periods of length $\lambda$, restricted to a half line or an interval consisting of whole periods at distance $d$ from $x'$, is $O(a\min(1+\log^+\frac\lambda d,\frac\lambda d))$, and for $\operatorname{Im}(\mathfrak c_3\gamma_I)1_{I'}$ it is also $O\bigl(a\lambda_I|I'|\operatorname{dist}(x',I')^{-2}\bigr)$. For $x'\in J'$, neighbouring intervals have comparable lengths and $\sum_{I\text{ not adjacent to }J}|I'|^2\operatorname{dist}(x',I')^{-2}\le C$ by quasisymmetry. Hence
$$\mathcal Q\Bigl(\sum_I\operatorname{Im}(\mathfrak c_3\gamma_I)1_{I'}\Bigr)=\operatorname{Re}(\mathfrak c_3\gamma_J)+r_J\ \text{ on }J',\qquad\frac1{|J'|}\int_{J'}r_J^2dx'\le C\frac{a^2}m .$$
So the diagonal term is $\sum_J\frac{|J'|}{R_j}\operatorname{mean}_{J'}[\operatorname{Re}(\mathfrak c_3\gamma_J)\operatorname{Re}(\hat{\mathfrak c}\gamma_J)]$ up to $Ca^2m^{-1/2}$. The mean equals $E_k(x)+\eta$, $x\in J$, where $E_k(x)=\frac1{2\pi}\int_0^{2\pi}\operatorname{Re}(\mathfrak c_3\Phi_k)\operatorname{Re}(\hat{\mathfrak c}\Phi_k)(x,\xi)d\xi$, $|E_k|\le Ca^2$; since $|J'|=p(J)$ the sum is $\langle pE_k\rangle+\eta=\langle E_k\rangle+\langle(p-1)E_k\rangle+\eta$. Finally $\sum_k|\langle(p-1)E_k\rangle|\le Cna^2\langle|p-1|\rangle\le C\sqrt E$, $\sum_kCa^2m^{-1/2}\le CM^{-1/2}$, and $\sum_k\langle E_k\rangle=\sum_k\langle f_1^k\hat f^k\rangle+n\eta=\langle\mathcal K_1\hat{\mathcal K}\rangle+Cn\eta$, because $\langle f\,g\rangle=\eta$ if $f$ is a partial sum of index $\le k-1$ and $g$ a layer of index $k$. $\square$

**8.6 End of the proof of Theorem 3.** By $\log p=\log|\mathbf F/\mathbf F_0|-X\circ\mathbf h$, (8), (9), (10), (11) and Lemma 5,
$$\langle p\log p\;\hat{\mathcal K}\rangle=\kappa\langle\operatorname{Re}\mathcal Y\,\hat{\mathcal K}\rangle-\kappa\langle\mathcal K_1\hat{\mathcal K}\rangle+\kappa\,O(M\sqrt E+M^{-1/2})+O(\kappa^{1+\delta'})+o(1),$$
and $\operatorname{Re}\mathcal Y-\mathcal K_1=\operatorname{Re}(\mathfrak c_2\mathcal G)$, so the first two terms are $\kappa\langle\operatorname{Re}(\mathfrak c_2\mathcal G)\operatorname{Re}(\hat{\mathfrak c}\mathcal G)\rangle=\frac\kappa2|\mathfrak c_2|\mathfrak g\ge\frac\kappa4|\mathfrak c_2|$. Since $0\le p\log p-p+1$ has mean $E$ and $\langle\hat{\mathcal K}\rangle=0$, $|\langle p\hat{\mathcal K}\rangle-\langle p\log p\,\hat{\mathcal K}\rangle|\le2E\le C\kappa^{1+2\delta}+o(1)$. Therefore
$$\langle p\hat{\mathcal K}\rangle\ \ge\ \kappa\Bigl(\tfrac14|\mathfrak c_2|-CM^{-1/2}-CM\kappa^{\frac12+\delta}-C\kappa^{\delta'}\Bigr)-o(1).$$
Fix $M$, then $\kappa$, such that the bracket is $\ge\frac18|\mathfrak c_2|$; this choice does not depend on $a$. On the other hand $\operatorname{Re}b_1=-\Lambda\hat{\mathcal K}$ and 8.3(iii) give $\langle p\hat{\mathcal K}\rangle\le C_L/\Lambda=8aC_L$ for large $j$. Letting $j\to\infty$: $\frac\kappa8|\mathfrak c_2|\le8aC_L$ for every $a\in(0,\frac12]$, which is absurd. So $\mathcal N(e^{i\vartheta})=0$ for a.e. $\vartheta$, hence $\mathcal N\equiv0$. $\blacksquare$

## 9. Proof of Theorem 2

Let $\eta=2\log\varphi$. If $\Delta F+qF=0$ then $u=F/\varphi$ satisfies $\operatorname{div}(\varphi^2\nabla u)=0$, i.e. $\Delta u=-\nabla\eta\cdot\nabla u$. Fix $\zeta_0\in\frac12\mathbb D$ with $\nabla\eta(\zeta_0)\ne0$, $\mathbf e=\nabla\eta(\zeta_0)/|\nabla\eta(\zeta_0)|$.

**Step 1 (macroscopic solution).** For small $r$ with $D(\zeta_0,2r)\subset\frac12\mathbb D$ let $F_*$ solve $\Delta F_*+qF_*=0$ in $D(\zeta_0,3r)$ with boundary values $\varphi(\zeta_0)\,\mathbf e\cdot(\zeta-\zeta_0)$. Then $u_*=F_*/\varphi$ satisfies $\nabla u_*=\mathbf e+O(r)$ on $D(\zeta_0,2r)$. Fix $r$ such that $\frac34\le|\nabla u_*|\le\frac54$ there and $\varrho_0:=\int_{D(\zeta_0,r)}\nabla\eta\cdot\nabla u_*\,dA>0$. Let $F_a(x)=2\partial_z\bigl(u_*(\zeta_0+re^{iz})\bigr)|_{y=0}$, a smooth $2\pi$-periodic function without zeros. Constants $C_1,C_2$ below do not depend on $\varepsilon$ and $N$.

**Step 2 (domains).** Let $\varepsilon\in(0,1)$. By Theorem 3 and the covering argument of Lemma 3 there are disjoint closed arcs $J_1,\dots,J_n$ with $|(\mathbb R/2\pi)\setminus\bigcup J_k|\le\varepsilon$, $(b_{(k)},g_{(k)})\in\mathcal S$ and $R_k$ with $A_{R_k}(b_{(k)},g_{(k)};F_a(x))\le2\pi R_k\varepsilon$ for $x\in J_k$. By Lemma 2 there is $\varepsilon_1>0$ such that for all $x\in J_k$ and all data $(b_{(k)},\tilde F)$ with $|\tilde F-F_a(x)e^{g_{(k)}}|\le\varepsilon_1$ in $\mathbb H$ the increments of $\mathbf m$ over intervals of length $2\pi R_k$ are $\le4\pi R_k\varepsilon$ for every response. Choose $J_k^-\subset\operatorname{int}J_k$ with $\sum_k|J_k\setminus J_k^-|\,\sup|e^{g_{(k)}}|\le\varepsilon$, and $T_k,\tau_k$ as in Lemma 3,
$$b^N=\sum_kb_{(k)}(Nz+i\tau_k(z)),\quad g^N=\sum_kg_{(k)}(Nz+i\tau_k(z)),\quad\Phi^N(z)=\zeta_0+r\int_0^{e^{iz}}\exp(b^N)\,d\xi ,$$
where $b^N$ is regarded as a holomorphic function of $\xi=e^{iz}\in\mathbb D$ (it vanishes at $\xi=0$). As in Lemma 3, $2y|\partial_zb^N|<\frac12$ for large $N$, so $(1-|\xi|^2)|\xi\partial_\xi b^N|\le2y|\partial_zb^N|<\frac12$ and $\xi\mapsto\Phi^N$ is univalent in $\mathbb D$ and injective on $\overline{\mathbb D}$. Let $\Omega^N$ be the image. $b^N$ is bounded, uniformly in $N$, and $\Phi^N\to\zeta_0+re^{iz}$ uniformly on $\overline{\mathbb H}$; $\partial_z\Phi^N=ire^{iz}e^{b^N}$.

**Step 3 (solutions on $\Omega^N$).** $\bigcup J_k$ is a proper closed subset of the circle, so there is a polynomial $\mathcal A$ in $e^{iz}$ with $|\mathcal A(x)-\varphi(\zeta_0+re^{ix})F_a(x)|\le\varepsilon_2$ on $\bigcup J_k$ (Mergelyan); $\varepsilon_2$ is chosen below, before $N$. The function $\mathcal A(e^{g^N}-e^{b^N})$ is holomorphic, periodic and $O(e^{-Ny})$, so $H^N\circ\Phi^N=\operatorname{Re}\int_{i\infty}^z\mathcal A(e^{g^N}-e^{b^N})dz$ defines a harmonic function $H^N$ in $\Omega^N$ with $|H^N|\le C/N$ and $|\partial_z(H^N\circ\Phi^N)|\le C$ ($C$ independent of $N$). Let $w^N$ solve $\Delta w+qw=-qH^N1_{\Omega^N}$ in $D(\zeta_0,2r)$, $w=0$ on the boundary; $\|w^N\|_{C^1}\le C/N$ ($r$ small). Then
$$F^N=F_*+H^N+w^N\ \text{ satisfies }\ \Delta F^N+qF^N=0\ \text{in }\Omega^N;\qquad u^N:=F^N/\varphi .$$
Put $f^N=2\partial_z(u^N\circ\Phi^N)$. Since $H^N,w^N,\nabla w^N=O(1/N)$,
$f^N=2\partial_z(u_*\circ\Phi^N)+\varphi^{-1}\mathcal A(e^{g^N}-e^{b^N})+O(1/N)$. For $y\le K/N$, $K$ fixed, $2\partial_z(u_*\circ\Phi^N)=F_a(x)e^{b^N}+o(1)$, so
$$f^N=F_a(x)e^{g^N}+(\varphi^{-1}\mathcal A-F_a)(e^{g^N}-e^{b^N})+o(1)\qquad(N\to\infty).\tag{15}$$
On $J_k$ the second term is $\le C\varepsilon_2$ with $C$ depending on the structures; choose $\varepsilon_2$ such that it is $\le\varepsilon_1$. For $x\notin\bigcup J_k$, $g^N,b^N=O(1/N)$ on $\mathbb R$ and $f^N=F_a+o(1)$. $f^N$ is bounded and tends to $2\partial_z(u_*(\zeta_0+re^{iz}))$ locally uniformly in $\mathbb H$; $\nabla u^N$ is bounded and tends to $\nabla u_*$ locally uniformly in $D(\zeta_0,r)$.

**Step 4 (no bi-Lipschitz response).** Suppose that for arbitrarily large $N$ there is an $L$-bi-Lipschitz homeomorphism $h$ of $\overline{\Omega^N}$ (orientation preserving without loss of generality) such that $U=u^N\circ h^{-1}$ is harmonic in $h(\Omega^N)$. Let $V$ be a conjugate of $U$; it is single-valued. $\tilde v=V\circ h\circ\Phi^N$ is $2\pi$-periodic on $\mathbb R$. Let $\mathfrak n^N=\tilde v'-\operatorname{Im}f^N$ on $\mathbb R$. Since $\operatorname{Im}f^N\,dx=-\partial_y(u^N\circ\Phi^N)dx$ is the outward flux of $\nabla u^N$,
$$\int_0^{2\pi}\mathfrak n^Ndx=-\int_{\partial\Omega^N}\partial_\nu u^Nds=-\int_{\Omega^N}\Delta u^NdA=\int_{\Omega^N}\nabla\eta\cdot\nabla u^NdA\ \longrightarrow\ \varrho_0 .$$
On the other hand $|\mathfrak n^N|\le(L^2+1)|f^N|$ (Section 5). By (15) and the choice of the arcs, the part of the integral over the complement of $\bigcup J_k^-$ is at most $C_1\varepsilon+o(1)$. Let $[x,x+2\pi R_k/N]\subset J_k^-$. The rescaled data at $x_N\in J_k^-$, $z=x_N+\hat z/N$, converge along subsequences to $b_{(k)}(\hat z+s_*)$ and, by (15), to a holomorphic function whose distance from $F_a(x_*)e^{g_{(k)}(\hat z+s_*)}$ is $\le\varepsilon_1$ (the rescaled $u^N$ have Laplacian $O(1/N)$; the constant factor $ire^{ix_*}$ in $\partial_z\Phi^N$ is removed by similarities). By Lemma 2 and the choice of $\varepsilon_1$: for large $N$ $\int_x^{x+2\pi R_k/N}\mathfrak n^N\le\frac{2\pi R_k}N\cdot3\varepsilon$ for all these windows. Therefore $\varrho_0\le C_2\varepsilon+o(1)$. With $\varepsilon=\varrho_0/(4C_2)$ this is a contradiction for large $N$.
So there are a simply connected domain $G=\Omega^N$, $\overline G\subset\frac12\mathbb D$, and a solution $F^N$ in $G$ such that $(F^N/\varphi)\circ h^{-1}$ is not harmonic for any $L$-bi-Lipschitz homeomorphism $h$ of $\overline G$.

**Step 5 (global solution).** $G$ is simply connected and $\Delta+q$ has the unique continuation property, so by the Lax-Malgrange theorem there are real solutions $F_i$ of $\Delta F+qF=0$ in $\mathbb D$ with $F_i\to F^N$ locally uniformly in $G$. Suppose that for every $i$ there are $h_i$, $U_i$ as in Theorem 2, $h_i$ $L$-bi-Lipschitz on $\frac12\mathbb D$. Then $h_i-h_i(\zeta_0)$ converge, along a subsequence, uniformly on $\overline G$ to an $L$-bi-Lipschitz map $h$, and $(F_i/\varphi)\circ h_i^{-1}=U_i$ is harmonic; so $(F^N/\varphi)\circ h^{-1}$ is harmonic in $h(G)$, a contradiction. So one of the $F_i$ has the property stated in Theorem 2. $\blacksquare$

## 10. The function $\varphi$ may depend on $F$: what is proved

In Theorem 2 $\varphi$ is fixed before $F$. The same proof (disjoint discs) gives one $F$ for any finite set of functions $\varphi$. For $\varphi$ chosen after $F$ we have only the following statement, which excludes $C(\|q\|)=1+O(\|q\|)$.

**Theorem 4.** Let $C_0,M<\infty$. For all sufficiently small $\lambda\ne0$ there is a real solution $F$ of $\Delta F+\lambda F=0$ in $\mathbb C$ such that for every factorization $F=\varphi(U\circ h)$ in $\mathbb D$ with $\varphi>0$, $\Delta\varphi+\lambda\varphi=0$, $|\varphi-1|\le C_0|\lambda|$, $U$ harmonic, $h$ a homeomorphism, $h$ is not $(1+M|\lambda|)$-bi-Lipschitz on $\frac12\mathbb D$.

*Proof.* Suppose not. Then there are $\lambda_i\to0$ such that every $F$ (for $\lambda=\lambda_i$) has a factorization with $h$ $(1+M|\lambda_i|)$-bi-Lipschitz on $\frac12\mathbb D$. Let $H$ be a real harmonic polynomial, and $F_i=H+\lambda_iH_1+O(\lambda_i^2)$ solutions, $\Delta H_1=-H$ (term by term in polar coordinates). Write $\varphi_i=1+\lambda_i\varphi_{1,i}$; along a subsequence $\varphi_{1,i}\to\varphi_1$ in $C^\infty(\mathbb D)$, $\Delta\varphi_1=-1$, $|\varphi_1|\le C_0$. We have $|Dh_i^TDh_i-I|\le CM|\lambda_i|$. By the rigidity theorem of F. John (or Friesecke, James and Müller) there are rotations or reflections $Q_i$ and vectors $c_i$ with $h_i=Q_i(\mathrm{id}+\lambda_iV_i)+c_i$, $V_i$ bounded in $W^{1,2}(\frac25\mathbb D)$. Let $V$ be a weak limit; since $Dh_i^TDh_i-I=\lambda_i(DV_i+DV_i^T)+\lambda_i^2DV_i^TDV_i$, the symmetric part of $DV$ is bounded by $CM$, i.e. $|V_{\bar z}|+|\operatorname{Re}V_z|\le CM$. The harmonic functions $\tilde U_i=U_i(Q_i\cdot+c_i)$ satisfy $\tilde U_i(\zeta+\lambda_iV_i)=F_i/\varphi_i=H+\lambda_i(H_1-\varphi_1H)+o(\lambda_i)$; so $\tilde U_i\to H$, $\lambda_i^{-1}(\tilde U_i-H)$ converges to a harmonic function, and taking Laplacians, with $f=2H_z$, $V\cdot\nabla H=\operatorname{Re}(Vf)$:
$$4\operatorname{Re}\partial_z(V_{\bar z}f)=\Delta(V\cdot\nabla H)=\Delta(H_1-\varphi_1H)=-2\nabla\varphi_1\cdot\nabla H=:\rho\quad\text{in }\tfrac25\mathbb D .\tag{16}$$
So for every $H$ there are $\varphi_1$ (in the compact family $\Delta\varphi_1=-1$, $|\varphi_1|\le C_0$) and $V$ with (16) and strain $\le CM$. There are $\gamma>0$ and finitely many points $\zeta_1,\dots,\zeta_{m_0}\in\frac14\mathbb D$, depending on $C_0$, such that $\max_m|\nabla\varphi_1(\zeta_m)|\ge\gamma$ for all $\varphi_1$ in the family. Fix a small $r$, and near each $\zeta_m$ two disjoint copies of the configuration $(\Omega,f_0,\psi_0,\Theta_0)$ of Section 3, scaled by $r$ and rotated by $\beta\in\{0,\frac\pi2\}$: $\psi(\zeta)=\psi_0(\zeta')$, $\Theta(\zeta)=r\Theta_0(\zeta')$, $f(\zeta)=e^{-i\beta}f_0(\zeta')$, $\zeta'=e^{-i\beta}(\zeta-\zeta_{m,\beta})/r$. Then $f\psi_\zeta-\Theta_{\zeta\zeta}=r^{-1}e^{-2i\beta}(f_0\psi_{0\zeta}-\Theta_{0\zeta\zeta})(\zeta')$, so by Section 3 $\|\Delta\Theta\|_1+\|f\psi_\zeta-\Theta_{\zeta\zeta}\|_1\le Cr$, while
$$\int f\psi\,dA=r^2e^{-i\beta}\int_\Omega f_0\psi_0dA=r^2e^{-i\beta}\int_{\mathbb D}S\,\overline{\phi'}\,\Psi^t\,dA .$$
If $N_1$ is large then $P_n\to1$, $S\to e^{-1}$, $\phi'\to1$ uniformly on $\{|z|\le1-\epsilon\}$, and $\int_{1-\epsilon<|z|<1}|S\phi'\Psi|dA\le\Lambda\int_{1-\epsilon<|z|<1}(1-|z|^2)^{-1/4}dA$; so this integral is $r^2e^{-i\beta}\Lambda(\pi e^{-1}+o(1))$. By Runge's theorem there is a harmonic polynomial $H$ for which $2H_z$ is as close as we like to $f$ on all the supports. For the corresponding $\varphi_1$ choose $m$ with $|\nabla\varphi_1(\zeta_m)|\ge\gamma$ and $\beta$ such that $|\operatorname{Re}(\mathbf ge^{-i\beta})|\ge\gamma/\sqrt2$, $\mathbf g=\nabla\varphi_1(\zeta_m)$ as a complex number. As $\nabla\varphi_1\cdot\nabla H=\operatorname{Re}(\nabla\varphi_1\,f)$, $|\int\rho\psi|\ge c\gamma r^2\Lambda-C(r+o(1))r^2\Lambda\ge c'\gamma r^2\Lambda$ for $r$ small (depending on $\gamma,C_0$). By the computation after Theorem 1, $|\int\rho\psi|\le CM\cdot Cr$. So $\Lambda\le CM/(\gamma r)$ with $r,\gamma$ depending on $C_0$ only, which is false for small $a$. $\blacksquare$

**What is open.** Whether for every $L$ there is $F$ such that *no* pair $(\varphi,h)$ with $h$ $L$-bi-Lipschitz exists. The obstruction in the proof: the structures must be built for the vector $\nabla u=\nabla F/\varphi-F\nabla\varphi/\varphi^2$ at the boundary points. An error in $\nabla\log\varphi$ adds a multiple of $e^{b}$ to $F_1e^{g}$, and $|e^b|$ is large on parts of the boundary; so a structure works for $\varphi$ in a small $C^1$-neighbourhood only, whose size depends on $r$ (through $\varepsilon\approx r|\nabla\eta|$), and I cannot place enough disjoint discs of radius $r$ to cover all $\varphi$.

## 11. Bearing on the sheet N082

* The question as asked ($\varphi$ of NPS Lemma 3.3, any $h$): **negative** (Theorem 2). There is no function $C(\cdot)$ with $\|dh\|,\|dh^{-1}\|\le C(\|q\|)$, not even for one fixed constant potential $q\equiv\lambda\ne0$. In particular no $C^1$ choice of $h$ has a controlled differential.
* (Q2-int) as stated in the sheet lets $\varphi$ depend on $F$. For that reading we have Theorem 2 for every $\varphi$ fixed in advance (or finitely many) and Theorem 4; the full statement for $\varphi=\varphi_F$ stays open.
* (Q2-Lip) (only $\sup|Dh|\le L$, $h$ quasiconformal) is not covered: the proof uses $|\nabla U|\circ h\le L|\nabla u|$, i.e. the lower bound for $|Dh|$.
* No consequence for N081 (settled differently).

## 12. Claims ledger

| Item | Tag | Depends on |
|---|---|---|
| Lemma 1 (Riesz products, relative Bloch bound $5a$) | proved | Fejér's lemma |
| Theorem 1 | proved | Lemma 1, Becker's univalence criterion, Runge |
| Lemma 2 (compactness of responses) | proved | Becker's quasiconformal extension |
| Lemma 3, subharmonicity of $\mathcal N$ | proved | Lemma 2, Vitali |
| Lemma 4 (large scales) | proved | Lemma 2 |
| 8.2 ($|\arg\mathfrak F|\le\omega_0<\pi/2$, inequality (7)) | proved | Denjoy-Wolff |
| Lemma 5 (conjugate function after the change of variable $\mathbf h$) | proved | chain rule for entropy, Pinsker, quasisymmetry |
| Theorem 3 | proved | all of the above |
| Theorem 2 | proved | Theorem 3, Mergelyan, Lax-Malgrange |
| Theorem 4 | proved | Section 3, rigidity theorem of John / Friesecke-James-Müller |
| Sanity checks: identities (9) (random numbers), Lemma 1(ii),(iii) for three layers, $a=0.5,0.3,0.1$: quotient $\le1.01a$ | numerical, not used | `/tmp` script |

**Points a hostile reader should attack first.** (i) Lemma 3: bounds for $b^N$ near the ends of the arcs $J_k$, and that the mismatch bound passes to the limit. (ii) Lemma 4: near-extremal responses are asymptotically affine at large scales. (iii) (8): $\langle p|\mathfrak e|\rangle\le C\kappa^{1+2\delta}$ uses $A_q$ with $q<2$; with $q=2$ the argument would just fail. (iv) Lemma 5: summation over $n\approx40a^{-2}$ scales with constants independent of $a$. (v) Step 3 of Section 9: the structure is prescribed for $\nabla u=\nabla F/\varphi-F\nabla\varphi/\varphi^2$, not for $\nabla F$.

## 13. Literature and credit

* Question: Nazarov, Polterovich, Sodin, Amer. J. Math. 127 (2005), Section 7.1. Earlier part: `targets/bilipschitz-factorization` (the NPS map is not uniformly bi-Lipschitz; structure of all admissible maps).
* Tools, all classical: Riesz products and singular measures with small Zygmund constant; conformal maps with $\log\phi'$ built from such measures (Duren, Shapiro, Shields, "Singular measures and domains not of Smirnov type", Duke Math. J. 1966); Becker's univalence criterion; Helson-Szegő type weights $|\mathfrak F|$ with $|\arg\mathfrak F|<\pi/2$; Kenig (1980) for conformal maps onto Lipschitz domains; rigidity (F. John 1961; Friesecke, James, Müller 2002).
* New as far as I can tell (not searched systematically in this session): Theorems 1-4, in particular the subharmonicity of the forced flux mismatch $\mathcal N$ and its improvement by a rough conformal map.

## 14. Next steps

1. $\varphi$ depending on $F$: one needs structures whose effect survives an unknown error $\tau(e^{b}-e^{g})$, $|\tau|\le\tau_0$, $\tau_0$ independent of $\varepsilon$; or a way to cover the compact set of all $\varphi$ by disjoint discs.
2. (Q2-Lip) for all admissible maps.
3. Quantitative version (size of $F$ needed for a given $L$); the present proof is by compactness.

## 15. LaTeX text for the sheet

```latex
\textbf{Our progress:} negative answer for every fixed $\varphi$, audit pending. Let $\varphi>0$ be a nonconstant solution of
$\Delta\varphi+q\varphi=0$ in $\mathbb D$, for example the function of \cite[Lemma~3.3]{NPS} with $q\equiv\lambda\ne0$. For every
$L<\infty$ there is a solution $F$ of $\Delta F+qF=0$ such that no homeomorphism $h$ with $F=\varphi\,(U\circ h)$, $U$ harmonic, is
$L$-bi-Lipschitz on $\frac12\mathbb D$. So the bound $\|dh\|,\|dh^{-1}\|\le C(\|q\|)$ asked for in \cite[\S7.1]{NPS} is impossible.
If $\varphi$ may depend on $F$ (with $|\varphi-1|\le C_0\|q\|$), a bound of the form $1+M\|q\|$ is impossible; the general case is open,
and so is the one-sided bound for $dh$. The linearized problem has no solution with a constant independent of $F$.
```
