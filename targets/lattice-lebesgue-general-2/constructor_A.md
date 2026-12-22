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

@@PART2@@
