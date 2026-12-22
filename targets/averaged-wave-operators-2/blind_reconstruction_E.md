Curated by Paata Ivanisvili

# Blind reconstruction of N013, supplement E (the classical Cantor measure)

- Level 1. Statement: `blind_statements_E.md`, md5 `f4b1b846a37ac03d8ca33c387e4e3d5f`. Files opened and disclosure: as in `blind_reconstruction_C.md`.
- Time: Tuesday 22 December 2026. Statement read 07:33 PT; proof written down at 07:40 PT; literature search after that.

## Verdict

| Statement | Verdict |
|---|---|
| E | **VALID**, complete proof (Sections 1-5) |

No correction is necessary. Only the weak convergence of $D_N(X)$ is used, not that of $W_N^-(X)$ and $W_N^+(X)$ separately.

**Idea.** For $\lambda=\frac13$ the cylinders of level $n$ and the gaps between them have the same length, and Statement C does not apply: for no $K>1$ and no scale is there an empty annulus around almost every point. But the difference $x_m-y_m$ of the $m$-th digits of two points of the Cantor set is a function of $x-y$ alone, namely the $m$-th digit of $x-y$ in the expansion with base $3$ and digits $-1,0,1$. It is an *odd* function of $x-y$ that lives on the scale $3^{-m}$. We compute the corresponding average of $X$ in two ways.
- It is the commutator of $X$ with the multiplication by the digit $x_m$. The digits are independent, so its matrix elements are small (on average over $m$).
- By Lemma C it is close to $-\frac i\pi\,c\,Y$, where $c$ is the integral of the digit function with respect to $\frac{ds}s$. This number is $\log2$, in particular not $0$.

So $Y=0$.

## 1. Digits

$S=\{\sum_{i\ge1}\omega_i3^{-i}:\omega_i\in\{0,1\}\}\subset[0,\frac12]$ is the closed support of $\mu$. If the digits of $x,x'\in S$ differ for the first time at the index $j$, then
$$\tfrac12\,3^{-j}=3^{-j}-\sum_{i>j}3^{-i}\le|x-x'|\le3^{-j}+\sum_{i>j}3^{-i}=\tfrac32\,3^{-j}.\tag{1.1}$$
So the digits $x_1,x_2,\dots$ of $x\in S$ are unique. With respect to $\mu$ they are independent with $P(x_i=0)=P(x_i=1)=\frac12$, and the functions $r_i(x)=2x_i-1$ are an orthonormal system in $L^2(\mu)$. We write $x\sim_ky$ if $x$ and $y$ have the same first $k$ digits ($k\ge0$). Distances between points of $S$ are the same on $\mathbb T$ and on $\mathbb R$.

**The digit function.** Let $\xi:\mathbb R\to\{-1,0,1\}$ be the odd function of period $1$ with $\xi=0$ on $[0,\frac16]$, $\xi=1$ on $(\frac16,\frac12)$ and $\xi(\frac12)=0$. Its jumps are at the points of $\frac16+\frac13\mathbb Z=\frac13(\frac12+\mathbb Z)$. For $L\ge1$ let
$$\Theta_L(s)=\frac1L\sum_{i=1}^L\xi(3^{i-1}s)\quad(|s|<\tfrac12),\qquad\Theta_L(s)=0\quad(|s|\ge\tfrac12),\qquad\mathcal J_L=[-\tfrac12,\tfrac12]\cap3^{-L}(\tfrac12+\mathbb Z).$$
$\Theta_L$ is odd, $|\Theta_L|\le1$, and $\Theta_L=0$ for $|s|<\frac12 3^{-L}$. The jumps of $\xi(3^{i-1}s)$ are at the points of $3^{-i}(\frac12+\mathbb Z)\subset3^{-L}(\frac12+\mathbb Z)$, because $3^{L-i}$ is odd; also $\pm\frac12\in\mathcal J_L$. So $\Theta_L$ is constant on every component of $\mathbb R\setminus\mathcal J_L$. The set $\mathcal J_L$ has $3^L+1$ points, and their distances are at least $3^{-L}$.

