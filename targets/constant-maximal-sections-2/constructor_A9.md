Curated by Paata Ivanisvili

# N110: symmetries on a subspace with orbits of codimension one: the last two groups. Uniqueness of the maximal section

Problem id: N110. Constructor A, ninth file, Wednesday 30 December 2026, 1:55 AM PT. It continues `constructor_A5.md` ([A5]) and uses the verified folder `targets/maximal-sections-cartan`: [C1], [C3], [C4], [C5] = its `constructor_A.md`, `constructor_A3.md`, `constructor_A4.md`, `constructor_A5.md`.

**Status: PARTIAL for N110.** Corollary 28 (b) of [A5] had two exceptions: $\dim E=14$ with $Sp(3)$ and $\dim E=26$ with $F_4$, if $E\ne\mathbb R^d$. They are removed here (Theorem 39). So a counterexample is not invariant under any group that acts on some subspace $E$, $\dim E\ge3$, with an orbit of codimension at most one in the sphere of $E$, and trivially on $E^\perp$ (Corollary 40).
Proposition 41 is a simple remark on route (2) of the brief: for bodies with constant projections the largest section is unique in *every* direction; so constructions in which directions have two largest sections are impossible.

## 0. Claims

$\mathbb R^d=E\oplus F$ is an orthogonal decomposition, $S(E)$ the unit sphere of $E$; groups that act on $E$ act trivially on $F$.

> **Theorem 39.** Let $E$ be the space of traceless Hermitian $3\times3$ matrices over $\mathbb H$ with $G=Sp(3)$ ($\dim E=14$), or the space of elements of trace $0$ in the Albert algebra $H_3(\mathbb O)$ with $G=F_4$ ($\dim E=26$); $d\ge\dim E$. Let $K\subset\mathbb R^d$ be a $G$-invariant convex body.
> (a) If there are constants with $P_K=c_2$, $M_K=c_1$ on $S(E)$, then $K$ is invariant under $O(E)$, and $c_1=c_2$. (b) If $P_K$ and $M_K$ are constant on $S^{d-1}$, then $K$ is a ball.

> **Corollary 40.** Let $d\ge3$, let $E\subset\mathbb R^d$ be a subspace with $\dim E\ge3$, and let $\Gamma\subset O(E)$ be a closed group that has an orbit of codimension at most one in $S(E)$. If a convex body $K\subset\mathbb R^d$ is invariant under $\Gamma$ and $P_K,M_K$ are constant, then $K$ is a ball.

> **Proposition 41.** Let $d\ge3$, and let $K\subset\mathbb R^d$ be a convex body with $P_K$ constant. Then for every $u\in S^{d-1}$ there is exactly one $s(u)\in\mathbb R$ with $\operatorname{vol}_{d-1}(K\cap\{\langle x,u\rangle=s(u)\})=M_K(u)$, and $s$ is a continuous odd function on $S^{d-1}$.

**Ledger.** Theorem 39 [proved, given [C1], [C3], [C4], [C5]; exact computer algebra for $\dim E=26$: `code_A5/r26.py` of the folder `maximal-sections-cartan` and `code_A/r26_slices.py` here, rational arithmetic]. Corollary 40 [proved, given [A5]]. Proposition 41 [proved]. From the literature: Borell's inequality (Lemma 42, with a proof), Brunn–Minkowski with the case of equality.

**The idea.** In [C4], [C5] all quantities are integrals over the boundary arc of $K$, and all steps are linear identities, convexity, or the Cauchy–Schwarz inequality. So they hold for the integrals over all slices $K_y=\{x\in E:(x,y)\in K\}$. Only one group of estimates in [C5] uses the maximum of $z$ on the arc; it is replaced by Borell's inequality in $1+\dim F$ variables, whose constants stay bounded when $\dim F\to\infty$.

## 1. Slices

