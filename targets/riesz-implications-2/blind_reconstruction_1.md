Curated by Paata Ivanisvili

# N058: blind reconstruction no. 1 (from the statements only)

Start: Tue Dec 29 10:23:36 PM PST 2026. Last change: Tue Dec 29 11:19:29 PM PST 2026. Read: the statements file, the two briefs, the sheet, constructor_A3.md, constructor_A2.md (Sections 0-4, 7, errata), constructor_A.md (Sections 1, 2, 12, errata), the tables of AUDIT.md. Nothing else about the target.

## Status

| claim | verdict | level |
|---|---|---|
| Theorem 1, all 0 < s < d, all N >= 4 (the proof works for all N >= 2) | **PROVED**, complete proof in Sections 3-7 | 1 |
| Theorem 1 without the term Lambda^2 nu(R^d), for finite nu with some growth bound (7.3) | PROVED (addition) | 1 |
| Theorem 2, 0 < s <= 1 | PROVED: it is Theorem 2 of the audited text constructor_A.md | 1 |
| Theorem 2, 1 < s < d | **PROVED** from Theorem 1 and audited texts (Theorem A', Lemma 7.2 of constructor_A2.md; Sections 3-5(a) of constructor_A3.md), Section 8 | 1 |
| Corollary 3 | PROVED from Theorem 2, growth and the T1 theorem, Section 9 | 1 |

Condition (iv) of the source (Wolff energy, Jones energy) is **not used**. Method: local inequality for A_nu by contradiction and compactness, normalized by A_nu itself; then integration and absorption. No counterexample found, no error found in the statements.

## 0. Notation

$B(x,r)$ = closed ball. $R_tν$, $A_ν$, $S_ν$, $\mathcal K_0$ as in the statements. $D_ν(x,t)=t^{-s}ν(B(x,t))$. For $y\in\mathbb R^d$ and $f\in C^1_c$: $E_yf(z)=(z-y)\cdot\nabla f(z)+sf(z)$.
$\mathcal A(ν)=\iint A_ν^2\frac{dt}tdν$, $\mathcal S(ν)=\int S_ν^2dν$.

## 1. Tests in simple cases

1. *Pieces of planes*, $s$ an integer, $ν=h\mathcal H^s|_V$, $0\le h\le Λ$. For $k\in\mathcal K_0$ the function $k|_V$ has mean zero, so by Littlewood–Paley theory on $V$ $\mathcal A(ν)\le Λ\iint\sup_k|k_t*h|^2\le CΛ\|h\|_2^2\le CΛ^2ν(\mathbb R^d)$. True, already with the second term.
2. *Sums of planes.* Two parallel $s$-planes at distance 1 (density 1, cut off in a ball of radius $R$): $A_ν(x,t)\lesssim1$ for $t\sim1$ and $\lesssim1/t$ for $1\le t\le R$; both sides are $\sim R^s$. Two crossing planes: at distance $\varrho$ from the intersection $A_ν\lesssim\min(1,\varrho/t)$ for $t\ge\varrho$; both sides $\sim ν(\mathbb R^d)$. Very different densities (density $\vartheta\ll1$ on the second plane at distance 1): $A_ν\sim\vartheta$ on the first plane, $\sim1$ on the second, whose mass is $\vartheta$: $\mathcal A\sim\vartheta$, $\mathcal S\sim\vartheta$. True.
3. *Cantor measures* (integer or not integer $s$, contraction ratios such that the densities at the generations are $\vartheta_n\le Λ$): $\mathcal A\sim Σ\vartheta_n^2$, $\mathcal S\sim Σ\vartheta_n^2$. True.
4. *Planes of the wrong dimension.* $ν=c\mathcal H^n|_V$ in a ball, $n\ne s$, smoothed at the scale $\delta$: for $n<s$ $D_ν\sim ct^{n-s}$ for $t>\delta$, so $\mathcal A\sim Λ^2ν(\mathbb R^d)$ with $Λ\sim c\delta^{n-s}$; the energy sits at the smallest scale (for $n>s$ at the largest one). There $R_tν$ is not small either, because a measure with bounded density cannot be symmetric about all its points: $\mathcal S\sim Λ^2ν(\mathbb R^d)$. True. Lattices of points or of parallel planes behave in the same way.
No counterexample; in all cases the inequality has no loss of logarithms.

## 2. Plan

*Observation.* $\mathcal K_0$ consists of the functions $k=E_0f$: $\int_0^\infty(\varrho\partial_\varrho f+sf)\varrho^{s-1}d\varrho=0$, and conversely $f(v)=\int_0^1k(\lambda v)\lambda^{s-1}d\lambda$. So $A_ν(x,t)$ measures how far $ν$ is from being homogeneous of degree $s$ about $x$. Since $E_yf-E_{y'}f=(y'-y)\cdot\nabla f$, homogeneity about two points gives translation invariance: $A_ν=0$ on $\operatorname{supp}ν$ forces $ν=c\mathcal H^s|_V$.

*Strategy I (contradiction and compactness).* Prove a local inequality without any growth condition: for every $\varepsilon$, $A_ν(x,t)^2\le\varepsilon\,\mathfrak M[A_ν^2](x,t)+C_\varepsilon\,\mathfrak M[|Rν|^2](x,t)$, where $\mathfrak M$ is a weighted average over all scales $2^it$ (weights $(1+|i|)^{-2}$) and balls $B(x,2^lt)$ that is bounded on $L^1(dν\,dt/t)$. Integrate and absorb. In the proof by contradiction the measure is normalized by its mass, the *deviation from a plane* by $A_ν(x,t)$ itself: all other values of $A_ν$ are then bounded with slowly growing weights, and this is what makes the limits compact at small and at large scales.
*Strategy II (direct identity).* Write $\mathcal A$ as a trilinear form and look for a null form that connects it with $\mathcal S$. By the sheet no positive form of the simple kind exists for some pairs $(s,d)$; so this is only the reserve.
I follow Strategy I.

## 3. Preliminaries

From now on $N\ge2$ is a fixed integer (so $N\ge4$ is included) and $C$ depends only on $s,d,N,φ$ (and on the auxiliary functions chosen below). $\|f\|_{M,\tau}=\sum_{m\le M}\tau^m\sup|D^mf|$, $\|f\|_M=\|f\|_{M,1}$. $C^M_c(B)$ = functions of class $C^M$ with support in the closed ball $B$. All measures are non-negative and locally finite.
Fix $ψ\in C^\infty([0,\infty))$, non-increasing, $ψ=1$ on $[0,\frac12]$, $\operatorname{supp}ψ\subset[0,1)$, and let $D^ψ_ν(y,\tau)=\tau^{-s}\int ψ(\frac{|z-y|}\tau)dν(z)$. So $2^{-s}D_ν(y,\frac\tau2)\le D^ψ_ν(y,\tau)\le D_ν(y,\tau)$.

> **Lemma 1.** (a) If $f\in C_c^{N+1}(B(y,\tau))$, then $|\int E_yf\,dν|\le C\tau^sA_ν(y,\tau)\|f\|_{N+1,\tau}$.
> (b) Every $k\in\mathcal K_0$ is $k=E_0f$ with $f\in C^N_c(B(0,1))$, $\|f\|_N\le C$.
> (c) $A_ν(y,\tau)\le(\tau'/\tau)^{s+N}A_ν(y,\tau')$ for $0<\tau\le\tau'$.
> (d) If $f\in C^{N+1}_c(B(y,\tau))$ and $\lambda\ge1$, then $\big|\int f\,dν-\lambda^{-s}\int f(y+\frac{z-y}\lambda)dν(z)\big|\le C\tau^s\|f\|_{N+1,\tau}\int_\tau^{\lambda\tau}A_ν(y,\varrho)\frac{d\varrho}\varrho$.
> (e) $|D^ψ_ν(y,\tau_1)-D^ψ_ν(y,\tau_2)|\le C\int_{\tau_1}^{\tau_2}A_ν(y,\varrho)\frac{d\varrho}\varrho$ for $\tau_1<\tau_2$.
> (f) If $ν_j\to ν$ vaguely, then $A_{ν_j}\to A_ν$ and $R_tν_j(y)\to R_tν(y)$ locally uniformly in $(y,\tau)$ resp. $(y,t)\in\mathbb R^d\times(0,\infty)$. In particular $A_ν$ and $R_tν$ are continuous.

*Proof.* (a) Let $k(v)=(E_yf)(y+\tau v)=v\cdot\nabla g(v)+sg(v)$, $g(v)=f(y+\tau v)$. Its support is in the unit ball, $\|k\|_N\le C\|g\|_{N+1}=C\|f\|_{N+1,\tau}$, and $\int_0^\infty k(\varrho ω)\varrho^{s-1}d\varrho=\int_0^\infty\frac d{d\varrho}(\varrho^sg(\varrho ω))d\varrho=0$. So $k\in C\|f\|_{N+1,\tau}\mathcal K_0$, and $\int E_yf\,dν=\int k(\frac{z-y}\tau)dν(z)$.
(b) $f(v)=\int_0^1k(\lambda v)\lambda^{s-1}d\lambda$. Then $|D^mf|\le s^{-1}\sup|D^mk|$ for $m\le N$; for $|v|\ge1$, $v=|v|ω$, $f(v)=|v|^{-s}\int_0^{|v|}k(\varrho ω)\varrho^{s-1}d\varrho=0$; and $E_0f(v)=\int_0^1\frac d{d\lambda}(\lambda^sk(\lambda v))d\lambda=k(v)$.
(c) For $k\in\mathcal K_0$ the function $\tilde k(v)=k(\frac{\tau'}\tau v)$ is in $(\frac{\tau'}\tau)^N\mathcal K_0$, and $\tau^{-s}\int k(\frac{z-y}\tau)dν=(\frac{\tau'}\tau)^s\tau'^{-s}\int\tilde k(\frac{z-y}{\tau'})dν$.
(d) Let $q(\lambda)=\lambda^{-s}\int f(y+\frac{z-y}\lambda)dν(z)$. Then $q'(\lambda)=-\lambda^{-s-1}\int(E_yf)(y+\frac{z-y}\lambda)dν(z)$, and $(E_yf)(y+\frac{z-y}\lambda)=k(\frac{z-y}{\lambda\tau})$ with $k$ from (a). So $|q'(\lambda)|\le C\lambda^{-1}\tau^s\|f\|_{N+1,\tau}A_ν(y,\lambda\tau)$; integrate.
(e) is (d) for $f(z)=ψ(\frac{|z-y|}{\tau_1})$, $\tau=\tau_1$, $\lambda=\tau_2/\tau_1$, divided by $\tau_1^s$.
(f) For $(y,\tau)$ in a compact set the functions $z\mapsto k(\frac{z-y}\tau)$, $k\in\mathcal K_0$, have their supports in one ball and are uniformly bounded and uniformly Lipschitz; so they form a relatively compact set in $C_c$ of a ball, and vague convergence is uniform on it. The same holds for $R_t$. $\square$

**Averages.** For $g\ge0$ on $\mathbb R^d\times(0,\infty)$, $x\in\operatorname{supp}ν$, $t>0$ let $g_i(y,t)=\int_{2^it}^{2^{i+1}t}g(y,\tau)\frac{d\tau}\tau$ and
$$\mathfrak M_νg(x,t)=\sum_{i\in\mathbb Z}(1+|i|)^{-2}\Big[g_i(x,t)+\sum_{l\ge0}\frac{2^{-l}}{ν(B(x,2^{l+1}t))}\int_{B(x,2^lt)}g_i(y,t)\,dν(y)\Big].$$

> **Lemma 2.** $\iint_0^\infty\mathfrak M_νg\,\frac{dt}t\,dν(x)\le C_0\iint_0^\infty g\,\frac{d\tau}\tau\,dν$, $C_0$ an absolute constant.

*Proof.* If $|x-y|\le2^lt$, then $B(x,2^{l+1}t)\supset B(y,2^lt)$. So $\int_{B(y,2^lt)}\frac{dν(x)}{ν(B(x,2^{l+1}t))}\le1$ for every $y$ with $ν(B(y,2^lt))>0$, and by Tonelli's theorem the term with the indices $i,l$ contributes at most $2^{-l}(1+|i|)^{-2}\log2\iint g$. The terms $g_i(x,t)$ contribute $(1+|i|)^{-2}\log2\iint g$. $\square$

## 4. Rough test functions

The class $\mathcal K_0$ is only bounded in $C^N$, while Lemma 1(a) costs one derivative. The next lemma shows that the high frequencies of $k\in\mathcal K_0$ are controlled by $A_ν$ at smaller scales, with a gain.
Fix $\rho\in C_c^\infty(B(0,1))$ with $\int\rho=1$ and $\int v^\alpha\rho\,dv=0$ for $1\le|\alpha|\le N-1$; $\rho_r=r^{-d}\rho(\cdot/r)$.

> **Lemma 3.** Let $N\ge2$, $f\in C_c^N(B(0,1))$, $\|f\|_N\le1$, $q\ge2$ and $f_q=f*\rho_{2^{-q}}$. If $ν(B(0,4))>0$, then
> $$\Big|\int E_0(f-f_q)\,dν\Big|\le\frac C{ν(B(0,4))}\sum_{q'\ge q}2^{-(N-1)q'}\int_{B(0,3)}\Big[A_ν(0,8)+\int_{2^{-q'}}^{16}A_ν(y,\tau)\frac{d\tau}\tau\Big]dν(y).$$

*Proof.* Let $r=2^{-q'}\le\frac14$ and $F=f_{q'+1}-f_{q'}=f*(\rho_{r/2}-\rho_r)$. Then $\operatorname{supp}F\subset B(0,\frac54)$ and $\sup|D^mF|\le C_mr^{N-m}$ for all $m\ge0$: for $m\le N$ subtract the Taylor polynomial of degree $N-m-1$ of $D^mf$, for $m>N$ write $D^mF=D^Nf*D^{m-N}(\rho_{r/2}-\rho_r)$. Since $N\ge2$, $f_q\to f$ in $C^1$, so $\int E_0(f-f_q)dν=\sum_{q'\ge q}\int E_0F\,dν$ and it suffices to estimate one term.
Let $\theta_p(z)=\theta(\frac{z-p}r)$, $p\in\frac r{\sqrt d}\mathbb Z^d$, be a smooth partition of unity with $\operatorname{supp}\theta\subset B(0,1)$, and $F_p=\theta_pF$. So $\operatorname{supp}F_p\subset B(p,r)$ and $\|F_p\|_{M,r}\le C_Mr^N$ for all $M$; only $|p|\le\frac32$ occur. Let $a(y)=A_ν(0,8)+\int_r^{16}A_ν(y,\tau)\frac{d\tau}\tau$.

*Claim: $|\int E_0F_p\,dν|\le Cr^{N-1+s}a(y)$ for every $y\in B(p,3r)$.* We have $E_0F_p=E_yF_p+y\cdot\nabla F_p$, $|y|\le\frac94$ and $\operatorname{supp}F_p\subset B(y,4r)$. By Lemma 1(a), $|\int E_yF_pdν|\le Cr^{s+N}A_ν(y,4r)$. For $H=y\cdot\nabla F_p$ we have $\|H\|_{N+1,4r}\le Cr^{N-1}$, and Lemma 1(d) with $\tau=4r$, $\lambda=\frac1r$ gives
$$\Big|\int H\,dν-r^s\int H(y+r(z-y))\,dν(z)\Big|\le Cr^{s+N-1}\int_{4r}^4A_ν(y,\varrho)\frac{d\varrho}\varrho .$$
Let $\tilde F(z)=F_p(y+r(z-y))$; then $\operatorname{supp}\tilde F\subset B(y,4)\subset B(0,8)$, $\|\tilde F\|_{N+1}\le Cr^N$ and $rH(y+r(z-y))=y\cdot\nabla\tilde F(z)=E_0\tilde F(z)-E_y\tilde F(z)$. By Lemma 1(a) $|r^s\int H(y+r(z-y))dν(z)|\le Cr^{s-1}r^N(A_ν(0,8)+A_ν(y,4))$. Finally $A_ν(y,4)$ and $A_ν(y,4r)$ are at most $C\int_r^{16}A_ν(y,\tau)\frac{d\tau}\tau$ by Lemma 1(c). This proves the claim.

*Summation.* Let $\mathcal N=ν(B(0,4))$. For $y\in B(p,r)$ we have $B(0,4)\subset B(y,8)$, so by Lemma 1(e) with $\tau_1=2r$, $\tau_2=16$
$$16^{-s}\mathcal N\le D^ψ_ν(y,16)\le D^ψ_ν(y,2r)+Ca(y)\le(2r)^{-s}ν(B(p,3r))+Ca(y),\quad\text{i.e.}\quad\mathcal N\le C_1\big(r^{-s}ν(B(p,3r))+a(y)\big).$$
*Case 1:* $C_1a(y)\le\frac12\mathcal N$ for some $y\in B(p,r)$. Then $r^s\le C\mathcal N^{-1}ν(B(p,3r))$, and by the claim $|\int E_0F_pdν|\le Cr^{N-1}\mathcal N^{-1}ν(B(p,3r))\inf_{B(p,3r)}a\le Cr^{N-1}\mathcal N^{-1}\int_{B(p,3r)}a\,dν$.
*Case 2:* $C_1a>\frac12\mathcal N$ on $B(p,r)$. As $|E_0F_p|\le Cr^{N-1}$, $|\int E_0F_pdν|\le Cr^{N-1}ν(B(p,r))\le Cr^{N-1}\mathcal N^{-1}\int_{B(p,r)}a\,dν$.
The balls $B(p,3r)$ lie in $B(0,3)$ and have bounded overlap. Summation over $p$ gives $|\int E_0F\,dν|\le Cr^{N-1}\mathcal N^{-1}\int_{B(0,3)}a\,dν$. $\square$

*Remark.* There is no doubling condition here; Case 2 takes care of the places where $ν$ is thin compared with $\mathcal N$.

## 5. Symmetric measures with slowly varying density

> **Proposition 4.** Let $ν\ne0$ be locally finite, $K=\operatorname{supp}ν$, and suppose
> (i) $R_tν(y)=0$ for all $t>0$ and all $y\in K\cup\{0\}$;
> (ii) $ν(B(0,t))\le Ct^s(1+\log t)^2$ for $t\ge1$;
> (iii) for $ν$-almost every $y$ there is $C_y$ with $ν(B(y,t))\le C_yt^s(1+\log\frac1t)^3$ for $0<t\le1$.
> Then $s$ is an integer and $ν=c\mathcal H^s|_V$ with $c>0$ and an $s$-dimensional linear subspace $V$. In particular $A_ν(0,t)=0$ for all $t>0$.

*Proof.* **Step 1 (formula of Mattila and Preiss).** Let $m_t(y)=\int φ(\frac{|z-y|}t)dν(z)$ and $M_t(y)=\int|φ'(\frac{|z-y|}t)|\frac{(z-y)\otimes(z-y)}{t|z-y|}dν(z)\ge0$. The function $Ψ_t(v)=vφ(|v|/t)$ has $DΨ_t(v)=φ(\frac{|v|}t)I+φ'(\frac{|v|}t)\frac{v\otimes v}{t|v|}$, $|D^2Ψ_t|\le C/t$ and support in $B(0,2t)$, and $t^{s+1}R_tν(y)=\int Ψ_t(y-z)dν(z)$. So, if $y$ and $y+u$ are in $K\cup\{0\}$, (i) and Taylor's formula give
$$|m_t(y)u-M_t(y)u|\le C\tfrac{|u|^2}tν(B(y,2t+|u|));\qquad\text{moreover } t\partial_tm_t(y)=\operatorname{tr}M_t(y). \tag{5.1}$$

**Step 2: $n:=\dim V\le s$, where $V=\operatorname{span}K$.** Let $n\ge1$, $u_1,\dots,u_n\in K$ a basis of $V$, and $m(t)=m_t(0)$. As $K\subset V$, $M_t(0)$ maps $V$ to $V$ and vanishes on $V^\perp$. By (5.1) with $y=0$, $u=u_i$: $|\operatorname{tr}M_t(0)-n\,m(t)|\le C't^{-1}ν(B(0,3t))\le C't^{-1}m(3t)$ for $t\ge t_0=\max|u_i|$. So $(t^{-n}m(t))'\ge-C't^{-n-2}m(3t)$ for $t\ge t_0$. Let $σ\ge0$ be the infimum of the $σ'\ge0$ with $m(t)=O(t^{σ'})$, $t\to\infty$; by (ii) $σ\le s$. Suppose $n>s$, and let $0<\delta<1$. Since $t^{-n}m(t)\to0$, integration from $T$ to $\infty$ gives $T^{-n}m(T)\le C\int_T^\infty t^{-n-2+σ+\delta}dt=C''T^{-n-1+σ+\delta}$ (note $σ+\delta<n+1$), i.e. $m(T)=O(T^{σ-(1-\delta)})$. If $σ\ge1-\delta$, this contradicts the definition of $σ$; if $σ<1-\delta$, then $m(T)\to0$, but $m$ is non-decreasing and not zero. So $n\le s$.

**Step 3: $n\ge s$.** $ν$ is a measure on $V\cong\mathbb R^n$, so for $ν$-a.e. $y$ the limit of $\mathcal H^n(V\cap B(y,t))/ν(B(y,t))$ as $t\to0$ exists and is finite (differentiation theorem). So $ν(B(y,t))\ge c_yt^n$ for small $t$, $c_y>0$. If $n<s$, this contradicts (iii). Hence $n=s$; in particular $s$ is an integer, $1\le s\le d-1$.

**Step 4: the density is constant on $K$.** For $y\in K$ let $T_y\subset V$ be the span of all limits of $\frac{y_i-y}{|y_i-y|}$, $y_i\in K\setminus\{y\}$, $y_i\to y$. *$T_y=V$ for $ν$-a.e. $y$:* If $T_y\ne V$, choose a hyperplane $W\supset T_y$ of $V$; there is $\delta>0$ with $\operatorname{dist}(z-y,W)\le\frac1{10}|z-y|$ for $z\in K\cap B(y,\delta)$ (otherwise there is a limit direction outside $W$). Replacing $W$ by one of finitely many hyperplanes $W'$ and $\delta$ by $\frac1m$, we see that $\{y:T_y\ne V\}$ is a countable union of sets $G$ with $\operatorname{diam}G<\frac1m$ and $\operatorname{dist}(z-y,W')\le\frac15|z-y|$ for $z,y\in G$. Every $G$ lies on a Lipschitz graph over $W'$, so $\{T_y\neq V\}$ is contained in a Borel set $G^*$ of $σ$-finite measure $\mathcal H^{s-1}$. By (iii) $ν(B(y,t))=o(t^{s-1})$ for $ν$-a.e. $y$, and the density theorem (P. Mattila, *Geometry of sets and measures in Euclidean spaces*, Theorem 6.9(1)) gives $ν(G^*)=0$.
Let $T_y=V$. Divide (5.1), $u=y_i-y$, by $|u|$ and let $i\to\infty$: $M_t(y)e=m_t(y)e$ for every limit direction $e$, hence for all $e\in V$. So $t\partial_tm_t(y)=s\,m_t(y)$ and $m_t(y)=b(y)t^s$ for all $t>0$. As $(y,t)\mapsto m_t(y)$ is continuous, this holds for all $y\in K$. For $y,y'\in K$, $|m_t(y)-m_t(y')|\le C\frac{|y-y'|}tν(B(y,3t))=O(t^{s-1})$ as $t\to\infty$; so $b(y)=b(y')=:b$. Thus
$$ν(B(y,t))\le bt^s\le ν(B(y,2t))\qquad(y\in K,\ t>0),\qquad b>0. \tag{5.2}$$
In particular $ν(E)\le Cb\mathcal H^s(E)$ for Borel sets $E\subset V$.

**Step 5: $K=V$.** Suppose there is $p\in V\setminus K$. Let $ϱ=\operatorname{dist}(p,K)$, $y_0\in K$, $|p-y_0|=ϱ$, $e=\frac{y_0-p}ϱ$. For $z\in K$, $ϱ^2\le|z-p|^2=|z-y_0|^2+2ϱ(z-y_0)\cdot e+ϱ^2$, so $(z-y_0)\cdot e\ge-\frac{|z-y_0|^2}{2ϱ}$. By (i) $\int(z-y_0)\cdot e\,φ(\frac{|z-y_0|}t)dν(z)=0$, hence
$$\int((z-y_0)\cdot e)_+φ(\tfrac{|z-y_0|}t)dν(z)=\int((z-y_0)\cdot e)_-φ(\tfrac{|z-y_0|}t)dν(z)\le\tfrac{2t^2}ϱν(B(y_0,2t))\le Cbt^{s+2}/ϱ .$$
Let $\lambda>\frac1{2ϱ}$. In $K\cap B(y_0,t)$ the set $\{(z-y_0)\cdot e\le-\lambda t^2\}$ is empty, $\{(z-y_0)\cdot e\ge\lambda t^2\}$ has measure at most $Cbt^s/(\lambda ϱ)$, and the slab $\{|(z-y_0)\cdot e|<\lambda t^2\}$ has measure at most $Cb\lambda t^{s+1}$ by (5.2). So $b(\frac t2)^s\le ν(B(y_0,t))\le Cbt^s(\frac1{\lambda ϱ}+\lambda t)$. For $\lambda$ large (depending on $ϱ$) and then $t\to0$ this is a contradiction.

**Step 6: conclusion.** Let $Γ(r)=\int_r^\infty r'φ(r')dr'$ and $u_t(y)=\int Γ(\frac{|y-z|}t)dν(z)$. Then $\nabla u_t(y)=-t^{-2}\int(y-z)φ(\frac{|y-z|}t)dν(z)=-t^{s-1}R_tν(y)=0$ for $y\in K=V$, so $u_t$ is constant on $V$ for every $t$. By (5.2) $ν=h\mathcal H^s|_V$ with a bounded function $h$, and $t^{-s}u_t(y)\to h(y)\int_VΓ(|v|)dv$ as $t\to0$ at every Lebesgue point $y$ of $h$. So $h$ is a constant $c>0$. For $k\in\mathcal K_0$, $\int k(\frac zt)dν(z)=ct^s\int_{V\cap S^{d-1}}\int_0^\infty k(ϱω)ϱ^{s-1}dϱ\,dω=0$, that is $A_ν(0,t)=0$. $\square$

*Remark.* (ii) and (iii) exclude the other symmetric measures: $n$-planes with $n\ne s$, lattices, families of parallel planes.

## 6. The local inequality

> **Proposition 5.** Let $0<s<d$, $N\ge2$. For every $\varepsilon\in(0,1)$ there is $C_\varepsilon=C(\varepsilon,s,d,N,φ)$ such that for **every** locally finite measure $ν$ (no growth condition), all $x\in\operatorname{supp}ν$ and $t>0$
> $$A_ν(x,t)^2\le\varepsilon\,\mathfrak M_ν[A_ν^2](x,t)+C_\varepsilon\,\mathfrak M_ν[|Rν|^2](x,t),\qquad |Rν|^2(y,\tau):=|R_\tau ν(y)|^2 .$$

*Proof.* Suppose that this is false for some $\varepsilon$. The inequality is invariant under translations, under $ν\mapsto cν$, and under dilations ($ν'(E)=ν(tE)$: $A_{ν'}(y,\tau)=t^sA_ν(ty,t\tau)$, and the same for $R$). So there are measures $ν_j$ with $0\in\operatorname{supp}ν_j$, $ν_j(B(0,1))=1$ and, with $\varepsilon_j:=A_{ν_j}(0,1)>0$,
$$\mathfrak M_{ν_j}[A_{ν_j}^2](0,1)\le\varepsilon^{-1}\varepsilon_j^2,\qquad\mathfrak M_{ν_j}[|Rν_j|^2](0,1)\le j^{-1}\varepsilon_j^2 .\tag{6.1}$$
Since $|k|\le1$ on $\mathcal K_0$, $\varepsilon_j\le ν_j(B(0,1))=1$. Constants $C$ may now depend on $\varepsilon$, but not on $j$.

**Step 1 (compactness).** From (6.1), for all $i\in\mathbb Z$, $\int_{2^i}^{2^{i+1}}A_{ν_j}(0,\tau)^2\frac{d\tau}\tau\le C(1+|i|)^2\varepsilon_j^2$; so by Lemma 1(c)
$$A_{ν_j}(0,\tau)\le C(1+|\log\tau|)\,\varepsilon_j\quad(\tau>0),\qquad\int_1^TA_{ν_j}(0,\tau)\frac{d\tau}\tau\le C(1+\log T)^2\varepsilon_j\quad(T\ge1).\tag{6.2}$$
By Lemma 1(e) $D^ψ_{ν_j}(0,T)\le1+C(1+\log T)^2$, hence $ν_j(B(0,T))\le CT^s(1+\log T)^2$ for $T\ge1$. After passing to a subsequence, $ν_j\to ν_\infty$ vaguely and $\varepsilon_j\to\varepsilon_\infty\in[0,1]$. We have $ν_\infty(B(0,1))\ge1$ (closed ball), and
$$ν_\infty(B(0,T))\le CT^s(1+\log T)^2\qquad(T\ge1).\tag{6.3}$$
The balls $B(0,2^{l+1})$ have measures $ν_j\le C_l$, so (6.1) gives for all $i\in\mathbb Z$, $l\ge0$
$$\int_{B(0,2^l)}\int_{2^i}^{2^{i+1}}A_{ν_j}^2\frac{d\tau}\tau dν_j\le C_l(1+|i|)^2\varepsilon_j^2,\qquad\int_{B(0,2^l)}\int_{2^i}^{2^{i+1}}|R_\tau ν_j|^2\frac{d\tau}\tau dν_j\le C_l(1+|i|)^2\frac{\varepsilon_j^2}j .\tag{6.4}$$
By Lemma 1(f) we can pass to the limit (first on open balls, where vague convergence is lower semicontinuous for non-negative continuous functions). So $R_\tau ν_\infty=0$ on $\operatorname{supp}ν_\infty$ for all $\tau>0$; also $R_\tau ν_\infty(0)=0$ for all $\tau$, from the terms $g_i(x,t)$ in (6.1).

**Step 2: $\varepsilon_\infty=0$.** We apply Proposition 4 to $ν_\infty$. (i) was just shown, (ii) is (6.3). (iii): by (6.4) in the limit $\int_{B(0,2^l)}\sum_{i\le0}(1+|i|)^{-4}\int_{2^i}^{2^{i+1}}A_{ν_\infty}^2\frac{d\tau}\tau dν_\infty<\infty$; so for $ν_\infty$-a.e. $y$ $\int_{2^i}^{2^{i+1}}A_{ν_\infty}(y,\tau)^2\frac{d\tau}\tau\le C_y(1+|i|)^4$ for all $i\le0$, hence $\int_t^1A_{ν_\infty}(y,\tau)\frac{d\tau}\tau\le C_y(1+\log\frac1t)^3$, and Lemma 1(e) gives (iii). So $A_{ν_\infty}(0,1)=0$. But $A_{ν_\infty}(0,1)=\lim\varepsilon_j=\varepsilon_\infty$. (If $s$ is not an integer, Proposition 4 is already a contradiction and the proof is finished.)
From now on $s$ is an integer, $\varepsilon_j\to0$, and $ν_\infty=c_0\mathcal H^s|_V$ with $c_0>0$ and an $s$-dimensional subspace $V$.

**Step 3 (mass far from $V$; points near a basis of $V$).** *For $a>0$, $m\ge0$ and $j\ge j(a,m)$*
$$ν_j(\{z\in B(0,2^m):\operatorname{dist}(z,V)\ge a\})\le C_{a,m}\,\varepsilon_j^2.\tag{6.5}$$
Let $\tau_m=2^{m+2}$ and $z\in B(0,2^m)\setminus V$. Then $A_{ν_\infty}(z,\tau_m)>0$: otherwise $A_{ν_\infty}(z,\cdot)=0$ on $(0,\tau_m]$ by Lemma 1(c), and $D^ψ_{ν_\infty}(z,\cdot)$ is constant on $(0,\tau_m]$ by Lemma 1(e); but it is $0$ for $\tau<\operatorname{dist}(z,V)$ and positive for $\tau=\tau_m>2\operatorname{dist}(z,V)$. By continuity and Lemma 1(f), $A_{ν_j}(z,\tau_m)\ge c(a,m)>0$ on the compact set in (6.5) for large $j$; by Lemma 1(c) the same is true for $\tau\in[\tau_m,2\tau_m]$ with a smaller $c$, and (6.4) with $l=m$, $i=m+2$ gives (6.5).
Let $e_1,\dots,e_s$ be an orthonormal basis of $V$. Since $ν_j(B(e_i,\frac1{2s}))\ge c>0$ for large $j$, (6.4) and Chebyshev's inequality give points $y_i=y_i^{(j)}\in B(e_i,\frac1{2s})$ with $\int_{2^m}^{2^{m+1}}A_{ν_j}(y_i,\tau)^2\frac{d\tau}\tau\le C(1+m)^4\varepsilon_j^2$ for all $m\ge0$. So with $y_0=0$, by (6.2) and Lemma 1(c),
$$A_{ν_j}(y_i,2^m)\le C_m\varepsilon_j\qquad(0\le i\le s,\ m\ge0).$$
For a subsequence $y_i^{(j)}\to y_i^\infty$; then $A_{ν_\infty}(y_i^\infty,8)=0$, so $y_i^\infty\in V$ by the first part of this step. The $y_i^\infty$, $i\ge1$, are linearly independent, so $\operatorname{span}(y_1^{(j)},\dots,y_s^{(j)})\to V$, and there are rotations $O_j\to I$ that map this space onto $V$. We replace $ν_j$ by its image under $O_j$; all statements above are invariant under rotations about $0$, and $ν_\infty$ is the same. So we may assume $y_i^{(j)}\in V$. We write $V=\mathbb R^s\times\{0\}$, $z=(z',z'')$, $\nabla''=\nabla_{z''}$.

**Step 4 (almost invariance along $V$).** Let $f\in C_c^{N+1}(B(0,2^m))$. Lemma 1(a) with $\tau=2^{m+2}$ gives $|\int E_{y_i}f\,dν_j|\le C_m\varepsilon_j\|f\|_{N+1}$, $0\le i\le s$. We have $E_0f-E_{y_i}f=y_i\cdot\nabla f$, and $y_1,\dots,y_s$ is a basis of $V$ with bounds independent of $j$; moreover $E_0f=z''\cdot\nabla''f+\sum_{i\le s}\partial_i(z_if)$. Hence
$$\Big|\int\partial_if\,dν_j\Big|\le C_m\varepsilon_j\|f\|_{N+1}\ (i\le s),\qquad\Big|\int z''\cdot\nabla''f\,dν_j\Big|\le C_m\varepsilon_j\|f\|_{N+1}.\tag{6.6}$$

**Step 5 (first order expansion).** *There are $c_j\to c_0$ such that for $m\ge0$, $j\ge j(m)$, $f\in C_c^{N+2}(B(0,2^m))$*
$$\Big|\int f\,dν_j-c_j\int_Vf\,d\mathcal H^s\Big|\le C_m\varepsilon_j\|f\|_{N+2}.\tag{6.7}$$
Let $\theta_0\in C_c^\infty((-1,1))$, $\int\theta_0=1$, $\theta(z')=\prod_{i\le s}\theta_0(z_i)$, $ξ\in C_c^\infty(\mathbb R^{d-s})$, $ξ=1$ for $|z''|\le1$, $ξ=0$ for $|z''|\ge2$, and $c_j=\int\theta(z')ξ(z'')dν_j\to c_0$. Let $f^0=f$ and $f^i(z)=\theta_0(z_i)\int_{\mathbb R}f^{i-1}dz_i$, $i\le s$. Then $f^{i-1}-f^i=\partial_iF_i$, where $F_i(z)=\int_{-\infty}^{z_i}(f^{i-1}-f^i)$ has support in the cube $[-2^m,2^m]^d$ and $\|F_i\|_{N+2}\le C_m\|f\|_{N+2}$. By (6.6) $|\int f\,dν_j-\int\theta(z')g(z'')dν_j|\le C_m\varepsilon_j\|f\|_{N+2}$, $g(z'')=\int f(z',z'')dz'$; $g(0)=\int_Vf$. Let $g_0=g-g(0)ξ$ (support in $|z''|\le2^{m+1}$, $g_0(0)=0$) and $G(w)=\int_0^1g_0(\lambda w)\frac{d\lambda}\lambda$. $G$ is of class $C^{N+1}$ with norm $\le C_m\|f\|_{N+2}$ on $|w|\le2^{m+2}$, and $w\cdot\nabla G=g_0$. With $ξ_m(w)=ξ(2^{-m-1}w)$ we have $w\cdot\nabla(ξ_mG)=g_0+G\,w\cdot\nabla ξ_m$, and the last term is supported in $|w|\ge2^{m+1}$. So (6.6) for $\theta\otimes ξ_mG$ and (6.5) give $|\int\theta g_0\,dν_j|\le C_m(\varepsilon_j+\varepsilon_j^2)\|f\|_{N+2}$, and (6.7) follows.

**Step 6 (the normalized limit).** Let $η_j(f)=\varepsilon_j^{-1}(\int f\,dν_j-c_j\int_Vf\,d\mathcal H^s)$. By (6.7) $|η_j(f)|\le C_m\|f\|_{N+2}$ for $f\in C_c^{N+2}(B(0,2^m))$, $j\ge j(m)$. By the Arzelà–Ascoli theorem and a diagonal argument there is a subsequence such that $η_j(f)\to η(f)$ for all $f\in C_c^{N+3}(\mathbb R^d)$, **uniformly on bounded subsets of $C_c^{N+3}(B(0,2^m))$** for every $m$. $η$ is linear, $|η(f)|\le C_m\|f\|_{N+2}$. For large scales: let $f\in C_c^{N+3}(B(0,2^l))$, $f^{(l)}(z)=f(2^lz)$. Lemma 1(d) for $f^{(l)}$ with $y=0$, $\tau=1$, $\lambda=2^l$, and (6.2) give $|\int f^{(l)}dν_j-2^{-ls}\int f\,dν_j|\le C(1+l)^2\varepsilon_j\|f^{(l)}\|_{N+1}$; for $\mathcal H^s|_V$ the left side is $0$. With (6.7) for $f^{(l)}$, $m=0$, we get
$$|η(f)|\le C2^{ls}(1+l)^2\|f^{(l)}\|_{N+2}\qquad(l\ge0,\ C\text{ independent of }l).\tag{6.8}$$

**Step 7 (second moments).** *$\int_{B(0,2^m)}|z''|^2dν_j\le C_m\varepsilon_j^2$ for $j\ge j(m)$.* By (6.4) there is $\tau=\tau_j\in[2^{m+3},2^{m+4}]$ with $\int_{B(0,2^m)}|R_\tau ν_j|^2dν_j\le C_m\varepsilon_j^2$. For $z\in\mathbb R^d$ let $p_z^\tau(y)=(z-y)\tau^{-s-1}φ(\frac{|z-y|}\tau)$, a function in $C_c^\infty$. Then
$$R_\tau ν_j(z)=\int p^\tau_z\,dν_j=c_jz''κ_\tau(z'')+\varepsilon_jη_j(p_z^\tau),\qquad κ_\tau(z'')=\tau^{-s-1}\int_{\mathbb R^s}φ\big(\tfrac{\sqrt{|v|^2+|z''|^2}}\tau\big)dv,\tag{6.9}$$
because the component of $\int_Vp_z^\tau d\mathcal H^s$ along $V$ vanishes by symmetry. For $|z|\le2^m$ we have $κ_\tau(z'')\ge c_m$ and $|η_j(p_z^\tau)|\le C_m$, so $|z''|\le C_m(|R_\tau ν_j(z)|+\varepsilon_j)$; square and integrate.

**Step 8 (structure of $η$).** If $f\in C^{N+3}_c$ and $f=0$, $\nabla''f=0$ on $V$, then $|f|\le C_f|z''|^2$ and $|η_j(f)|=\varepsilon_j^{-1}|\int f\,dν_j|\le C\varepsilon_j\to0$ by Step 7; so $η(f)=0$. Therefore, with the distributions $h(g)=η(g\otimes ξ)$ and $w_i(g)=η(g\otimes z_i''ξ)$, $g\in C_c^{N+3}(\mathbb R^s)$, on $V=\mathbb R^s$,
$$η(f)=h(f|_V)+\sum_iw_i(\partial_{z_i''}f|_V)\qquad(f\in C_c^{N+4}(\mathbb R^d)).\tag{6.10}$$

**Step 9 (equations for $h$ and $w$).** By (6.1) and (6.4), after passing to a subsequence, for almost every $\tau>0$
$$\varepsilon_j^{-2}\int_{B(0,2^l)}|R_\tau ν_j|^2dν_j\to0\ \text{ for all }l,\qquad\varepsilon_j^{-1}R_\tau ν_j(0)\to0.\tag{6.11}$$
Fix such a $\tau$ and $g\in C_c^\infty(\mathbb R^d)$. By the Cauchy–Schwarz inequality $\varepsilon_j^{-1}\int gR_\tau ν_j\,dν_j\to0$. Insert (6.9). The first term is $\varepsilon_j^{-1}c_j\int g\,z''κ_\tau(z'')dν_j=c_jη_j(g\,z''κ_\tau)$, as $z''=0$ on $V$; by (6.10) it tends to $c_0κ_\tau(0)\,(w_i(g|_V))_i$. In the second term, $η_j(p_z^\tau)\to η(p_z^\tau)$ uniformly for $z\in\operatorname{supp}g$ by Step 6, the limit is continuous in $z$, and $ν_j\to c_0\mathcal H^s|_V$ vaguely; so $\int g(z)η_j(p_z^\tau)dν_j(z)\to c_0\int_Vg(x)η(p_x^\tau)dx$. For $x\in V$ the restriction of $p_x^\tau$ to $V$ is $(x-y)φ_\tau(|x-y|)$, $φ_\tau(\varrho)=\tau^{-s-1}φ(\varrho/\tau)$, and $\partial_{y_i''}p_x^\tau|_V=-φ_\tau(|x-y|)e_i''$. So (6.10) gives, for a.e. $\tau>0$,
$$\text{(Tan)}\quad h\big((x-\cdot)φ_\tau(|x-\cdot|)\big)=0\ \ \forall x\in V;\qquad\text{(Nor)}\quad\Big(\int_{\mathbb R^s}φ_\tau(|v|)dv\Big)w_i=φ_\tau(|\cdot|)*w_i\ \text{ in }\mathcal D'(\mathbb R^s).$$

**Step 10 (solutions).** *$h$ is a constant function and $w_i(x)=b_i\cdot x$ is a linear function.*
By (6.8), applied to $g\otimes ξ$ and $g\otimes z_i''ξ$ with $\operatorname{supp}g\subset B(0,2^l)$, the numbers $|h(g)|$, $|w_i(g)|$ are at most $C2^{lC}\|g\|_{N+2}$; so $h$ and $w_i$ are tempered. Let $Φ$ be the Fourier transform of $φ(|\cdot|)$ on $\mathbb R^s$; it is radial, real, real-analytic, not constant, and $|Φ(\zeta)|<Φ(0)$ for $\zeta\ne0$ because $φ\ge0$, $φ\not\equiv0$.
(Tan) says that $h*Ψ=0$ for $Ψ(y)=yφ_\tau(|y|)$, whose Fourier transform is a non-zero constant times $(\nabla Φ)(\tau\zeta)$. For $\zeta_0\ne0$ we have $\nabla Φ(\tau\zeta_0)\ne0$ for all $\tau>0$ outside a discrete set, so $\hat h=0$ near $\zeta_0$. Hence $\operatorname{supp}\hat h\subset\{0\}$ and $h$ is a polynomial. For a polynomial, (Tan) reads $\int vφ(|v|)h(x-\tau v)dv=0$ for a.e. $\tau$; this is a polynomial in $\tau$, and its coefficient of $\tau$ is $-\frac1s\int|v|^2φ(|v|)dv\,\nabla h(x)$. So $\nabla h=0$.
(Nor) says $(Φ(\tau\zeta)-Φ(0))\hat w_i=0$, so $\operatorname{supp}\hat w_i\subset\{0\}$ and $w_i$ is a polynomial. Let $n_i$ be its degree and $P\neq0$ its homogeneous part of degree $n_i$. Choose $g\in C_c^\infty(\mathbb R^s)$, $\operatorname{supp}g\subset B(0,\frac14)$, with $\int Pg\ne0$, and let $f(z)=g(2^{-l}z')\,z_i''\,ξ(2^{3-l}z'')$, $l\ge3$. Then $\operatorname{supp}f\subset B(0,2^l)$, $η(f)=w_i(g(2^{-l}\cdot))=2^{ls}\int w_i(2^lx)g(x)dx$, and $\|f^{(l)}\|_{N+2}\le C2^l$. So (6.8) gives $|\int w_i(2^lx)g(x)dx|\le C2^l(1+l)^2$ for all $l\ge3$, while the left side is $\sim2^{ln_i}$. Hence $n_i\le1$: $w_i(x)=a_i+b_i\cdot x$.
By (6.9) with $z=0$, (6.11) and (6.10): $0=\lim\varepsilon_j^{-1}R_\tau ν_j(0)=η(p_0^\tau)$, whose components orthogonal to $V$ are $-w_i(φ_\tau(|\cdot|))=-a_i\int_{\mathbb R^s}φ_\tau(|v|)dv$. So $a_i=0$.

**Step 11 (contradiction).** *If $k\in C_c^{N+4}(B(0,2))$ has $\int_0^\infty k(\varrho ω)\varrho^{s-1}d\varrho=0$ for every unit vector $ω$, then $η(k)=0$.* Indeed $\int_Vk\,d\mathcal H^s=0$, so the first term of (6.10) is $0$. The function $v\mapsto\int_0^\infty k(\varrho v)\varrho^{s-1}d\varrho$ vanishes for all $v\ne0$ (homogeneity); its derivative in the direction $e$ is $\int_0^\infty\varrho\,\partial_ek(\varrho v)\varrho^{s-1}d\varrho=0$. In polar coordinates on $V$, $w_i(\partial_{z_i''}k|_V)=\int_{V\cap S^{d-1}}(b_i\cdot ω)\int_0^\infty\varrho\,\partial_{z_i''}k(\varrho ω)\varrho^{s-1}d\varrho\,dω=0$.
Now let $k\in\mathcal K_0$, $k=E_0f$ as in Lemma 1(b), and $f_q=f*\rho_{2^{-q}}$, $q\ge2$, as in Section 4. By Lemma 3, $ν_j(B(0,4))\ge1$, (6.2), (6.4) and the Cauchy–Schwarz inequality
$$\Big|\int E_0(f-f_q)\,dν_j\Big|\le C\sum_{q'\ge q}2^{-(N-1)q'}(1+q')^2\varepsilon_j\le C_*2^{-q/2}\varepsilon_j ,$$
with $C_*$ independent of $j,k,q$. (For the sum over scales: $\int_{B(0,4)}\int_{2^{-q'}}^{16}A_{ν_j}\frac{d\tau}\tau dν_j\le\sum_{-q'\le i\le3}C(1+|i|)\varepsilon_j$.) Fix $q$ with $C_*2^{-q/2}\le\frac14$. The functions $E_0f_q$, $k\in\mathcal K_0$, have the cancellation in the first sentence of this step, support in $B(0,2)$, and form a bounded subset of $C_c^{N+4}$. So $\int_VE_0f_q=0$, $η(E_0f_q)=0$, and by Step 6 $\int E_0f_q\,dν_j=\varepsilon_jη_j(E_0f_q)=o(\varepsilon_j)$ uniformly in $k\in\mathcal K_0$. Therefore
$$\varepsilon_j=A_{ν_j}(0,1)=\sup_{k\in\mathcal K_0}\Big|\int k\,dν_j\Big|\le\tfrac14\varepsilon_j+o(\varepsilon_j),$$
which is impossible for large $j$, since $\varepsilon_j>0$. $\square$

## 7. Proof of Theorem 1

**7.1. Measures with $\mathcal A(ν)<\infty$.** Integrate Proposition 5 with respect to $\frac{dt}tdν(x)$ and use Lemma 2: $\mathcal A(ν)\le C_0\varepsilon\mathcal A(ν)+C_0C_\varepsilon\mathcal S(ν)$. With $\varepsilon=\frac1{2C_0}$ this gives, for every locally finite $ν$,
$$\mathcal A(ν)<\infty\quad\Longrightarrow\quad\mathcal A(ν)\le C\mathcal S(ν).\tag{7.1}$$

**7.2. The general case.** Let $ν$ be finite with growth $Λ$. Let $\varrho\in C_c^\infty(B(0,1))$, $\varrho\ge0$, $\int\varrho=1$, $\varrho_\delta=\delta^{-d}\varrho(\cdot/\delta)$, $ν_\delta=\varrho_\delta*ν$, $\delta>0$. Then $ν_\delta(\mathbb R^d)=ν(\mathbb R^d)$, $ν_\delta$ has growth $Λ$ and a density $\le CΛ\delta^{s-d}$. So $A_{ν_\delta}(x,t)\le D_{ν_\delta}(x,t)\le\min(CΛ\delta^{s-d}t^{d-s},ν(\mathbb R^d)t^{-s})$, hence $\mathcal A(ν_\delta)<\infty$, and (7.1) holds for $ν_\delta$.
*(a) $\mathcal S(ν_\delta)\le2\mathcal S(ν)+CΛ^2ν(\mathbb R^d)$.* We have $\mathcal S(ν_\delta)=\iint\varrho_\delta(z)S_{ν_\delta}(y+z)^2dz\,dν(y)$. Let $|z|\le\delta$. For $t\ge\delta$ the kernel $ut^{-s-1}φ(|u|/t)$ has a gradient $\le Ct^{-s-1}$ and support in $B(0,2t)$, so $|R_tν_\delta(y+z)-R_tν(y)|\le\sup_{|u|\le2\delta}|R_tν(y+u)-R_tν(y)|\le C\delta t^{-s-1}ν(B(y,4t))\le CΛ\delta/t$. For $t<\delta$, $|R_tν_\delta|\le2t^{-s}ν_\delta(B(\cdot,2t))\le CΛ(t/\delta)^{d-s}$. So $S_{ν_\delta}(y+z)^2\le2S_ν(y)^2+CΛ^2$.
*(b)* For $y\in\mathbb R^d$, $|z|\le\delta\le t$ and $k\in\mathcal K_0$, $|Dk|\le1$ gives
$$\Big|t^{-s}\int k(\tfrac{u-y}t)dν(u)-t^{-s}\int k(\tfrac{u-y-z}t)dν_\delta(u)\Big|\le t^{-s}\tfrac{2\delta}tν(B(y,3t))\le CΛ\tfrac\delta t ,$$
so $A_ν(y,t)^2\le2A_{ν_\delta}(y+z,t)^2+CΛ^2\delta^2t^{-2}$. Multiply by $\varrho_\delta(z)$ and integrate:
$$\iint_\delta^\infty A_ν^2\frac{dt}tdν\le2\mathcal A(ν_\delta)+CΛ^2ν(\mathbb R^d)\le C\mathcal S(ν_\delta)+CΛ^2ν(\mathbb R^d)\le C(\mathcal S(ν)+Λ^2ν(\mathbb R^d)).$$
$C$ does not depend on $\delta$. Let $\delta\to0$. **This proves Theorem 1, for all $0<s<d$ and all $N\ge2$.** $\square$

**7.3. Remarks.**
1. *A stronger form.* If $ν$ is finite, has growth $Λ$ for some $Λ<\infty$ and $\mathcal S(ν)<\infty$, then $\mathcal A(ν)<\infty$ by Theorem 1, and (7.1) gives $\mathcal A(ν)\le C\mathcal S(ν)$ with $C=C(s,d,N,φ)$: the term $Λ^2ν(\mathbb R^d)$ is not needed.
2. *Condition (iv) is not used.* Neither the Wolff energy nor the Jones energy (nor $β$-numbers) occur. The proof is by contradiction and compactness; planes occur only as the limits $c\mathcal H^s|_V$, that is, as the measures with $A_ν=0$ on their support. Literature used: the formula (5.1) of Mattila–Preiss (proved above), the differentiation theorem and the density theorem for Radon measures.
3. *Constants.* $C$ comes from a compactness argument and is not explicit.

## 8. Proof of Theorem 2

Notation: [A], [A2], [A3] = `constructor_A.md`, `constructor_A2.md`, `constructor_A3.md` in `targets/square-function-sio-direct/` (audited, see `AUDIT.md` there, Parts 1 and 2). $\mathcal Q=\int S_ν^2dν+Λ^2ν(\mathbb R^d)$; we may assume $\mathcal Q<\infty$.

**8.1. $0<s\le1$.** Theorem 2 is [A], Theorem 2 (inequality (A) of the sheet), with $M=1$ for $s<1$ and $M=M(d)$ for $s=1$. Nothing is to be done.

**8.2. $1<s<d$: averages with cancellation.** Let $t_i=2^{-i}$ and let $\mathcal U_{l,i}(x)$ be the averages of [A2], 4.1, and [A3], Section 2: the supremum of $|(\int t_i^{-s}η(\frac{|x-y|}{t_i})Y_{lm}(\frac{y-x}{|y-x|})dν(y))_m|$ over $η\in C_c^{N}((\frac1{16},16))$, $\|η\|_{C^{N}}\le1$, $\int_0^\infty η(\varrho)\varrho^{s-1}d\varrho=0$; here $N=N(s,d)\ge4$ is the number that is needed in Lemma 7.2 of [A2].
> **Lemma 6.** For all $0<s<d$, $l\ge0$: $\sum_{i\in\mathbb Z}\int\mathcal U_{l,i}^2\,dν\le C(1+l)^{N_1}\mathcal Q$, $N_1=N_1(d,N)$.

*Proof.* Let $(a_m)$ be a unit vector, $Y=\sum_ma_mY_{lm}$ and $k(v)=η(16|v|)Y(\frac v{|v|})$. Then $\operatorname{supp}k\subset B(0,1)\setminus B(0,\frac1{256})$, $\|k\|_N\le C(1+l)^{C}$ and $\int_0^\infty k(\varrho ω)\varrho^{s-1}d\varrho=0$. So $\mathcal U_{l,i}(x)\le C(1+l)^CA_ν(x,16t_i)$, and by Lemma 1(c) $A_ν(x,16t_i)^2\le C\int_{16t_i}^{32t_i}A_ν(x,\tau)^2\frac{d\tau}\tau$. Sum over $i$, integrate, and use Theorem 1 for this $N$. $\square$

This is Lemma 2 of [A3] with $\mathcal Q$ in place of $\mathcal Q_\delta=\int|R^s_\delta ν|^2dν+Λ^2ν(\mathbb R^d)$, for **all** $1<s<d$, and without the restriction $t_i\ge16\delta$.

**8.3. The rest of [A3].** *The only place where [A3], Sections 3, 4 and 5(a), use that the pair $(s,d)$ is positive is Lemma 2 of [A3]* (this is also erratum 3 (G3) of [A3]; I have checked it step by step):
* [A3], Proposition 3 (forms $F_t=t^{-2s}F^{(t)}(\cdot/t)$ at one scale with $\Phi_0(F^{(t)})=\Phi_1(F^{(t)})=0$ for every $t$). Its proof uses Theorem A′ of [A2] ($F^{(t)}=\sum_v((E+s)^2-L_v^2)G_{v,t}$; proved for all $s>1$), Lemma 7.2 of [A2] (no hypothesis on $(s,d)$), growth, and Lemma 2. With Lemma 6 instead: for $t\in[t_j,2t_j)$ $|\iiint F_tdν^3|\le C_A\sum_l(1+l)^{-A}\sum_ie^{-κ'|i-j|}\int\mathcal U_{l,i}^2dν$; take $A=N_1+2$ and sum over $j\in\mathbb Z$:
$$\int_0^\infty\Big|\iiint F_t\,dν^3\Big|\frac{dt}t\le C\mathcal Q .\tag{8.1}$$
* [A3], Proposition 4 (two scales $t$ and $te^{-μ}$ of odd profiles). Steps 2, 3, 4 are identities and hold for $s>1$ (the integrals $\Phi_0,\Phi_1$ converge absolutely). Steps 1, 5 (terms I, II) and 6 use Proposition 3, Step 5 (term III) uses Lemma 2. With (8.1) and Lemma 6 we get, for all odd $n$, $μ\ge0$ and all families of profiles $a_t,b_t$ supported in $[\frac12,2]$ with $\|a_t\|_{C^{M_1}},\|b_t\|_{C^{M_1}}\le1$,
$$\int_0^\infty\big|\mathcal E_{a_t,b_t}(t,te^{-μ})\big|\frac{dt}t\le C(1+n)^{N_*}(1+μ)^2e^{-μ}\,\mathcal Q .\tag{8.2}$$
* [A3], Section 5(a): with $K^{(\delta)}(u)=\int_\delta^\infty K(u)\chi(\frac{|u|}t)\frac{dt}t$, $|T_{K,\delta}ν-T_{K^{(\delta)}}ν|\le CΛ$; the expansion of $K$ in spherical harmonics of odd degree $n$ with coefficients that decay faster than $(1+n)^{-A}$ (here $M=M(M_1,A)$ derivatives of $K$ are needed), (8.2) with $b_t=a_{te^{-μ}}$ and $\int_0^\infty(1+μ)^2e^{-μ}dμ<\infty$ give $\int|T_{K^{(\delta)}}ν|^2dν\le C\mathcal Q$.

So $\int|T_{K,\delta}ν|^2dν\le2\int|T_{K^{(\delta)}}ν|^2dν+CΛ^2ν(\mathbb R^d)\le C\mathcal Q$ for all $1<s<d$, all $\delta>0$ and $K\in\mathcal K(s,M)$, with $M,C$ depending only on $s,d,φ$. **This is Theorem 2.** (Section 5(b) of [A3], the passage from the square function to the Riesz transform, is not needed: Theorem 1 already has $S_ν$ on the right side.) $\square$

## 9. Proof of Corollary 3

Let $\mathcal S_μ$ be bounded on $L^2(μ)$ with norm $\mathcal N$. If $\mathcal N=0$, then $μ=0$ by (a).
(a) *Growth:* $μ(B(x,r))\le C\mathcal Nr^s$. This is [A], Section 2; the proof there is valid for every $s>0$ (only the integer $m$ with $(m/3)^s\ge4$ depends on $s$; `AUDIT.md`, Part 1, first line of the table). It uses that $μ$ has no atoms.
(b) *Testing on cubes:* for a cube $Q$ let $ν=\mathbf 1_Qμ$. $ν$ is finite with growth $Λ=C\mathcal N$ and $\int S_ν^2dν=\int_Q|\mathcal S_μ\mathbf 1_Q|^2dμ\le\mathcal N^2μ(Q)$. By Theorem 2 $\int_Q|T_{K,\delta}(\mathbf 1_Qμ)|^2dμ\le C\mathcal N^2μ(Q)$ for all $\delta>0$, $K\in\mathcal K(s,M)$, $M\ge1$.
(c) *$T1$ theorem.* The measure $\tilde μ=\mathcal N^{-1}μ$ has growth $C$, and $\int_Q|T_{K,\delta}(\mathbf 1_Q\tilde μ)|^2d\tilde μ\le C\tilde μ(Q)$. $K$ is odd, $|K(u)|\le|u|^{-s}$, $|\nabla K(u)|\le|u|^{-s-1}$. By the $T1$ theorem for measures with growth and testing on cubes (X. Tolsa, *Painlevé's problem, analytic capacity and curvature of measures*, 4ECM Stockholm 2004, Theorem 4; for every real $s\in(0,d]$: X. Tolsa, Adv. Math. 164 (2001), Theorem 1.3; F. Nazarov, S. Treil, A. Volberg, Acta Math. 190 (2003)) the operators $f\mapsto T_{K,\delta}(f\tilde μ)$ are bounded on $L^2(\tilde μ)$ with norm at most $C$, uniformly in $\delta$. Since $T_{K,\delta}(fμ)=\mathcal NT_{K,\delta}(f\tilde μ)$ and the norms of $L^2(μ)$ and $L^2(\tilde μ)$ are proportional, the operators $f\mapsto T_{K,\delta}(fμ)$ have norm at most $C\mathcal N$ on $L^2(μ)$. $\square$

*What this means for the question of the source.* (iii)⇒(i), hence (iii)⇒(ii), for all $0<s<d$, without the energies (iv). The proof is not free of compactness (Proposition 5), and planes occur as limit objects.

## 10. What is proved here, what is quoted, what to attack first

*Proved completely in this file:* Theorem 1 (Sections 3–7), for all $0<s<d$ and all $N\ge2$, and the stronger form 7.3(1). Quoted there: the differentiation theorem and the density theorem for Radon measures, the theorems of Arzelà–Ascoli and Tonelli, elementary facts on tempered distributions.
*Theorem 2:* a consequence of Theorem 1 and of audited texts. Quoted without a new proof: [A], Theorem 2 ($0<s\le1$); [A2], Theorem A′ and Lemma 7.2 ($s>1$). Re-derived by me:
* the algebra behind Theorem A′: if $[u,v]=u-v$ and $μ$ commutes with $u,v$, then $(u^2+μ)((v-2)^2+μ)-(v^2+μ)((u-2)^2+μ)=(4μ+1)(u-v)$. With $c=u-v$: $[u,c]=[v,c]=-c$, $u^2v^2-v^2u^2=4cvu-4cv+c$, $-4u^2v+4v^2u=-4cvu-4cu+4c$, $4(u^2-v^2)=4cu+4cv-4c$; the sum is $c$. It applies to $u=-L_x$, $v=L_y$ (and cyclically), since $[L_x,L_y]=L_x+L_y$.
* [A3], Section 4, Steps 2–6: the antisymmetrization, (4.2), the exponents in Step 6, and Step 3 by the change of variables $(X,Y,Z)\mapsto(X+2\varsigma Z+\varsigma^2Y,\,Y,\,Z+\varsigma Y)$, which has determinant 1 and preserves $XY-Z^2$; hence $\Phi_0,\Phi_1$ of $\sum_ma^m(u+\varsigma u')b^m(u')$ do not depend on $\varsigma$, and they vanish at $\varsigma=0$.
* that positivity of $(s,d)$ enters [A3], Sections 3, 4, 5(a), only through its Lemma 2.
*Corollary 3:* quoted: [A], Section 2 (growth) and the $T1$ theorem for measures with growth.

*Points to attack first.*
1. Lemma 3: the claim for **every** $y\in B(p,3r)$, the two cases in the summation (no doubling), and the gain $r^{N-1}$. It is this lemma that allows the same $N$ on both sides of Proposition 5.
2. Proposition 5: the averages $\mathfrak M_ν$ contain the values at $x$ itself; this gives (6.2) and hence the growth of the limit measure at infinity and the bound (6.8), which excludes harmonic polynomials of degree $\ge2$ for $w$. The averages over balls give (iii) of Proposition 4 and the bounds at almost every other point.
3. Step 2 of Section 6 (large deviations, $\varepsilon_\infty>0$) needs only Proposition 4; Steps 3–11 (small deviations) need only that the limit measure is $c_0\mathcal H^s|_V$.
4. (6.5) and Step 7: the mass at a distance $\ge a$ from $V$ is $O(\varepsilon_j^2)$, not only $o(1)$; so $η$ is supported on $V$ and contains no second normal derivatives.
5. Section 7.1: absorption is possible because $\mathcal A(ν_\delta)<\infty$; $C_0$ in Lemma 2 does not depend on $\varepsilon$.

*Where the hypotheses are used.* Growth of $ν$: only in 7.2 and in Theorem 2. $N\ge2$: in Lemma 3 (convergence of $\sum_{q'}2^{-(N-1)q'}$ and $f_q\to f$ in $C^1$). That $s$ is an integer or not plays no role in the plan of the proof: for non-integer $s$ the contradiction comes already in Step 2 of Section 6.
