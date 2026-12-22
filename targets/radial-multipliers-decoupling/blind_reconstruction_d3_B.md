Curated by Paata Ivanisvili

# Blind reconstruction B of Theorem D3 (dimension three, arbitrary coefficients)

Final version. Work on this task from 00:59 to 01:46 Pacific time, Tuesday, December 22, 2026; first version saved at 01:21, complete proofs at 01:34.

## 0. Verdicts, route, disclosure

| Claim | Verdict | Where |
|---|---|---|
| (a) $\mathrm{Sph}(p,3)$ for $1\le p<\frac43$, arbitrary $h(y,r)$, $\hat\psi$ vanishing of order 3 at 0 | VALID, complete proof | Sections 3–8.2 |
| (b) weak type endpoint for the cone multiplier in $\mathbb R^4$, $1<p<\frac43$ | VALID, from (a) and [HNS2, Cor. 1.3] | 8.3 |
| (c) endpoint local smoothing in $\mathbb R^3$, $4<q<\infty$ | VALID, complete proof | 8.4 |
| (d) the same for $1\le p<\frac32$, $1<p<\frac32$, $3<q<\infty$ if (LS)$_3$ and (RS)$_3$ are taken as black boxes | VALID (the implication is proved) | 8.5 |
| Discrete form, both smoothings | VALID, with a gain for dense sets | Theorem 7.2 |
| *Additional remark:* for $d=3$ the $L^2$ estimate [cB, Prop. 7.1] is false for general sets (logarithmic loss) | proved | Section 2 |

No correction of the statement is needed.

**Route.**

1. The theory of `constructor_B.md` is stated for general exponents $q$ and general sets, except for one step: the $L^2$ estimate for distant parameters (Prop. 7.1 there), whose proof loses $\log L$ for $d=3$. The loss is real (Section 2: random walk along a light ray). So one has to change the summands.
2. *Substitute (Proposition 6.1):* after changing the packets by an amount that is $\le U^{-1}M$ in $L^1(\mathbb R^3)$, the $L^2$ estimate holds. This is sufficient, because the level set estimate allows $L^1$ errors of this size.
3. *Comparable radii.* A ladder of scales $H_{j-1}\approx H_j^{1-\gamma}$ and a randomly translated dyadic grid. In each cube of side $H_j$ pass to phase space (direction $\theta$ up to $H_j^{-1/2+}$, and the position transversal to the light rays of direction $\theta$) and delete, for all packets at once, the cells which are met by two different subcubes of side $H_{j-1}$. On each remaining cell only one subcube is left, so the $L^2$ norm grows at most by the factor $1+H_j^{-1}$ (Lemma 5.2), and these factors have a bounded product although the number of steps is unbounded.
4. *Few directions are lost (Lemma 4.2).* If a packet lost a proportion $H^{-1/100}$ of its directions for many $P$, then many quadruples of points would have light-like contacts with many common $P$. But four contacts in general position determine $P$ up to two small balls.
5. *Much larger spheres.* Near a small sphere a large one is a plane. The same deletion is used, with a counting lemma for a list of planes that is linear in the length of the list (Lemma 4.3).
6. The exponent $q$ of the local estimates does not occur in steps 2–5. This gives (d).

**Disclosure.** (1) Level 1 throughout: `blind_hints_d3.md` was not opened. Opened in the target folder: `blind_statements_d3.md`, `blind_statements_A.md`, `blind_statements_B.md`, `constructor_A.md`, `constructor_B.md`, and the two outputs of this task. (2) *This is not an independent second discovery.* I am the author of `blind_reconstruction_A.md`, written a few hours earlier; its last supplement (Section 11b) contains a proof of (a)–(c). That file is on the forbidden list and was not opened again, but I know its content. The present text was written anew on the basis of `constructor_B.md`, and every estimate was derived again. Compared with the supplement the argument for comparable radii is simpler (all contacts are deleted, no matching argument, one operator per cube, one angular scale $H^{(1-\tau)/2}$ for all levels). New are Section 2, part (d), the discrete inequality with a gain, and the tests. An independent check by another reader is still advisable, above all of Sections 4–6. (3) I know the unrefereed preprint on the planar case (no. 2612.04146), which I examined earlier for this project; the ideas of angular masks, deletion near contacts and lists of tangent planes come from there. Everything used is proved here or in the two constructor files. (4) The literature search was made after the proofs had been written down; see Section 11.

---

## 1. What is taken from the two constructor files

[cA] = `constructor_A.md`, [cB] = `constructor_B.md`. Used as black boxes:

* **(B1)** [cB, Prop. 4.1]: for $d=3$ the local estimates (L$_q$) and (S$_q$) hold for $q=4$. [cB, Prop. 4.2]: they hold for $q=3$ if (LS)$_3$ and (RS)$_3$ hold.
* **(B2)** [cB, Prop. 5.1], the iteration in the flat model. It holds for $d\ge3$, for every $q>2$ with (L$_q$) and for *arbitrary* finite separated sets.
* **(B3)** [cB, Section 8]: the definitions of $E^i_L,\widetilde E_L^i,W_L^i,M^i$, dens, $\mathcal S_L^{i,u}$, the facts (8.1)–(8.4), the part "Small $\lambda$" in the proof of Prop. 8.1, and the deductions Prop. 8.1 $\Rightarrow$ Theorem 8.2 $\Rightarrow$ Cor. 8.3.
* **(B4)** [cB, Sections 9 and 12]: the passage to continuous parameters and to the wave equation.
* **(B5)** [cA, (2.3) and Lemma 2.4]: the isometry and the $L^1$ bound for sums over one small cube.
* **(B6)** published: [HNS2, Corollary 1.3], stated there for $d\ge2$.

**Where $d\ge4$ or the product structure enters.** I went through [cB, Sections 4, 5, 8, 9, 11, 12] with $d=3$ and arbitrary coefficients. The restriction is used at exactly one place: step (e) of the proof of [cB, Prop. 8.1], where [cB, Prop. 7.1] ($d\ge4$) or [cB, Prop. 7.2] (products) is applied. Everywhere else (Cor. 8.3, Prop. 9.1) the product form is only carried along to satisfy this hypothesis. So one needs a substitute for [cB, Prop. 7.1] when $d=3$. This is Proposition 6.1 below.

## 2. For $d=3$ the $L^2$ estimate itself is false

**Proposition 2.1.** Let $d=3$ and let $\chi\not\equiv0$ be real. There is $c>0$ such that for all large $N$ and all $r_0\ge N^2$ there are parameters $P_1,\dots,P_N$ with radii in $[r_0,2r_0)$, mutual distances $\ge1$ and at most $3h$ of them in every ball of radius $h\ge1$, such that $\|\sum_nF_{P_n}[\chi]\|_2^2\ge c\,r_0^2\,N\log N$. ($F_P[\chi]$ is the half-wave packet (3.2), the packet of [cA].)

*Proof.* Let $W_n$ be a random walk in $e_1^\perp\cong\mathbb R^2$ with independent standard Gaussian steps and $P_n=(ne_1+W_n,\,r_0+n)$. The $r$-coordinates are consecutive integers plus $r_0$, which gives the separation and the density. Since $\int_Se(\rho\langle z,\omega\rangle)d\omega=\frac{2\sin(2\pi\rho|z|)}{\rho|z|}$, for $n>m$, $l=n-m$, $D=|y_n-y_m|$
$$2\,\mathrm{Re}\,\langle F_{P_n},F_{P_m}\rangle=\frac{2r_nr_m}D\int\frac{\chi(\rho)^2}\rho\big[\sin2\pi\rho(D-l)+\sin2\pi\rho(D+l)\big]d\rho .$$
Here $D^2=l^2+2lE$ with $E=|W_n-W_m|^2/(2l)$, which has the exponential distribution with mean 1. So $0\le E-(D-l)\le\frac{E^2}{2l}$ and $0\le\frac1l-\frac1D\le\frac E{l^2}$; the second sine gives $O(l^{-10})$. As $\mathbf E\sin(2\pi\rho E)=\frac{2\pi\rho}{1+4\pi^2\rho^2}$, the expectation of the left side is $2r_nr_m\big(\frac{c_1}l+O(l^{-2})\big)$, $c_1=\int\frac{2\pi\chi^2}{1+4\pi^2\rho^2}d\rho>0$. Summation over $n>m$ gives $\mathbf E\|\sum F_{P_n}\|_2^2\ge c\,r_0^2N\log N$. $\square$

So for $d=3$ the conclusion (7.3) of [cB, Prop. 7.1] fails, although its hypotheses hold with $u=2$, fixed $U,D,X$ and $A_*=CX$. (The functions $K_{P,1}$ used there differ from $i(F_P[\chi]-\overline{F_P[\chi]})$ by errors of $L^2$ norm $O(1)$, and the two half-waves are almost orthogonal, because $r_n+r_m\ge2r_0$ is much larger than $|y_n-y_m|$.) For the exact light ray, $W_n=0$, the squared norm is at most $Cr_0^2N$; computed values are in `random_walk_L2.txt`. The $L^p$ norms, $p<2$, are not affected: at the angular distance $2^{-\nu}$ from the contact direction $-e_1$ only blocks of $2^{2\nu}$ neighbours add up, so this part contributes about $r_0^2N2^{-\nu(4-2p)}$ to $\|\cdot\|_p^p$. The remedy is to remove from each packet a set of directions which is small in $L^1$.

## 3. Notation, parameters, kernels

**3.1 Notation.** $e(t)=e^{2\pi it}$; $S=S^2$ with surface measure $d\omega$. A parameter is $P=(y,r)\in\mathbb R^3\times\mathbb R$; $\pi_\omega(P)=r+\langle y,\omega\rangle$; $|P|$ is the norm in $\mathbb R^4$; $\mathsf B(x,h)$ are balls (in Step 3 of Lemma 4.2, $\mathsf B$ also denotes a bilinear form). For $z\in\mathbb R^3$, $\theta\in S$ let $z^\theta=z-\langle z,\theta\rangle\theta$. *Separated* means mutual distances $\ge1$. For $A\ge1$ let $\Theta_A$ be a maximal $A^{-1}$-separated subset of $S$; $\#\Theta_A\le CA^2$. Cubes are products of half-open intervals of equal length; $t\mathfrak q$ is the concentric dilate.

Fix $0<c_0<C_0$, $\chi\in C_c^\infty((c_0,C_0))$ and $I^+=[\frac{c_0}2,2C_0]$. An *amplitude* is a smooth function $h(\rho,\omega)$ on $(0,\infty)\times S$ with support in $I^+\times S$. With angular derivatives $\partial_\omega^\alpha$ formed by the rotation fields put for $A\ge1$
$$B_n(A,h)=\max_{j+|\alpha|\le n}A^{-|\alpha|}\|\partial_\rho^j\partial_\omega^\alpha h\|_\infty,\qquad S_n(A,h)=\Big(\sum_{j+|\alpha|\le n}A^{-2|\alpha|}\|\partial_\rho^j\partial_\omega^\alpha h\|_{L^2(d\rho d\omega)}^2\Big)^{1/2}.$$
Both are nonincreasing in $A$, and $S_n\le C_nB_n$. For $g\in L^2(d\rho\,d\omega)$ let $\mathcal Rg$ be the function on $\mathbb R^3$ with
$$\widehat{\mathcal Rg}(\rho\omega)=\rho^{-1}g(\rho,\omega).\tag{3.1}$$
$\mathcal R$ is an isometry into $L^2(\mathbb R^3)$. For $P=(y,r)$, $r\ge1$, and an amplitude $h$
$$g_P[h](\rho,\omega)=r\,e(-\rho\,\pi_\omega(P))\,h(\rho,\omega),\qquad F_P[h]=\mathcal R\,g_P[h].\tag{3.2}$$
$F_P[\chi]$ is the packet of [cA] ($s=1$). The packet of [cB] is $F_P^{\rm B}=\mathcal F^{-1}[\chi(|\cdot|)]*\sigma_r(\cdot-y)$. As $\hat\sigma_r(\xi)=2r\frac{\sin(2\pi r|\xi|)}{|\xi|}$ for $d=3$, exactly
$$F_P^{\rm B}=i\big(F_P[\chi]-\overline{F_P[\bar\chi]}\big).\tag{3.3}$$
Norms $\|\cdot\|$ without index and scalar products of functions of $(\rho,\omega)$ are those of $L^2(d\rho\,d\omega)$.

