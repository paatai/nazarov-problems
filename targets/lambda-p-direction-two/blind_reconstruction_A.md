Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): target `lambda-p-direction-two`, problem N127

Monday 21 December 2026 (Pacific time). Read: the statements-only brief `blind_statements_A.md`, `targets/ROLES.md`, the problem sheet
`problems/N127-*/problem.tex`, and published literature (Section 5). Nothing else in the target folder or in `targets/` was opened.

**Level: 1** (hypotheses and conclusions only).

## 0. Verdicts

| claim | verdict | where |
|---|---|---|
| P2 (small-ball estimate, uniform in $r$) | **VALID**; complete own proof with $C=6$ and exactly the exponent $\gamma=\kappa/(4(n-1)\log 3)$ of the brief | Section 1 |
| P1 (main), parts (a), (b), (c) and the consequence for the conjecture | **VALID**; complete own proof, self-contained (no imported theorem except Fejér–Riesz) | Section 3 |
| P3 (consequence) | **VALID** | Section 2 |
| P4 (literature) | see Section 5 | Section 5 |

Notation. $D=n-1\ge 1$, $[r]=\{1,\dots,r\}$, $P$ and $E$ are Haar probability and expectation on a torus, $\mu$ is normalized Lebesgue measure on $\mathbb T$.
For $k\in\mathbb Z^r$ let $\operatorname{supp}k=\{i:k_i\ne0\}$. The Hamming distance of $m,m'$ is $|\operatorname{supp}(m-m')|$.

## 1. Proof of P2

Idea. The function $|f|^2$ has mean $1$, its $L^2$ norm is at most $\lambda^2$, and all its other frequencies have at least $\kappa r$ nonzero coordinates. So if we
integrate $|f|^2$ over $t$ randomly chosen variables, the result is $1$ up to an error $\lambda^2e^{-\kappa t/2}$ in $L^2$. In the $t$ chosen variables $f$ is a polynomial
of degree at most $n-1$ in each of them, and its negative moment of order $1/(2(n-1))$ costs only a factor $B^t$, with $B$ absolute. Then we take $t$ proportional to $\log(1/\varepsilon)$.

### 1.1 One variable

**Lemma 1.** Let $D\ge1$ and let $H(e^{i\theta})=\sum_{|k|\le D}h_ke^{ik\theta}$ be a trigonometric polynomial, $H\ge0$, $H\not\equiv0$. Then
$$\int_{\mathbb T}H^{-1/(4D)}d\mu\le B\Big(\int_{\mathbb T}H\,d\mu\Big)^{-1/(4D)},\qquad B=\sqrt2\,b,\quad b=\int_{\mathbb T}|1-z|^{-1/2}d\mu(z),$$
and $1<B<\sqrt3$.

*Proof.* By the Fejér–Riesz theorem (a trigonometric polynomial of degree at most $D$ that is nonnegative on the circle is $|q|^2$ on the circle for an algebraic polynomial $q$ of degree
at most $D$) we have $H=|q|^2$ on $|z|=1$, $q(z)=a\prod_{i=1}^d(z-\zeta_i)$, $a\ne0$, $0\le d\le D$. Put $M=|a|\prod_i\max(1,|\zeta_i|)$.

(i) The coefficient of $z^{d-j}$ in $q$ is $\pm a$ times the $j$-th elementary symmetric function of the $\zeta_i$, so its modulus is at most $\binom djM$. Hence
$\int H=\|q\|_2^2\le M^2\sum_j\binom dj^2=\binom{2d}dM^2\le4^dM^2$.

(ii) For every $\zeta\in\mathbb C$, $\int|z-\zeta|^{-1/2}d\mu\le b\max(1,|\zeta|)^{-1/2}$. Indeed, for $0\le\rho<1$ write $(1-w)^{-1/4}=\sum_{k\ge0}\beta_kw^k$, $\beta_k>0$. By Parseval,
$\int|1-\rho z|^{-1/2}d\mu=\sum_k\beta_k^2\rho^{2k}$, which increases with $\rho$ and tends to $b$ as $\rho\to1$ by dominated convergence, because $|1-z|\le|1-\rho z|+(1-\rho)\le2|1-\rho z|$ on $|z|=1$.
By rotation invariance this is the claim for $|\zeta|\le1$; for $|\zeta|>1$ use $|z-\zeta|=|\zeta|\,|1-z/\zeta|$.

(iii) By Hölder's inequality with $d$ exponents equal to $D$ (and, if $d<D$, the function $1$ with exponent $D/(D-d)$),
$$\int|q|^{-1/(2D)}d\mu=|a|^{-1/(2D)}\int\prod_{i=1}^d|z-\zeta_i|^{-1/(2D)}d\mu\le|a|^{-1/(2D)}\prod_{i=1}^d\Big(\int|z-\zeta_i|^{-1/2}d\mu\Big)^{1/D}\le b^{d/D}M^{-1/(2D)}\le b\,M^{-1/(2D)},$$
since $b=\sum_k\beta_k^2\ge\beta_0^2=1$. By (i), $M^{-1/(2D)}\le(2^d/\|q\|_2)^{1/(2D)}\le\sqrt2\,\|q\|_2^{-1/(2D)}=\sqrt2(\int H)^{-1/(4D)}$. This is the inequality.

