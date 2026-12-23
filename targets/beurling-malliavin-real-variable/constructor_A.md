Curated by Paata Ivanisvili

# N151 (P038-Q2): a real-variable proof of the Beurling–Malliavin energy theorem

Constructor A. Started 22:25 PT, 21 December 2026. Times and md5 of the final version: see `MAIN_READY.txt`.

**Status: PROVED.** The energy theorem of Beurling and Malliavin (finite logarithmic integral $L(\Omega)$ and finite energy $E(\Omega/x)$ imply, for every
$\sigma>0$, nonzero functions in $L^p_\omega$, $1\le p<\infty$, with spectrum of width $\le\sigma$, and full admissibility of every regularized majorant
$\omega_\varepsilon$) is proved completely by the two-step real-variable scheme of Mashreghi, Nazarov and Havin [MNH]: first a majorant $\Omega_1$ whose
Hilbert transform is controlled, then an admissibility test. The change that makes the scheme work is that the Hilbert transform of the majorant is
controlled **from one side only**: $(h\Omega_1)'\ge-\eta$. (By the first pass of this project a bound from above is impossible for some weights of
finite energy.) The majorant is given by an explicit construction (dyadic cells, a finite recursion in each cell, logarithmic caps), and $f$ by the formula of
[MNH]. No analytic or harmonic function, no Green function, capacity, harmonic measure or maximum principle, no Dirichlet integral, no extremal
problem and no weak-compactness argument is used in the main proof; the finiteness of $E(\Omega/x)$ enters only through the differences $\Delta_Q$ of averages of $\Omega$ over
the halves of dyadic intervals $Q$: through $\sum_Q\Delta_Q^2$ and one Cauchy–Schwarz inequality on a finite dyadic tree. A second, shorter and non-constructive proof of the majorant step (duality) is given in Section 5. **Not claimed:** the theorem itself is classical;
the scheme "one-sided majorant + one-sided test" is known in complex-analytic form (Section 7); nothing is claimed about $\omega$ itself for $p=\infty$, where the
theorem is false without regularization.

---

## 1. Claims

**Notation.** $dP(x)=\dfrac{dx}{\pi(1+x^2)}$; $L^1(P)=L^1(\mathbb R,dP)$. $\hat f(\xi)=\int f(x)e^{-2\pi ix\xi}dx$; the spectrum of $f\in L^2(\mathbb R)$ is
$\operatorname{supp}\hat f$. $P_\varepsilon(s)=\dfrac{\varepsilon}{\pi(s^2+\varepsilon^2)}$, $\varepsilon>0$.
$$Hf(x)=\frac1\pi\,\mathrm{p.v.}\!\int\frac{f(t)}{x-t}\,dt\ \ (f\in L^2),\qquad
hf(x)=\frac1\pi\,\mathrm{p.v.}\!\int f(t)\Big(\frac1{x-t}+\frac t{1+t^2}\Big)dt\ \ (f\in L^1(P)\cap L^2_{loc}).$$
For a measurable $\Omega:\mathbb R\to[0,\infty)$ put $\omega=e^{-\Omega}$, $\omega_\varepsilon=e^{-P_\varepsilon*\Omega}$, $L(\Omega)=\int\Omega\,dP$ and, for
$k(x)=\Omega(x)/x$, $E(k)=\iint_{\mathbb R\times\mathbb R}\big(\frac{k(x)-k(y)}{x-y}\big)^2dx\,dy$.

*One-sided condition.* For $u\in L^1(P)\cap L^2_{loc}(\mathbb R)$ and $\eta\ge0$ we write $(hu)'\ge-\eta$ if $x\mapsto hu(x)+\eta x$ coincides a.e. with a nondecreasing
function. (No upper bound of any kind is meant: the derivative of this function is an arbitrary positive Radon measure.)

*Dyadic cells.* Blocks are the intervals $J=[2^j,2^{j+1})$ and $J=[-2^{j+1},-2^j)$, $j=0,1,2,\dots$; $|J|=2^j$. The cells of an interval $I_0$ are the intervals obtained from
$I_0$ by repeated halving ($I_0$ included). For $\Omega\in L^1(I_0)$ and a cell $I$ with halves $I',I''$: $\langle\Omega\rangle_I=|I|^{-1}\int_I\Omega$,
$\Delta_I=\frac12|\langle\Omega\rangle_{I'}-\langle\Omega\rangle_{I''}|$, $e_I=\big(\sum_{Q\subseteq I}\Delta_Q^2\big)^{1/2}\in[0,\infty]$ (sum over all cells $Q\subseteq I$).

> **Theorem A (energy theorem).** Let $\Omega\ge0$ be measurable, $L(\Omega)<\infty$ and $E(\Omega/x)<\infty$. Let $\sigma>0$, $1\le q<\infty$, $M\ge1$. There is
> $f\in L^2(\mathbb R)$, $f\ne0$, with spectrum in $[0,\sigma]$ such that
> (i) $\int_{\mathbb R}|f|^p\,\omega^{-p}\,dx<\infty$ for every $p\in[1,q]$;
> (ii) for every $\varepsilon>0$ there is $C_\varepsilon<\infty$ with $|f(x)|\le C_\varepsilon(1+|x|)^{-M}\,\omega_\varepsilon(x)$ for a.e. $x$.
>
> **Theorem B (explicit one-sided majorant).** There is an absolute constant $C_4$ with the following property. Let $\Omega\ge0$ be measurable on
> $\{|x|\ge1\}$, $\int_{|x|\ge1}\Omega\,x^{-2}dx<\infty$, and, with $k=\Omega/x$, $E_1(k):=\iint_{|x|,|y|\ge1}\big(\frac{k(x)-k(y)}{x-y}\big)^2dx\,dy<\infty$. Let $\eta>0$ and let numbers
> $\kappa_j\in(0,1)$, $j\ge0$, be given. Then there are $N\in\mathbb N$, a partition $\mathcal L$ of $(-\infty,-2^N)\cup[2^N,\infty)$ into cells of blocks, and a continuous function
> $\Omega_1:\mathbb R\to[0,\infty)$, given by an explicit formula, such that
> (1) if $I\in\mathcal L$ lies in a block $J$ with $|J|=2^j$, then $|I|\le\kappa_j$, $e_I\le\kappa_j$ and $\Omega_1\ge\langle\Omega\rangle_I$ on $I$;
> (2) $\Omega_1\in L^1(P)$;
> (3) $h\Omega_1$ is locally Lipschitz and $(h\Omega_1)'\ge-C_4\eta$ a.e.
>
> **Theorem C (one-sided admissibility test).** Let $u\ge0$, $u\in L^1(P)\cap L^2_{loc}(\mathbb R)$, $\eta\ge0$ and $(hu)'\ge-\eta$. Let $\sigma>\eta/\pi$ and $M\ge1$. There is
> $f\in L^2(\mathbb R)$ with $|f|>0$ a.e. and spectrum in $[0,\sigma]$ such that
> (a) for every $\varepsilon>0$ there is $C_\varepsilon<\infty$ with $|f(x)|\le C_\varepsilon(1+|x|)^{-M}e^{-P_\varepsilon*u(x)}$ for a.e. $x$;
> (b) $\int_{\mathbb R}|f|^p\,e^{p\theta u}\,(1+|x|)^M\,dx<\infty$ for all $p\ge1$ and $\theta\in[0,1]$ with $p\theta<1$.
>
> **Corollary D (Theorem BM1).** If $\Omega\ge0$ is Lipschitz on $\mathbb R$ and $L(\Omega)<\infty$, then for every $\sigma>0$ there is $f\in L^2(\mathbb R)$, $f\ne0$, with spectrum in $[0,\sigma]$ and
> $|f|\le e^{-\Omega}$ a.e.
>
> **Theorem B′ (majorant by duality).** There is an absolute constant $C_5$ such that, if $\Omega\ge0$ is measurable, $\Omega=0$ a.e. on $[-1,1]$, $\int\Omega x^{-2}dx<\infty$, $E(k)<\infty$ ($k=\Omega/x$) and
> $\eta:=C_5\big(\int\Omega x^{-2}dx+E(k)^{1/2}\big)$, then there is $u\in L^1(P)\cap L^2_{loc}$ with $u\ge\Omega$ a.e., $(hu)'\ge-\eta$ and $\int u\,dP\le\int\Omega\,dP+\eta$.

Theorem A(i) is the case $1\le p<\infty$ of the theorem of Beurling and Malliavin quoted in [MNH, §3.4], and A(ii) is the case $p=\infty$ (divide $f$ by $C_\varepsilon$).

**Tools used.** (T1) $H$ is an isometry of $L^2(\mathbb R)$ with $\widehat{Hf}(\xi)=-i\,\mathrm{sgn}(\xi)\hat f(\xi)$, $H^2=-1$, $\int Hf\,g=-\int f\,Hg$, and for $f\in L^2$ the principal value exists a.e. (T2) The
Vitali covering lemma. (T3) The Lebesgue differentiation theorem, Cauchy–Schwarz, Fubini. Section 5 uses in addition weak-* compactness of the ball of measures on a compact space.
Everything else, including the facts about $h$ and about "outer functions", is proved below from (T1). Letters $C,C',c$ denote absolute positive constants unless a dependence is indicated; they may change from line to line.
$C_\rho,C_3,C_4,C_5$ are fixed absolute constants.

## 2. Claim ledger

| # | Claim | Status | Where |
|---|---|---|---|
| 1 | (H1)–(H6): facts on $H$, $h$, outer functions, the logarithmic cap $\Phi$ | [proved] from (T1) | 3.1 |
| 2 | Lemma 1: $u\ge P_\varepsilon*u-\eta\varepsilon+\frac1\pi\int_0^\varepsilon\mu(x-r,x+r)\frac{dr}r$ | [proved] | 3.2 |
| 3 | Lemma 2: $\int_n^{n+1}e^{qg}\le C_q(1+\mu([n-1,n+2])^2)$, $q<1$ | [proved] | 3.2 |
| 4 | Theorem C | [proved] | 3.3 |
| 5 | Lemma 3 (dyadic energies, exponential integrability), Lemma 4 (tree lemma) | [proved] | 4.1 |
| 6 | Theorem B | [proved] | 4.2 |
| 7 | Theorem A | [proved] from B and C (Section 4.3); second proof from B′ and C (Section 5.4) | 4.3, 5.4 |
| 8 | Corollary D | [proved] from B and C | 4.4 |
| 9 | Theorem B′ | [proved] | 5 |
| 10 | The "missing lemma" (QN) of the sheet | [proved], a by-product (Remark 2 in 4.5) | 4.5 |
| 11 | Sanity check of Lemma 4 and of the bound (4.5) on random data | [numerical], not used | 4.5 |

---

## 3. The one-sided test

### 3.1. Facts about $H$ and $h$

**(H1)** For $\phi\in C_c^\infty(\mathbb R)$ put $|D|\phi:=(H\phi)'=H(\phi')$. Integration by parts in the principal value gives
$$|D|\phi(x)=\frac1\pi\,\mathrm{p.v.}\!\int\frac{\phi(x)-\phi(t)}{(x-t)^2}dt,\qquad |D|\phi(x)=-\frac1\pi\int\frac{\phi(t)}{(x-t)^2}dt\quad(x\notin\operatorname{supp}\phi).\tag{3.1}$$
More generally let $\phi\in C^2(\mathbb R)$ with $|\phi^{(i)}(t)|\le B(1+|t|)^{-2-i}$, $i=0,1,2$. Then $\phi,\phi'\in L^2$, $|D|\phi:=H(\phi')=(H\phi)'$ is given by the first formula, and
$\big||D|\phi(x)\big|\le CB(1+x^2)^{-1}$. Indeed $|D|\phi(x)=\frac1\pi\int_0^\infty\frac{2\phi(x)-\phi(x+r)-\phi(x-r)}{r^2}dr$. For $|x|\le2$ this is $\le C(\sup|\phi''|+\sup|\phi|)$. For $|x|>2$ the part $r<|x|/2$ is
$\le C|x|\sup_{|s-x|<|x|/2}|\phi''(s)|\le CB|x|^{-3}$, and the part $r>|x|/2$ is $\le C|x|^{-1}|\phi(x)|+Cx^{-2}\|\phi\|_1\le CBx^{-2}$.

