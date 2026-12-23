Curated by Paata Ivanisvili

# Hints A3 (level 2) for `blind_statements_A3.md`

1. *Claim 2.* The proof for one interval solves a difference equation with a step of order $\varepsilon$ from the left to the right; the direction is given by the sign of $g_0(S)-\mathbb E g_0(St)$. Treat the intervals one after the other. What is done on a later interval does not change the equation on the earlier ones.
2. *Claim 3.* For $d\ge7$ it is not clear that a solution of the variance equation keeps $g(S)-\mathbb E g(St)\ne0$. Let the sign of this difference alternate on short intervals of length $h$. Then all averages of $g$ are small, and $g(S)-\mathbb E g(St)$ is close to $\pm a(S)$ with an explicit $a\ge1$.
3. Write the variance as an average of $W^2-\Gamma[g]$, $W=g-\mathbb E g(St)$, with a functional $\Gamma$ that is quadratic in differences of averages. This makes sense also for functions with jumps. Solve first with jumps, then smooth the jumps in small intervals and correct $g$ to the right of each of them.
4. *Claim 4.* Intersect with $(k+1)$-dimensional subspaces that contain the axis.
