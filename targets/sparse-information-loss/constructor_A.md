Curated by Paata Ivanisvili

# N028: how much information is lost when Calderón–Zygmund operators are replaced by sparse operators

Constructor A. Started 23:44 PT, 21 December 2026. Time and md5 of the final version: see `MAIN_READY.txt`.

**Status: PROVED** (all statements of the box in Section 1). The question of Lerner and Nazarov ("How much information will be lost on this way?") is programmatic; the answer given here has four parts.

1. *The class as a whole: nothing is lost.* For every inequality that depends only on $|f|$ and monotonically on $|Tf|$ (two weights, weak type, modular, $m$-linear, arbitrary measures), uniform validity for all normalized Calderón–Zygmund operators and uniform validity for all sparse operators are the same thing (Theorems 1, 1').
2. *What is lost is the cancellation $T1$, $T^*1$, and it is really lost.* There is one pair of weights for which all operators with $T1\in L^\infty$ (so the Hilbert, Riesz, Beurling transforms, all convolution operators, all operators with $T1=T^*1=0$) are bounded with one constant, and a sparse operator is unbounded (Theorems 2, 3). Sparse forms with mean oscillations in both entries do not repair this (Proposition 4).
3. *How much.* In the two-weight $L^2$ inequality the loss for a sparse family is at most $C(1+r)$, if consecutive cubes of the family have ratio of sides at most $2^r$, or if each cube has at most $2^r$ children in the family; the order $r$ is sharp (Theorem 4).
4. *One weight.* It is known that nothing is lost in the power of the $A_2$ characteristic; for an individual weight the loss against the operators with $T1=T^*1=0$ is at most $C(1+\log[w]_{A_2})$, and there are weights for which the logarithm is really lost (Theorem 5). A by-product: if all operators with $T1=T^*1=0$ are bounded in a two-weight $L^2$ inequality, then so is the maximal function (Theorem 6); for the Hilbert transform alone this is false.

**Not claimed.** The strong type two-weight case of Theorem 1 is in print (Lacey, see Section 11), without proof of one direction; for one Banach function space ($X\to X$) the equivalence is known in qualitative form (Rutsky; Nieraeth); pointwise sparse domination and the other cited theorems are not ours. We do not characterize the pairs of weights for which the class $T1=T^*1=0$ is bounded, and we do not identify a family of positive operators equivalent to this class.

---

## 1. Claims

### 1.1. Notation

$|x|=\max_i|x_i|$ on $\mathbb R^n$; $B(x,r)=\{y:|x-y|<r\}$; distances are taken in this norm. Cubes are half-open with sides parallel to the axes; $\ell_Q$ is the side, $c_Q$ the centre, $tQ$ the concentric cube of side $t\ell_Q$. $\langle f\rangle_Q=|Q|^{-1}\int_Qf\,dx$, $\langle\mu\rangle_Q=\mu(Q)/|Q|$ for a measure $\mu$, $u(E)=\int_Eu\,dx$ for a weight $u$. $Mf(x)=\sup_{r>0}|B(x,r)|^{-1}\int_{B(x,r)}|f|$. $L^\infty_0$: bounded measurable functions with bounded support. A *weight* is a non-negative locally integrable function; it may vanish on a set of positive measure unless we say *strictly positive*.

Dyadic lattices $\mathcal D$ are as in [LN, Definition 2.1]. A family $\mathcal S\subset\mathcal D$ is *$\Lambda$-Carleson* if $\sum_{Q'\in\mathcal S,Q'\subset Q}|Q'|\le\Lambda|Q|$ for every $Q\in\mathcal D$, and *$\eta$-sparse* if there are disjoint $E_Q\subset Q$ ($Q\in\mathcal S$) with $|E_Q|\ge\eta|Q|$; $\eta$-sparse families are $\eta^{-1}$-Carleson and $\Lambda$-Carleson families are $\Lambda^{-1}$-sparse [LN, Lemma 6.3]. $\mathcal D_0$ is a fixed dyadic lattice that contains all cubes $2^{-k}(z+[0,1)^n)$, $k=0,1,\dots$, $z\in\mathbb Z^n$. The sparse operators are
$$\mathcal A_{\mathcal S,m}[f_1,\dots,f_m]=\sum_{Q\in\mathcal S}\prod_{i=1}^m\langle f_i\rangle_Q\mathbf 1_Q,\qquad\mathcal A_{\mathcal S}=\mathcal A_{\mathcal S,1}.$$

**The $m$-linear class** $CZ_m(\rho)$ ([LN, §8], constants normalized to $1$). $\rho:[0,\infty)\to[0,\infty)$ is continuous, increasing, subadditive, $\rho(0)=0$, $\rho\not\equiv0$. $T\in CZ_m(\rho)$ is an $m$-linear operator on $(L_0^\infty)^m$ with a kernel $K(x,\vec y)$, $\vec y=(y_1,\dots,y_m)$, such that
(K1) $|K(x,\vec y)|\le(\max_i|x-y_i|)^{-nm}$;
(K2) $|K(x',\vec y)-K(x'',\vec y)|\le(t\ell_Q)^{-nm}\rho(t^{-1})$ if $x',x''\in Q$, $t\ge2$ and some $y_i\notin tQ$;
(K3) $|\{|T[\vec f]|>\alpha\}|\le(\alpha^{-1}\prod_i\|f_i\|_1)^{1/m}$;
(K4) $T[\vec f](x)=\int K(x,\vec y)\prod f_i(y_i)\,d\vec y$ for a.e. $x$ for which the integral converges absolutely and $x\notin\bigcap\operatorname{supp}f_i$.
$CZ_m^+(\rho)\subset CZ_m(\rho)$: the operators with $K\ge0$, $K\in C^\infty$ off the diagonal and $|\nabla K|\le(\max_i|x-y_i|)^{-nm-1}$ (gradient in all variables).

**The linear class with cancellation.** $T$ is a bounded linear operator on $L^2(\mathbb R^n)$ with kernel $K$: $Th(x)=\int K(x,y)h(y)dy$ for a.e. $x\notin\operatorname{supp}h$, $|K(x,y)|\le C_K|x-y|^{-n}$, and
$$|K(x,y)-K(x',y)|\le\frac{\omega(|x-x'|/|x-y|)}{|x-y|^n}\ \Big(|x-x'|\le\tfrac12|x-y|\Big),\qquad|K(x,y)-K(x,y')|\le\frac{\omega(|y-y'|/|x-y|)}{|x-y|^n}\ \Big(|y-y'|\le\tfrac12|x-y|\Big),$$
$\omega$ nondecreasing on $(0,1]$. Put $\|T\|_{CZ}=\|T\|_{L^2\to L^2}+C_K+\int_0^1\omega(t)\frac{dt}t$ (infimum over admissible $C_K,\omega$). This is the quantity that controls pointwise sparse domination: $|Tf|\le C_n\|T\|_{CZ}\mathcal A_{\mathcal S}|f|$ [L17, HRT, Ler16]. For a cube $P$ and $x\in P$ let $T1(x)=T\mathbf 1_{2P}(x)+\int_{(2P)^c}(K(x,y)-K(c_P,y))dy$; another cube changes this by a constant, so $T1$ is a function on $\mathbb R^n$ modulo constants. $\|T1\|_*$ is its $L^\infty$ norm modulo constants. $T$ is *cancellative* if $T1=T^*1=0$ modulo constants, and
$$\mathcal K_0=\{T:\ \|T\|_{CZ}\le1,\ T1=T^*1=0\}.$$
Constant multiples of the Hilbert, Riesz and Beurling transforms and of all convolution operators with $\|T\|_{CZ}<\infty$ are in $\mathcal K_0$ (if $T$ commutes with translations, then $T1(\cdot+h)-T1$ is constant for every $h$, so $T1$ is an affine function in $BMO$, hence a constant).

**Haar multipliers.** $\mathcal M=\mathcal M_{\mathcal D}$ is the class of the operators $T_\varepsilon h=\sum_{I\in\mathcal D}\sum_{\eta}\varepsilon_{I,\eta}(h,h_I^\eta)h_I^\eta$, where $h_I^\eta$ ($2^n-1$ for each $I$) are the Haar functions and $|\varepsilon_{I,\eta}|\le1$ (martingale transforms).

**Two-weight norms.** For $1<p<\infty$ let $\|T\|_{p;\sigma\to w}$ be the smallest $N$ with $\|T(f\sigma)\|_{L^p(w)}\le N\|f\|_{L^p(\sigma)}$ for all $f\in L_0^\infty$; $\|T\|_{\sigma\to w}$ is the case $p=2$. (Here $f\sigma\in L^1$ has bounded support, and $T(f\sigma)$ is defined a.e. by the weak type $(1,1)$ bound; for locally bounded $\sigma$, $f\sigma\in L^2$.) If $\sigma>0$, then $\|T\|_{\sigma\to w}$ is the norm of $T:L^2(\sigma^{-1})\to L^2(w)$; in particular $\|T\|_{L^2(w)}=\|T\|_{w^{-1}\to w}$. For locally bounded weights $\|T\|_{p;\sigma\to w}=\|T^*\|_{p';w\to\sigma}$. For every linear $T$ these norms are monotone and subadditive in the weights:
$$\|T\|_{p;\sigma\to w}\le\|T\|_{p;\sigma'\to w'}\ (\sigma\le\sigma',w\le w'),\qquad\|T\|_{p;\sigma_1+\sigma_2\to w}\le\sum_i\|T\|_{p;\sigma_i\to w},\quad\|T\|_{p;\sigma\to w_1+w_2}\le\sum_i\|T\|_{p;\sigma\to w_i}.\tag{1.1}$$
(For the first: $f\sigma=(f\sigma/\sigma')\sigma'$ and $\int|f\sigma/\sigma'|^p\sigma'\le\int|f|^p\sigma$.)

$C_n,c_n$, etc. are positive constants that depend only on the indicated parameters and may change from line to line.

### 1.2. Statements

A **monotone inequality** is a map $\Phi$ that assigns a number $\Phi(\vec f;g)\in[0,\infty]$ to $\vec f\in(L_0^\infty)^m$ and measurable $g:\mathbb R^n\to[0,\infty]$, such that
(M1) $g\le g'$ a.e. implies $\Phi(\vec f;g)\le\Phi(\vec f;g')$;
(M2) $\Phi(f_1,\dots,f_m;g)=\Phi(|f_1|,\dots,|f_m|;g)$;
(M3) there are $1\le\kappa(1)\le\kappa(2)\le\dots<\infty$ with $\Phi(\vec f;N(g_1+\dots+g_N))\le\kappa(N)\max_k\Phi(\vec f;g_k)$.
For a class $\mathcal T$ of operators, $\|\mathcal T\|_\Phi=\sup\{\Phi(\vec f;|T[\vec f]|):T\in\mathcal T,\ \vec f\in(L_0^\infty)^m\}$. So "$\|\mathcal T\|_\Phi\le A$" says that the inequality $\Phi\le A$ holds uniformly for $\mathcal T$.

*Examples.* $\Phi(\vec f;g)=\|g\|_X/\prod\|f_i\|_{X_i}$ with quasi-normed lattices $X,X_i$ ($\frac00=0$, $\frac c0=\infty$, $\frac c\infty=0$): $L^{p_1}(v_1)\times\dots\times L^{p_m}(v_m)\to L^q(w)$ or $L^{q,\infty}(w)$ for all $0<q\le\infty$ and arbitrary weights, $L^p(Mw)\to L^p(w)$, $L^1(Mw)\to L^{1,\infty}(w)$. Modular inequalities $\int\Psi(g)w/\int\Psi_1(|f|)v$ with $\Psi$ increasing, $\Psi(2t)\le C\Psi(t)$, $\Psi(0)=0$. The supremum of any family of functionals with common $\kappa$ is again a monotone inequality; so "for all weights $w$", "for all $w\in A_p$ with the bound $\psi([w]_{A_p})$" are included.

> **Theorem 1 (the class as a whole).** Let $\int_0^1\rho(t)\log\frac1t\frac{dt}t<\infty$, $\Lambda>1$, and let $Sp_m(\Lambda)$ be the set of all $\mathcal A_{\mathcal S,m}$, $\mathcal S$ a $\Lambda$-Carleson family in some dyadic lattice. There is an integer $N=N(n,m,\rho,\Lambda)$ such that for every monotone inequality $\Phi$
> $$\kappa(N)^{-1}\|CZ_m(\rho)\|_\Phi\le\|Sp_m(\Lambda)\|_\Phi\le\kappa(N)\|CZ^+_m(\rho)\|_\Phi\le\kappa(N)\|CZ_m(\rho)\|_\Phi .$$
> So $\Phi$ holds uniformly for all normalized $m$-linear Calderón–Zygmund operators if and only if it holds uniformly for all $m$-linear sparse operators (for one $\Lambda>1$, equivalently for every $\Lambda$, equivalently for every $\rho$ as above), if and only if it holds uniformly for the positive operators with smooth kernels.

*Measures.* Let $\eta\in C_c^\infty(B(0,1))$ be even, $\eta\ge0$, $\int\eta=1$, $\eta_\varepsilon=\varepsilon^{-n}\eta(\cdot/\varepsilon)$. For $T\in CZ_m(\rho)$, $\varepsilon>0$ and finite signed Borel measures $\mu_1,\dots,\mu_m$ with bounded support put
$$T^\varepsilon[\vec\mu](x)=\int\eta_\varepsilon(z-x)\,T[\mu_1*\eta_\varepsilon,\dots,\mu_m*\eta_\varepsilon](z)\,dz .$$
This is a continuous function of $x$, defined at every point. If $T[\vec h](z)=\int K(z,\vec y)\vec h\,d\vec y$ for all $z$ with a bounded continuous kernel, then $T^\varepsilon[\vec\mu](x)\to\int K(x,\vec y)\,d\vec\mu(\vec y)$ at every $x$ as $\varepsilon\to0$.

> **Theorem 1' (measures, every point).** Let $\rho,\Lambda$ be as in Theorem 1. There is $N=N(n,m,\rho,\Lambda)$ such that:
> (a) for all $T\in CZ_m(\rho)$, $\varepsilon>0$, $\vec\mu$ there are $\Lambda$-Carleson families $\mathcal S_1,\dots,\mathcal S_N$ (each in some dyadic lattice) with
> $$|T^\varepsilon[\vec\mu](x)|\le N\sum_{j=1}^N\sum_{Q\in\mathcal S_j}\prod_{i=1}^m\langle|\mu_i|\rangle_Q\mathbf 1_Q(x)\qquad\text{for every }x\in\mathbb R^n;$$
> (b) for every finite $\Lambda$-Carleson family $\mathcal S$ there is $T\in CZ_m^+(\rho)$ with $\sum_{Q\in\mathcal S}\prod\langle\mu_i\rangle_Q\mathbf 1_Q(x)\le N\,T^\varepsilon[\vec\mu](x)$ for all $x\in\mathbb R^n$, all $\vec\mu\ge0$ and $0<\varepsilon\le\frac14\min_{\mathcal S}\ell_Q$.
> (c) Consequently, let $\sigma_1,\dots,\sigma_m$ be locally finite positive Borel measures and let $\Phi(\vec f;g)$ be defined for bounded Borel $f_i$ with bounded support and Borel $g:\mathbb R^n\to[0,\infty]$, with (M1)–(M3) for inequalities that hold everywhere, and (M4): $g_k\uparrow g$ implies $\Phi(\vec f;g)\le\sup_k\Phi(\vec f;g_k)$. Then $\sup\Phi(\vec f;|T^\varepsilon[f_1\sigma_1,\dots,f_m\sigma_m]|)$ over $T\in CZ_m(\rho)$, $\varepsilon>0$, $\vec f$ and $\sup\Phi(\vec f;\mathcal A_{\mathcal S,m}[|f_1|\sigma_1,\dots,|f_m|\sigma_m])$ over $\Lambda$-Carleson families $\mathcal S$ and $\vec f$ differ at most by the factor $\kappa(N)$.

This covers $L^{p}(\sigma)\to L^q(w)$, $L^p(\sigma)\to L^{q,\infty}(w)$ with arbitrary locally finite measures $\sigma,w$, with or without common atoms.

> **Proposition 1 (what exactly is lost).** Let $0<\delta\le1$, $\mathcal T^\delta=\{T:\|T\|_{L^2\to L^2}\le1,\ C_K\le1,\ \omega(t)\le t^\delta\}$, $\mathcal T^\delta_0=\{T\in\mathcal T^\delta:T1=T^*1=0\}$, and $\mathcal P=\{\Pi_b:\|b\|_{BMO}\le1\}$, where $\Pi_b$ is the David–Journé paraproduct ($\Pi_b1=b$, $\Pi_b^*1=0$, smooth kernel). For every monotone inequality $\Phi$ ($m=1$) the numbers $\|Sp_1(\Lambda)\|_\Phi$, $\|\mathcal T^\delta\|_\Phi$ and $\max(\|\mathcal T_0^\delta\|_\Phi,\|\mathcal P\|_\Phi,\|\mathcal P^*\|_\Phi)$ differ at most by a factor $\kappa(N)$, $N=N(n,\delta,\Lambda)$.

So in passing from cancellative operators to sparse operators one adds exactly the paraproducts with $BMO$ symbols and their adjoints. The next theorems show that this is a real loss.

> **Theorem 2 (dyadic).** The statements (a), (b), (d), (e) of Theorem 3 hold, with the same weights and the same sparse family, for all martingale transforms $T_\varepsilon\in\mathcal M_{\mathcal D_0}$ in place of the operators $T$.
>
> **Theorem 3 (continuous).** There are strictly positive, locally bounded weights $\sigma,w$ on $\mathbb R^n$ and a $\frac38$-sparse family $\mathcal S\subset\mathcal D_0$ such that:
> (a) $\|T\|_{\sigma\to w}\le C_n(\|T\|_{CZ}+\|T1\|_*)$ for every $T$; in particular all $T\in\mathcal K_0$ are bounded with one constant;
> (b) $\mathcal A_{\mathcal S}(f\sigma)\notin L^2(w)$ for some $f\ge0$ in $L^2(\sigma)$;
> (c) there is $T$ with $\|T\|_{CZ}<\infty$, $T^*1=0$ (and $T1\in BMO$) for which $\|T\|_{\sigma\to w}=\infty$.
> (d) There are also strictly positive, locally bounded $\sigma_2,w_2$ with $\|T\|_{\sigma_2\to w_2}\le C_n$ and $\|T\|_{w_2\to\sigma_2}\le C_n$ for all $T\in\mathcal K_0$, while $f\mapsto\mathcal A_{\mathcal S}(f\sigma_2)$ is not bounded even from $L^2(\sigma_2)$ to $L^{2,\infty}(w_2)$, and $f\mapsto\mathcal A_{\mathcal S}(fw_2)$ is not bounded from $L^2(w_2)$ to $L^{2,\infty}(\sigma_2)$.
> (e) For every $1<p<\infty$ there are strictly positive, locally bounded $\sigma,w$ with $\sup_{T\in\mathcal K_0}\|T\|_{p;\sigma\to w}<\infty$ and $\|\mathcal A_{\mathcal S}\|_{p;\sigma\to w}=\infty$.

For operators with $T1,T^*1\in L^\infty$ there are finer sparse bounds, in which averages are replaced by mean oscillations $\Omega(u;Q)=\langle|u-\langle u\rangle_Q|\rangle_Q$: $|\langle Tf_1,f_2\rangle|\le C\sup_{\mathcal S}\sum_{Q\in\mathcal S}|Q|\,\Omega(f_1;Q)\,\Omega(f_2;Q)$ over sparse families ([Li, Theorem 1.2]; one oscillation: [Ler26, DiP]). They do not repair the loss:

> **Proposition 4 (mean oscillations).** For every $N\ge3$ there are bounded weights $\sigma,w$ with bounded support, a $\frac38$-sparse family $\mathcal S'\subset\mathcal D_0$ and $f,g\in L_0^\infty$, $\|f\|_{L^2(\sigma)}=\|g\|_{L^2(w)}=1$, such that
> $$\sup_{T\in\mathcal K_0}\|T\|_{\sigma\to w}\le C_n,\qquad\text{but}\qquad\sum_{Q\in\mathcal S'}|Q|\,\Omega(f\sigma;Q)\,\Omega(gw;Q)\ge c_nN .$$

> **Theorem 4 (how much is lost).** Let $\mathcal S$ be a $\Lambda$-Carleson family in a dyadic lattice and let $r\ge1$ be an integer such that
> (i) every non-maximal $Q\in\mathcal S$ satisfies $\ell_{\hat Q}\le2^r\ell_Q$, where $\hat Q$ is the smallest cube of $\mathcal S$ that strictly contains $Q$; or
> (ii) every $Q\in\mathcal S$ has at most $2^r$ children in $\mathcal S$ (maximal cubes of $\mathcal S$ strictly inside $Q$).
> Then for all weights $\|\mathcal A_{\mathcal S}\|_{\sigma\to w}\le C(n,\Lambda)(1+r)\sup_{T\in\mathcal K_0}\|T\|_{\sigma\to w}$. More precisely, if $\mathcal S$ is finite, there are $M=M(\Lambda)$ operators $T_k$ with $\|T_k\|_{CZ}\le C(n,\Lambda)(1+r)$, $T_k1=T_k^*1=0$, and sets $E_k$ with
> $$\mathcal A_{\mathcal S}h\le\sum_{k=1}^M\mathbf 1_{E_k}T_k(\mathbf 1_{E_k}h)\quad\text{pointwise, for all }0\le h\in L^1_{loc}.$$
> The order $1+r$ is sharp in both cases: for every $N\ge3$ there are a $\frac38$-sparse family with (i) for $r=N+2$ and (ii) for $r=nN$, and bounded weights $\sigma,w$ with $\|T\|_{\sigma\to w}\le C_n$ for all $T\in\mathcal K_0$ and $\|\mathcal A_{\mathcal S}\|_{\sigma\to w}\ge c_nN$.

> **Theorem 5 (one weight).** (a) Let $\mathcal S\subset\mathcal D$ be $\Lambda$-Carleson, $\sigma,w$ weights, $A=\sup_{Q\in\mathcal S}\langle\sigma\rangle_Q\langle w\rangle_Q<\infty$ and $a=\inf_{Q\in\mathcal S}\langle\sigma\rangle_Q\langle w\rangle_Q>0$. Then
> $$\|\mathcal A_{\mathcal S}\|_{\sigma\to w}\le C_n\Lambda\,(1+\log_2(A/a))\,\min\Big\{\sup_{T\in\mathcal K_0}\|T\|_{\sigma\to w},\ \sup_{T\in\mathcal M_{\mathcal D}}\|T\|_{\sigma\to w}\Big\}.$$
> In particular $\|\mathcal A_{\mathcal S}\|_{L^2(w)}\le C_n\Lambda(1+\log_2[w]_{A_2})\sup_{T\in\mathcal K_0}\|T\|_{L^2(w)}$ for every $w\in A_2$, and the same holds with $\mathcal M_{\mathcal D}$ in place of $\mathcal K_0$.
> (b) For every $N\ge3$ there are a weight $w$ on $\mathbb R^n$, bounded and bounded away from $0$, and a $\frac38$-sparse family $\mathcal S\subset\mathcal D_0$ such that $c_n4^{nN}\le[w]_{A_2}\le C_n4^{nN}$ (supremum over all cubes),
> $$\|T\|_{L^2(w)}\le C_n(\|T\|_{CZ}+\|T1\|_*)\,2^{nN}\ \text{ for all }T,\qquad\sup_{T\in\mathcal M_{\mathcal D_0}}\|T\|_{L^2(w)}\le C_n2^{nN},\qquad\|\mathcal A_{\mathcal S}\|_{L^2(w)}\ge c_nN\,2^{nN}.$$

So for individual weights with $[w]_{A_2}\le Q$ the largest loss is of the exact order $\log Q$, both against $\mathcal K_0$ and against martingale transforms. For the weights in (b) the operators of $\mathcal K_0$ have norms of the smallest possible order $[w]_{A_2}^{1/2}$ (Theorem 4 with $\mathcal S=\{Q\}$ gives $\langle w\rangle_Q\langle w^{-1}\rangle_Q\le C_n\sup_{\mathcal K_0}\|T\|^2_{L^2(w)}$ for every cube $Q$).

> **Theorem 6 (the maximal function).** For all weights $\sigma,w$ the norm of $f\mapsto M(f\sigma)$ from $L^2(\sigma)$ to $L^2(w)$ is at most $C_n\sup_{T\in\mathcal K_0}\|T\|_{\sigma\to w}$.

So for the pairs of Theorem 3 the maximal function is bounded in both directions, $L^2(\sigma)\to L^2(w)$ and $L^2(w)\to L^2(\sigma)$, and the unboundedness of the sparse operator has nothing to do with it. For one operator Theorem 6 fails: there are pairs for which $H$ is bounded and $M$ is not [RS, LSU12].

## 2. Claim ledger

| # | Claim | Status | Where |
|---|---|---|---|
| 1 | Theorem 1 | [proved], given [LN, Theorem 13.2, Lemmas 6.3, 6.6, Theorem 3.1] | 3.1, 3.2 |
| 2 | Theorem 1' | [proved], given the same | 3.3 |
| 3 | Proposition 1 | [proved], given David–Journé and sparse domination | 3.4 |
| 4 | Lower bound for the sparse operator, (4.5) | [proved] | 4.3 |
| 5 | Propositions 2 and 3 (upper bounds for one block) | [proved] | 5 |
| 6 | Theorem 3 (a)–(e), Theorem 2 | [proved] ((e): $L^p$ boundedness of $T$ is quoted) | 6.1–6.5 |
| 6' | Proposition 4 | [proved] | 6.6 |
| 7 | Theorem 4 | [proved] | 7 |
| 8 | Theorem 5 (a) | [proved], given the testing theorem for positive dyadic operators | 8.1, 8.2 |
| 9 | Theorem 5 (b) | [proved] | 8.3 |
| 10 | Theorem 6 | [proved], given the dyadic Carleson embedding theorem | 8.1 |
| 11 | In dimension 1 the Hilbert transform of $\sigma_N$ on $P_N$ stays bounded for $N\le9$, two levels | [numerical], sanity check only, `code_A/` | 9.3 |

## 3. The class as a whole

### 3.1. Smooth sparse operators

Fix $\varphi\in C_c^\infty(\mathbb R^n)$ with $\mathbf 1_{\{|x|\le3/4\}}\le\varphi\le\mathbf 1_{\{|x|<1\}}$ and put $\varphi_Q(x)=\varphi((x-c_Q)/\ell_Q)$, so $\mathbf 1_{\frac32Q}\le\varphi_Q\le\mathbf 1_{2Q}$. For a $\Lambda$-Carleson family $\mathcal S$ in a lattice $\mathcal D$ let
$$T_{\mathcal S}[\vec f](x)=\sum_{Q\in\mathcal S}\varphi_Q(x)\prod_{i=1}^m\frac1{|Q|}\int f_i\varphi_Q ,\qquad K_{\mathcal S}(x,\vec y)=\sum_{Q\in\mathcal S}|Q|^{-m}\varphi_Q(x)\prod_{i=1}^m\varphi_Q(y_i).$$

**Lemma 1.** There is $C_1=C_1(n,m,\rho,\Lambda)$ with $C_1^{-1}T_{\mathcal S}\in CZ_m^+(\rho)$, and $\mathcal A_{\mathcal S,m}[|\vec f|]\le T_{\mathcal S}[|\vec f|]$ everywhere.

*Proof.* The last statement holds because $\varphi_Q\ge\mathbf 1_Q$. *Kernel.* Let $r=\max_i|x-y_i|>0$. If a term of $K_{\mathcal S}$ does not vanish, then $x,y_1,\dots,y_m\in2Q$, so $\ell_Q>r/2$; for each side length at most $3^n$ cubes of $\mathcal D$ satisfy $x\in2Q$. Summing the geometric series, $0\le K_{\mathcal S}\le C\sum_{\ell_Q>r/2}\ell_Q^{-nm}\le Cr^{-nm}$, and in the same way $|\nabla K_{\mathcal S}|\le Cr^{-nm-1}$; the series and its derivatives converge locally uniformly on $\{r>0\}$. *(K2).* Let $x',x''\in Q$, $t\ge2$, $y_i\notin tQ$. For $x\in Q$ we have $|x-y_i|\ge(t-1)\ell_Q/2\ge t\ell_Q/4$, so $|K_{\mathcal S}(x',\vec y)-K_{\mathcal S}(x'',\vec y)|\le C\ell_Q(t\ell_Q)^{-nm-1}=C(t\ell_Q)^{-nm}t^{-1}$. Since $\rho$ is increasing and subadditive, $\rho(1)\le\lceil1/s\rceil\rho(s)\le\frac2s\rho(s)$ for $0<s\le1$, that is $t^{-1}\le\frac2{\rho(1)}\rho(t^{-1})$. *(K3).* We first prove
$$|\{\mathcal A_{\mathcal S,m}[\vec f]>\alpha\}|\le C(n,m,\Lambda)\Big(\frac1\alpha\prod\|f_i\|_1\Big)^{1/m},\qquad f_i\ge0.\tag{3.1}$$
We may assume that $\mathcal S$ is finite and $\|f_i\|_1=1$. Let $\lambda=\alpha^{1/m}$, let $\Omega_i$ be the union of the maximal cubes $P\in\mathcal D$ with $\langle f_i\rangle_P>\lambda$, $\Omega=\bigcup\Omega_i$; $|\Omega|\le m/\lambda$. Let $g_i=f_i$ off $\Omega_i$ and $g_i=\langle f_i\rangle_P$ on the maximal cubes $P$ of $\Omega_i$. Then $g_i\le2^n\lambda$ a.e. and $\|g_i\|_1=1$. If $x\notin\Omega$ and $x\in Q\in\mathcal S$, then every maximal cube $P$ of $\Omega_i$ that meets $Q$ lies in $Q$, so $\langle f_i\rangle_Q=\langle g_i\rangle_Q$. Hence off $\Omega$: $\mathcal A_{\mathcal S,m}[\vec f]=\mathcal A_{\mathcal S,m}[\vec g]\le(2^n\lambda)^{m-1}\mathcal A_{\mathcal S}g_1$. With the sets $E_Q$, $|E_Q|\ge\Lambda^{-1}|Q|$, for $u\ge0$: $\int(\mathcal A_{\mathcal S}g_1)u=\sum\langle g_1\rangle_Q\langle u\rangle_Q|Q|\le\Lambda\int M_{\mathcal D}g_1M_{\mathcal D}u\le4\Lambda\|g_1\|_2\|u\|_2$, so $\|\mathcal A_{\mathcal S}g_1\|_2^2\le16\Lambda^2\|g_1\|_2^2\le16\Lambda^22^n\lambda$. By Chebyshev's inequality $|\{x\notin\Omega:\mathcal A_{\mathcal S,m}[\vec f]>\lambda^m\}|\le C\lambda^{-2}\lambda=C/\lambda$. This proves (3.1).
Now $2Q\subset3Q$, and by the Three Lattice Theorem [LN, Theorem 3.1] $\{3Q:Q\in\mathcal D\}=\bigcup_{j\le3^n}\mathcal D^{(j)}$ with dyadic lattices $\mathcal D^{(j)}$. The family $\mathcal S_j=\{3Q:Q\in\mathcal S\}\cap\mathcal D^{(j)}$ is $3^n\Lambda$-Carleson: if $R=3Q_0\in\mathcal D^{(j)}$ and $3Q\subset R$, then $Q\subset R$, $\ell_Q\le\ell_{Q_0}$, and $R$ is a union of $3^n$ cubes of $\mathcal D$ of side $\ell_{Q_0}$, so $\sum_{3Q\subset R}|3Q|\le3^n\cdot3^n\Lambda|Q_0|=3^n\Lambda|R|$. Since $\frac1{|Q|}\int f_i\varphi_Q\le3^n\langle f_i\rangle_{3Q}$ for $f_i\ge0$, we get $T_{\mathcal S}[|\vec f|]\le3^{nm}\sum_j\mathcal A_{\mathcal S_j,m}[|\vec f|]$, and (3.1) gives (K3) with a constant; in particular the series $T_{\mathcal S}[\vec f]$ converges absolutely a.e. (K4) is Fubini's theorem. $\square$

### 3.2. Proof of Theorem 1

*Second inequality.* $|\mathcal A_{\mathcal S,m}[\vec f]|\le\mathcal A_{\mathcal S,m}[|\vec f|]\le C_1\cdot(C_1^{-1}T_{\mathcal S})[|\vec f|]$. By (M1), (M2) and (M3) with $g_1=\dots=g_N$, $N\ge C_1$: $\Phi(\vec f;|\mathcal A_{\mathcal S,m}[\vec f]|)\le\kappa(N)\Phi(|\vec f|;(C_1^{-1}T_{\mathcal S})[|\vec f|])\le\kappa(N)\|CZ_m^+(\rho)\|_\Phi$.

*First inequality.* By [LN, Theorem 13.2] there is $C_2=C_2(n,m,\rho)$ such that for $T\in CZ_m(\rho)$ and $\vec f$ there are $3^n$ lattices and families $\mathcal S_j$ in them, $14\cdot3^n$-Carleson, with $|T[\vec f]|\le C_2\sum_{j\le3^n}\mathcal A_{\mathcal S_j,m}[|\vec f|]$ a.e. By [LN, Lemma 6.6] a $\Lambda_0$-Carleson family is a union of $k$ families that are $(1+\frac{\Lambda_0-1}k)$-Carleson; so the right side is at most $C_2$ times a sum of $N_0=N_0(n,\Lambda)$ operators from $Sp_m(\Lambda)$, applied to $|\vec f|$. With $N\ge\max(C_2,N_0)$, (M1)–(M3) give $\Phi(\vec f;|T[\vec f]|)\le\kappa(N)\|Sp_m(\Lambda)\|_\Phi$. The third inequality is trivial. $\square$

*Remark (condition (M2)).* If the inequality uses the cancellation of $f$, sparse operators lose information even for the class as a whole. Example: $n=m=1$, $f=\mathbf 1_{[0,1)}-\mathbf 1_{[-1,0)}$, $\mathcal S=\{[0,2^k):0\le k\le M\}$ (a $2$-Carleson family). Then $\|\mathcal A_{\mathcal S}f\|_{L^1}=M+1$, while $\|Tf\|_{L^1}\le C_\delta$ for all $T\in\mathcal T^\delta$, because $f$ is a multiple of an atom of $H^1$. For such inequalities one needs sparse bounds adapted to cancellation, see [CLR].

### 3.3. Proof of Theorem 1'

(a) Let $h_i=\mu_i*\eta_\varepsilon\in L_0^\infty$, $H_i=|\mu_i|*\eta_\varepsilon\ge|h_i|$. By [LN, Theorem 13.2], $|T[\vec h]|\le C_2\sum_j\mathcal A_{\mathcal S_j,m}[\vec H]$ a.e., with $\mathcal S_j\subset\mathcal D^{(j)}$, $\Lambda_0$-Carleson, $\Lambda_0=14\cdot3^n$. (The right side is at most $C\sum_j\prod_{i\ge2}\|H_i\|_\infty\mathcal A_{\mathcal S_j}H_1\in L^2$, so $T[\vec h]\in L^1_{loc}$ and $T^\varepsilon[\vec\mu]$ is continuous.) Hence for **every** $x$
$$|T^\varepsilon[\vec\mu](x)|\le C_2\sum_j\sum_{Q\in\mathcal S_j}I_Q(x)\prod_i\langle H_i\rangle_Q,\qquad I_Q(x)=\int_Q\eta_\varepsilon(z-x)dz\le1.$$
*Cubes with $\ell_Q\ge\varepsilon$.* If $I_Q(x)\ne0$, then $x\in3Q$. Also $\langle H_i\rangle_Q=|Q|^{-1}\int(\eta_\varepsilon*\mathbf 1_Q)d|\mu_i|\le3^n\langle|\mu_i|\rangle_{3Q}$. So these cubes contribute at most $3^{nm}\sum_{Q\in\mathcal S_j,\ell_Q\ge\varepsilon}\mathbf 1_{3Q}(x)\prod_i\langle|\mu_i|\rangle_{3Q}$, and the cubes $3Q$ form $3^n$ families in dyadic lattices that are $3^n\Lambda_0$-Carleson (proof of Lemma 1).
*Cubes with $\ell_Q<\varepsilon$.* If $I_Q(x)\ne0$, then $Q\subset B(x,2\varepsilon)$, $\langle H_i\rangle_Q\le\|\eta\|_\infty\varepsilon^{-n}|\mu_i|(B(x,3\varepsilon))$ and $I_Q(x)\le\|\eta\|_\infty\varepsilon^{-n}|Q|$. The cubes of $\mathcal D^{(j)}$ of the generation with sides in $[\varepsilon,2\varepsilon)$ that meet $B(x,2\varepsilon)$ are at most $6^n$ in number, so by the Carleson condition $\sum_{Q\in\mathcal S_j,\ell_Q<\varepsilon,Q\subset B(x,2\varepsilon)}|Q|\le\Lambda_06^n(2\varepsilon)^n$. Hence these cubes contribute at most $C\prod_i\varepsilon^{-n}|\mu_i|(B(x,3\varepsilon))$. Take one generation $\mathcal G$ of cubes $P\in\mathcal D^{(1)}$ with $\varepsilon\le\ell_P<2\varepsilon$; if $x\in P$ then $B(x,3\varepsilon)\subset7P$, so the last product is at most $C\sum_{P\in\mathcal G}\mathbf 1_{7P}(x)\prod_i\langle|\mu_i|\rangle_{7P}$. The cubes $7P$, $P\in\mathcal G$, split into $7^n$ families of cubes that tile $\mathbb R^n$; each of them is one generation of a dyadic lattice, so it is $\Lambda$-Carleson for every $\Lambda>1$.
All families are independent of $x$, their number is $C(n)$, and [LN, Lemma 6.6] makes them $\Lambda$-Carleson.

(b) Let $T=C_1^{-1}T_{\mathcal S}$. Since $\eta$ is even, $T_{\mathcal S}^\varepsilon[\vec\mu](x)=\sum_{Q\in\mathcal S}\varphi_Q^\varepsilon(x)\prod_i|Q|^{-1}\int\varphi_Q^\varepsilon d\mu_i$ with $\varphi_Q^\varepsilon=\varphi_Q*\eta_\varepsilon$, and $\varphi_Q^\varepsilon\ge\mathbf 1_Q$ for $\varepsilon\le\ell_Q/4$, because $\varphi_Q=1$ on $\frac32Q$.

(c) One inequality follows from (a), (M1)–(M3). For the other one take finite $\mathcal S_k\uparrow\mathcal S$, use (b) and (M1)–(M3) for $\mathcal S_k$, and then (M4). $\square$

### 3.4. Proof of Proposition 1

$\|Sp_1(\Lambda)\|_\Phi$ and $\|\mathcal T^\delta\|_\Phi$ are equivalent by the proof of Theorem 1: $T_{\mathcal S}$ is bounded on $L^2$ ($|\langle T_{\mathcal S}f,g\rangle|\le C\sum_{\mathcal S}|Q|\langle|f|\rangle_{3Q}\langle|g|\rangle_{3Q}\le C\int MfMg$), its kernel is symmetric with $\omega(t)\le Ct\le Ct^\delta$; and operators of $\mathcal T^\delta$ satisfy the pointwise sparse domination with $C(n,\delta)$. Let $T\in\mathcal T^\delta$, $b_1=T1$, $b_2=T^*1$. Then $\|b_i\|_{BMO}\le C$, and $T_0=T-\Pi_{b_1}-\Pi_{b_2}^*$ satisfies $T_01=0$, $T_0^*1=0$ and has the norms and kernel constants of $\mathcal T^\delta$ up to a factor $C(n,\delta)$ [DJ]. Since $|Tf|\le|T_0f|+|\Pi_{b_1}f|+|\Pi_{b_2}^*f|$, (M1) and (M3) give $\|\mathcal T^\delta\|_\Phi\le\kappa(N)\max(\dots)$. Conversely, each of the three classes is contained in $C(n,\delta)\mathcal T^\delta$. $\square$

## 4. The tree of cubes and the weights

### 4.1. Cubes

Fix $n\ge1$, $N\ge3$ and put
$$a=4^n,\qquad K=2^{nN}\ (\ge8^n\ge2\cdot3^n,\ \ge a).$$
For a cube $P=p+[0,\ell)^n$ let $s=s(P)=2^{-N}\ell$, and let $\mathbf 1=(1,\dots,1)$.

* *Chain.* $P=P_0\supset P_1\supset\dots\supset P_N$: $P_1=p+[0,\ell/2)^n$ and $P_i=p+\frac\ell4\mathbf 1+[0,2^{-i}\ell)^n$ for $2\le i\le N$. These are dyadic subcubes of $P$, $\ell_{P_i}=2^{-i}\ell$.
* *Core.* $C(P)=3P_N$. It is a union of $3^n$ dyadic subcubes of $P$ of side $s$.
* *Cells.* $\mathcal G^+(P)$: all $K$ dyadic subcubes of $P$ of side $s$. $\mathcal G(P)$: those not contained in the core; $\#\mathcal G(P)=K-3^n\ge K/2$. $P^*=\bigcup\mathcal G(P)=P\setminus C(P)$.
* *Children.* For $G=g+[0,s)^n\in\mathcal G(P)$ let $G^\circ=g+[\frac s4,\frac s2)^n$, a dyadic subcube of $G$ of side $s/4$, $|G^\circ|=|G|/a$. The set $G\setminus G^\circ$ is a *shell*.
* *Tree.* $\mathcal P_0=\{Q_0\}$, $Q_0=[0,1)^n$, and $\mathcal P_{j+1}=\{G^\circ:P\in\mathcal P_j,G\in\mathcal G(P)\}$, $0\le j<K$. All cubes of $\mathcal P_j$ have the same side. $\mathcal P=\bigcup_{j\le K}\mathcal P_j$ are the *tree cubes*. $Z_P=P\setminus\bigcup_{G\in\mathcal G(P)}G^\circ$ for $P\in\mathcal P_j$, $j<K$, and $Z_P=P$ for $P\in\mathcal P_K$. The sets $Z_P$, $P\in\mathcal P$, form a partition of $Q_0$.
* *Shell of a tree cube.* $sh(Q_0)=\mathbb R^n\setminus Q_0$; if $R=G^\circ$, then $sh(R)=G\setminus G^\circ$. The sets $sh(R)$, $R\in\mathcal P$, are pairwise disjoint; if $R\in\mathcal P_i$, $i\ge1$, then $sh(R)\subset Z_{R'}$ for some $R'\in\mathcal P_{i-1}$.

Distances: since $\ell/4=2^{N-2}s\ge2s$,
$$\operatorname{dist}(P_N,P^c)\ge\tfrac14\ell_P,\quad\operatorname{dist}(C(P),P^c)\ge s,\quad\operatorname{dist}(G,P_N)\ge s\ (G\in\mathcal G(P)),\quad\operatorname{dist}(G^\circ,G^c)=\tfrac s4.\tag{4.1}$$
Lebesgue measure: one step multiplies the measure by $a^{-1}(1-3^nK^{-1})$, so for $R\in\mathcal P_i$, $G\in\mathcal G(R)$ and $j>i$
$$\sum_{P\in\mathcal P_j}|P|=a^{-j}(1-3^nK^{-1})^j,\qquad\sum_{P\in\mathcal P_j,P\subset G}|P|\le a^{i-j}|G|.\tag{4.2}$$

### 4.2. Weights

$$\sigma_N=\begin{cases}a^j&\text{on }C(P),\ P\in\mathcal P_j,\ j<K,\\a^K&\text{on }P\in\mathcal P_K,\\0&\text{elsewhere,}\end{cases}\qquad\qquad w_N=\begin{cases}a^{-j}&\text{on }P_N,\ P\in\mathcal P_j,\ j<K,\\0&\text{elsewhere.}\end{cases}$$

**(4.3)** $\sigma_N(R)=a^j|R|$ for every dyadic cube $R\subset P\in\mathcal P_j$, $j<K$, with $\ell_R\ge s(P)$; and $\sigma_N(P)=a^j|P|$ for $P\in\mathcal P_j$, $j\le K$. *Proof.* The second statement is true for $j=K$. If it is true for $j+1$, then for $G\in\mathcal G(P)$, $P\in\mathcal P_j$, we get $\sigma_N(G)=\sigma_N(G^\circ)=a^{j+1}|G|/a=a^j|G|$, and $\sigma_N=a^j$ on the core; summing over the cells in $R$ gives both statements for $j$. $\square$

In particular $\sigma_N(Q_0)=1$; $0\le w_N\le1$, $w_N(Q_0)\le1$.

More generally, a weight $\sigma$ is called **admissible** with the constant $C_0\ge1$ if
(S0) $\sigma\le1$ on $\mathbb R^n\setminus Q_0$; (S1) $\sigma\le C_0a^j$ on $Z_P$ for $P\in\mathcal P_j$, $0\le j\le K$; (S2) for $P\in\mathcal P_j$, $j<K$, all cells $G\in\mathcal G(P)$ have the same average $\sigma(G)/|G|=:h_P$, and $h_P\le C_0a^j$.
By (4.3) $\sigma_N$ is admissible with $C_0=1$. Since $C(P)\subset Z_P$, (S1) and (S2) give
$$\sigma(G)\le C_0a^j|G|\qquad\text{for all }G\in\mathcal G^+(P),\ P\in\mathcal P_j,\ j<K.\tag{4.4}$$

### 4.3. The sparse family and the lower bound

$\mathcal S_N=\{P_i:P\in\mathcal P_j,0\le j<K,0\le i\le N\}\subset\mathcal D_0$. For $i<N$ let $E(P_i)=P_i\setminus(P_{i+1}\cup\bigcup_{G\in\mathcal G(P),G\subset P_i\setminus P_{i+1}}G^\circ)$, and $E(P_N)=P_N$. Every cube of $\mathcal S_N$ strictly inside $P_i$ lies in $P_{i+1}$ or in one of these $G^\circ$ (no tree cube meets the core in which $P_N$ lies). So the sets $E(\cdot)$ are disjoint, and $|E(P_i)|\ge(1-2^{-n})(1-4^{-n})|P_i|\ge\frac38|P_i|$: the family is $\frac38$-sparse, hence $\frac83$-Carleson. The smallest cube of $\mathcal S_N$ that strictly contains a cube $Q$ has side at most $2^{N+2}\ell_Q$ (the worst case is $Q=G^\circ$, $G\subset P_0\setminus P_1$), and every cube of $\mathcal S_N$ has at most $K=2^{nN}$ children.

By (4.3) $\langle\sigma_N\rangle_{P_i}=a^j$ for $0\le i\le N$, so $\mathcal A_{\mathcal S_N}\sigma_N\ge(N+1)a^j$ on $P_N$, $P\in\mathcal P_j$, and with $|P_N|=|P|/K$ and (4.2)
$$\int(\mathcal A_{\mathcal S_N}\sigma_N)^2w_N\ge(N+1)^2\sum_{j<K}a^j\sum_{P\in\mathcal P_j}\frac{|P|}K=\frac{(N+1)^2}K\sum_{j<K}\Big(1-\frac{3^n}K\Big)^j\ge\frac{(N+1)^2}{3^n}(1-e^{-3^n})\ge\frac{(N+1)^2}{2\cdot3^n}.\tag{4.5}$$
Since $\|\mathbf 1_{Q_0}\|_{L^2(\sigma_N)}=1$, $\|\mathcal A_{\mathcal S_N}\|_{\sigma_N\to w_N}\ge c_n(N+1)$.

## 5. Upper bounds for one block

### 5.1. Three lemmas

In this section $T$ is an operator with $\|T\|_{CZ}\le1$. We put $\tilde\omega(t)=\omega(\min(t,\frac12))$; only these values of $\omega$ are used, and $\omega(\frac12)\log2\le\int_{1/2}^1\omega\frac{dt}t\le1$. We use that $\int k(z-y)|h(y)|dy\le\|k\|_1Mh(z)$ for nonincreasing functions $k$ of $|\cdot|$.

**Lemma 2.** Let also $\|T1\|_*\le1$. For a cube $P$ and $0<\theta<\frac12$: $|T\mathbf 1_P|\le C(n,\theta)$ a.e. on $\{x\in P:\operatorname{dist}(x,P^c)\ge\theta\ell_P\}$.

*Proof.* Let $P_\theta$ be this set. On $P$, $T1=b+const$ with $|b|\le1$, so for a.e. $x\in P_\theta$: $T\mathbf 1_P(x)=b(x)+c-T\mathbf 1_{2P\setminus P}(x)-\int_{(2P)^c}(K(x,y)-K(c_P,y))dy$. The third term is at most $(\theta\ell_P)^{-n}(2\ell_P)^n$. In the last one $|x-c_P|\le\frac12\ell_P\le\frac12|y-c_P|$, so it is at most $C_n\int_{\ell_P}^\infty\tilde\omega(\frac{\ell_P}{2t})\frac{dt}t\le C_n$. So $|T\mathbf 1_P-c|\le C(n,\theta)$ on $P_\theta$, and $\int_{P_\theta}|T\mathbf 1_P|^2\le|P|$ gives $|c|\le C(n,\theta)$. $\square$

**Lemma 3 (oscillation).** Let $G$ be a cube of side $s$, $G^\circ\subset G$ a cube of side $s/4$ with $\operatorname{dist}(G^\circ,G^c)\ge s/4$, and let $h\in L^2$ vanish on $G$. Then for a.e. $x\in G^\circ$
$$|Th(x)|\le C_n\Big[\Big(\frac1{|G|}\int_G|Th|^2\Big)^{1/2}+\inf_GMh\Big].$$

*Proof.* Let $x,z\in G^\circ$, $y\notin G$, $z'\in G$. Then $|x-z|\le\frac s4$, $|x-y|,|z-y|\ge\frac s4$, $|z'-y|\le|x-y|+s\le5|x-y|$. If $|x-y|<\frac s2$, then $|K(x,y)|+|K(z,y)|\le2\cdot4^ns^{-n}$ and $|z'-y|<\frac32s$. If $|x-y|\ge\frac s2$, then $|x-z|\le\frac12|x-y|$ and $|K(x,y)-K(z,y)|\le\tilde\omega(\frac s{4|x-y|})|x-y|^{-n}\le5^n\min\{\omega(\tfrac12)(\tfrac s2)^{-n},\tilde\omega(\tfrac{2s}{|z'-y|})|z'-y|^{-n}\}$ up to a constant $C_n$. So $|Th(x)-Th(z)|\le\int k(z'-y)|h(y)|dy$, where $k(v)=C_n\big(s^{-n}\mathbf 1_{|v|<\frac32s}+\min\{\omega(\tfrac12)s^{-n},\tilde\omega(2s/|v|)|v|^{-n}\}\big)$ is nonincreasing in $|v|$ with integral at most $C_n$. Hence $|Th(x)-Th(z)|\le C_n\inf_GMh$. Average over $z\in G^\circ$ and use $|G^\circ|=4^{-n}|G|$. $\square$

**Lemma 4 (replacement by averages).** Let $\mathcal G$ be a finite family of disjoint cubes of the same side $s$, let $g\in L^2$ vanish off $\bigcup\mathcal G$, $m_G=\langle g\rangle_G$, $|m|_G=\langle|g|\rangle_G$, $\tilde g=\sum_{\mathcal G}m_G\mathbf 1_G$, $F=\sum_{\mathcal G}|m|_G\mathbf 1_G$. For a.e. $x$ with $\operatorname{dist}(x,G)\ge s$ for all $G\in\mathcal G$, and all $z$ with $|x-z|\le s$: $|Tg(x)-T\tilde g(x)|\le C_nMF(z)$.

*Proof.* $u_G=(g-m_G)\mathbf 1_G$ has integral $0$ and $\|u_G\|_1\le2|m|_G|G|$. For $y,y'\in G$: $|y-c_G|\le\frac s2\le\frac12|x-y|$, $|x-y'|\le2|x-y|$, $|z-y'|\le2|x-y'|\le4|x-y|$. So $|Tu_G(x)|\le\int_G|K(x,y)-K(x,c_G)||u_G(y)|dy\le2|m|_G|G|\sup_{y\in G}\tilde\omega(\tfrac s{2|x-y|})|x-y|^{-n}\le C_n|m|_G\int_Gk(z-y')dy'$ with $k(v)=\min\{\omega(\frac12)s^{-n},\tilde\omega(2s/|v|)|v|^{-n}\}$. Sum over $G$. $\square$

*Dyadic versions.* For $T_\varepsilon\in\mathcal M_{\mathcal D}$ and cubes of $\mathcal D$:
(L2) $|T_\varepsilon\mathbf 1_P|\le1$ everywhere, since only $I\supsetneq P$ matter and $\sum_{I\supsetneq P}(2^n-1)|P|/|I|=1$;
(L3) if $h$ vanishes on $G$, then $T_\varepsilon h$ is constant on $G$ (if $I\subset G$, then $(h,h_I^\eta)=0$; if $I\supsetneq G$, then $h_I^\eta$ is constant on $G$), so $|T_\varepsilon h|\le(|G|^{-1}\int_G|T_\varepsilon h|^2)^{1/2}$ on $G$;
(L4) $T_\varepsilon g=T_\varepsilon\tilde g$ off $\bigcup\mathcal G$ (if $\int u=0$ and $u$ is supported in $G$, then $(u,h_I^\eta)=0$ unless $I\subset G$).
So in the proofs below $T$ may be replaced by $T_\varepsilon\in\mathcal M_{\mathcal D_0}$; the terms with $M$ then disappear.

### 5.2. The concentrated weight

**Proposition 2.** Let $\sigma$ be admissible with the constant $C_0$, $\|T\|_{CZ}\le1$, $\|T1\|_*\le1$. Then $\|T\|^2_{\sigma\to w_N}\le C_nC_0$. The same holds for $T\in\mathcal M_{\mathcal D_0}$.

*Proof.* Let $f\in L_0^\infty$; then $f\sigma\in L^2$ has bounded support. Fix $P=P^{(j)}\in\mathcal P_j$, $j<K$, with the ancestors $P^{(i)}\in\mathcal P_i$ and the cells $G^{(i)}\in\mathcal G(P^{(i)})$, $P^{(i+1)}=(G^{(i)})^\circ$, $0\le i<j$. Then $\mathbb R^n=sh(P^{(0)})\cup P^{(0)}$ and $P^{(i)}=(P^{(i)}\setminus G^{(i)})\cup sh(P^{(i+1)})\cup P^{(i+1)}$, so
$$f\sigma=f\sigma\mathbf 1_{C(P)}+f\sigma\mathbf 1_{P^*}+f\sigma\mathbf 1_{sh(P)}+\sum_{i<j}\big(f\sigma\mathbf 1_{P^{(i)}\setminus G^{(i)}}+f\sigma\mathbf 1_{sh(P^{(i)})}\big).\tag{5.1}$$
We estimate the images of the five kinds of terms on $P_N$ and sum with the weight $a^{-j}$.

**Step 1 (core).** $a^{-j}\int|T(f\sigma\mathbf 1_{C(P)})|^2\le a^{-j}\int_{C(P)}|f|^2\sigma^2\le C_0\int_{C(P)}|f|^2d\sigma$ by (S1). The cores of all tree cubes are disjoint, so the sum over $P$ is at most $C_0\|f\|^2_{L^2(\sigma)}$.

**Step 2 (cells of $P$; the only place where $T1$ is used).** For a set $E$ with $\sigma(E)>0$ let $[f]_E=\sigma(E)^{-1}\int_Ef\,d\sigma$ (and $[f]_E=0$ if $\sigma(E)=0$). Let
$$D_Pf=\sum_{G\in\mathcal G(P)}([f]_G-[f]_{P^*})\mathbf 1_G .$$
If $P'\subsetneq P$ are tree cubes, then $P'$ lies in one cell of $P$, $D_Pf$ is constant on $P'$ and $\int D_{P'}f\,d\sigma=0$; so the functions $D_Pf$ are orthogonal in $L^2(\sigma)$, and $\int fD_Pf\,d\sigma=\|D_Pf\|^2_{L^2(\sigma)}$. By Bessel's inequality
$$\sum_P\sum_{G\in\mathcal G(P)}|[f]_G-[f]_{P^*}|^2\sigma(G)\le\|f\|_{L^2(\sigma)}^2.\tag{5.2}$$
By (S2) the average of $f\sigma\mathbf 1_{P^*}$ over $G$ is $h_P[f]_G$. By (4.1) and Lemma 4 (with $z=x$), for a.e. $x\in P_N$
$$|T(f\sigma\mathbf 1_{P^*})(x)|\le h_P\Big|T\Big(\sum_G[f]_G\mathbf 1_G\Big)(x)\Big|+C_nh_PM\Big(\sum_G[|f|]_G\mathbf 1_G\Big)(x).$$
Here $\sum_G[f]_G\mathbf 1_G=D_Pf+[f]_{P^*}(\mathbf 1_P-\mathbf 1_{C(P)})$, and $|T\mathbf 1_P|,|T\mathbf 1_{C(P)}|\le C_n$ on $P_N$ by Lemma 2 ($P_N$ is the middle cube of $C(P)=3P_N$). Also $\sum_G[|f|]_G\mathbf 1_G\le[|f|]_{P^*}+|D_P|f||$. Hence, using $h_P\le C_0a^j$, $h_P|G|=\sigma(G)$ and $h_P|P_N|=\sigma(P^*)/\#\mathcal G(P)\le2\sigma(P^*)/K$,
$$a^{-j}\int_{P_N}|T(f\sigma\mathbf 1_{P^*})|^2\le C_na^{-j}h_P^2\Big[\int(|D_Pf|^2+|D_P|f||^2)dx+[|f|]_{P^*}^2|P_N|\Big]\le C_nC_0\Big[\|D_Pf\|^2_{L^2(\sigma)}+\|D_P|f|\|^2_{L^2(\sigma)}+\frac1K\int_{P^*}|f|^2d\sigma\Big].$$
We sum over $P\in\mathcal P_j$, $j<K$, with (5.2) for $f$ and $|f|$; the last terms give at most $\frac1K\cdot K\|f\|^2_{L^2(\sigma)}$. So the total is at most $C_nC_0\|f\|^2_{L^2(\sigma)}$.

**Step 3 (ancestors and shells).** Let $R\in\mathcal P_i$, $i\leq K$, and let $V_R=|f|\sigma\mathbf 1_{sh(R)}$. By (S0) and (S1) $\int V_R^2dx\le C_0a^i\int_{sh(R)}|f|^2d\sigma$. For $i<K$ let $m_G=\langle f\sigma\rangle_G$, $|m|_G=\langle|f|\sigma\rangle_G$ for $G\in\mathcal G^+(R)$, $\tilde F_R=\sum_{\mathcal G^+(R)}m_G\mathbf 1_G$, $F_R=\sum_{\mathcal G^+(R)}|m|_G\mathbf 1_G$. By the Cauchy–Schwarz inequality and (4.4)
$$\int F_R^2dx=\sum_G|m|_G^2|G|\le\sum_G\frac{\sigma(G)}{|G|}\int_G|f|^2d\sigma\le C_0a^i\int_R|f|^2d\sigma.$$
For $G\in\mathcal G(R)$ define $\delta_G\ge0$ by
$$\delta_G^2=\frac1{|G|}\int_G\Big(|T\tilde F_R|^2+(MF_R)^2+|T(f\sigma\mathbf 1_{sh(R)})|^2+(MV_R)^2\Big)dx.$$
With $X_R=\int_{R\cup sh(R)}|f|^2d\sigma$ the boundedness of $T$ and $M$ on $L^2(dx)$ gives
$$\sum_{G\in\mathcal G(R)}\delta_G^2|G|\le C_nC_0a^iX_R,\qquad\sum_{R\in\mathcal P_i}X_R\le2\|f\|^2_{L^2(\sigma)}.\tag{5.3}$$
*Claim:* for $G\in\mathcal G(R)$ and a.e. $x\in G^\circ$
$$|T(f\sigma\mathbf 1_{R\setminus G})(x)|+|T(f\sigma\mathbf 1_{sh(R)})(x)|\le C_n\delta_G.\tag{5.4}$$
The second term: $f\sigma\mathbf 1_{sh(R)}$ vanishes on $R\supset G$, so Lemma 3 applies. The first term: let $g=f\sigma\mathbf 1_{R\setminus G}$, $h=\tilde F_R\mathbf 1_{R\setminus G}$. For the cells $G'\ne G$ of $\mathcal G^+(R)$ with $\operatorname{dist}(x,G')<s$ (at most $3^n$ of them; $\operatorname{dist}(x,G')\ge s/4$) we use the size of the kernel: $|T(g\mathbf 1_{G'})(x)|+|T(h\mathbf 1_{G'})(x)|\le2\cdot4^n|m|_{G'}\le C_n\inf_GMF_R$. For the other cells we use Lemma 4. So $|Tg(x)-Th(x)|\le C_n\inf_GMF_R$. By Lemma 3 $|Th(x)|\le C_n[(|G|^{-1}\int_G|Th|^2)^{1/2}+\inf_GMF_R]$, and $Th=T\tilde F_R-m_GT\mathbf 1_G$, where $|G|^{-1}\int_G|m_GT\mathbf 1_G|^2\le|m|_G^2\le C_n(\inf_GMF_R)^2$. This proves the claim.
Finally, on $P_N$ the shell of $P$ itself is at distance at least $\ell_P/4$, so by the Cauchy–Schwarz inequality
$$|T(f\sigma\mathbf 1_{sh(P)})|\le\int_{|x-y|\ge\ell_P/4}\frac{V_P(y)}{|x-y|^n}dy\le C_n|P|^{-1/2}\|V_P\|_2,\quad a^{-j}\int_{P_N}|T(f\sigma\mathbf 1_{sh(P)})|^2\le\frac{C_nC_0}K\int_{sh(P)}|f|^2d\sigma,\tag{5.5}$$
and the sum over all $P$ is at most $C_nC_0K^{-1}\|f\|^2_{L^2(\sigma)}$, because the shells are disjoint.

**Step 4 (summation over ancestors).** *For arbitrary numbers $\delta_G\ge0$*, with the notation of (5.1),
$$\sum_{j\le K}\sum_{P\in\mathcal P_j}a^{-j}|P|\Big(\sum_{i<j}\delta_{G^{(i)}}\Big)^2\le\sum_{i<K}\sum_{R\in\mathcal P_i}a^{-i}\sum_{G\in\mathcal G(R)}\delta_G^2|G|.\tag{5.6}$$
Indeed $(\sum_{i<j}\delta_{G^{(i)}})^2\le(\sum_{i<j}a^{i/2})(\sum_{i<j}a^{-i/2}\delta_{G^{(i)}}^2)\le a^{j/2}\sum_{i<j}a^{-i/2}\delta^2_{G^{(i)}}$, since $a^{1/2}\ge2$. After changing the order of summation the coefficient of $\delta_G^2$, $G\in\mathcal G(R)$, $R\in\mathcal P_i$, is by (4.2) at most $a^{-i/2}\sum_{j>i}a^{-j/2}a^{i-j}|G|=a^{-i}|G|\sum_{l\ge1}a^{-3l/2}\le a^{-i}|G|$.
Since $|P_N|=|P|/K$, (5.4), (5.6) and (5.3) give
$$\sum_{j<K}\sum_{P\in\mathcal P_j}a^{-j}\int_{P_N}\Big|\sum_{i<j}T(f\sigma\mathbf 1_{P^{(i)}\setminus G^{(i)}}+f\sigma\mathbf 1_{sh(P^{(i)})})\Big|^2\le\frac{C_n}K\sum_{i<K}\sum_{R\in\mathcal P_i}C_0X_R\le C_nC_0\|f\|^2_{L^2(\sigma)}.$$
This finishes the proof for $T$. For $T_\varepsilon\in\mathcal M_{\mathcal D_0}$ replace Lemmas 2–4 by (L2)–(L4) (in (5.5) use (L3) on $P$ and $\int_P|T_\varepsilon(f\sigma\mathbf 1_{sh(P)})|^2\le\|V_P\|_2^2$). $\square$

### 5.3. The spread weight

**Proposition 3.** Let $v_N=a^{-j}$ on $Z_P$, $P\in\mathcal P_j$, $0\le j\le K$, and $v_N=1$ on $\mathbb R^n\setminus Q_0$. Let $\sigma$ be admissible with the constant $C_0$ and $\|T\|_{CZ}\le1$ (no condition on $T1$). Then $\|T\|^2_{\sigma\to v_N}\le C_nC_0K$. The same holds for $T\in\mathcal M_{\mathcal D_0}$.

*Proof.* **Step 1.** *Let $\mathcal R\subset\mathcal P_l$ and $E=\mathbb R^n\setminus\bigcup\mathcal R$. Then*
$$\int_E\Big|T\Big(\sum_{R\in\mathcal R}f\sigma\mathbf 1_R\Big)\Big|^2dx\le C_nC_0a^l\sum_{R\in\mathcal R}\int_R|f|^2d\sigma.\tag{5.7}$$
The parts $f\sigma\mathbf 1_{Z_R}$ satisfy this by (S1) and the $L^2(dx)$ bound; this is everything if $l=K$. Let $l<K$ and let $\mathcal G$ be the family of all cells $G\in\mathcal G(R)$, $R\in\mathcal R$; they are disjoint and have the same side $s$. Let $g=\sum_{\mathcal G}f\sigma\mathbf 1_{G^\circ}$ and $m_G,|m|_G,\tilde g,F$ as in Lemma 4. If $x\in E$, then $x\notin G$, so $\operatorname{dist}(x,G^\circ)\ge s/4$ for all $G\in\mathcal G$. For the at most $3^n$ cells with $\operatorname{dist}(x,G)<s$ we have $|T(g\mathbf 1_G)(x)|\le4^n|m|_G\le C_nMF(x)$; for the others we use Lemma 4. So
$$|Tg(x)|\le|T\tilde g(x)|+\sum_{G:\operatorname{dist}(x,G)<s}|m_G||T\mathbf 1_G(x)|+C_nMF(x),$$
and the $L^2(dx)$ norm squared of the right side is at most $C_n\sum_{\mathcal G}|m|_G^2|G|\le C_n\sum_{\mathcal G}\frac{\sigma(G^\circ)}{|G|}\int_{G^\circ}|f|^2d\sigma\le C_nC_0a^l\sum_{\mathcal R}\int_R|f|^2d\sigma$.

**Step 2.** Let $P\in\mathcal P_j$, $j\le K$, $x\in Z_P$. We use (5.1) with $f\sigma\mathbf 1_P$ in place of the first two terms. By (S1) for $f\sigma\mathbf 1_{Z_P}$ and (if $j<K$) by (5.7) with $\mathcal R=\{G^\circ:G\in\mathcal G(P)\}\subset\mathcal P_{j+1}$, $\int_{Z_P}|T(f\sigma\mathbf 1_P)|^2\le C_nC_0a^j\int_P|f|^2d\sigma$. Also $\int|T(f\sigma\mathbf 1_{sh(P)})|^2\le\|V_P\|_2^2\le C_0a^j\int_{sh(P)}|f|^2d\sigma$. The other terms are bounded by $C_n\sum_{i<j}\delta_{G^{(i)}}$ on $P$, by (5.4). With (5.6) and (5.3)
$$\int_{Q_0}|T(f\sigma)|^2v_N\le C_nC_0\sum_{j\le K}\sum_{P\in\mathcal P_j}X_P+C_n\sum_{i<K}\sum_{R\in\mathcal P_i}C_0X_R\le C_nC_0K\|f\|^2_{L^2(\sigma)}.$$
**Step 3.** On $\mathbb R^n\setminus Q_0$: $\int_{Q_0^c}|T(f\sigma)|^2\le2\int_{Q_0^c}|f|^2\sigma^2+2\int_{Q_0^c}|T(f\sigma\mathbf 1_{Q_0})|^2\le C_nC_0\|f\|^2_{L^2(\sigma)}$ by (S0) and (5.7) with $\mathcal R=\{Q_0\}$, $l=0$. For $T_\varepsilon$ use (L3), (L4). $\square$

## 6. Proof of Theorems 2 and 3

### 6.1. Gluing

Let $\beta_k=16^ke_1+Q_0$, $k=1,2,\dots$, $e_1=(1,0,\dots,0)$, and $U_k=\{x:\operatorname{dist}(x,\beta_k)\le1\}$. Then
$$|x-y|\ge2^{k+l}\ (x\in\beta_k,y\in\beta_l,k\ne l),\qquad\sum_{k:x\notin U_k}\operatorname{dist}(x,\beta_k)^{-n}\le C_n\ (x\in\mathbb R^n).\tag{6.1}$$
(For $k>l\ge1$: $16^k-16^l-1\ge\frac12 16^k\ge2^{k+l}$. For the sum: $\operatorname{dist}(x,\beta_k)\ge c16^k$ for all $k$ with at most two exceptions.)

**Lemma 5.** Let $1<p<\infty$ and let $T$ be a linear operator such that $T$ is bounded on $L^p(dx)$, $T^*$ is bounded on $L^{p'}(dx)$, with norms at most $B$, and $|Th(x)|,|T^*h(x)|\le B\operatorname{dist}(x,\beta)^{-n}\|h\|_1$ for every cube $\beta$, $h\in L^\infty$ supported in $\beta$, and a.e. $x$ with $\operatorname{dist}(x,\beta)>0$. Let $\sigma^{(k)},w^{(k)}$ be bounded weights that vanish off $\beta_k$, $\sigma^{(k)}(\beta_k)\le1$, $w^{(k)}(\beta_k)\le1$, $\sigma=\sum\sigma^{(k)}$, $w=\sum w^{(k)}$. Let $\tau$ be measurable, $0<\tau\le1$, $\int\tau\le1$, $\tau\le2^{-k}(1+\|\sigma^{(k)}\|_\infty+\|w^{(k)}\|_\infty)^{-\max(p,p')}$ on $U_k$. Then $\|T\|_{p;\sigma+\tau\to w+\tau}\le C(n,p,B)(1+\sup_k\|T\|_{p;\sigma^{(k)}\to w^{(k)}})$.

