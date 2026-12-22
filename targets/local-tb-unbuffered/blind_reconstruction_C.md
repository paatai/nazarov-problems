Curated by Paata Ivanisvili

# Blind reconstruction C: local Tb theorem without buffer, negative part

**State of this file: first version with verdicts (A, B, C valid with complete proofs), 22 December 2026; Section 11 and the final reading in progress.**

| claim | verdict | where |
|---|---|---|
| **A** (p, q in (1,2), d >= 3, 1/p+1/q > d/(d-1)) | **VALID**, complete proof | Sections 3, 4, 5 |
| **B** (all p, q in (1,infty), d >= 3, 1/p+1/q > d/(d-1)) | **VALID**, complete proof (for d = 3 it is Claim A; the case p < 2 <= q needs a modified walk with two companions and a horizontal transport inside Q) | Sections 6--9 |
| **C** (all cubes with sides parallel to the axes) | **VALID**, complete proof, and for all p, q in (1,infty) with 1/p+1/q > d/(d-1) (this is also a second proof of A and B); algebra checked in a finite model (`code_blind_C/claimC_algebra.py`) | Section 10 |
| **D** (truncations) | **YES for 1/p+1/q <= 1** (from the source's Theorem 2.10), and, if all cubes (not only dyadic ones) have test functions, for p, q in (1,2], 1/p+1/q < 1+1/(d max{p,q}) (two published theorems); **not decided** in the rest of the range. Partial result for all p, q > 1: the norms are o(log(1/delta)); the operators of A--C are no counterexample for truncations | Section 11 |

Level 2 (hints used): own attempt 02:40--03:37 PT without hints (Section 1); then `blind_hints_B.md` (03:38 PT) and `blind_hints_B2.md` (04:06 PT). From the hints: the walk and its two companions, scales, averaging kernels, finite rank kernels, chains leaving Q, the exit condition,
and for Claim B the remark on extra steps and on the difference hA - gB. Own: all proofs; the absorption at the last exit (no chain leaves Q_0); the type II rule (drift without noise from a paraproduct kernel) and Lemma 3; the exit kernel with an extra ball and the cancellation of the horizontal fluxes.

## 0. What was read, and when

- 02:39 PT: the rules, `blind_statements_A.md`, `blind_statements_B.md`. In the same command I listed the names and sizes of the files of the target
  folder, before I had read the rule that forbids this listing. No other file of the folder was opened.
- 02:40--03:37 PT: own attempt without hints (level 1), Section 1.
- 03:38 PT: `blind_hints_B.md` opened (level 2). 04:06 PT: `blind_hints_B2.md` opened (extended hints: statements of the main steps, no proofs). Everything below is proved here.
- 04:56 PT: the source paper (arXiv:1206.0907v2, Sections 1--3), after the proofs of Claims A and B were on file; used in Section 11 only.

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

*Check.* `code_blind_C/walk_exact.py`, `walk_smallpi.py` compute the expectation exactly for all reachable states and starting points: for pi = 2^{-nu} small it is independent of N (e.g. s = 1.5, nu = 5: 7.126e4, 7.610e4, 7.656e4 for N = 10, 20, 40;
s = 1.9, nu = 50 and s = 1.95, nu = 100: constant for N = 120, 240, 480); for pi too large it grows with N (s = 1.95, nu = 3), and for s > 2 it grows for every pi tried.

## 4. The operator T_0 (complete proof)

**States.** Let Q_0 = [0,1)^d, D_n(R) the dyadic cubes of side 2^{-n} in R. Choose integers 0 = n_0 < m_1 < n_1 < m_2 < ... < m_K < n_K (gaps chosen later) with d(n_k - n_{k-1}) >= nu+1. Q_0 carries the start of the walk.
If R in D_{n_{k-1}}(Q_0) carries a state inside a run (W != w), all cubes of D_{n_k}(R) get the state after the next step of the run and c_k(R) = this step, |c_k(R)| <= 1.
If the state is a branching, exactly the fraction pi of the cubes of D_{n_k}(R) gets the "away" (or "exit") state, the others the "toward" state, and c_k(R) = 0. If R is stopped, so are its subcubes, and c_k(R) = 0.
K is large enough that all cubes of D_{n_K} are stopped. For a uniformly distributed point of a cube R in D_{n_k}, the states of the cubes containing it are distributed like the walk started at the state of R.
For R in D_{n_k}(Q_0) let (g,A) be the pair started on R at step k+1 with g = 1, A = 0, b_R^0 its final g and A_R its final A; b_R^0 is constant on the cubes of D_{n_K}, its mean over R' in D_{n_j}(R), j >= k, is the value g_j(R') of g after step j,
and by Lemma 1 avg_R(|b_R^0|^s + |A_R|^s) <= C(s).

**Kernel.** phi in C_c^infty(B(0,1)), phi >= 0 even, int phi = 1, phi_m = 2^{md} phi(2^m .). For R in D_{n_{k-1}}(Q_0) let chi_R in C_c^infty(int R), 0 <= chi_R <= 1, chi_R = 1 at distance >= 2^{1-m_k} and chi_R = 0 at distance <= 2^{-1-m_k} from R^c, |grad chi_R| <= C 2^{m_k}.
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

## 5. The correction T_1 (complete proof of Claim A)

Fix p, q in (1,2) with 1/p+1/q > d/(d-1), s = max(p,q) < 2, pi = 2^{-nu(s)}. Constants C depend on d, p, q only; "C(N)" may depend on N and on the scales n_k, m_k of T_0. Let Q-family = dyadic cubes in Q_0 of side >= 2^{1-n_K}.
For Q in this family put g_Q = b_Q^0 (constant on the cubes of D_{n_K}) and alpha_Q = T_0 b_Q^0 on Q. By Section 4, int_Q (|g_Q|^s + |alpha_Q|^s) <= C|Q|; |g_Q|, |alpha_Q|, |grad alpha_Q| <= C(N).

**Lemma 2 (finite rank kernels).** Let f_1,...,f_m, f'_1,...,f'_m in L^1 and beta_a, beta'_b in C^1 have compact supports, let psi_a, psi'_b in C_c^1 satisfy <f_a,psi_c> = delta_ac, <f'_b,psi'_c> = delta_bc, and let
 gamma_ab := <beta_a, f'_b> = <f_a, beta'_b> for all a, b. Then K(x,y) = sum_a beta_a(x) psi_a(y) + sum_b psi'_b(x) beta'_b(y) - sum_{a,b} gamma_ab psi'_b(x) psi_a(y) satisfies int K(x,y) f_a(y) dy = beta_a and int K(x,y) f'_b(x) dx = beta'_b.
*Proof.* int K f_c dy = beta_c + sum_b psi'_b (<f_c,beta'_b> - gamma_cb) = beta_c; the other identity is symmetric.

**Amplitudes.** Choose eps > 0 small. For the shrinking balls, radius rho_i = c_0 2^{-i} ell (i = 1,...,I), let E_i = 2^{i(d/p-eps)}, E'_i = 2^{i(d/q-eps)}; then sum_i E_i^p rho_i^d <= C ell^d, sum_i (E'_i)^q rho_i^d <= C ell^d and
E_i E'_i rho_i^d >= c ell^d because d/p + d/q - 2eps >= d. For the necklace, radius rho_* = rho_I, E_* = (ell/rho_*)^{(d-1)/p-eps}, E'_* = (ell/rho_*)^{(d-1)/q-eps}; then E_* E'_* rho_*^d >= ell^d **exactly because (d-1)(1/p+1/q) - 2eps >= d**, i.e. 1/p+1/q > d/(d-1),
and a necklace of at most C(N)/rho_* balls costs C(N) ell^{d-1-eps p} rho_*^{eps p} in the L^p integral (same for q), which tends to 0 as rho_* -> 0: a curve has codimension d-1. For eps small E_I >= E_*, E'_I >= E'_*.

