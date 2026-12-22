Curated by Paata Ivanisvili

# Blind reconstruction B2 (level 1): Theorems 3 and 1 of `blind_statements_B.md` in the range $p<p_c=\frac{2d}{d+1}$

FIRST VERSION (skeleton with the new steps; the complete text follows in this file). 22 December 2026, Pacific time.

| Claim | State |
|---|---|
| Theorem 3: $\mathrm{Sph}(p,d)$, $d\ge4$, $1\le p<p_c$, assuming (LS)$_d$, (RS)$_d$ | route complete at level 1, all steps checked; being written |
| Theorem 1: annulus inequality, $d\ge3$, $1<p<p_c$, same hypotheses | route complete at level 1; being written |

**Route.** In `blind_reconstruction_A.md` decoupling enters only through three facts at $q_0=\frac{2(d+1)}{d-1}$: the local estimate for plane waves on cubes of side $Z$ with loss $Z^\varepsilon$ (Lemma 3, order 0), its version with masks (Lemma 3), and the estimate for one dyadic shell of radii (Lemma 4). At $q=q_c=\frac{2d}{d-1}$:

1. *Order 0.* A plane wave model on a cube of side $Z$ is the wave $e^{2\pi it|D|}f$ near $(0,R)$, $R=(10Z)^{2d+4}$, for $f((R+s)\omega)=g(\omega,s)$. (LS)$_d$ gives the factor $R^{-\frac{d-1}2+\frac1q+\frac{d-1}q+\varepsilon}=R^{\varepsilon}$, because $\frac dq=\frac{d-1}2$.
2. *Masks.* Remove the masks from the coarse to the fine scale. Each removal is (RS)$_d$ for functions with values in $\ell^2$ (Khinchin); the masks are bounded by 1 and disappear inside the square function. At the end the square function over all caps is an average over signs of the unmasked operator applied to $g\sum_{\boldsymbol\theta}\pm\lambda_{\boldsymbol\theta}$, and $|\sum\pm\lambda_{\boldsymbol\theta}|\le1$. So step 1 applies.
3. *One shell of radii.* Duality, sampling and (LS)$_d$; $\frac{d-1}2+\frac1{q_c}=\frac{d-1}{p_c}$.
4. The density iteration, the level set estimate, the orthogonality for $d\ge4$ (and for $d=3$ with product coefficients) and the summation use only $1<p_*<2$ and facts 1 to 3. The recursion $\nu_i=(\nu_{i-1}^2/E)^{1/q}$ converges for every $q>2$, with limit $\lambda^{1-p_*}$.
