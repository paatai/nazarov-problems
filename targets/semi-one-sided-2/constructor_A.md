Curated by Paata Ivanisvili

# Sparse initial segments with arithmetic structure, and the reduction for sets of measure close to 1 (problem N134) — constructor A

Written 21:21–21:25 PT, 21 December 2026, including a second reading (no change of the claims).

**Status: PARTIAL (all claims below PROVED, not yet audited).** The sheet N134 reduces Nazarov's question (can the factor $\log ab$ be removed from the exponent in his Theorem 2.4?) to a "missing lemma" about $H^2$ functions with $n$ non-zero coefficients below position $N$ that are small on a set $F$. The sheet and the paper call the lacunary head $\{N-2^j\}$ the first open case. We prove the lemma, with a factor $n$ in place of $C^n$, for heads whose distances from $N$ satisfy a gcd condition; this contains $\{N-2^j\}$ and all divisibility chains. We also treat heads whose distances avoid the multiples of a small integer. Both results are for $|F|>\frac12$ (respectively $|F|>1-\frac1m$). Theorem 4 shows that for the application it is no loss to assume that $|F|$ is as close to $1$ as we like. *Not claimed:* the missing lemma for arbitrary heads; hence no answer to Nazarov's question.

## 1. Claims

> **Conventions.** $\mathbb T=\mathbb R/\mathbb Z$ with normalized Lebesgue measure, $|F|$ the measure of $F\subset\mathbb T$, $e(x)=e^{2\pi ix}$; a function $h\in H^2$ is identified with its boundary values $h(x)=\sum_{k\ge0}\hat h(k)e(kx)$; $\|h\|^2=\sum|\hat h(k)|^2=\int_{\mathbb T}|h|^2$.
>
> **Setting (S).** $n\ge1$, $N\ge0$ integers, $\mathcal K=\{k_1<\dots<k_n\}$ integers with $1\le k_1$, $k_n\le N$; $F\subset\mathbb T$ measurable, $\beta=1-|F|$; $0<\rho\le1$; $h\in H^2$, $\|h\|\le1$, $\int_F|h|^2\le\rho^2$, and $\hat h(k)=0$ for all $0\le k<N$ with $N-k\notin\mathcal K$.
>
> **Condition (G)** for a finite set $\{k_1<\dots<k_r\}$ of positive integers: for every $1\le j<r$ the number $\gcd(k_{j+1},\dots,k_r)$ does not divide $k_j$.
>
> **Theorem 1.** In (S) let $\beta<\frac12$ and let $\mathcal K$ satisfy (G). Then $|\hat h(N)|\le\sqrt2\,(3n\rho^{1-2\beta})^{1-\beta}$.
>
> **Corollary 1.** (G) holds if $k_1\mid k_2\mid\dots\mid k_n$ (for instance $k_j=2^j$), and if for some prime $p$ the exponents of $p$ in $k_1,\dots,k_n$ are strictly increasing. If moreover $|F|\ge\frac34$, then $|\hat h(N)|\le5n\rho^{3/8}$.
>
> **Theorem 2.** In (S) let $m\ge1$ be an integer with $m\beta<1$ such that no element of $\mathcal K$ is divisible by $m$. Then $|\hat h(N)|\le\sqrt2\,\rho^{1-m\beta}$.
>
> **Theorem 3.** In (S) let $m\ge1$ be an integer with $m\beta<\frac12$ such that $\mathcal K_m=\{k\in\mathcal K:m\mid k\}$ is non-empty and satisfies (G); $r=\#\mathcal K_m$. Then $|\hat h(N)|\le\sqrt2\,(3r\rho^{1-2m\beta})^{1-m\beta}$.
>
> **Theorem 4.** For $\delta\in(0,\frac12]$, $C\ge1$, $\vartheta>0$ let $L(\delta;C,\vartheta)$ be the statement: *for all $n\ge1$, $N\ge0$, all $h\in H^2$ with $\|h\|\le1$ and at most $n$ non-zero coefficients $\hat h(k)$, $0\le k<N$, all measurable $F$ with $|F|\ge1-\delta$ and all $0<\rho\le1$ with $\int_F|h|^2\le\rho^2$: $|\hat h(N)|\le C^n\rho^\vartheta$.* For $f\in L^2(\mathbb R)$ let $\hat f(\xi)=\int f(x)e(-\xi x)dx$, $\mathbb R_-=(-\infty,0)$, $\alpha_f(a)=\inf_{|E|\le a}\int_{\mathbb R\setminus E}|f|^2$, $\beta_f(b)=\inf_{\Sigma\subset\mathbb R_-,|\Sigma|\le b}\int_{\mathbb R_-\setminus\Sigma}|\hat f|^2$. If $L(\delta;C,\vartheta)$ holds for some $\delta,C,\vartheta$, then for every $C_Q>16\log C/(\delta\vartheta)$: every $f\in L^2(\mathbb R)$ with $e^{C_Qa_kb_k}(\alpha_f(a_k)+\beta_f(b_k))\to0$ for some $a_k\to\infty$, $b_k\to\infty$ is $0$.

