# Blind reconstruction B: target `nodal-concentration-bf` (N095), the upper tail

**Mode.** Blind reconstruction, level 1 (statements only).

**Date.** 2026-12-20 (Pacific).

**Sources used.**
- `targets/nodal-concentration-bf/blind_statements_B.md`: the brief, read first.
- `paper/nodal-concentration-bf/main.tex`, cited as [P]. It is the only file opened in the paper's folder. Its results
  are used as proved:
  - Theorem 1.1 (lower tail);
  - Lemma 2.2 (Nazarov–Sodin input; 0 is a.s. a regular value);
  - Lemma 2.4 (remainder), Lemma 2.5 (Hölder–Hoeffding), Lemma 2.6 (convex geometry);
  - Lemma 3.1 and Corollary 3.2 (stability and locality), Lemmas 4.1–4.2;
  - Theorem 1.5 and its proof in [P, §7.2], which is conditional on Lemma U.
- `problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex`: the status sheet.
- Published literature, listed in §9. I read arXiv copies downloaded to `/tmp`.

**Files not opened.**
- In `targets/nodal-concentration-bf/`: `constructor_A.md`, `constructor_B.md`, `AUDIT.md`, `NOTE.md`,
  `audit_hostile.md`, `blind_reconstruction.md`, and the folders `code_B/`, `code_blind/`, `code_hostile/`,
  `code_hostile_B/`. I saw these names only in a directory listing.
- No other file of `paper/nodal-concentration-bf/`.
- No file in `/tmp` written by other agents.

**Code.** Two numerical sanity checks, standard library only. No proof depends on them.
- `code_blind_B/r1_check.py` checks the example of R1.
- `code_blind_B/lemma_s_check.py` checks the Gershgorin bound of Lemma 3.3.

## Verdicts

| Claim | Verdict | Where |
|---|---|---|
| R1: (LB2) is false, even for polynomials | VALID | §1 |
| R2: upper tail at speed $R$, without Lemma U | VALID | §2–§5 |
| R3: two-sided concentration at speed $R$ | VALID | §6 |
| R4: components of diameter $\ge\delta$, upper tail at speed $R^2$ | VALID | §7 |
| R5: MEP_joint($c_1$) implies the upper tail at speed $R^2$ | VALID | §8 |

No claim is NOT RECONSTRUCTED. R2, R3 and R4 are proved unconditionally. R5 is a reduction and assumes only
MEP_joint($c_1$).

**How the proofs go.**
- **R1.** An explicit family of polynomials: $u_n=(y-\frac12)^2+\delta_nT_n(2x-1)$ has $\lfloor n/2\rfloor$ ovals in
  the unit square, while $\sup_{U_2^{\mathbb C}}|u_n|/\sup_U|u_n|<51$.
- **The substitute for (LB2).** Lemma 2.3 proves
  $N(u;\operatorname{int}U)\le E_\eta(u;U)+C(1+\log^+(M_2/\eta))^2$, where $M_2=\sup_{U_2^{\mathbb C}}|u|$ and
  $\eta>0$ is free.
- **Joint tails of the unit-box counts.** Lemma 2.3 is combined with three Gaussian estimates: Borell–TIS for the
  complexified field, bounds on joint densities at separated points, and Jensen's formula on edges. Together they give
  joint stretched-exponential tails $\prod_iKe^{-\kappa\sqrt{k_i}}$ for the unit-box counts $T_i$ on separated
  boxes (Proposition 4.1).
- **R2.** In [P, §7.2] Lemma U is used twice: for the grid term and for the truncation tails (part (b)).
  - The grid term needs only zeros on edges, and these have joint exponential moments (Corollary 3.5).
  - The truncation tails are handled with Proposition 4.1 and a large-deviation lemma for stretched-exponential
    variables (Lemma 4.2). That lemma costs $e^{-c\sqrt t}$ at level $t\asymp R^2$, which is why the speed is $R$.
- **R3.** R2 combined with [P, Theorem 1.1].
- **R4.** A component of diameter $\ge\delta$ meets a grid of mesh $\le\delta/2$, and zeros on such grids have joint
  exponential moments. So part (b) works at speed $R^2$.
- **R5.** MEP_joint together with Lemma 2.3 gives joint exponential tails for $T_i$. These give Lemma U, and then
  [P, Theorem 1.5] applies.

## 0. Conventions

- **The field.** $F$ is the Bargmann–Fock field $q*W$ of [P], with $q(x)=\sqrt{2/\pi}\,e^{-|x|^2}$ and
  $\mathbb E F(x)F(y)=k(x-y)$, where $k(v)=e^{-(v_1^2+v_2^2)/2}$. The same formula defines $k$ on $\mathbb C^2$.
- **Boxes and neighbourhoods.** $U=[0,1]^2$, $U_i=i+U$ and $c_i=i+(\frac12,\frac12)$ for $i\in\mathbb Z^2$. For
  $A\subset\mathbb R^2$ and $r>0$, $A^{\mathbb C}_r=\{z\in\mathbb C^2:\operatorname{dist}(z,A)<r\}$, with the
  Euclidean distance of $\mathbb C^2=\mathbb R^4$. So $U_2^{\mathbb C}$ is the set of the brief.
- **Counts.**
  - $T_i=N(F;\operatorname{int}U_i)+\#(Z(F)\cap\partial U_i)$, as in [P].
  - For a closed segment $e$, $n_e=\#(Z(F)\cap e)$.
  - A *unit lattice edge* is a segment $[a,a+e_1]$ or $[a,a+e_2]$ with $a\in\mathbb Z^2$.
  - $E_\eta(u;Q)$, $\Lambda(c,L)$, $N(u;Q)$, $N_S(R;F)$, $N^{\ge\delta}_S(R;F)$, $S$, $S(R)$ and $\nu$ are as in the
    brief.
- **Separation.** A family of points is *$D$-separated* if the points are pairwise at distance $\ge D$. A family of
  boxes $U_i$, or of segments, is $D$-separated if their centres, or midpoints, are.
- **Constants.** $C,c,K,\kappa$ with indices denote positive constants that depend only on the field $F$, unless other
  dependence is stated. Their values are not tracked.
- **Regularity.** Almost surely $F$ is real-analytic (it is even entire, Lemma 3.1), and $0$ is a regular value of $F$
  [P, Lemma 2.2(b)]. All statements about $F$ hold on this event.

## 1. R1: (LB2) fails, already for polynomials

**Proposition 1.1.** Let $T_n$ be the Chebyshev polynomial, $T_n(\cos\varphi)=\cos n\varphi$. Let
$\delta_n=11^{-n}/8$ and
$$u_n(x,y)=(y-\tfrac12)^2+\delta_nT_n(2x-1)\qquad(n\ge2).$$
Then:
- $0$ is a regular value of $u_n$;
- $N(u_n;\operatorname{int}U)\ge\lfloor n/2\rfloor$;
- $\sup_U|u_n|\ge\frac18$;
- $\sup_{U_2^{\mathbb C}}|u_n|\le\frac{25}4+\frac18$.

Hence $0\le\log(\sup_{U_2^{\mathbb C}}|u_n|/\sup_U|u_n|)<\log51$ for every $n$, while $N(u_n;U)\to\infty$. So (LB2)
fails for every $C>0$ and $\kappa\in\mathbb R$: it is violated for $u_n$ as soon as
$n>2C\max(1,(1+\log51)^\kappa)+1$.

*Proof.*

*Zeros of $T_n(2x-1)$.* They are $x_k=\frac12(1+\cos\frac{(2k-1)\pi}{2n})$, $k=1,\dots,n$. All are simple, and
$1>x_1>\dots>x_n>0$. Since $T_n(1)=1$, the sign of $T_n(2x-1)$ on $(x_{k+1},x_k)$ is $(-1)^k$. So the closed
intervals $I_k=[x_{k+1},x_k]$ with $k$ odd and $k\le n-1$ are exactly the $\lfloor n/2\rfloor$ intervals between
consecutive zeros on which $T_n(2x-1)\le0$. Neighbouring $I_k$ are separated by intervals of positive length on which
$T_n(2x-1)>0$.

*Ovals.* Over $I_k$ the zero set of $u_n$ is
$$\Gamma_k=\bigl\{(x,\tfrac12\pm(-\delta_nT_n(2x-1))^{1/2}):x\in I_k\bigr\},$$
a closed curve made of two graphs that meet at the endpoints of $I_k$. Since $|T_n|\le1$ on $[-1,1]$, we have
$\Gamma_k\subset I_k\times[\frac12-\delta_n^{1/2},\frac12+\delta_n^{1/2}]\subset(0,1)^2$.

