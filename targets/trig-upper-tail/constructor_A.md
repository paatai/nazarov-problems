Curated by Paata Ivanisvili

# trig-upper-tail (N095(b), proposed item (11)) — Constructor A

**STATUS: PROVED.** Let $f_L$ be the trigonometric ensemble on $\mathbb T^m=\mathbb R^m/2\pi\mathbb Z^m$ with the cube or the ball cutoff, $V_L=(2\pi L)^m$, and $\nu_\Lambda$ the Nazarov–Sodin constant of the limit field. For every $m\ge2$, $\varepsilon>0$ and $\delta\in(0,1]$ there are $c,C>0$ such that, for all $L\ge1$, $\mathbb P\{N(f_L)>(\nu_\Lambda+\varepsilon)V_L\}\le Ce^{-cL}$ (Theorem A) and $\mathbb P\{N^{\ge\delta}(f_L)>(\nu_\Lambda+\varepsilon)V_L\}\le Ce^{-cL^{m/(m-1)}}$ (Theorem B). For $m=2$ the speed in Theorem B is $L^2=L^m$, the natural one. The proofs run the verified proofs of items (9) (planar analytic kernels) and (10) (Kostlan's ensemble, faces for $m\ge3$) on the scaled torus $\mathbb T_L=\mathbb R^m/2\pi L\mathbb Z^m$ for $F=f_L(\cdot/L)$. The covariance of $F$ is a Dirichlet-type kernel whose decay is slow and not summable over a lattice, so the two places where those proofs used covariance row sums are replaced by two new lemmas. **Lemma Q** gives every joint bound on complex suprema of $F$. It combines the sub-mean-value inequality on polydiscs with a Chernoff bound for $\int|F|^2$ over a complex tube. That integral is a Gaussian quadratic form that is diagonal in the Fourier coefficients, with entries $O(V_L/D)=O(1)$. **Lemma D** gives every joint density bound. A fixed smooth spectral piece of $F$, independent of the rest, has rapidly decaying correlations, and adding an independent field only raises the covariance matrix. Decoupling uses a smooth spectral split $F=F_b+S$. Here $F_b=a_L\,\mathrm{Per}_L(q)*W$ is a periodized moving average of white noise, cut to finite range via Poisson summation. $S$ is an independent thin spectral shell; it is a global perturbation, but Lemma Q shows it is small on all but a few tiles. The means come from Nazarov–Sodin (NS16, Theorem 3) by packing disjoint translates. The planner's per-cell bound $N(F;Q)\le C(1+\log(M_Q/|F(x_Q)|))^m$ is false (Remark 6.2 gives an explicit counterexample) and is not used. The planner's DFT-grid claims are true (Lemma G) but not needed. Literature verdict: new as far as we can tell.

## Claim ledger

| # | Claim | Tag |
|---|---|---|
| NS | $\mathbb EN(f_L)=(\nu_\Lambda+o(1))V_L$ with $\nu_\Lambda>0$, both cutoffs, every $m\ge1$ | [proved] (NS16 Theorems 1 and 3, tameness checked in §1) |
| S | smooth spectral split, periodization by Poisson summation, finite-range truncation, remainder bounds uniform in $L$ | [proved; new] |
| Q | sub-mean-value plus Chernoff bound for $\int_U\lvert H\rvert^2$; joint tails of complex suprema; few bad tiles for the shell | [proved; new] |
| D | joint densities of $(F,\nabla F)$, and of every sub-vector, at separated points, uniformly in $L$ | [proved; new] |
| B, R, M | uniform Bulinskaya; remainder suprema; means of tile counts by packing | [proved] |
| G | cube: grid values on $\frac{2\pi}{2L+1}\mathbb Z^m$ are i.i.d. $N(0,1)$; ball: the grid Gram matrix has spectrum in $[c_m,C_m]$ | [proved] (not used); [numerical] check in `code_A/` |
| F | planner's per-cell bound $N(F;Q)\le C(1+\log(M_Q/\lvert F(x_Q)\rvert))^m$ | [failed] (counterexample, Remark 6.2; [numerical] check) |
| E$_T$ | joint exponential moments of the numbers of zeros on unit segments | [proved; new input, transplanted mechanism] |
| J$_T$ | joint stretched-exponential tails $\prod Ce^{-c\kappa_a^{1/k_a}}$ of box counts on coordinate $k$-planes | [proved; new input, transplanted mechanism] |
| 11.1 | recursion over flat faces on coordinate subtori; boundary family (11.1)–(11.3), $m\ge3$ | [proved] ([KU] 12.4 with the identity chart) |
| A | $\mathbb P\{N(f_L)>(\nu_\Lambda+\varepsilon)V_L\}\le Ce^{-cL}$, every $m\ge2$, both cutoffs | [proved] ($m=2$: §9; $m\ge3$: §11) |
| B | $\mathbb P\{N^{\ge\delta}(f_L)>(\nu_\Lambda+\varepsilon)V_L\}\le Ce^{-cL^{m/(m-1)}}$, every $m\ge2$, both cutoffs | [proved] ($m=2$: §10; $m\ge3$: §11) |
| B$^+$ | Theorem B at speed $L^m$ for $m\ge3$ | [conditional on Lemma U$_T^{(k)}$, $2\le k\le m-1$] (§12) |
| U$_T^{(k)}$ | exponential joint tails for component counts on separated $k$-dimensional coordinate boxes | open; statement only, the smallest missing lemma for B$^+$ (§12.2) |

Written 2026-12-21, 06:06–06:20 PT (literature searches at 05:46 and 06:02 PT, numerical checks at 05:57 PT).

## 0. Sources and conventions

Verified files of this repository, cited by label (all audited):
- [CA] `targets/nodal-concentration-bf/constructor_A.md`: (F1) Kolmogorov–Chentsov, (F2) independence of white noise on disjoint sets.
- [CB] `targets/nodal-concentration-bf/constructor_B.md`: (B6) Jensen's formula, (B11) measurability and outer probability, Lemma T (planar), Lemma H.
- [KL] `targets/kostlan-lower-tail/constructor_A.md`: 8.4 (counts are chart-invariant), 9.1 (stability in $\mathbb R^m$), 9.2 (counting facts), 9.3 (Morrey), 9.4 (Hoeffding over colour classes), 9.5 (few bad cells, Borell–TIS), 10.2 (uniform Bulinskaya).
- [AU] `targets/analytic-upper-tail/constructor_A.md`: Proposition E$^\tau$ (§5), Theorem AU (§7), Theorem AL (§8).
- [KU] `targets/kostlan-upper-tail/constructor_A.md`: 12.2 (Lemma T$_k$), 12.3 (Proposition J$_K^{\rm mix}$, with §7), 12.4 (Lemma 12.1, recursion over faces), 12.5 (Lemma H$_a$), 12.7 (Theorem C), 12.8 (Theorem B″), 12.10 (the missing lemma).
- NS16: F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian random functions*, J. Math. Phys. Anal. Geom. 12 (2016) 205–278, arXiv:1507.02017 (numbering of the arXiv version).

Conventions. $|x|$ is the Euclidean norm, $|x|_\infty$ and $|x|_1$ the sup and $\ell^1$ norms. $\Lambda(x,t)=x+[-\frac t2,\frac t2]^m$. $\mathrm{Crit}_\mu(u;A)=\{x\in A:|u(x)|\le\mu,\ |\nabla u(x)|\le\mu\}$. For a closed set $A$, $N(u;A)$ is the number of components of $Z(u)=u^{-1}(0)$ contained in $A$; $N^{\ge\delta}(u;A)$ counts those of diameter $\ge\delta$. Constants $c,C$ depend only on $m$, the cutoff and the parameters named. Following the owner directive, constants are shown to exist and are not optimized.

# Part I. Setting and new tools

## 1. Setting and the mean

**1.1 The ensembles.** Let $m\ge1$ and let $\Lambda$ be the cube $[-1,1]^m$ or the closed unit ball $\bar B(0,1)$. For the cube $L\in\mathbb N$; for the ball $L\ge1$ is real. Put $\Lambda_L=\mathbb Z^m\cap L\Lambda$, $D=\#\Lambda_L$, let $\Lambda_L^+$ contain exactly one of $\pm k$ for each $k\in\Lambda_L\setminus\{0\}$, and
$$f_L(x)=D^{-1/2}\Big(\xi_0+\sum_{k\in\Lambda_L^+}\sqrt2(\xi_k\cos k\cdot x+\eta_k\sin k\cdot x)\Big),\qquad x\in\mathbb T^m=\mathbb R^m/2\pi\mathbb Z^m,$$
with i.i.d. $N(0,1)$ coefficients. Its covariance is $K_L(x-y)$, $K_L(x)=D^{-1}\sum_{k\in\Lambda_L}e^{ik\cdot x}$, and $K_L(0)=1$.

**(1.1) Dimension.** $[-L/\sqrt m,L/\sqrt m]^m\subset L\Lambda\subset[-L,L]^m$, and $2\lfloor x\rfloor+1\ge x$ for $x\ge0$, so $(L/\sqrt m)^m\le D\le(2L+1)^m\le3^mL^m$. Hence $V_L/D\le A_m:=(2\pi)^mm^{m/2}$ for all $L\ge1$.

**(1.2) The scaled torus.** Let $\mathbb T_L=\mathbb R^m/2\pi L\mathbb Z^m$, $V_L=\operatorname{vol}\mathbb T_L=(2\pi L)^m$, $|y|_T=\min_{n\in\mathbb Z^m}|y-2\pi Ln|_\infty$, and $F(y)=f_L(y/L)$. In complex form
$$F(y)=\sum_{k\in\Lambda_L}h_ke^{ik\cdot y/L},\qquad h_0=D^{-1/2}\xi_0,\quad h_{\pm k}=D^{-1/2}(\xi_k\mp i\eta_k)/\sqrt2\ (k\in\Lambda_L^+).$$
The $h_k$, $k\in\{0\}\cup\Lambda_L^+$, are independent, $h_k$ is circular complex Gaussian for $k\ne0$, $h_{-k}=\bar h_k$ and $\mathbb E|h_k|^2=1/D$. The covariance of $F$ is $k_L(w)=D^{-1}\sum_{\Lambda_L}e^{ik\cdot w/L}$. $F$ extends to an entire function on $\mathbb C^m$, $2\pi L$-periodic in each real direction; we view it on $\mathbb T_L\times\mathbb R^m\ni(x,y)\leftrightarrow x+iy$.

**(1.3) Complex variances.** For both cutoffs $|k/L|_\infty\le1$, so $|k\cdot y/L|\le|y|_1$ and $|(k/L)^\alpha|\le1$. With $\mathbb E[h_k\bar h_{k'}]=D^{-1}\delta_{kk'}$ (circularity gives $\mathbb E[h_kh_k]=0$ for $k\ne0$):
$$\mathbb E|\partial^\alpha F(x+iy)|^2=D^{-1}\sum_{k\in\Lambda_L}|(k/L)^{\alpha}|^2e^{-2k\cdot y/L}\le e^{2|y|_1}\qquad\text{for every multi-index }\alpha.$$
In particular $\operatorname{Var}\partial^\alpha F(x)\le1$ for real $x$.

**(1.4) Counts.** $y\mapsto y/L$ is a homeomorphism $\mathbb T_L\to\mathbb T^m$ that multiplies flat distances by $1/L$. Hence $N(f_L)=N(F)$, the number of components of $Z(F)\subset\mathbb T_L$, and $N^{\ge\delta}(f_L)=N^{\ge\delta}(F)$, the number of components of $Z(F)$ of flat diameter $\ge\delta$ in $\mathbb T_L$. (The task's "diameter $\ge\delta/L$" on $\mathbb T^m$ is diameter $\ge\delta$ on $\mathbb T_L$.) A closed cube $\Lambda(x,t)\subset\mathbb T_L$ with $t<2\pi L$ is embedded, i.e. isometric to its lift; all cubes, balls and polydiscs below have real parts of sup-diameter $<\pi L$, which holds for $L\ge L_0$.

**Lemma NS (the mean) [proved; citation with the hypotheses checked].** Let $F_\Lambda$ be the centred stationary Gaussian field on $\mathbb R^m$ with covariance $k_\Lambda(w)=|\Lambda|^{-1}\int_\Lambda e^{i\xi\cdot w}d\xi$, and let $\nu_\Lambda=\nu(F_\Lambda)$ be its Nazarov–Sodin constant (NS16, Theorem 1: $N_S(R;F_\Lambda)/\operatorname{vol}S(R)\to\nu_\Lambda$). Then $\nu_\Lambda>0$, and $\mathbb EN(f_L)=(\nu_\Lambda+o(1))V_L$ as $L\to\infty$ (through $\mathbb N$ for the cube, through $[1,\infty)$ for the ball).

*Proof.* *Theorem 1.* The spectral measure of $F_\Lambda$ (in NS16's convention $e^{2\pi i\lambda\cdot x}$ it is normalized Lebesgue measure on $\Lambda/2\pi$) has compact support ($\rho1$), no atoms ($\rho2$), and is not supported on a hyperplane ($\rho3$), since $\Lambda$ has interior. NS16 §1.1.2 (proved in Appendix C) shows that every measure violating ($\rho4$) is supported in a quadratic hypersurface; $\Lambda$ has interior, so ($\rho4$) holds and $\nu_\Lambda>0$.
*Tameness* (NS16 Definition "tame", §1.2.6). Use the charts $u\mapsto x+u$ of $\mathbb T^m$ on open cubes of side $<2\pi$. The scaled kernels are $K_{x,L}(u,v)=K_L((u-v)/L)=k_L(u-v)$. (i) *Controllability* (NS16 §1.2.5). With the seminorm of NS16 §1.2.3, $\|K_L\|_{L,Q,k}=\max_{|\alpha|\le k}D^{-1}\sum_{\Lambda_L}(k/L)^{2\alpha}\le1$ for every $k$. Also $C_{x,L}=D^{-1}\sum_{\Lambda_L}(k/L)(k/L)^{\mathsf T}\to|\Lambda|^{-1}\int_\Lambda\xi\xi^{\mathsf T}d\xi$, which is positive definite ($\frac13I$ for the cube, $\frac1{m+2}I$ for the ball), so $\inf_x\det C_{x,L}$ is bounded below for large $L$. (ii) *Translation-invariant limits.* $L^m/D\to|\Lambda|^{-1}$, and the Riemann sums $L^{-m}\sum_{\xi\in L^{-1}\mathbb Z^m\cap\Lambda}e^{i\xi\cdot w}$ converge to $\int_\Lambda e^{i\xi\cdot w}d\xi$ uniformly for $w$ in compact subsets of $\mathbb C^m$, since $\partial\Lambda$ is Lebesgue-null and the integrands are uniformly bounded and equicontinuous there. So $k_L\to k_\Lambda$ uniformly on compact subsets of $\mathbb C^m$, hence with all derivatives on compact subsets of $\mathbb R^m$. For the cube this is the computation of NS16 §2.1 after $x\mapsto2\pi x$. (iii) The limiting spectral measure has no atoms.
*Theorem 3.* $\mathbb T^m$ is compact, so NS16 Theorem 3(i) with $\phi\equiv1$ gives $\mathbb E|N(f_L)/L^m-n_\infty(\mathbb T^m)|\to0$, where $N(f_L)$ is measurable by [KL] 9.2(d) and Lemma B below. This is NS16 §1.5.2. By Theorem 3(ii)–(iii) with Lebesgue measure, the density of $n_\infty$ is the point intensity $\bar\nu(x)=\nu(F_x)$ (Definition "tame"). Here $F_x=F_\Lambda$ for every $x$, so $n_\infty(\mathbb T^m)=(2\pi)^m\nu_\Lambda$, i.e. $\mathbb EN(f_L)=(\nu_\Lambda+o(1))V_L$.
*Countable parameter sets.* NS16 indexes ensembles by a sequence $L\to\infty$. For the ball, $\Lambda_L$ depends only on $\lfloor L^2\rfloor$. Apply the above along $L_n=\sqrt n$; for $L\in[\sqrt n,\sqrt{n+1})$, $f_L=f_{\sqrt n}$ as random functions on $\mathbb T^m$, and $V_L/V_{\sqrt n}\to1$. $\square$

*Remark (normalization).* NS16 §2.1 works on $\mathbb R^m/\mathbb Z^m$, where the cube ensemble of degree $n$ has $\mathbb EN=(\nu'+o(1))n^m$ with $\nu'$ the constant of $u\mapsto F_\Lambda(2\pi u)$. Scaling gives $\nu'=(2\pi)^m\nu_\Lambda$, consistent with the formula above.

## 2. The spectral split and periodization

Fix an even $\chi_0\in C_c^\infty(\mathbb R^m)$ with $0\le\chi_0\le1$, $\chi_0=1$ on $B(0,1)$ and $\operatorname{supp}\chi_0\subset B(0,2)$, and put $\chi_\rho=\chi_0(\cdot/\rho)$. For $0<\omega\le\frac14$ fix an even $\psi_\omega\in C_c^\infty(\mathbb R^m)$ with $0\le\psi_\omega\le1$, $\psi_\omega=1$ on $(1-2\omega)\Lambda$ and $\operatorname{supp}\psi_\omega\subset(1-\omega)\Lambda$ (mollify the indicator of $(1-\frac32\omega)\Lambda$; $\Lambda$ is convex with $0$ in its interior). Let $q_\omega(x)=(2\pi)^{-m}\int\psi_\omega(\xi)e^{i\xi\cdot x}d\xi$. It is real, even and Schwartz, with $\hat q_\omega=\psi_\omega$, where $\hat g(\xi)=\int g(x)e^{-i\xi\cdot x}dx$. For $g\in\mathcal S(\mathbb R^m)$ let $\mathrm{Per}_Lg(y)=\sum_{n\in\mathbb Z^m}g(y+2\pi Ln)$. Let $W$ be white noise on $\mathbb T_L$, extended complex-linearly, and $a_L=(V_L/D)^{1/2}\le A_m^{1/2}$.

**Lemma S [proved; new].** Let $0<\omega\le\frac14$, $q=q_\omega$, $\psi=\psi_\omega$.
(a) *(Poisson.)* For $g\in\mathcal S$: $\mathrm{Per}_Lg\in C^\infty(\mathbb T_L)$, $\partial^\alpha\mathrm{Per}_Lg=\mathrm{Per}_L\partial^\alpha g$, and $\mathrm{Per}_Lg(y)=V_L^{-1}\sum_{k\in\mathbb Z^m}\hat g(k/L)e^{ik\cdot y/L}$.
(b) *(Pointwise bound.)* If $N>m$ and $|g(x)|\le A(1+|x|_\infty)^{-2N}$, then $|\mathrm{Per}_Lg(y)|\le C_{m,N}A(1+|y|_T)^{-N}$ for all $y\in\mathbb T_L$ and $L\ge1$.
(c) *(Split.)* Let $F_b(y)=W(a_L\mathrm{Per}_Lq(y-\cdot))$, and let $S(y)=\sum_{k\in\Lambda_L}h^s_ke^{ik\cdot y/L}$ be independent of $W$, with independent $h^s_k$ ($k\in\{0\}\cup\Lambda^+_L$), $h^s_{-k}=\bar h^s_k$, circular for $k\ne0$, and $\mathbb E|h^s_k|^2=D^{-1}(1-\psi(k/L)^2)$. Then $F_b$ is a real trigonometric polynomial with frequencies $k/L$, $k\in\Lambda_L$, and independent circular coefficients of variance $D^{-1}\psi(k/L)^2$; and $F_b+S$ has the law of $F$. **From now on $F:=F_b+S$**, on a probability space carrying $W$ and $S$.
(d) *(Finite range.)* For $\rho\ge1$ let $F_\rho(y)=W(a_L\mathrm{Per}_L(q\chi_\rho)(y-\cdot))$ and $G_\rho=F_b-F_\rho$. Both have $C^\infty$ versions with $\partial^\alpha F_\rho(y)=W(a_L\mathrm{Per}_L\partial^\alpha(q\chi_\rho)(y-\cdot))$; we use these. If $4\rho<\pi L$ and $A_1,\dots,A_n\subset\mathbb T_L$ have pairwise torus distance $>4\rho$, then $F_\rho|_{A_1},\dots,F_\rho|_{A_n}$ and $S$ are independent.
(e) *(Remainder.)* For every α, $\sup_{L\ge1}\operatorname{Var}\partial^\alpha G_\rho(0)\to0$ as $\rho\to\infty$. For all α, β, $N$ there is $C=C(\alpha,\beta,N,\omega)$ with $|\operatorname{Cov}(\partial^\alpha G_\rho(y),\partial^\beta G_\rho(y'))|\le C(1+|y-y'|_T)^{-N}$ for all $\rho,L\ge1$.
(f) *(Shell.)* $\sigma_S^2:=\operatorname{Var}S(0)=D^{-1}\sum_{\Lambda_L}(1-\psi(k/L)^2)\le D^{-1}\#(\Lambda_L\setminus(1-2\omega)L\Lambda)$, and the right side tends to $1-(1-2\omega)^m\le2m\omega$ as $L\to\infty$. Moreover $\operatorname{Var}\partial^\alpha S(0)\le\sigma_S^2$ for every α.
(g) *(Bulk covariance.)* $k_b(w):=\operatorname{Cov}(F_b(y+w),F_b(y))=D^{-1}\sum_{\Lambda_L}\psi(k/L)^2e^{ik\cdot w/L}=\frac{V_L}D\mathrm{Per}_L((\psi^2)^\vee)(w)$, so $|\partial^\gamma k_b(w)|\le C(\gamma,N,\psi)(1+|w|_T)^{-N}$ for all $L\ge1$.

*Proof.* (a) The series and all its derivatives converge absolutely and uniformly. The Fourier coefficient of $\mathrm{Per}_Lg$ at $e^{ik\cdot y/L}$ is $V_L^{-1}\int_{\mathbb T_L}\mathrm{Per}_Lg(y)e^{-ik\cdot y/L}dy=V_L^{-1}\int_{\mathbb R^m}g(y)e^{-ik\cdot y/L}dy=V_L^{-1}\hat g(k/L)$. These coefficients decay faster than any power of $|k|$, so the Fourier series converges absolutely to the continuous function $\mathrm{Per}_Lg$.
(b) Take the representative $y\in[-\pi L,\pi L]^m$, so $|y|_\infty=|y|_T$. For $n\ne0$, $|y+2\pi Ln|_\infty\ge\pi L|n|_\infty$ and $1+\pi L|n|_\infty\ge(1+\pi L)|n|_\infty/2$, so
$\sum_{n\ne0}|g(y+2\pi Ln)|\le A4^N(1+\pi L)^{-2N}\sum_{n\ne0}|n|_\infty^{-2N}\le C_{m,N}A(1+|y|_T)^{-N}$, since $|y|_T\le\pi L$. The term $n=0$ is $\le A(1+|y|_T)^{-2N}$.
(c) Since $\psi(k/L)\ne0$ forces $k\in(1-\omega)L\Lambda$, (a) gives $\mathrm{Per}_Lq(y-z)=V_L^{-1}\sum_{k\in\Lambda_L}\psi(k/L)e^{ik\cdot y/L}e^{-ik\cdot z/L}$, a finite sum. So $F_b(y)=\sum_{\Lambda_L}h^b_ke^{ik\cdot y/L}$ with $h^b_k=a_LV_L^{-1}\psi(k/L)W_k$, where $W_k=W(\cos(k\cdot/L))-iW(\sin(k\cdot/L))$. On $\mathbb T_L$ the functions $1$, $\cos(k\cdot/L)$, $\sin(k\cdot/L)$ ($k\in\Lambda_L^+$) are orthogonal, with squared norms $V_L$, $V_L/2$, $V_L/2$. So the $W_k$, $k\in\{0\}\cup\Lambda_L^+$, are independent, $W_0\sim N(0,V_L)$, $W_k$ is circular with $\mathbb E|W_k|^2=V_L$, and $W_{-k}=\bar W_k$. Hence $\mathbb E|h^b_k|^2=a_L^2V_L^{-1}\psi^2=D^{-1}\psi(k/L)^2$; $F_b$ is real because ψ is even. The coefficients $h^b_k+h^s_k$ of $F_b+S$ are independent, circular for $k\ne0$, conjugate-symmetric, with variance $D^{-1}$. These are the properties of the $h_k$ in (1.2), and they determine the law of a centred Gaussian vector.
(d) $\mathrm{Per}_L(q\chi_\rho)\in C^\infty(\mathbb T_L)$ has Fourier coefficients $V_L^{-1}\widehat{q\chi_\rho}(k/L)$, which decay faster than any power of $|k|$. Hence the series $F_\rho(y)=\sum_{k\in\mathbb Z^m}a_LV_L^{-1}\widehat{q\chi_\rho}(k/L)W_ke^{ik\cdot y/L}$ converges absolutely in every $C^j(\mathbb T_L)$ almost surely: the expected sum of the $C^j$ norms of its terms is finite. The same holds for $G_\rho$ and $F_b$, and term-by-term differentiation gives the formula for $\partial^\alpha F_\rho$. $\operatorname{supp}(q\chi_\rho)\subset\bar B(0,2\rho)$ and $2\rho<\pi L$, so $F_\rho(y)$ and all its derivatives at $y$ are measurable with respect to $W$ restricted to the closed torus ball of radius $2\rho$ around $y$. Sets at mutual distance $>4\rho$ have disjoint $2\rho$-neighbourhoods, and white noise on disjoint sets is independent ([CA] (F2)). $S$ is independent of $W$ by construction.
(e) Put $g_\rho=q(1-\chi_\rho)$. By Leibniz and $\sup_{\rho\ge1}\|\partial^\gamma\chi_\rho\|_\infty<\infty$, for every $N'$: $|\partial^\alpha g_\rho(x)|\le C_{\alpha,N'}(1+|x|)^{-N'}$ uniformly in $\rho\ge1$, and $A_\rho:=\sup_x(1+|x|_\infty)^{2N}|\partial^\alpha g_\rho(x)|\to0$ as $\rho\to\infty$, because $g_\rho$ vanishes on $B(0,\rho)$ and $q$ is Schwartz. Now $\operatorname{Var}\partial^\alpha G_\rho(0)=a_L^2\|\mathrm{Per}_L\partial^\alpha g_\rho\|^2_{L^2(\mathbb T_L)}$. By (b) with $N=m+1$ this is $\le A_mC^2A_\rho^2\int_{\mathbb R^m}(1+|y|_\infty)^{-2N}dy\to0$, uniformly in $L$. For the covariance: $\int_{\mathbb T_L}\mathrm{Per}_Lu(w-z)\mathrm{Per}_Lv(-z)dz=\mathrm{Per}_L(u*\tilde v)(w)$, where $\tilde v(x)=v(-x)$. With $u=\partial^\alpha g_\rho$ and $v=\partial^\beta g_\rho$, $|u*\tilde v(x)|\le C(1+|x|_\infty)^{-2N}$ uniformly in $\rho\ge1$, by Peetre's inequality $(1+|x|)\le(1+|x-z|)(1+|z|)$. Apply (b).
(f) $1-\psi(k/L)^2\le\mathbf 1[k\notin(1-2\omega)L\Lambda]$. The lattice-point counts of $L\Lambda$ and $(1-2\omega)L\Lambda$ are $(1+o(1))L^m$ times the volumes, since convex boundaries are null. $\operatorname{Var}\partial^\alpha S(0)=D^{-1}\sum(1-\psi^2)(k/L)^{2\alpha}\le\sigma_S^2$.
(g) The first identity follows from (c). For the second apply (a) to $g=(\psi^2)^\vee$, whose Fourier transform is $\psi^2$; the bound follows from (b), with $V_L/D\le A_m$. $\square$

*Why the split is smooth.* A sharp split at the frequency cutoff, or periodizing the sinc-type kernel of $F$ itself, would give remainders with non-summable covariances. The smooth $\psi_\omega$ makes $F_b$ a periodized Schwartz moving average, with all the decay of the planar finite-range scheme. The price is the shell $S$, a global field of small variance $\sigma_S^2\lesssim\omega$ whose covariance has no useful decay. It is handled by Lemma Q and never needs decorrelation, being independent of $W$.

## 3. Lemma Q: complex suprema without decay

For $\tau>0$ let $U_\tau=\mathbb T_L\times[-\tau,\tau]^m$, with area measure $dA=dx\,dy$. Polydiscs are $P(z_0,r)=\{z:|z_l-(z_0)_l|\le r\ \forall l\}$, viewed in $\mathbb T_L\times\mathbb R^m$ when $r<\pi L$.

**Lemma Q [proved; new].** Let $H(z)=\sum_{k\in\Lambda_L}g_ke^{ik\cdot z/L}$, where $g_k$, $k\in\{0\}\cup\Lambda_L^+$, are independent centred Gaussians, $g_0$ is real, $g_k$ is circular for $k\ne0$, $g_{-k}=\bar g_k$, and $s_k=\mathbb E|g_k|^2\le s_{\max}$. Put $\Phi_U=\int_U|H|^2dA$.
(Q1) $\mathbb E|H(x+iy)|^2=\sum_ks_ke^{-2k\cdot y/L}\le e^{2|y|_1}\sum_ks_k$.
(Q2) *(Sub-mean value.)* For every $z_0\in\mathbb C^m$ and $r>0$: $|H(z_0)|^2\le(\pi r^2)^{-m}\int_{P(z_0,r)}|H|^2dA$.
(Q3) *(Chernoff.)* For every Borel $U\subset U_\tau$ and $0\le\theta\le(4V_Ls_{\max}(2\tau)^me^{2m\tau})^{-1}$: $\mathbb Ee^{\theta\Phi_U}\le e^{2\theta\,\mathbb E\Phi_U}$.
For $H=\partial^\alpha F$ and $H=\partial^\alpha S$ we have $s_{\max}\le1/D$ and $\sum s_k\le1$ (resp. $\le\sigma_S^2$), so (Q3) holds for $0\le\theta\le\theta_\tau:=(4A_m(2\tau)^me^{2m\tau})^{-1}$, a constant depending only on $m$ and τ.

*Proof.* (Q1) is the computation (1.3). (Q2): $|H|^2$ is subharmonic in each variable separately, since $H$ is entire. Apply the area mean-value inequality in $z_1$, then in $z_2$, and so on (Fubini). (Q3): write the real coordinates of $(g_k)$ as $\sigma_i\zeta_i$ with ζ standard Gaussian. $\operatorname{Re}H(z)$ and $\operatorname{Im}H(z)$ are linear in ζ, so $\Phi_U=\zeta^{\mathsf T}B_U\zeta$ with $B_U$ symmetric positive semidefinite, and $B_U\preceq B_{U'}$ for $U\subset U'$ (pointwise monotonicity of $\Phi$). By Parseval in $x$ for fixed $y$, $\int_{\mathbb T_L}|H(x+iy)|^2dx=V_L\sum_k|g_k|^2e^{-2k\cdot y/L}$. So $\Phi_{U_\tau}=V_L\sum_k|g_k|^2w_k$ with $w_k=\int_{[-\tau,\tau]^m}e^{-2k\cdot y/L}dy\le(2\tau)^me^{2m\tau}$. Grouping $\pm k$, this is diagonal in ζ with entries $V_Ls_0w_0$ and $V_L\frac{s_k}2(w_k+w_{-k})$, all $\le\beta:=V_Ls_{\max}(2\tau)^me^{2m\tau}$. Hence the eigenvalues $b_i$ of $B_U$ lie in $[0,\beta]$. For $2\theta b_i\le\frac12$, $\mathbb Ee^{\theta\Phi_U}=\prod_i(1-2\theta b_i)^{-1/2}\le\exp(\sum_i2\theta b_i)=\exp(2\theta\operatorname{tr}B_U)=\exp(2\theta\,\mathbb E\Phi_U)$, using $-\frac12\log(1-x)\le x$ on $[0,\frac12]$. For $H=\partial^\alpha F$, $s_k=D^{-1}(k/L)^{2\alpha}$; for $\partial^\alpha S$, $s_k=D^{-1}(1-\psi^2)(k/L)^{2\alpha}$; and $V_L/D\le A_m$ by (1.1). $\square$

The point of (Q3) is that the matrix of $\Phi_{U_\tau}$ in the Fourier coordinates is diagonal with entries $O(V_L/D)=O(1)$, whatever the decay of the covariance. All uses of covariance row sums for suprema in [AU] and [KU] are replaced by the following three consequences.

**Corollary Q4 (joint tails of suprema) [proved].** Let $\rho\ge1$, $4(\rho+1)<2\pi L$, and $\Psi^*_c(\rho)=\max_{P(c,\rho)}|F|$ for $c\in\mathbb T_L$. Then $\mathbb E\Psi^*_c(\rho)^2\le t_*(\rho)^2/4$ with $t_*(\rho):=2(\rho+1)^me^{m(\rho+1)}$. If $(c_a)_{a\in S}$ have pairwise $|c_a-c_b|_T>2(\rho+1)$ and $t_a\ge t_*(\rho)$, then
$$\mathbb P\Big(\bigcap_{a\in S}\{\Psi^*_{c_a}(\rho)>t_a\}\Big)\le\prod_{a\in S}\exp\big(-\tfrac12\theta_{\rho+1}\pi^mt_a^2\big).$$
*Proof.* By (Q2) with $r=1$, $\Psi^*_c(\rho)^2\le\pi^{-m}\int_{P(c,\rho+1)}|F|^2dA$. By (Q1), $\mathbb E\int_{P(c,\rho+1)}|F|^2\le\pi^m(\rho+1)^{2m}e^{2m(\rho+1)}$, which gives the mean bound. The sets $P(c_a,\rho+1)$ are disjoint (their real parts are disjoint cubes) and lie in $U_{\rho+1}$. Let $U$ be their union. On the intersection, $\Phi_U\ge\pi^m\sum_at_a^2$. By Chebyshev and (Q3) with $\theta=\theta_{\rho+1}$, the probability is $\le\exp(-\theta\pi^m\sum_a(t_a^2-2(\rho+1)^{2m}e^{2m(\rho+1)}))$, which is at most the claimed product when $t_a^2\ge4(\rho+1)^{2m}e^{2m(\rho+1)}$. $\square$

**Corollary Q5 (few bad tiles for the shell) [proved].** Let $(Q_j)_{j\in J}$ be closed cubes in $\mathbb T_L$ such that every point lies in at most $N_1$ of the cubes $Q_j+[-1,1]^m$. Let $H\in\{S,\partial_1S,\dots,\partial_mS\}$, $\mu'>0$ and $\delta'\in(0,1]$. If $\sigma_S^2V_L\le\pi^m\mu'^2\delta'|J|/(4N_12^me^{2m})$, then
$$\mathbb P\{\#\{j:\sup_{Q_j}|H|\ge\mu'\}\ge\delta'|J|\}\le\exp\big(-\theta_1\pi^m\mu'^2\delta'|J|/(2N_1)\big).$$
Also $\mathbb E\sup_Q|H|^2\le\pi^{-m}(s'+2)^m2^me^{2m}\sigma_S^2$ for every closed cube $Q$ of side $s'$.
*Proof.* By (Q2) with $r=1$, $\sup_{Q_j}|H|^2\le\pi^{-m}\int_{(Q_j+[-1,1]^m)\times[-1,1]^m}|H|^2dA$. Summing over $j$ gives $\sum_j\sup_{Q_j}|H|^2\le\pi^{-m}N_1\Phi_{U_1}(H)$. On the event the left side is $\ge\mu'^2\delta'|J|$. By (Q1), $\mathbb E\Phi_{U_1}(H)\le V_L2^me^{2m}\sigma_S^2$. Chebyshev and (Q3) with $\theta_1$ give $\le\exp(-\theta_1(\pi^m\mu'^2\delta'|J|/N_1-2V_L2^me^{2m}\sigma_S^2))$, and the hypothesis bounds this by the claim. The mean bound is (Q2) followed by (Q1). $\square$

## 4. Lemma D: joint densities without decay

**Lemma P$_T$ (packing on the torus) [proved].** Let $1\le D'<\pi L$ and let $(y_i)$ be points of $\mathbb T_L$ with pairwise $|y_i-y_{i'}|_T\ge D'$. For $N>m$: $\sum_{i'\ne i}(1+|y_i-y_{i'}|_T)^{-N}\le S_N(D'):=2^{3m}D'^{-N}\sum_{l\ge0}2^{l(m-N)}$, which tends to $0$ as $D'\to\infty$.
*Proof.* The torus sup-balls of radius $D'/2$ around the $y_{i'}$ are disjoint and embedded, with volume $D'^m$. Those with $|y_{i'}-y_i|_T<t$ lie in a sup-ball of radius $t+D'/2$, whose volume is $\le(2t+D')^m$. So $\#\{i':|y_{i'}-y_i|_T<D'2^{l+1}\}\le(2^{l+2}+1)^m\le2^{(l+3)m}$. Sum over the dyadic shells $D'2^l\le|y_{i'}-y_i|_T<D'2^{l+1}$. $\square$

**Lemma D [proved; new].** There are $\lambda_*>0$, $D_*\ge1$ and $L_*$, depending only on $m$ and Λ, such that for $L\ge L_*$ the following holds. For points $(y_i)_{i\in I}$ of $\mathbb T_L$ with pairwise $|y_i-y_{i'}|_T\ge D_*$, the covariance matrix Γ of $((F(y_i),\nabla F(y_i)))_{i\in I}$ satisfies $\lambda_{\min}(\Gamma)\ge\lambda_*$. Hence every sub-vector of dimension $d$ (any choice of coordinates) has a density bounded by $(2\pi\lambda_*)^{-d/2}$.
*Proof.* Only the law of $F$ matters, so use Lemma S(c) with the **fixed** auxiliary $\omega_*=\frac14$: $F\overset d=F_b^*+S^*$, independent. Then $\Gamma=\Gamma_b+\Gamma_s$ with $\Gamma_s\succeq0$, so $\lambda_{\min}(\Gamma)\ge\lambda_{\min}(\Gamma_b)$. The diagonal blocks of $\Gamma_b$ are $\operatorname{diag}(D^{-1}\sum\psi_*^2(k/L),\ D^{-1}\sum\psi_*^2(k/L)\frac kL\frac{k}L^{\mathsf T})$; the cross terms vanish because the weights are even. They converge to $|\Lambda|^{-1}\operatorname{diag}(\int\psi_*^2,\int\psi_*^2\xi\xi^{\mathsf T})=:\Sigma_\infty$, which is positive definite since $\psi_*=1$ on $\frac12\Lambda$. Let $4\lambda_*=\lambda_{\min}(\Sigma_\infty)$ and choose $L_*$ so that the diagonal blocks have $\lambda_{\min}\ge2\lambda_*$ for $L\ge L_*$. The off-diagonal entries are $\pm\partial^{\gamma}k_b^*(y_i-y_{i'})$ with $|\gamma|\le2$. By Lemma S(g) they are $\le C_*(1+|y_i-y_{i'}|_T)^{-m-1}$, where $C_*$ depends only on $\psi_*$ and $m$. By the Schur test and Lemma P$_T$, the off-diagonal part $Y$ has $\|Y\|_{\rm op}\le(m+1)C_*S_{m+1}(D_*)\le\lambda_*$ once $D_*$ is large. Weyl's inequality gives $\lambda_{\min}(\Gamma_b)\ge\lambda_*$. Sub-vectors have principal submatrices of Γ as covariance, and Cauchy interlacing gives $\lambda_{\min}\ge\lambda_*$ for them. $\square$

*Remarks.* (1) The constants of Lemma D do not depend on the shell width ω used in the proofs: λ$_*$, $D_*$, $L_*$ are fixed before ω is chosen. Otherwise the parameter order of §9 would be circular. (2) Every density bound below is for a sub-vector of such a vector. This includes the gradient of $F$ restricted to a coordinate $k$-plane, which is a sub-vector of $\nabla F$. So the spectrum of the restricted field (for the ball, a projected ball) never enters.

## 5. One-tile estimates and the means

**Lemma B (uniform Bulinskaya) [proved; [KL] 10.2 with two inputs replaced].** For $s'\ge1$ and $\varepsilon'>0$ there is $\mu_*(\varepsilon',s')>0$ such that $\mathbb P\{\mathrm{Crit}_\mu(F;Q)\ne\varnothing\}\le\varepsilon'$ for all $\mu\le\mu_*$, all $L\ge L_*$ and every closed cube $Q\subset\mathbb T_L$ of side $\le s'$. Moreover, for every $L\ge1$, almost surely: $F$ has no point where $F$ and $\nabla F$ vanish; for every affine coordinate $k$-plane $P$ ($1\le k\le m$) through a point of a fixed countable set, $F|_P$ has no point where $F|_P$ and $\nabla(F|_P)$ vanish; and $F$ vanishes at no point of a fixed countable set.
*Proof.* [KL] Lemma 10.2 with Corollary 8.2 replaced by (1.3), which bounds the variances of derivatives of order $\le3$ by $1$, and with the density constant $D_m$ replaced by $(2\pi\lambda_*)^{-(m+1)/2}$ from Lemma D (one point). The bound is $2^{m+1}(2\pi\lambda_*)^{-(m+1)/2}(s'+1)^m(1+A\sqrt m)^{m+1}\mu+C_ms'^mA^{-2m}$. For the a.s. statements at a fixed $L$, the vector $(F(y),\nabla F(y))$ has the nondegenerate covariance $\operatorname{diag}(1,D^{-1}\sum_{\Lambda_L}\frac kL\frac kL^{\mathsf T})$, since $\Lambda_L\ni\pm e_l$. The same holds for its sub-vector $(F,\nabla_PF)$, and [KL] 10.2's net argument runs on $P$ (dimension $k$, vector dimension $k+1$). Countable unions of null events are null. $\square$

**Lemma R (remainders on a tile) [proved].** Let $p=2m$ and $Q$ a closed cube of side $\le s'$, $s'\ge1$.
(i) For $|\alpha|\le1$: $\mathbb E\sup_Q|\partial^\alpha G_\rho|^p\le C_m(s'+1)^m\max_{|\beta|\le2}(\operatorname{Var}\partial^\beta G_\rho(0))^{p/2}$. This tends to $0$ as $\rho\to\infty$, uniformly in $L\ge1$ (Lemma S(e)).
(ii) Let $(Q_j)_{j\in J}$ be the tiles $Q_j^{+2}$ of §9 and $H\in\{G_\rho,\partial_lG_\rho\}$. Then $\sigma_H^2:=\max_j\sum_{j'}\sup_{x\in Q_j^{+2},y\in Q_{j'}^{+2}}|\operatorname{Cov}(H(x),H(y))|\le\sigma_W^2$, where $\sigma_W^2=\sigma_W^2(m,\omega)<\infty$ does not depend on $s\ge8$, $\rho\ge1$ or $L$.
*Proof.* (i) [KL] 9.3 on the $\le(s'+1)^m$ unit cubes covering $Q$, with stationarity and Gaussian moments, as in [KL] 10.1. (ii) Lemma S(e) with $N=m+1$: the tile centres form the lattice $s_L\mathbb Z^m/2\pi L\mathbb Z^m$ with $s_L\ge8$, and $|x-y|_T\ge|c_j-c_{j'}|_T-(s_L+4)$, so the sum is $\le C\sum_{t\ge0}(t+1)^{m-1}(1+(ts_L-s_L-4)_+)^{-m-1}$, which is bounded uniformly in $s_L\ge8$. $\square$

**Lemma M (means of tile counts) [proved].** For $s'\ge1$ and $\eta'>0$ there is $L_M(s',\eta')$ such that $\mathbb EN(F;Q)\le(\nu_\Lambda+\eta')(t+1)^m$ for $L\ge L_M$ and every closed cube $Q\subset\mathbb T_L$ of side $t\le s'$.
*Proof.* $F$ is stationary on $\mathbb T_L$, so $\mathbb EN(F;Q)$ depends only on $t$. Let $K=\lfloor2\pi L/(t+1)\rfloor$. The $K^m$ translates $Q+\frac{2\pi L}Ki$, $i\in\{0,\dots,K-1\}^m$, are pairwise disjoint closed cubes, so the components contained in them are distinct and $K^m\mathbb EN(F;Q)\le\mathbb EN(F)=(\nu_\Lambda+o(1))V_L$ by Lemma NS. Finally $V_L/K^m\to(t+1)^m$ uniformly in $t\le s'$. $\square$

No frame term appears, unlike [KU] Lemma 9.4: on the torus, disjoint translates of one cube fill the whole space up to a negligible volume.

## 6. The planner's grid claims and per-cell bound

**Lemma G (DFT grids) [proved; not used].** (a) *Cube, $L\in\mathbb N$.* On the grid $\Gamma_L=\frac{2\pi}{2L+1}\mathbb Z^m/2\pi\mathbb Z^m$ ($D$ points), the values $(f_L(x))_{x\in\Gamma_L}$ are i.i.d. $N(0,1)$. (b) *Any cutoff, any $M\in\mathbb N$.* The Gram matrix $(K_L(x-x'))$ on $\frac{2\pi}M\mathbb Z^m/2\pi\mathbb Z^m$ has eigenvalues $\lambda_\kappa=M^mD^{-1}n_\kappa$, $\kappa\in(\mathbb Z/M)^m$, where $n_\kappa=\#\{k\in\Lambda_L:k\equiv\kappa\bmod M\}$. For the ball with $M=2\lfloor L/\sqrt m\rfloor+1$, $c_m\le\lambda_\kappa\le C_m$.
*Proof.* (a) $K_L(x)=\prod_lD_L(x_l)/(2L+1)$ with the Dirichlet kernel $D_L(t)=\sin((2L+1)t/2)/\sin(t/2)$. It vanishes at $t\in\frac{2\pi}{2L+1}(\mathbb Z\setminus(2L+1)\mathbb Z)$, so the covariance matrix of the grid values is the identity. (b) The matrix is a convolution on $(\mathbb Z/M)^m$, diagonalized by the characters: $\sum_jK_L(2\pi j/M)e^{-2\pi i\kappa\cdot j/M}=D^{-1}\sum_{k\in\Lambda_L}\sum_je^{2\pi i(k-\kappa)\cdot j/M}=M^mD^{-1}n_\kappa$. For the ball, $[-L/\sqrt m,L/\sqrt m]^m\subset LB$ contains $M$ consecutive integers in each coordinate, so $n_\kappa\ge1$; and $n_\kappa\le(2L/M+1)^m$. With $M\ge L/\sqrt m$ and (1.1) this gives the bounds. $\square$
`code_A/checks.py` confirms (a) and the formula in (b) to machine precision, for $m=2,3$ (output in `code_A/checks_output.txt`) [numerical]. The planner's claims are correct, but the proof does not use them. The near-critical events of Proposition J$_T$ concern points of a mesh adapted to the event, not a fixed DFT grid, so arbitrary separated points are needed, and Lemma D supplies them.

**Remark 6.2 (the planner's per-cell bound is false) [failed].** The planner's step 2 asserted, deterministically for trigonometric polynomials in the span, $N(F;Q)\le C(1+\log(M_Q/|F(x_Q)|))^m$ for scaled cells $Q$ of side $O(1)$, with $x_Q$ the centre of $Q$ and $M_Q$ the maximum of $|F|$ on a complex polydisc of radius $O(1)$ around $x_Q$. This fails for every $C$. Take $m=2$, $Q=[-\frac12,\frac12]^2$, polydisc radius $1$, integers $4\le n\le L$, and
$$u(x_1,x_2)=L^2\big(1-\cos\tfrac{x_1-1/10}L\big)-5^{-n}\,T_n\big(2L\sin\tfrac{x_2}L\big),$$
with $T_n$ the Chebyshev polynomial. Its frequencies are $(0,0)$, $(\pm\frac1L,0)$ and $(0,\frac jL)$ with $|j|\le n\le L$. So $u$ lies in the support of the law of $F$, for both cutoffs and every $m\ge2$ (add $\sum_{l\ge3}L^2(1-\cos(x_l/L))$ for $m\ge3$, which turns ovals into spheres).
- *Many components.* For $|x_2|\le\frac12$, $w=2L\sin(x_2/L)$ increases through an interval containing $[-0.95,0.95]$ (as $2L\sin\frac1{2L}\ge2\sin\frac12>0.95$), and $|T_n(w)|\le1$. The zeros of $T_n$ are simple. So over the closure $\bar I$ of each maximal interval $I\subset(-0.95,0.95)$ of $\{T_n>0\}$ (in the variable $w$), the zero set of $u$ is one closed curve $\{2L^2\sin^2\frac{x_1-0.1}{2L}=5^{-n}T_n(w)\}$, within distance $3\cdot5^{-n/2}\le0.12$ of the line $x_1=0.1$. Nearby, on both sides of $\bar I$, $T_n<0$ and $u>0$. So each such curve is a component of $Z(u)$ contained in $Q$, and distinct intervals give distinct components. Since $T_n(\cos\vartheta)=\cos n\vartheta$ and $\arccos(0.95)<0.32$, there are $\ge\frac{\pi-0.64}{2\pi}n-1\ge0.39n-1$ such intervals, so $N(u;Q)\ge0.39n-1$.
- *Bounded right side.* On the polydisc, $|L\sin(z/L)|\le L\sinh(1/L)\le1.18$ and $|T_n(w)|\le(|w|+\sqrt{|w|^2+1})^n\le5^n$ for $|w|\le2.36$; also $|L^2(1-\cos\frac{z-0.1}L)|=2|L\sin\frac{z-0.1}{2L}|^2\le2\sinh^2(0.55)<1$. So $M_Q\le2$. And $|u(0)|\ge L^2(1-\cos\frac{0.1}L)-5^{-n}\ge0.0049-0.0016$.
Hence the right side is $\le C(1+\log(2/0.0033))^2\le55C$, while $N(u;Q)\to\infty$ as $n\to\infty$ (with $L\ge n$). `code_A/checks.py`, part (3), checks this with $\varepsilon=(2+\sqrt5)^{-n}$ and $L=60$: 29 ovals for $n=60$, with $(1+\log(M_Q/|u(0)|))^2\approx41$ for every $n\ge8$ [numerical]. The sheet already records the analogous fact for the Bargmann–Fock field (item (7)). What survives of the planner's step 2 is the one-dimensional version, Jensen's bound for zeros on segments (Proposition E$_T$), and the sum bound $\sum_QM_Q^2\lesssim\int_{\rm tube}|F|^2$, which is Lemma Q. Components inside cells are controlled instead by low-degree approximation plus near-critical extrema (Proposition J$_T$), whose joint probabilities come from Lemma D.

## 7. Proposition E$_T$: zeros on unit segments

**Proposition E$_T$ [proved; new input, mechanism of [AU] Proposition E$^\tau$].** Let $N_0\ge1$. There are $\theta_{\rm E}>0$, $C_{\rm E}\ge1$ and $L_{\rm E}$, depending only on $m$, Λ and $N_0$, such that the following holds for $L\ge L_{\rm E}$. Let $\mathcal E$ be a finite family (repetitions allowed) of closed segments in $\mathbb T_L$, each of length $\le1$ and parallel to a coordinate axis, such that every closed Euclidean ball of radius $1$ in $\mathbb T_L$ contains the midpoints of at most $N_0$ members of $\mathcal E$. Then
$$\mathbb E\exp\Big(\theta_{\rm E}\sum_{e\in\mathcal E}\#(Z(F)\cap e)\Big)\le C_{\rm E}^{|\mathcal E|}.$$
By Hölder the same bound holds for every $\theta'\in(0,\theta_{\rm E}]$ with the same $C_{\rm E}$.

*Proof.* Let $n=|\mathcal E|$, and let $K_m$ be the number of closed unit balls needed to cover a cube of side $4$ in $\mathbb R^m$.
*Step 1 (Jensen).* For $e\in\mathcal E$ with midpoint $c_e$ and direction $v_e\in\{e_1,\dots,e_m\}$, $\phi_e(\zeta)=F(c_e+\zeta v_e)$ is entire. Put $\Psi^*_e=\max_{|\zeta|\le1}|\phi_e|$. The zeros of $F$ on $e$ are zeros of $\phi_e$ in $[-\frac12,\frac12]$, and a.s. $F(c_e)\ne0$ for all $e$ (Lemma B). So by [CB] (B6) with radius $1$, a.s. $\#(Z(F)\cap e)\le\log_2(\Psi^*_e/|F(c_e)|)$. With $a=\theta/\log2$ and Cauchy–Schwarz,
$\mathbb Ee^{\theta\sum_e\#(Z\cap e)}\le(\mathbb E\prod_e(\Psi^*_e)^{2a})^{1/2}(\mathbb E\prod_e|F(c_e)|^{-2a})^{1/2}$.
*Step 2 (first factor, by Lemma Q).* By (Q2) with $r=1$, $(\Psi^*_e)^2\le\pi^{-m}\int_{U_e}|F|^2dA$ with $U_e=P(c_e,2)\subset U_2$. A point $x+iy$ lies in $U_e$ only if $|c_e-x|_T\le2$. The cube $x+[-2,2]^m$ is covered by $K_m$ unit balls, so each point lies in at most $N_1=K_mN_0$ of the $U_e$. Let $U=\bigcup_eU_e$. Then $\sum_e(\Psi^*_e)^2\le\pi^{-m}N_1\Phi_U$, and $\mathbb E\Phi_U\le\sum_e|U_e|e^{4m}\le16^me^{4m}n$ by (Q1), since $|U_e|=(4\pi)^m$. By AM–GM, $\prod_e(\Psi^*_e)^{2a}\le(\sum_e(\Psi^*_e)^2/n)^{an}\le(N_1\Phi_U/(\pi^mn))^{an}$. Since $x^k\le(k/(e\theta'))^ke^{\theta'x}$ for $x,k,\theta'>0$, (Q3) with $\theta'=\theta_2$ gives $\mathbb E\Phi_U^{an}\le(an/(e\theta_2))^{an}e^{2\theta_2\cdot16^me^{4m}n}$. Hence, for $a\le1$,
$$\mathbb E\prod_e(\Psi^*_e)^{2a}\le\Big(\frac{N_1a}{e\pi^m\theta_2}\Big)^{an}e^{2\theta_216^me^{4m}n}\le A_1^n,\qquad A_1:=\max\Big(1,\frac{N_1}{e\pi^m\theta_2}\Big)e^{2\theta_216^me^{4m}}.$$
This replaces the Borell–TIS step of [AU], whose variance proxy was a covariance row sum.
*Step 3 (second factor, by Lemma D).* Join $e\ne e'$ when $|c_e-c_{e'}|_T<D_*$. A torus sup-ball of radius $D_*$ is covered by $K'_m(D_*+1)^m$ unit balls, so the maximal degree is $<P:=N_0K'_m(D_*+1)^m$. Greedy colouring gives $P$ classes, each with pairwise $|c_e-c_{e'}|_T\ge D_*$; repeated segments fall into different classes. By Hölder, $\mathbb E\prod_e|F(c_e)|^{-2a}\le\prod_p(\mathbb E\prod_{e\in\mathcal E_p}|F(c_e)|^{-2aP})^{1/P}$. Within a class, Lemma D bounds the density of every sub-vector $(F(c_e))_{e\in S'}$ by $(2\pi\lambda_*)^{-|S'|/2}$. With $b=2aP\le\frac12$, $|t|^{-b}\le1+|t|^{-b}\mathbf 1_{|t|<1}$, and expanding the product,
$\mathbb E\prod_{i\le l}|F(x_i)|^{-b}\le\sum_{S'}(2\pi\lambda_*)^{-|S'|/2}(\int_{-1}^1|t|^{-b}dt)^{|S'|}\le\varpi^l$ with $\varpi:=1+4(2\pi\lambda_*)^{-1/2}$. So the second factor is $\le\varpi^n$.
*Step 4.* Take $\theta_{\rm E}=\log2\cdot\min(1,\frac1{4P})$, so that $a\le1$ and $2aP\le\frac12$; take $C_{\rm E}=(A_1\varpi)^{1/2}$ and $L_{\rm E}=\max(L_*,\pi^{-1}(D_*+4))$. $\square$

## 8. Proposition J$_T$: box counts on coordinate planes

A *coordinate $k$-chart* is a pair $(c,O)$ with $c\in\mathbb T_L$ and $O:\mathbb R^k\to\mathbb R^m$, $O(u)=\sum_{i\le k}u_ie_{l_i}$, for distinct $l_1,\dots,l_k$. Put $P_{c,O}(w)=F(c+Ow)$ for $w\in\mathbb C^k$ (entire), and let $N(P_{c,O};E)$ be the number of components of $Z(P_{c,O}|_{\mathbb R^k})$ contained in $E\subset\mathbb R^k$. For $2R<\pi L$ the map $u\mapsto c+Ou$ is an isometry from a neighbourhood of $\bar B(0,R)$ onto a neighbourhood of $c+O\bar B(0,R)$ in the affine coordinate subtorus $\mathbb T_{c,O}\cong\mathbb R^k/2\pi L\mathbb Z^k$. So by the proof of [KL] 8.4, $N(P_{c,O};E)$ is the number of components of $Z(F|_{\mathbb T_{c,O}})$ contained in $c+OE$. By Lemma B, a.s. $\nabla P_{c,O}\ne0$ on $Z(P_{c,O})\cap\mathbb R^k$ for every chart with $c$ in a fixed countable set.

**Lemma T$_k$ [proved; [KU] 12.2 ($k\ge2$), [CB] Lemma T ($k=2$)].** Let $Q\subset\mathbb R^k$ be compact convex, $O\supset Q$ open, $u\in C^2(O)$ with $\nabla u\ne0$ on $Z(u)$. If $P$ is a real polynomial of degree $\le d$ with $|u-P|\le\tau$ on $Q$, then $N(u;Q)\le2(d-1)^k+E_{2\tau}(u;Q)$. Here $E_{2\tau}(u;Q)$ is the number of local extrema $x\in Q$ of $u$ with $0<|u(x)|\le2\tau$.

**Proposition J$_T$ [proved; new input, mechanism of [KU] 12.3 and §7].** Let $R\ge1$. There are $D_J,C_J,L_J$, depending only on $m$, Λ and $R$, such that with $c_J=(\log2)/32$ the following holds for $L\ge L_J$. Let $(c_a,O_a)_{a\in S}$ be coordinate $k_a$-charts with $2\le k_a\le m$ and pairwise $|c_a-c_b|_T\ge D_J$. Let $E_a\subset\bar B(0,R)\subset\mathbb R^{k_a}$ be compact convex and $\kappa_a\ge1$ integers. Then
$$\mathbb P\{N(P_a;E_a)\ge\kappa_a\ \forall a\in S\}\le\prod_{a\in S}C_Je^{-c_J\kappa_a^{1/k_a}},\qquad P_a:=P_{c_a,O_a}.$$
For one chart: $\mathbb EN(P_{c,O};E)\le C_1(R):=\max_{2\le k\le m}\sum_{\kappa\ge1}C_Je^{-c_J\kappa^{1/k}}$.

*Proof.* Write $k=k_a$, $\rho_J=2R+3$, and $\Psi^*_a=\max_{D(0,\rho_J)}|P_a|$ over the polydisc $D(0,\rho_J)\subset\mathbb C^k$. Since $c_a+O_aD(0,\rho_J)\subset P(c_a,\rho_J)$, we have $\Psi^*_a\le\Psi^*_{c_a}(\rho_J)$ in the notation of Corollary Q4.
*Step 0.* It suffices to treat $\kappa_a\ge\kappa_0(R)$. For the remaining $a$, drop the condition and take $C_J\ge e^{c_J\kappa_0}$.
*Step 1 (low degree).* Let $d_a=\lfloor(\kappa_a/4)^{1/k}\rfloor+2$, so that $2(d_a-2)^k\le\kappa_a/2<\kappa_a$ and $d_a\ge(\kappa_a/4)^{1/k}+1$. Let $T_{d_a}$ be the Taylor polynomial of $P_a$ at $0$ of degree $<d_a$. There are $\le(l+1)^{k-1}$ multi-indices of order $l$, so Cauchy's estimates on $D(0,2R)$ give $|P_a-T_{d_a}|\le\tau_a:=\Psi^*_a\sum_{l\ge d_a}(l+1)^{k-1}2^{-l}\le C_kd_a^{k-1}2^{-d_a}\Psi^*_a$ on $[-R,R]^k$. By Lemma T$_k$, a.s. on $\{N(P_a;E_a)\ge\kappa_a\}$ there is a local extremum $x\in E_a$ of $P_a$ with $0<|P_a(x)|\le2\tau_a$.
*Step 2 (a near-critical grid point).* Let $t_a=2^{d_a/(2(k+1))}$, $\eta_a=2C_kd_a^{k-1}2^{-d_a}t_a$, $K_a=2kt_a$, $h_a=\eta_a/(K_a\sqrt k)$, and $\alpha_a=\{\Psi^*_a>t_a\}$. On $\alpha_a^c$: $|P_a(x)|\le\eta_a$, and Cauchy on unit polydiscs around real points of $\bar B(0,R+2)$ gives $\|D^2P_a\|_{\rm op}\le K_a$ there. The nearest $y\in h_a\mathbb Z^k$ to $x$ has $|y-x|\le\eta_a/(2K_a)\le\frac12$, $|\nabla P_a(y)|\le\eta_a/2$ and $|P_a(y)|\le2\eta_a$. So a.s. $\{N(P_a;E_a)\ge\kappa_a\}\subset\alpha_a\cup\gamma_a$, where $\gamma_a=\{\exists y\in h_a\mathbb Z^k\cap\bar B(0,R+1):|P_a(y)|\le2\eta_a,\ |\partial_lP_a(y)|\le\eta_a\ \forall l\le k\}$.
*Step 3 (joint bounds).* (α) The centres are $D_J>2(\rho_J+1)$ apart and $t_a\ge t_*(\rho_J)$ for $\kappa_a\ge\kappa_0$. So Corollary Q4 gives $\mathbb P(\bigcap_{A}\alpha_a)\le\prod_Aa_a$ for every $A\subset S$, with $a_a=\exp(-\frac12\theta_{\rho_J+1}\pi^m2^{d_a/(k+1)})$. This replaces Lemma N (N2) of [KU]. (γ) Fix $y_a\in h_a\mathbb Z^k\cap\bar B(0,R+1)$ for $a\in G$. The vector $(P_a(y_a),\nabla P_a(y_a))_{a\in G}$ is a sub-vector of $((F,\nabla F)(z_a))_{a\in G}$ with $z_a=c_a+O_ay_a$, and $|z_a-z_b|_T\ge D_J-2(R+1)\ge D_*$. By Lemma D its density is $\le(2\pi\lambda_*)^{-\sum_G(k_a+1)/2}$; this replaces Lemma N (N3) of [KU]. The box has volume $\prod_G4\eta_a(2\eta_a)^{k_a}$, and there are $\le\prod_G(2(R+2)/h_a)^{k_a}$ choices. So $\mathbb P(\bigcap_G\gamma_a)\le\prod_Gg_a$ with $g_a=C(R,k)\eta_a(\eta_a/h_a)^{k}=C(R,k)\eta_aK_a^k=C(R)d_a^{k-1}2^{-d_a/2}$.
*Step 4 (min trick).* For each splitting $S=A\sqcup G$, $\mathbb P(\bigcap_A\alpha_a\cap\bigcap_G\gamma_a)\le(\prod_Aa_a\prod_Gg_a)^{1/2}$. Summing over the $2^{|S|}$ splittings gives $\le\prod_S(a_a^{1/2}+g_a^{1/2})$. Both terms are $\le C(R)2^{-d_a/8}\le C(R)\exp(-\frac{\log2}8(\kappa_a/4)^{1/k})\le C(R)e^{-c_J\kappa_a^{1/k}}$, since $4^{-1/k}\ge\frac12$. Take $D_J=\max(D_*+2R+2,\,2\rho_J+3)$ and $L_J=\max(L_*,\pi^{-1}(D_J+\rho_J+2))$. The one-chart bound follows by summing the tail. $\square$

# Part II. The case $m=2$

## 9. Theorem A for $m=2$

> **Theorem A ($m=2$) [proved].** For both cutoffs and every $\varepsilon>0$ there are $c>0$, $C<\infty$ with $\mathbb P\{N(f_L)>(\nu_\Lambda+\varepsilon)V_L\}\le Ce^{-cL}$ for all $L\ge1$ ($L\in\mathbb N$ for the cube).

This is the proof of [AU] Theorem AU (itself [CB] Theorem B), run on $\mathbb T_L$ with the inputs of §§2–8. Everything in this section is written for general $m$; only the grid term (E1) uses $m=2$, and §11 replaces it for $m\ge3$. By (1.4) we work with $F=F_b+S$ on $\mathbb T_L$. Measurability is as in [CB] (B11) and [KL] 9.2(d), using Lemma B.

**9.1 Setting.** Let $\eta=\varepsilon/7$ and $s\ge8$. For $2\pi L\ge2s$ let $n_L=\lfloor2\pi L/s\rfloor$ and $s_L=2\pi L/n_L\in[s,2s]$. The tiles are $Q_j=\Lambda(s_Lj,s_L)$, $j\in J=(\mathbb Z/n_L\mathbb Z)^m$, a tiling of $\mathbb T_L$, with $Q_j^{+1}=\Lambda(s_Lj,s_L+2)$ and $Q_j^{+2}=\Lambda(s_Lj,s_L+4)$. Then $|J|s_L^m=V_L$ and $|J|^{1/m}=n_L\ge\pi L/s$. Write $F=F_\rho+G$, $G:=G_\rho+S$ (Lemma S). Define:
- $\mathrm{Good}_j=\{\mathrm{Crit}_{2\mu}(F;Q_j^{+2})=\varnothing\}\cap\{\sup_{Q_j^{+2}}|G|<\mu,\ \sup_{Q_j^{+2}}|\nabla G|<\mu\}$;
- $\tilde Y_j=N(F_\rho;Q_j^{+1})$ and $\tilde X_j=\min(\tilde Y_j,M)\,\mathbf 1[\mathrm{Crit}_\mu(F_\rho;Q_j^{+2})=\varnothing]$, a $[0,M]$-valued measurable function of $F_\rho|_{Q_j^{+2}}$ ([KL] 9.2(c),(d));
- $S_j=N(F;Q_j^{+2})$ and $b_j=\mathbf 1[\mathrm{Crit}_{3\mu}(F_\rho;Q_j^{+2})\ne\varnothing]$.

**(9.1) Stability.**
$$N(F;Q_j)\le\tilde Y_j\le S_j\ \text{ on }\mathrm{Good}_j;\qquad\tilde Y_j\le S_j\ \text{ on }\{\mathrm{Crit}_\mu(F_\rho;Q_j^{+2})=\varnothing,\ \sup_{Q_j^{+2}}|G|<\mu\}.$$
*Proof.* $Q_j^{+2}$ is embedded; lift to $\mathbb R^m$. The first inequality is [KL] 9.1 with $u=F$, $g=-G$ and both thresholds $2\mu$ ($\ell=1$): each component Γ of $Z(F)$ in $Q_j$ gets an injectively assigned component of $Z(F_\rho)$ in the $1$-neighbourhood of Γ, which lies in $Q_j^{+1}$. By [KL] 9.2(a) the lifted components are components in $\mathbb T_L$. On $\mathrm{Good}_j$, $\mathrm{Crit}_\mu(F_\rho;Q_j^{+2})=\varnothing$: a point of it would lie in $\mathrm{Crit}_{2\mu}(F;Q_j^{+2})$. So the second inequality (with $u=F_\rho$, $g=G$, thresholds $\mu$) gives $\tilde Y_j\le S_j$ both on $\mathrm{Good}_j$ and on the second event. $\square$

**(9.2) Tile decomposition.** $N(F)\le\sum_JN(F;Q_j)+B$, where $B$ is the number of components of $Z(F)$ meeting $\bigcup_J\partial Q_j$. A component meeting no $\partial Q_j$ lies in the disjoint union of the open tiles, and being connected it lies in one of them.

**(9.3) Truncation.** $N(F;Q_j)\le\tilde X_j+(S_j-M)_++M\mathbf 1[\mathrm{Good}_j^c]$. On $\mathrm{Good}_j$: if $\tilde Y_j\le M$, then $N(F;Q_j)\le\tilde X_j$; otherwise $N(F;Q_j)\le S_j\le M+(S_j-M)_+$. Off $\mathrm{Good}_j$: $N(F;Q_j)\le S_j$.

**9.2 Parameters,** chosen in this order. None of $\theta_{\rm E},C_{\rm E},D_J,C_J,\lambda_*,D_*,\mu_*$ depends on ω or ρ, because they are properties of the law of $F$ (Lemma D uses the fixed $\psi_{1/4}$).
- **(s1)** $s\ge9\log C_{\rm E}/(\theta_{\rm E}\eta)$, with $\theta_{\rm E},C_{\rm E}$ from Proposition E$_T$ for $N_0=6$.
- **(s2)** $(1+5/s)^m(\nu_\Lambda+\eta/2)\le\nu_\Lambda+\eta$.
- **(J)** $R_s=\sqrt m(s+2)$, so that $Q_j^{+2}-s_Lj\subset\bar B(0,R_s)$; $D_J,C_J,L_J$ from Proposition J$_T$ with $R=R_s$; $P_1=(2\lceil D_J/s\rceil+1)^m$.
- **(M)** $M\in\mathbb N$ with $M\ge\eta s^m$ and $M\ge M_0(C_J,c_J,\frac1m,\eta s^m,P_1)$ of [KU] Lemma H$_{1/m}$(i). Put $\bar\delta=\eta s^m/(4(m+1)M)\in(0,1]$.
- **(μ)** $\mu\in(0,1]$ with $\mathbb P\{\mathrm{Crit}_{6\mu}(F;Q)\ne\varnothing\}\le\eta s^m/(4M)$ for every closed cube $Q$ of side $\le2s+4$ and $L\ge L_*$ (Lemma B).
- **(ω)** $\omega\in(0,\frac14]$ and $L_\omega$ such that for $L\ge L_\omega$ and every closed cube $Q$ of side $\le2s+4$:
  (ω1) $M\,\mathbb P\{\sup_Q|S|\ge\mu/2\}\le\eta s^m/2$;
  (ω2) $\mathbb P\{\sup_Q|S|\ge3\mu/2\}+\mathbb P\{\sup_Q|\nabla S|\ge3\mu/2\}\le\eta s^m/(8M)$;
  (ω3) $\sigma_S^2\le\pi^m\mu^2\bar\delta/(16m\,8^me^{2m}s^m)$.
  By Chebyshev and the mean bound of Corollary Q5 (with $|\nabla S|^2\le\sum_l|\partial_lS|^2$), all three follow from $\sigma_S^2\le\bar\sigma^2$ for some $\bar\sigma^2(m,s,\eta,M,\mu)>0$. By Lemma S(f), take ω with $2m\omega\le\bar\sigma^2/2$, and then $L_\omega$.
- **(ρ)** $\rho\ge1$ such that, for all $L\ge1$ and every closed cube $Q$ of side $\le2s+4$ (Lemma R(i)):
  (ρ1) $M\,\mathbb P\{\sup_Q|G_\rho|\ge\mu/2\}\le\eta s^m/2$;
  (ρ2) $\mathbb P\{\sup_Q|G_\rho|\ge3\mu/2\}+\mathbb P\{\sup_Q|\nabla G_\rho|\ge3\mu/2\}\le\eta s^m/(8M)$;
  (ρ3) $(\mathbb E\sup_QH^2)^{1/2}\le\mu\sqrt{\bar\delta}/(4\sqrt m)$ for $H\in\{G_\rho,\partial_1G_\rho,\dots,\partial_mG_\rho\}$.
  Then $P_2=(2\lceil(4\rho+4)/s\rceil+3)^m$.
- **(L)** $L_0\ge\max(L_{\rm E},L_J,L_*,L_\omega,L_M(2s+4,\eta/2))$, with $2\pi L_0\ge8(2s+4\rho+D_J+8)$ and $(\pi L_0/s)^m\ge P_1/(\eta s^m)$.

*Colour classes.* (i) For (E2) and (E4) we need classes in which the $Q_j^{+2}$ are pairwise at torus distance $>4\rho$. Join $j\ne j'$ when $d_T(Q_j^{+2},Q_{j'}^{+2})\le4\rho$; this forces $|s_L(j-j')|_T\le4\rho+s_L+4$, so the degree is $<P_2$, and greedy colouring gives $P_2$ classes. Residues mod $p$ are not used: they are not well defined on $(\mathbb Z/n_L)^m$ unless $p\mid n_L$. By Lemma S(d) (and $4\rho<\pi L$), the variables $\tilde X_j$ (resp. $b_j$) are independent within a class. (ii) For (E3), join $j\ne j'$ when $|s_Lj-s_Lj'|_T<D_J$; greedy colouring gives $P_1$ classes with centres $\ge D_J$ apart.

**9.3 The exceptional events.** Let $L\ge L_0$.
- **(E1) Grid term ($m=2$).** Divide each edge of each tile into $\lceil s_L\rceil$ closed segments of length $s_L/\lceil s_L\rceil\in[\frac89,1]$, and let $\mathcal E_{\rm grid}$ be the family of these segments; then $|\mathcal E_{\rm grid}|=2\lceil s_L\rceil|J|\le2(s_L+1)|J|$. The midpoints lie on lines $x_l\in s_L\mathbb Z$ at spacing $\ge s_L\ge8$, with spacing $\ge\frac89$ along each line. So a closed unit ball meets one line of each direction and contains $\le3$ midpoints on it: $N_0=6$. The segments cover $\bigcup\partial Q_j$, and distinct components are disjoint, so $B\le\sum_{\mathcal E_{\rm grid}}\#(Z(F)\cap e)$. By Chebyshev, Proposition E$_T$ and (s1):
  $\mathbb P\{B>\eta V_L\}\le e^{-\theta_{\rm E}\eta s_L^2|J|}C_{\rm E}^{2(s_L+1)|J|}\le e^{-\theta_{\rm E}\eta s^2|J|/2}$.
- **(E2) Truncated counts.** By (9.1), $\tilde X_j\le S_j$ on $\{\sup_{Q_j^{+2}}|G|<\mu\}$, and $\tilde X_j\le M$ always. With Lemma M (side $s_L+4\le2s+4$), (s2), (ρ1) and (ω1):
  $\mathbb E\tilde X_j\le\mathbb ES_j+M\,\mathbb P\{\sup_{Q_j^{+2}}|G_\rho|\ge\frac\mu2\}+M\,\mathbb P\{\sup_{Q_j^{+2}}|S|\ge\frac\mu2\}\le(\nu_\Lambda+\eta)s_L^m+\eta s^m\le(\nu_\Lambda+2\eta)s_L^m$.
  [KL] 9.4 applied to $M-\tilde X_j$ ($P=P_2$, $t=\eta s^m$) gives
  $\mathbb P\{\sum_J\tilde X_j\ge(\nu_\Lambda+3\eta)V_L\}\le e^{-2\eta^2s^{2m}|J|/(P_2M^2)}$.
- **(E3) Truncation tails.** For $B$ inside a $P_1$-class and integers $\kappa_j\ge1$, Proposition J$_T$ (charts $(s_Lj,\mathrm{id})$, $k=m$, $E_j=Q_j^{+2}-s_Lj$) gives $\mathbb P\{S_j\ge\kappa_j\ \forall j\in B\}\le\prod_BC_Je^{-c_J\kappa_j^{1/m}}$. [KU] Lemma H$_{1/m}$(i), with $\eta s^m$ in place of η, gives
  $\mathbb P\{\sum_J(S_j-M)_+\ge\eta s^m|J|\}\le P_1\exp(-\frac{c_J}8(\eta s^m|J|/P_1)^{1/m})$.
- **(E4) Near-critical tiles.** If $x\in\mathrm{Crit}_{2\mu}(F;Q_j^{+2})$ and $|G(x)|,|\nabla G(x)|<\mu$, then $x\in\mathrm{Crit}_{3\mu}(F_\rho;Q_j^{+2})$. Hence $\#\{j:\mathrm{Good}_j^c\}\le\sum_Jb_j+D^+$, where $D^+=\#\{j:\sup_{Q_j^{+2}}|G|\ge\mu\text{ or }\sup_{Q_j^{+2}}|\nabla G|\ge\mu\}$. Similarly $\{b_j=1\}\subset\{\mathrm{Crit}_{6\mu}(F;Q_j^{+2})\ne\varnothing\}\cup\{\sup|G|\ge3\mu\}\cup\{\sup|\nabla G|\ge3\mu\}$. So by (μ), (ρ2) and (ω2), $\mathbb Eb_j\le\eta s^m/(2M)$. [KL] 9.4 applied to $1-b_j$ ($P=P_2$) gives
  $\mathbb P\{\sum_Jb_j\ge\eta s^m|J|/M\}\le e^{-\eta^2s^{2m}|J|/(2P_2M^2)}$.
- **(E5) Bad tiles for the remainder and the shell.** If $\sup|G|\ge\mu$ on $Q_j^{+2}$ then $\sup|G_\rho|\ge\mu/2$ or $\sup|S|\ge\mu/2$. If $\sup|\nabla G|\ge\mu$ then for some $l$, $\sup|\partial_lG_\rho|\ge\mu/(2\sqrt m)$ or $\sup|\partial_lS|\ge\mu/(2\sqrt m)$. So $D^+$ is at most the sum of the $2(m+1)$ counts $\#\{j:\sup_{Q_j^{+2}}|H|\ge\mu/(2\sqrt m)\}$, $H\in\{G_\rho,\partial_lG_\rho,S,\partial_lS\}$.
  For $H\in\{G_\rho,\partial_lG_\rho\}$, use [KL] 9.5 ($E_j=Q_j^{+2}$, threshold $\mu/(2\sqrt m)$, fraction $\bar\delta$). Its proviso is (ρ3), and its variance constant is $\le\sigma_W^2$ by Lemma R(ii). Each count is $\ge\bar\delta|J|$ with probability $\le e^{-\mu^2\bar\delta|J|/(32m\sigma_W^2)}$.
  For $H\in\{S,\partial_lS\}$, use Corollary Q5 (cubes $Q_j^{+2}$; the cubes $Q_j^{+2}+[-1,1]^m$ have side $s_L+6<2s_L$, so $N_1=2^m$). Its proviso is (ω3), since $V_L\le(2s)^m|J|$. Each count is $\ge\bar\delta|J|$ with probability $\le e^{-\theta_1\pi^m\mu^2\bar\delta|J|/(m2^{m+3})}$.
  Off these $2(m+1)$ events, $MD^+<2(m+1)M\bar\delta|J|=\eta s^m|J|/2$.

**9.4 Conclusion.** Outside (E1)–(E5), by (9.2), (9.3) and $s^m|J|\le V_L$:
$$N(F)\le\eta V_L+(\nu_\Lambda+3\eta)V_L+\eta V_L+M\Big(\frac{\eta s^m}M+\frac{\eta s^m}{2M}\Big)|J|\le(\nu_\Lambda+7\eta)V_L=(\nu_\Lambda+\varepsilon)V_L.$$
The probabilities of (E1), (E2), (E4) and (E5) are $\le e^{-c_0|J|}$, and that of (E3) is $\le P_1e^{-c_1|J|^{1/m}}$. Here $c_0,c_1>0$ depend on $m,\Lambda,\varepsilon$ through the fixed parameters, and $|J|^{1/m}\ge\pi L/s$. So $\mathbb P\{N(f_L)>(\nu_\Lambda+\varepsilon)V_L\}\le Ce^{-cL}$ for $L\ge L_0$. For $1\le L<L_0$ increase $C$. $\blacksquare$

For $m=2$ the slowest event is (E3), at speed $|J|^{1/2}\asymp L$. Every other event runs at the natural speed $|J|\asymp L^2$.

## 10. Theorem B for $m=2$

> **Theorem B ($m=2$) [proved].** For both cutoffs, every $\varepsilon>0$ and $\delta\in(0,1]$ there are $c>0$, $C<\infty$ with $\mathbb P\{N^{\ge\delta}(f_L)>(\nu_\Lambda+\varepsilon)V_L\}\le Ce^{-cL^2}$ for all $L\ge1$. Here $\mathbb P$ is the ordinary probability, since $N^{\ge\delta}(f_L)$ is measurable (below). ν$_\Lambda$ is the constant for **all** components, and no matching lower bound is claimed.

*Measurability of $N^{\ge\delta}$ (every $m\ge2$) [proved].* Let $\mathcal V$ be the $D$-dimensional space of real trigonometric polynomials with frequencies in $\Lambda_L$ (coefficient space), γ the law of $f_L$ on $\mathcal V$, and $\mathcal R=\{u\in\mathcal V:|u|+|\nabla u|>0\text{ on }\mathbb T^m\}$, the polynomials with $0$ as a regular value.
- $\mathcal R$ is open, because $u\mapsto\min_{\mathbb T^m}(|u|+|\nabla u|)$ is continuous on $\mathcal V$. And $\gamma(\mathcal V\setminus\mathcal R)=0$ by Lemma B (the a.s. statement).
- Let $u\in\mathcal R$. Then $Z(u)$ is a compact smooth hypersurface with finitely many components. Let $u'\to u$ in $\mathcal V$, hence in $C^1(\mathbb T^m)$. For $u'$ close to $u$, $Z(u')$ is a normal graph over $Z(u)$. So its components are in bijection with those of $Z(u)$ and converge to them in the Hausdorff metric, and their flat diameters converge.
- A component of diameter $<\delta/L$ therefore keeps diameter $<\delta/L$, and $\limsup_{u'\to u}N^{\ge\delta}(u')\le N^{\ge\delta}(u)$. So $N^{\ge\delta}$ is upper semicontinuous on $\mathcal R$, hence Borel on $\mathcal R$, hence measurable for the completion of γ.
- On the coupling space, $F(L\,\cdot)=F_b(L\,\cdot)+S(L\,\cdot)$ is a random element of $\mathcal V$ with law γ (Lemma S(c)). So $N^{\ge\delta}(F)$ is a random variable with the law of $N^{\ge\delta}(f_L)$ ((1.4)), and the bound proved below for $F$ is the bound for $f_L$, with no outer probability.

*Proof.* [AU] Theorem AL with Proposition E$^\tau$ replaced by Proposition E$_T$. Setting, (9.1), (9.2) with $N^{\ge\delta}$ (same proof), (E1), (E2), (E4) and (E5) are as in §9, with $\bar\delta=\eta s^2/(4(m+1)M)$ in (ω3), (ρ3) and (E5).
(i) *Fine grid.* Let $h=\delta/2$ and $h_L=2\pi L/\lceil2\pi L/h\rceil\in[h/2,h]$. The lattice $h_L\mathbb Z^2$ is well defined on $\mathbb T_L$; let $\mathcal E_h$ be its closed edges (length $h_L\le\frac12$). A connected set of diameter $\ge\delta=2h$ meets an edge of $\mathcal E_h$: otherwise it lies in one open cell, an embedded square of diameter $h_L\sqrt2<2h$. Let $S^{(\delta)}_j=\sum_{e\in\mathcal E_h,\,e\cap Q_j^{+2}\ne\varnothing}\#(Z(F)\cap e)$. Then $N^{\ge\delta}(F;Q_j^{+2})\le S^{(\delta)}_j$, and, as in [AU] (8.1),
$$N^{\ge\delta}(F;Q_j)\le\tilde X_j+(S^{(\delta)}_j-M)_++M\mathbf 1[\mathrm{Good}_j^c].$$
On $\mathrm{Good}_j$, $N^{\ge\delta}(F;Q_j)\le\min(\tilde Y_j,S^{(\delta)}_j)\le\min(\tilde Y_j,M)+(S^{(\delta)}_j-M)_+$; off $\mathrm{Good}_j$, $N^{\ge\delta}(F;Q_j)\le S_j^{(\delta)}$.
(ii) *Exponential moments.* An edge of $\mathcal E_h$ meeting $Q_j^{+2}$ has its midpoint in $\Lambda(s_Lj,s_L+5)$, which happens for at most $4$ indices $j$. A closed unit ball contains $\le N_0(h):=2(\lfloor4/h\rfloor+2)^2$ midpoints of $\mathcal E_h$. Let $\theta_h,C_h$ be the constants of Proposition E$_T$ for $N_0(h)$, $\theta'=\theta_h/4$, and $n_h=\max_j\#\{e\in\mathcal E_h:e\cap Q_j^{+2}\ne\varnothing\}\le2(\lceil(2s+4)/h_L\rceil+2)^2$. For $B\subset J$, $\sum_BS^{(\delta)}_j\le4\sum_{E_B}\#(Z\cap e)$, with $E_B$ the edges meeting $\bigcup_BQ_j^{+2}$ and $|E_B|\le n_h|B|$. Using $e^{\theta'(x-M)_+}\le1+e^{\theta'(x-M)}$ and expanding,
$\mathbb Ee^{\theta'\sum_J(S^{(\delta)}_j-M)_+}\le\sum_{B\subset J}e^{-\theta'M|B|}\mathbb Ee^{\theta_h\sum_{E_B}\#(Z\cap e)}\le(1+e^{-\theta'M}C_h^{n_h})^{|J|}$.
(M′) In place of (M), take $M\ge\eta s^2$ with $e^{-\theta'M}C_h^{n_h}\le\theta'\eta s^2/2$. By Chebyshev, $\mathbb P\{\sum_J(S^{(\delta)}_j-M)_+>\eta s^2|J|\}\le e^{-\theta'\eta s^2|J|/2}$. This replaces (E3).
*Conclusion.* Outside the exceptional events, $N^{\ge\delta}(F)\le B+\sum_JN^{\ge\delta}(F;Q_j)\le(\nu_\Lambda+7\eta)V_L$ exactly as in 9.4. Every exceptional probability is $\le e^{-c_0|J|}\le e^{-c_0(\pi L/s)^2}$. $\blacksquare$

# Part III. Dimensions $m\ge3$

## 11. Faces, and Theorems A and B for $m\ge3$

**11.1 What is dimension-free.** Lemma NS, Lemma S, Lemma Q with Corollaries Q4–Q5, Lemma D, Lemmas B, R, M, Propositions E$_T$ and J$_T$, the definitions and (9.1)–(9.3) of §9, the parameters other than (s1), and the events (E2)–(E5) are written for general $m$ and hold for every $m\ge2$ as they stand. Only the grid term (E1) uses $m=2$: for $m\ge3$ a tile boundary is $(m-1)$-dimensional, and a component of $Z(F)$ may meet it in a set of any dimension $\le m-2$. As in [KU] §12, points on segments are replaced by components on flat faces. On the torus the faces are pieces of affine coordinate subtori, not great spheres, so the recursion is simpler than in [KU].

**Lemma 11.1 (recursion over flat faces) [proved; [KU] Lemma 12.1 with the identity chart].** Let $1\le k\le m-1$ and let Φ be a closed $k$-dimensional cube of side $\le1$ in an affine coordinate $k$-subtorus of $\mathbb T_L$. For a face $\Phi'$ of Φ with $\dim\Phi'\ge1$, let $\mathbb T(\Phi')$ be the affine coordinate subtorus spanned by $\Phi'$, and put
$$N^\circ(\Phi')=\#\{\text{components of }Z(F|_{\mathbb T(\Phi')})\text{ contained in }\operatorname{relint}\Phi'\}\ (\dim\Phi'\ge2),\qquad N^\circ(\Phi')=\#(Z(F)\cap\operatorname{relint}\Phi')\ (\dim\Phi'=1).$$
If $F$ vanishes at no vertex of Φ, then $\#\{\text{components of }Z(F)\cap\Phi\}\le\sum_{\Phi'\text{ face of }\Phi,\ \dim\Phi'\ge1}(k-\dim\Phi')!\,N^\circ(\Phi')$. Moreover $N^\circ(\Phi')\le N(P_{c,O};E)$, where $c$ is the centre of $\Phi'$, $O$ is the coordinate embedding along the directions of $\Phi'$, and $E=O^{-1}(\Phi'-c)\subset\bar B(0,\sqrt m/2)$.
*Proof.* That of [KU] Lemma 12.1 verbatim, with great spheres replaced by affine coordinate subtori and [KL] 9.2(a) applied on the subtorus. A component of the compact set $Z(F)\cap\Phi$ either lies in $\operatorname{relint}\Phi$, and is then a component of $Z(F|_{\mathbb T(\Phi)})$ contained in $\operatorname{relint}\Phi$, or contains a component of $Z(F)\cap\Phi'$ for a facet $\Phi'$. Induct on $k$; a face of dimension $l$ is reached by $(k-l)!$ chains of facets. The last claim is the chart description of §8. $\square$

**11.2 The boundary family.** Let $m\ge3$ and $a=s_L/\lceil s_L\rceil\in[\frac89,1]$. Subdivide each of the $2m$ facets of each tile $Q_j$ into $\lceil s_L\rceil^{m-1}$ closed $(m-1)$-cubes of side $a$. All their vertices lie in the translated lattice $x_0+a\mathbb Z^m$, $x_0=\frac{s_L}2(1,\dots,1)$, which is well defined on $\mathbb T_L$ because $2\pi L/a=n_L\lceil s_L\rceil\in\mathbb N$. Let $\mathcal G$ be the indexed family of pairs (subcube Φ, face $\Phi'$ of Φ with $\dim\Phi'\ge1$), and $\mathcal G^{(k)}$ the pairs with $\dim\Phi'=k$. A.s. $F$ vanishes at none of the countably many lattice vertices, and $F$ restricted to every lattice subtorus has no singular zero (Lemma B).
- **(11.1)** A.s. $B\le(m-1)!\sum_{(\Phi,\Phi')\in\mathcal G}N^\circ(\Phi')$. *Proof.* A component meeting $\bigcup_J\partial Q_j$ meets some subcube Φ, hence contains a component of $Z(F)\cap\Phi$; distinct components are disjoint. Apply Lemma 11.1 with $k=m-1$.
- **(11.2)** $|\mathcal G^{(k)}|\le2m3^{m-1}(s_L+1)^{m-1}|J|$.
- **(11.3)** The centres $c_{\Phi'}$ lie in the half-lattice $x_0+\frac a2\mathbb Z^m$ (spacing $\ge\frac49$), and a lattice face lies in at most $C_m$ indexed pairs. So $\#\{(\Phi,\Phi')\in\mathcal G:|c_{\Phi'}-x|_T\le t\}\le A_{\mathcal G}(1+t)^m$ with $A_{\mathcal G}=A_{\mathcal G}(m)$. Consequently $\mathcal G^{(1)}$ satisfies the hypothesis of Proposition E$_T$ with $N_0^{\mathcal G}=2^mA_{\mathcal G}$. And $\mathcal G^{(k)}$ splits greedily into $P_{\mathcal G}\le1+A_{\mathcal G}(1+D_J(\sqrt m))^m$ classes with centres pairwise $\ge D_J(\sqrt m)$ apart.

> **Theorem A ($m\ge3$) [proved].** For both cutoffs, every $m\ge3$ and $\varepsilon>0$ there are $c>0$, $C<\infty$ with $\mathbb P\{N(f_L)>(\nu_\Lambda+\varepsilon)V_L\}\le Ce^{-cL}$ for all $L\ge1$.

*Proof.* The proof of §9 with (E1) replaced by the events (E1$_k$), $k=1,\dots,m-1$: $\sum_{\mathcal G^{(k)}}N^\circ(\Phi')>x:=\eta s^m|J|/((m-1)(m-1)!)$. Off all of them, (11.1) gives $B\le\eta s^m|J|\le\eta V_L$, which is what (E1) gave.
- $k=1$: by Chebyshev and Proposition E$_T$ (with $N_0^{\mathcal G}$), the probability is $\le\exp(-\theta_{\rm E}x+|\mathcal G^{(1)}|\log C_{\rm E})\le e^{-\theta_{\rm E}x/2}$, under **(s1$_m$)** $4m3^{m-1}(2s+1)^{m-1}\log C_{\rm E}\le\theta_{\rm E}\eta s^m/((m-1)(m-1)!)$.
- $2\le k\le m-1$: put $\tilde N_G=N(P_{c_{\Phi'},O_{\Phi'}};E_{\Phi'})\ge N^\circ(\Phi')$ (Lemma 11.1). Proposition J$_T$ ($R=\sqrt m$) gives the hypothesis of [KU] Lemma H$_{1/k}$ on each of the $P_{\mathcal G}$ classes. Lemma H$_{1/k}$(ii) gives $\mathbb P\{\sum_{\mathcal G^{(k)}}\tilde N_G\ge x\}\le P_{\mathcal G}\exp(-\frac{c_J}8(x/P_{\mathcal G})^{1/k})$, provided $x\ge\max(P_{\mathcal G},2P_{\mathcal G}C''|\mathcal G^{(k)}|)$ with $C''=C_J\sum_{\kappa\ge1}e^{-c_J\kappa^{1/(m-1)}/2}$ (which dominates the constant for every $k\le m-1$). This holds under **(s1$'_m$)** $4m3^{m-1}P_{\mathcal G}C''(2s+1)^{m-1}\le\eta s^m/((m-1)(m-1)!)$ and $L\ge L_0$.
The constants in (s1$_m$) and (s1$'_m$) depend only on $m$ and Λ. Their left sides grow like $s^{m-1}$ and their right sides like $s^m$, so both hold for large $s$. (E3) uses Proposition J$_T$ with $k=m$, exactly as in §9. The speeds are $|J|$ for (E1$_1$), (E2), (E4), (E5); $|J|^{1/k}$ for (E1$_k$); and $|J|^{1/m}\asymp L$ for (E3). $\blacksquare$

> **Theorem B ($m\ge3$) [proved].** For both cutoffs, every $m\ge3$, $\varepsilon>0$ and $\delta\in(0,1]$ there are $c>0$, $C<\infty$ with $\mathbb P\{N^{\ge\delta}(f_L)>(\nu_\Lambda+\varepsilon)V_L\}\le C\exp(-cL^{m/(m-1)})$ for all $L\ge1$; $\mathbb P$ is the ordinary probability, since $N^{\ge\delta}(f_L)$ is measurable (§10). For $m=3$ the speed is $L^{3/2}$; as $m\to\infty$ it tends to $L$; the natural speed is $L^m$.

*Proof.* [KU] Theorem B″ (12.8) on $\mathbb T_L$, as changes to Theorem A ($m\ge3$).
(ii′) *Large components see a hyperplane grid.* Let $h=\delta/(2\sqrt m)$, $h_L=2\pi L/\lceil2\pi L/h\rceil\in[h/2,h]$, and $H_h=\{y:y_l\in h_L\mathbb Z\text{ for some }l\}$. A connected set of diameter $\ge\delta>h_L\sqrt m$ is not contained in one open cell of $h_L\mathbb Z^m$ (an embedded cube of diameter $h_L\sqrt m$), so it meets $H_h$. Let $\mathcal G^\delta_j$ be the pairs (Φ, $\Phi'$) with Φ a closed $(m-1)$-cube of the lattice $h_L\mathbb Z^m$ meeting $Q_j^{+2}$ and $\Phi'$ a face of Φ with $\dim\Phi'\ge1$. Then $|\mathcal G^\delta_j|\le n_h:=C_m((2s+4)/h_L+2)^m$. Put $S^{(\delta)}_j=(m-1)!\sum_{\mathcal G^\delta_j}N^\circ(\Phi')$. Each component of $Z(F)$ contained in $Q_j^{+2}$ with diameter $\ge\delta$ meets some such Φ and contains a component of $Z(F)\cap\Phi$, injectively. By Lemma 11.1, $N^{\ge\delta}(F;Q_j^{+2})\le S^{(\delta)}_j$, and, as in §10(i), $N^{\ge\delta}(F;Q_j)\le\tilde X_j+(S^{(\delta)}_j-M)_++M\mathbf 1[\mathrm{Good}^c_j]$.
(iii′) *Joint tails.* Colour $J$ greedily into $P'$ classes with tile centres pairwise $\ge D_J(\sqrt m)+\sqrt m(s_L+5)$ apart. The centre of a piece of tile $j$ is within $\frac{\sqrt m}2(s_L+4)+h_L\sqrt m\le\frac{\sqrt m}2(s_L+5)$ of $s_Lj$. So pieces of distinct tiles of a class have centres $\ge D_J(\sqrt m)>2$ apart, and $N_0=1$ in Proposition E$_T$. Let $B$ lie in a class and $\kappa_j\ge1$. If $S^{(\delta)}_j\ge\kappa_j$, some piece $G_j\in\mathcal G^\delta_j$ has $\tilde N_{G_j}\ge\kappa'_j:=\lceil\kappa_j/(n_h(m-1)!)\rceil$, where $\tilde N_G=N(P_G;E_G)$ for $\dim\ge2$ and $\#(Z\cap\Phi')$ for segments. Fix a choice $(G_j)_B$ and split $B=B_1\sqcup B_2$ (segments, higher faces). Proposition E$_T$ with Chebyshev bounds the $B_1$-event by $\prod_{B_1}C_{\rm E}e^{-\theta_{\rm E}\kappa'_j}$. Proposition J$_T$ bounds the $B_2$-event by $\prod_{B_2}C_Je^{-c_J\kappa_j'^{1/k_j}}$. The intersection has probability at most the geometric mean of the two. A union over the $\le n_h^{|B|}$ choices gives $\mathbb P\{S^{(\delta)}_j\ge\kappa_j\ \forall j\in B\}\le\prod_BC_he^{-c_h\kappa_j^{1/(m-1)}}$, with $C_h,c_h>0$ depending on $m,\Lambda,s,\delta$; here we use $\kappa'^{1/k}\ge(\kappa/(n_h(m-1)!))^{1/(m-1)}$ for $k\le m-1$. [KU] Lemma H$_{1/(m-1)}$(i) then gives $\mathbb P\{\sum_J(S^{(\delta)}_j-M)_+\ge\eta s^m|J|\}\le P'\exp(-\frac{c_h}8(\eta s^m|J|/P')^{1/(m-1)})$ for $M\ge M_0(C_h,c_h,\frac1{m-1},\eta s^m,P')$ and $|J|\ge P'/(\eta s^m)$ (large $L$); this replaces (M) and (E3).
*Conclusion.* As in §9.4. The slowest events are this one and (E1$_{m-1}$), both at speed $|J|^{1/(m-1)}\asymp(L^m)^{1/(m-1)}$. $\blacksquare$

For $m=2$ the exponent $m/(m-1)$ equals $2=m$, which is Theorem B ($m=2$). So Theorem B holds with speed $L^{m/(m-1)}$ for every $m\ge2$.

## 12. Remarks, the conditional full speed, and the missing lemma

**12.1 How the planner's risks were resolved.**
(i) *Decoupling.* It is applied only to $F_\rho$, which has finite range on $\mathbb T_L$ (Lemma S(d)). The remainder $G_\rho$ is handled by Borell–TIS ([KL] 9.5) with summable covariances (Lemma S(e)). The shell $S$ is a global field: it is never decoupled, only shown small on all but a $\bar\delta$-fraction of tiles at speed $|J|$ (Corollary Q5). It enters only through $\mathrm{Good}_j$ and the means.
(ii) *The random bad set.* Tiles where the decomposition fails are charged $M$ each and counted in (E4)–(E5) at speed $|J|$. The excess counts over $M$ are summed in (E3) over all tiles, deterministically chosen, with joint tails from Proposition J$_T$; this is where the speed drops to $|J|^{1/m}$.
(iii) *The ball's face spectrum.* The restriction of $F$ to a coordinate $k$-subtorus has frequencies given by the projection of $\Lambda_L$, with non-uniform multiplicities for the ball. This is never used: all joint densities on faces are densities of sub-vectors of $(F,\nabla F)$ at separated points of $\mathbb T_L$ (Lemma D with Cauchy interlacing), and all complex suprema on faces are bounded by suprema of $F$ on polydiscs of $\mathbb C^m$.
(iv) *DFT grids.* True (Lemma G), not needed.
(v) *Per-cell log bound.* False (Remark 6.2); replaced by Lemma T$_k$ with low-degree approximation (Proposition J$_T$).

**12.2 Full speed for large components, $m\ge3$ [conditional].**
> **Lemma U$_T^{(k)}$ [open].** Let $2\le k\le m-1$ and $R\ge1$. There are $D,C<\infty$, $c>0$ and $L_U$ such that for $L\ge L_U$, every family of coordinate $k$-charts with pairwise $|c_a-c_b|_T\ge D$, all compact convex $E_a\subset\bar B(0,R)\subset\mathbb R^k$ and all integers $\kappa_a\ge1$: $\mathbb P\{N(P_a;E_a)\ge\kappa_a\ \forall a\}\le\prod_aCe^{-c\kappa_a}$.

*Claim B$^+$ [conditional on Lemma U$_T^{(k)}$, $2\le k\le m-1$].* Theorem B holds at the full speed $L^m$ for $m\ge3$.
*Proof.* As [KU] 12.10: in (iii′) and in (E1$_k$) the exponent $\kappa^{1/k}$ becomes κ, and [KU] Lemma H$_1$ (i), (ii) give speed $|J|$ for those events. All other events already run at speed $|J|\asymp L^m$. $\square$
The same deterministic-counting heuristic as in [KU] 12.10(3) suggests that Lemma U$_T^{(k)}$ cannot come from degree counting alone. For Theorem A at speed $L^m$ one would need exponential joint tails for the box counts $N(F;Q_j^{+2})$ themselves (the case $k=m$). That is a torus analogue of the sheet's Lemma U, open even for the Bargmann–Fock field. It was not asked here.

**12.3 What is not claimed.** No lower bound for the upper-tail probability, so the optimality of the speed $L$ in Theorem A is open. No concentration of $N^{\ge\delta}$ about its own mean: Theorem B compares with $\nu_\Lambda$, the constant for all components. No lower tail; that is a separate target. No explicit constants.

# Part IV. Literature, proposed sheet text, numerics

## 13. Literature and novelty

**Searches** (web search tool, 2026-12-21; the third-party texts read are cached in `/tmp/lit/`, outside the repository). The first six query strings were not saved verbatim; they are listed by topic, with their top hits.
1. (05:46 PT) Exponential concentration of nodal domain counts for random trigonometric polynomials on the torus. Hits: Rozenshein arXiv:1604.00638 (arithmetic random waves), Nguyen–Zeitouni arXiv:1912.12051, Nazarov–Sodin *Fluctuations in the number of nodal domains* (J. Math. Phys. 61 (2020) 123302, "NS20").
2. (05:46) Concentration of the nodal component count of Gaussian Laplace eigenfunctions. Hit: Lakshmi Priya arXiv:2012.10302 (Pri26).
3. (05:46) Nazarov–Sodin, nodal domains of random spherical harmonics, exponential concentration. Hit: arXiv:0706.2409 (NS09).
4. (05:46) Nguyen–Zeitouni, roots of random trigonometric polynomials. Hit: arXiv:1912.12051 (Ann. IHP Probab. Stat. 60 (2024), NZ24).
5. (05:46) Nazarov–Sodin asymptotic laws, trigonometric ensemble on the torus. Hit: arXiv:1507.02017 (NS16).
6. (05:46) Rivera–Vanneuville quasi-independence and concentration for nodal lines. Hits: arXiv:1711.05009 (RV19), Beliaev–Muirhead–Rivera arXiv:1811.08169 (BMR20).
7. (06:02) "random trigonometric polynomials several variables nodal components large deviations torus 2025 2026 arXiv". Hits: Pri26, NS16, arXiv:2611.33436 (quantitative convergence of the *nodal length* of random trigonometric polynomials), arXiv:1912.09928, arXiv:1610.05360 (nodal length).
8. (06:02) "nodal band-limited Gaussian field torus concentration number of components upper tail exponential speed". Hits: Rozenshein, Pri26, arXiv:1707.00766, arXiv:1901.09000.
9. (06:02) "Kostlan polynomials number of components concentration exponential upper tail arXiv 2025 Gayet Welschinger rarefaction trigonometric". Hits: Aguirre–Nguyen–Wang arXiv:2402.08773 (ANW25), NZ24, Gayet–Welschinger arXiv:1005.3228 (GW11), arXiv:1212.3823.
Also read in full or in the relevant parts: McAuley arXiv:2601.04002 (McA26), intro and §2; RV19 §1 and the closing discussion; BMR20 §1; NS16 §§1.1–1.6, 2.1.

**Findings.**
- **NS16 §1.6.3** (arXiv numbering): "We were unable to prove the exponential concentration for other ensembles considered here. The difficulty is caused by the small components, which do not exist when $f_L$ is an eigenfunction of the Laplacian. Even in the univariate case, the question about the exponential concentration in Theorem 1 remains open; cf. Tsirelson's lecture notes." (Theorem 1 is NS16's Euclidean theorem, `thm:Euclid-version` in the TeX source.) The trigonometric ensemble of NS16 §2.1 is one of "the other ensembles". NS16 proves the mean (Theorem 3) and concentration only for eigenfunction ensembles.
- **Eigenfunction ensembles** (NS09; Rozenshein, arithmetic random waves on $\mathbb T^d$; Pri26) have spectrum on a sphere $|k|=L$, not in a cube or ball, and their proofs use the eigenfunction property (no small components). They do not cover $f_L$.
- **Nguyen–Zeitouni (NZ24) and ANW25** treat real roots in one variable (both tails at speed $n$ for NZ24). This is the case $m=1$, which the sheet records as solved.
- **RV19** proves lower concentration for planar stationary fields and states that "upper concentration on the other hand seems to require some control of the tail of the density of nodal components". **BMR20** gives lower-tail bounds. **McA26** proves concentration bounds, a quantitative CLT and a law of the iterated logarithm for approximately additive non-local functionals (among them the component count) of stationary fields on Euclidean space, via topological quasi-association. None treats the torus ensembles, and McA26 explicitly notes that the eigenfunction results "rely heavily on specific properties of Laplace eigenfunctions". **NS20** is a variance lower bound, not a tail bound.
- **Rarefaction** (GW11 and its successors) concerns counts of the order of the maximal count for Kostlan-type ensembles, not deviations near $\nu V$.
- The repository's own items (9), (10) treat planar fields $q*W$ and Kostlan's ensemble, and the sheet lists "both tails for the trigonometric ensemble on the torus" as still open.

**Verdict: NEW AS FAR AS WE CAN TELL**, for both theorems, every $m\ge2$ and both cutoffs. Before this, for no non-eigenfunction ensemble on a compact manifold other than Kostlan's (item (10)) was an exponential or stretched-exponential bound known for the probability that the nodal component count exceeds $(\nu+\varepsilon)V$. The mechanism is that of items (5), (6), (9), (10): BDFZ20-type zeros on segments, low-degree approximation as in DL22/Anc20 for box counts, and the finite-range scheme of item (1). New here are Lemma Q, Lemma D, the smooth spectral split with Poisson periodization, and the flat face recursion.

## 14. Proposed text for the N095 sheet (item (11))

To be appended to "Our progress", after item (10):

```latex
\item[(11)] \emph{Part (b): the upper tail for the trigonometric ensembles.} Let $m\ge2$, let $\Lambda$ be the cube $[-1,1]^m$ or the
closed unit ball, $\Lambda_L=\mathbb Z^m\cap L\Lambda$ ($L\in\mathbb N$ for the cube, $L\ge1$ for the ball), $D=\#\Lambda_L$, and let
$f_L(x)=D^{-1/2}\big(\xi_0+\sum_{k\in\Lambda_L^+}\sqrt2(\xi_k\cos k\cdot x+\eta_k\sin k\cdot x)\big)$ on $\mathbb T^m=\mathbb R^m/2\pi\mathbb Z^m$
with i.i.d.\ $N(0,1)$ coefficients, where $\Lambda_L^+$ contains one of $\pm k$ for each $k\in\Lambda_L\setminus\{0\}$. Let $V_L=(2\pi L)^m$,
let $\nu_\Lambda>0$ be the Nazarov--Sodin constant of the stationary field on $\R^m$ with covariance $|\Lambda|^{-1}\int_\Lambda e^{i\xi\cdot x}\,d\xi$,
so that $\E N(f_L)=(\nu_\Lambda+o(1))V_L$ \cite[Theorem~3]{NS16}, and let $N^{\ge\delta}(f_L)$ count the components of $Z(f_L)$ of diameter at
least $\delta/L$. For every $\varepsilon>0$ and $\delta\in(0,1]$ there are $c,C>0$ such that for all $L$
\[
\P\{N(f_L)>(\nu_\Lambda+\varepsilon)V_L\}\le Ce^{-cL},\qquad\P\{N^{\ge\delta}(f_L)>(\nu_\Lambda+\varepsilon)V_L\}\le Ce^{-cL^{m/(m-1)}};
\]
for $m=2$ the second bound has the natural speed $L^2$. The DFT grid values $f_L(2\pi j/(2L+1))$ of the cube ensemble are i.i.d.\ $N(0,1)$, but
the natural deterministic shortcut fails as in (7): there is no bound $N(u;Q)\le C(1+\log(M_Q/|u(x_Q)|))^m$ with $C$ independent of $L$ for trigonometric polynomials
$u$ with frequencies in $\Lambda_L$, with $Q$ a cell of side $1/L$, $x_Q$ its centre and $M_Q$ the maximum of $|u|$ on a complex polydisc of radius $1/L$.
```

To be added to "Proof in brief":

```latex
(11): the proofs of (9) and (10) run on the scaled torus $\R^m/2\pi L\Z^m$ for $F=f_L(\cdot/L)$. The covariance
$D^{-1}\sum_{\Lambda_L}e^{ik\cdot x/L}$ decays too slowly for the covariance-row-sum bounds used there. They are replaced by two facts. The
integral of $|F|^2$ over a complex tube is a Gaussian quadratic form, diagonal in the Fourier coefficients with entries $O(V_L/D)=O(1)$;
with the sub-mean-value inequality on polydiscs this controls complex suprema jointly. A smooth spectral piece of $F$, independent of
the rest, has rapidly decaying correlations; this controls joint densities at separated points, including on faces. Decoupling uses a
smooth spectral split of $F$ into a periodized moving average of white noise (cut to finite range by Poisson summation) and an
independent spectral shell of small variance, which is small on all but a few tiles. The means come from \cite[Theorem~3]{NS16} by
packing disjoint translates; for $m\ge3$ the faces are flat, and the recursion of (10) applies on coordinate subtori.
```

To be added to "Credit":

```latex
(11) is new as far as we can tell: Nazarov and Sodin \cite[\S1.6.3]{NS16} record that exponential concentration is not known for their
non-eigenfunction ensembles, the eigenfunction results \cite{NS09,Roz,Pri26} rely on the absence of small components, and the results for
$m=1$ \cite{NZ24,ANW25} concern real roots. The mechanism is that of (5), (6), (9) and (10); new are the tube-integral and density bounds
that need no decay of correlations, and the smooth spectral split.
```

In "Still open", replace "and both tails for the trigonometric ensemble on the torus" by the following (the lower tail is not treated here):

```latex
the lower tail for the trigonometric ensembles on $\mathbb T^m$, and their upper tail at the natural speed $L^m$ (proved in (11) for
$N^{\ge\delta}$ when $m=2$; for $m\ge3$ it would follow for $N^{\ge\delta}$ from exponential joint tails for the component counts of $f_L$
restricted to coordinate $k$-subtori in separated boxes of size $O(1/L)$, $2\le k\le m-1$, a torus analogue of Lemma~U)
```

## 15. Numerics [numerical]

`code_A/checks.py` (pure NumPy, about 3 s) with output `code_A/checks_output.txt`:
1. Cube: $\max|\mathrm{Cov}-I|$ of $(f_L(x))$ on the DFT grid is $\le3\cdot10^{-15}$ for $(m,L)\in\{(2,3),(2,6),(3,2),(3,3)\}$ (Lemma G(a)).
2. Ball: the eigenvalues of the grid Gram matrix agree with $M^mD^{-1}n_\kappa$ to $\le5\cdot10^{-15}$ for $(m,L,M)\in\{(2,6,9),(2,10.5,15),(3,4,5),(3,5.2,7)\}$, and lie in $[0.48,1.67]$ (Lemma G(b)).
3. Remark 6.2 ($L=60$, $\varepsilon=(2+\sqrt5)^{-n}$): the number of ovals in $[-\frac12,\frac12]^2$ is $1,3,7,15,23,29$ for $n=4,8,16,32,48,60$, while $M_Q\in[1.04,1.10]$, $|u(0)|\to0.005$ and $(1+\log(M_Q/|u(0)|))^2\approx41$ for $n\ge8$.
These are checks of exact identities and of a deterministic example; no claim rests on them.

## 16. Transplanted versus new

| Step | Source | Change |
|---|---|---|
| stability, counting facts, Morrey, Hoeffding, Borell–TIS | [KL] 9.1–9.5 | none (applied in lifts of embedded cubes; greedy colour classes) |
| uniform Bulinskaya | [KL] 10.2 | densities from Lemma D, variances from (1.3) |
| Jensen on segments | [AU] Prop. E$^\tau$, [CB] | first factor by Lemma Q, second by Lemma D (no row sums) |
| box counts | [KU] 12.3, §7, Lemma T$_k$ | (N1)–(N3) replaced by Corollary Q4 and Lemma D |
| summing stretched tails | [KU] Lemma H$_a$ | none |
| assembly, $m=2$ | [AU] §§7–8 | shell events via Corollary Q5; means by Lemma M (no frame) |
| faces, $m\ge3$ | [KU] 12.4–12.8 | flat faces, identity chart |
| mean | NS16 Theorem 3 | tameness checked for both cutoffs |
| split, periodization, Lemma Q, Lemma D, Lemma G, Remark 6.2 | — | new |

## Changelog

**Version 2** (2026-12-21, 07:13 PT). Applies exactly fixes F1, C1, C2, C3 and W1 of `audit_hostile_A.md` (which audited version 1: md5 `9e7f096c1b7b7ed44d0a7a322c587e97`, 409 lines); nothing else changed.
- F1: Theorem B ($m=2$, §10; $m\ge3$, §11) now holds for the ordinary probability. The new paragraph "Measurability of $N^{\ge\delta}$" in §10 shows that $N^{\ge\delta}$ is upper semicontinuous on the open, full-measure set of polynomials with $0$ as a regular value, hence measurable. "Outer probability" is dropped from both statements.
- C1: §1, NS16 tameness is §1.2.6 (was "§1.2.7"), and the seminorm is cited from §1.2.3, with controllability at §1.2.5.
- C2: §7 Step 2, "$=16^me^{4m}n$" is now "$\le16^me^{4m}n$", since $|U_e|=(4\pi)^m$.
- C3: §8, "by [KL] 8.4" is now "by the proof of [KL] 8.4".
- W1: §14, the per-cell sentence of the proposed item (11) now says "with $C$ independent of $L$".
