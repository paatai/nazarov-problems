Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): target `lambda-p-direction-two`, problem N127

Monday 21 December 2026, 15:28–16:10 PT. **Level 1**: only the hypotheses and conclusions in `blind_statements_A.md` were given. Read besides that brief: `targets/ROLES.md`, the problem sheet
`problems/N127-*/problem.tex`, and published literature (Section 5). No other file of the target folder or of `targets/` was opened, so no comparison with the written proof was made.
*Disclosure.* After the proofs were written, one directory listing of the target folder was made by mistake; it showed file names and sizes only. One web search returned the public front page of this project's repository among its results; it was not opened, and its excerpt contained nothing about these claims.

## 0. Verdicts

| claim | verdict | where |
|---|---|---|
| P2 (small-ball estimate, uniform in $r$) | **VALID**: complete own proof with $C=6$ and exactly the exponent $\gamma=\kappa/(4(n-1)\log 3)$ of the brief | Section 1 |
| P1 (main): (a), (b), (c) and the consequence for the conjecture | **VALID**: complete own proof; the only imported theorem is Fejér–Riesz, and its short proof is included | Section 3 |
| P3 (consequence) | **VALID** | Section 2 |
| P4 (literature) | consistent with our searches: we found nothing in print that contains or implies P1 or P2 | Section 5 |

No corrections to the statements are needed. Scope: the sets in P1 are $\Lambda(4)$-sets, so P1 refutes direction (ii) of the conjecture for every $p>4$ but says nothing about it for $2<p\le4$.

Notation. $D=n-1\ge1$, $[r]=\{1,\dots,r\}$; $P$, $E$ are Haar probability and expectation on a torus; $\mu$ is normalized Lebesgue measure on $\mathbb T$. For $k\in\mathbb Z^r$, $\operatorname{supp}k=\{i:k_i\neq0\}$; so the
Hamming distance of $m,m'$ is $|\operatorname{supp}(m-m')|$. "Trigonometric polynomial of degree at most $D$" in one variable means frequencies in $[-D,D]$.

## 1. Proof of P2

*Idea.* $|f|^2$ has mean $1$ and $L^2$ norm at most $\lambda^2$, and all its other frequencies have at least $\kappa r$ nonzero coordinates. So integrating $|f|^2$ over about $t$ randomly chosen variables gives $1$ up to an error
$\lambda^2e^{-\kappa t/2}$ in $L^2$. In those $t$ variables $f$ is a polynomial of degree at most $n-1$ in each one, and its negative moment of order $1/(2(n-1))$ costs only a factor $B^t$ with $B$ absolute. Then take $t\sim\log(1/\varepsilon)$.

### 1.1 One variable

**Lemma 1.** Let $H(e^{i\theta})=\sum_{|k|\le D}h_ke^{ik\theta}\ge0$ on the circle, $H\not\equiv0$. Then
$$\int_{\mathbb T}H^{-1/(4D)}d\mu\le B\Big(\int_{\mathbb T}H\,d\mu\Big)^{-1/(4D)},\qquad B=\sqrt2\,b,\quad b=\int_{\mathbb T}|1-z|^{-1/2}d\mu(z),\qquad 1<B<\sqrt3 .$$

*Proof.* **Factorization (Fejér–Riesz).** We claim $H=|q|^2$ on $|z|=1$ with a polynomial $q(z)=a\prod_{l=1}^d(z-\zeta_l)$, $a\ne0$, $0\le d\le D$. Since $H$ is real, $h_{-k}=\overline{h_k}$, so $R(z)=\sum_{|k|\le D}h_kz^{k+D}$ satisfies
$R(z)=z^{2D}\overline{R(1/\bar z)}$. If $R$ has a zero of order $m$ at $0$, this symmetry shows that $\deg R=2D-m$; so $R$ has $2(D-m)$ zeros in $\mathbb C\setminus\{0\}$, and they are symmetric under $\zeta\mapsto1/\bar\zeta$. Zeros on the circle have
even order, because $H(e^{i\theta})=e^{-iD\theta}R(e^{i\theta})\ge0$. So $R(z)=cz^m\prod_{l=1}^{D-m}(z-\zeta_l)(z-1/\bar\zeta_l)$. For $|z|=1$ we have $|z-1/\bar\zeta|=|\zeta|^{-1}|\bar\zeta z-1|=|\zeta|^{-1}|\zeta-z|$, so
$H=|R|=|c|\prod_l|\zeta_l|^{-1}\prod_l|z-\zeta_l|^2$ on $|z|=1$. This is the claim with $d=D-m$.

Put $M=|a|\prod_l\max(1,|\zeta_l|)$.

(i) The coefficient of $z^{d-j}$ in $q$ is $\pm a$ times an elementary symmetric function of the $\zeta_l$, so its modulus is at most $\binom djM$. Hence $\int H=\|q\|_2^2\le M^2\sum_j\binom dj^2=\binom{2d}dM^2\le4^dM^2$.

(ii) For every $\zeta\in\mathbb C$: $\int|z-\zeta|^{-1/2}d\mu\le b\max(1,|\zeta|)^{-1/2}$. Write $(1-w)^{-1/4}=\sum_{k\ge0}\beta_kw^k$, $\beta_k>0$, $\beta_0=1$. For $0\le\rho<1$, Parseval gives $\int|1-\rho z|^{-1/2}d\mu=\sum_k\beta_k^2\rho^{2k}$. This increases with $\rho$ and tends to $b$ as
$\rho\to1$ by dominated convergence, since $|1-z|\le|1-\rho z|+(1-\rho)\le2|1-\rho z|$. By rotation invariance the claim holds for $|\zeta|\le1$. For $|\zeta|>1$ use $|z-\zeta|=|\zeta||1-z/\zeta|$. In particular $b=\sum_k\beta_k^2\ge1$.

