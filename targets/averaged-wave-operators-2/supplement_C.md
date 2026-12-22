Curated by Paata Ivanisvili

# Supplement C to `constructor_A_v2.md` (N013): when can the two averaged wave operators be different? A necessary condition

Role: constructor A. 22 December 2026, 07:10–07:30 PT. Self-contained, except that Theorem A is quoted in Corollary C′. The file `constructor_A_v2.md` is not changed.

Notation: $\mu$ is a finite Borel measure on $\mathbb T=\mathbb R/2\pi\mathbb Z$, $|x-y|\le\pi$ is the distance, $U$ the multiplication by $e^{ix}$ on $L^2(\mu)$, $W_N^-(X)=\frac1N\sum_{n=1}^NU^nXU^{-n}$, $W_N^+(X)=\frac1N\sum_{n=1}^NU^{-n}XU^n$, $D_N(X)=W_N^-(X)-W_N^+(X)$. "Weakly" means: in the weak operator topology.

> **Theorem C.** Let $X$ be a bounded operator on $L^2(\mu)$ for which $D_N(X)$ converges weakly to an operator $Y$ as $N\to\infty$; for example, both averaged wave operators exist and $Y$ is their difference. Let $A\subset\mathbb T$ be a Borel set and let $K>1$ be such that for every $\varepsilon>0$
> $$\liminf_{r\to0}\ \mu\{x\in A\cap\operatorname{supp}\mu:\ \mu(B(x,Kr))>(1+\varepsilon)\,\mu(B(x,r))\}=0. \tag{C1}$$
> Then $Yf=0$ for every $f\in L^2(\mu)$ that vanishes outside $A$.

So if both averaged wave operators exist and are different, then there is a set $E$ of positive measure such that for every Borel set $A\subset E$ of positive measure and *for every* $K>1$, also for $K$ close to $1$, a fixed part of $A$ has neighbours in the ring $r\le|x-y|<Kr$ *at every small scale* $r$. The negation of the condition (c) of Theorem A only says this for one $K$ and for a sequence $r_j\to0$.

> **Corollary C′.** Let $0<\lambda<\frac13$ and let $\mu_\lambda$ be the law of $\sum_{i\ge1}\omega_i\lambda^i$ with independent $\omega_i$, $P(\omega_i=0)=P(\omega_i=1)=\frac12$ (a homogeneous Cantor measure). (i) There is a bounded $X$ on $L^2(\mu_\lambda)$ with $\operatorname{rank}(XU-UX)=3$ for which $D_N(X)$ does not tend weakly to $0$. (ii) If for a bounded $X$ on $L^2(\mu_\lambda)$, with any commutator, both averaged wave operators exist, then they coincide.

So the phenomenon of Theorem B is not available for every measure that violates (c). In Theorem B two incommensurable contraction ratios are used; the corollary shows that for small ratios something of this kind is necessary.

**Status:** PROVED (constructor's claim, not audited).

## C1. Windows

Let $\Theta\in C_c^\infty(\mathbb R\setminus\{0\})$, $\hat\Theta(v)=\frac1{2\pi}\int\Theta(s)e^{-ivs}ds$, so $\Theta(s)=\int\hat\Theta(v)e^{ivs}dv$. For small $r>0$ the support of $\Theta(\cdot/r)$ is contained in $(-\pi,\pi)$, and $\Theta(t/r)=\sum_{n\in\mathbb Z}r\hat\Theta(rn)e^{int}$ for $|t|\le\pi$. Put
$$\Theta_r[X]=\sum_{n\in\mathbb Z}r\hat\Theta(rn)\,U^nXU^{-n},\qquad\|\Theta_r[X]\|\le\sum_nr|\hat\Theta(rn)|\,\|X\|\le C_\Theta\|X\| .$$
If $X$ is a Hilbert–Schmidt operator with the kernel $X(x,y)$, then $\Theta_r[X]$ has the kernel $\Theta(\frac{x-y}r)X(x,y)$, $x-y\in(-\pi,\pi]$ modulo $2\pi$. Hence for Borel sets $I,I'$
$$\Theta\bigl(\tfrac{x-y}r\bigr)=0\ \text{ for all }x\in I',\ y\in I\quad\Longrightarrow\quad\mathbf 1_{I'}\Theta_r[X]\mathbf 1_I=0 \tag{C2}$$
for Hilbert–Schmidt operators, and then for all bounded $X$, since bounded sets of Hilbert–Schmidt operators are weakly dense in bounded sets of operators and $X\mapsto\Theta_r[X]$ is weakly continuous on bounded sets.

**Lemma C.** If $D_N(X)\to Y$ weakly and $\Theta\in C_c^\infty(\mathbb R\setminus\{0\})$ is odd, then
$$\Theta_r[X]\longrightarrow-\frac i\pi\int_0^\infty\Theta(s)\frac{ds}s\;Y\qquad\text{weakly as }r\to0 .$$

