# Constructor A — two-point-bellman (N209 = P120-Q4)

Status: first pass, written 2026-12-07 (§§0–11). All [proved] items are self-checked only; hostile audit and blind
reconstruction pending. The computer-assisted item §8(3a) has an interval-arithmetic certificate.

## 0. Results in one paragraph
The answer to Q (NOTE.md §2) is **negative**, in the strongest form: there is a continuous (even real-analytic) obstacle
$\widetilde O$ for which the cube inequality holds with a finite explicit $F$, but **no** real-valued function $M\ge\widetilde O$
satisfies (29) at all (Theorem A). There is also a version where the cube bound is sharp and attained, and every two-point
supersolution exceeds it at one point by $1/16$ (Theorem B). Most strikingly, the source's own motivating example fails: for the
$L^1$-Poincaré obstacle $|x|-\Lambda y$ the cube bound $|\mathbb Ef|$ is attained by constants (for $\Lambda\ge\pi/2$, by
Ben-Efraim–Lust-Piquard), yet no real-valued $M$ satisfies (29) above it, for any $\Lambda$ (Theorem D, §9). For $\Lambda=\pi/2$ the
proof is an explicit 10-level tree of dyadic moves and split moves ($a=0$, $b=y$), worth $\frac{13}4-\pi>0$, followed by scaling. Theorems A and B use the following mechanism: (29) at $b=0$ is the dyadic
condition (25), so a two-point supersolution also certifies the dyadic square-function inequality, while on the cube
$\mathbb E|\nabla f|^2$ exceeds $\mathrm{Var} f$ by at least the squared norm of the part of $f$ of degree at least 2, and the
degree-1 part of $f$ has a symmetric distribution. For the second half of the question ("the right Bellman function") we
identify the least two-point supersolution exactly (Theorem C). It is the value function of a relaxed cube problem in which
each $\partial_jf$ is replaced by any $G_j$ with the same conditional expectation given $x_1,\dots,x_j$. The dyadic square
function and the cube gradient are the two extreme members of this class.

## 1. Conventions
- $\{-1,1\}^n$ with uniform measure, $\mathbb E$; $S_j$ flips coordinate $j$; $\partial_jf=\frac12(f-f\circ S_j)$;
  $|\nabla f|^2=\sum_{j=1}^n(\partial_jf)^2$. Walsh functions $w_S(x)=\prod_{j\in S}x_j$, $f=\sum_S\hat f(S)w_S$.
- Filtration $\mathcal F_j=\sigma(x_1,\dots,x_j)$, $\mathcal F_0$ trivial. Martingale differences $d_jf=\mathbb E[f|\mathcal F_j]-\mathbb E[f|\mathcal F_{j-1}]$.
- Finite dyadic martingale: $g:[0,1)\to\mathbb R$ constant on the dyadic intervals of some rank $N$; $g_k=\mathbb E[g|\mathcal D_k]$;
  $S(g)^2=\sum_{k=0}^{N-1}(g_{k+1}-g_k)^2$. (Identifying $t=\sum_k 2^{-k}\frac{1-x_k}2$, a finite dyadic martingale of rank $N$ is the same
  as a function on $\{-1,1\}^N$ with the filtration $\mathcal F_k$, and $S(g)^2=\sum_k(d_kg)^2$.)
- (25): $2U(p,q)\ge U(p+a,\sqrt{a^2+q^2})+U(p-a,\sqrt{a^2+q^2})$ for $p,a\in\mathbb R,q\ge0$.
- (29): $2M(x,y)\ge M(x+a,\sqrt{a^2+(y+b)^2})+M(x-a,\sqrt{a^2+(y-b)^2})$ for $x,a,b\in\mathbb R,y\ge0$.
  (29) with $b=0$ is (25) with $(p,q)=(x,y)$.

## 2. Lemma 1 (structure of two-point supersolutions)  [proved]
Let $\widetilde O:\mathbb R\times[0,\infty)\to\mathbb R$ be continuous (local boundedness from below suffices) and let
$M:\mathbb R\times[0,\infty)\to(-\infty,+\infty]$ satisfy $M\ge\widetilde O$ and (29) (sums in $(-\infty,+\infty]$).
(a) For each $x$, either $M(x,\cdot)\equiv+\infty$, or $M(x,\cdot)$ is real-valued, and then $t\mapsto M(x,|t|)$ is concave on
$\mathbb R$. In particular it is continuous and non-increasing in $y\ge0$. If $M(\cdot,0)<\infty$, $M$ is real-valued.
(b) (vector form) For $N\ge1$, $\mathbf y,\mathbf b\in\mathbb R^N$, $x,a\in\mathbb R$:
$\frac12[M(x+a,\sqrt{a^2+\|\mathbf y+\mathbf b\|^2})+M(x-a,\sqrt{a^2+\|\mathbf y-\mathbf b\|^2})]\le M(x,\|\mathbf y\|)$.
(c) For every finite dyadic martingale $g$: $\int_0^1\widetilde O(g,S(g))\le\int_0^1M(g,S(g))\le M(\int_0^1g,0)$.
Only (25) is used in (c).

