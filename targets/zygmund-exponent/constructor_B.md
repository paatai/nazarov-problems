STATUS (2026-12-08 04:52 UTC, constructor B): complete; not audited. §§0–2 proofread twice: (N93-P) is proved (Theorem B, $A''=5.3\cdot10^6$),
so Theorem A and Corollaries A1–A5 are unconditional. §3: (ML3) holds on the periodic Swiss cheese, with exponent 1 on this family
(Theorem B9 [proved], via Lemmas B6, B8, B10; no EP approximation). General $E$ and $\beta^*<2$ remain open. Ledger rows are in NOTE §6.

# Constructor B — zygmund-exponent (N133 / P005-Q4): making Theorem A unconditional; gain per step on multi-scale sets

Curated by Paata Ivanisvili

Tags: **[proved]** = complete proof written here (nothing is final before `AUDIT.md`), **[conditional on X]**, **[numerical]**,
**[failed]**, **[open]**, **[heuristic]**. N93 = Nazarov's draft `data/pdf/arch_paper.tex` (there is no `data/src/P005/`; this
is the source named in NOTE §1), cited by line numbers "l.". Notation as in NOTE §2 and constructor_A §0.

---------------------------------------------------------------------------------------------------------------------------

## 0. What is cited, verbatim, with hypotheses

Only three numbered results of N93 are used. Everything else below is proved from scratch.

**N93 Theorem 1.4** (l. 1114–1125, "the Turan lemma for polynomials on the unit circumference"). *Let
$p(z)=\sum_{k=1}^n c_kz^{m_k}$ ($c_k\in\mathbb C$, $m_1<\dots<m_n\in\mathbb Z$) be a trigonometric polynomial on the unit
circumference $\mathbb T$, and let $E$ be a measurable subset of $\mathbb T$. Then*
$$\|p\|_W:=\sum_{k=1}^n|c_k|\le\Bigl\{\frac{16e}{\pi}\frac1{\mu(E)}\Bigr\}^{n-1}\sup_{z\in E}|p(z)|.$$

**N93 Theorem 1.5** (l. 1237–1245, "the Turan lemma"). *Let $p(t)=\sum_{k=1}^nc_ke^{i\lambda_kt}$, where $c_k\in\mathbb C$ and
$\lambda_1<\dots<\lambda_n\in\mathbb R$. If $E$ is a measurable subset of the segment $I=[-\frac12,\frac12]$, then*
$$\sup_{t\in I}|p(t)|\le\Bigl\{\frac{316}{\mu(E)}\Bigr\}^{n-1}\sup_{t\in E}|p(t)|.$$
(N93 l. 1247–1251: the restriction $I=[-\frac12,\frac12]$ is removed by a linear substitution; we only need $I=[0,1]$, i.e. a
translation.)

**N93 Lemma 2.1** (l. 1703–1713, "the lattice averaging lemma"), second inequality. *Let $\varphi:\mathbb R\to\mathbb R_+$ be a
positive summable function, and let $\varepsilon>0$ be fixed. Then*
$$\int_1^2\sum_{k\in\mathbb Z\setminus\{0\}}\varphi\Bigl(\frac k{\varepsilon v}\Bigr)dv\le4\varepsilon\int_{\mathbb R}\varphi(t)\,dt .$$
(The proof, l. 1740–1756, uses only $\varphi\ge0$ measurable; we apply it to indicators of finite unions of intervals.)

Elementary facts used: $|\sin\pi y|\ge2\operatorname{dist}(y,\mathbb Z)$; Chebyshev's inequality; Parseval on $\mathbb T$; a nonzero
real trigonometric polynomial of degree $\le d$ has at most $2d$ zeros in a period, counted with multiplicity.

## 1. The statement (N93-P) and its proof: Theorem B

Conventions. $\mathbb T=\mathbb R/\mathbb Z$, identified with $[0,1)$; $f\in L^2(\mathbb T)$ is also viewed as a 1-periodic function on
$\mathbb R$; $\hat f(m)=\int_0^1f(x)e^{-2\pi imx}dx$; $\|\cdot\|=\|\cdot\|_{L^2(\mathbb T)}$. For $a=(a_0,\dots,a_n)\in\mathbb C^{n+1}$ put
$q_a(z)=\sum_{k=0}^na_kz^k$. Since $\sum_ka_kf(\cdot+kt)$ has Fourier coefficients $\hat f(m)q_a(e^{2\pi imt})$,
$$\Bigl\|\sum_{k=0}^na_kf(\cdot+kt)\Bigr\|^2=\sum_{m\in\mathbb Z}|\hat f(m)|^2\,|q_a(e^{2\pi imt})|^2 .\tag{1.1}$$
$\theta_\tau(x)=\min(1,\tau|x|)$ (N93 l. 2946).

**Definition (periodic class, N93 l. 2916–2926 with $\|\cdot\|_{L^2_{\rm per}}$, l. 3795–3804).** For $n\in\mathbb N$, $\tau,\kappa>0$:
$f\in EP^n_{\rm per}(\tau,\kappa)$ iff $f\in L^2(\mathbb T)$ and for every $t\in(0,\tau)$ there is $a(t)\in\mathbb C^{n+1}$ with
$|a(t)|=(\sum_k|a_k(t)|^2)^{1/2}=1$ and $\|\sum_{k=0}^na_k(t)f(\cdot+kt)\|\le\kappa$.

