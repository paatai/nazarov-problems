Curated by Paata Ivanisvili

# N174 (fixed target S2): a supermartingale proof of the upper bound for the conditional gauge ("reverse Jensen inequality")

Constructor A, seventeenth pass, Monday 21 December 2026, started 15:43 PT, completed 16:12 PT.
**Status: PROVED and VERIFIED** (hostile audit A and blind reconstruction A passed; fixes F1–F5 of the audit are applied in this version, F6 is the text of the sheet).
Source: M. Frazier, F. Nazarov, I. Verbitsky, *Global estimates for kernels of Neumann series and Green's functions*, J. London Math. Soc.
(2) 90 (2014), 903–918, arXiv:1403.3945v1 (**FNV** below; TeX source read completely).

**What is done.** FNV prove $E_{x,y}[e^{\int_0^\zeta q(X_t)dt}]\le e^{C\,E_{x,y}[\int_0^\zeta q(X_t)dt]}$ (their (1.10)) by estimating the iterated kernels. They
note that Jensen's inequality for the conditioned process gives the opposite bound with constant 1, and write about (1.10): "It would be interesting to
see if it has a probabilistic proof." We prove (1.10), with $C=C(\kappa,\|T\|)$ and in the generality of FNV Theorem 1.2 for $\alpha\le2$, by an argument
about the conditioned process and its additive functional $A_t=\int_0^tq(X_s)ds$: if $E_{x,y}[A_\zeta]<\infty$, we write down a function $\Phi\ge1$ such that
$$M_t=e^{A_t}\,\Phi(X_t)\ (t<\zeta),\quad M_\zeta=e^{A_\zeta},\qquad\text{is a supermartingale under }P_{x,y},\qquad M_0=\Phi(x)\le e^{C\,E_{x,y}[A_\zeta]} .$$
This is Khas'minskii's lemma "with a scale" (Theorem A). The scale is the logarithm of the ratio of the distances to $x$ and to $y$; $\Phi$ is, essentially, a local gauge (one scale)
times the exponential of the mean that is still to be collected at later scales. No bound for an iterated kernel is proved or used, and there is no combinatorics of chains; the series $\sum_k\gamma^kU^kf$ enters only as a whole, as the discounted gauge $\psi$, and only its average is estimated, by the $L^2$ hypothesis. The
method gives a more general inequality (Theorem B: no symmetry, only an upper bound for the potential kernel). Proposition D shows that symmetry and $\|T\|<1$ alone are
not enough, so some geometric hypothesis such as "quasi-metric" is necessary.

---

## CLAIMS (exact statements)

**Standing setting (S).** $E$ is a Lusin space (homeomorphic to a Borel subset of a compact metric space); "measurable" means universally measurable.
$Z=(Z_t,\mathcal F_t,\theta_t,P_w)_{w\in E}$ is a right process on $E$ (right-continuous paths, strong Markov property, $P_w(Z_0=w)=1$ for all $w$, and a semigroup that maps
universally measurable functions to universally measurable functions) with lifetime $\zeta\in(0,\infty]$ and the usual completed right-continuous filtration. $A$ is either

(a) $A_t=\int_0^{t\wedge\zeta}q(Z_s)ds$ with $q:E\to[0,\infty]$ measurable (then only the simple Markov property is used), or

(b) a continuous additive functional: $A_0=0$, $t\mapsto A_t$ adapted, nondecreasing, continuous and finite on $[0,\zeta)$, $A_t=A_\zeta:=\lim_{s\uparrow\zeta}A_s\le\infty$ for
$t\ge\zeta$, and $A_{t+s}=A_t+A_s\circ\theta_t$ for all $s,t\ge0$.

Potential operator: $Ug(w):=E_w\int_0^\zeta g(Z_t)\,dA_t$ for measurable $g\ge0$; $U(w,B):=U1_B(w)$. So $U1(w)=E_w[A_\zeta]$ is the mean of the functional.

> **Theorem A (Khas'minskii's lemma with a scale).** In setting (S) let $x\in E$ and let $E_0\subset E$ be measurable with $U(w,E\setminus E_0)=0$ for all $w\in E_0\cup\{x\}$.
> Suppose there are measurable functions $\xi:E_0\to\mathbb R$ (the scale) and $\psi:E_0\to[1,\infty]$ (the local gauge), a measure $\pi$ on $E_0$ and constants
> $\delta,\lambda\ge0$ such that for all $w\in E_0$ and all measurable $B\subset E_0$
> * (H0) $U(x,B)\le\pi(B)$;
> * (H1) $U(w,B\cap\{\xi>\xi(w)+\delta\})\le\pi(B)$ (after an advance by $\delta$ the starting point is forgotten, up to a constant contained in $\pi$);
> * (H2) $\psi(w)\ge1+e^{\lambda\delta}\,E_w\int_0^\zeta e^{-\lambda(\xi(Z_t)-\xi(w))}\,\psi(Z_t)\,dA_t$ (local gauge: progress in scale is discounted).
>
> Then
> $$E_x\big[e^{A_\zeta}\big]\le\exp\Big(\int_{E_0}\psi\,d\pi\Big),\qquad E_w\big[e^{A_\zeta}\big]\le\psi(w)\exp\Big(\int_{\{\xi>\xi(w)\}}\psi\,d\pi\Big)\quad(w\in E_0).$$
> More precisely, let $\Psi(w):=\psi(w)\inf_{s\ge\xi(w)}\exp\big(\lambda(s-\xi(w))+\int_{\{\xi>s\}}\psi\,d\pi\big)$ on $E_0$, $\Psi:=\infty$ on $E\setminus E_0$, and $\Phi:=1+U\Psi$. Then $\Phi\le\Psi$ on $E$,
> $\Phi(x)\le\exp(\int_{E_0}\psi\,d\pi)$, and $M_t:=e^{A_t}\Phi(Z_t)$ for $t<\zeta$, $M_t:=e^{A_\zeta}$ for $t\ge\zeta$, is a supermartingale under $P_w$ for every $w\in E$ with $\Phi(w)<\infty$.

> **Theorem B (reverse Jensen inequality, general form).** In setting (S) let $\mu$ be a $\sigma$-finite measure on $E$, $K\ge2$, and let $d:E\times E\to[0,\infty)$ be Borel with
> $d(u,w)\le K\max\{d(u,v),d(v,w)\}$ for all $u,v,w\in E$ (symmetry of $d$ is not needed). Suppose
> $$U(w,B)\le\int_B\frac{\mu(dz)}{d(w,z)}\qquad\text{for all }w\in E,\ B\subset E\text{ measurable }(1/0:=\infty),$$
> and that for some $\gamma>1$ the operator $S_\gamma=\sum_{k\ge0}\gamma^kU^k$ is bounded on $L^2(\mu)$, with norm $\Sigma_\gamma$ (this holds with $\Sigma_\gamma\le(1-\gamma\rho)^{-1}$ if
> $\|U\|_{L^2(\mu)\to L^2(\mu)}\le\rho<1$ and $1<\gamma<1/\rho$). Then for **every** $x\in E$
> $$E_x\big[e^{A_\zeta}\big]\le\exp\Big(C\int_E\frac{\mu(dz)}{d(x,z)}\Big),\qquad C=K^2\big(1-\gamma^{-1/\log_2K}\big)^{-2\log_2K}\,\Sigma_\gamma .$$
> In particular, if equality holds in the kernel bound for the starting point, $U(x,dz)=\mu(dz)/d(x,z)$, then $E_x[e^{A_\zeta}]\le\exp(C\,E_x[A_\zeta])$.

