Curated by Paata Ivanisvili

# Supplement R6: the upper tail at the speed of the volume for every field of the class (S) with $C^2$ paths

**Status:** complete proof, written by the hostile auditor of R6 (Monday 21 December 2026, PT). It is the proof of §9 of `audit_hostile_A.md` (md5 60756282245d1a743b4548c3090a7840), with every step written out and the wording corrected (list in `audit_hostile_R6.md`, §1). It is to be read with `constructor_A.md` (md5 df87282ecaf0c9a6d70573834657c1b5; "[A]" below), whose notation is used and of which only §8 is replaced.

## 0. Statement

**Theorem R6.** *Let $m\ge2$, and let $F$ be a real centred stationary Gaussian field on $\mathbb R^m$ with a spectral density $\rho$ that satisfies*
$$\rho(\xi)\le C_0(1+|\xi|)^{-2s}\ \text{a.e.},\qquad\rho(\xi)\ge c_0|\xi|^{-2s}\ \text{for a.e. }|\xi|\ge A,\tag{S}$$
*with some real $s>\frac m2+2$, $A\ge1$, $C_0\ge c_0>0$. Then Theorems 1, 2, 3 and Corollary 4 of [A] hold for $F$, word for word; the constants of Theorem 2 depend only on $m,s,A,c_0,C_0$. So do the statements of [A] on $F=q*W$ (finite range included) for every $s>\frac m2+2$.*

*Remark (the range is the natural one).* Under (S), $F$ has $C^2$ paths if and only if $s>\frac m2+2$. "If" is [A] Lemma 3.2. "Only if": when the paths are $C^2$, the second difference quotients of $F$ converge almost surely, hence (they are Gaussian) in $L^2$, and Fatou's lemma gives $\int\xi_i^4\rho\,d\xi<\infty$ for all $i$; with the lower bound in (S), $\int_{|\xi|\ge A}|\xi|^{4-2s}d\xi<\infty$, i.e. $2s-4>m$. For $m=2$ the range is $s>3$, as in [A]; the theorem is new for $m\ge3$ and $\frac m2+2<s\le\frac{3m}2$.

**Notation.** $\gamma:=s-\frac m2>2$, $D:=\lceil s\rceil$, so $D+1>s>\gamma$. $K_B$, $m_K$, $r_*$, $\mathcal C$ (finite, sparse), $Q_a$, $\mathcal D=\mathcal D(\mathcal C)$, $\Gamma(\delta)=\frac\delta{8\sqrt m}\mathbb Z^m$, $\chi$, peaks, crowded cubes, $\mathcal T$, $N_0=5(D+1)^mM^m$, $M\ge4\sqrt m$ a power of 2: as in [A]. $\mathsf X:=C^2(\mathcal D)$, a separable Fréchet space, and $\mu$ is the law of $F|_{\mathcal D}$ on $\mathsf X$. $C,c>0$ depend only on $m,s,A,c_0,C_0$; *they never depend on $M$, $\ell$, $\mathcal C$, or on the configurations below.* As in [A] §8, $C_6=C_6(m)$ is such that for every $\delta$ at most $C_6$ points of $\Gamma(\delta)$ lie in a ball of radius $4\delta$, and at most $C_6$ points of $\Gamma(r_*)$ within $r_*/16$ of one cube $Q_a$.

## 1. What is taken from [A], and why it holds for all $\gamma>2$

| part of [A] | what it uses about $s$ | places where $s>\frac{3m}2$ (i.e. $\gamma>m$) occurs |
|---|---|---|
| §2 | $s>\frac m2+2$ ($H\subset H^s\subset C^2$); $D+1>s>\gamma$ | the first line of §2.1, "$\gamma:=s-\frac m2>m\ge2$" (a definition; read "$>2$") |
| Lemma 3.1 | $\beta_1=\min(\gamma-2,D+1-s)>0$ | none |
| Lemma 3.2 | $\gamma>2$ (variances and Kolmogorov exponent of the second derivatives of the high part); $D+1>\gamma$ (low part) | none |
| Lemma 3.3 | Lemmas 3.1, 3.2 | none |
| Lemma 3.4 | nothing ($r_*$ depends on $m,A$) | none |
| Lemma 3.5 | $s\ge1$ (the norms $H^{s\pm1}$); here only one ball is needed, see 2.3 | none |
| Lemma 3.6, §4 | $C^2$ paths | none |
| Lemma 5.1 | $\deg P\le D$ | none |
| Prop. 6.1 | $\gamma>2$ (the sum $\sum_p2^{-p(\gamma-2)}$) | none (not needed below) |
| §7 | nothing | none |
| §8 | **$\gamma>m$**: $\varepsilon_1=\frac{\gamma-m}{2\gamma}$, $\beta=\frac{\gamma-m}2$ in Lemma 8.1, $\theta=\frac{\beta\log2}4$ and the factor $M^{-\beta}$ in Prop. 8.2 | replaced by §§3–5 below |
| 9.1, 9.3, 9.5 | Theorem 2, Lemma 3.6, (2.1) of [A] | none |
| 9.2 | an integer $n_0\in(\frac m2+1,s]$ exists, since $s-1>\frac m2+1$ | none |
| 9.4 | Theorem 2 in dimension $k$, $2\le k\le m-1$, for $F\vert_\sigma$ | "$s_k>\frac{3k}2$ because $s>\frac{3m}2$, $k\le m$"; see §6 |
| §10, Theorem 3 | $h_R\in H^s$ | none |
| §10, Cor. 4 | $\int\lvert\xi\rvert^{2+2\alpha}\rho<\infty$ for some $\alpha\in(\frac m{m+1},1)$ | "$2s-m>2m\ge4$"; see §6 |
| §10, finite range | (S) for $\lvert\hat q\rvert^2$ | "for every $s>\frac{3m}2$" (the argument works for every $s>\frac m2+2$) |

