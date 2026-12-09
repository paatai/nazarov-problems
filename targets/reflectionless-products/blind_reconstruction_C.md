# Blind reconstruction C — reflectionless-products (N060), third pass

Level reached: 1

**Read:** `targets/ROLES.md`, `targets/reflectionless-products/blind_statements_C.md`, `targets/reflectionless-products/AUDIT.md`,
`paper/reflectionless-products/main.tex` (version 2). **Not read:** `constructor_C.md`, `audit_hostile_C.md`, `code_C/`.
Code and outputs: `code_blind_C/` (numerical checks only; no step of any proof below depends on them).

## Verdicts

| | verdict | extra hypothesis |
|---|---|---|
| R1 (concentric spheres; uniqueness of $\kappa^*$; non-product) | **proved** | none |
| R2 (continuity, $\kappa^*>1$, limits, growth exponents) | **proved** | none |
| R3 (Theorem L family not reflectionless for $\kappa\in(\beta,1+\frac\beta2]$) | **proved** (corollary of R4) | none |
| R4 (self-similar half-line measures: $\kappa\ge1+\frac\beta2$, equality only for $c\,t_+^{\beta/2}dt$) | **proved** | none (as stated: (H1) when $\kappa\ge\beta$) |

Paper results cited (version 2): definitions of §1.2 (pairing (1.1)–(1.2), restricted growth, $k$, $\ell_\nu$, admissible points,
the field $W_\nu$, (H1)); Lemma `lem:pointwise`; Theorem `thm:I`(ii); Theorem `thm:K`; Theorem `thm:L`(i),(iii) and Lemma
`lem:geometric`. Literature used: Riesz composition formula, Gauss/Gegenbauer formulas, Stirling's formula, the series for $\psi=\Gamma'/\Gamma$,
the Poisson summation formula, uniqueness of Fourier–Stieltjes coefficients on the circle, the minimum principle.

Notation: $\beta=s-d+1\in(0,1)$, $k(t)=\operatorname{sign}(t)|t|^{-\beta}$, $k(0)=0$; $L=\log\lambda$; $\omega_n=2\pi n/L$;
$|S^{d-1}|=\omega_{d-1}$; $\log\Gamma$ is the principal branch on $\mathbb C\setminus(-\infty,0]$.

---

## 0. Two Mellin multipliers

### 0.1 The half-line multiplier

