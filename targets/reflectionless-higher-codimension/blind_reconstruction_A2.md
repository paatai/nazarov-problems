Curated by Paata Ivanisvili

# Blind reconstruction A2 of `targets/reflectionless-higher-codimension`, parts 2 and 3, level 1

Statements files: part 2, `blind_statements_A2.md`, md5 `f0595527cb33a290e104120588591f0f`; part 3, `blind_statements_A3.md`, md5 `7a79605872a9ff5c934f0aca40ded157`. Tuesday 22 December 2026, start 04:21 PT. Files opened in this folder: these two statements files, the statements file `blind_statements_A.md` of part 1 and my own report on part 1, `blind_reconstruction_A.md` (md5 `3b515c8de2fe4e03f2dd819b9acf6901`), quoted below as **[P1]**. I opened no hints file and none of the forbidden files. Programs: `code_blind_A2/`.

*Versions of the statements file.* I read it at 04:21 PT. I was told that it was replaced at 04:29 PT by a version with one more statement, and later that the first version is valid again. When I looked at 04:33 PT the file had again the md5 `f0595527cb33a290e104120588591f0f` and the text that I knew. I have not seen the other version. The proofs of Sections 1–6 were on file at 04:32 PT.

*Part 3.* I opened its statements file at 04:36 PT. All that I knew about it before was half a sentence in a message of 04:33 PT, that $S$ “never splits off a line on which …”; this was after the proofs of part 2 were on file.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 8 (a), content, Hausdorff and Minkowski dimension | **VALID**, complete proof | 2.2, 2.3 |
| Theorem 8 (b) | **VALID**, complete proof | 2.1 |
| Theorem 8 (c), with both special cases | **VALID**, complete proof | 2.4 |
| Theorem 9 | **VALID**, complete proof | Section 3 |
| Theorem 10, all parts | **VALID**, complete proof | Section 4 |
| Theorem 11 | **VALID**, complete proof; boundary regularity and the boundary monotonicity formula are not needed | Section 5 |
| Theorem 12 (a) (part 3) | **VALID**, complete proof | 9.1–9.3 |
| Theorem 12 (b) (part 3) | **VALID**, complete proof | 9.4 |
| Proposition 13 (part 3) | **VALID**, complete proof | Section 10 |

No correction of the statements is necessary. (In the last sentence of Theorem 10, (1.1) is void if all measures are flat, because then no singular points exist.)

**Main ideas.** *Theorem 8(b):* if $S$ had only $K_1\varepsilon^{1-n}$ separated points at the scale $\varepsilon$, one could cut out balls of radius about $\varepsilon$ around them; the rest of $\Sigma$ has a boundary of mass $\le C(1+K_1)$, uniformly in $\varepsilon$. In the limit $\varepsilon\to0$, $\partial[\Sigma]$ has finite mass near a singular point, against Theorem 6(a). *Theorem 8(a):* iterate (b). *Theorem 9:* compactness. *Theorem 10:* at every singular point and at every scale one can descend in $S$ with a slope close to $\lambda_0$. Iteration with small steps gives curves in $S$ along which $u$ decreases with slope $\ge\lambda_0$ with respect to the arc length; at a point where the infimum is attained such a curve is a half-line. *Theorem 11:* let $T$ be a mass-minimizing chain with $\partial T=[A]+Y$. Regularize $u$ by one additional dimension, $u_\varepsilon(x)=\widetilde u(x,\varepsilon)$. The first variation of $T$ gives $\int_T\operatorname{tr}_TD^2u_\varepsilon\le\int_Y|\nabla u|+o(1)$, and slicing by the distance from the tangent plane gives the sharp lower bound $b\,\mu(A)-o(1)$.

---

## 1. Facts from part 1

$\mathcal R=\mathrm{Refl}(d,n,c_0,C_0)$, $\mathrm{Reg}=\Sigma\setminus S$. $C,c>0$ depend only on $d,n,c_0,C_0$. $B_\varrho=B(0,\varrho)$. $\omega_n$ is the volume of the unit ball of $\mathbb R^n$.

**(1.1) Scaling.** For $\mu\in\mathcal R$, $x\in\mathbb R^d$, $r>0$: $\mu_{x,r}\in\mathcal R$, $S(\mu_{x,r})=r^{-1}(S(\mu)-x)$, and $X\mapsto r^{-1}u(x+rX)$ is a potential of $\mu_{x,r}$ ([P1], Lemma 1.1(i)). So $D_{\mu_{x,r}}(X)=D_\mu(x+rX)$.

**(1.2) Compactness.** Let $\mu_j\in\mathcal R$, $0\in\operatorname{supp}\mu_j$. A subsequence converges weakly to some $\mu\in\mathcal R$ with $0\in\operatorname{supp}\mu$, the supports converge, and if $u_j(0)=u(0)=0$, then $u_j\to u$ locally uniformly ([P1], Lemma 1.1(ii)).

**(1.3)** This is fact (i) of Section 3 of the statements (good pairs): if $\mu_j\to\mu$ in $\mathcal R$, then $S(\mu)$ is the set of all limits of sequences $y_j\in S(\mu_j)$ (also along subsequences); if $\mu$ is not flat, $0\in S(\mu_\infty)$ for every blow-down.

**(1.4)** This is fact (ii). For completeness: if it were false for some $M_1$, there would be $\mu_j\in\mathcal R$ with $0\in S(\mu_j)$, $u_j(0)=0$, $|l_j|\le M_1$ and $u_j(y)-l_j\cdot y>-\frac1j|y|$ for $y\in\Sigma_j$, $1\le|y|\le j$. For a limit, $u-l\cdot y\ge0$ on $\Sigma\setminus\bar B_1$, and the minimum of $u-l\cdot y$ over $\Sigma\cap\bar B_1$ is $\le0$. So $u-l\cdot y$ attains its minimum over $\Sigma$, $\mu$ is flat by Theorem 5, but $0\in S(\mu)$. $\square$

**(1.5) Chains.** Let $(n,d)$ be good. If $\mu_j\to\mu$ in $\mathcal R$ and $\mu(\partial B)=0$ for the ball $B$, then $[\Sigma_j\cap B]\to[\Sigma\cap B]$ in the flat norm ([P1], (7.1); it follows from the $C^1$ convergence at regular points and from $H^n(S(\mu))=0$).

**Lemma 1.1 (cutting lemma).** Let $(n,d)$ be good, $\mu_j\to\mu$ in $\mathcal R$, $0\in\operatorname{supp}\mu_j$, $\varepsilon_j\to0$, $K_1<\infty$. Suppose that $S(\mu_j)\cap\bar B_1$ is covered by at most $K_1\varepsilon_j^{1-n}$ balls $B(z,\varepsilon_j)$ with centres $z\in F_j\subset\bar B_1$. Then $S(\mu)\cap B_{1/2}=\emptyset$.

*Proof.* By the coarea inequality for the function $|\cdot-z|$ on $\Sigma_j$ (Federer 2.10.25),
$$\int_{\varepsilon_j}^{2\varepsilon_j}H^{n-1}(\Sigma_j\cap\partial B(z,s))\,ds\le C\,H^n(\Sigma_j\cap B(z,2\varepsilon_j))\le C\varepsilon_j^n .$$
So for every $z\in F_j$ there is $s_z\in(\varepsilon_j,2\varepsilon_j)$ with $H^{n-1}(\Sigma_j\cap\partial B(z,s_z))\le C\varepsilon_j^{n-1}$. Let $W_j=\bigcup_{z\in F_j}B(z,s_z)$. Then
$$H^n(\Sigma_j\cap W_j)\le K_1\varepsilon_j^{1-n}\cdot C\varepsilon_j^n\to0 .$$
In the same way, by Fatou's lemma, $\int_{1/2}^1\liminf_jH^{n-1}(\Sigma_j\cap\partial B_\varrho)\,d\varrho\le C$. So there is $\varrho\in(\frac12,1)$ with $\mu(\partial B_\varrho)=0$ and $H^{n-1}(\Sigma_j\cap\partial B_\varrho)\le C$ for infinitely many $j$; we keep only these $j$. Let $G_j=\Sigma_j\cap B_\varrho\setminus W_j$. The closure of $G_j$ is contained in $\Sigma_j\cap\bar B_\varrho\setminus W_j$, because $W_j$ is open, and this set consists of regular points of $\mu_j$. So $\overline{G_j}$ is a compact subset of the $C^1$ manifold $\mathrm{Reg}(\mu_j)$, and the boundary of $G_j$ relative to this manifold is contained in $(\Sigma_j\cap\partial B_\varrho)\cup\bigcup_{z}(\Sigma_j\cap\partial B(z,s_z))$. The $H^{n-1}$ measure of this set is at most $C+K_1\varepsilon_j^{1-n}\cdot C\varepsilon_j^{n-1}$. A subset of an $n$-dimensional $C^1$ manifold whose topological boundary has finite $H^{n-1}$ measure has finite perimeter, not larger than this measure (Federer 4.5.6, 4.5.11). So $M(\partial[G_j])\le C(1+K_1)$. By (1.5) and $H^n(\Sigma_j\cap W_j)\to0$, $[G_j]\to[\Sigma\cap B_\varrho]$ in the flat norm. By lower semicontinuity of the mass, $M(\partial[\Sigma\cap B_\varrho])\le C(1+K_1)$. So $\partial[\Sigma]$ has finite mass in $B_{1/2}$. By Theorem 6(a) a ball $B(x,r)\subset B_{1/2}$ with $x\in S(\mu)$ cannot exist. $\square$

