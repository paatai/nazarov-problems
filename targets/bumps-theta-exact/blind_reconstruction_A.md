Curated by Paata Ivanisvili

# Blind reconstruction A: the exact condition on the averages in the two-weight problem

Only the file `blind_statements_A.md` was read. Setting, definitions and numbering are those of that file. Tuesday, 29 December 2026.

| Statement | Verdict | Comment |
|---|---|---|
| 1(a), 1(b) (bumping one measure) | **VALID** | proved as stated in Section 4 |
| 2 (the exact condition, all 1 < p < ∞) | **VALID** | proved as stated in Section 5; for (ii) ⇒ (i) the first Riesz transform and pairs in which one measure is a point mass are enough |
| 3 (Orlicz form, p = 2) | **VALID** | proved as stated in Section 6, from Statement 2 |

**Differences between the statements and what is proved here.** None: all three statements are proved in the stated generality ($n\ge1$, arbitrary locally finite measures, all Calderón–Zygmund operators with Dini modulus, all $1 < p < \infty$ in Statement 2). Section 7.3 contains some additional facts.

**What is quoted.** One theorem: the pointwise sparse domination of Calderón–Zygmund operators with Dini kernels for functions in $L^1(dx)$ (Theorem A in 0.3). Everything else is proved below, including the testing theorem for positive dyadic operators and arbitrary measures.

**Idea.** The smooth truncations $T_\delta$ are Calderón–Zygmund operators with constants independent of $\delta$, and their kernels are continuous on $\mathbb R^{2n}$. So one can replace $\mu,\nu$ by their averages at scale $\varepsilon$, use sparse domination for functions, and let $\varepsilon\to0$; the hypotheses survive the averaging with uniform constants. The resulting sparse forms are estimated by two testing conditions. Both contain the same inner sum $\sum_{Q'\subset Q}\langle\mu\rangle_{Q'}\langle\nu\rangle_{Q'}|Q'|$. It is split according to the levels $\langle\mu\rangle_{Q'}\approx2^k$. For the small cubes $Q'$ the hypothesis is used only with a power less than 1; the remaining power of $\langle\nu\rangle_{Q'}$ is moved to the large cube $Q$ by Kolmogorov's inequality. This gives geometric decay in the distance of the levels of $Q'$ and $Q$, and the sum over the levels becomes $\sum_k1/\psi(2^k)$ (and not $\sum_k\psi(2^k)^{-1/2}$, which is what a separate estimate of every level gives for $p=2$).

## 0. Conventions and the quoted theorem

**0.1. Notation.** $1 < p < \infty$, $p'=p/(p-1)$, hence $(p-1)(p'-1)=1$ and $(p-1)p'=p$; $q=\max(1,p-1)$. All functions are Borel functions. For a measure $\sigma$, a function $f$ and a cube $Q$

$$\langle\sigma\rangle_Q=\frac{\sigma(Q)}{|Q|},\qquad \langle f\sigma\rangle_Q=\frac{1}{|Q|}\int_Q f\ d\sigma ,\qquad \langle f\rangle^{\sigma}_Q=\frac{1}{\sigma(Q)}\int_Q f\ d\sigma\quad(\text{if }\sigma(Q) > 0).$$

$\ell(Q)$ is the side length of $Q$, $|x|$ the Euclidean norm, $|x|_\infty=\max_i|x_i|$. $C(\dots)$ is a finite constant which depends only on the quantities in the brackets and may change from line to line.

**0.2. Dyadic lattices, packing, sparse families.** A *dyadic lattice* is a family $\mathcal D=\bigcup_{k\in\mathbb Z}\mathcal D_k$, where $\mathcal D_k$ is a partition of $\mathbb R^n$ into half-open cubes of side $2^{-k}$ and $\mathcal D_{k+1}$ refines $\mathcal D_k$. Two cubes of $\mathcal D$ are disjoint or nested. A finite set $\mathcal S\subset\mathcal D$ *has packing constant* $\Lambda$ if

$$\sum_{Q\in\mathcal S,\ Q\subset R}|Q|\le\Lambda|R|\qquad\text{for every }R\in\mathcal D. \tag{0.1}$$

Then every subset $\mathcal S'\subset\mathcal S$ satisfies

$$\sum_{Q\in\mathcal S'}|Q|\le\Lambda\Bigl|\bigcup_{Q\in\mathcal S'}Q\Bigr| ; \tag{0.2}$$

to see this, apply (0.1) to the maximal cubes $R$ of $\mathcal S'$, which are disjoint. A family $\mathcal S$ of arbitrary cubes is $\eta$-*sparse* if there are pairwise disjoint Borel sets $E_Q\subset Q$, $Q\in\mathcal S$, with $|E_Q|\ge\eta|Q|$.

**0.3. Theorem A (pointwise sparse domination).** *Let $T$ be a Calderón–Zygmund operator in the sense of the Setting and $\eta_n=\frac{1}{2\cdot 3^n}$. For every $f\in L^1(\mathbb R^n,dx)$ with compact support there is an $\eta_n$-sparse family $\mathcal S$ of cubes such that for a.e. $x$*

$$|Tf(x)|\le c_n\Bigl(\Vert T\Vert_{L^2\to L^2}+C_K+\int_0^1\omega(t)\frac{dt}{t}\Bigr)\sum_{Q\in\mathcal S}\langle|f|\ dx\rangle_Q 1_Q(x).$$

This is [Le, Theorem 3.1, p. 343]; compare [La] and [HRT, Theorem 2.4]. Hypotheses in the original: the class of operators in [Le, Section 2.2] is the class of the Setting ($T$ bounded on $L^2(dx)$, size condition, smoothness condition for $|x-y| > 2|x-x'|$ with $\omega$ increasing, subadditive, $\omega(0)=0$, Dini condition), the cubes are half-open, $c_n$ depends only on $n$, and the value of $\eta_n$ is given at the end of the proof. Only Lebesgue measure occurs in Theorem A, so nothing about $\mu,\nu$, atoms or $p$ has to be checked there. The passage to $\mu,\nu$ is done in Section 1.

**0.4. One-third trick.** For $\alpha\in\lbrace0,1/3\rbrace^n$ let $\mathcal D^\alpha_k$ be the set of the cubes $2^{-k}([0,1)^n+m+(-1)^k\alpha)$, $m\in\mathbb Z^n$, and $\mathcal D^\alpha=\bigcup_k\mathcal D^\alpha_k$. *Each $\mathcal D^\alpha$ is a dyadic lattice, and for every cube $Q$ there are $\alpha$ and $Q^\ast\in\mathcal D^\alpha$ with $Q\subset Q^\ast$ and $\ell(Q^\ast) < 6\ell(Q)$.*

*Proof.* Consider one coordinate. The end points of the intervals of generation $k$ form the set $E^{\alpha}_k=2^{-k}(\mathbb Z+(-1)^k\alpha)$, and $E^\alpha_k\subset E^\alpha_{k+1}$ because $2(-1)^k\alpha+(-1)^k\alpha=3(-1)^k\alpha\in\mathbb Z$. So $\mathcal D^\alpha$ is a dyadic lattice. Given $Q$, choose $k$ with $3\ell(Q)\le2^{-k} < 6\ell(Q)$. Points of $E^0_k$ and of $E^{1/3}_k$ have distance at least $2^{-k}/3\ge\ell(Q)$. Two points of an open interval of length $\ell(Q)$ have distance less than $\ell(Q)$. Hence the interior of the $i$-th projection of $Q$ does not meet $E^{\alpha_i}_k$ for a suitable $\alpha_i\in\lbrace0,1/3\rbrace$, and this projection is contained in one interval of generation $k$. $\square$

## 1. From Calderón–Zygmund operators and arbitrary measures to sparse forms

### 1.1. The truncations are Calderón–Zygmund operators uniformly in δ

Let $T$ be a Calderón–Zygmund operator, $\delta > 0$, $K_\delta(x,y)=K(x,y)\chi(|x-y|/\delta)$ for $x\ne y$, $K_\delta(x,x)=0$, and $T_\delta f(x)=\int K_\delta(x,y)f(y)dy$ for $f\in L^2(\mathbb R^n,dx)$.

**Lemma 1.** (a) $K_\delta$ is continuous on $\mathbb R^n\times\mathbb R^n$ and $|K_\delta(x,y)|\le C_K\min(\delta^{-n},|x-y|^{-n})$.
(b) $K_\delta$ satisfies the kernel conditions of the Setting with the same $C_K$ and with $\omega_1(t)=\omega(t)+2^{n+3}\Vert\chi'\Vert_\infty C_K t$ instead of $\omega$.
(c) $\Vert T_\delta\Vert_{L^2\to L^2}\le C(n)C_K+(1+3^{n/2})\Vert T\Vert_{L^2\to L^2}$.

*Proof.* (a) $\omega$ is increasing and $\int_0^1\omega(t)dt/t < \infty$, so $\omega(t)\to0$ as $t\to0$. The smoothness condition, used first in $x$ and then in $y$, shows that $K$ is continuous on $\lbrace x\neq y\rbrace$. Since $K_\delta=0$ for $|x-y|\le\delta$, $K_\delta$ is continuous everywhere. The bound follows from $0\le\chi\le1$.

(b) Let $r=|x-y| > 2|x-x'|$ and $r'=|x'-y|$, so $r/2 < r' < 3r/2$. Then

$$K_\delta(x,y)-K_\delta(x',y)=[K(x,y)-K(x',y)]\chi(r/\delta)+K(x',y)[\chi(r/\delta)-\chi(r'/\delta)].$$

If the last bracket is not $0$, then $\min(r,r') < 2\delta$, hence $r < 4\delta$, and the bracket is at most $\Vert\chi'\Vert_\infty|r-r'|/\delta\le4\Vert\chi'\Vert_\infty|x-x'|/r$. Moreover $|K(x',y)|\le C_K2^nr^{-n}$. So the last product is at most $2^{n+2}\Vert\chi'\Vert_\infty C_K\frac{|x-x'|}{r}r^{-n}$. The same holds for the differences in the other variable. Add the two estimates. The function $\omega_1$ is increasing and subadditive, $\omega_1(0)=0$, and it satisfies the Dini condition.