Take an open interval $J_k\supset I_k$ with $T_n(2x-1)>0$ on $J_k\setminus I_k$. Then $u_n>0$ on
$(J_k\setminus I_k)\times\mathbb R$, so $Z(u_n)\cap(J_k\times\mathbb R)=\Gamma_k$. Thus $\Gamma_k$ is open and closed
in $Z(u_n)$ and connected, hence it is a component of $Z(u_n)$ contained in $\operatorname{int}U$. The $\Gamma_k$ are
pairwise disjoint, so $N(u_n;\operatorname{int}U)\ge\lfloor n/2\rfloor$.

*Regularity.* $\nabla u_n=0$ forces $y=\frac12$ and $T_n'(2x-1)=0$. Then $2x-1\in(-1,1)$ is an extremum of $T_n$,
where $T_n=\pm1$, so $u_n=\pm\delta_n\ne0$.

*Lower bound on $U$.* $|u_n(0,0)|=|\frac14+(-1)^n\delta_n|\ge\frac18$.

*Upper bound on $U_2^{\mathbb C}$.* Let $z=a+w$ with $a\in U$, $w\in\mathbb C^2$ and $|w|<2$. Then
$|z_2-\frac12|<\frac52$ and $|2z_1-1|<5$.

Write $\omega=2z_1-1=\frac12(\zeta+\zeta^{-1})$ with $|\zeta|\ge1$. This is possible because the two roots of
$\zeta^2-2\omega\zeta+1$ have product $1$. Then $T_n(\omega)=\frac12(\zeta^n+\zeta^{-n})$, so
$|T_n(\omega)|\le|\zeta|^n$. Moreover $|\zeta|\le|\omega|+|\omega^2-1|^{1/2}\le2|\omega|+1<11$.

Hence $|u_n(z)|<\frac{25}4+\delta_n11^n=\frac{25}4+\frac18$. $\square$

**What was wrong with the earlier remark.** For a polynomial $u$ of degree $d$:
- Harnack-type bounds give $N(u;U)\le Cd^2$;
- the Bernstein–Walsh inequality gives $\log(\sup_{U_2^{\mathbb C}}|u|/\sup_U|u|)\le C'd$.

Both are *upper* bounds in terms of $d$. Deducing (LB2) from them needs the reverse inequality
$d\lesssim1+\log(\sup_{U_2^{\mathbb C}}|u|/\sup_U|u|)$, and that is false: $u_n$ has degree $n$ while the ratio stays
below $51$. The degree-$n$ part $\delta_nT_n$ is invisible at the scale of $\sup_U|u_n|$. It still creates
$\lfloor n/2\rfloor$ ovals, because the quadratic part $(y-\frac12)^2$ has the degenerate minimum value $0$ along a
line.

The example does obey the corrected bound of Lemma 2.3. Each oval encloses a local minimum of value $-\delta_n$, at
$y=\frac12$ where $T_n(2x-1)=-1$. So $E_\eta(u_n;U)\ge\lfloor n/2\rfloor$ as soon as $\eta\ge\delta_n$. For
$\eta<\delta_n$ we have $M_2/\eta>\frac18/\delta_n=11^n$, so $\log(M_2/\eta)>n\log11$ and the term $2(d+1)^2$ is
of order $n^2$.

The script `code_blind_B/r1_check.py` confirms the counts and bounds numerically for $n\le55$. The sampled maximum
on $U_2^{\mathbb C}$ is about $6.2$, below the proved bound $6.375$.

## 2. Deterministic lemmas

Throughout this section $\vartheta=1/(2\sqrt2)$.

**Lemma 2.1 (Taylor approximation).** Let $u$ be holomorphic on $U_2^{\mathbb C}$, real-valued on $U$, with
$M_2=\sup_{U_2^{\mathbb C}}|u|<\infty$. For every integer $d\ge0$ there is a real polynomial $P_d$ of degree $\le d$
with $\sup_U|u-P_d|\le2(d+2)\vartheta^{d+1}M_2$.

*Proof.* Let $c=(\frac12,\frac12)$ and $\rho<\sqrt2$. The closed polydisc
$\{|z_1-\frac12|\le\rho,\ |z_2-\frac12|\le\rho\}$ lies in $U_2^{\mathbb C}$, since its points satisfy
$|z-c|\le\sqrt2\rho<2$.

Expand $u(z)=\sum_\alpha a_\alpha(z-c)^\alpha$. Cauchy's estimates give $|a_\alpha|\le M_2\rho^{-|\alpha|}$; letting
$\rho\to\sqrt2$, $|a_\alpha|\le M_22^{-|\alpha|/2}$. The $a_\alpha$ are real, because $u$ is real on the real
neighbourhood $U$ of $c$.

Let $P_d$ be the Taylor polynomial of degree $d$. For $x\in U$ we have $|x_j-\frac12|\le\frac12$, and there are
$m+1$ multi-indices of order $m$. Hence
$$|u(x)-P_d(x)|\le M_2\sum_{m>d}(m+1)\vartheta^m
=M_2\vartheta^{d+1}\Bigl(\frac{d+2}{1-\vartheta}+\frac{\vartheta}{(1-\vartheta)^2}\Bigr)\le2(d+2)\vartheta^{d+1}M_2.
\qquad\square$$

**Lemma 2.2 (superlevel sets of polynomials).** Let $P$ be a real polynomial of degree $\le d$ in two variables, and
$t\in\mathbb R$. Then $\{x\in U:P(x)>t\}$ has at most $(d+1)^2$ connected components.

*Proof.* If $d=0$, the set is $\varnothing$ or $U$. Let $d\ge1$, let $W_1,\dots,W_m$ be distinct components, pick
$w_k\in W_k$, and put $a_0=\min_k(P(w_k)-t)>0$.

