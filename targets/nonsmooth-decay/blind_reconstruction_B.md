# Blind reconstruction B — claims D1–D5 (target `nonsmooth-decay`, N180, the C^{1,α} threshold)

Curated by Paata Ivanisvili.

Role: blind reconstructor (level 1: statements only, from `blind_statements_B.md`).
Started 2026-12-21 01:27 PT (America/Los_Angeles). File created 01:36 PT; appended incrementally.

## 0. Reading record
Read (allowed): `targets/nonsmooth-decay/blind_statements_B.md`, `targets/ROLES.md`,
`problems/N180-*/problem.tex`, `targets/nonsmooth-decay/NOTE.md`, `targets/nonsmooth-decay/AUDIT.md`,
`paper/nonsmooth-decay/main.tex`, and lines 20–180 of `targets/nonsmooth-decay/blind_reconstruction_2.md` (the $P_0=0$ multiplier route).
Literature (copies in `/tmp/lit`, not in the repository): NZ (arXiv 2203.14862), PZ1 (1607.03028), PZ2 (1701.04443), Z1 (1612.06489);
queries to three bibliographic citation databases; two web searches.
NOT read: `constructor_B.md`, `code_B/`, any audit file of constructor B, `targets/SIXTH_PASS_CANDIDATES.md`. Also not opened (not needed):
the paper's `AUDIT_paper_*.md`, `REVISIONS.md`, `STATUS.md`, `code/`.
(`AUDIT.md`, which is allowed, contains a 10-line summary of constructor B's claims and key-lemma names; nothing else of
constructor B was seen.)

## 1. Plan and provisional assessment (01:36 PT; superseded by the final verdicts in §10)
- D1: energy estimate for difference quotients Δ_τ x, with the bound |⟨AΔ_τx,Δ_τx⟩| ≤ ‖AΔ_τx‖‖Δ_τx‖ and
  ‖AΔ_τx‖ ≤ (1+γ)τ‖x‖_∞ read off from the equation. Expected VALID, constant independent of A.
- D2: accretivity Re⟨(iωA+I−P₀)v,v⟩ ≥ (1−γ)‖v‖²; algebraic identities ωm′ = −m + m(I−P₀)m etc.; the L^p bound via the
  Benedek–Calderón–Panzone theorem, with an operator-norm Hörmander condition obtained from a dyadic decomposition of m
  that uses m, ωm′, ω²m″. Expected VALID.
- D3: chain rule; the derivative y = x′ solves (Ay)′ = −y + P(t)y with P(t) = D𝒢(x(t)) norm-continuous; freeze P at t₁,
  cut off, Neumann series in L²∩L^p with the multiplier of D2. Expected VALID.
- D4: difference quotients of y in L^p plus a Campanato/Morrey-type embedding. Expected VALID.
- D5: direct check. Expected VALID.

## 2. Conventions and standard facts (written 01:41 PT)
Throughout, $\mathbb H$ is a real Hilbert space, $A=A^*\in\mathcal L(\mathbb H)$, $\mathcal G:\mathbb H\to\mathbb H$, $\mathcal G(0)=0$. A *solution*
is $x\in L^\infty((0,\infty);\mathbb H)$ with $x\in L^2_{loc}$, $Ax\in H^1_{loc}((0,\infty);\mathbb H)$ and $(Ax)'=-x+\mathcal G(x)$ a.e.
We write $R:=\|x\|_{L^\infty}$, $\Delta_\tau u(t):=u(t+\tau)-u(t)$. $\mathbb H_{\mathbb C}=\mathbb H\oplus i\mathbb H$ is the complexification;
a real operator $P$ extends to $\mathbb H_{\mathbb C}$ with the same norm ($\|P(u+iv)\|^2=\|Pu\|^2+\|Pv\|^2$), $A$ stays self-adjoint, and
$\langle Av,v\rangle\in\mathbb R$ for $v\in\mathbb H_{\mathbb C}$. Integrals of vector-valued functions are Bochner integrals.

**F1 (one-variable Sobolev functions).** Let $I$ be an open interval and $u\in L^1_{loc}(I;\mathbb H)$. Then $u$ has a weak derivative
$w\in L^1_{loc}(I;\mathbb H)$ (i.e. $\int u\varphi'=-\int w\varphi$ for $\varphi\in C^\infty_c(I)$) iff $u$ agrees a.e. with
$\tilde u(t)=c+\int_{t_*}^tw$; then $\tilde u$ is continuous and differentiable a.e. with $\tilde u'=w$ a.e. (Lebesgue differentiation
theorem for Bochner integrals). If $B$ is bounded linear, $(Bu)'=Bu'$. ($u\in H^1_{loc}$ means $w\in L^2_{loc}$.) Standard; e.g.
Arendt–Batty–Hieber–Neubrander, *Vector-valued Laplace transforms*, §1.2; NZ, Appendix B. The "if" direction is Fubini; for "only if",
$u-\int_{t_*}^{\cdot}w$ has zero weak derivative, so each $\langle u-\int w,e\rangle$ is a.e. constant (scalar case), $e$ in a countable
dense set of the closed span of the (essentially separable) range.

**F2 (difference quotients).** Let $J=(c,d)$, $\tau_0>0$, $u\in L^2((c,d+\tau_0);\mathbb H)$ and
$\|\tau^{-1}\Delta_\tau u\|_{L^2(J)}\le M$ for all $\tau\in(0,\tau_0)$. Then $u|_J\in H^1(J;\mathbb H)$ and $\|u'\|_{L^2(J)}\le M$.

*Proof.* $L^2(J;\mathbb H)$ is a Hilbert space, so for some $\tau_k\downarrow0$, $\tau_k^{-1}\Delta_{\tau_k}u\rightharpoonup w$ weakly, with
$\|w\|\le M$. For $\varphi\in C_c^\infty(J)$, $e\in\mathbb H$ and $\tau<\operatorname{dist}(\operatorname{supp}\varphi,\partial J)$, a change of
variables gives $\int_J\langle\tau^{-1}\Delta_\tau u,e\rangle\varphi=\int\langle u,e\rangle\,\tau^{-1}(\varphi(t-\tau)-\varphi(t))\,dt\to-\int\langle u,e\rangle\varphi'$.
Hence $\langle\int w\varphi,e\rangle=-\langle\int u\varphi',e\rangle$ for all $e$, i.e. $w$ is the weak derivative of $u$ on $J$. $\square$

**F3 (energy identity; NZ Lemma 2.3, = Lemma `lem:energy` of the paper).** If $v\in L^2_{loc}(I;\mathbb H)$ and
$Av\in H^1_{loc}(I;\mathbb H)$, then $\langle Av,v\rangle$ agrees a.e. with a locally absolutely continuous $F$ with $F'=2\langle(Av)',v\rangle$ a.e.