(c) By Fatou's lemma it is enough to consider bounded $f$ with compact support (if $f_j\to f$ in $L^2$, then $T_\delta f_j(x)\to T_\delta f(x)$ for every $x$, because $K_\delta(x,\cdot)\in L^2$). Let $P$ run through the cubes $\delta(m+[0,1)^n)$, $m\in\mathbb Z^n$, and let $3P$ be the concentric cube of side $3\delta$. Let $x\in P$. If $y\notin3P$, then $|x-y|\ge\delta$; if $y\in3P$, then $|x-y|\le2\sqrt n\ \delta$. So $\chi(|x-y|/\delta)$ and $1_{(3P)^c}(y)$ are both $0$ for $|x-y| < \delta$ and both $1$ for $|x-y| > 2\sqrt n\ \delta$. The interior of $3P$ contains $P$ and does not meet the support of $f1_{(3P)^c}$, so $T(f1_{(3P)^c})(x)=\int_{(3P)^c}K(x,y)f(y)dy$ for a.e. $x\in P$, and therefore

$$|T_\delta f(x)-T(f1_{(3P)^c})(x)|\le u(x):=C_K\delta^{-n}\int_{|x-y|\le2\sqrt n\ \delta}|f(y)|dy\qquad\text{for a.e. }x\in P .$$

By Young's inequality $\Vert u\Vert_2\le C(n)C_K\Vert f\Vert_2$. On $P$ we have $T(f1_{(3P)^c})=Tf-T(f1_{3P})$, and

$$\sum_P\int_P|T(f1_{3P})|^2dx\le\Vert T\Vert^2\sum_P\int_{3P}|f|^2dx=3^n\Vert T\Vert^2\Vert f\Vert_2^2 .$$

Add the three contributions. $\square$

By Lemma 1 the operator $T_\delta$ satisfies the hypotheses of Theorem A with constants independent of $\delta$. So there is $C_T < \infty$, depending on $T$, $n$, $\chi$ but not on $\delta$ or $f$, such that for every bounded $f$ with compact support there is an $\eta_n$-sparse family $\mathcal S$ with

$$|T_\delta f(x)|\le C_T\sum_{Q\in\mathcal S}\langle|f|\ dx\rangle_Q1_Q(x)\qquad\text{for a.e. }x. \tag{1.1}$$

### 1.2. Averaging the measures

For $\varepsilon > 0$ let $Q(x,\varepsilon)=x+[-\varepsilon/2,\varepsilon/2)^n$. For a measure $\mu$ put $\mu_\varepsilon(x)=\varepsilon^{-n}\mu(Q(x,\varepsilon))$; the measure $\mu_\varepsilon(x)dx$ is also denoted by $\mu_\varepsilon$. For a bounded function $f$ with compact support put $f_\varepsilon(x)=\varepsilon^{-n}\int_{Q(x,\varepsilon)}f\ d\mu$. Similarly $\nu_\varepsilon$ and, with $\nu$ in place of $\mu$, $g_\varepsilon$.

**Lemma 2.** Let $\mu,\nu$ be arbitrary measures (atoms, also common atoms, are allowed).
(a) For every cube $Q$ and $\varepsilon > 0$ there is a cube $\widetilde Q$, depending only on $Q$ and $\varepsilon$, such that $\langle\mu_\varepsilon\rangle_Q\le3^n\langle\mu\rangle_{\widetilde Q}$ and $\langle\nu_\varepsilon\rangle_Q\le3^n\langle\nu\rangle_{\widetilde Q}$.
(b) $f_\varepsilon$ is bounded with compact support, and $f_\varepsilon=F_\varepsilon\mu_\varepsilon$ with a function $F_\varepsilon$ such that $\Vert F_\varepsilon\Vert_{L^p(\mu_\varepsilon)}\le\Vert f\Vert_{L^p(\mu)}$. Similarly $g_\varepsilon=G_\varepsilon\nu_\varepsilon$ with $\Vert G_\varepsilon\Vert_{L^{p'}(\nu_\varepsilon)}\le\Vert g\Vert_{L^{p'}(\nu)}$.
(c) For fixed $\delta > 0$ and bounded $f,g$ with compact support

$$\lim_{\varepsilon\to0}\int T_\delta f_\varepsilon(x)g_\varepsilon(x)dx=\iint K_\delta(x,y)f(y)g(x)d\mu(y)d\nu(x)=\int T_{\mu,\delta}f\ g\ d\nu .$$

*Proof.* (a) Let $Q=\prod_i[a_i,a_i+\ell)$. If $\ell\ge\varepsilon$, let $\widetilde Q=\prod_i[a_i-\ell,a_i+2\ell)$. For $x\in Q$ we have $Q(x,\varepsilon)\subset\widetilde Q$, so by Fubini's theorem $\mu_\varepsilon(Q)=\varepsilon^{-n}\int|\lbrace x\in Q:y\in Q(x,\varepsilon)\rbrace|d\mu(y)\le\mu(\widetilde Q)$, and $|\widetilde Q|=3^n|Q|$. If $\ell < \varepsilon$, let $\widetilde Q=\prod_i[a_i-\varepsilon,a_i+2\varepsilon)$. For $x\in Q$ again $Q(x,\varepsilon)\subset\widetilde Q$, so $\mu_\varepsilon(x)\le\varepsilon^{-n}\mu(\widetilde Q)=3^n\langle\mu\rangle_{\widetilde Q}$ on $Q$. The cube $\widetilde Q$ does not depend on the measure.

(b) $f_\varepsilon$ is bounded with compact support since $\mu$ is locally finite. If $\mu_\varepsilon(x)=0$, then $f_\varepsilon(x)=0$, and we put $F_\varepsilon(x)=0$; otherwise $F_\varepsilon=f_\varepsilon/\mu_\varepsilon$ is the mean value of $f$ on $Q(x,\varepsilon)$ with respect to $\mu$, and by Jensen's inequality $|F_\varepsilon(x)|^p\mu_\varepsilon(x)\le\varepsilon^{-n}\int_{Q(x,\varepsilon)}|f|^pd\mu$. Integrate in $x$ and use Fubini's theorem.

(c) By Fubini's theorem the integral on the left is $\iint K^{(\varepsilon)}(u,v)f(v)g(u)d\mu(v)d\nu(u)$, where $K^{(\varepsilon)}(u,v)$ is the mean value of $K_\delta$ over $(u+(-\frac\varepsilon2,\frac\varepsilon2]^n)\times(v+(-\frac\varepsilon2,\frac\varepsilon2]^n)$. By Lemma 1(a) $K_\delta$ is continuous on $\mathbb R^{2n}$, the diagonal included, so $K^{(\varepsilon)}\to K_\delta$ uniformly on compact sets. Since $f,g$ are bounded with compact support and $\mu,\nu$ are locally finite, the limit follows. $\square$

### 1.3. The reduction

For measures $\mu,\nu$ and a finite set $\mathcal S$ of cubes put

$$\mathcal B^{\mu,\nu}_{\mathcal S}(f,g)=\sum_{Q\in\mathcal S}\langle|f|\mu\rangle_Q\langle|g|\nu\rangle_Q|Q| .\tag{1.2}$$

**Proposition 3.** Let $\Lambda_n=2\cdot18^n$, let $\mu,\nu$ be measures and suppose that there is a number $N$ such that