**(H2)** Let $v\in L^1(P)\cap L^2_{loc}$ and $T\ge1$. For a.e. $|x|<T$
$$hv(x)=H(v1_{[-2T,2T]})(x)+\frac1\pi\int_{|t|\le2T}\frac{t\,v(t)}{1+t^2}dt+\frac1\pi\int_{|t|>2T}v(t)\,\frac{1+xt}{(x-t)(1+t^2)}dt,\tag{3.2}$$
because $\frac1{x-t}+\frac t{1+t^2}=\frac{1+xt}{(x-t)(1+t^2)}$. In the last integral $|x-t|\ge|t|/2$, so $\big|\frac{1+xt}{x-t}\big|\le4T$, and this integral is a smooth function of $x\in(-T,T)$, bounded by
$4T\|v\|_{L^1(P)}$. Consequences:

* (i) $hv$ exists a.e. and lies in $L^2_{loc}$; if $v_n\to v$ in $L^1(P)$ and in $L^2_{loc}$, then $hv_n\to hv$ in $L^2_{loc}$.
* (ii) $\int hv\,\phi'\,dx=-\int v\,|D|\phi\,dx$ for $\phi\in C_c^\infty$. (Take $\operatorname{supp}\phi\subset(-T,T)$; use $\int Hf\,g=-\int fHg$ for the first term of (3.2), $\int\phi'=0$ for the constants, Fubini for the last term.)
* (iii) So the distribution $(hv+\eta x)'$ is $\phi\mapsto\int v|D|\phi+\eta\int\phi$. Hence $(hv)'\ge-\eta$ if and only if $\int v|D|\phi\,dx\ge-\eta\int\phi\,dx$ for all $0\le\phi\in C_c^\infty$, and then, with $\mu$ the positive
 Radon measure that is the derivative of the nondecreasing function $hv+\eta x$,
$$\int v\,|D|\phi\,dx=\int\phi\,d\mu-\eta\int\phi\,dx\qquad(\phi\in C_c^\infty).\tag{3.3}$$
* (iv) In the situation of (iii), $\mu([n-1,n+2])\le C(1+n^2)\big(\eta+\|v\|_{L^1(P)}\big)$ for $n\in\mathbb Z$. (Take $\phi=\chi_0(\cdot-n)$ with $0\le\chi_0\in C_c^\infty$, $\chi_0\ge1$ on $[-1,2]$, use
 $\big||D|\chi_0(x)\big|\le C(1+x^2)^{-1}$ and $1+x^2\le2(1+n^2)(1+(x-n)^2)$.)

**(H3)** *Inversion.* If $s\in L^2(P)$ is real, then $hs\in L^2(P)$ and $h(hs)=-s+\int s\,dP$ a.e.
*Proof.* Since $\frac{x+i}{(x-t)(t+i)}=\frac1{x-t}+\frac t{1+t^2}-\frac i{1+t^2}$, for $f\in L^2(P)$ (then $f/(t+i)\in L^2(dx)$)
$$hf(x)=(x+i)\,H\Big[\frac f{t+i}\Big](x)+i\int f\,dP .\tag{3.4}$$
So $\|hf\|_{L^2(P)}\le2\|f\|_{L^2(P)}$. The function $\frac1{t+i}=-i\int_0^\infty e^{-s+ist}ds$ has spectrum in $[0,\infty)$, where $H$ acts as multiplication by $-i$; so $H[\frac1{t+i}]=\frac{-i}{x+i}$. Apply (3.4) twice, with $c=\int s\,dP$,
$c'=\int hs\,dP$: $h(hs)=(x+i)H\big[H[\frac s{t+i}]+\frac{ic}{t+i}\big]+ic'=-s+c+ic'$. The left side is real, so $c'=0$. ∎

**(H4)** Let $K\ge1$, $\gamma_K(x)=\log(x^2+K^2)$. Then $(h\gamma_K)'(x)=-\frac{2K}{x^2+K^2}$, and $e^{-\gamma_1-ih\gamma_1}=c_0(1-ix)^{-2}$ with a constant $|c_0|=1$.
*Proof.* $\frac1{K-ix}=\int_0^\infty e^{-Ks+isx}ds$ has spectrum in $[0,\infty)$, and $\frac1{K-ix}=\frac K{x^2+K^2}+i\frac x{x^2+K^2}$; since also $g+iHg$ has spectrum in $[0,\infty)$ for real $g\in L^2$, and a real function with spectrum in $[0,\infty)$ vanishes,
$$H\Big[\frac K{x^2+K^2}\Big]=\frac x{x^2+K^2},\qquad H\Big[\frac x{x^2+K^2}\Big]=-\frac K{x^2+K^2}.\tag{3.5}$$
By (H2)(ii) and an integration by parts ($\gamma_KH\phi\to0$ at infinity), $\int h\gamma_K\,\phi'=-\int\gamma_K(H\phi)'=\int\gamma_K'H\phi=-\int H(\gamma_K')\phi$, so $(h\gamma_K)'=H(\gamma_K')=H\big[\frac{2x}{x^2+K^2}\big]=-\frac{2K}{x^2+K^2}$. For $K=1$: $h\gamma_1=-2\arctan x+c$, and
$1-ix=(1+x^2)^{1/2}e^{-i\arctan x}$. ∎

**(H5)** *Outer functions.* Let $F\in L^1(P)\cap L^2_{loc}$ be real with $e^F\in L^2(\mathbb R)$. Then $e^{F+ihF}$ has spectrum in $[0,\infty)$.
*Proof.* Let $\mathcal H=\{f\in L^2:\operatorname{spec}f\subset[0,\infty)\}$, a closed subspace. The product of $f\in\mathcal H$ and $g\in\mathcal H\cap L^\infty$ is in $\mathcal H$ (its Fourier transform is the convolution of two $L^2$ functions supported in $[0,\infty)$). Put $\varrho=(1-ix)^{-2}$; $\varrho\in\mathcal H\cap L^\infty$.
*Step 1: $G\in C_c^\infty$ real.* $w=G+iHG\in\mathcal H\cap L^\infty$ and $hG=HG+\mathrm{const}$. The series $e^w\varrho=\sum_nw^n\varrho/n!$ converges in $L^2$ and its terms are in $\mathcal H$. So $e^{G+ihG}\varrho\in\mathcal H$.
*Step 2: $G\in L^\infty$ real.* Take real $G_l\in C_c^\infty$, $|G_l|\le\|G\|_\infty$, $G_l\to G$ a.e. By (3.4) $hG_l\to hG$ in $L^2(P)$, so a.e. for a subsequence, and $e^{G_l+ihG_l}\varrho\to e^{G+ihG}\varrho$ in $L^2$ by dominated convergence. So $e^{G+ihG}\varrho\in\mathcal H$.
*Step 3.* For $n\ge1$ let $G_n=\max(-n,\min(n,F+\gamma_1))$ and $F_n=G_n-\gamma_1$. By (H4) $e^{F_n+ihF_n}=c_0\,e^{G_n+ihG_n}\varrho\in\mathcal H$. As $n\to\infty$, $F_n\to F$ a.e. and $|F_n|\le|F|+2\gamma_1$, so $F_n\to F$ in $L^1(P)$ and in $L^2_{loc}$, and $hF_n\to hF$ a.e. for a subsequence by (H2)(i).
Moreover $e^{F_n}\le e^F+e^{-n-\gamma_1}\le e^F+(1+x^2)^{-1}\in L^2$. By dominated convergence $e^{F_n+ihF_n}\to e^{F+ihF}$ in $L^2$. ∎

**(H6)** *The logarithmic cap.* Fix an even $\chi\in C_c^\infty(-2,2)$, $0\le\chi\le1$, $\chi=1$ on $[-1,1]$, and let $\Phi(x)=\chi(x)\log\frac4{|x|}$. So $\Phi\ge0$, $\operatorname{supp}\Phi\subset[-2,2]$, $\Phi\in L^1$. There is a bounded continuous function $\rho$ with $|\rho(x)|\le C_\rho(1+x^2)^{-1}$ such that for every bounded
measurable $m$ with compact support and every $r>0$ the function $\Phi_r*m$, $\Phi_r(x)=\Phi(x/r)$, is continuous with compact support, $H(\Phi_r*m)$ is Lipschitz, and
$$\big(H(\Phi_r*m)\big)'=\pi m-\rho_r*m\ \text{ a.e.},\qquad\rho_r(x)=\tfrac1r\rho\big(\tfrac xr\big).\tag{3.6}$$
*Proof.* By scaling ($\Phi_r*m(x)=r(\Phi*m(r\,\cdot))(x/r)$) let $r=1$. In $L^2$: $(\Phi*m)'(x)=-\mathrm{p.v.}\int\frac{\chi(x-t)}{x-t}m(t)dt+(g_1*m)(x)=-\pi Hm+(g_1+g_2)*m$, where $g_1=\chi'\log\frac4{|\cdot|}\in C_c^\infty$ and $g_2(x)=\frac{1-\chi(x)}x$. Since $g_1+g_2$ and its derivative are in $L^2$, so are
$\rho:=-H(g_1+g_2)$ and $\rho'$, and $\rho$ is bounded and continuous. Applying $H$ and $H^2=-1$ gives (3.6). For $|x|\ge3$, (3.1) applied to $\Phi*\psi$ with $\psi$ a narrow mollifier gives $\rho(x)=\frac1\pi\int\frac{\Phi(t)}{(x-t)^2}dt\le Cx^{-2}$. ∎

