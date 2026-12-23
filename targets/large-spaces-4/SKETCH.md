Curated by Paata Ivanisvili

# Sketch (target large-spaces-4; N141, N142; constructor A)

Task received 04:17 PT, first version 05:56 PT, final version of this sketch 06:46 PT, 22 December 2026.

**Main problem:** FD-Q3, the finite-dimensional core of N141: is L(K) <= phi(d(K)) for all compact convex symmetric K in B_2^m? Known (large-spaces-3): L(K) <= C(c)(ln em)^{gamma/2}.

**Outcome:** no solution. Two partial results with complete proofs and one structural statement are in `constructor_A.md`.

## Ideas and what became of them

1. *One sign pattern (or a bounded list) for all b*, by a fixed point or minimax argument. Refuted: Theorem 2, from hypergraphs with large chromatic number and large girth. This holds even for d(K) = L(K) = 1.
2. *Potential argument for d(K) close to 1.* Survived: Theorem 1. For every b there is w in K with | |w| - b/|b| |_2 <= sqrt(2 eps); a potential with a bounded second derivative, combined with +-w, needs thresholds that drop by only about sqrt(eps) per scale, so the failing mass becomes doubly exponentially small in eps^{-1/2} before the thresholds reach 1. After that the thresholds are halved, as in the logarithmic theorem.
3. *Random walk on sign patterns, driven by the vectors that witness a large L(K).* Survived as a structural statement (Proposition 3): a large L(K) gives a bounded martingale with steps +-2 a_j e_j and a large total square function. This re-proves the case of martingale cotype 2 (known class) and shows what a counterexample has to provide.
4. *Product maximization* (method of the complex plank theorem) for general K. Failed: only a first-order condition at the maximum is available.
5. *Bang's lemma for non-symmetric matrices* (one linear lift instead of all lifts in K). Side question, open: is there an absolute R such that for every real matrix M with unit diagonal some x in [-R,R]^m has |(Mx)_j| >= 1 for all j? Known for symmetric M with R = 1 (Bang). Cyclic shifts with one sign change need R = (1+q)/(1+q^m), close to 2 for large m (`code_A/check_lin_facts.py`). Local searches for m <= 6 found nothing larger (`code_A/lin_search.py`, `lin_m5.txt`, `lin_m6.txt`). A discrete version with x in {-2,0,2}^m fails for m = 4 (`code_A/lin_discrete.py`, `lin_discrete_m4.txt`; verified in `check_lin_facts.txt`). This does not decide FD-Q3.
6. *Random selections* of a vector of K for every b. Failed as a source of counterexamples (heuristically the random errors average out).

## Smallest open case

Is L(K) bounded for all K with d(K) >= c_1, for some fixed c_1 < 1? By Theorem 1 a failure with d(K) >= 1 - eps needs ln(em) > exp(c_0 eps^{-1/2}).