**3.2 Parameters.** Fix once and for all
$$\kappa=\gamma=\eta=10^{-4},\quad N_*=1000,\quad J\ge\frac{100(N_*+4)}\kappa\ \text{(integer)},\quad0<\tau\le\min\Big\{10^{-5},\frac\kappa{8N_*},\frac\gamma{100J}\Big\},$$
and for $H\ge1$ let $A_H=H^{(1-\tau)/2}$, $K_H=H^\kappa$. $C,c$ are positive constants depending only on $\chi,c_0,C_0$ and these parameters. $H_*$ is a constant so large that the finitely many inequalities of the type $C\le H^c$, $C\log H\le H^c$ used below hold for $H\ge H_*$. All inequalities between numerical exponents are checked in `params.py`.

**Lemma 3.1.** Let $r\ge1$, $1\le A\le\sqrt r$, $h$ an amplitude. (a) $\|F_P[h]\|_1\le Cr^2B_4(A,h)$. (b) If $h(\rho,\omega)=0$ for $|\omega-\theta|>2/A$, then $\|F_P[h]\|_1\le Cr^2A^{-2}B_4(A,h)$.

*Proof.* We may take $y=0$. If $r\le100$, then $F_P[h]$ is the inverse transform of $r|\xi|^{-1}h\,e(-r|\xi|)$, whose derivatives up to order 4 are $\le CB_4(A,h)$; this suffices. Let $r>100$. Take a smooth partition of unity $\{p_\nu\}$ on $S$ subordinate to the caps $|\omega-\nu|\le2r^{-1/2}$, $\nu\in\Theta_{\sqrt r}$, with $j$-th derivatives $\le C_jr^{j/2}$. At most $Cr$ of the functions $p_\nu h$ are $\ne0$, in case (b) at most $Cr/A^2$. As $B_4(\sqrt r,p_\nu h)\le CB_4(\sqrt r,h)\le CB_4(A,h)$, it suffices to show $\|F_P[p_\nu h]\|_1\le CrB_4(\sqrt r,p_\nu h)$. Put $\xi_1=\langle\xi,\nu\rangle$, $\xi^\nu=r^{-1/2}\zeta$; on the support $|\zeta|\le C$ and $r|\xi|=r\xi_1+\frac{|\zeta|^2}{|\xi|+\xi_1}$. So
$$F_P[p_\nu h](x)=\iint a(\xi_1,\zeta)\,e\big((x_1-r)\xi_1+r^{-1/2}\langle x^\nu,\zeta\rangle\big)d\xi_1d\zeta,\qquad a=|\xi|^{-1}p_\nu h\,e\Big(-\frac{|\zeta|^2}{|\xi|+\xi_1}\Big).$$
$a$ has support in a fixed ball and derivatives up to order 4 bounded by $CB_4(\sqrt r,p_\nu h)$. Hence $|F_P[p_\nu h](x)|\le CB_4(\sqrt r,p_\nu h)(1+|x_1-r|+r^{-1/2}|x^\nu|)^{-4}$; integrate. $\square$