> **Theorem C (conditioned Markov processes; contains FNV (1.10)).** Let $X$ be a Borel right process on a Lusin space $E$ (right-continuous, strong Markov, no branch points, Borel measurable resolvent) with a symmetric Green function: a $\sigma$-finite
> measure $\mathfrak m$ and a Borel function $G:E\times E\to(0,\infty]$, $G(u,w)=G(w,u)$, with $E_w\int_0^\zeta g(X_t)dt=\int G(w,z)g(z)\,\mathfrak m(dz)$ ($w\in E$, $g\ge0$) and $G(\cdot,y)$ excessive for each $y$.
> Assume that $G$ is quasi-metrically modifiable with constant $\kappa\ge1$: there is a function $m:E\to(0,\infty)$ (its measurability is not needed) such that $\varrho(u,w):=m(u)m(w)/G(u,w)$ satisfies
> $\varrho(u,w)\le\kappa(\varrho(u,v)+\varrho(v,w))$ for all $u,v,w\in E$ ($\kappa\ge1$ is no restriction, since $\kappa$ may be increased). Let $q:E\to[0,\infty)$ be Borel, $A_t=\int_0^{t\wedge\zeta}q(X_s)ds$, $\omega=q\,\mathfrak m$, $Tg=\int G(\cdot,z)g(z)\,\omega(dz)$ and $\|T\|:=\|T\|_{L^2(\omega)\to L^2(\omega)}<1$.
> For $x,y\in E$ with $G(x,y)<\infty$ let $P_{x,y}$ be the law of the Doob transform of $X$ with $h=G(\cdot,y)$, started at $x$. If $\{y\}$ is polar, as for Brownian motion and for stable processes in $\mathbb R^n$, $n\ge2$, this is $X$ conditioned to hit $y$, and $\zeta$ is the hitting time of $y$; if $\{y\}$ is not polar, as in Proposition D, $\zeta$ is the time of the last visit to $y$. Then
> $$E_{x,y}\big[e^{A_\zeta}\big]\le\exp\big(C\,E_{x,y}[A_\zeta]\big),\qquad C=C(\kappa,\|T\|)<\infty ,$$
> and if $E_{x,y}[A_\zeta]<\infty$, the function $\Phi\ge1$ given by Theorem A with the $\xi,\psi,\pi$ of Section 4 satisfies $\Phi(x)\le\exp(C\,E_{x,y}[A_\zeta])$, and $e^{A_t}\Phi(X_t)$ ($t<\zeta$), continued by $e^{A_\zeta}$ ($t\ge\zeta$), is a supermartingale under $P_{x,y}$.
> The same holds, with the same $C$, for the Doob transform $P^h_x$ with any excessive $h:E\to(0,\infty]$ that is a pointwise limit of functions $c_jG(\cdot,y_j)$, $c_j>0$, $y_j\in E$, and any $x$ with $h(x)<\infty$
> (for instance Brownian motion in a domain conditioned to exit at a given minimal Martin boundary point).

For $E=\Omega\subseteq\mathbb R^n$, $n\ge2$, and $X$ = Brownian motion with generator $\Delta$ killed on leaving $\Omega$ this is exactly (1.10) of FNV under the hypotheses of FNV Theorem 1.2; for the
isotropic $\alpha$-stable process, $0<\alpha<2$, killed on leaving $\Omega$, it is the corresponding statement for the conditional gauge of that process. (Jensen's inequality gives $E_{x,y}[e^{A_\zeta}]\ge\exp(E_{x,y}[A_\zeta])$.)

> **Proposition D (the geometric hypothesis cannot be dropped).** For every $\rho\in(0,1)$ and every $R<\infty$ there are a finite state space, a symmetric Markov chain on it (with killing), a function $q\ge0$ and two states $x,y$ such that, with
> $A_t=\int_0^{t\wedge\zeta}q(X_s)ds$,
> $$\|T\|=\rho,\qquad E_{x,y}[A_\zeta]\le4\rho,\qquad E_{x,y}\big[e^{A_\zeta}\big]\ge R .$$
> So for no $\rho\in(0,1)$ is there a constant $C(\rho)$ such that $E_{x,y}[e^{A_\zeta}]\le\exp(C(\rho)E_{x,y}[A_\zeta])$ for all symmetric Markov processes with $\|T\|=\rho$.

> **Corollary E.** (E1, *exit from an arbitrary open set*) In Theorem C drop the assumption $\|T\|<1$. Let $V\subset E$ be open, $\tau_V=\inf\{t>0:X_t\notin V\}\wedge\zeta$, and suppose that
> $T_Vg(w)=E_w\int_0^{\tau_V}g(X_t)q(X_t)dt$ has norm $<1$ on $L^2(V,\omega)$. Then for $x\in V$ with $G(x,y)<\infty$
> $$E_{x,y}\Big[e^{\int_0^{\tau_V}q(X_t)dt}\Big]\le\exp\Big(C(\kappa,\|T_V\|)\,E_{x,y}\Big[\int_0^\zeta q1_V(X_t)dt\Big]\Big).$$
>
> (E2, *non-symmetric processes*) Theorem C remains true if $G$ is not symmetric but $a^{-1}G^0\le G\le aG^0$ for a symmetric kernel $G^0:E\times E\to(0,\infty]$ that is quasi-metrically modifiable with constant $\kappa$, and if $T$ is bounded on $L^2(\omega)$ with spectral
> radius $<1$; then $C=C(\kappa,a,\gamma,\|\sum_k\gamma^kT^k\|)$ for any $\gamma>1$ for which the last norm is finite.
>
> (E3, *exponential tail*) In Theorem C assume only $0<\|T\|<\infty$. For every $\vartheta\in(0,1)$ there is $C=C(\kappa,\vartheta)$ with
> $P_{x,y}(A_\zeta\ge t)\le\exp\big(-\frac{\vartheta}{\|T\|}(t-C\,E_{x,y}[A_\zeta])\big)$ for all $t\ge0$.
>
> (E4, *smallness per scale instead of an $L^2$ hypothesis*) In Theorem A assume (H0), (H1) and $\eta:=\sup_{w\in E_0}E_w\int_0^\zeta e^{-\lambda(\xi(Z_t)-\xi(w))}dA_t<e^{-\lambda\delta}$ instead of (H2). Then
> $E_x[e^{A_\zeta}]\le\exp\big(\pi(E_0)/(1-e^{\lambda\delta}\eta)\big)$.
>
> (E5, *conditional form along the path*) In Theorem C let $R_t=\int_t^\zeta q(X_s)ds$. For every $t\ge0$, $P_{x,y}$-a.s. on $\{t<\zeta\}$: $E_{x,y}[e^{R_t}|\mathcal F_t]\le\exp\big(C\,E_{x,y}[R_t|\mathcal F_t]\big)$, where $E_{x,y}[R_t|\mathcal F_t]=G_2(X_t,y)/G(X_t,y)$, $G_2(w,y)=\int G(w,z)G(z,y)\omega(dz)$.

**Not claimed.** (i) Nothing about optimal constants. (ii) (1.10) as an inequality is FNV's theorem; new, as far as we can tell, are the proof, Theorem A for a scale that is not monotone along the path and with a variable local gauge, the one-sided and non-symmetric form B (with E1, E2; FNV's argument can be adapted to give it too) and Proposition D. For a monotone scale and a constant local gauge, results of the type of Theorem A are due to Bogdan–Hansen–Jakubowski (Potential Anal. 39 (2013), 13–28, Theorem 3.2) and Bogdan–Jakubowski–Sydor (J. Evol. Equ. 12 (2012), 973–984); level sets of $h$ along the $h$-process were used by Cranston–McConnell (1983). (iii) For
$2<\alpha<n$ there is no Markov process; the kernel form of the argument (Remark 6.2) still gives FNV's bound there, but this is not a probabilistic statement. (iv) Two inputs are not about paths; they are the hypotheses themselves:
the quasi-metric property (used through the triangle inequality for an equivalent metric) and the $L^2(\omega)$ bound (used once, through the Cauchy–Schwarz inequality).

**Claim ledger.** Theorems A, B, C, Proposition D, Corollary E1–E5: [proved]. Remark 5.2 (the scale is a Brownian motion with unit drift): [proved], not used. Remark 6.2 (kernel form): [proved]. Finite random tests (`code_A/check_supersolution.py`): [numerical], evidence only.

---

## 1. The idea in the case of Brownian motion

Let $X$ go from $x$ to $y$ under $P_{x,y}$. Khas'minskii's lemma needs $\sup_wE_{w,y}[A_\zeta]<1$, which fails here for a simple reason: the path crosses infinitely many scales between $x$ and $y$ and can collect some mass in
each of them. Let $\xi(w)=\log\frac{G(w,y)}{G(x,w)}$, which runs from $-\infty$ (at $x$) to $+\infty$ (at $y$). Two facts hold for quasi-metric Green functions.

* (H1) Forgetting: seen from any point $w$, the expected mass collected in any set beyond the level $\xi(w)+\delta$ is at most a constant times the expected mass collected there by the path from $x$.
* (H2) Local gauge: if progress in scale is discounted by the factor $e^{-\frac12(\xi(X_t)-\xi(w))}$, the discounted gauge $\psi(w)$ is finite a.e. and has a bounded average with respect to the occupation measure; this is where $\|T\|<1$ enters.

