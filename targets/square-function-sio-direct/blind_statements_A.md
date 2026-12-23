Curated by Paata Ivanisvili

# Blind statements for `square-function-sio-direct` (constructor A): statements only, no proofs, no hints

**Setting.** $d\ge2$, $0<s\le1$. *Measure* = positive Borel measure on $\mathbb R^d$, finite on bounded sets. $\nu$ has growth $\Lambda$ if $\nu(B(x,r))\le\Lambda r^s$ for all $x\in\mathbb R^d$, $r>0$. Fix a bounded Borel function $\varphi:[0,\infty)\to[0,\infty)$ with bounded support and $\varphi\ge1$ on $[0,1)$.
$$R_t\nu(x)=\int\frac{x-y}{t^{s+1}}\varphi\Big(\frac{|x-y|}t\Big)d\nu(y),\qquad S_\nu(x)^2=\int_0^\infty|R_t\nu(x)|^2\frac{dt}t,\qquad\mathcal S_\mu f(x)=\Big(\int_0^\infty|R_t(f\mu)(x)|^2\frac{dt}t\Big)^{1/2}.$$
$T_{K,\delta}\nu(x)=\int_{|x-y|>\delta}K(x-y)d\nu(y)$. $\mathcal K(s,M)$ = the odd functions $K\in C^M(\mathbb R^d\setminus\{0\})$ with $|\partial^\alpha K(x)|\le|x|^{-s-|\alpha|}$ for $|\alpha|\le M$. $C$ depends only on $d,s,\varphi$.

**Theorem 1.** Let $\mu$ be a measure without atoms and let $\mathcal S_\mu$ be bounded on $L^2(\mu)$ with norm $N$. Then
(a) $\mu(B(x,r))\le CNr^s$ for all $x\in\mathbb R^d$, $r>0$;
(b) there is $M=M(d)$ ($M=1$ is enough if $s<1$) such that $\int_Q|T_{K,\delta}(\mathbf 1_Q\mu)|^2d\mu\le CN^2\mu(Q)$ for all cubes $Q$, all $\delta>0$ and all $K\in\mathcal K(s,M)$;
(c) for every $K\in\mathcal K(s,M)$ the operators $f\mapsto T_{K,\delta}(f\mu)$ are bounded on $L^2(\mu)$ uniformly in $\delta>0$.

**Theorem 2.** Let $\nu$ be a finite measure with growth $\Lambda$. For all $\delta>0$, $K\in\mathcal K(s,M)$: $\displaystyle\int|T_{K,\delta}\nu|^2d\nu\le C\Big(\int S_\nu^2d\nu+\Lambda^2\nu(\mathbb R^d)\Big).$

**Theorem 3.** Let $s=1$, let $\nu$ be a finite measure with growth $\Lambda$, and $R_\delta\nu(x)=\int_{|x-y|>\delta}\frac{x-y}{|x-y|^2}d\nu(y)$. For all $\delta>0$, $K\in\mathcal K(1,M)$: $\displaystyle\int|T_{K,\delta}\nu|^2d\nu\le C\Big(\int|R_\delta\nu|^2d\nu+\Lambda^2\nu(\mathbb R^d)\Big).$

**Rules for a reconstruction.** The proofs have to be direct: do not use the Wolff energy, the Jones energy, $\beta$-numbers, uniform rectifiability, a corona decomposition, or any theorem that characterizes the boundedness of these operators by geometric conditions. Admissible: Plancherel's theorem, elementary geometry of triangles, the relation between $\int|R_\delta\nu|^2d\nu$ and the Menger curvature
($s=1$; Melnikov–Verdera, elementary), and for (c) the non-homogeneous $T1$ theorem of Nazarov, Treil and Volberg. A reconstruction of a part (for example $0<s<1$, or Theorem 3 only) is useful.
