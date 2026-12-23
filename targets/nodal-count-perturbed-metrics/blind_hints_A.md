Curated by Paata Ivanisvili

# Hints (level 2): key lemmas without proofs

Read `blind_statements_A.md` first. Notation: $p_g(x,\xi)=|\xi|_g$; $\zeta(x,\xi)=x\times\xi/|\xi|$ (the oriented great circle of $(x,\xi)$); $b=\bar f$.

1. **Choice of $f$.** $\bar f=b_p$, $b_p(\zeta)=(\zeta_1^2-\zeta_3^2)\sum_{k<p}\zeta_2^{2k}$ with large $p$, as in the paper on potentials. Each level set $\{b_p=E\}$, $E\in(-1,1)\setminus\{0\}$, is one closed curve $\Gamma_E$ and its antipodal image. The period $\mathsf T(E)=\oint_{\Gamma_E}ds/|\nabla b|$ has $\mathsf T'(E)\ne0$ except at isolated $E$.

2. **Invariant tori.** For small $\varepsilon$ and $g$ close to $g_\varepsilon=e^{2\varepsilon f}g_0$ all but a small part (in measure) of $\{p_g=1\}$ is filled by invariant Lagrangian tori $T$ of the geodesic flow, close to $\{|\xi|=1,\zeta\in\Gamma_E\}$, on which the flow is conjugate to a linear flow with a Diophantine frequency. (Average over the great circles; then the frequencies are $(1,\varepsilon)$ up to constants; an $\mathsf m$-fold covering of the fast angle, $\mathsf m\approx1/\varepsilon$, gives a system with a twist of size one.) The tori come in disjoint pairs $\pm T$ (reversal $\xi\mapsto-\xi$).

3. **Neighbouring tori.** In normal coordinates around one such torus a second one, with actions different by $\Delta$, is flat up to $O(|\Delta|^2)$. Consequences: the frequency and the mean $\int f\,d\mu_T$ are differentiable functions of the actions on the closed set of tori, up to $O(|\Delta|^2)$; the energy of the torus with given actions for the metric $e^{2tf}g$ has a first-order expansion in the actions and in $t$, with $\partial_tp=-\int f\,d\mu_T$. On the unit energy surface $T\mapsto\int f\,d\mu_T$ is bi-Lipschitz with respect to the ratio of the actions (it is close to $E$).

4. **Quasimodes.** For most $k\in\mathbb Z^2$ in suitable cones there are $u_k$ on single tori and $\mathcal L_k$ with $\|(-\Delta_g-\mathcal L_k^2)u_k\|=O(|k|^{-2})$. If the metric changes to $e^{2sf}g$ with $0\le s\le|k|^{-19/10}$, the same construction works with $\partial_s\mathcal L_k=-\mathcal L_k\int f\,d\mu_T+O(|k|^{1/10})$.

5. **Separation.** For almost every $t$ all but $O(R^{2-1/10})$ of the numbers $\mathcal L_k\le R$ belonging to $e^{2tf}g$ have distance greater than $R^{-2}$ from all others ($R=(1+\beta)^n$, $n$ large). Near pairs ($|k-l|\le R^{1/5}$) are separated by the Diophantine condition, far pairs by the variation of $t$.

6. **Counting.** $u_k$ and $\overline{u_k}$ are almost orthogonal, so there are at least two eigenvalues near each isolated $\mathcal L_k^2$. The tori fill almost the whole phase space; by Weyl's law there are exactly two for most $k$. Hence most real eigenfunctions are $\sqrt2\operatorname{Re}(e^{i\theta}u_k)+o(1)$ in $L^2$.

7. **End.** Near most points $x$ such a function is, on the scale of the wavelength, a sum of two plane waves with different amplitudes; count nodal domains as in the paper on potentials. Theorem 2(b) follows from (a) by Baire's theorem, because the bound for $D(\varphi)$ is stable under small perturbations of the metric at a fixed energy.