(iii) Hölder's inequality with $d$ exponents $D$ (and the function $1$ with exponent $D/(D-d)$ if $d<D$) gives
$$\int|q|^{-1/(2D)}d\mu\le|a|^{-1/(2D)}\prod_{l=1}^d\Big(\int|z-\zeta_l|^{-1/2}d\mu\Big)^{1/D}\le b^{d/D}M^{-1/(2D)}\le bM^{-1/(2D)}.$$
By (i), $M^{-1/(2D)}\le(2^d/\|q\|_2)^{1/(2D)}\le\sqrt2\,(\int H)^{-1/(4D)}$. This proves the inequality.

*Size of $B$.* $\beta_k=\prod_{i=1}^k(1-\frac3{4i})$, so $\beta_1^2,\dots,\beta_4^2\le0.0625,\,0.0245,\,0.0138,\,0.0091$. For $k\ge5$, $\beta_k\le\beta_4\exp(-\frac34\sum_{i=5}^k\frac1i)\le\beta_4(5/(k+1))^{3/4}$, so $\sum_{k\ge5}\beta_k^2\le\beta_4^25^{3/2}\int_5^\infty x^{-3/2}dx=10\beta_4^2<0.091$.
Hence $1\le b<1.2009<\sqrt{3/2}$ and $1<B<\sqrt3$. (Numerically $b=\Gamma(\frac12)/\Gamma(\frac34)^2=1.1803\ldots$, $B=1.6692\ldots$) $\square$

### 1.2 Several variables

**Lemma 2.** Let $t\ge0$ and let $f\not\equiv0$ be a polynomial in $z_1,\dots,z_t$ of degree at most $D$ in each variable. Then $E|f|^{-1/(2D)}\le B^t\|f\|_2^{-1/(2D)}$.

*Proof.* Let $H_0=|f|^2$ and let $H_i$ be the integral of $|f|^2$ over $z_1,\dots,z_i$, so $H_t=\|f\|_2^2>0$. For fixed $z_{i+1},\dots,z_t$, $H_{i-1}$ is a nonnegative trigonometric polynomial of degree at most $D$ in $z_i$ with mean $H_i$. If $H_i>0$, Lemma 1 gives
$E_{z_i}H_{i-1}^{-1/(4D)}\le BH_i^{-1/(4D)}$; if $H_i=0$ the right-hand side is $+\infty$. Integrate over $z_{i+1},\dots,z_t$ (Tonelli, values in $[0,\infty]$) and iterate: $E|f|^{-1/(2D)}=EH_0^{-1/(4D)}\le B^tH_t^{-1/(4D)}$. $\square$

### 1.3 Integration over a random set of variables

**Lemma 3.** Let $F,\kappa,\lambda,f$ be as in P2, $0\le\sigma\le1$, and let $S\subset[r]$ be random, containing each $i$ independently with probability $\sigma$. Let $G_S$ be the integral of $|f|^2$ over the variables $z_i$, $i\in S$ (a function of $z_{S^c}$). Then
$$\mathbf E_S\,P(G_S\le\tfrac12)\le4\lambda^4e^{-\kappa\sigma r}.$$

*Proof.* Let $g=|f|^2=\sum_k\hat g(k)z^k$. Then $\hat g(0)=1$. If $k\ne0$ and $\hat g(k)\ne0$, then $k=m-m'$ with distinct $m,m'\in F$, so $|\operatorname{supp}k|\ge\kappa r$. Also $\sum_{k\ne0}|\hat g(k)|^2=\|f\|_4^4-1\le\lambda^4$. Integration over $z_S$ keeps
exactly the frequencies with $S\cap\operatorname{supp}k=\emptyset$, so
$$\mathbf E_S\|G_S-1\|_2^2=\sum_{k\ne0}|\hat g(k)|^2(1-\sigma)^{|\operatorname{supp}k|}\le\lambda^4(1-\sigma)^{\kappa r}\le\lambda^4e^{-\kappa\sigma r},$$
and $P(G_S\le\frac12)\le4\|G_S-1\|_2^2$ by Chebyshev's inequality. $\square$

### 1.4 End of the proof of P2

Let $\varepsilon=e^{-u}$, $u\ge0$, and $t=\dfrac u{4D(B-1)}$.

*Case $t\le r$.* Take $\sigma=t/r$. Fix $S$ and $z_{S^c}$ with $G_S(z_{S^c})>\frac12$. As a function of the $|S|$ variables $z_S$, $f$ is a polynomial of degree at most $D$ in each variable with squared norm $G_S>\frac12$. By Lemma 2 and Markov's inequality,
$P_{z_S}(|f|\le\varepsilon)\le\varepsilon^{1/(2D)}B^{|S|}2^{1/(4D)}\le2B^{|S|}\varepsilon^{1/(2D)}$. So $P(|f|\le\varepsilon)\le P(G_S\le\frac12)+2B^{|S|}\varepsilon^{1/(2D)}$ for every $S$. Average over $S$ and use $\mathbf E_SB^{|S|}=(1+\sigma(B-1))^r\le e^{(B-1)t}$ and Lemma 3:
$$P(|f|\le\varepsilon)\le4\lambda^4e^{-\kappa t}+2e^{(B-1)t-u/(2D)}=4\lambda^4e^{-\kappa u/(4D(B-1))}+2e^{-u/(4D)} .$$
*Case $t>r$.* Lemma 2 with all $r$ variables gives $P(|f|\le\varepsilon)\le\varepsilon^{1/(2D)}B^r\le e^{-u/(2D)+(B-1)r}\le e^{-u/(4D)}$.