*Proof.* (a) Fix $x$ and put $\varphi(t)=M(x,|t|)$, $t\in\mathbb R$. For $t\ge0$ and $h\in\mathbb R$, (29) with $(y,a,b)=(t,0,h)$ reads
$2\varphi(t)\ge\varphi(t+h)+\varphi(t-h)$. For $t<0$ apply this at $-t$ and use evenness:
$\varphi(-t\pm h)=\varphi(t\mp h)$. So $2\varphi(t)\ge\varphi(t+h)+\varphi(t-h)$ for all $t,h$. With $t=h=s/2$:
$2\varphi(s/2)\ge\varphi(s)+\varphi(0)$, and $\varphi>-\infty$. So $\varphi(0)=+\infty$ forces $\varphi(s/2)=+\infty$ for every $s$,
i.e. $\varphi\equiv+\infty$. Conversely, $t=0$, $h=s$ gives $2\varphi(0)\ge\varphi(s)+\varphi(-s)=2\varphi(s)$, so
$\varphi(s)=+\infty$ for some $s$ forces $\varphi(0)=+\infty$. Hence
either $\varphi\equiv+\infty$ or $\varphi$ is real-valued. In the real-valued case, $\varphi$ is midpoint concave, and
$\varphi\ge\widetilde O(x,|\cdot|)$ is bounded below on bounded intervals. By the Bernstein–Doetsch theorem (a midpoint-convex
function on an open interval that is bounded above on a nonempty open subinterval is convex and continuous; see M. Kuczma,
*An Introduction to the Theory of Functional Equations and Inequalities*, 2nd ed., Thm. 6.4.2), applied to $-\varphi$ on
$(-R,R)$ for every $R$, $\varphi$ is concave on $\mathbb R$. An even concave function is non-increasing on $[0,\infty)$: for
$0\le y_1<y_2$ write $y_1=\lambda y_2+(1-\lambda)(-y_2)$ with $\lambda=\frac{y_1+y_2}{2y_2}\in[\frac12,1]$, so
$\varphi(y_1)\ge\lambda\varphi(y_2)+(1-\lambda)\varphi(-y_2)=\varphi(y_2)$. The last sentence of (a) is the dichotomy.
(b) Put $u_\pm=\|\mathbf y\pm\mathbf b\|$, $Y=\frac{u_++u_-}2$, $B=\frac{u_+-u_-}2$, so $Y\pm B=u_\pm$ and, by the triangle
inequality, $Y\ge\|\mathbf y\|$. (29) at $(x,Y)$ with $(a,B)$ gives $\frac12[\dots]\le M(x,Y)$, and $M(x,Y)\le M(x,\|\mathbf y\|)$ by
(a). (In the case $M(x,\cdot)\equiv+\infty$ there is nothing to prove.)
(c) If $M(\int g,0)=+\infty$ there is nothing to prove. Otherwise let $g$ have rank $N$, and put $S_0=0$ and
$S_k^2=\sum_{j<k}(g_{j+1}-g_j)^2$, which is constant on rank-$k$ intervals. On a rank-$k$ interval $I$ we have $g_k\equiv p$ and
$S_k\equiv q$. On its children $I_\pm$, $g_{k+1}\equiv p\pm a$ for some $a$ (because $g_k$ is the average of $g_{k+1}$ over the two
children) and $S_{k+1}\equiv\sqrt{q^2+a^2}$. Hence, by (25),
$\frac1{|I|}\int_IM(g_{k+1},S_{k+1})=\frac12[M(p+a,\sqrt{q^2+a^2})+M(p-a,\sqrt{q^2+a^2})]\le M(p,q)=\frac1{|I|}\int_IM(g_k,S_k)$.
Summing over $I$ and iterating from $k=N-1$ down to $0$ gives $\int M(g_N,S_N)\le\int M(g_0,S_0)=M(\int g,0)$, and
$\widetilde O\le M$ finishes. $\square$

Remark. (a) shows that the footnote's extra requirement ("$M$ decreasing in $y$") is automatic. No smoothness is needed.

## 3. Lemma 2 (Fourier structure)  [proved]
For $f:\{-1,1\}^n\to\mathbb R$ write $f=x_0+V+R$ with $x_0=\hat f(\emptyset)=\mathbb Ef$, $V=\sum_j\hat f(\{j\})x_j$,
$R=\sum_{|S|\ge2}\hat f(S)w_S$. Then
(i) $\mathbb E|\nabla f|^2=\sum_S|S|\hat f(S)^2$, hence $\mathbb E f^2-\mathbb E|\nabla f|^2=x_0^2-\sum_{|S|\ge2}(|S|-1)\hat f(S)^2\le x_0^2-\mathbb ER^2$;
(ii) $V(-x)=-V(x)$, so $\mathbb E\,\Gamma(V)=\mathbb E\,\Gamma(-V)$ for every $\Gamma:\mathbb R\to[-\infty,\infty)$.
*Proof.* $\partial_jw_S=w_S$ if $j\in S$ and $0$ otherwise, so $\partial_jf=\sum_{S\ni j}\hat f(S)w_S$ and
$\mathbb E(\partial_jf)^2=\sum_{S\ni j}\hat f(S)^2$ (Parseval). Summing over $j$ gives (i), with
$\mathbb Ef^2=\sum_S\hat f(S)^2$ and $|S|-1\ge1$ for $|S|\ge2$. For (ii), $x\mapsto-x$ preserves the uniform measure and $V$ is odd. $\square$

## 4. Lemma 3 (master upper bound for $\widetilde O=\phi(x)-y^2$)  [proved]
Let $\phi:\mathbb R\to\mathbb R$, $\psi(t)=\phi(t)-t^2$, $\Psi(s)=\sup_{r\in\mathbb R}[\psi(s+r)-r^2]\in(-\infty,+\infty]$, and
$\Theta_x(v)=\frac12[\Psi(x+v)+\Psi(x-v)]$. Then for all $n$ and all $f$ with $\mathbb Ef=x$:
$$\mathbb E[\phi(f)-|\nabla f|^2]\le x^2+\sup_{v\ge0}\Theta_x(v).$$
*Proof.* By Lemma 2(i), $\mathbb E[\phi(f)-|\nabla f|^2]=\mathbb E\psi(f)+\mathbb Ef^2-\mathbb E|\nabla f|^2\le x^2+\mathbb E[\psi(f)-R^2]$.
Pointwise, $\psi(x+V+R)-R^2\le\Psi(x+V)$. By Lemma 2(ii), $\mathbb E\Psi(x+V)=\mathbb E\Psi(x-V)$, so
$\mathbb E\Psi(x+V)=\mathbb E\,\Theta_x(|V|)\le\sup_{v\ge0}\Theta_x(v)$ ($\Theta_x$ is even). $\square$

The mechanism (not a two-point induction): orthogonality of Fourier levels, the gap $|S|-1\ge1$ above level 1, and the
symmetry of the level-1 part. The constraint $\mathbb E[RV]=0$ is not used, so the bound is not sharp in general.

