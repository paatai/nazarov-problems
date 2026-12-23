Curated by Paata Ivanisvili

# Blind statements (problem N223, slug lattice-lebesgue-general-2)

Only definitions, hypotheses and conclusions. No proof ideas. (Key lemmas for a second level are in `blind_hints_A.md`.)

## Definitions

$e(t)=e^{2\pi it}$; $\lVert t\rVert$ is the distance from $t$ to $\mathbb Z$; $\mathbb T=\mathbb R/\mathbb Z$. For a finite $R\subset\mathbb Z^2$ let $\lVert R\rVert=\int_{\mathbb T^2}\lvert\sum_{k\in R}e(k\cdot t)\rvert\,dt$. A bounded set $W\subset\mathbb R^2$ satisfies **(N) with the constant $c$** if there is $N_0$ such that $\lVert\mathbb Z^2\cap(NW+z)\rVert\ge c\ln^2N$ for all real $N\ge N_0$ and all $z\in\mathbb R^2$.

$\beta(x)=8(1-8\lvert x\rvert)_+$; $\hat\beta(\xi)=\int\beta(x)e(-\xi x)\,dx=\bigl(\frac{\sin(\pi\xi/8)}{\pi\xi/8}\bigr)^2$. For integers $a,d\ge1$: $L_1=2^a$, $L_2=2^d$, $w_{a,d}(k)=\hat\beta(k_1/L_1)\hat\beta(k_2/L_2)$ for $k\in\mathbb Z^2$; $S_a=\{t\in\mathbb T:2^{-a-1}\le\lVert t\rVert<2^{-a}\}$, $D_{a,d}=S_a\times S_d$. For $E\subset\mathbb Z^2$ and $v\in\mathbb Z^2$: $\delta_{a,d}(E,v)=\frac1{L_1L_2}\sum_{k\in E}w_{a,d}(k-v)^2$.

*Models at $v\in\mathbb Z^2$ for $(a,d)$.* A **quadrant** is a set $\{k\in\mathbb Z^2:\sigma_1(k_1-v_1)\ge0,\sigma_2(k_2-v_2)\ge0\}$, $\sigma_i\in\{1,-1\}$. A **matched edge** is a set $\{k\in\mathbb Z^2:k_2-v_2\ge y_0+\alpha(k_1-v_1)\}$ or its complement in $\mathbb Z^2$, where $\lvert y_0\rvert\le1$ and $\frac56\le\lvert\alpha\rvert\frac{L_1}{L_2}\le\frac65$.

*Junk.* For $p_0\in\mathbb R^2$, $0<r_0\le1$, $Q_0=p_0+[-r_0,r_0]^2$, $\Omega\subset Q_0$, $W\subset\mathbb R^2$, $N\ge1$, $z\in\mathbb R^2$: $J_{N,z}=\{k\in\mathbb Z^2:\frac{k-z}N\in Q_0\cap(W\triangle\Omega)\}$.

## Lemma E

If $a,d\ge14$ and $S$ is a matched edge at $v$ for $(a,d)$, then $\displaystyle\int_{D_{a,d}}\Bigl\lvert\sum_{k\in S}w_{a,d}(k-v)e(k\cdot t)\Bigr\rvert dt\ge0.035$.

## Theorem X

Let $R\subset\mathbb Z^2$ be finite, $P$ a finite set of pairs $(a,d)$ with $a,d\ge14$; for each $(a,d)\in P$ let $v_{a,d}\in\mathbb Z^2$ and $S_{a,d}$ a quadrant or a matched edge at $v_{a,d}$ for $(a,d)$. Then
$$\lVert R\rVert\ge\frac14\sum_{(a,d)\in P}\Bigl[\tau(S_{a,d})-\delta_{a,d}(R\triangle S_{a,d},v_{a,d})^{1/2}\Bigr]_+,$$
where $\tau=0.017$ for quadrants and $\tau=0.035$ for matched edges.