Since $B-1<\sqrt3-1<\log3$, $\kappa\le1<\log3$ and $\lambda\ge1$, in both cases $P(|f|\le\varepsilon)\le6\lambda^4\varepsilon^\gamma$ with $\gamma=\dfrac{\kappa}{4(n-1)\log3}$. $\blacksquare$

## 2. Proof of P3

Let $s=(p-2)/2>0$, $\|f\|_2=1$, $X=\max(0,\log(1/|f|))$. By P2, $P(X\ge u)\le\min(1,6\lambda^4e^{-\gamma u})$ for $u>0$. With $u_0=\gamma^{-1}\log(6\lambda^4)$, $P(X\ge u_0+v)\le e^{-\gamma v}$ for $v\ge0$, so $X$ is stochastically dominated by $u_0+\gamma^{-1}\mathcal E$, where
$\mathcal E$ is a standard exponential variable. Since $1+1/|f|\le2\max(1,1/|f|)$, we have $\log(1+1/|f|)\le\log2+X$. Using $(x+y+z)^s\le3^s(x^s+y^s+z^s)$ and $\log(6\lambda^4)\le4(1+\log\lambda)$ (as $\lambda\ge1$),
$$\int\log^s\!\big(1+\tfrac1{|f|}\big)dP\le3^s\big(1+u_0^s+\gamma^{-s}\Gamma(s+1)\big)\le C(p,n,\kappa)(1+\log\lambda)^s .\qquad\blacksquare$$

## 3. Proof of P1

Fix $q>4$, $q'=q/(q-1)$, $\kappa=\frac14-\frac1q\in(0,\frac14)$, and an odd prime $n$ with $n^{\kappa/2}\ge2\sqrt2\,q$. The proof takes finite sets $F_j\subset\{0,\dots,n-1\}^{r_j}$, $r_j\to\infty$, that are Sidon sets with large relative Hamming distance and are too large to be $\Lambda(q)$ uniformly.
P2 gives a small-ball estimate for each $F_j$ with constants independent of $j$. Then the $F_j$ are glued with very fast growing frequencies.

### 3.1 The finite sets

**Claim.** For every even $r\ge2$ there is $F\subset\{0,\dots,n-1\}^r$ such that

1. $m_1+m_2=m_3+m_4$, $m_i\in F$, implies $\{m_1,m_2\}=\{m_3,m_4\}$; hence $\lambda_4(F)\le2^{1/4}$;
2. distinct points of $F$ have Hamming distance at least $\kappa r$;
3. $|F|^{1/2}(q\,n^{1/q})^{-r}\ge2^r$.

