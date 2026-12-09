# Constructor B (second pass) — chemotaxis-bound (N178): the rim kernel bound (Problem `prob:kernel`)

Version 1: 2026-12-09, 07:45 UTC (§§0–3). Version 2: 2026-12-09, about 09:10 UTC (§§4–11, summary and ledger updated). Version 3: about 09:25 UTC ((L)(i) proved; Lemma F numerics at $\gamma=10^4$; Lemma F reduced to one Bessel bound (F2), proved on half of its range).
Tags: **[proved]** (complete proof written here, not yet audited), **[sketch]**, **[conjecture]**, **[numerical]** (evidence only), **[failed]**.
Notation as in the final paper `paper/chemotaxis-bound/main.tex` and in `NOTE.md` §2. Code and outputs: `code_B/`.

## 0. Summary (version 3)

**Results in one paragraph.**
- Problem `prob:kernel` is solved with explicit constants: Theorem K, §3, [proved].
- Combined with a Girsanov bound $O(\gamma)$ for the hitting density of the rim (Lemma H, §4) and the squared Bessel window bound (Lemma W, §5, which is constructor A's E1), it gives the first $\gamma^{1/4}$ upper bound in the problem.
- **Theorem P** [proved]: for $\gamma\ge100$, $t\ge1$ and every radial probability density, $\sup_{|x|\le r_1}P_t\rho_0\le320+34\gamma^{1/4}$.
- **Theorem P′** [proved]: the same order holds on $|x|\le r_1+K\gamma^{-1/2}$, with constants $e^{O(K^2)}$. This is the sharp order, matching the paper's lower bound, Theorem A(ii). Without Lemma W, the bound is $O(\gamma^{1/2})$.
- **Corollary LB** [proved, §8.2]: conversely, combining Theorem P′ with the paper's capture argument, the plateau supremum is $\ge2\cdot10^{-3}\gamma^{1/4}T^{-1/2}$ for suitable radial data ($\gamma\ge4\cdot10^{20}$). So on the plateau the radial rate is exactly $\gamma^{1/4}$. The paper says it does not prove that the plateau supremum is unbounded.
- **The remaining gap** for the global radial bound $\sup_{t\ge1}\|P_t\|^{\rm rad}_{1\to\infty}\lesssim\gamma^{1/4}$ is the in-transit mass deeper in the annulus. The missing inputs are listed below (§8.3).
  - A local limit bound for the arrival density of the squared Bessel process: Lemma F, [conjecture], numerically $C_F\approx0.141$ for $\gamma=10^2,10^3,10^4$. Version 3 reduces it losslessly, by a Markov-plus-flux argument, to a single uniform bound $p_1(x,y)\le1/(2\sqrt{2\pi\mu})$ for the explicit BESQ density. That bound is proved for $x\le2(\mu+1)$ with the sharp constant, and it is numerical for $x>2(\mu+1)$.
  - Two local estimates near the target, (L)(ii)–(iii). The third local estimate, (L)(i), which bounds the in-transit occupation by a Green function, is proved.
- **Problem `prob:delay`** stays open. For radial data, which is KNRY's setting, Theorem P bounds $\sup_{t\ge1}I_1=O(\gamma^{1/2})$, so the route of Remark 6.3 gives the delay $c^{-1}(\frac12\log\gamma+\log\sigma^{-1}+C)$ (Corollary D, §9).
- **Openness:** no work after 2026-12-06 was found (§10).

**Details of the kernel result (version 1 text).**

- **Problem `prob:kernel` is solved, with an explicit constant [proved].** For every γ > 0 and every u > 0,
  $$e^{H(0)}\,q_u(r_1,r_1)\ \le\ 16+4\sqrt2\,u^{-1/2}.$$
  More generally, for every $0<x\le r_1$: $e^{H(0)}q_u(x,x)\le 8x^{-2}+4x^{-1}u^{-1/2}$.
- The proof is short. In dimension one the Dirichlet form gives a *resistance inequality* $|f(x)-f(y)|^2\le|s(x)-s(y)|\,\mathcal E(f)$, where $s$ is the scale function. This is just Cauchy–Schwarz. With it, the classical resistance-form argument for on-diagonal heat kernel bounds (the strongly recurrent setting) needs **no volume doubling and no Poincaré inequality**, and the only geometric input is a lower bound on the mass of one resistance ball.
- The flat top supplies that lower bound: the resistance ball of radius $e^{-H(0)}\tilde\rho$ around $r_1$ contains the plateau annulus $\{r_1e^{-\tilde\rho}<r\le r_1\}$, of $m$-mass $e^{H(0)}(1-e^{-2\tilde\rho})/4$. Nothing about $H$ outside $B_{r_1}$ is used.
  So the static intuition of Remark 6.3 is correct for the kernel *started at the rim*. The γ-growth of $\|P_t\|_{1\to\infty}$ (Theorem A of the paper) comes entirely from the transport of mass from outside the unit disk, which arrives at the rim in bursts.
- The paper's remark that "standard tools do not seem to give such bounds" concerned Nash, doubling and Poincaré methods. The resistance method is also a standard tool, from the analysis of strongly recurrent graphs and fractals, and it is exactly suited to one-dimensional diffusions with very non-doubling speed measures.
- Numerics [numerical] (`code_B/rim_kernel.py`, γ = 10²…10⁶): $\sqrt u\,e^{H(0)}q_u(r_1,r_1)$ equals 0.40 for $u\ll\gamma^{-1}$ (free diffusion, $1/(r_1\sqrt{4\pi})=0.399$), about 0.80 for $\gamma^{-1}\ll u\ll1$ (diffusion reflected at the rim, $2/(r_1\sqrt{4\pi})=0.798$), and $e^{H(0)}q_u\to e^{H(0)}/m(0,\infty)\approx4$ as $u\to\infty$. The bound holds with a margin of at least a factor 4 everywhere.
- Consequences for $\sup_{t\ge1}\|P_t\|^{\rm rad}_{1\to\infty}$: §§4–8.

## 1. Setting

- $r_1=2^{-1/2}$, and $H$ is (4.11). The radial process $R=|X|$ solves $dR=b(R)\,dt+\sqrt2\,d\beta$ with $b=1/r+H'$ (paper, Lemma 2.1(f)). The drift $b$ is continuous and locally Lipschitz on $(0,\infty)$, so $R$ is the (pathwise unique) regular diffusion on $(0,\infty)$ with generator
$$Lf=f''+\Big(\frac1r+H'(r)\Big)f'=\frac1{m(r)}\big(m(r)f'\big)',\qquad m(r):=re^{H(r)} .$$
- So the speed measure is $m(dr)=m(r)\,dr$ (the symmetrizing measure of the paper) and the scale function is $s(r)=\int_{r_1}^r\frac{d\rho}{m(\rho)}$.
- Both ends are inaccessible: $s(0+)=-\infty$ because $m(r)=e^{H(0)}r$ near $0$, and $s(+\infty)=+\infty$ because $1/m(r)=r^{\gamma/4-1}$ for $r\ge1$. Also $m(0,\infty)<\infty$ for $\gamma>8$.

**Standard facts used** (Itô–McKean, *Diffusion processes and their sample paths*, §4.11; McKean, Trans. AMS 82 (1956); Fukushima–Oshima–Takeda, *Dirichlet forms and symmetric Markov processes*, 2nd ed., for the Dirichlet form of a one-dimensional diffusion with inaccessible ends; Fukushima, J. Math. Soc. Japan 66 (2014) for the form domain):
- **(D1)** $R$ has a transition density $q_t(x,y)$ with respect to $m$: $\mathbb P_x(R_t\in dy)=q_t(x,y)\,m(dy)$. It is jointly continuous and positive on $(0,\infty)^3$, symmetric ($q_t(x,y)=q_t(y,x)$), and satisfies Chapman–Kolmogorov. This $q$ is the $q_u$ of Problem `prob:kernel`.
- **(D2)** $P_tf(x)=\int q_t(x,y)f(y)\,m(dy)$ is the strongly continuous symmetric Markov semigroup on $L^2(m)$ associated with the Dirichlet form
$$\mathcal E(f,f)=\int_0^\infty f'(r)^2\,m(r)\,dr,\qquad \mathcal D(\mathcal E)=\{f\in L^2(m):\ f\ \text{locally absolutely continuous},\ \mathcal E(f,f)<\infty\}.$$
  No boundary conditions appear because both ends are inaccessible; note that $(df/ds)^2\,ds=f'^2m\,dr$.

## 2. The resistance lemma

**Lemma R1 (resistance inequality).** [proved] For $f\in\mathcal D(\mathcal E)$ (continuous version) and $x,y>0$: $|f(x)-f(y)|^2\le|s(x)-s(y)|\,\mathcal E(f,f)$.

*Proof.* For $y<x$, Cauchy–Schwarz gives $|f(x)-f(y)|^2=\big|\int_y^xf'\big|^2\le\int_y^xf'^2m\,dr\cdot\int_y^x\frac{dr}m\le\mathcal E(f,f)\,(s(x)-s(y))$. ∎

**Lemma R2 (on-diagonal bound from one ball).** [proved] Let $x>0$ and $\rho>0$. Put $B:=\{y>0:\ |s(y)-s(x)|<\rho\}$ and $V:=m(B)$. Then for all $t>0$,
$$q_{2t}(x,x)\ \le\ \max\Big\{\frac4V,\ \frac{2\rho}t\Big\}.$$

*Proof.*
1. Put $f_t:=q_t(x,\cdot)$ and $\psi(t):=\|f_t\|^2_{L^2(m)}$.
   - By Chapman–Kolmogorov and symmetry, $\psi(t)=q_{2t}(x,x)<\infty$.
   - For $t>0$, $f_t=P_{t/2}f_{t/2}$ with $f_{t/2}\in L^2(m)$, so $f_t\in\mathcal D(L)\subset\mathcal D(\mathcal E)$.
   - By the spectral theorem, $\psi$ is nonincreasing and differentiable on $(0,\infty)$ with $\psi'(t)=-2\mathcal E(f_t,f_t)$. Indeed, $\|P_sg\|^2=\int e^{-2\lambda s}d\mu_g(\lambda)$ for $g=f_{t_0}$.
2. By Lemma R1, for $y\in B$:
   - $f_t(x)\le f_t(y)+(\rho\,\mathcal E(f_t,f_t))^{1/2}$, hence $f_t(x)^2\le2f_t(y)^2+2\rho\,\mathcal E(f_t,f_t)$;
   - averaging over $y\in B$ against $m/V$ gives $f_t(x)^2\le\frac2V\int_Bf_t^2\,dm+2\rho\,\mathcal E(f_t,f_t)\le\frac2V\psi(t)-\rho\,\psi'(t)$.
3. Also $f_t(x)=q_t(x,x)=\psi(t/2)\ge\psi(t)$, by monotonicity. Hence
$$\psi(t)^2\ \le\ \frac2V\psi(t)-\rho\,\psi'(t)\qquad(t>0).$$
4. Suppose $\psi(t_0)>4/V$ for some $t_0>0$.
   - Then $\psi>4/V$ on $(0,t_0]$, because $\psi$ is nonincreasing.
   - There $\psi^2-\frac2V\psi\ge\frac12\psi^2$, so $-\psi'\ge\psi^2/(2\rho)$, that is, $(1/\psi)'\ge1/(2\rho)$.
   - Integrating over $[\varepsilon,t_0]$ gives $1/\psi(t_0)\ge(t_0-\varepsilon)/(2\rho)$; let $\varepsilon\to0$.
   - So $\psi(t_0)\le2\rho/t_0$. ∎

Remark. Lemma R2 is the one-dimensional case of the standard on-diagonal estimate for resistance forms (compare Barlow–Coulhon–Kumagai, Comm. Pure Appl. Math. 58 (2005), and Kumagai's lecture notes on random walks on disordered media). It is written out here with explicit constants. The averaging in step 2 uses only one ball and no doubling.

## 3. Solution of Problem `prob:kernel`

**Theorem K.** [proved] For every $\gamma>0$, every $0<x\le r_1$ and every $u>0$,
$$e^{H(0)}\,q_u(x,x)\ \le\ \frac8{x^2}+\frac4{x\sqrt u}.\qquad\text{In particular}\qquad e^{H(0)}q_u(r_1,r_1)\le16+4\sqrt2\,u^{-1/2}\le 22\,(1+u^{-1/2}).$$

*Proof.*
1. **Ball.** Write $\rho=e^{-H(0)}\tilde\rho$ with $\tilde\rho>0$.
   - On $(0,r_1]$ we have $m(r)=e^{H(0)}r$, so for $y\in(0,x]$, $s(x)-s(y)=e^{-H(0)}\log(x/y)$.
   - Hence $B\supset(xe^{-\tilde\rho},x]$ and
   $$V\ge e^{H(0)}\int_{xe^{-\tilde\rho}}^xr\,dr=\tfrac12e^{H(0)}x^2(1-e^{-2\tilde\rho}).$$
2. **Lemma R2 with $2t=u$:** $e^{H(0)}q_u(x,x)\le\max\big\{\frac{8}{x^2(1-e^{-2\tilde\rho})},\ \frac{4\tilde\rho}{u}\big\}$.
3. **Optimization.** Since $\frac1{1-e^{-y}}\le1+\frac1y$ for $y>0$ (equivalent to $e^y-1\ge y$), the first entry is at most $\frac8{x^2}+\frac4{x^2\tilde\rho}$. Choosing $\tilde\rho=\sqrt u/x$ makes both $\frac4{x^2\tilde\rho}$ and $\frac{4\tilde\rho}u$ equal to $\frac4{x\sqrt u}$. ∎

**Remarks.**
- **What is used.** Only that $H$ is constant on $[0,r_1]$, together with (D1)–(D2). The constant does not depend on $\gamma$ or on the shape of $H$ outside the plateau.
- **Sharpness of the form.** The two terms have the right orders.
  - As $u\to\infty$, $e^{H(0)}q_u(r_1,r_1)\to e^{H(0)}/m(0,\infty)\in(0,4)$.
  - For $u\to0$ the value is $\sim(r_1\sqrt{4\pi u})^{-1}$, so the factor $u^{-1/2}$ is necessary.
- **Off-diagonal at the rim.** By symmetry and Cauchy–Schwarz, $q_u(x,y)\le\sqrt{q_u(x,x)q_u(y,y)}$. Hence for $x,y\in[r_1/2,r_1]$: $e^{H(0)}q_u(x,y)\le64+8\sqrt2\,u^{-1/2}$, using $8/x^2\le64$ and $4/x\le8\sqrt2$.
- **Points just outside the rim** [proved, constants not optimized]. Let $r_1<x\le r_1+\gamma^{-1/2}$. There $H(0)-H(r)\le\gamma(r-r_1)^2/2\le\frac12$, since $\frac{r^2-r_1^2}{2r}\le r-r_1$. Hence:
  - $s(x)-s(r_1)\le e^{1/2}\sqrt2\,e^{-H(0)}(x-r_1)$;
  - $m\ge e^{-1/2}r_1e^{H(0)}$ on $[r_1,x]$.
  
  Lemma R2 gives $e^{H(0)}q_u(x,x)\le C_0(1+u^{-1/2})$ with an absolute $C_0$. A complete and more general version is Theorem K′ in §8.2: the factor is $e^{K^2/2}$ for $x\le r_1+K\gamma^{-1/2}$.

**Numerical check** [numerical] (`code_B/rim_kernel.py`, output `code_B/rim_kernel_output.txt`).
- Method: a reversible birth–death discretization with exact cell masses and exact node-to-node resistances, so the discrete chain satisfies the same Lemma R2. The graded grid has spacing $0.02\gamma^{-1/2}$ (at most $2\cdot10^{-4}$) at $r_1$ and 450–610 nodes.

| γ | u=1e-6 | 1e-4 | 1e-2 | 1 | 100 | bound at u=1e-6 / 1e-2 / 1 |
|---|---|---|---|---|---|---|
| 1e2 | 399.9 | 39.99 | 4.994 | 2.836 | 2.836 | 5673 / 72.6 / 21.7 |
| 1e4 | 400.9 | 49.47 | 8.873 | 3.861 | 3.861 | |
| 1e6 | 494.5 | 80.03 | 9.097 | 3.986 | 3.986 | |

- $\sqrt u\cdot e^{H(0)}q_u(r_1,r_1)$ moves from 0.40 to 0.80 around $u\approx\gamma^{-1}$ and is about 0.91 at $u=10^{-2}$. The radial spectral gap is about 29.3 for large γ, compared with $2j_{1,1}'^2=29.36$ for the disk of radius $r_1$ with Neumann condition. The rim kernel is thus uniformly bounded in γ, as proved.

## 4. Hitting the rim from outside: a ground-state bound

Throughout §§4–7, $\sigma$ (or $\sigma_x$) is the hitting time of $r_1$ by $R$ started at $x>r_1$, and $f_x$ is its density. The model is fixed by the paper; only $\gamma$ varies.

**Lemma V.** [proved] On $(r_1,\infty)$ put $V:=b^2/4+b'/2$, where $b'$ is taken a.e. ($b$ is continuous and piecewise $C^1$, with a jump of $b'$ at $r=1$).
- $V\ge-(\gamma/2+1)$ on $(r_1,1)$ for $\gamma\ge8$.
- $V>0$ on $(1,\infty)$ for $\gamma>8$.

*Proof.*
- On $(r_1,1)$: $b=A/r-\gamma r/2$ with $A=1+\gamma/4$, and $b'=-A/r^2-\gamma/2$. So $V=\frac{A^2-2A}{4r^2}+\frac{\gamma^2r^2}{16}-\frac{\gamma(A+1)}4$.
  - By AM–GM the first two terms are $\ge\frac\gamma4\sqrt{(A-1)^2-1}\ge\frac\gamma4\big(A-1-\frac1{A-1}\big)$, using $A-1\ge1$.
  - Hence $V\ge\frac\gamma4\big(-2-\frac1{A-1}\big)=-\frac\gamma2-1$.
- On $(1,\infty)$: $b=B/r$ with $B=1-\gamma/4<-1$, so $V=(B^2-2B)/(4r^2)>0$. ∎

Numerically, $\min V=-\gamma/2-1/2$ (`code_B/hitting_checks_out12.txt`).

**Lemma H (hitting density of the rim).** [proved] For $x>r_1$ and $t>0$,
$$f_x(t)\ \le\ \sqrt{\frac{m(r_1)}{m(x)}}\;e^{(\gamma/2+1)t}\;\frac{x-r_1}{2\sqrt\pi\,t^{3/2}}\,e^{-(x-r_1)^2/(4t)}.\tag{4.1}$$
Consequently, for $\gamma\ge35$:
- (a) $\sup_{x>r_1}f_x\big(\tfrac1{2\gamma}\big)\le0.9\gamma$;
- (b) $f_x(t)\le0.9\gamma\,\mathbb P_x\big(\sigma>t-\tfrac1{2\gamma}\big)$ for all $x>r_1$ and $t\ge\frac1{2\gamma}$;
- (c) $f_1(t)\le0.9\gamma$ for all $t>0$.

*Proof.*
1. **Girsanov at the hitting time.**
   - Let $W=\sqrt2\beta$ start at $x$. Put $\Phi:=\frac12\log m$, so $\Phi'=b/2$ and $\Phi''=b'/2$ a.e.
   - Itô's formula (valid since $\Phi\in C^1$ with absolutely continuous derivative) gives $\int_0^\cdot\frac b2(W)\,dW-\int_0^\cdot\frac{b^2}4(W)\,ds=\Phi(W_\cdot)-\Phi(x)-\int_0^\cdot V(W_s)\,ds$.
   - Let $\tau_N$ be the exit time of $(r_1,N)$. On $[r_1,N]$ the drift is bounded, so the law of $R$ on $\mathcal F_{\sigma\wedge\tau_N\wedge T}$ has density $Z=\exp\big(\Phi(W_{\sigma\wedge\tau_N\wedge T})-\Phi(x)-\int_0^{\sigma\wedge\tau_N\wedge T}V(W_s)\,ds\big)$ with respect to the law of $W$.
   - On $\{\sigma^W\le T,\ \sigma^W<\tau^W_N\}$ we have $W_{\sigma}=r_1$. By Lemma V, $Z\le\sqrt{m(r_1)/m(x)}\,e^{(\gamma/2+1)\sigma^W}$.
   - Hence $\mathbb P_x(\sigma\in[t,t+h],\ \sigma<\tau_N)\le\sqrt{m(r_1)/m(x)}\,e^{(\gamma/2+1)(t+h)}\,\mathbb P_x(\sigma^W\in[t,t+h])$.
   - Let $N\to\infty$ ($\infty$ is inaccessible), divide by $h$ and let $h\to0$. The hitting density of a level at distance $d$ for $W$ is $\frac{d}{2\sqrt\pi t^{3/2}}e^{-d^2/(4t)}$, which gives (4.1).
2. **Prefactor.** For $r\ge r_1$ we have $|H'(r)|\le\gamma(r-r_1)$:
   - on $[r_1,1]$, $|H'|=\gamma\frac{(r-r_1)(r+r_1)}{2r}$;
   - on $[1,\infty)$, $|H'|=\frac\gamma{4r}\le\gamma(1-r_1)$.
   
   Hence $\log\frac{m(r_1)}{m(x)}=\log\frac{r_1}x+H(r_1)-H(x)\le\frac\gamma2(x-r_1)^2$.
3. **(a)** Put $d=x-r_1$ and $t=\frac1{2\gamma}$.
   - The two exponentials combine to $e^{\gamma d^2/4-\gamma d^2/2}=e^{-\gamma d^2/4}$.
   - $\max_d d\,e^{-\gamma d^2/4}=\sqrt{2/\gamma}\,e^{-1/2}$, and $e^{(\gamma/2+1)t}=e^{1/4+1/(2\gamma)}$.
   - So $f_x(t)\le\frac{(2\gamma)^{3/2}}{2\sqrt\pi}\sqrt{2/\gamma}\,e^{-1/2}e^{1/4+1/(2\gamma)}=\frac2{\sqrt\pi}e^{-1/4+1/(2\gamma)}\gamma\le0.879\,e^{1/(2\gamma)}\gamma\le0.9\gamma$.
4. **(b)** Put $t_0=\frac1{2\gamma}$. By the Markov property at time $t-t_0$, $f_x(t)=\mathbb E_x\big[f_{R_{t-t_0}}(t_0);\ \sigma>t-t_0\big]$. Now apply (a).
5. **(c)** For $t\ge t_0$, use (b). For $t<t_0$, use (4.1) at $x=1$:
   - $d=1-r_1$, $d^2/4=0.02145$, and $\frac12\log\frac{m(r_1)}{m(1)}\le\frac\gamma{16}(1-\log2)\le0.0192\gamma$;
   - $t\mapsto t^{-3/2}e^{-0.02145/t}$ increases on $(0,0.0143]\ni t_0$;
   - so, with $e^{(\gamma/2+1)t}\le e^{1/4+1/70}\le1.31$, $f_1(t)\le1.31\cdot0.2929\cdot\frac{(2\gamma)^{3/2}}{2\sqrt\pi}e^{(0.0192-0.0429)\gamma}\le0.305\,\gamma\cdot\sqrt\gamma e^{-0.0237\gamma}\le0.305\cdot2.79\,\gamma<0.86\gamma$. ∎

*Numerical check* [numerical] (`code_B/hitting_checks.py`, output `code_B/hitting_checks_out12.txt`), for $\gamma=100,300,1000$:
- The reversible chain of `rim_kernel.py`, absorbed at $r_1$, gives a density of $\sigma$ from $x=1$ with maximum $0.450\gamma,\ 0.443\gamma,\ 0.452\gamma$, attained at $t\approx(1.1\text{–}2.4)/\gamma$. Its total mass is 1.0000.
- The supremum over $x$ of the right side of (4.1) at $t=1/(2\gamma)$ is $0.79\gamma,\ 0.82\gamma,\ 0.84\gamma$; the limit is $0.879\gamma$.
- For $\gamma\ge3000$ the dense chain loses precision because the cell masses span too many orders of magnitude, so it is not reported.

**Lemma E (expected time to reach the rim).** [proved] Let $\gamma\ge100$, $M(z):=\int_z^\infty m$ and $\varphi(x):=\int_{r_1}^x\frac{M(z)}{m(z)}\,dz$. Then for $r_1<x\le1$,
$$\mathbb E_x\sigma\ \le\ \varphi(x)\ \le\ \varphi(1)\ \le\ 1.5\,\frac{\log\gamma}\gamma .$$

*Proof.*
1. **Upper bound by $\varphi$.**
   - $L\varphi=\frac1m(m\varphi')'=\frac1mM'=-1$, and $\varphi\ge0$ is increasing.
   - Itô's formula and optional stopping at $t\wedge\sigma\wedge\tau_N$ give $\mathbb E_x[t\wedge\sigma\wedge\tau_N]=\varphi(x)-\mathbb E_x\varphi(R_{t\wedge\sigma\wedge\tau_N})\le\varphi(x)$.
   - Let $t,N\to\infty$ (monotone convergence).
2. **Bound on $M/m$.** Put $\zeta=z-r_1$, $\Lambda_0:=1-r_1$ and $\kappa:=\gamma(1+r_1)/2=0.8536\gamma$.
   - On $[r_1,1]$: $b(r)-\sqrt2=-(r-r_1)\big[\frac{1+\gamma/4}{rr_1}+\frac\gamma2\big]\le-\kappa(r-r_1)$.
   - Hence for $r_1\le z\le y\le1$: $\frac{m(y)}{m(z)}\le\exp\big(\sqrt2(\eta-\zeta)-\frac\kappa2(\eta^2-\zeta^2)\big)$, with $\eta=y-r_1$.
   - Extending the $y$-integral to infinity: $\int_z^1\frac{m(y)}{m(z)}dy\le I(\zeta):=\int_0^\infty e^{-(\kappa\zeta-\sqrt2)w-\kappa w^2/2}dw$, and $I(\zeta)\le\min\big\{e^{1/\kappa}\sqrt{2\pi/\kappa},\ \frac1{\kappa\zeta-\sqrt2}\big\}$ (the second bound when $\kappa\zeta>\sqrt2$).
   - Tail: $\int_1^\infty m=\frac{4m(1)}{\gamma-8}$, and $m(1)\le m(z)$ because $\int_z^1b\le(\Lambda_0-\zeta)\big(\sqrt2-\frac\kappa2(\Lambda_0+\zeta)\big)\le0$ once $\kappa\Lambda_0\ge2\sqrt2$.
3. **Integration.** Split at $\zeta_c=2\sqrt2/\kappa$:
$$\varphi(1)\le\zeta_ce^{1/\kappa}\sqrt{2\pi/\kappa}+\frac1\kappa\log\frac{\kappa\Lambda_0-\sqrt2}{\sqrt2}+\frac{4\Lambda_0}{\gamma-8}\le\frac{7.1e^{1/\kappa}}{\kappa^{3/2}}+\frac{\log\gamma-1.73}{0.8536\gamma}+\frac{1.18}{\gamma-8}.$$
   For $\gamma\ge100$ this is $\le1.172\frac{\log\gamma}\gamma+\frac{0.17}\gamma\le1.5\frac{\log\gamma}\gamma$. ∎

*Numerical check* [numerical]: $\varphi(1)=0.449,\ 0.443,\ 0.447,\ 0.457$ times $\log\gamma/\gamma$ for $\gamma=10^2,\ 3\cdot10^2,\ 10^3,\ 10^4$, computed by quadrature in `hitting_checks.py`. This is consistent with the heuristic value $\frac12\log\gamma/\gamma$: $R^2-\frac12$ decays like $e^{-\gamma t}$ until it is of size $\gamma^{-1/2}$.

## 5. Window bound for the arrival at $r=1$ (re-proof of constructor A's E1)

**Lemma W.** [proved; the statement is constructor A's E1] Let $\gamma\ge32$, $\mu:=\gamma/8$, $r_0>1$, and let $\tau_1$ be the hitting time of $1$. For all $s,\eta>0$,
$$\mathbb P_{r_0}\big(\tau_1\in[s,s+\eta]\big)\ \le\ \frac2s\sqrt{\frac\mu{2\pi}}\,(\eta+\delta_0),\qquad \delta_0:=\frac1{\sqrt2(\mu-1)\sqrt{\mu-2}}.$$
For $\gamma\ge100$: $\sqrt{\mu/2\pi}=0.1410\sqrt\gamma$ and $\delta_0\le19\gamma^{-3/2}$.

*Proof.*
1. For $r\ge1$, Itô's formula shows that $Y:=R^2/2$ solves $dY=\delta\,dt+2\sqrt Y\,d\beta$ with $\delta=2-\gamma/4$. So up to the hitting time of $\frac12$, $Y$ is a squared Bessel process BESQ$^\delta$, and $\tau_1$ has the law of $T_{1/2}$ for BESQ$^\delta$ started at $y_0=r_0^2/2$.
2. For BESQ$^\delta$ with $\delta<2$ started at $y_0$, $T_0$ has the law of $y_0/(2G_\mu)$, where $G_\mu\sim\mathrm{Gamma}(\mu,1)$ and $\mu=1-\delta/2=\gamma/8$ (Göing-Jaeschke–Yor, Bernoulli 9 (2003)). By the strong Markov property at $T_{1/2}$, $T_0=T_{1/2}+S$ with $S$ independent of $T_{1/2}$ and $S\sim1/(4G_\mu)$.
3. **Density of $T_0$.** $f_{T_0}(u)=\frac1u\cdot\frac{g^\mu e^{-g}}{\Gamma(\mu)}$ with $g=y_0/(2u)$. By Stirling's lower bound $\Gamma(\mu)\ge\sqrt{2\pi/\mu}\,\mu^\mu e^{-\mu}$, this gives $f_{T_0}(u)\le\sqrt{\mu/2\pi}/u$.
4. **Concentration of $S$.** $\mathbb ES=\frac1{4(\mu-1)}$ and $\operatorname{Var}S=\frac1{16(\mu-1)^2(\mu-2)}$.
   - By Chebyshev, $\mathbb P(|S-\mathbb ES|<\sqrt2\,\mathrm{sd}(S))\ge\frac12$, and $\sqrt2\,\mathrm{sd}(S)\le\mathbb ES$ when $\mu\ge4$.
   - On the event $\{\tau_1\in[s,s+\eta],\ |S-\mathbb ES|<\sqrt2\,\mathrm{sd}(S)\}$, $T_0$ lies in a fixed interval $J\subset[s,\infty)$ of length $\eta+2\sqrt2\,\mathrm{sd}(S)=\eta+\delta_0$.
   - By independence, $\frac12\mathbb P(\tau_1\in[s,s+\eta])\le\mathbb P(T_0\in J)\le(\eta+\delta_0)\sqrt{\mu/2\pi}/s$. ∎

The additive error $\delta_0\approx16\gamma^{-3/2}$ is the fluctuation of the nearly deterministic delay $S\approx2/\gamma$. It is the reason the window argument of §6 costs only $\gamma^{1/4}$. It is also what blocks the same argument for targets deep in the annulus (§8).

## 6. The arrival half-integral

**Proposition A.** [proved] Let $\gamma\ge100$, $t\ge1$, $r_0>r_1$, and let $\tau:=\tau_{r_1}$ be the hitting time of $r_1$. Then
$$\mathbb E_{r_0}\big[(t-\tau)^{-1/2};\ \tau<t\big]\ \le\ 25\,\gamma^{1/4}.$$
Using only Lemmas H and E (not Lemma W), the left side is at most $\sqrt2+1.9\gamma^{1/2}$.

*Proof.*

**Case $r_1<r_0\le1$**, so $\tau=\sigma_{r_0}$. Split at $\tau=t-\frac12$.
- For $w\ge t-\frac12\ge\frac12$, Lemma H(b), Markov's inequality and Lemma E give $f_{r_0}(w)\le0.9\gamma\cdot\frac{\mathbb E_{r_0}\sigma}{w-1/(2\gamma)}\le\frac{0.9\cdot1.5\log\gamma}{0.495}\le2.73\log\gamma$.
- Hence the left side is $\le\sqrt2+\sqrt2\cdot2.73\log\gamma\le\sqrt2+3.9\log\gamma\le25\gamma^{1/4}$.

**Case $r_0>1$.** Then $\tau=\tau_1+\sigma'$, where $\sigma'$ is independent of $\tau_1$ and has density $f_1$ (strong Markov property at $\tau_1$). For $0<\lambda\le\frac18$ write
$$G(v):=\int_0^v(v-w)^{-1/2}f_1(w)\,dw\ \le\ \lambda^{-1/2}+g_\lambda(v),\qquad g_\lambda(v):=\int_{(v-\lambda)\vee0}^{v}(v-w)^{-1/2}f_1(w)\,dw,$$
with $G=g_\lambda=0$ on $(-\infty,0]$. By Fubini, the left side equals $\mathbb E[G(t-\tau_1)]\le\lambda^{-1/2}+\mathbb E[g_\lambda(t-\tau_1)]$.

Properties of $g_\lambda$, from $\int f_1=1$, $f_1\le0.9\gamma$ (Lemma H(c)) and Lemmas H(b), E:
- (g1) $\int_{\mathbb R}g_\lambda=2\sqrt\lambda$.
- (g2) $|g_\lambda(v+h)-g_\lambda(v)|\le0.9\gamma\int|k(y+h)-k(y)|\,dy\le3.6\gamma\sqrt h$, where $k(y)=y^{-1/2}\mathbf 1_{(0,\lambda)}(y)$. The $L^1$ modulus of continuity of $k$ is $4\sqrt h$ for $h\le\lambda$ and at most $4\sqrt\lambda$ otherwise.
- (g3) For $v\ge\frac38$: $g_\lambda(v)\le2\sqrt\lambda\sup_{w\ge1/4}f_1(w)\le2\sqrt\lambda\cdot\frac{0.9\cdot1.5\log\gamma}{1/4-1/(2\gamma)}\le11.1\sqrt\lambda\log\gamma$.

Split according to $v=t-\tau_1$:
- **$v\ge\frac38$:** the contribution is $\le11.1\sqrt\lambda\log\gamma$ by (g3).
- **$v\in(0,\frac38)$:** cover this range by windows $I_k=[k\varepsilon,(k+1)\varepsilon)$ with $\varepsilon:=\delta_0$.
  - On $I_k$, $g_\lambda\le\varepsilon^{-1}\int_{I_k}g_\lambda+3.6\gamma\sqrt\varepsilon$ by (g2).
  - The event $\{t-\tau_1\in I_k\}$ says that $\tau_1$ lies in an interval of length $\varepsilon$ starting at $s\ge t-\frac38-\varepsilon\ge0.62$. By Lemma W its probability is $\le\frac2{0.62}\cdot0.141\sqrt\gamma\cdot2\varepsilon\le0.91\sqrt\gamma\,\varepsilon$.
  - Summing over $k$, and using $\sum_k\mathbb P(t-\tau_1\in I_k)\le1$ for the oscillation term: the contribution is $\le0.91\sqrt\gamma\int g_\lambda+3.6\gamma\sqrt{\delta_0}\le1.82\sqrt\gamma\sqrt\lambda+3.6\sqrt{19}\,\gamma^{1/4}$.

Choose $\lambda=1/(1.82\sqrt\gamma)$, which is $\le1/8$. Then:
- $\lambda^{-1/2}+1.82\sqrt{\gamma\lambda}=2\sqrt{1.82}\,\gamma^{1/4}\le2.7\gamma^{1/4}$;
- $3.6\sqrt{19}\le15.7$;
- $11.1\sqrt\lambda\log\gamma\le8.3\gamma^{-1/4}\log\gamma\le3.9\gamma^{1/4}$, since $\gamma^{-1/2}\log\gamma\le0.461$ for $\gamma\ge100$.

The total is $\le22.3\gamma^{1/4}$.

**Unconditional version.**
- For $r_0>1$, the density of $\tau=\tau_1+\sigma'$ is $\int f_1(w-w_1)\,\mathbb P(\tau_1\in dw_1)\le0.9\gamma$.
- For $r_1<r_0\le1$, the density of $\sigma_{r_0}$ on $[\frac1{2\gamma},\infty)$ is $\le0.9\gamma$ by Lemma H(b).
- Split at $\tau=t-\frac12$. The contribution of $\tau\le t-\frac12$ is $\le\sqrt2$. The rest is at most $\sup\{\int_0^{1/2}v^{-1/2}h(v)\,dv:\ 0\le h\le0.9\gamma,\ \int h\le1\}=2\sqrt{0.9\gamma}\le1.9\sqrt\gamma$. ∎

## 7. Consequence: the radial density on the closed plateau is $O(\gamma^{1/4})$

Recall $D_t(r_0,r)=e^{H(r)}q_t(r_0,r)$ and, for a radial probability density $\rho_0$ with $\mu_0$ the law of $|X_0|$, $(P_t\rho_0)(x)=\frac1{2\pi}\int D_t(r_0,|x|)\,\mu_0(dr_0)$.

**Theorem P.** [proved; uses the paper's Proposition C, only for $|x|\le r_1/2$] Let $\gamma\ge100$, $t\ge1$, and let $\rho_0$ be a radial probability density on $\mathbb R^2$. Then
$$\sup_{|x|\le r_1}(P_t\rho_0)(x)\ \le\ 320+34\,\gamma^{1/4}.$$
Without Lemma W (that is, using only Lemmas H, E and Theorem K) the bound is $320+2.6\,\gamma^{1/2}$.

*Proof.*
1. **$|x|\le r_1/2$.** The paper's Proposition C with $\delta=r_1/2$ (so $\delta^{-2}=8$ and $t\ge\delta^2=\frac18$) gives $(P_t\rho_0)(x)\le40\cdot8=320$, for arbitrary $\rho_0$.
2. **$r:=|x|\in(r_1/2,r_1]$.** Split $\mu_0$ by the position of $r_0$:
   - **$r_0\le r_1/2$.** Since $H(r_0)=H(r)=H(0)$ and $q$ is symmetric, $D_t(r_0,r)=D_t(r,r_0)$. Here $D_t(r,r_0)/(2\pi)$ is the density at a point of radius $r_0\le r_1/2$ for the uniform distribution on the circle of radius $r$, so step 1 gives $D_t(r,r_0)\le2\pi\cdot320$. ($D$ is continuous, so point masses are reached by approximation with bounded densities.)
   - **$r_1/2<r_0\le r_1$.** By the off-diagonal remark after Theorem K, $D_t(r_0,r)=e^{H(0)}q_t(r_0,r)\le64+8\sqrt2\le76$.
   - **$r_0>r_1$.** Paths are continuous and $r<r_1<r_0$, so the strong Markov property at $\tau=\tau_{r_1}$ gives $D_t(r_0,r)=\mathbb E_{r_0}[D_{t-\tau}(r_1,r);\ \tau<t]$.
     - By Theorem K, Cauchy–Schwarz and AM–GM, $D_u(r_1,r)\le\sqrt{(16+4\sqrt2u^{-1/2})(64+8\sqrt2u^{-1/2})}\le40+8.5u^{-1/2}$.
     - Proposition A then gives $D_t(r_0,r)\le40+8.5\cdot25\gamma^{1/4}$.
3. **Conclusion.** Dividing by $2\pi$: $(P_t\rho_0)(x)\le\max\{320,\ 76/2\pi,\ (40+212.5\gamma^{1/4})/2\pi\}\le320+34\gamma^{1/4}$.
   - Unconditional version: $(40+8.5(\sqrt2+1.9\sqrt\gamma))/2\pi\le8.3+2.6\sqrt\gamma$. ∎

**Remarks.**
- **Comparison with the paper.** The paper proves $\gamma^{1/4}\lesssim\sup_{t\ge1}\|P_t\|^{\rm rad}_{1\to\infty}\lesssim\gamma$; the upper bound is (eq:CL), from KNRY Theorem 3.1. Theorem P gives the sharp order $\gamma^{1/4}$ for the radial density on the closed plateau $\overline{B_{r_1}}$, uniformly in $t\ge1$. Even its unconditional form, $O(\gamma^{1/2})$, improves the linear bound there.
- **Where the lower bound lives.** The lower bound of Theorem A(ii) averages over the annulus $\mathcal D_{\rm rad}=\{r_1-\rho_-<|x|<r_1+\rho_+\}$, of width about $T^{1/2}\gamma^{-1/4}$, which straddles the rim. So Theorem P matches its order, but by itself it does not bound the outer half of $\mathcal D_{\rm rad}$. That half is treated in §8.
- **What is actually used about the arrivals.** Only two inputs:
  - the density of the passage from $r=1$ to the rim is $O(\gamma)$ (Lemma H);
  - the arrival time at $r=1$ is spread on the scale $\gamma^{-1/2}$, up to an additive error $O(\gamma^{-3/2})$ (Lemma W).
  
  The exponent $1/4$ comes from balancing the near-singular part $\lambda^{-1/2}$ against $\sqrt{\gamma\lambda}$. This is the same balance as in the heuristic model in the paper's section on open problems, where the ring peak is $c_{\rm rad}\gamma^{1/4}T^{-1/2}$ with $F(\tau)=\int\phi(\tau-v)v^{-1/2}dv$.
- **Time dependence.** The proof does not give the decay $T^{-1/2}$ of $\sup_{t\ge T}$ predicted by the paper's Conjecture (rates), because the oscillation term $3.6\gamma\sqrt{\delta_0}$ does not decay in $T$. Only $\sup_{t\ge T}\le320+34\gamma^{1/4}$ is claimed.

## 8. Targets outside the plateau

### 8.1 Reduction to inward pairs [proved]

$H$ is nonincreasing and $q$ is symmetric, so for $r\ge r_0$,
$$D_t(r_0,r)=e^{H(r)}q_t(r_0,r)\le e^{H(r_0)}q_t(r,r_0)=D_t(r,r_0).$$
Hence $\sup_{r_0,r}D_t=\sup_{r\le r_0}D_t(r_0,r)$, and Theorem P covers every pair with $r\le r_1$. For a target $r>r_1$ only starts $r_0\ge r$ matter. For those, continuity of paths gives the first-passage decomposition at the target level:
$$D_t(r_0,r)=\mathbb E_{r_0}\big[D_{t-\tau_r}(r,r);\ \tau_r<t\big].\tag{8.1}$$
Two inputs are needed: the on-diagonal kernel at the target, and the law of the arrival time $\tau_r$ at the target.

### 8.2 The boundary layer $r_1<r\le r_1+K\gamma^{-1/2}$ [proved]

Fix $K\ge0$ and put $a_K:=r_1+K\gamma^{-1/2}$. By $|H'(r)|\le\gamma(r-r_1)$ (Lemma H, step 2), $H\ge H(0)-K^2/2$ on $(0,a_K]$.

**Theorem K′.** [proved] For $0<x\le a_K$ and $u>0$: $e^{H(0)}q_u(x,x)\le e^{K^2/2}\big(\frac8{x^2}+\frac4{x\sqrt u}\big)$.

*Proof.*
- On $(0,x]$ we have $m(y)\ge e^{H(0)-K^2/2}y$, so $s(x)-s(y)\le e^{-H(0)+K^2/2}\log(x/y)$.
- Hence the $s$-ball of radius $\rho=e^{-H(0)+K^2/2}\tilde\rho$ around $x$ contains $(xe^{-\tilde\rho},x]$, whose $m$-mass is $\ge e^{H(0)-K^2/2}\,\frac{x^2}2(1-e^{-2\tilde\rho})$.
- Lemma R2 and the optimization in Theorem K ($\tilde\rho=\sqrt u/x$) give the claim. ∎

This replaces the remark on points just outside the rim in §3 (ledger row B-K′).

**Lemma H$_a$.** [proved] Let $\gamma\ge100$, $K\gamma^{-1/2}\le0.1$, $a\in[r_1,a_K]$, and let $f^{(a)}_x$ be the density of the hitting time $\tau_a$ of $a$ from $x>a$. Then (4.1) holds with $r_1$ replaced by $a$. Moreover:
- (a) $\sup_{x>a}f^{(a)}_x(\frac1{2\gamma})\le1.25e^{K^2/2}\gamma$;
- (b) $f^{(a)}_x(t)\le1.25e^{K^2/2}\gamma\,\mathbb P_x(\tau_a>t-\frac1{2\gamma})$ for $t\ge\frac1{2\gamma}$;
- (c) $f^{(a)}_1(t)\le1.25e^{K^2/2}\gamma$ for all $t>0$;
- (d) $\mathbb E_x\tau_a\le\mathbb E_x\sigma\le1.5\log\gamma/\gamma$ for $a<x\le1$.

*Proof.*
- Step 1 of Lemma H uses only $V\ge-(\gamma/2+1)$, which holds on $(a,\infty)\subset(r_1,\infty)$.
- **Prefactor.** Put $d=x-a$ and $e=a-r_1\le K\gamma^{-1/2}$. Then $\frac12\log\frac{m(a)}{m(x)}\le\frac12\int_a^x\gamma(w-r_1)\,dw=\frac\gamma4d(d+2e)$.
- **(a)** At $t=\frac1{2\gamma}$ the total exponent is $\frac\gamma4(2ed-d^2)\le\frac{\gamma e^2}2-\frac{\gamma d^2}8\le\frac{K^2}2-\frac{\gamma d^2}8$, using $2ed\le2e^2+d^2/2$. With $\max_dd\,e^{-\gamma d^2/8}=2e^{-1/2}\gamma^{-1/2}$ this gives $\frac{(2\gamma)^{3/2}}{2\sqrt\pi}\cdot2e^{-1/2}\gamma^{-1/2}\cdot e^{1/4+1/(2\gamma)}e^{K^2/2}\le1.25e^{K^2/2}\gamma$.
- **(b)** Markov property, as in Lemma H.
- **(c)** For $t<\frac1{2\gamma}$: $d=1-a\ge0.19$, and both $e^{(\gamma/2+1)t}$ and $t^{-3/2}e^{-d^2/(4t)}$ increase on $(0,\frac1{2\gamma}]$ (since $\frac1{2\gamma}\le d^2/6$). So $f^{(a)}_1(t)$ is at most the value at $t=\frac1{2\gamma}$ bounded in (a). For $t\ge\frac1{2\gamma}$ use (b).
- **(d)** Paths from $x>a$ reach $a$ before $r_1$; then apply Lemma E. ∎

**Proposition A$_a$.** [proved] Under the assumptions of Lemma H$_a$, for $t\ge1$ and $r_0>a$: $\mathbb E_{r_0}[(t-\tau_a)^{-1/2};\ \tau_a<t]\le30e^{K^2/2}\gamma^{1/4}$.

*Proof.* Repeat the proof of Proposition A with $0.9\gamma$ replaced by $1.25e^{K^2/2}\gamma$:
- the oscillation term becomes $5e^{K^2/2}\gamma\sqrt{\delta_0}\le21.8e^{K^2/2}\gamma^{1/4}$;
- (g3) becomes $15.4e^{K^2/2}\sqrt\lambda\log\gamma\le5.3e^{K^2/2}\gamma^{1/4}$;
- the main term $2.7\gamma^{1/4}$ is unchanged, since it uses only (g1) and Lemma W;
- the case $r_0\le1$ gives $\sqrt2+5.4e^{K^2/2}\log\gamma$.

The total is $\le(2.7+27.1e^{K^2/2})\gamma^{1/4}$. ∎

**Theorem P′ (plateau and boundary layer).** [proved] Let $\gamma\ge100$, $K\ge0$ with $K\gamma^{-1/2}\le0.1$, $t\ge1$, and let $\rho_0$ be a radial probability density. Then
$$\sup_{|x|\le r_1+K\gamma^{-1/2}}(P_t\rho_0)(x)\ \le\ 320+3e^{K^2/2}+(34+28e^{K^2})\,\gamma^{1/4}.$$

*Proof.* For $|x|\le r_1$ this is Theorem P. Let $r=|x|\in(r_1,a_K]$ and split $\mu_0$:
- **$r_0\ge r$.** Use (8.1). By Theorem K′ and $r\ge r_1$, $D_u(r,r)\le e^{H(0)}q_u(r,r)\le e^{K^2/2}(16+4\sqrt2u^{-1/2})$. Proposition A$_a$ with $a=r$ then gives $D_t(r_0,r)\le16e^{K^2/2}+170e^{K^2}\gamma^{1/4}$.
- **$r_0<r$.** By 8.1, $D_t(r_0,r)\le D_t(r,r_0)$. Here the target $r_0$ is either $\le r_1$ (Theorem P) or in $(r_1,r)$ (previous item).

Divide by $2\pi$. ∎

So the radial density is $O(\gamma^{1/4})$, uniformly in $t\ge1$, on every disk $|x|\le r_1+K\gamma^{-1/2}$, with constants depending only on $K$.

**Corollary LB (the plateau supremum has exact order $\gamma^{1/4}$).** [proved; uses Steps 1–3 of the paper's proof of Theorem A, with $\rho_+$ changed, and Theorem P′ with $K=2$] Let $\gamma\ge4\cdot10^{20}$ and $1\le T\le10^{-4}\gamma^{1/2}$. Then there are bounded, compactly supported radial probability densities $\rho_0$ with
$$\sup_{|x|<r_1}(P_T\rho_0)(x)\ \ge\ 2\cdot10^{-3}\,\gamma^{1/4}\,T^{-1/2}.$$
With Theorem P, for radial data the supremum of $\rho$ over $t\ge1$ and the open plateau $B_{r_1}$ is unbounded in $\gamma$ and of exact order $\gamma^{1/4}$. The paper states (after Proposition C) that it does not prove this unboundedness. Its numerics show that the plateau supremum agrees with the global one to 0.1%.

*Proof.* Use the notation of the paper's proof of Theorem A: $w=12T\gamma^{-1/2}$, $\rho_-=7\sqrt w$, $m=T-w/2$, $s=T-\tau_1\in[0.1w,0.9w]$ on $\{|\tau_1-m|\le0.4w\}$.
1. **Capture with a thin outer margin.** Apply the paper's Lemma capture(a) with $\rho_+':=2\gamma^{-1/2}$ in place of $\sqrt w$. Then $\mu'=0.8534\gamma^{1/2}-\sqrt2\ge8532$, and $s\ge0.1w\ge1.2\gamma^{-1/2}\ge0.6/\mu'$. The three error terms are $\le2e^{-57}$ (by (N3)), at most $\frac12e^{-320}$, and $e^{-\mu'\rho_+'/2}\le e^{-0.8532}\le0.4261$.
   - Together with Lemma capture(b) (error $\le0.066563$, as in the paper), $\mathbb P(X^z_s\notin D'')\le0.4927$ for $|z|=1$, where $D'':=\{r_1-7\sqrt w<|x|<r_1+2\gamma^{-1/2}\}$.
   - The paper's Step 3 with (eq:P1) gives $\mathbb P(X^y_T\in D'')\ge(1-0.34723)(1-0.4927)\ge0.3311$ for $|y|=R_0$.
   - $D''$ is open, so lower semicontinuity (paper, Lemma rep(d)–(e)) gives $\delta>0$ such that this holds, with $0.331$, whenever $||y|-R_0|<\delta$.
   - Let $\rho_0$ be the normalized indicator of that thin annulus.
2. **Little mass in the layer.** By Theorem P′ with $K=2$, $P_T\rho_0\le342.2+1562.7\gamma^{1/4}$ on $r_1<|x|<r_1+2\gamma^{-1/2}$, a region of area $\le8.89\gamma^{-1/2}$. So its mass is $\le13893\gamma^{-1/4}+3043\gamma^{-1/2}\le0.0983$ for $\gamma\ge4\cdot10^{20}$.
3. **Mass on the plateau strip.** The strip $\{r_1-7\sqrt w<|x|<r_1\}$ carries mass $\ge0.331-0.0983\ge0.232$, and its area is $\le2\pi r_1\cdot7\sqrt w\le107.8\,T^{1/2}\gamma^{-1/4}$. Hence $\sup_{|x|<r_1}P_T\rho_0\ge0.232/(107.8\,T^{1/2}\gamma^{-1/4})\ge2.1\cdot10^{-3}\gamma^{1/4}T^{-1/2}$. ∎

The threshold $4\cdot10^{20}$ only reflects the crude factor $e^{K^2}$ in Theorem P′. The order $\gamma^{1/4}$ is the content.

### 8.3 Beyond the boundary layer: the in-transit mass and the missing estimate

Let $a=r>a_K$ and $r_0>a$. Write $\Delta_a:=H(0)-H(a)$; on the annulus $\Delta_a\ge0.42\gamma(a-r_1)^2$.

**Heuristic picture** [sketch]. In (8.1), $D_u(a,a)$ has two parts.
- **In transit.** A particle at $a$ is swept inward with speed $|b(a)|\ge\kappa(a-r_1)-\sqrt2$, so $D_u(a,a)\approx k_a(u):=(a\sqrt{4\pi u})^{-1}e^{-b(a)^2u/4}$. This kernel has $\int k_a=1/(a|b(a)|)\lesssim\gamma^{-1/2}/K$ and lives on the time scale $b(a)^{-2}$.
- **Returned.** Mass that reaches the plateau and diffuses back is weighted by $e^{-\Delta_a}$. This part is negligible once $a-r_1\gg\sqrt{\log\gamma/\gamma}$.

So $D_t(r_0,a)=O(1)$ in the transit regime exactly when the density of $\tau_a$ near $t$, at time resolution $b(a)^{-2}\approx\gamma^{-2}(a-r_1)^{-2}$, is $O(\gamma^{1/2})$.

**What is available.** For $r_0>1$, $\tau_a=\tau_1+\sigma_{1\to a}$, with the passage $\sigma_{1\to a}$ independent of $\tau_1$.
- Lemma W controls $\tau_1$ only at resolution $\ge\delta_0\approx16\gamma^{-3/2}$. That is finer than $b(a)^{-2}$ only when $a-r_1\lesssim\gamma^{-1/4}$.
- The passage $\sigma_{1\to a}$ is nearly deterministic. In the annulus, $z=R^2$ is a CIR process, $dz=(4+\gamma/2-\gamma z)\,dt+2\sqrt{2z}\,d\beta$, and its spread is about $\gamma^{-3/2}/(a-r_1)$. So it does not smooth $\tau_1$ below the scale $\gamma^{-3/2}$.

This is why the window argument of §6 stops working deep in the annulus.

**The exact missing estimates.**
- **(F) Lemma F** [conjecture; reduced below, in version 3, to the Bessel bound (F2) in the region $x>2(\mu+1)$]. There is an absolute $C_F$ such that for $\gamma\ge100$, every $y_0>\frac12$ and every $s>0$,
$$s\,f_{T_{1/2}}(s;y_0)\le C_F\,\gamma^{1/2},$$
  where $f_{T_{1/2}}(\cdot;y_0)$ is the density of the hitting time of $\frac12$ by BESQ$^{2-\gamma/4}$ from $y_0$, that is, of $\tau_1$ from $r_0=\sqrt{2y_0}$. This is a local limit version of Lemma W: Lemma W is its integrated form, with the additive error $\delta_0$.
  - For $r_0>1$ and $s\ge\frac12$, split the convolution $\tau_a=\tau_1+\sigma_{1\to a}$ at $\sigma_{1\to a}=s/2$. The part $\sigma\le s/2$ is $\le\sup_{w\ge s/2}f_{\tau_1}(w)\le4C_F\sqrt\gamma$ by (F). The part $\sigma>s/2$ is $\le\sup_{v\ge1/4}f_{\sigma_{1\to a}}(v)$, which is (L)(iii) with $r_0=1$.
  - So (F) and (L)(iii) give a density bound $\lesssim\sqrt\gamma$ on $[\frac12,\infty)$ for $\tau_a$, for every level $a\in(r_1,1]$ and every $r_0>1$.
- **(L) Local estimates at the target** [(i) proved; (ii) and (iii) conjecture, expected to be routine]. For $a\ge a_K$ put $a':=(r_1+a)/2$. Split $D_u(a,a)=D^{\rm tr}_u+D^{\rm ret}_u$, where $D^{\rm tr}_u:=e^{H(a)}q^{(a')}_u(a,a)$ uses the kernel of the process killed at $a'$, and $D^{\rm ret}_u$ is the rest (paths that reach $a'$ and come back). The conjecture is:
  - (i) $\int_0^\infty D^{\rm tr}_u\,du\lesssim1/(a|b(a)|)$; **this item is proved below**;
  - (ii) $D^{\rm ret}_u\lesssim e^{-c\Delta_a}(1+u^{-1/2})$;
  - (iii) for $r_0\in(a,1]$, the density of $\tau_a$ on $[\frac14,\infty)$ is $\lesssim\sqrt\gamma$ (it is probably exponentially small there, since $\mathbb E\tau_a\lesssim\log\gamma/\gamma$).

  **Proof of (L)(i)** [proved].
  - The process killed at $a'$ is transient, and $s(\infty)=\infty$. So its Green function with respect to $m$ is $G(x,y)=s(x\wedge y)-s(a')$, and $\int_0^\infty D^{\rm tr}_u\,du=e^{H(a)}(s(a)-s(a'))=\int_{a'}^a\frac1ze^{-(H(z)-H(a))}dz$.
  - $H(z)-H(a)\ge h_*(a-z)$ with $h_*:=\min_{[a',a]}|H'|$, so the integral is $\le1/(a'h_*)$.
  - For $a\le1$: $|H'|$ increases on the annulus, so $h_*=|H'(a')|\ge0.854\gamma(a'-r_1)=0.427\gamma(a-r_1)$. Hence $\int D^{\rm tr}\le3.31/(\gamma(a-r_1))\le3.31/(K\sqrt\gamma)$.
  - For $a\ge1$: $h_*\ge\gamma\min\{0.134,\ 1/(4a)\}$ and $a'\ge\max\{0.854,\ a/2\}$, so $\int D^{\rm tr}\le9/\gamma$. ∎
  - [numerical] `code_B/transit_green.py` (output `transit_green_out.txt`) computes the integral exactly for $\gamma=10^2,\dots,10^5$. The maxima of $\gamma(a-r_1)\int D^{\rm tr}$ on the annulus are $1.32$–$1.55$ (claimed bound $3.31$), and the maxima of $\gamma\int D^{\rm tr}$ for $1\le a\le10^3$ are $4.0$–$4.5$ (claimed bound $9$).
  
  Items (ii) and (iii) are statements about the process started near the target. They are of the same kind as Lemmas H and E, but they need the ground-state transform with the **full** potential $V=b^2/4+b'/2$ rather than the crude bound $V\ge-(\gamma/2+1)$. (For constant drift the transform is exact: $\sqrt{m(a)/m(x)}\,e^{-Vt}e^{-d^2/4t}=e^{-(d-|b|t)^2/4t}$.) The crude bound loses $e^{\gamma(a-r_1)^2/2}$, which is harmless inside the boundary layer (Lemma H$_a$) and fatal outside it.

**Conditional statement** [sketch]. Assume (F) and (L), and let $a>a_K$, $r_0>a$, $t\ge1$.
- By (F) and (L)(iii) for $r_0>1$ (see the split above), or by (L)(iii) alone for $r_0\le1$, the density of $\tau_a$ on $[\frac12,\infty)$ is $\le A:=C\sqrt\gamma$.
- **In-transit part of (8.1).** By (L)(i) it is $\le A\int D^{\rm tr}+\sup_{u\ge1/2}D^{\rm tr}_u\le3A\int D^{\rm tr}\lesssim\sqrt\gamma\cdot\frac{3.31}{K\sqrt\gamma}\lesssim K^{-1}$ on the annulus, and $\lesssim\gamma^{-1/2}$ for $a\ge1$. Here $\sup_{u\ge1/2}D^{\rm tr}_u\le2\int_0^{1/2}D^{\rm tr}_u\,du$ because $u\mapsto q^{(a')}_u(a,a)$ is nonincreasing (the spectral argument of Lemma R2, step 1, for the killed semigroup).
- **Returned part.** By (L)(ii) it is $\lesssim e^{-c\Delta_a}\big(1+\mathbb E[(t-\tau_a)^{-1/2};\tau_a<t]\big)$. The density bound $A$ gives $\mathbb E[(t-\tau_a)^{-1/2};\tau_a<t]\le\sqrt2+2\sqrt A\lesssim\gamma^{1/4}$, exactly as in the unconditional part of Proposition A.

So $D_t(r_0,a)\lesssim1+\gamma^{1/4}$ beyond $a_K$. Together with Theorem P′ (say $K=2$) and §8.1:
$$\sup_{t\ge1}\|P_t\|^{\rm rad}_{1\to\infty}\ \lesssim\ \gamma^{1/4}\qquad\text{[conditional on (F) and (L)]},$$
which with Theorem A(ii) of the paper would give the sharp order $\gamma^{1/4}$.

**Numerical evidence for (F)** [numerical] (`code_B/hitting_checks.py` part 3 and `code_B/lemmaF_check.py`; outputs `hitting_checks_out3.txt`, `lemmaF_out.txt`, `lemmaF_out_1e4_b.txt`).
- Method: numerical Laplace inversion of $\mathbb Ee^{-\lambda T_{1/2}}=(y_0/y_1)^{\mu/2}K_\mu(\sqrt{2\lambda y_0})/K_\mu(\sqrt{2\lambda y_1})$, with $\mu=\gamma/8$ and $y_1=\frac12$. The start is $y_0=\frac12+(\gamma/4-2)T$, so that $\mathbb ET_{1/2}=T$. The maximum of $sf(s)$ is taken over 21 points (9 for $\gamma=10^4$) within 2.5 standard deviations of $T$.
- Talbot's method (30 digits) is used for $\gamma\le1000$. For $\gamma=10^4$ (order $\mu=1250$) it returns garbage at 30, 50 and 80 digits, because the transform has poles at $|\lambda|\sim\mu^2$, so de Hoog's method (40 digits) is used there. The two methods agree at $\gamma=1000$, $s=T=1$ (0.1401).

| γ | γT = 0.5 | 1 | 2 | 5 | 20 | 50 | 100 | 1000 | 10⁴ |
|---|---|---|---|---|---|---|---|---|---|
| 100 | 0.048 | 0.062 | 0.078 | 0.101 | 0.126 | — | 0.137 | — | — |
| 1000 | 0.047 | 0.063 | 0.081 | 0.104 | — | 0.135 | — | 0.140 | — |
| 10⁴ | — | — | — | — | — | — | 0.138 | — | 0.141 |

  (entries: $\max_s s\,f(s;y_0)/\gamma^{1/2}$; — means not computed)
- The values increase with $\gamma T$ towards the Gaussian (local CLT) value $1/(2\sqrt2\sqrt{2\pi})=0.1410$ and stay below it. At fixed $\gamma T$ they barely depend on $\gamma$. So (F) holds numerically with $C_F\approx0.141$, and the worst case is the regime $\gamma T\gg1$ that Lemma W already sees.
- The de Hoog runs for $\gamma=10^4$ at $\gamma T=1$ and $5$ did not finish within their 900 s limit, so that row covers only $\gamma T\ge100$. At small $T$ the inversion needs the transform at large $|\lambda|$, where the Bessel evaluations of order $1250$ are slow.

**Reduction of (F) to one bound for an explicit density** (version 3). Steps 1, 2 and 4 are [proved], and Step 3 is half [proved], half [numerical]. Let $Y$ be BESQ$^{2-2\mu}$ ($\mu=\gamma/8$), $T=T_{1/2}$, $f(s)=f_T(s;y_0)$, and $f_y(h)$ the density of $T$ from $y$.
- Let $p_t(x,y)$ be the density in $dy$ of $Y_t$ on $\{T_0>t\}$ ($Y$ absorbed at $0$). It is
$$p_t(x,y)=\frac1{2t}\Big(\frac xy\Big)^{\mu/2}e^{-(x+y)/2t}I_\mu\Big(\frac{\sqrt{xy}}t\Big)$$
  (Revuz–Yor, Ch. XI: the BESQ density with index $-\mu$, absorbed at $0$). Scaling gives $p_t(x,y)=t^{-1}p_1(x/t,y/t)$.
  - Check [numerical]: $\int p_1(x,y)\,dy$ agrees with $\mathbb P(T_0>1)=\mathbb P(\mathrm{Gamma}_\mu<x/2)$ to 7 digits (`code_B/besq_density_sup.py`).
- **Step 1 (Markov at time $s-h$).** For $0<h<s$,
$$f(s)=\int_{1/2}^\infty p^{\rm kill}_{s-h}(y_0,y)\,f_y(h)\,dy\le\sup_{y\ge1/2}p_{s-h}(y_0,y)\cdot\Phi'(h),\qquad\Phi'(h):=\int_{1/2}^\infty f_y(h)\,dy .$$
  Here $p^{\rm kill}$ is the density of the process killed at $\frac12$, and $p^{\rm kill}\le p$.
- **Step 2 (flux identity).**
  - $u(h,y)=\mathbb P_y(T\le h)$ solves $\partial_hu=2yu_{yy}+(2-2\mu)u_y$ with $u(h,\frac12)=1$. Integrating by parts in $y$ gives
$$\Phi'(h)=2\mu+|\partial_yu(h,\tfrac12+)|.$$
  - Compare with BESQ$^0$ driven by the same Brownian motion; Yamada–Watanabe comparison gives $T\le T^{(0)}$. BESQ$^0$ is the time change $Y=B(\int_0^\cdot4Y)$, and $\int_0^h4Y\ge2h$ on $\{T^{(0)}>h\}$. So $\mathbb P_y(T>h)\le\mathbb P(T^B_{1/2}>2h)\le(y-\frac12)/\sqrt{\pi h}$, and therefore $\Phi'(h)\le2\mu+(\pi h)^{-1/2}$.
- **Step 3, (F2):** $\sup_{x,y>0}p_1(x,y)\le C_2\mu^{-1/2}$ and $\sup_xp_1(x,y)\le C_2'y^{-1/2}$.
  - [proved] for $x\le2(\mu+1)$, with the sharp constant $C_2=1/(2\sqrt{2\pi})$.
    - Termwise, $\Gamma(k+\mu+1)\ge\Gamma(\mu+1)(\mu+1)^k$ gives $I_\mu(z)\le(z/2)^\mu e^{z^2/4(\mu+1)}/\Gamma(\mu+1)$.
    - Hence $p_1(x,y)\le\frac12(x/2)^\mu e^{-x/2}e^{-\frac y2(1-\frac x{2(\mu+1)})}/\Gamma(\mu+1)\le\frac12\mu^\mu e^{-\mu}/\Gamma(\mu+1)\le1/(2\sqrt{2\pi\mu})$, using Stirling.
    - The bound is approached at $x=2\mu$, $y\to0$.
  - [numerical] for $x>2(\mu+1)$: $\sqrt\mu\sup p_1=0.190,\ 0.198,\ 0.1985,\ 0.1995$ for $\mu=12.5,\ 125,\ 1250,\ 12500$, all below $1/(2\sqrt{2\pi})=0.19947$. Also $\sup\sqrt y\,p_1\le0.197$ ($C_2'$). (`besq_density_sup.py` uses the Debye expansion of $\log I_\mu$, checked against mpmath to $10^{-6}$ or better.)
- **Step 4 (conclusion).**
  - For $s\ge2/\mu$, take $h=1/\mu$ and use the first bound of (F2): $s f(s)\le\frac{C_2}{1-1/(\mu s)}(2\sqrt\mu+\pi^{-1/2})$.
  - For $s\le2/\mu$, take $h=s/2$ and use the second bound, which gives $\sup_{y\ge1/2}p_t(y_0,\cdot)\le C_2'\sqrt{2/t}$. Then $sf(s)\le4C_2'\sqrt{2\mu}+2C_2'\sqrt{2/\pi}$.
  - So (F2) implies Lemma F, with $C_F\le0.43$ for $\gamma\ge100$.
  - As $\mu s\to\infty$, the bound is $2C_2\sqrt\mu(1+o(1))=(C_2/\sqrt2)\sqrt\gamma=0.1410\sqrt\gamma$. This is exactly the constant in the table above, so the reduction is lossless.

So the **exact missing estimate for (F)** is a uniform bound on the Bessel function $I_\mu$ in the region $x>2(\mu+1)$ of (F2): $p_1(x,y)\le1/(2\sqrt{2\pi\mu})$. This corresponds to early times $t<y_0/(2\mu+2)$, which straddle the typical hitting time. Olver's uniform expansion of $I_\mu(\mu w)$ with explicit error bounds should give it with a constant $(1+O(\mu^{-1}))/(2\sqrt{2\pi})$, which is all that Lemma F needs; I did not carry this out.

## 9. Problem `prob:delay`

**Setting.**
- KNRY's Theorem 1.1 (the half-time bound $\tau_C\lesssim L^2/\gamma+\log\gamma$ whose sharpness is N178) assumes radially symmetric data. It uses the linear Fokker–Planck flow through the comparison principles of KNRY §4 and Theorem 6.2.
- In the proof of Theorem 6.2, $\log\gamma$ enters only through $t_{13}=c^{-1}\log(Q_1/Z^\sigma)\le c^{-1}\log(\gamma^2/\sigma)$. The factor $\gamma^2$ in $Q_1$ comes from the factor $\gamma$ in (eq:CL).
- The paper's Remark `rem:route` notes that $Q_1$ may be replaced by $Q_1'=\frac\pi2K_*^2\|f_0e^H\|_1^2e^{-H(0)}$ whenever $K_*$ bounds $\rho/\|\rho_0\|_1$ on $\overline{B_{r_1}}$ for $t\ge1$. Only the closed plateau enters, because $I_1$ is an integral over $B_{r_1}$ of $|f-\tilde f(r_1)|^2e^H$ with $f=\rho e^{-H}$.

**Corollary D.** [proved, granting the statement of Remark `rem:route` that the argument of KNRY §6 runs with any $Q_1'\ge\sup_{t\ge1}I_1(t)$] For radial data and $\gamma\ge100$,
$$I_1(t)\le\tfrac\pi2(320+34\gamma^{1/4})^2\|\rho_0\|_1^2e^{-H(0)}\qquad(t\ge1).$$
So for radial data the route of Remark 6.3 gives the delay
$$t_{13}'\le c^{-1}\big(\tfrac12\log\gamma+\log\sigma^{-1}+C\big).$$
This is one quarter of the coefficient of $\log\gamma$ in KNRY's $t_{13}$, and one half of the coefficient that the paper's Remark `rem:route` shows to be the best possible for general data.

*Proof.* On $\overline{B_{r_1}}$, both $f=\rho e^{-H(0)}$ and its rim average $\tilde f(r_1)$ lie in $[0,(320+34\gamma^{1/4})\|\rho_0\|_1e^{-H(0)}]$ by Theorem P. Integrate $|f-\tilde f(r_1)|^2e^{H(0)}$ over $B_{r_1}$, which has area $\pi/2$. ∎

**Comments.**
- Corollary D does not remove $\log\gamma$, so Problem `prob:delay` remains open.
- Within this route the result is optimal in order. The paper's item (g) reports $\max_tI_1(t)\approx(0.0015\text{–}0.0074)\gamma^{1/2}$ times the normalization for ring data and $\gamma=10^3$–$10^6$. Corollary D proves the matching upper bound $O(\gamma^{1/2})$, uniformly in $t\ge1$, for all radial data. So the $I_1$ route cannot give a delay better than $\frac1{2c}\log\gamma$ for radial data [numerical lower side, from the paper].
- A $\gamma$-free delay would need an argument that does not pass through $\sup_tI_1$, for example one that uses the time-integrated smallness of $I_1$. By Theorem P and Proposition A, $I_1$ is large only for times of order $\gamma^{-1/2}$ after each arrival burst. This is a direction, not a result.

## 10. Openness re-check (2026-12-09)

Web searches on 2026-12-09 looked for work after 2026-12-06. They covered the KNRY flat-top potential and $L^1\to L^\infty$ bounds, the chemotactic half-time bound and its $\log\gamma$ term, and works citing KNRY (arXiv:2004.06441, J. Eur. Math. Soc. 25 (2023)). They found:
- KNRY itself;
- the one-dimensional companion (arXiv:2103.14623);
- a 2026 paper on reaction enhancement by flux-limited chemotaxis (J. Math. Biol., published spring 2026), which treats a different model and builds on KNRY;
- an unrelated Keller–Segel preprint (arXiv:2512.17772).

No work after 2026-12-06 on the γ-dependence of the radial kernel, on Problem `prob:kernel`, on the global radial rate, or on Problem `prob:delay` was found. As far as these searches show:
- the global radial rate $\gamma^{1/4}$ (Conjecture `conj:rates`, radial part) and Problem `prob:delay` remain open;
- Problem `prob:kernel` is solved here, pending audit;
- the plateau and boundary-layer bound (Theorems P and P′) is new.

## 11. Claims ledger (version 3)

| id | claim | tag |
|---|---|---|
| B-R1 | resistance inequality $|f(x)-f(y)|^2\le|s(x)-s(y)|\mathcal E(f)$ | [proved] |
| B-R2 | $q_{2t}(x,x)\le\max\{4/m(B_s(x,\rho)),2\rho/t\}$ | [proved] (standard facts D1–D2) |
| B-K | **Problem prob:kernel:** $e^{H(0)}q_u(r_1,r_1)\le16+4\sqrt2u^{-1/2}$ for all $u,\gamma>0$; $e^{H(0)}q_u(x,x)\le8x^{-2}+4x^{-1}u^{-1/2}$ for $x\le r_1$ | [proved] |
| B-K′ | Theorem K′: the same with factor $e^{K^2/2}$ for $x\le r_1+K\gamma^{-1/2}$ | [proved] (§8.2; supersedes the §3 remark) |
| B-V | $V=b^2/4+b'/2\ge-(\gamma/2+1)$ on $(r_1,\infty)$ | [proved] |
| B-H | Lemma H: Girsanov bound (4.1) for the hitting density of the rim; $\sup_xf_x(\frac1{2\gamma})\le0.9\gamma$; $f_1\le0.9\gamma$ | [proved] ($\gamma\ge35$) |
| B-E | Lemma E: $\mathbb E_x\sigma\le1.5\log\gamma/\gamma$ for $x\le1$ | [proved] ($\gamma\ge100$) |
| B-W | Lemma W (= constructor A's E1), re-proved via $T_0=T_{1/2}+S$, Stirling and Chebyshev | [proved] ($\gamma\ge32$; uses the Göing-Jaeschke–Yor law of $T_0$) |
| B-A | Proposition A: $\mathbb E_{r_0}[(t-\tau_{r_1})^{-1/2};\tau_{r_1}<t]\le25\gamma^{1/4}$ for $t\ge1$; without Lemma W, $\le\sqrt2+1.9\gamma^{1/2}$ | [proved] ($\gamma\ge100$) |
| B-P | **Theorem P:** $\sup_{|x|\le r_1}P_t\rho_0\le320+34\gamma^{1/4}$ for radial probability densities and $t\ge1$; unconditional form $320+2.6\gamma^{1/2}$ | [proved] (uses the paper's Proposition C for $|x|\le r_1/2$) |
| B-P′ | Theorem P′: $\sup_{|x|\le r_1+K\gamma^{-1/2}}P_t\rho_0\le320+3e^{K^2/2}+(34+28e^{K^2})\gamma^{1/4}$ (via Lemma H$_a$, Proposition A$_a$) | [proved] ($\gamma\ge100$, $K\gamma^{-1/2}\le0.1$) |
| B-LB | Corollary LB: $\sup_{|x|<r_1}P_T\rho_0\ge2\cdot10^{-3}\gamma^{1/4}T^{-1/2}$ for suitable radial data, $\gamma\ge4\cdot10^{20}$, $1\le T\le10^{-4}\gamma^{1/2}$; with B-P, the plateau rate is exactly $\gamma^{1/4}$ | [proved] (uses the paper's Lemma capture and Steps 1–3 of Theorem A, and B-P′) |
| B-red | reduction to inward pairs and the decomposition (8.1) | [proved] |
| B-F | Lemma F: $s\,f_{T_{1/2}}(s;y_0)\le C_F\gamma^{1/2}$ for BESQ$^{2-\gamma/4}$ | [conjecture]; [numerical] $C_F\approx0.141$ for $\gamma=10^2,10^3$, and for $\gamma=10^4$ at $\gamma T\in\{10^2,10^4\}$ |
| B-F2 | reduction: (F2) $\Rightarrow$ Lemma F with $C_F\le0.43$ ($\gamma\ge100$), asymptotically $0.1410$ (Markov at $s-h$, flux identity $\Phi'(h)=2\mu+\lvert u_y\rvert\le2\mu+(\pi h)^{-1/2}$) | [proved] (flux identity: standard regularity of $u$ up to the boundary) |
| B-F2a | (F2), $\sup p_1\le1/(2\sqrt{2\pi\mu})$, on $x\le2(\mu+1)$ (series bound for $I_\mu$, Stirling); sharp | [proved] |
| B-F2b | (F2) on $x>2(\mu+1)$, and $\sup\sqrt y\,p_1\le0.197$ | [numerical] ($\mu=12.5$–$12500$); the exact missing estimate for (F) |
| B-L | local estimates at targets beyond the boundary layer: (L)(i), the in-transit occupation $\int D^{\rm tr}\le3.31/(\gamma(a-r_1))$ (annulus), $\le9/\gamma$ ($a\ge1$); (L)(ii) the returned part; (L)(iii) the arrival density from inside the annulus | (i) [proved] (Green function); (ii), (iii) [conjecture] (expected from the ground-state transform with the full $V$) |
| B-G | $\sup_{t\ge1}\|P_t\|^{\rm rad}_{1\to\infty}\lesssim\gamma^{1/4}$ | [sketch], conditional on B-F (or B-F2b) and B-L(ii)–(iii) |
| B-D | Corollary D: for radial data $\sup_{t\ge1}I_1=O(\gamma^{1/2})$, so the route of Remark 6.3 has delay $c^{-1}(\frac12\log\gamma+\log\sigma^{-1}+C)$; prob:delay stays open | [proved] (granting the paper's Remark rem:route) |
| B-num1 | rim kernel: $e^{H(0)}q_u(r_1,r_1)\in[0.40,0.92]u^{-1/2}$ for $u\le10^{-2}$; limit ≈ 4; spectral gap ≈ 29.3 | [numerical] |
| B-num2 | hitting density from 1 peaks at $\approx0.45\gamma$; $\mathbb E_1\sigma\approx0.45\log\gamma/\gamma$ ($\gamma=10^2$–$10^4$) | [numerical] |
| B-num3 | Lemma F table (§8.3): Talbot for $\gamma\le10^3$, de Hoog for $\gamma=10^4$; values below the Gaussian limit $0.1410$ | [numerical] |
| B-num4 | Green-function check of (L)(i) for $\gamma=10^2$–$10^5$ (`transit_green.py`) | [numerical] |
| B-num5 | BESQ density: mass check against $\mathbb P(\mathrm{Gamma}_\mu<x/2)$; $\sqrt\mu\sup p_1\to1/(2\sqrt{2\pi})$ (`besq_density_sup.py`) | [numerical] |
| B-open | openness re-check: no work after 2026-12-06 found | [checked 2026-12-09] |