**Lemma 1.** Let $k\ge0$, $L\ge1$, $x,y\in S$ and $s=3^k(x-y)$. Let
$$\beta_{k,L}(x,y)=\frac1L\sum_{i=1}^L(x_{k+i}-y_{k+i})\ \text{ if }x\sim_ky,\qquad\beta_{k,L}(x,y)=0\ \text{ otherwise}.$$
(a) If $s\notin\mathcal J_L$, then $\Theta_L(s)=\beta_{k,L}(x,y)$.
(b) Let $q\ge1$. If $|s-s_0|<3^{-L-q}$ for some $s_0\in\mathcal J_L$, then $x$ and $y$ both lie in
$$E=E_{k,L,q}=\{z\in S:\ z_{k+L+1}=z_{k+L+2}=\dots=z_{k+L+q}\},\qquad\mu(E)=2^{1-q}.$$

*Proof.* (a) If $x\not\sim_ky$, then $|s|\ge\frac12$ by (1.1), and both sides are $0$. Let $x\sim_ky$ and $\zeta_j=x_{k+j}-y_{k+j}\in\{-1,0,1\}$. Then $s=\sum_{j\ge1}\zeta_j3^{-j}$, $|s|\le\frac12$, and $|s|\ne\frac12$ because $\pm\frac12\in\mathcal J_L$. For $1\le i\le L$
$$3^{i-1}s=(\text{integer})+\tfrac13\zeta_i+\varrho,\qquad\varrho=\sum_{j>i}\zeta_j3^{i-1-j},\qquad|\varrho|\le\tfrac16 .$$
If $|\varrho|=\frac16$, then $3^{i-1}s\in\frac13(\frac12+\mathbb Z)$ and $s\in\mathcal J_L$, which is excluded. So $|\varrho|<\frac16$, and by the definition of $\xi$, $\xi(3^{i-1}s)=\zeta_i$. Take the mean over $i$.

(b) $3^Ls=3^{k+L}(x-y)=(\text{integer})+\tau$ with $\tau=\sum_{i\ge1}\zeta_i'3^{-i}$, $\zeta_i'=x_{k+L+i}-y_{k+L+i}$, $|\tau|\le\frac12$. The distance of $\tau$ to $\frac12+\mathbb Z$ is $\frac12-|\tau|$, and by hypothesis it is less than $3^{-q}$. So $|\tau|>\frac12-3^{-q}$. If $\zeta'_i\ne1$ for some $i\le q$, then $\tau\le\frac12-3^{-i}\le\frac12-3^{-q}$. If $\zeta'_i\ne-1$ for some $i\le q$, then $\tau\ge-\frac12+3^{-q}$. Both cannot happen. So $\zeta'_1=\dots=\zeta'_q=1$ or $\zeta'_1=\dots=\zeta_q'=-1$. In the first case $x$ has the digits $1$ and $y$ the digits $0$ at the indices $k+L+1,\dots,k+L+q$; in the second case it is the other way round. $\square$

**Lemma 2.** $\displaystyle c_L:=\int_0^{1/2}\Theta_L(s)\frac{ds}s\ge\log2$ for every $L\ge1$ (and $c_L\to\log2$).

*Proof.* Let $I_j=\int_0^{3^j/2}\xi(s)\frac{ds}s$. The substitution $s\mapsto3^{i-1}s$ gives $c_L=\frac1L\sum_{j=0}^{L-1}I_j$. For an integer $m\ge1$
$$\int_{m-1/2}^{m+1/2}\xi(s)\frac{ds}s=-\int_{m-1/2}^{m-1/6}\frac{ds}s+\int_{m+1/6}^{m+1/2}\frac{ds}s<0 .$$
$3^j/2$ is half of an odd integer, so $I_j$ decreases in $j$. With $m_j=\frac{3^j-1}2$,
$$I_j=\sum_{m=0}^{m_j}\log\frac{m+\frac12}{m+\frac16}-\sum_{m=0}^{m_j-1}\log\frac{m+\frac56}{m+\frac12}=\log\Bigl[\frac{m_j+\frac12}{m_j+\frac16}\prod_{m=0}^{m_j-1}\frac{(m+\frac12)^2}{(m+\frac16)(m+\frac56)}\Bigr]\to\log\frac{\Gamma(\frac16)\Gamma(\frac56)}{\Gamma(\frac12)^2}=\log\frac{\pi/\sin(\pi/6)}\pi=\log2 .\ \square$$

