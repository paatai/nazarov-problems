Curated by Paata Ivanisvili

# N095, long-range white-noise fields: the speed of the lower tail (constructor A)

STATUS (08:52 PT, Mon Dec 21 2026): PROVED. Theorem LT of the brief is Theorem 1 ($m\ge1$, every level); the converse without a
logarithm (Theorem 3), the excursion sets (Theorem 2) and spectral densities (Theorem 5) are proved as well. Unaudited.

Conventions. Every claim carries one tag: [proved] (complete proof here; standard facts cited with their hypotheses),
[conditional on X], [numerical] (evidence only), [failed]. "Item (k)" is item (k) of the N095 sheet
`problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex`. "rm-A" is
`targets/rm-lower-tail/constructor_A.md` (verified; sheet item (11)); "rm-A Lemma 3.3" etc. refer to its numbering.
"ns09-A" is `targets/ns09-lower-tail/constructor_A.md` (not yet audited): its ideas are used, but every step used here is
re-proved below. Third-party sources were read from `/tmp` only. No constant is chased.

---

## 0. Claim ledger

| id | claim (short) | tag | where |
|---|---|---|---|
| T1 | **Theorem 1 (upper bound).** $m\ge1$, $F=q*W$, $q\in C^3$, $q\not\equiv0$, $\lvert\partial^\alpha q\rvert\le A(1+\lvert x\rvert)^{-\beta}$ ($\lvert\alpha\rvert\le3$), $\frac m2<\beta\le m$. For every level $\ell$, $\kappa<\nu(\ell)$ and bounded open convex $S\ni0$: $\P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\le\frac12e^{-c\Psi_\beta(R)}$ for $R\ge R_0$, with $\Psi_\beta(R)=R^{2\beta-m}$ ($\beta<m$), $R^m/\log^2R$ ($\beta=m$) | [proved] | §6 |
| T1a | $0<\nu(\ell)<\infty$, $\nu(\ell)=\lim_t=\sup_t t^{-m}\E N(F-\ell;\Lambda_t)$, for every $q$ as in T1 (not only the examples) | [proved] ($m\ge2$: cites rm-A Theorem C(a), whose proof uses only (W1$_m$), (W3); $m=1$: §2.3) | §2 |
| L-W | witness count: persistence under perturbations small on one tile, finiteness, lower semicontinuity, recovery | [proved] | §3 |
| L-A | finite-dimensional white-noise approximation: $\sup_K\lvert F-F_n\rvert\to0$ in probability | [proved] | §4 |
| L-I | isoperimetric step in $\R^n$, $n\to\infty$ (no Cameron–Martin space of a restriction is needed) | [proved] | §4 |
| L-B | **tile-sum bound**: $\sup\lvert q_{\rm far}*\Phi\rvert\le C_1L^{m/2-\beta}\|\Phi\|_2$ and $\sum_j\sup_{\bar Q_j}\lvert q_{\rm near}*\Phi\rvert^2\le C_2\Psi^\sharp_\beta(L)^2\|\Phi\|_2^2$, $\Psi^\sharp_\beta(L)=(1+L)^{m-\beta}$ or $\log(2+L)$ | [proved] | §5 |
| T2 | **Theorem 2 (excursion sets).** The bound of T1 for the number of components of $\{F\ge\ell\}$ (and of $\{F\le\ell\}$) contained in $RS$, with its own constant $0<\nu^+(\ell)<\infty$ | [proved] | §7 |
| T3 | **Theorem 3 (converse at every level).** If moreover $q\ge a(1+\lvert x\rvert)^{-\beta}$ (e.g. $q=(1+\lvert x\rvert^2)^{-\beta/2}$): for every $\ell$ and every $\kappa>0$, $\P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\ge\frac14e^{-C\Psi_\beta(R)}$ | [proved] | §8 |
| L-KR | Kac–Rice *inequality* for non-degenerate zeros of a $C^1$ Gaussian map $\R^m\to\R^m$ (area formula + Fatou) | [proved] | §8 |
| L-S | a.e. direction $v$: the $v$-highest point of each component of a regular level set is a non-degenerate zero of $(G,\partial_{w_2}G,\dots,\partial_{w_m}G)$ (Sard for the Gauss map) | [proved] | §8 |
| C4 | **Corollary 4 (the speed).** For $q$ as in T3, every $\ell$ and $0<\kappa<\nu(\ell)$: $-\log\P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\asymp\Psi_\beta(R)$, i.e. $\asymp R^{2\beta-m}$ for $\frac m2<\beta<m$ and $\asymp R^m/\log^2R$ for $\beta=m$. No logarithmic gap remains. (The persistence event $\{F>\ell\text{ on }R\bar S\}\subset\{N=0\}$ costs one more factor $\log R$ for $\beta<m$, by Feldheim–Feldheim–Muirhead; the exact cost of $\{N=0\}$ stays open between $\Psi_\beta(R)$ and $\Psi_\beta(R)\log R$) | [proved] | §10 |
| T5 | **Theorem 5 (spectral densities).** Stationary $F$ with spectral density $p\le A\lvert\lambda\rvert^{2\beta-2m}$ on $0<\lvert\lambda\rvert\le1$ ($\frac m2<\beta<m$) and $p\le A\lvert\lambda\rvert^{-2m-7}$ on $\lvert\lambda\rvert\ge1$: the bound of T1 with speed $R^{2\beta-m}$; if also $p\ge a\lvert\lambda\rvert^{2\beta-2m}$ near $0$, the converse of T3 | [proved] | §9 |
| P10.2 | persistence at every level: for $q$ as in T3, $\P\{F>\ell\text{ on }R\bar S\}\ge\frac14e^{-C\Psi_\beta(R)\log R}$; hence $\Psi_\beta(R)\lesssim-\log\P\{N_S(R;F-\ell)=0\}\lesssim\Psi_\beta(R)\log R$ (which side is the truth for $\{N=0\}$: open) | [proved] | §10 |
| R10.1 | side remark: the "nodal lower concentration" property of Beliaev–Muirhead–Wigman (Definition 1.4 of arXiv:1901.09000, an $o(R^{-d})$ bound), with $c_{NS}$ replaced by $\nu(0)$, holds for every $q$ with (H$_\beta$), $m\ge2$, with bound $\frac12e^{-c\Psi_\beta(R)}$ | [conditional on rm-A Remark 8.5(a): a.s. nodal domains in $B(R)$ correspond bijectively to nodal components in $B(R)$; its argument uses no decay; it passed rm-A's hostile audit but was not recorded on the sheet, and it is not re-proved here] | §10 |
| LIT | no lower-tail bound at any speed for component counts of fields with non-integrable covariance was found in print | NEW AS FAR AS WE CAN TELL | §11 |

Only the side remark R10.1 is tagged [conditional]; nothing is tagged [failed]. Numerics (§14) are sanity checks only.

**Answer to the question of the brief.** Yes. For $\frac m2<\beta<m$ the lower-tail speed is $R^{2\beta-m}$: the upper bound
(Theorem 1) holds for every kernel of the class, and the matching lower bound (Theorem 3), *without* a logarithmic factor and at every
level, holds for every kernel of the class with $q\ge a(1+\lvert x\rvert)^{-\beta}$, in particular for $(1+\lvert x\rvert^2)^{-\beta/2}$. For
$\beta=m$ the speed is $R^m/\log^2R$, again in both directions. Theorem 1 with Proposition D of rm-A alone leaves a gap of exactly one
factor $\log R$ in the exponent (§10); Theorem 3 closes it. Proposition D bounds $\P\{N=0\}$ from below by the persistence probability
$\P\{F>0\text{ on }R\bar S\}$, whose cost $R^{2\beta-m}\log R$ ($\beta<m$) has the extra logarithm genuinely (Feldheim–Feldheim–Muirhead);
the lower tail at a fixed density $\kappa>0$ does not. For the event $\{N=0\}$ itself only $\Psi_\beta(R)\lesssim-\log\P\{N=0\}\lesssim\Psi_\beta(R)\log R$
is known (§10, Proposition 10.2), at every level.

---

## 1. Setting and statements

$m\ge1$. $W$ is white noise on $\R^m$, i.e. an isonormal Gaussian process $(W(\varphi))_{\varphi\in L^2(\R^m)}$ (real $L^2$, linear in
$\varphi$, $\E W(\varphi)W(\psi)=\langle\varphi,\psi\rangle$). For $q\in L^2(\R^m)$, $F=q*W$ means $F(x)=W(q(x-\cdot))$. $\|\cdot\|$ is the norm
of $L^2(\R^m)$.

**Hypothesis (H$_\beta$).** $q\in C^3(\R^m)$ is real, $q\not\equiv0$, and for some $A<\infty$ and $\beta\in(\frac m2,m]$
$$\lvert\partial^\alpha q(x)\rvert\le A(1+\lvert x\rvert)^{-\beta}\qquad(x\in\R^m,\ \lvert\alpha\rvert\le3).$$

(H$_\beta$) implies (W1$_m$) of item (11) ($q\in C^3$ and $\partial^\alpha q\in L^2$ for $\lvert\alpha\rvert\le3$, because $2\beta>m$) and (W3)
($q\not\equiv0$), but **not** (W2$_m$): $q$ need not be integrable, and the covariance $k=q*\tilde q$ ($\tilde q(x)=q(-x)$) need not be
integrable. For $q_\beta(x)=(1+\lvert x\rvert^2)^{-\beta/2}$ (which satisfies (H$_\beta$), with all derivatives decaying even faster) one has
$k(y)\asymp\lvert y\rvert^{m-2\beta}$ ($\beta<m$) and $k(y)\asymp\lvert y\rvert^{-m}\log\lvert y\rvert$ ($\beta=m$) for large $\lvert y\rvert$
(rm-A §10, Remark (i)).

**Notation.** $\Lambda_t=(-\frac t2,\frac t2)^m$ (open cube). For a continuous $g$ on $\R^m$ and a bounded open $U$, $Z(g)=g^{-1}(0)$ and
$N(g;U)$ is the number of connected components of $Z(g)$ that are contained in $U$. $S$ is a bounded open convex set containing $0$;
$r_S>0$ is such that $B(0,r_S)\subset S$, and $\rho_S=\sup_{x\in S}\lvert x\rvert$. $N_S(R;g)=N(g;RS)$. For $\ell\in\R$,
$$a_\ell(t)=\E N(F-\ell;\Lambda_t),\qquad \nu(\ell)=\sup_{t>0}t^{-m}a_\ell(t)\in[0,\infty].$$
The speed function is
$$\Psi_\beta(R)=R^{2\beta-m}\quad(\tfrac m2<\beta<m),\qquad \Psi_m(R)=\frac{R^m}{\log^2R}\quad(\beta=m).$$

**Theorem 1 (the lower tail at speed $\Psi_\beta$).** Let $m\ge1$ and assume (H$_\beta$).
- (a) For every $\ell\in\R$ and bounded open $U$, $N(F-\ell;U)$ is a random variable; $\nu(\ell)=\lim_{t\to\infty}t^{-m}a_\ell(t)$, and
  $0<\nu(\ell)<\infty$.
- (b) For every $\ell\in\R$, every real $\kappa<\nu(\ell)$ and every bounded open convex $S\ni0$ there are $c=c(\kappa,\ell,q,S)>0$ and
  $R_0=R_0(\kappa,\ell,q,S)<\infty$ such that
  $$\P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\ \le\ \tfrac12\exp\bigl(-c\,\Psi_\beta(R)\bigr)\qquad(R\ge R_0).$$
  In particular, for every $\varepsilon>0$, $\P\{N_S(R;F-\ell)<(\nu(\ell)-\varepsilon)\operatorname{vol}(RS)\}\le e^{-cR^{2\beta-m}}$ ($\beta<m$)
  and $\le e^{-cR^m/\log^2R}$ ($\beta=m$) for $R\ge R_0$.

The proof uses the decay of $q$ in exactly one place, Lemma 5.2 (and only $\lvert q\rvert\le A(1+\lvert x\rvert)^{-\beta}$ there); the
derivative bounds of (H$_\beta$) enter only through (W1$_m$). No decay of correlations, no mixing and no law of large numbers is used:
the mean per tile comes from stationarity alone. (For $\beta>m$ the same proof gives the speed $R^m$ of item (11), Remark 6.2.)

**Theorem 2 (excursion sets).** Let $m\ge1$, assume (H$_\beta$), and let $N^+(g;U)$ be the number of components of $\{g\ge0\}$ contained
in $U$, $\nu^+(\ell)=\sup_{t>0}t^{-m}\E N^+(F-\ell;\Lambda_t)$. Then $N^+(F-\ell;U)$ is a random variable,
$\nu^+(\ell)=\lim_tt^{-m}\E N^+(F-\ell;\Lambda_t)$, $0<\nu^+(\ell)\le\nu(\ell)<\infty$, and for every $\kappa<\nu^+(\ell)$ and $S$ there are
$c>0$, $R_0$ with $\P\{N^+(F-\ell;RS)<\kappa\operatorname{vol}(RS)\}\le\frac12e^{-c\Psi_\beta(R)}$ for $R\ge R_0$. The same holds for the
components of $\{F\le\ell\}$ (apply this to $-F$, which has the law of $F$, at level $-\ell$).

**Theorem 3 (the converse, at every level).** Let $m\ge1$, assume (H$_\beta$), and assume moreover that
$q(x)\ge a(1+\lvert x\rvert)^{-\beta}$ for all $x$, for some $a>0$ (for example $q=q_\beta$). Then for every $\ell\in\R$, every $\kappa>0$ and
every $S$ there are $C<\infty$ and $R_0$ with
$$\P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\ \ge\ \tfrac14\exp\bigl(-C\,\Psi_\beta(R)\bigr)\qquad(R\ge R_0).$$
The same holds for $N^+$ (Remark 8.6).

**Corollary 4 (the speed).** For $q$ as in Theorem 3, every $\ell$ and every $0<\kappa<\nu(\ell)$,
$\pi_R=\P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}$ satisfies, for $R\ge R_0$,
$$\tfrac14e^{-C\Psi_\beta(R)}\le\pi_R\le\tfrac12e^{-c\Psi_\beta(R)},\qquad\text{i.e.}\qquad -\log\pi_R\asymp\begin{cases}R^{2\beta-m},&\frac m2<\beta<m,\\ R^m/\log^2R,&\beta=m.\end{cases}$$
In particular $-\infty<\liminf\Psi_\beta(R)^{-1}\log\pi_R\le\limsup\Psi_\beta(R)^{-1}\log\pi_R<0$.

