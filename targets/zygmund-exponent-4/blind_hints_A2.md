Curated by Paata Ivanisvili

# Hints for a blind reconstruction of Statements E and F, level 2 (read only after an honest attempt at level 1)

1. **Batches.** Let $n=\lfloor8R/\mu\rfloor$ and $\eta_j=\rho_j+Q_j^{-1}$. Scales with $\eta_j\gtrsim\frac1{An}$ form batches of their own; the other consecutive scales are grouped into batches with $\sum_B\eta_j\le\frac c{An}$. How many batches are there?
2. **Clusters by batches.** Attach a hole to clusters of coarser batches if it is closer than a quarter of the largest scale of its batch. Chain bound: all attached holes stay within $O(d_B^+)$ of components of earlier batches, where $d_B^+$ is the largest scale of the next batch. Fill free holes from the finest batch to the coarsest; near a free hole of a batch only holes of the same batch are unknown.
3. **Relations.** The filled set loses little measure under $n$ shifts by any $t\le t_B\asymp d_B/(An)$ ($d_B$ the largest scale of the batch); for a batch of small holes use only that each unknown arc $J$ is hit by at most $n|J|$ in measure.
4. **Batches of small holes.** For $x$ near a free hole, most steps $t\in[\frac{t_B}2,t_B]$ are such that $x+lt$, $0<|l|\le n$, avoids all holes of the batch: count, for each arc at distance $y$ and each $l$, the measure of the bad $t$. Then use Statement D with one unknown position and average over $t$.
5. **Batches of one large scale.** The positions in the cluster of $x$ number at most $CAn\eta_j+2$; use Statement D.
6. **Sum** the costs over the batches; an arc of measure $\ge\mu/2$ remains.
