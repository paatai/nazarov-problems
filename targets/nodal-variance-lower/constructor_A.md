Curated by Paata Ivanisvili

# A lower bound for the variance of invariant functionals of random spherical harmonics, and a reduction of the lower half of the Bogomolny–Schmit conjecture to a first moment (N096, N088)

Constructor A. Written 21 December 2026, 21:37–21:42 PT.

**Status: PROVED (audit and blind reconstruction pending): an inequality and a conditional lower bound.** For every functional of the random spherical harmonic $f_n$ that is invariant under rotations and under multiplication by constants, the variance is bounded below by the squared change of the *mean* under adding one fixed harmonic $w$, divided by an explicit integral. For the number $N(f_n)$ of nodal components this gives $\operatorname{Var}N(f_n)\ge n^{2-4\varepsilon}$ as soon as one added zonal harmonic of energy at most $\varepsilon\log n$ changes $\mathbb EN$ by at least $n^{-\varepsilon}$.
**Not claimed here:** the hypothesis of this reduction, that is, any unconditional lower bound for $\operatorname{Var}N(f_n)$. Unconditional results, if any, are in `constructor_A2.md`.

---

## 1. Setting and claims

$P_n$ is the Legendre polynomial, $P_n(1)=1$. $\mathcal H_n$ is the $(2n+1)$-dimensional real space of spherical harmonics of degree $n$ on $\mathbb S^2$ with
$$\langle u,v\rangle=\frac{2n+1}{4\pi}\int_{\mathbb S^2}uv\,d\sigma,\qquad|u|^2=\langle u,u\rangle .$$
By the addition theorem $P_n(x\cdot y)$ is the reproducing kernel: $u(x)=\langle u,P_n(x\cdot(\cdot))\rangle$; so $\langle P_n(e\cdot(\cdot)),P_n(e'\cdot(\cdot))\rangle=P_n(e\cdot e')$. $SO(3)$ acts by $(gu)(x)=u(g^{-1}x)$, isometrically; $dg$ is the Haar probability measure. $f_n=\sum_k\xi_kY_k$ with $\xi_k$ i.i.d. $N(0,1)$ and $(Y_k)$ an orthonormal basis of $(\mathcal H_n,\langle\cdot,\cdot\rangle)$; $\gamma$ is its law.

An *invariant functional* is a Borel function $F:\mathcal H_n\setminus\{0\}\to\mathbb R$ with $\mathbb EF(f_n)^2<\infty$, $F(cu)=F(u)$ for real $c\neq0$ and $F(gu)=F(u)$ for $g\in SO(3)$. For $w\in\mathcal H_n$: $D_F(w)=\mathbb EF(f_n+w)-\mathbb EF(f_n)$. For $e\in\mathbb S^2$, $s>0$: $Z_s=sP_n(e\cdot(\cdot))$, $D_F(s)=D_F(Z_s)$ (independent of $e$). $N(u)$ is the number of connected components of $\{u=0\}$; $N\le n^2$ on $\mathcal H_n\setminus\{0\}$ (Courant), so $N$ is an invariant functional.

> **Theorem 1.** For $n\ge1$, every invariant functional $F$ and every $w\in\mathcal H_n\setminus\{0\}$,
> $$\operatorname{Var}F(f_n)\ \ge\ \frac{D_F(w)^2}{\displaystyle\int_{SO(3)}\big(\cosh\langle w,gw\rangle-1-\tfrac12\langle w,gw\rangle^2\big)\,dg},\tag{1.1}$$
> and the denominator is positive.
>
> **Theorem 2.** There is an absolute constant $C$ such that $\operatorname{Var}F(f_n)\ge\dfrac{n^2D_F(s)^2}{C\,s^8e^{s^2}\log n}$ for all $n\ge2$, all invariant $F$ and all $s>0$. For fixed $s$ the denominator in (1.1) for $w=Z_s$ is $\dfrac{s^8}{16\pi^2}\,\dfrac{\log n}{n^2}+O_s(n^{-2})$.
>
> **Corollary 3.** Let $D_n(s)=\mathbb EN(f_n+Z_s)-\mathbb EN(f_n)$. (i) Let $\varepsilon\in(0,1)$ and $n\ge n(\varepsilon)$. If $|D_n(s)|\ge n^{-\varepsilon}$ for some $s>0$ with $s^2\le\varepsilon\log n$, then $\operatorname{Var}N(f_n)\ge n^{2-4\varepsilon}$. (ii) If there are $s,c>0$ with $|D_n(s)|\ge c\log n$ for all large $n$, then $\operatorname{Var}N(f_n)\ge c'n^2\log n$ for all large $n$, with some $c'>0$.

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Theorem 1, Theorem 2, Corollary 3 | [proved] |
| Lemma 3.1 (no chaos components of odd order and of order 2) | [proved]; known (see Section 6) |
| Proposition 5.1 (for the nodal length, (1.1) has the exact order and constant) | [proved]; a sanity check |
| The hypotheses of Corollary 3 | [open]; [numerical] evidence in 5.2 |