**Theorem 5 (spectral densities).** Let $m\ge1$, $\frac m2<\beta<m$, and let $F$ be a centred stationary Gaussian field on $\R^m$ whose
covariance is $\E F(x)F(0)=\int e^{i\lambda\cdot x}p(\lambda)\,d\lambda$, with $p\ge0$ even, $p\not\equiv0$ and, for some $A<\infty$,
$$p(\lambda)\le A\lvert\lambda\rvert^{2\beta-2m}\ (0<\lvert\lambda\rvert\le1),\qquad p(\lambda)\le A\lvert\lambda\rvert^{-2m-7}\ (\lvert\lambda\rvert\ge1).$$
Then the conclusions of Theorems 1 and 2 hold with speed $R^{2\beta-m}$. If moreover $p(\lambda)\ge a\lvert\lambda\rvert^{2\beta-2m}$ for
$0<\lvert\lambda\rvert\le\lambda_0$ (some $a,\lambda_0>0$), the conclusion of Theorem 3 holds with speed $R^{2\beta-m}$, so the speed is
exactly $R^{2\beta-m}$. (The decay at infinity makes $F$ a $C^2$ field of the form $q*W$ with (W1$_m$), and controls the high
frequencies in Lemma 9.1; it is not optimized.)

**What the statements add to the sheet.** Item (11) proves the volume speed $R^m$ for $\beta>m$ and shows (Proposition D of rm-A) that
for $q_\beta$, $\frac m2<\beta\le m$, $\P\{N_S(R;F)=0\}\ge\frac14e^{-CR^{2\beta-m}\log R}$ ($\beta<m$) and $\ge\frac14e^{-CR^m/\log R}$
($\beta=m$). Theorem 1 is the matching upper bound up to one factor $\log R$; Theorem 3 removes that factor for the lower tail at a fixed
density $\kappa$; Corollary 4 is the resulting exact speed.

---

## 2. Standing facts (white noise, regularity, the constant $\nu(\ell)$)

**2.1 White noise.** [proved in rm-A Lemma 3.1, verified; its proof is dimension-free for $m\ge1$: Kolmogorov–Chentsov is used with
Gaussian moments of order $2m>m$, and for $m=1$ the bound $\E\lvert Z(x)-Z(y)\rvert^2\le C\lvert x-y\rvert^{1+1}$ suffices.] Under (W1$_m$),
$F=q*W$ has a version with $C^2$ paths; for $\lvert\alpha\rvert\le2$, $\partial^\alpha F$ is a version of $(\partial^\alpha q)*W$, i.e.
$\partial^\alpha F(x)=W((\partial^\alpha q)(x-\cdot))$ a.s. for each $x$. $F$ is stationary, $\E F(x)F(y)=\int q(x-z)q(y-z)\,dz$, and
$\E\lvert W(\varphi)\rvert^p=c_p\|\varphi\|^p$ with $c_p=\E\lvert Z\rvert^p$, $Z\sim N(0,1)$. We always use this $C^2$ version.

**2.2 Non-degeneracy.** [rm-A Lemma 3.2(b), verified; it uses only $q\in L^2$ and $q\not\equiv0$.] $\E F(x)\partial_iF(x)=0$, and
$\Sigma=(\langle\partial_iq,\partial_jq\rangle)_{i,j\le m}$ is positive definite. So $(F(x),\nabla F(x))\sim N(0,\operatorname{diag}(\|q\|^2,\Sigma))$
has a density bounded by $D=(2\pi)^{-(m+1)/2}(\|q\|^2\det\Sigma)^{-1/2}$.

**Lemma 2.1 (Bulinskaya with a deterministic level function).** [proved] Assume (W1$_m$), (W3), $m\ge1$, and let $\varphi\in C^2(\R^m)$ be
deterministic. Then almost surely there is no $x\in\R^m$ with $F(x)=\varphi(x)$ and $\nabla F(x)=\nabla\varphi(x)$. In particular (take
$\varphi\equiv\ell$) for every fixed $\ell$, almost surely $\ell$ is a regular value of $F$.

*Proof.* This is rm-A Lemma 3.3(b) with the constant $\ell$ replaced by $\varphi$; we repeat the argument. Let $Q$ be a closed cube of side
$s\ge1$ and $A_1\ge1+\sup_Q(\lvert\nabla\varphi\rvert+\|\nabla^2\varphi\|)$; put $g=F-\varphi$ and
$E_{A_1}=\{\sup_Q\lvert\nabla F\rvert\le A_1,\ \sup_Q\|\nabla^2F\|\le A_1\}$. On $E_{A_1}$, $\lvert\nabla g\rvert\le2A_1$ and $\|\nabla^2g\|\le2A_1$ on
$Q$. Cut $Q$ into $\lceil s/\delta\rceil^m\le((s+1)/\delta)^m$ closed cubes of side $\le\delta$ with centres $u_l$. If $x$ lies in the $l$-th
cube and $g(x)=0$, $\nabla g(x)=0$, then (segments stay in the convex $Q$) $\lvert g(u_l)\rvert\le2A_1\sqrt m\delta$ and
$\lvert\nabla g(u_l)\rvert\le2A_1\sqrt m\delta$. The vector $(g(u_l),\nabla g(u_l))=(F(u_l),\nabla F(u_l))-(\varphi(u_l),\nabla\varphi(u_l))$ is a
deterministic shift of a vector with density $\le D$ (§2.2), so this has probability $\le D(4A_1\sqrt m\delta)^{m+1}$. Summing,
$\P(E_{A_1}\cap\{\exists x\in Q:g(x)=0,\nabla g(x)=0\})\le D(s+1)^m(4A_1\sqrt m)^{m+1}\delta\to0$ as $\delta\to0$. (The event is measurable:
it is $\{\min_Q(\lvert g\rvert+\lvert\nabla g\rvert)=0\}$, a minimum of a continuous random function over a compact set.) Let $A_1\to\infty$
($F\in C^2$, so $\P(E_{A_1})\to1$) and cover $\R^m$ by countably many cubes. $\square$

**2.3 The constant $\nu(\ell)$ (proof of Theorem 1(a)).**

*$m\ge2$.* [cited, exactly] rm-A Theorem C(a) (verified; sheet item (11)): *if $q$ satisfies (W1$_m$) and (W3), then for every $\ell$,
$\nu(\ell)=\lim_{t\to\infty}t^{-m}a_\ell(t)=\sup_{t>0}t^{-m}a_\ell(t)$ exists and $0<\nu(\ell)\le C(q)<\infty$, with $C(q)$ independent of $\ell$.*
rm-A states Theorem C under (W2$_m$) as well, but marks "(a) uses only (W1$_m$) and (W3)", and each ingredient is stated there without
(W2$_m$): Lemma 3.2 ("no decay is needed here"), Lemma 3.3, Lemma 6.1 (superadditivity), Proposition 8.1 (positivity: NS16 Appendix C.1
gives $(\rho4)$ because $\rho=\lvert\hat q\rvert^2d\lambda$ is absolutely continuous, and NS16 Lemma 11, which holds for every continuous
stationary Gaussian field, gives a positive-probability approximation of a suitable bump), Proposition 8.2 (finiteness: NS16 Lemmas 8, 10
and §5.8 run at level $\ell$; only the $C^{2,2}$ norm of the covariance and $\det\Sigma>0$ enter). I re-read these proofs: none uses the
decay of $q$ or of $k$. (H$_\beta$) implies (W1$_m$) and (W3), so this applies to **every** $q$ of Theorem 1, not only to the examples.
Measurability of $N(F-\ell;U)$: Corollary 3.5 below.

