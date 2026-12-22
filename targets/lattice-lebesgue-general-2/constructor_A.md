Curated by Paata Ivanisvili

# N223. One boundary piece is enough, up to thin junk: Nazarov's lower bound for planar sets with exponentially thin cusps at all places and scales

Constructor A, 22 December 2026, started 04:17 PT, this version @@TIME@@ PT. Problem: lower bound $c\ln^nN$ for the Lebesgue constants of dilates of bounded sets with interior points (conjecture of F. Nazarov, recorded by E. R. Liflyand, Online J. Anal. Comb. 1 (2006), #5, Section 4.2).

**Status: PARTIAL.** *Proved:* in the plane, a bounded set $W$ satisfies the bound $c_*\ln^2N$, with an absolute constant, for all large real $N$ and all translates of $NW$, as soon as it agrees near **one** boundary point with one side of a curved arc, or with a right-angled corner with sides along the lattice axes, **up to junk of small lattice density** in thin bands along the arc, respectively in rectangles at the corner (Theorem Y). Away from that point $W$ is arbitrary; the point need not be exposed; the arc may be concave or convex. The new tool is a lemma that certifies straight edges of any slope on the frequency boxes of the project's multiscale localization (Lemma E, Theorem X). *Consequence:* a disc with exponentially thin cusps, inwards and outwards, attached at a dense set of points and at all scales, satisfies the conjecture (Section 6). This settles, for bases with a curved arc or such a corner, the model case that the sheet and version 4 of the paper name as open. *Not claimed:* the conjecture for general $W$, or the lattice statement (Q*$_2$). I am convinced that the general case is out of reach with the present methods; Section 7 says exactly why, and what a counterexample has to look like now.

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
$$\lVert R\rVert\ \ge\ \frac14\sum_{(a,d)\in P}\Bigl[0.017-\delta_{a,d}\bigl(R\triangle S_{a,d},v_{a,d}\bigr)^{1/2}\Bigr]_+ .$$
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

Apply Theorem A to $f=1_R$ with the given centres $v_{a,d}$ for $(a,d)\in P$ and arbitrary centres for the other pairs, and omit the latter. Let $(a,d)\in P$, $v=v_{a,d}$, $S=S_{a,d}$, $w=w_{a,d}(\cdot-v)$. As $w\in\ell^1$, $\sum_{k\in R}w(k)e(k\cdot t)=\sum_{k\in S}w(k)e(k\cdot t)+\sum_{k\in R\triangle S}\pm w(k)e(k\cdot t)$. The integral over $D_{a,d}$ of the modulus of the first sum is at least $0.017$, by 2.3 for a quadrant and by Lemma E for a matched edge. By the Cauchy–Schwarz inequality and Parseval's identity the integral over $D_{a,d}$ of the modulus of the second one is at most
$$\lvert D_{a,d}\rvert^{1/2}\Bigl(\sum_{k\in R\triangle S}w(k)^2\Bigr)^{1/2}=\delta_{a,d}(R\triangle S,v)^{1/2}.\qquad\blacksquare$$

@@PART3@@
