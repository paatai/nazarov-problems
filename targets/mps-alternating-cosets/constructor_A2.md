Curated by Paata Ivanisvili

# N138: the inequality at length 1 when all residues $\lambda_j\bmod1$ lie in an arc of length less than $\frac12$ (in particular for two cosets $\mathbb Z$ and $\theta+\mathbb Z$, $\theta\ne\frac12$, with any number of runs)

**Status: PROVED (Theorem 2, Corollary 3), audit pending. N138 itself stays PARTIAL.** This is a second result, independent of Theorem 1 of `constructor_A.md`; it uses only Lemma 4 and Lemma 8 of that file. No restriction on the number, the lengths or the positions of the runs. Not claimed: residues spread over arcs of length $\ge\frac12$ (for instance $\theta=\frac12$), and sets with $\lambda_j-\lambda_1\gg j$.

Time: written 12:22–12:35 PT, 22 December 2026 (re-read as a hostile referee before MAIN_READY_A2.txt).

## 0. Claims

Notation as in `constructor_A.md`: $e(x)=e^{2\pi ix}$, $I=[-\frac12,\frac12]$, 1-separated sets, rank $j$ of $\lambda_j$. An *arc* of $\mathbb R/\mathbb Z$ of length $\eta$ is the image of an interval $[a,a+\eta]$.

> **Theorem 2.** For all $0\le\eta<\frac12$ and $Q\ge1$ there is $c=c(\eta,Q)>0$ with the following property. Let $\Lambda=\{\lambda_1<\dots<\lambda_N\}$ be 1-separated with $\lambda_j-\lambda_1\le Qj$ for all $j$, and suppose that the residues of $\lambda_1,\dots,\lambda_N$ modulo $1$ lie in one arc of $\mathbb R/\mathbb Z$ of length $\eta$. Then
> $$\int_{-1/2}^{1/2}\Bigl|\sum_{j=1}^Na_je(\lambda_jt)\Bigr|dt\ \ge\ c\sum_{j=1}^N\frac{|a_j|}j\qquad\text{for all }a_1,\dots,a_N\in\mathbb C .$$

> **Corollary 3.** Let $0<\theta<1$, $\theta\ne\frac12$, and $Q\ge1$. There is $c(\theta,Q)>0$ such that the inequality holds for all finite 1-separated $\Lambda\subset\mathbb Z\cup(\theta+\mathbb Z)$ with $\lambda_j-\lambda_1\le Qj$, and all complex coefficients. The number and the lengths of the runs in the two cosets are arbitrary.

*Proof of Corollary 3.* The residues $0$ and $\theta$ lie in an arc of length $\min(\theta,1-\theta)<\frac12$. $\square$

Under the density condition $\lambda_j-\lambda_1\le Qj$, Corollary 3 answers Question 9.4(a) of `paper/mps-inequality` for every $\theta\ne\frac12$. For $\eta=0$ Theorem 2 is the theorem of McGehee, Pigno and Smith (with this density condition).

**Ledger.** Lemmas 1–3, Proposition 4, Theorem 2, Corollary 3: [proved]. Section 5a: [numerical]. What stays open: Section 5.

## 1. The idea

1. If all residues lie in an arc of length $\eta<\frac12$, then $\Lambda$ can be completed to a sequence $(\zeta_n)_{n\in\mathbb Z}$ with $|\zeta_n-n-c|\le\frac\eta2<\frac14$. By Kadec's $\frac14$-theorem the exponentials $e(\zeta_nt)$ form a Riesz basis of $L^2(I)$, on the interval of length exactly 1. So for every $b\in\ell^2$ there is an exactly interpolating $T\in L^2(I)$ with $\|T\|_2\le C\|b\|$. No jump is critical, and flat data are not needed.
2. The argument of McGehee, Pigno and Smith also needs that $\hat T_k$ decays above the block $J_k$. In Theorem B of the sheet this comes from spare length of the interval, which does not exist here. Instead we use that the frequencies below $\lambda_1$ are free: the lattice points near $-2^k$ are displaced slowly by $2$ units in total. This multiplies $\hat T_k$ by a function $V_k$ which is of size $(2^k+|y|)^{-2}$ on the positive axis.

## 2. Tools

