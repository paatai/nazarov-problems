Curated by Paata Ivanisvili

# Blind reconstruction A of `targets/reflectionless-higher-codimension`, level 1

Statements file: `blind_statements_A.md`, md5 `8ec464d61303c1550ce2b56650b7b4de`. Tuesday 22 December 2026, start 03:23 PT. In this folder I opened only that file. I did not open the hints file, the other files and folders that the task forbids, or the git history. The proofs of the claims are my own; from outside I use only the black boxes (BB1)–(BB4) as they are stated there. Programs: `code_blind_A/`.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Proposition 0 (a), (b), (c) | **VALID**, complete proof | Section 1 |
| Theorem 1 | **VALID**, complete proof (uses BB1 for the equality case) | Section 2 |
| Theorem 2, with (i), (ii) | **VALID**, complete proof | Section 3 |
| Theorem 3, with (i), (ii) | **VALID**, complete proof (uses BB2) | Section 4 |
| Theorem 4 (i), (ii), also for general $d$ | **VALID**, complete proof (uses BB1, BB2) | Section 5 |
| Theorem 5, with (i), (ii), (iii) | **VALID**, complete proof (uses BB3; (iii) also BB2); a lower bound $u(y)\ge l\cdot y-C$ on $\Sigma$ is already enough | Section 6, 10.1 |
| Theorem 6, with (a), (b), (c) | **VALID**, complete proof; the first statement ($\mu(S)=H^n(S)=0$, porosity) holds for **all** pairs $2\le n\le d-1$ | Section 7, 7.4 |
| Theorem 7 (a), (b) | **VALID**, complete proof; the last constant can be taken to be $1$ | Section 8 |

No correction of the statements is necessary. I did not need the hints. Possible strengthenings that come out of the proofs: 7.4 and Section 10. Literature: Section 11.

**Main ideas.** *Theorem 2:* let $T$ be a mass-minimizing $(n+1)$-chain modulo 2 with $\partial T=[A]+Y$. A mollification $u_\varepsilon$ of $u$ is subharmonic on $T$. The first variation of $T$ bounds $\int_T\operatorname{tr}_TD^2u_\varepsilon$ by $L\,M(Y)+o(1)$, and the corner of $u$ along $\mathrm{Reg}$ bounds it from below by $c\,H^n(A)$. *Theorem 5:* insert $\nu=\chi\mu$ with a logarithmic cut-off $\chi$ into (BB3). For reflectionless $\mu$ this gives the *exact* inequality $\int_\Sigma(u(y)-u(x)-l\cdot(y-x))\,|y-x|^{-n-1}d\mu(y)\le0$ if the integrand is nonnegative; the boundary terms at the scales $0$ and $\infty$ vanish because the blow-ups and blow-downs are cones. *Theorem 6:* the slices of $[\Sigma]$ by the level sets of $u$ vanish, so the level sets of $u$ are cycles; by Theorem 2 there are only finitely many of them, $u$ attains its minimum on $\Sigma$, and Theorem 5 applies.

---

## 1. Preliminaries; Proposition 0

### 1.1 Conventions
$\mathcal R=\mathrm{Refl}(d,n,c_0,C_0)$, $2\le n\le d-1$. $C,c$ are positive constants that depend only on $d,n,c_0,C_0$ unless something else is said. For n-AD-regular $\mu$: $\mu(B(X,r))\le2^nC_0r^n$ for all $X\in\mathbb R^d$; $cH^n|_\Sigma\le\mu\le CH^n|_\Sigma$; $\Sigma$ is a Lebesgue null set; and
$$\int_{B(X,r)}|X-y|^{1-n}d\mu(y)\le Cr,\qquad\int_{|y-X|>r}|X-y|^{-n-1}d\mu(y)\le\frac Cr\qquad(X\in\mathbb R^d).\tag{1.1}$$
For $|x|\le\frac12|y|$: $|K(x-y)-K(-y)|\le C|x||y|^{-n-1}$ and $|\Phi(x-y)-\Phi(-y)-x\cdot K(-y)|\le C|x|^2|y|^{-n-1}$. (1.2)

A *blow-up* of $\mu$ at $x\in\Sigma$ is a weak limit of $\mu_{x,r_j}$, $r_j\to0$. $\mathcal R$ is invariant under $\mu\mapsto\mu_{x,r}$ ($x\in\mathbb R^d$, $r>0$), and by (BB2) blow-ups and blow-downs exist along subsequences and belong to $\mathcal R$, with convergence of the supports. $\mathrm{Lip}_c$ denotes the Lipschitz functions with compact support.

### 1.2 Proposition 0(a)
Let $f$ be as in the definition of reflectionless measures, $N\ge4$, $E=B(0,N)$. As $c(y)=K(-y)$ for $|y|\ge2$, $K$ is odd and $\int f\,d\mu=0$, we have, by Fubini and (1.2),
$$\int_{|y|\ge N}\!\int[K(y-x)-K(y)]f(x)\,d\mu(x)d\mu(y)=-\int f(x)\int_{E^c}[K(x-y)-c(y)]\,d\mu(y)d\mu(x).$$
So $\langle R(f\mu),1\rangle=-\Lambda(f)$ (the last term of $\Lambda(f)$ is $0$). Hence $\mu$ is reflectionless iff the linear map $\Lambda:\mathrm{Lip}_c\to\mathbb R^d$ vanishes on the kernel of $\varphi\mapsto\int\varphi\,d\mu$, that is, iff $\Lambda(\varphi)=A\int\varphi\,d\mu$ with $A=\Lambda(\varphi_0)/\int\varphi_0d\mu$ for one $\varphi_0$ with $\int\varphi_0d\mu\ne0$. $A$ is unique. $\square$

For a Lipschitz vector field $\varphi:\mathbb R^d\to\mathbb R^d$ with compact support we add the identities for the components: for $\mu\in\mathcal R$ and a ball $E$ containing a neighbourhood of $\operatorname{supp}\varphi$,
$$\tfrac12\iint_{E\times E}K(x-y)\cdot(\varphi(x)-\varphi(y))\,d\mu d\mu+\int\varphi(x)\cdot\int_{E^c}[K(x-y)-c(y)]\,d\mu(y)d\mu(x)=\Big(A+\int_Ec\,d\mu\Big)\cdot\int\varphi\,d\mu.\tag{1.3}$$

### 1.3 Proposition 0(b)
The integral defining $u$ converges absolutely by (1.1), (1.2), and $u$ is continuous. Its distributional gradient is the function
$$\nabla u(X)=\int[K(X-y)-c(y)]\,d\mu(y)-A,\tag{1.4}$$
which is locally integrable since $n<d$; for $X\notin\Sigma$ the integral converges absolutely. For $x\in\Sigma$, $\delta>0$ put
$$V(x,\delta)=\int_{|y-x|\ge\delta}[K(x-y)-c(y)]\,d\mu(y)-\int_{|y-x|<\delta}c\,d\mu-A .$$
**(1.5)** $|V(x,\delta)|\le C$. *Proof.* Let $\varphi(y)=(1-|y-x|/\delta)_+$; $\int\varphi\,d\mu\ge c\delta^n$. As $K$ is odd,
$$0=\Lambda(\varphi)-A\int\varphi\,d\mu=\int\varphi(x')V(x',\delta)\,d\mu(x')+\tfrac12\iint_{|x'-y|<\delta}K(x'-y)(\varphi(x')-\varphi(y))\,d\mu d\mu .$$
The last term is at most $C\delta^{-1}\cdot\delta\cdot\delta^n$ by (1.1). For $x'\in\Sigma\cap B(x,\delta)$ we have $|V(x',\delta)-V(x,\delta)|\le C$: the integrands differ by at most $C\delta|y-x|^{-n-1}$ for $|y-x|\ge4\delta$, and are at most $\delta^{-n}$ for $|y-x|<4\delta$. So $|V(x,\delta)|\int\varphi\,d\mu\le C\delta^n$. $\square$

If $X\notin\Sigma$, $x\in\Sigma$ is a nearest point and $\delta=|X-x|$, the same comparison gives $|\nabla u(X)-V(x,\delta)|\le C$. So $|\nabla u|\le L$ off the null set $\Sigma$, and the continuous function $u$ is Lipschitz with the constant $L$.

