Curated by Paata Ivanisvili

# Hints of level 2 for the blind reconstruction of part 2 (N210, saturated case in the plane, q small)
To be read only after an attempt with `blind_statements_A2.md` alone. No proofs here; only the main idea and the order of the lemmas.

## Main idea
Let s be an open path with n sites from 0. One shows that, outside an event of probability e^{-cn}, EVERY such s has linearly many places at which it can be changed without changing the number of sites,
in such a way that the changes at different places can be combined. There are four kinds of places:
bump (gives two more sites, the end of the path pays), free turn, flexible box of fixed side K_0, free region of large fixed side K.
A free region is a region in which s leaves some slack compared with the longest possible trace. A path without the first three kinds of places and without free regions would have to be
    10|(almost) a longest trace in most K-squares, but longest traces have a positive density of flexible boxes. This contradiction is a comparison of two linear rates, lambda^h < lambda; no estimate for the
event "0 is in a finite cluster" or for fjords is needed, because the squares visited by s are controlled by a union bound over connected sets of squares.

## Order of the lemmas
1. (Counting lemma.) m bumps, or m free turns, or m disjoint flexible boxes, or m disjoint free regions give at least 2^{cm-1} open paths with n sites from 0. For free regions the definition must ask for a
   change for EVERY path with the given trace in the region, because the order in which the pieces outside are joined may change after earlier modifications.
2. (Statement F.) An open site without closed neighbour that is not in s but next to s has all four neighbours in s, unless there is a bump or a free turn near it.
3. (Filling.) For small q the sites without closed neighbours contain a giant connected set in most K-squares (contours of closed sites and their neighbours). By 2 a path without bumps and free turns that visits
   such a square covers at least 0.65 of it.
4. (Re-linking along the boundary of a domain.) Extension of the re-linking lemma of part 1 from a square to a domain made of blocks of side 40, once with the domain inside, once with the domain outside
    20|   (then the two unbounded parts of the path inside the domain have only one end each on the boundary). Only O(1) layers at the boundary are used, and they must be open.
5. (Domains with open boundary.) In a typical K-square Q there are domains R' in R in Q, |Q \ R'| <= 16 theta K^2, whose boundary layers of width 40 are open: remove the clusters of bad blocks that touch the boundary.
6. (All lengths.) Let m(Q) be the longest open trace in Q. With 4 for the complement of R' one obtains one path z inside R with |z| >= m(Q) - 16 theta K^2 between two fixed neighbouring sites. Fully open squares
   of side 1000 serve as adjusters (fingers): all even lengths between 0.05 K^2 and |z| - O(1) are possible, each in at least two ways. With 4 for R: if |s cap R| is between 0.1 K^2 and |z| - O(1), R is free for s.
7. (Statement G, lambda^h < lambda.) Resampling of one K_0-square B: put B into the state "many fully open rooms of side C/q, with doors, along one path H". H has higher density than the typical longest trace,
   so a longest trace for the new environment must use almost all of H, and passes one room cleanly; the mirror image of the passage is a second filling. Average over B.
8. (End.) Partition into K-squares; a union bound over the connected sets V of squares shows that every large V has at most e|V| untypical squares. If s has few places of all four kinds, 3 and 6 give
   n >= |V|(lambda - 5e)K^2 and the penalised maximum gives n <= |V|(lambda^h + 2e)K^2 + small terms. Contradiction if lambda - lambda^h is 200e.