(The formal meaning of (3.6): $h\Phi$ jumps by $\pi$ at $0$ and otherwise decreases at a rate $\le C_\rho$.)

### 3.2. Two lemmas

**Lemma 1.** Let $u\in L^1(P)\cap L^2_{loc}$, $\eta\ge0$, $(hu)'\ge-\eta$, and let $\mu$ be the measure in (3.3). Let $\varepsilon>0$. At every Lebesgue point $x$ of $u$
$$u(x)\ \ge\ P_\varepsilon*u(x)-\eta\varepsilon+\frac1\pi\int_0^\varepsilon\mu\big((x-r,x+r)\big)\frac{dr}r .\tag{3.7}$$

*Proof.* Let $G(s)=\int_0^\varepsilon P_y(s)\,dy=\frac1{2\pi}\log\big(1+\frac{\varepsilon^2}{s^2}\big)$, let $\psi_\tau\ge0$ be an even $C^\infty$ mollifier supported in $(-\tau,\tau)$, $0<\tau<1$, and $g_\tau=G*\psi_\tau$. Then $g_\tau\in C^\infty$ is positive and even, $\int g_\tau=\varepsilon$, and $|g_\tau^{(i)}(s)|\le C_{\varepsilon,\tau}(1+|s|)^{-2-i}$ for
$i=0,1,2$. By (3.5) $HP_y(s)=\frac s{\pi(s^2+y^2)}$, and a direct computation gives $(HP_y)'=\frac{y^2-s^2}{\pi(s^2+y^2)^2}=-\partial_yP_y$. Hence
$$|D|g_\tau=-\int_0^\varepsilon\partial_y(P_y*\psi_\tau)\,dy=\psi_\tau-P_\varepsilon*\psi_\tau .\tag{3.8}$$
*(3.3) holds for $\phi(t)=g_\tau(x-t)$.* Let $\beta\in C_c^\infty$ be even, $0\le\beta\le1$, $\beta=1$ on $[-1,1]$, nonincreasing in $|t|$, and $\phi_T=\beta(\cdot/T)\phi$, $T\ge1$. The functions $\phi_T$ satisfy the bounds in (H1) with a constant $B$ independent of $T$; so $\big||D|\phi_T\big|\le C(1+t^2)^{-1}$ uniformly in $T$, and $|D|\phi_T\to|D|\phi$ pointwise. Let
$T\to\infty$ in (3.3) for $\phi_T$: dominated convergence on the left, monotone convergence on the right.
So, by (3.8), $u*\psi_\tau(x)-P_\varepsilon*u*\psi_\tau(x)=\int g_\tau(x-t)\,d\mu(t)-\eta\varepsilon$. Let $\tau\to0$. At a Lebesgue point the left side tends to $u(x)-P_\varepsilon*u(x)$; on the right $g_\tau(s)\to G(s)$ for every $s$ (with $G(0)=+\infty$), so by Fatou's lemma $u(x)-P_\varepsilon*u(x)\ge\int G(x-t)\,d\mu(t)-\eta\varepsilon$. Finally
$G(s)\ge\frac1\pi\log^+\frac\varepsilon{|s|}$ and $\int\log^+\frac\varepsilon{|x-t|}d\mu(t)=\int_0^\varepsilon\mu((x-r,x+r))\frac{dr}r$. ∎

**Lemma 2.** Let $\mu$ be a positive measure on $\mathbb R$, $n\in\mathbb Z$, $a=\mu([n-1,n+2])<\infty$, and $g(x)=\int_0^1\min\big\{1,\tfrac1\pi\mu((x-r,x+r))\big\}\frac{dr}r$. For $0\le q<1$: $\int_n^{n+1}e^{qg}dx\le C_q(1+a^2)$.

*Proof.* Let $\lambda\ge2$, $x\in[n,n+1]$, $g(x)>\lambda$. If $\mu((x-r,x+r))\le\pi e^{\lambda/2-1}r^{1/2}$ held for all $r\in(0,1)$, then with $r_0=e^{2-\lambda}\le1$ we would have $g(x)\le\int_0^{r_0}e^{\lambda/2-1}r^{-1/2}dr+\int_{r_0}^1\frac{dr}r=2+(\lambda-2)=\lambda$. So there is $r_x\in(0,1)$ with
$r_x<e^{2-\lambda}\mu((x-r_x,x+r_x))^2$. By the Vitali covering lemma there are disjoint intervals $B_i=(x_i-r_i,x_i+r_i)$, $r_i=r_{x_i}$, such that the intervals $5B_i$ cover $\{x\in[n,n+1]:g>\lambda\}$. So $|\{x\in[n,n+1]:g>\lambda\}|\le10\sum r_i\le10e^{2-\lambda}\sum\mu(B_i)^2\le10e^{2-\lambda}a^2$, and
$\int_n^{n+1}e^{qg}\le e^{2q}+\int_2^\infty qe^{q\lambda}\,10e^{2-\lambda}a^2\,d\lambda$. ∎

### 3.3. Proof of Theorem C

Let $\mu$ be the measure in (3.3) for $u$. Let $C_3$ be the absolute constant in (3.11) below, put $A_0=\frac12(C_3+M+6)$ and choose $K\ge1$ with $\eta+2A_0/K<\pi\sigma$. Let
$$u_0=u+A_0\gamma_K\ge0,\qquad \mu_0=\mu+\Big(\pi\sigma-\eta-\frac{2A_0K}{x^2+K^2}\Big)dx .$$
The density in brackets is positive and $\le\pi\sigma$. By (H4), $hu_0+\pi\sigma x$ coincides a.e. with a nondecreasing right-continuous function $\varphi$ with derivative $\mu_0$. In particular Lemma 1 applies to $u_0$ with $\pi\sigma$ in place of $\eta$ and $\mu_0$ in place of $\mu$.

**Step 1 (definition).** Put $n(x)=\lfloor\varphi(x)/\pi\rfloor$ (nondecreasing, integer valued), $s=\varphi-\pi n-\frac\pi2\in[-\frac\pi2,\frac\pi2)$, and
$$F=-u_0-hs,\qquad f=e^{F+ihF}.$$
By (H3) $hs\in L^2(P)$, so $F\in L^1(P)\cap L^2_{loc}$, and with $c=\int s\,dP$, a.e.,
$$hF=-hu_0-h(hs)=-(\varphi-\pi\sigma x)+s-c=\pi\sigma x-\pi n(x)-\tfrac\pi2-c.\tag{3.9}$$

**Step 2 (upper bound for $-hs$).** For a.e. $x$ the principal value $hs(x)$ exists. The part $|t-x|\ge1$ of the integral is at most
$$\frac12\int_{|t-x|\ge1}\Big|\frac{1+xt}{(x-t)(1+t^2)}\Big|dt\le C\log(2+|x|)\tag{3.10}$$
in absolute value. (For $|x|\le1$ it is $\le C$. For $|x|>1$: on $1\le|t-x|\le2|x|$ use $\frac1{|x-t|}+\frac{|t|}{1+t^2}$; on $|t-x|>2|x|$ one has $|t|>|x|$ and $|x-t|\ge\frac23|t|$, so the integrand is $\le\frac32\frac{1+|x||t|}{|t|(1+t^2)}$, with integral $\le C$.) The term $\frac1\pi\int_{|t-x|<1}s(t)\frac t{1+t^2}dt$ is bounded. The rest of $-hs(x)$ is
$\lim_{\delta\to0}\frac1\pi\int_\delta^1\frac{s(x+r)-s(x-r)}rdr$. For all but countably many $r$, $s(x+r)-s(x-r)=\mu_0((x-r,x+r))-\pi(n(x+r)-n(x-r))\le\mu_0((x-r,x+r))$, and $s(x+r)-s(x-r)\le\pi$. Hence for a.e. $x$
$$-hs(x)\le\frac1\pi\int_0^1\min\big\{\pi,\mu_0((x-r,x+r))\big\}\frac{dr}r+C_3\log(2+|x|).\tag{3.11}$$

**Step 3 (proof of (a)).** Let $\varepsilon>0$. By (3.7) for $u_0$ and (3.11), for a.e. $x$ (where $u_0(x)<\infty$, so that $\int_0^\varepsilon\mu_0((x-r,x+r))\frac{dr}r<\infty$)
$$F(x)\le-P_\varepsilon*u_0(x)+\pi\sigma\varepsilon-\frac1\pi\int_0^\varepsilon\mu_0((x-r,x+r))\frac{dr}r+\frac1\pi\int_0^1\min\{\pi,\mu_0((x-r,x+r))\}\frac{dr}r+C_3\log(2+|x|)$$
$$\le-P_\varepsilon*u_0(x)+\pi\sigma\varepsilon+\log^+\tfrac1\varepsilon+C_3\log(2+|x|).$$
Moreover $P_\varepsilon*\gamma_K\ge\gamma_K-C_{\varepsilon,K}$: for $|x|\ge1$ and $|t|\le|x|/2$ we have $\gamma_K(x-t)\ge\gamma_K(x)-\log4$, while $\int_{|t|>|x|/2}P_\varepsilon\le\frac{4\varepsilon}{\pi|x|}$ and $\gamma_K(x)/|x|$ is bounded on $|x|\ge1$; for $|x|<1$ it is trivial, since $\gamma_K\ge0$. As $x^2+K^2\ge\frac18(2+|x|)^2$ and $2A_0=C_3+M+6$,
$$|f(x)|=e^{F(x)}\le C(2+|x|)^{C_3}(x^2+K^2)^{-A_0}e^{-P_\varepsilon*u(x)}\le C'(2+|x|)^{-M-6}e^{-P_\varepsilon*u(x)},\tag{3.12}$$
with constants depending on $\varepsilon,\sigma,K,M$. This is (a); since $u\ge0$, it shows $e^F\in L^2\cap L^\infty$.

**Step 4 (spectrum).** By (H5) $f\in L^2$ has spectrum in $[0,\infty)$, and $|f|=e^F>0$ a.e. By (3.9) $f^2=|f|^2e^{2ihF}=c_1|f|^2e^{2\pi i\sigma x}$ with $|c_1|=1$ (here it is used that $n$ is integer valued). Dividing by $f$, $f=c_1\bar f\,e^{2\pi i\sigma x}$. The spectrum of $\bar f$ is in $(-\infty,0]$, so the spectrum of $f$ is in $(-\infty,\sigma]$. Hence $\operatorname{spec}f\subset[0,\sigma]$.