(The proof below needs only a positive lower bound for $c_L$. Since $(m+\frac12)^2-(m+\frac16)(m+\frac56)=\frac19>0$, the term $m=0$ alone gives $c_L\ge\log\frac95$.)

## 2. Smooth functions near $\Theta_L$

Constants $C_L$ depend only on $L$ and may change from line to line.

**Lemma 3.** Let $L,q\ge1$ and $\delta=3^{-L-q}$. There is an odd real function $\Theta\in C_c^\infty(\mathbb R\setminus\{0\})$ with $|\Theta|\le1$ such that
(i) $\Theta(s)=\Theta_L(s)$ if $|s-s_0|\ge\delta$ for all $s_0\in\mathcal J_L$;
(ii) $\bigl|\int_0^\infty\Theta(s)\frac{ds}s-c_L\bigr|\le C_L3^{-q}$;
(iii) if $\Theta(t/r)=\sum_nc_n(r)e^{int}$ for $|t|\le\pi$, then $\sum_n|c_n(r)|\le C_L3^{q/4}$ for all $r\in(0,r_0]$, where $r_0=r_0(L,q)>0$.

*Proof.* Let $\varphi\in C_c^\infty((-1,1))$ be even, $\varphi\ge0$, $\int\varphi=1$, $\varphi_\delta(s)=\delta^{-1}\varphi(s/\delta)$ and $\Theta=\Theta_L*\varphi_\delta$. This function is odd, smooth and bounded by $1$. (i) holds because $\Theta_L$ is constant on the components of $\mathbb R\setminus\mathcal J_L$. Since $\delta\le\frac13 3^{-L}$, $\Theta=0$ for $|s|<\frac163^{-L}$ and for $|s|>1$.
(ii) $\Theta-\Theta_L$ is bounded by $2$ and vanishes outside the $\delta$-neighbourhood of $\mathcal J_L$, which has the measure at most $2\delta(3^L+1)$; and $\frac1s\le6\cdot3^L$ there for $s>0$.
(iii) We have $\|\Theta\|_{L^2}^2\le2$. $\Theta'$ is a sum of $3^L+1$ functions $a_i\varphi_\delta(\cdot-s_i)$ with $|a_i|\le2$ and disjoint supports, so $\|\Theta'\|_{L^2}^2\le C_L\delta^{-1}$. For $r<\pi$ the function $\Theta(t/r)$, $|t|\le\pi$, has a smooth periodic extension, and by Parseval $\sum|c_n|^2=\frac r{2\pi}\|\Theta\|_{L^2}^2$, $\sum n^2|c_n|^2=\frac1{2\pi r}\|\Theta'\|_{L^2}^2$. For $a>0$ and $A=a/r\ge1$ we have $\sum_n(A^2+n^2)^{-1}\le A^{-2}+\pi A^{-1}\le(1+\pi)\frac ra$. By the Cauchy-Schwarz inequality
$$\Bigl(\sum_n|c_n(r)|\Bigr)^2\le(1+\pi)\,\frac ra\,\Bigl(\frac{a^2}{r^2}\cdot\frac r{2\pi}\|\Theta\|_{L^2}^2+\frac1{2\pi r}\|\Theta'\|_{L^2}^2\Bigr)=\frac{1+\pi}{2\pi}\Bigl(a\|\Theta\|_{L^2}^2+\frac1a\|\Theta'\|_{L^2}^2\Bigr).$$
With $a=\delta^{-1/2}$ this is at most $C_L\delta^{-1/2}\le C_L3^{q/2}$, for all $r\le r_0:=\min(1,a)$. $\square$

## 3. The commutators with the digits

