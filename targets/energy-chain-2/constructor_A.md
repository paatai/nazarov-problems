Curated by Paata Ivanisvili

# Constructor A, target energy-chain-2: a uniform bound for Nazarov's energy-preserving chain

Problem N235 (catalog id W001-Q7; F. Nazarov, "Unsolved problems", problem 7). Second pass. Started 22 December 2026, 02:05 PT; this
version: see `MAIN_READY.txt`.

**Status: PROVED.** For every measurable forcing $0\le f\le1$ and all data $0\le u_j(0)\le1$ the solution of
$u_0'=f-u_0u_1$, $u_j'=u_{j-1}^2-u_ju_{j+1}$ satisfies $\sup_{j,t}u_j(t)\le C$ with an absolute constant $C$. This answers the question of the
sheet in the affirmative (existence of an absolute constant).
*Not claimed:* any explicit value of $C$. Nazarov wrote "$u_j(t)\le100$, say". The constant that comes out of the proof is absolute, but
astronomically large, because the proof starts to work only at a very large scale $\ell_0$; no attempt was made to reduce it.

## 1. Claims

> **Setting.** $f:[0,\infty)\to[0,1]$ is measurable, and $(u_j)_{j\ge0}$ is the solution of
> $$u_0'=f-u_0u_1,\qquad u_j'=u_{j-1}^2-u_ju_{j+1}\ (j\ge1),\qquad 0\le u_j(0)\le1\ (j\ge0). \tag{1.1}$$
> A solution is a family of locally absolutely continuous functions that satisfies the equations for a.e. $t$ and is bounded on finite time
> intervals, uniformly in $j$. It exists, is unique and is nonnegative (first pass; short proof in Section 4).
>
> **Theorem 1.** There is an absolute constant $C$ such that $\sup_{j\ge0,\,t\ge0}u_j(t)\le C$ for every such $f$ and all such data.
>
> **Corollary 2.** (a) If $0\le f\le M^2$ and $0\le u_j(0)\le M$ for some $M>0$, then $\sup_{j,t}u_j(t)\le CM$.
> (b) The two-sided chain $u_j'=u_{j-1}^2-u_ju_{j+1}$, $j\in\mathbb Z$, with data $0\le u_j(0)\le M$ has a unique solution that is bounded on
> finite time intervals, and $\sup_{j\in\mathbb Z,\,t\ge0}u_j(t)\le CM$.
>
> **Proposition 3 (ring).** Let $N\ge2$, indices modulo $N$, $u_k'=u_{k-1}^2-u_ku_{k+1}$, $u_k(0)\ge0$. Then $u_k(t)\to\bigl(\frac1N\sum_iu_i(0)^2\bigr)^{1/2}$
> for every $k$ as $t\to\infty$. In particular every periodic, quasi-periodic or recurrent nonnegative solution on a ring is constant.

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| 1 | Theorem 1 | [proved] Sections 4–11 |
| 2 | Proposition 5.1 (averages at scale $\ell$ are controlled by averages at scale $2\ell$ up to a factor $1+C\ell^{-1/100}$) | [proved] Sections 6–11 |
| 3 | Corollary 2 | [proved] Section 12 |
| 4 | Proposition 3; consequence: no substitution to an integrable lattice of Volterra or Toda type | [proved] Section 12 |
| 5 | Checks of the algebra (exact) and of the pointwise inequality of Section 8 on random points | [numerical], evidence only, Section 13 |
| 6 | The value $C=100$, or any explicit moderate constant | not claimed, open |

## 3. The idea in one page

Put $w_k=u_k^2$ and let $Q_k$ be the "height": $Q_k-Q_{k-1}=w_k$ and $Q_k'=-2u_k^2u_{k+1}$. On large scales $Q$ solves the Hamilton–Jacobi equation
$Q_t+2Q_x^{3/2}=0$, whose Hamiltonian is convex, and for this equation the averages of $Q_x$ over long windows obey a maximum principle.
The chain is not a monotone scheme, so there is no comparison principle for single sites, and fronts overshoot. But it has one more law,
$$u_k'=\mu_{k-1}-\mu_k+\tfrac12(u_{k-1}-u_k)^2,\qquad \mu_k=\tfrac12u_k^2+u_ku_{k+1},$$
that is, a single entropy with a production of one sign. For a convex conservation law one uniformly convex entropy is enough (Panov; De Lellis, Otto and
Westdickenberg). We make the second of these proofs quantitative for the chain, with an error $O(\ell^{-1/100})$ relative to the scale $\ell$ of the window.

