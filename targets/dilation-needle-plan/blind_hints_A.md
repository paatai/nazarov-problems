Curated by Paata Ivanisvili

# Hints for the blind reconstruction (open only if needed, one after the other)

1. Reduce to a measure with a density on an open convex set $K\subset\mathbb R^n$, $n\ge2$, and $0<\mu(C)<1$.
2. *Potential:* use Kantorovich duality for the cost $|x-y|$ for the restrictions of $\mu_C$ and $\mu$ to large balls, and pass to a limit of the couplings and of the potentials.
3. *Rays:* Klartag, Needle decompositions in Riemannian geometry, Theorem 1.4 (arXiv:1408.6322), holds for every 1-Lipschitz function, without a moment condition. Apply it to the Lebesgue measure on $K$, not to $\mu$.
4. *Needles of $\mu$:* multiply the needles of the Lebesgue measure by the density of $\mu$. Which concavity does the product of an $\alpha$-concave function and a $\frac1{n-1}$-concave function have?
5. *Balance:* test the coupling with unions of rays, and with the parts of such unions where $u>s$. What happens with the points that do not lie on a ray?
6. Take the monotone map on every ray, use the theorem in dimension one on every ray, and integrate.
7. *Without optimality* (only (b)): bisect $\mathbb R^n$ again and again by hyperplanes through the subspaces $\{x_i=s,x_k=s'\}$ with rational $s,s'$, so that every piece contains the same proportion of $C$; then use martingale convergence.
8. *Proposition 3:* test both couplings with the truncated function $\min(\max(u_2-u_1,-m),m)$.
