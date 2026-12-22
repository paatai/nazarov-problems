Curated by Paata Ivanisvili

# Constructor A: the sharp constant in the $L^p$ Poincaré inequality on the Hamming cube is $1$ for $4/3\le p\le2$, in all dimensions

Problem ids: **N207** (constants $c_p$, $T_p$) and **N205** ($\kappa_p=c_p^{1/p}$).
Times (PT, Monday 21 December 2026): triage started 12:49, target chosen 12:58, first complete version (range $1.9991\le p\le2$) 13:06, quartic certificate
found 13:38 and verified in exact arithmetic 13:40, final version 13:55.

**STATUS: PROVED** (unaudited). The proof of the main theorem is elementary except for one finite computation in exact rational arithmetic (about one second;
two differently organised scripts, `code_A/verify_quartic_certificate.py` and `code_A/verify_symbolic.py`). A second, purely human proof covers $1.9991\le p\le2$ (Part II).

What is proved: for every $p\in[\frac43,2]$, every $n\ge1$ and every $f:\{-1,1\}^n\to\mathbb R$,
$$\mathbb E|f|^p-|\mathbb Ef|^p\le\mathbb E|\nabla f|^p,\qquad |\nabla f|^2=\sum_j\Bigl(\tfrac{f(x)-f(S_jx)}2\Bigr)^2 ,$$
and for $p<2$ equality holds only for constants and for multiples of a single coordinate. Hence $c_p=T_p=\kappa_p=1$ exactly for all $p\in[\frac43,2]$: the first exact
values for $1<p<2$ (at $p=1$ the value $\sqrt{2/\pi}$ is claimed in unrefereed 2026 preprints), and the value of $\kappa_p$ in N205 on $[\frac43,2]$. In particular both forms of the question of N205 near $p=2$ have the answer *no*:
$\kappa_p=1\ne s_{p'}$ and $(1-\kappa_p)/(1-s_{p'})=0$. This contains the lemma (K5) that was missing in `targets/poincare-cube-lp/` (Problem "prob:main" of
`paper/poincare-cube-lp/main.tex`).
Not claimed: anything for $1<p<\frac43$ (there $c_p<1$ on $[1,1.1122]$ is already known; the numerical crossover is $p_*\approx1.1156$); optimality of $\frac43$; complex-valued $f$ outside $[1.9991,2]$.

## 0. The idea
*Duality.* If $\mathbb E|\nabla\Delta^{-1}(g-\mathbb Eg)|^q+|\mathbb Eg|^q\le\mathbb E|g|^q$ for all $g$, then the Poincaré inequality holds with constant $1$ for $p=q/(q-1)$. *Interpolation.* The dual inequality is
trivial for $q=2$, and an exact real interpolation argument gives $2<q<4$ from $q=2$ and $q=4$. *The case $q=4$.* The quartic form $F(g)=\mathbb Eg^4-(\mathbb Eg)^4-\mathbb E|\nabla\Delta^{-1}(g-\mathbb Eg)|^4$ satisfies
$-\frac14\frac d{dt}F(P_tg)+4F(P_tg)\ge0$ along the heat semigroup $P_t$, because this expression is a sum of squares of *local* quadratic expressions with coefficients that do not depend on the dimension (ten explicit positive definite matrices of size at most $4$). Hence
$e^{-16t}F(P_tg)$ decreases to $0$ and $F(g)\ge0$.

