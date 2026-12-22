Curated by Paata Ivanisvili

# Hints A (level 2) for `blind_statements_A.md`

Read them one after the other, and only if you are stuck.

1. *The gradient is normal to the orbits.* Let $\theta=\frac13\arccos F$. Normal great circles to the orbits lie in planes of commuting matrices, and $\nabla\varphi=\varphi'(\theta)\,\nabla\theta$. So $\nabla\varphi\otimes\nabla\varphi$ has only one component.
2. *Test function.* Look for an invariant even function $f$ on $S^n$ with $f''(\theta)+f(\theta)=0$ for $0<\theta<\frac\pi3$. It is $\cos(\theta-\frac\pi6)$, that is, the difference of the largest and the smallest eigenvalue. Pair its Hessian (plus itself) with $\nabla\varphi\otimes\nabla\varphi$ and transform the result with the inverse cosine transform. You get one linear relation for the function $u\mapsto$ mean over $C_u$ of $(\partial_u\varphi)^2$.
3. *Explicit form.* Expand in the harmonics $C_j^{(m/2)}(F)$ of degree $3j$. The coefficients are quotients of Gamma functions (Saalschütz). The relation is $\ell_m(\cdot)=0$.
4. *Contradiction.* If $V_\varphi=v$, then the function in 2 is $v+m_\varphi^2$, so $v=-\ell_m(m_\varphi^2)$. On harmonics of degree $k$ the map $\varphi\mapsto m_\varphi$ is the multiplication by $P_k'(0)$, which decays like $k^{1-3m/2}$. Compare with the mean value of $V_\varphi$ over the sphere.
5. *Convex bodies.* The function $f$ of step 2, extended with degree one, is linear on a Weyl chamber. A boundary point and its normal lie in the same chamber. Use the divergence theorem.
6. *Near the ball.* Compare $P_K-M_K$ from below and $M_K-A_K$ from above with quadratic expressions in $\rho_K^{n-1}/(n-1)$, with errors that are small relative to the quadratic form itself.
7. *Claim 4.* Isoparametric hypersurfaces of spheres; the number of different principal curvatures is $1,2,3,4$ or $6$.