**Template.** Every chain ball B = B(z,rho) contains four disjoint balls B^1,...,B^4 of radius rho/10 with smooth bumps eta^j in C_c^infty(B^j), 0 <= eta^j <= 1, eta^j = 1 on a concentric ball of radius rho/20. With E = E(B), E' = E'(B) put
 e_1 = E(1_{B^1} - 1_{B^2}), e_2 = E(1_{B^3} - 1_{B^4}), e'_1, e'_2 the same with E'; psi_1 = eta^1/(E int eta^1), psi_2 = eta^3/(E int eta^3), psi'_1, psi'_2 the same with E'. So <e_a,psi_c> = delta_ac; all e's have mean zero.
 Flux carriers (Phi := ell^d): v_B = Phi eta^1/(E' int eta^1), so int v_B e'_1 = Phi, int v_B e'_2 = 0; v'_B = Phi eta^1/(E int eta^1), so int v'_B e_1 = Phi, int v'_B e_2 = 0. |v_B| <= C ell^d/(E' rho^d), |v'_B| <= C ell^d/(E rho^d).

**Geometry.** Let ell = 2^{-m_*} be small (chosen after the scales of T_0). For P in D_{m_*}(Q_0) let P^o be the set of points of P at distance >= ell/8 from P^c, theta_P = 1_P * omega with omega a mollifier supported in B(0, ell/16):
theta_P = 1 on P^o, supp theta_P within ell/16 of P, |grad theta_P| <= C/ell, and sum_P theta_P = 1 at distance >= ell/16 from the boundary of Q_0. In P^o choose disjoint balls b_1,...,b_4 (radius ell/64) and a ball S_P (radius ell/16).
In S_P put disjoint balls B_1, B_2, ..., B_I with radii rho_i, consecutive ones at distance ~ rho_i, converging to a point y_P of S_P.
Let Q^(1) c Q^(2) c ... c Q^(J) = Q_0 be the cubes of the family that contain P. *Curve Gamma_P:* a smooth embedded curve in int Q_0 which starts at y_P, leaves S_P, then leaves Q^(1), Q^(2), ..., Q^(J-1), each exactly once and never enters it again,
crossing the boundary of Q^(j) perpendicularly at an interior point of a face of Q^(j) that lies in the interior of Q^(j+1) (the face towards a sibling), and ends just after the last crossing. It exists because int Q^(j+1) minus the closure of Q^(j) is connected and touches faces of Q^(j+1) outside Q^(j).
**In dimension d >= 3** finitely many such curves can be moved by small perturbations so that they are pairwise disjoint and avoid the balls S_{P'}, P' != P (general position of one-dimensional sets; the complement of finitely many disjoint balls is connected). The crossings of faces at interior points are stable under small perturbations.
Now rho_* is chosen so small that along every Gamma_P there is a necklace of disjoint balls of radius rho_*, consecutive centres at distance 4 rho_* to 10 rho_*, the first next to B_I, no ball meeting a face of a cube Q^(j) containing P (the crossings lie between two consecutive balls), and the necklaces of different curves,
with their 10 rho_*-neighbourhoods, are disjoint and avoid the balls S_{P'}. All balls of P together form its *chain*. The number of necklace balls is <= C(N)/rho_*, and the union T of all necklaces meets each b_j in at most half of its volume.

**Functions.** On P put e_1 = c_P 1_{b_1 \ T}, int e_1 = ell^d, and e_2 = 1_{b_3 \ T} - lambda_P 1_{b_4 \ T}, int e_2 = 0; e'_1 = e_1, e'_2 = e_2 on P; psi_2^P = eta_{b_3}/int_{b_3 \ T} eta_{b_3} (a smooth bump in b_3), so <e_1,psi_2^P> = 0, <e_2,psi_2^P> = 1.
On the chain balls use the template. The functions e_a^P, e'_a^P are the sums of these parts; for different P their supports are disjoint. By the choice of the amplitudes int |e_a^P|^p <= C ell^d, int |e'_a^P|^q <= C ell^d (rho_* small depending on N).
For Q in the family let g_Q(P), alpha_Q(P) be the value of g_Q on P and alpha_Q(x_P) (x_P the centre), and
 b_Q^1 = 1_Q sum_{P c Q} (g_Q(P) e_1^P + alpha_Q(P) e_2^P),  b_Q^2 = 1_Q sum_{P c Q} (g_Q(P) e'_1^P + alpha_Q(P) e'_2^P).
The chain of P is cut by Q exactly at the pair of balls between which Gamma_P leaves Q. Since int e_1^P = ell^d over P and all other means vanish, avg_Q b_Q^i = avg_Q g_Q = 1. Since s >= p, q, int_Q |b_Q^1|^p <= C sum_P (|g_Q(P)|^p + |alpha_Q(P)|^p)|P| <= C|Q| (ell small, alpha_Q smooth), and the same for b_Q^2 and q.

**Kernels.** For P at distance >= 2^{-m_K}/4 from the boundary of Q_0 (for the other P all alpha_Q(P) = 0, since all cut-offs chi_R vanish at distance <= 2^{-1-m_K} from the boundary of Q_0; there e_1^P without a chain is enough and no kernel is needed) let T_1 be the sum of:
 (K1) M^P = (-theta_P + v_{B_1})(x) psi_2^P(y) + psi_2^P(x) (-theta_P + v'_{B_1})(y).
 (K2) for consecutive balls B, B' of the chain (also from B_I to the first necklace ball) (-v_B + v_{B'})(x) psi_2^*(y) + psi'_2^*(x) (-v'_B + v'_{B'})(y), where psi_2^* is psi_2 of the ball with the larger E, psi'_2^* is psi'_2 of the ball with the larger E';
 (K3) *exit pair* (B,B') of Q^(j), j < J: with (g,a) = (g_{Q^(j)}(P), alpha_{Q^(j)}(P)) not (0,0), g^ = g/(|g|+|a|), a^ = a/(|g|+|a|), replace (K2) by the kernel of Lemma 2 for
   f_1 = e_1, f_2 = e_2 on B u B', f_3 = (g^ e_1 + a^ e_2)|_B,  beta_1 = 0, beta_2 = -v_B + v_{B'}, beta_3 = -a^ v_B + a^ v_{B'} - g^ Phi eta^3_{B'}/(E'_{B'} int eta^3_{B'}),
   and the same with primes (v', E instead of v, E'). Dual functions: psi_1, psi_2 of B', and psi_3 = x(psi_1^B - psi_1^{B'}) + y(psi_2^B - psi_2^{B'}) with (x,y) = (1/g^, 0) if |g^| >= 1/2, else (0, 1/a^).
 (K4) *absorption* on the last ball B of the chain (after the exit from Q^(J-1), or B_I if J = 1): with (g^, a^) from Q_0, Lemma 2 with m = 1, f = (g^ e_1 + a^ e_2)|_B, beta = -a^ v_B, and the same with primes.
*Compatibility.* (K1): <-theta_P + v_{B_1}, e'_1> = -ell^d + Phi = 0 and <-theta_P + v_{B_1}, e'_2> = 0 on P u B_1 (theta_P = 1 there, chain functions have mean zero); the same for the transposed kernel. So M^P e_1 = 0, M^P e_2 = -theta_P + v_{B_1}, and M^{P*} e'_1 = 0, M^{P*} e'_2 = -theta_P + v'_{B_1}.
(K2): all gamma_ab = 0; e_1 -> 0, e_2 -> -v_B + v_{B'}; same for the transposed kernel. (K3): <beta_1,f'_3> = 0 = -a^ Phi + a^ Phi = <f_1,beta'_3>, <beta_2,f'_3> = -g^ Phi = <f_2,beta'_3>, <beta_3,f'_1> = 0 = <f_3,beta'_1>,
 <beta_3,f'_2> = -g^ Phi = <f_3,beta'_2>, and **<beta_3,f'_3> = -a^ g^ Phi = <f_3,beta'_3>, because b_Q^1 and b_Q^2 have the same coefficients (g,a)**; gamma_ab = 0 for a,b <= 2. (K4): <beta,f'> = -a^ g^ Phi = <f,beta'>.
*Bounds.* (K1): |M^P| <= C ell^{-d}. (K2): |v_B| <= C ell^d/(E' rho^d), |psi_2^*| <= C/(E rho^d), and max(E_B,E_{B'}) min(E'_B,E'_{B'}) rho^d >= c ell^d (amplitudes), so the kernel is <= C rho^{-d}. (K3), (K4): the same bound, since |x|, |y| <= 2,
 |gamma_ab| <= C ell^d and |psi| |psi'| |gamma| <= C ell^d/(E E' rho^{2d}). The gradients are larger by 1/rho. Each kernel lives on a set of diameter <= C rho (rho = ell for M^P), and every point lies in the supports of at most C of them.

**Verification.**
 (a) *Kernel.* K_1 = kernel of T_1 is in C_c^infty(int Q_0 x int Q_0), |K_1| <= C|x-y|^{-d}, |grad K_1| <= C|x-y|^{-d-1}, and int |K_1(x,y)| dy, int |K_1(x,y)| dx <= C. By Schur ||T_1||_{2->2} <= C. So K = K_0 + K_1 is a real standard kernel with constants C* = C*(d,p,q), and ||T|| >= L/2 - 2 - C >= Lambda for N large.
 (b) *Q in the family.* b_Q^1 - b_Q^0 has mean zero on every P and on every chain ball, all of diameter <= C ell, and local L^1-norms <= C(N); since |grad K_0| <= C(N), T_0(b_Q^1 - b_Q^0) = O(1) for ell small. So T_0 b_Q^1 = alpha_Q + O(1) on Q.
 T_1 b_Q^1: the chain of P c Q gives -alpha_Q(P) theta_P plus 0 on every chain ball in Q: at B_1 the terms alpha v_{B_1} of M^P and -alpha v_{B_1} of (K2) cancel, on inner balls the terms of the two adjacent kernels cancel, at the ball B before the exit from Q the exit kernel maps (|g|+|a|) f_3 to -alpha_Q v_B on B,
 and for Q = Q_0 the absorption gives -alpha v_B on the last ball. Chains of P not in Q do not see b_Q^1. Cross terms: M^{P'} acts on the chain balls B' of other chains in P' (and of its own chain where it leaves P') (functions of size C(N) E_* with mean zero on balls of radius rho_*) by O(ell^{-d-1} rho_* C(N) E_* rho_*^d) each; there are at most C(N)/rho_* balls,
 and E_* rho_*^d -> 0, so all cross terms together are O(1) for rho_* small. Hence on Q: T b_Q^1 = alpha_Q - sum_{P c Q} alpha_Q(P) theta_P + O(1). At distance >= ell from the boundary of Q the sum of the theta_P is one and |alpha_Q - alpha_Q(P)| <= 1 on supp theta_P for ell small, so T b_Q^1 = O(1).
 In the ell-collar of the boundary of Q it is O(C(N)) on a set of measure <= C ell 2^{n_K} |Q|, which contributes <= |Q| to int_Q |T b_Q^1|^{q'} for ell small. So ||1_Q T b_Q^1||_{q'} <= C|Q|^{1/q'}.
 T^* = T_0 + T_1^*, and T_1^* is given by the same formulas with primed functions; alpha_Q is the same function (T_0 is symmetric and b_Q^2 has the same means over the P). So ||1_Q T^* b_Q^2||_{p'} <= C|Q|^{1/p'}.
 (c) *Dyadic Q in Q_0 of side <= 2^{-n_K}:* b_Q^1 = b_Q^2 = 1_Q. |T_0 1_Q| <= 1 (Section 4), |T_1 1_Q| <= int |K_1(x,y)| dy <= C.
 (d) *Q disjoint from Q_0:* b_Q^i = 1_Q, T 1_Q = T^* 1_Q = 0 since K lives in Q_0 x Q_0. *Q containing Q_0 properly:* b_Q^i = 1_{Q\Q_0} + b_{Q_0}^i, mean 1, ||b_Q^i|| <= C|Q|^{1/p} resp. C|Q|^{1/q}, and T b_Q^1 = T b_{Q_0}^1, T^* b_Q^2 = T^* b_{Q_0}^2.
This proves **Claim A**. QED

## 6. Claim B: plan (04:55 PT; proof in the next sections)

*Reduction.* By symmetry (T <-> T^*, p <-> q) let p <= q. If q < 2, this is Claim A. If q >= 2, then 1/p > d/(d-1) - 1/q gives p < 2, and 1 > 1/p gives q < d-1; so **for d = 3 Claim B is Claim A**, and the case p < 2 <= q occurs only for d >= 4.
*Two companions.* b^2 must now be in L^q with q >= 2; for the symmetric walk operator one cannot expect pairs (h,B) in L^2 for all cubes: for perfect dyadic operators, test functions in L^2 for T and T^* imply boundedness (known; only motivation, not used). So extra steps are added at the beginning of every phase (length D): M steps of size eta with M eta^2 = tau^2 D^2, tau = pi^theta,
1/p' < theta < 1/q (possible because 1/p+1/q > 1), realized by smooth *paraproduct* kernels eta rho(x) phi(x-y): on b^1 they act as noise A += g eta zeta, on b^2 (through T_0^*) as pure drift B += eta beta if h += beta zeta. So b^2 can steer B to 0 at the start of every phase at a cost |h|/tau in L^q, while the noise is small enough for b^1 in L^p.
*Exits.* T_1 b_Q^1 = -alpha_Q and T_1^* b_Q^2 = -alpha'_Q on P; at the exit of Q the compatibility condition is violated by the flux D_Q(P)|P|, D_Q = h_Q alpha_Q - g_Q alpha'_Q. Its sum over P in Q is zero, because <T_0 b_Q^1, b_Q^2> = <b_Q^1, T_0^* b_Q^2>, so it can be carried along horizontal necklaces inside Q between the exit points of different P.

## 7. The modified walk with two companions (complete proof)

Fix 1 < p < 2 <= q < infty with 1/p + 1/q > 1 (weaker than the hypothesis of Claim B), theta with 1/p' < theta < 1/q, and tau = pi^theta.

**Modified walk.** As in Section 3, but every phase with D = delta(0,n) > 1 begins with a *block* of M = ceil(tau^2 D^2) extra steps with coefficient eta = tau D/sqrt(M) <= 1, so M eta^2 = tau^2 D^2. In an extra step an independent symmetric random variable zeta, |zeta| <= sqrt2, E zeta^2 = 1, is drawn; W, a, sigma, j, n do not change.
 - *Type I* (for T_0 and b^1): runs and branchings as in Section 3; extra step: A += eta g zeta, g unchanged. A block gives A += g tau D Z with Z = M^{-1/2} sum zeta, E Z^2 = 1.
 - *Type II* (for T_0^* and b^2): pair (h,B), runs and branchings as in Section 3; extra step with a parameter beta (known before the step): h += beta zeta, B += eta beta. In the phase in which the pair was started beta = 0. In every later phase beta = -B_0/(M eta), B_0 the value of B at the beginning of the block;
   then B = 0 after the block and h becomes h - (B_0/(tau D)) Z = h + (sigma w/tau) Z, where w = -sigma B_0/D as in Section 3. E|Z|^q <= C_q (bounded independent symmetric summands).

**Lemma 3.** There are nu and C depending on p, q, theta such that for pi = 2^{-nu}, every N and every reachable state (also inside runs and blocks): a type I pair started with g = 1, |A| <= 1 satisfies E(|g_end|^p + |A_end|^p) <= C, and a type II pair started with h = 1, |B| <= 1 satisfies E(|h_end|^q + |B_end|^q) <= C.

*Proof, type I.* Put s = p. Let F_n(v,w) be the expected cost of a phase of depth n that begins (before its block) with v = g - w, w = -sigma A/D. If D <= 1 there is no block and F_n <= 2^s(|v|^s+|w|^s). If D > 1, the block replaces w by w_Z = w - sigma g tau Z and v by v_Z = v + sigma g tau Z (g = v+w is unchanged),
and then the phase runs as in Section 3 (2), so F_n(v,w) <= E[2|v_Z|^s + pi F_{n+1}(w_Z/pi - v_Z, 2v_Z) + 4 pi^2 sup_{m>n} F_m(-v_Z, 2v_Z)].
Since E|Z|^s <= 1: E|v_Z|^s <= C_0(|v|^s + tau^s|w|^s), E|w_Z|^s <= C_0(|w|^s + tau^s|v|^s), C_0 = 6. Claim: F_n <= M_0(|v|^s + K|w|^s) with K = 2^{s+1} C_0 pi^{1-s}, M_0 = 24. By induction the coefficient of |v|^s is at most
 2C_0 + M_0 C_0[2^{s-1} pi^{1-s} tau^s + 2^{s-1} pi + 2^s pi K + 4 pi^2(1+2^s K)],
and the coefficient of |w|^s at most 2C_0 tau^s + M_0 (K/4) + M_0 C_0 tau^s [2^{s-1} pi + 2^s pi K + 4 pi^2 (1+2^s K)].
Here pi^{1-s} tau^s = pi^{s theta - (s-1)} -> 0 **because theta > 1/p'**, and pi K = 2^{s+1} C_0 pi^{2-s} -> 0 because p < 2. So for pi small both are <= M_0 resp. M_0 K; the case D <= 1 is clear since 2^s <= 4. This proves the claim.
Starts: in the first run, at the beginning or inside the block of a phase, |w| and |v| at the first branching are at most 3 + tau|Z'| with Z' as Z for the remaining steps; then the claim applies. A start later in a phase is treated as in Lemma 1 (5) (there is no block between the beginning of a phase and its end).

*Proof, type II.* (a) As in Lemma 1 (1), if B = h(W-a) at some moment of a phase, then h stays constant until the next exit, h is not changed by it, and at the end |B_end| <= |h|. At such an exit B' = h sigma D_e and D' = D_e/2, so |w'| = 2|h| in the new phase.
(b) After every block of a phase that began after the start of the pair, B = 0 at W = a, so the pair is aligned for the rest of that phase. Let h_1, h_2, ... be the values of h after the blocks of the successive later phases with D > 1. Then h_{i+1} = h_i (1 + 2 sigma_i Z_i/tau) with Z_i independent of the past, and a further phase follows
with conditional probability at most pi + 4pi^2 <= 2pi. Since E|1 + 2Z/tau|^q <= C'_q tau^{-q}, E|h_end|^q <= E|h_1|^q sum_i (2 C'_q pi tau^{-q})^i <= 2 E|h_1|^q for pi small, **because pi tau^{-q} = pi^{1-q theta} -> 0 (theta < 1/q)**.
If a phase with D <= 1 follows an exit of an aligned pair, it has no block and stops after one run: h_end = h, |B_end| <= 3|h|. So E|B_end|^q <= 3^q E|h_end|^q in all cases of (b).
(c) *First phase of the pair* (beta = 0 in its block). As in Lemma 1 (4), (5), |h| and |B/(W-a)| at the branchings stay below a constant G = G(pi) until the pair is aligned, the walk stops or it exits. A stop costs at most (G+1)^q. An aligned pair has |h| <= G. An exit gives a new phase with |h'|, |w'| <= C(pi) (Lemma 1 (5): w' = 2h_-, h' = h_+, |h_+| <= G + 2G/pi);
if it has a block, then h_1 = h' +- (w'/tau) Z has E|h_1|^q <= C(pi, tau, q) and (b) applies; if not, the cost is at most C(pi,q). QED

*Check.* `code_blind_C/two_companions.py` (exact recursion in the depth, Gauss quadrature for Z): for (p,q) = (1.1, 2.2), theta = 0.25 or 0.35, and (1.2, 2.5), theta = 0.3, both quantities are independent of N (N = 40, 120, 240) for pi = 2^{-nu} with nu = 20, 40, 60; for nu = 10 the L^q side of (1.2, 2.5) grows with N.

## 8. The operator T_0 for Claim B

The states are those of the modified walk; an extra step k of a cube R in D_{n_{k-1}} gives all cubes R' of D_{n_k}(R) the same state, with the value zeta(R') of the random variable chosen below. T_0 = T_walk + T_ext, T_walk as in Section 4 (runs), and for every extra step k of a cube R with coefficient eta
 K_R^{ext}(x,y) = eta rho_k(x) chi_R(x) phi~_{m_k}(x-y) chi_R(y),  rho_k(x) = sqrt2 cos(2 pi 2^{m_k} x_1).
Here phi~ = (1 + a_1 Laplace + a_2 Laplace^2) phi_0 with phi_0 in C_c^infty(B(0,1/4)) even, int phi_0 = 1, and a_1 = 5/(4|w|^2), a_2 = 1/(4|w|^4), w = 2 pi e_1. Its Fourier transform is phi_0^(xi)(1 - |xi|^2/|w|^2)(1 - |xi|^2/(4|w|^2)), so int phi~ = 1 and phi~^ vanishes at +-w and +-2w.
Hence phi~_m * cos(2^m w.x) = 0 and phi~_m * cos^2(2^m w.x) = 1/2, so **phi~_{m_k} * rho_k = 0 and phi~_{m_k} * rho_k^2 = 1**. K_0 is real and in C_c^infty(int Q_0 x int Q_0); as in Section 4, |K_0| <= C|x-y|^{-d}, |grad K_0| <= C|x-y|^{-d-1}, C = C(d).
Take zeta(R') = rho_k at the centre of R'. If n_k >= m_k + 2, these values run over full periods in every cube R (2^{-m_k} is a period and divides 2^{-n_{k-1}}), so for a uniformly distributed R' in D_{n_k}(R): zeta is symmetric, E zeta = 0, E zeta^2 = 1, |zeta| <= sqrt2.

**Action on b^1.** At an extra step g does not change, so b^1 has the mean g on every cube of D_{n_k}(R), and T_ext b^1 = eta g rho_k(x) + (error) on R: exactly the type I rule A += eta g zeta (rho_k is constant up to O(2^{-(n_k-m_k)}) on the cubes R').
**Action of T_0^* on b^2.** T_ext^* f(y) = eta chi_R(y) int phi~_{m_k}(x-y) chi_R(x) rho_k(x) f(x) dx. If b^2 has the means h + beta zeta(R') on the cubes R' of D_{n_k}(R), then T_ext^* b^2 = eta (h phi~_{m_k}*rho_k + beta phi~_{m_k}*rho_k^2)(y) + (error) = eta beta + (error): the type II rule B += eta beta, h += beta zeta, without noise.
The errors are O(2^{-(n_k-m_k)} M) away from a collar of relative size C 2^{-(m_k-n_{k-1})} of R, and O(M) on the collar, as in Section 4.
**Test functions.** b_Q^{0,1} = final values g of the type I pairs started with g = 1, A = 0 on the cubes of D_{n_k}(Q), k minimal with n_k >= n, and b_Q^{0,2} the same with type II pairs. As in Section 4, on Q: T_0 b_Q^{0,1} = A_Q + O(1) + E, T_0^* b_Q^{0,2} = B_Q + O(1) + E' (T_walk is symmetric), with errors as small as we like in L^p, L^q
(gaps large depending on N). By Lemma 3
 int_Q (|b_Q^{0,1}|^p + |T_0 b_Q^{0,1}|^p) <= C|Q|,  int_Q (|b_Q^{0,2}|^q + |T_0^* b_Q^{0,2}|^q) <= C|Q|, C = C(d,p,q), for all dyadic Q in Q_0 of side >= 2^{-n_K}; for smaller Q the function 1_Q works (|T_0 1_Q|, |T_0^* 1_Q| <= 1).
**Norm.** Let h be the test function of Section 4 (h oscillates on the cubes of D_{n_{L'+1}}, L' the number of steps before the first branching; the first block and the first run come before it, so they contribute only small errors). Then T_walk h = h(W_end - L) + small and T_ext h = h S + small, S = sum of eta zeta over the extra steps after the first branching.
E S^2 = E sum_{phases i >= 2} tau^2 D_i^2 <= tau^2 L^2 sum_{i >= 1} (2 pi)^i <= 4 pi tau^2 L^2 (every further phase needs an exit). So ||T_0 h||_2 >= (L-1)/sqrt2 - 1 - 2 sqrt(pi) tau L >= L/3 - 2 for pi small: **||T_0||_{2->2} >= L/3 - 2**.

## 9. The correction for Claim B (complete proof for p < 2 <= q, d >= 4; the other cases are Claim A)

Notation of Sections 5 and 8. For Q in the family: g_Q = b_Q^{0,1}, h_Q = b_Q^{0,2} (constant on the cubes of D_{n_K}), alpha_Q = T_0 b_Q^{0,1}, alpha'_Q = T_0^* b_Q^{0,2} on Q; for P in D_{m_*}(Q) let g_Q(P), h_Q(P) be the values and
alpha_Q(P), alpha'_Q(P) the *means* over P. Put D_Q(P) = h_Q(P) alpha_Q(P) - g_Q(P) alpha'_Q(P).
**Flux identity.** int_Q alpha_Q h_Q = <T_0 b_Q^{0,1}, b_Q^{0,2}> = <b_Q^{0,1}, T_0^* b_Q^{0,2}> = int_Q g_Q alpha'_Q, since both functions live in Q. As g_Q and h_Q are constant on P, **sum_{P c Q} D_Q(P)|P| = 0 exactly**.

**Horizontal structure.** For every Q in the family and P c Q there is one *exit event*: the pair (B,B') where Gamma_P leaves Q (Q != Q_0), or the last ball B of the chain (Q = Q_0). Next to B, inside Q and away from the face, add a ball C_{Q,P} of radius rho_*.
(P at distance < 2^{-m_K}/4 from the boundary of Q_0 have alpha_Q(P) = alpha'_Q(P) = 0 for all Q, so D_Q(P) = 0; they need no chain, no exit event and no ball C_{Q,P}.) Order the other P c Q as P_1,...,P_m and join C_{Q,P_i} to C_{Q,P_{i+1}} by a necklace of balls of radius rho_* along a curve in int Q; for d >= 3 all these curves can be chosen disjoint from each other, from the curves Gamma_P, from the balls S_P and from the faces of Q (finitely many curves, general position).
On all these balls G ("horizontal balls of Q") put b_Q^1 = E_h u_G, b_Q^2 = E'_h u_G with u_G = 1_{G^1} - 1_{G^2} (mean zero), and b_{Q'} = 0 there for Q' != Q. Amplitudes E_h = kappa (ell/rho_*)^{(d-1)/p-eps}, E'_h = kappa (ell/rho_*)^{(d-1)/q-eps},
so E_h E'_h rho_*^d >= kappa^2 ell^d. kappa = kappa(N, ell) is chosen large below, then rho_* small: the cost int |b_Q^1|^p, int |b_Q^2|^q of all horizontal balls is <= C(N,ell,kappa) rho_*^{eps min(p,q)} -> 0.
The functions b_Q^1, b_Q^2 on P and on the chains are as in Section 5 with coefficients (g_Q(P), alpha_Q(P)) for b_Q^1 and (h_Q(P), alpha'_Q(P)) for b_Q^2. As before avg_Q b_Q^i = 1, ||b_Q^1||_p <= C|Q|^{1/p}, ||b_Q^2||_q <= C|Q|^{1/q} (Section 8).

**Kernels.** (K1) and (K2) as in Section 5: they are linear in the coefficients, so they work for (g,alpha) and (h,alpha').
(K3') *Exit of Q at (B,B')*, C = C_{Q,P}, (g,a) = (g_Q(P),alpha_Q(P)), (h,a') = (h_Q(P),alpha'_Q(P)), D = D_Q(P): Lemma 2 with
 f_1 = e_1, f_2 = e_2 on B u B', f_3 = (g e_1 + a e_2)|_B + E_h u_C;  f'_1 = e'_1, f'_2 = e'_2 on B u B', f'_3 = (h e'_1 + a' e'_2)|_B + E'_h u_C;
 beta_1 = 0, beta_2 = -v_B + v_{B'}, beta_3 = -a v_B + a v_{B'} - g Phi eta^3_{B'}/(E'_{B'} int eta^3_{B'});
 beta'_1 = 0, beta'_2 = -v'_B + v'_{B'}, beta'_3 = -a' v'_B + a' v'_{B'} - h Phi eta^3_{B'}/(E_{B'} int eta^3_{B'}) + lambda,  **lambda = -D Phi eta^1_C/(E_h int eta^1_C)**;
 psi_1, psi_2 of B', psi_3 = eta^1_C/(E_h int eta^1_C); psi'_1, psi'_2 of B', psi'_3 = eta^1_C/(E'_h int eta^1_C).
 Compatibility: (1,3), (3,1): 0 = 0; (2,3): -h Phi = -h Phi; (3,2): -g Phi = -g Phi; **(3,3): <beta_3,f'_3> = -a h Phi and <f_3,beta'_3> = -a' g Phi - D Phi = -a h Phi**; (1,1),(1,2),(2,1),(2,2) as in Section 5.
(K4') *Absorption for Q_0* on the last ball B with C = C_{Q_0,P}: Lemma 2 with m = 1, f = (g e_1 + a e_2)|_B + E_h u_C, f' = (h e'_1 + a' e'_2)|_B + E'_h u_C, beta = -a v_B, beta' = -a' v'_B + lambda, psi = psi_3, psi' = psi'_3; compatible for the same reason.
(K5) *Horizontal transport.* For Q let F_i = -sum_{j <= i} D_Q(P_j) Phi; then F_m = 0 by the flux identity. For consecutive balls G, G' of the necklace from C_{Q,P_i} to C_{Q,P_{i+1}} take the kernel psi'(x) beta'(y), beta' = -lambda_G + lambda_{G'},
 lambda_G = F_i eta^1_G/(E_h int eta^1_G), psi' = eta^1_G/(E'_h int eta^1_G). It maps E_h u_{G u G'} to psi' (-F_i + F_i) = 0, and its transpose maps E'_h u_{G u G'} to beta'.
*Bounds.* The terms beta_2 (x) psi_2 and psi'_2 (x) beta'_2 have flux exactly Phi and are <= C Phi/(E_* E'_* rho_*^{2d}) <= C rho_*^{-d}, as in Section 5. All other terms contain a flux coefficient <= C(N,ell) Phi and at least one factor psi_3, psi'_3, beta'_3|_C or lambda, that is an amplitude E_h or E'_h = kappa times E_* or E'_*;
they are <= C(N,ell) kappa^{-1} Phi/(E_* E'_* rho_*^{2d}) <= C rho_*^{-d} for kappa large. The same holds for (K5) with kappa^{-2}. Gradients are larger by 1/rho_*.
Every point meets at most C kernels, so K_1 is a standard kernel with constants C(d,p,q) and ||T_1||_{2->2} <= C (Schur).

*Check.* `code_blind_C/exit_kernel.py` ((K3) of Section 5) and `exit_kernel_B.py` ((K3'), (K5) and the total cancellation, 2 to 4 exits) reproduce all identities on a grid with errors below 1e-13.

**Verification.** As in Section 5, T_0 b_Q^1 = alpha_Q + O(1), T_0^* b_Q^2 = alpha'_Q + O(1) on Q, and M^P gives -sum alpha_Q(P) theta_P resp. -sum alpha'_Q(P) theta_P. On chain balls the terms of adjacent kernels cancel; at the ball B before the exit from Q the exit kernel gives -a v_B resp. -a' v'_B, which cancels the preceding term; same for the absorption at Q_0.
On C_{Q,P_i}, T_1 b_Q^1 = 0, and T_1^* b_Q^2 = (-D_Q(P_i) Phi + F_{i-1} - F_i) eta^1_C/(E_h int eta^1_C) = 0; on the other horizontal balls the two terms +-lambda_G cancel. Cross terms with the kernels M^{P'} are O(1) for rho_* small, as in Section 5 (all chain and horizontal parts have mean zero on balls of radius rho_*).
Therefore T b_Q^1 = O(1), T^* b_Q^2 = O(1) on Q outside the ell-collar of the boundary, where they are O(C(N)) on a set of measure <= C ell 2^{n_K}|Q|. So ||1_Q T b_Q^1||_{q'} <= C|Q|^{1/q'} and ||1_Q T^* b_Q^2||_{p'} <= C|Q|^{1/p'}.
Small cubes (side <= 2^{-n_K}): b_Q^i = 1_Q (Sections 5, 8). Cubes disjoint from Q_0 or containing it properly: as in Section 5 (d). Norm: ||T|| >= ||T_0|| - C >= L/3 - C >= Lambda for N large.
This proves **Claim B** for p < 2 <= q; for p >= 2 > q replace T by T^* (b^1 <-> b^2, p <-> q); for p, q < 2 it is Claim A. **Claim B is VALID for all p, q in (1,infty) with 1/p+1/q > d/(d-1), d >= 3** (for d = 3 it is Claim A). QED

## 10. Claim C for all exponents (complete proof)

**Theorem C.** Let d >= 3, p, q in (1,infty), 1/p+1/q > d/(d-1). For every Lambda there is a kernel K as in Claim A, with C* = C*(d,p,q) and ||T|| >= Lambda, such that *every* cube Q with sides parallel to the axes has functions b_Q^1, b_Q^2 with the properties of Claim A.

(The dyadic cubes are special cases, so this is also a second proof of Claims A and B. It uses the operators T_0 of Sections 4 and 8 and Lemmas 1--3, but a new T_1.) One of p, q is < 2; by transposition (T <-> T^*, p <-> q) assume p < 2. If q < 2 too, T_0 is that of Section 4 and both companions are the pair of Lemma 1 with s = max(p,q); if q >= 2, T_0 is that of Section 8.
T_0 = sum_{i=1}^K T_0^{(i)}; T_0^{(i)} is the part of step i, it acts inside the cubes of D_{n_{i-1}}: (T_0^{(i)} f)|_R = T_0^{(i)}(f 1_R) for R in D_{n_j}, j < i. For R in D_{n_k}(Q_0), 1 <= k <= K, let b_R^1, b_R^2 be the final values of the two companions started with (1,0) on R. r_i := 2^{-n_i}, mu_i := 2^{-m_i}.

*Why Section 5 is not enough.* Two cubes of nearly the same size and position are cut by every chain at the same place, and they may start their pairs at consecutive levels k, k+1. In Sections 5 and 9 each exit pair of balls serves one cube only. Two new devices: (1) the fluxes are sorted by *pairs of levels*, and on each chain that leaves small cubes only one kind of function, a multiple of e_1, is ever cut, while the
larger cubes contain the whole chain; (2) the change from level k+1 to level k is made in two steps, one of them separately for every cube R of D_{n_k}, at a "gate" where the functions have full L^p and L^q size, so that a cube which cuts the gate ball makes an admissible error.

**10.1 Levels and types.** eps := 1/(16d), S_k := (r_k mu_k)^{1/2} for 1 <= k <= K, S_0 := infty. The gaps n_k - m_k are so large that r_k <= eps S_k and S_{k-1} >= A_3 S_k, A_3 = A_3(d) fixed in 10.3 (note S_{k-1} >= r_{k-1} >= mu_k). A cube Q of side s has level k if S_k < s <= S_{k-1}. If s <= S_K, put b_Q^i := 1_Q.
For Q of level k let RR(Q) be the set of the cubes R in D_{n_k}(R^d) with R c Q and dist(R,Q^c) >= eps s, and c_Q := |Q|/sum_{RR(Q)} |R|. Since the sum is >= (1-4 eps)^d |Q|, 1 <= c_Q <= 4/3. b_Q^{0,i} := c_Q sum_{R in RR(Q)} b_R^i, where b_R^i := 1_R if R is not in Q_0.
*Types:* kap = (k,t), level k in {1,...,K}, t in {0,1}, t = 0 if k = K. As functions on Q_0 (on every R in D_{n_k}(Q_0)) let b_kap^i := b_R^i, alpha_kap := sum_{i>k+t} T_0^{(i)} b_R^1, alpha'_kap := sum_{i>k+t} T_0^{(i)*} b_R^2.
(10.1) *int_R (|b_kap^1|^p + |alpha_kap|^p + |b_kap^2|^q + |alpha'_kap|^q) <= C|R|, |T_0^{(k+1)} b_R^1| + |T_0^{(k+1)*} b_R^2| <= C; and if Q has level k, then for both t and even if t depends on R: T_0 b_Q^{0,1} = c_Q sum_{R in RR(Q), R c Q_0} 1_R alpha_{(k,t)} + O(1), T_0^* b_Q^{0,2} = c_Q sum 1_R alpha'_{(k,t)} + O(1) on R^d, O(1) <= C(d,p,q).*
Proof. Steps i < k: |T_0^{(i)} b_Q^0| <= C mu_i^{-d} int |b_Q^0| <= C (s/mu_i)^d and s <= S_{k-1} <= mu_{k-1}, so their sum is <= C. Step k: the kernel is <= C mu_k^{-d} on |x-y| <= mu_k, mu_k >= r_k, and |b_Q^0| has means <= C on the cubes of D_{n_k}, so |T_0^{(k)} b_Q^0| <= C. Steps i > k act inside each R.
Step k+1: |b_R^1|^p, |b_R^2|^q have means <= C on the cubes R' of D_{n_{k+1}}(R): the type I pair after one step has |g| <= 1/pi, |A| <= sqrt2 (Lemmas 1, 3 and linearity); for type II condition on the first step (at a branching an event of probability >= pi; an extra step of the first phase does not change (h,B)). So |T_0^{(k+1)} b_R^1| <= C as before, same for the transpose.
The L^p bound for alpha_{(k,0)} follows from ||T_0 b_R^1||_{L^p(R)} <= C|R|^{1/p} (Sections 4, 8), because the steps i <= k are bounded; then also for alpha_{(k,1)}. QED

**10.2 Fluxes.** ell = 2^{-m_*} small, P in D_{m_*}(Q_0), Phi = ell^d. g_kap(P), h_kap(P): the values of b_kap^1, b_kap^2 on P; a_kap(P), a'_kap(P): the means of alpha_kap, alpha'_kap over P. For two types
 F_P(kap,kap') := a_kap(P) h_kap'(P) - g_kap(P) a'_kap'(P).
Let KK_j be the set of types of level <= j; F_P^{(j)}(kap,kap') := F_P(kap,kap') if the larger level of kap, kap' is j, else 0; so F_P = sum_j F_P^{(j)}. For R in D_{n_j}(Q_0) and kap = (k,t) with k < j let (avg over R)
 y_kap = avg b_R^2 sum_{k+t<i<=j} T_0^{(i)} b_kap^1, y'_kap = avg b_R^1 sum_{k+t<i<=j} T_0^{(i)*} b_kap^2, x_kap = avg b_R^2 T_0^{(j+1)} b_kap^1, x'_kap = avg b_R^1 T_0^{(j+1)*} b_kap^2, and z = avg b_R^2 T_0^{(j+1)} b_R^1 (T_0^{(K+1)} := 0). By (10.1) |z| <= C.
**For kap = (j-1,1) the sums are empty: y_kap = y'_kap = 0.** Define three "rays" v = 1, 2, 3 of R with sets of types X^v and coefficients (y^v_kap, y'^v_kap), zero if not mentioned:
 v = 1: X^1 = {(j,0),(j,1)}, (y_kap,y'_kap) for the types of level < j;  v = 2: X^2 = {(j,1)}, (x_kap,x'_kap) for the types of level < j;  v = 3: X^3 = {(j,1)}, (z,z) for kap = (j,0).
Put F^v(kap,kap') := y^v_kap 1[kap' in X^v] - 1[kap in X^v] y'^v_kap'. Then
 (10.2) **sum_{P c R} F_P^{(j)} Phi = |R| (F^1 + F^2 + F^3)** on KK_j x KK_j.
Proof. The left side is int_R (alpha_kap b_kap'^2 - b_kap^1 alpha'_kap') if the larger level is j. For i > j, int_R (T_0^{(i)} f) g = int_R f T_0^{(i)*} g. Let kap = (k,t), kap' = (k',t').
If k < k' = j, the steps i > j+t' cancel and int_R b_R^2 sum_{k+t<i<=j+t'} T_0^{(i)} b_kap^1 = |R|(y_kap + t' x_kap) remains, which is |R|(F^1+F^2). If k' < k = j, one gets -|R|(y'_kap' + t x'_kap'), which is again |R|(F^1+F^2). If k = k' = j, one gets (t'-t) z|R| = |R|F^3
(for (t,t') = (1,0) use int_R b_R^2 T_0^{(j+1)} b_R^1 = int_R b_R^1 T_0^{(j+1)*} b_R^2). QED

**10.3 The skeleton.** Lengths: L_3(j) := A_2 S_j, A_2 := 8d/eps (1 <= j <= K-1); L_2(j) := 4 sqrt(d) L_3(j)/eps (2 <= j <= K-1); L_1(j) := 2 sqrt(d) S_{j-1} (2 <= j <= K). A_3 is so large that 2L_2(j) <= eps S_{j-1} and 2L_1(j) <= eps S_{j-2}. (Rays that are not listed here have F^v = 0 and are omitted.)
 om := (1,...,1)/sqrt(d). y_P is the centre of P and S_P the closed ball of radius ell/16 about y_P.
 *Rays:* V_v(R) = {x_v(R) + u om: 0 <= u <= L_v(j)}, R in D_{n_j}(Q_0), x_v(R) in int R, pairwise disjoint and disjoint from all balls S_P of the lattice. This is possible: the projections of the points y_P to the hyperplane om^perp form a lattice of covolume ell^{d-1}/sqrt(d), the projected balls cover a fraction <= sqrt(d) V_{d-1} 16^{1-d} < 1 of om^perp (V_{d-1}: volume of the unit ball), and ell is much smaller than r_K.
 *Paths:* for every R in D_{n_j}(Q_0), 1 <= j <= K, an embedded path Gam_R in int R, which passes through all y_P, P c R, and then through the points x_v(R) of the rays of R. Different paths meet only at points y_P; they meet the rays only at the points x_v(R); inside S_P they are straight segments from y_P. At every vertex y_P, x_v(R) the arcs that arrive or leave (including the ray, and at y_P a direction om_P
 for the balls B_i^P below) are straight with different directions, and all path segments in S_P make an angle >= 1/4 with om_P. **Since d >= 3**, int R minus finitely many arcs and disjoint closed balls is connected, so the paths exist.
 *Shrinking balls:* B_i^P = B(y_P + 8 rho_i om_P, rho_i), rho_i = 2^{-i} ell/200, 1 <= i <= I: disjoint balls in S_P, seen from y_P under an angle <= arcsin(1/8) < 1/4 about om_P, so they do not meet the paths.
 *Small balls:* rho := rho_I is chosen last (rho -> 0). On all paths and rays put balls of radius rho with centres on the arc, consecutive centres at distance 4 sqrt(d) rho (on rays) resp. between 4 sqrt(d) rho and 8 sqrt(d) rho (on paths), and none at distance < A_0 rho from a vertex; A_0 depends on the skeleton only, so that all balls are disjoint and
 the balls next to a vertex have mutual distances <= 4 A_0 rho. "C_l" denotes constants that may depend on T_0, ell and the skeleton, but not on rho. There are at most C_l/rho small balls.
 *Amplitudes:* choose eps_0 > 0 with (d-1)(1/p+1/q) >= d + 3 eps_0 (**the hypothesis**) and put E_* = rho^{-(d-1)/p + eps_0}, E'_* = rho^{-(d-1)/q + eps_0}. Then
 (10.3) E_* E'_* rho^d >= rho^{-eps_0};  (C_l/rho) E_*^p rho^d = C_l rho^{eps_0 p} -> 0 and (C_l/rho) E'_*^q rho^d -> 0.
 On B_i^P: E_i = 2^{i(d/p-eps_0)}, E'_i = 2^{i(d/q-eps_0)}; so sum_i E_i^p rho_i^d <= C Phi, sum_i E'_i^q rho_i^d <= C Phi, E_i E'_i rho_i^d >= c Phi, and E_I >= E_*, E'_I >= E'_* for small rho. On the last ball of a ray V_3(R) (**gate**): E = (|R|/rho^d)^{1/p}, E' = (|R|/rho^d)^{1/q}, also >= E_*, E'_* for small rho.

**10.4 The functions.** For kap in KK_K define f_kap^1 (and f_kap^2 with h_kap, a'_kap, e'_1, e'_2, E' instead of g_kap, a_kap, e_1, e_2, E):
 - on P: g_kap(P) e_1^P + a_kap(P) e_2^P with e_1^P = c 1_{b_1}, int e_1^P = Phi, e_2^P = 1_{b_3} - 1_{b_4} (Section 5; b_1,...,b_4 in P^o, disjoint from S_P; nothing is removed), psi^P a bump in b_3 with <e_2^P,psi^P> = 1; the same e_1^P, e_2^P for f_kap^2;
 - on B_i^P: g_kap(P) e_1 + a_kap(P) e_2 with the template of Section 5;
 - on a ball G of a path Gam_R, R in D_{n_j}: 0 if kap is not in KK_j, and E_* u_{G,kap} for kap in KK_j, where u_{G,kap} = 1 on a ball G(kap,1) and -1 on a ball G(kap,2), all these balls in G disjoint, with equal radii c(N) rho. Dual functions psi_kap^G = eta/(E_* int eta), psi'_kap^G = eta/(E'_* int eta), eta a bump in G(kap,1): <f_kap^1,psi_kap'^G> = <f_kap^2,psi'_kap'^G> = delta.
 On the balls B_0,...,B_M of a ray V_v(R) (numbered from x_v(R) on) use the template e_1, e_2, psi_2, v_B, ... of Section 5 with |R| instead of Phi in v_B, v'_B: <v_B,e'_1> = |R| = <v'_B,e_1>.
*Test functions.* Let Q have level k. For R in RR(Q), R c Q_0, put t(Q,R) := 0 if k = K or if the last ball of V_3(R) lies in Q, t(Q,R) := 1 otherwise, and kap(Q,R) := (k,t(Q,R)). Then b_Q^1 := c_Q times the sum of
 (a) 1_R, R in RR(Q) not in Q_0;  (b) for R in RR(Q), R c Q_0, kap = kap(Q,R): f_kap^1 on all P c R, on their balls B_i^P, and on the paths Gam_{R'} for all R' in D_{n_j}(R), j >= k;
 (c) for the same R, kap and R', on each ray V_v(R'): if kap is not in X^v, y^v_kap(R') sum_{i=0}^M e_2^{B_i}; if kap in X^v (then j = k and R' = R), sum_{i=0}^m e_1^{B_i} with m = min(i_Q, M-2), i_Q = the largest i with B_0,...,B_i c Q.
b_Q^2 is defined in the same way (f_kap^2, y'^v_kap, e'_1, e'_2).
(10.4) *b_Q^i lives in Q.* Only the rays with kap not in X^v and nonzero coefficient have to be checked. v = 3: then t(Q,R) = 0, R' = R, the first and the last ball lie in Q, so all balls do (convexity). v = 2: j > k, dist(R',Q^c) >= eps s >= eps S_{j-1} >= 2L_2(j).
 v = 1: j > k and kap is not (j-1,1). If k <= j-2, then eps s >= eps S_{j-2} >= 2L_1(j). If kap = (j-1,0), the first and the last ball of V_3(R) lie in Q, so s >= L_3(j-1)/(2 sqrt(d)) and eps s >= 4 sqrt(d) S_{j-1} = 2L_1(j). QED
(10.5) *If kap(Q,R) in X^v, then the ball B_{m+2} of V_v(R) is disjoint from Q, except if v = 3 and i_Q = M-1; in this case m+2 = M.*
 Proof. All coordinates increase along the ray, by 4 rho from one centre to the next one. If B_{i+1} is not in Q (B_0 is), then one coordinate of some point of B_{i+1} is above the range of Q, and so is this coordinate for all points of B_{i+2}. If i_Q <= M-2 then m = i_Q and B_{m+1} is not in Q. For v = 1: Q has level j, the ray leaves Q after a length <= sqrt(d) s <= sqrt(d) S_{j-1} = L_1(j)/2, so B_{M-1} is outside and i_Q <= M-2 (rho small).
 For v = 2: t(Q,R) = 1, so the last ball of V_3(R) is not in Q, eps s <= dist(R,Q^c) <= 2L_3(j), and the ray leaves Q after a length <= sqrt(d) s <= L_2(j)/2, so again i_Q <= M-2. QED
(10.6) *avg_Q b_Q^i = 1, ||b_Q^1||_p <= C|Q|^{1/p}, ||b_Q^2||_q <= C|Q|^{1/q}.* Means: all parts except (a) and the e_1^P have mean zero, and the rest gives c_Q sum_{RR(Q)} |R| = |Q|. Norms: the parts on P and B_i^P cost C sum_P Phi(|g_kap|^p + |a_kap|^p) <= C sum_R int_R (|b_kap^1|^p + |alpha_kap|^p) <= C|Q| by (10.1); all small balls except the gates cost C_l rho^{eps_0 p} <= S_K^d <= |Q|;
 the gate of R in RR(Q) costs C|z|^p E^p rho^d <= C|R|. The same for b_Q^2.

**10.5 The kernels.** T_1 is the sum of the following operators.
 (C1) For every P: M^P = (-theta_P + v_{B_1})(x) psi^P(y) + psi^P(x)(-theta_P + v'_{B_1})(y), and (-v_{B_i} + v_{B_{i+1}})(x) psi_2^{B_{i+1}}(y) + psi'_2^{B_{i+1}}(x)(-v'_{B_i} + v'_{B_{i+1}})(y), 1 <= i < I (B_i = B_i^P; here v_B, v'_B with Phi).
 (C2) *Junction at y_P.* Let C_j be the last ball before y_P on the path Gam_R, P c R in D_{n_j}, 1 <= j <= K. Lemma 2 for f_kap^1, f_kap^2 on B_I u C_1 u ... u C_K, kap in KK_K, with the dual functions psi_kap^{C_K}, psi'_kap^{C_K} and
  beta_kap = -a_kap(P) v_{B_I} + sum_j sum_kap' F_P^{(j)}(kap,kap') Phi psi'_kap'^{C_j},  beta'_kap = -a'_kap(P) v'_{B_I}.
  Compatibility: <beta_kap,f_kap'^2> = (-a_kap h_kap' + F_P(kap,kap')) Phi = -g_kap a'_kap' Phi = <f_kap^1,beta'_kap'>.
 (C3) *Path Gam_R, R in D_{n_j}.* For consecutive balls G, G' let F_G be the sum of all F_P^{(j)} Phi for which the ball C_j of P is G or comes before G, minus the sum of |R|F^v for all rays whose junction ball G_v (last ball before x_v(R)) is G or comes before G. Kernel: sum_{kap,kap' in KK_j} F_G(kap,kap') (-psi'_kap'^G + psi'_kap'^{G'})(x) psi_kap^{G'}(y).
  It maps f_kap^1|_{G u G'} to sum_kap' F_G(kap,kap')(-psi'_kap'^G + psi'_kap'^{G'}), and its transpose maps f_kap'^2|_{G u G'} to 0. By (10.2) F_G = 0 after the last ray, where the path ends.
 (C4) *Junction with the ray V_v(R).* Lemma 2 for the functions f_kap^1 on G_v u B_0 (on B_0: e_1 if kap in X^v, y^v_kap e_2 if not) and f_kap^2 (e'_1 resp. y'^v_kap e'_2), kap in KK_j, dual functions psi_kap^{G_v}, psi'_kap^{G_v},
  beta_kap = -|R| sum_kap' F^v(kap,kap') psi'_kap'^{G_v} + y^v_kap v_{B_0},  beta'_kap = y'^v_kap v'_{B_0}. Compatibility: -|R| F^v(kap,kap') + |R| y^v_kap 1[kap' in X^v] = |R| 1[kap in X^v] y'^v_kap'.
 (C5) *Ray, balls B_0,...,B_M.* sum_{i=0}^{M-2} [ (-v_{B_i} + v^o_{i+1})(x) psi_2^{B_{i+2}}(y) + psi'_2^{B_{i+2}}(x)(-v'_{B_i} + v'^o_{i+1})(y) ], where v^o_{i+1} = v_{B_{i+1}} for i <= M-3 and v^o_{M-1} = 0 (same with primes). **The factor psi_2 sits two balls ahead.**
  For 0 <= m <= M-2: sum_{i<=m} e_1^{B_i} is mapped to -|R| psi'_2^{B_{m+2}}, and sum_{i<=m} e'_1^{B_i} by the transpose to -|R| psi_2^{B_{m+2}} (for i < m the two terms cancel, since i+1 <= M-2); sum_{i=0}^M e_2^{B_i} is mapped to -v_{B_0}, and sum_{i=0}^M e'_2^{B_i} by the transpose to -v'_{B_0} (telescoping sum).
*Bounds.* (C1): as in Section 5 the kernels are <= C r^{-d} on sets of diameter <= Cr (r = ell or rho_i) with C = C(d,p,q), gradients <= C r^{-d-1}, and each point meets at most C of them. (C2)--(C5): every product contains one factor <= C_l/(E rho^d) and one factor <= C_l/(E' rho^d) with E >= E_*, E' >= E'_*, so by (10.3) these kernels are <= C_l rho^{eps_0} rho^{-d},
 their gradients <= C_l rho^{eps_0} rho^{-d-1}, on sets of diameter <= C_l rho, and each point meets at most C_l of them: for small rho they are together <= |x-y|^{-d} resp. |x-y|^{-d-1}, with int |K(x,y)| dy, int |K(x,y)| dx <= C_l rho^{eps_0} <= 1. Hence K = K_0 + K_1 in C_c^infty(R^d x R^d) is a real standard kernel with constants C(d,p,q), ||T_1||_{2->2} <= C (Schur), and ||T|| >= L/3 - C.

**10.6 Verification.** Let Q have level k.
 (i) *T_1 b_Q^1 on Q.* For P c R in RR(Q), kap = kap(Q,R): b_Q^1 is c_Q f_kap^1 on P, on the B_i^P, on the C_j with j >= k, and 0 = f_kap^1 on the C_j with j < k. For P not contained in a cube of RR(Q), b_Q^1 = 0 on all these sets. Dropping the factor c_Q: M^P gives -a_kap(P) theta_P + a_kap(P) v_{B_1}, the other kernels (C1) give a_kap(P)(-v_{B_1} + v_{B_I}), (C2) gives -a_kap(P) v_{B_I} and
 sum_kap' F_P^{(j)}(kap,kap') Phi psi'_kap'^{C_j} on C_j, which cancels with the change of F_G at C_j in (C3); at G_v the change of F_G cancels with (C4); on B_0 the term y^v_kap v_{B_0} of (C4) cancels with (C5). If kap in X^v, y^v_kap = 0 and (C5) leaves -|R| psi'_2^{B_{m+2}}, which vanishes on Q except for the gate case of (10.5). So on Q
  T_1 b_Q^1 = -c_Q sum_{R in RR(Q), R c Q_0} sum_{P c R} a_{kap(Q,R)}(P) theta_P - c_Q sum_{gate cases R} |R| psi'_2^{B_M(R)} + O(1).
 The O(1) contains the cross terms: the kernels (C2)--(C5) applied to the parts of b_Q^1 on the P and to 1_R (bounded by C_l) give <= C_l rho^{eps_0}; M^P applied to functions on small balls gives <= C ell^{-d} times their L^1-norm, which is <= C_l (E_* rho^{d-1} + rho^{d-d/p}) -> 0; M^P applied to c_Q 1_R, R not in Q_0, gives O(1); theta_P and psi^P vanish on S_P' and on the balls b_i of P', P' != P.
 (ii) *Gate cases:* |R| |psi'_2^{B_M}| <= C|R|/(E' rho^d) with E' = (|R|/rho^d)^{1/q}, so the integral of its q'-th power is <= C (|R|/rho^d)^{q'(1-1/q)} rho^d = C|R|. The supports are disjoint, so all gate cases together have L^{q'}-norm <= C|Q|^{1/q'}. For T_1^* b_Q^2 the error is |R| psi_2^{B_M} with E = (|R|/rho^d)^{1/p}, and the L^{p'}-norm is <= C|Q|^{1/p'}.
 (iii) *T_0 b_Q^1.* On every P the part g e_1^P + a e_2^P of b_Q^1 has the same mean as b_Q^{0,1}, and the parts on the balls B_i^P have mean zero; the L^1-norms of these parts are <= C(N), and the L^1-norm on the small balls tends to 0 with rho; |K_0|, |grad K_0| <= C(N). So T_0(b_Q^1 - b_Q^{0,1}) = O(1) for ell small and then rho small. By (10.1) T_0 b_Q^1 = c_Q sum_R 1_R alpha_{kap(Q,R)} + O(1).
 (iv) *Sum.* On R in RR(Q), R c Q_0, alpha_kap vanishes at distance <= mu_K/2 from the boundary of R (cut-offs chi), so a_kap(P) = 0 for the P near the boundary; elsewhere sum_{P c R} theta_P = 1 and |alpha_kap - a_kap(P)| <= 1 on supp theta_P for ell small. So alpha_kap 1_R - sum_{P c R} a_kap(P) theta_P = O(1), also outside R.
 Hence T b_Q^1 = O(1) + (gate cases) on Q and **||1_Q T b_Q^1||_{q'} <= C|Q|^{1/q'}**. In the same way (all formulas are symmetric; the path kernels give 0 for the transpose) **||1_Q T^* b_Q^2||_{p'} <= C|Q|^{1/p'}**.
 (v) *Side s <= S_K:* b_Q^i = 1_Q, |T_0 1_Q|, |T_0^* 1_Q| <= C sum_i mu_i^{-d} S_K^d <= C, and |T_1 1_Q|, |T_1^* 1_Q| <= C by the bounds in 10.5.
*Check.* `code_blind_C/claimC_algebra.py`: finite model with 3 levels, 16 cubes P, random T_0^{(i)} (not symmetric) and random b_R^1, b_R^2 with mean one; all kernels (C1)--(C5) are assembled (1744 points). The fluxes of all paths end at 0 (that is (10.2)), all compatibility conditions hold, and for 160 random "cubes" (level, RR(Q), t(Q,R), cut places) T_1 b_Q^1 and T_1^* b_Q^2 are as in (i), with errors below 1e-13.
This proves **Theorem C**, in particular **Claim C is VALID** (and it holds for all p, q in (1,infty) with 1/p+1/q > d/(d-1)). QED

## 11. Side question D (truncations): YES in a part of the range; NOT DECIDED in general

s(Q) = side of Q. The theorems of the source (arXiv:1206.0907v2) are quoted with their exact hypotheses; I checked them in the source.

**Proposition D1.** Let 1/p+1/q <= 1, p, q in (1,infty), and let K be a standard kernel (as in the source, (2.2)). If the sharp truncations T_delta have (p,q')-accretive systems and T_delta^* have (q,p')-accretive systems (not buffered) with constants independent of delta, then ||T_delta||_{2->2} <= C, C independent of delta.
*Proof.* Let Psi be smooth, Psi(z) = 0 for |z| <= 1, Psi(z) = 1 for |z| >= 2, and let T~_delta have the kernel K(x,y) Psi((x-y)/delta). It satisfies (2.2) with constants independent of delta and is bounded by C delta^{-d}. The difference V_delta = T_delta - T~_delta has a kernel <= C delta^{-d} supported in |x-y| <= 2 delta,
so by Schur ||V_delta||_{r->r} <= C for every r in [1,infty]. Now 1/p+1/q <= 1 means q' <= p and p' <= q. Hence
 ||1_Q T~_delta b_Q^1||_{q'} <= ||1_Q T_delta b_Q^1||_{q'} + |Q|^{1/q'-1/p} ||V_delta b_Q^1||_p <= C|Q|^{1/q'},
and the same for T~_delta^* and b_Q^2 with p' <= q. For x in 2Q\Q the kernel bound gives |T~_delta b_Q^1(x)| <= C int_Q |b_Q^1(y)| |x-y|^{-d} dy; by the Hardy inequality quoted in the source (Remark 2.11, with u = q'), ||1_{2Q\Q} T~_delta b_Q^1||_{q'} <= C||b_Q^1||_{q'} <= C|Q|^{1/q'}. So both systems are buffered, and
Theorem 2.10 of the source ("Let p, q in (1,infty). Suppose that there is a buffered (p,q')-accretive system for T, and a buffered (q,p')-accretive system for T^*. Then ||T|| is bounded by a constant depending only on the implied constants in (2.2), (2.6) and (2.9)") gives ||T~_delta|| <= C. Finally ||T_delta|| <= ||T~_delta|| + ||V_delta|| <= C. QED

**Proposition D2 (all exponents, one system only).** Let K be a standard kernel, p > 1, C_0 < infty. Suppose that for every delta > 0 and every dyadic Q there is b_Q^delta with support in Q, avg_Q b_Q^delta = 1, avg_Q |b_Q^delta|^p <= C_0^p and |avg_Q T_delta b_Q^delta| <= C_0. Then for every eta > 0 there is C_eta (depending on eta, d, p, C_0 and the kernel constants) with
 ||1_Q T_delta 1_Q||_{2->2} <= eta log_2(s(Q)/delta) + C_eta for all dyadic Q and delta < s(Q).
(The trivial bound is C log_2(s(Q)/delta) + C.) *Proof.* For a dyadic S and an integer j >= 0 let D_{+j}(S) be the dyadic subcubes of side 2^{-j}s(S), u_{S,j} := T^*_eps 1_S on S with eps = 2^{-j}s(S), and D_j(S) := avg_S u_{S,j} = |S|^{-1} <T_eps 1_S, 1_S>. So |u_{S,j}| <= C(j+1).
 *Step 1.* For S' in D_{+i}(S) and x in S': u_{S,i+j}(x) = u_{S,i}(x) + u_{S',j}(x) + e(x), |e(x)| <= C(1 + log^+(s(S')/dist(x,S'^c))), because the domains of integration {y in S: 2^{-j}s(S') < |x-y| <= s(S')} and {y in S': |x-y| > 2^{-j}s(S')} differ only by points y in S\S' with |x-y| <= s(S') and points y in S' with |x-y| > s(S').
 The means of |e|^r over S' are <= C_r. Hence D_{i+j}(S) = D_i(S) + avg_{S' in D_{+i}(S)} D_j(S') + O(1).
 *Step 2.* Let a, n >= 1, and let S^{(l)}(x) be the cube of D_{+la}(S) that contains x. By Step 1, u_{S,na} = sum_{l<n} u_{S^{(l)}(x),a} + (error with L^2-mean <= Cn). On a cube of D_{+a}(S^{(l)}) the function u_{S^{(l)},a} varies by at most C (kernel estimates; truncation at the side of this cube). So
  u_{S,na}(x) = sum_{l<n} D_a(S^{(l)}(x)) + sum_{l<n} xi_l(x) + E(x), where the xi_l are martingale differences for the cubes D_{+la}(S), |xi_l| <= Ca, and the L^2-mean of E is <= Cn. So the L^2-mean of sum xi_l is <= C a sqrt(n).
 *Step 3.* Put c_a(S) = D_a(S)/a, |c_a| <= C_1. Suppose |c_{2^I}(S)| >= c_0 > 0. For i <= I let EE_i be the average of c_{2^i}(S')^2 over l = 0,...,2^{I-i}-1 and S' in D_{+l 2^i}(S). By Step 1, c_{2^{i+m}}(S') is the average of c_{2^i} over the 2^m blocks that start at S', up to O(2^{-i}). So EE_{i+m} <= EE_i + C2^{-i}, and EE_i - EE_{i+m} + O(2^{-i})
  is the average over the blocks S' of level i+m of Var(S') := average of |c_{2^i}(S'') - c_{2^{i+m}}(S')|^2 over the blocks S'' of level i in S'. EE_I >= c_0^2, so EE_i >= c_0^2/2 for i >= i_0. Given m and eta' > 0, for I large there is i >= i_0 with i+m <= I and EE_i - EE_{i+m} <= eta' (telescoping sum). The blocks S' with c_{2^{i+m}}(S')^2 >= c_0^2/4 have proportion >= c_0^2/(4C_1^2),
  so one of them has Var(S') <= 8 C_1^2 eta'/c_0^2 (i_0 large).
 *Step 4.* For this S' put a = 2^i, n = 2^m, H = na, c = c_H(S'), |c| >= c_0/2. By Step 2 the L^2-mean of u_{S',H} - cH over S' is <= kappa H with kappa = C(C_1 sqrt(eta')/c_0 + 2^{-m/2} + 2^{-i}), and |u_{S',H} - cH| <= CH, so its L^{p'}-mean is <= C kappa^{min(1,2/p')} H. With delta = 2^{-H}s(S') and b = b_{S'}^delta:
  C_0 >= |avg_{S'} T_delta b| = |avg_{S'} b u_{S',H}| >= |c|H - C C_0 kappa^{min(1,2/p')} H. For m, i_0 large and eta' small (depending on c_0) this is false. So **|D_{2^I}(S)| <= c_0 2^I for all S and I >= I_0(c_0)**; with Step 1 and the binary expansion of j: |D_j(S)| <= 2c_0 j + C(c_0) for all j.
 *Step 5.* Take a = 2^{I_0} in Step 2: the L^2-means over S of T^*_eps 1_S, and in the same way of T_eps 1_S (same numbers D_a), are <= (2c_0 + C/a) j + C sqrt(aj) + C(a) <= 4c_0 j + C'(c_0) (a large, eps = 2^{-j}s(S)). By the local T1 theorem (used in the source at the end of the proof of Theorem 2.13), applied to T'/B, where T' is the smooth truncation of T at eps, also cut off smoothly at distance 4 sqrt(d) s(Q) (T' = T_eps + a bounded operator on Q; cubes S larger than Q add only O(1) to the means), and B >= 1 is the bound for the means,
  ||1_Q T_eps 1_Q||_{2->2} <= C c_0 log_2(s(Q)/eps) + C''(c_0). QED

**Proposition D3 (by citation; found in the literature search 05:52--05:58 PT, after everything above was written).** Let p, q in (1,2] and 1/p+1/q < 1 + 1/(d max{p,q}). Suppose that for every delta > 0 *every cube Q with sides parallel to the axes* (not only the dyadic ones) has functions b_Q^{1,delta}, b_Q^{2,delta} as in D (no buffer) for T_delta and T_delta^*, with constants independent of delta. Then ||T_delta||_{2->2} <= C.
*Proof.* Martikainen, Mourgoglou, Tolsa, *Improved Cotlar's inequality in the context of local Tb theorems*, J. Funct. Anal. 274 (2018), 1255--1275 (arXiv:1512.02950), Theorem 3.1, for the Lebesgue measure (n = d) and fixed delta: if b_Q is an L^p-admissible function on a fixed cube Q with int_Q |T_delta b_Q|^{q'} <= C|Q|, if every (doubling) cube R c Q with small boundary has an L^q-admissible p_R
 with int_R |T_delta^* p_R|^{p'} <= C|R|, and if 1/p+1/q < 1+1/(np), then |T_eps b_Q(x)| <= C_tau (M b_Q + M_p b_Q + M_{q'}(1_Q T_delta b_Q))(x) for all eps > delta and x in (1-tau)Q (cubic maximal functions, M_r f = (M|f|^r)^{1/r}). By the weak type (1,1) of M, for every eta > 0 there is lambda(eta) with |{x in Q: sup_{eps >= delta} |T_eps b_Q^{1,delta}(x)| > lambda}| <= eta|Q| (tau = eta/(4d) for the collar),
 and the same for T^* and b_Q^{2,delta} (p, q exchanged). For the smooth truncation, (T~_delta)_# f <= sup_{eps >= delta} |T_eps f| + C M f. So the b_Q^{i,delta}, Q dyadic, are (min(p,q),0)-accretive systems for (T~_delta)_# and (T~_delta^*)_#, and Theorem 2.13 of the source ("Let T be a Calderon-Zygmund operator, and suppose that for some p in (1,infty) and u in [0,infty) there exist (p,u)-accretive systems b_Q^1 for T_# and b_Q^2 for (T^*)_#. Then ||T|| is bounded by a constant
 depending only on the implied constants ...") gives ||T~_delta|| <= C, hence ||T_delta|| <= C. QED (For dyadic cubes only, the proof of that Theorem 3.1 does not apply: it chooses R centred at x with small boundary for |b_Q|^p dx.)

*Remark (the operators of Claims A--C are no counterexample for truncations).* Let T be one of them and truncate at a distance eps between the scale 2^{-m_L} of the last step of the first run and all finer scales (in Section 8: count the first run only). Then T_eps^* 1_{Q_0} = L + O(1) outside a set of measure o(1) (gaps -> infty), and it is <= CL everywhere, so |avg_{Q_0} T_eps b| >= L/2 for every b with avg_{Q_0} b = 1, ||b||_{L^p(Q_0)} <= C.
So the uniform hypothesis of D excludes the mechanism of Sections 3--10 for all p, q, also for 1/p+1/q > d/(d-1).
*What is missing.* D2 excludes a linear drift of T_eps 1 in the number of scales, but not a slower growth (fluctuations of T_eps 1_S from scale to scale). By Theorem 2.13 of the source it would be enough to bound sup_{eps >= delta} |T_eps b_Q^delta| on Q in some L^u, u >= 0; the source's Cotlar inequality (Lemma 3.2) needs the buffer for the term int_{2Q\Q} f T^* b_Q^2.
If the positive theorem stated in `blind_statements_A.md` (1/p+1/q <= 1+1/d) is available, then D is also YES in that range for smooth truncations with uniform systems, since these are standard operators. I found neither a proof nor a counterexample in the full range of D.

## 12. Literature (searched 05:52--05:58 PT, after the proofs; five web searches; no result came from a copy of this repository)

- Hytönen, Nazarov (source): the buffered theorem for all p, q in (1,infty); version 1 of the preprint says after its main theorem that removing the word "buffered" "for general exponents remains open", version 2: "Our argument still requires the buffering for general exponents".
- Auscher, Routin, *Local Tb theorems and Hardy inequalities* (arXiv:1011.1747), introduction: "we think that the statement proposed in [Ho2] is not correct for exponents close to 1, due to the inapplicability of Hardy inequalities, without a further hypothesis". This is an opinion without a counterexample; Claims A--C confirm it for d >= 3.
- Martikainen, Mourgoglou, Tolsa (2018, see D3): unbuffered positive results for truncations, 1/p+1/q < 1+1/(d max{p,q}), antisymmetric kernels. Merlo, Mourgoglou, Puliatti, *Local Tb theorems with applications to the Neumann problem and caloric measure* (arXiv:2610.40135v2, 8 November 2026), Corollary 1.5: the same range without antisymmetry, on balls, one function for all truncations; they write "We do not know whether the
 unbuffered fixed-truncation theorem holds in this generality for the full range". No contradiction with Claims A--C: 1+1/(d max{p,q}) < 1+1/d < d/(d-1), and by the remark in Section 11 the operators of Claims A--C do not have functions that are uniform for all truncations.
- I found no counterexample to the unbuffered statement in the literature. **Verdict: Claims A, B, C appear to be new**; the range between the positive results (1/p+1/q <= 1, or <= 1+1/d if the theorem stated in `blind_statements_A.md` holds) and d/(d-1) is not touched by this report.