**Step 5 (proof of (b)).** Let $p\ge1$, $0\le\theta\le1$, $p\theta<1$, and write $m(r)=\mu((x-r,x+r))$. By (3.7) for $u$ with $\varepsilon=1$ and $P_1*u\ge0$: $u(x)\ge-\eta+\frac1\pi\int_0^1m(r)\frac{dr}r$. Since $\mu_0\le\mu+\pi\sigma dx$, (3.11) gives $-hs(x)\le\frac1\pi\int_0^1\min\{\pi,m(r)\}\frac{dr}r+2\sigma+C_3\log(2+|x|)$. Therefore, for a.e. $x$,
$$pF+p\theta u=-p(1-\theta)u-pA_0\gamma_K-p\,hs\le C_p-pA_0\gamma_K+pC_3\log(2+|x|)+\frac p\pi\int_0^1\big[\min\{\pi,m(r)\}-(1-\theta)m(r)\big]\frac{dr}r .$$
The bracket is $\le\theta\min\{\pi,m(r)\}$ (for $m\le\pi$ it equals $\theta m$; for $m>\pi$ it is $<\pi-(1-\theta)\pi$). So with $g$ from Lemma 2
$$|f|^pe^{p\theta u}\le C(2+|x|)^{-p(M+6)}e^{p\theta g(x)}\le C(2+|x|)^{-M-6}e^{p\theta g(x)}.$$
By Lemma 2 with $q=p\theta<1$ and (H2)(iv), $\int_n^{n+1}|f|^pe^{p\theta u}(1+|x|)^Mdx\le C(1+|n|)^{-6}\big(1+\mu([n-1,n+2])^2\big)\le C'(1+|n|)^{-2}$. Sum over $n$. ∎

---

## 4. The explicit majorant and the energy theorem

### 4.1. Two lemmas on dyadic trees

**Lemma 3.** Let $I_0$ be a bounded interval, $\Omega\in L^1(I_0)$ real, and $I$ a cell of $I_0$.
(i) $e_I^2\le\frac12\iint_{I\times I}\big(\frac{\Omega(x)-\Omega(y)}{x-y}\big)^2dx\,dy$.
(ii) If $e_I<\infty$, then $\frac1{|I|}\int_Ie^{\lambda(\Omega-\langle\Omega\rangle_I)}dx\le e^{\lambda^2e_I^2/2}$ for every $\lambda\in\mathbb R$.

*Proof.* (i) For a cell $Q$ with halves $Q',Q''$, by Cauchy–Schwarz and $|x-y|\le|Q|=2|Q'|$: $\Delta_Q^2\le\frac14\cdot\frac4{|Q|^2}\iint_{Q'\times Q''}(\Omega(x)-\Omega(y))^2\le\iint_{Q'\times Q''}\big(\frac{\Omega(x)-\Omega(y)}{x-y}\big)^2$. The sets $Q'\times Q''$ and $Q''\times Q'$, over all cells $Q\subseteq I$, are pairwise disjoint subsets of $I\times I$.
(ii) Let $\Omega_n$ be the function equal to $\langle\Omega\rangle_Q$ on every cell $Q\subseteq I$ with $|Q|=2^{-n}|I|$. On such a $Q$, $\Omega_{n+1}=\langle\Omega\rangle_Q\pm\Delta_Q$ on the two halves; since $\cosh t\le e^{t^2/2}$, $\frac1{|Q|}\int_Qe^{\lambda\Omega_{n+1}}\le e^{\lambda\langle\Omega\rangle_Q+\lambda^2\Delta_Q^2/2}$. By induction
$\int_I\exp\big(\lambda\Omega_n-\frac{\lambda^2}2\sum_{Q\ni x,|Q|>2^{-n}|I|}\Delta_Q^2\big)dx\le|I|e^{\lambda\langle\Omega\rangle_I}$. The sum in the exponent is $\le e_I^2$ and $\Omega_n\to\Omega$ a.e.; use Fatou's lemma. ∎

**Lemma 4 (tree lemma).** Let $a$ be an interval, $n\ge0$, $T$ the set of cells $Q\subseteq a$ with $|Q|\ge2^{-n}|a|$, and call the cells of length $2^{-n}|a|$ leaves. For a nonnegative function $\mu$ on the leaves and $Q\in T$ let $\mu(Q)$ be the sum of $\mu$ over the leaves in $Q$. For every function $V\ge0$ on the leaves there is $\mu\ge0$ with
$$\sum_{Q\in T,\,Q\supseteq I}\mu(Q)\ \ge V(I)\ \text{ for every leaf }I,\quad\text{with equality if }\mu(I)>0 .\tag{4.1}$$
If $V(I)\le\sum_{Q\supseteq I}\beta_Q$ for every leaf $I$, with numbers $\beta_Q\ge0$, $Q\in T$, then $\mu(a)\le\big(\sum_{Q\in T}\beta_Q^2\big)^{1/2}$.

*Proof.* We show by induction on $n$: for every $s\ge0$ there is $\mu_s\ge0$ with $s+\sum_{Q\supseteq I}\mu_s(Q)\ge V(I)$, with equality if $\mu_s(I)>0$, and with total mass $M(s)$ a continuous nonincreasing function of $s$. For $n=0$ take $\mu_s=(V-s)^+$. Let $n\ge1$, and let $M',M''$ and $\mu'_s,\mu''_s$ be the objects for the two halves of $a$ (depth $n-1$). The equation
$m=M'(s+m)+M''(s+m)$ has exactly one solution $m=m(s)\ge0$, since $m-M'(s+m)-M''(s+m)$ is continuous, strictly increasing, $\le0$ at $m=0$ and unbounded. Let $\mu_s$ be $\mu'_{s+m}$ on the leaves of the first half and $\mu''_{s+m}$ on those of the second. Its mass is $m$, so the sum in (4.1) over $Q\supseteq I$ is $m$ plus the sum in the half that contains $I$, and the claim for $\mu_s$ follows from the induction
hypothesis with parameter $s+m$. If $s_1<s_2$ and $m(s_1)<m(s_2)$, then $m(s_2)=(M'+M'')(s_2+m(s_2))\le(M'+M'')(s_1+m(s_1))=m(s_1)$, a contradiction; so $m(s)$ is nonincreasing, and $s+m(s)$ is nondecreasing: if $s_1<s_2$ and $s_2+m(s_2)<s_1+m(s_1)$, then $m(s_2)=(M'+M'')(s_2+m(s_2))\ge(M'+M'')(s_1+m(s_1))=m(s_1)$, impossible. Hence $|m(s_1)-m(s_2)|\le|s_1-s_2|$ and $m(s)$ is continuous. Take $s=0$.
For the last claim, by (4.1) and the equality for $\mu(I)>0$,
$$\sum_{Q\in T}\mu(Q)^2=\sum_I\mu(I)\sum_{Q\supseteq I}\mu(Q)=\sum_I\mu(I)V(I)\le\sum_I\mu(I)\sum_{Q\supseteq I}\beta_Q=\sum_{Q\in T}\beta_Q\mu(Q)\le\Big(\sum\beta_Q^2\Big)^{1/2}\Big(\sum\mu(Q)^2\Big)^{1/2},$$
so $\mu(a)^2\le\sum_Q\mu(Q)^2\le\sum_Q\beta_Q^2$. ∎

(The recursion is a finite explicit algorithm. By the same induction $\mu$ has the least total mass among all measures on the leaves whose tree potential $\sum_{Q\supseteq I}\mu(Q)$ majorizes $V$; this is not used.)

### 4.2. Proof of Theorem B

**Step 1 (block energies).** For a block $J$: $|J|\le|x|\le2|J|$ on $J$. From $\Omega(x)-\Omega(y)=x(k(x)-k(y))+(x-y)k(y)$ and Lemma 3(i)
$$|J|^{-2}e_J^2\le4\iint_{J\times J}\Big(\frac{k(x)-k(y)}{x-y}\Big)^2dx\,dy+\frac1{|J|}\int_Jk^2 .$$
With $k_J$ the mean of $k$ on $J$, $\frac1{|J|}\int_Jk^2\le\frac2{|J|}\int_J(k-k_J)^2+2k_J^2\le\iint_{J\times J}\big(\frac{k(x)-k(y)}{x-y}\big)^2+2k_J^2$, because $\int_J(k-k_J)^2=\frac1{2|J|}\iint_{J\times J}(k(x)-k(y))^2$; and $|k_J|\le2\int_J\Omega x^{-2}dx$. Hence
$$\sum_J|J|^{-2}e_J^2\le5E_1(k)+8\Big(\int_{|x|\ge1}\frac\Omega{x^2}\Big)^2<\infty,\qquad\sum_J|J|^{-2}\int_J\Omega\le4\int_{|x|\ge1}\frac\Omega{x^2}<\infty .\tag{4.2}$$
($k\in L^2(J)$: for a.e. $y\in J$ the integral $\int_J(k(x)-k(y))^2dx$ is finite.)

**Step 2 (heavy cells).** For a cell $I$ of a block put $w(I)=\langle\Omega\rangle_I+e_I$. If $\hat I$ is the parent of $I$, then $w(I)\le2w(\hat I)$. Call $I$ *heavy* if $w(I)\ge\eta|I|$; let $\mathcal A_J$ be the set of maximal heavy cells of $J$ (they are disjoint). If $c$ is heavy, then either $\langle\Omega\rangle_c\ge\frac\eta2|c|$ and
$|c|^2\le\frac2\eta\int_c\Omega$, or $e_c\ge\frac\eta2|c|$ and $|c|^2\le\frac4{\eta^2}e_c^2$. Since $\sum_{c\in\mathcal A_J}e_c^2\le e_J^2$, (4.2) gives
$$s_J:=|J|^{-2}\sum_{c\in\mathcal A_J}|c|^2\le|J|^{-2}\Big(\frac2\eta\int_J\Omega+\frac4{\eta^2}e_J^2\Big),\qquad\sum_Js_J<\infty .\tag{4.3}$$
Fix $N$ with $\sum_{|J|\ge2^N}s_J\le2^{-12}$. From now on only blocks with $|J|\ge2^N$ are considered; for them every $c\in\mathcal A_J$ has $|c|\le2^{-6}|J|$.
*Outside the heavy cells $\Omega=0$ a.e.:* if $x\in J$ is a Lebesgue point of $\Omega$ in no heavy cell, then $\langle\Omega\rangle_I<\eta|I|$ for all cells $I\ni x$ of $J$, so $\Omega(x)=0$. If $\mathcal A_J=\emptyset$, put $F_J=0$ and subdivide $J$ into equal cells of length $\le\kappa_j$, which are put into $\mathcal L$. Let $\mathcal A_J\ne\emptyset$.

