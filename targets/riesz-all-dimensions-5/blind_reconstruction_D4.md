Curated by Paata Ivanisvili

# N050, statements D4 (part 4, no comparability of ball masses): blind reconstruction

Start time (America/Los_Angeles): Wed Dec 30 06:06:09 AM PST 2026. End time: Wed Dec 30 06:24:04 AM PST 2026

Files read: blind_inputs/n050_D4_blind_statements.md (md5 ea583893ae74e812b66a09945e40649e), my own report n041_D_blind_reconstruction.md ("Part 1", md5 9b39e108fd276dc68b9bf80bbe5246d0). No constructor's text, audit or hostile report was opened.

## Status table

| Claim | Verdict | Level | Remarks | Where |
|---|---|---|---|---|
| Lemma 1.1 | PROVED | 1 | with the better exponent 1/(2s) in place of 1/(2s+1) | Section 1 |
| Theorem 9 | PROVED | 1 | the hypothesis on (n-1)-dimensional subspaces is not needed | Section 2 |
| Theorem 14 | PROVED | 1 | for every prescribed C_1 >= 1 (so Theorem 13 is contained); the law from Theorem 4 of the statements C is constructed here, not quoted | Sections 3-5 |
| Theorem 13 (listed, not asked for) | PROVED | 1 | special case of Theorem 14 with C_1 = C_0 | Section 3 |
| Theorem 11(b) (listed, not asked for) | PROVED | 1 | short compactness argument | Section 6, Remark 3 |

Nothing in the asked statements is false or missing. All three hold in a stronger form: the exponent in Lemma 1.1, no induction hypothesis in Theorem 9, and no term Lambda^2 mu(R^d) in Theorem 14 (Section 6, Remark 1).

# 0. Conventions

"Part 1" = n041_D_blind_reconstruction.md; [1:x] is formula or statement x there. $U(x,r)$ are open balls, $C,c>0$ depend only on $s,d$ unless stated otherwise. $\nu$ is *nice* if $\theta_\nu\le\Lambda$ for all balls. By integration over the levels, for nice $\nu$, $x\in\mathbb R^d$, $R>0$

(0.1) $\displaystyle\int_{|x-z|<R}|x-z|^{1-s}d\nu(z)\le C\Lambda R,\qquad\int_{|x-z|\ge R}|x-z|^{-s-1}d\nu(z)\le\frac{C\Lambda}R$;

(0.2) $|K(x-z)-K(-z)|\le C|x||z|^{-s-1}$ for $|z|\ge2|x|$.

# 1. Lemma 1.1

**Lemma 1.1 (proved, with a better exponent).** *Let $1<s<d$, let $\nu$ be nice and reflectionless, $y\in\operatorname{supp}\nu$, $\sigma>0$. There is exactly one vector $F=F_{y,\sigma}(\nu)$ with*

(1.1) $\displaystyle L(X):=\frac12\iint_{B(y,2\sigma)^2}K(x-z)\cdot(X(x)-X(z))d\nu d\nu+\int X(x)\cdot\int_{|z-y|>2\sigma}(K(x-z)-K(y-z))d\nu(z)d\nu(x)=F\cdot\int X\,d\nu$

*for all Lipschitz fields $X$ with support in $B(y,\sigma)$, and*

(1.2) $|F|\le C(s,d)\,\Lambda^{1-\frac1{2s}}\,\theta_\nu(y,2\sigma)^{\frac1{2s}}\le C(s,d)\,\Lambda^{\frac{2s}{2s+1}}\,\theta_\nu(y,2\sigma)^{\frac1{2s+1}} .$

Proof. *Normalization.* The second inequality in (1.2) holds because $\theta_\nu(y,2\sigma)\le\Lambda$. For $\nu'(E)=\sigma^{-s}\nu(y+\sigma E)$ and $X'(x)=X(y+\sigma x)$ we have $\theta_{\nu'}(x,r)=\theta_\nu(y+\sigma x,\sigma r)$, $L_\nu(X)=\sigma^sL_{\nu'}(X')$, $\int Xd\nu=\sigma^s\int X'd\nu'$; so $F_{y,\sigma}(\nu)=F_{0,1}(\nu')$. $F_{y,\sigma}(c\nu)=c\,F_{y,\sigma}(\nu)$ for $c>0$. So let $y=0$, $\sigma=1$, $\Lambda=1$, $m=\nu(B(0,2))\le2^s$.

*Existence.* By (0.1), (0.2) both integrals in (1.1) converge absolutely. For a Lipschitz function $\varphi$ with support in $B(0,1)$ let $I(\varphi)\in\mathbb R^d$ be the vector with $v\cdot I(\varphi)=L(\varphi v)$. If $\int\varphi\,d\nu=0$, then $I(\varphi)=\langle R\nu,\varphi\rangle=0$ (definition with $a=0$, $\rho=1$). Let $\varphi_0\ge0$ be Lipschitz with support in $B(0,1)$ and $\varphi_0(0)>0$; as $0\in\operatorname{supp}\nu$, $\int\varphi_0d\nu>0$. Put $F=I(\varphi_0)/\int\varphi_0d\nu$. For every $\varphi$ the function $\varphi-\frac{\int\varphi d\nu}{\int\varphi_0d\nu}\varphi_0$ has integral $0$, so $I(\varphi)=F\int\varphi\,d\nu$. Summation over the components of $X$ gives (1.1). $F$ is unique because of $\varphi_0$. In particular

(1.3) $F=I(\varphi)\big/\int\varphi\,d\nu$ *for every Lipschitz $\varphi$ with support in $B(0,1)$ and $\int\varphi\,d\nu>0$.*

*The test function.* Let $0<a\le\frac14$, $r_i=2^{-i}a$. *There are $x_0\in\operatorname{supp}\nu\cap B(0,a)$ and an integer $k\ge0$ such that $M_i:=\nu(B(x_0,r_i))$ satisfies*

(1.4) $M_{i+1}<4^{-d}M_i$ for $0\le i<k$, $\qquad M_{k+1}\ge4^{-d}M_k$.

Otherwise $\nu(B(x,r_i))\le4^{-di}\nu(B(0,2a))$ for all $i\ge0$ and all $x\in\operatorname{supp}\nu\cap B(0,a)$. This set is covered by $C2^{id}$ balls of radius $r_i$ with centres in it, so $\nu(B(0,a))\le C2^{id}4^{-id}\nu(B(0,2a))\to0$ for $i\to\infty$, in contradiction to $0\in\operatorname{supp}\nu$.