Let $X$ be a bounded operator on $L^2(\mu)$. Let $P_j$ be the multiplication by the digit $x_j$, a projection. For $k\ge0$ let $Z_k=\sum_I\chi_IX\chi_I$, where $I$ runs through the $2^k$ classes of $\sim_k$ (the cylinders of level $k$). Then $\|Z_k\|\le\|X\|$. For $L\ge1$ let
$$B_{k,L}=\frac1L\sum_{i=1}^L(P_{k+i}Z_k-Z_kP_{k+i}).$$
We have $\|PZ-ZP\|=\|PZ(I-P)-(I-P)ZP\|\le\|Z\|$ for a projection $P$, so $\|B_{k,L}\|\le\|X\|$.

**Lemma 4.** For bounded Borel functions $f,g$ and all $k\ge0$, $L\ge1$: $\ |(B_{k,L}f,g)|\le L^{-1/2}\|X\|\|f\|_\infty\|g\|_\infty$.

*Proof.* $P_{k+i}=\frac12(I+r_{k+i})$, so
$$(B_{k,L}f,g)=\frac1{2L}\sum_{i=1}^L\bigl[(Z_kf,r_{k+i}g)-(Z_kr_{k+i}f,g)\bigr]=\frac1{2L}\sum_{i=1}^L\bigl[(\bar g\,Z_kf,r_{k+i})-(r_{k+i},\bar f\,Z_k^*g)\bigr].$$
By the Cauchy-Schwarz inequality for the sum over $i$ and Bessel's inequality for the orthonormal system $(r_{k+i})_i$ this is at most $\frac{\sqrt L}{2L}\bigl(\|\bar gZ_kf\|+\|\bar fZ_k^*g\|\bigr)\le L^{-1/2}\|X\|\|f\|_\infty\|g\|_\infty$, because $\mu$ is a probability measure. $\square$

**Lemma 5.** Let $L,q\ge1$, let $\Theta$ be the function of Lemma 3, and let $k$ be so large that $3^{-k}\le r_0(L,q)$. Then for bounded Borel functions $f,g$
$$|((\Theta_{3^{-k}}[X]-B_{k,L})f,g)|\le C_L\,3^{q/4}\,2^{-q}\,\|X\|\|f\|_\infty\|g\|_\infty .$$

*Proof.* Let $r=3^{-k}$ and $\Delta=\Theta_r[X]-B_{k,L}$. *Claim:* $\Delta=\chi_E\Delta\chi_E$ with $E=E_{k,L,q}$ of Lemma 1(b).
Let first $X$ have finite rank and the kernel $\kappa(x,y)\in L^2(\mu\times\mu)$, $(Xf)(x)=\int\kappa(x,y)f(y)d\mu(y)$. The operator $U^nXU^{-n}$ has the kernel $e^{in(x-y)}\kappa(x,y)$, and $|x-y|\le\frac12\le\pi$, so $\Theta_r[X]$ has the kernel $\Theta(3^k(x-y))\kappa(x,y)$. The operator $B_{k,L}$ has the kernel $\beta_{k,L}(x,y)\kappa(x,y)$. By Lemma 3(i) and Lemma 1(a) the two factors are equal unless $3^k(x-y)$ has distance less than $\delta=3^{-L-q}$ to $\mathcal J_L$. In that case $x,y\in E$ by Lemma 1(b). So the kernel of $\Delta$ vanishes outside $E\times E$.
For a general $X$ take projections $\Pi_i$ of finite rank with $\Pi_i\to I$ strongly. Then $\Pi_iX\Pi_i\to X$ weakly and boundedly. For fixed $f,g$ the numbers $(\Theta_r[X]f,g)$ and $(B_{k,L}f,g)$ depend continuously on $X$ with respect to this convergence (for the first one use $\sum|c_n(r)|<\infty$ and dominated convergence). So the claim holds for all $X$.
By the claim and Lemma 3(iii), $|(\Delta f,g)|\le\|\Delta\|\|\chi_Ef\|\|\chi_Eg\|\le(C_L3^{q/4}+1)\|X\|\,\|f\|_\infty\|g\|_\infty\,\mu(E)$, and $\mu(E)=2^{1-q}$. $\square$

## 4. Conclusion