One would then try the function $\psi(w)\exp(\int_{\{\xi>\xi(w)\}}\psi\,d\pi)$ = (gauge at the present scale) × exp(mean still to be collected). The function $\Psi$ of Theorem A is this guess, corrected by an infimum which allows to skip scales that carry too much mass.
It turns out that $1+U\Psi\le\Psi$ always, and the computation is five lines (Section 3).

## 2. Three lemmas

**Markov property along $A$.** In setting (S), for a measurable $Y\ge0$ on path space and a progressively measurable $H\ge0$,
$$E_w\int_0^\zeta H_t\,(Y\circ\theta_t)\,dA_t=E_w\int_0^\zeta H_t\,E_{Z_t}[Y]\,dA_t .\tag{2.1}$$
In case (a) this is Fubini's theorem and the Markov property at the fixed time $t$ (on $\{t<\zeta\}$, $dA_t=q(Z_t)dt$ and $H_tq(Z_t)$ is $\mathcal F_t$-measurable). In case (b) let $\tau_u=\inf\{t:A_t>u\}$; these are stopping times, $\tau_u<\zeta$ iff $u<A_\zeta$, and
$\int_0^\zeta g(t)dA_t=\int_0^{A_\zeta}g(\tau_u)du$ since $A$ is continuous. So the left side is $\int_0^\infty E_w[H_{\tau_u}1_{\{\tau_u<\zeta\}}\,Y\circ\theta_{\tau_u}]du$; apply the strong Markov property at $\tau_u$ and go back. $\square$

**Lemma 1 (supersolutions and supermartingales).** Let $\Psi:E\to[0,\infty]$ be measurable with $\Phi:=1+U\Psi\le\Psi$ on $E$. Then $E_w[e^{A_\zeta}]\le\Phi(w)$ for all $w\in E$, and if $\Phi(w)<\infty$, then
$M_t:=e^{A_t}\Phi(Z_t)1_{\{t<\zeta\}}+e^{A_\zeta}1_{\{t\ge\zeta\}}$ is a supermartingale under $P_w$.

*Proof.* Let $\Phi(w)<\infty$ (otherwise the first claim is trivial at $w$). Put $\Gamma_t=\int_t^\zeta\Psi(Z_s)dA_s$ for $t<\zeta$ and $\Gamma_t=0$ for $t\ge\zeta$. Then $E_w\Gamma_0=U\Psi(w)<\infty$, so $\Gamma_0<\infty$ a.s., and $A_\zeta\le\Gamma_0<\infty$ a.s. because $\Psi\ge\Phi\ge1$. The functions $t\mapsto e^{A_t}$ and
$t\mapsto1+\Gamma_t$ are continuous and of bounded variation, hence for every $\tau\in[0,\infty]$
$$e^{A_\tau}(1+\Gamma_\tau)=1+\Gamma_0+\int_0^{\tau}e^{A_s}(1+\Gamma_s)\,dA_s-\int_0^{\tau}e^{A_s}\Psi(Z_s)\,dA_s .\tag{2.2}$$
Let $\tau$ be a stopping time with $A_\tau\le n$. By (2.1) with $H_s=1_{\{s\le\tau\}}e^{A_s}$, $Y=\Gamma_0$ (note $\Gamma_0\circ\theta_s=\Gamma_s$ for $s<\zeta$),
$$E_w\int_0^\tau e^{A_s}(1+\Gamma_s)dA_s=E_w\int_0^\tau e^{A_s}\Phi(Z_s)dA_s\le E_w\int_0^\tau e^{A_s}\Psi(Z_s)dA_s\le e^nE_w\Gamma_0<\infty .$$
So the expectation of (2.2) gives $E_w[e^{A_\tau}(1+\Gamma_\tau)]\le1+U\Psi(w)=\Phi(w)$. Use $\tau=t\wedge\inf\{s:A_s\ge n\}$, let $n\to\infty$ (the second time is $\infty$ for large $n$, a.s.) and apply Fatou's lemma: for all $t\in[0,\infty]$
$$E_w\big[e^{A_t}(1+\Gamma_t)\big]\le\Phi(w).\tag{2.3}$$
$t=\infty$ is the first claim. For $t<\infty$ the Markov property at time $t$ shows that the left side of (2.3) is $E_w[M_t]$. So $E_w[M_t]\le\Phi(w)$ for all $w\in E$ (trivially if $\Phi(w)=\infty$). Since $M_{s+t}=e^{A_s}(M_t\circ\theta_s)$ on $\{s<\zeta\}$ and $M_{s+t}=M_s$ on $\{s\ge\zeta\}$, the
Markov property at $s$ gives $E_w[M_{s+t}|\mathcal F_s]\le M_s$. $\square$

**Lemma 2.** Let $\nu$ be a finite measure on $\mathbb R$ and $s\in[-\infty,\infty)$. Then $\int_{(s,\infty)}e^{\nu((t,\infty))}\,\nu(dt)\le e^{\nu((s,\infty))}-1$.

*Proof.* For $n\ge0$, $\int_{(s,\infty)}\nu((t,\infty))^n\nu(dt)=\nu^{\otimes(n+1)}\{(t_0,\dots,t_n):t_0>s,\ t_i>t_0\ (1\le i\le n)\}\le\frac{\nu((s,\infty))^{n+1}}{n+1}$, since the $n+1$ sets "$t_j>s$ and $t_j<t_i$ for all $i\ne j$" ($0\le j\le n$) are disjoint, have equal measure and lie in $(s,\infty)^{n+1}$. Divide by $n!$ and sum. $\square$

**Lemma 3 (metrization; Frink's lemma in the form of Heinonen's Proposition 14.5, quoted as FNV Lemma 2.4).** Let $K\ge2$ and $d:E\times E\to[0,\infty)$ with $d(u,w)\le K\max\{d(u,v),d(v,w)\}$. Put $\beta=2\log_2K\ge2$. There is $D:E\times E\to[0,\infty)$ with
$$D(u,w)\le D(u,v)+D(v,w),\qquad D^\beta\le d\le K^2D^\beta .$$
If $E$ is Lusin and $d$ is Borel, then $D(x,\cdot)$ is universally measurable for every $x$ (and Borel if $d$ is upper semicontinuous).

*Proof.* Let $\epsilon=1/\beta$ and $D(u,w)=\inf\sum_{i=0}^{n-1}d(w_i,w_{i+1})^\epsilon$ over all finite chains $u=w_0,\dots,w_n=w$, $n\ge1$. The triangle inequality and $D\le d^\epsilon$ are clear. Claim: $d(w_0,w_n)\le K^2R^{\beta}$ for every chain, where $R=\sum_{i<n}d(w_i,w_{i+1})^\epsilon$; this gives $d\le K^2D^\beta$.
Induction on $n$; $n=1$ is trivial. Let $n\ge2$ and let $p\in\{0,\dots,n-1\}$ be the largest index with $\sum_{i<p}d(w_i,w_{i+1})^\epsilon\le R/2$. Then $\sum_{p<i<n}d(w_i,w_{i+1})^\epsilon\le R/2$: by the maximality of $p$ if $p<n-1$, and because the sum is empty if $p=n-1$.
Since $2^\beta=K^2$, the induction hypothesis gives $d(w_0,w_p)\le K^2(R/2)^\beta=R^\beta$ if $p\ge1$, and $d(w_{p+1},w_n)\le R^\beta$ if $p+1<n$; also $d(w_p,w_{p+1})\le R^\beta$. At most two applications of the quasi-triangle inequality (with the intermediate points $w_p$, $w_{p+1}$, as far as they differ in index from $0$, $n$) give $d(w_0,w_n)\le K^2R^\beta$.
Measurability: $\{w:D(x,w)<t\}$ is the union over $n$ of the projections to the last coordinate of the Borel sets $\{(w_1,\dots,w_n):d(x,w_1)^\epsilon+\dots+d(w_{n-1},w_n)^\epsilon<t\}\subset E^n$, hence analytic, hence universally measurable; if $d$ is upper semicontinuous, these sets and their projections are open. $\square$

## 3. Proof of Theorem A