## 5. Theorem A (no finite two-point supersolution, although the cube inequality holds)  [proved]
Let $\widetilde O(x,y)=\frac54x_+^2-y^2$ (continuous, $C^1$, non-increasing in $y$).
(i) For all $n\ge1$ and $f:\{-1,1\}^n\to\mathbb R$:
$$\mathbb E\big[\tfrac54f_+^2-|\nabla f|^2\big]\le F_A(\mathbb Ef),\qquad F_A(x)=3x_+^2+\tfrac12x_-^2 .$$
(ii) For every $p\in\mathbb R$: $\sup\{\int_0^1\widetilde O(g,S(g)):g\text{ finite dyadic},\int g=p\}=+\infty$.
(iii) Consequently there is no $M:\mathbb R\times[0,\infty)\to\mathbb R$ with $M\ge\widetilde O$ satisfying (29), not even one
satisfying only (25). In particular Q fails for $(\widetilde O,F_A)$.

*Proof of (i).* Apply Lemma 3 with $\phi(t)=\frac54t_+^2$, so $\psi(t)=\frac14t_+^2-t_-^2$.
Computation of $\Psi$. For $s\ge0$: if $s+r\ge0$, $\frac14(s+r)^2-r^2=\frac13s^2-\frac34(r-\frac s3)^2\le\frac13s^2$, with equality at
$r=s/3$; if $s+r<0$, $\psi(s+r)-r^2<0\le\frac13s^2$. So $\Psi(s)=\frac13s^2$.
For $s<0$: if $s+r\le0$, $-(s+r)^2-r^2=-\frac12s^2-2(r+\frac s2)^2\le-\frac12s^2$, with equality at $r=-s/2$ (then
$s+r=s/2<0$); if $s+r>0$, then $r>|s|$ and $0<s+r<r$, so $\frac14(s+r)^2-r^2<-\frac34r^2<-\frac34s^2$. So $\Psi(s)=-\frac12s^2$.
Supremum of $\Theta_x$. Case $x\ge0$. For $0\le v\le x$, $\Theta_x(v)=\frac16[(x+v)^2+(x-v)^2]=\frac13(x^2+v^2)\le\frac23x^2$. For
$v\ge x$, $\Theta_x(v)=\frac16(x+v)^2-\frac14(v-x)^2=2x^2-\frac1{12}(v-5x)^2\le2x^2$ (expand: both sides equal
$-\frac1{12}v^2+\frac56xv-\frac1{12}x^2$). So $\sup\Theta_x=2x^2$ and the bound is $3x^2$.
Case $x<0$. For $0\le v\le|x|$, $\Theta_x(v)=-\frac14[(x+v)^2+(x-v)^2]=-\frac12(x^2+v^2)\le-\frac12x^2$. For $v\ge|x|$,
$\Theta_x(v)=\frac16(v-|x|)^2-\frac14(v+|x|)^2$, whose $v$-derivative is $-\frac16v-\frac56|x|<0$, so
$\Theta_x(v)\le\Theta_x(|x|)=-x^2$. So $\sup\Theta_x=-\frac12x^2$ and the bound is $\frac12x^2$. $\square$
*Proof of (ii).* Let $\mu=\frac18$, $N>0$, $g=p+N(\mathbf 1_{[0,\mu)}-\mu)$ (rank 3). Then $\int g=p$ and
$\int S(g)^2=\int(g-p)^2=N^2\mu(1-\mu)$. For $N>|p|/(1-\mu)$, $g>0$ on $[0,\mu)$, and dropping the (nonnegative) contribution of
$[\mu,1)$ gives $\int\frac54g_+^2\ge\frac54\mu(p+N(1-\mu))^2$. Hence
$\int\widetilde O(g,S(g))\ge N^2\mu(1-\mu)[\frac54(1-\mu)-1]+O(N)=\frac{21}{2048}N^2+O(N)\to+\infty$
(since $\frac54\cdot\frac78-1=\frac3{32}$ and $\mu(1-\mu)=\frac7{64}$). $\square$
*Proof of (iii).* If such an $M$ existed, Lemma 1(c) (which uses only (25)) gives $M(p,0)\ge\int\widetilde O(g,S(g))$ for all $g$
with $\int g=p$, so $M(p,0)=+\infty$ by (ii), a contradiction. $\square$

Remarks. (1) The same holds for $\widetilde O_c=c\,x_+^2-y^2$ with any $1<c<\frac43$. Lemma 3 gives $\Psi(s)=\frac{c-1}{2-c}s^2$
for $s\ge0$ and $-\frac12s^2$ for $s<0$, and $\sup\Theta_x<\infty$ iff $\frac{c-1}{2-c}<\frac12$. The dyadic supremum is $+\infty$
for every $c>1$, using $g=p+N(\mathbf 1_{[0,\mu)}-\mu)$ with $\mu$ small. With
$c^*:=\inf\{\mathbb E|\nabla f|^2/\mathbb Ef_+^2:\mathbb Ef=0\}$ (over all $n$), the cube supremum at every mean $x$ is finite for
$c<c^*$ and $+\infty$ for $c>c^*$. Finite: $(x+h)_+^2\le(1+\eta)h_+^2+(1+\eta^{-1})x^2$ with $c(1+\eta)\le c^*$. Infinite: use
$x+\lambda h$, $\lambda\to\infty$. At $x=0$, Lemma 3 gives $c^*\ge\frac43$.
[numerical] $c^*(n)=1.6$ for $n=2,\dots,6$, attained by $x_1+x_2+\frac12x_1x_2$ (`code_A/cube_checks.out`).
(2) Real-analytic version: any $\phi$ with $|\phi(t)-\frac54t_+^2|\le C$ works, with $F=F_A+C$. Example:
$\phi(t)=\frac5{16}(t+\sqrt{t^2+1})^2$.
(3) Statement (i) is a "one-sided Poincaré inequality". For mean-zero $f$ it reads $\mathbb E|\nabla f|^2\ge\frac43\mathbb Ef_+^2$
(Lemma 3 at $x=0$ with $c=\frac43$: then $\Psi(s)=\frac12s|s|$ and $\Theta_0\equiv0$). The dyadic analogue
$\int S(g)^2\ge c\int g_+^2$ fails for every $c>1$.

