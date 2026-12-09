# Constructor C (third pass) — boundary-doubling-lipschitz (P132-Q1 / N099), 2026-12-09

Target: Problem 3 of `paper/boundary-doubling-cones/main.tex` (`prob:ML2`, self-similar vertices), log-spiral case; then Problem 1 for a
$C^1$ model class. Tags: **[proved]** (complete proof written here; audit pending), **[conditional on X]**, **[numerical]** (evidence only),
**[sketch]**, **[heuristic]**, **[failed]**, **[open]**. Paper labels: Prop. D = `prop:D` (log-spiral cones reduce to the vertex),
Lemma 2.1 = `lem:cont`, Prop. 3.1 = `prop:vertex`, Theorem E = `thm:E`.

Mechanism (new for this target): **exact Mellin–Floquet analysis along the spiral group.** In the coordinates $y=e^tR_{\beta t}\omega$ the
log-spiral cone is the half-cylinder $(-\infty,t_0)\times\Sigma$ with a $t$-independent operator. Harmonic functions become solutions of
$(\partial_t-\beta J)^2w=Bw$, where $B=-\Delta_{S^2}+\frac14$ (Dirichlet on $\Sigma$) and $J=\partial_\varphi$. Its exponential solutions are governed by
the quadratic pencil $L(\mu)=(\mu-\beta J)^2-B$. Four ingredients:
(1) a numerical-range computation that localizes the whole spectrum of $L$ and gives explicit resolvent bounds;
(2) a Laplace transform in $t$ with a contour shift (an asymptotic expansion of Kondrat'ev type);
(3) a Phragmén–Lindelöf argument with Carleman's regularized determinant (a Keldysh-type completeness argument), which excludes
infinite-order vanishing when the spectral sector has opening $<\pi/2$;
(4) a gauge freedom: re-slicing the cylinder by the level sets of $t+g(\omega)$ conjugates the pencil by $e^{\mu g}$, keeps the spectrum, and changes the sector into the
angle between the spiral field and the new slices (§4.1).

## 0. Results

Notation. $R_\alpha$ = rotation by $\alpha$ about the $y_3$-axis; $X(\omega)=e_3\times\omega$ its generator on $S^2$, $J\phi=X\cdot\nabla_{S^2}\phi$;
$\Lambda_s=s\,R_{\beta\log s}$ ($s>0$). A *spiral-invariant domain* (rate $\beta\in\R$) is a domain $T\subset\R^3$ with $0\notin T$ and $\Lambda_s(T)=T$ for all $s>0$.
$\Sigma:=T\cap S^2$; $\lambda_1(\Sigma)$ = first Dirichlet eigenvalue of $-\Delta_{S^2}$ on $\Sigma$; $\gamma_1:=\sqrt{\lambda_1(\Sigma)+\frac14}$;
$m_X:=\sup_{\omega\in\Sigma}|X(\omega)|\le1$; $\theta_*:=\arctan(|\beta|m_X)\in[0,\pi/2)$. Geometrically, $\theta_*$ is the largest angle between an
orbit $s\mapsto\Lambda_s\omega$ ($\omega\in\Sigma$) and the ray through $\omega$, because $\frac{d}{ds}\Lambda_s\omega|_{s=1}=\omega+\beta X(\omega)$ with $X(\omega)\perp\omega$.
The log-spiral cones of Prop. D, $T=\{y_3>|y'|\psi(\theta-\beta\log|y'|)\}$, are spiral-invariant; for them $\Sigma$ is connected and $\lambda_1(\Sigma)>0$ (§1).

- **Theorem S (spectrum of the spiral pencil)** [proved]. Every eigenvalue $\mu$ of $L$ satisfies
  $$|\operatorname{Re}\mu|\ge\gamma_1\qquad\text{and}\qquad|\operatorname{Im}\mu|\le|\beta|\,m_X\,|\operatorname{Re}\mu| .$$
  More precisely, $\mu=i\beta\kappa\pm\rho$ with $\kappa=\operatorname{Im}\langle J\phi,\phi\rangle$, $\rho^2=\|\nabla\phi\|^2+\frac14+\beta^2(\|J\phi\|^2-\kappa^2)$ for a normalized
  eigenfunction $\phi$. Off the double sector, $\|L(\mu)^{-1}\|_{L^2\to L^2}\le1/(\sin^2(\theta_0-\theta_*)\max(|\mu|,\gamma_1)^2)$ whenever
  $\theta_0\le|\arg\mu|\le\pi-\theta_0$, $\theta_0\in(\theta_*,\pi/2]$. The spectrum is discrete and symmetric under $\mu\mapsto\bar\mu$ and $\mu\mapsto-\bar\mu$.
- **Theorem X (Mellin–Floquet expansion at the vertex)** [proved]. For every $h$ harmonic in $T\cap B(0,R)$, continuous on
  $\overline T\cap B(0,R)$ and vanishing on $\partial T\cap B(0,R)$, $w(t,\omega):=e^{t/2}h(e^tR_{\beta t}\omega)$ has, for every $\sigma$ outside a discrete set,
  $w(t)=\sum_{\operatorname{Re}\mu_j<\sigma}e^{\mu_jt}P_j(t)+\mathcal R_\sigma(t)$ for $t\le t_1$, with finitely many pencil eigenvalues $\mu_j$, polynomials $P_j$
  with coefficients in $H^1_0(\Sigma)$, and $\int e^{-2\sigma t}\|\mathcal R_\sigma(t)\|^2_{H^1}dt<\infty$.
- **Theorem D (dichotomy at spiral vertices)** [proved]. Exactly one of the following holds:
  (i) $\limsup_{r\to0}N_h(0,r)<\infty$ (so $N_h(0,\cdot)$ is bounded on $(0,r_1]$ for every $r_1<R/2$). Moreover $H_h(0,r)\asymp r^{2+2a}|\log r|^{2n}$ as $r\to0$, for some $a\ge\gamma_1$ and integer $n\ge0$, and
  $N_h(0,e^s)=\Pi(s)+o(1)$ as $s\to-\infty$, with $\Pi$ an explicit quasi-periodic function (a finite trigonometric sum).
  (ii) $h$ vanishes to infinite order at $0$: $H_h(0,r)=O(r^K)$ for every $K$. Then $\limsup_{r\to0}N_h(0,r)=\infty$.
  So for log-spiral cones, Problem 3 is *equivalent* to strong unique continuation at the vertex.
- **Theorem U (strong unique continuation for moderately twisted spirals)** [proved]. If $\theta_*<\pi/4$, i.e. $|\beta|\,m_X<1$ (in
  particular if $|\beta|<1$), then (ii) is impossible. Hence $\limsup_{r\to0}N_h(0,r)<\infty$. For the log-spiral cones of Prop. D,
  $m_X=(1+((\min\psi)_+)^2)^{-1/2}$, so the condition reads $|\beta|<\sqrt{1+((\min\psi)_+)^2}$.
