# Blind statements D — rademacher-exponent (N080), fourth pass

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_D.md`, `code_D/` or
any audit of them. You may use, with citations, the verified results of the earlier passes: `AUDIT.md` and the paper
`paper/rademacher-exponent/main.tex` (version 3), in particular Definition 2.3 (admissible triple), Lemma 2.1, Theorem 1.6 (product sets),
Lemmas 10.1–10.3 and Proposition 6.1; and published literature.

**Setting** (as in the paper). $Q=\Omega\times\mathbb T$ with $\mu=P\otimes m$; $(\xi_k)_{k\in\mathbb Z}$ i.i.d. Rademacher signs; $\varphi_k=\xi_k\,e(k\theta)$;
$L^2_{\tt RF}$ = closed span of the $\varphi_k$; $A\ge2$ the constant of the paper's Theorem 2.6; $C_{11}=2c_0^{-1}+4$ with $c_0$ the constant of the
paper's dimension lemma. "Random constant" $b=b(\omega)$, admissible as in Definition 2.3, with $\|b\|_\infty\le\frac1{20}\|f\|$. $E^\theta=\{\omega:(\omega,\theta)\in E\}$,
$E_\omega=\{\theta:(\omega,\theta)\in E\}$, $\nu=\mu(E)$. Theorem 1.6 of the paper: if $E\supset X\times G$ up to a null set, $P(X)=p$, $m(G)=g$, then
$\|f\|^2\le\exp(C_{11}\log\frac6p\log\frac{2A}g)\int_E|f-b|^2$ for admissible $(E,f,b)$ — call this (2.1).

**R1 (one polynomial side).** For admissible $(E,f,b)$, with the stated constants:
(a) if $\mathbb T=G_1\sqcup\dots\sqcup G_K$, $X_i$ events and $E=\bigcup_iX_i\times G_i$ a.e.: $\|f\|^2\le\exp(C_{11}\log\frac{12}\nu\log\frac{4AK}\nu)\int_E|f-b|^2$;
(b) if $\Omega=Y_1\sqcup\dots\sqcup Y_K$ and $E=\bigcup_jY_j\times H_j$ a.e.: $\|f\|^2\le\exp(C_{11}\log\frac{12K}\nu\log\frac{4A}\nu)\int_E|f-b|^2$;
(c) for threshold sets $E=\{F(\omega)<H(\theta)\}$ or $\{F(\omega)\le H(\theta)\}$ ($F,H$ measurable, values in $[-\infty,\infty]$):
$\|f\|^2\le\exp(C_{11}\log\frac{12}\nu\log\frac{16A}\nu)\int_E|f-b|^2$;
(d) for piecewise threshold sets with $K$ pieces in $\theta$: $\|f\|^2\le\exp(C_{11}\log\frac{24}\nu\log\frac{32AK}\nu)\int_E|f-b|^2$.

**R2 (θ-sections depending on few, varying signs; $b=0$).** If for a.e. $\theta$ the section $E^\theta$ is measurable with respect to
$\sigma(\xi_j:j\in J_\theta)$ with $|J_\theta|\le s$ ($J_\theta$ arbitrary, no regularity in $\theta$), then $\int_E|f|^2\ge\frac1{10}(\nu/A)^{2s+2}\|f\|^2$ for all $f\in L^2_{\tt RF}$.

**R3 (few arcs).** If a.e. $\omega$-section of $E$ is, up to a null set, a union of at most $s\ge1$ arcs, then $E$ contains a product $X\times I$ with
$P(X)\ge\nu/2$, $m(I)\ge\nu/(5s)$, and $\|f\|^2\le\exp(C_{11}\log\frac{12}\nu\log\frac{10As}\nu)\int_E|f-b|^2$ for admissible $(E,f,b)$.

**R4 (band-limited functions; $b=0$).** If the spectrum of $f\in L^2_{\tt RF}$ lies in $N\ge1$ consecutive integers (or in an arithmetic progression of
length $N$), then for every measurable $E$ with $\nu>0$: $\|f\|^2\le\exp(C_{11}\log\frac{12}\nu\log\frac{20AN}\nu)\int_E|f|^2$.

**R5 (twisted products on a window).** For an event $X$ ($p=P(X)>0$), a measurable $\phi:\Omega\to\mathbb T$, measurable $G$ ($g=m(G)>0$), let
$E=\{(\omega,\theta):\omega\in X,\ \theta-\phi(\omega)\in G\}$, $\eta_k=\xi_ke(k\phi)$, $\langle S^\phi_Wc,c\rangle=\int_X|\sum_{k\in W}c_k\eta_k|^2dP$ and
$d^\phi_W=\dim\mathbf 1_{[0,p/2)}(S^\phi_W)$. If $W$ is a set of $N$ consecutive integers: (a) $d^\phi_W<c_0^{-1}(\log\frac6p+2\log N+4.2)$; (b) for
$f=\sum_{k\in W}a_k\varphi_k\ne0$ and a random constant $b$ with $\|b\|_\infty\le\frac1{20}\|f\|$:
$\|f\|^2\le\exp(C(\log\frac6p+\log(N+1))\log\frac{2A}g)\int_E|f-b|^2$ with $C=8c_0^{-1}+3$.

**R6 (the $\log N$ is necessary).** With $M\ge4$ even, $k_j=M^j$ ($1\le j\le d$), $\phi=\sum_{i\le d}\frac14(1-\xi_{k_i})M^{-i}$ and $X=\Omega$:
$\eta_{k_j}=e(r_j)$ with $0\le r_j\le\frac1{2(M-1)}$ for every $\omega$; hence for $M-1>\pi\sqrt{2d}$ the window $W=[M,M^d]$ has $d^\phi_W\ge d-1$, and
the term $\log N$ in R5(a) cannot be replaced by $o(\log N/\log\log N)$.

**R7 (no product subsets).** If $P(X)>0$, $\phi_*(P|_X)\ll m$, and $G$ is closed with empty interior and $m(G)>0$, then $E(X,\phi,G)$ contains no
product $Y\times H$ with $P(Y)m(H)>0$, even up to a null set.

**R8 (bounded VC dimension).** For every prime power $q$ and $\mu_0\in(0,1]$ there is $E\subset Q$ with $\mu(E)=\mu_0(1-\frac{q+1}{q^2+q+1})$ whose
families of θ-sections and of ω-sections both have VC dimension 2, while every product $Y\times H\subset E$ (a.e.) has $P(Y)m(H)\le\mu_0q/(q+1)^2$.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis, and check
each constant. Priority if time is short: R4, R1, R2, R5, R3, then R6–R8.
