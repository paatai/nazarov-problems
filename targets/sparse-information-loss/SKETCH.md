Curated by Paata Ivanisvili

# Sketch: N028, how much information is lost when Calderón–Zygmund operators are replaced by sparse operators

Constructor A, 22 December 2026 (PT). Exact statements and proofs: `constructor_A.md`.

## Ideas tried

1. **Smoothing (class as a whole; works).** Replace the indicators in a sparse operator by smooth bumps. The result is a positive Calderón–Zygmund operator with normalized constants that dominates the sparse operator. With pointwise sparse domination in the other direction, sparse operators and the whole class are equivalent for every monotone inequality. For measures: mollify the data and the output at scale $\varepsilon$; cubes smaller than $\varepsilon$ are absorbed by one generation of cubes of size about $\varepsilon$, so the domination holds at every point. The two-weight strong type case is printed (without proof of one direction) in Lacey's paper on separated bumps, Theorem D.

2. **Spread-out weights (loss; works).** A cube $P$ of level $j$ has $\sigma$-average $4^{nj}$ on every dyadic subcube of side at least $2^{-N}\ell(P)$; the next level sits in tiny cubes spread evenly at scale $2^{-N}\ell(P)$. The second weight sits on one subcube $P_N$ of side $2^{-N}\ell(P)$. A sparse operator adds up $N+1$ equal averages on $P_N$. An operator with $T1\in L^\infty$ sees only $4^{nj}T\mathbf 1_P=O(4^{nj})$. There are $K=2^{nN}$ levels, because $P_N$ has only the fraction $1/K$ of the mass. The upper bound is a direct argument: core, cells of the same level (orthogonality of martingale differences and $T1$), ancestors (local $L^2$ averages and a geometric sum). No random lattices, no Haar shifts.

3. **Opposite direction: hiding the negative part (no loss for tame families; works).** A sparse operator is dominated by *cancellative* operators if the negative part of the kernel can be hidden in holes of the family: put mean-zero bumps on $Q$ whose negative part sits in small cubes that contain no smaller cube of the family; three disjoint choices of holes are enough, since each point can lie in at most one of the three hole sets. This gives an upper bound for the loss, $1+\log$ of the largest ratio of consecutive cubes (or $1+\log$ of the largest number of children), and item 2 shows that this is sharp.

4. **One weight (works).** Sort the cubes of the family by the size of $\langle w\rangle_Q\langle w^{-1}\rangle_Q\in[1,[w]_{A_2}]$; for each of the $O(1+\log[w]_{A_2})$ groups the testing sums are controlled by the maximal function on $w^{-1}\mathbf 1_R$. In the dyadic model this maximal function is controlled by martingale transforms with random signs (telescoping sums over the generations of principal cubes). So individual weights lose at most $C(1+\log[w]_{A_2})$. The example of item 2, filled up to a pair $w,w^{-1}$, shows that the logarithm is really lost.

5. **From martingale transforms to smooth kernels (works).** The average over all shifts of the lattice of martingale transforms with *arbitrary* shift-dependent coefficients is a Calderón–Zygmund operator with a Lipschitz kernel and $T1=T^*1=0$: only the conditional mean of the coefficient of a given cube enters. With stopping cubes defined by level sets $\{\langle\sigma\rangle_Q>\lambda_k\}$ and signs that depend only on the level $k$, the averages do not cancel. This gives the continuous version of item 4 and shows that boundedness of all cancellative operators implies boundedness of the maximal function.

## Ideas that failed or were not needed

* "The norm of the cancellative class is not monotone in the weights, so no family of positive operators can be equivalent to it": wrong. For every linear $T$ the norm of $T(\cdot\,\sigma):L^2(\sigma)\to L^2(w)$ is nondecreasing in $\sigma$ and in $w$.
* Representation by Haar shifts with averaging over lattices: not needed; it would also need the weights to be stable under shifts.
* Splitting $\sigma=\sigma_1+\sigma_2$ in the one-weight example and treating the part of $\sigma$ on the shells by positive operators: fails, because this part has the same averages as the main part; the cancellation is needed for the full $\sigma$.
* A smooth stopping-time version of item 5 (cutting off a convolution approximation of the identity at a variable scale $t(x)$): the operator has $T1=0$, but $T^*1$ is only in $BMO$ when the averages grow slowly, and the correction is as large as the main term. Averaging exact dyadic telescoping sums avoids this.