*$m=1$.* Components of $Z(F-\ell)$ are points a.s. (Lemma 2.1: every zero is simple, hence isolated). Superadditivity (rm-A Lemma 6.1; its
proof is dimension-free) gives $\nu(\ell)=\lim_t=\sup_t$. *Finite:* by Lemma 8.2 below (the Kac–Rice inequality, proved there
independently of everything else) applied to $Y=F-\ell$ on $\Lambda_t$, all of whose zeros are non-degenerate a.s.,
$a_\ell(t)\le\int_{\Lambda_t}\E[\lvert F'(x)\rvert\mid F(x)=\ell]\,p_{F(x)}(\ell)\,dx=t\,\E\lvert F'(0)\rvert\,(2\pi\|q\|^2)^{-1/2}e^{-\ell^2/(2\|q\|^2)}$
($F(x)$ and $F'(x)$ are independent, §2.2), so $\nu(\ell)<\infty$. *Positive:* $(F(0),F(1))$ is non-degenerate: otherwise $F(1)=\pm F(0)$
a.s., hence $k(y+1)=\pm k(y)$ for all $y$ by stationarity, so $\lvert k(n)\rvert=k(0)$ for all $n\in\N$; but $k=q*\tilde q$ is a convolution
of two $L^2$ functions, so $k(n)\to0$, forcing $\|q\|^2=k(0)=0$. Hence $\P\{F(0)>\ell+1,\ F(1)<\ell-1\}>0$, and on this event $F-\ell$ has a
zero in $(0,1)$, which is a component of $Z(F-\ell)$ contained in $\Lambda_3$. So $a_\ell(3)>0$ and $\nu(\ell)>0$. $\square$

---

## 3. Witness counts (deterministic lemmas, re-proved)

Throughout this section $U\subset\R^m$ is a bounded open set, $g\in C(\R^m)$ and $\mu>0$. These lemmas are the deterministic part of
ns09-A §2 (Definition 2.1, Lemmas 2.2–2.4), re-proved here in the form used below.

**Definition 3.1.** A *$\mu$-witness for $g$ in $U$* is a connected open set $V$ with $\bar V\subset U$ such that $\lvert g\rvert>\mu$ on
$\partial V$ and there are $x_\pm\in V$ with $g(x_+)>\mu$ and $g(x_-)<-\mu$. $S^\mu_U(g)\in\{0,1,2,\dots\}\cup\{\infty\}$ is the supremum of
the numbers $k$ of pairwise disjoint $\mu$-witnesses $V_1,\dots,V_k$ for $g$ in $U$. A *$\mu$-witness$^+$* is defined in the same way with
"$\lvert g\rvert>\mu$ on $\partial V$" replaced by "$g<-\mu$ on $\partial V$" and only $x_+$ required; $S^{\mu,+}_U(g)$ is the corresponding
supremum. Both depend only on $g|_{\bar U}$. ($\partial V\ne\varnothing$, since $V$ is non-empty, open and bounded.)

**Lemma 3.2 (persistence).** [proved] (a) If $V$ is a $\mu$-witness for $g$ in $U$ and $h\in C(\R^m)$ satisfies $\lvert h\rvert\le\mu$ on $\bar V$,
then some component of $Z(g+h)$ is contained in $V$. Hence if $V_1,\dots,V_k$ are pairwise disjoint $\mu$-witnesses for $g$ in $U$ and
$\lvert h\rvert\le\mu$ on $\bar V_1\cup\dots\cup\bar V_k$, then $N(g+h;U)\ge k$. (b) The same holds for $\mu$-witnesses$^+$ and the components of
$\{g+h\ge0\}$, with $N^+$ in place of $N$. (c) With $h=0$: $S^\mu_U(g)\le N(g;U)$ and $S^{\mu,+}_U(g)\le N^+(g;U)$.

*Proof.* (a) Put $G=g+h$. On $\partial V$, $\lvert G\rvert\ge\lvert g\rvert-\mu>0$; $G(x_+)>\mu-\mu=0$ and $G(x_-)<0$. $V$ is connected, so $G$ has a
zero $z\in V$. Let $\Gamma$ be the component of $Z(G)$ containing $z$. $\Gamma\cap\partial V=\varnothing$, so
$\Gamma=(\Gamma\cap V)\cup(\Gamma\setminus\bar V)$ is a union of two disjoint relatively open sets, the first non-empty; $\Gamma$ is connected,
so $\Gamma\subset V$. Components contained in disjoint sets are distinct, and each lies in $V_i\subset U$. (b) $G<-\mu+\mu=0$ on $\partial V$
and $G(x_+)>0$; the component of $\{G\ge0\}$ containing $x_+$ misses $\partial V$ and meets $V$, hence lies in $V$, as in (a). (c) is the case
$h=0$. $\square$

**Lemma 3.3 (stability).** [proved] (a) If $V$ is a $2\mu$-witness (resp. $2\mu$-witness$^+$) for $g$ in $U$ and $\lvert g'-g\rvert\le\mu$ on $\bar V$,
then $V$ is a $\mu$-witness (resp. $\mu$-witness$^+$) for $g'$ in $U$. Hence $S^\mu_U(g')\ge S^{2\mu}_U(g)$ if
$\sup_{\bar U}\lvert g'-g\rvert\le\mu$, and $S^{\mu}_U$, $S^{\mu,+}_U$ are non-increasing in $\mu$.
(b) $S^\mu_U$ and $S^{\mu,+}_U$ are finite and lower semicontinuous on $C(\bar U)$ (sup norm); in particular they are Borel functions.

*Proof.* (a) On $\partial V$, $\lvert g'\rvert\ge\lvert g\rvert-\mu>\mu$; $g'(x_+)\ge g(x_+)-\mu>\mu$ and $g'(x_-)<-\mu$. (The $^+$ case is the same.)
(b) *Finite.* $g$ is uniformly continuous on the compact $\bar U$; take $\delta>0$ with $\lvert g(x)-g(y)\rvert\le\mu$ for $x,y\in\bar U$,
$\lvert x-y\rvert<\delta$. A $\mu$-witness (or witness$^+$) $V$ contains a zero $z$ of $g$ ($g$ changes sign on the connected $V$). If
$y\in B(z,\delta)\cap\partial V$, then $y\in\bar U$ and $\lvert g(y)\rvert\le\mu$, which is impossible; so the connected set $B(z,\delta)$ misses
$\partial V$ and meets $V$, hence $B(z,\delta)\subset V$. Disjoint witnesses contain disjoint $\delta$-balls inside $U$, so there are at most
$\operatorname{vol}(U)/\operatorname{vol}(B(0,\delta))$ of them. *Lower semicontinuous.* If $V_1,\dots,V_k$ are disjoint $\mu$-witnesses for $g$,
the inequalities $\min_{\partial V_i}\lvert g\rvert>\mu$ (a minimum over a compact set), $g(x^i_+)>\mu$, $g(x^i_-)<-\mu$ are strict, so they persist
for every $g'$ with $\sup_{\bar U}\lvert g'-g\rvert<\epsilon$, $\epsilon$ small: $\{S^\mu_U\ge k\}$ is open for every $k$. $\square$

**Lemma 3.4 (recovery).** [proved] Let $g\in C^1(\R^m)$ have no zero $x\in U$ with $\nabla g(x)=0$. Then $S^\mu_U(g)\uparrow N(g;U)$ and
$S^{\mu,+}_U(g)\uparrow N^+(g;U)$ as $\mu\downarrow0$ (values in $\{0,1,\dots\}\cup\{\infty\}$).

*Proof.* By Lemma 3.2(c) and the monotonicity in $\mu$ it suffices to show: if $\Gamma_1,\dots,\Gamma_k$ are distinct components of $Z(g)$
contained in $U$ (resp. $C_1,\dots,C_k$ distinct components of $\{g\ge0\}$ contained in $U$), then $S^\mu_U(g)\ge k$ (resp.
$S^{\mu,+}_U(g)\ge k$) for all small $\mu$.
*Nodal case.* $Z(g)\cap U$ is a $C^1$ hypersurface (implicit function theorem), hence locally connected, so its components are open in it. A
component $\Gamma$ of $Z(g)$ contained in $U$ is a component of $Z(g)\cap U$ (it is connected, and any connected subset of $Z(g)\cap U$ containing it
lies in the component of $Z(g)$ containing it), so $\Gamma$ is open and closed in $Z(g)\cap U$; it is compact (closed and bounded). Choose $\delta_0>0$
with $K_i=\{x:\operatorname{dist}(x,\Gamma_i)\le2\delta_0\}\subset U$; the set $(Z(g)\cap U\setminus\Gamma_i)\cap K_i$ is compact (relatively closed in $U$,
inside the compact $K_i\subset U$) and disjoint from $\Gamma_i$, so it has positive distance $d_i$ from $\Gamma_i$. For
$0<\delta<\min(\delta_0,d_i)$, $O_i=\{x:\operatorname{dist}(x,\Gamma_i)<\delta\}$ is open, connected (a union of balls centred on the connected
$\Gamma_i$), $\bar O_i\subset U$, and $g\ne0$ on $\partial O_i\subset\{\operatorname{dist}(\cdot,\Gamma_i)=\delta\}$. For $z\in\Gamma_i$ and small $t>0$,
$g(z\pm t\nabla g(z))\gtrless0$ and $z\pm t\nabla g(z)\in O_i$. Taking $\delta$ smaller makes the $O_i$ pairwise disjoint; then for
$0<\mu<\min_i\min(\min_{\partial O_i}\lvert g\rvert,\,g(x^i_+),\,-g(x^i_-))$ the $O_i$ are disjoint $\mu$-witnesses.
*Excursion case.* $\{g\ge0\}\cap U$ is locally connected (near a point with $g>0$ it contains a ball; near a point with $g=0$, $\nabla g\ne0$, it is a
$C^1$ half-ball by the implicit function theorem), so as above each $C_i$ is compact, open and closed in $\{g\ge0\}\cap U$, and for small $\delta$
the sets $O_i=\{\operatorname{dist}(\cdot,C_i)<\delta\}$ are connected, pairwise disjoint, with $\bar O_i\subset U$ and $g<0$ on $\partial O_i$. Each
$C_i$ contains a point $x^i_+$ with $g(x^i_+)>0$: if $z\in C_i$ has $g(z)=0$, the segment from $z$ to $z+t\nabla g(z)$ ($t>0$ small) lies in
$\{g\ge0\}$, is connected and meets $C_i$, so it lies in $C_i$, and $g(z+t\nabla g(z))>0$. Conclude as before. $\square$

**Corollary 3.5 (measurability).** [proved] Assume (W1$_m$), (W3) and let $\varphi\in C^2(\R^m)$ be deterministic. For every bounded open $U$,
almost surely $N(F-\varphi;U)=\lim_{k\to\infty}S^{1/k}_U(F-\varphi)$ and $N^+(F-\varphi;U)=\lim_kS^{1/k,+}_U(F-\varphi)$; the right sides are
random variables ($F|_{\bar U}$ is a $C(\bar U)$-valued random variable, and Lemma 3.3(b)). So $N(F-\varphi;U)$ and $N^+(F-\varphi;U)$ are a.s.
equal to random variables, which we use in their place.

*Proof.* Lemma 2.1 and Lemma 3.4 applied to $g=F-\varphi\in C^2$. $\square$

**Lemma 3.6 (the mean per tile, from stationarity alone).** [proved] Assume (W1$_m$), (W3), and let $X(U)$ denote $N(F-\ell;U)$ or
$N^+(F-\ell;U)$, $b(t)=\E X(\Lambda_t)$. (a) If $b(t)<\infty$ for all $t$, then $\lim_{t\to\infty}t^{-m}b(t)=\sup_{t>0}t^{-m}b(t)$.
(b) For $j\in\R^m$, $\mu>0$, $M>0$: $\E\min(S^\mu_{j+\Lambda_t}(F-\ell),M)=\E\min(S^\mu_{\Lambda_t}(F-\ell),M)$ (also for $S^{\mu,+}$).
(c) For every $t$ and $\epsilon>0$ there are $M<\infty$ and $\mu_0>0$ with $\E\min(S^{\mu}_{\Lambda_t}(F-\ell),M)>\E N(F-\ell;\Lambda_t)-\epsilon$
for $\mu\le\mu_0$ if $\E N(F-\ell;\Lambda_t)<\infty$ (also for $S^{\mu,+}$, $N^+$).

*Proof.* (a) For $s\ge t$, $\Lambda_s$ contains $\lfloor s/t\rfloor^m$ pairwise disjoint translates $tj+\Lambda_t$; components contained in disjoint
open sets are distinct, so $X(\Lambda_s)\ge\sum_jX(tj+\Lambda_t)$, and by stationarity $b(s)\ge\lfloor s/t\rfloor^mb(t)$. Hence
$\liminf_ss^{-m}b(s)\ge t^{-m}b(t)$ for every $t$, i.e. $\liminf\ge\sup\ge\limsup$. (b) $S^\mu_{j+\Lambda_t}(g)=S^\mu_{\Lambda_t}(g(\cdot+j))$, and
$F(\cdot+j)$ has the law of $F$ on $C(\R^m)$ (same finite-dimensional laws, continuous paths). (c) Monotone convergence twice: in $M$, and
in $\mu\downarrow0$ along $\mu=1/k$ (Corollary 3.5 with $\varphi\equiv\ell$). $\square$

No decay of $q$ and no decay of correlations enters §3: the mean per tile is a consequence of stationarity (Lemma 3.6(b)).

---

## 4. Finite-dimensional approximation and Gaussian isoperimetry

The brief asks to check "the Cameron–Martin space of the restriction to a compact set". The proof below never identifies that space:
it works with the coordinates $\xi_k=W(e_k)$ of the white noise in a fixed orthonormal basis, applies isoperimetry in $\R^n$, and lets
$n\to\infty$. The only facts used are linearity of $W$, $\E W(\varphi)W(\psi)=\langle\varphi,\psi\rangle$, and Morrey's inequality.

**Setup.** Let $(e_k)_{k\ge1}$ be an orthonormal basis of the real space $L^2(\R^m)$, $\xi_k=W(e_k)$ (i.i.d. $N(0,1)$), $P_n$ the orthogonal
projection onto $\operatorname{span}(e_1,\dots,e_n)$, $f_k(x)=\langle q(x-\cdot),e_k\rangle=(q*e_k)(x)$. For $y\in\R^n$ put
$\Phi_y=\sum_{k\le n}y_ke_k$ (so $\|\Phi_y\|=\lvert y\rvert$) and $f_y=\sum_{k\le n}y_kf_k=q*\Phi_y$. Let $\xi_{\le n}=(\xi_1,\dots,\xi_n)$,
$F_n=f_{\xi_{\le n}}$ and $F_n^\perp=F-F_n$ ($F$ the $C^2$ version of §2.1). $\gamma_n$ is the standard Gaussian measure on $\R^n$, $\Phi$ the
standard normal distribution function (no confusion with the functions $\Phi\in L^2$ will arise), $\bar\Phi=1-\Phi$.

**Lemma 4.1.** [proved] Assume (W1$_m$).
- (a) For $\Phi\in L^2(\R^m)$, $q*\Phi\in C^3(\R^m)$ and $\partial^\alpha(q*\Phi)=(\partial^\alpha q)*\Phi$ for $\lvert\alpha\rvert\le3$; in particular
  $f_k,F_n\in C^3$, and $\sup\lvert\partial^\alpha(q*\Phi)\rvert\le\|\partial^\alpha q\|\,\|\Phi\|$.
- (b) For every $x$ and $\lvert\alpha\rvert\le1$, $\partial^\alpha F_n^\perp(x)=W\bigl((I-P_n)(\partial^\alpha q)(x-\cdot)\bigr)$ a.s.
- (c) For every compact $K\subset\R^m$, $\E\sup_K\lvert F_n^\perp\rvert^{2m}\to0$ as $n\to\infty$; hence $\P\{\sup_K\lvert F_n^\perp\rvert>\epsilon\}\to0$ for
  every $\epsilon>0$.

*Proof.* (a) If $g\in C^1$ with $g,\partial_ig\in L^2$, then $x\mapsto g(x-\cdot)\in L^2$ is differentiable in direction $e_i$ with derivative
$(\partial_ig)(x-\cdot)$: by the fundamental theorem of calculus and Minkowski's integral inequality,
$\|t^{-1}(g(x+te_i-\cdot)-g(x-\cdot))-(\partial_ig)(x-\cdot)\|\le\sup_{\lvert s\rvert\le\lvert t\rvert}\|(\partial_ig)(\cdot+se_i)-\partial_ig\|\to0$, by continuity
of translations in $L^2$; the derivative is continuous in $x$ for the same reason. Apply this to $g=\partial^\alpha q$, $\lvert\alpha\rvert\le2$, and pair
with $\Phi$; Cauchy–Schwarz gives the sup bound. (b) $\partial^\alpha F(x)=W((\partial^\alpha q)(x-\cdot))$ a.s. (§2.1), and by (a) and linearity of
$W$, $\partial^\alpha F_n(x)=\sum_{k\le n}\xi_k\langle(\partial^\alpha q)(x-\cdot),e_k\rangle=W(P_n(\partial^\alpha q)(x-\cdot))$. (c) Cover $K$ by finitely many
closed unit cubes $U$. Morrey's inequality with $p=2m>m$ (rm-A Lemma 3.4: $\sup_U\lvert\phi\rvert^{2m}\le C_m\int_U(\lvert\phi\rvert^{2m}+\sum_i\lvert\partial_i\phi\rvert^{2m})$
for $\phi\in C^1$; for $m=1$ it is the elementary $\sup_U\phi^2\le2\int_U(\phi^2+\phi'^2)$), applied pathwise to $\phi=F_n^\perp\in C^2$, Tonelli
(the field is jointly measurable, being continuous in $x$) and (b) give
$$\E\sup_U\lvert F_n^\perp\rvert^{2m}\le C_mc_{2m}\int_U\Bigl(\|(I-P_n)q(x-\cdot)\|^{2m}+\sum_{i}\|(I-P_n)(\partial_iq)(x-\cdot)\|^{2m}\Bigr)dx .$$
For each $x$ the integrand tends to $0$ ($P_n\to I$ strongly) and is at most $\|q\|^{2m}+\sum_i\|\partial_iq\|^{2m}$; dominated convergence. Markov's
inequality gives the last claim. $\square$

**Fact 4.2 (Gaussian isoperimetry; Sudakov–Tsirelson [ST74], Borell [Bor75]).** For every $n\ge1$, every Borel set $A\subset\R^n$ and every
$r>0$, the open set $A^r=\{x:\operatorname{dist}(x,A)<r\}=A+B(0,r)$ satisfies $\gamma_n(A^r)\ge\Phi(\Phi^{-1}(\gamma_n(A))+r)$ (with
$\Phi^{-1}(0)=-\infty$). (The usual statement is for the closed neighbourhoods $\{\operatorname{dist}\le r'\}$; take $r'\uparrow r$.) Also
$\bar\Phi(t)\le\frac12e^{-t^2/2}$ for $t\ge0$ (since $\varphi(t+u)\le\varphi(u)e^{-t^2/2}$ for $t,u\ge0$).

**Lemma 4.3 (the isoperimetric step).** [proved] Assume (W1$_m$). Let $K$ be compact, $\mu>0$, $r>0$, $p_0\in(0,1)$; for each $n$ let
$A_n\subset\R^n$ be a Borel set, and let $E$ be an event. Assume (i) $\liminf_n\gamma_n(A_n)\ge p_0$, and (ii) for every $n$,
$E\cap\{\sup_K\lvert F_n^\perp\rvert\le\mu/2\}\subset\{\xi_{\le n}\notin A_n^r\}$. Then $\P(E)\le\bar\Phi(r+\Phi^{-1}(p_0))$, and
$\P(E)\le\frac12e^{-r^2/8}$ if $r\ge2\max(0,-\Phi^{-1}(p_0))$.

*Proof.* By (ii) and Fact 4.2, $\P(E)\le\P\{\sup_K\lvert F_n^\perp\rvert>\mu/2\}+1-\gamma_n(A_n^r)\le o(1)+\bar\Phi(\Phi^{-1}(\gamma_n(A_n))+r)$ (Lemma 4.1(c)).
For $p'<p_0$, eventually $\gamma_n(A_n)\ge p'$, so $\P(E)\le\bar\Phi(\Phi^{-1}(p')+r)$; let $p'\uparrow p_0$. If $a_0=-\Phi^{-1}(p_0)$ and
$r\ge2\max(a_0,0)$, then $r-a_0\ge r/2\ge0$ and $\bar\Phi(r-a_0)\le\frac12e^{-r^2/8}$. $\square$

---

## 5. The tile-sum bound (the only place where the decay of $q$ is used)

Fix $T>0$, the tiles $Q_j=Tj+\Lambda_T$ ($j\in\Z^m$; disjoint open cubes whose closures cover $\R^m$), and $\rho_T=\sqrt m\,T/2$, so that
$\operatorname{diam}\bar Q_j=2\rho_T$.

**Lemma 5.1 (Schur–Young bound on tiles).** [proved] Let $\kappa$ be measurable and let $\kappa^\sharp\in L^1(\R^m)$ be measurable with
$\lvert\kappa(w)\rvert\le\kappa^\sharp(z)$ whenever $\lvert w-z\rvert\le2\rho_T$. Then for every $f\in L^2(\R^m)$, $\kappa*f$ is defined everywhere and
$$\sum_{j\in\Z^m}\sup_{x\in\bar Q_j}\lvert(\kappa*f)(x)\rvert^2\le T^{-m}\|\kappa^\sharp\|_1^2\,\|f\|^2 .$$

*Proof.* $\lvert\kappa\rvert\le\kappa^\sharp$ (take $z=w$), and $\kappa^\sharp\in L^1$, $f\in L^2$, so $\kappa^\sharp*\lvert f\rvert\in L^2$ (Young) and is finite a.e. For
$x,u\in\bar Q_j$ and all $y$, $\lvert(x-y)-(u-y)\rvert\le2\rho_T$, so $\lvert\kappa(x-y)\rvert\le\kappa^\sharp(u-y)$ and $\lvert(\kappa*f)(x)\rvert\le(\kappa^\sharp*\lvert f\rvert)(u)$.
Averaging over $u\in Q_j$ and using Cauchy–Schwarz,
$\sup_{\bar Q_j}\lvert\kappa*f\rvert^2\le\bigl(T^{-m}\int_{Q_j}\kappa^\sharp*\lvert f\rvert\bigr)^2\le T^{-m}\int_{Q_j}(\kappa^\sharp*\lvert f\rvert)^2$. Sum over $j$ (the $Q_j$ are
disjoint) and use Young's inequality $\|\kappa^\sharp*\lvert f\rvert\|\le\|\kappa^\sharp\|_1\|f\|$. $\square$

**Lemma 5.2 (near/far split).** [proved] Let $q$ be measurable with $\lvert q(x)\rvert\le A(1+\lvert x\rvert)^{-\beta}$, $\frac m2<\beta\le m$. For
$L\ge1$ let $q_{\rm near}=q\,\mathbf 1_{B(0,L)}$, $q_{\rm far}=q-q_{\rm near}$, and
$$\Psi^\sharp_\beta(L)=(1+L)^{m-\beta}\ (\beta<m),\qquad\Psi^\sharp_m(L)=\log(2+L).$$
There are $C_1=C_1(A,m,\beta)$ and $C_2=C_2(A,m,\beta,T)$ such that for every $\Phi\in L^2(\R^m)$:
- (i) $\sup_{x\in\R^m}\lvert(q_{\rm far}*\Phi)(x)\rvert\le\|q_{\rm far}\|\,\|\Phi\|\le C_1L^{m/2-\beta}\|\Phi\|$;
- (ii) $\sum_{j\in\Z^m}\sup_{\bar Q_j}\lvert q_{\rm near}*\Phi\rvert^2\le C_2\,\Psi^\sharp_\beta(L)^2\,\|\Phi\|^2$.

*Proof.* (i) Cauchy–Schwarz, and $\|q_{\rm far}\|^2\le A^2\int_{\lvert z\rvert\ge L}\lvert z\rvert^{-2\beta}dz=A^2\lvert\mathbb S^{m-1}\rvert L^{m-2\beta}/(2\beta-m)$.
(ii) Put $\rho=\rho_T$ and $\kappa^\sharp(z)=A(1+(\lvert z\rvert-2\rho)_+)^{-\beta}\mathbf 1\{\lvert z\rvert<L+2\rho\}$. If $\lvert w-z\rvert\le2\rho$ and
$q_{\rm near}(w)\ne0$, then $\lvert z\rvert<L+2\rho$ and $\lvert w\rvert\ge\lvert z\rvert-2\rho$, so $\lvert q_{\rm near}(w)\rvert\le\kappa^\sharp(z)$. By Lemma 5.1 it suffices to bound
$\|\kappa^\sharp\|_1$. In polar coordinates, using $t\le(1+2\rho)(1+t-2\rho)$ for $t\ge2\rho$,
$$\frac{\|\kappa^\sharp\|_1}{A\lvert\mathbb S^{m-1}\rvert}\le\frac{(2\rho)^m}m+(1+2\rho)^{m-1}\int_0^L(1+u)^{m-1-\beta}du
=\frac{(2\rho)^m}m+(1+2\rho)^{m-1}\cdot\begin{cases}\frac{(1+L)^{m-\beta}-1}{m-\beta},&\beta<m,\\ \log(1+L),&\beta=m,\end{cases}$$
which is at most $C(m,\beta,T)\Psi^\sharp_\beta(L)$ for $L\ge1$. $\square$

**Remarks 5.3.** (a) Lemma 5.2 uses no continuity and no lower bound on $q$, and only the bound on $q$ itself (no derivatives).
(b) *Sharpness.* For $q\ge a(1+\lvert x\rvert)^{-\beta}$ and $\Phi=\mathbf 1_{B(0,L)}$, $(q*\Phi)(x)\ge a\int_{B(0,L/2)}(1+\lvert z\rvert)^{-\beta}dz\ge c\Psi^\sharp_\beta(L)$ for
$\lvert x\rvert\le L/2$, so the $\asymp(L/T)^m$ tiles inside $B(0,L/2)$ give $\sum_j\sup\lvert q*\Phi\rvert^2\ge c\,\Psi^\sharp_\beta(L)^2\|\Phi\|^2$: the exponent in
(ii), including the $\log^2$ for $\beta=m$, cannot be improved. (c) *Balance.* In §6 we need $\|\Phi\|\le r$ to imply
$\sup\lvert q_{\rm far}*\Phi\rvert\le\mu/4$ and $\#\{\text{bad tiles}\}\le\epsilon R^m$, i.e. $r^2\lesssim L^{2\beta-m}$ and
$r^2\lesssim R^m/\Psi^\sharp_\beta(L)^2$. For $\beta<m$, $L=R$ balances the two and gives $r^2\asymp R^{2\beta-m}$; for $\beta=m$, $L=R$ gives
$r^2\asymp R^m/\log^2R$. (For $\beta>m$, $q\in L^1$, one may take $L=\infty$, $q_{\rm far}=0$, $\|\kappa^\sharp\|_1\le C(T)$, and get $r^2\asymp R^m$:
Remark 6.2.)

---

## 6. Proof of Theorem 1(b)

Fix $\ell$, $S$ and $\kappa<\nu(\ell)$. If $\kappa\le0$ the event is empty, so let $\kappa>0$, and put $\eta=(\nu(\ell)-\kappa)/4>0$. All constants
below may depend on $q,m,\beta,A,\ell,\kappa,S$, never on $R$ or $n$.

**Step 1 (one tile).** Since $\nu(\ell)=\sup_tt^{-m}a_\ell(t)$, fix $T>0$ with $T^{-m}a_\ell(T)>\kappa+3\eta$. By Lemma 3.6(c) fix $M\in\N$ and
$\mu\in(0,1]$ with
$$\E\min\bigl(S^{2\mu}_{\Lambda_T}(F-\ell),M\bigr)>(\kappa+2\eta)T^m .$$
(This is where the mean per tile comes from: Theorem 1(a) and stationarity; nothing else.) Note $(\kappa+2\eta)T^m<M$.

**Step 2 (tiles in $RS$).** Let $J=J_R=\{j\in\Z^m:\bar Q_j\subset RS\}$, $n_R=\lvert J\rvert$, $K=\overline{RS}$, and
$\theta=2\sqrt mT/(r_SR)$. Then
$$(1-\theta)^m\operatorname{vol}(RS)\le n_RT^m\le\operatorname{vol}(RS)\qquad(\theta<1).$$
The right inequality: the $Q_j$, $j\in J$, are disjoint subsets of $RS$. The left one: if $y\in(1-\theta)RS$, say $y=(1-\theta)Rs$ with $s\in S$,
and $\lvert b\rvert<r_S$, then $y+\theta Rb=R((1-\theta)s+\theta b)\in RS$ by convexity, i.e. $B(y,2\sqrt mT)\subset RS$; the closed tile containing
$y$ has diameter $\sqrt mT$, so it lies in $RS$. Thus $(1-\theta)RS\subset\bigcup_{j\in J}\bar Q_j$. Fix $R_1$ such that for $R\ge R_1$:
$\theta\le\frac12$ and $(1-\theta)^m(\kappa+\eta/2)\ge\kappa$.

**Step 3 (a good event of probability bounded below).** For $g\in C(K)$ and $\mu'>0$ let
$\Sigma^{\mu'}(g)=\sum_{j\in J}\min(S^{\mu'}_{Q_j}(g-\ell),M)$; it is lower semicontinuous on $C(K)$ (Lemma 3.3(b): restriction
$C(K)\to C(\bar Q_j)$ is continuous, and $\min(\cdot,M)$ and finite sums preserve lower semicontinuity), hence Borel. By Lemma 3.6(b) and
Step 1, $\E\Sigma^{2\mu}(F)\ge n_R(\kappa+2\eta)T^m$, and $\Sigma^{2\mu}(F)\le n_RM$. With $a=n_R(\kappa+\eta)T^m$,
$\E\Sigma^{2\mu}(F)\le a+n_RM\,\P\{\Sigma^{2\mu}(F)\ge a\}$, so
$$\P\{\Sigma^{2\mu}(F)\ge a\}\ge p_0:=\eta T^m/M\in(0,1).$$

**Step 4 (finite-dimensional sets).** Let $A_n=\{y\in\R^n:\Sigma^\mu(f_y)\ge a\}$ (notation of §4). The map $y\mapsto f_y|_K\in C(K)$ is continuous
(a finite linear combination) and $\Sigma^\mu$ is integer-valued and lower semicontinuous, so $A_n=\{y:\Sigma^\mu(f_y)>\lceil a\rceil-1\}$ is open. If $\Sigma^{2\mu}(F)\ge a$ and $\sup_K\lvert F_n^\perp\rvert\le\mu$, then by Lemma 3.3(a) applied on
each $\bar Q_j$ to $g=F-\ell$, $g'=F_n-\ell$, $S^\mu_{Q_j}(F_n-\ell)\ge S^{2\mu}_{Q_j}(F-\ell)$ for every $j$, so $\xi_{\le n}\in A_n$. Hence
$\gamma_n(A_n)=\P\{\xi_{\le n}\in A_n\}\ge p_0-\P\{\sup_K\lvert F_n^\perp\rvert>\mu\}$ and $\liminf_n\gamma_n(A_n)\ge p_0$ (Lemma 4.1(c)).

**Step 5 (few bad tiles for every small shift).** Let $s>0$ (fixed below), $r=s\Psi_\beta(R)^{1/2}$, and $b=n_R\eta T^m/(2M)$. *Claim:* for
$R\ge R_2(s)$ and every $\Phi\in L^2$ with $\|\Phi\|\le r$, the set $\mathrm{Bad}(\Phi)=\{j\in J:\sup_{\bar Q_j}\lvert q*\Phi\rvert>\mu/2\}$ has at most $b$
elements, provided $s\le s_0$. Indeed, take $L=R$ in Lemma 5.2. By (i), $\sup\lvert q_{\rm far}*\Phi\rvert\le C_1R^{m/2-\beta}s\Psi_\beta(R)^{1/2}\le C_1s\le\mu/4$
if $s\le\mu/(4C_1)$ (for $\beta=m$ the middle term is $C_1s/\log R$). So every $j\in\mathrm{Bad}(\Phi)$ has $\sup_{\bar Q_j}\lvert q_{\rm near}*\Phi\rvert>\mu/4$,
and by (ii)
$$\lvert\mathrm{Bad}(\Phi)\rvert\le\frac{16C_2\Psi^\sharp_\beta(R)^2s^2\Psi_\beta(R)}{\mu^2}\le\frac{16\cdot4^mC_2s^2R^m}{\mu^2}\qquad(R\ge R_2),$$
because $\Psi^\sharp_\beta(R)^2\Psi_\beta(R)=(1+R)^{2m-2\beta}R^{2\beta-m}\le4^mR^m$ for $\beta<m$, $R\ge1$, and
$\log^2(2+R)\,R^m/\log^2R\le4R^m$ for $\beta=m$, $R\ge2$. On the other hand $b\ge(1-\theta)^m\operatorname{vol}(S)R^m\eta/(2M)\ge2^{-m-1}\operatorname{vol}(S)\eta R^m/M$.
So the claim holds with $s_0=\min\bigl(\mu/(4C_1),\ \mu(\operatorname{vol}(S)\eta)^{1/2}(2^{3m+5}C_2M)^{-1/2}\bigr)$. Fix $s=s_0$.

**Step 6 (containment).** Let $E=\{N(F-\ell;RS)<\kappa\operatorname{vol}(RS)\}$, $R\ge\max(R_1,R_2)$. *Claim:* for every $n$,
$E\cap\{\sup_K\lvert F_n^\perp\rvert\le\mu/2\}\subset\{\xi_{\le n}\notin A_n^r\}$. Suppose $\sup_K\lvert F_n^\perp\rvert\le\mu/2$ and $\xi_{\le n}=x+y$ with
$x\in A_n$, $\lvert y\rvert<r$. Then $F-\ell=(f_x-\ell)+(q*\Phi_y+F_n^\perp)$, $\|\Phi_y\|=\lvert y\rvert<r$, and on every tile $\bar Q_j$ with
$j\in G:=J\setminus\mathrm{Bad}(\Phi_y)$ the perturbation satisfies $\lvert q*\Phi_y+F_n^\perp\rvert\le\mu/2+\mu/2=\mu$. By Lemma 3.2(a), applied in each
$Q_j$, $j\in G$, to the disjoint $\mu$-witnesses of $f_x-\ell$ (witnesses in different tiles are disjoint, and components contained in different
tiles are distinct),
$$N(F-\ell;RS)\ge\sum_{j\in G}\min(S^\mu_{Q_j}(f_x-\ell),M)\ge\Sigma^\mu(f_x)-M\lvert J\setminus G\rvert\ge a-Mb=n_R(\kappa+\tfrac\eta2)T^m\ge\kappa\operatorname{vol}(RS),$$
by Steps 2 and 5. So $E$ fails, proving the claim.

**Step 7 (conclusion).** Lemma 4.3 (with $A_n$ open, $\liminf\gamma_n(A_n)\ge p_0$ by Step 4, and Step 6) gives, for
$R\ge R_0:=\max(R_1,R_2,R_3)$, where $R_3$ is such that $r=s\Psi_\beta(R)^{1/2}\ge2\max(0,-\Phi^{-1}(p_0))$,
$$\P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\le\tfrac12\exp\bigl(-\tfrac{s^2}8\Psi_\beta(R)\bigr).$$
This is Theorem 1(b) with $c=s_0^2/8$. $\square$

**Remark 6.1 (what was used).** (1) Measurability: $E$ is (a.s. equal to) an event by Corollary 3.5; $A_n$ is open; $\Sigma^{\mu'}$ is Borel on
$C(K)$. (2) The thresholds: $2\mu$-witnesses of $F$ (Step 3) become $\mu$-witnesses of $F_n$ (Step 4, perturbation $\le\mu$), which survive any
perturbation $\le\mu$ (Step 6: $\mu/2$ from $q*\Phi_y$ on good tiles, $\mu/2$ from $F_n^\perp$). (3) The order of quantifiers: $T,M,\mu,s$ are chosen
first, then $R$; for each $R$ the bound of Step 6 holds for every $n$, and $n\to\infty$ is taken in Lemma 4.3 with $R$ fixed; the bad-tile count
of Step 5 is uniform over all $\Phi\in L^2$ with $\|\Phi\|\le r$, hence over all $n$. (4) Decay of $q$ enters only in Step 5 (Lemma 5.2); the
derivative bounds only through (W1$_m$). No decay of correlations, mixing or independence is used.

**Remark 6.2 ($\beta>m$).** If $\lvert q\rvert\le A(1+\lvert x\rvert)^{-\beta}$ with $\beta>m$, take $q_{\rm near}=q$ in Step 5: Lemma 5.1 with
$\kappa^\sharp(z)=A(1+(\lvert z\rvert-2\rho_T)_+)^{-\beta}\in L^1$ gives $\lvert\mathrm{Bad}(\Phi)\rvert\le C\|\Phi\|^2/\mu^2$, and $r=sR^{m/2}$ gives the volume speed
$R^m$. This re-derives the upper bound of item (11) (there proved differently) under (W1$_m$), (W3) and $\lvert q\rvert\le A(1+\lvert x\rvert)^{-\beta}$.

---

## 7. Excursion sets (proof of Theorem 2)

**Lemma 7.1.** [proved] For every continuous $g$ and bounded open $U$, $N^+(g;U)\le N(g;U)$.

*Proof.* Let $C$ be a component of $\{g\ge0\}$ with $C\subset U$; $C$ is compact and non-empty, and $C\ne\R^m$, so $C$ has a boundary point $z\in C$. If
$g(z)>0$, a ball around $z$ lies in $\{g>0\}$, is connected and meets $C$, so it lies in $C$, contradicting $z\in\partial C$. So $g(z)=0$; the
component $\Gamma$ of $Z(g)$ through $z$ is a connected subset of $\{g\ge0\}$ meeting $C$, so $\Gamma\subset C\subset U$. Distinct (disjoint) $C$ give
distinct $\Gamma$. $\square$

*Proof of Theorem 2.* Measurability: Corollary 3.5. Finiteness: $\nu^+(\ell)\le\nu(\ell)<\infty$ by Lemma 7.1 and Theorem 1(a); then
$\nu^+(\ell)=\lim_t=\sup_t$ by Lemma 3.6(a). *Positivity at every level.* By rm-A Proposition 8.1 (first sentence of its proof, which uses rm-A
Lemma 3.2(a) and NS16 Appendix C.1 under (W1$_m$), (W3) only) there are a compactly supported Hermitian measure $\mu_0$ with
$\operatorname{spt}\mu_0\subset\operatorname{spt}\rho$ ($\rho$ the spectral measure of $F$), a bounded domain $D$ and $u_0\in D$ such that $h=\mathcal F\mu_0$ is real,
$h(u_0)=:a_0>0$ and $b_0:=\max_{\partial D}h<0$. Take $\lambda>(\lvert\ell\rvert+1)/\min(a_0,\lvert b_0\rvert)$. Then $\lambda h(u_0)-\ell>1$ and $\lambda h-\ell<-1$ on $\partial D$.
NS16, Lemma 11 (*for a continuous stationary Gaussian field $F$ on $\R^m$ with spectral measure $\rho$, every compactly supported Hermitian
measure $\mu$ with $\operatorname{spt}\mu\subset\operatorname{spt}\rho$, every closed ball $\bar B$ and every $\epsilon>0$,
$\P\{\|F-\mathcal F\mu\|_{C(\bar B)}<\epsilon\}>0$*), applied to $\mu=\lambda\mu_0$, $\epsilon=1$ and a ball $\bar B\supset\bar D$, gives an event of positive
probability on which $F-\ell>0$ at $u_0$ and $F-\ell<0$ on $\partial D$; there the component of $\{F\ge\ell\}$ containing $u_0$ misses $\partial D$, so it
lies in $D\subset\Lambda_t$ for $t$ large, and $\E N^+(F-\ell;\Lambda_t)>0$. (rm-A uses the opposite sign for $\ell<0$ because it needs a nodal
component only; for excursion components the sign must be the one above, and the single choice of $\lambda$ works for every $\ell$.)
*Tail bound.* §6 verbatim, with $S^{\mu'}$ replaced by $S^{\mu',+}$, $N$ by $N^+$, and Lemmas 3.2(b), 3.3, 3.6 in their $^+$ form. $\square$

The components of $\{F\le\ell\}$ are those of $\{-F\ge-\ell\}$, and $-F=(-q)*W$ satisfies (H$_\beta$); so Theorem 2 covers them too. (For
$N^+$ the converse of Theorem 3 holds as well: Remark 8.6.)

---

## 8. The converse at every level (proof of Theorem 3)

### 8.1 The Cameron–Martin inequality in one dimension

**Lemma 8.1.** [proved] Assume (W1$_m$). Let $\Phi\in L^2(\R^m)\setminus\{0\}$, $h=q*\Phi$, $K\subset\R^m$ compact, and $E\subset C(K)$ Borel. Then
$$\P\{F\in E\}\ge\P\{F+h\in E\}^2\,e^{-\|\Phi\|^2}$$
(where $F\in E$ means $F|_K\in E$).

*Proof.* Let $e=\Phi/\|\Phi\|$, $\xi=W(e)\sim N(0,1)$, $F^\perp=F-\xi\,(q*e)$ (continuous paths, Lemma 4.1(a)). For each $x$,
$\E F^\perp(x)\xi=\langle q(x-\cdot),e\rangle-(q*e)(x)=0$; the family $(\xi,F^\perp(x))_x$ is jointly Gaussian, so the $C(K)$-valued random
variable $F^\perp|_K$ is independent of $\xi$ (its law is determined by finite-dimensional distributions). Let
$g(t)=\P\{t(q*e)+F^\perp\in E\}\in[0,1]$, a Borel function of $t$. Since $F=\xi(q*e)+F^\perp$ and $F+h=(\xi+\|\Phi\|)(q*e)+F^\perp$, Fubini gives, with
$\sigma=\|\Phi\|$ and $\varphi$ the standard normal density,
$$\P\{F+h\in E\}=\int g(t)\varphi(t-\sigma)\,dt=\int g(t)e^{\sigma t-\sigma^2/2}\varphi(t)\,dt\le\Bigl(\int g^2\varphi\Bigr)^{1/2}\Bigl(\int e^{2\sigma t-\sigma^2}\varphi\Bigr)^{1/2}\le\P\{F\in E\}^{1/2}e^{\sigma^2/2}. \qquad\square$$

(This is the device of rm-A Proposition D. No identification of a Cameron–Martin space is needed.)

### 8.2 A Kac–Rice inequality for non-degenerate zeros

For a $C^1$ map $Y:\R^m\to\R^m$ and a bounded open $U$, let $N_{\rm nd}(Y;U)$ be the number of zeros $x\in U$ of $Y$ with $\det DY(x)\ne0$, and
$I_\delta(Y;U)=\lvert B_\delta\rvert^{-1}\int_U\mathbf 1\{\lvert Y(x)\rvert<\delta\}\lvert\det DY(x)\rvert\,dx$, where $B_\delta=B(0,\delta)\subset\R^m$.

**Lemma 8.2.** [proved] (a) (deterministic) $N_{\rm nd}(Y;U)\le\liminf_{k\to\infty}I_{1/k}(Y;U)$.
(b) Let $Y(x)=Y_0(x)+u(x)$ on $\R^m$, where $Y_0$ is a centred Gaussian field with $C^1$ paths and $u\in C^1$ is deterministic. Assume that for
each $x\in\bar U$ the covariance $\Gamma(x)$ of $Y_0(x)$ is non-degenerate, and write the Gaussian regression $DY_0(x)=\Lambda(x)Y_0(x)+\Xi(x)$, with
$\Lambda(x)$ deterministic and the Gaussian matrix $\Xi(x)$ independent of $Y_0(x)$. Let
$$\phi_y(x)=p_{Y_0(x)}(y-u(x))\,\E\bigl\lvert\det\bigl(\Lambda(x)(y-u(x))+\Xi(x)+Du(x)\bigr)\bigr\rvert ,$$
and assume $\sup\{\phi_y(x):x\in U,\lvert y\rvert\le1\}<\infty$. Then
$\E\liminf_kI_{1/k}(Y;U)\le\lim_{k}\E I_{1/k}(Y;U)=\int_U\phi_0(x)\,dx$.

*Proof.* (a) Let $z_1,\dots,z_k$ be distinct non-degenerate zeros in $U$. By the inverse function theorem there are pairwise disjoint open
$V_i\ni z_i$, $V_i\subset U$, such that $Y|_{V_i}$ is a $C^1$ diffeomorphism onto an open set containing $0$; for $\delta$ small $B_\delta\subset Y(V_i)$ for all
$i$, and by the change of variables formula $\int_{V_i}\mathbf 1\{\lvert Y\rvert<\delta\}\lvert\det DY\rvert=\lvert B_\delta\rvert$. So $I_\delta\ge k$ for small $\delta$.
(b) The integrand of $I_\delta$ is jointly measurable in $(x,\omega)$ (continuous in $x$, measurable in $\omega$). By Fubini and the independence of
$\Xi(x)$ and $Y_0(x)$, substituting $Y_0(x)=y-u(x)$,
$\E\bigl[\mathbf 1\{\lvert Y(x)\rvert<\delta\}\lvert\det DY(x)\rvert\bigr]=\int_{B_\delta}\phi_y(x)\,dy$. For fixed $x$, $y\mapsto\phi_y(x)$ is continuous (the density is
continuous, and $M\mapsto\E\lvert\det(M+\Xi)\rvert$ is continuous by dominated convergence, $\lvert\det\rvert$ having polynomial growth and $\Xi$
Gaussian moments), so $\lvert B_\delta\rvert^{-1}\int_{B_\delta}\phi_y(x)dy\to\phi_0(x)$; by bounded convergence on the bounded set $U$,
$\E I_\delta\to\int_U\phi_0$. Fatou's lemma gives $\E\liminf_kI_{1/k}\le\liminf_k\E I_{1/k}$. $\square$

### 8.3 Highest points of components are non-degenerate zeros, for almost every direction

For $O\in SO(m)$ write $v=Oe_1$, $w_i=Oe_i$ ($2\le i\le m$), and for $G\in C^2(\R^m)$ let
$$Y_O[G](x)=\bigl(G(x),\ \partial_{w_2}G(x),\dots,\partial_{w_m}G(x)\bigr)\in\R^m .$$
($m=1$: $SO(1)=\{1\}$ and $Y_O[G]=G$.) $dO$ is the Haar probability measure on $SO(m)$.

**Lemma 8.3.** [proved] Let $G\in C^2(\R^m)$, $U$ bounded open, and assume $\nabla G\ne0$ on $Z(G)\cap U$. Then for $dO$-almost every $O$,
$N(G;U)\le N_{\rm nd}(Y_O[G];U)$.

*Proof.* For $m=1$ every zero in $U$ is non-degenerate and is a component. Let $m\ge2$. $Z(G)\cap U$ is a $C^2$ hypersurface, second countable, so it
has countably many components, and each component $\Gamma$ of $Z(G)$ contained in $U$ is one of them (proof of Lemma 3.4), a compact connected
$C^2$ hypersurface. Its Gauss map $n=\nabla G/\lvert\nabla G\rvert:\Gamma\to\mathbb S^{m-1}$ is $C^1$ between $(m-1)$-manifolds, so by Sard's theorem
the critical values of $n$ and of $-n$ form a null set of $\mathbb S^{m-1}$; the union over the countably many $\Gamma$ is null. The image of $dO$
under $O\mapsto Oe_1$ is the normalized surface measure, so for a.e. $O$, $\pm v$ are regular values of the Gauss map of every $\Gamma$.
Fix such $O$ and $\Gamma$, and let $p\in\Gamma$ maximize $\langle v,\cdot\rangle$ on $\Gamma$. Then $T_p\Gamma\perp v$, so $n(p)=\epsilon v$, $\epsilon=\pm1$, and
$\partial_{w_i}G(p)=\epsilon\lvert\nabla G(p)\rvert\langle v,w_i\rangle=0$: $Y_O[G](p)=0$. In the orthonormal frame $(v,w_2,\dots,w_m)$ the first row of
$DY_O[G](p)$ is $(\partial_vG(p),0,\dots,0)$, so
$$\det DY_O[G](p)=\pm\,\partial_vG(p)\cdot\det\bigl(\partial_{w_i}\partial_{w_j}G(p)\bigr)_{i,j=2}^m .$$
Here $\partial_vG(p)=\epsilon\lvert\nabla G(p)\rvert\ne0$, and $Dn(p)$ on $T_p\Gamma=v^\perp=T_{\epsilon v}\mathbb S^{m-1}$ is
$(I-nn^{\mathsf T})\nabla^2G(p)/\lvert\nabla G(p)\rvert$ restricted to $v^\perp$, whose matrix in the basis $(w_i)$ is
$(\partial_{w_i}\partial_{w_j}G(p))/\lvert\nabla G(p)\rvert$; it is invertible because $\epsilon v$ is a regular value of $n$. So $p$ is a non-degenerate zero
of $Y_O[G]$ in $U$. Distinct components give distinct points. $\square$

### 8.4 The shift

**Lemma 8.4.** [proved] Assume (H$_\beta$) and $q\ge a(1+\lvert x\rvert)^{-\beta}$. Let $R'=\rho_SR\ge2$, $\Phi_R=\mathbf 1_{B(0,2R')}$, $h_R=q*\Phi_R$,
$\theta(R')=a\int_{B(0,R')}(1+\lvert z\rvert)^{-\beta}dz$. Then for $\lvert x\rvert\le R'$ (in particular on $RS$):
(i) $h_R(x)\ge\theta(R')$, and $\theta(R')\ge c_\theta R'^{m-\beta}$ ($\beta<m$), $\theta(R')\ge c_\theta\log R'$ ($\beta=m$), $c_\theta=c_\theta(a,m,\beta)>0$;
(ii) $\lvert\nabla h_R(x)\rvert+\|\nabla^2h_R(x)\|\le C_6R'^{m-1-\beta}$.
Consequently, for $H\ge1$, $h=(H/\theta(R'))h_R=q*\Phi$ with $\Phi=(H/\theta(R'))\Phi_R$ satisfies on $RS$: $h\ge H$ and
$\lvert\nabla h\rvert+\|\nabla^2h\|\le C_8H/R'$; and $\|\Phi\|^2\le C_7H^2\Psi_\beta(R)$ for $R\ge2/\rho_S$, $R\ge3$.

*Proof.* (i) $h_R(x)=\int_{B(x,2R')}q\ge\int_{B(0,R')}q$ since $q>0$ and $B(0,R')\subset B(x,2R')$. (ii) By Lemma 4.1(a),
$\partial_ih_R=(\partial_iq)*\Phi_R$, and $(\partial_iq)(x-y)=-\partial_{y_i}[q(x-y)]$, so by the divergence theorem on $B(0,2R')$
$$\partial_ih_R(x)=-\int_{\partial B(0,2R')}q(x-y)\,n_i(y)\,d\sigma(y),\qquad\partial_j\partial_ih_R(x)=-\int_{\partial B(0,2R')}(\partial_jq)(x-y)\,n_i(y)\,d\sigma(y).$$
For $\lvert x\rvert\le R'$ and $\lvert y\rvert=2R'$, $\lvert x-y\rvert\ge R'$, and $\lvert q\rvert,\lvert\partial_jq\rvert\le A(1+R')^{-\beta}$ there; the sphere has area
$\lvert\mathbb S^{m-1}\rvert(2R')^{m-1}$. The consequences: $\theta(R')^{-1}R'^{m-1-\beta}\le c_\theta^{-1}R'^{-1}$ in both cases, and
$\|\Phi\|^2=H^2\lvert B(0,1)\rvert(2R')^m/\theta(R')^2$, which is $\lesssim H^2R^{2\beta-m}$ ($\beta<m$) and $\lesssim H^2R^m/\log^2R$ ($\beta=m$). $\square$

(The positivity of $q$ is used only in (i). Any $q$ satisfying (H$_\beta$) and $\inf_{\lvert x\rvert\le L}\int_{B(x,2L)}q\ge c\Psi^\sharp_\beta(L)$ for large $L$ would
do.)

### 8.5 Proof of Theorem 3

Fix $\ell$, $\kappa>0$, $S$. Let $H\ge1+\lvert\ell\rvert$ (fixed below), $h$ and $\Phi$ as in Lemma 8.4, and $R\ge R_4(H)$ so large that
$\lvert\nabla h\rvert+\|\nabla^2h\|\le1$ on $RS$. Let $G=F+h-\ell\in C^2$.

*Regularity.* By Lemma 2.1 with $\varphi=\ell-h\in C^2$ (Lemma 4.1(a)), a.s. $\nabla G\ne0$ on $Z(G)$.

*Expectation bound.* On this event, Lemma 8.3 and Lemma 8.2(a) give $N(G;RS)\le\liminf_kI_{1/k}(Y_O[G];RS)$ for a.e. $O$, hence
$N(G;RS)\le\int_{SO(m)}\liminf_kI_{1/k}(Y_O[G];RS)\,dO$; the integrand is jointly measurable in $(O,\omega)$ ($Y_O[G](x)$ and $DY_O[G](x)$ are
continuous in $(O,x)$ and measurable in $\omega$). By Tonelli, Fatou and Lemma 8.2(b) (for each $O$),
$$\E N(G;RS)\le\int_{SO(m)}\int_{RS}\phi^{O}_0(x)\,dx\,dO .$$
Here $Y_O[G]=Y_0+u$ with the Gaussian part $Y_0(x)=(F(x),\partial_{w_2}F(x),\dots,\partial_{w_m}F(x))$, whose covariance is
$\operatorname{diag}(\|q\|^2,\Sigma_O)$ by §2.2, with $\Sigma_O=(\langle w_i,\Sigma w_j\rangle)_{i,j\ge2}\ge\lambda_{\min}(\Sigma)I$, and $u(x)=(h(x)-\ell,\partial_{w_2}h(x),\dots)$.
So
$$p_{Y_0(x)}(-u(x))\le(2\pi)^{-m/2}\bigl(\|q\|^2\lambda_{\min}(\Sigma)^{m-1}\bigr)^{-1/2}\exp\Bigl(-\frac{(h(x)-\ell)^2}{2\|q\|^2}\Bigr).$$
The entries of $DY_0(x)$ are linear combinations, with coefficients bounded by $1$, of $\partial^\alpha F(x)$, $\lvert\alpha\rvert\le2$, whose variances are
$\|\partial^\alpha q\|^2$; hence $\|\Lambda(x)\|\le C$ and $\E\lvert\det(M+\Xi(x))\rvert\le\E\|M+\Xi(x)\|^m\le C(1+\|M\|)^m$, with $C=C(q,m)$ independent of $x$,
$O$, $R$, $H$. Since $\lvert u(x)\rvert\le h(x)-\ell+1$ and $\|Du(x)\|\le\sqrt m(\lvert\nabla h\rvert+\|\nabla^2h\|)\le\sqrt m$ on $RS$, and $h-\ell\ge H-\lvert\ell\rvert\ge1$
there,
$$\phi^O_0(x)\le C_5\,\Theta(h(x)-\ell),\qquad\Theta(t)=(2+t)^m e^{-t^2/(2\|q\|^2)},\qquad C_5=C_5(q,m).$$
(The boundedness hypothesis of Lemma 8.2(b) holds for fixed $R$ because $h,\nabla h,\nabla^2h$ are bounded on $RS$.) Choose $H=H(\kappa,\ell,q)$ with
$C_5\sup_{t\ge H-\lvert\ell\rvert}\Theta(t)\le\kappa/2$. Then $\E N(G;RS)\le\frac\kappa2\operatorname{vol}(RS)$ and, by Markov's inequality,
$\P\{N(F+h-\ell;RS)<\kappa\operatorname{vol}(RS)\}\ge\frac12$.

*Shift.* Let $K=\overline{RS}$ and $\tilde N(g)=\lim_{k\to\infty}S^{1/k}_{RS}(g-\ell)$ for $g\in C(K)$, a Borel function (Lemma 3.3(b)), and
$E=\{g\in C(K):\tilde N(g)<\kappa\operatorname{vol}(RS)\}$. By Corollary 3.5 (with $\varphi=\ell$ and with $\varphi=\ell-h$), a.s.
$\tilde N(F)=N(F-\ell;RS)$ and $\tilde N(F+h)=N(F+h-\ell;RS)$. Lemma 8.1 gives
$$\P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}=\P\{F\in E\}\ge\tfrac14e^{-\|\Phi\|^2}\ge\tfrac14\exp\bigl(-C_7H^2\Psi_\beta(R)\bigr). \qquad\square$$

