Curated by Paata Ivanisvili

# Sketch: the coefficient $b_\rho$ for components of small diameter (N088)

**Duplicate of Proposition N in `targets/nodal-small-components-clt/AUDIT.md`; see `constructor_A2.md`.**

Started Tuesday 22 December 2026, 04:34 PT. Main problem: N088, the local version of `targets/nodal-small-components-clt` ([S]): the number $N_\rho(f_n)$ of nodal components of diameter at most $\rho/n$ has variance $576b_\rho^2n^2\log n+O(n^2)$. Is $b_\rho\ne0$, at least for $\rho$ close to the smallest possible value $2j$?

## Ideas

1. **The proof for the length** (`targets/nodal-short-components`, [N]) uses that the constraint is a diagonal quadratic form in the modes, so the phases are independent and each modulus is stochastically smaller than in the free field. For the diameter the constraint is $\max_\theta(\delta_e+E_o)\le\eta/2$: linear and one-sided in the even modes, quadratic in the odd modes. The even mode at the threshold cannot be bounded by its free law. *Fails as it stands.*
2. **Only sets of $\eta$ of positive logarithmic density**, those without a mode at the threshold. *Works, but it is a poor result.*
3. **Do not control the even threshold mode; show that the fourth-order expression is negative whatever it does.** With $e$ pinned even and $o$ pinned odd modes ($k=1$ included) and $Y=e+o$, scale invariance gives $a_0^2+2\sum R_k\approx2Y$. The fourth-order expression becomes $6(o-R_{\rm odd})^2-\frac34a_0^4-\frac94\sum R_k^2$, and minimizing over the split between $a_0^2$ and the even threshold mode leaves $6(o-Z)^2-\frac97(Y-Z)^2-\frac98Z^2$. For the diameter $e\approx2o$, so $Y\approx3o$, and this is at most $-\frac{39}7o^2$ for $0\le Z\le o$. *Survives.* (For the length $e\approx o$, and the same bound is positive, so there the finer argument of [N] is needed.)
4. **Bound for the odd modes, $Z\le(1+\epsilon)o$.** For fixed odd modes the set of admissible even modes is convex, so its Gaussian measure is log-concave in the function $E_o$; it is invariant under rotations; so replacing $E_o$ by its mean increases it, and it decreases along rays. Hence the sum of the odd $|a_k|^2$ is stochastically smaller than in the free field. *Survives.*
5. **Phases.** Only the moduli of the threshold modes enter, unless their indices satisfy $k_e\in\{2k_o,2k_o-2,2k_o-4\}$; this is impossible because $J_{2k}(j)/J_k(j)^2\approx4^{-k}$. *Survives.*
6. **Free modes.** They must be removed with an error $o(K^2)$. Crude bounds with a loss $e^{CK}$ are enough, because the bad events have probability $e^{-C'K}$ with $C'$ as large as we like.

Kill tests: numerics in [N, 8.2] ($3b/\nu=-7.2,-10.1,-12.4,-18.3,-20.9$ for $\eta=0.3,\dots,0.003$); check of the algebra of idea 3 by simulation (`code_A/`).
