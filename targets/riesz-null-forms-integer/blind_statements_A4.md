Curated by Paata Ivanisvili

# Statements only: duality s ↔ d−s and small codimension (Theorems 8, 9, 10, 11)

(Remark for the coordinator: the duality for kernels that are sums of monomials, and Theorem 9, are already verified in `targets/square-function-sio-direct/AUDIT.md`, Part 3. New are Theorem 8(a) for general kernels, the rational form of the kernels in (b) if d is even, and Theorem 11.)

Level 1. Prove or refute the statements below from this file alone. No proof and no method is indicated here. The definitions of a kernel of order s, of p_s, of (A1), (A2), (A3), and of a *positive pair* (s,d) are those of `blind_statements_A2.md`, Section 1 (the same as in `blind_statements_A.md`). The consequences of positivity are the Theorem 2 of `blind_statements_A.md`; they are not repeated here.

## 1. A class of kernels

Let s = 2H−1 with an integer H ≥ 2. A kernel B of order s *belongs to the class 𝓛* if B = VL, V = P∂_P−Q∂_Q+(P−Q)∂_R, where

- L is a finite sum Σβ(u,v)(P^{u−H}Q^{v−H}−P^{v−H}Q^{u−H})R^{1−u−v} over pairs of integers u > v, β(u,v) real;
- L = (P−Q)(PQ)^{−H}R^{1−H}Σ_{k=0}^{K}(D/(PQR))^kW_k(P,Q,R), D = P²+Q²+R²−2PQ−2QR−2RP, W_k a polynomial, symmetric in P and Q, homogeneous of degree H−1+k, with W_k(1,0,1) = 0;
- B satisfies (A1).

(It is known that such a kernel satisfies (A2).)

## 2. Claims

**Theorem 8.** Let d ≥ 2 be an integer, s > 1 real, d−s > 1, and let (s,d) be positive.
(a) If 2s−d ≥ 1, then (d−s,d) is positive.
(b) If s is an odd integer and (s,d) is positive with a kernel of the class 𝓛, then (d−s,d) is positive. If moreover d ≥ 2s is even, then (d−s,d) is positive with a kernel that is a rational function of P, Q, R (a finite sum of monomials with integer exponents).

**Theorem 9.** Every pair (s,d) with s > 1 real, d an integer and s < d ≤ s+13 is positive. Hence (s,d) is positive whenever 1 < s < d and min(s,d−s) ≤ 13.

**Theorem 10.** (i) The following pairs are positive: (41,56), (39,56), (37,56), (32,53), (30,53), (28,53), (26,53), (24,53), (22,53), (20,53), (18,53), (16,53), (14,57), (16,65), (15,76), (14,115). (ii) (n,d) is positive for all integers 1 < n < d ≤ 53; (s,d) is positive for all real s and all integers d with 1 < s < d ≤ 51.

**Theorem 11.** No pair (s,d) with s ≥ 61 and d−s ≥ 32 is positive.

## 3. What may be used as black boxes

- Theorem 3 of `blind_statements_A.md`: (i) if (s,d′) is positive and s < d < d′ (d an integer), then (s,d) is positive, with the same kernel; (ii) if (s′,d′) is positive, d < d′ is an integer and 1 ≤ j ≤ d′−d is real with 1 < s′−j < d, then (s′−j,d) is positive.
- Every (s,d) with 1 < s ≤ 13 is positive (Theorem 1(a) there). For s = 13 there is one kernel of the class 𝓛 with which (13,d) is positive for every integer d ≥ 15.
- The pairs (15,56), (17,56), (19,56), (2k+1,53) for k = 10,…,18, (43,57), (49,57), (49,65), (61,76), (101,115), (201,214), (401,412) are positive, with kernels of the class 𝓛.
- Theorem 6 of `blind_statements_A2.md`: no pair (s,d) with s ≥ 32 and d−s ≥ 60 is positive.
- Textbook facts: Funk–Hecke formula, Gegenbauer polynomials, Beta integrals, classical transformation and summation formulas for hypergeometric series, Fourier, Laplace and Mellin transform.

## 4. Not claimed

- Nothing for the pairs with 14 ≤ min(s,d−s) ≤ 31 outside the ranges above.
- In Theorem 8 nothing is claimed for general kernels if 2s−d < 1.