**Remark 8.5 (why there is no logarithm).** Proposition D of rm-A forces $F>0$ on all of $R\bar S$. The minimum of $F$ over $\asymp R^m$ unit
cells is of order $-\sqrt{\log R}$, so the shift must have height $\asymp\sqrt{\log R}$, and the cost of a shift is proportional to the square of
its height: $R^{2\beta-m}\log R$ (which is the true persistence cost, FFM26, Example 2(1)). For the lower tail at a fixed density $\kappa>0$ a shift
of bounded height $H(\kappa,\ell)$ suffices, because the shifted field has $\E N\le C_5\sup_{t\ge H-\lvert\ell\rvert}\Theta(t)\operatorname{vol}(RS)$, which is below
$\frac\kappa2\operatorname{vol}(RS)$ for a fixed $H$. The cost of a bounded-height shift over $RS$ is $\asymp\Psi_\beta(R)$.

**Remark 8.6 (excursion sets).** By Lemma 7.1, $N^+(F-\ell;RS)\le N(F-\ell;RS)$, so Theorem 3 holds verbatim for $N^+$ (and for $\{F\le\ell\}$).

---

## 9. General spectral densities (proof of Theorem 5)

Fourier convention: $\hat f(\lambda)=(2\pi)^{-m/2}\int e^{-i\lambda\cdot x}f(x)\,dx$ (unitary on $L^2$).

