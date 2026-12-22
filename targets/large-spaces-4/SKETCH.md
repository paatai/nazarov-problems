Curated by Paata Ivanisvili

# Sketch (target large-spaces-4; N141, N142; constructor A). Task received 04:17 PT, 22 December 2026

Status: work in progress. Nothing below is claimed as proved unless it is marked "exact"; complete proofs go to `constructor_A.md`.

Main problem: FD-Q3 (N141, finite-dimensional core). Is L(K) <= phi(d(K)) for symmetric convex K in B_2^m? Known (targets/large-spaces-3): L <= C (ln em)^{gamma/2}.

Notation: N = support function of K, a norm on R^m with N(x) <= |x|_2. For b >= 0 and signs s, sb = (s_j b_j).

- (D)  for every b >= 0 there is s with N(sb) >= c|b|_2.        (one sign pattern for each b)
- (L)  for every a there is s with N(sb) >= <a,b>/L for all b >= 0. (one sign pattern for each a, for all b)
- (U)  there is s with N(sb) >= eps|b|_2 for all b >= 0.        (one sign pattern for everything; (U) implies (L) with L = 1/eps for all a)

## Reformulations (exact)

- R1. (L) fails for a at level L iff every orthant s contains sT_s, T_s >= 0, <a,T_s> = 1, N(sT_s) < 1/L.
- R2. (geometric, a flat) A symmetric convex set D in R^m that contains m^{-1/2}B_2^m and meets every facet of L*B_1^m: must it contain a box prod[-s_j,s_j] with |s|_2 >= m^{-1/2}/c? "Yes for all D as soon as L >= phi(c)" is FD-Q3 for flat a.
- R3. (random walk) In the situation of R1 the walk on {-1,1}^m that flips the j-th sign with probability proportional to T_s(j) has a small drift in the dual norm: a bounded near-martingale with many steps of size >= 2c. This gives a short proof of FD-Q3 for spaces of martingale cotype 2 and shows what a counterexample needs: long bounded martingales whose steps are +-x_j with predictable signs.
- R4. (elimination) For every set S and every sign pattern on S, a product measure on the other signs removes all coordinates outside S (Poincare-Miranda). So the sets in R1 pass to coordinate sections.

## Ideas

1. Prove (U) by a fixed point or minimax argument. Dead: (U) is false even for c = 1, see below.
2. Product maximization (method of the complex plank theorem) for general K: at a maximum v of int log|v| dmu over K, int log|1+t f/v| dmu <= log(1+|t|) for all f in K. Gives mu{|v| < theta} <= C theta^2 only.
3. Kadison-Singer partition into free sets and linear lifts: leads to the linear model LIN (M with unit diagonal and bounded norm on l_2^m; is there x in [-R,R]^m with |(Mx)_j| >= 1 for all j, R = R(|M|)?).
4. Counterexample by sign locking (continuity in an additional variable): gives only L ~ c^{-2} so far.

## (U) is false (c = 1), idea

Let H be an n-uniform hypergraph without proper 2-colouring and with girth > n/eps^2 (Erdos-Hajnal, Lovasz). For every unit b >= 0 there are signs s_b with |sum_E s_b b| <= 2 eps sqrt n for ALL edges E: only the vertices with b_j > eps/sqrt n matter, they are at most n/eps^2 many, so the edges induce a forest on them and can be balanced one after the other. K = conv{+-s_b b}: (D) holds with c = 1, but every sign pattern s has a monochromatic edge E, and N(s 1_E) <= 2 eps |1_E|_2.
