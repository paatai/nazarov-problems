Curated by Paata Ivanisvili

# Large nodal components of random spherical harmonics: lower bounds

Problem N091 (F. Nazarov, M. Sodin, *Random complex zeroes and random nodal lines*, Question 6.2: estimate the mean number of nodal components whose diameter is much bigger than $\frac1n$, for instance comparable to $n^{-\alpha}$, $0<\alpha<1$). Target `large-components-lower`, constructor A. Started 04:10 PT, this version 07:56 PT, 22 December 2026.

**Status: PARTIAL.** Proved: (i) if at one scale $r$ a circuit of $\{f_n>0\}$ in an annulus of ratio $K$ has probability $\eta$, then there are on average at least $\frac\eta{2K^2}r^{-2}$ nodal components of diameter about $r$; until now $\eta>\frac12$ was needed. So a *subpolynomial* lower bound for the probability of circuits, in annuli of subpolynomial ratio, gives the conjectured exponent $2\alpha$; (ii) it is enough that four nodal arcs cross an annulus with probability slightly below $\frac1m$, $m\approx2\pi K$; (iii) without any hypothesis: nodal components of diameter at least $r$ exist and come close to almost every point, they contain at least $cr^{-2}$ disjoint arcs of span $r$, and they have length at least $c/r$; if the mean number of components of diameter at least $n^{-\alpha}$ stays bounded, then circuits have polynomially small probability at all scales between $n^{-\alpha}$ and $1$; and the mean number of components of diameter at least $c_\varepsilon\frac{\log n}n$ is at least $n^{2-\varepsilon}$. Not claimed: that the hypotheses of (i) or (ii) hold for $f_n$, and any unconditional lower bound for the *number* of components of diameter $n^{-\alpha}$, $\alpha<1$, that tends to infinity.

*Changes after the version of 07:36 PT:* new are Theorem 3 (d), the remark on even $n$ in Theorem 3 (b), Proposition 6 with Section 9, and items 3 and 5 of Section 10; Theorem 3 (c) is now deduced from (d); the old Sections 9–12 are 10–13. Theorems 1 and 2, Corollary 4, Proposition 5 and their proofs are unchanged.

## 1. Claims

