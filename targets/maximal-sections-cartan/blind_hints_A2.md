Curated by Paata Ivanisvili

# Hints A2 (level 2) for `blind_statements_A2.md`

1. *Do not estimate $P_K-M_K$ from below for a fixed direction.* If the curvature of $\partial K$ oscillates, this fails. Take the mean value over all directions: for $P_K-A_K$ it is an exact integral over $\partial K$ (Claim 3). Do the same for $\int|\nabla\Phi|^2$, $\Phi=\rho_K^{n-1}/(n-1)$, and compare the integrands.
2. *From above:* $M_K-A_K$ needs only a one-sided bound for the second derivative of the section function in $t$ (Claim 2). Express it by the second fundamental form. In the direction normal to the orbits the curvature is, up to a small relative error, the derivative of the angle of the normal with respect to the angle of the position, and these two angles are almost equal. Integrate by parts over $u^\perp\cap S^n$.
3. *Conclusion:* use the linear relation of Claim 2 of `blind_statements_A.md`; it holds without smoothness if $P_K$ is constant. For $m=1,2$ an upper bound for $M_K-A_K$ is enough. For $m=4,8$ one needs the Taylor coefficients of $M_K-A_K$ at $s=0$; the Radon transform is smoothing of order $n/2$.
