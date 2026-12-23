Curated by Paata Ivanisvili

# N223. One boundary piece is enough, up to thin junk: Nazarov's lower bound for planar sets with exponentially thin cusps at all places and scales

Constructor A, 22 December 2026, started 04:17 PT, this version 07:22 PT. Problem: lower bound $c\ln^nN$ for the Lebesgue constants of dilates of bounded sets with interior points (conjecture of F. Nazarov, recorded by E. R. Liflyand, Online J. Anal. Comb. 1 (2006), #5, Section 4.2).

**Status: PARTIAL.** *Proved:* in the plane, a bounded set $W$ satisfies the bound $c_*\ln^2N$, with an absolute constant, for all large real $N$ and all translates of $NW$, as soon as it agrees near **one** boundary point with one side of a curved arc, or with a right-angled corner with sides along the lattice axes, **up to junk of small lattice density** in thin bands along the arc, respectively in rectangles at the corner (Theorem Y). Away from that point $W$ is arbitrary; the point need not be exposed; the arc may be concave or convex. The new tool is a lemma that certifies straight edges of any slope on the frequency boxes of the project's multiscale localization (Lemma E, Theorem X). *Consequence (Corollary Z):* a disc with exponentially thin cusps, inwards and outwards, attached at a dense set of points of the circle and at all scales, satisfies the bound, if near one point with a rational tangent direction the cusps are not longer than their distance from it. This covers, in this form, the model case that the sheet and version 4 of the paper name as open ("a domain with exponentially thin cusps, inwards and outwards, at all places and at all scales"). *Not claimed:* the conjecture for general $W$, or the lattice statement (Q*$_2$). I am convinced that the general case is out of reach with the present methods; Section 7 says exactly why, and what a counterexample has to look like now.

---

# 1. Claims

## 1.1 Notation

$e(t)=e^{2\pi it}$; $\lVert t\rVert$ is the distance from $t\in\mathbb R$ to $\mathbb Z$; $\mathbb T=\mathbb R/\mathbb Z$. For a finite $R\subset\mathbb Z^2$ let $\lVert R\rVert=\int_{\mathbb T^2}\lvert\sum_{k\in R}e(k\cdot t)\rvert\,dt$. A bounded set $W\subset\mathbb R^2$ *satisfies (N) with the constant $c$* if there is $N_0$ with
$$\lVert\mathbb Z^2\cap(NW+z)\rVert\ge c\,\ln^2N\qquad\text{for all real }N\ge N_0\text{ and all }z\in\mathbb R^2.\tag{N}$$

*Windows and boxes.* $\beta(x)=8(1-8\lvert x\rvert)_+$, a probability density on $[-\frac18,\frac18]$; $\hat\beta(\xi)=\int\beta(x)e(-\xi x)\,dx=\bigl(\frac{\sin(\pi\xi/8)}{\pi\xi/8}\bigr)^2\in[0,1]$. For integers $a,d\ge1$ put $L_1=2^a$, $L_2=2^d$,
$$w_{a,d}(k)=\hat\beta(k_1/L_1)\hat\beta(k_2/L_2),\quad S_a=\{t:2^{-a-1}\le\lVert t\rVert<2^{-a}\},\quad D_{a,d}=S_a\times S_d,\quad\lvert D_{a,d}\rvert=\frac1{L_1L_2}.$$
*Weighted density* of $E\subset\mathbb Z^2$ at $v\in\mathbb Z^2$: $\delta_{a,d}(E,v)=\frac1{L_1L_2}\sum_{k\in E}w_{a,d}(k-v)^2$.

*Models at $v$ for the pair $(a,d)$.*
- (Quadrant) $S=\{k:\sigma_1(k_1-v_1)\ge0,\ \sigma_2(k_2-v_2)\ge0\}$, $\sigma_i\in\{1,-1\}$.
- (Matched edge) $S=\{k:k_2-v_2\ge y_0+\alpha(k_1-v_1)\}$ or its complement in $\mathbb Z^2$, where $\lvert y_0\rvert\le1$ and $\frac56\le\lvert\alpha\rvert\,\frac{L_1}{L_2}\le\frac65$.

*Junk.* Let $p_0\in\mathbb R^2$, $0<r_0\le1$, $Q_0=p_0+[-r_0,r_0]^2$, and let $\Omega\subset Q_0$ be a model region (below). For $W\subset\mathbb R^2$, $N\ge1$, $z\in\mathbb R^2$ put
$$J_{N,z}=\{k\in\mathbb Z^2:\ \tfrac{k-z}N\in Q_0\cap(W\triangle\Omega)\}.$$

## 1.2 Results

**Lemma E (a matched edge is seen on its box).** If $a,d\ge14$ and $S$ is a matched edge at $v$ for $(a,d)$, then
$$\int_{D_{a,d}}\Bigl\lvert\sum_{k\in S}w_{a,d}(k-v)e(k\cdot t)\Bigr\rvert\,dt\ \ge\ 0.035 .$$

**Theorem X (robust localization).** Let $R\subset\mathbb Z^2$ be finite and $P$ a finite set of pairs $(a,d)$ with $a,d\ge14$. For every $(a,d)\in P$ let $v_{a,d}\in\mathbb Z^2$ and let $S_{a,d}$ be a quadrant or a matched edge at $v_{a,d}$ for $(a,d)$. Then
$$\lVert R\rVert\ \ge\ \frac14\sum_{(a,d)\in P}\Bigl[\tau(S_{a,d})-\delta_{a,d}\bigl(R\triangle S_{a,d},v_{a,d}\bigr)^{1/2}\Bigr]_+,\qquad\tau(\text{quadrant})=0.017,\quad\tau(\text{matched edge})=0.035 .$$
For quadrants alone this is Theorem B of `lattice-lebesgue/constructor_B.md` (verified). The matched edges are new. So $\lVert R\rVert\ge c\,\varepsilon\ln^2N$ whenever for $\ge\varepsilon\ln^2N$ pairs, at some place that may depend on the pair, $R$ looks like a corner or like a straight edge with the slope $\asymp2^{d-a}$ of the box, up to a small weighted density.

**Theorem Y (one boundary piece, with junk).** Let $W\subset\mathbb R^2$ be bounded, $p_0\in\mathbb R^2$ and $0<r_0\le1$. In each of the following two cases $W$ satisfies (N) with the absolute constant $c_*=10^{-3}$.

*(a) A curved arc.* Let $g\in C^2[-r_0,r_0]$, $g(0)=g'(0)=0$, $0<\lambda\le\lvert g''\rvert\le\Lambda$, and let $\Omega$ be one of the two sets $\{p_0+(\xi,\eta)\in Q_0:\eta>g(\xi)\}$, $\{p_0+(\xi,\eta)\in Q_0:\eta<g(\xi)\}$. For $x,h>0$ let $B(x,h)=\{p_0+(\xi,\eta):\frac x8\le\xi\le8x,\ \lvert\eta-g(\xi)\rvert\le h\}$. Assume

(H$_a$) for every $\varepsilon>0$ there are $s\in(0,\frac{r_0}{64}]$ and $L\ge1$ such that
$$\#\bigl\{k\in J_{N,z}:\tfrac{k-z}N\in B(x,h)\bigr\}\le\varepsilon N^2xh\qquad\text{for all }N\ge L,\ z\in\mathbb R^2,\ N^{-1/2}\le x\le s,\ \tfrac LN\le h\le x^2 .$$

*(b) A corner.* Let $\Omega=\{p_0+(\xi,\eta)\in Q_0:\xi\ge0,\eta\ge0\}$. Assume

(H$_b$) for every $\varepsilon>0$ there are $s\in(0,\frac{r_0}4]$ and $L\ge1$ such that
$$\#\bigl\{k\in J_{N,z}:\lvert(\tfrac{k-z}N-p_0)_i\rvert\le\ell_i\ (i=1,2)\bigr\}\le\varepsilon N^2\ell_1\ell_2\qquad\text{for all }N\ge L,\ z\in\mathbb R^2,\ \tfrac{L\ln^2N}N\le\ell_1,\ell_2\le s .$$

*Remarks.* 1. Without junk near $p_0$ both hypotheses hold trivially. 2. In (a) the arc has a horizontal tangent at $p_0$. If the tangent at $p_0$ has a rational direction, apply a matrix $U\in GL_2(\mathbb Z)$; it changes neither the norms nor the hypotheses in kind. Every $C^2$ arc with non-zero curvature contains points with rational tangent directions. The same remark holds for (b) with corners whose sides have rational directions $e,f$; if $\det(e,f)\ne\pm1$, first restrict to a coset of the lattice spanned by $e,f$. 3. $W$ need not contain a ball.

**Corollary Z (disc with exponentially thin cusps).** Let $\varphi(t)=te^{-1/t}$ for $t>0$. Let $(x_i,h_i,\epsilon_i)_{i\in I}$ be countably many data with $0<\lvert x_i\rvert<\frac14$, $0<h_i\le\frac1{64}$, $\epsilon_i\in\{1,-1\}$ and, for some $K\ge1$,
- (C1) $\#\{i:x_i\in I',h_i\ge s\}\le K\bigl(\frac{\lvert I'\rvert}s+\log_2\frac2s\bigr)$ for every interval $I'$ and $0<s\le1$;
- (C2) $h_i\le\lvert x_i\rvert$.

Let $Y_i=(1-x_i^2)^{1/2}$ and let $C_i=\{(\xi,\eta):0<\epsilon_i(\eta-Y_i)<h_i,\ \lvert\xi-x_i\rvert<\varphi(h_i-\epsilon_i(\eta-Y_i))\}$ be the vertical cusp of length $h_i$ with base at the point $(x_i,Y_i)$ of the unit circle and tip at the height $Y_i+\epsilon_ih_i$. Let $D$ be the open unit disc, $W_0=(D\cup\bigcup_{\epsilon_i=1}C_i)\setminus\bigcup_{\epsilon_i=-1}\overline{C_i}$. Then every bounded $W\subset\mathbb R^2$ that coincides with $W_0$ in the square $(0,1)+[-\frac12,\frac12]^2$ satisfies (N) with the constant $c_*$.

For example, for each integer $l\ge6$ attach cusps of length $2^{-l}$, inwards or outwards, at the points $x=(m+\theta_l)2^{-l}$, $m\in\mathbb Z$, $2^{-l}\le\lvert x\rvert<\frac14$: cusps at a dense set of points and at all scales, with infinitely many of them near every point. The set $W$ may have such cusps, of any size, on the rest of the circle, and be arbitrary elsewhere. A corner version (a square with exponentially thin cusps attached to its sides, also at all scales near the corner) follows in the same way from (b); see 6.3.

**Remark P (positive measure is not enough; trivial).** $W=[0,1]^n\setminus\mathbb Q^n$ has measure $1$ and empty interior, and $NW\cap\mathbb Z^n=\emptyset$ for all integers $N\ge1$. The same holds for a closed subset of $[0,1]^n\setminus\mathbb Q^n$ of positive measure.

## 1.3 Ledger

| Claim | Tag |
|---|---|
| Lemma E | [proved], Section 3; formula checked numerically to 4 digits (`code_A/edge_check.py`) |
| Theorem X | [proved], Section 4; the quadrant part known (`lattice-lebesgue`, Theorem B) |
| Theorem Y(a), (b) | [proved], Section 5 |
| Corollary Z, and the corner version 6.3 | [proved], Section 6 |
| Remark P | [proved], trivial |
| Superlogarithmic growth for all $W$ by fibres and cosets | [failed], Section 7.1 |
| (Q*$_2$), conjecture for general $W$ | open, Section 7.2 |

# 2. Tools

Sums over $u$, $y$, $j$ are over $\mathbb Z$. For $f\in\ell^1(\mathbb Z^2)$ let $\lVert f\rVert_W=\int_{\mathbb T^2}\lvert\sum_kf(k)e(k\cdot t)\rvert\,dt$; so $\lVert R\rVert=\lVert1_R\rVert_W$. These facts are known; 2.1–2.3 are from `lattice-lebesgue/constructor_B.md` (Theorem A, Lemmas W, Q; verified).

**2.1 Theorem A (multiscale localization).** *For every $f\in\ell^1(\mathbb Z^2)$ and all centres $v_{a,d}\in\mathbb Z^2$, $a,d\ge1$,*
$$\lVert f\rVert_W\ \ge\ \frac14\sum_{a,d\ge1}\int_{D_{a,d}}\Bigl\lvert\sum_kf(k)\,w_{a,d}(k-v_{a,d})\,e(k\cdot t)\Bigr\rvert\,dt .$$
*Proof.* For $L\ge1$ let $\rho_L(s)=\sum_{n\in\mathbb Z}L\beta(L(s+n))$, a probability density on $\mathbb T$ with support $\{\lVert s\rVert\le\frac1{8L}\}$ and Fourier coefficients $\int_{\mathbb T}\rho_L(s)e(-ms)\,ds=\hat\beta(m/L)$. Put $\mu=\rho_{L_1}\otimes\rho_{L_2}$, $F=\sum_kf(k)e(k\cdot t)$. Then $\sum_kf(k)w_{a,d}(k-v)e(k\cdot t)=\int F(t-s)\,e(v\cdot s)\,d\mu(s)$, and its integral over $D_{a,d}$ is at most $\int\lvert F(u)\rvert\,\mu(D_{a,d}-u)\,du\le\int\lvert F\rvert\,1_{D_{a,d}-\operatorname{supp}\mu}$. Here $D_{a,d}-\operatorname{supp}\mu\subset S'_a\times S'_d$, $S'_a=\{\frac382^{-a}\le\lVert s\rVert<\frac982^{-a}\}$. Every $s$ belongs to at most two of the sets $S'_a$, so the sum over $a,d$ is at most $4\lVert F\rVert_1$. ∎

**2.2 Lemma W (window sums).** Let $m(x)=\min\{1,Ax^{-4}\}$, $A=(8/\pi)^4=42.05\ldots$; so $\hat\beta(x)^2\le m(x)$. For real $L\ge8$:
$$\text{(i) }\sum_jm(j/L)\le7.2L,\qquad\text{(ii) }\sum_jm(j/L)j^2\le47L^3,\qquad\text{(iii) }\sum_{\lvert j\rvert\ge T}m(j/L)\le AL^4T^{-3}\ (T\ge6),$$
(iv) $\sum_j\hat\beta(j/L)=8L$. *Proof.* (i), (ii): split at $X=\frac8\pi L$, use $\sum_{j>X}j^{-4}\le\frac13(X-1)^{-3}$ and $\sum_{j>X}j^{-2}\le(X-1)^{-1}$; the resulting bounds $7.07L+1$ and $46.5L^3$ are for $L\ge8$. (iii): $\sum_{j\ge T}j^{-4}\le T^{-4}+\frac13T^{-3}\le\frac12T^{-3}$ for $T\ge6$. (iv): Poisson summation, $\sum_j\hat\beta(j/L)=L\sum_n\beta(Ln)=L\beta(0)$. ∎

**2.3 Quadrants (Lemma Q).** Let $S$ be a quadrant at $v$ and $a,d\ge3$. Then $\int_{D_{a,d}}\lvert\sum_{k\in S}w_{a,d}(k-v)e(k\cdot t)\rvert dt\ge0.1321^2>0.017$. *Moreover, the windowed full lattice $\sum_kw_{a,d}(k-v)e(k\cdot t)$ vanishes on $D_{a,d}$.* *Proof.* The sum over the quadrant is $e(v\cdot t)g_{L_1}(\sigma_1t_1)g_{L_2}(\sigma_2t_2)$ with $g_L(s)=\sum_{j\ge0}\hat\beta(j/L)e(js)$. The function $P_L(s)=\sum_j\hat\beta(j/L)e(js)=\rho_L(s)$ vanishes for $\lVert s\rVert>\frac1{8L}$, hence on $S_a$ if $L=2^a$. This gives the last statement, and $\operatorname{Re}g_L=\frac12(1+P_L)=\frac12$ on $S_a$. The estimate $\int_{S_a}\lvert g_L(\pm s)\rvert ds\ge0.1321$ for $L=2^a\ge8$ is Lemma Q of `lattice-lebesgue` (the imaginary part of $g_L$ is a conjugate Poisson integral of $P_L$, and $\lvert\operatorname{Im}g_L(s)\rvert\ge0.1321L$ on $S_a$). ∎

**2.4 Constants of $\hat\beta$.** $\hat\beta(\xi)=\operatorname{sinc}^2(\pi\xi/8)$, $\operatorname{sinc}u=\frac{\sin u}u=\frac12\int_{-1}^1e^{ixu}dx$. By Plancherel's identity $\int_{\mathbb R}\lvert\operatorname{sinc}^{(n)}\rvert^2=\frac\pi{2n+1}$. With the substitution $u=\pi\xi/8$ and the Cauchy–Schwarz inequality:
$$\int\hat\beta=\beta(0)=8,\qquad\int\lvert\hat\beta'\rvert\le\tfrac{2\pi}{\sqrt3}\le3.63,\qquad\int\lvert\hat\beta''\rvert\le\tfrac\pi4\bigl(\tfrac\pi3+\tfrac\pi{\sqrt5}\bigr)\le1.93,\qquad\sup\lvert\hat\beta'\rvert\le\tfrac\pi8<0.4 .$$
(For the last one $\operatorname{sinc}'(u)=-\int_0^1x\sin(xu)dx$, so $\lvert\operatorname{sinc}'\rvert\le\frac12$.)

---

# 3. Proof of Lemma E

**3.1 Reductions.** Multiplying by $e(-v\cdot t)$ we may take $v=0$. If $S$ is the complement of a half-plane $H$, then by 2.3 the two windowed sums are opposite on $D_{a,d}$. If $\alpha<0$, apply $k_1\mapsto-k_1$, $t_1\mapsto-t_1$; $w_{a,d}$ and $D_{a,d}$ are invariant. So let $S=H=\{k:k_2\ge y_0+\alpha k_1\}$, $\alpha=\kappa L_2/L_1$, $\frac56\le\kappa\le\frac65$, $\lvert y_0\rvert\le1$. For $t\in D_{a,d}$ we use the representatives with $\frac1{2L_1}\le\lvert t_1\rvert<\frac1{L_1}$ and $\frac1{2L_2}\le\lvert t_2\rvert<\frac1{L_2}$. Let $T(t)=\sum_{k\in H}w_{a,d}(k)e(k\cdot t)$ (absolutely convergent).

**3.2 From columns to integrals.** Let $\phi(y)=\hat\beta(y/L_2)e(yt_2)$, $G(m)=\sum_{k_2\ge m}\phi(k_2)$ for $m\in\mathbb Z$ and $\widetilde G(y)=\int_y^\infty\phi$ for $y\in\mathbb R$. If $m=\lceil y\rceil$, then
$$\lvert G(m)-\widetilde G(y)\rvert\le28.5 .\tag{3.1}$$
Indeed $\sum_{k\ge m}\phi(k)=\int_m^\infty\phi+\frac12\phi(m)+\int_m^\infty(\{u\}-\frac12)\phi'(u)\,du$, $\lvert\phi\rvert\le1$, and $\int\lvert\phi'\rvert\le\int\lvert\hat\beta'\rvert+2\pi\lvert t_2\rvert L_2\int\hat\beta\le3.63+16\pi\le53.9$. So the difference is at most $\frac12+\frac{53.9}2+(m-y)\le28.5$. Since column $k_1$ of $H$ consists of the $k_2\ge\lceil y_0+\alpha k_1\rceil$,
$$T(t)=\sum_{k_1}F(k_1)+E_1(t),\qquad F(u)=\hat\beta(u/L_1)\,e(ut_1)\,\widetilde G(y_0+\alpha u),\qquad\lvert E_1(t)\rvert\le28.5\sum_{k_1}\hat\beta(k_1/L_1)=228L_1 .$$

**3.3 From the sum to the integral in $k_1$.** $F$ is twice differentiable, and $F,F',F''$ are integrable. By Poisson summation $\lvert\sum_{k_1}F(k_1)-\int F\rvert\le\sum_{l\ne0}\frac1{4\pi^2l^2}\int\lvert F''\rvert=\frac1{12}\int\lvert F''\rvert$. Write $F=\mathcal A\mathcal B$, $\mathcal A(u)=\hat\beta(u/L_1)e(ut_1)$, $\mathcal B(u)=\widetilde G(y_0+\alpha u)$. As $\lvert t_1\rvert\le1/L_1$, $\lvert t_2\rvert\le1/L_2$ and $\int\hat\beta(\cdot/L)=8L$,
$$\lvert\mathcal B\rvert\le8L_2,\quad\lvert\mathcal B'\rvert\le\alpha,\quad\lvert\mathcal B''\rvert\le\frac{\alpha^2}{L_2}(0.4+2\pi),\quad\int\lvert\mathcal A\rvert\le8L_1,\quad\int\lvert\mathcal A'\rvert\le3.63+16\pi,\quad\int\lvert\mathcal A''\rvert\le\frac{1.93+4\pi\cdot3.63+32\pi^2}{L_1}.$$
Hence $\int\lvert F''\rvert\le\frac{L_2}{L_1}\bigl(8\cdot363.4+2\kappa\cdot53.9+8\kappa^2\cdot6.7\bigr)\le3114\frac{L_2}{L_1}$, and
$$T(t)=\int_{\mathbb R}F(u)\,du+E_1(t)+E_2(t),\qquad\lvert E_2(t)\rvert\le260\,\frac{L_2}{L_1}.\tag{3.2}$$

**3.4 The integral.** The substitution $u=L_1\sigma$, $y=L_2\rho$ gives $\int F=L_1L_2\,\Theta(L_1t_1,L_2t_2)$, where, with $c'=y_0/L_2$,
$$\Theta(\xi,\eta)=\iint\hat\beta(\sigma)\hat\beta(\rho)\,1[\rho\ge c'+\kappa\sigma]\,e(\xi\sigma+\eta\rho)\,d\sigma\,d\rho .$$
*Claim: if $\lvert\eta\rvert\ge\frac12$, then*
$$\Theta(\xi,\eta)=\frac i{2\pi}\int\beta(\eta-q)\,\beta(\xi+\kappa q)\,e(qc')\,\frac{dq}q .\tag{3.3}$$
*Proof.* Let $Y=c'+\kappa\sigma$. As $\hat\beta(\rho)=\int\beta(y)e(-\rho y)dy$ and $\eta-y\ne0$ for $\lvert y\rvert\le\frac18$, for $M>Y$
$$\int_Y^M\hat\beta(\rho)e(\eta\rho)\,d\rho=\int\beta(y)\frac{e((\eta-y)M)-e((\eta-y)Y)}{2\pi i(\eta-y)}\,dy .$$
As $M\to\infty$ the first part tends to $0$ (Riemann–Lebesgue). So $\int_Y^\infty\hat\beta(\rho)e(\eta\rho)d\rho=\frac i{2\pi}\int\beta(y)\frac{e((\eta-y)Y)}{\eta-y}dy$. Multiply by $\hat\beta(\sigma)e(\xi\sigma)$, integrate over $\sigma$ (Fubini), use $\int\hat\beta(\sigma)e(\sigma x)d\sigma=\beta(x)$ and put $q=\eta-y$. ∎

In (3.3) $q$ has the sign of $\eta$, and $\lvert(q-\eta)c'\rvert\le\frac18\lvert c'\rvert$. Therefore
$$\lvert\Theta(\xi,\eta)\rvert\ge\cos\bigl(\tfrac{\pi c'}4\bigr)\,\frac1{2\pi}\int\beta(\eta-q)\,\beta(\xi+\kappa q)\,\frac{dq}{\lvert q\rvert}\qquad(\lvert\eta\rvert\ge\tfrac12).\tag{3.4}$$

**3.5 The integral over the box.** Let $\mathcal X=\{(\xi,\eta):\frac12\le\lvert\xi\rvert<1,\frac12\le\lvert\eta\rvert<1\}$, the image of $D_{a,d}$ under $t\mapsto(L_1t_1,L_2t_2)$. Let $\Psi(y)=\int_{y-1}^{y-1/2}\beta$. Then $0\le\Psi\le1$, and $\Psi=1$ on $[\frac58,\frac78]$, because then $[-\frac18,\frac18]\subset[y-1,y-\frac12]$. In (3.4) $\beta(\xi+\kappa q)\ne0$ forces $\xi$ and $q$ to have opposite signs. For $\eta>0$, $q>0$ the integrals over $\eta\in[\frac12,1)$ and $\xi\in(-1,-\frac12]$ are $\Psi(q)$ and $\Psi(\kappa q)$; the case $\eta<0$ is symmetric. So
$$\int_{\mathcal X}\frac1{2\pi}\int\beta(\eta-q)\beta(\xi+\kappa q)\frac{dq}{\lvert q\rvert}\,d\xi\,d\eta=\frac1\pi\int_0^\infty\Psi(q)\Psi(\kappa q)\frac{dq}q=:I(\kappa),\tag{3.5}$$
and as $\Psi(q)\Psi(\kappa q)=1$ for $\max\{\frac58,\frac5{8\kappa}\}\le q\le\min\{\frac78,\frac7{8\kappa}\}$,
$$I(\kappa)\ge\frac1\pi\ln\Bigl(\frac75\min\{\kappa,\tfrac1\kappa\}\Bigr)\ge\frac1\pi\ln\frac76>0.049\qquad(\tfrac56\le\kappa\le\tfrac65).$$
(Numerically $I(\kappa)$ lies between $0.161$ and $0.194$ on this range.)

**3.6 Conclusion.** $\lvert D_{a,d}\rvert=\frac1{L_1L_2}$, so by (3.2), (3.4), (3.5)
$$\int_{D_{a,d}}\lvert T\rvert\ \ge\ \cos\Bigl(\frac\pi{4L_2}\Bigr)I(\kappa)-\frac{228}{L_2}-\frac{260}{L_1^2}\ \ge\ 0.035\qquad\text{for }L_1,L_2\ge2^{14}.\qquad\blacksquare$$

*Remark.* The lattice structure of the edge does not matter: for irrational slopes the "sawtooth" $\lceil y_0+\alpha k_1\rceil-(y_0+\alpha k_1)$ changes every column sum by $O(1)$ only, because on $D_{a,d}$ the frequency $\lvert t_2\rvert$ is about $1/L_2$. The effects known for polygons with irrational slopes (the project's results on N135) live on other frequencies.

---

# 4. Proof of Theorem X

Apply Theorem A to $f=1_R$ with the given centres $v_{a,d}$ for $(a,d)\in P$ and arbitrary centres for the other pairs, and omit the latter. Let $(a,d)\in P$, $v=v_{a,d}$, $S=S_{a,d}$, $w=w_{a,d}(\cdot-v)$. As $w\in\ell^1$, $\sum_{k\in R}w(k)e(k\cdot t)=\sum_{k\in S}w(k)e(k\cdot t)+\sum_{k\in R\triangle S}\pm w(k)e(k\cdot t)$. The integral over $D_{a,d}$ of the modulus of the first sum is at least $\tau(S)$, by 2.3 for a quadrant and by Lemma E for a matched edge. By the Cauchy–Schwarz inequality and Parseval's identity the integral over $D_{a,d}$ of the modulus of the second one is at most
$$\lvert D_{a,d}\rvert^{1/2}\Bigl(\sum_{k\in R\triangle S}w(k)^2\Bigr)^{1/2}=\delta_{a,d}(R\triangle S,v)^{1/2}.\qquad\blacksquare$$

# 5. Proof of Theorem Y

**5.0 Conventions.** Fix $z\in\mathbb R^2$ and a large real $N$; "for large $N$" means for $N\ge N_0$, where $N_0$ depends on $W$ (through $p_0,r_0$, in (a) on $\lambda,\Lambda$, and on the functions $s,L$ of the hypothesis) but not on $z$. Let $R=\mathbb Z^2\cap(NW+z)$, $Q=NQ_0+z$ and $\Omega_N=\mathbb Z^2\cap(N\Omega+z)$. Inside $Q$ the sets $R$ and $\Omega_N$ differ exactly in $J:=J_{N,z}$. Weighted densities are subadditive, so for every $S\subset\mathbb Z^2$ and $v\in\mathbb Z^2$
$$\delta(R\triangle S,v)\le\delta(J,v)+\delta\bigl((\Omega_N\triangle S)\cap Q,v\bigr)+\delta(\mathbb Z^2\setminus Q,v),\qquad\delta=\delta_{a,d}.\tag{5.1}$$

## 5.1 Case (a)

The reflection $(\xi,\eta)\mapsto(\xi,-\eta)$ of the plane and of $\mathbb Z^2$ changes neither norms nor hypotheses, and it replaces $g$ by $-g$. So let $g''\ge\lambda>0$. Then $\lambda\xi\le g'(\xi)\le\Lambda\xi$ for $0\le\xi\le r_0$. Put $\tau=0.035$.

**Constants.** They are chosen in this order: $\varepsilon=\tau^2\lambda/(10^6\Lambda)$; then $s$ and $L$ from (H$_a$) for this $\varepsilon$, where we may decrease $s$ so that $s\le\min\{\frac{r_0}{64},\frac1{64\Lambda}\}$; $\theta\in(0,1)$ so small that
$$14.4A\bigl(\tfrac{2\theta}{r_0}\bigr)^3,\ \ 23.5\Lambda\theta,\ \ 7.2A(2.4\Lambda\theta)^3\ \le\ \tfrac{\tau^2}{40},\qquad(2950\Lambda^2\theta)^2\le\tfrac\varepsilon{288};\tag{5.2}$$
an integer $d_0\ge18$ with $2^{d_0}\ge L$ and $2^{d_0}\ge400\Lambda^2\theta$ (so $7.2\cdot2^{-d_0}\le\frac{\tau^2}{40}$); an integer $j_0$ with $\frac65\,2^{-j_0}\le\lambda s$. Let $X=\lfloor\log_2(\theta N)\rfloor$. We use the pairs
$$(a,d)\ \text{ with }\ d\ge d_0,\ \ j:=a-d\ge j_0,\ \ d+2j\le X .\tag{5.3}$$
So $L_1=2^jL_2\ge L_2$, $L_1=2^{d+j}\le\theta N2^{-j}$, and $2^{-j}\ge2^{(d_0-X)/2}\ge2^{d_0/2}(\theta N)^{-1/2}$.

**Positions.** Fix a pair (5.3). There are $0<\xi_-<\xi_+\le s$ with $g'(\xi_-)=\frac562^{-j}$, $g'(\xi_+)=\frac652^{-j}$, and
$$\xi_-\ge\frac{5\cdot2^{-j}}{6\Lambda},\qquad\xi_+\le\frac{6\cdot2^{-j}}{5\lambda},\qquad\xi_+-\xi_-\ge\frac{11\cdot2^{-j}}{30\Lambda}.\tag{5.4}$$
For $k_1\in\mathbb Z$ let $\xi(k_1)=\frac{k_1-z_1}N-p_{0,1}$, and let $\mathcal A(k_1)=z_2+N(p_{0,2}+g(\xi(k_1)))$ be the height of the scaled arc above the column $k_1$, for $\lvert\xi(k_1)\rvert\le r_0$. Let $V=\{v_1\in\mathbb Z:\xi_-\le\xi(v_1)\le\xi_+\}$; for large $N$, $\lvert V\rvert\ge\frac{11}{30\Lambda}2^{-j}N-1\ge\frac{2^{-j}N}{3\Lambda}$.
For $v_1\in V$ let $v=(v_1,\lfloor\mathcal A(v_1)+\frac12\rfloor)$, $\alpha=g'(\xi(v_1))\in[\frac56,\frac65]\,2^{-j}=[\frac56,\frac65]\frac{L_2}{L_1}$, and let $S_v$ be the half-plane $\{k_2\ge\mathcal A(v_1)+\alpha(k_1-v_1)\}$ (above the tangent) if $\Omega$ lies above the arc, and its complement if $\Omega$ lies below. $S_v$ is a matched edge at $v$ for $(a,d)$.

**The parts of (5.1) that do not depend on the junk near $v$.** Let $u=k_1-v_1$. By 2.2, $w_{a,d}(k-v)^2\le m(u/L_1)\,m((k_2-v_2)/L_2)$.

*(i) Outside $Q$.* As $\lvert\xi(v_1)\rvert\le s\le\frac{r_0}{64}$ and $0\le g(\xi(v_1))\le\frac\Lambda2s^2\le\frac{r_0}{64}$, every $k\notin Q$ has $\max_i\lvert k_i-v_i\rvert\ge T:=\frac{r_0N}2$ for large $N$. By 2.2 (i), (iii), $\delta(\mathbb Z^2\setminus Q,v)\le7.2A\,(L_1^3+L_2^3)T^{-3}\le14.4A(2\theta/r_0)^3\le\frac{\tau^2}{40}$.

*(ii) Curvature.* In a column $k_1$ with $\lvert\xi(k_1)\rvert\le r_0$ the set $\Omega_N\triangle S_v$ consists of integers between $\mathcal A(k_1)$ and $\mathcal A(v_1)+\alpha u$. By Taylor's formula their number is at most $\frac{\Lambda u^2}{2N}+1$. By 2.2 (i), (ii)
$$\delta\bigl((\Omega_N\triangle S_v)\cap Q,v\bigr)\le\frac1{L_1L_2}\sum_um\Bigl(\frac u{L_1}\Bigr)\Bigl(\frac{\Lambda u^2}{2N}+1\Bigr)\le23.5\,\frac{\Lambda L_1^2}{NL_2}+\frac{7.2}{L_2}\le23.5\Lambda\theta+7.2\cdot2^{-d_0}\le\frac{\tau^2}{20},$$
since $L_1^2/(NL_2)=2^jL_1/N\le\theta$.

*(iii) Junk far away in the horizontal direction.* Let $U=\frac{5\cdot2^{-j}N}{12\Lambda}$. The $k$ with $\lvert u\rvert\ge U$ have together a density at most $\frac1{L_1L_2}AL_1^4U^{-3}\cdot7.2L_2=7.2A(L_1/U)^3\le7.2A(2.4\Lambda\theta)^3\le\frac{\tau^2}{40}$.

**Junk near $v$, on average over the positions.** For $v_1\in V$ let $J'(v_1)=\{k\in J:\lvert k_1-v_1\rvert<U\}$. *We show*
$$\frac1{\lvert V\rvert}\sum_{v_1\in V}\delta\bigl(J'(v_1),v\bigr)\le4.5\cdot10^4\,\frac\Lambda\lambda\,\varepsilon .\tag{5.5}$$

*Step 1.* Let $k\in\mathbb Z^2$ and $v_1\in V$ with $\lvert k_1-v_1\rvert<U$. Write $\xi_k=\xi(k_1)$ and $d_k=k_2-\mathcal A(k_1)$. By (5.4) $U/N\le\frac12\xi_-$, so $\xi_k\in(\frac12\xi_-,2\xi_+)$. Between $\xi_k$ and $\xi(v_1)$ the slope $g'$ differs from $\alpha=g'(\xi(v_1))$ by at most $\Lambda U/N=\frac5{12}2^{-j}\le\frac\alpha2$. Hence
$$\lvert\mathcal A(k_1)-\mathcal A(v_1)\rvert\le\tfrac32\cdot\tfrac65\,2^{-j}\lvert k_1-v_1\rvert=1.8\,\tfrac{L_2}{L_1}\,\lvert k_1-v_1\rvert .\tag{5.6}$$
Moreover $k_2-v_2=d_k+\mathcal A(k_1)-\mathcal A(v_1)+r$ with $\lvert r\rvert\le\frac12$. For $v_1,v_1+1\in V$, by convexity,
$$\mathcal A(v_1+1)-\mathcal A(v_1)\ge g'(\xi(v_1))\ge\tfrac56\,\tfrac{L_2}{L_1}.\tag{5.7}$$

*Step 2. For every $k\in\mathbb Z^2$ with $\xi_k\in(\frac12\xi_-,2\xi_+)$ (for other $k$ the sum is empty)*
$$\sum_{v_1\in V,\ \lvert k_1-v_1\rvert<U}m\Bigl(\frac{k_1-v_1}{L_1}\Bigr)m\Bigl(\frac{k_2-v_2}{L_2}\Bigr)\le4000\,L_1\,\min\Bigl\{1,\Bigl(\frac{L_2}{\lvert d_k\rvert}\Bigr)^3\Bigr\}.\tag{5.8}$$
If $\lvert d_k\rvert\le8L_2$, the left side is at most $7.2L_1\le\frac{4000}{512}L_1$. Let $\lvert d_k\rvert>8L_2$. (A) The $v_1$ with $\lvert\mathcal A(k_1)-\mathcal A(v_1)\rvert\ge\frac12\lvert d_k\rvert$ have $\lvert k_1-v_1\rvert\ge\frac{\lvert d_k\rvert L_1}{3.6L_2}\ge2.2L_1$ by (5.6); by 2.2 (iii) they contribute at most $46.7A\,L_1(L_2/\lvert d_k\rvert)^3\le1970\,L_1(L_2/\lvert d_k\rvert)^3$. (B) For the other $v_1$ let $y(v_1)=d_k+\mathcal A(k_1)-\mathcal A(v_1)$. Then $\lvert y(v_1)\rvert\ge\frac12\lvert d_k\rvert>4L_2$ and $\lvert k_2-v_2\rvert\ge0.99\lvert y(v_1)\rvert$, so $m((k_2-v_2)/L_2)\le1.05AL_2^4y(v_1)^{-4}$. By (5.7) the numbers $y(v_1)$ are strictly decreasing in $v_1$, and consecutive ones differ by at least $\gamma=\frac{5L_2}{6L_1}$. So the sum over (B) is at most
$$2.1AL_2^4\Bigl[\bigl(\tfrac{\lvert d_k\rvert}2\bigr)^{-4}+\frac1\gamma\int_{\lvert d_k\rvert/2}^\infty y^{-4}dy\Bigr]=2.1AL_2^4\lvert d_k\rvert^{-3}\Bigl[\frac{16}{\lvert d_k\rvert}+3.2\,\frac{L_1}{L_2}\Bigr]\le460\,L_1\Bigl(\frac{L_2}{\lvert d_k\rvert}\Bigr)^3,$$
as $\frac{16}{\lvert d_k\rvert}\le\frac2{L_2}\le2\frac{L_1}{L_2}$. This proves (5.8).

*Step 3.* *Let $\Sigma=\sum_{k\in J,\ \xi_k\in(\frac12\xi_-,2\xi_+)}\min\{1,(L_2/\lvert d_k\rvert)^3\}$. Then $\Sigma\le3.1\,\varepsilon N L_2\,\xi_+$.*
Let $x_i=\frac14\xi_+64^{-i}$, $i=0,\dots,i_1$, where $i_1$ is the least $i$ with $x_i\le4\xi_-$. The intervals $[\frac18x_i,8x_i]$ cover $(\frac12\xi_-,2\xi_+]$. We have $x_i\le s$, and $x_i\ge\frac1{16}\xi_-\ge\frac{5\cdot2^{-j}}{96\Lambda}\ge N^{-1/2}$ by the choice of $d_0$. If $\xi_k\in[\frac18x_i,8x_i]$ and $\lvert d_k\rvert\le hN$, then $\frac{k-z}N\in B(x_i,h)$. Since $\min\{1,(L_2/\lvert d_k\rvert)^3\}\le\sum_{m\ge0}8^{-m}1[\lvert d_k\rvert\le2^{m+3}L_2]$,
$$\Sigma\le\sum_i\sum_{m\ge0}8^{-m}\,\#\bigl\{k\in J:\tfrac{k-z}N\in B(x_i,h_m)\bigr\},\qquad h_m=\frac{2^{m+3}L_2}N\ge\frac LN .$$
If $h_m\le x_i^2$, (H$_a$) bounds the count by $\varepsilon N^2x_ih_m=2^{m+3}\varepsilon Nx_iL_2$; these $m$ contribute at most $11\,\varepsilon Nx_iL_2$. If $h_m>x_i^2$, the scaled band contains at most $(8x_iN+1)(2h_mN+1)\le27x_ih_mN^2$ lattice points; if $m_i$ is the least such $m$, these $m$ contribute at most $288\,x_iNL_2\,4^{-m_i}$, and $4^{-m_i}\le(8L_2/(x_i^2N))^2\le(2950\Lambda^2\theta)^2\le\frac\varepsilon{288}$, because $L_2\le\theta4^{-j}N$ and $x_i\ge\frac{5\cdot2^{-j}}{96\Lambda}$. Altogether $\Sigma\le12\varepsilon NL_2\sum_ix_i\le12\varepsilon NL_2\cdot\frac{\xi_+}4\cdot\frac{64}{63}$. ∎

*Step 4.* By (5.8) and Step 3, $\sum_{v_1\in V}\sum_{k\in J'(v_1)}w_{a,d}(k-v)^2\le4000L_1\Sigma\le1.24\cdot10^4\,\varepsilon L_1L_2N\xi_+$. Divide by $\lvert V\rvert L_1L_2$ and use $\lvert V\rvert\ge\frac{2^{-j}N}{3\Lambda}$, $\xi_+\le\frac{6\cdot2^{-j}}{5\lambda}$. This is (5.5).

**Conclusion of case (a).** By the choice of $\varepsilon$ the right side of (5.5) is at most $\frac{\tau^2}{20}$. So for every pair (5.3) there is $v_1\in V$ with $\delta(J'(v_1),v)\le\frac{\tau^2}{20}$, and by (5.1), (i)–(iii), $\delta(R\triangle S_v,v)\le\frac{\tau^2}{40}+\frac{\tau^2}{20}+\frac{\tau^2}{40}+\frac{\tau^2}{20}<\frac{\tau^2}4$. By Theorem X with the constant $\tau$ for matched edges, every pair (5.3) contributes at least $\frac14\cdot\frac\tau2$. With $M=X-d_0-2j_0$ the number of the pairs is $\sum_{0\le i\le M/2}(M-2i+1)\ge\frac{M^2}4$. Hence
$$\lVert R\rVert\ \ge\ \frac\tau{32}\,(\log_2N-O(1))^2\ \ge\ 10^{-3}\ln^2N\qquad\text{for large }N .\qquad\blacksquare$$

## 5.2 Case (b)

Let $\tau=0.017$, $\varepsilon=\tau^2/200$, and let $s,L$ be from (H$_b$). Let $\theta\in(0,1)$ with $14.4A(3\theta/s)^3\le\frac{\tau^2}{16}$. Let $v=(\lceil Np_{0,1}+z_1\rceil,\lceil Np_{0,2}+z_2\rceil)$ and $S=\{k:k_1\ge v_1,k_2\ge v_2\}$. Then $S\cap Q=\Omega_N$: a lattice point $k\in Q$ belongs to $\Omega_N$ if and only if $k_i\ge Np_{0,i}+z_i$ for both $i$. So the middle term of (5.1) is $0$. We use all pairs $(a,d)$ with $L\ln^2N\le2^a,2^d\le\theta N$ and $a,d\ge14$.
Let $T=sN-2$. Every $k\notin Q$, and every $k\in J$ with $\max_i\lvert k_i-v_i\rvert\ge T$, has $\max_i\lvert k_i-v_i\rvert\ge T\ge\frac{sN}3$, for large $N$. As in (i) above, these $k$ have together a density at most $14.4A(3\theta/s)^3\le\frac{\tau^2}{16}$.
For the $k\in J$ with $\max_i\lvert k_i-v_i\rvert<T$ use the layer-cake formula. For $0<\sigma<1$ the set $\{u:m(u/L)>\sigma\}$ is the interval $\lvert u\rvert<\ell_L(\sigma):=L(A/\sigma)^{1/4}$, and $\ell_L(\sigma)\ge2.5L$. For $\sigma_1,\sigma_2\in(0,1)$ put $\ell_i=\min\{\ell_{L_i}(\sigma_i),T\}$. The points $k\in J$ with $\lvert k_i-v_i\rvert<\ell_i$ satisfy $\lvert(\frac{k-z}N-p_0)_i\rvert\le(\ell_i+1)/N$, and $L\ln^2N\le\ell_i+1\le sN$; so by (H$_b$) their number is at most $\varepsilon(\ell_1+1)(\ell_2+1)$. Since $\int_0^1(\ell_L(\sigma)+1)\,d\sigma\le\frac12\bigl(\sum_um(u/L)+1\bigr)+1\le4L$, integration over $\sigma_1,\sigma_2$ gives
$$\delta\bigl(\{k\in J:\max_i\lvert k_i-v_i\rvert<T\},v\bigr)\le\frac1{L_1L_2}\,\varepsilon\cdot4L_1\cdot4L_2=16\varepsilon\le\frac{\tau^2}{12}.$$
So $\delta(R\triangle S,v)<\frac{\tau^2}4$, and every pair contributes at least $\frac14\cdot\frac\tau2$ in Theorem X. The number of pairs is at least $(\log_2N-O(\log\log N))^2$, so $\lVert R\rVert\ge\frac\tau8(\log_2N)^2(1-o(1))\ge10^{-3}\ln^2N$ for large $N$. ∎

**5.3 Other lattice directions.** If $U\in GL_2(\mathbb Z)$, then $\lVert U(R)\rVert=\lVert R\rVert$ and $U(\mathbb Z^2\cap(NW+z))=\mathbb Z^2\cap(NUW+Uz)$. A rational direction can be mapped to the horizontal one, so (a) applies to every $C^2$ arc with non-zero curvature that contains a point with a rational tangent direction, with the hypothesis read in the new coordinates; every such arc has infinitely many of these points. For (b) let the corner have sides along linearly independent $e,f\in\mathbb Z^2$, and let $M$ be the matrix with the columns $e,f$. Restriction to a coset $x+M\mathbb Z^2$ does not increase the norm (sheet, 1(c)), and $\{m:x+Mm\in NW+z\}=\mathbb Z^2\cap(NM^{-1}W+M^{-1}(z-x))$. The corner of $M^{-1}W$ is a quadrant.

---

# 6. Corollary Z: exponentially thin cusps

## 6.1 The hypothesis (H$_a$) for the disc

Let $p_0=(0,1)$, $r_0=\frac12$, $g(\xi)=(1-\xi^2)^{1/2}-1$; so $g''=-(1-\xi^2)^{-3/2}\in[-1.54,-1]$ on $[-\frac12,\frac12]$. Let $\Omega$ be the part of $Q_0=[-\frac12,\frac12]\times[\frac12,\frac32]$ below the arc, that is, $\Omega=D\cap Q_0$. In $Q_0$ the set $W$ coincides with $W_0$, and
$$W_0\triangle D\ \subset\ \bigcup_iC_i^\square,\qquad C_i^\square=\{(\xi,\eta):\lvert\xi-x_i\rvert\le\varphi(h_i),\ \lvert\eta-Y_i\rvert\le h_i\},$$
because $\varphi$ is increasing. *Claim: (H$_a$) holds.* Let $\varepsilon\in(0,1)$, $N^{-1/2}\le x\le s$, $\frac LN\le h\le x^2$, with $s$ and $L$ to be chosen. We bound the number $n_*$ of the $k\in J$ with $\frac{k-z}N\in B(x,h)$.

*Which cusps count.* By (C2) $\varphi(h_i)\le\varphi(\lvert x_i\rvert)\le e^{-4}\lvert x_i\rvert\le\frac{\lvert x_i\rvert}{50}$. So $C_i^\square$ meets $B(x,h)$ only if $x_i\in I_x:=[\frac x9,9x]$. For such $i$, $N(C_i^\square\cap B(x,h))+z$ has at most $2N\varphi(h_i)+1$ lattice columns, with at most $2N\min\{h,h_i\}+1$ points in each.

*Tiny cusps* ($h_i<\frac1N$). For $(\xi,\eta)\in C_i^\square$ we have $\lvert\eta-1-g(\xi)\rvert\le h_i+\lvert g(\xi)-g(x_i)\rvert\le h_i+\varphi(h_i)<\frac2N$. So all lattice points of all tiny cusps in $B(x,h)$ lie within the vertical distance $2$ of the scaled arc: at most $5(8xN+1)\le45xN$ points.

*The other cusps.* Let $2^{-l-1}<h_i\le2^{-l}$, $l\ge6$; then $\varphi(h_i)\le2^{-l}e^{-2^l}$. By (C2) $h_i\le x_i\le9x$, so $2^l>\frac1{18x}$; and $2^{-l}\ge h_i\ge\frac1N$. By (C1) at most $K(18x2^l+l+2)$ of these cusps have $x_i\in I_x$. As $2N\min\{h,h_i\}+1\le3N\min\{h,2^{-l}\}$,
$$n_*\le45xN+\sum_{l:\,1/(18x)<2^l\le N}K(18x2^l+l+2)\bigl(2N2^{-l}e^{-2^l}+1\bigr)\,3N\min\{h,2^{-l}\}.$$
The product of $18x2^l$ and $2N2^{-l}e^{-2^l}$ contributes at most $108KxhN^2\sum_{2^l>1/(18x)}e^{-2^l}\le216KxhN^2e^{-1/(18x)}$. The product of $18x2^l$ and $1$ contributes at most $54KxN\sum_l2^l\min\{h,2^{-l}\}\le54KxN(3+\log_2(hN))$. The product of $l+2$ and $2N2^{-l}e^{-2^l}$ contributes at most $6KhN^2\sum_l(l+2)2^{-l}e^{-2^l}\le12KhN^2e^{-1/(18x)}$, since $(l+2)2^{-l}\le1$. The product of $l+2$ and $1$ contributes at most $3KNh(\log_2(4N))^2$. Therefore
$$\frac{n_*}{N^2xh}\le\frac{45}{hN}+216Ke^{-1/(18x)}+\frac{54K(3+\log_2(hN))}{hN}+\frac{12Ke^{-1/(18x)}}x+\frac{3K(\log_2(4N))^2}{Nx}.$$
The second and the fourth terms tend to $0$ as $x\to0$; choose $s\le\frac1{128}$ so that together they are at most $\frac\varepsilon2$ for $x\le s$. Since $hN\ge L$ and $Nx\ge N^{1/2}$, the other three terms are at most $\frac\varepsilon2$ if $L$ is large and $N\ge L$. This is (H$_a$). By Theorem Y(a), $W$ satisfies (N) with the constant $c_*$. ∎

*Example of data.* The cusps of length $2^{-l}$ at the points $(m+\theta_l)2^{-l}$ with $2^{-l}\le\lvert x\rvert<\frac14$ satisfy (C2). In an interval $I'$ at most $\sum_{2^l\le1/s}(\lvert I'\rvert2^l+1)\le\frac{2\lvert I'\rvert}s+\log_2\frac2s$ of them have length $\ge s$. So (C1) holds with $K=2$.

## 6.2 Relation to the earlier results (discussion, not used)

Take cusps, inwards and outwards, attached at a dense set of points of the whole circle and at all scales, with (C1), (C2) near the top point. If the outward cusps are long enough, every exposed point of $\overline W$ is a tip of a cusp: the tip of a cusp of length $h$ at the angle $\phi$ covers the directions at distance less than about $\sqrt{2h}$ from $\phi$, so finitely many cusps suffice for this. Near a tip thin sections are frequent, so items (ii), (iii) of the sheet do not apply there. The set $W\triangle D$ has positive area, so item (iv) does not allow a comparison with the disc. The bases of outward cusps give corners of the complement, but smaller cusps are attached near them at all scales, and the directions of their sides are in general not rational. I did not check all criteria of the sheet for all data; the point of Corollary Z is that a single place with thin junk decides.

The condition (C2) says that near the top point the cusps are not longer than their distance from it. Some condition of this kind is needed for the present method, because the slopes that match the boxes accumulate at points of the arc with rational tangent directions, and long cusps could be attached near all of these (countably many) points. For almost every point $q$ of the circle, every family of cusps around the whole circle with the analogue of (C1) satisfies $h_i\le C\lvert x_i-q\rvert\log^2\frac1{\lvert x_i-q\rvert}$ near $q$ (Borel–Cantelli), and the proof in 6.1 works with this weaker form of (C2); but a point with a rational tangent direction is needed.

## 6.3 The corner version

*Let $\Omega$ be the unit square, and attach vertical exponentially thin cusps to its lower side at the points $x_i\in(0,\frac14)$, and horizontal ones to its left side at the heights $y_i\in(0,\frac14)$, inwards or outwards, with lengths $h_i\le\frac1{64}$, such that $h_i\le x_i$, respectively $h_i\le y_i$, and (C1) hold. Every bounded $W$ that coincides with this set in the square $[-\frac12,\frac12]^2$ satisfies (N) with the constant $c_*$.* Proof: apply Theorem Y(b) at $p_0=(0,0)$. The count of 6.1 for the cusps on the lower side in a rectangle $\lvert\xi\rvert\le\ell_1$, $\lvert\eta\rvert\le\ell_2$ (cusps with $x_i\le1.02\ell_1$, hence $h_i\le1.02\ell_1$) gives, divided by $N^2\ell_1\ell_2$, at most a constant times
$$\frac1{\ell_1N}+\frac1{\ell_2N}+Ke^{-1/(3\ell_1)}+\frac{K(3+\log_2(\ell_2N))}{\ell_2N}+\frac{Ke^{-1/(3\ell_1)}}{\ell_1}+\frac{K(\log_2(4N))^2}{\ell_1N}.$$
This is small for $\ell_1,\ell_2\le s$ small and $\ell_1N,\ell_2N\ge L\ln^2N$ with $L$ large. The cusps on the left side are symmetric. ∎ (The lattice part of Theorem Y(b) is Theorem B of `lattice-lebesgue`; what is new here is only the verification for cusps at all scales.)

---

# 7. Why the general case is out of reach, and what a counterexample has to look like now

## 7.1 Fibres and cosets alone do not give more than $\ln N$ [failed]

I tried to prove $\lVert R\rVert/\ln N\to\infty$ for every $R$ with $Q_N\subset R\subset[-CN,CN]^2$ (at present this is known only under an unrefereed inverse theorem, see the sheet). Suppose $\lVert R\rVert\le K\ln N$. In direction $e_1$ let the junk columns to the left of $Q_N$ be ordered from the left. Restrict to the cosets $\mathbb Z\times(r+q\mathbb Z)$, $q\le N^{1/2}$. Hanson's fibre inequality for the coset shows that at least $\sigma N$ junk columns, $\sigma=\sigma(K,C)$, meet every residue class $r$ mod $q$. For a chain of moduli $q_i=N^{i\delta}$, $i\le\frac1{2\delta}$, let $F_i$ be the set of the columns that meet a fixed proportion of the classes mod $q_i$. Then $F_0\supset F_1\supset\dots$ and $\lvert F_i\rvert\ge\frac\sigma2N$. At a level with $\lvert F_i\rvert\ge(1-\eta)\lvert F_{i-1}\rvert$ the coset mod $q_{i-1}$ contributes about $\delta\ln N\cdot\ln\frac1\eta$ to the fibre sum. But such a level exists only if $\eta\gtrsim\delta$ (there are $\frac1{2\delta}$ levels, and the sizes can shrink geometrically). So the best gain is about $\delta\ln\frac1\delta\cdot\ln N=O(\ln N)$. The method cannot see that many different levels are active in different cosets, because norms of different cosets do not add. I see no way around this without new information on one-dimensional sets of norm $O(\log N)$.

## 7.2 What Theorem X says about a counterexample

Let $R_N$ be sets with $Q_N\subset R_N\subset[-CN,CN]^2$ and $\lVert R_N\rVert=o(\ln^2N)$. By Theorem X, for every fixed $U\in GL_2(\mathbb Z)$ and all but $o(\ln^2N)$ of the pairs $14\le a,d\le\log_2N$, the following holds: at every $v\in\mathbb Z^2$, $UR_N$ differs from every quadrant and from every matched edge at $v$ by a set of weighted density at least $10^{-4}$. (Otherwise at least a fixed proportion of the pairs would contribute at least a constant each.) For a set $NW$ this means: near every $C^2$ boundary arc with non-zero curvature that contains a point with a rational tangent, for all but $o(\ln^2N)$ of the pairs that fit the arc ($d+2(a-d)\le\log_2(\theta N)$ with a small $\theta$), at every place of the arc whose tangent matches the pair, the junk has a weighted density of at least $5\cdot10^{-5}$ in the window of the pair (Lemma E, with the tangent as the model, and the estimates (i), (ii) of 5.1). The same holds at every corner with rational sides. Exponentially thin cusps never have positive density at small scales. So the "model case" of the sheet is not the hard case. The hard case is junk of positive density at all scales near every such place, for example quasi-periodic halos with several frequencies, or fractal sets that are neither John domains nor thin.

## 7.3 The smallest missing statement

By Fact F of `lattice-lebesgue`, fractional functions $f$ with $1_{Q_N}\le f\le1_{[-CN,CN]^2}$ can have norm $O(1)$. So a proof has to use that $R$ is a set, and not only through $L^2$ norms on frequency boxes. In Theorem X this happens only through the exact models. The smallest missing statement that I can formulate is still the one from the third round of `lattice-lebesgue` (ML-B for sets of norm $\le A\ln^2N$, with frames and frequency centres that depend on the set), or a direct lower bound for perturbations of a quadrant by a set of positive density at every scale. Here I have no idea that would settle it. I consider the general case out of reach at present.

---

# 8. Literature and credit

- Conjecture: F. Nazarov, in E. R. Liflyand, Online J. Anal. Comb. 1 (2006), #5, Section 4.2.
- Multiscale localization: Theorem A, Lemma Q, Lemma W and Theorem B (quadrants) are from `targets/lattice-lebesgue/constructor_B.md` (verified; version 3 of the paper). New here: matched edges (Lemma E), Theorem X with edges, the averaging over the arc and Theorem Y, Corollary Z.
- Localization at a vertex of a polygon: G. Travaglini, Colloq. Math. 65 (1993), 103–116. Curved boundary pieces without junk give power growth: E. Liflyand, A. G. Ramm, A. I. Zaslavsky, J. Fourier Anal. Appl. 2 (1996), 287–301. Neither gives a bound that is stable under junk of positive density.
- Items (ii)–(iv) of the sheet: `targets/quasiperiodic-halos/` (verified).
- Novelty: searches of this day (02:20 and 03:26 PT, recorded in the sheet's openness block and in `quasiperiodic-halos/AUDIT.md`) found no lower bound of order $\ln^nN$ for non-convex sets beyond these. New as far as I can tell: Lemma E, Theorem X with edges, Theorem Y, Corollary Z.

# 9. Where an auditor should attack

1. **Lemma E**: (3.3) and the claim that the lattice structure of a slanted edge costs only $O(1)$ per column (3.1), so $O(1/L_2)$ on the box.
2. **5.1, Step 2**: the bound (5.8), in particular case (B) with the monotone sequence $y(v_1)$, and the use of (5.7) for all $v_1\in V$.
3. **5.1, Step 3**: the covering by bands, the use of (H$_a$) only for $h_m\le x_i^2$ and $x_i\ge N^{-1/2}$, and the trivial count otherwise.
4. **Order of constants** in 5.1: $\varepsilon$ depends on $\lambda,\Lambda$ only; $s,L$ on $\varepsilon$; $\theta$ on all of these; $d_0$ on $\theta$; $j_0$ on $s$.
5. **6.1**: the count for cusps of all scales, in particular the terms from the logarithm in (C1).
6. **5.0**: inside $Q$, $R\triangle\Omega_N=J_{N,z}$; outside $Q$ nothing is assumed.

# 10. Proposed text for the sheet

```latex
\item[(x)] \emph{One boundary piece is enough, up to thin junk ($n=2$).} Let $W\subset\R^2$ be bounded. Suppose that near one point $p_0$ the set $W$ agrees with one side of a $C^2$ arc with non-zero curvature that has a rational tangent direction at $p_0$, or with a corner with rational sides, up to junk whose density in thin bands along the arc (respectively in rectangles at the corner) tends to $0$ at small scales, uniformly in $N$ and in the translation. Then $W$ satisfies (N) with an absolute constant. Away from $p_0$ the set $W$ may be arbitrary, and $p_0$ need not be an exposed point. In particular (N) holds for a disc with exponentially thin cusps, inwards and outwards, attached at a dense set of points of the circle and at all scales, if near one point with a rational tangent direction the lengths of the cusps are at most their distances from that point. So thin cusps are never an obstruction; a counterexample needs junk of positive density at most scales near every such arc and corner. \emph{Method:} the frequency boxes $\{\|t_1\|\asymp2^{-a},\|t_2\|\asymp2^{-b}\}$ of the multiscale localization also see a straight edge of slope $\asymp2^{b-a}$; a curved arc has all slopes near a point with rational tangent, and the position on the arc can be averaged so that thin junk costs little.
```

## Errata after the audit (22 December 2026, PT)

The text above is unchanged (its md5 was 8b3ed4a9abb4dc1fe786b1c478387e7a). Items 1–4 are the fixes F1–F4 of `audit_hostile_A.md`, Section 4; items 5–7 come from `blind_reconstruction_A.md` and from the third reading. No statement and no proof changes. Section 10 is superseded by the sheet N223, items (x) and (xi).

1. (F1, scope; status, Section 10) Corollary Z needs (C1) and (C2). "So thin cusps are never an obstruction" is an overclaim. Read: exponentially thin cusps with (C1), (C2) are not an obstruction.
2. (F2; 6.2) "but a point with a rational tangent direction is needed" is not true. For a disc with such cusps item 5 below works at every point of the circle at which the analogue of (C2) holds.
3. (F3, credit; 1.2, Section 8) Theorem Y(b) is Theorem B of `lattice-lebesgue/constructor_B.md` (sheet, item (ix)(c)) with a geometric hypothesis.
4. (F4; Section 10) "junk whose density in thin bands tends to 0 at small scales, uniformly in N and in the translation" must be replaced by (H_a) and (H_b); the ranges of x, h and ℓ_1, ℓ_2 matter.
5. (Corollary Z, much more is true) Under (C1) and (C2) the norm for the disc is at least cK^{−1/2}N^{1/2}(ln N)^{−3/2} for large N, by the classical method for curved boundaries (`blind_reconstruction_A.md`, 8.2). So the disc is not a good illustration of Theorem Y(a).
6. (Theorem Y(b), shorter and better) Hardy's test function in each variable gives a proof in a few lines with every constant below π^{−2} (`blind_reconstruction_A.md`, 8.1; sheet, proof of (x)(b)).
7. (Constants) Lemma E holds with 0.048 and the quadrant bound with 0.0486 (`blind_reconstruction_A.md`, Section 2).