Let $W_N^-(X)\to Y^-$ and $W_N^+(X)\to Y^+$ weakly. Then $D_N(X)\to Y=Y^--Y^+$ weakly. Let $f,g$ be bounded Borel functions. Fix $L$ and $q$, and let $\Theta$ be the function of Lemma 3. By Lemma C with $r=3^{-k}$, $k\to\infty$,
$$(\Theta_{3^{-k}}[X]f,g)\to-\frac i\pi\int_0^\infty\Theta(s)\frac{ds}s\;(Yf,g).$$
By Lemmas 5 and 4 the left side is, for all large $k$, at most $\bigl(C_L3^{q/4}2^{-q}+L^{-1/2}\bigr)\|X\|\|f\|_\infty\|g\|_\infty$ in absolute value. With Lemma 3(ii)
$$\frac1\pi\bigl(c_L-C_L3^{-q}\bigr)\,|(Yf,g)|\le\bigl(C_L3^{q/4}2^{-q}+L^{-1/2}\bigr)\|X\|\|f\|_\infty\|g\|_\infty .$$
Let $q\to\infty$ with $L$ fixed. Since $3^{1/4}<2$, and by Lemma 2,
$$\frac{\log2}\pi\,|(Yf,g)|\le L^{-1/2}\|X\|\|f\|_\infty\|g\|_\infty .$$
Let $L\to\infty$. So $(Yf,g)=0$ for all bounded $f,g$, hence $Y=0$ and $Y^-=Y^+$. $\square$

## 5. The use of Lemma C

Lemma C is quoted as allowed. It also follows from Section 1 of `blind_reconstruction_C.md`: Lemma 1 there and its proof hold for every real $\Psi\in C_c^\infty((0,\infty))$, with $c=\frac2\pi\int_0^\infty\Psi(t)\frac{dt}t$ of any sign, and $T_M(X)=2i\,\Psi_{1/M}[X]$ for the odd extension of $\Psi$. This gives $\Psi_r[X]\to\frac c{2i}Y=-\frac i\pi\int_0^\infty\Psi(t)\frac{dt}t\;Y$. So the proof of Statement E is complete without a quotation.

## 6. Remarks and checks

1. *The statement is not empty.* The computation in Section 3 of the report on C, part (i), uses only $\lambda<\frac12$ and $2\lambda^2+2\lambda<1$, so it holds for $\lambda=\frac13$. By Theorem A there is a bounded $X$ on $L^2(\mu)$ with $\operatorname{rank}(XU-UX)=3$ for which $D_N(X)$ does not tend to $0$. By the proof above $D_N(X)$ does not converge for this $X$.
2. *What is special for $\lambda=\frac13$.* The numbers $\sum\zeta_i3^{-i}$, $\zeta_i\in\{-1,0,1\}$, fill an interval without overlaps. So the digits of $x-y$ are determined by $x-y$, up to the critical pairs of Lemma 1(b), which are rare. For Lebesgue measure the conclusion is false (Riesz projection, report on C, Section 4); there the digits of $x-y$ are not the differences of the digits, because of the carries. For $\frac13<\lambda<\frac12$ the expansions overlap, and I claim nothing.
3. *Why the mean over $L$ levels.* For a single $m$ the commutator $P_mX-XP_m$ tends weakly to $0$, but the digit function $\xi(3^{m-1}s)$ is not supported in a fixed number of scales. The restriction to $x\sim_ky$ gives a function with $L$ scales, and Bessel's inequality then needs the mean over $L$ digits.
4. *Numerics* (`code_blind_CD/check_E.py`, output `check_E.txt`): Lemma 1(a) for $640000$ random pairs and Lemma 1(b) for $420000$ critical pairs, no violation; $I_0,\dots,I_4=1.0986,\,0.8391,\,0.7424,\,0.7096,\,0.6986$, decreasing, $I_{11}-\log2=2.5\cdot10^{-6}$; Lemma 4 for random matrices and for the discrete Hilbert matrix on functions of level $9$: the quotient of the two sides is at most $0.46$.

## 7. Literature

See Section 7 of `blind_reconstruction_D.md`: I found no earlier statement of this kind.