Value of $b$: $b=\Gamma(\frac12)/\Gamma(\frac34)^2=1.1803\ldots$, so $B=1.669\ldots<\sqrt3$. A check by hand: $\beta_1=\frac14$, $\beta_2=\frac5{32}$, $\beta_3=\frac{15}{128}$, $\beta_4=\frac{195}{2048}$, and for $k\ge5$
$\beta_k=\beta_4\prod_{i=5}^k(1-\frac3{4i})\le\beta_4(5/(k+1))^{3/4}$, so $\sum_{k\ge5}\beta_k^2\le\beta_4^2\,5^{3/2}\int_5^\infty x^{-3/2}dx=10\beta_4^2<0.091$ and $b<1+0.0625+0.0245+0.0138+0.0091+0.091=1.2009<\sqrt{3/2}$. $\square$

### 1.2 Several variables

**Lemma 2.** Let $t\ge0$ and let $f\not\equiv0$ be a polynomial in $z_1,\dots,z_t$ of degree at most $D$ in each variable. Then $E|f|^{-1/(2D)}\le B^t\|f\|_2^{-1/(2D)}$.

*Proof.* Put $H_0=|f|^2$ and let $H_i$ be the integral of $|f|^2$ over $z_1,\dots,z_i$; so $H_t=\|f\|_2^2$. For fixed $z_{i+1},\dots,z_t$ the function $H_{i-1}$ is, as a function of $z_i$, a nonnegative
trigonometric polynomial of degree at most $D$ with mean $H_i$. If $H_i>0$, Lemma 1 gives $E_{z_i}H_{i-1}^{-1/(4D)}\le BH_i^{-1/(4D)}$; if $H_i=0$ the right-hand side is $+\infty$. Integrate over $z_{i+1},\dots,z_t$ and
iterate: $E|f|^{-1/(2D)}=EH_0^{-1/(4D)}\le B^tH_t^{-1/(4D)}$. $\square$

### 1.3 Integration over a random set of variables

**Lemma 3.** Let $F,\kappa,\lambda,f$ be as in P2 and $0\le\sigma\le1$. Let $S\subset[r]$ be random, containing each $i$ independently with probability $\sigma$. Let $G_S$ be the integral of $|f|^2$ over the variables $z_i$, $i\in S$
(a function of $z_{S^c}$). Then
$$\mathbf E_S\,P(G_S\le\tfrac12)\le4\lambda^4e^{-\kappa\sigma r}.$$

*Proof.* Let $g=|f|^2=\sum_k\hat g(k)z^k$. Then $\hat g(0)=\|f\|_2^2=1$, and if $k\ne0$ and $\hat g(k)\ne0$, then $k=m-m'$ with distinct $m,m'\in F$, so $|\operatorname{supp}k|\ge\kappa r$. Further
$\sum_{k\ne0}|\hat g(k)|^2=\|g\|_2^2-1=\|f\|_4^4-1\le\lambda^4$. Integration over $z_S$ removes exactly the frequencies with $S\cap\operatorname{supp}k\ne\emptyset$, so $G_S-1=\sum_{k\ne0,\ S\cap\operatorname{supp}k=\emptyset}\hat g(k)z^k$ and
$$\mathbf E_S\|G_S-1\|_2^2=\sum_{k\ne0}|\hat g(k)|^2(1-\sigma)^{|\operatorname{supp}k|}\le(1-\sigma)^{\kappa r}\lambda^4\le e^{-\kappa\sigma r}\lambda^4 .$$
By Chebyshev's inequality $P(G_S\le\frac12)\le4\|G_S-1\|_2^2$. $\square$

### 1.4 End of the proof of P2

Let $\varepsilon=e^{-u}$, $u\ge0$, and $t=\dfrac{u}{4D(B-1)}$.

*Case $t\le r$.* Let $S$ be as in Lemma 3 with $\sigma=t/r$. Fix $S$ and a point $z_{S^c}$ with $G_S(z_{S^c})>\frac12$. As a function of the $|S|$ variables $z_S$, $f$ is a polynomial of degree at most $D$ in each variable with squared $L^2$ norm
$G_S(z_{S^c})>\frac12$. By Lemma 2 and Markov's inequality the conditional probability of $|f|\le\varepsilon$ is at most $\varepsilon^{1/(2D)}B^{|S|}2^{1/(4D)}$. Hence, for every $S$, $P(|f|\le\varepsilon)\le P(G_S\le\frac12)+2B^{|S|}\varepsilon^{1/(2D)}$. We average over $S$.
Since $\mathbf E_SB^{|S|}=(1+\sigma(B-1))^r\le e^{(B-1)t}$,
$$P(|f|\le\varepsilon)\le4\lambda^4e^{-\kappa t}+2e^{(B-1)t-u/(2D)}=4\lambda^4e^{-\kappa u/(4D(B-1))}+2e^{-u/(4D)}.$$
*Case $t>r$.* Lemma 2 with all $r$ variables gives $P(|f|\le\varepsilon)\le\varepsilon^{1/(2D)}B^r\le e^{-u/(2D)+(B-1)r}\le e^{-u/(4D)}$.

