Curated by Paata Ivanisvili

# Metrics close to the round one on $\mathbb S^2$: for almost every parameter, and for generic metrics in an open set, most eigenfunctions have few nodal domains

- **Problem.** N092 (Nazarov–Sodin, ICM 2010, §6.5): eigenfunctions of a generic metric on $\mathbb S^2$ that is close to the round one; individual eigenfunctions (reading (ii) of the sheet).
- **Time (PT).** Tuesday 22 December 2026, start 02:54, this version 04:15 (main result complete 03:43, checked and corrected until 04:15).
- **STATUS: PROVED (constructor's proof, not yet audited; read line by line by two readers, one for Sections 2–4, one for Sections 2 and 5–10: no error in the proofs, minor corrections included).** For every $\delta\in(0,1)$: (1) an explicit one-parameter family $g_\varepsilon=e^{2\varepsilon f}g_0$ of conformal metrics such that for almost every small $\varepsilon$ at least a $(1-\delta)$-portion of the eigenvalues $\lambda$ have only eigenfunctions with at most $\delta\lambda$ nodal domains; (2) an open set $\mathcal W$ of smooth metrics, with the round metric in its closure, such that this holds for $e^{2tf}g$ for all $g\in\mathcal W$ and almost every small $t$, and along a sequence of energies for all $g$ in a dense $G_\delta$ subset of $\mathcal W$. So reading (ii) has a **negative answer for generic metrics**: it is false for generic $g\in\mathcal W$, and every neighbourhood of the round metric contains a non-empty open part of $\mathcal W$.
- **Not claimed.** The property for *all* metrics of an open set; anything about metrics outside $\mathcal W$ (for instance, whether reading (ii) fails for generic metrics in a full neighbourhood of $g_0$); lower bounds for the number of nodal domains (Question 8 of Sodin's lectures); explicit $\varepsilon_0$; reading (i), which is not affected.

## 1. Claims

**Notation.** $\mathbb S\subset\mathbb R^3$ is the unit sphere, $g_0$ the round metric, $\sigma$ its area measure. For a smooth metric $g$ on $\mathbb S$ let $0=\lambda_1(g)<\lambda_2(g)\le\dots$ be the eigenvalues of $-\Delta_g$ with multiplicity. $D(\varphi)$ is the number of nodal domains (components of $\{\varphi\ne0\}$), $N(\varphi)$ the number of components of the nodal set; $N(\varphi)\le D(\varphi)$ for eigenfunctions. An eigenvalue $\lambda>0$ of $-\Delta_g$ is **$\delta$-poor** if $D(\varphi)\le\delta\lambda$ for every real eigenfunction $\varphi\not\equiv0$ with this eigenvalue. Put
$$\mathfrak p_\delta(g;X)=\frac{\#\{j:0<\lambda_j(g)\le X,\ \lambda_j(g)\text{ is }\delta\text{-poor}\}}{\#\{j:\lambda_j(g)\le X\}} .$$
$\mathcal M$ is the space of $C^\infty$ metrics on $\mathbb S$ with the $C^\infty$ topology.

> **Theorem 1.** For every $\delta\in(0,1)$ there are a real even polynomial $f$ on $\mathbb R^3$ and $\varepsilon_0>0$ such that for almost every $\varepsilon\in(0,\varepsilon_0)$ the metric $g_\varepsilon=e^{2\varepsilon f}g_0$ satisfies $\liminf_{X\to\infty}\mathfrak p_\delta(g_\varepsilon;X)\ge1-\delta$.
>
> **Theorem 2.** Let $\delta\in(0,1)$. In Theorem 1 one can choose $f$ and $\varepsilon_0$ such that, in addition, there is an open set $\mathcal W\subset\mathcal M$ (open even in the $C^{37}$-topology) that contains $g_\varepsilon$ for all $\varepsilon\in(0,\varepsilon_0)$, so that $g_0$ lies in its closure, with the following properties.
> (a) For every $g\in\mathcal W$ there is $t_g>0$ such that $\liminf_{X\to\infty}\mathfrak p_\delta(e^{2tf}g;X)\ge1-\delta$ for almost every $t\in(-t_g,t_g)$.
> (b) The set of all $g\in\mathcal W$ with $\limsup_{X\to\infty}\mathfrak p_\delta(g;X)\ge1-\delta$ contains a dense $G_\delta$ subset of $\mathcal W$.
>
> **Theorem 3.** Let $d_1<d_2<d_3$ and $\delta>0$. There is $s_0>0$ such that for $0<|s|<s_0$ and $f=d_1x_1^2+d_2x_2^2+d_3x_3^2+sx_1^4$ there are $c>0$ and $\varepsilon_0>0$ with $\liminf_{X\to\infty}\mathfrak p_\delta(e^{2\varepsilon f}g_0;X)\ge c$ for almost every $\varepsilon\in(0,\varepsilon_0)$.

All three follow from a criterion. For $\zeta\in\mathbb S$ let $C_\zeta=\{x\in\mathbb S:x\cdot\zeta=0\}$, and let $b(\zeta)=\bar f(\zeta)$ be the mean of $f$ over the great circle $C_\zeta$; $b$ is even. $\partial_\tau$ is the derivative along $C_x$ with respect to arc length (only its modulus matters).

**Hypotheses (H).** $f\in C^\infty(\mathbb S)$ is real, $b=\bar f$. $\mathcal E=\mathcal E_1\cup\dots\cup\mathcal E_L$ is a union of disjoint compact intervals of positive length such that for all $E$ in a neighbourhood of $\mathcal E$

- (H1) $\{b=E\}=\Gamma_E\cup(-\Gamma_E)$ with a connected closed smooth curve $\Gamma_E$, $\Gamma_E\cap(-\Gamma_E)=\emptyset$, and $\nabla b\ne0$ on $\{b=E\}$;
- (H2) $\mathsf T'(E)\ne0$, where $\mathsf T(E)=\oint_{\Gamma_E}\frac{ds}{|\nabla b|}$.

$\mathcal K\subset\mathbb S$ is compact and $\mathcal I'\subset\{1,\dots,L\}$ is non-empty such that

- (H3) for $x\in\mathcal K$ and $E\in\mathcal E_i$, $i\in\mathcal I'$: $C_x\cap\{b=E\}$ consists of exactly four points $\pm\zeta_1,\pm\zeta_2$, $\partial_\tau b\ne0$ there, and $|\partial_\tau b(\zeta_1)|\ne|\partial_\tau b(\zeta_2)|$.

Put $\eta=\frac1{4\pi}\sigma\{b\notin\mathcal E\}$ and $\kappa=\frac1{4\pi}\sigma\{b\in\bigcup_{i\in\mathcal I'}\mathcal E_i\}$.

> **Theorem 4 (criterion).** There is an absolute constant $C_0$ such that the following holds. Assume (H), let $\delta_1>0$ and $\delta_2=C_0\,\sigma(\mathbb S\setminus\mathcal K)+\delta_1$. There are $\varepsilon_0>0$ and an open set $\mathcal W\subset\mathcal M$ with $e^{2\varepsilon f}g_0\in\mathcal W$ for $0<\varepsilon<\varepsilon_0$ such that (a) for every $g\in\mathcal W$ there is $t_g>0$ with $\liminf_{X\to\infty}\mathfrak p_{\delta_2}(e^{2tf}g;X)\ge\kappa-2\eta-\delta_1$ for almost every $t\in(-t_g,t_g)$, and (b) $\limsup_{X\to\infty}\mathfrak p_{\delta_2}(g;X)\ge\kappa-2\eta-\delta_1$ for all $g$ in a dense $G_\delta$ subset of $\mathcal W$.

> **Theorem 5 (most eigenfunctions live on one pair of tori).** Assume (H1) and (H2) and let $\delta_1>0$. There are $\varepsilon_0>0$ and an open set $\mathcal W\subset\mathcal M$ with $e^{2\varepsilon f}g_0\in\mathcal W$ for $0<\varepsilon<\varepsilon_0$, and for every $g\in\mathcal W$ there is $t_g>0$, such that for almost every $t\in(-t_g,t_g)$ the metric $g_*=e^{2tf}g$ has the following property. (If (H) holds, $\varepsilon_0,\mathcal W,t_g$ can be taken the same as in Theorem 4.) There is a set $\mathsf M\subset\mathbb N$ of lower density at least $1-3\eta-\delta_1$ such that for all real $L^2$-normalized eigenfunctions $\varphi_j$ with the eigenvalues $\lambda_j(g_*)$, $j\in\mathsf M$, every semiclassical measure of a subsequence of $(\varphi_j)_{j\in\mathsf M}$ (with $h=\lambda_j^{-1/2}$) is $\frac12(\mu_T+\mu_{-T})$. Here $T\subset\{|\xi|_{g_*}=1\}$ is one invariant torus of the geodesic flow of $g_*$ on which the flow is conjugate to a linear flow with a Diophantine frequency, $\mu_T$ is its invariant probability measure, $-T=\{(x,-\xi):(x,\xi)\in T\}$, and $T\cap(-T)=\emptyset$.

(Gomes and Hassell proved in a similar situation that for almost every parameter and almost every torus some semiclassical measure of eigenfunctions has positive mass on the torus.)

**Claim ledger.**

| # | claim | tag |
|---|---|---|
| §2 | KAM theorem for one torus, small divisors, Fourier integral operators near a family of tori, Weyl's law | [quoted], exact sources |
| L3.1–L3.3 | neighbouring invariant tori; measure of the tori | [proved] |
| P4.6 | invariant tori of metrics in $\mathcal W$ and their properties (C1)–(C7) | [proved] |
| P5.1 | quasimodes with error $O(\lambda^{-1})$, dependence on the parameter | [proved] |
| P6.1 | for most parameters most quasi-eigenvalues are isolated | [proved] |
| P7.1 | most eigenfunctions live on one pair $\pm T$ of tori | [proved] |
| P8.2, P8.4 | two waves with different amplitudes; number of nodal domains | [proved], as in the project's paper on potentials |
| T1–T5, C6, C7 | | [proved] |

**Idea.** Let $p_g(x,\xi)=|\xi|_g$. For $g=e^{2\varepsilon f}g_0$ averaging over the great circles gives $p_g\approx|\xi|(1-\varepsilon b(\zeta))$, $\zeta=x\times\xi/|\xi|$ the oriented great circle. So for small $\varepsilon$ most of the unit cosphere bundle is filled by invariant tori of $g$ close to the sets $\{\zeta\in\Gamma_E\}$. By (H1) there is one pair $\pm T$ for each $E$. On most tori there are quasimodes $u_k$, one for each suitable lattice point $k\in\mathbb Z^2$. If the metric is multiplied by $e^{2tf}$, the quasi-eigenvalue $\Lambda_k$ changes with the logarithmic speed $-2\int f\,d\mu_T\approx-2E$; the speeds are different for different pairs $\pm T$. So for almost every $t$ most $\Lambda_k$ are far, on the scale of the errors, from all others. Counting with Weyl's law then shows that near most $\Lambda_k$ there are exactly two eigenvalues, although nothing is known about the eigenfunctions that do not live on tori: there is not enough room for them. So the real eigenfunctions are $\approx\sqrt2\operatorname{Re}(e^{i\theta}u_k)$. Near most points $x$ this is, on the scale of the wavelength, a sum of two plane waves, one for each of the two points of $\Gamma_E\cap C_x$, with amplitudes proportional to $|\partial_\tau b|^{-1/2}$. If the amplitudes are different, there are no small closed nodal lines.

---

## 2. Tools

**2.1. Conventions.** $\mathbb T=\mathbb R/2\pi\mathbb Z$. $\|\cdot\|_m$ is the norm of $W^{m,\infty}$ ($m$ an integer), on $\mathbb T^2$ or on $\mathbb T^2\times$ a domain. "Mean" on $\mathbb T^2$ is with respect to $d\theta/4\pi^2$. For $\gamma\in(0,1)$ let
$$DC_\gamma=\{\omega\in\mathbb R^2:\ |j\cdot\omega|\ge\gamma|j|^{-2}\ \text{for all }j\in\mathbb Z^2\setminus\{0\}\}.$$
For $H=H(x,y)$ on $\mathbb T^2\times\mathcal D$, $\mathcal D\subset\mathbb R^2$, the flow of $X_H$ is $\dot x=H_y$, $\dot y=-H_x$, and $\{P,G\}=\partial_yP\cdot\partial_xG-\partial_xP\cdot\partial_yG=X_PG$. An invariant torus on which the flow is conjugate to $\dot\theta=\omega$ with rationally independent $\omega_1,\omega_2$ is the closure of each of its orbits and carries exactly one invariant probability measure.

**Fact K** (Moser; D. Salamon, *The Kolmogorov–Arnold–Moser theorem*, Math. Phys. Electron. J. 10 (2004), Paper 3, Theorem 2, with $n=2$, $\tau=2$ and his number $\ell=m+7>2\tau+2+m$). Let $m\ge1$ be an integer, $\ell=m+7$, $\gamma\in(0,1)$, $M\ge1$, $\rho>0$. There are $e_*\in(0,1)$ and $c>0$ such that: if $\omega\in DC_\gamma$, $H\in C^\ell(\mathbb T^2\times\{|y|<\rho\})$, $\|H\|_{C^\ell}\le M$, $|(\operatorname{mean}_xH_{yy}(x,0))^{-1}|\le M$ and
$$|H(x,0)-\operatorname{mean}H(\cdot,0)|+|H_y(x,0)-\omega|\le e^{\ell}\qquad(x\in\mathbb T^2)$$
for some $e\in(0,e_*]$, then there are a diffeomorphism $u=\mathrm{id}+a$ of $\mathbb T^2$ and $v:\mathbb T^2\to\{|y|<\rho\}$ with $Du\,\omega=H_y(u,v)$, $Dv\,\omega=-H_x(u,v)$ and $\|a\|_m+\|v\circ u^{-1}\|_m\le c\,e^{1/2}$. (His (3.7) with $s=m+\frac12$. His tori have period 1; replace $H(x,y)$ by $\frac1{2\pi}H(2\pi x,y)$.)

**Fact S** (loc. cit., Lemma 6). If $\omega\in DC_\gamma$ and $G\in W^{j+4,\infty}(\mathbb T^2)$ has mean zero, then $\omega\cdot\partial S=G$ has a unique solution $S\in C^{j+1}$ with mean zero, and $\|S\|_{j+1}\le C(\gamma,j)\|G\|_{j+4}$, $j\ge0$.

**Fact R** (loc. cit., Theorem 4). Let $H\in C^\infty$, $\omega\in DC_\gamma$, and let $u=\mathrm{id}+a$, $v$ be of class $C^8$, $u$ a diffeomorphism, with $Du\,\omega=H_y(u,v)$, $Dv\,\omega=-H_x(u,v)$ and $\det\int(Du)^{-1}H_{yy}(u,v)(Du)^{-T}\ne0$. Then $u,v\in C^\infty$.

**Fact F** (quantization of a family of tori). Let $\mathcal O\subset\mathbb R^2$ be a bounded, simply connected open set and $\Theta:\mathbb T^2\times\mathcal O\to T^*\mathbb S\setminus0$ a smooth symplectic embedding with $\Theta^*(\xi\cdot dx)=I\cdot d\phi$. For $\nu\in\mathbb Z^2$ let $L^2_\nu$ be the space of $v\in L^2_{loc}(\mathbb R^2)$ with $v(\phi+2\pi n)=e^{2\pi in\cdot\nu/4}v(\phi)$, with the norm $\operatorname{mean}|v|^2$. There is $\nu\in\mathbb Z^2$, and for small $h$ there are operators $U_h:L^2_\nu\to L^2(\mathbb S,\sigma)$, bounded uniformly in $h$, such that for every compact $\mathcal O'\subset\mathcal O$ and all $v=v_h$ that are microlocalized in $\mathbb T^2\times\mathcal O'$ (that is, $v=\mathrm{Op}_h(a)v+O(h^\infty)$ for some $a\in C_c^\infty(\mathbb T^2\times\operatorname{int}\mathcal O')$)

- $U_h^*U_hv=v+O(h^\infty)$, and for $A_h\in\Psi^k_h(\mathbb S)$ we have $A_hU_hv=U_h\widetilde A_hv+O(h^\infty)$ with $\widetilde A_h=\mathrm{Op}^w_h(\tilde a)$, $\tilde a\sim\sum_{j\ge0}h^j\tilde a_j$, $\tilde a_0=\sigma_h(A)\circ\Theta$ near $\mathbb T^2\times\mathcal O'$;
- if $A_h$ is a real symmetric differential operator of the form $h^2\times$(second order) in $L^2(\mathbb S,\sigma)$, or the multiplication by a real function, then $\tilde a_1=0$.

The operator $U_h$ is a Fourier integral operator associated with $\Theta$; $\nu$ comes from the Maslov class of the tori $\Theta(\mathbb T^2\times\{I\})$, and there is no other twist since $\Theta^*(\xi dx)=I\,d\phi$. This is standard: Y. Colin de Verdière, Invent. Math. 43 (1977), 15–52; G. Popov, Ann. Henri Poincaré 1 (2000), 249–279; M. Hitrik, J. Sjöstrand, Ann. Henri Poincaré 5 (2004), 1–73, Theorem 1.4 (existence of $U$ over domains that are not simply connected, with the Floquet condition and with $\tilde a_1=0$, "improved Egorov property"; written for analytic $\Theta$ and with exponentially small errors; the arguments, their Propositions 1.1–1.3, do not use analyticity and give $O(h^\infty)$ for smooth $\Theta$); S. Gomes, A. Hassell, J. Eur. Math. Soc. 24 (2022), 1769–1790, Theorem 2.1 of the arXiv version. (The Weyl symbol of $A_h$ in the last item, in charts in which $\sigma$ is the Lebesgue measure, is the principal symbol up to $O(h^2)$.)

*How $U_h$ is obtained.* Over a small disc $V\subset\mathbb T^2$ the map $\Theta|_{V\times\mathcal O}$ is quantized by a microlocally unitary Fourier integral operator $U_V$ with $\tilde a_1=0$. This property determines $U_V$ up to a factor $c\,(1+O(h))$ with a constant $c$, $|c|=1$: a unitary pseudodifferential operator with principal symbol $w_0$, $|w_0|=1$, changes the term of order $h$ of the symbols by $\{\cdot,\arg w_0\}$, so $w_0$ must be constant. The factors $1+O(h)$ can be removed with a partition of unity. The constants form a cocycle on $\mathbb T^2$ with values in $U(1)$, that is, a Floquet condition. Its exponent is $\frac1h$ times the difference of the actions $\oint\xi dx-\oint I\,d\phi=0$ plus $\frac\pi2$ times an integer (Maslov index).

**Fact W.** $\#\{j:\lambda_j(g)\le X\}=\frac{\mathrm{Area}(g)}{4\pi}X+O(\sqrt X)$.

---

## 3. Neighbouring invariant tori

In this section $m=30$, $\ell=37$, $\mathcal D\subset\mathbb R^2$ is a bounded open rectangle, $\mathcal D_0\subset\mathcal D$ is compact, and $H_0=H_0(y)$ is a smooth function in a neighbourhood of $\overline{\mathcal D}$. For $\varrho\in(0,1)$ let $\mathcal B_\varrho$ be the set of all $H\in W^{\ell,\infty}(\mathbb T^2\times\mathcal D)$ with $\|H-H_0\|_\ell\le\varrho$. For $\gamma,\vartheta\in(0,\frac1{10})$, where always $2\vartheta<\operatorname{dist}(\mathcal D_0,\partial\mathcal D)$, let $\mathfrak T_{\gamma,\vartheta}(H)$ be the set of all $T=\{(x,Y(x)):x\in\mathbb T^2\}\subset\mathbb T^2\times\mathcal D$ such that $J(T):=\operatorname{mean}Y\in\mathcal D_0$, $\|Y-J(T)\|_m\le\vartheta$, and there are $u=\mathrm{id}+a$ with $\|a\|_m\le\vartheta$ and $\omega=\omega(T)\in DC_\gamma$ with
$$Du\,\omega=H_y(u,Y\circ u),\qquad D(Y\circ u)\,\omega=-H_x(u,Y\circ u).\tag{3.1}$$
So $T$ is invariant and $\theta\mapsto(u(\theta),Y(u(\theta)))$ conjugates the flow on $T$ to $\dot\theta=\omega$. The invariant probability measure $\mu_T$ is the image of $d\theta/4\pi^2$. We write $H|_T$ for the constant value of $H$ on $T$.

**3.0. Elementary facts.**

(a) *$Y=J(T)+\nabla S$ with a function $S$ on $\mathbb T^2$.* Let $\Psi(\theta)=(u(\theta),Y(u(\theta)))$ and $\Psi^*(dy\wedge dx)=\beta(\theta)\,d\theta_1\wedge d\theta_2$. The flow preserves $dy\wedge dx$, so $\beta$ is invariant under $\theta\mapsto\theta+\omega t$, hence constant. Its integral vanishes, because $\Psi^*(dy\wedge dx)=d\Psi^*(y\cdot dx)$. So $\beta=0$, the form $Y\cdot dx$ is closed on $\mathbb T^2$, and its periods are $2\pi J(T)$.

(b) *If $T,T'\in\mathfrak T_{\gamma,\vartheta}(H)$ and $J(T)=J(T')$, then $T=T'$.* The function $S-S'$ has a critical point, so $T\cap T'\ne\emptyset$, and both tori are the closure of the orbit of a common point.

(c) *Compactness.* If $H_n\in\mathcal B_\varrho$, $T_n\in\mathfrak T_{\gamma,\vartheta}(H_n)$, then for a subsequence $H_n\to H\in\mathcal B_\varrho$ in $C^{\ell-1}$, and $Y_n\to Y$, $u_n\to u$ in $C^{m-1}$, $\omega(T_n)\to\omega$, and the limits define $T\in\mathfrak T_{\gamma,\vartheta}(H)$. (All conditions are closed.)

(d) *For every $\theta_1>0$ there is $\theta_2>0$, depending on $H_0,\mathcal D,\mathcal D_0,\gamma,\vartheta,\varrho$, such that $\|Y_T-Y_{T'}\|_{m-1}\le\theta_1$ whenever $H,H'\in\mathcal B_\varrho$, $T\in\mathfrak T_{\gamma,\vartheta}(H)$, $T'\in\mathfrak T_{\gamma,\vartheta}(H')$ and $\|H-H'\|_{C^1}+|J(T)-J(T')|\le\theta_2$.* Otherwise there are sequences for which the left side is $>\theta_1$ and $\theta_2\to0$; by (c) the limits are tori of the same Hamiltonian with the same $J$, and by (b) they coincide, a contradiction.

**Lemma 3.1 (normal coordinates).** There are $\vartheta_0,\varrho_0,r_1\in(0,1)$ and $C$, depending only on $H_0,\mathcal D,\mathcal D_0,\gamma$, such that for $\varrho\le\varrho_0$, $\vartheta\le\vartheta_0$, $H\in\mathcal B_\varrho$ and $T\in\mathfrak T_{\gamma,\vartheta}(H)$ there are a symplectic embedding $\kappa_T:\mathbb T^2\times\{|\eta|<r_1\}\to\mathbb T^2\times\mathcal D$ with $\|\kappa_T\|_{25}\le C$ and a symmetric matrix $A_T$ with

1. $\kappa_T(\theta,0)=(u(\theta),Y(u(\theta)))$; so $\kappa_T(\mathbb T^2\times0)=T$, and $\mu_T$ is the image of $d\theta/4\pi^2$ under $\kappa_T(\cdot,0)$;
2. $H\circ\kappa_T(\theta,\eta)=H|_T+\omega(T)\cdot\eta+\frac12\langle A_T\eta,\eta\rangle+R_T(\theta,\eta)$, where $R_T$ vanishes to third order at $\eta=0$ and $\|R_T\|_{20}\le C$;
3. $|A_T-D^2H_0(J(T))|\le C(\vartheta+\varrho)$ and $\|\kappa_T-\kappa_T^0\|_{C^2}\le C(\vartheta+\varrho)$, where $\kappa_T^0(\theta,\eta)=(\theta,J(T)+\eta)$;
4. $\kappa_T^*(y\cdot dx)=(J(T)+\eta)\cdot d\theta+$ an exact form.

*Proof.* Let $\Phi(\theta,\eta)=(u(\theta),Y(u(\theta))+Du(\theta)^{-T}\eta)$. Then $\Phi^*(y\cdot dx)=\Psi^*(y\cdot dx)+\eta\cdot d\theta$, and $\Psi^*(y\cdot dx)$ is closed by 3.0(a). So $\Phi$ is symplectic. By (3.1), $\partial_\eta(H\circ\Phi)(\theta,0)=Du^{-1}H_y(u,Y\circ u)=\omega$. The quadratic part of $H\circ\Phi$ in $\eta$ is $\frac12\langle\mathcal A(\theta)\eta,\eta\rangle$ with $\mathcal A=Du^{-1}H_{yy}(u,Y\circ u)Du^{-T}$, and $\|\mathcal A-D^2H_0(J(T))\|_{29}\le C(\vartheta+\varrho)$. Let $A_T=\operatorname{mean}\mathcal A$ and let $Z$ be the matrix function with mean zero and $\omega\cdot\partial Z=\mathcal A-A_T$; by Fact S, $\|Z\|_{26}\le C(\vartheta+\varrho)$ with $C$ depending on $\gamma$. Let $\kappa_2$ be the time-one map of the flow of the Hamiltonian $G_2=\frac12\langle Z(\theta)\eta,\eta\rangle$: $\dot\theta=Z\eta$, $\dot\eta=-\partial_\theta G_2=O(|\eta|^2)$. It fixes $\{\eta=0\}$ pointwise, and since $X_{G_2}(\omega\cdot\eta)=-\omega\cdot\partial_\theta G_2=-\frac12\langle(\mathcal A-A_T)\eta,\eta\rangle$, while $X_{G_2}\langle\mathcal A\eta,\eta\rangle$ and $X_{G_2}^2(\omega\cdot\eta)$ are $O(|\eta|^3)$, the map $\kappa_T=\Phi\circ\kappa_2$ has the properties 1–3. For 4: $\Psi^*(y\cdot dx)$ is closed with periods $2\pi J(T)$, since $u$ is homotopic to the identity; $\kappa_2$ is an exact symplectic map homotopic to the identity. $\square$

**Lemma 3.2 (comparison of tori).** Let $\varrho\le\varrho_0$, $\vartheta\le\vartheta_0$. There is $C$, depending on $H_0,\mathcal D,\mathcal D_0,\gamma,\vartheta,\varrho$, such that for $H,H'\in\mathcal B_\varrho$, $T\in\mathfrak T_{\gamma,\vartheta}(H)$, $T'\in\mathfrak T_{\gamma,\vartheta}(H')$, $\Delta=J(T')-J(T)$, $G=H'-H$:

(i) $\bigl|H'|_{T'}-H|_T-\omega(T)\cdot\Delta-\int G\,d\mu_T\bigr|\le C(|\Delta|^2+\|G\|_4^2)$;

(ii) $|\omega(T')-\omega(T)|\le C(|\Delta|+\|G\|_4)$.

If $H=H'$, then moreover

(iii) $|\omega(T')-\omega(T)-A_T\Delta|\le C|\Delta|^2$;

(iv) for every $F$ with $\|F\|_4\le1$: $\bigl|\int F\,d\mu_{T'}-\int F\,d\mu_T-\Delta\cdot V_T(F)\bigr|\le C|\Delta|^2$ with $V_T(F)=\operatorname{mean}_\theta\,\partial_\eta(F\circ\kappa_T)(\theta,0)$.

*Proof.* The left sides are bounded. So we may assume that $|\Delta|+\|G\|_4\le\theta_2$ with a small $\theta_2$. By 3.0(d) $T'$ is then $C^{29}$-close to $T$. So $\kappa_T^{-1}(T')$ is a graph $\{\eta=\Delta'+w(\theta)\}$ with $\|w\|_{20}\le\theta_1$, where $\theta_1$ is as small as we like. It is Lagrangian, so $w=\nabla S'$ with a function $S'$ of mean zero if $\Delta'$ is chosen as the mean. By part 4 of Lemma 3.1 the integrals of $y\cdot dx$ over the cycles of $T'$ are $2\pi(J(T)+\Delta')$; so $\Delta'=\Delta$. Let $K=H\circ\kappa_T$, $G'=G\circ\kappa_T$, $\omega=\omega(T)$, $K_2=K-H|_T-\omega\cdot\eta$, $E'=H'|_{T'}$ and $z=\|w\|_{C^0}$. Since $K+G'=E'$ on $\kappa_T^{-1}(T')$,
$$\omega\cdot w(\theta)=\omega\cdot\partial S'=E'-H|_T-\omega\cdot\Delta-K_2(\theta,\Delta+w(\theta))-G'(\theta,\Delta+w(\theta)).\tag{3.2}$$

*(i), (ii).* $K_2$ vanishes to second order at $\eta=0$, so $\|K_2(\cdot,\Delta+w)\|_4\le C(|\Delta|+z)(|\Delta|+\|w\|_4)\le C\theta_1(|\Delta|+z)$ if $\theta_2\le\theta_1$. By (3.2) and Fact S with $j=0$, $z\le\|S'\|_1\le C\theta_1(|\Delta|+z)+C\|G\|_4$, and so $z\le C(|\Delta|+\|G\|_4)$ if $\theta_1$ is small. The mean of (3.2) is
$$E'-H|_T-\omega\cdot\Delta=\operatorname{mean}[K_2(\theta,\Delta+w)+G'(\theta,\Delta+w)]=O((|\Delta|+z)^2)+\operatorname{mean}G'(\theta,0)+O(\|G\|_1(|\Delta|+z)),$$
and $\operatorname{mean}G'(\cdot,0)=\int G\,d\mu_T$. This proves (i). On $T'$ we have $\dot\theta=\partial_\eta(K+G')(\theta,\Delta+w)=\omega+O(|\Delta|+z+\|G\|_1)$. Since $\kappa_T$ and the parametrization of $T'$ are homotopic to the identity, $\theta(t)=\omega(T')t+O(1)$ along the orbits on $T'$. So $\omega(T')$ is a limit of means of $\dot\theta$, and (ii) follows.

*(iii), (iv).* Now $G=0$. By 2. of Lemma 3.1, $K_2=\frac12\langle A_T\eta,\eta\rangle+R_T$. The terms of $K_2(\theta,\Delta+w)$ that are not constant are $\langle A_T\Delta,w\rangle+\frac12\langle A_Tw,w\rangle+R_T(\theta,\Delta+w)$. By the product and interpolation inequalities, with $\|w\|_4\le C z^{4/5}\|w\|_{20}^{1/5}\le Cz^{4/5}$, their norm in $W^{4,\infty}$ is at most
$$C(|\Delta|+z)\|w\|_4+C(|\Delta|+z)^2(|\Delta|+\|w\|_4)\le C(|\Delta|+z)(z^{4/5}+|\Delta|^2).$$
So $z\le C(|\Delta|+z)(z^{4/5}+|\Delta|^2)$ by Fact S. If $z>|\Delta|$, this gives $1\le2C(z^{4/5}+z^2)$, which is impossible for small $\theta_1$. So $z\le|\Delta|$ and $z\le2C|\Delta|(z^{4/5}+|\Delta|^2)$, hence $z\le4C|\Delta|^3$ or $z\le4C|\Delta|z^{4/5}$; in the second case $z\le(4C|\Delta|)^5$. In both cases $z\le C|\Delta|^3$. On $T'$ we get $\dot\theta=\omega+A_T(\Delta+w)+\partial_\eta R_T(\theta,\Delta+w)=\omega+A_T\Delta+O(|\Delta|^2)$, and (iii) follows as before. For (iv) let $\hat F(\theta)=F\circ\kappa_T(\theta,\Delta+w(\theta))$ and let $\mu'$ be the image of $\mu_{T'}$ in the $\theta$-torus. Since $\omega'=\omega(T')\in DC_\gamma$, Fact S gives $\hat F-\operatorname{mean}\hat F=\omega'\cdot\partial g$ with $\|g\|_1\le C$. The measure $\mu'$ is invariant under $\dot\theta=X'(\theta)$ with $|X'-\omega'|\le C|\Delta|^2$, so $\int X'\cdot\partial g\,d\mu'=0$ and $\int F\,d\mu_{T'}=\operatorname{mean}\hat F+\int(\omega'-X')\cdot\partial g\,d\mu'=\operatorname{mean}\hat F+O(|\Delta|^2)$. Finally $\operatorname{mean}\hat F=\operatorname{mean}F\circ\kappa_T(\cdot,\Delta)+O(z)=\int F\,d\mu_T+\Delta\cdot V_T(F)+O(|\Delta|^2)$. $\square$

**Lemma 3.3 (measure).** Let $U$ be an open set with $\overline U$ in the interior of $\mathcal D_0$ and $|\partial U|=0$, such that $\nabla H_0$ is injective in a neighbourhood of $\overline U$ and $\det D^2H_0\ne0$ on $\overline U$. For every $\eta_1>0$ there is $\gamma\in(0,\frac1{10})$ such that for every sufficiently small $\vartheta>0$ there is $\varrho>0$ with: if $H\in\mathcal B_\varrho$ is of class $C^\infty$, then $|U\setminus\mathcal C(H)|\le\eta_1$, where $\mathcal C(H)=\{J(T):T\in\mathfrak T_{\gamma,\vartheta}(H)\}$.

*Proof.* The set $\nabla H_0(U)\setminus DC_\gamma$ is covered by the strips $\{|j\cdot\omega|<\gamma|j|^{-2}\}$, which have the width $2\gamma|j|^{-3}$. Hence $|\nabla H_0(U)\setminus DC_\gamma|\le C_1\gamma$. We fix $\gamma$ with $C_1\gamma\le\eta_1c_*/4$, $c_*=\min_{\overline U}|\det D^2H_0|$. Let $\vartheta\le\vartheta_0$. If $\varrho$ is small, then for every $J\in U$ with $\omega=\nabla H_0(J)\in DC_\gamma$ Fact K applies to $H(x,J+y)$ with $e=(4\varrho)^{1/\ell}$ and gives a torus $T_J\in\mathfrak T_{\gamma,\vartheta}(H)$ with $\omega(T_J)=\nabla H_0(J)$ and $|J(T_J)-J|\le\vartheta$. The set $\mathcal C=\mathcal C(H)$ is compact by 3.0(c), and by 3.0(b) there is a function $W$ on $\mathcal C$ with $W(J(T))=\omega(T)$. Let $U^\vartheta$ be the closed $\vartheta$-neighbourhood of $U$. Then $\nabla H_0(U)\cap DC_\gamma\subset W(\mathcal C\cap U^\vartheta)$. By Lemma 3.2(iii) and Lemma 3.1, $W(J')=W(J)+A(J'-J)+O(|J'-J|^2)$ for $J,J'\in\mathcal C$ with matrices $A=A_{T}$, $|A-D^2H_0(J)|\le C(\vartheta+\varrho)$. We cover the compact set $\mathcal C\cap U^\vartheta$ by the squares of a grid and let their size tend to $0$ (then the quadratic error disappears, although its constant depends on $\vartheta$ and $\varrho$). This gives
$$|W(\mathcal C\cap U^\vartheta)|\le\int_{\mathcal C\cap U^\vartheta}\bigl(|\det D^2H_0|+C(\vartheta+\varrho)\bigr)dJ .$$
Since $\nabla H_0$ is injective, $|\nabla H_0(U)|=\int_U|\det D^2H_0|\,dJ$. Together
$$\int_{U\setminus\mathcal C}|\det D^2H_0|\,dJ\le C_1\gamma+C(\vartheta+\varrho)+C|U^\vartheta\setminus U| .$$
Here $C$ depends on $\gamma$, but not on $\vartheta,\varrho$ (Lemma 3.1). For small $\vartheta$ and $\varrho$ the right side is at most $\eta_1c_*$. $\square$

---
## 4. Metrics close to the round one: invariant tori

**4.1. Geometry.** We identify $T^*\mathbb S$ with $\{(x,\xi)\in\mathbb R^3\times\mathbb R^3:|x|=1,\ x\cdot\xi=0\}$ by means of $g_0$. Let $\Xi=\xi\cdot dx$ and, for $\xi\ne0$, $\zeta(x,\xi)=x\times\xi/|\xi|\in\mathbb S$. The Hamiltonian flow $\Phi_u$ of $|\xi|$ on $T^*\mathbb S\setminus0$ is the round geodesic flow with unit speed. It has period $2\pi$, its orbits in $\{|\xi|=\rho\}$ are the fibres of $\zeta$, and the orbit over $\zeta$ runs once through $C_\zeta$. So a $\Phi$-invariant function that is homogeneous of degree $0$ is a function of $\zeta$. For a metric $g$ let $p_g(x,\xi)=|\xi|_g$ (dual norm); its Hamiltonian flow on $\{p_g=1\}$ is the geodesic flow. We have $p_{e^{2tf}g}=e^{-tf}p_g$. "Homogeneous" refers to the dilations $(x,\xi)\mapsto(x,s\xi)$, $s>0$.

**Lemma 4.1 (averaging).** Let $N\ge1$. There are $\varepsilon_1>0$ and families $\chi_\varepsilon$, $b_\varepsilon$, $r_\varepsilon$, smooth in $\varepsilon\in[0,\varepsilon_1]$ and in the other variables, such that $\chi_\varepsilon$ is a diffeomorphism of $T^*\mathbb S\setminus0$ that commutes with the dilations, $\chi_\varepsilon^*\Xi=\Xi$, $\chi_0=\mathrm{id}$, $b_\varepsilon\in C^\infty(\mathbb S)$, $b_0=b$, $r_\varepsilon$ is homogeneous of degree $1$, and
$$(e^{-\varepsilon f}|\xi|)\circ\chi_\varepsilon=|\xi|\,(1-\varepsilon b_\varepsilon(\zeta))+\varepsilon^{N+1}r_\varepsilon .$$

*Proof.* Suppose that $(e^{-\varepsilon f}|\xi|)\circ\chi=|\xi|\beta_\varepsilon(\zeta)+\varepsilon^jr_\varepsilon$ with $j\ge1$, $\beta_0=1$; for $j=1$ this holds with $\chi=\mathrm{id}$, $\beta=1$, $r_0=-f|\xi|$. Let $|\xi|r^\flat(\zeta)$ be the mean of $r_0$ over the orbits of $\Phi$, and let $G$ be homogeneous of degree $1$ with $X_{|\xi|}G=r_0-|\xi|r^\flat(\zeta)$; it exists and is smooth because the right side has mean zero on the periodic orbits. If $\chi'$ is the time-one map of $\varepsilon^jX_G$, then $|\xi|\circ\chi'=|\xi|-\varepsilon^jX_{|\xi|}G+O(\varepsilon^{j+1})$ and $(e^{-\varepsilon f}|\xi|)\circ\chi\circ\chi'=|\xi|(\beta_\varepsilon+\varepsilon^jr^\flat(\zeta))+O(\varepsilon^{j+1})$. In the first step $r^\flat=-\bar f=-b$. Hamiltonian flows of functions that are homogeneous of degree $1$ commute with the dilations and preserve $\Xi$. $\square$

**Lemma 4.2 (action-angle variables).** Assume (H1), (H2). After decreasing $\varepsilon_1$ there are for $i=1,\dots,L$ open intervals $\mathcal R_i^+$, compact intervals $\mathcal R_i\subset\mathcal R_i^+$, functions $B_{\varepsilon,i}\in C^\infty(\mathcal R_i^+)$ and embeddings
$$\kappa_{\varepsilon,i}:\mathbb T^2\times\{I\in\mathbb R^2:I_1>0,\ I_2/I_1\in\mathcal R_i^+\}\to T^*\mathbb S\setminus0,$$
smooth also in $\varepsilon\in[0,\varepsilon_1]$, such that $\kappa_{\varepsilon,i}(\phi,sI)=s\,\kappa_{\varepsilon,i}(\phi,I)$ and
$$\kappa_{\varepsilon,i}^*\Xi=I_1d\phi_1+I_2d\phi_2,\qquad|\xi|\circ\kappa_{\varepsilon,i}=I_1,\qquad b_\varepsilon(\zeta\circ\kappa_{\varepsilon,i})=B_{\varepsilon,i}(I_2/I_1).$$
Moreover $B_{0,i}(\mathcal R_i)=\mathcal E_i$, $B_{0,i}'\ne0$ and $B_{0,i}''\ne0$ on $\mathcal R_i^+$; $\kappa_{0,i}(\mathbb T^2\times\{(1,r)\})=\Lambda_E:=\{|\xi|=1,\ \zeta\in\Gamma_E\}$ with $E=B_{0,i}(r)$ (for one choice of $\Gamma_E$ that is continuous in $E$); and $2\pi|\mathcal R_i|=\sigma(\mathcal A_i)$, where $\mathcal A_i=\bigcup_{E\in\mathcal E_i}\Gamma_E$. The sets $\mathcal A_1,-\mathcal A_1,\dots,\mathcal A_L,-\mathcal A_L$ are disjoint, and $2\sum_i\sigma(\mathcal A_i)=\sigma\{b\in\mathcal E\}=4\pi(1-\eta)$.

*Proof.* On $S^*\mathbb S=\{|\xi|=1\}$ the form $\Xi$ restricts to $\Xi_1$ with $\Xi_1(X_{|\xi|})=1$ and $\iota_{X_{|\xi|}}d\Xi_1=0$. So $d\Xi_1=\zeta^*\Omega$ with a 2-form $\Omega$ on $\mathbb S$. It is $SO(3)$-invariant, and $|\Omega|=\sigma$, since $\Xi_1\wedge d\Xi_1$ is the Liouville measure of $S^*\mathbb S$, of total mass $8\pi^2$, and the fibres of $\zeta$ have $\Xi_1$-length $2\pi$. By (H1) the union of the curves $\Gamma_E$, $E$ in a neighbourhood of $\mathcal E_i$, is an open annulus that does not meet its antipodal image. On a slightly smaller annulus and for small $\varepsilon$ the level curves of $b_\varepsilon$ are closed curves close to the $\Gamma_E$. So there are coordinates $(r,s)$, $s\in\mathbb T$, with $\Omega=dr\wedge ds$ and $b_\varepsilon=B_\varepsilon(r)$, smooth in $\varepsilon$ (action-angle variables for one degree of freedom). Here $|B_\varepsilon'(r)|=2\pi/\mathsf T_\varepsilon$, where $\mathsf T_\varepsilon$ is the period of the Hamiltonian flow of $b_\varepsilon$ on the level curve, and $\mathsf T_0=\mathsf T(E)$. So $B_0'\ne0$, and $B_0''\ne0$ by (H2). The bundle $\zeta:S^*\mathbb S\to\mathbb S$ is a principal circle bundle with the action $\Phi$. Over an annulus it is trivial; let $\phi_1$ be a fibre coordinate with $\phi_1\circ\Phi_u=\phi_1+u$. Then $\Xi_1-d\phi_1$ is the pullback of a 1-form $\theta_1$ on the annulus with $d\theta_1=dr\wedge ds$. So $\theta_1=(r+c)ds+dG$ with a constant $c$ and a function $G$. We replace $\phi_1$ by $\phi_1+G$ and $r$ by $r+c$, and get $\Xi_1=d\phi_1+r\,ds$. Now let $\kappa(\phi,I)$ be $I_1$ times the point of $S^*\mathbb S$ with the coordinates $\phi_1$, $s=\phi_2$, $r=I_2/I_1$. Then $\kappa^*\Xi=I_1(d\phi_1+\frac{I_2}{I_1}d\phi_2)$. The other statements are clear. $\square$

**4.2. Rescaling.** From now on $m=30$, $\ell=37$ and $N=\ell+1$; let
$$\Theta_i=\Theta_{\varepsilon,i}=\chi_\varepsilon\circ\kappa_{\varepsilon,i},\qquad P_{g,i}=p_g\circ\Theta_{\varepsilon,i}.$$
So $\Theta_i^*\Xi=I\cdot d\phi$, $P_{g,i}$ is homogeneous of degree $1$ in $I$, and for $g_\varepsilon=e^{2\varepsilon f}g_0$
$$P_{g_\varepsilon,i}=I_1\bigl(1-\varepsilon B_{\varepsilon,i}(I_2/I_1)\bigr)+\varepsilon^{N+1}\tilde r_{\varepsilon,i}(\phi,I).\tag{4.1}$$
The frequencies of this system are $(1+O(\varepsilon),O(\varepsilon))$. To get a system with a twist of size one we pass to a covering. Let $\mathsf m=\mathsf m(\varepsilon)=\lceil1/\varepsilon\rceil$, so that $\mathsf m\varepsilon\to1$, and
$$\Lambda_\varepsilon(x,J)=(\phi,I),\quad\phi=(\mathsf mx_1,x_2),\quad I=(1+J_1/\mathsf m,\ J_2);\qquad\mathcal H_{g,i}=\mathsf m\,(P_{g,i}\circ\Lambda_\varepsilon-1).$$
Here $x\in\mathbb T^2$, $J\in\mathcal D_i=(-a,a)\times\mathcal R_i^*$ with an open interval $\mathcal R_i^*$, $\mathcal R_i\subset\mathcal R_i^*$, $\overline{\mathcal R_i^*}\subset\mathcal R_i^+$, and $a=3+\max_i\sup_{\mathcal R_i^*}|B_{0,i}|$. The map $\Lambda_\varepsilon$ is an $\mathsf m$-fold covering of its image, $\Lambda_\varepsilon^*(dI\wedge d\phi)=dJ\wedge dx$, and it maps the flow of $\mathcal H_{g,i}$ to the flow of $\mathsf mP_{g,i}$. Let $h_i(J)=J_1-B_{0,i}(J_2)$.

**Lemma 4.3.** $\|\mathcal H_{g_\varepsilon,i}-h_i\|_{C^\ell(\mathbb T^2\times\mathcal D_i)}\to0$ as $\varepsilon\to0$.

*Proof.* By (4.1), $\mathcal H_{g_\varepsilon,i}=J_1-\mathsf m\varepsilon(1+\frac{J_1}{\mathsf m})B_{\varepsilon,i}\bigl(\frac{J_2}{1+J_1/\mathsf m}\bigr)+\mathsf m\varepsilon^{N+1}\tilde r_{\varepsilon,i}\circ\Lambda_\varepsilon$. The first two terms tend to $h_i$ with all derivatives. A derivative in $x_1$ costs a factor $\mathsf m$, so the $C^\ell$ norm of the last term is $O(\mathsf m^{\ell+1}\varepsilon^{N+1})=O(\varepsilon)$. $\square$

**Lemma 4.4.** For each $i$ there are functions $B_\varepsilon^\sharp$ of $I_2/I_1$, and functions $\mathcal G_\varepsilon,F_\varepsilon$ of $(\phi,I)$ that are homogeneous of degree $0$ in $I$, with bounds for all derivatives that are uniform in $\varepsilon$ (locally uniformly in $I_2/I_1\in\mathcal R_i^+$), such that
$$f\circ\Theta_{\varepsilon,i}=B_\varepsilon^\sharp(I_2/I_1)+\{P_{g_\varepsilon,i},\mathcal G_\varepsilon\}+\varepsilon^6F_\varepsilon,\qquad B_\varepsilon^\sharp\to B_{0,i}\ \text{ with all derivatives as }\varepsilon\to0 .$$

*Proof.* For a function $F(\phi,I)$ let $[F]_1$ be its mean over $\phi_1$ and $[F]$ its mean over $\phi$. Write $\partial_1^{-1}$, $\partial_2^{-1}$ for the primitives with mean zero in $\phi_1$ of functions with $[\cdot]_1=0$, and in $\phi_2$ of functions of $(\phi_2,I)$ with $[\cdot]=0$. Let $r=I_2/I_1$ and $\beta=1-\varepsilon B_\varepsilon(r)$. By (4.1), for $G$ homogeneous of degree $0$, $\{P_{g_\varepsilon,i},G\}=(\beta-r\beta')\partial_{\phi_1}G+\beta'\partial_{\phi_2}G+O(\varepsilon^{N+1})$, with $\beta'=-\varepsilon B_\varepsilon'(r)$. Hence
$$\{P,\partial_1^{-1}(F-[F]_1)\}=F-[F]_1+O(\varepsilon),\qquad\Bigl\{P,-\tfrac1{B'_\varepsilon(r)}\partial_2^{-1}([F]_1-[F])\Bigr\}=\varepsilon([F]_1-[F])+O(\varepsilon^{N+1}).\tag{4.2}$$
Let $F_0=f\circ\Theta_\varepsilon$. For $\varepsilon=0$ the mean of $F_0$ over $\phi_1$ is the mean of $f$ over a great circle, $[F_0]_1=b(\zeta)=B_0(r)$. So $[F_0]_1=B_0(r)+O(\varepsilon)$, and by the first formula in (4.2) $F_0=B_0(r)+\{P,G_0\}+\varepsilon F_1$. If a term $\varepsilon^jF_j$, $j\ge1$, is left, then (4.2) gives
$$\varepsilon^jF_j=\varepsilon^j[F_j]+\Bigl\{P,\ \varepsilon^j\partial_1^{-1}(F_j-[F_j]_1)-\varepsilon^{j-1}\tfrac1{B_\varepsilon'}\partial_2^{-1}([F_j]_1-[F_j])\Bigr\}+\varepsilon^{j+1}F_{j+1},$$
and $[F_j]$ is a function of $r$. We stop at $j=6$. All functions are bounded with all derivatives, uniformly in $\varepsilon$. $\square$

**4.3. The set $\mathcal W$.** For $\varepsilon\in(0,\varepsilon_1)$ we choose $\rho_\varepsilon\in(0,\varepsilon)$ such that for all $g\in\mathcal M$ with $\|g-g_\varepsilon\|_{C^\ell}<\rho_\varepsilon$ and all $i$
$$\|\mathcal H_{g,i}-\mathcal H_{g_\varepsilon,i}\|_{C^\ell}<\varepsilon,\qquad\bigl\|\{P_{g,i}-P_{g_\varepsilon,i},\mathcal G_\varepsilon\}\circ\Lambda_\varepsilon\bigr\|_{C^4}<\varepsilon .$$
This is possible, since $\varepsilon$ is fixed. Let $\mathcal W_\varepsilon=\{g\in\mathcal M:\|g-g_\varepsilon\|_{C^\ell}<\rho_\varepsilon\}$ and $\mathcal W=\bigcup_{0<\varepsilon<\varepsilon_0}\mathcal W_\varepsilon$, where $\varepsilon_0\le\varepsilon_1$ is chosen below. For $g\in\mathcal W_\varepsilon$ we always use $\Theta_{\varepsilon,i}$ and $\Lambda_\varepsilon$ with this $\varepsilon$. "As $\varepsilon\to0$" means: uniformly for $g\in\mathcal W_\varepsilon$. By Lemma 4.3,
$$\mathcal H_{g,i}\to h_i\ \text{ in }C^\ell(\mathbb T^2\times\mathcal D_i)\quad(\varepsilon\to0).\tag{4.3}$$

We apply Section 3 with $H_0=h_i$ and with $H_0=F(h_i)$, $F(z)=z+\frac12z^2$, on $\mathcal D_i$. The second function is used because of
$$\nabla F(h_i)=(1+h_i)\,(1,-B_{0,i}'(J_2)),\qquad\det D^2F(h_i)=-(1+h_i)B_{0,i}''(J_2).\tag{4.4}$$
So on $\{|h_i|<\frac12\}$ the map $\nabla F(h_i)$ is injective and $\det D^2F(h_i)\ne0$. On a level $\{\mathcal H=e\}$ the flow of $F(\mathcal H)$ is the flow of $\mathcal H$ with the speed multiplied by $1+e$. As $\mathcal D_0$ we take a compact rectangle in $\mathcal D_i$ that contains a neighbourhood of $\{J_2\in\mathcal R_i,|h_i(J)|\le1\}$; all tori below have $J(T)$ in this neighbourhood.

**4.4. Two symmetries.** *Deck transformations:* $\mathcal H_{g,i}$ is invariant under $(x_1,x_2,J)\mapsto(x_1+2\pi/\mathsf m,x_2,J)$. *Dilations:* let $\delta_s(x,J)=(x,\ \mathsf m(s(1+J_1/\mathsf m)-1),\ sJ_2)$. This is the map $I\mapsto sI$ in the variables $(x,J)$, so
$$1+\mathcal H_{g,i}\circ\delta_s/\mathsf m=s(1+\mathcal H_{g,i}/\mathsf m),\tag{4.5}$$
and $\delta_s$ maps orbits of $\mathcal H_{g,i}$ to orbits, with the same speed in $x$ (the derivative $\partial_IP$ is homogeneous of degree $0$).

Let $\gamma,\vartheta$ be small numbers that will be fixed in the proof of Proposition 4.6, and $\mathfrak T(g,i)=\mathfrak T_{\gamma/4,4\vartheta}(\mathcal H_{g,i})$. We define
$$R_i(g)=\bigl\{r\in\mathcal R_i:\ \text{there is }T\in\mathfrak T(g,i)\text{ with }\mathcal H_{g,i}=0\text{ on }T\text{ and }J_2(T)=r(1+J_1(T)/\mathsf m)\bigr\}.$$

**Lemma 4.5.** (a) $R_i(g)$ is compact. (b) For $r\in R_i(g)$ there is only one such torus $T$; we call it $\widetilde T_{i,r}(g)$. (c) It is invariant under the deck transformations.

*Proof.* (a) is 3.0(c). (b) Let $T,T'$ be two such tori. For a suitable $s$ the torus $\delta_sT$ has $J(\delta_sT)=J(T')$; since the $J$'s are bounded, $s=1+O(1/\mathsf m)$, and 3.0(b) applies (with $5\vartheta$ in place of $4\vartheta$): $\delta_sT=T'$. By (4.5) $s=1$. (c) The image of $T$ under a deck transformation is an invariant torus with the same $J$. By 3.0(b) it is equal to $T$. $\square$

So $\widetilde T_{i,r}(g)$ is the preimage under $\Lambda_\varepsilon$ of a torus $\{(\phi,\alpha+\nabla S(\phi)):\phi\in\mathbb T^2\}$, where
$$\alpha=\alpha_{i,r}(g)=(1+J_1/\mathsf m,\,J_2)=\alpha_1\cdot(1,r),\qquad J=J(\widetilde T_{i,r}(g)).$$
The conjugacy $u=\mathrm{id}+a$ also descends. Indeed, let $\Psi$ be the parametrization of $\widetilde T_{i,r}(g)$, lifted to $\mathbb R^2$, and $\delta$ the deck transformation $x_1\mapsto x_1+2\pi/\mathsf m$. Then $\Psi^{-1}\delta\Psi$ commutes with the irrational translation flow, so it is a translation by a vector $w$, and its $\mathsf m$-th power is the translation by $(2\pi,0)$; so $w=(2\pi/\mathsf m,0)$, and $a$ has the period $2\pi/\mathsf m$ in $\theta_1$. In the variables $\phi$ the conjugacy is $\theta\mapsto\theta+(\mathsf ma_1,a_2)(\theta_1/\mathsf m,\theta_2)$. The frequency of the flow of $P_{g,i}$ is
$$\omega=(\tilde\omega_1,\ \tilde\omega_2/\mathsf m),\qquad\tilde\omega=\omega(\widetilde T_{i,r}(g))\in DC_{\gamma/4}.\tag{4.6}$$

> **Proposition 4.6.** Assume (H), and let $\eta_2>0$. If $\gamma$, then $\vartheta$, then $\varepsilon_0$ are chosen small enough, there is $c_1>0$ such that for all $\varepsilon\in(0,\varepsilon_0)$, $g\in\mathcal W_\varepsilon$ and $i=1,\dots,L$ the following holds. For $r\in R_i(g)$ there are $\alpha=\alpha_{i,r}(g)=\alpha_1\cdot(1,r)$, $S=S_{i,r}(g)\in C^\infty(\mathbb T^2)$, a diffeomorphism $u=u_{i,r}(g)$ of $\mathbb T^2$ of class $C^\infty$, homotopic to the identity, with $\operatorname{mean}(u-\mathrm{id})=0$, and $\omega=\omega_{i,r}(g)\in\mathbb R^2$ such that:
>
> **(C1)** With $Y=\alpha+\nabla S$ we have $P_{g,i}(\phi,Y(\phi))=1$ and $Du\,\omega=\partial_IP_{g,i}(u,Y\circ u)$. So $T_{i,r}(g)=\Theta_i\{(\phi,Y(\phi))\}\subset\{p_g=1\}$ is an invariant torus of the geodesic flow. $\omega\in DC_{\gamma_\varepsilon}$ with $\gamma_\varepsilon>0$ depending only on $\varepsilon$ (and $\gamma$); $\omega\cdot\alpha=1$; $\omega_1\ge\frac12$; $\alpha_1\in[\frac12,2]$.
>
> **(C2)** $\sum_{i=1}^L\int_{R_i(g)}\alpha_1^2\,dr\ge(1-\eta-\eta_2)\frac{\mathrm{Area}(g)}{4\pi}$ and $\sum_{i\in\mathcal I'}\int_{R_i(g)}\alpha_1^2\,dr\ge(\kappa-\eta_2)\frac{\mathrm{Area}(g)}{4\pi}$.
>
> **(C3)** Let $\mu_{i,r}=\mu_{i,r}(g)$ be the invariant probability measure on $T_{i,r}(g)$ and $q_i(g;r)=\int f\,d\mu_{i,r}(g)$. Then $c_1|r-r'|\le|q_i(g;r)-q_i(g;r')|\le c_1^{-1}|r-r'|$ for $r,r'\in R_i(g)$, and $|q_i(g;r)-q_{i'}(g;r')|\ge c_1$ for $i\ne i'$.
>
> **(C4)** Let $\mathcal T_0$ be a compact interval with $g_t:=e^{2tf}g\in\mathcal W_\varepsilon$ for $t\in\mathcal T_0$. There are $C,c>0$ such that for $t,t'\in\mathcal T_0$, $r\in R_i(g_t)$, $r'\in R_i(g_{t'})$, $s\in[\frac12,2]$, $\alpha=\alpha_{i,r}(g_t)$, $\alpha'=\alpha_{i,r'}(g_{t'})$ with $|s\alpha'-\alpha|+|t'-t|\le c$:
> $$\bigl|s-1-\omega_{i,r}(g_t)\cdot(s\alpha'-\alpha)+(t'-t)\,q_i(g_t;r)\bigr|\le C\bigl(|s\alpha'-\alpha|^2+|t'-t|^2\bigr),$$
> $$|\omega_{i,r'}(g_{t'})-\omega_{i,r}(g_t)|\le C\bigl(|s\alpha'-\alpha|+|t'-t|\bigr).$$
>
> **(C5)** Let $i\in\mathcal I'$, $r\in R_i(g)$, $x\in\mathcal K$. The torus $T=T_{i,r}(g)$ meets $T_x^*\mathbb S$ in exactly two points $\xi^{(1)},\xi^{(2)}$, transversally, and $|\det(\xi^{(1)},\xi^{(2)})|\ge c_1$. If $d_j$ is the density at $x$, with respect to the area measure of $g$, of the image of the restriction of $\mu_{i,r}$ to the sheet of $T$ through $\xi^{(j)}$, then $c_1\le d_j\le c_1^{-1}$ and $|d_1-d_2|\ge c_1$.
>
> **(C6)** Let $\mathcal T_0$ be as in (C4). For $t\in\mathcal T_0$, $r\in R_i(g_t)$ all derivatives of $S_{i,r}(g_t)$ and of $u_{i,r}(g_t)$ are bounded, uniformly in $t$ and $r$. If $t_n\to t$, $r_n\in R_i(g_{t_n})$ and $r_n\to r$, then $r\in R_i(g_t)$ and $S,u,\alpha,\omega$ converge (in $C^\infty$) to those of $T_{i,r}(g_t)$.
>
> **(C7)** The closures of $\bigcup_{g\in\mathcal W_\varepsilon,i,r}T_{i,r}(g)$ and of $\bigcup_{g\in\mathcal W_\varepsilon,i,r}(-T_{i,r}(g))$ are disjoint, where $-T=\{(x,-\xi):(x,\xi)\in T\}$.

*Proof.* Lemmas 3.1 and 3.2 are used with $\gamma/4$ in place of $\gamma$ and with $5\vartheta\le\vartheta_0(\gamma/4)$, for $H_0=h_i$ and for $H_0=F(h_i)$. The order of the choices is: $\gamma$ (Lemma 3.3), then the constants of Lemmas 3.1, 3.2 and $\theta_3$ in (C3), then $\vartheta$, then $\varepsilon_0$.

*Choice of the tori.* Let $U_i=\{J:J_2\in\operatorname{int}\mathcal R_i,\ |h_i(J)|<\frac14\}$. By (4.4) the assumptions of Lemma 3.3 hold for $H_0=F(h_i)$ and $U_i$. Let $\eta_1>0$ be small, and take $\gamma$ from Lemma 3.3 (for all $i$), then $\vartheta$ small. By (4.3) $F(\mathcal H_{g,i})\in\mathcal B_\varrho$ for small $\varepsilon$, with $\varrho$ as small as we like. So $|U_i\setminus\mathcal C|\le\eta_1$ for $\mathcal C=\{J(T):T\in\mathfrak T_{\gamma,\vartheta}(F(\mathcal H_{g,i}))\}$. A torus $T\in\mathfrak T_{\gamma,\vartheta}(F(\mathcal H_{g,i}))$ with $J(T)\in U_i$ lies in a level $\{\mathcal H_{g,i}=e\}$ with $|e|<\frac12$; it is an invariant torus of $\mathcal H_{g,i}$ with the frequency $\omega(T)/(1+e)\in DC_{\gamma/2}$. By (4.5) $\delta_sT$ with $s=(1+e/\mathsf m)^{-1}$ is an invariant torus of $\mathcal H_{g,i}$ in the level $0$ with the same frequency, and it belongs to $\mathfrak T(g,i)$. The ratio $r(J)=J_2/(1+J_1/\mathsf m)$ is invariant under $\delta_s$. So $r(J)\in R_i(g)$ for all $J\in\mathcal C\cap U_i$ with $r(J)\in\mathcal R_i$.

*(C2).* If $r\in\mathcal R_i\setminus R_i(g)$, then the curve $\{J\in U_i:r(J)=r\}$ does not meet $\mathcal C$. If the distance of $r$ to $\partial\mathcal R_i$ is at least $C/\mathsf m$, this curve is a graph over a $J_1$-interval of length at least $\frac14$, and $dJ_1dJ_2=(1+J_1/\mathsf m)\,dJ_1dr$. So $|\mathcal R_i\setminus R_i(g)|\le8|U_i\setminus\mathcal C|+C/\mathsf m\le8\eta_1+C/\mathsf m$. As $\varepsilon\to0$, $\alpha_1=1+J_1/\mathsf m\to1$ uniformly and $\mathrm{Area}(g)\to4\pi$. By Lemma 4.2, $\sum_{i=1}^L|\mathcal R_i|=\frac1{2\pi}\sum\sigma(\mathcal A_i)=1-\eta$ and $\sum_{i\in\mathcal I'}|\mathcal R_i|=\kappa$. This gives (C2) if $\eta_1$ and $\varepsilon_0$ are small.

*(C4) and $\omega\cdot\alpha=1$.* We apply Lemma 3.2(i),(ii) to $H=\mathcal H_{g_t,i}$, $H'=\mathcal H_{g_{t'},i}$, $T=\widetilde T_{i,r}(g_t)$ and $T'=\delta_s\widetilde T_{i,r'}(g_{t'})$. We may assume $s-1=O(1/\mathsf m)$ (if $c$ is small, depending on $\varepsilon$), so that $T'\in\mathfrak T_{\gamma/4,5\vartheta}$. By (4.5) $H'|_{T'}=\mathsf m(s-1)$, and $H|_T=0$. Further $\Delta=J(T')-J(T)=(\mathsf m(s\alpha_1'-\alpha_1),s\alpha_2'-\alpha_2)$, so $\tilde\omega\cdot\Delta=\mathsf m\,\omega\cdot(s\alpha'-\alpha)$ by (4.6). Finally $H'-H=\mathsf m(e^{-(t'-t)f}-1)P_{g_t,i}\circ\Lambda_\varepsilon$, which on $T$ is $-\mathsf m(t'-t)f+O(|t'-t|^2)$. After division by $\mathsf m$ we get (C4), with constants that depend on $\varepsilon$. For $t=t'$, $r=r'$ and $s\to1$ we get $\omega\cdot\alpha=1$.

*(C1).* By (4.6), $|j\cdot\omega|=\frac1{\mathsf m}|(\mathsf mj_1,j_2)\cdot\tilde\omega|\ge\frac{\gamma}{4\mathsf m^3}|j|^{-2}$. By (4.3), $\tilde\omega$ is close to $\nabla h_i=(1,-B_{0,i}'(J_2))$ if $\vartheta$ and $\varepsilon$ are small, so $\omega_1=\tilde\omega_1\ge\frac12$. The smoothness is part of (C6).

*(C3).* Let $f^\sharp=B_\varepsilon^\sharp(I_2/I_1)+\varepsilon^6F_\varepsilon-\{P_{g,i}-P_{g_\varepsilon,i},\mathcal G_\varepsilon\}$. By Lemma 4.4, $f\circ\Theta_i=f^\sharp+\{P_{g,i},\mathcal G_\varepsilon\}$. The integral of $\{P_{g,i},\mathcal G_\varepsilon\}=X_{P_{g,i}}\mathcal G_\varepsilon$ with respect to an invariant measure vanishes. So $q_i(g;r)=\int F^\sharp d\mu_T$ with $F^\sharp=f^\sharp\circ\Lambda_\varepsilon$ and $T=\widetilde T_{i,r}(g)$. By the choice of $\mathcal W_\varepsilon$ and since $\|\varepsilon^6F_\varepsilon\circ\Lambda_\varepsilon\|_{C^4}=O(\varepsilon^6\mathsf m^4)$,
$$F^\sharp\to B_{0,i}(J_2)\quad\text{in }C^4(\mathbb T^2\times\mathcal D_i)\ \ (\varepsilon\to0).\tag{4.7}$$
First, $q_i(g;r)=B_{0,i}(r)+O(\vartheta)+o(1)$ as $\varepsilon\to0$. Since $B_{0,i}(\mathcal R_i)=\mathcal E_i$ and the intervals $\mathcal E_i$ are disjoint, this gives the last statement of (C3). Let now $r,r'\in R_i(g)$, $T=\widetilde T_{i,r}(g)$, $T'=\widetilde T_{i,r'}(g)$, $\Delta=J(T')-J(T)$. Both tori lie in $\{\mathcal H_{g,i}=0\}$. By Lemma 3.2(i) $\tilde\omega\cdot\Delta=O(|\Delta|^2)$, and $\tilde\omega_1\ge\frac12$; so there is $\theta_3>0$ such that $|\Delta_1|\le C|\Delta_2|$ if $|\Delta|\le\theta_3$, and then $r'-r=\Delta_2(1+O(1/\mathsf m))$. By Lemma 3.2(iv) and (4.7), $q_i(g;r')-q_i(g;r)=\Delta\cdot V_T(F^\sharp)+O(|\Delta|^2)$, where $V_T(F^\sharp)=(0,B_{0,i}'(J_2(T)))+O(\vartheta)+o(1)$ by Lemma 3.1(3). If $\theta_3$ is small, this proves the two-sided estimate for $|\Delta|\le\theta_3$. For $|\Delta|>\theta_3$ we use that $J_1(T)=B_{0,i}(J_2(T))+O(\vartheta)+o(1)$ and the same for $T'$; so $|\Delta_2|\ge c\theta_3$ and $|r-r'|\ge c\theta_3/2$ if $\vartheta$ and $\varepsilon$ are small compared with $\theta_3$, and $|q_i(g;r)-q_i(g;r')|\ge\min|B_{0,i}'||r-r'|-O(\vartheta)-o(1)\ge\frac12\min|B_{0,i}'||r-r'|$. The number $\theta_3$ and the constants of Lemma 3.2 depend on $\gamma$; they do not get worse if $\vartheta$ and $\varrho$ are decreased, because the classes $\mathfrak T_{\gamma,\vartheta}(H)$, $H\in\mathcal B_\varrho$, become smaller. So we can choose $\vartheta$ after $\theta_3$, and then $\varepsilon_0$.

*(C5).* First the model. Let $x\in\mathcal K$, $E=B_{0,i}(r)\in\mathcal E_i$. The covectors in $\Lambda_E\cap T_x^*\mathbb S$ correspond to the points of $C_x\cap\Gamma_E$ under $\xi\mapsto\zeta=x\times\xi$, which is an isometry of the unit circle of $T_x^*\mathbb S$ onto $C_x$. By (H3) and (H1) $C_x\cap\Gamma_E$ consists of two points, one from each pair $\pm\zeta_j$; we call them $\zeta_1,\zeta_2$. Let $\mu^0$ be the image of $d\phi/4\pi^2$ under $\phi\mapsto\kappa_{0,i}(\phi,(1,r))$, and $x(\phi)$ the base point of $\kappa_{0,i}(\phi,(1,r))$. Then $\partial_{\phi_1}x=\xi$ is the unit tangent vector of $C_\zeta$, orthogonal to $x$ and to $\zeta=\zeta(\phi_2)$, and $\partial_{\phi_2}x\cdot\zeta=-x\cdot\partial_{\phi_2}\zeta$ because $x\cdot\zeta=0$. In the coordinates $(r,s)$ of the proof of Lemma 4.2 the Hamiltonian flow of $b$ on $\mathbb S$, $\dot\zeta=\pm\zeta\times\nabla b(\zeta)$, is $\dot s=\pm B_{0,i}'(r)$. So $\partial_{\phi_2}\zeta=\pm\zeta\times\nabla b(\zeta)/B_{0,i}'(r)$, and the Jacobian of $\phi\mapsto x(\phi)$ is
$$|\partial_{\phi_2}x\cdot\zeta|=\frac{|x\cdot(\zeta\times\nabla b(\zeta))|}{|B_{0,i}'(r)|}=\frac{|\nabla b(\zeta)\cdot(x\times\zeta)|}{|B_{0,i}'(r)|}=\frac{|\partial_\tau b(\zeta)|}{|B_{0,i}'(r)|},$$
since $x\times\zeta$ is a unit tangent vector of $C_x$ at $\zeta$. So $\Lambda_E$ is transversal to $T_x^*\mathbb S$ at both points, the densities at $x$ are $\frac{|B_{0,i}'(r)|}{4\pi^2|\partial_\tau b(\zeta_j)|}$, $j=1,2$, and they are different by (H3). The set $\mathcal K\times\bigcup_{i\in\mathcal I'}\mathcal E_i$ is compact, so all this is uniform. Now $T_{i,r}(g)=\chi_\varepsilon\kappa_{\varepsilon,i}\{(\phi,Y(\phi))\}$ with $Y_1=1+(J_1+\partial_{x_1}\widetilde S)/\mathsf m$, $Y_2=J_2+\partial_{x_2}\widetilde S$ at $x=(\phi_1/\mathsf m,\phi_2)$, where $\|\nabla\widetilde S\|_{m}\le4\vartheta$. So the map $\phi\mapsto\Theta_i(\phi,Y(\phi))$ is $C^1$-close to $\phi\mapsto\kappa_{0,i}(\phi,(1,r))$, and the density of $\mu_{i,r}$ with respect to $d\phi/4\pi^2$ is $1+O(\vartheta)$. Hence (C5) holds if $\vartheta$ and $\varepsilon$ are small.

*(C7).* As $\varepsilon,\vartheta\to0$ the tori are close to the sets $\{|\xi|=1,\zeta\in\mathcal A_i\}$ and the tori $-T$ to $\{|\xi|=1,\zeta\in-\mathcal A_i\}$. These sets are compact and disjoint.

*(C6).* It suffices to consider $\widetilde T_{i,r}(g_t)$ in the variables $(x,J)$; $\varepsilon$ is fixed. The second statement, with convergence in $C^{m-1}$, follows from 3.0(b),(c) and Lemma 4.5. So we have to show that for every $j$ the embeddings $\theta\mapsto(u,Y\circ u)$ of these tori are bounded in $C^j$. The set of all $(t,r)$ is compact, so it is enough to show this in a neighbourhood of a given $(t_0,r_0)$. Let $\mathcal F_t=F(\mathcal H_{g_t,i})$ and $T_0=\widetilde T_{i,r_0}(g_{t_0})$. Since $\mathcal H_{g_{t_0},i}=0$ on $T_0$, $T_0$ is also an invariant torus of $\mathcal F_{t_0}$ with the same flow. The matrix $\operatorname{mean}(Du^{-1}(\mathcal F_{t_0})_{yy}Du^{-T})$ is close to $D^2F(h_i)$, so it is invertible, and by Fact R $T_0$ and its conjugacy are of class $C^\infty$. Hence the map $\Phi$ in the proof of Lemma 3.1 for $T_0$ is $C^\infty$, and
$$\mathcal F_t\circ\Phi(\theta,\eta)=\mathrm{const}+\omega_0\cdot\eta+O(|\eta|^2)+O(|t-t_0|),\qquad\omega_0=\omega(T_0),$$
where the last term is $O(|t-t_0|)$ with all derivatives. Let $(t,r)$ be close to $(t_0,r_0)$, $T=\widetilde T_{i,r}(g_t)$ and $\omega=\omega(T)\in DC_{\gamma/4}$. By the second statement $\omega$ is close to $\omega_0$. So Fact K, with a large number in place of $m$, applies to $\mathcal F_t\circ\Phi$ and the frequency $\omega$ if $(t,r)$ is close enough to $(t_0,r_0)$, depending on $j$. It gives an invariant torus $T^\#$ of $\mathcal F_t$ with the frequency $\omega$ whose embedding is bounded in $C^j$ and close to that of $T_0$. Both $T$ and $T^\#$ belong to $\mathfrak T_{\gamma/4,5\vartheta}(\mathcal F_t)$, they are close to each other, and they have the same frequency. By Lemma 3.2(iii) $0=A_T\Delta+O(|\Delta|^2)$ with $\Delta=J(T^\#)-J(T)$. As $A_T$ is close to the invertible matrix $D^2F(h_i)$ and $\Delta$ is small, $\Delta=0$, and $T=T^\#$ by 3.0(b). The conjugacies of $T$ and of $T^\#$ to the linear flow differ by a translation. This proves the bounds, and with them the convergence in $C^\infty$. $\square$

---
## 5. Quasimodes

Let $\varepsilon\in(0,\varepsilon_0)$, $g\in\mathcal W_\varepsilon$, and let $\mathcal T_0$ be a compact interval with $g_t=e^{2tf}g\in\mathcal W_\varepsilon$ for $t\in\mathcal T_0$. **In Sections 5–8 $C$ and $c$ denote positive constants that depend on $f,\varepsilon,g,\mathcal T_0$ (and on $\beta$, see Section 6), but not on $t$, $r$, $k$, $h$, $R$.** For $i=1,\dots,L$ let $\nu_i\in\mathbb Z^2$ and $U_{i,h}$ be as in Fact F for $\Theta_i=\Theta_{\varepsilon,i}$ on $\mathbb T^2\times\mathcal O_i$, where $\mathcal O_i=\{I:\frac14<I_1<4,\ I_2/I_1\in\mathcal R_i^+\}$. They do not depend on $t$ and $r$. For $k\in\mathbb Z^2$ let
$$z_k=z_{i,k}=k+\tfrac14\nu_i,\qquad\mathcal K_i(t)=\Bigl\{k\in\mathbb Z^2:\ z_{k,1}\ge k_0,\ \operatorname{dist}\bigl(z_{k,2}/z_{k,1},\,R_i(g_t)\bigr)\le C_3/z_{k,1}\Bigr\},$$
with constants $C_3$ and $k_0$ (large). For $k\in\mathcal K_i(t)$ let $r=r_i(t,k)$ be a point of $R_i(g_t)$ nearest to $z_{k,2}/z_{k,1}$, and put $q=q_i(g_t;r)$, $\omega=\omega_{i,r}(g_t)$, etc. We write $dA_t$ for the area measure of $g_t$ and $J_t=dA_t/d\sigma$.

> **Proposition 5.1.** For $t\in\mathcal T_0$, $k\in\mathcal K_i(t)$ and $0\le s\le|k|^{-19/10}$ there are $u=u_{t,s,i,k}\in C^\infty(\mathbb S)$ with $\|u\|_{L^2(dA_{t+s})}=1$ and $\mathcal L=\mathcal L_{t,i,k}(s)>0$, such that
>
> **(Q1)** $\|(-\Delta_{g_{t+s}}-\mathcal L^2)u\|_{L^2(dA_{t+s})}\le C|k|^{-2}$;
>
> **(Q2)** $|\mathcal L_{t,i,k}(0)-\omega\cdot z_k|\le C/|k|$; $\mathcal L_{t,i,k}$ is $C^1$ in $s$ and $|\partial_s\mathcal L+q\,\mathcal L|\le C|k|^{1/10}$;
>
> **(Q3)** $u=(1+o(1))\,J_t^{-1/2}\,U_{i,h}v$, where $h=\alpha_1/z_{k,1}$, $\alpha=\alpha_{i,r}(g_t)$, and
> $$v(\phi)=\rho(\phi)^{1/2}\exp\Bigl(\tfrac ih\bigl(\alpha\cdot\phi+S(\phi)\bigr)+i\,\mathsf n\cdot u_r^{-1}(\phi)\Bigr)\,\hat a(u_r^{-1}(\phi)),\qquad\mathsf n=(hz_k-\alpha)/h,\ |\mathsf n|\le C .$$
> Here $S=S_{i,r}(g_t)$, $u_r=u_{i,r}(g_t)$, $\rho=|\det Du_r^{-1}|$, and $\hat a$ tends to $1$ in $C^\infty(\mathbb T^2)$ as $|k|\to\infty$, uniformly in $t,s$.

*Proof.* We have $hz_k=(\alpha_1,\alpha_1z_{k,2}/z_{k,1})$ and $\alpha=(\alpha_1,\alpha_1r)$, so $|hz_k-\alpha|\le Ch$. The phase of $v$ is $\frac1hG$ with
$$G(\phi)=\alpha\cdot\phi+S(\phi)+h\mathsf n\cdot u_r^{-1}(\phi)=hz_k\cdot\phi+S(\phi)+h\mathsf n\cdot(u_r^{-1}(\phi)-\phi).$$
Since $u_r^{-1}-\mathrm{id}$ and $S$ are periodic, $v\in L^2_\nu$. Also $\nabla G=Y(\phi)+h\nabla(\mathsf n\cdot u_r^{-1})$, $Y=\alpha+\nabla S$.

*The equation.* Since $\Delta_{g_{t+s}}=e^{-2sf}\Delta_{g_t}$ in dimension two, (Q1) follows with $\mathcal L^2=h^{-2}\mu$ if
$$\bigl(\widehat P-\mu e^{2sf}\bigr)U_{i,h}v=O(h^4)\ \text{ in }L^2(\sigma),\qquad\widehat P=J_t^{1/2}(-h^2\Delta_{g_t})J_t^{-1/2},\tag{5.1}$$
because $h\asymp|k|^{-1}$. The operator $\widehat P$ is real and symmetric in $L^2(\mathbb S,\sigma)$ with the principal symbol $p_{g_t}^2$. By Fact F, up to $O(h^\infty)$, (5.1) means $(Q-\mu M_s)v=O(h^4)$, where $Q$ has the Weyl symbol $P^2+O(h^2)$, $P=P_{g_t,i}$, and $M_s=U^*e^{2sf}U=\sum_{l<8}\frac{(2s)^l}{l!}\mathrm{Op}^w_h(\tilde f_l)+O(s^8)$, $\tilde f_l=(f\circ\Theta_i)^l+O(h^2)$.

*Action on $v$.* Let $v=\mathcal V\hat a$ as in (Q3), with an arbitrary $\hat a\in C^\infty(\mathbb T^2)$. The usual expansion of $e^{-iG/h}\mathrm{Op}_h^w(\cdot)e^{iG/h}$ gives $Q\mathcal V\hat a=\mathcal V\bigl(\sum_{j\le6}h^jL_j\hat a\bigr)+O(h^7)$, where $L_j$ is a differential operator in $\theta$ of order at most $j$ whose coefficients are bounded with all derivatives (by (C6)). We compute $L_0$ and $L_1$. By (C1), $P(\phi,Y)=1$. Let $X(\phi)=\partial_I(P^2)(\phi,Y(\phi))=2\partial_IP(\phi,Y(\phi))$. By (C1), $Du_r\,(2\omega)=X\circ u_r$, that is, $D(u_r^{-1})X=2\omega$. So
$$P^2(\phi,\nabla G)=1+hX\cdot\nabla(\mathsf n\cdot u_r^{-1})+O(h^2)=1+2h\,\omega\cdot\mathsf n+O(h^2).$$
The transport term is $\frac hi(X\cdot\nabla+\frac12\operatorname{div}X)$. The density $\rho$ of $\mu_{i,r}$ satisfies $\operatorname{div}(\rho X)=0$, so $(X\cdot\nabla+\frac12\operatorname{div}X)(\rho^{1/2}\,\hat a\circ u_r^{-1})=\rho^{1/2}(2\omega\cdot\partial_\theta\hat a)\circ u_r^{-1}$. Since the term of order $h$ in the Weyl symbol of $Q$ vanishes,
$$L_0=1,\qquad L_1=2\,\omega\cdot\mathsf n+\tfrac2i\,\omega\cdot\partial_\theta .\tag{5.2}$$
In the same way $\mathrm{Op}_h^w(\tilde f_l)\mathcal V\hat a=\mathcal V(\hat f^l\hat a+hL_{l,1}\hat a+\dots)$, where $\hat f(\theta)=f\circ\Theta_i(\phi,Y(\phi))|_{\phi=u_r(\theta)}$. Its mean is $\operatorname{mean}\hat f=\int f\,d\mu_{i,r}=q$.

*Solution.* Let $\varpi=s/h$. Since $s\le|k|^{-19/10}$, $0\le\varpi\le Ch^{9/10}$. We look for $\mu=1+2h\,\omega\cdot\mathsf n+h\lambda$ and divide the equation by $h$:
$$\tfrac2i\,\omega\cdot\partial_\theta\hat a=\lambda\hat a-\sum_{j\ge2}h^{j-1}L_j\hat a+\mu\sum_{l\ge1}\frac{2^l\varpi^lh^{l-1}}{l!}\bigl(\hat f^l+hL_{l,1}+\dots\bigr)\hat a .$$
We solve it by formal power series $\hat a=1+\sum_{i+j\ge1}h^i\varpi^j\hat a_{ij}$, $\lambda=\sum_{i+j\ge1}h^i\varpi^j\lambda_{ij}$ with $\operatorname{mean}\hat a_{ij}=0$. At each order one has $\frac2i\omega\cdot\partial\hat a_{ij}=\lambda_{ij}+$ (known function), which determines $\lambda_{ij}$ and, by Fact S, $\hat a_{ij}$; all are bounded with all derivatives, uniformly in $t,k$. In the order $\varpi$ the known function is $2\hat f$, so
$$\lambda_{01}=-2q .$$
We take the sums over $i+j\le 5$. The error is $h\cdot O((h+\varpi)^6)=O(h^{1+54/10})=O(h^4)$. So (5.1) holds. Since $\widehat P$ is self-adjoint and $e^{2sf}>0$, $|\operatorname{Im}\mu|=O(h^4)$, and we may replace $\mu$ by its real part, a polynomial in $s$. By Fact F and $\operatorname{mean}|\hat a|^2=1+O(h+\varpi)$, the norm of $J_t^{-1/2}U_{i,h}v$ in $L^2(dA_{t+s})$ is $1+o(1)$; we normalize.

*(Q2).* $\mathcal L=h^{-1}\sqrt\mu$. For $s=0$: $\mathcal L=h^{-1}(1+h\,\omega\cdot\mathsf n+O(h^2))=h^{-1}(1+\omega\cdot(hz_k-\alpha))+O(h)=\omega\cdot z_k+O(h)$, since $\omega\cdot\alpha=1$. Further $\partial_s\mu=h\,\partial_s\lambda=\partial_\varpi\lambda=-2q+O(h+\varpi)$, so $\partial_s\mathcal L=\mathcal L\,\partial_s\mu/2\mu=-q\mathcal L+O(\mathcal L|k|^{-9/10})$. $\square$

**Lemma 5.2.** Let $t_n\in\mathcal T_0$, $k_n\in\mathcal K_i(t_n)$, $|k_n|\to\infty$, $0\le s_n\le|k_n|^{-19/10}$, $t_n\to t$, $r_n=r_i(t_n,k_n)\to r$. Let $u_n$ be the functions of Proposition 5.1, $h_n=\alpha_1/z_{k_n,1}$ and $w_n=J_{t_n}^{1/2}u_n$. Let $T_n=T_{i,r_n}(g_{t_n})$, $T=T_{i,r}(g_t)$, $\mu_T=\mu_{i,r}(g_t)$. Then

(a) $\langle\mathrm{Op}_{h_n}(b)w_n,w_n\rangle_{L^2(\sigma)}\to\int b\,d\mu_T$ for $b\in C_c^\infty(T^*\mathbb S)$;

(b) if the functions $b_n\in C_c^\infty(T^*\mathbb S)$ are bounded in $C^\infty$, have supports in a fixed compact set and vanish on $T_n$, then $\|\mathrm{Op}_{h_n}(b_n)w_n\|=O(h_n)$;

(c) if $b\in C_c^\infty(T^*\mathbb S)$ and $b=1$ in a neighbourhood of $T$, then $\|(1-\mathrm{Op}_{h_n}(b))w_n\|=O(h_n^{1/2})$;

(d) $\langle u_n,\overline{u_n}\rangle_{L^2(dA_{t_n+s_n})}\to0$.

*Proof.* By (C6), $T_n\to T$ in $C^\infty$. Let $v_n$ be as in (Q3), so $w_n=(1+o(1))U_{i,h_n}v_n$. By Fact F, $\mathrm{Op}_{h_n}(b)U_{i,h_n}v_n=U_{i,h_n}(\mathrm{Op}_{h_n}(b\circ\Theta_i)v_n+O(h_n))$, and $\mathrm{Op}_{h}(b\circ\Theta_i)v_n=b\circ\Theta_i(\phi,\nabla G_n(\phi))v_n+O(h_n)=b\circ\Theta_i(\phi,Y_n(\phi))\,v_n+O(h_n)$. This gives (b). It gives (a), because $|v_n|^2\,d\phi/4\pi^2=\rho_n(1+o(1))\,d\phi/4\pi^2$ is the invariant measure on $T_n$ in the variables $\phi$. For (c) note that $w_n$ is microlocalized in a compact set, so $\|(1-\mathrm{Op}(b))w_n\|^2=\langle\mathrm{Op}(|1-b|^2\chi)w_n,w_n\rangle+O(h_n)$ with a cut-off $\chi$, and apply (b). For (d) let $b$ be as in (c), with $b=0$ in a neighbourhood of $-T$ (C7). Then $\langle w_n,\overline{w_n}\rangle=\langle\mathrm{Op}(b)w_n,\overline{w_n}\rangle+o(1)=\langle w_n,\mathrm{Op}(b)^*\overline{w_n}\rangle+o(1)$, and $\overline{\mathrm{Op}(b)^*\overline{w_n}}=\mathrm{Op}(b')w_n+O(h_n)$ with $b'(x,\xi)=b(x,-\xi)$, which vanishes near $T$. So this tends to $0$, and $e^{2s_nf}\to1$. $\square$

---

## 6. For most parameters most quasi-eigenvalues are isolated

We fix $\beta\in(0,\frac14)$. Let $R\ge R_0$ be large. If $k\in\mathcal K_i(t)$ and $\mathcal L_{t,i,k}(s)\in[\beta R-1,R+1]$, then $R/C_4\le|k|\le C_4R$ by (Q2), since $\omega\cdot z_k=z_{k,1}/\alpha_1+O(1)$. Let $s_1=(C_4R)^{-19/10}$. We divide $\mathcal T_0$ into consecutive intervals ("cells") $[t_j,t_{j+1})$ of length $s_1$ (the last one may be shorter). For $t=t_j+s$ in the $j$-th cell and $k\in\mathcal K_i(t_j)$ with $|k|\le C_4R$ let
$$\mathcal L_{i,k}(t)=\mathcal L_{t_j,i,k}(s),\qquad u_{i,k}^t=u_{t_j,s,i,k}\quad\text{(a quasimode of }-\Delta_{g_t}).$$
Let $\mathcal Q(t)=\mathcal Q_R(t)$ be the set of all $(i,k)$ with $k\in\mathcal K_i(t_j)$, $|k|\le C_4R$ and $\mathcal L_{i,k}(t)\in[\beta R-1,R+1]$. We say that $(i,k)\in\mathcal Q(t)$ is *isolated at $t$* if $|\mathcal L_{i,k}(t)-\mathcal L_{i',l}(t)|>R^{-2}$ for all $(i',l)\in\mathcal Q(t)$, $(i',l)\ne(i,k)$.

> **Proposition 6.1.** $\displaystyle\int_{\mathcal T_0}\#\{(i,k)\in\mathcal Q_R(t):\ (i,k)\text{ is not isolated at }t\}\,dt\le C\,R^{2-\frac3{10}}$.

*Proof.* We write $q_{i,k}=q_i(g_{t_j};r_i(t_j,k))$ and $\omega_{i,k}=\omega_{i,r_i(t_j,k)}(g_{t_j})$ for the values at the beginning of the cell in question. For $(i,k),(i',l)$ let $\varrho=\varrho((i,k),(i',l))=|z_{k,2}/z_{k,1}-z_{l,2}/z_{l,1}|$ if $i=i'$, and $\varrho=1$ if $i\ne i'$. By (C3)
$$c\varrho-C/R\le|q_{i,k}-q_{i',l}|\le C\varrho+C/R .\tag{6.1}$$

*Comparison of different cells.* Let $k\in\mathcal K_i(t_j)$, $l\in\mathcal K_i(t_{j'})$ (same $i$), $\mathcal L_{i,k}(t_j)\in[\beta R-2,R+2]$, $|l-k|\le cR$, $|t_{j'}-t_j|\le c$. Then
$$\mathcal L_{i,l}(t_{j'})-\mathcal L_{i,k}(t_j)=\omega_{i,k}\cdot(l-k)-(t_{j'}-t_j)\,q_{i,k}\,\mathcal L_{i,k}(t_j)+O\Bigl(\frac{1+|l-k|^2}R+R|t_{j'}-t_j|^2\Bigr).\tag{6.2}$$
To see this, let $t=t_j$, $t'=t_{j'}$, $\alpha=\alpha_{i,r}(g_t)$ with $r=r_i(t,k)$, $h=\alpha_1/z_{k,1}$, $\alpha'=\alpha_{i,r'}(g_{t'})$ with $r'=r_i(t',l)$, $\omega,\omega'$ the frequencies, and $s'=hz_{l,1}/\alpha_1'$. Then $hz_k-\alpha=O(h)$, $hz_l-s'\alpha'=O(h)$ and $|s'\alpha'-\alpha|\le h|l-k|+Ch$. If the constants $c$ are small and $R$ is large, $s'$ is close to $1$, because $|r'-r|\le C(1+|l-k|)/R$ and $(t,r)\mapsto\alpha_{i,r}(g_t)$ is uniformly continuous by (C6). By (Q2), $\omega'\cdot\alpha'=1$ and (C4),
$$h\mathcal L_{i,l}(t')=h\omega'\cdot z_l+O(h^2)=s'+\omega'\cdot(hz_l-s'\alpha')+O(h^2)=s'+\omega\cdot(hz_l-s'\alpha')+O(h^2+|s'\alpha'-\alpha|^2+|t'-t|^2),$$
$$s'=1+\omega\cdot(s'\alpha'-\alpha)-(t'-t)q_{i,k}+O(|s'\alpha'-\alpha|^2+|t'-t|^2),\qquad h\mathcal L_{i,k}(t)=1+\omega\cdot(hz_k-\alpha)+O(h^2).$$
So $h(\mathcal L_{i,l}(t')-\mathcal L_{i,k}(t))=h\omega\cdot(l-k)-(t'-t)q_{i,k}+O(h^2(1+|l-k|^2)+|t'-t|^2)$. Divide by $h$ and use $h^{-1}=\mathcal L_{i,k}(t)+O(1)$ and $|t'-t|\le\frac1R+R|t'-t|^2$.

*Step 1: near pairs.* Let $i=i'$, $0<|l-k|\le R^{1/5}$, in the same cell. By (6.2) with $t'=t$ and (C1), $|\mathcal L_{i,l}(t_j)-\mathcal L_{i,k}(t_j)|\ge cR^{-2/5}-CR^{-3/5}$. By (Q2) each $\mathcal L$ changes in the cell by at most $CRs_1\le CR^{-9/10}$. So $|\mathcal L_{i,l}(t)-\mathcal L_{i,k}(t)|>R^{-2}$ in the whole cell.

*Step 2: far pairs in one cell.* Let $i=i'$ and $|l-k|>R^{1/5}$, or $i\ne i'$. We call the pair *resonant* in the $j$-th cell if $|\mathcal L_{i,k}(t)-\mathcal L_{i',l}(t)|\le R^{-2}$ for some $t$ of the cell for which both belong to $\mathcal Q(t)$. Then the difference is at most $1$ in the whole cell. We claim that for $i=i'$
$$|l-k|\le C(1+R\varrho),\quad\text{hence }\varrho\ge cR^{-4/5}.\tag{6.3}$$
In fact $\mathcal L_{i,k}(t_j)=\omega\cdot z_k+O(1/R)=z_{k,1}\,\omega\cdot(1,r)+O(1)=z_{k,1}/\alpha_1+O(1)$, where $\alpha_1=\alpha_{i,r,1}(g_{t_j})$. As a function of $r\in R_i(g_{t_j})$, $\alpha_{i,r,1}$ is Lipschitz, uniformly in $t_j$. It is enough to see this for small $|r-r'|$, and then $|\alpha'-\alpha|$ is small by (C6). By (C4) with $t=t'$, $s=1$ we have $\omega\cdot(\alpha'-\alpha)=O(|\alpha'-\alpha|^2)$, where $\alpha'-\alpha=(\alpha_1'-\alpha_1)(1,r')+\alpha_1(0,r'-r)$ and $\omega\cdot(1,r')=1/\alpha_1+O(|r-r'|)$. So $|z_{k,1}-z_{l,1}|\le C(1+R\varrho)$, and $z_{k,2}=z_{k,1}(z_{k,2}/z_{k,1})$ gives the same for the second coordinates. This proves (6.3).

In a resonant cell, by (Q2) and (6.1),
$$|\partial_t(\mathcal L_{i,k}-\mathcal L_{i',l})|\ge\mathcal L_{i,k}|q_{i,k}-q_{i',l}|-C-CR^{1/10}\ge cR\varrho,$$
because $R\varrho\ge cR^{1/5}$. So $\mathcal L_{i,k}-\mathcal L_{i',l}$ is monotone in the cell, and
$$|\{t\text{ in the cell}:\ |\mathcal L_{i,k}(t)-\mathcal L_{i',l}(t)|\le R^{-2}\}|\le\frac{CR^{-3}}{\varrho}.\tag{6.4}$$

*Step 3: number of cells.* Let $\mathcal J\subset\mathcal T_0$ be an interval of length at most $R^{-9/10}$. We fix a far pair and consider two cells $j,j'$ that begin in $\mathcal J$ and in which it is resonant. Let $D=\mathcal L_{i,k}-\mathcal L_{i',l}$. By (6.2) with $l=k$, applied to $(i,k)$ and to $(i',l)$,
$$D(t_{j'})-D(t_j)=-(t_{j'}-t_j)\bigl(q_{i,k}-q_{i',l}\bigr)\mathcal L_{i,k}(t_j)+O\bigl(|t_{j'}-t_j||D(t_j)|\bigr)+O\Bigl(\frac1R+R|t_{j'}-t_j|^2\Bigr).$$
The left side is $O(R^{-2}+R\varrho s_1)$, since in a resonant cell $|\partial_tD|\le CR\varrho$. As $|t_{j'}-t_j|\le R^{-9/10}$ and $\varrho\ge cR^{-4/5}$, the terms $R|t_{j'}-t_j|^2$ and $|t_{j'}-t_j|$ are small compared with $R\varrho|t_{j'}-t_j|$. So $R\varrho|t_{j'}-t_j|\le C(R^{-1}+R\varrho s_1)$. Hence the pair is resonant in at most
$$C\Bigl(1+\frac{R^{-2}}{\varrho s_1}\Bigr)\le C\bigl(1+R^{-1/10}\varrho^{-1}\bigr)\tag{6.5}$$
cells that begin in $\mathcal J$.

*Step 4: number of partners.* We fix $(i,k)$, $\mathcal J$ as in Step 3, and a dyadic number $\varrho_0\in[cR^{-4/5},C]$. We claim that there are at most $CR\varrho_0R^{1/10}$ pairs $(i',l)$ that are resonant with $(i,k)$ in some cell beginning in $\mathcal J$ and have $\varrho\in[\varrho_0,2\varrho_0]$. Let $l,l'$ be two such partners with the same $i'$, $l_2=l_2'$ and $|l-l'|\le c_6R$, for the cells $j$ and $j'$. The quantity $\mathcal L_{i,k}$ changes by at most $CR^{1/10}$ from one of these cells to the other, by (6.2). So $|\mathcal L_{i',l'}(t_{j'})-\mathcal L_{i',l}(t_j)|\le CR^{1/10}$, and by (6.2) for $(i',l),(i',l')$, with $\omega_1\ge\frac12$,
$$\tfrac12|l_1'-l_1|\le CR^{1/10}+\tfrac CR|l_1'-l_1|^2 .$$
If $c_6$ is small, this gives $|l_1'-l_1|\le CR^{1/10}$. So in a square of side $c_6R/2$ there are for each $l_2$ at most $CR^{1/10}$ partners. By (6.3) the partners with $i'=i$ lie in a ball of radius $C(1+R\varrho_0)\le CR\varrho_0$ around $k$, and those with $i'\ne i$ (where $\varrho_0\asymp1$) in a ball of radius $CR$. This proves the claim.

*Step 5: sum.* By (6.4), (6.5) and Step 4 the measure of the set of all $t$ in cells beginning in $\mathcal J$ for which $(i,k)$ belongs to $\mathcal Q(t)$ and is not isolated is at most
$$\sum_{\varrho_0}CR\varrho_0R^{\frac1{10}}\Bigl(1+\frac{R^{-1/10}}{\varrho_0}\Bigr)\frac{R^{-3}}{\varrho_0}\le CR^{-\frac{19}{10}}\Bigl(\log R+R^{-\frac1{10}+\frac45}\Bigr)\le CR^{-\frac{12}{10}} .$$
There are at most $CR^{9/10}$ intervals $\mathcal J$ and at most $CR^2$ pairs $(i,k)$. So the integral is at most $CR^{2+\frac9{10}-\frac{12}{10}}$. $\square$

**Corollary 6.2.** Let $R_n=(1+\beta)^n$. For almost every $t\in\mathcal T_0$ there is $n_0(t)$ such that for $n\ge n_0(t)$ at most $R_n^{2-\frac1{10}}$ elements of $\mathcal Q_{R_n}(t)$ are not isolated at $t$.

*Proof.* By Proposition 6.1 the set of all $t$ for which this fails for a given $n$ has measure at most $CR_n^{-1/5}$, and $\sum_nR_n^{-1/5}<\infty$. $\square$

---

## 7. Most eigenfunctions live on one pair of tori

Let $t\in\mathcal T_0$ be as in Corollary 6.2, $R=R_n$ with $n\ge n_0(t)$. We write $g_*=g_t$. For $(i,k)\in\mathcal Q_R(t)$ let
$$\mathcal N_{i,k}=\bigl[\mathcal L_{i,k}(t)-\tfrac13R^{-2},\ \mathcal L_{i,k}(t)+\tfrac13R^{-2}\bigr],$$
and let $\mathcal G_R$ be the set of all isolated $(i,k)\in\mathcal Q_R(t)$ with $\mathcal L_{i,k}(t)\in[\beta R+1,R-1]$ for which exactly two eigenvalues $\lambda_j(g_*)$ (with multiplicity) have $\sqrt{\lambda_j}\in\mathcal N_{i,k}$.

> **Proposition 7.1.** Let $N_R=\#\{j:\beta R\le\sqrt{\lambda_j(g_*)}\le R\}$. (a) The intervals $\mathcal N_{i,k}$, $(i,k)\in\mathcal G_R$, are disjoint, and for large $n$
> $$2\,\#\{(i,k)\in\mathcal G_R:\ i\in\mathcal I'\}\ge(\kappa-2\eta-3\eta_2-o(1))\,N_R\qquad(R=R_n\to\infty).$$
> (b) Let $(i,k)\in\mathcal G_R$, let $\psi$ be a real eigenfunction of $-\Delta_{g_*}$ with an eigenvalue $\lambda$, $\sqrt\lambda\in\mathcal N_{i,k}$, $\|\psi\|_{L^2(dA_{g_*})}=1$. Then there is $\theta\in\mathbb R$ with $\|\psi-\sqrt2\operatorname{Re}(e^{i\theta}u^t_{i,k})\|=o(1)$, uniformly as $R\to\infty$.

*Proof.* *Each interval contains at least two eigenvalues.* Let $u=u_{i,k}^t$ and let $\Pi$ be the spectral projection of $-\Delta_{g_*}$ for $\{\lambda:\sqrt\lambda\in\mathcal N_{i,k}\}$. On the range of $1-\Pi$ we have $|-\Delta_{g_*}-\mathcal L_{i,k}^2|\ge\frac13R^{-2}\mathcal L_{i,k}\ge cR^{-1}$. So (Q1) gives $\|(1-\Pi)u\|\le CR^{-1}$, and the same holds for $\bar u$, because $\Delta_{g_*}$ is real. By Lemma 5.2(d) and compactness $\langle u,\bar u\rangle\to0$ uniformly as $R\to\infty$. So for large $R$ the functions $\Pi u,\Pi\bar u$ are linearly independent, and the rank of $\Pi$ is at least $2$.

*Counting.* Let $G$ be the number of isolated $(i,k)\in\mathcal Q_R(t)$ with $\mathcal L_{i,k}(t)\in[\beta R+1,R-1]$, and $G'$ the number of those with $i\in\mathcal I'$. Their intervals $\mathcal N_{i,k}$ are disjoint and contained in $[\beta R,R]$. We show that
$$2G\ge(1-\eta-\eta_2-o(1))N_R,\qquad2G'\ge(\kappa-\eta_2-o(1))N_R.\tag{7.1}$$
Let $t_j$ be the beginning of the cell of $t$. For $i=1,\dots,L$ let $\mathcal C_i=\{s\,\alpha_{i,r}(g_{t_j}):r\in R_i(g_{t_j}),\ \beta+C/R\le s\le1-C/R\}\subset\mathbb R^2$. In the coordinates $I=I_1(1,r)$ we have $dI_1dI_2=I_1dI_1dr$, hence $|\mathcal C_i|=\frac12(1-\beta^2)\int_{R_i(g_{t_j})}\alpha_1^2dr-O(1/R)$. The unit squares with centres $z_k=k+\frac14\nu_i$ cover the plane. If the square around $z_k$ meets $R\,\mathcal C_i$ in the point $Rs\alpha_{i,r}(g_{t_j})$, then $|z_k-Rs\alpha|\le1$, so $k\in\mathcal K_i(t_j)$ if $C_3$ is large, and by (Q2) and the Lipschitz bound for $r\mapsto\alpha_{i,r,1}$ (proof of (6.3)) $\mathcal L_{i,k}(t)=z_{k,1}/\alpha_1+O(1)=Rs+O(1)\in[\beta R+1,R-1]$ if the constant in the definition of $\mathcal C_i$ is large. So the number of $k$ with $\mathcal L_{i,k}(t)\in[\beta R+1,R-1]$ is at least $R^2|\mathcal C_i|$. By (C2), Fact W and $\mathrm{Area}(g_{t_j})\to\mathrm{Area}(g_*)$,
$$2\sum_{i=1}^LR^2|\mathcal C_i|\ge(1-\beta^2)(1-\eta-\eta_2)\frac{\mathrm{Area}(g_*)}{4\pi}R^2-o(R^2)=(1-\eta-\eta_2-o(1))N_R,$$
and similarly for the sum over $i\in\mathcal I'$. By Corollary 6.2 only $o(R^2)$ of these $(i,k)$ are not isolated. This proves (7.1).

Let $n_{i,k}\ge2$ be the number of eigenvalues with $\sqrt{\lambda_j}\in\mathcal N_{i,k}$. By disjointness $\sum(n_{i,k}-2)\le N_R-2G\le(\eta+\eta_2+o(1))N_R$, where the sum is over the $G$ isolated pairs. So $n_{i,k}\ge3$ for at most $(\eta+\eta_2+o(1))N_R$ of them, and
$$2\#\{(i,k)\in\mathcal G_R:i\in\mathcal I'\}\ge2G'-2(\eta+\eta_2+o(1))N_R\ge(\kappa-2\eta-3\eta_2-o(1))N_R .$$

*(b)* The range of $\Pi$ has dimension two and contains $\psi$, and $\Pi u=u+o(1)$, $\Pi\bar u=\bar u+o(1)$ with $\langle u,\bar u\rangle=o(1)$. So $\psi=c_1u+c_2\bar u+o(1)$. Since $\psi$ is real, $c_2=\overline{c_1}+o(1)$, and $\|\psi\|=1$ gives $|c_1|=2^{-1/2}+o(1)$. $\square$

**Proof of Theorem 5.** Take $\mathcal I'=\{1,\dots,L\}$; (H3) has not been used so far, except in (C5), which is not needed here. Then $\kappa=1-\eta$. Let $\mathsf M$ be the set of all $j$ with $\sqrt{\lambda_j(g_*)}\in\mathcal N_{i,k}$ for some $(i,k)\in\mathcal G_{R_n}$ and some $n\ge n_0(t)$. By Proposition 7.1(a) it contains at least $(1-3\eta-3\eta_2-o(1))N_{R_n}$ of the $j$ with $\beta R_n\le\sqrt{\lambda_j}\le R_n$. As in (9.2) below, the lower density of $\mathsf M$ is at least $(1-3\eta-3\eta_2)(1-\beta^2)(1+\beta)^{-2}$, which is at least $1-3\eta-\delta_1$ if $\eta_2$ and $\beta$ are small. By Proposition 7.1(b) the eigenfunctions with $j\in\mathsf M$ are $\sqrt2\operatorname{Re}(e^{i\theta}u)+o(1)=2^{-1/2}(e^{i\theta}u+e^{-i\theta}\bar u)+o(1)$ with quasimodes $u$. By Lemma 5.2(a), along a subsequence the semiclassical measures of $u$ and $\bar u$ are $\mu_T$ and $\mu_{-T}$ for one torus $T=T_{i,r}(g_*)$, and by Lemma 5.2(c) and (C7) the mixed terms $\langle\mathrm{Op}(b)u,\bar u\rangle$ tend to $0$. ($h$ and $\lambda_j^{-1/2}$ differ by a factor $1+o(1)$.) $\square$

---
## 8. Two waves, and the number of nodal domains

This section follows Sections 6 and 7 of the project's paper *Small potentials on the sphere and eigenfunctions with few nodal domains* (`paper/nodal-count-small-potentials/`, "[P]" below). The proofs are repeated in the form that is needed here.

**Lemma 8.1** ([P, Lemma 7.1]; for orthogonal directions Kurlberg–Wigman). Let $a_1>a_2>0$, let $\eta_1,\eta_2\in\mathbb R^2$ be unit vectors, $\mathsf s=|\det(\eta_1,\eta_2)|>0$, $\rho\ge1$ and $R_1=(2\rho+\pi)/\mathsf s$. There is $\epsilon_1>0$, a continuous function of $(a_1,a_2,\mathsf s)$, such that: if $\theta_1,\theta_2\in\mathbb R$, $F(y)=\sum_{j=1,2}a_j\cos(\eta_j\cdot y+\theta_j)$ and $\|f-F\|_{C^1(|y|\le R_1)}\le\epsilon_1$, then the disc $\{|y|\le\rho\}$ is contained in a set $Q\subset\{|y|\le R_1\}$ such that $\{f\ne0\}\cap Q$ has at most $\rho+3$ connected components.

*Proof.* Use the coordinates $p=\eta_1\cdot y+\theta_1$, $w=\eta_2\cdot y+\theta_2$. For fixed $w$ the function $F$ has the sign $(-1)^l$ on the lines $p=\pi l$, $l\in\mathbb Z$, with $|F|\ge a_1-a_2$; and where $|F|\le\epsilon_1$, $|a_1\cos p|\le a_2+\epsilon_1$, so $|\partial_pF|=a_1|\sin p|$ is bounded below. If $\epsilon_1$ is small, the same is true for $f$: it alternates on the lines $p=\pi l$, and at its zeros $\partial_pf$ has the sign of $-\sin p$ and is not zero. So for each $w$ there is exactly one zero between two neighbouring lines, and it depends continuously on $w$. Let $Q=\{\pi l_-\le p\le\pi l_+,|w-\theta_2|\le\rho\}$ be the smallest such set that contains the disc. Then $\{f\ne0\}\cap Q$ is a union of $l_+-l_-+1\le\rho+3$ connected sets between consecutive graphs. $\square$

**8.1. Setting.** Let $g\in\mathcal W_\varepsilon$, $\mathcal T_0$ and $t\in\mathcal T_0$ be as before, $g_*=g_t$, $i\in\mathcal I'$. We consider sequences $t_n\to t$, $k_n$, $s_n$, $u_n$, $h_n\to0$, $r_n\to r$ as in Lemma 5.2, metrics $g^{(n)}\to g_*$ in $C^\infty$, and *real* functions $\psi_n$ with
$$-\Delta_{g^{(n)}}\psi_n=\lambda^{(n)}\psi_n,\qquad h_n^2\lambda^{(n)}\to1,\qquad\|\psi_n-\sqrt2\operatorname{Re}(e^{i\theta_n}u_n)\|_{L^2(\sigma)}\to0,\quad\theta_n\in\mathbb R.\tag{8.1}$$
Let $T_n$, $T=T_{i,r}(g_*)$, $\mu_T$ be as in Lemma 5.2, and for $x\in\mathcal K$ let $\xi^{(j)}(x)$, $d_j(x)$ be as in (C5) for $T$ and $g_*$. They are continuous on $\mathcal K$ up to the numbering, and they extend smoothly to a neighbourhood of each point of $\mathcal K$ by transversality.

**Proposition 8.2.** Every $x_0\in\mathcal K$ has a neighbourhood $V$, a coordinate disc, such that after passing to a subsequence
$$u_n=\sum_{j=1,2}A_j\,e^{iS_{j,n}/h_n}+o(1)\quad\text{in }L^2(V),$$
where $A_j\in L^2(V)$, $|A_j|^2=d_j$ almost everywhere, the real functions $S_{j,n}\in C^\infty(V)$ are bounded in $C^2$, and $dS_{j,n}\to\xi^{(j)}$ uniformly on $V$.

*Proof.* By (C5) and (C6) there is a disc $V'\ni x_0$ such that for large $n$ the part of $T_n$ over $V'$ consists of two disjoint graphs of closed 1-forms $dS_{j,n}$, $j=1,2$, with $dS_{j,n}\to\xi^{(j)}$ in $C^\infty$. Let $\zeta_0\in C_c^\infty(V')$ be equal to $1$ on a smaller disc $V$, and let $\chi_1,\chi_2\in C_c^\infty(T^*V')$ have disjoint supports, with $\chi_j=\zeta_0(x)$ in a neighbourhood of the $j$-th sheet of $T$ over $\operatorname{supp}\zeta_0$. Let $w_n=J_{t_n}^{1/2}u_n$. By Lemma 5.2(c) we may insert a cut-off in $\xi$, and then Lemma 5.2(b) gives $\zeta_0w_n=\sum_j\mathrm{Op}_{h_n}(\chi_j)w_n+o(1)$ in $L^2$. Let $w_{j,n}=\zeta_1\mathrm{Op}_{h_n}(\chi_j)w_n=\mathrm{Op}_{h_n}(\chi_j)w_n+O(h_n^\infty)$ with $\zeta_1\in C_c^\infty(V')$, $\zeta_1=1$ near the projections of $\operatorname{supp}\chi_1$ and $\operatorname{supp}\chi_2$. In the coordinates of $V'$ the symbol $(\xi_l-\partial_lS_{j,n}(x))\chi_j(x,\xi)$ vanishes on $T_n$. So by Lemma 5.2(b)
$$\Bigl\|\Bigl(\frac{h_n}i\partial_l-\partial_lS_{j,n}\Bigr)w_{j,n}\Bigr\|=O(h_n),\qquad l=1,2.$$
Hence $A_{j,n}'=e^{-iS_{j,n}/h_n}w_{j,n}$ is bounded in $H^1$, with supports in a fixed compact subset of $V'$. By Rellich's theorem $A_{j,n}'\to A_j'$ in $L^2$ for a subsequence. This gives the asserted form of $u_n$ on $V$ with $A_j=J_t^{-1/2}A_j'$. For $b_0\in C_c^\infty(V)$, Lemma 5.2(a) gives $\int b_0|A_j'|^2d\sigma=\lim\langle b_0\mathrm{Op}(\chi_j)w_n,\mathrm{Op}(\chi_j)w_n\rangle=\int b_0\chi_j^2\,d\mu_T$. So $|A_j'|^2\sigma=|A_j|^2dA_{g_*}$ is on $V$ the image of the restriction of $\mu_T$ to the $j$-th sheet. $\square$

**Lemma 8.3.** After passing to a subsequence the following holds for all $\mathsf R\ge1$, $\epsilon>0$. For $n\ge n_0(\mathsf R,\epsilon)$ there is a measurable set $\mathcal K_n\subset\mathcal K$ with $\sigma(\mathcal K\setminus\mathcal K_n)\le\epsilon$ such that for every $x\in\mathcal K_n$ there are $\theta_1,\theta_2\in\mathbb R$ with
$$\Bigl\|\psi_n(\exp_x(h_ny))-\sum_{j=1,2}\sqrt{2d_j(x)}\cos\bigl(\xi^{(j)}(x)\cdot y+\theta_j\bigr)\Bigr\|_{C^1(\{y\in T_x\mathbb S:|y|\le\mathsf R\})}\le\epsilon .$$
Here $\exp$ and $|y|$ belong to $g_*$, and $|\xi^{(j)}(x)|_{g_*}=1$.

*Proof.* Finitely many of the discs $V$ of Proposition 8.2 cover $\mathcal K$; we pass to a subsequence that works for all of them, and it is enough to consider one compact set $\mathcal K'\subset V$ in place of $\mathcal K$. By (8.1), $\psi_n=\sum_j\sqrt{2d_j}\cos(S_{j,n}/h_n+\arg A_j+\theta_n)+o(1)$ in $L^2(V)$. Let $\tau_y(x)=\exp_x(h_ny)$, with a smooth orthonormal frame identifying $T_x\mathbb S$ with $\mathbb R^2$, and
$$F_{n,x}(y)=\sqrt2\operatorname{Re}\Bigl(e^{i\theta_n}\sum_jA_j(x)\,e^{iS_{j,n}(x)/h_n+i\xi^{(j)}(x)\cdot y}\Bigr).$$
Since $\int_{\mathcal K'}|A_j(\tau_yx)-A_j(x)|^2\to0$ uniformly for $|y|\le\mathsf R+2$, and $S_{j,n}(\tau_yx)=S_{j,n}(x)+h_n\,\xi^{(j)}(x)\cdot y+o(h_n)$ uniformly, we get $\int_{\mathcal K'}\int_{|y|\le\mathsf R+2}|\psi_n(\tau_yx)-F_{n,x}(y)|^2dy\,d\sigma(x)\to0$. So by Chebyshev's inequality $\|\psi_n(\tau_\cdot x)-F_{n,x}\|_{L^2(|y|\le\mathsf R+2)}\le\epsilon_n\to0$ for $x\in\mathcal K'$ outside a set of measure at most $\epsilon_n$. In the variable $y$ the equation of $\psi_n$ is $\mathsf L_{n,x}\psi_n=0$, where the coefficients of $\mathsf L_{n,x}$ converge to those of $\partial_1^2+\partial_2^2+1$ with all derivatives, uniformly in $x$, because $g^{(n)}\to g_*$ and $h_n^2\lambda^{(n)}\to1$. Moreover $(\partial_1^2+\partial_2^2+1)F_{n,x}=0$. So $\mathsf L_{n,x}(\psi_n(\tau_\cdot x)-F_{n,x})=o(1)$ uniformly, and interior elliptic estimates in $W^{2,2}$ and then $W^{2,4}$ give the convergence in $C^1(|y|\le\mathsf R)$. $\square$

**Proposition 8.4.** There is an absolute constant $C_0$ such that in the setting (8.1), if $\varepsilon_0$ is small enough,
$$\limsup_{n\to\infty}h_n^2D(\psi_n)\le C_0\,\sigma(\mathbb S\setminus\mathcal K).$$

*Proof.* It is enough to prove this for a subsequence of any given subsequence, so we may use Lemma 8.3. $C$ denotes absolute constants in this proof; for small $\varepsilon_0$ all metrics in question are $C^2$-close to $g_0$, and areas of small discs etc. are the euclidean ones up to a factor $2$. Discs and distances are those of $g_*$; integrals of $\psi_n$ and its gradient are those of $g^{(n)}$. Let $\mathsf r\ge1$, $\epsilon\in(0,1)$, $h=h_n$, $n$ large.

*Every nodal domain has a substantial part in one disc.* Let $\{x_a\}$ be a maximal set of points with mutual distances $\ge\mathsf rh$. The discs $B(x_a,\mathsf rh)$ cover $\mathbb S$, the discs $B(x_a,\mathsf rh/2)$ are disjoint, there are at most $C/(\mathsf rh)^2$ points, and each point lies in at most $C$ discs $B(x_a,2\mathsf rh)$. Let $\chi_a$ be Lipschitz functions supported in the closures of these discs with $\sum\chi_a^2=1$ and $\sum|\nabla\chi_a|^2\le C/(\mathsf rh)^2$. Let $\Omega$ be a nodal domain of $\psi_n$ and $w=\psi_n1_\Omega$. Then $\int|\nabla w|^2=\lambda^{(n)}\int w^2$ and $\sum_a\int|\nabla(\chi_aw)|^2=\int|\nabla w|^2+\int w^2\sum|\nabla\chi_a|^2\le\frac C{h^2}\sum_a\int(\chi_aw)^2$. So for some $a=a(\Omega)$ the function $w'=\chi_aw\not\equiv0$ satisfies $\int|\nabla w'|^2\le Ch^{-2}\int w'^2$. By the inequality $\int w'^2\le\frac C4(\int|\nabla w'|)^2$ in the plane and the Cauchy–Schwarz inequality, $\int w'^2\le C|\{w'\ne0\}|\,h^{-2}\int w'^2$. Hence
$$|\Omega\cap B(x_a,2\mathsf rh)|\ge h^2/C\qquad\text{for }a=a(\Omega).\tag{8.2}$$
So at most $C\mathsf r^2$ nodal domains $\Omega$ have $a(\Omega)=a$.

*Good discs.* By (C5) the numbers $\sqrt{2d_j}$, $|\sqrt{2d_1}-\sqrt{2d_2}|$ and $|\det(\xi^{(1)},\xi^{(2)})|$ are bounded from above and below on $\mathcal K$. So Lemma 8.1 applies at all points of $\mathcal K$ with $\rho=3\mathsf r$, with one $\epsilon_1$ and one bound $\mathsf R$ for the radii $R_1$. Let $\mathcal K_n$ be the set of Lemma 8.3 for this $\mathsf R$ and $\min(\epsilon,\epsilon_1)$. For $x\in\mathcal K_n$ at most $3\mathsf r+3$ nodal domains meet $B(x,3\mathsf rh)$. If $B(x_a,\mathsf rh/2)$ contains a point $x\in\mathcal K_n$, then $B(x_a,2\mathsf rh)\subset B(x,3\mathsf rh)$, and at most $3\mathsf r+3$ nodal domains have $a(\Omega)=a$.

*Sum.* The number of $a$ for which $B(x_a,\mathsf rh/2)$ does not meet $\mathcal K_n$ is at most $C(\sigma(\mathbb S\setminus\mathcal K)+\epsilon)/(\mathsf rh)^2$. Therefore
$$D(\psi_n)\le\frac C{\mathsf r^2h^2}(3\mathsf r+3)+\frac{C(\sigma(\mathbb S\setminus\mathcal K)+\epsilon)}{\mathsf r^2h^2}\,C\mathsf r^2 .$$
Multiply by $h^2$, let $n\to\infty$, then $\mathsf r\to\infty$ and $\epsilon\to0$. $\square$

---

## 9. Proofs of the theorems

**9.1. Proof of Theorem 4.** We may assume $\kappa-2\eta>\delta_1$. Choose $\eta_2>0$ and $\beta\in(0,\frac14)$ with
$$(\kappa-2\eta-3\eta_2)(1-\beta^2)(1+\beta)^{-2}>\kappa-2\eta-\tfrac{\delta_1}2,\tag{9.1}$$
let $\varepsilon_0$ be as in Proposition 4.6 for this $\eta_2$ (and so small that Proposition 8.4 applies), and $\mathcal W=\bigcup_{\varepsilon<\varepsilon_0}\mathcal W_\varepsilon$. It is open in the $C^{37}$-topology and contains $g_\varepsilon=e^{2\varepsilon f}g_0$ for $0<\varepsilon<\varepsilon_0$.

*(a)* Let $g\in\mathcal W_\varepsilon$. There is $t_g>0$ with $e^{2tf}g\in\mathcal W_\varepsilon$ for $|t|\le t_g$; let $\mathcal T_0=[-t_g,t_g]$. Let $t$ be as in Corollary 6.2 and $g_*=e^{2tf}g$. We claim: *for large $n$ all eigenvalues $\lambda$ of $-\Delta_{g_*}$ with $\sqrt\lambda\in\mathcal N_{i,k}$ for some $(i,k)\in\mathcal G_{R_n}$ with $i\in\mathcal I'$ are $\delta_2'$-poor, $\delta_2'=C_0\sigma(\mathbb S\setminus\mathcal K)+\frac{\delta_1}2$.* Otherwise there are infinitely many $n$, pairs $(i,k_n)\in\mathcal G_{R_n}$ (with the same $i$, for a subsequence) and real normalized eigenfunctions $\psi_n$ with eigenvalues $\lambda^{(n)}$, $\sqrt{\lambda^{(n)}}\in\mathcal N_{i,k_n}$, and $D(\psi_n)>\delta_2'\lambda^{(n)}$. By Proposition 7.1(b), (8.1) holds with $g^{(n)}=g_*$ and $u_n=u^t_{i,k_n}$ (a subsequence, so that $r_n\to r$; here $h_n^2\lambda^{(n)}\to1$ by (Q2)). Proposition 8.4 gives $\limsup D(\psi_n)/\lambda^{(n)}\le C_0\sigma(\mathbb S\setminus\mathcal K)$, a contradiction.

By the claim and Proposition 7.1(a) the number of $\delta_2'$-poor eigenvalues $\lambda_j(g_*)\le R_n^2$ is at least $(\kappa-2\eta-3\eta_2-o(1))N_{R_n}$, and by Weyl's law $N_{R_n}=(1-\beta^2+o(1))\#\{j:\lambda_j\le R_n^2\}$. If $R_n^2\le X<R_{n+1}^2$, then $\#\{j:\lambda_j\le X\}\le((1+\beta)^2+o(1))\#\{j:\lambda_j\le R_n^2\}$. So with (9.1)
$$\liminf_{X\to\infty}\mathfrak p_{\delta_2'}(g_*;X)\ge\kappa-2\eta-\tfrac{\delta_1}2 .\tag{9.2}$$
This is more than (a).

*(b)* Let $\mathcal W^*$ be the set of all metrics $g_*\in\mathcal W$ that occur in the proof of (a), that is, $g_*=e^{2tf}g$ with $t$ as in Corollary 6.2. Since almost every small $t$ is allowed, $\mathcal W^*$ is dense in $\mathcal W$. For $n\ge1$ let $\mathcal V_n$ be the interior (in $\mathcal W$) of the set of all $g'\in\mathcal W$ with $\mathfrak p_{\delta_2}(g';R^2)\ge\kappa-2\eta-\delta_1$ for some $R\ge n$. We show $\mathcal W^*\subset\mathcal V_n$ for all $n$. Then $\bigcap_n\mathcal V_n$ is a dense $G_\delta$ subset of $\mathcal W$ by Baire's theorem ($\mathcal W$ is an open subset of the Fréchet space of smooth symmetric 2-tensors), and it has the property asserted in (b).

Suppose that $g_*\in\mathcal W^*$ and $g_*\notin\mathcal V_{n_1}$ for some $n_1$. Then for every $n$ with $R_n\ge n_1$ there are metrics $g'$ arbitrarily close to $g_*$ in $C^\infty$ with $\mathfrak p_{\delta_2}(g';R'^2)<\kappa-2\eta-\delta_1$ for all $R'\ge n_1$. For fixed $n$ let $g'\to g_*$. The eigenvalues in compact intervals converge, and so do the spectral projections for intervals whose end points are not eigenvalues of $-\Delta_{g_*}$ (we enlarge $\mathcal N_{i,k}$ and $R_n$ so little that no new eigenvalue of $-\Delta_{g_*}$ enters and none lies at an end point). So we can choose $g^{(n)}=g'$ so close to $g_*$ that $g^{(n)}\to g_*$ in $C^\infty$ as $n\to\infty$, that the numbers of eigenvalues below $R_n^2$ are the same for $g^{(n)}$ and $g_*$, that for each $(i,k)\in\mathcal G_{R_n}$ exactly two eigenvalues of $g^{(n)}$ have their square roots in $\mathcal N_{i,k}$, and that every real normalized eigenfunction of $g^{(n)}$ for these eigenvalues has distance at most $1/n$ in $L^2$ from a real function of norm one in the range of the spectral projection $\Pi$ of $g_*$ for $\mathcal N_{i,k}$. By (the proof of) Proposition 7.1(b) it is $\sqrt2\operatorname{Re}(e^{i\theta}u^t_{i,k})+o(1)$. As in the proof of (a), now with $g^{(n)}$ in (8.1), Proposition 8.4 shows that for large $n$ all these eigenvalues of $g^{(n)}$ with $i\in\mathcal I'$ are $\delta_2$-poor. So $\mathfrak p_{\delta_2}(g^{(n)};R_n^2)\ge\kappa-2\eta-\delta_1$ for large $n$ (by the count in (a)), a contradiction. $\square$

**9.2. Proof of Theorems 1 and 2.** Let $\delta\in(0,1)$. We use the functions of [P, Section 8.2]: let $\phi$ be the longitude of $\zeta\in\mathbb S$ with respect to the axis $e_2$, so that $\cos2\phi=\frac{\zeta_1^2-\zeta_3^2}{\zeta_1^2+\zeta_3^2}$, and
$$b_\infty=\cos2\phi,\qquad b_p(\zeta)=(\zeta_1^2-\zeta_3^2)\sum_{k<p}\zeta_2^{2k}=(1-\zeta_2^{2p})\cos2\phi .$$
The following is proved there.
(1) ([P, Lemma 2.1]) For every real even polynomial $b$ there is a real even polynomial $f$ with $\bar f=b$ on $\mathbb S$.
(2) ([P, Lemma 8.3]) For $E\in(-1,1)\setminus\{0\}$ (H1) holds for $b_p$.
(3) ([P, Section 8.3], from Lemmas 8.1(b) and 8.2 there) Let $\mathcal K_\rho=\{x:|x_2|\ge\rho,|x_1x_3|\ge\rho\}$, $\rho\in(0,\frac14)$, and $\gamma_0\in(0,\frac14)$. For large $p$ the condition in (H3) holds for $b_p$, $\mathcal K_\rho$ and all $E$ with $\gamma_0\le|E|\le1-\gamma_0$.

Fix $\rho$ with $C_0\,\sigma(\mathbb S\setminus\mathcal K_\rho)\le\delta/2$; this is possible since $\mathcal K_\rho$ increases to $\{x_1x_2x_3\ne0\}$ as $\rho\to0$. Fix $\gamma_0$ and then $p$ such that (3) holds and $\sigma\{\gamma_0<|b_p|<1-\gamma_0\}\ge4\pi(1-\frac\delta{16})$; this is possible because $b_p\to b_\infty$ off the poles. It remains to check (H2). The function $\mathsf T(E)$ for $b_p$ is real analytic on $(0,1)$ and on $(-1,0)$, because $b_p$ is a polynomial without critical points on the curves $\Gamma_E$. It tends to $+\infty$ as $E\to0$: near the pole $e_2$ we have $|\nabla b_p(\zeta)|\le C\operatorname{dist}(\zeta,e_2)$, $b_p$ is $p(\zeta_1^2-\zeta_3^2)$ up to terms of higher order, and $\Gamma_E$ runs from the distance $\approx\sqrt{|E|/p}$ from $e_2$ to a fixed distance; so $\mathsf T(E)\ge c\log\frac1{|E|}$. Hence $\mathsf T'$ is not identically zero on $(0,1)$ or on $(-1,0)$, and it has only finitely many zeros in $\{\gamma_0\le|E|\le1-\gamma_0\}$. We remove small open intervals around these zeros and get $\mathcal E$, a finite union of disjoint compact intervals, with $\eta=\frac1{4\pi}\sigma\{b_p\notin\mathcal E\}\le\frac\delta8$. So (H) holds with $\mathcal K=\mathcal K_\rho$, $\mathcal I'=\{1,\dots,L\}$, $\kappa=1-\eta$, and with a real even polynomial $f$ such that $\bar f=b_p$. Take $\delta_1=\frac\delta4$ in Theorem 4. Then $\delta_2\le\delta$ and $\kappa-2\eta-\delta_1\ge1-\frac{3\delta}8-\frac\delta4\ge1-\delta$. This proves Theorem 2.

For Theorem 1 apply Theorem 2(a) to $g=g_{\varepsilon'}$, $\varepsilon'\in(0,\varepsilon_0)$: since $e^{2tf}g_{\varepsilon'}=g_{\varepsilon'+t}$, the assertion holds for almost every $\varepsilon$ in a neighbourhood of $\varepsilon'$, and countably many of these neighbourhoods cover $(0,\varepsilon_0)$. $\square$

**9.3. Proof of Theorem 3.** Let $d=d_1+d_2+d_3$ and $\mathsf q(\zeta)=\sum d_j\zeta_j^2$. By [P, (8.2)] $\bar f=b_s:=\frac12(d-\mathsf q)+\frac{3s}8(1-\zeta_1^2)^2$. For $s=0$ the critical points on $\mathbb S$ are $\pm e_1$ (maximum), $\pm e_2$ (saddle), $\pm e_3$ (minimum), and they are nondegenerate; so for small $|s|$ the function $b_s$ has exactly six critical points, again $\pm e_1,\pm e_2,\pm e_3$, of the same types. By Morse theory, for regular values $E$ in the range of $b_s$ the set $\{b_s\ge E\}$ (above the saddle value) or $\{b_s\le E\}$ (below it) consists of two antipodal discs; so (H1) holds. $\mathsf T$ is real analytic on the two intervals of regular values and tends to $\infty$ at the saddle value. So (H2) holds except at finitely many $E$ in every compact subinterval. Let $C_0\sigma\{|x_2|<\rho\}\le\frac\delta4$. By [P, Lemma 8.5 and Lemma 8.1(b)] there are $s_0>0$ and a compact interval $\mathsf J$ of positive length in the range of $b_0$ such that for $|s|<s_0$, $E\in\mathsf J$ and $|x_2|\ge\rho$ the circle $C_x$ meets $\{b_s=E\}$ in exactly four points with $\partial_\tau b_s\ne0$. By [P, Lemma 8.6], if $0<|s|<s_0\le d_3-d_1$, there is a closed null set $Z_s$ such that $|\partial_\tau b_s|$ has two different values at these points if $x\notin Z_s$. Let $\mathcal K$ be a compact subset of $\{|x_2|\ge\rho\}\setminus Z_s$ with $C_0\sigma(\mathbb S\setminus\mathcal K)\le\frac\delta2$. Choose a compact interval $\mathcal E_1\subset\mathsf J$ of positive length without zeros of $\mathsf T'$ and without the saddle value; then $\kappa=\frac1{4\pi}\sigma\{b_s\in\mathcal E_1\}>0$. Add finitely many disjoint compact intervals $\mathcal E_2,\dots,\mathcal E_L$ such that (H1), (H2) hold in a neighbourhood of $\mathcal E=\bigcup\mathcal E_i$ and $\eta\le\kappa/8$. With $\mathcal I'=\{1\}$ and $\delta_1=\min(\frac\delta2,\frac\kappa4)$ Theorem 4(a) gives the assertion with $c=\kappa/2$, as in 9.2. $\square$

---

## 10. What this means for N092, and what stays open

**Reading (ii)** (individual eigenfunctions): for a metric of area $4\pi$, $N(\varphi_j)=(a+o(1))\lambda_j$ along a subsequence of density one; for general area replace $a$ by $a\,\mathrm{Area}(g)/4\pi$.

> **Corollary 6.** Let $0<\delta<\frac a2$ and let $\mathcal W$ be as in Theorem 2, so small that $\mathrm{Area}(g)\ge2\pi$ for $g\in\mathcal W$. Reading (ii) is false for $g_\varepsilon$ for almost every $\varepsilon\in(0,\varepsilon_0)$, for $e^{2tf}g$ for every $g\in\mathcal W$ and almost every small $t$, and for all $g$ in a dense $G_\delta$ subset of $\mathcal W$. In particular there is no neighbourhood $\mathcal U$ of $g_0$ in $\mathcal M$ such that reading (ii) holds for all $g$ in a residual subset of $\mathcal U$.

*Proof.* If $N(\varphi_j)/\lambda_j\to a\,\mathrm{Area}(g)/4\pi\ge a/2>\delta$ along a set of indices of density one, then the proportion of $\delta$-poor eigenvalues tends to $0$, because $N(\varphi_j)\le D(\varphi_j)\le\delta\lambda_j$ for $\delta$-poor $\lambda_j$. This contradicts Theorems 1 and 2. ($N\le D$ for eigenfunctions follows from Euler's formula, since by a theorem of S. Y. Cheng the nodal set is a finite graph all of whose vertices have degree at least two; see [P, Section 8.5].) For the last statement: $\mathcal U\cap\mathcal W$ is open and not empty, two residual subsets of a Baire space intersect. $\square$

> **Corollary 7 (almost every metric).** Let $\delta,f,\mathcal W$ be as in Theorem 2, let $F_0$ be a random element of $C^\infty(\mathbb S)$ and $X_0$ a real random variable whose conditional law given $F_0$ is absolutely continuous, and let $g=e^{2(F_0+X_0f)}g_0$. Then almost surely $g\notin\mathcal W$ or $\liminf_{X\to\infty}\mathfrak p_\delta(g;X)\ge1-\delta$. This applies to $F_0+X_0f=\sum_la_l\sum_m\xi_{lm}Y_{lm}$ with independent standard Gaussian $\xi_{lm}$, an orthonormal basis $(Y_{lm})_m$ of the spherical harmonics of degree $l$ and rapidly decreasing $a_l\ne0$; in this case $g\in\mathcal W$ with positive probability.

*Proof.* Given $F_0$, the set of all $x\in\mathbb R$ with $e^{2(F_0+xf)}g_0\in\mathcal W$ is open, and by Theorem 2(a) almost every point near each of its points has the property. So the property holds for almost every $x$ in this set, and Fubini's theorem gives the first statement. (The events are measurable, because eigenvalues are continuous functions of $g$ and $D$ is a Borel function on $C^1(\mathbb S)\setminus\{0\}$.) In the Gaussian case $f$ is a finite combination of the $Y_{lm}$; a nondegenerate Gaussian vector $\mathsf X$ can be written as $\mathsf X_0+X_0\mathsf v$ for every fixed vector $\mathsf v\ne0$, with a Gaussian variable $X_0$ that is independent of $\mathsf X_0$. The support of the law is $C^\infty(\mathbb S)$, and $\mathcal W$ is open and contains metrics that are conformal to $g_0$. $\square$

So the version of the question that the source asks first, *generic metrics close to the round one*, has a negative answer for individual eigenfunctions, in the same sense as for potentials. The version of 2020 ("at least some portion of them"): for the metrics in Theorem 1 the portion of eigenfunctions with about $a\lambda_j$ nodal components is at most $\delta$; whether it is positive is not decided.

**Numerical sanity test** (not used anywhere; `code_A/metric_nodal_count.py`, output in `code_A/output.txt`). For $f=\frac83(x_3^4-x_1^4)$, where $\bar f=b_2=(\zeta_1^2-\zeta_3^2)(1+\zeta_2^2)$, and $\varepsilon=0.04$ the eigenfunctions of $g_\varepsilon$ with $\sqrt\lambda$ near $n$ have on average $D(\varphi)/\lambda\approx0.080,\,0.038,\,0.023$ for $n=30,60,100$ (62, 51, 48 eigenfunctions; largest values $0.132,0.065,0.040$). So $D\approx2.3\sqrt\lambda$ in this range, as for potentials, although for $n=100$ neighbouring clusters overlap ($\varepsilon n\approx4$). For random spherical harmonics $D/n^2\approx0.060$.

**Remark 1 (equal amplitudes and Liouville metrics; not used).** *Let $S_1,S_2$ be smooth functions on an open set of a surface with $|\nabla S_1|=|\nabla S_2|=1$ and $dS_1\wedge dS_2\ne0$, and let $\rho>0$ satisfy $\operatorname{div}(\rho\nabla S_1)=\operatorname{div}(\rho\nabla S_2)=0$. Then the metric is locally a Liouville metric $(a(P)+b(Q))(dP^2+dQ^2)$.* Indeed $p=S_1+S_2$ and $q=S_1-S_2$ have orthogonal gradients, $|\nabla p|^2+|\nabla q|^2=4$ and $\operatorname{div}(\rho\nabla p)=\operatorname{div}(\rho\nabla q)=0$. In the coordinates $(p,q)$ the metric is $A^2dp^2+B^2dq^2$, and the last two equations say $\rho B/A=\beta(q)$, $\rho A/B=\alpha(p)$. So $B^2/A^2=\beta/\alpha$, and with $dP=\sqrt{\alpha}\,dp$, $dQ=\sqrt\beta\,dq$ the metric is $\frac{A^2}\alpha(dP^2+dQ^2)$; and $A^{-2}+B^{-2}=4$ gives $\frac{A^2}{\alpha}=\frac14\bigl(\frac1{\alpha(p)}+\frac1{\beta(q)}\bigr)$. So for a metric that is not a Liouville metric on any open set the two sheets of an invariant torus over a region covered twice have different densities on an open dense set. This suggests an extension of Theorem 3 to neighbourhoods of metrics of revolution and of ellipsoids; it is not claimed here.

**Remark 2 (potentials; not used).** The proof also works for $-\Delta_g+V$ with a fixed real $V\in C^\infty(\mathbb S)$ in place of $-\Delta_g$: in Section 5 the potential contributes the term $h^2e^{2sf}V$, which is absorbed in the terms of order $h^2$.

**Open.**
1. All metrics in an open set, or metrics outside $\mathcal W$. The method needs that for most levels $E$ of $\bar f$ almost all great circles meet $\{\bar f=E\}$ in four points. For generic $f$ there are levels for which many great circles do not meet the level set (there the eigenfunctions are very small and nothing is known about nodal domains), or meet it in eight or more points (sums of four or more waves can have closed nodal lines with positive density).
2. The exceptional null set of parameters in Theorem 1. If many quasi-eigenvalues coincide, eigenfunctions can mix several pairs of tori.
3. Lower bounds: $\limsup N(\varphi_j)=\infty$ (Question 8 of Sodin's lectures).

---
## 11. Literature and credit

**The question.** F. Nazarov, M. Sodin, ICM 2010, Vol. III, 1450–1484, §6.5; M. Sodin, *Lectures on random nodal portraits* (2016), §4.3 and Question 8; slides of 2020, Question 4 (as quoted on the sheet N092).

**Known before.**
- Potentials on the round sphere: the project's paper [P] (reading (ii) fails for an open cone of small potentials). Metrics were left open there (Remark 9.5 of [P]); the obstacle named there, resonances between quasimodes that belong to different tori, is what Sections 6 and 7 deal with.
- Quasimodes on invariant tori: Lazutkin; Y. Colin de Verdière, Invent. Math. 43 (1977), 15–52; G. Popov, Ann. Henri Poincaré 1 (2000), 223–248 and 249–279.
- Eigenfunctions and tori for almost every parameter: S. Gomes, A. Hassell, *Semiclassical scarring on tori in KAM Hamiltonian systems*, J. Eur. Math. Soc. 24 (2022), 1769–1790: for one-parameter families of KAM Hamiltonians on surfaces, almost every parameter and almost every KAM torus there is a semiclassical measure of eigenfunctions with *positive mass* on the torus. S. Gomes, *Generic KAM Hamiltonians are not quantum ergodic*, Anal. PDE 16 (2023), 119–171. The idea to separate quasi-eigenvalues by the variation of a parameter is theirs; it goes back to A. Hassell, Ann. of Math. 171 (2010), 605–618. Their assumption that $\nabla H^0$ and the gradient of the mean of $\partial_tH$ are linearly independent is the analogue of (C3). For metrics close to the round one the unperturbed system is degenerate, so their theorem does not apply directly.
- KAM theorem for one torus of a differentiable Hamiltonian: J. Moser; D. Salamon, Math. Phys. Electron. J. 10 (2004), Paper 3. Properly degenerate systems: V. I. Arnold (1963). Averaging: A. Weinstein, Duke Math. J. 44 (1977), 883–892; V. Guillemin, Adv. Math. 42 (1981), 248–282.
- Two waves with different amplitudes have no closed nodal lines: P. Kurlberg, I. Wigman, Adv. Math. 330 (2018), 516–552. Numerical observation that the number of nodal domains drops when an integrable system is perturbed: H. Aiba, T. Suzuki, Phys. Rev. E 72 (2005), 066214. Separable systems: G. Blum, S. Gnutzmann, U. Smilansky, Phys. Rev. Lett. 88 (2002), 114101.

- Number of nodal domains under perturbations of the metric at a fixed energy: S. Maji, M. Mukherjee, S. Saha, arXiv:2507.04928 (upper semicontinuity). This could be used in 9.1(b) in place of our argument.
- Local limits for integrable billiards: A. Enciso, A. García-Ruiz, D. Peralta-Salas, arXiv:2502.01291.

**New as far as we can tell.** (1) Theorems 1–5 and Corollaries 6, 7. (2) The counting argument of Section 7: if the tori fill the proportion $1-\eta$ of the phase space, then for almost every parameter all but a portion $O(\eta)$ of the eigenfunctions live each on *one* pair $\pm T$ of tori (full mass, not only positive mass). (3) The derivation of the measure of the tori and of their dependence on all parameters from the theorem on single tori (Section 3) is elementary; we did not find it in this form, but no novelty is claimed.

**Searches (22 December 2026).** arXiv (listings up to 21 December 2026): KAM with quasimodes / eigenfunctions / quantum ergodic; eigenfunctions with invariant tori; nodal with generic metric, integrable, nodal count with perturbation, nodal domains with eigenfunctions (135 records, newest 25 read as titles), random wave with nodal and sphere; nodal domains with metric and with sphere, semiclassical measures with invariant tori, (nearly) integrable with eigenfunctions, Berry's conjecture; papers of Gomes, Hassell, Popov, Bounemoura. Nothing on the number of nodal domains for generic metrics on the sphere. *Verdict:* NEW AS FAR AS WE CAN TELL.

## 12. Steps an auditor should attack hardest

1. Lemma 3.2 (iii), (iv): the bound $z\le C|\Delta|^3$, and the use of 3.0(d) to know in advance that $T'$ is close to $T$.
2. Proposition 4.6 (C3): the order in which $\gamma,\theta_3,\vartheta,\varepsilon_0$ are chosen, and Lemma 4.4 (the average over the slow angle, the factor $1/B_\varepsilon'$).
3. Section 4.2: the $\mathsf m$-fold covering, Lemma 4.5(c), and that the conjugacy descends.
4. Lemma 3.3 and (C2): full measure of the tori up to $\eta+\eta_2$, for every $g\in\mathcal W_\varepsilon$, not only for almost every parameter.
5. Fact F: a single operator $U_{i,h}$ for all tori and all $t$; vanishing of the term of order $h$.
6. Proposition 5.1: $\lambda_{01}=-2q$ and the uniform bounds; the pencil $\widehat P-\mu e^{2sf}$.
7. Proposition 6.1: formula (6.2), the number of cells (6.5), the number of partners in Step 4, exponents.
8. Proposition 7.1: exactly two eigenvalues near most quasi-eigenvalues.
9. 9.1(b): openness and Baire's theorem.

## 13. Proposed sheet text

```latex
\subsection*{Reading (ii) for metrics: a negative answer for generic metrics}
Let $g_0$ be the round metric. For a smooth metric $g$ on $\mathbb S^2$ let $\lambda_1(g)\le\lambda_2(g)\le\dots$ be the eigenvalues of $-\Delta_g$. We call
$\lambda_j(g)>0$ \emph{$\delta$-poor} if every real eigenfunction $\varphi\not\equiv0$ of this eigenvalue has at most $\delta\lambda_j(g)$ nodal domains, and
$\mathfrak p_\delta(g;X)$ is the proportion of the $\delta$-poor ones among the eigenvalues $\lambda_j(g)\le X$.
\begin{theorem*}
For every $\delta\in(0,1)$ there are an even polynomial $f$ on $\R^3$, a number $\varepsilon_0>0$ and an open set $\mathcal W$ of smooth metrics on $\mathbb S^2$ which contains
$g_\varepsilon=e^{2\varepsilon f}g_0$ for $0<\varepsilon<\varepsilon_0$ (so that $g_0$ lies in the closure of $\mathcal W$), such that
\begin{itemize}
\item[(a)] $\liminf_{X\to\infty}\mathfrak p_\delta(g_\varepsilon;X)\ge1-\delta$ for almost every $\varepsilon\in(0,\varepsilon_0)$; more generally, for every $g\in\mathcal W$ the same holds
for $e^{2tf}g$ and almost every small $t$;
\item[(b)] $\limsup_{X\to\infty}\mathfrak p_\delta(g;X)\ge1-\delta$ for all $g$ in a dense $G_\delta$ subset of $\mathcal W$.
\end{itemize}
\end{theorem*}
\noindent So, if $\delta<a/2$, then $N(\varphi_j)=(a+o(1))\lambda_j$ (for area $4\pi$) fails along every subsequence of density one for these metrics. In particular
there is no neighbourhood of $g_0$ in which it holds for generic metrics (for all metrics in a residual subset).

\emph{Proof in brief.} For $g=e^{2\varepsilon f}g_0$ the geodesic flow is, after averaging over the great circles, close to the integrable system with the Hamiltonian
$|\xi|(1-\varepsilon\bar f(\omega))$, where $\omega=x\times\xi/|\xi|$ and $\bar f(\omega)$ is the mean of $f$ over the great circle orthogonal to $\omega$. By KAM theory all but a
small part of the unit cotangent bundle is filled by invariant tori $T$, close to $\{\omega\in\Gamma_E\}$, where $\Gamma_E\cup(-\Gamma_E)=\{\bar f=E\}$. They carry quasimodes with
errors $O(\lambda^{-1})$ (Colin de Verdi\`ere, Popov). If the metric is multiplied by $e^{2tf}$, the quasi-eigenvalues move with the logarithmic speeds $-2\int f\,d\mu_T\approx-2E$, which are
different for different pairs $\pm T$. Hence for almost every $t$ most of them have distance at least $c\lambda^{-1/2}$ from all others (the idea of Hassell and of Gomes--Hassell). Near each of
these there are at least two eigenvalues, because a quasimode and its complex conjugate are almost orthogonal; and since the tori fill almost the whole phase space, Weyl's law leaves room for a
small portion of further eigenvalues only. So most eigenfunctions live on one pair $\pm T$ and are $\approx\sqrt2\operatorname{Re}(e^{i\theta}u)$ with a quasimode $u$. Near most points $x$ this is, on the
scale of the wavelength, a sum of two plane waves with amplitudes proportional to $|\partial_\tau\bar f|^{-1/2}$ at the two points where the great circle $C_x$ meets $\Gamma_E$. For $\bar f\approx\cos2(\text{longitude})$ the
amplitudes are different at almost every $x$, and the count of nodal domains is the one for potentials. (b) follows from (a) by Baire's theorem.

\emph{Credit.} KAM theorem in the form of Moser and Salamon; quasimodes on tori: Colin de Verdi\`ere, Popov; separation of quasi-eigenvalues by a parameter: Hassell, Gomes--Hassell, who proved that
for almost every parameter eigenfunctions have positive mass on KAM tori. New as far as we can tell: the theorem, and that most eigenfunctions have their full mass on one pair of tori.

\emph{What remains open.} All metrics of an open set; generic metrics outside $\mathcal W$; whether a positive proportion of the eigenfunctions has about $a\lambda_j$ nodal
components; lower bounds (Question~8 of \cite{Sod16}).
```

Bibliography entries to be added to the sheet: S. Gomes, A. Hassell, J. Eur. Math. Soc. 24 (2022), no. 5, 1769–1790, DOI 10.4171/JEMS/1146, arXiv:1811.11346; D. A. Salamon, Math. Phys. Electron. J. 10 (2004), Paper 3; Y. Colin de Verdière, Invent. Math. 43 (1977), no. 1, 15–52, DOI 10.1007/BF01390202; G. Popov, Ann. Henri Poincaré 1 (2000), no. 2, 249–279, DOI 10.1007/PL00001005; A. Hassell, Ann. of Math. 171 (2010), no. 1, 605–618, DOI 10.4007/annals.2010.171.605; M. Hitrik, J. Sjöstrand, Ann. Henri Poincaré 5 (2004), no. 1, 1–73, DOI 10.1007/s00023-004-0160-1.

---

## 14. Errata after the audit (22 December 2026)

The hostile audit (`audit_hostile_A.md`) found no gap, and no argument is changed. The following corrections of citations, credits and wording apply to the text above.

- **E1 (Fact F; `MAIN_READY.txt`).** The theorem of M. Hitrik and J. Sjöstrand, Ann. Henri Poincaré 5 (2004), 1–73, that is quoted for the existence of the operator $U$ is their **Theorem 2.4** (Section 2 of arXiv:math/0302297), not Theorem 1.4; the auxiliary statements are their Propositions **2.1–2.3**, not 1.1–1.3.
- **E2 (Section 7, credit).** The counting argument that leads from isolated quasi-eigenvalues to single eigenfunctions is due to J. Asch and A. Knauf, *Quantum transport on KAM tori*, Comm. Math. Phys. 205 (1999), no. 1, 113–128 (DOI 10.1007/s002200050670, arXiv:math-ph/9812006), Section 2 and Theorem 4.1. They used it for periodic Schrödinger operators at high energies: on average over the quasimomentum a proportion $1-O(E^{-1/2})$ of the eigenfunctions is close to single KAM quasimodes. That a torus and its time reversal make the spectrum of a nearly integrable geodesic flow in dimension two asymptotically multiple is due to A. I. Shnirelman, Uspekhi Mat. Nauk 30 (1975), no. 4(184), 265–266 (details in his addendum to Lazutkin's book).
- **E3 (Section 11, "Known before", additions).** The two papers in E2; V. F. Lazutkin, *KAM Theory and Semiclassical Approximations to Eigenfunctions*, Springer, 1993, DOI 10.1007/978-3-642-76247-5 (quasimodes attached to a set of KAM tori); L. E. Thomas, S. R. Wassell, *Semiclassical approximation for Schrödinger operators on a two-sphere at high energy*, J. Math. Phys. 36 (1995), no. 10, 5480–5505, DOI 10.1063/1.531273.
- **E4 (Section 11, "New as far as we can tell").** Items (1) and (2) are replaced by: (1) Theorems 1–4 and Corollaries 6, 7. (2) Theorem 5 for metrics on $\mathbb S^2$: for almost every parameter all but a portion $O(\eta)$ of the eigenfunctions live each on *one* pair $\pm T$ of tori (full mass). The counting argument is that of Asch and Knauf, who proved an analogous statement, on average over the quasimomentum, for periodic Schrödinger operators at high energies.
- **E5 (status line).** "an explicit one-parameter family" should read "a one-parameter family": $f$ depends on a number $p=p(\delta)$ that is not computed.
- **E6 (Section 13).** The proposed text is replaced by the text on the sheet N092, which has the credits of E2–E4.