---

## 2. Theorem 8
In this section $(n,d)$ is good.

### 2.1 Part (b)
Suppose that (b) is false for some $K_1$. Then for every $j$ there are $\varepsilon_j\in(0,\frac1j]$, $\mu_j\in\mathcal R$, and $x_j,r_j$, which we may take to be $0$ and $1$ by (1.1), such that $0\in S(\mu_j)$ and every $\varepsilon_j$-separated subset of $S(\mu_j)\cap\bar B_1$ has fewer than $K_1\varepsilon_j^{1-n}$ points. Let $F_j$ be a maximal one. By maximality the balls $B(z,\varepsilon_j)$, $z\in F_j$, cover $S(\mu_j)\cap\bar B_1$. Pass to a subsequence with $\mu_j\to\mu$. By (1.3) $0\in S(\mu)$. This contradicts Lemma 1.1. $\square$

### 2.2 Part (a), lower bounds
Let $K_1=2\cdot8^{n-1}$, $\varepsilon=\min\{\varepsilon_1(K_1),\frac12\}$, $\delta=\varepsilon/8$, $N=\lceil2\delta^{1-n}\rceil$, and define $\alpha$ by $N=\delta^{-(n-1+\alpha)}$. As $N\ge2\delta^{1-n}$, $\alpha\ge\frac{\log2}{\log(1/\delta)}>0$. These numbers depend only on $d,n,c_0,C_0$.

*Claim.* For $\mu\in\mathcal R$, $x\in S$, $r>0$ there are $x_1,\dots,x_N\in S\cap\bar B(x,\frac r2)$ with $|x_i-x_k|\ge4\delta r$ for $i\ne k$. Indeed, (b) for $\bar B(x,\frac r2)$ gives an $\frac{\varepsilon r}2$-separated set with at least $K_1\varepsilon^{1-n}=2\cdot8^{n-1}(8\delta)^{1-n}=2\delta^{1-n}$ points, and $\frac{\varepsilon r}2=4\delta r$.

The balls $\bar B(x_i,\delta r)$ are contained in $\bar B(x,r)$, and the distance of two of them is at least $2\delta r$. Iterate: $\mathcal B_0=\{\bar B(x,r)\}$, and $\mathcal B_{k+1}$ consists of the $N$ balls $\bar B(y_i,\delta^{k+1}r)$ that belong in this way to each ball $\bar B(y,\delta^kr)\in\mathcal B_k$. So $\#\mathcal B_k=N^k$, the centres are in $S$, and two different balls in $\mathcal B_k$ have distance at least $2\delta^kr$ (for the same parent this was just said; otherwise use induction). The set $\mathcal C=\bigcap_k\bigcup\mathcal B_k$ is compact, and its points are limits of centres. As $S$ is closed, $\mathcal C\subset S\cap\bar B(x,r)$. Let $\nu$ be the probability measure on $\mathcal C$ with $\nu(B)=N^{-k}$ for $B\in\mathcal B_k$. Let $U$ be a set of diameter $t>0$. If $2\delta^{k+1}r\le t<2\delta^kr$, $k\ge0$, then $U$ meets at most one ball of $\mathcal B_k$, so
$$\nu(U)\le N^{-k}=\delta^{k(n-1+\alpha)}\le\Big(\frac t{2\delta r}\Big)^{n-1+\alpha}.$$
For $t\ge2r$ this is clear, since $\nu(U)\le1$. A point has $\nu$-measure $0$. So for every countable cover $(U_i)$ of $S\cap\bar B(x,r)$ we have $1\le\sum\nu(U_i)\le(2\delta r)^{-(n-1+\alpha)}\sum(\operatorname{diam}U_i)^{n-1+\alpha}$, that is,
$$H^{n-1+\alpha}_\infty(S\cap\bar B(x,r))\ge c\,r^{n-1+\alpha}.$$
As $\bar B(x,\frac r2)\subset B(x,r)$, $\dim_H(S\cap B(x,r))\ge n-1+\alpha$. $\square$