## 6. Theorem B (the sharp cube bound is attained, and every two-point supersolution exceeds it)  [proved]
Let $d(x)=\mathrm{dist}(x,\{0,1\})$, $K\ge1$, $\widetilde O_K(x,y)=x^2-y^2-K\,d(x)$ (Lipschitz, non-increasing in $y$), and
$B_K(x)=\sup\{\mathbb E\,\widetilde O_K(f,|\nabla f|):n\ge1,\ f:\{-1,1\}^n\to\mathbb R,\ \mathbb Ef=x\}$ (the sharp cube bound).
Let $H_K(\delta)=\delta^2$ for $0\le\delta\le K/2$ and $H_K(\delta)=K\delta-K^2/4$ for $\delta\ge K/2$ (Huber function; $H_K$ is
non-decreasing, $0\le H_K(\delta)\le\delta^2$).
(i) $B_K(x)\le F_K(x):=x^2-\frac12\inf_{v\ge0}[H_K(d(x+v))+H_K(d(x-v))]$ for all $x$; in particular $x^2-K\,d(x)\le B_K(x)\le x^2$
(the lower bound from constant $f$), so $B_K$ is real-valued.
(ii) $B_K(\frac14)=F_K(\frac14)=0$, attained by $f=\mathbf 1\{x_1=x_2=1\}$ on $\{-1,1\}^2$.
(iii) Every $M:\mathbb R\times[0,\infty)\to\mathbb R$ with $M\ge\widetilde O_K$ and (25) (a fortiori (29)) has $M(\frac14,0)\ge\frac1{16}$.
Hence Q fails for $(\widetilde O_K,F)$ with $F=B_K$ (the best possible $F$) and with $F=F_K$.

*Proof.* (i) Lemma 3 with $\phi(t)=t^2-Kd(t)$, $\psi=-Kd$, $\Psi(s)=-\inf_r[Kd(s+r)+r^2]$. Since $d$ is 1-Lipschitz and
$d\ge0$, $d(s+r)\ge(\delta-|r|)_+$ with $\delta=d(s)$. So $Kd(s+r)+r^2\ge\min_{u\ge0}[K(\delta-u)_++u^2]$. For $u\ge\delta$ the bracket
is $u^2\ge\delta^2\ge H_K(\delta)$. On $[0,\delta]$ the convex function $K(\delta-u)+u^2$ is minimal at $u=\min(K/2,\delta)$, with value
$H_K(\delta)$. Hence $\Psi(s)\le-H_K(d(s))$ and Lemma 3 gives (i).
(ii) Take $x=\frac14$, $v\ge0$, $d_1=d(\frac14+v)$, $d_2=d(\frac14-v)$. Since $\frac14-v\le\frac14$, $d_2=|\frac14-v|$. If
$0\le v\le\frac14$: $d_1=\frac14+v$, $d_2=\frac14-v$, both $\le\frac12\le\frac K2$, so $H_K(d_1)+H_K(d_2)=\frac18+2v^2\ge\frac18$. If
$\frac14\le v\le\frac34$: $d_1=\frac34-v$, $d_2=v-\frac14$, both in $[0,\frac12]$ with $d_1+d_2=\frac12$, so
$H_K(d_1)+H_K(d_2)=d_1^2+d_2^2\ge\frac18$. If $v\ge\frac34$: $d_2\ge\frac12$, so $H_K(d_2)\ge H_K(\frac12)=\frac14$. So the infimum is
$\ge\frac18$ (it equals $\frac18$, at $v=0$ and $v=\frac12$), and $F_K(\frac14)\le\frac1{16}-\frac1{16}=0$.
For $f=\mathbf 1\{x_1=x_2=1\}=\frac14(1+x_1)(1+x_2)$: $\mathbb Ef=\frac14$, $d(f)\equiv0$, $\mathbb Ef^2=\frac14$, and
$\mathbb E|\nabla f|^2=\sum_S|S|\hat f(S)^2=\frac{1+1+2}{16}=\frac14$. So $\mathbb E\widetilde O_K(f,|\nabla f|)=0$, and
$0\le B_K(\frac14)\le F_K(\frac14)\le0$.
(iii) $g=\mathbf 1_{[0,1/4)}$ (rank 2) has $d(g)\equiv0$ and $\int S(g)^2=\int g^2-(\int g)^2=\frac3{16}$, so
$\int\widetilde O_K(g,S(g))=\frac14-\frac3{16}=\frac1{16}$. Lemma 1(c) gives $M(\frac14,0)\ge\frac1{16}$. $\square$

Remarks. (1) For $0<K<1$, $F_K(\frac14)<\frac1{16}$ still holds, since the infimum in (i) is positive. So the gap persists,
without the exact value.
(2) Interpretation (edge isoperimetry). For Boolean $f=\mathbf 1_A$ with $\mathbb Ef=\mu$, Harper's inequality gives
$\mathbb E|\nabla f|^2=\frac14\mathbb Ew_A\ge\frac12\mu\log_2\frac1\mu$ ($=\frac14$ at $\mu=\frac14$, attained by subcubes). The
dyadic analogue only has $\int S(\mathbf 1_A)^2=\mu(1-\mu)$ ($=\frac3{16}$). Consequently no function $M$ satisfying (25) with
$M(x,y)\ge x^2-y^2$ for $x\in\{0,1\}$ can certify Harper's bound at $\mu=\frac14$: the proof of Lemma 1(c) gives
$M(\frac14,0)\ge\frac1{16}$, whereas Harper's bound at $\mu=\frac14$ corresponds to the value $\frac14-\frac14=0$. Theorem B is the
continuous-obstacle version of this.

