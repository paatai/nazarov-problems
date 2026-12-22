Curated by Paata Ivanisvili

# Blind reconstruction of N013, supplement C

- Level 1. Statements: `blind_statements_C.md`, md5 `5497c5da7d2ee6c62980a8943035cf32`. Of the folders `targets/averaged-wave-operators*`, `paper/averaged-wave-operators*` and `paper/almost-intertwiners-singular` I opened only this file, `blind_statements_D.md` and, from 07:33 PT on, `blind_statements_E.md`. *Disclosure:* a status listing at the start of my work had shown the names of some files in `targets/averaged-wave-operators-2/code_audit_A/`; I did not open them.
- Time: Tuesday 22 December 2026. Start 07:24 PT; proofs written down at 07:31 PT; literature search afterwards (see Section 7 of the report on supplement D: I found no earlier version of C or C′).

## Verdict

| Statement | Verdict |
|---|---|
| C | **VALID**, complete proof in Sections 1 and 2 |
| C′ (i) | **VALID**, given Theorem A, which is quoted as allowed (Section 3) |
| C′ (ii) | **VALID**, complete proof (Section 3; uses only Statement C) |

No correction is necessary. In Statement C the measure may have atoms and an absolutely continuous part; singularity is not used.

**Idea.** Formally $D_N(X)$ has the kernel $2i\,\frac1N\sum_{n\le N}\sin(n(x-y))\,k(x,y)$. The full sequence $D_N(X)$ converges. So one may replace the Cesàro weights by smooth weights $h(n/M)$, chosen such that $\sum_n\frac1Mh(n/M)\sin nt=\Psi(Mt)$ with $\Psi$ supported in $1<|t|<K$. The new averages converge to $cY$ with $c>0$, and they see only pairs with $r<|x-y|<Kr$, $r=1/M$. By hypothesis there is almost no mass at these distances, for a sequence of scales and for most points of $A$.

## 1. Smoothed averages

Fix $K>1$ and numbers $1<a<b<K$. Let $\Psi\in C_c^\infty((a,b))$, $\Psi\ge0$, $\Psi\not\equiv0$, and extend $\Psi$ to an odd function on $\mathbb R$. Let
$$h(s)=\frac2\pi\int_a^b\Psi(t)\sin(st)\,dt\qquad(s\in\mathbb R).$$
This is an odd real Schwartz function, and by Fourier inversion $\int_0^\infty h(s)\sin(su)\,ds=\Psi(u)$ for all real $u$. For a bounded operator $X$ and $M\ge1$ let
$$T_M(X)=\frac1M\sum_{n=1}^\infty h\Bigl(\frac nM\Bigr)\bigl(U^nXU^{-n}-U^{-n}XU^n\bigr).$$
The series converges in norm, and $\|T_M(X)\|\le C_h\|X\|$ with $C_h=2\sup_{M\ge1}\frac1M\sum_{n\ge1}|h(n/M)|<\infty$.

**Lemma 1.** If $D_N(X)\to Y$ weakly as $N\to\infty$, then $T_M(X)\to cY$ weakly as $M\to\infty$ ($M$ real), where
$$c=\int_0^\infty h(s)\,ds=\frac2\pi\int_a^b\Psi(t)\,\frac{dt}t>0 .$$

*Proof.* The second formula for $c$: $\int_0^Rh(s)ds=\frac2\pi\int_a^b\Psi(t)\frac{1-\cos Rt}t\,dt$, and by the Riemann-Lebesgue lemma this tends to $\frac2\pi\int_a^b\Psi(t)\frac{dt}t$ as $R\to\infty$.

Fix $f,g\in L^2(\mu)$. Let $d_n=(U^nXU^{-n}f,g)-(U^{-n}XU^nf,g)$, $y=(Yf,g)$ and $\sigma_n=\sum_{k\le n}d_k=n(D_n(X)f,g)=n(y+\epsilon_n)$. Then $\epsilon_n\to0$; let $E=\sup_n|\epsilon_n|<\infty$. Summation by parts (the boundary term $h(n/M)\sigma_n$ tends to $0$ as $n\to\infty$) gives
$$(T_M(X)f,g)=\frac1M\sum_{n\ge1}\Bigl(h\bigl(\tfrac nM\bigr)-h\bigl(\tfrac{n+1}M\bigr)\Bigr)n(y+\epsilon_n).$$
The part with $y$ is, by the same summation by parts, $\frac yM\sum_{n\ge1}h(n/M)$, and this tends to $cy$. The rest is at most
$$\frac1M\sum_{n\ge1}n|\epsilon_n|\int_{n/M}^{(n+1)/M}|h'(s)|ds\le\sum_{n\ge1}|\epsilon_n|\int_{n/M}^{(n+1)/M}s|h'(s)|ds\le E\int_0^{(n_0+1)/M}s|h'(s)|ds+\sup_{n>n_0}|\epsilon_n|\int_0^\infty s|h'(s)|ds$$
for every $n_0$. Let first $M\to\infty$ and then $n_0\to\infty$. $\square$