Let $\mathcal A(\ell)$ be the supremum, over all times up to $t_*$ and all windows of at least $\ell$ consecutive sites, of the average of $u_k^2$. Trivially $\mathcal A(\infty)\le1$ and
$\sup u^2\le\ell\,\mathcal A(\ell)$. We prove
$$\mathcal A(\ell)\le(1+C\ell^{-1/100})\max\bigl(\mathcal A(2\ell),2\bigr)\qquad(\ell\ge\ell_0),$$
and the product over $\ell_0,2\ell_0,4\ell_0,\dots$ converges. The errors only have to be summable over dyadic *scales*. Nothing has to be monotone in time; this avoids
the obstruction found in the first pass (every functional of the state that controls the supremum increases at some times).

The one-scale estimate has two halves. (i) *Cone estimate* (Section 7): $Q_X(t_0)\le Q_y(s)+\tau L\bigl(\frac{X-y}\tau\bigr)+$ error, $\tau=t_0-s$, $L(q)=q^3/27$. It follows from
averaging over parallel lines and uses only $qp-2p^{3/2}\le L(q)$ and the finiteness of the total entropy production. If a window ending at $X$ has average
above $1$ at time $t_0$, this gives information on $Q$ along the backward characteristic $y=X-3(t_0-s)$ of the constant state $1$. (ii) *Comparison with a plane from the other
side* (Sections 8–11): $J=\sum_k\varphi_k\,[1+\Lambda(1-S(u_k))]$, $\varphi_k=\exp(-(Q_k-\text{plane})/\kappa)$. Its growth rate is governed by the identity
$$(2a^3-2)(1-a)+(a^2-1)\bigl(\tfrac32a^2-\tfrac32\bigr)=-\tfrac12(a-1)^4 ,$$
the discrete form of the fourth-moment inequality of De Lellis, Otto and Westdickenberg.

## 4. Preliminaries

**4.1 Conventions.** $C\ge1$ denotes absolute constants that may change from line to line; numbered constants $C_1,C_2,\dots$ and $\ell_0,\kappa_0,\Lambda_0$ are absolute and fixed.
"$\ell$ large" means $\ell\ge\ell_0$ with $\ell_0$ absolute; finitely many such requirements are made. We always put $u_{-1}:=\sqrt f$. For $k\ge-1$ let
$$\Pi_k:=u_k^2u_{k+1},\qquad \mu_k:=\tfrac12u_k^2+u_ku_{k+1}.$$
All equations (1.1) read $u_k'=u_{k-1}^2-u_ku_{k+1}$ for $k\ge0$. For a.e. $t$ and all $k\ge0$:
$$(u_k^2)'=2\Pi_{k-1}-2\Pi_k, \tag{4.1}$$
$$u_k'=\mu_{k-1}-\mu_k+\tfrac12(u_{k-1}-u_k)^2. \tag{4.2}$$
Proof. (4.1): $2u_ku_k'=2u_{k-1}^2u_k-2u_k^2u_{k+1}$. (4.2): the right side is $\frac12u_{k-1}^2+u_{k-1}u_k-\frac12u_k^2-u_ku_{k+1}+\frac12u_{k-1}^2-u_{k-1}u_k+\frac12u_k^2$. ∎

**4.2 Two facts from the first pass** (`targets/energy-chain/`, audited; short proofs for completeness).

