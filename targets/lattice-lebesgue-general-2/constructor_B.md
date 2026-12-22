Curated by Paata Ivanisvili

# N223, third part. Sets with a boundary of dimension less than n: typical translates decide; several frequencies

Constructor A, 22 December 2026, started 09:45 PT, this version 09:57 PT. "The sheet" is `problems/N223-*/problem.tex`, [I] is `paper/lattice-lebesgue/main.tex` (version 4). A2 is `constructor_A2.md` (part 2). The question was the conjecture for wrong points as in J(a), J(b) of A2.

**Status: PARTIAL.** The conjecture for general $W$ is not touched. New are two reductions that use the invariance under sublattices more fully than before.

- **Transfer (Theorem B1).** If the boundary of $W$ has upper Minkowski dimension less than $n$, then a lower bound for *typical* translates of $N\,TW$, for any one linear map $T\in GL_n(\mathbb R)$, gives the bound for *all* translates of $NW$ and all large real $N$, with a power of $N$ in place of $N$. So for such sets the results of A2 on typical translates become results on the conjecture itself, and no rational direction is preferred.
- **Superlogarithmic growth (Theorem B2).** For every bounded $W\subset\mathbb R^n$, $n\ge2$, with $\lvert W\rvert>0$ and $\overline{\dim}_M\partial W<n$: $\inf_b\lVert\mathbb Z^n\cap(NW+b)\rVert/\ln N\to\infty$. Before, this was known for domains ([I], Theorem 1.8), and for general $W$ only under an unrefereed inverse theorem.
- **One direction (Theorem B3).** For $n=2$ and such $W$, (N) holds if in one direction $\omega\in S^1$, rational or not, the sections of positive length that contain no interval of length $\delta$ (up to null sets) have measure $O(\delta^{\gamma'})$. **One arc or corner (Theorem B4):** the area conditions of A2, Theorem Y′, at one arc or one corner in arbitrary position give (N). **One supporting line (Corollary B7):** a bounded domain with such a boundary satisfies (N) if in one direction its sections grow at least like a power of the distance from the supporting line. So in a counterexample of this kind *every* supporting line touches the domain in a tip that is thinner than every power.
- **Several frequencies (Theorem B5).** Quasi-periodic sets $\{k:(k/N,\,k\cdot\theta_1,\dots,k\cdot\theta_d)\in\mathcal U\}$ with Diophantine $(\theta_1,\dots,\theta_d)$ and an arbitrary window $\mathcal U\subset\mathbb R^n\times\mathbb T^d$ whose boundary has dimension less than $n+d$ satisfy the bound $c\ln^nN$ if the slices $\mathcal U^\sigma$ satisfy (N) for $\sigma$ in a set of positive measure, for example if $\mathcal U$ is semialgebraic; and they always have superlogarithmic growth. This extends item (vii) of the sheet from one frequency and windows $\{\sigma<F(x)\}$. Such sets have wrong points of almost constant density at almost all pairs of scales, as in J(b).

Consequence for a counterexample: Section 6.

---

# 1. Definitions and results

$e(t)=e^{2\pi it}$; $\lVert R\rVert=\int_{\mathbb T^n}\lvert\sum_{k\in R}e(k\cdot t)\rvert dt$ for finite $R\subset\mathbb Z^n$. A bounded $W\subset\mathbb R^n$ *satisfies (N)* with the constant $c>0$ if $\lVert\mathbb Z^n\cap(NW+b)\rVert\ge c\ln^nN$ for all real $N\ge N_0$ and all $b\in\mathbb R^n$. *Typical translates of $W$ satisfy the bound $f(N)$* if $\lvert\{b\in[0,1)^n:\lVert\mathbb Z^n\cap(NW+b)\rVert<f(N)\}\rvert\to0$ as $N\to\infty$. For a set $E$ in $\mathbb R^n$ or in $\mathbb R^n\times\mathbb T^d$ let $E_\eta$ be the set of all points at distance $\le\eta$ from $E$.

A bounded set $W\subset\mathbb R^n$ has a **regular boundary** with the exponent $\gamma\in(0,1]$ if there is $C_W$ with $\lvert(\partial W)_\eta\rvert\le C_W\eta^\gamma$ for $0<\eta\le1$. This holds for some $\gamma$ if and only if $\overline{\dim}_M\partial W<n$. Then $\lvert\partial W\rvert=0$, so $W$ is measurable.

**Theorem B1 (transfer).** Let $W\subset\mathbb R^n$ have a regular boundary with the exponent $\gamma$, let $T\in GL_n(\mathbb R)$ and $0<\kappa<\frac\gamma{n+\gamma}$, and let $f:[1,\infty)\to[0,\infty)$ be nondecreasing. If typical translates of $TW$ satisfy the bound $f(N)$, then there is $N_0$, which does not depend on $b$, with
$$\lVert\mathbb Z^n\cap(NW+b)\rVert\ge f(N^\kappa)\qquad\text{for all real }N\ge N_0\text{ and all }b\in\mathbb R^n .$$

*In particular* (with $T=I$) a set with a regular boundary satisfies (N) with some constant if and only if its typical translates satisfy a bound $c\ln^nN$ with some $c>0$.

**Theorem B2 (superlogarithmic growth).** Let $n\ge2$, and let $W\subset\mathbb R^n$ have a regular boundary and $\lvert W\rvert>0$. Then $\inf_{b\in\mathbb R^n}\lVert\mathbb Z^n\cap(NW+b)\rVert/\ln N\to\infty$ as $N\to\infty$.

For $n=2$, $W\subset\mathbb R^2$ and a unit vector $\omega$ let $\ell_u$, $u\in\mathbb R$, be the line parallel to $\omega$ at the signed distance $u$ from $0$, and for $\delta>0$ let $\tau_\omega(\delta)$ be the measure of the set of all $u$ for which $W\cap\ell_u$ has positive length but $\lvert I\setminus W\rvert>0$ for every segment $I\subset\ell_u$ of length $\delta$.

**Theorem B3 (one direction).** Let $W\subset\mathbb R^2$ have a regular boundary with the exponent $\gamma$ and $\lvert W\rvert>0$. Suppose that for some $\omega\in S^1$, $a\in(0,1]$ and $C',c'>0$
$$\tau_\omega(\delta)\le C'\exp\bigl(-c'(\ln\tfrac1\delta)^a\bigr)\qquad(0<\delta\le1).$$
Then there is $c>0$ with $\lVert\mathbb Z^2\cap(NW+b)\rVert\ge c(\ln N)^{1+a}$ for all large real $N$ and all $b$. For $a=1$, that is $\tau_\omega(\delta)=O(\delta^{\gamma'})$, this is (N).

**Theorem B4 (one arc or one corner, measured by area).** Let $W\subset\mathbb R^2$ have a regular boundary, and suppose that for some $T\in GL_2(\mathbb R)$ the set $TW$ satisfies the hypothesis of Theorem Y′(a) or of Theorem Y′(b) of A2. Then $W$ satisfies (N).

So the arc may have any tangent direction at $p_0$ ($T$ a rotation), and the corner may have any two independent sides.

**Corollary B7 (domains: one supporting line is enough).** Let $W\subset\mathbb R^2$ be a bounded domain (open and connected) with a regular boundary. Let $\nu\in S^1$, $u_-=\inf_{x\in W}\nu\cdot x$, and for $t>0$ let $\varrho_\nu(t)$ be the supremum of the lengths of the segments that are contained in $W\cap\{x:\nu\cdot x=u_-+t\}$. If for some $\nu$ there are $h>0$, $\gamma'>0$ and $C'$ with $\lvert\{t\in(0,h):\varrho_\nu(t)<\delta\}\rvert\le C'\delta^{\gamma'}$ for $0<\delta\le1$, then $W$ satisfies (N). For example, it is enough that $\varrho_\nu(t)\ge ct^A$ for small $t>0$, with some $c,A>0$ and one direction $\nu$.

So if (N) fails for a bounded domain with a regular boundary, then in *every* direction $\nu\in S^1$ the domain touches its supporting line only with parts that are thinner than every power: $\liminf_{t\to0}\varrho_\nu(t)t^{-A}=0$ for all $A$ and all $\nu$.

**Several frequencies.** Let $n,d\ge1$ and $\theta_1,\dots,\theta_d\in\mathbb R^n$. For $k\in\mathbb Z^n$ let $\Theta k=(k\cdot\theta_1,\dots,k\cdot\theta_d)\in\mathbb T^d$. Assume that for some $c_0>0$, $s\ge1$
$$\operatorname{dist}(l_1\theta_1+\dots+l_d\theta_d,\mathbb Z^n)\ge c_0\lvert l\rvert^{-s}\qquad\text{for all }l\in\mathbb Z^d\setminus\{0\}.\tag{D}$$
Let $\mathcal U\subset\mathbb R^n\times\mathbb T^d$ (the *window*) be contained in $B(0,D)\times\mathbb T^d$ and satisfy $\lvert(\partial\,\mathcal U)_\eta\rvert\le C_{\mathcal U}\eta^\gamma$ for $0<\eta\le1$, $0<\gamma\le1$. For $\sigma\in\mathbb T^d$ let $\mathcal U^\sigma=\{x:(x,\sigma)\in\mathcal U\}$. For $N>0$, $b\in\mathbb R^n$ and $\sigma_0\in\mathbb T^d$ let
$$R(N,b,\sigma_0)=\bigl\{k\in\mathbb Z^n:\ \bigl(\tfrac{k-b}N,\ \Theta k+\sigma_0\bigr)\in\mathcal U\bigr\}.$$

**Theorem B5.** (a) If $\mathcal U^\sigma$ satisfies (N), with a constant that may depend on $\sigma$, for all $\sigma$ in a set of positive outer measure, then there are $c>0$ and $N_0$ with $\lVert R(N,b,\sigma_0)\rVert\ge c\ln^nN$ for all real $N\ge N_0$, all $b$ and all $\sigma_0$.
(b) If $n\ge2$ and $\lvert\mathcal U\rvert>0$, then $\inf_{b,\sigma_0}\lVert R(N,b,\sigma_0)\rVert/\ln N\to\infty$.

**Corollary B6.** The conclusion of (a) holds if $\mathcal U$, viewed as a subset of $\mathbb R^n\times[0,1)^d$, is bounded, semialgebraic or subanalytic, or definable in a polynomially bounded o-minimal expansion of the real field, and has interior points.

*Examples.* Near $Nx$ the set $R(N,0,0)$ has the density $\lvert\{\sigma:(x,\sigma)\in\mathcal U\}\rvert$. So it can contain all lattice points of a ball of radius $\asymp N$ and have a halo of density between $0$ and $1$ around it. (1) $\{k:\{k\cdot\theta_1\}<F_1(\frac kN)\text{ or }\{k\cdot\theta_2\}<F_2(\frac kN)\}$ with piecewise polynomial $F_1,F_2$. (2) $\{k:\operatorname{dist}(\Theta k,\sigma_1)<F(\frac kN)\}$. (3) Different frequencies in different semialgebraic parts of the plane: $\{k:\frac kN\in P_i,\ \{k\cdot\theta_i\}<F_i(\frac kN)\text{ for some }i\}$.

## Ledger

| Claim | Tag |
|---|---|
| Theorem B1 | [proved], Section 2 |
| Theorem B2 | [proved], Section 3 (uses B1 and the proof of P1 of A2, written out for all $n$) |
| Theorems B3, B4, Corollary B7 | [proved], Section 4 (use B1; B4 uses Theorem Y′ of A2) |
| Theorem B5, Corollary B6 | [proved], Section 5 (B5(a) and B6 use [I], Theorems 1.5 and 1.7(2)) |
| (N) for all sets with a regular boundary | open, Section 6 |
| Numerical check of the two reductions (`code_A/transfer_check.py`) | evidence |

Known facts used: *(coset)* if $A$ is an integer matrix with $\det A\ne0$, $x_0\in\mathbb Z^n$ and $R\subset\mathbb Z^n$ is finite, then $\lVert\{m\in\mathbb Z^n:x_0+Am\in R\}\rVert\le\lVert R\rVert$ ([I], Lemma 2.3; sheet, 1(c)). *(unfolding)* For measurable $E\subset\mathbb R^n$ and $\lambda>0$: $\int_{[0,1)^n}\#\{m\in\mathbb Z^n:\frac{m-b}\lambda\in E\}\,db=\lambda^n\lvert E\rvert$. The inequality of McGehee, Pigno and Smith with the constant $C_0$.

---

# 2. Proof of Theorem B1

The constants $C_1,C_2,\dots$ depend on $W$, $T$, $n$, $\gamma$, but not on $N$ and $b$. Let $V=TW$. Since $\partial V=T\partial W$, $\lvert(\partial V)_\eta\rvert\le C_1\eta^\gamma$ for $0<\eta\le1$ (enlarge the constant).

*The lattice.* Let $H=\lfloor N^{1-\kappa}\rfloor$ and $\lambda=\frac NH$; so $N^\kappa\le\lambda\le2N^\kappa$ for large $N$. Let $A$ be an integer matrix such that all entries of $A-HT^{-1}$ have modulus $\le\frac12$. Then $A=HT^{-1}(I+F)$ with $F=\frac1HT(A-HT^{-1})$, $\lVert F\rVert\le\frac{C_2}H$. For large $N$, $A$ is invertible and $\lVert A^{-1}\rVert\le\frac{C_3}H$. For $b\in\mathbb R^n$ and $x_0\in\mathbb Z^n$ let $b_{x_0}=A^{-1}(b-x_0)$. As $NA^{-1}=\lambda(I+F)^{-1}T$,
$$\{m\in\mathbb Z^n:x_0+Am\in NW+b\}=\mathbb Z^n\cap\bigl(\lambda(I+F)^{-1}V+b_{x_0}\bigr).\tag{2.1}$$
By the coset fact the norm of this set is at most $\lVert\mathbb Z^n\cap(NW+b)\rVert$, for every $x_0$.

*Comparison.* Let $b''\in\mathbb R^n$. The points $b_{x_0}$, $x_0\in\mathbb Z^n$, form a translate of the lattice $A^{-1}\mathbb Z^n$, which has a basis of vectors of length $\le\frac{C_3}H$. So there is $x_0$ with $\lvert b_{x_0}-b''\rvert\le\frac{C_4}H$. For $m\in\mathbb Z^n$ let
$$p_m=(I+F)\frac{m-b_{x_0}}\lambda,\qquad p'_m=\frac{m-b''}\lambda .$$
Then $m$ belongs to the set (2.1) if and only if $p_m\in V$, and $m\in\mathbb Z^n\cap(\lambda V+b'')$ if and only if $p'_m\in V$. Let $V\subset B(0,D)$. If $\lvert p'_m\rvert\ge2D+2$, then $p_m,p'_m\notin V$ for large $N$. If $\lvert p'_m\rvert<2D+2$, then $\lvert p_m-p'_m\rvert\le\frac{C_5}H$. If in addition $p'_m\notin(\partial V)_{C_5/H}$, then the segment from $p_m$ to $p'_m$ does not meet $\partial V$, and $p_m\in V\iff p'_m\in V$. Hence: *if no $m\in\mathbb Z^n$ satisfies $\frac{m-b''}\lambda\in(\partial V)_{C_5/H}$, then the set (2.1) is equal to $\mathbb Z^n\cap(\lambda V+b'')$.*

*Choice of $b''$.* By unfolding, the $b''\in[0,1)^n$ for which such an $m$ exists have measure at most
$$\lambda^n\lvert(\partial V)_{C_5/H}\rvert\le C_6\lambda^nH^{-\gamma}\le C_7N^{n\kappa-\gamma(1-\kappa)}\to0,$$
because $\kappa(n+\gamma)<\gamma$. Since typical translates of $V$ satisfy the bound $f$ and $\lambda\to\infty$, the $b''\in[0,1)^n$ with $\lVert\mathbb Z^n\cap(\lambda V+b'')\rVert<f(\lambda)$ have measure $o(1)$. So for $N\ge N_0$, where $N_0$ does not depend on $b$, there is $b''$ outside of both sets. With the corresponding $x_0$
$$\lVert\mathbb Z^n\cap(NW+b)\rVert\ge\lVert\mathbb Z^n\cap(\lambda V+b'')\rVert\ge f(\lambda)\ge f(N^\kappa).\qquad∎$$

*Remarks.* 1. The "only if" part of the statement after Theorem B1 is trivial. 2. For $T=I$ one can take $A=H\cdot I$; then $F=0$ and (2.1) consists of translates of the same set $W$ at the scale $\lambda$. This is the whole point: *restriction to a class modulo $H$ changes the scale and the translation, but not the set.* 3. The boundary has to be regular only at the single scale $\frac{C_5}H$, for each $N$.

# 3. Proof of Theorem B2

By Theorem B1 with $T=I$, applied to $f(N)=K\ln N$ for every $K>0$, it is enough to show: *for every bounded measurable $W\subset\mathbb R^n$, $n\ge2$, with $\lvert W\rvert>0$ and every $K>0$, typical translates of $W$ satisfy the bound $K\ln N$.* Then $\lVert\mathbb Z^n\cap(NW+b)\rVert\ge K\kappa\ln N$ for all $b$ and all large $N$, and $K$ is arbitrary. For $n=2$ this is Theorem P1 of A2. For $n\ge3$ the proof is the same; here it is.

Write $x=(u,x')\in\mathbb R\times\mathbb R^{n-1}$, $b=(b_1,b')$, $W_u=\{x':(u,x')\in W\}$, $f(u)=\lvert W_u\rvert$. The fibre of $R=\mathbb Z^n\cap(NW+b)$ over $k_1\in\mathbb Z$ is $R_{k_1}=\{l\in\mathbb Z^{n-1}:\frac{l-b'}N\in W_{u(k_1)}\}$ with $u(k_1)=\frac{k_1-b_1}N$. A finite set $A\subset\mathbb Z^{n-1}$ with $m\ge1$ points has $\lVert A\rVert\ge C_0\ln(m+1)$: the norm of a trigonometric polynomial $P$ on $\mathbb T^{n-1}$ is the limit of the norms of $t\mapsto P(t,Mt,\dots,M^{n-2}t)$ for $M\to\infty$. So Lemma 2 of A2 holds for $R$: *if $R$ has $M_1$ nonempty fibres over $\mathbb Z$, of which at most $b_*$ have fewer than $m$ points, then $\lVert R\rVert\ge C_0^2\ln m\,\ln\frac{M_1}{b_*+3}$.* Its proof applies the inequality of McGehee, Pigno and Smith in the first variable, from both ends, and uses only this lower bound for the fibres.
For $0<\delta<1$ let $G_\delta=\{f>\delta\}$ and $J_\delta=\{0<f\le\delta\}$, and let $m=\frac12\delta N^{n-1}$. For almost every $b$ the fibres with $f(u(k_1))=0$ are empty. The expected number of the $k_1$ with $u(k_1)\in J_\delta$ is $N\lvert J_\delta\rvert$. The Riemann sums $N^{-(n-1)}\sum_{l\in\mathbb Z^{n-1}}h(\frac{l-y}N)$ converge to $\int h$ in $L^1([0,1)^{n-1},dy)$ for every $h\in L^1(\mathbb R^{n-1})$ (density of continuous functions). With $h=1_{W_u}$ and dominated convergence the expected number of the $k_1$ with $u(k_1)\in G_\delta$ and $\#R_{k_1}<m$ is $o(N)$, and the number of all $k_1$ with $u(k_1)\in G_\delta$ is $N\lvert G_\delta\rvert+o(N)$ in probability. So for $\zeta\in(0,1)$, with probability $\ge1-\zeta-o(1)$, $b_*\le(\frac{\lvert J_\delta\rvert}\zeta+\zeta)N$ and $M_1\ge\frac12\lvert G_\delta\rvert N$, and then
$$\lVert R\rVert\ge C_0^2\,\ln\frac{\delta N^{n-1}}2\,\ln\frac{\lvert G_\delta\rvert/2}{\lvert J_\delta\rvert/\zeta+\zeta+3/N}.$$
As $\delta\to0$, $\lvert G_\delta\rvert\to\varpi:=\lvert\{f>0\}\rvert>0$ and $\lvert J_\delta\rvert\to0$. Choose $\zeta$ with $\ln\frac\varpi{12\zeta}\ge\frac{2K}{C_0^2}$ and then $\delta$ with $\lvert J_\delta\rvert\le\zeta^2$, $\lvert G_\delta\rvert\ge\frac\varpi2$. For large $N$ the right side is $\ge2K\ln\frac{\delta N^{n-1}}2\ge K\ln N$. As $\zeta$ can be arbitrarily small, typical translates satisfy the bound $K\ln N$. ∎

# 4. Proof of Theorems B3 and B4

*B4.* By Theorem Y′ of A2 typical translates of $TW$ satisfy the bound $10^{-3}\ln^2N$. Apply Theorem B1. ∎

*B3.* Let $T$ be the rotation with $T\omega=e_2$ and $V=TW$. In the notation of A2, 2.1, for $V$: $\tau(\delta):=\tau_\omega(\delta)=\lvert\{u:\lvert V_u\rvert>0,\varrho(u)<\delta\}\rvert$. We show that typical translates of $V$ satisfy the bound $c_1(\ln N)^{1+a}$ with some $c_1>0$; then Theorem B1 gives the assertion with $c=c_1\kappa^{1+a}$. Let $R=\mathbb Z^2\cap(NV+b)$ and $\delta=N^{-1/2}$. As in A2, 2.3, almost surely every nonempty column of $R$ with fewer than $\frac14N^{1/2}$ points has $\lvert V_{u(k_1)}\rvert>0$ and $\varrho(u(k_1))<\delta$, for large $N$. The expected number of these columns is at most $N\tau(\delta)$. By Markov's inequality there are at most $N\tau(\delta)^{1/2}$ of them with probability $\ge1-\tau(\delta)^{1/2}\to1$. Since $\tau(\delta_0)<\lvert\{u:\lvert V_u\rvert>0\}\rvert$ for some $\delta_0>0$, $R$ has at least $c_2N$ nonempty columns with probability $1-o(1)$, $c_2>0$, as in A2, 2.3. By Lemma 2 of A2, with probability $1-o(1)$,
$$\lVert R\rVert\ge C_0^2\ln\frac{N^{1/2}}4\ln\frac{c_2N}{N\tau(\delta)^{1/2}+3}.$$
If $N\tau(\delta)^{1/2}\ge3$, the second logarithm is at least $\frac12\ln\frac1{\tau(\delta)}+\ln\frac{c_2}2\ge\frac{c'}2(\frac12\ln N)^a-C$; otherwise it is at least $\ln\frac{c_2N}6$. In both cases $\lVert R\rVert\ge c_1(\ln N)^{1+a}$ for large $N$, with a suitable $c_1>0$, since $0<a\le1$. ∎

*B7.* Let $T$ be a rotation with $T\nu=e_1$ and $V=TW$. By Theorem B1 it is enough to show that typical translates of $V$ satisfy a bound $c\ln^2N$, $c>0$. The projection of $V$ to the first axis is an open interval $(u_-,u_+)$, since $V$ is connected. The function $\varrho_\nu$ is positive on $(0,u_+-u_-)$, and it is lower semicontinuous, because a compact segment in the open set $V$ can be moved a little. So $\varrho_\nu\ge\varrho_0>0$ on $[h,\frac12(u_+-u_-)]$ (we may assume that $h$ is small). Let $R=\mathbb Z^2\cap(NV+b)$, and let $N$ be so large that $N^{-1/2}<\varrho_0$. Consider the $k_1\in\mathbb Z$ with $0<\frac{k_1-b_1}N-u_-\le\frac12(u_+-u_-)$. There are at least $c_2N$ of them, and their columns come first in the order from the left. A column with $\varrho_\nu\ge N^{-1/2}$ has at least $\frac12N^{1/2}$ points, for large $N$. The expected number of the other $k_1$ in question is at most $C'N^{1-\gamma'/2}$, so with probability $1-o(1)$ there are at most $N^{1-\gamma'/4}$ of them. By the inequality of McGehee, Pigno and Smith in the first variable and for the columns,
$$\lVert R\rVert\ge C_0\sum_j\frac{\lVert R_{(j)}\rVert}j\ge C_0^2\ln(\tfrac12N^{1/2})\sum_{N^{1-\gamma'/4}<j\le c_2N}\frac1j\ge c\ln^2N$$
for large $N$, with probability $1-o(1)$. (Among the first $J_0\ge c_2N$ numbers $k_1$ at most $b_*\le N^{1-\gamma'/4}$ are bad. The place of a good column among the nonempty columns is at most its place among these $k_1$. So the sum of $\frac1j$ over the good columns is at least $\sum_{b_*<j\le J_0}\frac1j$.) If $\varrho_\nu(t)\ge ct^A$ for $0<t<h$, then $\varrho_\nu(t)<\delta$ implies $t<(\delta/c)^{1/A}$, and the hypothesis holds with $\gamma'=\frac1A$ (decrease $\gamma'$ to at most $1$ if necessary). ∎

# 5. Proof of Theorem B5 and Corollary B6

The constants $C,C_1,\dots$ do not depend on $N$, $b$, $\sigma_0$. $N$ is large. Let
$$\beta=\frac1{8(s+d)}\le\frac1{16},\qquad\lambda=N^\beta,\qquad K=\lfloor N^{1/2}\rfloor,\qquad\varrho=N^{-3\beta}.$$

**Step 1 (equidistribution).** *For all $x\in\mathbb Z^n$ and $\sigma\in\mathbb T^d$ there is $k\in x+\{0,\dots,K-1\}^n$ with $\Theta k\in\sigma+(-\frac\varrho2,\frac\varrho2)^d$.* Let $\psi_0\in C_c^\infty((-\frac12,\frac12))$, $\psi_0\ge0$, $\int\psi_0=1$, and let $\psi$ be the function on $\mathbb T^d$ with $\psi(\sigma+y)=\prod_j\varrho^{-1}\psi_0(y_j/\varrho)$ for $\lvert y_j\rvert\le\frac12$. Then $\int\psi=1$ and $\lvert\hat\psi(l)\rvert\le C(1+\varrho\lvert l\rvert)^{-(s+d+1)}$. For $l\ne0$ let $\theta^l=\sum_jl_j\theta_j\in\mathbb R^n$. By (D) one coordinate of $\theta^l$ has at least the distance $c_0n^{-1/2}\lvert l\rvert^{-s}$ from $\mathbb Z$. So the geometric sums give
$$\Bigl\lvert\sum_{k\in x+\{0,\dots,K-1\}^n}e(k\cdot\theta^l)\Bigr\rvert\le K^{n-1}\frac{n^{1/2}\lvert l\rvert^s}{2c_0}.$$
If there were no such $k$, then $0=K^{-n}\sum_k\psi(\Theta k)$, hence
$$1\le\sum_{l\ne0}\lvert\hat\psi(l)\rvert\,\frac{C\lvert l\rvert^s}K\le\frac{C_1\varrho^{-(s+d)}}K=\frac{C_1N^{3/8}}K,$$
which is false for large $N$.

**Step 2 (a lattice of almost periods).** By Step 1 there are $w_i\in\lfloor\frac N\lambda\rfloor e_i+\{0,\dots,K-1\}^n$ and $d_i\in\mathbb R^d$, $i=1,\dots,n$, with $\Theta w_i=d_i$ mod $\mathbb Z^d$ and $\lvert d_i\rvert\le C\varrho$. Let $A$ be the matrix with the columns $w_i$. Then $A=\frac N\lambda(I+E)$ with $\lVert E\rVert\le C\frac{(K+1)\lambda}N\le CN^{-7/16}$.

**Step 3 (a good slice).** *For almost every $\sigma\in\mathbb T^d$ there is $C_\sigma$ such that $\lvert\{x:(x,\sigma)\in(\partial\,\mathcal U)_\eta\}\rvert\le C_\sigma\eta^{\gamma/2}$ for $0<\eta\le1$.* For $\eta=2^{-j}$ the $\sigma$ for which the left side exceeds $2^{-j\gamma/2}$ have measure $\le C_{\mathcal U}2^{-j\gamma/2}$, by Fubini's theorem; use the lemma of Borel and Cantelli, and the monotonicity in $\eta$ for the other $\eta$. We fix such a $\sigma_*$; further conditions on $\sigma_*$ follow in Steps 5 and 6.

**Step 4 (comparison with the slice).** By Step 1 there is $a\in\lfloor b\rfloor+\{0,\dots,K-1\}^n$ with $\Theta a+\sigma_0\in\sigma_*+(-\frac\varrho2,\frac\varrho2)^d$. Let $R=R(N,b,\sigma_0)$ and
$$S=\{m\in\mathbb Z^n:a+Am\in R\},\qquad S_*=\mathbb Z^n\cap\lambda\,\mathcal U^{\sigma_*}.$$
By the coset fact $\lVert R\rVert\ge\lVert S\rVert$. *Claim: $S$ and $S_*$ differ in at most $C_2\lambda^{n-\gamma/2}$ points.* For $k=a+Am$ we have $\frac{k-b}N=\frac{a-b}N+(I+E)\frac m\lambda$ and $\Theta k+\sigma_0=\Theta a+\sigma_0+\sum_im_id_i$. If $\lvert m\rvert>2D\lambda$, then $\lvert\frac{k-b}N\rvert\ge\frac32D-CN^{-1/2}>D$, so $m\notin S$ and $m\notin S_*$ (we may assume $D\ge1$). Let $\lvert m\rvert\le2D\lambda$. Then the distance of the points $(\frac{k-b}N,\Theta k+\sigma_0)$ and $(\frac m\lambda,\sigma_*)$ in $\mathbb R^n\times\mathbb T^d$ is at most
$$C\bigl(N^{-1/2}+N^{-7/16}+\varrho+\lambda\varrho\bigr)\le C_3N^{-2\beta}=C_3\lambda^{-2}.$$
If $m$ belongs to exactly one of $S$, $S_*$, then a shortest segment between these two points meets $\partial\,\mathcal U$, and so $(\frac m\lambda,\sigma_*)\in(\partial\,\mathcal U)_{C_3\lambda^{-2}}$. The cubes $\frac m\lambda+[0,\frac1\lambda)^n$ are disjoint, and for all points $x$ of the cube of such an $m$ we have $(x,\sigma_*)\in(\partial\,\mathcal U)_{C_4/\lambda}$. By Step 3 there are at most $\lambda^nC_{\sigma_*}(C_4/\lambda)^{\gamma/2}$ such $m$.

**Step 5 (proof of (a)).** The set of the $\sigma$ for which $\mathcal U^\sigma$ satisfies (N) has positive outer measure; so we can choose $\sigma_*$ in it. Let $c_1$ be the constant of $\mathcal U^{\sigma_*}$. By Step 4 and the stability theorem [I, Theorem 1.5], applied to $W_0=\mathcal U^{\sigma_*}$, to $\lambda$ in place of $N$ and with $\varepsilon=\frac\gamma4$, $\lVert S\rVert\ge c_1(\frac\gamma{8n})^n\ln^n\lambda$ for large $N$. So $\lVert R\rVert\ge c_1(\frac{\gamma\beta}{8n})^n\ln^nN$. ∎

**Step 6 (proof of (b)).** If $x\in\partial(\mathcal U^\sigma)$, then $(x,\sigma)\in\partial\,\mathcal U$. So for almost every $\sigma$ the slice $\mathcal U^\sigma$ has a regular boundary with the exponent $\frac\gamma2$. By Fubini's theorem $\lvert\mathcal U^\sigma\rvert>0$ on a set of positive measure ($\mathcal U$ is measurable, since $\lvert\partial\,\mathcal U\rvert=0$). We choose $\sigma_*$ with both properties and with the property of Step 3. Let $H=\lceil\lambda^{1-\gamma/(4n)}\rceil$. As $H^n\ge\lambda^{n-\gamma/4}$ is larger than the number in Step 4, some class $x_0+H\mathbb Z^n$ contains no point of $S\triangle S_*$, and by the coset fact
$$\lVert R\rVert\ge\lVert S\rVert\ge\Bigl\lVert\mathbb Z^n\cap\Bigl(\frac\lambda H\,\mathcal U^{\sigma_*}-\frac{x_0}H\Bigr)\Bigr\rVert .$$
Here $\frac\lambda H\ge\frac12\lambda^{\gamma/(4n)}=\frac12N^{\beta\gamma/(4n)}$. By Theorem B2 for $\mathcal U^{\sigma_*}$ the right side divided by $\ln\frac\lambda H$ tends to $\infty$, uniformly in $x_0$. ∎

**Proof of Corollary B6.** The boundary of $\mathcal U$ in $\mathbb R^n\times\mathbb T^d$ is contained in the union of the boundary in $\mathbb R^{n+d}$ and of the faces $\{\sigma_j=0\}$ (with $\lvert x\rvert\le D$). The boundary of a definable set is definable and has no interior points, so $\lvert(\partial\,\mathcal U)_\eta\rvert\le C\eta$ by [I, Lemma 6.1] (covering by $C\eta^{-(n+d-1)}$ cubes of side $\eta$). Let $B\times B'\subset\mathcal U$ with balls $B\subset\mathbb R^n$, $B'\subset(0,1)^d$. For $\sigma\in B'$ the slice $\mathcal U^\sigma$ is bounded, definable in the same structure and has interior points. By [I, Theorem 1.7(2)] it satisfies (N). So (a) applies. ∎

*Remarks.* 1. For $d=1$ and $\mathcal U=\{(x,\sigma):0\le\sigma<F(x)\}$ with a Hölder continuous $F$ this is item (vii) of the sheet: the slices are the superlevel sets $\{F>\sigma\}$, and they satisfy (N) for almost every $\sigma$ by item (viii). (The constant obtained here depends on $F$.) 2. If the frequencies satisfy a relation $l\cdot\theta\in\mathbb Z^n$, then $\Theta k$ is equidistributed in a proper closed subgroup of $\mathbb T^d$, and the slices with $\sigma$ in this subgroup decide. In the extreme case $\Theta=0$ the set is $\mathbb Z^n\cap(N\mathcal U^{\sigma_0}+b)$, an arbitrary set. 3. *Uniformity.* The proof uses only $c_0$ and $s$ from (D). So $\theta_1,\dots,\theta_d$ may depend on $N$, as long as (D) holds with fixed $c_0$ and $s$; $c$ and $N_0$ depend on $\mathcal U,n,d,c_0,s$ only.

# 6. What this says about a counterexample

Let $W\subset\mathbb R^2$ be a bounded set with $\lvert W\rvert>0$ for which (N) fails for every constant.

1. **If $\partial W$ has dimension less than $2$**, then the failure is seen by typical translates, at all scales $\lambda=N^\kappa$, and for all linear images $TW$ at once. By B3 in *every* direction $\omega\in S^1$ the thin sections have a measure that is not $O(\delta^{\gamma'})$, for any $\gamma'$. By B4 there is no arc and no corner, in any position, at which the area density of the wrong points tends to $0$. One exponentially thin cusp makes the first condition true for all directions except the direction of its axis, and two cusps with different axes for all directions. So the first condition alone is not rare; it is the combination with the second one that is restrictive. If $W$ is a domain, then by B7 all its supporting lines touch it in tips that are thinner than every power.
 *A model case that I cannot treat:* a planar John domain whose boundary is a fractal without rectifiable parts, to which cusps $\{\lvert y\rvert<t^{A_i}\}$ with exponents $A_i\to\infty$ are attached at a dense set of boundary points, in all directions and at all scales. Without the cusps (N) holds, because thin sections are rare. With them every direction has thin sections at a rate slower than every power, and there is no arc or corner. If the cusps are exponentially thin, at most $Kh^{-A}$ of them longer than $h$, and if the domain has a locally exposed point away from the long ones, then a window that shrinks slowly with $N$ should still work, as in Section 5 of `audit_hostile_A.md`; I have not checked this.
2. **If $\partial W$ has dimension $2$** (this includes all sets that are soft at infinitely many scales, as in Theorem M of A2, if the soft layers do not shrink at a power rate), then the restriction to a class modulo $H$ gives sets that really depend on the class. By B5 softness that comes from finitely many fixed frequencies and a regular window is harmless. What remains is softness in which the number of the frequencies grows with $N$, or in which the frequencies depend on the place in a way that is not piecewise constant.

I do not see how to go further with the present tools. In particular I have no proof of (N) for all sets with a regular boundary. This looks like the right next problem, because for these sets everything reduces to one question on typical translates, and because they are never soft: for small $\eta$ all squares of side $\eta$ except a part of area $O(\eta^\gamma)$ lie in $W$ or in its complement.

# 7. Literature

- Restriction to classes modulo $H$ is standard (Liflyand 2006; [I], Lemma 2.3); [I] uses it for stability under $N^{n-\varepsilon}$ changed points. The use in B1, namely that the classes run through a net of translates of the same set, so that a bound in measure becomes a bound for all translates, is new as far as I can tell. The approximation of $T^{-1}$ by integer matrices is used in [I] for rotations (Section 5 there).
- Superlogarithmic growth: known for domains ([I], Theorem 1.8), and for all bounded sets with interior points under the inverse theorem of an unrefereed preprint (arXiv:2612.03970; see [I], Section 1.4).
- Quasi-periodic sets with one frequency: [I], Theorem 1.10. The lattice of almost periods in B5 is taken from its proof; new are several frequencies, general windows and the reduction to one fixed slice.
- A. Burgin, J. Mao, arXiv:2609.26619 (unrefereed preprint, opened): sets with small norm contain no large subsets that are Freiman isomorphic to sets of lattice points on a sphere. No result on dilates of irregular sets. They quote the results for polyhedra and balls and do not mention the conjecture.
- Searches today 09:53–09:54 PT (web 2, arXiv 5: Lebesgue constants with translates, with Minkowski dimension, quasicrystals, Bohr sets) found nothing closer.

# 8. Where an auditor should attack

1. B1: the identity (2.1) and $NA^{-1}=\lambda(I+F)^{-1}T$; the choice of $x_0$ for given $b''$; that equality of the two sets needs only that no $\frac{m-b''}\lambda$ is close to $\partial V$; the exponent $\kappa<\frac\gamma{n+\gamma}$. 2. B2: Lemma 2 of A2 for fibres in $\mathbb Z^{n-1}$; Riemann sums in dimension $n-1$. 3. B3: $\tau(\delta)\to0$ and the number of nonempty columns. B7: only the columns at one end matter, because a connected set has no empty or thin sections in the middle. 4. B5, Step 1: the bump and the sum over $l$; Step 4: the distance estimate, in particular $\lambda\varrho=\lambda^{-2}$; Step 6: the class without wrong points. 5. B6: the boundary in $\mathbb T^d$ and the use of [I, Theorem 1.7(2)] for slices.

# 9. Proposed text for the sheet

```latex
\item[(xv)] \emph{Sets with a boundary of dimension less than $n$.} Let $W\subset\R^n$ be bounded, $|W|>0$, and let the upper Minkowski dimension of $\partial W$ be less than $n$. (a) If $T\in GL_n(\R)$ and typical translates of $TW$ satisfy a bound $c\ln^nN$ with some $c>0$, then $W$ satisfies (N). So for these sets typical translates decide. (b) If $n\ge2$, then $\inf_b\|\Z^n\cap(NW+b)\|/\ln N\to\infty$. (c) Let $n=2$. If for one direction the sections of $W$ in this direction that have positive length, but contain no interval of length $\delta$ up to a null set, have measure $O(\delta^{\gamma'})$ for some $\gamma'>0$, then $W$ satisfies (N). The direction need not be rational. (d) A bounded domain in the plane with such a boundary satisfies (N) if for one $\nu\in S^1$ its sections by the lines $\nu\cdot x=\inf_W\nu\cdot x+t$ contain segments of length at least $ct^A$ for all small $t>0$, with some $c,A>0$. \emph{Idea:} the lattice points of $NW+b$ in a class modulo an integer $H$ form the set $\Z^n\cap(\frac NHW+\frac{b-x_0}H)$ in suitable coordinates. This is a translate of the same set at a smaller scale, and if the boundary is regular, then the available translates represent all translates.
\item[(xvi)] \emph{Quasi-periodic sets with several frequencies.} Let $\theta_1,\dots,\theta_d\in\R^n$ satisfy $\operatorname{dist}(l_1\theta_1+\dots+l_d\theta_d,\Z^n)\ge c_0|l|^{-s}$ for all $l\in\Z^d\setminus\{0\}$, and let $\mathcal U\subset\R^n\times[0,1)^d$ be bounded, semialgebraic or subanalytic, with interior points. Then the sets of all $k\in\Z^n$ for which $(k/N,\{k\cdot\theta_1\},\dots,\{k\cdot\theta_d\})\in\mathcal U$ have norm at least $c\ln^nN$ for all large real $N$, with some $c>0$. For arbitrary bounded $\mathcal U$ of positive measure with a boundary of dimension less than $n+d$ the norms divided by $\ln N$ tend to infinity if $n\ge2$.
```

## Errata after the audit (22 December 2026, PT)

The text above is unchanged (its md5 was a3f5df876c4e772825d642c6ba7633c4). Items 1–7 are the fixes F1–F7 of `audit_hostile_B.md`, Section 4; items 8–10 come from both checks (`audit_hostile_B.md`, `blind_reconstruction_B.md`). No theorem and no proof changes. Section 9 is superseded by the sheet N223, items (xii) and (xiii).

1. (F1; status, text after B7, Section 6.1) "every supporting line touches the domain in a tip that is thinner than every power" says too much. Read: for every $\nu\in S^1$ and all $h,\gamma'>0$ the measure of the $t\in(0,h)$ for which the section at the distance $t$ from the supporting line contains no segment of length $\delta$ is not $O(\delta^{\gamma'})$; in particular $\liminf_{t\to0}\varrho_\nu(t)t^{-A}=0$ for all $A$. For other small $t$ the section may be long.
2. (F2; status, Section 7) [I, Theorem 1.8] covers more than domains: all bounded sets with interior points for which $\overline{\pi_\xi(W)}\setminus\pi_\xi(\operatorname{int}W)$ is a null set for one primitive $\xi$, without a condition on the boundary. Neither this theorem nor B2 contains the other.
3. (F3; examples after B6) Assume $F_i\ge0$ with compact support, not all $\equiv0$, and in (3) bounded $P_i$.
4. (F4; Section 9, (xvi)) Add "with some $c_0>0$ and $s\ge1$", and the uniformity in the translations.
5. (F5; Section 6.1, first sentence) Read: if $\lVert\mathbb Z^2\cap(NW+b)\rVert\le\varepsilon\ln^2N$ for one $b$, then at the scale $\lambda=N/\lfloor N^{1-\kappa}\rfloor$ all translates of $TW$, except a set of small measure, have norm at most $\varepsilon\ln^2N$, for every fixed $T\in GL_2(\mathbb R)$.
6. (F6; B7, Section 7) For $\nu$ parallel to a lattice vector the example $\varrho_\nu(t)\ge ct^A$ is item (ix)(a) of the sheet, where $\partial W$ is arbitrary.
7. (F7; Section 6.1) "One exponentially thin cusp makes the first condition true for all directions except the direction of its axis, and two cusps … for all directions" is false: a line through a cusp may also cross the body of the set in a long segment. Read: for all directions $\omega$ for which the lines parallel to $\omega$ near the tip meet $W$ only in the cusp.
8. (B1) "nondecreasing" can be omitted: take $\lambda=N^\kappa$ and an integer matrix $A$ nearest to $\frac N\lambda T^{-1}$ (`blind_reconstruction_B.md`, Section 1; proof on the sheet).
9. (B7) $W$ need not be open or connected.
10. (B5) Every $\kappa<\gamma/((n+\gamma)(s+d+1))$ is admissible, and the stability theorem is not needed (`blind_reconstruction_B.md`, 5.2; proof on the sheet).