*Proof.* $\hat\Theta$ is an odd Schwartz function. Let $\Psi=\hat\Theta|_{(0,\infty)}$ and $\psi(u)=-u^2\Psi'(u)$, $u>0$. Then $\Psi(v)=\int_v^\infty\psi(u)\frac{du}{u^2}$, $|\psi(u)|\le Cu^2$ for $u\le1$, and $\psi$ decreases rapidly at infinity. With $D_0:=0$ and $[a]$ the integral part of $a$
$$\int_0^\infty\psi(u)\,D_{[u/r]}(X)\frac{du}u=\sum_{n\ne0}\operatorname{sgn}(n)\,c_n'\,U^nXU^{-n},\qquad c_n'=\int_{|n|r}^\infty\frac{\psi(u)}{[u/r]}\frac{du}u ,$$
because $D_N(X)=\frac1N\sum_{1\le|n|\le N}\operatorname{sgn}(n)U^nXU^{-n}$ and $[u/r]\ge|n|$ if and only if $u\ge|n|r$. For $a\ge1$ we have $0\le\frac1{[a]}-\frac1a\le\frac2{a^2}$, so
$$\sum_{n\ne0}\bigl|c_n'-r\Psi(r|n|)\bigr|\le\sum_{n\ne0}\int_{|n|r}^\infty|\psi(u)|\frac{2r^2}{u^3}du\le4r\int_0^\infty|\psi(u)|\frac{du}{u^2}\longrightarrow0 .$$
As $r\hat\Theta(rn)=\operatorname{sgn}(n)r\Psi(r|n|)$ for $n\ne0$ and $\hat\Theta(0)=0$, the norm of $\Theta_r[X]-\int_0^\infty\psi(u)D_{[u/r]}(X)\frac{du}u$ tends to $0$ as $r\to0$. For every $u>0$ $D_{[u/r]}(X)\to Y$ weakly, and $\int|\psi|\frac{du}u<\infty$. By dominated convergence $\Theta_r[X]\to\int_0^\infty\psi\frac{du}u\cdot Y$. Finally $\int_0^\infty\psi\frac{du}u=-\int_0^\infty u\Psi'(u)du=\int_0^\infty\hat\Theta(v)dv$, and since $\hat\Theta(v)=-\frac i\pi\int_0^\infty\Theta(s)\sin(vs)ds$,
$$\int_0^V\hat\Theta(v)dv=-\frac i\pi\int_0^\infty\Theta(s)\frac{1-\cos Vs}sds\to-\frac i\pi\int_0^\infty\Theta(s)\frac{ds}s\qquad(V\to\infty).\ ∎$$

*Example.* For Lebesgue measure and the Riesz projection $X=P_+$ we have $D_N(X)\to-I$, and $\Theta_r[P_+]$ is the convolution with $\frac i{4\pi}\Theta(\frac tr)\cot\frac t2$, whose integral tends to $\frac i\pi\int_0^\infty\Theta\frac{ds}s$. This agrees with the lemma.

The lemma says: if $D_N(X)$ converges, then the odd part of $X$ near the diagonal has the same mean density with respect to $\frac{ds}s$ in every window and at every scale.

## C2. Proof of Theorem C