**Claim ledger.** Theorems 1, 2, 3, 4 and Corollary 1 [proved]. Numerical check in §6 [numerical, not used].

**External results used.** Jensen's inequality for $H^2$: $\log|g(0)|\le\int_{\mathbb T}\log|g|$ for $0\ne g\in H^2$ (standard, e.g. J. B. Garnett, *Bounded Analytic Functions*, Ch. II). Theorem 4 follows the scheme of F. L. Nazarov, Algebra i Analiz 5 (1993), no. 4, 3–66, §§2.1 and 2.4 (random periodization); all steps are proved here.

## 2. One application of Jensen's inequality

**Lemma 2.1.** Let $g\in H^2$, $\|g\|\le\alpha$, $S\subset\mathbb T$ measurable, $|S|\ge\gamma\ge0$, $\int_S|g|^2\le\sigma^2$, $0<\sigma\le\alpha$. Then $|g(0)|\le\sqrt2\,\alpha(\sigma/\alpha)^\gamma$.

*Proof.* Let $g(0)\ne0$ and $\gamma'=|S|\ge\gamma$. By Jensen's inequality for $H^2$ and by the concavity of the logarithm on $S$ and on $\mathbb T\setminus S$ (terms with measure $0$ are omitted),
$$2\log|g(0)|\le\int_S\log|g|^2+\int_{\mathbb T\setminus S}\log|g|^2\le\gamma'\log\frac{\sigma^2}{\gamma'}+(1-\gamma')\log\frac{\alpha^2}{1-\gamma'}=2\gamma'\log\sigma+2(1-\gamma')\log\alpha+H(\gamma'),$$
$H(\gamma')=-\gamma'\log\gamma'-(1-\gamma')\log(1-\gamma')\le\log2$. So $|g(0)|\le\sqrt2\,\sigma^{\gamma'}\alpha^{1-\gamma'}=\sqrt2\,\alpha(\sigma/\alpha)^{\gamma'}\le\sqrt2\,\alpha(\sigma/\alpha)^\gamma$, because $\sigma\le\alpha$. $\square$

## 3. Proofs of Theorems 1–3

**Proof of Theorem 1.** Let $f(x)=e(-Nx)h(x)$, $c_0=\hat h(N)$, $a_j=\hat h(N-k_j)$, $c_m=\hat h(N+m)$ for $m\ge1$. By (S),
$$f(x)=c_0+\sum_{j=1}^na_je(-k_jx)+\sum_{m\ge1}c_me(mx),\qquad\|f\|\le1,\quad\int_F|f|^2\le\rho^2.\tag{3.1}$$

*Step 1: all $a_j$ are small.* Claim: $|a_j|\le1.64\,\rho^{1-2\beta}$ for $1\le j\le n$.

Let first $1\le j<n$. Put $D=\gcd(k_{j+1},\dots,k_n)$ and write $k_j/D=p/q$ in lowest terms. By (G), $q\ge2$. Since $\gcd(p,q)=1$, there is an integer $s$ with $sp\equiv\lfloor q/2\rfloor\pmod q$. Let $t=s/D$. Then

* $k_it=s\,k_i/D\in\mathbb Z$ for $i>j$;
* $k_jt=sp/q\equiv\lfloor q/2\rfloor/q\pmod1$, and $\lfloor q/2\rfloor/q\in[\frac13,\frac12]$ for $q\ge2$. Hence $|e(-k_jt)-1|=2\sin(\pi\lfloor q/2\rfloor/q)\ge2\sin\frac\pi3=\sqrt3$.

Let $f_t(x)=f(x+t)-f(x)$. The coefficient of $f_t$ at the frequency $\nu$ is $(e(\nu t)-1)$ times that of $f$. So the coefficients at the frequencies $0$ and $-k_i$, $i>j$, vanish, and
$$g(x):=e(k_jx)f_t(x)=\sum_{i\le j}a_i(e(-k_it)-1)e((k_j-k_i)x)+\sum_{m\ge1}c_m(e(mt)-1)e((k_j+m)x)$$
has only frequencies $\ge0$ (as $k_i<k_j$ for $i<j$). So $g\in H^2$, $g(0)=a_j(e(-k_jt)-1)$ and $|g(0)|\ge\sqrt3|a_j|$. Moreover $\|g\|\le2$. Let $S=F\cap(F-t)$; then $|S|\ge1-2\beta>0$, and for $x\in S$ both $x$ and $x+t$ lie in $F$, so $\|g\|_{L^2(S)}\le2\rho$. Lemma 2.1 with $\alpha=2$, $\sigma=2\rho$, $\gamma=1-2\beta$ gives $\sqrt3|a_j|\le2\sqrt2\,\rho^{1-2\beta}$, and $2\sqrt2/\sqrt3<1.64$.

For $j=n$ take $g(x)=e(k_nx)f(x)\in H^2$, $g(0)=a_n$, $S=F$, $\alpha=1$, $\sigma=\rho$, $\gamma=1-\beta$: $|a_n|\le\sqrt2\rho^{1-\beta}\le1.64\rho^{1-2\beta}$.

*Step 2: remove the head.* Let $f^\flat=f-\sum_ja_je(-k_jx)=c_0+\sum_{m\ge1}c_me(mx)\in H^2$. Then $f^\flat(0)=c_0$, $\|f^\flat\|\le\|f\|\le1$, and by Step 1
$$\|f^\flat\|_{L^2(F)}\le\rho+\sum_j|a_j|\le\rho+1.64n\rho^{1-2\beta}\le\sigma:=3n\rho^{1-2\beta}.$$
If $\sigma\ge1$, the bound of the theorem is at least $\sqrt2\ge\|h\|\ge|\hat h(N)|$. If $\sigma<1$, Lemma 2.1 with $\alpha=1$, $S=F$, $\gamma=1-\beta$ gives $|c_0|\le\sqrt2\,\sigma^{1-\beta}$. $\square$

**Proof of Corollary 1.** If $k_1\mid\dots\mid k_n$, then $\gcd(k_{j+1},\dots,k_n)=k_{j+1}>k_j$ does not divide $k_j$. If the exponents of $p$ are strictly increasing, the exponent of $p$ in $\gcd(k_{j+1},\dots,k_n)$ is that of $k_{j+1}$, which is larger than that of $k_j$. If $\beta\le\frac14$, then $1-2\beta\ge\frac12$ and $1-\beta\ge\frac34$. If $3n\rho^{1/2}\ge1$, then $5n\rho^{3/8}\ge5n(3n)^{-3/4}\geq\frac5{3^{3/4}}>1$, and there is nothing to prove. Otherwise $3n\rho^{1-2\beta}\le3n\rho^{1/2}<1$, and Theorem 1 gives $|\hat h(N)|\le\sqrt2(3n\rho^{1/2})^{3/4}\le3\sqrt2\,n\rho^{3/8}<5n\rho^{3/8}$. $\square$

**The averaging operator.** For $m\ge1$ let
$$h_m(x)=\frac1m\sum_{i=0}^{m-1}e(-Ni/m)\,h(x+i/m),\qquad F_m=\bigcap_{i=0}^{m-1}(F-i/m).\tag{3.2}$$
Since $\frac1m\sum_ie((k-N)i/m)$ is $1$ if $k\equiv N\pmod m$ and $0$ otherwise, $\hat h_m(k)=\hat h(k)$ if $k\equiv N\pmod m$ and $\hat h_m(k)=0$ otherwise. So $h_m\in H^2$, $\|h_m\|\le1$, $\hat h_m(N)=\hat h(N)$; and for $0\le k<N$, $\hat h_m(k)\ne0$ implies $N-k\in\mathcal K_m$. Moreover $|F_m|\ge1-m\beta$, and by Minkowski's inequality $\|h_m\|_{L^2(F_m)}\le\frac1m\sum_i\|h(\cdot+i/m)\|_{L^2(F_m)}\le\rho$, because $x\in F_m$ implies $x+i/m\in F$.

**Proof of Theorem 2.** Now $\mathcal K_m=\emptyset$, so $g(x)=e(-Nx)h_m(x)\in H^2$, $g(0)=\hat h(N)$, $\|g\|\le1$, $\|g\|_{L^2(F_m)}\le\rho$, $|F_m|\ge1-m\beta>0$. Lemma 2.1 with $\alpha=1$, $\sigma=\rho$, $\gamma=1-m\beta$. $\square$

**Proof of Theorem 3.** The function $h_m$, the set $\mathcal K_m$ ($r$ elements) and the set $F_m$ satisfy (S) with the same $N$ and $\rho$ and with $\beta_m=1-|F_m|\le m\beta<\frac12$. Theorem 1 gives $|\hat h(N)|\le\sqrt2(3r\rho^{1-2\beta_m})^{1-\beta_m}$. If $3r\rho^{1-2m\beta}\ge1$, the bound to be proved is at least $\sqrt2$ and holds trivially. Otherwise $x:=3r\rho^{1-2\beta_m}\le3r\rho^{1-2m\beta}<1$, and $x^{1-\beta_m}\le x^{1-m\beta}\le(3r\rho^{1-2m\beta})^{1-m\beta}$. $\square$

## 4. Proof of Theorem 4

**Lemma 4.1 (lattice averages).** Let $\varepsilon>0$, let $v$ be uniformly distributed on $(1,2)$ and $\omega=\varepsilon v$. For measurable $\varphi\colon\mathbb R\to[0,\infty)$ and measurable $S\subset\mathbb R$,
$$\mathbb E\sum_{m\in\mathbb Z\setminus\{0\}}\omega\,\varphi(m\omega)\le2\int_{\mathbb R}\varphi,\qquad\mathbb E\,\#\{m\in\mathbb Z\setminus\{0\}:m\omega\in S\}\le\frac{|S|}\varepsilon .$$

*Proof.* Let $m\ge1$. With $\xi=m\varepsilon v$, $\mathbb E\,\omega\varphi(m\omega)=\int_{m\varepsilon}^{2m\varepsilon}\frac{\xi}{m^2\varepsilon}\varphi(\xi)d\xi$ and $\mathbb P(m\omega\in S)=\int_{m\varepsilon}^{2m\varepsilon}\frac1{m\varepsilon}\mathbf 1_S(\xi)d\xi$. Sum over $m\ge1$; with $x=\xi/\varepsilon$ the weights at $\xi>0$ are $w_1(x)=x\sum_{x/2<m<x}m^{-2}$ and $\varepsilon^{-1}w_2(x)$, $w_2(x)=\sum_{x/2<m<x}m^{-1}$ (for all $x$ outside a countable set). We show $w_1\le2$ and $w_2\le1$ for $x\notin\mathbb Z$. Let $M=\lfloor x\rfloor$; if $M=0$ both sums are empty. If $M=2s$, $s\ge1$, then $x/2\in(s,s+\frac12)$ and $m$ runs over $s+1,\dots,2s$: $w_2\le s/(s+1)<1$, and $w_1\le(2s+1)\sum_{m=s+1}^{2s}\frac1{m(m-1)}=(2s+1)\frac1{2s}\le\frac32$. If $M=2s+1$, $s\ge0$, then $x/2\in(s+\frac12,s+1)$ and $m$ runs over $s+1,\dots,2s+1$: $w_2\le(s+1)/(s+1)=1$; for $s=0$, $w_1=x<2$; for $s\ge1$, $w_1\le(2s+2)\bigl(\frac1{(s+1)^2}+\sum_{m=s+2}^{2s+1}\frac1{m(m-1)}\bigr)=\frac2{s+1}+2-\frac{2s+2}{2s+1}\le1+\frac2{s+1}\le2$. Negative $m$ are treated in the same way and give the integrals over $\xi<0$. $\square$

**Lemma 4.2.** Let $L(\delta;C,\vartheta)$ hold. Let $f\in L^2(\mathbb R)$, $\|f\|_2=1$, $a>0$, $E\subset\mathbb R$ with $|E|\le a$, $\Sigma\subset\mathbb R_-$ with $|\Sigma|<\infty$, and let $\eta>0$ satisfy $\int_{\mathbb R\setminus E}|f|^2+\int_{\mathbb R_-\setminus\Sigma}|\hat f|^2\le\eta$. Then
$$\Bigl|\int_Ef\Bigr|\le\Bigl(\frac{20a}\delta\Bigr)^{1/2}C^{\,1+8a|\Sigma|/\delta}(2\eta)^{\vartheta/2}.$$

*Proof.* Let $\varepsilon=\delta/(2a)$, $v$, $\omega=\varepsilon v\in(\frac\delta{2a},\frac\delta a)$ as in Lemma 4.1, $f_E=f\mathbf 1_E$ and $g(t)=\omega^{-1/2}\sum_{k\in\mathbb Z}f_E((t+k)/\omega)$, $t\in\mathbb T$. Since $\|f_E\|_{1}\le|E|^{1/2}\|f\|_2\le\sqrt a$, the series converges in $L^1(\mathbb T)$, and unfolding gives $\hat g(m)=\omega^{1/2}\hat f_E(m\omega)$ for $m\in\mathbb Z$. If $g(t)\ne0$, then $t\in\omega E+\mathbb Z$; so $|\{g\ne0\}|\le\omega|E|\le\delta$.

*Three estimates.* (i) By Lemma 4.1 with $\varphi=|\hat f_E|^2$ and $|\hat f_E(0)|^2\le a$, $\mathbb E\sum_m|\hat g(m)|^2\le\frac\delta a\cdot a+2\|f_E\|_2^2\le\frac52$. (ii) Let $X=\sum_{m<0,\,m\omega\notin\Sigma}|\hat g(m)|^2$. As $\hat f_E=\hat f-\widehat{f-f_E}$, $\mathbb EX\le2\int_{\mathbb R_-\setminus\Sigma}|\hat f_E|^2\le4\int_{\mathbb R_-\setminus\Sigma}|\hat f|^2+4\int_{\mathbb R\setminus E}|f|^2\le4\eta$. (iii) Let $\mathcal M=\{m<0:m\omega\in\Sigma\}$. Then $\mathbb E\#\mathcal M\le|\Sigma|/\varepsilon=2a|\Sigma|/\delta$. By Markov's inequality each of the events $\sum_m|\hat g(m)|^2>10$, $X>16\eta$, $\#\mathcal M>8a|\Sigma|/\delta$ has probability at most $\frac14$ (the last one has probability $0$ if $|\Sigma|=0$). Fix $\omega$ such that none of them occurs. Then $g\in L^2(\mathbb T)$, $\|g\|^2\le10$, and $\mathcal M$ is finite.

*The function $h$.* Let $D=\max(\{0\}\cup\{|m|:m\in\mathcal M\})$, $p=\sum_{m\ge0}\hat g(m)e(mt)+\sum_{m\in\mathcal M}\hat g(m)e(mt)$ and $h(t)=10^{-1/2}e(Dt)p(t)$. All frequencies of $p$ are $\ge-D$, so $h\in H^2$, and $\|h\|\le1$. Its coefficients below position $D$ vanish except possibly at the positions $D+m$, $m\in\mathcal M$; so at most $s=\#\mathcal M$ of them are non-zero. $\hat h(D)=10^{-1/2}\hat g(0)$. On $F=\{g=0\}$, $|F|\ge1-\delta$, we have $p=-(g-p)$ and $\|g-p\|^2=X\le16\eta$, so $\int_F|h|^2\le1.6\eta$; also $\int_F|h|^2\le1$. With $\rho^2=\min(1,2\eta)$ the statement $L(\delta;C,\vartheta)$ (for $n=\max(s,1)$ and $N=D$) gives $|\hat h(D)|\le C^{s+1}\rho^\vartheta\le C^{1+8a|\Sigma|/\delta}(2\eta)^{\vartheta/2}$. Finally $|\int_Ef|=|\hat f_E(0)|=\omega^{-1/2}|\hat g(0)|\le(2a/\delta)^{1/2}10^{1/2}|\hat h(D)|$. $\square$

**Proof of Theorem 4.** Let $f\ne0$; dividing by $\|f\|_2$ we may assume $\|f\|_2=1$ (this multiplies $\alpha_f+\beta_f$ by a constant). Let $C_Q>16\log C/(\delta\vartheta)$, $C_Q>0$, and $e^{C_Qa_kb_k}(\alpha_f(a_k)+\beta_f(b_k))\to0$. Choose $E_k\subset\mathbb R$ and $\Sigma_k\subset\mathbb R_-$ with $|E_k|\le a_k$, $|\Sigma_k|\le b_k$, $\int_{\mathbb R\setminus E_k}|f|^2\le\alpha_f(a_k)+e^{-2C_Qa_kb_k}$ and $\int_{\mathbb R_-\setminus\Sigma_k}|\hat f|^2\le\beta_f(b_k)+e^{-2C_Qa_kb_k}$, and let $\eta_k=\alpha_f(a_k)+\beta_f(b_k)+2e^{-2C_Qa_kb_k}>0$. Then $e^{C_Qa_kb_k}\eta_k\to0$.

Fix $\lambda\in\mathbb R$ and let $f^{(\lambda)}(x)=e(-\lambda x)f(x)$, so $|f^{(\lambda)}|=|f|$ and $\widehat{f^{(\lambda)}}(\xi)=\hat f(\xi+\lambda)$. For $\lambda\ge0$ let $\Sigma'_k=(\Sigma_k-\lambda)\cup[-\lambda,0)$, for $\lambda<0$ let $\Sigma'_k=(\Sigma_k-\lambda)\cap\mathbb R_-$. Then $\Sigma_k'\subset\mathbb R_-$, $|\Sigma'_k|\le b_k+|\lambda|$, and
$$\int_{\mathbb R_-\setminus\Sigma'_k}|\widehat{f^{(\lambda)}}|^2=\int_{(-\infty,\lambda)\setminus(\Sigma_k'+\lambda)}|\hat f|^2\le\int_{\mathbb R_-\setminus\Sigma_k}|\hat f|^2 ,$$
because $(-\infty,\lambda)\setminus(\Sigma_k'+\lambda)\subset\mathbb R_-\setminus\Sigma_k$ in both cases. (For $\lambda\ge0$, $\Sigma'_k+\lambda=\Sigma_k\cup[0,\lambda)$. For $\lambda<0$, $\Sigma_k'+\lambda=\Sigma_k\cap(-\infty,\lambda)$.) Lemma 4.2 for $f^{(\lambda)}$, $E_k$, $\Sigma_k'$, $\eta_k$ gives
$$\log|\hat f_{E_k}(\lambda)|=\log\Bigl|\int_{E_k}f^{(\lambda)}\Bigr|\le O_\delta(1)+\tfrac12\log a_k+\log C+\frac{8\log C}\delta a_k(b_k+|\lambda|)+\frac\vartheta2\log\eta_k .$$
Since $\log\eta_k\le-C_Qa_kb_k$ for large $k$, $\log a_k=o(a_kb_k)$, $a_k|\lambda|=o(a_kb_k)$ and $\frac{8\log C}\delta<\frac\vartheta2C_Q$, the right side tends to $-\infty$. So $\hat f_{E_k}(\lambda)\to0$ for every $\lambda\in\mathbb R$. On the other hand $\|f-f_{E_k}\|_2^2\le\eta_k\to0$, so $\hat f_{E_k}\to\hat f$ in $L^2(\mathbb R)$ and, along a subsequence, almost everywhere. Hence $\hat f=0$. $\square$

## 5. What this says about the sheet, and what stays open

* The sheet, item (4): "for other sets $F$ the first open case is the lacunary head $\{N-2^j:1\le j\le n\}$", for $F$ with $|F|\ge\frac12$. Corollary 1 proves the desired inequality for this head for every $F$ with $|F|>\frac12$, with the factor $n$ instead of $C^n$; for $|F|\ge\frac34$ the bound is $5n\rho^{3/8}$. For $|F|>\frac23$ Theorem 2 with $m=3$ even gives $\sqrt2\rho^{3|F|-2}$, without any dependence on $n$. The case $|F|=\frac12$ exactly is not covered; by Theorem 4 it is not needed for Nazarov's question.
* The *question itself* is not answered: it needs heads without arithmetic structure. After the random periodization the positions of the head are $m$ with $m\omega\in\Sigma$, $\omega$ random, and for a general spectral set $\Sigma$ they do not satisfy (G). The next test cases are heads with bounded ratios $k_{j+1}/k_j$ and $\gcd(k_{j+1},\dots,k_n)=1$ for most $j$, for instance $k_j=\lfloor\theta^j\rfloor$.
* Exact scope of the method: a head term $k_j$ is controlled by a translation that fixes all larger distances modulo $1$ and moves $k_jt$ away from $\mathbb Z$; such a translation exists if and only if (G) holds at $j$.

## 6. Edge cases and checks

1. $n=1$: (G) is empty; Theorem 1 gives $|\hat h(N)|\le\sqrt2(3\rho^{1-2\beta})^{1-\beta}$. (For $n=1$ Step 1 only uses $j=n$, so $\rho^{1-\beta}$ could replace $\rho^{1-2\beta}$.) The paper's example (Remark "one step loses a logarithm") has $|F|=\frac12$, $|\hat h(1)|\asymp\rho^{1/2}\log\frac1\rho$; for $\beta\to\frac12$ our bound degenerates, so there is no contradiction. For $\beta=0$ ($F=\mathbb T$) the bound is $3\sqrt2\,n\rho$, while trivially $|\hat h(N)|\le\rho$.
2. $\beta\ge\frac12$: $F\cap(F-t)$ can be empty for the translation used; Theorem 1 says nothing.
3. $\mathcal K$ not ordered by divisibility but with increasing $p$-adic exponents: $\mathcal K=\{3,2\cdot5,4\cdot7,8\cdot9\}=\{3,10,28,72\}$: $\gcd(10,28,72)=2\nmid3$, $\gcd(28,72)=4\nmid10$, $72\nmid28$. (G) holds.
4. (G) fails for $\mathcal K=\{1,2,3\}$ ($\gcd(2,3)=1$), as it must for blocks.
5. Theorem 2 with $m=1$: $\mathcal K$ would have to be empty, so it does not occur in (S).
6. *Numerical check* (`code_A/chain_check.py`, evidence only): for $k_j=2^j$, $n\le8$, three kinds of sets $\mathbb T\setminus F$ of measure $0.1$ and $0.25$ on a grid of $1024$ points and $\rho=10^{-2},10^{-3},10^{-4}$, the largest $|\hat h(N)|$ found by solving the quadratic extremal problem (frequencies up to $N+160$) is below the bound in all cases and does not grow with $n$ (for example $2.4\cdot10^{-3}$ to $2.5\cdot10^{-3}$ for $\beta=0.25$, $\rho=10^{-4}$, $2\le n\le8$).

## 7. Literature and novelty

*Searches (21 December 2026).* arXiv API and web: $H^2$ functions with finitely many negative frequencies small on a set; prediction with missing or added observations; Menshov spectra. *Found:* (a) for a head that is a full block $N-1,\dots,N-n$ the extremal problem is solved exactly by a formula of T. Nakazi, *Two problems in prediction theory*, Studia Math. 78 (1984), 7–14 (see also M. Pourahmadi, A. Inoue, Y. Kasahara, Proc. Amer. Math. Soc. 135 (2007), 1233–1239); heads at arbitrary places correspond to prediction with $n$ missing values, and no bounds of the type needed here were found; (b) G. Kozma, A. Olevskii, *Perturbing PLA*, J. Anal. Math. 121 (2013), 279–298, Theorem 2, a qualitative result for spectra $\mathbb Z_+\cup\{-q(k)\}$ with $q(k+1)/q(k)\to\infty$.

Verdict: Theorems 1–3 NEW AS FAR AS WE CAN TELL (the device – a difference of two translates and Jensen's inequality – is elementary; differences of translates are the main tool of Nazarov's paper for Zygmund's theorem). Theorem 4 is a variant of the paper's Proposition on (L$^*$) (there $\delta=\frac12$), low novelty.

## 8. Steps an auditor should attack hardest

1. Theorem 1, Step 1: existence of $t$; the frequencies of $g$; that the terms $i<j$ are harmless although they are not small.
2. The passage from $\|\cdot\|_{L^2(S)}\le2\rho$ and $\|g\|\le2$ to $\rho^{1-2\beta}$ (Lemma 2.1).
3. Theorem 3: monotonicity in $\beta_m\le m\beta$.
4. Lemma 4.1: the weights $w_1\le2$, $w_2\le1$; Theorem 4: the sets $\Sigma'_k$ for both signs of $\lambda$ and the strict inequality for $C_Q$.

## 9. Proposed sheet text (LaTeX)

```latex
\item[(7)] \emph{Heads with arithmetic structure} (third pass). Let $h$, $n$, $N$, $\rho$ and $F$ be as in (4), $\beta=1-|F|<\frac12$, and let
the head be $\{N-k_1,\dots,N-k_n\}$, $k_1<\dots<k_n$, such that $\gcd(k_{j+1},\dots,k_n)\nmid k_j$ for all $j<n$ (for instance
$k_1\mid k_2\mid\dots\mid k_n$). Then $|\hat h(N)|\le\sqrt2(3n\rho^{1-2\beta})^{1-\beta}$. This settles the lacunary head $\{N-2^j\}$, which was
the first open case of the missing lemma, with $n$ in place of $C^n$. If no $k_j$ is divisible by $m$ and $m\beta<1$, then
$|\hat h(N)|\le\sqrt2\rho^{1-m\beta}$. In the reduction of the problem to the missing lemma it suffices to know the lemma for $|F|\ge1-\delta$
with one fixed $\delta>0$. \emph{Proof in brief.} For a translation $t$ that fixes all distances larger than $k_j$ modulo $1$, the function
$h(\cdot+t)e(-Nt)-h$ has $N-k_j$ as its lowest frequency and is small on $F\cap(F-t)$; Jensen's inequality bounds the coefficient at
$N-k_j$. So all head coefficients are small, and they can be subtracted at once. Still open: heads without such structure, for instance
$k_j=\lfloor\theta^j\rfloor$.
```

## Errata after the audit (21 December 2026, 22:47 PT)

The text above is unchanged (its md5 was d7edd9ed05808c9357aa9822f213647a). The fixes F1–F5 of `audit_hostile_A.md` concern wording and credit, not the proofs.

* **E1 (F1, overclaim).** Withdrawn: in Section 5 the sentence "Corollary 1 proves the desired inequality for this head for every $F$ with $|F|>\frac12$", and in Section 9 "This settles the lacunary head $\{N-2^j\}$, which was the first open case of the missing lemma". The lemma is asked for *all* $|F|\ge\frac12$ with *absolute* constants, and the exponent $(1-2\beta)(1-\beta)$ of Theorem 1 tends to $0$ as $|F|\to\frac12$. Theorem 1 and Corollary 1 give fixed constants only for $|F|\ge\frac34$ (or $|F|\ge\frac12+\kappa$ with a fixed $\kappa>0$).
  The gap is closed by **Theorem R** of `audit_hostile_A.md`, Section 3 (second, independent proof: `blind_reconstruction_B.md`): if $\mathcal K$ satisfies (G) and $|F|\ge\frac12$, then $|\hat h(N)|\le4n^{1/4}\rho^{1/64}$; the second proof gives $3n^{1/8}\rho^{1/64}$. With it the sentence is true: the missing lemma holds for all heads with (G), the lacunary head included.
* **E2 (F2, credit).** Add to Section 7: the translation device, for exactly the spectrum $\{-2^n\}\cup\mathbb Z_+$, is in G. Kozma, A. Olevskii, *Perturbing PLA*, J. Anal. Math. 121 (2013), 279–298, arXiv:1202.5538, end of §4. They show that this set is a "Privalov spectrum" (a series with this spectrum that converges to $0$ on a set of positive measure is trivial), ask how sparse $Q$ must be for $-Q\cup\mathbb Z_+$ to be one, and mention that F. Nazarov considered this problem in the early 1990s in unpublished work. New as far as we can tell are only the quantitative form and condition (G).
* **E3 (F3, scope).** (G) means that $\gcd(k_1,\dots,k_n)\mid\gcd(k_2,\dots,k_n)\mid\dots\mid k_n$ is a strict chain of divisors. So it forces $n\le1+\log_2k_n$. The heads that the reduction produces from a general spectral set do not satisfy it, and Theorem 2 amounts there to another choice of the step of the periodization. No new uniqueness statement for $f$ follows.
* **E4 (constants; from `blind_reconstruction_A.md`, checked by the auditor).** Theorem 4 holds for every $C_Q>4\log C/(\delta\vartheta)$. In Lemma 4.2 it is enough to use Markov's inequality in the form $\mathbb P(\#\mathcal M\ge(1+\eta)2a|\Sigma|/\delta)\le\frac1{1+\eta}$ and to give the two other events small probabilities (at the price of a factor that depends on $\eta$ only). In Theorems 1 and 3 the numbers $3n$, $3r$ may be replaced by $3\sqrt n$, $3\sqrt r$ (Parseval's identity instead of the triangle inequality in Step 2).
* **E5 (F5).** In the proof of Theorem 4 read $O_{\delta,\vartheta}(1)$ instead of $O_\delta(1)$.
* **Status.** Theorems 1–4 and Corollary 1: hostile audit and blind reconstruction (level 1), both VALID. Section 9 (proposed text) is superseded by item (7) of the sheet `problems/N134-*/problem.tex`; the audit record is `AUDIT.md`.