*(F1) There is exactly one solution on $[0,\infty)$; $u_j\ge0$; $\sup_{j,\,t\le T}u_j(t)<\infty$ for every $T$.*
The right side of (1.1) is locally Lipschitz on $\ell^\infty$ and measurable in $t$, so there is a unique maximal solution on some $[0,T^*)$, and $T^*<\infty$ forces
$\sup_{t<T^*}\|u(t)\|_\infty=\infty$. With $m_j(t)=\exp\int_0^tu_{j+1}$ we have $(m_ju_j)'=m_ju_{j-1}^2\ge0$, so $u_j\ge0$. Let $\theta\in(0,1)$, $\varkappa=(1-\theta)/\theta$,
$E_j=\sum_{k=0}^j\theta^{j-k}u_k^2$ and $Y=\sup_jE_j$. By (4.1) and summation by parts,
$\frac12E_j'=\theta^j\Pi_{-1}-\Pi_j+\varkappa\sum_{m=0}^{j-1}\theta^{j-m}\Pi_m\le Y^{1/2}+\varkappa Y^{1/2}E_j$, because $u_{m+1}\le Y^{1/2}$ and $\Pi_{-1}=fu_0\le Y^{1/2}$. The functions $E_j$ are equi-Lipschitz on
compact subintervals of $[0,T^*)$, so $Y^{1/2}\le z$ for every solution of $z'=1+\varkappa z^2$ with $z(0)>Y(0)^{1/2}$. Since $Y(0)\le(1-\theta)^{-1}$, this gives
$Y(t)^{1/2}\le\varkappa^{-1/2}\tan\bigl(\arctan(\theta^{-1/2})+\varkappa^{1/2}t\bigr)$ as long as the angle is below $\pi/2$. For given $T$ this covers $[0,T]$ if $\theta$ is close enough to $1$
(then $\varkappa\to0$ and $\arctan\theta^{-1/2}\to\pi/4$). So $T^*=\infty$ and $u$ is bounded on $[0,T]$. ∎

*(F2) $u_0(t)\le3/\sqrt2$ for all $t\ge0$.*
Let $c=2^{-1/2}$, $a_k=u_k-c$, $W=\sum_{k\ge0}2^{-k}a_k^2$. By (4.1), $\sum_{k\ge0}2^{-k}(u_k^2)'=2fu_0-\sum_{k\ge0}2^{-k}u_k^2u_{k+1}$, and
$\sum_{k\ge0}2^{-k}u_k'=f+\sum_{k\ge0}2^{-k}(\frac12u_k^2-u_ku_{k+1})$. Subtracting $2c$ times the second from the first and collecting terms,
$$W'=2a_0(f-c^2)-\sum_{k\ge0}2^{-k}(c+u_{k+1})a_k^2 .$$
(Expand $(c+u_{k+1})(u_k-c)^2=cu_k^2-2c^2u_k+c^3+u_k^2u_{k+1}-2cu_ku_{k+1}+c^2u_{k+1}$ and use $\sum_{k\ge0}2^{-k}(c^2u_{k+1}-2c^2u_k+c^3)=-2c^2u_0+2c^3=-2c^2a_0$.)
As $|f-\frac12|\le\frac12$, we get $W'\le|a_0|-cW\le W^{1/2}-cW$, which is negative when $W>2$. Since $W(0)\le2c^2=1$, $W\le2$ for all $t$, so $|a_0|\le\sqrt2$. ∎

**4.3 Scaling.** If $u$ solves the chain with forcing $f$ and $\lambda>0$, then $v_k(\tau)=\lambda u_k(\lambda\tau)$ solves it with forcing $\lambda^2f(\lambda\tau)$.

## 5. Reduction to one scale

**Proposition 5.1 (one scale).** There are absolute constants $\ell_0\in\mathbb N$ and $C_1$ with the following property. Let $\ell\ge\ell_0$ be an integer and $t_0\ge0$. Let
$v_{-1}:[0,t_0]\to[0,\infty)$ be measurable, and let $v_k:[0,t_0]\to[0,\infty)$, $k\ge0$, be absolutely continuous, $\sup_{k,s}v_k(s)<\infty$, with
$$v_k'=v_{k-1}^2-v_kv_{k+1}\quad\text{a.e. on }[0,t_0],\qquad k\ge0. \tag{5.1}$$
Suppose that

- (H1) $v_k(0)\le1$ for all $k\ge0$;
- (H2) $\sum_{k=i+1}^{i+n}v_k(s)^2\le n$ for all integers $n\ge2\ell$, $i\ge-1$ and all $s\in[0,t_0]$;
- (H3) $v_{-1}(s)^2\le\frac12$ and $v_0(s)\le\frac32$ for all $s\in[0,t_0]$.

Then
$$\sum_{k=i+1}^{i+n}v_k(t_0)^2\le n+C_1\ell^{\,99/100}\qquad\text{for all integers }i\ge-1,\ \ell\le n\le2\ell .$$

