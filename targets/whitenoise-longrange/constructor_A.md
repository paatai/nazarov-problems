Curated by Paata Ivanisvili

# N225, ninth pass: volume-order variance for long-range white-noise fields $q*W$ (Theorem LR)

Constructor A. Target folder `targets/whitenoise-longrange/`. Base: the verified file
`targets/whitenoise-variance-lower/constructor_A.md`, version 2 (cited below as **[WN]**, with its lemma numbers; audit verdict VALID in
`targets/whitenoise-variance-lower/AUDIT.md`).

**STATUS: PROVED** — Theorem LR, Corollary LR and Examples 1–3 (deliverables 1–4) are proved; so are the ball version (deliverable 5,
Theorem Ball, for [WN]'s class and Theorem LR's class), the stretch Theorem LR$_P$ and Example 4. Only Example 5 (a remark) is conditional.

---

## 0. Status log (Pacific time, from `TZ=America/Los_Angeles date`)

- 06:28 start. Read `targets/ROLES.md`, §1 and §5 of `targets/NINTH_PASS_CANDIDATES.md`, [WN] v2, `audit_hostile_A.md`,
  `blind_reconstruction_A.md`, `AUDIT.md`, the N225 sheet (items (1)–(4), "What remains"), and in /tmp: BMM20, BMM22, BMM25, McAuley 2026,
  McAuley–Muirhead 2025.
- 06:47 first save: §§1–3 (statements, conventions, derivative-bump lemma).
- 06:51 second save: §§4–5 (audit of every $L^1$ use, assembled proof of Theorem LR).
- 06:57 third save: §6 (Corollary LR, symbol lemma, Examples 1–3).
- 07:00 fourth save: §7 (literature and novelty; arXiv API queries failed, web searches and sources listed there).
- 07:14 fifth save: §8 (ball version: Lemma 8.1 proved by a flow tangent to spheres, Lemma 8.2 proved at sphere points, interior case
  conditional).
- 07:16 sixth save: §9 (stretch: Theorem LR$_P$ for $P(\partial)$ with $P(i\omega)\ne0$; Example 4 proved; Example 5 conditional).
- 07:20 seventh save: §10 (steps an auditor should attack hardest).
- 07:22 eighth save: §11 (proposed sheet text, item (N)).
- 07:23 ninth save: §12 (references); ledger and STATUS completed. Complete version.
- 07:32 tenth save: Lemma 8.2(b) proved (level shift, exact quadratic normal form via Lemma 8.1, explicit local pieces, finite gluing
  count); Theorem Ball upgraded to [proved]; ledger, STATUS, §§10–11 updated.

---

## 1. Claim ledger

