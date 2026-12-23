Curated by Paata Ivanisvili

# Hints for a blind reconstruction (only if the statements alone are not enough)

Normalize $\mathrm{per}_K\equiv2\pi$, $\rho_K=1+f$, $\|f\|_\infty$ small.

**Hint 1.** Show $\|f\|_{L^2}\le C\,\||\nabla f|^2\|_{L^2}$ (Funk transform; the integral transform over great circles gains half a derivative also on functions that depend smoothly on the direction).

**Hint 2.** Convexity gives $|\nabla f(x)|^2\le C\mathcal Mf(x)$ with the Hardy–Littlewood maximal function. This has the right homogeneity, but $C$ is not small. Improve it to $|\nabla f(x)|^2\le\eta\,(\mathcal M|f|^{3/2}(x))^{2/3}$ for every $\eta>0$, if $\|f\|_\infty\le\varepsilon(\eta)$.

**Hint 3.** Argue by contradiction and rescale at $x$ by the length $\lambda=|\nabla f(x)|$ (and $f$ by $\lambda^2$). Find the equation of the limit. For this, derive from $\mathrm{per}_K\equiv2\pi$ an exact identity by squaring $F=\sqrt{\rho^2+\rho_\tau^2}$, test it against the inverse cosine transform of a bump function of width $\lambda$, and control the nonlocal term.

**Hint 4.** The limit equation is $\det D^2\psi=1$ for a convex function $\psi$ on $\mathbb R^2$ such that $\frac12|z|^2-\psi$ has bounded means over all discs with centre $0$.