---

## 3. Proof of Theorem 1

$E=(\mathcal H_n,\langle\cdot,\cdot\rangle)$ is a Euclidean space of dimension $D=2n+1$ and $\gamma$ its standard Gaussian measure. $L^2(\gamma)=\bigoplus_{k\ge0}\mathcal P_k$ is the decomposition into Wiener chaoses ($\mathcal P_k$: the polynomials of degree $\le k$ orthogonal to all polynomials of degree $<k$), $J_k$ the projection onto $\mathcal P_k$.

**Lemma 3.1.** Let $F$ be an invariant functional. Then $J_kF=0$ for odd $k$ and for $k=2$.

*Proof.* The reflection $u\mapsto-u$ preserves $\gamma$ and acts on $\mathcal P_k$ as $(-1)^k$; since $F(-u)=F(u)$, $J_kF=(-1)^kJ_kF$. The elements of $\mathcal P_2$ are the functions $\langle Mu,u\rangle-\operatorname{tr}M$, $M$ symmetric. $J_2$ commutes with the action of $SO(3)$, which preserves $\gamma$; so $J_2F=\langle Mu,u\rangle-\operatorname{tr}M$ with $g^{-1}Mg=M$ for all $g$. The eigenspaces of $M$ are invariant subspaces of $\mathcal H_n$, and $\mathcal H_n$ is irreducible (already over $\mathbb R$), so $M=\beta I$ and $J_2F=\beta(|u|^2-D)$. As $F(u)=F(u/|u|)$, and $|u|$, $u/|u|$ are independent under $\gamma$, $\|J_2F\|^2=\mathbb E[F\,J_2F]=\beta\,\mathbb E[F]\,\mathbb E[|u|^2-D]=0$. $\square$

*Proof of Theorem 1.* For $v\in E$ let $\rho_v(u)=\exp(\langle u,v\rangle-\frac12|v|^2)$. By the Cameron–Martin formula the law of $f_n+v$ is $\rho_v\gamma$, and $\|\rho_v\|_{L^2(\gamma)}=e^{|v|^2/2}$. So $\mathbb E|F(f_n+w)|\le\|F\|_{L^2(\gamma)}e^{|w|^2/2}<\infty$. Let
$$Z(u)=\int_{SO(3)}\rho_{gw}(u)\,dg .$$
By Minkowski's inequality $Z\in L^2(\gamma)$, and $\mathbb EZ=1$. By Fubini, and because $g^{-1}f_n$ has the law of $f_n$ and $F$ is invariant,
$$\mathbb E[FZ]=\int\mathbb EF(f_n+gw)\,dg=\int\mathbb EF\big(g(g^{-1}f_n+w)\big)dg=\int\mathbb EF(g^{-1}f_n+w)\,dg=\mathbb EF(f_n+w).$$
Hence $D_F(w)=\mathbb E[F(Z-1)]$.