*Proof.* Let $r=2k$, let $\mathbb K$ be the field with $n^k$ elements, and identify $\mathbb K\times\mathbb K$ with $\mathbb F_n^r$ as an additive group. The set $A=\{(x,x^2):x\in\mathbb K\}$ has property 1: if $x+y=x'+y'$ and $x^2+y^2=x'^2+y'^2$, then $2xy=2x'y'$, so $xy=x'y'$ because $n$ is odd, and
$\{x,y\}=\{x',y'\}$. Let $\tilde A\subset\{0,\dots,n-1\}^r$ be the set of representatives of $A$. Reduction mod $n$ is a homomorphism that is injective on the box, so $\tilde A$ and all its subsets have property 1; $|\tilde A|=n^{r/2}$. Let $F\subset\tilde A$ be maximal with property 2. By maximality
the sets $\{m'\in\{0,\dots,n-1\}^r:|\operatorname{supp}(m'-m)|<\kappa r\}$, $m\in F$, cover $\tilde A$, and each has at most $\sum_{i<\kappa r}\binom ri(n-1)^i\le2^rn^{\kappa r}$ points. So $|F|\ge n^{(1/2-\kappa)r}2^{-r}$ and
$$|F|^{1/2}(qn^{1/q})^{-r}\ge\big(n^{\frac14-\frac\kappa2-\frac1q}2^{-1/2}q^{-1}\big)^r=\big(n^{\kappa/2}2^{-1/2}q^{-1}\big)^r\ge2^r .$$
For $\lambda_4$: if $f=\sum_{m\in F}c_mz^m$, then by 1 each frequency of $f^2$ has exactly one representation up to order, so
$\|f\|_4^4=\|f^2\|_2^2=\sum_m|c_m|^4+\sum_{\{m,m'\},\,m\ne m'}4|c_m|^2|c_{m'}|^2=2(\sum|c_m|^2)^2-\sum|c_m|^4\le2\|f\|_2^4$. $\square$

By P2 (with $\lambda_4(F)^4\le2$) there are $A_0\ge1$ and $\gamma\in(0,\frac12]$, depending only on $q$ and **not on $r$**, such that for each of these sets $F$
$$P(|h|\le\varepsilon\|h\|_2)\le A_0\varepsilon^\gamma\qquad(0<\varepsilon\le1,\ h\ne0\text{ with spectrum in }F).\tag{3.1}$$

Let $D_n(z)=\sum_{a=0}^{n-1}z^a$. Then
$$\|D_n\|_{L^{q'}(\mathbb T)}\le q\,n^{1/q}.\tag{3.2}$$
Indeed $|D_n(e^{i\theta})|\le\min(n,\pi/|\theta|)$ for $|\theta|\le\pi$, so $\int|D_n|^{q'}d\mu\le\frac1\pi\big(\frac\pi nn^{q'}+\pi^{q'}\int_{\pi/n}^\infty\theta^{-q'}d\theta\big)=n^{q'-1}\big(1+\frac1{q'-1}\big)=qn^{q'-1}$; and $(q'-1)/q'=1/q$, $q^{1/q'}\le q$.

### 3.2 A sublevel estimate that depends only on the number of frequencies

**Lemma 4.** For every $M\ge1$ there are $C_M\ge1$, $c_M\in(0,1]$ such that for all distinct integers $\lambda_1,\dots,\lambda_M$, all $b_j\in\mathbb C$ with $\max|b_j|\ge1$, and all $\varepsilon>0$, $\mu\{x:|\sum_jb_je^{i\lambda_jx}|\le\varepsilon\}\le C_M\varepsilon^{c_M}$.

(A sharper form is known from Nazarov's Turán-type lemma. It is not used here.)

*Proof.* Induction on $M$. For $M=1$, $|g|=|b_1|\ge1$, so $C_1=c_1=1$ works. Let $M\ge2$ and let $g$ be the sum. If $\varepsilon\ge1$ there is nothing to prove. Let $0<\varepsilon<1$, $\delta=\varepsilon^{1/8}$. Dividing by $\max|b_j|\ge1$ enlarges the sublevel set, so assume
$\max|b_j|=1$. Order the frequencies and multiply by a character, so that $0=\lambda_1<\dots<\lambda_M=:N$.

*Case $|b_M|\le\delta$.* Then the maximum $1$ is attained for some $j<M$, and $\tilde g=g-b_Me^{iNx}$ satisfies $|\tilde g|\le\varepsilon+\delta\le2\delta$ where $|g|\le\varepsilon$. By induction $\mu\{|g|\le\varepsilon\}\le C_{M-1}(2\delta)^{c_{M-1}}\le2C_{M-1}\varepsilon^{c_{M-1}/8}$.

*Case $|b_M|>\delta$.* $g'=\sum_{j\ge2}i\lambda_jb_je^{i\lambda_jx}$ has $M-1$ frequencies, and its coefficient at $N$ exceeds $N\delta$ in modulus. By induction applied to $g'/(N\delta)$, $\mu\{|g'|\le N\delta^2\}\le C_{M-1}\delta^{c_{M-1}}$. Also $|g''|\le MN^2$. Divide the circle into $K=\lceil4\pi MN\delta^{-2}\rceil$ arcs of
length $\ell\le\delta^2/(2MN)$. Let $I$ be one of them that contains a point $x_0$ with $|g'(x_0)|>N\delta^2$. On $I$, $|g'-g'(x_0)|\le MN^2\ell\le\frac12N\delta^2<\frac12|g'(x_0)|$. So $|g(x)-g(y)|\ge\frac12|g'(x_0)||x-y|\ge\frac12N\delta^2|x-y|$ for $x,y\in I$, and $\{x\in I:|g(x)|\le\varepsilon\}$ has diameter at most
$4\varepsilon/(N\delta^2)$. Since $K\le5\pi MN\delta^{-2}$,
$$\mu\{|g|\le\varepsilon\}\le C_{M-1}\delta^{c_{M-1}}+\frac1{2\pi}\cdot\frac{5\pi MN}{\delta^2}\cdot\frac{4\varepsilon}{N\delta^2}=C_{M-1}\varepsilon^{c_{M-1}/8}+10M\varepsilon^{1/2}.$$
So $C_M=2C_{M-1}+10M$, $c_M=c_{M-1}/8$ work. $\square$

### 3.3 Sums of independent blocks

**Lemma 5.** Let $A_0\ge1$, $0<\gamma\le\frac12$. There is $C=C(A_0,\gamma)\ge1$ such that the following holds. Let $Y_1,\dots,Y_J$ be complex random variables, $\zeta_1,\dots,\zeta_J$ uniform on the unit circle, all independent. Let $a_j>0$, $\sum a_j^2=1$, and
$P(|Y_j|\le\varepsilon a_j)\le A_0\varepsilon^\gamma$ for $0<\varepsilon\le1$. Then $\sup_{w\in\mathbb C}P(|\sum_j\zeta_jY_j-w|\le\varepsilon)\le C\varepsilon^{\gamma/4}$ for $0<\varepsilon\le1$.

*Proof.* Let $a=\max a_j=a_{j_0}$.

*Case $a\ge\varepsilon^{1/2}$.* Fix all variables except $\zeta_{j_0}$. For $y\ne0$, $v\in\mathbb C$, the set $\{|\zeta|=1:|\zeta y-v|\le\varepsilon\}$ has normalized measure at most $\rho=\varepsilon/|y|$: this is trivial if $\rho\ge1$. If $\rho<1$, the set is an arc of the unit circle inside a disc of radius $\rho<1$, so it
contains no antipodal pair, its opening $\vartheta\le\pi$ satisfies $2\sin(\vartheta/2)\le2\rho$, and $\vartheta\le2\arcsin\rho\le\pi\rho$. On the event $|Y_{j_0}|>\varepsilon^{1/4}a$ we have $\varepsilon/|Y_{j_0}|<\varepsilon^{1/4}$, and the complementary event has probability at most $A_0\varepsilon^{\gamma/4}$. In
total at most $(A_0+1)\varepsilon^{\gamma/4}$.

*Case $a<\varepsilon^{1/2}$.* Let $\varphi_j(\xi)=E\exp(i\operatorname{Re}(\zeta_jY_j\bar\xi))=EJ_0(|\xi||Y_j|)$, $J_0(s)=\frac1{2\pi}\int_0^{2\pi}\cos(s\cos\theta)d\theta$. There is an absolute $c_0\in(0,1)$ with $|J_0(s)|\le1-c_0\min(1,s^2)$ for $s\ge0$: the function
$(1-|J_0(s)|)/\min(1,s^2)$ is continuous and positive on $(0,\infty)$ (for $s>0$, $|\cos(s\cos\theta)|<1$ on a set of positive measure) and has limits $\frac14$ at $0$ and $1$ at $\infty$. Choose $\beta\in(0,1)$, depending on $A_0,\gamma$, with $A_0\beta^\gamma\le\frac12$. Then $P(|Y_j|>\beta a_j)\ge\frac12$, so
$$|\varphi_j(\xi)|\le1-\tfrac{c_0\beta^2}2\min(1,|\xi|^2a_j^2)\le\exp\big(-c_1a_j^2\min(a^{-2},|\xi|^2)\big),\qquad c_1=\tfrac{c_0\beta^2}2 .$$
The last step uses $a_j\le a$. Multiply over $j$ and use $\sum a_j^2=1$. The characteristic function $\varphi$ of $Y=\sum\zeta_jY_j$ satisfies $|\varphi(\xi)|\le e^{-c_1|\xi|^2}+e^{-c_1/a^2}\le e^{-c_1|\xi|^2}+e^{-c_1/\varepsilon}$. From
$\mathbf 1_{|x|\le\varepsilon}\le\sqrt e\,e^{-|x|^2/(2\varepsilon^2)}=\sqrt e\,\frac{\varepsilon^2}{2\pi}\int_{\mathbb C}e^{-\varepsilon^2|\xi|^2/2}e^{i\operatorname{Re}(x\bar\xi)}d\xi$ we get
$$P(|Y-w|\le\varepsilon)\le\sqrt e\,\frac{\varepsilon^2}{2\pi}\int_{\mathbb C}e^{-\varepsilon^2|\xi|^2/2}|\varphi(\xi)|d\xi\le\sqrt e\Big(\frac{\varepsilon^2}{2c_1}+e^{-c_1/\varepsilon}\Big)\le C\varepsilon^{\gamma/4}.\qquad\square$$

### 3.4 Construction of $\Lambda$

Let $r_j=2j$ and let $F_j$ be the set of 3.1 with $r=r_j$. Let $M_k=\sum_{j\le k}|F_j|$. These sets are fixed before any frequency is chosen.

*Scales.* Choose $0=U_0<U_1<U_2<\cdots\to\infty$ such that for all $k\ge1$ and $u\ge U_k$
$$C_{M_k+1}\big((2M_k)^{1/2}e^{1-u}\big)^{c_{M_k+1}}\le e^{-\sqrt u}\tag{3.3}$$
with the constants of Lemma 4. This is possible because the left-hand side decays exponentially in $u$. **$U_k$ depends only on $M_k$, not on any frequencies.** Let $\eta_j=2^{-j}e^{-U_j}$.

*Frequencies.* We choose positive integers $N_{1,0},\dots,N_{1,r_1},N_{2,0},\dots,N_{2,r_2},\dots$ in this order and put $\Lambda_j=\{N_{j,0}+\sum_{i=1}^{r_j}m_iN_{j,i}:m\in F_j\}$, $\Lambda=\bigcup_j\Lambda_j$. For a function $\Phi$ of $(e^{ix},\zeta,z)\in\mathbb T^{2+r_j}$ (or of $(\zeta,z)$) let
$\Phi^\sharp(x)$ be the function on $\mathbb T$ obtained by $\zeta=e^{iN_{j,0}x}$, $z_i=e^{iN_{j,i}x}$. So for $h$ with spectrum in $F_j$, $(\zeta h)^\sharp$ runs over $L^2_{\Lambda_j}$, and $\|(\zeta h)^\sharp\|_2=\|h\|_2$ by (3.5) below.

Suppose blocks $1,\dots,j-1$ are chosen. **Claim.** There is an integer $Q_j\ge1$ depending only on $\Lambda_1,\dots,\Lambda_{j-1},F_j,U_j,q$ such that, if
$$\text{each }N_{j,i}\ (0\le i\le r_j)\text{ exceeds }2nQ_j(1+\text{the sum of all }N_{\cdot,\cdot}\text{ chosen before it}),\tag{3.4}$$
then:

**(R$_j$)** for all $g\in L^2_{\Lambda_1\cup\dots\cup\Lambda_{j-1}}$ with $\|g\|_2\le1$, all $h$ with spectrum in $F_j$ and $\|h\|_2\le1$, all $w\in\mathbb C$ and all $\varepsilon\ge e^{-U_j}$,
$$\mu\{x:|g(x)+(\zeta h)^\sharp(x)+w|\le\varepsilon\}\le(\mu\otimes P)\{(x,\zeta,z):|g(x)+\zeta h(z)+w|\le(1+2^{-j})\varepsilon\}+\eta_j;$$

**(T$_j$)** for $g_j(\zeta,z)=\zeta\prod_{i=1}^{r_j}D_n(z_i)$, $\|g_j^\sharp\|_{L^{q'}(\mathbb T)}^{q'}\le2\|g_j\|_{L^{q'}(\mathbb T^{1+r_j})}^{q'}$.

*Proof.* If $T$ is a trigonometric polynomial on $\mathbb T^{2+r_j}$ with frequencies $(k_{-1},k_0,\dots,k_{r_j})\in[-Q_j,Q_j]^{2+r_j}$, then (3.4) gives $\int T^\sharp d\mu=\int T\,d(\mu\otimes P)$: after substitution the character $k\ne0$ has frequency $k_{-1}+\sum_{i\ge0}k_iN_{j,i}\ne0$. (If the
largest $i\ge0$ with $k_i\ne0$ exists, then $|k_iN_{j,i}|\ge N_{j,i}>Q_j(1+\sum_{i'<i}N_{j,i'})$; otherwise $k_{-1}\ne0$.)

(R$_j$). Let $\psi(s)=1$ for $s\le1$, $0$ for $s\ge1+2^{-j}$, linear in between, and $\Psi=\psi(|g(x)+\zeta h(z)+w|/\varepsilon)$. All coefficients of $g$ and $h$ have modulus at most $1$, and the frequencies of $g(x)+\zeta h(z)$ lie in a finite set determined by $\Lambda_1,\dots,\Lambda_{j-1},F_j$. So this
function is Lipschitz with a constant $L_j$ depending only on these sets, and $\Psi$ is Lipschitz with constant $2^je^{U_j}L_j$, uniformly in $g,h,w,\varepsilon$ (metric $\sum_i|\theta_i-\theta'_i|$). Convolution with the product Fejér kernel of order $Q$ changes $\Psi$ by at most
$2^je^{U_j}L_j(2+r_j)\int|\theta|K_Q(\theta)d\mu(\theta)\to0$ as $Q\to\infty$. So for $Q_j$ large enough every such $\Psi$ is within $\eta_j/2$ in sup norm of a trigonometric polynomial $T$ with frequencies in $[-Q_j,Q_j]^{2+r_j}$. Hence
$\mu\{|g+(\zeta h)^\sharp+w|\le\varepsilon\}\le\int\Psi^\sharp d\mu\le\int\Psi\,d(\mu\otimes P)+\eta_j\le(\mu\otimes P)\{|g+\zeta h+w|\le(1+2^{-j})\varepsilon\}+\eta_j$.

(T$_j$). $|g_j|^{q'}$ is continuous. So for $Q_j$ large there is a trigonometric polynomial $T$ in $(\zeta,z)$ with frequencies in $[-Q_j,Q_j]^{1+r_j}$ and $\||g_j|^{q'}-T\|_\infty\le\frac12\int|g_j|^{q'}dP$; then $\int|g_j^\sharp|^{q'}d\mu\le\int T\,dP+\frac12\int|g_j|^{q'}dP\le2\int|g_j|^{q'}dP$. $\square$

Choose $Q_j$ in this way and then the $N_{j,i}$ satisfying (3.4), for $j=1,2,\dots$. This defines $\Lambda\subset\mathbb N$. By (3.4),
$$\text{a finite combination }\textstyle\sum\epsilon_{j,i}N_{j,i}\text{ with integers }|\epsilon_{j,i}|\le2(n-1)\text{ vanishes only if all }\epsilon_{j,i}=0,\tag{3.5}$$
because the last (in order of choice) nonzero term would be larger in modulus than the sum of all earlier ones.

### 3.5 Proof of (b)

Let $\lambda_1+\lambda_2=\lambda_3+\lambda_4$, $\lambda_l=N_{j_l,0}+\sum_im_i^{(l)}N_{j_l,i}$, $m^{(l)}\in F_{j_l}$. Let $v_l$ be the coefficient vector of $\lambda_l$; its entries lie in $\{0,\dots,n-1\}$. The entries of $v_1+v_2-v_3-v_4$ have modulus at most $2(n-1)$, so by (3.5) $v_1+v_2=v_3+v_4$. The entries with
second index $0$ give $\{j_1,j_2\}=\{j_3,j_4\}$ as multisets. If $j_1\ne j_2$, we may assume $j_3=j_1$, $j_4=j_2$, and comparing blocks gives $m^{(1)}=m^{(3)}$, $m^{(2)}=m^{(4)}$. If $j_1=j_2=j$, then $m^{(1)}+m^{(2)}=m^{(3)}+m^{(4)}$ and property 1 of $F_j$ applies. So
$\{\lambda_1,\lambda_2\}=\{\lambda_3,\lambda_4\}$. As in 3.1, $\|f\|_4\le2^{1/4}\|f\|_2$ for finite sums, and then for all $f\in L^2_\Lambda$ by Fatou's lemma along a subsequence of partial sums. $\blacksquare$

### 3.6 Proof of (c)

Let $h_j(x)=\sum_{\lambda\in\Lambda_j}e^{i\lambda x}$. The frequencies of $g_j^\sharp(x)=\sum_{m\in\{0,\dots,n-1\}^{r_j}}\exp(i(N_{j,0}+\sum_im_iN_{j,i})x)$ are distinct by (3.5) and contain $\Lambda_j$. By Hölder's inequality, (T$_j$) and (3.2),
$$|F_j|=\int_{\mathbb T}h_j\overline{g_j^\sharp}\,d\mu\le\|h_j\|_q\|g_j^\sharp\|_{q'}\le2\|h_j\|_q(q\,n^{1/q})^{r_j}.$$
Since $\|h_j\|_2=|F_j|^{1/2}$, property 3 of $F_j$ gives $\|h_j\|_q/\|h_j\|_2\ge\frac12|F_j|^{1/2}(qn^{1/q})^{-r_j}\ge\frac122^{r_j}\to\infty$, so $\lambda_q(\Lambda)=\infty$. $\blacksquare$

### 3.7 Proof of (a)

*Finite sums.* Let $f\in L^2_{\Lambda_1\cup\dots\cup\Lambda_J}$, $\|f\|_2=1$, $u\ge0$, $\varepsilon=e^{-u}$. Write $f=\sum_{j\le J}(\zeta h_j)^\sharp$, $\sum\|h_j\|_2^2=1$. If $u\ge U_J$ let $k=J$; otherwise let $0\le k<J$ with $U_k\le u<U_{k+1}$. Put $g=\sum_{j\le k}(\zeta h_j)^\sharp$ and
$Y=\sum_{j=k+1}^J\zeta_jh_j(z^{(j)})$, with all $\zeta_j$, all coordinates of all $z^{(j)}$, and $x$ independent and uniform.

*Replacing blocks by independent copies, last block first.* Let $\varepsilon_J=\varepsilon$, $\varepsilon_{j-1}=(1+2^{-j})\varepsilon_j$, and for $k\le j\le J$
$$\Theta_j=(\mu\otimes P)\Big\{\Big|g(x)+\sum_{i=k+1}^j(\zeta h_i)^\sharp(x)+\sum_{i=j+1}^J\zeta_ih_i(z^{(i)})\Big|\le\varepsilon_j\Big\}.$$
For $k<j\le J$ fix the variables with index $i>j$ and apply (R$_j$) with $w=\sum_{i>j}\zeta_ih_i(z^{(i)})$. This is allowed because $\varepsilon_j\ge\varepsilon>e^{-U_{k+1}}\ge e^{-U_j}$. So $\Theta_j\le\Theta_{j-1}+\eta_j$. Since $\prod_{j\ge1}(1+2^{-j})\le e$ and $\sum_{j>k}\eta_j\le e^{-U_{k+1}}\le e^{-u}$,
$$\mu\{|f|\le\varepsilon\}=\Theta_J\le(\mu\otimes P)\{|g(x)+Y|\le e\varepsilon\}+e^{-u}.\tag{3.6}$$
(If $k=J$, then $Y=0$ and this is trivial.)

*Case $b^2:=\sum_{j>k}\|h_j\|_2^2\ge\frac12$.* For fixed $x$, apply Lemma 5 to $Y/b=\sum\zeta_jh_j(z^{(j)})/b$ over the blocks with $h_j\ne0$, with $a_j=\|h_j\|_2/b$. Its hypothesis is (3.1). The first term of (3.6) is at most $C(\sqrt2e\varepsilon)^{\gamma/4}$ (trivially, if $\sqrt2e\varepsilon>1$).

*Case $\|g\|_2^2>\frac12$.* Then $k\ge1$ and $u\ge U_k$. Fix the variables of $Y$, so $Y=w$. The function $g+w$ has frequencies in $\Lambda_1\cup\dots\cup\Lambda_k\cup\{0\}$, a set of $M_k+1$ integers ($0\notin\Lambda$), and its largest coefficient is at least $(2M_k)^{-1/2}$. By Lemma 4 applied to
$(2M_k)^{1/2}(g+w)$ and by (3.3), the first term of (3.6) is at most $e^{-\sqrt u}$.

So $\mu\{|f|\le e^{-u}\}\le C'e^{-\gamma u/4}+e^{-\sqrt u}+e^{-u}\le C''e^{-c\sqrt u}$ for all $u\ge0$, with $c=\gamma/4$ and $C''$ depending only on $q$ (for $u\le1$ the bound is trivial if $C''\ge e$; for $u\ge1$ use $u\ge\sqrt u$).

*General $f$.* Let $f\in L^2_\Lambda$, $\|f\|_2=1$, and let $f_J$ be its partial sum over $\Lambda_1\cup\dots\cup\Lambda_J$; $f_J\to f$ in $L^2$. For $J$ large $\|f_J\|_2\ge\frac12$, and
$$\mu\{|f|\le e^{-u}\}\le\mu\{|f_J|/\|f_J\|_2\le4e^{-u}\}+\mu\{|f-f_J|\ge e^{-u}\}\le C''e^{-c\sqrt{(u-\log4)_+}}+e^{2u}\|f-f_J\|_2^2 .$$
Let $J\to\infty$ and use $\sqrt u\le\sqrt{(u-\log4)_+}+\sqrt{\log4}$: $\mu\{|f|\le e^{-u}\}\le C''e^{c\sqrt{\log4}}e^{-c\sqrt u}$. This is (a).

*$K_p(\Lambda)<\infty$ for every $p>2$.* With $X=\max(0,\log(1/|f|))$ and $s=(p-2)/2$, $\log(1+1/|f|)\le\log2+X$ and $\mu\{X\ge u\}\le Ce^{-c\sqrt u}$ uniformly in $f$, so $\int(\log2+X)^sd\mu$ is bounded uniformly in $f$. $\blacksquare$

### 3.8 The conjecture

Let $p>4$ and $0<\varepsilon<p-4$. Apply P1 with $q=p-\varepsilon>4$. Then $K_{p'}(\Lambda)<\infty$ for every $p'>2$, in particular $K_p(\Lambda)<\infty$, but $\Lambda$ is not a $\Lambda(p-\varepsilon)$-set. So direction (ii) of the conjecture, "(c)$_p\Rightarrow$(b)$_{p-\varepsilon}$ for every $\varepsilon>0$", is false for every
$p>4$. The sets are $\Lambda(4)$-sets, so they say nothing about (c)$_p\Rightarrow$(b)$_{p-\varepsilon}$ with $p-\varepsilon\le4$.

## 4. Tests and remarks

- **P2, degenerate cases.** For $|F|=1$, $|f|=1$. For $r=1$, P2 is a one-variable estimate for polynomials of degree at most $n-1$. The example $f=(z-1)^{n-1}/\|(z-1)^{n-1}\|_2$ has $P(|f|\le\varepsilon)\ge c_n\varepsilon^{1/(n-1)}$, so $\gamma\le1/(n-1)$ is forced, and the brief's exponent has the right order in $n$.
- **P2 is not trivially true.** For the full cube $F=\{0,1\}^k$ (distance $1$, $\lambda_4=(3/2)^{k/4}$) and $f=\prod_{i\le k}(1+z_i)/\sqrt2$, $\log|f|$ has mean $-\frac k2\log2$, so $P(|f|\le\varepsilon)\to1$ as $k\to\infty$ for every fixed $\varepsilon$. So a dimension-free bound needs some hypothesis that excludes such sets.
- **Where the hypotheses enter.** $\lambda_4$ bounds the $L^2$ norm of $|f|^2$; the Hamming distance makes the nonconstant frequencies of $|f|^2$ have large support. Both are used only in Lemma 3.
- **The rate in (a).** No power bound $\mu\{|f|\le e^{-u}\}\le Ce^{-cu}$ uniform in $f$ can hold for an infinite $\Lambda$. Take $M$ elements of $\Lambda$ with $M-1>1/c$ and a nonzero $f$ with these frequencies and a zero of order at least $M-1$; then $\mu\{|f|\le\varepsilon\}\ge c_f\varepsilon^{1/(M-1)}$ as
  $\varepsilon\to0$. On the other hand, if $\varphi$ is increasing and concave with $\varphi(u)=o(u)$, then choosing the $U_k$ in (3.3) with $e^{-\varphi(u)}$ in place of $e^{-\sqrt u}$ gives $\mu\{|f|\le e^{-u}\}\le C_\varphi e^{-\varphi(u)}$ by the same proof. So the subexponential form of (a) is close to optimal.
- **Consistency with the sheet.** (c)$_p$ for some $p>2$ implies that $\Lambda$ is a $\Lambda(2)$-set (sheet, *Our progress* (2)); our $\Lambda$ is a $\Lambda(4)$-set. The sheet's bound on Hilbert cubes in sets with (c)$_p$ is respected: a set with (b) contains no Hilbert cube of dimension $2$ (with $d_1,d_2\ne0$), since
  $a+(a+d_1+d_2)=(a+d_1)+(a+d_2)$ would force $d_1=0$ or $d_2=0$.

## 5. P4: literature

Searches on 21 December 2026: about ten general web searches (combinations of $\Lambda(p)$/$S_p$ sets, log-integrability, lacunary spectra, the Kislyakov-type conjecture, small-ball estimates on tori, codes and Hamming distance, dimension-free sublevel sets), 22 arXiv searches, and the lists of citing works of [N93],
of Nazarov–Nishry–Sodin and of Sartori in an open bibliographic index. ([N93] and the sheet's items are cited as in the problem sheet.) Results.

- **Nothing found contains or implies P1 or P2.** No paper found refutes (c)$_p\Rightarrow$(b)$_{p-\varepsilon}$, and none gives a small-ball estimate for polynomials with spectrum in a code that is uniform in the dimension.
- **Known ingredients.** Sidon sets $\{(x,x^2)\}$: Erdős–Turán. $\Lambda(4)$-sets that are not $\Lambda(4+\epsilon)$ for any $\epsilon>0$: Rudin, *Trigonometric series with gaps*, J. Math. Mech. 9 (1960), Theorem 4.8. (By the sheet's necessary condition (3) for progressions, Rudin's sets, which contain about $N^{1/2}$ elements
  of infinitely many intervals of length $N$, violate (c)$_p$ for $p>4$. So P1 needs a different, high-dimensional set.) The duality test with a kernel in 3.6 is similar to Rudin's proof of his Theorem 3.5. Lemma 4 is a weak form of Nazarov's Turán-type lemma [N93]. Gluing blocks with fast growing frequencies is standard.
- **Related, not implying the claims.** Nazarov (1992, 1993, unpublished preprint 1995) and Sartori, Comm. Math. Phys. 402 (2023): log-integrability for special sets, in the direction (b)⇒(c). Nazarov–Nishry–Sodin, Algebra i Analiz 25 (2013), no. 3: all powers of the logarithm for random Fourier series.
  Hare, Colloq. Math. 56 (1988), and Fournier, Colloq. Math. 51 (1987): qualitative results for uniformizable $\Lambda(2)$-sets. Dimension-free sublevel-set estimates (Nazarov–Sodin–Volberg, arXiv:math/0108212 for polynomials and Israel J. Math. 133 (2003) for analytic functions; Carbery–Wright for log-concave measures) have an exponent $1/\deg f$ or the reciprocal of a
  degree-like quantity; here $\deg f$ can be $(n-1)r$, so they give no $r$-independent exponent. Dimension-free Remez and discretization inequalities on the polytorus (Slote–Volberg–Zhang; Becker–Klein–Slote–Volberg–Zhang) compare sup norms and depend on the total degree.

**Verdict for P4:** consistent with the searches (new as far as we can tell).

## 6. Numerics (evidence only)

`code_blind_A/check_small_ball.py` and `code_blind_A/adversarial.py` (at most 2 threads, `nice -n 10`; both take under 30 s).

- *Lemma 1.* For $D\in\{1,2,3,5,8,15\}$ and random or clustered zeros, the largest value found of $\int H^{-1/(4D)}\cdot(\int H)^{1/(4D)}$ was $1.61$, for $(z-1)^{15}$. Lemma 1 bounds it by $B=1.669$.
- *Lemmas 2, 3 and P2.* Tested for $\{(x,x^2)\}$ in $\mathbb F_9^2$ and $\mathbb F_{49}^2$ and for greedy subsets of products with relative distance $\frac12$ and $r\le24$, with random coefficients, equal coefficients, and coefficients giving a zero of maximal order at $(1,\dots,1)$. The second-moment inequality in the proof of Lemma 3
  (computed from the exact frequencies), Lemma 2 and the bound $P(|f|\le\varepsilon)\le6\|f\|_4^4\varepsilon^\gamma$, which is stronger than P2, hold in all cases with a large margin: the empirical exponent is about $2$, while $\gamma\le0.057$.
- *Adversarial test.* Maximizing $E|f|^{-1/2}$ over unit vectors by gradient ascent gives $1.21$–$1.22$ for $r=8,12,16,24,32$, with no growth in $r$. For the full cube the same moment grows from $2.0$ ($k=2$) to $29.8$ ($k=10$).
- (3.2) was checked on a grid of $(q,n)$ with $n\le1009$.