- **Corollary U.1 (Problem 3 for log-spiral cones with $|\beta|m_X<1$)** [proved, using the paper's Prop. D]. For $T=\{y_3>|y'|\psi(\theta-\beta\log|y'|)\}$,
  with $\psi\in C^2(\R/2\pi\Z)$ arbitrary (any Lipschitz constant, any nonconvex profile) and $|\beta|m_X<1$: $S(h)<\infty$ for every admissible $h$.
- **Theorem U′ (gauge form of Theorem U)** [proved]. Let $Y=y+\beta X(y)$ be the spiral field and $\rho_g$ a spiral-homogeneous gauge ($\rho_g\circ\Lambda_s=s\rho_g$, $\rho_g=|y|e^{g}$ in
  spiral coordinates, $g$ Lipschitz on $\Sigma$). The spectrum lies in the double sector of half-angle $\theta_g:=\operatorname{ess\,sup}\angle(\nabla\rho_g,Y)$, and $\theta_g<\pi/4$ for one $g$ gives the
  conclusion of Theorem U ($g=0$ is Theorem U). Limit of the method (Prop. 4.6) [proved]: every rotation orbit of radius $x$ inside $\Sigma$ forces $\tan\theta_g\ge|\beta|x$; for log-spiral cones
  the method can reach at most $|\beta|<(1+((\max\psi)_+)^2)^{1/2}$. Conversely [proved] (Prop. 4.7, Cor. 4.8): if $(\min\psi)_+<(\max\psi)_+$, then $g=0$ is not optimal. The conclusions of Theorem U
  and Cor. U.1 then hold for $|\beta|<(1+((\min\psi)_+)^2)^{1/2}+\eta(\psi)$ with some $\eta(\psi)>0$. If $(\min\psi)_+=(\max\psi)_+$, then $g=0$ is optimal. Numerically [numerical], for $\psi=0.3+0.5\cos2x$ an optimized gauge gives $\tan\theta_g=0.928$ at $\beta=1.1$, where Theorem U
  does not apply. The range of Theorem U′ is then $|\beta|\lesssim1.18$ (Theorem U: $|\beta|<1$; limit of the method $1.2806$). For $\psi=1+0.3\cos2x$ it is $|\beta|\lesssim1.49$
  (Theorem U: $1.2207$; limit $1.6401$) (§6).
- **Corollary 4.9 (explicit range beyond Theorem U)** [proved, computer-assisted]. For $\psi=0.3+0.5\cos2x$ the conclusions of Cor. U.1 hold for every $|\beta|\le1.15$. The proof is an
  interval-arithmetic certificate. Explicit P1 gauges (one for each of four $\beta$-intervals covering $[0.99,1.15]$) have $\tan\theta_g\le0.9972$ on polygons proved to contain $\Sigma_\beta$.
  Theorem U alone gives $|\beta|<1$.
- **Proposition P (exact spiral modes; non-monotone doubling)** [proved for the exact modes; existence of oscillating ones [numerical]].
  For log-spiral cones with $\psi\in C^2$ and every eigenvalue $\mu=a+i\nu$ of $L$ with $a>0$ and eigenfunction $\phi$, $h_\mu:=\operatorname{Re}\big(e^{(\mu-\frac12)t}\phi(\omega)\big)$ (in spiral coordinates) is admissible, and
  $N_{h_\mu}(0,e^s)$ is an explicit $\pi/|\nu|$-periodic function of $s$. It is non-constant iff $\nu\neq0$, $\int_\Sigma\phi^2\,d\sigma\neq0$ and $\nu\log2\notin\pi\Z$. Numerically this happens for
  twisted non-circular profiles (§6). So, unlike at exact-cone vertices (Prop. 3.1), the doubling index at a spiral vertex is in general not eventually monotone.
- **Open** (§7). Large twist (no gauge with $\theta_g<\pi/4$; e.g. $|\beta|m_X\ge1$ and beyond the range of §4.1): the smallest missing lemma is the completeness of the Mellin–Floquet root functions
  (equivalently, no solution of $(\partial_t-\beta J)^2w=Bw$ on a half-cylinder decays faster than every exponential). The method fails there
  because the spectral sector then has opening $\ge\pi/2$ while the resolvent has order $2$; numerically, for $\beta=2$ the eigenvalues themselves reach $|\arg\mu|=52°>45°$ (§6).
  Log-periodic cones (one similarity) and Problem 1 are also open.
  For the $C^1$ class requested (normal with modulus $1/\log\log(1/r)$), §8 shows that the non-rotating ("opening" or fixed-direction tilt) models have bounded
  $N_h(0,\cdot)$ by Cor. F.2 of `constructor_B.md` [proved], and isolates the rotating ($C^1$ spiral) models as the first genuinely new case [heuristic + missing lemma].

## 1. Setting: spiral coordinates and the cylinder problem

**Lemma 1.1 (spiral coordinates)** [proved]. Let $T$ be spiral-invariant with rate $\beta$ and $\Sigma=T\cap S^2$. Define
$\Phi:\R\times S^2\to\R^3\setminus\{0\}$, $\Phi(t,\omega)=e^tR_{\beta t}\omega=\Lambda_{e^t}\omega$. Then:
(a) $\Phi$ is a diffeomorphism, $\Phi(\R\times\Sigma)=T$ and $\Phi((-\infty,t_0)\times\Sigma)=T\cap B(0,e^{t_0})$;
(b) $\Sigma$ is open, and $\Sigma$ is connected (since $T$ is);
(c) $dy=e^{3t}\,dt\,d\sigma(\omega)$;
(d) for $v\in C^2(T)$ and $u=v\circ\Phi$: $(|y|\partial_{|y|}v)\circ\Phi=Du$ with $D:=\partial_t-\beta J$; $|\nabla v|^2\circ\Phi=e^{-2t}\big((Du)^2+|\nabla_{S^2}u|^2\big)$;
and $(|y|^2\Delta v)\circ\Phi=D^2u+Du+\Delta_{S^2}u$. Consequently $v$ is harmonic iff $w:=e^{t/2}u$ solves $D^2w=Bw$, $B=-\Delta_{S^2}+\frac14$ (use $D(e^{-t/2}w)=e^{-t/2}(Dw-\frac12w)$).

*Proof.* (a) $\Phi$ is smooth with smooth inverse $y\mapsto(\log|y|,R_{-\beta\log|y|}(y/|y|))$. If $y\in T$ then $\omega:=\Lambda_{|y|}^{-1}y\in T\cap S^2$ (invariance and
$|\Lambda_s^{-1}y|=|y|/s$), so $y=\Phi(\log|y|,\omega)\in\Phi(\R\times\Sigma)$; conversely $\Phi(t,\omega)=\Lambda_{e^t}\omega\in T$ for $\omega\in\Sigma$. (b) $\Sigma$ is open in $S^2$.
If $\Sigma=\Sigma_1\sqcup\Sigma_2$ with $\Sigma_i$ open and nonempty, then $T=\Phi(\R\times\Sigma_1)\sqcup\Phi(\R\times\Sigma_2)$ would disconnect the domain $T$.
(c) In standard log-polar coordinates $y=e^t\hat\omega$ one has $dy=e^{3t}dt\,d\sigma(\hat\omega)$; the map $(t,\omega)\mapsto(t,R_{\beta t}\omega)$ preserves $dt\,d\sigma$.
(d) Put $\hat v(t,\hat\omega)=v(e^t\hat\omega)$, so $u(t,\omega)=\hat v(t,R_{\beta t}\omega)$. Since $\frac{d}{dt}R_{\beta t}\omega=\beta X(R_{\beta t}\omega)$ and $X$ commutes with the rotations
$R_\alpha$, $\partial_tu=(\partial_t\hat v+\beta X\hat v)(t,R_{\beta t}\omega)$ and $Ju=(X\hat v)(t,R_{\beta t}\omega)$, hence $Du=(\partial_t\hat v)(t,R_{\beta t}\omega)=(|y|\partial_{|y|}v)\circ\Phi$.
Rotations are isometries of $S^2$, so $\nabla_{S^2}$ and $\Delta_{S^2}$ commute with them. The formulas follow from $|\nabla v|^2=|y|^{-2}((|y|\partial_{|y|}v)^2+|\nabla_{S^2}v|^2)$ and
$|y|^2\Delta v=(|y|\partial_{|y|})^2v+|y|\partial_{|y|}v+\Delta_{S^2}v$ (valid in $\R^3$). ∎

**Log-spiral cones.** For $\psi:\R/2\pi\Z\to\R$ Lipschitz, $g(y')=|y'|\psi(\theta-\beta\log|y'|)$, $g(0)=0$, the epigraph $T=\{y_3>g(y')\}$ satisfies
$g(sR_{\beta\log s}y')=sg(y')$, hence $\Lambda_s(T)=T$ (paper, Lemma `lem:spiral`(a)); $T$ is connected (homeomorphic to a half-space) and $0\in\partial T$.
$S^2\setminus\overline\Sigma\supset\{\omega:\omega_3<-L|\omega'|\}$ ($L=\Lip g$) has interior, so $\lambda_1(\Sigma)>0$ by domain monotonicity. Here $|X(\omega)|=|\omega'|=\sin\vartheta$
($\vartheta$ = polar angle), and $\omega\in\Sigma$ iff $\cot\vartheta>\psi(\theta-\beta\log\sin\vartheta)$; choosing $\theta$ with $\psi(\theta-\beta\log\sin\vartheta)=\min\psi$ shows
$m_X=\sup_\Sigma\sin\vartheta=(1+((\min\psi)_+)^2)^{-1/2}$. So $m_X=1$ unless $\psi>0$ everywhere (a "pointed" spiral cone).

**Standing hypotheses (SH).** $T$ is spiral-invariant with rate $\beta$, $\lambda_1(\Sigma)>0$; $R>0$; $h\in C(\overline T\cap B(0,R))$ is harmonic in $T\cap B(0,R)$,
$h=0$ on $\partial T\cap B(0,R)$, $h\not\equiv0$. (This is the vertex situation of Prop. D: there $\Omega\cap B=T\cap B$, and $h|_{T\cap B}\not\equiv0$ by unique
continuation in the domain $\Omega$.) Since $h\circ\Lambda_s$ satisfies (SH) with $R/s$, and $N_{h\circ\Lambda_s}(0,r)=N_h(0,sr)$, we may and do assume $R>e^2$.
Put $u:=h\circ\Phi$ and $w:=e^{t/2}u$ on $(-\infty,\log R)\times\Sigma$, and $M_0:=\sup_{T\cap B(0,e^{3/2})}|h|<\infty$.

**Lemma 1.2 (weak cylinder equation, energy)** [proved].
(a) $w(t)\in H^1_0(\Sigma)$ for a.e. $t<\log R$; $w,\ \partial_tw\in L^2_{loc}((-\infty,\log R);L^2(\Sigma))$ and $w\in L^2_{loc}((-\infty,\log R);H^1_0(\Sigma))$.
(b) For every $\vartheta\in C^\infty_c((-\infty,\log R)\times\Sigma)$: $\displaystyle\iint\big[Dw\,D\vartheta+\nabla w\cdot\nabla\vartheta+\tfrac14w\vartheta\big]\,dt\,d\sigma=0$ ($\nabla=\nabla_{S^2}$).
(c) $\|w(t)\|_{L^2(\Sigma)}^2\le4\pi M_0^2e^{t}$ for $t\le3/2$, and $\int_{s-1}^s\big(\|Dw\|^2+\|\nabla w\|^2\big)dt\le C_0e^{s}$ for $s\le\frac12$, with $C_0=174\pi M_0^2$.

*Proof.* By the paper's Prop. 3.1, Step 1, $\nabla h\in L^2(T\cap B(0,r))$ for $r<R$ and $\chi h\in H^1_0(T\cap B(0,R))$ for $\chi\in C^\infty_c(B(0,R))$. That proof uses only that $h$ is
continuous on $\overline T\cap B(0,R)$, harmonic in $T\cap B(0,R)$ and zero on $\partial T\cap B(0,R)$, plus the fact that $\{h=0\}$ is null on each component of $T\cap B(0,R)$ where $h\not\equiv0$.
Here $T\cap B(0,R)=\Phi((-\infty,\log R)\times\Sigma)$ is connected (Lemma 1.1(a,b)), so conicity is not needed. By Lemma 1.1(c,d),
$\int_{T\cap B(0,e^{s})}|\nabla h|^2dy=\int_{-\infty}^{s}\!\!\int_\Sigma e^{t}((Du)^2+|\nabla u|^2)$. On $(t_a,t_b)\times\Sigma$ the weights are bounded above and below and $\Phi$ is a
diffeomorphism with bounded derivatives, so approximants of $\chi h$ in $C^\infty_c(T\cap B(0,R))$ give approximants of $w$ in $C^\infty_c((t_a,t_b)\times\Sigma)$ in $H^1$; by Fubini and a
subsequence, $w(t)\in H^1_0(\Sigma)$ for a.e. $t$ (as in Step 2 of Theorem B of `constructor_A.md`). This gives (a), since $\partial_tw=Dw+\beta Jw$ and $|Jw|\le|\nabla w|$.
(b) For $\vartheta$ as stated, $\tilde\vartheta:=(e^{-t/2}\vartheta)\circ\Phi^{-1}\in C^\infty_c(T\cap B(0,R))$ and $\int\nabla h\cdot\nabla\tilde\vartheta=0$. By Lemma 1.1(c,d) and polarization,
$0=\iint e^t\big[Du\,D(e^{-t/2}\vartheta)+\nabla u\cdot\nabla(e^{-t/2}\vartheta)\big]$. With $u=e^{-t/2}w$: $e^tDu\,D(e^{-t/2}\vartheta)=(Dw-\frac12w)(D\vartheta-\frac12\vartheta)$ and
$e^t\nabla u\cdot\nabla(e^{-t/2}\vartheta)=\nabla w\cdot\nabla\vartheta$. Finally $\iint(wD\vartheta+\vartheta Dw)=\iint D(w\vartheta)=0$, since $\iint\partial_t(w\vartheta)=0$ and
$\int_\Sigma J(w\vartheta)\,d\sigma=\int_\Sigma\operatorname{div}(w\vartheta X)\,d\sigma=0$ ($\operatorname{div}X=0$, $w\vartheta$ compactly supported in $\Sigma$).
(c) $|u|\le M_0$ for $t\le3/2$ and $|\Sigma|\le4\pi$. Let $\eta\in C^\infty_c(\R)$, $0\le\eta\le1$, $\eta=1$ on $[s-1,s]$, $\operatorname{supp}\eta\subset[s-2,s+1]$, $|\eta'|\le2$. Then
$\eta(\log|y|)^2h\in H^1_0(T\cap\{e^{s-2}<|y|<e^{s+1}\})$ (Step 1 of Prop. 3.1, times a smooth cut-off), so its transport $\eta^2w$ lies in $H^1_0((s-2,s+1)\times\Sigma)$, and by
density (b) holds with $\vartheta=\eta^2w$ ($s+1\le\frac32<\log R$). Since $D(\eta^2w)=\eta^2Dw+2\eta\eta'w$ and $\nabla(\eta^2w)=\eta^2\nabla w$,
$\iint\eta^2(|Dw|^2+|\nabla w|^2+\frac14w^2)=-2\iint\eta\eta'wDw\le\frac12\iint\eta^2|Dw|^2+2\iint\eta'^2w^2$. Hence
$\int_{s-1}^s(\|Dw\|^2+\|\nabla w\|^2)\le4\iint\eta'^2w^2\le16\int_{s-2}^{s+1}4\pi M_0^2e^{t}dt\le64\pi M_0^2e^{s+1}\le C_0e^s$, as $64e<174$. ∎

**The cut-off solution.** Fix $\zeta\in C^\infty(\R)$, $0\le\zeta\le1$, $\zeta=1$ on $(-\infty,-1]$, $\zeta=0$ on $[0,\infty)$. Put $W:=\zeta w$ (extended by $0$ for $t\ge0$) and
$F:=\zeta''w+2\zeta'Dw$. Then $F\in L^2(\R\times\Sigma)$ is supported in $[-1,0]\times\overline\Sigma$, and for all $\vartheta\in C^\infty_c(\R\times\Sigma)$
$$\iint\big[DW\,D\vartheta+\nabla W\cdot\nabla\vartheta+\tfrac14W\vartheta\big]=-\iint F\vartheta .\tag{1.1}$$
*Proof of (1.1).* $DW\,D\vartheta=\zeta DwD\vartheta+\zeta'wD\vartheta=Dw\,D(\zeta\vartheta)-\zeta'\vartheta Dw+\zeta'wD\vartheta$. Lemma 1.2(b) with the test function $\zeta\vartheta$ kills the terms
with $\zeta\vartheta$, and $\iint\zeta'wD\vartheta=-\iint D(\zeta'w)\vartheta=-\iint(\zeta''w+\zeta'Dw)\vartheta$ ($D$ is skew on compactly supported functions, as in the proof of (b)). ∎
By Lemma 1.2(c), for every $\sigma<\frac12$: $\int_{-\infty}^0e^{-2\sigma t}(\|W\|^2_{H^1}+\|DW\|^2)dt<\infty$.

## 2. The Mellin–Floquet pencil

Complex Hilbert spaces: $L^2=L^2(\Sigma;\C)$ with $\langle f,g\rangle=\int_\Sigma f\bar g\,d\sigma$, $\mathcal V:=H^1_0(\Sigma;\C)$, $\mathcal V^*$ its antidual. $J:\mathcal V\to L^2$ is bounded,
$\|J\phi\|\le m_X\|\nabla\phi\|$ (pointwise $|X\cdot\nabla\phi|\le|X||\nabla\phi|$), and **skew**: $\langle J\phi,\psi\rangle=-\langle\phi,J\psi\rangle$ for $\phi,\psi\in\mathcal V$ (for $C^\infty_c$ functions this is
$\int_\Sigma\operatorname{div}(\phi\bar\psi X)=0$; extend by density). In particular $\langle J\phi,\phi\rangle\in i\R$.

**Definition.** For $\mu\in\C$ let $L(\mu):\mathcal V\to\mathcal V^*$ be given by the sesquilinear form
$$\ell_\mu(\phi,\psi):=\langle(\mu-\beta J)\phi,(\bar\mu+\beta J)\psi\rangle-\langle\nabla\phi,\nabla\psi\rangle-\tfrac14\langle\phi,\psi\rangle
=\mu^2\langle\phi,\psi\rangle-2\beta\mu\langle J\phi,\psi\rangle-\beta^2\langle J\phi,J\psi\rangle-\langle\nabla\phi,\nabla\psi\rangle-\tfrac14\langle\phi,\psi\rangle .$$
For smooth $\phi$ this is $\langle((\mu-\beta J)^2-B)\phi,\psi\rangle$, $B=-\Delta_{S^2}+\frac14$, i.e. $L(\mu)$ is the weak form of $(\mu-\beta J)^2-B$; $e^{\mu t}\phi$ solves (1.1) with $F=0$ on $\R\times\Sigma$ iff $L(\mu)\phi=0$.
The *spectrum* is $\mathfrak S:=\{\mu:L(\mu)\text{ not invertible}\}$.

Let $a(\phi,\psi):=\langle\nabla\phi,\nabla\psi\rangle+\frac14\langle\phi,\psi\rangle+\beta^2\langle J\phi,J\psi\rangle$, an inner product on $\mathcal V$ equivalent to the $H^1$ one; write
$A:\mathcal V\to\mathcal V^*$ for its Riesz isomorphism and $\nu_1\le\nu_2\le\dots$ for the eigenvalues of the associated self-adjoint operator on $L^2$ (Friedrichs).
Then $L(\mu)=-A+\mu^2\iota-2\beta\mu\tilde J$, where $\iota,\tilde J:\mathcal V\to\mathcal V^*$, $\langle\iota\phi,\psi\rangle=\langle\phi,\psi\rangle$, $\langle\tilde J\phi,\psi\rangle=\langle J\phi,\psi\rangle$. Both are compact
($\mathcal V\hookrightarrow L^2$ is compact for every open $\Sigma\subset S^2$ by Rellich, and $L^2\hookrightarrow\mathcal V^*$ is its adjoint).

**Lemma 2.1 (Fredholm structure)** [proved]. $L(\mu)=-A(I-K(\mu))$ with $K(\mu):=\mu^2K_2+\mu K_1$, $K_2:=A^{-1}\iota$, $K_1:=-2\beta A^{-1}\tilde J$ compact on $\mathcal V$. Hence
$\mathfrak S$ is discrete, $\mu\mapsto L(\mu)^{-1}$ is meromorphic on $\C$ with values in $\mathcal L(\mathcal V^*,\mathcal V)$, holomorphic off $\mathfrak S$, and $\mu\in\mathfrak S$ iff $L(\mu)\phi=0$ for some $\phi\neq0$.
$\mathfrak S$ is invariant under $\mu\mapsto\bar\mu$ (coefficients real) and $\mu\mapsto-\bar\mu$ (because $\ell_\mu(\phi,\psi)=\overline{\ell_{-\bar\mu}(\psi,\phi)}$, so $L(\mu)^*=L(-\bar\mu)$).
*Proof.* $A^{-1}L(\mu)=-(I-K(\mu))$ is immediate. $I-K(0)=I$ is invertible. The analytic Fredholm theorem [RS, Thm VI.14: if $f$ is analytic on a domain $D\subset\C$
with values in the compact operators on a Hilbert space and $I-f(z_0)$ is invertible for some $z_0$, then $(I-f(z))^{-1}$ exists off a discrete set $S\subset D$, is meromorphic in $D$,
and for $z\in S$ the equation $f(z)\psi=\psi$ has a nonzero solution] applies to $f=K$. For the adjoint identity:
$\overline{\ell_{-\bar\mu}(\psi,\phi)}=\overline{\bar\mu^2\langle\psi,\phi\rangle+2\beta\bar\mu\langle J\psi,\phi\rangle-\beta^2\langle J\psi,J\phi\rangle-\dots}=\mu^2\langle\phi,\psi\rangle+2\beta\mu\langle\phi,J\psi\rangle-\dots=\ell_\mu(\phi,\psi)$ by skewness. ∎

**Theorem S (spectral localization and resolvent bounds)** [proved].
(a) If $\phi\in\mathcal V$, $\|\phi\|=1$, put $b:=\|\nabla\phi\|^2+\frac14$, $\kappa:=-i\langle J\phi,\phi\rangle\in\R$, $j:=\|J\phi\|$ and $\rho:=\sqrt{b+\beta^2(j^2-\kappa^2)}$. Then
$$\ell_\mu(\phi,\phi)=(\mu-z_+)(\mu-z_-),\qquad z_\pm:=i\beta\kappa\pm\rho,\qquad \rho\ge\sqrt b\ge\gamma_1,\qquad|\beta\kappa|\le|\beta|m_X\rho .$$
(b) Every $\mu\in\mathfrak S$ equals $z_+$ or $z_-$ for a normalized eigenfunction. Hence $\mathfrak S\subset\mathcal S_*:=\{\mu:|\operatorname{Re}\mu|\ge\gamma_1,\ |\operatorname{Im}\mu|\le\tan\theta_*\,|\operatorname{Re}\mu|\}$.
(c) Let $\theta_*<\theta_0\le\pi/2$, $s_0:=\sin(\theta_0-\theta_*)$ and $\Gamma_{\theta_0}:=\{0\}\cup\{\mu\neq0:\theta_0\le|\arg\mu|\le\pi-\theta_0\}$. For $\mu\in\Gamma_{\theta_0}$ and $\phi\in\mathcal V$,
$$|\ell_\mu(\phi,\phi)|\ge\tfrac{s_0^2}2\big(|\mu|^2\|\phi\|^2+\|\nabla\phi\|^2+\tfrac14\|\phi\|^2\big),$$
$L(\mu):\mathcal V\to\mathcal V^*$ is an isomorphism, and for $f\in L^2$: $\|L(\mu)^{-1}f\|\le\frac{\|f\|}{s_0^2\max(|\mu|,\gamma_1)^2}$, $\|\nabla L(\mu)^{-1}f\|\le\frac{\sqrt2\,\|f\|}{s_0^2\max(|\mu|,\gamma_1)}$.
(d) In the open strip $|\operatorname{Re}\mu|<\gamma_1$, $L(\mu)$ is an isomorphism; for $|\operatorname{Re}\mu|\le\gamma<\gamma_1$, $|\ell_\mu(\phi,\phi)|\ge(1-\gamma/\gamma_1)^2(\|\nabla\phi\|^2+\frac14\|\phi\|^2)$.

*Proof.* (a) By skewness $\langle\phi,J\phi\rangle=-\langle J\phi,\phi\rangle=-i\kappa$. So $\ell_\mu(\phi,\phi)=\mu^2-2i\beta\kappa\mu-\beta^2j^2-b=(\mu-i\beta\kappa)^2-\rho^2$, which factors as stated.
$|\kappa|=|\langle J\phi,\phi\rangle|\le j$ (Cauchy–Schwarz), so $\rho^2\ge b\ge\lambda_1(\Sigma)+\frac14$ (Rayleigh quotient). Also $|\kappa|\le j\le m_X\|\nabla\phi\|\le m_X\sqrt b\le m_X\rho$.
(b) If $L(\mu)\phi=0$, $\|\phi\|=1$, then $\ell_\mu(\phi,\phi)=0$, so $\mu\in\{z_+,z_-\}$; $|\operatorname{Re}z_\pm|=\rho\ge\gamma_1$ and $|\operatorname{Im}z_\pm|=|\beta\kappa|\le|\beta|m_X\rho$.
(c) $z_\pm\in\mathcal S_*$, so $|\arg z_+|\le\theta_*$ and $|\arg z_--\pi|\le\theta_*$. For $\mu\in\Gamma_{\theta_0}\setminus\{0\}$ the angle $\vartheta$ between the vectors $\mu$ and $z_\pm$ satisfies
$\theta_0-\theta_*\le\vartheta\le\pi$. If $\vartheta\ge\pi/2$ then $|\mu-z|^2\ge|\mu|^2+|z|^2$; if $\vartheta<\pi/2$ then $|\mu-z|\ge\max(|\mu|,|z|)\sin\vartheta$ (distance from a point to a line through
$0$). In both cases $|\mu-z_\pm|\ge s_0\max(|\mu|,|z_\pm|)\ge s_0\max(|\mu|,\rho)$; for $\mu=0$, $|z_\pm|\ge\rho$. Hence $|\ell_\mu(\phi,\phi)|\ge s_0^2\max(|\mu|,\rho)^2\|\phi\|^2\ge\frac{s_0^2}2(|\mu|^2+b)\|\phi\|^2$,
which is the displayed bound. Invertibility: give $\mathcal V$ the inner product $\langle\phi,\psi\rangle_\mu:=|\mu|^2\langle\phi,\psi\rangle+\langle\nabla\phi,\nabla\psi\rangle+\frac14\langle\phi,\psi\rangle$ and write
$\ell_\mu(\phi,\psi)=\langle\mathcal T\phi,\psi\rangle_\mu$ with $\mathcal T$ bounded. The numerical range of $\mathcal T$ is convex (Toeplitz–Hausdorff) and lies in $\{|z|\ge c\}$, $c=s_0^2/2$; its closure has a
point $z_0$ nearest to $0$, $|z_0|\ge c$, and convexity gives $\operatorname{Re}(\bar z_0\langle\mathcal T\phi,\phi\rangle_\mu)\ge|z_0|^2\|\phi\|_\mu^2$. So $e^{-i\arg z_0}\ell_\mu$ is coercive and Lax–Milgram applies.
For $\phi=L(\mu)^{-1}f$ (i.e. $\ell_\mu(\phi,\psi)=\langle f,\psi\rangle$ for all $\psi\in\mathcal V$): $|\ell_\mu(\phi,\phi)|=|\langle f,\phi\rangle|\le\|f\|\|\phi\|$, while the first part of the argument gives
$|\ell_\mu(\phi,\phi)|\ge s_0^2\max(|\mu|,\gamma_1)^2\|\phi\|^2$; hence the $L^2$ bound. Then $\frac{s_0^2}2\|\nabla\phi\|^2\le\|f\|\|\phi\|$ gives the gradient bound.
(d) For $\mu=\sigma+i\tau$, $|\sigma|\le\gamma$: $|\mu-z_\pm|\ge|\operatorname{Re}(\mu-z_\pm)|=\rho\mp\sigma\ge\rho-\gamma\ge(1-\gamma/\gamma_1)\rho$, so $|\ell_\mu(\phi,\phi)|\ge(1-\gamma/\gamma_1)^2\rho^2\ge(1-\gamma/\gamma_1)^2b$
(for $\|\phi\|=1$); then argue as in (c). ∎

*Remarks.* (1) **Rotation-invariant $\Sigma$** (circular cones $\{y_3>c|y'|\}$, which are spiral-invariant for every $\beta$): $J$ commutes with $B$ and preserves the form domain, the
eigenfunctions are $e^{im\varphi}P_{m,k}(\vartheta)$ and $\mathfrak S=\{i\beta m\pm\sqrt{\lambda_{m,k}+\frac14}\}$. Equality $|\kappa|=j$ holds there, and $\operatorname{Re}\mu-\frac12=\alpha_{m,k}$ are the usual cone exponents
(the spiral frame only adds the phase $e^{i\beta mt}$). (2) **Sanity check $d=2$** [proved, elementary]: for the planar log-spiral domain $\{\theta-\beta\log r\in(0,\ell)\}$ the conformal map $\log z$
gives a slanted strip and $\mathfrak S=\{\pm\pi n(1+\beta^2)/\ell\}$, real. So the sector in (b) is an upper bound, not always attained. (3) $\operatorname{Re}\mu\ge\gamma_1$ for the decaying
modes means $|h|\lesssim|y|^{\gamma_1-1/2-\varepsilon}$ in mean (Theorem D): the vanishing order at the vertex is at least $\alpha_1(\Sigma)=\gamma_1-\frac12$, the exponent of the exact cone over $\Sigma$.

## 3. The expansion and the dichotomy

**Laplace transform.** For $\operatorname{Re}\mu<\frac12$ put $\widehat W(\mu):=\int_\R e^{-\mu t}W(t)\,dt\in\mathcal V$ and $\widehat F(\mu):=\int_{-1}^0e^{-\mu t}F(t)\,dt\in L^2$ (Bochner integrals;
absolutely convergent by §1: $\int_{-\infty}^0e^{-\operatorname{Re}\mu\,t}\|W\|_{H^1}\le(\int e^{-2\sigma t}\|W\|_{H^1}^2)^{1/2}(\int_{-\infty}^0e^{2(\sigma-\operatorname{Re}\mu)t})^{1/2}$ with $\operatorname{Re}\mu<\sigma<\frac12$). $\widehat F$ is entire and
$\|\widehat F(\mu)\|\le e^{\max(\operatorname{Re}\mu,0)}\|F\|_{L^1(\R;L^2)}$.

**Lemma 3.1** [proved]. $L(\mu)\widehat W(\mu)=\widehat F(\mu)$ for $\operatorname{Re}\mu<\frac12$. Consequently $\widehat W=L^{-1}\widehat F$ extends meromorphically to $\C$, holomorphically to
$\{\operatorname{Re}\mu<\gamma_1\}$, with poles only in $\mathfrak S_+:=\mathfrak S\cap\{\operatorname{Re}\mu\ge\gamma_1\}$.
*Proof.* Take in (1.1) (complexified) $\vartheta(t,\omega)=\chi(t/n)e^{-\bar\mu t}\psi(\omega)$ with $\psi\in C^\infty_c(\Sigma)$ and $\chi\in C^\infty_c(\R)$ equal to $1$ near $0$, and let $n\to\infty$ by dominated
convergence (the integrands are dominated by $e^{-\operatorname{Re}\mu\,t}(\|W\|_{H^1}+\|DW\|)\|\psi\|_{H^1}$, integrable as above, and $W=0$ for $t\ge0$). Since $D\vartheta\to e^{-\bar\mu t}(-\bar\mu-\beta J)\psi$
and $\int e^{-\mu t}DW\,dt=(\mu-\beta J)\widehat W(\mu)$ (integration by parts in $t$; $J$ commutes with the Bochner integral), (1.1) becomes
$-\langle(\mu-\beta J)\widehat W,(\bar\mu+\beta J)\psi\rangle+\langle\nabla\widehat W,\nabla\psi\rangle+\frac14\langle\widehat W,\psi\rangle=-\langle\widehat F(\mu),\psi\rangle$, i.e. $\ell_\mu(\widehat W(\mu),\psi)=\langle\widehat F(\mu),\psi\rangle$; extend to
$\psi\in\mathcal V$ by density. Off $\mathfrak S$, $\widehat W=L^{-1}\widehat F$, which is meromorphic on $\C$ (Lemma 2.1). In $\{\operatorname{Re}\mu<\frac12\}$ it agrees with the holomorphic Laplace transform, so its
singularities there are removable; $\mathfrak S\cap\{|\operatorname{Re}\mu|<\gamma_1\}=\varnothing$ by Theorem S. ∎

**Theorem X (expansion)** [proved]. Let $0<\sigma\notin\operatorname{Re}\mathfrak S$. Let $\mu_1,\dots,\mu_N$ be the poles of $\widehat W$ with $\operatorname{Re}\mu_j<\sigma$ (finitely many, since
$\mathfrak S\cap\{\operatorname{Re}\le\sigma\}$ is bounded by Theorem S(b) and discrete). Define $e^{\mu_jt}P_j(t):=-\operatorname{Res}_{\mu=\mu_j}\big(e^{\mu t}\widehat W(\mu)\big)$ ($P_j$ a polynomial in $t$ with
coefficients in $\mathcal V$; if $\widehat W=\sum_{k=1}^{m}c_{-k}(\mu-\mu_j)^{-k}+\dots$, then $P_j(t)=-\sum_{k=1}^mc_{-k}t^{k-1}/(k-1)!$) and
$\mathcal R_\sigma(t):=\frac1{2\pi}\int_\R e^{(\sigma+i\tau)t}\widehat W(\sigma+i\tau)\,d\tau$ (an $L^2_{loc}$ inverse Fourier transform). Then
$$W(t)=\sum_{j=1}^Ne^{\mu_jt}P_j(t)+\mathcal R_\sigma(t)\ \text{ for a.e. }t,\qquad\int_\R e^{-2\sigma t}\|\mathcal R_\sigma(t)\|_{H^1}^2dt=\frac1{2\pi}\int_\R\|\widehat W(\sigma+i\tau)\|_{H^1}^2d\tau<\infty .$$
Each $e^{\mu_jt}P_j(t)$ solves the homogeneous equation on $\R\times\Sigma$.
*Proof.* *Bounds on vertical lines.* Fix $\theta_0:=\frac12(\theta_*+\frac\pi2)$. If $0\le\operatorname{Re}\mu\le\sigma$ and $|\operatorname{Im}\mu|\ge\tau_0:=\sigma\tan\theta_0$, then $\mu\in\Gamma_{\theta_0}$, so by Theorem S(c)
$\|\widehat W(\mu)\|_{H^1}\le C_1(1+|\mu|)^{-1}e^{\sigma}\|F\|_{L^1(L^2)}$. On the line $\operatorname{Re}\mu=\sigma$ there are no poles; so $\tau\mapsto\widehat W(\sigma+i\tau)\in L^2(\R;\mathcal V)$, and Plancherel gives the
identity for $\mathcal R_\sigma$. *Contour shift.* Let $\chi\in C^\infty_c(\R)$, $\psi\in L^2$, $\check\chi(\mu):=\int\chi(t)e^{\mu t}dt$ (entire, $|\check\chi(\mu)|\le C_k(1+|\operatorname{Im}\mu|)^{-k}$ uniformly for
$0\le\operatorname{Re}\mu\le\sigma$), $g(\mu):=\check\chi(\mu)\langle\widehat W(\mu),\psi\rangle$. Integrate $g$ counterclockwise over the boundary of $[0,\sigma]\times[-M,M]$, $M>\tau_0$. The horizontal sides contribute
$O(M^{-k})\to0$, since $\widehat W$ is bounded there. By Parseval, $\frac1{2\pi i}\int_{\operatorname{Re}\mu=0}g\,d\mu=\int\chi\langle W,\psi\rangle dt$ (on $\operatorname{Re}\mu=0$, $\widehat W$ is the Fourier transform of $W\in L^1\cap L^2(\R;\mathcal V)$) and
$\frac1{2\pi i}\int_{\operatorname{Re}\mu=\sigma}g\,d\mu=\int\chi\langle\mathcal R_\sigma,\psi\rangle dt$. The residue theorem gives $\int\chi\langle\mathcal R_\sigma-W,\psi\rangle dt=\sum_j\operatorname{Res}_{\mu_j}g=\int\chi\langle\sum_j\operatorname{Res}_{\mu_j}(e^{\mu t}\widehat W),\psi\rangle dt$.
As $\chi,\psi$ are arbitrary, the identity holds a.e. *Homogeneity.* $L(\mu)\widehat W(\mu)=\widehat F(\mu)$ is entire, so the principal part of $L(\mu)(e^{\mu t}\widehat W(\mu))$ at $\mu_j$ vanishes; this
says that the residue term satisfies (1.1) with $F=0$ on $\R\times\Sigma$ (expand $e^{\mu t}$ in powers of $\mu-\mu_j$; the computation of Lemma 3.1 run backwards). ∎

(The expansion is Kondrat'ev's method [Ko] in its simplest, $t$-invariant form; the only spiral-specific input is Theorem S.)

**Lemma 3.2 (trigonometric windows)** [proved]. Let $Q(t)=\sum_{k=1}^Ke^{i\nu_kt}q_k$ with distinct $\nu_k\in\R$ and $q_k\in L^2$ not all $0$. Then
$c_Q:=\inf_{s\in\R}\int_{s-1}^s\|Q(t)\|^2dt>0$ and $\|Q(t)\|\le C_Q:=\sum_k\|q_k\|$.
*Proof.* If $\int_{s_n-1}^{s_n}\|Q\|^2\to0$, pass to a subsequence with $e^{i\nu_ks_n}\to e^{i\theta_k}$ for all $k$ (compactness of the torus). Then $Q(s_n-\tau)\to\tilde Q(\tau):=\sum_ke^{i\theta_k}e^{-i\nu_k\tau}q_k$
uniformly on $[0,1]$, so $\int_0^1\|\tilde Q\|^2=0$. Pairing $\tilde Q(\tau)=0$ ($\tau\in[0,1]$) with each $\psi\in L^2$ gives the exponential polynomial $\sum_ke^{i\theta_k}\langle q_k,\psi\rangle e^{-i\nu_k\tau}\equiv0$ on an interval,
hence all $\langle q_k,\psi\rangle=0$ (distinct exponentials are linearly independent), so all $q_k=0$. ∎

**Theorem D (dichotomy)** [proved]. Under (SH), let $\mathcal P$ be the set of poles of $\widehat W$.
(i) If $\mathcal P\neq\varnothing$, let $a:=\min\operatorname{Re}\mathcal P$ ($\ge\gamma_1$) and let $n$ be the largest degree of the $P_j$ with $\operatorname{Re}\mu_j=a$. Write
$\sum_{\operatorname{Re}\mu_j=a}e^{\mu_jt}P_j(t)=e^{at}\sum_{k=0}^nt^kQ_k(t)$ with $Q_k$ trigonometric polynomials, $Q:=Q_n\not\equiv0$. Then there are $s_*<-1$ and $0<c\le C$ with
$$c\,|s|^{2n}e^{(2+2a)s}\le H_h(0,e^s)\le C\,|s|^{2n}e^{(2+2a)s}\quad(s\le s_*),\qquad\sup_{0<r\le e^{s_*}/2}N_h(0,r)<\infty ,$$
and $N_h(0,e^s)-\Pi(s)\to0$ as $s\to-\infty$, where $\Pi(s):=(2+2a)\log2+\log\frac{G(s+\log2)}{G(s)}$, $G(s):=\int_0^\infty e^{-(2+2a)\tau}\|Q(s-\tau)\|^2d\tau$
(a trigonometric polynomial in $s$, bounded below by $e^{-(2+2a)}c_Q$). The error is $O(1/|s|)$ in general and $O(e^{-\delta|s|})$ for some $\delta>0$ if $n=0$.
(ii) If $\mathcal P=\varnothing$, then $\int_{-\infty}^{-1}e^{-2\sigma t}\|w(t)\|_{H^1}^2dt<\infty$ for every $\sigma$, so $H_h(0,r)=O(r^K)$ for every $K$, and $\limsup_{r\to0}N_h(0,r)=\infty$.

*Proof.* For $t\le-1$, $W=w$ and $H_h(0,e^s)=\int_{-\infty}^se^{2t}\|w(t)\|^2dt$ (Lemma 1.1(c)).
(ii) Theorem X with no residues gives $W=\mathcal R_\sigma$ for every admissible $\sigma$. Then $H_h(0,e^s)\le e^{(2+2\sigma)s}\int e^{-2\sigma t}\|\mathcal R_\sigma\|^2$ for $s\le-1$. If $N_h(0,t)\le S$ for $t\le r_0$, then
$H_h(0,2^{-k}r_0)\ge e^{-kS}H_h(0,r_0)$, contradicting $H=O(r^K)$ for $K>S/\log2$.
(i) Choose $\sigma\in(a,a')$, $a':=\min(\operatorname{Re}\mathcal P\cap(a,\infty))$ (or $a'=\infty$), $\sigma\notin\operatorname{Re}\mathfrak S$. By Theorem X, $w=M+\mathcal R_\sigma$ on $t\le-1$, $M(t):=e^{at}\sum_{k\le n}t^kQ_k(t)$. Let
$C_2:=\sum_k C_{Q_k}$; for $t\le-1$: $\|M(t)\|\le C_2e^{at}(1+|t|)^n$, and $\|M(t)\|\ge e^{at}(|t|^n\|Q(t)\|-C_2|t|^{n-1})$ if $n\ge1$ ($=e^{at}\|Q(t)\|$ if $n=0$).
Let $\|\cdot\|_s$ denote the norm of $L^2((-\infty,s),e^{2t}dt;L^2)$. *Upper:* $\|M\|_s^2\le C_2^2\int_{-\infty}^se^{(2+2a)t}(1+|t|)^{2n}dt\le C_2^2c_{n,a}(1+|s|)^{2n}e^{(2+2a)s}$, using
$1+|t|\le(1+|s|)(1+s-t)$ and $c_{n,a}:=\int_0^\infty e^{-(2+2a)\tau}(1+\tau)^{2n}d\tau$; and $\|\mathcal R_\sigma\|_s\le C_Re^{(1+\sigma)s}$, $C_R^2:=\int e^{-2\sigma t}\|\mathcal R_\sigma\|^2$.
*Lower:* on $[s-1,s]$ ($s\le-1$), $|s|\le|t|\le|s|+1$, so by Minkowski
$\|M\|_s\ge e^{(1+a)(s-1)}\big(|s|^nc_Q^{1/2}-C_2(|s|+1)^{n-1}\big)\ge e^{(1+a)(s-1)}|s|^n\big(c_Q^{1/2}-2^{n-1}C_2/|s|\big)$ (for $n=0$ the bracket is $c_Q^{1/2}$). Hence for $s\le s_*$, with
$s_*\le-1$ so negative that $2^{n-1}C_2/|s_*|\le c_Q^{1/2}/2$ and $C_Re^{(\sigma-a)s_*}\le\frac14c_Q^{1/2}e^{-(1+a)}$:
$H_h(0,e^s)^{1/2}\ge\|M\|_s-\|\mathcal R_\sigma\|_s\ge\frac14c_Q^{1/2}e^{-(1+a)}|s|^ne^{(1+a)s}$, and $H_h(0,e^s)^{1/2}\le(C_2c_{n,a}^{1/2}+C_R)(1+|s|)^ne^{(1+a)s}$. Taking the ratio at
$s+\log2$ and $s$ (both $\le s_*$) and using $(1+|s|)/|s|\le2$:
$$N_h(0,e^s)\le(2+2a)\log2+2n\log2+2(1+a)+2\log\frac{4(C_2c_{n,a}^{1/2}+C_R)}{c_Q^{1/2}}\qquad(s\le s_*-\log2).$$
For $e^{s_*}/2\le r\le r_1<R/2$, $N_h(0,r)$ is finite and continuous in $r$ ($H_h(0,\cdot)$ is continuous, finite on $(0,2r_1]$ since $h$ is bounded on $\overline T\cap\overline{B(0,2r_1)}$, and positive
since $h\not\equiv0$ on the connected set $T\cap B(0,R)$), hence bounded.
*Asymptotics.* Substituting $t=s-\tau$, $t^{2n}=s^{2n}(1+\tau/|s|)^{2n}$, so
$\int_{-\infty}^se^{(2+2a)t}t^{2n}\|Q(t)\|^2dt=s^{2n}e^{(2+2a)s}\big(G(s)+O(C_Q^2/|s|)\big)$, because $\int_0^\infty e^{-(2+2a)\tau}((1+\tau/|s|)^{2n}-1)\,d\tau=O(1/|s|)$. The terms $t^kQ_k$, $k<n$, contribute
$O(1/|s|)$ relative to $s^{2n}e^{(2+2a)s}$, and the cross terms with $\mathcal R_\sigma$ contribute $O(e^{(\sigma-a)s})$ relative (Cauchy–Schwarz). Since $G\ge e^{-(2+2a)}c_Q>0$, taking
logarithms of the ratio of $H_h(0,2e^s)$ and $H_h(0,e^s)$ gives $N_h(0,e^s)=\Pi(s)+O(1/|s|)$; if $n=0$ there are no polynomial factors and the error is $O(e^{(\sigma-a)s})$. Finally
$G(s)=\sum_{k,l}\frac{\langle q_k,q_l\rangle}{2+2a+i(\nu_k-\nu_l)}e^{i(\nu_k-\nu_l)s}$. ∎

So **at a spiral vertex the doubling index is bounded unless $h$ vanishes to infinite order there**, with no restriction on $\beta$, $\psi$ or the Lipschitz constant.

## 4. Strong unique continuation for $\theta_*<\pi/4$

**Theorem U** [proved]. Under (SH), if $\theta_*<\pi/4$ (i.e. $|\beta|m_X<1$), then $\widehat W$ has a pole; so case (i) of Theorem D holds and $\limsup_{r\to0}N_h(0,r)<\infty$.

*Cited facts.*
- [GGK, Simon] *Regularized determinant.* For a Hilbert space $\mathcal K$ and $B\in\mathcal S_3(\mathcal K)$ (Schatten class), $\det_3(I+B):=\det\big((I+B)e^{-B+B^2/2}\big)$ is defined; $B\mapsto\det_3(I+B)$ is
  continuous on $\mathcal S_3$, and $z\mapsto\det_3(I+B_0+zB_1)$ is entire for $B_0,B_1\in\mathcal S_3$; $\det_3(I+B)\neq0$ iff $I+B$ is invertible; for trace-class $B$,
  $\det_3(I+B)=\det(I+B)\exp(-\operatorname{Tr}B+\frac12\operatorname{Tr}B^2)$; and $\det_3(I+B)=\prod_k(1+\lambda_k)e^{-\lambda_k+\lambda_k^2/2}$ over the eigenvalues $\lambda_k$ of $B$ (algebraic multiplicities)
  [B. Simon, *Trace ideals and their applications*, 2nd ed., AMS 2005, Thm 9.2 and Thm 9.4 (Lidskii-type formula); I. Gohberg, S. Goldberg, N. Krupnik, *Traces and determinants of linear operators*, Birkhäuser 2000, Ch. IX].
  For trace class $B$ and $x,y\in\mathcal K$: $\det(I+B+x\otimes y^*)=\det(I+B)\,(1+\langle(I+B)^{-1}x,y\rangle)$ when $I+B$ is invertible (multiplicativity of $\det$ and $\det(I+x'\otimes y^*)=1+\langle x',y\rangle$).
- [Weyl] For compact $B$ and $q>0$: $\sum_k|\lambda_k(B)|^q\le\sum_ks_k(B)^q=\|B\|_q^q$ [Simon, Thm 1.15].
- [Hadamard, Borel] An entire $g$ of order $\le\rho<\infty$ with $g(0)\ne0$ is $g=e^{P}\prod_nE(z/a_n,p_0)$, $p_0=\lfloor\rho\rfloor$, $E(u,p)=(1-u)\exp(\sum_{k\le p}u^k/k)$, $\deg P\le\rho$; and
  a canonical product $\prod_nE(z/c_n,p_0)$ with $\sum|c_n|^{-(p_0+1)}<\infty$ has order equal to the convergence exponent of $(c_n)$ [Titchmarsh, *The theory of functions*, 2nd ed., §§8.22–8.24].
  (For $p_0\ge$ the genus, $\prod E(z/a_n,p_0)$ differs from the genus-$p$ product by $\exp$ of a polynomial of degree $\le p_0$.)
- [PL] (Phragmén–Lindelöf in a sector; Titchmarsh §5.61.) If $f$ is holomorphic in $\{|\arg z|<\pi/(2\alpha)\}$, continuous on its closure, $|f|\le M$ on the two boundary rays and
  $f(z)=O(\exp(|z|^{\beta'}))$ there with $\beta'<\alpha$, then $|f|\le M$ in the sector.

**Lemma 4.1 (Schatten bounds)** [proved]. $\nu_k\ge k/4$ for all $k\ge1$. On $\mathcal V$ (inner product $a$), $K_2=EE^*$ with $E:=A^{-1}|_{L^2}:L^2\to\mathcal V$, $E^*=\iota$, $s_k(E)=\nu_k^{-1/2}\le2k^{-1/2}$;
$K_2\ge0$ is self-adjoint with $s_k(K_2^{1/2})=\nu_k^{-1/2}$; $K_1=-2\beta EJ$ with $\|J\|_{\mathcal V\to L^2}\le m_X$. Hence for every $q>2$: $\|K_2^{1/2}\|_q^q\le2^q\zeta(q/2)$, $\|K_1\|_q\le2|\beta|m_X\|E\|_q$,
and $\mathbb K:=\begin{pmatrix}K_1&K_2^{1/2}\\K_2^{1/2}&0\end{pmatrix}\in\mathcal S_q(\mathcal V\oplus\mathcal V)$.
*Proof.* $a(\phi,\phi)\ge\|\nabla\phi\|^2+\frac14\|\phi\|^2$ and $\mathcal V\subset H^1(S^2)$ (zero extension), so by min-max $\nu_k\ge\lambda_k(S^2)+\frac14$, where $\lambda_k(S^2)=l(l+1)$ for $l^2<k\le(l+1)^2$
(spherical harmonics, $\lambda_1=0$). Then $l\ge\sqrt k-1$ and $\nu_k\ge(\sqrt k-1)\sqrt k+\frac14=(\sqrt k-\frac12)^2\ge k/4$. For $f,g\in L^2$: $a(Ef,Eg)=\langle f,Eg\rangle$ (definition of $A^{-1}$), so
$E^*E=A^{-1}_{L^2}$ (eigenvalues $\nu_k^{-1}$) and $\langle E^*\phi,f\rangle=a(\phi,Ef)=\langle\phi,f\rangle$, i.e. $E^*=\iota$; thus $K_2=A^{-1}\iota=EE^*$, whose nonzero eigenvalues are those of $E^*E$.
$K_1=-2\beta A^{-1}\tilde J=-2\beta EJ$, and $s_k(EJ)\le\|J\|s_k(E)$. Block operators: $\|\mathbb K\|_q\le\|K_1\|_q+2\|K_2^{1/2}\|_q$. ∎

**Lemma 4.2 (linearization)** [proved]. $\mu\notin\mathfrak S$ iff $I-\mu\mathbb K$ is invertible, and then $(I-K(\mu))^{-1}g=\pi_1(I-\mu\mathbb K)^{-1}(g,0)$, $L(\mu)^{-1}=-(I-K(\mu))^{-1}A^{-1}$.
*Proof.* $(I-\mu\mathbb K)(x,y)=(g_1,g_2)$ iff $y=g_2+\mu K_2^{1/2}x$ and $(I-\mu K_1-\mu^2K_2)x=g_1+\mu K_2^{1/2}g_2$. So invertibility of $I-K(\mu)$ gives that of $I-\mu\mathbb K$; conversely a kernel
vector $x$ of $I-K(\mu)$ gives the kernel vector $(x,\mu K_2^{1/2}x)$, and $I-K(\mu)$ is Fredholm of index $0$. ∎

**Lemma 4.3 (order bounds)** [proved]. Let $2<q\le3$, $\Gamma=9$, $\delta(\mu):=\det_3(I-\mu\mathbb K)$. Then $|\delta(\mu)|\le\exp(\Gamma|\mu|^q\|\mathbb K\|_q^q)$, $\delta(0)=1$, the zeros of $\delta$ are $\mathfrak S$, and
for $x,y\in\mathcal V\oplus\mathcal V$ the function $\mu\mapsto\delta(\mu)\langle(I-\mu\mathbb K)^{-1}x,y\rangle$ extends to an entire function $\mathcal D_{x,y}$ with
$$|\mathcal D_{x,y}(\mu)|\le\|x\|\|y\|\Big[\exp\big(\Gamma(|\mu|\|\mathbb K\|_q+1)^q+|\mu|\|\mathbb K\|+\tfrac32\big)+\exp(\Gamma|\mu|^q\|\mathbb K\|_q^q)\Big].$$
*Proof.* *Scalar inequality:* $\log|(1+z)e^{-z+z^2/2}|\le9|z|^q$ for $z\in\C$, $2\le q\le3$. For $|z|\le\frac12$ the left side is $\operatorname{Re}\sum_{k\ge3}(-1)^{k+1}z^k/k\le\frac{|z|^3}{3(1-|z|)}\le\frac23|z|^3\le\frac23|z|^q$.
For $|z|\ge\frac12$ it is $\le\log(1+|z|)+|z|+\frac12|z|^2\le2|z|+\frac12|z|^2\le(2^q+2^{q-3})|z|^q\le9|z|^q$. With the product formula and [Weyl], $|\det_3(I+B)|\le\exp(9\|B\|_q^q)$ for $B\in\mathcal S_q$.
*Rank one:* for $B\in\mathcal S_3$ with $I+B$ invertible and $R=x\otimes y^*$ ($Rz=\langle z,y\rangle x$),
$$\det_3(I+B+R)=\det_3(I+B)\big(1+\langle(I+B)^{-1}x,y\rangle\big)\exp\big(-\langle x,y\rangle+\langle Bx,y\rangle+\tfrac12\langle x,y\rangle^2\big).$$
For finite-rank $B$ this follows from the trace-class formulas, with $\operatorname{Tr}R=\langle x,y\rangle$, $\operatorname{Tr}(BR)=\operatorname{Tr}(RB)=\langle Bx,y\rangle$, $\operatorname{Tr}R^2=\langle x,y\rangle^2$; for general $B$ approximate in $\mathcal S_3$
by finite-rank $B_n$ ($(I+B_n)^{-1}\to(I+B)^{-1}$ in norm). With $B=-\mu\mathbb K$:
$\mathcal D_{x,y}(\mu):=\det_3(I-\mu\mathbb K+x\otimes y^*)\exp(\langle x,y\rangle+\mu\langle\mathbb Kx,y\rangle-\frac12\langle x,y\rangle^2)-\delta(\mu)$ is entire and equals $\delta\langle(I-\mu\mathbb K)^{-1}x,y\rangle$ off $\mathfrak S$.
For $\|x\|=\|y\|=1$, $\|{-\mu\mathbb K}+x\otimes y^*\|_q\le|\mu|\|\mathbb K\|_q+1$ gives the bound; sesquilinearity gives the general case. ∎

**Lemma 4.4 (quotients)** [proved, from Hadamard–Borel]. If $f,g$ are entire of order $\le\rho$, $g\not\equiv0$, and $f/g$ is entire, then $f/g$ has order $\le\rho$.
*Proof.* Dividing $f$ and $g$ by $z^{m}$, $m$ = order of the zero of $g$ at $0$, we may assume $g(0)\neq0$. Let $(a_n)$, $(b_n)$ be the nonzero zeros of $g$ and $f$, with
multiplicity; $(a_n)\subset(b_n)$ as multisets, since $f/g$ is entire. Both have convergence exponent $\le\rho$ [Titchmarsh 8.22], so $\sum|a_n|^{-(p_0+1)},\sum|b_n|^{-(p_0+1)}<\infty$ for $p_0:=\lfloor\rho\rfloor$.
By Hadamard [Titchmarsh 8.24], $g=e^{P}\prod_nE(z/a_n,p_0)$ and $f=z^ke^{Q}\prod_nE(z/b_n,p_0)$ with polynomials of degree $\le\rho$ (Hadamard's theorem uses the genus $p\le p_0$;
replacing $p$ by $p_0$ changes the exponent by the polynomial $\sum_n\sum_{p<j\le p_0}(z/a_n)^j/j$). All products converge absolutely, so $f/g=z^ke^{Q-P}\Pi_c$, $\Pi_c:=\prod_nE(z/c_n,p_0)$,
$(c_n)=(b_n)\setminus(a_n)$. Finally $\Pi_c$ has order $\le\rho$. Indeed $\log E(u,p_0)=-\sum_{j>p_0}u^j/j$ gives $\log|E(u,p_0)|\le2|u|^{p_0+1}$ for $|u|\le\frac12$, and
$\log|E(u,p_0)|\le\log(1+|u|)+\sum_{j\le p_0}|u|^j/j$ for $|u|\ge\frac12$; hence $\log|E(u,p_0)|\le C_\lambda|u|^\lambda$ for all $u$, for every $\lambda\in[p_0,p_0+1]$, $\lambda>0$. Let $\rho_c\le\rho$ be the
convergence exponent of $(c_n)$, $\varepsilon>0$ small, $\lambda:=\max(p_0,\rho_c+\varepsilon)\le p_0+1$. Then $\sum_n|c_n|^{-\lambda}<\infty$ (as $\lambda>\rho_c$) and
$\log|\Pi_c(z)|\le C_\lambda|z|^\lambda\sum_n|c_n|^{-\lambda}$, so $\Pi_c$ has order $\le\max(p_0,\rho_c)\le\rho$. Products of entire functions of order $\le\rho$ have order $\le\rho$. ∎

*Proof of Theorem U.* Suppose $\mathcal P=\varnothing$. By Theorem D(ii), $e^{-\sigma t}W\in L^2(\R;\mathcal V)$ for every $\sigma$, so the Laplace integral $\widehat W(\mu)$ converges absolutely for all $\mu$ and is
entire (the bound of §1 on $\int e^{-2\sigma t}\|W\|^2_{H^1}$ for $t\in[-1,0]$ is trivial); by analytic continuation of Lemma 3.1, $L(\mu)\widehat W(\mu)=\widehat F(\mu)$ for all $\mu$. Fix
$\varphi\in L^2$ and put $G_\varphi(\mu):=\langle\widehat W(\mu),\varphi\rangle$ (entire).
*Step 1 (outside the spectral sector).* Fix $\theta_0\in(\theta_*,\pi/4)$, $s_0=\sin(\theta_0-\theta_*)$. For $\mu\in\Gamma_{\theta_0}$ with $\operatorname{Re}\mu\ge0$, Theorem S(c) and $\|\widehat F(\mu)\|\le e^{\operatorname{Re}\mu}\|F\|_{L^1}$
($\|F\|_{L^1}:=\int_{-1}^0\|F(t)\|dt$) give $|G_\varphi(\mu)|\le\frac{e^{\operatorname{Re}\mu}\|F\|_{L^1}\|\varphi\|}{s_0^2\max(|\mu|,\gamma_1)^2}$.
*Step 2 (order).* Off $\mathfrak S$, by Lemma 4.2 and $\langle\phi,\varphi\rangle=a(\phi,A^{-1}\varphi)$ for $\phi\in\mathcal V$:
$G_\varphi(\mu)=-\langle(I-\mu\mathbb K)^{-1}(A^{-1}\widehat F(\mu),0),(A^{-1}\varphi,0)\rangle_{\mathcal V\oplus\mathcal V}$, so
$\delta(\mu)G_\varphi(\mu)=-\int_{-1}^0e^{-\mu t}\mathcal D_{x_t,y}(\mu)\,dt$, $x_t:=(A^{-1}F(t),0)$, $y:=(A^{-1}\varphi,0)$. By Lemma 4.3 the right side is entire and $O(\exp(C(1+|\mu|)^q))$; $\delta$ is
entire of order $\le q$; and $G_\varphi=(\delta G_\varphi)/\delta$ is entire. By Lemma 4.4, $G_\varphi$ has order $\le q$, for every $q\in(2,3]$; hence order $\le2$.
*Step 3 (PL).* $f(\mu):=(1+\mu)^2e^{-\mu}G_\varphi(\mu)$ is entire of order $\le2$. Since $(1+|\mu|)/\max(|\mu|,\gamma_1)\le1+\gamma_1^{-1}$, Step 1 gives
$|f(\mu)|\le M_\varphi:=s_0^{-2}(1+\gamma_1^{-1})^2\|F\|_{L^1}\|\varphi\|$ for $\mu\in\Gamma_{\theta_0}$, $\operatorname{Re}\mu\ge0$, in particular on the rays $\arg\mu=\pm\theta_0$. The sector $\{|\arg\mu|<\theta_0\}$ has
opening $\pi/\alpha$ with $\alpha=\pi/(2\theta_0)>2$, and $f=O(\exp(|\mu|^{\beta'}))$ for every $\beta'>2$; [PL] with $\beta'\in(2,\alpha)$ gives $|f|\le M_\varphi$ in the sector. Hence
$|G_\varphi(\mu)|\le M_\varphi e^{\operatorname{Re}\mu}|1+\mu|^{-2}$ on the whole half-plane $\operatorname{Re}\mu\ge0$.
*Step 4 (Paley–Wiener).* Let $g(t):=\langle W(t),\varphi\rangle$ ($=0$ for $t\ge0$). For $\sigma>0$, $\tau\mapsto G_\varphi(\sigma+i\tau)$ is the Fourier transform of $e^{-\sigma t}g\in L^1\cap L^2(\R)$, so by Plancherel
$\int|g|^2e^{-2\sigma t}dt=\frac1{2\pi}\int|G_\varphi(\sigma+i\tau)|^2d\tau\le\frac{M_\varphi^2e^{2\sigma}}{2\pi}\int\frac{d\tau}{((1+\sigma)^2+\tau^2)^2}\le M_\varphi^2e^{2\sigma}$. For $\varepsilon>0$,
$\int_{-\infty}^{-1-\varepsilon}|g|^2\le e^{-2\sigma(1+\varepsilon)}\int|g|^2e^{-2\sigma t}\le M_\varphi^2e^{-2\sigma\varepsilon}\to0$ ($\sigma\to\infty$). So $g=0$ a.e. on $(-\infty,-1)$. Letting $\varphi$ run through a countable dense set,
$w=W=0$ a.e. on $(-\infty,-1)\times\Sigma$, i.e. $h=0$ on $T\cap B(0,e^{-1})$, hence on the connected set $T\cap B(0,R)$ (Lemma 1.1(a,b)): contradiction. ∎

**Corollary U.1** [proved]. Let $\psi\in C^2(\R/2\pi\Z)$, $\beta\in\R$, $T=\{y_3>|y'|\psi(\theta-\beta\log|y'|)\}$, and assume $|\beta|m_X<1$ (e.g. $|\beta|<1$). Let $\Omega$, $B=B(0,R)$, $h$ be as in Prop. D.
Then $S(h)<\infty$.
*Proof.* Theorem U (with Theorem D(i)) gives $\limsup_{r\to0}N_h(0,r)<\infty$ (doubling indices at $0$ are computed in $\Omega\cap B(0,2r)=T\cap B(0,2r)$ for $r<R/2$). Prop. D gives $S(h)<\infty$. ∎

### 4.1 Gauge freedom: Theorem U′

The sector of Theorem S comes from slicing $T$ by the spheres $\{|y|=r\}$, i.e. the half-cylinder by the level sets of $t$. Any spiral-invariant slicing gives the same
spectrum but a different numerical range. For real $g\in W^{1,\infty}(\Sigma)$ put $\rho_g(\Phi(t,\omega)):=e^{t+g(\omega)}$. Then $\rho_g\circ\Lambda_s=s\rho_g$ (a *spiral-homogeneous gauge*) and $\rho_0=|y|$.
Let $Y(y):=y+\beta X(y)=\frac{d}{ds}\Lambda_sy|_{s=1}$ be the spiral field, and
$$\theta_g:=\operatorname*{ess\,sup}_{y\in T}\angle\big(\nabla\rho_g(y),Y(y)\big)\in[0,\tfrac\pi2).$$
For $g=0$ this is $\theta_*$ (§0). Write $\tau_g:=\tan\angle(\nabla\rho_g,Y)$, a function of $\omega$ only.

**Lemma 4.5 (gauged pencil)** [proved]. Let $g\in W^{1,\infty}(\Sigma;\R)$, $a:=1-\beta X\cdot\nabla g$, $\mathfrak a:=a^2+|\nabla g|^2$, $V:=a\beta X-\nabla g$, and for $\phi,\chi\in\mathcal V$
$$\ell^g_\mu(\phi,\chi):=\ell_\mu\big(e^{\mu g}\phi,\,e^{-\bar\mu g}\chi\big).$$
(a) $\ell^g_\mu(\phi,\chi)=\mu^2\int_\Sigma\mathfrak a\,\phi\bar\chi-\mu\int_\Sigma\big[(V\cdot\nabla\phi)\bar\chi-\phi\,(V\cdot\nabla\bar\chi)\big]-c(\phi,\chi)$, where $c(\phi,\chi):=\langle\nabla\phi,\nabla\chi\rangle+\beta^2\langle J\phi,J\chi\rangle+\frac14\langle\phi,\chi\rangle$.
(b) The operator $L^g(\mu):\mathcal V\to\mathcal V^*$ of $\ell^g_\mu$ is invertible iff $L(\mu)$ is, and then $L(\mu)^{-1}f=e^{\mu g}L^g(\mu)^{-1}(e^{-\mu g}f)$ for $f\in L^2$. Hence
$\|L(\mu)^{-1}\|_{L^2\to L^2}\le e^{2\|g\|_\infty|\operatorname{Re}\mu|}\|L^g(\mu)^{-1}\|_{L^2\to L^2}$.
(c) Pointwise on $\Sigma$: $1+\tau_g^2=(1+\beta^2|X|^2)\,\mathfrak a$, and $|V\cdot\xi|^2\le\frac{\tau_g^2}{1+\tau_g^2}\,\mathfrak a\,\big(|\xi|^2+\beta^2(X\cdot\xi)^2\big)$ for $\xi\in T_\omega S^2$. In particular $\mathfrak a\ge(1+\beta^2)^{-1}$.
(d) Let $\phi\in\mathcal V$, $\|\phi\|=1$, $\mathcal A:=\int\mathfrak a|\phi|^2$, $\mathcal K:=\operatorname{Im}\int\bar\phi\,V\cdot\nabla\phi$, $\mathcal C:=c(\phi,\phi)$. Then $|\mathcal K|\le\sin\theta_g\sqrt{\mathcal A\mathcal C}$ and
$\ell^g_\mu(\phi,\phi)=\mathcal A(\mu-z_+)(\mu-z_-)$ with $z_\pm=(i\mathcal K\pm\sqrt{\mathcal A\mathcal C-\mathcal K^2})/\mathcal A$; so $|\operatorname{Im}z_\pm|\le\tan\theta_g\,|\operatorname{Re}z_\pm|$ and $|z_\pm|^2=\mathcal C/\mathcal A$.
(e) If $\theta_g<\theta_0\le\pi/2$, $s_0:=\sin(\theta_0-\theta_g)$ and $\mu\in\Gamma_{\theta_0}$, then $L^g(\mu)$ is invertible and $\|L^g(\mu)^{-1}f\|\le\frac{2(1+\beta^2)\|f\|}{s_0^2(|\mu|^2+1/4)}$.

*Proof.* (a) Put $\Phi:=e^{\mu g}\phi$, $\Xi:=e^{-\bar\mu g}\chi$; both lie in $\mathcal V$ since $g\in W^{1,\infty}$. Then $(\mu-\beta J)\Phi=e^{\mu g}(\mu a\phi-\beta J\phi)$, $(\bar\mu+\beta J)\Xi=e^{-\bar\mu g}(\bar\mu a\chi+\beta J\chi)$,
$\nabla\Phi=e^{\mu g}(\nabla\phi+\mu\phi\nabla g)$ and $\nabla\Xi=e^{-\bar\mu g}(\nabla\chi-\bar\mu\chi\nabla g)$. In every product the exponentials cancel ($e^{\mu g}\,\overline{e^{-\bar\mu g}}=1$). Expanding
$\langle(\mu-\beta J)\Phi,(\bar\mu+\beta J)\Xi\rangle-\langle\nabla\Phi,\nabla\Xi\rangle-\frac14\langle\Phi,\Xi\rangle$, the $\mu^2$-terms are $\int(a^2+|\nabla g|^2)\phi\bar\chi$, the $\mu^0$-terms are $-c(\phi,\chi)$, and the $\mu$-terms are
$\mu\int[\beta a(\phi J\bar\chi-\bar\chi J\phi)+\bar\chi\nabla g\cdot\nabla\phi-\phi\nabla g\cdot\nabla\bar\chi]=-\mu\int[(V\cdot\nabla\phi)\bar\chi-\phi V\cdot\nabla\bar\chi]$.
(b) Multiplications by $e^{\pm\mu g}$, $e^{\pm\bar\mu g}$ are isomorphisms of $\mathcal V$. If $\phi=L^g(\mu)^{-1}(e^{-\mu g}f)$, then $\ell_\mu(e^{\mu g}\phi,e^{-\bar\mu g}\chi)=\langle e^{-\mu g}f,\chi\rangle=\langle f,e^{-\bar\mu g}\chi\rangle$ for all $\chi$, so
$L(\mu)(e^{\mu g}\phi)=f$; the converse is the same computation. The bound follows from $|e^{\pm\mu g}|\le e^{\|g\|_\infty|\operatorname{Re}\mu|}$.
(c) By Lemma 1.1, $|dy|^2=e^{2t}\hat g$ with $\hat g=dt^2+|d\omega+\beta X\,dt|^2$, so $(dt,\ d\omega+\beta X\,dt)$ is a $\hat g$-orthonormal coframe, with dual frame $(\partial_t-\beta X,\ \partial_\omega)$.
Since $\Phi(t+\tau,\omega)=\Lambda_{e^\tau}\Phi(t,\omega)$, the field $Y$ corresponds to $\partial_t=(\partial_t-\beta X)+\beta X$, so $|\partial_t|^2_{\hat g}=1+\beta^2|X|^2$. Also
$d(t+g)=a\,dt+\nabla g\cdot(d\omega+\beta X\,dt)$, so $|d(t+g)|^2_{\hat g}=\mathfrak a$, and $d(t+g)(\partial_t)=1$. Angles are conformally invariant, hence
$\cos\angle(\nabla\rho_g,Y)=\big(\mathfrak a(1+\beta^2|X|^2)\big)^{-1/2}$, which is the identity. For the inequality take an orthonormal frame with $X=xe_1$ and put $u:=\beta x$, $p:=\nabla g=(p_1,p_2)$.
Then $a=1-up_1$, $V=(u-(1+u^2)p_1,\,-p_2)$, and by Cauchy–Schwarz $\sup_\xi|V\cdot\xi|^2/((1+u^2)\xi_1^2+\xi_2^2)=(u-(1+u^2)p_1)^2/(1+u^2)+p_2^2$. The identity
$(1+u^2)(a^2+p_1^2)=1+(u-(1+u^2)p_1)^2$ shows that this equals $\mathfrak a-\frac1{1+u^2}=\mathfrak a\,\frac{\tau_g^2}{1+\tau_g^2}$.
(d) By (a) the $\mu$-coefficient of $\ell^g_\mu(\phi,\phi)$ is $-2i\mathcal K$, so $\ell^g_\mu(\phi,\phi)=\mathcal A\mu^2-2i\mathcal K\mu-\mathcal C$. By (c) and Cauchy–Schwarz,
$|\mathcal K|\le\int|\phi||V\cdot\nabla\phi|\le\mathcal A^{1/2}\big(\int|V\cdot\nabla\phi|^2/\mathfrak a\big)^{1/2}\le\mathcal A^{1/2}\sin\theta_g\,(\|\nabla\phi\|^2+\beta^2\|J\phi\|^2)^{1/2}\le\sin\theta_g\sqrt{\mathcal A\mathcal C}$
($\tau^2/(1+\tau^2)\le\sin^2\theta_g$). So $\mathcal A\mathcal C-\mathcal K^2\ge\cos^2\theta_g\,\mathcal A\mathcal C>0$, and $|\operatorname{Im}z_\pm|/|\operatorname{Re}z_\pm|=|\mathcal K|/\sqrt{\mathcal A\mathcal C-\mathcal K^2}\le\tan\theta_g$; finally $z_-=-\bar z_+$ and
$z_+z_-=-\mathcal C/\mathcal A$.
(e) As in Theorem S(c), $|\ell^g_\mu(\phi,\phi)|=\mathcal A|\mu-z_+||\mu-z_-|\ge s_0^2\mathcal A\max(|\mu|,|z_\pm|)^2\ge\frac{s_0^2}2(\mathcal A|\mu|^2+\mathcal C)\ge\frac{s_0^2}{2(1+\beta^2)}(|\mu|^2\|\phi\|^2+\|\nabla\phi\|^2+\frac14\|\phi\|^2)$.
The Toeplitz–Hausdorff/Lax–Milgram argument of Theorem S(c) gives invertibility, and testing with $\phi=L^g(\mu)^{-1}f$ gives the bound. ∎

**Theorem U′ (gauge-improved unique continuation)** [proved]. (1) For every real $g\in W^{1,\infty}(\Sigma)$: $\mathfrak S\subset\{|\operatorname{Im}\mu|\le\tan\theta_g\,|\operatorname{Re}\mu|\}$.
(2) If $\theta_g<\pi/4$ for some $g$, then under (SH) case (ii) of Theorem D is impossible, so $\limsup_{r\to0}N_h(0,r)<\infty$. Explicitly,
$$\tan^2\theta_g=\operatorname*{ess\,sup}_\Sigma\Big[(1+\beta^2|X|^2)\big((1-\beta X\cdot\nabla g)^2+|\nabla g|^2\big)-1\Big],$$
and $g=0$ gives Theorem U.
*Proof.* (1) If $L(\mu)\phi=0$, $\phi\ne0$, then $L^g(\mu)(e^{-\mu g}\phi)=0$ by Lemma 4.5(b), so $\mu\in\{z_\pm\}$ for the normalized $e^{-\mu g}\phi$, and Lemma 4.5(d) applies.
(2) Adding a constant to $g$ changes nothing, so assume $\|g\|_\infty=\frac12\operatorname{osc}g$. Repeat the proof of Theorem U with $\theta_0\in(\theta_g,\pi/4)$. Step 2 is unchanged (it uses only
Lemmas 4.1–4.4 for $L$ itself). In Step 1, Lemma 4.5(b,e) gives $|G_\varphi(\mu)|\le e^{(1+2\|g\|_\infty)\operatorname{Re}\mu}\,\frac{2(1+\beta^2)\|F\|_{L^1}\|\varphi\|}{s_0^2(|\mu|^2+1/4)}$ for $\mu\in\Gamma_{\theta_0}$, $\operatorname{Re}\mu\ge0$.
In Step 3 use $f(\mu):=(1+\mu)^2e^{-(1+2\|g\|_\infty)\mu}G_\varphi(\mu)$, which is bounded on $\Gamma_{\theta_0}\cap\{\operatorname{Re}\mu\ge0\}$ because $(1+|\mu|)^2\le8(|\mu|^2+\frac14)$; PL gives
$|G_\varphi(\mu)|\le M'e^{(1+2\|g\|_\infty)\operatorname{Re}\mu}|1+\mu|^{-2}$ on $\operatorname{Re}\mu\ge0$. Step 4 then gives $\langle W(t),\varphi\rangle=0$ for a.e. $t<-1-2\|g\|_\infty$, so $h=0$ on
$T\cap B(0,e^{-1-2\|g\|_\infty})$: a contradiction. ∎

**Proposition 4.6 (rotation orbits limit the gauge)** [proved]. If $\Sigma$ contains an orbit $C=\{R_\alpha\omega_0:\alpha\in\R\}$ with $|X(\omega_0)|=x>0$, then $\tan\theta_g\ge|\beta|x$ for every
real $g\in W^{1,\infty}(\Sigma)$. For the log-spiral cones of Prop. D the orbits in $\Sigma$ are the circles $\{\cot\vartheta>\max\psi\}$, so
$$\inf_g\tan\theta_g\ \ge\ |\beta|\big(1+((\max\psi)_+)^2\big)^{-1/2},\qquad\text{while}\qquad\tan\theta_*=|\beta|\big(1+((\min\psi)_+)^2\big)^{-1/2}\quad(g=0).$$
*Proof.* In the frame of the proof of Lemma 4.5(c), $\tau_g^2=(u-(1+u^2)p_1)^2+(1+u^2)p_2^2\ge(1+u^2)^2\big(\frac u{1+u^2}-p_1\big)^2$ (this is the identity $1+\tau_g^2=(1+u^2)\mathfrak a$ rewritten).
Use polar coordinates $(\vartheta,\varphi)$ near $C=\{\vartheta=\vartheta_0\}$ ($\sin\vartheta_0=x$); as $\Sigma$ is open, it contains the circles $C_{\vartheta}$ for $|\vartheta-\vartheta_0|<\delta$. By Fubini, for a.e. such $\vartheta$
the restriction of $g$ to $C_\vartheta$ is Lipschitz with $\partial_\varphi g=\sin\vartheta\,p_1$ a.e., so $\int_0^{2\pi}p_1\,d\varphi=0$. Hence the mean over $C_\vartheta$ of $\frac u{1+u^2}-p_1$ is $\frac u{1+u^2}$ ($u=\beta\sin\vartheta$),
so $|\frac u{1+u^2}-p_1|\ge\frac{|u|}{1+u^2}$ on a subset of $C_\vartheta$ of positive length, where $\tau_g\ge|u|$. This holds on a set of positive area, so $\tan\theta_g\ge|\beta|\sin\vartheta$ for
$\vartheta$ arbitrarily close to $\vartheta_0$. For the cones: $\{\vartheta=c\}\subset\Sigma$ iff $\cot c>\psi(\theta-\beta\log\sin c)$ for all $\theta$, i.e. iff $\cot c>\max\psi$. ∎

**Proposition 4.7 (strict improvement over $g=0$)** [proved]. Let $\beta\ne0$, $m_X>0$, and let $K\supseteq\overline\Sigma$ be compact with $\max_K|X|=m_X$. If $Z:=\{\omega\in K:|X(\omega)|=m_X\}$
contains no full rotation orbit, there is $g\in C^\infty(S^2)$ with $\max_K\tau_g<|\beta|m_X$; in particular $\theta_g<\theta_*$. For the log-spiral cones of Prop. D take
$K=K_\beta:=\{\omega:\cot\vartheta\ge\psi(\varphi-\beta\log\sin\vartheta)\}$ (closed, north pole included). Since $\cot\vartheta\ge\min\psi$ on $K_\beta$, $\max_{K_\beta}|X|=m_X$. The hypothesis then
holds iff $(\min\psi)_+<(\max\psi)_+$. If $(\min\psi)_+=(\max\psi)_+$, then $g=0$ is optimal by Prop. 4.6.
*Proof.* The set $\{|X|=m_X\}$ is one or two circles $\{\vartheta=\vartheta_i\}$. Each $Z\cap\{\vartheta=\vartheta_i\}$ is a compact proper subset of its circle, so it lies in an open arc $I_i\ne$ circle. For
small $r$ the sets $U_i:=\{|\vartheta-\vartheta_i|<r,\ \varphi\in I_i\}$ are disjoint and avoid the poles, and on $U:=\bigcup U_i$ the azimuth has a smooth branch $\varphi_U$. Take $\chi\in C^\infty_c(U)$,
$0\le\chi\le1$, $\chi=1$ on a neighbourhood $U'$ of $Z$, and $g:=\varepsilon\chi\varphi_U$ with $\operatorname{sign}\varepsilon=\operatorname{sign}\beta$. Put $x_0:=\min_{\overline U}|X|>0$ and $C_1:=\max|\nabla(\chi\varphi_U)|$,
and choose $\delta>0$ with $|X|\le m_X-\delta$ on the compact set $K\setminus U'$. In the frame of Lemma 4.5(c), $\tau_g^2=(1+u^2)\big((1-up_1)^2+|p|^2\big)-1$ with $u=\beta|X|$, $p=\nabla g$.
On $U'$, $p=\varepsilon X/|X|^2$, so $p_1=\varepsilon/|X|$, $p_2=0$ and
$\tau_g^2=\big(u-(1+u^2)\varepsilon/|X|\big)^2=u^2-2(1+u^2)\beta\varepsilon+(1+u^2)^2\varepsilon^2/|X|^2\le\beta^2m_X^2-2|\beta\varepsilon|+(1+\beta^2)^2\varepsilon^2/x_0^2$ on $U'\cap K$.
On $K\setminus U'$, $|p|\le C_1|\varepsilon|$, so $\tau_g^2\le u^2+(1+u^2)(2|u||p|+(1+u^2)|p|^2)\le\beta^2(m_X-\delta)^2+(1+\beta^2)\big(2|\beta|C_1|\varepsilon|+(1+\beta^2)C_1^2\varepsilon^2\big)$.
Both bounds are $<\beta^2m_X^2$ once $0<|\varepsilon|<\min\{2|\beta|x_0^2(1+\beta^2)^{-2},\varepsilon_1\}$, where $\varepsilon_1>0$ is small enough for the second bound. For the cones: if $\min\psi>0$, then on $K_\beta$
$\vartheta\le\vartheta_1:=\operatorname{arccot}\min\psi<\frac\pi2$ and $Z=\{\vartheta=\vartheta_1,\ \psi(\varphi-\beta\log\sin\vartheta_1)=\min\psi\}$, the whole circle iff $\psi$ is constant. If $\min\psi\le0$, then
$m_X=1$ and $Z=\{\vartheta=\frac\pi2,\ \psi(\varphi)\le0\}$, the whole circle iff $\max\psi\le0$. ∎

**Corollary 4.8 (beyond the threshold of Theorem U)** [proved]. Let $\psi\in C^2(\R/2\pi\Z)$ with $(\min\psi)_+<(\max\psi)_+$, $\beta_0:=(1+((\min\psi)_+)^2)^{1/2}$ (the threshold of Cor. U.1) and
$T_\beta=\{y_3>|y'|\psi(\theta-\beta\log|y'|)\}$. There is $\eta=\eta(\psi)>0$ such that for $|\beta|<\beta_0+\eta$ and $\Omega,B,h$ as in Prop. D, $\limsup_{r\to0}N_h(0,r)<\infty$ and $S(h)<\infty$.
*Proof.* For $|\beta|<\beta_0$ this is Cor. U.1. Fix a sign $\pm$ and let $g_\pm$ be the function of Prop. 4.7 for $\beta=\pm\beta_0$ and $K=K_{\pm\beta_0}$. Then $|\beta|m_X=1$, so $\max_{K_{\pm\beta_0}}\tau_{g_\pm,\pm\beta_0}<1$.
The set $\mathcal K:=\{(\omega,\beta):\omega\in K_\beta\}$ is closed in $S^2\times\R$: $\cot\vartheta-\psi(\varphi-\beta\log\sin\vartheta)$ is continuous off the poles and tends to $+\infty$ at the north pole, $-\infty$ at the south pole.
Also $(\omega,\beta)\mapsto\tau_{g_\pm,\beta}(\omega)^2=(1+\beta^2|X|^2)\big((1-\beta X\cdot\nabla g_\pm)^2+|\nabla g_\pm|^2\big)-1$ is continuous. Suppose $(\omega_n,\beta_n)\in\mathcal K$, $\beta_n\to\pm\beta_0$ and
$\tau_{g_\pm,\beta_n}(\omega_n)\ge1$. By compactness of $S^2$ a limit point $(\omega,\pm\beta_0)$ lies in $\mathcal K$ and has $\tau_{g_\pm,\pm\beta_0}(\omega)\ge1$, a contradiction. So there is $\eta>0$ with
$\sup_{\Sigma_\beta}\tau_{g_\pm,\beta}\le\max_{K_\beta}\tau_{g_\pm,\beta}<1$, i.e. $\theta_{g_\pm}<\pi/4$, for $|\beta\mp\beta_0|\le\eta$. Theorem U′(2) gives $\limsup N_h(0,r)<\infty$, and Prop. D gives
$S(h)<\infty$ as in Cor. U.1. ∎

**Corollary 4.9 (explicit range for one profile)** [proved, computer-assisted: `code_C/certify_gauge.py`, output `code_C/output_certify.txt`]. Let $\psi=0.3+0.5\cos2x$. For every
$|\beta|\le1.15$ the conclusions of Cor. U.1 hold: $\limsup_{r\to0}N_h(0,r)<\infty$ and $S(h)<\infty$. Theorem U alone gives $|\beta|<1$ ($m_X=1$), and Prop. 4.6 limits the method to $|\beta|<1.2806$.
*Proof.* $|\beta|<1$ is Cor. U.1. Since $\psi$ is even, the reflection $y_2\mapsto-y_2$ maps $T_\beta$ onto $T_{-\beta}$, so it suffices to treat $\beta\in[0.99,1.15]$. This interval is covered by the four intervals
$I=[0.99,1.04],[1.04,1.08],[1.08,1.12],[1.12,1.15]$. For each $I$ the script does the following, in the stereographic chart of §6.
(a) *Mesh.* $P_I$ is the ring mesh of §6 for $\Sigma_{\beta_I}$ ($\beta_I$ the midpoint of $I$), scaled by $1.02$: 24 rings, 3456 triangles. All triangles are positively oriented, and the
boundary nodes, sorted by angle, form a polygon star-shaped about $0$ (all consecutive cross products are $>0$). So the triangles tile the closed polygon $P_I$.
(b) *Containment $\Sigma_\beta\subset P_I$ for all $\beta\in I$.* As $\beta\max|\psi'|\le1.15<2$, the function $\vartheta\mapsto\cot\vartheta-\psi(\varphi-\beta\log\sin\vartheta)$ is strictly decreasing: its derivative
is $-(1+c^2)+\beta\psi'c<0$ with $c=\cot\vartheta$. So $\Sigma_\beta$ is star-shaped about $0$ in the chart, and $\Sigma_\beta\subset P_I$ iff $F_\beta:=1-\rho^2-2\rho\,\psi(\theta-\beta\log\frac{2\rho}{1+\rho^2})\le0$ on
$\partial P_I$. The script samples $F_\beta$ on $\partial P_I$ with spacing $\le2\cdot10^{-5}$ and on $41$ values of $\beta$. The gaps are covered by $|\nabla_zF_\beta|\le2\rho+2\max|\psi|+2|\beta|\max|\psi'|+2\max|\psi'|$
(using $|\rho\,\partial_\rho\log\frac{2\rho}{1+\rho^2}|\le1$) and $|\partial_\beta F_\beta|\le2\rho\max|\psi'|\,|\log\frac{2\rho}{1+\rho^2}|$. The result is $F_\beta\le-1.3\cdot10^{-2}$ on $\partial P_I$.
(c) *Gauge.* A P1 function $g$ on $P_I$ is optimized at the right end of $I$ (§6). It is Lipschitz, so $g|_{\Sigma_\beta}\in W^{1,\infty}$.
(d) *Bound.* On each triangle $\nabla_zg$ is constant. Each triangle is split into $256$ sub-triangles. On the bounding box of each (padded by $10^{-12}$), the identity of Lemma 4.5(c) in its $q$-form (Remark (b) below; see the proof of Prop. 4.6), written in the chart,
$$\tau_g^2=(1+\beta^2x_2)\Big(\frac{(1+r^2)^2}4|q|^2+\beta^2(q\cdot X_e)^2\Big),\quad q=\nabla_zg-\beta fX_e,\ X_e=(-z_2,z_1),\ r^2=|z|^2,\ x_2=\frac{4r^2}{(1+r^2)^2},\ f=\frac4{(1+r^2)^2+4\beta^2r^2},$$
is bounded above by interval arithmetic, with $\beta$ ranging over subintervals of $I$ of length $\le0.01$. Every operation is rounded outward by a relative $10^{-12}$; double-precision errors are
below $10^{-15}$, and $\nabla_zg$ is enlarged by $\pm10^{-10}$. A randomized self-test compares the enclosure with point values ($2\cdot10^5$ per subinterval).
The certified bounds are $\sup_{P_I}\tau_g\le0.9035,\ 0.9377,\ 0.9717,\ 0.9972$ on the four intervals. Hence $\theta_g<\pi/4$ for every $\beta\in[0.99,1.15]$, and Theorem U′(2) and Prop. D conclude
as in Cor. U.1. ∎
The numerical threshold is $\approx1.18$ (§6). The certificate stops at $1.15$ because of the $2\%$ enlargement of the domain and the overestimate of the interval bound (about $0.015$); on
$[1.15,1.17]$ it gives $1.0141$.

*Remarks on the gauge.* (a) **Meaning.** $\theta_g<\pi/4$ asks for a spiral-invariant family of surfaces $\{\rho_g=r\}$ whose normals stay within $45°$ of the spiral field $Y$. The
level sets of $t+g$ cannot be orthogonal to $\partial_t$ (the plane field $\partial_t^{\perp}$ is not integrable), and along rotation orbits inside $\Sigma$ the circulation $\oint\partial_\varphi g=0$
quantifies this. (b) **Duality** [sketch]. $\inf_g\tan\theta_g$ is an $L^\infty$-distance of the non-closed form $\beta X^\flat/(1+\beta^2|X|^2)$ to exact forms, in the norm
$q\mapsto\sqrt{(1+\beta^2|X|^2)(|q|^2+\beta^2(X\cdot q)^2)}$ (Lemma 4.5(c) rewritten with $q:=dg-\beta X^\flat/(1+\beta^2|X|^2)$). By convex duality it equals a supremum of circulations over
closed curves in $\overline\Sigma$, normalized by a dual length; rotation orbits give exactly $|\beta|x$. (c) **Thin spiral horns** [sketch]. If $\Sigma$ lies in a geodesic disc of radius $\varepsilon$
(a spiral horn, not Lipschitz at $0$), the radial primitive $g$ of $\beta X^\flat/(1+\beta^2|X|^2)$ from the centre has $|q|\le|\beta|\varepsilon(1+O(\varepsilon))$, because the curl of that form is at most
$2|\beta|$. So $\tan\theta_g\le(1+\beta^2)|\beta|\varepsilon(1+O(\varepsilon))$, and Theorem U′ applies for every $\beta$ once $\varepsilon$ is small. The twist alone is not the obstruction; rotation orbits
inside $\Sigma$ are. (d) **When $g=0$ is optimal.** By Props. 4.6–4.7, for log-spiral cones with $\beta\ne0$, $g=0$ is optimal exactly when $(\min\psi)_+=(\max\psi)_+$. That happens for circular cones, and also
for every $\psi$ with $\max\psi\le0$: the whole equator then lies in $\overline\Sigma$ and is a rotation orbit of radius $m_X=1$. (e) **Optimized gauges** [numerical, §6]. For $\psi=0.3+0.5\cos2x$, optimized P1 gauges push the threshold for Theorem U′ from $|\beta|<1$ (Theorem U) to $|\beta|\approx1.18$.
That is below the limit $|\beta|<1.2806$ of Prop. 4.6. For $\psi=1+0.3\cos2x$ the threshold moves from $|\beta|<1.2207$ to $|\beta|\approx1.49$, against the limit $1.6401$.

*Remarks.* (1) **Where the angle enters.** Steps 2–3 need the order of the resolvent ($\le2$: the characteristic values of $\mathbb K$ have convergence exponent $\le2$, by Lemma 4.1 and Weyl)
to be smaller than $\pi/(2\theta_0)$, the PL exponent of a sector containing the spectrum. This is the Keldysh/Agranovich completeness mechanism: rays of minimal growth must cut the plane
into sectors of opening $<\pi/\text{order}$. The threshold $\pi/4$ is sharp *for this argument*: $e^{\mu^2}$ has order $2$ and is bounded on $\{\pi/4\le|\arg\mu|\le3\pi/4\}$, so order and
resolvent bounds outside $\mathcal S_*$ cannot exclude growth inside $\mathcal S_*$ once $\theta_*\ge\pi/4$. The sector $\mathcal S_*$ itself is sharp: for the circular cones $\{\vartheta<\vartheta_0\}$,
$\vartheta_0\le\pi/2$ (for which $m_X=\sin\vartheta_0$), the eigenvalues $i\beta m\pm\sqrt{\lambda_{m,1}+\frac14}$ satisfy $|\operatorname{Im}\mu|/|\operatorname{Re}\mu|\to|\beta|\sin\vartheta_0$ as $|m|\to\infty$, since
$\lambda_{m,1}=m^2/\sin^2\vartheta_0+o(m^2)$ (whispering-gallery modes). Circular cones are exact cones, so Theorem U is not needed there; this shows that the angle condition is a limitation of the method.
(2) **Other dimensions** [sketch]. In $\R^d$ with $\Lambda_s=s\exp(\log s\,\mathfrak a)$, $\mathfrak a\in\mathfrak{so}(d)$, the same proof works with $B=-\Delta_{S^{d-1}}+\frac{(d-2)^2}4$, $w=e^{(d-2)t/2}u$,
$J=$ the Killing field $\mathfrak a\omega$, and $\nu_k\gtrsim k^{2/(d-1)}$, so $\mathbb K\in\mathcal S_q$ for $q>d-1$. With $\det_{\lceil q\rceil}$, the angle condition becomes $\theta_*<\pi/(2(d-1))$. For $d=2$ it is always
satisfied, in agreement with the conformal method (paper Theorem C).
(3) The bound on $N_h(0,\cdot)$ in Theorem U is qualitative (it depends on $h$ through the expansion), as in the rest of the paper.

## 5. Exact spiral modes: the doubling index need not be monotone

**Lemma 5.1 (regularity of pencil eigenfunctions)** [proved]. Let $T$ be a log-spiral cone with $\psi\in C^2$. Then $\partial\Sigma$ is a $C^2$ curve, and every $\phi\in\mathcal V$ with
$L(\mu)\phi=0$ lies in $C^1(\overline\Sigma)$ and vanishes on $\partial\Sigma$.
*Proof.* $Y(y):=y+\beta X(y)=\frac{d}{ds}\Lambda_s y|_{s=1}$ is tangent to $\partial T\setminus\{0\}$ (a $C^2$ surface, since $g$ is $C^2$ off $0$). If the normal $n$ of $\partial T$ at some $\omega\in\partial T\cap S^2$ were
parallel to $\omega$, then $n\cdot Y(\omega)=n\cdot\omega\ne0$ (as $X(\omega)\perp\omega$), a contradiction. So $\partial T$ meets $S^2$ transversally and $\partial\Sigma=\partial T\cap S^2$ is a compact $C^2$ curve.
Since $\operatorname{div}X=0$, $J^2\phi=\operatorname{div}_{S^2}(X(X\cdot\nabla\phi))$, so $L(\mu)\phi=0$ reads $\operatorname{div}((I+\beta^2X\otimes X)\nabla\phi)=2\beta\mu J\phi-(\mu^2-\frac14)\phi$, a uniformly elliptic equation
with smooth real principal part acting diagonally on $(\operatorname{Re}\phi,\operatorname{Im}\phi)$. $L^p$ theory on $C^{1,1}$ (here $C^2$) domains [GT, Thm 9.15 and Lemma 9.17], applied to each component
in local charts with the right side in $L^2$, then $L^{p}$ for all $p<\infty$ by bootstrap and Sobolev embedding, gives $\phi\in W^{2,p}(\Sigma)$ for all $p<\infty$, hence $\phi\in C^{1}(\overline\Sigma)$; the trace is $0$. ∎

**Proposition P** [proved]. Let $T$ be a log-spiral cone with $\psi\in C^2$, $\mu=a+i\nu\in\mathfrak S$ with $a>0$ (so $a\ge\gamma_1>\frac12$), $L(\mu)\phi=0$, $\phi\neq0$, $c:=\int_\Sigma\phi^2\,d\sigma\in\C$ (no
conjugate). Define $h_\mu$ on $\overline T\setminus\{0\}$ by $h_\mu\circ\Phi(t,\omega)=e^{-t/2}\operatorname{Re}(e^{\mu t}\phi(\omega))$, and $h_\mu(0)=0$. Then $h_\mu\in C(\overline T)$ is harmonic in $T$, vanishes on $\partial T$, and
for all $s\in\R$
$$N_{h_\mu}(0,e^s)=(2+2a)\log2+\log\frac{A+\operatorname{Re}\big(Ce^{2i\nu(s+\log2)}\big)}{A+\operatorname{Re}\big(Ce^{2i\nu s}\big)},\qquad A:=\frac{\|\phi\|^2}{2+2a},\quad C:=\frac{c}{2+2\mu}.$$
This is a $\pi/|\nu|$-periodic function of $s$ (if $\nu\ne0$), and it is constant iff $\nu=0$, or $c=0$, or $\nu\log2\in\pi\Z$. If it is not constant, $N_{h_\mu}(0,\cdot)$ is not eventually monotone, and
$\limsup_{r\to0}N_{h_\mu}(0,r)/\liminf_{r\to0}N_{h_\mu}(0,r)>1$.
*Proof.* $e^{\mu t}\phi$ solves (1.1) with $F=0$ on $\R\times\Sigma$ (§2), hence so does its real part (real coefficients); reversing the computation of Lemma 1.2(b) ($\vartheta\mapsto\tilde\vartheta$ is a bijection of the test
functions), $h_\mu\in H^1_{loc}(T)$ is weakly harmonic, hence harmonic (Weyl's lemma). By Lemma 5.1, $h_\mu$ is continuous on $\overline T\setminus\{0\}$ and $0$ on $\partial T\setminus\{0\}$, and
$|h_\mu(y)|\le|y|^{a-1/2}\|\phi\|_\infty\to0$ as $y\to0$. By Lemma 1.1(c), $H_{h_\mu}(0,e^s)=\int_{-\infty}^se^{2t}\|\operatorname{Re}(e^{\mu t}\phi)\|^2dt$, and $(\operatorname{Re}z)^2=\frac12|z|^2+\frac12\operatorname{Re}(z^2)$ gives
$\|\operatorname{Re}(e^{\mu t}\phi)\|^2=\frac12e^{2at}\|\phi\|^2+\frac12\operatorname{Re}(ce^{2\mu t})$. Integrating, $H_{h_\mu}(0,e^s)=\frac12e^{(2+2a)s}\big(A+\operatorname{Re}(Ce^{2i\nu s})\big)$. Here $|C|\le\|\phi\|^2/|2+2\mu|<A$ if $\nu\neq0$,
so the bracket is positive; for $\nu=0$ it equals $A+\operatorname{Re}C=\|\operatorname{Re}\phi\|^2/(1+a)$, positive unless $\operatorname{Re}\phi=0$, in which case replace $\phi$ by $i\phi$.
With $Ce^{2i\nu s}=|C|e^{i\vartheta}$, $\vartheta=2\nu s+\arg C$, the logarithm is $\log\frac{A+|C|\cos(\vartheta+2\nu\log2)}{A+|C|\cos\vartheta}$; as $s$ runs over $\R$ (with $\nu\ne0$), $\vartheta$ runs over $\R$, and the
expression vanishes identically iff $|C|=0$ or $2\nu\log2\in2\pi\Z$. For $\nu=0$ the bracket does not depend on $s$. A non-constant continuous periodic function is not eventually monotone and has
$\max>\min>0$. ∎

So whenever the pencil has a non-real eigenvalue whose eigenfunction has $\int_\Sigma\phi^2\neq0$, the vertex of the spiral cone carries a harmonic function whose doubling index oscillates
periodically in $\log r$ forever. For circular cones $\phi=e^{im\varphi}P(\vartheta)$ and $c=0$, consistent with the monotonicity of Prop. 3.1. For non-circular twisted profiles
$c\ne0$ is the generic situation (perturbatively, $c\ne0$ at first order when $\psi$ has a nonzero Fourier coefficient of order $2m$); §6 confirms it numerically, with relative oscillation
amplitudes listed there [numerical]. **Consequence for methods** [proved, conditional on the existence of one such mode, which is [numerical]]: at spiral vertices there is no
almost-monotonicity statement of the form $N_h(0,r_1)\le(1+\varepsilon(r_2))N_h(0,r_2)$, $r_1<r_2$, $\varepsilon\to0$. In particular a spiral analogue of Theorem E (the one-sided Euler defect taken
with respect to the spiral field $Y=y+\beta X$, which vanishes identically on spiral cones) cannot give monotonicity; this is why §§2–4 use spectral rather than monotonicity arguments.

**A real eigenvalue with positive eigenfunction** [sketch, standard]. Let $u>0$ be harmonic in $T$, zero on $\partial T$, with pole at $\infty$ (the Martin kernel of $T$ at $\infty$, unique up to a factor
by the boundary Harnack principle and the Martin boundary theory of Lipschitz domains of Hunt–Wheeden; not re-verified here for unbounded $T$). Then $u\circ\Lambda_s$ has the same properties,
so $u\circ\Lambda_s=c(s)u$ with $c$ continuous and multiplicative, i.e. $c(s)=s^\alpha$. Then $u(\Phi(t,\omega))=e^{\alpha t}u(\omega)$ and $w=e^{(\alpha+1/2)t}u|_\Sigma$, so $\alpha+\frac12\in\mathfrak S$ is real,
with the positive eigenfunction $u|_\Sigma$. The numerics (§6)
show that the bottom of the spectrum is real and simple, and that non-real eigenvalues appear higher up.

## 6. Numerics [numerical]

Script `code_C/spiral_pencil_fem.py`, output `code_C/output_pencil.txt` (2 threads, nice 10; total run time about 10 s). Method: P1 finite elements for the weak form $\ell_\mu$ of §2
in the stereographic chart $z=\omega'/(1+\omega_3)$ (Dirichlet energy conformally invariant, area weight $4/(1+|z|^2)^2$, $J=(-z_2,z_1)\cdot\nabla_z$), on a ring mesh of the unit disc mapped radially
onto the chart image of $\Sigma$, with boundary nodes exactly on $\partial\Sigma$. The script checks that $\Sigma$ is star-shaped in the chart and that no mapped triangle is inverted. The quadratic
pencil is linearized and solved by shift-invert Arnoldi. Two meshes are compared in each case: 32 and 64 rings (2977 and 12097 interior dofs), and 24 and 48 rings (1657 and 6769 dofs)
for the validation. Every profile below is even in $x$, so
the spectra do not depend on the sign of $\beta$, by the reflection $y_2\mapsto-y_2$.

- **Validation (half-space, $\psi\equiv0$, $\beta=0.8$).** The exact spectrum is $\{i\beta m+l+\frac12:\ l-m\text{ odd}\}$. The first 10 eigenvalues have errors $6\cdot10^{-4}$ to $2\cdot10^{-2}$ at
  1657 dofs and $1.6\cdot10^{-4}$ to $5\cdot10^{-3}$ at 6769 dofs, i.e. $O(h^2)$. Also $\|G+G^T\|/\|G\|\le10^{-9}$, so the discrete $J$ is skew. For the $m=\pm3$ modes, $|\int\phi^2|/\|\phi\|^2$ is
  $6\cdot10^{-4}$ and then $1.5\cdot10^{-4}$, an artefact of the 6-fold mesh symmetry that vanishes under refinement; the exact value is $0$.
- **Theorem S holds in every case.** In every case $\operatorname{Re}\mu\ge\gamma_1$ and $|\operatorname{Im}\mu|\le|\beta|m_X\operatorname{Re}\mu$, and the identity $\mu=i\beta\kappa+\rho$ of Theorem S(a) holds to $10^{-11}$ (it is
  exact for Galerkin discretizations, so this checks the code, not the theorem). $m_X$ from the mesh agrees with $(1+((\min\psi)_+)^2)^{-1/2}$.
- **Bottom of the spectrum.** In all cases the lowest eigenvalue is real and simple, with a real eigenfunction ($|\int\phi^2|=\|\phi\|^2$), as §5 predicts.
- **P1: $\psi=0.3+0.5\cos2x$, $\beta=0.8$** ($m_X=1$, $\theta_*=38.7°$, Theorem U applies). $\gamma_1=2.0202$, $\mu_1=2.1080$ (real), and next a pair $\mu=3.4047\pm0.6412i$ with
  $|\int\phi^2|/\|\phi\|^2=0.615$. For its exact mode (Prop. P), $N_{h_\mu}(0,e^s)$ oscillates periodically between $5.459$ and $6.754$ (mean value $\approx(2+2a)\log2=6.106$), a relative
  oscillation of about $\pm11\%$. At the coarser mesh: $3.4081\pm0.6413i$, $0.6150$, $[5.463,6.759]$. Higher pairs oscillate by up to about $\pm15\%$ (e.g. $8.627\pm0.626i$: $N\in[11.32,15.37]$).
  **So non-monotone, forever-oscillating doubling at spiral vertices occurs** [numerical, converged to 3 digits]. Up to $|\mu|\approx18$ (40 eigenvalues near $10+6i$) the largest argument is
  $23.6°<\theta_*$.
- **P2: rotating tilt $\psi=0.5\cos x$, $\beta=0.8$** (the frozen cones of §8(b)). $\mu_1=1.5799$ (real), next $2.6253\pm0.7461i$ with $|\int\phi^2|/\|\phi\|^2=0.132$ and $N\in[4.897,5.155]$.
- **P5: pointed $\psi=1+0.3\cos2x$, $\beta=1.15>1$**, but $|\beta|m_X=0.942<1$ ($m_X=0.8192$). Theorem U applies. $\mu_1=3.1423$, next $5.0377\pm1.0726i$, $|\int\phi^2|/\|\phi\|^2=0.380$,
  $N\in[7.831,8.909]$.
- **P3: large twist $\psi=0.3+0.5\cos2x$, $\beta=2$** ($\theta_*=63.4°$, outside Theorem U). The spectrum contains a family
  $\mu_k\approx6.398+5.871i,\ 7.739+7.824i,\ 9.075+9.780i,\dots,19.777+25.452i$ with nearly constant increments $\approx1.33+1.96i$. So $\arg\mu_k$ increases through $45°$ (at $k=2$) to $52.2°$
  at the last computed member, and the increments point at about $55.8°$. **For $\beta=2$ the spectrum is not contained in the sector $|\arg\mu|<\pi/4$.** So the proof of Theorem U, which
  needs resolvent bounds on two rays enclosing the whole spectrum within an opening $<\pi/2$, cannot be applied to this example, whatever the constants. Any proof must use rays or arcs *between*
  eigenvalues (§7, item 1(a)).
- **Optimized gauges (Theorem U′).** Script `code_C/gauge_sector.py`, output `code_C/output_gauge.txt`; dense re-check `code_C/gauge_dense_check.py`, output `code_C/output_gauge_dense.txt`.
  The convex problem $\min_g\max\tau_g$ over P1 functions $g$ is solved approximately ($L^{2k}$ continuation up to $k=128$, L-BFGS). The value reported, $T_{\rm opt}$, is the maximum of $\tau_g$
  over 10 sample points per triangle for the computed $g$, so it bounds the discrete minimax from above; re-evaluating on 153 points per triangle changes it by less than $10^{-4}$. Checks:
  for the circular cone $\psi\equiv0.4$ the optimizer stays at $g=0$ with $T_{\rm opt}=|\beta|m_X=|\beta|x_{\rm full}$, as Prop. 4.6 requires. The gauged pencil of Lemma 4.5(a), discretized
  directly, has the eigenvalues of the original pencil up to discretization error: differences $6\cdot10^{-5}$ to $4\cdot10^{-3}$, shrinking by a factor $\approx4$ from 24 to 48 rings.
  Every computed eigenvalue satisfies $|\operatorname{Im}\mu|/\operatorname{Re}\mu\le T_{\rm opt}$. Results ($x_{\rm full}$ = radius of the largest rotation orbit in $\Sigma$):

  | profile, $\beta$ | $\lvert\beta\rvert m_X$ ($g=0$) | Prop. 4.6 bound $\lvert\beta\rvert x_{\rm full}$ | $T_{\rm opt}$ | max $\lvert\operatorname{Im}\mu\rvert/\operatorname{Re}\mu$ (computed) |
  |---|---|---|---|---|
  | $0.3+0.5\cos2x$, $0.8$ | 0.800 | 0.625 | 0.681 | 0.44 |
  | $0.3+0.5\cos2x$, $1.1$ | 1.100 | 0.859 | 0.928 (32 rings), 0.926 (48 rings) | 0.63 |
  | $0.3+0.5\cos2x$, $1.2$ | 1.200 | 0.937 | 1.010 | — |
  | $0.3+0.5\cos2x$, $2$ (P3) | 2.000 | 1.562 | 1.653 | 1.23 (50.8°) |
  | $1+0.3\cos2x$, $1.15$ (P5) | 0.942 | 0.701 | 0.776 | — |
  | $1+0.3\cos2x$, $1.4$ | 1.147 | 0.854 | 0.938 | — |

  For $\psi=0.3+0.5\cos2x$, $T_{\rm opt}(\beta)=1$ at $\beta\in[1.1804,1.1848]$ (24 rings). So Theorem U′ (numerically) covers $|\beta|\lesssim1.18$, against $|\beta|<1$ for Theorem U and the limit
  $1.2806$ of Prop. 4.6. For $\psi=1+0.3\cos2x$, $T_{\rm opt}(\beta)=1$ at $\beta\in[1.4900,1.4966]$ (24 rings), against $|\beta|<\sqrt{1.49}=1.2207$ for Theorem U and the limit
  $\sqrt{2.69}=1.6401$ of Prop. 4.6. In both cases the optimized gauge closes about $65\%$ of the gap between Theorem U and the limit of the method. The 32-ring values in the table are
  consistent with these brackets: for P1, $T_{\rm opt}(1.1)<1<T_{\rm opt}(1.2)$; for P5, $T_{\rm opt}(1.4)<1$. The maximum of $\tau_g$ sits on $\partial\Sigma$ near the largest rotation orbit,
  where the circulation constraint of Prop. 4.6 binds. In the chart, $|z|\approx0.49$ for $\psi=0.3+0.5\cos2x$ (orbit at $|z|=0.481$) and $|z|\approx0.36$ for $\psi=1+0.3\cos2x$ (orbit at
  $|z|=0.340$). These thresholds are [numerical]. For $\psi=0.3+0.5\cos2x$, Cor. 4.9 certifies $|\beta|\le1.15$ rigorously. It uses an explicit gauge on a $2\%$-enlarged polygon proved to contain $\Sigma_\beta$,
  with interval bounds for $\sup\tau_g$; this leaves a gap of $0.03$ to the numerical threshold.
- **The explicit gauge of Prop. 4.7.** Script `code_C/strict_gauge_check.py`, output `code_C/output_strict_gauge.txt`. It evaluates $\tau_g$ on $K_\beta$ for $g=\varepsilon\chi\varphi_U$, with $\chi$ a smooth
  plateau bump of half-widths $0.3$ in $\vartheta$ and $0.8$ (P5), resp. $1.2$ (P1), in $\varphi$ around the two components of $Z$. At $\beta=\beta_0=1/m_X$ and $\varepsilon=0.01$:
  $\max_{K_\beta}\tau_g=0.99395$ for $\psi=1+0.3\cos2x$ and $0.98532$ for $\psi=0.3+0.5\cos2x$. These values are stable to $10^{-4}$ when the grid is refined from $1000^2$ to $3000^2$ points
  per patch; off the patches the maxima are $0.894$ and $0.955$. So this explicit $g$ satisfies $\theta_g<\pi/4$ at the threshold of Theorem U, as Prop. 4.7 asserts [numerical]. Already
  $\varepsilon=0.02$ is too large: the cutoff term in the second bound of the proof dominates. This crude gauge reaches only $\beta_0+0.01$ for P1, so the optimized gauges above are far better.

## 7. What is open, and the smallest missing lemma

1. **Large twist: no gauge with $\theta_g<\pi/4$** [open]. This includes every log-spiral cone with $|\beta|\ge(1+((\max\psi)_+)^2)^{1/2}$ (Prop. 4.6), e.g. P3 of §6. Theorems S, X, D hold for every $\beta$, so Problem 3 for log-spiral cones is equivalent to
   > **Missing Lemma M (no superexponential decay).** If $w\in L^2_{loc}((-\infty,0];\mathcal V)$ solves $(\partial_t-\beta J)^2w=Bw$ weakly on $(-\infty,0)\times\Sigma$ and
   > $\int_{-\infty}^0e^{-2\sigma t}\|w(t)\|^2dt<\infty$ for every $\sigma>0$, then $w\equiv0$.

   Lemma M is equivalent to the following statement. It implies Lemma M [proved: with $G=\widehat W$, uniqueness of the Laplace transform gives $W=0$ on $(-\infty,-1)$, as at the end of the proof
   of Theorem U]; conversely, Lemma M for $\beta$ and for $-\beta$ implies it [sketch: invert $G$ along vertical lines using Theorem S(c), and apply Lemma M at both ends of the cylinder; the
   substitution $t\mapsto-t$ turns $D_\beta$ into $-D_{-\beta}$].
   > *Paley–Wiener property of the pencil.* If $F\in L^2([-1,0];L^2)$ and $G(\mu):=L(\mu)^{-1}\widehat F(\mu)$ is entire, then $G$ is the Laplace transform of a function supported in $[-1,0]$.

   (Without the support condition this is the right statement: $G=\widehat V$ for any $V\in C^\infty_c((-1,0)\times\Sigma)$ and $F:=-(D^2-B)V$.) A sufficient condition is a Keldysh-type
   completeness theorem for the root functions of the adjoint pencil $L(-\bar\mu)$ in the space of Cauchy data $\mathcal V\oplus L^2(\Sigma)$ [standard reduction, sketch]. Order and sector
   bounds alone cannot give it (Remark (1) of §4). What could close it: (a) a ray, or a sequence of arcs, *inside* $\mathcal S_*$ (or inside the smaller sector $\{|\operatorname{Im}\mu|\le\tan\theta_g|\operatorname{Re}\mu|\}$ of Theorem U′(1)) on which $\|L(\mu)^{-1}\|$ grows at most like $e^{\varepsilon|\mu|}$ for
   every $\varepsilon>0$ (e.g. polynomially) and which cut $\mathcal S_*$ into sectors of opening $<\pi/2$. The numerics in §6 show the eigenvalues spreading over the whole sector, so no ray avoids
   them, but arcs between them may exist. (b) A Carleman estimate at the end of the half-cylinder with weight $e^{-\tau t^2}$, which is exactly the borderline decay (order $2$ corresponds to
   Gaussian decay in $t$). The boundary terms of such estimates are where the spiral field fails (item 4, (F2)). (c) A perturbative argument in $\beta$ from the circular case, which needs
   uniform resolvent bounds.
2. **Log-periodic vertices (one similarity $\Lambda=\lambda Q$)** [sketch]. Straightening the $t$-periodic cylinder gives a $t$-periodic elliptic problem. The Floquet–Bloch transform
   replaces the Laplace transform; the spectral parameter $z=e^{\mu P}$ ($P=|\log\lambda|$) now lives on $\C^*$, and the transformed problem is invertible on $|z|=1$ by the Dirichlet
   Poincaré inequality. So the expansion and the dichotomy of Theorem D should hold without any condition at large $|\operatorname{Im}\mu|$ (the dual variable is compact). Strong unique
   continuation (Lemma M for periodic coefficients) is open there, even for small twist: no localization like Theorem S is available.
3. **Quantitative bounds** (Problem 4) [open]: the bound in Theorem D(i) depends on the residue structure of $\widehat W$, so it is not uniform in $h$.
4. **Failed routes** [failed].
   (F1) *Energy / log-convexity.* For smooth solutions of $D^2w=Bw$ put $E(t):=\|Dw\|^2-\|\nabla w\|^2-\frac14\|w\|^2$. Using that $J$ is skew and that $X$ is a Killing field
   ($\nabla X$ antisymmetric, $\operatorname{div}X=0$), $\langle\nabla w,\nabla(Jw)\rangle=\frac12\oint_{\partial\Sigma}(X\cdot n)(\partial_nw)^2$, and one gets [proved]
   $$E'(t)=-\beta\oint_{\partial\Sigma}(X\cdot n)\,(\partial_nw)^2\,d\ell .$$
   For circular $\Sigma$ ($X\cdot n\equiv0$) $E$ is conserved and the Agmon–Nirenberg log-convexity of $\|w(t)\|^2$ follows, which is Prop. 3.1 in disguise. Otherwise $\oint X\cdot n\,d\ell=\int_\Sigma\operatorname{div}X=0$
   forces $X\cdot n$ to change sign, the flux has no sign, and the frequency $\langle Dw,w\rangle/\|w\|^2$ obeys only inequalities of the form $N'\ge-CN^2$, which allow blow-up.
   Prop. P explains why no repair is possible: the doubling index really oscillates.
   (F2) *Carleman estimates with weights $e^{-\tau g(t)}$.* The same flux appears as a boundary term $2\beta\int g'\oint(X\cdot n)(1+\beta^2(X\cdot n)^2)(\partial_nv)^2$ (up to normalization), with no sign.

## 8. The $C^1$ case: a normal with modulus $1/\log\log(1/r)$

Let $d=3$, $\Omega\cap B=\{y_3>f(y')\}\cap B$, $f\in C^1$, $f(0)=0$, $\nabla f(0)=0$, and $|\nabla f(y')-\nabla f(z')|\le\omega(|y'-z'|)$ with $\omega(r)=1/\log\log(1/r)$, which is not Dini. In polar
coordinates $y'=re_\theta$ put $\Psi(\theta,r):=f(re_\theta)/r$. Since $y'\cdot\nabla f=r\partial_rf=r(\Psi+r\partial_r\Psi)$, $E_f(y')=f-y'\cdot\nabla f=-r^2\partial_r\Psi(\theta,r)$, so
$$\frac{E_f(y')^+}{|y'|}=r\,(-\partial_r\Psi(\theta,r))^+ .$$
The paper's Theorem E and constructor B's Cor. F.2 (fixed-frame version) need only $e_f(s):=\operatorname{ess\,sup}_{|y'|<s}E_f^+/|y'|$ to be Dini. Two model classes:

- **(a) Opening or tilting without rotation** [proved; a direct application of Cor. F.2 of `constructor_B.md`]. Let $f(y')=\varphi(r)\,y'\cdot u$, $u$ a fixed unit vector, with
  $\varphi(r)=1/\log\log(1/r)$ for $r<r_0:=e^{-e}$ (or $f(y')=r\varphi(r)\psi_0(\theta)$, a cone of slowly decreasing opening). Then $\nabla f=\varphi(r)u+\varphi'(r)(u\cdot y')\,y'/r$, so
  $|\nabla f(y')-\nabla f(0)|\ge\varphi(r)-r\varphi'(r)\sim\varphi(r)$: the normal has modulus exactly of order $\omega$, not Dini. But $\Psi=\varphi(r)\,u\cdot e_\theta$ and
  $E_f^+/|y'|\le r\varphi'(r)=\big(\log(1/r)(\log\log(1/r))^2\big)^{-1}$, which is nondecreasing near $0$ and Dini:
  $\int_0^{r_0}\frac{dr}{r\log(1/r)(\log\log(1/r))^2}=\int_e^\infty\frac{du}{u(\log u)^2}=1<\infty$. Cor. F.2 gives $\sup_{0<r\le\rho_0}N_h(0,r)<\infty$, with factor
  $\exp(23.1\int_0^{\rho_0}e_f(4t)\,dt/t)$. More generally, for tilt fields $f(y')=\mathbf a(r)\cdot y'$ with $\mathbf a:(0,r_0)\to\R^2$, $\mathbf a\to0$, one has $\sup_\theta(-\partial_r\Psi)^+=|\mathbf a'(r)|$, and the
  condition is that $\sup_{r<s}r|\mathbf a'(r)|$ be Dini, e.g. $r|\mathbf a'(r)|$ nondecreasing and $\int_0|\mathbf a'(r)|dr<\infty$: **the tilt curve has finite length.** The size $|\mathbf a(r)|$, which
  controls $\omega$, may decay arbitrarily slowly. Uniformity over nearby boundary points (hence $S(h)<\infty$) should follow from Theorem G with the stratification $\Sigma_1=\{0\}$, using that
  $f\in C^2$ off $0$ with $|D^2f(y')|\lesssim(|\mathbf a'(r)|+r|\mathbf a''(r)|)$ to verify (DC) at points $q\ne0$ at scales $\le c_1|q|$; we have not written this out [sketch].
- **(b) $C^1$ spirals: rotating tilts** [heuristic; the first genuinely new case]. $f(y')=\varphi(r)\,r\,\psi(\theta-\beta\log r)$, e.g. $\psi=\cos$ (a tilt of size $\varphi(r)$ whose direction
  rotates by $\beta\log r$). Then $r(-\partial_r\Psi)^+\approx|\beta|\varphi(r)\,|\psi'|$, not Dini, and the frame cannot help (Euler defects of linear functions vanish, so tilting the frame changes $E_f$
  only at second order). Theorem G, Cor. F.1/F.2 and Theorem U all fail: $f$ is a non-Dini perturbation of the log-spiral cone with $\psi$ replaced by $\varphi(r)\psi$, with "frozen" spiral
  cones $T_{c}=\{y_3>c\,r\,\psi(\theta-\beta\log r)\}$, $c=\varphi(r)\to0$. In spiral coordinates the cross-section $\Sigma_{c(t)}$, $c(t)=\varphi(e^t)$, moves slowly: $|\dot c(t)|=r|\varphi'(r)|$, which is
  *integrable in $t$* even though $c$ is not Dini in $r$. Heuristic (adiabatic WKB): $w(t)\approx\exp\big(\int_0^t\mu_1(c(\tau))d\tau\big)\phi_1^{c(t)}$, hence
  $N_h(0,e^s)=(2+2\mu_1(c(s)))\log2+o(1)\to5\log2$, the half-space value ($\mu_1(0)=\frac32$: the mode $y_3$, $H\sim r^5$). The missing step is
  > **Missing Lemma A (adiabatic Kondrat'ev lemma).** Let $L_t$ be the pencils of the frozen spiral cones $T_{c(t)}$ with $\int_{-\infty}^0|\dot c|dt<\infty$ and $c(t)\to0$. Then every solution of the
  > $t$-dependent cylinder problem that is $O(e^{\sigma t})$ for some $\sigma<\frac32$ either is asymptotic to the first adiabatic mode, or decays like $O(e^{(\frac52-\varepsilon)t})$, and so on down
  > the spectrum, with no superexponentially decaying solutions.

  For $c$ small the frozen spectrum is a perturbation of the hemisphere spectrum $\{i\beta m\pm(l+\frac12):l-m\text{ odd}\}$, which is explicit and complete; the eigenvalue $\mu_1(c)$ is simple and
  real (§5). The difficulty is the infinite-dimensional Levinson-type step: integrable non-normal perturbations of a gyroscopic pencil, with the spectral gaps $\{l+\frac12\}$ fixed.
  The energy method of §7, item 4 (F1) does not close either: on $\partial\Sigma_{c}$ one has $X\cdot n=O(c)$, so the flux term in $E'$ is of size $c(t)$ times the boundary flux (plus $O(|\dot c|)$
  terms from the moving cross-section), and $\int_{-\infty}^0c(t)\,dt=\infty$ here. The adiabatic approach uses only $\int|\dot c|\,dt<\infty$.

## 9. Novelty and relation to the literature

*Logunov–Malinnikova–Nadirashvili–Nazarov* (GAFA 2021, Lemma 4) give almost monotonicity of the boundary doubling index for $Lip(\tau)$ boundaries with small $\tau$, hence growth at most
$r^{-a}$; they ask whether it is bounded for Lipschitz domains (the target question). Their mechanism is a Rellich/Kukavica–Nyström inequality for star-shaped smoothed domains. Our
spiral vertices have arbitrary Lipschitz constant, and Prop. P with §6 shows that at spiral vertices the doubling index can oscillate forever, so almost monotonicity with errors tending to
$0$ is false there and LMNN's mechanism cannot be the route. *Kukavica–Nyström*
(PAMS 1998) prove boundary unique continuation and (via their monotonicity inequality) bounded doubling for $C^{1,\mathrm{Dini}}$ domains; *Adolfsson–Escauriaza* (CPAM 1997) for $C^{1,\alpha}$
domains, and *Adolfsson–Escauriaza–Kenig* (Rev. Mat. Iberoam. 1995) for convex domains (monotone boundary frequency). All three rely on Rellich-type identities with the radial field and a
favourable sign of $y\cdot n$; at spiral vertices $y\cdot n$ has no sign, while the field $Y=y+\beta X$ tangent to $\partial T$ produces the gyroscopic term (§7, item 4). *Kenig–Zhu–Zhuge*
(Comm. PDE 47 (2022), "Doubling inequalities and nodal sets in periodic elliptic homogenization") prove doubling inequalities uniform in $\varepsilon$ for $-\nabla\cdot A(x/\varepsilon)\nabla$, combining
large-scale analyticity, convergence rates and frequency monotonicity. Self-similar vertices are periodic in $\log r$, but the period does not shrink relative to the scale, so homogenization
does not apply; the Floquet analysis here is the "fixed period at an end" counterpart. The paper's citations [KZ], [KZ2] are Kenig–Zhao (critical sets near the boundary; survey of interior and boundary
unique continuation); neither treats self-similar vertices. *Cai–Zhuge* (arXiv:2403.00279, 2024) prove the bounded boundary doubling index (their Lemma 4.1) and the sharp nodal estimate in
polytopes, with exact cones at every boundary point (where separation of variables and monotonicity are available); spiral cones are not polyhedral and not cones. *Zhu–Zhuge* (quasiconvex Lipschitz domains) and constructor B's
Theorem G (Dini one-sided Euler defect) do not cover spirals, whose Euler defect is $\beta r\psi'$, of fixed size at all scales (paper Remark `rem:spiralgrowth` obtains only polynomial growth for
small one-sided twist). *Kriventsov–Li* and *Felli–Ferrero* give asymptotic expansions at conical points (exact cones or Dini perturbations). The method of §§2–3 is Kondrat'ev's
(Trudy MMO 16, 1967) and Kozlov–Maz'ya–Rossmann's operator-pencil theory, in its simplest $t$-invariant form; §4 is the classical Keldysh/Agranovich completeness argument
(Phragmén–Lindelöf plus Carleman's determinant) adapted to a gyroscopic pencil. As far as we can tell:
**NEW**: the exact Mellin–Floquet reduction of spiral vertices, the spectral localization Theorem S with the geometric angle $\theta_*$, the dichotomy Theorem D (bounded and asymptotically
quasi-periodic doubling, or infinite-order vanishing), boundary strong unique continuation and bounded doubling at log-spiral vertices with $|\beta|m_X<1$ for every $C^2$ profile and every
Lipschitz constant (Theorem U and Cor. U.1, a partial positive answer to Problem 3), its gauge-invariant form (Theorem U′: an angle condition between the spiral field and a spiral-homogeneous
gauge) with the circulation obstruction of Prop. 4.6 and the strict extension beyond the threshold of Theorem U (Prop. 4.7, Cor. 4.8, and the certified range of Cor. 4.9), and the periodic non-monotone exact modes (Prop. P). **KNOWN in substance**: every individual tool
(Kondrat'ev expansion; analytic Fredholm; Keldysh-type completeness via $\det_p$ and Phragmén–Lindelöf), and §8(a), which is a direct application of Cor. F.2.
Sources checked in this pass: the paper's bibliography and the target's notes; a web search for Kenig–Zhu–Zhuge (arXiv:2101.04841) and for the status of boundary strong unique
continuation in Lipschitz domains, which remains open in general. We found no treatment of harmonic functions at log-spiral boundary points.

## 10. Ledger

| Claim | Statement | Tag | Where |
|---|---|---|---|
| 1.1–1.2 | Spiral coordinates, weak cylinder equation, Caccioppoli with $C_0=174\pi M_0^2$ | [proved] | §1 |
| 2.1 | $L(\mu)=-A(I-K(\mu))$, analytic Fredholm, symmetries of $\mathfrak S$ | [proved] | §2 |
| S | $\mathfrak S\subset\{|\operatorname{Re}\mu|\ge\gamma_1,\ |\operatorname{Im}\mu|\le|\beta|m_X|\operatorname{Re}\mu|\}$; resolvent bounds with $\sin^2(\theta_0-\theta_*)$ | [proved] | §2 |
| S-2D | planar log-spirals: $\mathfrak S=\{\pi n(1+\beta^2)/\ell\}$, real | [proved] | §2 |
| X | Kondrat'ev-type expansion at spiral vertices | [proved] | §3 |
| D | Dichotomy: bounded, quasi-periodic doubling with explicit $\Pi$, or infinite-order vanishing | [proved] | §3 |
| U | SUC, hence bounded $N_h(0,\cdot)$, if $|\beta|m_X<1$; $m_X=(1+((\min\psi)_+)^2)^{-1/2}$ | [proved] | §4 |
| U.1 | Problem 3 for log-spiral cones with $|\beta|m_X<1$: $S(h)<\infty$ | [proved] | §4 |
| U-d | $\R^d$: angle condition $\theta_*<\pi/(2(d-1))$ | [sketch] | §4 |
| 4.5 | Gauged pencil $\ell^g_\mu(\phi,\chi)=\ell_\mu(e^{\mu g}\phi,e^{-\bar\mu g}\chi)$; $1+\tau_g^2=(1+\beta^2|X|^2)\mathfrak a$; sector and resolvent bounds | [proved] | §4.1 |
| U′ | Spectrum in the sector of half-angle $\theta_g$ for every gauge; SUC and bounded $N_h(0,\cdot)$ if $\theta_g<\pi/4$ for some $g$ | [proved] | §4.1 |
| 4.6 | Rotation orbits of radius $x$ in $\Sigma$ force $\tan\theta_g\ge|\beta|x$; log-spiral cones: limit $|\beta|<(1+((\max\psi)_+)^2)^{1/2}$ | [proved] | §4.1 |
| 4.7 | $g=0$ is not optimal iff $(\min\psi)_+<(\max\psi)_+$ (log-spiral cones, $\beta\ne0$) | [proved] | §4.1 |
| 4.8 | Bounded $N_h(0,\cdot)$ and $S(h)<\infty$ for $|\beta|<(1+((\min\psi)_+)^2)^{1/2}+\eta(\psi)$, $\eta>0$, when $(\min\psi)_+<(\max\psi)_+$ | [proved] | §4.1 |
| 4.9 | $\psi=0.3+0.5\cos2x$: bounded $N_h(0,\cdot)$ and $S(h)<\infty$ for all $|\beta|\le1.15$ | [proved, computer-assisted] | §4.1, `code_C/certify_gauge.py` |
| U′-dual, horn | Duality formula; thin spiral horns satisfy Theorem U′ for every $\beta$ | [sketch] | §4.1 |
| U′-num | Optimized P1 gauges: thresholds of Theorem U′ for two profiles; gauged pencil has the same FEM spectrum ($O(h^2)$); the explicit gauge of Prop. 4.7 has $\tan\theta_g<1$ at $\beta_0$ | [numerical] | §6 |
| P | Exact modes; periodic, non-constant $N$ iff $\nu\ne0$, $\int\phi^2\ne0$, $\nu\log2\notin\pi\Z$ | [proved] | §5 |
| P-num | Such modes exist for twisted non-circular profiles (P1: $\mu=3.4047\pm0.6412i$, $N\in[5.459,6.754]$) | [numerical] | §6 |
| Val | FEM pencil solver: $O(h^2)$ errors on the half-space; Theorem S checked in all cases; bottom eigenvalue real and simple | [numerical] | §6 |
| Re-bottom | Real eigenvalue with positive eigenfunction (Martin kernel) | [sketch] | §5 |
| P3-num | For $\beta=2$ ($\theta_*=63.4°$) eigenvalues reach $|\arg\mu|=52.2°>45°$: the proof of Theorem U cannot apply | [numerical] | §6 |
| M | No superexponentially decaying solutions when no gauge has $\theta_g<\pi/4$ (always the case if $|\beta|\ge(1+((\max\psi)_+)^2)^{1/2}$) | [open] | §7 |
| PW | Lemma M $\Leftarrow$ Paley–Wiener property of the pencil; $\Rightarrow$ (using $\pm\beta$) | [proved] / [sketch] | §7 |
| LP | Dichotomy for one-similarity (log-periodic) vertices via Floquet–Bloch | [sketch] | §7 |
| C1a | $C^1$, $\omega=1/\log\log$, non-rotating tilt/opening: bounded $N_h(0,\cdot)$ | [proved] (via Cor. F.2) | §8 |
| C1b | $C^1$ spirals: $N_h(0,e^s)\to5\log2$ | [heuristic]; Missing Lemma A | §8 |
| F1 | Monotonicity/log-convexity in spiral coordinates | [failed] | §7, §5 |
| F2 | Carleman with $t$-only weights | [failed] (boundary terms without sign) | §7 |