## 7. Theorem C (the right Bellman function for (29))  [proved]
**Definition.** A *relaxed pair* on $\{-1,1\}^n$ ($n\ge0$) is $(f,G)$ with $f:\{-1,1\}^n\to\mathbb R$ and $G=(G_0,G_1,\dots,G_n)$,
$G_j:\{-1,1\}^n\to\mathbb R$, such that
$$\mathbb E[G_j\mid\mathcal F_j]=\mathbb E[\partial_jf\mid\mathcal F_j]\ \big(=d_jf\big)\qquad(1\le j\le n),$$
with no condition on $G_0$ except through its mean. Put $|G|^2=\sum_{j=0}^nG_j^2$ and, for $x\in\mathbb R,y\ge0$,
$$\mathbf M(x,y)=\sup\{\mathbb E\,\widetilde O(f,|G|):\ (f,G)\text{ relaxed},\ \mathbb Ef=x,\ \mathbb EG_0=y\}\in(-\infty,+\infty].$$
($\mathbb E[\partial_jf|\mathcal F_j]=d_jf$: $\mathbb E[f|\mathcal F_{j-1}]=\mathbb E[\mathbb E_{x_j}f|\mathcal F_j]$ and $f-\mathbb E_{x_j}f=\partial_jf$.)
Two members of the class: $G=(y,\partial_1f,\dots,\partial_nf)$ gives $|G|=\sqrt{y^2+|\nabla f|^2}$ (the cube), and
$G=(y,d_1f,\dots,d_nf)$ gives $|G|=\sqrt{y^2+S(f)^2}$ (the dyadic square function, with $f$ read as a dyadic martingale).
Equivalently $G_j=\partial_jf+H_j$ with $H_j\perp L^2(\mathcal F_j)$: the gradient may be perturbed by anything orthogonal to
the past.

**Theorem C.** Let $\widetilde O$ be continuous.
(i) $\mathbf M\ge\widetilde O$ and $\mathbf M$ satisfies (29) (concatenation holds in the relaxed class).
(ii) Every $M:\mathbb R\times[0,\infty)\to(-\infty,+\infty]$ with $M\ge\widetilde O$ and (29) satisfies $M\ge\mathbf M$. So
$\mathbf M$ is the least two-point supersolution above $\widetilde O$.
(iii) For $F:\mathbb R\to\mathbb R$ the following are equivalent: (a) there is $M:\mathbb R\times[0,\infty)\to\mathbb R$ with
$M\ge\widetilde O$, (29) and $M(\cdot,0)\le F$; (b) $\mathbf M(\cdot,0)\le F$; (c) $\mathbb E\,\widetilde O(f,|G|)\le F(\mathbb Ef)$
for all $n$, all $f$ and all $G=(G_1,\dots,G_n)$ with $\mathbb E[G_j|\mathcal F_j]=\mathbb E[\partial_jf|\mathcal F_j]$ (i.e. $G_0=0$).

*Proof.* (i) $\mathbf M\ge\widetilde O$: take $n=0$, $f\equiv x$, $G_0\equiv y$. For (29) fix $x,a,b$, $y\ge0$,
$y_\pm=\sqrt{a^2+(y\pm b)^2}$, and relaxed pairs $(f_\pm,G^\pm)$ with $\mathbb Ef_\pm=x\pm a$, $\mathbb EG^\pm_0=y_\pm$. Pad both to the
same $n$ by trailing dummy coordinates ($f$ independent of them, $G_j=0$ there). This preserves the constraints: for a dummy $j$,
$\partial_jf=0$; for old $j$, conditional expectations of functions not depending on the dummies are unchanged. On
$\{-1,1\}^{1+n}\ni(\epsilon,z)$, with $\epsilon$ as the **first** coordinate, define
$f(\epsilon,z)=f_\epsilon(z)$, $G_{1+i}(\epsilon,z)=G^\epsilon_i(z)$ ($1\le i\le n$), and
$(G_1,G_0)(\epsilon,z)=\frac{G_0^\epsilon(z)}{y_\epsilon}(\epsilon a,\ y+\epsilon b)$ if $y_\epsilon>0$, $(0,G^\epsilon_0(z))$ if
$y_\epsilon=0$ (then $a=0=y+\epsilon b$). Checks:
$\mathbb Ef=x$. $\mathbb E[G_0|\epsilon]=y+\epsilon b$, so $\mathbb EG_0=y$.
$\mathbb E[\partial_1f|\epsilon]=\frac12(\mathbb Ef_\epsilon-\mathbb Ef_{-\epsilon})=\epsilon a=\mathbb E[G_1|\epsilon]$.
For $1+i$: $\partial_{1+i}f(\epsilon,z)=\partial_if_\epsilon(z)$ and $\mathcal F_{1+i}=\sigma(\epsilon,z_1,\dots,z_i)$, so
$\mathbb E[\partial_{1+i}f|\mathcal F_{1+i}](\epsilon,z)=\mathbb E[\partial_if_\epsilon|\mathcal F_i](z)=\mathbb E[G^\epsilon_i|\mathcal F_i](z)=\mathbb E[G_{1+i}|\mathcal F_{1+i}](\epsilon,z)$.
Finally $G_0^2+G_1^2=(G_0^\epsilon)^2\frac{a^2+(y+\epsilon b)^2}{y_\epsilon^2}=(G^\epsilon_0)^2$, so $|G|(\epsilon,z)=|G^\epsilon|(z)$, and
$\mathbb E\widetilde O(f,|G|)=\frac12\sum_\epsilon\mathbb E\widetilde O(f_\epsilon,|G^\epsilon|)$. Taking suprema over the two pairs
independently gives $2\mathbf M(x,y)\ge\mathbf M(x+a,y_+)+\mathbf M(x-a,y_-)$.
(ii) Let $(f,G)$ be relaxed on $\{-1,1\}^n$, $\mathbb Ef=x$, $\mathbb EG_0=y$. Put $X_k=\mathbb E[f|\mathcal F_k]$ and
$\mathbf Y_k=(\mathbb E[G_j|\mathcal F_k])_{0\le j\le k}\in\mathbb R^{k+1}$. On an atom of $\mathcal F_{k-1}$ write $X_{k-1}=\xi$,
$\mathbf Y_{k-1}=\mathbf y\in\mathbb R^k$. Then $X_k=\xi+x_ka$ with $a$ constant on the atom; $\mathbb E[G_j|\mathcal F_k]=\mathbf y_j+x_k\mathbf b_j$
($j<k$) with $\mathbf b$ constant on the atom; and the new component is $\mathbb E[G_k|\mathcal F_k]=d_kf=x_ka$. So
$\|\mathbf Y_k\|^2=\|\mathbf y+x_k\mathbf b\|^2+a^2$, and Lemma 1(b) gives
$\mathbb E[M(X_k,\|\mathbf Y_k\|)|\mathcal F_{k-1}]\le M(X_{k-1},\|\mathbf Y_{k-1}\|)$. Iterating from $k=n$ to $1$:
$\mathbb E\widetilde O(f,|G|)\le\mathbb EM(X_n,\|\mathbf Y_n\|)\le M(X_0,\|\mathbf Y_0\|)=M(x,y)$. All quantities are $>-\infty$, so the
extended arithmetic is harmless.
(iii) (a)$\Rightarrow$(b) by (ii). (b)$\Rightarrow$(a): $M=\mathbf M$ works by (i), and it is real-valued by Lemma 1(a), since
$\mathbf M(\cdot,0)\le F<\infty$. (b)$\Leftrightarrow$(c'), where (c') is (c) with an extra $G_0$ of mean $0$, by definition.
(c')$\Rightarrow$(c) trivially. (c)$\Rightarrow$(c'): given $(f,G)$ with $\mathbb EG_0=0$ on $\{-1,1\}^n$, prepend a dummy first
coordinate $\epsilon$, and put $\tilde f(\epsilon,z)=f(z)$, $\tilde G_1(\epsilon,z)=G_0(z)$, $\tilde G_{1+j}(\epsilon,z)=G_j(z)$. Then
$\mathbb E[\tilde G_1|\epsilon]=\mathbb EG_0=0=\mathbb E[\partial_1\tilde f|\epsilon]$, the other constraints are inherited, and
$|\tilde G|=|G|$. $\square$