**Theorem B (= (N93-P), the case $M\tau>1$ of N93's periodic Corollary 3.5, l. 3854–3876) [proved].** Let $n\ge1$,
$0<\tau\le1$, $\kappa,\tilde\kappa\ge0$, $f\in EP^n_{\rm per}(\tau,\kappa)$, and let $G\subset\mathbb T$ be measurable with
$\gamma:=\mu(G)>0$ and $\int_G|f|^2\le\tilde\kappa^2$. Then
$$\int_{\mathbb T}|f|^2\le 8(n+1)^2\Bigl(\frac{632}{\gamma}\Bigr)^{2n-1}\Bigl(\frac{6\pi}{\tau}\Bigr)^{2n}K_1(n)^2\,(\tilde\kappa^2+\kappa^2)
\le\Bigl(\frac{A''n^2}{\tau\gamma}\Bigr)^{2n}(\tilde\kappa^2+\kappa^2),$$
with $K_1(n)^2=(8n(n+1))^{2n}\bigl(4(n+1)(16e/\pi)^{2n}+1\bigr)$, $K_1(n)\le(333\,n(n+1))^n$, and $A''=5.3\cdot10^6$.

This is exactly what constructor_A §3 calls (N93-P), with $\tilde E=\mathbb T\setminus G$, $\gamma'=\gamma$, $M'=1/\tau$. N93 writes the
first inequality of l. 3863–3866 with an unspecified constant; we prove it with the constant above. The proof below does not use
the white/black decomposition, Lemma 3.4, or the maximal function: the single interval $J=[0,1]$ is treated directly.

### 1.1 Concentration of $\hat f$ (periodic version of N93 Lemma 3.1, l. 3084–3219)

Fix $n\ge1$ and put
$$\delta=\frac1{8n(n+1)},\qquad \eta=\frac{\pi\delta}{16e}.$$

**Lemma B1 [proved].** Let $\tau>0$, $f\in EP^n_{\rm per}(\tau,\kappa)$ and $\kappa_1>\kappa$. There are closed intervals
$I_1,\dots,I_n\subset\mathbb R$, each of length $2\delta/\tau$, such that
$$\sum_{m\in\mathbb Z\setminus\bigcup_kI_k}|\hat f(m)|^2\le4(n+1)\,\eta^{-2n}\kappa_1^2 .$$

*Proof.* *Step 0 (measurable choice; N93 l. 3094–3097 asserts this without detail).* For $s\in(0,\tau)$ the map
$t\mapsto\|\sum_ka_k(s)f(\cdot+kt)\|$ is continuous (translation is continuous in $L^2(\mathbb T)$), so there is an open interval
$U_s\ni s$ on which it is $<\kappa_1$. Countably many $U_{s_i}$ cover $(0,\tau)$ (Lindelöf). Put $b(t)=a(s_i)$ for the least $i$ with
$t\in U_{s_i}$. Then $b:(0,\tau)\to\{|a|=1\}$ is Borel (countably many values, Borel level sets) and
$\|\sum_kb_k(t)f(\cdot+kt)\|\le\kappa_1$ for all $t\in(0,\tau)$. Define
$\rho^2(\lambda)=\frac1\tau\int_0^\tau|q_{b(t)}(e^{2\pi it\lambda})|^2dt$ ($\lambda\in\mathbb R$). By (1.1) and Tonelli,
$$\sum_m|\hat f(m)|^2\rho^2(m)\le\kappa_1^2 .\tag{1.2}$$

*Step 1 (small values of one polynomial).* Let $|a|=1$, $t>0$, $U=\{z\in\mathbb T:|q_a(z)|<\eta^n\}$ and
$S(a,t)=\{\xi\in\mathbb R:e^{2\pi it\xi}\in U\}$. Claim: $S(a,t)\subset\bigcup_{i\le n}(J_i+\frac1t\mathbb Z)$ with intervals $J_i$ of length
$\le\delta/t$. Indeed, $\sup_{\mathbb T}|q_a|\ge\|q_a\|_{L^2(\mathbb T)}=|a|=1>\eta^n$, so $U\ne\mathbb T$ is open and each component is an
open arc $F$ with $|q_a|\le\eta^n$ on $F$. Let $n'\le n+1$ be the number of nonzero $a_k$. If $n'=1$, $|q_a|\equiv1$ and $U=\emptyset$.
Otherwise Theorem 1.4 (applied to $q_a$ and $F$) gives $1\le\|q_a\|_W\le(\frac{16e}{\pi\mu(F)})^{n'-1}\eta^n\le(\frac{16e\eta}{\pi\mu(F)})^n$
(as $n'-1\le n$ and $\frac{16e}{\pi\mu(F)}\ge1$), i.e. $\mu(F)\le\frac{16e\eta}\pi=\delta$. *Number of arcs:* $h(\theta)=|q_a(e^{2\pi i\theta})|^2-\eta^{2n}$
is a real trigonometric polynomial of degree $\le n$, $h\not\equiv0$, so it has $\le2n$ zeros per period with multiplicity. Every
component of $\{h<0\}$ has two endpoint slots, which are zeros of $h$; an endpoint shared by two components (or the single
endpoint of $\mathbb T$ minus a point) is a local maximum of $h$ with value 0, hence a zero of multiplicity $\ge2$. So $2\cdot\#\{\text{components}\}\le2n$.
Pulling back an arc $\{e^{2\pi i\theta}:\theta_1<\theta<\theta_2\}$ by $\xi\mapsto e^{2\pi it\xi}$ gives $J+\frac1t\mathbb Z$ with
$J=(\theta_1/t,\theta_2/t)$, $|J|\le\delta/t$.

*Step 2 (no $n+1$ separated points are simultaneously bad).* Let $\xi_1<\dots<\xi_{n+1}$ with $\xi_{j+1}-\xi_j\ge2\delta/\tau$, and let
$G$ be the union of the $\frac{n(n+1)}2$ open intervals of length $4\delta/\tau$ centred at $\xi_{j''}-\xi_{j'}$, $j'<j''$; so
$\mu(G)\le\frac{2\delta n(n+1)}\tau=\frac1{4\tau}$. If $t\in(\tau/2,\tau)$ and $\sum_j|q_{b(t)}(e^{2\pi it\xi_j})|^2<\eta^{2n}$, then all $\xi_j\in S(b(t),t)$;
by Step 1 and pigeonhole two of them, $\xi_{j'}<\xi_{j''}$, lie in one $J_i+\frac1t\mathbb Z$: $|\xi_{j''}-\xi_{j'}-\frac kt|<\frac\delta t<\frac{2\delta}\tau$
for some $k\in\mathbb Z$. As $\xi_{j''}-\xi_{j'}\ge\frac{2\delta}\tau$, $k\ge1$ and $\frac kt\in G$. By Lemma 2.1 with $\varepsilon=\tau/2$ ($t=\frac\tau2v$),
$$\int_{\tau/2}^\tau\sum_{k\ge1}\chi_G(k/t)\,dt\le\frac\tau2\cdot4\cdot\frac\tau2\,\mu(G)\le\frac\tau4 ,$$
so (Chebyshev) the set of such $t$ has measure $\le\tau/4$, and
$$\sum_{j=1}^{n+1}\rho^2(\xi_j)\ge\frac1\tau\Bigl(\frac\tau2-\frac\tau4\Bigr)\eta^{2n}=\frac{\eta^{2n}}4 .\tag{1.3}$$

*Step 3 (covering).* Let $S=\{\lambda\in\mathbb R:\rho^2(\lambda)<\frac{\eta^{2n}}{4(n+1)}\}$. By (1.3), $S$ contains no $n+1$ points with consecutive
gaps $\ge h:=2\delta/\tau$. *Covering lemma:* such a set is covered by $n$ closed intervals of length $h$. (Induction on $n$; $n=0$: $S=\emptyset$.
If $S\ne\emptyset$ it is bounded below, else it contains $n+1$ points with gaps $\ge h$. Let $s=\inf S$ and $S'=S\cap(s+h,\infty)$. If $S'$
contained $n$ points $\zeta_1<\dots<\zeta_n$ with gaps $\ge h$, then $\zeta_1-h>s$ gives $\xi\in S$ with $\xi<\zeta_1-h$, and
$\xi,\zeta_1,\dots,\zeta_n$ contradict the hypothesis. So $S'$ is covered by $n-1$ intervals, and $S\subset[s,s+h]\cup S'$.) Finally
$\sum_{m\notin\bigcup I_k}|\hat f(m)|^2\le\sum_{m\notin S}|\hat f(m)|^2\le\frac{4(n+1)}{\eta^{2n}}\sum_m|\hat f(m)|^2\rho^2(m)\le4(n+1)\eta^{-2n}\kappa_1^2$ by (1.2). ∎

### 1.2 Essential spectrum (periodic version of N93 l. 3221–3335)

**Lemma B2 [proved].** Under the hypotheses of Lemma B1 there are $\lambda_1,\dots,\lambda_n\in\mathbb R$ with
$$\sum_{m\in\mathbb Z}|\hat f(m)|^2\prod_{j=1}^n\theta_\tau(m-\lambda_j)^2\le K_1(n)^2\kappa_1^2,\qquad
K_1(n)^2=\delta^{-2n}\bigl(4(n+1)(16e/\pi)^{2n}+1\bigr)\le(333\,n(n+1))^{2n}.$$

*Proof.* Take $I_1,\dots,I_n$ from Lemma B1, let $\tilde I_k$ be the closed $\frac\delta\tau$-neighbourhood of $I_k$ (length $4\delta/\tau$),
$\tilde S=\bigcup_k\tilde I_k$, $\tilde G=\tilde S-\tilde S$: $n^2$ intervals of length $8\delta/\tau$, so $\mu(\tilde G)\le8\delta n^2/\tau$, and
$\tilde G=-\tilde G$. *Choice of $t_0$.* By Lemma 2.1 ($\varepsilon=\tau/2$), $\int_{\tau/2}^\tau\sum_{k\ne0}\chi_{\tilde G}(k/t)\,dt\le\tau^2\mu(\tilde G)\le8\delta n^2\tau$,
so $\{t\in(\tau/2,\tau):\sum_{k\ne0}\chi_{\tilde G}(k/t)\ge2\}$ has measure $\le4\delta n^2\tau=\frac n{2(n+1)}\tau<\frac\tau2$. Pick $t_0\in(\tau/2,\tau)$
outside it. By symmetry of $\tilde G$ the count $\sum_{k\ne0}\chi_{\tilde G}(k/t_0)$ is even, hence $0$. So **every progression
$\xi+\frac1{t_0}\mathbb Z$ meets $\tilde S$ in at most one point.**

*Factorization.* Let $a=a(t_0)$ (the hypothesis at $t_0$: $\sum_m|\hat f(m)|^2|q_a(e^{2\pi it_0m})|^2\le\kappa^2$), $q=q_a=\alpha\prod_{j=1}^d(z-z_j)$,
$d=\deg q\le n$, $\alpha\ne0$. Put $\zeta_j=z_j/|z_j|$ ($\zeta_j=1$ if $z_j=0$), $P(z)=\prod_{j=1}^d(z-\zeta_j)$. For $z\in\mathbb T$ and $r=|z_j|$,
$|z-\zeta_j|\le\frac2{1+r}|z-z_j|$ (with $c=\operatorname{Re}z\bar\zeta_j$, $\frac{2-2c}{1+r^2-2rc}$ has $c$-derivative $\frac{-2(1-r)^2}{(\cdot)^2}\le0$,
so it is maximal at $c=-1$; for $z_j=0$ trivially). Since $1\le\sup_{\mathbb T}|q|\le|\alpha|\prod(1+|z_j|)$, we get $|P|\le2^d|q|$ on $\mathbb T$, hence
$$\sum_m|\hat f(m)|^2|P(e^{2\pi it_0m})|^2\le4^d\kappa^2 .\tag{1.4}$$
*Choice of $\lambda_j$.* Write $\zeta_j=e^{2\pi i\vartheta_j}$, $\Pi_j=\vartheta_j/t_0+\frac1{t_0}\mathbb Z$ (the real zeros of $P(e^{2\pi it_0\cdot})$ coming from
$\zeta_j$). Let $\lambda_j$ be the point of $\Pi_j\cap\tilde S$ if it exists, else $\vartheta_j/t_0$; for $d<j\le n$ let $\lambda_j=0$. Then
$|P(e^{2\pi it_0\lambda})|=\prod_{j\le d}2|\sin\pi t_0(\lambda-\lambda_j)|$. Let $\lambda\in\bigcup_kI_k$. Points of $\Pi_j$ within distance $\le\delta/\tau$ of
$\lambda$ lie in $\tilde S$, and $\Pi_j\cap\tilde S\subset\{\lambda_j\}$; so $\operatorname{dist}(\lambda,\Pi_j)\ge\min(|\lambda-\lambda_j|,\delta/\tau)\ge\frac\delta\tau\theta_\tau(\lambda-\lambda_j)$
(as $\delta<1$). With $\operatorname{dist}(t_0(\lambda-\lambda_j),\mathbb Z)=t_0\operatorname{dist}(\lambda,\Pi_j)$ and $t_0>\tau/2$:
$|\sin\pi t_0(\lambda-\lambda_j)|\ge2t_0\frac\delta\tau\theta_\tau(\lambda-\lambda_j)\ge\delta\,\theta_\tau(\lambda-\lambda_j)$. As $\theta_\tau\le1$, $\delta<1$:
$|P(e^{2\pi it_0\lambda})|\ge2^d\delta^n\prod_{j=1}^n\theta_\tau(\lambda-\lambda_j)$ on $\bigcup I_k$. By (1.4),
$\sum_{m\in\bigcup I_k}|\hat f(m)|^2\prod_j\theta_\tau(m-\lambda_j)^2\le4^{-d}\delta^{-2n}4^d\kappa^2=\delta^{-2n}\kappa^2$. Off $\bigcup I_k$ use $\theta_\tau\le1$ and
Lemma B1. Sum: $\le(4(n+1)\eta^{-2n}+\delta^{-2n})\kappa_1^2=K_1^2\kappa_1^2$. Bound: $4(n+1)(16e/\pi)^{2n}+1\le(4n+5)(16e/\pi)^{2n}$ and
$(4n+5)^{1/2}\le3^n$, so $K_1\le(8\cdot3\cdot\frac{16e}\pi\,n(n+1))^n$, and $\frac{384e}\pi=332.3$. ∎

(N93's bound $\{20(n+1)\}^{2n}$, l. 2940–2943 and l. 3332–3335, still holds: $333n(n+1)\le400(n+1)^2$.)

### 1.3 Local approximation on the period (N93 Lemma 3.2 and §3.2, l. 3346–3480, for one interval)

**Lemma B3 (N93 Lemma 3.2, re-proved) [proved].** Let $\lambda_1,\dots,\lambda_r\in\mathbb R$ (repetitions allowed), $r\ge1$,
$D=\prod_{j=1}^r(\frac d{dx}-2\pi i\lambda_j)$, $J=[a,b]$, $\phi\in C^r(J)$, $D\phi=g$ on $J$. Then there is $u\in\ker D$ with
$\sup_J|\phi-u|\le|J|^{r-1}\int_J|g|$.
*Proof.* $R_\lambda h(x)=e^{2\pi i\lambda x}\int_a^xe^{-2\pi i\lambda s}h(s)ds$ satisfies $(\frac d{dx}-2\pi i\lambda)R_\lambda h=h$ and
$\sup_J|R_\lambda h|\le\int_J|h|\le|J|\sup_J|h|$. The factors of $D$ commute, so $\varphi=R_{\lambda_1}\cdots R_{\lambda_r}g$ has $D\varphi=g$
and $\sup_J|\varphi|\le|J|^{r-1}\int_J|g|$; put $u=\phi-\varphi\in\ker D$. ∎

Here $\ker D$ = the quasi-polynomials $\sum_\nu P_\nu(x)e^{2\pi i\nu x}$, $\nu$ over the distinct $\lambda_j$, $\deg P_\nu<$ multiplicity of $\nu$
($\dim=r$). N93 calls them exponential polynomials with spectrum $\lambda_1,\dots,\lambda_r$.

**Lemma B4 [proved].** Let $0<\tau\le1$, $f\in L^2(\mathbb T)$, and $\lambda_1,\dots,\lambda_n$ as in Lemma B2, i.e.
$\sum_m|\hat f(m)|^2\prod_j\theta_\tau(m-\lambda_j)^2\le K^2$. Let $D=\prod_{j=1}^n(\frac d{dx}-2\pi i\lambda_j)$. There is $u\in\ker D$ with
$$\|f-u\|_{L^2(0,1)}\le(n+1)\Bigl(\frac{6\pi}\tau\Bigr)^nK .$$
*Proof.* $W_k=(\lambda_k-\frac1\tau,\lambda_k+\frac1\tau)$, $\tilde W_k=(\lambda_k-\frac2\tau,\lambda_k+\frac2\tau)$, $E_0=\mathbb R\setminus\bigcup_kW_k$,
$E_k=W_k\setminus\bigcup_{j<k}W_j$ ($k=1..n$): a partition of $\mathbb R$. $f_k=\sum_{m\in E_k\cap\mathbb Z}\hat f(m)e_m$, so $f=\sum_{k=0}^nf_k$,
$\sum_k\|\hat f_k\prod_j\theta_\tau(\cdot-\lambda_j)\|_{\ell^2}^2\le K^2$. On $E_0$ every $|m-\lambda_j|\ge1/\tau$, so $\prod_j\theta_\tau=1$ and $\|f_0\|\le K$. For
$k\ge1$, $f_k$ is a trigonometric polynomial ($E_k$ bounded). Let $D_k=\prod_{j:\lambda_j\in\tilde W_k}(\frac d{dx}-2\pi i\lambda_j)$ (the $\lambda_j$ in
$\tilde W_k$ with their multiplicities in the list; order $n_k\ge1$ since $\lambda_k\in\tilde W_k$), $g_k=D_kf_k$,
$\hat g_k(m)=\hat f_k(m)\prod_{\lambda_j\in\tilde W_k}2\pi i(m-\lambda_j)$. For $m\in W_k$: if $\lambda_j\in\tilde W_k$ then $|m-\lambda_j|<3/\tau$, hence
$|m-\lambda_j|\le\frac3\tau\theta_\tau(m-\lambda_j)$; if $\lambda_j\notin\tilde W_k$ then $|m-\lambda_j|\ge1/\tau$, so $\theta_\tau(m-\lambda_j)=1$. Hence
$\|g_k\|\le(\frac{6\pi}\tau)^{n_k}\|\hat f_k\prod_j\theta_\tau(\cdot-\lambda_j)\|\le(\frac{6\pi}\tau)^nK$ (as $\frac{6\pi}\tau\ge1$). Lemma B3 on $J=[0,1]$:
$u_k\in\ker D_k$ with $\sup_{[0,1]}|f_k-u_k|\le\int_0^1|g_k|\le\|g_k\|$. $D_k$ divides $D$, so $\ker D_k\subset\ker D$ and $u=\sum_{k\ge1}u_k\in\ker D$.
Then $\|f-u\|_{L^2(0,1)}\le\|f_0\|+\sum_{k\ge1}\sup_{[0,1]}|f_k-u_k|\le K+n(\frac{6\pi}\tau)^nK$. ∎

(For one interval the maximal function of N93 l. 3441–3453 is unnecessary; this is the only change from N93 §3.2.)

### 1.4 $L^2$ Turán lemma for quasi-polynomials (N93 Lemma 3.3, l. 3491–3519)

**Lemma B5 [proved].** Let $\lambda_1,\dots,\lambda_n\in\mathbb R$ (repetitions allowed), $u\in\ker D$, $e\subset[0,1]$ measurable, $|e|>0$. Then
(a) $\sup_{[0,1]}|u|\le(316/|e|)^{n-1}\sup_e|u|$, and (b) $\int_0^1|u|^2\le(632/|e|)^{2n-1}\int_e|u|^2$.

*Proof.* (a) If the $\lambda_j$ are distinct this is Theorem 1.5 after the translation $t\mapsto t+\frac12$ (frequencies $2\pi\lambda_j$; fewer
than $n$ nonzero terms only lower the exponent, and $316/|e|\ge1$). In general let $\nu_1,\dots,\nu_s$ be the distinct values,
with multiplicities $m_i$, and $u=\sum_i\sum_{r<m_i}c_{i,r}x^re^{2\pi i\nu_ix}$. For $h>0$ let $\Delta_h$ be the forward difference
quotient in $\nu$ and
$e_{\nu,r,h}(x)=(2\pi i)^{-r}\Delta_h^r[e^{2\pi i\nu x}]=(2\pi i)^{-r}h^{-r}\sum_{l=0}^r(-1)^{r-l}\binom rle^{2\pi i(\nu+lh)x}
=(2\pi i)^{-r}h^{-r}\int_{[0,h]^r}\partial_\nu^re^{2\pi i(\nu+s_1+\dots+s_r)x}ds$. Since $\partial_\nu^re^{2\pi i\nu x}=(2\pi ix)^re^{2\pi i\nu x}$ and
$|\partial_\nu^{r+1}e^{2\pi i\nu x}|\le(2\pi)^{r+1}$ for $x\in[0,1]$, $|e_{\nu,r,h}(x)-x^re^{2\pi i\nu x}|\le rh\,2\pi$ on $[0,1]$. So
$u_h=\sum_{i,r}c_{i,r}e_{\nu_i,r,h}\to u$ uniformly on $[0,1]$, and $u_h$ is an exponential polynomial with frequencies in
$\{\nu_i+lh:0\le l<m_i\}$, which are $\le n$ distinct reals once $nh<\min_{i\ne i'}|\nu_i-\nu_{i'}|$. Apply the distinct case to $u_h$ and let $h\to0$
($\sup_{[0,1]}$ and $\sup_e$ pass to the limit under uniform convergence).
(b) (N93's proof, with constants.) $e'=\{x\in e:|u(x)|^2\le\frac2{|e|}\int_e|u|^2\}$ has $|e'|\ge|e|/2$ (Chebyshev). By (a) for $e'$:
$\int_0^1|u|^2\le\sup_{[0,1]}|u|^2\le(\frac{632}{|e|})^{2n-2}\frac2{|e|}\int_e|u|^2\le(\frac{632}{|e|})^{2n-1}\int_e|u|^2$. ∎

### 1.5 Proof of Theorem B

Fix $\kappa_1>\kappa$. Lemma B2 gives $\lambda_1,\dots,\lambda_n$ with $K=K_1\kappa_1$; Lemma B4 gives $u\in\ker D$ with
$\|f-u\|_{L^2(0,1)}\le\varepsilon_1:=(n+1)(6\pi/\tau)^nK_1\kappa_1$. Let $e=G\subset[0,1)$, $|e|=\gamma$. Since $\|u\|_{L^2(e)}\le\tilde\kappa+\varepsilon_1$,
Lemma B5(b) and $(632/\gamma)^{n-1/2}\ge1$ give
$$\|f\|\le\|u\|_{L^2(0,1)}+\varepsilon_1\le\Bigl(\frac{632}\gamma\Bigr)^{n-\frac12}(\tilde\kappa+2\varepsilon_1),\qquad
\|f\|^2\le2\Bigl(\frac{632}\gamma\Bigr)^{2n-1}(\tilde\kappa^2+4\varepsilon_1^2).$$
Let $\kappa_1\downarrow\kappa$. As $4(n+1)^2(6\pi/\tau)^{2n}K_1^2\ge1$, this is the first bound of Theorem B. *Constant.* With
$K_1^2\le(8n(n+1))^{2n}(16e/\pi)^{2n}(4n+5)$ and $(632/\gamma)^{2n-1}\le\frac\gamma{632}(632/\gamma)^{2n}$:
$$\|f\|^2\le\frac{8(n+1)^2(4n+5)\gamma}{632}\Bigl(\frac{632\cdot6\pi\cdot8\cdot\frac{16e}\pi\,n(n+1)}{\tau\gamma}\Bigr)^{2n}(\tilde\kappa^2+\kappa^2)
\le\Bigl(\frac{2\cdot485376\,e\cdot2n^2}{\tau\gamma}\Bigr)^{2n}(\tilde\kappa^2+\kappa^2),$$
using $\gamma\le1$, $8(n+1)^2(4n+5)/632\le4^n$ (true for $n=1$, and the left side grows by a factor $\le3.25$ per step) and
$n(n+1)\le2n^2$. $1941504\,e=5.28\cdot10^6\le A''$. ∎

**Remarks.** (1) Where N93's text needs repair (none affects the statement): l. 3138–3140 claims arcs of length $\le2\pi\delta$ from
"the Turan lemma" with threshold $(\delta/4e)^n$; Theorem 1.4 as stated gives only normalized length $\le4\delta/\pi$, so we lowered the
threshold to $\eta^n$, $\eta=\pi\delta/(16e)$ (the final constant $\{20(n+1)\}^{2n}$ survives). Typos: l. 3313 "$2t_0q(\frac\delta\tau)$" means
$2t_0\frac\delta\tau$; l. 3322 "$\delta^{-2n}\kappa$" should be $\delta^{-2n}\kappa^2$; l. 3401 "$\|f_0\|^2\le\kappa'$" should be $\|f_0\|\le\kappa'$; l. 3474
"$(4\pi)^{n_k}$" should be $(6\pi)^{n_k}$; l. 3595 "proved in §2" means §3.2. The measurable choice of $a_k(t)$ (l. 3094–3097) is made
precise in Step 0. (2) The role of $\tau\le1$: only $6\pi/\tau\ge1$ is used. (3) Lemma B4 has an obvious many-interval version without the
maximal function: for disjoint intervals $J$ of length $\ell\ge\tau$, $\sup_J|f_k-u_k^{(J)}|\le\ell^{n_k-1/2}\|g_k\|_{L^2(J)}$, and the squares sum over $J$.
(4) N93's own route to l. 3863–3866 is the same chain (Lemma 3.1 → §3.2 → Lemma 3.3 on each white interval → (**)), so Theorem B
is a faithful, complete version of what N93 asserts there.

## 2. Theorem A, unconditional

**Lemma B0 (shift step; N93 l. 3911–4073, re-proved) [proved].** Let $\Lambda\in\mathcal Z_R$, $E\subset\mathbb T$, $\mu=\mu(E)\in(0,1]$,
$n=[8R/\mu]$, and let $\tau>0$ satisfy $(C_\tau)$: $\mu(E_t)\ge\mu/2$ for all $t\in(0,\tau)$, $E_t=\bigcap_{k=0}^n(E-kt)$. Then every
$f\in L^2_\Lambda$ lies in $EP^n_{\rm per}(\tau,\kappa)$ with $\kappa^2=\frac{4(n+1)}\mu\int_E|f|^2$.

*Proof.* (i) *Bad subspace.* For measurable $F$, $\mu(F)>0$: on $L^2_\Lambda$, $\int_F|g|^2=\mu(F)\|g\|^2+\langle Q_Fg,g\rangle$, where $Q_F$ has
matrix $(\hat\chi_F(\lambda-\lambda'))_{\lambda\ne\lambda'}$ (zero diagonal), is self-adjoint ($\hat\chi_F(-r)=\overline{\hat\chi_F(r)}$) and Hilbert–Schmidt with
$\|Q_F\|_{HS}^2=\sum_{r\ne0}N_\Lambda(r)|\hat\chi_F(r)|^2\le R(\mu(F)-\mu(F)^2)$ (Parseval). With eigenvalues $|\sigma_1|\ge|\sigma_2|\ge\dots$ and
$n(F)=[4R(1-\mu(F))/\mu(F)]$: $(n(F)+1)\sigma_{n(F)+1}^2\le\|Q_F\|_{HS}^2$ gives $|\sigma_{n(F)+1}|\le\mu(F)/2$, so with $V_F$ the span of the first
$n(F)$ eigenvectors, $\|g\|^2\le\frac2{\mu(F)}\int_F|g|^2$ for $g\in L^2_\Lambda\ominus V_F$ (N93 ($*$), l. 3970–4011). (ii) Fix $t\in(0,\tau)$. Then
$n(E_t)\le[4R/\mu(E_t)]\le[8R/\mu]=n$; the linear map $a\mapsto(\langle\sum_ka_kf(\cdot+kt),v_i\rangle)_i$ from $\mathbb C^{n+1}$ to $\mathbb C^{\dim V_{E_t}}$ has a
unit kernel vector $a$; $g=\sum_ka_kf(\cdot+kt)\in L^2_\Lambda\ominus V_{E_t}$. Since $E_t+kt\subset E$, $\int_{E_t}|f(\cdot+kt)|^2\le\int_E|f|^2$, and by
Cauchy–Schwarz $\int_{E_t}|g|^2\le(n+1)\int_E|f|^2$. So $\|g\|^2\le\frac2{\mu(E_t)}(n+1)\int_E|f|^2\le\kappa^2$. ∎

**Theorem A [proved, via Theorem B and Lemma B0].** Let $\Lambda\in\mathcal Z_R$, $E\subset\mathbb T$, $0<\mu=\mu(E)\le1$, $n=[8R/\mu]$, and let
$\tau\in(0,1]$ satisfy $(C_\tau)$. Then for every $f\in L^2_\Lambda$, with $A''=5.3\cdot10^6$,
$$\|f\|^2\le\Bigl(\frac{A''n^2}{\tau\mu}\Bigr)^{2n}\Bigl(1+\frac{4(n+1)}\mu\Bigr)\int_E|f|^2,\qquad
\log C(E,\Lambda)\le2n\log\frac{A''n^2}{\tau_E\mu}+\log\Bigl(1+\frac{4(n+1)}\mu\Bigr).$$
*Proof.* Lemma B0, then Theorem B with $G=E$, $\gamma=\mu$, $\tilde\kappa^2=\int_E|f|^2$. For the second form use $\tau=\tau_E$ ($(C_{\tau_E})$ holds,
constructor_A §0). ∎

(The restriction $\mu\le\frac{4R}{4R+1}$ of constructor_A's statement is not needed; for $\mu>\frac{4R}{4R+1}$ the bound $C\le2/\mu$ is better anyway.)

### 2.1 Corollaries A1–A5, final status [all proved, via Theorem A]

Constants: $A''=5.3\cdot10^6$, $A_1=32768A''\le1.8\cdot10^{11}$. In A1–A3, $\mu=\mu(E)$; if $\mu>\frac{4R}{4R+1}$ then $C(E,\Lambda)\le2/\mu$ by Lemma B0(i)
with $V_E=0$, so assume $\mu\le\frac{4R}{4R+1}$, whence $n=[8R/\mu]\ge10$ and $1+\frac{4(n+1)}\mu\le1+\frac{36R}{\mu^2}$.

**A1 (arcs) [proved].** If $E$ is an arc, $E_t\supset[a,a+\mu-nt]$, so $\tau_E\ge\frac\mu{2n}$ and
$\log C(E,\Lambda)\le\frac{16R}\mu\log\frac{1024A''R^3}{\mu^5}+\log(1+\frac{36R}{\mu^2})$. (With constructor_A §2 and Mandelbrojt: $\beta^*_{\rm arc}=1$.)

**A2 (arcs of length $\ge\ell$) [proved].** If $E$ is a disjoint union of arcs $[a_i,b_i]$ of lengths $\ge\ell$ (at most $\mu/\ell$ of them), then for
$nt\le\ell/2$, $E\setminus E_t\subset\bigcup_i(b_i-nt,b_i]$ has measure $\le\frac\mu\ell nt\le\frac\mu2$; so $\tau_E\ge\frac\ell{2n}$ and
$C(E,\Lambda)\le(\frac{2A''n^3}{\ell\mu})^{2n}(1+\frac{4(n+1)}\mu)$, $\log C\le\frac{16R}\mu\log\frac{1024A''R^3}{\mu^4\ell}+\log(1+\frac{36R}{\mu^2})$.

**A3 ($K$ arcs) [proved].** If $E$ is a union of at most $K$ arcs:
$\log C(E,\Lambda)\le\frac{32R}\mu\log\frac{A_1R^3K}{\mu^5}+\log\frac{A_1R}{\mu^2}$.
*Proof.* Merge into $\le K$ disjoint arcs; $E'$ = those of length $\ge\frac\mu{2K}$; $\mu':=\mu(E')>\mu/2$; $C(E)\le C(E')$. If $\mu'>\frac{4R}{4R+1}$,
$C(E')\le2/\mu'<4/\mu$. Else A2 with $\ell=\frac\mu{2K}$, $n'=[8R/\mu']\le\frac{16R}\mu$: $\frac{2A''n'^3}{\ell\mu'}\le\frac{32768A''R^3K}{\mu^5}$, $2n'\le\frac{32R}\mu$,
$1+\frac{4(n'+1)}{\mu'}\le\frac{137R}{\mu^2}$. ∎

**A4 (spectra of span $N$, every $E$) [proved].** If $\Lambda\in\mathcal Z_R$, $\Lambda\subset[a,a+N]$, $N\ge1$, then for every measurable $E$ with
$\mu(E)=\mu>0$: $\log C(E,\Lambda)\le\frac{32R}\mu\log\frac{A_1R^3N}{\mu^5}+\log\frac{A_1R}{\mu^2}$.
*Proof* (constructor_A's, checked). For $0\ne f\in L^2_\Lambda$, $P=|f|^2$ is a real trigonometric polynomial of degree $\le N$. If $P\equiv s$,
$\|f\|^2/\int_E|f|^2=1/\mu$. Otherwise $s\mapsto\mu\{P\le s\}$ is continuous (level sets finite), so $F=\{P\le s\}$ with $\mu(F)=\mu$ exists, and
$\int_E P\ge\int_FP$ (bathtub: $P>s$ on $E\setminus F$, $P\le s$ on $F\setminus E$, $\mu(E\setminus F)=\mu(F\setminus E)$). $\{P<s\}$ is open with at most $N$
components (as in Step 1 of Lemma B1, $P-s$ having $\le2N$ zeros with multiplicity), so up to a finite set $F$ is a union of $\le N$ arcs, and
$\|f\|^2/\int_E|f|^2\le C(F,\Lambda)\le$ the A3 bound with $K=N$. ∎

**A5 (near-extremizers) [proved].** As in constructor_A Cor. A5 with $c=1/(64R)$: if $\|f\|^2\ge e^{\mu^{-\beta}}\int_E|f|^2$, $\beta>1$, $\mu\le\mu_0(R,\beta)$,
then (i) $\operatorname{spec}f$ lies in no interval of length $N$ with $\log N\le c\mu^{1-\beta}$; (ii) $E$ has no subset of measure $\ge\mu/2$ that is a
union of arcs of length $\ge\ell$ with $\log\frac1\ell\le c\mu^{1-\beta}$, in particular $E$ is not a union of $\le e^{c\mu^{1-\beta}}$ arcs; (iii)
$\tau_E<e^{-c\mu^{1-\beta}}$. (Each bound above is $\le\frac12\mu^{-\beta}+O(\frac R\mu\log\frac R\mu)$ under the respective hypothesis.)

So the ledger entries A3, A3a–A3d of NOTE §6 lose the condition (N93-P); they now rest on N93 Theorems 1.4, 1.5 and Lemma 2.1 only.

## 3. Task 2: multi-scale (Swiss-cheese) sets

**Summary.** On the periodic Swiss cheese the exponent is 1, and (ML3) holds [proved, Theorem B9]: for $L\le n$ levels,
$\log C(E_{\rm SC},\Lambda)=O(\frac R\mu\log\frac R\mu)$, uniformly in $Q$. This covers centred holes and constructor_A's left-aligned holes, under
$4\mid\rho Q$ (or $\rho\le\frac1{2(n+1)}$). Smallness is propagated level by level against the *original* set $E$, in three steps.
- The shift steps at level $j$ are restricted to the lattice $d_{j+1}\mathbb Z$, which makes the finer levels of $E$ invisible. So one $\kappa$,
  that of $E$, serves all levels (Lemmas B6, B7).
- A near-recurrence at a small lattice step gives one at the step equal to the hole length, at cost $8^n$, paid once (Lemma B10).
  This uses root reflection and $\prod(v-w_i^4)=q(w)\,r(w)$ with $v=w^4$.
- A two-sided progression through a hole with that step avoids all holes. Solving the recurrence for its largest coefficient costs
  only $1+n(n+1)$ per level (Lemma B8).

No EP approximation is used. The method does not reach random-dust Swiss cheese or general $E$ (§3.7), so (ML1), (ML2) and
$\beta^*<2$ remain open.

### 3.1 The model

Fix integers $M\ge1$, $L\ge1$, $Q$, and $\rho\in(0,\frac19]$ with $\rho Q\in\mathbb N$, $\frac{(1-\rho)Q}2\in\mathbb N$; let $\frac1{d_1}\in\mathbb N$, $Md_1\le1$,
$d_{j+1}=d_j/Q$, $I=[0,Md_1)\subset\mathbb T$. *Centred holes:* $H_j=\{x\in I:x\bmod d_j\in[\frac{1-\rho}2d_j,\frac{1+\rho}2d_j)\}$, and
$E=E_{\rm SC}=I\setminus\bigcup_{j\le L}H_j$. Writing $x/d_1=m+\sum_{i\ge1}\delta_iQ^{-i}$ ($0\le m<M$, base-$Q$ digits $\delta_i$), $x\in H_j$ iff
$\delta_j\in\mathcal G:=\{\frac{(1-\rho)Q}2,\dots,\frac{(1+\rho)Q}2-1\}$, so $\mu(E)=Md_1(1-\rho)^L$. Constructor_A's Lemma 5.1 holds verbatim for
centred holes: its proof only uses that every level-$j$ period contains a hole of length $\rho d_j\ge\frac{d_j}{n+1}$. So for $\rho\ge\frac1{n+1}$,
$\tau_E\le\frac{d_L}{n+1}$. So when $L\asymp n$, Theorem A gives $\log C\lesssim n^2\log Q$ and N93's iteration gives $\lesssim n^2\log\frac n\mu$, and
neither is better on this set (constructor_A §5.2).

*Standing assumptions (S):* $\Lambda\in\mathcal Z_R$; $\mu:=\mu(E)$; $n:=[8R/\mu]$; $\rho\le\frac19$; $(1-\rho)^{-L}\le e$; $d_1<\frac\mu2$; $Q\ge16n^2$.
(Constructor_A's (ML3) regime $\rho=\frac1{n+1}$, $L\le n$, $Q\ge16n^2/\mu$ satisfies (S) once $n\ge8$ and $M$ is large.)

### 3.2 Lattice admissibility, with one κ for all levels

**Lemma B6 [proved].** Assume (S). Let $1\le j\le L$ and $t\in d_{j+1}\mathbb Z\cap(0,\frac{d_j}{4n}]$. Then $\mu(E_t)>\frac\mu2$, where
$E_t=\bigcap_{k=0}^n(E-kt)$. Hence (Lemma B0(ii) at this single $t$) every $f\in L^2_\Lambda$ has a unit $a(t)\in\mathbb C^{n+1}$ with
$$\Bigl\|\sum_{k=0}^na_k(t)f(\cdot+kt)\Bigr\|^2\le\kappa^2:=\frac{4(n+1)}\mu\int_E|f|^2 ,$$
with the *same* $\kappa$ at every level $j$.

*Proof* (constructor_A §8 item 6 does this count for left-aligned holes; here it is for centred holes). Call the intervals
$[cd_{j+1},(c+1)d_{j+1})$ *cells*. Let $x\in E\setminus E_t$, so $x+kt\notin E$ for some $1\le k\le n$.
- *Exit.* Either $x+nt\ge Md_1$, a set of measure $\le nt\le d_1/4$.
- *Finer levels.* For $i>j$, $d_i\mid t$, so $x+kt\equiv x\pmod{d_i}$ and $x+kt\notin H_i$.
- *Coarser levels.* So $x+kt\in H_i$ for some $i\le j$. As $nt\le\frac{d_i}4<(1-\rho)d_i$, the segment $(x,x+kt]$ contains the left end $b$ of
  a level-$i$ hole, i.e. $x\in V_i:=\bigcup_b[b-nt,b)$. The points $b\in\frac{1-\rho}2d_i+d_i\mathbb Z$ are multiples of $d_{i+1}$, hence of
  $d_{j+1}$, and so is $nt$; so $V_i$ is a union of cells.
- *Measure of $E$ in a cell.* On each cell, every level $i'\le j$ is constant (its hole boundaries are multiples of $d_{i'+1}$). The
  levels $>j$ have density exactly $(1-\rho)^{L-j}$. So $\mu(E\cap\text{cell})\in\{0,(1-\rho)^{L-j}d_{j+1}\}$.
- *$i=j$.* The cells of $V_j$ lie in the good part of their level-$j$ period, which is good at all levels $<j$ for exactly
  $(1-\rho)^{j-1}\frac{Md_1}{d_j}$ periods. So $\mu(E\cap V_j)\le(1-\rho)^{L-j}\,nt\,(1-\rho)^{j-1}\frac{Md_1}{d_j}=\frac{nt}{(1-\rho)d_j}\mu\le\frac{\mu}{4(1-\rho)}$.
- *$i<j$.* Similarly $\mu(E\cap V_i)\le(1-\rho)^{L-j}\,nt\,(1-\rho)^{i-1}\frac{Md_1}{d_i}\le\frac{d_j}{4d_i}(1-\rho)^{-L}\mu\le\frac e4Q^{-(j-i)}\mu$.
- *Total.* $\mu(E\setminus E_t)\le\bigl(\frac9{32}+\frac e{4(Q-1)}\bigr)\mu+\frac{d_1}4<(0.2813+0.0850+0.125)\mu<\frac\mu2$.

Lemma B0(ii) needs only $\mu(E_t)\ge\mu/2$ at the given $t$ (then $n(E_t)\le n$). ∎

The point of Lemma B6 is what it is used for, not the count. If each level used Lemma B0 for the *current* set, as an
N93-type iteration does, then $\kappa_j^2\propto\int_{A_{j-1}}|f|^2$. The approximation loss (EP approximation in N93; the factor
$64^n$ of Lemma B10 in §3.5) would then multiply at every level, giving $e^{\Theta(nL)}$ or worse. That is the source of the
$e^{\Theta(n^2\log n)}$ in constructor_A §8 item 6.

### 3.3 Propagation algebra

**Lemma B7 [proved].** If $S_0,\dots,S_L\ge0$, $X>1$, $Y\ge0$ and $S_j\le XS_{j-1}+Y$ for $1\le j\le L$, then
$$S_L\le X^L\Bigl(S_0+\frac Y{X-1}\Bigr).$$
*Proof.* $S_L\le X^LS_0+Y\sum_{i<L}X^i\le X^LS_0+\frac{YX^L}{X-1}$. ∎

It is applied to $S_j=\int_{A_j}|f|^2$ for an increasing chain $E=A_0\subset\dots\subset A_L$. The point is that $Y$ involves only the
$\kappa$ of the *original* set (Lemma B6), so the loss $64^n$ of Lemma B10 is additive and only the Remez factor $X=1+n(n+1)$
multiplies.

### 3.4 Fibres, the jump lemma, and the step lemma

*Filling order.* Put $\sigma_0=0$, $\sigma_j=d_1+\dots+d_j$, and let $C_j=[\sigma_j,Md_1-\sigma_j)$, so $C_0=I$, $C_j+(-d_j,d_j)\subset C_{j-1}$,
and $C_L\supset[2d_1,(M-2)d_1)$. Let
$$A_0=E,\qquad A_j=A_{j-1}\cup\{x\in C_j:\delta_i(x)\notin\mathcal G\text{ for }j<i\le L\}\quad(1\le j\le L).$$
Then $A_0\subset\dots\subset A_L\supset C_L$. If $y\in C_{j-1}$ and $\delta_i(y)\notin\mathcal G$ for $j\le i\le L$, then $y\in A_{j-1}$ (for $j=1$,
$y\in E$). Since $C_j\subset C_{j-1}$, it follows that
$$A_j\setminus A_{j-1}\subset\Gamma_j:=\{x\in C_j:\delta_j(x)\in\mathcal G,\ \delta_i(x)\notin\mathcal G\ (j<i\le L)\}.$$
(The arcs $C_j$ shrink so that the nodes used in §3.5, which lie within distance $d_j$ of a point of $\Gamma_j$, stay in $C_{j-1}$.
This avoids windows at the ends of $I$.)

*Fibres.* Write $h=d_{j+1}$, $H=\frac1h=\frac{Q^j}{d_1}$, and $x=h(N+u)$ with $N\in\mathbb Z_H$, $u\in[0,1)$. Then $\delta_j=N\bmod Q$, and the
digits $\delta_{j+1},\delta_{j+2},\dots$ depend only on $u$. Let $U_j\subset[0,1)$ be the set of $u$ whose first $L-j$ base-$Q$ digits are
$\notin\mathcal G$. So $x\in\Gamma_j$ iff $u\in U_j$, $N\bmod Q\in\mathcal G$ and $x\in C_j$.

$\mathrm{EXP}_n$ denotes the sequences on a window of the form $p(N)=\sum_\nu P_\nu(N)z_\nu^N$, with distinct $z_\nu\in\mathbb T$, polynomials $P_\nu$, and
$\sum_\nu(1+\deg P_\nu)\le n$ (discrete quasi-polynomials, the discrete analogue of $\ker D$ in Lemma B3).

**Lemma B8 (jump lemma) [proved].**
- (a) Let $s\in\mathbb N$ and let $p\in\mathrm{EXP}_n$ on a set of integers containing $N_0+js$ for all $|j|\le n$. Then
  $$|p(N_0)|\le n\max_{0<|j|\le n}|p(N_0+js)|,\qquad|p(N_0)|^2\le n\sum_{0<|j|\le n}|p(N_0+js)|^2 .$$
- (b) Let $\rho\le\frac1{n+1}$, let $s\in\mathbb N$ with $\rho Q\le s\le\frac{(1-\rho)Q}n$ (e.g. $s=\rho Q$), and let $\mathcal B$ be a block of $\rho Q$
  consecutive residues mod $Q$ (the centred $\mathcal G$, or the left-aligned $\{0,\dots,\rho Q-1\}$). If $N_0\bmod Q\in\mathcal B$ and
  $0<|j|\le n$, then $(N_0+js)\bmod Q\notin\mathcal B$ and $|js|<Q$.

*Proof.* (a) Write $p=\sum_\nu P_\nu(N)z_\nu^N$, $m_\nu=1+\deg P_\nu$, $n'=\sum_\nu m_\nu\le n$, and
$q(w)=\prod_\nu(w-z_\nu^s)^{m_\nu}=\sum_{k=0}^{n'}b_kw^k$. Since $S^s-z^s$ lowers the degree of $P(N)z^N$ ($S$ the unit shift),
$\sum_kb_kp(N'+ks)=0$ whenever all $N'+ks$ are in the domain. Choose $k_1$ with $|b_{k_1}|=\max_k|b_k|$ (which is $>0$, as $b_{n'}=1$), and take
$N'=N_0-k_1s$:
$$p(N_0)=-\sum_{k\ne k_1}\frac{b_k}{b_{k_1}}\,p\bigl(N_0+(k-k_1)s\bigr).$$
This is a combination of at most $n$ values at nodes $N_0+js$, $0<|j|\le n$, with coefficients of modulus $\le1$. Both bounds follow, the
second by Cauchy–Schwarz.
(b) Let $r\in[0,\rho Q)$ be the position of $N_0\bmod Q$ in $\mathcal B$. For $1\le j\le n$, $r+js\in[s,\rho Q+ns)\subset[\rho Q,Q)$, because
$\rho Q\le s$ and $ns\le(1-\rho)Q$. For $-n\le j\le-1$, $r+js+Q\in[r+Q-ns,\,r+Q-s]\subset[\rho Q,Q)$, because $Q-ns\ge\rho Q$ and $r<\rho Q\le s$.
Finally $|js|\le ns<Q$. The range for $s$ is nonempty iff $(n+1)\rho Q\le Q$. ∎

So a progression whose step is the hole length jumps over every hole on both sides, and the Remez cost per level is
polynomial in $n$. Choosing which term of the recurrence to solve for is the whole trick: solving for an end term, as one does with
one-sided nodes, costs up to $\sum_k|b_k|\le2^n$. On periodic hole patterns there is therefore no fine-Remez problem.
Lemma B8(a) is sharp: an LP check (`code_B/jump_check.py`) finds $\max|p(N_0)|/n=1.002$–$1.004$ for $2\le n\le7$, within the
32-gon tolerance 1.0048 [numerical].

Lemma B8(a) concerns exact $n$-term sums. The theorem below uses an approximate version for $f$ itself, which needs no EP
approximation. Write $(\mathcal S_tf)(x)=f(x+t)$; this is unitary on $L^2(\mathbb T)$.

**Lemma B10 (from a small step to the jump step) [proved].** Let $f\in L^2(\mathbb T)$, $t_0>0$, $\kappa\ge0$, and let $a\in\mathbb C^{n+1}$ be a unit
vector with $\|\sum_{k=0}^na_kf(\cdot+kt_0)\|\le\kappa$. Let $K\in\mathbb N$ and $T=Kt_0$. Then there are $d\le n$ and $B\in\mathbb C^{d+1}$ with
$B_d=1$ such that $G:=\sum_{k=0}^dB_kf(\cdot+kT)$ satisfies $\|G\|\le(2K)^d\kappa$. Consequently, if $|B_{k_1}|=\max_k|B_k|$, then for a.e. $x$
$$|f(x)|^2\le(d+1)\Bigl(|G(x-k_1T)|^2+\sum_{k\ne k_1}\bigl|f\bigl(x+(k-k_1)T\bigr)\bigr|^2\Bigr).$$
*Proof.*
- *Reflection.* Let $q(w)=\sum_ka_kw^k$. Since $\bigl(\sum_ka_kf(\cdot+kt_0)\bigr)^\wedge(m)=q(e^{2\pi imt_0})\hat f(m)$, the norm $\|q(\mathcal S_{t_0})f\|$ depends
  only on $|q|$ on the unit circle. There, $|w-w_i|=|w_i|\,|w-1/\bar w_i|$ for $w_i\ne0$. Replace each root $w_i$ of $q$ with $|w_i|>1$ by
  $1/\bar w_i$, multiplying by $|w_i|$. This gives $\tilde q=c\prod_{i=1}^d(w-\tilde w_i)$ with $d=\deg q\le n$, all $|\tilde w_i|\le1$, and $|\tilde q|=|q|$ on the
  circle. So $\|\tilde q(\mathcal S_{t_0})f\|\le\kappa$, and by Parseval the coefficient vector of $\tilde q$ is again a unit vector.
- *Normalization.* $1=\|\tilde q\|_{\ell^2}\le\|\tilde q\|_{\ell^1}\le|c|\prod_i(1+|\tilde w_i|)\le|c|\,2^d$. So $q_1=\tilde q/c$ is monic, with
  $\|q_1(\mathcal S_{t_0})f\|\le2^d\kappa$.
- *Step multiplication.* Let $\Phi(v)=\prod_i(v-\tilde w_i^K)=\sum_kB_kv^k$, which is monic. Then $\Phi(w^K)=q_1(w)\,r(w)$ with
  $r(w)=\prod_i\sum_{l=0}^{K-1}w^{K-1-l}\tilde w_i^l$ and $\|r\|_{\ell^1}\le K^d$. As $\mathcal S_{t_0}^K=\mathcal S_T$,
  $\|G\|=\|\Phi(\mathcal S_T)f\|=\|r(\mathcal S_{t_0})\,q_1(\mathcal S_{t_0})f\|\le K^d2^d\kappa$.
- *Solving for the largest coefficient.* A.e., $B_{k_1}f(x)=G(x-k_1T)-\sum_{k\ne k_1}B_kf(x+(k-k_1)T)$, with $|B_{k_1}|\ge|B_d|=1$ and
  $|B_k|\le|B_{k_1}|$. Cauchy–Schwarz over the $d+1$ terms gives the bound. ∎

### 3.5 The Swiss-cheese theorem

**Theorem B9 [proved].** Assume (S), $\rho\le\frac1{n+1}$, $4\mid\rho Q$ and $M\ge8$. The holes may be centred (§3.1) or left-aligned
(constructor_A's $E$, holes $[0,\rho d_j)$ mod $d_j$). Then for every $f\in L^2_\Lambda$
$$\int_{C_L}|f|^2\le\bigl(1+n(n+1)\bigr)^L\Bigl(1+\frac{8\cdot64^n}\mu\Bigr)\int_E|f|^2,$$
$$\log C(E_{\rm SC},\Lambda)\le\frac{32R}\mu\log\frac{32768A''R^3}{\mu^5}+\log\Bigl(1+\frac{144R}{\mu^2}\Bigr)+L\log\bigl(1+n(n+1)\bigr)+\log\Bigl(1+\frac{8\cdot64^n}\mu\Bigr).$$
In particular, for $L\le n$, $\log C(E_{\rm SC},\Lambda)=O(\frac R\mu\log\frac R\mu)$ uniformly in $Q$ and in $\Lambda\in\mathcal Z_R$. So **(ML3) holds for the
periodic Swiss cheese, and the exponent on this family is 1.** This covers constructor_A's regime $\rho=\frac1{n+1}$, $L\le n$ whenever
$4\mid\frac Q{n+1}$; Remark B9a removes the divisibility condition when $\rho\le\frac1{2(n+1)}$.

In the language of constructor_A §6, this is a one-step relative Zygmund–Remez inequality from $E$ to the arc $C_L$, at cost
$e^{O(n\log n)}$. For $\rho=\frac1{n+1}$, $L=n$ and $M\ge16$, $\mu(C_L)\ge(1-\frac4M)(1+\frac1n)^n\mu\ge\frac32\mu$, so the gain is of order $\mu$
rather than $\mu/n$. This is the local form of (ML1) on this family.

*Proof.* Let $S_j=\int_{A_j}|f|^2$. Fix $1\le j\le L$, and let $h=d_{j+1}$, $T=\rho Qh=\rho d_j$ (the hole length) and $t_0=T/4$.
- *Small step.* $t_0\in h\mathbb Z$ because $4\mid\rho Q$, and $t_0=\frac{\rho d_j}4\le\frac{d_j}{4n}$. By Lemma B6, $\mu(E_{t_0})>\frac\mu2$. For left-aligned
  holes the proof of Lemma B6 is unchanged, with hole left ends in $d_i\mathbb Z$ (constructor_A §8 item 6 does this count for $j<L$;
  $j=L$ is the same). So Lemma B0(ii) gives a unit $a\in\mathbb C^{n+1}$ with $\|\sum_ka_kf(\cdot+kt_0)\|\le\kappa$, $\kappa^2=\frac{4(n+1)}\mu S_0$.
- *Jump step.* Lemma B10 with $K=4$ gives $d\le n$, $B$, $k_1$ and $G$ with $\|G\|\le8^n\kappa$ and, for a.e. $x$,
  $|f(x)|^2\le(d+1)\bigl(|G(x-k_1T)|^2+\sum_{k\ne k_1}|f(x+(k-k_1)T)|^2\bigr)$. The offsets $i=k-k_1$ satisfy $0<|i|\le n$.
- *Nodes.* Let $x=h(N_0+u)\in\Gamma_j$ and $0<|i|\le n$. Then $x+iT=h(N_0+i\rho Q+u)$. By Lemma B8(b) with $s=\rho Q$, $\delta_j(x+iT)\notin\mathcal G$.
  The digits $\delta_l$, $l>j$, of $x+iT$ are those of $x$ (they depend only on $u$). And $|iT|\le n\rho d_j<d_j$, so $x+iT\in C_{j-1}$.
  Hence $\Gamma_j+iT\subset A_{j-1}$ by §3.4.
- *Integration over $\Gamma_j$.* Each $x\mapsto x+(k-k_1)T$ is a translation of $\Gamma_j$ into $A_{j-1}$, so
  $\int_{\Gamma_j}|f|^2\le(n+1)\bigl(\|G\|^2+nS_{j-1}\bigr)$. As $A_j\setminus A_{j-1}\subset\Gamma_j$,
  $$S_j\le\bigl(1+n(n+1)\bigr)S_{j-1}+(n+1)\,64^n\kappa^2 .$$
- *Conclusion.* Lemma B7 with $X=1+n(n+1)$ and $\frac{(n+1)64^n\kappa^2}{n(n+1)}=\frac{64^n}n\cdot\frac{4(n+1)}\mu S_0\le\frac{8\cdot64^n}\mu S_0$ gives the first
  display, since $C_L\subset A_L$. For the second, use $\|f\|^2\le C(C_L,\Lambda)\int_{C_L}|f|^2$ and Corollary A1 for the arc $C_L$. Its measure
  is $\mu'>(M-4)d_1\ge\frac{Md_1}2\ge\frac\mu2$, because $\sigma_L<2d_1$ and $M\ge8$. If $\mu'>\frac{4R}{4R+1}$, use $C(C_L,\Lambda)\le\frac2{\mu'}\le\frac4\mu$
  instead. The last claim follows from $L\log(1+n(n+1))=O(n\log n)$ and $n\le\frac{8R}\mu$. ∎

**Remark B9a (hypotheses, and what is no longer needed).**
- *Divisibility.* $4\mid\rho Q$ only makes $t_0=T/4$ a lattice step. In general take any $K\mid\rho Q$ with $K\ge4n\rho$; the theorem then
  holds with $64^n$ replaced by $(2K)^{2n}$. If $\rho\le\frac1{2(n+1)}$, any $s\in[\rho Q,\frac{(1-\rho)Q}n]$ works in Lemma B8(b). That interval has
  length $\ge\frac Q{2n}\ge4$, so it contains a multiple of 4, and $t_0=\frac{sh}4\le\frac{d_j}{4n}$: no divisibility condition is needed.
- *Small $M$.* If $M<8$, run the proof only for the levels $j\ge2$, inside the $\le2M$ good runs of level 1. Each run is a union of
  $\ge\frac{(1-\rho)Q}2\ge8$ level-2 periods; shrink each run as $C_j$ shrinks $I$, with $\sigma'_j=d_2+\dots+d_j$. Lemma B6 is used for the whole
  $E$ as before. The result is a union of $\le2M\le14$ arcs of total measure $\ge\frac\mu2$, and Corollary A3 finishes. So $M\ge8$ only
  affects constants.
- *No EP approximation.* Earlier drafts of this section went through a lattice version of Lemmas B1–B4, called (ML5), and a
  single-window fine Remez inequality, called (ML4). Lemma B10 makes both unnecessary. It uses the near-recurrence of Lemma B0
  directly, after moving its roots into the unit disc. Single-window constants remain of independent interest for non-periodic
  gap patterns; the numerics are in §3.6.

**Remark B9b (where the gain comes from).**
1. Lattice steps make the finer levels invisible, so one $\kappa$, that of $E$ itself, serves all levels (Lemma B6).
2. A near-recurrence at a small step gives one at a 4 times larger step at cost $8^n$ (Lemma B10). This cost is additive and is
   paid once, because $\kappa$ does not change from level to level.
3. With that step, a two-sided progression through a hole avoids all holes (Lemma B8(b)). Solving for the largest coefficient
   makes the multiplicative cost per level only $1+n(n+1)$.

Random dust lacks 1 and 3 (§3.7).

### 3.6 Supplementary numerics: single-window Remez constants [numerical]

These concern the single-window question of Remark B9a, which Theorem B9 no longer needs, plus the check of Lemma B8.
All scripts are in `code_B/`, single-threaded, with outputs in `remez_ep_output.txt`, `remez_gap_output.txt` and
`jump_check_output.txt`. Each maximizes
$|p(N_0)|$ subject to $|p|\le1$ on the good set, by linear programming over the coefficients with a circumscribed 32-gon, so values are
accurate to the factor $1/\cos(\pi/32)=1.0048$. The frequencies are then searched (random, clustered, Nelder–Mead).

1. *Continuous, endpoint gap $[0,\rho)$ in $[0,1]$, $n\le6$* (`remez_ep.py`). The best value is within the factor 1.0048 of the
   Chebyshev value $T_{n-1}(\frac{1+\rho}{1-\rho})$ in all 10 cases, and local search drifts to clustered frequencies (the polynomial
   limit).
2. *Discrete, $Q=64$, $\rho=\frac1{n+1}$, $n\le6$* (`remez_gap.py`).
   - Endpoint gap: polynomials are again extremal (ratio $\le1.0048$).
   - Centred gap: exponential sums beat polynomials (1.50 vs 1.00 at $n=2$; 5.14 vs 1.26 at $n=6$). The maximizers are "wrapped"
     progressions $\theta_k=k/T$ with $T\approx a+g$, where $a=\frac{(1-\rho)Q}2$ and $g=\rho Q$. That is,
     $p(N)=P(e^{2\pi iN/T})$, which folds both good sides of the window onto one arc of the circle, of normalized length $1-s$
     with $s=\frac g{a+g}\approx\frac{2\rho}{1+\rho}$.
3. *Discrete, $Q=128$, centred gap, $\rho=\frac1{n+1}$* (`remez_gap_large.py`).
   - Best values: 2.95, 4.55, 6.12, 7.26, 8.08 for $n=4,6,8,10,12$, always wrapped progressions.
   - Random frequency sets reach at most 2.5.
   - The increments decrease.
4. *Jump lemma* (`jump_check.py`): with $|p|\le1$ only at the $2n$ nodes $N_0+js$, $0<|j|\le n$, the maximum of $|p(N_0)|/n$ is
   1.004, 1.004, 1.004, 1.002, 0.959 for $n=2,3,5,7,9$. So Lemma B8(a) is attained up to the 32-gon tolerance; at $n=9$ the search
   did not reach the maximum.

*The wrapped family, exactly [proved, classical].* For an arc $A=\{e^{i\varphi}:|\varphi|\le\alpha\}$, the Cayley map $z\mapsto i\frac{1+z}{1-z}$ followed by
$\zeta\mapsto\sqrt{(c+\zeta)/(c-\zeta)}$, $c=\cot\frac\alpha2$, maps $\hat{\mathbb C}\setminus A$ onto the right half-plane, with $-1\mapsto1$ and
$\infty\mapsto e^{-i\alpha/2}$. So the Green function is $g_A(-1)=\log\cot\frac\alpha4$, and Bernstein–Walsh gives $|P(-1)|\le(\cot\frac\alpha4)^{n-1}\sup_A|P|$ for
$\deg P\le n-1$. With $\alpha=\pi(1-s)$ and $s\approx\frac2{n+2}$, this tends to $e^\pi\approx23.1$ as $n\to\infty$. The observed values lie below it
($8.08\le12.4$ at $n=12$). (Passing from the sampled points of $A$ to all of $A$ is not proved here; it costs $1+O(n^2/T)$ heuristically.)

*Reading [heuristic].* With one centred gap of relative size $\frac1{n+1}$ in a *single* period, the sup-norm constant appears to stay
bounded. The extremal configurations are wrapped polynomials, for which the bound tends to $e^\pi$. So a single period seems to
suffice as well; Lemma B8 proves a polynomial bound using three periods. Evidence only; $n\le12$.

### 3.7 Limits of the method, and what remains

- **Random dust [heuristic, standard; method fails].** With holes at independent random positions there is no lattice on which the
  finer levels are invisible. Any $(n+1)$-tuple of spread $\gg d_i$ meets independent holes at every level $\ge i$, so
  $\mu(\bigcap_k(E-s_k))\approx\mu e^{-(L-i)}$, and Lemma B6 fails below the finest scale. Lemma B8(b) fails too: a progression of $2n$
  nodes meets independently placed holes. The random-dust Swiss cheese is now the smallest open case of (ML3).
- **General $E$ [open].** The method uses the product (digit) structure in an essential way: lattices on which the finer levels are
  invisible, and periodic holes. Nothing here gives a gain $\gg\mu/n$ per step for general $E$, so (ML1), (ML2) and $\beta^*<2$ remain open.
- **Progression form, for any $E$ [proved; its use is open].** Let $E$ satisfy $(C_\tau)$, let $K\in\mathbb N$ and $\delta\in(0,1]$, and let
  $F\subset\mathbb T$ be such that, for every $x\in F$, the set $T_x$ of $t\in(0,\tau)$ with $x+iKt\in E$ for all $0<|i|\le n$ has measure $\ge\delta\tau$.
  Then every $f\in L^2_\Lambda$ satisfies
  $$\int_F|f|^2\le\frac{n+1}\delta\Bigl(n+\frac{4(n+1)(2K)^{2n}}\mu\Bigr)\int_E|f|^2 .$$
  *Proof.* For each $t\in(0,\tau)$, Lemma B0(ii) and Lemma B10 (with $t_0=t$; choices measurable in $t$, as for $a(t)$ in §1) give the
  pointwise bound with some $G_t$, $\|G_t\|\le(2K)^n\kappa$, and nodes $x+iKt$, $0<|i|\le n$. Average it over $t\in T_x$ and integrate over
  $x\in F$. For fixed $t$ and $i$, $x\mapsto x+iKt$ is a translation of $\{x\in F:t\in T_x\}$ into $E$. ∎
  So filling $F$ costs $e^{O(n\log K)}/\delta$, with no EP approximation. On $E_{\rm SC}$, real steps give only $\delta\approx e^{-O(n)}$ per level,
  because the finer levels must be avoided; that is why Theorem B9 uses lattice steps. For general $E$ it is open whether such an
  $F\subset\mathbb T\setminus E$ exists with $\mu(F)\ge c\mu(\mu/R)^\alpha$, $K\le(R/\mu)^{O(1)}$ and $\delta\ge e^{-O(\frac R\mu\log\frac R\mu)}$. That would be a gain step of
  the type (ML2), the route to $\beta^*\le1+\alpha$ in constructor_A Proposition 6.1. The difficulty is that $\tau_E$ can be far below the
  hole sizes, and then progressions of length $\le2nK\tau_E$ cannot jump over the holes.
- **N93-type steps on $E_{\rm SC}$ [heuristic; quantifies constructor_A §5.2].** A Corollary-3.5′ step at scale $\tau\le\tau_E\le\frac{d_L}{n+1}$ with
  white intervals of length $M'\tau$ can fill only holes of size $\le M'\tau$, i.e. $\lesssim1+\frac{\log M'}{\log Q}$ levels. So it gains
  $\lesssim\frac\mu n(1+\frac{\log M'}{\log Q})$ at cost $\gtrsim M'^{2n}$, consistent with $n^2\log Q$.

**Main remaining gap.**
- For the periodic Swiss cheese, nothing beyond the audit. Theorem B9 is unconditional (under $4\mid\rho Q$, or $\rho\le\frac1{2(n+1)}$), so
  this family is no longer an obstruction to $\beta^*<2$.
- Beyond it: a mechanism for sets without lattice structure (random dust first), which is what $\beta^*<2$ needs. In the progression
  form above, the question is whether a general $E$ has many points that are centres of many symmetric $2n$-term progressions in
  $E$ with steps $\lesssim K\tau_E$.

## Ledger (constructor B)

Per `targets/ROLES.md`, "[proved]" means a complete proof written here. Nothing below has been through the hostile audit or the
blind reconstruction (`AUDIT.md`).

| # | Claim | Tag | Where |
|---|---|---|---|
| CB1 | Theorem B = (N93-P): $\int_{\mathbb T}\lvert f\rvert^2\le(\frac{A''n^2}{\tau\gamma})^{2n}(\tilde\kappa^2+\kappa^2)$, $A''=5.3\cdot10^6$, from N93 Thm 1.4, Thm 1.5, Lemma 2.1 only | [proved] | §0–§1 |
| CB1r | N93 repairs: arc length at l. 3138–3140 (threshold lowered to $\eta^n$, $\eta=\frac{\pi\delta}{16e}$); typos l. 3313, 3322, 3401, 3474, 3595; measurable choice of $a(t)$ | [proved] (reading) | §1, Remarks |
| CB2 | Theorem A unconditional (shift step Lemma B0 re-proved; the restriction $\mu\le\frac{4R}{4R+1}$ is not needed) | [proved] | §2 |
| CB3 | Corollaries A1–A5 unconditional, with $A''=5.3\cdot10^6$, $A_1=32768A''\le1.8\cdot10^{11}$, $c=\frac1{64R}$ | [proved] | §2.1 |
| CB4 | Periodic Swiss cheese, centred or left-aligned holes: lattice admissibility with one $\kappa$ for all levels (Lemma B6); propagation algebra (Lemma B7); jump lemma: $\lvert p(N_0)\rvert\le n\max_{0<\lvert j\rvert\le n}\lvert p(N_0+js)\rvert$ for $p\in\mathrm{EXP}_n$, and for $\rho\le\frac1{n+1}$ a progression through a hole with step $\rho Q$ (the hole length) avoids all holes (Lemma B8); from a unit near-annihilator at step $t_0$ to a monic one at step $Kt_0$ with loss $(2K)^n$, by root reflection (Lemma B10) | [proved] | §3.2–§3.4 |
| CB5 | (ML4) single-window fine Remez and (ML5) lattice EP approximation, from earlier drafts: not needed for CB6 | [open] (as statements) | §3.5, Remark B9a |
| CB6 | Theorem B9: $\int_{C_L}\lvert f\rvert^2\le(1+n(n+1))^L(1+8\cdot64^n/\mu)\int_E\lvert f\rvert^2$; for $L\le n$, $\log C(E_{\rm SC},\Lambda)=O(\frac R\mu\log\frac R\mu)$ uniformly in $Q$, i.e. (ML3) on the periodic Swiss cheese and exponent 1 on this family (needs $\rho\le\frac1{n+1}$, $4\mid\rho Q$, $M\ge8$; no divisibility if $\rho\le\frac1{2(n+1)}$) | [proved] | §3.5 |
| CB8 | Random-dust Swiss cheese: the method fails (no lattice on which finer levels are invisible); general $E$, (ML1), (ML2), $\beta^*<2$ | [heuristic] (failure); [open] | §3.7 |
| CB9 | Progression form for any $E$ with $(C_\tau)$: if each $x\in F$ has a $\delta$-proportion of $t\in(0,\tau)$ with $x+iKt\in E$ for $0<\lvert i\rvert\le n$, then $\int_F\lvert f\rvert^2\le\frac{n+1}\delta(n+\frac{4(n+1)(2K)^{2n}}\mu)\int_E\lvert f\rvert^2$ for $f\in L^2_\Lambda$; whether general $E$ has large such $F$ (a route to (ML2)) is open | [proved]; use [open] | §3.7 |
| NB1 | Single-window Remez numerics (not needed for Theorem B9). Endpoint gap: polynomial extremal (ratio $\le1.0048$). Centred gap: wrapped polynomials extremal, values 2.95–8.08 for $n=4,\dots,12$ at $\rho=\frac1{n+1}$, below the wrapped Bernstein–Walsh value $(\cot\frac{\pi(1-s)}4)^{n-1}\to e^\pi$ (that formula [proved, classical]). Jump lemma: the bound $n$ is attained up to 1.0048 for $n\le7$ | [numerical] | §3.6, `code_B/` |