$m=4$ or $8$, $\dim E=3m+2$. $q,q',D,D^+,F(x)$, $u_\varepsilon=\cos\varepsilon\,q+\sin\varepsilon\,q'$ are as in [C3, Section 2] (there $F$ is the cubic form with $F(u_\varepsilon)=-\sin3\varepsilon$; we write $s=F(u)$ for its value, to avoid a confusion with the subspace $F$). For $y$ in the interior $F_K$ of the projection of $K$ to $F$ the slice $K_y\subset E$ is a $G$-invariant convex body, $0\in\operatorname{int}K_y$. By [A5, (1.2)], for $u\in S(E)$
$$P_K(u)=\int_{F_K}P_{K_y}(u)\,dy,\qquad\operatorname{vol}_{d-1}(K\cap\{\langle x,u\rangle=t\})=\int_{F_K}\operatorname{vol}_{\dim E-1}(K_y\cap\{\langle x,u\rangle=t\})\,dy .\tag{1.1}$$
Let $\Omega=\{(\eta,y):y\in F_K,\ \eta_-(y)<\eta<\eta_+(y)\}$ and let $\xi(\eta,y)$, $z(\eta,y)=\xi^2-3\eta^2$ be the functions of [C3, Lemma 15] for $K_y$. The set $\{(\xi,\eta,y):(\xi q+\eta q',y)\in K,\ \xi\ge\sqrt3|\eta|\}$ is convex, $\Omega$ is, up to its boundary, the projection of this set, and $\xi(\eta,y)$ is the largest $\xi$ over $(\eta,y)$. So $\Omega$ is convex, $\xi$ is concave on $\Omega$, and
$$h:=\sqrt z=\big[(\xi-\sqrt3\eta)(\xi+\sqrt3\eta)\big]^{1/2}\ \text{ is concave on }\Omega,\tag{1.2}$$
as a geometric mean of two nonnegative concave functions. *From now on $\int$ without limits is $\int_\Omega\dots\,d\eta\,dy$.*

**The linear relation.** *Let $P_K=c_2$ and $M_K=c_1$ on $S(E)$. Then $N:=M_K-A_K$ is on $S(E)$ a function of $s=F(u)$, of class $C^m$ near $s=0$, $N=0$ at $s=0$, and $c_2-c_1=-\ell_m(N)$, with $\ell_m$ of [C1, (1.1)].*

*Proof.* As for Lemma 22 in [A5]. Let $f_1(x)=\max_{g\in G}\langle gx,q\rangle$ on $E$, a $1$-homogeneous, $G$-invariant function; it is even, because $-q\in Gq$, and $f_1(x)=\langle x,q\rangle$ on the closed chamber $\overline{D^+}$. At a boundary point $(x,y)$ of $K$, $x\in D^+$, with the outer normal $(N_E,N_F)$ we have $N_E\in\overline{D^+}$ ([C3, Lemma 15(a)] for $K_y$). So $f_1(N_E)-\langle\nabla f_1(x),N_E\rangle=0$ almost everywhere on $\partial K$.
Let $\chi_\varrho=\sum_{k\text{ even}}\varrho^k\hat c_k^{-1}(f_1)_k$, $(f_1)_k$ the harmonic components of $f_1|_{S(E)}$, $\hat c_k$ the eigenvalues of the cosine transform of $S(E)$. Its cosine transform is the Poisson integral of $f_1$; as in [A5], (1.3) of [A5] gives $\int_{S(E)}\chi_\varrho(P_K-A_K)d\sigma\to0$ for $\varrho\to1$. By [C1, Lemma 2] $\int\chi_\varrho w\,d\sigma=C_m\sum_i\varrho^{6i}\ell_m(\hat H_{2i})\langle w,\hat H_{2i}\rangle$ for invariant even $w$, $C_m>0$, and this tends to $C_m\ell_m(w)$ if $w\in H^t_{\rm inv}(S(E))$, $t>m+\frac12$ ([C1, Section 4]).
On $S(E)$ $A_K$ is a constant times the spherical Radon transform of $\bar\rho=\int_{F_K}\rho_y^{3m+1}dy$, $\rho_y$ the radial function of $K_y$. The angle between $x$ and $N_E$ is at most $\frac\pi3$, so $|\nabla\rho_y|\le\sqrt3\rho_y$, $\bar\rho$ is Lipschitz, and $A_K|_{S(E)}\in H^t_{\rm inv}$ with $t=1+\frac{3m}2>m+\frac12$. So $\ell_m(c_2-A_K)=0$, and $\ell_m(1)=1$ gives the relation with $N=c_1-A_K$. The regularity of $N$ as a function of $s$ is that of [C2, Lemma 8] (`constructor_A2.md` there).
If $F(u)=0$, then $-u\in Gu$, so the function $t\mapsto\operatorname{vol}_{d-1}(K\cap\{\langle x,u\rangle=t\})$ is even, and by the Brunn–Minkowski theorem its maximum is at $0$. $\square$

**Projection minus central section.** By (1.1) the inequalities [C4, Lemma 25] and [C5, Lemma 30] for the slices give, with $\Lambda=\xi\xi_\eta+\eta=\frac{z_\eta}2+4\eta$,
$$(P_K-A_K)(q)\ge\frac U{40}\int\xi^2z^4\Lambda^2\quad(m=4),\qquad(P_K-A_K)(q)\ge14\,U\mathcal E,\ \ \mathcal E=\int\frac{\xi^6z^8\Lambda^2}{1+r},\ r=\frac{\eta^2}z\quad(m=8),\tag{1.3}$$
and $c_2-c_1=(P_K-A_K)(q)$, since $N(q)=0$.

**The sections near $q$.** The formula [C4, (1.1)] holds for every slice. After integration over $y$ the expansions [C4, (3.2), (3.3)] and [C5, (3.1)–(3.3)] hold for $a(\varepsilon,t)=\operatorname{vol}_{d-1}(K\cap\{\langle x,u_\varepsilon\rangle=t\})$, with the integrals over $\Omega$. Indeed, the part $(p-k)^{m/2-1}$ of the integrand gives polynomials in $t,\sin\varepsilon,\cos^{\pm1}\varepsilon$ with coefficients that are integrals over the arc; this part is exact and linear.
The part $(k-p)_+^{m/2-1}$ is, for *every* slice, bounded by $CT^m\int_0^{z/2}(p^{-1}+p^{-1-m/2})\,p^m\,dp$ with $T=t+2\eta\sin\varepsilon$ and a constant $C$ that does not depend on the slice, and for fixed $(p,\eta,y)$ the scaled integrand converges as in [C4], [C5]. So the dominated convergence theorem on $\{(p,\eta,y)\}$ gives the limit, and the error is $o(\varepsilon^m)$ for $|t|\le c|\varepsilon|$.

## 2. $\dim E=14$

Let $m=4$, and let $S=\int z^5$, $J=\int\eta z^5$, $J_3=\int\eta^3z^4$ (over $\Omega$), $\tau=-J/S$. We go through [C4, Sections 3, 5, 6].

*The maximum.* $a(0,\cdot)$ is even, $a(0,\cdot)^{1/(d-1)}$ is concave on its support, and $a(0,t)-a(0,0)=-\frac U2St^2+O(t^4)$, $S>0$; so $0$ is its only maximum point, and the maximum points $t(\varepsilon)$ of $a(\varepsilon,\cdot)$ tend to $0$. The bound $a(\varepsilon,t)-a(\varepsilon,0)\le-\frac U4St^2+C'(|\varepsilon t|+\varepsilon^4)$ for small $\varepsilon,t$ gives $t(\varepsilon)=O(\varepsilon)$. So [C4, Lemma 23] holds with the new $S,J,\tau$, and the linear relation gives, as in [C4, (5.1)],
$$c_2-c_1=U\Big\{\frac{112}{729}\tau^2S-\frac{10}{243}\int z^4\big[(\tau+2\eta)^4-16\eta^4\big]\Big\}\le\frac U{729\,S}J\,(112J+960J_3),$$
by $(\tau+2\eta)^4-16\eta^4\ge32\eta^3\tau$ at every point of $\Omega$ ($\tau$ is one number for all slices).
*The rest.* For almost every $y$ the function $z(\cdot,y)$ is Lipschitz and vanishes at $\eta_\pm(y)$. So the integrations by parts in $\eta$ in [C4, Section 6] hold for every slice, and after integration over $y$: $4J=\int z^5\Lambda$, $112J+960J_3=40\int z^4\Lambda(\xi^2+3\eta^2)$. The inequalities (i) $\int z^6\xi^{-2}\le S$ and (ii) $\int z^4(\xi^2+3\eta^2)^2\xi^{-2}\le\frac{13}5S$ hold for every slice, hence for the integrals over $\Omega$. With the Cauchy–Schwarz inequality on $\Omega$ and (1.3)
$$c_2-c_1\le\frac{10U}{729S}\int z^5\Lambda\int z^4(\xi^2+3\eta^2)\Lambda\le\frac{400}{729}\sqrt{\frac{13}5}\,(P_K-A_K)(q)\le0.89\,(c_2-c_1).$$
So $c_1=c_2$, $(P_K-A_K)(q)=0$ and $\Lambda=0$ almost everywhere on $\Omega$: for almost every $y$, and then for every $y\in F_K$, $\xi^2+\eta^2$ is constant along the arc, and $K_y$ is a ball with centre $0$. So $K$ is $O(E)$-invariant. If $P_K,M_K$ are constant on $S^{d-1}$, they are the same constant, and $K$ is a ball. This proves Theorem 39 for $\dim E=14$. $\square$

## 3. $\dim E=26$

**Lemma 42 (Borell).** *Let $h\ge0$ be a concave function on a bounded convex open set $\Omega\subset\mathbb R^{\nu}$, $h\not\equiv0$, and $I_p=\int_\Omega h^p$. Then $p\mapsto\log\big[(p+1)(p+2)\cdots(p+\nu)\,I_p\big]$ is concave on $(0,\infty)$.*

*Proof.* Let $0<p_1<p_2<p_3$ and $\omega(t)=|\{h>t\}|$, so $I_p=\int_0^\infty pt^{p-1}\omega(t)dt$. By the Brunn–Minkowski theorem $\omega^{1/\nu}$ is concave on $[0,h_{\max})$. For $\omega_0(t)=A(1-t/\varsigma)_+^\nu$ one has $\int pt^{p-1}\omega_0dt=A\,\nu!\,\varsigma^p/[(p+1)\cdots(p+\nu)]$; so for $\omega_0$ the function in the lemma is affine. Choose $\varsigma,A>0$ such that $\int t^{p-1}(\omega-\omega_0)dt=0$ for $p=p_1$ and $p=p_3$.
On $[0,\min(\varsigma,h_{\max}))$ the difference $\omega^{1/\nu}-\omega_0^{1/\nu}$ is concave. If $h_{\max}<\varsigma$, it is negative on $(h_{\max},\varsigma)$; if $h_{\max}>\varsigma$, it is $\ge0$ on $[\varsigma,h_{\max})$, also at $\varsigma$. So $\omega-\omega_0$ has at most two changes of sign, in the order $-,+,-$; if it is not $0$ almost everywhere, there are exactly two, at $t_1<t_2$, because of the two vanishing integrals. Choose $\alpha,\beta$ such that $t^{p_2-1}-\alpha t^{p_1-1}-\beta t^{p_3-1}$ vanishes at $t_1,t_2$.
With $x=t^{p_3-p_1}$ this function is $t^{p_1-1}(x^\theta-\alpha-\beta x)$, $0<\theta<1$, which is positive between the two zeros and negative outside. So $\int t^{p_2-1}(\omega-\omega_0)dt\ge0$, and the function in the lemma is at $p_2$ at least the affine function that agrees with it at $p_1,p_3$. $\square$

*Consequence.* We use it for $h=\sqrt z$ on $\Omega$, $\nu=1+\dim F$, see (1.2). For all $\nu\ge1$
$$\int z^{10}\int z^{12}\le\gamma_1\Big(\int z^{11}\Big)^2,\qquad\int z^9\Big(\int z^{12}\Big)^2\le\gamma_2\Big(\int z^{11}\Big)^3,\qquad\gamma_1=\frac{92}{77},\quad\gamma_2=\frac{(23\cdot24)^2}{19\cdot20\cdot21\cdot22}<1.736 .\tag{3.1}$$
Indeed, with $p=20,22,24$ the constant is $\prod_{i=1}^\nu\frac{(22+i)^2}{(20+i)(24+i)}$, with $p=18,22,24$ ($22=\frac{18+2\cdot24}3$) it is $\prod_{i=1}^\nu\frac{(22+i)^3}{(18+i)(24+i)^2}$. All factors are larger than $1$, and the products are telescoping; $\gamma_1,\gamma_2$ are their limits for $\nu\to\infty$.

**The steps of [C5] that do not change.** Let $m=8$, $M_j=\int r^jz^{11}=\int z^{11-j}\eta^{2j}$, and let $\mathcal S,\mathcal J,\psi_k$ be the integrals [C5, (3.5), (3.6)] over $\Omega$, $\tau_0=-\frac{\mathcal J}{2\mathcal S}$, $\tau_1=\frac{\psi_2'(\tau_0)}{2\mathcal S}$. As for $m=4$, $0$ is the only maximum point of $a(0,\cdot)$, $t(\varepsilon)=O(\varepsilon)$, and [C5, (5.2)] holds:
$$\frac{c_2-c_1}U=H(\tau_0)+L_3\mathcal S\tau_1^2+L_4\big(\psi_3'(\tau_0)\tau_1+\tfrac12\psi_2''(\tau_0)\tau_1^2\big),\qquad L_3=\tfrac{3008}{229635},\ L_4=-\tfrac{128}{229635}.$$
[C5, (5.3)] is an identity for the integrands; the inequalities before [C5, (5.4)] are inequalities for polynomials in $\tau_0/\eta$ at every point. The integration by parts [C5, (4.3)] and Lemma 31 (a) of [C5] hold for every slice, hence for the integrals over $\Omega$:
$$M_1\le\tfrac{17}{231}M_0,\quad M_2\le\tfrac2{15}M_1,\quad M_3\le\tfrac{13}{63}M_2,\quad M_4\le\tfrac{25}{84}M_3,\quad\int z^9\eta^2\le\tfrac8{105}\int z^{10} .$$
The Cauchy–Schwarz inequality [C5, (4.2)] holds on $\Omega$ with $\mathcal E$ from (1.3). Therefore [C5, (5.4), (6.1)] hold: $H(\tau_0)\le8\,\mathcal E$, $\|p_1\|^2\le27.2\,\mathcal S$, $\|p_3\|^2\le185\,\mathcal S$, $\|p_4\|^2\le5900\,\mathcal S$, and $|\tau_0|\le2.608\,(\mathcal E/\mathcal S)^{1/2}$.

**The steps that change.** The maximum $z_m$ of $z$ was used in [C5] only in Lemma 31 (b), (c), that is for the terms with $\tau_0$ in $\psi_2'',\psi_3'$ and $\psi_2'$. Let $\rho=421z^{11}+\frac{11286}5z^{10}\eta^2+3168z^9\eta^4$, so $\mathcal S=\int\rho$ and $|\mathcal J|\le\int|\eta|\rho$. By the Cauchy–Schwarz inequality and by $\int z^k\eta^{2i+2}\le\frac27\big(\frac{2i+1}{k+1}+\frac16\big)\int z^{k+1}\eta^{2i}$ ([C5, Lemma 31 (a)])
$$4\tau_0^2\le\frac{\int\eta^2\rho}{\int\rho},\qquad\int\eta^2\rho\le55.73\int z^{12},\qquad\text{so}\quad\tau_0^2\le\vartheta\,\frac{\int z^{12}}{\int z^{11}},\quad\vartheta=\tfrac{191131}{5776120}<0.0331 .$$
With (3.1) we get
$$\tau_0^2\int z^{10}\le\vartheta\gamma_1M_0\le0.03954\,M_0,\qquad\tau_0^2\int z^9\eta^2\le0.00302\,M_0,\qquad\tau_0^4\int z^9\le\vartheta^2\gamma_2M_0\le0.00191\,M_0 .$$
The terms with odd powers of $\tau_0$ follow by the Cauchy–Schwarz inequality, for example $|\tau_0|\int z^{10}|\eta|\le(\tau_0^2\int z^{10}\int z^{10}\eta^2)^{1/2}$. Exactly as in [C5], with these numbers (`code_A/r26_slices.py`, rational arithmetic),
$$|\psi_2'(\tau_0)|\le\|p_3\|\mathcal E^{1/2}+6.6\,\mathcal S|\tau_0|,\qquad|\psi_2''(\tau_0)|\le11.5\,\mathcal S,\qquad|\psi_3'(\tau_0)|\le\|p_4\|\mathcal E^{1/2}+47\,\mathcal S|\tau_0| .$$
(In [C5]: $6$, $10$, $44$.) So $|\tau_1|\le15.41\,(\mathcal E/\mathcal S)^{1/2}$ and
$$\frac{c_2-c_1}U\le\Big(8+L_3\,15.41^2+|L_4|\big[(76.9+47\cdot2.608)\cdot15.41+5.75\cdot15.41^2\big]\Big)\mathcal E\le13.6\,\mathcal E .$$
By (1.3) $c_2-c_1\le\frac{13.6}{14}(P_K-A_K)(q)=\frac{13.6}{14}(c_2-c_1)$. So $c_1=c_2$, $\mathcal E=0$, $\Lambda=0$ almost everywhere on $\Omega$, and we conclude as for $m=4$. This proves Theorem 39. $\square$

*Numerical check (not used).* `code_A/check_r26_slices.py`: for 24 examples of families of slices with $\dim F=1,2,5,20$ the quotient of the right side of the relation for $c_2-c_1$ and $(P_K-A_K)(q)$ is at most $0.36$ (the proof gives $\frac{13.6}{14}$); the two quotients in (3.1) are at most $1.09$ and $1.30$, and $\tau_0^2\int z^{11}/\int z^{12}\le0.002$.

## 4. Proof of Corollary 40

By [A5, Corollary 28 (b)] $K$ is a ball, except possibly if $\dim E\in\{14,26\}$, $E\ne\mathbb R^d$, and the identity component of $\Gamma$ is, up to an isometry of $E$, $Sp(3)$ or $F_4$ as in Theorem 39. In this case use Theorem 39 (b). $\square$

*Remarks.* 1. $\dim E\ge3$ is necessary in the sense that for $\dim E=2$ the group $\Gamma=\{1,-1\}$ of $E$ has orbits of codimension one in the circle $S(E)$; for $d=3$ this is a twofold axis, and nothing is known for such bodies. For $\dim E=1$ and $\Gamma=\{1,-1\}$ $K$ has a mirror hyperplane, and it is a ball by the known argument. 2. The bodies in Corollary 40 are functions of $1+\dim F$ or fewer essential variables, and of $2$ more if the orbits have codimension one; so for large $d$ this is a large class. **[Note of 30 December 2026, audit issue 1: exact count: a function of $\dim F$ variables if $\Gamma$ is transitive on $S(E)$, and of $1+\dim F$ variables if the orbits have codimension one in $S(E)$.]** It contains no information on bodies in $\mathbb R^3$ or $\mathbb R^4$ beyond the mirror argument.

## 5. Proof of Proposition 41

Let $S_K$ be the surface area measure and $\sigma$ the spherical measure. By Cauchy's formula $P_K(u)=\frac12\int|\langle u,v\rangle|dS_K(v)$. The cosine transform is injective on even measures; so $S_K+S_{-K}$ is a multiple of $\sigma$, and $S_K\le C\sigma$. In particular $S_K$ vanishes on sets of $\sigma$-measure $0$.

Let $A(t)=\operatorname{vol}_{d-1}(K_t)$, $K_t=K\cap\{\langle x,u\rangle=t\}$, and suppose $A(t_0)=A(t_1)=M_K(u)$ with $t_0<t_1$. $A^{1/(d-1)}$ is concave on the support of $A$, so $A=M_K(u)$ on $[t_0,t_1]$. For $t=(1-\lambda)t_0+\lambda t_1$, $K_t\supset(1-\lambda)K_{t_0}+\lambda K_{t_1}$, and there is equality in the Brunn–Minkowski inequality for $K_{t_0},K_{t_1}$. As these two bodies have the same volume, $K_{t_1}=K_{t_0}+w$ with a vector $w\not\perp u$, and $K_t=K_{t_0}+\lambda w$.
So $K\cap\{t_0\le\langle x,u\rangle\le t_1\}$ is the cylinder $K_{t_0}+[0,1]w$. Its lateral surface $\{x+\lambda w:x\in\partial K_{t_0},0<\lambda<1\}$ (relative boundary) is a part of $\partial K$ with positive $(d-1)$-dimensional measure, and at each of its points all outer normals of $K$ are orthogonal to $w$. Hence $S_K(\{v:\langle v,w\rangle=0\})>0$. But this great sphere has $\sigma$-measure $0$, a contradiction. So the maximum point $s(u)$ is unique; $s(-u)=-s(u)$ is clear.

*Continuity.* Let $u_j\to u$ and, for a subsequence, $s(u_j)\to t$. For every body the function $(u,t)\mapsto\operatorname{vol}_{d-1}(K\cap\{\langle x,u\rangle=t\})$ is upper semicontinuous and $M_K$ is continuous; so the section of $K$ with $\{\langle x,u\rangle=t\}$ has a volume $\ge\lim M_K(u_j)=M_K(u)$, and $t=s(u)$. $\square$

*Consequences.* 1. In a counterexample to the question of the source each direction has one largest section. 2. For every point $p\in\mathbb R^d$ the set $Z_p=\{u:s(u)=\langle p,u\rangle\}$ of the directions whose largest section lies in a hyperplane through $p$ is closed and symmetric, and $S^{d-1}\setminus Z_p$ is the disjoint union of the two open sets $\{s>\langle p,\cdot\rangle\}$ and $\{s<\langle p,\cdot\rangle\}$, which are antipodal to each other. So every closed connected symmetric set, for example every great circle, meets $Z_p$: through every point $p$ of $\mathbb R^d$ there pass largest sections of $K$, **[Note of 30 December 2026, audit issue 2: for $p$ in the interior of $K$; for other $p$ the hyperplane of the section passes through $p$.]** and in a counterexample $P_K-A_{K-p}\ge c_2-c_1$ with equality exactly on $Z_p$ ($A_{K-p}(u)=\operatorname{vol}_{d-1}(K\cap(p+u^\perp))$).

## 6. Steps that an auditor should attack

(1) Section 1: that the constants in the bound of the part $(k-p)_+^{m/2-1}$ do not depend on the slice (they depend on $\max|\eta|$ and on $\varepsilon$ only), and dominated convergence. (2) The linear relation for $F\ne0$: only $P_K=c_2$ on $S(E)$ is used; the regularity of $\bar\rho$. (3) (1.2): that $\Omega$ is convex and $\xi$ concave in all variables. (4) Lemma 42 and the numbers $\gamma_1,\gamma_2$. (5) That no other step of [C5] uses the maximum of $z$ or that there is only one arc (Sections 5–7 of [C5]). (6) `code_A/r26_slices.py`. (7) Proposition 41: the normals on the lateral surface; equality in the Brunn–Minkowski inequality.

## 7. Proposed text for the sheet

> In item (ix) add: (4) $\dim E=14$, $G=Sp(3)$, and $\dim E=26$, $G=F_4$, acting on the traceless Hermitian $3\times3$ matrices over $\mathbb H$ and on the elements of trace $0$ of the Albert algebra. So the consequence at the end of (ix) holds without exceptions: *if $\dim E\ge3$ and a convex body $K\subset\mathbb R^d$ with constant $P_K$ and $M_K$ is invariant under a closed group $\Gamma\subset O(E)$ that has an orbit of codimension at most one in $S(E)$, then $K$ is a ball.* (The proofs for $E=\mathbb R^d$ consist of linear identities, convexity and the Cauchy–Schwarz inequality for integrals over the boundary arc; they hold for the integrals over all slices. For $F_4$ the bounds with the maximum are replaced by Borell's inequality for powers of concave functions in $1+\dim F$ variables.)
>
> New remark: if $P_K$ is constant, then in every direction there is only one section of maximal volume, because the surface area measure of $K$ has a bounded density. So the idea of bodies with two largest sections in each direction cannot give a counterexample.
