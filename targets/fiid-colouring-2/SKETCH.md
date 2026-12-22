Curated by Paata Ivanisvili

# N193, factor-of-iid colourings of regular trees: sketch of ideas

Start 02:20 PT, 22 December 2026. Main problem: N193 (the only one of this task). Last update 04:00 PT.

Question (Lyons and Nazarov, 2011, Section 5): the least number chi(d) of colours of a proper colouring of the d-regular tree T_d that is a factor of iid. Known in this project before: chi(3)=chi(4)=3, chi(5) in {3,4}, chi(6)=4, chi(d) in {4,5} for d=7,8,9, chi(d) in {5,6} for d=10,...,13.

## Idea 1 (survives; gives chi(7)=4 and chi(10)=5): one colour class first, then the forced greedy rule with one colour less

Phase 1. A synchronous local rule with finitely many rounds constructs an independent set I. A vertex is "available" as long as it has no neighbour in I and has not been activated. In round n an available vertex with i available neighbours is activated with probability min(1,max(0,c_n-i)); so vertices with few available neighbours are preferred. An activated vertex without activated neighbours joins I. Activated vertices with an activated neighbour are given up; they are coloured in phase 2.

Phase 2. The forest F = T_d minus I is coloured with q = k-1 colours by the forced greedy rule of the paper on N193; vertices with many neighbours in F tend to come first.

Why this is computable: phase 1 leaves a branching structure with finitely many classes of directed edges (4J+1 classes for J rounds), with explicit generating functions with nonnegative coefficients. The point is a product structure: given the class of an edge, its two sides are independent. For this it is essential that activated vertices with an activated neighbour are given up. (If they stay available, the two sides are correlated and the correlation grows with every round.) The scalar equation x=(1-t)g(x) of the paper becomes a vector equation x=G(x,t), and the condition x g'(x)<g(x) becomes "the matrix of partial derivatives of G at the largest solution has spectral radius less than 1".

First attempts that failed, and why:
- random order greedy in phase 1 (density about 0.256 for d=7): the rest has average degree 4.6, too much for three colours;
- few rounds (J at most 20) or rates that are too fast: density at most 0.28, the chains explode;
- fixed thresholds computed for the infinite tree and applied to a finite graph: the fluctuations of the first rounds are amplified. This is a property of the finite simulation only.

With J=100 rounds the densities are 0.2985 (d=7) and 0.2496 (d=10), and the condition holds with spectral radius about 0.945 and 0.973. Certificate with interval arithmetic: `code_A/`. Report: `constructor_A.md`.

For d=8, 11, 14 the same rule fails clearly (numerically). Extracting two classes at the same time by a potential rule does not help for d=11: the rest has average degree at least 4.6, about 4.05 is needed.

## Idea 2 (set aside): localization, and the October 2026 manuscripts (lead 3)

*Free Ising model* (unrefereed preprint, DOI 10.83295/uj5s-f2rq). The free measure is written as the strong solution of an infinite system of stochastic equations that is driven by the innovations. The comparison of two solutions uses that the influence of a vertex on its neighbour is at most theta=tanh(beta) in every external field, and that (d-1) theta^2 <= 1. Does this give colourings?
- Directly not: the spins of a two-state model with soft interaction are not a proper colouring. A partition of T_d into the two spin classes of an antiferromagnetic free Ising model with theta=(d-1)^{-1/2} leaves inside each class average degree d(1-theta)/2, for instance 2.5 for d=8 and 5.1 for d=14. These classes have infinite components, and two (or three) colours are not enough for them by the known rules.
- For the free k-colouring in place of the Ising model the influence across an edge can be equal to 1 in some external fields (two colours left at both ends). So no deterministic bound holds. One would need a bound on average in the planted environment at all times, and the absence of a jump of the conditional expectations in time. For (d,k)=(8,4), (11,5), (12,5), (13,5) the second-moment number (d-1)/(k-1)^2 is 0.78, 0.63, 0.69, 0.75, less than 1, so this is a plausible way to the smaller value, but no proof is in sight. The smallest missing lemma: for the free 4-colouring of T_8 observed through independent Gaussian noise of any strength, the squared influences along paths of length r are summable on average.

*Strongly Rayleigh processes* (unrefereed preprint, DOI 10.83295/zq3p-fmpe). An invariant determinantal independent set in T_d has small density (at most 1/(d+1)), smaller than the greedy sets, so it gives no better colour class.

## Idea 3 (failed): greedy rules that treat all colours at once

All rules whose decisions depend on the number of uncoloured neighbours and on the list of available colours, also with rates that depend on the colour. The colour-symmetric rules fail for (5,3), (7,4), (10,5) by the earlier work on N193. A numerical search over rates that depend on the colour did not find a successful rule for (5,3) and (7,4); the best rates take one colour class after the other. This led to Idea 1. Choosing for a vertex the colour that does the least damage to the lists of the neighbours was tried in simulations; it is worse than Idea 1 (d=8: conflicts at 3.4 percent of the vertices, against 2 percent for Idea 1).

## Idea 4 (opposite direction, failed): lower bounds beyond the first moment (lead 2)

The entropy inequality (d/2) H(edge) >= (d-1) H(vertex) holds for the free k-colouring with positive margin log k + (d/2) log(1-1/k): 0.0849 for (d,k)=(5,3), 0.0917 for (9,4), 0.1590 for (13,5). For pairs of 4-colourings of T_9 with symmetric overlaps the corresponding first moment exponent is positive for every overlap (values between 0.09 and 0.25). So these inequalities, for one or two copies, cannot exclude the smaller value for d=5, 9, 13. For random regular graphs the best known lower bounds (interpolation method, Ayre, Coja-Oghlan and Greenhill) begin at the same degrees 6, 10, 15 for k=3, 4, 5. So an improvement must use a property of factors of iid that random graphs do not have.

## Idea 5 (not pursued): d=5 with a perfect matching

T_5 has a factor-of-iid perfect matching. Contracting it gives an 8-regular tree whose vertices are pairs with 6 admissible states. Colouring pairs at once is a look-ahead by one step. The forced greedy rule leaves about 5 percent conflicts for (5,3), much more than for (7,4) (about 1 percent), and removing one colour class first leaves for d=5 a two-colouring problem on a forest with infinite components: for finite components the class would need density 3/8, while greedy sets have 0.36 and the upper bound for independent sets in random 5-regular graphs is 0.3844. So for d=5 a different idea is necessary.
