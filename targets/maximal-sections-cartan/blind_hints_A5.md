Curated by Paata Ivanisvili

# Hints for the blind reader: maximal-sections-cartan, part A5

(From `constructor_A5.md`. Open only after an attempt without hints. The proof needs exact computer algebra; `code_A5/r26.py` should be opened only after an independent computation.)

**Statement 2.** Coordinates: the middle eigenvalue $\lambda$ and its primitive idempotent $g\cdot e_2$; the stabilizer of $e_2$ is $Spin(9)$. The factor of the volume element comes from the two root spaces of dimension $8$ that belong to the middle eigenvalue. The eigenvalues $\alpha,\beta$ of the block of $g^{-1}\cdot u$ satisfy $(\mu-\alpha)(\mu-\beta)=\sum_ia_i\prod_{k\ne i}(\mu-u_k)$, where $a_i$ are the diagonal entries of $g\cdot e_2$, and $(a_1,a_2,a_3)$ has the Dirichlet law with the parameters $(4,4,4)$ (Riesz measure).

**Statement 1.**
1. As for $m=4$: $P_K-M_K=(P_K-A_K)(q)$. In the section formula $(p-k)_+^3=(p-k)^3+(k-p)_+^3$; the first part is a polynomial of degree $6$ in $t$; the second part is, to the order $8$, a multiple of $\int z^8(t+2\eta\varepsilon)^8d\eta$.
2. Put $t=\tau\sin\varepsilon$, $\sigma=\sin^2\varepsilon$, and expand the maximum up to $\sigma^4$; the maximum point $\tau_0+\tau_1\sigma+\dots$ is needed to the first order in $\sigma$.
3. Insert this into the known relation. The part with $\tau_0$ only is estimated by convexity in $\tau$ and by the Cauchy–Schwarz inequality after integration by parts ($\Lambda=\frac{z'}2+4\eta$). The part with $\tau_1$ is small, crude bounds are sufficient.
4. For the crude bounds: $|\xi'|\le\frac1{\sqrt3}$ gives $\int z^k\eta^{2i+2}\le\frac27(\frac{2i+1}{k+1}+\frac16)\int z^{k+1}\eta^{2i}$; $\sqrt z$ is concave.