**Step 3 (regularized cells).** For $x\in\mathbb R$ let
$$\ell(x)=\ell_J(x)=\max_{c\in\mathcal A_J}\ell_c(x),\qquad\ell_c(x)=|c|\Big(1+\frac{|x-x_c|}{|c|}\Big)^{-3/2},\quad x_c=\text{centre of }c .$$
(The maximum exists: $0<\ell_c\le|c|$ and only finitely many $c\in\mathcal A_J$ are longer than a given number.) $\ell$ is positive and Lipschitz with constant $\frac32$, $\ell\le2^{-6}|J|$, and $\int_{\mathbb R}\ell\le\sum_c\int\ell_c=4\sum_{c\in\mathcal A_J}|c|^2=4s_J|J|^2$.

*Slow variation.* For all $x,t\in\mathbb R$, with $D=|x-t|$,
$$\ell(t)\le2^{3/2}\max\{\ell(x),\ \ell(x)^{2/5}D^{3/5}\}.\tag{4.4}$$
Indeed let $\ell(t)=\ell_c(t)=:\lambda\le|c|$ and $A=1+|t-x_c|/|c|=(|c|/\lambda)^{2/3}$. Then $\ell(x)\ge\ell_c(x)\ge|c|(A+D/|c|)^{-3/2}\ge2^{-3/2}|c|\min\{A^{-3/2},(|c|/D)^{3/2}\}=2^{-3/2}\min\{\lambda,|c|^{5/2}D^{-3/2}\}\ge2^{-3/2}\min\{\lambda,\lambda^{5/2}D^{-3/2}\}$.
*Consequence:*
$$\int_{\mathbb R}\frac{\ell(t)}{\ell(t)^2+(x-t)^2}dt\le C\qquad(x\in\mathbb R).\tag{4.5}$$
For $D\le\ell(x)$, (4.4) with $x,t$ exchanged gives $\ell(x)\le2^{3/2}\max\{\ell(t),\ell(t)^{2/5}\ell(x)^{3/5}\}$, so $\ell(t)\ge2^{-15/4}\ell(x)$ and this part of the integral is $\le2\cdot2^{15/4}$. For $D>\ell(x)$, $\ell(t)\le2^{3/2}\ell(x)^{2/5}D^{3/5}$, and this part is $\le2\cdot2^{3/2}\ell(x)^{2/5}\int_{\ell(x)}^\infty D^{-7/5}dD=5\cdot2^{3/2}$.

Let $\tau_J$ be the set of maximal cells $a$ of $J$ with $|a|\le4\inf_a\ell$. Since $\ell$ is bounded below by a positive number on $J$, $\tau_J$ is a finite partition of $J$. For $a\in\tau_J$: $|a|\le4\cdot2^{-6}|J|$, so $a\ne J$, and by maximality the parent $\hat a$ has $2|a|>4\inf_{\hat a}\ell$; with the Lipschitz bound,
$$\tfrac14|a|\le\ell(t)\le\tfrac12|a|+\tfrac32\cdot2|a|=\tfrac72|a|\qquad(t\in a).\tag{4.6}$$
By (4.6), for $t\in a$: $\ell(t)^2+(x-t)^2\le13(|a|^2+(x-x_a)^2)$ and $|a|\ell(t)\ge\frac14|a|^2$; integrating over $t\in a$ and summing, (4.5) gives
$$\sum_{a\in\tau_J}\frac{|a|^2}{|a|^2+(x-x_a)^2}\le52\int_J\frac{\ell(t)\,dt}{\ell(t)^2+(x-t)^2}\le C\quad(x\in\mathbb R),\qquad\sum_{a\in\tau_J}|a|^2\le4\int_J\ell\le16s_J|J|^2 .\tag{4.7}$$

*Heavy cells and $\tau_J$.* On $c\in\mathcal A_J$ we have $\ell\ge\ell_c\ge(3/2)^{-3/2}|c|>\frac12|c|$, so $|c|\le4\inf_c\ell$ and $c$ is contained in some $a\in\tau_J$. Let $\tau_J^+$ be the set of $a\in\tau_J$ that contain a cell of $\mathcal A_J$. If $a\in\tau_J\setminus\tau_J^+$, then $a$ is disjoint from all heavy cells and $\Omega=0$ a.e. on $a$. If $a\in\tau_J^+$, then
$$w(a)\le4\eta|a|:\tag{4.8}$$
if $a\supsetneq c\in\mathcal A_J$, then $a$ is not heavy; if $a=c\in\mathcal A_J$, then $\hat a\subseteq J$ is not heavy and $w(a)\le2w(\hat a)<2\eta|\hat a|$.

**Step 4 (measure on a cell).** Let $a\in\tau_J^+$, $|J|=2^j$. Since $e_a<\infty$, we can choose $n=n_a$ such that $2^{-n}|a|\le\kappa_j$ and $\sum_{Q\subseteq a,|Q|\le2^{-n}|a|}\Delta_Q^2\le\kappa_j^2$; then the leaves $I$ of Lemma 4 satisfy $|I|\le\kappa_j$, $e_I\le\kappa_j$. Put them into $\mathcal L$. (The cells $a\in\tau_J\setminus\tau_J^+$ are subdivided into equal cells of length $\le\kappa_j$, which are
put into $\mathcal L$; there $\Omega=0$, $e_I=0$.) Apply Lemma 4 with $V(I)=\langle\Omega\rangle_I$. Since $\langle\Omega\rangle_{Q'}\le\langle\Omega\rangle_Q+\Delta_Q$ for a half $Q'$ of $Q$, $V(I)\le\langle\Omega\rangle_a+\sum_{Q\supsetneq I}\Delta_Q$, so with $\beta_a=\langle\Omega\rangle_a+\Delta_a$, $\beta_Q=\Delta_Q$ for the other non-leaves and $\beta_I=0$ for leaves (if $n=0$: $\beta_a=\langle\Omega\rangle_a$) we get
a measure with mass $\mu(a)\le\langle\Omega\rangle_a+e_a=w(a)$. Let $\mu_a$ be the measure on $a$ with constant density on each leaf $I$ and $\mu_a(I)=\mu(I)$. By (4.8)
$$\mu_a(a)\le4\eta|a|,\qquad\sum_{Q\in T,\,Q\supseteq I}\mu_a(Q)\ge\langle\Omega\rangle_I\ \text{ for every leaf }I\subseteq a .\tag{4.9}$$

**Step 5 (caps).** Put, with $\Phi$ from (H6),
$$F_a(x)=\frac1{\log2}\int_a\Phi\Big(\frac{x-t}{|a|}\Big)d\mu_a(t),\qquad F_J=\sum_{a\in\tau_J^+}F_a,\qquad\Omega_1=\sum_{|J|\ge2^N}F_J .\tag{4.10}$$
*Lower bound.* Let $x,t\in a$ and let $Q\in T$ be the smallest cell of $T$ containing both, $|Q|=2^{-i}|a|$. Then $|x-t|\le2^{-i}|a|$, $\chi=1$ at $(x-t)/|a|$, and $\Phi(\frac{x-t}{|a|})=\log\frac{4|a|}{|x-t|}\ge(i+2)\log2$, while the number of cells of $T$ containing $x$ and $t$ is $i+1$. So for $x$ in a leaf $I\subseteq a$, $F_a(x)\ge\sum_{Q\supseteq I}\mu_a(Q)\ge\langle\Omega\rangle_I$ by (4.9). As $\Phi\ge0$, this proves (1).
*Support and integral.* $F_a$ is continuous, vanishes at distance $\ge2|a|$ from $a$, and $\int F_a=\frac{\|\Phi\|_1}{\log2}|a|\mu_a(a)\le C\eta|a|^2$. Since $|a|\le2^{-4}|J|$, $F_J$ vanishes at distance $\ge|J|/8$ from $J$, and by (4.7) $\int F_J\le C\eta s_J|J|^2$. Hence $\int F_J\,dP\le C|J|^{-2}\int F_J\le C\eta s_J$, and (2) follows; the sum for $\Omega_1$ is locally finite.
*Derivative.* By (3.6), $|\rho|\le C_\rho(1+x^2)^{-1}$ and (4.9), a.e.
$$(HF_a)'(x)\ge-\frac1{\log2}\int_a\frac{C_\rho}{|a|}\Big(1+\frac{(x-t)^2}{|a|^2}\Big)^{-1}d\mu_a(t)\ge-C\eta\frac{|a|^2}{|a|^2+(x-x_a)^2},$$
so by (4.7) $(HF_J)'\ge-C\eta$ a.e. on $\mathbb R$.

**Step 6 (summation over blocks).** If $\operatorname{dist}(x,J)\ge|J|/4$, then $x$ has distance $\ge|J|/8$ from $\operatorname{supp}F_J$, and $(HF_J)'(x)=-\frac1\pi\int\frac{F_J(t)}{(x-t)^2}dt$ satisfies $|(HF_J)'(x)|\le\frac{64}{\pi|J|^2}\int F_J\le C\eta s_J$. The other blocks, with $\operatorname{dist}(x,J)<|J|/4$, are at most two. So the series $\sum_J(HF_J)'$ converges locally uniformly up to finitely many bounded
terms, and
$$\sum_J(HF_J)'\ge-2C\eta-C\eta\sum_Js_J\ge-C_4\eta .$$
The partial sums $S$ of $\sum_JF_J$ converge to $\Omega_1$ in $L^1(P)$ and locally uniformly, $hS=HS+\mathrm{const}$, and by (H2)(i) $hS\to h\Omega_1$ in $L^2_{loc}$. So the distributional derivative of $h\Omega_1$ is $\sum_J(HF_J)'$, a locally bounded function $\ge-C_4\eta$. This is (3). ∎

### 4.3. Proof of Theorem A

Let $\Omega,\sigma,q,M$ be as in Theorem A; we may assume $M\ge2$. The hypotheses of Theorem B hold. Put $A=2q+1\ge3$, choose $\eta>0$ with $AC_4\eta<\pi\sigma$ and $\kappa_j=\min\{2^{-j-1},\frac1{2q}\}$, let $N,\mathcal L,\Omega_1$ be given by Theorem B, and let $f$ be the function of Theorem C for $u=A\Omega_1$ (with $AC_4\eta$ in place of $\eta$). Then $f\ne0$ and $\operatorname{spec}f\subset[0,\sigma]$.

**(ii)** Let $\varepsilon>0$. Cells $I\in\mathcal L$ with $|I|>\varepsilon$ lie in a bounded set, since $|I|\le\kappa_j\le2^{-j-1}$. So $P_\varepsilon*\Omega\le C_\varepsilon'+\sum_{I\in\mathcal L,|I|\le\varepsilon}P_\varepsilon*(\Omega1_I)$, where $C'_\varepsilon=\frac1{\pi\varepsilon}\int_B\Omega<\infty$ and $B$ is the bounded set $[-2^N,2^N]\cup\bigcup\{I\in\mathcal L:|I|>\varepsilon\}$ (note $P_\varepsilon\le\frac1{\pi\varepsilon}$). If $|t-t'|\le\varepsilon$, then $P_\varepsilon(x-t)\le3P_\varepsilon(x-t')$. Hence for $|I|\le\varepsilon$
$$P_\varepsilon*(\Omega1_I)(x)\le|I|\langle\Omega\rangle_I\sup_{t\in I}P_\varepsilon(x-t)\le3\langle\Omega\rangle_I\int_IP_\varepsilon(x-t)dt\le3P_\varepsilon*(\Omega_11_I)(x),$$
and $P_\varepsilon*\Omega\le C'_\varepsilon+3P_\varepsilon*\Omega_1\le C'_\varepsilon+P_\varepsilon*u$. So Theorem C(a) gives (ii).