**Lemma 2 (locality).** Let $M\ge1$ and $M>b/\pi$. Let $F,G\subset\mathbb T$ be Borel sets such that $|x-y|\notin(\frac aM,\frac bM)$ for all $x\in G$, $y\in F$. Then $\chi_GT_M(X)\chi_F=0$ for every bounded $X$.

*Proof.* Since $h$ is odd, $T_M(X)=\frac1M\sum_{n\in\mathbb Z}h(n/M)U^nXU^{-n}$. Let $\kappa_M(t)=\frac1M\sum_{n\in\mathbb Z}h(n/M)e^{int}$. We have $\int_{\mathbb R}h(s)e^{isu}ds=2i\int_0^\infty h(s)\sin(su)ds=2i\Psi(u)$, so by Poisson's summation formula
$$\kappa_M(t)=2i\sum_{k\in\mathbb Z}\Psi(M(t+2\pi k))=2i\,\Psi(Mt)\qquad(|t|\le\pi),$$
because $M|t+2\pi k|\ge M\pi>b$ for $k\ne0$. So $\kappa_M(x-y)=0$ for $x\in G$, $y\in F$.

*Finite rank.* If $X=\sum_i(\cdot,v_i)u_i$ is a finite sum with $u_i,v_i\in L^2(\mu)$, put $k(x,y)=\sum_iu_i(x)\overline{v_i(y)}\in L^2(\mu\times\mu)$. The operator $U^nXU^{-n}$ has the kernel $e^{in(x-y)}k(x,y)$, and by Fubini's theorem
$$(T_M(X)f,g)=\iint\kappa_M(x-y)k(x,y)f(y)\overline{g(x)}\,d\mu(y)d\mu(x),$$
which is $0$ if $f=0$ outside $F$ and $g=0$ outside $G$.

*General $X$.* Let $P_i$ be projections of finite rank with $P_i\to I$ strongly, and $X_i=P_iXP_i$. Then $\|X_i\|\le\|X\|$ and $X_i\to X$ weakly. So $(U^nX_iU^{-n}f,g)\to(U^nXU^{-n}f,g)$ for every $n$, these numbers are bounded by $\|X\|\|f\|\|g\|$, and $\frac1M\sum_n|h(n/M)|<\infty$. By dominated convergence $(T_M(X_i)f,g)\to(T_M(X)f,g)$. $\square$

## 2. Proof of Statement C

Let $a,b,\Psi,h$ be as in Section 1 for the given $K$, and let $\delta=\frac12\min(a-1,K-b,1)$. For $0<r<\min(1,\pi/K)$ and $\varepsilon>0$ let
$$G_{r,\varepsilon}=\{x\in A\cap\operatorname{supp}\mu:\ \mu(B(x,Kr))\le(1+\varepsilon)\mu(B(x,r))\}.$$
Put $M=1/r$; then $M\ge1$ and $M>K/\pi>b/\pi$.

**Lemma 3.** If $f,g$ are bounded Borel functions and $f=0$ outside $G_{r,\varepsilon}$, then
$$|(T_{1/r}(X)f,g)|\le C\,\varepsilon^{1/2},\qquad C=C_h\,(8/\delta)^{1/2}\,\|X\|\,\|f\|_\infty\|g\|_\infty\,\mu(\mathbb T).$$