The generating function of the Hermite polynomials gives $\rho_v=\sum_{k\ge0}h_k(v)$ in $L^2(\gamma)$ with $h_k(v)=\frac{|v|^k}{k!}H_k(\langle u,v\rangle/|v|)\in\mathcal P_k$ and $\mathbb E[h_k(v)h_k(v')]=\frac{\langle v,v'\rangle^k}{k!}$. So $J_kZ=\int h_k(gw)dg$ and
$$\|J_kZ\|^2=\iint\frac{\langle gw,g'w\rangle^k}{k!}dg\,dg'=\int_{SO(3)}\frac{\langle w,gw\rangle^k}{k!}dg .$$
By Lemma 3.1, $D_F(w)=\sum_{k\ge4,\,k\text{ even}}\mathbb E[J_kF\,J_kZ]$. By Cauchy–Schwarz and $\sum_{k\ge1}\|J_kF\|^2=\operatorname{Var}F$,
$$D_F(w)^2\le\operatorname{Var}F(f_n)\sum_{k\ge4,\,k\text{ even}}\int\frac{\langle w,gw\rangle^k}{k!}dg=\operatorname{Var}F(f_n)\int\big(\cosh\langle w,gw\rangle-1-\tfrac12\langle w,gw\rangle^2\big)dg ;$$
the sum and the integral may be interchanged since all terms are $\ge0$. The integrand is continuous in $g$, nonnegative, and positive at $g=1$, where $\langle w,w\rangle>0$ (as $\cosh t-1-t^2/2>0$ for $t\ne0$). $\square$

*Remark.* The proof uses only: a finite-dimensional Gaussian space with an irreducible isometric action of a compact group, and a functional invariant under the group and under scaling. For a non-irreducible action the terms of order 2 have to be kept.

## 4. Proof of Theorem 2 and Corollary 3

*The kernel.* $gZ_s(x)=sP_n(ge\cdot x)$, so $\langle Z_s,gZ_s\rangle=s^2P_n(e\cdot ge)$. Under $dg$ the point $ge$ is uniformly distributed on $\mathbb S^2$, so $e\cdot ge$ is uniformly distributed on $[-1,1]$. The denominator in (1.1) is
$$\Theta_n(s)=\frac12\int_{-1}^1\Big(\cosh(s^2P_n(t))-1-\tfrac12s^4P_n(t)^2\Big)dt .$$

*Upper bound.* Since $(2j+4)!\ge24\,(2j)!$, $\cosh y-1-\frac{y^2}2=\sum_{j\ge0}\frac{y^{2j+4}}{(2j+4)!}\le\frac{y^4}{24}\cosh y\le\frac{y^4}{24}e^{|y|}$. With $|P_n|\le1$ on $[-1,1]$, $\Theta_n(s)\le\frac{s^8e^{s^2}}{48}\int_{-1}^1P_n^4dt$. By Bernstein's inequality $|P_n(\cos\theta)|\le(2/(\pi n\sin\theta))^{1/2}$, $0<\theta<\pi$ (Szegő, *Orthogonal Polynomials*, Theorem 7.3.3), and $|P_n|\le1$,
$$\int_{-1}^1P_n^4\,dt=2\int_0^{\pi/2}P_n(\cos\theta)^4\sin\theta\,d\theta\le2\int_0^{1/n}\theta\,d\theta+\frac8{\pi^2n^2}\int_{1/n}^{\pi/2}\frac{d\theta}{\sin\theta}\le\frac1{n^2}+\frac{4}{\pi n^2}\log\frac{\pi n}2\le C\frac{\log n}{n^2}\qquad(n\ge2),$$
where $\sin\theta\ge2\theta/\pi$ was used. This and Theorem 1 give the first part of Theorem 2.

*Asymptotics for fixed $s$.* As above, $\cosh y-1-\frac{y^2}2-\frac{y^4}{24}$ is between $0$ and $\frac{y^6}{720}e^{|y|}$, and $\int_{-1}^1P_n^6dt\le2\int_0^{1/n}\theta d\theta+C\int_{1/n}^{\pi/2}(n\sin\theta)^{-3}\sin\theta d\theta=O(n^{-2})$. So $\Theta_n(s)=\frac{s^8}{48}\int_{-1}^1P_n^4dt+O_s(n^{-2})$. By Szegő, Theorem 8.21.13 with $\alpha=\beta=0$: uniformly for $\frac1n\le\theta\le\pi-\frac1n$, $\mathsf N=n+\frac12$,
$$P_n(\cos\theta)=\Big(\frac2{\pi n\sin\theta}\Big)^{1/2}\Big(\cos(\mathsf N\theta-\tfrac\pi4)+O\big(\tfrac1{n\sin\theta}\big)\Big).$$
Hence $P_n(\cos\theta)^4\sin\theta=\frac4{\pi^2n^2\sin\theta}\big(\cos^4(\mathsf N\theta-\frac\pi4)+O(\frac1{n\sin\theta})\big)$. Here $\cos^4\psi=\frac38+\frac12\cos2\psi+\frac18\cos4\psi$; $\int_{1/n}^{\pi-1/n}\frac{d\theta}{\sin\theta}=2\log\cot\frac1{2n}=2\log n+O(1)$; for $k=2,4$, $\int_{1/n}^{\pi-1/n}\frac{\cos(k(\mathsf N\theta-\pi/4))}{\sin\theta}d\theta=O(1)$ by one integration by parts (boundary terms $O(\frac1{\mathsf N\sin(1/n)})$, and $\frac1{\mathsf N}\int\frac{|\cos\theta|}{\sin^2\theta}d\theta=O(1)$); $\int_{1/n}^{\pi-1/n}\frac{d\theta}{n\sin^2\theta}=O(1)$; and the intervals $\theta<\frac1n$, $\theta>\pi-\frac1n$ contribute $O(n^{-2})$ to $\int P_n^4$. So $\int_{-1}^1P_n^4dt=\frac{3}{\pi^2}\frac{\log n}{n^2}+O(n^{-2})$, and $\Theta_n(s)=\frac{s^8}{16\pi^2}\frac{\log n}{n^2}+O_s(n^{-2})$. $\square$

*Corollary 3.* (i) By Theorem 2 with $s^2\le\varepsilon\log n$, $\operatorname{Var}N(f_n)\ge\dfrac{n^{2}\,n^{-2\varepsilon}}{C(\varepsilon\log n)^4\,n^{\varepsilon}\log n}\ge n^{2-4\varepsilon}$ if $n^{\varepsilon}\ge C\varepsilon^4(\log n)^5$. (ii) By Theorem 2, $\operatorname{Var}N(f_n)\ge\frac{c^2}{Cs^8e^{s^2}}n^2\log n$. $\square$

---

## 5. Sanity checks

**5.1. Proposition (the inequality is asymptotically sharp for the nodal length).** Let $\mathcal L(u)$ be the length of $\{u=0\}$. For $F=\mathcal L$, $w=Z_s$ and fixed $s\in(0,1]$, the right side of (1.1) is $\frac1{32}\log n+O_s(1)$. This is the exact variance to leading order: $\operatorname{Var}\mathcal L(f_n)=\frac1{32}\log n+O(1)$ (I. Wigman, Comm. Math. Phys. 298 (2010) 787–831).

*Proof.* Let $\nu^2=n(n+1)$. For each $x$, $f_n(x)\sim N(0,1)$ and $\nabla f_n(x)\sim N(0,\frac{\nu^2}2I_2)$ are independent. By the Kac–Rice formula, with $m(r)=\mathbb E|X+re|$, $X\sim N(0,I_2)$, $|e|=1$,
$$\mathbb E\mathcal L(f_n+w)=\int_{\mathbb S^2}\frac{e^{-w^2/2}}{\sqrt{2\pi}}\,\frac\nu{\sqrt2}\,m\Big(\frac{\sqrt2|\nabla w|}\nu\Big)d\sigma,\qquad m(r)=\sqrt{\tfrac\pi2}\Big(1+\frac{r^2}4-\frac{r^4}{64}+O(r^6)\Big).$$
(The expansion is that of $\sqrt{\pi/2}\;{}_1F_1(-\frac12;1;-\frac{r^2}2)$; $m(r)\le\sqrt{\pi/2}+r$.) Put $a=w^2$, $b=2|\nabla w|^2/\nu^2$. For $w=Z_s$, $a,b\le Cs^2\min(1,(n\sin\theta)^{-1})$, because $|P_n|,\nu^{-1}|\partial_\theta P_n(\cos\theta)|\le C\min(1,(n\sin\theta)^{-1/2})$. So
$$D_{\mathcal L}(s)=\frac{\nu}{2\sqrt2}\int\Big(-\frac a2+\frac b4+\frac{a^2}8-\frac{ab}8-\frac{b^2}{64}+O(a^3+b^3)\Big)d\sigma .$$
$\int b=2\int a$, since $\int|\nabla w|^2=\nu^2\int w^2$; and $\int(a^3+b^3)d\sigma=O(n^{-2})$ as for $P_n^6$. By the formula for $P_n$ above, and by the same theorem of Szegő for $\alpha=\beta=1$ and $P_n'=\frac{n+1}2P_{n-1}^{(1,1)}$, which gives $\partial_\theta P_n(\cos\theta)=-\mathsf N(\frac2{\pi n\sin\theta})^{1/2}(\sin(\mathsf N\theta-\frac\pi4)+O(\frac1{n\sin\theta}))$, we have $a=A(\cos^2\psi+O(\frac1{n\sin\theta}))$, $b=2A(\sin^2\psi+O(\frac1{n\sin\theta}))$ with $A=\frac{2s^2}{\pi n\sin\theta}$, $\psi=\mathsf N\theta-\frac\pi4$. The mean values over $\psi$ of $a^2,ab,b^2$ are $\frac38A^2,\frac14A^2,\frac32A^2$, so $\frac{a^2}8-\frac{ab}8-\frac{b^2}{64}$ has the mean $(\frac3{64}-\frac1{32}-\frac3{128})A^2=-\frac{A^2}{128}$; oscillating terms contribute $O(n^{-2})$ after integration, as before. $\int A^2d\sigma=2\pi\frac{4s^4}{\pi^2n^2}\int\frac{d\theta}{\sin\theta}=\frac{16s^4}{\pi n^2}(\log n+O(1))$. Hence $D_{\mathcal L}(s)=-\frac{s^4\log n}{16\sqrt2\,\pi\,n}(1+O(\frac1{\log n}))$, and dividing its square by $\Theta_n(s)=\frac{s^8\log n}{16\pi^2n^2}(1+O_s(\frac1{\log n}))$ gives $\frac1{32}\log n+O_s(1)$. $\square$

(Direct evaluation of (1.1) for $\mathcal L$, $s=1$, $n=50,200,1000,4000$ gives $0.034,0.065,0.105,0.142$; the increments per unit of $\log n$ are $0.022,0.025,0.027$, increasing towards $\frac1{32}=0.031$.)

**5.2. Numerical evidence for the hypothesis (not used).** Monte Carlo for $n=20$ (20000 pairs with common random numbers, $20n$ grid points on the equator): $D_n(3)=-0.56\pm0.06$, $D_n(3.5)=-0.96\pm0.06$, $D_n(4)=-1.53\pm0.06$. The coefficient of $s^4$ in the expansion of $D_n(s)$ at $s=0$ is $\frac1{24}\operatorname{Cov}\big(N(f_n),\frac{1}{4\pi}\int H_4(f_n)d\sigma\big)$, estimated as $-0.0117\pm0.0004$ for $n=20$ (30000 samples).

**5.3. What Theorem 1 cannot give.** For $w$ with large $|w|$ the denominator grows like $e^{|w|^2}$, so only energies $|w|^2=O(\log n)$ are useful. The best possible lower bound of this type, the supremum over $w$, does not exceed $\operatorname{Var}F$, of course; for $F=\mathcal L$ it has the right order and constant.

## 6. Match with the sheet, novelty

**N096.** Conjecture on the sheet: $\operatorname{Var}N(f_n)=n^{2+o(1)}$; intermediate goal (b): "$\operatorname{Var}N(f_n)\gtrsim n^\sigma$ with an explicit, larger $\sigma$". This note does not prove (b) unconditionally. It reduces the lower half of the conjecture to a statement about the mean $\mathbb EN(f_n+w)$ for one deterministic $w$ of energy $o(\log n)$. **N088:** (a) asks for $\operatorname{Var}N(f_n)\sim bn^2$; Corollary 3(ii) shows that $|D_n(s)|\ge c\log n$ for one fixed $s$ would disprove it. **N225 Q2** (plane wave) is not addressed: the argument uses the compact group.

**Novelty.** Lemma 3.1 is known: L. Gass, D. Marinucci, G. Peccati, F. Pistolato, M. Stecconi, *Universal cancellations in uniform random waves*, arXiv:2512.17076 (2025), Corollary 2.18 (orders 1 and 2; odd orders follow from $F(-u)=F(u)$). The Cameron–Martin formula with the Cauchy–Schwarz inequality is the Hammersley–Chapman–Robbins inequality; it was used for component counts with *one* shift that is nearly constant (D. Beliaev, M. McAuley, S. Muirhead, Probab. Math. Phys. 3 (2022) 105–144), which gives nothing at the nodal level of $f_n$. New as far as we can tell: averaging the shift over the group and removing the chaos of order 2, which makes the bound $n^2/\log n$ times larger, and the reduction in Corollary 3. Searches on 21 December 2026: web (variance lower bounds for rotation-invariant functionals of random spherical harmonics; positivity of limiting variances of local functionals of random waves; polyspectra), arXiv (abs: nodal variance, random spherical harmonics, Berry cancellation), citing works of Nazarov–Sodin 2020 (14) and of Gass 2025 (9): no such inequality found.

## 7. Steps an auditor should attack hardest

1. The interchange $\mathbb E[FZ]=\mathbb EF(f_n+w)$ (direction of the group action).
2. Lemma 3.1 for $k=2$: irreducibility over $\mathbb R$, and $\mathbb E[F(|u|^2-D)]=0$.
3. The distribution of $e\cdot ge$ and the factor $\frac12$ in $\Theta_n$; the constant $\frac{1}{16\pi^2}$.
4. Theorem 2 for small $n$ ($n\ge2$) and all $s>0$.
5. Corollary 3(i): the exponents.

## Errata after the audit (21 December 2026, 22:47 PT)

The text above is unchanged (its md5 was ec43f563a9c4ebbf84c6d77e02f50cb8). The fixes G1–G6 of `audit_hostile_A.md` concern credit and presentation, not the proofs.

* **E1 (G1, credit).** In Section 6 the sentence "New as far as we can tell: averaging the shift over the group and removing the chaos of order 2" is wrong in its first half. The Chapman–Robbins inequality with the shifted law averaged over a compact group ("Chapman–Robbins for orbits") is Theorem III.2 of E. Abbe, J. M. Pereira, A. Singer, *Estimation in the group action channel*, IEEE ISIT 2018, 561–565, arXiv:1801.04366 (also arXiv:1710.02793v3, Theorem III.5). The vanishing of the chaoses of order 1 and 2 is in arXiv:2512.17076, Corollary 2.18, and for Betti numbers of nodal sets of random spherical harmonics, hence for $N$ itself, in Corollaries 2.19 and 2.20(v) there. New as far as we can tell are the combination of the two, the evaluation for zonal $w$, and the use for $N$.
* **E2 (G2, attribution).** D. Beliaev, M. McAuley, S. Muirhead (2022) do not use the Chapman–Robbins inequality. They change the field slightly, bound the total variation distance, and use a lemma of Chatterjee together with a second-moment estimate (Sections 2.3 and 3 of arXiv:1908.10708).
* **E3 (G3, missing sentence).** $N$ is a Borel function: $\{(u,x):u(x)=0\}$ is semialgebraic, so by Hardt's theorem $\mathcal H_n\setminus\{0\}$ is a finite union of semialgebraic sets on which $N$ is constant. $N\le n^2$: Courant's theorem gives at most $n^2+1$ nodal *domains*, and every component of $\{u=0\}$ contains a closed curve, so $N\le\#\{\text{domains}\}-1$.
* **E4 (G4).** In 5.1 read $0.064,0.104,0.141$ instead of $0.065,0.105,0.142$. In Section 6 the factor $n^2/\log n$ is the gain of both steps together, compared with one shift: averaging gives a factor of order $n$, the removal of the order 2 another factor of order $n/\log n$.
* **E5 (G5, scope).** The hypothesis of Corollary 3 is a sufficient condition; it is open, and no unconditional bound for $\operatorname{Var}N(f_n)$ follows. The simplest form of the reduction ($s\to0$) is the Cauchy–Schwarz inequality $\operatorname{Var}N\ge\operatorname{Cov}(N,h)^2/\operatorname{Var}h$ with $h=\int H_4(f_n)d\sigma$, $\operatorname{Var}h\sim576\,n^{-2}\log n$.
* **E6 (G6, citation).** The constant $\frac1{32}$ in the variance of the nodal length is in the erratum to I. Wigman's paper, Comm. Math. Phys. 309 (2012), 293–294; the published Theorem 1.1 has $\frac{65}{32}$.
* **Status.** Theorems 1, 2 and Corollary 3: hostile audit and blind reconstruction (level 1), both VALID. In Theorem 2 the constant $C=\frac16$ is enough (blind reconstruction). The audit record is `AUDIT.md`.