For $T\in L^2(I)$ let $\hat T(y)=\int_IT(t)e(yt)dt$ and $PW=\{\hat T:T\in L^2(I)\}$. By Plancherel $\|\hat T\|_{L^2(\mathbb R)}=\|T\|_2$. $C$ denotes absolute constants unless dependence on $\eta$, $Q$ is indicated.

**Lemma 1 (Kadec 1964).** Let $\zeta_n$, $n\in\mathbb Z$, be real with $|\zeta_n-n|\le L<\frac14$. Let $\kappa_L=1-\cos\pi L+\sin\pi L<1$. Then for every $b\in\ell^2(\mathbb Z)$ there is $T\in L^2(I)$ with $\int_IT(t)e(\zeta_nt)dt=b_n$ for all $n$ and $\|T\|_2\le(1-\kappa_L)^{-1}\|b\|$. The same holds for $(\zeta_n+c)_n$ with any real $c$.

*Proof* (Kadec's argument, included for completeness; cf. R. M. Young, *An Introduction to Nonharmonic Fourier Series*, Chapter 1, Theorem 14). Put $x=2\pi t$. The Fourier series of $\cos\delta x$ in $\{1,\cos kx\}$ and of $\sin\delta x$ in $\{\sin(k-\frac12)x\}$ (an orthogonal basis of the odd functions in $L^2(-\pi,\pi)$) give for $|\delta|<\frac12$, $|x|\le\pi$
$$1-e^{i\delta x}=\Bigl(1-\frac{\sin\pi\delta}{\pi\delta}\Bigr)+\sum_{k\ge1}\frac{2(-1)^k\delta\sin\pi\delta}{\pi(k^2-\delta^2)}\cos kx+i\sum_{k\ge1}\frac{2(-1)^k\delta\cos\pi\delta}{\pi((k-\frac12)^2-\delta^2)}\sin(k-\tfrac12)x .$$
Let $m_k,m_k'\ge0$ be the moduli of the coefficients. They are even and, on $[0,\frac14]$, nondecreasing in $\delta$. At $x=\pi$ all terms of the real part have the same sign, and so have those of the imaginary part; hence $\sum_k(m_k(\delta)+m'_k(\delta))=1-\cos\pi|\delta|+\sin\pi|\delta|\le\kappa_L$ for $|\delta|\le L$. With $\delta_n=\zeta_n-n$ and finitely supported $c$, the function $\sum_nc_n(e^{inx}-e^{i\zeta_nx})=\sum_nc_ne^{inx}(1-e^{i\delta_nx})$ is a sum over $k$ of functions $\cos kx\sum_nc_nm(\delta_n)e^{inx}$ and $\sin((k-\frac12)x)\sum_nc_nm'(\delta_n)e^{inx}$ (up to signs). Since the $e^{inx}$ are orthogonal, its norm is at most $\kappa_L\|\sum_nc_ne^{inx}\|$. So $c\mapsto\sum_nc_ne(\zeta_nt)$ equals the unitary map $c\mapsto\sum_nc_ne(nt)$ composed with $1-D$, $\|D\|\le\kappa_L$, and it is an isomorphism $\ell^2\to L^2(I)$ with $\|(\cdot)^{-1}\|\le(1-\kappa_L)^{-1}$. Taking adjoints (and complex conjugates) gives the claim. Multiplication by $e(ct)$ is unitary and turns $\zeta_n$ into $\zeta_n+c$. $\square$

**Lemma 2.** Let $F\in PW$. (a) $\|F'\|_2\le\pi\|F\|_2$. (b) If $X\subset\mathbb R$ is 1-separated, then $\sum_{x\in X}|F(x)|^2\le C\|F\|_2^2$. (c) If moreover $F=0$ on $X$, then $\sum_{x\in X}\int_{|y-x|\le1/2}\bigl|\frac{F(y)}{y-x}\bigr|^2dy\le C\|F\|_2^2$.

