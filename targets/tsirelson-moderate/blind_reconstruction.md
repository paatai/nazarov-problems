# Blind reconstruction (level 1) — target tsirelson-moderate (N077)

**Status (2026-12-08, blind reconstructor, level 1): COMPLETE. Independent proofs written for all four claims: T1 VALID, T2 VALID, T3 VALID,
T4 VALID (holds with constant $1/(16\varepsilon^2)$ instead of $1/(4\varepsilon^2)$, without the hypotheses $|\lambda|M\le1/16$, $\varepsilon\le1/2$). T1 is proved in the
quantitative form $|\log\mathbb Ee^{\lambda X_r}/(\lambda^2V_r/2)-1|\le C_h|\lambda|^{1/16}\log^{3/2}(e/|\lambda|)$ for $r\ge r_*(h)$, $0<|\lambda|\le\lambda_*(h)$. No step is missing.
Comparison with the constructor's written proof not done (forbidden at level 1).**

Reading log. Read: `targets/ROLES.md`, `targets/tsirelson-moderate/blind_statements.md`, `NOTE.md` §§1–5 only (stopped before §6),
`paper/gef-deviations/main.tex` (whole). Not read: `constructor_A.md`, `code_A/`, NOTE §6, `AUDIT.md`, `audit_hostile.md`, any other audit file.
Level 1: only the hypotheses and the claimed statements T1–T4 were used.

## Verdict table (details and a longer version in §6)

| Claim | Verdict | Key idea |
|---|---|---|
| T1 | VALID | one level of Bernstein blocks of side $L=\|\lambda\|^{-1/8}$ with corridors $3\sqrt{\log(1/\|\lambda\|)}$ and regularization $\varepsilon=\|\lambda\|$; blocks decoupled by T4 (error quadratic in $\lambda$); per-block third-order Taylor expansion; corridors and $\log\|\hat F\|\to\psi_\varepsilon(\hat F)$ bounded by Jensen-over-a-lattice-cell estimates that are quadratic in the exponent and extensive in area (cell side $\asymp\sqrt{\log(1/\|s\|)}$); Hölder; small $r$ by direct expansion (§3) |
| T2 | VALID | T1 ⇒ CLT for bounded $t$; T1 ⇒ $t^{-2}\log\mathbb Ee^{\theta tZ_r}\to\theta^2/2$ for $t\to\infty$, then Chernoff + tilting at speed $t^2$; subsequences (§4) |
| T3 | VALID | T1 at fixed small $\lambda$ + an approximate Gärtner–Ellis lemma at speed $r^2$ (§4) |
| T4 | VALID (constant $1/16$ suffices; hypotheses $\|\lambda\|M\le1/16$, $\varepsilon\le1/2$ unnecessary) | complex Gaussian interpolation between the covariance and its block-diagonal part; $\|\partial\psi_\varepsilon\|_\infty=1/(4\varepsilon)$; Riemann sums (§1) |

---

## 0. Conventions, cited facts, absolute constants

### 0.1 Notation
$h\in C^2_0(\mathbb C)$ real, $h\not\equiv0$. Fix $R_0\ge1$ with $\operatorname{supp}h\subset D(0,R_0)$; $G:=\|\Delta h\|_\infty>0$;
$g_r(z):=\Delta h(z/r)$, so $|g_r|\le G$, $\operatorname{supp}g_r\subset D_r:=D(0,R_0r)$, $\int g_r\,dm=0$, $\int g_r^2\,dm=r^2\|\Delta h\|_2^2$.
$a:=\sigma_X\|\Delta h\|_2>0$, so $Z_r=X_r/(ar)$. $\zeta$ is a standard complex Gaussian and $\mathsf X:=|\zeta|^2\sim\mathrm{Exp}(1)$.
$\bar u(z)=\log|\hat F(z)|+\gamma/2$; $X_r=\int g_r\bar u\,dm$ (paper Lemma `lem:identity`); $V_r=\operatorname{Var}X_r$.
For a Borel set $S$ and $\rho>0$: $S^{+\rho}:=\{z:\operatorname{dist}(z,S)<\rho\}$.

Regularization. For $\varepsilon>0$:
$\psi_\varepsilon(v)=\tfrac12\log(|v|^2+\varepsilon^2)$, $d_\varepsilon(v):=\psi_\varepsilon(v)-\log|v|=\tfrac12\log(1+\varepsilon^2/|v|^2)\ge0$,
$c(\varepsilon):=\mathbb E\,d_\varepsilon(\zeta)$,
$\bar u_\varepsilon(z):=\psi_\varepsilon(\hat F(z))+\gamma/2-c(\varepsilon)$, $\tilde d_\varepsilon(z):=d_\varepsilon(\hat F(z))-c(\varepsilon)$.
Thus $\bar u_\varepsilon=\bar u+\tilde d_\varepsilon$ and $\mathbb E\bar u_\varepsilon(z)=\mathbb E\tilde d_\varepsilon(z)=0$ for every $z$.
Convention $\varepsilon=0$: $\bar u_0=\bar u$, $\tilde d_0=0$, $c(0)=0$.
Since $\int g_r=0$, adding constants to the field does not change $\int g_r(\cdot)$; in particular
$\int g_r(\psi_\varepsilon(\hat F)+\gamma/2)\,dm=\int g_r\bar u_\varepsilon\,dm$.

The variance asymptotics $V_r=(\sigma_X^2+o(1))\|\Delta h\|_2^2r^2$ is part of the given notation (task file; ICM (1.1), Forrester–Honner).
Fix $r_*=r_*(h)\ge1$ with $V_r\ge\frac12a^2r^2$ for $r\ge r_*$.

### 0.2 Facts cited from `paper/gef-deviations/main.tex` (hypotheses checked)
- **(P1)** [Lemma `lem:gef`(a) and §2.2] A.s. $F\not\equiv0$ and $\hat F$ is continuous; for distinct $z_1,\dots,z_N$ the vector $(\hat F(z_j))_j$
  is centred circular Gaussian with covariance $(K(z_j,z_l))_{j,l}$, $K(z,z)=1$, $|K(z,w)|=e^{-|z-w|^2/2}$;
  $\mathbb E|\hat F(z)|^\theta=\Gamma(1+\theta/2)$ for $\theta>-2$; $\mathbb E\log|\hat F(z)|=-\gamma/2$.
- **(P2)** [Lemma `lem:identity`] $X_r=\int g_r\bar u\,dm$ a.s., $\mathbb E|X_r|<\infty$, $\mathbb EX_r=0$.
- **(P3)** [Lemma `lem:phi`] $\phi(x):=\log\Gamma(1+x)+\gamma x$ satisfies $0\le\phi(x)\le\zeta(2)x^2$ for $|x|\le\frac12$.
- **(P4)** [Lemma `lem:gram`(a); Gershgorin, valid for every lattice step] For every $\ell>0$, $y\in\mathbb C$ and distinct
  $z_1,\dots,z_N\in y+\ell\mathbb Z^2$, all eigenvalues of $(K(z_j,z_l))$ lie in $[1-\varepsilon_\ell,1+\varepsilon_\ell]$,
  $\varepsilon_\ell=\vartheta(\ell^2/2)^2-1$; $\ell\mapsto\varepsilon_\ell$ is decreasing; for $\ell\ge3$: $\varepsilon_\ell\le4.05e^{-\ell^2/2}$ and $\varepsilon_\ell\le\varepsilon_3\le0.045$.
- **(P5)** [Lemma `lem:onepoint`(c), Kolmogorov–Rozanov] If $(U,V)$ is a centred circular Gaussian pair with $\mathbb E|U|^2=\mathbb E|V|^2=1$ and
  $\mathbb EU\bar V=c$, then $|\operatorname{Cov}(f(U),g(V))|\le|c|\sqrt{\operatorname{Var}f(U)\operatorname{Var}g(V)}$ for Borel $f,g$ with $f(U),g(V)\in L^2$.
  (For $c$ of modulus 1 this is Cauchy–Schwarz.)