*Choice of $v$.* Choose $v\in\mathbb R^2$ with $\sqrt2|v|<a_0/3$, outside a null set, such that:
- $v$ is not a critical value of the polynomial map $\nabla P$ (possible by Sard's theorem);
- on each edge of $U$, the derivative of $P(x)-v\cdot x$ along the edge is not identically zero. For instance, on
  the bottom edge this derivative is $\partial_1P(\cdot,0)-v_1$, which vanishes identically for at most one value
  of $v_1$.

Put $\tilde P(x)=P(x)-v\cdot x$ and $t'=t+a_0/3$. Then $|\tilde P-P|<a_0/3$ on $U$. Hence
$\{\tilde P>t'\}\cap U\subset\{P>t\}\cap U$, and $\tilde P(w_k)>t'$ for every $k$.

*Distinct local maxima.* Let $V_k$ be the component of $\{\tilde P>t'\}\cap U$ that contains $w_k$. Then
$V_k\subset W_k$, so the $V_k$ are distinct.

$V_k$ is relatively open in $U$. If $y\in\overline{V_k}$ and $\tilde P(y)>t'$, then $y\in V_k$: a small convex
neighbourhood of $y$ in $U$ lies in $\{\tilde P>t'\}$ and meets $V_k$. Hence $\tilde P$ attains its maximum over the
compact set $\overline{V_k}$ at a point $y_k\in V_k$. So $y_k$ is a local maximum of $\tilde P|_U$, and the $y_k$ are
distinct.

*Counting.* Each $y_k$ is of one of three kinds:
- an interior point, where $\nabla P(y_k)=v$;
- a point of an open edge, where the derivative of $\tilde P$ along the edge vanishes;
- a corner.

*Interior points.* By the choice of $v$, every solution of $\nabla P=v$ has $\det\nabla^2P\ne0$. So it is an isolated
point of the complex common zero set of $\partial_1P-v_1$ and $\partial_2P-v_2$, two polynomials of degree
$\le d-1$. By Bezout's theorem there are at most $(d-1)^2$ such isolated points. If the two polynomials share a
factor $h$, the isolated points lie off $Z(h)$ and are common zeros of the coprime quotients.

*Edge points.* On an open edge, the derivative of $\tilde P$ along the edge is a nonzero polynomial of degree
$\le d-1$ in one variable. So each open edge contains at most $d-1$ of the $y_k$.

Hence $m\le(d-1)^2+4(d-1)+4=(d+1)^2$. $\square$

**Lemma 2.3 (local Bezout bound with tiny extrema; it replaces (LB2)).** Let $u$ be real-valued and real-analytic near
$U$, with a holomorphic extension to $U_2^{\mathbb C}$. Assume $M_2=\sup_{U_2^{\mathbb C}}|u|<\infty$ and
$\nabla u\ne0$ on $Z(u)\cap\operatorname{int}U$. Let $\eta>0$, and let $d=d(M_2/\eta)$ be the least integer $d\ge0$
with $2(d+2)\vartheta^{d+1}M_2\le\eta/8$. Then
$$N(u;\operatorname{int}U)\le E_\eta(u;U)+2(d+1)^2,\qquad d(x)\le C_A(1+\log^+x),$$
with an absolute constant $C_A$.

*Proof.* The bound on $d(x)$ holds because $(d+2)\vartheta^{d+1}$ decays geometrically in $d$. Let $P_d$ be as in
Lemma 2.1, so that $\sup_U|u-P_d|\le\eta/8$.

*Inner nodal domains.* Let $\Gamma\subset\operatorname{int}U$ be a component of $Z(u)$. Since $\nabla u\ne0$ on
$\Gamma$, $\Gamma$ is a smooth Jordan curve. Its interior $\operatorname{Int}\Gamma$ lies in the convex hull of
$\Gamma$, hence in $\operatorname{int}U$.

By the implicit function theorem and compactness, $\Gamma$ has a tubular neighbourhood $T$ with $Z(u)\cap T=\Gamma$.
So $u$ has a constant sign $\sigma_\Gamma\in\{\pm1\}$ on the connected collar $T\cap\operatorname{Int}\Gamma$. Let
$D_\Gamma$ be the component of $\{\sigma_\Gamma u>0\}$ that contains this collar. $D_\Gamma$ is connected, disjoint
from $\Gamma$, and meets $\operatorname{Int}\Gamma$; hence $D_\Gamma\subset\operatorname{Int}\Gamma\subset
\operatorname{int}U$.

*Injectivity.* Suppose $D_\Gamma=D_{\Gamma'}$ for $\Gamma\ne\Gamma'$.
- Points arbitrarily close to $\Gamma'$ lie in $D_{\Gamma'}=D_\Gamma\subset\operatorname{Int}\Gamma$. So
  $\Gamma'\subset\overline{\operatorname{Int}\Gamma}\setminus\Gamma=\operatorname{Int}\Gamma$.
- The set $\Gamma\cup\operatorname{Ext}\Gamma$ is connected, unbounded and disjoint from $\Gamma'$, so it lies in
  $\operatorname{Ext}\Gamma'$. Hence $\operatorname{Int}\Gamma'\subset\operatorname{Int}\Gamma$.
- By symmetry $\operatorname{Int}\Gamma=\operatorname{Int}\Gamma'$, and then
  $\Gamma=\partial\operatorname{Int}\Gamma=\Gamma'$, a contradiction.

So the domains $D_\Gamma$ are pairwise distinct. Distinct components of $\{u>0\}$, or of $\{u<0\}$, are disjoint, so
the $D_\Gamma$ are pairwise disjoint.

*An extremum in each domain.* $u=0$ on $\partial D_\Gamma$, and $\overline{D_\Gamma}\subset U$ is compact. So
$\sigma_\Gamma u$ attains its maximum over $\overline{D_\Gamma}$ at a point $x_\Gamma\in D_\Gamma$. This $x_\Gamma$ is a
local extremum of $u$ in $\operatorname{int}U$, with $u(x_\Gamma)\ne0$.

*Two kinds of components.* Call $\Gamma$ *small* if $|u(x_\Gamma)|\le\eta$, and *big* otherwise.
- **Small components.** The points $x_\Gamma$ are distinct, and each is counted by $E_\eta(u;U)$.
- **Big components.** Here $\sigma_\Gamma P_d(x_\Gamma)>\eta-\eta/8>3\eta/4$. Let $W_\Gamma$ be the component of
  $\{x\in U:\sigma_\Gamma P_d(x)>3\eta/4\}$ that contains $x_\Gamma$. On $W_\Gamma$,
  $\sigma_\Gamma u\ge\sigma_\Gamma P_d-\eta/8>0$. So the connected set $W_\Gamma$ lies in $\{\sigma_\Gamma u>0\}$
  and meets $D_\Gamma$, hence $W_\Gamma\subset D_\Gamma$. Big components with the same sign $\sigma$ therefore give
  distinct components of $\{x\in U:\sigma P_d(x)>3\eta/4\}$. By Lemma 2.2 there are at most $(d+1)^2$ of them for
  each sign. $\square$

*Remark.* Compared with (LB2), the denominator $\sup_U|u|$ is replaced by the smallest value of $|u|$ at an
extremum, through the count $E_\eta$. §1 shows that this cannot be avoided. For the random field, Lemma 3.6 controls
$E_\eta$ only in the weak form "$E_\eta\ge1$ is unlikely". That is the reason for speed $R$ instead of $R^2$ (§10).

**Lemma 2.4 (Jensen on a segment).** Let $G$ be an entire function on $\mathbb C^2$ that is real on $\mathbb R^2$. Let
$e\subset\mathbb R^2$ be a closed segment of length $\le1$ with midpoint $m$ and unit direction $\tau$, and assume
$G(m)\ne0$. Then $\#(Z(G)\cap e)\le\log_2(M/|G(m)|)$, where $M=\max_{|\zeta|\le1}|G(m+\zeta\tau)|$.

*Proof.* $g(\zeta)=G(m+\zeta\tau)$ is an entire function of one variable, and the zeros of $G$ on $e$ are zeros of
$g$ in $\{|\zeta|\le\frac12\}$. Let $n(t)$ be the number of zeros of $g$ in $\{|\zeta|\le t\}$. Jensen's formula gives
$\log|g(0)|+\int_0^1n(t)\,dt/t\le\log M$. Since $\int_0^1n(t)\,dt/t\ge n(\frac12)\log2$, the claim follows. $\square$

## 3. Gaussian lemmas

**Lemma 3.1 (complexification).** Almost surely $F$ extends to an entire function $F^{\mathbb C}$ on $\mathbb C^2$.
For $z,w\in\mathbb C^2$,
$$\mathbb EF^{\mathbb C}(z)F^{\mathbb C}(w)=k(z-w),\qquad
\mathbb EF^{\mathbb C}(z)\overline{F^{\mathbb C}(w)}=k(z-\bar w),\qquad
|k(v)|=e^{-(|\operatorname{Re}v|^2-|\operatorname{Im}v|^2)/2}.$$
For every compact $K\subset\mathbb C^2$, $\mathbb E\sup_K|F^{\mathbb C}|^2<\infty$, and this quantity does not change
when $K$ is translated by a vector of $\mathbb R^2$.

*Proof.*

*The series.* Put $h_\alpha(w)=\sqrt{2/\pi}\,(2w)^\alpha e^{-|w|^2}/\alpha!$ for $\alpha\in\mathbb N^2$. Since
$\sum_\alpha x^\alpha(2w)^\alpha/\alpha!=e^{2x\cdot w}$, we have $q(x-w)=e^{-|x|^2}\sum_\alpha x^\alpha h_\alpha(w)$.
A direct computation gives $\|h_\alpha\|_2^2\le2^{|\alpha|}/\alpha!$; it uses
$\int_{\mathbb R}t^{2a}e^{-2t^2}dt=2^{-a-1/2}\Gamma(a+\frac12)$ and $\Gamma(a+\frac12)\le\sqrt\pi\,a!$.

Let $\xi_\alpha=W(h_\alpha)$. For every $\rho>0$,
$$\mathbb E\sum_\alpha\rho^{|\alpha|}|\xi_\alpha|\le\Bigl(\sum_{a\ge0}(\sqrt2\rho)^a/\sqrt{a!}\Bigr)^2<\infty.$$
So almost surely $P(z)=\sum_\alpha\xi_\alpha z^\alpha$ converges absolutely and locally uniformly on $\mathbb C^2$, and
$F^{\mathbb C}(z)=e^{-(z_1^2+z_2^2)}P(z)$ is entire.

*Agreement with $F$.* For $x\in\mathbb R^2$ the series $\sum_\alpha x^\alpha h_\alpha$ converges absolutely in $L^2$.
By the isometry, $F(x)=W(q(x-\cdot))=F^{\mathbb C}(x)$ almost surely. This holds simultaneously at all rational $x$,
hence everywhere by continuity.

*Covariances.* $\mathbb EF^{\mathbb C}(z)F^{\mathbb C}(w)$ is an absolutely convergent power series in $(z,w)$, hence
entire on $\mathbb C^4$. It equals $k(z-w)$ on $\mathbb R^4$, hence everywhere. Since the $\xi_\alpha$ are real,
$\overline{F^{\mathbb C}(w)}=F^{\mathbb C}(\bar w)$, which gives the second identity.

*Second moments.* $\mathbb E\sup_K|F^{\mathbb C}|^2<\infty$ follows from the series and Minkowski's inequality. The
real and imaginary parts of $(F^{\mathbb C}(z+a))_z$ form a centred Gaussian process. For $a\in\mathbb R^2$ its
covariance does not depend on $a$, by the two identities, so neither does its law. $\square$

**Lemma 3.2 (joint tails of suprema).** Let $H$ be a centred Gaussian process with continuous paths on a metric space
$\mathcal T$; $H$ may be real, or complex with jointly Gaussian real and imaginary parts. Let
$K_1,\dots,K_n\subset\mathcal T$ be compact and $M_l=\sup_{K_l}|H|$. Let
$$\kappa_{ll'}=\sup_{s\in K_l,\,t\in K_{l'}}\max\bigl(|\mathbb EH(s)H(t)|,\ |\mathbb EH(s)\overline{H(t)}|\bigr),\qquad
\sigma^2\ge\max_l\sum_{l'}\kappa_{ll'},\qquad\bar m^2\ge\max_l\mathbb EM_l^2 .$$
If $m_l\ge2\bar m$ for all $l$, then $\mathbb P(M_l\ge m_l\ \forall l)\le\exp\bigl(-\sum_lm_l^2/(8\sigma^2)\bigr)$.

*Proof.* As in [P, Lemma 4.1]. Let $\Phi=(\sum_lM_l^2)^{1/2}$.
- By continuity and Cauchy–Schwarz, $\Phi$ is the supremum of $\sum_la_l\operatorname{Re}(e^{-i\varphi_l}H(t_l))$
  over countable dense sets of $a$ in the unit sphere of $\mathbb R^n$, $\varphi_l\in\mathbb Q\pi$ and $t_l\in K_l$.
- Since $|\operatorname{Cov}(\operatorname{Re}A,\operatorname{Re}B)|\le\frac12(|\mathbb EAB|+|\mathbb EA\bar B|)$, the
  Schur test bounds the variance of each such sum by $\sigma^2$.
- Moreover $\mathbb E\Phi\le\sqrt n\,\bar m\le\frac12(\sum_lm_l^2)^{1/2}$.

Borell–TIS [P, (2.2)], applied with $u\uparrow\frac12(\sum_lm_l^2)^{1/2}$, gives the claim. $\square$

*Two applications.*
- **(a) The complexified field.** Take $H=F^{\mathbb C}$. Each $K_l$ is either the closure of $(U_{i_l})^{\mathbb C}_2$
  or a closed complex ball of radius $1$ about a real point. The real centres $c_l$ (box centres or ball centres)
  are $1$-separated.
  - Points of these sets have $|\operatorname{Im}|\le2$ and real parts within $3$ of the centre.
  - So $\kappa_{ll'}\le e^8e^{-(|c_l-c_{l'}|-6)_+^2/2}$, and the row sums are bounded by an absolute constant
    $\sigma_{\mathbb C}^2$.
  - Lemma 3.1 gives an absolute $\bar m_{\mathbb C}$.
- **(b) Second derivatives.** Take $H(x,\alpha)=\partial^\alpha F(x)$ on $K_l=U_{i_l}\times\{(2,0),(1,1),(0,2)\}$, so
  that $M_l=L_{i_l}:=\max_{|\alpha|=2}\sup_{U_{i_l}}|\partial^\alpha F|$. Here
  $|\mathbb E\partial^\alpha F(x)\partial^\beta F(y)|=|\partial^{\alpha+\beta}k(x-y)|\le C(1+|x-y|)^4e^{-|x-y|^2/2}$.
  By stationarity this gives absolute constants $\sigma_L^2$ and $\bar m_L$.

**Lemma 3.3 (joint density).** Let $y_1,\dots,y_n\in\mathbb R^2$ be $6$-separated. The covariance matrix $\Sigma$ of
$(F(y_l),\partial_1F(y_l),\partial_2F(y_l))_{l\le n}$ has all its eigenvalues in $[\frac12,\frac32]$. Consequently:
- the density of this $3n$-vector is at most $\pi^{-3n/2}$;
- the density of $(F(y_l))_{l\le n}$ is at most $\pi^{-n/2}e^{-\sum_lx_l^2/3}$;
- $\mathbb E\prod_l|F(y_l)|^{-1/4}\le C_1^n$.

*Proof.*

*Eigenvalues.* The diagonal $3\times3$ blocks are the identity. For $v=y_l-y_{l'}$, the entries of the off-diagonal
block are $k(v)$, $\pm v_jk(v)$ and $(\delta_{ij}-v_iv_j)k(v)$, all bounded by $(1+|v|^2)e^{-|v|^2/2}$. Disjoint discs
of radius $3$ about the points show that at most $8(2k+1)$ points have $|v|\in[6k,6k+6)$. So every off-diagonal row
sum is at most
$$\sum_{k\ge1}24(2k+1)\bigl(1+36(k+1)^2\bigr)e^{-18k^2}<2\cdot10^{-4},$$
and Gershgorin's theorem gives the eigenvalue bounds.

*Densities.* A centred Gaussian density in dimension $N$ is at most
$(2\pi)^{-N/2}(\det\Sigma)^{-1/2}e^{-|x|^2/(2\lambda_{\max})}$. The bound $\lambda_{\min}\ge\frac12$ also holds for
the principal submatrix of the values $F(y_l)$. This gives both density bounds.

*Negative moments.* The last claim follows because $\int|x|^{-1/4}e^{-x^2/3}dx<\infty$. $\square$

The script `code_blind_B/lemma_s_check.py` evaluates these row sums. On the square and triangular lattices of
spacing $6$ they are about $10^{-6}$.

**Lemma 3.4 (zeros on separated segments).** Let $\mathcal E$ be a finite $6$-separated family of closed segments of
length $\le1$. Then $\mathbb E\,2^{\frac18\sum_{e\in\mathcal E}n_e}\le C_Z^{|\mathcal E|}$.

*Proof.* Almost surely $F(m_e)\ne0$ for every midpoint $m_e$. Let $M_e=\max_{|\zeta|\le1}|F^{\mathbb C}(m_e+\zeta
\tau_e)|$, where $\tau_e$ is the unit direction of $e$. Lemma 2.4 gives
$2^{n_e/8}\le\max(1,M_e)^{1/8}|F(m_e)|^{-1/8}$. By Cauchy–Schwarz,
$$\mathbb E\prod_e2^{n_e/8}\le\Bigl(\mathbb E\prod_e\max(1,M_e)^{1/4}\Bigr)^{1/2}
\Bigl(\mathbb E\prod_e|F(m_e)|^{-1/4}\Bigr)^{1/2}.$$

*Second factor.* It is at most $C_1^{|\mathcal E|/2}$, by Lemma 3.3.

*First factor.* Let $g(y)=\max(1,y)^{1/4}-1$.
- Lemma 3.2(a), applied to the balls of radius $1$ about the $m_e$, handles thresholds $\ge y_0=\max(1,2\bar
  m_{\mathbb C})$. For smaller thresholds, drop the constraint and pay the factor
  $K_0=e^{y_0^2/(8\sigma_{\mathbb C}^2)}$. This gives
  $\mathbb P(M_e\ge y_e\ \forall e\in B)\le\prod_{e\in B}K_0e^{-y_e^2/(8\sigma_{\mathbb C}^2)}$ for all
  $B\subset\mathcal E$ and all $y_e>0$.
- Lemma 3.7 below then gives $\mathbb E\prod_e(1+g(M_e))\le(1+\hat g)^{|\mathcal E|}$, where
  $\hat g=\int K_0e^{-y^2/(8\sigma_{\mathbb C}^2)}dg(y)<\infty$. $\square$

**Corollary 3.5 (lattice families).** Let $\theta_Z=(\log2)/8$.
- If a finite family $\mathcal E$ of segments of length $\le1$ is the union of $P$ subfamilies that are each
  $6$-separated, then $\mathbb E\exp\bigl(\frac{\theta_Z}P\sum_{e\in\mathcal E}n_e\bigr)\le C_Z^{|\mathcal E|/P}$.
- In particular, every finite set $\mathcal E$ of unit lattice edges satisfies
  $\mathbb E\exp(\theta'_Z\sum_{e\in\mathcal E}n_e)\le C_Z^{|\mathcal E|}$, with $\theta'_Z=\theta_Z/72$. To see
  this, classify the edges by orientation and by the residues modulo $6$ of the lower-left endpoint. This gives
  $72$ classes, each $6$-separated.

*Proof.* Hölder's inequality with $P$ equal exponents over the subfamilies, then Lemma 3.4. $\square$

**Lemma 3.6 (tiny critical points on separated boxes).** There is $K_C$ with the following property. For every finite
$8$-separated set $B$ of unit boxes and all $\eta_i\in(0,e^{-1}]$,
$$\mathbb P\bigl(\forall i\in B\ \exists x\in U_i:\ \nabla F(x)=0,\ |F(x)|\le\eta_i\bigr)\le\prod_{i\in B}K_C
\eta_i^{1/3}.$$

*Proof.* Let $A_i$ be the event for box $i$. It is measurable, since
$A_i=\{\min_{U_i}(|\nabla F|+(|F|-\eta_i)_+)=0\}$. Let $L_i$ be as in Lemma 3.2(b), and put
$\ell_i=\max\bigl(2\bar m_L,(8\sigma_L^2\log(1/\eta_i))^{1/2}\bigr)$.

*Step 1 (net argument).* Let $h=1/m$ for an integer $m$, and $\mathcal N_i=U_i\cap(i+h\mathbb Z^2)$, a net with
$(1+1/h)^2$ points.
- Suppose $x\in U_i$ is a critical point with $|F(x)|\le\eta_i$, and $L_i\le\ell_i$. Take $y\in\mathcal N_i$ with
  $|y-x|\le h$. Taylor's formula on the segment $[x,y]$ gives $|\nabla F(y)|\le2\ell_ih$ and
  $|F(y)|\le\eta_i+\ell_ih^2$.
- Points of different nets are $6$-separated, since $8-\sqrt2>6$.
- A union bound over $\prod_i\mathcal N_i$ and Lemma 3.3 give, for every $B'\subset B$,
$$\mathbb P\Bigl(\bigcap_{i\in B'}\bigl(A_i\cap\{L_i\le\ell_i\}\bigr)\Bigr)
\le\prod_{i\in B'}(1+1/h)^2\pi^{-3/2}\cdot2(\eta_i+\ell_ih^2)\cdot\pi(2\ell_ih)^2
\xrightarrow[h\to0]{}\prod_{i\in B'}8\pi^{-1/2}\ell_i^2\eta_i .$$

*Step 2 (large second derivatives).* By Lemma 3.2(b), $\mathbb P(L_i>\ell_i\ \forall i\in B'')\le\prod_{i\in B''}
\eta_i$ for every $B''\subset B$.

*Step 3 (combination).* Split $B=B'\sqcup B''$ according to whether $L_i\le\ell_i$, and use
$\mathbb P(X\cap Y)\le(\mathbb P(X)\mathbb P(Y))^{1/2}$:
$$\mathbb P\Bigl(\bigcap_{i\in B}A_i\Bigr)\le\sum_{B'\sqcup B''=B}\Bigl(\prod_{i\in B'}8\pi^{-1/2}\ell_i^2\eta_i
\prod_{i\in B''}\eta_i\Bigr)^{1/2}=\prod_{i\in B}\bigl((8\pi^{-1/2})^{1/2}\ell_i+1\bigr)\eta_i^{1/2}.$$
Finally $(C+C\sqrt{\log(1/\eta)})\,\eta^{1/2}\le K_C\eta^{1/3}$ for $\eta\le e^{-1}$. $\square$

**Lemma 3.7 (layer cake for products).** Let $Y_1,\dots,Y_n\ge0$ be random variables, and let
$g:[0,\infty)\to[0,\infty)$ be nondecreasing and right-continuous with $g(0)=0$. Suppose that
$\mathbb P(Y_j\ge y_j\ \forall j\in B)\le\prod_{j\in B}\Phi(y_j)$ for all $B\subset\{1,\dots,n\}$ and all
$y\in(0,\infty)^B$. Then $\mathbb E\prod_j(1+g(Y_j))\le\bigl(1+\int\Phi\,dg\bigr)^n$.

*Proof.* Expand $\prod_j(1+g(Y_j))=\sum_B\prod_{j\in B}g(Y_j)$ and write
$g(Y)=\int_{(0,\infty)}\mathbf 1[y\le Y]\,dg(y)$. By Tonelli,
$$\mathbb E\prod_{j\in B}g(Y_j)=\int\mathbb P(Y_j\ge y_j\ \forall j\in B)\prod_{j\in B}dg(y_j)
\le\Bigl(\int\Phi\,dg\Bigr)^{|B|}.\qquad\square$$

## 4. Joint stretched-exponential tails of the unit-box counts

**Proposition 4.1.** There are $K_U<\infty$ and $\kappa_U>0$ such that, for every finite $8$-separated set $A$ of unit
boxes and all real $y_i>0$,
$$\mathbb P(T_i\ge y_i\ \forall i\in A)\le\prod_{i\in A}K_Ue^{-\kappa_U\sqrt{y_i}}.$$
In particular $T_i<\infty$ almost surely, and $T_i$ has moments of all orders.

*Proof.* Since $T_i$ is integer-valued, we may take $y_i=k_i\in\{1,2,\dots\}$. Fix $a=b=1/(8C_A)$, and let $k_0$ be
a large constant depending only on $C_A$, $\bar m_{\mathbb C}$ and $a$. For $k_i\ge k_0$ put
$\eta_i=e^{-a\sqrt{k_i}}\le e^{-1}$, and consider three events:
- $\mathsf G_i=\{\sup_{(U_i)^{\mathbb C}_2}|F^{\mathbb C}|\ge e^{b\sqrt{k_i}}\}$;
- $\mathsf Z_i=\{n_e\ge k_i/8$ for some edge $e$ of $U_i\}$;
- $\mathsf C_i=\{\exists x\in U_i:\ \nabla F(x)=0,\ |F(x)|\le\eta_i\}$.

*Claim: $\{T_i\ge k_i\}\subset\mathsf G_i\cup\mathsf Z_i\cup\mathsf C_i$.* Assume that none of the three events
occurs.
- Then $\#(Z(F)\cap\partial U_i)<4\cdot k_i/8=k_i/2$.
- Apply Lemma 2.3 to $F$ on $U_i$ with $\eta=\eta_i$. Since $\mathsf C_i$ fails, $E_{\eta_i}(F;U_i)=0$: every local
  extremum is a critical point. Since $\mathsf G_i$ fails, $d\le C_A(1+(a+b)\sqrt{k_i})$.
- So $N(F;\operatorname{int}U_i)\le2(d+1)^2\le4(C_A+1)^2+k_i/4<k_i/2$ for $k_i\ge k_0$.

Thus $T_i<k_i$.

*Joint bound.* Let $A$ be a set as in the statement, with all $k_i\ge k_0$. Sum over the $3^{|A|}$ ways to assign one
of the three events to each box, and use $\mathbb P(X\cap Y\cap Z)\le(\mathbb P(X)\mathbb P(Y)\mathbb P(Z))^{1/3}$.
The three factors are bounded as follows.
- **$\mathsf G$.** By Lemma 3.2(a),
  $\mathbb P(\bigcap_{A_G}\mathsf G_i)\le\prod_{A_G}\exp(-e^{2b\sqrt{k_i}}/(8\sigma_{\mathbb C}^2))$, since
  $e^{b\sqrt{k_i}}\ge2\bar m_{\mathbb C}$.
- **$\mathsf Z$.** Choose one edge per box; the chosen edges have midpoints at least $8-1$ apart. Lemma 3.4 and
  Markov's inequality give $\mathbb P(\bigcap_{A_Z}\mathsf Z_i)\le\prod_{A_Z}4C_Z2^{-k_i/64}$.
- **$\mathsf C$.** By Lemma 3.6, $\mathbb P(\bigcap_{A_C}\mathsf C_i)\le\prod_{A_C}K_Ce^{-a\sqrt{k_i}/3}$.

Each per-box factor is at most $K''e^{-\kappa''\sqrt{k_i}}$. Hence
$\mathbb P(T_i\ge k_i\ \forall i)\le\prod_i3K''^{1/3}e^{-\kappa''\sqrt{k_i}/3}$. Boxes with $k_i<k_0$ are dropped from
the event, at the cost of a factor $e^{\kappa_U\sqrt{k_0}}$ each. $\square$

*Remark.* Proposition 4.1 is a stretched-exponential version of Lemma U. On separated sets it gives
$\mathbb E\exp(\theta\sum_i\sqrt{T_i})\le C^{|A|}$, but not $\mathbb E\exp(\theta\sum_iT_i)$. The $\sqrt k$ comes from
Lemma 2.3: excluding $k$ components costs a value threshold $\eta=e^{-c\sqrt k}$, and a tiny critical value has
probability only polynomial in $\eta$ (Lemma 3.6).

**Lemma 4.2 (large deviations for stretched-exponential tails).** Let $Y_1,\dots,Y_n\ge0$ and
$\{1,\dots,n\}=J_1\sqcup\dots\sqcup J_P$. Assume that for each $a$, each $B\subset J_a$ and all $y\in(0,\infty)^B$,
$$\mathbb P(Y_j\ge y_j\ \forall j\in B)\le\prod_{j\in B}Ke^{-\kappa\sqrt{y_j}}.$$
Let $M\ge0$ and $t>0$ satisfy $nK\,\mathcal J_\kappa(M)\le t/2$, where
$\mathcal J_\kappa(M)=\int_M^\infty e^{-\kappa\sqrt y/2}dy$. Then
$$\mathbb P\Bigl(\sum_j(Y_j-M)_+\ge t\Bigr)\le nKe^{-\kappa\sqrt t}+e^{-\kappa\sqrt t/(4P)}.$$

*Proof.*

*One big term.* The event that some $Y_j\ge M+t$ has probability at most $nKe^{-\kappa\sqrt t}$.

*Truncated sum.* Otherwise $(Y_j-M)_+=Z_j:=\min((Y_j-M)_+,t)$ for all $j$. Let $\lambda'=\kappa/(2\sqrt t)$ and
$g(y)=e^{\lambda'\min((y-M)_+,t)}-1$. For $M<y\le M+t$,
$$\lambda'(y-M)\le\frac\kappa2\cdot\frac{y-M}{\sqrt t}\le\frac\kappa2\sqrt{y-M}\le\frac\kappa2\sqrt y .$$
Hence $\int Ke^{-\kappa\sqrt y}dg(y)\le K\lambda'\mathcal J_\kappa(M)$. Lemma 3.7 gives, for each class $a$,
$\mathbb Ee^{\lambda'\sum_{j\in J_a}Z_j}\le\exp(|J_a|K\lambda'\mathcal J_\kappa(M))$.

*Hölder and Markov.* Let $\lambda=\lambda'/P$. Hölder's inequality over the $P$ classes gives
$\mathbb Ee^{\lambda\sum_jZ_j}\le\exp(\lambda nK\mathcal J_\kappa(M))\le e^{\lambda t/2}$. Markov's inequality gives
$\mathbb P(\sum_jZ_j\ge t)\le e^{-\lambda t/2}=e^{-\kappa\sqrt t/(4P)}$. $\square$

## 5. R2: the upper tail at speed $R$, without Lemma U

**Theorem 5.1.** For every $\varepsilon>0$ there are $c>0$ and $C,R_0<\infty$ such that
$$\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le Ce^{-cR}\qquad\text{for }R\ge R_0.$$

*Proof.* We run the proof of [P, Theorem 1.5] in [P, §7.2], with the notation used there: $\eta=\varepsilon/16$,
$s\ge8$ even, $Q_j$, $Q_j^{+1}$, $Q_j^{+2}$, $J^+$, $S_j=\sum_{U_i\subset Q_j^{+2}}T_i$, $\tilde X_j$, $\tilde Y_j$,
$\mathrm{Good}_j$, $b_j$, $D^+$, $p$, $\mu$ and $r$. We write $\delta_P$ for the fraction $\eta s^2/(3M)$ that [P]
calls $\delta$. Lemma U enters [P, §7.2] only through (P1), (P2), the grid term and part (b). We change exactly
those.

*Parameters.* Let $p'=1+\lceil12/s\rceil$.
- **(P1')** $s\ge8\log C_Z/(\theta'_Z\eta)$, and $\mathbb EN(F;\Lambda^\circ(0,s+4))\le(\nu+\eta)s^2$. This is possible
  by [P, Lemma 2.2(a)].
- **(P2')** $M\in\mathbb N$ with $M\ge\eta s^2$ and
  $(s+4)^2K_U\,\mathcal J_{\kappa_U/(s+4)}(M)\le\eta s^2/2$.
- **(P3), (P4), $p$ and $\delta_P$** exactly as in [P], given $s$ and $M$.

*Step 1 (decomposition).* The open squares $\operatorname{int}Q_j$ are the components of
$\mathbb R^2\setminus\bigcup_j\partial Q_j$. So, by connectedness, every component of $Z(F)$ contained in $S(R)$ does
one of two things:
- it lies in $\operatorname{int}Q_j$ for some $j\in J^+$; or
- it contains a point of $Z(F)\cap\partial Q_j$ for some $j\in J^+$. That point lies in $S(R)$, so $Q_j$ meets
  $\overline{S(R)}$.

Distinct components contain distinct points. Each $\partial Q_j$ is a union of $4s$ unit lattice edges. Let
$\mathcal E_{\rm grid}$ be the set of unit lattice edges contained in $\bigcup_{j\in J^+}\partial Q_j$; then
$|\mathcal E_{\rm grid}|\le4s|J^+|$, and
$$N_S(R;F)\le\sum_{j\in J^+}N(F;\operatorname{int}Q_j)+\sum_{e\in\mathcal E_{\rm grid}}n_e. \tag{5.1}$$
This replaces [P, (7.3)]: the grid term counts zeros on edges, instead of the full $T_i$ of the boxes along the grid.

*Step 2 (grid term).* By Corollary 3.5, Markov's inequality and (P1'),
$$\mathbb P\Bigl(\sum_{e\in\mathcal E_{\rm grid}}n_e>\eta s^2|J^+|\Bigr)
\le e^{-\theta'_Z\eta s^2|J^+|+4s|J^+|\log C_Z}\le e^{-\theta'_Z\eta s^2|J^+|/2}.$$

*Step 3 (parts (a) and (c) of [P, §7.2] are unchanged).* The tile inequality [P, (7.4)] is deterministic:
$$N(F;\operatorname{int}Q_j)\le\tilde X_j+(S_j-M)_++M\,\mathbf 1[\mathrm{Good}_j^c].$$
Parts (a) and (c) of [P, §7.2] use only the following: the bound on $\mathbb EN(F;\Lambda^\circ(0,s+4))$ from (P1),
the inequality $M\ge\eta s^2$, (P3), (P4), the stability lemma, Lemmas 2.5, 4.1 and 4.2, and stationarity. They do
not use Lemma U. They give the following, outside four events of total probability at most
$$e^{-2\eta^2s^4|J^+|/(p^2M^2)}+e^{-\eta^2s^4|J^+|/(2p^2M^2)}+3e^{-\mu^2\delta_P|J^+|/(16\sigma^2)}:$$
- $\sum_j\tilde X_j<(\nu+3\eta)s^2|J^+|$;
- $M\#\{j:\mathrm{Good}_j^c\}\le M(\sum_jb_j+D^+)<2\eta s^2|J^+|$.

*Step 4 (truncation tails; replaces [P, §7.2(b)]).*

*Separation within classes.* Split $J^+$ into $p'^2$ classes by the residue of $j$ modulo $p'$. Within a class, the
squares $Q_j^{+2}$ are at $\ell^\infty$-distance at least $(p'-1)s-4\ge8$. So any choice of one unit box
$U_{i_j}\subset Q_j^{+2}$ per tile of a class is $9$-separated.

*Joint tails of the $S_j$.* If $S_j\ge y_j$, then $T_i\ge y_j/(s+4)^2$ for one of the $(s+4)^2$ boxes
$U_i\subset Q_j^{+2}$. A union bound and Proposition 4.1 give, for $B$ inside one class,
$$\mathbb P(S_j\ge y_j\ \forall j\in B)\le\prod_{j\in B}(s+4)^2K_U\,e^{-\frac{\kappa_U}{s+4}\sqrt{y_j}}.$$

*Large deviations.* Apply Lemma 4.2 with $Y_j=S_j$, $n=|J^+|$, $P=p'^2$, $K=(s+4)^2K_U$, $\kappa=\kappa_U/(s+4)$
and $t=\eta s^2|J^+|$. Its hypothesis is (P2'). We get
$$\mathbb P\Bigl(\sum_j(S_j-M)_+\ge\eta s^2|J^+|\Bigr)\le|J^+|(s+4)^2K_U\,e^{-\kappa_Us\sqrt{\eta|J^+|}/(s+4)}
+e^{-\kappa_Us\sqrt{\eta|J^+|}/(4p'^2(s+4))}.$$

*Step 5 (conclusion).* There are seven exceptional events: the grid term, $\sum_j\tilde X_j$, the truncation tails,
$\sum_jb_j$, and the three counts in $D^+$. Outside them, (5.1) and the tile inequality give
$$N_S(R;F)<(\nu+3\eta)s^2|J^+|+\eta s^2|J^+|+2\eta s^2|J^+|+\eta s^2|J^+|=(\nu+7\eta)s^2|J^+|.$$
By [P, (7.2)], this is at most $(\nu+\varepsilon)\operatorname{vol}S(R)$ for $R\ge R_0$.

Also by [P, (7.2)], $R^2\operatorname{vol}S\le s^2|J^+|\le C_SR^2$ for $R\ge1$, where $C_S$ depends on $S$ and $s$.
- Six of the events have probability at most $e^{-c_1|J^+|}\le e^{-c_1R^2\operatorname{vol}S/s^2}$.
- The truncation-tail event has probability at most $C_SR^2K_Ue^{-c_2R}+e^{-c_3R}$, with
  $c_2=\kappa_U\sqrt{\eta\operatorname{vol}S}/(s+4)$ and $c_3=c_2/(4p'^2)$.

This gives the bound $Ce^{-cR}$. $\square$

*Why only speed $R$.* The only weak point is Step 4. A sum of variables with tails $e^{-c\sqrt y}$ exceeds its typical
value by $t\asymp R^2$ with probability about $e^{-c\sqrt t}=e^{-c'R}$, because one tile can carry the whole excess.
Every other step runs at speed $R^2$.

## 6. R3: two-sided concentration at speed $R$

**Corollary 6.1.** For every $\varepsilon>0$ there are $c>0$, $C$ and $R_0$ such that
$$\mathbb P\{|N_S(R;F)-\nu\operatorname{vol}S(R)|>\varepsilon\operatorname{vol}S(R)\}\le Ce^{-cR}\qquad
\text{for }R\ge R_0.$$

*Proof.* The event is the union of $\{N_S>(\nu+\varepsilon)\operatorname{vol}S(R)\}$ and
$\{N_S<(\nu-\varepsilon)\operatorname{vol}S(R)\}$.
- The first has probability at most $Ce^{-cR}$, by Theorem 5.1.
- The second has probability at most $2e^{-c'\operatorname{vol}S\,R^2}$ for $R\ge R_0'$, by [P, Theorem 1.1].
  $\square$

## 7. R4: components of diameter $\ge\delta$, at speed $R^2$

**Theorem 7.1.** For every $\varepsilon>0$ and $\delta\in(0,1]$ there are $c>0$ and $R_0$ such that
$$\mathbb P\{N^{\ge\delta}_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le7e^{-c\operatorname{vol}S(R)}
\qquad\text{for }R\ge R_0.$$

*Proof.* Use the setup of §5, with $\eta=\varepsilon/16$ and $s\ge8$ even satisfying (P1').

*The $\delta$-grid.* Let $m_\delta=\lceil2s/\delta\rceil$ and $h=s/m_\delta\in[\delta/4,\delta/2]$. Let $\mathcal L$ be
the union of the lines $\{x_1\in-\frac s2+h\mathbb Z\}$ and $\{x_2\in-\frac s2+h\mathbb Z\}$; it contains every
$\partial Q_j$. Put $\mathcal G_j=\mathcal L\cap Q_j$ and $Z_j^\delta=\#(Z(F)\cap\mathcal G_j)$.

*Geometric facts.*
- **(i)** A component $\Gamma\subset\operatorname{int}Q_j$ of $Z(F)$ with $\operatorname{diam}\Gamma\ge\delta$ meets
  $\mathcal G_j$. Indeed, pick $p,p'\in\Gamma$ with $|p-p'|\ge\delta$, and say $|p_1-p'_1|\ge\delta/\sqrt2>h$. The
  connected set $\Gamma$ projects onto an interval of length $>h$ inside the $x_1$-range of $Q_j$. That interval
  contains a point of $-\frac s2+h\mathbb Z$, and the corresponding vertical line meets $\Gamma$ inside $Q_j$.
- **(ii)** Let $N^{\ge\delta}(F;\operatorname{int}Q_j)$ count the components of $Z(F)$ contained in
  $\operatorname{int}Q_j$ with diameter $\ge\delta$. Distinct components contain distinct points, so by (i)
  $N^{\ge\delta}(F;\operatorname{int}Q_j)\le Z_j^\delta$.
- **(iii)** As in Step 1 of §5,
  $N^{\ge\delta}_S(R;F)\le\sum_{j\in J^+}N^{\ge\delta}(F;\operatorname{int}Q_j)+\sum_{e\in\mathcal E_{\rm grid}}n_e$.

*Tile inequality.* Let $\tilde X_j$, $\tilde Y_j$ and $\mathrm{Good}_j$ be as in [P, §7.2].
- On $\mathrm{Good}_j\cap\{\tilde Y_j\le M\}$: $N^{\ge\delta}\le N(F;\operatorname{int}Q_j)\le\tilde Y_j=\tilde X_j$.
- On $\mathrm{Good}_j\cap\{\tilde Y_j>M\}$, where $\tilde X_j=M$, and on $\mathrm{Good}_j^c$: by (ii),
  $N^{\ge\delta}\le Z_j^\delta\le M+(Z_j^\delta-M)_+$.

Hence
$$N^{\ge\delta}(F;\operatorname{int}Q_j)\le\tilde X_j+(Z_j^\delta-M)_++M\,\mathbf 1[\mathrm{Good}_j^c]. \tag{7.1}$$

*Exponential moments of grid zeros.*
- $\mathcal G_j$ is the union of a set $\mathcal E_j$ of $2(m_\delta+1)s$ unit segments, of the form
  $\{-\frac s2+kh\}\times[l,l+1]$ or $[l,l+1]\times\{-\frac s2+kh\}$ with $k,l\in\mathbb Z$. A segment lies in at most
  two of the sets $\mathcal E_j$.
- Classify all such segments by orientation, by $k$ modulo $\lceil6/h\rceil$ and by $l$ modulo $6$. This gives
  $P_\delta=12\lceil6/h\rceil$ classes, each $6$-separated.
- Let $\theta_\delta=\theta_Z/(2P_\delta)$. Corollary 3.5 gives, for $B\subset J^+$,
$$\mathbb Ee^{\theta_\delta\sum_{j\in B}Z_j^\delta}\le\mathbb Ee^{2\theta_\delta\sum_{e\in\bigcup_{j\in B}\mathcal E_j}n_e}
\le C_Z^{2(m_\delta+1)s|B|}.$$

*Part (b'), replacing [P, §7.2(b)].*
- **(P2$_\delta$)** Choose $M\in\mathbb N$ with $M\ge\eta s^2$ and
  $e^{-\theta_\delta M}C_Z^{2(m_\delta+1)s}\le\theta_\delta\eta s^2/2$. Then fix (P3), (P4), $p$ and $\delta_P$ as in
  [P].
- Expand with $e^{\theta(x-M)_+}\le1+e^{\theta(x-M)}$, as in [P, §7.2(b)]:
$$\mathbb Ee^{\theta_\delta\sum_j(Z^\delta_j-M)_+}\le\sum_{B\subset J^+}e^{-\theta_\delta M|B|}
C_Z^{2(m_\delta+1)s|B|}\le e^{\theta_\delta\eta s^2|J^+|/2}.$$
- So $\mathbb P\bigl(\sum_j(Z_j^\delta-M)_+>\eta s^2|J^+|\bigr)\le e^{-\theta_\delta\eta s^2|J^+|/2}$.

*Conclusion.* Steps 2 and 3 of §5 apply verbatim. There are seven exceptional events, each of probability at most
$e^{-c_1|J^+|}$. Outside them, (iii) and (7.1) give
$N^{\ge\delta}_S(R;F)<(\nu+7\eta)s^2|J^+|\le(\nu+\varepsilon)\operatorname{vol}S(R)$ for $R\ge R_0$. Since
$|J^+|\ge\operatorname{vol}S(R)/s^2$, the claim holds with $c=c_1/s^2$. $\square$

*Remark.* The only property of large components used is (i): a fixed grid detects them through zeros, and zeros on
a grid have exponential moments. Small components are the obstacle to R2 at speed $R^2$. A component of diameter
$<\delta$ can hide between the grid lines, and it costs only a tiny critical value.

## 8. R5: MEP_joint($c_1$) implies the upper tail at speed $R^2$

**Theorem 8.1.** If MEP_joint($c_1$) holds for some $c_1>0$, then Lemma U holds. Therefore, by [P, Theorem 1.5],
$$\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le7e^{-c\operatorname{vol}S(R)}\qquad
\text{for }R\ge R_0.$$

*Proof.* Apply MEP_joint($c_1$) with $L=1$, so that $\Lambda(c_i,1)=U_i$. This gives $D_1$, $C_3$ and $c_3$. Let
$D=\max(D_1,8)$.

*Step 1 (joint exponential tails).* We claim that for $D$-separated sets $A$ of unit boxes and integers $k_i\ge1$,
$$\mathbb P(T_i\ge k_i\ \forall i\in A)\le\prod_{i\in A}K_Ee^{-\kappa_Ek_i}.$$
Let $A_*=\max(4,144C_A^2c_1^2)$ and $b=1/(12C_A)$. For $k_i\ge k_1$, a large constant, put
$k_i'=\lfloor k_i/A_*\rfloor\ge1$ and $\eta_i=e^{-c_1\sqrt{k_i'}}$. Note that $c_1\sqrt{k_i'}\le\sqrt{k_i}/(12C_A)$
and $k_i'\le k_i/4$. Replace $\mathsf C_i$ of Proposition 4.1 by $\mathsf E_i=\{E_{\eta_i}(F;U_i)\ge k_i'\}$, and keep
$\mathsf G_i$ (with this $b$) and $\mathsf Z_i$.

Suppose none of $\mathsf G_i$, $\mathsf Z_i$, $\mathsf E_i$ occurs. Lemma 2.3 holds with
$d\le C_A(1+\sqrt{k_i}/(6C_A))$, so
$$N(F;\operatorname{int}U_i)<k_i'+2(d+1)^2\le\frac{k_i}4+4(C_A+1)^2+\frac{k_i}9<\frac{k_i}2\qquad
\text{for }k_i\ge k_1.$$
With fewer than $k_i/2$ boundary zeros, $T_i<k_i$.

The three joint bounds are:
- **$\mathsf G$:** super-exponentially small in $\sqrt{k_i}$, by Lemma 3.2(a); in particular at most
  $\prod K'e^{-k_i}$.
- **$\mathsf Z$:** at most $\prod4C_Z2^{-k_i/64}$, by Lemma 3.4.
- **$\mathsf E$:** at most $\prod C_3e^{-c_3k_i'}\le\prod C_3e^{c_3}e^{-c_3k_i/A_*}$. This is MEP_joint applied at
  $D_1$-separated centres, with integers $k_i'\ge1$ and $\eta_i\le e^{-c_1\sqrt{k_i'}}$.

The cube-root combination from the proof of Proposition 4.1 gives the claim.

*Step 2 (Lemma U).*
- Let $\theta=\kappa_E/2$ and $g(y)=e^{\theta y}-1$. Lemma 3.7 gives
  $\mathbb Ee^{\theta\sum_{i\in A}T_i}\le(1+K_E)^{|A|}$ for $D$-separated $A$.
- A general finite set $I\subset\mathbb Z^2$ splits into $\lceil D\rceil^2$ classes by residues modulo
  $\lceil D\rceil$, and each class is $D$-separated.
- Hölder's inequality gives $\mathbb Ee^{\theta_0\sum_{i\in I}T_i}\le(1+K_E)^{|I|}$ with
  $\theta_0=\theta/\lceil D\rceil^2$.

This is Lemma U, and [P, Theorem 1.5] applies. $\square$

The proof works for every $c_1>0$; a smaller $c_1$ only increases $A_*$.

## 9. Literature

I found no published result that proves R2, R3 or R4. Nor did I find any exponential upper tail, at any speed, for
the nodal component count of the planar Bargmann–Fock field.

**Lower tails only.**
- A. Rivera, H. Vanneuville, *Quasi-independence for nodal lines*, Ann. Inst. Henri Poincaré Probab. Stat. 55 (2019)
  1679–1711, arXiv:1711.05009.
  - Theorem 1.4 is a *lower* tail, $\mathbb P[N_0(s)/s^2\le c_{NS}-\varepsilon]\le C_0e^{-c_0s}$, for fields that
    include Bargmann–Fock.
  - The opening paragraph of their §5 says that upper concentration "seems to require some control of the tail of
    the density of nodal components", and that it was not even known whether this density is in $L^2$.
    Proposition 4.1 above supplies such control, as joint stretched-exponential tails.
- D. Beliaev, S. Muirhead, A. Rivera, *A covariance formula for topological events of smooth Gaussian fields*, Ann.
  Probab. 48 (2020) 2845–2893, arXiv:1811.08169. Corollary 1.6 ("Lower concentration for topological counts") and
  Corollary 2.18 (Kostlan ensemble) are lower tails only.
- [P], Theorem 1.1: lower tail at speed $R^2$. [P], Theorem 1.5: upper tail at speed $R^2$, conditional on Lemma U,
  which the paper states is open.

**Laws of large numbers, CLTs and moments.**
- M. McAuley, *Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association*,
  arXiv:2601.04002 (2026).
  - It proves a law of large numbers (Theorem 2.4), a CLT with variance asymptotics (Theorem 2.5), and a
    quantitative CLT (Theorem 2.8) for bounded level-set functionals, which include the component count.
  - [P, §1.4] describes its concentration bounds as two-sided $O(R^{-N})$ bounds obtained by the method of moments.
    They are not exponential. I did not find the numbered statement of these bounds in the version I read.
- D. Beliaev, M. McAuley, S. Muirhead, *A central limit theorem for the number of excursion set components of
  Gaussian fields*, arXiv:2205.09085. A CLT, with no exponential tail.
- L. Gass, M. Stecconi, *The number of critical points of a Gaussian field: finiteness of moments*, Probab. Theory
  Related Fields 190 (2024) 1167–1197, arXiv:2305.17586. Theorems 1.1–1.2 show that the number of critical points in
  a compact set has finite moments of all orders. This applies to the Bargmann–Fock field (their §1.1.3). These are
  moment bounds, not tail bounds, and they are not joint over separated boxes.

**Upper deviations far above the mean.**
- D. Gayet, J.-Y. Welschinger, *Exponential rarefaction of real curves with many components*, Publ. Math. IHÉS 113
  (2011) 69–96, arXiv:1005.3228. Theorem 1: for real sections of $L^d$ over a real projective surface,
  $\mu\{b_0\ge g+1-a(d)d\}\le Cd^6e^{-Dd/a(d)}$. This is an upper deviation only near the maximal (Harnack) count,
  which is of order $d^2$, far above the mean, which is of order $d$.
- D. N. Diatta, A. Lerario, *Low degree approximation of random polynomials*, Found. Comput. Math. 22 (2022),
  arXiv:1812.10137. Theorem 8 (numbering of arXiv v1): for Kostlan polynomials on $S^n$,
  $\mathbb P(b(Z(p))\ge\alpha d^n)\le\gamma_1e^{-\gamma_2d}$. Again the deviation level is a positive fraction of the
  maximal complexity $d^n$, not $(\nu+\varepsilon)$ times the mean, which is of order $d^{n/2}$.
- M. E. Lakshmi Priya, *Overcrowding estimates for zero count and nodal length of stationary Gaussian processes*,
  arXiv:2012.10857. Theorem 1.2 bounds the probability that the nodal length in a single box is far above its mean.
  This gives tails for the number of large components in one box, but no joint statement and no concentration.

**Exponential concentration for other ensembles.**
- M. E. Lakshmi Priya, *Concentration for the nodal component count of Gaussian Laplace eigenfunctions*, Ann. Inst.
  Henri Poincaré Probab. Stat. 62 (2026), arXiv:2012.10302, Theorem 1.6.
- F. Nazarov, M. Sodin (2009), random spherical harmonics.
- Y. Rozenshein (2017), arithmetic random waves.

These are two-sided exponential concentration results, but for ensembles of Laplace eigenfunctions, not for the
Bargmann–Fock field.

**Conclusion.** R2–R4 are not in the literature I could find. The closest statements are lower tails (RV19
Theorem 1.4, BMR20 Corollary 1.6, [P] Theorem 1.1) and near-maximal rarefaction for Kostlan polynomials (GW11
Theorem 1, Diatta–Lerario Theorem 8).

## 10. What is still missing for speed $R^2$

- **The smallest missing step.** By R5, the upper tail at speed $R^2$ follows from MEP_joint($c_1$) for any $c_1>0$.
  What is missing is therefore a joint exponential bound for the number of local extrema with tiny values:
  $$\mathbb P\bigl(E_{\eta_i}(F;U_i)\ge k_i\ \forall i\in A\bigr)\le\prod_iCe^{-ck_i}\qquad
  \text{for }\eta_i\le e^{-c_1\sqrt{k_i}}.$$
  Lemma 3.6 proves only the case "at least one tiny extremum", with the polynomial bound $\eta^{1/3}$. Since
  $\eta^{1/3}=e^{-c_1\sqrt k/3}$, this case is what produces the factor $e^{-c\sqrt k}$ in Proposition 4.1, and hence
  speed $R$.
- **The (LB2) route.** The route suggested in [P, §7.3] cannot work as stated, by R1. The term $\sup_U|u|$ must be
  replaced by the tiny-extrema count, as in Lemma 2.3.
- **Only small components obstruct.** R4 shows that components of diameter $\ge\delta$ already concentrate from above
  at speed $R^2$.
