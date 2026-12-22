Curated by Paata Ivanisvili

# N029, question (b): the gain of the almost centred maximal operator $M_\lambda$ is of the exact order $\lambda^2$ as $\lambda\to0$ (balls, $n\ge3$, $p>\frac n{n-2}$)

Problem: N029 (Ivanisvili--Jaye--Nazarov 2017, §1.1): the true dependence of $A(n,p,\lambda)-1$ on $\lambda$. Role: constructor A, eighteenth pass. Started 00:45 PT, report complete 01:10 PT, 22 December 2026.

**Status: PROVED (constructor's claim; not yet audited).** Let $\varepsilon^*(n,p,\lambda)$ be the best constant in $\|M_\lambda f\|_p\ge(1+\varepsilon)\|f\|_p$, $f\ge0$.

1. For *every* symmetric convex body $K$, every $n\ge1$ and every $1<p<\infty$: $\varepsilon^*_K(n,p,\lambda)\ge c(n,p)\lambda^2$ for all $0<\lambda\le1$. This makes the theorem of the source quantitative in $\lambda$. (The source: "the dependence on $\lambda$ in our argument is essentially qualitative, as we rely on a compactness argument".)
2. For Euclidean balls, $n\ge3$ and $p>\frac n{n-2}$ this is sharp: $\varepsilon^*(n,p,\lambda)\asymp_{n,p}\lambda^2$.

So question (b) is answered for balls and every $p\ne\frac n{n-2}$: as $\lambda\to0$,
$$\varepsilon^*_{\rm ball}(n,p,\lambda)\asymp_{n,p}\begin{cases}1,&n\le2,\ \text{or}\ n\ge3\text{ and }1<p<\frac n{n-2}\quad\text{(known: Zbarsky; problem N023 of this collection)},\\[2pt]\lambda^2,&n\ge3\text{ and }p>\frac n{n-2}.\end{cases}$$
At the endpoint $p=\frac n{n-2}$ we have $c\lambda^2\le\varepsilon^*\le C\lambda$.

What this changes on the sheet: "in question (b), for balls, $n\ge3$ and $p\ge\frac n{n-2}$, a quantitative lower bound as $\lambda\to0$" is listed as open; it is now $c\lambda^2$. The upper bound $(n-2)\lambda+O(n^2\lambda^2)$ of item (v) is improved to $O_{n,p}(\lambda^2)$.

*Not claimed:* dependence of the constants on $n$ (for balls and fixed $\lambda$ a dimension-free bound is in item (viii) of the sheet); the exact order at $p=\frac n{n-2}$; sharpness of $\lambda^2$ for bodies other than ellipsoids.

## 1. Claims (self-contained)

**Notation.** $K\subset\mathbb R^n$ is a centrally symmetric convex body, $\|\cdot\|$ its norm, $A_rf(x)=|rK|^{-1}\int_{x+rK}f$, $⨍$ denotes averages. For $0\le\lambda\le1$, $M_\lambda f(x)=\sup\{A_rf(a):r>0,\ \|x-a\|\le\lambda r\}$. $\varepsilon^*_K(n,p,\lambda)$ is the largest $\varepsilon$ with $\|M_\lambda f\|_p\ge(1+\varepsilon)\|f\|_p$ for all $0\le f\in L^p(\mathbb R^n)$.

> **Theorem 1.** For all $n\ge1$, $1<p<\infty$ there is $c=c(n,p)>0$ such that $\|M_\lambda f\|_p^p\ge(1+c\lambda^2)\|f\|_p^p$ for every $K\subset\mathbb R^n$, $\lambda\in(0,1]$, $0\le f\in L^p(\mathbb R^n)$.

> **Theorem 2.** Let $K$ be the Euclidean ball, $n\ge3$, $p>\frac n{n-2}$. Then $c_1\lambda^2\le\varepsilon^*(n,p,\lambda)\le c_2\lambda^2$ for $0<\lambda\le1$, with $c_1,c_2>0$ depending only on $n,p$.

> **Proposition 3.** Let $K$ be the Euclidean ball, $n\ge3$, $p=\frac n{n-2}$. Then $c(n)\lambda^2\le\varepsilon^*(n,p,\lambda)\le(1+\lambda)^n-1$.

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| C1 | Lemma 1 (one scale: if the mean gain is $\le\eta\lambda^2$, then $g$ is nearly constant) | [proved], §3 |
| C2 | Theorem 1 | [proved], §4 |
| C3 | Theorem 2, upper bound | [proved], §5 |
| C4 | Proposition 3, upper bound | [proved], §6 (known in substance) |
| C5 | The cases $n\le2$ and $p<\frac n{n-2}$ in the table above | known: Zbarsky 2021; N023 |

**The idea.** *Lower bound.* If $M_\lambda g\le g+\text{(small)}$ in the mean at one scale, then the same is true for a mollification $u$ of $g$, and for smooth $u$ one compares the average over $a+rK$, $a=x+\lambda re$, with $u(x)$: the first order term is $\lambda r|\nabla u|$, the second order term is $O(r^2)$. With $r\approx\sqrt\eta\,\lambda$ this gives $|\nabla u|\lesssim\sqrt\eta$ as soon as the mean gain is $\le\eta\lambda^2$. So at a scale where $f$ is not nearly constant, the relative gain is at least $\eta\lambda^2$. Now take a point $x$ with $f(x)\approx2^k$, truncate $f$ at the height $2^{k+1}$ and take the radius at which the average around $x$ has dropped to $\frac34\cdot2^k$. If the gain at this scale is $\ge\eta\lambda^2$, we are happy. If not, $f\approx\frac34\cdot2^k$ on most of the ball, so the points like $x$ have small density there, and they carry little of the $L^p$ norm. *Upper bound.* For $f=(1+|x|^2)^{-\alpha/2}$ with $\frac np<\alpha<n-2$ the superharmonicity is strict: $-\Delta f\gtrsim f/(1+|x|^2)$. With $\varrho=r/(1+|x|^2)^{1/2}$ the average over a ball of radius $r$ with centre at distance $\lambda r$ from $x$ is at most $f(x)(1+C\lambda\varrho-c\varrho^2+\dots)\le f(x)(1+C'\lambda^2)$.

## 3. The one-scale lemma

$B$ is the Euclidean unit ball. In this section $B\subset K\subset nB$, so $\frac{|x|}n\le\|x\|\le|x|$. Note that $M_\lambda g\ge A_rg(a)$ whenever $\|x-a\|\le\lambda r$, and $M_\lambda g\ge g$ a.e.

**Lemma 1.** For every $n\ge1$ and $\kappa\in(0,1)$ there is $\eta=\eta(n,\kappa)\in(0,1)$ such that for all $\lambda\in(0,1]$ and all measurable $g:\mathbb R^n\to[0,1]$ with $G=M_\lambda g$:
$$⨍_{4K}(G-g)\le\eta\lambda^2\quad\Longrightarrow\quad⨍_{2K}\bigl|g-A_1g(0)\bigr|\le\kappa .$$

*Proof.* Let $\delta=⨍_{4K}(G-g)\le\eta\lambda^2$. Let $s\in(0,\frac12]$ and $u=A_sA_sg=g*\varphi$; here $\varphi\ge0$ is even, $\int\varphi=1$, $\varphi\le|sK|^{-1}$, $\varphi=0$ outside $2sK\subset K$. $C$ denotes constants that depend only on $n$.

*(i) The gain of $u$.* Let $y\in3K$, $r>0$, $\|v\|\le\lambda r$. Since $A_rg(y-w+v)\le G(y-w)$ for all $w$,
$$A_ru(y+v)=\int\varphi(w)A_rg(y-w+v)dw\le u(y)+\int\varphi(w)(G-g)(y-w)dw\le u(y)+\Bigl(\frac4s\Bigr)^n\delta .$$

*(ii) Smoothness.* For bounded $h$: $|A_sh(x+b)-A_sh(x)|\le\|h\|_\infty\frac{|(sK+b)\triangle sK|}{|sK|}\le\frac Cs\|h\|_\infty|b|$. So $g_1=A_sg$ is Lipschitz with constant $\frac Cs$, $\nabla u=A_s\nabla g_1$, and $\nabla u$ is Lipschitz with constant $\frac{C}{s^2}$. As $⨍_{rK}w\,dw=0$ and $|v+w|\le n(\lambda r+r)\le2nr$ for $w\in rK$,
$$A_ru(y+v)=⨍_{rK}u(y+v+w)dw\ge u(y)+\nabla u(y)\cdot v-\frac C{s^2}r^2 .$$

*(iii) The gradient is small.* By (i) and (ii), $\nabla u(y)\cdot v\le C(s)(r^2+\delta)$ for all $y\in3K$, $r>0$, $\|v\|\le\lambda r$. Take $v=\lambda r\frac{\nabla u(y)}{|\nabla u(y)|}$; then $\|v\|\le|v|=\lambda r$. With $r=\sqrt\eta\,\lambda$: $\sqrt\eta\,\lambda^2|\nabla u(y)|\le2C(s)\eta\lambda^2$, so $|\nabla u|\le2C(s)\sqrt\eta$ on $3K$. Let $m=u(0)$. Then $|u-m|\le\omega:=C'(s)\sqrt\eta$ on $3K$.

*(iv) $g$ is close to $m$.* Let $y\in3K$. Since $A_sg\le G$, $u=A_s(A_sg)\le A_sG=A_sg+A_s(G-g)\le G+(\frac4s)^n\delta$ at $y$. So $g=G-(G-g)\ge m-\omega-(\frac4s)^n\delta-(G-g)$ on $3K$, and
$$⨍_{2K}(m-g)_+\le\omega+\Bigl(\frac4s\Bigr)^n\delta+2^n\delta .$$
On the other hand $\int_{2K}u=\int g\,(\mathbf 1_{2K}*\varphi)\ge\int_{(2-2s)K}g$, so $\int_{2K}g\le\int_{2K}u+|2K|(1-(1-s)^n)$ and $⨍_{2K}g\le m+\omega+ns$. Hence
$$⨍_{2K}|g-m|=⨍_{2K}(g-m)+2⨍_{2K}(m-g)_+\le3\omega+ns+4\Bigl(\frac4s\Bigr)^n\delta .$$
Since $|A_1g(0)-m|\le2^n⨍_{2K}|g-m|$, we get $⨍_{2K}|g-A_1g(0)|\le(1+2^n)\bigl(3C'(s)\sqrt\eta+ns+4(\frac4s)^n\eta\bigr)$. Choose first $s=s(n,\kappa)$ and then $\eta=\eta(n,\kappa)$ small. ∎

By translation, dilation and multiplication by constants: *if $0\le g\le H$ and $⨍_{x+4rK}(M_\lambda g-g)\le\eta\lambda^2H$, then $⨍_{x+2rK}|g-A_rg(x)|\le\kappa H$.*

## 4. Proof of Theorem 1

If $L$ is linear and invertible, then $M_\lambda^{K}(f\circ L)=(M_\lambda^{LK}f)\circ L$, and $f\mapsto f\circ L$ multiplies all $L^p$ norms by the same factor. Every $K$ has a linear image with $B\subset LK\subset nB$ (choose $v_1,\dots,v_n\in K$ with maximal $|\det|$ and map them to $\sqrt n\,e_1,\dots,\sqrt n\,e_n$). So we may assume $B\subset K\subset nB$, and all constants will depend only on $n,p$.

Let $0\le f\in L^p$, $f\ne0$, $F=M_\lambda f\in L^p$; $F\ge f$ a.e. Put
$$\kappa=\frac{5^{-n}}{32}\Bigl(\frac5{16}\Bigr)^p,\qquad\eta=\eta(n,\kappa)\ \text{from Lemma 1},\qquad c_0=\tfrac34\,5^{-n}.$$
For $k\in\mathbb Z$ let $P_k=\{2^k<f\le2^{k+1}\}$, $f_k=\min(f,2^{k+1})$, $F_k=M_\lambda f_k\le\min(F,2^{k+1})$.

Almost every $x\in P_k$ is a Lebesgue point of $f_k$; for such $x$ $A_rf_k(x)\to f(x)>2^k$ as $r\to0$. Also $A_rf_k(x)\le|rK|^{-1/p}\|f\|_p\to0$ as $r\to\infty$, and $r\mapsto A_rf_k(x)$ is continuous. So there is $r=r(x)$ with
$$A_{r}f_k(x)=\tfrac34\,2^k,\tag{4.1}$$
and for fixed $k$ the numbers $r(x)$ are bounded. Let $P_k'$ be the set of these $x$ with $⨍_{x+4r(x)K}(F_k-f_k)>\eta\lambda^22^{k+1}$, and $P_k''$ the set of the others.

**(a) The points of $P_k'$.** For $x'\in x+4rK$, $r=r(x)$: $x'+5rK\supset x+rK$, so $F_k(x')\ge A_{5r}f_k(x')\ge5^{-n}A_rf_k(x)=c_02^k$. By the Vitali covering lemma there are disjoint $x_i+4r_iK$, $x_i\in P_k'$, $r_i=r(x_i)$, with $P_k'\subset\bigcup(x_i+20r_iK)$. So (with outer measure, if necessary)
$$|P_k'|\le5^n\sum_i|4r_iK|\le\frac{5^n}{\eta\lambda^22^{k+1}}\sum_i\int_{x_i+4r_iK}(F_k-f_k)\le\frac{5^n}{\eta\lambda^22^{k+1}}\int(F_k-f_k)\mathbf 1\{F_k\ge c_02^k\}.$$
Multiply by $2^{kp}$ and sum over $k$. Fix $y$. If $f(y)\ge2^{k+1}$, then $F_k(y)=f_k(y)=2^{k+1}$. (This holds for a.e. $y$, because $f_k\le F_k\le2^{k+1}$.) Otherwise $f_k(y)=f(y)$ and $F_k(y)-f_k(y)\le F(y)-f(y)$. Moreover only the $k$ with $c_02^k\le F(y)$ occur. Hence
$$\sum_k2^{k(p-1)}(F_k-f_k)(y)\mathbf 1\{F_k(y)\ge c_02^k\}\le(F-f)(y)\sum_{2^k\le F(y)/c_0}2^{k(p-1)}\le C(F-f)F^{p-1}(y)\le C\,(F^p-f^p)(y),$$
and so $\ \sum_k2^{kp}|P_k'|\le C_1\lambda^{-2}\int(F^p-f^p)$ with $C_1=C_1(n,p)$.

**(b) The points of $P_k''$.** Let $x\in P_k''$, $r=r(x)$. By Lemma 1 (with $H=2^{k+1}$) and (4.1), $⨍_{x+2rK}|f_k-\frac34 2^k|\le\kappa2^{k+1}$. Let $Q_k=\{\frac58 2^k\le f\le\frac78 2^k\}$. On $P_k$ $|f_k-\frac34 2^k|>\frac14 2^k$, and outside $Q_k$ $|f_k-\frac34 2^k|>\frac18 2^k$. So by Chebyshev's inequality
$$|P_k\cap(x+2rK)|\le8\kappa|2rK|,\qquad|(x+2rK)\setminus Q_k|\le16\kappa|2rK| .$$
As $|\frac25rK|=5^{-n}|2rK|$ and $16\kappa5^n\le\frac12$, $|Q_k\cap(x+\frac25rK)|\ge\frac12|\frac25rK|$. By the Vitali lemma there are disjoint $x_i+\frac25r_iK$, $x_i\in P_k''$, with $P_k''\subset\bigcup(x_i+2r_iK)$. Hence
$$|P_k''|\le\sum_i|P_k\cap(x_i+2r_iK)|\le8\kappa5^n\sum_i\bigl|\tfrac25r_iK\bigr|\le16\kappa5^n\sum_i\bigl|Q_k\cap(x_i+\tfrac25r_iK)\bigr|\le16\kappa5^n|Q_k| .$$
The sets $Q_k$ are disjoint and $2^k\le\frac85f$ on $Q_k$. So $\sum_k2^{kp}|P_k''|\le16\kappa5^n(\frac85)^p\int f^p$.

**(c) Conclusion.** $\int f^p\le\sum_k2^{(k+1)p}|P_k|\le2^p\sum_k2^{kp}(|P_k'|+|P_k''|)\le2^pC_1\lambda^{-2}\int(F^p-f^p)+\frac12\int f^p$, by the choice of $\kappa$. So $\int(F^p-f^p)\ge2^{-p-1}C_1^{-1}\lambda^2\int f^p$. ∎

Since $(1+x)^{1/p}-1\ge c_px$ for $0\le x\le1$, Theorem 1 gives $\varepsilon^*_K(n,p,\lambda)\ge c(n,p)\lambda^2$.

## 5. Proof of Theorem 2, upper bound

Now $K=B$, $n\ge3$, $p>\frac n{n-2}$. Fix $\alpha$ with $\frac np<\alpha<n-2$, and let $\langle x\rangle=(1+|x|^2)^{1/2}$, $f(x)=\langle x\rangle^{-\alpha}$. As $\alpha p>n$, $f\in L^p$. Constants depend on $n,\alpha$. We have $\nabla f=-\alpha\frac{x}{\langle x\rangle^2}f$, $|\nabla^2f|\le C\langle x\rangle^{-2}f$, and
$$-\Delta f=\alpha\langle x\rangle^{-\alpha-4}\bigl(n+(n-2-\alpha)|x|^2\bigr)\ge\alpha(n-2-\alpha)\,\langle x\rangle^{-2}f(x)>0 .$$
Let $a=x+v$, $|v|\le\lambda r$, $0<\lambda\le1$, $\varrho=r/\langle x\rangle$.

*Case 1: $\varrho\le\frac14$.* All points $w\in B(a,r)$ satisfy $|w-x|\le2r\le\frac12\langle x\rangle$, so $\frac12\langle x\rangle\le\langle w\rangle\le\frac32\langle x\rangle$, and $-\Delta f\ge q:=c_2\langle x\rangle^{-2}f(x)$ on $B(a,r)$, $c_2>0$. Then $w\mapsto f(w)+\frac q{2n}|w-a|^2$ is superharmonic in $B(a,r)$; since $A_r(|\cdot-a|^2)(a)=\frac{nr^2}{n+2}$, $A_rf(a)\le f(a)-\frac{qr^2}{2(n+2)}$. By Taylor's formula $f(a)\le f(x)\bigl(1+\frac{\alpha\lambda r}{\langle x\rangle}+C\frac{\lambda^2r^2}{\langle x\rangle^2}\bigr)$. With $c_3=\frac{c_2}{2(n+2)}$:
$$\frac{A_rf(a)}{f(x)}\le1+\alpha\lambda\varrho-c_3\varrho^2+C\lambda^2\varrho^2\le1+\Bigl(\frac{\alpha^2}{4c_3}+C\Bigr)\lambda^2 .\tag{5.1}$$
For $\lambda=0$, $\varrho=\frac14$ the same computation gives $A_{\langle x\rangle/4}f(x)\le(1-\frac{c_3}{16})f(x)$.

*Case 2: $\varrho>\frac14$.* $f$ is superharmonic, so $\rho\mapsto A_\rho f(x)$ is non-increasing. Since $B(a,r)\subset B(x,(1+\lambda)r)$,
$$A_rf(a)\le(1+\lambda)^nA_{(1+\lambda)r}f(x)\le(1+\lambda)^nA_{\langle x\rangle/4}f(x)\le(1+\lambda)^n\Bigl(1-\frac{c_3}{16}\Bigr)f(x)\le f(x)$$
if $\lambda\le\lambda_0$, where $\lambda_0=\lambda_0(n,\alpha)>0$ is defined by $(1+\lambda_0)^n(1-\frac{c_3}{16})=1$ (or $\lambda_0=1$, if this number is larger than $1$).

So $M_\lambda f\le(1+C\lambda^2)f$ everywhere for $\lambda\le\lambda_0$, and $\varepsilon^*(n,p,\lambda)\le C\lambda^2$. For $\lambda_0<\lambda\le1$ we use $\varepsilon^*(n,p,\lambda)\le\varepsilon^*(n,p,1)\le C(n,p)\le C(n,p)\lambda_0^{-2}\lambda^2$. ∎

*Remark.* If $\alpha$ is the midpoint of $(\frac np,n-2)$, the constants show $\varepsilon^*(n,p,\lambda)\le C_n\min\bigl(\frac{\lambda^2}{n-2-n/p},\lambda\bigr)$ for $\lambda\le c_n$ and $p$ near $\frac n{n-2}$: near the endpoint the order $\lambda^2$ is reached only for $\lambda\lesssim p-\frac n{n-2}$. (Not used.)

## 6. Proof of Proposition 3, upper bound

Let $n\ge3$, $p=\frac n{n-2}$, $0<\tau\le1$ and $f(x)=\min(1,|x|^{-(n-2+\tau)})\in L^p$. *Claim:* $M_0f\le(1+C_n\tau)f$. For $|x|\le1$ this is clear, since $f\le1=f(x)$. Let $|x|>1$ and $u(w)=\min(1,|w|^{2-n})$, a superharmonic function. Then $f(w)=u(w)\min(1,|w|^{-\tau})$ and $\min(1,|w|^{-\tau})\le|x|^{-\tau}\bigl(1+\beta(w)\bigr)$ with $\beta(w)=\bigl(\frac{|x|}{|w|}\bigr)^\tau-1$ for $|w|<|x|$, $\beta(w)=0$ otherwise; $\beta(w)\le\tau\bigl(\frac{|x|}{|w|}\bigr)^\tau\log\frac{|x|}{|w|}$ for $|w|<|x|$. So $A_rf(x)\le|x|^{-\tau}(A_ru(x)+A_r(u\beta)(x))\le|x|^{-\tau}(u(x)+A_r(u\beta)(x))$. If $r\le\frac{|x|}2$, then $u\beta\le C\tau u(x)$ on $B(x,r)$. If $r>\frac{|x|}2$, then
$$A_r(u\beta)(x)\le\frac{C\tau}{|x|^n}\int_{|w|<|x|}|w|^{2-n}\Bigl(\frac{|x|}{|w|}\Bigr)^{\tau}\log\frac{|x|}{|w|}\,dw=C\tau|x|^{2-n}\int_{|w|<1}|w|^{2-n-\tau}\log\frac1{|w|}\,dw\le C_n\tau u(x).$$
This proves the claim. For $|x-a|\le\lambda r$, $B(a,r)\subset B(x,(1+\lambda)r)$ gives $A_rf(a)\le(1+\lambda)^nM_0f(x)$. So $M_\lambda f\le(1+\lambda)^n(1+C_n\tau)f$; let $\tau\to0$. The lower bound is Theorem 1. ∎

## 7. Sanity checks

1. *Fixed points.* For $\lambda=0$ and $n\ge3$, $p>\frac n{n-2}$ there are $f\ne0$ with $M_0f=f$; so no lower bound without $\lambda$ is possible, and Lemma 1 must fail for $\lambda=0$. In the proof $\lambda$ is used only in (iii).
2. *Scaling of Lemma 1.* $g(x)=\frac12(1+\epsilon x_1)$ near $0$ (harmonic): the gain is $\approx\frac12\lambda\epsilon$; with $\epsilon\approx\sqrt\eta$ this is much larger than $\eta\lambda^2$. For $g=\frac12(1+\epsilon x_1-\epsilon|x|^2)$ the gain at $0$ is $\approx\epsilon\lambda^2$ (up to a constant). So $\lambda^2$ is the right order in the lemma, and strictly superharmonic functions are the extremal case, as in §5.
3. *Numerics* (`code_A/lambda2_3d.py`), $n=3$, $f=\langle x\rangle^{-\alpha}$: $\sup_x(M_\lambda f/f-1)/\lambda^2$ is $0.61,0.96,1.05,1.06$ for $\alpha=0.3$ and $1.5,2.9,3.6,3.7$ for $\alpha=0.6$ at $\lambda=0.3,0.1,0.03,0.01$. It stays bounded, as (5.1) says; for $\alpha=0.9$ the values are $2.8,7.2,16,20.5$ (the constant is larger near the endpoint).

## 8. Match with the sheet

Question (b): "What is the quantitative behaviour of $\varepsilon^*(n,p,\lambda)$ as $\lambda\to0$?" For balls the order is now known for every $n$ and every $p\ne\frac n{n-2}$. For every other symmetric convex body $\varepsilon^*_K\ge c(n,p)\lambda^2$; for $n\le2$ or $p<\frac n{n-2}$ it is bounded below by the theorem of N023. *Still open:* the order at $p=\frac n{n-2}$ (between $\lambda^2$ and $\lambda$; a heuristic computation with functions of the form $|x|^{2-n}L(\log|x|)$ suggests $\lambda$); for bodies other than ellipsoids, $n\ge3$ and large $p$, the exact order (this depends on the fixed points of $M_0^K$ in $L^p$).

## 9. Literature and novelty

*Read on 22 December 2026:* the source (arXiv:1602.05895), complete; its Lemma 1 is a compactness version of the dichotomy used here (either a gain at one scale or $M_\lambda f$ is large on the whole ball), with a mollification and the remark $\nabla f_r\neq0$; Lemma 1 above makes it quantitative, with the exact power of $\lambda$. The covering argument of §4 (truncation at the height of the point and sparseness of the points without gain) replaces the Besicovitch covering of the source. A. K. Lerner, arXiv:2601.19272, and the abstracts of W.-Y. Pan and X.-H. Dong, arXiv:2210.00526, do not treat $M_\lambda$ with a quantitative dependence on $\lambda$. *Searched:* web and arXiv abstracts ("almost centered" with "maximal": only the source).
*Verdict:* Theorem 1 and Theorem 2: NEW AS FAR AS WE CAN TELL. The upper bound in Proposition 3 is known in substance (elementary observation on the sheet for $p>\frac n{n-2}$, and an earlier remark of this project for $p=\frac n{n-2}$, $\lambda=0$).

## 10. The steps an auditor should attack hardest

1. Lemma 1(iii): the choice $r=\sqrt\eta\,\lambda$, and that $\delta\le\eta\lambda^2$ is used exactly there.
2. §4(a): that the sum over $k$ is controlled by $(F-f)F^{p-1}$, i.e. that only $k$ with $f(y)<2^{k+1}$ and $c_02^k\le F(y)$ contribute.
3. §4(b): the two inclusions used with the Vitali lemma, radius $\frac25r$ for disjointness and $2r$ for the covering.
4. §5: Case 2, where the ball is not small compared with $\langle x\rangle$.

## 11. Proposed sheet text (LaTeX)

```latex
\item[(x)] \emph{Question (b): the order in $\lambda$} (eighteenth pass). For every symmetric convex body $K\subset\R^n$, $n\ge1$, $1<p<\infty$,
$\varepsilon^*_K(n,p,\lambda)\ge c(n,p)\lambda^2$ for all $0<\lambda\le1$. For balls, $n\ge3$ and $p>\frac n{n-2}$ this is sharp: $c_1(n,p)\lambda^2\le\varepsilon^*(n,p,\lambda)\le
c_2(n,p)\lambda^2$. Together with the centered theorem (N023; Zbarsky for $n\le2$) this gives the order of $\varepsilon^*(n,p,\lambda)$ as $\lambda\to0$ for balls and all
$p\ne\frac n{n-2}$: it is $1$ for $n\le2$ or $p<\frac n{n-2}$ and $\lambda^2$ for $p>\frac n{n-2}$; for $p=\frac n{n-2}$ it is between $\lambda^2$ and $\lambda$. Lower bound: if
$M_\lambda g\le g+\eta\lambda^2$ in the mean on a ball of radius $4$, $0\le g\le1$, then a mollification $u$ of $g$ has $|\nabla u|\le C\sqrt\eta$ (compare $u(x)$ with the average over the
ball of radius $\sqrt\eta\lambda$ whose centre is shifted by $\sqrt\eta\lambda^2$ in the direction of $\nabla u$), so $g$ is nearly constant; a point $x$ with $f(x)\approx2^k$ and no gain at the scale where the
average of $\min(f,2^{k+1})$ has dropped to $\frac34 2^k$ therefore lies in a ball in which such points are rare. Upper bound: $f=(1+|x|^2)^{-\alpha/2}$, $\frac np<\alpha<n-2$, is
strictly superharmonic and $M_\lambda f\le(1+C\lambda^2)f$.
```
In item (v) replace the upper bound for $p>\frac n{n-2}$ by a reference to (x); in "Still open" replace "in question (b), for balls, $n\ge3$ and $p\ge\frac n{n-2}$, a quantitative lower bound as $\lambda\to0$" by "in question (b), the exact order for $p=\frac n{n-2}$".
