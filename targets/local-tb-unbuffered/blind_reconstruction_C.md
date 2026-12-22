Curated by Paata Ivanisvili

# Blind reconstruction C: local Tb theorem without buffer, negative part

**State of this file: work in progress, 22 December 2026, 04:25 PT.**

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
- 03:38 PT: `blind_hints_B.md` opened (level 2). 04:06 PT: `blind_hints_B2.md` opened (extended hints: statements of the main steps, no proofs). Everything below is proved here.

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

## 2. Plan of the proof of Claim A (found 04:06--04:25 PT with the hints; proofs follow)

- *Walk.* The walk of the hints; the pair (g,A) is linear in its start. After the first "toward" move A = g(W-a) and g stays constant until the next exit. At the start of a phase
  put w = -sA/D (s the sign, D the length of the first run) and v = g-w; then an immediate exit gives (v,w) -> (w/pi - v, 2v) with probability pi, an exit after a "toward" move gives (v,w) -> (-v, 2v) with
  probability at most 4 pi^2. Lyapunov function |v|^s + B|w|^s with B = 2^s pi^(1-s): contraction for small pi because pi*B*2^s = 4^s pi^(2-s) -> 0, i.e. because s < 2.
- *Operator T_0* (scales n_0 < m_1 < n_1 < ...; symmetric averaging kernels at scale 2^{-m_k}); ||T_0|| >= cL is tested on a function that oscillates just below the first run, where W_end - L = -L + O(1)
  with probability >= 1/2.
- *Correction T_1*: finite rank kernels K = sum b_a (x) psi_a + sum psi'_b (x) b'_b - sum gamma_ab psi'_b (x) psi_a with gamma_ab = <b_a,f'_b> = <f_a,b'_b>; the flux |P| is measured against e'_1 (resp. e_1).
  At the exit of a cube only the single combination g_Q e_1 + A_Q e_2 is cut; the (3,3) condition is A g Phi = g A Phi', true because both sides have the same coefficients. After the last exit (into Q_0) all remaining cubes
  have the coefficients of Q_0, so one kernel for this single combination absorbs the flux and nothing leaves Q_0. T_1 is bounded on L^1 and L^infty, hence on L^2.