**Proof of Theorem 1 from Proposition 5.1.** Let $u$ be a solution of (1.1), $t_*>0$ and $R=\max(1,\sup_{j,\,t\le t_*}u_j(t))<\infty$. For integers $\ell\ge1$ let
$$\mathcal A(\ell)=\sup\Bigl\{\frac1n\sum_{k=i+1}^{i+n}u_k(t)^2:\ n\ge\ell,\ i\ge-1,\ 0\le t\le t_*\Bigr\}.$$
By (4.1) and $\Pi_{i+n}\ge0$, $\sum_{k=i+1}^{i+n}u_k(t)^2\le n+2\int_0^t\Pi_i\,ds\le n+2t_*R^3$. So $\mathcal A(\ell)\le1+2t_*R^3/\ell$; in particular $\limsup_{\ell\to\infty}\mathcal A(\ell)\le1$.

*One step.* Let $\ell\ge\ell_0$, $A:=\max(\mathcal A(2\ell),2)$ and $v_k(\tau):=A^{-1/2}u_k(A^{-1/2}\tau)$ for $k\ge-1$, $0\le\tau\le A^{1/2}t_*$. By 4.3, $v$ satisfies (5.1). (H1) holds because $A\ge1$.
(H2) holds by the definition of $\mathcal A(2\ell)\le A$. (H3): $v_{-1}^2=f/A\le\frac12$, and by (F2) $v_0\le A^{-1/2}\cdot3/\sqrt2\le\frac32$. Apply Proposition 5.1 with every $t_0\in[0,A^{1/2}t_*]$. For
$\ell\le n<2\ell$ every window of $n$ sites satisfies $\sum u_k^2=A\sum v_k^2\le A(n+C_1\ell^{99/100})\le An(1+C_1\ell^{-1/100})$, and for $n\ge2\ell$ we have $\sum u_k^2\le An$. Hence
$$\mathcal A(\ell)\le(1+C_1\ell^{-1/100})\max(\mathcal A(2\ell),2)\qquad(\ell\ge\ell_0). \tag{5.2}$$

*Iteration.* Put $\ell_i=2^i\ell_0$ and $M_i=\max(\mathcal A(\ell_i),2)$. By (5.2), $M_i\le(1+C_1\ell_i^{-1/100})M_{i+1}$, and $\limsup M_i\le2$. Therefore
$$\mathcal A(\ell_0)\le M_0\le2\prod_{i\ge0}\bigl(1+C_1\ell_0^{-1/100}2^{-i/100}\bigr)=:2C_2<\infty .$$
A window of $\ell_0$ sites that starts at $k\ge0$ gives $u_k(t)^2\le\ell_0\mathcal A(\ell_0)\le2C_2\ell_0$ for all $k\ge0$ and $t\le t_*$. The constants $C_2,\ell_0$ do not depend on $t_*$, $f$ or the data. So
Theorem 1 holds with $C=(2C_2\ell_0)^{1/2}$. ∎

(The same argument from $\ell\ge\ell_0$ on gives $\mathcal A(\ell)\le2+C\ell^{-1/100}$: long windows have average energy at most $2+o(1)$, uniformly in time. The $2$ comes only from (H3), that is, from the crude bound (F2) at the forced end.)

**The rest of Sections 6–11 is the proof of Proposition 5.1.** From now on $\ell\ge\ell_0$, $t_0$ and $v$ are fixed as in the proposition, and $\Pi_k=v_k^2v_{k+1}$, $\mu_k=\frac12v_k^2+v_kv_{k+1}$. The identities (4.1), (4.2) hold for $v$.

**Parameters.**
$$h=\lceil\ell^{4/5}\rceil,\quad h_1=\ell^{9/10},\quad T=\ell^{51/50},\quad N_0=\ell^{2/5},\quad\kappa=\ell^{49/50},\quad\Lambda=\ell^{1/25},\quad B=\kappa^{9/20}. \tag{5.3}$$

**Heights.** $Q_{-1}(s):=-2\int_0^s\Pi_{-1}\,dr$ and $Q_k:=Q_{-1}+\sum_{j=0}^kv_j^2$ for $k\ge0$. By (4.1),
$$Q_k-Q_{k-1}=v_k^2\ (k\ge0),\qquad Q_k'=-2\Pi_k\ (k\ge-1). \tag{5.4}$$
So $Q_k(s)$ is nondecreasing in $k$ and nonincreasing in $s$.

## 6. Energy and gradient estimates