$Y$ commutes with $U$, because $\|UD_N(X)U^{-1}-D_N(X)\|\le\frac4N\|X\|$; so $Y$ is the multiplication by a function $y\in L^\infty(\mu)$. Let $K>1$ be as in (C1), let $0<\tau<\frac14(K-1)$, and let $\Theta\in C_c^\infty(\mathbb R)$ be odd, $\Theta\ge0$ on $(0,\infty)$, not identically $0$, $\Theta(s)=0$ unless $1+2\tau<|s|<K-2\tau$. By (C1), used with $\varepsilon=\frac1j$, there are $r_j\to0$ such that
$$A_j=\{x\in A\cap\operatorname{supp}\mu:\mu(B(x,Kr_j))\le(1+\tfrac1j)\,\mu(B(x,r_j))\}\quad\text{satisfies}\quad\mu(A\setminus A_j)\le\tfrac1j .$$
Let $f,g$ be bounded functions that vanish outside $A$. *Claim:* $(\Theta_{r_j}[X]f,g)\to0$. Since $\|f\mathbf 1_{A\setminus A_j}\|\le j^{-1/2}\|f\|_\infty$ and $\|\Theta_r[X]\|\le C$, we may replace $f$ and $g$ by $f\mathbf 1_{A_j}$ and $g\mathbf 1_{A_j}$. Divide $\mathbb T$ into arcs of equal length, at most $\tau r_j$ and at least $\frac12\tau r_j$. We write $I\sim I'$ for two of these arcs if $\Theta(\frac{x-y}{r_j})\ne0$ for some $x\in I'$, $y\in I$. If $I\sim I'$, then $r_j<|x-y|<Kr_j$ for all $x\in I'$, $y\in I$. For given $I'$ there are at most $C$ arcs $I\sim I'$, where $C$ depends on $K,\tau$. By (C2)
$$|(\Theta_{r_j}[X]f,g)|\le C\|f\|_\infty\|g\|_\infty\sum_{I'\cap A_j\ne\emptyset}\mu(I')^{1/2}\sum_{I\sim I'}\mu(I)^{1/2}.$$
Let $I'\cap A_j\ne\emptyset$ and choose $x_{I'}\in I'\cap A_j$. The arcs $I\sim I'$ are disjoint and contained in $B(x_{I'},Kr_j)\setminus B(x_{I'},r_j)$, so their total measure is at most $\frac1j\mu(B(x_{I'},r_j))$, and $\sum_{I\sim I'}\mu(I)^{1/2}\le C\bigl(\frac1j\mu(B(x_{I'},r_j))\bigr)^{1/2}$. Every point belongs to at most $C$ of the arcs $B(x_{I'},r_j)$. By the Cauchy–Schwarz inequality the double sum is at most $Cj^{-1/2}\bigl(\sum\mu(I')\bigr)^{1/2}\bigl(\sum\mu(B(x_{I'},r_j))\bigr)^{1/2}\le Cj^{-1/2}\mu(\mathbb T)$. This proves the claim.
By Lemma C $\int_0^\infty\Theta\frac{ds}s\cdot(Yf,g)=0$, and the integral is positive. So $\int yf\bar g\,d\mu=0$ for all bounded $f,g$ that vanish outside $A$, that is $y=0$ $\mu$-almost everywhere on $A$. ∎

## C3. Proof of Corollary C′

The support of $\mu_\lambda$ is contained in $[0,\frac\lambda{1-\lambda}]\subset[0,\frac12]$. If $\ell$ is the first index with $\omega_\ell\ne\omega'_\ell$, the distance of the corresponding points satisfies
$$\lambda^\ell\,\frac{1-2\lambda}{1-\lambda}\le|x-x'|\le\frac{\lambda^\ell}{1-\lambda} .$$
As $\lambda<\frac13$, $\lambda<1-2\lambda$; so there are $\tau>0$ and $K>1$ with $(1+\tau)K\lambda<1-2\lambda$. For $r_\ell=(1+\tau)\frac{\lambda^{\ell+1}}{1-\lambda}$ no two points of $\operatorname{supp}\mu_\lambda$ have a distance in $[r_\ell,Kr_\ell]$. So $\mu_\lambda(B(x,Kr_\ell))=\mu_\lambda(B(x,r_\ell))$ for all $x\in\operatorname{supp}\mu_\lambda$ and all $\ell$, and (C1) holds with $A=\mathbb T$. Theorem C gives (ii). (i): $\mu_\lambda(B(x,r))\le Cr^a$ with $a=\frac{\log2}{\log(1/\lambda)}>0$, so $\mu_\lambda$ is a measure without atoms that violates (c) by Corollary A″ (ii); it is singular, because its support has Lebesgue measure zero. Use Theorem A. ∎

## C4. What stays open

Is the necessary condition of Theorem C also sufficient for the existence of a bounded $X$ with two different averaged wave operators? The first test case is the classical Cantor measure, $\lambda=\frac13$: there the distances fill the whole scale, and Theorem C gives no obstruction.

## C5. The steps an auditor should attack hardest

1. Lemma C: the choice $\psi=-u^2\Psi'$ and the passage from the integral of $D_{[u/r]}(X)$ to the sum over $n$.
2. (C2) for operators that are not Hilbert–Schmidt.
3. The claim in C2: only one of the two points, $x_{I'}$, has to belong to the good set.

## C6. Proposed addition to the sheet

```latex
\textbf{The two averaged wave operators can differ only if the measure has neighbours at all scales.}
Suppose that $W_N^-(X)$ and $W_N^+(X)$ converge weakly to different limits for some bounded $X$ on
$L^2(\mu)$. Then for every $K>1$ there is $\varepsilon>0$ with
\[
\liminf_{r\to0}\,\mu\{x\in\operatorname{supp}\mu:\ \mu(B(x,Kr))>(1+\varepsilon)\mu(B(x,r))\}>0 .
\]
For example, let $\mu$ be the homogeneous Cantor measure with ratio $\lambda<\frac13$. Then Kapustin's
conjecture fails on $L^2(\mu)$ for commutators of rank three, but whenever both averaged wave operators
exist, they coincide.
```