*Proof (own).* Fix $[c,d]\subset I$ and a mollifier $\rho_\varepsilon$, $\varepsilon<\operatorname{dist}([c,d],\partial I)$, and put
$v_\varepsilon=\rho_\varepsilon*v\in C^\infty([c,d];\mathbb H)$. Then $Av_\varepsilon=\rho_\varepsilon*(Av)$ and $Av_\varepsilon'=(Av_\varepsilon)'=\rho_\varepsilon*(Av)'$.
Since $A$ is self-adjoint and the inner product is symmetric, $\frac d{dt}\langle Av_\varepsilon,v_\varepsilon\rangle=\langle Av_\varepsilon',v_\varepsilon\rangle+\langle Av_\varepsilon,v_\varepsilon'\rangle
=2\langle Av_\varepsilon',v_\varepsilon\rangle$, so
$\langle Av_\varepsilon,v_\varepsilon\rangle(t)-\langle Av_\varepsilon,v_\varepsilon\rangle(s)=2\int_s^t\langle\rho_\varepsilon*(Av)',v_\varepsilon\rangle$. As $\varepsilon\to0$,
$v_\varepsilon\to v$ and $\rho_\varepsilon*(Av)'\to(Av)'$ in $L^2(c,d)$, so the right side converges uniformly in $s,t$, and
$\langle Av_\varepsilon,v_\varepsilon\rangle\to\langle Av,v\rangle$ in $L^1(c,d)$, hence a.e. along a subsequence. So for a.e. $s,t$:
$\langle Av,v\rangle(t)-\langle Av,v\rangle(s)=2\int_s^t\langle(Av)',v\rangle$. Fix such an $s$ and put $F(t):=\langle Av,v\rangle(s)+2\int_s^t\langle(Av)',v\rangle$;
exhaust $I$ by intervals (the $F$'s agree a.e., hence everywhere, on overlaps). $\square$

**F4 (chain rule).** Let $\Phi:\mathbb H\to\mathbb H$ be $C^1$ (Fréchet, $D\Phi$ norm-continuous) and $L$-Lipschitz, and let $u$ be continuous
on $I$ with $u(t)-u(s)=\int_s^tu'$, $u'\in L^1_{loc}$. Then $\Phi\circ u(t)-\Phi\circ u(s)=\int_s^tD\Phi(u(r))u'(r)\,dr$, and
$\|D\Phi(u)u'\|\le L\|u'\|$.

*Proof.* $r\mapsto D\Phi(u(r))$ is norm-continuous, so $r\mapsto D\Phi(u(r))u'(r)$ is strongly measurable and bounded by $L\|u'\|$
($\|D\Phi\|\le L$ for a Lipschitz $C^1$ map). $F(t):=\Phi(u(t))-\int_s^tD\Phi(u)u'$ is absolutely continuous ($\Phi\circ u$ is, since
$\|\Phi(u(t))-\Phi(u(s))\|\le L\int_s^t\|u'\|$). At a.e. $t$, $u$ is differentiable with derivative $u'(t)$ (F1) and $t$ is a Lebesgue point of
$D\Phi(u)u'$; there the classical chain rule gives $F'(t)=0$. For every $e$, $\langle F,e\rangle$ is a scalar AC function with zero
derivative a.e., hence constant. $\square$

**F5 (Fourier analysis on $L^2(\mathbb R;\mathbb H_{\mathbb C})$).** $\hat u(\omega)=\int u(t)e^{-i\omega t}dt$; Plancherel holds
($\|\hat u\|_2^2=2\pi\|u\|_2^2$; apply the scalar theorem to the coordinates in an orthonormal basis of the closed span of the range);
if $u\in H^1(\mathbb R;\mathbb H_{\mathbb C})$ then $\widehat{u'}=i\omega\hat u$. For a norm-continuous bounded $m:\mathbb R\to\mathcal L(\mathbb H_{\mathbb C})$,
$T_mu:=\mathcal F^{-1}(m\hat u)$ has $\|T_m\|_{L^2\to L^2}\le\sup\|m\|$.

**F6 (averaging lemma; Campanato–Morrey type, own proof).** Let $J=(c,d)$, $0<h_0<(d-c)/4$, $1\le p<\infty$, $\sigma\in(1/p,1]$, and let
$y\in L^p(J;\mathbb H)$ satisfy $\|\Delta_hy\|_{L^p(c,d-h)}\le Mh^\sigma$ for $0<h\le h_0$. Then $y$ agrees a.e. on $J':=(c,d-2h_0)$ with a
function $\hat y$ such that $\|\hat y(t)-\hat y(s)\|\le C_{\sigma,p}M|t-s|^{\sigma-1/p}$ for $s,t\in J'$, $|t-s|\le h_0$.

*Proof.* For $t\in J'$ and $0<r\le h_0$ let $y_r(t):=r^{-1}\int_0^ry(t+u)\,du$ (continuous in $t$). Since
$r^{-1}\int_0^r=r^{-1}\int_0^{r/2}[y(t+u)+y(t+u+r/2)]du$, Hölder's inequality gives
$\|y_r(t)-y_{r/2}(t)\|=\|r^{-1}\int_0^{r/2}\Delta_{r/2}y(t+u)\,du\|\le r^{-1}(r/2)^{1-1/p}M(r/2)^\sigma\le Mr^{\sigma-1/p}$. Summing over
$r_k=h_02^{-k}$, $(y_{r_k}(t))_k$ is uniformly Cauchy; its limit $\hat y$ is continuous, $\hat y=y$ a.e. (Lebesgue points), and
$\|\hat y-y_{r_k}\|_\infty\le C'Mr_k^{\sigma-1/p}$. For $s<t$ in $J'$ with $t-s\le h_0$ pick $k$ with $r_k/2<t-s\le r_k$; then
$\|y_{r_k}(t)-y_{r_k}(s)\|\le r_k^{-1}\int_0^{r_k}\|\Delta_{t-s}y(s+u)\|du\le r_k^{-1/p}M(t-s)^\sigma\le Mr_k^{\sigma-1/p}$, so
$\|\hat y(t)-\hat y(s)\|\le(2C'+1)Mr_k^{\sigma-1/p}\le C_{\sigma,p}M(t-s)^{\sigma-1/p}$. $\square$

## 3. D1 — VALID (own proof; constant independent of $A$) (written 01:41 PT)
**Claim.** If $\operatorname{Lip}(\mathcal G)\le\gamma<1$, every solution agrees a.e. with a continuous function, lies in
$H^1_{loc}((0,\infty);\mathbb H)$, and $\|x'\|_{L^2(t_0-h/2,t_0+h/2)}\le C(\gamma)h^{-1/2}\|x\|_\infty$ whenever $(t_0-h,t_0+h)\subset(0,\infty)$, with
$C(\gamma)=2\sqrt2\,(1+\gamma)/(1-\gamma)$, independent of $A$ and $\mathbb H$.

*Proof.* Let $b$ be the continuous representative of $Ax$ (F1): $b(t)-b(s)=\int_s^t(-x+\mathcal G(x))$. Since $\|\mathcal G(u)\|\le\gamma\|u\|$,
$\|-x(r)+\mathcal G(x(r))\|\le(1+\gamma)R$ a.e., so $\|b(t)-b(s)\|\le(1+\gamma)R|t-s|$.

Fix $\tau>0$ and put $v:=\Delta_\tau x$ on $(0,\infty)$. Then $v\in L^\infty$, $Av=\Delta_\tau b$ a.e., so $Av\in H^1_{loc}((0,\infty);\mathbb H)$ with
$$(Av)'=-v+q,\qquad q:=\mathcal G(x(\cdot+\tau))-\mathcal G(x(\cdot)),\qquad\|q\|\le\gamma\|v\|,\qquad\|Av(t)\|\le(1+\gamma)R\tau\quad\text{a.e.}$$
By F3, $\langle Av,v\rangle$ agrees a.e. with a locally AC function $F$ with
$$F'=2\langle-v+q,v\rangle\le-2(1-\gamma)\|v\|^2,\qquad|F|\le\|Av\|\,\|v\|\le(1+\gamma)R\tau\,\|v\|\qquad\text{a.e.}$$
(the second bound is just Cauchy–Schwarz). Let $\psi:\mathbb R\to[0,1]$ be Lipschitz with $\operatorname{supp}\psi=[c,d]\subset(0,\infty)$.
Since $\psi^2F$ is AC on $[c,d]$ and vanishes at $c,d$, $\int\psi^2F'=-\int(\psi^2)'F$, hence
$$2(1-\gamma)\int\psi^2\|v\|^2\le\int2\psi|\psi'|\,|F|\le2(1+\gamma)R\tau\int\psi|\psi'|\,\|v\|\le2(1+\gamma)R\tau\,\|\psi'\|_{L^2}\Big(\int\psi^2\|v\|^2\Big)^{1/2}.$$
All integrals are finite, so
$$\Big(\int\psi^2\|\Delta_\tau x\|^2\Big)^{1/2}\le\frac{1+\gamma}{1-\gamma}\,R\,\tau\,\|\psi'\|_{L^2}\qquad(\tau>0).\tag{3.1}$$
Given $(t_0-h,t_0+h)\subset(0,\infty)$, take $\psi=1$ on $[t_0-\frac h2,t_0+\frac h2]$, $\psi=0$ off $[t_0-\frac{3h}4,t_0+\frac{3h}4]$, linear in
between; $\operatorname{supp}\psi\subset[\frac h4,\infty)$ and $\|\psi'\|_{L^2}^2=2\cdot\frac h4\cdot\frac{16}{h^2}=\frac8h$. By (3.1),
$\|\tau^{-1}\Delta_\tau x\|_{L^2(t_0-h/2,t_0+h/2)}\le2\sqrt2\frac{1+\gamma}{1-\gamma}Rh^{-1/2}$ for all $\tau>0$, and F2 gives
$x\in H^1(t_0-\frac h2,t_0+\frac h2)$ with the stated bound. Finitely many such intervals cover any compact subset of $(0,\infty)$; the
continuous representatives agree on overlaps. $\square$

*Remarks.* (i) Only boundedness and self-adjointness of $A$ are used, and $A$ enters only through F3; nothing about range, kernel or
commutation. (ii) For $\gamma\le\frac14$ this is (a local form of) NZ steps 1–2; NZ Remark 1.2 states that $\gamma<1$ works "with essentially
no change", without details; the proof above is the detail. (iii) The bound is local: $\|\Delta_\tau b(t)\|\le(1+\gamma)\tau\,
\operatorname{ess\,sup}_{[t,t+\tau]}\|x\|$, and only $t\in\operatorname{supp}\psi$ and $\tau<h/4$ matter (F2 needs small $\tau$ only), so
$\|x\|_\infty$ may be replaced by $\operatorname{ess\,sup}_{(t_0-h,t_0+h)}\|x\|$. (Boundedness on $(0,\infty)$ is still part of the definition of a
solution.)

## 4. D2 — VALID (own proof) (written 01:42 PT)
**Claim.** $\|P_0\|\le\gamma<1$, $m(\omega)=(i\omega A+I-P_0)^{-1}$: $m(\omega)$ exists; $\|m\|\le(1-\gamma)^{-1}$, $\|\omega m'\|\le C(1-\gamma)^{-2}$,
$\|\omega^2m''\|\le C(1-\gamma)^{-3}$; $T_m$ is bounded on $L^p(\mathbb R;\mathbb H)$, $1<p<\infty$, with norm $\le C_p(1-\gamma)^{-3}$, uniformly in $A,P_0$.
(No self-adjointness, normality or commutation of $P_0$ is used.)

**4.1 Invertibility.** Work on $\mathbb H_{\mathbb C}$; $T(\omega):=i\omega A+I-P_0$. For $v\in\mathbb H_{\mathbb C}$, $\langle Av,v\rangle\in\mathbb R$, so
$\operatorname{Re}\langle T(\omega)v,v\rangle=\|v\|^2-\operatorname{Re}\langle P_0v,v\rangle\ge(1-\gamma)\|v\|^2$, hence $\|T(\omega)v\|\ge(1-\gamma)\|v\|$:
$T(\omega)$ is injective with closed range. $T(\omega)^*=-i\omega A+I-P_0^*$ satisfies the same bound, so $(\operatorname{Ran}T(\omega))^\perp=\ker T(\omega)^*=0$.
So $T(\omega)$ is bijective and $\|m(\omega)\|\le(1-\gamma)^{-1}$. Restricted to $\mathbb H$ (if $\omega=0$) or as a complex operator, this is the claim.

**4.2 Derivatives (exact identities).** $\omega\mapsto T(\omega)$ is affine, so $m$ is real-analytic in operator norm, $m'=-m(iA)m$,
$m''=2m(iA)m(iA)m$. Since $i\omega A=T(\omega)-(I-P_0)$,
$$m(\omega)\,(i\omega A)=I-m(\omega)(I-P_0)=:Q(\omega),\qquad\|Q(\omega)\|\le1+\frac{1+\gamma}{1-\gamma}=\frac2{1-\gamma},$$
$$\omega m'=-Q\,m,\qquad\omega^2m''=2Q^2m,\qquad\text{generally }\ \omega^km^{(k)}=(-1)^kk!\,Q^km .$$
Hence $\|\omega m'\|\le2(1-\gamma)^{-2}$, $\|\omega^2m''\|\le8(1-\gamma)^{-3}$, $\|\omega^km^{(k)}\|\le k!\,2^k(1-\gamma)^{-k-1}$, for all $\omega\in\mathbb R$, all $A=A^*$,
all $\|P_0\|\le\gamma$. Put $N:=\sup_\omega(\|m\|+\|\omega m'\|+\|\omega^2m''\|)\le11(1-\gamma)^{-3}$.

**4.3 Imported theorem (Benedek–Calderón–Panzone; stated as Theorem `thm:BCP` of the verified paper; BCP 1962, Grafakos,
*Classical Fourier Analysis* §5.6, Rubio de Francia–Ruiz–Torrea 1986).** Let $\mathbb E$ be a Hilbert space, $T$ bounded on
$L^2(\mathbb R;\mathbb E)$ with norm $\le N_0$, and $K:\mathbb R\setminus\{0\}\to\mathcal L(\mathbb E)$ continuous in operator norm such that
(a) for every bounded compactly supported $u\in L^2(\mathbb R;\mathbb E)$, $Tu(t)=\int K(t-s)u(s)\,ds$ for a.e. $t\notin\operatorname{supp}u$;
(b) $\int_{|t|>2|s|}\|K(t-s)-K(t)\|\,dt\le B$ for every $s\ne0$.
Then $T$ is of weak type (1,1) and $\|Tu\|_p\le C(N_0+B)(p-1)^{-1}\|u\|_p$ for $1<p\le2$, $u\in L^2\cap L^p$, $C$ absolute.

**4.4 Checking (a), (b) for $T_m$, $\mathbb E=\mathbb H_{\mathbb C}$ (the kernel is not explicit, since $P_0$ and $A$ need not commute; all bounds come from
$N$).** Fix an even $\phi\in C_c^\infty$, $0\le\phi\le1$, $\operatorname{supp}\phi\subset\{\frac12\le|\omega|\le2\}$, $\sum_{j\in\mathbb Z}\phi(2^{-j}\omega)=1$ for
$\omega\ne0$ ($\phi=\chi-\chi(2\cdot)$ with $\chi$ even, $=1$ on $[-1,1]$, supported in $[-2,2]$, nonincreasing on $[0,\infty)$). Let
$c_\phi:=\max_{k\le2}\|\phi^{(k)}\|_\infty$, $\phi_j:=\phi(2^{-j}\cdot)$, $m_j:=m\phi_j$ (norm-$C^\infty$, supported in $2^{j-1}\le|\omega|\le2^{j+1}$, a set of
measure $3\cdot2^j$), and $K_j(t):=\frac1{2\pi}\int m_j(\omega)e^{i\omega t}d\omega$ (Bochner integral in $\mathcal L(\mathbb H_{\mathbb C})$). The
homogeneous decomposition ($j\in\mathbb Z$) is what makes the bounds uniform in $A$: $m'$ itself is of size $\|A\|$ near $0$, but $\omega m'$ is not.
- (K1) $\|K_j(t)\|\le\frac1{2\pi}\int\|m_j\|\le N2^j$. Integrating by parts twice, $t^2K_j(t)=-\frac1{2\pi}\int m_j''e^{i\omega t}d\omega$, and on the support
  $\|m_j''\|\le\|m''\|\phi_j+2\|m'\||\phi_j'|+\|m\||\phi_j''|\le(4+5c_\phi)N2^{-2j}$ (use $\|m^{(k)}(\omega)\|\le N|\omega|^{-k}$, $|\omega|\ge2^{j-1}$). Hence
  $\|K_j(t)\|\le c_1N\min\{2^j,2^{-j}t^{-2}\}$.
- (K2) $K_j'(t)=\frac1{2\pi}\int i\omega m_je^{i\omega t}$, and $(\omega m_j)''=\omega m_j''+2m_j'$ has norm $\le c'N2^{-j}$ on the support; so
  $\|K_j'(t)\|\le c_2N\min\{2^{2j},t^{-2}\}$.
- (K3) $\sum_j\min\{2^j,2^{-j}t^{-2}\}\le4/|t|$, so $K:=\sum_jK_j$ converges in operator norm, uniformly on $\{|t|\ge\delta\}$; $K$ is norm-continuous on
  $\mathbb R\setminus\{0\}$ and $\|K(t)\|\le4c_1N/|t|$.
- (b) Fix $s\ne0$; $I_j:=\int_{|t|>2|s|}\|K_j(t-s)-K_j(t)\|dt$. If $2^j|s|\le1$: $K_j(t-s)-K_j(t)=-\int_0^1K_j'(t-\theta s)s\,d\theta$ and
  $|t-\theta s|\ge|t|/2$, so $I_j\le c_2N|s|\int_{\mathbb R}\min\{2^{2j},4t^{-2}\}dt=8c_2N|s|2^j$; the sum over these $j$ is $\le16c_2N$. If $2^j|s|>1$:
  $I_j\le2\int_{|u|>|s|}\|K_j(u)\|du\le4c_1N2^{-j}|s|^{-1}$; the sum over these $j$ is $\le8c_1N$. So (b) holds with $B=(16c_2+8c_1)N$.
- (a) Let $u$ be bounded with compact support. By Plancherel and dominated convergence ($0\le\sum_{|j|\le J}\phi_j\le1$, $\to1$ for $\omega\ne0$),
  $\sum_{|j|\le J}T_{m_j}u\to T_mu$ in $L^2$. Each $K_j$ is in $L^1(\mathbb R;\mathcal L(\mathbb H_{\mathbb C}))$ by (K1), and its Fourier transform is $m_j$
  (scalar Fourier inversion for $\langle K_j(\cdot)v,w\rangle$, both sides integrable), so $T_{m_j}u=K_j*u$ (Fubini). If
  $\operatorname{dist}(t,\operatorname{supp}u)\ge\delta$, then $\sum_j\|K_j(t-s)\|\le4c_1N/\delta$ on $\operatorname{supp}u$, so $\sum_{|j|\le J}K_j*u(t)\to\int K(t-s)u(s)ds$
  by dominated convergence. The $L^2$ limit and the pointwise limit agree a.e.; take $\delta=1/k$, $k\in\mathbb N$.

**4.5 Conclusion.** $N_0=\sup\|m\|\le(1-\gamma)^{-1}$ (F5). BCP gives $\|T_m\|_{p\to p}\le C'N(p-1)^{-1}$ for $1<p\le2$ on $L^2\cap L^p$. For $p>2$:
the $L^2$-adjoint of $T_m$ is $T_{m^*}$ with $m(\omega)^*=(i\omega(-A)+I-P_0^*)^{-1}$, of the same form ($-A$ self-adjoint, $\|P_0^*\|\le\gamma$), so
by duality ($\|w\|_p=\sup|\int\langle w,v\rangle|$ over $v\in L^2\cap L^{p'}$, $\|v\|_{p'}\le1$) $\|T_m\|_{p\to p}\le C'N(p-1)$. Thus
$$\|T_m\|_{L^p\to L^p}\le C_0\max\{p,(p-1)^{-1}\}\,N\le C_p(1-\gamma)^{-3},$$
with $C_0$ absolute: uniform in $\mathbb H$, $A$, $P_0$. $T_m$ maps $\mathbb H$-valued functions to $\mathbb H$-valued ones: with $J$ the conjugation of
$\mathbb H_{\mathbb C}$, $Jm(\omega)J=m(-\omega)$ because $A,P_0$ are real, and $\widehat u(-\omega)=J\widehat u(\omega)$ for real $u$. $\square$

*Cross-check by a second imported theorem.* Weis (Math. Ann. 319 (2001), Thm 3.4): if $X,Y$ are UMD spaces and $M\in C^1(\mathbb R\setminus\{0\};\mathcal L(X,Y))$
with $\{M(t)\}$ and $\{tM'(t)\}$ $R$-bounded, then $M$ is an $L^p(\mathbb R;X)\to L^p(\mathbb R;Y)$ multiplier, $1<p<\infty$. Hilbert spaces are UMD (with
UMD constants independent of the space), and in a Hilbert space a bounded family is $R$-bounded with $R$-bound $\le\sqrt2\sup\|M\|$
(orthogonality of Rademacher sums plus Kahane; in a Hilbert space $\mathbb E\|\sum\varepsilon_kT_kx_k\|^2=\sum\|T_kx_k\|^2$; cf. Arendt–Bu, Math. Z. 240 (2002); the Hilbert-space case goes back to J. Schwartz,
CPAM 14 (1961)). With 4.2 this gives the better bound $C_p(1-\gamma)^{-2}$. I rely on 4.3–4.5, whose hypotheses I verified in full.

*Remark (scaling).* $m$ depends on $(\omega,A)$ only through $\omega A$, so the dilation $t\mapsto\lambda t$ maps $T_m$ for $A$ to $T_m$ for $\lambda A$
isometrically on $L^p$; uniformity in $A$ is therefore equivalent to uniformity in $\|A\|=1$, and the homogeneous decomposition respects this.

## 5. D3 — VALID (own proof) (written 01:47 PT)
**Claim.** If $\mathcal G\in C^1$ (Fréchet, $D\mathcal G$ norm-continuous) and $\sup\|D\mathcal G\|\le\gamma<1$, then every solution has
$x'\in L^p_{loc}((0,\infty);\mathbb H)$ for every $p<\infty$.

**5.1 The differentiated equation.** By the mean value inequality ($\mathbb H$ convex), $\operatorname{Lip}(\mathcal G)\le\gamma$, so D1 applies: $x$ is
continuous, $x\in H^1_{loc}$, $y:=x'\in L^2_{loc}$, and $\|x(t)\|\le R$ for all $t$. Put $P(t):=D\mathcal G(x(t))$: norm-continuous on $(0,\infty)$,
$\|P(t)\|\le\gamma$. By F4, $\mathcal G\circ x$ is locally AC with $(\mathcal G\circ x)'=Py$. By F1, $(Ax)'=Ay$, so $Ay=-x+\mathcal G\circ x$ a.e.; hence $Ay$ has
a representative in $H^1_{loc}$ and
$$(Ay)'=-y+P(t)y,\qquad\|Ay\|\le(1+\gamma)R,\qquad\|\Delta_h(Ay)\|\le(1+\gamma)\|\Delta_hx\|\quad\text{a.e.}\tag{5.1}$$

**5.2 Lemma L (frozen coefficients).** Let $2\le p<\infty$, $\|P_0\|\le\gamma$, $m:=(i\omega A+I-P_0)^{-1}$, and
$K:=\max\{(1-\gamma)^{-1},\|T_m\|_{L^p\to L^p}\}<\infty$ (D2). Let $W\subset\mathbb R$ be bounded and $Q:W\to\mathcal L(\mathbb H)$ strongly measurable with
$\|Q(t)-P_0\|\le1/(2K)$ on $W$. If $w\in L^2(\mathbb R;\mathbb H)$ vanishes off $W$, $Aw\in H^1(\mathbb R;\mathbb H)$ and $(Aw)'+w-Qw=F$ a.e., with
$F\in L^2\cap L^p(\mathbb R;\mathbb H)$, then $w\in L^p$ and $\|w\|_p\le2K\|F\|_p$.

*Proof.* Put $(\mathcal Bu)(t):=\mathbf 1_W(t)(Q(t)-P_0)u(t)$; $\|\mathcal B\|_{L^r\to L^r}\le1/(2K)$ for $r\in\{2,p\}$. The equation reads
$(Aw)'+w-P_0w=F+\mathcal Bw$, so by F5 $(i\omega A+I-P_0)\hat w=\widehat{F+\mathcal Bw}$, i.e. $w=T_m(F+\mathcal Bw)$. The map
$\Phi(u):=T_m(F+\mathcal Bu)$ is a contraction with factor $\frac12$ both on $X:=L^2\cap L^p$ (norm $\max\{\|\cdot\|_2,\|\cdot\|_p\}$) and on $L^2$.
Its fixed point in $X$ is also its unique fixed point in $L^2$, and $w\in L^2$ is a fixed point; so $w\in X$ and
$\|w\|_p\le K\|F\|_p+\frac12\|w\|_p$. No a priori $L^p$ information on $w$ is used. $\square$

**5.3 Proof of D3.** Fix $p\in[2,\infty)$ and $t_1>0$; let $P_0:=P(t_1)$ and $K$ as in Lemma L. By norm-continuity of $P$ choose
$\delta\in(0,\min\{1,t_1/5\})$ with $\|P(s)-P(t_1)\|\le1/(2K)$ for $|s-t_1|\le4\delta$. Take $\chi\in C_c^\infty((t_1-2\delta,t_1+2\delta))$,
$0\le\chi\le1$, $\chi=1$ on $[t_1-\delta,t_1+\delta]$, and $w:=\chi y$ (zero elsewhere), $W:=[t_1-2\delta,t_1+2\delta]$. Then $w\in L^2(\mathbb R;\mathbb H)$,
$Aw=\chi Ay\in H^1(\mathbb R;\mathbb H)$ and, by (5.1), $(Aw)'+w-P(t)w=F:=\chi'Ay$, with $\|F\|\le\|\chi'\|_\infty(1+\gamma)R$ supported in $W$.
Lemma L ($Q=P|_W$) gives $\|y\|_{L^p(t_1-\delta,t_1+\delta)}\le2K(1+\gamma)R\|\chi'\|_{L^p}$. Finitely many such intervals cover a compact
subset of $(0,\infty)$; $p<2$ follows from $p=2$. $\square$

*Remarks.* (i) Norm continuity of $D\mathcal G$ is used exactly once: to make $\sup_{|s-t_1|\le4\delta}\|P(s)-P(t_1)\|$ small (see §8.3).
(ii) The result is qualitative: $\delta$ depends on the modulus of continuity of $t\mapsto D\mathcal G(x(t))$, i.e. on $x$ and $\mathcal G$.
(iii) No smallness of $\gamma$: for Lipschitz $\mathcal G$ the coefficient $B(t)$ of the paper's Theorem 7 (`thm:sobolev`) is merely measurable
and must be absorbed globally (hence $\gamma\le\gamma_p$); for $C^1$ $\mathcal G$ it is continuous and is absorbed after freezing, for every
$\gamma<1$. Only the frozen multiplier needs D2's uniformity in $P_0$ (non-normal, not commuting with $A$).

## 6. D4 — VALID (own proof, all $\alpha\in(0,1]$; independent second proof for $\alpha>\frac12$) (written 01:47 PT)
**Claim.** If in addition $\|D\mathcal G(u)-D\mathcal G(v)\|\le H_\rho\|u-v\|^\alpha$ for $\|u\|,\|v\|\le\rho$ (every $\rho$), $\alpha\in(0,1]$, then
$x\in C^1((0,\infty);\mathbb H)$, $x'$ is locally $\theta$-Hölder for every $\theta<\alpha$, and $x$ is locally Lipschitz.

**6.1 Hölder continuity of $P$.** By D3, for every $q<\infty$ and compact $I\subset(0,\infty)$,
$\|x(t)-x(s)\|\le\|y\|_{L^q(I)}|t-s|^{1-1/q}$, so (all $x(t)$ lie in the $R$-ball)
$\|P(t)-P(s)\|\le H_R\|y\|_{L^q(I)}^\alpha|t-s|^{\sigma}$, $\sigma:=\alpha(1-1/q)$, for $s,t\in I$.

**6.2 Difference quotients of $y=x'$.** Fix $\theta<\alpha$ and choose $q,p\in[2,\infty)$ with $\sigma-1/p>\theta$. Fix $t_1$ and let
$P_0,K,\delta,\chi,W$ be as in 5.3 (for this $p$), $I:=[t_1-4\delta,t_1+4\delta]$. For $0<h\le\delta$ put $w_h:=\chi\,\Delta_hy$. Then $w_h\in L^2$ vanishes off
$W$, $Aw_h=\chi\Delta_h(Ay)\in H^1(\mathbb R;\mathbb H)$, and from (5.1), using $P(t+h)y(t+h)-P(t)y(t)=P(t+h)\Delta_hy(t)+(\Delta_hP)(t)y(t)$,
$$(Aw_h)'+w_h-P(t+h)w_h=F_h:=\chi'\,\Delta_h(Ay)+\chi\,(\Delta_hP)\,y .$$
Here $\|P(t+h)-P_0\|\le1/(2K)$ for $t\in W$ ($|t+h-t_1|\le3\delta$), and by (5.1) and 6.1
$\|F_h\|_{L^p}\le(1+\gamma)\|\chi'\|_{L^p}\|y\|_{L^q(I)}h^{1-1/q}+H_R\|y\|_{L^q(I)}^\alpha\|y\|_{L^p(I)}h^\sigma\le M_1h^\sigma$ (D3 gives
$\|y\|_{L^p(I)},\|y\|_{L^q(I)}<\infty$; $F_h\in L^2$ likewise). Lemma L with $Q(t)=P(t+h)$:
$$\|\Delta_hy\|_{L^p(t_1-\delta,t_1+\delta)}\le\|w_h\|_p\le2KM_1h^\sigma\qquad(0<h\le\delta).$$

**6.3 Conclusion.** F6 on $J=(t_1-\delta,t_1+\delta)$ with $h_0=\delta/4$: $y$ agrees a.e. on $(t_1-\delta,t_1+\delta/2)\ni t_1$ with a
$(\sigma-1/p)$-Hölder function. Continuous representatives agree on overlaps, so $y$ has a continuous representative $\hat y$ on
$(0,\infty)$, locally $\theta$-Hölder. Since $x(t)-x(s)=\int_s^t\hat y$, $x\in C^1((0,\infty);\mathbb H)$ with $x'=\hat y$, and $x$ is locally Lipschitz.
$\theta<\alpha$ was arbitrary. $\square$

**6.4 Second proof for $\alpha>\frac12$ (energy only; uses neither D2 nor D3).** Here "$x$ locally $\eta$-Hölder" means
$\|x(t)-x(s)\|\le L_I|t-s|^\eta$ on compact $I\subset(0,\infty)$.

*Step E.* If $x$ is locally $\eta$-Hölder, $\eta\in(0,1]$, then $\|\Delta_\tau y\|_{L^2(I)}\le C_I\tau^{\alpha\eta}$ for small $\tau$. Indeed $v:=\Delta_\tau y$ satisfies
$(Av)'=-v+P(t+\tau)v+(\Delta_\tau P)y$ (as in 6.2); by F3, $F'=2\langle(Av)',v\rangle\le-2(1-\gamma)\|v\|^2+2\|\Delta_\tau P\|\|y\|\|v\|$ with
$\|\Delta_\tau P\|\le H_RL^\alpha\tau^{\alpha\eta}$, and $|F|\le\|Av\|\|v\|$ with $\|Av\|=\|\Delta_\tau(Ay)\|\le(1+\gamma)L\tau^\eta$. The cutoff argument of §3 gives
$(1-\gamma)\|\psi v\|_2\le(1+\gamma)L\tau^\eta\|\psi'\|_2+H_RL^\alpha\tau^{\alpha\eta}\|y\|_{L^2(\operatorname{supp}\psi)}$.

*Step F.* If $\|\Delta_\tau y\|_{L^2}\le M\tau^s$ locally with $s<\frac12$, then $x$ is locally $(\frac12+s)$-Hölder: in the proof of F6,
$\|y_r(t)-y_{r/2}(t)\|\le Mr^{s-1/2}$, so summing upward from $r$ to a fixed $r_0$, $\|y_r(t)\|\le Cr_0^{-1/2}\|y\|_{L^2}+C'Mr^{s-1/2}$, and
$\|x(t+r)-x(t)\|=r\|y_r(t)\|\le C''r^{1/2+s}$. If $s>\frac12$, F6 ($p=2$) makes $y$ continuous.

*Iteration.* D1 gives $\eta_0=\frac12$. Steps E, F give $\eta_{k+1}=\frac12+\alpha\eta_k$ as long as $\alpha\eta_k<\frac12$ (lower $\eta_k$ slightly to avoid
$\alpha\eta_k=\frac12$). While $\alpha\eta_k<\frac12$, $\eta_{k+1}-\eta_k=\frac12-(1-\alpha)\eta_k>\frac12-\frac{1-\alpha}{2\alpha}=\frac{2\alpha-1}{2\alpha}>0$, so after finitely
many steps $\alpha\eta_k>\frac12$, $y$ is continuous, $x\in C^1$ and locally Lipschitz, and then Step E with $\eta=1$ gives $x'\in C^{\alpha-1/2}_{loc}$.
For $\alpha\le\frac12$ the iteration stalls at $\eta_*=\frac1{2(1-\alpha)}$, $\alpha\eta_*\le\frac12$ ($L^2$-Besov regularity of order $\le\frac12$ does not give
continuity); this is why the main proof uses the $L^p$ theory of D2. The two proofs agree where both apply.

**6.5 Consequence for the sheet.** For every bounded self-adjoint $A$, every $\mathcal G$ with $\mathcal G(0)=0$, $\sup\|D\mathcal G\|<1$ and
$D\mathcal G$ $\alpha$-Hölder on bounded sets ($\alpha>0$), every bounded weak solution is $C^1$ on $(0,\infty)$, hence locally Lipschitz: there
are no non-Lipschitz examples in this class. Item (v) (C¹ $\mathcal G$, non-Lipschitz solutions) is therefore sharp on the Hölder scale of
$D\mathcal G$: its modulus along the singular curve is logarithmic (paper, Remark `rem:C1`(b)), and no power modulus is possible.

## 7. D5 — VALID (written 01:50 PT)
$A=0$ is bounded self-adjoint; $\mathcal G=\mathrm{Id}$ is linear, $\mathcal G(0)=0$, $\operatorname{Lip}=\sup\|D\mathcal G\|=1$, and $D\mathcal G\equiv I$ is constant
(Hölder of every order). For $v\ne0$, $x:=v\mathbf 1_{(0,1)}\in L^\infty$, $Ax=0\in H^1_{loc}$ and $(Ax)'=0=-x+\mathcal G(x)$: a solution. It has no
continuous representative (essential limits $v$ and $0$ at $t=1$), so it is not in $W^{1,1}_{loc}$: the conclusions of D1, D3, D4 all fail
at $\gamma=1$, even with $\mathcal G\in C^\infty$. In D2, $m(\omega)=(I-P_0)^{-1}$ does not exist for $A=0$, $P_0=I$. (Every bounded measurable $x$
is a solution here; this is also the paper's example, line 147 and the proof of Corollary `cor:threshold`.) $\square$

## 8. Consistency, operator-norm vs strong continuity, literature (written 01:50 PT)
**8.1 Item (v) (Theorem A, Corollary `cor:C1`: $\mathcal G\in C^1$, $\sup\|D\mathcal G\|\le\gamma$, non-Lipschitz solution).** D1: the solution is
continuous and $H^1_{loc}$ — consistent. D3: Theorem A(v) gives $c_1(\log_2\frac1{|t-1|})^{1/2}\le\|x'(t)\|\le c_2(\log_2\frac1{|t-1|})^{1/2}$, which
lies in every $L^p_{loc}$, $p<\infty$; so D3 is consistent, and item (v) shows that $p=\infty$ cannot be reached in D3.
D4: Remark `rem:C1`(b) says $D\mathcal G$ has only a logarithmic modulus of continuity at $x(1)$ along the curve; D4 says that no
$C^{1,\alpha}$ nonlinearity (with $\sup\|D\mathcal G\|<1$) can produce a non-Lipschitz solution at all — consistent, and it explains why the
construction cannot be pushed to $C^{1,\alpha}$.

**8.2 Item (vi) (Theorem 9 (`thm:power`), Corollary `cor:threshold`: Lipschitz $\mathcal G$, $\|x'(t)\|\ge c|t-1|^{-\beta}$, $\beta\ge c_*\gamma^2$).** D1: the
example is $H^1_{loc}$ since $\beta=\log_2\kappa<\frac14$ — consistent. D3 does not apply ($\mathcal G$ is only Lipschitz, obtained by Kirszbraun).
Conversely D3 implies that the data $f(x(t))=g(t)$ of that curve admit **no** extension to a $C^1$ map with $\sup\|D\mathcal G\|<1$ (otherwise
$x'\in L^p_{loc}$ for all $p$, contradicting $x'\notin L^{1/\beta}$); this agrees with Remark `rem:C1`(c), where the paper notes that its
$C^1$-extension mechanism fails for this curve. So the threshold phenomenon $c_0/p\le\gamma_p^{\rm opt}\le C/\sqrt p$ is specific to Lipschitz
$\mathcal G$; for $C^1$ nonlinearities the threshold is $1$ for every $p$ (D3), and D5 shows $\gamma=1$ is excluded.

*A wording issue in the verified paper (for the coordinator; not an error in any theorem).* After Theorem 7 (`thm:sobolev`) (line 619):
"The same proof with $\mathcal G\in C^1$ and $\sup\|D\mathcal G\|\le\gamma_p$ gives nothing more, since $B(t)$ is then $D\mathcal G(x(t))$, still only a
bounded measurable family". This is true of that proof, but $B(t)=D\mathcal G(x(t))$ is then norm-continuous (as $x$ is continuous), and a
frozen-coefficient version of the proof gives $x'\in L^p_{loc}$ for all $p<\infty$ and all $\gamma<1$ (D3). The sentence should not suggest
that $C^1$ is no better than Lipschitz.

**8.3 Does D4 need $D\mathcal G$ continuous in operator norm, or only strongly?**
- D4 needs nothing beyond its Hölder hypothesis, and the Hölder hypothesis may be read in the weakest sense: if $\mathcal G$ is Fréchet
  differentiable and for all $w,z$ and $\|u\|,\|v\|\le\rho$, $|\langle(D\mathcal G(u)-D\mathcal G(v))w,z\rangle|\le C_{w,z,\rho}\|u-v\|^\alpha$, then the
  family $\{(D\mathcal G(u)-D\mathcal G(v))/\|u-v\|^\alpha\}$ is weakly bounded, hence (uniform boundedness principle, twice) bounded in operator
  norm: $D\mathcal G$ is norm-$\alpha$-Hölder on bounded sets, in particular norm-continuous. So "strongly Hölder" = "norm Hölder" here, and D4
  holds as stated. (D4's proof uses norm continuity of $t\mapsto D\mathcal G(x(t))$ through D3 and Lemma L, but that is automatic.)
- D3 is where the distinction matters. Its proof uses norm continuity of $t\mapsto D\mathcal G(x(t))$ (to freeze). If $D\mathcal G$ is only strongly
  continuous, (5.1) still holds (the chain rule F4 only needs strong measurability of $t\mapsto P(t)y(t)$), but Lemma L cannot be applied.
  I do not know whether D3 holds then: **open in my analysis**. A hint that it might fail: for the curve of Theorem 9 (`thm:power`) the rank-one
  "natural jet" $D(x(t))=\langle\cdot,x'(t)\rangle g'(t)/\|x'(t)\|^2$ (the analogue of Lemma `lem:jet`) is bounded, and as far as I checked it
  converges to $0$ strongly but not in norm as $t\uparrow1$ ($x'(t)/\|x'(t)\|\rightharpoonup0$, while $\|g'(t)\|/\|x'(t)\|\not\to0$). Whether a Fréchet
  differentiable $\mathcal G$ with strongly continuous derivative and $\sup\|D\mathcal G\|<1$ extends such data is a separate extension problem
  that I did not attempt.
- D1, D2 involve no continuity of $D\mathcal G$.

**8.4 Literature check.** (Sources in `/tmp/lit`, not in the repository.)
- NZ = Nazarov–Zumbrun, KRM 15 (2022), arXiv 2203.14862. Theorem 1.3 assumes $\mathcal G\in C^\infty$. Remark 1.2: $\gamma\le\frac14$ can be relaxed
  to $\gamma<1$ "with essentially no change". Remark 1.4: "For $\mathcal G\in C^r$, we obtain instantaneous $H^r_{loc}/C^{r-1}_{loc}$ smoothing by the same
  argument." For $r=1$ this is the qualitative part of D1 (for $C^1$, not Lipschitz, $\mathcal G$); $C^1$ solutions need $r=2$. §5 states, citing
  PZ1 and Z1, that $(i\omega A+\mathrm{Id})^{-1}$ is an $L^p$ multiplier for $1<p<\infty$ but not for $p=1,\infty$ — the case $P_0=0$ of D2. NZ
  contains neither D3 (any $p>2$ from $C^1$) nor D4 ($C^1$ from $C^{1,\alpha}$), nor uniformity of the multiplier bound in $A$.
- Z1 = Zumbrun, arXiv 1612.06489, §"Details/counterexamples": symbol $(i\omega\Gamma_0-\mathrm{Id})^{-1}$, $\Gamma_0$ self-adjoint, bounds
  $|\mathcal R|\le C$, $|\mathcal R'|\le C_2(1+|\omega|)^{-1}$, "Mikhlin–Hörmander" gives $L^p$, $1<p<\infty$ (again $P_0=0$). PZ1 = Pogan–Zumbrun,
  arXiv 1607.03028, Hypothesis (S): $\Gamma,E$ bounded, $\Gamma$ self-adjoint one-to-one, $E$ self-adjoint boundedly invertible, $2\pi i\omega\Gamma-E$
  uniformly invertible. In §4 (equation labelled `Mikhlin-Hormander` and the sentence after it) PZ1 notes $\sup\|R_{\Gamma,E}\|<\infty$,
  $\sup|\omega|\|R_{\Gamma,E}'\|<\infty$ for $R_{\Gamma,E}=(2\pi i\omega\Gamma-E)^{-1}$ and applies the Mikhlin–Hörmander theorem to get $L^p$ boundedness,
  $1<p<\infty$; Example 4.7 shows failure on $L^\infty$. Since $\Gamma$ and $E$ need not commute, this is D2 qualitatively for **self-adjoint**
  $P_0$ ($E=P_0-I$), without explicit dependence on $\gamma$ or uniformity in $A$. PZ2 = Pogan–Zumbrun, arXiv 1701.04443: convolution
  representation of $(\Gamma\partial_x+I)^{-1}$, $\Gamma$ self-adjoint. None of these treats a non-self-adjoint (non-normal) $P_0$, which D3 and
  D4 need ($D\mathcal G(x(t))$ is not self-adjoint in general), and none treats regularity of $C^1$ or $C^{1,\alpha}$ nonlinear problems beyond $H^1$.
- The verified paper (`paper/nonsmooth-decay/main.tex`): Lemma `lem:multiplier` ($P_0=0$), Theorem 7 (`thm:sobolev`) (Lipschitz, $\gamma\le\gamma_p$),
  Remark `rem:C1`(b) and §`s:open` pose the $C^{1,\alpha}$ question; it does not contain D3 or D4.
- Three bibliographic citation databases (queried 2026-12-21) list **no** work citing NZ; two web searches found no other source for D3
  or D4.
- Tools (all standard): Benedek–Calderón–Panzone, PNAS 48 (1962) 356–365; J. Schwartz, CPAM 14 (1961) 785–799 (Hilbert-space-valued
  Calderón–Zygmund); Weis, Math. Ann. 319 (2001) 735–758, Thm 3.4; Arendt–Bu, Math. Z. 240 (2002) 311–343 (bounded = $R$-bounded exactly in
  Hilbert spaces); freezing of coefficients for non-autonomous maximal regularity: Prüss–Schnaubelt, J. Math. Anal. Appl. 256 (2001) 405–430,
  Arendt–Chill–Fornaro–Poupaud, J. Differential Equations 237 (2007) 1–26.
- Status: D1 — known in substance (NZ Remark 1.2 + the paper's Lemma `lem:NZH1`); the explicit $A$-independent $h^{-1/2}$ form is a routine
  rewriting. D2 — the case $P_0=0$ is stated in Z1, NZ §5 and the verified paper, and the self-adjoint (non-commuting) case qualitatively
  in PZ1 §4; general accretive $P_0$ with bounds uniform in $A$ is a routine extension (4.1–4.2).
  D3, D4 — **not found in the literature**; new as far as I can tell, with standard methods.

## 9. Numerics (evidence only) (written 01:59 PT)
Script `code_blind_B/check_D2.py` (numpy; run with `nice -n 10`, 2 threads, 311 s); output `code_blind_B/check_D2_output.txt`, data
`code_blind_B/check_D2_results.json` (10 KB). Random self-adjoint $A$ with eigenvalues $\pm10^{U}$ over up to 12 decades (in half the cases a
quarter of them $=0$), and $P_0$ of six kinds normalised to $\|P_0\|=\gamma$: Gaussian, orthogonal, Jordan shift, rank one, and two kinds built in
the eigenbasis of $A$ to couple its scales (a scale-reversing permutation; a nilpotent chain through the scales). None of these commutes
with $A$; the kernel part also includes the commuting calibration case $P_0=\gamma I$.
- *Multiplier bounds* (324 instances, $n\in\{2,5,12\}$, 601 frequencies in $\pm[10^{-9},10^9]\cup\{0\}$). Identities of 4.2 confirmed by finite
  differences (error $\le1.4\cdot10^{-4}$ relative to the bounds). Maxima:

  | $\gamma$ | $\max\|m\|(1-\gamma)$ (bound 1) | $\max\|\omega m'\|(1-\gamma)^2$ (bound 2) | $\max\|\omega^2m''\|(1-\gamma)^3$ (bound 8) |
  |---|---|---|---|
  | 0.5 | 1.0000 | 0.250 | 0.192 |
  | 0.9 | 1.0000 | 0.075 | 0.0146 |
  | 0.99 | 1.0000 | 0.0050 | 0.000085 |
- *Kernel* (42 instances, $n=8$, $A$ invertible, scale ratios up to $4\cdot10^5$; $K(t)$ from the eigen-decomposition of $A^{-1}(I-P_0)$, whose
  Fourier transform matches $m$ to $\le1.6\cdot10^{-9}$, eigenvector condition numbers $\le4\cdot10^2$). $S:=\sup_t|t|\|K(t)\|$,
  $B:=\sup_s\int_{|t|>2|s|}\|K(t-s)-K(t)\|dt$ (40 values of $|s|$ per sign, log grid):

  | $\gamma$ | $\max S(1-\gamma)$ | $\max B(1-\gamma)$ |
  |---|---|---|
  | 0.5 | 0.368 ($P_0=\gamma I$) | 0.480 ($P_0=\gamma I$) |
  | 0.9 | 0.368 ($P_0=\gamma I$) | 0.459 (scale-reversing) |
  | 0.99 | 0.368 ($P_0=\gamma I$) | 0.454 ($P_0=\gamma I$) |

  For $P_0=\gamma I$ one computes $S=1/(e(1-\gamma))$ exactly and $B\ge1/(4(1-\gamma))$ per scale, so the empirical order $(1-\gamma)^{-1}$ is attained.
  No dependence on the spread of scales of $A$ or on non-normality is visible. The proven $(1-\gamma)^{-3}$ (or $(1-\gamma)^{-2}$ via Weis) is
  not sharp in these samples; I did not chase this.

## 10. Verdicts and weakest points (written 01:59 PT)
| Claim | Verdict | Where |
|---|---|---|
| D1 ($H^1_{loc}$, $C(\gamma)h^{-1/2}$ bound, Lipschitz $\mathcal G$) | **VALID** — own complete proof; $C(\gamma)=2\sqrt2(1+\gamma)/(1-\gamma)$, independent of $A$, $\mathbb H$ | §3 |
| D2 (frozen multiplier, Mikhlin bounds, $L^p$ norm $\le C_p(1-\gamma)^{-3}$ uniformly) | **VALID** — own proof (exact identities give constants 1, 2, 8) + BCP, hypotheses checked | §4 |
| D3 ($C^1$ $\mathcal G$ $\Rightarrow$ $x'\in L^p_{loc}$, all $p<\infty$) | **VALID** — own proof (freezing + Lemma L) | §5 |
| D4 ($C^{1,\alpha}$ $\Rightarrow$ $x\in C^1$, $x'\in C^{\theta}_{loc}$ for $\theta<\alpha$, locally Lipschitz) | **VALID** — own proof for all $\alpha\in(0,1]$; second, energy-only proof for $\alpha>\frac12$ | §6 |
| D5 (failure at $\gamma=1$: $A=0$, $\mathcal G=\mathrm{Id}$, $x=v\mathbf 1_{(0,1)}$) | **VALID** | §7 |

*Norm vs strong continuity (asked in the brief).* D4 needs no continuity assumption beyond its Hölder hypothesis, and that hypothesis
is automatically in operator norm: strong or even weak $\alpha$-Hölder continuity of $D\mathcal G$ on bounded sets implies norm $\alpha$-Hölder
continuity by the uniform boundedness principle. D3 uses norm continuity of $t\mapsto D\mathcal G(x(t))$; with $D\mathcal G$ only strongly
continuous, D3 is not decided by my analysis (§8.3).

*Consistency.* D1–D5 agree with items (v), (vi) and with every verified statement of the paper (§8.1–8.2). D4 settles the sheet's open
question: there are no non-Lipschitz bounded solutions with $\mathcal G\in C^{1,\alpha}$, $\sup\|D\mathcal G\|<1$, for any bounded self-adjoint $A$.
One sentence of the paper (line 619, after Theorem 7) understates the $C^1$ case (§8.2).

*Weakest points of my own proofs.*
1. D2's $L^p$ bound rests on an imported theorem (Benedek–Calderón–Panzone, vector-valued Calderón–Zygmund). I checked its hypotheses
   (norm-continuous kernel off $0$, representation off the support, Hörmander condition with $B\lesssim N$) through a homogeneous
   dyadic decomposition. The operator-valued bookkeeping (Fourier inversion of $K_j$, Fubini in (a)) is reduced to scalar facts and written
   tersely.
2. D3 and D4 depend on D2 through Lemma L (the frozen multiplier with non-normal $P_0$). For $\alpha>\frac12$, D4 also has the independent
   energy proof §6.4. For $\alpha\le\frac12$ there is no independent check.
3. The standard vector-valued facts F1–F5 (Sobolev/AC functions, energy identity, chain rule, Plancherel) are sketched, not proved in full.
   F6 (averaging lemma) is my own short proof; its interval bookkeeping is the place to check.
4. D3 is qualitative (the window $\delta$ depends on the modulus of continuity of $t\mapsto D\mathcal G(x(t))$). That suffices for the claim, but
   gives no uniform bound.
5. The novelty statement for D3 and D4 rests on a limited search: NZ, PZ1, PZ2, Z1, the verified paper, three citation databases (no
   works citing NZ) and two web searches.
