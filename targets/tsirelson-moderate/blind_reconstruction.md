# Blind reconstruction (level 1) — target tsirelson-moderate (N077)

**Status (2026-12-08, blind reconstructor, level 1): IN PROGRESS — §§0–2 (conventions, lemmas, T4) written; §§3–7 being written.**

Reading log. Read: `targets/ROLES.md`, `targets/tsirelson-moderate/blind_statements.md`, `NOTE.md` §§1–5 only (stopped before §6),
`paper/gef-deviations/main.tex` (whole). Not read: `constructor_A.md`, `code_A/`, NOTE §6, `AUDIT.md`, `audit_hostile.md`, any other audit file.
Level 1: only the hypotheses and the claimed statements T1–T4 were used.

## Verdict table (preliminary, final table at the end of the file once §§3–5 are written)

| Claim | Verdict | Key idea |
|---|---|---|
| T4 | VALID (with the better constant 1/16; hypotheses \|λ\|M ≤ 1/16 and ε ≤ 1/2 not needed) | finite-dimensional complex Gaussian interpolation between the true covariance and its block-diagonal part; bounded gradient of ψ_ε; Riemann sums |
| T1 | (being written) | |
| T2 | (being written) | |
| T3 | (being written) | |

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
(§6) the ratio of the left side of (1.1) to the right side with constant $1/16$ is at most $0.24$ on a grid of parameters.
