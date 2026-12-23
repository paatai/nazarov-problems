Curated by Paata Ivanisvili

# Hints (target large-spaces-4, constructor A)

For the blind reader, to be opened only if a reconstruction from `blind_statements_A.md` is stuck. The hints are ordered from weak to strong.

## Theorem 1

1. From d(K) >= 1 - eps: for every b >= 0, b != 0, there is w in K such that |w| is close to b/|b|_2 in the Euclidean norm. How close?
2. Given a target a and a vector v in a multiple of K, let S be the set of coordinates where |v_j| is below a threshold times a_j. Apply hint 1 to b = a restricted to S, and add a suitable multiple of w or of -w to v. The two choices of sign allow one to use a second-order (convexity) estimate for a potential of the form sum_j a_j^2 phi(|v_j|/a_j), with phi constant below the lower threshold and zero above the upper threshold.
3. The change of the potential outside S is controlled by the square norm of the error in hint 1, divided by the square of the distance between the two thresholds. So the thresholds can be close to each other when eps is small.
4. Fix two thresholds and repeat the step until the failing mass is a power larger than 1 of the initial one. What does this cost, by the Cauchy-Schwarz inequality?
5. Lower the thresholds by a fixed amount of order sqrt(eps) in each round, as long as the total drop is at most a constant; afterwards halve them. First replace a by a vector with coordinates at least of order m^{-1/2}.
6. For (b), start with a vector of K itself and with thresholds slightly below 1.

## Theorem 2

1. Take K as the closed convex hull of the vectors +-s^b b, b >= 0, |b|_2 = 1, for a suitable choice of signs s^b.
2. Choose the signs so that the sums of s^b_j b_j over all edges of a hypergraph are small. Only the vertices where b_j is large matter, and there are few of them.
3. On these few vertices the hypergraph is a forest if its girth is large; then the signs can be chosen edge by edge.
4. Given N sign vectors, colour each vertex by its N signs and use the chromatic number.

## Proposition 3

1. If no v in Lambda K satisfies |v_j| >= a_j for all j, separate, for every sign vector tau, Lambda K from the set of v with tau_j v_j >= a_j for all j.
2. Consider a random walk on the sign vectors that flips one coordinate at a time, with probabilities given by the vectors of hint 1. Its drift in the norm N is small, but its steps are not small.
3. Subtract the drift, stop the walk when the accumulated time reaches Lambda, and compare with the martingale cotype inequality.
