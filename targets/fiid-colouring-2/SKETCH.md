Curated by Paata Ivanisvili

# N193, factor-of-iid colourings of regular trees: sketch of ideas

Start 02:20 PT, 22 December 2026. This version 03:05 PT.

Question (Lyons and Nazarov, 2011, Section 5): the least number chi(d) of colours of a proper colouring of the d-regular tree T_d that is a factor of iid. Known in this project: chi(3)=chi(4)=3, chi(5) in {3,4}, chi(6)=4, chi(d) in {4,5} for d=7,8,9, chi(d) in {5,6} for d=10,...,13.

## Idea 1 (survives, being written): one colour class first, then the forced greedy rule with one colour less

Phase 1. A synchronous local rule with finitely many rounds constructs an independent set I. A vertex is "available" as long as it has no neighbour in I and has not been activated. In round n an available vertex with i available neighbours is activated with probability pi_n(i); vertices with few available neighbours are preferred. An activated vertex without activated available neighbours joins I. Activated vertices with an activated neighbour are given up; they have to be coloured in phase 2.

Phase 2. The forest F = T_d minus I is coloured with q = k-1 colours by the forced greedy rule of the paper on N193; the clock of a vertex depends on its degree in F.

Why this is computable: phase 1 leaves a branching structure with finitely many classes of directed edges (4J+1 classes for J rounds), with explicit generating functions with nonnegative coefficients. The scalar equation x=(1-t)g(x) of the paper becomes a vector equation x=G(x,t), and the condition x g'(x)<g(x) becomes "spectral radius of the matrix of partial derivatives of G is less than 1 along the largest solution".

Numerical exploration (not a proof): the condition holds for (d,q)=(7,3) with J=89 rounds (radius at most 0.961) and for (d,q)=(10,4) with J=162 rounds (radius at most 0.973). It would give chi(7)=4 and chi(10)=5. For d=8, 11, 14 the same rule fails clearly.

To do: complete proof of the criterion for several classes; certificate with directed rounding.

## Idea 2 (heavy, set aside): localization

Free k-colouring as strong solution of a localization equation, as in the October 2026 manuscript on the free Ising model. For the Ising model the influence of a vertex on its neighbour is at most tanh(beta) in every external field. For colourings it can be equal to 1 in some fields. One would need contraction on average in the planted environment, at all times. No complete argument.

## Idea 3 (failed): greedy rules that treat all colours at once

All rules whose decisions depend on the number of uncoloured neighbours and on the list of available colours, also with rates that depend on the colour. The colour-symmetric rules fail for (5,3), (7,4), (10,5) by the earlier work on N193. A numerical search over rates that depend on the colour did not find a successful rule for (5,3) and (7,4); the best rates take one colour class after the other. This led to Idea 1.

## Idea 4 (opposite direction, failed): lower bounds beyond the first moment

The entropy inequality (d/2) H(edge) >= (d-1) H(vertex) holds for the free k-colouring with positive margin log k + (d/2) log(1-1/k): 0.0849 for (d,k)=(5,3), 0.0917 for (9,4), 0.1590 for (13,5). For pairs of 4-colourings of T_9 with symmetric overlaps the corresponding first moment exponent is positive for every overlap. So these inequalities cannot exclude the smaller value for d=5, 9, 13.