**(i)** Let $1\le p\le q$. For $I\in\mathcal L$, by Theorem B(1), Lemma 3(ii) with $\lambda=2p$ and $2p^2e_I^2\le2q^2/(4q^2)=\frac12$,
$$\int_I|f|^pe^{p\Omega}\le\Big(\int_I|f|^{2p}e^{2p\langle\Omega\rangle_I}\Big)^{1/2}\Big(\int_Ie^{2p(\Omega-\langle\Omega\rangle_I)}\Big)^{1/2}\le\Big(\int_I|f|^{2p}e^{2pu/A}\Big)^{1/2}(2|I|)^{1/2}.$$
Summing over $I\in\mathcal L$ and using Cauchy–Schwarz with the weights $(1+|x|)^{\pm2}$ (note $|I|\le1$),
$$\int_{\{x<-2^N\}\cup\{x\ge2^N\}}|f|^pe^{p\Omega}\le\Big(\int_{\mathbb R}|f|^{2p}e^{2pu/A}(1+|x|)^2dx\Big)^{1/2}\Big(\int_{\mathbb R}\frac{8\,dx}{(1+|x|)^2}\Big)^{1/2}<\infty$$
by Theorem C(b) with exponent $2p$ and $\theta=1/A$, because $2p/A\le\frac{2q}{2q+1}<1$.
On $I_0=[0,2^N)$ (and likewise on $[-2^N,0)$): $k\in L^2(I_0)$, since for a.e. $y$ the integral $\int(\frac{k(x)-k(y)}{x-y})^2dx$ is finite; so by Lemma 3(i) and $\Omega(x)-\Omega(y)=x(k(x)-k(y))+(x-y)k(y)$, $e_{I_0}^2\le4^NE(k)+2^N\int_{I_0}k^2<\infty$. By Lemma 3(ii) $\int_{I_0}e^{p\Omega}<\infty$ ($\Omega\in L^1(I_0)$ because $L(\Omega)<\infty$), and $f$ is bounded. ∎

### 4.4. Proof of Corollary D

Let $\Omega\ge0$ be Lipschitz with constant $L_0>0$ and $L(\Omega)<\infty$, $k=\Omega/x$.

*Finite energy.* Let $|x|,|y|\ge1$ and, by symmetry, $\Omega(y)\le\Omega(x)$. Since $k(x)-k(y)=\frac{\Omega(x)-\Omega(y)}x+\Omega(y)\frac{y-x}{xy}$ and $\Omega(y)^2\le\Omega(x)\Omega(y)$,
$$\Big(\frac{k(x)-k(y)}{x-y}\Big)^2\le\frac{2(\Omega(x)-\Omega(y))^2}{x^2(x-y)^2}+\frac{2\Omega(x)\Omega(y)}{x^2y^2}.$$
For fixed $x$, $\int_{\{\Omega(y)\le\Omega(x)\}}\frac{(\Omega(x)-\Omega(y))^2}{(x-y)^2}dy\le\int\min\Big\{L_0^2,\frac{\Omega(x)^2}{(x-y)^2}\Big\}dy=4L_0\Omega(x)$. Hence
$$E_1(k)\le16L_0\int_{|x|\ge1}\frac{\Omega}{x^2}dx+4\Big(\int_{|x|\ge1}\frac\Omega{x^2}dx\Big)^2<\infty .\tag{4.11}$$

*Conclusion.* Apply Theorem B with $\kappa_j=\frac12$ and $C_4\eta<\pi\sigma$. On $I\in\mathcal L$, $\Omega\le\langle\Omega\rangle_I+L_0\le\Omega_1+L_0$; so $\Omega\le\Omega_1+B$ on $\mathbb R$ with a constant $B$. Apply Theorem C to $u=\Omega_1$ with $M=\frac{2L_0}\pi+1$; by (a) with $\varepsilon=1$, $|f|\le C(1+|x|)^{-M}e^{-P_1*\Omega}$. Since $\Omega(x-t)\ge\Omega(x)-\min\{L_0|t|,\Omega(x)\}$, with
$R=1+\Omega(x)/L_0$
$$\Omega(x)-P_1*\Omega(x)\le\frac2\pi\Big(\int_0^R\frac{L_0t\,dt}{1+t^2}+\Omega(x)\int_R^\infty\frac{dt}{t^2}\Big)\le\frac{L_0}\pi\log(1+R^2)+\frac{2L_0}\pi\le\frac{2L_0}\pi\log(2+|x|)+C_\Omega,$$
because $R\le1+\Omega(0)/L_0+|x|$. So $|f|\le C'e^{-\Omega}$; divide by $C'$. ∎

### 4.5. Remarks

1. *Relation to the first pass.* The first pass (Proposition B of the sheet) shows that for some $\Omega$ of finite energy no majorant in $L^1(P)$ has $(h\Omega_1)'$ bounded above. In (4.10) the positive part of $(h\Omega_1)'$ is $\frac\pi{\log2}\sum_a\mu_a$, whose density on the leaves is not controlled. What replaces the upper bound in the test is Lemma 1: where $\mu$ is concentrated, $u$ exceeds $P_\varepsilon*u$ by exactly the amount that is lost in $h$ of
the saw-tooth.
2. *The missing lemma (QN) of the sheet:* for all $\varepsilon,\eta>0$ find $\Omega_2\in L^1(P)$ with $\Omega_2\ge P_\varepsilon*\Omega-C$ and a Lipschitz $g$, $\|g'\|_\infty\le\eta$, with $h\Omega_2-g\in\pi\mathbb Z$ a.e. Take $\pi\sigma\le\eta$, $f$ from Theorem A, $\Omega_2=-F=-\log|f|$. By (ii) $\Omega_2\ge P_\varepsilon*\Omega-\log C_\varepsilon$, and by (3.9) $h\Omega_2=-\pi\sigma x+\pi n(x)+\frac\pi2+c$. So (QN) holds, with $g$ linear.
3. *Explicitness.* $\Omega_1$ is given by (4.10) with a finite recursion in each cell, and $f=e^{F+ihF}$, $F=-A\Omega_1-A_0\gamma_K-hs$, is the function of [MNH, §§1.10–1.13]. No limit of a sequence of approximate solutions is taken.
4. *Numerical sanity checks* (not used): for 60 random trees of depth $\le3$ the ratio $\mu(a)/(\sum\beta_Q^2)^{1/2}$ in Lemma 4 was $\le0.67$; for 8 random families of cells the integral (4.5) was between $3.5$ and $3.9$.

---

## 5. A second proof of the majorant step: duality

This section is independent of Section 4; together with Theorem C it gives a second proof of Theorem A. In this section $P$ also denotes the density $\frac1{\pi(1+x^2)}$.

### 5.1. The key inequality

**Lemma 5.** Let $\Omega\ge0$, $\Omega=0$ a.e. on $[-1,1]$, $\int\Omega x^{-2}<\infty$, $k=\Omega/x$, $E(k)<\infty$. Let $0\le\phi\in C_c^\infty(\mathbb R)$ and $t\ge0$ be such that $|D|\phi\le tP$ on $\mathbb R$. Then, with $R=\int\phi$ and an absolute constant $C_1$,
$$-\int\Omega\,|D|\phi\,dx\ \le\ \Big(\frac{E(k)^{1/2}}{2\pi}+C_1\int\frac\Omega{x^2}dx\Big)(R+t).\tag{5.1}$$

*Proof.* (α) From (3.1), $x\phi(x)-y\phi(y)=x(\phi(x)-\phi(y))+(x-y)\phi(y)$ gives the commutator identity $x|D|\phi=|D|(x\phi)-H\phi$. Hence
$$-\int\Omega|D|\phi=-\int k\,|D|(x\phi)\,dx+\int k\,H\phi\,dx .\tag{5.2}$$
(β) For $g\in C_c^\infty$ real, $\int k|D|g=\frac1{2\pi}\iint\frac{(k(x)-k(y))(g(x)-g(y))}{(x-y)^2}dx\,dy$ (symmetrize the integral over $|x-y|>\delta$, which converges absolutely because $\int|k|(1+x^2)^{-1}dx<\infty$, and let $\delta\to0$); the same holds with $k$ replaced by $g$. So $\big|\int k|D|g\big|\le\frac1{2\pi}E(k)^{1/2}E(g)^{1/2}$ and $E(g)=2\pi\int g|D|g$. For $g=x\phi$, by (α),
$$E(x\phi)=2\pi\int x^2\phi\,|D|\phi\,dx+2\pi\int x\phi\,H\phi\,dx\le2\pi\int x^2\phi\,tP\,dx+R^2\le2tR+R^2\le(R+t)^2 .$$
Here $\int x\phi H\phi=\frac1\pi\iint\frac{x\phi(x)\phi(y)}{x-y}=\frac1{2\pi}\iint\phi(x)\phi(y)=\frac{R^2}{2\pi}$ by symmetrization, and $\pi x^2P\le1$.
(γ) $|H\phi(x)|\le C_1(R+t)/|x|$ for $|x|\ge1$. By reflection let $x\ge1$. Fix $0\le\beta\in C_c^\infty(1,2)$, $\int\beta=1$, $\beta_z(y)=\frac1z\beta(\frac yz)$. Then $\big|\int\beta_zH\phi\big|=\big|\int\phi H\beta_z\big|\le\frac1z\|H\beta\|_\infty R$. Since $(H\phi)'=|D|\phi\le tP\le\frac t{\pi y^2}$: for $y\in(x,2x)$, $H\phi(y)\le H\phi(x)+\frac t{\pi x}$, and averaging with $\beta_x$ gives
$H\phi(x)\ge-C(R+t)/x$; for $y\in(\frac x2,x)$, $H\phi(x)\le H\phi(y)+\frac{2t}{\pi x}$, and averaging with $\beta_{x/2}$ gives $H\phi(x)\le C(R+t)/x$.
So the last integral in (5.2) is at most $C_1(R+t)\int\Omega x^{-2}$, and the first one is estimated by (β). ∎

