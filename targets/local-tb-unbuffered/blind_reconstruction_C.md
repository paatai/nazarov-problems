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

## 3. The stopped walk (complete proof)

Fix s in (1,2), pi = 2^{-nu}, r = 4/pi, L = 2^N, delta(j,n) = 2^{N-n} r^{-j}. The walk (a, sigma, j, n; W), its rules and the pair (g,A) are those of `blind_hints_B2.md`, Section 1:
runs move W to the target w = a + sigma delta(j,n) in steps of modulus <= 1; at a branching (W = w, delta > 1) with probability 1-pi "toward" (j+1, n+1), with probability pi "away" (j-1, n+1) if j >= 1, or "exit" if j = 0
(a := W, sigma := -sigma, n := n+1); stop when W = w and delta <= 1. In a run g is constant and A += g dW; at a branching A is constant and g becomes g_- = A/(W-a) ("toward") or g_+ = (g-(1-pi)g_-)/pi ("away", "exit").

**Lemma 1.** There are nu(s) and C(s) such that for pi = 2^{-nu(s)}, every N and every reachable state (also inside a run), every pair started there with g = 1 and |A| <= 1 satisfies E(|g_end|^s + |A_end|^s) <= C(s).

*Proof.* (0) A phase begins at the start of the walk or just after an exit. Then W = a and j = 0; the first run of the phase has length D = delta(0,n).
Each branching raises n by one and delta <= 2^{N-n}, so there are at most N branchings.

(1) *Aligned pairs.* If A = g(W-a) at some moment of a phase, then this stays true until the end of the phase, g does not change until the next exit, and it does not change at the exit: in a run both sides change by g dW;
at a branching |W-a| = delta > 1, so g_- = A/(W-a) = g and g_+ = g. At the end |A_end| = |g| delta <= |g|.

(2) *One phase.* Let a phase begin with (g,A), length D, sign sigma. Put w = -sigma A/D and v = g - w. After the first run A + g sigma D = sigma D v.
If D <= 1, the walk stops: g_end = v+w, |A_end| = D|v|. If D > 1, then g_- = v and g_+ = v + w/pi. Hence:
 - *toward* (probability 1-pi): the pair is aligned with g = v;
 - *exit* (probability pi, since j = 0): new phase with a' = W, sigma' = -sigma, D' = D/2, A' = sigma D v, so w' = -sigma' A'/D' = 2v and v' = g_+ - w' = w/pi - v.
After "toward", j = 1 and the pair stays aligned with g = v. An exit from there needs the walk j to return to 0. For the walk without stopping (stopping can only prevent an exit), let e_i be the probability of an exit when j = i:
 e_1 = (pi/(1-pi)) e_0 (gambler's ruin with drift) and e_0 = pi + (1-pi) e_1, so e_1 = pi^2/(1-pi)^2 <= 4 pi^2 for pi <= 1/2. At such an exit g_+ = v and A' = v(W-a) = v sigma D_e with D_e = delta(0,n_e), so D' = D_e/2,
 w' = 2v and v' = v - 2v = -v. If there is no exit, the walk ends with |g_end| = |v|, |A_end| <= |v|.

(3) *Contraction.* Let F_n(v,w) be the expected value of |g_end|^s + |A_end|^s for a phase that begins at depth n with data (v,w). Put B = 2^s pi^{1-s} >= 1. Claim: F_n(v,w) <= 4(|v|^s + B|w|^s).
If D = 2^{N-n} <= 1, then F_n <= |v+w|^s + |v|^s <= 2^s(|v|^s+|w|^s) and 2^s <= 4. If D > 1, use (2) and induction over n (all later phases have larger n):
 F_n(v,w) <= 2|v|^s + 4 pi (|w/pi - v|^s + B|2v|^s) + 16 pi^2 (|v|^s + B|2v|^s).
With |w/pi - v|^s <= 2^{s-1}(pi^{-s}|w|^s + |v|^s) the coefficient of |w|^s is 4*2^{s-1} pi^{1-s} <= 4B, and the coefficient of |v|^s is
 2 + 4[2^{s-1} pi + 4^s pi^{2-s} + 4 pi^2 + 4*4^s pi^{3-s}].
**Because s < 2**, the bracket is <= 1/2 for pi small enough (depending on s only), so this coefficient is <= 4. This proves the claim.

(4) *Start in the first run of a phase*, W = a + sigma xi, 0 <= xi <= D. If D <= 1, the walk stops after this run with g = 1, |A| <= 1+D. If D > 1, the pair at the end of the run is that of a phase with g = 1 and A_0 = A - sigma xi:
 |w| = |xi/D - sigma A/D| <= 2, |v| <= 3, so the expectation is at most 4(3^s + 2^s B).

(5) *Start in a later run of a phase* (or at its end). Let delta = delta(j,n) be the length of the current target and delta_- that of the previous one: delta_- = 2r delta or 2 delta/r. W = a + sigma xi with xi between delta and delta_-, so xi <= 2r delta.
If delta <= 1, the walk stops after this run with g = 1 and |A| <= 1 + 2r. If delta > 1, then at the end of the run g_- = (A + sigma(delta-xi))/(sigma delta), |g_-| <= 2+2r. Let e = g - g_-.
 - "toward": aligned with g_-.
 - "away" (j >= 1): g_+ - g_- = e/pi, A is unchanged, the next target has length delta r/2, and at the next branching the new value of A/(W-a) is g_+ - (2/r)(g_+ - g_-) = g_+ - e/2. So e is halved and g grows by at most |e|/pi.
 - "exit" (j = 0): new phase with A' = sigma delta g_-, so w' = 2 g_-, v' = g_+ - 2 g_- = e/pi - g_-.
So along consecutive "away" moves |g|, |g_-| and |e| stay below some G = G(s) (geometric series of the e's). Hence: a stop gives |g_end|, |A_end| <= G; an aligned pair with |g| <= G costs at most 2G^s, plus, with probability at most 4 pi^2,
a phase with |v| = |g|, |w| = 2|g|, that is at most 4(1 + 2^s B) G^s by (3); an exit costs at most 4((G + G/pi)^s + B (2G)^s) by (3). All bounds depend on s only. QED

*Check.* `code_blind_C/walk_exact.py` computes the expectation exactly for all reachable states and starting points: for pi = 2^{-nu} small it is independent of N (e.g. s = 1.5, nu = 5: 7.126e4, 7.610e4, 7.656e4 for N = 10, 20, 40;
s = 1.9, nu = 50 and s = 1.95, nu = 100: constant for N = 120, 240, 480); for pi too large it grows with N (s = 1.95, nu = 3), and for s > 2 it grows for every pi tried.