**9.1 Representation.** Let $p$ be as in Theorem 5 and $q=\mathcal F^{-1}[\sqrt p]$, i.e. $\hat q=\sqrt p$. Since $\sqrt p$ is even and real, $q$ is real
and even. Near $0$, $\sqrt p\le\sqrt A\lvert\lambda\rvert^{\beta-m}$ and $p\le A\lvert\lambda\rvert^{2\beta-2m}$ are integrable ($\beta-m>-m$, $2\beta-2m>-m$); at infinity
$\lvert\lambda\rvert^3\sqrt p\le\sqrt A\lvert\lambda\rvert^{-m-1/2}$ and $\lvert\lambda\rvert^6p\le A\lvert\lambda\rvert^{-2m-1}$ are integrable. So $\lambda^\alpha\sqrt p\in L^1\cap L^2$ for
$\lvert\alpha\rvert\le3$, $q\in C^3$ with $\partial^\alpha q=\mathcal F^{-1}[(i\lambda)^\alpha\sqrt p]\in L^2$: (W1$_m$); and $q\not\equiv0$: (W3). For real
$\Phi\in L^2$, Parseval gives $(q*\Phi)(x)=\langle q(x-\cdot),\Phi\rangle=\int e^{i\lambda\cdot x}\sqrt{p(\lambda)}\,\hat\Phi(\lambda)\,d\lambda$ (absolutely convergent),
and with $\Phi=q(-\cdot)$: $\E(q*W)(x)(q*W)(0)=\int e^{i\lambda\cdot x}p(\lambda)d\lambda$. So $F$ has the finite-dimensional laws of $q*W$; we use its
$C^2$ version (§2.1), which has the law of $q*W$ on $C(\R^m)$, and Theorem 1(a) and the first assertions of Theorem 2 hold for $F$.