*Proof.* Divide $\mathbb T$ into disjoint half-open arcs $I_1,\dots,I_m$ of equal length between $\delta r/2$ and $\delta r$. We use only the arcs that meet $G_{r,\varepsilon}$, and for each of them we choose a point $x_i\in I_i\cap G_{r,\varepsilon}$. Let
$$J_i=\{x:\ r\le|x-x_i|<Kr\}=B(x_i,Kr)\setminus B(x_i,r),\qquad\text{so}\qquad\mu(J_i)\le\varepsilon\,\mu(B(x_i,r)).$$
Let $y\in I_i$ and $ar<|x-y|<br$. Then $|x-x_i|>ar-\delta r>r$ and $|x-x_i|<br+\delta r<Kr$, so $x\in J_i$. By Lemma 2 with $F=I_i$ and $G=\mathbb T\setminus J_i$ we get $(T_M(X)\chi_{I_i}f,g)=(T_M(X)\chi_{I_i}f,\chi_{J_i}g)$. Hence
$$|(T_M(X)f,g)|\le\sum_iC_h\|X\|\,\|f\|_\infty\mu(I_i)^{1/2}\,\|g\|_\infty\mu(J_i)^{1/2}\le C_h\|X\|\|f\|_\infty\|g\|_\infty\,\varepsilon^{1/2}\Bigl(\sum_i\mu(I_i)\Bigr)^{1/2}\Bigl(\sum_i\mu(B(x_i,r))\Bigr)^{1/2}.$$
If a point $z$ lies in $B(x_i,r)$, then $I_i\subset B(z,(1+\delta)r)$. The arcs $I_i$ are disjoint and have length at least $\delta r/2$, so this happens for at most $\frac{2(1+\delta)r}{\delta r/2}\le\frac8\delta$ indices $i$ (note $\delta\le\frac12$). So $\sum_i\mu(B(x_i,r))\le\frac8\delta\mu(\mathbb T)$. $\square$

*Conclusion.* Let $f$ be a bounded Borel function that vanishes outside $A$, and let $g$ be a bounded Borel function. For $j=1,2,\dots$ the hypothesis with $\varepsilon=1/j$ gives $r_j$ with $0<r_j<\min(\frac1j,\frac\pi K,1)$ and
$$\mu\bigl((A\cap\operatorname{supp}\mu)\setminus G_{r_j,1/j}\bigr)<\frac1j .$$
Let $f_j=f\chi_{G_{r_j,1/j}}$. Since $\mu(\mathbb T\setminus\operatorname{supp}\mu)=0$, we have $\|f-f_j\|_{L^2(\mu)}\le\|f\|_\infty j^{-1/2}$. With $M_j=1/r_j\to\infty$, Lemma 3 gives
$$|(T_{M_j}(X)f,g)|\le C_h\|X\|\|f\|_\infty j^{-1/2}\|g\|+C\,j^{-1/2}\to0 .$$
By Lemma 1 the left side tends to $c\,|(Yf,g)|$, and $c>0$. So $(Yf,g)=0$. Bounded $g$ are dense in $L^2(\mu)$, and the bounded $f$ that vanish outside $A$ are dense in the space of all $f\in L^2(\mu)$ that vanish outside $A$. Since $Y$ is bounded, $Yf=0$ for all these $f$. $\square$

*Remarks.* 1. $Y$ commutes with $U$ (see the report on supplement D, (0.2)), so $Y$ is the multiplication by a function $\eta\in L^\infty(\mu)$, and Statement C says that $\eta=0$ $\mu$-almost everywhere on $A$.
2. The convergence of the whole sequence $D_N(X)$ is used in Lemma 1. For a subsequence $N_k$ the argument gives nothing: the scales $r_j$ and the scales $1/N_k$ need not fit together. This agrees with C′ (i).

## 3. Proof of Statement C′

Let $0<\lambda<\frac13$ and
$$\ell_n=\sum_{i>n}\lambda^i=\frac{\lambda^{n+1}}{1-\lambda},\qquad g_n=\lambda^n-\ell_n=\lambda^n\,\frac{1-2\lambda}{1-\lambda}\qquad(n\ge1).$$
For $(\omega_1,\dots,\omega_n)\in\{0,1\}^n$ the *cylinder* of level $n$ is the set of all $\sum_i\omega_i\lambda^i$ with these first $n$ digits. It has $\mu_\lambda$-measure at least $2^{-n}$ and lies in a closed interval of length $\ell_n$. If two points $x,x'$ have different digits for the first time at the index $k\le n$, then
$$|x-x'|\ge\lambda^k-\sum_{i>k}\lambda^i=g_k\ge g_n .\tag{3.1}$$
Here $g_k>0$ because $\lambda<\frac12$. So the digits of a point are unique, different cylinders of level $n$ are disjoint with distance at least $g_n$, each of them has measure exactly $2^{-n}$, and the closed support $S$ of $\mu_\lambda$ is the set of all these sums. $S$ is covered by $2^n$ intervals of length $\ell_n$, and $2^n\ell_n\to0$. So $\mu_\lambda$ is singular and has no atoms. Since $S\subset[0,\frac\lambda{1-\lambda}]\subset[0,\frac12]$, distances between points of $S$ are the same on $\mathbb T$ and on $\mathbb R$.

