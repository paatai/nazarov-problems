Curated by Paata Ivanisvili

# Blind statements for `square-function-sio-direct`, part 2 (s > 1; constructor A, `constructor_A2.md`): statements only

**Setting.** $d\ge2$, $1<s<d$ real. *Measure*: positive Borel measure on $\mathbb R^d$, finite on bounded sets. $\nu$ has growth $\Lambda$ if $\nu(B(x,r))\le\Lambda r^s$ for all $x$, $r>0$. $R^s_\delta\nu(x)=\int_{|x-y|>\delta}\frac{x-y}{|x-y|^{s+1}}d\nu(y)$; $T_{K,\delta}\nu(x)=\int_{|x-y|>\delta}K(x-y)d\nu(y)$.
$\varphi:[0,\infty)\to[0,\infty)$ bounded Borel, bounded support, $\varphi\ge1$ on $[0,1)$; $S_\nu(x)^2=\int_0^\infty\big|\int\frac{x-y}{t^{s+1}}\varphi(\frac{|x-y|}t)d\nu(y)\big|^2\frac{dt}t$, and $\mathcal S_\mu f$ the same with $f\mu$.

**Good pairs** (from `targets/riesz-square-function/constructor_A.md`, verified; may be used as black boxes, together with the statements of its Theorems 1, 2, 2′ — in particular the representation of $\int|R^s_\delta\nu|^2d\nu$ by a non-negative form with multipliers $b_l(\tau)$ and their formula). $(s,d)$ is good if $\operatorname{Im}k_l(\tau)>0$ for all $l\ge0$, $\tau>0$, $k_l(\tau)=\frac{\Gamma(\frac{l+s+i\tau}2)\Gamma(\frac{l-1-i\tau}2)}{\Gamma(\frac{l+d-s-i\tau}2)\Gamma(\frac{l+d+1+i\tau}2)}$. Good are: $1<s\le3$ (every $d$); $d-3\le s<d$; all $s\in(1,d)$ for $d\le11$; and others. Excluded below: the exceptional value where the multiplier of degree $0$ vanishes to fourth order at $\tau=0$.

**Theorem G.** Let $(s,d)$ be good and not exceptional. There are $C$, $N_*$ depending only on $d,s,\varphi$ such that for every finite measure $\nu$ with growth $\Lambda$ and every $\delta>0$
(a) $\displaystyle\int|R^s_\delta\nu|^2d\nu\le C\Big(\int S_\nu^2d\nu+\Lambda^2\nu(\mathbb R^d)\Big)$;
(b) for $K(u)=|u|^{-s-i\sigma}Y(u/|u|)$, $\sigma\in\mathbb R$, $Y$ a real spherical harmonic of odd degree $n$ with $L^2(S^{d-1})$-norm $1$ (normalized surface measure): $\displaystyle\int|T_{K,\delta}\nu|^2d\nu\le C(1+|\sigma|+n)^{N_*}\Big(\int|R^s_\delta\nu|^2d\nu+\Lambda^2\nu(\mathbb R^d)\Big)$.

**Corollary H.** Let $(s,d)$ be as in Theorem G, $\mu$ without atoms. (i) If $\mathcal S_\mu$ is bounded on $L^2(\mu)$, then $R^s_\mu$ is bounded on $L^2(\mu)$ (all truncations, uniformly). (ii) If $R^s_\mu$ is bounded on $L^2(\mu)$, then so is every $T_K$ with
$K(u)=\sum_{n\text{ odd},m}\int\psi_{nm\sigma}(|u|)|u|^{-s-i\sigma}Y_{nm}(\frac u{|u|})d\sigma$, $\sum_{n,m}\int(\|\psi_{nm\sigma}\|_\infty+\|\psi'_{nm\sigma}\|_{L^1(0,\infty)})(1+|\sigma|+n)^{N_*/2}d\sigma<\infty$; in particular every homogeneous odd kernel $\Omega(\frac u{|u|})|u|^{-s}$ with $\Omega\in C^M(S^{d-1})$, $M=M(d,s)$.

**Theorem B.** Let $1<s<d$ (no other condition). Let $F(x;y,z)=(pq)^{-s}f(\log\frac pq,\cos\theta)$, $p=|x-y|$, $q=|x-z|$, $\theta$ the angle at $x$, $f$ even in its first variable and $\int_{\mathbb R}\int_{-1}^1|f(t,c)|(1-c^2)^{(s-3)/2}dc\,dt<\infty$. Suppose that for some $C$, all $x$ and all finite $\nu\ge0$ with growth and with support in $\mathbb R^d\setminus\{x\}$
$\iint F(x;y,z)d\nu(y)d\nu(z)\le C\big(S_\nu(x)^2+\sup_{y,r}r^{-2s}\nu(B(y,r))^2\big)$. Let $L$ be the longest side of the triangle. Then $F(x;y,z)+F(y;z,x)+F(z;x,y)\ge c\,L^{-2s}$ a.e. is impossible for $c>0$.

**Rules for a reconstruction.** For Theorem G and Corollary H: the Wolff energy, the Jones energy, $\beta$-numbers, uniform rectifiability, corona decompositions and compactness arguments are not allowed. Allowed: Plancherel's theorem, elementary geometry of triangles, the black boxes above, and (for the Corollary) the non-homogeneous $T1$ theorem with testing on cubes (Tolsa, Adv. Math. 164 (2001), Theorem 1.3, for real growth exponents). A reconstruction of a part is useful: Theorem G(a) or (b) for one pair, for instance $(s,d)=(2,3)$ or $(\frac32,2)$; or Theorem B alone.