### 5.2. A regularity lemma

**Lemma 6.** Let $\kappa\ge0$ be a measure with $\int(1+x^2)^{-1}d\kappa<\infty$ and $\int|D|\phi\,d\kappa\ge-\eta\int\phi\,dx$ for all $0\le\phi\in C_c^\infty$. Then $\kappa=u\,dx$ with $u\in L^2_{loc}$.

*Proof.* Let $\psi_\tau$ be as in Lemma 1 and $\kappa_\tau=\kappa*\psi_\tau\in C^\infty$, $0<\tau<1$. Then $\int\kappa_\tau dP\le C\int(1+x^2)^{-1}d\kappa$ and $\int\kappa_\tau|D|\phi=\int|D|(\phi*\psi_\tau)d\kappa\ge-\eta\int\phi$; so by (H2)(iii) $h\kappa_\tau+\eta x$ is nondecreasing (it is continuous). Fix $T\ge1$; constants below may depend on $T,\eta,\kappa$ but not on $\tau$. Let $0\le\beta\in C_c^\infty(T,T+1)$, $\int\beta=1$. By Fubini
$\int\beta\,h\kappa_\tau=\int\kappa_\tau(t)\big(-H\beta(t)+\frac t{\pi(1+t^2)}\big)dt$, and the bracket is $O((1+t^2)^{-1})$ because $H\beta(t)=\frac1{\pi t}+O(t^{-2})$. So $|\int\beta h\kappa_\tau|\le C$; the same holds for $\beta(-\cdot)$, and by monotonicity $|h\kappa_\tau|\le C$ on $[-T,T]$.
Let $\chi_1\in C_c^\infty(-\frac T2,\frac T2)$, $0\le\chi_1\le1$, $\chi_1=1$ on $[-\frac T4,\frac T4]$, $v=\chi_1\kappa_\tau$. For $|x|\le T$
$$Hv(x)-\chi_1(x)h\kappa_\tau(x)=\frac1\pi\int\kappa_\tau(t)\Big(\frac{\chi_1(t)-\chi_1(x)}{x-t}-\frac{\chi_1(x)\,t}{1+t^2}\Big)dt,$$
where the bracket is $\le C(1+t^2)^{-1}$ in absolute value; so $|Hv|\le C$ on $[-T,T]$. For $|x|>T$, $|Hv(x)|\le\frac2{\pi|x|}\int v\le\frac C{|x|}$. Hence $\|v\|_2=\|Hv\|_2\le C$ uniformly in $\tau$, and a weak limit as $\tau\to0$ shows that $\kappa$ has an $L^2$ density on $(-\frac T4,\frac T4)$. ∎

### 5.3. Proof of Theorem B′

Let $C_5=\max\{\frac1{2\pi},C_1\}$ and $\eta=C_5\big(\int\Omega x^{-2}+E(k)^{1/2}\big)$; then (5.1) gives $-\int\Omega|D|\phi\le\eta(R+t)$. Let $\mathbb R^*=\mathbb R\cup\{\infty\}$ be the one-point compactification and $\mathcal M$ the convex, weak-* compact set of positive measures $m$ on $\mathbb R^*$ with $m(\mathbb R^*)\le\eta$. For $\phi\in\mathcal K:=\{0\le\phi\in C_c^\infty\}$ let $g_\phi=|D|\phi/P$; by (3.1) $g_\phi$ is continuous on $\mathbb R^*$ with $g_\phi(\infty)=-\int\phi$. Put
$$\Psi(m,\phi)=\int_{\mathbb R^*}g_\phi\,dm+\int\Omega|D|\phi\,dx+\eta\int\phi\,dx ,$$
affine and continuous in $m\in\mathcal M$, linear in $\phi$.

*Claim: there is $m\in\mathcal M$ with $\Psi(m,\phi)\ge0$ for all $\phi\in\mathcal K$.* By compactness it suffices to find $m$ for finitely many $\phi_1,\dots,\phi_n$. The set $\{(\Psi(m,\phi_i))_i:m\in\mathcal M\}\subset\mathbb R^n$ is convex and compact. If it does not meet $[0,\infty)^n$, separation gives $c\in[0,\infty)^n$ with $\sup_{m}\sum c_i\Psi(m,\phi_i)<0$, that is, $\sup_m\Psi(m,\phi)<0$ for $\phi=\sum c_i\phi_i\in\mathcal K$. But with
$t=\max(0,\max g_\phi)$ we have $|D|\phi\le tP$ and $\sup_m\int g_\phi dm=\eta t$, so by (5.1) $\sup_m\Psi(m,\phi)=\eta t+\eta\int\phi+\int\Omega|D|\phi\ge0$, a contradiction.

Let $\kappa=\Omega\,dx+P^{-1}m|_{\mathbb R}$. Since $g_\phi(\infty)\le0$, removing the mass at $\infty$ does not decrease the integral of $g_\phi$, so $\int|D|\phi\,d\kappa\ge-\eta\int\phi$ for all $\phi\in\mathcal K$. By Lemma 6 $\kappa=u\,dx$ with $u\in L^2_{loc}$. Then $u\ge\Omega$ a.e., $\int u\,dP=\int\Omega dP+m(\mathbb R)\le\int\Omega\,dP+\eta$, and $(hu)'\ge-\eta$ by (H2)(iii). ∎

### 5.4. Second proof of Theorem A

Let $\zeta\in C_c^\infty(-2,2)$, $0\le\zeta\le1$, $\zeta=1$ on $[-1,1]$, and for $N\ge1$ $\zeta_N=\zeta(\cdot/N)$, $\Omega^N=(1-\zeta_N)\Omega$, $k^N=\Omega^N/x=(1-\zeta_N)k$. Then $\int\Omega^Nx^{-2}\to0$. Also $E(k^N)\to0$: from $k^N(x)-k^N(y)=(1-\zeta_N(x))(k(x)-k(y))-k(y)(\zeta_N(x)-\zeta_N(y))$ and $\int\big(\frac{\zeta_N(x)-\zeta_N(y)}{x-y}\big)^2dx\le\frac{CN}{N^2+y^2}$,
$$E(k^N)\le2\iint(1-\zeta_N(x))^2\Big(\frac{k(x)-k(y)}{x-y}\Big)^2dx\,dy+C\int k(y)^2\frac N{N^2+y^2}dy .$$
The first term tends to $0$ by dominated convergence; so does the second, because $k\in L^2_{loc}$ and $\int_{|y|\ge1}k^2|y|^{-1}dy\le\sum_J\frac1{|J|}\int_Jk^2<\infty$ by Step 1 of 4.2, and $\frac{N|y|}{N^2+y^2}\le\frac12$. Given $\sigma,q,M$ let $A=q+1$ and choose $N$ so large that Theorem B′, applied to $A\Omega^N$, gives $u\ge A\Omega^N$ with $(hu)'\ge-\eta$, $\eta<\pi\sigma$. Let $f$ be the function of
Theorem C for $u$. For $|x|\ge2N$, $\Omega=\Omega^N\le u/A$, so $\int_{|x|\ge2N}|f|^pe^{p\Omega}\le\int|f|^pe^{pu/A}<\infty$ for $1\le p\le q$ by (b) with $\theta=1/A$. For $|x|\le2N$ argue as at the end of 4.3. Finally $P_\varepsilon*\Omega\le\frac1{\pi\varepsilon}\int_{|x|\le2N}\Omega+P_\varepsilon*u$, and (a) gives (ii). ∎

*Remark (a third route, known).* Instead of duality one can minimize $\frac1{2\pi}E(g)+4\eta\int_0^\infty g\frac{dx}x$ over odd $g\ge k$ on $(0,\infty)$ (for even $\Omega$): comparison with $g=k$ bounds $\int_0^\infty g\frac{dx}x$, the first variation gives $|D|g\ge-\eta/x$ on $(0,\infty)$, and the commutator identity gives $|D|(xg)\ge-C\eta$. This is, without harmonic extension, the extremal problem of de Branges and of Makarov and Poltoratski [MP, §5.2]. It is not used here.

---

## 6. How the result bears on the question of the sheet

* **Question** ([MNH, §3.4, pp. 729–730]; also §0.7: the energy theorem "is based on energy methods [...] and does not fit (for the time being?) into our pattern"): prove the energy theorem by the elementary real-variable approach. **Answer: yes.** Theorem A is the full statement ($1\le p<\infty$ and $p=\infty$), and its proof has the pattern of [MNH]: an explicit majorant $\Omega_1$ (Theorem B in place of their Theorem 2) and a test in terms of $h\Omega_1$ (Theorem C in place of their Theorem 1), with $f=e^{F+ihF}$ given by the same formula.
* **What is avoided.** [MNH, §0.5–0.6] list the forbidden ingredients: functions of a complex variable, (sub)harmonic functions, potential theory, conformal maps, the Dirichlet integral, extrema of functionals obtained by weak compactness, least superharmonic majorants. None occurs in Sections 3 and 4. The double integral $E(\Omega/x)$ is part of the hypothesis; it is used only through Lemma 3(i), i.e. through the numbers $\Delta_Q$ (differences of averages of $\Omega$), and one Cauchy–Schwarz inequality (Lemma 4). Section 5 uses the quadratic form $\int g|D|g$ and weak-* compactness, and is offered only as a shorter alternative.
* **Consistency with the first pass.** Its obstruction concerns the bound $(h\Omega_1)'\le C$; here only $(h\Omega_1)'\ge-\eta$ is required.
* **By-product.** Corollary D: Theorem BM1 itself follows; the passage from the Lipschitz condition to finite energy takes three lines, (4.11).
* **What stays open** (not part of the question): nothing in the question as asked. Natural further questions: a description of all $\Omega$ that have one-sided majorants for every $\eta$ (the construction works whenever, for every $\eta$, the maximal heavy cells satisfy $\sum_J\sum_{c\in\mathcal A_J}|c|^2/|J|^2<\infty$); the same method for prescribed real zeros (second theorem of Beurling and Malliavin, problem N150).

## 7. Literature

*Read for this report* (full text unless indicated): [MNH] (§§0–1, 3.1–3.5); Belov–Havin survey arXiv:1309.7130 (§1); [MP] = Makarov–Poltoratski, arXiv:math/0702497, §5; Vasilyev arXiv:2203.16674 through the earlier report of this project; the earlier paper and audit files of this project on N151.
*Searched*: the two sweeps of December 2026 recorded in `catalog/recheck/G.md` and `catalog/recheck/sweep2_E2.md` (arXiv, zbMATH, web, new listings up to 21 December 2026: no real-variable proof of the energy theorem), and three further web searches on 21 December 2026 (real-variable proof, one-sided majorant, duality with energy).