**Corollary C1.** The cube inequality is (iii)(c) restricted to $G=\nabla f$, and the dyadic inequality is (iii)(c) restricted to
$G_j=d_jf$. So (28)–(29) with $M(\cdot,0)\le F$ are necessary and sufficient for the *relaxed* inequality (iii)(c). They are
sufficient but not necessary for the cube inequality (Theorems A, B). The "right Bellman function" asked for in the source is
$\mathbf M$, which plays the role of (27). Its extremal problem has the concatenation property, because the gradient is
relaxed to "conditional gradient plus noise orthogonal to the past". [proved, given (i)–(iii)]

## 8. Consequences for named inequalities on the cube
(1) *Harper at $\mu=\frac14$* [proved]: Theorem B, Remark (2).
(2) *$\sigma(1)$ (P120-Q3)* [proved]. Let $g_\star$ be the rank-3 dyadic function equal to $1,1,1,-1,-1,-1,-1,1$ on the eighths of
$[0,1)$. Then $\int g_\star=0$, $g_\star\in\{\pm1\}$, and $S(g_\star)^2=\frac12$ on $[0,\frac14)\cup[\frac12,\frac34)$ and $\frac32$
elsewhere. (Check: $g_1=\pm\frac12$; $g_2=1,0,-1,0$ on the quarters; on $[0,\frac14)$, $S^2=\frac14+\frac14$; on $[\frac14,\frac12)$,
$S^2=\frac14+\frac14+1$; the right half is the mirror image.) So $\int S(g_\star)=\frac12(\frac1{\sqrt2}+\sqrt{\frac32})=\frac{1+\sqrt3}{2\sqrt2}=\cos15^\circ\approx0.96593$.
Hence every $M:\mathbb R\times[0,\infty)\to\mathbb R$ with (25) and $M(\pm1,y)\ge-y$ has $M(0,0)\ge-\cos15^\circ$ (proof of Lemma 1(c)).
Through (30) such an $M$ can prove at most $\mathbb E\sqrt{w_A}\ge\cos15^\circ$ for balanced $A$. So the two-point method cannot
prove $\sigma(1)>0.9660$. In particular it cannot prove the natural conjecture $\sigma(1)=1$ (exhaustive search for $n\le4$ gives 1).
(3) *$L^1$-Poincaré (P120-Q1)*. If $M\ge|x|-y/c$ satisfies (25) and $M(x,0)\le|x|$ (the two-point form of
$c\,(\mathbb E|f|-|\mathbb Ef|)\le\mathbb E|\nabla f|$), then Lemma 1(c) gives $\int|g|\le\frac1c\int S(g)$ for every mean-zero finite
dyadic martingale $g$.

(3a) [proved, computer-assisted: `code_A/l1_certificate.py`, output `l1_certificate.out`; unaudited]. There is an explicit
mean-zero finite dyadic martingale with $\int|g|>1.27563\int S(g)$, so $c<0.78393<\sqrt{2/\pi}\approx0.79788$. *The two-point
method cannot prove the conjectured sharp $L^1$-Poincaré constant $\sqrt{2/\pi}$.* Construction: put $r_0=0$, $r_1=\theta$,
$a_0=\theta/\sqrt{1-\theta^2}$, and for $i\ge1$
$$a_i=\frac{r_i^2-r_{i-1}^2}{r_i+r_{i-1}\sqrt{1+r_i^2-r_{i-1}^2}},\qquad r_{i+1}=\frac{r_i+a_i}{\sqrt{1+a_i^2}} .$$
$a_i$ is the root of $(r_i-a)^2=r_{i-1}^2(1+a^2)$, so $(r_i-a_i)/\sqrt{1+a_i^2}=r_{i-1}$ whenever $r_{i-1}\ge0$ and $a_i\le r_i$
(checked in interval arithmetic). Choose $\theta\approx0.2963263382$ with $r_4=1$ (bracketed rigorously; intermediate value theorem).
Then $r_0,\dots,r_6\approx0,\,0.2963,\,0.5682,\,0.8031,\,1,\,1.1641,\,1.3016$. The martingale starts with the increment $\pm1$, which
puts it at $(x,S)=(\pm1,1)$, i.e. at ratio $x/S=r_4$. In ratio state $\pm r_i$ ($0<i<6$) the next increment is $\pm a_iS$ with a fair
sign, which moves $x/S$ to $\pm r_{i\pm1}$ and multiplies $S$ by $\sqrt{1+a_i^2}$. At $r_0=0$ it is $\pm a_0S$, moving to $\pm r_1$. Stop at
$|x/S|=r_6$, or after $1000$ further steps. A three-term backward recursion gives $\int|g|$ and $\int S(g)$ exactly; in 50-digit
interval arithmetic, $\int|g|\in29.47675707660\ldots$, $\int S(g)\in23.10752808726\ldots$, ratio $1.2756343718\ldots>\sqrt{\pi/2}=1.2533141373\ldots$.
(Unit-step random walks need much longer horizons: their best ratio over stopping times $\tau\le N$ is only $1.192$ at $N=3000$
[numerical, `l1_ratio_vs_N.py`].)