For $z\in\mathbb C$ put $R(z)=\Gamma(z)/\Gamma(z+1-\beta)$ and
$$M(z)=\Gamma(1-\beta)\,[R(z)-R(\beta-z)]=B(z,1-\beta)-B(\beta-z,1-\beta).$$
Using $1/\Gamma(z+1-\beta)=-\Gamma(\beta-z)\sin\pi(z-\beta)/\pi$ and $1/\Gamma(1-z)=\Gamma(z)\sin(\pi z)/\pi$,
$$M(z)=-c'_\beta\,\Gamma(z)\Gamma(\beta-z)\sin\pi\big(z-\tfrac\beta2\big),\qquad c'_\beta=\tfrac2\pi\Gamma(1-\beta)\cos\tfrac{\pi\beta}2>0, \tag{0.1}$$
(this is $-h(z)$ in the notation of the paper's Lemma `lem:powerfield`), and with $\Gamma(\beta-z)=\Gamma(1+\beta-z)/(\beta-z)$ and the reflection
formula for $\sin\pi(z-\beta/2)$,
$$M(z)=\frac{\pi c'_\beta}{z-\beta}\cdot\frac{\Gamma(z)\,\Gamma(1+\beta-z)}{\Gamma(z-\frac\beta2)\,\Gamma(1+\frac\beta2-z)}. \tag{0.2}$$
In the strip $0<\operatorname{Re}z<1+\beta$, $M$ is meromorphic with a single simple pole at $z=\beta$ (residue $1$), and zeros at
$\beta/2$ and $1+\beta/2$. On the real axis, by (0.1), $M>0$ on $(\beta,1+\frac\beta2)$ and $M<0$ on $(1+\frac\beta2,1+\beta)$.

**Lemma 0.1 (Mellin identity).** Let $\beta<\kappa<1+\beta$, $p=\kappa-\beta\in(0,1)$, and $H(u)=e^{-pu}\,[1+k(e^u-1)]$, $u\in\mathbb R$
(so $H(0)=1$ because $k(0)=0$). Then $H\in L^1(\mathbb R)$ and $\widehat H(\omega)=\int H(u)e^{-i\omega u}du=M(\kappa+i\omega)$.

*Proof.* As $u\to+\infty$, $H(u)=O(e^{-pu})$; as $u\to-\infty$, $1+k(e^u-1)=1-(1-e^u)^{-\beta}=O(e^u)$, so $H=O(e^{(1-p)u})$; near $0$,
$|H(u)|\le C|u|^{-\beta}$. With $z=\kappa+i\omega$ and $v=e^{-u}$:
$\widehat H(\omega)=\int_0^\infty[v^{-\beta}+k(1-v)]v^{z-1}dv$ (since $k((1-v)/v)=v^\beta k(1-v)$). Split at $v=1$:
$\int_0^1[v^{-\beta}+(1-v)^{-\beta}]v^{z-1}dv=\frac1{z-\beta}+B(z,1-\beta)$ (needs $\operatorname{Re}z>\beta$), and, with $v=1/w$,
$\int_1^\infty[v^{-\beta}-(v-1)^{-\beta}]v^{z-1}dv=\int_0^1w^{a-1}[1-(1-w)^{-\beta}]dw$, $a=\beta-z$, $\operatorname{Re}a>-1$. The last integral is
analytic in $\operatorname{Re}a>-1$ and equals $\frac1a-B(a,1-\beta)$ for $\operatorname{Re}a>0$; the right side is analytic in $\operatorname{Re}a>-1$ (the pole of
$B(a,1-\beta)$ at $a=0$ has residue $1$), so they agree. Summing, $\widehat H=B(z,1-\beta)-B(\beta-z,1-\beta)=M(z)$. $\square$

The even part is explicit: for $u\ne0$,
$$H_e(u):=\tfrac12[H(u)+H(-u)]=\cosh(pu)-\frac{\sinh((\kappa-\frac\beta2)|u|)}{(2\sinh\frac{|u|}2)^{\beta}}, \tag{0.3}$$
which extends continuously to $u=0$ with $H_e(0)=1=H(0)$, decays exponentially (like $e^{-pu}+e^{-(1-p)|u|}$), and
$\widehat{H_e}(\omega)=\operatorname{Re}M(\kappa+i\omega)$.

**Lemma 0.2 (decay).** For $\kappa$ in a compact subset of $(\beta,1+\beta)$ and $|\omega|\ge1$:
$|M(\kappa+i\omega)|\le C|\omega|^{\beta-1}$ and $|\operatorname{Re}M(\kappa+i\omega)|\le C|\omega|^{\beta-2}$.

*Proof.* Stirling: $\log\Gamma(w+a)-\log\Gamma(w+b)=(a-b)\log w+O(|w|^{-1})$ uniformly in $|\arg w|\le\pi-\delta$. Apply it in (0.2) to
$\Gamma(z)/\Gamma(z-\frac\beta2)$ ($w=z$) and $\Gamma(1+\beta-z)/\Gamma(1+\frac\beta2-z)$ ($w=-z$). For $\omega\to+\infty$:
$\log M=\text{const}+\frac\beta2(\log z+\log(-z))-\log z+O(\omega^{-1})$, and $\arg z=\frac\pi2+O(\omega^{-1})$, $\arg(-z)=\arg z-\pi$. Hence
$|M|\asymp\omega^{\beta-1}$ and $\arg M=-\frac\pi2+O(\omega^{-1})$, so $\operatorname{Re}M=|M|\sin(\arg M+\frac\pi2)=O(\omega^{\beta-2})$; $\omega\to-\infty$ by conjugation. $\square$

**Lemma P (positivity).** (a) $\operatorname{Re}M(\beta+i\omega)>0$ for $\omega\ne0$. (b) $\operatorname{Re}M(1+\frac\beta2+i\omega)>0$ for $\omega\ne0$, and
$M(1+\frac\beta2)=0$. (c) $\operatorname{Re}M(z)>0$ for $\beta<\operatorname{Re}z<1+\frac\beta2$.

*Proof.* Fix $\omega>0$ and let $\phi(x)=\operatorname{Im}\log\Gamma(x+i\omega)$, $x\ge0$. Then $\phi'(x)=\operatorname{Im}\psi(x+i\omega)=\sum_{n\ge0}\frac{\omega}{(n+x)^2+\omega^2}>0$ is
strictly decreasing on $[0,\infty)$, and $\phi(x+1)-\phi(x)=\arg(x+i\omega)\in(0,\frac\pi2]$ (from $\log\Gamma(w+1)=\log\Gamma(w)+\log w$, exact for the principal
branches). Also $\operatorname{Im}\log\Gamma(x-i\omega)=-\phi(x)$.

(a) In (0.2) at $z=\beta+i\omega$ all four Gamma arguments have positive real part, and $1/(z-\beta)=e^{-i\pi/2}/\omega$. So $M=\pi c'_\beta\,\omega^{-1}e^{\Phi}$ with
$$\operatorname{Im}\Phi=-\tfrac\pi2+\int_{\beta/2}^{\beta}\phi'-\int_{1-\beta/2}^{1}\phi' .$$
The two intervals have length $\beta/2$, and the second is the first shifted by $1-\beta>0$, so the bracket is $>0$; and it is
$<\int_{\beta/2}^{\beta}\phi'<\int_0^1\phi'=\phi(1)-\phi(0)=\frac\pi2$. Hence $\operatorname{Im}\Phi\in(-\frac\pi2,0)$ and $\operatorname{Re}M>0$. $\omega<0$: conjugate.

(b) At $z=1+\frac\beta2+i\omega$, (0.1) gives $M=c'_\beta\,i\sinh(\pi\omega)\,|\Gamma(1+\frac\beta2+i\omega)|^2/D$ with $D=(\frac\beta2-1-i\omega)(\frac\beta2-i\omega)$, hence
$$\operatorname{Re}M(1+\tfrac\beta2+i\omega)=c'_\beta(1-\beta)\,\omega\sinh(\pi\omega)\,\frac{|\Gamma(1+\frac\beta2+i\omega)|^2}{|D|^2}>0\quad(\omega\ne0).$$

(c) $u=\operatorname{Re}M$ is harmonic in the open strip $S=\{\beta<\operatorname{Re}z<1+\frac\beta2\}$, continuous on $\bar S\setminus\{\beta\}$, $\ge0$ on $\partial S\setminus\{\beta\}$
by (a),(b), and $u\to0$ as $|\operatorname{Im}z|\to\infty$ uniformly in $\bar S$ (Lemma 0.2, whose Stirling bound is uniform for $\operatorname{Re}z\in[\beta,1+\frac\beta2]$,
$|\operatorname{Im} z|\ge1$). Near $\beta$, $M(z)=\frac1{z-\beta}+g(z)$ with $g$ analytic, $\operatorname{Re}\frac1{z-\beta}\ge0$ on $\bar S$, and
$\operatorname{Re}g(\beta)=\lim_{\omega\to0}\operatorname{Re}M(\beta+i\omega)\ge0$ by (a). Given $\varepsilon>0$, choose $T$ with $u>-\varepsilon$ on $\bar S\cap\{|\operatorname{Im}z|\ge T\}$
and $\delta$ with $u\ge\operatorname{Re}g>-\varepsilon$ on $S\cap B(\beta,\delta)$; the minimum principle on $S\cap\{|\operatorname{Im}z|<T\}\setminus\bar B(\beta,\delta)$ gives
$u\ge-\varepsilon$ there. So $u\ge0$ on $S$, and $u>0$ by the strong minimum principle ($u\not\equiv0$, since $M>0$ on $(\beta,1+\frac\beta2)$). $\square$

### 0.2 The sphere multiplier

Let $f(r,\rho)$ be the radial component, at a point $x$ with $|x|=r$, of the field $\int K(x-y)\,d\sigma_\rho(y)$ ($r\ne\rho$), and
$f(r,r)=\frac1{2r}\int|x-y|^{1-s}d\sigma_r(y)$ (justified in §3.3: this is the principal value, because $(x-y)\cdot\hat x=|x-y|^2/(2r)$ on the
sphere). Homogeneity: $f(\lambda r,\lambda\rho)=\lambda^{-\beta}f(r,\rho)$.

**Lemma 0.3 (sphere fields).** (i) $f(1,\rho)>0$ for $0<\rho\le1$ and $f(1,\rho)<0$ for $\rho>1$.
(ii) $c\rho^{d-1}\le f(1,\rho)\le C\rho^{d-1}$ for $\rho\le\frac12$; $c\rho^{-1-\beta}\le-f(1,\rho)\le C\rho^{-1-\beta}$ for $\rho\ge2$;
$|f(1,\rho)|\le C|1-\rho|^{-\beta}$ for $\frac12\le\rho\le2$; $f(1,\cdot)$ is continuous on $(0,\infty)\setminus\{1\}$.

*Proof.* (i) $P(x)=\int|x-y|^{1-s}d\sigma_\rho(y)$ is radial, smooth off $\{|x|=\rho\}$, and $\Delta P>0$ there, because
$\Delta|z|^{1-s}=(1-s)(d-1-s)|z|^{-1-s}=(s-1)\beta|z|^{-1-s}>0$. Writing $P=\tilde P(r)$, $(r^{d-1}\tilde P')'=r^{d-1}\Delta P>0$, and
$f(r,\rho)=\tilde P'(r)/(1-s)$ since $\nabla_x|x-y|^{1-s}=(1-s)K(x-y)$. On $(0,\rho)$, $r^{d-1}\tilde P'$ increases from $0$, so $\tilde P'>0$ and $f<0$.
On $(\rho,\infty)$ it increases to $0$ ($|\tilde P'|\lesssim r^{-s}$), so $\tilde P'<0$ and $f>0$. And $f(1,1)>0$ by definition.
(ii) Small $\rho$: $(x-y)\cdot\hat x\ge\frac12$ and $\frac12\le|x-y|\le\frac32$. Large $\rho$: $f(1,\rho)=\rho^{-\beta}G(1/\rho)$, where $G(r)$ is the radial
field of $\sigma_1$ at radius $r<1$. $G$ is smooth on $[0,\frac12]$ with $G(0)=0$, $G<0$ on $(0,\frac12]$ by (i), and $G'(0)=-\beta\omega_{d-1}/d<0$
(because $G=\tilde P'/(1-s)$ and $d\,\tilde P''(0)=\Delta P(0)=(s-1)\beta\omega_{d-1}$). Near $\rho=1$: $|(x-y)\cdot\hat x|\le|x-y|$ and
$\int|x-y|^{-s}d\sigma_\rho(y)\asymp|1-\rho|^{d-1-s}$. $\square$

(Cross-check, not used: the Gegenbauer average $\frac1{\omega_{d-1}}\int|re_1-\theta|^{1-s}d\sigma(\theta)={}_2F_1(\frac{s-1}2,\frac\beta2;\frac d2;r^2)$ gives
$f(1,\rho)=-\frac{\beta\omega_{d-1}}d\rho^{-1-\beta}{}_2F_1(\frac{s+1}2,1+\frac\beta2;1+\frac d2;\rho^{-2})$ for $\rho>1$ and
$f(1,\rho)=\omega_{d-1}\rho^{d-1}[{}_2F_1(\frac{s-1}2,\frac\beta2;\frac d2;\rho^2)+\frac\beta d\rho^2{}_2F_1(\frac{s+1}2,1+\frac\beta2;1+\frac d2;\rho^2)]$ for $\rho<1$.
These agree with direct quadrature to $10^{-25}$; see §5.)

**Lemma 0.4 (sphere Mellin transform).** For $1-d<\operatorname{Re}z<1+\beta$ the integral $M_d(z):=\int_0^\infty f(1,\rho)\rho^{z-1}d\rho$ converges
absolutely, and
$$M_d(z)=C_0\,\frac{\Gamma(\frac{z+d-1}2)\,\Gamma(\frac{1+\beta-z}2)}{\Gamma(\frac{1-z}2)\,\Gamma(\frac{z+d+1-\beta}2)},\qquad C_0=\frac{\pi^{d/2}\Gamma(1-\frac\beta2)}{\Gamma(\frac{s+1}2)}>0.$$

*Proof.* Absolute convergence follows from Lemma 0.3(ii). Take $1-d<\operatorname{Re}z<\beta-1$ (a nonempty range). By polar coordinates and Fubini, which applies
because $\int_0^\infty\rho^{\operatorname{Re}z-1}\int|K(x-y)|d\sigma_\rho d\rho<\infty$ there, $M_d(z)$ is the radial component at $e_1$ of
$\int K(x-y)|y|^{z-1}dy=\frac1{1-s}\nabla_x\int|x-y|^{1-s}|y|^{z-1}dy$ (differentiation under the integral is dominated). By the Riesz composition
formula $\int|x-y|^{a-d}|y|^{b-d}dy=\pi^{d/2}\frac{\Gamma(\frac a2)\Gamma(\frac b2)\Gamma(\frac{d-a-b}2)}{\Gamma(\frac{d-a}2)\Gamma(\frac{d-b}2)\Gamma(\frac{a+b}2)}|x|^{a+b-d}$, with $a=2-\beta$ and $b=z+d-1$ (valid since
$0<\operatorname{Re}(a+b)<d$), the potential is $c(z)|x|^{1-\beta+z}$. Its radial derivative at $|x|=1$ is $(1-\beta+z)c(z)$. Simplifying with
$(z+1-\beta)\Gamma(\frac{\beta-1-z}2)=-2\Gamma(\frac{1+\beta-z}2)$ and $\frac{s-1}2\Gamma(\frac{s-1}2)=\Gamma(\frac{s+1}2)$ gives the formula. Both sides are analytic in
$1-d<\operatorname{Re}z<1+\beta$, so they agree on the whole strip. $\square$

**Corollary 0.5.** (a) $M_d(1)=0$; $M_d(\kappa)>0$ for $1-d<\kappa<1$ and $M_d(\kappa)<0$ for $1<\kappa<1+\beta$ (sign of $1/\Gamma(\frac{1-\kappa}2)$).
(b) $\operatorname{Re}M_d(1+i\omega)>0$ for $\omega\ne0$. (c) $|\operatorname{Re}M_d(\kappa+i\omega)|\le C|\omega|^{\beta-2}$ for $|\omega|\ge1$, uniformly for $\kappa$ in compact
subsets of $(1-d,1+\beta)$.

*Proof.* (b) Let $\tau=\omega/2>0$ and $\phi(x)=\operatorname{Im}\log\Gamma(x+i\tau)$ as above. All Gamma arguments at $z=1+i\omega$ have real part $\ge0$, and
$\Gamma(-i\tau)$ is finite. So
$$\arg M_d(1+i\omega)=-\Big[\int_{d/2}^{d/2+1-\beta/2}\phi'\Big]-\Big[\int_0^{\beta/2}\phi'\Big]\in(-\tfrac\pi2,0),$$
because both brackets are positive and, $\phi'$ being strictly decreasing and $d/2>\beta/2$, their sum is $<\int_{\beta/2}^{1}\phi'+\int_0^{\beta/2}\phi'=\phi(1)-\phi(0)=\frac\pi2$.
(c) Same Stirling computation as Lemma 0.2: $|M_d|\asymp|\omega|^{\beta-1}$ and $\arg M_d=\mp\frac\pi2+O(|\omega|^{-1})$. $\square$

---

## 1. R4 — proof

Let $\lambda>1$, $0<\kappa<1+\beta$, $\nu\ne0$ locally finite on $[0,\infty)$ with $\nu(\lambda E)=\lambda^\kappa\nu(E)$, and (H1) if $\kappa\ge\beta$. Assume $\nu$ is
$k$-reflectionless (this includes restricted growth; in fact restricted growth is automatic for $\kappa<1+\beta$). Put $p=\kappa-\beta$.

*Preliminaries.* $\nu(\{0\})=\lambda^\kappa\nu(\{0\})$ forces $\nu(\{0\})=0$, so $\nu((1,\lambda])>0$ and $\nu((\lambda^m,\lambda^{m+1}])=\lambda^{m\kappa}\nu((1,\lambda])>0$ for all
$m\in\mathbb Z$. Thus $\nu$ is not a single atom. Change of variables: $\int\varphi(\tau)\,d\nu(\tau)=\lambda^\kappa\int\varphi(\lambda\sigma)\,d\nu(\sigma)$, and $\nu$-null sets are
invariant under $t\mapsto\lambda^{\pm1}t$. Put $C_1=\int_{(1/\lambda,1]}\sigma^{-\beta}d\nu(\sigma)\in(0,\infty)$.

**Step 1 (scaling of the field).** If $t$ is admissible then so is $\lambda t$, and $W(\lambda t)=\lambda^{p}(W(t)+C_1)$, where $W=W_\nu$.
Indeed, substituting $\tau=\lambda\sigma$ in the absolutely convergent integral (1.3) and using $k(\lambda x)=\lambda^{-\beta}k(x)$:
$W(\lambda t)=\lambda^{p}\int[k(t-\sigma)-k(-\sigma)1_{\{\sigma>1/\lambda\}}]d\nu(\sigma)=\lambda^p[W(t)-\int_{(1/\lambda,1]}k(-\sigma)d\nu]$, and $k(-\sigma)=-\sigma^{-\beta}$.
The admissibility integral transforms the same way. (For $\nu=\nu_{\lambda,\kappa}$ this is Lemma `lem:geometric`(b), where $C_1=1$.)

**Step 2 ($\kappa<\beta$).** $\int_{[1,\infty)}\tau^{-\beta}d\nu\le\sum_{m\ge0}\lambda^{-m\beta}\lambda^{m\kappa}\nu([1,\lambda))<\infty$, so Theorem `thm:K` (no (H1) needed) gives
$\nu=c\delta_p$, which contradicts the preliminaries. So $\kappa\ge\beta$.

**Step 3 ($\kappa=\beta$).** By (H1) and Lemma `lem:pointwise`, $W=c$ $\nu$-a.e. By null-set invariance, for $\nu$-a.e. $t$ both $W(t)=c$ and
$W(\lambda t)=c$, so Step 1 gives $c=c+C_1$, a contradiction. So $\kappa>\beta$.

**Step 4 (the homogeneous field, $\beta<\kappa<1+\beta$).** By (H1) and Lemma `lem:pointwise`, $W=c$ $\nu$-a.e., and as in Step 3,
$c=\lambda^p(c+C_1)$, i.e. $c=c_*:=\lambda^pC_1/(1-\lambda^p)$. Since $\kappa>\beta$,
$S_0:=\int_{(0,1]}\tau^{-\beta}d\nu=\sum_{m\ge0}\lambda^{m\beta-m\kappa}C_1=\lambda^pC_1/(\lambda^p-1)=-c_*<\infty$. Hence, at every admissible $t>0$,
$$V(t):=W(t)-c_*=\int\big[k(t-\tau)+\tau^{-\beta}\big]\,d\nu(\tau)\quad\text{(absolutely convergent)},\qquad V=0\ \ \nu\text{-a.e.}$$
Log coordinates: let $\rho$ be the image of $t^{-\kappa}d\nu(t)$ under $t=e^x$. Then $\rho$ is $L$-periodic, $d\nu=e^{\kappa x}d\rho$, $\rho_0:=\rho|_{[0,L)}$ is
finite and nonzero, and $\rho$ has the same null sets as the image of $\nu$. Since $k(e^x-e^y)=e^{-\beta y}k(e^{x-y}-1)$,
$$V(e^x)=e^{px}\int H(x-y)\,d\rho(y)=e^{px}\int H^{\rm per}(x-y)\,d\rho_0(y),\qquad H^{\rm per}(u)=\sum_{m\in\mathbb Z}H(u+mL),$$
with $H$ as in Lemma 0.1, and with $H(0)=1$ matching the convention $k(0)=0$ for atoms.

**Step 5 (energy identity).** Set $E=\int_{[0,L)}e^{-px}V(e^x)\,d\rho_0(x)$. Then $E=0$ by Step 4. The double integral
$\iint_{[0,L)^2}\sum_m|H(x-y+mL)|\,d\rho_0\,d\rho_0=\int_{[1,\lambda)}t^{-p-\kappa}\int|k(t-\tau)+\tau^{-\beta}|\,d\nu(\tau)\,d\nu(t)$ is finite. For $\tau\in[\lambda^{-1},\lambda^2]$ use
(H1) on that interval; for $\tau<\lambda^{-1}$ use $\int_{(0,1]}\tau^{-\beta}d\nu<\infty$; for $\tau>\lambda^2$ use $|k(t-\tau)+\tau^{-\beta}|\le C\tau^{-1-\beta}$ and restricted
growth. So Fubini and the symmetry $x\leftrightarrow y$ give
$$0=E=\iint H^{\rm per}_e(x-y)\,d\rho_0(x)\,d\rho_0(y),\qquad H^{\rm per}_e(u)=\sum_mH_e(u+mL).$$
On the diagonal (atoms of $\rho_0$), $H^{\rm per}_e(0)=1+\sum_{m\ne0}H(mL)=H^{\rm per}(0)$, because $H_e(0)=1=H(0)$. $H^{\rm per}_e$ is continuous by (0.3), and its
Fourier coefficients $L^{-1}\widehat{H_e}(\omega_n)=L^{-1}\operatorname{Re}M(\kappa+i\omega_n)$ are absolutely summable by Lemma 0.2. So its Fourier series converges
uniformly to it, and
$$0=E=\frac1L\sum_{n\in\mathbb Z}\operatorname{Re}M(\kappa+i\omega_n)\,|\tilde\rho(n)|^2,\qquad\tilde\rho(n)=\int_{[0,L)}e^{-i\omega_nx}d\rho_0(x). \tag{1.1}$$

**Step 6 (conclusion).** If $\beta<\kappa<1+\frac\beta2$: by Lemma P(c) every term of (1.1) is $\ge0$, and the $n=0$ term is
$L^{-1}M(\kappa)\rho_0([0,L))^2>0$, a contradiction. Hence $\kappa\ge1+\frac\beta2$.
If $\kappa=1+\frac\beta2$: $M(\kappa)=0$ and, by Lemma P(b), $\operatorname{Re}M(\kappa+i\omega_n)>0$ for $n\ne0$. So $\tilde\rho(n)=0$ for all $n\ne0$. By uniqueness of
Fourier–Stieltjes coefficients on $\mathbb R/L\mathbb Z$, $\rho_0$ is a constant multiple $c$ of Lebesgue measure, so $\rho=c\,dx$ and $d\nu=c\,e^{\kappa x}dx=c\,t^{\kappa-1}dt=c\,t_+^{\beta/2}dt$.
Conversely, $c\,t_+^{\beta/2}dt$ is self-similar for every $\lambda$, satisfies (H1) and is $k$-reflectionless (Theorem `thm:I`(ii)), so the equality case
occurs. $\square$

*Remarks.* (1) Every hypothesis is used: Theorem K covers $\kappa<\beta$ without (H1); (H1) is used through Lemma `lem:pointwise` and in Step 5;
$\kappa<1+\beta$ gives $H\in L^1$. (2) For atomic $\nu$ the diagonal of $\rho_0\otimes\rho_0$ has positive mass. The identity $H_e(0)=H(0)=1$ (the continuous
extension of the even kernel equals the value forced by $k(0)=0$) is exactly what makes (1.1) valid for such $\nu$.

## 2. R3 — proof

$\nu_{\lambda,\kappa}=\sum_j\lambda^{-j\kappa}\delta_{\lambda^{-j}}$ is nonzero, locally finite, supported in $[0,\infty)$, and satisfies $\nu(\lambda E)=\lambda^\kappa\nu(E)$
(it is $\sum_{q\in G_\lambda}q^\kappa\delta_q$). For $\kappa\in(\beta,1+\frac\beta2]$ it satisfies (H1) (Theorem `thm:L`(i), since $\kappa>\frac\beta2$). If it were $k$-reflectionless, R4 would
give $\kappa\ge1+\frac\beta2$, and at $\kappa=1+\frac\beta2$ it would give $\nu=c\,t_+^{\beta/2}dt$, which is impossible for a purely atomic measure. So it is not
$k$-reflectionless. Together with Theorem `thm:L`(iii) ($\kappa\le\beta$), every $k$-reflectionless $\nu_{\lambda,\kappa}$ with $0<\kappa<1+\beta$ has
$\kappa\in(1+\frac\beta2,1+\beta)$. $\square$

(Independent quantitative form, not needed: here $\rho=\sum_m\delta_{mL}$, $\tilde\rho\equiv1$, and Step 4 gives
$D(\kappa)=W(\lambda)-W(1)=(\lambda^p-1)V(1)=\frac{\lambda^p-1}{L}\sum_n\operatorname{Re}M(\kappa+i\omega_n)$, which is $>0$ on $(\beta,1+\frac\beta2]$ by Lemma P.
Numerically this identity matches the paper's series for $D$ (Lemma `lem:geometric`(c)) to $10^{-18}$; see §5.)

## 3. R1 — proof

Let $\lambda>1$, $w_j=\lambda^{j\kappa}$, $r_j=\lambda^j$, $\sigma_j=\sigma_{r_j}$, $\mu=\mu_{\lambda,\kappa}=\sum_jw_j\sigma_j$, and $\kappa_H=\frac{s+2-2d}2=\frac{\beta+1-d}2$.

**3.1 Membership in the class.** $\mu$ is non-atomic. It is locally finite iff $\sum_{j\le0}w_jr_j^{d-1}<\infty$, i.e. $\kappa>1-d$. It has restricted
growth iff $\sum_{j\ge0}w_jr_j^{d-1-s-1}=\sum\lambda^{j(\kappa-1-\beta)}<\infty$, i.e. $\kappa<1+\beta$. It is diffuse if $\kappa>\frac{s+1-2d}2$: self-pairs contribute
$\asymp\lambda^{j(2\kappa+2d-1-s)}$, and cross pairs are smaller still. For $\kappa\in(\kappa_H,1+\beta)$ all three hold.

**3.2 Absolute bounds ($\kappa>\kappa_H$).** For distinct spheres $i\ne k$ at distance $\ge(1-\lambda^{-1})\max(r_i,r_k)$:
$\iint|K(x-y)|d\sigma_id\sigma_k\le C r_i^{d-1}r_k^{d-1}\max(r_i,r_k)^{-s}$. Summing, for any $k_0$,
$\sum_{i\ne k;\ i,k\le k_0}w_iw_kr_i^{d-1}r_k^{d-1}\max(r_i,r_k)^{-s}\le C\sum_{k\le k_0}\lambda^{k(2\kappa+2d-2-s)}<\infty$, because $2\kappa+2d-2-s>0$ iff $\kappa>\kappa_H$.
Likewise, for the radial fields, $\sum_b w_b|f(r_a,r_b)|<\infty$ (Lemma 0.3(ii), with $1-d<\kappa<1+\beta$), and
$\sum_{a\le k_0}w_ar_a^{d-1}\sum_bw_b|f(r_a,r_b)|\le C\sum_{a\le k_0}\lambda^{a(2\kappa+2d-2-s)}<\infty$. Here
$|f(r_a,r_b)|\lesssim r_b^{d-1}r_a^{-s}$ for $b<a$, $\lesssim r_a^{-\beta}$ for $|a-b|\le1$, and $\lesssim r_ar_b^{-1-\beta}$ for $b>a$.

**3.3 Pairing formula.** Let $F(r)=\sum_bw_bf(r,r_b)$, the radial field of $\mu$ at radius $r=r_a$, including the self-term $f(r_a,r_a)$.
*Claim:* for $\kappa\in(\kappa_H,1+\beta)$ and every $f\in{\rm Lip}_0(\mathbb R^d)$ with $\int f\,d\mu=0$,
$$\langle R(f\mu),1\rangle_\mu=-\int f(x)\,F(|x|)\,\hat x\,d\mu(x).$$
*Proof.* Choose a radial $\psi(x)=\Psi(|x|)\in{\rm Lip}_0$ equal to $1$ on $B(0,R)\supset$ a neighbourhood of ${\rm supp}f$; the value of (1.2) does not
depend on $\psi$. Expand the absolutely convergent integral (1.1) of the paper over pairs of spheres.
- *Same sphere $a$.* $H_{f,\psi}=\frac{\Psi(r_a)}2[f(y)-f(x)]$. Since $|K\,H|\le C|x-y|^{1-s}$ is integrable on $S_a\times S_a$, the integral is the limit of the
integrals over $\{|x-y|>\varepsilon\}$. There both halves converge, and antisymmetry of $K$ gives $-\Psi(r_a)\int f(x)\int_{|x-y|>\varepsilon}K(x-y)d\sigma_a(y)\,d\sigma_a(x)$.
The inner integral is $f_\varepsilon(r_a)\hat x$ with $f_\varepsilon(r)=\int_{|x-y|>\varepsilon}\frac{|x-y|^{1-s}}{2r}d\sigma_r(y)\uparrow f(r,r)$, because
$(x-y)\cdot\hat x=|x-y|^2/(2r)$. So the term is $-w_a^2\Psi(r_a)f(r_a,r_a)\int f\hat x\,d\sigma_a$.
- *Distinct spheres.* $K$ is bounded on $S_a\times S_b$; split $H$ and sum the two halves separately, which is allowed by 3.2, all pairs lying in the bounded set
${\rm supp}\,\psi\cup{\rm supp}f$. Exchanging names in one half gives $-\sum_{a\ne b}w_aw_b\Psi(r_b)f(r_a,r_b)\int f\hat x\,d\sigma_a$.
- *Far part* $\int R(f\mu)(1-\psi)d\mu$. For each sphere $b$ with $\Psi(r_b)\ne1$, Fubini on $S_b\times{\rm supp}f$ (positive distance) gives
$w_b(1-\Psi(r_b))\int_{S_b}R(f\mu)d\sigma_b=-w_b(1-\Psi(r_b))\int f(y)f(|y|,r_b)\hat y\,d\mu(y)$. The sum over $b$ converges absolutely by 3.2, since
$|f(r_a,r_b)|\lesssim r_ar_b^{-1-\beta}$.

Adding, with $\Psi(r_a)=1$ on spheres meeting ${\rm supp}f$, gives $\sum_bw_b[\Psi(r_b)+(1-\Psi(r_b))]f(r_a,r_b)=F(r_a)$, and all rearrangements are absolutely
convergent by 3.2. $\square$

**3.4 Reduction to one number.** Homogeneity gives $F(r_j)=\lambda^{j(\kappa-\beta)}F(1)$ and $F(1)=\Sigma_\lambda(\kappa):=\sum_{m\in\mathbb Z}\lambda^{m\kappa}f(1,\lambda^m)$.
If $\Sigma_\lambda(\kappa)=0$, then $F\equiv0$ on the support and $\mu$ is reflectionless by 3.3. If $\mu$ is reflectionless, test with
$f(x)=\chi(|x|)x_1/|x|$, where $\chi\in C_c^\infty((\lambda^{-1/2},\lambda^{1/2}))$ and $\chi(1)=1$. Then $f$ is Lipschitz and $\int f\,d\mu=0$, and the first component of 3.3
is $-F(1)\,\omega_{d-1}/d$, so $\Sigma_\lambda(\kappa)=0$. **Hence, for $\kappa\in(\kappa_H,1+\beta)$: $\mu_{\lambda,\kappa}$ is reflectionless iff $\Sigma_\lambda(\kappa)=0$.**

**3.5 Exactly one root.** On $(1-d,1+\beta)$, the series $\Sigma_\lambda$ and its termwise $\kappa$-derivative converge locally uniformly in $(\lambda,\kappa)$
(Lemma 0.3(ii): terms $\le C\lambda_1^{m(\kappa_2-1-\beta)}$ for $m\ge1$ and $\le C\lambda_1^{-|m|(\kappa_1+d-1)}$ for $m\le-1$). By Lemma 0.3(i), each term
$\lambda^{m\kappa}f(1,\lambda^m)$ with $m\ne0$ is strictly decreasing in $\kappa$ ($m>0$ with $f<0$; $m<0$ with $f>0$). So $\Sigma_\lambda$ is continuous and strictly
decreasing. Moreover $\Sigma_\lambda(\kappa)\ge c\sum_{m\ge1}\lambda^{-m(\kappa+d-1)}-C\to+\infty$ as $\kappa\downarrow1-d$, and
$\Sigma_\lambda(\kappa)\le C-c\sum_{m\ge1}\lambda^{m(\kappa-1-\beta)}\to-\infty$ as $\kappa\uparrow1+\beta$. So $\Sigma_\lambda$ has exactly one zero $\kappa^*(\lambda)$ in
$(1-d,1+\beta)\supset(\kappa_H,1+\beta)$.

**3.6 $\kappa^*>1$ (Poisson summation).** Let $g(u)=e^{\kappa u}f(1,e^u)$, so $\Sigma_\lambda(\kappa)=\sum_mg(mL)$ with $g(0)=f(1,1)$. Write
$q(\rho)=\int|e_1-\rho\theta|^{1-s}d\sigma(\theta)$ and $I(\rho)=\int|e_1-\rho\theta|^{-s-1}d\sigma(\theta)$. From $1-\rho\theta_1=\frac12(|e_1-\rho\theta|^2+1-\rho^2)$,
$f(1,\rho)=\frac{\rho^{d-1}}2[q(\rho)+(1-\rho^2)I(\rho)]$. The inversions $q(\rho)=\rho^{1-s}q(1/\rho)$ and $I(\rho)=\rho^{-s-1}I(1/\rho)$ give
$q(e^u)=e^{(1-s)u/2}\tilde q(u)$ and $I(e^u)=e^{-(s+1)u/2}\tilde I(u)$ with $\tilde q,\tilde I$ even, $\tilde q$ continuous, and $|\tilde I(u)|\le C|u|^{-1-\beta}$ near $0$. Hence
$$g(u)=\tfrac12e^{au}\big[\tilde q(u)-2\sinh(u)\tilde I(u)\big],\quad a=\kappa-\tfrac{s+1-2d}2,\qquad g_e(u)=\tfrac12\big[\cosh(au)\tilde q(u)-2\sinh(au)\sinh(u)\tilde I(u)\big].$$
So $g_e$ is continuous on $\mathbb R$ with $g_e(0)=\frac12q(1)=f(1,1)=g(0)$ (the second term is $O(|u|^{1-\beta})$). It decays exponentially, and
$\widehat{g_e}(\omega)=\operatorname{Re}M_d(\kappa+i\omega)$ (Lemma 0.4), which is absolutely summable over $\omega_n$ by Corollary 0.5(c). Since the sum is symmetric,
$\sum_mg(mL)=\sum_mg_e(mL)$, and the Poisson summation formula (continuous periodization with absolutely summable coefficients) gives
$$\Sigma_\lambda(\kappa)=\frac1L\sum_{n\in\mathbb Z}\operatorname{Re}M_d(\kappa+i\omega_n). \tag{3.1}$$
At $\kappa=1$: $M_d(1)=0$ and $\operatorname{Re}M_d(1+i\omega_n)>0$ for $n\ne0$ (Corollary 0.5), so $\Sigma_\lambda(1)>0$. Since $\Sigma_\lambda$ is decreasing,
$\kappa^*(\lambda)\in(1,1+\beta)\subset(\kappa_H,1+\beta)$ (note $\kappa_H<0$).

**3.7 Conclusion and non-product.** By 3.4–3.6, for each $\lambda>1$, $\mu_{\lambda,\kappa}$ is reflectionless for exactly one $\kappa\in(\kappa_H,1+\beta)$, namely
$\kappa^*(\lambda)\in(1,1+\beta)$. Suppose $\mu=T_\#(m_{d-1}\otimes\nu)$ for a rigid motion $T$. Then $\mu$, and hence ${\rm supp}\,\mu=\{0\}\cup\bigcup_jS_{\lambda^j}$, is invariant
under translation by every vector of a $(d-1)$-dimensional subspace $V\ne0$. Take $v\in V\setminus\{0\}$ and $x\in S_1$ with $x\perp v$. Then
$|x+tv|^2=1+t^2|v|^2$ takes every value in $[1,\infty)$, whereas the radii of ${\rm supp}\,\mu$ in $[1,\infty)$ form the countable set $\lambda^{\mathbb N}$. This is a contradiction.
So $\mu_{\lambda,\kappa^*}$ answers Problem `prob:nonproduct` negatively. $\square$

## 4. R2 — proof

*Continuity.* $\Sigma(\lambda,\kappa)$ is jointly continuous on $(1,\infty)\times(1-d,1+\beta)$ (locally uniform convergence, 3.5) and strictly decreasing in $\kappa$. If
$\kappa_0=\kappa^*(\lambda_0)$ and $\varepsilon>0$, then $\Sigma(\lambda_0,\kappa_0-\varepsilon)>0>\Sigma(\lambda_0,\kappa_0+\varepsilon)$, and these inequalities persist for $\lambda$ near
$\lambda_0$, so $|\kappa^*(\lambda)-\kappa_0|<\varepsilon$. *$\kappa^*>1$:* 3.6.

*$\lambda\downarrow1$.* By (3.1) and Corollary 0.5(c), for $L\le2\pi$ and $\kappa$ in a compact $J\subset(1,1+\beta)$:
$|L\,\Sigma_\lambda(\kappa)-M_d(\kappa)|\le2C_J\sum_{n\ge1}(2\pi n/L)^{\beta-2}=C'_JL^{2-\beta}\to0$. Since $M_d(1+\varepsilon)<0$ (Corollary 0.5(a)), we get
$\Sigma_\lambda(1+\varepsilon)<0<\Sigma_\lambda(1)$ for $\lambda$ close to $1$, so $\kappa^*(\lambda)\in(1,1+\varepsilon)$. (Equivalently, $L\Sigma_\lambda(\kappa)\to\int g=M_d(\kappa)$ as a Riemann sum,
since $g$ is dominated near $0$ by $C|u|^{-\beta}$ and decays exponentially.)

*$\lambda\to\infty$.* For fixed $\kappa<1+\beta$, by Lemma 0.3(ii),
$|\Sigma_\lambda(\kappa)-f(1,1)|\le C\sum_{m\ge1}(\lambda^{m(\kappa-1-\beta)}+\lambda^{-m(\kappa+d-1)})\to0$. Since $f(1,1)>0$, $\Sigma_\lambda(1+\beta-\varepsilon)>0$ for large $\lambda$, so
$\kappa^*(\lambda)>1+\beta-\varepsilon$.

*Growth exponents.* $\mu_{\lambda,\kappa}(B(0,R))=\omega_{d-1}\sum_{\lambda^j\le R}\lambda^{j(\kappa+d-1)}\asymp R^{\kappa+d-1}$ for all $R>0$, uniformly up to constants
depending on $\lambda,\kappa$. By continuity, the limits, and $\kappa^*\in(1,1+\beta)$, the range of $\kappa^*$ is exactly $(1,1+\beta)$ (intermediate value
theorem). So every $a\in(d,d+\beta)$ equals $\kappa^*(\lambda)+d-1$ for some $\lambda$, and $\mu_{\lambda,\kappa^*(\lambda)}$ is a rotation-invariant reflectionless measure with
$\mu(B(0,R))\asymp R^a$. $\square$

---

## 5. Numerical checks (evidence only; `code_blind_C/`, mpmath, 25–40 digits, nice 10)

- `halfline_multiplier.py` → `halfline_multiplier_out.txt`:
  - the formulas (0.1), (0.2), the Stieltjes series and the Mellin integrals for $M$ agree (to $10^{-14}$–$10^{-28}$ at well-conditioned points);
  - the closed form in Lemma P(b) agrees to about $10^{-30}$;
  - $\min\operatorname{Re}M>0$ on a 60×800 grid of $\kappa\in(\beta,1+\frac\beta2]$, $\omega\in[0,400]$, for $\beta=0.2,0.5,0.8$.
- `halfline_poisson.py` → `halfline_poisson_out.txt`:
  - the phase formula of Lemma P(a) agrees to 14 digits, and $\operatorname{Re}M(\beta+i\omega)>0$;
  - $D(\kappa)>0$ on a 40-point grid of $(\beta,1+\frac\beta2]$ for $\beta\in\{0.3,0.5,0.8\}$, $\lambda\in\{1.25,2,5,30\}$;
  - the root of $D$ on $(1+\frac\beta2,1+\beta)$ reproduces the paper's value $1.27094647737$ ($\beta=\frac12$, $\lambda=2$).
  - Its Poisson column uses a crude series acceleration and is superseded by the next item.
- `halfline_poisson_em.py` → `halfline_poisson_em_out.txt`: the paper's direct series for $D(\kappa)$ equals the Poisson form of §2 to $10^{-18}$–$10^{-24}$, for all
27 cases $\beta\in\{0.3,0.5,0.8\}$, $\lambda\in\{1.25,2,30\}$, three values of $\kappa$ each. This uses an Euler–Maclaurin tail at 40 digits; at 25 digits $\operatorname{Re}M$ at
large $|\operatorname{Im}z|$ loses about 9 digits.
- `spheres.py` → `spheres_out.txt`, for $d\in\{2,3,4\}$, $\beta\in\{0.3,0.7\}$:
  - the hypergeometric sphere fields agree with direct quadrature to about $10^{-25}$;
  - $f(1,1)$ agrees two ways;
  - the signs of Lemma 0.3 hold;
  - $g_e(u)\to f(1,1)$ as $u\to0$, with an $O(|u|^{1-\beta})$ rate;
  - the Mellin integral equals $M_d$ (Lemma 0.4) to $10^{-14}$–$10^{-20}$ at real and complex $z$;
  - $\operatorname{Re}M_d(1+i\omega)>0$ on $[0.1,300]$;
  - the direct $\Sigma_\lambda$ equals the Poisson form (3.1) to $10^{-17}$–$10^{-20}$ (72 cases);
  - $\Sigma_\lambda$ is strictly decreasing on a 199-point grid of $(\kappa_H,1+\beta)$, with exactly one sign change in every case except $d=4$, $\lambda=10^6$,
  where $\kappa^*$ lies beyond the last grid point (bisection still finds it in $(1,1+\beta)$);
  - $\kappa^*(\lambda)>1$, and $\kappa^*$ increases from $\approx1$ ($\lambda=1.05$) towards $1+\beta$ ($\lambda=10^6$).
  - Example: $d=2$, $\beta=0.3$: $\kappa^*=1.000758$, $1.0581$, $1.2261$, $1.2818$ for $\lambda=1.05$, $2$, $30$, $10^6$.

## 6. Remarks and limits of the claims

- R1 is claimed only on $(\kappa_H,1+\beta)$. On $(\frac{s+1-2d}2,\kappa_H]$ the measure is still diffuse with restricted growth, but the cross-sphere sums in 3.2 diverge
and 3.3 is not established. I make no claim there; neither does R1.
- In R4, (H1) is genuinely needed for the method at $\kappa\ge\beta$, through Lemma `lem:pointwise`. For $\kappa=\beta/2$ the paper's Remark `rem:L`(a) shows a constant
field without reflectionlessness; there (H1) fails, and $\kappa<\beta$ is handled by Theorem K anyway.
- The positivity in Lemma P is uniform in $\lambda$. This is why R4 holds for every dilation factor and every self-similar measure, atomic or not. Uniqueness and
monotonicity of Theorem L's exponent in $(1+\frac\beta2,1+\beta)$ are not claimed: R3 does not assert them, and they are not proved here.