**(i)** Let $x\in S$ have $(\omega_n,\omega_{n+1})=(0,1)$ or $(1,0)$; the set of these $x$ has measure $\frac12$. By (3.1), $B(x,g_n)\cap S$ lies in the cylinder of level $n$ of $x$, so $\mu_\lambda(B(x,g_n))\le2^{-n}$. Let $Z$ be the cylinder of level $n+1$ that has the same digits as $x$ up to the index $n-1$ and the digits $1-\omega_n,1-\omega_{n+1}$ after that. For $z\in Z$
$$|x-z|\le\lambda^n-\lambda^{n+1}+\ell_{n+1}=\lambda^n\Bigl(1-\lambda+\frac{\lambda^2}{1-\lambda}\Bigr)=\lambda^n\,\frac{1-2\lambda+2\lambda^2}{1-\lambda}<2g_n ,$$
because $1-2\lambda+2\lambda^2<2-4\lambda$ is equivalent to $2\lambda^2+2\lambda<1$, and this holds for $\lambda<\frac13$ ($\frac29+\frac23=\frac89$). $Z$ is disjoint from $B(x,g_n)$, since it lies in another cylinder of level $n$. So
$$\mu_\lambda(B(x,2g_n))\ge\mu_\lambda(B(x,g_n))+2^{-n-1}\ge\tfrac32\,\mu_\lambda(B(x,g_n)).$$
Hence for $\varepsilon=\frac14$ and $r=g_n$ the set $\{x\in S:\mu_\lambda(B(x,2r))>(1+\varepsilon)\mu_\lambda(B(x,r))\}$ has measure at least $\frac12$. Since $g_n\to0$, these measures do not tend to $0$ as $r\to0$. By Theorem A there is an operator $X$ as claimed. $\square$

**(ii)** We have $\frac{g_n}{\ell_n}=\frac{1-2\lambda}\lambda>1$, because $\lambda<\frac13$. Fix $K$ with $1<K<\frac{1-2\lambda}\lambda$ and let $r_n=g_n/K$, so $\ell_n<r_n$ and $Kr_n=g_n$. Let $x\in S$. The cylinder $J$ of level $n$ that contains $x$ lies in $B(x,r_n)$, because its length is at most $\ell_n<r_n$. By (3.1), $B(x,Kr_n)\cap S\subset J$. So
$$\mu_\lambda(B(x,Kr_n))=\mu_\lambda(B(x,r_n))=2^{-n}\qquad\text{for all }x\in S .$$
So the hypothesis of Statement C holds with $A=\mathbb T$ and this $K$: for every $\varepsilon>0$ the set in question is empty for $r=r_n$, $n=1,2,\dots$.
If $W_N^-(X)$ and $W_N^+(X)$ converge weakly to $Y^-$ and $Y^+$, then $D_N(X)$ converges weakly to $Y=Y^--Y^+$. By Statement C, $Y=0$. $\square$

*Remark.* (i) and (ii) together say that for an $X$ as in (i) the averages $W_N^-(X)$ and $W_N^+(X)$ cannot both converge. For $\frac13\le\lambda<\frac12$ this proof of (ii) gives nothing, because then $g_n\le\ell_n$.

## 4. Checks

- *Degenerate cases.* If $\mu$ is a finite sum of point masses, the hypothesis of C holds for $A=\mathbb T$ and every $K$ (the set is empty for small $r$), and indeed $D_N(X)\to0$. For Lebesgue measure $\mu(B(x,Kr))=K\mu(B(x,r))$, the hypothesis fails for every $A$ of positive measure, and the conclusion is false: for the Riesz projection $X=P_+$ we have $U^{n}XU^{-n}\to0$ and $U^{-n}XU^{n}\to I$ weakly as $n\to\infty$, so $D_N(X)\to-I$.
- *Numerics* (`code_blind_CD/check_C.py`, output `check_C.txt`): the identity $\frac1M\sum h(\frac nM)\sin nt=\Psi(Mt)$ holds up to $4\cdot10^{-9}$ for two values of $M$; for $\lambda=0.2,\,0.3,\,0.33$ and $n=2,4,6$ the share of $x$ with $\mu(B(x,2g_n))>\frac54\mu(B(x,g_n))$ is at least $0.75$, and the share with $\mu(B(x,Kr))>\mu(B(x,r))$ is $0$ for a scale $r\in(\ell_n,g_n/K)$.