**6.1 Short windows.** Every window $\{i+1,\dots,i+n\}$, $i\ge-1$, $n\ge1$, satisfies
$$\sum_{k=i+1}^{i+n}v_k(s)^2\le\max(n,2\ell). \tag{6.1}$$
For $n<2\ell$ extend the window to the right to $2\ell$ sites and use (H2). In particular $v_k\le(2\ell)^{1/2}$ for all $k\ge0$.

**Lemma 6.1.** Let $I\subset[0,t_0]$ be an interval and $p:I\to\mathbb R$ Lipschitz with $|p'|\le5$. Put $m_p(r)=\max\{v_k(r):k\ge-1,\ |k-p(r)|\le7\ell\}$ (and $0$ if there is no such $k$). Then
$$\int_I\ \sum_{k\ge0,\ |k-p(r)|\le10\ell}(v_{k-1}-v_k)^2\,dr\le C_3(\ell+|I|), \tag{6.2}$$
$$\int_Im_p^4\,1_{\{m_p\ge4\}}\,dr\le C_3\,\ell(\ell+|I|). \tag{6.3}$$
Consequently, for every $N\ge4$, $\ |\{r\in I:m_p(r)\ge N\}|\le C_3N^{-4}\ell(\ell+|I|)$ and $\int_Im_p1_{\{m_p\ge N\}}dr\le C_3N^{-3}\ell(\ell+|I|)$.

*Proof.* Let $\chi(x)=\min\{1,\frac12(12-|x|/\ell)_+\}$: $\chi=1$ for $|x|\le10\ell$, $\chi=0$ for $|x|\ge12\ell$, Lipschitz constant $1/(2\ell)$. Put $\chi_k(r)=\chi(k-p(r))$. By (4.2) and summation by parts (finite sums),
for a.e. $r\in I$
$$\frac{d}{dr}\sum_{k\ge0}\chi_kv_k=\sum_{k\ge0}\chi_k'v_k+\chi_0\mu_{-1}+\sum_{k\ge0}(\chi_{k+1}-\chi_k)\mu_k+\frac12\sum_{k\ge0}\chi_k(v_{k-1}-v_k)^2. \tag{6.4}$$
Here $\chi_0\mu_{-1}\ge0$, $|\chi_k'|\le5/(2\ell)$, $|\chi_{k+1}-\chi_k|\le1/(2\ell)$. The sites with $\chi_k\ne0$ or $\chi_{k+1}\ne0$ form a window of at most $24\ell+2\le26\ell$ sites. By (6.1) (also for the window shifted by one),
$\sum v_k\le\frac12\sum(1+v_k^2)\le26\ell$ and $\sum\mu_k\le\sum(v_k^2+\frac12v_{k+1}^2)\le39\ell$ over this window. Integrating (6.4) and dropping $\chi_0\mu_{-1}$ and the value at the left end of $I$,
$$\frac12\int_I\sum_{k\ge0}\chi_k(v_{k-1}-v_k)^2dr\le26\ell+|I|\Bigl(\frac5{2\ell}26\ell+\frac1{2\ell}39\ell\Bigr)\le C(\ell+|I|).$$
This is (6.2). For (6.3) let $r\in I$ with $m=m_p(r)\ge4$. As $v_{-1}\le1$, the maximum is attained at some $k_0\ge0$. By (H2) for $\{k_0+1,\dots,k_0+2\ell\}$ there is $k'$ in this window with $v_{k'}\le1$. By Cauchy–Schwarz and (6.1),
$$m^2-1\le\sum_{k=k_0+1}^{k'}(v_{k-1}-v_k)(v_{k-1}+v_k)\le\Bigl(\sum_{k=k_0+1}^{k_0+2\ell}(v_{k-1}-v_k)^2\Bigr)^{1/2}\Bigl(4\sum_{k=k_0}^{k_0+2\ell}v_k^2\Bigr)^{1/2}$$
and the last factor is at most $(4(2\ell+1))^{1/2}\le(12\ell)^{1/2}$. Since $m^2-1\ge m^2/2$, $m^4\le48\ell\sum_{k=k_0+1}^{k_0+2\ell}(v_{k-1}-v_k)^2$. These sites satisfy $|k-p(r)|\le9\ell$. Integrate and use (6.2). The last two statements follow from
$1_{\{m\ge N\}}\le N^{-4}m^4$ and $m1_{\{m\ge N\}}\le N^{-3}m^4$. ∎
