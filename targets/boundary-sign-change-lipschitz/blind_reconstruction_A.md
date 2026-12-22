Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): large sets of boundary points near which a harmonic function changes sign (N099)

Work started 22 December 2026, 04:01 PT. From this repository only `blind_statements_A.md` (md5 2559ddee7d9a246b6f5fe70bbc8f3df6) was read. The complete proofs (Sections 1-7) were on file at 04:13 PT. No hints were opened or needed. The literature search (Section 10) began at 04:17 PT; later changes in Sections 1-7 are small clarifications. No search result came from a copy of this repository. A status listing shown to me at the start of the session contained names of files in other `boundary-*` folders (names only); I opened none of them.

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
- (L1) $\Gamma_k\cap B_2(p,\frac14K\rho_k)$ is one arc; it is a graph over an interval of the line $p+a^\perp$ with slope at most $C\eta_k$, and its curvature is at most $C\eta_k/(K\rho_k)$. (By (3.3) $g_k$ is strictly increasing in the direction $n_k(p)$, and it vanishes exactly on a graph $t=u(s)$, $|u|\le C\eta_ks^2/(K\rho_k)$, $|u'|\le C\eta_k$, where $s,t$ are the coordinates in the directions $a^\perp$, $a$; $s^2+u(s)^2$ is increasing in $|s|$.) For two points of this arc, the length of the arc between them is at most $1.1$ times their distance. The arc has length at most $K\rho_k$.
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

## 4. The step from $k$ to $k+1$

Assume (H$_k$). *If $\tau_k=0$*, put $\varphi_k=0$, $f_{k+1}=f_k$, $h_{k+1}=h_k$, $\Gamma_{k+1}=\Gamma_k$, $\psi_k=0$; then (H$_{k+1}$) holds, see 4.5 with $w_k=0$. *Let now $\tau_k>0$.*

**4.1 The bumps.** Fix $B\in C_c^\infty(B_2(0,\frac12))$, $0\le B\le1$, $B=1$ on $B_2(0,\frac14)$. With the points $p_i$ of 3.2 let
$$q_i=p_i+2\rho_kn_k(p_i),\qquad\varphi_k(x)=\tau_k\rho_k\sum_{i\in\mathbb Z}B\Big(\frac{x-q_i}{\rho_k}\Big),\qquad f_{k+1}=f_k+\varphi_k .$$
The discs $B_2(q_i,\frac35\rho_k)$ are disjoint. Since $\Gamma_k$ is very close to its tangent $p_i+n_k(p_i)^\perp$ in $B_2(p_i,10\rho_k)$ by (3.3), they lie in $N(\Gamma_k,2.7\rho_k)$ and have distance at least $1.3\rho_k$ from $\Gamma_k$, and $|p-q_i|\ge1.95\rho_k$ for all $p\in\Gamma_k$. In particular they lie in $U_k$, where $f_k=0$. If $|x-q_i|\le\frac35\rho_k$ and $0<z\le\frac1{10}\rho_k$, then
$$A_k(p_i)\rho_kz\le h_k(x,z)\le3A_k(p_i)\rho_kz .\tag{4.1}$$
Indeed $a_k(p_i)\cdot(x-p_i)\in A_k(p_i)[1.4\rho_k,2.6\rho_k]$, and by (3.2) $|\mathcal E(x,z)|\le z\sup|\partial_z\mathcal E|\le C\eta_kA_k(p_i)\rho_kz/K$.

**4.2 The new function.** $D_{k+1}=\{z>f_{k+1}\}\subset D_k$. Let $w_k$ be the bounded solution of the Dirichlet problem in $D_{k+1}$ with boundary values $h_k|_{\partial D_{k+1}}$, and $h_{k+1}=h_k-w_k$. The boundary values are $0$ outside the bumps, and on the $i$-th bump they are positive and at most $3A_k(p_i)\tau_k\rho_k^2$ by (4.1). $A_k\le1.1^k$ by (H4) with $j=0$. So
$$0\le w_k\le3\cdot1.1^k\,\tau_k\rho_k^2\quad\text{in }D_{k+1},\tag{4.2}$$
and $h_{k+1}\in C(\overline{D_{k+1}})$ is harmonic in $D_{k+1}$ and $0$ on $\partial D_{k+1}$.

**4.3 Estimates of $w_k$ near $\Gamma_k$.** Let $\omega_i=\omega_{B_2(q_i,\frac35\rho_k)}$. On the $i$-th bump ($|x-q_i|\le\frac12\rho_k$, $0<z\le\tau_k\rho_k$) $\omega_i\ge\frac12$ by (a) in 2.3. By Lemma 2.2
$$w_k\le6\,\tau_k\rho_k^2\sum_iA_k(p_i)\,\omega_i\qquad\text{in }D_{k+1}.\tag{4.3}$$
Let $p\in\Gamma_k$, $A=A_k(p)$, $y=(x,z)$, $z>0$, $|y-(p,0)|\le0.7\rho_k$. Then $|y-(q_i,0)|\ge1.25\rho_k$ for all $i$, so $\omega_i(y)\le C\rho_k^2z/|y-(q_i,0)|^3$ by (b), and $|y-(q_i,0)|\ge\frac12|p_i-p|$ if $|p_i-p|\ge\frac15\Lambda\rho_k$ ($\Lambda\ge40$). By Lemma 3.1 (the exceptional index gives at most $CA\rho_k^{-1}z$)
$$0\le w_k(y)\le C\tau_kA\rho_kz,\tag{4.4}$$
$$0\le w_k(y)\le C\big(\Lambda^{-3}+K^{-1}\big)\tau_kA\rho_kz\qquad\text{if }|p_i-p|\ge\tfrac15\Lambda\rho_k\text{ for all }i.\tag{4.5}$$
$D_{k+1}$ coincides with $\{z>0\}$ in $B((p,0),1.3\rho_k)$. So $w_k$ has an odd harmonic extension to $B((p,0),0.7\rho_k)$, and by interior estimates in $B((p,0),0.6\rho_k)$
$$|w_k|\le C\tau_kA\rho_k^2,\quad|\nabla w_k|\le C\tau_kA\rho_k,\quad|\nabla^2w_k|\le C\tau_kA.\tag{4.6}$$

**4.4 The new curve.** For $x\in N(\Gamma_k,0.6\rho_k)$ we have $f_{k+1}(x)=0$ and $g_{k+1}(x):=\partial_zh_{k+1}(x,0)=g_k(x)-\partial_zw_k(x,0)$. Fix $p\in\Gamma_k$, $n=n_k(p)$, $A=A_k(p)$, and let $G(t)=g_{k+1}(p+tn)$, $|t|<0.6\rho_k$. By (3.3) and (4.6) $G'(t)\ge\frac12A$. By (4.4) $-C\tau_kA\rho_k\le G(0)\le0$. So $G$ has exactly one zero $t=\psi_k(p)$, and
$$0\le\psi_k(p)\le C\tau_k\rho_k .\tag{4.7}$$
By (L3)
$$\Gamma_{k+1}:=\{p+\psi_k(p)n_k(p):p\in\Gamma_k\}=\{x\in N(\Gamma_k,0.6\rho_k):g_{k+1}(x)=0\}.\tag{4.8}$$
$\nabla g_{k+1}\ne0$ on this set, so $\Gamma_{k+1}$ is a smooth curve; it is closed and homeomorphic to $\Gamma_k$. Let $\pi_k(p+\psi_k(p)n_k(p))=p$, $\pi_{k+1,j}=\pi_{k,j}\circ\pi_k$.

*Derivative of $\psi_k$.* Let $s$ be the arc length on $\Gamma_k$, $\mathbf t=\gamma_k'$, $n'=-\kappa\mathbf t$. By (L1) and (4.7)
$$|\kappa\psi_k|\le C\eta_k\tau_k/K.\tag{4.9}$$
Differentiating $g_{k+1}(\gamma_k(s)+\psi_k(s)n(s))=0$ we get $\psi_k'=-(1-\kappa\psi_k)\,\dfrac{\mathbf t\cdot\nabla g_{k+1}}{n\cdot\nabla g_{k+1}}$ at the point $\gamma_k+\psi_kn$. Here $n\cdot\nabla g_{k+1}\ge\frac12A$; $\mathbf t\cdot\nabla g_k=0$ on $\Gamma_k$, so $|\mathbf t\cdot\nabla g_k|\le\psi_k\sup|\nabla^2g_k|\le C\eta_k\tau_kA/K$ at $\gamma_k+\psi_kn$; and $|\nabla_x\partial_zw_k|\le C\tau_kA$. Hence
$$|\psi_k'|\le C\tau_k .\tag{4.10}$$

**4.5 Proof of (H$_{k+1}$).** Recall $\frac12K\rho_{k+1}=\frac12\rho_k$.

(H1), (H2): by (4.7) $U_{k+1}=N(\Gamma_{k+1},\frac12\rho_k)\subset N(\Gamma_k,0.6\rho_k)$. There $f_{k+1}=0$, and by (4.8) the zero set of $g_{k+1}$ in $U_{k+1}$ is $\Gamma_{k+1}$.

(H3): let $p'=p+\psi_k(p)n_k(p)$, $a=a_k(p)$, $A=|a|$. In $B((p,0),0.6\rho_k)\supset B((p',0),\frac12\rho_k)$ we have $h_{k+1}-(a\cdot(x-p))z=\mathcal E-w_k$. By (3.2) and (4.6)
$$|\mathcal E-w_k|\le C\big(\tfrac{\eta_k}K+\tau_k\big)A\rho_k^2,\qquad|\nabla^2(\mathcal E-w_k)|\le C\big(\tfrac{\eta_k}K+\tau_k\big)A .$$
So $|a_{k+1}(p')-a|=|\nabla_x\partial_z(\mathcal E-w_k)(p',0)|\le C(\frac{\eta_k}K+\tau_k)A$, in particular $\frac1{1.1}\le A_{k+1}(p')/A\le1.1$. Since $|a\cdot(p'-p)|=A\psi_k(p)\le C\tau_kA\rho_k$,
$$\big|h_{k+1}-(a_{k+1}(p')\cdot(x-p'))z\big|\le|\mathcal E-w_k|+\big|a\cdot(x-p)-a_{k+1}(p')\cdot(x-p')\big|z\le C_6\big(\tfrac{\eta_k}K+\tau_k\big)A_{k+1}(p')\rho_k^2$$
in $B^+(p',\frac12\rho_k)$ with an absolute constant $C_6$. Because of $\rho_k=K\rho_{k+1}$ this is (H3) for $k+1$ with $\eta_{k+1}=C_6(\frac{\eta_k}K+\tau_k)$.

(H4): by (4.7) $|\pi_{k+1,j}(p')-p'|\le\sum_{i=j}^kC\tau_i\rho_i\le2C\tau_*\rho_j\le\rho_j/100$. The ratios of $A$ were just estimated. In the coordinates of (L3) the derivative of $s\mapsto\gamma_k+\psi_kn$ is $(1-\kappa\psi_k)\mathbf t+\psi_k'n$, so for Borel sets $E\subset\Gamma_k$
$$\lambda_{k+1}(\pi_k^{-1}(E))=\int_E\sqrt{(1-\kappa\psi_k)^2+\psi_k'^2}\;d\lambda_k ,\tag{4.11}$$
which lies between $\frac1{1.1}\lambda_k(E)$ and $1.1\lambda_k(E)$ by (4.9), (4.10). Together with (H4) for $k$ this gives (H4) for $k+1$. $\square$

So by induction (H$_k$) holds for all $k\ge0$, if $\Lambda\ge40$, $K\ge K_1(\Lambda)$, $\tau_*\le\tau_1(K)$.

## 5. The gain of length

*Lemma 5.1. There are absolute constants $\Lambda\ge40$ and $c_\Lambda>0$ such that for $K\ge K_2(\Lambda)$ and $\tau_*\le\tau_2(K)$ the following holds. If $\tau_k>0$ and $I\subset\Gamma_k$ is an arc with $\lambda_k(I)\ge3\Lambda\rho_k$, then $\lambda_{k+1}(\pi_k^{-1}(I))\ge(1+c_\Lambda\tau_k^2)\,\lambda_k(I)$.*

*Proof.* Write $\rho=\rho_k$, $\tau=\tau_k$, $\psi=\psi_k$.

*Step 1: $\psi(p_i)\ge c_8\tau\rho$ for all $i$, with an absolute constant $c_8>0$.* Let $A=A_k(p_i)$ and let $v$ be the harmonic function in the half ball $B^+(p_i,5\rho)$ with boundary values $1$ on the disc $B_2(q_i,\frac18\rho)\times\{0\}$ and $0$ on the rest of the boundary. By scaling and rotation, $v(y)=v_0(\frac{y-(p_i,0)}\rho)$ with one fixed function $v_0$. So $\partial_zv(p_i,0)=c_v/\rho$ with an absolute constant $c_v>0$ (Hopf's lemma). Moreover $0\le v\le1$, and $v\le\omega_{B_2(q_i,\rho/8)}$, so $v(x,z)\le4z/\rho$ if $|x-q_i|\ge\frac14\rho$. The other bumps of step $k$ have distance larger than $5\rho$ from $p_i$, and $f_k=0$ on $B_2(p_i,5\rho)$. We claim
$$w_k\ge A\tau\rho^2\,v\qquad\text{in }D_{k+1}\cap B((p_i,0),5\rho).\tag{5.1}$$
We check this on the boundary. On the sphere and on the flat part of $\partial D_{k+1}$ we have $v=0\le w_k$. On the bump $w_k=h_k(x,\varphi_k(x))\ge A\rho\varphi_k(x)$ by (4.1). If $|x-q_i|\le\frac14\rho$, then $\varphi_k(x)=\tau\rho$ and $w_k\ge A\tau\rho^2\ge A\tau\rho^2v$. If $\frac14\rho\le|x-q_i|\le\frac12\rho$, then $A\tau\rho^2v\le4A\tau\rho\,\varphi_k(x)\le A\rho\varphi_k(x)\le w_k$. This proves (5.1), and therefore $\partial_zw_k(p_i,0)\ge c_vA\tau\rho$. By (4.6), (4.7) $\partial_zw_k(p_i+\psi n,0)\ge c_vA\tau\rho-C\tau A\cdot\tau\rho\ge\frac12c_vA\tau\rho$. At this point $g_k=\partial_zw_k$, and $g_k(p_i+\psi n)\le1.1A\psi$ by (3.3). So $\psi(p_i)\ge\frac{c_v}{2.2}\tau\rho=:c_8\tau\rho$.

*Step 2: $\psi(m_i)\le\frac12c_8\tau\rho$ for $m_i=\gamma_k((i+\frac12)\Lambda\rho)$.* By (L1) $|m_i-p_j|\ge\frac15\Lambda\rho$ for all $j$. By (4.5) and interior estimates $\partial_zw_k(x,0)\le C(\Lambda^{-3}+K^{-1})\tau A_k(m_i)\rho$ for $|x-m_i|\le0.6\rho$. At $x=m_i+\psi n$ the left side is $g_k(x)\ge\frac12A_k(m_i)\psi$. So $\psi(m_i)\le2C(\Lambda^{-3}+K^{-1})\tau\rho$. We choose $\Lambda$ and then $K$ so large that this is at most $\frac12c_8\tau\rho$. *Here $\Lambda$ is fixed.*

*Step 3.* Let $\ell=\lambda_k(I)\ge3\Lambda\rho$. The arc $I$ contains at least $\frac\ell{\Lambda\rho}-\frac32\ge\frac\ell{2\Lambda\rho}$ of the arcs $[p_i,m_i]$. On each of them $\int\psi'^2ds\ge(\frac12c_8\tau\rho)^2/(\frac12\Lambda\rho)=\frac{c_8^2}{2\Lambda}\tau^2\rho$ by Steps 1, 2 and the Cauchy-Schwarz inequality. So $\int_I\psi'^2ds\ge\frac{c_8^2}{4\Lambda^2}\tau^2\ell$. For $u>0$ and $u+\sqrt{u^2+v^2}\le3$ we have $\sqrt{u^2+v^2}\ge u+\frac13v^2$. By (4.11), (4.9)
$$\lambda_{k+1}(\pi_k^{-1}(I))\ge\ell-\frac{C\eta_k\tau_k}K\,\ell+\frac{c_8^2}{12\Lambda^2}\tau_k^2\,\ell .$$
By (3.1) and (2.1), for $\tau_k>0$ (put $i=k-j$)
$$\eta_k\le C_6\sum_{i\ge1}K^{-(i-1)/2}K^{i/4}\tau_k=C_6K^{1/2}\sum_{i\ge1}K^{-i/4}\,\tau_k\le2C_6K^{1/4}\tau_k .\tag{5.2}$$
So the second term is at most $CK^{-3/4}\tau_k^2\ell$, which is at most half of the third one if $K\ge K_2(\Lambda)$. Put $c_\Lambda=\frac{c_8^2}{24\Lambda^2}$. $\square$

*Now $K$ is fixed, and then $\tau_*$.*

## 6. Proof of Proposition 2.1

**6.1 The limit domain and function.** (i) By 4.1 $\{\varphi_k\ne0\}\subset U_k$, where $f_k=\sum_{j<k}\varphi_j=0$; so $\varphi_j=0$ there for $j<k$, and the sets $\{\varphi_k\ne0\}$ are pairwise disjoint. The bounds for $\varphi_k$ are clear, since the discs $B_2(q_i,\frac12\rho_k)$ are disjoint.

(ii) $f=\sum\varphi_k$ is continuous, $D=\{z>f\}\subset D_k$ for all $k$. On $\overline D$ we have $h_k-h_{k+1}=w_k$ and $0\le w_k\le3\cdot1.1^k\rho_k^2$ by (4.2). So $h_k\to h$ uniformly on $\overline D$, $h\in C(\overline D)$, and $h$ is harmonic in $D$. Let $x\in\mathbb R^2$. At most one $\varphi_j(x)$ is not $0$, so for some $k$ we have $f(x)=f_j(x)$ for all $j\ge k$, hence $h_j(x,f(x))=0$ for $j\ge k$ and $h(x,f(x))=0$.

*The limit curve.* Let $P_k=\pi_{k,0}^{-1}:\Gamma_0\to\Gamma_k$. By (4.7) $|P_{k+1}-P_k|\le C\tau_*\rho_k$, so $P_k$ converges uniformly to a continuous map $P$ and $|P-P_k|\le\rho_k/100$. Let
$$I_*=\{0\}\times[0,3\Lambda\rho_0)\subset\Gamma_0,\qquad\Gamma_*=P(\overline{I_*}).$$
As $3\Lambda\rho_0=\frac3{200}$, $\Gamma_*$ is a compact subset of $B_2(0,\frac18)$. If $x=P(s)$, then $\operatorname{dist}(x,\Gamma_k)\le\rho_k/100$, so $\varphi_k(x)=0$ for all $k$ and $f(x)=0$.

(iii) Let $x=P(s)\in\Gamma_*$, $k\ge0$, $p=P_k(s)$, $n=n_k(p)$, $A=A_k(p)$ and $y^\pm=(p\pm0.3\rho_kn,\,0.3\rho_k)$. *The segment $[y^-,y^+]$ lies in $D\cap B((x,0),\rho_k)$.* Its points have horizontal distance at most $0.3\rho_k$ from $\Gamma_k$, so $f_k$ and $\varphi_k$ vanish below it, and $\varphi_j\le\tau_j\rho_j<0.3\rho_k$ for $j>k$. *$h(y^-)<0$:* by (3.2) $h(y^-)\le h_k(y^-)\le-0.09A\rho_k^2+C\eta_kA\rho_k^2/K<0$. *$h(y^+)>0$:* we have $h_k(y^+)\ge0.09A\rho_k^2-C\eta_kA\rho_k^2/K$ and $h=h_k-\sum_{j\ge k}w_j$. It remains to show
$$\sum_{j\ge k}w_j(y^+)\le C\tau_*A\rho_k^2 .\tag{6.1}$$
Let $p_i$ be the points of 3.2 for $\Gamma_k$, $\tilde\omega_i=\omega_{B_2(p_i,2\Lambda\rho_k)}$, $W=\sum_iA_k(p_i)\tilde\omega_i$. This series converges to a bounded function, since every point of $\mathbb R^2$ lies in at most $10$ of the discs. *For $j\ge k$: $w_j\le7\cdot1.1^{j-k}\tau_j\rho_j^2\,W$ in $D_{j+1}$.* By Lemma 2.2 we have to compare the boundary values on a bump of step $j$. It belongs to some $p'\in\Gamma_j$ (one of the points called $p_i$ in 4.1 for the step $j$), and there $w_j\le3A_j(p')\tau_j\rho_j^2$. Let $p''=\pi_{j,k}(p')\in\Gamma_k$ and choose $i$ with $|p''-p_i|\le\frac12\Lambda\rho_k$. By (H4) and (L2) $A_j(p')\le1.1^{j-k}A_k(p'')\le1.1^{j-k+1}A_k(p_i)$. The points $(x,z)$ of the bump satisfy $|x-p_i|\le2.6\rho_j+\frac{\rho_k}{100}+\frac12\Lambda\rho_k\le\Lambda\rho_k$ and $z\le\tau_j\rho_j\le\frac12\Lambda\rho_k$, so $\tilde\omega_i\ge\frac12$ there. This gives the claim. *$W(y^+)\le CA$:* the indices with $|p_i-p|<4\Lambda\rho_k+2\rho_k$ are at most $C$ many (by (L1)), and for them $A_k(p_i)\le1.1A$, $\tilde\omega_i\le1$. For the other ones $\tilde\omega_i(y^+)\le C\Lambda^2\rho_k^3/|p_i-p|^3$ by (b), and by Lemma 3.1 their sum is at most $C\Lambda^2(\Lambda^{-3}+K^{-1})A\le CA$ if $K\ge\Lambda^2$. Hence $\sum_{j\ge k}w_j(y^+)\le CA\sum_{j\ge k}1.1^{j-k}\tau_j\rho_j^2\le C\tau_*A\rho_k^2$, which is (6.1). For small $\tau_*$ we get $h(y^+)>0$. In particular $h\not\equiv0$.

**6.2 The measure.** Let $L_k=3\Lambda\rho_k$. We define partitions $\mathcal P_k$ of the arc $P_k(I_*)$ into half-open arcs with lengths in $[L_k,2L_k]$. $\mathcal P_0=\{I_*\}$. If $I\in\mathcal P_k$, then $I'=\pi_k^{-1}(I)$ is an arc of $\Gamma_{k+1}$ with $\lambda_{k+1}(I')\ge\lambda_k(I)\ge L_k\ge L_{k+1}$ by Lemma 5.1 (with equality in the first inequality if $\tau_k=0$); we divide it into arcs with lengths in $[L_{k+1},2L_{k+1}]$, and all these arcs form $\mathcal P_{k+1}$. Define masses by $m(I_*)=1$ and
$$m(J)=m(I)\,\frac{\lambda_{k+1}(J)}{\lambda_{k+1}(I')}\qquad(J\in\mathcal P_{k+1},\ J\subset I'=\pi_k^{-1}(I),\ I\in\mathcal P_k).$$
Then
$$m(I)\le L_0^{-1}M_k\,\lambda_k(I)\qquad(I\in\mathcal P_k),\qquad M_k=\prod_{j<k}(1+c_\Lambda\tau_j^2)^{-1}:\tag{6.2}$$
this is true for $k=0$, and $m(J)\le L_0^{-1}M_k\lambda_k(I)\lambda_{k+1}(J)/\lambda_{k+1}(I')\le L_0^{-1}M_k(1+c_\Lambda\tau_k^2)^{-1}\lambda_{k+1}(J)$ by Lemma 5.1.

Let $\mu_l$ be the probability measure on $P_l(I_*)$ with constant density $m(J)/\lambda_l(J)$ on every $J\in\mathcal P_l$. For $k\le l$ and $J\in\mathcal P_k$ we have $\mu_l(\pi_{l,k}^{-1}(J))=m(J)$. Let $\mu$ be a weak limit of a subsequence of $(\mu_l)$. Since $P_l\to P$ uniformly, $\mu$ is a probability measure on $\Gamma_*$.

(iv) Let $x\in\mathbb R^2$, $\rho_{k+1}\le r<\rho_k$, $l\ge k$. If $J\in\mathcal P_k$ and $\pi_{l,k}^{-1}(J)$ meets $B_2(x,r)$, then $J$ meets $B_2(x,1.1\rho_k)$ by (H4). Suppose that such $J$ exist and fix $p\in\Gamma_k\cap B_2(x,1.1\rho_k)$. All such $J$ have length at most $6\Lambda\rho_k$, so they are contained in $B_2(p,7\Lambda\rho_k)$. By (L1) ($K\ge28\Lambda$) their total length is at most $20\Lambda\rho_k$. By (6.2)
$$\mu_l(B_2(x,r))\le\sum_Jm(J)\le L_0^{-1}M_k\,20\Lambda\rho_k\le20\Lambda KL_0^{-1}\,M_k\,r .$$
For $l\to\infty$ we obtain $\mu(B_2(x,r))\le C_\mu M_kr$ with $C_\mu=20\Lambda K/L_0$. This completes the proof of Proposition 2.1. $\square$

## 7. Proof of the theorems

Let $d\ge3$. Given a sequence $(\tau_k)$ as in Proposition 2.1, define for $y'\in\mathbb R^{d-1}$, $y=(y',y_d)$
$$f(y')=\sum_k\varphi_k(y_1,y_2),\qquad h(y)=h(y_1,y_2,y_d).$$
$h$ is harmonic in $\{y_d>f(y')\}$, continuous up to the boundary and $0$ there; we restrict it to $\Omega_f\subset B_1$. By (ii), (iii), with $E_*:=\{(x,y'',0):x\in\Gamma_*,\ y''\in\mathbb R^{d-3},\ |y''|<\frac18\}$ we have $E_*\subset S_f\cap B_{1/4}$ and
$$E_*\subset\mathcal Z(h):$$
for $p=(x,y'',0)$ and small $r$ the segment from (iii), translated to the given $y''$, lies in $\Omega_f\cap B(p,r)$, and $h$ has a zero on it. Let $\tilde\mu$ be the image of $\mu\otimes\mathcal L^{d-3}|_{\{|y''|<1/8\}}$ on $E_*$ ($\tilde\mu=\mu$ for $d=3$). It is a finite nonzero measure, and by (iv)
$$\tilde\mu(B(y,r))\le C_dM_k\,r^{d-2}\qquad(y\in\mathbb R^d,\ \rho_{k+1}\le r<\rho_k).\tag{7.1}$$

**7.1 Theorem 1.** Let $\tau_0=\tau_*$ and $0<\tau\le\tau_0$. Put $\tau_k=\tau/C_B'$ for all $k$, $C_B'=\max(1,C_B)$. (2.1) is trivially true, and $\tau_k\le\tau_*$. The partial sums of $f$ are smooth and have gradients bounded by $C_B\tau/C_B'\le\tau$, because the sets $\{\varphi_k\ne0\}$ are disjoint. So $\operatorname{Lip}f\le\tau$. Now $M_k=(1+c_\Lambda\tau^2/C_B'^2)^{-k}$. Choose an absolute constant $c>0$ with $K^{c\tau^2}\le1+c_\Lambda\tau^2/C_B'^2$ for $0<\tau\le1$. Then $M_k\le K^{-ck\tau^2}\le K^{c}\,(\rho_{k+1}/\rho_0)^{c\tau^2}\le C\,r^{c\tau^2}$ for $\rho_{k+1}\le r<\rho_k$, so (7.1) gives $\tilde\mu(B(y,r))\le Cr^{d-2+c\tau^2}$ for $r<\rho_0$. By the mass distribution principle $\mathcal H^{d-2+c\tau^2}(E_*)>0$, hence $\dim_H\mathcal Z(h)\ge d-2+c\tau^2$. $\square$

**7.2 Theorem 2.** Let $\omega$ and $\tau>0$ be given. Put
$$\alpha_k=c_7\min\{\omega(\rho_k),\tau,1\},\qquad G=\{k\ge0:\ \alpha_j\le K^{(k-j)/4}\alpha_k\ \text{for all }0\le j<k\},$$
with a small absolute constant $c_7$ ($c_7\le\tau_*$, $4C_Bc_7\le1$), and $\tau_k=\alpha_k$ for $k\in G$, $\tau_k=0$ for $k\notin G$. Then (2.1) holds, because $\tau_j\le\alpha_j$.

*$\sum_k\tau_k^2=\infty$.* $(\alpha_k)$ is nonincreasing. From $\int_{\rho_{k+1}}^{\rho_k}\omega^2\frac{dr}r\le\omega(\rho_k)^2\log K$ and $\omega(r)\to0$ we get $\sum\alpha_k^2=\infty$. Let $m_k=\max_{j\le k}K^{-(k-j)/4}\alpha_j$, so $m_k=\max(\alpha_k,K^{-1/4}m_{k-1})$ and $G=\{k:m_k=\alpha_k\}\ni0$. If $k\notin G$ and $k_0$ is the largest element of $G$ below $k$, then $\alpha_k\le m_k=K^{-(k-k_0)/4}m_{k_0}=K^{-(k-k_0)/4}\alpha_{k_0}$. So $\sum_{k\notin G}\alpha_k^2\le\sum_{k_0\in G}\alpha_{k_0}^2\sum_{i\ge1}K^{-i/2}\le\sum_{k\in G}\alpha_k^2$, and therefore $\sum_{k\in G}\alpha_k^2=\infty$.

*Regularity of $f$.* $|\nabla\varphi_k|\le C_B\tau_k\to0$ and the sets $\{\varphi_k\ne0\}$ are disjoint, so $\sum\nabla\varphi_k$ converges uniformly, $f\in C^1$ and $|\nabla f|\le C_Bc_7\tau\le\tau$. ($\nabla\varphi_k=0$ where $\varphi_k=0$, since $\varphi_k\ge0$.) Let $x\ne x'$ be points of $\mathbb R^2$, $r=|x-x'|$. There are $i,j$ such that $\nabla f=\nabla\varphi_i$ at $x$, $\nabla f=\nabla\varphi_j$ at $x'$, and if $i\ne j$ we can assume $\nabla\varphi_i(x')=0$ and $\nabla\varphi_j(x)=0$. So
$$|\nabla f(x)-\nabla f(x')|\le2\max_kC_B\tau_k\min\Big(2,\frac r{\rho_k}\Big)\le4C_Bc_7\max_k\omega(\rho_k)\min\Big(1,\frac r{\rho_k}\Big)\le\omega(r):$$
if $r\ge\rho_k$, then $\omega(\rho_k)\le\omega(r)$; if $r<\rho_k$, then $\omega(\rho_k)\frac r{\rho_k}\le\omega(r)$, because $\omega(r)/r$ is nonincreasing. As $f$ depends only on $(y_1,y_2)$ and $\omega$ is nondecreasing, the same bound holds in $\mathbb R^{d-1}$.

*Size of $\mathcal Z(h)$.* $M_k\to0$ because $\sum\tau_k^2=\infty$, and $M_k$ is nonincreasing. *Every set $E\subset\mathbb R^d$ with $\mathcal H^{d-2}(E)<\infty$ has outer measure $\tilde\mu^*(E)=0$.* Let $k\ge1$. Cover $E$ by sets $E_i$ with diameters $r_i$ less than $\frac12\rho_k$ and $\sum r_i^{d-2}\le C(\mathcal H^{d-2}(E)+1)$ (we may assume $r_i>0$). Each $E_i$ lies in a ball of radius $2r_i<\rho_k$. By (7.1) $\tilde\mu^*(E)\le C_dM_k\sum(2r_i)^{d-2}\le CM_k(\mathcal H^{d-2}(E)+1)$. Let $k\to\infty$. So if $\mathcal Z(h)$ were a countable union of sets of finite $\mathcal H^{d-2}$ measure, we would get $\tilde\mu(E_*)=0$, a contradiction. $\square$

## 8. Remarks

**8.1 The order $\tau^2$.** By (4.9)-(4.11) the length grows by at most the factor $1+C\tau_k^2+C\eta_k\tau_k/K$ in each step. So for $\tau_k=\tau$ the set $\Gamma_*$ has dimension at most $1+C\tau^2$: for this construction the exponent in Theorem 1 has the right order in $\tau$. In the same way, if $\sum_k\tau_k^2<\infty$ and the bumps are only used at the steps $k\in G$, the limit curve has finite length.

**8.2 The point of the construction.** The slopes of the boundary do not add up, because the bumps of different steps are disjoint and stay at a distance from the curve that is comparable to their size. The curve feels them nevertheless, since $h$ is a nonlocal function of the boundary. The displacements $\psi_k$ are normal to the *current* curve, so the direction of the curve can turn by an unbounded angle in the course of the steps; for a sum of displacements in one fixed direction the length would grow only polynomially in $k$.

**8.3 Degenerate cases.** For $d=2$ there is no such effect: $\Gamma_k$ would be a point. The hypothesis "$\omega(r)/r$ nonincreasing" is used twice, for the modulus of $\nabla f$ and for the choice of $G$. The scales $k\notin G$ are those at which $\omega$ decreases almost as fast as $r$; there the curvature of $\Gamma_k$ left from earlier steps would dominate the new displacement, but these scales contribute little to $\int\omega^2\frac{dr}r$.

**8.4 A consequence.** The set $\mathcal Z(h)$ in Theorem 2 is not $(d-2)$-rectifiable in the sense of a countable union of Lipschitz images of bounded sets of $\mathbb R^{d-2}$ up to a set of $\mathcal H^{d-2}$ measure $0$, since such sets are $\sigma$-finite for $\mathcal H^{d-2}$. So rectifiability, which holds for $C^{1,\mathrm{Dini}}$ domains, fails for some $C^1$ domains.

## 9. Numerical checks (not used in the proofs)

Programs and outputs are in `code_blind_A/`.
- `check_bump.py`: one bump at $q=(2,0)$, $\rho=1$, height $\tau$, with $h_0=x_1z$; the Dirichlet problem for $w$ is solved numerically. $\partial_zw(0)/\tau=0.0188,\,0.0196,\,0.0222,\,0.0267$ for $\tau=0.01,\,0.02,\,0.05,\,0.1$; the first order value $\frac1{2\pi}\int x_1B(x-q)|x|^{-3}dx$ is $0.0180$. The zero of $g_1$ moves towards the bump by $\psi=0.0188\,\tau$ to $0.0268\,\tau$. This confirms sign and size in Step 1 of Lemma 5.1.
- `check_curve.py`: a model of the iteration in which the effect of a bump is replaced by its first order value $-\frac{\text{const}\cdot A\tau\rho_k^4}{2\pi|x-q_i|^3}$ on $g_k$, with stronger bumps than in the proof, $\Lambda=6$, $K=12$. The length factor of a step is $1+c'\tau^2$ with $c'$ between $0.0030$ and $0.0031$ in all $4$ steps for $\tau=0.3$, and between $0.0025$ and $0.0026$ in all $3$ steps for $\tau=0.15$, while the range of the direction of the curve grows from step to step ($\pm0.037$, $\pm0.072$, $\pm0.108$ for $\tau=0.3$). This is the mechanism of Lemma 5.1. (The model does not test the error terms.)

## 10. Literature

- J. M. Gallegos, *Size of the zero set of solutions of elliptic PDEs near the boundary of Lipschitz domains with small Lipschitz constant*, Calc. Var. 62 (2023), arXiv:2201.12307. Among the "Further questions": is the Minkowski dimension of the set where $u$ changes sign in every neighbourhood at most $d-2$ on compact sets, also for $C^1$ domains; is this set $(d-2)$-rectifiable? Theorem 1 gives a negative answer to the first question for Lipschitz domains with small constant (it does not concern $C^1$ domains), and Theorem 2 with 8.4 gives a negative answer to the second one, even for $C^1$ domains.
- C. Kenig, Z. Zhao, *Examples of non-Dini domains with large singular sets*, arXiv:2212.01541: for every modulus with $\int_0\theta(r)\frac{dr}r=\infty$ there are $C^1$ domains for which the set of boundary points where the density of harmonic measure vanishes has infinite $\mathcal H^{d-2}$ measure. There the harmonic function is positive, so $\mathcal Z=\emptyset$: the effect is a zero of the gradient without change of sign, and the set that is constructed has the form $S\times\mathbb R^{d-2}$ with a countable set $S$, so it is $\sigma$-finite. This is different from Theorem 2.
- C. Kenig, Z. Zhao, *Boundary unique continuation on $C^1$-Dini domains and the size of the singular set*, Arch. Ration. Mech. Anal. 245 (2022), arXiv:2102.07281: finite $\mathcal H^{d-2}$ measure and rectifiability for $\int_0\theta\frac{dr}r<\infty$. For moduli with $\int_0\omega\frac{dr}r=\infty$ and $\int_0\omega^2\frac{dr}r<\infty$ neither this result nor Theorem 2 applies.
- C. J. Bishop, P. W. Jones, *Wiggly sets and limit sets*, Ark. Mat. 35 (1997): a connected planar set which deviates from lines by $\beta_0$ at all points and scales has dimension at least $1+c\beta_0^2$ (quoted from memory, not used). The measure in 6.2 is a direct substitute, which also gives Theorem 2.

I searched arXiv by title and abstract (boundary singular sets, zero sets near Lipschitz boundaries, unique continuation at the boundary, non-Dini domains) and found no source for Theorem 1 or Theorem 2.