*Proof.* (a) $F'(y)=\int_I2\pi it\,T(t)e(yt)dt$ and $|2\pi t|\le\pi$ on $I$. For an interval $K$ of length 1 and $x\in K$, $|F(x)|\le\int_K(|F|+|F'|)$, so $\sup_K|F|^2\le2\int_K(|F|^2+|F'|^2)$. With $K=[x-\frac12,x+\frac12]$, $x\in X$, this gives (b). In (c), $\bigl|\frac{F(y)}{y-x}\bigr|\le\sup_K|F'|$, and the last estimate for $F'$ and (a) give (c). $\square$

**Lemma 3 (the factor $V_k$).** Let $k\ge0$, $D=\max(2^k,16)$, $h=2\chi_D$ with $\chi_D(s)=\frac1{2\log2}\cdot\frac1s$ on $[\frac D2,2D]$ and $0$ elsewhere, $\beta(s)=\int_0^sh$, $y_n=n+\beta(n)$, and
$$V_k(z)=\lim_{R\to\infty}R^{-2}\prod_{n=0}^R\frac{z+y_n}{z+n}.$$
Then $V_k$ is meromorphic, and its only poles are simple poles at points $-n$, $n\ge1$. For real $y$:
(a) $c(2^k+y)^{-2}\le V_k(y)\le C(2^k+y)^{-2}$ for $y\ge0$;
(b) $|V_k(y)|\le C(2^k+|y|)^{-2}\Bigl(1+\frac1{\operatorname{dist}(y,\{0,-1,-2,\dots\})}\Bigr)$ for $y<0$, $y\notin-\mathbb N$;
(c) outside the discs $|z+n|\le\frac14$, $n\ge1$, $|V_k(z)|\le C_k(1+|z|)^{C_k}$. Here $c,C$ are absolute constants.

*Proof.* $h$ satisfies (3.2) of `constructor_A.md` with absolute constants: $h=0$ on $[0,8]$, $0\le h\le\frac2{D\log2}\le\frac14$, $h(s)\le\frac C{1+s}$, $0\le\beta\le2$, $\beta=2$ for $s\ge2D$. So Lemma 4 of that file, whose proof uses only these properties, applies and gives for $y\ge0$ (first claim) and $y<0$ (second claim)
$$|V_k(y)|\asymp\rho(y)\exp\Bigl(-2\int\chi_D(s)\log(1+|y|+s)ds\Bigr)\asymp\rho(y)(2^k+|y|)^{-2},$$
with $\rho=1$ for $y\ge0$ and $\rho(y)=\operatorname{dist}(y,\{-y_n\})/\operatorname{dist}(y,\{-n\})$ for $y<0$; here $\int\chi_D=1$, $\log(1+|y|+s)=\log(2^k+|y|)+O(1)$ on $[\frac D2,2D]$ and $2^k\le D\le16\cdot2^k$. As consecutive $y_n$ have distance $\le\frac54$, $\operatorname{dist}(y,\{-y_n\})\le\frac58$ for $y\le0$, and (b) follows. The poles: $\frac{z+y_0}{z+0}=1$, and $y_n=n+2$ for $n\ge2D$. So for an integer $M\ge2D$
$$V_k(z)=\frac1{(z+M)(z+M+1)}\prod_{n=1}^{M-1}\frac{z+y_n}{z+n},$$
a rational function whose poles are simple and lie in $\{-1,-2,\dots\}$. This also gives (c). $\square$

## 3. Reduction to a Kadec sequence with free negative half-axis

Let $\Lambda$ be as in Theorem 2, with residues in the arc $[a,a+\eta]$. Write $\lambda_j=n_j+a+f_j$, $n_j\in\mathbb Z$, $f_j\in[0,\eta]$. Since $\lambda_{j+1}-\lambda_j\ge1$ and $|f_{j+1}-f_j|\le\eta<1$, $n_{j+1}\ge n_j+1$. For $n\in\mathbb Z$ let $\varphi(n)=f_j$ for the largest $j$ with $n_j\le n$, and $\varphi(n)=f_1$ for $n<n_1$. The numbers $\zeta_n=n+a+\varphi(n)$ satisfy $\zeta_{n_j}=\lambda_j$, $\zeta_{n+1}-\zeta_n\ge1-\eta>\frac12$ and $|\zeta_n-(n+a+\frac\eta2)|\le\frac\eta2<\frac14$. For $n\le n_1$ they form the arithmetic progression $\lambda_1-n_1+n$.

Multiply $f=\sum a_je(\lambda_jt)$ by $e(-(\lambda_1-1)t)$. This does not change $\int_I|f|$, ranks, 1-separation and the condition with $Q$. After this translation and a renumbering we have a real sequence $(z_m)_{m\in\mathbb Z}$, strictly increasing, with
$$z_m=m\ \ (m\le1),\qquad\lambda_1=z_1=1,\qquad\Lambda\subset\{z_m:m\ge1\}, \tag{3.1}$$
and, by Lemma 1 with $L=\frac\eta2$ and a translation: *for every $b\in\ell^2(\mathbb Z)$ there is $T\in L^2(I)$ with $\int_IT(t)e(z_mt)dt=b_m$ for all $m\in\mathbb Z$ and $\|T\|_2\le C(\eta)\|b\|$.* $\tag{3.2}$

As $\lambda_1=1$ and $\Lambda$ is 1-separated, $r(\lambda)\le\lambda$ for $\lambda\in\Lambda$; the density condition gives $\lambda_j\le1+Qj$. So with $J_k=\{\lambda\in\Lambda:2^k\le r(\lambda)<2^{k+1}\}$
$$2^k\le\lambda\le1+Q2^{k+1}\quad(\lambda\in J_k). \tag{3.3}$$

**Proposition 4.** For every $b\in\mathbb C^{J_k}$ there is a function $T_k\in C^1(\mathbb R)$ with support in $I$ such that $\hat T_k(\lambda)=b_\lambda$ for $\lambda\in J_k$, $\hat T_k(\lambda)=0$ for $\lambda\in\Lambda\setminus J_k$, and, with $|b|=(\sum|b_\lambda|^2)^{1/2}$ and $C=C(\eta,Q)$,
$$\|T_k\|_2\le C|b|,\qquad|T_k|\le C2^{k/2}|b|,\qquad\Bigl(\sum_{l=0}^\infty|\hat T_k(y+l)|^2\Bigr)^{1/2}\le C4^ky^{-2}|b|\quad(y\ge1).$$

*Proof.* By Lemma 3(a) and (3.3), $V_k(\lambda)\ge c(Q)4^{-k}$ for $\lambda\in J_k$. Put $b'_m=b_{z_m}/V_k(z_m)$ if $z_m\in J_k$, and $b'_m=0$ for all other $m$; then $\|b'\|\le C4^k|b|$. By (3.2) there is $F\in PW$ with $F(z_m)=b'_m$ for all $m\in\mathbb Z$ and $\|F\|_2\le C\|b'\|\le C4^k|b|$. In particular $F(0)=F(-1)=F(-2)=\dots=0$ (as $J_k\subset[1,\infty)$), and $F=0$ on $\Lambda\setminus J_k$.

Let $E=V_kF$. The poles of $V_k$ are simple and lie in $\{-1,-2,\dots\}$, where $F$ vanishes; so $E$ is entire. $E(\lambda)=V_k(\lambda)b_\lambda/V_k(\lambda)=b_\lambda$ on $J_k$, and $E=0$ on $\Lambda\setminus J_k$. If $F=\hat T$ with $T\in L^2(I)$, then $|F(z)|\le e^{\pi|\operatorname{Im}z|}\int_I|T|$. So Lemma 3(c) gives $|E(z)|\le C_k(1+|z|)^{C_k}e^{\pi|\operatorname{Im}z|}$ outside the discs $|z+n|\le\frac14$. The circles $|z+n|=\frac12$ do not meet these discs (for other $n$), so by the maximum principle the bound holds everywhere, and $E$ has exponential type at most $\pi$.

*Norms.* For $y\ge0$ Lemma 3(a) gives $|E(y)|\le C(2^k+y)^{-2}|F(y)|\le C4^{-k}|F(y)|$. For $y<0$, Lemma 3(b), $F(-n)=0$ for $n\ge0$ and Lemma 2(c) with $X=\{0,-1,-2,\dots\}$ give
$$\int_{-\infty}^0(2^k+|y|)^4|E(y)|^2dy\le C\Bigl(\|F\|_2^2+\sum_{n\ge0}\int_{|y+n|\le1/2}\Bigl|\frac{F(y)}{y+n}\Bigr|^2dy\Bigr)\le C\|F\|_2^2 .$$
So $\int_{\mathbb R}(2^k+|y|)^4|E(y)|^2dy\le C\|F\|_2^2\le C16^k|b|^2$. Hence $\|E\|_2\le C|b|$, and by the Paley–Wiener theorem $E=\hat T_k$ with $T_k\in L^2(I)$, $\|T_k\|_2=\|E\|_2$. By the Cauchy–Schwarz inequality
$$\int_{\mathbb R}|E|\le\Bigl(\int_{\mathbb R}\frac{dy}{(2^k+|y|)^4}\Bigr)^{1/2}C4^k|b|\le C2^{k/2}|b|,\qquad\int_{\mathbb R}|yE(y)|dy<\infty .$$
So $T_k(t)=\int_{\mathbb R}E(y)e(-yt)dy$ is a $C^1$ function on $\mathbb R$; it vanishes outside $I$, hence also at $\pm\frac12$, and $|T_k|\le C2^{k/2}|b|$.

*Decay.* For $y\ge1$ and $l\ge0$, $|E(y+l)|\le Cy^{-2}|F(y+l)|$, and Lemma 2(b) gives the last bound. $\square$

## 4. End of the proof of Theorem 2

Let $u_j=\bar a_j/|a_j|$ ($u_j=1$ if $a_j=0$), $b_{\lambda_j}=u_j/j$. On $J_k$ (at most $2^k$ elements) $|b_\lambda|\le2^{-k}$, so $|b|\le2^{-k/2}$, and Proposition 4 gives $T_k$ with a constant $B=B(\eta,Q)\ge1$:
$$|T_k|\le B,\qquad\|T_k\|_2\le B2^{-k/2},\qquad\Bigl(\sum_{l\ge0}|\hat T_k(y+l)|^2\Bigr)^{1/2}\le B2^{3k/2}y^{-2}\quad(y\ge1).$$
$|T_k|$ is Lipschitz on $\mathbb R/\mathbb Z$, as $T_k\in C^1(\mathbb R)$ vanishes outside $I$. Let $0<\varepsilon\le1$, and let $G_k$ be the damping factors of Lemma 8 of `constructor_A.md` for $v_k=|T_k|/B$ (with the constant $1$ there): $\sum_kv_k|G_k|\le\frac2\varepsilon$, $\|G_k-1\|_2\le4\varepsilon2^{-k/2}$, and $G_k-1=\sum_{l\ge0}\omega_{k,l}e(lt)$. Put $\Phi=\sum_kT_kG_k$; then $|\Phi|\le\frac{2B}\varepsilon$.

Let $\lambda\in J_m$. Then $\hat\Phi(\lambda)-b_\lambda=\sum_kd_k$, $d_k=\int_IT_k(G_k-1)e(\lambda t)dt=\sum_{l\ge0}\omega_{k,l}\hat T_k(\lambda+l)$.
- For $k\ge m$: $|d_k|\le\|T_k\|_2\|G_k-1\|_2\le4B\varepsilon2^{-k}$; these terms add up to at most $8B\varepsilon2^{-m}$.
- For $k<m$: $\lambda\ge2^m\ge1$ by (3.3), and $|d_k|\le\|G_k-1\|_2\cdot B2^{3k/2}\lambda^{-2}\le4B\varepsilon2^k4^{-m}$; these terms add up to at most $4B\varepsilon2^{-m}$.

So $|\hat\Phi(\lambda)-b_\lambda|\le12B\varepsilon2^{-m}\le24B\varepsilon/r(\lambda)$. With $\varepsilon=\frac1{48B}$ this is at most $\frac1{2r(\lambda)}$. Then
$$\frac12\sum_j\frac{|a_j|}j\le\operatorname{Re}\sum_ja_j\hat\Phi(\lambda_j)=\operatorname{Re}\int_I\Phi f\,dt\le96B^2\int_I|f|\,dt.\qquad\blacksquare$$

## 5. What this does for N138

- Two cosets, any structure: under $\lambda_j-\lambda_1\le Qj$ the inequality holds for all 1-separated $\Lambda\subset\mathbb Z\cup(\theta+\mathbb Z)$, $\theta\ne\frac12$, with a constant depending on $\theta$ and $Q$ only. The constant tends to $0$ as $\theta\to\frac12$ in this proof (Kadec's bound).
- Together with Theorem 1 (`constructor_A.md`): the cases still open at length $1$, among sets with $\lambda_j-\lambda_1\le Qj$, are those in which the residues cannot be kept in an arc of length $<\frac12$ (up to translation, on every scale) and in which there are unboundedly many junctions with jumps near $\frac12$ at comparable ranks. The simplest one now seems to be: long runs of equal length $\ell\to\infty$ alternating between $\mathbb Z$ and $\frac12+\mathbb Z$, at ranks $\gg\ell$. (For fixed $\ell$ this is Theorem C of the sheet, with a constant depending on $\ell$.)
- The condition $\lambda_j-\lambda_1\le Qj$ is used only in (3.3), to have $V_k(\lambda)\asymp4^{-k}$ on $J_k$. For sparse sets one would need a localization near each $\lambda\in J_k$; we do not see how to get it at length $1$ in general.
- A common generalization of Theorems 1 and 2 (lacunary junctions with arbitrary jumps, and residues in an arc of length $<\frac12$ inside the pieces) should follow by combining the two constructions. [plan], not claimed.

## 5a. Numerics (evidence only)
`code_A/kadec_dual_test.py`, output `kadec_dual_test.out`: for alternating runs of length $\ell$ in $\mathbb Z$ and $\theta+\mathbb Z$ (first run in $\mathbb Z$) the operator norm of $b\mapsto T_k$, $\ell^2(J_k)\to L^2(I)$ (all data, not only flat ones), was computed on finite sections of the completed sequence. The interpolation conditions hold with errors below $10^{-14}$. The norms lie between $6$ and $10$ for $\theta=0,\frac14,\frac25,\frac12$, $\ell=4$ or $\ell=2^{k-1}$, $k\le8$; most of the size comes from the factor $V_k$ (for $\theta=0$ the norm is about $8.5$). For $\ell=2^{k-1}$ the increments per doubling of $\ell$ are $0.63,0.50,0.38,0.29$ for $\theta=\frac14$ and $0.82,0.79,0.75,0.72$ for $\theta=\frac12$, which fits a bounded norm in the first case and logarithmic growth in the second. For $\theta=\frac25$ they are $0.72,0.67,0.63,0.57$; at these sizes this value is not clearly separated from the critical one.

## 6. Literature and credit
Kadec's theorem: M. I. Kadec, *The exact value of the Paley–Wiener constant*, Dokl. Akad. Nauk SSSR 155 (1964), 1253–1254; English transl. Soviet Math. Dokl. 5 (1964), 559–561; the proof above is the standard one (Young, Chapter 1, Theorem 14; location taken from the citation "[Y4, p. 36]" in the note doi 10.14492/hokmj/1285766658, not checked in the book itself). The dual function is that of McGehee, Pigno and Smith in Nazarov's form. New, as far as I can tell: exact biorthogonality on an interval of length exactly 1 through Kadec's theorem, and the decay taken from the free half-axis (Theorem B of the sheet needs an $L^2$ bound on a shorter interval, which fails for these sets, since they can have density $1$). Searches on 22 December 2026 (web search for the McGehee–Pigno–Smith inequality for perturbed integers, Kadec sequences, length 1): no result found; the survey arXiv:2311.17714 and arXiv:2409.07093 call the case of length 1 open.

## 7. For the auditor: the steps to attack first
1. (3.2): the translation by $a+\frac\eta2$ and the invariance of the Riesz bounds; that (3.1) holds after the renumbering (the points below $\lambda_1$ are exactly $\lambda_1-1,\lambda_1-2,\dots$).
2. Lemma 3(b) for $y<0$; it is the case $h=2\chi_D$ of Lemma 4 of `constructor_A.md`.
3. $E=V_kF$ is entire: the poles of $V_k$ are at $-n$, $n\ge1$, and $F(-n)=0$ because $b'$ is supported on $J_k\subset[1,\infty)$.
4. $b'_m=b_\lambda/V_k(\lambda)$ is of size $4^k|b_\lambda|$: the only use of the density condition.
5. The decay bound: only the values of $V_k$ on $[1,\infty)$ and Lemma 2(b) are used, and in the pairing only frequencies $\lambda+l$, $l\ge0$.

## 8. Proposed sheet text
\textbf{Theorem F.} \emph{For all $0\le\eta<\frac12$ and $Q\ge1$ there is $c=c(\eta,Q)>0$ such that $\int_{-1/2}^{1/2}|\sum_ja_je(\lambda_jt)|\,dt\ge c\sum_j|a_j|/j$ for all complex $a_j$ and all 1-separated $\lambda_1<\dots<\lambda_N$ with $\lambda_j-\lambda_1\le Qj$ whose residues modulo $1$ lie in an arc of length $\eta$.} In particular this holds for all such subsets of $\mathbb Z\cup(\theta+\mathbb Z)$ if $\theta\ne\frac12$, with a constant $c(\theta,Q)$ and any number of runs. The proof uses Kadec's $\frac14$-theorem for the exact biorthogonal functions on $[-\frac12,\frac12]$ and the free frequencies below $\lambda_1$ for their decay.
