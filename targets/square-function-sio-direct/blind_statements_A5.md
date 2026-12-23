Curated by Paata Ivanisvili

# Blind statements for `square-function-sio-direct`, part 5 (non-integer s, all dimensions; constructor A, `constructor_A5.md`): statements only

**Setting.** $d\ge1$ an integer, $s\in(0,d)$ real and *not an integer*. $\varphi\in C^\infty([0,\infty))$ is non-increasing, $\varphi=1$ on $[0,1)$, $\varphi=0$ on $[2,\infty)$. *Measure*: non-negative Borel measure on $\mathbb R^d$, finite on bounded sets; $\nu$ has growth $\Lambda$ if $\nu(B(x,r))\le\Lambda r^s$ for all $x$, $r>0$.
$S_\nu(x)^2=\int_0^\infty\big|\int\frac{x-y}{t^{s+1}}\varphi\big(\frac{|x-y|}t\big)d\nu(y)\big|^2\frac{dt}t$; $T_{K,\delta}\nu(x)=\int_{|x-y|>\delta}K(x-y)d\nu(y)$; $\mathcal K(s,1)$: all odd $K\in C^1(\mathbb R^d\setminus\{0\})$ with $|K(u)|\le|u|^{-s}$ and $|\nabla K(u)|\le|u|^{-s-1}$.

**Theorem K.** There is $C=C(d,s,\varphi)$ such that for every finite measure $\nu$ with growth $\Lambda$
$$\int\int_0^\infty\Big(\frac{\nu(B(x,t))}{t^s}\Big)^2\frac{dt}t\,d\nu(x)\le C\Big(\int S_\nu^2\,d\nu+\Lambda^2\nu(\mathbb R^d)\Big).$$

**Corollary L.** (a) For $\nu$ as above, every $K\in\mathcal K(s,1)$ and every $\delta>0$: $\int|T_{K,\delta}\nu|^2d\nu\le C(\int S_\nu^2d\nu+\Lambda^2\nu(\mathbb R^d))$. (b) If $\mu$ is a measure without atoms and $\int S_{f\mu}^2d\mu\le N^2\int|f|^2d\mu$ for all $f\in L^2(\mu)$ with bounded support, then for all cubes $Q$: $\int_Q\int_0^\infty\big(\frac{\mu(Q\cap B(x,t))}{t^s}\big)^2\frac{dt}td\mu(x)\le CN^2\mu(Q)$, and the operators $f\mapsto T_{K,\delta}(f\mu)$, $K\in\mathcal K(s,1)$, $\delta>0$, are bounded on $L^2(\mu)$ with norm $\le CN$.

**Rules for a reconstruction.** The first part of (b) is known (Jaye–Nazarov–Tolsa, Adv. Math. 339 (2018), Theorem 1.1), with a proof by compactness. The point here is a proof **without compactness**: no weak limits, no argument by contradiction with a sequence of measures, no classification of measures for which the square function vanishes. Not allowed as a black box: that theorem, and the comparison of the Wolff energy with square functions of density differences. Allowed: elementary linear algebra and calculus, covering arguments, and for (b) the non-homogeneous $T1$ theorem with testing on cubes (Tolsa, Adv. Math. 164 (2001), Theorem 1.3).
A proof under the additional assumption that $\nu(B(x,2r))\le C_0\nu(B(x,r))$ for all $x\in\operatorname{supp}\nu$ and all $r$ in the range of scales considered (constants may depend on $C_0$) is a useful first step.