(3b) [conditional on Davis' constant $s_1$ being approached by dyadic martingales]. The same argument with $\sup\int|g|/\int S(g)=s_1\approx1.30693$
(the smallest positive zero of ${}_1F_1(-\frac12,\frac12,\frac{x^2}2)$, Davis' constant for Brownian motion) would give $c\le1/s_1\approx0.7652$.
The chains above have ratio $<r_m$, and longer chains whose top state $r_m$ approaches $s_1$ should approach this.
[numerical, `l1_relaxed_vi.out`] Value iteration for (25) puts the dyadic threshold at $\Lambda^*\approx1.303$, close to $s_1$.

(3a) and (3b) use only the dyadic condition (25). For (29) itself there is a much stronger obstruction (Theorem D, §9): no
real-valued function satisfies (29) above $|x|-\Lambda y$, for any $\Lambda>0$. So (29) certifies no $L^1$-Poincaré inequality at
all, not even Ben-Efraim–Lust-Piquard's $2/\pi$.

## 9. Theorem D (the $L^1$-Poincaré obstacle: tight at constants, yet no supersolution)  [(i) proved; (ii) cited]
Let $\Lambda>0$ and $\widetilde O(x,y)=|x|-\Lambda y$.
(i) No function $M:\mathbb R\times[0,\infty)\to\mathbb R$ satisfies $M\ge\widetilde O$ and (29).
(ii) For $\Lambda\ge\frac\pi2$: $\mathbb E\,\widetilde O(f,|\nabla f|)\le|\mathbb Ef|=\widetilde O(\mathbb Ef,0)$ for all $n$ and all $f$.
This is Ben-Efraim–Lust-Piquard's inequality $\frac2\pi\mathbb E|f-\mathbb Ef|\le\mathbb E|\nabla f|$ (the source's (3), $p=1$),
combined with $\mathbb E|f|-|\mathbb Ef|\le\mathbb E|f-\mathbb Ef|$. Any dimension-free $L^1$-Poincaré inequality would do, e.g.
Talagrand's $T_1>0$, because (i) holds for every $\Lambda$.

Hence **Q-tight has a negative answer** for the source's own motivating example. The cube bound is attained by constants
($F=\widetilde O(\cdot,0)=|x|$), yet (28)–(29) have no real-valued solution, whatever the constant.

*Proof of (i).* Two instances of (29) are used:
- the *dyadic move* ($b=0$): $2M(x,y)\ge M(x+a,\sqrt{a^2+y^2})+M(x-a,\sqrt{a^2+y^2})$;
- the *split* ($a=0$, $b=y$): $2M(x,y)\ge M(x,2y)+M(x,0)$. The source's footnote 1 uses $a=0$ in (29) in the same way.

Fix integers $m,k\ge1$ and put $a_j=2^{k(j-1)}$. Build a finite binary tree from the root $(0,0)$ as follows.
1. Make a dyadic move with $a_1$.
2. For $j=1,\dots,m-1$: make $k$ splits, then a dyadic move with $a_{j+1}$. At each split, the child $(x,0)$ is a leaf and the
   child $(x,2y)$ continues.
3. After the $m$-th dyadic move, every node is a leaf.

At each internal node, $M(\text{node})\ge\frac12(M(\text{child}_1)+M(\text{child}_2))$; at each leaf, $M\ge\widetilde O$. Backward
induction gives $M(0,0)\ge\mathbb E\,\widetilde O(\text{leaf})$, where the leaf is reached by fair coin flips.

Now compute this expectation.
- After the $j$-th dyadic move, $x_j=\sum_{i\le j}\epsilon_ia_i$ with independent fair signs $\epsilon_i$.
- At that moment $y=Y_j$ is deterministic, with $Y_1=1$ and $Y_{j+1}^2=4^kY_j^2+a_{j+1}^2$, so $Y_j=2^{k(j-1)}\sqrt j$.
- The probability of reaching the $j$-th dyadic move is $\mu_j=2^{-k(j-1)}$.
- $\sum_{i<j}a_i\le a_j$, and $\frac12(|z+a|+|z-a|)=a$ for $|z|\le a$. Hence $\mathbb E|x_j|=a_j$.
- The split leaves of round $j$ have total probability $\mu_j(1-2^{-k})$ and payoff $|x_j|$. The final leaves have probability $\mu_m$
  and payoff $|x_m|-\Lambda Y_m$.

Therefore
$$M(0,0)\ \ge\ \sum_{j=1}^{m-1}(1-2^{-k})\,\mu_ja_j+\mu_m\big(a_m-\Lambda Y_m\big)=(m-1)(1-2^{-k})+1-\Lambda\sqrt m .$$
For $k=2$ the right-hand side is $\frac{3m+1}4-\Lambda\sqrt m$, which is positive once $m\ge\frac{16}9\Lambda^2$. For $\Lambda=\frac\pi2$
and $m=4$ it equals $\frac{13}4-\pi>0$.

Both moves are homogeneous: multiplying every $a_j$ by $t>0$ multiplies every node, and hence every leaf payoff, by $t$. So
$M(0,0)\ge t\,(\frac{3m+1}4-\Lambda\sqrt m)$ for every $t>0$, which contradicts $M(0,0)<\infty$. $\square$

[numerical check, `code_A/l1_split_tree.py` / `.out`: the tree, built and evaluated node by node, reproduces the closed form,
e.g. $0.1084073464=\frac{13}4-\pi$ for $(m,k)=(4,2)$ and $\Lambda=\frac\pi2$.]

Remarks.
(1) *Why the split kills (29) but not (25).* A split leaves $\mathbb Ey$ unchanged. Because the obstacle is linear in $y$, the leaf
$(x,0)$ pays $|x|$ at no $y$-cost, while the surviving branch has its ratio $x/y$ halved. After $k$ splits it is effectively back at
$x=0$, and the next, larger dyadic move gains again. Each round gains about one unit (probability times scale), while the
$y$-cost grows only like $\sqrt m$.

With $b=0$ only, i.e. the dyadic condition (25), there are finite solutions above $|x|-\Lambda y$ once $\Lambda\ge C_D$, where $C_D$
is the dyadic Davis constant in $\int|g-\int g|\le C_D\int S(g)$ (finite by Davis' inequality): take the dyadic Bellman function, and use
$\int|g|-|\int g|\le\int|g-\int g|$. Numerically the threshold is $\approx1.303$ (§8(3)). So for this obstacle the full condition (29)
(which implies (25)) is strictly too strong. The extra freedom $b\ne0$ that the source introduced for the cube is exactly what
destroys all solutions.
(2) *Corollary D1* [proved]. If $\widetilde O(x,y)\ge\kappa|x|-\Lambda y-C$ for some $\kappa>0$, $\Lambda,C\ge0$, then no real-valued
$M\ge\widetilde O$ satisfies (29). Indeed, (29) is preserved by $M\mapsto(M+C)/\kappa$, which lies above $|x|-(\Lambda/\kappa)y$.
(3) In Theorem C's language, the tree is a relaxed pair. Each split multiplies all earlier components of $G$ by $1\pm x_{j+1}$, which
preserves $\mathbb E[G_i|\mathcal F_i]$ because those components depend only on $x_1,\dots,x_j$. Such pairs are neither cube
gradients nor dyadic square functions.
(4) For P120-Q1: no proof of $T_1\ge c$, for any $c>0$, can go through a function satisfying (28)–(29) with this obstacle. This is
consistent with the degeneration $s_{p'}\to0$ as $p\to1^+$ noted in the source. For $p>1$ the obstacle $|x|^p-\Lambda y^p$ is
strictly concave in $y$, a split costs a factor $2^{p-1}$, and the argument does not apply.

## 10. Numerics (evidence only; scripts in `code_A/`, at most one core each)
- `cube_checks.py` / `.out` [numerical].
  - One-sided Poincaré ratio $\min\mathbb E|\nabla f|^2/\mathbb Ef_+^2$ over mean-zero $f$ on $\{-1,1\}^n$: $2.0$ for $n=1$, and $1.6$ for
    $n=2,\dots,6$ (proved bound: $\ge\frac43$).
  - The Theorem A bound is never violated: the maximum of LHS $-F_A$ over 150 optimised trials with $n=3$ is $-7\cdot10^{-6}$.
  - Theorem B: the supremum at mean $\frac14$ is $0$ for $n=2,3,4$ ($K=1$) and for $n=2,3$ ($K=\frac12$).
- `l1_ratio_vs_N.py` / `.out` [numerical]. Best $\mathbb E|W_\tau|/\mathbb E\sqrt\tau$ for the unit-step random walk with $\tau\le N$:
  $1.03,\,1.08,\,1.12,\,1.15,\,1.17,\,1.19$ for $N=10,\dots,3000$. Slow convergence, which is why the scale-adaptive chain of §8(3a) is used.
- `l1_chain.py`, `l1_chain_verify.py` (search), then `l1_certificate.py` / `.out` [proved, computer-assisted; interval arithmetic].
  This is §8(3a): ratio $1.2756343718\ldots>\sqrt{\pi/2}$.
- `l1_relaxed_vi.py` / `.out` [numerical; grid interpolation, not a certificate]. Value iteration for the homogeneous game with obstacle
  $|x|-\Lambda y$. Dyadic moves only: threshold $\Lambda^*\in[1.3030,1.3031]$ (cf. $s_1=1.3069$). With general $b$: positive for every
  tested $\Lambda\le2$, explained and proved exactly by Theorem D.
- `l1_split_tree.py` / `.out`: the Theorem D trees evaluated node by node; they agree with the closed form.

## 11. Remaining gaps and smallest missing lemmas
1. *Audit.* Every [proved] item above is self-checked only. The hostile audit and blind reconstruction should target Theorem C
   (concatenation and vector induction), Lemma 3, and the elementary but decisive Theorem D.
2. *Positive side (case (D)).* For which classes of $\widetilde O$ is Q true? By Theorem C, Q holds for $(\widetilde O,F)$ exactly when
   the cube inequality implies the relaxed one. What is missing is an intrinsic description of such $\widetilde O$, beyond the trivial
   family $\phi(x)-y^2$ that is tight at constants (NOTE.md §6, "Q-tight background"). The smallest open instance is $|x|^p-\Lambda y^p$ with $1<p<2$,
   with $F=|x|^p$. There the split (Theorem D) is no longer free, and the Fourier mechanism (Theorem A) does not apply.
3. *$c^*$.* Is the one-sided Poincaré constant equal to $\frac85$ (numerics) or to something smaller as $n\to\infty$? Only
   $c^*\ge\frac43$ is proved. Only the location of the threshold in Theorem A, Remark (1) depends on it.
4. *Two-point limit for $\sigma(1)$ (P120-Q3).* The dyadic barrier is $\cos15^\circ$ (§8(2)). The relaxed game could give a smaller
   barrier. Unlike Theorem D, the split does not help there: with the obstacle only at $x=\pm1$, splits make the later increments
   $\sqrt{y^2+a^2}-y$ costlier, by convexity. Computing the relaxed value of that game is open.
5. *Dyadic $L^1$ constant.* Whether dyadic martingales attain Davis' $s_1$ (§8(3b)); numerics give $\approx1.303$ on a grid.
