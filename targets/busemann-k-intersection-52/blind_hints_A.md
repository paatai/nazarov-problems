Curated by Paata Ivanisvili

# Hints for the blind reconstruction, level 2 (problem N118)

STOP. Read this file only if the reconstruction from `blind_statements_A.md` alone (level 1) has failed. It gives away the main idea.

Notation as in `blind_statements_A.md`. Put $\kappa=\frac{n-k}2$ and normalize $\int_S|F|^p\,d\theta=\omega$.

1. **The function.** Write $F=u\,N^{-(n-k)}$ with $|u|=1$ (where $F\neq0$), $u$ homogeneous of degree $0$ and $N$ homogeneous of degree $1$, and consider $f(x)=u(x)\,e^{-\pi N(x)^2}$, $g=\hat f$. Compute $\int|f|^P$ for all $P>0$. Express $\hat F(\theta)$ by the function $a_\theta(r)=g(r\theta)$, $r>0$.

2. **What one knows about $g$ on the whole space.** For which exponents $Q$ is $\int|g|^Q$ at most its value for $F=|x|^{-n+k}$? For $0<s<1$ compute also the quadratic quantity $\int_{\mathbb R^n}g(\xi)\,\overline{g(\sqrt s\,\xi)}\,d\xi$. Does it depend on $F$?

3. **One ray at a time.** Look for a convex functional $J[a]$ of functions $a$ on the half-line, built from the quantities of step 2 restricted to a ray, whose first variation at $G(r)=e^{-\pi r^2}$ in the direction $h$ is $\mathrm{Re}\int_0^\infty r^{k-1}h(r)\,dr$. The formula $r^{-(n-k)}=\frac{\pi^\kappa}{\Gamma(\kappa)}\int_0^\infty x^{\kappa-1}e^{-\pi xr^2}\,dx$
   suggests the weights: use the quadratic quantity with parameter $s=x$ for $x<1$ and the $L^{x+1}$ norm for $x>1$. The quadratic part contributes a second term to the first variation; subtract it. Where is $k<n/2$ used?

4. **End.** Use dilations $a(r)\mapsto\zeta a(\lambda r)$, $|\zeta|=1$, to pass from the linear lower bound to a power of $|\int_0^\infty r^{k-1}a\,dr|$, and integrate over all rays.

5. **Equality.** Which theorem in step 2 has a known description of all cases of equality?
