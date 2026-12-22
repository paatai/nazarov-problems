Curated by Paata Ivanisvili

# N029/N023, addendum to `constructor_A.md`: a sharp monotonicity of the superlevel sets of positive superharmonic functions

Role: constructor A, eighteenth pass, 22 December 2026, written 01:45 PT. **Secondary result.** The main report does not use this file. It came out of an attempt to settle the endpoint $p=\frac n{n-2}$ in question (b) of N029, which stays open (§5).

**Status: PROVED (constructor's claim; not yet audited).** For balls the fixed points of the centred maximal operator $M_0$ are the positive superharmonic functions, and for $n\ge3$ they exist in $L^p$ exactly for $p>\frac n{n-2}$ (Korry). Theorem S is the sharp quantitative form of the "only if" part.

## 1. Claims

$n\ge3$, $p_0=\frac n{n-2}$.

> **Theorem S.** If $f\ge0$ is superharmonic on $\mathbb R^n$, then $t\mapsto t^{p_0}|\{f>t\}|$ is non-increasing on $(0,\infty)$.

> **Corollary S1.** Let $\Omega\subset\mathbb R^n$ be bounded and open with smooth boundary, $u$ its equilibrium potential. Then $\int_{\partial\Omega}\frac{dS}{|\partial_\nu u|}\ge\frac n{n-2}|\Omega|$, with equality for balls.

> **Corollary S2.** Let $K\subset\mathbb R^n$ be a centrally symmetric convex body, $0\le f\in L^1_{\rm loc}$ and $M_0^Kf=f$ a.e. Then $t\mapsto t^{p_0}|\{f>t\}|$ is non-increasing.

## 2. Proof of Theorem S

Let $\Gamma(x)=\frac1{(n-2)|\mathbb S^{n-1}|\,|x|^{n-2}}$, so that $-\Delta(\Gamma*\varphi)=\varphi$.

**Step 1 (a sharp gradient bound for volume potentials).** *Let $\Omega\subset\mathbb R^n$ be bounded and measurable, $N=\Gamma*\mathbf 1_\Omega$. Then $|\nabla N|^2\le\frac{n-2}n\,N$ on $\mathbb R^n$.* It is enough to consider the point $0$. For a unit vector $e$ and $\kappa>0$
$$e\cdot\nabla N(0)-\kappa N(0)=\frac1{|\mathbb S^{n-1}|}\int_\Omega\Bigl(\frac{e\cdot y}{|y|^n}-\frac{\kappa}{(n-2)|y|^{n-2}}\Bigr)dy .$$
The integrand is positive exactly in the ball $B=\{y:e\cdot y>\frac\kappa{n-2}|y|^2\}$, which has radius $\rho=\frac{n-2}{2\kappa}$ and $0$ on its boundary. So the left side is at most its value for $\Omega=B$. For a ball of radius $\rho$ and a point of its boundary, $|\nabla N|=\frac\rho n$ and $N=\frac{\rho^2}{n(n-2)}$; so the value is at most $\frac\rho n-\frac{\kappa\rho^2}{n(n-2)}=\frac\rho{2n}=\frac{n-2}{4n\kappa}$. Hence $|\nabla N(0)|\le\kappa N(0)+\frac{n-2}{4n\kappa}$ for all $\kappa>0$; minimize over $\kappa$.

**Step 2 (smooth potentials).** Let $g=\Gamma*\varrho$, $0\le\varrho\in C_c^\infty$, $\varrho\not\equiv0$. Then $g\in C^\infty$, $g>0$, $g=O(|x|^{2-n})$, $\nabla g=O(|x|^{1-n})$ at infinity. By Sard's theorem almost every $t\in(0,\max g)$ is a regular value. For such $t$ let $\Omega=\{g>t\}$: a bounded open set with smooth boundary $\{g=t\}$, outer normal $\nu$ and $\nabla g=-|\nabla g|\nu$ on $\partial\Omega$. Let $N=\Gamma*\mathbf 1_\Omega$. *Claim:*
$$\int_{\partial\Omega}\frac{dS}{|\nabla g|}\ \ge\ \frac n{n-2}\,\frac{|\Omega|}t .\tag{2.1}$$
First, Green's identity in $D=\mathbb R^n\setminus\overline\Omega$ (the integral over a large sphere of radius $R$ is $O(R^{2-n})$), $\Delta N=0$ in $D$ and $g=t$ on $\partial\Omega$ give
$$\int_{\partial\Omega}N|\nabla g|\,dS=-\int_{\partial\Omega}N\partial_\nu g\,dS=\int_DN\Delta g\,dx-t\int_{\partial\Omega}\partial_\nu N\,dS=t|\Omega|-\int_DN\varrho\,dx\le t|\Omega| ,$$
because $-\int_{\partial\Omega}\partial_\nu N\,dS=-\int_\Omega\Delta N\,dx=|\Omega|$. By the same identity, Step 1 and the Cauchy--Schwarz inequality
$$|\Omega|=-\int_{\partial\Omega}\partial_\nu N\,dS\le\sqrt{\tfrac{n-2}n}\int_{\partial\Omega}N^{1/2}dS\le\sqrt{\tfrac{n-2}n}\Bigl(\int_{\partial\Omega}\frac{dS}{|\nabla g|}\Bigr)^{1/2}\Bigl(\int_{\partial\Omega}N|\nabla g|\,dS\Bigr)^{1/2}\le\sqrt{\tfrac{n-2}n}\Bigl(t|\Omega|\int_{\partial\Omega}\frac{dS}{|\nabla g|}\Bigr)^{1/2},$$
which is (2.1).
Let $V(t)=|\{g>t\}|$ and $0<s<t$. By the coarea formula and (2.1) (for $\tau\ge\max g$ it is trivial)
$$V(s)-V(t)\ge\int_s^t\int_{\{g=\tau\}}\frac{dS}{|\nabla g|}\,d\tau\ge p_0\int_s^tV(\tau)\frac{d\tau}\tau .$$
Fix $t$ and let $Z(s)=V(s)-V(t)(t/s)^{p_0}$. Since $(t/s)^{p_0}=1+p_0\int_s^t(t/\tau)^{p_0}\frac{d\tau}\tau$, we have $Z(s)\ge p_0Y(s)$ with $Y(s)=\int_s^tZ(\tau)\frac{d\tau}\tau$. So $\frac d{ds}(s^{p_0}Y)=s^{p_0-1}(p_0Y-Z)\le0$ a.e., and $Y(t)=0$; hence $Y\ge0$ and $Z\ge0$ on $(0,t]$. This is the theorem for $g$.

**Step 3 (general potentials).** Let $g=\Gamma*\mu\not\equiv\infty$ with a measure $\mu\ge0$. Let $\phi_j$ be radial mollifiers supported in $B(0,\frac1j)$, and $g_j=\Gamma*(\mu|_{B(0,j)}*\phi_j)=(\Gamma*\mu|_{B(0,j)})*\phi_j$. The averages of a superharmonic function do not exceed it, so $g_j\le\Gamma*\mu|_{B(0,j)}\le g$. For fixed $i$ and $j\ge i$, $g_j\ge(\Gamma*\mu|_{B(0,i)})*\phi_j\to\Gamma*\mu|_{B(0,i)}$ a.e. as $j\to\infty$; let $i\to\infty$: $g_j\to g$ a.e. So $\mathbf 1_{\{g_j>t\}}\to\mathbf 1_{\{g>t\}}$ a.e., and $\{g_j>t\}\subset\{g>t\}$; by Fatou's lemma $|\{g_j>t\}|\to|\{g>t\}|$. Apply Step 2 to $g_j$.

**Step 4 (general $f$).** By the Riesz decomposition and Liouville's theorem $f=b+\Gamma*\mu$ with a constant $b\ge0$. If $\mu=0$ or $s\le b$, the claim is clear ($|\{f>s\}|\in\{0,\infty\}$, and it is $\infty$ for $s<b$, and for $s=b$ if $\mu\ne0$). For $b<s<t$, by Step 3 $|\{f>s\}|\ge\bigl(\frac{t-b}{s-b}\bigr)^{p_0}|\{f>t\}|\ge\bigl(\frac ts\bigr)^{p_0}|\{f>t\}|$. ∎

## 3. Proofs of the corollaries

*S1.* The proof of (2.1) applies to $g=u$, $t=1$: $u$ is harmonic in $D$, so $\int_{\partial\Omega}N|\partial_\nu u|\,dS=|\Omega|$, and the rest is unchanged. For the ball of radius $\rho$, $|\partial_\nu u|=\frac{n-2}\rho$ and $\int_{\partial\Omega}\frac{dS}{|\partial_\nu u|}=\frac{\rho}{n-2}\cdot\frac{n|\Omega|}\rho$.
*S2.* Let $A_rf$ be the average over $x+rK$. For every $r>0$ $A_rf\le f$ a.e. Let $f_\epsilon=f*\phi_\epsilon$ be a mollification; then $A_rf_\epsilon\le f_\epsilon$ everywhere. Let $r\to0$ in Taylor's formula: $\sum a_{ij}\partial_{ij}f_\epsilon\le0$ with the positive definite matrix $a=|K|^{-1}\int_Kyy^{\mathsf T}dy$. So $f_\epsilon\circ a^{1/2}$ is superharmonic; as $\epsilon\to0$, $\Delta(f\circ a^{1/2})\le0$ in the sense of distributions, and $f\circ a^{1/2}$ is a.e. equal to a superharmonic function. A linear change of variables multiplies all volumes by the same constant. ∎

## 4. Checks, literature

1. Two far away balls with radii $\rho_1,\rho_2$ and $f$ = the sum of their potentials: $t^{p_0}|\{f>t\}|$ increases, as $t$ decreases from $1$ to $0$, from $c(\rho_1^n+\rho_2^n)$ to $c(\rho_1^{n-2}+\rho_2^{n-2})^{p_0}$, which is larger.
2. For an ellipsoid Corollary S1 can be computed: it is equivalent to $\int_0^\infty\prod_i(1+b_it)^{-1/2}dt\ge\frac{2}{(n-2)\bar b}$ with $\bar b=\frac1n\sum b_i$, which follows from the inequality between the arithmetic and the geometric mean.
3. *Numerics:* $n=3$, $f=\sum_ia_i|x-x_i|^{-1}$ with 2 to 6 collinear charges, 12 examples, $t$ over three decades: $t^3|\{f>t\}|$ was strictly decreasing in all cases, with the limits $\frac{4\pi}3\sum a_i^3$ and $\frac{4\pi}3(\sum a_i)^3$.

*Literature.* V. Agostiniani and L. Mazzieri (Calc. Var. 2020, arXiv:1606.02489) prove the monotonicity of $\tau^{\beta\frac{n-1}{n-2}}\int_{\{u=1/\tau\}}|\nabla u|^{\beta+1}dS$ for equilibrium potentials and $\beta\ge\frac{n-2}{n-1}$; the integral in S1 corresponds to $\beta=-2$, which is not covered. The isocapacitary inequality gives $t^{p_0}|\{f>t\}|\le\lim_{s\to0}s^{p_0}|\{f>s\}|$; Theorem S refines it. Two web searches (22 December 2026) found no statement of Theorem S or of Corollary S1. *Verdict:* NEW AS FAR AS WE CAN TELL; the proof is short, and the statement may be known to specialists in potential theory.

## 5. The endpoint $p=\frac n{n-2}$ in question (b): what is missing

Proposition 3 of the main report: $c\lambda^2\le\varepsilon^*(n,p_0,\lambda)\le C\lambda$. *Heuristics for $\lambda$.* Write $f=|x|^{2-n}L(\log|x|)$. The relative gain of $M_\lambda$ at $|x|=e^\ell$ is of the order $\max(\frac{|L'|}L,\lambda)$ where $L$ decreases, and $\min(\lambda,\lambda^2\frac L{L'})$ where $L$ increases, and $\int f^{p_0}\asymp\int L^{p_0}d\ell$. If $L\to0$ at $\pm\infty$, then with $V=\int_{L'>0}L^{p_0-1}L'd\ell=\int_{L'<0}L^{p_0-1}|L'|d\ell$ the Cauchy--Schwarz inequality bounds the total gain from below by $c(V+\lambda^2V^{-1}(\int_{L'>0}L^{p_0}d\ell)^2)+c\lambda\int_{L'<0}L^{p_0}d\ell\ge c'\lambda\int L^{p_0}d\ell$. So for such functions the order is $\lambda$. *What is missing for general $f$:* the statement that the flux of $-\nabla f$ created around different points adds up without a loss of a constant factor per dyadic scale. Theorem S is this statement when there is no gain at all ($f$ superharmonic); one needs a version with an error that is controlled by $\int(M_0f-f)f^{p_0-1}$.

## 6. The steps to attack hardest

Step 1 (the bathtub argument and the values for the ball); in Step 2 the sign and the vanishing of the term at infinity in Green's identity, and the passage from the integral inequality for $V$ to the monotonicity.

## Errata after the audit

22 December 2026, 03:10 PT, added by the recorder; the text above is unchanged (audited version: md5 c7aa0fd1e00d33cff2331ecab8c07106).

1. (Credit, required by the audit.) Step 1, the inequality $|\nabla N|^2\le\frac{n-2}nN$ with the sharp constant, is **known**. It is due to V. G. Tkachev: Corollary 2.2 of *Subharmonicity of higher dimensional exponential transforms* (Oper. Theory Adv. Appl. 156, 2005, 257--277; arXiv:0902.2742) contains it for points outside the support, in a stronger form; see also *Sharp pointwise gradient estimates for Riesz potentials with a bounded density* (Anal. Math. Phys. 8 (2018), 711--730; arXiv:1803.11376). For points of the support remove a small ball around the point and let its radius tend to $0$. So the verdict in §4 refers to Theorem S and to the Corollaries S1 and S2 only.
2. (Literature.) The planar analogue of Theorem S for Green functions is Theorem 3 of Z. Błocki and W. Zwonek, New York J. Math. 21 (2015), 151--161 (arXiv:1404.7692): $e^{-2t}|\{G<t\}|$ is non-decreasing.
3. (Optional remarks of the auditor.) Step 4 proves that $t\mapsto(t-b)^{p_0}|\{f>t\}|$ is non-increasing on $(b,\infty)$, $b=\inf f$. Theorem S is equivalent to: $r^{n-2}f^*(r)$ is non-decreasing, where $f^*$ is the symmetric decreasing rearrangement.
4. §5 is a heuristic argument. It is not a proof and was not audited as one.