*Flat measures.* Let $\mu=\kappa H^n|_P$. For $x\in P$ let $k(x)=\int[K(x-y)1_{|y-x|\ge1}-c(y)]d\mu(y)$. Since $\int_{P\cap B(x,R)\setminus B(x,1)}K(x-y)d\mu(y)=0$ and $\mu(B(x,R)\triangle B(x',R))\le C|x-x'|R^{n-1}$, we get $k(x)=k(x')=:k_0$ for $x,x'\in P$. Also $\frac12\iint_{\delta<|x-y|<1}K(x-y)(\varphi(x)-\varphi(y))d\mu d\mu=\int\varphi(x)\int_{\delta<|x-y|<1}K(x-y)d\mu(y)d\mu(x)=0$. With $\delta\to0$: $\Lambda(\varphi)=k_0\int\varphi\,d\mu$, so $\mu$ is reflectionless and $A=k_0$. For $X=x+h\mathbf n$, $x\in P$, $\mathbf n\perp P$ a unit vector, $h>0$, (1.4) gives
$$\nabla u(X)=\int[K(X-y)-K(x-y)1_{|y-x|\ge1}]d\mu(y)=\lim_{R\to\infty}\int_{P\cap B(x,R)}K(X-y)\,d\mu(y)=\kappa h\mathbf n\int_{\mathbb R^n}\frac{dy}{(h^2+|y|^2)^{(n+1)/2}}=b\kappa\mathbf n .$$
So $u=b\kappa\operatorname{dist}(\cdot,P)+\mathrm{const}$. $\square$

### 1.4 Scaling and limits of potentials
**Lemma 1.1.** Let $\mu\in\mathcal R$ with potential $u$. (i) For $x_0\in\mathbb R^d$, $r>0$, $X\mapsto u(x_0+rX)/r$ is a potential of $\mu_{x_0,r}$. (ii) Let $\mu_j\to\mu$ weakly, $\mu_j\in\mathcal R$, $0\in\operatorname{supp}\mu_j$, and let $u_j,u$ be the potentials with $u_j(0)=u(0)=0$. Then $u_j\to u$ locally uniformly, and $A_j\to A$. (iii) If $0\in\Sigma$, then for all $y$ and $\delta>0$
$$u(y)-u(0)=\int_{|z|<\delta}[\Phi(y-z)-\Phi(-z)]d\mu(z)+\int_{|z|\ge\delta}[\Phi(y-z)-\Phi(-z)-y\cdot K(-z)]d\mu(z)+y\cdot V(0,\delta).\tag{1.6}$$
So $V(0,\delta)=V_1(\mu_{0,\delta})$, where $V_1(\nu)$ denotes $V(0,1)$ for the measure $\nu$; and $V_1(\mu_j)\to V_1(\mu)$ in (ii) if $\mu(\partial B(0,1))=0$.

*Proof.* (i) With $y=x_0+rY$ in (1.4) the gradient of $u(x_0+rX)/r$ is $\int[K(X-Y)-c(Y)]d\mu_{x_0,r}(Y)-A'$, $A'=A+\int[r^nc(x_0+rY)-c(Y)]d\mu_{x_0,r}(Y)$ (the integral converges absolutely by (1.2)). The same substitution in $\Lambda(\varphi)=A\int\varphi\,d\mu$ shows that $A'$ is the vector of $\mu_{x_0,r}$. (ii) The $u_j$ are Lipschitz with the constant $L$. Let $X\notin\Sigma$. Then $\int[K(X-y)-c(y)]d\mu_j\to\int[K(X-y)-c(y)]d\mu$, because the supports converge and the tails are uniformly small; and $|\nabla u_j(X)|\le L$. So $(A_j)$ is bounded. If $A_j\to A'$ along a subsequence, then $\Lambda_j(\varphi)\to\Lambda(\varphi)$ (the kernel $K(x-y)(\varphi(x)-\varphi(y))$ is $O(|x-y|^{1-n})$, uniformly integrable), so $\Lambda(\varphi)=A'\int\varphi\,d\mu$ and $A'=A$. Hence $\nabla u_j\to\nabla u$ off $\Sigma$, boundedly; so $u_j\to u$. (iii) is the definition of $u$, sorted by the linear terms in $y$. (1.6) for all $y$ determines $V(0,\delta)$, and it is invariant under scaling by (i). The last statement follows from $A_j\to A$. $\square$

**Lemma 1.2.** If $\nu\in\mathcal R$ is invariant under the translations by $se$, $s\in\mathbb R$, $|e|=1$, then $u_\nu(X+se)=u_\nu(X)$.

*Proof.* $\nu=\nu'\otimes ds$ with a measure $\nu'$ on $e^\perp$. For $\eta>0$ let $K_\eta(x)=x(|x|^2+\eta^2)^{-(n+1)/2}$. For $X,X'\in\mathbb R^d$ the integral $\int e\cdot[K_\eta(X-y)-K_\eta(X'-y)]d\nu(y)$ converges absolutely, and $\int_{\mathbb R}e\cdot K_\eta(X-y'-se)ds=0$ since the integrand is odd about $s=X\cdot e$ and $O(|s|^{-n})$, $n\ge2$. So $k_\eta=\int e\cdot[K_\eta(X-y)-c(y)]d\nu(y)$ does not depend on $X\in\mathbb R^d$; for $X\notin\operatorname{supp}\nu$ it converges to $k=\int e\cdot[K(X-y)-c(y)]d\nu(y)$ as $\eta\to0$. Replacing $K$ by $K_\eta$ in $\Lambda$ (all integrals then converge absolutely and $K_\eta$ is odd) gives $e\cdot\Lambda_\eta(\varphi)=k_\eta\int\varphi\,d\nu$, and $\Lambda_\eta(\varphi)\to\Lambda(\varphi)$. So $e\cdot A_\nu=k$ and $e\cdot\nabla u_\nu=k-e\cdot A_\nu=0$ off $\operatorname{supp}\nu$. $\square$

### 1.5 Regular points; Proposition 0(c)
**Lemma 1.3.** Let $x_0\in\mathrm{Reg}$. There are $r>0$ and a plane $P$ such that $\Sigma\cap B(x_0,r)\subset\mathrm{Reg}$, and $\Sigma\cap B(x_0,r)$ is the graph over an open subset of $P$ of a $C^1$ function with a small Lipschitz constant. If $\mu_j\to\mu$ in $\mathcal R$, then for large $j$ the same holds for $\mu_j$ in $B(x_0,r)$ with the same $P$, $r$ and bound, and the functions converge uniformly.

*Proof.* Let $\epsilon_1$ be as in (BB2) and $e(x,s)=\sup_{R\ge s}(s/R)^{1/2}E(x,R)$. As $E\le C$ and $E(x_0,R)\to0$ for $R\to0$, $e(x_0,s)\to0$ for $s\to0$. Moreover $e(x,s)\le Ce(x_0,2s)$ for $|x-x_0|\le s$. So there is $s_0$ with $e(x,s_0)\le\epsilon_1$ for all $x\in\Sigma\cap B(x_0,s_0)$, hence $E(x,s)\le C(s/s_0)^{1/2}$ for these $x$ and $s\le s_0$; in particular they are regular. For $\mu_j$ the same is true for large $j$, because $E_{\mu_j}(x,R)$ is controlled by $E_\mu(x_0,2R)$ for $R$ in a bounded range and $(s/R)^{1/2}C$ is small for large $R$.
Let $\alpha=\frac1{n+2}$. If $P_{x,s}$ is a minimizing plane and $y\in\Sigma\cap B(x,s/2)$ has distance $\tau s$ from $P_{x,s}$, then $B(y,\tau s/2)$ has mass $\ge c(\tau s)^n$; so $\tau^{n+2}\le CE(x,s)^2$ and
$$\operatorname{dist}(y,P_{x,s})\le Cs(s/s_0)^\alpha .$$
If $\eta=\eta(d,n,c_0,C_0)>0$ is small, $\Sigma\cap B(x,s/4)$ is not contained in the $\eta s$-neighbourhood of an $(n-1)$-plane: otherwise it could be covered by $C\eta^{1-n}$ balls of radius $C\eta s$, and $c_0(s/4)^n\le C\eta s^n$. So $\Sigma\cap B(x,s/4)$ contains $n+1$ points that span an $n$-plane in a quantitative way and are within $Cs(s/s_0)^\alpha$ of $P_{x,s}$ and of $P_{x,s/2}$, and the angle between $P_{x,s}$ and $P_{x,s/2}$ is at most $C(s/s_0)^\alpha$. Hence $P_{x,s}$ converges to a plane $P_x\ni x$, $\operatorname{dist}(y,P_x)\le C|y-x|(|y-x|/s_0)^\alpha$ for $y\in\Sigma\cap B(x,s_0/4)$, and the angle between $P_x$ and $P_{x'}$ is at most $C(|x-x'|/s_0)^\alpha$. Therefore, for small $r_1=cs_0$, the projection $\pi$ to $P=P_{x_0}$ is injective on $\Sigma\cap\bar B(x_0,r_1)$, and this set is the graph of a function on $\pi(\Sigma\cap\bar B(x_0,r_1))$ with a small Lipschitz constant and with the continuous "derivative" $P_x$.
*No holes.* Let $p\in P\cap B(x_0,r_1/8)$ and suppose that $p\notin\pi(\Sigma\cap\bar B(x_0,r_1))$. Let $\pi(y)$ be a nearest point of this compact set, $e$ the direction from $\pi(y)$ to $p$. Then $|y-x_0|<r_1$. A blow-up of $\mu$ at $y$ is contained in the linear plane parallel to $P_y$, and in $\{\pi(Y)\cdot e\le0\}$. By (BB2) it is flat, so its support is the whole plane; since $P_y$ is close to $P$ this is a contradiction. So the graph is defined over $P\cap B(x_0,r_1/8)$, and it is $C^1$. The statement on $\mu_j$ follows from the uniform estimates and the convergence of the supports. $\square$

*Proof of Proposition 0(c).* By Lemma 1.3 $\mathrm{Reg}$ is relatively open in $\Sigma$, so $S$ is closed, and $\mathrm{Reg}$ is an $n$-dimensional $C^1$ submanifold. Let $x\in\mathrm{Reg}$. Every blow-up of $\mu$ at $x$ is supported in the linear plane $P^0_x$ parallel to $P_x$, so it is $\kappa H^n|_{P^0_x}$, $\kappa\in[c,C]$, by (BB2). By Lemma 1.1 and 1.3, along the corresponding sequence,
$$\frac{u(x+sX)-u(x)}s\to b\kappa\operatorname{dist}(X,P_x^0)\quad\text{locally uniformly in }X.\tag{1.7}$$
So $u(y)-u(x)=o(|y-x|)$ for $y\in\Sigma$, $y\to x$. Hence $u\circ\gamma$ has the derivative $0$ for every $C^1$ curve $\gamma$ in $\mathrm{Reg}$, and $u$ is constant on the connected neighbourhoods of Lemma 1.3. $\square$

**Remark 1.4.** (i) $x\in\Sigma$ is regular iff all blow-ups at $x$ are flat (if $E(x,s_j)\ge\epsilon$, $s_j\to0$, a subsequence of $\mu_{x,s_j}$ has a limit that is not flat). (ii) Limits of singular points are singular: if $\mu_j\to\mu$ in $\mathcal R$, $x_j\in S(\mu_j)$, $x_j\to x$, then $x\in S(\mu)$ (Lemma 1.3). (iii) If $\mu$ has one blow-down that is flat, then $\mu$ is flat (BB2).

---

## 2. Theorem 1
$D^2\Phi(z)=|z|^{-n-1}I-(n+1)|z|^{-n-3}z\otimes z$. For $\dim E=n+1$ its trace on $E$ is $(n+1)|z|^{-n-3}(|z|^2-|z_E|^2)=(n+1)|z_{E'}|^2|z|^{-n-3}$. For $X\notin\Sigma$ we may differentiate under the integral, since $|D^2\Phi(z)|\le C|z|^{-n-1}$. This is the formula in the theorem.

*Subharmonicity.* Let $F=X_0+E$. For every $y\in\mathbb R^d$ the function $X\mapsto\Phi(X-y)$ is subharmonic on $F\cong\mathbb R^{n+1}$: if $y\notin F$ it is smooth with nonnegative Laplacian; if $y\in F$ it is $-\frac1{n-1}|X-y|^{1-n}$, a negative multiple of the Newtonian kernel in dimension $n+1$. So the functions $u_R(X)=\int_{B(0,R)}[\Phi(X-y)-(1-\zeta(|y|))\Phi(-y)-X\cdot c(y)]d\mu(y)-A\cdot X$ are continuous and satisfy the mean value inequality on $F$ (Fubini), and $u_R\to u$ locally uniformly. So $u|_F$ is subharmonic.

*Equality.* If the integral is $0$ for one $X$ and $E$, then $(X-y)_{E'}=0$ for all $y\in\Sigma$, that is, $\Sigma\subset X+E$. By Proposition 0(a) and 1.4(i) the property of being reflectionless is invariant under isometries, and it can be tested with functions on $X+E$. So $\mu$ is a measure in $\mathrm{Refl}(n+1,n,c_0,C_0)$ on the space $X+E\cong\mathbb R^{n+1}$, and it is flat by (BB1). (For $d=n+1$ both sides of the formula are $0$, and $\mu$ is flat by (BB1).) $\square$

---

## 3. Theorem 2
### 3.1 Mollification
Let $\rho\in C_c^\infty(B(0,1))$ be radial, $\rho>0$ in $B(0,1)$, $\int\rho=1$, $\rho_\varepsilon=\varepsilon^{-d}\rho(\cdot/\varepsilon)$, $u_\varepsilon=u*\rho_\varepsilon$. Then $|\nabla u_\varepsilon|\le L$, and $\operatorname{tr}_ED^2u_\varepsilon\ge0$ on $\mathbb R^d$ for every $(n+1)$-dimensional subspace $E$, because $u$ is subharmonic on all planes parallel to $E$.

**(3.1)** *At regular points.* Let $x\in\mathrm{Reg}$. Then $\nabla u_\varepsilon(x)\to0$ and $\liminf_{\varepsilon\to0}\ \inf_{|X|\le1/2}\ \inf_E\ \varepsilon\operatorname{tr}_ED^2u_\varepsilon(x+\varepsilon X)\ge c_1>0$, $c_1$ depending only on $d,n,c_0,C_0$.

*Proof.* By (1.7), along a subsequence, $\varepsilon^{-1}(u_\varepsilon(x+\varepsilon X)-u(x))\to w(X)=(b\kappa\operatorname{dist}(\cdot,P_x^0)*\rho)(X)$ with all derivatives, uniformly on compact sets. $w$ is even, so $\nabla w(0)=0$. $w$ is a function of the component $X^\perp\in(P_x^0)^\perp$. The convex function $|X^\perp|$ on $\mathbb R^{d-n}$ has the second derivatives $(I-\hat X\otimes\hat X)/|X|$ if $d-n\ge2$, and $2\delta_0$ if $d-n=1$; since $\rho>0$ in $B(0,1)$, $D^2w(X)\ge c_1I$ on $(P_x^0)^\perp$ for $|X|\le\frac12$, and $D^2w$ vanishes on $P^0_x$. If $e_1,\dots,e_{n+1}$ is an orthonormal basis of $E$, then $\operatorname{tr}_ED^2w\ge c_1\sum|e_i^\perp|^2=c_1(n+1-\sum|\pi_{P_x^0}e_i|^2)\ge c_1$, because $\sum_i|\pi_{P_x^0}e_i|^2\le\dim P_x^0=n$. $\square$

### 3.2 The inequality
Let $A\subset\mathrm{Reg}$ be a bounded Borel set, $Y$ a rectifiable $n$-chain modulo 2 with compact support, $\partial Y=\partial[A]$. Then $Z=[A]+Y$ is a rectifiable cycle with compact support, carried by the set $A\triangle Y$. By (BB4) there is a mass-minimizing $(n+1)$-chain $T$ modulo 2 with $\partial T=Z$; it has compact support and finite mass, and it is rectifiable.

**First variation.** *For every $C^1$ vector field $X$: $\ \big|\int_T\operatorname{div}_TX\,dH^{n+1}\big|\le\int_{A\triangle Y}|X|\,dH^n$.* Let $\psi_s$ be the flow of $X$ (cut off far away). The chain $\psi_{s\#}T+\psi_\#([0,s]\times Z)$ has the boundary $\psi_{s\#}Z+(\psi_{s\#}Z+Z)=Z$, because $\partial Z=0$. So $M(T)\le M(\psi_{s\#}T)+M(\psi_\#([0,s]\times Z))\le M(T)+s\int_T\operatorname{div}_TX+s\int_{A\triangle Y}|X|dH^n+O(s^2)$. Divide by $s$, let $s\to0$, and use $-X$ too.

With $X=\nabla u_\varepsilon$ and $\operatorname{div}_T\nabla u_\varepsilon=\operatorname{tr}_{T_yT}D^2u_\varepsilon\ge0$ we get
$$0\le\int_T\operatorname{tr}_TD^2u_\varepsilon\,dH^{n+1}\le\int_{A\setminus Y}|\nabla u_\varepsilon|\,dH^n+L\,M(Y).\tag{3.2}$$
By (3.1) and dominated convergence the first term on the right tends to $0$.

**Lower bound.** *For $H^n$-almost every $x\in A\setminus Y$: $\ H^{n+1}(T\cap B(x,r))\ge cr^{n+1}$ for all sufficiently small $r$.* For almost every such $x$, $H^n(Y\cap B(x,r))+H^n((\Sigma\setminus A)\cap B(x,r))=o(r^n)$. For almost every $s$ the slice $\sigma_s=\partial(T\llcorner B(x,s))+Z\llcorner B(x,s)$ is a rectifiable $n$-chain, $\int_0^rM(\sigma_s)ds\le M(T\llcorner B(x,r))$, and $\sigma_s+Z\llcorner B(x,s)$ is a cycle. Let $\pi$ be the projection to $P_x$. The image of this cycle is an $n$-cycle with compact support in an $n$-plane, so it is $0$ (constancy theorem), and
$$M(\sigma_s)\ge M(\pi_\#\sigma_s)=M(\pi_\#(Z\llcorner B(x,s)))\ge H^n(\pi(\Sigma\cap B(x,s)))-o(s^n)\ge cs^n,$$
since $\Sigma$ is a $C^1$ graph over $P_x$ near $x$. Integrate over $s$.

With (3.1): $h_\varepsilon(x):=\varepsilon^{-n}\int_{T\cap B(x,\varepsilon/2)}\operatorname{tr}_TD^2u_\varepsilon\,dH^{n+1}$ satisfies $\liminf_{\varepsilon\to0}h_\varepsilon(x)\ge c$ for almost every $x\in A\setminus Y$. By Fatou's lemma, Fubini's theorem and $H^n(A\cap B(y,\varepsilon/2))\le C\varepsilon^n$,
$$c\,H^n(A\setminus Y)\le\liminf_{\varepsilon\to0}\int_{A\setminus Y}h_\varepsilon\,dH^n\le C\liminf_{\varepsilon\to0}\int_T\operatorname{tr}_TD^2u_\varepsilon\,dH^{n+1}\le CL\,M(Y).$$
So $H^n(A)\le H^n(A\setminus Y)+M(Y)\le C\,M(Y)$. $\square$

### 3.3 The consequences
(i) A non-empty compact relatively open $A\subset\Sigma$ with $A\subset\mathrm{Reg}$ is a compact $C^1$ manifold without boundary. So $\partial[A]=0$, and $Y=0$ gives $H^n(A)=0$, a contradiction.

(ii) $A$ is a $C^1$ submanifold that is relatively closed in $B(y,r)$, so $\partial[A]=0$ in $B(y,r)$. This is all we use:

**Lemma 3.1.** Let $A\subset\mathrm{Reg}$ be a Borel set with $\partial[A]=0$ in the open ball $B(y,r)$ ($r\le\infty$), and $H^n(A\cap B(y,s))>0$ for all $s>0$. Then $H^n(A\cap B(y,s))\ge cs^n$ for $0<s<r$.

*Proof.* Let $m(s)=H^n(A\cap B(y,s))$. For almost every $s<r$, $\partial[A\cap B(y,s)]$ is the slice of $[A]$, of mass at most $m'(s)$. By the isoperimetric inequality for $(n-1)$-cycles, $n-1\ge1$, there is a rectifiable $Y_s$ with compact support, $\partial Y_s=\partial[A\cap B(y,s)]$ and $M(Y_s)\le Cm'(s)^{n/(n-1)}$. By 3.2, $m(s)\le Cm'(s)^{n/(n-1)}$. So $(m^{1/n})'\ge c$ almost everywhere, and $m^{1/n}$ is increasing. $\square$

---

## 4. Theorem 3
Let $E$ be the linear space parallel to $F$, $N'=n+1\ge3$ its dimension. $v_1=v1_O$ is nonnegative, Lipschitz and subharmonic on $F$; $h$ too; $v_1h=0$; both are not constant ($O\ne F$ since $h\not\equiv0$). Choose $X_0\in\partial O$; $v_1(X_0)=h(X_0)=0$. By the monotonicity formula of Alt, Caffarelli and Friedman,
$$J(r)=r^{-4}\int_{B_r(X_0)}\frac{|\nabla v_1|^2}{|X-X_0|^{N'-2}}dX\int_{B_r(X_0)}\frac{|\nabla h|^2}{|X-X_0|^{N'-2}}dX$$
is nondecreasing. It is bounded, since the gradients are bounded, and positive for large $r$. Let $J_\infty=\lim_{r\to\infty}J(r)\in(0,\infty)$. Let $x_0\in\Sigma$ and choose $R_j\to\infty$ such that $\mu_{x_0,R_j}\to\mu_\infty$, $v_1(X_0+R_jX)/R_j\to V$ and $h(X_0+R_jX)/R_j\to H$ locally uniformly on $E$. For nonnegative subharmonic functions with bounded gradients locally uniform convergence implies strong convergence in $W^{1,2}_{loc}$: $\int\eta|\nabla v|^2=\frac12\int v^2\Delta\eta-\int\eta v\,d(\Delta v)$, and the right-hand side converges. So the functional $J$ of the pair $(V,H)$ is constantly $J_\infty>0$. By the equality case of the monotonicity formula there are a unit vector $e\in E$ and $\alpha,\alpha'>0$ with $V=\alpha(X\cdot e)_+$, $H=\alpha'(X\cdot e)_-$.
Let $u_\infty$ be the potential of $\mu_\infty$ with $u_\infty(0)=0$ and $\ell$ the linear part of $q$. If $X\in E$, $X\cdot e>0$, then $V(X)>0$, so $X_0+R_jX\in O$ for large $j$, and by Lemma 1.1
$$\alpha X\cdot e=V(X)=\lim_j\frac{v(X_0+R_jX)}{R_j}=u_\infty(X)+\ell(X).$$
So $u_\infty$ is affine on the open half-space $\{X\cdot e>0\}$ of $E$. $\operatorname{supp}\mu_\infty$ has measure $0$ in $E$. So there is $X\notin\operatorname{supp}\mu_\infty$ in this half-space, and $\operatorname{tr}_ED^2u_\infty(X)=0$. By Theorem 1 $\mu_\infty$ is flat, and by (BB2) $\mu$ is flat.

(i) If $O,O'$ are two components of $\{v>0\}$ in $F$, take $h=v1_{O'}$. (ii) Let $v\le m_0$ on the half-space $\{(X-X_1)\cdot e_1>0\}$ of $F$. If $\{X\in F:v>m_0\}\ne\emptyset$, let $O$ be one of its components and $h=((X-X_1)\cdot e_1)_+$; then $h=0$ on $O$, and we apply the theorem to $v-m_0=u+(q-m_0)$. If $v\le m_0$ on $F$, let $\mu_\infty$ be a blow-down at $x_0\in\Sigma$. Then $u_\infty+\ell\le0$ on $E$ with equality at $0$. By the maximum principle $u_\infty+\ell=0$ on $E$, so $\operatorname{tr}_ED^2u_\infty=0$ off the support, and $\mu_\infty$ and $\mu$ are flat as before. $\square$

(The equality case: for almost every $r$, equality holds in the Friedland–Hayman inequality, so the traces on $\partial B_r$ are multiples of $(X\cdot e_r)_\pm$, and in the Cauchy–Schwarz inequality, so $\partial_rV=V/r$. Hence $V$ is homogeneous of degree one. See, e.g., Petrosyan–Shahgholian–Uraltseva, *Regularity of free boundaries in obstacle-type problems*, Theorems 2.4 and 2.9.)

---

## 5. Theorem 4
If $d=n+1$, $\mu$ is flat by (BB1) and there is nothing to prove. Let $d\ge n+2$ and assume that all measures in $\mathrm{Refl}(d-1,n,c_0,C_0)$ are flat; for $d=n+2$ this is (BB1).

(i) Let $z\in\Sigma\cap\partial B$, $B=B(z+\varrho e,\varrho)$, $|e|=1$. For $y\in\Sigma$, $|y-z-\varrho e|\ge\varrho$, that is, $(y-z)\cdot e\le\frac{|y-z|^2}{2\varrho}$. By (BB2) $\int_{B(z,\varrho)}|(y-z)\cdot e||y-z|^{-n-1}d\mu(y)<\infty$. So the integral over $B(z,s)$ tends to $0$ as $s\to0$. It is invariant under scaling, $\int_{B(0,R)}|y\cdot e||y|^{-n-1}d\mu_{z,s}=\int_{B(z,sR)}|(y-z)\cdot e||y-z|^{-n-1}d\mu$, and lower semicontinuous under weak convergence. So for a blow-up $\mu_0$ of $\mu$ at $z$ we get $\int_{B(0,R)}|y\cdot e||y|^{-n-1}d\mu_0=0$ for all $R$. So $\operatorname{supp}\mu_0\subset e^\perp$, $\mu_0\in\mathrm{Refl}(d-1,n,c_0,C_0)$ is flat, and $z$ is regular by Remark 1.4.

(ii) If $\Sigma\subset\{y\cdot e\le a\}$, the second condition holds with $\omega(t)=|a|/t$. Let $y\cdot e\le\omega(|y|)|y|$ on $\Sigma$, $x_0\in\Sigma$, and let $\mu_\infty$ be a blow-down of $\mu$ at $x_0$. Then $y\cdot e\le0$ on $\operatorname{supp}\mu_\infty$. So the fact from (BB2) used in (i) holds for $\mu_\infty$ at $z=0$ with every $\varrho>0$, and $\int_{\mathbb R^d}|y\cdot e||y|^{-n-1}d\mu_\infty\le C$. So the integral over $\{|y|>R\}$ tends to $0$ as $R\to\infty$, and every blow-down $\mu_{\infty\infty}$ of $\mu_\infty$ at $0$ is supported in $e^\perp$, as in (i); so it is flat. By a diagonal argument $\mu_{\infty\infty}$ is a blow-down of $\mu$ at $x_0$. By (BB2) $\mu$ is flat. $\square$

---

## 6. Theorem 5
In this section $(n,d)$ is good. We may translate and assume $x=0\in\Sigma$, $u(0)=0$. For $y,z\ne0$ put $p=|y|$, $q=|z|$, $r=|y-z|$ and
$$b(y,z)=p^{-n-1}(r^{1-n}-q^{1-n})+(n-1)K(y)\cdot K(y-z)=(n-1)|y|^{-n-1}\big\{y\cdot K(y-z)-[\Phi(y-z)-\Phi(-z)]\big\},\tag{6.1}$$
$$B(y,z)=b(y,z)+b(z,y),\qquad D(y,z)=b(y,z)-b(z,y).$$
$B$ is the kernel $B_0(y,z)$ of (BB3). $b,B,D$ are homogeneous of degree $-2n$.

### 6.1 Estimates
If $q\le\frac p2$ then $|b(y,z)|+|b(z,y)|\le C(p^{-n-1}q^{1-n}+p^{-2n})$: for $b(y,z)$ this is clear, and for $b(z,y)=q^{-n-1}[r^{1-n}-p^{1-n}+(n-1)z\cdot K(z-y)]$ the bracket is the second-order Taylor remainder of $|\cdot-y|^{1-n}$ between $z$ and $0$, $O(q^2p^{-n-1})$. By symmetry the same holds with $p,q$ exchanged. If $\frac p2\le q\le2p$, then $|B|\le Cp^{-n-1}(r^{1-n}+p^{1-n})$, because $|K(y-z)\cdot(K(y)-K(z))|\le Cr^{1-n}p^{-n-1}$, and $|D|\le Cp^{-n}r^{-n}$. Hence for AD-regular $\mu$ and $k\in\mathbb Z_{\ge0}$
$$\int_{k\le|\log(|z|/|y|)|<k+1}\big(|B(y,z)|+\min\{1,\tfrac{|y-z|}{|y|}\}|D(y,z)|\big)d\mu(z)\le Ce^{-k}|y|^{-n}.\tag{6.2}$$

### 6.2 An identity for $Q_0(\chi\mu)$
Let $\chi(y)=X(\log|y|)$ with a Lipschitz function $X:\mathbb R\to[0,1]$ of compact support. $\nu=\chi\mu$ satisfies the hypotheses of (BB3) at $x=0$.

**Lemma 6.1.** With $f=\chi^2$, $\ \mathcal J(f)=\frac12\iint(f(z)-f(y))D(y,z)\,d\mu(y)d\mu(z)$,
$$Q_0(\chi\mu)=-2(n-1)\int f(y)|y|^{-n-1}u(y)\,d\mu(y)+\mathcal J(f)-\tfrac12\iint(\chi(y)-\chi(z))^2B(y,z)\,d\mu d\mu .\tag{6.3}$$
*Proof.* $f$ is Lipschitz with compact support in $\mathbb R^d\setminus\{0\}$, and $|f(y)-f(z)|\le C_X\min\{1,|y-z|/|y|\}$ for $\frac12|y|\le|z|\le2|y|$. So all integrals in (6.3) converge absolutely by (6.2). By $\chi(y)\chi(z)=\frac12(f(y)+f(z))-\frac12(\chi(y)-\chi(z))^2$ and the symmetry of $B$,
$$Q_0(\chi\mu)=\iint f(y)B(y,z)\,d\mu d\mu-\tfrac12\iint(\chi(y)-\chi(z))^2B(y,z)\,d\mu d\mu .$$
For $\eta>0$ let $I_\eta=\iint_{|y-z|>\eta}f(y)b(y,z)\,d\mu d\mu$ and $I'_\eta=\iint_{|y-z|>\eta}f(y)b(z,y)\,d\mu d\mu$. By 6.1 both integrals converge absolutely. $I_\eta+I'_\eta\to\iint f(y)B$ as $\eta\to0$. Since $D(z,y)=-D(y,z)$,
$$I'_\eta-I_\eta=-\iint_{|y-z|>\eta}f(y)D(y,z)\,d\mu d\mu=\tfrac12\iint_{|y-z|>\eta}(f(z)-f(y))D(y,z)\,d\mu d\mu\longrightarrow\mathcal J(f).$$
So $\iint f(y)B=2\lim_{\eta\to0}I_\eta+\mathcal J(f)$. To compute $\lim I_\eta$ let $E$ be a large ball about $0$ and $\vartheta=(n-1)fK$, a Lipschitz vector field with compact support. The function $\vartheta(y)\cdot K(y-z)$ is bounded on $\{|y-z|>\eta\}$, so its integral over $\{(y,z)\in E\times E:|y-z|>\eta\}$ is $\frac12\iint K(y-z)\cdot(\vartheta(y)-\vartheta(z))$ over the same set. Hence
$$\lim_{\eta\to0}I_\eta=\iint_{E\times E}\Big\{f(y)p^{-n-1}(r^{1-n}-q^{1-n})+\tfrac12K(y-z)\cdot(\vartheta(y)-\vartheta(z))\Big\}d\mu d\mu+\int f(y)\int_{E^c}b(y,z)\,d\mu(z)d\mu(y).$$
We insert (1.3) for the field $\vartheta(y)=(n-1)f(y)|y|^{-n-1}y$. The result is
$$\int\frac{f(y)}{|y|^{n+1}}\Big\{\int_E(r^{1-n}-q^{1-n})d\mu(z)+(n-1)y\cdot\Big(A+\int_Ec\,d\mu\Big)+\int_{E^c}[r^{1-n}-q^{1-n}+(n-1)y\cdot c(z)]d\mu(z)\Big\}d\mu(y).$$
As $r^{1-n}-q^{1-n}=-(n-1)[\Phi(y-z)-\Phi(-z)]$, the brace is $-(n-1)(u(y)-u(0))$, by the definition of $u$. So $\lim I_\eta=-(n-1)\int f|y|^{-n-1}u\,d\mu$. $\square$

**The functional $\mathcal J$.** Let $f(y)=g(\log|y|)$, $g$ Lipschitz with compact support. Writing $g(\log|z|)-g(\log|y|)$ as an integral of $g'$ we get
$$\mathcal J(f)=\int_{\mathbb R}g'(t)J(t)\,dt,\qquad J(t)=\iint_{|y|<e^t<|z|}D(y,z)\,d\mu(y)d\mu(z)\quad(\text{a.e. }t),\qquad\int_k^{k+1}|J|\,dt\le C.\tag{6.4}$$
Let $H_0(a)=\min\{1,a_+\}$ and $\mathcal J_1(\nu)=\frac12\iint[H_0(\log|z|)-H_0(\log|y|)]D(y,z)\,d\nu d\nu$. By homogeneity $\int_k^{k+1}J\,dt=\mathcal J_1(\mu_{0,e^k})$. By (6.2) $|\mathcal J_1|\le C$ on $\mathcal R$, and $\mathcal J_1$ is continuous under weak convergence in $\mathcal R$: the contributions of $\{|y-z|<\eta\}$ and of small and large $|y|,|z|$ are uniformly small.

**Logarithmic cut-offs.** For $M\in\mathbb N$ let $X_M=1$ on $[-M,M]$, $X_M=0$ off $[-2M,2M]$, linear between, $\chi_M=X_M(\log|\cdot|)$. By (6.2)
$$\iint(\chi_M(y)-\chi_M(z))^2|B|\,d\mu d\mu\le\frac C{M^2}\int_{|\log|y||\le2M}|y|^{-n}d\mu(y)\le\frac CM .\tag{6.5}$$
$g_M=X_M^2$ has $|g_M'|\le\frac2M$, and $g_M'$ has the Lipschitz constant $\frac2{M^2}$ on $[-2M,-M]$ and on $[M,2M]$. So
$$\mathcal J(\chi_M^2)=\sum_{k}g_M'(k)\,\mathcal J_1(\mu_{0,e^k})+O(\tfrac1M),\qquad\sum_k|g_M'(k)|\le C,\tag{6.6}$$
the sum over integers $k\in[-2M,-M)\cup[M,2M)$ (one-sided derivatives at the end points). Finally, by the definition of $V(0,\delta)$, $V(0,\delta)-V(0,\delta')=\int_{\delta\le|y|<\delta'}K(-y)d\mu$; so for every $l\in\mathbb R^d$
$$\int\chi_M^2|y|^{-n-1}\,l\cdot y\,d\mu(y)=l\cdot\int\chi_M^2K\,d\mu=-\int g_M'(t)\,l\cdot V(0,e^t)\,dt .\tag{6.7}$$

### 6.3 Coarse estimate
**From now on let $l\in\mathbb R^d$ and $u(y)\ge l\cdot y$ for all $y\in\Sigma$.** By (6.3), (6.5), (6.6), (6.7) and (1.5)
$$Q_0(\chi_M\mu)+2(n-1)\int\chi_M^2|y|^{-n-1}(u(y)-l\cdot y)\,d\mu(y)\le C(1+|l|).$$
Both terms on the left are nonnegative, the first one by (BB3). Let $M\to\infty$. By (BB3) and Fatou's lemma, for every admissible $\psi$,
$$\int_\Sigma|y|^{-n-1}(u(y)-l\cdot y)\,d\mu(y)<\infty,\qquad\int_0^\infty\Big|\tau^{-n}\int\psi(y/\tau)d\mu(y)\Big|^2\frac{d\tau}\tau<\infty.\tag{6.8}$$

**Lemma 6.2.** Let $t_j\to+\infty$ or $t_j\to-\infty$ and $\mu_{0,e^{t_j}}\to\mu_0$, with the potential $u_0$, $u_0(0)=0$, $\Sigma_0=\operatorname{supp}\mu_0$. Then
(1) $\mu_0(\lambda A)=\lambda^n\mu_0(A)$ for all $\lambda>0$ and Borel sets $A$, so $\mu_0=\rho^{n-1}d\rho\otimes\sigma$ with a finite measure $\sigma$ on $S^{d-1}$; and $\int\theta\,d\sigma(\theta)=0$; (2) $u_0(y)=l\cdot y$ on $\Sigma_0$; (3) $\Sigma_0\subset l^\perp$; (4) $l\cdot V_1(\mu_0)=0$; (5) $\mathcal J_1(\mu_0)=0$.

*Proof.* (1) The function $t\mapsto e^{-nt}\int\psi(e^{-t}y)d\mu(y)$ is bounded and uniformly continuous, and its square is integrable over $\mathbb R$. So it tends to $0$ for $t\to\pm\infty$, and $\int\psi(y/\tau)d\mu_0=0$ for all $\tau>0$ and all admissible $\psi$. (1) is the rigidity statement in (BB3) ($\mu_0(\{0\})=0$).
(2) By (6.8) and scaling, $\int_{e^{-T}<|y|<e^T}|y|^{-n-1}(u_{t_j}(y)-l\cdot y)d\mu_{0,e^{t_j}}\to0$ for every $T$, where $u_t(y)=e^{-t}u(e^ty)$. The integrand is nonnegative on the support, and $u_{t_j}\to u_0$ locally uniformly. So $u_0=l\cdot y$ $\mu_0$-almost everywhere, hence on $\Sigma_0$.
(3) Let $x'\in\Sigma_0\setminus\{0\}$, and let $\nu$ be a blow-up of $\mu_0$ at $x'$. From (1), $(\mu_0)_{x',s}(A+\tau x')=(1+s\tau)^n(\mu_0)_{x',s}((1+s\tau)^{-1}A)$, so $\nu$ is invariant under translations by $\tau x'$, $\tau\in\mathbb R$. By (2) and Lemma 1.1 its potential $u_\nu$, $u_\nu(0)=0$, is $l\cdot y$ on $\operatorname{supp}\nu$. As $0\in\operatorname{supp}\nu$, $\tau x'\in\operatorname{supp}\nu$. By Lemma 1.2 $0=u_\nu(\tau x')=\tau\,l\cdot x'$. So $l\cdot x'=0$.
(4) By (3), $l\cdot K(-y)=0$ and $l\cdot c(y)=0$ on $\Sigma_0$, and $l\cdot K(y-z)=0$ for $y,z\in\Sigma_0$. So $l\cdot\Lambda_{\mu_0}(\varphi)=0$ for all $\varphi$, $l\cdot A_{\mu_0}=0$, and $l\cdot V_1(\mu_0)=0$.
(5) For a cone the function $J(t)$ in (6.4) does not depend on $t$. So $\mathcal J_1(\mu_0)=J=J_1-J_2$ with
$$J_1=\iint_{|y|<1<|z|}b(y,z)\,d\mu_0d\mu_0,\qquad J_2=\iint_{|y|<1<|z|}b(z,y)\,d\mu_0d\mu_0 .$$
Both integrals converge absolutely: near the unit sphere $\int_{|z|>1,|y-z|<1}|y-z|^{-n}d\mu_0(z)\le C\log\frac C{1-|y|}$, which is integrable for $\mu_0=\rho^{n-1}d\rho\otimes\sigma$; the other regions are covered by 6.1. Let
$$U_{out}(y)=\int_{|z|>1}[\Phi(y-z)-\Phi(-z)-y\cdot K(-z)]d\mu_0(z),\qquad U_{in}(y)=\int_{|z|<1}[\Phi(y-z)-\Phi(-z)]d\mu_0(z).$$
By (6.1), for $|y|<1$, $\int_{|z|>1}b(y,z)d\mu_0(z)=(n-1)|y|^{-n-1}[y\cdot\nabla U_{out}(y)-U_{out}(y)]$. In polar coordinates $\rho^{-n-1}(\rho\partial_\rho U-U)\rho^{n-1}=\partial_\rho(U/\rho)$. As $U_{out}(y)=O(|y|^2)$ at $0$,
$$J_1=(n-1)\int_{S^{d-1}}\int_0^1\partial_\rho\Big(\frac{U_{out}(\rho\theta)}\rho\Big)d\rho\,d\sigma(\theta)=(n-1)\int U_{out}(\theta)\,d\sigma(\theta).$$
In the same way, as $U_{in}$ is bounded at infinity, $J_2=(n-1)\int\int_1^\infty\partial_\rho(U_{in}(\rho\theta)/\rho)d\rho\,d\sigma=-(n-1)\int U_{in}(\theta)d\sigma(\theta)$. By (1.6) with $\delta=1$, $U_{in}(y)+U_{out}(y)=u_0(y)-y\cdot V_1(\mu_0)$. Hence
$$J=(n-1)\int(u_0(\theta)-\theta\cdot V_1(\mu_0))\,d\sigma(\theta)=(n-1)\,(l-V_1(\mu_0))\cdot\int\theta\,d\sigma(\theta)=0$$
by (2) and (1), since $\sigma$ is carried by $\Sigma_0$. $\square$

### 6.4 The exact inequality and the end of the proof
By Lemma 6.2, compactness and the continuity of $\mathcal J_1$ and of $V_1$ at cones (they do not charge spheres), $\mathcal J_1(\mu_{0,e^t})\to0$ and $l\cdot V(0,e^t)=l\cdot V_1(\mu_{0,e^t})\to0$ as $t\to\pm\infty$. So by (6.6), (6.7) and (6.5) the identity (6.3) gives
$$Q_0(\chi_M\mu)+2(n-1)\int\chi_M^2|y|^{-n-1}(u(y)-l\cdot y)\,d\mu(y)\longrightarrow0\qquad(M\to\infty).\tag{6.9}$$
Both terms are nonnegative, so both tend to $0$. By monotone convergence $u(y)=l\cdot y$ for all $y\in\Sigma$. By (BB3) and Fatou's lemma $\int\psi(y/\tau)d\mu(y)=0$ for all $\tau>0$ and all admissible $\psi$.

We have shown: *if $u(y)\ge u(x)+l\cdot(y-x)$ for all $y\in\Sigma$, then $u(y)=u(x)+l\cdot(y-x)$ for all $y\in\Sigma$, and $\int\psi((y-x)/\tau)d\mu(y)=0$ for all $\tau$ and all admissible $\psi$.* But then the hypothesis holds at every point $x'\in\Sigma$ with the same $l$. So the last conclusion holds at every $x'\in\Sigma$, and $\mu$ is flat by the rigidity statement in (BB3). $\square$

### 6.5 A local version
**Lemma 6.3.** Let $(n,d)$ be good, $x\in\Sigma$, $l\in\mathbb R^d$, $C_1\ge0$, $r_1>0$ and $u(y)\ge u(x)+l\cdot(y-x)-C_1|y-x|^2$ for $y\in\Sigma\cap B(x,r_1)$. Then $x$ is regular. In particular local minima of $u|_\Sigma$ are regular points.

*Proof.* Let $\mu_0$ be a blow-up at $x$ with the potential $u_0$, $u_0(0)=0$. Then $u_0(y)\ge l\cdot y$ on $\operatorname{supp}\mu_0$. By Theorem 5 $\mu_0$ is flat. Use Remark 1.4(i). $\square$

### 6.6 The special cases
(i) $l=0$. (ii) Let $x=0$, $u(0)=0$. By Lemma 1.1 $u(\lambda y)=\lambda u(y)$. Let $m_0=\min\{u(\theta):\theta\in\Sigma\cap S^{d-1}\}$, attained at $\theta_0$. If $m_0\ge0$ then $u\ge0=u(0)$ on $\Sigma$ and $\mu$ is flat. Suppose $m_0<0$. For $y\in\Sigma$, $u(y)\ge m_0|y|$, and $|y|\le\theta_0\cdot y+C|y-\theta_0|^2$ near $\theta_0$. So $u(y)\ge u(\theta_0)+m_0\theta_0\cdot(y-\theta_0)-C|m_0||y-\theta_0|^2$ near $\theta_0$, and $\theta_0$ is regular by Lemma 6.3. Then $u$ is constant on a neighbourhood of $\theta_0$ in $\Sigma$, which contains $\lambda\theta_0$ for $\lambda$ near $1$. But $u(\lambda\theta_0)=\lambda m_0$. Contradiction.

(iii) A multiple of a reflectionless measure is reflectionless; so let $c_0=1$. Suppose there are $\mu_j\in\mathrm{Refl}(d,n,1,C_j)$, $C_j\to1$, $C_j\le2$, not flat. Let $\epsilon_0=\epsilon(d,n,1,2)$ in (BB2). Then there are $x_j\in\Sigma_j$, $R_j>0$ with $E_{\mu_j}(x_j,R_j)\ge\frac{\epsilon_0}2$. Let $\nu_j=(\mu_j)_{x_j,R_j}\to\nu$ along a subsequence. For $x\in\operatorname{supp}\nu$ and $r>0$ we get $\nu(B(x,r))=r^n$ from the upper and lower bounds for $\nu_j$. So for radial functions $F(|\cdot|)$ the integral $\int F(|x-y|)d\nu(y)$ is the same for all $x\in\operatorname{supp}\nu$. Let $\eta(y)=\zeta(|y|/R)$. For $x\in\operatorname{supp}\nu$ (and $0\in\operatorname{supp}\nu$)
$$\int[\eta(y)\Phi(x-y)-\eta(y)\Phi(-y)]d\nu=\int[\eta(y)-\eta(x-y)]\Phi(x-y)\,d\nu(y)=x\cdot e_R+O(|x|^2/R),\quad e_R=\int\zeta'(\tfrac{|y|}R)\frac y{|y|R}\Phi(-y)d\nu(y).$$
So $u_\nu(x)-u_\nu(0)=\lim_{R\to\infty}x\cdot l_R$, $l_R=e_R-\int\eta c\,d\nu-A_\nu$, for all $x\in\operatorname{supp}\nu$. The projections of $l_R$ to the span of $\operatorname{supp}\nu$ converge, to $l$ say, and $u_\nu(x)=u_\nu(0)+l\cdot x$ on $\operatorname{supp}\nu$. By Theorem 5 $\nu$ is flat. But then $E_{\nu_j}(0,1)\to0$, a contradiction. $\square$

---

## 7. Theorem 6
$(n,d)$ is good.

### 7.1 Regular points are dense; porosity
Let $x_0\in\Sigma$, $r>0$. The function $u(y)+\frac{2L}r|y-x_0|^2$ on $\Sigma$ is larger than $u(x_0)$ if $|y-x_0|>\frac r2$. So it attains its minimum over $\Sigma$ at a point $x_1\in\Sigma\cap\bar B(x_0,\frac r2)$. Then $u(y)\ge u(x_1)-\frac{4L}r(x_1-x_0)\cdot(y-x_1)-\frac{2L}r|y-x_1|^2$ on $\Sigma$, and $x_1$ is regular by Lemma 6.3. **So $\mathrm{Reg}$ is dense in $\Sigma$, for every $\mu\in\mathcal R$.**

*Porosity.* If there were no $\lambda$, there would be $\mu_j\in\mathcal R$, $0\in\Sigma_j$, $\lambda_j\to0$ such that $S(\mu_j)\cap B(z,\lambda_j)\ne\emptyset$ for all $z\in\Sigma_j\cap B(0,1)$ (after scaling). For a limit $\mu$ all points of $\Sigma\cap B(0,1)$ are limits of singular points, hence singular by Remark 1.4(ii). This contradicts the density of $\mathrm{Reg}(\mu)$.

*Measure.* If $\mu(S)>0$, $S$ has a point $x$ of density for $\mu$. But $B(x,r)$ contains $B(z,\frac{\lambda r}2)$, $z\in\Sigma\cap B(x,\frac r2)$, without points of $S$, of mass $\ge c(\lambda r)^n$. Contradiction. So $\mu(S)=H^n(S)=0$.

So $[\Sigma]$ is defined as a chain in every ball, and $\operatorname{spt}\partial[\Sigma]\subset S$.

**(7.1)** *If $\mu_j\to\mu$ in $\mathcal R$ and $\mu(\partial B)=0$ for the ball $B$, then $[\Sigma_j\cap B]\to[\Sigma\cap B]$ in the flat norm. So $\partial[\Sigma_j]\to\partial[\Sigma]$ locally in the flat topology; in particular, if $\partial[\Sigma_j]=0$ in an open set $U$ for all large $j$, then $\partial[\Sigma]=0$ in $U$.* Proof: let $\eta>0$. $S(\mu)\cap\bar B$ is a compact null set, so it has a neighbourhood $W$ with $\mu(\overline W)<\eta$, and then $\mu_j(\overline W)<\eta$ for large $j$. The compact set $\Sigma\cap\bar B\setminus W$ is contained in finitely many balls $B_i$ as in Lemma 1.3, with $\mu(\partial B_i)=0$. In $B_i$, $\Sigma_j$ and $\Sigma$ are graphs $G_j(x)=x+g_j(x)$, $G(x)=x+g(x)$ over a plane, with bounded Lipschitz constants, and $g_j\to g$ uniformly. For a set $e$ of finite perimeter in this plane, $G_{j\#}[e]-G_\#[e]$ has the flat norm at most $C\sup|g_j-g|\,(M([e])+M(\partial[e]))$, by the homotopy formula. For a Borel set $Q\subset B_i$ with $\mu(\partial Q)=0$ the sets $\{x:G_j(x)\in Q\}$ converge in measure to $\{x:G(x)\in Q\}$. So $[\Sigma_j\cap Q]\to[\Sigma\cap Q]$ in the flat norm. Apply this to the finitely many disjoint sets $Q_i=(B\cap B_i)\setminus(B_1\cup\dots\cup B_{i-1})$. What remains of $\Sigma_j\cap B$ and $\Sigma\cap B$ has mass at most $C\eta$ for large $j$. $\square$

### 7.2 Level sets of $u$
**Lemma 7.1.** Let $\mu\in\mathcal R$ and suppose that $\partial[\Sigma]=0$, or $\partial[\Sigma]=[\Pi]$ with an $(n-1)$-plane $\Pi$. Then $\mu$ is flat; in particular the second case is impossible.

*Proof.* *The slices of $[\Sigma]$ by $u$ vanish.* Let $R$ be such that $T=[\Sigma\cap B(0,R)]$ has a boundary of finite mass; by the hypothesis on $\partial[\Sigma]$ this is true for almost every $R$. For almost every $t$ the slice is $\langle T,u,t\rangle=\partial(T\llcorner\{u<t\})+(\partial T)\llcorner\{u<t\}$. Let $\eta>0$. By Vitali's covering theorem, $H^n(S)=0$ and Proposition 0(c) there are finitely many disjoint closed balls $\bar B_i\subset B(0,R)$ with centres in $\mathrm{Reg}$ such that $u$ is constant on $\Sigma\cap\bar B_i$, $\partial[\Sigma\cap B_i]$ has finite mass and $T'=T+\sum_i[\Sigma\cap B_i]$ has $M(T')<\eta$. If $t$ is not one of the finitely many values of $u$ on the sets $\Sigma\cap\bar B_i$, then $\langle[\Sigma\cap B_i],u,t\rangle=0$, so $\langle T,u,t\rangle=\langle T',u,t\rangle$. By the slicing inequality $\int M(\langle T,u,t\rangle)dt=\int M(\langle T',u,t\rangle)dt\le L\,M(T')\le L\eta$. So $\langle T,u,t\rangle=0$ for almost every $t$. Letting $R\to\infty$ through a sequence we get for almost every $t$
$$\partial\big([\Sigma]\llcorner\{u<t\}\big)=(\partial[\Sigma])\llcorner\{u<t\}.\tag{7.2}$$
*Level sets.* In the second case the right-hand side is $[\Pi\cap\{u<t\}]$; it is a boundary, so it is an $(n-1)$-cycle in the $(n-1)$-plane $\Pi$, and by the constancy theorem $\Pi\cap\{u<t\}$ has measure $0$ or full measure in $\Pi$. As this holds for almost every $t$, $u$ is constant on $\Pi$, $u=t_0$.
The set $\mathrm{Reg}$ has countably many components, and $u$ is constant on each of them. For $\tau\in u(\mathrm{Reg})$, in the second case $\tau\ne t_0$, let $A_\tau=\{x\in\mathrm{Reg}:u(x)=\tau\}$. By (7.2) $\partial([\Sigma]\llcorner\{\tau-\delta\le u<\tau+\delta\})=(\partial[\Sigma])\llcorner\{\tau-\delta\le u<\tau+\delta\}=0$ for almost every small $\delta>0$. For $\delta\to0$ these chains converge to $[A_\tau]$ locally in mass, since $H^n(S)=0$. So $\partial[A_\tau]=0$ in $\mathbb R^d$. $A_\tau$ is relatively open in $\Sigma$. By Lemma 3.1, $H^n(A_\tau\cap B(y,s))\ge cs^n$ for all $y\in A_\tau$ and all $s>0$.
If $\tau_1,\dots,\tau_k$ are different such values and $y_i\in A_{\tau_i}$, then for large $R$: $kcR^n\le\sum_iH^n(A_{\tau_i}\cap B(y_i,R))\le H^n(\Sigma\cap B(0,2R))\le CR^n$. So there are at most $C$ such values, $u$ takes finitely many values on $\mathrm{Reg}$, and also on $\Sigma$, because $\mathrm{Reg}$ is dense. So $u$ attains its minimum over $\Sigma$, and $\mu$ is flat by Theorem 5 with $l=0$. For flat $\mu$, $\partial[\Sigma]=0$. $\square$

### 7.3 (a), (b), (c)
**(7.3)** *If $\partial[\Sigma]$ has finite mass in the open ball $U$, then $S\cap U=\emptyset$.* For almost every ball $U'\Subset U$ concentric with $U$ the chain $[\Sigma\cap U']$ has a boundary of finite mass, so $\beta=\partial[\Sigma]\llcorner U'$ is a rectifiable $(n-1)$-chain by (BB4); its carrier may be taken in $\operatorname{spt}\partial[\Sigma]\subset S\subset\Sigma$. Suppose $\beta\ne0$. At almost every point $x_1$ of the carrier the rescalings of $\beta$ converge locally to $[\Pi]$, $\Pi$ an $(n-1)$-plane (the carrier coincides with a $C^1$ manifold up to a set of density $0$ at $x_1$). Let $\mu_0$ be a blow-up of $\mu$ at $x_1$. By (7.1) $\partial[\Sigma_0]=[\Pi]$, which is impossible by Lemma 7.1. So $\beta=0$ for all these $U'$, that is, $\partial[\Sigma]=0$ in $U$. If $x_1\in S\cap U$, every blow-up $\mu_0$ of $\mu$ at $x_1$ has $\partial[\Sigma_0]=0$ by (7.1), so it is flat by Lemma 7.1, and $x_1$ is regular by Remark 1.4(i). Contradiction.

**(7.4)** *If $H^{n-1}(S\cap B(x,r))<\infty$, then $\partial[\Sigma]$ has finite mass in $B(x,r')$ for every $r'<r$.* Let $\delta>0$ be small. Cover the compact set $S\cap\bar B(x,r')$ by finitely many balls $B(x_i,r_i)$, $x_i\in S$, $r_i<\delta$, $\sum r_i^{n-1}\le C(H^{n-1}(S\cap B(x,r))+1)$. By the coarea inequality $\int_{r_i}^{2r_i}H^{n-1}(\Sigma\cap\partial B(x_i,s))ds\le C\,H^n(\Sigma\cap B(x_i,2r_i))\le Cr_i^n$, so there are $s_i\in(r_i,2r_i)$ with $H^{n-1}(\Sigma\cap\partial B(x_i,s_i))\le Cr_i^{n-1}$. Let $W_\delta=\bigcup_iB(x_i,s_i)$. Every point of $(\Sigma\setminus W_\delta)\cap B(x,r')$ is regular. So in $B(x,r')$, $\Sigma\setminus W_\delta$ is locally a closed subset of a $C^1$ submanifold, and its relative boundary is contained in $\bigcup_i\Sigma\cap\partial B(x_i,s_i)$. A subset of $\mathbb R^n$ whose topological boundary has finite $H^{n-1}$ measure has finite perimeter, not larger than a constant times this measure. So $\partial[\Sigma\setminus W_\delta]$ has mass at most $C\sum r_i^{n-1}\le C'$ in $B(x,r')$, with $C'$ independent of $\delta$. As $\delta\to0$, $H^n(\Sigma\cap W_\delta)\le C\delta\sum r_i^{n-1}\to0$. So $\partial[\Sigma\setminus W_\delta]\to\partial[\Sigma]$ in the flat topology, and by lower semicontinuity of the mass $\partial[\Sigma]$ has mass $\le C'$ in $B(x,r')$. $\square$

(a) follows from (7.3) and (7.4). (b) If $\partial[\Sigma]$ has finite mass in every ball, $S=\emptyset$ by (7.3), so $\partial[\Sigma]=0$ and $\mu$ is flat by Lemma 7.1. If $S=\emptyset$, $\partial[\Sigma]=0$. If $H^{n-1}(S\cap B)<\infty$ for all balls, use (7.4). If every $x\in\Sigma$ has a relatively open neighbourhood $f(G)$ in $\Sigma$, $G\subset\mathbb R^n$ open, $f$ bi-Lipschitz, then near $x$ $[\Sigma]=f_\#[G']$ with a ball $G'\Subset G$ about $f^{-1}(x)$, and $\partial f_\#[G']=f_\#\partial[G']$ is supported in $f(\partial G')\not\ni x$. So $\partial[\Sigma]=0$. This contains the case $\Sigma=f(\mathbb R^n)$. (c) If $\mu$ is not flat, $S\ne\emptyset$ by (b); the rest is (a). $\square$

### 7.4 The first statement of Theorem 6 holds for all pairs
**Proposition 7.2.** Let $2\le n\le d-1$, good or not, and $\mu\in\mathcal R$. Then $\mathrm{Reg}$ is dense in $\Sigma$, $S$ is porous in $\Sigma$ with $\lambda=\lambda(d,n,c_0,C_0)>0$, and $\mu(S)=H^n(S)=0$.

*Proof.* Suppose that $\Sigma\cap B(x,\delta)\subset S$ for some $x\in\Sigma$, $\delta>0$. By Remark 1.4(ii) every blow-up $\nu$ of $\mu$ at $x$ satisfies $S(\nu)=\operatorname{supp}\nu$. So the class $\mathcal X$ of all $\nu\in\mathcal R$ with $0\in\operatorname{supp}\nu$ and $S(\nu)=\operatorname{supp}\nu$ is not empty; and if $\nu\in\mathcal X$, $a\in\operatorname{supp}\nu$, then all blow-ups of $\nu$ at $a$ are in $\mathcal X$. Choose $\nu\in\mathcal X$ and a linear space $P\supset\operatorname{supp}\nu$ such that $k=\dim P$ is as small as possible. By AD-regularity $k\ge n$, and $\operatorname{supp}\nu=P$ is possible only for $k=n$. In this case $\nu$ is flat by (BB2), a contradiction to $S(\nu)\ne\emptyset$. So there is $p\in P\setminus\operatorname{supp}\nu$. Let $a\in\operatorname{supp}\nu$ be a nearest point, $\varrho=|p-a|$, $e=(p-a)/\varrho\in P$. The ball $B(a+\varrho e,\varrho)$ does not meet $\operatorname{supp}\nu$. The argument of Section 5(i), which uses only (BB2), shows that every blow-up of $\nu$ at $a$ is supported in $e^\perp$, hence in $P\cap e^\perp$. It belongs to $\mathcal X$, and $\dim(P\cap e^\perp)=k-1$, a contradiction. So $\mathrm{Reg}$ is dense. The rest follows as in 7.1. $\square$

So for all pairs $[\Sigma]$ is defined, (7.1) holds, and Theorem 2 holds for all bounded Borel sets $A\subset\Sigma$. If 7.1 is replaced by Proposition 7.2, goodness is used in Sections 7 and 8 only through Theorem 5 with $l=0$ (and its consequence that local minima of $u|_\Sigma$ are regular). *So Theorems 6 and 7 hold for every pair $(n,d)$ for which the following is true: if $\mu\in\mathrm{Refl}(d,n,c_0,C_0)$ and $u|_\Sigma$ attains its minimum, then $\mu$ is flat.*

---

## 8. Theorem 7
$(n,d)$ is good.

**(8.1)** If $C$ is a compact connected component of a closed set $G\subset\mathbb R^d$, every neighbourhood of $C$ contains a compact relatively open subset $G'$ of $G$ with $C\subset G'$ (in a compact neighbourhood of $C$ in $G$ the component $C$ is the intersection of the relatively clopen sets that contain it).

**(a)** Let $C$ be a bounded component of $G=\Sigma$ or of $G=\{x\in\Sigma:u(x)\le t\}$, and $G'$ as in (8.1). Let $m_1=\min_{G'}u$ and $M_1=\{x\in G':u(x)=m_1\}$, a non-empty compact set. *Every $x\in M_1$ is a local minimum of $u|_\Sigma$.* For $G=\Sigma$ this is clear. For the second set: all points of $\Sigma$ near $x$ are in $G'$ or satisfy $u>t\ge m_1$, because $G'$ is relatively open in $G$. By Lemma 6.3 $M_1\subset\mathrm{Reg}$. By Proposition 0(c) $u$ is constant near $x$ on $\Sigma$; so $u=m_1\le t$ there, these points belong to $G$, and those close to $x$ to $G'$. So $M_1$ is relatively open in $\Sigma$. This contradicts Theorem 2(i). $\square$

**(b) First statement.** By scaling let $r=1$, $x=0$, $u(0)=0$. If the statement is false, there are $\mu_j\in\mathcal R$ with $0\in S(\mu_j)$ and $u_j(y)>-\frac1j|y|$ for all $y\in S(\mu_j)$ with $1\le|y|\le j$. Let $\mu_j\to\mu$ (subsequence); $0\in S:=S(\mu)$.
*Every $y\in S$ is a limit of points of $S(\mu_j)$.* Otherwise $S(\mu_j)\cap B(y,\delta)=\emptyset$ for a subsequence, so $\partial[\Sigma_j]=0$ in $B(y,\delta)$, by (7.1) $\partial[\Sigma]=0$ in $B(y,\delta)$, and $y\notin S$ by (7.3).
So $u(y)\ge0$ for all $y\in S$ with $|y|>1$. Let $t_*=\min\{u(y):y\in S,\ |y|\le1\}\le u(0)=0$, attained at $y_*\in S$. So $u\ge t_*$ on $S$. If $u\ge t_*$ on $\Sigma$, then $\mu$ is flat by Theorem 5 ($x=y_*$, $l=0$), which contradicts $0\in S$. Otherwise let $t<t_*$ with $\Sigma_t=\{x\in\Sigma:u(x)\le t\}\ne\emptyset$. $\Sigma_t\cap S=\emptyset$, so $u$ is locally constant on $\Sigma_t$ as a function on $\Sigma$, and for every value $\tau\le t$ of $u$ on $\Sigma$ the set $\{x\in\Sigma:u(x)=\tau\}\subset\mathrm{Reg}$ is relatively open and closed in $\Sigma$. By Theorem 2(ii) its $H^n$ measure in $B(y,s)$ is $\ge cs^n$ for each of its points $y$ and all $s>0$. As in the proof of Lemma 7.1 there are only finitely many such values. So $u$ attains its minimum over $\Sigma$, $\mu$ is flat, a contradiction. $\square$

**Second statement.** Let $C$ be a bounded component of $S$, $S'\supset C$ a compact relatively open subset of $S$ (8.1), and $x\in S'$ a minimum point of $u$ on $S'$. Let $r>0$ be so small that $S\cap B(x,2Kr)\subset S'$. By the first statement there is $y\in S$ with $|y-x|\le Kr$ and $u(y)\le u(x)-c|y-x|<u(x)$. Then $y\in S'$, a contradiction. So all components of $S$ are unbounded.
Let $x\in S$, $r>0$, and $C$ the component of $S$ that contains $x$. The $1$-Lipschitz function $y\mapsto|y-x|$ maps the connected unbounded set $C$ onto an interval that contains $[0,\infty)$. So the image of $S\cap B(x,r)$ contains $[0,r)$, and $H^1(S\cap B(x,r))\ge r$. $\square$

---

## 9. Numerical checks
`code_blind_A/kernels.py`, output `code_blind_A/output_kernels.txt` (evidence only; no proof depends on it).

1. $B(y,z)=b(y,z)+b(z,y)$ is the kernel of (BB3) for $x=0$ (random points, $n=2,\dots,5$, relative error $3\cdot10^{-16}$), and the decay estimate of 6.1 holds.
2. Lemma 6.2(5) says that for every cone $\rho^{n-1}d\rho\otimes\sigma$ the scale-invariant term is $J=(n-1)\int(U_{in}+U_{out})\,d\sigma$. For the kernels this means $\int_0^\infty s\,D(e^{-s/2}\theta,e^{s/2}\theta')\,ds=(n-1)k(\theta\cdot\theta')$, where $k$ is the kernel of $U_{in}+U_{out}$. For $n=2,\dots,6$ and 7 values of $\theta\cdot\theta'$ the two sides agree up to $8\cdot10^{-5}$ (the truncation error).
3. The exact identity (6.3) for $\mu=H^n|_P$, $x\notin P$, $f\to1$, says $\int(\int B_x(y,z)\,d\mu(z))d\mu(y)=2(n-1)b^2$, because $u(y)-u(x)=-b\operatorname{dist}(x,P)$ on $P$. Quadrature gives $78.96$ for $n=2$ (exact: $8\pi^2=78.957$) and $389.65$ for $n=3$ (exact: $389.636$).
4. The kernel identity in 10.2 holds up to $10^{-5}$ for $n=2,\dots,6$.

---

## 10. Remarks (not part of the claims)
**10.1. A robust form of Theorem 5.** *Let $(n,d)$ be good. For every $\Lambda$ there is $\epsilon=\epsilon(\Lambda,d,n,c_0,C_0)>0$ such that $\mu\in\mathcal R$ is flat if there are $x\in\Sigma$ and $|l|\le\Lambda$ with $u(y)\ge u(x)+l\cdot(y-x)-\epsilon|y-x|$ for all $y\in\Sigma$. Consequently $\mu$ is flat if $u(y)-l\cdot y$ is bounded from below on $\Sigma$ for one $l\in\mathbb R^d$; for example, if $u$ is bounded from below on $\Sigma$.*
Proof. Otherwise there are $\mu_j\in\mathcal R$, not flat, with $x_j=0$, $|l_j|\le\Lambda$, $\epsilon_j\to0$. By (BB2) there are $R_j$ with $E_{\mu_j}(0,R_j)\ge\frac12\epsilon(d,n,c_0,C_0)$. The hypothesis is invariant under scaling, so we may take $R_j=1$. For a limit $\mu$ Theorem 5 applies, $\mu$ is flat, and $E_{\mu_j}(0,1)\to0$, a contradiction. For the second statement let $\epsilon=\epsilon(|l|)$. The function $u(y)-l\cdot y+\epsilon|y|$ tends to $\infty$ on $\Sigma$ for $|y|\to\infty$, so it attains its minimum over $\Sigma$ at a point $x$, and $u(y)\ge u(x)+l\cdot(y-x)-\epsilon(|y|-|x|)$ on $\Sigma$. $\square$

**10.2. Cones, all pairs $2\le n\le d-1$.** *Let $\mu=\rho^{n-1}d\rho\otimes\sigma\in\mathcal R$, $0\in\Sigma$. Then $\int_{S^{d-1}}(u(\theta)-u(0))\,d\sigma(\theta)=0$. So if $u\ge u(0)$ on $\Sigma$, then $u$ is constant on $\Sigma$.*
Proof. As $V(0,\delta)$ is bounded, $\int\theta\,d\sigma=0$. $\sigma$ has no atoms, because $n\ge2$. For $\theta\ne\theta'$ in $S^{d-1}$
$$\int_{\mathbb R}B(e^{-s/2}\theta,e^{s/2}\theta')\,ds=2\int_0^\infty b(\theta,\rho\theta')\rho^{n-1}d\rho=2(n-1)\,\theta\cdot\theta'.\tag{10.1}$$
The first equation follows from the homogeneity of $b$. For the second let $U(y)=\int_0^1[\Phi(y-\rho\theta')-\Phi(-\rho\theta')]\rho^{n-1}d\rho+\int_1^\infty[\Phi(y-\rho\theta')-\Phi(-\rho\theta')-y\cdot K(-\rho\theta')]\rho^{n-1}d\rho$. The substitution $\rho\to\lambda\rho$ gives $U(\lambda y)=\lambda U(y)+\lambda\log\lambda\;y\cdot\theta'$, so $y\cdot\nabla U(y)-U(y)=y\cdot\theta'$; by (6.1) the integral of $b$ is $(n-1)(\theta\cdot\nabla U(\theta)-U(\theta))$. Now take $f=\chi_M^2$ in the proof of Lemma 6.1 (which does not use (BB3)). By (10.1) $\iint f(y)B\,d\mu d\mu=2(n-1)\big|\int\theta d\sigma\big|^2\int g_M\,dt=0$. As $J(t)$ is constant, $\mathcal J(f)=J\int g_M'dt=0$. So $0=\int f|y|^{-n-1}(u-u(0))\,d\mu=\int g_M\,dt\int(u(\theta)-u(0))\,d\sigma$. $\square$

**10.3.** The last constant in Theorem 7(b) is $1$. In Theorem 4 the constants of $\mu$ and of the measures in $\mathbb R^{d-1}$ are the same, so only $\mathrm{Refl}(d-1,n,c_0,C_0)$ with the given $c_0,C_0$ is needed.

---

## 11. Literature
Search from 03:57 to 04:03 PT, after all proofs above (Sections 1–8) were on file. No result came from an older copy of this repository. 7.4 and Section 10 were added after this search; for 7.4 see the third item.

* *The question.* B. Jaye and F. Nazarov (arXiv:1309.6661, Question 1.2; part II, arXiv:1507.08329) ask whether all AD-regular reflectionless measures for the $n$-Riesz transform are flat. X. Tolsa's survey for the congress of 2026 (arXiv:2607.16457, Question 4.10) lists this as open for $2\le n\le d-1$. I found no later paper with a full answer.
* *Partial results.* L. Chen, H. Liu and H. Liu, arXiv:2609.32179 (26 September 2026), prove flatness of a reflectionless measure (upper growth, lower bound at large scales about one point, all pairs) in two cases: a Lipschitz graph with finite $\dot H^{1/2}$ energy and an $L^2$ perturbation of a constant density (Theorem 1.2), and a measure that is flat outside a compact set (Theorem 1.3). For AD-regular measures the second case follows from (BB2), and for good pairs the first one is a special case of Theorem 6(b), which needs neither the energy nor the density condition. **This paper must be quoted next to Theorem 6(b).**
* *Uniform rectifiability.* The preprint "Riesz transforms and uniform rectifiability in higher codimension" (24 September 2026, doi 10.83295/x64v-efgw) claims the David–Semmes theorem for $2\le n\le d-2$. I did not check it. It says explicitly that it does not use a classification of reflectionless measures, and I see no way to deduce flatness from it. If it is correct, it implies, with the $T(1)$ theorem and the $\varepsilon$-regularity in (BB2), that $S$ is porous and $H^n(S)=0$ for all pairs. But this part is elementary: the proof of 7.4 (exterior ball, then descent of the dimension of the containing space) is the method of Lemma 2.4 of this preprint, which goes back to Section 10 of the paper of Nazarov, Tolsa and Volberg on codimension one (Acta Math. 213 (2014)). If the target is motivated by the implication "flatness of all reflectionless measures gives the David–Semmes theorem in higher codimension", this sentence should be reworded.
* *Equality in the monotonicity formula* (Section 4): Caffarelli–Karp–Shahgholian (Ann. of Math. 151 (2000)); Petrosyan–Shahgholian–Uraltseva, Theorem 2.9; for the Friedland–Hayman inequality with its equality case, Caffarelli–Salsa, Chapter 12.
* I found no source for Theorems 1–3 and 5–7. Verdict: they appear to be new.
