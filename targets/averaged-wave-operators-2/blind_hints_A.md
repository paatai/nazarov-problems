Curated by Paata Ivanisvili

# Hints (level 2) for a blind reconstruction

*To be opened only if the reconstruction from `blind_statements_A.md` does not succeed.*

1. (c) ⟹ (a). At the scale $1/N$ the measure is, up to a small part, a union of very short clusters with very large distances. Compare $U^n$, $n\le N$, with a unitary operator that is a scalar on every cluster.
2. (b) ⟹ (c), one scale. Let $\mathcal J$ be a family of intervals of length $s$ with distances at least $s$. If $|u_J|,|v_J|\le(s/\mu(J))^{1/2}$ on $J$, then the operator with the kernel $\sum u_J(x)v_{J'}(y)/(e^{iy}-e^{ix})$ is bounded by a constant that does not depend on the masses $\mu(J)$.
3. (b) ⟹ (c), many scales. Use kernels $c(y)-c(x)+b(x)\cdot(a(y)-a(x))$ with $a,b$ in $\mathbb C^3$. Let $T$ be the operator of one scale with a jump, $h=T1$, $h'=T^{\mathsf t}1$. Two auxiliary functions $\alpha,\beta$ of a preceding scale have large fields $\int\alpha(y)(e^{iy}-e^{ix})^{-1}d\mu(y)$. Cancel $h$ and $h'$ by $-h/\text{field}$ and $-h'/\text{field}$. Choose the scales one after the other; only $L^2$-norms of the correcting functions have to be small.
4. Theorem B. Try a kernel that is antisymmetric after division by $2\sin\frac{x-y}2$, so that $X^{\mathsf t}=-X$ and it is enough that $D_N(X)$ converges. Take $k=(\Delta a_0)^2+2\Delta a_1\Delta g$ on a Cantor set with two alternating kinds of splittings and very small ratios; determine $g$ from $X1=0$.
5. Theorem B, convergence. Two incommensurable contraction ratios and the renewal theorem remove the logarithmically periodic oscillation of $N\mapsto(D_N(X)f,h)$.