* *Known and credited.* The energy theorem: Beurling–Malliavin 1962; later proofs and expositions by Koosis (Ann. Inst. Fourier 33 (1983), fasc. 1, 67–107, Section V; *The Logarithmic Integral II*), Havin–Jöricke and, for exponents $p<1$, [MP, §5]; all of them use Dirichlet integrals, Green potentials or superharmonic majorants. The scheme "majorant $\Omega_1$ with $(\widetilde{\Omega_1})'\ge-\eta$, then a one-sided test": in complex-analytic form in [MP, §5.1, Corollary] (conclusion for exponents $p<1$) with the majorant from an extremal problem in the Dirichlet space [MP, §5.2], after an idea in de Branges' book (proof of Theorem 64); in the language of superharmonic majorants, Koosis 1983. Duality in this circle of problems: Koosis, Acta Math. 142 (1979), 275–304, with harmonic measure of slit domains and Green potentials. The formula for $f$ and the
 saw-tooth argument: [MNH, §§1.8–1.13]. The idea of maximal "essential" cells with regularized neighbours: Nazarov's proof of [MNH, Theorem 2] and Vasilyev. The exponential inequality in Lemma 3(ii) is the classical one for dyadic martingales with bounded square function.
* *Verdict.* Theorem A as a statement: KNOWN. Its real-variable proof: NEW AS FAR AS WE CAN TELL. Theorem B (explicit one-sided majorant for finite energy), Lemma 4 in this role, Theorem C with the compensation by Lemma 1 and part (b) for all $p\theta<1$, and Lemma 5: NEW AS FAR AS WE CAN TELL in this form. Corollary D: KNOWN statement (BM1), new short real-variable proof.

## 8. Steps an auditor should attack hardest

1. Theorem C, Steps 2–3 and 5: the signs in $-hs(x)=\frac1\pi\int\frac{s(x+r)-s(x-r)}r dr+\dots$, the compensation with (3.7), and the elementary inequality $\min\{\pi,m\}-(1-\theta)m\le\theta\min\{\pi,m\}$.
2. Lemma 1: extension of (3.3) to the test function $g_\tau(x-\cdot)$, and (3.8).
3. (H5): the approximation in Step 3 and the use of (H2)(i).
4. Theorem B, Step 3: (4.4)–(4.7), and the logic "every maximal heavy cell lies in a cell of $\tau_J$; (4.8)".
5. Lemma 4: equality in (4.1) where $\mu(I)>0$; this is what makes the Cauchy–Schwarz argument work.
6. Step 6: at most two near blocks, and $(HF_J)'$ far from $J$.
7. Section 4.3 (i): Cauchy–Schwarz with exponents $2p$; the condition $2p/A<1$; finiteness on $|x|<2^N$.
8. Lemma 5(β),(γ): the identity $\int x\phi H\phi=\frac1{2\pi}(\int\phi)^2$ and the one-sided bound for $H\phi$ (only for Section 5).

## 9. Proposed text for the sheet

```latex
\noindent\textbf{Answer (yes).} The energy theorem has a real-variable proof in the pattern of \cite{MNH}: an explicit majorant and a test for its Hilbert transform.
The new point is that the Hilbert transform of the majorant is controlled from one side only (by the first pass below, control from above is impossible in general).

\emph{Theorem A.} Let $\Omega\ge0$, $L(\Omega)<\infty$, $E(\Omega/x)<\infty$, $\sigma>0$, $1\le q<\infty$. There is $f\in L^2(\R)$, $f\ne0$, with spectrum in $[0,\sigma]$ such that
$\int|f|^p\omega^{-p}dx<\infty$ for $1\le p\le q$ and $|f|\le C_\varepsilon\omega_\varepsilon$ for every $\varepsilon>0$.

\emph{Proof in brief.} (1) \emph{One-sided test.} Let $u\ge0$ be in $L^1(P)\cap L^2_{\rm loc}$ with $hu+\eta x$ a.e.\ nondecreasing, let $\mu$ be the derivative of this function, and
$\sigma>\eta/\pi$. The formula of \cite{MNH}, $f=e^{F+ihF}$ with $F=-u_0-h(s)$, $u_0=u+A_0\log(x^2+K^2)$ and $s$ the saw-tooth of $\pi\sigma x+hu_0$ modulo $\pi$, gives a function with spectrum in
$[0,\sigma]$. Without an upper bound for $(hu)'$ the local part of $-h(s)$ is only bounded by $\frac1\pi\int_0^1\min\{\pi,\mu(x-r,x+r)\}\frac{dr}r$; but
$u(x)-P_\varepsilon*u(x)\ge\frac1\pi\int_0^\varepsilon\mu(x-r,x+r)\frac{dr}r-\eta\varepsilon$, so $|f|\le C_\varepsilon e^{-P_\varepsilon*u}$, and a covering argument gives
$\int|f|^pe^{p\theta u}<\infty$ for $p\theta<1$. (2) \emph{Majorant.} In each dyadic block call a cell $I$ heavy if $\langle\Omega\rangle_I+e_I\ge\eta|I|$, $e_I^2$ being the sum of the squares of the
differences of averages of $\Omega$ over the dyadic subcells of $I$. Finite energy gives $\sum_c|c|^2/{\rm dist}(c,0)^2<\infty$ over the maximal heavy cells. After a regularization of the sizes of the cells one
puts on each cell $a$ the measure $\mu_a$ of least mass whose tree potential majorizes the averages of $\Omega$; it is found by a finite recursion, and by the Cauchy--Schwarz inequality its mass is at most
$\langle\Omega\rangle_a+e_a\le4\eta|a|$. The sum $\Omega_1$ of the logarithmic caps $\int\Phi((x-t)/|a|)\,d\mu_a(t)$ majorizes $\Omega$ (up to averaging over very small intervals), lies in $L^1(P)$ and
satisfies $(h\Omega_1)'\ge-C\eta$. (3) Apply (1) to $u=(2q+1)\Omega_1$. $\square$

A second proof of step (2) is by duality: it reduces to $-\int\Omega\,(H\phi)'\le C(E(k)^{1/2}+\int\Omega x^{-2})(\int\phi+t)$ for $\phi\ge0$ with $(H\phi)'\le t/(\pi(1+x^2))$, which follows from one application of the
Cauchy--Schwarz inequality and $\int x\phi H\phi=\frac1{2\pi}(\int\phi)^2$. For Lipschitz $\Omega$ one has $E(\Omega/x)\le16\,{\rm Lip}(\Omega)\int\Omega x^{-2}+4(\int\Omega x^{-2})^2$ (away from $0$), so Theorem BM1 follows as well.

\emph{Credit.} The theorem is due to Beurling and Malliavin \cite{BM1}; the pattern of proof, the formula for $f$ and the cells are from \cite{MNH} (Nazarov) and \cite{Va24}. The scheme ``one-sided majorant and one-sided test'' is
known in complex-analytic form (Makarov and Poltoratski \cite{MP}, \S5, after de Branges; Koosis). The real-variable proof is new as far as we can tell.
```

New bibliography entry for the sheet: `\bibitem{MP} N.~Makarov, A.~Poltoratski, \emph{Beurling--Malliavin theory for Toeplitz kernels}, Invent.\ Math.\ \textbf{180} (2010), no.~3, 443--480; arXiv:math/0702497.`

## References

[MNH] J. Mashreghi, F. L. Nazarov, V. P. Havin, Beurling–Malliavin multiplier theorem: the seventh proof, Algebra i Analiz 17 (2005), no. 5, 3–68; St. Petersburg Math. J. 17 (2006), 699–744.
[MP] N. Makarov, A. Poltoratski, Beurling–Malliavin theory for Toeplitz kernels, Invent. Math. 180 (2010), 443–480; arXiv:math/0702497.
[BM1] A. Beurling, P. Malliavin, On Fourier transforms of measures with compact support, Acta Math. 107 (1962), 291–309.

## Errata after the audit (22 December 2026, 00:16 PT)

The text above is unchanged (its md5 was 4c347a17a64c7c11d5eeb56123bdc0cb). The audit found no mathematical error; the fixes F1–F4 of `audit_hostile_A.md` concern credit and wording.

* **E1 (F1, credit).** Add to Section 7: P. Koosis, *La plus petite majorante surharmonique et son rapport avec l'existence des fonctions entières de type exponentiel jouant le rôle de multiplicateurs*, Ann. Inst. Fourier 33 (1983), no. 1, 67–107. §2, Lemma 5: the Hilbert transform of the boundary values of the least superharmonic majorant, plus $ax$, is increasing, which is exactly $(hu)'\ge-a$; §5: this majorant is finite for every $a>0$ if the weight is even and continuous with finite logarithmic integral and finite energy. So the existence of one-sided majorants (Theorem B′) was known in potential-theoretic form, also by [MP, §5.2]. New are the explicit construction (Theorem B) and the real-variable test. The necessary and sufficient condition of Koosis (Ann. Sci. École Norm. Sup. (4) 16 (1983), 375–407, §3) is different: it bounds the derivative from above off a short system of intervals.
* **E2 (F2, credit).** The closest real-variable tests are [MNH, §1.11] (any upper bound for $(h\Omega)'$ is enough, but one is needed) and the theorem on mainly increasing functions (Havin–Mashreghi, Canad. J. Math. 55 (2003), 1264–1301; Baranov–Havin, Funct. Anal. Appl. 40 (2006), Theorem 1.4), where the derivative must be level on average between consecutive zeros.
* **E3 (F3, wording).** The Poisson kernel is used, as a convolution kernel. Lemma 1 can be proved without an integral over heights and even holds with equality, $u=P_\varepsilon*u-\eta\varepsilon+\int G_\varepsilon(x-t)\,d\mu(t)$, $G_\varepsilon(s)=\frac1{2\pi}\log(1+\varepsilon^2/s^2)$ (`audit_hostile_A.md`, R1).
* **E4 (F4, wording).** In the proposed sheet text read "finite energy and $L(\Omega)<\infty$ give". The proposed text is superseded by the sheet `problems/N151-*/problem.tex`.
* **E5 (shorter proof of Theorem C; from `blind_reconstruction_A.md`, §§1–2).** By (3.9), $(h(-F))'\ge-\pi\sigma$; so Lemma 1 applies to $-F=-\log|f|$ itself and gives (a) at once, because $P_\varepsilon*(hs)=O(\log(2+|x|))$. For (b) it is enough to know $\int e^{r|hs|}dP\le2/\cos(\pi r/2)$, $r<1$, for $|s|\le\pi/2$ (Zygmund). Lemma 2 is then not needed.
* **Status.** Theorems A, B, C, B′ and Corollary D: hostile audit and blind reconstruction (level 1), all VALID. The audit record is `AUDIT.md`.