Let $\rho=r_k$. By (1.4) $M_i\le(\frac{r_i}a)^{2d}m$ for $0\le i\le k$. Let $\varphi$ be Lipschitz, $\varphi=1$ on $B(x_0,\frac\rho2)$, $\varphi=0$ off $B(x_0,\rho)$, $0\le\varphi\le1$, with Lipschitz constant $\frac2\rho$. Then $\operatorname{supp}\varphi\subset B(0,2a)\subset B(0,1)$ and $\int\varphi\,d\nu\ge M_{k+1}\ge4^{-d}\nu(B(x_0,\rho))$. With $B'=B(x_0,2\rho)\subset B(0,2)$, by antisymmetry
$$I(\varphi)=\frac12\iint_{B'\times B'}K(x-z)(\varphi(x)-\varphi(z))+\int\varphi(x)\int_{B(0,2)\setminus B'}K(x-z)+\int\varphi(x)\int_{|z|>2}(K(x-z)-K(-z))=:I_1+I_2+I_3 .$$

*$I_3$:* $|x|\le2a$ on $\operatorname{supp}\varphi$, so $|I_3|\le Ca\int\varphi\,d\nu$ by (0.2), (0.1).

*$I_2$:* here $|x-z|\ge\frac12|z-x_0|$, and
$$\int_{B(0,2)\setminus B'}\frac{d\nu(z)}{|z-x_0|^s}\le\frac m{a^s}+\sum_{0\le i<k}\frac{M_i}{r_{i+1}^s}\le\frac m{a^s}\Big(1+2^s\sum_{i\ge0}\Big(\frac{r_i}a\Big)^{2d-s}\Big)\le\frac{Cm}{a^s},\qquad\text{so }|I_2|\le Ca^{-s}m\int\varphi\,d\nu .$$

*$I_1$:* let $M'=\nu(B')$. If $k\ge1$, then $M'=M_{k-1}\le(\frac{2\rho}a)^{2d}m$; if $k=0$, then $M'\le m$, $\rho=a$. For all $x$, $\nu(B(x,u)\cap B')\le\min(u^s,M')$, hence
$$\int_{B'}|x-z|^{1-s}d\nu(z)=(s-1)\int_0^\infty\frac{\nu(B(x,u)\cap B')}{u^s}du\le(s-1)\int_0^\infty\frac{\min(u^s,M')}{u^s}du=s\,M'^{1/s}.$$
If $\varphi(x)\ne\varphi(z)$, one of the points lies in $B(x_0,\rho)$; so $|I_1|\le\frac2\rho\int_{B(x_0,\rho)}\int_{B'}|x-z|^{1-s}d\nu d\nu\le\frac C\rho M'^{1/s}\int\varphi\,d\nu$, and $\frac1\rho M'^{1/s}\le\frac Ca(\frac\rho a)^{\frac{2d}s-1}m^{1/s}\le\frac Cam^{1/s}$, because $2d>s$, $\rho\le a$.

*Conclusion.* By (1.3) $|F|\le C\big(a+a^{-1}m^{1/s}+a^{-s}m\big)$ for every $a\in(0,\frac14]$. Let $\theta=\theta_\nu(0,2)=2^{-s}m\le1$ and $a=\frac14\theta^{1/2s}$. Then $a^{-1}m^{1/s}=8\,\theta^{1/2s}$ and $a^{-s}m=8^s\theta^{1/2}\le8^s\theta^{1/2s}$, since $s>1$. This is (1.2). $\square$

# 2. Theorem 9

**Theorem 9 (proved, without the hypothesis on subspaces of dimension $n-1$).** *Let $1<s<d$, let $e$ be a unit vector, $\nu$ nice and reflectionless, $\operatorname{supp}\nu\subset\{y:y\cdot e\ge0\}$, $0\in\operatorname{supp}\nu$. Then $\operatorname{supp}\nu\subset\{y\cdot e=0\}$.*

(The statement of the file is the case $\operatorname{supp}\nu\subset E$. There the additional hypothesis then says that $\nu$ is a multiple of $\mathcal H^s$ on an $s$-plane; it is not needed for the inclusion.)

Proof. Let $F_\rho=F_{0,\rho}(\nu)$, $\rho>0$, be the vectors of Lemma 1.1 for $y=0$. *For $0<\rho<\sigma$*

(2.1) $\displaystyle F_\rho-F_\sigma=\int_{2\rho<|z|\le2\sigma}\frac z{|z|^{s+1}}\,d\nu(z).$

Let $\operatorname{supp}X\subset B(0,\rho)$, and let $L_\rho$, $L_\sigma$ be the left sides of (1.1). By antisymmetry the pairs in $B(0,2\sigma)^2\setminus B(0,2\rho)^2$ contribute $\int X(x)\cdot\int_{2\rho<|z|\le2\sigma}K(x-z)d\nu d\nu$ to $L_\sigma(X)$, so $L_\sigma(X)-L_\rho(X)=\int X(x)\cdot\int_{2\rho<|z|\le2\sigma}[K(x-z)-(K(x-z)-K(-z))]d\nu d\nu=\int X\,d\nu\cdot\int_{2\rho<|z|\le2\sigma}K(-z)d\nu(z)$. This is (2.1).

Let $f(\rho)=e\cdot F_\rho$. By (2.1) and $z\cdot e\ge0$ on $\operatorname{supp}\nu$, $f$ is non-increasing; by (1.2) $|f|\le C\Lambda$. So $f(0+)$, $f(\infty)$ exist, and as $\nu(\{0\})=0$

(2.2) $\displaystyle\int\frac{z\cdot e}{|z|^{s+1}}\,d\nu(z)=f(0+)-f(\infty)<\infty .$

*Claim: $f(0+)=f(\infty)=0$.* Let $\rho_k\to0$ or $\rho_k\to\infty$ and suppose $\lim f(\rho_k)=f_*\ne0$. Then also $f(\frac{\rho_k}4)\to f_*$, and (1.2) gives $\theta_\nu(0,\frac{\rho_k}2)\ge c_*>0$ for large $k$. The measures $\nu_k(E)=\rho_k^{-s}\nu(\rho_kE)$ are nice with the same $\Lambda$, $e\cdot F_{0,1}(\nu_k)=f(\rho_k)$ and $\nu_k(B(0,\frac12))\ge2^{-s}c_*$. *For every $R>0$*

(2.3) $\displaystyle\int_{B(0,R)}z\cdot e\,d\nu_k(z)\to0 .$

For $0<\delta<R$ the part $|z|\le\delta$ is at most $\Lambda\delta^{s+1}$; the part $\delta<|z|\le R$ is at most $R^{s+1}\int_{\delta<|z|\le R}\frac{z\cdot e}{|z|^{s+1}}d\nu_k=R^{s+1}\int_{\delta\rho_k<|z|\le R\rho_k}\frac{z\cdot e}{|z|^{s+1}}d\nu\to0$ by (2.2). Let $\delta\to0$.

Let $\varphi$ be Lipschitz with constant $2$, $\varphi=1$ on $B(0,\frac12)$, $\varphi=0$ off $B(0,1)$, $0\le\varphi\le1$. By (1.1) for $\nu_k$, $y=0$, $\sigma=1$, $X=\varphi e$,
$$f(\rho_k)\int\varphi\,d\nu_k=\frac12\iint_{B(0,2)^2}\frac{(x-z)\cdot e\,(\varphi(x)-\varphi(z))}{|x-z|^{s+1}}d\nu_kd\nu_k+\int\varphi(x)\int_{|z|>2}e\cdot(K(x-z)-K(-z))d\nu_k(z)d\nu_k(x).$$
Let $0<\delta<1$, $R>2$. By (0.1), (0.2) the part $|x-z|<\delta$ of the first integral is at most $C\Lambda^2\delta$ and the part $|z|>R$ of the second one is at most $C\Lambda^2R^{-1}$. On the rest we use $|(x-z)\cdot e|\le x\cdot e+z\cdot e$: the kernels are at most $C\delta^{-s-1}(x\cdot e+z\cdot e)$ and $C(x\cdot e+z\cdot e)$, so by (2.3) these parts are at most
$$C\delta^{-s-1}\nu_k(B(0,R))\int_{B(0,R)}z\cdot e\,d\nu_k(z)\to0\qquad(k\to\infty).$$
Let $k\to\infty$, then $\delta\to0$, $R\to\infty$: $f(\rho_k)\int\varphi\,d\nu_k\to0$. As $\int\varphi\,d\nu_k\ge\nu_k(B(0,\frac12))\ge2^{-s}c_*$, $f(\rho_k)\to0$, a contradiction. This proves the claim.

By (2.2) $\int\frac{z\cdot e}{|z|^{s+1}}d\nu(z)=0$ with a non-negative integrand; so $z\cdot e=0$ for $\nu$-almost every $z$, and $\operatorname{supp}\nu\subset\{z\cdot e=0\}$. $\square$

*What is used of Lemma 1.1:* the bound $|F_\rho|\le C\Lambda$, and $F_\rho\to0$ along sequences with $\theta_\nu(0,2\rho)\to0$. The exponent plays no role.

# 3. Theorem 14: the laws of the zooms

**Theorem 14 (proved; the constant $C_1\ge1$ can be prescribed).** *Let $1<s<d$, $s\notin\mathbb Z$, $C_0,C_1\ge1$. There are $N\ge1$, $\epsilon\in(0,1)$, $C$, depending only on $s,d,C_0,C_1$, such that*
$$\iint_0^\infty\theta_\mu(x,r)^2\frac{dr}r\,d\mu(x)\le C\Big(\liminf_{\epsilon'\to0}\int|R_{\epsilon'}\mu|^2d\mu+\Lambda^2\mu(\mathbb R^d)\Big)$$
*for every finite $\mu$ with (G1) and the following property (P): for $\mu$-almost every $x$ and every $r>0$, if there are $r_1<r<r_2$ with $\theta_\mu(x,r)>C_1\max\{(\frac r{r_1})^\epsilon\theta_\mu(x,r_1),(\frac{r_2}r)^\epsilon\theta_\mu(x,r_2)\}$, then $\mu(B(y,t))\le C_0\mu(B(y',t))$ for all $y,y'\in\operatorname{supp}\mu\cap B(x,Nr)$, $\frac rN\le t\le Nr$.*

(Theorem 13 with its constant $C_0$ is the case $C_1=C_0$: then no pair $(x,r)$ satisfies the condition in (P).)

The proof is by contradiction and compactness. The file allows to quote a theorem that produces an invariant law from a sequence of counterexamples; as I could read only its summary, I prove the form that is needed (Section 3).

**3.1. Notation.** Let $\omega(a)=1$ for $0\le a\le1$, $2-a$ for $1\le a\le2$, $0$ for $a\ge2$, and
$$\mathsf m_\mu(x,r)=\int\omega\Big(\frac{|y-x|}r\Big)d\mu(y),\qquad\vartheta_\mu(x,r)=r^{-s}\mathsf m_\mu(x,r).$$
(3.1) $\theta_\mu(x,r)\le\vartheta_\mu(x,r)\le2^s\theta_\mu(x,2r)$; $\ \mathsf m_\mu$ is continuous in $(x,r)$ and non-decreasing in $r$.

Let $\mathcal M$ be the set of all locally finite $\nu$ with $\mathsf m_\nu(0,1)=1$, with weak convergence (test functions in $C_c(\mathbb R^d)$). $\mathcal M$ is a Polish space, and $\{\nu\in\mathcal M:\nu(B(0,k))\le a_k\ \forall k\in\mathbb N\}$ is compact for all numbers $a_k$. If $\mathsf m_\mu(x,r)>0$, let $\mu_{x,r}(E)=\mu(x+rE)/\mathsf m_\mu(x,r)$, an element of $\mathcal M$. Then

(3.2) $\displaystyle\vartheta_{\mu_{x,r}}(z,\lambda)=\frac{\vartheta_\mu(x+rz,\lambda r)}{\vartheta_\mu(x,r)},\qquad(\mu_{x,r})_{z,\lambda}=\mu_{x+rz,\lambda r}.$

Expressions that contain $\nu_{z,\lambda}$ are read as $0$ if $\vartheta_\nu(z,\lambda)=0$.

**3.2. The sequence and its laws.** Suppose that the theorem is false for some $s,d,C_0,C_1$. Then for every $j\ge2$ it fails for $N=C=j$, $\epsilon=\frac1j$: there are finite $\mu_j\ne0$ with (G1) (constant $\Lambda_j$), with (P) for $N=j$, $\epsilon=\frac1j$, and with $\iint_0^\infty\theta_{\mu_j}^2\frac{dr}rd\mu_j>j(\mathcal E_j+\Lambda_j^2\mu_j(\mathbb R^d))$, where $\mathcal E_j=\liminf_{\epsilon'\to0}\int|R_{\epsilon'}\mu_j|^2d\mu_j<\infty$. For $\tau>0$ the integral of $\vartheta_{\mu_j}^2$ over $r>\tau$ is finite, since $\vartheta_{\mu_j}(x,r)\le r^{-s}\mu_j(\mathbb R^d)$. So by (3.1) and monotone convergence there is $\tau_j>0$ with

(3.3) $\displaystyle\infty>W_j:=\iint_{r>\tau_j}\vartheta_{\mu_j}(x,r)^2\,d\mu_j(x)\frac{dr}r>j\big(\mathcal E_j+\Lambda_j^2\mu_j(\mathbb R^d)\big).$

Let $(x,r)$ be random with the density $W_j^{-1}\vartheta_{\mu_j}(x,r)^2\mathbf 1_{r>\tau_j}$ with respect to $d\mu_j(x)\frac{dr}r$, and let $\mathbf P_j$ be the law of $\nu=(\mu_j)_{x,r}$ on $\mathcal M$; $\mathbf E_j$ is the expectation.

**Lemma 3.1.** *(a) For $\lambda>0$ and Borel $\mathsf F:\mathcal M\to[0,1]$*

(3.4) $\displaystyle\big|\mathbf E_j[\vartheta_\nu(0,\lambda)^2\,\mathsf F(\nu_{0,\lambda})]-\mathbf E_j[\mathsf F(\nu)]\big|\le\frac{4^s|\log\lambda|}j;\qquad\text{in particular }\ \mathbf E_j[\vartheta_\nu(0,\lambda)^2]\le1+4^s|\log\lambda|.$

*(b) For Borel $\mathsf F\ge0$ on $\mathcal M\times\mathbb R^d$*

(3.5) $\displaystyle\mathbf E_j\int\mathsf F(\nu,z)\,d\nu(z)=\mathbf E_j\int\vartheta_\nu(z,1)\,\mathsf F(\nu_{z,1},-z)\,d\nu(z).$

Proof. Write $\mu=\mu_j$. *(a)* By (3.2) $\vartheta_\nu(0,\lambda)=\frac{\vartheta_\mu(x,\lambda r)}{\vartheta_\mu(x,r)}$ and $\nu_{0,\lambda}=\mu_{x,\lambda r}$; with $\lambda r$ as a new variable the first expectation is $W_j^{-1}\iint_{r>\lambda\tau_j}\vartheta_\mu(x,r)^2\mathsf F(\mu_{x,r})d\mu\frac{dr}r$. The difference is at most the integral over the $r$ between $\tau_j$ and $\lambda\tau_j$, which by $\vartheta_\mu\le2^s\Lambda_j$ and (3.3) is at most $W_j^{-1}|\log\lambda|\,4^s\Lambda_j^2\mu(\mathbb R^d)\le\frac{4^s|\log\lambda|}j$.

*(b)* For $y=x+rz$, $d\nu(z)=\frac{d\mu(y)}{\mathsf m_\mu(x,r)}$, $\vartheta_\nu(z,1)=\frac{\vartheta_\mu(y,r)}{\vartheta_\mu(x,r)}$, $\nu_{z,1}=\mu_{y,r}$. So the left side is
$$\frac1{W_j}\int_{\tau_j}^\infty\iint r^{-s}\,\vartheta_\mu(x,r)\,\mathsf F\Big(\mu_{x,r},\frac{y-x}r\Big)d\mu(y)d\mu(x)\frac{dr}r,$$
and the right side is the same integral with $x$ and $y$ exchanged. $\square$

**Lemma 3.2 (bounds uniform in $j$).** *Let $R\ge1$, $\lambda\ge1$, $\delta\in(0,1)$; $C_R$ depends on $s,d,R$. (a) $\mathbf E_j[\nu(B(0,R))^2]\le C_R$. (b) $\mathbf P_j(\vartheta_\nu(0,\frac1\lambda)\le\delta)\le C\lambda^{d-s}\delta$. (c) $\displaystyle\mathbf E_j\iint_{|z|\le R,\,|z-w|<\delta}|z-w|^{1-s}d\nu(w)d\nu(z)\le C_R\,\delta\,(1+|\log\delta|)$. (d) $\displaystyle\mathbf E_j\int_{|z|>R}|z|^{-s-1}d\nu(z)\le\frac CR(1+\log R)$.*

Proof. Write $\mu=\mu_j$. *(a)* $\nu(B(0,R))\le R^s\vartheta_\nu(0,R)$; use (3.4). *(d)* The integral is at most $\sum_{i\ge0}(2^iR)^{-s-1}\nu(B(0,2^{i+1}R))\le2^s\sum_{i\ge0}(2^iR)^{-1}\vartheta_\nu(0,2^{i+1}R)$; use (3.4).

*(b)* Let $E_r=\{x\in\operatorname{supp}\mu:\mathsf m_\mu(x,\frac r\lambda)\le\delta\lambda^{-s}\mathsf m_\mu(x,r)\}$; the probability is $W_j^{-1}\iint_{r>\tau_j}\mathbf 1_{E_r}\vartheta_\mu^2d\mu\frac{dr}r$. Divide $\mathbb R^d$ into half-open cubes $Q$ of diameter $\frac r\lambda$, and for every $Q$ that meets $E_r$ choose $x_Q\in Q\cap E_r$. Then $\mu(Q)\le\mathsf m_\mu(x_Q,\frac r\lambda)\le\delta\lambda^{-s}\mu(B(x_Q,2r))$, and for $x\in Q$, $\mathsf m_\mu(x,r)\le\mu(B(x_Q,3r))\le\mu(B(x,4r))$. So
$$\int_{E_r}\mathsf m_\mu(x,r)^2d\mu\le\sum_Q\mu(Q)\mu(B(x_Q,3r))^2\le\frac\delta{\lambda^s}\sum_Q\mu(B(x_Q,3r))^3\le\frac{C\delta\lambda^{d-s}}{r^d}\int_{\mathbb R^d}\mu(B(x,4r))^3dx\le C\delta\lambda^{d-s}\int\mu(B(y,8r))^2d\mu(y);$$
in the last step $\int\mu(B(x,4r))^3dx=\iiint|\{x:|x-y_i|\le4r,\ i=1,2,3\}|\,d\mu^3\le Cr^d\int\mu(B(y_1,8r))^2d\mu(y_1)$. Multiply by $r^{-2s}$ and integrate over $r>\tau_j$: the right side becomes at most $C\delta\lambda^{d-s}W_j\mathbf E_j[\vartheta_\nu(0,8)^2]\le C\delta\lambda^{d-s}W_j$.

*(c)* For $0<u\le1$, with $y=x+rz$, $\theta_\nu(z,u)=\frac{\theta_\mu(y,ur)}{\vartheta_\mu(x,r)}$, $d\nu(z)=\frac{d\mu(y)}{r^s\vartheta_\mu(x,r)}$, Fubini's theorem and the Cauchy–Schwarz inequality,
$$\mathbf E_j\int_{B(0,R)}\theta_\nu(z,u)d\nu(z)=\frac1{W_j}\int_{\tau_j}^\infty\int\theta_\mu(y,ur)\,\frac{\mu(B(y,Rr))}{r^s}d\mu(y)\frac{dr}r\le R^s\,\mathbf E_j[\vartheta_\nu(0,u)^2]^{1/2}\,\mathbf E_j[\vartheta_\nu(0,R)^2]^{1/2}\le C_R(1+|\log u|)^{1/2}.$$
Since $\int_{|z-w|<\delta}|z-w|^{1-s}d\nu(w)\le(s-1)\int_0^\delta\theta_\nu(z,u)du+\delta\,\theta_\nu(z,\delta)$, (c) follows by integration over $u$. $\square$

**3.3. The limit law.** By Lemma 3.2(a) the laws $\mathbf P_j$ are tight. We pass to a subsequence with $\mathbf P_j\to\mathbf P$ weakly on $\mathcal M$; $\mathbf E$ is the expectation for $\mathbf P$.

**Proposition 3.3.** *(a) $\mathbf P$-almost surely $0\in\operatorname{supp}\nu$, and for all $\lambda>0$ and Borel $\mathsf F\ge0$ on $\mathcal M$*

(3.6) $\mathbf E[\vartheta_\nu(0,\lambda)^2\,\mathsf F(\nu_{0,\lambda})]=\mathbf E[\mathsf F(\nu)];\qquad$ *in particular* $\ \mathbf E[\vartheta_\nu(0,\lambda)^2]=1$.

*(b) If $\mathcal A\subset\mathcal M$ is a Borel set with $\mathbf P(\mathcal A)=1$, then for $\mathbf P$-almost every $\nu$: $\nu_{z,1}\in\mathcal A$ for $\nu$-almost every $z$.*

*(c) $\mathbf P$-almost surely $\int_{|z|>1}|z|^{-s-1}d\nu<\infty$, $\iint_{B(0,R)^2}|z-w|^{1-s}d\nu d\nu<\infty$ for all $R$, and $\nu$ is reflectionless.*

Proof. *(a)* For $\lambda\in\mathbb N$ the set $\{\vartheta_\nu(0,\frac1\lambda)<\delta\}$ is open, so by Lemma 3.2(b) $\mathbf P(\vartheta_\nu(0,\frac1\lambda)<\delta)\le C\lambda^{d-s}\delta$; let $\delta\to0$. Hence $\vartheta_\nu(0,\lambda)>0$ for all $\lambda>0$ almost surely.
Let $\mathsf F:\mathcal M\to[0,1]$ be continuous. The function $\vartheta_\nu(0,\lambda)^2\mathsf F(\nu_{0,\lambda})$ is lower semicontinuous (it is continuous where $\vartheta_\nu(0,\lambda)>0$, and $0$ elsewhere). By (3.4)
$$\mathbf E[\vartheta_\nu(0,\lambda)^2\mathsf F(\nu_{0,\lambda})]\le\liminf_j\mathbf E_j[\vartheta_\nu(0,\lambda)^2\mathsf F(\nu_{0,\lambda})]=\lim_j\mathbf E_j[\mathsf F(\nu)]=\mathbf E[\mathsf F(\nu)].$$
This is an inequality between two finite measures on $\mathcal M$, so it holds for all Borel $\mathsf F\ge0$. Apply it to $\mathsf F'(\nu)=\vartheta_\nu(0,\frac1\lambda)^2\mathsf F(\nu_{0,1/\lambda})$. By (3.2) $\mathsf F'(\nu_{0,\lambda})=\vartheta_\nu(0,\lambda)^{-2}\mathsf F(\nu)$ almost surely, so
$$\mathbf E[\mathsf F(\nu)]=\mathbf E[\vartheta_\nu(0,\lambda)^2\mathsf F'(\nu_{0,\lambda})]\le\mathbf E[\mathsf F'(\nu)]=\mathbf E\big[\vartheta_\nu(0,\tfrac1\lambda)^2\mathsf F(\nu_{0,1/\lambda})\big]\le\mathbf E[\mathsf F(\nu)].$$
As $\lambda>0$ is arbitrary, this is (3.6).

*(b)* Let $\mathsf F:\mathcal M\times\mathbb R^d\to[0,1]$ be continuous, $\mathsf F(\nu,z)=0$ for $|z|\ge R$. Then $\vartheta_\nu(z,1)\mathsf F(\nu_{z,1},-z)$ is continuous in $(\nu,z)$ (also where $\vartheta_\nu(z,1)=0$), so the integrals of both functions with respect to $d\nu(z)$ are continuous in $\nu$. $\int\mathsf F(\nu,z)d\nu(z)\le\nu(B(0,R))$ is uniformly integrable by Lemma 3.2(a). So (3.5) gives in the limit $\mathbf E\int\vartheta_\nu(z,1)\mathsf F(\nu_{z,1},-z)d\nu(z)\le\mathbf E\int\mathsf F(\nu,z)d\nu(z)$, first for these $\mathsf F$ and then for all Borel $\mathsf F\ge0$. For $\mathsf F(\nu,z)=\mathbf 1_{\mathcal M\setminus\mathcal A}(\nu)$ the right side is $0$, and $\vartheta_\nu(z,1)>0$ for $z\in\operatorname{supp}\nu$. This is (b).

*(c), finiteness.* The integrals over $\{|z|>R\}$ and over $\{|z|<R,|z-w|<\delta\}$ are lower semicontinuous functions of $\nu$. So the bounds of Lemma 3.2(a), (c), (d) (with $U(0,R)$) hold for $\mathbf P$ too, and the integrals in (c) are finite almost surely.

*(c), the functional $J$.* Let $\rho\in\mathbb N$, $\eta\in C_c(\mathbb R^d)$, $0\le\eta\le1$, $\eta=1$ on $B(0,2\rho)$, $\eta=0$ off $B(0,3\rho)$. For Lipschitz $\varphi$ with support in $B(0,\rho)$ let
$$\hat I^\nu(\varphi)=\frac12\iint K(x-z)(\varphi(x)-\varphi(z))\eta(x)\eta(z)\,d\nu d\nu+\iint\varphi(x)(1-\eta(z))(K(x-z)-K(-z))\,d\nu(z)d\nu(x)\in\mathbb R^d .$$
With $\mathbf 1_{B(0,2\rho)}$ in place of $\eta$ this is $I_\rho^\nu(\varphi)$ of [1:0.3]. The pairs with $2\rho<|z|\le3\rho$ show that $\hat I^\nu(\varphi)-I^\nu_\rho(\varphi)=\int\varphi\,d\nu\int_{2\rho<|z|\le3\rho}\eta(z)K(-z)d\nu(z)$. So $\hat I^\nu(\varphi)=\langle R\nu,\varphi\rangle$ if $\int\varphi\,d\nu=0$. Fix a Lipschitz $\varphi_0\ge0$ with support in $B(0,1)$, $\varphi_0(0)>0$, and let
$$J(\nu)=J_\varphi(\nu)=\hat I^\nu(\varphi)\int\varphi_0d\nu-\hat I^\nu(\varphi_0)\int\varphi\,d\nu=\langle R\nu,\psi_\nu\rangle,\qquad\psi_\nu=\varphi\int\varphi_0d\nu-\varphi_0\int\varphi\,d\nu .$$

(3.7) *For every such $\varphi$: $\ \mathbf E[\min(1,|J|)]\le\limsup_j\mathbf E_j[\min(1,|J|)]$.*

For $0<\delta<\frac14$, $T>6\rho$ let $J_{\delta,T}$ be defined as $J$, but with $K(x-z)$ in the first integral multiplied by a continuous function of $|x-z|$ that is $0$ on $[0,\delta]$ and $1$ on $[2\delta,\infty)$, and with the second integrand multiplied by a continuous function of $z$ that is $1$ for $|z|\le T$ and $0$ for $|z|\ge2T$. $J_{\delta,T}$ is continuous on $\mathcal M$, so $\mathbf E_j[\min(1,|J_{\delta,T}|)]\to\mathbf E[\min(1,|J_{\delta,T}|)]$. By (0.2)
$$|J-J_{\delta,T}|\le C_{\varphi,\varphi_0}\,\nu(B(0,\rho))\Big[\iint_{|x|\le3\rho,|x-z|<2\delta}|x-z|^{1-s}d\nu d\nu+\nu(B(0,\rho))\int_{|z|>T}\frac{d\nu(z)}{|z|^{s+1}}\Big].$$
By Lemma 3.2(a), (c), (d) and Chebyshev's inequality this tends to $0$ in probability for $\delta\to0$, $T\to\infty$, uniformly for all $\mathbf P_j$, and also for $\mathbf P$. This gives (3.7).

*(c), $J$ is small for $\mathbf P_j$.* By [1:(3.1)] there is $F_j\in L^2(\mu_j;\mathbb R^d)$, $\int|F_j|^2d\mu_j\le\mathcal E_j$, with $\langle R\mu_j,\psi\rangle=\int F_j\psi\,d\mu_j$ for all Lipschitz $\psi$ with compact support and $\int\psi\,d\mu_j=0$. Let $\nu=(\mu_j)_{x,r}$, $\mathsf m=\mathsf m_{\mu_j}(x,r)$, $\psi_{x,r}(y)=\psi_\nu(\frac{y-x}r)$. By homogeneity $\langle R\mu_j,\psi_{x,r}\rangle=r^{-s}\mathsf m^2\langle R\nu,\psi_\nu\rangle$, so
$$J(\nu)=\frac1{\vartheta_{\mu_j}(x,r)\,\mathsf m_{\mu_j}(x,r)}\int F_j\,\psi_{x,r}\,d\mu_j .$$
Let $\mathsf M\ge1$ and let $\mathcal G$ be the set of all $(x,r)$, $x\in\operatorname{supp}\mu_j$, $r>\tau_j$, with $\mu_j(B(x,12\rho r))\le\mathsf M\,\mathsf m_{\mu_j}(x,r)$, that is $\nu(B(0,12\rho))\le\mathsf M$. By Lemma 3.2(a) the complement of $\mathcal G$ has probability at most $C_\rho\mathsf M^{-2}$. On $\mathcal G$, $|\psi_\nu|$ and the Lipschitz constant of $\psi_\nu$ are at most $C_1'\mathsf M$, $C_1'=C_1'(\varphi,\varphi_0)$. *We have*

(3.8) $\displaystyle\iint_{\mathcal G}\mathsf m_{\mu_j}(x,r)^{-2}\Big|\int F_j\psi_{x,r}d\mu_j\Big|^2d\mu_j(x)\frac{dr}r\le C(\varphi,\varphi_0,\rho,\mathsf M,d)\int|F_j|^2d\mu_j .$

So $\mathbf E_j[|J|^2\mathbf 1_{\mathcal G}]\le CW_j^{-1}\mathcal E_j\le\frac Cj$ by (3.3), and $\limsup_j\mathbf E_j[\min(1,|J|)]\le C_\rho\mathsf M^{-2}$ for every $\mathsf M$, hence $=0$. With (3.7): *$J_\varphi(\nu)=0$ $\mathbf P$-almost surely for every $\varphi$.*

Proof of (3.8). For $i\in\mathbb Z$ let $\mathcal G_i$ be the part of $\mathcal G$ with $2^i\le r<2^{i+1}$, and $X_i$ a maximal $2^i$-separated subset of its projection to $\mathbb R^d$. For $p\in X_i$ let $S_p$ be the supremum of $\mathsf m_{\mu_j}(x,r)^{-1}|\int F_j\psi_{x,r}d\mu_j|$ over all $(x,r)\in\mathcal G_i$ with $|x-p|\le2^i$. It is finite, because $\mathsf m_{\mu_j}(x,r)\ge\mathsf M^{-1}\mu_j(B(p,2^i))>0$ for these pairs. Choose such a pair $(x_p,r_p)$ with at least the value $\frac12S_p$; $\mathsf m_p=\mathsf m_{\mu_j}(x_p,r_p)$, $\psi_p=\psi_{x_p,r_p}$. The left side of (3.8) is at most $\sum_i\sum_{p\in X_i}S_p^2\,\mu_j(B(p,2^i))$. The balls $B(p,2^i)$ and $B(x_p,6\rho2^i)$ lie in $B(x_p,12\rho r_p)$, so their masses are at most $\mathsf M\,\mathsf m_p$. Therefore this sum is at most
$$4\sum_i\sum_{p\in X_i}\frac{\mathsf M}{\mathsf m_p}\Big|\int F_j\psi_pd\mu_j\Big|^2\le4\mathsf M^2\sum_i\sum_{p\in X_i}\frac{|\int F_j\psi_pd\mu_j|^2}{\mu_j(B(x_p,6\rho2^i))} .$$
Divide every $X_i$ into $C(d)$ subsets whose points have distances $\ge3\cdot2^i$. For each subset the points $x_p$ are $2^i$-separated. The functions $\frac{\psi_p}{C_1'\mathsf M}$ have support in $B(x_p,\rho r_p)$, Lipschitz constant at most $\frac1{r_p}$ and integral $0$. So almost orthogonality, [1:Lemma 3.2] with $N=\rho$, which holds for every finite measure, bounds the sum by $C\int|F_j|^2d\mu_j$. $\square$

*(c), all test functions.* For $\rho,l\in\mathbb N$ the set of all $\varphi$ with support in $B(0,\rho)$ and Lipschitz constant $\le l$ is compact in the supremum norm; let $\Phi$ be the union of countable dense subsets of all these sets. Almost surely the integrals in (c) are finite, $0\in\operatorname{supp}\nu$ and $J_\varphi(\nu)=0$ for all $\varphi\in\Phi$. Let $\nu$ be such a measure and $\varphi$ Lipschitz with support in $B(0,\rho)$, $\int\varphi\,d\nu=0$. There are $\varphi_i\in\Phi$ with bounded Lipschitz constants and supports in $B(0,\rho)$, $\varphi_i\to\varphi$ uniformly. By dominated convergence $\hat I^\nu(\varphi_i)\to\hat I^\nu(\varphi)$, so $\hat I^\nu(\varphi)\int\varphi_0d\nu=\hat I^\nu(\varphi_0)\int\varphi\,d\nu=0$ and $\langle R\nu,\varphi\rangle=\hat I^\nu(\varphi)=0$. $\square$

# 4. Theorem 14: peaks

Let $C_2=2^sC_1$ and
$$\mathcal D=\{\nu\in\mathcal M:\nu(B(y,t))\le C_0\,\nu(B(y',t))\ \ \forall y,y'\in\operatorname{supp}\nu,\ t>0\},$$
$$\mathcal N=\{\nu\in\mathcal M:\vartheta_\nu(0,r)\le C_2\max(\vartheta_\nu(0,r_1),\vartheta_\nu(0,r_2))\ \ \forall\,0<r_1<r<r_2\}.$$

**Lemma 4.1.** *$\mathcal D$ and $\mathcal N$ are closed in $\mathcal M$, and $\mathbf P(\mathcal D\cup\mathcal N)=1$.*

Proof. $\mathcal N$ is closed by continuity. By Skorokhod's theorem there are random measures $\nu_j$, $\nu$ on one probability space with the laws $\mathbf P_j$, $\mathbf P$ and $\nu_j\to\nu$ almost surely. As $\theta_{\mu_{x,r}}(0,t)=\frac{\theta_\mu(x,rt)}{\vartheta_\mu(x,r)}$, property (P) of $\mu_j$ gives almost surely: *if $r_1<r<r_2$ and $\theta_{\nu_j}(0,r)>C_1\max\{(\frac r{r_1})^{1/j}\theta_{\nu_j}(0,r_1),(\frac{r_2}r)^{1/j}\theta_{\nu_j}(0,r_2)\}$, then $\nu_j(B(y,t))\le C_0\nu_j(B(y',t))$ for $y,y'\in\operatorname{supp}\nu_j\cap B(0,jr)$, $\frac rj\le t\le jr$.*

Consider a realization with these properties, $\nu_j\to\nu$ and $\nu\notin\mathcal N$. *There are $r_1<r<r_2$ with $\theta_\nu(0,r)>C_1\max\{\theta_\nu(0,r_1),\theta_\nu(0,r_2)\}$.* Otherwise, for $r_1<r<r_2$: if $r_2\le2r$, then $\vartheta_\nu(0,r)\le(\frac{r_2}r)^s\vartheta_\nu(0,r_2)\le2^s\vartheta_\nu(0,r_2)$; if $r_2>2r$, then $\vartheta_\nu(0,r)\le2^s\theta_\nu(0,2r)\le2^sC_1\max_i\theta_\nu(0,r_i)\le C_2\max_i\vartheta_\nu(0,r_i)$; so $\nu\in\mathcal N$.

Let $\kappa>0$ be so small that $r'=r+\kappa<r_2$ and $r'^{-s}\nu(B(0,r))>C_1\max_i\theta_\nu(0,r_i)$. Since $\liminf\nu_j(B(0,r'))\ge\nu(U(0,r'))\ge\nu(B(0,r))$ and $\limsup\nu_j(B(0,r_i))\le\nu(B(0,r_i))$, for large $j$ the condition above holds for $r_1<r'<r_2$. So for all $R,t>0$ and large $j$, $\nu_j(B(y,t))\le C_0\nu_j(B(y',t))$ for $y,y'\in\operatorname{supp}\nu_j\cap B(0,R)$. Let $y,y'\in\operatorname{supp}\nu$, $t,\kappa>0$; there are $y_j,y_j'\in\operatorname{supp}\nu_j$ with $y_j\to y$, $y_j'\to y'$, and
$$\nu(B(y,t))\le\nu(U(y,t+\kappa))\le\liminf\nu_j(B(y_j,t+2\kappa))\le C_0\limsup\nu_j(B(y_j',t+2\kappa))\le C_0\,\nu(B(y',t+3\kappa)).$$
$\kappa\to0$ gives $\nu\in\mathcal D$. In the same way $\mathcal D$ is closed. $\square$

**Lemma 4.2.** $\mathbf P(\mathcal D)=0$.

Proof. Suppose $\mathbf P(\mathcal D)>0$. Let $m\ge2$ be an integer and $q(t)=\max(t,\frac1t)$; so $q(tt')\le q(t)q(t')$. By (3.6) $\mathbf E\sum_{i\in\mathbb Z}2^{-|i|/m}\vartheta_\nu(0,2^i)^2<\infty$. Hence there is $\nu\in\mathcal D$, reflectionless, with $0\in\operatorname{supp}\nu$ and $\sup_i2^{-|i|/2m}\vartheta_\nu(0,2^i)<\infty$. As $\vartheta_\nu(0,t)\le2^s\vartheta_\nu(0,2t')$ for $t'\le t\le2t'$, also $A:=\sup_{t>0}q(t)^{-1/m}\vartheta_\nu(0,t)<\infty$. Choose $t_0$ with $q(t_0)^{-1/m}\vartheta_\nu(0,t_0)\ge\frac A2$. Then
$$\vartheta_\nu(0,t)\le A\,q(t)^{1/m}\le A\,q(t_0)^{1/m}q(\tfrac t{t_0})^{1/m}\le2\,\vartheta_\nu(0,t_0)\,q(\tfrac t{t_0})^{1/m}\qquad(t>0).$$
So $\lambda_m:=\nu_{0,t_0}$ is reflectionless, belongs to $\mathcal D$, $0\in\operatorname{supp}\lambda_m$, and $\vartheta_{\lambda_m}(0,t)\le2q(t)^{1/m}$ for all $t>0$. By the definition of $\mathcal D$ (and doubling the radius if $y\notin\operatorname{supp}\lambda_m$)

(4.1) $\lambda_m(B(y,t))\le C\,t^s\,q(t)^{1/m}$ for all $y\in\mathbb R^d$, $t>0$, $\qquad C=C(s,C_0)$.

A subsequence of $(\lambda_m)$ converges weakly to some $\lambda\in\mathcal M$. $\lambda\in\mathcal D$, since $\mathcal D$ is closed. By (4.1) $\lambda(B(y,t))\le Ct^s$ for all balls, that is (G1). For $0<\kappa<1$ the set $\operatorname{supp}\lambda_m\cap B(0,2)$ is covered by $C\kappa^{-d}$ balls of radius $\kappa$ with centres in it; so $1=\mathsf m_{\lambda_m}(0,1)\le C\kappa^{-d}C_0\lambda_m(B(0,\kappa))$, hence $\lambda(B(0,\kappa))\ge c\kappa^d$ and $0\in\operatorname{supp}\lambda$. By (4.1) with $m\ge2$, uniformly in $m$, $x$:
$$\int_{|x-y|<\delta}|x-y|^{1-s}d\lambda_m(y)\le C\delta^{1/2},\qquad\int_{|y|>R}|y|^{-s-1}d\lambda_m(y)\le CR^{-1/2}\qquad(\delta\le1\le R).$$
These are (U1), (U2) of [1:Lemma 0.2]; (U3) holds because the $\lambda_m$ are reflectionless. So $\lambda$ is reflectionless. But $\lambda\ne0$ satisfies (G1), (G2), in contradiction to Theorem 1 of Part 1. $\square$

By Proposition 3.3 and Lemmas 4.1, 4.2, $\mathbf P$-almost every $\nu$ is reflectionless and lies in $\mathcal N$: *there are no peaks at $0$*. It remains to show that this is impossible.

# 5. Theorem 14: no peaks at all is impossible

For $\nu\in\mathcal M$ with $0\in\operatorname{supp}\nu$ let $w(t)=w_\nu(t)=\log\vartheta_\nu(0,e^t)$, $t\in\mathbb R$, a continuous function with $w(0)=0$. By (3.2)

(5.1) $w_{\nu_{0,e^\tau}}(t)=w_\nu(t+\tau)-w_\nu(\tau).$

A Borel set $\mathcal Z$ of such measures is *invariant* if $\nu\in\mathcal Z\Leftrightarrow\nu_{0,\lambda}\in\mathcal Z$ for all $\lambda>0$. By (3.6)

(5.2) $\mathbf E[e^{2w(t)};\mathcal Z]=\mathbf P(\mathcal Z)$ for all $t\in\mathbb R$ and invariant $\mathcal Z$.

**Lemma 5.1.** *Let $\mathcal Z$ be invariant, $\mathsf T:\mathcal Z\to\mathbb R$ Borel with $\mathsf T(\nu_{0,e^\tau})=\mathsf T(\nu)-\tau$ for all $\tau$, and $\sum_{k\in\mathbb Z}e^{2w(k)}=\infty$ on $\mathcal Z$. Then $\mathbf P(\mathcal Z)=0$.*

Proof. Let $i,k\in\mathbb Z$. By (3.6) with $\lambda=e^{-k}$, and as $\mathsf T(\nu_{0,e^{-k}})=\mathsf T(\nu)+k$,
$$\mathbf P\big(\mathcal Z,\ \mathsf T\in[i+k,i+k+1)\big)=\mathbf E\big[e^{2w(-k)};\ \mathcal Z,\ \mathsf T\in[i,i+1)\big].$$
Sum over $k$: $1\ge\mathbf E[\sum_ke^{2w(-k)};\mathcal Z,\mathsf T\in[i,i+1)]$. So $\mathbf P(\mathcal Z,\mathsf T\in[i,i+1))=0$ for every $i$. $\square$

Let $c_1=\log C_2$. For $\nu\in\mathcal N$, $w(t)\le c_1+\max(w(t_1),w(t_2))$ if $t_1<t<t_2$. So for every $t\in\mathbb R$

(5.3) $\ w(\tau)\ge w(t)-c_1$ for all $\tau<t$, $\quad$ *or* $\quad w(\tau)\ge w(t)-c_1$ for all $\tau>t$.

For $t=0$ this shows $\sum_{k\in\mathbb Z}e^{2w(k)}=\infty$ on $\mathcal N$.

**Proposition 5.2.** *$\mathbf P$-almost surely $|w(t)|\le c_1$ for all $t$, that is $C_2^{-1}\le\vartheta_\nu(0,r)\le C_2$ for all $r>0$.*

Proof. Let $\nu\in\mathcal N$, $0\in\operatorname{supp}\nu$, $\ell=\ell(\nu)=\liminf_{t\to+\infty}w(t)\in[-\infty,\infty]$. By (5.1) $\ell(\nu_{0,e^\tau})=\ell(\nu)-w(\tau)$; so the events $\ell=\infty$, $\ell=-\infty$, $\ell\in\mathbb R$ are invariant.

*(i) $\mathbf P(\ell=\infty)=0$,* because $\mathbf E[e^{2w(t)};\ell=\infty]\le1$ for all $t$ and $w(t)\to\infty$ on this event (Fatou's lemma).

*(ii) $\mathbf P(\ell=-\infty)=0$.* If $\ell=-\infty$, the second alternative in (5.3) holds for no $t$. So $w(t)\le w(\tau)+c_1$ for all $\tau<t$. With $\tau=0$, $w(t)\le c_1$ for $t>0$; and $\limsup_{t\to\infty}w(t)\le c_1+\inf_\tau w(\tau)=-\infty$. By (5.2) and dominated convergence $\mathbf P(\ell=-\infty)=\mathbf E[e^{2w(t)};\ell=-\infty]\to0$ for $t\to\infty$.

*(iii) Let $\ell\in\mathbb R$, $\delta>0$.* Let $H=\{t:w(t)>\ell+c_1+\delta\}$. For $t\in H$ the second alternative in (5.3) is impossible, since it would give $w>\ell+\delta$ on $(t,\infty)$; so $w>\ell+\delta$ on $(-\infty,t)$. If $H$ were unbounded above, $w>\ell+\delta$ would hold on $\mathbb R$, in contradiction to the definition of $\ell$. So $\sup H<\infty$. By (5.1) the set $H$ of $\nu_{0,e^\tau}$ is $H-\tau$. Hence $\mathcal Z=\{\nu\in\mathcal N:0\in\operatorname{supp}\nu,\ \ell\in\mathbb R,\ H\ne\emptyset\}$ and $\mathsf T=\sup H$ satisfy the hypotheses of Lemma 5.1 (invariance of $\mathcal N$ is clear), and $\mathbf P(H\ne\emptyset)=0$. In the same way $H'=\{t:w(t)<\ell-\delta\}$ is bounded above by the definition of $\ell$, and Lemma 5.1 with $\mathsf T=\sup H'$ gives $\mathbf P(H'\ne\emptyset)=0$. With $\delta=\frac1i$, $i\to\infty$: almost surely $\ell\le w(t)\le\ell+c_1$ for all $t$. As $w(0)=0$, $-c_1\le\ell\le0$, so $|w|\le c_1$. $\square$

**End of the proof of Theorem 14.** By Propositions 3.3 and 5.2 there is a reflectionless $\nu\in\mathcal M$ such that for $\nu$-almost every $z$ the measure $\nu_{z,1}$ has the property in Proposition 5.2, that is, by (3.2),

(5.4) $C_2^{-1}\,\vartheta_\nu(z,1)\le\vartheta_\nu(z,r)\le C_2\,\vartheta_\nu(z,1)$ for all $r>0$.

Let $z,z'\in\operatorname{supp}\nu$ be two such points and $r\ge|z-z'|$. Then $B(z',r)\subset B(z,2r)$, so by (3.1)
$$C_2\,\vartheta_\nu(z,1)\ge\vartheta_\nu(z,2r)\ge\theta_\nu(z,2r)\ge2^{-s}\theta_\nu(z',r)\ge4^{-s}\vartheta_\nu(z',\tfrac r2)\ge4^{-s}C_2^{-1}\vartheta_\nu(z',1).$$
So the numbers $\vartheta_\nu(z,1)$ are comparable for these $z$, and with (5.4) and (3.1) there is $b\ge1$ with $b^{-1}r^s\le\nu(B(z,r))\le b\,r^s$ for all $r>0$ and $\nu$-almost every $z$. These points are dense in $\operatorname{supp}\nu$, so the same holds for all $z\in\operatorname{supp}\nu$ with $2^sb$ in place of $b$. Hence $\nu\ne0$ satisfies (G1), and (G2) with the constant $4^sb^2$, and it is reflectionless. This contradicts Theorem 1 of Part 1, because $s\notin\mathbb Z$. $\square$

# 6. Remarks

1. *The term $\Lambda^2\mu(\mathbb R^d)$ in Theorem 14 is not needed.* It was used only in (3.4). Suppose that only $\iint\theta_{\mu_j}^2\frac{dr}rd\mu_j>j\,\mathcal E_j$ is known. If the left side is infinite, then $W_j(\tau)=\iint_{r>\tau}\vartheta_{\mu_j}^2\to\infty$ for $\tau\to0$, and $\tau_j$ can be chosen with (3.3) as before. If it is finite, take $\tau_j=0$: $W_j\le4^s\iint\theta_{\mu_j}^2<\infty$, the law $\mathbf P_j$ is exactly invariant, (3.4) holds with right side $0$, and $W_j>j\,\mathcal E_j$ is all that is used after (3.8). So $\iint\theta_\mu^2\frac{dr}rd\mu\le C\liminf_{\epsilon'\to0}\int|R_{\epsilon'}\mu|^2d\mu$ for all finite $\mu$ with (G1) and (P).

2. *Peaks of finite measures are one-sided.* If $\mu$ is finite, $(\frac{r_2}r)^\epsilon\theta_\mu(x,r_2)\to0$ for $r_2\to\infty$. So $(x,r)$ is a peak if and only if $\theta_\mu(x,r)>C_1(\frac r{r_1})^\epsilon\theta_\mu(x,r_1)$ for some $r_1<r$. The proof does not use this; it works with the two-sided alternative (5.3).

3. *Theorem 11(b) of the file (not asked for)* follows from Theorem 1 of Part 1 in the same way. Otherwise there are reflectionless $\lambda_m\ne0$ with (G1) and $\lambda_m(B(x,r))\le C_0(1+\frac{|x-y|}r)^{1/m}\lambda_m(B(y,r))$ for $x,y\in\operatorname{supp}\lambda_m$. Take $x_m\in\operatorname{supp}\lambda_m$, $r_m>0$ with $\theta_{\lambda_m}(x_m,r_m)\ge\frac12\sup\theta_{\lambda_m}$, where the supremum is over balls with centres in the support. The normalized zooms at $(x_m,r_m)$ have densities at most $2$ on their supports; a weak limit is reflectionless, $\ne0$, and satisfies (G1) and (G2) with $C_0$, a contradiction.

4. *What is used.* Lemma 1.1 and Theorem 9: nothing but the definitions. Theorem 14: Theorem 1 of Part 1 (twice: Lemma 4.2 and the end of Section 5; only here $s\notin\mathbb Z$ enters), the weak limit $F$ of $R_{\epsilon'}\mu$ [1:(3.1)], almost orthogonality [1:Lemma 3.2], stability of the reflectionless property [1:Lemma 0.2], Prokhorov's and Skorokhod's theorems. Theorem 4 of Part 1 and the quoted theorem on invariant laws are not used.

5. *Constants.* Those of Sections 1, 2 are explicit in principle. $N,\epsilon,C$ of Theorem 14 come from compactness.

6. *Points on which the validity depends most.* (i) (1.4): the choice of $x_0$ and of the first doubling scale; it makes the sums in $I_1$, $I_2$ geometric. (ii) (2.3) for $\rho_k\to\infty$. (iii) Lemma 3.2(b): $0\in\operatorname{supp}\nu$ for the limit law; it turns the inequality from Fatou's lemma into the equality (3.6). (iv) (3.8), where only balls with $\nu(B(0,12\rho))\le\mathsf M$ are used, since $\mu_j$ is not doubling. (v) The measures of the limit law satisfy only moment bounds, not (G1); (G1) is obtained in Lemma 4.2 and at the end of Section 5. (vi) Lemma 5.1.

7. *Not checked:* novelty and literature. No numerical experiments.