The remaining occurrences (Claims, summary of the method, §§1, 11, 14, 15) are statements or comments, not steps.

We shall use: **(A1)** [A] Lemma 3.3: $\mathbb P\{K_B(F)>t_B\ \forall B\in\mathfrak B\}\le\exp(-c_1\sum t_B^2)$ for finite families of balls of radius $\le1$ with overlap $\le N_1$ at each scale and $t_B\ge2m_K$. **(A2)** [A] (7.1) and Lemma 7.1 (selection). **(A3)** [A] Lemma 3.4: a linear map $\mathcal E:H^s\to H$ with $\mathcal E\varphi=\varphi$ on $\mathcal D$, $\|\mathcal E\varphi\|_H\le C\|\varphi\|_{H^s}$.

## 2. One ball

**Lemma 2.1.** *Let $g$ be $C^2$ in a neighbourhood of $B=B(0,1)$, $K=K_B(g)$, $n\ge1$. Then $\int_B|\det D^2g|\,\mathbf 1\{|\nabla g|\le n\}dx\le C(1+K)^m(1+n)^m$, $C=C(m,D)$.*

*Proof* ([A], proof of Lemma 5.1). $g=P+\mathsf R$, $P\in\mathcal P_D$, $|\nabla\mathsf R|,\|D^2\mathsf R\|\le K$ on $B$. On the domain of integration $|\partial_jP|\le n+K=:T$. By the Laplace expansion $|\det D^2g|\le C\sum_{|I|=|J|}K^{m-|I|}|\det(\partial_i\partial_jP)_{i\in I,j\in J}|$. Let $|I|=|J|=k\ge1$ and fix $x_{I^c}\in[-1,1]^{I^c}$. The minor is the Jacobian of the polynomial map $x_I\mapsto(\partial_jP)_{j\in J}$ of $\mathbb R^k$; by Sard's theorem and Milnor's lemma almost every value is taken at most $(D-1)^k$ times, so by the area formula $\int_{\mathbb R^I}|\det(\partial_i\partial_jP)_{I,J}|\mathbf 1\{|\partial_jP|\le T\,\forall j\in J\}dx_I\le(D-1)^k(2T)^k$. The term $k=0$ is $\le CK^m$. Sum up and use $n+K\le(1+n)(1+K)$. $\square$