## Theorem Y

Let $W\subset\mathbb R^2$ be bounded, $p_0\in\mathbb R^2$, $0<r_0\le1$. In both cases $W$ satisfies (N) with the absolute constant $10^{-3}$.

**(a)** Let $g\in C^2[-r_0,r_0]$, $g(0)=g'(0)=0$, $0<\lambda\le\lvert g''\rvert\le\Lambda$, and let $\Omega$ be one of $\{p_0+(\xi,\eta)\in Q_0:\eta>g(\xi)\}$, $\{p_0+(\xi,\eta)\in Q_0:\eta<g(\xi)\}$. For $x,h>0$ let $B(x,h)=\{p_0+(\xi,\eta):\frac x8\le\xi\le8x,\lvert\eta-g(\xi)\rvert\le h\}$. Assume: for every $\varepsilon>0$ there are $s\in(0,\frac{r_0}{64}]$, $L\ge1$ with
$$\#\{k\in J_{N,z}:\tfrac{k-z}N\in B(x,h)\}\le\varepsilon N^2xh\quad\text{for all }N\ge L,\ z\in\mathbb R^2,\ N^{-1/2}\le x\le s,\ \tfrac LN\le h\le x^2 .$$

**(b)** Let $\Omega=\{p_0+(\xi,\eta)\in Q_0:\xi\ge0,\eta\ge0\}$. Assume: for every $\varepsilon>0$ there are $s\in(0,\frac{r_0}4]$, $L\ge1$ with
$$\#\{k\in J_{N,z}:\lvert(\tfrac{k-z}N-p_0)_i\rvert\le\ell_i,\ i=1,2\}\le\varepsilon N^2\ell_1\ell_2\quad\text{for all }N\ge L,\ z\in\mathbb R^2,\ \tfrac{L\ln^2N}N\le\ell_1,\ell_2\le s .$$

## Corollary Z

Let $\varphi(t)=te^{-1/t}$, $t>0$. Let $(x_i,h_i,\epsilon_i)_{i\in I}$ be countably many data with $0<\lvert x_i\rvert<\frac14$, $0<h_i\le\frac1{64}$, $\epsilon_i\in\{1,-1\}$, such that for some $K\ge1$

- (C1) $\#\{i:x_i\in I',h_i\ge s\}\le K\bigl(\frac{\lvert I'\rvert}s+\log_2\frac2s\bigr)$ for every interval $I'\subset\mathbb R$ and $0<s\le1$;
- (C2) $h_i\le\lvert x_i\rvert$ for all $i$.

Let $Y_i=(1-x_i^2)^{1/2}$, $C_i=\{(\xi,\eta):0<\epsilon_i(\eta-Y_i)<h_i,\lvert\xi-x_i\rvert<\varphi(h_i-\epsilon_i(\eta-Y_i))\}$, $D=\{\lvert x\rvert<1\}\subset\mathbb R^2$, $W_0=(D\cup\bigcup_{\epsilon_i=1}C_i)\setminus\bigcup_{\epsilon_i=-1}\overline{C_i}$. Then every bounded $W\subset\mathbb R^2$ with $W\cap Q_*=W_0\cap Q_*$, $Q_*=(0,1)+[-\frac12,\frac12]^2$, satisfies (N) with the constant $10^{-3}$.

**Corner version.** Let $\Omega=[0,1]^2$. Attach to it vertical cusps with bases at the points $(x_i,0)$ of the lower side and horizontal cusps with bases at the points $(0,y_i)$ of the left side, outwards or inwards, of the same shape as above (width $\varphi$ of the distance to the tip) and with lengths $h_i\le\frac1{64}$, such that $x_i,y_i\in(0,\frac14)$, $h_i\le x_i$, respectively $h_i\le y_i$, and (C1) holds for the points on each side. Every bounded $W$ that coincides with the resulting set in $[-\frac12,\frac12]^2$ satisfies (N) with the constant $10^{-3}$.