**Lemma 9.1 (spectral tile-sum bound).** [proved] Under the upper bounds of Theorem 5, fix $T>0$. There are $C_1',C_2'$ such that for
$R\ge2$ and every real $\Phi\in L^2$, $q*\Phi=g_{\rm low}+g_{\rm mid}$ with
(i) $\sup\lvert g_{\rm low}\rvert\le C_1'R^{m/2-\beta}\|\Phi\|$ and (ii) $\sum_{j\in\Z^m}\sup_{\bar Q_j}\lvert g_{\rm mid}\rvert^2\le C_2'R^{2(m-\beta)}\|\Phi\|^2$.

*Proof.* For a symmetric Borel set $E$ let $g_E(x)=\int_Ee^{i\lambda\cdot x}\sqrt p\,\hat\Phi\,d\lambda$ (real). Partition $\R^m$ into $E_{\rm low}=\{\lvert\lambda\rvert<1/R\}$,
$A_k=\{2^{-k-1}\le\lvert\lambda\rvert<2^{-k}\}\setminus E_{\rm low}$ for $0\le k\le k_R:=\lceil\log_2R\rceil$, and $B_k=\{2^k\le\lvert\lambda\rvert<2^{k+1}\}$ for $k\ge0$. Since
$\int\sqrt p\lvert\hat\Phi\rvert\le\|\sqrt p\|\|\Phi\|<\infty$, $q*\Phi=g_{\rm low}+g_{\rm mid}$ with $g_{\rm low}=g_{E_{\rm low}}$ and $g_{\rm mid}=\sum_kg_{A_k}+\sum_kg_{B_k}$
(absolutely and uniformly convergent).
(i) Cauchy–Schwarz: $\sup\lvert g_{\rm low}\rvert\le(\int_{\lvert\lambda\rvert<1/R}p)^{1/2}\|\Phi\|\le(A\lvert\mathbb S^{m-1}\rvert/(2\beta-m))^{1/2}R^{m/2-\beta}\|\Phi\|$.
(ii) *Band-limited pieces.* Fix $\vartheta\in C_c^\infty(\R^m)$ with $\vartheta=1$ on $B(0,1)$, let $\chi=\mathcal F^{-1}[(2\pi)^{-m/2}\vartheta]$ (a Schwartz
function) and $\chi_\sigma(x)=\sigma^m\chi(\sigma x)$. If $\hat g$ vanishes outside $B(0,\sigma)$ and $g\in L^2$, then $g=g*\chi_\sigma$. Lemma 5.1 with
$\kappa=\chi_\sigma$, $\kappa^\sharp(z)=\sup_{\lvert w-z\rvert\le2\rho_T}\lvert\chi_\sigma(w)\rvert$ (continuous; after the substitution $z\mapsto z/\sigma$ and
$\lvert\chi(w)\rvert\le C(1+\lvert w\rvert)^{-m-1}$, $\|\kappa^\sharp\|_1\le C_\chi(1+\sigma T)^m$) gives
$$\sum_j\sup_{\bar Q_j}\lvert g\rvert^2\le C_\chi^2T^{-m}(1+\sigma T)^{2m}\|g\|^2 .$$
$g_{A_k}$ has spectrum in $B(0,1)$ and $\|g_{A_k}\|^2=(2\pi)^m\int_{A_k}p\lvert\hat\Phi\rvert^2\le(2\pi)^mA\,2^{(k+1)(2m-2\beta)}\|\Phi\|^2$. $g_{B_k}$ has spectrum in
$B(0,2^{k+1})$ and $\|g_{B_k}\|^2\le(2\pi)^mA\,2^{-k(2m+7)}\|\Phi\|^2$. Since $\sup_{\bar Q_j}\lvert\sum_ig_i\rvert\le\sum_i\sup_{\bar Q_j}\lvert g_i\rvert$, Minkowski's
inequality in $\ell^2(\Z^m)$ gives
$$\Bigl(\sum_j\sup_{\bar Q_j}\lvert g_{\rm mid}\rvert^2\Bigr)^{1/2}\le C(T)\Bigl(\sum_{k=0}^{k_R}2^{(k+1)(m-\beta)}+\sum_{k\ge0}2^{(k+1)m}2^{-k(m+7/2)}\Bigr)\|\Phi\|\le C_2'^{1/2}R^{m-\beta}\|\Phi\|,$$
using $m-\beta>0$ and $2^{k_R}\le2R$. $\square$

**Proof of Theorem 5 (upper bound).** §6 verbatim (and §7 for $N^+$), with Lemma 9.1 in place of Lemma 5.2 in Step 5: $g_{\rm low}$ plays the
role of $q_{\rm far}*\Phi$ and $g_{\rm mid}$ that of $q_{\rm near}*\Phi$, with $L=R$ and $\Psi^\sharp_\beta(R)=R^{m-\beta}$. $\square$