Write $\Pi(s)=\int_{\{\xi>s\}}\psi\,d\pi$ for $s\in[-\infty,\infty)$, so $\Psi(w)=\psi(w)\,e^{-\lambda\xi(w)}\inf_{s\ge\xi(w)}e^{\lambda s+\Pi(s)}$ on $E_0$. $\Psi$ is measurable because $r\mapsto\inf_{s\ge r}(\lambda s+\Pi(s))$ is monotone; this infimum is $\ge\lambda r$, so $\Psi\ge\psi\ge1$ and no product $0\cdot\infty$ occurs. We show
$$1+U\Psi(w)\le\Psi(w)\qquad(w\in E_0).\tag{3.1}$$
Fix $s\ge\xi(w)$ with $\Pi(s)<\infty$ and let $\psi(w)<\infty$ (if $\psi(w)=\infty$, or if there is no such $s$, then $\Psi(w)=\infty$ and there is nothing to prove). Since $U(w,E\setminus E_0)=0$, $U\Psi(w)=I_1+I_2$, the integrals of $\Psi(z)\,U(w,dz)$ over $\{z\in E_0:\xi(z)\le s+\delta\}$ and over $\{z\in E_0:\xi(z)>s+\delta\}$.

*Small steps.* If $\xi(z)\le s+\delta$, use $s+\delta$ in the infimum that defines $\Psi(z)$: $\Psi(z)\le\psi(z)e^{\lambda(s+\delta-\xi(z))+\Pi(s+\delta)}$. By (H2)
$$I_1\le e^{\lambda(s-\xi(w))+\Pi(s+\delta)}\cdot e^{\lambda\delta}\int_{E_0}e^{-\lambda(\xi(z)-\xi(w))}\psi(z)\,U(w,dz)\le e^{\lambda(s-\xi(w))+\Pi(s+\delta)}\,(\psi(w)-1).$$
*Big steps.* If $\xi(z)>s+\delta$, use $\xi(z)$ in the infimum: $\Psi(z)\le\psi(z)e^{\Pi(\xi(z))}$. Since $\{\xi>s+\delta\}\subset\{\xi>\xi(w)+\delta\}$, (H1) and Lemma 2 (for the image $\nu$ of the finite measure $1_{\{\xi>s\}}\psi\,\pi$ under $\xi$, for which $\nu((t,\infty))=\Pi(t)$, $t\ge s$) give
$$I_2\le\int_{\{\xi>s+\delta\}}e^{\Pi(\xi(z))}\psi(z)\,\pi(dz)=\int_{(s+\delta,\infty)}e^{\nu((t,\infty))}\nu(dt)\le e^{\Pi(s+\delta)}-1 .$$
Since $e^{\lambda(s-\xi(w))}\ge1$ and $\Pi(s+\delta)\le\Pi(s)$, addition gives
$$1+I_1+I_2\le e^{\Pi(s+\delta)}+e^{\lambda(s-\xi(w))+\Pi(s+\delta)}(\psi(w)-1)\le e^{\lambda(s-\xi(w))+\Pi(s+\delta)}\psi(w)\le\psi(w)e^{\lambda(s-\xi(w))+\Pi(s)} .$$
Take the infimum over $s$: (3.1). On $E\setminus E_0$ the inequality $\Phi\le\Psi=\infty$ is trivial. So Lemma 1 applies: $M$ is a supermartingale under $P_w$ if $\Phi(w)<\infty$, and $E_w[e^{A_\zeta}]\le\Phi(w)$ for all $w\in E$. For $w\in E_0$ use $\Phi(w)\le\Psi(w)\le\psi(w)e^{\Pi(\xi(w))}$. For the point $x$ use $U(x,E\setminus E_0)=0$, (H0), $\Psi\le\psi e^{\Pi(\xi)}$ on $E_0$ and Lemma 2 with $s=-\infty$:
if $\Pi(-\infty)=\int_{E_0}\psi\,d\pi<\infty$ (otherwise there is nothing to prove), then
$$\Phi(x)=1+\int_{E_0}\Psi(z)\,U(x,dz)\le1+\int_{E_0}e^{\Pi(\xi(z))}\psi(z)\,\pi(dz)\le e^{\Pi(-\infty)}=\exp\Big(\int_{E_0}\psi\,d\pi\Big).\qquad\square$$

*Remark 3.1.* With $\xi\equiv0$, $\lambda=\delta=0$ and the constant $\psi=(1-\sup U1)^{-1}$, condition (H1) is void and the second bound of Theorem A is Khas'minskii's lemma. The point $x$ is treated separately because in the application $\xi(x)=-\infty$.

*Remark 3.2 (interpretation, not used).* $\exp(\int\psi\,d\pi)=E\prod_i(1+\psi(z_i))$ for a Poisson process $\{z_i\}$ with intensity $\pi$. Expand $e^{A_\zeta}=\sum_k\int_{t_1<\dots<t_k}dA_{t_1}\cdots dA_{t_k}$ and call $t_1,\dots,t_k$ marks. Theorem A says that the marked path is dominated by a Poisson cluster process: a step to a mark whose scale is larger by more than $\delta$ starts a new cluster at a place
that, up to the constant in $\pi$, does not depend on the past; the marks reached by small steps belong to the same cluster and contribute the factor $\psi$; the clusters are ordered by scale, which produces the exponential instead of a geometric series.

*Proof of E4.* The constant function $\psi:=(1-e^{\lambda\delta}\eta)^{-1}$ satisfies $1+e^{\lambda\delta}\eta\,\psi=\psi$, hence (H2). $\square$

## 4. Proof of Theorem B

Let $x\in E$. We may assume $\int\mu(dz)/d(x,z)<\infty$. Let $\beta=2\log_2K$ and $D$ be as in Lemma 3, $E_0:=\{z:d(x,z)>0\}=\{z:D(x,z)>0\}$. Then $\mu(E\setminus E_0)=0$, hence $U(w,E\setminus E_0)=0$ for **all** $w\in E$, by the kernel bound. On $E_0$ define
$$f(z)=D(x,z)^{-\beta/2},\quad\phi=\sum_{k\ge0}\gamma^kU^kf,\quad\psi=\phi/f,\quad\xi(z)=\beta\log D(x,z),\quad\lambda=\tfrac12,\quad\delta=2\log\gamma,\quad\pi=c\,f^2\mu,\quad c:=\big(1-\gamma^{-2/\beta}\big)^{-\beta}\ge1$$
($f:=0$ on $E\setminus E_0$; this set is null for $\mu$ and for all $U(w,\cdot)$ and plays no role). Here $0<f<\infty$ on $E_0$, $f=e^{-\xi/2}$ and $\psi\ge1$.

(H2) holds with equality: $\phi=f+\gamma U\phi$ by monotone convergence, so $\psi(w)=1+\gamma\int\frac{f(z)}{f(w)}\psi(z)\,U(w,dz)=1+e^{\lambda\delta}\int e^{-\frac12(\xi(z)-\xi(w))}\psi(z)\,U(w,dz)$.

(H1): let $w,z\in E_0$, $\xi(z)>\xi(w)+\delta$, i.e. $D(x,z)>\gamma^{2/\beta}D(x,w)$. By the triangle inequality $D(w,z)\ge D(x,z)-D(x,w)\ge(1-\gamma^{-2/\beta})D(x,z)$, so
$$\frac1{d(w,z)}\le D(w,z)^{-\beta}\le(1-\gamma^{-2/\beta})^{-\beta}D(x,z)^{-\beta}=c\,f(z)^2 .$$
With the kernel bound this is (H1). (H0): $1/d(x,z)\le D(x,z)^{-\beta}=f(z)^2\le c\,f(z)^2$.

Theorem A gives $E_x[e^{A_\zeta}]\le\exp(\int\psi\,d\pi)$. By the Cauchy–Schwarz inequality in $L^2(\mu)$ and $D^{-\beta}\le K^2/d$ (so $f\in L^2(\mu)$)
$$\int\psi\,d\pi=c\int f\phi\,d\mu=c\,\langle f,S_\gamma f\rangle_{L^2(\mu)}\le c\,\Sigma_\gamma\int f^2d\mu=c\,\Sigma_\gamma\int\frac{\mu(dz)}{D(x,z)^\beta}\le cK^2\Sigma_\gamma\int\frac{\mu(dz)}{d(x,z)} .\tag{4.1}$$
Since $2/\beta=1/\log_2K$, $cK^2\Sigma_\gamma$ is the constant $C$ of the theorem. If $U(x,dz)=\mu(dz)/d(x,z)$, the last integral is $U1(x)=E_x[A_\zeta]$. If $\|U\|\le\rho<1$ on $L^2(\mu)$ and $1<\gamma<1/\rho$, then $\Sigma_\gamma\le\sum_k(\gamma\rho)^k=(1-\gamma\rho)^{-1}$. $\square$

