Curated by Paata Ivanisvili

# Blind reconstruction C: local Tb theorem without buffer, negative part

**State of this file: first version, 22 December 2026, 03:40 PT. No claim is decided yet.**

| claim | verdict so far |
|---|---|
| A (p, q in (1,2), d >= 3, 1/p+1/q > d/(d-1)) | NOT YET RECONSTRUCTED |
| B (all p, q in (1,infty) with 1/p+1/q > d/(d-1)) | NOT YET RECONSTRUCTED |
| C (all cubes) | not started |
| D (truncations) | not started |

## 0. What was read, and when

- 02:39 PT: the rules, `blind_statements_A.md`, `blind_statements_B.md`. In the same command I listed the names and sizes of the files of the target
  folder, before I had read the rule that forbids this listing. No other file of the folder was opened.
- 02:40--03:37 PT: own attempt without hints (level 1), Section 1.
- Hints: not opened yet.

## 1. Own attempt without hints (02:40--03:37 PT)

Put s = 1/p+1/q-1 = 1/p-1/q' = 1/q-1/p'. The condition of Claim A is s > 1/(d-1).

1. *Meaning of the threshold.* s > 1/(d-1) says that W^{1,p}(R^{d-1}) is not contained in L^{q'}(R^{d-1}): there is a number a with (d-1)/q' <= a < (d-1)/p - 1, and
   r^{-a}, r = |x'|, x' in R^{d-1}, is not in L^{q'} although its gradient is in L^p. In R^d these are functions with a singularity on a curve. The positive theorem has s <= 1/d,
   the same condition in R^d.
2. *Two kinds of large operators that cannot be counterexamples.*
   (i) T = sum_{k<=N} phi_k * with phi_k = 2^{kd} phi(2^k .), int phi = c != 0. For a unit cube Q, int_Q T b = int b T*1_Q and T*1_Q = cN - (c/2) log_2(1/dist(y, bd Q)) + O(1) near a face.
   The logarithm is in every L^{p'}(Q) with a norm independent of N, so for avg_Q b = 1 and ||b||_p <= C the mean of T b over Q is cN + O(1).
   (ii) Dyadic paraproducts T f = sum_{R in S} <f>_R |R|^{1/2} h_R with a dense family S (all cubes of N generations): the averages M_k of b_Q satisfy E M_k = 1, so the square function of T b_Q has mean square >= N.
   If the test functions avoid the cubes of S exactly, then S is sparse and T is bounded.
   So the mean of b_Q must be carried in a way that uses signs and the boundary of Q: T b_Q may be large outside Q.
3. *Not found at this level:* the operator itself and the choice of b_Q for all cubes.