*Proof.* By (1.1) it is enough to bound four norms; $f\in L_0^\infty$, $f_k=f\mathbf 1_{\beta_k}$.
$\sigma\to w$: on $\beta_k$, $|T(f\sigma)-T(f_k\sigma)|\le B\sum_{l\ne k}2^{-n(k+l)}\int|f_l|d\sigma\le B\sum_l2^{-k-l}\|f\|_{L^p(\sigma)}\le B2^{-k}\|f\|_{L^p(\sigma)}$, because $\sigma(\beta_l)\le1$. Since $w(\beta_k)\le1$, $\int_{\beta_k}|T(f\sigma)|^pw\le2^p\|T\|^p_{p;\sigma^{(k)}\to w^{(k)}}\|f_k\|^p_{L^p(\sigma)}+2^pB^p2^{-kp}\|f\|^p_{L^p(\sigma)}$; sum over $k$.
$\tau\to\tau$: $\int|T(f\tau)|^p\tau\le B^p\int|f|^p\tau^p\le B^p\int|f|^p\tau$.
$\sigma\to\tau$: on $U_k$ (these sets are disjoint) $\int_{U_k}|T(f_k\sigma)|^p\tau\le B^p\sup_{U_k}\tau\,\|\sigma^{(k)}\|_\infty^{p-1}\int|f_k|^pd\sigma\le B^p\int|f_k|^pd\sigma$; and by (6.1) $\sum_{k:x\notin U_k}|T(f_k\sigma)(x)|\le BC_n\|f\|_{L^p(\sigma)}$, which is in $L^p(\tau)$, since $\int\tau\le1$.
$\tau\to w$: $\|T\|_{p;\tau\to w}=\|T^*\|_{p';w\to\tau}$ is the previous case for $T^*,p',w$. $\square$

Operators with $\|T\|_{CZ}\le1$ satisfy the assumptions with $B=C(n,p)$ (for $p=2$ trivially; for $p\ne2$ by the classical Calderón–Zygmund theorem). So do Haar multipliers for $\mathcal D_0$: if $h$ is supported in $\beta$ and $(h,h_I^\eta)h_I^\eta(x)\ne0$, then $I$ contains $x$ and meets $\beta$, so $\ell_I\ge\operatorname{dist}(x,\beta)$, and $\sum_I(2^n-1)|I|^{-1}\|h\|_1\le2^{n+1}\operatorname{dist}(x,\beta)^{-n}\|h\|_1$; boundedness on $L^p$ is Burkholder's theorem.

### 6.2. (a), (b)

Let $\sigma^{(k)},w^{(k)}$ be the translates of $\sigma_{k+2},w_{k+2}$ (Section 4 with $N=k+2$) to $\beta_k$, $\tau$ as in Lemma 5, and take the weights $\sigma+\tau$, $w+\tau$. Let $\mathcal S=\bigcup_k(16^ke_1+\mathcal S_{k+2})$; it consists of cubes of $\mathcal D_0$ and is $\frac38$-sparse. By Proposition 2 and Lemma 5 (with $p=2$, applied to $T/(\|T\|_{CZ}+\|T1\|_*)$; both classes are invariant under translations) we get (a). Let $f=\sum_kk^{-1}\mathbf 1_{\beta_k}$. Then $\int f^2(\sigma+\tau)\le2\sum k^{-2}<\infty$, and by (4.5) $\int(\mathcal A_{\mathcal S}(f(\sigma+\tau)))^2(w+\tau)\ge\sum_kk^{-2}c_n^2(k+3)^2=\infty$. This is (b). The weights are locally bounded and strictly positive. For Haar multipliers the same proof works (Theorem 2 (a), (b)).

### 6.3. (c)

*One block.* Let $2\le i\le N-1$. Then $2P_i\subset P$, and $2P_i$ is a union of dyadic cubes of side $\ell_{P_i}/2\ge s(P)$. Let $\varphi_{P,i}=\varphi_{P_i}$ ($\mathbf 1_{P_i}\le\varphi_{P_i}\le\mathbf 1_{2P_i}$, Section 3.1), and let $\psi_{P,i}\in C_c^\infty(2P_i)$ satisfy $\psi_{P,i}=1$ on $P_{i+1}$, $\int\psi_{P,i}=0$, $|\psi_{P,i}|\le C_n$, $|\nabla\psi_{P,i}|\le C_n/\ell_{P_i}$. Put
$$T^{(N)}f=\sum_{j<K}\sum_{P\in\mathcal P_j}\sum_{i=2}^{N-1}\frac1{|P_i|}\Big(\int f\varphi_{P,i}\Big)\psi_{P,i}.$$
As in Lemma 1 and Section 3.4 ($\mathcal S_N$ is $\frac83$-Carleson), $\|T^{(N)}\|_{CZ}\le C_n$. Since $\int\psi_{P,i}=0$, $(T^{(N)})^*1=0$. Let $x\in P_N$, $P=P^{(j)}$. In $T^{(N)}\sigma_N(x)$ only $P^{(l)}$, $l\le j$, matter. The terms with $l=j$ give at least $(N-2)a^j$, since $\psi_{P,i}(x)=1$ and $\int\sigma_N\varphi_{P,i}\ge\sigma_N(P_i)=a^j|P_i|$. For $l<j$ a term does not vanish only if $x\in2P^{(l)}_i$, that is $G^{(l)}\subset2P_i^{(l)}$, and it is at most $C_n|P_i^{(l)}|^{-1}\sigma_N(2P_i^{(l)})\le C_na^l$ by (4.3). So the terms with $l<j$ give at most $C_n\sum_{l<j}a^ln_{G^{(l)}}$, where $n_G=\#\{i:2\le i\le N-1,G\subset2R_i\}$ for $G\in\mathcal G(R)$. We have $\sum_{G\in\mathcal G(R)}n_G^2|G|\le\sum_{i,i'}|2R_{\max(i,i')}|\le C_n|R|$. By (5.6) with $\delta_G=a^in_G$ for $G\in\mathcal G(R)$, $R\in\mathcal P_i$, the squared $L^2(w_N)$ norm of $\sum_{l<j}a^ln_{G^{(l)}}$ is at most $K^{-1}\sum_{i<K}\sum_{R\in\mathcal P_i}a^{-i}a^{2i}C_n|R|\le C_nK^{-1}\sum_{i<K}a^i\sum_{\mathcal P_i}|R|\le C_n$. Together with the computation in (4.5), $\|T^{(N)}\sigma_N\|_{L^2(w_N)}\ge c_n(N-2)-C_n$, while $\|\mathbf 1_{Q_0}\|_{L^2(\sigma_N)}=1$.
*Gluing.* Let $T$ be the sum over $k$ of the translates of $T^{(k+2)}$ to $\beta_k$. All bumps for $\beta_k$ are supported in $\beta_k$, and the union of the families is $\frac83$-Carleson, so $\|T\|_{CZ}\le C_n$, $T^*1=0$, and by (1.1) $\|T\|_{\sigma+\tau\to w+\tau}\ge\sup_k\|T^{(k+2)}\|_{\sigma_{k+2}\to w_{k+2}}=\infty$.

### 6.4. (d)

For even $k$ let $(\sigma^{(k)},w^{(k)})$ be the translate of $(\sigma_{k+2},w_{k+2})$, for odd $k$ the translate of $(w_{k+2},\sigma_{k+2})$. If $T\in\mathcal K_0$, then $T^*\in\mathcal K_0$, and $\|T\|_{w_N\to\sigma_N}=\|T^*\|_{\sigma_N\to w_N}\le C_n$ by Proposition 2. So Lemma 5 gives $\|T\|_{\sigma_2\to w_2}\le C_n$ for $\sigma_2=\sigma+\tau$, $w_2=w+\tau$, and $\|T\|_{w_2\to\sigma_2}=\|T^*\|_{\sigma_2\to w_2}\le C_n$. Let $k$ be odd, $N=k+2$, and let us work on $\beta_k$ (omitting the translation). Let $g=\mathcal A_{\mathcal S_N}\sigma_N/\|\mathcal A_{\mathcal S_N}\sigma_N\|_{L^2(w_N)}$ on $\{w_N>0\}$, $g=0$ elsewhere. It is bounded, $\|g\|_{L^2(w_N)}=1$, and
$$\int_{Q_0}\mathcal A_{\mathcal S_N}(gw_N)\,d\sigma_N=\int g\,\mathcal A_{\mathcal S_N}(\sigma_N)\,w_Ndx=\|\mathcal A_{\mathcal S_N}\sigma_N\|_{L^2(w_N)}\ge c_n(N+1).$$
Since $\int_EF\,du\le2u(E)^{1/2}\|F\|_{L^{2,\infty}(u)}$ and $\sigma_N(Q_0)=1$, the norm of $f\mapsto\mathcal A_{\mathcal S_N}(fw_N)$ from $L^2(w_N)$ to $L^{2,\infty}(\sigma_N)$ is at least $\frac12c_n(N+1)$. This norm is also nondecreasing in both weights (same proof as (1.1)), so $f\mapsto\mathcal A_{\mathcal S}(f\sigma_2)$ is not bounded from $L^2(\sigma_2)$ to $L^{2,\infty}(w_2)$. With even $k$ we get the last statement of (d).

### 6.5. (e)

*$p>2$.* We use $\sigma_N$ and $w_{N,p}=a^{-j(p-1)}$ on $P_N$, $P\in\mathcal P_j$, $j<K$, $w_{N,p}=0$ elsewhere; again $w_{N,p}\le1$. *Lower bound:* $\int(\mathcal A_{\mathcal S_N}\sigma_N)^pw_{N,p}\ge(N+1)^p\sum_{j<K}\sum_{\mathcal P_j}a^{jp-j(p-1)}|P_N|\ge c_n(N+1)^p$, as in (4.5). *Upper bound:* the proof of Proposition 2 works with the following changes ($\sigma=\sigma_N$, $h_P=a^j$, $C_0=1$, $V_{Q_0}=0$). $T$ and $M$ are bounded on $L^p(dx)$. Step 1: $a^{-j(p-1)}\int_{C(P)}|f|^pa^{jp}dx=\int_{C(P)}|f|^pd\sigma$. Step 2: (5.2) becomes $\sum_P\|D_Pf\|^p_{L^p(\sigma)}\le2^p\|f\|^p_{L^p(\sigma)}$; this is the interpolation of the linear map $f\mapsto(D_Pf)_P$, $L^p(\sigma)\to\ell^p(L^p(\sigma))$, between $p=2$ (Bessel) and $p=\infty$ ($|D_Pf|\le2\|f\|_\infty$); and $a^{-j(p-1)}h_P^p|G|=\sigma(G)$, $a^{-j(p-1)}h_P^p|P_N|\le2\sigma(P^*)/K$. Step 3: with $p$-th powers in the definition of $\delta_G$, $\sum_G|m|_G^p|G|\le\sum_G(\sigma(G)/|G|)^{p-1}\int_G|f|^pd\sigma$, so $\sum_{\mathcal G(R)}\delta_G^p|G|\le C(n,p)a^{i(p-1)}\int_{R\cup sh(R)}|f|^pd\sigma$; (5.5) is proved with Hölder's inequality. Step 4: by Hölder's inequality $(\sum_{i<j}\delta_{G^{(i)}})^p\le(\sum_{i<j}a^{ip'/2})^{p/p'}\sum_{i<j}a^{-ip/2}\delta_{G^{(i)}}^p\le a^{jp/2}\sum_{i<j}a^{-ip/2}\delta^p_{G^{(i)}}$, and the coefficient of $\delta_G^p$ in $\sum_j\sum_Pa^{-j(p-1)}|P|(\sum_{i<j}\delta_{G^{(i)}})^p$ is at most
$$a^{-ip/2}\sum_{j>i}a^{-j(p-1)+jp/2}a^{i-j}|G|=a^{-ip/2+i}|G|\sum_{j>i}a^{-jp/2}\le a^{-i(p-1)}|G|.$$
So $\|T\|_{p;\sigma_N\to w_{N,p}}\le C(n,p)$ for $\|T\|_{CZ},\|T1\|_*\le1$. Gluing with Lemma 5 as in 6.2 (with $f=\sum k^{-1}\mathbf 1_{\beta_k}\in L^p$).
*$p<2$.* If $(\sigma',w')$ is the pair for $p'>2$, take $\sigma=w'$, $w=\sigma'$. Then $\|T\|_{p;\sigma\to w}=\|T^*\|_{p';\sigma'\to w'}$ is bounded for $T\in\mathcal K_0$, and $\mathcal A_{\mathcal S}$ is self-adjoint. For $p=2$ see (a), (b). For Haar multipliers the same proof works. $\square$

*Remark (weights on the unit cube).* The class $\|T\|_{CZ}\le1$ is invariant under dilations, and the norms $\|T\|_{\sigma\to w}$ of the blocks do not change if a block is dilated to a dyadic cube $\beta$ of side $r_k$. If $\beta_k\subset[\frac54 2^{-k},\frac32 2^{-k})^n$, $r_k=4^{-k-2}$, then $\operatorname{dist}(\beta_k,\beta_l)\ge2^{-k-1}$ for $k<l$, and the squares of the cross terms are bounded by $\sum_{k\ne l}\operatorname{dist}(\beta_k,\beta_l)^{-2n}|\beta_k||\beta_l|<\infty$. So for $p=2$ one can also have $\sigma\in L^1([0,1)^n)$, $0\le w\le1$ on the unit cube; $\sigma$ is then unbounded near $0$, and $\|T\|_{\sigma\to w}$ is defined with functions $f\in L_0^\infty$ supported in finitely many blocks.

### 6.6. Proof of Proposition 4

Take $\sigma=\sigma_N$, $w=w_N$ and $\mathcal S'=\{P_i:P\in\mathcal P_j,0\le j<K,0\le i\le N-2\}\subset\mathcal S_N$. The first bound is Proposition 2. Let $f=\mathbf 1_{Q_0}$ and $g=\mathcal A_{\mathcal S'}\sigma_N/\|\mathcal A_{\mathcal S'}\sigma_N\|_{L^2(w_N)}$ on $\{w_N>0\}$, $g=0$ elsewhere. If $u\ge0$ and $u=0$ on a set $E\subset Q$, then $\Omega(u;Q)\ge|Q|^{-1}\int_E\langle u\rangle_Q=\frac{|E|}{|Q|}\langle u\rangle_Q$. Let $Q=P_i\in\mathcal S'$. It contains at least $4^n$ cells of $\mathcal G^+(P)$, at most $3^n\le\frac34 4^n$ of them in the core, and $\sigma_N=0$ on the shells of the other ones; so $\Omega(\sigma_N;P_i)\ge\frac14\cdot\frac34\langle\sigma_N\rangle_{P_i}=\frac3{16}a^j$. The set $\{w_N>0\}\cap P_i$ consists of $P_N$, $|P_N|\le\frac14|P_i|$, and of a part of the children $G^\circ$, whose total measure is at most $\frac14|P_i|$; so $\Omega(gw_N;P_i)\ge\frac12\langle gw_N\rangle_{P_i}$. Hence the sum in Proposition 4 is at least
$$\tfrac3{32}\sum_{Q\in\mathcal S'}|Q|\langle\sigma_N\rangle_Q\langle gw_N\rangle_Q=\tfrac3{32}\int\mathcal A_{\mathcal S'}(\sigma_N)\,g\,w_Ndx=\tfrac3{32}\|\mathcal A_{\mathcal S'}\sigma_N\|_{L^2(w_N)}\ge c_n(N-1),$$
since $\mathcal A_{\mathcal S'}\sigma_N\ge(N-1)a^j$ on $P_N$ (computation in (4.5)). $\square$

## 7. Proof of Theorem 4

**Lemma 6 (hiding the negative part in the holes).** Let $\mathcal S'\subset\mathcal D$ be a finite $\Lambda$-Carleson family and $q\ge0$ an integer. For $Q\in\mathcal S'$ let $\mathcal H_Q$ be the set of the dyadic subcubes $g$ of $Q$ of side $2^{-q}\ell_Q$ that do not meet any $Q'\in\mathcal S'$, $Q'\subsetneq Q$, and suppose that $\sum_{g\in\mathcal H_Q}|g|\ge\frac12|Q|$. Then there are operators $T_1,T_2,T_3$ with $T_k1=T_k^*1=0$, $\|T_k\|_{CZ}\le C(n,\Lambda)(1+q)$, and sets $E_1,E_2,E_3$ such that $\mathcal A_{\mathcal S'}h\le\sum_{k=1}^3\mathbf 1_{E_k}T_k(\mathbf 1_{E_k}h)$ everywhere for $0\le h\in L^1_{loc}$.

*Proof.* In every $g\in\mathcal H_Q$ choose three different dyadic subcubes $g^1,g^2,g^3$ of side $\ell_g/4$ (there are $4^n\ge4$). Let $\zeta\in C_c^\infty((-\frac12,\frac12)^n)$, $0\le\zeta\le1$, $z=\int\zeta>0$, $\zeta_{g^k}(x)=\zeta((x-c_{g^k})/\ell_{g^k})$, and
$$\varphi_Q^k=\varphi_Q-\lambda_Q\sum_{g\in\mathcal H_Q}\zeta_{g^k},\qquad\lambda_Q=\frac{\int\varphi_Q}{z\sum_{g\in\mathcal H_Q}|g^k|}\le\frac{2^n|Q|}{z4^{-n}\frac12|Q|}=C_n .$$
So $\int\varphi_Q^k=0$; $|\varphi_Q^k|\le C_n\mathbf 1_{2Q}$; $|\nabla\varphi_Q^k|\le C_n2^q/\ell_Q$. Put $H_Q^k=\bigcup_{g\in\mathcal H_Q}g^k$. *Outside $H_Q^k$ we have $\varphi_Q^k=\varphi_Q\ge0$, and $\varphi_Q^k\ge1$ on $Q\setminus H_Q^k$.* Let
$$T_kh=\sum_{Q\in\mathcal S'}\frac1{|Q|}\Big(\int h\varphi_Q^k\Big)\varphi_Q^k,\qquad E_k=\mathbb R^n\setminus\bigcup_{Q\in\mathcal S'}H_Q^k .$$
*Positivity.* The sets $\mathbb R^n\setminus E_k$, $k=1,2,3$, are pairwise disjoint: $H_Q^1\cap H_Q^2=\emptyset$ by the choice of $g^k$; if $Q'\subsetneq Q$, then $H_Q^k\cap Q'=\emptyset$ and $H_{Q'}^{k'}\subset Q'$; if $Q\cap Q'=\emptyset$, it is clear. So each of two given points $x,y$ lies outside at most one of $E_1,E_2,E_3$, and there is $k$ with $x,y\in E_k$. For such $k$ all functions $\varphi_Q^k$, $Q\in\mathcal S'$, are non-negative at $x$ and $y$, and at least $1$ if the point is in $Q$. Hence for all $x,y$
$$\sum_{Q\in\mathcal S'}\frac{\mathbf 1_Q(x)\mathbf 1_Q(y)}{|Q|}\le\sum_{k=1}^3\mathbf 1_{E_k}(x)\mathbf 1_{E_k}(y)\sum_{Q\in\mathcal S'}\frac{\varphi_Q^k(x)\varphi_Q^k(y)}{|Q|}.$$
Multiply by $h(y)$ and integrate.
*The class.* The kernel $K_k(x,y)=\sum_Q|Q|^{-1}\varphi_Q^k(x)\varphi_Q^k(y)$ is symmetric, and $|K_k|\le C_n|x-y|^{-n}$ as in Lemma 1. Let $|x-x'|\le\frac12|x-y|$. If a term changes, then $y\in2Q$ and $x\in2Q$ or $x'\in2Q$, so $\ell_Q>|x-y|/4$, with at most $2\cdot3^n$ cubes for each side length, and $|\varphi_Q^k(x)-\varphi_Q^k(x')|\le C_n\min(1,2^q|x-x'|/\ell_Q)$. Summing over the sizes, $|K_k(x,y)-K_k(x',y)|\le C_n|x-y|^{-n}\min(1,2^{q+2}|x-x'|/|x-y|)$. So $\omega(t)=C_n\min(1,2^{q+2}t)$, $\int_0^1\omega\frac{dt}t\le C_n(1+q)$. The $L^2$ norm is at most $C(n,\Lambda)$, as in Section 3.4. Finally $T_k1=T_k^*1=\sum_Q|Q|^{-1}(\int\varphi_Q^k)\varphi_Q^k=0$. $\square$

*Proof of Theorem 4, upper bound.* Let $\mathcal S$ be finite. By the proof of [LN, Lemma 6.6], with $k_0=\lceil4\Lambda\rceil$ the family $\mathcal S$ is a union of $k_0$ families $\mathcal S'$ such that for $Q\in\mathcal S'$ the cubes of $\mathcal S'$ strictly inside $Q$ are contained in the cubes of $\mathcal F_{k_0}(Q)$, where $\mathcal F_k(Q)$ is the $k$-th generation of the descendants of $Q$ in $\mathcal S$. Let $U=\bigcup\mathcal F_{k_0}(Q)$. Since $U\subset\bigcup\mathcal F_k(Q)$ for $k\le k_0$, $k_0|U|\le\sum_{k=1}^{k_0}\sum_{\mathcal F_k(Q)}|Q'|\le(\Lambda-1)|Q|$, so $|U|\le\frac14|Q|$.
*Case (i).* The cubes of $\mathcal F_{k_0}(Q)$ have sides at least $2^{-k_0r}\ell_Q$. So a dyadic subcube $g$ of $Q$ of side $2^{-k_0r}\ell_Q$ lies in $U$ or is disjoint from $U$, and Lemma 6 applies with $q=k_0r$.
*Case (ii).* $\#\mathcal F_{k_0}(Q)\le2^{k_0r}$. Let $q$ be the smallest integer with $2^{nq}\ge4\cdot2^{k_0r}$; $q\le k_0r+3$. The dyadic subcubes $g$ of $Q$ of side $2^{-q}\ell_Q$ that meet $U$ either lie in a cube of $\mathcal F_{k_0}(Q)$ (their total measure is at most $\frac14|Q|$), or strictly contain one (at most $2^{k_0r}$ cubes, total measure at most $2^{k_0r-nq}|Q|\le\frac14|Q|$). So Lemma 6 applies with this $q$.
This gives the pointwise statement with $M=3k_0$. For $0\le f\in L_0^\infty$ it implies $\|\mathcal A_{\mathcal S}(f\sigma)\|_{L^2(w)}\le\sum_k\|T_k(\mathbf 1_{E_k}f\sigma)\|_{L^2(w)}\le C(n,\Lambda)(1+r)\sup_{\mathcal K_0}\|T\|_{\sigma\to w}\|f\|_{L^2(\sigma)}$. If $\mathcal S$ is infinite, apply this to the finite families $\{Q\in\mathcal S:Q\subset Q_*,\ell_Q\ge\delta\}$, $Q_*\in\mathcal D$, $\delta>0$; they are $\Lambda$-Carleson and inherit (i) and (ii), because a cube of $\mathcal S$ between two cubes of such a family belongs to it. Then use monotone convergence. (The same proof works for any pair of normed lattices with the Fatou property in place of the weighted $L^2$ spaces.)

*Sharpness.* Take $\mathcal S_N,\sigma_N,w_N$ of Section 4. By 4.3 the family is $\frac38$-sparse and satisfies (i) with $r=N+2$ and (ii) with $r=nN$. By Proposition 2 $\|T\|_{\sigma_N\to w_N}\le C_n$ for $T\in\mathcal K_0$, and by (4.5) $\|\mathcal A_{\mathcal S_N}\|_{\sigma_N\to w_N}\ge c_n(N+1)$. $\square$

## 8. Proof of Theorems 5 and 6

### 8.1. Averages of martingale transforms, and the maximal function

For integers $i_0<i_1$ and $u\in[0,2^{i_1})^n$ let $\mathcal D_u$ be the set of all cubes $u+2^i(z+[0,1)^n)$, $z\in\mathbb Z^n$, $i_0\le i\le i_1$. For $i\le i_1$ these grids are nested. For a cube $I$ with the children $I_1,\dots,I_{2^n}$ let $\Delta_I=\sum_i|I_i|^{-1}\mathbf 1_{I_i}\otimes\mathbf 1_{I_i}-|I|^{-1}\mathbf 1_I\otimes\mathbf 1_I$, that is, $\Delta_Ih=\langle h\rangle_{I_i}-\langle h\rangle_I$ on $I_i$; it is the orthogonal projection onto the span of the Haar functions of $I$.

**Lemma 7.** For every $u$ let $T^u=\sum_{I\in\mathcal D_u,\ell_I>2^{i_0}}\varepsilon_I(u)\Delta_I$ with arbitrary real coefficients $|\varepsilon_I(u)|\le1$, measurable in $u$. Then $\bar T=2^{-ni_1}\int_{[0,2^{i_1})^n}T^u\,du$ is an integral operator with a bounded symmetric kernel, $\|\bar T\|_{CZ}\le C_n$ and $\bar T1=\bar T^*1=0$.

*Proof.* $\|\bar T\|_{L^2\to L^2}\le1$, since $\|T^u\|\le1$. Let $\Delta_{c,i}$ be the kernel of $\Delta_I$ for $I=c+[0,2^i)^n$. For fixed $i$ the cube $c+[0,2^i)^n$ belongs to $\mathcal D_u$ iff $u\equiv c$ modulo $2^i\mathbb Z^n$, and this holds for $2^{n(i_1-i)}$ points $u\in[0,2^{i_1})^n$. So the kernel of $\bar T$ is
$$\bar K(x,y)=\sum_{i=i_0+1}^{i_1}2^{-ni}\int_{\mathbb R^n}E_i(c)\,\Delta_{c,i}(x,y)\,dc,$$
where $E_i(c)\in[-1,1]$ is the arithmetic mean of $\varepsilon_{c+[0,2^i)^n}(u)$ over these $u$. We have $|\Delta_{c,i}|\le2^n2^{-ni}$, and $\Delta_{c,i}(x,y)\ne0$ only if $x,y\in c+[0,2^i)^n$, so $|x-y|<2^i$. Hence $|\bar K(x,y)|\le\sum_{2^i>|x-y|}2^n2^{-ni}\le C_n|x-y|^{-n}$, and $\bar K$ is bounded. Let $|x-x'|\le\frac12|x-y|$. If $\Delta_{c,i}(x,y)\ne\Delta_{c,i}(x',y)$, then $2^i>\frac12|x-y|$, $y\in c+[0,2^i)^n$, and for some coordinate one of the numbers $c_k,c_k+2^{i-1},c_k+2^i$ separates $x_k$ and $x_k'$; the measure of the set of such $c$ is at most $3n|x-x'|2^{i(n-1)}$. So
$$|\bar K(x,y)-\bar K(x',y)|\le\sum_{2^i>|x-y|/2}2^{-ni}\cdot2^{n+1}2^{-ni}\cdot3n|x-x'|2^{i(n-1)}\le C_n\frac{|x-x'|}{|x-y|^{n+1}} .$$
The kernel is symmetric. Finally $\int\bar K(x,y)dy=0$ for every $x$, because $\Delta_I1=0$, and $\bar K$ has bounded range; so $\bar T1=\bar T^*1=0$. $\square$

So arbitrary choices of martingale transforms in the shifted lattices, averaged over the shift, give operators of $C_n\mathcal K_0$. Let $M^\natural h(x)=\sup\{\langle|h|\rangle_Q:Q\ni x\}$ (all cubes), $\sigma_Q=\langle\sigma\rangle_Q$, $w_Q=\langle w\rangle_Q$, and
$$\mathfrak K=\sup_{T\in\mathcal K_0}\|T\|_{\sigma\to w}.$$

**Lemma 8.** $\sigma_Qw_Q\le C_n\mathfrak K^2$ for every cube $Q$, and $\int_R(M^\natural(\sigma\mathbf 1_R))^2w\,dx\le C_n\mathfrak K^2\sigma(R)$ for every cube $R$.

*Proof.* The operator $f\mapsto\langle f\sigma\rangle_Q\mathbf 1_Q$ has the norm $(\sigma_Qw_Q)^{1/2}$ from $L^2(\sigma)$ to $L^2(w)$; the first statement is Theorem 4 for $\mathcal S=\{Q\}$. Let $\sigma(R)>0$, $\mu=\sigma\mathbf 1_R$, $C_3=(8n)^n$, $A_0=2^{n+2}$, $\lambda_k=A_0^k\sigma_R$, $k\ge0$. Choose $i_1$ with $2^{i_1}\ge2\ell_R$, and any $i_0<i_1$.

*Stopping cubes.* For $k\ge1$ let $\mathcal Q_k^u$ be the family of the maximal cubes $Q\in\mathcal D_u$ with $\langle\mu\rangle_Q>\lambda_k$, and $O_k^u=\bigcup\mathcal Q_k^u$. Cubes of side $2^{i_1}$ have averages at most $2^{-n}\sigma_R$, so a cube $Q\in\mathcal Q_k^u$ has a parent in $\mathcal D_u$, and $\lambda_k<\langle\mu\rangle_Q\le2^n\lambda_k$. For $k\ge1$ let $E_k^uh=\langle h\rangle_Q$ on $Q\in\mathcal Q_k^u$, and off $O_k^u$ let $E^u_kh$ be the average of $h$ over the cube of $\mathcal D_u$ of side $2^{i_0}$ that contains the point; $E_0^uh$ is the average over the cube of side $2^{i_1}$. Then $E^u_{k+1}-E_k^u$ is the sum of $\Delta_I$ over the cubes $I\in\mathcal D_u$, $\ell_I>2^{i_0}$, that lie in a cube of $\mathcal Q_k^u$ (no condition if $k=0$) but in no cube of $\mathcal Q_{k+1}^u$. These sets of cubes are disjoint for different $k$. So for signs $\epsilon_k=\pm1$ the operators $T_\epsilon^u=\sum_{k=0}^{k_2}\epsilon_k(E_{k+1}^u-E_k^u)$ are as in Lemma 7, and their averages $\bar T_\epsilon$ over $u$ belong to $C_n\mathcal K_0$. We have $\bar T_\epsilon\mu=\sum_k\epsilon_kd_k$, where $d_k(x)$ is the average of $(E_{k+1}^u\mu-E_k^u\mu)(x)$ over $u$. Averaging $\int|\bar T_\epsilon(\mathbf 1_R\sigma)|^2w\le C_n\mathfrak K^2\sigma(R)$ over the signs we get
$$\int\sum_{k=0}^{k_2}|d_k|^2w\,dx\le C_n\mathfrak K^2\sigma(R).\tag{8.1}$$

*Lower bound for $d_k$.* Let $\pi_k(x)$ be the proportion of $u\in[0,2^{i_1})^n$ with $x\in O_k^u$. On $O_{k+1}^u$ we have $E_{k+1}^u\mu-E_k^u\mu\ge\lambda_{k+1}-2^n\lambda_k$; at all other points this difference is at least $-2^n\lambda_k$ (for $k\ge1$ it vanishes off $O_k^u$, and $E_k^u\mu\le2^n\lambda_k$ on $O_k^u$; $E_0^u\mu\le\lambda_0$). So $d_k(x)\ge\lambda_{k+1}\pi_{k+1}(x)-2^n\lambda_k$.
*If $k\ge1$ and $x$ lies in some cube $Q$ with $\ell_Q\ge2^{i_0}$ and $\langle\mu\rangle_Q>C_3\lambda_k$, then $\pi_k(x)\ge\frac34$.* Indeed, choose $i$ with $4n\ell_Q\le2^i<8n\ell_Q$. Since $|Q|<\sigma(R)/(C_3\sigma_R)=(8n)^{-n}|R|$, we have $2^i<\ell_R\le2^{i_1}$. The proportion of $u$ for which $Q$ is not contained in one cube of the grid $u+2^i\mathbb Z^n$ is at most $n\ell_Q2^{-i}\le\frac14$; otherwise the cube $I\supset Q$ of this grid satisfies $\langle\mu\rangle_I\ge\langle\mu\rangle_Q|Q|/|I|>\lambda_k$, so $x\in O_k^u$.

*Conclusion.* Let $M_{i_0}\mu(x)=\sup\{\langle\mu\rangle_Q:x\in Q,\ell_Q\ge2^{i_0}\}$, and let $M_{i_0}\mu(x)>C_3\lambda_1$. Let $k\ge1$ be the largest integer with $M_{i_0}\mu(x)>C_3\lambda_k$; since $M_{i_0}\mu\le2^{-ni_0}\sigma(R)$, $k-1\le k_2$ if $k_2$ is large enough. Then $d_{k-1}(x)\ge\frac34\lambda_k-2^n\lambda_{k-1}=\frac12\lambda_k$ and $M_{i_0}\mu(x)\le C_3\lambda_{k+1}=C_3A_0\lambda_k\le2C_3A_0\,d_{k-1}(x)$. By (8.1) $\int_{\{M_{i_0}\mu>C_3\lambda_1\}}(M_{i_0}\mu)^2w\le C_n\mathfrak K^2\sigma(R)$. On the rest of $R$ we have $M_{i_0}\mu\le C_3A_0\sigma_R$, and $\sigma_R^2w(R)=\sigma_Rw_R\sigma(R)\le C_n\mathfrak K^2\sigma(R)$. Let $i_0\to-\infty$. $\square$

*Proof of Theorem 6.* That the testing inequality of Lemma 8 implies the boundedness is Sawyer's theorem [Saw]. We recall the short proof, which also covers weights that vanish on sets of positive measure. Every ball $B(x,r)$ lies in a cube of comparable size of one of $3^n$ dyadic lattices [LN, Remark 3.2], so it is enough to consider $M_{\mathcal D}h=\sup_{Q\in\mathcal D}\langle|h|\rangle_Q\mathbf 1_Q$. Let $0\le f\in L_0^\infty$, let $Q_j^k$ be the maximal cubes $Q\in\mathcal D$ with $\langle f\sigma\rangle_Q>2^k$, $k\in\mathbb Z$, and $E_j^k=Q_j^k\setminus\bigcup_iQ_i^{k+1}$. These sets are disjoint, and with $\nu_{jk}=w(E_j^k)\sigma_{Q_j^k}^2$
$$\int(M_{\mathcal D}(f\sigma))^2w\le4\sum_{j,k}2^{2k}w(E_j^k)\le4\sum_{j,k}\nu_{jk}\Big(\frac1{\sigma(Q_j^k)}\int_{Q_j^k}f\,d\sigma\Big)^2 .$$
For $R\in\mathcal D$ we have $\sum_{Q_j^k\subset R}\nu_{jk}\le\int_R(M^\natural(\sigma\mathbf 1_R))^2w\le C_n\mathfrak K^2\sigma(R)$ by Lemma 8. So the dyadic Carleson embedding theorem in $L^2(\sigma)$ bounds the last sum by $C_n\mathfrak K^2\|f\|^2_{L^2(\sigma)}$. $\square$

### 8.2. Upper bound for one weight

*Testing theorem* [NTV, LSU]; we use the form of [Tre, Theorem 2.1] ($p=2$, $\alpha_I=|I|^{-1}$ for $I\in\mathcal S$ and $\alpha_I=0$ otherwise). If for all $R\in\mathcal D$
$$\Big\|\sum_{Q\in\mathcal S,Q\subset R}\sigma_Q\mathbf 1_Q\Big\|_{L^2(w)}\le\mathfrak t\,\sigma(R)^{1/2},\qquad\Big\|\sum_{Q\in\mathcal S,Q\subset R}w_Q\mathbf 1_Q\Big\|_{L^2(\sigma)}\le\mathfrak t\,w(R)^{1/2},\tag{8.2}$$
then $\|\mathcal A_{\mathcal S}\|_{\sigma\to w}\le C\mathfrak t$ with an absolute constant $C$.

We may assume that $\mathcal S$ is finite. Let $\mathfrak N$ be one of the numbers $\mathfrak K$ and $\mathfrak M=\sup\|T_\varepsilon\|_{\sigma\to w}$, the supremum over $T_\varepsilon\in\mathcal M_{\mathcal D}$ with finitely many non-zero coefficients (then $T_\varepsilon h$ is defined for $h\in L^1_{loc}$); let $\mathfrak N<\infty$.

**Step 1.** *$\sigma_Iw_I\le C_n\mathfrak N^2$ for $I\in\mathcal D$.* For $\mathfrak K$ this is Lemma 8. For $\mathfrak M$: $\Delta_I\in\mathcal M_{\mathcal D}$. For $i\ne k$, $|I|^{-1}\sigma(I_i)w(I_k)=|\int\Delta_I(\mathbf 1_{I_i}\sigma)\mathbf 1_{I_k}w|\le\mathfrak M(\sigma(I_i)w(I_k))^{1/2}$, hence $\sigma_{I_i}w_{I_k}\le4^n\mathfrak M^2$. For $i=k$ the left side is $(|I_i|^{-1}-|I|^{-1})\sigma(I_i)w(I_i)\ge\frac12|I_i|^{-1}\sigma(I_i)w(I_i)$, hence $\sigma_{I_i}w_{I_i}\le4\mathfrak M^2$. Average over $i,k$.

**Step 2 (principal cubes).** Fix $R\in\mathcal D$ with $\sigma(R)>0$. Let $\mathcal F_0=\{R\}$, and let $\mathcal F_{m+1}$ consist of the maximal cubes $F'\in\mathcal D$, $F'\subset F$, with $\sigma_{F'}>4\sigma_F$, for all $F\in\mathcal F_m$; $\mathcal F=\bigcup\mathcal F_m$. Then
$$\sum_{F\in\mathcal F}\sigma_F^2w(F)\le C_n\mathfrak N^2\sigma(R).\tag{8.3}$$
*Proof for $\mathfrak K$.* The numbers $\sigma_F$, $x\in F\in\mathcal F$, grow at least by the factor $4$ from one cube to the next smaller one, so $\sum_{F\in\mathcal F}\sigma_F^2\mathbf 1_F\le\frac{16}{15}(M^\natural(\sigma\mathbf 1_R))^2$ on $R$. Use Lemma 8.
*Proof for $\mathfrak M$.* Let $\delta>0$ and let $\mathcal I_m$ be the set of the cubes $I\in\mathcal D$ with $\ell_I\ge\delta$ that are contained in a cube of $\mathcal F_m$ and in no cube of $\mathcal F_{m+1}$. These sets are finite and disjoint, so $T_\epsilon=\sum_{m\le m_0}\epsilon_m\sum_{I\in\mathcal I_m}\Delta_I\in\mathcal M_{\mathcal D}$ for $\epsilon_m=\pm1$. If $F'\in\mathcal F_{m+1}$, $F'\subset F\in\mathcal F_m$, $\ell_{F'}\ge\delta$, then $\sum_{I\in\mathcal I_m}\Delta_I(\sigma\mathbf 1_R)=\sigma_{F'}-\sigma_F\ge\frac34\sigma_{F'}$ on $F'$ (telescoping sum over $F'\subsetneq I\subset F$). Averaging over the signs,
$$\frac9{16}\sum_{m\le m_0}\sum_{F'\in\mathcal F_{m+1},\ell_{F'}\ge\delta}\sigma_{F'}^2w(F')\le\mathbb E\int|T_\epsilon(\sigma\mathbf 1_R)|^2w\,dx\le\mathfrak M^2\sigma(R).$$
Let $\delta\to0$, $m_0\to\infty$. The term with $F=R$ is $\sigma_R^2w(R)=\sigma_Rw_R\sigma(R)$; use Step 1.

**Step 3: sorting by $\sigma_Qw_Q$.** For $k\in\mathbb Z$ let $\mathcal S^k=\{Q\in\mathcal S:Q\subset R,2^{k-1}<\sigma_Qw_Q\le2^k\}$ and $g_k=\sum_{Q\in\mathcal S^k}\sigma_Q\mathbf 1_Q$. At most $2+\log_2(A/a)$ of these families are not empty. By the Carleson condition
$$\int g_k^2w\le2\sum_{Q\in\mathcal S^k}\sigma_Q\sum_{Q'\in\mathcal S^k,Q'\subset Q}\sigma_{Q'}w_{Q'}|Q'|\le2^{k+1}\Lambda\sum_{Q\in\mathcal S^k}\sigma_Q|Q| .$$
For $Q\in\mathcal S^k$ let $\pi(Q)$ be the smallest cube of $\mathcal F$ that contains $Q$; then $\sigma_Q\le4\sigma_{\pi(Q)}$. Let $R_1,R_2,\dots$ be the maximal cubes of $\{Q\in\mathcal S^k:\pi(Q)=F\}$. Then $\sum_{Q\in\mathcal S^k,\pi(Q)=F}\sigma_Q|Q|\le4\sigma_F\Lambda\sum_i|R_i|$ and $2^k|R_i|\le2\sigma_{R_i}w_{R_i}|R_i|\le8\sigma_Fw(R_i)$. So
$$2^k\sum_{Q\in\mathcal S^k,\pi(Q)=F}\sigma_Q|Q|\le32\Lambda\sigma_F^2w(F),\qquad\int g_k^2w\le64\Lambda^2\sum_{F\in\mathcal F}\sigma_F^2w(F)\le C_n\Lambda^2\mathfrak N^2\sigma(R).$$
By the triangle inequality the first condition in (8.2) holds with $\mathfrak t=C_n\Lambda(2+\log_2(A/a))\mathfrak N$. The second one follows by symmetry: all operators used above (those of Lemma 6 for one cube, of Lemma 7, and multipliers with finitely many coefficients) are integral operators with bounded kernels, so $\|T\|_{w\to\sigma}=\|T^*\|_{\sigma\to w}$ by Fubini's theorem, and their classes are invariant under $T\mapsto T^*$. This proves the first statement of (a). If $\sigma=w^{-1}$, then $1\le\sigma_Qw_Q\le[w]_{A_2}$ by the Cauchy–Schwarz inequality. $\square$

### 8.3. The example

Let $N\ge3$ and the notation be as in Section 4. Let $P_N^+$ be the half $\{x\in P_N:x_1\ge(c_{P_N})_1\}$ of $P_N$. Define $\sigma>0$ on $\mathbb R^n$ by
$$\sigma=\begin{cases}a^jK^{-2}&\text{on }P_N^+,\\a^j&\text{on }C(P)\setminus P_N^+,\\a^jK^{-1}&\text{on the shells }G\setminus G^\circ,\ G\in\mathcal G(P),\end{cases}\ (P\in\mathcal P_j,\ j<K);\qquad\sigma=a^K\text{ on }P\in\mathcal P_K,\quad\sigma=K^{-1}\text{ on }\mathbb R^n\setminus Q_0,$$
and $w=1/\sigma$.

**$\sigma$ is admissible with $C_0=3^n+3$.** (S0), (S1) are clear. By self-similarity $\sigma(P)/|P|=:H_j$ depends only on $j$, $P\in\mathcal P_j$, and all cells $G\in\mathcal G(P)$ have the average $h_j=(1-\frac1a)a^jK^{-1}+a^{-1}H_{j+1}$. We have $H_K=a^K$ and $H_j\le3^nK^{-1}a^j+a^jK^{-1}+a^{-1}H_{j+1}$, so $a^{-j}H_j\le(3^n+1)\frac{K-j}K+1\le3^n+2$ and $h_j\le(3^n+3)a^j$. Also $\sigma(C(P))\ge(3^n-\frac12)a^j|P|/K$, so $y_j=a^{-j}H_j$ satisfies $y_j\ge(1-\frac{3^n}K)y_{j+1}+\frac{3^n-1/2}K$, $y_K=1$; by induction $y_j\ge1-\frac12 3^{-n}\ge\frac56$. So
$$\tfrac56a^j\le H_j\le(3^n+2)a^j,\qquad\tfrac56a^j\le h_j\le(3^n+3)a^j.\tag{8.4}$$

**Upper bound for $T$.** $w=K^2a^{-j}=K^2w_N$ on $P_N^+$; on the rest of $Z_P$ we have $w\le Ka^{-j}=Kv_N$ (for $j=K$: $w=a^{-K}$), and $w=K=Kv_N$ off $Q_0$. So $w\le K^2w_N+Kv_N$. By (1.1) and Propositions 2, 3, for $\|T\|_{CZ}\le1$, $\|T1\|_*\le1$, and for $T\in\mathcal M_{\mathcal D_0}$:
$$\|T\|_{L^2(w)}=\|T\|_{\sigma\to w}\le K\|T\|_{\sigma\to w_N}+K^{1/2}\|T\|_{\sigma\to v_N}\le C_nK .$$

**Lower bound for $\mathcal A_{\mathcal S_N}$.** Each $P_i$, $i\le N$, is a union of cells of $\mathcal G^+(P)$, and each of them has $\sigma$-average at least $\frac12a^j$ (cells of $\mathcal G(P)$ by (8.4); $P_N$ because $\sigma=a^j$ on $P_N\setminus P_N^+$). So $\mathcal A_{\mathcal S_N}(\sigma\mathbf 1_{Q_0})\ge\frac12(N+1)a^j$ on $P_N$, and as in (4.5)
$$\int(\mathcal A_{\mathcal S_N}(\sigma\mathbf 1_{Q_0}))^2w\ge\sum_{j<K}\sum_{P\in\mathcal P_j}\frac{(N+1)^2}4a^{2j}\cdot K^2a^{-j}\cdot\frac{|P_N|}2\ge\frac{K^2(N+1)^2}{16\cdot3^n},\qquad\sigma(Q_0)=H_0\le3^n+2 .$$
So $\|\mathcal A_{\mathcal S_N}\|_{L^2(w)}\ge c_nNK$.

**The $A_2$ characteristic.** From below: $\langle\sigma\rangle_{P_N}\langle w\rangle_{P_N}\ge\frac12a^j\cdot\frac12K^2a^{-j}$. From above: let $R$ be a cube. First let $R\subset Q_0$, let $P\in\mathcal P_j$ be the smallest tree cube that contains $R$, $s=s(P)$. We claim
$$\langle\sigma\rangle_R\le C_na^j,\qquad\langle w\rangle_R\le C_nK^2a^{-j}.\tag{8.5}$$
On $Z_P$ we have $\sigma\le a^j$, $w\le K^2a^{-j}$, so only the parts $R\cap G^\circ$, $G\in\mathcal G(P)$, have to be estimated ($j<K$). For cells $G\in\mathcal G^+(P')$, $P'\in\mathcal P_l$, $l<K$, we have $\sigma(G)\le C_na^l|G|$ by (4.4), and $w(G)\le C_nK^2a^{-l}|G|$: let $W_l=w(P')/|P'|$; $W_K=a^{-K}$ and $W_l\le K^2a^{-l}+a^{-1}W_{l+1}$ give $W_l\le2K^2a^{-l}$. The same bounds hold for $P'\in\mathcal P_l$, $l\le K$, in place of $G$.
*If $\ell_R\ge s/8$*, the cells $G$ that meet $R$ have total measure at most $(\ell_R+2s)^n\le17^n|R|$, and the bounds for $\sigma(G),w(G)$ give (8.5).
*If $\ell_R<s/8$*, then $R$ meets at most one $G^\circ=:P'\in\mathcal P_{j+1}$, and $R\not\subset P'$. Let $j+1<K$ and $s'=s(P')$. If $\ell_R<s'/4$, then $R\cap P'$ lies in the shells of the cells of $P'$ (the core is at distance at least $s'$ from $(P')^c$, the cubes $G'^\circ$ at distance at least $s'/4$), so there $\sigma=a^{j+1}K^{-1}\le a^j$, $w=Ka^{-j-1}$. If $\ell_R\ge s'/4$, the cells of $\mathcal G^+(P')$ that meet $R$ have total measure at most $(\ell_R+2s')^n\le9^n|R|$, and the bounds for $\sigma(G'),w(G')$ give (8.5). If $j+1=K$, then $\sigma=a^{j+1}$, $w=a^{-j-1}$ on $P'$.
If $R\not\subset Q_0$, then off $Q_0$ $\sigma=K^{-1}$, $w=K$, and the argument of the case $\ell_R<s/8$ with $P'=Q_0$ (of level $0$) gives $\langle\sigma\rangle_R\le C_n$, $\langle w\rangle_R\le C_nK^2$, or, if $\ell_R<s(Q_0)/4$, $\sigma=K^{-1}$, $w=K$ on all of $R$.
In all cases $\langle\sigma\rangle_R\langle w\rangle_R\le C_nK^2$. Since $K^2=4^{nN}$, this proves Theorem 5 (b). $\square$

## 9. Discussion

**9.1. The dual question: which positive operators are exactly equivalent to the class $T1=T^*1=0$?** *Dyadic, two weights:* the theorem of Nazarov, Treil and Volberg [NTV] answers it with a positive operator that depends on the weights: all martingale transforms are uniformly bounded iff $\sup\sigma_Qw_Q<\infty$, the two square function (Carleson) conditions hold, and the positive operator $T_0$ with the coefficients $\frac{|\Delta_I\sigma|}{\sigma_I}\frac{|\Delta_Iw|}{w_I}$ is bounded. In our examples all these quantities are bounded in $N$, by the necessity part of that theorem. *Positive operators that are controlled by the class $\mathcal K_0$:* averages over one cube and the maximal function (Theorem 6), sparse operators with bounded gaps or with boundedly many children, with constants depending on the bound (Theorem 4), and all sparse operators up to the factor $1+\log(A/a)$ (Theorem 5). *Positive forms that control $\mathcal K_0$:* besides the usual sparse forms the oscillatory forms of [Li]; by Proposition 4 they are too large. A family of positive operators that does not depend on the weights and is equivalent to $\mathcal K_0$ is not known to us, and we have no proof that there is none.

**9.2. One weight, exponents.** For $L^p(w)$, $w\in A_p$, the exponent $\max(1,\frac1{p-1})$ is the same for all sparse operators and for the Hilbert transform [Hyt12, Pet, Buc], so in the power of $[w]_{A_p}$ nothing is lost. More generally, on *one* Banach function space $X$ with the Fatou property nothing is lost qualitatively: all Calderón–Zygmund operators are bounded on $X$ iff all Riesz transforms are, iff $M$ is bounded on $X$ and $X'$, iff all sparse operators are uniformly bounded on $X$ (Rutsky [Rut16]; Nieraeth [Nie, Theorem 1.2]); and $\sup_{\mathcal S}\|\mathcal A_{\mathcal S}\|_{X\to X}\le C\|T\|^2_{X\to X}$ for every single non-degenerate operator $T$, for instance $H$, if $X$ is order-continuous [Nie, Theorem A]. For $X=L^2(w)$ and the class $\mathcal K_0$ Theorem 5 replaces the square by the exact order of the largest possible loss, a logarithm. In two-weight problems the loss is unbounded (Theorem 3).

**9.3. Numerical sanity check** (not used). $n=1$, two levels, $N\le9$: the quadratic mean of $H\sigma_N$ on $P_N$ divided by $a^j$ stays below $1.27$ for $j=0$ and, averaged over the cells of $Q_0$, for $j=1$, while the sparse sum is $N+1$. Script: `code_A/check_cancellation.py`.

## 10. Bearing on the sheet, and what stays open

The sheet asks which properties of $T$ are not captured by the domination. *Answer:* for the class as a whole none, as long as the inequality is monotone (Theorem 1). For individual operators the information in $T1$ and $T^*1$ is lost (Proposition 1, Theorem 3). In the two-weight $L^2$ problem the loss for a sparse family is exactly of the order of the logarithm of the largest ratio of consecutive cubes, or of the largest number of children (Theorem 4); for individual $A_2$ weights the largest loss is exactly of the order $\log[w]_{A_2}$ (Theorem 5).

*Open (not claimed):* (1) Theorem 4 for a fixed Hölder modulus $\omega(t)=t^\delta$: our operators $T_k$ have the modulus $\min(1,2^qt)$, so for a fixed modulus the proof gives only a bound exponential in $r$. (Theorem 5 (a) does not have this defect: the operators of Lemma 7 and those of Lemma 6 for one cube have Lipschitz kernels.) (2) The loss for one operator, for instance $H$ alone. (3) Matrix weights, where a loss in the power is known (see the sheet). (4) The dual question 9.1 in the continuous case. (5) Theorem 5 for $p\ne2$.

## 11. Literature

*Read (source text, the parts that concern the claims):* [LN] §§2, 3, 6, 8–14; Lacey [L13] (Section 3) and Lacey–Spencer [LS]; Lerner [Ler13a], [Ler13b] (Theorems 1.1, 1.2), [Ler16]; Hytönen [Hyt12b]; Treil [Tre]; Hoang–Moen [HM]; Kakaroumpas [Kak]; abstract of [CLR]; introductions of Cen [Cen], Di Plinio [DiP], Li [Li], Nieraeth [Nie]; the example in [LSU12, Section 10] and in Lacey's primer [L17b, Theorem 11.1]. *Searched:* combinations of "sparse operator is a Calderón–Zygmund operator", "converse", "equivalence", "smooth", "two weight", "all martingale transforms", "cancellative", "$T1=0$", "sparse unbounded".

| Claim | Verdict |
|---|---|
| Theorem 1, strong type $L^p(\sigma)\to L^p(w)$, $m=1$ | **KNOWN**: Lacey [L13, Theorem D] states $\sup_{T\in CZO}\|T_\sigma\|_{L^p(\sigma)\to L^p(w)}\simeq\sup_{T\text{ sparse}}\|T_\sigma\|$, calls a sparse operator "a positive dyadic Calderón–Zygmund operator" and attributes the equivalence to Lerner [Ler13b, Theorem 1.1]. That theorem is the inequality "$\lesssim$" (for the maximal truncations and any Banach function space); for the other one no argument is printed there. The remark that a smoothed sparse operator is a Calderón–Zygmund operator is natural and probably folklore. |
| Theorem 1 for one Banach function space, $X\to X$ | **KNOWN** in the qualitative form "all $T$ are bounded on $X$ iff all sparse operators are uniformly bounded on $X$": [Rut16], [Nie, Theorem 1.2]; there also one can replace all $T$ by the Riesz transforms, or by one non-degenerate operator, with $\sup\|\mathcal A_{\mathcal S}\|\le C\|T\|^2$ [Nie, Theorem A]. |
| Theorem 1 for general monotone inequalities, $m$-linear; Theorem 1' (every point, measures) | not found in print; short consequences of [LN] and of the smoothing |
| Proposition 1 | not found in this form; immediate from David–Journé |
| Loss in two-weight inequalities for **one** operator | **KNOWN** for the Hilbert transform: [RS, Theorem 1.9] and [LSU12, Theorem 10.1] ($H$ bounded, $M$ not; in [LSU12] the measures are a Cantor measure and point masses at the zeros of $H\mu$). Conversely [HM]: $M$ bounded in both directions, an explicit sparse operator unbounded; [Kak, Proposition 1.8] on sparse square functions. |
| Theorems 2, 3: one pair for all operators with $T1\in L^\infty$, or all martingale transforms, at once | NEW AS FAR AS WE CAN TELL |
| Proposition 4 | NEW AS FAR AS WE CAN TELL; the oscillatory sparse bounds themselves are due to Benea–Bernicot, Lerner [Ler26], Di Plinio [DiP] (one oscillation, $T1\in L^\infty$) and Li [Li] (two oscillations). The percentile oscillations of [DiP] are not covered by our example. |
| Theorem 4 | NEW AS FAR AS WE CAN TELL |
| Theorem 5 | NEW AS FAR AS WE CAN TELL (principal cubes and testing are standard, see [HP]; logarithmic effects of a different kind for $H$ in [Cen]; averaging dyadic operators over shifted lattices is the standard idea of Petermichl and Hytönen, here with arbitrary coefficients) |
| Theorem 6 | not found in print for two weights. On one space it is known, even for one non-degenerate operator [Rut16, Nie]. For two weights and one operator the statement is false [RS, LSU12]; for the class of all Calderón–Zygmund operators it follows from Theorem 1. |

The outline of Theorems 1–3 (smooth bumps; chains with constant averages; evenly spread intervals) was part of the task description.

## 12. What an auditor should attack

1. Section 5.2, Step 2: orthogonality (5.2) when $\sigma$ vanishes on shells or is small on $P_N^+$; the identity $h_P|P_N|=\sigma(P^*)/\#\mathcal G(P)$; that $T1$ is needed only here.
2. (5.4): cells next to $G$, also cells in the core of $R$, where $\sigma$ need not be constant.
3. (5.6): exponents, and the use of (4.2) for $P\subset G$.
4. (5.7): points $x\in E$ that touch the boundary of a cell.
5. Lemma 6: that the three sets $\mathbb R^n\setminus E_k$ are disjoint for the whole family; the Dini norm $1+q$.
6. Lemma 7: that arbitrary $u$-dependence of the coefficients is harmless (only the mean $E_i(c)$ over the $u$ with $c+[0,2^i)^n\in\mathcal D_u$ enters), and the Lipschitz bound. Lemma 8: the lower bound for $d_{k-1}(x)$; the same signs $\epsilon_k$ for all $u$.
7. Section 8.2, Step 3: the inequality $2^k|R_i|\le8\sigma_Fw(R_i)$, and the number of non-empty $\mathcal S^k$. Section 8.3: (8.5) for cubes that cross $\partial P'$; $w\le K^2w_N+Kv_N$.
8. Theorem 1'(a): small cubes and the use of one generation of cubes $7P$.
9. The definition of a monotone inequality: whether the examples satisfy (M3).

## 13. Proposed text for the sheet

```latex
\noindent\textbf{Our progress:} claimed, audit pending.

\section{Our progress}
The question is programmatic; we propose the following answer. Let $\langle f\rangle_Q=|Q|^{-1}\int_Qf$,
$\mathcal A_{\mathcal S}f=\sum_{Q\in\mathcal S}\langle f\rangle_Q\chi_Q$, and for a Calder\'on--Zygmund operator $T$ let
$|||T|||$ be the sum of its $L^2$ norm, the size constant of the kernel and the Dini integral of its modulus of continuity.
\begin{itemize}
\item \emph{Nothing is lost for the class as a whole.} An inequality that depends only on $|f_1|,\dots,|f_m|$ and
monotonically on $|T[f_1,\dots,f_m]|$ (two weights, weak type, modular inequalities) holds uniformly for all normalized
$m$-linear Calder\'on--Zygmund operators if and only if it holds uniformly for all $m$-linear sparse operators: a sparse
operator with smooth bumps in place of $\chi_Q$ is a positive Calder\'on--Zygmund operator. The strong type two-weight
case is stated in \cite[Theorem D]{L13}. The same is true for measures in place of weights, with smooth truncations.
\item \emph{The cancellation is lost.} There are positive locally bounded weights $\sigma,w$ on $\R^n$ and a sparse family
$\mathcal S$ such that $\|T(f\sigma)\|_{L^2(w)}\le C_n|||T|||\,\|f\|_{L^2(\sigma)}$ for all $T$ with $T1=0$ (Hilbert and Riesz
transforms, all convolution operators), and for all martingale transforms, but $\mathcal A_{\mathcal S}(\cdot\,\sigma)$ is
unbounded from $L^2(\sigma)$ to $L^2(w)$. For the Hilbert transform alone this was known \cite{RS,LSU12}. The sparse forms
with mean oscillations in both entries \cite{Li26} do not repair this loss.
\item \emph{How much is lost.} If consecutive cubes of $\mathcal S$ have ratio of sides at most $2^r$, or if every cube of
$\mathcal S$ has at most $2^r$ children in $\mathcal S$, then for all weights
$\|\mathcal A_{\mathcal S}(\cdot\,\sigma)\|_{L^2(\sigma)\to L^2(w)}\le C(1+r)\sup\|T(\cdot\,\sigma)\|_{L^2(\sigma)\to L^2(w)}$,
the supremum over all $T$ with $T1=T^*1=0$, $|||T|||\le1$. The order $1+r$ is sharp.
\item \emph{One weight.} For $w\in A_2$ and every sparse family,
$\|\mathcal A_{\mathcal S}\|_{L^2(w)}\le C(1+\log[w]_{A_2})\sup\|T\|_{L^2(w)}$, the supremum over all $T$ with
$T1=T^*1=0$, $|||T|||\le1$, or over all martingale transforms. The logarithm is sharp: there are weights with
$[w]_{A_2}\to\infty$ and sparse families for which the opposite inequality holds with a constant $c>0$. (Qualitatively nothing
is lost on one space $X\to X$: \cite{Rut16}, \cite[Theorem 1.2]{Nie}.)
\item \emph{Maximal function.} In a two-weight $L^2$ inequality the boundedness of all $T$ with $T1=T^*1=0$, $|||T|||\le1$,
implies the boundedness of the maximal function (for the Hilbert transform alone this is false \cite{RS,LSU12}).
\end{itemize}
Not settled: a description of the pairs of weights for which all operators with $T1=T^*1=0$ are bounded; the loss for one
individual operator.

\bibitem{L13} M.~T. Lacey, \emph{On the separated bumps conjecture for Calder\'on--Zygmund operators}, Hokkaido Math.\ J.\
\textbf{45} (2016), no.~2, 223--242; DOI 10.14492/hokmj/1470139402; arXiv:1310.3507.
\bibitem{LSU12} M.~T. Lacey, E.~T. Sawyer and I.~Uriarte-Tuero, \emph{A two weight inequality for the Hilbert transform
assuming an energy hypothesis}, J.\ Funct.\ Anal.\ \textbf{263} (2012), no.~2, 305--363;
DOI 10.1016/j.jfa.2012.04.019; arXiv:1001.4043.
\bibitem{Nie} Z.~Nieraeth, \emph{The Muckenhoupt condition}, J.\ Funct.\ Anal.\ \textbf{290} (2026), no.~1, 111209;
DOI 10.1016/j.jfa.2025.111209; arXiv:2405.20907.
\bibitem{Rut16} D.~V. Rutsky, \emph{$A_1$-regularity and boundedness of Riesz transforms in Banach lattices of measurable
functions}, Zap.\ Nauchn.\ Sem.\ POMI \textbf{447} (2016), 113--122; English transl.\ J.\ Math.\ Sci.\ \textbf{229}
(2018), 561--567.
\bibitem{Li26} J.~Li, \emph{Local endpoint characterizations via oscillatory sparse domination}, preprint (2026),
arXiv:2611.33783.
```

## References

* [LN] A. K. Lerner, F. Nazarov, *Intuitive dyadic calculus: the basics*, Expo. Math. 37 (2019), no. 3, 225–265; arXiv:1508.05639 (numbering of the arXiv version).
* [Buc] S. M. Buckley, *Estimates for operator norms on weighted spaces and reverse Jensen inequalities*, Trans. Amer. Math. Soc. 340 (1993), 253–272.
* [Cen] X. Cen, *A counterexample to the one-supremum conjecture and sharp logarithmic weighted bounds for Calderón–Zygmund operators*, arXiv:2611.22097.
* [CLR] J. M. Conde-Alonso, E. Lorist, G. Rey, *Cancellative sparse domination*, arXiv:2603.08446.
* [DJ] G. David, J.-L. Journé, *A boundedness criterion for generalized Calderón–Zygmund operators*, Ann. of Math. (2) 120 (1984), 371–397.
* [HM] C. Hoang, K. Moen, *Muckenhoupt–Wheeden conjectures for sparse operators*, arXiv:1609.03889.
* [HP] T. Hytönen, C. Pérez, *Sharp weighted bounds involving $A_\infty$*, Anal. PDE 6 (2013), 777–818.
* [HRT] T. Hytönen, L. Roncal, O. Tapiola, *Quantitative weighted estimates for rough homogeneous singular integrals*, Israel J. Math. 218 (2017), 133–164.
* [Hyt12] T. Hytönen, *The sharp weighted bound for general Calderón–Zygmund operators*, Ann. of Math. (2) 175 (2012), 1473–1506.
* [Hyt12b] T. Hytönen, *The $A_2$ theorem: remarks and complements*, arXiv:1212.3840.
* [Kak] S. Kakaroumpas, *Two-weight estimates for sparse square functions and the separated bump conjecture*, Trans. Amer. Math. Soc. 375 (2022), 3003–3037; arXiv:1908.02867.
* [DiP] F. Di Plinio, *Sparse domination modulo polynomials*, arXiv:2610.09771.
* [L13] M. T. Lacey, *On the separated bumps conjecture for Calderón–Zygmund operators*, Hokkaido Math. J. 45 (2016), no. 2, 223–242; DOI 10.14492/hokmj/1470139402; arXiv:1310.3507.
* [L17] M. T. Lacey, *An elementary proof of the $A_2$ bound*, Israel J. Math. 217 (2017), 181–195.
* [L17b] M. T. Lacey, *The two weight inequality for the Hilbert transform: a primer*, Harmonic analysis, partial differential equations, Banach spaces, and operator theory, Assoc. Women Math. Ser., Springer (2017), 11–84; arXiv:1304.5004.
* [Ler13a] A. K. Lerner, *A simple proof of the $A_2$ conjecture*, Int. Math. Res. Not. IMRN 2013, no. 14, 3159–3170; arXiv:1202.2824.
* [Ler13b] A. K. Lerner, *On an estimate of Calderón–Zygmund operators by dyadic positive operators*, J. Anal. Math. 121 (2013), 141–161; arXiv:1202.1860.
* [Ler16] A. K. Lerner, *On pointwise estimates involving sparse operators*, New York J. Math. 22 (2016), 341–349; arXiv:1512.07247.
* [Ler26] A. K. Lerner, *Sparse domination of Calderón–Zygmund operators by mean oscillations*, arXiv:2605.25919.
* [Li] J. Li, *Local endpoint characterizations via oscillatory sparse domination*, arXiv:2611.33783.
* [LS] M. T. Lacey, S. Spencer, *On entropy bumps for Calderón–Zygmund operators*, Concr. Oper. 2 (2015); DOI 10.1515/conop-2015-0003; arXiv:1504.02888.
* [LSU] M. T. Lacey, E. T. Sawyer, I. Uriarte-Tuero, *Two weight inequalities for discrete positive operators*, arXiv:0911.3437.
* [LSU12] M. T. Lacey, E. T. Sawyer, I. Uriarte-Tuero, *A two weight inequality for the Hilbert transform assuming an energy hypothesis*, J. Funct. Anal. 263 (2012), no. 2, 305–363; DOI 10.1016/j.jfa.2012.04.019; arXiv:1001.4043.
* [Nie] Z. Nieraeth, *The Muckenhoupt condition*, J. Funct. Anal. 290 (2026), no. 1, 111209; DOI 10.1016/j.jfa.2025.111209; arXiv:2405.20907 (numbering of the arXiv version).
* [NTV] F. Nazarov, S. Treil, A. Volberg, *The Bellman functions and two-weight inequalities for Haar multipliers*, J. Amer. Math. Soc. 12 (1999), 909–928.
* [Pet] S. Petermichl, *The sharp bound for the Hilbert transform on weighted Lebesgue spaces in terms of the classical $A_p$ characteristic*, Amer. J. Math. 129 (2007), 1355–1375.
* [RS] M. C. Reguera, J. Scurry, *On joint estimates for maximal functions and singular integrals on weighted spaces*, Proc. Amer. Math. Soc. 141 (2013), 1705–1717; arXiv:1109.2027.
* [Rut16] D. V. Rutsky, *$A_1$-regularity and boundedness of Riesz transforms in Banach lattices of measurable functions*, Zap. Nauchn. Sem. POMI 447 (2016), 113–122; English transl. J. Math. Sci. (N.Y.) 229 (2018), no. 5, 561–567.
* [Saw] E. T. Sawyer, *A characterization of a two-weight norm inequality for maximal operators*, Studia Math. 75 (1982), 1–11.
* [Tre] S. Treil, *A remark on two weight estimates for positive dyadic operators*, Operator-related function theory and time-frequency analysis, Abel Symp. 9, Springer (2015), 185–195; arXiv:1201.1455.

## Errata after the audit (22 December 2026, PT)

The text above is unchanged (its md5 was 8eec5c6097d149879e86f431f19c9113). Items 1–6 are the fixes F1–F6 of `audit_hostile_A.md`, Section 7. Items 7–10 come from `blind_reconstruction_A.md` and from the third reading. They concern interpretation, credit and wording; no proof changes. Section 13 is superseded by the sheet N028.

1. (F1, Section 10) "In the two-weight $L^2$ problem the loss for a sparse family is exactly of the order of the logarithm of the largest ratio of consecutive cubes, or of the largest number of children (Theorem 4)" is too strong. Correct: "In the two-weight $L^2$ problem, measured against $\mathcal K_0$, the loss for a sparse family is at most of the order of the logarithm of the largest ratio of consecutive cubes, or of the largest number of children, and for some families and weights it is of this order (Theorem 4)".
2. (F2, Section 1, item 3; Section 10, open point 1) The order $1+r$ in Theorem 4 belongs to the normalization of $\mathcal K_0$ by the Dini integral. For operators with a fixed modulus of continuity, for instance $t^\delta$, the proof gives only a bound that is exponential in $r$, and Theorem 4 does not determine the order.
3. (F3, Section 1, item 2; Section 10) "What is lost is the cancellation $T1$, $T^*1$" and "For individual operators the information in $T1$ and $T^*1$ is lost" are true for classes only. Correct: "Between the class of all operators and the class $T1=T^*1=0$ exactly the information in $T1$, $T^*1$ is lost; for one operator more can be lost." Indeed $H$ can be bounded for a pair for which $M$ is not; by Theorem 6 this is impossible for the class $\mathcal K_0$.
4. (F4, Section 10, open point 2) For two weights the loss for $H$ alone is infinite, already for a sparse family of triadic intervals in which every interval has two children, each of a third of its length. Take the pair of [LSU12, Section 10] and [RS, Section 6]: the Cantor measure $\gamma$, and $\lambda$ with mass $(2/9)^k$ at a point in the middle gap of each of the $2^k$ intervals of generation $k$. With the family $\mathcal S$ of all these intervals $\mathcal A_{\mathcal S}\gamma\ge(3/2)^k$ at these points, so $\int(\mathcal A_{\mathcal S}\gamma)^2d\lambda\ge\sum_k2^k(9/4)^k(2/9)^k=\infty$. Open is the case of one weight.
5. (F5, Section 11) Theorem 1 is known in substance: it is a formal consequence of [LN, Theorem 13.2] and of the remark that smoothed sparse operators are Calderón–Zygmund operators. For the strong type two-weight inequality it is stated in [L13, Theorem D].
6. (F6) (a) The question of Lerner and Nazarov is not precise, so this is a partial answer. The constants in the upper bounds depend on $n$ and on the Carleson constant $\Lambda$; the martingale transforms in Theorems 2 and 5 are those of the lattice that contains $\mathcal S$. (b) To Section 11: C. Pérez, S. Treil, A. Volberg (arXiv:1006.2630, after Theorem 2.1) write that $[w]_{A_2}\le c\|T\|_{L^2(w)}$ for all "interesting" operators. If this were true for all $w\in A_2$ and one $T$ with $T1\in L^\infty$, it would contradict Theorem 5 (b). But it holds for no $T$: for $w=1$ on $(-\infty,0)$ and $w=Q$ on $(0,\infty)$ we have $[w]_{A_2}\ge Q/4$ and $\|T\|_{L^2(w)}\le Q^{1/2}\|T\|_{L^2\to L^2}$. Correct for $T=H$ is $[w]_{A_2}^{1/2}\le c\|T\|_{L^2(w)}$.
7. (Constants) The blind reconstruction obtains Proposition 4 with an absolute constant, $\sum\ge\frac9{64}(1-\frac1e)N$, and Theorem 5 (a) for $\mathcal M_{\mathcal D}$ with an absolute constant, $C\Lambda(1+\log_2(A/a))$. In Theorem 1' the number $N$ depends also on $\|\eta\|_\infty$; the mollifier $\eta$ is fixed there.
8. (Meaning of Theorem 1) The blind reconstruction, Proposition M, shows: for two classes $\mathcal T,\mathcal T'$ of operators, $\|\mathcal T\|_\Phi\le\kappa_\Phi(N_0)\|\mathcal T'\|_\Phi$ holds for all monotone inequalities $\Phi$ with one $N_0$ if and only if there is $N_1$ such that for all $T\in\mathcal T$ and $\vec f$ one has $|T[\vec f]|\le N_1\sum_{k\le N_1}|T_k'[\vec f^{(k)}]|$ with $T'_k\in\mathcal T'$ and $|f^{(k)}_i|=|f_i|$. So Theorem 1 is equivalent to the two pointwise dominations from which it was derived. For $m=1$ the condition $\int_0^1\rho(t)\frac{dt}t<\infty$ is sufficient.
9. (Credit, Section 11) The dyadic analogue of Proposition 1 is known: V. Fragkiadaki, I. Holmes Fay, *Paraproducts, Bloom BMO and sparse BMO functions*, Rev. Mat. Iberoam. 39 (2023), no. 6, 2079–2118; arXiv:2201.06530, Section 2.3. With $b=\sum_{Q\in\mathcal S}\mathbf 1_Q$ they write $\mathcal A_{\mathcal S}=\Pi_b+\Pi_b^*+T_\tau$ with a martingale transform $T_\tau$, and they conclude that $\sup_{\mathcal S}\|\mathcal A_{\mathcal S}\|_{L^p(w)}$ is comparable to the sum of the suprema for $\Pi_b$, $\Pi_b^*$ and $T_\tau$. They suggest to separate the three parts by showing that each of them is equivalent to the norms of $\mathcal A_{\mathcal S}$ (Remark 2.3). For the martingale transforms on $L^2(w)$ Theorem 5 shows that this is true up to one logarithm, and that the logarithm cannot be removed.
10. (What was checked twice) Theorem 5 (a) with the supremum over $\mathcal K_0$ and Theorem 6 were added to the file of statements after the blind reconstruction had received it. They have passed the hostile audit only. See `AUDIT.md`.