*Remark 4.1 (what $\psi$ is).* By (2.1) and induction $U^kf(w)=E_w\int_0^\zeta\frac{A_t^{k-1}}{(k-1)!}f(Z_t)dA_t$ for $k\ge1$, hence
$$\psi(w)=1+\gamma\,E_w\int_0^\zeta e^{\gamma A_t}\Big(\frac{D(x,w)}{D(x,Z_t)}\Big)^{\beta/2}dA_t ,$$
the gauge of $\gamma A$ with a discount for the progress away from the starting point $x$. The $L^2$ hypothesis is used only in (4.1), which says that the average of the discounted gauge over the measure $f^2\mu$ (comparable with the occupation measure $U(x,\cdot)$ when the kernel bound is an equality) is at most $\Sigma_\gamma$.
Without any $L^2$ hypothesis the proof gives $E_x[e^{A_\zeta}]\le\exp\big(c\int\psi(z)\,D(x,z)^{-\beta}\mu(dz)\big)$; if the kernel bound is an equality at $x$, the exponent is at most $cK^2\,E_x\int_0^\zeta\psi(Z_t)\,dA_t$, the mean of the local gauge collected along the path.

*Remark 4.2 (ultrametric case).* If $d(u,w)\le\max\{d(u,v),d(v,w)\}$, one can take $\xi=\log d(x,\cdot)$, $f=d(x,\cdot)^{-1/2}$, $\delta=0$, $\gamma=1$, $\pi=\mu/d(x,\cdot)$: if $d(x,z)>d(x,w)$ then $d(w,z)\ge d(x,z)$, which is (H1). So $E_x[e^{A_\zeta}]\le\exp\big((1-\|U\|)^{-1}\int\mu(dz)/d(x,z)\big)$ if $\|U\|_{L^2(\mu)}<1$. (This is the situation of the dyadic model in FNV Remark 2.8.)

## 5. Proof of Theorem C