**Lemma 2.2.** *Let $B=B(c,\varrho)$, $0<\varrho\le1$, $0<\sigma\le1$, and for $z\in\mathbb R^{m+1}$ let $\mathsf G_z(x)=\sigma\varrho^\gamma(z_0+\sum_{q=1}^mz_q(x-c)_q/\varrho)$. Let $\mathcal O_1=\{|z|\le1\}$ and $\mathcal O_T=\{T/2<|z|\le T\}$ for $T=2,4,8,\dots$, and let $\zeta$ be standard normal in $\mathbb R^{m+1}$. For all $g$ of class $C^2$ near $B$, $\ell\in\mathbb R$, $h>0$ and $T\in\{1,2,4,\dots\}$*
$$\mathbb E\big[\#\{x\in B:\nabla(g+\mathsf G_\zeta)(x)=0,\ |g(x)+\mathsf G_\zeta(x)-\ell|\le h\varrho^\gamma\}\,\mathbf 1_{\mathcal O_T}(\zeta)\big]\le Ce^{-T^2/16}\,h\,(1+K_B(g))^m,\qquad C=C(m,D,\sigma).$$

*Proof.* By scaling $c=0$, $\varrho=1$. The count is a Borel function of $(g+\mathsf G_\zeta)|_B\in C^2(B)$ ([A], proof of 5.1). On $\mathcal O_T$ the density of $\zeta$ is at most $Ce^{-T^2/16}e^{-|z|^2/4}$. Critical points of $g+\mathsf G_z$ are the solutions of $\nabla g(x)=-\sigma(z_1,\dots,z_m)$ and do not depend on $z_0$; for each of them the values $z_0$ with $|g(x)+\mathsf G_z(x)-\ell|\le h$ form an interval of length $2h/\sigma$. By the area formula for $-\nabla g$ the expectation is at most
$$Ce^{-T^2/16}\,\frac{2h}\sigma\,\sigma^{-m}\int_B|\det D^2g(x)|\,e^{-|\nabla g(x)|^2/(4\sigma^2)}dx .$$
Finally $e^{-|v|^2/(4\sigma^2)}\le\sum_{n\ge1}e^{-(n-1)^2/(4\sigma^2)}\mathbf 1\{|v|\le n\}$, and Lemma 2.1 applies to each term; $\sum_ne^{-(n-1)^2/(4\sigma^2)}(1+n)^m<\infty$. $\square$

**2.3 One innovation.** *There is $\sigma\in(0,1]$, depending only on $m,s,A,c_0,C_0$, with the following property. Let $\mathcal C$ be sparse, $\varrho\in\{\frac14r_*2^{-j}:j\ge0\}$, $B(c,2\varrho)\subset\mathcal D$, and for $z\in\mathbb R^{m+1}$*
$$G_z(x)=\sigma\varrho^\gamma\chi\Big(\frac{x-c}\varrho\Big)\Big(z_0+\sum_{q=1}^mz_q\frac{(x-c)_q}\varrho\Big).$$
*There is a random element $F_0$ of $\mathsf X$ such that for a standard normal $\zeta$ independent of $F_0$ the field $F_0+G_\zeta$ has the law $\mu$.*

*Proof* ([A] Lemma 3.5 with $L=1$). $G_z=\sigma\sum_qz_q\varphi_q$ with $\|\varphi_q\|_{H^t}\le C\varrho^{\gamma+m/2-t}=C\varrho^{s-t}$ for integers $0\le t\le\lceil s\rceil+1$, so $\|\varphi_q\|_{H^s}\le C$ by interpolation, and $\|\sum_q\mathsf c_q\mathcal E\varphi_q\|_H\le\sigma^{-1}|\mathsf c|$ for a suitable $\sigma$ by (A3). By duality $K_F-\sigma^2\sum_q\mathcal E\varphi_q\otimes\mathcal E\varphi_q$ is positive semidefinite; let $F_0$ be a Gaussian field with this covariance. $F_0+\sigma\sum\zeta_q\mathcal E\varphi_q$ has the law of $F$, so $F_0$ has a $C^2$ version, and $\mathcal E\varphi_q=\varphi_q$ on $\mathcal D$. $\square$

Note: $G_z=0$ outside a compact subset of the open ball $B^\circ(c,2\varrho)$; $G_z$ is affine on $B=B(c,\varrho)$, so $K_B(u+G_z)=K_B(u)$; and $|\partial^\alpha G_z|\le C|z|\varrho^{\gamma-|\alpha|}$ for $|\alpha|\le2$.

**Lemma 2.4 (resampling).** *In the situation of 2.3 let $p_0=\mathbb P\{|\zeta|\le1\}$, let $\pi$ be the law of $\zeta$ given $|\zeta|\le1$, and let $\kappa(u,dz)$ be a regular conditional distribution of $\zeta$ given $F_0+G_\zeta=u$, a probability kernel from $\mathsf X$ to $\mathbb R^{m+1}$. For Borel functions $\Phi:\mathsf X\times\mathbb R^{m+1}\to[0,\infty]$ and $\Psi:\mathsf X\to[0,\infty]$ put*
$$(\mathcal Q_\Phi\Psi)(u)=\int\kappa(u,dz)\,\Phi(u,z)\int\pi(dz')\,\Psi(u-G_z+G_{z'}).$$
*Then*
$$\int\mathcal Q_\Phi\Psi\,d\mu\ \le\ p_0^{-1}\ \sup_{v\in\mathsf X}\mathbb E\,\Phi(v+G_\zeta,\zeta)\ \int\Psi\,d\mu.\tag{E1}$$

