Curated by Paata Ivanisvili

# Sketch: N028, how much information is lost when Calderón–Zygmund operators are replaced by sparse operators

Constructor A, 22 December 2026 (PT). Exact statements and proofs: `constructor_A.md`.

## Ideas tried

1. **Smoothing (class as a whole; works).** Replace the indicators in a sparse operator by smooth bumps. The result is a positive Calderón–Zygmund operator with normalized constants that dominates the sparse operator. With pointwise sparse domination in the other direction, sparse operators and the whole class are equivalent for every monotone inequality. For measures: mollify the data and the output at scale $\varepsilon$; cubes smaller than $\varepsilon$ are absorbed by one generation of cubes of size about $\varepsilon$, so the domination holds at every point. The two-weight strong type case is printed (without proof of one direction) in Lacey's paper on separated bumps, Theorem D.

2. **Spread-out weights (loss; works).** A cube $P$ of level $j$ has $\sigma$-average $4^{nj}$ on every dyadic subcube of side at least $2^{-N}\ell(P)$; the next level sits in tiny cubes spread evenly at scale $2^{-N}\ell(P)$. The second weight sits on one subcube $P_N$ of side $2^{-N}\ell(P)$. A sparse operator adds up $N+1$ equal averages on $P_N$. An operator with $T1\in L^\infty$ sees only $4^{nj}T\mathbf 1_P=O(4^{nj})$. There are $K=2^{nN}$ levels, because $P_N$ has only the fraction $1/K$ of the mass. The upper bound is a direct argument: core, cells of the same level (orthogonality of martingale differences and $T1$), ancestors (local $L^2$ averages and a geometric sum). No random lattices, no Haar shifts.

3. **Opposite direction: hiding the negative part (no loss for tame families; works).** A sparse operator is dominated by *cancellative* operators if the negative part of the kernel can be hidden in holes of the family: put mean-zero bumps on $Q$ whose negative part sits in small cubes that contain no smaller cube of the family; three disjoint choices of holes are enough, since each point can lie in at most one of the three hole sets. This gives an upper bound for the loss, $1+\log$ of the largest ratio of consecutive cubes (or $1+\log$ of the largest number of children), and item 2 shows that this is sharp.

4. **One weight (works).** Dyadic model: sort the cubes of the family by the size of $\langle w\rangle_Q\langle w^{-1}\rangle_Q\in[1,[w]_{A_2}]$; for each of the $O(1+\log[w]_{A_2})$ groups the testing sums are controlled by martingale transforms with random signs. So individual weights lose at most $C(1+\log[w]_{A_2})$. The example of item 2, filled up to a pair $w,w^{-1}$, shows that the logarithm is really lost.

## Ideas that failed or were not needed

* "The norm of the cancellative class is not monotone in the weights, so no family of positive operators can be equivalent to it": wrong. For every linear $T$ the norm of $T(\cdot\,\sigma):L^2(\sigma)\to L^2(w)$ is nondecreasing in $\sigma$ and in $w$.
* Representation by Haar shifts with averaging over lattices: not needed; it would also need the weights to be stable under shifts.
* Splitting $\sigma=\sigma_1+\sigma_2$ in the one-weight example and treating the part of $\sigma$ on the shells by positive operators: fails, because this part has the same averages as the main part; the cancellation is needed for the full $\sigma$.
* A continuous version of the upper bound in item 4 (all operators with $T1=T^*1=0$ instead of martingale transforms): not proved. The missing point is the domination of the dyadic maximal function on $\sigma\mathbf 1_R$ by cancellative operators with smooth kernels.