**Step 1 (the conditioned process).** Let $h=G(\cdot,y)$, or let $h>0$ be as in the last sentence of the theorem, and $E_h=\{0<h<\infty\}\ni x$, a Borel set, hence a Lusin space. $P^h$ is the law of the right-continuous Markov process on $E_h$ with transition function $h(w)^{-1}P_t(w,dz)h(z)$ (Doob's $h$-transform; for a Borel right process and a Borel excessive function $h$ this is a Borel right process on $E_h$, see Getoor–Glover, Trans. Amer. Math. Soc. 285 (1984), 107–132, Section 5):
$E^h_w[F;t<\zeta]=h(w)^{-1}E_w[F\,h(X_t);t<\zeta]$ for $\mathcal F_t$-measurable $F\ge0$; $P_{x,y}=P^h_x$ for $h=G(\cdot,y)$. For $w\in E_h$ and each $t$, $E_w[h(X_t);t<\zeta]\le h(w)<\infty$, so $P_w(h(X_t)=\infty,t<\zeta)=0$ and $\int G(w,z)1_{\{h=\infty\}}(z)\mathfrak m(dz)=0$; since $G>0$, $\mathfrak m\{h=\infty\}=0$ and $\omega(E\setminus E_h)=0$. By Fubini's theorem the potential
operator of $A$ under $P^h$ is
$$U^hg(w)=E^h_w\int_0^\zeta g(X_t)q(X_t)dt=\frac1{h(w)}\int_{E_h}G(w,z)h(z)g(z)\,\omega(dz)=\int_{E_h}\frac{g(z)\,\mu(dz)}{d_h(w,z)},\qquad d_h(w,z):=\frac{h(w)h(z)}{G(w,z)},\quad\mu:=h^2\omega .$$
$d_h:E_h\times E_h\to[0,\infty)$ is Borel (as $G>0$), and $\mu$ is $\sigma$-finite on $E_h$ ($\mathfrak m$ is $\sigma$-finite, $q$ and $h$ are finite there). So the kernel bound of Theorem B holds, with equality for all starting points in $E_h$.

**Step 2 ($d_h$ is a quasi-metric; Ptolemy).** Claim: $d_h(u,w)\le4\kappa^2\max\{d_h(u,v),d_h(v,w)\}$ on $E_h$. First, for any four points $u,v,w,y$,
$$\varrho(u,w)\varrho(v,y)\le4\kappa^2\max\{\varrho(u,v)\varrho(w,y),\ \varrho(v,w)\varrho(y,u)\}\tag{5.1}$$
(FNV Lemma 2.2). Indeed $\varrho(p,r)\le2\kappa\max\{\varrho(p,s),\varrho(s,r)\}$ for all $p,r,s$, and $\varrho$ is symmetric. Consider the quadrilateral with vertices $u,v,w,y$ in this cyclic order and the smallest of its four sides. If it is $\varrho(u,v)$, then $\varrho(u,w)\le2\kappa\varrho(v,w)$ (via $v$) and $\varrho(v,y)\le2\kappa\varrho(u,y)$ (via $u$).
If it is $\varrho(v,w)$: $\varrho(u,w)\le2\kappa\varrho(u,v)$ (via $v$), $\varrho(v,y)\le2\kappa\varrho(w,y)$ (via $w$). If it is $\varrho(w,y)$: $\varrho(u,w)\le2\kappa\varrho(u,y)$ (via $y$), $\varrho(v,y)\le2\kappa\varrho(v,w)$ (via $w$). If it is $\varrho(y,u)$: $\varrho(u,w)\le2\kappa\varrho(w,y)$ (via $y$), $\varrho(v,y)\le2\kappa\varrho(u,v)$ (via $u$). In each case the product is bounded as in (5.1).
For $h=G(\cdot,y)=m\,m(y)/\varrho(\cdot,y)$ one has $E_h=\{\varrho(\cdot,y)>0\}$ and $d_h(u,w)=m(y)^2\frac{\varrho(u,w)}{\varrho(u,y)\varrho(w,y)}$ on $E_h$; divide (5.1) by $\varrho(u,y)\varrho(w,y)\varrho(v,y)>0$. Multiplying $h$ by a constant multiplies $d_h$ by a constant and does not change the claim. If $h=\lim_jh_j$ pointwise,
$h_j=c_jG(\cdot,y_j)$, then for $u,v,w\in E_h$ the values of $h_j$ at these three points are finite for large $j$, $d_{h_j}\to d_h$ at the pairs formed by them, and the claim passes to the limit.

**Step 3 (the norm).** $J:g\mapsto hg$ is an isometry of $L^2(E_h,\mu)$ onto $L^2(E,\omega)$ and $U^h=J^{-1}TJ$. So $\|U^h\|_{L^2(\mu)\to L^2(\mu)}=\|T\|<1$.

**Step 4.** Apply Theorem B to the process $X$ under $P^h$ on $E_h$ with $d=d_h$, $K=4\kappa^2\ge4$ and $\gamma=\|T\|^{-1/2}$ (if $\|T\|=0$ take $\gamma=2$): $E^h_x[e^{A_\zeta}]\le\exp(C\,E^h_x[A_\zeta])$ with $C=C(\kappa,\|T\|)$; for $\|T\|>0$ one may take $C=16\kappa^4\big(1-\|T\|^{1/(2\ell)}\big)^{-2\ell}\big(1-\|T\|^{1/2}\big)^{-1}$, $\ell=\log_2(4\kappa^2)$ (increasing in $\|T\|$, so an upper bound for $\|T\|$ is enough). Only case (a) of (S) is used, so only the simple Markov property of the conditioned process.
If $E^h_x[A_\zeta]<\infty$, the function $\Phi$ of Theorem A in the proof of Theorem B satisfies $\Phi(x)\le\exp(\int\psi\,d\pi)\le\exp(C\,E^h_x[A_\zeta])<\infty$, which gives the supermartingale under $P^h_x$. $\square$

**Translation to FNV (Kac's formula).** In setting (S), $E_w[e^{A_\zeta}]=\sum_{k\ge0}U^k1(w)$: by (2.1) and induction $E_w[A_\zeta^k/k!]=U^k1(w)$, because $A_\zeta^k/k!=\int_0^\zeta\frac{(A_\zeta-A_t)^{k-1}}{(k-1)!}dA_t$ and $A_\zeta-A_t=A_\zeta\circ\theta_t$ (if $A_t$ becomes infinite read $\int_t^\zeta dA$ for $A_\zeta-A_t$; if $A_\zeta=\infty$ both sides are infinite). For $h=G(\cdot,y)$ and FNV's iterated kernels $G_k$,
$(U^h)^k1(x)=G_{k+1}(x,y)/G(x,y)$. So $E_{x,y}[e^{A_\zeta}]=\mathcal G(x,y)/G(x,y)$ (this is (1.9)), $E_{x,y}[A_\zeta]=G_2(x,y)/G(x,y)$, and Theorem C is $\mathcal G\le G\,e^{CG_2/G}$, i.e. FNV (1.8), for every $\Omega$ and $\alpha\in(0,2]$ covered by FNV Theorem 1.2. This paragraph is not used in the proofs of Theorems A–C.

*Remark 5.1 (the supermartingale in $\mathbb R^n$).* For $\Omega=\mathbb R^n$, $n\ge3$, $d_h=D^{n-2}$ up to a constant factor, with the metric $D(u,w)=\frac{|u-w|}{|u-y||w-y|}$ (the Euclidean metric after inversion at $y$); Lemma 3 is not needed. The scale is $\xi(w)=(n-2)\log\frac{|w-x|}{|w-y|}$ up to an additive constant, and
$$\Psi(w)=\psi(w)\inf_{s\ge\xi(w)}\exp\Big(\tfrac12(s-\xi(w))+c\int_{\{\xi>s\}}\psi(z)\,\frac{G(x,z)G(z,y)}{G(x,y)}\,q(z)dz\Big),\quad\psi(w)=1+\gamma E_{w,y}\int_0^\zeta e^{\gamma A_t-\frac12(\xi(X_t)-\xi(w))}dA_t .$$
Since $\Phi=1+U\Psi$, the process $\Phi(X_t)+\int_0^t\Psi(X_s)dA_s$ is a martingale, and the drift of $M_t=e^{A_t}\Phi(X_t)$ is $e^{A_t}(\Phi-\Psi)(X_t)\,q(X_t)\,dt\le0$; this is the content of Lemma 1.

*Remark 5.2 (why the exponent $1/2$; not used).* Let $X$ be Brownian motion with generator $\Delta$, $g_1=G(x,\cdot)$, $g_2=G(\cdot,y)$, $\xi=\log(g_2/g_1)$. Under $P_{\cdot,y}$ the generator is $\Delta+2\nabla\log g_2\cdot\nabla$, and $\Delta\log g_i=-|\nabla\log g_i|^2$ off the poles, so $\xi(X_t)$ has drift
$|\nabla\log g_1|^2-|\nabla\log g_2|^2+2\nabla\log g_2\cdot(\nabla\log g_2-\nabla\log g_1)=|\nabla\xi|^2$ and quadratic variation $2|\nabla\xi|^2dt$. So in the clock $\int|\nabla\xi(X_t)|^2dt$ the scale is $\sqrt2\,B_s+s$, for every domain. Hence $E[e^{-\lambda(\xi_s-\xi_0)}]=e^{-\lambda(1-\lambda)s}$, and $\lambda=\frac12$ is the strongest discount. In terms of the unconditioned process the discount means
conditioning by the geometric mean $\sqrt{G(x,\cdot)G(\cdot,y)}$, FNV's function (2.4), which is excessive by the Cauchy–Schwarz inequality.

## 6. Proof of Corollary E1, E2, E3, E5; kernel form

**E1.** Let $h=G(\cdot,y)$. The process $X$ under $P^h$ killed at $\tau_V$ is a right-continuous Markov process on $V\cap E_h$ with lifetime $\tau_V$ ($\tau_V>0$ for starting points in $V$, by right continuity); its potential operator for $A$ is $U_Vg(w)=E^h_w\int_0^{\tau_V}gq(X_t)dt\le U^h(1_Vg)(w)$, so the kernel bound of Theorem B holds on $V\cap E_h$ with $d=d_h$ and the measure $1_V\mu$. As $\{t<\tau_V\}\in\mathcal F_t$,
$U_Vg=h^{-1}T_V(hg)$, so $\|U_V\|_{L^2(V,\mu)}=\|T_V\|_{L^2(V,\omega)}<1$. Theorem B (with $K=4\kappa^2$ and $1<\gamma<1/\|T_V\|$) gives the bound with exponent $C\int_V\frac{\mu(dz)}{d_h(x,z)}=C\,E^h_x\int_0^\zeta q1_V(X_t)dt$. (The Green function of $V$ need not be quasi-metrically modifiable, and $T$ may have norm $\ge1$; the one-sided form of Theorem B is what is needed here.) $\square$

**E2.** Let $h=G(\cdot,y)$, $h^0=G^0(\cdot,y)$, $d(w,z)=h(w)h(z)/G(w,z)$, $d^0(w,z)=h^0(w)h^0(z)/G^0(w,z)$, $\mu=h^2\omega$. Then $a^{-3}d^0\le d\le a^3d^0$, and Step 2 for $G^0$ gives $d(u,w)\le4\kappa^2a^6\max\{d(u,v),d(v,w)\}$. Steps 1, 3 and 4 did not use the symmetry of $G$: $U^h(w,dz)=\mu(dz)/d(w,z)$, $S_\gamma(U^h)=J^{-1}S_\gamma(T)J$, and Theorem B applies with $K=4\kappa^2a^6$ (for limits $h=\lim_jh_j$ the inequality for $d$ passes to the limit as in Step 2).
If the spectral radius $r(T)$ is $<1$, then $\sum_k\gamma^k\|T^k\|<\infty$ for $1<\gamma<1/r(T)$. $\square$

**E3.** Apply Theorem C to $\vartheta q/\|T\|$, whose operator has norm $\vartheta$: $E_{x,y}[e^{\vartheta A_\zeta/\|T\|}]\le\exp(C(\kappa,\vartheta)\,\vartheta\,E_{x,y}[A_\zeta]/\|T\|)$; then use Markov's inequality. $\square$

**E5.** Markov property of $P^h$ at time $t$, and Theorem C for the starting point $X_t\in E_h$. $\square$

*Remark 6.1 (other additive functionals).* In Theorem C one may replace $\int q(X_t)dt$ by a continuous additive functional $A$ of $X$ with $E_w\int_0^\zeta g(X_t)dA_t=\int G(w,z)g(z)\omega(dz)$ for all $w$ ($\omega$ $\sigma$-finite, the Revuz measure), provided that $A$ is a continuous additive functional under $P^h$ with potential operator $h(w)^{-1}\int G(w,z)h(z)g(z)\omega(dz)$, $w\in E_h$, and $\omega\{h=\infty\}=0$; for processes in
duality see Chen 2002, (3.2). The proof is the same (case (b) of (S)).

*Remark 6.2 (kernel form).* Let $U(w,dz)$ be a nonnegative kernel on $E$. In the proof of Theorem A the process enters only through Lemma 1. Iterating $1+U\Psi\le\Psi$ gives $\Psi\ge\sum_{k\le n}U^k1$ for all $n$, and $1+U\Psi(x)\ge\sum_{k\le n}U^k1(x)$, so Theorems A and B hold with $E_w[e^{A_\zeta}]$ replaced by $\sum_kU^k1(w)$. With $U(w,dz)=\frac{K(w,z)K(z,y)}{K(w,y)}\omega(dz)$ on $\{K(\cdot,y)<\infty\}$
this is a short proof of the upper bound in FNV Theorem 1.1 and Corollary 3.3 for Borel kernels on Lusin spaces, also for the Riesz kernels with $2<\alpha<n$ (if $\omega\{K(\cdot,y)=\infty\}>0$, then $K_2(x,y)=\infty$ and there is nothing to prove).

## 7. Proof of Proposition D

Let $L\ge1$ be an integer and $b>0$. States: $x,v_0,\dots,v_L,y$. Symmetric jump rates (conductances): $c(x,v_0)=1$, $c(v_i,v_{i+1})=2^{i+1}$ ($0\le i<L$), $c(v_L,y)=2^L$, $c(x,y)=L$; killing at $y$ with rate $\Lambda:=2^{L+1}L$ and nowhere else. The chain $X$ is symmetric with respect to the counting measure $\mathfrak m$. Let $q(v_i)=b2^i$, $q(x)=q(y)=0$, $\omega=q\,\mathfrak m$.

*Conditioning is trivial.* From every state the chain hits $y$ a.s. (it is finite, connected, and killed only at $y$), so $G(w,y)=G(y,y)=1/\Lambda$ for all $w$ (the total time spent at $y$ is exponential with parameter $\Lambda$). So $h=G(\cdot,y)$ is constant and $P_{x,y}=P_x$. Let $G^0$ be the Green function of the chain killed when it hits $y$. By the strong Markov property and symmetry $G(w,z)=G^0(w,z)+G(y,z)=G^0(w,z)+\Lambda^{-1}$ for $w,z\in\{x,v_0,\dots,v_L\}$.

*Computation of $G^0$.* Without the vertex $x$ the network is a path $v_0,\dots,v_L,y$ with resistances $2^{-i-1}$ (between $v_i$ and $v_{i+1}$) and $2^{-L}$; the resistance from $v_i$ to $y$ is $\sum_{i\le j<L}2^{-j-1}+2^{-L}=2^{-i}$, and its Green function is $G^{00}(v_i,v_j)=2^{-\max(i,j)}$ (the voltage at $v_i$ for a unit current from $v_j$ to $y$). Elimination of $x$ shows that the branch $v_0$–$x$–$y$ acts on $\{v_i\}$ as a killing at $v_0$ with rate
$r:=\frac{L}{L+1}<1$ (conductances $1$ and $L$ in series), so by the resolvent formula for a killing at one point $G^0=G^{00}-\frac{r}{1+rG^{00}(v_0,v_0)}G^{00}(\cdot,v_0)G^{00}(v_0,\cdot)$ on $\{v_i\}^2$, with $G^{00}(v_0,v_0)=1$. Hence
$$G^0(v_i,v_j)\le2^{-\max(i,j)},\qquad G^0(v_0,v_j)=\frac{2^{-j}}{1+r}\in\big[\tfrac122^{-j},2^{-j}\big],\qquad G^0(x,v_j)=\tfrac1{L+1}G^0(v_0,v_j),$$
the last one because the first jump from $x$ goes to $v_0$ with probability $1/(L+1)$ and otherwise to $y$.

*Three estimates.* (1) $T$ on $L^2(\omega)$ is unitarily equivalent to the matrix $\big(\sqrt{\omega_i\omega_j}\,G(v_i,v_j)\big)$ on $\ell^2$, $\omega_i=b2^i$. The part with $G^0$ is entrywise $\le b\,2^{(i+j)/2-\max(i,j)}=b2^{-|i-j|/2}$, so its norm is at most the largest row sum, $\le b(1+2\sum_{k\ge1}2^{-k/2})=b(3+2\sqrt2)<5.9b$; the part with $\Lambda^{-1}$ has rank one and norm $\Lambda^{-1}\sum_i\omega_i\le b2^{L+1}/\Lambda=b/L\le b$. So $\|T\|\le7b$.
The diagonal entry $i=j=0$ gives $\|T\|\ge bG^0(v_0,v_0)\ge b/2$. Since $\|T\|$ is proportional to $b$, we can choose $b=b_L$ with $\|T\|=\rho$, and then $\rho/7\le b\le2\rho$.
(2) $E_x[A_\zeta]=\sum_j(G^0(x,v_j)+\Lambda^{-1})b2^j\le\frac{1}{L+1}\sum_{j=0}^Lb+\frac bL\le2b\le4\rho$. (3) Let $T_y$ be the hitting time of $y$. By the strong Markov property at the first jump and Jensen's inequality,
$$E_x[e^{A_\zeta}]\ge\tfrac1{L+1}E_{v_0}[e^{A_{T_y}}]\ge\tfrac1{L+1}\exp\Big(\sum_{j=0}^LG^0(v_0,v_j)b2^j\Big)\ge\frac{e^{b(L+1)/2}}{L+1}\ge\frac{e^{\rho(L+1)/14}}{L+1}\ \longrightarrow\ \infty\quad(L\to\infty).\qquad\square$$

(What fails: the mass on the scales $v_0,v_1,\dots$ is met from $x$ only with probability $1/(L+1)$, but from $v_0$ with probability one, so forgetting, (H1), fails for the natural scale $\xi(v_i)=i$ with any constant independent of $L$. The mean is small because the event is rare, not because the mass is small. By Theorem C the smallest $\kappa$ for which these Green functions are quasi-metrically modifiable tends to infinity with $L$. The example also works if the chain is stopped when it first hits $y$: then $b/2\le\|T\|<5.9b$, the mean is at most $b$, and (3) is unchanged.)

## 8. In which sense this answers the question

*What is asked.* FNV derive the lower bound from formula (1.9) by Jensen's inequality, that is, by an argument about the random variable $\int_0^\zeta q(X_t)dt$ under $P_{x,y}$, and ask for a proof of this nature for (1.10). The other remarks on probability in the source are: the results "can be reformulated as explicit bilateral bounds for the conditional gauge associated with Brownian motion or $\alpha$-stable Lévy processes" (abstract), and the
analytic approach "covers even some cases with $\alpha>2$ [...] for which there seems to be no probabilistic interpretation" (after (1.9)). There is no further definition of "probabilistic", and we found none in the later papers.

*What we give.* The proof consists of the $h$-transform (Step 1), a scale function along the conditioned path, the comparison (H1) of occupation measures from different starting points, first-step analysis for a discounted gauge (H2), and an explicit supermartingale under $P_{x,y}$ with initial value $\le\exp(C\,E_{x,y}[A_\zeta])$ and final value $e^{A_\zeta}$. Apart from the scale, all functions in the proof are expectations for the conditioned process (Remarks 4.1, 5.1); the discount $e^{-\frac12(\xi(X_t)-\xi(w))}$ is a change of measure, namely the Doob transform by the geometric mean of the two Green functions (Remark 5.2).
The quasi-metric hypothesis is used only for (H1), i.e. for the triangle inequality; the hypothesis $\|T\|<1$ (the spectral gap) only to bound the mean of the discounted gauge, in (4.1).

*Which assumptions are needed.* Not needed: symmetry, a lower bound for the kernel (except at the starting point, to identify the exponent with the mean), the strong Markov property (for $A=\int q$), any Kato-type or local smallness, bounded means. Needed: a geometric hypothesis (Proposition D), and, for symmetric $T$, $\|T\|\le1$ (if $\|T\|>1$ the conditional gauge is $\equiv\infty$, FNV Lemma 2.1).

*Relation to FNV's proof.* FNV fix a chain $z_1,\dots,z_{j-1}$ of integration points, consider the future minima of $F=D(x,\cdot)/D(y,\cdot)$ along it, split the chain at the places where this minimum jumps by a factor $\tau^2$ (their Lemma 2.7), and sum over chains, subsets and $j$. The function $f=(d(x,\cdot)d(\cdot,y))^{-1/2}$, the scale $F$ and the splitting into small and big steps are theirs. New here: the
bookkeeping over chains and the summation are replaced by one function of the present position, i.e. by a supermartingale; the reduction by $h=G(\cdot,y)$ makes the inverse Ptolemy inequality (their Lemma 2.5) unnecessary; symmetry and the lower kernel bound are not needed.

*What stays open.* Nothing of the question itself, if a supermartingale proof is accepted as probabilistic. A pathwise construction (for example nearly independent pieces between the last exits from the sets $\{\xi\le k\}$) is not given here.

## 9. Literature and credits

Opened and read for this report (sources or full texts, kept outside the repository):
* FNV, arXiv:1403.3945v1 (TeX, complete): Theorems 1.1, 1.2, 3.1, Lemmas 2.1–2.7, Corollaries 2.6, 3.3, the remarks around (1.9)–(1.10), and the end of Section 3 (for a kernel whose reciprocal satisfies Ptolemy's inequality, $K(\cdot,w)$ is a modifier; FNV credit W. Hansen and I. Netuka, Math. Z. 270 (2012), 783–807, Proposition 8.1, which was not opened).
* A. Grigor'yan, I. Verbitsky, *Pointwise estimates of solutions to semilinear elliptic equations and inequalities*, J. Anal. Math. 137 (2019), 559–601, arXiv:1511.03188 (TeX): in the introduction only the Jensen direction is attributed to the Feynman–Kac formula; for the matching upper estimate they refer to FNV and to earlier work of Frazier and Verbitsky.
* M. Frazier, I. Verbitsky, *Positive solutions to Schrödinger's equation and the exponential integrability of the balayage*, Ann. Inst. Fourier 67 (2017), 1393–1425, arXiv:1509.09005 (TeX, searched for probabilistic remarks: none), and *Positive solutions and harmonic measure for Schrödinger operators in uniform domains*, arXiv:2011.04083 (TeX, introduction): recalls the probabilistic definition of the conditional gauge, states the two-sided exponential bound for it, and notes that the conditional gauge theorem fails for general $\omega$. No probabilistic proof is given or announced. I. Verbitsky, *Global pointwise estimates of positive solutions to sublinear equations*, arXiv:2203.02531 (text searched): sublinear case; for the linear case it refers to FNV.
* Z.-Q. Chen, *Gaugeability and conditional gaugeability*, Trans. Amer. Math. Soc. 354 (2002), 4639–4679, Section 3.1 ($h$-transforms, (3.1)–(3.3), Lemma 3.5); Z.-Q. Chen, R. Song, *General gauge and conditional gauge theorems*, Ann. Probab. 30 (2002), 1313–1339; Z. Zhao, *Green function for Schrödinger operator and conditioned Feynman–Kac gauge*, J. Math. Anal. Appl. 116 (1986), 309–334: boundedness of the conditional gauge for Kato-type potentials, with constants
  that depend on $q$; no bound by the exponential of the mean.
* W. Stummer, K.-T. Sturm, *On exponentials of additive functionals of Markov processes*, Stochastic Process. Appl. 85 (2000), 45–60: necessary and sufficient conditions for finite exponential moments, generalizing Khas'minskii (1959); uniform in the starting point, no scale. P. J. Fitzsimmons, J. Pitman, *Kac's moment formula and the Feynman–Kac formula for additive functionals of a Markov process*, Stochastic Process. Appl. 79 (1999), 117–134.
* The project's earlier attempt `targets/conditional-gauge-proof/` (note, constructors A and B). It contains the setting, Kac's formula, the first-step identity and the half-space example with unbounded means, and stopped at a missing Harnack-type lemma. The present argument does not use it; it avoids the difficulty found there (suprema over spheres are infinite, B7 of that target) because $\Psi$ contains the possibly unbounded function $\psi$, of which only the average is estimated.

Not opened, quoted through FNV or from memory: Khas'minskii (1959); Frink's lemma; Heinonen, *Lectures on Analysis on Metric Spaces*, Proposition 14.5 (a complete proof is given in Lemma 3).

Searches (21 December 2026): web searches for "probabilistic proof" with conditional gauge and FNV, for generalizations of Khas'minskii's lemma with unbounded mean, and for 2024–2026 papers on the question; OpenAlex lists 25 works citing FNV (same number as at the project's screening of titles and abstracts on 9 December). Verdicts: (1.10): KNOWN (FNV). A probabilistic proof of it, Theorem B in the one-sided/non-symmetric form, E1, E2, Proposition D: NEW AS FAR AS WE CAN TELL. Theorem A: PARTLY KNOWN (K. Bogdan, W. Hansen, T. Jakubowski, *Localization and Schrödinger perturbations of kernels*, Potential Anal. 39 (2013), 13–28, Theorem 3.2; K. Bogdan, T. Jakubowski, S. Sydor, *Estimates of perturbation series for kernels*, J. Evol. Equ. 12 (2012), 973–984; compare M. Cranston, T. R. McConnell, *The lifetime of conditioned Brownian motion*, Z. Wahrsch. Verw. Gebiete 65 (1983), 1–11).
Three citing works of 2026 (arXiv:2605.07283, 2610.32821, 2611.22870) use or quote FNV's estimates; none contains a probabilistic proof.
Lemma 1: KNOWN in substance (this is how Khas'minskii's lemma is proved). Lemma 2: elementary. Lemma 3: KNOWN. E3, E5: immediate from FNV's theorem as well. E4: immediate from Theorem A.

## 10. What an auditor should attack hardest

1. The inequality $1+U\Psi\le\Psi$ (Section 3): the two different choices of $s$ in the infimum for $\Psi(z)$, the use of (H2) with the factor $e^{\lambda\delta}$, atoms of $\pi$ on level sets of $\xi$ (Lemma 2 uses the open tail $\nu((t,\infty))$), and the case $\Pi(s)=\infty$ for some $s$.
2. Lemma 1 when $\Psi=\infty$ on $E\setminus E_0$, in particular for the start at $x$, where $\Psi(x)=\infty$ but $\Phi(x)<\infty$: the subtraction in (2.2) is made only when $U\Psi(w)<\infty$, and the path from $x$ collects no $dA$-mass outside $E_0$.
3. Theorem B: $\mu(\{d(x,\cdot)=0\})=0$ and its consequence for $U(w,\cdot)$, all $w$; the direction of the triangle inequality for non-symmetric $d$; universal measurability of $D(x,\cdot)$.
4. Theorem C, Step 1: the set $\{h=\infty\}$; Step 2: the four cases of (5.1); Step 3: the isometry. For the limit functions $h$, positivity is assumed.
5. E1: that the kernel bound with the *full* $d_h$ and the norm of the *killed* operator can be combined (they enter at different places, (H1) and (4.1)). Test case: a bounded open set $V$ and a constant $q<\lambda_1(V)$.
6. Proposition D: the resolvent formula, $h$ constant, the choice of $\Lambda$ (which depends on $L$), and the normalization $\|T\|=\rho$.
7. Whether the argument deserves the word "probabilistic" (Section 8), and the comparison with FNV's proof.

Numerical sanity check: `code_A/check_supersolution.py` tests, on 6800 random finite examples, (3.1), $E_w[e^{A_\zeta}]\le\Psi(w)$ and the final inequality of Theorem B (symmetric, non-symmetric and sparse kernels; non-symmetric $d$; norms close to 1), Lemma 3, $d_h\le4\kappa^2\max$ and the final inequality of Theorem C, and E1 for symmetric chains (in 369 of 800 cases $\|T\|>1$ while $\|T_V\|<1$); no violation beyond rounding ($3\cdot10^{-16}$). `code_A/check_counterexample.py` checks the formulas of Section 7; e.g. $\rho=0.9$, $L=40$: $E_{x,y}[A_\zeta]\approx0.085$, $E_{x,y}[e^{A_\zeta}]\approx236$.

## 11. Proposed sheet text (N174)

*Literature status:* "ANSWERED by this collection (under review): a proof by an explicit supermartingale." *Our progress*, LaTeX:

```latex
\section{Our progress}
\textbf{A supermartingale proof} (target \texttt{reverse-jensen}). Let $X$ be a strong Markov process with a symmetric Green function $G$ that is
quasi-metrically modifiable with constant $\kappa$, $q\ge0$, $d\omega=q\,d\mathfrak m$, $\|T\|_{L^2(\omega)\to L^2(\omega)}<1$. Then
$E_{x,y}[e^{\int_0^\zeta q(X_t)dt}]\le\exp(C\,E_{x,y}[\int_0^\zeta q(X_t)dt])$ with $C=C(\kappa,\|T\|)$; for Brownian motion this is (1.10).

\emph{Proof in brief.} Let $h=G(\cdot,y)$. Under $P_{\cdot,y}$ the potential kernel of $A_t=\int_0^tq(X_s)ds$ is $U(w,dz)=\mu(dz)/d(w,z)$ with
$d(w,z)=h(w)h(z)/G(w,z)$, $\mu=h^2\omega$. By Ptolemy's inequality $d$ is a quasi-metric with constant $K=4\kappa^2$, so $D^\beta\le d\le K^2D^\beta$
with a function $D$ that satisfies the triangle inequality, and $\|U\|_{L^2(\mu)\to L^2(\mu)}=\|T\|$. Fix $1<\gamma<1/\|T\|$ and put
$f=D(x,\cdot)^{-\beta/2}$, $\psi=f^{-1}\sum_k\gamma^kU^kf$, $\xi=\beta\log D(x,\cdot)$, $\nu=c\,f^2\psi\,\mu$, $c=(1-\gamma^{-2/\beta})^{-\beta}$.
If $D(x,z)\ge\gamma^{2/\beta}D(x,w)$, then $1/d(w,z)\le c\,f(z)^2$ by the triangle inequality. Hence
$\Psi(w)=\psi(w)\inf_{s\ge\xi(w)}\exp\bigl(\frac12(s-\xi(w))+\nu\{\xi>s\}\bigr)$ satisfies $\Phi:=1+U\Psi\le\Psi$ (split the integral at
$\xi(z)=s+2\log\gamma$), so $e^{A_t}\Phi(X_t)$ is a supermartingale under $P_{x,y}$ that ends at $e^{A_\zeta}$. It starts at
$\Phi(x)\le e^{\nu(E)}$ ($E$ the state space), and $\nu(E)=c\langle f,\sum_k\gamma^kU^kf\rangle_{L^2(\mu)}\le\frac{cK^2}{1-\gamma\|T\|}E_{x,y}[A_\zeta]$ by the
Cauchy--Schwarz inequality.

\emph{More.} The method needs no symmetry and only an upper bound for the potential kernel; it gives the inequality up to the exit time from an
arbitrary open set $V$ under $\|T_V\|<1$. For general symmetric Markov chains the inequality fails for every value of $\|T\|\in(0,1)$, so a
geometric hypothesis is necessary. The function $f$ and the splitting into small and big steps are taken from \cite{FNV}.
```
