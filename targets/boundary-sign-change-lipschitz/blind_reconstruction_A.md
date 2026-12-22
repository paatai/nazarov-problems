Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): large sets of boundary points near which a harmonic function changes sign (N099)

Work started 22 December 2026, 04:01 PT. From this repository only `blind_statements_A.md` (md5 2559ddee7d9a246b6f5fe70bbc8f3df6) was read. No hints were opened.

## 1. Verdicts

| Claim | Verdict | Remarks |
|---|---|---|
| Theorem 1: $\dim_H\mathcal Z(h)\ge d-2+c\tau^2$ for some $f$ with $\operatorname{Lip}f\le\tau$ | **VALID** | complete proof, Sections 2-7; $c,\tau_0$ are absolute constants |
| Theorem 2: $f\in C^1$ with modulus $\omega$, $\int_0^1\omega^2\frac{dr}r=\infty$, $\mathcal Z(h)$ not $\sigma$-finite for $\mathcal H^{d-2}$ | **VALID** | same construction with heights $\tau_k\approx\omega(\rho_k)$ on a suitable set of scales |

Lemma A and Lemma B of the statements file are not needed.

*Idea.* It is enough to treat $d=3$. We begin with $h_0=x_1z$ in $\{z>0\}$; it changes sign at the line $\Gamma_0=\{x_1=0\}$ of the boundary. At step $k$ the boundary is flat near a curve $\Gamma_k$ at scale $\rho_k=\rho_0K^{-k}$, and $h_k\approx A\,(n\cdot(x-p))\,z$ near each $p\in\Gamma_k$. We put small bumps of width $\rho_k$ and height $\tau_k\rho_k$ on the boundary, at distance about $2\rho_k$ from $\Gamma_k$, on the side where $h_k>0$, at points with distance $\Lambda\rho_k$ from each other. The new function is $h_{k+1}=h_k-w_k$ with $0\le w_k\approx\tau_kA\rho_kz$ near $\Gamma_k$, so the curve moves by an amount $\psi_k\approx\tau_k\rho_k$ in the direction of its normal, more in front of the bumps and less between them. This makes it longer by the factor $1+c\tau_k^2$ at every place. The bumps of different steps have disjoint supports, so $|\nabla f|\lesssim\sup\tau_k$. The mass distribution principle on the limit curve gives both theorems.

## 2. Preliminaries

**2.1 Reduction to $d=3$.** Points of $\mathbb R^3$ are written $y=(x,z)$, $x\in\mathbb R^2$, $z\in\mathbb R$. $B_2(p,r)$ is a disc in $\mathbb R^2$, $B^+(p,r)=\{(x,z):z>0,\ |x-p|^2+z^2<r^2\}$ for $p\in\mathbb R^2$, and $N(\Gamma,r)=\{x\in\mathbb R^2:\operatorname{dist}(x,\Gamma)<r\}$. We shall prove:

> **Proposition 2.1.** There are absolute constants $K>1$, $\rho_0\in(0,1)$, $\tau_*,c_\Lambda\in(0,1)$ and $C_B,C_\mu$ with the following property. Let $\rho_k=\rho_0K^{-k}$ and let $(\tau_k)_{k\ge0}$ be numbers in $[0,\tau_*]$ such that
> $$\tau_k>0\ \Longrightarrow\ \tau_j\le K^{(k-j)/4}\tau_k\quad(0\le j<k).\tag{2.1}$$
> Then there are $C^\infty$ functions $\varphi_k\ge0$ on $\mathbb R^2$, a function $h$ and a compact set $\Gamma_*\subset B_2(0,\frac18)$ with a Borel probability measure $\mu$ on $\Gamma_*$ such that
> - (i) the sets $\{\varphi_k\ne0\}$ are pairwise disjoint, $\varphi_k\le\tau_k\rho_k$, $|\nabla\varphi_k|\le C_B\tau_k$, $|\nabla^2\varphi_k|\le C_B\tau_k/\rho_k$;
> - (ii) with $f=\sum_k\varphi_k$ and $D=\{z>f(x)\}$: $h\in C(\overline D)$ is harmonic in $D$, $h=0$ on $\partial D$, $h\not\equiv0$; $f=0$ on $\Gamma_*$;
> - (iii) for every $x\in\Gamma_*$ and $r>0$ there is a segment in $D\cap B((x,0),r)$, parallel to $\{z=0\}$, on which $h$ takes positive and negative values;
> - (iv) $\mu(B_2(x,r))\le C_\mu M_k\,r$ for $x\in\mathbb R^2$ and $\rho_{k+1}\le r<\rho_k$, $k\ge0$, where $M_k=\prod_{j<k}(1+c_\Lambda\tau_j^2)^{-1}$.

