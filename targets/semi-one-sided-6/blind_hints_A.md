Curated by Paata Ivanisvili

# Blind hints — clusters of low coefficients (semi-one-sided-6)

Statements: `blind_statements_A.md`. These hints give the main idea and the order of the lemmas, without proofs.

**Main idea.** The numbers $\widehat{\delta v}(k)$ are the inner products $\langle v,C_k\rangle$, and $C_0=1$. So the cost is the reciprocal of the distance from $C_0$ to a span, that is, a quotient of two Gram determinants. One adds the clusters one after another. The determinant of a cluster, as a function of the position of the cluster, serves as a potential: it is monotone, it starts at the value $1$, and it is bounded. Because the positions are lacunary, the losses telescope.

**Order.**
1. Elementary facts on the $C_k$: a recursion $C_k\to C_{k+1}$; the part of $C_k$ above a given frequency; the degrees of the $C_k$ and the value of $D([0,k])$; the formula for the cost.
2. Statement 1: apply the recursion to all vectors at once, and compare the two Gram matrices.
3. Statement 2: factor $D(y+W)$ with a Schur complement, and use the minimum description of its quadratic form.
4. One step: let $A$ be the part of the head that is already treated, $B$ the next cluster, $\kappa\ge\max A$. The quotient $\mathrm{cost}(A\cup B)^2/\mathrm{cost}(A)^2$ is a quotient of determinants of two residual Gram matrices. Bound the residuals in the numerator from above by the vectors themselves. Bound those in the denominator from below by their parts above the frequency $\kappa$. The two residual matrices differ by a matrix of rank one, which gives a second bound, by a largest eigenvalue.
5. Statement 3: use step 4 with the first bound, then Statement 2 with $W=[0,w]$, then Hadamard's inequality.
6. Statement 4: check the distance condition; the numbers are integers.
7. Statement 5: duality. Multiply $h$ by the outer function that is large on $F$, normalized at $0$, and by the minimizer $v$. For the block $[1,L]$ take a partial sum of the reciprocal of the outer function and evaluate on $|z|=\frac12$.
8. Statement 6: for the clusters in $P$ use the second bound of step 4. The lower bound for the denominator is a bound for the inverse of a triangular Toeplitz matrix; rescale with $z\to z/2$.
9. Statement 7: combine Statement 6 with step 7.