### 2.3 Part (a), upper bound for the Minkowski dimension
We use only that $S$ is porous in $\Sigma$ (Theorem 6). Let $\lambda\le\frac12$ be the constant of porosity, $q=\frac\lambda4$, and $S_\varrho=\{y\in\Sigma:\operatorname{dist}(y,S)<\varrho\}$. Let $x\in\Sigma$, $R,\varrho>0$. Let $\{x_i\}$ be a maximal $2\varrho$-separated subset of $S_\varrho\cap B(x,R)$. The balls $B(x_i,\varrho)$ are disjoint, and the balls $B(x_i,2\varrho)$ cover $S_\varrho\cap B(x,R)$. By porosity there is $z_i\in\Sigma\cap B(x_i,\frac\varrho2)$ with $S\cap B(z_i,\frac{\lambda\varrho}2)=\emptyset$. Every $y\in B(z_i,q\varrho)$ has distance at least $\frac{\lambda\varrho}2-q\varrho=q\varrho$ from $S$. So the sets $\Sigma\cap B(z_i,q\varrho)$ do not meet $S_{q\varrho}$; they are contained in $B(x_i,\varrho)$, hence disjoint, and contained in $S_{2\varrho}\cap B(x,R+\varrho)$. Therefore
$$\mu(S_{2\varrho}\cap B(x,R+\varrho))\ge\mu(S_{q\varrho}\cap B(x,R))+\sum_ic_0(q\varrho)^n\ge\mu(S_{q\varrho}\cap B(x,R))+\tau\,\mu(S_\varrho\cap B(x,R)),\qquad\tau=\frac{c_0q^n}{2^nC_0}.$$
As $S_{q\varrho}\subset S_\varrho$, the right-hand side is at least $(1+\tau)\mu(S_{q\varrho}\cap B(x,R))$. With $\theta=\frac q2$ and $2\varrho=\theta^{k-1}R$ we iterate this $k$ times and get
$$\mu(S_{\theta^kR}\cap B(x,R))\le(1+\tau)^{-k}\mu\Big(B\big(x,R+\tfrac R2\sum_{i\ge0}\theta^i\big)\Big)\le C(1+\tau)^{-k}R^n .$$
So $\mu(S_\varrho\cap B(x,R))\le C(\varrho/R)^{\alpha'}R^n$ for $0<\varrho\le R$, with $\alpha'=\frac{\log(1+\tau)}{\log(1/\theta)}>0$. If $F\subset S\cap B(x,R)$ is $\varrho$-separated, the balls $B(z,\frac\varrho2)$, $z\in F$, are disjoint, and $\Sigma\cap B(z,\frac\varrho2)\subset S_\varrho\cap B(x,2R)$. So $\#F\cdot c_0(\frac\varrho2)^n\le C(\varrho/R)^{\alpha'}R^n$, and $\#F\le C(R/\varrho)^{n-\alpha'}$. $\square$

### 2.4 Part (c)
Let $\varepsilon_2=\frac12\varepsilon_1(2^{n-1}K_1)$, with $\varepsilon_1(\cdot)$ from (b). Suppose that $\mu,x_0,\varepsilon,R_j$ are as in (c) and that $\mu$ is not flat. For a subsequence $\mu_{x_0,R_j}\to\mu_\infty$, and $0\in S(\mu_\infty)$ by (1.3). By (b) with $r=1$ and $2\varepsilon\le\varepsilon_1(2^{n-1}K_1)$ the set $S(\mu_\infty)\cap\bar B_1$ contains a $2\varepsilon$-separated set with at least $2^{n-1}K_1(2\varepsilon)^{1-n}=K_1\varepsilon^{1-n}$ points; we take a finite set of this kind. By (1.3) its points are limits of points of $S(\mu_{x_0,R_j})$. For large $j$ these are $\varepsilon$-separated and in $\bar B_2$. By (1.1) $S\cap\bar B(x_0,2R_j)$ contains an $\varepsilon R_j$-separated set with at least $K_1\varepsilon^{1-n}$ points, a contradiction.

*$S$ bounded.* Take $K_1=1$ and $\varepsilon\le\varepsilon_2(1)$, $\varepsilon<1$, $R_j\to\infty$ with $\varepsilon R_j>\operatorname{diam}S$. An $\varepsilon R_j$-separated subset of $S$ has at most one point, and $1<\varepsilon^{1-n}$.

*$S$ close to an $(n-1)$-plane.* Let $\varepsilon\in(0,1)$, $R'_j=\frac13R_j$, and $j$ so large that $|x_0|<R'_j$ and $\operatorname{dist}(y,V)\le\frac{\varepsilon R'_j}4$ for $y\in S\cap B(0,R_j)\supset S\cap\bar B(x_0,2R'_j)$. If $y,y'$ in the last set satisfy $|y-y'|\ge\varepsilon R'_j$, their projections to $V$ have distance at least $\frac12\varepsilon R'_j$, and they lie in a ball of radius $2R'_j$ of $V$. So an $\varepsilon R'_j$-separated subset has at most $(12/\varepsilon)^{n-1}$ points. Take $K_1=12^{n-1}+1$, $\varepsilon\leq\varepsilon_2(K_1)$, and the radii $R'_j$. $\square$

---

## 3. Theorem 9
Let $(n,d)$ be good. If the claim is false for some $\eta>0$, there are $\mu_j\in\mathcal R$, $x_j\in\operatorname{Reg}(\mu_j)$ and $0<r_j\le\frac1j\operatorname{dist}(x_j,S(\mu_j))$ with $E_{\mu_j}(x_j,r_j)>\eta$. Let $\nu_j=(\mu_j)_{x_j,r_j}$. Then $E_{\nu_j}(0,1)>\eta$, and $S(\nu_j)\cap B_j=\emptyset$. For a subsequence $\nu_j\to\nu\in\mathcal R$. By (1.3) $S(\nu)=\emptyset$. By Theorem 6(b) $\nu$ is flat, $\nu=\kappa H^n|_P$. Let $\phi\in C_c(\mathbb R^d)$, $1_{B_1}\le\phi\le1$. Then
$$E_{\nu_j}(0,1)^2\le\int\phi(y)\operatorname{dist}(y,P)^2\,d\nu_j(y)\longrightarrow\int\phi(y)\operatorname{dist}(y,P)^2\,d\nu(y)=0,$$
a contradiction. If $S=\emptyset$, $\mu$ is flat, and $E\equiv0$. $\square$

---

## 4. Theorem 10
Let $(n,d)$ be good, and let $\mathcal R$ contain a measure that is not flat. By Theorem 6 a measure in $\mathcal R$ is flat if and only if $S(\mu)=\emptyset$. So $\lambda_0$ is the infimum of a non-empty set. $D_\mu(x)\le L$, because $u$ is Lipschitz with the constant $L$. By Theorem 7(b) for every $x\in S(\mu)$ there is $y\in S(\mu)\setminus\{x\}$ with $u(y)\le u(x)-c|y-x|$; so $D_\mu(x)\ge c$. Hence $0<c\le\lambda_0\le L$.

### 4.1 Almost optimal descent at all scales
**Lemma 4.1.** For $0\le\lambda<\lambda_0$ there is $K_\lambda<\infty$, depending only on $\lambda,d,n,c_0,C_0$, such that for $\mu\in\mathcal R$, $x\in S(\mu)$, $r>0$ there is $y\in S(\mu)$ with
$$r\le|y-x|\le K_\lambda r,\qquad u(y)\le u(x)-\lambda|y-x|.$$
*Proof.* Otherwise, by (1.1), there are $\mu_j\in\mathcal R$ with $0\in S(\mu_j)$, $u_j(0)=0$ and $u_j(y)>-\lambda|y|$ for all $y\in S(\mu_j)$ with $1\le|y|\le j$. Let $\mu_j\to\mu$, $u_j\to u$ (subsequence). By (1.3) $0\in S(\mu)$, and every $y\in S(\mu)$ with $|y|>1$ is a limit of points of $S(\mu_j)$, so $u(y)\ge-\lambda|y|$. The function $w(y)=u(y)+\lambda|y|$ attains its minimum over the compact set $S(\mu)\cap\bar B_1$ at a point $y_*$, and $w(y_*)\le w(0)=0$. As $w\ge0$ on $S(\mu)\setminus\bar B_1$, $w\ge w(y_*)$ on $S(\mu)$. So for all $y\in S(\mu)$
$$u(y)\ge u(y_*)+\lambda(|y_*|-|y|)\ge u(y_*)-\lambda|y-y_*|,$$
that is, $D_\mu(y_*)\le\lambda<\lambda_0$, a contradiction. $\square$

### 4.2 Descending curves in the singular set
**Proposition 4.2.** Let $\mu\in\mathcal R$ and $x\in S(\mu)$. There is a map $\gamma:[0,\infty)\to S(\mu)$ with $\gamma(0)=x$, $|\gamma(t)-\gamma(s)|\le|t-s|$ and $u(\gamma(t))\le u(x)-\lambda_0t$ for all $s,t\ge0$. If $D_\mu(x)=\lambda_0$, then $\gamma(t)=x+te$ with a unit vector $e$, and $u(x+te)=u(x)-\lambda_0t$.

*Proof.* Let $0<\epsilon<\lambda_0$, $\lambda=\lambda_0-\epsilon$ and $r=\epsilon/K_\lambda$. By Lemma 4.1 there are $x_0=x,x_1,x_2,\dots$ in $S(\mu)$ with $r\le|x_{k+1}-x_k|\le\epsilon$ and $u(x_{k+1})\le u(x_k)-(\lambda_0-\epsilon)|x_{k+1}-x_k|$. Let $\ell_k=\sum_{i<k}|x_{i+1}-x_i|\ge kr\to\infty$. Then $u(x_k)\le u(x)-(\lambda_0-\epsilon)\ell_k$. Let $\gamma_\epsilon:[0,\infty)\to\mathbb R^d$ be the polygon with $\gamma_\epsilon(\ell_k)=x_k$, parametrized by arc length. It is Lipschitz with the constant $1$. By the theorem of Arzelà and Ascoli $\gamma_\epsilon\to\gamma$ locally uniformly for a sequence $\epsilon\to0$. For every $t$ there is $k$ with $|\ell_k-t|\le\epsilon$. So $\gamma(t)$ is a limit of points $x_k\in S(\mu)$, and as $S(\mu)$ is closed and $u$ is continuous, $\gamma(t)\in S(\mu)$ and $u(\gamma(t))\le u(x)-\lambda_0t$.

If $D_\mu(x)=\lambda_0$, then $u(\gamma(t))\ge u(x)-\lambda_0|\gamma(t)-x|$. So $|\gamma(t)-x|\ge t$, hence $|\gamma(t)-x|=t$. For $0<s<t$ we have $t=|\gamma(t)-x|\le|\gamma(t)-\gamma(s)|+|\gamma(s)-x|\le(t-s)+s$. So equality holds in the triangle inequality, and $\gamma(s)-x=\frac st(\gamma(t)-x)$. Hence $\gamma(t)=x+te$. $\square$

### 4.3 The extremal measure
*The infimum is attained.* Let $D_{\mu_j}(x_j)\to\lambda_0$, $x_j\in S(\mu_j)$; by (1.1) let $x_j=0$, $u_j(0)=0$. Then $u_j(y)\ge-D_{\mu_j}(0)|y|$ on $S(\mu_j)$. For a limit $\mu_j\to\mu$ we get $0\in S(\mu)$ and $u(y)\ge-\lambda_0|y|$ on $S(\mu)$ by (1.2), (1.3). So $D_\mu(0)\le\lambda_0$, hence $D_\mu(0)=\lambda_0$.

*From the half-line to the line.* By Proposition 4.2 there is a unit vector $e$ with $te\in S(\mu)$ and $u(te)=-\lambda_0t$ for $t\ge0$. For $T>0$ let $\mu^T=\mu_{Te,1}$, the translate of $\mu$ by $-Te$, with the potential $u^T(Y)=u(Te+Y)+\lambda_0T$, $u^T(0)=0$. Then $te\in S(\mu^T)$ and $u^T(te)=-\lambda_0t$ for $t\ge-T$. For $Y\in S(\mu^T)$, since $|Te+Y|\le T+Y\cdot e+\frac{|Y|^2}{2T}$,
$$u^T(Y)\ge-\lambda_0|Te+Y|+\lambda_0T\ge-\lambda_0\Big(Y\cdot e+\frac{|Y|^2}{2T}\Big).$$
Let $\mu^{T_j}\to\mu^\infty$ for a sequence $T_j\to\infty$. By (1.2) and (1.3) $\mathbb Re\subset S(\mu^\infty)$, $u^\infty(te)=-\lambda_0t$ for $t\in\mathbb R$, and $u^\infty(Y)\ge-\lambda_0Y\cdot e$ for all $Y\in S(\mu^\infty)$. This is (1.1) of the statements. $\square$

### 4.4 The remaining statements
Let $\mu$ satisfy (1.1). Let $K,c$ be the constants of (1.4) for $M_1=L$. For $t\in\mathbb R$, $r>0$ we apply (1.4) with $x=te\in S$ and $l=-\lambda_0e$, $|l|=\lambda_0\le L$. There is $y\in\Sigma$ with $r\le|y-te|\le Kr$ and
$$u(y)\le u(te)-\lambda_0e\cdot(y-te)-c|y-te|=-\lambda_0y\cdot e-c|y-te|\le-\lambda_0y\cdot e-cr .$$
As $u\ge-\lambda_0y\cdot e$ on $S$, $y\notin S$. The function $u$ is constant on the component $P$ of $\Sigma\setminus S$ (Proposition 0(c)). If $z\in S\cap\overline P$, then $u(z)=u_P$ by continuity, and $u_P=u(z)\ge-\lambda_0z\cdot e$. So $z\cdot e\ge-u_P/\lambda_0$.

*The equivalence.* If all measures in $\mathcal R$ are flat, there are no singular points, so (1.1) never holds, and the implication is void. If there is a measure in $\mathcal R$ that is not flat, then by 4.3 there is $\mu$ with (1.1), and we have just found $y\in\Sigma$ with $u(y)<-\lambda_0y\cdot e$. So the implication is false. $\square$

---

## 5. Theorem 11
Here $2\le n\le d-1$ is arbitrary. Let $\mu,A,Y$ be as in the theorem.

### 5.1 Regularization by one more dimension
We identify $\mathbb R^d$ with $\mathbb R^d\times\{0\}\subset\mathbb R^{d+1}$, and $\mu$ with a measure $\widetilde\mu$ on $\mathbb R^{d+1}$. It is n-AD-regular with the constants $c_0,C_0$. For $x,y\in\mathbb R^d$ the last components of $K(x-y)$ and $c(y)$ are $0$. So Proposition 0(a) holds for $\widetilde\mu$ with the vector $(A_\mu,0)$, where $A_\mu$ is the vector of $\mu$, and $\widetilde\mu\in\mathrm{Refl}(d+1,n,c_0,C_0)$. Its potential $\widetilde u$ satisfies $\widetilde u(x,0)=u(x)$. For $\varepsilon>0$ let
$$u_\varepsilon(x)=\widetilde u(x,\varepsilon),\qquad x\in\mathbb R^d .$$
(In other words, $\Phi(z)$ is replaced by $\Phi((|z|^2+\varepsilon^2)^{1/2})$.) By Proposition 0(b) and Theorem 1 in $\mathbb R^{d+1}$:

**(5.1)** $u_\varepsilon\in C^\infty(\mathbb R^d)$, $|\nabla u_\varepsilon|\le\widetilde L$ with $\widetilde L$ depending only on $d,n,c_0,C_0$, and $\operatorname{tr}_ED^2u_\varepsilon\ge0$ on $\mathbb R^d$ for every $(n+1)$-dimensional subspace $E\subset\mathbb R^d$. For $x\notin\Sigma$, $\nabla u_\varepsilon(x)\to\nabla u(x)$ as $\varepsilon\to0$, because $\widetilde u$ is smooth near $(x,0)$.

*At regular points.* $\mathrm{Reg}$ is an $n$-dimensional $C^1$ submanifold, relatively open in $\Sigma$, and $cH^n\le\mu\le CH^n$ on it. So $\mu|_{\mathrm{Reg}}=\kappa H^n|_{\mathrm{Reg}}$, and by the differentiation theorem
$$\kappa(x)=\lim_{r\to0}\frac{\mu(B(x,r))}{\omega_nr^n}\qquad\text{for }H^n\text{-almost every }x\in\mathrm{Reg}.\tag{5.2}$$
Let $x\in\mathrm{Reg}$ and let $P$ be the tangent space (a linear $n$-plane), $X^\perp$ the component of $X$ orthogonal to $P$. Every blow-up of $\mu$ at $x$ is $\kappa'H^n|_P$ with some $\kappa'\in[c,C]$ (it is supported in $P$; (BB2)), and $\kappa'=\kappa(x)$ if (5.2) holds at $x$. By (1.1), (1.2) and Proposition 0(b) in $\mathbb R^{d+1}$, for a sequence $\varepsilon\to0$ along which $\mu_{x,\varepsilon}\to\kappa'H^n|_P$,
$$\frac{\widetilde u(x+\varepsilon X,\varepsilon t)-u(x)}\varepsilon\longrightarrow b\kappa'\big(|X^\perp|^2+t^2\big)^{1/2}\quad\text{locally uniformly in }(X,t)\in\mathbb R^{d+1}.$$
For $t\ge\frac12$ the points $(X,t)$ have distance $\ge\frac12$ from the supports, so all derivatives of order $\ge2$ of the left-hand side are bounded uniformly in $\varepsilon$. So for $t=1$ the convergence holds in $C^2$ on compact sets:
$$\varepsilon^{-1}\big(u_\varepsilon(x+\varepsilon X)-u(x)\big)\longrightarrow w(X)=b\kappa'(1+|X^\perp|^2)^{1/2}\qquad\text{in }C^2_{loc}(\mathbb R^d).\tag{5.3}$$
As $\nabla w(0)=0$ for every possible $\kappa'$, **$\nabla u_\varepsilon(x)\to0$ for every $x\in\mathrm{Reg}$.** On $P^\perp$ the matrix $D^2(1+|\xi|^2)^{1/2}=(1+|\xi|^2)^{-1/2}\big(I-\frac{\xi\otimes\xi}{1+|\xi|^2}\big)$ has the eigenvalues $(1+|\xi|^2)^{-3/2}$ (direction $\xi$) and $(1+|\xi|^2)^{-1/2}$. So $D^2w(X)\ge b\kappa'(1+|X^\perp|^2)^{-3/2}\,\pi_{P^\perp}$ as quadratic forms. For $\dim E=n+1$ we have $\operatorname{tr}_E\pi_{P^\perp}=n+1-\operatorname{tr}(\pi_E\pi_P)\ge1$. Hence
$$\operatorname{tr}_ED^2w(X)\ge b\kappa'(1+|X^\perp|^2)^{-3/2}.\tag{5.4}$$

### 5.2 First variation
$Z=[A]+Y$ is a rectifiable cycle with compact support, carried by $A\triangle Y$. Let $T$ be a mass-minimizing rectifiable $(n+1)$-chain modulo 2 with $\partial T=Z$ (BB4). For every $C^1$ vector field $X$
$$\int_T\operatorname{div}_TX\,dH^{n+1}\le\int_{A\triangle Y}|X|\,dH^n .$$
([P1], 3.2: compare $T$ with $\psi_{s\#}T+\psi_\#([0,s]\times Z)$, where $\psi_s$ is the flow of $-X$. This chain has the boundary $Z$ as $\partial Z=0$, and its mass is at most $M(T)-s\int_T\operatorname{div}_TX+s\int_{A\triangle Y}|X|dH^n+O(s^2)$.) With $X=\nabla u_\varepsilon$ and (5.1)
$$0\le\int_T\operatorname{tr}_TD^2u_\varepsilon\,dH^{n+1}\le\int_A|\nabla u_\varepsilon|\,dH^n+\int_{Y\setminus A}|\nabla u_\varepsilon|\,dH^n .$$
By 5.1 the first integral on the right tends to $0$ (dominated convergence). As $H^n(Y\cap\Sigma)\le H^n(\operatorname{spt}Y\cap\Sigma)=0$, the second one tends to $\int_Y|\nabla u|\,dH^n$. So
$$\limsup_{\varepsilon\to0}\int_T\operatorname{tr}_TD^2u_\varepsilon\,dH^{n+1}\le\int_Y|\nabla u|\,dH^n .\tag{5.5}$$

### 5.3 The lower bound near one point of $A$
Let $R\ge2$ and
$$F_\varepsilon(x)=\varepsilon^{-n}\int_{T\cap B(x,R\varepsilon)}\operatorname{tr}_TD^2u_\varepsilon\,dH^{n+1}.$$
**Lemma 5.1.** For $H^n$-almost every $x\in A$: $\ \liminf_{\varepsilon\to0}F_\varepsilon(x)\ge b\,\kappa(x)\,\omega_nR^n(1-\theta_R)$ with $1-\theta_R=\big(1-\frac1R\big)^{n/2}\big(\frac R{1+R}\big)^{1/2}$.

*Proof.* Let $x\in A$ be such that (5.2) holds and
$$H^n(B(x,r)\cap Y)+H^n(B(x,r)\cap\Sigma\setminus A)=o(r^n)\qquad(r\to0).\tag{5.6}$$
By the density theorems (Federer 2.10.19) this is true for $H^n$-almost every $x\in A$, because $H^n(A\cap Y)=0$. Let $P$ be the tangent space at $x$, $\pi$ the orthogonal projection to $P$, $\delta(X)=|X^\perp|$. Fix a sequence $\varepsilon\to0$. Let $T_\varepsilon=\varepsilon^{-1}(T-x)$, and define $A_\varepsilon,Y_\varepsilon,\Sigma_\varepsilon$ in the same way. Then
$$F_\varepsilon(x)=\int_{T_\varepsilon\cap B_R}\varepsilon\operatorname{tr}_{T_\varepsilon}D^2u_\varepsilon(x+\varepsilon X)\,dH^{n+1}(X).$$
Let $\eta\in(0,1)$. By (5.3) and (5.4) we have for small $\varepsilon$, for all $|X|\le R$ and all $E$: $\varepsilon\operatorname{tr}_ED^2u_\varepsilon(x+\varepsilon X)\ge(1-\eta)b\kappa(x)(1+\delta(X)^2)^{-3/2}$, because the right-hand side of (5.4) is bounded below on $B_R$. The function $\delta$ is Lipschitz with the constant $1$. By the coarea formula
$$F_\varepsilon(x)\ge(1-\eta)b\kappa(x)\int_{T_\varepsilon\cap B_R}\frac{|\nabla^{T_\varepsilon}\delta|}{(1+\delta^2)^{3/2}}dH^{n+1}=(1-\eta)b\kappa(x)\int_0^R\frac{H^n(T_\varepsilon\cap B_R\cap\{\delta=s\})}{(1+s^2)^{3/2}}ds .\tag{5.7}$$
*The slices.* Let $0<s_0<1$ and $R_1<(R^2-R)^{1/2}$. For $s_0\le s\le\sqrt R$ the set $G_s=\{|\pi X|<R_1,\ \delta(X)<s\}$ satisfies $\overline{G_s}\subset B_R$. We claim that
$$H^n(T_\varepsilon\cap B_R\cap\{\delta=s\})\ge\omega_nR_1^n-o(1)\qquad(\varepsilon\to0)\tag{5.8}$$
for almost every $s\in[s_0,\sqrt R]$, where $o(1)$ does not depend on $s$. We choose $R_1$ outside a null set, such that $T^1_\varepsilon=T_\varepsilon\llcorner\{|\pi X|<R_1\}$ has the boundary $(\partial T_\varepsilon)\llcorner\{|\pi X|<R_1\}+\sigma_\varepsilon$ for all $\varepsilon$ in our sequence, where $\sigma_\varepsilon$ is an $n$-chain of finite mass carried by $\{|\pi X|=R_1\}$. For almost every $s$ the slice $\langle T^1_\varepsilon,\delta,s\rangle$ is a rectifiable $n$-chain carried by $T_\varepsilon\cap\{|\pi X|<R_1,\delta=s\}\subset B_R$ up to a null set, and
$$\partial(T^1_\varepsilon\llcorner\{\delta<s\})=(\partial T_\varepsilon)\llcorner G_s+\sigma_\varepsilon\llcorner\{\delta<s\}+\langle T^1_\varepsilon,\delta,s\rangle .$$
Apply $\pi_\#$. The left-hand side becomes $\partial\pi_\#(\dots)=0$, since $\pi_\#(\dots)$ is an $(n+1)$-chain in an $n$-plane. The image of $\sigma_\varepsilon$ is an $n$-chain carried by an $(n-1)$-dimensional sphere, so it is $0$. Therefore
$$\pi_\#\langle T^1_\varepsilon,\delta,s\rangle=\pi_\#([A_\varepsilon]\llcorner G_s)+\pi_\#(Y_\varepsilon\llcorner G_s).$$
By (5.6) $M(\pi_\#(Y_\varepsilon\llcorner G_s))\le H^n(Y_\varepsilon\cap B_R)=o(1)$. Near $x$, $\Sigma$ is the graph of a $C^1$ function $g$ over $x+P$ with $g(0)=0$, $Dg(0)=0$. So for small $\varepsilon$ the set $\Sigma_\varepsilon\cap B_R$ is contained in the graph of $g_\varepsilon(p)=\varepsilon^{-1}g(\varepsilon p)$, and $|g_\varepsilon|<s_0$ for $|p|\le R$. So $\pi$ maps $\Sigma_\varepsilon\cap G_s$ injectively onto the disc $\{p\in P:|p|<R_1\}$, and by (5.6) it maps $A_\varepsilon\cap G_s$ onto this disc up to a set of measure $o(1)$. As $\pi_\#$ does not increase the mass, (5.8) follows.

*End of the proof.* From (5.7) and (5.8), $\liminf F_\varepsilon(x)\ge(1-\eta)b\kappa(x)\,\omega_nR_1^n\int_{s_0}^{\sqrt R}(1+s^2)^{-3/2}ds$. Let $\eta\to0$, $s_0\to0$, $R_1\to(R^2-R)^{1/2}$ and use $\int_0^a(1+s^2)^{-3/2}ds=a(1+a^2)^{-1/2}$. $\square$

### 5.4 Conclusion
Let $A'\subset A$ be compact and $\eta>0$. *There is $s_1>0$ with $H^n(A'\cap B(y,s))\le(1+\eta)\omega_ns^n$ for all $y\in\mathbb R^d$ and $0<s\le s_1$.* Indeed, as $A'$ is a compact subset of the $C^1$ manifold $\mathrm{Reg}$, there is $s_1>0$ such that for every $x\in A'$ the set $\Sigma\cap B(x,2s_1)$ is contained in the graph of a function over an $n$-plane $P'$ with a Lipschitz constant $\eta'$, $(1+\eta'^2)^{n/2}\le1+\eta$. If $x\in A'\cap B(y,s)$, then $A'\cap B(y,s)\subset\Sigma\cap B(x,2s)$, and the projection of $B(y,s)$ to $P'$ is a disc of radius $s$.

By Fubini's theorem and $\operatorname{tr}_TD^2u_\varepsilon\ge0$, for $R\varepsilon\le s_1$,
$$\int_{A'}F_\varepsilon\,dH^n=\int_T\operatorname{tr}_TD^2u_\varepsilon(y)\,\frac{H^n(A'\cap B(y,R\varepsilon))}{\varepsilon^n}\,dH^{n+1}(y)\le(1+\eta)\omega_nR^n\int_T\operatorname{tr}_TD^2u_\varepsilon\,dH^{n+1}.$$
By Fatou's lemma, Lemma 5.1 and (5.5)
$$b(1-\theta_R)\,\omega_nR^n\int_{A'}\kappa\,dH^n\le(1+\eta)\,\omega_nR^n\int_Y|\nabla u|\,dH^n .$$
Divide by $\omega_nR^n$ and let $\eta\to0$, $R\to\infty$ ($\theta_R\to0$), and $A'\uparrow A$. As $\int_A\kappa\,dH^n=\mu(A)$, we get $b\,\mu(A)\le\int_Y|\nabla u|\,dH^n$. $\square$

---

## 6. Remarks (not part of the claims)
**6.1. Curves in $S$.** Proposition 4.2 is stronger than what Theorem 10 needs. *For good pairs, from every singular point of every $\mu\in\mathcal R$ starts a curve in $S$ along which $u$ tends to $-\infty$ at least linearly, with slope $\ge\lambda_0$ with respect to arc length; it satisfies $|\gamma(t)-x|\ge\lambda_0t/L$.* So every path component of $S$ is unbounded, and $u$ is unbounded from below on it. This contains the statement on the components of $S$ in Theorem 7(b).

**6.2. The contact set.** Let $\mu$ satisfy (1.1) and $Z_0=\{y\in S:u(y)=-\lambda_0y\cdot e\}$. *Then $Z_0+te\subset Z_0$ for all $t\ge0$.* Proof: for $y\in Z_0$ and $z\in S$, $u(z)\ge-\lambda_0z\cdot e=u(y)-\lambda_0(z-y)\cdot e\ge u(y)-\lambda_0|z-y|$. So $D_\mu(y)=\lambda_0$, and Proposition 4.2 gives a unit vector $e'$ with $y+te'\in S$ and $u(y+te')=u(y)-\lambda_0t$ for $t\ge0$. By (1.1) $u(y+te')\ge u(y)-\lambda_0te'\cdot e$. So $e'=e$. $\square$

**6.3. Theorem 11 without the condition on $\operatorname{spt}Y\cap\Sigma$.** Suppose only that $H^n(S)=0$ (true for good pairs by Theorem 6, and for all pairs by [P1], 7.4). The same proof gives, for all bounded Borel sets $A\subset\mathrm{Reg}$ and all rectifiable $Y$ with compact support and $\partial Y=\partial[A]$,
$$b\,\mu(A\setminus Y)\le\int_{Y\setminus\Sigma}|\nabla u|\,dH^n .$$
(On $Y\cap\mathrm{Reg}$ we have $\nabla u_\varepsilon\to0$, and Lemma 5.1 holds for almost every $x\in A\setminus Y$.)

**6.4.** The upper bound for the Minkowski dimension in Theorem 8(a) uses only the porosity of $S$. By [P1], 7.4, it holds for all pairs $2\le n\le d-1$.

---

## 7. Checks
`code_blind_A2/check_thm11.py`, output `code_blind_A2/output_check_thm11.txt` (evidence only).

1. Inequality (5.4): for $n=2,3,4$, $d-n=1,\dots,4$ and 36000 random subspaces $E$ the minimum of $\operatorname{tr}_ED^2w\cdot(1+|X^\perp|^2)^{3/2}/(b\kappa')$ is $1.0000$; equality for $E=P\oplus\mathbb RX^\perp$.
2. $b=\frac12|S^n|$ for $n=2,\dots,5$.
3. *The constant $b$ and the sign.* If $\mu=H^n|_\Sigma$ with a smooth closed $\Sigma$ (not reflectionless), then $\nabla u_\varepsilon$ tends on $\Sigma$ to the principal value $R\mu$ (up to the constant vector), and the proof of Section 5 with $Y=0$ gives $b\,\mu(\Sigma)\le\int_\Sigma|R\mu|\,dH^n$. For the sphere $S^n\subset\mathbb R^{n+1}$ this is an equality: $R\mu(x)=\frac12|S^n|x=bx$. For the tori $S^1_1\times S^1_r\subset\mathbb R^4$ ($n=2$, codimension $2$) $|R\mu|$ is constant, and the quotient $|R\mu|/b$ is $1.428,\ 1.342,\ 1.147,\ 1.061,\ 1.010,\ 1.002$ for $r=1,\ 0.5,\ 0.2,\ 0.1,\ 0.03,\ 0.01$. So the inequality holds, and it is sharp in the limit $r\to0$.

---

## 8. Literature on part 2
Search from 04:33 to 04:35 PT, after Sections 1–6 were on file and before I opened the statements file of part 3. No result came from an older copy of this repository.

* **Correction of the literature verdict of [P1], Section 11.** There I wrote that I found no source for Theorem 1. The first statement of Theorem 1 is known. In the terminology of F. R. Harvey and H. B. Lawson a function with $\operatorname{tr}_ED^2u\ge0$ for all $p$-dimensional $E$ is *$p$-plurisubharmonic*. *Removable singularities for nonlinear subequations* (arXiv:1303.0437), Propositions 10.2 and 10.3: the Riesz kernel $-|x|^{2-p}$, $p>2$, is $p$-plurisubharmonic on $\mathbb R^d$, with the formula for its Hessian, and so are the Riesz potentials of compactly supported positive measures. With $p=n+1$ this is the kernel $\Phi$. What remains of Theorem 1 is the renormalization at infinity and the case of equality (flatness).
* **The mechanism of Theorems 2 and 11** (a $p$-plurisubharmonic function is subharmonic on minimal submanifolds and has $\operatorname{tr}_TD^2u\ge0$ on minimal currents) is also theirs: *$p$-convexity, $p$-plurisubharmonicity, and the Levi problem* (arXiv:1111.3895), the restriction theorem and the corollaries on minimal currents. The inequalities themselves, that is, the use of the corner of $u$ along $\mathrm{Reg}$ to bound the mass, I did not find there. These papers should be quoted for Theorems 1, 2, 3 and 11.
* *Theorem 11 in codimension one* has a well-known relative: for a conductivity equation the equipotential surfaces minimize the area weighted by the current density $|J|$ (A. Nachman, A. Tamasan, A. Timonov, Inverse Problems 23 (2007), Theorem 2.1, for critical surfaces; SIAM J. Appl. Math. (2010), Theorem 2.6, for minimizers). There the gradient field is a calibration. In higher codimension there is no calibration, and the minimal filling $T$ replaces it.
* For Theorems 8, 9, 10 I found no source. The method for the dimension in Theorem 8(a) (separated points at one scale, then a Cantor set) and the bound for porous sets are standard.

---

# Part 3

The definitions are those of `blind_statements_A3.md`. $(n,d)$ is good in the whole part. $u(\mathrm{Reg})$ denotes the set of values of $u$ on $\mathrm{Reg}$.

**Main ideas.** *Theorem 12(a):* $H^n(S)=0$. If $u$ is not constant along a line that $S$ splits off, Eilenberg's inequality and the translations show that *every* level set of $u|_S$ has $H^{n-1}$ measure $0$. Then every level set of $u$ in $\mathrm{Reg}$ is a cycle, by Theorem 2 there are only finitely many of them, and $u$ takes only finitely many values. If $u$ is constant along an $(n-1)$-plane that $S$ splits off, then $u(S)$ has length $0$, which contradicts the descending curves of Proposition 4.2. *Theorem 12(b):* if $\Lambda=\lambda_0$, Proposition 4.2 gives a line in $S$ with slope exactly equal to the Lipschitz constant; this makes $u|_S$ linear and, after one more limit, $S$ invariant along the line, against (a). *Proposition 13:* points of density.

## 9. Theorem 12

### 9.1 Level sets of $u$ with small singular part
**Lemma 9.1.** Let $\mu\in\mathcal R$, $\tau\in u(\mathrm{Reg})$, $A_\tau=\{x\in\mathrm{Reg}:u(x)=\tau\}$ and $S_\tau=\{x\in S:u(x)=\tau\}$. If $H^{n-1}(S_\tau)=0$, then $\partial[A_\tau]=0$ in $\mathbb R^d$, and $H^n(A_\tau\cap B(y,s))\ge cs^n$ for all $y\in A_\tau$, $s>0$. The number of values $\tau\in u(\mathrm{Reg})$ with $H^{n-1}(S_\tau)=0$ is at most $C$.

*Proof.* By Proposition 0(c) $u$ is locally constant on $\mathrm{Reg}$. So $A_\tau$ is relatively open and closed in the $C^1$ manifold $\mathrm{Reg}$, and its closure in $\mathbb R^d$ is contained in $A_\tau\cup S_\tau$. Let $R>0$. For almost every $\varrho\in(R,2R)$ we have $H^{n-1}(\Sigma\cap\partial B_\varrho)<\infty$; fix such a $\varrho$. Let $\eta\in(0,1)$. Cover the compact set $S_\tau\cap\bar B_\varrho$ by finitely many balls $B(x_i,r_i)$ with $r_i<\eta$ and $\sum_ir_i^{n-1}<\eta$. As in Lemma 1.1 there are $s_i\in(r_i,2r_i)$ with $H^{n-1}(\Sigma\cap\partial B(x_i,s_i))\le Cr_i^{n-1}$. Let $W_\eta=\bigcup_iB(x_i,s_i)$ and $G_\eta=A_\tau\cap B_\varrho\setminus W_\eta$. The closure of $G_\eta$ is contained in $A_\tau\cap\bar B_\varrho\setminus W_\eta$, so it is a compact subset of the manifold $\mathrm{Reg}$, and the boundary of $G_\eta$ relative to $\mathrm{Reg}$ is contained in $(\Sigma\cap\partial B_\varrho)\cup\bigcup_i(\Sigma\cap\partial B(x_i,s_i))$. This set has finite $H^{n-1}$ measure. So $G_\eta$ has finite perimeter, and $\partial[G_\eta]=\sigma_\eta+\sigma_\eta'$, where $\sigma_\eta$ is carried by $\partial B_\varrho$ and $M(\sigma'_\eta)\le C\sum_ir_i^{n-1}\le C\eta$. Moreover $H^n(\Sigma\cap W_\eta)\le C\sum_ir_i^n\le C\eta$. So for $\eta\to0$ we have $[G_\eta]\to[A_\tau\cap B_\varrho]$ in mass, and $\partial[A_\tau\cap B_\varrho]$ is the limit of $\sigma_\eta$ in the flat norm. As $\sigma_\eta$ is supported in $\partial B_\varrho$, so is the limit. Hence $\partial[A_\tau]=0$ in $B_\varrho$, for every $R$.

*Mass.* Let $y\in A_\tau$ and $m(s)=H^n(A_\tau\cap B(y,s))>0$. As $\partial[A_\tau]=0$, for almost every $s$ the chain $\partial[A_\tau\cap B(y,s)]$ is a slice of $[A_\tau]$, of mass at most $m'(s)$. By the isoperimetric inequality it bounds a rectifiable $n$-chain $Y_s$ with compact support and $M(Y_s)\le Cm'(s)^{n/(n-1)}$. By Theorem 2 $m(s)\le C\,M(Y_s)\le C\,m'(s)^{n/(n-1)}$. So $(m^{1/n})'\ge c$ almost everywhere. As $m^{1/n}$ is nondecreasing, $m(s)\ge cs^n$.

*Number of values.* Let $\tau_1,\dots,\tau_k$ be different values of this kind and $y_i\in A_{\tau_i}$. The sets $A_{\tau_i}$ are disjoint. So for large $s$, $kcs^n\le\sum_iH^n(A_{\tau_i}\cap B(y_i,s))\le H^n(\Sigma\cap B(y_1,2s))\le Cs^n$. $\square$

### 9.2 Part (a): $\xi=0$
Suppose $\xi\ne0$. Let $e=\xi/|\xi|$ and $\lambda=|\xi|$. Then $S+te=S$ and $u(x+te)=u(x)+\lambda t$ for $x\in S$, $t\in\mathbb R$. By Theorem 6 $H^n(S)=0$. Eilenberg's inequality for the Lipschitz function $u|_S$ gives
$$\int_{\mathbb R}^*H^{n-1}(S_\tau)\,d\tau\le C\,H^n(S)=0 .$$
So $H^{n-1}(S_\tau)=0$ for almost every $\tau$. As $S_{\tau+\lambda t}=S_\tau+te$, this holds for *every* $\tau\in\mathbb R$. By Lemma 9.1 $u(\mathrm{Reg})$ is a finite set. As $H^n(S)=0$, $\mathrm{Reg}$ is dense in $\Sigma$. So $u(\Sigma)$ is finite. But for $x\in S$ we have $u(\Sigma)\supset u(x+\mathbb Re)=\mathbb R$, a contradiction. So $\xi=0$. $\square$

### 9.3 Part (a): $\dim W\le n-2$
Now $\xi=0$, so $u(x+w)=u(x)$ for $x\in S$, $w\in W$. Suppose $\dim W\ge n-1$, let $W_1\subset W$ be a subspace of dimension $n-1\ge1$, $\pi_1$ the orthogonal projection to $W_1$, and $S'=S\cap W_1^\perp$. As $S+w=S$ for $w\in W_1$, $S\cap\pi_1^{-1}(w)=S'+w$. Eilenberg's inequality for $\pi_1|_S$ gives
$$\int_{W_1}^*H^1(S'+w)\,dw\le C\,H^n(S)=0,\qquad\text{so}\quad H^1(S')=0 .$$
As $u$ is constant along $W_1$ on $S$, $u(S)=u(S')$, and $H^1(u(S))\le L\,H^1(S')=0$. On the other hand let $x\in S$ and let $\gamma$ be the curve of Proposition 4.2. The function $t\mapsto u(\gamma(t))$ is continuous, equal to $u(x)$ at $t=0$ and tends to $-\infty$. So $u(S)\supset(-\infty,u(x)]$, a contradiction. $\square$

### 9.4 Part (b)
**(9.1)** *If $\mu_j\to\mu$ in $\mathcal R$ and $0\in S(\mu_j)$ for all $j$, then $\operatorname{Lip}(u|_{S(\mu)})\le\liminf_j\operatorname{Lip}(u_j|_{S(\mu_j)})$.* By (1.3) points $x,y\in S(\mu)$ are limits of $x_j,y_j\in S(\mu_j)$, and $u_j\to u$ locally uniformly. So $|u(x)-u(y)|=\lim|u_j(x_j)-u_j(y_j)|\le|x-y|\liminf_j\operatorname{Lip}(u_j|_{S(\mu_j)})$.

*$\Lambda$ is attained.* Take a minimizing sequence; by (1.1) we may assume that $0\in S(\mu_j)$. For a limit $\mu$ we have $0\in S(\mu)$, and $\operatorname{Lip}(u|_{S(\mu)})\le\Lambda$ by (9.1).

*$\Lambda\ge\lambda_0$.* For $x\in S(\mu)$ we have $\lambda_0\le D_\mu(x)\le\operatorname{Lip}(u|_{S(\mu)})$.

*$\Lambda\ne\lambda_0$.* Suppose $\Lambda=\lambda_0$, and let $\mu$ attain $\Lambda$, $0\in S(\mu)$. Then $D_\mu(0)=\lambda_0$. By Proposition 4.2 and the translation argument of 4.3 there are a unit vector $e$ and a limit $\mu^1$ of translates of $\mu$ with $\mathbb Re\subset S^1:=S(\mu^1)$ and $u^1(te)=-\lambda_0t$ for $t\in\mathbb R$. By (9.1) $\operatorname{Lip}(u^1|_{S^1})\le\lambda_0$.

*Step 1: $u^1(y)=-\lambda_0y\cdot e$ for all $y\in S^1$.* For $t>0$
$$u^1(y)=u^1(y)-u^1(te)-\lambda_0t\le\lambda_0(|y-te|-t),\qquad u^1(y)=u^1(y)-u^1(-te)+\lambda_0t\ge-\lambda_0(|y+te|-t).$$
For $t\to\infty$, $|y-te|-t\to-y\cdot e$ and $|y+te|-t\to y\cdot e$.

*Step 2: $S^1+te\subset S^1$ for $t\ge0$.* Let $y\in S^1$. Then $\lambda_0\le D_{\mu^1}(y)\le\operatorname{Lip}(u^1|_{S^1})\le\lambda_0$. By Proposition 4.2 there is a unit vector $e'$ with $y+te'\in S^1$ and $u^1(y+te')=u^1(y)-\lambda_0t$ for $t\ge0$. By Step 1 the last equation says $e'\cdot e=1$, so $e'=e$.

*Step 3: a limit that is invariant.* By Step 2 the sets $S^1-Te$ increase with $T\ge0$. Let $T_j\to\infty$ be an increasing sequence for which the translates $(\mu^1)_{T_je,1}$, with the singular sets $S^1-T_je$ and the potentials $u^1(T_je+\cdot)+\lambda_0T_j$, converge to $\mu^2\in\mathcal R$. By (1.3) $S^2:=S(\mu^2)$ is the closure of $U=\bigcup_{T\ge0}(S^1-Te)$. We have $U+te\subset U$ for all $t\in\mathbb R$: if $y\in S^1-Te$, then $y+te\in S^1-(T-t)e$; for $T\ge t$ this is contained in $U$, and for $T<t$ it is contained in $S^1\subset U$ by Step 2. So $S^2+te=S^2$ for all $t\in\mathbb R$. If $Y\in S^2$, $Y=\lim Y_j$ with $T_je+Y_j\in S^1$, then by Step 1 $u^2(Y)=\lim(-\lambda_0(T_je+Y_j)\cdot e+\lambda_0T_j)=-\lambda_0Y\cdot e$. So $\mu^2$, $W=\mathbb Re$ and $\xi=-\lambda_0e\ne0$ satisfy the hypotheses of (a). This contradicts (a). $\square$

## 10. Proposition 13
Let $C_\nu$ be the doubling constant of $\nu$. For $a\in\mathbb R$, $\rho>0$ let
$$F_{a,\rho}=\{x\in S:\ u(x)-u(y)\le a|x-y|\ \text{ for all }y\in S\text{ with }|x-y|<\rho\}.$$
This set is closed: if $x_k\in F_{a,\rho}$, $x_k\to x$, and $|x-y|<\rho$, then $|x_k-y|<\rho$ for large $k$.

**(10.1)** *Let $x$ be a $\nu$-point of density of a closed set $F\subset S$. For every $\epsilon>0$ there is $r_\epsilon>0$ such that $\operatorname{dist}(y,F)<\epsilon r$ for all $y\in S\cap\bar B(x,r)$, $0<r<r_\epsilon$.* Let $\epsilon<1$ and choose $m$ with $2^m\epsilon\ge3$. As $B(x,2r)\subset B(y,3r)$, $\nu(B(y,\epsilon r))\ge C_\nu^{-m}\nu(B(y,2^m\epsilon r))\ge C_\nu^{-m}\nu(B(x,2r))>0$. For small $r$ we have $\nu(B(x,2r)\setminus F)<C_\nu^{-m}\nu(B(x,2r))$. As $B(y,\epsilon r)\subset B(x,2r)$, $B(y,\epsilon r)$ meets $F$.

By Lebesgue's density theorem for $\nu$ there is a set $N$ with $\nu(N)=0$ such that for all rational $a$ and all rational $\rho>0$ every point of $F_{a,\rho}\setminus N$ is a point of density of $F_{a,\rho}$, and such that the same is true with $-u$ instead of $u$. $S$ has no isolated points (Theorem 6(a)), and $|D^\pm|\le L$.

*$D^+=D^-$.* Let $x\in S\setminus N$ and let $a>D^-(x)$ be rational. Then $x\in F_{a,\rho}$ for some rational $\rho$. Let $y\in S$, $y\to x$, $r=|x-y|$. By (10.1) there is $y'\in F_{a,\rho}$ with $|y'-y|=o(r)$. For small $r$, $|y'-x|<\rho$, so by the definition of $F_{a,\rho}$ for the point $y'$
$$u(y)-u(x)\le u(y')-u(x)+L|y-y'|\le a|y'-x|+o(r)\le ar+o(r).$$
So $D^+(x)\le a$, and $D^+(x)\le D^-(x)$. With $-u$ instead of $u$ we get $D^-(x)\le D^+(x)$.

*Blow-ups.* Let $x\in S\setminus N$, $a(x)=D^\pm(x)$, $a>a(x)$ rational, and $x\in F_{a,\rho}$ as before. Let $\mu_{x,r_j}\to\mu_0$, $r_j\to0$, with the potential $u_0=\lim(u(x+r_j\cdot)-u(x))/r_j$. Let $Y,Z\in S(\mu_0)$. By (1.3) there are $y_j,z_j\in S$ with $(y_j-x)/r_j\to Y$, $(z_j-x)/r_j\to Z$. By (10.1) there are $y_j'\in F_{a,\rho}$ with $|y_j'-y_j|=o(r_j)$. For large $j$, $|y_j'-z_j|<\rho$, so $u(y_j')-u(z_j)\le a|y_j'-z_j|$. Divide by $r_j$ and let $j\to\infty$: $u_0(Y)-u_0(Z)\le a|Y-Z|$. Exchange $Y$ and $Z$. So $\operatorname{Lip}(u_0|_{S(\mu_0)})\le a$ for every rational $a>a(x)$. $\square$

## 11. Remarks on part 3 (not part of the claims)
**11.1.** *For $\nu$-almost every $x\in S$: $a(x)\ge\Lambda>\lambda_0$, and $\operatorname{Lip}(u_0|_{S(\mu_0)})=a(x)$ for at least one blow-up $\mu_0$ at $x$.* The first statement follows from Proposition 13 and the definition of $\Lambda$, because $0\in S(\mu_0)$ by (1.3). For the second one take $y_j\to x$ in $S$ with $(u(x)-u(y_j))/|x-y_j|\to D^-(x)$ and $r_j=|x-y_j|$. If $\mu$ attains $\Lambda$, then $a(x)=\Lambda$ for $\nu$-almost every $x$, and all blow-ups of $\mu$ at these points attain $\Lambda$ too.

**11.2.** *Let $\mu\in\mathcal R$ be not flat. Then $u(\mathrm{Reg})$ is infinite, and for all but at most $C$ of the values $\tau\in u(\mathrm{Reg})$ we have $H^{n-1}(S\cap\{u=\tau\})>0$; but $H^{n-1}(S\cap\{u=\tau\})=0$ for almost every $\tau\in\mathbb R$.* If $u(\mathrm{Reg})$ were finite, $u$ would attain its minimum on $\Sigma$, and $\mu$ would be flat by Theorem 5. The other statements are Lemma 9.1 and Eilenberg's inequality.

**11.3.** *$u(S)$ is an interval that is unbounded from below, for every $\mu\in\mathcal R$ that is not flat.* (Proposition 4.2; if $x,x'\in S$, $u(x)<u(x')$, then $u(S)\supset(-\infty,u(x')]$.)

**11.4. The bound $n-2$ in Theorem 12(a) is the natural one.** If $\mu'$ is a reflectionless $(n-k)$-AD-regular measure on $\mathbb R^{d-k}$, then $\mu'\otimes H^k$ is a reflectionless $n$-AD-regular measure on $\mathbb R^d$, up to a constant factor in the kernel, because $\int_{\mathbb R^k}K(x+w)\,dw$ is a multiple of the $(n-k)$-dimensional Riesz kernel. Its singular set is $S(\mu')\times\mathbb R^k$. For $k=n-1$, $\mu'$ is one-dimensional, and such measures are flat (known for $n=1$). So Theorem 12(a) agrees with what is known for products; for $k\le n-2$ products cannot be excluded without solving the problem in lower dimension.

**11.5. The first statement of Theorem 12(a), $\xi=0$, holds for all pairs $2\le n\le d-1$.** Lemma 9.1 uses only Proposition 0(c) and Theorem 2, and 9.2 uses in addition only $H^n(S)=0$. This is true for all pairs by [P1], 7.4. The bound $\dim W\le n-2$ uses Proposition 4.2, hence that $(n,d)$ is good.

## 12. Literature on part 3
Short search ending at 04:41 PT, after Sections 9–11 were on file (04:39 PT). No result came from an older copy of this repository.

* I found no source for Theorem 12.
* *Proposition 13.* The argument with points of density is standard. The closest known statement is due to J. Cheeger (Geom. Funct. Anal. 9 (1999), Theorem 10.2): on a doubling space with a Poincaré inequality the blow-ups of a Lipschitz function at almost every point have the constant pointwise Lipschitz constant $\operatorname{Lip}f(z)$. Here no Poincaré inequality is available, and only the upper bound for the Lipschitz constant is claimed. The equality $D^+=D^-$ is of the type of the theorem of Denjoy, Young and Saks.
* *A contrast to Theorem 8.* For $n$-uniform measures, $n\ge3$, the singular set has $\dim_HS\le n-3$ (A. D. Nimer, arXiv:1510.03732), while Theorem 8(a) gives $\dim_HS\ge n-1+\alpha$ for reflectionless measures that are not flat. Together this shows again that a measure which is $n$-uniform and reflectionless is flat (good pairs), in agreement with Theorem 5(iii).