**Lemma 3.2.** Let $P=(y,r)$, $P'=(y',r')$, $r,r'\ge1$, let $h,h'$ be amplitudes with $B_{N_*}(\sqrt r,h)\le1$, $B_{N_*}(\sqrt{r'},h')\le1$, and $\mathsf d=|y-y'|$, $R=\mathsf d+|r-r'|$, $G=\langle g_P[h],g_{P'}[h']\rangle$.
(a) If $|\mathsf d-|r-r'||\ge R/10$, then $|G|\le Crr'\big(\frac{\sqrt r+\sqrt{r'}}R\big)^n$ for $0\le n\le N_*$.
(b) Let $r'\ge4r$, $\frac{r'}2\le\mathsf d\le2r'$, $\Delta=r'-r-\mathsf d$. Then $|G|\le Cr(1+|\Delta|)^{-400}$.
(c) Suppose in addition that $T\ge H_*$, $r'\ge T^2$, $|\Delta|\le T^{1/20}$ and $|h(\rho,\omega)|\le T^{-30}$ for all $\rho$ and all $\omega$ with $|\omega-\omega_*|\le2T\mathsf d^{-1/2}$, $\omega_*=\frac{y-y'}{\mathsf d}$. Then $|G|\le CrT^{-20}$.

*Proof.* $G=rr'\int_{\mathbb R^3}a(\xi)e(\Phi(\xi))d\xi$ with $\Phi(\xi)=(r'-r)|\xi|-\langle y-y',\xi\rangle$, $a=|\xi|^{-2}h\bar h'$, $|\partial^\alpha a|\le C\mu^{|\alpha|}$, $\mu=\sqrt r+\sqrt{r'}$, $|\alpha|\le N_*$; $\nabla\Phi=(r'-r)\omega-(y-y')$, and the derivatives of $\Phi$ of order $\ge2$ are $O(R)$.

(a) $|\nabla\Phi|\ge|\mathsf d-|r-r'||\ge R/10$; integrate by parts $n$ times.

(b) Let $b=r'-r\in[\frac34r',r']$ and let $\psi_0(\omega)$ be smooth, $\psi_0=1$ for $|\omega-\omega_*|\le\frac12$, $\psi_0=0$ for $|\omega-\omega_*|\ge1$. On the support of $1-\psi_0$, $|\nabla\Phi|^2=(b-\mathsf d)^2+b\mathsf d|\omega-\omega_*|^2\ge cr'^2$; as in (a) this part is $\le Crr'\cdot r'^{-N_*/2}\le Cr\,r'^{-499}$, and $|\Delta|\le3r'$. On the support of $\psi_0$ use $\omega=(1-\frac{|v|^2}2)\omega_*+(1-\frac{|v|^2}4)^{1/2}v$, $v\in\omega_*^\perp$, $|v|=|\omega-\omega_*|$, and $v=\mathsf d^{-1/2}\alpha$. Then $\langle\omega,\omega_*\rangle=1-\frac{|v|^2}2$ and the phase is exactly $\rho(\Delta+\frac{|\alpha|^2}2)$; $d\omega=\mathsf d^{-1}(\text{smooth})d\alpha$. So this part equals
$$\frac{rr'}{\mathsf d}\iint e\big(\rho(\Delta+\tfrac{|\alpha|^2}2)\big)\,\mathsf a(\rho,\alpha)\,d\rho\,d\alpha,\qquad\frac{rr'}{\mathsf d}\le2r,\tag{3.4}$$
and the derivatives of $\mathsf a$ up to order $N_*$ are bounded, because $\sqrt r,\sqrt{r'}\le\sqrt{2\mathsf d}$. If $|\Delta|\le10$, integrate by parts in $\rho$ for $|\alpha|\ge10$; the integral is bounded. Let $|\Delta|>10$. Take a smooth partition of unity in the variable $|\alpha|^2/|\Delta|$ with supports in $|\alpha|^2\le|\Delta|$, $\frac{|\Delta|}2\le|\alpha|^2\le4|\Delta|$, $|\alpha|^2\ge3|\Delta|$. In the first and the third part $|\Delta+\frac{|\alpha|^2}2|\ge\frac18(|\Delta|+|\alpha|^2)$, and $N_*$ integrations by parts in $\rho$ give $C\int(|\Delta|+|\alpha|^2)^{-N_*}d\alpha\le C|\Delta|^{1-N_*}$. In the second part integrate by parts $N_*$ times in $\alpha$ with the field $|\alpha|^{-2}\alpha\cdot\nabla_\alpha$; each step gains $|\Delta|^{-1/2}$, so the result is $\le C|\Delta|^{1-N_*/2}$.

(c) The part with $1-\psi_0$ is $\le Crr'^{-499}\le CrT^{-20}$. In (3.4) split smoothly into $|\alpha|\le2T$ and $|\alpha|\ge T$. In the first part $|\omega-\omega_*|=|\alpha|\mathsf d^{-1/2}\le2T\mathsf d^{-1/2}$, so $|\mathsf a|\le CT^{-30}$ and the part is $\le CrT^{-28}$. In the second part $\Delta+\frac{|\alpha|^2}2\ge\frac{|\alpha|^2}4$; 20 integrations by parts in $\rho$ give $Cr\int_{|\alpha|\ge T}|\alpha|^{-40}d\alpha\le CrT^{-38}$. $\square$

## 4. Counting contacts

We use the following density condition for a finite set $\mathcal X\subset\mathbb R^4$ and $H\ge1$:
$$\#(\mathcal X\cap\mathsf B(x,h))\le H^\eta h\qquad(x\in\mathbb R^4,\ 1\le h\le20H).\tag{4.1}$$
A quadruple $(\omega_1,\dots,\omega_4)\in S^4$ is called *$\sigma$-spread* if $|\omega_i-\omega_j|\ge\sigma$ for $1\le i<j\le3$ and $\omega_4$ has distance $\ge\sigma$ from the circle on $S$ through $\omega_1,\omega_2,\omega_3$.

**Lemma 4.1.** (a) If $A^{-1}\le\sigma\le1$, then a cap of radius $2\sigma$ and the $2\sigma$-neighbourhood of a circle of $S$ contain at most $C\sigma A^2$ points of $\Theta_A$. (b) If $(\omega_i)$ is $\sigma$-spread, $0<\sigma\le1$, then $|z|\le C\sigma^{-5}\max_{i\le4}|\pi_{\omega_i}(z)|$ for all $z\in\mathbb R^4$.

*Proof.* (a) The caps of radius $\frac1{2A}$ about these points are disjoint and lie in a set of area $\le C\sigma$. (b) Let $\mathsf M$ be the matrix with the rows $(\omega_i,1)$; then $\mathsf Mz=(\pi_{\omega_i}(z))_i$, and $|\det\mathsf M|$ is six times the volume of the simplex with the vertices $\omega_i$. The triangle $\omega_1\omega_2\omega_3$ has a circumradius $\varrho\le1$, so its area is (product of the sides)$/(4\varrho)\ge\sigma^3/4$. Let $\Pi=\{\langle x,\nu\rangle=h_0\}$ be its plane and $\langle\omega_4,\nu\rangle=h_0+t$. Write $\omega_4=(h_0+t)\nu+\sqrt{1-(h_0+t)^2}\,\varepsilon$ with a unit vector $\varepsilon\perp\nu$. The point $h_0\nu+\sqrt{1-h_0^2}\,\varepsilon$ lies on the circle; by $(\sqrt a-\sqrt b)^2\le|a-b|$ its distance from $\omega_4$ is at most $(t^2+|2h_0t+t^2|)^{1/2}\le2\sqrt{|t|}$ if $|t|\le1$. So $|t|\ge\sigma^2/4$ in all cases, and $|\det\mathsf M|\ge\frac63\cdot\frac{\sigma^3}4\cdot\frac{\sigma^2}4=\frac{\sigma^5}8$. The cofactors of $\mathsf M$ are bounded. $\square$

**Lemma 4.2 (contacts inside a cube).** Let $H\ge H_*$, $A=A_H$, and let $\mathcal X$ be contained in a cube of side $H$ and satisfy (4.1), $N=\#\mathcal X$. Let $\mathcal C$ be the set of all pairs $(P,\theta)\in\mathcal X\times\Theta_A$ for which there is $P'\in\mathcal X$ with
$$|P-P'|\ge H^{1-4\gamma},\qquad|\pi_\theta(P-P')|\le H^{3\kappa},\qquad|(y-y')^\theta|\le AH^{3\kappa}.\tag{4.2}$$
Then $\#\mathcal C\le H^{-1/100}A^2N$.

*Proof.* Suppose that $\#\mathcal C>H^{-1/100}A^2N$. For each $(P,\theta)\in\mathcal C$ choose *one* $P'=P'(P,\theta)$ as in (4.2). Let $\mathcal J_P=\{\theta:(P,\theta)\in\mathcal C\}$, $\mathcal Q(P)=\{P'(P,\theta):\theta\in\mathcal J_P\}$ and $\mathcal X_1=\{P:\#\mathcal J_P\ge\frac12H^{-1/100}A^2\}$. As $\#\mathcal J_P\le CA^2$, $\#\mathcal X_1\ge cH^{-1/100}N$.

*Step 1 (one contact).* Let (4.2) hold, $v=y-y'$, $t=r-r'$. Then $|t+\langle v,\theta\rangle|\le H^{3\kappa}$, so $|v|\ge\frac13H^{1-4\gamma}$, and
$$0\le|v|-|\langle v,\theta\rangle|\le\frac{|v^\theta|^2}{|v|}\le3H^{6\kappa+4\gamma},\qquad\text{hence}\quad\big||v|-|t|\big|\le H^{0.002},\quad|t|\ge\tfrac14H^{1-4\gamma}.\tag{4.3}$$
Let $\omega(P,P')=-\mathrm{sgn}(t)\,v/|v|$. Since $-\mathrm{sgn}(t)\langle v,\theta\rangle=|t|+O(H^{3\kappa})>0$, $|\omega(P,P')-\theta|^2=2\,\frac{|v|-|\langle v,\theta\rangle|}{|v|}\le H^{-1+0.002}$. So a pair $P,P'$ can satisfy (4.2) for at most $CH^{0.002}$ directions $\theta\in\Theta_A$. For $P\in\mathcal X_1$ therefore
$$\#\mathcal Q(P)\ge n_0:=cH^{-0.012}A^2\ge H^{0.987}.$$

*Step 2 (spread quadruples).* Let $\sigma=H^{-0.02}$, and for $P\in\mathcal X_1$ let $\mathcal Q_*(P)$ be the set of those $(P_1',\dots,P_4')\in\mathcal Q(P)^4$ for which $(\omega(P,P_i'))_{i\le4}$ is $\sigma$-spread. For $P'\in\mathcal Q(P)$ choose $\theta(P')\in\mathcal J_P$ with $P'(P,\theta(P'))=P'$; this map is injective and $|\theta(P')-\omega(P,P')|\le\sigma$. By Lemma 4.1(a) at most $C\sigma A^2\le\frac{n_0}{100}$ of the points $P'\in\mathcal Q(P)$ have $\omega(P,P')$ in a given cap of radius $\sigma$ or in the $\sigma$-neighbourhood of a given circle. So $\#\mathcal Q_*(P)\ge\frac12(\#\mathcal Q(P))^4\ge\frac12n_0^4$.

*Step 3. Claim: a given quadruple $(P_1',\dots,P_4')\in\mathcal X^4$ belongs to $\mathcal Q_*(P)$ for at most $H^{0.32}$ points $P\in\mathcal X_1$.* Let it belong to $\mathcal Q_*(P_0)$ and to $\mathcal Q_*(P)$, and let $z=P-P_0=(z_y,z_r)$. Let $\mathsf q(v,t)=|v|^2-t^2$ with the bilinear form $\mathsf B$. By (4.3) $\mathsf q(P_0-P_i')$ and $\mathsf q(P-P_i')$ are $O(H^{1.002})$. Subtracting,
$$2\mathsf B(z,P_0-P_i')+\mathsf q(z)=O(H^{1.002}).$$
Write $P_0-P_i'=(v_i,t_i)$, $\omega_i=\omega(P_0,P_i')$. By (4.3) $v_i=-t_i\omega_i+O(H^{0.002})$, so $\mathsf B(z,P_0-P_i')=-t_i\pi_{\omega_i}(z)+O(H^{1.002})$. Dividing by $2t_i$ and using $|t_i|\ge\frac14H^{1-4\gamma}$,
$$\pi_{\omega_i}(z)=\mu_i\,\xi+O(H^{0.0024}),\qquad\xi=\frac{\mathsf q(z)}H,\quad\mu_i=\frac H{2t_i},\quad|\mu_i|\le2H^{4\gamma}\qquad(i\le4).$$
By Lemma 4.1(b), with $\sigma^{-5}=H^{0.1}$,
$$z=\xi z_1+\epsilon,\qquad\pi_{\omega_i}(z_1)=\mu_i,\qquad|z_1|\le H^{0.101},\quad|\epsilon|\le H^{0.103},$$
where $z_1$ depends only on $P_0$ and the $P'_i$. Insert this into $H\xi=\mathsf q(z)$: $\ H\xi=\xi^2\mathsf q(z_1)+2\xi\,\mathsf B(z_1,\epsilon)+\mathsf q(\epsilon)$. If $|\xi|\le1$, then $|z|\le2H^{0.103}$. If $|\xi|>1$, divide by $\xi$: $|\xi\,\mathsf q(z_1)-H|\le3H^{0.206}$. As $|z|\le2H$, $|\xi|\le4H$, so $|\mathsf q(z_1)|\ge\frac18$ and $\xi=\frac H{\mathsf q(z_1)}+O(H^{0.206})$; hence $z$ has distance $\le H^{0.31}$ from the point $\frac H{\mathsf q(z_1)}z_1$. So all $P$ lie in two balls of radius $H^{0.31}$ which are determined by $P_0$ and the $P_i'$, and (4.1) gives the claim.

*Step 4.* Count the pairs ($P\in\mathcal X_1$, element of $\mathcal Q_*(P)$) in two ways: $cH^{-1/100}N\cdot\frac12n_0^4\le N^4H^{0.32}$. By (4.1) $N\le H^{1+\eta}$, so $n_0^4\le CH^{3+3\eta+0.33}\le H^{3.34}$. This contradicts $n_0^4\ge H^{3.94}$. $\square$

**Lemma 4.3 (contacts with a list of planes).** Let $H\ge H_*$, $A=A_H$, let $\mathcal X$ be contained in a cube of side $H$ and satisfy (4.1), and let $(\omega_l,s_l)\in S\times\mathbb R$, $1\le l\le\mathsf m$, be arbitrary. The number of pairs $(P,\theta)\in\mathcal X\times\Theta_A$ such that for at least one $l$
$$|\omega_l-\theta|\le\tfrac{10}A,\qquad|\pi_{\omega_l}(P)-s_l|\le H^{1/10}\tag{4.4}$$
is at most $H^{-1/2000}A^2(\#\mathcal X+\mathsf m)$.

*Proof.* Let $N=\#\mathcal X$, $c_2=10^{-3}$, $\mathcal X_l=\{P\in\mathcal X:|\pi_{\omega_l}(P)-s_l|\le H^{1/10}\}$. One $l$ accounts for at most $C\#\mathcal X_l$ pairs. If $N\le H^{1-c_2}$, the number is $\le C\mathsf mH^{1-c_2}=C\mathsf mA^2H^{\tau-c_2}$. Let $N>H^{1-c_2}$. The $l$ with $\#\mathcal X_l\le H^{1-2c_2}$ account for $\le C\mathsf mH^{1-2c_2}$ pairs. Call the other $l$ rich, and let $\mathcal J$ be the set of those $\theta\in\Theta_A$ for which there is a rich $l=l(\theta)$ with $|\omega_l-\theta|\le\frac{10}A$. The rich $l$ account for at most $N\#\mathcal J$ pairs. So it suffices to show $n:=\#\mathcal J\le A^2H^{-c_2}$. Suppose the contrary, and put $\mathcal X(\theta)=\mathcal X_{l(\theta)}$, $\omega(\theta)=\omega_{l(\theta)}$. By (4.1) $N\le H^{1+\eta}$, so $\#\mathcal X(\theta)\ge\varepsilon N$ with $\varepsilon=H^{-2c_2-\eta}$. By Hölder's inequality
$$\sum_{(\theta_1,\dots,\theta_4)\in\mathcal J^4}\#\big(\mathcal X(\theta_1)\cap\dots\cap\mathcal X(\theta_4)\big)=\sum_{P\in\mathcal X}\big(\#\{\theta\in\mathcal J:P\in\mathcal X(\theta)\}\big)^4\ge N(\varepsilon n)^4 .$$
Let $\sigma=H^{-1/50}$. By Lemma 4.1(a) at most $Cn^3\sigma A^2\le Cn^4\sigma H^{c_2}$ quadruples have $(\omega(\theta_i))$ not $\sigma$-spread; each contributes at most $N$. If $(\omega(\theta_i))$ is $\sigma$-spread and $P,P'$ lie in the intersection, then $|\pi_{\omega(\theta_i)}(P-P')|\le2H^{1/10}$ and $|P-P'|\le C\sigma^{-5}H^{1/10}=CH^{1/5}$ by Lemma 4.1(b); so the intersection has at most $CH^{\eta+1/5}$ points. Therefore $N\varepsilon^4\le CN\sigma H^{c_2}+CH^{\eta+1/5}$. Here $\varepsilon^4=H^{-0.0084}$ and $\sigma H^{c_2}=H^{-0.019}$, so $N\le CH^{0.21}$, a contradiction. $\square$

*Remarks.* (1) In Lemma 4.2 *all* contacts are counted, not a selection: the proof uses only that the direction $\theta$ determines the chosen partner. (2) Lemma 4.3 is linear in the length of the list, and nothing is assumed about the list. (3) For circle and hyperbola, $P=(R\omega,0)$ with $\omega\in S\cap e_3^\perp$ and $P'=(se_3,\sqrt{R^2+s^2})$, $|s|\le R$, all pairs are light-like, but each $P$ has contacts only in $\lesssim\sqrt R$ of the $\sim R$ directions.

## 5. Deletion in phase space

**5.1 The operator.** Let $H\ge H_*$, $A=A_H$, $K=K_H$ (so $H/A^2=H^\tau$), and let $Q\subset\mathbb R^4$ be a cube of side $H$ with centre $P_*=(y_*,r_*)$. Choose real smooth functions $\lambda_\theta$ on $S$, $\theta\in\Theta_A$, with
$$\sum_\theta\lambda_\theta^2=1,\qquad\mathrm{supp}\,\lambda_\theta\subset\{|\omega-\theta|\le\tfrac2A\},\qquad|\partial^\alpha_\omega\lambda_\theta|\le C_\alpha A^{|\alpha|}$$
(normalize a partition of unity). On $\mathrm{supp}\,\lambda_\theta$ use the coordinates $(\rho,w)$, $w=A\rho\,\omega^\theta\in\theta^\perp\cong\mathbb R^2$. Then
$$\omega=\langle\omega,\theta\rangle\theta+\frac w{A\rho},\quad\langle\omega,\theta\rangle=\Big(1-\frac{|w|^2}{A^2\rho^2}\Big)^{1/2},\quad|w|\le2\rho,\quad d\omega=A^{-2}\mathsf J\,dw,\quad\mathsf J=\rho^{-2}\langle\omega,\theta\rangle^{-1}.\tag{5.1}$$
On this set $\partial_\rho$ and $A^{-1}\partial_\omega$ (in the coordinates $(\rho,\omega)$) are combinations of $\partial_\rho,\partial_w$ (in the coordinates $(\rho,w)$) with coefficients that are smooth and bounded with all derivatives, uniformly in $A$, and conversely. Define for $g\in L^2((0,\infty)\times S)$
$$(\mathcal Vg)_\theta(u)=\mathcal F^{-1}_{(\rho,w)\to u}\big[A^{-1}\mathsf J^{1/2}\lambda_\theta(\omega)\,e(\rho\,\pi_\omega(P_*))\,g(\rho,\omega)\big],\qquad u\in\mathbb R\times\theta^\perp\cong\mathbb R^3.$$
By Plancherel's theorem $\sum_\theta\|(\mathcal Vg)_\theta\|_2^2=\iint\sum\lambda_\theta^2|g|^2=\|g\|^2$. So $\mathcal V$ is an isometry into $\bigoplus_\theta L^2(\mathbb R^3)$, $\mathcal V^*\mathcal V=1$, $\|\mathcal V^*\|\le1$, and
$$\mathcal V^*(G_\theta)_\theta=\sum_\theta A\,\mathsf J^{-1/2}\lambda_\theta(\omega)\,e(-\rho\,\pi_\omega(P_*))\,\hat G_\theta(\rho,w).\tag{5.2}$$
For $P=(y,r)\in Q$ let
$$u_{P,\theta}=\big(\pi_\theta(P-P_*),\ A^{-1}(y-y_*)^\theta\big)\in\mathbb R^3 .$$
By (5.1), exactly
$$\rho\,\pi_\omega(P-P_*)=\langle(\rho,w),u_{P,\theta}\rangle+q_{P,\theta}(\rho,w),\qquad q_{P,\theta}=\rho\,\langle y-y_*,\theta\rangle(\langle\omega,\theta\rangle-1).\tag{5.3}$$
Since $|y-y_*|\le H$ and $\langle\omega,\theta\rangle-1$ is $O(A^{-2})$ with all its derivatives, all derivatives of $q_{P,\theta}$ on the relevant set are $O(H/A^2)=O(H^\tau)$. Hence for an amplitude $h$
$$(\mathcal Vg_P[h])_\theta(u)=\frac rA\,\check v_\theta(u-u_{P,\theta}),\qquad v_\theta=\mathsf J^{1/2}\lambda_\theta\,e(-q_{P,\theta})\,h,\tag{5.4}$$
where $v_\theta$ is a function of $(\rho,w)$ supported in a fixed ball.

Let $\zeta\ge0$ be a Schwartz function on $\mathbb R^3$ with $\int\zeta=1$, $\mathrm{supp}\,\hat\zeta\subset\{|\cdot|\le1\}$, and $\zeta_K=K^{-3}\zeta(\cdot/K)$. For bounded measurable sets $\Omega_\theta\subset\mathbb R^3$, $\theta\in\Theta_A$, put
$$\mathsf c_\theta=1-\zeta_K*\mathbf 1_{\Omega_\theta},\qquad\mathcal Dg=\mathcal V^*\big(\mathsf c_\theta\,(\mathcal Vg)_\theta\big)_\theta .$$
Then $0\le\mathsf c_\theta\le1$, $|\nabla\mathsf c_\theta|\le CK^{-1}$, $\widehat{\mathsf c_\theta}$ is supported in $\{|\cdot|\le K^{-1}\}$, and for every $n$
$$\mathsf c_\theta(u)\le C_nK^{-n}\ \text{ if }\mathsf B(u,K^2)\subset\Omega_\theta,\qquad1-\mathsf c_\theta(u)\le C_nK^{-n}\ \text{ if }\mathrm{dist}(u,\Omega_\theta)\ge K^2.\tag{5.5}$$

**Lemma 5.1.** Let $P=(y,r)\in Q$, $r\ge\max(1,A^2)$, and let $h$ be an amplitude with $S_J(A,h)\le H^{1/10}$ such that the $K^{-1}$-neighbourhood of its $\rho$-support lies in $I^+$. Then $\mathcal Dg_P[h]=g_P[\tilde h]$, where $\tilde h$ is an amplitude with $\rho$-support in this neighbourhood, and

(i) $\tilde h=m_Ph+e_P$ with $m_P(\omega)=\sum_\theta\lambda_\theta(\omega)^2\mathsf c_\theta(u_{P,\theta})\in[0,1]$, $|\partial_\omega^\alpha m_P|\le C_\alpha A^{|\alpha|}$, $\ B_{N_*}(A,e_P)\le H^{-\kappa/2}(1+\|h\|_\infty)$;
(ii) $S_J(A,\tilde h)\le CH^{2\tau J}S_J(A,h)$;
(iii) if $\mathsf B(u_{P,\theta},2K^2)\subset\Omega_\theta$ for all $\theta$ with $\lambda_\theta(\omega)\ne0$, then $|\tilde h(\rho,\omega)|\le H^{-50}(1+\|h\|_\infty)$ for all $\rho$;
(iv) $\|F_P[h]-F_P[\tilde h]\|_1\le C(1+B_4(A,h))\,r^2\big(H^{-\kappa/2}+A^{-2}l_P\big)$, $\ l_P=\#\{\theta\in\Theta_A:\mathrm{dist}(u_{P,\theta},\Omega_\theta)\le K^2\}$;
(v) $\|\mathbf 1_{\{|u-u_{P,\theta}|\ge K^2\}}(\mathcal Vg_P[h])_\theta\|_2\le rH^{-60}$ for all $\theta$.

*Proof.* For a function $v$ of $(\rho,w)$ let $\|v\|_{(n)}=\|(1+|u|)^n\check v(u)\|_{L^2(du)}$, a norm equivalent to the Sobolev norm of order $n$. By (5.2), (5.4), (5.3)
$$\mathcal Dg_P[h]=g_P[\tilde h],\qquad\tilde h=\sum_\theta\mathsf J^{-1/2}\lambda_\theta\,e(q_{P,\theta})\,\mathsf M_\theta v_\theta,\qquad\mathsf M_\theta v=\mathcal F\big[\mathsf c_\theta(u_{P,\theta}+\cdot)\,\check v\,\big].\tag{5.6}$$
$\mathsf M_\theta$ enlarges supports by at most $K^{-1}$ and is a contraction for all norms $\|\cdot\|_{(n)}$, because it multiplies $\check v$ by a function with values in $[0,1]$.

*Norms of $v_\theta$.* $\|v_\theta\|_{(0)}\le C\|h\|_\infty$. A derivative of $e(-q_{P,\theta})$ costs $O(H^\tau)$, $\lambda_\theta$ and $\mathsf J$ have bounded derivatives in $(\rho,w)$, and $dw\sim A^2d\omega$; by bounded overlap
$$\sum_\theta\|v_\theta\|_{(J)}^2\le CH^{2\tau J}A^2S_J(A,h)^2 .\tag{5.7}$$
In particular $\|v_\theta\|_{(J)}\le CH^{\tau J}H^{1/2}H^{1/10}\le H^{0.7}$. With $\mu=(N_*+4)/J\le\kappa/100$, Hölder's inequality gives
$$\|v_\theta\|_{(N_*+4)}\le\|v_\theta\|_{(0)}^{1-\mu}\|v_\theta\|_{(J)}^\mu\le C(1+\|h\|_\infty)H^{\kappa/100}.\tag{5.8}$$

(i) Replace $\mathsf M_\theta v_\theta$ in (5.6) by $\mathsf c_\theta(u_{P,\theta})v_\theta$. The factors $\mathsf J^{\pm1/2}$, $e(\pm q_{P,\theta})$ cancel and we get $m_Ph$. Since $|\mathsf c_\theta(u_{P,\theta}+u)-\mathsf c_\theta(u_{P,\theta})|\le CK^{-1}|u|$, every derivative of order $\le N_*$ of $\mathsf M_\theta v_\theta-\mathsf c_\theta(u_{P,\theta})v_\theta$ is at most
$$CK^{-1}\int(1+|u|)^{N_*+1}|\check v_\theta(u)|du\le CK^{-1}\|v_\theta\|_{(N_*+4)} .$$
The factors $e(q_{P,\theta})$ cost $CH^{\tau N_*}\le CH^{\kappa/8}$. So $B_{N_*}(A,e_P)\le CH^{-\kappa+\kappa/100+\kappa/8}(1+\|h\|_\infty)$. The other assertions are clear from $\sum\lambda_\theta^2=1$.

(ii) By (5.6), Leibniz' rule and bounded overlap $S_J(A,\tilde h)^2\le CH^{2\tau J}A^{-2}\sum_\theta\|\mathsf M_\theta v_\theta\|_{(J)}^2$; use the contraction property and (5.7).

(iii) At $(\rho,\omega)$ only boundedly many $\theta$ contribute to (5.6), and $|\mathsf M_\theta v_\theta|\le\int\mathsf c_\theta(u_{P,\theta}+u)|\check v_\theta(u)|du$. For $|u|\le K^2$ the first case of (5.5) applies, and $\int_{|u|\le K^2}|\check v_\theta|\le CK^3\|v_\theta\|_{(0)}$. For $|u|>K^2$ use $\int_{|u|>K^2}|\check v_\theta|\le CK^{3-2J}\|v_\theta\|_{(J)}\le H^{-60}$, as $2\kappa J\ge2\cdot10^5$.

(iv) $h-\tilde h=\sum_\theta(1-\mathsf c_\theta(u_{P,\theta}))\lambda_\theta^2h-e_P$. As $A\le\sqrt r$, Lemma 3.1(b) gives $\|F_P[\lambda_\theta^2h]\|_1\le Cr^2A^{-2}B_4(A,h)$. For the $l_P$ exceptional directions the coefficient is $\le1$, for the other ones (at most $CA^2$) it is $\le C_nK^{-n}$ by (5.5). For $e_P$ use Lemma 3.1(a) and (i).

(v) By (5.4) the left side is $\frac rA\|\mathbf 1_{\{|u|\ge K^2\}}\check v_\theta\|_2\le rK^{-2J}\|v_\theta\|_{(J)}$. $\square$

**5.2 Merging blocks.** Let $\mathcal X\subset Q$ be a finite set with $\#\mathcal X\le H^2$ and $r\ge\max(1,A^2)$ for all $P=(y,r)\in\mathcal X$, which is divided into disjoint subsets, called *blocks*. Tile $\mathbb R^3$ by half-open cubes $\mathfrak q$ of side $K^2$. A tile $\mathfrak q$ is *contested in the direction $\theta$* if $100\mathfrak q$ contains two points $u_{P,\theta},u_{P',\theta}$ with $P,P'\in\mathcal X$ from different blocks. Let $\Omega_\theta^0$ be the union of the cubes $10\mathfrak q$ over all tiles contested in the direction $\theta$.

**Lemma 5.2.** Let $h_P$, $P\in\mathcal X$, be amplitudes as in Lemma 5.1 with $\|h_P\|_\infty\le3$, and let $\Omega_\theta\supset\Omega_\theta^0$ for all $\theta$. Then
$$\Big\|\sum_{P\in\mathcal X}\mathcal Dg_P[h_P]\Big\|^2\le\Big(1+\frac1H\Big)\sum_{\beta\ \rm block}\Big\|\sum_{P\in\beta}g_P[h_P]\Big\|^2+\frac1H\sum_{P\in\mathcal X}r^2 .$$

*Proof.* Let $G_\beta=\sum_{P\in\beta}g_P[h_P]$. As $\|\mathcal V^*\|\le1$, the left side is at most $\sum_\theta\sum_{\mathfrak q}\int_{\mathfrak q}\mathsf c_\theta^2\,|\sum_\beta(\mathcal VG_\beta)_\theta|^2du$. If $\mathfrak q$ is not contested in the direction $\theta$, there is at most one block with a point $P$ such that $u_{P,\theta}\in100\mathfrak q$; call it $\beta(\mathfrak q,\theta)$ (if there is none, let it be any block), keep on $\mathfrak q$ the term of this block and discard the other ones. If $\mathfrak q$ is contested, discard all terms on $\mathfrak q$.
*Kept part.* Its squared norm is at most $\sum_\theta\sum_{\mathfrak q}\int_{\mathfrak q}\sum_\beta|(\mathcal VG_\beta)_\theta|^2du=\sum_\beta\|\mathcal VG_\beta\|^2=\sum_\beta\|G_\beta\|^2$.
*Discarded part.* It is $\sum_{P\in\mathcal X}z_P$, where $(z_P)_\theta$ is $\mathsf c_\theta(\mathcal Vg_P[h_P])_\theta$ restricted to the union of those tiles on which $P$ is discarded. On such a tile either $\mathfrak q$ is contested; then $\mathsf B(u,K^2)\subset10\mathfrak q\subset\Omega_\theta$ for $u\in\mathfrak q$ and $\mathsf c_\theta\le C_nK^{-n}$. Or $u_{P,\theta}\notin100\mathfrak q$; then $|u-u_{P,\theta}|\ge K^2$ on $\mathfrak q$ and Lemma 5.1(v) applies to the union of these tiles. Hence $\|(z_P)_\theta\|_2\le C_nK^{-n}r+rH^{-60}\le2rH^{-60}$ for suitable $n$, and $\|z_P\|\le CArH^{-60}$. By the Cauchy–Schwarz inequality $\sum_P\|z_P\|\le CAH^{-60}(\#\mathcal X)^{1/2}(\sum r^2)^{1/2}\le H^{-50}(\sum_{P\in\mathcal X}r^2)^{1/2}$.
The lemma follows from $\|a+b\|^2\le(1+\frac1H)\|a\|^2+(1+H)\|b\|^2$. $\square$

It is essential that the factor is $1+\frac1H$ and not a constant: the lemma will be iterated an unbounded number of times.

**Lemma 5.3 (lost directions).** Suppose in addition that $\mathcal X$ satisfies (4.1) and that points of different blocks have distance $\ge H^{1-4\gamma}$. Then
$$\sum_{P\in\mathcal X}\#\{\theta\in\Theta_A:\mathrm{dist}(u_{P,\theta},\Omega_\theta^0)\le K^2\}\le H^{-1/100}A^2\,\#\mathcal X .$$

*Proof.* If $\mathrm{dist}(u_{P,\theta},10\mathfrak q)\le K^2$ for a contested tile $\mathfrak q$, then $u_{P,\theta}\in100\mathfrak q$, and $100\mathfrak q$ contains $u_{P',\theta}$ for some $P'$ in another block than $P$. So $|u_{P,\theta}-u_{P',\theta}|\le200K^2\le H^{3\kappa}$, that is $|\pi_\theta(P-P')|\le H^{3\kappa}$ and $|(y-y')^\theta|\le AH^{3\kappa}$, and $|P-P'|\ge H^{1-4\gamma}$. So $(P,\theta)$ is one of the pairs counted in Lemma 4.2. $\square$

## 6. The substitute for Proposition 7.1 of [cB]

For $x_*\in\mathbb R^4$ and a power of two $H$ let $\mathfrak G_{x_*}(H)$ be the family of the cubes $-x_*+Hn+[0,H)^4$, $n\in\mathbb Z^4$. For fixed $x_*$ these families are nested.

**Proposition 6.1.** For every integer $k\ge1$ there is $B_*=B_*(k)$ such that the following holds. Let $u\ge1$, let $L_0$ be a power of two, and let $\mathcal S_L$ ($L\ge L_0$ dyadic) be finite sets of parameters with radii in $[L,2L)$, almost all empty, whose union is separated and which satisfy
$$\#(\mathcal S_L\cap\mathsf B)\le2uh\quad\text{for every ball }\mathsf B\subset\mathbb R^4\text{ of radius }h\in[1,L]\text{ that meets }\mathcal S_L.\tag{6.1}$$
Let $U\ge\max(2,2u)$, let $X_1\le\dots\le X_k$ be powers of two with $X_1\ge U^{B_*}$, let $L_0\ge X_k^{B_*}$, and $M=\sum_LL^2\#\mathcal S_L$. Then there are $x_*\in\mathbb R^4$ and subsets $\mathcal S_L'\subset\mathcal S_L$ with
$$\sum_LL^2\#(\mathcal S_L\setminus\mathcal S_L')\le U^{-1}M\tag{6.2}$$
such that for every $i\le k$ and all amplitudes $h_P$, $P\in\mathcal P':=\bigcup_L\mathcal S_L'$, with $\rho$-support in $[c_0,C_0]$ and $B_J(X_i^{1/4},h_P)\le1$, there are $\tilde g_P\in L^2(d\rho\,d\omega)$ with
$$\sum_{P\in\mathcal P'}\big\|F_P[h_P]-\mathcal R\tilde g_P\big\|_{L^1(\mathbb R^3)}\le U^{-1}M,\tag{6.3}$$
$$\Big\|\sum_{P\in\mathcal P'}\tilde g_P\Big\|^2\le C\Big(M+\sum_L\sum_{Q\in\mathfrak G_{x_*}(X_i)}\Big\|\sum_{P\in Q\cap\mathcal S_L'}g_P[h_P]\Big\|^2\Big).\tag{6.4}$$
$C$ depends only on $\chi,c_0,C_0$ and the parameters of 3.2 (not on $k$).

*Proof.* If $B_*$ is large, then $X_1\ge2^{B_*}$ exceeds $H_*$ and any given constant (also one depending on $k$), and $X_1$ exceeds any given fixed power of $U$. Note $r<2L$ on $\mathcal S_L$, so $\sum_{\mathcal P'}r^2\le4M$.

**6.1 Groups and classes.** Let $L_0=2^{n_0}$ and $n_{l+1}=\lceil(1+\frac\tau2)n_l\rceil$. The $l$-th *group* $\mathcal G$ is the set of all $P\in\bigcup\mathcal S_L$ with $2^{n_l}\le r<2^{n_{l+1}}=:T$; it is a union of sets $\mathcal S_L$, and since $n_0$ is large
$$T^{1-\tau}\le r<T\qquad(P\in\mathcal G).\tag{6.5}$$
Let $\mathsf k$ be an integer with $(1+\frac\tau2)^{\mathsf k-1}\ge8$, and divide the groups into $\mathsf k$ *classes* according to $l$ modulo $\mathsf k$. If $\mathcal G$ has the upper end $T$, then $r'\ge T^8$ for all $P'$ in later groups of the same class. The numbers $T$ of different groups are different powers of two $>L_0$.

**6.2 Ladders.** Let $X\ge H_*$, $T\ge X^{20}$ be powers of two. *There are powers of two $X=H_0<H_1<\dots<H_m=T$ with*
$$H_j^{1-2\gamma}\le H_{j-1}\le H_j^{1-\gamma/2}\qquad(1\le j\le m).\tag{6.6}$$
Let $\Lambda=\log\frac{\log T}{\log X}\ge\log20$, $m=\lceil\Lambda/\gamma\rceil$ and $H_j=2^{\lceil e^{j\Lambda/m}\log_2X\rceil}$ for $0<j<m$. As $\Lambda/m\in[0.99\gamma,\gamma]$ and $\log_2X$ is large, $\frac{\log H_j}{\log H_{j-1}}\in[1+0.9\gamma,1+1.2\gamma]$, which implies (6.6). We fix such a ladder for every pair $(X,T)$. By (6.6) $\log H_j\ge(1+\frac\gamma2)^j\log X$. Hence for every constant $C'$ and every $c>0$, if $X$ is large in terms of $C',c$,
$$C'^{\,j}\le H_j^{0.01},\qquad\sum_{l\le j}\log H_l\le\frac2\gamma\log H_j,\qquad\sum_{j\ge0}H_j^{-c}\le2X^{-c}.\tag{6.7}$$

**6.3 Choice of $x_*$.** Let $\Lambda_0$ be the largest number $T$ of a nonempty group and let $x_*$ be uniformly distributed in $[0,\Lambda_0)^4$. Let $P$ belong to a group with upper end $T$. Call $P$ *bad* if for some $i\le k$ and some $0\le j<m$, where $H_0<\dots<H_m$ is the ladder from $X_i$ to $T$, the distance of $P$ from the boundary of the cube of $\mathfrak G_{x_*}(H_j)$ which contains $P$ is at most $H_j^{1-\gamma}$. By (6.7) the probability of this is at most $\sum_{i,j}8H_j^{-\gamma}\le16kX_1^{-\gamma}\le U^{-1}$, if $B_*$ is large. So for a suitable $x_*$ the sets $\mathcal S_L'$ of the points of $\mathcal S_L$ that are not bad satisfy (6.2). Fix this $x_*$ and write $\mathfrak G(H)$ for $\mathfrak G_{x_*}(H)$.
*Consequence:* two points of $\mathcal P'\cap\mathcal G$ in one cube of $\mathfrak G(H_j)$ but in different cubes of $\mathfrak G(H_{j-1})$, $1\le j\le m$, have distance at least $H_{j-1}^{1-\gamma}\ge H_j^{(1-2\gamma)(1-\gamma)}\ge H_j^{1-4\gamma}$.

From now on $i$ is fixed, $X=X_i$, and $h_P$ are given amplitudes as in the proposition. Fix a group $\mathcal G$ with upper end $T$ and its ladder from $X$; write $A_j=A_{H_j}$, $K_j=K_{H_j}$ for $1\le j\le m$ and $A_0=X^{1/4}$. For $Q\in\mathfrak G(H_j)$ let $\mathcal X_Q=\mathcal P'\cap\mathcal G\cap Q$. By (6.5), $A_j^2\le A_m^2=T^{1-\tau}\le r$ for all $P\in\mathcal G$.

**6.4 Density.** *For $1\le j\le m$ and $Q\in\mathfrak G(H_j)$ the set $\mathcal X_Q$ satisfies (4.1) with $H=H_j$.*
Let $j<m$. By (6.6) $20H_j\le20T^{1-\gamma/2}\le\frac12T^{1-\tau}\le\frac r2$ on $\mathcal G$. So $\mathcal X_Q$ meets at most two of the sets $\mathcal S_L$, for these $L\ge20H_j$, and by (6.1) a ball of radius $h\le20H_j$ contains at most $4uh\le H_j^\eta h$ points of $\mathcal X_Q$. Moreover the radii in $\mathcal X_Q$ differ at most by a factor 2.
Let $j=m$, $1\le h\le20T$. If $h\le L$, a ball of radius $h$ contains at most $2uh$ points of $\mathcal S_L$. If $h>L$, the part $\{L\le r<2L\}$ of the ball is covered by $C(h/L)^3$ balls of radius $L$, which contain at most $C(h/L)^3uL\le CuhT^{2\tau}$ points of $\mathcal S_L$. There are at most $2+\tau\log_2T$ numbers $L$ in question. So the ball contains at most $CuT^{2\tau}(\log T)h\le T^\eta h$ points of $\mathcal X_Q$.
In particular $\#\mathcal X_Q\le H_j^{1+\eta}$.

**6.5 Marked directions.** This concerns the top level $j=m$ only. Let $Q\in\mathfrak G(T)$, $\mathcal X_Q\ne\emptyset$, with centre $P_*=(y_*,r_*)$. The *list* of $Q$ consists of all $P'=(y',r')\in\mathcal P'$ in later groups of the class of $\mathcal G$ with $\big||y_*-y'|-r'\big|\le20T$; $\mathsf m_Q$ is its length. For $P'$ in the list put
$$\omega_{P'}=\frac{y_*-y'}{|y_*-y'|},\qquad s_{P'}=r'-|y_*-y'|+\langle y_*,\omega_{P'}\rangle .$$
A pair $(P,\theta)\in\mathcal X_Q\times\Theta_{A_m}$ is *marked* if for some $P'$ in the list $|\theta-\omega_{P'}|\le\frac{10}{A_m}$ and $|\pi_{\omega_{P'}}(P)-s_{P'}|\le T^{1/16}$. Let $\Omega_\theta^1(Q)$ be the union of the cubes $10\mathfrak q$ over all tiles $\mathfrak q$ (of side $K_m^2$) which contain $u_{P,\theta}$ for some marked $(P,\theta)$.

*Claim: if $P\in\mathcal X_Q$ and $\mathrm{dist}(u_{P,\theta},\Omega_\theta^1(Q))\le K_m^2$, then (4.4) holds for $(P,\theta)$, $H=T$ and some $(\omega_{P'},s_{P'})$ of the list.* There is a marked $(P_1,\theta)$ with $|u_{P,\theta}-u_{P_1,\theta}|\le CK_m^2$; let $P'$ be an element of the list that marks it, $\omega'=\omega_{P'}$, and $P-P_1=(z,t)$. Then $|\pi_\theta(P-P_1)|\le CK_m^2$, $|z^\theta|\le CA_mK_m^2$, and
$$\pi_{\omega'}(P-P_1)=\pi_\theta(P-P_1)-(1-\langle\omega',\theta\rangle)\langle z,\theta\rangle+\langle z^\theta,\omega'^{\,\theta}\rangle=O\big(K_m^2+A_m^{-2}T+K_m^2\big)=O(T^{2\kappa}+T^\tau).$$
So $|\pi_{\omega'}(P)-s_{P'}|\le T^{1/10}$. By Lemma 4.3, applied to $\mathcal X_Q$ and the list,
$$\sum_{P\in\mathcal X_Q}\#\{\theta:\mathrm{dist}(u_{P,\theta},\Omega_\theta^1(Q))\le K_m^2\}\le T^{-1/2000}A_m^2\big(\#\mathcal X_Q+\mathsf m_Q\big).\tag{6.8}$$

**6.6 The chain.** For $1\le j\le m$ and $Q\in\mathfrak G(H_j)$ with $\mathcal X_Q\ne\emptyset$ let $\mathcal D_Q$ be the operator of 5.1 for $Q$ ($H=H_j$) and the following sets: the blocks of $\mathcal X_Q$ are the nonempty sets $\mathcal X_{Q'}$, $Q'\in\mathfrak G(H_{j-1})$, $Q'\subset Q$; $\Omega_\theta=\Omega_\theta^0$ (Section 5.2) if $j<m$, and $\Omega_\theta=\Omega_\theta^0\cup\Omega_\theta^1(Q)$ if $j=m$. Put $h_P^{(0)}=h_P$, and define $h_P^{(j)}$ for $P\in\mathcal X_Q$, $Q\in\mathfrak G(H_j)$, by $g_P[h_P^{(j)}]=\mathcal D_Qg_P[h_P^{(j-1)}]$. *Claim: for $0\le j\le m$*
$$\|h_P^{(j)}\|_\infty\le3,\qquad B_{N_*}(A_j,h_P^{(j)})\le C,\qquad S_J(A_j,h_P^{(j)})\le H_j^{1/10},\tag{6.9}$$
*with $C$ independent of $j$, and the $X^{-\kappa}$-neighbourhood of the $\rho$-support of $h_P^{(j)}$ lies in $I^+$.*

For $j=0$ this is the hypothesis. Let it hold up to $j-1$. Since $A_{j-1}\le A_j/2$, $S_J(A_j,h_P^{(j-1)})\le S_J(A_{j-1},h_P^{(j-1)})\le H_j^{1/10}$, and Lemma 5.1 applies in $Q$. The supports grow by at most $\sum_jH_j^{-\kappa}\le2X^{-\kappa}$. Iterating Lemma 5.1(ii), with (6.7) and $4\tau J/\gamma\le0.04$,
$$S_J(A_j,h_P^{(j)})\le C'^{\,j}\Big(\prod_{l\le j}H_l\Big)^{2\tau J}S_J(A_0,h_P)\le C\,H_j^{0.01+0.04}\le H_j^{1/10}.$$
By Lemma 5.1(i) $h_P^{(j)}=m_jh_P^{(j-1)}+e_j$ (the index $P$ is omitted) with $0\le m_j\le1$, so $1+\|h_P^{(j)}\|_\infty\le(1+H_j^{-\kappa/2})(1+\|h_P^{(j-1)}\|_\infty)$ and $1+\|h_P^{(j)}\|_\infty\le2\prod_l(1+H_l^{-\kappa/2})\le3$. Finally
$$h_P^{(j)}=h_P\prod_{l\le j}m_l+\sum_{l\le j}e_l\prod_{l<l'\le j}m_{l'} .$$
In a derivative $\partial_\omega^\alpha$ of a product of functions $m_l$ at most $|\alpha|$ factors are differentiated, the others lie in $[0,1]$; so it is at most $C_\alpha\big(\sum_{l\le j}A_l\big)^{|\alpha|}\le C_\alpha(2A_j)^{|\alpha|}$. Hence $B_{N_*}(A_j,h_P^{(j)})\le C+C\sum_lB_{N_*}(A_l,e_l)\le C+C\sum_lH_l^{-\kappa/2}\le C$. This proves (6.9).

Put $\tilde h_P=h_P^{(m)}$ and $\tilde g_P=g_P[\tilde h_P]$. Since $A_m\le\sqrt r$,
$$B_{N_*}(\sqrt r,\tilde h_P)\le C.\tag{6.10}$$

**6.7 Proof of (6.3).** Let $1\le j<m$, $Q\in\mathfrak G(H_j)$. By Lemma 5.1(iv), (6.9), Lemma 5.3 (its hypotheses hold by Sections 6.3 and 6.4) and since the radii in $\mathcal X_Q$ are comparable,
$$\sum_{P\in\mathcal X_Q}\|F_P[h_P^{(j-1)}]-F_P[h_P^{(j)}]\|_1\le C\max_{\mathcal X_Q}r^2\,\big(H_j^{-\kappa/2}+H_j^{-1/100}\big)\#\mathcal X_Q\le CH_j^{-\kappa/2}\sum_{P\in\mathcal X_Q}r^2 .$$
For $j=m$ we have $r^2\le T^2\le T^{2\tau}\min_{\mathcal G}r^2$, and with (6.8)
$$\sum_{P\in\mathcal X_Q}\|F_P[h_P^{(m-1)}]-F_P[h_P^{(m)}]\|_1\le CT^{-\kappa/2+2\tau}\sum_{P\in\mathcal X_Q}r^2+CT^{-1/2000}\,T^2\big(\#\mathcal X_Q+\mathsf m_Q\big).$$
*The lists.* A given $P'=(y',r')$ is in the list of at most $C(r'/T)^2$ cubes $Q\in\mathfrak G(T)$ with $\mathcal X_Q\neq\emptyset$: at most two layers of cubes in the direction of $r$ meet $\{0<r<T\}$, and $y_*$ lies in an annulus of volume $\le Cr'^2T$. So $T^2\sum_Q\mathsf m_Q\le C\sum_{P'}r'^2\le CM$. Summing over $Q$ and $j$ (with (6.7)), the total $L^1$ cost of the group is at most $CX^{-\kappa/4}\sum_{P\in\mathcal G}r^2+CT^{-1/4000}M$. The sum over the groups is $\le C(X^{-\kappa/4}+L_0^{-1/4000})M\le U^{-1}M$, if $B_*$ is large. This is (6.3).

**6.8 One cube of side $T$.** Let $a_j=\sum_{Q\in\mathfrak G(H_j)}\|\sum_{P\in\mathcal X_Q}g_P[h_P^{(j)}]\|^2$. Lemma 5.2 in every $Q\in\mathfrak G(H_j)$ gives $a_j\le(1+H_j^{-1})a_{j-1}+H_j^{-1}\sum_{P\in\mathcal G}r^2$. As $\prod_j(1+H_j^{-1})\le2$ and $\sum_jH_j^{-1}\le1$,
$$\sum_{Q\in\mathfrak G(T)}\Big\|\sum_{P\in\mathcal X_Q}\tilde g_P\Big\|^2=a_m\le2a_0+2\sum_{P\in\mathcal G}r^2,\qquad a_0\le2\sum_{L}\sum_{Q\in\mathfrak G(X)}\Big\|\sum_{P\in Q\cap\mathcal S_L'}g_P[h_P]\Big\|^2,\tag{6.11}$$
the last sum over the $L$ with $\mathcal S_L\subset\mathcal G$; note that a cube of side $X\le L_0/20$ meets at most two $\mathcal S_L$.

**6.9 One group.** Divide the cubes $Q\in\mathfrak G(T)$ with $\mathcal X_Q\ne\emptyset$ into $2\cdot64^3$ colours: the layer in $r$, and the position in the directions of $y$ modulo 64. Let $P,P'\in\mathcal P'\cap\mathcal G$ be in different cubes of one colour. Then $\mathsf d=|y-y'|\ge50T$, $|r-r'|\le T$, and by (6.10) and Lemma 3.2(a) with $n=40$, $|\langle\tilde g_P,\tilde g_{P'}\rangle|\le CT^2(T^{1/2}/\mathsf d)^{40}$. There are at most $C(\mathsf d_0/T)^3T^{1+\eta}$ points $P'$ with $\mathsf d\le2\mathsf d_0$, $\mathsf{d}_0\ge T$. So $\sum_{P'}|\langle\tilde g_P,\tilde g_{P'}\rangle|\le CT^{2+1+\eta-20}\le r^2$. By the Cauchy–Schwarz inequality for the colours
$$\Big\|\sum_{P\in\mathcal P'\cap\mathcal G}\tilde g_P\Big\|^2\le C\sum_{Q\in\mathfrak G(T)}\Big\|\sum_{P\in\mathcal X_Q}\tilde g_P\Big\|^2+C\sum_{P\in\mathcal G}r^2.\tag{6.12}$$

**6.10 Different groups of one class.** Let $\mathcal G$ have the upper end $T$ and let $P'=(y',r')\in\mathcal P'$ belong to a later group of the same class, so $r'\ge T^8$. We show
$$\sum_{P\in\mathcal P'\cap\mathcal G}|\langle\tilde g_P,\tilde g_{P'}\rangle|\le CT^{-1}r'^2.\tag{6.13}$$
Let $P=(y,r)\in\mathcal X_Q$, $Q\in\mathfrak G(T)$ with centre $(y_*,r_*)$, $\mathsf d=|y-y'|$, $\Delta=r'-r-\mathsf d$. (6.10) holds for $P$ and $P'$.

*(α) $\frac{r'}2\le\mathsf d\le2r'$. Then $|\langle\tilde g_P,\tilde g_{P'}\rangle|\le CrT^{-20}$, and $\le Cr(1+|\Delta|)^{-400}$.* The second bound is Lemma 3.2(b). It implies the first one if $|\Delta|\ge T^{1/20}$. Let $|\Delta|\le T^{1/20}$. Then $\big||y_*-y'|-r'\big|\le|y-y_*|+|\mathsf d-r'|\le20T$, so $P'$ is in the list of $Q$; let $\omega'=\omega_{P'}$, $s'=s_{P'}$. As $\mathsf d=|y_*-y'|+\langle\omega',y-y_*\rangle+O(T^2/r')$,
$$\pi_{\omega'}(P)-s'=r+\langle y-y_*,\omega'\rangle+|y_*-y'|-r'=-\Delta+O(T^{-6}),\qquad\text{so }|\pi_{\omega'}(P)-s'|\le T^{1/16}.$$
Let $\omega_*=\frac{y-y'}{\mathsf d}$; then $|\omega_*-\omega'|\le CT/r'\le CT^{-7}$. If $|\omega-\omega_*|\le2T\mathsf d^{-1/2}\le3T^{-3}$ and $\lambda_\theta(\omega)\ne0$ ($\theta\in\Theta_{A_m}$), then $|\theta-\omega'|\le\frac2{A_m}+4T^{-3}\le\frac{10}{A_m}$. So $(P,\theta)$ is marked, the tile $\mathfrak q\ni u_{P,\theta}$ has $10\mathfrak q\subset\Omega_\theta^1(Q)$ and $\mathsf B(u_{P,\theta},2K_m^2)\subset\Omega_\theta$. By Lemma 5.1(iii) $|\tilde h_P(\rho,\omega)|\le4T^{-50}$ for all these $\omega$, and Lemma 3.2(c) gives the first bound.

*(β) $\mathsf d<\frac{r'}2$ or $\mathsf d>2r'$.* Then the hypothesis of Lemma 3.2(a) holds, and $|\langle\tilde g_P,\tilde g_{P'}\rangle|\le CTr'(\sqrt{r'}/(r'+\mathsf d))^{40}$.

*Summation.* By Section 6.4, $\#\mathcal X_Q\le T^{1+\eta}$. The points of case (α) with $|\mathsf d-r'|\le4T$ lie in $\le C(r'/T)^2$ cubes and contribute $\le C(r'/T)^2T^{1+\eta}T^{-19}$. Those with $2^nT<|\mathsf d-r'|\le2^{n+1}T$, $n\ge2$, lie in $\le C2^n(r'/T)^2$ cubes and have $|\Delta|\ge2^{n-1}T$; they contribute $\le C2^n(r'/T)^2T^{2+\eta}(2^{n-1}T)^{-400}$. The points of case (β) with $r'+\mathsf d\in[2^nr',2^{n+1}r')$, $n\ge0$, lie in $\le C(2^nr'/T)^3$ cubes; they contribute $\le C(2^nr'/T)^3T^{2+\eta}r'(2^n\sqrt{r'})^{-40}\le C2^{-n}r'^{-10}$. The sum is $\le CT^{-1}r'^2$.

**6.11 End of the proof.** For one class, (6.13), summed over the groups before that of $P'$ (different powers of two $T$) and over $P'$, bounds the sum of all scalar products between different groups by $C\sum_{P'\in\mathcal P'}r'^2\le CM$. With (6.12), (6.11) and the Cauchy–Schwarz inequality for the $\mathsf k$ classes (a constant number) we get (6.4). $\square$

*Remarks.* (1) No property of the coefficients is used except the bound for $h_P$. (2) The exponent $q$ of the local estimates does not occur in Sections 3–6. (3) For $d\ge4$ (with parameters depending on $d$) the same proof works with trivial versions of Lemmas 4.2, 4.3: there are about $A^{d-1}\ge H^{1.4}$ directions, a point has at most $H^{1+\eta}$ partners, and a pair $P,P'$ determines $\theta$ up to a small power of $H$ possibilities. For $d=2$ the count with four contacts is not available; nothing is claimed.

## 7. Level sets and the discrete inequality for $d=3$

Let $q>2$ be an exponent for which (L$_q$) and (S$_q$) hold for $d=3$; $p_\sharp=q'$, $\varsigma=\frac1{q-2}$. By (B1) one can take $q=4$, $p_\sharp=\frac43$, and under (LS)$_3$, (RS)$_3$ also $q=3$, $p_\sharp=\frac32$.

**Data.** As in [cB, Section 8] with $d=3$, but *without* the assumption of a product structure: $\mathcal P\subset\mathbb R^3\times[1,\infty)$ is finite and separated, $\mathsf b:\mathcal P\to(0,\infty)$, $|c_P|\le\mathsf b(P)$. The sets $E_L^j,\widetilde E_L^j$, the numbers $W_L^j$, $M^j$ ($j\in\mathbb Z$), $\mathrm{dens}(P)$ and the sets $\mathcal S_L^{j,u}$ are defined there without reference to a structure, and (8.1)–(8.3) of [cB] hold.

**Proposition 7.1.** Let $0<\delta<1$, $j\in\mathbb Z$, $u\ge1$ dyadic, $|a_P|\le1$, $G=\sum_L\sum_{P\in\mathcal S_L^{j,u}}a_PF_P^{\rm B}$, $M=M^j$, $\Lambda=(2u)^{1/p_\sharp}$. Then
$$|\{|G|\ge\lambda\}|\le C_\delta M\,u^{-1+\delta}(1+\lambda^{-1})\ \ (0<\lambda<\Lambda),\qquad|\{|G|\ge\lambda\}|\le C_\delta M\lambda^{-p_\sharp(1-\delta)}\ \ (\lambda\ge\Lambda).$$

*Proof.* The case $\lambda<\Lambda$ is proved in [cB, Prop. 8.1, "Small $\lambda$"] without any structure. Let $\lambda\ge\Lambda$, let $U$ be the least dyadic number $\ge\lambda^{p_\sharp}$ and $E=\lambda^{2-p_\sharp}$. As in [cB], $2u\le\lambda^{p_\sharp}\le U<2\lambda^{p_\sharp}$, $U\ge2$, $1\le E\le U$ and
$$\lambda^{-1}E^{-\varsigma}=\lambda^{-p_\sharp}=\lambda^{-2}E,\qquad\lambda^{-1}U^{-1}\le\lambda^{-p_\sharp}.\tag{7.1}$$

*Parameters, in this order.* $\delta'=\delta/4$; $k$ with $\varsigma(2/q)^k\le\delta'$; an integer $B\ge\max(4,B_*(k))$ with $B_*(k)$ from Proposition 6.1; the scales $D_i,X_i,Z_i$, $1\le i\le k$, of [cB, Prop. 5.1] for $\delta',k,B$. They are powers of two, $X_i=K_d(UD_i)^B$, so $X_1\ge U^{B_*(k)}$, $D_i\le X_i^{1/4}$, $X_1\le\dots\le X_k$, and $Z_k\le CU^\Gamma$. Let $C_3$ be the constant of [cA, Lemma 2.4] and $L_0$ a power of two with $L_0\ge X_k^{B_*(k)}$, $L_0\ge(C_kZ_k)^{C_3}$, $L_0\ge U^{2\varsigma+2}$ and $L_0\le U^{\Gamma'}$; $C_k$ and $\Gamma'$ depend only on $q,k,\delta$.

(a) *Radii below $L_0$.* [cB, Prop. 8.1, step (a)] uses only (S$_q$): this part of $G$ exceeds $\lambda/3$ in modulus on a set of measure $\le C_\delta U^{\delta'}\lambda^{-p_\sharp}M$.

(b) *Half-waves.* Let $\mathcal S_L=\mathcal S_L^{j,u}$. By (3.3) the part of $G$ with $L\ge L_0$ is $i(G_1-\overline{G_2})$, $G_1=\sum_{L\ge L_0}\sum_{P\in\mathcal S_L}a_PF_P[\chi]$, $G_2=\sum_{L\ge L_0}\sum_{P\in\mathcal S_L}\bar a_PF_P[\bar\chi]$. It suffices to estimate $|\{|G_1|\ge\lambda/3\}|$.

(c) *Exceptional points.* (6.1) for the sets $\mathcal S_L$, $L\ge L_0$, is (8.1) of [cB], and $\sum_LL^2\#\mathcal S_L\le M$. Proposition 6.1 gives $x_*$ and $\mathcal S_L'$. By (6.2) and Lemma 3.1(a) the points of $\mathcal S_L\setminus\mathcal S_L'$ contribute to $G_1$ a function of $L^1$ norm $\le CU^{-1}M$.

(d) *Masks.* For $L\ge L_0$ apply [cB, Prop. 5.1] to the separated set $\mathcal S_L'+x_*$, the coefficients $a_P'=a_Pr_P/(2L)$ and the profile $\phi$ with $\hat\phi=\chi$. For $P\in\mathcal S_L'$ let $\mathbf b_i(P,\omega)$ be the function $\mathbf b_i$ of that proposition at the point $P+x_*$; $\mathbf b_0=1$, $0\le\mathbf b_i\le1$, $|\partial_\omega^\alpha\mathbf b_i|\le C_{\alpha,k}D_i^{|\alpha|}$. For a cube $Q$ and a function $\mathbf a(P,\omega)$ put
$$\mathsf H_{L,Q}[\mathbf a](\omega,t)=\sum_{P\in Q\cap\mathcal S_L'}a_P'\,\mathbf a(P,\omega)\,\phi(t-\pi_\omega(P)).$$
Since $\pi_\omega(P+x_*)=\pi_\omega(P)+\pi_\omega(x_*)$, a translation in $t$ for each $\omega$ turns (5.1), (5.2) of [cB] into
$$\sum_{Q\in\mathfrak G_{x_*}(Z_k)}\|\mathsf H_{L,Q}[\mathbf b_k]\|_{L^1(S\times\mathbb R)}\le CU^{\delta'}\mu_k\#\mathcal S_L,\qquad\sum_{Q\in\mathfrak G_{x_*}(X_i)}\|\mathsf H_{L,Q}[\mathbf b_{i-1}-\mathbf b_i]\|_{L^2(S\times\mathbb R)}^2\le CU^{\delta'}E\,\#\mathcal S_L,\tag{7.2}$$
$1\le i\le k$, $\mu_k=E^{-\varsigma}E^{\varsigma(2/q)^k}\le E^{-\varsigma}U^{\delta'}$. The Fourier transform of $\mathsf H_{L,Q}[\mathbf a]$ in $t$ is $\chi(\rho)\sum a_P'\mathbf a(P,\omega)e(-\rho\pi_\omega(P))$. So
$$\sum_{P\in Q\cap\mathcal S_L'}g_P[a_P\chi\,\mathbf a(P,\cdot)]=2L\,\mathcal F_t\mathsf H_{L,Q}[\mathbf a],\qquad\Big\|\sum_{P\in Q\cap\mathcal S_L'}g_P[a_P\chi\,\mathbf a(P,\cdot)]\Big\|^2=4L^2\|\mathsf H_{L,Q}[\mathbf a]\|_{L^2}^2.\tag{7.3}$$
Write $1=\mathbf b_k+\sum_{i=1}^k(\mathbf b_{i-1}-\mathbf b_i)$.

(e) *The part with $\mathbf b_k$.* Apply [cA, Lemma 2.4] ($s=1$, $Z=C_kZ_k$, $P_0\in Q\cap\mathcal S_L'$) to $\mathsf H_{L,Q}[\mathbf b_k]$, $Q\in\mathfrak G_{x_*}(Z_k)$; its hypotheses hold because $\mathrm{diam}\,Q\le2Z_k$, $D_k\le Z_k$, $L\ge(C_kZ_k)^{C_3}$. By (7.3), (7.2)
$$\Big\|\sum_{L\ge L_0}\sum_{P\in\mathcal S_L'}a_PF_P[\chi\,\mathbf b_k(P,\cdot)]\Big\|_1\le C\sum_{L\ge L_0}L^2\big(U^{\delta'}\mu_k+L_0^{-1/2}\big)\#\mathcal S_L\le C\big(U^{2\delta'}E^{-\varsigma}+U^{-1}\big)M .$$

(f) *The parts with $\mathbf b_{i-1}-\mathbf b_i$.* Let $h_P=c_k\,a_P\,\chi(\rho)(\mathbf b_{i-1}-\mathbf b_i)(P,\omega)$ with a small $c_k>0$ such that $B_J(D_i,h_P)\le1$; then $B_J(X_i^{1/4},h_P)\le1$. By Proposition 6.1, (7.3) and (7.2)
$$\sum_{L\ge L_0}\sum_{P\in\mathcal S_L'}F_P[h_P]=\mathcal R\Big(\sum_P\tilde g_P\Big)+\mathcal E_i,\qquad\|\mathcal E_i\|_1\le U^{-1}M,\qquad\Big\|\sum_P\tilde g_P\Big\|^2\le C\Big(M+\sum_{L\ge L_0}L^2U^{\delta'}E\,\#\mathcal S_L\Big)\le CU^{\delta'}EM .$$

(g) *Chebyshev.* The $L^1$ parts in (c), (e), (f) contribute at most $C\lambda^{-1}(U^{2\delta'}E^{-\varsigma}+U^{-1})M$, the $L^2$ parts at most $C\lambda^{-2}U^{\delta'}EM$. By (7.1) and (a) $|\{|G|\ge\lambda\}|\le C_\delta U^{2\delta'}\lambda^{-p_\sharp}M\le C_\delta\lambda^{-p_\sharp(1-2\delta')}M$. $\square$

**Theorem 7.2 (discrete inequality, $d=3$, arbitrary coefficients).** Let $1<p<p_\sharp$. There are $\varkappa>0$ and $C$, depending on $p,q,\chi$, such that for all data as above and every $u_0\ge1$ with $\mathrm{dens}(P)\ge u_0$ on $\mathcal P$
$$\Big\|\sum_{P\in\mathcal P}c_PF_P^{\rm B}\Big\|_{L^p(\mathbb R^3)}\le Cu_0^{-\varkappa}\Big(\sum_{P=(y,r)\in\mathcal P}\mathsf b(P)^pr^2\Big)^{1/p}.$$
In particular ($u_0=1$, $\mathsf b=|c|$) $\|\sum c_PF_P^{\rm B}\|_p^p\le C\sum|c_P|^pr^2$ for every finite separated set and all $c_P\in\mathbb C$.

*Proof.* The proof of [cB, Theorem 8.2] uses only the assertion of Prop. 8.1 and (8.3). $\square$

The same holds for the packets $F_P[\chi]$ of [cA]: for small $\lambda$ use [cA, Lemma 2.2] instead of [cB, Lemma 6.1(a)]; for large $\lambda$ and $L\ge L_0$ this is contained in the proof, and for $L<L_0$ one uses [cA, Lemma 3.3] if $q=4$, and Step 6 in the proof of [cB, Prop. 4.1] (which treats the two half-waves separately) in general.

## 8. Proof of Theorem D3

Let $p_\sharp$ be as in Section 7.

**8.1 Continuous parameters.** With Theorem 7.2 in place of [cB, Theorem 8.2] the following results of [cB] hold for $d=3$ *without* the product assumption, with the same proofs.

* *[cB, Cor. 8.3].* Let $\mathsf b\ge0$ on $Y\times\mathcal R$ be constant on $Y\cap W$ for each $r$ and each $W\in\mathscr W^\ell$. The proof consists of the lower bound $\mathrm{dens}\ge c2^{2\ell}$ (at least $c2^{3\ell}$ points of $Y\cap W$ lie in a ball of radius $2^\ell\le L$ which contains the given point), Theorem 8.2, and an exhaustion of $Y\times\mathcal R$ by finite unions of blocks $(Y\cap W)\times\{r\}$.
* *[cB, Prop. 9.1].* For $\ell\ge0$, $\psi\in\Psi_0$, and every bounded measurable $h$ with bounded support in $\{r\ge2^\ell\}$: $\|\mathcal T^\psi h\|_p\le C2^{-\varepsilon\ell}\mathcal N_\ell(h)$ and $\|\mathcal T^\psi h\|_p\le C\mathcal N(h)$; moreover (9.1): $\|\mathcal T^{\check\chi_k}h\|_p\le C2^{-3k/p'}\mathcal N(h)$ for all $k\in\mathbb Z$. Step 1 applies Cor. 8.3 for fixed $(\varpi,\tau)$ with the coefficients $h$ and $\mathsf b=\sup_W|h(\cdot,r)|$ or $\mathsf b=|h|$; Steps 2 and 3 are a scaling and a summation.

**8.2 Part (a).** Let $\psi$ be a radial Schwartz function with $\partial^\alpha\hat\psi(0)=0$ for $|\alpha|<3$. For $p=1$ use $\|\psi*\sigma_r\|_1\le Cr^2$. Let $1<p<p_\sharp$ $(\le\frac32)$. First let $h$ be bounded with bounded support in $\{r\ge1\}$. As in Step 3 of [cB, Prop. 9.1] write $\psi=\sum_{k\in\mathbb Z}\psi^{(k)}*\check\chi_k$, $\widehat{\psi^{(k)}}=\hat\psi\,\beta_0(2^{-k}|\cdot|)$. For $k\le0$ the function $\hat\psi(2^k\xi)\beta_0(|\xi|)$ and its derivatives are $O(2^{3k})$, for $k>0$ they are $O(2^{-10k})$; so $\|\psi^{(k)}\|_1\le C\min(2^{3k},2^{-10k})$. By (9.1)
$$\|\mathcal T^\psi h\|_p\le C\sum_k\min(2^{3k},2^{-10k})2^{-3k/p'}\mathcal N(h)\le C\,\mathcal N(h),$$
since $3-\frac3{p'}=\frac3p>0$. Now let $h$ be measurable with $\mathcal N(h)<\infty$. As $|\psi*\sigma_r(x)|\le C_N(1+||x|-r|)^{-N}$, Hölder's inequality gives for every $x$
$$\int_1^\infty\!\!\int|h(y,r)||\psi*\sigma_r(x-y)|dy\,dr\le C\mathcal N(h)\Big(\int_1^\infty r^{2-2p'/p}dr\Big)^{1/p'}<\infty,$$
because $2-\frac{2p'}p=4-2p'<-1$ for $p'>\frac52$. So the integral converges absolutely, and the inequality follows from the first case by dominated convergence and Fatou's lemma. $\square$

**8.3 Part (b).** The function $\psi=\psi_\circ*\psi_\circ$ of [HNS2] is radial, smooth with compact support, and $\hat\psi$ vanishes at 0 to high order. So by (a) Hypothesis $\mathrm{Sph}(p_1,3)$ of [HNS2] holds for all $1\le p_1<p_\sharp$. [HNS2, Corollary 1.3]: *if $d\ge2$, $p_1>1$ and $\mathrm{Sph}(p_1,d)$ holds, $1<p<p_1$ and $\lambda=d(\frac1p-\frac12)-\frac12$, then $f\mapsto\mathcal F^{-1}[\rho_\lambda\hat f]$ is bounded from $L^p(\mathbb R^{d+1})$ to $L^{p,\infty}(\mathbb R^{d+1})$.* For given $1<p<p_\sharp$ choose $p_1\in(p,p_\sharp)$; note $p_1<\frac{2d}{d+1}=\frac32$, as required in [HNS2, Theorem 1.1]. $\square$

**8.4 Part (c).** This is [cB, Section 12] with $d=3$. I checked where $d\ge4$ is used: only in the appeal to [cB, Prop. 9.1(a)] in the proof of Lemma 12.1, for the function $h(y,\varrho)=\mathbf 1_{[R/2,4R]}(\varrho)\int_R^{2R}\kappa_r(\varrho)G(y,r)dr$, which is not a product. By 8.1 this is now allowed. The other facts hold for $d=3$: the kernel bounds from (3.4) of [cB] with $s=1$, the exponents ($\alpha=1-\frac3q=\frac3p-2$, $q=p'$, and $\frac2p\ge1$), and the atomic decomposition for fixed $t$ (maximal functions, dyadic cubes). The range is $q=p'$, $1<p<p_\sharp$, that is $q>p_\sharp'$; $\alpha=3(\frac12-\frac1q)-\frac12=\sigma$. $\square$

**8.5 Conclusion.** With $q=4$ (unconditional) we have $p_\sharp=\frac43$, $p_\sharp'=4$: this is (a), (b), (c). With $q=3$, which is allowed if (LS)$_3$ and (RS)$_3$ hold, $p_\sharp=\frac32$, $p_\sharp'=3$: this is (d). **Theorem D3 is proved.** $\square$

## 9. Attempts to refute the statement

The following examples were tried before and during the proof. In the flat model (all parameters in a cluster much smaller than $\sqrt r$) the discrete inequality reads $\|\sum c_P\phi(t-\pi_\omega(P))\|_{L^p(S\times\mathbb R)}^p\le C\sum|c_P|^p$.

* **Light ray**, $P_n=(ne_1,n)$, $n\le N$. All spheres touch at one point. For directions at distance $2^{-\nu}$ from $-e_1$ blocks of $2^{2\nu}$ packets add up; $\|\cdot\|_p^p\sim N\sum_\nu2^{-\nu(4-2p)}$, bounded by $CN$ for $p<2$. Even the $L^2$ norm is harmless (Hilbert matrix).
* **Random walk along a light ray** (Proposition 2.1). The $L^2$ norm has a logarithmic loss, the $L^p$ norms, $p<2$, have none. In the proof, the directions within $H_j^{-1/2+}$ of $-e_1$ are contested at level $j$ and are deleted; this costs $H_j^{-1+}$ in $L^1$. After the deletion of $|\omega+e_1|\le X^{-1/2}$ the $L^2$ norm is bounded in $N$ (`deletion_test.txt`).
* **Circle and hyperbola** (Remark (3) in Section 4), $N\sim R$, and all $\sim R^2$ pairs between the two curves are light-like. In a positive proportion of all directions about $\sqrt R$ packets add up on a unit interval, so $\|\cdot\|_p^p\sim R^{p/2}\le R$ for $p\le2$. Each packet loses $\sqrt R$ of $R$ directions.
* **Tangent spheres.** (i) One large sphere of radius $r'$ and in each of the $(r'/T)^2$ cubes of side $T$ along it up to $T$ small spheres which touch it: each small packet loses one direction. (ii) One small sphere and $T$ large ones touching it from all directions: the small packet is lost completely, cost $T^2$, which is charged to the large spheres. Lemma 4.3 excludes intermediate configurations in which many small spheres are lost at the expense of few large ones.
* **Box with a plane wave**, $P\in\mathbb Z^4\cap[0,H)^4$ shifted by $r_0$, $c_P=e(\pi_{\omega_0}(P))$: $\|\cdot\|_p^p\sim(r_0H)^pH^3$ against $H^4r_0^2$; with $r_0\ge H$ this is bounded exactly for $p\le\frac32$. So the range in (d) is the natural limit, and there is no conflict.
* **Optimized coefficients.** For the second and the third example the ratio of the two sides was maximized over all complex coefficients by a monotone ascent (`power_method.txt`).

Largest ratio found, $N\le256$ for the random walk ($N=16,64,256$) and $R=4,12,36$ for circle and hyperbola:

| $p$ | one packet | random walk | circle and hyperbola |
|---|---|---|---|
| 1.3 | 6.37 | 6.35, 6.34, 6.35 | 6.37, 6.31, 6.36 |
| 1.45 | 4.77 | 4.74, 4.75, 4.71 | 4.77, 4.73, 4.75 |
| 2 | 2.49 | 2.68, 2.71, 2.79 | 2.75, 2.75, 2.81 |

  For $p<\frac32$ the maximum stays at the value of a single packet (up to the error of the quadrature); for $p=2$ it grows slowly for the random walk, as Section 2 predicts.

No contradiction was found. All numerical results are illustrations and are not used in the proofs.

## 10. Remarks

**What an auditor should check first.**
1. Lemma 4.2, Step 3: four light-like contacts in general position determine $P$ up to two small balls; here the sizes of all error terms matter. In Step 1 and Step 2 only the map $\theta\mapsto P'(P,\theta)$ for fixed $P$ is used.
2. Lemma 5.2: the constant $1+\frac1H$. The point is that on each tile at most one block survives and that the *same* operator $\mathcal D_Q$ acts on all $P\in\mathcal X_Q$.
3. (6.9): the bounds for the amplitudes are uniform in the number of steps. Only the high Sobolev norm $S_J$ grows, and it enters with the small power $\mu=(N_*+4)/J$ in (5.8).
4. Section 6.3: the translation $x_*$ is chosen before the masks are constructed; [cB, Prop. 5.1] is then applied to the translated sets.
5. Section 6.10: only the amplitude of the *smaller* sphere is removed near a contact. That it is really removed uses the marks of the pair itself.
6. The order of the choices in Section 7: $\delta\to k\to B\to L_0$.

**Wording of the statement.** No correction is needed. In (a) the double integral converges absolutely for every $x$ if $1\le p<\frac32$. In (b) and (c) the operators are defined on Schwartz functions first. In (d) only the implication is proved; (LS)$_3$ and (RS)$_3$ were not examined.

**What is not claimed.** Nothing for $p\ge\frac43$ ($q\le4$) without (LS)$_3$, (RS)$_3$; nothing for $p\ge\frac32$, where (a) fails (it would imply the inequality for products, which fails by [cB, Section 14]); nothing for $d=2$.

## 11. Literature verdict

Three queries, December 22, 2026, 01:36–01:37 Pacific time, after the proofs had been saved; a first search on the same circle of questions had been made for `blind_reconstruction_A.md` between 00:12 and 00:23. No text from this repository appeared.

* *N160, $\mathrm{Sph}(p,d)$.* Known: $d\ge4$, $1\le p<\frac{2(d-1)}{d+1}$ [HNS2, Theorem 0.1]. For $d=3$ I found nothing, neither refereed nor unrefereed, for arbitrary $h$. For products $h(y,r)=f(y)k(r)$ in one annulus and $d\ge3$ there is the unrefereed preprint no. 2612.04130 (December 2026).
* *N159(b), weak type endpoint.* Known: $d\ge4$, $1<p<\frac{2(d-1)}{d+1}$ [HNS2, Cor. 1.3]. For $d=3$ nothing was found. An unrefereed preprint of December 2026 on cone multipliers (no. 2612.02023) claims strong bounds for $\lambda$ above the critical value, not the endpoint.
* *N219, endpoint regularity.* Known: $d\ge4$, $q>\frac{2(d-1)}{d-3}$ (Heo, Nazarov, Seeger 2011; variable coefficients: Lee, Seeger 2013). With a loss of $\varepsilon$ derivatives the range $q\ge\frac{2(d+1)}{d-1}$ is contained in the theorem of Bourgain and Demeter. The preprint arXiv:2502.05973v2 (January 2026), Remark 1.4, states that for dimensions 2 and 3 the endpoint is open.

*Verdict:* (a), (b), (c) are new as far as I can tell. (d) depends on two unrefereed estimates.

**References.** [HNS2] Y. Heo, F. Nazarov, A. Seeger, *On radial and conical Fourier multipliers*, J. Geom. Anal. 21 (2011), 96–117. The other works are quoted through [cA], [cB].

---

## Credits (added by the recorder on 22 December 2026; the text above is unchanged, md5 7311dd90697d40ccb2e10da9361a91d1)

The disclosure in Section 0 says less than it should. The plan of Sections 3, 5, 6 and 7 is that of X. Lai, *Radial Fourier multipliers in the plane*, Hexagon preprint 2612.04146v2 (19 December 2026), Sections 9–11, carried over from the plane to $\mathbb R^3$, step by step and partly with the same parameters. This was pointed out in `audit_hostile_d3_B.md`, Section 5, and in `audit_hostile_d3_C.md`, F1, and compared again with the source by the recorder.

| Lai, 2612.04146v2 | Here | Relation |
|---|---|---|
| Section 9: the isometry, (9.1), the norms $B_j$, $S_j$ | (3.1), (3.2), $B_n$, $S_n$ | the same, for $\mathbb R^3$ |
| Lemma 9.1 | Lemma 3.1 | the same proof |
| 9.1, (9.3)–(9.6) | 5.1, (5.1)–(5.4) | the same change of variables, with two angular variables |
| 9.2, (9.8)–(9.15), Lemma 9.2 | 5.1, (5.5), Lemma 5.1(i)–(iii), (v) | the same multipliers $1-\zeta_K*\mathbf 1_\Omega$, $K=H^\kappa$, and the same estimates |
| 9.3, (9.16)–(9.18) | 5.2, Lemma 5.2 | the same idea: one block is left on each cell, so that the factor in $L^2$ is 1 plus a power of $1/H$. Simplified: every contested cell is deleted, for all packets; Lai keeps in each cell the subcube with the largest number of points and uses a maximal matching |
| **Proposition 7.1** (matching estimate, from cone decoupling) | **Lemmas 4.1(b), 4.2, 5.3** | **new:** an elementary count with four contacts in general position |
| **Proposition 8.2** (contact with much larger circles, from his Lemma 8.1) | **Lemma 4.3** | **new:** an elementary count for a list of planes |
| (9.19) | Lemma 5.1(iv) | the same |
| Proposition 10.1 | Proposition 6.1 | the same statement for $\mathbb R^3$ |
| 10.1, (10.4)–(10.6) | 6.1–6.4 | the same groups, classes, chain of scales and translated grid |
| 10.2, (10.7) | 6.6 | the same telescoping formula and the same uniform control of the amplitudes |
| 10.3, (10.8)–(10.11) | 6.5 | the same lists, with $20T$ and $T^{1/16}$; planes in place of lines |
| 10.4, (10.12) | 6.8, 6.9, Lemma 3.2(a) | the same |
| 10.5, (10.13)–(10.15) | 6.10, 6.11, Lemma 3.2(b), (c) | the same |
| Section 11, (11.1)–(11.4) | Section 7, proof of Proposition 7.1 | the same order of the parameters and the same splitting $1=\mathbf b_k+\sum_i(\mathbf b_{i-1}-\mathbf b_i)$; here with any exponent $q$ |

New for $d=3$ are therefore: Lemmas 4.2 and 4.3; with them the deletion of *all* contested cells for *all* packets (Lemma 5.2); the observation that the plan works in $\mathbb R^3$ for arbitrary coefficients and with any exponent $q$ for which the local estimates hold, which gives parts (a)–(d) of the theorem; and Proposition 2.1 (the $L^2$ estimate itself fails). The case $d=2$ of the results is due to Lai.

## Three remarks from `audit_hostile_d3_C.md` (no gap; added on the same day)

1. Section 6.6: for $j=1$ the inequality $A_0\le A_1/2$ holds because $X^{1/4}\le\frac12H_1^{(1-\tau)/2}$ for large $X$.
2. Section 7, (d): the masks are constructed separately for each $L$. Only Proposition 6.1 treats all $L$ together.
3. Section 11: the preprints 2612.04146v2 ($d=2$, arbitrary coefficients) and 2612.04130v2 ($d\ge3$, coefficients of product form) state nothing for $d=3$ and arbitrary coefficients.
