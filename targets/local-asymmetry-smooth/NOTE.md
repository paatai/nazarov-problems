Curated by Paata Ivanisvili

# NOTE (no theorem): local asymmetry of eigenfunctions for smooth metrics, N084(b), $n\ge3$

- **Status.** Nothing is proved here. The note says where the method stops, which exponent each input would give, and what the smallest missing lemma is. Tuesday 22 December 2026, PT.
- **Known.** Real-analytic metrics: $\operatorname{Vol}(\{f_\lambda>0\}\cap D)\ge a(\log\lambda)^{1-n}\operatorname{Vol}(D)$, sharp for the class (`targets/positivity-volume-analytic`). Smooth metrics: $c_g\lambda^{-(n-1)/2}$ (Mangoubi 2008).

## 1. The local quantity

After the reduction in `positivity-volume-analytic`, step (i), consider $u$ with $L_gu=0$ in $4B$, $B$ the unit ball, for a smooth metric close to the Euclidean one, $u(0)=0$, doubling index $\mathcal N(u,2B)\le N$. Let $\mathbf v(N)$ be the infimum of $|\{u>0\}\cap B|$ over all such $u$. Mangoubi's bound is $\mathbf v(N)\ge cN^{-(n-1)}$, and $N\lesssim\sqrt\lambda$. A bound $\mathbf v(N)\ge c_\varepsilon N^{-\varepsilon}$ would give the ratio $\ge c_\varepsilon\lambda^{-\varepsilon}$.

## 2. A recursion, and what each input gives

Logunov, Priya and Sartori (Comm. Pure Appl. Math. 77 (2024), Sections 8, 9; they work in $\mathbb R^n$ and use almost monotonicity of the index, Harnack's inequality and Logunov's bound for the number of cubes with large index, which are available for smooth metrics; I have not written out the variable coefficient version) consider a function with stable growth near a maximum point and divide a neighbourhood into $\approx K^{n-1}$ parallel tunnels of width $h\approx1/K$ (up to powers of $\log K$). Along each tunnel $\log\sup|u|$ increases by at least $cN$. In a cube $q$ of side $h$ in which $u$ has no zero the increase is $O(1)$; otherwise it is at most $C\mathcal N(q)$, and there is a ball of radius $\approx h$ centred at a zero. So in each tunnel
$$\sum_{q\ni\text{zero}}\mathcal N(q)\ge cN .\tag{1}$$

*Hypothesis $(D_\theta)$, $0<\theta\le1$: at least half of the tunnels contain only cubes with $\mathcal N(q)\le NK^{-\theta}$ (up to $K^{o(1)}$).*

Let $\mathbf v(M)\ge c_0M^{-\gamma}$ for $M<N$. In a good tunnel (1) and convexity of $M\mapsto M^{-\gamma}$ give $\sum_q\mathcal N(q)^{-\gamma}\ge cK^{\theta(1+\gamma)}N^{-\gamma}$ (the worst case is $K^\theta$ cubes with index $NK^{-\theta}$). Summing over $K^{n-1}$ tunnels, with volume $K^{-n}$ for each cube,
$$\mathbf v(N)\ \ge\ c_0N^{-\gamma}\cdot K^{\theta(1+\gamma)-1-o(1)} .\tag{2}$$
So, by induction on $N$ with a large fixed $K$: **if $(D_\theta)$ holds with some $\theta>\frac1n$, then $\mathbf v(N)\ge c_\varepsilon N^{-(\frac1\theta-1)-\varepsilon}$**; for $\theta=1$ this is $N^{-\varepsilon}$. For $\theta\le\frac1n$ the recursion gives nothing beyond $N^{-(n-1)}$.

What is known about $\theta$: for real-analytic metrics $\theta=1$ (Donnelly–Fefferman, by holomorphic extension). For smooth metrics Logunov's theorem on the number of cubes with large index gives $(D_\theta)$ with a very small $\theta$.

## 3. The scenario that has to be excluded

The exponent $n-1$ is the fixed point of (2) for $\theta=\frac1n$. It corresponds to a *staircase*: at every scale $K$ each tunnel has its whole growth in $K^{1/n}$ of its $K$ cubes, each with index $NK^{-1/n}$, and $\log|u|$ is almost constant (a plateau) in the other cubes; and the same holds again inside the cubes with growth. So already the exclusion of this picture by a fixed power of $K$ at one scale would improve Mangoubi's exponent.

- One interface, or finitely many plateaus of size comparable to $1$, are impossible: a Remez inequality (Logunov–Malinnikova) for sets of positive measure, together with the bound $\frac12K^{n-1}$ for the number of cubes of side $1/K$ whose index is not reduced by a factor, contradicts the cost $\approx r^{-(n-1)}$ of a separating surface of thickness $r$.
- Plateaus of all sizes are not excluded by this argument.

## 4. Smallest missing lemma

Let $u_N$ be solutions with index $N\to\infty$ and $v=\lim N^{-1}\log|u_N|$ (in $L^1_{loc}$). Carleman inequalities with general weights suggest that $v$ satisfies in the viscosity sense (I have not written out a proof)
$$D^2v(\nu,\nu)+\max_{\xi\perp\nu,\,|\xi|=1}D^2v(\xi,\xi)\ge0,\qquad\nu=\frac{\nabla v}{|\nabla v|}.\tag{3}$$
For $n=2$ this is $\Delta v\ge0$, so $\nabla v\in L^p$ for all $p<2$, and the growth cannot concentrate on a set of small measure. **Missing for $n\ge3$: $\|\nabla v\|_{L^{1+\varepsilon}(B)}\le C$ for the limits $v$ with $|v|\le1$ on most of $2B$, for one $\varepsilon>0$, with a version for finite $N$ at the scales $\ge N^{-\varepsilon}$.** It would give $(D_\theta)$ in the mean, with $\theta$ close to $1$, and hence $\mathbf v(N)\ge N^{-o(1)}$. (3) alone is a degenerate condition: it does not bound $D^2v$ from below in all directions tangential to the level sets. So the $L^\varepsilon$ theory of uniformly elliptic equations does not apply.
An equivalent form for points: $\mathcal N(x,\rho)\le N\rho^{1-\varepsilon}$ for most $x$ and $\rho\ge N^{-c}$. This is close to the upper bound $N^{1+\varepsilon}$ for the nodal volume in smooth metrics, which is open.

## 5. Another way, not completed

At scales $\rho=N^{-\varepsilon}$ a smooth metric agrees with its Taylor polynomial up to $N^{-M}$ for every $M$. A theorem of the Donnelly–Fefferman type for solutions of an analytic equation *up to an error of relative size $N^{-M}$* would be enough. The difficulty is that the solutions are as small as $e^{-cN}$ on parts of the ball, so an error $N^{-M}$ relative to the maximum is not small there; and the relative error is not small near the nodal set, where the information is needed.
