# Blind statements A — cantor-sums-measure (N190), first pass

Level 1: hypotheses and conclusions only. Reconstruct proofs independently, without reading `constructor_A.md`, the scripts in `code_A/`
or any audit. You MAY read the certificate data files `code_A/cert_02826_03755.json` and `code_A/cert_02826_03755_m6.json` (data only:
exact fractions $a,b$, cell edges, moves, interval families) and `NOTE.md` §1–§3, and cite published results (Newhouse gap lemma; Moreira–Yoccoz;
Pourbarat; Takahashi; Peres–Shmerkin; Nazarov–Peres–Shmerkin).

**Setting.** For $0<a<\frac12$: $C_a=\{(1-a)\sum_{j\ge0}\omega_ja^j:\omega_j\in\{0,1\}\}\subset[0,1]$, $d_a=\log2/\log(1/a)$, thickness $\tau_a=a/(1-2a)$. For words
$u\in\{0,1\}^n$, $t_u=\sum_{j<n}u_j(1-a)a^j$ (so $C_a=\bigcup_{|u|=n}(t_u+a^nC_a)$), and $s_v$ likewise for $b$. $S(\rho)=C_a+\rho C_b$. The "mysterious region"
$\mathcal R$: $d_a+d_b>1$ and $\tau_a\tau_b<1$.

**R1 (recurrent-family criterion).** Let $I=[\rho_-,\rho_+]\subset(0,\infty)$, $M\subset\mathbb N_0^2\setminus\{(0,0)\}$ finite, and $\Omega\subset I\times\mathbb R$ bounded, such that
every $(\rho,x)\in\Omega$ has a child in $\Omega$: some $(n,m)\in M$, $u\in\{0,1\}^n$, $v\in\{0,1\}^m$ with $\rho'=\rho b^m/a^n\in I$, $x'=(x-t_u-\rho s_v)/a^n$, $(\rho',x')\in\Omega$.
Then $x\in S(\rho)$ for every $(\rho,x)\in\Omega$. Also state and prove a finite "cell form" of the hypothesis (cells $Q_i$ covering $I$, finite unions of
closed intervals $F_i$, $\Omega=\bigcup_iQ_i\times F_i$) that can be checked in exact rational arithmetic.

**R2 (an explicit pair).** For $a=\frac{1413}{5000}$, $b=\frac{751}{2000}$: $(a,b)\in\mathcal R$, $\log b/\log a\notin\mathbb Q$, and $C_a+C_b\supset[0.01,\,1.98997]$. Verify by writing your
own exact-rational checker of your cell form of R1 against the family stored in `code_A/cert_02826_03755.json` (report the number of cells and
failures), or report precisely what fails.

**R3 (all dilations).** If $(a,b)$ is non-resonant ($\log b/\log a\notin\mathbb Q$) and $C_a+\rho C_b$ has non-empty interior for every $\rho$ in some interval
$[\rho_1,\rho_2]$ with $\rho_2/\rho_1\ge\max(1/a,1/b)$, then $C_a+\lambda C_b$ has non-empty interior for every $\lambda\ne0$. (Check the needed length of the interval.)

**R4 (structure in λ).** For fixed $(a,b)$: $\lambda\mapsto\mathrm{Leb}(C_a+\lambda C_b)$ is upper semicontinuous on $(0,\infty)$; the sets $Z=\{\lambda>0:\mathrm{Leb}(C_a+\lambda C_b)=0\}$
and $P=\{\lambda>0:\operatorname{int}(C_a+\lambda C_b)\ne\emptyset\}$ are invariant under $\lambda\mapsto a\lambda$ and $\lambda\mapsto\lambda/b$; for non-resonant pairs $Z\ne\emptyset$ implies that $Z$ is a
dense $G_\delta$, and $P\ne\emptyset$ implies that $P$ is dense (indeed open and dense?). Decide which of these hold.

**R5 (a box, optional).** The conclusion of R2 holds for every $(a,b)$ in $[\frac{1413}{5000}\pm10^{-7}]\times[\frac{751}{2000}\pm10^{-7}]$, using the family in
`code_A/cert_02826_03755_m6.json` and monotonicity of $t_u$, $s_v$, $a^n$, $b^m$ in the parameters. Assess whether such a box argument is valid and, if feasible,
check it.

For each Ri report: proved (with your proof / your own checker and its output), false, or not reconstructed; state any extra hypothesis.