**Notation.** $f_n$ is the centred Gaussian function on $\mathbb S^2$ with covariance $P_n(\cos d(x,y))$, $n\ge1$, where $P_n$ is the Legendre polynomial and $d$ the geodesic distance. A *nodal component* is a connected component of $\{f_n=0\}$; diameters and lengths refer to $d$. $B(x,\rho)=\{d(x,\cdot)<\rho\}$, and $A(x;\rho,\rho')=\{\rho\le d(x,\cdot)\le\rho'\}$ for $0<\rho<\rho'<\pi$. An open set $U$ *crosses* $A=A(x;\rho,\rho')$ if a connected component of $U\cap A$ meets both boundary circles; a *circuit* of $U$ in $A$ is a simple closed curve in $U\cap A$ that separates $B(x,\rho)$ from $\mathbb S^2\setminus\bar B(x,\rho')$. Let

- $p_n(\rho,\rho')$ be the probability that $\{f_n>0\}$ has a circuit in $A(x;\rho,\rho')$;
- $a_n(\rho,\rho')$ be the probability that at least two components of $\{f_n>0\}\cap A(x;\rho,\rho')$ meet both boundary circles (for almost every such $f_n$ this means that at least four nodal arcs cross $A$);
- $N_n[\rho,\rho']$ be the number of nodal components with diameter in $[\rho,\rho']$, and $N_n[\rho,\infty)$ the number of those with diameter at least $\rho$;
- $\mathcal L_n(\rho)$ be the total length of the nodal components of diameter at least $\rho$.

By rotation invariance $p_n$ and $a_n$ do not depend on $x$. As $f_n\sim-f_n$, they do not change if $\{f_n>0\}$ is replaced by $\{f_n<0\}$. In the statements $C\ge1$ is an absolute constant, unless a dependence is indicated.

**Theorem 1 (circuits at one scale).** *Let $K\ge2$, $0<\eta\le1$, $0<r\le\frac1{CK}$ and $nr\ge C\frac K\eta\log\frac2\eta$. If $p_n(r,Kr)\ge\eta$, then*
$$\mathbb E\,N_n\Bigl[\frac{\eta r}{CK},2Kr\Bigr]\ge\frac\eta{2K^2}\,r^{-2}\qquad\text{and}\qquad\mathbb P\Bigl(N_n\Bigl[\frac{\eta r}{CK},2Kr\Bigr]\ge\frac\eta{2K^2}\,r^{-2}\Bigr)\ge1-\frac C\eta\bigl(Kr+e^{-nr/C}\bigr) .$$

**Theorem 2 (four arms at one scale).** *Let $K>3$, $m=\lceil2\pi(K+1)\rceil$ and $0<(2K+1)r<\frac\pi2$. Then for every $n\ge1$*
$$p_n\bigl(r,(2K+1)r\bigr)\ge\frac{1-m\,a_n\bigl(2r,(K-1)r\bigr)}{1+m} .$$
*Hence, if $a_n(2r,(K-1)r)\le\frac{1-\delta}m$ with $0<\delta\le1$, $r\le\frac1{CK}$ and $nr\ge C\frac{K^2}\delta\log\frac{2K}\delta$, then $\mathbb E\,N_n\bigl[\frac{\delta r}{CK^2},CKr\bigr]\ge\frac\delta{CK^3}\,r^{-2}$.*

**Theorem 3 (no hypothesis).** *Let $r\le\frac1C$ and $nr\ge C$.*

(a) *For every $y\in\mathbb S^2$ and $\lambda\ge1$ with $\lambda r\le\frac1C$: with probability at least $1-C(\frac1\lambda+e^{-nr/C})$ the disc $B(y,\lambda r)$ meets a nodal component of diameter at least $r$.*

(b) *$\mathbb P(N_n[r,\infty)=0)\le C(r+e^{-nr/C})$. If $n$ is even, the nodal components come in antipodal pairs, so $N_n[r,\infty)\ge2$ outside this event.*

(c) *$\mathcal L_n(r)\ge\frac1{Cr}$ with probability at least $1-C(r+e^{-nr/C})$, and $\mathbb E\mathcal L_n(r)\ge\frac1{Cr}$. In particular, for $0<\alpha<1$, the nodal components of diameter at least $n^{-\alpha}$ have total length at least $c\,n^\alpha$ with probability $1-O(n^{-\alpha})$.*

(d) *With probability at least $1-C(r+e^{-nr/C})$ the nodal components of diameter at least $r$ contain at least $\frac1C\,r^{-2}$ pairwise disjoint arcs whose two endpoints have distance $r$.*

**Corollary 4.** *Let $0<\alpha<1$.*

(a) *Suppose that for every $\varepsilon>0$ and all $n\ge n_0(\varepsilon)$ we have $p_n(n^{-\alpha},n^{-\alpha+\varepsilon})\ge n^{-\varepsilon}$, or $a_n(2n^{-\alpha},(K-1)n^{-\alpha})\le(1-n^{-\varepsilon})\lceil2\pi(K+1)\rceil^{-1}$ for some $K\in(3,n^\varepsilon]$. Then for every $\delta>0$ and all large $n$*
$$\mathbb E\,N_n[n^{-\alpha-\delta},n^{-\alpha+\delta}]\ge n^{2\alpha-\delta} .$$
*If $p_n(n^{-\alpha},Kn^{-\alpha})\ge\eta$ for fixed $K$ and $\eta>0$ and all large $n$, then $\mathbb E\,N_n[c\,n^{-\alpha},2Kn^{-\alpha}]\ge c\,n^{2\alpha}$ with $c=c(K,\eta)>0$.*

(b) *Let $n\ge n_0(\alpha)$ and $B\ge1$. If $\mathbb E\,N_n[n^{-\alpha},\infty)\le B$, then for all $K\ge2$ and $0<r\le\frac1{CK}$*
$$p_n(r,Kr)\le CK\max\Bigl(BKr^2,\frac{n^{-\alpha}}r\Bigr) .$$
*So if $\mathbb E\,N_n[n^{-\alpha},\infty)$ does not tend to infinity, then along a sequence of degrees $n$ the probability of a circuit is polynomially small at all scales $r\in[n^{-\alpha+\varepsilon},n^{-\varepsilon}]$, for every fixed $K$ and $\varepsilon>0$; there both $\{f_n>0\}$ and $\{f_n<0\}$ cross $A(x;r,Kr)$ with probability $1-O(n^{-\varepsilon})$, and $a_n(2r,(K-1)r)\ge\lceil2\pi(K+1)\rceil^{-1}-O(n^{-\varepsilon})$ if $K>3$.*

**Proposition 5 (diameters up to $\log n/n$).** *There are absolute constants $C,c>0$ such that for $1\le R\le cn$*
$$\mathbb E\,N_n\Bigl[\frac Rn,\infty\Bigr)\ge c\,\Bigl(\frac nR\Bigr)^2e^{-CR} .$$
*So for every $\varepsilon>0$ there is $c_\varepsilon>0$ such that the mean number of nodal components of diameter at least $c_\varepsilon\frac{\log n}n$ is at least $n^{2-\varepsilon}$ for large $n$.*

**Proposition 6 (two decorrelation estimates; not used in the proofs above).** *For $o\in\mathbb S^2$ let $P_M^of_n$ be the projection of $f_n$ onto the spherical harmonics of degree $n$ and order $|m|\le M$ about $o$; up to an error $e^{-cn\rho}$ it contains the information on $f_n$ in $B(o,\rho)$ if $M\ge Cn\rho$.*

(a) *For every square integrable functional $\mathcal O$ of $f_n$ and $1\le M\le n$*
$$\frac1{4\pi}\int_{\mathbb S^2}\operatorname{Var}\bigl(\mathbb E[\mathcal O\mid P_M^zf_n]\bigr)dz\le\frac{2M+1}{2n+1}\operatorname{Var}\mathcal O .$$

(b) *There is an absolute constant $C$ with the following property. Let $\mathcal G$ be a square integrable function of $P_M^of_n$ that is invariant under the rotations about $o$. Let $z\in\mathbb S^2$, $M'\ge1$, $d=d(o,z)$ and $C\frac{M+M'}n\le d\le1$. Then*
$$\operatorname{Var}\bigl(\mathbb E[\mathcal G\mid P_{M'}^zf_n]\bigr)\le C\frac{M'}{nd}\operatorname{Var}\mathcal G .$$
*So $|\operatorname{Cov}(\mathcal G,\mathcal H)|\le C\bigl(\frac{M'}{nd}\bigr)^{1/2}(\operatorname{Var}\mathcal G\operatorname{Var}\mathcal H)^{1/2}$ for every square integrable function $\mathcal H$ of $P_{M'}^zf_n$.*

## 2. Claim ledger

- Theorems 1, 2, 3, Corollary 4, Propositions 5 and 6: **[proved]**, Sections 3–9. Inputs from earlier targets, with proofs repeated here: Lemma 3.5 (averages of observables that depend on few angular modes have small variance; `nodal-large-components`), and the chain argument (`nodal-whole-plane`, Theorem B). Inputs from the literature: Wiener chaos, the bound for Gegenbauer polynomials, Hilb's formula and the Gaussian correlation inequality (the last two only in Proposition 5).
- $\mathbb EN_n[n^{-\alpha-\delta},n^{-\alpha+\delta}]\ge n^{2\alpha-\delta}$: **[conditional]** on a subpolynomial lower bound for circuits, or on a four-arm probability slightly below $\frac1m$, at the scale $n^{-\alpha}$. Neither is known.
- $\mathbb EN_n[n^{-\alpha},\infty)\to\infty$, $\alpha<1$: **[open]** without a hypothesis. By Corollary 4 (b) it can fail only if circuits have polynomially small probability at all scales between $n^{-\alpha}$ and $1$.
- Section 10, items 4 and 5 (test model, attempts in the remaining case) and the numerical illustration there: heuristic remarks, not claims.

## 3. Preliminaries

### 3.1 Duality

$f_n(x)\sim N(0,1)$ and $\nabla f_n(x)\sim N(0,\frac{n(n+1)}2I)$ are independent. By Bulinskaya's lemma almost surely $0$ is a regular value of $f_n$, and for every fixed circle almost surely the restriction of $f_n$ to it has only simple zeros. So the nodal set is a finite union of disjoint smooth closed curves, and for a fixed annulus $A$ it is almost surely transversal to $\partial A$.

**Lemma 3.1.** *Let $A=A(x;\rho,\rho')$, $0<\rho<\rho'<\pi$. Almost surely exactly one of the following holds: $\{f_n<0\}$ crosses $A$; or $\{f_n>0\}$ has a circuit in $A$. The same is true with the signs exchanged. Hence each of $\{f_n>0\}$, $\{f_n<0\}$ crosses $A$ with probability $1-p_n(\rho,\rho')$.*

*Proof.* A circuit separates the two boundary circles, so it meets every connected subset of $A$ that meets both; so both cannot hold. Suppose that $\{f_n<0\}$ does not cross $A$. Let $W$ be the union of $\bar B(x,\rho)$ and of the closures of all components of $\{f_n<0\}\cap A$ that meet the inner circle. There are finitely many of them, so $W$ is compact and connected. It does not meet the outer circle: a point $w$ of the outer circle in the closure of a component $U$ of $\{f_n<0\}\cap A$ either lies in $U$, or is a transversal intersection of the nodal set with the circle, and then $U$ contains points of the circle near $w$. Every point of $\partial W$ has a neighbourhood $N$ with $f_n>0$ on $N\setminus W$: at a zero because one side of the nodal curve belongs to $W$; the other points of $\partial W$ lie on the inner circle, and $f_n>0$ there, because a point of the inner circle with $f_n<0$ is an interior point of $W$. Let $V$ be the component of $\mathbb S^2\setminus W$ that contains $-x$. As $W$ is compact and connected, $V$ is simply connected; the image of the circle $|\zeta|=1-\epsilon$ under a conformal map of the unit disc onto $V$ is a simple closed curve in $V$ that separates $W$ from $-x$ and lies, for small $\epsilon$, in any given neighbourhood of $\partial V\subset\partial W$. So it is a circuit of $\{f_n>0\}$ in $A$. The last statement follows, since $f_n\sim-f_n$. $\square$

### 3.2 Separating nodal components

**Lemma 3.2.** (i) *If $V$ is an open set with $\operatorname{diam}\bar V<\pi$, then $\operatorname{diam}\partial V=\operatorname{diam}\bar V$.*
(ii) *A connected subset of $A(x;\rho,\rho')$ that meets both boundary circles has diameter at least $\rho'-\rho$. If $\rho'\le\frac\pi2$, a circuit in $A(x;\rho,\rho')$ has diameter at least $2\rho$.*

*Proof.* (i) Let $a,b\in\bar V$ with $d(a,b)=\operatorname{diam}\bar V$. If $b\in V$, then $b$ is a local maximum of $d(a,\cdot)$ on the sphere, so $b=-a$ and $d(a,b)=\pi$, a contradiction. So $b\in\partial V$, and in the same way $a\in\partial V$. (ii) The first statement is clear. A circuit meets every great semicircle from $x$ to $-x$. Take points $y,y'$ of the circuit on two opposite ones, at distances $\varrho,\varrho'\in[\rho,\rho']$ from $x$. Then $d(y,y')=\min(\varrho+\varrho',2\pi-\varrho-\varrho')\ge2\rho$. $\square$

**Lemma 3.3.** *Let $f\in C^2(\mathbb S^2)$, let $0$ be a regular value of $f$, and let $E_-\subset\{f<0\}$, $E_+\subset\{f>0\}$ be connected and not empty. Then there is a component $\Gamma$ of $\{f=0\}$ such that $E_-$ and $E_+$ lie in different components of $\mathbb S^2\setminus\Gamma$. Moreover:*

(i) *if $E_-$ and $E_+$ have diameter at least $s$, $0<s\le\frac\pi2$, then $\operatorname{diam}\Gamma\ge s$;*

(ii) *if $E_+$ is a simple closed curve and $E_-$ lies in a component $D$ of $\mathbb S^2\setminus E_+$ with $D\subset B(y,\rho)$, $\rho<\frac\pi2$, then $\Gamma\subset D$ and $\operatorname{diam}E_-\le\operatorname{diam}\Gamma\le2\rho$.*

*Proof.* Let $\Omega$ be the component of $\{f<0\}$ that contains $E_-$. Its boundary consists of finitely many components $\Gamma_1,\dots,\Gamma_q$ of $\{f=0\}$, and $\Omega$ lies on one side of each. Let $U_i$ be the component of $\mathbb S^2\setminus\Gamma_i$ that does not contain $\Omega$. Then $\mathbb S^2\setminus\bar\Omega=U_1\cup\dots\cup U_q$. (Every point outside $\bar\Omega$ can be joined to $\Omega$ by a path. Let $w$ be its first point in $\bar\Omega$, $w\in\Gamma_i$. Just before $w$ the path is outside $\bar\Omega$, hence on the other side of $\Gamma_i$, and up to $w$ it does not meet $\Gamma_i$; so the point is in $U_i$. Conversely, $\Omega\cap U_i=\emptyset$ gives $\bar\Omega\cap U_i=\emptyset$.) The $U_i$ are the connected components of $\mathbb S^2\setminus\bar\Omega$: they are open, connected, and $\partial U_i=\Gamma_i\subset\bar\Omega$. As $E_+\subset\{f>0\}$ is connected and does not meet $\bar\Omega$, it lies in one $U_i$. Put $\Gamma=\Gamma_i$, $U=U_i$, and let $V\supset\Omega$ be the other component of $\mathbb S^2\setminus\Gamma$. This is the first statement.

(i) Suppose that $\tau=\operatorname{diam}\Gamma<s$, and let $z\in\Gamma$, so $\Gamma\subset\bar B(z,\tau)$. The connected set $\mathbb S^2\setminus\bar B(z,\tau)$ lies in $U$ or in $V$; let $V'$ be the other one of the two. Then $V'\subset\bar B(z,\tau)$, so $\operatorname{diam}\bar V'\le2\tau<\pi$, and $\operatorname{diam}\bar V'=\operatorname{diam}\Gamma<s$ by Lemma 3.2 (i). But $V'$ contains $E_-$ or $E_+$.

(ii) $\Omega$ is connected, meets $D$ and does not meet $E_+$, so $\Omega\subset D$. So $\Gamma\subset\bar\Omega\subset D\cup E_+$, and $\Gamma\cap E_+=\emptyset$; hence $\Gamma\subset D$. The set $\mathbb S^2\setminus D$ is the closure of the other component of $\mathbb S^2\setminus E_+$, so it is connected. It contains $E_+\subset U$ and does not meet $\Gamma$. So $\mathbb S^2\setminus D\subset U$, that is, $\bar V=V\cup\Gamma\subset D\subset B(y,\rho)$. So $\operatorname{diam}\bar V\le2\rho<\pi$, and by Lemma 3.2 (i) $\operatorname{diam}\Gamma=\operatorname{diam}\bar V\ge\operatorname{diam}E_-$. $\square$

### 3.3 Truncation to low angular modes

Let $\mathcal H_n$ be the space of real spherical harmonics of degree $n$ with the inner product $\langle v,w\rangle=\frac{2n+1}{4\pi}\int_{\mathbb S^2}vw$. Its reproducing kernel is $P_n(\cos d(x,y))$, so $f_n$ is a standard Gaussian vector in $\mathcal H_n$. For $o\in\mathbb S^2$ let $P_M^o$ be the orthogonal projection of $\mathcal H_n$ onto the span of the harmonics of order $|m|\le M$ about $o$. We say that an observable *depends on $M$ modes about $o$* if it is a measurable function of $P_M^of_n$. $C,c$ denote positive absolute constants that may change from line to line.

**Lemma 3.4.** *There are absolute constants $C_1\ge1$, $c_1>0$ with the following property. Let $o\in\mathbb S^2$, $\frac1n\le\rho\le1$, $M\ge C_1n\rho$, and let $A=A(x;\rho_1,\rho_2)\subset B(o,\rho)$ with $\rho_1\ge\frac1n$. Then, outside an event of probability at most $C_1e^{-c_1n\rho}$, there is a homeomorphism of $A$ onto itself that maps each boundary circle to itself, $\{f_n>0\}\cap A$ onto $\{P_M^of_n>0\}\cap A$ and $\{f_n<0\}\cap A$ onto $\{P_M^of_n<0\}\cap A$. In particular $\{\pm f_n>0\}$ crosses $A$, or has a circuit in $A$, if and only if $\{\pm P_M^of_n>0\}$ does.*

*Proof.* We work on the sphere $X=n\mathbb S^2$ of radius $n$, with $F(x)=f_n(x/n)$, $F'(x)=(P_M^of_n)(x/n)$ and $S=n\rho$; discs, lengths and derivatives are those of $X$. We may assume that $S\ge S_0$ with an absolute $S_0$; otherwise the claim is trivial for large $C_1$. Let $M\ge2e^2S$.

*Step 1: $g=F-F'$ is small.* If $x$ has distance $n\theta$ from $o$, then $\mathbb Eg(x)^2=2\sum_{M<m\le n}\frac{(n-m)!}{(n+m)!}P_n^m(\cos\theta)^2$. We have $|P_n^m(\cos\theta)|=(\sin\theta)^m|P_n^{(m)}(\cos\theta)|\le\theta^mP_n^{(m)}(1)$, because $P_n^{(m)}$ is a multiple of the Gegenbauer polynomial $C^{(m+1/2)}_{n-m}$, whose maximum on $[-1,1]$ is attained at $1$; and $P_n^{(m)}(1)=\frac{(n+m)!}{2^mm!(n-m)!}$. As $\frac{(n+m)!}{(n-m)!}=\prod_{k=1}^m(n(n+1)-k(k-1))\le(2n^2)^m$, each term is at most $\frac{(2n^2\theta^2)^m}{(2^mm!)^2}\le\bigl(\frac{en\theta}m\bigr)^{2m}\le e^{-2m}$ if $n\theta\le2S$. So $\mathbb Eg^2\le e^{-2M}$ on $B(o,2S)$. Since $\Delta g=-\frac{n+1}ng$ on $X$, interior elliptic estimates on unit discs give $\mathbb E\|g\|^2_{C^1(B(o,S))}\le C\int_{B(o,2S)}\mathbb Eg^2\le CS^2e^{-2M}$. So $\|g\|_{C^1(B(o,S))}\le e^{-S}$ outside an event of probability at most $Ce^{-S}$.

*Step 2: no almost critical zeros.* Let $\beta=e^{-S/8}$ and $\Lambda=e^{S/32}$. By elliptic estimates all moments of $\sup_{B(x,1)}(|\nabla F|+|\nabla^2F|)$ are bounded, so outside an event of probability at most $CS^2\Lambda^{-8}$ we have $|\nabla F|+|\nabla^2F|\le\Lambda$ on $B(o,S+1)$. Suppose that this holds and that there is $x\in B(o,S)$ with $|F(x)|,|\nabla F(x)|\le\beta$. Then $|F|,|\nabla F|\le2\Lambda\beta$ on $B(x,\beta)$. As $F(y)$ and $\nabla F(y)$ are independent with variances $1$ and $\frac{n+1}{2n}$, the mean area of $\{y\in B(o,S+1):|F(y)|,|\nabla F(y)|\le2\Lambda\beta\}$ is at most $CS^2(\Lambda\beta)^3$. So this happens with probability at most $CS^2(\Lambda\beta)^3\beta^{-2}\le CS^2e^{-S/32}$.
Let $\mathcal C$ be a boundary circle of $A$. Its radius is at least $1$, so its geodesic curvature is at most $1$. Let $\partial_{\mathcal C}$ be the derivative along $\mathcal C$. If there is $x\in\mathcal C$ with $|F(x)|,|\partial_{\mathcal C}F(x)|\le\beta$, then $|F|,|\partial_{\mathcal C}F|\le3\Lambda\beta$ on an arc of $\mathcal C$ of length $\beta$. The mean length of the set where this holds is at most $CS(\Lambda\beta)^2$. So the probability is at most $CS\Lambda^2\beta\le CSe^{-S/16}$.

*Step 3: isotopy.* Suppose that none of these events occurs, and let $h_\tau=F-\tau g$, $0\le\tau\le1$. If $h_\tau(x)=0$ and $x\in A$, then $|F(x)|\le e^{-S}\le\beta$, so $|\nabla F(x)|>\beta$ and $|\nabla h_\tau(x)|\ge\beta-e^{-S}>0$; if moreover $x$ lies on a boundary circle $\mathcal C$, then in the same way $\partial_{\mathcal C}h_\tau(x)\ne0$. So near every zero of $(x,\tau)\mapsto h_\tau(x)$ on $A\times[0,1]$ there is a smooth vector field $v_\tau$, tangent to $\partial A$ at the points of $\partial A$, with $\partial_\tau h_\tau+v_\tau\cdot\nabla h_\tau=0$. This condition is affine in $v$, so a partition of unity gives a smooth field $v_\tau$ on $A$, tangent to $\partial A$, for which it holds in a neighbourhood of the zero set. Its flow $\phi_\tau$ maps $A$ and each boundary circle onto itself. If $h_\tau(\phi_\tau(x))=0$ for one $\tau$, then this holds for all $\tau$. So $\phi_1$ maps $\{F=0\}\cap A$ onto $\{F'=0\}\cap A$, and it preserves the sign. $\square$

### 3.4 Averages of observables that depend on few modes

For $g\in SO(3)$, $f_n\circ g$ has the law of $f_n$, and $P_M^o(f_n\circ g)=(P_M^{go}f_n)\circ g$. For $z\ne-o$ let $g_z$ be the rotation that moves $o$ to $z$ along the great circle through $o$ and $z$.

**Lemma 3.5.** *Let $1\le M\le n$, and let $G=\mathcal G(P_M^of_n)$ be square integrable.*
(i) *$\displaystyle\operatorname{Var}\int_{SO(3)}\mathcal G\bigl(P_M^o(f_n\circ g)\bigr)dg\le\frac{2M+1}{2n+1}\operatorname{Var}G$, where $dg$ is the invariant probability measure.*
(ii) *There is an absolute constant $C_2$ such that for $\frac1n\le\ell\le\frac1{20}$*
$$\operatorname{Var}\Bigl(\frac1{|B(o,\ell)|}\int_{B(o,\ell)}\mathcal G\bigl(P_M^o(f_n\circ g_z)\bigr)dz\Bigr)\le C_2\frac M{n\ell}\operatorname{Var}G .$$

*If $\mathcal G$ is invariant under the rotations about $o$, then $\mathcal G(P_M^o(f_n\circ g))$ depends only on $z=go$: it is the same observable about the point $z$. We call it $G_z$. Then the integral in (i) is $\frac1{4\pi}\int_{\mathbb S^2}G_zdz$.*

*Proof.* (This is Lemma 2.1 and Lemma 2.2 of `nodal-large-components/blind_reconstruction_A.md`; (i) is simpler. We repeat the proof.) For $v\in\mathcal H_n$ let $\pi(g)v=v\circ g^{-1}$, an orthogonal representation of $SO(3)$. Let $\mu$ be a probability measure on $SO(3)$ and
$$T_\mu=\int\pi(g)P_M^o\pi(g)^{-1}d\mu(g).$$

*Step 1: the variance of $\int\mathcal G(P^o_M(f_n\circ g))d\mu(g)$ is at most $\|T_\mu\|\operatorname{Var}G$.* Let $G=\mathbb EG+\sum_{k\ge1}I_k(\Phi_k)$ be the Wiener chaos expansion, with symmetric $\Phi_k\in\mathcal H_n^{\otimes k}$ and $\operatorname{Var}G=\sum_kk!\|\Phi_k\|^2$. As $G$ is a function of $P_M^of_n$, $\Phi_k\in(P_M^o\mathcal H_n)^{\otimes k}$; in particular $\Phi_k=(P_M^o\otimes I)\Phi_k$ in $\mathcal H_n\otimes\mathcal H_n^{\otimes(k-1)}$. The expansion of $\mathcal G(P^o_M(f_n\circ g))$ has the kernels $\pi(g)^{\otimes k}\Phi_k$. For a unit vector $\Psi\in\mathcal H_n^{\otimes k}$ the Cauchy–Schwarz inequality gives
$$\Bigl\langle\int\pi(g)^{\otimes k}\Phi_kd\mu(g),\Psi\Bigr\rangle=\int\bigl\langle\Phi_k,(P_M^o\otimes I)\pi(g^{-1})^{\otimes k}\Psi\bigr\rangle d\mu(g)\le\|\Phi_k\|\Bigl(\int\|(P_M^o\pi(g)^{-1}\otimes I)\Psi\|^2d\mu(g)\Bigr)^{1/2},$$
because $I\otimes\pi(g^{-1})^{\otimes(k-1)}$ is an isometry that commutes with $P^o_M\pi(g)^{-1}\otimes I$. The last integral is $\langle(T_\mu\otimes I)\Psi,\Psi\rangle\le\|T_\mu\|$. So $\|\int\pi(g)^{\otimes k}\Phi_kd\mu\|^2\le\|T_\mu\|\|\Phi_k\|^2$ for each $k$, and we sum over $k$.

*Step 2: (i).* If $\mu$ is the invariant measure, $T_\mu$ is symmetric and commutes with the irreducible representation $\pi$. So it is a multiple of the identity, and its trace is $2M+1$. Hence $\|T_\mu\|=\frac{2M+1}{2n+1}$.

*Step 3: two facts on Legendre functions.* Let $h(\theta)e^{im\phi}$ be a spherical harmonic of degree $n$ and order $m$ about $o$ ($\theta$ is the distance to $o$), $h$ real, and $y=\sqrt{\sin\theta}\,h$.

(a) *If $|m|\le M$, $M\ge1$ and $\frac{9M}n\le\frac\pi2$, then $\int_0^{9M/n}y^2d\theta\ge c\frac Mn\int_0^\pi y^2d\theta$.*
(b) *$\int_0^\varsigma y^2d\theta\le C\varsigma\int_0^\pi y^2d\theta$ for all $m$ and $0<\varsigma\le\frac\pi4$.*

*From (a), (b) to (ii).* Let $\mu$ be the law of $g_z$ for $z$ uniformly distributed in $B(o,\ell)$. As $\|T_\mu\|\le1$, we may assume $M\le n\ell$, so $\frac{9M}n\le9\ell\le\frac9{20}$. Let $v\in\mathcal H_n$, and let $\|\cdot\|$ be the norm of $L^2(\mathbb S^2)$. Different orders are orthogonal on every disc about $o$. So (a), applied to the components of order $|m|\le M$ of $v\circ g$, gives
$$\|P_M^o(v\circ g)\|^2\le C\frac nM\int_{B(o,9M/n)}|v\circ g|^2=C\frac nM\int_{B(go,9M/n)}|v|^2 .$$
We average over $z=go\in B(o,\ell)$ and use (b) with $\varsigma=\ell+\frac{9M}n\le10\ell\le\frac12$:
$$\frac{\langle T_\mu v,v\rangle}{\langle v,v\rangle}\le C\frac nM\cdot\frac{|B(o,9M/n)|}{|B(o,\ell)|}\cdot\frac{\int_{B(o,\ell+9M/n)}|v|^2}{\|v\|^2}\le C\frac nM\cdot\frac{M^2}{n^2\ell^2}\cdot\ell=C\frac M{n\ell} .$$

*Proof of (a) and (b).* Let $\nu=n+\frac12$ and $\mu^2=m^2-\frac14$. The associated Legendre equation gives
$$y''+qy=0,\qquad q(\theta)=\nu^2-\frac{\mu^2}{\sin^2\theta} .$$
Let $E=y'^2+qy^2$; so $E'=q'y^2$, and $(E/q)'=-q'y'^2/q^2$ where $q>0$. Let $E_*=E(\frac\pi2)$. By symmetry $\int_0^\pi y^2=2\int_0^{\pi/2}y^2$. By the addition theorem $h(\theta)^2\le\nu\int_0^\pi y^2$ for all $\theta$; this gives (b) for $n=1$.

*Case $m\ne0$.* Now $\mu^2>0$ and $q'\ge0$ on $(0,\frac\pi2]$. A computation gives
$$(\sin\theta\,E)'=\cos\theta\Bigl[y'^2+\nu^2y^2+\frac{\mu^2}{\sin^2\theta}y^2\Bigr],\tag{3.1}$$
and $\sin\theta\,E\to0$ as $\theta\to0$, since $y=O(\theta^{|m|+1/2})$. Let $I(\varsigma)=\int_0^\varsigma(y'^2+\nu^2y^2)\cos\theta\,d\theta$. By (3.1)
$$I(\varsigma)\le\sin\varsigma\,E(\varsigma)\le\sin\varsigma\,(y'^2+\nu^2y^2)(\varsigma)=\tan\varsigma\,I'(\varsigma),\tag{3.2}$$
so $I(\varsigma)/\sin\varsigma$ is nondecreasing on $(0,\frac\pi2)$, and $I(\varsigma)\le\sin\varsigma\,I(\frac\pi2)$.

(b): Integration by parts gives $\int_0^{\pi/2}y'^2\cos\theta\,d\theta=\frac12y(\frac\pi2)^2-\frac12\int_0^{\pi/2}y^2\cos\theta\,d\theta+\int_0^{\pi/2}qy^2\cos\theta\,d\theta$. As $y(\frac\pi2)^2\le\nu\int_0^\pi y^2$ and $q\le\nu^2$, $I(\frac\pi2)\le C\nu^2\int_0^\pi y^2$. So $\int_0^\varsigma y^2\le\frac{I(\varsigma)}{\nu^2\cos\varsigma}\le C\varsigma\int_0^\pi y^2$ for $\varsigma\le\frac\pi4$.

(a): Let $\theta_1=\frac{\pi M}\nu$. For $\theta_1\le\theta\le\frac\pi2$ we have $\sin\theta\ge\frac2\pi\theta\ge\frac{2M}\nu$, so $\frac34\nu^2\le q\le\nu^2$. As $E$ is nondecreasing and $E/q$ nonincreasing, $\frac34E_*\le E\le E_*$ on $[\theta_1,\frac\pi2]$. Let $J=[\theta_1,\theta_1+\frac{5M}\nu]\subset[0,\frac{9M}n]$. As $\int_Jy'^2=[yy']_J+\int_Jqy^2$ and $|yy'|\le\frac E{2\sqrt q}\le\frac{E_*}{\sqrt3\nu}$,
$$2\int_Jqy^2=\int_JE-[yy']_J\ge\Bigl(\frac{15M}4-\frac2{\sqrt3}\Bigr)\frac{E_*}\nu\ge\frac{2ME_*}\nu,\qquad\text{so}\quad\int_Jy^2\ge\frac{ME_*}{\nu^3} .$$
On the other hand $y^2\le\frac Eq\le\frac{4E_*}{3\nu^2}$ on $[\theta_1,\frac\pi2]$, and $\nu^2\cos\theta_1\int_0^{\theta_1}y^2\le I(\theta_1)\le E(\theta_1)\le E_*$ by (3.2), where $\theta_1\le1$. So $\int_0^\pi y^2\le CE_*/\nu^2$, and (a) follows.

*Case $m=0$.* Now $q=\nu^2+\frac1{4\sin^2\theta}$ is decreasing on $(0,\frac\pi2]$, so $E$ is nonincreasing and $E/q$ nondecreasing there. Hence $y^2\le\frac Eq\le\frac{E_*}{\nu^2}$ and $E\ge E_*$ on $(0,\frac\pi2]$; and for $\frac1\nu\le\theta\le\frac\pi2$, $q\le1.7\nu^2$ and $|yy'|\le\frac{\sqrt q}2\cdot\frac Eq\le\frac{0.7E_*}\nu$. On $J=[\frac1\nu,\frac{1+5M}\nu]$ this gives $2\int_Jqy^2\ge\frac{5M-1.4}\nu E_*$, so $\int_Jy^2\ge\frac{ME_*}{\nu^3}$, while $\int_0^\pi y^2\le\frac{\pi E_*}{\nu^2}$; this is (a). The same computation on $J=[\frac1\nu,\frac\pi2]$ gives $\int_0^\pi y^2\ge\frac{cE_*}{\nu^2}$ for $n\ge2$, and with $y^2\le\frac{E_*}{\nu^2}$ we get (b). $\square$

*Remark.* For two *fixed* discs of radius $r$ at a distance comparable to $r$ no useful decorrelation is known when $nr$ is large. Lemma 3.5 says that averages over positions decorrelate, with a bound that does not depend on the complexity of the observable. See also Proposition 6.

## 4. "Only one sign" is not typical

Let $K\ge2$ and $0<Ks\le\frac12$. For $x\in\mathbb S^2$ let $Q^+_x$ be the indicator of the event that $\{f_n<0\}$ neither crosses $A(x;s,Ks)$ nor has a circuit in it ("at the scale $s$ only the sign $+$ is seen from $x$"), and let $Q^-_x$ be the same with $f_n$ replaced by $-f_n$.

**Lemma 4.1.** (i) *$\mathbb EQ_x^+=\mathbb EQ_x^-\le\frac12$.* (ii) *If $Q_x^+=0$, then $\{f_n<0\}\cap A(x;s,Ks)$ has a connected subset of diameter at least $s$; if $Q_x^-=0$, the same holds for $\{f_n>0\}$.*

*Proof.* (i) If $Q^+_x=1$, then $\{f_n<0\}$ does not cross. By Lemma 3.1 $\{f_n>0\}$ has a circuit, so $Q_x^-=0$. Hence $Q_x^++Q_x^-\le1$ almost surely, and both have the same mean. (ii) This is Lemma 3.2 (ii), as $(K-1)s\ge s$. $\square$

For $s<\ell$ and $y\in\mathbb S^2$ let
$$Y_y^\pm=\frac1{|B(y,\ell)|}\int_{B(y,\ell)}Q_x^\pm dx,$$
and let $\varphi:[0,1]\to[0,1]$ be $0$ on $[0,\frac58]$, $1$ on $[\frac34,1]$ and linear in between; its Lipschitz constant is $8$.

**Lemma 4.2.** *There is an absolute constant $C_3\ge1$ with the following property. Let $K\ge2$, $\epsilon\in(0,1]$, $\ell=Ls\le\frac1{20}$ with $L\ge C_3\frac K\epsilon$, $ns\ge1$ and $Kns\ge C_3\log\frac2\epsilon$. Then*

(i) *$\mathbb P(Y_y^\pm\ge\frac58)\le\epsilon$, so $\mathbb E\varphi(Y_y^\pm)\le\epsilon$, for every $y$;*

(ii) *$\displaystyle\mathbb P\Bigl(\frac1{4\pi}\int_{\mathbb S^2}\varphi(Y_y^\pm)dy\ge2\epsilon\Bigr)\le\frac{C_3}\epsilon\bigl(\ell+e^{-n\ell/C_3}\bigr)$.*

*Proof.* We omit $\pm$. (i) Let $M=\lceil2C_1Kns\rceil$, and let $\hat Q_x$ be defined as $Q_x$, with $P_M^xf_n$ in place of $f_n$. Lemma 3.4, with $o=x$ and $\rho=2Ks$, gives $\mathbb E|Q_x-\hat Q_x|\le\epsilon_s:=C_1e^{-2c_1Kns}$. $\hat Q_x$ is an observable that depends on $M$ modes about $x$ and is invariant under the rotations about $x$. Let $\hat Y_y$ be its mean over $B(y,\ell)$. By Lemma 3.5 (ii) $\operatorname{Var}\hat Y_y\le C\frac M{n\ell}\le\frac{CK}L$ (if $M>n$ this is trivial), and $\mathbb E\hat Y_y\le\frac12+\epsilon_s$. If $C_3$ is large, $\epsilon_s\le\frac\epsilon{64}$. So by Chebyshev's and Markov's inequalities
$$\mathbb P(Y_y\ge\tfrac58)\le\mathbb P(\hat Y_y\ge\tfrac{19}{32})+\mathbb P\Bigl(\frac1{|B(y,\ell)|}\int_{B(y,\ell)}|Q_x-\hat Q_x|dx\ge\tfrac1{32}\Bigr)\le16^2\,\frac{CK}L+32\,\epsilon_s\le\epsilon .$$
(ii) Let $M'=\lceil2C_1n\ell\rceil$, and let $\tilde Y_y$ be the mean over $x\in B(y,\ell)$ of the observables $Q_x$ computed from $P_{M'}^yf_n$ in place of $f_n$. As $A(x;s,Ks)\subset B(y,2\ell)$ for $x\in B(y,\ell)$, Lemma 3.4, with $o=y$ and $\rho=2\ell$, gives $\mathbb E|Y_y-\tilde Y_y|\le\epsilon_\ell:=C_1e^{-2c_1n\ell}$. We may assume that $8\epsilon_\ell\le\frac\epsilon4$; otherwise the right side of (ii) is larger than $1$ if $C_3$ is large. The observable $\varphi(\tilde Y_y)$ depends on $M'$ modes about $y$, is invariant under the rotations about $y$, has values in $[0,1]$, and its mean is at most $\epsilon+8\epsilon_\ell\le\frac{5\epsilon}4$. So by Lemma 3.5 (i) the variance of $\frac1{4\pi}\int\varphi(\tilde Y_y)dy$ is at most $\frac{2M'+1}{2n+1}\cdot\frac{5\epsilon}4\le C\ell\epsilon$, and
$$\mathbb P\Bigl(\frac1{4\pi}\int\varphi(Y_y)dy\ge2\epsilon\Bigr)\le\mathbb P\Bigl(\frac1{4\pi}\int|\varphi(Y_y)-\varphi(\tilde Y_y)|dy\ge\frac\epsilon4\Bigr)+\mathbb P\Bigl(\frac1{4\pi}\int\varphi(\tilde Y_y)dy\ge\frac{7\epsilon}4\Bigr)\le\frac{32\epsilon_\ell}\epsilon+\frac{C\ell\epsilon}{(\epsilon/2)^2} .\qquad\square$$

## 5. Proof of Theorem 3

Let $K=2$ and $s=r$, so $\ell=Lr$.

*Claim. If $Y_y^+<\frac34$, $Y_y^-<\frac34$ and $0$ is a regular value of $f_n$, then $B(y,(L+2)r)$ meets a nodal component of diameter at least $r$.* There are $x,x'\in B(y,\ell)$ with $Q_x^+=0$ and $Q_{x'}^-=0$. By Lemma 4.1 (ii) there are connected sets $E_-\subset\{f_n<0\}\cap A(x;r,2r)$ and $E_+\subset\{f_n>0\}\cap A(x';r,2r)$ of diameter at least $r$. By Lemma 3.3 (i) they are separated by a nodal component $\Gamma$ of diameter at least $r$. The disc $B(y,(L+2)r)$ is connected and contains $E_-$ and $E_+$. So it meets $\Gamma$.

(a) We may assume $\lambda\ge4$. Let $L=\lambda-2\ge\frac\lambda2$ and $\epsilon=\max(\frac{2C_3}L,2e^{-2nr/C_3})$. If $\epsilon>1$ there is nothing to prove. Otherwise Lemma 4.2 (i) applies, and the hypothesis of the claim fails with probability at most $2\epsilon\le C(\frac1\lambda+e^{-nr/C})$. (b) The first statement is (a) with $\lambda=\frac1{Cr}$. Let $n$ be even, so $f_n(-x)=f_n(x)$, and suppose that a nodal component satisfies $-\Gamma=\Gamma$. The antipodal map exchanges the two components of $\mathbb S^2\setminus\Gamma$; otherwise it would map a closed disc into itself and have a fixed point. But near $\Gamma$ the function $f_n$ has different signs on the two sides of $\Gamma$, and it has the same sign at $x$ and $-x$. This is a contradiction. So the nodal components come in pairs $\Gamma\ne-\Gamma$ of equal diameter.

(c), (d) Let $\epsilon=\frac1{60}$, $L=120\,C_3$, $\lambda_0=L+2$, and use Lemma 4.2 with $K=2$, $s=2r$, $\ell=2Lr$. By Lemma 4.2 (ii), outside an event of probability at most $C(r+e^{-nr/C})$ we have $\frac1{4\pi}\int(\varphi(Y_y^+)+\varphi(Y_y^-))dy\le4\epsilon$. As $\varphi(Y)=1$ for $Y\ge\frac34$, the set of all $y$ with $Y_y^+\ge\frac34$ or $Y_y^-\ge\frac34$ then has area at most $16\pi\epsilon\le1$. So by the claim (with $2r$ in place of $r$) the set $\mathcal Y$ of all $y$ for which $B(y,2\lambda_0r)$ meets a nodal component of diameter at least $2r$ has area at least $4\pi-1$. Let $y_1,\dots,y_J$ be a maximal set of points of $\mathcal Y$ with mutual distances at least $5\lambda_0r$. The closed discs of radius $5\lambda_0r$ about them cover $\mathcal Y$, so $J\ge\frac{4\pi-1}{25\pi\lambda_0^2}r^{-2}$. Let $\Gamma_i$ be a nodal component of diameter at least $2r$ with a point $x_i\in B(y_i,2\lambda_0r)$. Not all points of $\Gamma_i$ have distance less than $r$ from $x_i$. So the part of $\Gamma_i$ from $x_i$ to the first point at distance $r$ from $x_i$ is an arc whose endpoints have distance $r$, and it lies in $\bar B(x_i,r)\subset B(y_i,(2\lambda_0+1)r)$. As $2(2\lambda_0+1)<5\lambda_0$, these $J$ arcs are disjoint. This is (d). Each of them has length at least $r$, so $\mathcal L_n(r)\ge Jr$, which is the first statement of (c). The second one follows, because the probability is at least $\frac12$ if $r$ and $\frac1{nr}$ are small. $\square$

*Remark.* By the same argument, for every $\delta>0$ the set of all $y$ whose distance to the nodal components of diameter at least $r$ exceeds $C_\delta r$ has area at most $\delta$, with probability at least $1-C_\delta(r+e^{-nr/C_\delta})$.

## 6. Proof of Theorem 1

Let $K,\eta,r,n$ be as in the theorem, with a large absolute constant $C$ in the hypotheses. Let $p=p_n(r,Kr)\ge\eta$,
$$\ell=\frac r4,\qquad L=\frac{16C_3K}\eta,\qquad s=\frac\ell L=\frac{\eta r}{64C_3K} .$$
Then $\ell\le\frac1{20}$, $ns\ge1$, and $Kns=\frac{\eta nr}{64C_3}\ge C_3\log\frac{32}\eta$. So Lemma 4.2 can be used with $\epsilon=\frac\eta{16}$. Let $U_y$ be the indicator of the event that $\{f_n>0\}$ has a circuit in $A(y;r,Kr)$.

**Step 1 (geometry).** *Let $U_y=1$ and $Y_y^+<\frac34$, and let $0$ be a regular value of $f_n$. Then there is a nodal component $\Gamma_y\subset B(y,Kr)$ with $s\le\operatorname{diam}\Gamma_y\le2Kr$.* Let $E_+$ be a circuit of $\{f_n>0\}$ in $A(y;r,Kr)$, and let $D$ be the component of $\mathbb S^2\setminus E_+$ that contains $B(y,r)$. The connected set $\mathbb S^2\setminus\bar B(y,Kr)$ lies in the other component; so $D\subset\bar B(y,Kr)$, and $D\subset B(y,Kr)$ since $D$ is open. As $Y_y^+<\frac34$, there is $x\in B(y,\ell)$ with $Q_x^+=0$. By Lemma 4.1 (ii) there is a connected set $E_-\subset\{f_n<0\}\cap A(x;s,Ks)$ of diameter at least $s$. Since $\ell+Ks\le\frac r2$, $E_-\subset B(y,r)\subset D$. Lemma 3.3 (ii) gives the claim.

**Step 2 (mean).** By Lemma 4.2 (i) $\mathbb P(U_y=1,\ Y_y^+<\frac34)\ge\eta-\frac\eta{16}$ for every $y$. Let $y_1,\dots,y_J$ be a maximal set of points of $\mathbb S^2$ with mutual distances at least $2Kr$. The discs $B(y_i,Kr)$ are disjoint, so the components $\Gamma_{y_i}$ of Step 1 are different. The closed discs of radius $2Kr$ about the $y_i$ cover $\mathbb S^2$, and each has area at most $4\pi K^2r^2$. So $J\ge\frac1{K^2r^2}$, and $\mathbb EN_n[s,2Kr]\ge\frac{15\eta}{16K^2}r^{-2}$.

**Step 3 (probability).** Let $M=\lceil2C_1Knr\rceil$ and let $\hat U_y$ be defined as $U_y$, with $P_M^yf_n$ in place of $f_n$. By Lemma 3.4 $\mathbb E|U_y-\hat U_y|\le\epsilon_r:=C_1e^{-2c_1Knr}$. We may assume $\epsilon_r\le\frac p{16}$; otherwise the claim is trivial for large $C$. By Lemma 3.5 (i) the variance of $\frac1{4\pi}\int\hat U_ydy$ is at most $\frac{2M+1}{2n+1}\mathbb E\hat U_y\le CKrp$, and its mean is at least $\frac{15p}{16}$. So
$$\mathbb P\Bigl(\frac1{4\pi}\int U_ydy\le\frac{3p}4\Bigr)\le\mathbb P\Bigl(\frac1{4\pi}\int|U_y-\hat U_y|dy\ge\frac p{16}\Bigr)+\mathbb P\Bigl(\frac1{4\pi}\int\hat U_ydy\le\frac{13p}{16}\Bigr)\le\frac{16\epsilon_r}p+\frac{CKrp}{(p/8)^2} .$$
By Lemma 4.2 (ii) $\frac1{4\pi}\int\varphi(Y_y^+)dy\le\frac\eta8$ outside an event of probability at most $\frac C\eta(r+e^{-nr/C})$, and $\varphi(Y)=1$ for $Y\ge\frac34$. So outside an event of probability at most $\frac C\eta(Kr+e^{-nr/C})$ the set $\mathcal G=\{y:U_y=1,\ Y^+_y<\frac34\}$ has area at least $4\pi(\frac{3\eta}4-\frac\eta8)=4\pi\cdot\frac{5\eta}8$. Let $y_1,\dots,y_J$ be a maximal set of points of $\mathcal G$ with mutual distances at least $2Kr$. As in Step 2 the $\Gamma_{y_i}$ are different, and $4\pi\cdot\frac{5\eta}8\le J\cdot4\pi K^2r^2$. So $J\ge\frac{5\eta}{8K^2}r^{-2}$. $\square$

*Remarks.* 1. The idea: a positive circuit at the scale $r$ and a negative connected set at a much smaller scale are enough, and the second one costs nothing, because the field cannot show only one sign at most places. The earlier argument (sheet N091, item (3)) needs circuits of both signs in the same annulus; this is only guaranteed if $p_n>\frac12$. 2. No positivity of correlations, no decay of correlations between two given discs and no crossing estimate is used. 3. The threshold is natural: if a nodal component of diameter at most $Kr$ surrounds $B(y,r)$, then a curve close to it is a circuit of $\{f_n>0\}$ in $A(y;\frac r2,2Kr)$.

## 7. Proof of Theorem 2

The proof is that of Theorem B of `nodal-whole-plane`, on the sphere. Let $x\in\mathbb S^2$, and let $z_1,\dots,z_m$, $z_{m+1}=z_1$, be equidistant points on the circle $\{d(x,\cdot)=(K+1)r\}$. This circle has length $2\pi\sin((K+1)r)\le mr$, so $d(z_i,z_{i+1})\le r$. Let $G_i$ be the event that $\{f_n>0\}$ crosses $A(z_i;r,Kr)$, and $H_i$ the event that at most one component of $\{f_n>0\}\cap A_i'$, $A_i'=A(z_i;2r,(K-1)r)$, meets both boundary circles of $A_i'$. By Lemma 3.1 $\mathbb P(G_i^c)=p_n(r,Kr)$, and $\mathbb P(H_i^c)=a_n(2r,(K-1)r)$.

*Claim: on $\bigcap_i(G_i\cap H_i)$ the set $\{f_n>0\}$ has, up to a null event, a circuit in $A=A(x;r,(2K+1)r)$.* On $G_i$ let $\gamma_i\subset\{f_n>0\}$ be a path in $A(z_i;r,Kr)$ from one boundary circle to the other. Since $\bar B(z_{i+1},r)\subset\bar B(z_i,2r)$ and $\bar B(z_i,(K-1)r)\subset\bar B(z_{i+1},Kr)$, both $\gamma_i$ and $\gamma_{i+1}$ contain sub-paths that connect the boundary circles of $A'_i$ inside $A'_i$. By $H_i$ these lie in the same component of $\{f_n>0\}\cap A'_i$. So there is a path $\beta_i\subset\{f_n>0\}\cap A'_i$ from a point $b_i\in\gamma_i$ to a point $a_{i+1}\in\gamma_{i+1}$. Let $\Gamma\subset\{f_n>0\}$ be the closed curve that consists, for $i=1,\dots,m$, of the part of $\gamma_i$ from $a_i$ to $b_i$ and of $\beta_i$ (with $a_1=a_{m+1}$). Its part $\Gamma_i$ from $a_i$ to $a_{i+1}$ lies in $D_i=\bar B(z_i,Kr)$. We have $D_i\subset A$, because $d(x,z_i)=(K+1)r$.

We use the central projection of the open hemisphere about $x$ onto the tangent plane at $x$. It maps geodesics to straight lines and $x$ to $0$. As $Kr<\frac\pi2$, $D_i$ is geodesically convex, so its image is convex, and it does not contain $0$. So $\Gamma_i$ is homotopic in $D_i$, with fixed endpoints, to the geodesic segment $[a_i,a_{i+1}]$. If $a_i$ moves along $[a_i,z_i]$ and $a_{i+1}$ along $[a_{i+1},z_{i+1}]$, the segment between them stays in $D_i$, because $a_i,z_i,a_{i+1},z_{i+1}\in D_i$ (note $a_{i+1}\in A_i'$). So $\Gamma$ is homotopic, in the projection without $0$, to the regular polygon with vertices $z_1,\dots,z_m$, and its winding number about $0$ is $1$. Suppose that $\{f_n<0\}$ crosses $A$. Then there is a path in $A\setminus\Gamma$ from the inner to the outer boundary circle. The winding number of $\Gamma$ is constant along this path. It is $1$ at the start, because $\Gamma$ does not meet $B(x,r)$, and $0$ at the end, because $\Gamma\subset\bar B(x,(2K+1)r)$. This is a contradiction. So $\{f_n<0\}$ does not cross $A$, and Lemma 3.1 gives the circuit.

Let $p=p_n(r,(2K+1)r)$. A circuit in $A(x;r,Kr)$ is a circuit in $A$, so $p_n(r,Kr)\le p$. By the claim
$$1-p\le\sum_{i=1}^m\bigl(\mathbb P(G_i^c)+\mathbb P(H_i^c)\bigr)\le m\,p+m\,a_n(2r,(K-1)r),$$
which is the inequality. Let $a_n(2r,(K-1)r)\le\frac{1-\delta}m$. Then $p\ge\eta:=\frac\delta{1+m}\ge\frac\delta{10K}$, since $1+m\le2\pi(K+1)+2\le10K$ for $K>3$. We apply Theorem 1 with $2K+1\le3K$ in place of $K$ and with this $\eta$. This gives the second statement. $\square$

## 8. Proofs of Corollary 4 and Proposition 5

*Corollary 4 (a).* Let $r=n^{-\alpha}$. In the second case let $K\in(3,n^\varepsilon]$; Theorem 2 with $\delta=n^{-\varepsilon}$ gives $p_n(r,(2K+1)r)\ge\frac{n^{-\varepsilon}}{10K}\ge\frac{n^{-2\varepsilon}}{10}$. As $p_n(r,\cdot)$ is nondecreasing, in both cases $p_n(r,K'r)\ge\eta:=n^{-3\varepsilon}$ with $K'=n^{2\varepsilon}$, for large $n$. If $\varepsilon$ is small compared with $\alpha$ and $1-\alpha$, the conditions $r\le\frac1{CK'}$ and $nr=n^{1-\alpha}\ge C\frac{K'}\eta\log\frac2\eta$ hold for large $n$, and Theorem 1 gives $\mathbb EN_n[\frac{n^{-5\varepsilon}}Cn^{-\alpha},2n^{2\varepsilon}n^{-\alpha}]\ge\frac12n^{2\alpha-7\varepsilon}$. Choose $\varepsilon\le\frac\delta8$. The last statement is Theorem 1 with fixed $K$ and $\eta$.

*Corollary 4 (b).* Let $C_0$ be the constant of Theorem 1, and let $n_0(\alpha)$ be such that $n^{1-\alpha}\ge\log(2n^\alpha)$ for $n\ge n_0(\alpha)$. Let $K\ge2$, $r\le\frac1{C_0K}$, and suppose that $\eta:=p_n(r,Kr)>C_0K\frac{n^{-\alpha}}r$. Then $\eta>C_0^2K^2n^{-\alpha}\ge n^{-\alpha}$, so $C_0\frac K\eta\log\frac2\eta\le rn^\alpha\log(2n^\alpha)\le nr$. So Theorem 1 applies. As $\frac{\eta r}{C_0K}\ge n^{-\alpha}$, it gives $B\ge\mathbb EN_n[n^{-\alpha},\infty)\ge\frac\eta{2K^2r^2}$, that is, $\eta\le2BK^2r^2$. So always $p_n(r,Kr)\le\max(2BK^2r^2,C_0Kn^{-\alpha}/r)$.
If $\mathbb EN_n[n^{-\alpha},\infty)$ does not tend to infinity, there are $B\ge1$ and infinitely many $n$ with $\mathbb EN_n[n^{-\alpha},\infty)\le B$. For $r\in[n^{-\alpha+\varepsilon},n^{-\varepsilon}]$ the bound is $O(n^{-\varepsilon})$ for fixed $K$. The statement on crossings is Lemma 3.1, and the last one follows from Theorem 2 and the bound for $p_n(r,(2K+1)r)$. $\square$

*Proposition 5.* We may assume $R\ge1$ and $n\ge n_0$. The zeros of $J_1$ are the extremal points of $J_0$; consecutive ones have distance at most $4$, the smallest positive one is smaller than $4$, and at a zero $t$ of $J_1$, $|J_0(t)|\ge c_2t^{-1/2}$, with alternating signs. So there are consecutive zeros $t_1<t_2$ of $J_1$ in $[R,R+8]$. Let $\nu=n+\frac12$ and $\theta_i=\frac{t_i}\nu$. By Hilb's formula (G. Szegő, *Orthogonal polynomials*, Theorem 8.21.6) $P_n(\cos\theta)=\sqrt{\theta/\sin\theta}\,J_0(\nu\theta)+O(\theta^{1/2}n^{-3/2})$ for $\frac1n\le\theta\le\frac\pi2$. The error at $\theta_i$ is $O(R^{1/2}n^{-2})$, which is small compared with $R^{-1/2}$. So $P_n(\cos\theta_1)$ and $P_n(\cos\theta_2)$ have opposite signs and absolute values at least $\frac{c_2}2t_2^{-1/2}$.
Let $y\in\mathbb S^2$, $\mathcal C_i=\{d(y,\cdot)=\theta_i\}$, and let $h=\lambda P_n(\cos d(y,\cdot))$, so $\|h\|=|\lambda|$ in the norm of $\mathcal H_n$. For $a>0$ choose $\lambda$ with $|\lambda|\le CaR^{1/2}$ such that $h\ge a$ on $\mathcal C_1$ and $h\le-a$ on $\mathcal C_2$. Let $\mathcal E=\{v\in\mathcal H_n:|v|<a\text{ on }\mathcal C_1\cup\mathcal C_2\}$. The two circles are covered by $k\le CR$ arcs of length at most $\frac1n$. By interior elliptic estimates on discs of radius $\frac1n$ (as in Step 2 in the proof of Lemma 3.4) the mean of $\sup|f_n|$ over such an arc is bounded, so for a suitable absolute constant $a$ it is smaller than $a$ with probability at least $\frac12$. The $k$ events are given by symmetric convex sets, so by the Gaussian correlation inequality (T. Royen, Far East J. Theor. Stat. 48 (2014); R. Latała, D. Matlak, 2017) $\mathbb P(f_n\in\mathcal E)\ge2^{-k}$. By the Cameron–Martin formula and the symmetry of $\mathcal E$
$$\mathbb P(f_n-h\in\mathcal E)=\mathbb E\bigl[\mathbf 1_{\mathcal E}(f_n)\,e^{-\langle h,f_n\rangle-\|h\|^2/2}\bigr]=e^{-\lambda^2/2}\,\mathbb E\bigl[\mathbf 1_{\mathcal E}(f_n)\cosh\langle h,f_n\rangle\bigr]\ge e^{-\lambda^2/2}2^{-k}\ge e^{-CR} .$$
On this event $f_n>0$ on $\mathcal C_1$ and $f_n<0$ on $\mathcal C_2$. By Lemma 3.3 a nodal component $\Gamma$ separates $\mathcal C_1$ from $\mathcal C_2$. It does not meet the circles, and it lies between them, since otherwise the closed annulus $A(y;\theta_1,\theta_2)$ would connect them in $\mathbb S^2\setminus\Gamma$. It is a circuit-like curve in $A(y;\theta_1,\theta_2)$: it separates the two boundary circles. So by Lemma 3.2 (ii) its diameter is at least $2\theta_1\ge\frac Rn$. There are at least $c(\frac nR)^2$ points $y$ for which the discs $B(y,\theta_2)$ are disjoint, and different discs give different components. This proves the first statement. For $R=c_\varepsilon\log n$ with $Cc_\varepsilon\le\frac\varepsilon2$ the bound is at least $n^{2-\varepsilon}$ for large $n$. $\square$

*Remark (the random plane wave).* The proofs of Theorems 1, 2 and 3 work for the random plane wave $F$ and for every isotropic Gaussian field on $\mathbb R^2$ with spectral measure in an annulus $\{a\le|\omega|\le b\}$, $0<a\le b<\infty$, with densities in place of numbers; the plane version of Lemma 3.5 (ii) is Lemma 2.2 of `nodal-large-components/blind_reconstruction_A.md`. For instance: if the density of the components of $\{F=0\}$ of diameter at least $R$ is $\lambda_R$, then $\mathbb P(\{F>0\}\text{ has a circuit in }R'\le|x|\le KR')\le CK\max(K\lambda_RR'^2,\frac R{R'})$ for $R'\ge R$, $R\ge C\log R'$. We do not use this.

## 9. Proof of Proposition 6

(a) Let $\Phi_k\in\mathcal H_n^{\otimes k}$ be the symmetric chaos kernels of $\mathcal O$. The conditional expectation has the kernels $(P_M^z)^{\otimes k}\Phi_k$, so
$$\operatorname{Var}\bigl(\mathbb E[\mathcal O\mid P_M^zf_n]\bigr)=\sum_{k\ge1}k!\,\|(P_M^z)^{\otimes k}\Phi_k\|^2\le\sum_{k\ge1}k!\,\bigl\langle(P_M^z\otimes I)\Phi_k,\Phi_k\bigr\rangle .\tag{9.1}$$
The mean of $P_M^z$ over $z\in\mathbb S^2$ is $\int\pi(g)P_M^o\pi(g)^{-1}dg=\frac{2M+1}{2n+1}I$ by Step 2 in the proof of Lemma 3.5.

(b) Let $\Phi_k$ be the kernels of $\mathcal G$. They lie in $(P_M^o\mathcal H_n)^{\otimes k}$ and are invariant under $\pi(\kappa)^{\otimes k}$ for the rotations $\kappa$ about $o$. So $\|(P_{M'}^z\otimes I)\Phi_k\|=\|(P_{M'}^{\kappa z}\otimes I)\Phi_k\|$ for all $\kappa$. Let $T$ be the mean of $P_{M'}^{\kappa z}$ over $\kappa$. By (9.1), with $M'$ in place of $M$, the variance in (b) is at most $\sum_kk!\langle(T\otimes I)\Phi_k,\Phi_k\rangle\le t\operatorname{Var}\mathcal G$, where $t=\|P_M^oTP_M^o\|$. The symmetric operator $T$ commutes with the rotations about $o$. So it acts on the harmonics of order $\pm m$ as a multiple $t_m$ of the identity, and $t=\max_{0\le m\le M}t_m$.

Let $Y=h(\theta)e^{im\phi}$ be a harmonic of order $m\le M$ about $o$ and $y=\sqrt{\sin\theta}\,h$. Let $\varsigma=\frac{9M'}n$. By fact (a) in Section 3.4, applied about $\kappa z$,
$$t_m\|Y\|^2=\int\|P_{M'}^{\kappa z}Y\|^2d\kappa\le C\frac n{M'}\int\Bigl(\int_{B(\kappa z,\varsigma)}|Y|^2\Bigr)d\kappa .$$
A given point at distance $\theta\in[d-\varsigma,d+\varsigma]$ from $o$ lies in $B(\kappa z,\varsigma)$ for a set of $\kappa$ of measure at most $C\frac\varsigma d$. So the right side is at most $C\frac n{M'}\cdot\frac\varsigma d\int_{d-\varsigma}^{d+\varsigma}2\pi y^2d\theta$. If the constant in the hypothesis is large, then $[d-\varsigma,d+\varsigma]\subset[\frac{\pi M}\nu,\frac\pi2]\cap[\frac1\nu,\frac\pi2]$ and $n\ge n_0$. In the notation of Section 3.4, $y^2\le\frac{4E_*}{3\nu^2}$ on this interval, and $\int_0^\pi y^2\ge\frac{cE_*}{\nu^2}$; for $m\ne0$ the second bound follows from the computation in (a) there with $J=[\frac{\pi M}\nu,\frac\pi2]$, whose length is at least $\frac12$. So $\int_{d-\varsigma}^{d+\varsigma}2\pi y^2d\theta\le C\varsigma\|Y\|^2$, and $t_m\le C\frac n{M'}\cdot\frac{\varsigma^2}d\le C\frac{M'}{nd}$. The last statement is the Cauchy–Schwarz inequality for $\operatorname{Cov}(\mathcal G,\mathcal H)=\operatorname{Cov}(\mathbb E[\mathcal G\mid P_{M'}^zf_n],\mathcal H)$. $\square$

*Remarks.* 1. Crossing, circuit and arm events in annuli about $o$ are invariant under the rotations about $o$. So by (b) such events at the scale $r$ about points at distance $d$ have correlation at most $C(r/d)^{1/2}$, up to exponentially small errors. Without the invariance this is false: two wave packets that travel along the line through both discs are strongly correlated. The exponent $\frac12$ cannot be improved for all $\mathcal G$, $\mathcal H$: take $\mathcal G=f_n(o)$, $\mathcal H=f_n(z)$. 2. (a) says that the field in a small disc has little influence on any given functional, for most positions of the disc. 3. For the plane wave the same proof gives both statements with averages over large discs in (a).

## 10. Bearing on the question, and what stays open

1. *Exponent.* The conjectured order of the number of nodal components of diameter about $n^{-\alpha}$ is $n^{2\alpha+o(1)}$. By Corollary 4 (a) the lower bound follows from a very weak form of a Russo–Seymour–Welsh estimate: circuits around discs of radius $n^{-\alpha}$, in annuli of ratio $n^\varepsilon$, with probability at least $n^{-\varepsilon}$. The sheet had this only for probabilities larger than $\frac12$. For critical percolation the corresponding probability is bounded below, and the four-arm probability in an annulus of ratio $\lambda$ is $\lambda^{-5/4+o(1)}$, far below $\frac1m\asymp\frac1\lambda$.
*Numerical illustration (no part of a proof;* `nodal-whole-plane/code_A/four_arms.py`*).* For the random plane wave circuits in $A(0;4,64)$ have probability about $0.12$, and the data fit $1-1.17\,\lambda^{-5/48}$ for the ratio $\lambda$. If this law holds at all scales, the probability exceeds $\frac12$ only for ratios larger than about $3500$, while Theorem 1 can be used with ratio $16$ and $\eta\approx0.1$.
2. *Growth.* It is not proved that $\mathbb EN_n[n^{-\alpha},\infty)\to\infty$ for a fixed $\alpha<1$. By Corollary 4 (b) this can fail only if circuits have polynomially small probability at all scales between $n^{-\alpha}$ and $1$. Then boundedly many long nodal components would pass near almost every point.
3. *Arcs and length.* If one counts long arcs in place of long components, the conjectured order $r^{-2}$ is a lower bound without any hypothesis (Theorem 3 (d)). What is missing is the information that these arcs belong to many components. Theorem 3 (c) answers the question whether the components of diameter less than $n^{-\alpha}$ can carry all of the nodal length: no, the others have length at least $cn^\alpha$. (The total length is of order $n$. In the percolation picture the components of diameter at least $n^{-\alpha}$ have length about $n^{3/4+\alpha/4}$, so this bound is not sharp.)
4. *Why soft arguments stop here (heuristic).* Take a fine triangulation of the sphere, a uniform spanning tree of it and the dual tree, apply a random rotation, and colour thin neighbourhoods of the two trees $+$ and $-$, with a fair choice of the signs. There is one interface component. Nearly all annuli are crossed by both colours, the law is invariant under rotations and under the exchange of colours, and averages of local observables concentrate. So everything used in Theorems 1–3 holds, and the number of long components is one. To exclude this picture for $f_n$ one has to use more of the Gaussian structure.
5. *What was tried in this case.* The field has a property that the tree does not have: the value at a saddle point can be changed at a bounded cost, since $f\mapsto f-2f(z)P_n(\cos d(z,\cdot))$ preserves the law; and if $k$ saddle points with four long arms could be switched independently, there would be at least $ck$ long components. (Half of the vertices of the planar graph with these saddle points as edges, or of its dual graph, have bounded degree and are isolated with probability bounded below.) The difficulty can be stated for one annulus $A$. Let $b(f)=\sup\{u:\{f>u\}\text{ has a circuit in }A\}$, so $p_n=\mathbb P(b(f_n)>0)$. The function $b$ is 1-Lipschitz for the maximum norm and for the norm of $\mathcal H_n$. In the bad case $b(f_n)<0$ outside an event of polynomially small probability. Heuristically, the level at which circuits appear is then shifted to the negative side by much more than its typical fluctuation, and many saddle points, about $\log n$ or more, have to be switched at the same time to produce one circuit. Then the bounded cost of one switch does not help. A crossing estimate of Russo–Seymour–Welsh type is what excludes this for models with positive association. **Smallest missing lemma:** $\mathbb P(b(f_n)>0)\ge n^{-\varepsilon}$ for one annulus of ratio $n^\varepsilon$ at the scale $n^{-\alpha}$. A bound $p_n(r,Kr)\ge(nr)^{-x}$ with a fixed $x<1$ would already give growth for $\alpha>\frac{3x}{2+x}$, by Corollary 4 (b) with $r=n^{-\beta}$, $\beta$ slightly larger than $\frac x{2+x}$.
6. *The upper bound* $Cn^{1+\alpha-c(1-\alpha)}$ of the sheet is not changed.

## 11. Literature and verdict

*Read or used:* Nazarov–Sodin (arXiv:1003.4237), Question 6.2; Muirhead–Rivera–Vanneuville (arXiv:2010.11770), introduction: no crossing or circuit estimate is known at level $0$ for the random plane wave; Beffara–Gayet (arXiv:1605.08605), Vernotte (arXiv:2410.01453): fields with fast decay of correlations; Eremenko–Jakobson–Nadirashvili, Ann. Inst. Fourier 57 (2007): for odd $n$ there is one antipodally invariant nodal component, for even $n$ one invariant nodal domain. For odd $n$ this gives one component of diameter $\pi$; for even $n$ it gives no long component. *Searched on 22 December 2026* (arXiv: nodal components and diameter, spherical harmonics and percolation, random plane wave and percolation, long nodal lines, large components of level sets of Gaussian fields, box crossing and nodal domains, four arms and Gaussian fields; and the searches recorded on the sheet): no lower bound for the number, the density or the length of long nodal components of random spherical harmonics or random plane waves.

- Theorem 1, Corollary 4: **new as far as we can tell.** Averaging arguments for one observable are standard; the uniform decorrelation of averages (Lemma 3.5) is from `nodal-large-components`.
- Theorem 2: the first part is Theorem B of `nodal-whole-plane` on the sphere; the gluing of crossings by uniqueness is a standard device of static renormalization (Pisztora 1996, Antal–Pisztora 1996). The second part is new as far as we can tell.
- Theorem 3: **new as far as we can tell**; the remark on antipodal pairs in (b) is elementary.
- Proposition 5: the barrier method of Nazarov and Sodin; we know no reference for this statement, but it is routine.
- Proposition 6: elementary; we did not find it in this form.

## 12. Steps an auditor should attack hardest

1. **Lemma 3.5 (ii)** and the facts (a), (b) on Legendre functions: uniformity in $n$, $M$, $\ell$ and in the complexity of the observable; the use of only one variable of each chaos kernel.
2. **Lemma 4.1 (i)**: $Q_x^+$ asks for *no crossing and no circuit* of $\{f_n<0\}$ in one annulus. Check the use of duality, and that $f_n\to-f_n$ exchanges the two events.
3. **Step 1 in Section 6**: $\Gamma_y$ lies in $B(y,Kr)$ and has diameter at least $s$, so different $y_i$ give different components. Lemma 3.3 (ii).
4. **Lemma 3.4**: the homeomorphism of the annulus; circles of radius $\ge\frac1n$; the probability $e^{-cn\rho}$; and in Lemma 4.2 (ii) that $\varphi(\tilde Y_y)$ is a function of $P_{M'}^yf_n$ alone, invariant under rotations about $y$.
5. **The dependence on $\eta$ and $K$ in Theorem 1**, on which Corollary 4 rests: $L=16C_3K/\eta$ in Lemma 4.2.
6. **Corollary 4 (b)**: the case distinction $\eta>C_0Kn^{-\alpha}/r$.
7. **Theorem 3**: the separating component is long and meets the disc, but different discs may give the same component. That is why (d) counts arcs and not components.
8. **Section 7**: the winding number on the sphere, and $D_i\subset A$. **Proposition 5**: the shift $h$ and the correlation inequality. **Proposition 6 (b)**: the role of the invariance under rotations.

## 13. Proposed text for the sheet

To be inserted in Section "Our progress" of N091 after item (3). Under "What remains open" replace "every nontrivial lower bound" by "an unconditional lower bound for the number of nodal components of diameter about $n^{-\alpha}$, $\alpha<1$, that tends to infinity".

```latex
\begin{itemize}
\item[(4)] \emph{Circuits with small probability are enough.} Let $p_n(r,Kr)$ be the probability that $\{f_n>0\}$ contains a closed curve in the annulus $\{y:r\le d(x,y)\le Kr\}$ that surrounds $x$. There is an absolute constant $C$ such that
for $K\ge2$, $r\le\frac1{CK}$, $0<\eta\le p_n(r,Kr)$ and $nr\ge C\frac K\eta\log\frac2\eta$ the mean number of nodal components with diameter in $[\frac{\eta r}{CK},2Kr]$ is at least $\frac\eta{2K^2}r^{-2}$. So if for every $\varepsilon>0$ and all
large $n$ we have $p_n(n^{-\alpha},n^{-\alpha+\varepsilon})\ge n^{-\varepsilon}$, then the mean number of nodal components of diameter $n^{-\alpha+o(1)}$ is at least $n^{2\alpha-o(1)}$, the conjectured order. For this it is enough that for some
$K\in(3,n^\varepsilon]$ at least four nodal arcs cross $\{2n^{-\alpha}\le d(x,y)\le(K-1)n^{-\alpha}\}$ with probability at most $(1-n^{-\varepsilon})/\lceil2\pi(K+1)\rceil$. None of these conditions is known.
\item[(5)] \emph{If the mean number of nodal components of diameter at least $n^{-\alpha}$ does not tend to infinity,} then along a sequence of degrees circuits have polynomially small probability at all scales between $n^{-\alpha}$ and $1$:
$p_n(r,Kr)=O(n^{-\varepsilon})$ for $n^{-\alpha+\varepsilon}\le r\le n^{-\varepsilon}$ and fixed $K$. So there the nodal domains of both signs cross almost all annuli.
\item[(6)] \emph{Without any hypothesis.} For $r\le\frac1C$, $nr\ge C$ and $1\le\lambda\le\frac1{Cr}$ a disc of radius $\lambda r$ meets a nodal component of diameter at least $r$ with probability at least $1-C(\frac1\lambda+e^{-nr/C})$. With
probability $1-O(n^{-\alpha})$ the nodal components of diameter at least $n^{-\alpha}$, $0<\alpha<1$, contain at least $c\,n^{2\alpha}$ disjoint arcs of span $n^{-\alpha}$; so they have total length at least $c\,n^\alpha$. (For arcs in place of
components the conjectured order is therefore a lower bound.) The mean number of nodal components of diameter at least $\frac Rn$ is at least $c(\frac nR)^2e^{-CR}$
for $1\le R\le cn$; so for diameters at least $c_\varepsilon\frac{\log n}n$ it is at least $n^{2-\varepsilon}$.
\end{itemize}

\noindent\emph{Proof of (4) and (5).} Let $s=\frac{\eta r}{C'K}$ with a large absolute constant $C'$. Say that only the sign $+$ is seen from $x$ if $\{f_n<0\}$ neither crosses the annulus $\{s\le d(x,y)\le Ks\}$ nor contains a circuit in it. By planar duality
\emph{only} $+$ and \emph{only} $-$ exclude each other, so by symmetry each has probability at most $\frac12$. By the second step of the proof of (1) the average of this observable over a disc of radius $\frac r4$ has variance at most $CKs/r$. So with
probability at least $1-\frac\eta2$ the disc of radius $\frac r2$ about a given point $y$ contains a connected subset of $\{f_n<0\}$ of diameter at least $s$. If there is also a circuit of $\{f_n>0\}$ in $\{r\le d(y,\cdot)\le Kr\}$, which happens with
probability at least $\eta$, then it encloses this set, and the outer boundary of its nodal domain is a nodal component of diameter between $s$ and $2Kr$ in the disc of radius $Kr$ about $y$. At least $(Kr)^{-2}$ such discs are disjoint, and they
give different components. This is the first statement of (4). The second one is the choice $\eta=n^{-\varepsilon}$, $K=n^\varepsilon$. The statement on four arms follows from it and from item (4) of the sheet N093, whose proof works on the sphere. For (5) let $B$ be a
bound for the mean number. If $\frac{\eta r}{CK}\ge n^{-\alpha}$, where $\eta=p_n(r,Kr)$, then (4) gives $\frac\eta{2K^2r^2}\le B$. So in any case $p_n(r,Kr)\le CK\max(BKr^2,n^{-\alpha}/r)$. $\square$

\smallskip\noindent\emph{Proof of (6).} As in the last proof, a disc of radius $\lambda r$ contains, with probability at least $1-C(\frac1\lambda+e^{-nr/C})$, connected sets of diameter at least $r$ of both signs. They are separated by a nodal component. This
component has diameter at least $r$, because each side of it contains a set of diameter at least $r$, and it meets the disc. For a large constant $\lambda$ it follows that most of the sphere has distance less than $\lambda r$ from the nodal components of diameter at
least $2r$. So one finds $cr^{-2}$ disjoint discs of radius $C\lambda r$ that contain an arc of span $r$ of such a component; the probability $1-O(n^{-\alpha})$ comes from averages over the whole sphere. The last statement is the barrier method of \cite{NS10}: shift $f_n$ by a multiple of size $\asymp\sqrt R$ of the zonal function
$P_n(\cos d(y,\cdot))$, which has different signs on two neighbouring circles of radius about $\frac Rn$. $\square$
```

## Errata after the audit (added by the recorder, 22 December 2026, 08:20 PT; nothing above this line was changed)

From `audit_hostile_A.md`, Section 4, and from the reading of the literature while recording. No statement changes in substance and no proof changes.

1. *Lemma 3.4.* Add the hypothesis $\rho_2\le\frac\pi2$. (It holds in all applications.)
2. *First paragraph, (i).* "of diameter about $r$" means: of diameter between $\frac{\eta r}{CK}$ and $2Kr$.
3. *Corollary 4 (a), last statement.* Here $K\ge2$.
4. *Theorem 3 (b).* The antipodal pairs for even $n$ are known: A. Eremenko, D. Jakobson, N. Nadirashvili, Ann. Inst. Fourier 57 (2007), 2345–2360, Section 1 ("even eigenfunctions have only even components in their nodal sets").
5. *Proposition 5.* For fixed $R$ the statement is contained in substance in D. Beliaev, I. Wigman, *Volume distribution of nodal domains of random band-limited functions*, Probab. Theory Related Fields 172 (2018), 453–492, Theorem 1.1. This replaces "we know no reference for this statement" in Section 11.
6. *Section 10, item 1.* "far below $\frac1m$" is true for very large ratios $\lambda$ only (about $10^7$, if the four-arc probability is $4.7\,\lambda^{-5/4}$ as in the simulations).
7. *Section 10, item 4.* For even $n$ the test model has to be taken on the projective plane (a spanning tree and its complement); it then has two interface components.
8. *Section 13.* The reference to item (4) of the sheet N093 is wrong. The sheet N091 contains a short proof of the four-arc criterion instead.
9. *Section 10, item 5, last sentence.* The condition $x<1$ is not needed, and $\alpha>\frac x{2+x}$ is enough, by Corollary 4⁺ in Section 10 of `blind_reconstruction_A.md` (one author; see `AUDIT.md`).
