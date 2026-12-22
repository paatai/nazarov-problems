Curated by Paata Ivanisvili

# N028, slug sparse-information-loss: statements only

This file contains definitions, hypotheses and conclusions. It contains no proofs and no hints.

Source of the question: A. K. Lerner, F. Nazarov, *Intuitive dyadic calculus: the basics*, Expo. Math. 37 (2019), 225–265 (arXiv:1508.05639), Section 14: "How much information will be lost on this way?" (when Calderón–Zygmund operators are replaced by sparse operators). It is cited below as [LN]. Theorem 13.2 of [LN] (pointwise sparse domination) may be used, and so may the standard theorems of the field.

## Definitions

* $|x|=\max|x_i|$ on $\mathbb R^n$. $\langle f\rangle_Q=|Q|^{-1}\int_Qf\,dx$ for a cube $Q$ with side $\ell_Q$; $\langle\mu\rangle_Q=\mu(Q)/|Q|$ for a measure. $L_0^\infty$: bounded measurable functions with bounded support. A weight is a non-negative locally integrable function.
* Dyadic lattices as in [LN, Definition 2.1]. $\mathcal S\subset\mathcal D$ is $\Lambda$-Carleson if $\sum_{Q'\in\mathcal S,Q'\subset Q}|Q'|\le\Lambda|Q|$ for all $Q\in\mathcal D$; it is $\eta$-sparse if there are disjoint $E_Q\subset Q$, $Q\in\mathcal S$, with $|E_Q|\ge\eta|Q|$.
* $\mathcal A_{\mathcal S,m}[f_1,\dots,f_m]=\sum_{Q\in\mathcal S}\prod_{i}\langle f_i\rangle_Q\mathbf 1_Q$, $\mathcal A_{\mathcal S}=\mathcal A_{\mathcal S,1}$. $Sp_m(\Lambda)$: all $\mathcal A_{\mathcal S,m}$ with $\Lambda$-Carleson $\mathcal S$ in some dyadic lattice.
* $CZ_m(\rho)$: $m$-linear Calderón–Zygmund operators on $(L_0^\infty)^m$ as in [LN, Section 8] with modulus of continuity $\rho$ ($\rho$ continuous, increasing, subadditive, $\rho(0)=0$, $\rho\not\equiv0$), with all constants (size, smoothness in $x$, weak type $L^1\times\dots\times L^1\to L^{1/m,\infty}$) equal to $1$. $CZ_m^+(\rho)$: those with a non-negative kernel that is smooth off the diagonal and satisfies $|\nabla K|\le(\max_i|x-y_i|)^{-nm-1}$ in all variables.
* A *monotone inequality* is a map $\Phi(\vec f;g)\in[0,\infty]$, $\vec f\in(L_0^\infty)^m$, $g:\mathbb R^n\to[0,\infty]$ measurable, with (M1) $g\le g'$ a.e. $\Rightarrow\Phi(\vec f;g)\le\Phi(\vec f;g')$; (M2) $\Phi(\vec f;g)=\Phi(|f_1|,\dots,|f_m|;g)$; (M3) $\Phi(\vec f;N(g_1+\dots+g_N))\le\kappa(N)\max_k\Phi(\vec f;g_k)$ with nondecreasing constants $1\le\kappa(N)<\infty$. $\|\mathcal T\|_\Phi=\sup\{\Phi(\vec f;|T[\vec f]|):T\in\mathcal T,\vec f\in(L_0^\infty)^m\}$.
* Linear operators: $T$ bounded on $L^2(\mathbb R^n)$ with kernel $K$, $|K(x,y)|\le C_K|x-y|^{-n}$, $|K(x,y)-K(x',y)|\le\omega(\frac{|x-x'|}{|x-y|})|x-y|^{-n}$ for $|x-x'|\le\frac12|x-y|$, and the same in $y$; $\omega$ nondecreasing. $\|T\|_{CZ}=\|T\|_{L^2\to L^2}+C_K+\int_0^1\omega(t)\frac{dt}t$. $T1$, $T^*1$ are defined modulo constants as usual, $\|T1\|_*$ is the $L^\infty$ norm modulo constants. $\mathcal K_0=\{T:\|T\|_{CZ}\le1,\ T1=T^*1=0\}$.
* $\mathcal M_{\mathcal D}$: martingale transforms (Haar multipliers) $T_\varepsilon h=\sum_{I\in\mathcal D,\eta}\varepsilon_{I,\eta}(h,h_I^\eta)h_I^\eta$, $|\varepsilon_{I,\eta}|\le1$. $\mathcal D_0$: a fixed dyadic lattice that contains all cubes $2^{-k}(z+[0,1)^n)$, $k\ge0$, $z\in\mathbb Z^n$.
* $\|T\|_{p;\sigma\to w}$: the smallest $N$ with $\|T(f\sigma)\|_{L^p(w)}\le N\|f\|_{L^p(\sigma)}$, $f\in L_0^\infty$; $\|T\|_{\sigma\to w}=\|T\|_{2;\sigma\to w}$.
* $\Omega(u;Q)=\langle|u-\langle u\rangle_Q|\rangle_Q$. $[w]_{A_2}=\sup_Q\langle w\rangle_Q\langle w^{-1}\rangle_Q$ over all cubes.
* $\eta\in C_c^\infty(B(0,1))$ even, $\eta\ge0$, $\int\eta=1$, $\eta_\varepsilon=\varepsilon^{-n}\eta(\cdot/\varepsilon)$. For $T\in CZ_m(\rho)$ and finite signed measures $\mu_i$ with bounded support, $T^\varepsilon[\vec\mu](x)=\int\eta_\varepsilon(z-x)T[\mu_1*\eta_\varepsilon,\dots,\mu_m*\eta_\varepsilon](z)dz$.