*Proof.* The pair $(F_0+G_\zeta,\zeta)$ has the law $\mu(du)\kappa(u,dz)$. So the left side is $\mathbb E[\Phi(F_0+G_\zeta,\zeta)\Psi(F_0+G_{\zeta'})]$ with $F_0,\zeta,\zeta'$ independent, $\zeta'\sim\pi$. Given $F_0=v$ the two factors are independent; the mean of the first is at most the supremum in (E1), the mean of the second is $p_0^{-1}\mathbb E[\Psi(v+G_\zeta)\mathbf 1\{|\zeta|\le1\}]\le p_0^{-1}\mathbb E\Psi(v+G_\zeta)$. Integrate over the law of $F_0$. $\square$

*What the lemma says:* the resampled field $F_0+G_{\zeta'}$ does not have the law $\mu$, but a law with density at most $p_0^{-1}$ with respect to $\mu$; so in the next step we may start again from $\mu$, at the price of the factor $p_0^{-1}$. No independence between bumps of different balls is used.

## 3. Shapes, positions, and the chain

A **shape** $\mathfrak s$ is a finite rooted forest whose nodes $i$ carry $\delta_i\in\{2^{-j}r_*:j\ge0\}$, $u_i\in\mathbb N_0$, $k_i\in\{1,2,4,\dots\}$; put $r_i=2^{-u_i}\delta_i$, $\varrho_i=\delta_i/4$; roots have $\delta_i=r_*$, a child $i$ of $p$ has $\delta_i\in\{2^vr_p:0\le v\le u_p\}$. Isomorphic shapes are identified. As $\delta_i\le\delta_p$ for a child, we can and do number the nodes of one representative such that $\delta_1\ge\delta_2\ge\dots\ge\delta_L$ and $p(i)<i$ for every non-root $i$ ($p(i)$ = parent). $\operatorname{ch}(i)$ is the set of children of $i$.

A **position** $\mathfrak p$ of $\mathfrak s$ consists of $c_i\in\Gamma(\delta_i)$ with $B(c_i,2\varrho_i)\subset\mathcal D$ and dyadic cubes $Q'_i$ of side $r_i/M$ ($i\le L$). $B_i:=B(c_i,\varrho_i)$. It is *admissible* if $|c_i-c_l|\ge3\varrho_i$ whenever $i\ne l$, $\delta_i=\delta_l$, and the cubes $Q'_i$ of equal side are pairwise different.

Let $h_i>0$ be given. $\mathsf A_{\mathfrak p}\subset\mathsf X$ is the set of all $u$ for which there are points $x_i\in Q'_i\cap B(c_i,\delta_i/16)$, $i\le L$, with
$$\nabla u(x_i)=0,\quad|u(x_i)-\ell|\le h_i\varrho_i^\gamma,\quad K_{B_i}(u)\le k_i;\qquad x_l\notin B^\circ(c_i,2\varrho_i)\ (l<i);\qquad|x_{p(i)}-c_i|\le3\delta_i\ (i\text{ not a root}).\tag{3.1}$$
All conditions are closed and the points range over $\sigma$-compact sets, so $\mathsf A_{\mathfrak p}$ is an $F_\sigma$ set.

*Labels:* $T=(T_i)$, $\lambda=(\lambda_i)$ in $\{1,2,4,\dots\}^L$. For a constant $C_9$ to be fixed let
$$\Phi_l(u,z)=\mathbf 1_{\mathcal O_{T_l}}(z)\,\mathbf 1\{K_{B_l}(u)\le k_l+C_9\lambda_l\}\,\#\{x\in B_l\cap Q'_l:\nabla u(x)=0,\ |u(x)-\ell|\le h_l\varrho_l^\gamma,\ |x-c_j|\le3\delta_j\ \forall j\in\operatorname{ch}(l)\},$$
$\Psi_0=1$, $\Psi_n=\mathcal Q^{(n)}_{\Phi_n}\Psi_{n-1}$ ($1\le n\le L$), where $\mathcal Q^{(n)}$, $G^{(n)}$, $\kappa_n$ belong to the ball $B_n$. These are Borel functions, and by induction:

> (3.2) *$\Phi_n$ depends on $\mathfrak p$ only through $c_n$, $Q'_n$ and $c_j$, $j\in\operatorname{ch}(n)$. $\Psi_n$ depends on $\mathfrak p$ only through $c_i,Q'_i$ with $i\le n$ and the $c_j$ with $p(j)\le n$.*

**Lemma 3.1 (the chain).** *There are $C_9,C_{10}$ (depending on $m,\gamma,\chi$) such that for every admissible $\mathfrak p$ and every $u\in\mathsf A_{\mathfrak p}$*
$$1\le\sum_{(T,\lambda)\in\Lambda}\Psi_L(u),\qquad\Lambda=\Big\{(T,\lambda):\sum_l\lambda_l^2\le C_{10}\sum_n(1+T_n)^2\Big\}.$$

*Proof.* By definition $\Psi_L(u)=\mathbb E\prod_{l=1}^L\Phi_l(u^{(l)},z_l)$, where $u^{(L)}=u$ and, for $n=L,L-1,\dots,1$, $z_n$ has the law $\kappa_n(u^{(n)},\cdot)$, $z'_n$ the law $\pi$, independently, and $u^{(n-1)}=u^{(n)}-G^{(n)}_{z_n}+G^{(n)}_{z'_n}$. We show more: for **all** $z_1,\dots,z_L\in\mathbb R^{m+1}$ and all $z'_n$ with $|z'_n|\le1$, if $T_n$ is defined by $z_n\in\mathcal O_{T_n}$, there is $\lambda$ with $(T,\lambda)\in\Lambda$ and $\Phi_l(u^{(l)},z_l)\ge1$ for all $l$. Taking expectations of $1\le\sum_\Lambda\prod_l\Phi_l$ gives the lemma.

*(i) The points.* Let $x_1,\dots,x_L$ be as in (3.1). For $n>l$ the function $G^{(n)}$ vanishes near $x_l$, because $x_l\notin B^\circ(c_n,2\varrho_n)$. So $u^{(l)}=u$ near $x_l$; hence $\nabla u^{(l)}(x_l)=0$, $|u^{(l)}(x_l)-\ell|\le h_l\varrho_l^\gamma$. Also $x_l\in Q'_l\cap B(c_l,\delta_l/16)\subset Q'_l\cap B_l$ and $|x_l-c_j|\le3\delta_j$ for $j\in\operatorname{ch}(l)$. So the number in $\Phi_l(u^{(l)},z_l)$ is at least 1.

*(ii) The roughness.* $u^{(l)}=u+\sum_{n>l}g_n$, $g_n=G^{(n)}_{z'_n}-G^{(n)}_{z_n}$, $|\partial^\alpha g_n|\le C(1+T_n)\varrho_n^{\gamma-|\alpha|}$, $\operatorname{supp}g_n\subset B(c_n,2\varrho_n)$, $\varrho_n\le\varrho_l$. Let $\mathcal I(l,p)=\{n>l:\varrho_n=2^{-p}\varrho_l,\ B(c_n,2\varrho_n)\cap B_l\ne\varnothing\}$. By admissibility at most $C_m$ of the balls $B(c_n,2\varrho_n)$ of one scale contain a given point. Taking the polynomial $0$ in the definition of $K_{B_l}$,
$$K_{B_l}\Big(\sum_{n>l}g_n\Big)\le C\sum_{p\ge0}\sum_{|\alpha|\le2}\varrho_l^{|\alpha|-\gamma}(2^{-p}\varrho_l)^{\gamma-|\alpha|}\max_{\mathcal I(l,p)}(1+T_n)\le C\sum_{p\ge0}2^{-p(\gamma-2)}\max_{\mathcal I(l,p)}(1+T_n).$$
Let $\lambda_l$ be the smallest element of $\{1,2,4,\dots\}$ with $1+T_n\le\lambda_l2^{p(\gamma-2)/2}$ for all $p$ and $n\in\mathcal I(l,p)$. The last sum is $\le\lambda_l\sum_p2^{-p(\gamma-2)/2}$, so $K_{B_l}(u^{(l)})\le k_l+C_9\lambda_l$.

*(iii) $(T,\lambda)\in\Lambda$.* If $\lambda_l>1$, then $\lambda_l/2$ violates the condition, so $\lambda_l^2\le4\cdot2^{-p(\gamma-2)}(1+T_n)^2$ for some $p$ and $n\in\mathcal I(l,p)$. Hence
$$\sum_l\lambda_l^2\le\sum_l(1+T_l)^2+4\sum_n(1+T_n)^2\sum_{p\ge0}2^{-p(\gamma-2)}\#\{l:n\in\mathcal I(l,p)\}\le C_{10}\sum_n(1+T_n)^2,$$
because for given $n,p$ the centres $c_l$ with $n\in\mathcal I(l,p)$ belong to balls of one radius $\varrho_l=2^p\varrho_n$, are $3\varrho_l$-separated and lie within $2\varrho_n+\varrho_l\le3\varrho_l$ of $c_n$. $\square$

## 4. The sum over all positions costs no entropy

**Proposition 4.1.** *For every shape $\mathfrak s$, all $h_i>0$ and every choice of the centres $c_i$ of the roots,*
$$\sum_{\mathfrak p}\mathbb P\{F\in\mathsf A_{\mathfrak p}\}\le\prod_{i=1}^LC^{1+\#\operatorname{ch}(i)}\,h_i\,(1+k_i)^m,\tag{E2}$$
*the sum being over all admissible positions with these centres of the roots (all $Q'_i$, and all $c_i$ of the non-roots).*

*Proof.* **(a) Fixed labels.** Fix $(T,\lambda)$. For $0\le n\le L$ let $\mathcal S_n=\sum\int\Psi_n\,d\mu$, where the sum runs over all variables on which $\Psi_n$ depends except the fixed centres of the roots: the $Q'_i$, $i\le n$, and the $c_j$ with $p(j)\le n$ (this includes $c_i$ for every non-root $i\le n$, as $p(i)<i$). *Here $c_j$ runs over all points of $\Gamma(\delta_j)$ with $B(c_j,2\varrho_j)\subset\mathcal D$ and $Q'_i$ over all dyadic cubes of side $r_i/M$; admissibility is dropped*, which can only increase sums of non-negative terms, and $\Psi_n$ is defined for all these positions. $\mathcal S_0=1$. We claim
$$\mathcal S_n\le a_n\mathcal S_{n-1},\qquad a_n=C\,C_6^{\#\operatorname{ch}(n)}e^{-T_n^2/16}h_n(1+k_n+C_9\lambda_n)^m .\tag{4.2}$$
Fix the variables that occur in $\mathcal S_{n-1}$. The centre $c_n$ is one of them, or the fixed centre of a root. The variables that occur in $\mathcal S_n$ but not in $\mathcal S_{n-1}$ are $Q'_n$ and $c_j$, $j\in\operatorname{ch}(n)$. By (3.2) $\Psi_{n-1}$ does not depend on them, and neither do $G^{(n)},\kappa_n$, which depend on $c_n$ only. So the partial sum of $\int\Psi_nd\mu$ over them is $\int\mathcal Q^{(n)}_{\bar\Phi_n}\Psi_{n-1}\,d\mu$, where $\bar\Phi_n$ is the sum of $\Phi_n$ over $Q'_n$ and $c_j$, $j\in\operatorname{ch}(n)$. A point $x$ lies in exactly one cube $Q'_n$, and for each $j\in\operatorname{ch}(n)$ at most $C_6$ points of $\Gamma(\delta_j)$ lie within $3\delta_j$ of $x$. Hence
$$\bar\Phi_n(u,z)\le C_6^{\#\operatorname{ch}(n)}\,\mathbf 1_{\mathcal O_{T_n}}(z)\,\mathbf 1\{K_{B_n}(u)\le k_n+C_9\lambda_n\}\,\#\{x\in B_n:\nabla u(x)=0,\ |u(x)-\ell|\le h_n\varrho_n^\gamma\}.$$
For $u=v+G^{(n)}_\zeta$ we have $K_{B_n}(u)=K_{B_n}(v)$, and Lemma 2.2 with $g=v$ gives $\mathbb E\bar\Phi_n(v+G^{(n)}_\zeta,\zeta)\le p_0a_n$ for every $v\in\mathsf X$. So (E1) bounds the partial sum by $a_n\int\Psi_{n-1}d\mu$; sum over the variables of $\mathcal S_{n-1}$. This proves (4.2), and $\mathcal S_L\le\prod_na_n$.

*The order matters:* the sum over $Q'_n$ and the $c_j$ is taken *before* the supremum over $v$ in (E1). In the steps $j>n$ the centre $c_j$ was a parameter, and the bound $a_j$ does not depend on it.

**(b) Labels.** By Lemma 3.1, $\mathbb P\{F\in\mathsf A_{\mathfrak p}\}\le\sum_{(T,\lambda)\in\Lambda}\int\Psi_Ld\mu$ for admissible $\mathfrak p$; $\Lambda$ does not depend on $\mathfrak p$. Interchanging the sums, the left side of (E2) is $\le\sum_{(T,\lambda)\in\Lambda}\mathcal S_L\le\sum_{(T,\lambda)\in\Lambda}\prod_na_n$. Let $e_0=1/(64C_{10})$. On $\Lambda$, $1\le\prod_n\exp(e_0C_{10}(1+T_n)^2-e_0\lambda_n^2)$, and $e_0C_{10}(1+T)^2\le\frac{T^2}{32}+1$. As $1+k_n+C_9\lambda_n\le(1+k_n)(1+C_9\lambda_n)$,
$$\sum_{(T,\lambda)\in\Lambda}\prod_na_n\le\prod_n\Big[C\,C_6^{\#\operatorname{ch}(n)}h_n(1+k_n)^m\sum_Te^{1-T^2/32}\sum_\lambda(1+C_9\lambda)^me^{-e_0\lambda^2}\Big].\qquad\square$$

*Remark.* For one fixed family of balls (no sums) the same proof gives Proposition 6.1 of [A] for all $\gamma>2$, without the almost orthogonality of nested bumps. The point of (E2): the position of a child costs only a constant, not $(\delta_{p(i)}/\delta_i)^m$, and the position of $Q'_i$ costs nothing, not $(2^{u_i}M)^m$.

## 5. The union bound (replaces [A] Lemma 8.1 and Proposition 8.2)

*Data* $\mathfrak d$, *admissible data* and the events $E(\mathfrak d)$ are those of [A] §8; so $\mathfrak d=(\mathfrak s,\mathfrak p)$, and by [A] §8 only admissible data occur on $\Omega_*\cap\{\mathcal T\ne\varnothing\}$. (A datum determines its shape; for the chosen representative of the shape it determines at least one position. So a sum over data is at most the sum over shapes and positions.) Put
$$h_i=2k_i\Big(\frac{4\sqrt m\,2^{-u_i}}M\Big)^\gamma .$$

**5.1 $E(\mathfrak d)\subset\{F\in\mathsf A_{\mathfrak p}\}$.** On $E(\mathfrak d)$ take for $x_i$ the selected peaks. By Lemma 7.1 of [A]: $x_i\in Q'_i$, $|x_i-c_i|\le\delta_i/16$; $\nabla F(x_i)=0$; by (a) and the choice of $k_i$, $|F(x_i)-\ell|\le2k_i(\sqrt mr_i/M)^\gamma=h_i\varrho_i^\gamma$; $K_{B_i}(F)\le k_i$. By (c), $|x_i-x_l|\ge\min(\delta_i,\delta_l)$ for all $i\ne l$, so for $l<i$ (where $\delta_l\ge\delta_i$) $|x_l-c_i|\ge\frac{15}{16}\delta_i>2\varrho_i$. By (d), $|x_{p(i)}-c_i|\le2\delta_i+\frac{\delta_i}{16}\le3\delta_i$.

**5.2 Roughness.** Let $\mathsf R_{\mathfrak p}$ be the event that for every $i$ with $k_i\ge\max(2,4m_K)$ one of $K_{B_i}(F),K_{B'_i}(F)$ exceeds $k_i/2$, $B'_i=B(c(Q'_i),\sqrt mr_i/M)$. Then $E(\mathfrak d)\subset\mathsf R_{\mathfrak p}$, and for admissible $\mathfrak p$, by (A1) with $t_B=k_i/2\ge2m_K$ for each of the at most $2^L$ choices of one ball for each of these nodes (the overlap at each scale is at most $C_m$; the other nodes have $k_i\le C$),
$$\mathbb P(\mathsf R_{\mathfrak p})\le\prod_iCe^{-ck_i^2}.$$

**5.3 Number of positions.** *For a given shape and given centres of the roots there are at most $\prod_iC^{1+\#\operatorname{ch}(i)}(2^{u_i}M)^m$ admissible positions with $\mathsf A_{\mathfrak p}\ne\varnothing$.* Go from the roots to the leaves. Given $c_i$, the cube $Q'_i$ has side $r_i/M=2^{-u_i}\delta_i/M$ and meets $B(c_i,\delta_i/16)$: at most $C(2^{u_i}M)^m$ choices. Given $Q'_i\ni x_i$, the centre of each child $j$ satisfies $|c_j-c(Q'_i)|\le3\delta_j+\sqrt mr_i/M\le4\delta_j$, since $r_i\le\delta_j$: at most $C$ choices.

**5.4 Hölder's inequality.** Let $\varepsilon=\frac\gamma{2(\gamma+m)}\in(0,\frac12)$, so $\gamma(1-\varepsilon)-m\varepsilon=\frac\gamma2$. As $\mathbb P(\mathsf A\cap\mathsf R)\le\mathbb P(\mathsf A)^{1-\varepsilon}\mathbb P(\mathsf R)^\varepsilon$, Hölder's inequality for the sum over the positions of 5.3, (E2), 5.2 and 5.3 give for fixed shape and fixed centres of the roots
$$\sum_{\mathfrak p}\mathbb P^*(E(\mathfrak s,\mathfrak p))\le\Big(\sum_{\mathfrak p}\mathbb P\{F\in\mathsf A_{\mathfrak p}\}\Big)^{1-\varepsilon}\Big(\sum_{\mathfrak p}\mathbb P(\mathsf R_{\mathfrak p})\Big)^\varepsilon\le\prod_iC_{11}^{1+\#\operatorname{ch}(i)}w(u_i,k_i),\quad w(u,k)=(1+k)^{m+1}e^{-c_{11}k^2}\Big(\frac{2^{-u}}M\Big)^{\gamma/2},\tag{5.1}$$
with $C_{11}\ge1$, $c_{11}>0$ *independent of $M$*.

**Proposition 5.5.** *Let $\theta=\frac{\gamma\log2}8$. $M$ can be fixed, depending only on $m,s,A,c_0,C_0$, such that $\mathbb P^*\{|\mathcal T|\ge T\}\le\exp(-9^{-m}\theta T+\theta|\mathcal C|)$ for every finite sparse $\mathcal C$ and $T>0$.*

*Proof.* By (e) of Lemma 7.1, $\{|\mathcal T|\ge T\}$ is, up to a null set, contained in the union of the $E(\mathfrak d)$ with $9^m\sum_i(1+u_i)\ge T$. There are countably many data, so
$$\mathbb P^*\{|\mathcal T|\ge T\}\le e^{-9^{-m}\theta T}\sum_{\mathfrak d}\mathbb P^*(E(\mathfrak d))\prod_ie^{\theta(1+u_i)} .$$
*Trees.* If $\mathsf A_{\mathfrak p}\ne\varnothing$ for an admissible $\mathfrak p$, a node $i$ has at most $C_6$ children of each scale $\delta'\in\{2^vr_i:0\le v\le u_i\}$, because their centres are different points of $\Gamma(\delta')\cap B(x_i,3\delta')$. Only shapes with this property contribute. Let $W_n$ be the supremum over $\delta$ of $\sum\prod_iC_{11}^{1+\#\operatorname{ch}(i)}w(u_i,k_i)e^{\theta(1+u_i)}$ over all shapes with this property that are trees with at most $n$ generations and root scale $\delta$; $W_0=0$. An isomorphism class of trees is given by the labels of the root and, for each of the $u+1$ scales, a multiset of at most $C_6$ classes of subtrees. With $C_{12}=\sum_kC_{11}(1+k)^{m+1}e^{-c_{11}k^2}$,
$$W_{n+1}\le\sum_{u\ge0}C_{12}M^{-\gamma/2}2^{-\gamma u/2}e^{\theta(1+u)}\Big(\sum_{q=0}^{C_6}(C_{11}W_n)^q\Big)^{u+1}.$$
Let $\eta_0=\min(\frac1{2C_{11}},\frac\theta{2C_{11}},\frac\theta{C_6})$. If $W_n\le\eta_0$, the bracket is $\le(1-C_{11}W_n)^{-1}\le e^{2C_{11}W_n}\le e^\theta$, and as $e^{2\theta u}=2^{\gamma u/4}$,
$$W_{n+1}\le C_{12}M^{-\gamma/2}e^{2\theta}\sum_{u\ge0}2^{-\gamma u/4}\le\eta_0,$$
*provided $M$ is large enough; we fix such an $M$* ($C_{11},C_{12},\theta,\eta_0$ do not depend on $M$). So $W_n\le\eta_0$ for all $n$.
*Forests.* The centres of the roots are different points of $\Gamma(r_*)$ within $r_*/16$ of the cubes $Q_a$, $a\in\mathcal C$; there are at most $C_6|\mathcal C|$ such points, and each of them is the centre of no root or of one, with its tree. The right side of (5.1) is multiplicative over the trees, so the sum over all data is at most $(1+\eta_0)^{C_6|\mathcal C|}\le e^{\theta|\mathcal C|}$. $\square$

## 6. Conclusion

**Theorem 2.** The deduction from Proposition 8.2 in [A] §8 uses only its statement (with some $\theta>0$ and a fixed $M$), (7.1), the sparse residue classes and the union bound over $r_*^{-m}$ small cubes; with Proposition 5.5 it is unchanged, with $c=9^{-m}\theta/(2^mN_0)$.

**Theorem 1.** [A] §9 with one change, in 9.4. The sentence "and $s_k>\frac{3k}2$ because $s>\frac{3m}2$, $k\le m$" is replaced by: "*and $s_k-\frac k2=s-\frac m2=\gamma>2$, i.e. $s_k>\frac k2+2$, so Theorem 2 (dimension $k\ge2$) applies to $F|_\sigma$*". The bounds (S) for $\rho_k$ are the integrals of (S) over $\mathbb R^{m-k}$, convergent since $2s>m-k$. For $\dim\sigma=1$ the area formula is used, not Theorem 2. There is no circularity: Theorem 2 in every dimension $k\ge2$ is proved by §§3–7 of [A] and §§2–5 above, without §9.

**Theorem 3.** [A] §10, unchanged.

**Corollary 4.** In the proof replace "because $2s-m>2m\ge4>2+2\alpha$" by "*because $2s-m=2\gamma>4>2+2\alpha$*".

**Finite range.** In [A] §10 replace "for every $s>\frac{3m}2$" by "for every $s>\frac m2+2$"; the proof ($q=\chi G_s$, $\hat q(\xi)=(1+|\xi|^2)^{-s/2}+O(|\xi|^{-N})$) is the same. $\blacksquare$

**Order of the constants.** $m,s,A,c_0,C_0$ $\to$ $D$, $m_K$, $c_1$, $r_*$, $\sigma$, $p_0$ $\to$ $C_6,C_9,C_{10}$ $\to$ the constant in (E2) $\to$ $\varepsilon$, $C_{11},c_{11},\theta,C_{12},\eta_0$ $\to$ $M$, $N_0$ $\to$ $C,c$ in Theorem 2. As $\gamma\downarrow2$ the constants $C_9$ and $C_{10}$ tend to infinity; as $\gamma\to m$ nothing happens.