## 1. Claim ledger
| id | claim | tag |
|---|---|---|
| Q | $\lvert\mathbb Eg\rvert^4+\mathbb E\lvert\nabla\Delta^{-1}(g-\mathbb Eg)\rvert^4\le\mathbb Eg^4$ for all real $g$, all $n$; equality iff $g$ is constant or $g=cx_j$ | [proved] §3, with an exact finite computation |
| A | $\lvert\mathbb Eg\rvert^q+\mathbb E\lvert\nabla\Delta^{-1}(g-\mathbb Eg)\rvert^q\le\mathbb E\lvert g\rvert^q$ for all $q\in[2,4]$, real $g$, all $n$ | [proved] §4 |
| B | $\mathbb E\lvert f\rvert^p-\lvert\mathbb Ef\rvert^p\le\mathbb E\lvert\nabla f\rvert^p$ for all $p\in[\frac43,2]$, real $f$, all $n$; equality cases | [proved] §5 |
| C | $c_p=T_p=\kappa_p=1$ for $\frac43\le p\le2$ | [proved] §5 |
| D | N205 near $p=2$: $\kappa_p\ne s_{p'}$, $(1-\kappa_p)/(1-s_{p'})=0$ | [proved], using $s_{p'}<1$ for $p<2$ (§6) |
| E | the Gaussian inequality with constant $1$ for $\frac43\le p\le2$ in every dimension | [proved] §6 |
| E' | $T_p\le R_p(f_*)<1$ for $1\le p\le1.1122$ | [proved] given the verified Theorem C(a) of `paper/poincare-cube-lp` (its $f_*$ is odd) |
| H | Part II: $\mathbb E(\lvert\mathbb Eg\rvert^2+\lvert\nabla\Delta^{-1}(g-\mathbb Eg)\rvert^2)^{q/2}\le\mathbb E\lvert g\rvert^q$ for $2\le q\le2.001$, $g$ with values in a Hilbert space; hence B and C for Hilbert-valued (e.g. complex) $f$ and $1.9991\le p\le2$ | [proved] §8, no computer |
| N1 | the stronger form in H is false for $q=6$, $n=2$ (exact rational example) | [proved] §9 |
| N2 | the inequality of Theorem A for $q=6,8,9$ (all functions, $n\le7$; functions of the Hamming weight, $q=6,8$, $n\le200$) | [numerical] |

# Part I. The range $4/3\le p\le2$

## 2. Setting and the main statements
$\Omega=\{-1,1\}^n$ with the uniform probability measure, expectation $\mathbb E$; $\chi_S=\prod_{j\in S}x_j$, $\hat f(S)=\mathbb Ef\chi_S$.
$$D_jf(x)=\tfrac12\bigl(f(x)-f(S_jx)\bigr)=\sum_{S\ni j}\hat f(S)\chi_S(x),\quad\nabla f=(D_jf)_{j\le n},\quad\Delta=\sum_jD_j,\quad\Delta\chi_S=|S|\chi_S,\quad P_t\chi_S=e^{-t|S|}\chi_S .$$
For real $g$ put
$$Tg=\nabla\Delta^{-1}(g-\mathbb Eg),\qquad (Tg)_j=\sum_{S\ni j}\frac{\hat g(S)}{|S|}\chi_S .$$
*Duality identity*: for real $f,g$ on $\Omega$,
$$\mathbb Efg=(\mathbb Ef)(\mathbb Eg)+\mathbb E\,\nabla f\cdot Tg, \tag{2.1}$$
because $\mathbb E\nabla f\cdot Tg=\sum_j\sum_{S\ni j}\hat f(S)\hat g(S)/|S|=\sum_{S\ne\emptyset}\hat f(S)\hat g(S)$.

**Theorem Q.** For every $n\ge1$ and every $g:\Omega\to\mathbb R$: $|\mathbb Eg|^4+\mathbb E|Tg|^4\le\mathbb Eg^4$, with equality if and only if $g$ is constant or $g=cx_j$ for some $j$ and $c$.

**Theorem A.** For every $q\in[2,4]$, $n\ge1$, $g:\Omega\to\mathbb R$: $|\mathbb Eg|^q+\mathbb E|Tg|^q\le\mathbb E|g|^q$. For $2<q\le4$ equality holds if and only if $g$ is constant or $g=cx_j$.

**Theorem B.** For every $p\in[\frac43,2]$, $n\ge1$, $f:\Omega\to\mathbb R$: $\mathbb E|f|^p-|\mathbb Ef|^p\le\mathbb E|\nabla f|^p$. For $p<2$ equality holds if and only if $f$ is constant or $f=cx_j$.

**Corollary C.** $c_p=T_p=\kappa_p=1$ for all $p\in[\frac43,2]$ ($c_p$, $T_p$: the largest constants, over all $n$ and real $f$, with $c_p(\mathbb E|f|^p-|\mathbb Ef|^p)\le\mathbb E|\nabla f|^p$ and $T_p\mathbb E|f-\mathbb Ef|^p\le\mathbb E|\nabla f|^p$; $\kappa_p=c_p^{1/p}$).

## 3. Proof of Theorem Q

### 3.1 The quartic form
Let $m=\mathbb Eg$, $b=Tg$ and
$$v_\emptyset=m,\qquad v_S=\hat g(S)/|S|\ (S\ne\emptyset),\qquad w(S)=\max(1,|S|),\qquad\text{so }\hat g(S)=w(S)v_S,\quad b_j=\sum_{S\ni j}v_S\chi_S .$$
$A+B$ denotes the symmetric difference. All sums below run over ordered quadruples of subsets of $\{1,\dots,n\}$ with $A+B+C+D=\emptyset$. Since $|b|^2=\sum_{A,B}|A\cap B|v_Av_B\chi_{A+B}$,
$$\mathbb Eg^4=\sum w(A)w(B)w(C)w(D)\,v_Av_Bv_Cv_D,\qquad\mathbb E|b|^4=\sum|A\cap B||C\cap D|\,v_Av_Bv_Cv_D .$$
Put $s=|A|+|B|+|C|+|D|$ and
$$X(A,B,C,D)=3w(A)w(B)w(C)w(D)-|A\cap B||C\cap D|-|A\cap C||B\cap D|-|A\cap D||B\cap C| .$$
Symmetrising over the three pairings, and noting that the quadruple $(\emptyset,\emptyset,\emptyset,\emptyset)$ contributes $m^4$ to $\mathbb Eg^4$ and $0$ to $\mathbb E|b|^4$,
$$F(g):=\mathbb Eg^4-m^4-\mathbb E|b|^4=\tfrac13\sum{}'X(A,B,C,D)\,v_Av_Bv_Cv_D, \tag{3.1}$$
where $\sum'$ omits $(\emptyset,\emptyset,\emptyset,\emptyset)$. Replacing $g$ by $P_tg$ replaces $v_S$ by $e^{-t|S|}v_S$. So for $\varphi(t)=F(P_tg)$
$$-\tfrac14\varphi'(0)+4\varphi(0)=\tfrac13\sum{}'\bigl(\tfrac s4+4\bigr)X(A,B,C,D)\,v_Av_Bv_Cv_D. \tag{3.2}$$

### 3.2 The certificate
For an unordered pair $\{A,B\}$ of finite sets we define vectors $\phi_{\beta,I}(A,B)$, where $\beta$ is one of ten block names and $I$ is a tuple of distinct integers; vectors that are not listed are $0$. Let $a=|A|$, $b=|B|$, $p=|A\cap B|$, $U=A+B$.
For $i\in U$ let $o(i)$ be the cardinality of the one of the sets $A,B$ that does not contain $i$. Call $i,j\in U$ *together* if they lie in the same of the two sets $A\setminus B$, $B\setminus A$, and *apart* otherwise.

*If $A$ and $B$ are both non-empty:*
| block $\beta$ | index $I$ | $\phi_{\beta,I}(A,B)$ |
|---|---|---|
| 0 | empty | $(ab-p,\;0)$ |
| 1e | $i\in A\cap B$ | $(ab-1,\;p-1,\;\lvert U\rvert)$ |
| 1o | $i\in U$ | $(ab,\;p,\;o(i)-p,\;0)$ |
| 2oo | ordered pairs $i\ne j$ in $U$ | $(o(i),0,0)$ if together, $(0,1,0)$ if apart |
| 2oe | $(i,j)$, $i\in U$, $j\in A\cap B$ | $(1,\;o(i))$ |
| 2ee | ordered pairs $i\neq j$ in $A\cap B$ | $(1,\;a+b)$ |
| 3ooo | $i<j<k$ in $U$, not all together | the unit vector $e_1,e_2,e_3$ marking which of $i,j,k$ is apart from the other two |
| 3ooe | $(i,j,k)$, $i<j$ in $U$, $k\in A\cap B$ | $(1,0)$ if $i,j$ together, $(0,1)$ if apart |
| 3oee | $(i,j,k)$, $i\in U$, $j<k$ in $A\cap B$ | $1$ |
| 3eee | $i<j<k$ in $A\cap B$ | $1$ |

*If exactly one of the sets is empty and the other is $S$, $|S|=\sigma$:* $\phi_0=(0,\sigma)$; $\phi_{1o,i}=(\sigma,0,0,1)$ for $i\in S$; $\phi_{2oo,(i,j)}=(0,0,1)$ for ordered pairs $i\ne j$ in $S$; all others are $0$. *If $A=B=\emptyset$:* all vectors are $0$.

The matrices are
$$G_0=\tfrac1{48}\begin{pmatrix}44&40\\40&79\end{pmatrix},\quad G_{1e}=\tfrac1{48}\begin{pmatrix}48&-22&-43\\-22&852&123\\-43&123&56\end{pmatrix},\quad G_{1o}=\tfrac1{288}\begin{pmatrix}216&573&93&339\\573&2040&411&864\\93&411&98&144\\339&864&144&576\end{pmatrix},$$
$$G_{2oo}=\tfrac1{288}\begin{pmatrix}480&201&480\\201&88&192\\480&192&576\end{pmatrix},\quad G_{2oe}=\tfrac13\begin{pmatrix}12&-6\\-6&8\end{pmatrix},\quad G_{2ee}=\tfrac16\begin{pmatrix}109&-18\\-18&6\end{pmatrix},$$
$$G_{3ooo}=\tfrac1{72}\begin{pmatrix}221&-108&-108\\-108&221&-108\\-108&-108&221\end{pmatrix},\quad G_{3ooe}=\tfrac18\begin{pmatrix}5&0\\0&44\end{pmatrix},\quad G_{3oee}=\tfrac{19}3,\quad G_{3eee}=1 .$$
They are positive definite; the pivots of the exact $LDL^T$ factorisations are printed by the script: $(\frac{11}{12},\frac{469}{528})$, $(1,\frac{10103}{576},\frac{24281}{242472})$, $(\frac34,\frac{12479}{6912},\frac{18865}{898488},\frac{693923}{7244160})$, $(\frac53,\frac{613}{46080},\frac{478}{1839})$, $(4,\frac53)$, $(\frac{109}6,\frac{55}{109})$, $(\frac{221}{72},\frac{37177}{15912},\frac{1645}{8136})$, $(\frac58,\frac{11}2)$, $\frac{19}3$, $1$. For sets with $A+B=C+D$ define
$$K(A,B;C,D)=\sum_\beta\sum_I\langle\phi_{\beta,I}(A,B),\,G_\beta\,\phi_{\beta,I}(C,D)\rangle .$$

**Lemma 3.1 (certificate).** For all finite sets $A,B,C,D$ with $A+B+C+D=\emptyset$, not all empty,
$$\bigl(\tfrac s4+4\bigr)X(A,B,C,D)=K(A,B;C,D)+K(A,C;B,D)+K(A,D;B,C). \tag{3.3}$$

*Proof.* Each element of $A\cup B\cup C\cup D$ lies in exactly two or in all four of the sets. So the quadruple is described, up to renaming elements, by the seven numbers $n_{AB},n_{CD},n_{AC},n_{BD},n_{AD},n_{BC}$ (elements in exactly these two sets) and $n_4$ (elements in all four), and both sides of (3.3) depend only on these numbers. (For the block 3ooo the vectors depend on the order of $i,j,k$, but $G_{3ooo}$ does not change under simultaneous permutations of its rows and columns, so the sum over $i<j<k$ does not depend on the names of the elements. For all other blocks the sum over $I$ is visibly independent of the names.)

*(a) All four sets non-empty.* Both sides are given by polynomials in the seven numbers of total degree at most $5$. Left side: $|A|$, $|A\cap B|$ etc. are linear, so the degree is at most $5$. Right side: in $K(A,B;C,D)$ an index $i\in A\cap B$ contributes only if $i\in C\cap D$ (since $A+B=C+D$), i.e. $i$ is one of the $n_4$ elements; an index $i\in U$ lies in one of the four regions $AC,AD,BC,BD$, and the region determines its type for both pairs. So the sum over $I$ is a sum over regions of the number of such $I$ (a polynomial of degree $|I|$) times a product of two entries of $\phi$, which are polynomials of degree at most $2$ for $|I|\le1$, at most $1$ for $|I|=2$ and $0$ for $|I|=3$: total degree $\le\max(0+4,1+4,2+2,3)=5$. A polynomial of degree at most $5$ in seven variables that vanishes at all points with non-negative integer coordinates of sum at most $5$ is $0$; by translation the same holds if it vanishes at all integer points with $n_4\ge1$, the other coordinates $\ge0$, and total sum at most $6$. At such points all four sets are non-empty. The script verifies (3.3) at all these points in exact arithmetic.

*(b) Exactly one empty set*, say $A=\emptyset$ (both sides are symmetric in $A,B,C,D$). Only $n_{BC},n_{BD},n_{CD}$ can be non-zero, both sides are polynomials in them of degree at most $4$ (left: $w(\emptyset)=1$; right: degrees $0+1+2$, $1+1+2$, $2+0+1$ for the blocks 0, 1o, 2oo), and it suffices to check the points with $n_{BC}\ge1$, $n_{BD}\ge1$, $n_{CD}\ge0$ and sum at most $6$, where $B,C,D$ are non-empty. The script does this.

*(c) Exactly two empty sets*, say $A=D=\emptyset$, $B=C=S$, $\sigma=|S|\ge1$. The left side is $(\frac\sigma2+4)3\sigma^2$, and the right side is $2K(\emptyset,S;\emptyset,S)=2\bigl[\frac{79}{48}\sigma^2+\sigma(\frac34\sigma^2+2\cdot\frac{339}{288}\sigma+2)+2\sigma(\sigma-1)\bigr]=\frac32\sigma^3+12\sigma^2$, which agree. Three empty sets cannot occur. $\square$

*What the script does.* `code_A/verify_quartic_certificate.py` uses only integers and rational numbers. It checks the positive definiteness of the $G_\beta$ and (3.3) for all $1715$ non-zero vectors of region counts with sum at most $6$ ($1419$, $260$, $36$ of them with no, one, two empty sets); this contains all points used in (a) and (b). A second script, `code_A/verify_symbolic.py`, writes $K$ as explicit polynomials in the region counts and expands the difference of the two sides of (3.3) symbolically; it is the zero polynomial in each of the cases (a), (b), (c). As an independent test of (3.1)--(3.4) the first script computes, for random integer-valued $g$ on $\{-1,1\}^n$, $n\le4$, the quantity $\mathbb Eg^3\Delta g-\mathbb E|b|^2\,b\cdot\Delta b+4F(g)$ pointwise from the definitions and compares it with the sum of squares (3.4); they agree exactly.

### 3.3 Conclusion
By (3.2), (3.3) and the symmetry of the summation range, and since $K(\emptyset,\emptyset;\cdot,\cdot)=0$,
$$-\tfrac14\varphi'(0)+4\varphi(0)=\sum_{A+B=C+D}K(A,B;C,D)\,v_Av_Bv_Cv_D=\sum_U\sum_\beta\sum_I\langle\Phi_{\beta,I,U},G_\beta\Phi_{\beta,I,U}\rangle\ge0,\quad\Phi_{\beta,I,U}=\sum_{A+B=U}v_Av_B\,\phi_{\beta,I}(A,B), \tag{3.4}$$
the last sum being over ordered pairs $(A,B)$. This holds for every $g$, so also for $P_tg$ in place of $g$: $-\frac14\varphi'(t)+4\varphi(t)\ge0$ for all $t\ge0$. Hence $\bigl(e^{-16t}\varphi(t)\bigr)'=e^{-16t}(\varphi'-16\varphi)\le0$. As $t\to\infty$, $P_tg\to m$ and $\varphi(t)\to F(m)=0$, so $F(g)=\varphi(0)\ge\lim_{t\to\infty}e^{-16t}\varphi(t)=0$.

*Equality.* If $F(g)=0$, the non-increasing function $e^{-16t}\varphi(t)$ starts at $0$ and tends to $0$, so $\varphi\equiv0$ and the left side of (3.4) is $0$; since the $G_\beta$ are positive definite, all $\Phi_{\beta,I,U}=0$. For $\beta=1e$, $U=\emptyset$ (so $A=B$) the first coordinate gives $\sum_{A\ni i}(|A|^2-1)v_A^2=0$ for every $i$, so $v_A=0$ for $|A|\ge2$. For $\beta=0$, $U=\{i\}$, the second coordinate is $2mv_{\{i\}}$ (only the pairs $\{\emptyset,\{i\}\}$ contribute to it), so $mv_{\{i\}}=0$. For $\beta=1o$, $I=(i)$, $U=\{i,j\}$, only
$\{\{i\},\{j\}\}$ (and $\{\emptyset,\{i,j\}\}$, which has $v_{\{i,j\}}=0$) contributes and the first coordinate is $2v_{\{i\}}v_{\{j\}}$, so $v_{\{i\}}v_{\{j\}}=0$ for $i\ne j$. Hence $g$ is constant or $g=cx_j$; both give equality. $\square$

## 4. Proof of Theorem A: exact real interpolation between $q=2$ and $q=4$
**Lemma 4.1.** Let $(\mathcal X,\mu)$, $(\mathcal Y,\nu)$ be finite sets with positive weights, $E$ a Euclidean space, and $R$ a linear map from real functions on $\mathcal X$ to $E$-valued functions on $\mathcal Y$ with $\int|Rg|^2d\nu\le\int g^2d\mu$ and $\int|Rg|^4d\nu\le\int g^4d\mu$ for all real $g$. Then $\int|Rg|^qd\nu\le\int|g|^qd\mu$ for all real $g$ and all $q\in[2,4]$.

*Proof.* For $r>0$ and $t\ge0$ let $\ell_r(t)=\min_{0\le a\le t}\bigl((t-a)^2+ra^4\bigr)$. If $h=h_0+h_1$ in $E$, then $|h_0|^2+r|h_1|^4\ge\ell_r(|h|)$: with $a=|h_1|$, this is clear if $a\le|h|$ since $|h_0|\ge|h|-a$, and if $a>|h|$ the left side is at least $r|h|^4\ge\ell_r(|h|)$. Given a real $g$, let $a(x)\in[0,|g(x)|]$ be a minimiser for $t=|g(x)|$, $g_1=\operatorname{sgn}(g)a$, $g_0=g-g_1$. Then
$$\int\ell_r(|g|)d\mu=\int g_0^2d\mu+r\int g_1^4d\mu\ge\int\bigl(|Rg_0|^2+r|Rg_1|^4\bigr)d\nu\ge\int\ell_r(|Rg|)d\nu\qquad(r>0). \tag{4.1}$$
The substitution $a=t\alpha$ gives $\ell_r(t)=t^2\ell_{rt^2}(1)$. So for $0<\theta<1$, $\int_0^\infty\ell_r(t)r^{-1-\theta}dr=\gamma_\theta t^{2+2\theta}$ with $\gamma_\theta=\int_0^\infty\ell_\rho(1)\rho^{-1-\theta}d\rho$, and $0<\gamma_\theta<\infty$ because $0<\ell_\rho(1)\le\min(1,\rho)$. Integrating (4.1) against $r^{-1-\theta}dr$ and dividing by $\gamma_\theta$ gives the claim for $q=2+2\theta$. $\square$

*Proof of Theorem A.* Let $\mathcal X=\Omega$ with the uniform probability, $\mathcal Y=\Omega\sqcup\{*\}$ with $\nu$ the uniform probability on $\Omega$ plus a unit mass at $*$, $E=\mathbb R^n$, $Rg=Tg$ on $\Omega$ and $Rg(*)=(\mathbb Eg,0,\dots,0)$. Then $\int|Rg|^qd\nu=\mathbb E|Tg|^q+|\mathbb Eg|^q$. For $q=2$ this is $\hat g(\emptyset)^2+\sum_{S\ne\emptyset}\hat g(S)^2/|S|\le\mathbb Eg^2$, and for $q=4$ it is at most $\mathbb Eg^4$ by Theorem Q. Lemma 4.1 applies.

*Equality for $2<q<4$.* Equality forces equality of the two ends of (4.1) for almost every $r$, hence for all $r>0$ (both ends are continuous in $r$). For fixed $t$, $\ell_r(t)=rt^4+O(r^2)$ as $r\to0$ (upper bound: $a=t$; lower bound: $(t-a)^2+ra^4\ge(t-a)^2+rt^4-4rt^3(t-a)\ge rt^4-4r^2t^6$, by convexity of $a^4$). Dividing by $r$ and letting $r\to0$ gives equality in Theorem Q. $\square$

## 5. Proof of Theorem B and Corollary C
For $p=2$, $\mathbb Ef^2-(\mathbb Ef)^2=\sum_{S\ne\emptyset}\hat f(S)^2\le\sum_S|S|\hat f(S)^2=\mathbb E|\nabla f|^2$. Let $\frac43\le p<2$, $q=p/(p-1)\in(2,4]$, $f\ne0$ and $\psi=|f|^{p-2}f$ ($\psi=0$ where $f=0$), so $|\psi|^q=|f|^p=f\psi$. By (2.1), Hölder's inequality on $\Omega\sqcup\{*\}$ and Theorem A,
$$\mathbb E|f|^p=(\mathbb Ef)(\mathbb E\psi)+\mathbb E\nabla f\cdot T\psi\le\bigl(|\mathbb Ef|^p+\mathbb E|\nabla f|^p\bigr)^{1/p}\bigl(|\mathbb E\psi|^q+\mathbb E|T\psi|^q\bigr)^{1/q}\le\bigl(|\mathbb Ef|^p+\mathbb E|\nabla f|^p\bigr)^{1/p}\bigl(\mathbb E|f|^p\bigr)^{1-1/p}. \tag{5.1}$$
Dividing by $(\mathbb E|f|^p)^{1-1/p}>0$ and raising to the power $p$ gives Theorem B. If equality holds in Theorem B for some $f\neq0$, then all inequalities in (5.1) are equalities, so $\psi$ is an equality case of Theorem A, i.e. constant or a multiple of one coordinate, and so is $f=|\psi|^{q-2}\psi$. Conversely constants and $cx_j$ give equality.

*Corollary C.* Theorem B gives $c_p\ge1$, and applied to $f-\mathbb Ef$ it gives $T_p\ge1$. The function $f=x_1$ has $\mathbb Ef=0$, $|f|=|\nabla f|=1$, so $c_p\le1$ and $T_p\le1$. $\square$

## 6. What this says about the sheets
**N207** (determine $c_p$, $T_p$ for $1\le p<2$). *Exact values*: $c_p=T_p=1$ for $\frac43\le p\le2$; in particular the two constants coincide there. They are not $1$ on the whole range: $c_p\le T_p$, and $T_p<1$ for $1\le p\le1.1122$ by the verified Theorem C(a) of `paper/poincare-cube-lp/main.tex` (N205, item (iv)), whose test function $f_*$ on $\{-1,1\}^{20001}$ is odd, so $\mathbb Ef_*=0$ and $R_p(f_*)<1$ bounds $T_p$ as well. Open: $1<p<\frac43$, in particular the infimum of the $p_1$ such that $c_p=1$ on $[p_1,2]$; it lies in $[1.1122,\frac43]$ (numerically about $1.1156$).

**N205** (determine $\kappa_p$; is $\kappa_p=s_{p'}$ for $p$ close to $2$, or at least $(1-\kappa_p)/(1-s_{p'})\to1$?). $\kappa_p=1$ on $[\frac43,2]$, and *both forms of the question near $p=2$ have the answer no*: $s_{p'}<1$ for $p<2$ (INV18, Lemma A.1: $s_\alpha$ is decreasing and $s_2=1$; quantitatively $1-s_{p'}=\sigma(2-p)+O((2-p)^2)$ with $\sigma=0.2053\ldots$, the verified item (i) of the sheet), so $(1-\kappa_p)/(1-s_{p'})=0$ for $\frac43\le p<2$. Item (iii) of the sheet holds with $p_n=\frac43$ for every $n$. Open: $\kappa_p$ for $1<p<\frac43$.

**Why the ceiling of the two-point method is not violated.** Item (v) of N205 says that a function $M(f,|\nabla f|)$ with the two-point property cannot prove more than $\kappa\le1/s_p$. In the dual picture that method uses the martingale differences $(d_1,\dots,d_n)$ of $g$ in a fixed order of the coordinates, a field which also satisfies $\sum_jD_jd_j=g-\mathbb Eg$. The field $Tg$ is the average of these fields over all orders; averaging gives the factor $1/|S|$, a strict gain on levels $\ge2$.

**Gaussian corollary.** For every $N$, every $\phi\in C^2(\mathbb R^N)$ with bounded first and second derivatives and every $p\in[\frac43,2]$: $\int|\phi|^pd\gamma_N-|\int\phi\,d\gamma_N|^p\le\int|\nabla\phi|^pd\gamma_N$.
*Proof.* Let $f_M(x)=\phi(\zeta)$, $\zeta_i=M^{-1/2}\sum_{l\le M}x_{il}$, on $\{-1,1\}^{NM}$. Flipping $x_{il}$ changes $\zeta_i$ by $-2x_{il}M^{-1/2}$, so $D_{il}f_M=M^{-1/2}x_{il}\partial_i\phi(\zeta)+O(M^{-1})$ and $|\nabla f_M|^2=|\nabla\phi(\zeta)|^2+O(M^{-1/2})$ uniformly. Apply Theorem B to $f_M$ and let $M\to\infty$; by the central limit theorem and $\sup_M\mathbb E|\zeta|^4<\infty$ (uniform integrability; $\phi$ grows at most linearly) all three terms converge. $\square$ This is item (vi) of N205 with a much larger range (before: a non-explicit $p_0<2$, or $2-10^{-6}$ by one pass). In Gauss space the constant $1$ is not sharp for $p<2$ close to $2$: there the right side can be multiplied by $1-c(2-p)$ with some $c>0$ (item (vi) of N205).
The inequality extends to all $\phi\in W^{1,p}(\gamma_N)$: cut-off and mollification show that $C_c^\infty(\mathbb R^N)$ is dense in $W^{1,p}(\gamma_N)$, and the three terms are continuous in the norm of this space.

## 7. Literature
**Read or searched (21 December 2026).** arXiv listing queries: "Hamming cube" with "Poincaré" (7 hits), with "sharp" (12), with "Riesz transform" (1); hypercube with "Poincaré inequality" (7); "discrete cube" with "Poincaré" (2). Citation index: the works citing INV18 (8), the companion note (10), arXiv:1811.05584 (14) and Ben-Efraim--Lust-Piquard (56), titles from 2023 on. Web searches for sharp $L^p$ Poincaré constants on the cube (4 phrasings). Full texts or abstracts looked at: arXiv:1706.01930 (source), 1811.05584, 2407.12674, 2602.20462, 2611.09620, 2606.20289, 2609.09040, 2609.03993, 2609.12238, 2609.32666, 2607.08322, 2610.25277, 2611.31854, 2612.30314, and the preprint on the $L^1$ constant (DOI 10.5281/zenodo.23524863).
- P. Durcik, P. Ivanisvili, J. Roos (arXiv:2407.12674v2, §1.5) define $C_p$, the best constant in $\|\nabla f\|_p\ge C_p\|f-\mathbb Ef\|_p$, and write that its value "remains unknown except for $p=2$ where $C_2=1$". (They allow complex-valued $f$; Theorem B covers real $f$, and Part II complex $f$ for $p\ge1.9991$.) They prove the constant $1$ for $\{0,1\}$-valued $f$ and $p\ge1.00114$; the companion paper arXiv:2602.20462 does $p=1$ for such $f$.
- B.-X. Han, Y.-H. Wang (arXiv:2611.09620) and the preprint DOI 10.5281/zenodo.23524863 treat $p=1$ only; the former uses the same duality at $q=\infty$ (boundedness of the integrated gradient $\nabla\Delta^{-1}$ on $L^\infty$).
- The works on Riesz transforms on the cube (arXiv:2606.20289, 2609.09040, 2609.03993) concern $\nabla\Delta^{-1/2}$, or $\nabla\Delta^{-1/p}$, with non-sharp constants. arXiv:2607.08322 derives Poincaré inequalities from Riesz estimates without sharp constants. arXiv:2611.31854 concerns other graphs.
- Y. Zhang, Y. Yang (arXiv:2609.26287, Theorem 2.5): for $q\ge2$ and mean-zero real or complex $h$, $\|(\sum_j|D_j\Delta^{-1}h|^2)^{1/2}\|_q\le\frac\pi2\|h\|_q$; "no assertion is made that $\pi/2$ is optimal". For real $h$ and $2\le q\le4$ Theorem A replaces $\frac\pi2$ by the sharp constant $1$.
- P. Ivanisvili, A. Volberg: for $f\ge0$ the inequality with a better constant is known on the cube for $p=\frac32$ (Rev. Mat. Iberoam. 36 (2020), 79--97, inequality (12), constant $1/\sqrt2$) and in Gauss space for $1<p\le2$ (Anal. PDE 10 (2017), 929--942, Corollary 3, explicit constant). These results do not cover sign-changing functions, and the extremal function $x_1$ changes sign.
- S. Bobkov, B. Volzone (arXiv:2311.03506, p. 3) on the Gaussian $L^p$ constants: "the best constants $c_p$ are unknown except for $p=1,2$".

**Verdict.** Theorems Q, A, B, Corollary C and the answers to N205: NEW AS FAR AS WE CAN TELL. The equality of $c_p$ or $T_p$ with $1$ was known only for $p=2$, in each fixed dimension near $p=2$ (N205, item (iii)), and for $\{0,1\}$-valued functions. Gaussian corollary: known near $p=2$ from N205, item (vi); the range $[\frac43,2]$ is new as far as we can tell.
**Credit.** The representation $D_jN_\rho f=\rho(1-\rho^2)^{-1/2}\mathbb E[\eta_jf(x\xi)]$ and the resulting bound $\pi/2$ for $\nabla\Delta^{-1}$ on $L^\infty$ (used only in Part II) are in Ivanisvili--Li--van Handel--Volberg (arXiv:1811.05584, §3) and dual to Ben-Efraim--Lust-Piquard; the duality between gradient estimates and fields with prescribed divergence is that of Ivanisvili--Nazarov--Volberg (martingale fields) and, for $p=1$ and the field $\int_0^\infty\nabla P_tg\,dt=\nabla\Delta^{-1}(g-\mathbb Eg)$, of Ivanisvili--Li--van Handel--Volberg (arXiv:1811.05584, §2); Han--Wang (Theorem 2.4) extend the second form to weighted graphs. Lemma 4.1 is the exact interpolation property of Peetre's functional for the pair $(L^2,L^4)$ (classical; a proof is included because real scalars and constant $1$ are needed). Finding sum-of-squares certificates by semidefinite programming is standard; the certificate itself is new.

# Part II. A proof without computation for $p$ near $2$, for Hilbert-space-valued functions

## 8. Statement and proof
$H$ is a real Hilbert space, inner product $\langle\cdot,\cdot\rangle$, norm $|\cdot|$ ($H=\mathbb C=\mathbb R^2$: complex-valued functions); it may be assumed finite dimensional. The notation of §2 is used for $g:\Omega\to H$, with $\nabla g,Tg\in H^n$, and $\widehat Tg=(\mathbb Eg,Tg)\in H^{1+n}$.

**Theorem H.** Let $2\le q\le2.001$, $n\ge1$, $g:\Omega\to H$. Then $\mathbb E|\widehat Tg|^q=\mathbb E(|\mathbb Eg|^2+|Tg|^2)^{q/2}\le\mathbb E|g|^q$. Consequently, for $1.9991\le p\le2$ and $f:\Omega\to H$, $\mathbb E|f|^p\le\mathbb E(|\mathbb Ef|^2+|\nabla f|^2)^{p/2}\le|\mathbb Ef|^p+\mathbb E|\nabla f|^p$, and the best constants $c_p$, $T_p$ for $H$-valued functions are $1$ for these $p$.

The second sentence follows from the first as in §5: with $G=(\mathbb Ef,\nabla f)$ and $\psi=|f|^{p-2}f$, $\mathbb E|f|^p=\mathbb E\langle f,\psi\rangle=\mathbb E\langle G,\widehat T\psi\rangle\le(\mathbb E|G|^p)^{1/p}(\mathbb E|f|^p)^{1-1/p}$, since $q=p/(p-1)\le1.9991/0.9991<2.001$; and $(a^2+b^2)^{p/2}\le a^p+b^p$. We prove the first sentence. For $q=2$ it is Parseval's identity. Let $\delta=q-2\in(0,10^{-3}]$.

### Lemma 8.1 (Taylor remainder)
For vectors $A,B$ in a real Hilbert space, $\delta\in(0,\frac14]$, $q=2+\delta$, put $\Gamma(A,B)=|A+B|^q-|A|^q-q|A|^{q-2}\langle A,B\rangle$. Then $(1-4\delta)\max(|A|,|B|)^\delta|B|^2\le\Gamma(A,B)\le(1+4\delta)\max(|A|,|B|)^\delta|B|^2$.

*Proof.* We may work in $\operatorname{span}(A,B)$, let $B\ne0$, and by homogeneity $\max(|A|,|B|)=1$. $\Psi(X)=|X|^q$ is $C^2$, $D^2\Psi(X)[B,B]=q|X|^\delta|B|^2+q\delta|X|^{\delta-2}\langle X,B\rangle^2$ for $X\ne0$, $D^2\Psi(0)=0$. Hence $q|X|^\delta|B|^2\le D^2\Psi(X)[B,B]\le q(1+\delta)|X|^\delta|B|^2$, and $\Gamma=\int_0^1(1-t)D^2\Psi(A+tB)[B,B]dt$.
*Upper bound:* $|A+tB|\le2$ and $2^\delta\le1+\delta$, so $\Gamma\le\frac q2(1+\delta)2^\delta|B|^2\le(1+\frac\delta2)(1+\delta)^2|B|^2\le(1+4\delta)|B|^2$.
*Lower bound:* $|X|^\delta\ge1+\delta\log|X|$, so $\Gamma\ge q|B|^2(\frac12+\delta J)$, $J=\int_0^1(1-t)\log|A+tB|dt$. If $|A|=1\ge|B|$, then $|A+tB|\ge1-t$ and $J\ge-\frac14$. If $|B|=1\ge|A|=c$, then $|A+tB|\ge|t-c|$ with $|t-c|\le1$, so $J\ge\int_0^1\log|t-c|dt=c\log c+(1-c)\log(1-c)-1\ge-1-\log2>-1.7$. Hence $\Gamma\ge(1+\frac\delta2)(1-3.4\delta)|B|^2\ge(1-4\delta)|B|^2$. $\square$

### Lemma 8.2
Let $T_2=\widehat TP_{\ge2}$ ($P_{\ge2}$: projection onto the span of $\chi_S$, $|S|\ge2$), extended to $f:\Omega\to H_{\mathbb C}$. Then (a) $\mathbb E|T_2f|^2\le\frac12\mathbb E|f|^2$; (b) $\|T_2f\|_\infty\le(1+\frac\pi2)\|f\|_\infty$.

*Proof.* (a) $\mathbb E|T_2f|^2=\sum_{|S|\ge2}|S|^{-1}|\hat f(S)|^2$. (b) For $0<\rho<1$ let $N_\rho f=\sum_S\rho^{|S|}\hat f(S)\chi_S$, so $N_\rho f(x)=\mathbb E_\xi f(x\xi)$ with independent $\xi_j$, $\mathbb P(\xi_j=\pm1)=\frac{1\pm\rho}2$. The variables $\eta_j=(\xi_j-\rho)/\sqrt{1-\rho^2}$ are orthonormal, and $\mathbb E_\xi(\xi_j-\rho)\chi_S(\xi)$ equals $\rho^{|S|-1}(1-\rho^2)$ if $j\in S$ and $0$ otherwise. So $D_jN_\rho f(x)=\rho(1-\rho^2)^{-1/2}\mathbb E_\xi[\eta_jf(x\xi)]$, and by Bessel's inequality in each coordinate of $H_{\mathbb C}$, $|\nabla N_\rho f(x)|\le\rho(1-\rho^2)^{-1/2}\|f\|_\infty$. Since $Tf=\int_0^1\nabla N_\rho f\frac{d\rho}\rho$, $|Tf|\le\frac\pi2\|f\|_\infty$. Finally $T_2f=(0,Tf-(\hat f(\{j\})x_j)_j)$ and $(\sum_j|\hat f(\{j\})|^2)^{1/2}\le\|f\|_\infty$. $\square$

### Lemma 8.3
Let $C_*=2+\frac\pi2$. For every $\delta>0$, $\alpha\ge0$, $f:\Omega\to H$: $\ \mathbb E\max(\alpha,|T_2f|)^\delta|T_2f|^2\le\frac12C_*^\delta\,\mathbb E\max(\alpha,|f|)^\delta|f|^2$.

*Proof.* By continuity let $\alpha>0$. Put $B=T_2f\ne0$, $\tau=\delta/2$, $W=\max(\alpha,|f|)$, $V=\max(\alpha,|B|)$, $K=W^\tau f$, $N=(\mathbb EV^{2\tau}|B|^2)^{1/2}>0$, $G=N^{-1}V^\tau B$, so $\mathbb E|G|^2=1$. Scaling $(f,\alpha)$ we may assume $\mathbb E|K|^2=1$. Let $\Theta(z)=\mathbb E[T_2(W^{-z}K)\cdot V^zG]$ ($\cdot$ is the bilinear extension of the inner product), an entire function, bounded on $0\le\operatorname{Re}z\le1+\tau$, with $\Theta(\tau)=N^{-1}\mathbb E[B\cdot V^{2\tau}B]=N$.
*On $\operatorname{Re}z=0$*, $|\Theta|\le2^{-1/2}$ by Lemma 8.2(a). *On $\operatorname{Re}z=1+\tau$* let $\Phi=W^{-z}K$; then $|\Phi|=|f|/W\le1$ and $|\Phi|\le\alpha^{-1-\tau}|K|$. On $O=\{|B|>\alpha\}$, $|V^zG|=N^{-1}V^{2\tau}|B|^2$, so $\mathbb E\mathbf 1_O|V^zG|\le N$; off $O$, $|V^zG|=\alpha^{1+\tau}|G|$. By Lemma 8.2, $|\Theta(z)|\le\|T_2\Phi\|_\infty N+\|T_2\Phi\|_{L^2}\alpha^{1+\tau}\le(1+\frac\pi2)N+2^{-1/2}$.
The three lines theorem with $\theta=\tau/(1+\tau)$ gives $N\le2^{-(1-\theta)/2}((1+\frac\pi2)N+2^{-1/2})^\theta$; for $\nu=\sqrt2N$ this is $\nu\le((1+\frac\pi2)\nu+1)^\theta$. If $\nu>1$, then $\nu\le(C_*\nu)^\theta$ and $\nu\le C_*^{\theta/(1-\theta)}=C_*^\tau$; if $\nu\le1$ this is trivial. So $N^2\le\frac12C_*^\delta$. $\square$

### Lemma 8.4 (affine functions)
Let $L=m+\sum_ja_jx_j$, $m,a_j\in H$, $s^2=\mathbb E|L|^2=|m|^2+\sum|a_j|^2>0$, $y=L/s$, $F=|y|^2-1$, $v=\mathbb EF^2$. Then $v\le2$, and for $0<\delta\le1$: (a) $\mathbb E|y|^{2+\delta}-1\ge\delta v/55$; (b) $\mathbb E(|y|^\delta-1)^2|y|^2\le3.69\delta^2v$; (c) $\mathbb P(|y|<\frac14)\le1.14v$.

*Proof.* With $m'=m/s$, $a_j'=a_j/s$: $F=2\sum_j\langle m',a_j'\rangle x_j+\sum_{i\ne j}\langle a_i',a_j'\rangle x_ix_j$ has mean $0$ and degree $\le2$, and with $t=\sum|a_j'|^2$, $v=4\sum\langle m',a_j'\rangle^2+2\sum_{i\ne j}\langle a_i',a_j'\rangle^2\le4(1-t)t+2t^2\le2$. By Bonami's inequality ($\mathbb Eh^4\le9^d(\mathbb Eh^2)^2$ for real $h$ of degree $\le d$; induction on $n$: $h=e+x_nr$, $\mathbb Eh^4=\mathbb Ee^4+6\mathbb Ee^2r^2+\mathbb Er^4\le9^dE^2+6\cdot3^dE\cdot3^{d-1}R+9^{d-1}R^2\le9^d(E+R)^2$ with $E=\mathbb Ee^2$, $R=\mathbb Er^2$), $\mathbb EF^4\le81v^2$ and $\mathbb E|F|^3\le9v^{3/2}\le9\sqrt2v$.
(a) With $\tau=\delta/2$, $h(w)=w^{1+\tau}-1-(1+\tau)(w-1)=(1+\tau)\tau\int_1^w(w-u)u^{\tau-1}du\ge\frac\tau2\frac{(w-1)^2}{1+(w-1)_+}$ (for $w\ge1$ use $u^{\tau-1}\ge1/w$, for $w<1$ use $u^{\tau-1}\ge1$). As $\mathbb E|y|^2=1$, $\mathbb E|y|^{2+\delta}-1=\mathbb Eh(1+F)\ge\frac\delta4\mathbb E\frac{F^2}{1+F_+}\ge\frac\delta4\frac{v^2}{\mathbb EF^2(1+F_+)}\ge\frac\delta4\frac v{1+9\sqrt2}\ge\frac{\delta v}{55}$ (if $v>0$).
(b) $|t^\delta-1|\le\delta|\log t|\max(1,t^\delta)$ and $2t|\log t|\le|t^2-1|$, so $(t^\delta-1)^2t^2\le\frac{\delta^2}4(t^2-1)^2(1+t^2)$, and $\frac{\delta^2}4\mathbb EF^2(2+F)\le\frac{\delta^2}4(2+9\sqrt2)v\le3.69\delta^2v$.
(c) $|y|<\frac14$ implies $F<-\frac{15}{16}$; Chebyshev. $\square$

### Proof of Theorem H
Write $g=L+k$, $L=P_{\le1}g=m+\sum a_jx_j$, $k=P_{\ge2}g$, $s=(\mathbb E|L|^2)^{1/2}$. If $s=0$, Lemma 8.3 with $\alpha=0$ gives $\mathbb E|\widehat Tg|^q\le\frac12C_*^\delta\mathbb E|g|^q\le\mathbb E|g|^q$. Let $s>0$, $A=\widehat TL=(m,a_1x_1,\dots,a_nx_n)$, $B=\widehat Tk=T_2k$. Then $|A|\equiv s$ is constant, so $\mathbb E|A|^{q-2}\langle A,B\rangle=s^{q-2}\mathbb E\langle\widehat TL,\widehat Tk\rangle=0$ (disjoint spectra), and
$$\mathbb E|\widehat Tg|^q=s^q+\mathbb E\Gamma(A,B),\qquad\mathbb E|g|^q=\mathbb E|L|^q+q\mathbb E|L|^\delta\langle L,k\rangle+\mathbb E\Gamma(L,k).$$
Let $Y=\mathbb E\max(s,|k|)^\delta|k|^2\ge s^\delta\mathbb E|k|^2$, $y=L/s$, $v$ as in Lemma 8.4.
(i) $\mathbb E\Gamma(A,B)\le(1+4\delta)\mathbb E\max(s,|B|)^\delta|B|^2\le\frac12(1+4\delta)C_*^\delta Y$ (Lemmas 8.1, 8.3 with $\alpha=s$).
(ii) $\mathbb E\Gamma(L,k)\ge(1-4\delta)\mathbb E\max(|L|,|k|)^\delta|k|^2$. Off $Z=\{|L|<\delta s,|k|<\delta s\}$, $\max(|L|,|k|)\ge\delta\max(s,|k|)$; on $Z$, $\max(s,|k|)^\delta|k|^2\le\delta^2s^q$; $\mathbb P(Z)\le1.14v$. So $\mathbb E\Gamma(L,k)\ge(1-4\delta)\delta^\delta Y-1.14\delta^2s^qv$.
(iii) $\mathbb E|L|^q-s^q\ge\frac\delta{55}s^qv$ (Lemma 8.4(a)).
(iv) $\mathbb E\langle L,k\rangle=0$, so $q|\mathbb E|L|^\delta\langle L,k\rangle|=q|\mathbb E(|L|^\delta-s^\delta)\langle L,k\rangle|\le qs^{1+\delta}(3.69\delta^2v)^{1/2}(\mathbb E|k|^2)^{1/2}\le\frac13Y+11.1\delta^2s^qv$, by $ab\le\frac13a^2+\frac34b^2$ and $\frac34q^2\cdot3.69\le11.1$.
Hence $\mathbb E|g|^q-\mathbb E|\widehat Tg|^q\ge\delta s^qv(\frac1{55}-12.3\delta)+\bigl((1-4\delta)\delta^\delta-\frac13-\frac12(1+4\delta)C_*^\delta\bigr)Y$. For $0<\delta\le10^{-3}$ the first bracket is at least $0.0181-0.0123>0$; the second is decreasing in $\delta$ and at $\delta=10^{-3}$ at least $0.996\cdot0.99311-0.33334-\frac12\cdot1.004\cdot1.00128>0.15$. In particular $\mathbb E|g|^q-\mathbb E|\widehat Tg|^q\ge\frac\delta{200}s^qv+\frac17Y$. $\square$

## 9. Limits and numerics (not used in the proofs)
1. [proved, exact arithmetic: `code_A/strong_form_q6.py`] The stronger inequality of Theorem H, $\mathbb E(|\mathbb Eg|^2+|Tg|^2)^{q/2}\le\mathbb E|g|^q$, fails for $q=6$, $n=2$: for $g$ with values $\frac{19}{20},1,-1,\frac{19}{20}$ the sides are $28611750787/32768000000=0.8731\ldots$ and $111045881/128000000=0.8675\ldots$.
2. [numerical] The inequality of Theorem A cannot hold for all $q>4$: by the known $\kappa_p<1$ on $[1,1.1122]$ it fails for $q\ge9.92$. In gradient searches over all functions (`code_A/weak_form_search.py`, $n\le7$, $q=4,6,8,9$) and over functions of the Hamming weight (`code_A/symmetric_functions_check.py`, $n\le200$, $q\le8$) no violation was found; away from constants and single coordinates the largest ratio of the two sides found was $0.82$ at $q=4$ and $0.83$ at $q=8$, while at $q=12$ the ratio exceeds $1$ for $n\ge40$. A proof for $q=6$ or $q=8$ would give $c_p=T_p=1$ on $[\frac65,2]$ or $[\frac87,2]$.
3. [numerical] `code_A/theoremA_search.py` (strong form, $n\le8$), `code_A/check_lemmas.py` (every estimate of Part II on random and adversarial data) and `code_A/sos_quartic.py` (semidefinite programs: the quartic inequality is a sum of squares in each dimension $n\le7$) support the statements. They helped to find the certificate but are not part of the proof.
4. [open] The quartic inequality for functions with values in a Hilbert space (for example complex-valued $g$). With it, Lemma 4.1 (whose proof works for such $g$) would give Corollary C for complex-valued $f$ on $[\frac43,2]$. The certificate of §3.2 uses that the three pairings of $v_Av_Bv_Cv_D$ are equal, which holds for real $g$ only.

## 10. Points an auditor should attack hardest
1. Lemma 3.1: that $(\frac s4+4)X$ and $K$ are polynomials of the stated degrees in the region counts, separately for no empty set, one empty set, two empty sets; that the checked points suffice; that the script implements the table of §3.2.
2. (3.2)--(3.4): the factor $\frac13$, the excluded quadruple $(\emptyset,\emptyset,\emptyset,\emptyset)$, ordered versus unordered pairs, and that $U=A+B=C+D$ makes (3.4) a sum of squares.
3. The passage from $-\frac14\varphi'+4\varphi\ge0$ to $\varphi(0)\ge0$ (sign of the exponential weight).
4. Lemma 4.1: exactness (constant $1$) of the interpolation for real functions and vector-valued $R$.
5. (5.1): Hölder's inequality on $\Omega\sqcup\{*\}$, and the range of $q$.
6. Part II: Lemma 8.3 (line $\operatorname{Re}z=1+\tau$) and step (ii) of the proof of Theorem H.

## 11. Proposed sheet text

### 11.1 N207, header line "Our progress" and section "Our progress"
```latex
\textbf{Our progress:} [status after the audits]; partial result --- $c_p=T_p=1$ exactly for every $p\in[\frac43,2]$, in all dimensions
(new as far as we can tell); $T_p<1$ for $1\le p\le1.1122$; open: $1<p<\frac43$ --- see the section \emph{Our progress} below.

\section{Our progress}
\begin{quote}
\textbf{Answer on $[\frac43,2]$: $c_p=T_p=1$.}
\begin{itemize}
\item[(1)] For all $p\in[\frac43,2]$, $n\ge1$ and $f:\{-1,1\}^n\to\R$,
\[
\E|f|^p-|\E f|^p\le\E|\nabla f|^p ,
\]
and for $p<2$ equality holds if and only if $f$ is constant or $f=cx_j$. With $f=x_1$ this gives $c_p=T_p=1$ for $\frac43\le p\le2$.
\item[(2)] (Dual form.) Let $\Delta=\sum_j\partial_j$ and $Tg=\nabla\Delta^{-1}(g-\E g)$. For all $q\in[2,4]$, $n\ge1$ and $g:\{-1,1\}^n\to\R$,
$|\E g|^q+\E|Tg|^q\le\E|g|^q$.
\item[(3)] (Hilbert-space-valued functions.) For $f$ with values in a Hilbert space, in particular for complex-valued $f$, (1) holds for
$1.9991\le p\le2$, even in the form $\E|f|^p\le\E(|\E f|^2+|\nabla f|^2)^{p/2}$.
\item[(4)] $T_p<1$ for $1\le p\le1.1122$, because the test function of N205, item (iv), is odd. So the infimum of the $p_1$ with $c_p=1$ on $[p_1,2]$ lies in $[1.1122,\frac43]$.
\end{itemize}
\emph{Proof in brief.} (1) follows from (2) by duality: $\E f\psi=(\E f)(\E\psi)+\E\nabla f\cdot T\psi$ with $\psi=|f|^{p-2}f$, and H\"older's inequality.
For $q=2$, (2) is Parseval's identity; for $2<q<4$ it follows from $q=2$ and $q=4$ by an exact real interpolation argument (Peetre's functional for
$(L^2,L^4)$). For $q=4$ let $F(g)=\E g^4-(\E g)^4-\E|Tg|^4$ and let $P_t$ be the heat semigroup. Then
$-\frac14\frac{d}{dt}F(P_tg)+4F(P_tg)$ is a sum of squares of local quadratic expressions in $g$, given by ten explicit positive definite rational
matrices of size at most $4$ that do not depend on $n$; the underlying polynomial identity in seven variables was verified in exact arithmetic, by
two differently organised scripts. Hence $e^{-16t}F(P_tg)$ decreases to $0$ and $F(g)\ge0$. (3) has a proof without computation: the operator $T$ gains a factor
$2^{-1/2}$ in $L^2$ on Walsh levels $\ge2$ and is bounded on $L^\infty$, and near $q=2$ the affine part of $g$ is treated by a Taylor expansion.

\emph{Credit.} The bound $\frac\pi2$ for $\nabla\Delta^{-1}$ on $L^\infty$ is due to \cite{BELP,ILHV}; the duality between gradient estimates and
fields with prescribed divergence is that of \cite{INV} (martingale differences) and, for $p=1$, of \cite{HW} (integrated semigroup).

\noindent\emph{Still open:} $c_p$ and $T_p$ for $1<p<\frac43$. Numerically the value $1$ persists down to $p_*\approx1.1156$. By the same
argument, inequality (2) for $q=6$ or $q=8$ would give $c_p=T_p=1$ on $[\frac65,2]$ or $[\frac87,2]$.
\end{quote}
```
"What remains open" in Section 2 of the sheet should then read: "$c_p$ and $T_p$ for $1<p<\frac43$; at $p=1$ the value awaits validation of the 2026 claims."
A sentence for "Previous results": "P. Durcik, P. Ivanisvili, J. Roos \cite{DIR} state that the best constant $C_p$ in $\|\nabla f\|_p\ge C_p\|f-\E f\|_p$ is unknown except for $p=2$, and prove that it is $1$ for $\{0,1\}$-valued $f$ and $p\ge1.00114$."

### 11.2 N205, additions
Status line: "$\kappa_p=1$ for every $p\in[\frac43,2]$, in all dimensions, so $s_{p'}$ is not sharp near $p=2$, not even to first order; open: $1<p<\frac43$."
New item: 
```latex
\item[(vii)] \emph{The cube, uniformly in the dimension} (third pass). $\kappa_p=1$ for every $p\in[\frac43,2]$: for all $n$, all
$f:\{-1,1\}^n\to\R$ and all $p\in[\frac43,2]$, $\E|f|^p-|\E f|^p\le\E|\nabla f|^p$, with equality for $p<2$ only for constants and multiples of one
coordinate. Hence $\kappa_p\ne s_{p'}$ and $(1-\kappa_p)/(1-s_{p'})=0$ for $\frac43\le p<2$: both forms of the question near $p=2$ have a negative answer.
The Gaussian inequality of (vi) also holds for all $p\in[\frac43,2]$. The proof is given on the sheet of N207.
```
"Still open" should read: "the value of $\kappa_p$ for $1<p<\frac43$; numerically $\kappa_p=1$ for $p\ge1.12$."

### 11.3 Bibliography entries to add (data checked on the arXiv listing pages, 21 December 2026)
```latex
\bibitem{DIR} P.~Durcik, P.~Ivanisvili, J.~Roos, \emph{Sharp isoperimetric inequalities on the Hamming cube near the critical exponent}, arXiv:2407.12674.
```
The other works (\cite{INV}, \cite{BELP}, \cite{ILHV}, \cite{HW}) are already on the sheet of N207.