The theorems follow from Proposition 2.1 in Section 7. (For $d>3$ we use $f(y')=f(y_1,y_2)$, $h(y)=h(y_1,y_2,y_d)$.)

**2.2 Constants.** $C\ge1$ and $c>0$ denote absolute constants that may change from line to line. Three constants are fixed in this order: $\Lambda\ge40$ is a large absolute constant; $K$ is large, depending on $\Lambda$ only; $\tau_*$ is small, depending on $K$ only. *$C$ and $c$ never depend on $\Lambda,K,\tau_*$ or on $k$.* We put $\rho_0=1/(200\Lambda)$.

**2.3 Maximum principle.** *Lemma 2.2. Let $D\subset\{z>0\}$ be open, let $u$ be harmonic in $D$ and bounded above, and $\limsup_{y\to\zeta}u(y)\le0$ for all $\zeta\in\partial D$. Then $u\le0$.* *Proof.* Let $q$ be the Poisson integral in $\{z>-1\}$ of $(1+|x|)^{1/2}$. It is positive, harmonic in $\{z>-1\}$, and $q(y)\ge c|y|^{1/2}$ for $z\ge0$, because the Poisson kernel at $y$ has mass $\ge c$ on $\{|x'|\ge\frac14|y|\}$. For $\epsilon>0$ the function $u-\epsilon q$ has $\limsup\le0$ at $\partial D$ and tends to $-\infty$ at infinity, so $u\le\epsilon q$. Let $\epsilon\to0$. $\square$

For a disc $E=B_2(q,s)$ let $\omega_E$ be the Poisson integral of $\mathbf 1_E$ in $\{z>0\}$:
$$\omega_E(x,z)=\frac1{2\pi}\int_E\frac{z\,dx'}{(|x-x'|^2+z^2)^{3/2}} .$$
We use: (a) if $B_2(x,s')\subset E$, then $\omega_E(x,z)\ge1-\frac z{\sqrt{z^2+s'^2}}\ge\frac12$ for $0<z\le\frac{s'}2$; (b) if $|y-(q,0)|\ge2s$, then $\omega_E(y)\le4s^2z/|y-(q,0)|^3$, because $|y-(x',0)|\ge\frac12|y-(q,0)|$ for $x'\in E$; (c) for disjoint discs $\sum\omega_{E_i}\le1$.

If $D=\{z>F(x)\}$ with $F\ge0$ smooth, with bounded derivatives, and $b\ge0$ is a bounded continuous function on $\partial D$, then there is exactly one bounded $w\in C(\overline D)$ that is harmonic in $D$ with $w=b$ on $\partial D$, and $0\le w\le\sup b$ (exhaustion of $D$ by bounded domains, local barriers, Lemma 2.2).

**2.4 Odd reflection.** If $u$ is harmonic in $B^+(p,r)$, continuous up to $\{z=0\}$ and $u=0$ there, then the odd extension of $u$ in $z$ is harmonic in the ball $B((p,0),r)$. Interior estimates for derivatives are applied to this extension.

## 3. The induction hypothesis and its consequences

The numbers $\eta_k$ are defined by $\eta_0=0$, $\eta_{k+1}=C_6\big(\frac{\eta_k}K+\tau_k\big)$, where $C_6$ is an absolute constant that is found in 4.5. If $K\ge4C_6^2$, then
$$\eta_k\le C_6\sum_{j<k}K^{-(k-1-j)/2}\tau_j\le2C_6\tau_* .\tag{3.1}$$
So $\eta_k$ and $\tau_k$ are as small as we like if $\tau_*$ is small; this is used without further mention.

**(H$_k$)** $f_k\ge0$ is a $C^\infty$ function on $\mathbb R^2$ with bounded derivatives, $D_k=\{z>f_k(x)\}$, $h_k\in C(\overline{D_k})$ is harmonic in $D_k$ and $h_k=0$ on $\partial D_k$. $\Gamma_k\subset\mathbb R^2$ is a closed set, a smooth embedded curve homeomorphic to $\mathbb R$, with length measure $\lambda_k$, such that:
- (H1) $f_k=0$ in $U_k:=N(\Gamma_k,\frac12K\rho_k)$. So $g_k(x):=\partial_zh_k(x,0)$ is defined and real analytic for $x\in U_k$.
- (H2) $\Gamma_k=\{x\in U_k:g_k(x)=0\}$, and $a_k(p):=\nabla g_k(p)\ne0$ for $p\in\Gamma_k$. Let $A_k(p)=|a_k(p)|$ and $n_k(p)=a_k(p)/A_k(p)$.
- (H3) For $p\in\Gamma_k$ and $y=(x,z)\in B^+(p,\frac12K\rho_k)$: $\big|h_k(y)-(a_k(p)\cdot(x-p))\,z\big|\le\eta_kA_k(p)(K\rho_k)^2$.
- (H4) For $0\le j\le k$ there is a homeomorphism $\pi_{k,j}:\Gamma_k\to\Gamma_j$ ($\pi_{k,k}=\mathrm{id}$, $\pi_{k,j}=\pi_{i,j}\circ\pi_{k,i}$ for $j\le i\le k$) with
$$|\pi_{k,j}(p)-p|\le\frac{\rho_j}{100},\qquad1.1^{-(k-j)}\le\frac{A_k(p)}{A_j(\pi_{k,j}(p))}\le1.1^{k-j},\qquad1.1^{-(k-j)}\lambda_j(E)\le\lambda_k(\pi_{k,j}^{-1}(E))\le1.1^{k-j}\lambda_j(E).$$

*Start.* $f_0=0$, $h_0=x_1z$, $\Gamma_0=\{x_1=0\}$, $g_0=x_1$, $a_0=(1,0)$, $A_0\equiv1$. (H$_0$) is true with $\eta_0=0$.

**3.1 Local form.** Assume (H$_k$), let $p\in\Gamma_k$, $a=a_k(p)$, $A=A_k(p)$, and $\mathcal E(y)=h_k(y)-(a\cdot(x-p))z$. $\mathcal E$ is harmonic in $B((p,0),\frac12K\rho_k)$ and odd in $z$. At $(p,0)$ it vanishes together with its derivatives of order $1$ and $2$: $\partial_z\mathcal E=g_k(p)=0$, $\partial_z\nabla_x\mathcal E=\nabla g_k(p)-a=0$, and all other derivatives of order $\le2$ vanish because $\mathcal E$ is odd in $z$. By (H3) and interior estimates, for $|y-(p,0)|\le\frac25K\rho_k$
$$|\nabla^i\mathcal E(y)|\le C\eta_kA\,\frac{|y-(p,0)|^{3-i}}{K\rho_k}\qquad(i=0,1,2,3).\tag{3.2}$$
So for $|x-p|\le\frac25K\rho_k$
$$|g_k(x)-a\cdot(x-p)|\le C\eta_kA\frac{|x-p|^2}{K\rho_k},\quad|\nabla g_k(x)-a|\le C\eta_kA\frac{|x-p|}{K\rho_k},\quad|\nabla^2g_k(x)|\le\frac{C\eta_kA}{K\rho_k}.\tag{3.3}$$
Consequences ($\eta_k$ small):
- (L1) $\Gamma_k\cap B_2(p,\frac14K\rho_k)$ is one arc; it is a graph over an interval of the line $p+a^\perp$ with slope at most $C\eta_k$, and its curvature is at most $C\eta_k/(K\rho_k)$. For two points of this arc, the length of the arc between them is at most $1.1$ times their distance. The arc has length at most $K\rho_k$.
- (L2) If $q\in\Gamma_k$, $|q-p|\le\frac14K\rho_k$, then $\frac1{1.1}\le A_k(q)/A_k(p)\le1.1$.
- (L3) The map $(p,t)\mapsto p+t\,n_k(p)$ is a diffeomorphism of $\Gamma_k\times(-\rho_k,\rho_k)$ onto $N(\Gamma_k,\rho_k)$ (if $K$ is large). *Proof.* A point $x\in N(\Gamma_k,\rho_k)$ has a nearest point $p$ on the closed set $\Gamma_k$, and $x-p$ is orthogonal to $\Gamma_k$. If $x=p+tn_k(p)=q+t'n_k(q)$ with $|t|,|t'|<\rho_k$, then $|p-q|<2\rho_k$, and by (L1) both points lie on an arc with curvature much smaller than $1/\rho_k$ and small slope; so $p=q$. The differential is invertible since the curvature is smaller than $1/\rho_k$.

**3.2 A sum over points of $\Gamma_k$.** Let $\gamma_k:\mathbb R\to\Gamma_k$ be a parametrization by arc length and
$$p_i=\gamma_k(i\Lambda\rho_k),\qquad i\in\mathbb Z .$$
(By (H4) $\Gamma_k$ has infinite length in both directions.) By (L1) $|p_i-p_j|\ge0.9\,\Lambda\rho_k$ for $i\ne j$ if $K\ge4\Lambda$.

*Lemma 3.1. For $p\in\Gamma_k$ at most one index $i$ satisfies $|p_i-p|<\frac15\Lambda\rho_k$, and*
$$S_k(p):=\sum_{i:\,|p_i-p|\ge\frac15\Lambda\rho_k}\frac{A_k(p_i)}{A_k(p)}\Big(\frac{\rho_k}{|p_i-p|}\Big)^3\le C\Big(\frac1{\Lambda^3}+\frac1K\Big).$$

*Proof.* The first statement is clear. Let $R_j=\frac1{16}K\rho_j$, $K\ge16\Lambda$.

(1) $|p_i-p|<R_k$. By (L1), (L2) $A_k(p_i)\le1.1A_k(p)$ and $|p_i-p|\ge\frac1{1.1}|i\Lambda\rho_k-s|$, where $p=\gamma_k(s)$. These terms give at most $C\Lambda^{-3}$.

(2) $R_{j+1}\le|p_i-p|<R_j$, $0\le j<k$. The arcs of length $\Lambda\rho_k$ of $\Gamma_k$ with midpoints $p_i$ are disjoint and contained in $B_2(p,2R_j)$. By (H4) $\pi_{k,j}$ maps $\Gamma_k\cap B_2(p,2R_j)$ into $\Gamma_j\cap B_2(\pi_{k,j}(p),\frac14K\rho_j)$, which has length at most $K\rho_j$ by (L1). So the number of these $i$ is at most $1.1^{k-j}K\rho_j/(\Lambda\rho_k)$. By (H4) and (L2) for $\Gamma_j$, $A_k(p_i)\le1.1^{2(k-j)+1}A_k(p)$. Finally $\rho_k/R_{j+1}=16\rho_k/\rho_j$. The sum of these terms is at most
$$C\,1.1^{3(k-j)}\,\frac{K\rho_j}{\rho_k}\Big(\frac{\rho_k}{\rho_j}\Big)^3=CK\big(1.1^3K^{-2}\big)^{k-j},$$
and the sum over $j<k$ is at most $C/K$.

(3) $2^mR_0\le|p_i-p|<2^{m+1}R_0$, $m\ge0$. $\Gamma_0$ is a line and $A_0\equiv1$. As in (2) the number of these $i$ is at most $C\,1.1^k\,2^mR_0/\rho_k$, and $A_k(p_i)\le1.1^{2k}A_k(p)$. The sum over $m$ is at most $C\,1.1^{3k}(\rho_k/R_0)^2\le C\,1.1^{3k}K^{-2k-2}\le C/K$. $\square$

<!--NEXT-->
