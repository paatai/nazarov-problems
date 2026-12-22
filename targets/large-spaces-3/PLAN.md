Curated by Paata Ivanisvili

# Plan (target `large-spaces-3`, problems N142 / N141, constructor A)

Started 22 December 2026, 01:30 PT. Choice: option (1), "is largeness determined by finite subsystems?", for general Banach spaces X in L^2.
The files of `large-spaces-2` stay unchanged.

## The question in coordinates
K = coefficient body of the unit ball of X, a convex symmetric bounded subset of l^2 (complete norm = K is "sigma-convex").
Finitely C-large: every positive unit vector on a finite set of indices is dominated there by the moduli of some v in C K.
Large: every positive unit vector a of l^2 is dominated by one v in C' K.
Known: closed K, solid K, uniformly large interval sections of the closure: yes.

## Ideas to test
A. Counterexample by gluing: finite bodies K_n which are large, whose large solutions need a coordinate "switch" that cannot be kept in the limit
   (X = kernel or range of an operator, X = c_0-type or l^1-type sum, James-type norms).
B. Counterexample with X = a separable space whose weak* closure is large (X^** or the closure is large, X is not).
C. Proof by Baire category: the sets of a that are solvable with constant C; perturbation of a and of the solution.
D. Proof by a selection of finite solutions F_N: differences F_N - F_M are small in weak topology; convex combinations destroy the lower bounds.

## Kill tests
A/B: the closure of K must be large (automatic). For each candidate find a target a with no solution in X; first test: X of codimension one in, or c_0-like inside, a large space.
C: test on X = c_0-like spaces where the answer is yes for a trivial reason (truncation), then on X without bounded projections.
D: test on X = C(T), U(T).
If a candidate has uniformly large interval sections of the closure (result (iv) of the sheet), it is dead.