$$\mathcal B^{\mu_\varepsilon,\nu_\varepsilon}_{\mathcal S}(F,G)\le N\Vert F\Vert_{L^p(\mu_\varepsilon)}\Vert G\Vert_{L^{p'}(\nu_\varepsilon)}\tag{1.3}$$

for all $0 < \varepsilon < 1$, all dyadic lattices $\mathcal D$, all finite $\mathcal S\subset\mathcal D$ with packing constant $\Lambda_n$ and all $F,G$. Then for every Calderón–Zygmund operator $T$, every $\delta > 0$ and every bounded $f$ with compact support $\Vert T_{\mu,\delta}f\Vert_{L^p(\nu)}\le72^n\Lambda_nC_TN\Vert f\Vert_{L^p(\mu)}$, with $C_T$ from (1.1). In particular the bound does not depend on $\delta$.

*Proof.* Let $f,g$ be bounded with compact support and $0 < \varepsilon < 1$. By (1.1) for the function $f_\varepsilon$ there is an $\eta_n$-sparse family $\mathcal S$ (it may depend on $f,\delta,\varepsilon$) such that

$$\Bigl|\int T_\delta f_\varepsilon\ g_\varepsilon dx\Bigr|\le C_T\sum_{Q\in\mathcal S}\langle|f_\varepsilon|dx\rangle_Q\langle|g_\varepsilon|dx\rangle_Q|Q| .\tag{1.4}$$

For $Q\in\mathcal S$ choose $\alpha(Q)$ and $Q^\ast\in\mathcal D^{\alpha(Q)}$ as in 0.4. Then $\langle|f_\varepsilon|dx\rangle_Q\le6^n\langle|f_\varepsilon|dx\rangle_{Q^\ast}$, similarly for $g_\varepsilon$, and $|Q|\le|Q^\ast|$. For $P\in\mathcal D^\alpha$ let $m_\alpha(P)$ be the number of $Q\in\mathcal S$ with $\alpha(Q)=\alpha$ and $Q^\ast=P$. For every $R\in\mathcal D^\alpha$

$$\sum_{P\in\mathcal D^\alpha,\ P\subset R}m_\alpha(P)|P|\le6^n\sum_{Q\in\mathcal S,\ Q\subset R}|Q|\le6^n\eta_n^{-1}\sum_{Q\in\mathcal S,\ Q\subset R}|E_Q|\le6^n\eta_n^{-1}|R|=\Lambda_n|R| .$$

Hence $m_\alpha(P)\le\Lambda_n$, and every finite subset of $\mathcal S^\alpha=\lbrace P\in\mathcal D^\alpha:m_\alpha(P)\ge1\rbrace$ has packing constant $\Lambda_n$. Since $|f_\varepsilon|=|F_\varepsilon|\mu_\varepsilon$ and $|g_\varepsilon|=|G_\varepsilon|\nu_\varepsilon$, the right side of (1.4) is at most

$$C_T36^n\Lambda_n\sum_{\alpha\in\lbrace0,1/3\rbrace^n}\ \sup_{\mathcal S'\subset\mathcal S^\alpha\text{ finite}}\mathcal B^{\mu_\varepsilon,\nu_\varepsilon}_{\mathcal S'}(F_\varepsilon,G_\varepsilon)\le C_T36^n\Lambda_n2^nN\Vert f\Vert_{L^p(\mu)}\Vert g\Vert_{L^{p'}(\nu)}$$

by (1.3) and Lemma 2(b). Let $\varepsilon\to0$. By Lemma 2(c) $|\int T_{\mu,\delta}f\ g\ d\nu|\le72^n\Lambda_nC_TN\Vert f\Vert_{L^p(\mu)}\Vert g\Vert_{L^{p'}(\nu)}$. The function $T_{\mu,\delta}f$ is bounded. Take the supremum over bounded $g$ with support in a ball $B$ and norm at most 1, and then let $B$ increase to $\mathbb R^n$. $\square$

Bounded functions with compact support are dense in $L^p(\mu)$, so Proposition 3 gives the uniform boundedness of the operators $T_{\mu,\delta}$. In 7.1 it is shown that under the hypotheses of the three statements the integral $T_{\mu,\delta}f(x)$ converges absolutely for every $f\in L^p(\mu)$ and every $x$, and that the bound holds for these functions too.

## 2. Dyadic tools

In this section $\mathcal D$ is a dyadic lattice, $\mathcal S\subset\mathcal D$ is a finite set, and $\sigma,w$ are arbitrary measures. Sums over $Q$, $Q'$ are sums over cubes of $\mathcal S$.

**Lemma 4 (Kolmogorov's inequality).** Let $\mathcal S$ have packing constant $\Lambda$, $0 < \tau < 1$ and $R\in\mathcal D$. Then

$$\sum_{Q\in\mathcal S,\ Q\subset R}\langle\sigma\rangle_Q^\tau|Q|\le\frac{\Lambda}{1-\tau}\langle\sigma\rangle_R^\tau|R| .$$

*Proof.* For $t > 0$ let $\Omega_t$ be the union of all $Q\in\mathcal S$ with $Q\subset R$, $\langle\sigma\rangle_Q > t$. It is the disjoint union of the maximal cubes of this kind, and $|Q| < \sigma(Q)/t$ for each of them, so $|\Omega_t|\le\min(|R|,\sigma(R)/t)$. The left side of the claim is equal to the first integral below, because $x^\tau=\int_0^x\tau t^{\tau-1}dt$; the inequality is (0.2), and the last integral is computed by splitting it at $t=\langle\sigma\rangle_R$:

$$\int_0^\infty\tau t^{\tau-1}\sum_{Q\subset R,\ \langle\sigma\rangle_Q > t}|Q|\ dt\le\Lambda\int_0^\infty\tau t^{\tau-1}\min(|R|,\sigma(R)/t)dt=\Lambda|R|\langle\sigma\rangle_R^\tau\Bigl(1+\frac{\tau}{1-\tau}\Bigr).\qquad\square$$

**Lemma 5 (one level is a Carleson family).** Let $\mathcal S$ have packing constant $\Lambda$, $t > 0$, $\mathcal S_{(t)}=\lbrace Q\in\mathcal S:t\le\langle\sigma\rangle_Q < 2t\rbrace$ and $R\in\mathcal D$. Then

$$\text{(a)}\ \sum_{Q\in\mathcal S_{(t)},\ Q\subset R}|Q|\le\Lambda\min(|R|,\sigma(R)/t),\qquad\text{(b)}\ \sum_{Q\in\mathcal S_{(t)},\ Q\subset R}\sigma(Q)\le2\Lambda\sigma(R).$$

*Proof.* (a) By (0.2) the sum is at most $\Lambda$ times the measure of the union, and the union is a disjoint union of maximal cubes $Q\subset R$ with $|Q|\le\sigma(Q)/t$. (b) $\sigma(Q)\le2t|Q|$ on $\mathcal S_{(t)}$; use (a). $\square$

**Lemma 6 (Wolff type inequality; compare [COV]).** Let $1 < s < \infty$, $w(Q) > 0$ and $\lambda_Q\ge0$ for $Q\in\mathcal S$. Then

$$\int\Bigl(\sum_Q\lambda_Q1_Q\Bigr)^sdw\le C(s)\sum_Q\lambda_Qw(Q)\varphi_Q^{s-1},\qquad\varphi_Q=\frac{1}{w(Q)}\sum_{Q'\subset Q}\lambda_{Q'}w(Q') .$$

*Proof.* Let $h=\sum_Q\lambda_Q1_Q$ and $h_Q=\sum_{Q'\subset Q}\lambda_{Q'}1_{Q'}$. The cubes of $\mathcal S$ which contain a point $x$ form a chain $Q_1\subset Q_2\subset\dots$, and $h_{Q_i}(x)=\sum_{j\le i}\lambda_{Q_j}$. By the mean value theorem $h_{Q_i}(x)^s-h_{Q_{i-1}}(x)^s\le s\lambda_{Q_i}h_{Q_i}(x)^{s-1}$. Summation gives

$$h^s\le s\sum_Q\lambda_Q1_Qh_Q^{s-1} .\tag{2.1}$$

*Case $1 < s\le2$.* By Jensen's inequality $\int_Qh_Q^{s-1}dw\le w(Q)\bigl(\frac{1}{w(Q)}\int_Qh_Qdw\bigr)^{s-1}=w(Q)\varphi_Q^{s-1}$. Integrate (2.1).

*Case $s > 2$.* We argue by induction and assume the lemma for the exponent $s-1 > 1$. For the family $\lbrace Q'\in\mathcal S:Q'\subset Q\rbrace$ it gives $\int h_Q^{s-1}dw\le C\sum_{Q'\subset Q}\lambda_{Q'}w(Q')\varphi_{Q'}^{s-2}$. Integrate (2.1), insert this and interchange the sums. Since $\sum_{Q\supset Q'}\lambda_Q\le h$ on $Q'$,

$$\int h^sdw\le C\sum_{Q'}\lambda_{Q'}\varphi_{Q'}^{s-2}w(Q')\sum_{Q\supset Q'}\lambda_Q\le C\int h\sum_{Q'}\lambda_{Q'}\varphi_{Q'}^{s-2}1_{Q'}dw .$$

By Hölder's inequality for the sum, with exponents $\frac{s-1}{s-2}$ and $s-1$, $\sum_{Q'}\lambda_{Q'}\varphi_{Q'}^{s-2}1_{Q'}\le U^{\frac{s-2}{s-1}}h^{\frac1{s-1}}$ with $U=\sum_{Q'}\lambda_{Q'}\varphi_{Q'}^{s-1}1_{Q'}$. By Hölder's inequality for the integral, with exponents $s-1$ and $\frac{s-1}{s-2}$,

$$\int h^sdw\le C\int(h^s)^{\frac{1}{s-1}}U^{\frac{s-2}{s-1}}dw\le C\Bigl(\int h^sdw\Bigr)^{\frac1{s-1}}\Bigl(\int U\ dw\Bigr)^{\frac{s-2}{s-1}} .$$

$\int h^sdw$ is finite because $\mathcal S$ is finite and $w$ is locally finite. Hence $\int h^sdw\le C(s)\int U\ dw$, which is the claim. $\square$

**Lemma 7 (testing theorem for positive dyadic operators; [NTV] for $p=2$, [LSU] in general; the proof follows [Tr], [Hy]).** Let $\sigma(Q)w(Q) > 0$ and $\lambda_Q\ge0$ for $Q\in\mathcal S$. Suppose that for every $R\in\mathcal S$

$$\int\Bigl(\sum_{Q\subset R}\lambda_Q\sigma(Q)1_Q\Bigr)^pdw\le A^p\sigma(R),\tag{2.2}$$

$$\int\Bigl(\sum_{Q\subset R}\lambda_Qw(Q)1_Q\Bigr)^{p'}d\sigma\le B^{p'}w(R).\tag{2.3}$$

Then for all $f,g\ge0$

$$\sum_{Q}\lambda_Q\int_Qf\ d\sigma\int_Qg\ dw\le C(p)(A+B)\Vert f\Vert_{L^p(\sigma)}\Vert g\Vert_{L^{p'}(w)} .$$

*Proof.* *Principal cubes.* Define $\mathcal F\subset\mathcal S$ as follows. The maximal cubes of $\mathcal S$ belong to $\mathcal F$. If $F\in\mathcal F$, then the maximal cubes among the $Q\in\mathcal S$ with $Q\subsetneq F$ and $\langle f\rangle^\sigma_Q > 2\langle f\rangle^\sigma_F$ belong to $\mathcal F$; they are called the children of $F$. There are no other cubes in $\mathcal F$. For $Q\in\mathcal S$ let $\pi_{\mathcal F}(Q)$ be the smallest cube of $\mathcal F$ which contains $Q$. Then

$$\langle f\rangle^\sigma_Q\le2\langle f\rangle^\sigma_{\pi_{\mathcal F}(Q)}\quad(Q\in\mathcal S),\qquad\sum_{F\in\mathcal F}(\langle f\rangle^\sigma_F)^p\sigma(F)\le C(p)\Vert f\Vert^p_{L^p(\sigma)} .\tag{2.4}$$

The first inequality holds because otherwise $Q$ would be contained in a child of $\pi_{\mathcal F}(Q)$. For the second one let $x$ be a point. The cubes $F\in\mathcal F$ with $x\in F$ form a chain, and $\langle f\rangle^\sigma_F$ is more than doubled in each step to the next smaller cube. So $\sum_{F\ni x}(\langle f\rangle^\sigma_F)^p\le(1-2^{-p})^{-1}Mf(x)^p$ with $Mf(x)=\max_{x\in Q\in\mathcal S}\langle f\rangle^\sigma_Q$. Integrate with respect to $\sigma$ and use Doob's inequality $\Vert Mf\Vert_{L^p(\sigma)}\le p'\Vert f\Vert_{L^p(\sigma)}$, which holds for every measure $\sigma$ (it follows from $t\sigma(Mf > t)\le\int_{\lbrace Mf > t\rbrace}f\ d\sigma$).

Let $\mathcal G$ and $\pi_{\mathcal G}$ be defined in the same way for $(g,w)$; then (2.4) holds with $(g,w,p')$.

*Splitting.* Let $Q\in\mathcal S$, $F=\pi_{\mathcal F}(Q)$, $G=\pi_{\mathcal G}(Q)$. Both cubes contain $Q$, so $G\subset F$ or $F\subsetneq G$. Consider the $Q$ with $G\subset F$. The cube $\pi_{\mathcal F}(G)$ belongs to $\mathcal F$ and contains $Q$, so it contains $F$, the smallest such cube; and $G\subset F$. Hence $\pi_{\mathcal F}(G)=F$. Put $\mathcal G(F)=\lbrace G\in\mathcal G:\pi_{\mathcal F}(G)=F\rbrace$ and $g_F=\max_{G\in\mathcal G(F)}\langle g\rangle^w_G1_G$. By (2.4) the sum over these $Q$ is at most

$$\sum_{F\in\mathcal F}\ \sum_{G\in\mathcal G(F)}\ \sum_{Q:\ \pi_{\mathcal F}(Q)=F,\ \pi_{\mathcal G}(Q)=G}\lambda_Q\cdot2\langle f\rangle^\sigma_F\sigma(Q)\cdot2\langle g\rangle^w_Gw(Q)\le4\sum_{F\in\mathcal F}\langle f\rangle^\sigma_F\int\Bigl(\sum_{Q\subset F}\lambda_Q\sigma(Q)1_Q\Bigr)g_F\ dw .$$

By Hölder's inequality and (2.2) for $R=F$, the last integral is at most $A\sigma(F)^{1/p}\bigl(\sum_{G\in\mathcal G(F)}(\langle g\rangle^w_G)^{p'}w(G)\bigr)^{1/p'}$. Every $G$ belongs to exactly one $\mathcal G(F)$. Hölder's inequality for the sum over $F$ and (2.4) for $f$ and for $g$ give the bound $C(p)A\Vert f\Vert_{L^p(\sigma)}\Vert g\Vert_{L^{p'}(w)}$. The sum over the $Q$ with $F\subsetneq G$ is estimated in the same way with the roles of $(f,\sigma,p)$ and $(g,w,p')$ exchanged, and (2.3) in place of (2.2). $\square$

## 3. The main estimate for sparse forms

**Proposition 8.** Let $1 < p < \infty$ and let $\mathcal S$ be a finite subset of a dyadic lattice with packing constant $\Lambda$. Let $\mu,\nu$ be measures with $\mu(Q)\nu(Q) > 0$ for $Q\in\mathcal S$, and let $h_k\ge0$, $k\in\mathbb Z$, be numbers such that

$$Q\in\mathcal S,\quad2^k\le\langle\mu\rangle_Q < 2^{k+1}\quad\Longrightarrow\quad\langle\nu\rangle_Q\le2^{-k(p-1)}h_k .\tag{3.1}$$

Then for all $f,g$

$$\mathcal B^{\mu,\nu}_{\mathcal S}(f,g)\le C(p,\Lambda)\Bigl[\Bigl(\sum_kh_k\Bigr)^{1/p}+\Bigl(\sum_kh_k^{1/(p-1)}\Bigr)^{1/p'}\Bigr]\Vert f\Vert_{L^p(\mu)}\Vert g\Vert_{L^{p'}(\nu)} .\tag{3.2}$$

*Proof.* **Step 0: notation and parameters.** Put $a_Q=\langle\mu\rangle_Q$, $b_Q=\langle\nu\rangle_Q$, $\mathcal S_k=\lbrace Q\in\mathcal S:2^k\le a_Q < 2^{k+1}\rbrace$, $\beta_k=2^{-k(p-1)}h_k$. So $b_Q\le\beta_k$ for $Q\in\mathcal S_k$.

Since $(p-1)^2 > 0$, we have $2-p < 1/p$. Fix $\gamma$ with $\max(0,2-p) < \gamma < 1/p$ and define $\kappa$ by

$$(p-1)(1-\kappa)=1-\gamma .\tag{3.3}$$

Then $\kappa > 0$ because $\gamma > 2-p$, and $\kappa < 1-\gamma$ because this is equivalent to $\gamma(p-1) < 1-\gamma$, that is, to $\gamma p < 1$. Fix $\eta$ with $\kappa < \eta < 1-\gamma$ and put $\tau=\kappa/\eta\in(0,1)$, $c=\min(\gamma,1-\gamma-\eta) > 0$. All these numbers are chosen as functions of $p$ only. (For $p=2$ one can take $\gamma=\kappa=c=\frac14$, $\eta=\tau=\frac12$.) In this proof $C=C(p,\Lambda)$.

**Step 1: one level inside a cube.** Let $Q\in\mathcal S_j$, $k\in\mathbb Z$ and $s_k(Q)=\sum_{Q'\in\mathcal S_k,\ Q'\subset Q}\nu(Q')$. Then

$$s_k(Q)\le C\beta_k^{1-\kappa}\ b_Q^{\kappa}\ \min(1,2^{j-k})^{1-\eta}\ |Q| .\tag{3.4}$$

Indeed, for $Q'\in\mathcal S_k$ we have $\nu(Q')=b_{Q'}|Q'|\le\beta_k^{1-\tau}b_{Q'}^\tau|Q'|$, and Lemma 4 for $\sigma=\nu$ gives the first bound $s_k(Q)\le C\beta_k^{1-\tau}b_Q^\tau|Q|$. On the other hand $\nu(Q')\le\beta_k|Q'|$, and Lemma 5(a) for $\sigma=\mu$, $t=2^k$ together with $\mu(Q)\le2^{j+1}|Q|$ gives the second bound $s_k(Q)\le C\beta_k\min(1,2^{j-k})|Q|$. Multiply the $\eta$-th power of the first bound by the $(1-\eta)$-th power of the second one, and note that $\tau\eta=\kappa$ and $(1-\tau)\eta+1-\eta=1-\kappa$.

**Step 2: the key estimate.** Put $H_j=\sum_{k\in\mathbb Z}2^{-c|j-k|}h_k^{1-\kappa}$. Then

$$\sum_{Q'\in\mathcal S,\ Q'\subset Q}a_{Q'}b_{Q'}|Q'|\le C\ 2^{j\gamma}\ b_Q^\kappa\ H_j\ |Q|\qquad(Q\in\mathcal S_j).\tag{3.5}$$

Indeed, the left side is at most $\sum_k2^{k+1}s_k(Q)$. By (3.3) $2^k\beta_k^{1-\kappa}=2^{k-k(p-1)(1-\kappa)}h_k^{1-\kappa}=2^{k\gamma}h_k^{1-\kappa}$. So by (3.4) the left side of (3.5) is at most

$$C|Q|b_Q^\kappa2^{j\gamma}\sum_k2^{(k-j)\gamma}\min(1,2^{j-k})^{1-\eta}h_k^{1-\kappa} .$$

For $k\le j$ the factor in front of $h_k^{1-\kappa}$ is $2^{-\gamma(j-k)}$, for $k > j$ it is $2^{-(1-\eta-\gamma)(k-j)}$. In both cases it is at most $2^{-c|j-k|}$.

We also need: for every $s > 0$

$$\sum_jH_j^s\le C(s,c)\sum_kh_k^{(1-\kappa)s} .\tag{3.6}$$

For $s\ge1$ this is Young's inequality $\ell^1\ast\ell^s\subset\ell^s$; for $s < 1$ it follows from $(\sum_kx_k)^s\le\sum_kx_k^s$.

**Step 3: the first testing condition.** We verify (2.2) for $\sigma=\mu$, $w=\nu$, $\lambda_Q=1/|Q|$, so that $\lambda_Q\sigma(Q)=a_Q$. Let $R\in\mathcal S$. By Lemma 6 (exponent $p$, measure $\nu$, family $\lbrace Q\in\mathcal S:Q\subset R\rbrace$)

$$\int\Bigl(\sum_{Q\subset R}a_Q1_Q\Bigr)^pd\nu\le C\sum_{Q\subset R}a_Q\nu(Q)\Bigl(\frac{1}{\nu(Q)}\sum_{Q'\subset Q}a_{Q'}\nu(Q')\Bigr)^{p-1} .$$

Here $a_{Q'}\nu(Q')=a_{Q'}b_{Q'}|Q'|$ and $\nu(Q)=b_Q|Q|$. By (3.5) the term with $Q\in\mathcal S_j$ is at most

$$C2^jb_Q|Q|\bigl(2^{j\gamma}b_Q^{\kappa-1}H_j\bigr)^{p-1}=C2^j|Q|\bigl(2^{j(p-1)}b_Q\bigr)^\gamma H_j^{p-1}\le C\mu(Q)h_j^\gamma H_j^{p-1} ;$$

we used $1-(1-\kappa)(p-1)=\gamma$, which is (3.3), then $b_Q\le2^{-j(p-1)}h_j$ and $2^j|Q|\le\mu(Q)$. By Lemma 5(b) for $\sigma=\mu$ the sum of $\mu(Q)$ over $Q\in\mathcal S_j$, $Q\subset R$ is at most $2\Lambda\mu(R)$. So (2.2) holds with $A^p=C\sum_jh_j^\gamma H_j^{p-1}$. Hölder's inequality with the exponents $1/\gamma$ and $1/(1-\gamma)$, the identity $\frac{p-1}{1-\gamma}=\frac{1}{1-\kappa}$ and (3.6) with $s=\frac{1}{1-\kappa}$ give

$$A^p\le C\Bigl(\sum_jh_j\Bigr)^\gamma\Bigl(\sum_jH_j^{1/(1-\kappa)}\Bigr)^{1-\gamma}\le C\sum_kh_k .\tag{3.7}$$

**Step 4: the second testing condition.** We verify (2.3); now $\lambda_Qw(Q)=b_Q$. By Lemma 6 (exponent $p'$, measure $\mu$)

$$\int\Bigl(\sum_{Q\subset R}b_Q1_Q\Bigr)^{p'}d\mu\le C\sum_{Q\subset R}b_Q\mu(Q)\Bigl(\frac{1}{\mu(Q)}\sum_{Q'\subset Q}b_{Q'}\mu(Q')\Bigr)^{p'-1} .$$

Here $b_{Q'}\mu(Q')=a_{Q'}b_{Q'}|Q'|$. For $Q\in\mathcal S_j$ we have $b_Q\mu(Q)=a_Q\nu(Q)\le2^{j+1}\nu(Q)$ and $\mu(Q)\ge2^j|Q|$. By (3.5) the term with $Q$ is at most

$$C2^j\nu(Q)\bigl(2^{-j(1-\gamma)}b_Q^\kappa H_j\bigr)^{p'-1}=C2^{j\kappa}\ \nu(Q)\ b_Q^{\kappa(p'-1)}H_j^{p'-1} ,$$

because $(1-\gamma)(p'-1)=(p-1)(1-\kappa)(p'-1)=1-\kappa$. To sum over $Q\in\mathcal S_j$, $Q\subset R$, divide these cubes according to $2^m\le b_Q < 2^{m+1}$, $m\in\mathbb Z$. Only $m$ with $2^m\le\beta_j$ occur, and for each $m$ the sum of $\nu(Q)$ is at most $2\Lambda\nu(R)$ by Lemma 5(b) for $\sigma=\nu$. Hence

$$\sum_{Q\in\mathcal S_j,\ Q\subset R}\nu(Q)b_Q^{\kappa(p'-1)}\le2\Lambda\nu(R)\sum_{m:\ 2^m\le\beta_j}2^{(m+1)\kappa(p'-1)}\le C\nu(R)\beta_j^{\kappa(p'-1)}=C\nu(R)2^{-j\kappa}h_j^{\kappa(p'-1)} .$$

So (2.3) holds with $B^{p'}=C\sum_jh_j^{\kappa r}H_j^r$, where $r=p'-1=1/(p-1)$. Hölder's inequality with the exponents $1/\kappa$, $1/(1-\kappa)$ and (3.6) with $s=\frac{r}{1-\kappa}$ (which may be smaller than 1) give

$$B^{p'}\le C\Bigl(\sum_jh_j^r\Bigr)^\kappa\Bigl(\sum_jH_j^{r/(1-\kappa)}\Bigr)^{1-\kappa}\le C\sum_kh_k^{1/(p-1)} .\tag{3.8}$$

**Step 5.** Since $\sum_Q\lambda_Q\int_Q|f|d\mu\int_Q|g|d\nu=\mathcal B^{\mu,\nu}_{\mathcal S}(f,g)$ for $\lambda_Q=1/|Q|$, Lemma 7 with (3.7) and (3.8) gives (3.2). $\square$

**Dual form.** $\mathcal B^{\mu,\nu}_{\mathcal S}(f,g)=\mathcal B^{\nu,\mu}_{\mathcal S}(g,f)$. So Proposition 8 for $(\nu,\mu,p')$ in place of $(\mu,\nu,p)$ says: if $h'_m\ge0$ and

$$Q\in\mathcal S,\quad2^m\le\langle\nu\rangle_Q < 2^{m+1}\quad\Longrightarrow\quad\langle\mu\rangle_Q\le2^{-m(p'-1)}h'_m ,\tag{3.9}$$

then, because $1/(p'-1)=p-1$,

$$\mathcal B^{\mu,\nu}_{\mathcal S}(f,g)\le C(p,\Lambda)\Bigl[\Bigl(\sum_mh'_m\Bigr)^{1/p'}+\Bigl(\sum_m(h'_m)^{p-1}\Bigr)^{1/p}\Bigr]\Vert f\Vert_{L^p(\mu)}\Vert g\Vert_{L^{p'}(\nu)} .\tag{3.10}$$

## 4. Proof of Statement 1

**Reduction to one case.** In (a) $p=p'=2$. So all hypotheses of Statement 1 are of one of the following two forms:

$$(\alpha)\quad p\le2,\ \sup_Q\langle\mu\rangle_Q^{p-1}\langle\nu\rangle_Q\psi(\langle\mu\rangle_Q) < \infty ;\qquad(\beta)\quad p'\le2,\ \sup_Q\langle\nu\rangle_Q^{p'-1}\langle\mu\rangle_Q\psi(\langle\nu\rangle_Q) < \infty .$$

$(\beta)$ is $(\alpha)$ for $(\nu,\mu,p')$ in place of $(\mu,\nu,p)$. By Proposition 3 we only have to prove (1.3), and (1.3) is invariant under this exchange, because $\mathcal B^{\mu_\varepsilon,\nu_\varepsilon}_{\mathcal S}(F,G)=\mathcal B^{\nu_\varepsilon,\mu_\varepsilon}_{\mathcal S}(G,F)$. So we assume $(\alpha)$ and denote the supremum by $C_0$.

**The levels for $(\mu,\nu)$.** Let $g_l=1/\psi(2^l)+1/\psi(2^{l+1})$, $l\in\mathbb Z$, so $\sum_lg_l=2\sum_l1/\psi(2^l) < \infty$. The interval $[2^l,2^{l+1}]$ is contained in $(0,1]$ or in $[1,\infty)$, and $\psi$ is monotone there. Hence $1/\psi\le g_l$ on $[2^l,2^{l+1}]$. So for every cube $P$ with $\mu(P)\nu(P) > 0$

$$2^l\le\langle\mu\rangle_P < 2^{l+1}\quad\Longrightarrow\quad\langle\nu\rangle_P\le C_0\ 2^{-l(p-1)}g_l .\tag{4.1}$$

**The levels for $(\mu_\varepsilon,\nu_\varepsilon)$.** Let $\varepsilon > 0$ and let $Q$ be a cube with $\mu_\varepsilon(Q)\nu_\varepsilon(Q) > 0$, $2^k\le\langle\mu_\varepsilon\rangle_Q < 2^{k+1}$. Let $\widetilde Q$ be the cube from Lemma 2(a). Then $\mu(\widetilde Q)\nu(\widetilde Q) > 0$. Let $2^l\le\langle\mu\rangle_{\widetilde Q} < 2^{l+1}$. From $2^k\le3^n\langle\mu\rangle_{\widetilde Q} < 2^{2n+l+1}$ we get $l\ge k-2n$. By Lemma 2(a) and (4.1)

$$\langle\nu_\varepsilon\rangle_Q\le3^n\langle\nu\rangle_{\widetilde Q}\le3^nC_02^{-l(p-1)}g_l\le2^{-k(p-1)}h_k,\qquad h_k:=3^nC_0\sum_{l\ge k-2n}2^{-(l-k)(p-1)}g_l .\tag{4.2}$$

The numbers $h_k$ do not depend on $\varepsilon$ and $Q$, and

$$\sum_kh_k=3^nC_0\Bigl(\sum_{i\ge-2n}2^{-i(p-1)}\Bigr)\sum_lg_l < \infty .$$

Since $p\le2$, we have $1/(p-1)\ge1$ and $\sum_kh_k^{1/(p-1)}\le(\sum_kh_k)^{1/(p-1)} < \infty$.

**Conclusion.** Let $\mathcal S$ be a finite subset of a dyadic lattice with packing constant $\Lambda_n$. The cubes with $\mu_\varepsilon(Q)\nu_\varepsilon(Q)=0$ contribute $0$ to $\mathcal B^{\mu_\varepsilon,\nu_\varepsilon}_{\mathcal S}$ and can be removed. By (4.2) the pair $(\mu_\varepsilon,\nu_\varepsilon)$ satisfies (3.1) with the numbers $h_k$. Proposition 8 gives (1.3) with a number $N$ which does not depend on $\varepsilon$ and $\mathcal S$. By Proposition 3, $T_\mu$ is bounded from $L^p(\mu)$ to $L^p(\nu)$ for every Calderón–Zygmund operator $T$. $\blacksquare$

*Remark (homogeneity).* The numbers $h_k$ are proportional to $C_0$ and $(p-1)p'=p$. So the proof gives $\Vert T_{\mu,\delta}\Vert_{L^p(\mu)\to L^p(\nu)}\le C(T,n,p,\psi)\ C_0^{1/p}$, which is the correct power.

## 5. Proof of Statement 2

### 5.1. (i) ⇒ (ii)

Assume (i) and let $C_0=\sup_Q\langle\mu\rangle_Q^{p-1}\langle\nu\rangle_Q\theta(\max\lbrace\langle\mu\rangle_Q,\langle\nu\rangle_Q\rbrace) < \infty$. Put $L=4^n=2^{2n}$.

**The averaged pair satisfies the same type of condition.** Let $\varepsilon > 0$, let $Q$ be a cube with $\mu_\varepsilon(Q)\nu_\varepsilon(Q) > 0$ and put $a=\langle\mu_\varepsilon\rangle_Q$, $b=\langle\nu_\varepsilon\rangle_Q$. By Lemma 2(a) $\langle\mu\rangle_{\widetilde Q}\ge a/L$ and $\langle\nu\rangle_{\widetilde Q}\ge b/L$ with the same cube $\widetilde Q$. The function $(s,t)\mapsto s^{p-1}t\ \theta(\max(s,t))$ is nondecreasing in both variables. So the hypothesis for $\widetilde Q$ gives

$$a^{p-1}b\ \theta(\max(a,b)/L)\le C_1:=L^pC_0 .\tag{5.1}$$

**The sum over the levels.** For $k\ge2n$ let $\Theta_k=\theta(2^{k-2n})$. Since $\theta$ is nondecreasing and $\theta\ge1$, (i) gives

$$\sum_{k\ge2n}\Theta_k^{-1/q}=\sum_{i\ge0}\theta(2^i)^{-1/q}\le1+\frac{1}{\log2}\sum_{i\ge1}\int_{2^{i-1}}^{2^i}\frac{dt}{t\theta(t)^{1/q}}=1+\frac{1}{\log2}\int_1^\infty\frac{dt}{t\theta(t)^{1/q}} < \infty .\tag{5.2}$$

Moreover $1/q=\min(1,\frac{1}{p-1})$ and $\Theta_k\ge1$, so

$$\sum_{k\ge2n}\Theta_k^{-1} < \infty\qquad\text{and}\qquad\sum_{k\ge2n}\Theta_k^{-1/(p-1)} < \infty .\tag{5.3}$$

**Splitting the sparse family.** Let $\mathcal S$ be a finite subset of a dyadic lattice with packing constant $\Lambda_n$. We remove the cubes with $\mu_\varepsilon(Q)\nu_\varepsilon(Q)=0$. Write $a_Q=\langle\mu_\varepsilon\rangle_Q$, $b_Q=\langle\nu_\varepsilon\rangle_Q$ and

$$\mathcal S''=\lbrace Q\in\mathcal S:a_Q < L\le b_Q\rbrace,\qquad\mathcal S'=\mathcal S\setminus\mathcal S'' .$$

*The family $\mathcal S'$.* Let $Q\in\mathcal S'$, $2^k\le a_Q < 2^{k+1}$. If $k\ge2n$, then $\theta(\max(a_Q,b_Q)/L)\ge\theta(2^k/L)=\Theta_k$, and (5.1) gives $b_Q\le C_1a_Q^{-(p-1)}\Theta_k^{-1}\le2^{-k(p-1)}C_1\Theta_k^{-1}$. If $k < 2n$, then $a_Q < L$, hence $b_Q < L$, because $Q\notin\mathcal S''$. So $\mathcal S'$ and the pair $(\mu_\varepsilon,\nu_\varepsilon)$ satisfy (3.1) with

$$h_k=C_1\Theta_k^{-1}\quad(k\ge2n),\qquad h_k=L2^{k(p-1)}\quad(k < 2n).$$

By (5.3) and because of the geometric decay for $k\to-\infty$, $\sum_kh_k < \infty$ and $\sum_kh_k^{1/(p-1)} < \infty$. Proposition 8 bounds $\mathcal B^{\mu_\varepsilon,\nu_\varepsilon}_{\mathcal S'}$.

*The family $\mathcal S''$.* Let $Q\in\mathcal S''$, $2^m\le b_Q < 2^{m+1}$. Then $m\ge2n$, $\theta(\max(a_Q,b_Q)/L)\ge\Theta_m$, and (5.1) gives $a_Q^{p-1}\le C_1b_Q^{-1}\Theta_m^{-1}\le C_12^{-m}\Theta_m^{-1}$. Raise this to the power $p'-1=\frac1{p-1}$: (3.9) holds with

$$h'_m=(C_1\Theta_m^{-1})^{1/(p-1)}\quad(m\ge2n),\qquad h'_m=0\quad(m < 2n).$$

By (5.3) $\sum_mh'_m < \infty$ and $\sum_m(h'_m)^{p-1}=\sum_{m\ge2n}C_1\Theta_m^{-1} < \infty$. The dual form (3.10) bounds $\mathcal B^{\mu_\varepsilon,\nu_\varepsilon}_{\mathcal S''}$.

The numbers $h_k$, $h'_m$ do not depend on $\varepsilon$ and $\mathcal S$. Since $\mathcal B_{\mathcal S}=\mathcal B_{\mathcal S'}+\mathcal B_{\mathcal S''}$, (1.3) holds with $N$ independent of $\varepsilon$ and $\mathcal S$, and Proposition 3 gives (ii). $\blacksquare$

*Where $q$ comes from.* In both families the two testing conditions of Lemma 7 need the two sums in (5.3), one each. Both converge if and only if $\sum_k\Theta_k^{-1/q} < \infty$. The examples in 5.2 show that both sums are really necessary.

### 5.2. (ii) ⇒ (i)

We assume that (i) fails and construct $\mu,\nu$ which satisfy the condition in (ii), and an operator $T$ for which $T_\mu$ is not bounded.

**The operator.** Let $T$ be the first Riesz transform, with the kernel $K(x,y)=\frac{x_1-y_1}{|x-y|^{n+1}}$ (for $n=1$ this is $\frac{1}{x-y}$, the Hilbert transform up to a constant). $T$ is bounded on $L^2(dx)$, $|K(x,y)|\le|x-y|^{-n}$ and $|\nabla K|\le C(n)|x-y|^{-n-1}$. So $T$ is a Calderón–Zygmund operator with $\omega(t)=C(n)t$. Let $V=\lbrace x\in\mathbb R^n:0 < |x|_\infty < 1,\ |x_1|=|x|_\infty\rbrace$. Since $|x|\le\sqrt n|x|_\infty$,

$$|K(x,0)|=|K(0,x)|=\frac{|x_1|}{|x|^{n+1}}\ge n^{-(n+1)/2}|x|_\infty^{-n}\qquad(x\in V).\tag{5.4}$$

Since $|\lbrace|x|_\infty < r\rbrace|=(2r)^n$ and the $n$ sets $\lbrace|x_i|=|x|_\infty\rbrace$ have equal shares and overlap in null sets, for every Borel function $\varphi\ge0$ on $(0,1)$

$$\int_V\varphi(|x|_\infty)dx=2^n\int_0^1\varphi(r)r^{n-1}dr .\tag{5.5}$$

**Two facts about cubes.** Let $Q$ be a cube with $0\in Q$ and $\ell=\ell(Q)$. Since $Q$ is half-open, $|x|_\infty < \ell$ for all $x\in Q$. And $\langle\delta_0\rangle_Q=\ell^{-n}$, where $\delta_0$ is the unit mass at $0$. If $0\notin Q$, then $\delta_0(Q)=0$.

**Example 1: $\int_1^\infty\frac{dt}{t\theta(t)}=\infty$.** Let $\mu=\delta_0$ and

$$d\nu=1_{\lbrace0 < |x|_\infty < 1\rbrace}\ \frac{|x|_\infty^{n(p-1)}}{\theta(|x|_\infty^{-n})}\ dx .$$

The density is at most 1, so $\nu$ is a finite measure. *The condition in (ii):* only the cubes $Q\ni0$ have to be considered. If $\ell\le1$, then for $x\in Q$ the density at $x$ is at most $\ell^{n(p-1)}/\theta(\ell^{-n})$, because $|x|_\infty < \ell$ and $\theta$ is nondecreasing. So $\langle\nu\rangle_Q\le\ell^{n(p-1)}/\theta(\ell^{-n})\le1\le\ell^{-n}=\langle\mu\rangle_Q$ and

$$\langle\mu\rangle_Q^{p-1}\langle\nu\rangle_Q\ \theta(\max\lbrace\langle\mu\rangle_Q,\langle\nu\rangle_Q\rbrace)\le\ell^{-n(p-1)}\cdot\frac{\ell^{n(p-1)}}{\theta(\ell^{-n})}\cdot\theta(\ell^{-n})=1 .$$

If $\ell > 1$, then $\langle\mu\rangle_Q < 1$, $\langle\nu\rangle_Q\le1$ and the left side is at most $\theta(1)$. So the supremum over all cubes is at most $\theta(1)$.

*$T_\mu$ is not bounded:* for $f=1$ we have $\Vert f\Vert_{L^p(\mu)}=1$ and $T_{\mu,\delta}f(x)=K(x,0)\chi(|x|/\delta)$. Since $\chi(|x|/\delta)\ge1_{\lbrace|x|\ge2\delta\rbrace}$, which increases to $1$ for $x\ne0$ as $\delta$ decreases to $0$, monotone convergence, (5.4), (5.5) and the substitution $t=r^{-n}$ give

$$\liminf_{\delta\to0}\Vert T_{\mu,\delta}f\Vert^p_{L^p(\nu)}\ge\int_V|K(x,0)|^pd\nu\ge n^{-\frac{p(n+1)}{2}}2^n\int_0^1\frac{r^{-np+n(p-1)+n-1}}{\theta(r^{-n})}dr=n^{-\frac{p(n+1)}{2}}\frac{2^n}{n}\int_1^\infty\frac{dt}{t\theta(t)}=\infty .$$

**Example 2: $\int_1^\infty\frac{dt}{t\theta(t)^{1/(p-1)}}=\infty$.** Let $\nu=\delta_0$ and

$$d\mu=1_{\lbrace0 < |x|_\infty < 1\rbrace}\Bigl(\frac{|x|_\infty^{n}}{\theta(|x|_\infty^{-n})}\Bigr)^{\frac{1}{p-1}}dx .$$

Again the density is at most 1. Let $0\in Q$. If $\ell\le1$, then $\langle\mu\rangle_Q\le(\ell^n/\theta(\ell^{-n}))^{1/(p-1)}\le1\le\ell^{-n}=\langle\nu\rangle_Q$, and the quantity in (ii) is at most $\frac{\ell^n}{\theta(\ell^{-n})}\cdot\ell^{-n}\cdot\theta(\ell^{-n})=1$. If $\ell > 1$, both averages are at most $1$ and the quantity is at most $\theta(1)$.

Here $T_{\mu,\delta}f(0)=\int K(0,y)\chi(|y|/\delta)f(y)d\mu(y)$, and the norm of $T_{\mu,\delta}$ from $L^p(\mu)$ to $L^p(\delta_0)$ is the norm of this linear functional, that is, $\Vert K(0,\cdot)\chi(|\cdot|/\delta)\Vert_{L^{p'}(\mu)}$. Since $-np'+\frac{n}{p-1}=-n$, as before

$$\liminf_{\delta\to0}\Vert T_{\mu,\delta}\Vert^{p'}\ge\int_V|K(0,y)|^{p'}d\mu(y)\ge n^{-\frac{p'(n+1)}{2}}2^n\int_0^1\frac{r^{-n+n-1}dr}{\theta(r^{-n})^{1/(p-1)}}=n^{-\frac{p'(n+1)}{2}}\frac{2^n}{n}\int_1^\infty\frac{dt}{t\theta(t)^{1/(p-1)}}=\infty .$$

**Conclusion.** Both examples work for every $p\in(1,\infty)$. If (i) fails and $p\le2$, then $q=1$ and Example 1 applies. If (i) fails and $p > 2$, then $q=p-1$ and Example 2 applies. So (ii) fails whenever (i) fails. $\blacksquare$

## 6. Proof of Statement 3

Since $\theta$ is nondecreasing, for all $s,t > 0$

$$\Phi(s)\Phi(t)=st\ \theta(s)\theta(t)=st\ \theta(\max(s,t))\ \theta(\min(s,t)) .\tag{6.1}$$

Moreover $\int_1^\infty\frac{dt}{\Phi(t)}=\int_1^\infty\frac{dt}{t\theta(t)}$. So (i) of Statement 3 is (i) of Statement 2 for $p=2$, $q=1$.

**(i) ⇒ (ii).** Let $\sup_Q\Phi(\langle\mu\rangle_Q)\Phi(\langle\nu\rangle_Q) < \infty$. By (6.1) and $\theta\ge1$ also $\sup_Q\langle\mu\rangle_Q\langle\nu\rangle_Q\theta(\max\lbrace\langle\mu\rangle_Q,\langle\nu\rangle_Q\rbrace) < \infty$. Statement 2 with $p=2$ gives the boundedness of $T_\mu$ from $L^2(\mu)$ to $L^2(\nu)$ for all Calderón–Zygmund operators $T$.

**(ii) ⇒ (i).** Suppose that $\int_1^\infty\frac{dt}{t\theta(t)}=\infty$. Let $\mu=\delta_0$, $\nu$ and $T$ be as in Example 1 of 5.2 with $p=2$. Let $Q$ be a cube with $0\in Q$. All averages of $\nu$ are at most 1, so $\theta(\langle\nu\rangle_Q)\le\theta(1)$. If $\ell(Q)\le1$, then $\max\lbrace\langle\mu\rangle_Q,\langle\nu\rangle_Q\rbrace=\langle\mu\rangle_Q$, and it was shown in Example 1 that $\langle\mu\rangle_Q\langle\nu\rangle_Q\theta(\langle\mu\rangle_Q)\le1$; hence $\Phi(\langle\mu\rangle_Q)\Phi(\langle\nu\rangle_Q)\le\theta(1)$. If $\ell(Q) > 1$, both averages are at most 1 and the product is at most $\theta(1)^2$. So the condition in (ii) holds for this pair, but $T_\mu$ is not bounded from $L^2(\mu)$ to $L^2(\nu)$. $\blacksquare$

*Remark.* For $p=2$ the conditions $\sup_Q\Phi(\langle\mu\rangle_Q)\Phi(\langle\nu\rangle_Q) < \infty$ and $\sup_Q\langle\mu\rangle_Q\langle\nu\rangle_Q\theta(\max\lbrace\langle\mu\rangle_Q,\langle\nu\rangle_Q\rbrace) < \infty$ are equivalent: if the second supremum is $C_0$, then $\langle\mu\rangle_Q\langle\nu\rangle_Q\le C_0$, the smaller average is at most $\sqrt{C_0}$, and by (6.1) the first supremum is at most $\theta(\sqrt{C_0})C_0$.

## 7. Complements

### 7.1. All functions in $L^p(\mu)$

Under the hypotheses of Statement 1, or under those of Statement 2(ii) together with 2(i), *the integral $T_{\mu,\delta}f(x)$ converges absolutely for every $f\in L^p(\mu)$, $\delta > 0$ and $x\in\mathbb R^n$ (if $\nu\ne0$), and $\Vert T_{\mu,\delta}f\Vert_{L^p(\nu)}\le72^n\Lambda_nC_TN\Vert f\Vert_{L^p(\mu)}$.* (Statement 3 was reduced to Statement 2.)

*Proof.* The arguments of Sections 4 and 5 with $\widetilde Q=Q$ apply to the pair $(\mu,\nu)$ itself: (4.1) is (3.1) with $h_l=C_0g_l$, and (5.1) holds for $a=\langle\mu\rangle_Q$, $b=\langle\nu\rangle_Q$ by monotonicity. So there is $N_0 < \infty$ with

$$\mathcal B^{\mu,\nu}_{\mathcal S}(f,g)\le N_0\Vert f\Vert_{L^p(\mu)}\Vert g\Vert_{L^{p'}(\nu)}\tag{7.1}$$

for all finite subsets $\mathcal S$ of dyadic lattices with packing constant $\Lambda_n$. Let $P_0$ be a cube with $x\in P_0$, $\nu(P_0) > 0$, and let $P_i$ be the cube with the same centre and $\ell(P_i)=2^i\ell(P_0)$. If $y\in P_{i+1}\setminus P_i$, $i\ge1$, then $|x-y|\ge\frac12(2^i-1)\ell(P_0)\ge\frac18\ell(P_{i+1})$. By Lemma 1(a), with a constant $C$ depending on $\delta$, $P_0$, $n$, $C_K$,

$$\int|K_\delta(x,y)||f(y)|d\mu(y)\le C\sum_{i\ge1}\langle|f|\mu\rangle_{P_i}\le6^nC\sum_{i\ge1}\langle|f|\mu\rangle_{P_i^\ast},$$

with $P_i^\ast$ from 0.4. Those of the cubes $P_i^\ast$ which belong to a fixed lattice contain $P_0$. So they are nested, and every finite set of them has packing constant $2\le\Lambda_n$. A cube $P^\ast$ is equal to $P_i^\ast$ for at most three $i$, because $\ell(P^\ast)/6 < 2^i\ell(P_0)\le\ell(P^\ast)$. Apply (7.1) with $g=1_{P_0}$: for every finite set $\mathcal S$ of such cubes in one lattice

$$\nu(P_0)\sum_{P^\ast\in\mathcal S}\langle|f|\mu\rangle_{P^\ast}=\sum_{P^\ast\in\mathcal S}\langle|f|\mu\rangle_{P^\ast}\langle1_{P_0}\nu\rangle_{P^\ast}|P^\ast|\le N_0\Vert f\Vert_{L^p(\mu)}\nu(P_0)^{1/p'} .$$

There are $2^n$ lattices, so the integral converges absolutely. Let $f_j=f1_{\lbrace|f|\le j,\ |y|\le j\rbrace}$. By dominated convergence $T_{\mu,\delta}f_j\to T_{\mu,\delta}f$ at every point. Proposition 3 for $f_j$ and Fatou's lemma give the bound. $\square$

### 7.2. Where the delicate points are treated

1. *From functions to singular measures; uniformity in $\delta$.* Lemma 1 gives constants independent of $\delta$ and a kernel $K_\delta$ which is continuous on $\mathbb R^{2n}$. So the limit in Lemma 2(c) exists for arbitrary measures. The sparse family in (1.4) depends on $f,\delta,\varepsilon$, but (1.3) holds with one $N$ for all families. No theorem on separated supports is needed.
2. *Common atoms.* The hypotheses exclude them: if $\mu(\lbrace x_0\rbrace)\nu(\lbrace x_0\rbrace) > 0$, then $\langle\mu\rangle_Q^{p-1}\langle\nu\rangle_Q\ge\mu(\lbrace x_0\rbrace)^{p-1}\nu(\lbrace x_0\rbrace)|Q|^{-p}\to\infty$ for $Q\ni x_0$, $\ell(Q)\to0$, while $\psi,\theta\ge1$. The proof does not use this, because $K_\delta=0$ near the diagonal and $\mu_\varepsilon,\nu_\varepsilon$ have no atoms.
3. *Sum over the levels when only one average is bumped.* This is (3.4)–(3.6). The levels of the other measure enter only in Step 4, where they form a geometric series.
4. *The converse for every $p$ and for all cubes.* Section 5.2: one measure is $\delta_0$, the other one has a density bounded by 1 and bounded support.
5. *The exponent $q$.* The two testing conditions need $\sum_k\Theta_k^{-1}$ and $\sum_k\Theta_k^{-1/(p-1)}$, see (5.3). Examples 1 and 2 show that each of the two sums is necessary.

### 7.3. What the proof gives beyond the statements

These remarks are not needed for the verdicts.

(a) *One-sided bumps for all $p$.* Let $\psi$ be as in Statement 1, but with $\sum_k\psi(2^k)^{-1/q} < \infty$. *If $\sup_Q\langle\mu\rangle_Q^{p-1}\langle\nu\rangle_Q\psi(\langle\mu\rangle_Q) < \infty$ or $\sup_Q\langle\mu\rangle_Q^{p-1}\langle\nu\rangle_Q\psi(\langle\nu\rangle_Q) < \infty$, then $T_\mu$ is bounded from $L^p(\mu)$ to $L^p(\nu)$ for every Calderón–Zygmund operator $T$, for every $1 < p < \infty$.* For the first condition use the numbers $h_k$ from (4.2). Since $1/q\le1$, $h_k^{1/q}\le(3^nC_0)^{1/q}\sum_{l\ge k-2n}2^{-(l-k)(p-1)/q}g_l^{1/q}$, so $\sum_kh_k^{1/q} < \infty$. Hence $h$ is bounded, and both sums in (3.2) converge because $1\ge1/q$ and $\frac1{p-1}\ge1/q$. The second condition is the first one for $(\nu,\mu,p')$ and $\psi^{p'-1}$, and $\frac{p'-1}{\max(1,p'-1)}=\min(1,\frac{1}{p-1})=\frac1q$.

(b) *The restrictions on $p$ in Statement 1(b) cannot be omitted.* For $p > 2$ the first condition in 1(b) with $\sum_k1/\psi(2^k) < \infty$ is not sufficient. Let $1 < s\le p-1$, $\psi(t)=(1+|\log t|)^s$, $\nu=\delta_0$ and $d\mu=1_{\lbrace0 < |x|_\infty < 1\rbrace}\rho(|x|_\infty)dx$ with $\rho(r)=r^{\frac{n}{p-1}}(1+\log\frac1r)^{-\frac{s}{p-1}}$. The function $\rho$ is increasing on $(0,1]$ and $\rho(1)=1$. The function $G(a)=a^{p-1}(1+\log\frac1a)^s$ is nondecreasing on $(0,1]$ because $s\le p-1$. For $0\in Q$ and $\ell=\ell(Q)\le1$ we have $\langle\mu\rangle_Q\le\rho(\ell)$ and, since $\log\frac{1}{\rho(\ell)}\le\frac{n+s}{p-1}\log\frac1\ell$,

$$\langle\mu\rangle_Q^{p-1}\psi(\langle\mu\rangle_Q)=G(\langle\mu\rangle_Q)\le G(\rho(\ell))\le C\ell^n,\qquad\langle\mu\rangle_Q^{p-1}\langle\nu\rangle_Q\psi(\langle\mu\rangle_Q)\le C .$$

For $\ell > 1$ the last quantity is at most $G(1)=1$. But as in Example 2

$$\liminf_{\delta\to0}\Vert T_{\mu,\delta}\Vert^{p'}\ge c\int_0^1r^{-np'}\rho(r)r^{n-1}dr=c\int_0^1\frac{dr}{r(1+\log\frac1r)^{s/(p-1)}}=\infty .$$

By duality the second condition in 1(b) is not sufficient for $p < 2$.

(c) *One operator is enough.* In Statement 2 (and 3) condition (i) already follows if (ii) holds for the first Riesz transform and for the pairs in which one measure is $\delta_0$ and the other one has a bounded density with bounded support.

(d) *Numerical test (not a part of the proof).* The constant $C$ in (3.5) which comes out of Steps 1 and 2 is $2\bigl(\frac{\Lambda}{1-\tau}\bigr)^\eta(2\Lambda)^{1-\eta}$. With this constant and with $h_k=\max_{Q\in\mathcal S_k}2^{k(p-1)}b_Q$, (3.5) was tested on 4000 random sparse families of dyadic intervals (about 15 generations) with random pairs of measures, for $p=1.2,\ 1.5,\ 2,\ 2.7,\ 4$. The quotient of the left side and the right side was always less than $0.34$.

## References

- [COV] C. Cascante, J. M. Ortega, I. E. Verbitsky, *Nonlinear potentials and two weight trace inequalities for general dyadic and radial kernels*, Indiana Univ. Math. J. 53 (2004), 845–882.
- [HRT] T. P. Hytönen, L. Roncal, O. Tapiola, *Quantitative weighted estimates for rough homogeneous singular integrals*, Israel J. Math. 218 (2017), 133–164; arXiv:1510.05789.
- [Hy] T. P. Hytönen, *The A₂ theorem: remarks and complements*, Contemp. Math. 612 (2014), 91–106; arXiv:1212.3840.
- [La] M. T. Lacey, *An elementary proof of the A₂ bound*, Israel J. Math. 217 (2017), 181–195; arXiv:1501.05818.
- [Le] A. K. Lerner, *On pointwise estimates involving sparse operators*, New York J. Math. 22 (2016), 341–349; arXiv:1512.07247.
- [LSU] M. T. Lacey, E. T. Sawyer, I. Uriarte-Tuero, *Two weight inequalities for discrete positive operators*, arXiv:0911.3437.
- [NTV] F. Nazarov, S. Treil, A. Volberg, *The Bellman functions and two-weight inequalities for Haar multipliers*, J. Amer. Math. Soc. 12 (1999), 909–928.
- [Tr] S. Treil, *A remark on two weight estimates for positive dyadic operators*, in: Operator-Related Function Theory and Time-Frequency Analysis, Abel Symposia 9, Springer, 2015, 185–195; arXiv:1201.1455.

Only [Le, Theorem 3.1] is used in the proofs. The other papers are listed for orientation.
