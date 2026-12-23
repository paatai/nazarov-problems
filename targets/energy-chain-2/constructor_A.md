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
The chain is not a monotone scheme, so there is no comparison principle for single sites, and fronts overshoot. But it has an entropy law,
$$u_k'=\mu_{k-1}-\mu_k+\tfrac12(u_{k-1}-u_k)^2,\qquad \mu_k=\tfrac12u_k^2+u_ku_{k+1},$$
with a production of one sign. For a convex conservation law one uniformly convex entropy is enough (Panov; De Lellis, Otto and
Westdickenberg). We make the second of these proofs quantitative for the chain, with an error $O(\ell^{-1/100})$ relative to the scale $\ell$ of the window.

Let $\mathcal A(\ell)$ be the supremum, over all times up to $t_*$ and all windows of at least $\ell$ consecutive sites, of the average of $u_k^2$. Trivially $\mathcal A(\infty)\le1$ and
$\sup u^2\le\ell\,\mathcal A(\ell)$. We prove
$$\mathcal A(\ell)\le(1+C\ell^{-1/100})\max\bigl(\mathcal A(2\ell),2\bigr)\qquad(\ell\ge\ell_0),$$
and the product over $\ell_0,2\ell_0,4\ell_0,\dots$ converges. The errors only have to be summable over dyadic *scales*. Nothing has to be monotone in time. The first pass
looked for functionals whose production is nonpositive at every instant, and explained why the natural candidates fail (fronts overshoot, and their height oscillates in time); that obstruction does not concern the present argument.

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

## 7. The cone estimate

Let $L(q):=q^3/27$ for $q\ge0$. Then $L(q)=\max_{p\ge0}(qp-2p^{3/2})$ (the maximum is at $p=q^2/9$), and $L(3)=1$.

**Proposition 7.1.** Let $-1\le y\le X$ be integers, $0\le s<t_0$, $\tau:=t_0-s$, and suppose $h_1\le\tau\le T$ and $2.9\,\tau\le X-y\le4\tau$. Then
$$Q_X(t_0)\le Q_y(s)+\tau L\Bigl(\frac{X-y}\tau\Bigr)+C_4\ell^{\,82/100}. \tag{7.1}$$