- **(P6)** $\operatorname{Var}\log|\zeta|=\frac14\operatorname{Var}\log\mathsf X=\frac{\zeta(2)}4=\frac{\pi^2}{24}$ (used in the paper's proof of Prop. `prop:tilt`(iii)).

Nothing else from the paper is used (in particular not the Seip–Wallstén theorem, not Theorems 1.1–1.3). No cumulant bounds, no result of
Tsirelson, and not the exact kernel $\frac14\mathrm{Li}_2$ are used; covariances are controlled only through (P5).

### 0.3 Absolute constants (finiteness is elementary; values from `code_blind/constants.py`, quadrature at 25–30 digits, cross-checked by Monte Carlo)
- **(K1)** $c(\varepsilon)=\frac12\big(\log\varepsilon^2+e^{\varepsilon^2}E_1(\varepsilon^2)+\gamma\big)$ is increasing in $\varepsilon$ and $c(\frac12)=0.265903\ldots<\frac\gamma2=0.288607\ldots$.
- **(K2)** $m_2(\varepsilon):=\mathbb E\big[d_\varepsilon(\zeta)^2(1+\varepsilon^2/\mathsf X)^{1/2}\big]\le C_2\varepsilon^2$ for all $\varepsilon>0$, where
  $C_2:=\frac14\int_0^\infty\log^2(1+\frac1y)(1+\frac1y)^{1/2}dy=4.57100\ldots$
  (drop $e^{-x}\le1$ in $m_2(\varepsilon)=\int_0^\infty e^{-x}\frac14\log^2(1+\frac{\varepsilon^2}x)(1+\frac{\varepsilon^2}x)^{1/2}dx$ and substitute $x=\varepsilon^2y$;
  the $y$-integral converges: $\sim y^{-2}$ at $\infty$, $\sim y^{-1/2}\log^2(1/y)$ at $0$). $m_2$ is increasing in $\varepsilon$, and
  $\operatorname{Var}d_\varepsilon(\zeta)\le\mathbb E d_\varepsilon(\zeta)^2\le m_2(\varepsilon)\le C_2\varepsilon^2$.
- **(K3)** $e_1:=\sup\{\mathbb E e^{\beta\bar u_\varepsilon(z)}:|\beta|\le1,\ 0\le\varepsilon\le\frac12\}\le2$. Proof: $\mathbb Ee^{\beta\bar u_\varepsilon}=e^{\beta(\gamma/2-c(\varepsilon))}\mathbb E(\mathsf X+\varepsilon^2)^{\beta/2}$.
  For $\beta\in[0,1]$: $\mathbb E(\mathsf X+\varepsilon^2)^{\beta/2}\le(1+\varepsilon^2)^{\beta/2}\le1.12$ (Jensen) and $e^{\beta(\gamma/2-c)}\le e^{\gamma/2}\le1.34$.
  For $\beta\in[-1,0)$: $(\mathsf X+\varepsilon^2)^{\beta/2}\le\mathsf X^{\beta/2}$, $\mathbb E\mathsf X^{\beta/2}=\Gamma(1+\beta/2)\le\sqrt\pi$, and $e^{\beta(\gamma/2-c(\varepsilon))}\le1$ by (K1).
  (Numerically $e_1=1.3281$, attained at $\varepsilon=0,\beta=-1$.)
- **(K4)** $\mu_6:=\sup_{0\le\varepsilon\le1/2}\mathbb E|\bar u_\varepsilon(z)|^6\le501$, by Minkowski: $\|\bar u_\varepsilon\|_6\le\|\bar u\|_6+\|d_{1/2}(\zeta)\|_6+c(\frac12)$
  ($\|\bar u\|_6=6.3574^{1/6}$ from the cumulants of $\log\mathsf X$; $\|d_{1/2}(\zeta)\|_6=1.191$; $d_\varepsilon\le d_{1/2}$). (Numerically the sup is $6.357$, at $\varepsilon=0$.)
- $C_*:=\frac43\sqrt{e_1\mu_6}\le42.3$.

### 0.4 Elementary lemmas

**Lemma 0.1 (density comparison).** Let $V$ be a centred circular Gaussian vector in $\mathbb C^N$ with covariance $\Sigma$, $\Sigma_{jj}=1$,
eigenvalues in $[\nu_-,\nu_+]$, $0<\nu_-\le1\le\nu_+$. For Borel $w_j:\mathbb C\to[0,\infty]$:
$\mathbb E\prod_jw_j(V_j)\le(\nu_+/\nu_-)^N\prod_j\mathbb Ew_j(\sqrt{\nu_+}\zeta)$.

*Proof.* The density $\pi^{-N}(\det\Sigma)^{-1}e^{-v^*\Sigma^{-1}v}$ is at most $\pi^{-N}\nu_-^{-N}e^{-|v|^2/\nu_+}=(\nu_+/\nu_-)^N\prod_j(\pi\nu_+)^{-1}e^{-|v_j|^2/\nu_+}$,
and $(\pi\nu_+)^{-1}e^{-|v|^2/\nu_+}$ is the density of $\sqrt{\nu_+}\zeta$. (This is the paper's Lemma `lem:density` for general non-negative $w_j$.) ∎

**Lemma 0.2 (Jensen over a lattice cell; paper Lemma `lem:jensen` for a general weight).** Let $\ell>0$, $Q_\ell=[0,\ell)^2$, let $b$ be a bounded
Borel function vanishing outside a bounded set, and let $\Theta(z)=\theta(\hat F(z))$ with $\theta:\mathbb C\to[-\infty,\infty]$ Borel, finite on
$\mathbb C\setminus\{0\}$, and $\int|b||\Theta|\,dm<\infty$ a.s. For $y\in Q_\ell$ put $S_b(y)=\sum_{k\in\mathbb Z^2}b(y+\ell k)\Theta(y+\ell k)$ (finite sum).
Then for every $s\in\mathbb R$: $\mathbb E\exp(s\int b\Theta\,dm)\le\sup_{y\in Q_\ell}\mathbb E\exp(s\ell^2S_b(y))$.

*Proof.* A.s. the zero set is countable, so for a.e. $y$ no point of $y+\ell\mathbb Z^2$ is a zero and $S_b(y)$ is finite. By Fubini,
$\int b\Theta=\sum_k\int_{Q_\ell}b(y+\ell k)\Theta(y+\ell k)\,dm(y)=\int_{Q_\ell}S_b\,dm$. Jensen's inequality for the probability measure $\ell^{-2}m|_{Q_\ell}$
gives $e^{s\int b\Theta}\le\ell^{-2}\int_{Q_\ell}e^{s\ell^2S_b(y)}dm(y)$; take expectations (Tonelli; joint measurability as in the paper). ∎

Applicable to $\theta=\log|\cdot|+\gamma/2$ ($\Theta=\bar u$) and to $\theta=d_\varepsilon-c(\varepsilon)$ ($\Theta=\tilde d_\varepsilon$): $|\tilde d_\varepsilon|\le|\log|\hat F||+\frac12\log(1+\varepsilon^2)+c(\varepsilon)$ and $\log|\hat F|\in L^1_{\rm loc}$ a.s.

**Lemma 0.3 (one-site bound for the regularization).** For $0<\varepsilon\le\frac12$, $\nu\in[1,2]$, $|\beta|\le1$:
$\log\mathbb E\exp\big(\beta\,(d_\varepsilon(\sqrt\nu\zeta)-c(\varepsilon))\big)\le\frac12|\beta|\log\nu+\frac12\beta^2C_2\varepsilon^2$.

*Proof.* $d_\varepsilon(\sqrt\nu\zeta)=d_{\varepsilon'}(\zeta)=:D'\ge0$ with $\varepsilon'=\varepsilon/\sqrt\nu\le\varepsilon$. From $e^x\le1+x+\frac12x^2e^{|x|}$ and
$e^{|\beta|D'}\le e^{D'}=(1+\varepsilon'^2/\mathsf X)^{1/2}$: $\mathbb Ee^{\beta D'}\le1+\beta c(\varepsilon')+\frac12\beta^2m_2(\varepsilon')\le1+\beta c(\varepsilon')+\frac12\beta^2C_2\varepsilon^2$,
so $\log\mathbb Ee^{\beta D'}\le\beta c(\varepsilon')+\frac12\beta^2C_2\varepsilon^2$. Finally $0\le c(\varepsilon)-c(\varepsilon')\le\frac12\log\nu$, because
$0\le\log(1+\varepsilon^2/\mathsf X)-\log(1+\varepsilon'^2/\mathsf X)=\log\frac{\nu(\mathsf X+\varepsilon^2)}{\nu\mathsf X+\varepsilon^2}\le\log\nu$. ∎

**Lemma 0.4 (covariances).** Let $k_\varepsilon(z,w):=\operatorname{Cov}(\bar u_\varepsilon(z),\bar u_\varepsilon(w))$, $k:=k_0$. For $0\le\varepsilon\le\frac12$:
(a) $|k_\varepsilon(z,w)|\le3e^{-|z-w|^2/2}$ and $|k(z,w)|\le\frac{\pi^2}{24}e^{-|z-w|^2/2}$; (b) $|k_\varepsilon(z,w)-k(z,w)|\le5.1\,\varepsilon\,e^{-|z-w|^2/2}$.

*Proof.* By (P1) $(\hat F(z),\hat F(w))$ is a centred circular Gaussian pair with unit variances and $|\mathbb E\hat F(z)\overline{\hat F(w)}|=e^{-|z-w|^2/2}$; apply (P5).
$\operatorname{sd}\psi_\varepsilon(\zeta)\le\operatorname{sd}\log|\zeta|+\operatorname{sd}d_\varepsilon(\zeta)\le0.6413+\sqrt{C_2}\,\varepsilon\le1.71$ (P6, K2), and $1.71^2\le3$: (a).
$k_\varepsilon-k=\operatorname{Cov}(\tilde d_\varepsilon(z),\bar u(w))+\operatorname{Cov}(\bar u(z),\tilde d_\varepsilon(w))+\operatorname{Cov}(\tilde d_\varepsilon(z),\tilde d_\varepsilon(w))$, each bounded by (P5):
$|k_\varepsilon-k|\le e^{-|z-w|^2/2}(2\cdot0.6413\sqrt{C_2}\,\varepsilon+C_2\varepsilon^2)\le e^{-|z-w|^2/2}\varepsilon(2.742+2.286)$: (b). ∎

**Lemma 0.5 (cgf of one region to third order).** Let $Q$ be Borel, $0<m(Q)<\infty$, $f$ Borel on $Q$ with $|f|\le G$, $0\le\varepsilon\le\frac12$,
$Y:=\int_Qf\bar u_\varepsilon\,dm$, $M:=G\,m(Q)$. Then $\mathbb EY=0$ and for $|\mu|\le1/(2M)$:
$\big|\log\mathbb Ee^{\mu Y}-\frac12\mu^2\operatorname{Var}Y\big|\le C_*|\mu|^3M^3$.

*Proof.* $\mathbb EY=0$ by Fubini. By Jensen for $m|_Q/m(Q)$, $e^{sY}\le m(Q)^{-1}\int_Q\exp(s\,m(Q)f\bar u_\varepsilon)dm$, and $\mathbb Ee^{\beta\bar u_\varepsilon}<\infty$
for $\beta>-2$ (P1) (for $\varepsilon>0$ for all $\beta$); so $\Lambda(s):=\log\mathbb Ee^{sY}$ is finite and real-analytic for $|s|<2/M$, with
$\Lambda(0)=\Lambda'(0)=0$, $\Lambda''(0)=\operatorname{Var}Y$, $\Lambda'''(s)=\mathbb E_s[(Y-\mathbb E_sY)^3]$, $\mathbb E_s[\cdot]=\mathbb E[\cdot\,e^{sY}]/\mathbb Ee^{sY}$.
For $|s|\le1/(2M)$: $|\Lambda'''(s)|\le4(\mathbb E_s|Y|^3+|\mathbb E_sY|^3)\le8\mathbb E_s|Y|^3\le8\mathbb E[e^{sY}|Y|^3]$ (as $\mathbb Ee^{sY}\ge e^{s\mathbb EY}=1$)
$\le8(\mathbb Ee^{2sY})^{1/2}(\mathbb EY^6)^{1/2}$. The Jensen bound with $|2s\,m(Q)f|\le1$ and (K3) give $\mathbb Ee^{2sY}\le e_1$; Hölder
$|Y|^6\le(\int_Q|f|)^5\int_Q|f||\bar u_\varepsilon|^6$ and (K4) give $\mathbb EY^6\le M^6\mu_6$. Taylor's formula with remainder
$|\Lambda(\mu)-\frac12\mu^2\Lambda''(0)|\le\frac{|\mu|^3}6\sup_{|s|\le|\mu|}|\Lambda'''(s)|\le\frac{8}{6}\sqrt{e_1\mu_6}\,M^3|\mu|^3$. ∎

---

## 1. Claim T4 (decoupling inequality) — VALID, with constant $1/(16\varepsilon^2)$

**Theorem T4′.** Let $Q'_1,\dots,Q'_n$ be pairwise disjoint closed squares, $f_k:Q'_k\to\mathbb R$ continuous with $|f_k|\le M$, $\varepsilon>0$, $\lambda\in\mathbb R$,
$Y_k=\int_{Q'_k}f_k(\psi_\varepsilon(\hat F)+\gamma/2)\,dm$. Then all exponential moments below are finite and
$$\Big|\log\mathbb Ee^{\lambda\sum_kY_k}-\sum_k\log\mathbb Ee^{\lambda Y_k}\Big|\le\frac{\lambda^2M^2}{16\varepsilon^2}\sum_{k\ne k'}\int_{Q'_k}\int_{Q'_{k'}}e^{-|z-w|^2/2}\,dm(w)\,dm(z).$$
Since $1/16<1/4$, this implies T4 (whose extra hypotheses $0<\varepsilon\le\frac12$, $|\lambda|M\le\frac1{16}$ are not needed).

**Lemma 1.1 (complex Gaussian interpolation).** Let $U,U'$ be independent centred circular Gaussian vectors in $\mathbb C^N$ ($\mathbb EUU^T=0$) with
covariances $C=\mathbb EUU^*$, $C'=\mathbb EU'U'^*$, and $V_t=\sqrt t\,U+\sqrt{1-t}\,U'$. Let $\Phi:\mathbb C^N\to\mathbb R$ be $C^2$ in the $2N$ real
variables, with $\Phi$ and its partial derivatives of order $\le2$ bounded by $A(1+|v|)^m$. Then $t\mapsto\mathbb E\Phi(V_t)$ is continuous on $[0,1]$,
$C^1$ on $(0,1)$, and
$$\frac{d}{dt}\mathbb E\Phi(V_t)=\sum_{j,l=1}^N(C_{jl}-C'_{jl})\,\mathbb E\big[\partial_j\bar\partial_l\Phi(V_t)\big],\qquad\partial_j=\tfrac12(\partial_{x_j}-i\partial_{y_j}),\ \bar\partial_l=\tfrac12(\partial_{x_l}+i\partial_{y_l}).$$

*Proof.* Continuity: dominated convergence ($|\Phi(V_t)|\le A(1+|U|+|U'|)^m$). On $[\delta,1-\delta]$ differentiate under $\mathbb E$ (domination by a
polynomial in $|U|,|U'|$): with $\xi=(\operatorname{Re}U,\operatorname{Im}U)\in\mathbb R^{2N}$ (covariance $\Sigma$) and $\xi'$ likewise ($\Sigma'$),
$\frac d{dt}\mathbb E\Phi(V_t)=\mathbb E[\nabla\Phi(V_t)\cdot(\frac{\xi}{2\sqrt t}-\frac{\xi'}{2\sqrt{1-t}})]$. Gaussian integration by parts,
$\mathbb E[\xi_\alpha H(\xi)]=\sum_\beta\Sigma_{\alpha\beta}\mathbb E\,\partial_\beta H(\xi)$ (valid for degenerate $\Sigma$: write $\xi=A\eta$, $\eta$ standard), applied
conditionally on $\xi'$ to $H=\partial_\alpha\Phi(\sqrt t\,\cdot+\sqrt{1-t}\,\xi')$ and symmetrically, gives
$\frac d{dt}\mathbb E\Phi(V_t)=\frac12\sum_{\alpha,\beta}(\Sigma-\Sigma')_{\alpha\beta}\mathbb E\,\partial_\alpha\partial_\beta\Phi(V_t)$.
Circularity ($\mathbb EUU^T=0$) means $\mathbb E X_jX_l=\mathbb EY_jY_l=\frac12\operatorname{Re}C_{jl}$, $\mathbb EY_jX_l=-\mathbb EX_jY_l=\frac12\operatorname{Im}C_{jl}$
($U=X+iY$). Writing $D:=C-C'=R+iI$ ($R$ real symmetric, $I$ real antisymmetric), the real formula equals
$\frac14\sum_{jl}R_{jl}(\partial_{x_j}\partial_{x_l}+\partial_{y_j}\partial_{y_l})\Phi-\frac14\sum_{jl}I_{jl}(\partial_{x_j}\partial_{y_l}-\partial_{y_j}\partial_{x_l})\Phi$,
and expanding $\sum_{jl}D_{jl}\partial_j\bar\partial_l=\frac14\sum_{jl}(R+iI)_{jl}[S_{jl}+iA_{jl}]$ with $S_{jl}=\partial_{x_j}\partial_{x_l}+\partial_{y_j}\partial_{y_l}$
(symmetric) and $A_{jl}=\partial_{x_j}\partial_{y_l}-\partial_{y_j}\partial_{x_l}$ (antisymmetric) gives the same expression (the cross terms $RA$, $IS$ vanish by
(anti)symmetry). ∎

(Checks: $\Phi=|v_1|^2|v_2|^2$, $C_{12}(t)=tc$: $\mathbb E\Phi=1+t^2|c|^2$, and the formula gives $c\cdot t\bar c+\bar c\cdot tc=2t|c|^2$.)

*Proof of T4′.* **Integrability.** $|\psi_\varepsilon(v)|\le\kappa_\varepsilon+\frac12\log(1+|v|^2)$ with $\kappa_\varepsilon:=|\log\varepsilon|+\frac12\log(1+\varepsilon^2)$, so
$\mathbb E e^{c|\psi_\varepsilon(\xi)|}\le e^{c\kappa_\varepsilon}\mathbb E(1+|\xi|^2)^{c/2}<\infty$ for every $c>0$ and every standard complex Gaussian $\xi$.
By Jensen over $\bigcup Q'_k$ (total area $W$), $\mathbb E e^{c\sum_k|Y_k|}\le\mathbb E\exp(cMW(|\psi_\varepsilon(\zeta)|+\gamma/2))<\infty$.

**Discretization.** For $m\in\mathbb N$ cut each $Q'_k$ into $m^2$ congruent subsquares with centres $z_{k,j}$ and area $w_k=m(Q'_k)/m^2$; put
$a_{k,j}=f_k(z_{k,j})w_k$ ($|a_{k,j}|\le Mw_k$) and $Y_k^{(m)}=\sum_ja_{k,j}(\psi_\varepsilon(\hat F(z_{k,j}))+\gamma/2)$. A.s. $z\mapsto f_k(z)(\psi_\varepsilon(\hat F(z))+\gamma/2)$
is continuous on the compact $Q'_k$, so $Y_k^{(m)}\to Y_k$ a.s. (Riemann sums). By the same Jensen argument
$\sup_m\mathbb E\exp(2|\lambda|\sum_k|Y_k^{(m)}|)\le\mathbb E\exp(2|\lambda|MW(|\psi_\varepsilon(\zeta)|+\gamma/2))<\infty$, so $e^{\lambda\sum_kY_k^{(m)}}$ and each
$e^{\lambda Y_k^{(m)}}$ are bounded in $L^2$, hence uniformly integrable, and their expectations converge. Also
$\sum_{k\ne k'}\sum_{j,j'}w_kw_{k'}e^{-|z_{k,j}-z_{k',j'}|^2/2}\to\sum_{k\ne k'}\int_{Q'_k}\int_{Q'_{k'}}e^{-|z-w|^2/2}$. So it suffices to prove, for each $m$,
$$\Big|\log\mathbb Ee^{\lambda\sum_kY^{(m)}_k}-\sum_k\log\mathbb Ee^{\lambda Y^{(m)}_k}\Big|\le\frac{\lambda^2}{16\varepsilon^2}\sum_{k\ne k'}\sum_{j,j'}|a_{k,j}||a_{k',j'}|\,|K(z_{k,j},z_{k',j'})|.\tag{1.1}$$

**Interpolation.** Index the (distinct) points by $\alpha=(k,j)$, write $k(\alpha)=k$. Let $U=(\hat F(z_\alpha))_\alpha$: centred circular Gaussian,
$C_{\alpha\beta}=K(z_\alpha,z_\beta)$ (P1). Let $U^{(1)},\dots,U^{(n)}$ be independent copies of $U$, independent of $U$, and $U'_\alpha:=U^{(k(\alpha))}_\alpha$; then
$U'$ is centred circular Gaussian with $C'_{\alpha\beta}=C_{\alpha\beta}\mathbf 1[k(\alpha)=k(\beta)]$, its blocks are independent, and each block has the law of the
corresponding block of $U$. Let $\Phi(v)=\exp(\lambda\sum_\alpha a_\alpha(\psi_\varepsilon(v_\alpha)+\gamma/2))$. $\psi_\varepsilon$ is $C^\infty$ with bounded derivatives of
orders 1 and 2 ($|\partial\psi_\varepsilon|=\frac{|v|}{2(|v|^2+\varepsilon^2)}\le\frac1{4\varepsilon}$ by $|v|^2+\varepsilon^2\ge2\varepsilon|v|$; $\partial\bar\partial\psi_\varepsilon=\frac{\varepsilon^2}{2(|v|^2+\varepsilon^2)^2}$,
$|\partial\partial\psi_\varepsilon|=\frac{|v|^2}{2(|v|^2+\varepsilon^2)^2}$), and $\Phi\le\prod_\alpha e^{|\lambda||a_\alpha|(\kappa_\varepsilon+\gamma/2)}(1+|v_\alpha|^2)^{|\lambda||a_\alpha|/2}$;
so $\Phi$ satisfies the growth hypothesis of Lemma 1.1. For $\alpha\ne\beta$, $\partial_\alpha\bar\partial_\beta\Phi=\lambda^2a_\alpha a_\beta\,\partial\psi_\varepsilon(v_\alpha)\,\bar\partial\psi_\varepsilon(v_\beta)\,\Phi$.
Since $C-C'$ vanishes on pairs in the same block, Lemma 1.1 gives for $t\in(0,1)$
$$\Big|\frac d{dt}\mathbb E\Phi(V_t)\Big|=\Big|\sum_{k(\alpha)\ne k(\beta)}C_{\alpha\beta}\lambda^2a_\alpha a_\beta\,\mathbb E\big[\partial\psi_\varepsilon(V_{t,\alpha})\bar\partial\psi_\varepsilon(V_{t,\beta})\Phi(V_t)\big]\Big|
\le\frac{\lambda^2}{16\varepsilon^2}\sum_{k(\alpha)\ne k(\beta)}|a_\alpha||a_\beta||C_{\alpha\beta}|\cdot\mathbb E\Phi(V_t).$$
As $\mathbb E\Phi(V_t)>0$ is continuous on $[0,1]$ and $C^1$ on $(0,1)$, integrating $\frac d{dt}\log\mathbb E\Phi(V_t)$ over $[\delta,1-\delta]$ and letting $\delta\to0$
gives $|\log\mathbb E\Phi(V_1)-\log\mathbb E\Phi(V_0)|\le$ RHS of (1.1). Finally $\mathbb E\Phi(V_1)=\mathbb E\Phi(U)=\mathbb Ee^{\lambda\sum_kY_k^{(m)}}$ and, by block independence,
$\mathbb E\Phi(V_0)=\mathbb E\Phi(U')=\prod_k\mathbb Ee^{\lambda Y_k^{(m)}}$. ∎

**Remarks on T4.** (i) Only expectations of smooth functionals of finite Gaussian vectors are compared; no absolute continuity between the
block-independent and the true law is needed (NOTE §5: those laws are mutually singular). (ii) The error is quadratic in $\lambda$, which is what
makes a single level of blocks sufficient in T1. (iii) For the unregularized $\log|v|$ the gradient $1/(2|v|)$ is unbounded and the same computation
would require tilted negative moments $\mathbb E^\Phi[|\hat F(z)|^{-1}|\hat F(w)|^{-1}]$ (the false route of NOTE §5); the regularization avoids this, and
its cost $\log|\hat F|\to\psi_\varepsilon(\hat F)$ is paid separately (Prop. 2.2). (iv) Numerical sanity check (evidence only): in the two-point model
(§5) the ratio of the left side of (1.1) to the right side with constant $1/16$ is at most $0.24$ on a grid of parameters.

---

## 2. A-priori exponential-moment bounds: quadratic in $s$, extensive in area

The zeros of $F$ (the singularities of $\log|\hat F|$ and of $d_\varepsilon(\hat F)$) are never handled pointwise. Lemma 0.2 (Jensen over a lattice
cell) reduces everything to finitely many values of $\hat F$ on a translated lattice $y+\ell\mathbb Z^2$, Lemma 0.1 with (P4) compares them with
independent Gaussians, and the singularity then enters only through one-site moments $\mathbb E|\zeta|^{\beta}$ ($|\beta|\le1$, finite since $\beta>-2$)
and $\mathbb E(1+\varepsilon^2/|\zeta|^2)^{\beta/2}$ ($|\beta|\le1$, finite since $\beta<2$). The cell side $\ell$ is chosen depending on $s$ so that the
price of the comparison, $N\log\frac{\nu_+}{\nu_-}\approx2N\varepsilon_\ell$, is itself $O(s^2)$; this is what makes the bounds quadratic in $s$.

**Proposition 2.1 (unregularized field).** Let $b$ be Borel, $|b|\le G$, $b=0$ outside a bounded Borel set $S$. Let $0<|s|<1$,
$\ell=\ell_A(s):=\max\{3,\,2\sqrt{\log(1/|s|)}\}$, and assume $|s|\ell^2G\le1$. Then
$$\log\mathbb E\exp\Big(s\int b\,\bar u\,dm\Big)\le s^2\,m(S^{+\ell})\,\big(1.2+0.42\,G^2\ell^2\big).$$

*Proof.* By Lemma 0.2 it suffices to bound $\mathbb E\exp(s\ell^2S_b(y))$ for fixed $y$. Let $K_y=\{k:b(y+\ell k)\ne0\}$, $N=|K_y|$, $z_k=y+\ell k\in S$.
The squares $z_k+[-\frac\ell2,\frac\ell2)^2$, $k\in K_y$, are disjoint and lie in $S^{+\ell}$, so $N\le m(S^{+\ell})/\ell^2$. Put $\beta_k=s\ell^2b(z_k)\in[-1,1]$; then
$e^{s\ell^2S_b(y)}=\prod_{k\in K_y}|\hat F(z_k)|^{\beta_k}e^{\gamma\beta_k/2}$. By (P1), (P4), Lemma 0.1 applies with $\nu_\pm=1\pm\varepsilon_\ell$, and
$\mathbb E|\sqrt{\nu_+}\zeta|^{\beta}e^{\gamma\beta/2}=\nu_+^{\beta/2}e^{\phi(\beta/2)}$. Using $\log\frac{1+\varepsilon}{1-\varepsilon}\le\frac{2\varepsilon}{1-\varepsilon}\le2.1\varepsilon$ ($\varepsilon\le0.045$),
$\log\nu_+\le\varepsilon_\ell$ and (P3):
$$\log\mathbb Ee^{s\ell^2S_b(y)}\le N\big[2.1\varepsilon_\ell+\tfrac12\varepsilon_\ell+\tfrac{\zeta(2)}4s^2\ell^4G^2\big].$$
Since $\ell^2\ge4\log(1/|s|)$, $e^{-\ell^2/2}\le s^2$, so $\varepsilon_\ell\le4.05s^2$ (P4). Hence the left side is at most
$\frac{m(S^{+\ell})}{\ell^2}\big[10.53s^2+0.4113s^2\ell^4G^2\big]=s^2m(S^{+\ell})\big[\frac{10.53}{\ell^2}+0.4113\,G^2\ell^2\big]$, and $\ell^2\ge9$. ∎

**Proposition 2.2 (regularization error).** Let $b,S,G$ be as above, $0<\varepsilon\le\frac12$, $0<\tau\le1$, $0<|s|<1$,
$\ell=\ell_B(s,\tau):=\max\{3,\sqrt{2\log(1/(\tau s^2))}\}$, and assume $|s|\ell^2G\le1$. Then
$$\log\mathbb E\exp\Big(s\int b\,\tilde d_\varepsilon\,dm\Big)\le s^2\,m(S^{+\ell})\Big(\frac{10.6\,\tau}{\ell^2}+\frac{C_2}2\,G^2\ell^2\varepsilon^2\Big).$$

*Proof.* Lemma 0.2 with $\Theta=\tilde d_\varepsilon$; fix $y$, with $K_y,N,z_k,\beta_k$ as before. $e^{s\ell^2S_b(y)}=\prod_kw_k(\hat F(z_k))$ with
$w_k(v)=\exp(\beta_k(d_\varepsilon(v)-c(\varepsilon)))\in[0,\infty]$. Lemma 0.1 and Lemma 0.3 (with $\nu=\nu_+\le1.045$, $|\beta_k|\le1$):
$\log\mathbb Ee^{s\ell^2S_b(y)}\le N\big[2.1\varepsilon_\ell+\frac12\varepsilon_\ell+\frac12s^2\ell^4G^2C_2\varepsilon^2\big]$. Now $\varepsilon_\ell\le4.05e^{-\ell^2/2}\le4.05\tau s^2$ and
$N\le m(S^{+\ell})/\ell^2$. ∎

*Remark.* Both bounds carry the factor $\ell^2\asymp\log(1/|s|)$ (the "right order, wrong constant" loss of NOTE §5, last bullet). It is harmless
below because Prop. 2.1 is applied only to the corridors (relative area $O((w+\ell)/L)$) and Prop. 2.2 only with prefactor $\tau+\ell^2\varepsilon^2$.

---

## 3. Claim T1 — VALID (quantitative form)

**Theorem T1′.** There are $\lambda_*=\lambda_*(h)\in(0,e^{-1}]$ and $C_h<\infty$ such that for all $r\ge r_*$ (§0.1) and all real $\lambda$ with $0<|\lambda|\le\lambda_*$,
$$\Big|\frac{\log\mathbb Ee^{\lambda X_r}}{\lambda^2V_r/2}-1\Big|\le C_h\,|\lambda|^{1/16}\log^{3/2}(e/|\lambda|).$$
Hence T1 holds with $r_1:=r_*$ (independent of $\eta$) and any $\lambda_1\le\lambda_*$ with $\sup_{0<x\le\lambda_1}C_hx^{1/16}\log^{3/2}(e/x)\le\eta$.
(The equivalent limit form follows since $V_r/r^2\to\sigma_X^2\|\Delta h\|_2^2$.)

Throughout, $\mathrm{Lg}:=\log(1/|\lambda|)\ge1$, and
$$L:=|\lambda|^{-1/8},\quad w:=3\sqrt{\mathrm{Lg}},\quad\varepsilon:=|\lambda|,\quad\tau:=|\lambda|,\quad q:=|\lambda|^{-1/16},\quad p:=\frac q{q-1},\quad\bar\ell:=3+\sqrt{6\,\mathrm{Lg}}.$$
$\lambda_*$ is chosen (depending only on $G$) so small that for $0<|\lambda|\le\lambda_*$:
(C1) $q\ge2$ (so $1<p\le2$, $q/p=q-1\ge1$, $p-1=\frac1{q-1}\le2|\lambda|^{1/16}$); (C2) $w+2\bar\ell\le L$; (C3) $2|\lambda|^{15/16}\bar\ell^2G\le1$;
(C4) $4G|\lambda|^{3/4}\le1$; (C5) $18\pi G|\lambda|^{3/4}\le1$.
These are all of the form "a fixed negative power of $|\lambda|$ beats a power of $\log(1/|\lambda|)$", so such $\lambda_*$ exists.

### 3.1 Regime (a): $r_*\le r<3L/R_0$
Lemma 0.5 with $Q=D_r$, $f=g_r$, $\varepsilon=0$ ($Y=X_r$ by (P2)), $M=M_r:=\pi R_0^2Gr^2<9\pi G|\lambda|^{-1/4}$; by (C5), $|\lambda|\le1/(2M_r)$. So
$|\log\mathbb Ee^{\lambda X_r}-\frac12\lambda^2V_r|\le C_*|\lambda|^3M_r^3$, and with $V_r\ge\frac12a^2r^2$ and $r^4<81|\lambda|^{-1/2}/R_0^4$:
$$\Big|\frac{\log\mathbb Ee^{\lambda X_r}}{\lambda^2V_r/2}-1\Big|\le\frac{4C_*(\pi R_0^2G)^3|\lambda|r^4}{a^2}\le\frac{324\,\pi^3C_*R_0^2G^3}{a^2}\,|\lambda|^{1/2}.$$

### 3.2 Regime (b): $r\ge\max(r_*,3L/R_0)$

**Geometry.** Period cells $P_k=Lk+[0,L)^2$, blocks $Q'_k=Lk+[\frac w2,L-\frac w2]^2$ (closed squares of side $L-w>0$, by (C2)), $B=\bigcup_kQ'_k$,
corridors $\mathcal C=\mathbb C\setminus B$. Distinct blocks are at distance $\ge w$ (they are separated, in one coordinate, by a strip of width $w$).
Active indices $K_r=\{k:P_k\cap D_r\ne\emptyset\}$, $N_b=|K_r|$. As $\bar\ell\le L$ and $r\ge3L/R_0$, $R_0r+\bar\ell+\sqrt2L\le R_0r+2.5L<2R_0r$. Hence:
- (G1) $N_b\le\pi(R_0r+\sqrt2L)^2/L^2\le4\pi R_0^2r^2/L^2$, and the same bound holds for the number of cells meeting $D(0,R_0r+\rho)$, $\rho\le\bar\ell$.
- (G2) for $0<\rho\le\bar\ell$: $m((D_r\cap\mathcal C)^{+\rho})\le8\pi R_0^2r^2(w+2\rho)/L$; in particular $m(D_r\cap\mathcal C)\le8\pi R_0^2r^2w/L$.
  [A point of $Lk+(\frac w2+\rho,L-\frac w2-\rho)^2$ has its $\rho$-disc inside $Q'_k$, so $\mathcal C^{+\rho}\cap P_k$ has area $\le L^2-(L-w-2\rho)_+^2\le2(w+2\rho)L$;
  and $(D_r\cap\mathcal C)^{+\rho}$ lies in the cells meeting $D(0,R_0r+\rho)$.]
- (G3) $m(D_r^{+\rho})\le\pi(R_0r+\rho)^2\le4\pi R_0^2r^2$ for $\rho\le\bar\ell$.
- (G4) for $z\in Q'_k$: $\int_{\bigcup_{k'\ne k}Q'_{k'}}e^{-|z-w'|^2/2}dm(w')\le\int_{|y|\ge w}e^{-|y|^2/2}dm(y)=2\pi e^{-w^2/2}=2\pi|\lambda|^{9/2}$.

**Decomposition.** For $k\in K_r$ let $Y_k=\int_{Q'_k}g_r\bar u_\varepsilon\,dm$; $A=\sum_{k\in K_r}Y_k$; $R_1=\int g_r\mathbf 1_{\mathcal C}\bar u\,dm$;
$R_2=\int g_r\mathbf 1_B\tilde d_\varepsilon\,dm$; $R=R_1-R_2$. Since $\bar u=\bar u_\varepsilon-\tilde d_\varepsilon$ and $\operatorname{supp}g_r\cap B\subset\bigcup_{k\in K_r}Q'_k$,
$X_r=A+R$ a.s. (all integrals absolutely convergent a.s.). $\Sigma_V:=\sum_{k\in K_r}\operatorname{Var}Y_k$.

**(M) Main term.** For real $\mu$ with $\frac12|\lambda|\le|\mu|\le2|\lambda|$:
$$\big|\log\mathbb Ee^{\mu A}-\tfrac12\mu^2\Sigma_V\big|\le\mu^2r^2E_A,\qquad E_A:=\tfrac{\pi^2}2G^2R_0^2|\lambda|^{5/2}+8\pi C_*R_0^2G^3|\lambda|^{1/2}.$$
*Proof.* Decoupling: T4′ with the squares $Q'_k$ ($k\in K_r$), $f_k=g_r|_{Q'_k}$, $M=G$, $\varepsilon=|\lambda|$ (the variables of T4′ are $Y_k+c(\varepsilon)\int_{Q'_k}g_r$;
the constants cancel in the difference), with (G4) and (G1):
$|\log\mathbb Ee^{\mu A}-\sum_k\log\mathbb Ee^{\mu Y_k}|\le\frac{\mu^2G^2}{16\lambda^2}N_bL^2\cdot2\pi|\lambda|^{9/2}\le\mu^2r^2\frac{\pi^2}2G^2R_0^2|\lambda|^{5/2}$.
Per block: Lemma 0.5 with $Q=Q'_k$, $M_k=G\,m(Q'_k)\le GL^2=G|\lambda|^{-1/4}$ and $|\mu|\le2|\lambda|\le1/(2M_k)$ by (C4):
$\sum_k|\log\mathbb Ee^{\mu Y_k}-\frac12\mu^2\operatorname{Var}Y_k|\le N_bC_*|\mu|^3G^3L^6\le4\pi R_0^2C_*G^3|\mu|^3L^4r^2\le\mu^2r^2\cdot8\pi R_0^2C_*G^3|\lambda|^{1/2}$. ∎

**(R) Remainder.** For real $\sigma$ with $|\lambda|\le|\sigma|\le|\lambda|^{15/16}$:
$$\log\mathbb Ee^{\sigma R}\le2\sigma^2r^2(E_1+E_2),\quad E_1:=8\pi R_0^2(7\sqrt{\mathrm{Lg}}+6)|\lambda|^{1/8}\big(1.2+0.42G^2(3+2\sqrt{\mathrm{Lg}})^2\big),\quad
E_2:=4\pi R_0^2\big(1.18|\lambda|+\tfrac{C_2}2G^2\bar\ell^2\lambda^2\big).$$
*Proof.* Cauchy–Schwarz: $\log\mathbb Ee^{\sigma R}\le\frac12\log\mathbb Ee^{2\sigma R_1}+\frac12\log\mathbb Ee^{-2\sigma R_2}$. Let $s=\pm2\sigma$, so $2|\lambda|\le|s|\le2|\lambda|^{15/16}$.
Prop. 2.1 with $b=g_r\mathbf 1_{\mathcal C}$, $S=D_r\cap\mathcal C$: $\ell_A(s)\le3+2\sqrt{\mathrm{Lg}}\le\bar\ell$ (as $|s|\ge|\lambda|$), $|s|\ell_A^2G\le1$ by (C3), and (G2) gives
$\log\mathbb Ee^{sR_1}\le s^2r^2E_1$. Prop. 2.2 with $b=g_r\mathbf 1_B$, $S=D_r$, $\varepsilon=\tau=|\lambda|$: $\tau s^2\ge|\lambda|^3$, so $\ell_B\le\max(3,\sqrt{6\mathrm{Lg}})\le\bar\ell$,
$|s|\ell_B^2G\le1$ by (C3), and (G3) gives $\log\mathbb Ee^{sR_2}\le s^2r^2E_2$ (using $10.6/\ell_B^2\le1.18$). Then $\frac12(2\sigma)^2=2\sigma^2$. ∎

**(V) Variances.** $|\Sigma_V-V_r|\le r^2E_V$, $E_V:=R_0^2G^2\big(101|\lambda|+130\,w/L+8.2\,e^{-w^2/2}\big)=R_0^2G^2\big(101|\lambda|+390\sqrt{\mathrm{Lg}}\,|\lambda|^{1/8}+8.2|\lambda|^{9/2}\big)$.
*Proof.* By Fubini, $\operatorname{Var}Y_k=\iint_{Q'_k\times Q'_k}g_r(z)g_r(w)k_\varepsilon(z,w)$ and $V_r=\iint g_r(z)g_r(w)k(z,w)$. Lemma 0.4(b):
$|\Sigma_V-\sum_k\iint_{Q'_k\times Q'_k}g_rg_rk|\le5.1\varepsilon\,G\cdot2\pi\int|g_r|\le10.2\pi^2R_0^2G^2|\lambda|r^2$. The rest of $V_r$ is the integral over pairs
$(z,w)$ not in a common block (one of them in $\mathcal C$, or two different blocks); by Lemma 0.4(a) ($\int\frac{\pi^2}{24}e^{-|y|^2/2}dm=\frac{\pi^3}{12}$), (G2), (G4):
$\le2G^2\frac{\pi^3}{12}m(D_r\cap\mathcal C)+G^2\pi R_0^2r^2\frac{\pi^2}{24}2\pi e^{-w^2/2}\le G^2R_0^2r^2\big(\frac{8\pi^4}6\frac wL+\frac{\pi^4}{12}e^{-w^2/2}\big)$. ∎

**Assembly (Hölder, $\frac1p+\frac1q=1$).** *Upper bound:* $\log\mathbb Ee^{\lambda X_r}\le\frac1p\log\mathbb Ee^{p\lambda A}+\frac1q\log\mathbb Ee^{q\lambda R}$; (M) with $\mu=p\lambda$
($|\lambda|\le|\mu|\le2|\lambda|$) and (R) with $\sigma=q\lambda$ ($|\sigma|=|\lambda|^{15/16}$) give
$\log\mathbb Ee^{\lambda X_r}\le\frac12p\lambda^2\Sigma_V+p\lambda^2r^2E_A+2q\lambda^2r^2(E_1+E_2)$.
*Lower bound:* $\mathbb Ee^{(\lambda/p)A}=\mathbb E[e^{(\lambda/p)X_r}e^{-(\lambda/p)R}]\le(\mathbb Ee^{\lambda X_r})^{1/p}(\mathbb Ee^{-(q/p)\lambda R})^{1/q}$, so
$\log\mathbb Ee^{\lambda X_r}\ge p\log\mathbb Ee^{(\lambda/p)A}-\frac pq\log\mathbb Ee^{-(q/p)\lambda R}$; (M) with $\mu=\lambda/p$ ($\frac12|\lambda|\le|\mu|\le|\lambda|$) and (R) with
$\sigma=-(q-1)\lambda$ ($|\lambda|\le|\sigma|\le|\lambda|^{15/16}$) give $\log\mathbb Ee^{\lambda X_r}\ge\frac{\lambda^2\Sigma_V}{2p}-\frac{\lambda^2r^2E_A}p-2\frac qp\lambda^2r^2(E_1+E_2)$.
(Finiteness of all exponential moments involved follows from these bounds.) Since $1-\frac1p\le p-1$, $p\le2$, $\frac qp\le q$:
$$\big|\log\mathbb Ee^{\lambda X_r}-\tfrac12\lambda^2\Sigma_V\big|\le\tfrac12(p-1)\lambda^2\Sigma_V+2\lambda^2r^2E_A+2q\lambda^2r^2(E_1+E_2).$$
With (V), $\Sigma_V\le V_r+r^2E_V$ and $V_r\ge\frac12a^2r^2$:
$$\Big|\frac{\log\mathbb Ee^{\lambda X_r}}{\lambda^2V_r/2}-1\Big|\le(p-1)\Big(1+\frac{2E_V}{a^2}\Big)+\frac8{a^2}\big(E_A+qE_1+qE_2\big)+\frac{2E_V}{a^2}=:\varepsilon_b(\lambda).$$
Orders: $p-1\le2|\lambda|^{1/16}$; $E_A\le C|\lambda|^{1/2}$; $qE_1\le8\pi R_0^2\cdot13(1.2+10.5G^2)\,|\lambda|^{1/16}\mathrm{Lg}^{3/2}$ (using $7\sqrt{\mathrm{Lg}}+6\le13\sqrt{\mathrm{Lg}}$,
$(3+2\sqrt{\mathrm{Lg}})^2\le25\,\mathrm{Lg}$); $qE_2\le C|\lambda|^{15/16}$; $E_V\le C\sqrt{\mathrm{Lg}}\,|\lambda|^{1/8}$. So $\varepsilon_b(\lambda)\le C_h|\lambda|^{1/16}\log^{3/2}(e/|\lambda|)$.

### 3.3 Conclusion
For $r\ge r_*$ and $0<|\lambda|\le\lambda_*$ either $r<3L/R_0$ (regime (a), relative error $O(|\lambda|^{1/2})$) or $r\ge3L/R_0$ (regime (b), relative
error $\varepsilon_b(\lambda)$). Both are $\le C_h|\lambda|^{1/16}\log^{3/2}(e/|\lambda|)$ with $C_h$ depending only on $G,R_0,a$. This proves T1′, hence T1. ∎

### 3.4 The critical points listed in the task file
- *(i) Uniformity in $r$.* In regime (b) every error is $\lambda^2r^2\cdot E(\lambda)$ with $E$ depending on $\lambda$ and $h$ only; (G1)–(G4) hold for all
  $r\ge3L/R_0$. The complementary range $r<3L/R_0=3|\lambda|^{-1/8}/R_0$ is not small in absolute terms; it is covered by the direct expansion of
  regime (a), whose relative error $O(|\lambda|r^4)=O(|\lambda|^{1/2})$ is again a function of $\lambda$ only. No relation between $\lambda$ and $r$ is assumed.
- *(ii) Parts not covered by blocks; regularization.* $R_1$ (corridors, unregularized field) and $R_2$ (the cost of $\log|\hat F|\to\psi_\varepsilon(\hat F)$ on the
  blocks) are controlled by Props. 2.1–2.2, whose bounds are quadratic in the exponent and proportional to the area; they enter through Hölder with
  conjugate exponent $q=|\lambda|^{-1/16}$, which multiplies the small prefactors $E_1=O(|\lambda|^{1/8}\mathrm{Lg}^{3/2})$ and $E_2=O(|\lambda|)$, while the main
  term pays only $p-1=O(|\lambda|^{1/16})$. A bound merely linear in the exponent would not survive the division by $\lambda^2r^2$.
- *(iii) Per-block expansion.* Third-order Taylor formula for the block cgf with $|\Lambda'''|\le8\sqrt{e_1\mu_6}(GL^2)^3$; total error
  $N_b\,O(|\lambda|^3L^6)=\lambda^2r^2\,O(|\lambda|L^4)=\lambda^2r^2\,O(|\lambda|^{1/2})$. The blocks are small on the scale $|\lambda|^{-1/4}$ of the cgf, so no cumulant bounds are needed.
- *(iv) Why there is no $\log^2r$.* The Gaussian decoupling error (T4′) is quadratic in $\lambda$, with prefactor $e^{-w^2/2}/\varepsilon^2$ made small by corridors of
  width only $3\sqrt{\log(1/|\lambda|)}$; the block size depends on $\lambda$ only, and there is a single level of blocks, so nothing is paid per dyadic scale.

---

## 4. From the cgf to the tails: T2 and T3 — VALID

**Lemma 4.1 (approximately quadratic cgf ⇒ approximately Gaussian tail).** Let $W_j$ be real random variables, $a_j\to\infty$,
$\Lambda_j(\theta):=a_j^{-1}\log\mathbb Ee^{\theta a_jW_j}\in(-\infty,\infty]$. Let $x>0$, $\rho\in(0,\frac14]$, $0\le\eta\le\rho^2/7$, and assume that for every
$\theta\in[x,2x]$: $(1-\eta)\frac{\theta^2}2-o(1)\le\Lambda_j(\theta)\le(1+\eta)\frac{\theta^2}2+o(1)$ as $j\to\infty$. Then
$$-(1+2\rho)\big(\tfrac12+2\rho+\eta\big)x^2\le\liminf_j\frac{\log\mathbb P\{W_j>x\}}{a_j}\le\limsup_j\frac{\log\mathbb P\{W_j>x\}}{a_j}\le-(1-\eta)\frac{x^2}2.$$

*Proof.* Upper bound (Chernoff, $\theta=x$): $\mathbb P\{W_j>x\}\le e^{-a_jx^2}\mathbb Ee^{xa_jW_j}$, so $a_j^{-1}\log\mathbb P\le-x^2+(1+\eta)\frac{x^2}2+o(1)$.
Lower bound (tilting): put $\theta=x(1+2\rho)$, $\mu=\rho x$; for large $j$, $\mathbb Ee^{\theta a_jW_j}<\infty$; let $d\mathbb Q_j=e^{\theta a_jW_j}d\mathbb P/\mathbb Ee^{\theta a_jW_j}$. Then
$\mathbb Q_j\{W_j\ge\theta+\mu\}\le\mathbb E_{\mathbb Q_j}e^{\mu a_j(W_j-\theta-\mu)}=\exp\big(a_j[\Lambda_j(\theta+\mu)-\Lambda_j(\theta)-\mu(\theta+\mu)]\big)$ and, by the hypothesis at
$\theta+\mu=x(1+3\rho)$ and $\theta$, the bracket is $\le\frac{(\theta+\mu)^2-\theta^2}2-\mu(\theta+\mu)+\eta\frac{(\theta+\mu)^2+\theta^2}2+o(1)=-\frac{\mu^2}2+\eta\frac{(\theta+\mu)^2+\theta^2}2+o(1)
\le-\frac{\rho^2x^2}2+2.66\,\eta x^2+o(1)\le-0.12\rho^2x^2+o(1)$. Similarly $\mathbb Q_j\{W_j\le\theta-\mu\}\le\exp(a_j[\Lambda_j(\theta-\mu)-\Lambda_j(\theta)+\mu(\theta-\mu)])$
with bracket $\le-\frac{\mu^2}2+\eta\frac{(\theta-\mu)^2+\theta^2}2+o(1)\le-0.22\rho^2x^2+o(1)$ (hypothesis at $\theta-\mu=x(1+\rho)$). So $\mathbb Q_j\{\theta-\mu<W_j<\theta+\mu\}\to1$,
and since $\theta-\mu=x(1+\rho)>x$,
$$\mathbb P\{W_j>x\}\ge\mathbb E e^{\theta a_jW_j}\,\mathbb E_{\mathbb Q_j}\big[e^{-\theta a_jW_j};\theta-\mu<W_j<\theta+\mu\big]\ge e^{a_j[\Lambda_j(\theta)-\theta(\theta+\mu)]}\,\mathbb Q_j\{\theta-\mu<W_j<\theta+\mu\}.$$
Hence $\liminf a_j^{-1}\log\mathbb P\{W_j>x\}\ge(1-\eta)\frac{\theta^2}2-\theta(\theta+\mu)=-x^2(1+2\rho)\big[\frac12+2\rho+\frac{\eta(1+2\rho)}2\big]$. ∎

**4.2 CLT (from T1).** Fix $\mu\ne0$ and put $\lambda_r=\mu/(ar)\to0$. For every $\eta>0$, T1 gives, for $r$ large,
$|\log\mathbb Ee^{\mu Z_r}-\frac12\lambda_r^2V_r|\le\eta\cdot\frac12\lambda_r^2V_r$, and $\frac12\lambda_r^2V_r=\frac{\mu^2}2\frac{V_r}{a^2r^2}\to\frac{\mu^2}2$. So $\mathbb Ee^{\mu Z_r}\to e^{\mu^2/2}$ for all real $\mu$;
by Curtiss's theorem (convergence of moment generating functions on a neighbourhood of $0$ implies convergence in law) $Z_r\Rightarrow N(0,1)$,
and by Pólya's theorem (continuous limit) $\sup_x|\mathbb P\{Z_r>x\}-\bar\Phi(x)|\to0$ and $\sup_x|\mathbb P\{Z_r<-x\}-\bar\Phi(x)|\to0$.

**4.3 Proof of T2.** Let $t(r)>0$ with $t/r\to0$, and suppose the upper-tail statement fails. Then there are $\delta_0>0$ and $r_j\to\infty$ with
$|\log\mathbb P\{Z_{r_j}>t_j\}/\log\bar\Phi(t_j)-1|\ge\delta_0$, $t_j=t(r_j)$ (note $\log\bar\Phi(t)<-\log2$ for $t>0$). Pass to a subsequence with $t_j\to t_\infty\in[0,\infty]$.
- $t_\infty<\infty$: by 4.2, $\mathbb P\{Z_{r_j}>t_j\}-\bar\Phi(t_j)\to0$, while $\bar\Phi(t_j)\ge\bar\Phi(t_\infty+1)>0$ eventually; so $\log\mathbb P\{Z_{r_j}>t_j\}-\log\bar\Phi(t_j)\to0$ and,
  as $|\log\bar\Phi(t_j)|\ge\log2$, the ratio tends to $1$: contradiction.
- $t_\infty=\infty$: put $W_j=Z_{r_j}/t_j$, $a_j=t_j^2$. For fixed $\theta$, $\Lambda_j(\theta)=t_j^{-2}\log\mathbb Ee^{\lambda_jX_{r_j}}$ with $\lambda_j=\theta t_j/(ar_j)\to0$ (here $t/r\to0$
  is used), so by T1 and $V_r/(a^2r^2)\to1$, $\Lambda_j(\theta)\to\theta^2/2$. Lemma 4.1 with $x=1$, $\eta=0$ and any $\rho\in(0,\frac14]$, then $\rho\to0$, gives
  $t_j^{-2}\log\mathbb P\{Z_{r_j}>t_j\}\to-\frac12$. By the Mills-ratio bounds $\frac t{1+t^2}\varphi(t)\le\bar\Phi(t)\le\frac{\varphi(t)}t$, $t_j^{-2}\log\bar\Phi(t_j)\to-\frac12$; the ratio tends to $1$: contradiction.

The lower tail is the same statement for $-Z_r$ (T1 covers $\lambda<0$; equivalently replace $h$ by $-h$). ∎

*Remark.* This answers the question quoted in NOTE §1 (with the centred statistic $\bar n$, as corrected by Tsirelson): Theorem 1.4 of the ICM survey
holds under $t/r\to0$. By paper Corollary `cor:tsirelson` it fails at $t=Kr$ for large $K$, and T3 describes $t=\kappa r$ with small $\kappa$.

**4.4 Proof of T3.** $\{\pm Z_r>\kappa r\}=\{\pm X_r>\kappa ar^2\}$. Put $W_r=X_r/(ar^2)$, $a_r=r^2$, so $\Lambda_r(\theta)=r^{-2}\log\mathbb Ee^{(\theta/a)X_r}$. Fix $\rho\in(0,\frac14]$
and $\eta=\rho^2/7$. By T1 (with $\eta/3$) there is $\theta_0(\rho)>0$ such that for $0<|\theta|\le\theta_0$ and $r\ge r_1$:
$\log\mathbb Ee^{(\theta/a)X_r}\in[(1-\frac\eta3),(1+\frac\eta3)]\cdot\frac{\theta^2}2\frac{V_r}{a^2}$; as $V_r/(a^2r^2)\to1$, $(1-\eta)\frac{\theta^2}2-o(1)\le\Lambda_r(\theta)\le(1+\eta)\frac{\theta^2}2+o(1)$.
For $0<\kappa\le\theta_0/2$ all $\theta\in[\kappa,2\kappa]$ qualify, and Lemma 4.1 with $x=\kappa$, applied along arbitrary sequences $r_j\to\infty$, gives
$$(1-\eta)\frac{\kappa^2}2\le c_+(\kappa)\le C_+(\kappa)\le(1+2\rho)\Big(\frac12+2\rho+\eta\Big)\kappa^2\qquad(0<\kappa\le\theta_0(\rho)/2).$$
Letting $\kappa\downarrow0$ and then $\rho\downarrow0$: $\lim_{\kappa\downarrow0}c_+(\kappa)/\kappa^2=\lim_{\kappa\downarrow0}C_+(\kappa)/\kappa^2=\frac12$. For $c_-,C_-$ apply the same to $-X_r$ (negative $\lambda$ in T1). ∎

(Consistency: paper Theorem `thm:large` gives $c_h\kappa^2/\log(e/\kappa)\lesssim c_\pm(\kappa)\le C_\pm(\kappa)\lesssim\kappa^2$ in the unstandardized normalization; T3 is
the answer to its Problem "Small $\kappa$", $c_\pm\sim C_\pm\sim\kappa^2/(2\sigma^2\|\Delta h\|_2^2)$ in that normalization.)

---

## 5. Numerics (evidence only; `code_blind/`, single-threaded, a few seconds to a minute)

- `constants.py`: the values quoted in §0.3: $c(\frac12)=0.265903<\gamma/2$; $C_2=4.57100$ and $m_2(\varepsilon)/\varepsilon^2$ increasing to $C_2$ as $\varepsilon\downarrow0$
  ($4.397$ at $\varepsilon=\frac12$, $4.5710$ at $\varepsilon=10^{-3}$); $\mathbb E|\bar u_\varepsilon|^6=6.357,\,4.833,\,0.836,\,0.0178$ for $\varepsilon=0,\,0.01,\,0.1,\,0.5$ (Monte Carlo with
  $4\cdot10^6$ samples: $6.370,\ -,\ 0.838,\ 0.0178$); $e_1(\varepsilon)=1.328,\,1.221,\,1.070$ for $\varepsilon=0,\,0.1,\,0.5$; $\operatorname{Var}\log|\zeta|=\pi^2/24$ to 12 digits.
- `t4_two_point.py`: two circular standard Gaussians with correlation $c$, $\rho=|c|^2\in\{0.01,0.1,0.4,0.8\}$, functional
  $\exp(\lambda a_1\psi_\varepsilon(V_1)+\lambda a_2\psi_\varepsilon(V_2))$ with exponents $\alpha_k=\lambda a_k/2\in\{\pm0.05,\pm0.5,\pm2,(-3,1)\}$, $\varepsilon\in\{0.5,0.2,0.05\}$,
  computed by quadrature against Kibble's bivariate exponential density (mass error $4\cdot10^{-13}$). The ratio of
  $|\log\mathbb E\Phi-\sum\log\mathbb E\Phi_k|$ to the T4′ bound $|\alpha_1\alpha_2||c|/(2\varepsilon^2)$ (constant $1/16$) is at most $0.240$ (at $\varepsilon=0.5$, $\rho=0.8$,
  $\alpha_1=\alpha_2=0.5$); with the claimed constant $1/4$ it is at most $0.06$.
- Not shown by numerics: anything about T1–T3 (exponential moments of $X_r$ at speed $r^2$ are not accessible by simulation).

---

## 6. Final verdicts, dependencies, and what an auditor should check

| Claim | Verdict | Key idea |
|---|---|---|
| **T1** | **VALID** (even quantitative: relative error $\le C_h\|\lambda\|^{1/16}\log^{3/2}(e/\|\lambda\|)$ for all $r\ge r_*(h)$, and $r_1$ can be taken independent of $\eta$) | single level of blocks of side $L=\|\lambda\|^{-1/8}$, corridors $3\sqrt{\log(1/\|\lambda\|)}$, regularization $\varepsilon=\|\lambda\|$; T4′ decouples (error $\lambda^2r^2O(\|\lambda\|^{5/2})$); third-order Taylor per block (error $\lambda^2r^2O(\|\lambda\|^{1/2})$); corridors and regularization by Jensen-over-a-lattice-cell bounds quadratic in the exponent and extensive in area, cell side $\ell\asymp\sqrt{\log(1/\|s\|)}$; Hölder with $q=\|\lambda\|^{-1/16}$; small $r$ ($r<3\|\lambda\|^{-1/8}/R_0$) by a direct Taylor expansion of the whole cgf |
| **T2** | **VALID** | T1 ⇒ convergence of $\mathbb Ee^{\mu Z_r}$ ⇒ CLT, uniform by Pólya (bounded $t$); for $t\to\infty$, $t^{-2}\log\mathbb Ee^{\theta tZ_r}\to\theta^2/2$ because $\lambda=\theta t/(ar)\to0$, then Chernoff + exponential tilting (Lemma 4.1) at speed $t^2$; arbitrary $t(r)$ by subsequences; both tails by $\lambda\mapsto-\lambda$ |
| **T3** | **VALID** | T1 at fixed small $\lambda$ gives the cgf at speed $r^2$ up to a relative error $\eta$; Lemma 4.1 with $\eta\le\rho^2/7$ gives $(1-\eta)\kappa^2/2\le c_\pm\le C_\pm\le(1+2\rho)(\frac12+2\rho+\eta)\kappa^2$ for small $\kappa$ |
| **T4** | **VALID**, with the better constant $\lambda^2M^2/(16\varepsilon^2)$; the hypotheses $\|\lambda\|M\le\frac1{16}$ and $\varepsilon\le\frac12$ are not needed | complex Gaussian interpolation $V_t=\sqrt t\hat F+\sqrt{1-t}\tilde F$ ($\tilde F$ = independent copies on the squares) for Riemann sums; $\frac d{dt}\log\mathbb E\Phi(V_t)=\sum_{\text{different squares}}K\,\lambda^2a_\alpha a_\beta\,\mathbb E^{\Phi}[\partial\psi_\varepsilon\bar\partial\psi_\varepsilon]$ and $\|\partial\psi_\varepsilon\|_\infty=\frac1{4\varepsilon}$ |

**Logical structure.** T4′ (§1) + Props. 2.1–2.2 (§2) + Lemma 0.5 ⇒ T1′ (§3) ⇒ CLT, T2, T3 (§4). External inputs: (P1)–(P6) from the paper
(hypotheses checked in §0.2), the given variance asymptotics (used only as $V_r\ge\frac12a^2r^2$ for $r\ge r_*$ and $V_r/(a^2r^2)\to1$), Gaussian integration by
parts, Curtiss's and Pólya's theorems, and the Mills-ratio bounds. Not used: the Seip–Wallstén theorem, Theorems 1.1–1.3 of the paper, cumulant bounds,
Tsirelson's hierarchical results, the exact covariance kernel.

**Issues found in the claimed statements.** None affecting validity. T4 is stated with a constant 4 times larger than necessary and with two
superfluous hypotheses. T1 holds in a stronger, quantitative form.

**Where an auditor should look first.** (a) Lemma 1.1: the passage from the real interpolation formula to $\sum(C-C')_{jl}\partial_j\bar\partial_l$ uses that
both $U$ and $U'$ are circular (zero pseudo-covariance); if either were not, terms $\partial_j\partial_l$ would appear. (b) Lemma 0.3 and Prop. 2.2: the
linear term $\frac12|\beta|\log\nu_+\le\frac12\varepsilon_\ell$ coming from the variance inflation $\nu_+$ in Lemma 0.1 is absorbed only because $\varepsilon_\ell\le4.05\tau s^2$,
i.e. because the cell side $\ell_B$ depends on $s$. (c) §3.2: every exponent fed into Props. 2.1–2.2 satisfies $|\lambda|\le|s|\le2|\lambda|^{15/16}$, which gives
$\ell\le\bar\ell$ and $|s|\ell^2G\le1$ (condition (C3)); every $\mu$ fed into (M) satisfies $\frac12|\lambda|\le|\mu|\le2|\lambda|$. (d) The split into regimes (a) and (b)
covers every $r\ge r_*$ for every $|\lambda|\le\lambda_*$.

**Comparison with the written proof.** Not performed: at level 1 the constructor's file may not be read. The mechanism reconstructed here is the
one listed in NOTE §4(ii) (Bernstein blocks of side $L(\lambda)$ with corridors $w(\lambda)$, using the Gaussian structure); the coordinator can compare the
two proofs step by step against §§1–4 above.