| # | Claim | Tag | Depends on |
|---|---|---|---|
| L2.1 | $\hat q(\omega):=c_\omega\widehat{\tilde q}(\omega)$ is the value at $\omega$ of the continuous representative of the Plancherel transform $\hat q$ on $\{\omega\cdot\xi\ne0\}$ | [proved] | — |
| L3.1 | derivative-bump lemma: $\varphi_j=a_Lc_\omega(\omega\cdot\nabla)^{2k}[\vartheta_j\cos(\omega\cdot(x-c_j))]$ is orthonormal, $\psi_j=q*\varphi_j=a_Lc_\omega\,\tilde q*h_j$, core/far-field/tail bounds with $\tilde q$ in place of $q$ | [proved] | (D) |
| §4 | audit: every use of $q\in L^1$ (and of $\beta>d$) in [WN] is listed and either replaced via $\tilde q$ or shown to need only $q\in L^2$ | [proved] | L3.1, L4.1′, L8.1′ |
| §4, A14 | hidden use found: term (V) of [WN, Prop. 9.2] with $q$ itself needs $\beta>d-1$, which fails for $d\ge3$, $\beta\in(d/2,d-1]$; repaired via $\tilde q$ ($\beta'>d$) | [proved] | L3.1(c) |
| L8.1′ | the gain lemma holds for $q\in L^2$ (no $L^1$) | [proved] | Gaussian support theorem |
| **Thm LR** | (H′)+(D) $\Rightarrow$ $\operatorname{Var}N_\star(\Lambda_R;F)\ge cR^d$, $R\ge R_0$, every $\ell$, $\star\in\{\mathrm{LS},\mathrm{ES}\}$ | [proved] | L3.1, §§4–5, [WN] Lemmas 4.3, 4.4, 5.1–5.4, Prop. 5.5, Cor. 6.3, Lemmas 7.1–7.2 (proofs there use no property of $q$), BMM25 Lemmas 2 and 12 |
| L6.1 | symbol lemma: $|\partial^\gamma\sigma(\xi)|\lesssim|\xi|^{-\nu-|\gamma|}$ near $0$ ($0<\nu<d$) and rapid decay $\Rightarrow$ $|\partial^\alpha\mathcal F^{-1}\sigma(x)|\lesssim(1+|x|)^{-(d-\nu)-|\alpha|}$ | [proved] (standard) | — |
| **Cor LR** | $|\partial^\alpha q|\le A(1+|x|)^{-\beta-|\alpha|}$ ($|\alpha|\le2k+3$), $\beta>d/2$, $2k>d-\beta$ $\Rightarrow$ (D) for every $\omega$ in a non-empty open set | [proved] | — |
| Ex 1 | $q=(1+|x|^2)^{-\beta/2}$, $d/2<\beta\le d$: (H′), (D) for every $\omega\ne0$; $K\notin L^1$ | [proved] | Cor LR |
| Ex 2 | Cauchy $K=(1+|x|^2)^{-a/2}$, $0<a<d$, $q=\mathcal F^{-1}[\hat K^{1/2}]$: $|\partial^\alpha q|\lesssim(1+|x|)^{-(d+a)/2-|\alpha|}$ for all $\alpha$, $\hat q>0$ off $0$; hence $cR^d\le\operatorname{Var}N_\star\le CR^{2d-a}$ | [proved] (upper bound: BMM25 Cor. 2(1), cited; its Assumption 1 verified) | L6.1, Cor LR |
| Ex 3 | oscillating long-range kernels $q=\cos(\eta\cdot x)(1+|x|^2)^{-\beta/2}$: (D) with any $\omega\perp\eta$, $\omega\ne0$ | [proved] | — |
| Thm LR$_P$ | stretch: (D) with $(\omega\cdot\nabla)^{2k}$ replaced by any real constant-coefficient $P(\partial)$ with $P(i\omega)\ne0$ ($\omega=0$ allowed) | [proved] (same proof; changes listed) | §9 |
| Ex 4 | $q=(1+|x|^2)^{-\beta/2}\sum_{m=1}^n\cos(\eta_m\cdot x)$, $d/2<\beta\le d$, arbitrary $\eta_1,\dots,\eta_n$: $(\mathrm D_P)$ with $P(\partial)=\prod_m(\Delta+|\eta_m|^2)^N$, $N>d-\beta$; $K\notin L^1$; (D) fails for every $\omega\ne0$ if the non-zero $\eta_m$ span $\mathbb R^d$ | [proved] | Thm LR$_P$ |
| Ex 5 | $\hat q=\lvert\lvert\xi\rvert^2-1\rvert^{-\gamma}e^{-\lvert\xi\rvert^2}$, $0<\gamma<\frac12$ (singular on a sphere) satisfies (H′) and $(\mathrm D_P)$ with $P(\partial)=(\Delta+1)^N$ | [conditional on stationary-phase decay bounds not written out] | Thm LR$_P$ |
| L8.1 | Morse continuity on the ball (replaces BMM25 Lemma 12): flow tangent to the spheres near $S_R$ | [proved] | — |
| L8.2(a) | one-point jump $\le1$ at a sphere critical point (replaces BMM25 Lemma 2 there) | [proved] | — |
| L8.2(b) | one-point jump $\le1$ at an interior critical point, for the ball (level shift; exact quadratic normal form via L8.1; explicit local pieces; finite gluing count) | [proved] | L8.1 |
| L8.3–8.6 | multi-point jump, accounting, genericity and Kac–Rice on the ball | [proved] | L8.1, L8.2 |
| **Ball** | $\operatorname{Var}N_\star(D_R;F)\ge cR^d$, $D_R$ the closed ball (components in the open ball, as in Q2), for [WN]'s class and Theorem LR's class (and Thm LR$_P$'s) | [proved] | §8 |
| Lit | novelty | $d\ge3$: NEW AS FAR AS WE CAN TELL. $d=2$: KNOWN with a better rate wherever BMM22's hypotheses and Dini condition are verified (we found no long-range field of our class where they are); NEW AS FAR AS WE CAN TELL for LS at $\ell=0$, Cauchy fields, non-isotropic kernels (§7) | arXiv API queries failed; web searches and sources in §7 |

---

## 2. Statements

**Setting** (as in [WN, §1]). $d\ge2$; $W$ is white noise on $\mathbb R^d$ (an isonormal Gaussian process on $L^2(\mathbb R^d)$); $q:\mathbb R^d\to\mathbb R$; $F(x):=W(q(x-\cdot))$
("$F=q*W$"), centred, stationary, covariance $K(x)=\int q(x+z)q(z)\,dz$. Fix $\ell\in\mathbb R$, $\star\in\{\mathrm{LS},\mathrm{ES}\}$, $X_\star(u):=\{u=\ell\}$ (LS) or
$\{u\ge\ell\}$ (ES). For a bounded open $O$, $N_\star(O;u)$ is the number of connected components of $X_\star(u)$ contained in $O$; for a closed box (or
closed ball) $D$, $N_\star(D;u):=N_\star(D^\circ;u)$, the number of components that meet $D$ but not $\partial D$. $\Lambda_R:=[-R,R]^d$ and
$N(R):=N_\star(\Lambda_R;F)$ (as in [WN]; BMM25's $[-R/2,R/2]^d$ only changes constants). Fourier transform: $\hat f(\xi)=\int f(x)e^{-i\xi\cdot x}dx$,
extended to $L^2$ (Plancherel) and to tempered distributions by $\langle\hat T,\phi\rangle=\langle T,\hat\phi\rangle$.

**Hypotheses.**

$(\mathrm H')$ $q\in C^3$ is real, $q\not\equiv0$, and $|\partial^\alpha q(x)|\le A(1+|x|)^{-\beta}$ for $|\alpha|\le3$, $x\in\mathbb R^d$, for some $A<\infty$ and $\beta>d/2$.

$(\mathrm D)$ There are $\omega\in\mathbb R^d\setminus\{0\}$ and an integer $k\ge1$ such that the distributional derivative $\tilde q:=(\omega\cdot\nabla)^{2k}q$ is a
$C^3$ function with $|\partial^\alpha\tilde q(x)|\le A'(1+|x|)^{-\beta'}$ for $|\alpha|\le3$, for some $A'<\infty$ and $\beta'>d$, and
$$\hat q(\omega):=c_\omega\,\widehat{\tilde q}(\omega)\ne0,\qquad c_\omega:=(-1)^k|\omega|^{-4k}.$$

*Reading of (D).* $q$ is only $C^3$, so $(\omega\cdot\nabla)^{2k}q$ ($2k$ may exceed $3$) is meant in the sense of distributions; (D) says this distribution is
represented by a $C^3$ function with the stated decay. Under $(\mathrm H')$ alone $q\notin L^1$ in general, so $\hat q$ is only an $L^2$ class; the value
$\hat q(\omega)$ in (D) is *defined* as $c_\omega\widehat{\tilde q}(\omega)$ ($\tilde q\in L^1$, so $\widehat{\tilde q}$ is continuous). Lemma 2.1 shows this is the
natural value. (The plan's phrase "$\hat q$ continuous off the origin" is not implied by (D) alone: (D) gives a continuous representative only off the
hyperplane $\{\omega\cdot\xi=0\}$; Corollary LR's hypothesis gives one on $\mathbb R^d\setminus\{0\}$.)

**Lemma 2.1 (consistency).** Let $q\in L^2(\mathbb R^d)$ be real, $\omega\ne0$, $k\ge1$, and suppose the distribution $\tilde q:=(\omega\cdot\nabla)^{2k}q$ lies in
$L^1$. Then $\widehat{\tilde q}(\xi)=(-1)^k(\omega\cdot\xi)^{2k}\hat q(\xi)$ for a.e. $\xi$. Hence $\hat q$ has a unique continuous representative
$g_\omega(\xi):=(-1)^k(\omega\cdot\xi)^{-2k}\widehat{\tilde q}(\xi)$ on $\{\xi:\omega\cdot\xi\ne0\}$, and $g_\omega(\omega)=c_\omega\widehat{\tilde q}(\omega)$.

*Proof.* For a Schwartz function $\phi$: $\langle\widehat{\tilde q},\phi\rangle=\langle\tilde q,\hat\phi\rangle=\langle q,(\omega\cdot\nabla)^{2k}\hat\phi\rangle$ (definition of the
distributional derivative; the sign is $(-1)^{2k}=1$). Since $\partial_j\hat\phi=\widehat{(-i\xi_j)\phi}$, $(\omega\cdot\nabla)^{2k}\hat\phi=\widehat{(-i\omega\cdot\xi)^{2k}\phi}$, and
Parseval for $q\in L^2$ gives $\langle q,\hat\chi\rangle=\langle\hat q,\chi\rangle$ for Schwartz $\chi$. So
$\int\widehat{\tilde q}\,\phi=\int\hat q(\xi)(-i\omega\cdot\xi)^{2k}\phi(\xi)\,d\xi=\int(-1)^k(\omega\cdot\xi)^{2k}\hat q(\xi)\phi(\xi)\,d\xi$ for all $\phi$. Both
$\widehat{\tilde q}$ (bounded, continuous) and $(-1)^k(\omega\cdot\xi)^{2k}\hat q$ (locally integrable) are locally integrable, so they agree a.e. At $\xi=\omega$,
$(-1)^k(\omega\cdot\omega)^{-2k}=c_\omega$. $\square$ [proved]

**Theorem LR (long-range white-noise fields).** Assume $d\ge2$, $(\mathrm H')$ and $(\mathrm D)$. Then for every $\ell\in\mathbb R$ and $\star\in\{\mathrm{LS},\mathrm{ES}\}$
there are $c>0$ and $R_0<\infty$ (depending on $d,q,\ell,\star$ and the data in (D)) such that
$$\operatorname{Var}N_\star(\Lambda_R;F)\ \ge\ c\,R^d\qquad(R\ge R_0).$$

Remarks. (1) $(\mathrm H')$ enters the proof only through $\partial^\alpha q\in L^2$ for $|\alpha|\le3$ (which is where $\beta>d/2$ is used) and $q\not\equiv0$.
The decay that the scheme needs is carried by $\tilde q$. (2) Theorem LR does not assume $\beta\le d$; for $\beta>d$ it is contained in [WN, Theorem A],
which needs no (D). The interesting range is $d/2<\beta\le d$, where $K$ may fail to be integrable; e.g. for $q=(1+|x|^2)^{-\beta/2}$,
$K(x)\asymp|x|^{d-2\beta}$ ($\beta<d$) or $\asymp|x|^{-d}\log|x|$ ($\beta=d$), so $K\notin L^1$. (3) Only first moments (Kac–Rice) are used, as in [WN].
(4) Constants are ineffective, as in [WN].

**Corollary LR.** Let $d\ge2$, $k\ge1$, $\beta>d/2$ with $2k>d-\beta$, and let $q\in C^{2k+3}$ be real, $q\not\equiv0$, with
$|\partial^\alpha q(x)|\le A(1+|x|)^{-\beta-|\alpha|}$ for $|\alpha|\le2k+3$. Then $\hat q$ has a continuous representative $g$ on $\mathbb R^d\setminus\{0\}$, $g\not\equiv0$, and
(D) holds (with this $k$ and $\beta'=\beta+2k$) for every $\omega\ne0$ with $g(\omega)\ne0$, a non-empty open set. Hence the conclusion of Theorem LR holds.

**Examples** (proved in §6). (1) $q=(1+|x|^2)^{-\beta/2}$, $d/2<\beta\le d$. (2) Cauchy covariances $K=(1+|x|^2)^{-a/2}$, $0<a<d$, with
$q=\mathcal F^{-1}[\hat K^{1/2}]$: then $q$ satisfies Corollary LR with $\beta=(d+a)/2$, and together with [BMM25, Corollary 2(1)],
$$c\,R^d\ \le\ \operatorname{Var}N_\star(\Lambda_R;F)\ \le\ C\,R^{2d-a}\qquad(R\ge R_0).$$
(3) $q=\cos(\eta\cdot x)(1+|x|^2)^{-\beta/2}$, $d/2<\beta\le d$, $\eta\in\mathbb R^d$: (D) holds for every $\omega\ne0$ with $\omega\perp\eta$ (here $\hat q$ is singular at
$\pm\eta$, not at $0$).

---

## 3. The derivative bump

**Notation.** $|f|_2(x):=|f(x)|+|\nabla f(x)|+\|\nabla^2f(x)\|\le C_d\max_{|\alpha|\le2}|\partial^\alpha f(x)|$ with $C_d:=1+2d$ (as in [WN, §3]).
$\tau'(r):=\int_{|z|\ge r}(1+|z|)^{-\beta'}dz$ for $r\ge0$; it is non-increasing, $\tau'(0)<\infty$ (as $\beta'>d$), and
$\tau'(r)\le\frac{|S^{d-1}|}{\beta'-d}r^{d-\beta'}\to0$. $D_\omega:=\omega\cdot\nabla$.

**Construction.** Fix $\omega,k$ from (D) and $\vartheta_0\in C^\infty(\mathbb R)$, non-increasing, $\vartheta_0=1$ on $(-\infty,0]$, $\vartheta_0=0$ on $[1,\infty)$. For
$L\ge4$ and $c\in\mathbb R^d$ let
$$Q:=c+[-\tfrac L2,\tfrac L2]^d,\qquad Q_{\rm in}:=c+[-\tfrac L2+1,\tfrac L2-1]^d,\qquad \vartheta_c(y):=\prod_{i=1}^d\vartheta_0\big(|y_i-c_i|-\tfrac L2+1\big),$$
$$h_c(y):=\vartheta_c(y)\cos(\omega\cdot(y-c)),\qquad b_c:=c_\omega D_\omega^{2k}h_c,\qquad a_L:=\|b_c\|_{L^2}^{-1},\qquad \varphi:=a_Lb_c,\qquad\psi:=q*\varphi .$$
Each factor of $\vartheta_c$ is constant ($=1$) for $|y_i-c_i|\le\frac L2-1$, so $\vartheta_c\in C^\infty$; $\vartheta_c=1$ on $Q_{\rm in}$, $\vartheta_c=0$ off
$c+(-\frac L2,\frac L2)^d$, $0\le\vartheta_c\le1$, and $\sup|\partial^\gamma\vartheta_c|\le C_\gamma(\vartheta_0)$ uniformly in $c,L$. $a_L$ does not depend on $c$ (translation).
Since $D_\omega\cos(\omega\cdot z)=-|\omega|^2\sin(\omega\cdot z)$ and $D_\omega^2\cos(\omega\cdot z)=-|\omega|^4\cos(\omega\cdot z)$,
$$c_\omega D_\omega^{2k}\cos(\omega\cdot(\cdot-c))=\cos(\omega\cdot(\cdot-c)).\tag{3.1}$$

**Lemma 3.1 (derivative bump).** Assume $(\mathrm H')$ and $(\mathrm D)$, write $\hat q(\omega)=|\hat q(\omega)|e^{i\theta_0}$, and let $r(x):=\operatorname{dist}(x,\mathbb R^d\setminus Q_{\rm in})$ for
$x\in Q_{\rm in}$. Then:

(a) $\varphi\in C_c^\infty$, $\operatorname{supp}\varphi\subset Q$, $\|\varphi\|_2=1$, $\varphi=a_L\cos(\omega\cdot(\cdot-c))$ on $Q_{\rm in}$, and $|\varphi|\le C_ba_L$ everywhere, where
$C_b$ depends only on $d,\omega,k,\vartheta_0$.

(b) There is $L_b=L_b(d,\omega,k,\vartheta_0)$ such that $2^{-1/2}L^{-d/2}\le a_L\le2^{(d+2)/2}L^{-d/2}$ for $L\ge L_b$.

(c) $\psi=a_Lc_\omega\,(\tilde q*h_c)$ pointwise. $\psi\in C^\infty$, $\partial^\alpha\psi=a_Lc_\omega(\partial^\alpha\tilde q)*h_c$ and
$|\partial^\alpha\psi|\le a_L|c_\omega|\,\|\partial^\alpha\tilde q\|_1$ for $|\alpha|\le3$. For every $x$: $|\psi(x)|\le a_L|c_\omega|\int_Q|\tilde q(x-y)|\,dy$.

(d) (core) For $x\in Q_{\rm in}$: $\big|\psi-a_L|\hat q(\omega)|\cos(\omega\cdot(\cdot-c)+\theta_0)\big|_2(x)\le2C_dA'|c_\omega|\,a_L\,\tau'(r(x))$.

(e) (far field) For $x\notin Q$: $|\psi|_2(x)\le C_dA'|c_\omega|\,a_L\,\tau'(\operatorname{dist}(x,Q))$; for all $x$: $|\psi|_2(x)\le C_dA'|c_\omega|\,a_L\,\tau'(0)$.

(f) (tail) For $w'>0$: $\int_{\{\operatorname{dist}(x,Q)>w'\}}|\psi(x)|\,dx\le2dA'|c_\omega|\,a_L\,L^{d-1}\mathcal J'(w',L)$, with
$\mathcal J'(w',L):=\int_0^{L/2}\tau'(w'+\delta)\,d\delta$, and $\mathcal J'(w',L)/L\to0$ as $L\to\infty$ for fixed $w'$.

(g) For $c,c'$ with $Q\cap Q'$ of measure zero (e.g. $c'-c\in L\mathbb Z^d\setminus\{0\}$), the corresponding bumps satisfy $\varphi\varphi'\equiv0$; so
bumps on the grid $c_j=Lj$ are orthonormal.

*Proof.* (a) $h_c\in C_c^\infty$ with support in $c+(-\frac L2,\frac L2)^d\subset Q$, hence so are $b_c$ and $\varphi$. All derivatives of $\vartheta_c$ vanish on $Q_{\rm in}$
(it is constant on this set, which is the closure of its interior), so by Leibniz and (3.1), $b_c=\cos(\omega\cdot(\cdot-c))$ on $Q_{\rm in}$. By Leibniz,
$b_c=c_\omega\sum_{m=0}^{2k}\binom{2k}m(D_\omega^m\vartheta_c)\,D_\omega^{2k-m}\cos(\omega\cdot(\cdot-c))$, and each term is bounded by a constant depending on
$d,\omega,k,\vartheta_0$; call the bound $C_b$. $\|\varphi\|_2=a_L\|b_c\|_2=1$. $b_c\not\equiv0$ (it equals $\cos$ on $Q_{\rm in}$), so $a_L<\infty$.

(b) With $L':=L-2$: $\int_{Q_{\rm in}}\cos^2(\omega\cdot(y-c))\,dy=\frac{L'^d}2+\frac12\prod_i\frac{\sin(\omega_iL')}{\omega_i}$ (with $\frac{\sin0}0:=L'$), and choosing $i_0$ with
$|\omega_{i_0}|\ge|\omega|/\sqrt d$, the product is at most $L'^{d-1}\sqrt d/|\omega|\le L'^d/2$ in absolute value once $L'\ge2\sqrt d/|\omega|$. So
$\|b_c\|_2^2\ge L'^d/4\ge L^d/2^{d+2}$ for $L\ge4$. Also $\|b_c\|_2^2\le|Q_{\rm in}|+C_b^2|Q\setminus Q_{\rm in}|\le L^d+2dC_b^2L^{d-1}\le2L^d$ for $L\ge2dC_b^2$. Take
$L_b:=\max(4,\,2+2\sqrt d/|\omega|,\,2dC_b^2)$.

(c) $q\in L^2$ and $\varphi\in L^2$, so $\psi(x)=\int q(x-y)\varphi(y)\,dy$ is defined for every $x$. Fix $x$ and put $\phi_x(z):=h_c(x-z)\in C_c^\infty$. Then
$D_{\omega,z}^{2k}\phi_x(z)=(D_\omega^{2k}h_c)(x-z)$ (each $D_{\omega,z}$ produces a factor $-1$, and $2k$ is even), so
$$\int q(x-y)(D_\omega^{2k}h_c)(y)\,dy=\int q(z)\,D_\omega^{2k}\phi_x(z)\,dz=\langle(\omega\cdot\nabla)^{2k}q,\phi_x\rangle=\int\tilde q(z)h_c(x-z)\,dz=(\tilde q*h_c)(x),$$
by the definition of the distributional derivative (sign $(-1)^{2k}=1$) and (D). Multiplying by $a_Lc_\omega$ gives $\psi=a_Lc_\omega(\tilde q*h_c)$.
$\psi=q*\varphi$ with $\varphi\in C_c^\infty$ and $q$ bounded and continuous, so $\psi\in C^\infty$ with $\partial^\alpha\psi=q*\partial^\alpha\varphi$ (differentiation under the
integral; the integrand is dominated by $\sup|q|\,|\partial^{\alpha+e_i}\varphi|$). Likewise $\partial^\alpha(\tilde q*h_c)=(\partial^\alpha\tilde q)*h_c$ for $|\alpha|\le3$ (dominated by
$\sup|\partial^\alpha\tilde q|\,\mathbf 1_Q$), and $|(\partial^\alpha\tilde q)*h_c|\le\|\partial^\alpha\tilde q\|_1\|h_c\|_\infty\le\|\partial^\alpha\tilde q\|_1$. The last bound uses
$|h_c|\le\mathbf 1_Q$.

(d) $\tilde q\in L^1$ is real, so $\int\tilde q(x-y)\cos(\omega\cdot(y-c))\,dy=\operatorname{Re}\int\tilde q(z)e^{i\omega\cdot(x-c-z)}dz=\operatorname{Re}\big[e^{i\omega\cdot(x-c)}\widehat{\tilde q}(\omega)\big]$.
Multiplying by the real number $a_Lc_\omega$: $a_Lc_\omega\operatorname{Re}[e^{i\omega\cdot(x-c)}\widehat{\tilde q}(\omega)]=a_L\operatorname{Re}[e^{i\omega\cdot(x-c)}\hat q(\omega)]=a_L|\hat q(\omega)|\cos(\omega\cdot(x-c)+\theta_0)$.
Hence $\psi(x)-a_L|\hat q(\omega)|\cos(\omega\cdot(x-c)+\theta_0)=a_Lc_\omega\int\tilde q(x-y)\,e(y)\,dy$ with $e:=h_c-\cos(\omega\cdot(\cdot-c))$, which vanishes on
$Q_{\rm in}$ and satisfies $|e|\le2$. For $|\alpha|\le2$ the $\partial^\alpha_x$-derivative of the integral is $\int\partial^\alpha\tilde q(x-y)e(y)\,dy$ (dominated convergence:
$|\partial^\alpha\tilde q(x-y)e(y)|\le2A'(1+|x-y|)^{-\beta'}$, locally uniformly in $x$), and for $x\in Q_{\rm in}$ every $y$ with $e(y)\ne0$ has $|x-y|\ge r(x)$. So it is
at most $2A'\tau'(r(x))$ in absolute value. Then use $|f|_2\le C_d\max_{|\alpha|\le2}|\partial^\alpha f|$.

(e) For $|\alpha|\le2$, $|\partial^\alpha\psi(x)|\le a_L|c_\omega|\int_Q|\partial^\alpha\tilde q(x-y)|\,dy\le a_L|c_\omega|A'\int_{|z|\ge\operatorname{dist}(x,Q)}(1+|z|)^{-\beta'}dz$.

(f) For $y\in Q$ and $\operatorname{dist}(x,Q)>w'$, the segment $[y,x]$ leaves $Q$ at some $z\in\partial Q$, so $|x-y|=|x-z|+|z-y|\ge w'+\rho(y)$ with
$\rho(y):=\operatorname{dist}(y,\mathbb R^d\setminus Q)$. By (c) and Tonelli, the integral is at most
$a_L|c_\omega|\int_Q\int_{|x-y|\ge w'+\rho(y)}|\tilde q(x-y)|\,dx\,dy\le a_L|c_\omega|A'\int_Q\tau'(w'+\rho(y))\,dy$. Since
$|\{y\in Q:\rho(y)\le\delta\}|=L^d-(L-2\delta)^d$ has derivative $\le2dL^{d-1}$ in $\delta\in[0,L/2]$ and $\tau'$ is non-increasing, this is
$\le2dA'a_L|c_\omega|L^{d-1}\mathcal J'(w',L)$. Finally $\tau'(w'+\delta)\to0$ as $\delta\to\infty$, so $\mathcal J'(w',L)=o(L)$ (Cesàro).

(g) $\operatorname{supp}\varphi\subset c+(-\frac L2,\frac L2)^d$ (open cube) and these open cubes are disjoint for distinct grid points. $\square$ [proved]

*Why the window and the derivative are both needed.* With [WN]'s sharp bump $\mathbf 1_Q\cos(\omega\cdot y)$ and $q\notin L^1$: $\psi=q*\varphi$ is still
bounded by $\|q\|_2\|\varphi\|_2=\|q\|_2$, but the bound $|\psi|\le a_L\|q\|_1$ (smallness of the bump response, [WN, Lemma 4.2(b),(d)]) and the
identification of the core profile through $\hat q(\omega)$ ([WN, Lemma 9.1(a)]) both use $q\in L^1$. Moving $2k$ derivatives onto $q$ requires a
$C^{2k}$ test function, hence the smooth window $\vartheta_c$; the price is that the core shrinks by $1$ in each direction ($Q_{\rm in}$) and the
normalization $a_L$ is computed from $b_c$ (Lemma 3.1(b)).

---

## 4. Audit: every place where [WN] uses $q\in L^1$ (or $\beta>d$)

**Method.** I searched the text of [WN] §§3–10 for every occurrence of $\|\cdot\|_1$, $L^1$, $\beta$, $\tau$, $\mathcal J$, $A$ (the decay constant) and $\hat q$, and read
each proof in §§4–9 line by line for implicit uses (absolute convergence of an integral against $q$, continuity of $\hat q$, decay of $q$ at a
distance). The list below is complete for §§3–9 and the proof of Theorem A. (§10, Corollary B, uses $\|K\|_1\le\|q\|_1^2$; it is not part of Theorem
LR: no $\sigma^2$ is claimed for long-range fields.) Under $(\mathrm H')$, $\partial^\alpha q\in L^2$ for $|\alpha|\le3$ (as $2\beta>d$), but $q\in L^1$ may fail and $\hat q$ is
only an $L^2$ class.

| # | Place in [WN] | What is used | Status under (H′)+(D) | Replacement |
|---|---|---|---|---|
| A1 | Lemma 4.1(a) | $\partial^\alpha q\in L^1$; $\hat q$ continuous | fails | not needed: $\partial^\alpha q\in L^2$ and "$\{\hat q\ne0\}$ has positive measure" suffice (Lemma 4.1′(a)) |
| A2 | Lemma 4.1(b) ($C^{2,\gamma}$ paths) | $\partial^\alpha q\in L^2$, $\lvert\alpha\rvert\le3$ | holds | verbatim |
| A3 | Lemma 4.1(c) (non-degeneracy, $\lambda_0,\Lambda_0$) | $\lvert\hat q\rvert^2>0$ on an open set; $\langle q,\partial_aq\rangle=0$ | open set not available | positive-measure set suffices; $\langle q,\partial_aq\rangle=0$ by Plancherel (Lemma 4.1′(c)) |
| A4 | choice of $\omega$ ("Pieces", Choice step 1) | $\hat q$ continuous, $\hat q(\omega)\ne0$ | not available | $\omega,k$ from (D); $\omega\ne0$, so [WN]'s $\omega=0$ branch is void |
| A5 | Lemma 4.2(b) | $\lvert\partial^\alpha\psi_j\rvert\le a_L\Vert\partial^\alpha q\Vert_1$ | fails | $\lvert\partial^\alpha\psi_j\rvert\le a_L\lvert c_\omega\rvert\Vert\partial^\alpha\tilde q\Vert_1$ (Lemma 3.1(c)) |
| A6 | Lemma 4.2(d) | $a_L^2(\Vert q\Vert_1+\Vert\nabla q\Vert_1)^2\le\lambda_0/2$ | fails | $a_L^2c_\omega^2(\Vert\tilde q\Vert_1+\Vert\nabla\tilde q\Vert_1)^2\le\lambda_0/2$, true for $L\ge L_1$ (Lemma 4.2′(d)) |
| A7 | Lemma 4.2(a),(c) | orthonormality of $\varphi_j$; $\psi_j\in C^3$ | — | new bump: Lemma 3.1(a),(g); $\psi_j\in C^\infty$ (Lemma 3.1(c)) |
| A8 | Lemma 8.1 (gain) | hypothesis $q\in L^1\cap L^2$; $\hat q\ne0$ on an open set; Fubini | $L^1$ fails | $q\in L^2$ suffices; open set replaced by positive-measure set plus real-analyticity of $\hat\nu$ (Lemma 8.1′) |
| A9 | Lemma 9.1(a) (core) | $\int q(x-y)\cos(\omega\cdot(y-c))dy=\operatorname{Re}[e^{i\omega\cdot(x-c)}\hat q(\omega)]$ (absolute convergence); tail $\tau(r)$ with $\beta>d$ | fails | Lemma 3.1(d) with $\tilde q,\tau'$; core is $Q_{\rm in}$ |
| A10 | Lemma 9.1(b) (far field) | $\tau(\operatorname{dist}(x,Q))$, $\tau(0)<\infty$ ($\beta>d$) | fails ($\tau(0)=\infty$ if $\beta\le d$) | Lemma 3.1(e) with $\tau'$ |
| A11 | Lemma 9.1(c),(d) (tail, $\mathcal J=o(L)$) | $\beta>d$ | fails | Lemma 3.1(f) with $\beta'>d$ |
| A12 | Lemma 9.1(e) ($a_L\asymp L^{-d/2}$) | explicit $\int\cos^2$ | — | Lemma 3.1(b) |
| A13 | Choice steps 4, 5 ($w,w'$ via $\tau$) | $\tau(w)\to0$ | fails | $w,w'$ via $\tau'$ (§5.3) |
| A14 | Prop. 9.2 (V) and its conclusion ("possible as $\beta>d-1$") | $\lvert\psi(x)\rvert\le a_L\int_Q\lvert q(x-y)\rvert dy\le a_LAL^d(1+R/2)^{-\beta}$ and $R^{d-1-\beta}\to0$ | **fails for $d\ge3$, $\beta\in(d/2,d-1]$** (holds for $d=2$) | Lemma 3.1(c): $\lvert\psi(x)\rvert\le a_L\lvert c_\omega\rvert A'L^d(1+R/2)^{-\beta'}$, and $R^{d-1-\beta'}\to0$ |
| A15 | Prop. 9.2 (I) | Lemma 9.1(a), step 4 | — | Lemma 3.1(d), new step 4; core $Q^-\subset Q_{\rm in}$ |
| A16 | Prop. 9.2 (II) | $\lvert\psi\rvert_2\le C_dA\tau(0)a_L$ | fails | Lemma 3.1(e) (all $x$) |
| A17 | Prop. 9.2 (III) | Lemma 4.1(c), Lemma 7.1 with $\mu=0$ | holds | verbatim (with Lemma 4.1′(c)) |
| A18 | Prop. 9.2 (IV) | Lemma 9.1(b),(c),(d), step 5 | fails | Lemma 3.1(e),(f), new step 5 |
| A19 | Prop. 9.2 "Requirements" | $L\ge L_1$ (Lemma 4.2(d)), $L\ge2\sqrt d/\lvert\omega\rvert$, $L>2w$ | — | $L\ge\max(L_b,L_1)$, $L>2+2w$ |
| A20 | Proof of Theorem A | $\mathbb EN(R)<\infty$ (Lemma 7.1, $\mu=0$); $F=Y+\sum\xi_j\psi_j$ with $Y=W(P^\perp q(x-\cdot))$ | holds ($L^2$ only) | verbatim |
| A21 | §3 measurability; Cor. 6.3; Lemmas 5.1–5.4, Prop. 5.5, 6.1, 6.2, 7.1, 7.2 | no property of $q$ (they concern a Gaussian field $\Phi$ with $C^{2,\gamma}$ paths, $\lambda I\le\operatorname{Cov}(\Phi,\nabla\Phi)\le\Lambda I$, $\operatorname{Var}\partial_a\partial_b\Phi\le\Lambda$, and deterministic $C^3$ perturbations) | holds | verbatim, with $\lambda=\lambda_0/2$, $\Lambda=\Lambda_0$ from Lemmas 4.1′, 4.2′ |
| A22 | "constants depend on $\Vert\partial^\alpha q\Vert_{1,2}$" | | | now on $\Vert\partial^\alpha q\Vert_2$, $\Vert\partial^\alpha\tilde q\Vert_1$, $A'$, $\beta'$, $\omega$, $k$, $\vartheta_0$ |

**On A14 (the hidden use).** [WN] chooses $R_0$ so that term (V) — the expected number of path events on $\partial\Lambda_R$ — is $\le1$, using
$|\psi_j(x)|\le a_L\int_Q|q(x-y)|\,dy$ for $x\in\partial\Lambda_R$ and the face measure $C_dR^{d-1}$, i.e. (V) $\lesssim L^dR^{d-1-\beta}$. This is not an $L^1$
use, but a decay use that does not survive in the long-range range when $d\ge3$: for $\beta\le d-1$ the bound grows (or stays bounded away from $0$)
as $R\to\infty$. Using $q$ itself, the whole scheme would therefore need $\beta>\max(d/2,d-1)$; for $d=2$ this is automatic, for $d\ge3$ it is not.
With the derivative bump the response is $\psi_j=a_Lc_\omega\tilde q*h_j$, so on $\partial\Lambda_R$ it decays like $R^{-\beta'}$, $\beta'>d$, and (V)
$\lesssim L^dR^{d-1-\beta'}\to0$.

**Lemma 4.1′ (regularity and non-degeneracy under (H′)).** Assume $(\mathrm H')$.
(a) $\partial^\alpha q\in L^2$ for $|\alpha|\le3$; $\hat q\in L^2$ and $\{\xi:\hat q(\xi)\ne0\}$ has positive Lebesgue measure.
(b) $F$ has a version with $C^2$ paths such that, a.s. for all $x$, $\partial^\alpha F(x)=W(\partial^\alpha q(x-\cdot))$ for $|\alpha|\le2$, and each $\partial^\alpha F$ ($|\alpha|\le2$) is
locally $\gamma$-Hölder for every $\gamma<1$.
(c) $\operatorname{Cov}(F(0),\nabla F(0))\ge\lambda_0I_{d+1}$ for some $\lambda_0>0$. With $\Lambda_0:=\|q\|_2^2+\sum_i\|\partial_iq\|_2^2+\sum_{i,j}\|\partial_i\partial_jq\|_2^2$:
$\operatorname{Cov}(F(x),\nabla F(x))\le\Lambda_0I$ and $\operatorname{Var}\partial_a\partial_bF(x)\le\Lambda_0$ for all $x$ and unit $a,b$.

*Proof.* (a) $|\partial^\alpha q|^2\le A^2(1+|x|)^{-2\beta}$ is integrable as $2\beta>d$. $q$ is continuous and $\not\equiv0$, so $\|q\|_2>0$ and by Plancherel $\hat q\ne0$
on a set of positive measure. (b) This is [WN, Lemma 4.1(b)], whose proof uses only $\partial^\alpha q\in L^2$ for $|\alpha|\le3$: for $|\alpha|\le2$,
$\partial^\alpha q(x-\cdot)-\partial^\alpha q(y-\cdot)=\int_0^1\nabla\partial^\alpha q(y+\theta(x-y)-\cdot)\cdot(x-y)\,d\theta$ as an $L^2$-valued Bochner integral (the integrand is
continuous in $\theta$ because translation is continuous on $L^2$), so $x\mapsto\partial^\alpha q(x-\cdot)\in L^2$ is Lipschitz with constant $\sum_i\|\partial_i\partial^\alpha q\|_2$;
then Kolmogorov–Chentsov and the identity $G_\alpha(x+he_i)-G_\alpha(x)=\int_0^hG_{\alpha+e_i}(x+\theta e_i)d\theta$ exactly as in [WN].
(c) $\mathbb EF(0)\partial_aF(0)=\langle q,\partial_aq\rangle$ is real. As $q\in H^1$, $\widehat{\partial_aq}=i\xi_a\hat q$ and Plancherel gives
$\langle q,\partial_aq\rangle=(2\pi)^{-d}\int\hat q\,\overline{i\xi_a\hat q}=-i(2\pi)^{-d}\int\xi_a|\hat q|^2$ (integrable: $\xi_a\hat q,\hat q\in L^2$), which is purely imaginary;
so it is $0$. $\operatorname{Var}F(0)=\|q\|_2^2>0$. For a unit $e$, $\operatorname{Var}(e\cdot\nabla F(0))=(2\pi)^{-d}\int(e\cdot\xi)^2|\hat q(\xi)|^2d\xi>0$, since $\{\hat q\ne0\}$ has positive
measure and $\{e\cdot\xi=0\}$ is null; by continuity in $e$ and compactness of the sphere, $\operatorname{Cov}\nabla F(0)\ge\lambda'I$ with $\lambda'>0$. By the block structure,
$\lambda_0:=\min(\|q\|_2^2,\lambda')$ works, and by stationarity for every $x$. The upper bounds are those of [WN, Lemma 4.1(c)] (Plancherel only). $\square$ [proved]

**Pieces.** For $L\ge4$ and $j\in\mathbb Z^d$: $c_j:=Lj$, $Q_j:=c_j+[-L/2,L/2]^d$, $J_R:=\{j:Q_j\subset\Lambda_{R/2}\}$ (so $\#J_R\ge(R/(2L))^d$ for $R\ge4L$, as
$|j_i|\le(R/L-1)/2$ allows at least $R/L-2\ge R/(2L)$ values). $\varphi_j$ is the bump of §3 with $c=c_j$; $h_j:=h_{c_j}$; $\xi_j:=W(\varphi_j)$;
$\psi_j:=q*\varphi_j$ (so $\psi_j(x)=\langle q(x-\cdot),\varphi_j\rangle$); $F^{(j)}:=F-\xi_j\psi_j$.

**Lemma 4.2′ (decomposition).** Assume $(\mathrm H')$, (D). (a) $(\xi_j)_{j\in J_R}$ are i.i.d. $N(0,1)$. (b) $\psi_j\in C^\infty$ and
$|\partial^\alpha\psi_j|\le a_L|c_\omega|\,\|\partial^\alpha\tilde q\|_1$ for $|\alpha|\le3$. (c) $F^{(j)}$ is a Gaussian field with $C^2$ (indeed locally $C^{2,\gamma}$, $\gamma<1$) paths,
independent of $\xi_j$, with covariance $K(x-y)-\psi_j(x)\psi_j(y)$. (d) If $a_L^2c_\omega^2(\|\tilde q\|_1+\|\nabla\tilde q\|_1)^2\le\lambda_0/2$ (where
$\|\nabla\tilde q\|_1:=\int|\nabla\tilde q|$), then for all $x$: $\frac{\lambda_0}2I\le\operatorname{Cov}(F^{(j)}(x),\nabla F^{(j)}(x))\le\Lambda_0I$ and
$\operatorname{Var}\partial_a\partial_bF^{(j)}(x)\le\Lambda_0$ for unit $a,b$. By Lemma 3.1(b) there is $L_1$ such that the condition holds for all $L\ge L_1$.

*Proof.* (a) The $\varphi_j$ are orthonormal (Lemma 3.1(a),(g)) and $W$ is an isometry. (b) Lemma 3.1(c). (c) As in [WN, Lemma 4.2(c)]:
$F^{(j)}(x)=W(q(x-\cdot)-\psi_j(x)\varphi_j)$ and $\langle q(x-\cdot)-\psi_j(x)\varphi_j,\varphi_j\rangle=0$; the paths are those of $F$ (Lemma 4.1′(b)) minus the
$C^\infty$ function $\xi_j\psi_j$. (d) $\operatorname{Cov}(F^{(j)},\nabla F^{(j)})(x)=\operatorname{Cov}(F,\nabla F)(x)-VV^T$, $V=(\psi_j,\nabla\psi_j)(x)$,
$|V|\le|\psi_j|+|\nabla\psi_j|\le a_L|c_\omega|(\|\tilde q\|_1+\|\nabla\tilde q\|_1)$ (Lemma 3.1(c), $\nabla\psi_j=a_Lc_\omega(\nabla\tilde q)*h_j$). Subtracting a positive
semi-definite matrix only lowers the upper bounds. $a_L\to0$ by Lemma 3.1(b). $\square$ [proved]

**Lemma 8.1′ (many components inside a box; $q\in L^2$ only).** Assume $q\in L^2$ is real, $q\not\equiv0$, and $F=q*W$ has continuous paths. For every
$\ell$ and $\star$ there is $c_*>0$ such that $\mathbb EN_\star(Q^\circ;F)\ge c_*L^d$ for every closed cube $Q$ of side $L\ge4$.

*Proof.* Only step (i) of [WN, Lemma 8.1] involves $q$. (i) Let $D$ be a compact cube. The law of $F|_D$ is a centred Gaussian measure on the
separable Banach space $C(D)$, with Cameron–Martin space $H_D=\{x\mapsto\mathbb E[F(x)Z]\}$, $Z$ in the closed linear span of $\{F(x):x\in D\}$; since
$\mathbb E[F(x)W(\phi)]=\langle q(x-\cdot),\phi\rangle=(q*\phi)(x)$ and projecting $W(\phi)$ onto that span does not change these covariances,
$H_D=\{(q*\phi)|_D:\phi\in L^2\}$. Let $\nu$ be a finite signed measure on $D$ annihilating $H_D$. Since
$\int\int|q(x-y)||\phi(y)|\,dy\,d|\nu|(x)\le\|q\|_2\|\phi\|_2|\nu|(D)<\infty$, Fubini gives $0=\int(q*\phi)\,d\nu=\int\phi(y)G(y)\,dy$ with
$G(y):=\int q(x-y)\,d\nu(x)$, and $\|G\|_2\le\|q\|_2|\nu|(D)$ (Minkowski). Hence $G=0$ a.e. Now $G=\check q*\nu$ ($\check q(z):=q(-z)$), and
$\widehat{\check q*\nu}=\widehat{\check q}\,\hat\nu$ a.e. (true for $q\in L^1\cap L^2$ by Fubini; for $q\in L^2$ take $q_n\to q$ in $L^2$ with $q_n\in L^1\cap L^2$: both
sides converge in $L^2$, as $\|\check q_n*\nu-\check q*\nu\|_2\le\|q_n-q\|_2|\nu|(D)$ and $|\hat\nu|\le|\nu|(D)$). So $\hat q(-\eta)\hat\nu(\eta)=0$ for a.e. $\eta$, and by
Lemma 4.1′(a) $\hat\nu$ vanishes on a set of positive measure. Since $\nu$ has compact support, $\hat\nu$ is real-analytic on $\mathbb R^d$, and a real-analytic
function vanishing on a set of positive measure is identically zero (induction on $d$: in $d=1$ zeros of a non-zero analytic function are
isolated; for $d>1$, the set $E$ of $x'$ with $\hat\nu(x',\cdot)\equiv0$ is null, since otherwise all $\partial_d^m\hat\nu(x',0)$ vanish on a positive-measure set,
hence identically by induction, so $\hat\nu\equiv0$; for $x'\notin E$ the section of the zero set is countable; conclude by Fubini). So $\hat\nu\equiv0$,
$\nu=0$, and $H_D$ is dense in $C(D)$ by Hahn–Banach. Steps (ii) (support theorem [Bog98, Theorem 3.6.1]: the topological support of a centred Radon
Gaussian measure on a separable Banach space is the closure of its Cameron–Martin space), (iii) (explicit $h$ with $\|F-h\|_{C(D)}<\frac14$ forcing a
component in $D^\circ$; stationarity) and (iv) (packing $\ge(L/4)^d$ disjoint grid cubes of side $2$ and [WN, Lemma 5.3(a)]) are verbatim
from [WN, Lemma 8.1] and use only continuity of paths and stationarity. $\square$ [proved]

---

## 5. Assembled proof of Theorem LR

### 5.1 Results of [WN] used verbatim (they involve no property of $q$)

Terminology of [WN, §3]: boxes are stratified by their open faces; $\nabla_fu$ is the gradient of $u|_f$; a *stratified critical point* of $u$ is $x\in f$
with $\nabla_fu(x)=0$ (every vertex is one); $u$ is *$\ell$-regular on $B$* if it has no stratified critical point at level $\ell$ in $B$; *strongly
non-degenerate* is BMM25's non-degeneracy plus $P_{T_{f'}}\nabla u(x)\ne0$ for every stratum $f'\ne\{x\}$ with $x\in\overline{f'}$ at vertices;
$\mathrm{Tan}_v(u;f):=\{x\in f:u(x)=\ell,\ \nabla_fu(x)\in\mathbb Rv\}$; $\#\mathrm{meet}_\star(u;B)$ is the number of components of $X_\star(u)$ meeting $B$.

- **[BMM25, Lemma 12]** *If $g,h\in C^2(U)$, $U\supset B$ open, and $g+th$ has no stratified critical point in the box $B$ at level $\ell$ for every $t\in[0,1]$,
  then $N_\star(B;g+th)$ is constant on $[0,1]$.* **[BMM25, Lemma 2]** *If $g\in C^2(U)$ has a non-degenerate stratified critical point $x$ at level
  $\ell$ (with $\nabla g(x)\ne0$ if $x$ is a vertex), there is $(k,k')$, $|k-k'|\le1$, such that for every sufficiently small open $W\ni x$, every
  $h\in C^2_c(W)$ with $h(x)>0$ and every sufficiently small $\delta>0$: $N_\star(B;g-\delta h)=k$, $N_\star(B;g+\delta h)=k'$.* (Exactly as used in [WN, §5].)
- **[WN, Lemma 4.3]** *If $Y,\xi_1,\dots,\xi_n$ are independent random elements and $\Phi=\Phi(Y,\xi_1,\dots,\xi_n)\ge0$ with $\mathbb E\Phi<\infty$, then
  $\operatorname{Var}\Phi\ge\sum_j\operatorname{Var}\mathbb E[\Phi\mid\xi_j]$.*
- **[WN, Lemma 4.4]** *If $\xi\sim N(0,1)$, $\Psi\ge0$ is measurable, $\mathbb E\Psi(\xi)<\infty$ and $\Psi(t)\le\mathbb E\Psi(\xi)-1$ on $[t_1,t_1+1]$, then
  $\operatorname{Var}\Psi(\xi)\ge p(t_1):=P(t_1\le\xi\le t_1+1)>0$.*
- **[WN, Lemma 5.2(c)]** *If $B$ is a closed box, $u\in C^1$ near $B$ is $\ell$-regular on $B$, and $v_f\in T_f$ are unit vectors ($\dim f\ge2$, $v:=v_{B^\circ}$), then
  $\#\mathrm{meet}_\star(u;B)\le\#\mathrm{Tan}_v(u;B^\circ)+\sum_{f\subset\partial B,\dim f\ge2}(d-\dim f)!\,\#\mathrm{Tan}_{v_f}(u;f)+\sum_{e\text{ edge}}(d-1)!\,(\#(e\cap\{u=\ell\})+1)$.*
- **[WN, Lemma 5.3(a)]** *If $O_1,O_2\subset O$ are open and disjoint, $N_\star(O;u)\ge N_\star(O_1;u)+N_\star(O_2;u)$.*
- **[WN, Proposition 5.5]** *Let $\Lambda$ be a closed box, $B\subset\Lambda^\circ$ a closed box, $\chi\in C^\infty$, $0\le\chi\le1$, $\chi=0$ off $B^\circ$; $\phi,k\in C^2(\mathbb R^d)$,
  $s_0\ne t$, $I:=[s_0\wedge t,s_0\vee t]$, $h_s:=\phi+sk$, $k_*:=(1-\chi)k$, $\gamma_s:=\phi+(t\chi+s(1-\chi))k$, $g:=\gamma_{s_0}$. Assume (i) $g$ is $\ell$-regular on $B$;
  (ii) $\mathcal E:=\{(s,x)\in I\times\Lambda:x$ is a stratified critical point of $\gamma_s$ (strata of $\Lambda$) at level $\ell\}$ is finite, contained in
  $I^\circ\times\Lambda$, and each $(s,x)\in\mathcal E$ has $k_*(x)\ne0$ and $x$ strongly non-degenerate for $\gamma_s$. Then
  $N_\star(\Lambda;h_t)-N_\star(\Lambda;h_{s_0})\le\#\mathcal E+\#\mathrm{meet}_\star(g;B)-N_\star(B^\circ;h_{s_0})$.* (Proof: [WN, Lemmas 5.3, 5.4] and BMM25 Lemmas 2, 12.)
- **[WN, Corollary 6.3]** *Let $\Phi$ be a Gaussian field with locally $C^{2,\gamma}$ paths and $\operatorname{Cov}(\Phi(x),\nabla\Phi(x))\ge\lambda I_{d+1}$ for all $x$, $\lambda>0$; $\Lambda,B,\chi$
  as above; $\psi\in C^3$ and $s_0\ne t$ deterministic; $\gamma_s:=\Phi+(t\chi+s(1-\chi))\psi$, $h_s:=\Phi+s\psi$. Then a.s. (a) $h_{s_0},h_t,g:=\gamma_{s_0}$ are
  $\ell$-regular on $\Lambda$, and $g,h_{s_0}$ are $\ell$-regular on $B$; (b) hypothesis (ii) of Proposition 5.5 holds with $\phi=\Phi$, $k=\psi$.*
- **[WN, Lemma 7.1]** *Let $V$ be an affine subspace of dimension $k\ge1$, $O\subset V$ relatively open, $v\in T_V$ a unit vector, $P$ the orthogonal projection
  of $T_V$ onto $v^\perp\cap T_V$. Let $\Phi$ be a centred Gaussian field with locally $C^{2,\gamma}$ paths near $\bar O$,
  $\lambda I_{k+1}\le\operatorname{Cov}(\Phi(x),\nabla_V\Phi(x))\le\Lambda I_{k+1}$ and $\operatorname{Var}\partial_a\partial_b\Phi(x)\le\Lambda$ (unit $a,b\in T_V$), $x\in O$; let $\mu\in C^3$ be
  deterministic and $g:=\Phi+\mu$. Then for every Borel $S\subset O$:
  $\mathbb E\#(\mathrm{Tan}_v(g;O)\cap S)\le C(k,\lambda,\Lambda)\int_S(1+|\mu-\ell|+|\mu|_2)^k\exp\big(-\frac{(\mu-\ell)^2+|P\nabla_V\mu|^2}{2\Lambda}\big)d\sigma_V$.*
- **[WN, Lemma 7.2]** *Let $\Phi$ satisfy the hypotheses of Lemma 7.1 with $V=\mathbb R^d$; $\Lambda,\chi,\psi,s_0\ne t,I$ as in Corollary 6.3; $\mu_s:=(t\chi+s(1-\chi))\psi$,
  $\gamma_s:=\Phi+\mu_s$, $k_*:=(1-\chi)\psi$. For a stratum $f$ of $\Lambda$ with $m:=\dim f\ge1$:
  $\mathbb E\#\{(s,x)\in I^\circ\times f:\gamma_s(x)=\ell,\nabla_f\gamma_s(x)=0\}\le C(m,\lambda,\Lambda)\int_I\int_f|k_*|(1+|\mu_s-\ell|+|\mu_s|_2)^m\,d\sigma_f\,ds$, and for a vertex $v$:
  $\mathbb E\#\{s\in I:\gamma_s(v)=\ell\}\le(2\pi\lambda)^{-1/2}|I|\,|k_*(v)|$.*
- **[WN, §3, measurability]** *$N_\star(\Lambda_R;\cdot)$ is locally constant, hence Borel, on the open set of $u\in C^2(\overline{U_R})$ that are $\ell$-regular on $\Lambda_R$ (norm
  $\sup|u|+\sup|\nabla u|$), and likewise $N_\star(B;\cdot)$; $(t,\omega)\mapsto N_\star(\Lambda_R;F^{(j)}(\omega)+t\psi_j)$ is jointly measurable on a measurable set whose
  $t$-sections have full probability.* (Uses $C^2$ paths and BMM25 Lemma 12 only.)

By Lemmas 4.1′, 4.2′ and 3.1(c), for $L\ge L_1$ every $\Phi\in\{F,F^{(j)}\}$ has locally $C^{2,\gamma}$ paths and satisfies the covariance hypotheses of
Corollary 6.3 and Lemmas 7.1–7.2 with $\lambda=\lambda_0/2$, $\Lambda=\Lambda_0$ (for $F$ even with $\lambda_0$), and $\psi_j\in C^\infty\subset C^3$.

### 5.2 Choice of parameters

All constants depend only on $d$, $\ell$, $\star$, $\vartheta_0$, and on $q$ through $\|\partial^\alpha q\|_2$ ($|\alpha|\le3$), $\lambda_0$, $\Lambda_0$, and the data
$\omega,k,A',\beta',\|\partial^\alpha\tilde q\|_1,\hat q(\omega)$ of (D).

1. $\omega,k$ from (D); a unit $v\perp\omega$ ($d\ge2$). $\varepsilon_\omega:=\min(\frac18,\frac{|\omega|}4)$, $\kappa_\omega:=\min(\frac14,\frac{|\omega|}2)$.
2. $c_*>0$ from Lemma 8.1′.
3. **$M$**: $M\ge\max(1,8|\ell|)$ with $C_{7.1}\big(C_\omega(M+1)+|\ell|+1\big)^de^{-\kappa_\omega^2M^2/(2\Lambda_0)}\le c_*/4$, where $C_{7.1}=C(d,\lambda_0/2,\Lambda_0)$ is the
   constant of Lemma 7.1 and $C_\omega:=3(1+|\omega|+|\omega|^2)$. (Unchanged from [WN].)
4. **$w$**: $2C_dA'|c_\omega|\,\tau'(w)\le\varepsilon_\omega|\hat q(\omega)|$.
5. **$w'$**: $w'\ge1$ with $C_dA'|c_\omega|(M+1)\,\tau'(w')\le|\hat q(\omega)|$.
6. **$L$** and 7. **$R_0$**: large, as specified in the proof of Proposition 5.1 (finitely many conditions of the form "$\ge$ constant").

Write $Q=Q_j$, $c=c_j$, $\psi=\psi_j$, $\xi=\xi_j$, $\Phi:=F^{(j)}$, $t_1:=M/(a_L|\hat q(\omega)|)$, and for $t\in[t_1,t_1+1]$: $M_t:=ta_L|\hat q(\omega)|\in[M,M+1]$ (once
$a_L|\hat q(\omega)|\le1$). As in [WN]: $\chi(x):=\prod_i\chi_0(|x_i-c_i|-L/2-w')$ with $\chi_0\in C^\infty(\mathbb R)$ non-increasing, $\chi_0=1$ on $(-\infty,0]$, $\chi_0=0$ on
$[1,\infty)$; so $\chi=1$ on $Q^+:=c+[-\frac L2-w',\frac L2+w']^d$, $\chi=0$ off $B^\circ$ with $B:=c+[-\frac L2-w'-1,\frac L2+w'+1]^d$, and
$\sup|\partial^\alpha\chi|\le C_\chi$ ($|\alpha|\le2$) uniformly. The core is now
$$Q^-:=c+[-\tfrac L2+1+w,\ \tfrac L2-1-w]^d=\{x\in Q_{\rm in}:r(x)\ge w\}.$$

### 5.3 The key estimate

**Proposition 5.1 (key estimate; replaces [WN, Proposition 9.2]).** With the choices above, there are $L$ and $R_0$ such that for all $R\ge R_0$, all
$j\in J_R$ and all $t\in[t_1,t_1+1]$:
$$\Psi_j(t):=\mathbb EN_\star(\Lambda_R;F^{(j)}+t\psi_j)\ \le\ \mathbb EN(R)-1 .$$

*Proof.* **Requirements.** $L\ge\max(L_b,L_1,4)$, $a_L|\hat q(\omega)|\le1$ (possible by Lemma 3.1(b)), $L>2+2w$ (so $Q^-\ne\emptyset$ is a cube of side
$L-2-2w$). $R_0\ge4L$ and $R_0>2(w'+1)$, so that $B\subset\Lambda_{R/2+w'+1}\subset\Lambda_R^\circ$ and $\operatorname{dist}(\partial\Lambda_R,Q)\ge R/2\ge w'$.

**A.s. inequality.** Fix $s_0\ne t$. By §5.1, Corollary 6.3 applies to $\Phi=F^{(j)}$, $\psi=\psi_j$, $\Lambda=\Lambda_R$, so a.s. the hypotheses of Proposition 5.5 hold
for $\phi=\Phi$, $k=\psi$. With $h_s=\Phi+s\psi$ and $g=\gamma_{s_0}=\Phi+\mu$, $\mu:=(t\chi+s_0(1-\chi))\psi$, Proposition 5.5 and Lemma 5.2(c) (for $u=g$, which is
$\ell$-regular on $B$) give a.s.
$$N_\star(\Lambda_R;h_t)\le N_\star(\Lambda_R;h_{s_0})+\#\mathcal E+\#\mathrm{Tan}_v(g;Q^-)+\#\mathrm{Tan}_v(g;B^\circ\setminus Q^-)+\mathcal B(g)-N_\star(B^\circ;h_{s_0}),$$
where $\mathcal B(g)$ is the boundary sum of Lemma 5.2(c) (faces of $\partial B$ of dimension $\ge2$, and edges).

**Taking expectations** (verbatim from [WN]). For fixed $s_0\ne t$ take $\mathbb E$ over $\Phi$; all terms are non-negative with finite expectation
($N_\star(B^\circ;h_{s_0})\le N_\star(\Lambda_R;h_{s_0})$ by Lemma 5.3(a), and $\mathbb EN_\star(\Lambda_R;h_{s_0})<\infty$ by Lemmas 5.2(c) and 7.1, since a component contained in
$\Lambda_R^\circ$ meets $\Lambda_R$). Then integrate in $s_0$ against $N(0,1)$ (the point $s_0=t$ is null); write $\xi$ for $s_0$. The maps
$s_0\mapsto\mathbb EN_\star(\Lambda_R;\Phi+s_0\psi)$ and $s_0\mapsto\mathbb EN_\star(B^\circ;\Phi+s_0\psi)$ are measurable (§5.1), and since $\xi\sim N(0,1)$ is independent of $\Phi$ with
$\Phi+\xi\psi=F$, Fubini turns their integrals into $\mathbb EN(R)$ and $\mathbb EN_\star(B^\circ;F)$; the left side is $\Psi_j(t)$ for every $s_0$; and on $\partial B$, $\chi=0$
so $g=h_{s_0}$, whence the $s_0$-integral of $\mathbb E\mathcal B(g)$ is $\mathbb E\mathcal B(F)$. Hence
$$\Psi_j(t)-\mathbb EN(R)\le\mathrm{(I)}+\mathrm{(II)}+\mathrm{(III)}+\mathrm{(IV)}+\mathrm{(V)}-\mathbb EN_\star(B^\circ;F),$$
with (I)–(V) the $s_0$-integrals of $\mathbb E\#\mathrm{Tan}_v(g;Q^-)$, $\mathbb E\#\mathrm{Tan}_v(g;B^\circ\setminus Q^-)$, $\mathbb E\mathcal B(g)$, and of the expected numbers of events of $\mathcal E$
in $\Lambda_R^\circ$ and on $\partial\Lambda_R$. Write $u:=\omega\cdot(x-c)+\theta_0$.

**(I) Core: $\le\frac{c_*}4L^d$.** On $Q^-\subset Q^+$, $\chi=1$ and $\mu=t\psi$. By Lemma 3.1(d), for $x\in Q^-$ (so $r(x)\ge w$),
$t\psi=M_t\cos u+tE$ with $|E|_2\le2C_dA'|c_\omega|a_L\tau'(w)$, so $\mu=M_t(\cos u+e_0)$, $\nabla\mu=M_t(-\omega\sin u+e_1)$, $\nabla^2\mu=M_t(-\omega\omega^T\cos u+e_2)$ with
$|e_0|+|e_1|+\|e_2\|\le t|E|_2/M_t=|E|_2/(a_L|\hat q(\omega)|)\le2C_dA'|c_\omega|\tau'(w)/|\hat q(\omega)|\le\varepsilon_\omega$ (step 4). Hence $|\mu|_2\le M_t(\frac98+|\omega|+|\omega|^2)$
and $1+|\mu-\ell|+|\mu|_2\le1+|\ell|+2|\mu|_2\le1+|\ell|+C_\omega(M+1)$. If $|\cos u|\ge\frac12$: $|\mu-\ell|\ge M_t(\frac12-\varepsilon_\omega)-|\ell|\ge\frac{M_t}4$ (as $\varepsilon_\omega\le\frac18$ and
$|\ell|\le M/8\le M_t/8$). If $|\cos u|<\frac12$: $|\sin u|>\frac{\sqrt3}2$ and, as $v\perp\omega$, $P\omega=\omega$, so $|P\nabla\mu|\ge M_t(|\omega|\frac{\sqrt3}2-\varepsilon_\omega)\ge M_t\frac{|\omega|}2$.
In both cases $(\mu-\ell)^2+|P\nabla\mu|^2\ge\kappa_\omega^2M^2$. Lemma 7.1 ($k=d$, $O=B^\circ$, $S=Q^-$, $\lambda=\lambda_0/2$, $\Lambda=\Lambda_0$) and step 3 give, for every value
of $\xi$, $\mathbb E[\#\mathrm{Tan}_v(g;Q^-)\mid\xi]\le\frac{c_*}4|Q^-|\le\frac{c_*}4L^d$.

**(II) Transition region $B^\circ\setminus Q^-$: $\le C(1+|\ell|+M)^d(w+w'+2)(L+2w'+2)^{d-1}$.** Its volume is
$(L+2w'+2)^d-(L-2-2w)^d\le d(2w+2w'+4)(L+2w'+2)^{d-1}$. There $|\mu|_2\le C'_\chi(t+|\xi|)|\psi|_2\le C'_\chi C_dA'|c_\omega|\tau'(0)(t+|\xi|)a_L$ (Lemma 3.1(e)),
with $ta_L\le(M+1)/|\hat q(\omega)|$ and $a_L\le1$. Lemma 7.1 without the exponential and $\mathbb E(1+|\xi|)^d<\infty$ give the bound.

**(III) Boundary of $B$: $\le C(1+|\ell|)^d(L+2w'+2)^{d-1}$.** On $\partial B$, $g=F$. Lemma 7.1 for $\Phi=F$, $\mu=0$ (Lemma 4.1′(c)) on each face of dimension
$\ge2$, and its case $k=1$ on edges, as in [WN].

**(IV) Path events in $\Lambda_R^\circ$: $o(L^d)$.** $k_*(x)=(1-\chi(x))\psi(x)\ne0$ forces $\chi(x)<1$, hence $\operatorname{dist}(x,Q)>w'$. There Lemma 3.1(e) and step 5
give $|t\psi|_2\le C_dA'|c_\omega|(M+1)\tau'(w')/|\hat q(\omega)|\le1$, and for $s\in I$, $|\mu_s|_2\le C'_\chi(t+|s|)|\psi|_2\le C'_\chi(2+|\xi|/t)$. Lemma 7.2 ($m=d$) gives,
conditionally on $\xi$, at most $C|t-\xi|(1+|\ell|+|\xi|/t)^d\int_{\{\operatorname{dist}(x,Q)>w'\}}|\psi|$. Since $t\ge t_1\ge M\ge1$,
$\mathbb E[|t-\xi|(1+|\ell|+|\xi|/t)^d]\le C_\ell t$. By Lemma 3.1(f) and $ta_L\le(M+1)/|\hat q(\omega)|$:
$\mathrm{(IV)}\le C_\ell\frac{M+1}{|\hat q(\omega)|}2dA'|c_\omega|L^{d-1}\mathcal J'(w',L)=o(L^d)$ as $L\to\infty$.

**(V) Path events on $\partial\Lambda_R$: $\le C_\ell\frac{M+1}{|\hat q(\omega)|}|c_\omega|A'L^dR^{d-1-\beta'}$.** For $x\in\partial\Lambda_R$, $\operatorname{dist}(x,Q)\ge R/2\ge w'$ and $\chi(x)=0$,
so the bound on $|\mu_s|_2$ from (IV) holds, and by Lemma 3.1(c) $|k_*(x)|=|\psi(x)|\le a_L|c_\omega|\int_Q|\tilde q(x-y)|\,dy\le a_L|c_\omega|A'L^d(1+R/2)^{-\beta'}$. Summing
Lemma 7.2 over the faces of $\Lambda_R$ of dimension $1\le m\le d-1$ (total measure $\le C_dR^{d-1}$ for $R\ge1$) and the $2^d$ vertices, and taking $\mathbb E$ over $\xi$
($\mathbb E|t-\xi|(\dots)^m\le C_\ell t$, $ta_L\le(M+1)/|\hat q(\omega)|$) gives the bound. **This is the step that needs $\beta'>d-1$; with $q$ in place of $\tilde q$ it would need
$\beta>d-1$ (audit item A14).**

**Gain.** By Lemma 5.3(a) and Lemma 8.1′ (Q is a cube of side $L\ge4$, $Q^\circ\subset B^\circ$): $\mathbb EN_\star(B^\circ;F)\ge\mathbb EN_\star(Q^\circ;F)\ge c_*L^d$.

**Conclusion.** Choose $L$ (beyond the requirements) so large that $\mathrm{(II)}+\mathrm{(III)}+\mathrm{(IV)}\le\frac{c_*}4L^d$ and $\frac{c_*}4L^d\ge2$; possible since (II), (III)
are $O(L^{d-1})$ and (IV) is $o(L^d)$, with $M,w,w'$ fixed. Then choose $R_0$ so that also $\mathrm{(V)}\le1$ for $R\ge R_0$ (possible as $\beta'>d>d-1$). Then
$\Psi_j(t)-\mathbb EN(R)\le\frac{c_*}4L^d+\frac{c_*}4L^d+1-c_*L^d=1-\frac{c_*}2L^d\le-1$. $\square$ [proved]

### 5.4 Proof of Theorem LR

$\mathbb EN(R)<\infty$: a.s. $F$ is $\ell$-regular on $\Lambda_R$ (Corollary 6.3(a) with $\psi=0$), so Lemma 5.2(c) and Lemma 7.1 (with $\mu=0$, $\lambda=\lambda_0$) apply. By
Lemma 4.2′, $N(R)=N_\star(\Lambda_R;F^{(j)}+\xi_j\psi_j)$ with $F^{(j)}$ independent of $\xi_j$, so $\mathbb E[N(R)\mid\xi_j]=\Psi_j(\xi_j)$ a.s. (Fubini, §5.1) and
$\mathbb E\Psi_j(\xi_j)=\mathbb EN(R)$. Let $P^\perp$ be the orthogonal projection of $L^2(\mathbb R^d)$ onto $\operatorname{span}\{\varphi_j:j\in J_R\}^\perp$ and
$Y(x):=W(P^\perp q(x-\cdot))$. Then $F=Y+\sum_{j\in J_R}\xi_j\psi_j$ (as $q(x-\cdot)=P^\perp q(x-\cdot)+\sum_j\psi_j(x)\varphi_j$), $Y$ has $C^2$ paths
($F$ minus a finite sum of $C^\infty$ functions), $Y$ is independent of $(\xi_j)_{j\in J_R}$ (jointly Gaussian and uncorrelated), and $N(R)$ is a measurable
function of $(Y,(\xi_j))$. Lemma 4.3, Proposition 5.1 and Lemma 4.4 give, for $R\ge R_0$,
$$\operatorname{Var}N(R)\ \ge\ \sum_{j\in J_R}\operatorname{Var}\Psi_j(\xi_j)\ \ge\ \#J_R\,p(t_1)\ \ge\ (2L)^{-d}p(t_1)\,R^d .\qquad\square$$
[proved]

---

## 6. Corollary LR and the examples

### 6.1 Proof of Corollary LR

Assume $q\in C^{2k+3}$ real, $q\not\equiv0$, $|\partial^\alpha q(x)|\le A(1+|x|)^{-\beta-|\alpha|}$ ($|\alpha|\le2k+3$), $\beta>d/2$, $2k>d-\beta$.

(i) $(\mathrm H')$ holds, since $(1+|x|)^{-\beta-|\alpha|}\le(1+|x|)^{-\beta}$.

(ii) For $\omega\ne0$, the distributional derivative $\tilde q_\omega:=(\omega\cdot\nabla)^{2k}q$ is the classical one,
$\tilde q_\omega=\sum_{|\gamma|=2k}\frac{(2k)!}{\gamma!}\omega^\gamma\partial^\gamma q\in C^3$, and for $|\alpha|\le3$,
$|\partial^\alpha\tilde q_\omega(x)|\le A(|\omega_1|+\dots+|\omega_d|)^{2k}(1+|x|)^{-\beta-2k}$. So the decay part of (D) holds with $\beta':=\beta+2k>d$, for every $\omega\ne0$.

(iii) *A continuous representative of $\hat q$ off the origin.* For $j=1,\dots,d$, $p_j:=\partial_j^{2k}q\in L^1$, and Lemma 2.1 (with $\omega=e_j$) gives
$\widehat{p_j}(\xi)=(-1)^k\xi_j^{2k}\hat q(\xi)$ a.e. So $g_j:=(-1)^k\xi_j^{-2k}\widehat{p_j}$ is continuous on $U_j:=\{\xi_j\ne0\}$ and equals $\hat q$ a.e. there. On $U_i\cap U_j$,
$g_i=g_j$ a.e., hence everywhere (both continuous on an open set). So $g:=g_j$ on $U_j$ defines a continuous function on $\bigcup_jU_j=\mathbb R^d\setminus\{0\}$ with
$g=\hat q$ a.e. By Lemma 4.1′(a), $g\not\equiv0$, so $\{g\ne0\}$ is a non-empty open set.

(iv) For $\omega\ne0$, Lemma 2.1 gives $\widehat{\tilde q_\omega}=(-1)^k(\omega\cdot\xi)^{2k}g$ a.e. on $\mathbb R^d\setminus\{0\}$; both sides are continuous there, so they agree
everywhere, and at $\xi=\omega$: $c_\omega\widehat{\tilde q_\omega}(\omega)=g(\omega)$. Hence (D) holds exactly for the $\omega\ne0$ with $g(\omega)\ne0$. $\square$ [proved]

### 6.2 A symbol lemma

**Lemma 6.1.** Let $0<\nu<d$ and $\sigma\in C^\infty(\mathbb R^d\setminus\{0\})$ with (S0) $|\partial^\gamma\sigma(\xi)|\le B_\gamma|\xi|^{-\nu-|\gamma|}$ for $0<|\xi|\le2$, and (S$\infty$)
$|\partial^\gamma\sigma(\xi)|\le B_{\gamma,N}|\xi|^{-N}$ for $|\xi|\ge1$, for all $\gamma,N$. Then $p(x):=(2\pi)^{-d}\int\sigma(\xi)e^{ix\cdot\xi}d\xi$ is $C^\infty$ and
$|\partial^\alpha p(x)|\le C_\alpha(1+|x|)^{-(d-\nu)-|\alpha|}$ for all $\alpha$.

*Proof* (standard Littlewood–Paley argument; cf. [Gra14, §2.4]). $\xi^\alpha\sigma\in L^1$ for every $\alpha$ ($|\xi|^{|\alpha|-\nu}$ is integrable near $0$ as $\nu<d$; rapid decay at
$\infty$), so $p\in C^\infty$, $\partial^\alpha p=(2\pi)^{-d}\int(i\xi)^\alpha\sigma e^{ix\cdot\xi}d\xi$ is bounded, and it suffices to take $|x|\ge1$. Fix $\chi_0\in C^\infty_c(B(0,2))$ with
$\chi_0=1$ on $B(0,1)$, and $\eta(\xi):=\chi_0(\xi)-\chi_0(2\xi)$, supported in $\{\frac12\le|\xi|\le2\}$. (1) $(1-\chi_0)(i\xi)^\alpha\sigma$ is a Schwartz function (it vanishes
near $0$; (S0), (S$\infty$) bound its derivatives), so its inverse transform is $O(|x|^{-N})$ for every $N$. (2) For $\xi\ne0$,
$\chi_0(\xi)=\sum_{m\ge0}\eta(2^m\xi)$ (telescoping; $\chi_0(2^{M+1}\xi)=0$ once $2^{M+1}|\xi|\ge2$). Let $a_m(\xi):=(i\xi)^\alpha\sigma(\xi)\eta(2^m\xi)$, supported in
$A_m:=\{2^{-m-1}\le|\xi|\le2^{-m+1}\}$. By Leibniz and (S0), $|\partial^\gamma a_m|\le C_{\gamma}2^{m(\nu+|\gamma|-|\alpha|)}$ on $A_m$ (a derivative on $\sigma$ or on $\eta(2^m\cdot)$ costs
$\lesssim2^m$; one on $\xi^\alpha$ lowers its size $|\xi|^{|\alpha|}\approx2^{-m|\alpha|}$ by $\lesssim2^m$). With $I_m(x):=(2\pi)^{-d}\int a_me^{ix\cdot\xi}d\xi$, $|A_m|\le C2^{-md}$ and
$N$ integrations by parts ($e^{ix\cdot\xi}=|x|^{-2N}(-\Delta_\xi)^Ne^{ix\cdot\xi}$):
$|I_m(x)|\le C_N2^{m(\nu-|\alpha|-d)}\min\{1,(2^m/|x|)^{2N}\}$. The partial sums of $\sum_ma_m$ are dominated by $2|\xi^\alpha\sigma|\mathbf 1_{B(0,2)}\in L^1$, so
$\sum_mI_m$ converges uniformly to the inverse transform of $\chi_0(i\xi)^\alpha\sigma$. Let $m_0:=\max\{m\ge0:2^m\le|x|\}$ and fix $2N>d-\nu+|\alpha|$. Then
$\sum_{m\le m_0}C_N|x|^{-2N}2^{m(2N-(d-\nu+|\alpha|))}\le C|x|^{-(d-\nu)-|\alpha|}$ and $\sum_{m>m_0}C2^{-m(d-\nu+|\alpha|)}\le C|x|^{-(d-\nu)-|\alpha|}$, since
$d-\nu+|\alpha|>0$ and $2^{m_0}\le|x|<2^{m_0+1}$. $\square$ [proved]

### 6.3 Example 1: $q=\langle x\rangle^{-\beta}$, $\langle x\rangle:=(1+|x|^2)^{1/2}$, $d/2<\beta\le d$ (the plan's fallback)

*Symbol estimates.* By induction, $\partial^\alpha\langle x\rangle^{-\beta}=P_\alpha(x)\langle x\rangle^{-\beta-2|\alpha|}$ with $P_\alpha$ a polynomial of degree $\le|\alpha|$ (indeed
$\partial_i[P\langle x\rangle^{s}]=[(\partial_iP)(1+|x|^2)+s\,x_iP]\langle x\rangle^{s-2}$). So $|\partial^\alpha q|\le C_\alpha\langle x\rangle^{-\beta-|\alpha|}\le C'_\alpha(1+|x|)^{-\beta-|\alpha|}$ for all $\alpha$, and
Corollary LR applies with any $k$ such that $2k>d-\beta$ (e.g. $k=\lfloor d/4\rfloor+1$, as $d-\beta<d/2$).

*$\hat q>0$ off the origin.* $\langle x\rangle^{-\beta}=\Gamma(\beta/2)^{-1}\int_0^\infty t^{\beta/2-1}e^{-t}e^{-t|x|^2}dt$. For a Schwartz $\phi$, using
$\int e^{-t|x|^2}\hat\phi(x)dx=\int(\pi/t)^{d/2}e^{-|\xi|^2/(4t)}\phi(\xi)d\xi$ and Tonelli–Fubini (the double integral of the absolute values is
$\int|\phi|G<\infty$, since $G(\xi)\lesssim1+|\xi|^{\beta-d}$, resp. $1+\log(1/|\xi|)$ for $\beta=d$, is locally integrable), $\hat q=G$ with
$$G(\xi)=\frac{\pi^{d/2}}{\Gamma(\beta/2)}\int_0^\infty t^{(\beta-d)/2-1}e^{-t}e^{-|\xi|^2/(4t)}\,dt,$$
continuous and strictly positive on $\mathbb R^d\setminus\{0\}$. So the representative $g$ of §6.1 is $G$, and (D) holds for **every** $\omega\ne0$.

*Long range.* $\hat K=|\hat q|^2=G^2$ is unbounded near $0$ ($G(\xi)\asymp|\xi|^{\beta-d}$ for $\beta<d$, $\asymp\log(1/|\xi|)$ for $\beta=d$), so $K\notin L^1$. (Directly: $q>0$ and
$K(x)\ge\int_{|z|\le|x|}q(x+z)q(z)dz\ge c\langle x\rangle^{-\beta}\int_{|z|\le|x|}q\ge c|x|^{d-2\beta}$, resp. $c|x|^{-d}\log|x|$.) Theorem LR gives
$\operatorname{Var}N_\star(\Lambda_R;F)\ge cR^d$ at every level, for both counts. [proved]

### 6.4 Example 2: Cauchy covariances $K=\langle x\rangle^{-a}$, $0<a<d$

Let $\nu:=(d-a)/2\in(0,d/2)$ and, for $\mu>0$, $s>0$: $I_\mu(s):=\int_0^\infty t^{-\mu-1}e^{-t-s/(4t)}dt$.

*Step 1 (spectral density).* As in §6.3, $\hat K(\xi)=m(|\xi|^2)$ with $m(s)=C_aI_\nu(s)$, $C_a:=\pi^{d/2}/\Gamma(a/2)$ (here $t^{a/2-1}t^{-d/2}=t^{-\nu-1}$). $m$ is smooth and
positive on $(0,\infty)$ and $m^{(j)}=C_a(-\frac14)^jI_{\nu+j}$ (differentiation under the integral, dominated on compact subsets of $(0,\infty)$).

*Step 2 (bounds on $I_\mu$).* (B1) For all $s>0$: $I_\mu(s)\le\int_0^\infty t^{-\mu-1}e^{-s/(4t)}dt=\Gamma(\mu)(4/s)^\mu$ (substitute $u=s/(4t)$).
(B2) For $0<s\le4$: $I_\mu(s)\ge e^{-1}\int_0^1t^{-\mu-1}e^{-s/(4t)}dt=e^{-1}(4/s)^\mu\int_{s/4}^\infty u^{\mu-1}e^{-u}du\ge e^{-1}(4/s)^\mu\int_1^\infty u^{\mu-1}e^{-u}du$.
(B3) For $s\ge1$, substitute $t=\frac{\sqrt s}2e^v$ (so $t+\frac s{4t}=\sqrt s\cosh v$, $dt/t=dv$):
$I_\mu(s)=(\frac{\sqrt s}2)^{-\mu}\int_{\mathbb R}e^{-\mu v}e^{-\sqrt s\cosh v}dv$. Since $\sqrt s\ge1$, $e^{-\sqrt s\cosh v}\le e^{-\sqrt s}e^{-(\cosh v-1)}$, so
$I_\mu(s)\le C_\mu s^{-\mu/2}e^{-\sqrt s}$; and since $\cosh v-1\le v^2\le s^{-1/2}$ for $|v|\le s^{-1/4}$, $I_\mu(s)\ge c_\mu s^{-\mu/2-1/4}e^{-\sqrt s}$.

*Step 3 ($G:=m^{1/2}$).* By Faà di Bruno, for $j\ge1$, $G^{(j)}$ is a finite combination of terms $m^{1/2-r}\prod_{i=1}^rm^{(j_i)}$ with $r\ge1$, $j_i\ge1$,
$\sum j_i=j$. For $0<s\le4$: $m\asymp s^{-\nu}$ (B1, B2) and $|m^{(j_i)}|\le Cs^{-\nu-j_i}$ (B1), so each term is $\le Cs^{-\nu/2-j}$. For $s\ge1$: $m\ge cs^{-\nu/2-1/4}e^{-\sqrt s}$
and $|m^{(j_i)}|\le Ce^{-\sqrt s}$ (B3), so each term is $\le Cs^{(\nu/2+1/4)(r-1/2)}e^{-\sqrt s/2}$. Also $G\le Cs^{-\nu/2}$ ($s\le4$) and $G\le Ce^{-\sqrt s/2}$ ($s\ge1$).

*Step 4 ($\sigma(\xi):=G(|\xi|^2)$).* By induction, $\partial^\gamma[G(|\xi|^2)]=\sum_{|\gamma|/2\le j\le|\gamma|}G^{(j)}(|\xi|^2)P_{\gamma,j}(\xi)$ with $P_{\gamma,j}$ homogeneous of degree $2j-|\gamma|$. Hence
$|\partial^\gamma\sigma(\xi)|\le C|\xi|^{-\nu-|\gamma|}$ for $0<|\xi|\le2$, and $|\partial^\gamma\sigma(\xi)|\le C(1+|\xi|)^{N_\gamma}e^{-|\xi|/2}$ for $|\xi|\ge1$: (S0) and (S$\infty$) of Lemma 6.1 hold
with $\nu=(d-a)/2<d$.

*Step 5 ($q$).* $q:=\mathcal F^{-1}\sigma$ is real and even, and $\sigma\in L^1\cap L^2$ ($\sigma\lesssim|\xi|^{-\nu}$ near $0$ with $2\nu<d$). By Lemma 6.1, $q\in C^\infty$ and
$$|\partial^\alpha q(x)|\le C_\alpha(1+|x|)^{-\frac{d+a}2-|\alpha|}\qquad\text{for all }\alpha .$$
So $(\mathrm H')$ and the hypothesis of Corollary LR hold with $\beta=\frac{d+a}2\in(\frac d2,d)$, for every $k$ with $2k>d-\beta=\nu$. The continuous representative of
$\hat q$ off $0$ is $\sigma>0$, so (D) holds for **every** $\omega\ne0$.

*Step 6 (the covariance is $K$).* By Parseval, $\int q(x+z)q(z)\,dz=(2\pi)^{-d}\int e^{ix\cdot\xi}\sigma(\xi)^2d\xi=(2\pi)^{-d}\int e^{ix\cdot\xi}\hat K(\xi)d\xi=K(x)$ (Fourier
inversion: $K$ continuous, $\hat K\in L^1$).

*Step 7 (two-sided bound).* Theorem LR gives $\operatorname{Var}N_\star(\Lambda_R;F)\ge cR^d$ ($R\ge R_0$), every $\ell$, both counts. For the upper bound we cite:
**[BMM25, Corollary 2(1)]** *Suppose Assumption 1 holds and let $\ell\in\mathbb R$, $\star\in\{\mathrm{ES},\mathrm{LS}\}$. If $f$ is regularly varying with index $\beta\in(0,d)$ and
remainder $L$ (i.e. $K(x)=|x|^{-\beta}L(|x|)$ with $L$ slowly varying), there is $c>0$ with $\operatorname{Var}[N_\star(R)]\le cR^{2d-\beta}L(R)$ for all $R\ge1$*, where
**[BMM25, Assumption 1]** is: (1) $f$ is $C^3$ a.s.; (2) $\max_{|\alpha|\le2}|\partial^\alpha K(x)|\to0$ as $|x|\to\infty$; (3) the support of the spectral measure contains an open
set or a sphere $a\mathbb S^{d-1}$. Check: (1) all $\partial^\alpha q\in L^2$, so by Lemma 4.1′(b) applied to higher derivatives $F\in C^m$ for every $m$; (2)
$\partial^\alpha K=P_\alpha\langle x\rangle^{-a-2|\alpha|}\to0$; (3) the spectral density $(2\pi)^{-d}m(|\xi|^2)$ is positive everywhere; regular variation:
$K(x)=|x|^{-a}L(|x|)$, $L(r)=(1+r^{-2})^{-a/2}\to1$. (BMM25 use $[-R/2,R/2]^d$; apply their bound at $2R$.) Hence
$$c\,R^d\ \le\ \operatorname{Var}N_\star(\Lambda_R;F)\ \le\ C\,R^{2d-a}\qquad(R\ge R_0),$$
for every $\ell$ and both counts. [proved; the upper bound is the cited BMM25 Corollary 2(1) with its hypotheses verified]

### 6.5 Example 3: an oscillating long-range kernel, $q=\cos(\eta\cdot x)\langle x\rangle^{-\beta}$, $d/2<\beta\le d$, $\eta\ne0$

Take $\omega\ne0$ with $\omega\perp\eta$ (possible as $d\ge2$). Then $(\omega\cdot\nabla)\cos(\eta\cdot x)=0$, so $\tilde q=\cos(\eta\cdot x)\,(\omega\cdot\nabla)^{2k}\langle x\rangle^{-\beta}$ and, by Leibniz
and §6.3, $|\partial^\alpha\tilde q|\le C(1+|\eta|)^3(1+|x|)^{-\beta-2k}$ for $|\alpha|\le3$ (similarly $(\mathrm H')$ holds). Take $2k>d-\beta$. As tempered distributions,
$\hat q(\xi)=\frac12(G(\xi-\eta)+G(\xi+\eta))$ with $G$ from §6.3, which is continuous and positive off $\{\pm\eta\}$; since $\omega\cdot(\pm\eta)=0$, the set $\{\omega\cdot\xi\ne0\}$
avoids $\pm\eta$, and Lemma 2.1 gives $c_\omega\widehat{\tilde q}(\omega)=\frac12(G(\omega-\eta)+G(\omega+\eta))>0$. So Theorem LR applies. Here $\hat K=|\hat q|^2$ is unbounded near
$\pm\eta$, so $K\notin L^1$, while $\hat K(0)=G(\eta)^2$ is finite: the spectral singularity sits away from the origin and $K$ oscillates. [proved]

**What Theorem LR does not cover.** Fields without a white-noise representation $q\in L^2$ (e.g. monochromatic random waves, whose spectral measure is
singular), and kernels for which no single direction $\omega$ and even-order directional derivative make the decay integrable, e.g. $\hat q$ singular
on a whole sphere or at frequencies spanning $\mathbb R^d$; the latter are partly handled by the $P(\partial)$ extension in §9.

---

## 7. Literature and novelty

**Searches done (21 December 2026).**
(a) arXiv API (`export.arxiv.org`), six abstract-keyword queries, newest first: `abs:"long-range" AND abs:excursion AND abs:components`,
`abs:"regularly varying" AND abs:excursion`, `abs:"long-range dependence" AND abs:components AND abs:Gaussian`, `abs:"Cauchy field"`,
`abs:"component count" AND abs:"long-range"`, `abs:"nodal domains" AND abs:"long-range"`. **All six failed** (HTTP 429 rate limit or timeout); they count
as not done.
(b) Five web searches, on: variance lower bounds for the number of excursion/level-set components of long-range (regularly varying, Cauchy)
Gaussian fields; the same for $d\ge3$ and "volume order"; 2025–2026 work of Beliaev, McAuley, Muirhead on component counts; fluctuations of
nodal-domain counts under long-range dependence. Hits: BMM22, BMM24, BMM25, McA26, MM25, arXiv:2403.03033 (CLTs for the unbounded excursion
component), McAuley's lecture slides "Topology of smooth Gaussian fields" (June 2026), slides of Lachièze-Rey on topological functionals, and
arXiv:2606.15630 (fluctuations of excursion *volumes*; it does not treat component counts — checked: the words "component"/"connected" do not occur).
(c) Read (copies in /tmp only): BMM20 (arXiv:1905.09759); BMM22 (arXiv:1908.10708): §2, Theorem 2.7, Assumptions 2.1, 2.5, 2.6, 2.13, Corollaries 2.12
and 2.14, the remark on long-range dependence after Theorem 2.7, the definition of Dini derivatives (§4); BMM25: §1.2, Assumption 1, Theorem 4 and
Corollary 2, Lemmas 2 and 12 with their proofs; McA26 §1; MM25: main theorems and the extensivity proposition; the June 2026 slides;
and [WN, §14] (searches of December 2026 by keyword and by author).

**What is in print.**

1. *Short range* ($K\in L^1$): $\operatorname{Var}N_\star\asymp R^d$ with $\sigma^2>0$ [BMM24: $\beta>9d$, $\int q>0$; BMM25, Theorem 3 with [WN], Corollary B: $\beta>d$, any $q$].
2. *$d=2$, long range.* [BMM22, Theorem 2.7], exact hypotheses: $f:\mathbb R^2\to\mathbb R$ Gaussian, $C^3$ a.s., $\operatorname{Var}f(x)=1$, $\operatorname{Cov}\nabla f(x)=cI_2$,
   $\max_{|\alpha|\le2}|\partial^\alpha\kappa(x)|\to0$, and $\nabla^2f(0)$ and $(f(x),f(0),\nabla f(x),\nabla f(0))$ non-degenerate for $x\ne0$ (Assumption 2.1); the
   spectral measure has a density $\rho$ on a neighbourhood $V$ of $0$ with $\inf_V\rho>0$ (Assumption 2.5); and either the four-arm decay
   Assumption 2.6 or a spectral singularity $g(r):=\inf_{B(2r)}\rho\to\infty$ ($r\to0$). Conclusion: if $c_\star$ has $\partial_+c_\star(\ell)>0$ or $\partial^+c_\star(\ell)<0$
   (or one of the left analogues), then $\operatorname{Var}N_\star(D_R,\ell)\ge cR^2g(1/R)$ for open rectangles $D$. For $\kappa\sim|x|^{-\alpha}$, $0<\alpha<2$, this is
   $\approx R^{4-\alpha}$ (BMM22's remark after Theorem 2.7; BMM25 §1.2 quotes it as "$R^{2-\beta}L(R)$", evidently a misprint for $R^{4-\beta}L(R)$).
   The level condition is verified in print only through BMM20: for Bargmann–Fock (BMM22, Corollary 2.12) and for fields satisfying BMM22's
   Assumption 2.13 (Corollary 2.14): isotropy; $\chi:=-\sqrt3\,\partial^{(2,0)}\kappa(0)/\sqrt{\partial^{(4,0)}\kappa(0)}\ge1$; $\max_{|\alpha|\le3}|\partial^\alpha\kappa(x)|\le c|x|^{-1-\nu}$
   ($|x|\ge1$); two conditional-mean inequalities; and one-arm decay $P(\mathrm{Arm}_0(r,R))\le c_1(r/R)^{c_2}$. The levels obtained are
   $\ell\in(-\epsilon,C)\cup(\sqrt2/\chi,\infty)$ (ES) and $|\ell|>\sqrt2/\chi$ (LS).
3. *$d=2$, nodal set.* [NS20]: $\operatorname{Var}\ge cR^\eta$ with a small unquantified $\eta>0$, proved for locally converging ensembles on $S^2$; BMM25 and
   McA26 expect the proof to extend to the Euclidean plane.
4. *Discrete, $d\ge3$.* [MM25], lattice GFF ($K(x)\sim c|x|^{2-d}$): variance asymptotics at $\ell\ne\pm\ell_c$, and extensivity $\operatorname{Var}N\ge cR^d$ at every
   level, through an independent i.i.d. component of the lattice field — not available for smooth fields.
5. *Upper bounds, all $d$.* [BMM25, Theorem 4 / Corollary 2]: $\operatorname{Var}N_\star\le CR^{2d-\alpha}$ under $\alpha$-power decay (used in Example 2).
6. *Surveys.* McA26 §1: "if $K(x)\sim|x|^{-\alpha}$ … and some additional regularity assumptions hold, then [bmm22, bmm24b] there exist $c_2>c_1>0$ such that
   $c_1R^{2d-\alpha}\le\operatorname{Var}\le c_2R^{2d-\alpha}$ … the lower bound requires some condition which should hold for generic $\ell$". The lower bound comes from
   BMM22, which is planar. McAuley's June 2026 slides list, under "Case 2: regularly varying covariance", only the lattice-GFF theorem of MM25 ($d=3$).
   BMM25 §1.2: "Outside of the short-range correlated fields covered by [BMM24], the existing second-order results are limited to variance bounds which
   are mostly sub-optimal and apply only to planar fields."

**Verdict.**

- **$d\ge3$: NEW AS FAR AS WE CAN TELL.** We found no lower bound of any polynomial order on $\operatorname{Var}N_\star$ for a continuous field with
  $K\notin L^1$ in $d\ge3$; the only long-range result in $d\ge3$ is the lattice one of MM25.
- **$d=2$, level by level.** Where BMM22's hypotheses hold *and* the Dini condition is verified, BMM22 gives the stronger $R^2g(1/R)$: **KNOWN there,
  with a better rate.** We did not find a long-range field of our class for which a published source verifies all of these; the only verification
  route is Assumption 2.13, and we found no long-range field for which its one-arm decay and conditional-mean inequalities are checked in print
  (we did not settle whether such a field exists). Specifically:
  * *LS at $\ell=0$:* $c_{\rm LS}$ is even (as $F\overset d=-F$), so a non-zero Dini derivative at $0$ needs a corner of $c_{\rm LS}$ at $0$; BMM20 prove $c_\star\in C^1$ for a
    wide class, and we found no field for which the Dini condition at the nodal level is established. Otherwise only $R^\eta$ (NS20, sphere).
    **NEW AS FAR AS WE CAN TELL** for every field of our class.
  * *Cauchy fields (Example 2, $d=2$):* $\partial^{(2,0)}\kappa(0)=-a$ and $\partial^{(4,0)}\kappa(0)=3a(a+2)$, so $\chi=\sqrt{a/(a+2)}<1$ and Assumption 2.13 fails; for
    $a\le1$ its decay condition fails too. No level is verified in print: **NEW AS FAR AS WE CAN TELL** at every level (our $R^2$ is below the
    expected $R^{4-a}$).
  * *Example 3 ($d=2$):* $\rho=|\hat q|^2$ is bounded near $0$, so only BMM22's case (1) could apply, which needs the four-arm decay Assumption 2.6
    (BMM20 derive it from one-arm decay at level $0$ and $\max_{|k|\le3}|\partial^kK(t)|\le c|t|^{-1-\nu}$). In any case the level condition is verified in print
    only for isotropic fields (Assumption 2.13), and Example 3 is not isotropic. **NEW AS FAR AS WE CAN TELL.** The same applies to every
    non-isotropic $q$ covered by Corollary LR.
- **Method.** As in [WN], the idea of resampling independent local pieces of the noise and inserting a large local bump is BMM24's and MM25's. New here,
  as far as we can tell: derivative bumps, which make the bump response decay like $\tilde q$ ($\beta'>d$) although $q\notin L^1$; the observation that every
  other step needs only $q\in L^2$; and the repair of the hidden decay use A14.

---

## 8. Ball version

**Setting.** $D_R:=\bar B(0,R)$, stratified by $D_R^\circ$ and $S_R:=\partial D_R$, and $N_\star(D_R;u):=N_\star(D_R^\circ;u)$ (components of $X_\star(u)$
contained in the open ball). For $x\ne0$ let $P_x:=I-xx^T/|x|^2$ and $\nabla_Su(x):=P_x\nabla u(x)$. A *stratified critical point* of $u$ is
$x\in D_R^\circ$ with $\nabla u(x)=0$, or $x\in S_R$ with $\nabla_Su(x)=0$; $u$ is *$\ell$-regular on $D_R$* if it has none at level $\ell$. Such a point is
*strongly non-degenerate* if $\det\nabla^2u(x)\ne0$ (interior), resp. if $\nabla u(x)\ne0$ and the Hessian of $u|_{S_R}$ at $x$ is non-degenerate (sphere).
$\Theta_u:=|\nabla u|+|u-\ell|$ on $D_R^\circ$ and $\Theta_u:=|\nabla_Su|+|u-\ell|$ on $S_R$ is lower semicontinuous on $D_R$ (if $x_n\to x\in S_R$, then
$\liminf|\nabla u(x_n)|\ge|\nabla u(x)|\ge|\nabla_Su(x)|$ and $\nabla_Su(x_n)\to\nabla_Su(x)$), so the semicontinuity remark in the proof of [WN, Lemma 5.4]
holds verbatim. If $u$ is $\ell$-regular on $D_R$, then $N_\star(D_R;u)<\infty$: every component contained in $D_R^\circ$ contains a point of the compact
set $\{u=\ell\}\cap D_R$, near each such point $\nabla u\ne0$ and $X_\star(u)\cap B(y,r)$ is connected for small $r$, so finitely many balls meet every
such component, each ball only one.

**Theorem Ball.** *Under the hypotheses of Theorem LR, and also under those of [WN, Theorem A], for every $\ell\in\mathbb R$ and
$\star\in\{\mathrm{LS},\mathrm{ES}\}$ there are $c>0$ and $R_0$ with $\operatorname{Var}N_\star(D_R;F)\ge cR^d$ for all $R\ge R_0$.*
[proved]

**Lemma 8.1 (Morse continuity on the ball; replaces [BMM25, Lemma 12]).** *Let $U\supset D_R$ be open, $f,g\in C^2(U)$ and $u_t:=f+t(g-f)$. If
$u_t$ is $\ell$-regular on $D_R$ for every $t\in[0,1]$, there is a homeomorphism $\Phi$ of $D_R$ with $\Phi(S_R)=S_R$ and
$\Phi(X_\star(u_0)\cap D_R)=X_\star(u_1)\cap D_R$. In particular $N_\star(D_R;u_0)=N_\star(D_R;u_1)$.*

*Proof.* Put $T:=g-f$, so $\partial_tu_t=T$. *Step 1 (uniform regularity).* There are $\rho\in(0,R/4)$, $\eta>0$, $c_0>0$ with $\bar B(0,R+\rho)\subset U$ such that
for all $t\in[0,1]$ and $|x|\le R+\rho$ with $|u_t(x)-\ell|\le2\eta$: (a) $|\nabla u_t(x)|\ge c_0$, and (b) $|P_x\nabla u_t(x)|\ge c_0$ if also $|x|\ge R-2\rho$.
Otherwise there are $(t_n,x_n)$ with $|u_{t_n}(x_n)-\ell|\to0$ and either $\operatorname{dist}(x_n,D_R)\to0$, $\nabla u_{t_n}(x_n)\to0$, or $|x_n|\to R$,
$P_{x_n}\nabla u_{t_n}(x_n)\to0$; a limit point $(t,x)$ ($(t,x)\mapsto(u_t,\nabla u_t)$ is continuous) is a level-$\ell$ stratified critical point of $u_t$ in $D_R$
(a point of $S_R$ with $\nabla u_t=0$ has $\nabla_Su_t=0$). *Step 2 (vector field).* Take $\theta\in C^\infty$ radial, $0\le\theta\le1$, $\theta=0$ on $B(0,R-2\rho)$,
$\theta=1$ off $B(0,R-\rho)$, and $\zeta\in C^\infty_c((-\frac32\eta,\frac32\eta))$, $0\le\zeta\le1$, $\zeta=1$ on $[-\eta,\eta]$. For $|x|<R+\rho$ let
$$V_t(x):=-\zeta(u_t(x)-\ell)\,T(x)\Big[\theta(x)\frac{P_x\nabla u_t(x)}{|P_x\nabla u_t(x)|^2}+(1-\theta(x))\frac{\nabla u_t(x)}{|\nabla u_t(x)|^2}\Big]\quad(:=0\text{ where }\zeta(u_t-\ell)=0).$$
By Step 1 every denominator that occurs with a non-zero coefficient is $\ge c_0^2$, so $V$ is continuous in $(t,x)$, $C^1$ in $x$ ($\nabla u_t\in C^1$, $T\in C^2$,
$P_x$ smooth for $x\ne0$, $\theta=0$ near $0$), and bounded. Since $\nabla u\cdot P_x\nabla u=|P_x\nabla u|^2$,
$$\nabla u_t\cdot V_t=-\zeta(u_t-\ell)\,T .\qquad(8.1)$$
For $R-\rho\le|x|<R+\rho$, $\theta=1$ and $V_t(x)\perp x$. *Step 3 (flow).* Let $\Phi_\tau$ be the flow of $\dot x=V_\tau(x)$, $\tau\in[0,1]$. Each sphere $S_r$,
$R-\rho\le r<R+\rho$, is invariant ($\frac d{d\tau}|x|^2=2x\cdot V=0$ there, and uniqueness), so trajectories from $D_R^\circ$ stay in $D_R^\circ$, those from $S_R$
stay on $S_R$, and they exist on $[0,1]$. The same holds backward, so $\Phi_\tau$ is a homeomorphism of $D_R$ with $\Phi_\tau(S_R)=S_R$.
*Step 4 (signs are preserved).* For $x\in D_R$ let $G(\tau):=u_\tau(\Phi_\tau x)-\ell$. By (8.1), $G'(\tau)=\big(T(1-\zeta(u_\tau-\ell))\big)(\Phi_\tau x)$, which is $0$ whenever
$|G(\tau)|\le\eta$. If $G(0)=0$, the set of $\tau$ with $G=0$ on $[0,\tau]$ is closed and open in $[0,1]$, so $G\equiv0$. If $G(0)>0$ and $G$ had a zero, at the
first zero $\tau_1>0$ we would have $|G|<\eta$ on some $(\tau_1-\epsilon,\tau_1]$, so $G$ would be constant $=0$ there, a contradiction; likewise if $G(0)<0$.
Hence $\operatorname{sign}(u_1(\Phi_1x)-\ell)=\operatorname{sign}(u_0(x)-\ell)$ on $D_R$, and since $\Phi_1$ is a bijection of $D_R$, $\Phi:=\Phi_1$ maps $X_\star(u_0)\cap D_R$ onto
$X_\star(u_1)\cap D_R$. *Step 5.* By the proof of [WN, Lemma 5.3(b)] (with $O=D_R^\circ$), $N_\star(D_R;u)$ is the number of components of $X_\star(u)\cap D_R$
that do not meet $S_R$, which the homeomorphism $\Phi$ of the pair $(D_R,S_R)$ preserves. $\square$ [proved]

Consequently $N_\star(D_R;\cdot)$ is locally constant (hence Borel) on the open set of $u\in C^2(\overline{U_R})$ that are $\ell$-regular on $D_R$, exactly as in
[WN, §3].

**Lemma 8.2 (one-point jump on the ball; replaces [BMM25, Lemma 2]).** *Let $U\supset D_R$ be open, $g\in C^2(U)$, and let $x_0$ be a strongly
non-degenerate stratified critical point of $g$ at level $\ell$ which is the only level-$\ell$ stratified critical point of $g$ in $D_R$. Then there is an open
$W_0\ni x_0$ such that for every $h\in C^2_c(W_0)$ with $h(x_0)>0$ and every sufficiently small $\delta>0$:
$|N_\star(D_R;g+\delta h)-N_\star(D_R;g-\delta h)|\le1$.*
(a) *$x_0\in S_R$* (here $h(x_0)>0$ is not needed). [proved]
(b) *$x_0\in D_R^\circ$.* [proved]

*Proof of (a).* Let $e:=\nabla g(x_0)/|\nabla g(x_0)|$ ($\nabla g(x_0)\ne0$ by strong non-degeneracy) and $Z_r:=\{x_0+z+\tau e:\ z\perp e,\ |z|<r,\ |\tau|<r\}$. Choose
$r\in(0,1]$ with $\bar Z_r\subset U$, $\partial_eg\ge c_1:=|\nabla g(x_0)|/2$ on $\bar Z_r$, and $|g(x_0+z)-\ell|\le c_1r/4$ for $z\perp e$, $|z|<r$ (possible as
$g(x_0+z)-\ell=\nabla g(x_0)\cdot z+O(|z|^2)=O(|z|^2)$). Let $W_0:=Z_r$, $h\in C^2_c(Z_r)$ and $\delta_0>0$ with $\delta_0\|h\|_{C^1}\le c_1\min(\frac12,\frac r8)$.
For $|s|\le\delta_0$, $u_s:=g+sh$ has $\partial_eu_s\ge c_1/2$ on $Z_r$ and $|u_s(x_0+z)-\ell|<c_1r/2$, so for each $z$ the function
$\tau\mapsto u_s(x_0+z+\tau e)$ on $(-r,r)$ is increasing and crosses $\ell$ exactly once, at $\varphi_s(z)$. Hence $\{u_s\ge\ell\}\cap Z_r=\{\tau\ge\varphi_s(z)\}$ and
$\{u_s=\ell\}\cap Z_r=\{\tau=\varphi_s(z)\}$ are non-empty and connected ($\varphi_s$ is continuous), i.e. **$X_\star(u_s)\cap Z_r$ lies in a single component of
$X_\star(u_s)$.** Fix $0<\delta<\delta_0$ and $X^\pm:=X_\star(g\pm\delta h)$. *Claim:* a set $C$ is a component of $X^+$ with $C\subset D_R^\circ$ and $C\cap Z_r=\emptyset$
iff it is a component of $X^-$ with these properties. Indeed, let $C$ be such a component of $X^+$ and $N:=\mathbb R^d\setminus\operatorname{supp}h\supset C$ (open). Near each
$y\in C$, $g\pm\delta h=g$, and $y\in D_R^\circ$ is not a level-$\ell$ critical point of $g$ (the only one in $D_R$ is $x_0\in S_R$), so $X^+$ is locally connected at $y$
(a $C^2$ hypersurface, a $C^2$ domain with boundary, or a full neighbourhood). Hence $C$ is open in $X^+$, so open in $X^+\cap N=X^-\cap N$, which is open in $X^-$.
$C$ is compact, hence closed in $X^-$, and connected, so it is a component of $X^-$. The converse is symmetric. Therefore
$N_\star(D_R;g\pm\delta h)=N_1+n_\pm$, where $N_1$ counts the components of the Claim (the same for both signs) and $n_\pm\in\{0,1\}$ counts the components of $X^\pm$
contained in $D_R^\circ$ that meet $Z_r$ (at most one component meets $Z_r$). So the difference is at most $1$. $\square$ [proved]

*Proof of (b).* Take $W_0:=D_R^\circ$ and write $N(u):=N_\star(D_R;u)$, $X:=X_\star$, $H:=\nabla^2g(x_0)$ (invertible).

*Step 1 (level shift).* For $h\in C^2_c(W_0)$ with $h(x_0)>0$ and small $\delta>0$: $N(g\pm\delta h)=N(g\pm\delta h(x_0))$. Indeed, use $v_\theta:=g\pm[(1-\theta)\delta h+\theta\delta h(x_0)]$,
$\theta\in[0,1]$, in Lemma 8.1. On a ball $V\ni x_0$ on which $h>0$ and $\nabla g$ is a diffeomorphism onto its image (inverse function theorem), $v_\theta$ has a
unique critical point $y_\theta$, $|y_\theta-x_0|\le C\delta$, with value $g(y_\theta)\pm[(1-\theta)\delta h(y_\theta)+\theta\delta h(x_0)]=\ell\pm\delta h(x_0)+O(\delta^2)\ne\ell$; on $D_R\setminus V$,
$\Theta_g\ge\varepsilon_V>0$ (semicontinuity, compactness) and $\|v_\theta-g\|_{C^1}\le C\delta<\varepsilon_V/2$. So every $v_\theta$ is $\ell$-regular on $D_R$. *Hence it suffices to show
$|N(g+c)-N(g-c)|\le1$ for all small constants $c>0$.*

*Step 2 ($g$ made exactly quadratic near $x_0$).* Let $\lambda_H:=\|H^{-1}\|^{-1}$ and choose $r_0>0$ with $\bar B(x_0,2r_0)\subset D_R^\circ$ and $\|\nabla^2g-H\|\le\lambda_H/8$ on
$B(x_0,2r_0)$. Let $\rho\in C^\infty_c(B(0,2))$, $0\le\rho\le1$, $\rho=1$ on $B(0,1)$, $|\nabla\rho|\le2$, $T_2(x):=\ell+\frac12(x-x_0)^TH(x-x_0)$ and
$g_s:=g+s\rho(\frac{x-x_0}{r_0})(T_2-g)$, $s\in[0,1]$. For $0<|y|<2r_0$, Taylor's formula gives $|\nabla g(x_0+y)-Hy|\le\frac{\lambda_H}8|y|$ and
$|(T_2-g)(x_0+y)|\le\frac{\lambda_H}{16}|y|^2$, so $|\nabla g_s(x_0+y)-Hy|\le(1-s\rho)|\nabla g-Hy|+|T_2-g|\frac2{r_0}\le\frac38\lambda_H|y|<|Hy|$: $x_0$ is the only critical
point of $g_s$ in $B(x_0,2r_0)$, and $g_s(x_0)=\ell$. Off $B(x_0,2r_0)$, $g_s=g$, and by semicontinuity of $\Theta_g$ there is $\delta_1>0$ such that $g$ has no stratified
critical point in $D_R\setminus B(x_0,2r_0)$ with value in $[\ell-\delta_1,\ell+\delta_1]$ (a limit of stratified critical points is one). So for $0<c<\delta_1$ all $g_s\pm c$ are
$\ell$-regular on $D_R$, and Lemma 8.1 gives $N(g\pm c)=N(g_1\pm c)$. Moreover $g_1=T_2$ on $B(x_0,r_0)$, and $x_0$ is the only level-$\ell$ stratified critical point
of $g_1$ in $D_R$, with $\nabla^2g_1(x_0)=H$.

*Step 3 (normal form).* Let $e_1,\dots,e_d$ be an orthonormal eigenbasis of $H$, eigenvalues $\lambda_i$, the first $p$ negative. For $\kappa>0$ let
$Lz:=\kappa\sum_i(2/|\lambda_i|)^{1/2}z_ie_i$, with $\kappa$ so small that $x_0+L\bar B(0,3)\subset B(x_0,r_0)$. Then $g_1(x_0+Lz)-\ell=\kappa^2Q_0(z)$ for $|z|\le3$, where
$Q_0(z):=|z''|^2-|z'|^2$, $z=(z',z'')\in\mathbb R^p\times\mathbb R^{d-p}$. Fix $\vartheta\in C^\infty([0,\infty))$ non-increasing, $\vartheta=1$ on $[0,1]$, $\vartheta=0$ on $[2,\infty)$, and let
$h_1(x_0+Lz):=\vartheta(|z|)$, $h_1:=0$ off $\Omega:=x_0+L\bar B(0,2)$. Step 1 for $(g_1,h_1)$ gives $N(g_1\pm c)=N(u_\pm)$, $u_\pm:=g_1\pm ch_1$, for small $c$; and
$(u_\pm-\ell)(x_0+Lz)=\kappa^2F_\pm(z)$ for $|z|\le3$, with $F_\pm:=Q_0\pm\gamma\vartheta(|z|)$, $\gamma:=c/\kappa^2\in(0,1)$.

*Step 4 (the local pieces).* Let $A^\pm:=X(u_\pm)\cap\Omega$ and $\Sigma:=X(g_1)\cap\partial\Omega=X(u_\pm)\cap\partial\Omega$ ($h_1=0$ on $\partial\Omega$), so $\Sigma\subset A^\pm$. We show:
**(L1)** $A^\pm$ has at most two components; **(L2)** if $\Sigma=\emptyset$, one of $A^\pm$ is empty and the other is connected; **(L3)** if $\Sigma\ne\emptyset$, every component of
$A^\pm$ meets $\Sigma$. Work in the coordinates $z$, with $a:=|z'|$, $b:=|z''|$, $(a,b)=r(\cos\phi,\sin\phi)$, $\phi\in[0,\frac\pi2]$, so $Q_0=-r^2\cos2\phi$. For $0<r\le2$ (using
$\gamma\vartheta(r)/r^2=\gamma/r^2>1$ for $r<\sqrt\gamma$, and $\le1$ for $r\ge\sqrt\gamma$): $F_+\ge0$ iff $r\le\sqrt\gamma$ or $\cos2\phi\le\gamma\vartheta(r)/r^2$; $F_-\ge0$ iff $r\ge\sqrt\gamma$ and
$\cos2\phi\le-\gamma\vartheta(r)/r^2$; $F_\pm=0$ iff $r\ge\sqrt\gamma$ and $\phi=\phi_\pm(r):=\frac12\arccos(\pm\gamma\vartheta(r)/r^2)$; and $F_+(0)=\gamma>0>F_-(0)$. Note $\phi_+(\sqrt\gamma)=0$,
$\phi_-(\sqrt\gamma)=\frac\pi2$, $\phi_\pm(2)=\frac\pi4$.
- $p=d$ ($Q_0=-|z|^2$): $\Sigma=\emptyset$, $A^-=\emptyset$, and $A^+=\{|z|\le\sqrt\gamma\}$ (ES) or $\{|z|=\sqrt\gamma\}$ (LS), connected as $d\ge2$.
- $p=0$ ($Q_0=|z|^2$): ES: $A^+=\Omega$ and $A^-=\{\sqrt\gamma\le|z|\le2\}$ are connected and contain $\Sigma=\partial\Omega$. LS: $\Sigma=\emptyset$, $A^+=\emptyset$, $A^-=\{|z|=\sqrt\gamma\}$.
- $1\le p\le d-1$, ES. Write $z=(a\theta',b\theta'')$ with unit $\theta',\theta''$ (arbitrary if $a=0$, resp. $b=0$). The conditions are monotone in $\phi$, so the arc
  $\phi\mapsto(r\cos\phi\,\theta',r\sin\phi\,\theta'')$, $\phi$ increasing to $\frac\pi2$, joins $z$ inside $A^\pm$ to $(0,r\theta'')$. $\{z'=0,|z''|\le2\}\subset A^+$ is convex, so $A^+$ is
  connected and contains $(0,2\theta'')\in\Sigma$. On $A^-$, $\phi\ge\frac\pi4$, so $b>0$, $\theta''$ is determined, and the arcs end in the shell $\{z'=0,\ \sqrt\gamma\le|z''|\le2\}\subset A^-$, which
  is connected if $d-p\ge2$ and has the two pieces $\pm z''>0$ if $d-p=1$ (the arcs keep $\theta''$). So $A^-$ has one or two components, each containing a point
  with $|z''|=2$, which lies in $\Sigma$.
- $1\le p\le d-1$, LS. $A^\pm$ is the image of $(r,\theta',\theta'')\mapsto(r\cos\phi_\pm(r)\,\theta',r\sin\phi_\pm(r)\,\theta'')$ on $[\sqrt\gamma,2]\times S^{p-1}\times S^{d-p-1}$. For $A^+$, all
  arcs with a given $\theta'$ start at $(\sqrt\gamma\theta',0)$, and for $\theta'$ in one component of $S^{p-1}$ these starting points form a connected set; so $A^+$ has at
  most as many components as $S^{p-1}$, i.e. at most two. For $A^-$, all arcs with a given $\theta''$ start at $(0,\sqrt\gamma\theta'')$, so likewise $A^-$ has at most two
  components. Every arc ends at $r=2$, on $\partial\Omega$, so every component meets $\Sigma$.

*Step 5 (finiteness outside $\Omega$).* $E:=X(g_1)\cap D_R\setminus\Omega^\circ=X(u_\pm)\cap D_R\setminus\Omega^\circ$ is compact and locally connected: at points of $D_R^\circ\setminus\Omega$, $g_1$
has no critical point at level $\ell$, so $X(g_1)$ is locally a $C^2$ hypersurface, a $C^2$ domain with boundary, or a full neighbourhood; at $y\in S_R$ with
$g_1(y)=\ell$, $\nabla_Sg_1(y)\ne0$, so $(g_1-\ell,|x|^2-R^2)$ is a submersion and, in a $C^2$ chart $w$ with these as first coordinates, $X(g_1)\cap D_R$ is locally
$\{w_1\ge0,w_2\le0\}$ (ES) or $\{w_1=0,w_2\le0\}$ (LS); at $y\in\partial\Omega$ with $Q_0=0$, $\nabla Q_0=2(-z',z'')$ and $z$ are linearly independent ($|z'|=|z''|=\sqrt2$), so in
a chart with first coordinates $(Q_0,|z|^2-4)$, $E$ is locally $\{w_1\ge0,w_2\ge0\}$ or $\{w_1=0,w_2\ge0\}$; at the remaining points $E$ is locally $D_R$, $\mathbb R^d\setminus\Omega^\circ$ or a full neighbourhood. A compact locally connected space has
finitely many components.

*Step 6 (counting).* $Y^\pm:=X(u_\pm)\cap D_R=A^\pm\cup E$ with $A^\pm\cap E=\Sigma$. By the proof of [WN, Lemma 5.3(b)], $N(u_\pm)$ is the number of components of $Y^\pm$
not meeting $S_R$. Consider the bipartite graph whose vertices are the (finitely many) components of $A^\pm$ and of $E$, a component of $A^\pm$ and one of
$E$ being adjacent if they intersect. Distinct components of $A^\pm$ (resp. $E$) are disjoint, so the unions of the vertices of the connected components of
the graph are pairwise disjoint compact connected sets covering $Y^\pm$; hence they are exactly the components of $Y^\pm$. A graph component without a
vertex from $A^\pm$ is a single component $C$ of $E$ with $C\cap\Sigma=\emptyset$ (as $C\cap A^\pm=C\cap\partial\Omega\cap X=C\cap\Sigma$); these are the same for both signs. So
$N(u_\pm)=N_1+n_\pm$, with $N_1$ independent of the sign and $n_\pm$ the number of graph components containing a vertex from $A^\pm$ whose union does not meet $S_R$;
there are at most two such graph components by (L1). If $\Sigma=\emptyset$, the components of $A^\pm$ are isolated vertices lying in $\Omega\subset D_R^\circ$, so by (L2)
$\{n_+,n_-\}=\{0,1\}$. If $\Sigma\ne\emptyset$, let $\mathcal T$ be the set of components of $E$ meeting $\Sigma$ ($\ne\emptyset$). By (L3) and $\Sigma\subset A^\pm$, the graph components containing
a vertex from $A^\pm$ are exactly those meeting $\mathcal T$, there are one or two of them, and their $E$-vertices lie in $\mathcal T$; components of $A^\pm$ lie in $D_R^\circ$. If some
member of $\mathcal T$ meets $S_R$, then for each sign at least one of these graph components is not counted, so $n_\pm\le1$; otherwise all are counted, so
$n_\pm\in\{1,2\}$. In all cases $|n_+-n_-|\le1$. Combining Steps 1–3: for $h$ as in the statement and small $\delta$,
$N(g\pm\delta h)=N(g\pm\delta h(x_0))=N(g_1\pm\delta h(x_0))=N(g_1\pm\delta h(x_0)h_1)$ for each sign, and by Step 6 (with $c=\delta h(x_0)$) the values for the two signs
differ by at most one. $\square$ [proved]

(The proof of (a) also reproves the form of BMM25 Lemma 2 that [WN] needs at boundary points of boxes, including vertices with $\nabla g\ne0$.)

**Lemma 8.3 (multi-point jump on the ball).** [WN, Lemma 5.4] holds with the box $B$ replaced by $D_R$ (stratified critical points and strong
non-degeneracy as defined above). [proved] *Changes to the proof:* the semicontinuity of $\Theta_u$ is the one above. In Claim 1, at
$x_i\in S_R$: on $D_R^\circ\cap N_i$, $|\nabla g|\ge c>0$ ($\nabla g(x_i)\ne0$); on $S_R\cap N_i$, the implicit function theorem in a chart of $S_R$ gives a unique critical
point $y(a_i)$ of $(g+a_ik)|_{S_R}$ near $x_i$, $C^1$ in $a_i$, and $c'(a_i)=k(y(a_i))+\nabla_S(g+a_ik)(y(a_i))\cdot y'(a_i)=k(y(a_i))$ since $y'(a_i)$ is tangent to $S_R$; so
again $c(a_i)=\ell+a_ik(x_i)+o(a_i)$. Claims 2 and 3 use Lemma 8.1 instead of [BMM25, Lemma 12]. In Claim 3, Lemma 8.2 applied to $(g_a,x_i,h_W)$ with
$W\subset W_0$ gives $|N_\star(D_R;g_a+\kappa'\sigma_ih_W)-N_\star(D_R;g_a-\kappa'\sigma_ih_W)|\le1$ directly (no pair $(k,k')$ is needed).

**Proposition 8.4.** [WN, Proposition 5.5] holds with $\Lambda$ replaced by $D_R$ (and $B\subset D_R^\circ$ a closed box). [proved] *Proof:* step (1)
uses Lemmas 8.1 and 8.3; step (2) is [WN, Lemma 5.3(c)], whose proof only uses that $O:=D_R^\circ\setminus B$ is open with $\bar O=D_R\setminus B^\circ$ (true since $B\subset D_R^\circ$
is a box) and Lemma 5.3(a),(b).

**Lemma 8.5 (genericity on the ball).** [WN, Corollary 6.3] holds with $\Lambda$ replaced by $D_R$, and its part (a) also with $\Lambda$ replaced by $\Lambda_R$.
[proved] *Proof.* The open stratum is treated as in [WN] (Lemma 6.2 for $(s,x)\mapsto(\gamma_s(x)-\ell,\nabla\gamma_s(x))$ on a neighbourhood of $I\times D_R$, whose
non-degenerate zeros are isolated, hence finitely many in $I\times D_R$). For $S_R$ use the $2d$ graph charts of $S^{d-1}$,
$\phi_{i,\pm}(y):=(y_1,\dots,y_{i-1},\pm(1-|y|^2)^{1/2},y_i,\dots,y_{d-1})$ on $\{|y|<r_d\}$, $r_d^2:=1-\frac1{2d}$, whose restrictions to $\{|y|\le(1-\frac1d)^{1/2}\}$
cover $S^{d-1}$, scaled as $\phi(y):=R\phi_{i,\pm}(y/R)$. Then $\sigma_{\min}(D\phi)\ge1$, $|D\phi|\le C_d$, $|D^2\phi|\le C_d/R$. For $u\in C^2$ and $x=\phi(y)$:
$\nabla_y(u\circ\phi)(y)=D\phi(y)^T\nabla u(x)$ vanishes iff $\nabla_Su(x)=0$, and at such $y$, $\nabla_y^2(u\circ\phi)$ is the Hessian of $u|_{S_R}$ in the chart. The Gaussian vector
$(\Phi\circ\phi,\nabla_y(\Phi\circ\phi))(y)=\operatorname{diag}(1,D\phi^T)(\Phi,\nabla\Phi)(x)$ has covariance $\ge\lambda I_d$, so it and its deterministic shifts have densities
$\le(2\pi\lambda)^{-d/2}$; paths are $C^{1,\gamma}$. (a) Lemma 6.1 ($n=d-1<n'=d$) for $y\mapsto((\Phi+\mu)\circ\phi-\ell,\nabla_y((\Phi+\mu)\circ\phi))$. (b) Lemma 6.2
($n=n'=d$) for $Y(s,y):=(\gamma_s\circ\phi(y)-\ell,\nabla_y(\gamma_s\circ\phi)(y))$: zeros are non-degenerate, hence finitely many on $I\times\{|y|\le R(1-\frac1d)^{1/2}\}$, and at a
zero the first row of $DY$ is $(k_*\circ\phi,0)$, so $0\ne\det DY=k_*(x)\det\nabla_y^2(\gamma_s\circ\phi)$: $k_*(x)\ne0$ and $x$ is non-degenerate for $\gamma_s|_{S_R}$. Strong
non-degeneracy ($\nabla\gamma_s(x)\ne0$ at events on $S_R$): Lemma 6.1 ($n=d<n'=d+1$) for $(s,y)\mapsto(\gamma_s\circ\phi-\ell,\nabla\gamma_s\circ\phi)$. Events at $s\in\{s_0,t\}$
are excluded by (a). $\square$

**Lemma 8.6 (Kac–Rice on the sphere).** *Under the hypotheses of [WN, Lemma 7.2], for $R\ge1$:*
$$\mathbb E\#\{(s,x)\in I^\circ\times S_R:\gamma_s(x)=\ell,\ \nabla_S\gamma_s(x)=0\}\le C(d,\lambda,\Lambda)\int_I\int_{S_R}|k_*|\,(1+|\mu_s-\ell|+|\mu_s|_2)^{d-1}\,d\sigma\,ds .$$
[proved] *Proof.* Sum over the $2d$ charts of Lemma 8.5, restricted to $\{|y|\le R(1-\frac1d)^{1/2}\}$. In each, the proof of [WN, Lemma 7.2] (Kac–Rice in $(s,y)$ for
$Y$; at a zero $|\det DY|=|k_*|\,|\det\nabla_y^2(\gamma_s\circ\phi)|$) applies to the Gaussian field $\tilde\Phi:=\Phi\circ\phi$ on an open subset of $\mathbb R^{d-1}$, which
satisfies the hypotheses of [WN, Lemma 7.1] with $\lambda$ and $C_d\Lambda$ (chart bounds, $R\ge1$), with shift $\mu_s\circ\phi$, $|\mu_s\circ\phi|_2\le C_d|\mu_s|_2\circ\phi$. Finally
$dy\le d\sigma$ since $\sigma_{\min}(D\phi)\ge1$. $\square$

*Proof of Theorem Ball.* Repeat §5 (resp. [WN, §9] for Theorem A) with these changes. (1) $J_R:=\{j:Q_j\subset B(0,R/2)\}$, so $\#J_R\ge c_d(R/L)^d$ for
$R\ge C_dL$. (2) Requirements: $R_0\ge C_dL$ and $R_0>2\sqrt d(w'+1)$, so that $B\subset D_R^\circ$ and $\operatorname{dist}(S_R,Q)\ge R/2\ge w'$. (3) A.s. inequality: Lemma 8.5,
Proposition 8.4 and [WN, Lemma 5.2(c)] for the box $B$. (4) Expectations: $N_\star(D_R;h_{s_0})\le\#\mathrm{meet}_\star(h_{s_0};\Lambda_R)$ (a component contained in $D_R^\circ$
meets $\Lambda_R\supset D_R$), which has finite expectation by [WN, Lemmas 5.2(c), 7.1] and Lemma 8.5(a) for $\Lambda_R$; measurability by Lemma 8.1;
$N_\star(B^\circ;\cdot)\le N_\star(D_R;\cdot)$ by Lemma 5.3(a). (5) Terms (I)–(III) and the gain concern only $Q$ and $B$: unchanged. (6) (IV): events in $D_R^\circ$, same bound
([WN, Lemma 7.2] with $m=d$ over $\{x\in D_R^\circ:\operatorname{dist}(x,Q)>w'\}$). (7) (V): events on $S_R$; Lemma 8.6, $|k_*|\le a_L|c_\omega|A'L^d(1+R/2)^{-\beta'}$ on $S_R$
(Lemma 3.1(c)) and $\sigma(S_R)=|S^{d-1}|R^{d-1}$ give $\mathrm{(V)}\le C_\ell\frac{M+1}{|\hat q(\omega)|}|c_\omega|A'L^dR^{d-1-\beta'}\to0$ (for Theorem A: $L^dR^{d-1-\beta}$, $\beta>d$).
(8) Lemmas 4.2′, 4.3, 4.4 are domain-free. Hence $\operatorname{Var}N_\star(D_R;F)\ge\#J_R\,p(t_1)\ge c_d(R/L)^dp(t_1)$ for $R\ge R_0$. $\square$
[proved]

---

## 9. Stretch: general constant-coefficient operators $P(\partial)$

$(\mathrm D_P)$ *There are a non-zero polynomial $P$ with real coefficients and $\omega\in\mathbb R^d$ (possibly $\omega=0$) with $P(i\omega)\ne0$, such that the
distribution $\tilde q:=P(\partial)q$ is a $C^3$ function with $|\partial^\alpha\tilde q(x)|\le A'(1+|x|)^{-\beta'}$ ($|\alpha|\le3$) for some $\beta'>d$, and
$\hat q(\omega):=\widehat{\tilde q}(\omega)/P(i\omega)\ne0$.*

(D) is the case $P(\partial)=(\omega\cdot\nabla)^{2k}$: then $P(i\xi)=(-1)^k(\omega\cdot\xi)^{2k}$ and $1/P(i\omega)=c_\omega$.

**Lemma 9.1 (consistency).** *If $q\in L^2$ is real and $\tilde q:=P(\partial)q\in L^1$, then $\widehat{\tilde q}(\xi)=P(i\xi)\hat q(\xi)$ for a.e. $\xi$; so $\hat q$ has the continuous
representative $\widehat{\tilde q}/P(i\cdot)$ on the open set $\{P(i\xi)\ne0\}$, and $\hat q(\omega)$ in $(\mathrm D_P)$ is its value at $\omega$.* [proved] *Proof.* As for Lemma 2.1:
$\langle\widehat{\tilde q},\phi\rangle=\langle q,P(-\partial)\hat\phi\rangle$ and $P(-\partial)\hat\phi=\widehat{P(i\cdot)\phi}$ (since $-\partial_j\hat\phi=\widehat{i\xi_j\phi}$), so
$\int\widehat{\tilde q}\phi=\int\hat q\,P(i\cdot)\phi$ for all Schwartz $\phi$. $\square$

**Theorem LR$_P$.** *Assume $d\ge2$, $(\mathrm H')$ and $(\mathrm D_P)$. Then the conclusions of Theorem LR and of Theorem Ball hold.* [proved]

*Proof: the changes.* (1) *Bump.* $h_c(y):=\vartheta_c(y)\operatorname{Re}[e^{i\omega\cdot(y-c)}/P(i\omega)]$, $b_c:=P(\partial)h_c$, $a_L:=\|b_c\|_2^{-1}$, $\varphi:=a_Lb_c$, $\psi:=q*\varphi$. As $P$
has real coefficients, $P(\partial)\operatorname{Re}f=\operatorname{Re}P(\partial)f$, and $P(\partial)e^{i\omega\cdot y}=P(i\omega)e^{i\omega\cdot y}$, so $P(\partial)\operatorname{Re}[e^{i\omega\cdot(y-c)}/P(i\omega)]=\cos(\omega\cdot(y-c))$, which
replaces (3.1). (2) *Lemma 3.1* holds with $c_\omega$ replaced by $1/P(i\omega)$ and with $\psi=a_L\,\tilde q*h_c$: in (c), for fixed $x$ and $\phi_x(z):=h_c(x-z)$,
$(P(\partial)h_c)(x-z)=P(-\partial_z)\phi_x(z)$, so $\int q(x-y)(P(\partial)h_c)(y)dy=\langle q,P(-\partial)\phi_x\rangle=\langle P(\partial)q,\phi_x\rangle=(\tilde q*h_c)(x)$; and $|h_c|\le|P(i\omega)|^{-1}\mathbf 1_Q$. In
(d), $\int\tilde q(x-y)\operatorname{Re}[e^{i\omega\cdot(y-c)}/P(i\omega)]dy=\operatorname{Re}[\widehat{\tilde q}(\omega)e^{i\omega\cdot(x-c)}/P(i\omega)]=|\hat q(\omega)|\cos(\omega\cdot(x-c)+\theta_0)$. In (b), for
$\omega=0$ the cosine is $1$ and the lower bound is immediate. $C_b,L_b$ now depend on $P$ too. (3) *Audit and §5*: every step uses only (a)–(g) of
Lemma 3.1, $q\in L^2$, and the decay of $\tilde q$; replace $|c_\omega|$ by $|P(i\omega)|^{-1}$. (4) *Term (I) when $\omega=0$.* In steps 1, 3, 4 of the parameter
list take any unit $v$, $\varepsilon_0:=\frac18$ and $\kappa_0:=\frac34$ (the formulas there give $0$ at $\omega=0$). $\hat q(0)=\widehat{\tilde q}(0)/P(0)$ is real, so $\theta_0\in\{0,\pi\}$,
and on $Q^-$: $\mu=M_t(\pm1+e_0)$, $\nabla\mu=M_te_1$, $\nabla^2\mu=M_te_2$ with $|e_0|+|e_1|+\|e_2\|\le\frac18$ (step 4). Hence $|\mu-\ell|\ge\frac78M_t-|\ell|\ge\frac34M$ (as
$|\ell|\le M_t/8$) and $|\mu|_2\le\frac98M_t$, so $(\mu-\ell)^2+|P\nabla\mu|^2\ge\kappa_0^2M^2$ and Lemma 7.1 with step 3 gives (I) $\le\frac{c_*}4L^d$. For $\omega\ne0$, (I) is
verbatim. $\square$

**Example 4 (several modulations).** *Let $q(x):=\langle x\rangle^{-\beta}\sum_{m=1}^n\cos(\eta_m\cdot x)$ with $d/2<\beta\le d$ and arbitrary $\eta_1,\dots,\eta_n\in\mathbb R^d$. Then
$(\mathrm H')$ and $(\mathrm D_P)$ hold with $P(\partial):=\prod_{m=1}^n(\Delta+|\eta_m|^2)^N$, any integer $N>d-\beta$, and any $\omega$ with $|\omega|\notin\{|\eta_1|,\dots,|\eta_n|\}$; and
$K\notin L^1$. Hence $\operatorname{Var}N_\star(\Lambda_R;F)\ge cR^d$ at every level, for both counts. If the non-zero $\eta_m$ span $\mathbb R^d$, (D) fails for every
$\omega\ne0$ and $k$, so Theorem LR does not apply.* [proved]

*Proof.* Let $q_0:=\langle x\rangle^{-\beta}$ and $S^{-s}$ the class of $a\in C^\infty$ with $|\partial^\gamma a|\le C_\gamma\langle x\rangle^{-s-|\gamma|}$ for all $\gamma$; $q_0\in S^{-\beta}$ (§6.3).
For $\eta,\eta'\in\mathbb R^d$ and $a\in S^{-s}$: $(\Delta+|\eta'|^2)[e^{i\eta\cdot x}a]=e^{i\eta\cdot x}L_{\eta,\eta'}a$ with $L_{\eta,\eta'}a:=\Delta a+2i\eta\cdot\nabla a+(|\eta'|^2-|\eta|^2)a$, which maps
$S^{-s}$ into $S^{-s}$, and into $S^{-s-1}$ if $|\eta'|=|\eta|$. The $L$'s commute, so $P(\partial)[e^{i\eta_m\cdot x}q_0]=e^{i\eta_m\cdot x}\prod_{m'}L_{\eta_m,\eta_{m'}}^Nq_0\in e^{i\eta_m\cdot x}S^{-\beta-N}$
(the factor $m'=m$ alone gains $N$ orders). Derivatives of $e^{i\eta\cdot x}b$, $b\in S^{-\beta-N}$, are $O((1+|\eta|)^{|\alpha|}\langle x\rangle^{-\beta-N})$. Taking real parts ($P$ is real)
and summing: $|\partial^\alpha\tilde q|\le C\langle x\rangle^{-\beta-N}$ for all $\alpha$, with $\beta':=\beta+N>d$. $(\mathrm H')$ is clear and $q(0)=n\ne0$. As tempered distributions
$\hat q=\frac12\sum_m[G(\cdot-\eta_m)+G(\cdot+\eta_m)]$ with $G=\widehat{q_0}$ from §6.3, continuous and positive off $\{\pm\eta_m\}$. Since $P(i\xi)=\prod_m(|\eta_m|^2-|\xi|^2)^N$, the set
$\{P(i\cdot)\ne0\}$ avoids $\{\pm\eta_m\}$, and Lemma 9.1 gives $\hat q(\omega)=\frac12\sum_m[G(\omega-\eta_m)+G(\omega+\eta_m)]>0$. $\hat K=|\hat q|^2\ge\frac14G(\cdot-\eta_1)^2$ is
essentially unbounded near $\eta_1$, so $K\notin L^1$. *Failure of (D):* $(\omega\cdot\nabla)^{2k}[e^{i\eta\cdot x}q_0]=e^{i\eta\cdot x}(i\omega\cdot\eta+\omega\cdot\nabla)^{2k}q_0$, so
$(\omega\cdot\nabla)^{2k}q=(-1)^kq_0\,T+O(\langle x\rangle^{-\beta-1})$ with $T(x):=\sum_m(\omega\cdot\eta_m)^{2k}\cos(\eta_m\cdot x)$. If this were $O(\langle x\rangle^{-\beta'})$ with $\beta'>d\ge\beta$, the
trigonometric polynomial $T$ would tend to $0$ at infinity, hence vanish identically (its mean square is the sum of the squared moduli of its
coefficients). Grouping equal frequencies $\pm\eta$, each coefficient is a sum of non-negative terms $(\omega\cdot\eta_m)^{2k}$, so $\omega\perp\eta_m$ for every $\eta_m\ne0$,
i.e. $\omega=0$. $\square$

**Example 5 (singularity on a whole sphere; remark).** $\hat q(\xi):=\big||\xi|^2-1\big|^{-\gamma}e^{-|\xi|^2}$, $0<\gamma<\frac12$: $q$ is real, radial, in $L^2$, and $\hat q$ is
singular on the unit sphere, so no directional operator $(\omega\cdot\nabla)^{2k}$ helps. With $P(\partial)=(\Delta+1)^N$, $N$ even, $\widehat{\tilde q}=\big||\xi|^2-1\big|^{N-\gamma}e^{-|\xi|^2}$, and the
standard stationary-phase bounds for radial Fourier transforms with a power singularity on $|\xi|=1$ would give $|\partial^\alpha q|\lesssim\langle x\rangle^{-(d+1)/2+\gamma}$ and
$|\partial^\alpha\tilde q|\lesssim\langle x\rangle^{-(d+1)/2-N+\gamma}$, i.e. $(\mathrm H')$ with $\beta=\frac{d+1}2-\gamma>\frac d2$ and $(\mathrm D_P)$ for $N>\frac{d-1}2+\gamma$ and any $|\omega|\ne1$.
[conditional on these stationary-phase bounds, which we did not write out]

---

## 10. Steps an auditor should attack hardest

1. **Completeness of the audit (§4).** The proof is "[WN] verbatim, except at items A1–A22". If [WN] uses $q\in L^1$, $\beta>d$, continuity of $\hat q$ or
   a decay bound for $q$ anywhere else, the proof has a gap there. Item A14 (term (V)) was found only by a line-by-line reading, not by searching for
   $\|\cdot\|_1$. Recheck every integral against $q$, every use of $\tau$, $\mathcal J$, $A$, and every "choose $R_0$ large" in [WN, §§4–10], independently.
2. **Lemma 3.1(c), the identity $\psi=a_Lc_\omega\,\tilde q*h_c$ at every point.** Everything downstream (A5, A6, A10, A11, A14, A16, A18) rests on it. Check
   that (D) is used only as an identity of distributions tested against the compactly supported $C^\infty$ function $z\mapsto h_c(x-z)$; that both sign
   changes are $(-1)^{2k}=1$; and that no integrability of $q$ beyond $L^2_{\rm loc}$ enters.
3. **The amplitude $\hat q(\omega)$ and its sign constant.** $q\notin L^1$, so $\hat q(\omega)$ is a definition: $c_\omega\widehat{\tilde q}(\omega)$, $c_\omega=(-1)^k|\omega|^{-4k}$ (Lemma 2.1
   identifies it with the continuous representative of $\hat q$ off $\{\omega\cdot\xi=0\}$). Check (3.1) and Lemma 3.1(d): the core profile must come out as
   $a_L|\hat q(\omega)|\cos(\omega\cdot(x-c)+\theta_0)$, with the error controlled by $\tau'(r(x))$ alone.
4. **Term (V) on $\partial\Lambda_R$ (A14).** With $q$ itself this term needs $\beta>d-1$, which fails for $d\ge3$, $\beta\in(d/2,d-1]$. Check that the replacement
   bound $|\psi(x)|\le a_L|c_\omega|A'L^d(1+R/2)^{-\beta'}$ on $\partial\Lambda_R$, together with the bound on $|\mu_s|_2$ from (IV), is all that [WN, Lemma 7.2] needs there.
5. **The gain lemma with $q\in L^2$ only (Lemma 8.1′).** The density of the Cameron–Martin space in $C(D)$ now rests on: $\hat q\ne0$ on a set of positive
   measure, $\widehat{\check q*\nu}=\hat{\check q}\,\hat\nu$ for $q\in L^2$ (approximation), and the vanishing of a real-analytic function on a set of positive
   measure. Check the induction on $d$.
6. **Non-degeneracy with $q\in L^2$ only (Lemma 4.1′(c), Lemma 4.2′(d)).** Check that $\langle q,\partial_aq\rangle=0$ via Plancherel needs only $q\in H^1$, and
   that the bound $|V|\le a_L|c_\omega|(\|\tilde q\|_1+\|\nabla\tilde q\|_1)$ uses $\nabla\psi_j=a_Lc_\omega(\nabla\tilde q)*h_j$, not $q\in L^1$.
7. **Example 2 (Cauchy).** Step 3 (Faà di Bruno for $m^{1/2}$, with $m\asymp s^{-\nu}$ near $0$ and $m\gtrsim s^{-\nu/2-1/4}e^{-\sqrt s}$ at infinity) and Step 4 (the
   chain rule for $G(|\xi|^2)$) produce the symbol bounds behind $\beta=(d+a)/2$. Check also that BMM25 count components *contained in* the domain, as we do
   (their §1: "which intersect $D$ but not its boundary"), so their Corollary 2(1) applies to our $N_\star$, and that Assumption 1(3) holds (spectral density
   positive everywhere).
8. **Literature (§7).** The arXiv API queries all failed; the verdict rests on web searches, the surveys, and the papers read. The claim most worth
   re-searching is "no polynomial lower bound for $\operatorname{Var}N_\star$ of a continuous long-range field in $d\ge3$".
9. **Ball version (§8).** Lemmas 8.1 (flow tangent to the spheres near $S_R$), 8.2(a) (cylinder bookkeeping at sphere points) and 8.2(b) (interior
   points) are new arguments, not citations. In 8.2(b) check: the reduction to an exactly quadratic $g_1$ (Step 2: no new critical point appears in
   $B(x_0,2r_0)$); the case analysis (L1)–(L3) of the local pieces, especially $d-p=1$ for ES and $p=1$ or $d-p=1$ for LS; the local connectedness of
   $E$ (Step 5), on which the finiteness of the gluing graph rests; and the final count (Step 6). Also check the chart bounds in Lemmas 8.5–8.6.
10. **Stretch (§9).** Check the case $\omega=0$ in term (I) (new parameters $\varepsilon_0,\kappa_0$), and in Example 4 the gain of $N$ orders from the factor
    $(\Delta+|\eta_m|^2)^N$ acting on $e^{i\eta_m\cdot x}\langle x\rangle^{-\beta}$.

---

## 11. Proposed text for the N225 sheet

To be inserted in "Our progress" after items (3)–(4) (same macros as the sheet; item number left as (N)). Example 5 is conditional and omitted.
The sentence on the ball $B(R)$ (Theorem Ball, §8) can be dropped if the audit does not cover §8.

```latex
\begin{quote}
\textbf{Partial result (Q2, long-range white-noise fields in every dimension): volume-order lower bound without an integrable covariance.}

Let $d\ge2$, let $W$ be white noise on $\R^d$, and let $F=q*W$, where $q\in C^3$ is real, $q\not\equiv0$, and
$|\partial^\alpha q(x)|\le A(1+|x|)^{-\beta}$ for all $x$ and all $|\alpha|\le3$, for some $A<\infty$ and $\beta>d/2$. Assume that for some
$\omega\in\R^d\setminus\{0\}$ and some integer $k\ge1$ the distributional derivative $\tilde q:=(\omega\cdot\nabla)^{2k}q$ is a $C^3$ function with
$|\partial^\alpha\tilde q(x)|\le A'(1+|x|)^{-\beta'}$ for all $|\alpha|\le3$, for some $A'<\infty$ and $\beta'>d$, and that
$\hat q(\omega):=(-1)^k|\omega|^{-4k}\,\widehat{\tilde q}(\omega)\ne0$ (this is the value at $\omega$ of the continuous representative of $\hat q$ off the
hyperplane $\omega^\perp$). For $\beta\le d$ the covariance need not be integrable. Let $N_{\mathrm{LS}}(R)$ and $N_{\mathrm{ES}}(R)$ be as in (3).
\begin{itemize}
\item[(N)] \emph{Volume-order lower bound for long-range fields.} For every $\ell\in\R$ and $\star\in\{\mathrm{LS},\mathrm{ES}\}$ there are $c>0$
and $R_0<\infty$ such that $\operatorname{Var}N_\star(R)\ge cR^d$ for all $R\ge R_0$.
\end{itemize}
The same bound holds for the numbers of components contained in the open ball $B(R)$, as in Q2, both under these hypotheses and under those of (3).
The hypothesis on $\tilde q$ holds, with $\beta'=\beta+2k$, at every $\omega\ne0$ where the continuous representative of $\hat q$ off the origin does
not vanish, if $q\in C^{2k+3}$, $|\partial^\alpha q(x)|\le A(1+|x|)^{-\beta-|\alpha|}$ for $|\alpha|\le2k+3$, and $2k>d-\beta$. Examples:
$q=(1+|x|^2)^{-\beta/2}$ with $d/2<\beta\le d$, whose covariance decays like $|x|^{d-2\beta}$ (like $|x|^{-d}\log|x|$ if $\beta=d$); and the Cauchy
covariances $K(x)=(1+|x|^2)^{-a/2}$, $0<a<d$, realized by $\hat q=\hat K^{1/2}$, for which, together with \cite[Corollary~2]{BMM25},
\[
cR^d\le\operatorname{Var}N_\star(R)\le CR^{2d-a}\qquad(R\ge R_0)
\]
at every level and for both counts. More generally, $(\omega\cdot\nabla)^{2k}$ may be replaced by any operator $P(\partial)$ with $P$ a real polynomial
and $P(i\omega)\ne0$, with $\hat q(\omega):=\widehat{\tilde q}(\omega)/P(i\omega)$ and $\omega=0$ allowed. This covers, for instance,
$q=(1+|x|^2)^{-\beta/2}\sum_{m=1}^n\cos(\eta_m\cdot x)$ with $d/2<\beta\le d$ and frequencies $\eta_m$ spanning $\R^d$, for which no directional
derivative works.
\end{quote}

\noindent\emph{Proof in brief of (N).} The scheme of (3) is kept. Two of its steps use $q\in L^1$ or $\beta>d$, and both are repaired by moving
derivatives from the bump onto $q$.
\begin{itemize}
\item \emph{Derivative bump.} The piece attached to a box $Q$ is the coefficient of the normalized function
$(\omega\cdot\nabla)^{2k}\bigl[\vartheta_Q(y)\cos(\omega\cdot y)\bigr]$, where $\vartheta_Q$ is a smooth window equal to $1$ on $Q$ minus a layer of width $1$.
The response of the field to this coefficient is a multiple of $\tilde q*(\vartheta_Q\cos(\omega\cdot\,))$. So it decays like $\tilde q$, which is
integrable, although $q$ is not. Where the window equals $1$, away from a boundary layer of fixed width, it is a multiple of the plane wave
$\cos(\omega\cdot x+\theta)$ with amplitude proportional to $|\hat q(\omega)|$, up to a small relative error.
\item \emph{Far field.} In (3) the influence of the boundary of the cube was bounded using the decay of $q$, which needs $\beta>d-1$; this fails for
$d\ge3$ and $\beta\le d-1$. With the derivative bump it is bounded by the decay of $\tilde q$.
\item \emph{Everything else needs only $\partial^\alpha q\in L^2$.} The regularity and non-degeneracy of the field, the stratified Morse lemmas, the
tangency count, the Kac--Rice bounds and the accounting are unchanged. The Gaussian support theorem still yields, on average, at least $cL^d$
components inside $Q$: the Cameron--Martin space is dense because the Fourier transform of a compactly supported measure is real-analytic, and
$\hat q\ne0$ on a set of positive measure.
\item \emph{Ball.} For $B(R)$ the two stratified Morse lemmas of \cite{BMM25} used for boxes are replaced by versions for the ball: Morse continuity
via a flow tangent to the spheres near $\partial B(R)$, and a direct count of the components near a single critical point (after making the
function exactly quadratic there).
\end{itemize}

\noindent\emph{Novelty and credit for (N).}
\begin{itemize}
\item For $d\ge3$, (N) is new as far as we can tell. We found no lower bound of any polynomial order for the variance of these counts for a
continuous field with non-integrable covariance in $d\ge3$. The only long-range result we found in $d\ge3$ is for the lattice Gaussian free field
\cite{MM25}, through an independent i.i.d.\ component of the lattice field.
\item In the plane, \cite[Theorem~2.7]{BMM22} gives the stronger bound $\operatorname{Var}\ge cR^2g(1/R)$, about $R^{4-\alpha}$ when the
covariance decays like $|x|^{-\alpha}$, under four-arm decay or a spectral singularity at the origin, at levels where a one-sided Dini derivative
of the mean-count constant is non-zero. Such levels are verified in print only through \cite{BMM20}: for the Bargmann--Fock field and for
isotropic fields satisfying a condition on the second and fourth derivatives of the covariance at the origin, a decay condition and one-arm
decay. We found no long-range field of our class for which all of these are verified. New as far as we can tell: the nodal level for the
level-set count, the Cauchy fields (they fail the condition at the origin), and non-isotropic kernels such as $q=\cos(\eta\cdot x)(1+|x|^2)^{-\beta/2}$.
\item The scheme is that of (3) and \cite{BMM24}. New as far as we can tell: the derivative bump, and the observation that every other step needs
only $q\in L^2$.
\end{itemize}
```

Replacement for the third bullet of the sheet's "What remains":

```latex
\item For long-range white-noise fields, the order of the variance: (N) gives $R^d$, while $R^{2d-\alpha}$ is expected when the covariance
decays like $|x|^{-\alpha}$ (the upper bound of \cite[Corollary~2]{BMM25}; in the plane, the lower bound of \cite{BMM22} at the levels where its
conditions are verified).
```

Audit-record line (if the item is accepted): "item (N): \texttt{targets/whitenoise-longrange/AUDIT.md}". No new bibliography entries are needed
(BMM20, BMM22, BMM24, BMM25 and MM25 are already in the sheet's list).

---

## 12. References

- **[WN]** `targets/whitenoise-variance-lower/constructor_A.md`, version 2 (N225 items (3)–(4); audit record
  `targets/whitenoise-variance-lower/AUDIT.md`).
- **[BMM20]** D. Beliaev, M. McAuley, S. Muirhead, *Smoothness and monotonicity of the excursion set density of planar Gaussian fields*,
  Electron. J. Probab. 25 (2020); arXiv:1905.09759.
- **[BMM22]** D. Beliaev, M. McAuley, S. Muirhead, *Fluctuations of the number of excursion sets of planar Gaussian fields*, Probab. Math. Phys.
  3 (2022), no. 1, 105–144; arXiv:1908.10708.
- **[BMM24]** D. Beliaev, M. McAuley, S. Muirhead, *A central limit theorem for the number of excursion set components of Gaussian fields*,
  Ann. Probab. 52 (2024), no. 3, 882–922; arXiv:2205.09085.
- **[BMM25]** D. Beliaev, M. McAuley, S. Muirhead, *A covariance formula for the number of excursion set components of Gaussian fields and
  applications*, Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025), no. 1, 713–745; arXiv:2303.07823.
- **[MM25]** M. McAuley, S. Muirhead, *Limit theorems for the number of sign and level-set clusters of the Gaussian free field*, arXiv:2501.14707.
- **[McA26]** M. McAuley, *Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association*, arXiv:2601.04002.
- **[NS20]** F. Nazarov, M. Sodin, *Fluctuations in the number of nodal domains*, J. Math. Phys. 61 (2020), no. 12, 123302.
- **[Bog98]** V. I. Bogachev, *Gaussian Measures*, Mathematical Surveys and Monographs 62, 1998.
- **[Gra14]** L. Grafakos, *Classical Fourier Analysis*, 3rd ed., Graduate Texts in Mathematics 249, 2014.