## Statements

**Theorem 1.** Let $\int_0^1\rho(t)\log\frac1t\frac{dt}t<\infty$ and $\Lambda>1$. There is $N=N(n,m,\rho,\Lambda)$ such that for every monotone inequality $\Phi$
$$\kappa(N)^{-1}\|CZ_m(\rho)\|_\Phi\le\|Sp_m(\Lambda)\|_\Phi\le\kappa(N)\|CZ_m^+(\rho)\|_\Phi\le\kappa(N)\|CZ_m(\rho)\|_\Phi.$$

**Theorem 1'.** For the same $\rho,\Lambda$ there is $N=N(n,m,\rho,\Lambda)$ such that: (a) for all $T\in CZ_m(\rho)$, $\varepsilon>0$ and $\vec\mu$ there are $\Lambda$-Carleson families $\mathcal S_1,\dots,\mathcal S_N$ with $|T^\varepsilon[\vec\mu](x)|\le N\sum_{j\le N}\sum_{Q\in\mathcal S_j}\prod_i\langle|\mu_i|\rangle_Q\mathbf 1_Q(x)$ for every $x\in\mathbb R^n$; (b) for every finite $\Lambda$-Carleson family $\mathcal S$ there is $T\in CZ_m^+(\rho)$ with $\sum_{Q\in\mathcal S}\prod_i\langle\mu_i\rangle_Q\mathbf 1_Q(x)\le N\,T^\varepsilon[\vec\mu](x)$ for all $x$, all $\vec\mu\ge0$ and $0<\varepsilon\le\frac14\min_{\mathcal S}\ell_Q$.

**Proposition 1.** Let $0<\delta\le1$, $\mathcal T^\delta=\{T:\|T\|_{L^2\to L^2}\le1,C_K\le1,\omega(t)\le t^\delta\}$, $\mathcal T_0^\delta=\{T\in\mathcal T^\delta:T1=T^*1=0\}$, $\mathcal P=\{\Pi_b:\|b\|_{BMO}\le1\}$ (David–Journé paraproducts, $\Pi_b1=b$, $\Pi_b^*1=0$). For every monotone inequality $\Phi$ with $m=1$ the numbers $\|Sp_1(\Lambda)\|_\Phi$, $\|\mathcal T^\delta\|_\Phi$, $\max(\|\mathcal T_0^\delta\|_\Phi,\|\mathcal P\|_\Phi,\|\mathcal P^*\|_\Phi)$ differ at most by a factor $\kappa(N)$, $N=N(n,\delta,\Lambda)$.

**Theorem 3.** There are strictly positive, locally bounded weights $\sigma,w$ on $\mathbb R^n$ and a $\frac38$-sparse family $\mathcal S\subset\mathcal D_0$ such that
(a) $\|T\|_{\sigma\to w}\le C_n(\|T\|_{CZ}+\|T1\|_*)$ for every $T$;
(b) $\mathcal A_{\mathcal S}(f\sigma)\notin L^2(w)$ for some $f\ge0$ in $L^2(\sigma)$;
(c) there is $T$ with $\|T\|_{CZ}<\infty$, $T^*1=0$ and $\|T\|_{\sigma\to w}=\infty$.
(d) There are also strictly positive, locally bounded $\sigma_2,w_2$ with $\|T\|_{\sigma_2\to w_2},\|T\|_{w_2\to\sigma_2}\le C_n$ for all $T\in\mathcal K_0$, while $f\mapsto\mathcal A_{\mathcal S}(f\sigma_2)$ is not bounded from $L^2(\sigma_2)$ to $L^{2,\infty}(w_2)$ and $f\mapsto\mathcal A_{\mathcal S}(fw_2)$ is not bounded from $L^2(w_2)$ to $L^{2,\infty}(\sigma_2)$.
(e) For every $1<p<\infty$ there are strictly positive, locally bounded $\sigma,w$ with $\sup_{T\in\mathcal K_0}\|T\|_{p;\sigma\to w}<\infty$ and $\|\mathcal A_{\mathcal S}\|_{p;\sigma\to w}=\infty$.

