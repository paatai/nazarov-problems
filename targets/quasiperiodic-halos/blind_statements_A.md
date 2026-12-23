Curated by Paata Ivanisvili

# Statements only (target `quasiperiodic-halos`, problem N223): Lebesgue constants of planar quasi-periodic sets

Prove or refute the claim from this file alone. No proof is given here.

## Setting
- e(t) = exp(2 pi i t). For real t, {t} in [0,1) is the fractional part. |x| is the Euclidean norm.
- For a finite set R in Z^2 let ||R|| = int_{[0,1]^2} | sum_{k in R} e(k . xi) | d xi (the Lebesgue constant of R).
- F: R^2 -> [0,1] is a Lipschitz function with compact support, and F = 1 on some disc of positive radius.
- theta in R^2 is **Diophantine**: there are c_0 > 0 and s >= 0 with dist(l theta, Z^2) >= c_0 l^{-s} for all integers l >= 1. (Almost every theta has this property, with every s > 1/2.)
- For N >= 1 let R_N = { k in Z^2 : {k . theta} < F(k/N) }.
  So R_N contains all k with F(k/N) = 1 (the lattice points of a dilated disc) and lies in the N-dilate of supp F; where 0 < F < 1 it is a quasi-periodic set of density F(k/N).

## Claim

**Theorem.** Let F and theta be as above. There are c > 0 and N_0, depending only on F, c_0 and s, such that ||R_N|| >= c (log N)^2 for all N >= N_0.

## Published results that may be used as black boxes
- [JKS] Ph. Jaming, K. Kellay, C. Saba, *The Littlewood problem and non-harmonic Fourier series*, Math. Ann. 389 (2024), 1939-1961, DOI 10.1007/s00208-023-02692-w, arXiv:2303.10919, Theorem 1.1. In particular
  (part iii): if l_1 < ... < l_n are real with |l_j - l_k| >= |j - k| for all j, k, and a_1, ..., a_n are complex, then for T >= 72
  (1/T) int_{-T/2}^{T/2} | sum_k a_k e(l_k t) | dt >= (1/122) sum_{k=1}^{n} |a_k|/(k+1).
- Standard facts on Fourier series, the Erdos-Turan inequality, the Poisson summation formula.

## Context (known before)
- For every finite R in Z^2 that contains the lattice points of a disc of radius N one has ||R|| >= c log N. For convex sets, and for sets with several other regularity assumptions, a lower bound of order (log N)^2 is known; for general sets
  { k : |k| <= N } in R in { k : |k| <= C N } it is an open conjecture.

## What is NOT claimed
- Nothing is claimed for general R. The function F and the vector theta are fixed; c is not claimed to be uniform over F with a given support.
- No statement with (log N)^n in dimension n >= 3 is claimed.
- Theta that are not Diophantine, and halos with several frequencies, are not treated.

## What to deliver
VALID (with your own complete proof), VALID WITH FIXES, INVALID (counterexample or exact failing step), or NOT RECONSTRUCTED (name the smallest missing step). Numerics are evidence only.