*Proof.* **Step 1 (averaging over parallel lines).** Extend $Q$ to real first argument: linear interpolation between integers $\ge-1$, and $Q(x,r):=Q_{-1}(r)$ for $x<-1$. This $Q(x,r)$ is locally Lipschitz in $(x,r)$,
nondecreasing in $x$ and nonincreasing in $r$. For $(\vartheta,\eta)\in[0,h]^2$ let $\gamma_{\vartheta,\eta}$ be the segment from $(y-h+\vartheta,\,s+\eta)$ to $(X+\vartheta,\,t_0-h+\eta)$. Its slope is
$$q':=\frac{X-y+h}{\tau-h},\qquad 2.9\le q'\le4.6,$$
since $h\le h_1/10\le\tau/10$ for $\ell$ large. All its points have times in $[s,t_0]$. By monotonicity
$$Q_X(t_0)-Q_y(s)\le Q(X+\vartheta,t_0-h+\eta)-Q(y-h+\vartheta,s+\eta).$$
Average over $(\vartheta,\eta)\in[0,h]^2$. $Q$ is differentiable at almost every point. For fixed $\lambda\in[0,1]$ the point of $\gamma_{\vartheta,\eta}$ at the fraction $\lambda$ is a translate of $(\vartheta,\eta)$; so by Fubini, for a.e. $(\vartheta,\eta)$ the chain rule
holds at a.e. point of $\gamma_{\vartheta,\eta}$, and
$$Q_X(t_0)-Q_y(s)\le\iint\omega(x,r)\,(q'\partial_xQ+\partial_rQ)(x,r)\,dx\,dr, \tag{7.2}$$
$$\omega(x,r)=h^{-2}\bigl|\{\eta\in[0,h]:\ s+\eta\le r\le t_0-h+\eta,\ \ 0\le x-(y-h)-q'(r-s-\eta)\le h\}\bigr| .$$
Put $p(r):=y+q'(r-s)$. The weight $\omega$ has the following properties.

- ($\omega$1) $0\le\omega\le1/h$, and $\omega(x,r)=0$ unless $s<r<t_0$ and $p(r)-6h\le x\le p(r)$. ($\omega$ vanishes at $r=s$ and at $r=t_0$, because then $\eta\in\{0\}$ or $\eta\in\{h\}$.)
- ($\omega$2) $\int\omega(x,r)\,dx=:\theta(r)$ satisfies $0\le\theta\le1$ and $\int\theta\,dr=\tau-h$. (For fixed $r,\eta$ the set of admissible $x$ has length $h$; for fixed $\eta$ the set of $r$ has length $\tau-h$.)
- ($\omega$3) $\int\omega(x,r)\,dr\le1$ for every $x$. (For fixed $x,\eta$ the set of $r$ has length at most $h/q'\le h$.)
- ($\omega$4) $|\omega(x,r)-\omega(x',r')|\le2h^{-2}(|x-x'|+|r-r'|)$. (The set is the intersection of the three intervals $[0,h]$, $[r-t_0+h,\,r-s]$ and $[r-s-\frac{x-y+h}{q'},\,r-s-\frac{x-y}{q'}]$, whose end points are $1$-Lipschitz in $r$ and $\frac1{q'}$-Lipschitz in $x$, $q'\ge1$.)

**Step 2 (discretization).** For $k\ge0$ we have $\partial_xQ=v_k^2$ on $(k-1,k)$; for $x<-1$, $\partial_xQ=0$. For $x=m+\vartheta$ with an integer $m\ge-1$ and $0\le\vartheta\le1$, $\partial_rQ=-2[(1-\vartheta)\Pi_m+\vartheta\Pi_{m+1}]$ for a.e. $r$; for $x<-1$, $\partial_rQ=-2\Pi_{-1}$.
As $\Pi_{-1}\ge0$, its contribution can be dropped. With
$$\bar\omega_k(r)=\int_{k-1}^k\omega(x,r)\,dx,\qquad \hat\omega_k(r)=\int\omega(x,r)(1-|x-k|)_+dx$$
we get
$$Q_X(t_0)-Q_y(s)\le\int_s^{t_0}\sum_{k\ge0}\bigl(q'\bar\omega_kv_k^2-2\hat\omega_k\Pi_k\bigr)dr. \tag{7.3}$$
From ($\omega$1)–($\omega$4): $\hat\omega_k\le1/h$; $\hat\omega_k(r)=0$ unless $|k-p(r)|\le6h+1$; $\sum_{k\in\mathbb Z}\hat\omega_k(r)=\theta(r)$; $\int\hat\omega_0\,dr\le1$; and
$$|\hat\omega_k-\hat\omega_{k-1}|\le2h^{-2},\qquad|\partial_r\hat\omega_k|\le2h^{-2}\ \text{a.e.},\qquad|\bar\omega_k-\hat\omega_k|\le4h^{-2}. \tag{7.4}$$
(The last one: both are averages of $\omega(\cdot,r)$ over $[k-1,k+1]$ with respect to probability densities.) At each time at most $6h+5\le2\ell$ consecutive sites $k$ have $\bar\omega_k$, $\hat\omega_k$ or $\hat\omega_{k-1}$ different from zero; by (6.1) their energy is at most $2\ell$. Replacing $\bar\omega_k$ by $\hat\omega_k$ in (7.3)
therefore costs at most $q'\cdot4h^{-2}\cdot2\ell\cdot\tau\le C\tau\ell h^{-2}$.

**Step 3 (truncation).** Let $\bar a_k:=\min(v_k,N_0)$. Then $v_k^2=\bar a_k^2+(v_k^2-N_0^2)_+$ and $\Pi_k\ge\bar a_k^2\bar a_{k+1}$. From $a^2b=a^3+\frac13(b^3-a^3)-\frac13(b-a)^2(2a+b)$ and $|\bar a_{k+1}-\bar a_k|\le|v_{k+1}-v_k|$,
$$-2\bar a_k^2\bar a_{k+1}\le-2\bar a_k^3-\tfrac23(\bar a_{k+1}^3-\bar a_k^3)+2N_0(v_{k+1}-v_k)^2 .$$
Hence $Q_X(t_0)-Q_y(s)\le I_0+I_1+I_2+I_3+C\tau\ell h^{-2}$ with
$$I_0=\int\sum_{k\ge0}\hat\omega_k(q'\bar a_k^2-2\bar a_k^3)\,dr,\quad I_1=-\frac23\int\sum_{k\ge0}\hat\omega_k(\bar a_{k+1}^3-\bar a_k^3)\,dr,\quad I_2=2N_0\int\sum_{k\ge0}\hat\omega_k(v_{k+1}-v_k)^2dr,\quad I_3=q'\int\sum_{k\ge0}\hat\omega_k(v_k^2-N_0^2)_+dr .$$

*$I_0$.* With $p=\bar a_k^2$ we have $q'p-2p^{3/2}\le L(q')$. So $I_0\le L(q')\int\theta\,dr=(\tau-h)L(q')$.

*$I_1$.* Summation by parts gives $I_1=\frac23\int\hat\omega_0\bar a_0^3dr+\frac23\int\sum_{k\ge1}(\hat\omega_k-\hat\omega_{k-1})\bar a_k^3dr$. The first term is at most $\frac23(\frac32)^3\le3$ by (H3) and $\int\hat\omega_0\le1$. In the second, $\bar a_k^3\le N_0v_k^2$, so it is at most $\frac23\cdot2h^{-2}\cdot N_0\cdot2\ell\cdot\tau$. So
$I_1\le3+CN_0\tau\ell h^{-2}$.

*$I_2$.* Apply (4.2) with the weights $\chi_k:=\hat\omega_{k-1}$, $k\ge0$, exactly as in (6.4), and integrate over $[s,t_0]$; $\chi$ vanishes at both ends and $\chi_0\mu_{-1}\ge0$. By (7.4),
$$\frac12\int\sum_{k\ge0}\chi_k(v_{k-1}-v_k)^2dr\le\int\sum_{k\ge0}\bigl(|\chi_k'|v_k+|\chi_{k+1}-\chi_k|\mu_k\bigr)dr\le2h^{-2}\,\tau\,(2\ell+3\ell),$$
because over at most $2\ell$ consecutive sites $\sum v_k\le\frac12\sum(1+v_k^2)\le2\ell$ and $\sum\mu_k\le\sum(v_k^2+\frac12v_{k+1}^2)\le3\ell$. The left side is at least $\frac12\int\sum_{k\ge0}\hat\omega_k(v_k-v_{k+1})^2dr$ (terms $k\ge1$, shifted by one). So $I_2\le CN_0\tau\ell h^{-2}$.

*$I_3$.* As $q'\le5$ and $\hat\omega_k\le1/h$, $I_3\le\frac5h\int\sum_{|k-p(r)|\le6h+1}v_k^21_{\{v_k>N_0\}}dr\le\frac5h\cdot2\ell\cdot|\{r\in[s,t_0]:m_p(r)>N_0\}|$. By Lemma 6.1 (with $I=[s,t_0]$, $|p'|=q'\le5$), $I_3\le C\frac\ell h N_0^{-4}\ell(\ell+\tau)$.

**Step 4 (sum).** Put $D=X-y\in[2.9\tau,4\tau]$. Then
$$(\tau-h)L(q')=\frac{(D+h)^3}{27(\tau-h)^2}\le\frac{D^3}{27\tau^2}\Bigl(1+\frac hD\Bigr)^3\Bigl(1-\frac h\tau\Bigr)^{-2}\le\tau L(D/\tau)\Bigl(1+C\frac h\tau\Bigr)\le\tau L(D/\tau)+Ch .$$
Therefore $Q_X(t_0)-Q_y(s)-\tau L(D/\tau)\le C\bigl(h+N_0\tau\ell h^{-2}+1+\ell^2(\ell+\tau)h^{-1}N_0^{-4}\bigr)$. With $\tau\le T$ and (5.3) the four terms are at most $C\ell^{0.8}$, $C\ell^{0.4+1.02+1-1.6}=C\ell^{0.82}$, $C$ and $C\ell^{2+1.02-0.8-1.6}=C\ell^{0.62}$. ∎

## 8. The pointwise inequality

**8.1 Functions.** For $v\ge0$ let
$$S(v)=\begin{cases}v&v\le2\\2+2\log(v/2)&v>2\end{cases},\qquad q(v)=\begin{cases}\frac12v^2&v\le2\\4v-6&v>2\end{cases},\qquad g(v)=\begin{cases}\frac23v^3-3v^2+\frac73&v\le2\\-\frac{13}3&v>2.\end{cases}$$
$S$ is $C^1$, concave, $S'(v)=\min(1,2/v)$; $q,g$ are continuous; $g$ decreases from $\frac73$ to $-\frac{13}3$ on $[0,2]$. We shall use, for all $a\ge0$,
$$S(v)\le v,\qquad S(v)\le\tfrac12(1+v^2),\qquad S'(a)a\le2,\qquad q(a)\le4a,\qquad|g|\le\tfrac{13}3. \tag{8.1}$$
Let $\xi\in\{1,-9\}$, $\kappa>0$, $\Lambda\ge1$. For $a,b\ge0$ put
$$y=\frac{b^2-\xi}\kappa,\qquad e=e^{-y},\qquad\mathcal K=\mathcal K_\xi(b)=\kappa(1-e),$$
$$F_\xi(a,b)=\Lambda\Bigl\{(2a^2b-2)(1-S(a))+\kappa\bigl[S'(a)ab-e\,S'(b)a^2\bigr]+\kappa\bigl[q(a)-\tfrac32\bigr]-\kappa e\bigl[q(b)-\tfrac32\bigr]\Bigr\}+\Bigl\{2a^2b-2-3\mathcal K+g(a)-e\,g(b)\Bigr\}. \tag{8.2}$$

**Lemma 8.1.** There are absolute constants $\kappa_0,\Lambda_0\ge1$ such that for $\kappa\ge\kappa_0$, $\Lambda_0\le\Lambda\le\kappa^{1/2}$, $B=\kappa^{9/20}$ and all $a,b\ge0$
$$F_1(a,b)\le\frac{200}\Lambda+91\,\Lambda\,\mathcal K_1(b)\,b\,1_{\{b\ge B\}},\qquad F_{-9}(a,b)\le C_5\Lambda+91\,\Lambda\,\mathcal K_{-9}(b)\,b\,1_{\{b\ge B\}} .$$

**8.2 The discrete dissipation.** Let $\mathcal D(a,b):=S'(a)ab-S'(b)a^2+q(a)-q(b)$. Then
$$\mathcal D(a,b)\le-\frac{(a-b)^2}{\max(3,b)}\qquad(a,b\ge0). \tag{8.3}$$
*Proof.*

- $a,b\le2$: $\mathcal D=ab-a^2+\frac12a^2-\frac12b^2=-\frac12(a-b)^2$.
- $a,b>2$: $\mathcal D=2b-\frac2ba^2+4a-4b=-\frac2b(a-b)^2$.
- $b\le2<a$: $\mathcal D=2b-a^2+4a-6-\frac12b^2=-(a-2)^2-\frac12(2-b)^2$, and $(a-b)^2=((a-2)+(2-b))^2\le3(a-2)^2+\frac32(2-b)^2=-3\mathcal D$.
- $a\le2<b$: write $a=2-x$, $b=2+z$, $0\le x\le2$, $z>0$. Then $\mathcal D=ab-\frac2ba^2+\frac12a^2-4b+6$, and expanding in $x$,
$$\mathcal D=-\frac{2z^2}{z+2}-\frac{xz(z+6)}{z+2}+\frac{x^2(z-2)}{2(z+2)} .$$
So $\mathcal D+\frac{2z^2}{z+2}+xz+\frac12x^2=\frac{xz(x-4)}{z+2}\le0$. Since $b=z+2\ge2$, $\frac{2z^2}b+xz+\frac{x^2}2\ge\frac{z^2+2xz+x^2}b=\frac{(a-b)^2}b$. ∎

*Remark (not used).* The sign in (8.3) has a general reason. Let $p\ge0$ be nonincreasing on $(0,\infty)$ with $vp(v)$ nondecreasing, and $q'(v)=vp(v)-v^2p'(v)$. Then $p(a)ab-p(b)a^2+q(a)-q(b)$ vanishes at $b=a$, and its derivative in $b$, $[ap(a)-bp(b)]-p'(b)(a^2-b^2)$, has the sign of $a-b$; so it is $\le0$. Here $p=S'$.
Thus every $g$ with $g'=p$ of this kind (for instance $u$, $\log(1+u)$, $u^r$ with $0<r\le1$) has a production of one sign.

**8.3 Decomposition.** Let $E(a,b):=S'(a)ab+q(a)-\frac32$. Then $S'(b)a^2+q(b)-\frac32=E-\mathcal D$, and (8.2) becomes
$$F_\xi=\Lambda\,\mathrm I+\mathrm{II},\qquad\mathrm I=(2a^2b-2)(1-S(a))+\mathcal KE+\kappa e\,\mathcal D,\qquad\mathrm{II}=2a^2b-2-3\mathcal K+g(a)-e\,g(b). \tag{8.4}$$
General bounds, for $\kappa\ge\kappa_0$: $-\frac32\le E\le2b+4a$ by (8.1). As $1-e^{-y}\le y$, $\mathcal K\le b^2-\xi$. As $y\ge-1/\kappa$, $e\le e^{1/\kappa}\le1.1$, so $g(a)-e\,g(b)\le\frac73+1.1\cdot\frac{13}3\le7.2$. If $b^2\ge\xi$ then $\mathcal K\ge0$; otherwise $\xi=1$, $b<1$ and
$-3\mathcal K\le3\kappa(e^{1/\kappa}-1)\le6$. Hence always
$$\mathrm{II}\le2a^2b+12,\qquad\text{and}\quad\mathrm{II}\le(2a^2b-2)+8\ \text{ if }b\ge1. \tag{8.5}$$

**8.4 Regime A: $\xi=1$, $a,b\le2$.** Put $\delta=b-a$. Here $|y|\le3/\kappa$ and $0\le e^{-y}-1+y\le y^2$, so $|\mathcal K-(b^2-1)|\le9/\kappa$; $|E|\le4.5$; $e\ge\frac12$. With $S(a)=a$,
$$\mathrm I\le P(a,b)-\frac\kappa4\delta^2+\frac{41}\kappa,\qquad P(a,b):=(2a^2b-2)(1-a)+(b^2-1)\bigl(ab+\tfrac12a^2-\tfrac32\bigr),$$
and the exact expansion in $\delta$ is
$$P=-\tfrac12(a-1)^4+2a(a-1)(a+2)\delta+\tfrac12(7a^2-3)\delta^2+a\delta^3 .$$
Since $|2a(a-1)(a+2)|\le16|a-1|$ and $\frac12(7a^2-3)\delta^2+a\delta^3\le17\delta^2$, and
$16|a-1||\delta|\le\frac\kappa{16}\delta^2+\frac{1024}\kappa(a-1)^2\le\frac\kappa{16}\delta^2+\frac14(a-1)^4+\frac{1024^2}{\kappa^2}$, we get for $\kappa\ge1024^2$
$$\mathrm I\le-\tfrac14(a-1)^4+\frac{42}\kappa .$$
Next, $\mathrm{II}\le2a^2b-2-3(b^2-1)+g(a)-g(b)+\frac{27}\kappa+|1-e|\frac{13}3$ and $|1-e|\le6/\kappa$. Expanding in $\delta$,
$$2a^2b-2-3(b^2-1)+g(a)-g(b)=(a-1)^2(2a+1)-\delta^2\bigl(\tfrac43a+\tfrac23b\bigr)\le5(a-1)^2 .$$
So $F_1\le-\frac\Lambda4(a-1)^4+5(a-1)^2+\frac{42\Lambda+53}\kappa\le\frac{25}\Lambda+\frac{95\Lambda}\kappa\le\frac{120}\Lambda$, because $\Lambda^2\le\kappa$.

**8.5 Regime A': $\xi=-9$, $a,b\le2$.** Here $0<\mathcal K\le13$, $\mathcal D\le0$, $|2a^2b-2|\le14$, $|1-a|\le1$, $E\le12$. So $\mathrm I\le14+156$, $\mathrm{II}\le28$ and $F_{-9}\le200\Lambda$.

**8.6 Regime B: $\max(a,b)\ge2$, $b\le B$ (both values of $\xi$).** Let $M=\max(a,b)$. Since $|y|\le(B^2+9)/\kappa\le2\kappa^{-1/10}$, we have $0.9\le e\le1.1$ for $\kappa\ge\kappa_0$. We claim
$$F_1(a,b)\le0,\qquad F_{-9}(a,b)\le C\Lambda .$$

*(B1) $b>2a$.* Then $b=M\ge2$ and $\mathcal K\ge0$. $\ (2a^2b-2)(1-S(a))\le2b$: for $a\le1$ both $2a^2b-2\le2b$ and $0\le1-S(a)\le1$; for $a>1$ the product is $\le0$. $\ \mathcal KE\le(b^2+9)(2b+4a)\le(b^2+9)4b\le13b^3\le13\kappa^{9/10}b$.
By (8.3), $-\mathcal D\ge\frac{(b/2)^2}{\max(3,b)}\ge\frac b6$. So $\mathrm I\le b(2+13\kappa^{9/10}-0.15\kappa)\le-0.1\kappa b$. By (8.5), $\mathrm{II}\le\frac12b^3+12\le b(\frac12\kappa^{9/10}+6)$. Hence $F_\xi\le-0.05\Lambda\kappa b<0$.

*(B2) $a>2b$.* Then $a=M\ge2$, $S(a)\ge2$, $\frac12\le E\le2b+4a\le5a$. Put $\hat b=\max(3,b)$. $\ (2a^2b-2)(1-S(a))\le2(S(a)-1)\le2a$. $\ \mathcal KE\le(b^2+9)5a\le10a\hat b^2$. By (8.3), $\kappa e\mathcal D\le-0.9\kappa\frac{a^2}{4\hat b}$.
In units of $a^2/\hat b$: $2a=\frac{a^2}{\hat b}\cdot\frac{2\hat b}a\le\frac{a^2}{\hat b}\hat b$ and $10a\hat b^2=\frac{a^2}{\hat b}\cdot\frac{10\hat b^3}a\le\frac{a^2}{\hat b}\cdot10\max(\hat b^2,14)$ (if $\hat b=b$ then $a>2\hat b$; if $\hat b=3$ then $27/a\le14$). As $\hat b\le\kappa^{9/20}$,
$\mathrm I\le\frac{a^2}{\hat b}(\kappa^{9/20}+10\kappa^{9/10}-0.225\kappa)\le-0.2\kappa\frac{a^2}{\hat b}$. By (8.5), $\mathrm{II}\le2a^2b+12\le\frac{a^2}{\hat b}(2\kappa^{9/10}+3\kappa^{9/20})$. Hence $F_\xi<0$.

*(B3) $a/2\le b\le2a$.* Then $a,b\ge M/2\ge1$. $E>0$: if $a\ge2$, $E\ge q(a)-\frac32\ge\frac12$; if $a<2$, then $b\ge2$, $a\ge1$ and $E\ge ab+\frac12-\frac32>0$. So $\mathcal KE\le(b^2-\xi)E$ and
$$\mathrm I\le P_\xi(a,b)+\kappa e\,\mathcal D(a,b),\qquad P_\xi(a,b):=(2a^2b-2)(1-S(a))+(b^2-\xi)E(a,b).$$
*Comparison with the diagonal.* Let $\lambda=\log(M/2)\ge0$. For $b'$ between $a$ and $b$, $|\partial_bP_\xi(a,b')|=|2a^2(1-S(a))+2b'E(a,b')+(b'^2-\xi)S'(a)a|\le2M^2(1+2\lambda)+12M^2+(2M^2+18)\le21M^2(1+\lambda)$. By (8.3) and $\max(3,b)\le\frac32M$,
$\kappa e\mathcal D\le-0.6\kappa(a-b)^2/M$. Hence
$$\mathrm I\le P_\xi(a,a)+21M^2(1+\lambda)|a-b|-0.6\kappa\frac{(a-b)^2}M\le P_\xi(a,a)+\frac{200\,M^5(1+\lambda)^2}\kappa\le P_\xi(a,a)+\varepsilon_\kappa M^3,$$
where $\varepsilon_\kappa:=800\,\kappa^{-1/10}(1+\log\kappa)^2\to0$, because $M\le2B$ gives $M^2(1+\lambda)^2\le4\kappa^{9/10}(1+\log\kappa)^2$.
*The diagonal.* Let $W(v)=P_1(v,v)$. For $1\le v\le2$, $W(v)=-\frac12(v-1)^4$ (Regime A with $\delta=0$). For $v\ge2$ we claim $W(v)\le-v^3/16$. Indeed $W(v)=-(2v^3-2)(1+2\log\frac v2)+(v^2-1)(6v-\frac{15}2)$, $W(2)=-\frac12$, and
$$\frac{W'(v)}{v^2}=8-\frac{15}v-\frac6{v^2}+\frac4{v^3}-12\log\frac v2=:U(v),\qquad U(2)=-\tfrac12,\qquad v^4U'(v)=15v^2+12v-12v^3-12\le-9v^2+12v-12<0 .$$
So $W'\le-\frac12v^2$ and $W(v)\le-\frac12-\frac16(v^3-8)\le-\frac{v^3}{16}$ for $v\ge2$ (the last inequality is $\frac5{48}v^3\ge\frac56$).

*$\xi=1$.* We claim $\mathrm I\le-M^3/256$ for $\kappa\ge\kappa_0$. If $a\ge2$: $P_1(a,a)\le-a^3/16\le-M^3/128$ and $\varepsilon_\kappa\le1/256$. If $a<2$, then $2\le b=M<4$, $M^3/256\le\frac14$; for $a\ge1.9$, $P_1(a,a)\le-\frac12(0.9)^4\le-0.32$ and $64\varepsilon_\kappa\le0.07$;
for $a<1.9$, $|a-b|\ge0.1$, $P_1(a,a)\le0$ and $21M^2(1+\lambda)|a-b|-0.6\kappa(a-b)^2/M\le C-0.0015\kappa\le-1$. By (8.5), $\mathrm{II}\le2M^3+12\le4M^3$. So $F_1\le M^3(4-\Lambda/256)\le0$ for $\Lambda\ge\Lambda_0:=2048$.

*$\xi=-9$.* $P_{-9}(a,a)=P_1(a,a)+10E(a,a)\le P_1(a,a)+60M$. As before, $\mathrm I\le-M^3/256+60M\le-M^3/512+C$, and $F_{-9}\le\Lambda(C-M^3/512)+4M^3\le C\Lambda$ for $\Lambda\ge2048$.

**8.7 Regime C: $b\ge B$ (both values of $\xi$).** Now $y>0$ and $\mathcal K=\kappa(1-e^{-y})\ge\frac12\kappa\min(y,1)\ge\frac12(\kappa^{9/10}-1)\ge100$ for $\kappa\ge\kappa_0$; also $\mathcal K\le\kappa$ and $\mathcal K\le b^2+9$. We claim $F_\xi\le91\Lambda\mathcal Kb$.

*(C1) $a\le2$.* $(2a^2b-2)(1-S(a))\le2b$ (as in (B1)); $\mathcal KE\le\mathcal K(2b+8)\le10\mathcal Kb$; $\mathcal D\le0$. So $\mathrm I\le11\mathcal Kb$; $\mathrm{II}\le8b+12\le\mathcal Kb$. Hence $F_\xi\le12\Lambda\mathcal Kb$.

*(C2) $2<a\le22b$.* As $S(a)-1\ge1$ and $2a^2b-2>0$, $\ \mathrm I\le-(2a^2b-2)+\mathcal K(2b+4a)\le-(2a^2b-2)+90\mathcal Kb$. By (8.5), $\mathrm{II}\le(2a^2b-2)+8$. Since $\Lambda\ge1$, $F_\xi\le90\Lambda\mathcal Kb+8\le91\Lambda\mathcal Kb$.

*(C3) $a>22b$.* Then $E\le2b+4a\le4.1a$. *If $ab\ge\kappa$:* $\mathcal KE\le\kappa\cdot4.1a\le4.1a^2b$, and $S(a)-1=1+2\log(a/2)\ge1+2\log(11B)\ge10$ for $\kappa\ge\kappa_0$. So $\mathrm I\le-10(2a^2b-2)+4.1a^2b\le-15a^2b+20$ and $F_\xi\le\Lambda(-15a^2b+20)+2a^2b+6<0$.
*If $ab<\kappa$:* $b^2<ab/22<\kappa/22$, so $y\le0.1$ and $e\ge0.9$ for $\kappa\ge\kappa_0$; by 8.2, $\mathcal D=-\frac2b(a-b)^2\le-1.8\frac{a^2}b$. The first term of $\mathrm I$ is $\le0$, and $\mathcal KE\le(b^2+9)4.1a\le4.5ab^2=4.5\frac{a^2}b\cdot\frac{b^3}a\le4.5\frac{a^2}b\cdot\frac{b^2}{22}\le0.01\kappa\frac{a^2}b$.
So $\mathrm I\le-1.6\kappa\frac{a^2}b$, while $\mathrm{II}\le2a^2b+6=2b^2\frac{a^2}b+6\le\frac\kappa{11}\frac{a^2}b+6$. Hence $F_\xi<0$.

Regimes A, A', B, C cover all $a,b\ge0$, and Lemma 8.1 is proved. ∎

## 9. The comparison functional

Recall $\kappa=\ell^{49/50}$, $\Lambda=\ell^{1/25}$, $B=\kappa^{9/20}$; for $\ell$ large, $\kappa\ge\kappa_0$, $\Lambda_0\le\Lambda\le\kappa^{1/2}$ and $B\ge4$, so Lemma 8.1 applies.

**Setting.** Let $I\subset[0,t_0]$ be an interval, $0\le k_1\le k_2$ integers, $\xi_k\in\{1,-9\}$ for $k_1\le k\le k_2+1$. Put $\nu=-1$ if all $\xi_k=1$, and $\nu=1$ otherwise. Let $C_6:=\max(200,C_5)$,
$$m(s):=\max\{v_k(s):k_1\le k\le k_2+1\},\qquad\sigma(s):=C_6\Lambda^\nu+182\,\Lambda\,m(s)\,1_{\{m(s)\ge B\}} . \tag{9.1}$$
$\sigma$ is bounded and measurable. Let $\zeta_k:I\to\mathbb R$, $k_1-1\le k\le k_2+1$, be absolutely continuous with
$$\zeta_k-\zeta_{k-1}=\xi_k\ (k_1\le k\le k_2+1),\qquad\zeta_k'=-2-\sigma\ \text{a.e.} \tag{9.2}$$
Put
$$\varphi_k:=\exp\Bigl(-\frac{Q_k-\zeta_k}\kappa\Bigr),\qquad\Phi:=\sum_{k=k_1}^{k_2}\varphi_k,\qquad J:=\sum_{k=k_1}^{k_2}\varphi_k\bigl[1+\Lambda(1-S(v_k))\bigr].$$

**Lemma 9.1.** For $\ell$ large, a.e. on $I$
$$\kappa J'\le\ell^5(\varphi_{k_1-1}+\varphi_{k_1}+\varphi_{k_2+1}), \tag{9.3}$$
and on $I$
$$J\ge\Phi-\ell^2\varphi_{k_1-1}. \tag{9.4}$$

*Proof.* By (5.4) and (9.2), with $y_k:=(v_k^2-\xi_k)/\kappa$,
$$\varphi_k=\varphi_{k-1}e^{-y_k}\ (k_1\le k\le k_2+1),\qquad\kappa\varphi_k'=\varphi_k(2\Pi_k-2-\sigma). \tag{9.5}$$

*(9.4).* By (8.1), $1-S(v_k)\ge\frac12(1-v_k^2)\ge\frac12(\xi_k-v_k^2)=-\frac\kappa2y_k$. By (9.5) and $y\le e^y-1$, $\sum_{k=k_1}^{k_2}\varphi_ky_k\le\sum_{k=k_1}^{k_2}\varphi_k(e^{y_k}-1)=\sum_{k=k_1}^{k_2}(\varphi_{k-1}-\varphi_k)\le\varphi_{k_1-1}$. So
$$J\ge\Phi-\tfrac12\Lambda\kappa\varphi_{k_1-1}, \tag{9.6}$$
and $\Lambda\kappa\le\ell^2$.

*(9.3), Step 1: exact form.* All sums are over $k_1\le k\le k_2$. $S$ is $C^1$ and the $v_k$ are Lipschitz in $s$; by (5.1) and (9.5)
$$\kappa J'=\sum\varphi_k(2v_k^2v_{k+1}-2-\sigma)\bigl[1+\Lambda(1-S(v_k))\bigr]+\kappa\Lambda\sum\varphi_kS'(v_k)(v_kv_{k+1}-v_{k-1}^2).$$
Shift the index in the last term and use $\varphi_{k+1}=\varphi_ke^{-y_{k+1}}$:
$$-\sum\varphi_kS'(v_k)v_{k-1}^2=-\sum\varphi_ke^{-y_{k+1}}S'(v_{k+1})v_k^2-\varphi_{k_1}S'(v_{k_1})v_{k_1-1}^2+\varphi_{k_2+1}S'(v_{k_2+1})v_{k_2}^2.$$
For $H(v):=\Lambda\kappa(q(v)-\frac32)-3\kappa+g(v)$ we have the telescoping identity
$$0=\sum\varphi_k\bigl[H(v_k)-e^{-y_{k+1}}H(v_{k+1})\bigr]-\varphi_{k_1}H(v_{k_1})+\varphi_{k_2+1}H(v_{k_2+1}).$$
Add it. The bracket contributes $\Lambda\kappa[q(v_k)-\frac32]-\Lambda\kappa e^{-y_{k+1}}[q(v_{k+1})-\frac32]-3\kappa(1-e^{-y_{k+1}})+g(v_k)-e^{-y_{k+1}}g(v_{k+1})$. Comparing with (8.2), where $(a,b,\xi)=(v_k,v_{k+1},\xi_{k+1})$,
$$\kappa J'=\sum\varphi_kF_{\xi_{k+1}}(v_k,v_{k+1})-\sigma J+\mathcal B, \tag{9.7}$$
$$\mathcal B=-\kappa\Lambda\varphi_{k_1}S'(v_{k_1})v_{k_1-1}^2+\kappa\Lambda\varphi_{k_2+1}S'(v_{k_2+1})v_{k_2}^2-\varphi_{k_1}H(v_{k_1})+\varphi_{k_2+1}H(v_{k_2+1}).$$
Since $0\le v_k\le(2\ell)^{1/2}$, $\kappa,\Lambda\le\ell$ and $q(v)\le4v$, all coefficients here are at most $\ell^4$ in absolute value for $\ell$ large: $\mathcal B\le\ell^4(\varphi_{k_1}+2\varphi_{k_2+1})$.

*Step 2: use of Lemma 8.1.* With $\mathcal K_{k+1}:=\kappa(1-e^{-y_{k+1}})$ we have $\varphi_k\mathcal K_{k+1}=\kappa(\varphi_k-\varphi_{k+1})$. Lemma 8.1 and $v_{k+1}\le m$ for $k\le k_2$ give
$$\sum\varphi_kF_{\xi_{k+1}}(v_k,v_{k+1})\le C_6\Lambda^\nu\Phi+91\Lambda\,m\,1_{\{m\ge B\}}\sum_{k:\,v_{k+1}\ge B}\varphi_k\mathcal K_{k+1}.$$
(If some $\xi_k=-9$ we use $200/\Lambda\le C_6\Lambda$ for the sites with $\xi_{k+1}=1$.) A term $\mathcal K_{k+1}$ is negative only if $\xi_{k+1}=1$ and $v_{k+1}<1$, and then $\mathcal K_{k+1}\ge-\kappa(e^{1/\kappa}-1)\ge-2$. Therefore
$$\sum_{k:\,v_{k+1}\ge B}\varphi_k\mathcal K_{k+1}\le\sum\varphi_k\mathcal K_{k+1}+2\Phi=\kappa(\varphi_{k_1}-\varphi_{k_2+1})+2\Phi\le\kappa\varphi_{k_1}+2\Phi. \tag{9.8}$$
So $\sum\varphi_kF_{\xi_{k+1}}(v_k,v_{k+1})\le\sigma\Phi+91\Lambda m\kappa\varphi_{k_1}$ by (9.1).

*Step 3.* By (9.6), $-\sigma J\le-\sigma\Phi+\frac12\sigma\Lambda\kappa\varphi_{k_1-1}$. Inserting this and Step 2 in (9.7), the terms $\sigma\Phi$ cancel:
$$\kappa J'\le91\Lambda m\kappa\varphi_{k_1}+\tfrac12\sigma\Lambda\kappa\varphi_{k_1-1}+\mathcal B .$$
As $m\le(2\ell)^{1/2}$ and $\sigma\le\ell^2$ for $\ell$ large, this is at most $\ell^5(\varphi_{k_1-1}+\varphi_{k_1}+\varphi_{k_2+1})$. ∎

*Remark.* The estimate (9.8) is the reason why large values do no harm: a site whose right neighbour satisfies $v_{k+1}\ge B$ loses the factor $e^{-y_{k+1}}$ in the next weight, so all such sites together carry a small part of $\Phi$. The remaining factor $m(s)$ is paid for by the
time-dependent slack $\sigma$, whose integral is controlled by the gradient bound (6.3).

## 10. Main stage

Fix integers $i\ge-1$, $\ell\le n\le2\ell$, and put $X:=i+n\ge\ell-1$. For $-1\le k\le X$ and $0\le s\le t_0$ let
$$G(k,s):=Q_k(s)-Q_X(t_0)+(X-k)-2(t_0-s). \tag{10.1}$$
This is $Q_k(s)$ minus the value of the plane solution of the constant state $1$ through $(X,t_0)$. Since $\sum_{k=i+1}^{i+n}v_k(t_0)^2=Q_X(t_0)-Q_i(t_0)=n-G(i,t_0)$, Proposition 5.1 is the lower bound
$$G(i,t_0)\ge-C_1\ell^{99/100}. \tag{10.2}$$

**10.1 Elementary facts.** For $s\in[0,t_0]$:

- (G1) $G(k,s)\ge G(k',s)$ if $-1\le k\le k'-2\ell$, $k'\le X$. (By (H2), $Q_{k'}-Q_k\le k'-k$.)
- (G2) $s\mapsto G(-1,s)$ is nondecreasing. (Its derivative is $2-2v_{-1}^2v_0\ge2-\frac32$ by (H3).)
- (G3) $G(k,s)\ge-2(t_0-s)$ if $-1\le k\le X-2\ell$. (By (G1) and $G(X,s)=Q_X(s)-Q_X(t_0)-2(t_0-s)\ge-2(t_0-s)$.)
- (G4) $G(k,s)\ge-2\ell+(X-k)-2(t_0-s)$ if $\max(-1,X-2\ell)\le k\le X$. (By (6.1), $Q_k(s)\ge Q_X(s)-2\ell\ge Q_X(t_0)-2\ell$.)
- (G5) $G(k+1,s)\ge G(k,s)-1$. (By $Q_{k+1}\ge Q_k$.)

**10.2 The backward characteristic.** Let $y_R(s):=\lfloor X-3(t_0-s)\rfloor$; it is nondecreasing and right-continuous in $s$ and jumps by $1$. If $h_1\le t_0-s\le T$ and $y_R(s)\ge-1$, then
$$G(y_R(s),s)\ge-C_4\ell^{82/100}-2. \tag{10.3}$$
Proof. Let $\tau=t_0-s$. $X-y_R(s)=3\tau+\vartheta$ with $0\le\vartheta<1$, which lies in $[2.9\tau,4\tau]$. By Proposition 7.1, $Q_X(t_0)\le Q_{y_R(s)}(s)+\tau(1+\frac\vartheta{3\tau})^3+C_4\ell^{0.82}$, and $\tau(1+\frac\vartheta{3\tau})^3\le\tau+2$. So $G(y_R(s),s)\ge-\tau-2-C_4\ell^{0.82}+3\tau-2\tau$. ∎

**10.3 The starting time.** *In this section we assume $t_0\ge h_1$* (otherwise go to Section 11). Put
$$s_1:=t_0-h_1,\qquad s_0:=\max\Bigl\{0,\ t_0-T,\ t_0-\frac{X+1}3\Bigr\} .$$
Then $t_0-s_0=\min(t_0,T,\frac{X+1}3)\ge h_1$ for $\ell$ large (as $X+1\ge\ell$), so $s_0\le s_1$; and $y_R(s)\ge-1$ for $s\ge s_0$. There is an absolute constant $C_7$ such that, with $E_1:=C_7\ell^{98/100}$,
$$G(k,s_0)\ge-E_1\qquad\text{for all }-1\le k\le y_R(s_0). \tag{10.4}$$
Proof. Let $y=y_R(s_0)$.
(i) $s_0=t_0-T$. For $k\ge-1$ with $y-2\ell\le k\le y$ write $X-k=3T+x$, $0\le x\le2\ell+1$. As $T\ge2\ell+1$ for $\ell$ large, $X-k\in[3T,4T]$, and Proposition 7.1 with $\tau=T$ gives
$Q_X(t_0)\le Q_k(s_0)+T(1+\frac x{3T})^3+C_4\ell^{0.82}\le Q_k(s_0)+T+x+C\frac{\ell^2}T+C_4\ell^{0.82}$. So $G(k,s_0)\ge-T-x-C\ell^2/T-C_4\ell^{0.82}+3T+x-2T\ge-C\ell^{0.98}$. For $-1\le k<y-2\ell$ use (G1) with $k'=y$.
(ii) $s_0=t_0-\frac{X+1}3$. Then $y=-1$ and (10.4) is (10.3).
(iii) $s_0=0$. For $-1\le k\le y$, (H1) gives $Q_y(0)-Q_k(0)\le y-k$, so $G(k,0)\ge G(y,0)$, and (10.3) applies to $G(y,0)$ because $h_1\le t_0\le T$. ∎
We may and do assume $E_1\ge C_4\ell^{0.82}+2$.

**10.4 The moving functional.** For $s\in[s_0,s_1]$ let $K(s)=\{k\in\mathbb Z:\ k\ge0,\ y_R(s)-2\ell\le k\le y_R(s)\}$. If $y_R(s)\ge0$ this is $\{k_1,\dots,k_2\}$ with $k_2=y_R(s)$ and $k_1=\max(0,k_2-2\ell)$; if $y_R(s)=-1$ it is empty. In all cases $k_2+1\le X$, because $3(t_0-s)\ge1$.

*Weights at the ends.* For $s\in[s_0,s_1]$ with $K(s)\ne\emptyset$,
$$G(k,s)\ge-E_1-1\qquad\text{for }k\in\{k_1-1,\ k_1,\ k_2,\ k_2+1\}. \tag{10.5}$$
Proof. $k_2$: (10.3). $k_2+1$: (G5). If $k_2-2\ell\ge0$, then $k_1-1$ and $k_1=k_2-2\ell$ are $\ge-1$ and $\le k_2-2\ell$: use (G1) with $k'=k_2$. If $k_2-2\ell<0$, then $k_1=0$, $G(-1,s)\ge G(-1,s_0)\ge-E_1$ by (G2) and (10.4), and $G(0,s)\ge-E_1-1$ by (G5). ∎

*The functional.* Let $m(s)=\max\{v_k(s):k\in K(s)\text{ or }k=y_R(s)+1\}$, $\sigma=C_6\Lambda^{-1}+182\Lambda m1_{\{m\ge B\}}$, $\mathcal S(s)=\int_{s_0}^s\sigma\,dr$, and
$$\zeta_k(s):=Q_X(t_0)-(X-k)+2(t_0-s)-\mathcal S(s),\qquad\varphi_k(s)=\exp\Bigl(-\frac{Q_k-\zeta_k}\kappa\Bigr)=\exp\Bigl(-\frac{G(k,s)+\mathcal S(s)}\kappa\Bigr).$$
On every time interval on which $y_R$ is constant, this is the setting of Section 9 with all $\xi_k=1$ and $\nu=-1$. Let $J(s)=\sum_{k\in K(s)}\varphi_k[1+\Lambda(1-S(v_k))]$ and $\Phi(s)=\sum_{k\in K(s)}\varphi_k$ (zero if $K(s)=\emptyset$). We claim
$$J(s)\le\ell^8e^{(E_1+1)/\kappa}\qquad(s_0\le s\le s_1). \tag{10.6}$$
*Initial value.* $S\ge0$, $\mathcal S(s_0)=0$ and (10.4) give $J(s_0)\le(2\ell+1)(1+\Lambda)e^{E_1/\kappa}$.
*Between jumps.* By (9.3) and (10.5), $J'\le\kappa^{-1}\cdot3\ell^5e^{(E_1+1)/\kappa}$. The total contribution is at most $3T\ell^5e^{(E_1+1)/\kappa}$.
*At a jump.* $y_R$ increases by one, at most $3T+1$ times. $\mathcal S$ and $v$ are continuous. One site $k_2=y_R(s)$ is added; it contributes at most $(1+\Lambda)\varphi_{k_2}$. Possibly the site $k_1-1$ (new $k_1$) is removed; this contributes
$-\varphi_{k_1-1}[1+\Lambda(1-S(v_{k_1-1}))]\le\Lambda\varphi_{k_1-1}v_{k_1-1}\le\Lambda(2\ell)^{1/2}\varphi_{k_1-1}$. By (10.5) for the new $K(s)$ each jump adds at most $\ell^2e^{(E_1+1)/\kappa}$.
The sum of the three contributions is at most $\ell^8e^{(E_1+1)/\kappa}$ for $\ell$ large. This proves (10.6).

*Conclusion.* By (9.4), (10.5) and (10.6), $\Phi(s)\le J(s)+\ell^2\varphi_{k_1-1}(s)\le2\ell^8e^{(E_1+1)/\kappa}$. So for every $k\in K(s)$, $-(G(k,s)+\mathcal S(s))/\kappa\le\log\Phi(s)$, that is,
$$G(k,s)\ge-E_1-1-\kappa\log(2\ell^8)-\mathcal S(s_1)\qquad(s\in[s_0,s_1],\ k\in K(s)). \tag{10.7}$$
*The slack.* Let $p(s)=X-3(t_0-s)$. All sites in the definition of $m(s)$ satisfy $|k-p(s)|\le2\ell+2\le7\ell$, so $m\le m_p$ (a site with $k\ge0$ always exists here). By Lemma 6.1 on $[s_0,s_1]$, whose length is at most $T$,
$$\mathcal S(s_1)\le C\frac T\Lambda+C\Lambda B^{-3}\ell(\ell+T)\le C\ell^{1.02-0.04}+C\ell^{0.04-1.323+2.02}\le C\ell^{98/100}, \tag{10.8}$$
where $B^3=\kappa^{1.35}=\ell^{1.323}$.

**Result of the main stage.** If $t_0\ge h_1$, then with an absolute constant $C_8$ and $E_2:=C_8\ell^{98/100}\log\ell$
$$G(k,s_1)\ge-E_2\qquad\text{for all }-1\le k\le y_R(s_1). \tag{10.9}$$
Proof. For $k\in K(s_1)$ this is (10.7), (10.8). Note that $y_R(s_1)=\lfloor X-3h_1\rfloor\ge0$. For $-1\le k\le y_R(s_1)-2\ell$ use (G1) with $k'=y_R(s_1)$. The only remaining case is $k=-1$ with $y_R(s_1)<2\ell-1$; then $G(-1,s_1)\ge G(-1,s_0)\ge-E_1$ by (G2), (10.4). ∎

## 11. Last stage and end of the proof of Proposition 5.1

Put $s_2:=\max(0,t_0-h_1)$. For $t_0\ge h_1$, $s_2=s_1$. For $t_0<h_1$, $s_2=0$ and, by (H1) and $Q_X(t_0)\le Q_X(0)$,
$$G(k,0)\ge Q_k(0)-Q_X(0)+(X-k)-2t_0\ge-2h_1\qquad(-1\le k\le X). \tag{11.1}$$
Let
$$k_1:=\max(0,X-2\ell),\qquad k_2:=\lfloor X-3h_1\rfloor,\qquad Y:=\lfloor X-\ell/2\rfloor .$$
For $\ell$ large, $0\le Y\le k_2<X$ and $k_1\le Y$. In both cases, by (10.9) or (11.1), with $E_3:=E_2+2h_1$,
$$G(k,s_2)\ge-E_3\qquad(-1\le k\le k_2). \tag{11.2}$$

*Functional.* On $[s_2,t_0]$ use Section 9 with these fixed $k_1,k_2$ and $\xi_k=1$ for $k\le Y$, $\xi_k=-9$ for $k>Y$; here $\nu=1$. With $\sigma$ as in (9.1), $\mathcal S(s)=\int_{s_2}^s\sigma\,dr$, put
$$\zeta_k(s)=Q_X(t_0)-(X-k)+2(t_0-s)-\mathcal S(s)-10(k-Y)_+ .$$
Then (9.2) holds, and $\varphi_k(s)=\exp(-[G(k,s)+\mathcal S(s)+10(k-Y)_+]/\kappa)$.

*Left end.* For $s\in[s_2,t_0]$ and $k\in\{k_1-1,k_1\}$ we have $G(k,s)\ge-E_3-1$. If $X\ge2\ell$, then $k_1=X-2\ell$, both sites lie in $[-1,X-2\ell]$, and (G3) gives $G\ge-2(t_0-s)\ge-2h_1$. If $X<2\ell$, then $k_1=0$, $G(-1,s)\ge G(-1,s_2)\ge-E_3$ by (G2), (11.2), and $G(0,s)\ge-E_3-1$ by (G5).

*Right end.* By (G4) for $k=k_2+1\le X$, $G(k_2+1,s)\ge-2\ell-2h_1$. Moreover $k_2+1\ge X-3h_1$ and $Y\le X-\ell/2$, so $10(k_2+1-Y)\ge5\ell-30h_1$. Hence $\varphi_{k_2+1}(s)\le\exp(-(3\ell-32h_1)/\kappa)\le1$ for $\ell$ large.

*Growth of $J$.* $J(s_2)\le(2\ell+1)(1+\Lambda)e^{E_3/\kappa}$ by (11.2). By (9.3), $J'\le\kappa^{-1}\ell^5\cdot3e^{(E_3+1)/\kappa}$ on $[s_2,t_0]$, an interval of length at most $h_1$. So $J(t_0)\le\ell^7e^{(E_3+1)/\kappa}$, and by (9.4) $\Phi(t_0)\le2\ell^7e^{(E_3+1)/\kappa}$. For $k_1\le k\le Y$ this means
$$G(k,t_0)\ge-E_3-1-\kappa\log(2\ell^7)-\mathcal S(t_0). \tag{11.3}$$
By (9.1) and Lemma 6.1 (with $p\equiv X$ on $[s_2,t_0]$; all sites $k_1\le k\le k_2+1$ satisfy $|k-X|\le2\ell$),
$$\mathcal S(t_0)\le C\Lambda h_1+C\Lambda B^{-3}\ell(\ell+h_1)\le C\ell^{0.04+0.9}+C\ell^{0.04-1.323+2}\le C\ell^{0.94}. \tag{11.4}$$

*End.* Recall $i=X-n$, $\ell\le n\le2\ell$. If $i\ge0$, then $k_1\le i\le X-\ell\le Y$, and (11.3), (11.4) give $G(i,t_0)\ge-C\ell^{0.98}\log\ell$. If $i=-1$, then $G(-1,t_0)\ge G(-1,s_2)\ge-E_3$ by (G2), (11.2). As $E_3\le C\ell^{0.98}\log\ell$ and $\ell^{0.98}\log\ell\le100\,\ell^{0.99}$, (10.2) holds with an absolute $C_1$.
This proves Proposition 5.1, and with Section 5 Theorem 1. ∎

## 12. Corollary 2 and Proposition 3

**Corollary 2(a).** $v_j(\tau)=M^{-1}u_j(\tau/M)$ solves (1.1) with forcing $M^{-2}f(\tau/M)\in[0,1]$ and data in $[0,1]$ (4.3). Apply Theorem 1. ∎

**Corollary 2(b).** *Existence and bound.* For $N\in\mathbb N$ let $u^{(N)}$ be the solution of the half-line chain on the sites $\{-N,-N+1,\dots\}$ with zero forcing and data $u_j(0)$, $j\ge-N$. By (a), $0\le u_j^{(N)}\le CM$ for all $t$, so $|(u_j^{(N)})'|\le C^2M^2$.
By the Arzelà–Ascoli theorem and a diagonal choice, a subsequence converges for every $j$, locally uniformly in $t$. The limit satisfies the integrated equations on $\mathbb Z$ and $0\le u_j\le CM$.
*Uniqueness.* Let $u,\tilde u$ be solutions with the same data and $|u_j|,|\tilde u_j|\le R$ on $[0,T]$, $d=u-\tilde u$. Then $|d_j'|\le2R|d_{j-1}|+R|d_j|+R|d_{j+1}|$, so $D=\sum_j2^{-|j|}d_j^2$ satisfies $D'\le C_RD$, $D(0)=0$. Hence $d=0$. ∎

**Proposition 3.** Nonnegativity is proved as in (F1). $\sum_ku_k^2$ is conserved, by (4.1). So the solution is global and bounded. Moreover
$$\frac d{dt}\sum_ku_k=\sum_k(u_k^2-u_ku_{k+1})=\frac12\sum_k(u_k-u_{k+1})^2=:\frac12D(t)\ge0 ,$$
and $\sum_ku_k\le(N\sum_ku_k^2)^{1/2}$ is bounded. So $\int_0^\infty D\,dt<\infty$. $D$ is Lipschitz, because $u$ and $u'$ are bounded; hence $D(t)\to0$, and $\max_ku_k-\min_ku_k\to0$. With $c^2=\frac1N\sum_ku_k(0)^2=\frac1N\sum_ku_k(t)^2$ we have
$\min_ku_k(t)\le c\le\max_ku_k(t)$, so $u_k(t)\to c$. A recurrent orbit that converges is constant. ∎

*Consequence for the integrability question.* Periodic Volterra and Toda lattices have nonconstant periodic orbits. A homeomorphism that maps orbits to orbits maps closed orbits to closed orbits, and by Proposition 3 every closed orbit of our chain on a ring (nonnegative states) is a single point. So the flow is not conjugate to such a lattice, not even
after a change of time along the orbits: there is no substitution of that type. The chain is a dissipative scheme (a conserved density and an entropy with production of one sign), not a dispersive one in the sense of Goodman and Lax, for which an additional conservation law is present.

## 13. Numerical checks (evidence only; nothing in the proof depends on them)

- `code_A/check_details.py`: exact computer algebra for the expansions in 8.4 and 8.6, for (4.2) and for the identity in Step 3 of Section 7: all residuals are zero.
- `code_A/check_identity.py` (output `check_identity.txt`): formula (9.7) with all boundary terms for 2000 random states and random $\xi_k\in\{1,-9\}$ (largest relative residual $8\cdot10^{-16}$); the averaging identity (7.2) along a computed solution for three choices of $(y,s,X,t_0,h)$, one of them with
  $y-h<-1$ (four decimals agree); the expansion for $a\le2<b$ in 8.2 and the formula for $U'$ in 8.6 (exact).
- `code_A/check_functional.py`: along a computed solution, (9.7) without the boundary terms agrees with a finite difference of $J$ up to a relative error $5\cdot10^{-4}$.
- `code_A/check_pointwise.py` (output `check_pointwise.txt`): Lemma 8.1 on $2.4\cdot10^7$ random points for each of twelve pairs $(\kappa,\Lambda)$, $10^{12}\le\kappa\le10^{30}$, $10^3\le\Lambda\le10^6$. Largest values: $\Lambda F_1\le4.9$ for $b<B$ (the proof gives $120$; near $a=b=1$ the
  true supremum is about $\frac92$); $F_{-9}\le113\Lambda$ for $b<B$ (proof: $C\Lambda$); $F_\xi\le2.02\,\Lambda\mathcal Kb$ for $b\ge B$ (proof: $91$).
- `code_A/window_averages.py` (output `window_averages.txt`): for five choices of forcing and data ($1500$ sites, $t\le500$) the largest average of $u_k^2$ over windows of $n=1,2,4,\dots,512$ sites is, for $n\ge4$, at most about $1+1/n$: $1.96,1.65,1.25,1.13,1.07,1.03,1.02,1.01,\dots$ for a front. This is the behaviour that (5.2) quantifies.
- `code_A/check_two_halves.py` (output `check_two_halves.txt`): the quantities $\max(-G)$ on the backward characteristic (cone estimate), on the moving window $K(s)$ (comparison with the plane) and at time $t_0$, divided by $\ell$, for $\ell=25,50,100,200$, many $(X,t_0)$ and three forcings: they are small and decrease with $\ell$ (for a front $0.038,0.011,0.005,0.001$).

## 14. How the result bears on the question of the sheet, and what stays open

Nazarov asks whether one can conclude that $u_j(t)\le100$, "say", for all $j$ and $t$. In the restatement on the sheet: is $\sup_{j,t}u_j(t)\le C$ for an absolute constant $C$? **Theorem 1 answers this: yes.** It supersedes the growth bounds of the first pass (like $\sqrt t$ in time, like $\sqrt k$ along
the chain) as qualitative statements; those remain better as explicit numbers for moderate $k$ and $t$.

Open: (a) an explicit moderate constant, in particular the literal value $100$ (simulations suggest that the supremum is about $1.45$). In our proof the condition $\Lambda=\ell_0^{1/25}\ge2048$ alone forces $\ell_0\ge2^{275}$, so the constant is absolute but useless in practice. (b) Whether averages over long
windows are at most $1+o(1)$ also near the forced end. We get $2+o(1)$, because of the crude bound (F2) for the energy input; in simulations with periodic and feedback forcing the long-time average of $fu_0$ never exceeded $1$ (`code_A/mean_inflow.py`, evidence only).

## 15. Literature

*Searches (22 December 2026):* web searches for the chain, for "energy-preserving chain", for the Desnyansky–Novikov (Katz–Pavlović) shell model with ratio $\lambda=1$, for semi-discrete one-entropy arguments; the first-pass report `targets/energy-chain/literature.md` (December 2026) covers the literature on dyadic models.
No work that contains Theorem 1 or treats bounded infinite-energy data for the constant-coefficient chain was found. Nearest hits: a preprint of 14 December 2026 on global $H^1$ regularity of the inviscid Obukhov model (arXiv:2612.22930), which rescales to
$u_k'=u_{k-1}u_k-au_{k+1}^2$ with $a<1$, a different chain with a different mechanism (a site that becomes nonpositive stays so); and Mailybaev, arXiv:1409.4682, where the Desnyansky–Novikov model with $\lambda=2^{3/2}$ is the Fourier side of a Burgers-type equation.

| Claim | Verdict |
|---|---|
| Theorem 1, Proposition 5.1, Corollary 2 | NEW AS FAR AS WE CAN TELL |
| Proposition 3 | elementary; new as far as we can tell, not claimed as important |
| Identities (4.1), (4.2); facts (F1), (F2) | first pass (N235); (4.1) and (4.2) elementary |

*Credit for the method.*
- One uniformly convex entropy suffices for a scalar convex conservation law: E. Yu. Panov, Mat. Zametki 55 (1994), no. 5, 116–129; Math. Notes 55 (1994), 517–525 (data taken from the citations in the next two papers). Second proof: C. De Lellis, F. Otto, M. Westdickenberg, *Minimal entropy conditions for Burgers equation*, Quart. Appl. Math. 62 (2004), 687–700, DOI 10.1090/qam/2104269
  (read in the authors' version: introduction and Sections 2–4). Our proof follows the structure of their Section 4: the primitive is a subsolution by convexity; it is a supersolution because the single entropy, tested with $\min\{h-\zeta-\delta,0\}$, controls the fourth central moment of $u$ (their Proposition 3.2). New here: the exponential weights
  $\varphi_k$ in place of that test function, the modified entropy $S$ and the inequality of Section 8 for the discrete chain, where neighbouring values are not close, the treatment of large values by (9.8) and the slack $\sigma$, and the quantitative version with errors summable over dyadic scales.
- A proof of the one-entropy theorem without Hamilton–Jacobi equations: S. G. Krupa, A. F. Vasseur, J. Hyperbolic Differ. Equ. 16 (2019), 157–191, DOI 10.1142/S0219891619500061 (abstract and introduction read).
- Dispersive schemes, for contrast: J. Goodman, P. D. Lax, Comm. Pure Appl. Math. 41 (1988), 591–613, DOI 10.1002/cpa.3160410506; C. D. Levermore, J.-G. Liu, Physica D 99 (1996), 191–216, DOI 10.1016/S0167-2789(96)00157-1 (bibliographic data and abstracts only).

## 16. What an auditor should attack hardest

1. **Lemma 8.1**: cases (B3) (diagonal function $W$, passage from $(a,a)$ to $(a,b)$, the sub-case $a<2\le b$) and (C2), (C3). Everything else in the functional is bookkeeping, but this inequality carries the proof.
2. **Lemma 9.1**: the index shift, the telescoping term $H$, the signs of the boundary terms, (9.8), and the cancellation of $\sigma\Phi$ (it needs (9.6), which holds for $J$ with possibly negative summands).
3. **Section 10**: the end weights (10.5) in the case $k_1=0$; the choice of $s_0$ in the three cases; the jumps of $K(s)$; the time $t_0<h_1$.
4. **Section 11**: the change of slope at $Y$, which makes the right end negligible, and its cost $C\Lambda h_1$ in (11.4).
5. **Proposition 7.1**: the averaging identity (7.2), the region $x<-1$, the mass law with weight $\hat\omega_{k-1}$, and the exponents.
6. **Uniformity in (5.2)**: no bound on $\sup u$ enters $\ell_0$, $C_1$; the finite bound $R$ is used only for $\limsup\mathcal A(\ell)\le1$.

## 17. Proposed sheet text (LaTeX)

```latex
\noindent\textbf{Our progress:} the question is answered in the affirmative: there is an absolute constant $C$ with
$\sup_{j\ge0,\,t\ge0}u_j(t)\le C$. The constant is not explicit in a useful sense; the literal value $100$ is not proved.

\begin{quote}
\textbf{Theorem.} There is an absolute constant $C$ such that for every measurable $f:[0,\infty)\to[0,1]$ and all data $u_j(0)\in[0,1]$ the
solution of $u_0'=f-u_0u_1$, $u_j'=u_{j-1}^2-u_ju_{j+1}$ $(j\ge1)$ satisfies $u_j(t)\le C$ for all $j\ge0$ and $t\ge0$. By
scaling, $0\le f\le M^2$ and $0\le u_j(0)\le M$ imply $u_j(t)\le CM$; the same bound holds for the two-sided chain on $\Z$.
\end{quote}
\noindent\emph{Proof in brief.} Let $\mathcal A(\ell)$ be the largest average of $u_k^2$ over windows of at least $\ell$ sites, over all
times up to $t_*$. Then $\mathcal A(\ell)\to$ a limit $\le1$ as $\ell\to\infty$ and $\sup u^2\le\ell\mathcal A(\ell)$, so it is enough to show
\[
\mathcal A(\ell)\le(1+C\ell^{-1/100})\max(\mathcal A(2\ell),2)\qquad(\ell\ge\ell_0)
\]
with absolute constants, and to multiply over dyadic scales. The heights $Q_k$, $Q_k-Q_{k-1}=u_k^2$, $Q_k'=-2u_k^2u_{k+1}$, solve a
discrete form of $Q_t+2Q_x^{3/2}=0$. Convexity gives a cone estimate $Q_X(t_0)\le Q_y(s)+(X-y)^3/(27(t_0-s)^2)+{}$error. The
opposite comparison with the plane solution of the constant state $1$ uses the entropy law
$u_k'=\mu_{k-1}-\mu_k+\frac12(u_{k-1}-u_k)^2$ with $\mu_k=\frac12u_k^2+u_ku_{k+1}$: the functional
$\sum_k\varphi_k[1+\Lambda(1-S(u_k))]$, $\varphi_k=\exp(-(Q_k-\mathrm{plane})/\kappa)$, $S(u)=u$ for $u\le2$ and
$2+2\log(u/2)$ for $u>2$, can grow only slowly, because $(2a^3-2)(1-a)+(a^2-1)(\frac32a^2-\frac32)=-\frac12(a-1)^4$.
All errors are $O(\ell^{99/100})$ on windows of length $\ell$.

\noindent\emph{Credit.} The argument is a quantitative version, for the discrete chain, of the proof by De~Lellis, Otto and
Westdickenberg \cite{DLOW} that one uniformly convex entropy suffices for a convex scalar conservation law (first proved by Panov
\cite{Panov}). The bound $u_0\le3/\sqrt2$ of the first pass is used at the forced end.

\noindent\emph{What remains.} An explicit moderate constant (simulations suggest a supremum near $1.45$).

\bibitem{DLOW} C.~De Lellis, F.~Otto, M.~Westdickenberg, \emph{Minimal entropy conditions for Burgers equation}, Quart.\ Appl.\
Math.\ \textbf{62} (2004), no.~4, 687--700; DOI~10.1090/qam/2104269.
\bibitem{Panov} E.~Yu.~Panov, \emph{Uniqueness of the solution of the Cauchy problem for a first order quasilinear equation with
one admissible strictly convex entropy}, Mat.\ Zametki \textbf{55} (1994), no.~5, 116--129 (Russian); English transl.\ Math.\
Notes \textbf{55} (1994), no.~5, 517--525.
```