Since $B-1<\sqrt3-1<\log3$, $\kappa\le1<\log3$ and $\lambda\ge1$, in both cases $P(|f|\le\varepsilon)\le6\lambda^4\varepsilon^{\gamma}$ with $\gamma=\dfrac{\kappa}{4(n-1)\log3}$. This is P2 with $C=6$. $\blacksquare$

## 2. Proof of P3

Let $s=(p-2)/2>0$, $f$ with spectrum in $F$, $\|f\|_2=1$, and $X=\max(0,\log(1/|f|))$. By P2, $P(X\ge u)\le\min(1,6\lambda^4e^{-\gamma u})$ for $u>0$. Put $u_0=\gamma^{-1}\log(6\lambda^4)$. Then $P(X\ge u_0+v)\le e^{-\gamma v}$ for $v\ge0$, so
$X$ is stochastically dominated by $u_0+\gamma^{-1}\mathcal E$ with a standard exponential variable $\mathcal E$. Also $1+1/|f|\le2\max(1,1/|f|)$, so $\log(1+1/|f|)\le\log2+X$. Therefore
$$\int\log^s(1+1/|f|)\,dP\le3^s\big(1+u_0^s+\gamma^{-s}\Gamma(s+1)\big)\le C(p,n,\kappa)(1+\log\lambda)^{s},$$
where we used $(x+y+z)^s\le3^s\max(x,y,z)^s\le 3^s(x^s+y^s+z^s)$ and $\lambda\ge1$. $\blacksquare$

## 3. Proof of P1

Fix $q>4$, $q'=q/(q-1)$, and put $\kappa=\frac14-\frac1q\in(0,\frac14)$.

### 3.1 The finite sets

Let $n$ be an odd prime with $n^{\kappa/2}\ge2\sqrt2\,q$. **Claim.** For every even $r\ge2$ there is $F\subset\{0,\dots,n-1\}^r$ such that

1. $m_1+m_2=m_3+m_4$ with $m_i\in F$ implies $\{m_1,m_2\}=\{m_3,m_4\}$; hence $\lambda_4(F)\le2^{1/4}$;
2. distinct points of $F$ have Hamming distance at least $\kappa r$;
3. $|F|^{1/2}\big(q\,n^{1/q}\big)^{-r}\ge2^r$.