**Lemma 9.2 (spectral bump).** [proved] Assume moreover $p\ge a\lvert\lambda\rvert^{2\beta-2m}$ on $0<\lvert\lambda\rvert\le\lambda_0$. For $R$ with
$\epsilon:=1/(4\rho_SR)\le\min(\lambda_0,1)$ let $B'=B(0,\epsilon)$, $\rho(B')=\int_{B'}p$, $\hat\Phi_*=\sqrt p\,\mathbf 1_{B'}/\rho(B')$ (so $\Phi_*$ is real),
$h_*=q*\Phi_*$. Then $h_*(x)=\rho(B')^{-1}\int_{B'}\cos(\lambda\cdot x)p(\lambda)d\lambda$, $\|\Phi_*\|^2=1/\rho(B')\le C R^{2\beta-m}$, and on $RS$:
$h_*\ge\cos\frac14>0.96$, $\lvert\nabla h_*\rvert\le\epsilon$, $\|\nabla^2h_*\|\le\epsilon^2$; $h_*\in C^\infty$.

*Proof.* The formula for $q*\Phi$ in 9.1 and evenness of $p$. For $x\in RS$ and $\lambda\in B'$, $\lvert\lambda\cdot x\rvert\le\epsilon\rho_SR=\frac14$. Differentiation
under the integral (compact spectrum). $\rho(B')\ge a\lvert\mathbb S^{m-1}\rvert\epsilon^{2\beta-m}/(2\beta-m)$. $\square$

**Proof of Theorem 5 (lower bound).** §8.5 verbatim with $h=(H/0.96)h_*$ and $\Phi=(H/0.96)\Phi_*$ in place of Lemma 8.4: $h\ge H$ and
$\lvert\nabla h\rvert+\|\nabla^2h\|\le2H\epsilon\le1$ on $RS$ for large $R$, $h\in C^2$, and $\|\Phi\|^2\le CH^2R^{2\beta-m}$. (§8.5 uses only these properties of $h$,
the representation $F=q*W$ with (W1$_m$), and $h=q*\Phi$.) $\square$

**Remarks 9.3.** (a) For $q_\beta$, $\frac m2<\beta<m$, $\hat q_\beta(\lambda)\asymp\lvert\lambda\rvert^{\beta-m}$ near $0$ and decays exponentially, so Theorem 5
contains the examples of Theorem 3 (but Theorem 3 is proved without Fourier analysis). (b) For $\beta=m$ ($\hat q_m^2\asymp\log^2(1/\lvert\lambda\rvert)$
near $0$) the dyadic route of Lemma 9.1 loses powers of $\log R$ (Minkowski over $\asymp\log R$ annuli), which is why Theorem 1 is proved in
physical space, where Lemma 5.2 is sharp (Remark 5.3(b)). (c) Only $\int_{\lvert\lambda\rvert<\epsilon}p\lesssim\epsilon^{2\beta-m}$ and the dyadic bounds
$\sup_{A_k}p\lesssim2^{k(2m-2\beta)}$ are used in the upper bound; only $\int_{\lvert\lambda\rvert<\epsilon}p\gtrsim\epsilon^{2\beta-m}$ in the lower bound. Thus for
$p$ comparable to $\lvert\lambda\rvert^{2\beta-2m}$ near the origin the speed is governed by the mass $\rho(B(0,1/R))\asymp R^{m-2\beta}$ of the
spectral measure near $0$: speed $\asymp1/\rho(B(0,1/R))$. Under doubling this is the order of the capacity $\operatorname{cap}_f(B(R))$ of FFM26
(their persistence cost is $\asymp\operatorname{cap}_f(B(R))\log R$): the lower tail costs the capacity, without its logarithm.

---

## 10. The speed, and the exact gap

*Proof of Corollary 4.* Apply Theorem 1(b) and Theorem 3 with the same $\kappa\in(0,\nu(\ell))$. $\square$

**The gap left by Theorem 1 and Proposition D alone** (as the brief asks). Take $q=q_\beta$, $m\ge2$, $\ell=0$ (Proposition D of rm-A is stated
in this setting) and $0<\kappa<\nu(0)$. Since $\{N=0\}\subset\{N<\kappa\operatorname{vol}(RS)\}$:
$$\tfrac14e^{-CR^{2\beta-m}\log R}\le\P\{N_S(R;F)<\kappa\operatorname{vol}(RS)\}\le\tfrac12e^{-cR^{2\beta-m}}\quad(\tfrac m2<\beta<m),\qquad
\tfrac14e^{-CR^m/\log R}\le\P\{\cdots\}\le\tfrac12e^{-cR^m/\log^2R}\quad(\beta=m).$$
The gap is exactly one factor $\log R$ in the exponent, in both cases. **Theorem 3 closes it**: the speed is $R^{2\beta-m}$, resp. $R^m/\log^2R$,
at every level and for every $\kappa\in(0,\nu(\ell))$ (Corollary 4). For $\beta<m$ the logarithm of Proposition D is the true cost of the
persistence event (FFM26, Example 2(1)), not of the lower tail. For $\beta=m$ (spectral mass $\mu[B(\delta)]\asymp\delta^m\log^2(1/\delta)$, the
"marginal singularity" of FFM26) it is probably not even sharp for persistence: FFM26 ask (a question, not a theorem; their (e:alphad) with
exponent $2$) whether the persistence cost is $\asymp R^m\log\log R/\log^2R$.

**The event $\{N=0\}$.** For $q$ as in Theorem 3 (any $\ell$):
$$R^{2\beta-m}\lesssim-\log\P\{N_S(R;F-\ell)=0\}\lesssim R^{2\beta-m}\log R\quad(\beta<m),\qquad R^m/\log^2R\lesssim-\log\P\{N_S(R;F-\ell)=0\}\lesssim R^m/\log R\quad(\beta=m).$$
The left inequalities are Theorem 1; the right ones are Proposition 10.2 below, applied to $\{F>\ell\text{ on }R\bar S\}\subset\{N_S(R;F-\ell)=0\}$
(for $q_\beta$ and $\ell=0$ this is Proposition D of rm-A; for $\beta<m$ the persistence order $R^{2\beta-m}\log R$ is exact by FFM26, Example 2(1),
whose hypothesis $k(y)\sim c\lvert y\rvert^{-(2\beta-m)}$ holds for $q_\beta$). Which side is the truth for $\{N=0\}$ is open. [Not claimed either way.]

**Proposition 10.2 (persistence, every level).** [proved] For $q$ as in Theorem 3 and every $\ell$ there are $C,R_0$ with
$\P\{F>\ell\text{ on }R\bar S\}\ge\frac14\exp(-C\Psi_\beta(R)\log R)$ for $R\ge R_0$.

*Proof.* Cover $R\bar S$ by $n\le C(1+R)^m$ closed unit cubes $Q_i$. By Morrey (as in Lemma 4.1(c), with $F$ in place of $F_n^\perp$) and stationarity,
$\E\sup_{Q_i}\lvert F\rvert\le C_9$. Borell–TIS (Borell 1975; Tsirelson–Ibragimov–Sudakov 1976: *for a centred Gaussian process with a.s. bounded
continuous paths on a compact set, $\P\{\sup X>\E\sup X+u\}\le e^{-u^2/(2\sigma^2)}$, $\sigma^2=\sup\operatorname{Var}X$*), applied to $\pm F$ on each $Q_i$, gives
$\P\{\sup_{R\bar S}\lvert F\rvert>C_9+t\}\le2ne^{-t^2/(2\|q\|^2)}\le\frac12$ for $t=\|q\|\sqrt{2\log(4n)}$. Let $H=C_9+t+\lvert\ell\rvert+1\asymp\sqrt{\log R}$ and $h,\Phi$
as in Lemma 8.4 ($h\ge H$ on $R\bar S\subset\bar B(0,R')$). Then $\P\{F+h>\ell\text{ on }R\bar S\}\ge\frac12$; the set $E=\{g\in C(R\bar S):\min(g-\ell)>0\}$ is open,
and Lemma 8.1 gives $\P\{F\in E\}\ge\frac14e^{-\|\Phi\|^2}\ge\frac14\exp(-C_7H^2\Psi_\beta(R))$. $\square$

**Interpretation.** Write $\alpha=2\beta-m\in(0,m)$, the decay exponent of the covariance $k(y)\asymp\lvert y\rvert^{-\alpha}$ of $q_\beta*W$. The lower-tail
speed is $R^\alpha$, the order of the capacity $\operatorname{cap}_f(B(0,R))=\min\{\|h\|_H^2:h\ge1\text{ on }B(0,R)\}$ of FFM26 ($H$ the reproducing-kernel
space of $F$; FFM26 note that under their doubling condition $\operatorname{cap}(B(T))\asymp1/\mu[B(1/T)]$), while the persistence cost is
$\sim c\operatorname{cap}\cdot\log R$ (FFM26, Theorem 1, under its hypotheses). The
upper bound is dimensionally what one gets from a single Gaussian coordinate: a shift of size $O(1)$ over $RS$ costs $\asymp R^\alpha$, and
isoperimetry says nothing cheaper can reduce the count by a fixed density. At $\ell=0$, $N(F;U)$ is an even functional of $F$ ($Z(-F)=Z(F)$), so
its first Wiener chaos vanishes and the linear-statistics heuristic "$\operatorname{Var}N\asymp R^{2m-\alpha}$" does not apply; Theorem 3 nevertheless gives
speed $R^\alpha$ at $\ell=0$: the lower tail is not governed by the variance.

**Remark 10.1 (nodal lower concentration in the sense of BMW19).** Beliaev–Muirhead–Wigman (arXiv:1901.09000, Definition 1.4) call
*nodal lower concentration* the property $\P\{\mathcal N(F;R)/\operatorname{vol}B(R)<c_{NS}-\epsilon\}=o(R^{-d})$ for every $\epsilon>0$, where
$\mathcal N(F;R)$ counts the nodal domains (components of $\R^m\setminus Z(F)$) lying in $B(R)$; as recalled in rm-A Remark 8.5, they note it holds
for covariances at most $\lvert x\rvert^{-3d-\delta}$. [conditional on rm-A Remark 8.5(a), which passed rm-A's hostile audit but was not recorded
on the sheet; not re-proved here] For every $q$ with (H$_\beta$), $m\ge2$, it holds with $c_{NS}$ replaced by $\nu(0)$, and with the bound
$\frac12e^{-c\Psi_\beta(R)}$: the argument of rm-A Remark 8.5(a) (a.s. $\mathcal N(F;R)=N(R;F)$ via outer boundaries, NS16 §5.8 and NS16
Lemma 6(ii); it uses only (W1$_m$), (W3), not (W2$_m$)) reduces it to Theorem 1 with $S=B(0,1)$ and $\ell=0$. (BMW19 define $c_{NS}$ under their axioms, which include a spectral moment of order $p>6$; this holds,
and then $c_{NS}=\nu(0)$, if moreover $\partial^\alpha q\in L^2$ for $\lvert\alpha\rvert\le4$, as in rm-A Remark 8.5(b).)

**For general $q$ in (H$_\beta$)** (no positivity) only the upper bound is claimed, and the probability may be much smaller: (H$_\beta$) is only an
upper bound on $q$, and it contains short-range kernels, for instance Gaussian kernels, or the sign-changing $q=\partial_1q_\beta$ with
$m-1<\beta\le m$ (all derivatives $O(\lvert x\rvert^{-\beta-1})$, $\beta+1>m$), for which item (11) gives the bound $2e^{-c\operatorname{vol}(RS)}$. The proof of
Theorem 3 needs only $\inf_{\lvert x\rvert\le L}\int_{B(x,2L)}q\gtrsim\Psi^\sharp_\beta(L)$ (Lemma 8.4), and Theorem 5 replaces positivity by
$p\gtrsim\lvert\lambda\rvert^{2\beta-2m}$ near $0$.

---

## 11. Literature

**Verdict: NEW AS FAR AS WE CAN TELL.** No lower-tail bound at any speed (exponential, stretched-exponential or better than polynomial)
for the number of nodal or excursion components of a stationary Gaussian field with non-integrable covariance was found in print, and no
statement identifying the speed $R^\alpha$ for covariance $\asymp\lvert x\rvert^{-\alpha}$, $0<\alpha<m$. The tools (Gaussian isoperimetry, a
one-dimensional Cameron–Martin shift, Kac–Rice) are classical; the witness device is that of the earlier items of the sheet.

**What the closest sources give** (sources read in `/tmp`):
- BMR20, Corollary 1.6 ("Lower concentration for topological counts"): for a super-additive topological count with a law of large numbers and
  covariance $\kappa(x)\le c\lvert x\rvert^{-\alpha}$, $\P[N(sB)/(s^d\operatorname{Vol}B)\le c_N-\epsilon]\le c_4s^{2d-\alpha+\delta}$, which is non-trivial only for
  $\alpha>2d$; for $\kappa=O(e^{-\beta\lvert x\rvert^\alpha})$ the speed $s^{d\alpha/(d+\alpha)}$. For our fields $\alpha=2\beta-m\le m<2m$: void.
- RV19 (Rivera–Vanneuville, quasi-independence for nodal lines): the planar version of the same mechanism (recalled in McA26 §1 as
  $O(R^{2d-\beta+\delta})$): void for non-integrable covariances.
- McA26 (McAuley, arXiv:2601.04002v2), Theorem "Centred moment bounds" and Corollary "Superpolynomial concentration": polynomial moment
  bounds need covariance decay $\lvert x\rvert^{-\beta}$ with $\beta>(n+1)d$ or more, and the super-polynomial bound needs decay faster than every
  power: not applicable.
- FFM26 (Feldheim–Feldheim–Muirhead, arXiv:2605.20587): log-asymptotics of the *persistence* probability for spectral singularity of order
  $\alpha\in[0,d)$, $\theta(T)\sim m(d-\alpha)\operatorname{cap}_f(B(T))\log T$; Example 2(1): $\theta(T)\sim cT^\alpha\log T$ when $K(x)\sim\gamma^{-1}\lvert x\rvert^{-\alpha}$.
  Persistence only; no component counts. (Our §10 uses it only for the event $\{N=0\}$.)
- McAuley–Muirhead (arXiv:2501.14707): CLT for the number of sign and level-set clusters of the lattice Gaussian free field, $d\ge3$ (a
  long-range field, $\alpha=d-2$), with Berry cancellation for sign clusters. Fluctuations, not large deviations.
- Muirhead–Severo (arXiv:2206.10723, 2206.10724): percolation of strongly correlated Gaussian fields (connection probabilities, sharpness).
  No component counts.
- Sznitman (arXiv:1802.05255) and related works on the lattice GFF: large deviations at the capacity speed $R^{d-2}$ for "macroscopic holes" in
  supercritical level-set percolation. A different event (consistent with speed = capacity order), no component counts.
- NS16 (law of large numbers; it needs only ergodicity, so it covers $q_\beta*W$, but gives no rate), NS09 (spherical harmonics), BMW19
  (Beliaev–Muirhead–Wigman, arXiv:1901.09000: mean conservation of nodal volume and connectivity measures, i.e. first moments) and the other
  items of the N095 bibliography: none treats the lower tail for non-integrable covariances. rm-A §12 lists further sources checked in the previous pass (Muirhead–Wigman 2406.09659,
  Beliaev–Hegde 2606.15630 and 2602.20434, Gass–Peccati 2512.17524, Cheng–Liu–Shao–Xu 2610.37240), none of which gives such a bound.

**Searches done** (arXiv API, abstracts, newest first, up to 40 hits each, on Mon Dec 21 2026; hit counts in parentheses; all hits listed were
inspected by title, and the relevant ones by abstract):
`abs:"long-range" AND abs:nodal` (40, all condensed-matter or engineering); `abs:"long range" AND abs:nodal AND abs:concentration` (2, physics);
`abs:"long-range" AND abs:"Gaussian field" AND abs:"lower tail"` (0); `abs:"long-range" AND abs:"Gaussian field" AND abs:"large deviation"` (0);
`abs:"non-integrable" AND abs:"Gaussian field"` (1, sojourn functionals of $\chi^2$ fields); `abs:"nodal components" AND abs:"long-range"` (1, physics);
`abs:"number of nodal domains" AND abs:deviation` (1, Pleijel); `abs:"strongly correlated" AND abs:"Gaussian field" AND abs:nodal` (1, Muirhead–Severo II);
`abs:"lower concentration" AND abs:Gaussian` (4: BMR20, RV19, two unrelated); `abs:"Cameron-Martin" AND abs:nodal` (0);
`abs:isoperimetric AND abs:nodal AND abs:Gaussian` (1, unrelated); `abs:"level set" AND abs:"long-range correlations" AND abs:Gaussian` (4, random walks
on correlated percolation); `abs:persistence AND abs:"spectral singularity"` (4: FFM26, three physics); `abs:"excursion sets" AND abs:"long-range"` (2:
chemical distance; long-range correlated surfaces, physics); `abs:"Nazarov-Sodin" AND abs:"lower tail"` (0); `abs:nodal AND abs:"exponential concentration"` (4:
nodal counts of Laplace eigenfunctions, Pleijel-type, arithmetic waves, spherical harmonics); `abs:nodal AND abs:"lower tail"` (0);
`abs:"nodal components" AND abs:"large deviation"` (0); `abs:excursion AND abs:"large deviations" AND abs:components AND abs:Gaussian` (2: Sznitman
1802.05255; paths in high excursion sets); `abs:"fractional Gaussian field" AND abs:"level set"` (0); `abs:nodal AND abs:"strongly correlated"` (40,
physics except Muirhead–Severo II); `abs:"number of clusters" AND abs:"Gaussian free field"` (0); `abs:"number of components" AND abs:Gaussian AND
abs:concentration` (10, unrelated except a random-topology paper); `abs:"Betti numbers" AND abs:"long-range" AND abs:Gaussian` (0);
`abs:"lower deviation" AND abs:nodal` (0); `au:Muirhead AND abs:deviation` (3: Muirhead–Severo I, two astronomy); `au:Muirhead AND abs:"long-range"` (0);
`au:Rivera AND abs:"large deviation"` (1, unrelated); `au:Beliaev AND abs:concentration` (1, BMR20); `au:Wigman AND abs:"lower tail"` (0);
`au:McAuley AND abs:Gaussian` (13: McA26, McAuley–Muirhead 2501.14707, CLTs for excursion components, unrelated); `abs:"white noise" AND abs:nodal AND
abs:tail` (0). The sources of BMR20 (1811.08169v3) and McA26 (2601.04002v2) and FFM26 (2605.20587) were read for the exact statements quoted.

---

## 12. Steps an auditor should attack hardest

1. **The isoperimetric transfer (§4, §6 Steps 3–7).** The order of quantifiers ($T,M,\mu,s$, then $R$, then $n\to\infty$ at fixed $R$); the three
   thresholds ($2\mu$-witnesses of $F$, $\mu$-witnesses of $F_n$, perturbations $\le\mu/2+\mu/2$); openness of $A_n$ (lower semicontinuity of
   $\Sigma^\mu$, Lemma 3.3(b)); the inclusion of Step 6, in particular that $F=f_x+q*\Phi_y+F^\perp_n$ *exactly* when $\xi_{\le n}=x+y$; and the use of
   Lemma 4.1(c) (Morrey, $p=2m$, and $P_n\to I$ strongly) to discard $F_n^\perp$. The claim is that this avoids any identification of the
   Cameron–Martin space of $F|_K$; check that no step silently uses one.
2. **Lemma 5.2, the only place where decay enters.** The majorant condition of Lemma 5.1 ($\lvert w-z\rvert\le2\rho_T$, not $\rho_T$); the averaging
   step $\sup_{\bar Q_j}\lvert\kappa*f\rvert\le T^{-m}\int_{Q_j}\kappa^\sharp*\lvert f\rvert$; the polar-coordinate bound, including the $\log(1+L)$ for $\beta=m$;
   and Step 5's bookkeeping ($b\asymp R^m$ versus $\lvert\mathrm{Bad}\rvert\lesssim s^2\Psi^\sharp_\beta(R)^2\Psi_\beta(R)\asymp s^2R^m$).
3. **Witness lemmas (§3).** Persistence (a component of $Z(g+h)$ *contained* in $V$), lower semicontinuity, finiteness, and above all recovery
   (Lemma 3.4): that a component of $Z(g)$ (resp. of $\{g\ge0\}$) contained in $U$ is open in $Z(g)\cap U$ (resp. $\{g\ge0\}\cap U$), the
   positive-distance argument, and the existence of a point with $g>0$ in each excursion component.
4. **Theorem 1(a).** For $m\ge2$ it rests on rm-A Theorem C(a) "using only (W1$_m$), (W3)": check that rm-A Propositions 8.1–8.2 and Lemma 6.1 use
   no decay (I re-read them; they do not). For $m=1$: the Kac–Rice inequality and the non-degeneracy of $(F(0),F(1))$ via $k\in C_0$.
5. **Theorem 3.** (i) Lemma 8.3: the Gauss map is $C^1$ because $G\in C^2$; Sard for $C^1$ maps between manifolds of equal dimension; the
   determinant factorization and the identification of $Dn(p)$ with the Hessian block; "a.e. $O$" for countably many components at once.
   (ii) Lemma 8.2: the area-formula inequality (only non-degenerate zeros are counted, so no Bulinskaya for $Y_O$, which would need third
   derivatives of $F$); the regression and the continuity in $y$; bounded convergence for fixed $R$; Tonelli/Fatou over $SO(m)\times\Omega$ and
   joint measurability. (iii) Lemma 2.1 with $\varphi=\ell-h$. (iv) Lemma 8.1 applied to the Borel set $E$ defined through
   $\tilde N=\lim_kS^{1/k}_{RS}$, and the a.s. identities $\tilde N(F)=N(F-\ell;RS)$, $\tilde N(F+h)=N(F+h-\ell;RS)$. (v) Lemma 8.4: the
   divergence-theorem formulas and the distance $\ge R'$ from $RS$ to $\partial B(0,2R')$; positivity of $q$ is used only for $h\ge H$.
6. **The claim of no logarithmic gap (Corollary 4).** It is a two-sided statement only for kernels with $q\ge a(1+\lvert x\rvert)^{-\beta}$ (or spectral
   lower bounds, Theorem 5); for general $q$ in (H$_\beta$) only the upper bound is claimed. The event $\{N=0\}$ is *not* resolved (§10);
   Proposition 10.2 (Borell–TIS over $\asymp R^m$ unit cubes plus a shift of height $\asymp\sqrt{\log R}$) only bounds it from below.
7. **Theorem 2.** Positivity of $\nu^+(\ell)$ at every level (the sign choice $\lambda>(\lvert\ell\rvert+1)/\min(a_0,\lvert b_0\rvert)$, differing from rm-A's
   choice for $\ell<0$), and Lemma 7.1.
8. **Theorem 5.** Fourier normalizations ($(q*\Phi)(x)=\int e^{i\lambda\cdot x}\sqrt p\,\hat\Phi$), the reproducing identity $g=g*\chi_\sigma$, the
   bound $\|\kappa^\sharp\|_1\lesssim(1+\sigma T)^m$, the dyadic sums, and the decay $p\le A\lvert\lambda\rvert^{-2m-7}$ used for (W1$_m$) and for the high
   frequencies.

---

## 13. Proposed text for the N095 sheet

*New item, after (15) (number left as (N)):*

```latex
\item[(N)] \emph{Long-range fields: the speed of the lower tail.} Let $m\ge1$, let $W$ be white noise on $\R^m$ and $F=q*W$, where
$q\in C^3(\R^m)$ is real, $q\not\equiv0$, and $|\partial^\alpha q(x)|\le A(1+|x|)^{-\beta}$ for all $x$ and $|\alpha|\le3$, for some $A<\infty$
and $\frac m2<\beta\le m$; so (W1$_m$) and (W3) of (11) hold, but neither $q$ nor the covariance of $F$ need be integrable. Define $S$,
$N_S(R;F-\ell)$ and $\nu(\ell)$ as in (11) (also for $m=1$); then $\nu(\ell)=\lim_{t\to\infty}t^{-m}\E N(F-\ell;(-\frac t2,\frac t2)^m)$ exists, equals the supremum
over $t$, and $0<\nu(\ell)<\infty$. Put $\Psi_\beta(R)=R^{2\beta-m}$ for $\beta<m$ and $\Psi_m(R)=R^m/\log^2R$. For every $\ell\in\R$ and every
$\kappa<\nu(\ell)$ there are $c>0$ and $R_0<\infty$ (depending on $\kappa,\ell,q,S$) with
\[
\P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\le\tfrac12e^{-c\Psi_\beta(R)}\qquad(R\ge R_0),
\]
and the same holds for the number of components of $\{F\ge\ell\}$ contained in $RS$, with its own constant $\nu^+(\ell)\in(0,\nu(\ell)]$ in place
of $\nu(\ell)$. If moreover $q(x)\ge a(1+|x|)^{-\beta}$ for some $a>0$ (for example $q=(1+|x|^2)^{-\beta/2}$), then for every $\ell$ and every
$\kappa>0$ there are $C,R_0<\infty$ with $\P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\ge\frac14e^{-C\Psi_\beta(R)}$ for $R\ge R_0$. Hence for these
kernels and $0<\kappa<\nu(\ell)$ the lower tail has speed exactly $R^{2\beta-m}$ ($\frac m2<\beta<m$; $2\beta-m$ is the decay exponent of the
covariance) and $R^m/\log^2R$ ($\beta=m$), at every level. The same two-sided statement, with speed $R^{2\beta-m}$, holds for every stationary
Gaussian field whose spectral density $p$ satisfies $p(\lambda)\le A|\lambda|^{2\beta-2m}$ for $0<|\lambda|\le1$, $p(\lambda)\ge a|\lambda|^{2\beta-2m}$
near $0$, and $p(\lambda)\le A|\lambda|^{-2m-7}$ for $|\lambda|\ge1$ ($\frac m2<\beta<m$; the upper bound needs only the two upper bounds on $p$).
```

*Credits paragraph (after the one for (11)):*

```latex
(N) is new as far as we can tell: for covariances $O(|x|^{-\alpha})$ the earlier lower-tail bounds are polynomial of order $R^{2m-\alpha+\delta}$
\cite[Corollary~1.6]{BMR20}, \cite{RV19}, void for $\alpha\le2m$, and \cite{McA26} needs fast covariance decay. The upper bound applies
Gaussian isoperimetry to the coordinates of the white noise in an orthonormal basis, with witnesses of nodal components on unit tiles;
no decay of correlations is used (the mean per tile comes from stationarity), and the decay of $q$ enters only through
$\|q\mathbf 1_{\{|x|>R\}}\|_2\lesssim R^{m/2-\beta}$ and $\sum_{\text{unit cubes }Q}\sup_Q|(q\mathbf 1_{\{|x|\le R\}})*\Phi|^2\lesssim R^{2(m-\beta)}\|\Phi\|_2^2$
($\log^2R$ for $\beta=m$), which is sharp. The lower bound is a Cameron--Martin shift of bounded height on $RS$, costing $\asymp\Psi_\beta(R)$,
followed by a Kac--Rice bound for the shifted field. For $\frac m2<\beta<m$ the persistence event $\{F>\ell\text{ on }RS\}$ costs one more
factor $\log R$ \cite[Example~2]{FFM26}: the logarithm in the sharpness statement of (11) belongs to persistence, not to the lower tail.
```

*Optional sentence for the credits, only if the audit also verifies the bijection of rm-A Remark 8.5(a) (R10.1 above):*

```latex
For $m\ge2$ and $\ell=0$, (N) gives in particular the nodal lower concentration property of \cite{BMW19}, with $c_{NS}$ replaced by $\nu(0)$,
with a stretched-exponential bound, for fields whose covariance is not integrable.
```

*In "Still open", replace the clause beginning "the lower tail for long-range fields" by:*

```latex
for long-range fields, the speed of the lower tail for kernels as in (N) without the lower bound $q\ge a(1+|x|)^{-\beta}$ and whose spectral
density is not comparable to $|\lambda|^{2\beta-2m}$ near $0$ (by (N) it is at least $\Psi_\beta(R)$; it is $R^m$ for the Bargmann--Fock
kernel, which satisfies the hypotheses of (N), by (11)), and
the order of $-\log\P\{N_S(R;F)=0\}$, which for $(1+|x|^2)^{-\beta/2}$ lies between $R^{2\beta-m}$ and $R^{2\beta-m}\log R$ ($\frac m2<\beta<m$),
resp. between $R^m/\log^2R$ and $R^m/\log R$ ($\beta=m$), by (N) and (11);
```

*Audit record line:* `item (N): \texttt{targets/longrange-lower-tail/AUDIT.md}`.

---

## 14. Numerics (sanity check only)

`code_A/tilesum.py` (numpy, `nice -n 10`, 2 threads, a few seconds; output `code_A/tilesum_output.txt`, about 1 kB) computes, for
$q_\beta$, $q_{\rm near}=q_\beta\mathbf 1_{B(0,L)}$, $\Phi_L=\mathbf 1_{B(0,L)}$ and unit tiles, the ratio
$\sum_j\sup_{\bar Q_j}\lvert q_{\rm near}*\Phi_L\rvert^2/(\|\Phi_L\|^2I(L)^2)$, $I(L)=\int_{B(0,L)}q_\beta\asymp\Psi^\sharp_\beta(L)$. [numerical] It stays in
$[0.76,0.90]$ for $m=1$, $\beta\in\{0.6,0.75,0.9,1\}$, $L\in[10,3000]$, and in $[0.60,0.80]$ for $m=2$, $\beta\in\{1.25,1.5,1.75,2\}$, $L\in[8,100]$:
consistent with Lemma 5.2(ii) and its sharpness (Remark 5.3(b)), including the $\log^2$ at $\beta=m$. (Normalized by $\Psi^\sharp_\beta(L)^2$
instead of $I(L)^2$ the ratio still drifts upward for $\beta$ near $m$ because $I(L)\approx\lvert\mathbb S^{m-1}\rvert((1+L)^{m-\beta}-1)/(m-\beta)$ is far
from its power-law asymptotics at these $L$.) No probabilistic simulation was attempted: lower-tail events at speed $R^{2\beta-m}$ are out of reach
of Monte Carlo at any useful $R$.

---

## 15. References

- [NS16] F. Nazarov, M. Sodin, Asymptotic laws for the spatial distribution and the number of connected components of zero sets of
  Gaussian random functions, J. Math. Phys. Anal. Geom. 12 (2016), 205–278; arXiv:1507.02017. (Lemma 11; Appendix C.1.)
- [NS09] F. Nazarov, M. Sodin, On the number of nodal domains of random spherical harmonics, Amer. J. Math. 131 (2009); arXiv:0706.2409.
- [RV19] A. Rivera, H. Vanneuville, Quasi-independence for nodal lines, Ann. Inst. Henri Poincaré Probab. Stat. (2019); arXiv:1711.05009.
- [BMR20] D. Beliaev, S. Muirhead, A. Rivera, A covariance formula for topological events of smooth Gaussian fields, Ann. Probab. 48
  (2020); arXiv:1811.08169. (Corollary 1.6.)
- [BMW19] D. Beliaev, S. Muirhead, I. Wigman, Mean conservation of nodal volume and connectivity measures for Gaussian ensembles,
  arXiv:1901.09000.
- [McA26] M. McAuley, Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association, arXiv:2601.04002v2.
- [MM25] M. McAuley, S. Muirhead, Limit theorems for the number of sign and level-set clusters of the Gaussian free field,
  arXiv:2501.14707.
- [FFM26] N. Feldheim, O. Feldheim, S. Muirhead, Persistence and entropic repulsion of stationary Gaussian fields with spectral
  singularity at the origin, arXiv:2605.20587. (Theorem 1; Example 2(1).)
- [MS22] S. Muirhead, F. Severo, Percolation of strongly correlated Gaussian fields I, II, arXiv:2206.10723, 2206.10724.
- [Szn18] A.-S. Sznitman, On macroscopic holes in some supercritical strongly dependent percolation models, arXiv:1802.05255.
- [ST74] V. N. Sudakov, B. S. Tsirelson, Extremal properties of half-spaces for spherically invariant measures, Zap. Nauchn. Sem. LOMI 41
  (1974), 14–24.
- [Bor75] C. Borell, The Brunn–Minkowski inequality in Gauss space, Invent. Math. 30 (1975), 207–216.
- [GT01] D. Gilbarg, N. Trudinger, Elliptic partial differential equations of second order, Springer (2001). (Lemma 7.16, via rm-A Lemma 3.4.)
- rm-A: `targets/rm-lower-tail/constructor_A.md` (verified; Lemmas 3.1–3.4, Theorem C(a), Propositions 8.1, 8.2, D).
- ns09-A: `targets/ns09-lower-tail/constructor_A.md` (under audit; only its ideas are used, every step re-proved here).
