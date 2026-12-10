# Blind statements A — one-sided-distribution-uncertainty (N130), first pass

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_A.md`, `code_A/`,
`audit_hostile_A.md` or `code_hostile_A/`. You may read `NOTE.md` §1–§3 (source, statements, known results), `catalog/papers/P004.md`,
`catalog/papers/P005.md`, `data/pdf/P004.txt`, and published literature (Morgan 1934; Bonami–Demange–Jaming; Demange 2009; Koosis,
*The Logarithmic Integral*; Garnett; Levin, *Distribution of Zeros of Entire Functions*; Ingham 1936). Cite every outside result exactly and
check its hypotheses.

**Setting.** $\hat f(\xi)=\int f(x)e^{-2\pi ix\xi}dx$, $\mathbb R_-=(-\infty,0)$, $p\in(1,\infty)$, $p'=p/(p-1)$, and
$$b_2(p)=\frac{2\pi}{p^{1/p}\,p'^{1/p'}}\sin\frac{\pi}{p'}\qquad(\text{so }b_2(2)=\pi,\ b_2(p)=b_2(p')).$$
A decreasing $\Psi$ *majorizes $|g|$ in distribution on $\mathbb R_-$* if $|\{\xi<0:|g(\xi)|>\Psi(t)\}|\le t$ for all $t\ge t_0$.
$\alpha(a)=\int_a^\infty((f\chi_{\mathbb R_-})^*)^2$, $\beta(b)=\int_b^\infty((\hat f\chi_{\mathbb R_-})^*)^2$ ($^*$ = decreasing rearrangement).
The three target forms: (a) $\liminf_{a,b\to\infty}e^{Cab}(\alpha(a)+\beta(b))=0\Rightarrow f\equiv0$; (b) majorants in distribution $C_0e^{-Bt^p}$ for $|f|$
and $C_0e^{-B't^{p'}}$ for $|\hat f|$ on $\mathbb R_-$ with $B^{1/p}B'^{1/p'}>K(p)$ $\Rightarrow f\equiv0$; (c) the order-level form ($\frac1p+\frac1q<1$).

**R1 (one side pointwise, one side in distribution).** Let $f\in L^2(\mathbb R)$, $B,B'>0$, and assume
(i) $|f(x)|\le Ce^{-B|x|^p}$ for a.e. $x<0$ (or, more generally, $\int_{-\infty}^{-r}|f|\le Ce^{-Br^p}$ for all $r\ge0$), and
(ii) $C_0e^{-B't^{p'}}$ majorizes $|\hat f|$ in distribution on $\mathbb R_-$.
If $B^{1/p}B'^{1/p'}>b_2(p)$, then $f\equiv0$. The same holds with the roles of $f$ and $\hat f$ exchanged (pointwise or $L^1$-tail decay of
$\hat f$ on $\mathbb R_-$ with exponent $p'$, and $|f|$ majorized in distribution by $C_0e^{-Bt^p}$ on $\mathbb R_-$). Give a complete proof; check
whether your method reaches the constant $b_2(p)$ exactly or loses a factor.

**R2 (sharpness and lower bounds).** (i) For every $B,B'$ with $B^{1/p}B'^{1/p'}<b_2(p)$ there is $f\not\equiv0$ satisfying R1(i)–(ii) (even
pointwise on both sides); for $p=2$ the Gaussian $e^{-\pi x^2}$ realizes the threshold. (ii) Any admissible $C$ in form (a) must satisfy $C>2\pi$.
(iii) (a) with constant $C$ implies (b) with $K(p)=C/2$, and (b) implies (c).

**R3 (degenerate cases).** (i) If $f\not\equiv0$ and $f=0$ a.e. on some $(-\infty,-R)$, or $\hat f=0$ a.e. on some $(-\infty,-R)$, then
$\liminf_{a,b\to\infty}e^{Cab}(\alpha(a)+\beta(b))>0$ for every $C>0$. (ii) For non-decreasing $\psi\ge0$: a nonzero $f\in L^2$ vanishing on
$\mathbb R_-$ with $e^{-\psi}$ majorizing $|\hat f|$ in distribution on $\mathbb R_-$ exists iff $\int_0^\infty\psi(t)\frac{dt}{1+t^2}<\infty$.

**R4 (localization on one side suffices).** Let $\Phi(t)=C_0e^{-Bt^p}$ and $\Psi(t)=C_0e^{-B't^{p'}}$ majorize $|f|$, resp. $|\hat f|$, in distribution on
$\mathbb R_-$, and suppose that there are $y_1,\dots,y_N\le0$, $K\ge1$ and $t_0$ with $\{x<0:|f(x)|>\Phi(t)\}\subset\bigcup_i[y_i-Kt,y_i+Kt]$ up to null
sets for all $t\ge t_0$. If $B^{1/p}B'^{1/p'}>K\,b_2(p)$, then $f\equiv0$. (Same with the roles exchanged.)

**R5 (a decomposition form).** Suppose, in the setting of (b), that $f\chi_{\mathbb R_-}=f_1+f_2$ where $f_1$ satisfies the hypothesis R1(i) with constant
$BK^{-p}$ (in the $L^1$-tail form) and $\hat f-\hat f_2$ is majorized in distribution on $\mathbb R_-$ by $C_1e^{-B'K^{-p'}t^{p'}}$. If
$B^{1/p}B'^{1/p'}>K^2b_2(p)$, then $f\equiv0$.

**R6 (an obstruction).** Let $L>0$, $\rho\in(0,1)$, and let $J\subset\mathbb R$ be an interval with $L|J|>1$. Show that there is $c=c(L|J|)>0$ such that
every $q(\xi)=1+\sum_{j=1}^nc_je^{-2\pi is_j\xi}$ with $s_1\ge L$ and $s_{j+1}-s_j\ge L$ satisfies $\int_J|q|^2\ge c$; in particular $|q|\le\rho$ on $J$ is
impossible for $\rho<\sqrt{c/|J|}$.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis and check every
constant. Priority: R1 (main), R2, R4, R3, R5, R6. Write `blind_reconstruction_A.md` incrementally; code in `code_blind_A/`.
