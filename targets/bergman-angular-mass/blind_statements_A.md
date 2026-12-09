# Blind statements A — bergman-angular-mass (N062)

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_A.md`, `NOTE.md`'s
ledger, or any audit.

**Setting.** $L^1_a$ = analytic $f$ on $\mathbb D$ with $\|f\|_1=\int_{\mathbb D}|f|\,dA<\infty$ (area measure). $\Sigma_\varepsilon=\{w:|\arg w|<\varepsilon\}$,
$\mu_f(E)=\int_{f^{-1}(E)}|f|\,dA$. $\delta(\varepsilon)=\inf\{\mu_f(\Sigma_\varepsilon)/\|f\|_1: f\in L^1_a,\ f(0)=0,\ f\not\equiv0\}$.
$C_{00}=\sup\{\|f\|_1/\|\mathrm{Re}\,f\|_1: f\in L^1_a,\ f(0)=0,\ f\not\equiv0\}$ and $C_0$ = the same supremum over $f$ with $\mathrm{Im}\,f(0)=0$
(so $C_{00}\le C_0$). Marshall–Smith (1999) prove $\delta(\varepsilon)>0$ for univalent $f$ and, via Ortel–Smith/Huang, for $\varepsilon$ close to $\pi$
(no explicit range).

**R1.** For $f\in L^1_a$ with $f(0)=0$ and $0<\varepsilon\le\pi/2$, with $c=\cos\varepsilon$:
$\mu_f(\Sigma_\varepsilon)\ge\frac{1-(2C_{00}-1)c}{2C_{00}(1-c)}\|f\|_1$; and for $\varepsilon\ge\pi/2$: $\mu_f(\Sigma_\varepsilon)\ge\max\big(\frac1{2C_{00}},\frac{|c|}{1+|c|}\big)\|f\|_1$.

**R2.** $C_{00}\le\frac{2(\alpha+1)\Gamma(\alpha)}{\Gamma(1+\alpha/2)^2}$ for every $\alpha>0$; in particular $C_{00}\le16/\pi$ and $C_{00}<5.0543$ (at
$\alpha=1.14$).

**R3.** $C_0\le5.6114$.

**R4.** Consequently $\delta(\varepsilon)>0$ for every $\varepsilon>83.70^\circ$ (with an explicit lower bound; e.g. $\delta(\pi/2)\ge0.0989$).

**R5.** For $f\in L^1_a$ with $f(0)=0$ and $\cos\varepsilon<1/C_{00}$:
$\mu_f(\Sigma_\varepsilon\cup-\Sigma_\varepsilon)\ge\frac{1/C_{00}-\cos\varepsilon}{1-\cos\varepsilon}\|f\|_1$.

**R6.** For $r\in(0,1)$ and $M\ge1$ there is $\delta(\varepsilon,r,M)>0$ such that $\mu_f(\Sigma_\varepsilon)\ge\delta(\varepsilon,r,M)\|f\|_1$ for every
$f\in L^1_a$ with $f(0)=0$ and $\|f\|_{L^1(\mathbb D)}\le M\|f\|_{L^1(r\mathbb D)}$. Also: for every $n$, the infimum $\delta_n(\varepsilon)$ over polynomials
of degree $\le n$ (with $f(0)=0$) is positive and attained.

For each Ri report: proved (with your proof and your constants), false (with a counterexample), or not reconstructed; state any
extra hypothesis.