**Theorem 2.** (a), (b), (d), (e) of Theorem 3 hold, with the same weights and families, for all $T\in\mathcal M_{\mathcal D_0}$ (in (a) with $\|T\|_{\sigma\to w}\le C_n$).

**Proposition 4.** For every $N\ge3$ there are bounded weights $\sigma,w$ with bounded support, a $\frac38$-sparse family $\mathcal S'\subset\mathcal D_0$ and $f,g\in L_0^\infty$, $\|f\|_{L^2(\sigma)}=\|g\|_{L^2(w)}=1$, such that $\sup_{T\in\mathcal K_0}\|T\|_{\sigma\to w}\le C_n$ and $\sum_{Q\in\mathcal S'}|Q|\,\Omega(f\sigma;Q)\,\Omega(gw;Q)\ge c_nN$.

**Theorem 4.** Let $\mathcal S$ be $\Lambda$-Carleson, $r\ge1$ an integer, and let one of the following hold: (i) every non-maximal $Q\in\mathcal S$ satisfies $\ell_{\hat Q}\le2^r\ell_Q$, where $\hat Q$ is the smallest cube of $\mathcal S$ that strictly contains $Q$; (ii) every $Q\in\mathcal S$ has at most $2^r$ children in $\mathcal S$ (maximal cubes of $\mathcal S$ strictly inside $Q$). Then for all weights
$$\|\mathcal A_{\mathcal S}\|_{\sigma\to w}\le C(n,\Lambda)(1+r)\sup_{T\in\mathcal K_0}\|T\|_{\sigma\to w}.$$
If $\mathcal S$ is finite, there are $M=M(\Lambda)$ operators $T_k$ with $\|T_k\|_{CZ}\le C(n,\Lambda)(1+r)$, $T_k1=T_k^*1=0$, and sets $E_k$ with $\mathcal A_{\mathcal S}h\le\sum_{k\le M}\mathbf 1_{E_k}T_k(\mathbf 1_{E_k}h)$ pointwise for all $0\le h\in L^1_{loc}$. The order is sharp: for every $N\ge3$ there are a $\frac38$-sparse family that satisfies (i) with $r=N+2$ and (ii) with $r=nN$, and bounded weights $\sigma,w$ with $\sup_{T\in\mathcal K_0}\|T\|_{\sigma\to w}\le C_n$ and $\|\mathcal A_{\mathcal S}\|_{\sigma\to w}\ge c_nN$.

**Theorem 5.** (a) Let $\mathcal S\subset\mathcal D$ be $\Lambda$-Carleson, $\sigma,w$ weights, $A=\sup_{Q\in\mathcal S}\langle\sigma\rangle_Q\langle w\rangle_Q<\infty$, $a=\inf_{Q\in\mathcal S}\langle\sigma\rangle_Q\langle w\rangle_Q>0$. Then
$$\|\mathcal A_{\mathcal S}\|_{\sigma\to w}\le C_n\Lambda(1+\log_2(A/a))\min\Big\{\sup_{T\in\mathcal K_0}\|T\|_{\sigma\to w},\sup_{T\in\mathcal M_{\mathcal D}}\|T\|_{\sigma\to w}\Big\}.$$
In particular $\|\mathcal A_{\mathcal S}\|_{L^2(w)}\le C_n\Lambda(1+\log_2[w]_{A_2})\sup_{T\in\mathcal K_0}\|T\|_{L^2(w)}$ for $w\in A_2$.
(b) For every $N\ge3$ there are a weight $w$ on $\mathbb R^n$, bounded and bounded away from $0$, and a $\frac38$-sparse family $\mathcal S\subset\mathcal D_0$ with $c_n4^{nN}\le[w]_{A_2}\le C_n4^{nN}$, $\|T\|_{L^2(w)}\le C_n(\|T\|_{CZ}+\|T1\|_*)2^{nN}$ for all $T$, $\sup_{T\in\mathcal M_{\mathcal D_0}}\|T\|_{L^2(w)}\le C_n2^{nN}$, and $\|\mathcal A_{\mathcal S}\|_{L^2(w)}\ge c_nN2^{nN}$.

**Theorem 6.** Let $Mf(x)=\sup_{r>0}|B(x,r)|^{-1}\int_{B(x,r)}|f|$. For all weights $\sigma,w$ the norm of $f\mapsto M(f\sigma)$ from $L^2(\sigma)$ to $L^2(w)$ is at most $C_n\sup_{T\in\mathcal K_0}\|T\|_{\sigma\to w}$.