*Proof.* Let $r=2k$, let $\mathbb K$ be the field with $n^k$ elements and identify $\mathbb K\times\mathbb K$ with $\mathbb F_n^{r}$ as an additive group (choose a basis of $\mathbb K$ over $\mathbb F_n$). Let $A=\{(x,x^2):x\in\mathbb K\}$. If
$(x,x^2)+(y,y^2)=(x',x'^2)+(y',y'^2)$, then $x+y=x'+y'$ and $2xy=(x+y)^2-(x^2+y^2)=2x'y'$; as $n$ is odd, $xy=x'y'$, so $\{x,y\}=\{x',y'\}$ (the roots of one quadratic polynomial). Let $\tilde A\subset\{0,\dots,n-1\}^r$ be the set of
representatives of the points of $A$. Reduction modulo $n$ is a homomorphism which is injective on the box, so $\tilde A$ satisfies 1, and so does each of its subsets. $|\tilde A|=n^{r/2}$. Let $F$ be a maximal subset of $\tilde A$ with property 2. By maximality the sets
$\{m':|\operatorname{supp}(m'-m)|<\kappa r\}$, $m\in F$, cover $\tilde A$, and each has at most $\sum_{i<\kappa r}\binom ri(n-1)^i\le2^rn^{\kappa r}$ points. So $|F|\ge n^{(1/2-\kappa)r}2^{-r}$, and
$$|F|^{1/2}(qn^{1/q})^{-r}\ge\big(n^{\frac14-\frac\kappa2-\frac1q}\,2^{-1/2}q^{-1}\big)^r=\big(n^{\kappa/2}2^{-1/2}q^{-1}\big)^r\ge2^r .$$
The bound for $\lambda_4$: if $f=\sum_{m\in F}c_mz^m$, then by 1 each frequency of $f^2$ has one unordered representation, so $\|f\|_4^4=\|f^2\|_2^2=\sum_m|c_m|^4+\sum_{\{m,m'\},m\ne m'}|2c_mc_{m'}|^2=2\big(\sum|c_m|^2\big)^2-\sum|c_m|^4\le2\|f\|_2^4$. $\square$

By P2 there are $A_0\geq 1$ and $\gamma\in(0,\frac12]$, **depending only on $q$ (through $n,\kappa$) and not on $r$**, such that for each of these sets $F$
$$P(|h|\le\varepsilon\|h\|_2)\le A_0\varepsilon^\gamma\qquad(0<\varepsilon\le1,\ h\text{ with spectrum in }F,\ h\ne0).\tag{3.1}$$

Let $D_n(z)=\sum_{a=0}^{n-1}z^a$. Then
$$\|D_n\|_{L^{q'}(\mathbb T)}\le q\,n^{1/q}.\tag{3.2}$$
Indeed $|D_n(e^{i\theta})|\le\min(n,\pi/|\theta|)$ for $|\theta|\le\pi$, so $\int|D_n|^{q'}d\mu\le\frac1\pi\big(\frac\pi n n^{q'}+\pi^{q'}\int_{\pi/n}^\infty\theta^{-q'}d\theta\big)=n^{q'-1}\big(1+\frac1{q'-1}\big)=q\,n^{q'-1}$, and $(q'-1)/q'=1/q$, $q^{1/q'}\le q$.

### 3.2 A sublevel estimate that does not depend on the frequencies

**Lemma 4.** For every $M\ge1$ there are $C_M\ge1$ and $c_M\in(0,1]$ such that for all distinct integers $\lambda_1,\dots,\lambda_M$, all complex $b_1,\dots,b_M$ with $\max|b_j|\ge1$ and all $\varepsilon>0$
$$\mu\Big\{x:\Big|\sum_{j=1}^Mb_je^{i\lambda_jx}\Big|\le\varepsilon\Big\}\le C_M\varepsilon^{c_M}.$$

(This is a weak form of Nazarov's version of Turán's lemma, which gives $c_M=1/(M-1)$. The weak form is enough here and has a short proof.)

*Proof.* Induction on $M$. For $M=1$ take $C_1=c_1=1$. Let $M\ge2$ and let $g$ be the sum. For $\varepsilon\ge1$ there is nothing to prove, so let $0<\varepsilon<1$, and put $\delta=\varepsilon^{1/8}<1$. Dividing by $\max|b_j|\ge1$ only enlarges the set, so assume $\max|b_j|=1$.
Multiplying by a character we may assume $0=\lambda_1<\lambda_2<\dots<\lambda_M=:N$.

*Case $|b_M|\le\delta$.* Then $\tilde g=g-b_Me^{iNx}$ has $M-1$ frequencies, its largest coefficient has modulus $1$, and $|g|\le\varepsilon$ implies $|\tilde g|\le\varepsilon+\delta\le2\delta$. So $\mu\{|g|\le\varepsilon\}\le C_{M-1}(2\delta)^{c_{M-1}}\le2C_{M-1}\varepsilon^{c_{M-1}/8}$.

*Case $|b_M|>\delta$.* The derivative $g'=\sum_{j\ge2}i\lambda_jb_je^{i\lambda_jx}$ has $M-1$ frequencies, and its coefficient at $N$ has modulus greater than $N\delta$. By the induction hypothesis for $g'/(N\delta)$, $\mu\{|g'|\le N\delta^2\}\le C_{M-1}\delta^{c_{M-1}}$. Also $|g''|\le MN^2$.
Divide the circle into $K=\lceil4\pi MN\delta^{-2}\rceil$ arcs of equal length $\ell\le\delta^2/(2MN)$. Let $I$ be one of them, containing a point $x_0$ with $|g'(x_0)|>N\delta^2$. On $I$ we have $|g'-g'(x_0)|\le MN^2\ell\le\frac12N\delta^2<\frac12|g'(x_0)|$, so for $x,y\in I$
$|g(x)-g(y)|\ge|g'(x_0)||x-y|-\frac12|g'(x_0)||x-y|\ge\frac12N\delta^2|x-y|$. Hence $\{x\in I:|g(x)|\le\varepsilon\}$ has diameter at most $4\varepsilon/(N\delta^2)$. Summing over at most $K\le5\pi MN\delta^{-2}$ arcs and dividing by $2\pi$,
$$\mu\{|g|\le\varepsilon\}\le C_{M-1}\delta^{c_{M-1}}+\frac1{2\pi}\cdot\frac{5\pi MN}{\delta^2}\cdot\frac{4\varepsilon}{N\delta^2}=C_{M-1}\varepsilon^{c_{M-1}/8}+10M\varepsilon^{1/2}.$$
So $C_M=2C_{M-1}+10M$ and $c_M=c_{M-1}/8$ work. $\square$

### 3.3 Sums of independent blocks

**Lemma 5.** Let $A_0\ge1$, $0<\gamma\le\frac12$. There is $C=C(A_0,\gamma)$ with the following property. Let $Y_1,\dots,Y_J$ be complex random variables and $\zeta_1,\dots,\zeta_J$ uniformly distributed on the unit circle, all independent. Let $a_j>0$, $\sum a_j^2=1$, and
$P(|Y_j|\le\varepsilon a_j)\le A_0\varepsilon^\gamma$ for $0<\varepsilon\le1$ and all $j$. Then
$$\sup_{w\in\mathbb C}P\Big(\Big|\sum_j\zeta_jY_j-w\Big|\le\varepsilon\Big)\le C\varepsilon^{\gamma/4}\qquad(0<\varepsilon\le1).$$

*Proof.* Let $a=\max a_j=a_{j_0}$.

*Case $a\ge\varepsilon^{1/2}$.* Fix all variables except $\zeta_{j_0}$. For $y\ne0$, $v\in\mathbb C$, the set $\{|\zeta|=1:|\zeta y-v|\le\varepsilon\}$ has normalized measure at most $\varepsilon/|y|$: put $\rho=\varepsilon/|y|$; if $\rho\ge1$ this is trivial; if $\rho<1$ the set is the part of the unit circle in a disc of radius $\rho<1$, which is an arc of
opening $\vartheta\le\pi$ whose chord $2\sin(\vartheta/2)$ is at most $2\rho$, so $\vartheta\le2\arcsin\rho\le\pi\rho$. On the event $|Y_{j_0}|>\varepsilon^{1/4}a$ we have $\varepsilon/|Y_{j_0}|\le\varepsilon^{1/4}$. The complementary event has probability at most $A_0\varepsilon^{\gamma/4}$. In total at most $(A_0+1)\varepsilon^{\gamma/4}$.

*Case $a<\varepsilon^{1/2}$.* Let $\varphi_j(\xi)=E\exp(i\operatorname{Re}(\zeta_jY_j\bar\xi))=EJ_0(|\xi||Y_j|)$, $\xi\in\mathbb C$, where $J_0(s)=\frac1{2\pi}\int_0^{2\pi}\cos(s\cos\theta)d\theta$. There is an absolute $c_0\in(0,1)$ with $|J_0(s)|\le1-c_0\min(1,s^2)$ for $s\ge0$: the function $(1-|J_0(s)|)/\min(1,s^2)$ is continuous and
positive on $(0,\infty)$ (for $s>0$ the function $\theta\mapsto|\cos(s\cos\theta)|$ is not identically $1$), and it tends to $\frac14$ at $0$ and to $1$ at $\infty$. Choose $\beta=\beta(A_0,\gamma)\in(0,1)$ with $A_0\beta^\gamma\le\frac12$. Then $P(|Y_j|>\beta a_j)\ge\frac12$, so
$$|\varphi_j(\xi)|\le1-c_0E\min(1,|\xi|^2|Y_j|^2)\le1-\tfrac{c_0\beta^2}2\min(1,|\xi|^2a_j^2)\le\exp\big(-c_1a_j^2\min(a^{-2},|\xi|^2)\big),\qquad c_1=\tfrac{c_0\beta^2}2,$$
because $a_j\le a$ gives $\min(1,|\xi|^2a_j^2)\ge a_j^2\min(a^{-2},|\xi|^2)$. Multiplying over $j$ and using $\sum a_j^2=1$, the characteristic function $\varphi$ of $Y=\sum\zeta_jY_j$ satisfies $|\varphi(\xi)|\le e^{-c_1|\xi|^2}+e^{-c_1/a^2}\le e^{-c_1|\xi|^2}+e^{-c_1/\varepsilon}$.
From $\mathbf 1_{|x|\le\varepsilon}\le\sqrt e\,e^{-|x|^2/(2\varepsilon^2)}=\sqrt e\,\frac{\varepsilon^2}{2\pi}\int_{\mathbb C}e^{-\varepsilon^2|\xi|^2/2}e^{i\operatorname{Re}(x\bar\xi)}d\xi$ we get
$$P(|Y-w|\le\varepsilon)\le\sqrt e\,\frac{\varepsilon^2}{2\pi}\int_{\mathbb C}e^{-\varepsilon^2|\xi|^2/2}|\varphi(\xi)|d\xi\le\sqrt e\Big(\frac{\varepsilon^2}{2c_1}+e^{-c_1/\varepsilon}\Big)\le C\varepsilon^{\gamma/4}.\qquad\square$$

### 3.4 The set $\Lambda$

For $j\ge1$ let $r_j=2j$ and let $F_j$ be the set of Section 3.1 with $r=r_j$. Let $M_k=\sum_{j\le k}|F_j|$. These sets are fixed now, before any frequency is chosen.

*Scales.* Choose $0=U_0<U_1<U_2<\cdots$, $U_k\ge k$, such that for each $k\ge1$ and all $u\ge U_k$
$$C_{M_k+1}\big((2M_k)^{1/2}e^{1-u}\big)^{c_{M_k+1}}\le e^{-\sqrt u}\tag{3.3}$$
with the constants of Lemma 4. This is possible, since the left-hand side decays exponentially in $u$. **$U_k$ depends only on $M_k$, not on frequencies.** Put $\eta_j=2^{-j}e^{-U_j}$.

*Frequencies.* We choose positive integers $N_{1,0},N_{1,1},\dots,N_{1,r_1},N_{2,0},\dots,N_{2,r_2},N_{3,0},\dots$ in this order and put
$$\Lambda_j=\Big\{N_{j,0}+\sum_{i=1}^{r_j}m_iN_{j,i}:m\in F_j\Big\},\qquad\Lambda=\bigcup_{j\ge1}\Lambda_j .$$
For a function $\Phi$ on $\mathbb T^{1+r_j}$ (variables $\zeta,z_1,\dots,z_{r_j}$) or on $\mathbb T^{2+r_j}$ (variables $e^{ix},\zeta,z$) write $\Phi^\sharp(x)$ for the function on $\mathbb T$ obtained by the substitution $\zeta=e^{iN_{j,0}x}$, $z_i=e^{iN_{j,i}x}$. So for $h$ with spectrum in $F_j$,
$(\zeta h)^\sharp$ is the general element of $L^2_{\Lambda_j}$, with the same $L^2$ norm as $h$ (the frequencies are distinct by (3.4) below).

Suppose the blocks $1,\dots,j-1$ are chosen. We claim that there is an integer $Q_j\ge1$, depending only on $\Lambda_1,\dots,\Lambda_{j-1}$, $F_j$, $U_j$ (and $q$), such that the condition
$$\text{each }N_{j,i}\ (0\le i\le r_j)\text{ is greater than }2nQ_j\,(1+\text{the sum of all integers }N_{\cdot,\cdot}\text{ chosen before it})\tag{3.4}$$
implies the following two statements.

**(R$_j$)** For all $g\in L^2_{\Lambda_1\cup\dots\cup\Lambda_{j-1}}$ with $\|g\|_2\le1$, all $h$ with spectrum in $F_j$ and $\|h\|_2\le1$, all $w\in\mathbb C$ and all $\varepsilon\ge e^{-U_j}$,
$$\mu\{x:|g(x)+(\zeta h)^\sharp(x)+w|\le\varepsilon\}\le(\mu\otimes P)\{(x,\zeta,z):|g(x)+\zeta h(z)+w|\le(1+2^{-j})\varepsilon\}+\eta_j .$$

**(T$_j$)** For $g_j(\zeta,z)=\zeta\prod_{i=1}^{r_j}D_n(z_i)$ we have $\|g_j^\sharp\|_{L^{q'}(\mathbb T)}^{q'}\le2\|g_j\|_{L^{q'}(\mathbb T^{1+r_j})}^{q'}$.

*Proof.* If $T$ is a trigonometric polynomial on $\mathbb T^{2+r_j}$ with all frequencies $(k_{-1},k_0,\dots,k_{r_j})$ in $[-Q_j,Q_j]^{2+r_j}$, then (3.4) implies $\int_{\mathbb T}T^\sharp d\mu=\int T\,d(\mu\otimes P)$. Indeed the integral of the character $k$ after substitution is the integral of
$\exp(i(k_{-1}+\sum_ik_iN_{j,i})x)$, and for $k\ne0$ the integer $k_{-1}+\sum_ik_iN_{j,i}$ is not zero: if some $k_i\ne0$ with $i\ge0$, take the largest such $i$; then $|k_iN_{j,i}|\ge N_{j,i}>Q_j(1+\sum_{i'<i}N_{j,i'})$.

(R$_j$): let $\psi(s)=1$ for $s\le1$, $\psi(s)=0$ for $s\ge1+2^{-j}$, $\psi$ linear in between. Put $\Psi(x,\zeta,z)=\psi(|g(x)+\zeta h(z)+w|/\varepsilon)$. All coefficients of $g$ and $h$ are at most $1$ in modulus, and the frequencies of $g(x)+\zeta h(z)$ belong to a finite set determined by $\Lambda_1,\dots,\Lambda_{j-1},F_j$.
So $g(x)+\zeta h(z)$ is Lipschitz with a constant $L_j$ depending only on these sets, and $\Psi$ is Lipschitz with constant $2^je^{U_j}L_j$ (in the metric $\sum_i|\theta_i-\theta_i'|$ on $\mathbb T^{2+r_j}$), for all admissible $g,h,w,\varepsilon$. Convolution with the product Fejér kernel of order $Q$ changes such a function by at most
$2^je^{U_j}L_j(2+r_j)\int|\theta|K_Q(\theta)d\mu(\theta)$, which tends to $0$ as $Q\to\infty$. So for $Q_j$ large enough each such $\Psi$ is within $\eta_j/2$, uniformly, of a trigonometric polynomial with frequencies in $[-Q_j,Q_j]^{2+r_j}$. Hence
$\mu\{|g+(\zeta h)^\sharp+w|\le\varepsilon\}\le\int\Psi^\sharp d\mu\le\int\Psi\,d(\mu\otimes P)+\eta_j$, which is at most the right-hand side of (R$_j$).

(T$_j$): $|g_j|^{q'}$ is continuous, so for $Q_j$ large there is a trigonometric polynomial $T$ with frequencies in $[-Q_j,Q_j]^{1+r_j}$ and $\||g_j|^{q'}-T\|_\infty\le\frac12\int|g_j|^{q'}dP$; then $\int|g_j^\sharp|^{q'}d\mu\le\int T\,dP+\frac12\int|g_j|^{q'}dP\le2\int|g_j|^{q'}dP$. $\square$

We choose $Q_j$ in this way and then the $N_{j,i}$ according to (3.4). This defines $\Lambda$, a set of positive integers. By (3.4), an integer combination $\sum\epsilon_{j,i}N_{j,i}$ (finitely many terms) with $|\epsilon_{j,i}|\le2(n-1)$ vanishes only if all $\epsilon_{j,i}=0$:
$$\text{the largest index with }\epsilon_{j,i}\ne0\text{ would give }N_{j,i}\le2(n-1)\cdot(\text{sum of the earlier ones})<N_{j,i}.\tag{3.5}$$

### 3.5 Proof of (b)

Let $\lambda_1+\lambda_2=\lambda_3+\lambda_4$, $\lambda_l=N_{j_l,0}+\sum_im^{(l)}_iN_{j_l,i}$ with $m^{(l)}\in F_{j_l}$. Let $v_l$ be the coefficient vector of $\lambda_l$; its entries are in $\{0,\dots,n-1\}$ (note $n\ge2$). The entries of $v_1+v_2-v_3-v_4$ are at most $2(n-1)$ in modulus, so by (3.5) $v_1+v_2=v_3+v_4$. The entries with
second index $0$ show $\{j_1,j_2\}=\{j_3,j_4\}$ as multisets. If $j_1\ne j_2$, we may assume $j_3=j_1$, $j_4=j_2$, and the entries in the blocks $j_1$ and $j_2$ give $m^{(1)}=m^{(3)}$, $m^{(2)}=m^{(4)}$. If $j_1=j_2=j$, then $m^{(1)}+m^{(2)}=m^{(3)}+m^{(4)}$ in $\mathbb Z^{r_j}$ and property 1 of $F_j$ gives
$\{m^{(1)},m^{(2)}\}=\{m^{(3)},m^{(4)}\}$. In all cases $\{\lambda_1,\lambda_2\}=\{\lambda_3,\lambda_4\}$. As in Section 3.1 this gives $\lambda_4(\Lambda)\le2^{1/4}$ (first for finite sums, then by density and Fatou's lemma). $\blacksquare$

### 3.6 Proof of (c)

Let $h_j(x)=\sum_{\lambda\in\Lambda_j}e^{i\lambda x}$. The frequencies of $g_j^\sharp=\sum_{m\in\{0,\dots,n-1\}^{r_j}}\exp(i(N_{j,0}+\sum_im_iN_{j,i})x)$ are distinct by (3.5), and $\Lambda_j$ is among them. So, by Hölder's inequality, (T$_j$) and (3.2),
$$|F_j|=\int_{\mathbb T}h_j\overline{g_j^\sharp}\,d\mu\le\|h_j\|_q\|g_j^\sharp\|_{q'}\le2\|h_j\|_q\big(q\,n^{1/q}\big)^{r_j}.$$
Since $\|h_j\|_2=|F_j|^{1/2}$, property 3 of $F_j$ gives $\|h_j\|_q/\|h_j\|_2\ge\frac12|F_j|^{1/2}(qn^{1/q})^{-r_j}\ge\frac12\,2^{r_j}\to\infty$. So $\lambda_q(\Lambda)=\infty$. $\blacksquare$

### 3.7 Proof of (a)

*Finite sums.* Let $f\in L^2_{\Lambda_1\cup\dots\cup\Lambda_J}$, $\|f\|_2=1$, $u\ge0$, $\varepsilon=e^{-u}$. Write $f=\sum_{j\le J}(\zeta h_j)^\sharp$ with $h_j$ having spectrum in $F_j$, $\sum\|h_j\|_2^2=1$. If $u\ge U_J$ put $k=J$; otherwise let $0\le k<J$ be such that $U_k\le u<U_{k+1}$. Let
$g=\sum_{j\le k}(\zeta h_j)^\sharp$ and $Y=\sum_{j=k+1}^J\zeta_jh_j(z^{(j)})$, where all $\zeta_j$ and all coordinates of all $z^{(j)}$ are independent and uniform on the circle, and independent of $x$.

We replace the blocks $J,J-1,\dots,k+1$ by independent copies, the last one first. Let $\varepsilon_J=\varepsilon$, $\varepsilon_{j-1}=(1+2^{-j})\varepsilon_j$, and
$$\Theta_j=(\mu\otimes P)\Big\{\Big|g(x)+\sum_{i=k+1}^{j}(\zeta h_i)^\sharp(x)+\sum_{i=j+1}^J\zeta_ih_i(z^{(i)})\Big|\le\varepsilon_j\Big\},\qquad k\le j\le J .$$
For $k<j\le J$ we fix the variables $\zeta_i,z^{(i)}$, $i>j$, and apply (R$_j$) with $w=\sum_{i>j}\zeta_ih_i(z^{(i)})$; this is allowed because $\varepsilon_j\ge\varepsilon>e^{-U_{k+1}}\ge e^{-U_j}$. Integration over the fixed variables gives $\Theta_j\le\Theta_{j-1}+\eta_j$. Since $\prod_{j\ge1}(1+2^{-j})\le e$ and
$\sum_{j>k}\eta_j\le e^{-U_{k+1}}\le e^{-u}$,
$$\mu\{|f|\le\varepsilon\}=\Theta_J\le(\mu\otimes P)\{|g(x)+Y|\le e\varepsilon\}+e^{-u}\tag{3.6}$$
(for $k=J$ this is trivial, with $Y=0$).

*Case $\|Y\|_2^2=\sum_{j>k}\|h_j\|_2^2=:b^2\ge\frac12$.* For fixed $x$ apply Lemma 5 to $Y/b$, with the blocks $h_j\ne0$, $a_j=\|h_j\|_2/b$; the hypothesis is (3.1). The first term in (3.6) is at most $C(e\sqrt2\,\varepsilon)^{\gamma/4}$ (trivially so if $e\sqrt2\,\varepsilon>1$, with $C\geq 1$).

*Case $\|g\|_2^2>\frac12$.* Then $k\ge1$ and $u\ge U_k$. Fix the variables of $Y$, so $Y=w$ is a constant. The function $g+w$ has its frequencies in $\Lambda_1\cup\dots\cup\Lambda_k\cup\{0\}$, a set of $M_k+1$ integers ($0\notin\Lambda$), and its largest coefficient is at least $\|g\|_2M_k^{-1/2}\ge(2M_k)^{-1/2}$ in modulus. By Lemma 4 and (3.3) the
first term in (3.6) is at most $C_{M_k+1}((2M_k)^{1/2}e\varepsilon)^{c_{M_k+1}}\le e^{-\sqrt u}$.

So $\mu\{|f|\le e^{-u}\}\le C'e^{-\gamma u/4}+e^{-\sqrt u}+e^{-u}\le C''e^{-c\sqrt u}$ for all $u\ge0$, with $c=\gamma/4$ and $C''$ depending only on $q$ (for $u\le1$ the bound is trivial if $C''\ge e$; for $u\ge1$ use $u\ge\sqrt u$).

*General $f$.* Let $f\in L^2_\Lambda$, $\|f\|_2=1$, and let $f_J$ be its partial sum over $\Lambda_1\cup\dots\cup\Lambda_J$. Then $f_J\to f$ in $L^2$ and $\|f_J\|_2\to1$. For $J$ large $\|f_J\|_2\ge\frac12$, hence
$$\mu\{|f|\le e^{-u}\}\le\mu\{|f_J|\le2e^{-u}\}+\mu\{|f-f_J|\ge e^{-u}\}\le\mu\{|f_J|/\|f_J\|_2\le4e^{-u}\}+e^{2u}\|f-f_J\|_2^2 .$$
Let $J\to\infty$: $\mu\{|f|\le e^{-u}\}\le C''e^{-c\sqrt{(u-\log4)_+}}\le C''e^{c\sqrt{\log4}}e^{-c\sqrt u}$. This is (a).

*$K_p(\Lambda)<\infty$.* With $X=\max(0,\log(1/|f|))$ and $s=(p-2)/2$ we have $\log(1+1/|f|)\le\log2+X$ and $\mu\{X\ge u\}\le Ce^{-c\sqrt u}$ for $u>0$, uniformly in $f$, so $\int(\log2+X)^sd\mu$ is bounded by a constant depending only on $C,c,s$. $\blacksquare$

### 3.8 The conjecture

Let $p>4$ and $0<\varepsilon<p-4$. Apply P1 with $q=p-\varepsilon>4$: $K_p(\Lambda)<\infty$ (even $K_{\tilde p}(\Lambda)<\infty$ for all $\tilde p>2$), but $\Lambda$ is not a $\Lambda(p-\varepsilon)$-set. So "(c)$_p\Rightarrow$(b)$_{p-\varepsilon}$ for every $\varepsilon>0$" is false for every $p>4$. The sets here are $\Lambda(4)$-sets, so they say nothing about
(c)$_p\Rightarrow$(b)$_{q}$ with $q\le4$.

## 4. Remarks and tests of the statements

(To be completed.)

## 5. P4: literature

(In progress.)

## 6. Numerics

(In progress.)
