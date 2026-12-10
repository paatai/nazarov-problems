# Blind statements D — uncentered-maximal-dimension (N029), fourth pass

Level 1: hypotheses and conclusions only. Reconstruct proofs independently, without reading `constructor_D.md`, `code_D/` or any audit of
them. You MAY read `NOTE.md`, `AUDIT.md` (up to and including "Coordinator's verdict, third pass"), `constructor_A.md` to `constructor_C.md`
and their audit / blind reports, the paper `paper/uncentered-maximal-dimension/main.tex` (version 3, FINAL), and the published literature
(Ivanisvili–Jaye–Nazarov 2017; Stein 1982; Stein–Strömberg 1983; Bourgain 1986 (Amer. J. Math. 108, and Israel J. Math. 54); Carbery 1986;
Bourgain 2014). Owner directive: any absolute constants suffice.

**Setting.** $K\subset\mathbb R^n$ is a centrally symmetric convex body, $\mathcal K=\{c+rK\}$, $\langle g\rangle_S=|S|^{-1}\int_S g$. Uncentered operator
$M_1f(x)=\sup\{\langle|f|\rangle_S:S\in\mathcal K,\ x\in S\}$; centred operator $M_0^Kg(x)=\sup_{r>0}\langle|g|\rangle_{x+rK}$; $A_{K,s}=\|M_0^K\|_{L^s\to L^s}$, $A_K=A_{K,2}$.
For an open $U\subsetneq\mathbb R^n$ with $|U|<\infty$: $\delta(c)=\operatorname{dist}_K(c,\mathbb R^n\setminus U)$, $S(c)=c+\delta(c)K$ for $c\in U$, and the coverage function
$\rho_U(y)=\int_U1_{S(c)}(y)\,|S(c)|^{-1}\,dc$. Verified (third pass, paper Section 6): $\int g\rho_U=\int_U\langle g\rangle_{S(c)}dc$ for Borel $g\ge0$, $\int\rho_U=|U|$,
$S(c)\subset\bar U$ meets $\mathbb R^n\setminus U$, and $\rho_U\ge\kappa_n>\frac12$ on $U$ ($\kappa_n=\int_0^1\frac{nu^{n-1}}{1+u}du$); and $c_K(n,p,1)=\inf\|M_1f\|_p^p/\|f\|_p^p$
over $0\le f\in C_c$, $f\ne0$. $\varepsilon^*_K(n,p,1)=c_K(n,p,1)^{1/p}-1$.

**R1 (the coverage is controlled by the centred maximal operator).** If $1<q<\infty$ and $\|M_0^Kg\|_{q'}\le A\|g\|_{q'}$ for all $g$, then for every open
$U\subsetneq\mathbb R^n$ with $|U|<\infty$: $\int\rho_U^q\le A^q|U|$, and $\int_U(\rho_U-\Lambda)_+\le A^q|U|/\Lambda^{q-1}$ for every $\Lambda>0$.

**R2 (a gain for every $p$).** There is an absolute constant $c_0>0$ such that for every $n$, every centrally symmetric convex body $K\subset\mathbb R^n$, every
$1<p<\infty$ and every $0\le f\in L^p(\mathbb R^n)$: $\|M_1f\|_p^p\ge\big(1+\frac{c_0}{1+(p-1)^2A_K^2}\big)\|f\|_p^p$. (The write-up has
$1+\kappa_n^2/(\kappa_n^2+16(p-1)^2A_K^2)$.) Consequently, by Bourgain's theorem that $A_K\le A_0$ with $A_0$ absolute (check the exact statement and
hypotheses of the theorem you cite), $\varepsilon^*_K(n,p,1)$ is bounded below by a positive number depending only on $p$: Question (a) of the source has a
positive answer for every $p>1$ and every symmetric convex body.

**R3 (other exponents).** For every $s>1$: $c_K(n,p,1)\ge1+\frac{\kappa_n^s}{\kappa_n^s+(C(p-1)A_{K,s})^s}$ with an absolute $C$ (the write-up has $C=4$).

**R4 (the coverage is unbounded).** For $K=[-1,1]^n$ and $U=(0,1)\times(-R,R)^{n-1}$, $R\ge1$: $\rho_U(y)=\frac12\log\frac1{y_1(1-y_1)}$ whenever $0<y_1<1$ and $|y_j|\le R-1$
for $j\ge2$, in every dimension. (So no $L^\infty$ bound on $\rho_U$ is available.)

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis you need.
Priority: R1, R2, R3, R4. Numerics are allowed as evidence only (one or two threads, each run under 10 minutes).
