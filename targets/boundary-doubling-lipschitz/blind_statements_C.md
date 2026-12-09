# Blind statements C — boundary-doubling-lipschitz (N099), third pass

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_C.md`, `code_C/` or any
audit of them. You may use, with citations, the verified results of the earlier passes (`AUDIT.md`) and the final paper
`paper/boundary-doubling-cones/main.tex` (definitions of $H_h$, $N_h$, $S(h)$, hypothesis (H), Proposition `prop:D`, Lemma `lem:cont`,
Proposition `prop:vertex`), and published literature (e.g. Kondrat'ev; Kozlov–Maz'ya–Rossmann; Gohberg–Krein / Markus on operator pencils and
Keldysh's theorem; Carleman/Hadamard bounds for regularized determinants; Phragmén–Lindelöf).

**Setting.** $d=3$. $R_\alpha$ = rotation by $\alpha$ about the $y_3$-axis; $X(\omega)=e_3\times\omega$ on $S^2$, $J\phi=X\cdot\nabla_{S^2}\phi$;
$\Lambda_s=s\,R_{\beta\log s}$ ($s>0$, rate $\beta\in\R$). A spiral-invariant domain is a domain $T\subset\R^3$, $0\notin T$, with $\Lambda_s(T)=T$ for all $s>0$;
$\Sigma=T\cap S^2$, assumed connected with Lipschitz boundary; $\lambda_1(\Sigma)$ its first Dirichlet eigenvalue, $\gamma_1=\sqrt{\lambda_1(\Sigma)+\frac14}$;
$m_X=\sup_\Sigma|X|$; $\theta_*=\arctan(|\beta|m_X)$. In the coordinates $y=e^tR_{\beta t}\omega$ a harmonic $h$ vanishing on $\partial T$ becomes
$w(t,\omega)=e^{t/2}h(e^tR_{\beta t}\omega)$, solving $(\partial_t-\beta J)^2w=Bw$ with $B=-\Delta_{S^2}+\frac14$ (Dirichlet on $\Sigma$). Pencil:
$L(\mu)=(\mu-\beta J)^2-B$ from $H^1_0(\Sigma)$ to $H^{-1}(\Sigma)$; its spectrum $\mathfrak S$ = the $\mu$ for which $L(\mu)$ is not invertible.
Log-spiral cones: $T=\{y_3>|y'|\psi(\theta-\beta\log|y'|)\}$ with $\psi\in C^2(\R/2\pi\Z)$ (as in `prop:D`).

**R1 (spectrum).** $\mathfrak S$ is discrete, symmetric under $\mu\mapsto\bar\mu$ and $\mu\mapsto-\bar\mu$, and every $\mu\in\mathfrak S$ satisfies $|\operatorname{Re}\mu|\ge\gamma_1$
and $|\operatorname{Im}\mu|\le|\beta|m_X|\operatorname{Re}\mu|$. Moreover $\|L(\mu)^{-1}\|_{L^2\to L^2}\le1/(\sin^2(\theta_0-\theta_*)\max(|\mu|,\gamma_1)^2)$ whenever
$\theta_0\le|\arg\mu|\le\pi-\theta_0$, $\theta_0\in(\theta_*,\pi/2]$.

**R2 (expansion and dichotomy).** For $h$ harmonic in $T\cap B(0,R)$, continuous on $\overline T\cap B(0,R)$, vanishing on $\partial T\cap B(0,R)$, $h\not\equiv0$:
$w$ has an asymptotic expansion $w(t)=\sum_{\operatorname{Re}\mu_j<\sigma}e^{\mu_jt}P_j(t)+\mathcal R_\sigma(t)$ as $t\to-\infty$ (finitely many $\mu_j\in\mathfrak S$, polynomial
$P_j$ with coefficients in $H^1_0(\Sigma)$, $\int e^{-2\sigma t}\|\mathcal R_\sigma\|_{H^1}^2dt<\infty$), for all $\sigma$ outside a discrete set. Consequently exactly one of:
(i) $\limsup_{r\to0}N_h(0,r)<\infty$, with $H_h(0,r)\asymp r^{2+2a}|\log r|^{2n}$ ($a\ge\gamma_1$, $n\in\mathbb N_0$) and $N_h(0,e^s)$ asymptotic to a finite
trigonometric sum as $s\to-\infty$; (ii) $H_h(0,r)=O(r^K)$ for every $K$, and then $\limsup_{r\to0}N_h(0,r)=\infty$.

**R3 (moderate twist).** If $|\beta|m_X<1$, alternative (ii) of R2 is impossible. For log-spiral cones $m_X=(1+((\min\psi)_+)^2)^{-1/2}$, and with the paper's
Proposition `prop:D`: $S(h)<\infty$ for every $h$ satisfying (H) in $\Omega$ with $\Omega\cap B=T\cap B$, whenever $|\beta|<(1+((\min\psi)_+)^2)^{1/2}$ (any
$\psi\in C^2$, any Lipschitz constant).

**R4 (gauge).** For a real Lipschitz $g$ on $\Sigma$, let $\theta_g$ be the essential supremum of the angle between the spiral field $Y(y)=y+\beta X(y)$ and
$\nabla\rho_g$, where $\rho_g=|y|e^{g}$ in spiral coordinates. Then $\mathfrak S$ lies in the double sector $\{|\operatorname{Im}\mu|\le\tan\theta_g|\operatorname{Re}\mu|\}$,
and $\theta_g<\pi/4$ for one $g$ already excludes (ii). (b) If $\Sigma$ contains a full rotation orbit of radius $x$ (distance to the axis), then
$\tan\theta_g\ge|\beta|x$ for every $g$. (c) For log-spiral cones with $(\min\psi)_+<(\max\psi)_+$ and $\beta\ne0$, $g=0$ is not optimal: the conclusion of R3 holds
for $|\beta|<(1+((\min\psi)_+)^2)^{1/2}+\eta(\psi)$ with some $\eta(\psi)>0$.

**R5 (explicit profile).** For $\psi=0.3+0.5\cos2x$ the conclusion of R3 holds for every $|\beta|\le1.15$. (Check or reproduce a certificate: exhibit
gauges $g$ with $\tan\theta_g<1$ on sets proved to contain $\Sigma_\beta$, for $\beta$ in intervals covering $[0.99,1.15]$; interval arithmetic required.)

**R6 (exact modes).** For log-spiral cones, every $\mu=a+i\nu\in\mathfrak S$ with $a>0$ and $L(\mu)\phi=0$, $\phi\ne0$, gives an admissible
$h_\mu=\operatorname{Re}(e^{(\mu-\frac12)t}\phi(\omega))$ (spiral coordinates) whose doubling index $N_{h_\mu}(0,e^s)$ is an explicit $\pi/|\nu|$-periodic function of $s$; it is
non-constant iff $\nu\ne0$, $\int_\Sigma\phi^2\,d\sigma\ne0$ and $\nu\log2\notin\pi\mathbb Z$.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis. Priority if time
is short: R1, R3, R2, R4(a), R6, then R4(b),(c), R5.
