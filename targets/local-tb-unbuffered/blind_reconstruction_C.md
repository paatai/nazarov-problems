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

## 4. The operator T_0 (complete proof)

**States.** Let Q_0 = [0,1)^d, D_n(R) the dyadic cubes of side 2^{-n} in R. Choose integers 0 = n_0 < m_1 < n_1 < m_2 < ... < m_K < n_K (gaps chosen later) with d(n_k - n_{k-1}) >= nu+1. Q_0 carries the start of the walk.
If R in D_{n_{k-1}}(Q_0) carries a state inside a run (W != w), all cubes of D_{n_k}(R) get the state after the next step of the run and c_k(R) = this step, |c_k(R)| <= 1.
If the state is a branching, exactly the fraction pi of the cubes of D_{n_k}(R) gets the "away" (or "exit") state, the others the "toward" state, and c_k(R) = 0. If R is stopped, so are its subcubes, and c_k(R) = 0.
K is large enough that all cubes of D_{n_K} are stopped. For a uniformly distributed point of a cube R in D_{n_k}, the states of the cubes containing it are distributed like the walk started at the state of R.
For R in D_{n_k}(Q_0) let (g,A) be the pair started on R at step k+1 with g = 1, A = 0, b_R^0 its final g and A_R its final A; b_R^0 is constant on the cubes of D_{n_K}, its mean over R' in D_{n_j}(R), j >= k, is the value g_j(R') of g after step j,
and by Lemma 1 avg_R(|b_R^0|^s + |A_R|^s) <= C(s).

**Kernel.** phi in C_c^infty(B(0,1)), phi >= 0 even, int phi = 1, phi_m = 2^{md} phi(2^m .). For R in D_{n_{k-1}}(Q_0) let chi_R in C_c^infty(int R), 0 <= chi_R <= 1, chi_R = 1 at distance >= 2^{1-m_k} from R^c, |grad chi_R| <= C 2^{m_k}.
 K_0(x,y) = sum_{k=1}^K sum_R c_k(R) chi_R(x) phi_{m_k}(x-y) chi_R(y),  T_0 the operator with kernel K_0.
K_0 is real and symmetric, K_0 in C_c^infty(int Q_0 x int Q_0). For fixed k only the cube R containing x and y contributes; the k-th term is <= C 2^{m_k d}, its gradient <= C 2^{m_k (d+1)}, and it vanishes for |x-y| > 2^{-m_k}.
Since the m_k are different integers, sum over k with 2^{-m_k} >= |x-y| gives |K_0| <= C|x-y|^{-d}, |grad K_0| <= C|x-y|^{-d-1} with C = C(d), independent of N and of the gaps.

**Test functions.** For a dyadic Q in Q_0 of side 2^{-n}, 0 <= n <= n_K, let k be minimal with n_k >= n and b_Q^0 = sum of b_R^0 over R in D_{n_k}(Q). Then avg_Q b_Q^0 = 1 and int_Q |b_Q^0|^s <= C(s)|Q|.
On Q, T_0 b_Q^0 has the following parts.
 (i) Steps j < k: |K_0^{(j)}| <= C 2^{m_j d} and int_Q |b_Q^0| <= C|Q|, m_j < n_{k-1} < n; together <= C 2^{(m_{k-1}-n_{k-1})d} <= 1.
 (ii) Step k: averages of |b_Q^0| over the cubes of D_{n_k}(Q) are <= C(s), so averages over balls of radius 2^{-m_k} are <= 2C(s), and this part is O(1).
 (iii) Steps j > k: a cube R in D_{n_{j-1}} lies in one R'' in D_{n_k}(Q). If it is in a run at step j, g is constant on R at step j, so b_Q^0 has mean g_{j-1}(R) on every cube of D_{n_j}(R). Hence on {x in R: dist(x,R^c) >= 3*2^{-m_j}}
 the part is c_j(R) g_{j-1}(R) + O(2^{-(n_j-m_j)} M), and on the remaining collar, of relative size <= C 2^{-(m_j-n_{j-1})}, it is O(M), where M is the largest mean of |b_Q^0| over cubes of D_{n_j}, for all Q and j.
 M depends only on the walk (on N), not on the gaps.
The main parts add up to sum_j c_j(R) g_{j-1}(R) = A_{R''} on R'' (A grows by g dW in runs only). With gaps large enough (depending on N), T_0 b_Q^0 = A_Q + O(1) + E_Q on Q with A_Q := A_{R''} on R'' and ||E_Q||_{L^s(Q)}^s <= |Q|.
So **||T_0 b_Q^0||_{L^s(Q)}^s <= C(s,d)|Q|**, C independent of N. For smaller cubes, n > n_K, |T_0 1_Q| <= C 2^{(m_K-n_K)d} <= 1.

**Norm.** The first run has L = 2^N steps c_k(Q_0) = 1 (k = 1,...,L); step L+1 is the first branching. Let h = sum of +-1_R over R in D_{n_{L+1}}(Q_0), where in every cube of D_{n_L} both the "toward" and the "exit" subcubes are divided into halves with +1 and -1.
Then int h = 0 on every cube of D_{n_L}, so the steps j <= L give O(L 2^{-(n_L-m_L)}); step L+1 has no kernel; for j >= L+2, h is constant on the cubes R of D_{n_{j-1}}, and step j gives c_j(R) h up to an error O(1) on a collar of relative size C 2^{-(m_j-n_{j-1})}.
So T_0 h = h (W_end - L) + small, and ||T_0 h||_2 >= (L-1) P(W_end <= 1)^{1/2} - 1. After "toward" (probability 1-pi) and no later exit (probability >= 1 - 4pi^2, Lemma 1(2)), W_end = delta_end in [0,1].
Hence **||T_0||_{2->2} >= L/2 - 2** (for pi <= 1/8), with ||h||_2 = 1.
