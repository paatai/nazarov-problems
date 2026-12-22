Curated by Paata Ivanisvili

# Hints A (level 2) for `blind_statements_A.md`

Read them one after the other, and only if you are stuck.

**Claims 1 and 2.** Normalize: $\rho_K(\theta)^p+\rho_K(-\theta)^p=2$, with $p=1$ (chords) or $p=2$ (sections; the Funk transform is injective on even functions). $\rho_K$ is the radial function, $h_K$ the support function.

1. *Regularity.* $1/\rho_K$ is (locally) a convex function; use the relation between antipodal points to get $\rho_K\in C^{1,1}$. By Cauchy's formula the surface area measure is $S_K=s_K\sigma$ with $s_K(n)+s_K(-n)=$ const.
2. *Curvature in the variable $\theta$.* With $f=\log\rho_K$, $v=\nabla f$, $x=|v|^2$, $B=I+v\otimes v-\nabla^2f$: at the outer normal $N(\theta)$ one has $h_K=\rho_K(1+x)^{-1/2}$ and $s_K=\rho_K^2(1+x)^2/\det B$. Differentiate the relation between $\theta$ and $-\theta$ twice: a weighted sum of the two matrices $B$ at the ends of a chord is explicit.
3. *An extremal quantity.* Suppose that $K$ is not the unit ball. Let $Q$ be the essential supremum of $s_K/h_K^2$ over the normals with $h_K<1$.
4. *Upper bound for the surface area.* On $\Omega=\{\rho_K<1\}$ (at most half of the sphere) step 3 gives an upper bound for $-\Delta(-\log\rho_K)$ that depends only on $Q$. Use level sets and the isoperimetric inequality on $S^2$.
5. *Lower bound for $s_K(n)+s_K(-n)$.* Take a normal $n$ where $Q$ is (almost) attained, and the point of $-K$ with the normal $n$. Use step 2, the inequality $\operatorname{tr}\ge2\sqrt{\det}$, and $h_K(n)^p+h_K(-n)^p\ge2$.
6. The two bounds are elementary functions of $Q$ (and of two more parameters). They contradict each other for every $Q>1$. For large $Q$ one also needs a lower bound for $\min\rho_K$: consider $\rho_K^{-\gamma}$ with $\gamma=1-3Q^{-1/2}$.

**Claim 3.** Write the integral as a cosine transform of a function $D$ on the sphere; for this apply the identity $\int_{C_u}T(u,u)=\frac12\int|\langle u,\theta\rangle|(\operatorname{div}\operatorname{div}T+\operatorname{tr}T)\,d\sigma$ (symmetric tangential tensor fields $T$) to $T=\nabla\varphi\otimes\nabla\varphi$. Use Bochner's formula, and look at the maximum of $|\Delta\varphi|$. Compare the constant with the mean value of $|\nabla\varphi|^2$.

**Claim 4.** The same plan as for Claims 1 and 2, with $n=d-1$, $\rho_K(\theta)^k+\rho_K(-\theta)^k=2$ and $Q=\operatorname{ess\,sup}s_K/h_K^n$ over the normals with $h_K<1$. Now the spectral gap of the sphere (applied to an odd function made from $\log\rho_K$ on $\Omega$) is enough for the upper bound; with $\eta=1-Q^{-1/n}$ it is
$2+n(1+n-k)\eta^2$ to leading order, and the lower bound is $2+n(1+k)\eta^2$ to leading order. For $k=d-1$ all estimates can be made exact.
