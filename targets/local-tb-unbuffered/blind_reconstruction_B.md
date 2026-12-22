Curated by Paata Ivanisvili

# Blind reconstruction B (negative part): local Tb without buffer, 1/p + 1/q > d/(d-1)

Version 3, 22 December 2026 (PT). Input: `blind_statements_A.md`, `blind_statements_B.md`; `blind_hints_B.md` opened at 01:34 PT after about one hour on Claim A (level 2). Source paper read: arXiv:1206.0907 (HN below; numbers of the arXiv version). Additional questions E and F received at 01:46 PT.

## 0. Verdicts

| Claim | Verdict | Level | Where |
|---|---|---|---|
| A (p, q in (1,2), 1/p+1/q > d/(d-1)) | **VALID, complete proof** | 2 | Sections 1-3 |
| B (all exponents) | **VALID for d = 3** (there it is Claim A: 1/p + 1/q > 3/2 forces p, q < 2). For d >= 4 and max(p,q) >= 2: NOT RECONSTRUCTED | 2 | Section 6 |
| C (all cubes) | NOT RECONSTRUCTED | - | Section 6 |
| D (truncations) | TRUE for 1/p + 1/q <= 1, with proof; for 1/p + 1/q > 1 not decided | 1 | Section 7 |
| E (one operator, |K| <= 1, unbounded) | YES for p, q in (1,2), 1/p+1/q > d/(d-1), complete proof | 2 | Section 4 |
| F ((s,s)-systems on all cubes, s < 2) | YES, they fail to control the norm: every d >= 1, every s < 2, complete proof; for s >= 2 they do control it | 2 | Sections 1, 2, 5 |

No correction of the statement of Claim A is needed. The kernel can be taken as T_0 + S with T_0 symmetric and S standard with ||S|| <= C(d).

*Route of Claim A.* (1) A martingale model T = sum c_k E_{k-1} (self-adjoint) with a walk between two ends at distance D: at the top level the walk crosses to the other side with a small probability p0; near each end there is a biased walk through the levels 2^j. Test functions are explicit; on a double crossing they are multiplied by 1/p0 with probability about p0^2, so their s-th moments are bounded exactly for s < 2, and T b = 0 at both ends; but T 1 = D with probability at least 1/2 (Theorem 1). (2) Widely separated scales turn the model into a smooth symmetric standard kernel with (s,s)-systems (Theorem 2; this answers F). (3) At much smaller scales a second operator S removes T_0 b_Q. What cannot be destroyed is a charge omega(X_Q,X_Q') per cell; it is led out of the cubes along chains of tiny balls, whose cost tends to 0 exactly under 1/p + 1/q > d/(d-1) (Section 3).

## Disclosure
1. *Before this task.* On 21 December 2026, about 23:50 PT, while recording problems N051 and N052, I opened `targets/local-tb-unbuffered/AUDIT.md` as a model for the format (version of 23:43 PT, read completely), and a search across all targets showed me the errata section of `constructor_A.md` of this target. I had also read the entries of N049 in `PROGRESS.md` and in the index. So I knew the positive range (d <= 2: all exponents; d >= 3: 1/p + 1/q <= d/(d-1)), the route of the positive proof (a cut-off that is constant where b_Q is concentrated, then HN Theorem 2.10; for truncations HN Theorem 2.13), the statement that this route stops at d/(d-1), and one example of a rank-one kernel. Nothing about Claims A–C was in these texts. The answer to D in Section 7 does not use this knowledge; for 1/p + 1/q > 1 I give no answer, because I cannot separate it from what I had read.
2. *Hints.* `blind_hints_B.md` was opened at 01:34 PT, when I had found no mechanism for a large norm. What I had by then (needles of profile |x'|^{-a}, x' in R^{d-1}; two needles that meet head-on at a common face have an infinite interaction exactly for 1/p + 1/q > d/(d-1)) is contained in the hints.

## 1. The martingale model

Let eps_1, eps_2, ... be independent fair bits, F_k = sigma(eps_1..eps_k), E_k the conditional expectation. A *node* is an atom nu of some F_{k-1}. Let c_k (1 <= k <= n) be F_{k-1}-measurable with values in {-1,0,1}. For a function f on a node nu of F_{k-1} put

 T_nu f = sum_{j=k}^n c_j E_{j-1} f, W = sum_{k=1}^n c_k.

**Theorem 1.** Let 1 < s < 2. There is a constant C_s such that for every D = 2^L, L >= 1, there are n and c_1..c_n as above with
(i) E W^2 >= D^2/2;
(ii) for every node nu there is a real function b_nu on nu with E_nu b_nu = 1, E_nu |b_nu|^s <= C_s, E_nu |T_nu b_nu|^s <= C_s.

**The walk.** Think of a walker with an integer position u; the step k moves it by c_k. Fix an integer m >= 2 with p0^{2-s} <= 1/3, p0 = 2^{-m}. There are L *stages* e = 1..L with D_e = 2^{L_e}, L_e = L-e+1, and times 0 = T_0 < T_1 < ... < T_L = n, chosen below. In stage e there are two ends, E_1 at position D_e and E_0 at position 0, and *sites*

 (1,j) at position D_e - 2^j, (0,j) at position 2^j, 0 <= j <= L_e.

So (1,L_e) is at 0 and (0,L_e) is at D_e. Rules of stage e:
- At a site (sigma,j) a coin is tossed (c = 0 meanwhile). If j < L_e it has 2 bits and the result is "up" if both are 1. If j = L_e it has m bits and the result is "cross" if all are 1. Otherwise the result is "down".
- After the coin the walker goes with unit steps (c = +1 or -1; the bits of these steps are not used) to its next place: up: (sigma,j+1); down: (sigma,j-1) if j >= 1, the end E_sigma (one step) if j = 0; cross: (1-sigma, L_e), i.e. D_e steps to the other side. At an end it stops: c = 0 for ever.
- At time T_e, e < L, every walker that has not stopped, wherever it is, goes with unit steps to the position D_{e+1}, which is the site (0,L_{e+1}) of stage e+1, and continues with the rules of stage e+1. At time T_L = n everything stops.
The start is at the site (1,L) of stage 1, position 0. (Positions of sites may coincide with ends; the rules refer to the state of the walker, not to its position.)

**Test functions.** Let nu be a node where the walker is at u_0. We define b_nu through the martingale f_t = E_t b_nu (t >= time of nu), which starts with f = 1 and changes only during coins. Let A be the running value of T_nu b_nu: A = 0 at nu, and A increases by c_t f_{t-1}. Put

 y = f u - A. (1.1)

During unit steps f is constant and y is constant. During a coin u and A are constant, so dy = u df. In stage e write F_1 = y/D_e, F_0 = f - F_1; so f = F_0 + F_1 and

 A = f u - y = F_0 u - F_1 (D_e - u). (1.2)

At E_1 we have A = D_e F_0, at E_0 A = -D_e F_1: at the end E_sigma we want the component of the *other* end to be zero. On side sigma let G be this component (G = F_0 for sigma = 1, G = F_1 for sigma = 0) and H the other one. With delta_j = 2^{j-L_e}, a coin at (sigma,j) that changes f by xi changes G by delta_j xi and H by (1-delta_j) xi.
*Rule S.* Let pi in (0,1) be the probability of up (or cross), given the bits known at that time. If the result is down, G becomes 0; if it is up or cross, G becomes G/pi; in both cases H changes by ((1-delta_j)/delta_j) times the change of G. This has mean zero, so it defines a martingale. If pi = 0, nothing changes. Inside a coin F is the conditional expectation of its value at the end of the coin; if T_e (below) interrupts a coin, F keeps the value it has then.
Rule S is linear in (F_0,F_1). When the walker crosses, G and H exchange their roles. At T_e the values f, y stay and the new components are F_1' = 2F_1, F_0' = F_0 - F_1. Write |F| = |F_0| + |F_1|; then |F'| <= 3|F|. If the walker reaches an end by a coin with result down, G = 0, so A = 0 there *exactly*.

*Exception.* If at nu it is already decided that the next event is the last step from (sigma,0) to E_sigma, then f stays 1 until this step (or until T_e, if T_e comes first); then A = +1 or -1 at the end.

**Lemma 1.** Consider one stage without time limit (T_e = infinity). There is B = B(s) >= 1 (independent of L) such that E sup_t |F_t|^s <= B if the walker starts with |F| <= 1 on the way to a site of level L_e or in a coin with pi > 0 there; and the same if it starts on the way to, or in a coin with pi > 0 at, a site (sigma,j), j < L_e, with |H| <= 1, |G| <= 2 delta_j. The walker stops almost surely.

*Proof.* From every site the end is reached within the next L_e + 1 coins with a probability bounded below; so it stops a.s. We bound the expected sum of |F|^s over the initial value and the values after those coins in which F changes; F changes only in coins. Inside one coin F is a martingale with finitely many steps, so by Doob's inequality in L^s the intermediate values cost only a factor C(s); hence E sup_t|F_t|^s is at most C(s) times this expected sum.
(a) *G = 0, |H| = 1, any level.* F does not change before the walker crosses, and the crossing coin does not change it either (G = 0); it only exchanges the roles: now |G| = 1, H = 0, at level L_e. The next coin changes F: with probability 1 - p0 the result is down, G = 0, H stays 0 (delta = 1), so F = 0 for ever; with probability p0 it crosses, G -> G/p0, and we are again in case (a), now with |H| = 1/p0. The probability g to reach level L_e from level L_e - 1 before the end is at most (1/4)/(3/4) = 1/3 (gambler's ruin). So from any place of the side the probability to cross before the end is at most h, h = p0 + (1-p0) g h, i.e. h <= (3/2) p0. Hence the expected sum Sigma satisfies Sigma <= 1 + h p0 p0^{-s} Sigma <= 1 + Sigma/2, since (3/2)p0^{2-s} <= 1/2; so Sigma <= 2 (truncate the number of crossings to see that Sigma is finite). If the walker starts inside a coin at level L_e, the first crossing has probability at most 1/2, and Sigma <= 1 + p0^{1-s} = C(s). **Here s < 2 is used.**
(b) *Level L_e, general (G,H).* Let Psi(G,H) be the expected sum, starting with a fresh coin. Down: G = 0, H unchanged, at most 2|H|^s by (a). Cross: components (H, G/p0) in the new roles. So Psi(G,H) <= |F|^s + 2|H|^s + p0 Psi(H, G/p0). Iterating, two crossings in a row have probability p0^2 and multiply (G,H) by 1/p0, i.e. contribute the factor p0^{2-s} <= 1/3. The series converges and Psi(G,H) <= C |F|^s, C = C(s). If the first coin has pi in [p0,1/2], replace p0 by pi in the first step only; the bound changes by a factor C(s).
(c) *Level j < L_e, |G| <= 2delta_j, |H| <= 1.* Let G_i, H_i be the values after i results "up" in a row. Since pi >= 1/4, |G_i| <= 2·4^i delta_j = 2·2^i delta_{j+i}. Each "up" changes H by at most 3|G_l|/delta_{j+l} <= 6·2^l, so |H_i| <= 1 + 6(1+..+2^{i-1}) <= 7·2^i. A result "down" at level j+i changes H by at most 2·2^i; then G = 0, |H| <= 9·2^i, and (a) gives at most 2(9·2^i)^s. At least i results "up" in a row have probability at most 2·4^{-i}. If level L_e is reached (i = L_e - j), (b) gives at most C(9·2^i)^s. So the expected sum is at most C sum_i 4^{-i} 2^{is} = C sum_i 2^{-(2-s)i} = C(s). QED

**Choice of the times.** Rule S is linear, there are finitely many positions, and E sup|F|^s < infinity; so by dominated convergence we can choose T_1, T_2, ..., T_L successively, T_e - T_{e-1} > 2D_{e-1} (D_0 := 0), such that every walker that starts at time T_{e-1} the way to (0,L_e) (for e = 1: at the start) satisfies

 E[|F_{T_e}|^s ; not stopped at T_e] <= 3^{-s}/2 · |F_{T_{e-1}}|^s, (1.3)

and, for e = 1, P(not stopped at T_1) <= 1/8.

**Proof of (ii).** Let Theta_e be the supremum of E|F_final|^s over all walkers that start at time T_{e-1} on the way to (0,L_e) with |F| <= 1; F_final is F when the walker stops or at time n. By Lemma 1 and (1.3), Theta_e <= B + (3^{-s}/2)·3^s Theta_{e+1}, Theta_L <= B; so Theta_e <= 2B.
Now let nu be any node, in stage e, with u = u_0, f = 1, A = 0; so F_1 = u_0/D_e, F_0 = 1 - u_0/D_e.
- *Walker on the way to a site of level L_e, or in the coin there with pi > 0:* if 0 <= u_0 <= D_e, |F| = 1. On the way after T_{e-1} we only know 0 <= u_0 <= 2D_e, and |F| <= 3.
- *On the way to (sigma,j), j < L_e, or in the coin there with pi > 0:* the distance of u_0 to E_sigma is at most 2^{j+1}, which is at most D_e; so 0 <= G <= min(1, 2delta_j) and H = 1 - G is in [0,1].
- *In a coin with pi = 0 at (sigma,j), j >= 1:* this is the case "on the way to (sigma,j-1)", with distance 2^j.
- *The exception:* |F| = 1 until the last step or T_e.
In all cases Lemma 1 (with B replaced by 3^s B) gives E sup_{t <= T_e}|F_t|^s <= 3^s B in stage e, and after T_e a factor 3^s Theta_{e+1} for those who have not stopped. So E|F_final|^s <= 3^s B(1 + 3^s·2B) =: C.
Since |b_nu| = |f| <= |F_final|, the bound for b_nu follows. T_nu b_nu is the final value of A: it is 0 for a walker that stops after a coin of Rule S, +1 or -1 in the exception, and at time n we have D_L = 2, 0 <= u <= 2, so |A| <= 2|F| by (1.2). So E|T_nu b_nu|^s <= C_s. If the walker has already stopped, b_nu = 1 and T_nu = 0.

**Proof of (i).** Start: (1,L), u = 0. By (a), P(cross at some time) <= (3/2)p0 <= 3/8. So with probability at least 1 - 3/8 - 1/8 = 1/2 the walker stops at E_1 in stage 1, and W = D. QED

*Remarks.* 1. For s = 2 the series in (a) and (c) diverge, as it must be. 2. W is not a martingale, in agreement with Proposition 1 below. 3. `code_blind_B/chain_check.py` evaluates the test functions exactly for one stage without time limit: for s = 1.5, m = 4 the supremum over all starts of E|b|^s is 13.85, 14.05, 14.07 for L = 2, 4, 6; E b = 1 up to 10^{-14}; A = 0 at all stops.

## 2. A smooth operator T_0 with (s,s)-systems and large norm

Q_0 = [0,1)^d, d >= 1. "Standard with constant C" means |K| <= C|x-y|^{-d}, |grad_x K| + |grad_y K| <= C|x-y|^{-d-1}.

**Theorem 2.** Let d >= 1, 1 < s < 2. There are C_d and C = C(d,s) such that for every Lambda there is a real *symmetric* kernel K_0 in C_c^infty, supported in the interior of Q_0 x Q_0, standard with constant C_d, whose operator T_0 satisfies:
(i) ||T_0||_{2->2} >= Lambda;
(ii) there is eta = 2^{-m'} such that |T_0 1_Q| <= C on Q for every dyadic Q in Q_0 of side at most eta;
(iii) for each of the finitely many dyadic Q in Q_0 of side larger than eta there is a real function b_Q^0, supported in Q, constant on the dyadic cubes of side eta, with avg_Q b_Q^0 = 1 and avg_Q |b_Q^0|^s + avg_Q |T_0 b_Q^0|^s <= C.

*Construction.* Take n and c_1..c_n from Theorem 1 for a large D. Let M >= 1 be the maximum of all |b_nu|. Let theta in (0,1/8) be a small number (a negative power of 2) that depends on n, M, s, d. Choose scales, all negative powers of 2,

 eta_0 = 1 > tau_1 > delta_1 > eta_1 > tau_2 > delta_2 > eta_2 > ... > eta_n, with tau_k <= theta eta_{k-1}, delta_k <= theta tau_k, eta_k <= theta delta_k,

eta_k = 2^{-m_k}. Let eps_k(x) be the m_k-th binary digit of x_1, x in Q_0. Under the Lebesgue measure on Q_0 these are independent fair bits, and eps_k is constant on dyadic cubes of side <= eta_k. So c_k = c_k(eps_1..eps_{k-1}) is a function on Q_0, constant on dyadic cubes of side eta_{k-1}. Let zeta_k in C^infty, 0 <= zeta_k <= 1, vanish at distance <= tau_k/2 from the faces of the grid of side eta_{k-1}, zeta_k = 1 at distance >= tau_k from them, |grad zeta_k| <= C/tau_k; a_k = c_k zeta_k is smooth with compact support in the interior of Q_0. Let Phi >= 0 be even, smooth, supported in the unit ball, int Phi = 1, Phi_delta = delta^{-d}Phi(./delta), and

 K_0(x,y) = sum_{k=1}^n (1/2)(a_k(x) + a_k(y)) Phi_{delta_k}(x-y).

It is symmetric, and supported in Q_0 x Q_0 because delta_k < tau_k/2. The k-th term is bounded by C delta_k^{-d}, its gradients by C delta_k^{-d-1} (as delta_k <= tau_k), and it vanishes for |x-y| > delta_k. Since delta_{k+1} <= delta_k/2, summation over k with delta_k >= |x-y| shows that K_0 is standard with a constant C_d.

*The functions b_Q^0.* Let Q in Q_0 be dyadic, eta_k < l(Q) <= eta_{k-1}, 1 <= k <= n. The digits eps_1..eps_{k-1} are constant on Q; they define a node nu of F_{k-1}. The digits eps_k..eps_n are independent fair bits on Q with the normalized Lebesgue measure, since l(Q) >= 2 eta_k. Let b_Q^0 = b_nu(eps_k(x),..,eps_n(x)) on Q, 0 outside. Then avg_Q b_Q^0 = 1, avg_Q|b_Q^0|^s <= C_s, |b_Q^0| <= M. We claim

 T_0 b_Q^0 = T_nu b_nu + r on Q, avg_Q|r|^s <= C(d,s). (2.1)

The j-th term of T_0 b is (1/2)[a_j (Phi_{delta_j} * b) + Phi_{delta_j} * (a_j b)].

*j > k.* Let P be a dyadic cube of side eta_{j-1} in Q, and x in P at distance at least 2tau_j from the faces of P. On B(x,delta_j) a_j is the constant c_j(P), and b_Q^0 is on P a function of x_1 that depends on eps_j..eps_n only; it is periodic with period 2eta_j, with mean E_{j-1}b_nu(P). So its difference to the mean has a primitive bounded by 2M eta_j, and integration by parts gives |Phi_{delta_j} * b_Q^0(x) - E_{j-1}b_nu(P)| <= C M eta_j/delta_j <= C M theta. So the j-th term is c_j E_{j-1}b_nu + O(M theta). The exceptional x fill at most C tau_j/eta_{j-1} <= C theta of Q, and there both quantities are at most M. Since there are at most n such j, the total contribution to avg_Q|r|^s is at most C n^s M^s theta <= 1, if theta is small.

*j = k.* On Q the function b_Q^0 - 1 depends on x_1 only, has period 2eta_k and mean zero, and l(Q) is a multiple of 2eta_k. So its primitive in x_1 that vanishes at one end of the x_1-interval of Q vanishes at the other end too, and is bounded by 2M eta_k. Since |grad_y(a_k(y)Phi_{delta_k}(x-y))| <= C delta_k^{-d-1}, integration by parts in Q shows that Phi_{delta_k} * b_Q^0 and Phi_{delta_k} * (a_k b_Q^0) are at most 1 + C M eta_k/delta_k <= 2 in absolute value. Also |c_k E_{k-1}b_nu| <= 1. So this term contributes O(1) to r.

*j < k.* In the same way |Phi_{delta_j} * b_Q^0| + |Phi_{delta_j} * (a_j b_Q^0)| <= C (l(Q)/delta_j)^d + C M eta_k/delta_j. Here l(Q) <= eta_{k-1} <= 2^{-(k-1-j)} eta_j <= 2^{-(k-1-j)} theta delta_j and eta_k <= theta delta_k <= 2^{-(k-j)} theta delta_j. The sum over j is at most C. This proves (2.1), and (iii) follows with eta = eta_n.

*Small cubes.* If l(Q) <= eta_n, |T_0 1_Q| <= C sum_j (l(Q)/delta_j)^d <= C sum_j 2^{-(n-j)d} <= C.

*Norm.* The same computation for Q = Q_0, with b = 1 in place of b_nu, gives T_0 1_{Q_0} = W + r with avg_{Q_0}|r|^2 <= C(d) (now M = 1, and theta is small depending on n). So ||T_0||_{2->2} >= (E W^2)^{1/2} - C >= D/sqrt(2) - C. QED

**Corollary (Question F).** Let d >= 1 and 0 < s < 2. There is a constant C such that for every Lambda there is a standard kernel K_0 in C_c^infty, real and symmetric, with constant C, and for *every* cube Q (any position) a function b_Q supported in Q with avg_Q b_Q = 1, avg_Q|b_Q|^s + avg_Q|T_0 b_Q|^s <= C, but ||T_0||_{2->2} >= Lambda. So (s,s)-accretive systems for T and T* on all cubes do not control the norm of T, for any s < 2.

*Proof.* We may assume 1 < s < 2 (Hölder). Every dyadic cube P has such a function b_P: for P in Q_0 by Theorem 2 (b_P = 1_P if l(P) <= eta); for P disjoint from Q_0 b_P = 1_P, T_0 b_P = 0; for P strictly larger than Q_0 b_P = c 1_{P \ Q_0}, c <= 2, T_0 b_P = 0. Let Q be any cube with sides parallel to the axes. It contains a dyadic cube P with l(P) >= l(Q)/4. Put b_Q = (|Q|/|P|) b_P. Then avg_Q b_Q = 1 and avg_Q|b_Q|^s <= C. On P the function T_0 b_Q is controlled. For x in Q \ P, |T_0 b_P(x)| <= C int_P |b_P(y)||x-y|^{-d}dy, and Hardy's inequality (HN Remark 2.11, for the exponent s in (1,infty)) gives int_{9P \ P}|T_0 b_P|^s <= C int_P|b_P|^s. (HN state it for 3P \ P; for x in 9P \ 3P the integral is at most C|P|^{-1}int_P|b_P|.) So avg_Q|T_0 b_Q|^s <= C. For a cube in another position take the largest dyadic cube in the concentric inscribed parallel cube; the argument is the same. Since T_0* = T_0, the functions serve T_0* as well. QED

## 3. Claim A: the surplus is carried out of the cubes

Let d >= 3, p, q in (1,2), 1/p + 1/q > d/(d-1). Put s = max(p,q) < 2 and take T_0, eta, b_Q^0 from Theorem 2, with ||T_0|| >= Lambda + C_1, C_1 = C_1(d) from (3.7) below. Let QQ be the finite set of dyadic Q in Q_0 with l(Q) > eta, and beta_Q := T_0 b_Q^0. All functions b_Q^0, beta_Q are bounded by some M_0; T_0 b_Q^0 is not small on Q, only avg_Q|beta_Q|^s <= C is known. We construct one more operator S, with kernel in C_c^infty, standard with a constant C(d), and test functions for T = T_0 + S.

**3.1. Data in a cell.** Let eps = 2^{-N} be much smaller than eta. A *cell* is a dyadic cube R in Q_0 of side eps; c_R is its center. For Q in QQ and a cell R put

 X_Q^R = (b_Q^0|_R, beta_Q(c_R)) in R^2 if R in Q, X_Q^R = 0 otherwise.

Fix once and for all chi, w, theta^1, theta^2 in C_c^infty, real, with
- chi >= 0, sum_{k in Z^d} chi(x-k) = 1, supp chi in (-1/4,5/4)^d, chi = 1 on [1/4,3/4]^d (so int chi = 1, and chi(.-k) = 0 on [1/4,3/4]^d for k != 0);
- supp w in (1/4,3/4)^d, int w = 0, int w^2 = 1, w = 0 on the ball V of radius 1/8 around the center;
- theta^1, theta^2 supported in the unit ball, int theta^a = 0, int theta^a theta^b = delta_{ab}.
Let chi_R, w_R be the copies of chi, w for the cell R (x -> (x - corner)/eps), V_R the copy of V; for a ball B = B(z,rho) let theta_B = (theta_B^1, theta_B^2), theta_B^a(x) = theta^a((x-z)/rho), so int theta_B^a theta_B^b = rho^d delta_{ab}.

**3.2. Chains.** Let lambda in (0,1) satisfy

 lambda p < (d-1)/d, (1-lambda) q < (d-1)/d. (3.1)

Such lambda exists exactly because 1 < ((d-1)/d)(1/p + 1/q). For every cell R we choose a chain of balls B_i = B_i^R = B(z_i,r_i), i = 1..N_R:
- (first part) r_i = 2^{-i-5} eps for i <= I, all in V_R; then r_i = r := r_I for i >= I;
- |z_i - z_{i+1}| <= 20 r_i; the balls of all chains are pairwise disjoint; each ball lies in the interior of one cube of the eps-grid of R^d; the balls with i > I do not meet the V_{R'} of the cells R' != R;
- if Q^1 in Q^2 in ... in Q^t = Q_0 are the elements of QQ that contain R (all ancestors of R of side > eta), there are indices I < k_1 < k_2 < ... < k_t such that B_i in Q^l for i <= k_l and B_{k_l + 1} is disjoint from Q^l; N_R = k_t + 1;
- N_R <= I + C(eps)/r, where C(eps) does not depend on r.
*Existence.* First part: z_1 = c_R, z_{i+1} = z_i - 4r_i e_1; the total length is at most 4·2^{-5}eps = eps/8. More precisely B_i lies in V_R since |z_i - c_R| + r_i <= sum_{l<i}4r_l + r_i < eps/8. For i > I follow a simple path of segments parallel to the axes. In R go from z_I in the directions e_1, e_2, ..., e_d (in this order) to a point all of whose relative coordinates (coordinates modulo eps, divided by eps) are in (1/16,1/8); this path does not meet any V_{R'}, R' != R, and leaves V_R for good. From then on every segment has its transverse relative coordinates in (1/16,1/8), so it meets no V_{R'} (relative coordinates in [3/8,5/8]) and crosses the faces of the eps-grid orthogonally. Leave Q^1 in the direction +e_1 or -e_1 through the face that is interior to Q^2 and stop in the first cell behind it; then leave Q^2 in direction +-e_2 through the face interior to Q^3; then Q^3 in direction +-e_1, and so on (Q^t = Q_0 through any face). While the path moves in direction e_2 its x_1-coordinate stays in the range of the neighbour of Q^1, so it does not return to Q^1, and so on. There are finitely many such paths; since d >= 3, two segments parallel to the axes with generic transverse coordinates do not meet, so after a small generic change of the turning points the paths of different cells are disjoint, and each path is simple. Now let r be small compared with all distances between different paths (and non-neighbouring segments) and with the distances of the turning points to the grid; put balls of radius r along the paths, with centers at the turning points and consecutive distances between 3r and 10r, such that no ball touches a face of the grid. (The junction with the first part: r_I = r by definition of I, i.e. r = 2^{-I-5}eps.) QED

*Amplitudes.* alpha_i = (eps/r_i)^{d lambda}, alpha'_i = (eps/r_i)^{d(1-lambda)}; alpha_0 = alpha'_0 = 1. So

 alpha_i alpha'_i r_i^d = eps^d. (3.2)

*Directions.* For e = (e^1,e^2) in R^2 put e^# = (e^2,-e^1). For the cell R choose unit vectors e_0, e_1, .., e_{N_R - 1}: e_0 = (0,1); e_i = X_{Q^l}^R/|X_{Q^l}^R| if i = k_l and X_{Q^l}^R != 0; all others (0,1).

**3.3. The operator S.** S = sum_R S^R, S^R = sum_{0<=i,j<=N_R, |i-j|<=1} S^R_{ij}, where (omitting R)

 S_{00}(x,y) = - eps^{-d}[chi_R(x)w_R(y) + w_R(x)chi_R(y)],
 S_{01}(x,y) = (alpha_1 r_1^d)^{-1} w_R(x) theta_1^1(y), S_{10}(x,y) = (alpha'_1 r_1^d)^{-1} theta_1^1(x) w_R(y),
 S_{i,i+1}(x,y) = alpha_i (alpha_{i+1} r_{i+1}^d)^{-1} (e_i·theta_i(x)) (e_i^#·theta_{i+1}(y)), i >= 1,
 S_{i+1,i}(x,y) = alpha_{i+1} (alpha_i r_i^d)^{-1} (e_i^#·theta_{i+1}(x)) (e_i·theta_i(y)), i >= 1,
 S_{ii}(x,y) = - r_i^{-d} theta_i(x)·M_i theta_i(y), M_i = e_{i-1}^# (x) e_{i-1} + e_i (x) e_i^#, 1 <= i < N_R, S_{N_R,N_R} = 0.

Here theta_i = theta_{B_i}, and (a (x) b)X = a (b·X). The matrix M_i is symmetric: e^# (x) e - e (x) e^# is the same matrix ((0,1),(-1,0)) for all unit vectors e.

*S is standard with a constant C(d), and int|S(x,y)|dy + int|S(x,y)|dx <= C(d).* The quotients alpha_i/alpha_{i+1} and their inverses are at most 2^d, and alpha_1, alpha'_1 <= 2^{6d}, r_1 = 2^{-6}eps. So each S_{ij}, |i-j| <= 1, is bounded by C r_i^{-d} (eps^{-d} for i or j = 0), its gradients by C r_i^{-d-1}, and |x-y| <= C r_i on its support. For given x and y at most C(d) of these functions are different from 0, because the balls are disjoint and the supports of the chi_R have bounded overlap. In particular

 ||S||_{2->2} <= C_1(d), |S 1_E| <= C_1(d) for every measurable E, and the same for S*. (3.7)

**3.4. Algebra on a chain.** For X in R^2 let b_0(X) = X^1 1_R + X^2 w_R, b_i(X) = alpha_i X·theta_i, b'_0(X) = b_0(X), b'_i(X) = alpha'_i X·theta_i (i >= 1). (In S_{00}b_0 we use int chi_R = eps^d in place of int_R chi_R; see 3.6 for the difference.) Then, for i >= 1,

 S_{00}b_0(X) = -X^2 chi_R - X^1 w_R, S_{01}b_1(X) = X^1 w_R, S_{10}b_0(X) = alpha_1 X^2 theta_1^1 = alpha_1 (e_0·X)(e_0^#·theta_1),
 S_{i,i+1}b_{i+1}(X) = alpha_i (e_i^#·X)(e_i·theta_i), S_{i+1,i}b_i(X) = alpha_{i+1}(e_i·X)(e_i^#·theta_{i+1}),
 S_{ii}b_i(X) = -alpha_i [(e_{i-1}·X)(e_{i-1}^#·theta_i) + (e_i^#·X)(e_i·theta_i)].

(For S_{10} use eps^d = alpha_1 alpha'_1 r_1^d.) Hence

 (S_{00}b_0 + S_{01}b_1)(X) = -X^2 chi_R; (S_{i,i-1}b_{i-1} + S_{ii}b_i + S_{i,i+1}b_{i+1})(X) = 0 for 1 <= i < N_R. (3.3)

The same identities hold for S* and b'_i. Indeed S_{00} is symmetric; (S_{10})* b'_1(X) = X^1 w_R; (S_{01})* b'_0(X) = (alpha_1 r_1^d)^{-1} eps^d X^2 theta_1^1 = alpha'_1 X^2 theta_1^1; by (3.2) (S_{i,i+1})* b'_i(X) = alpha_i alpha'_i r_i^d (alpha_{i+1}r_{i+1}^d)^{-1}(e_i·X)(e_i^#·theta_{i+1}) = alpha'_{i+1}(e_i·X)(e_i^#·theta_{i+1}), and in the same way (S_{i+1,i})* b'_{i+1}(X) = alpha'_i (e_i^#·X)(e_i·theta_i); and M_i is symmetric.
*Truncation.* If the chain is cut after the ball k, i.e. b_i(X) is used for i <= k only, the only missing term on B_0,..,B_k is S_{k,k+1}b_{k+1}(X) = alpha_k (e_k^#·X)(e_k·theta_k). **It vanishes if X is a multiple of e_k**, and so does the missing term alpha'_k(e_k^#·X)(e_k·theta_k) for S*. By the choice of the directions this is the case for X = X_{Q^l}^R and k = k_l.
**3.5. Test functions for Q in QQ.** Let N_R(Q) = k_l if Q = Q^l in the notation of 3.2 (the last ball before the chain of R leaves Q). Put

 b_Q^1 = b_Q^0 + sum_{R in Q} [ beta_Q(c_R) w_R + sum_{i=1}^{N_R(Q)} alpha_i X_Q^R·theta_i^R ],
 b_Q^2 = b_Q^0 + sum_{R in Q} [ beta_Q(c_R) w_R + sum_{i=1}^{N_R(Q)} alpha'_i X_Q^R·theta_i^R ].

They are real, supported in Q, and have mean 1, because all w_R and theta_i^R have mean zero.
*Norms.* The balls are disjoint, so ||b_Q^1||_p <= ||b_Q^0||_p + C(sum_{R in Q}|beta_Q(c_R)|^p eps^d)^{1/p} + C(sum_{R in Q}|X_Q^R|^p sum_{i<=N_R(Q)} alpha_i^p r_i^d)^{1/p}. The first part of a chain contributes
 sum_{i<=I} alpha_i^p r_i^d = eps^d sum_{i<=I}(r_i/eps)^{d(1-lambda p)} <= C eps^d,
since lambda p < 1; the second part at most (C(eps)/r)(eps/r)^{d lambda p} r^d = C'(eps) r^{d-1-d lambda p}, which tends to 0 as r -> 0 with eps fixed, by (3.1). **This is the place where 1/p + 1/q > d/(d-1) is used**: a chain is a curve and costs r^{d-1} instead of r^d. Since |X_Q^R| <= C M_0 and sum_{R in Q}|X_Q^R|^p eps^d <= C int_Q(|b_Q^0|^p + |beta_Q|^p) + o(1)|Q| as eps -> 0 (beta_Q is smooth and T_0 is fixed), we get for small eps and then small r

 ||b_Q^1||_p^p <= C int_Q (|b_Q^0|^p + |T_0 b_Q^0|^p) + |Q| <= C(d,p,q)|Q|,

by (iii) of Theorem 2, because p <= s. In the same way ||b_Q^2||_q^q <= C(d,p,q)|Q|, with (1-lambda)q < (d-1)/d and q <= s.

**3.6. T b_Q^1 on Q.** We claim: ||1_Q T b_Q^1||_{q'}^{q'} <= |Q| and ||1_Q T* b_Q^2||_{p'}^{p'} <= |Q|, if first eps and then r is small enough (depending on T_0 and the finite set QQ). Write T b_Q^1 = beta_Q + T_0(b_Q^1 - b_Q^0) + S b_Q^1.
(a) *T_0(b_Q^1 - b_Q^0).* By the mean value property |T_0 w_R| <= C(K_0) eps·eps^d, |T_0(X·theta_i)| <= C(K_0)|X| r_i^{d+1}. The number of cells is at most eps^{-d}; the first parts of the chains contribute at most C(K_0)M_0 eps^{-d} sum_i alpha_i r_i^{d+1} <= C(K_0)M_0 eps, the second parts O(r^{d - d lambda}) for fixed eps, and d lambda < d-1. So this term is at most C(K_0,M_0)eps + o(1), where o(1) -> 0 as r -> 0 with eps fixed, uniformly in x.
(b) *Pairings of the kernels S^R_{ij} with b_Q^1.* For j >= 1 the kernel S^R_{ij}(x,.) is a combination of theta_j^{R,1}, theta_j^{R,2}. On the ball B_j^R the function b_Q^1 is the sum of a constant (b_Q^0; the ball lies in one cell or outside Q_0), of beta_Q(c_{R'})w_{R'} for the cell R' that contains the ball (if R' in Q), and of its own chain term, if R in Q and j <= N_R(Q). The constant gives 0. If j <= I the ball lies in V_R, where w_R = 0; if j > I the term with w_{R'} gives at most C M_0 (r/eps) r^d, hence after multiplication by the size C r^{-d} of the kernel a term O(M_0 r/eps) = o(1).
For j = 0 we need int w_R b_Q^1 and int chi_R b_Q^1. Chain terms of the first parts give 0: a ball in V_R is a set where w_R = 0 and chi_R = 1, chi_{R'} = 0 = w_{R'} for R' != R, and the theta's have mean zero. Chain terms of the second parts give at most C (r/eps) sum |alpha_i X·theta_i|_{L^1} <= C(eps)M_0 (r/eps) r^{-1} r^{d - d lambda} = o(1). Further, int w_R b_Q^0 = 0, int w_R sum_{R'} beta_Q(c_{R'})w_{R'} = beta_Q(c_R)eps^d if R in Q and 0 otherwise, int chi_R w_{R'} = 0 for all R, R', and int chi_R b_Q^0 = eps^d(b_Q^0|_R + J_R), where |J_R| <= 2M_0, and J_R = 0 unless b_Q^0 has a jump between R and a neighbouring cube of the eps-grid. (For R outside Q read b_Q^0|_R = 0.)
(c) *Sum.* Insert this in S b_Q^1 = sum_R sum_{i,j} int S^R_{ij}(.,y)b_Q^1(y)dy and look at a point x of Q. For R not in Q the terms of (b) that are not o(1) are -J_R w_R(x), which vanish at x, since w_R lives in R. For R in Q the main terms are exactly the ones of 3.4 with X = X_Q^R, truncated at k = N_R(Q). By (3.3) and the remark on truncation their sum on Q is -beta_Q(c_R)chi_R(x): the terms on the balls B_1..B_k cancel (including the last ball, because e_k is parallel to X_Q^R), and the only other term, S_{k+1,k}b_k(X), lives in B_{k+1}, *outside* Q. At a given x at most C(d) of the o(1)-terms are present. So on Q

 S b_Q^1 = - sum_{R in Q} beta_Q(c_R) chi_R - sum_{R in Q} J_R w_R + o(1). (3.8)

(d) *Conclusion.* beta_Q - sum_{R in Q}beta_Q(c_R)chi_R is at most C(K_0,M_0)eps at the points of Q with distance > eps to the boundary of Q, and at most 2M_0 at the others. So |T b_Q^1| <= C(K_0,M_0)eps + o(1) on Q outside a set of measure C(Q,eta)eps (the points at distance <= 2eps from the faces of the grid of side eta), and |T b_Q^1| <= C M_0 + o(1) on this set. Hence int_Q|T b_Q^1|^{q'} -> 0 if first r -> 0 and then eps -> 0. The same proof applies to T* and b_Q^2, since T_0* = T_0, T_0 b_Q^0 = beta_Q, and the algebra of 3.4 holds for S*, b'_i. As QQ is finite, eps and r can be chosen for all Q in QQ at once.

**3.7. All other dyadic cubes.** Put b_Q^1 = b_Q^2 = 1_Q if Q is in Q_0 with l(Q) <= eta, or disjoint from Q_0. Then |T_0 1_Q| <= C on Q (Theorem 2 (ii), resp. T_0 1_Q = 0), and |S 1_Q|, |S* 1_Q| <= C_1(d) by (3.7). If Q strictly contains Q_0, put b_Q^1 = b_Q^2 = c 1_{Q \ Q_0} with mean one, c <= 2; then T_0 b = 0, |S b|, |S* b| <= 2C_1.

**3.8. Conclusion.** K = K_0 + S(x,y) is real, in C_c^infty, standard with a constant C(d); ||T|| >= ||T_0|| - ||S|| >= Lambda; and all conditions of Claim A hold with a constant C*(d,p,q). **Claim A is proved.** QED

*Remarks.* 1. T is not symmetric (unless alpha_i = alpha'_i, i.e. p = q and lambda = 1/2). 2. *What the chains carry.* For two cubes Q, Q' and a cell R in both, the number (beta_Q b_{Q'}^0 - b_Q^0 beta_{Q'})(R)|R| is a conserved charge: if T b_Q^1 = 0 and T* b_{Q'}^2 = 0 on R, it must flow out of R (pair T b_Q^1 with b_{Q'}^2). For Q = Q' it is zero because T_0 is symmetric and b_Q^1, b_Q^2 come from the same b_Q^0; for Q strictly inside Q' it leaves Q through the link k_l, which is open for b_{Q'} and closed for b_Q. 3. *Where s < 2 enters.* Only in Theorem 1. By the theorem of Section 5 for s >= 2 there is no T_0 with (2,2)-systems and large norm.

## 4. Question E: one operator
**Proposition 3.** Let d >= 3 and suppose that the assertion of Claim A holds for (d,p,q) with the constant C* (for p, q in (1,2), 1/p+1/q > d/(d-1), this is Section 3). Then there is one kernel K in C^infty(R^d x R^d), |K| <= min(1, C*|x-y|^{-d}), |grad_x K| + |grad_y K| <= C*|x-y|^{-d-1}, such that T has a (p,q')-accretive and T* a (q,p')-accretive system on the dyadic cubes (unbuffered), with constants max(C*,2), but T is not bounded on L^2.

*Proof.* Let K_n be the kernel of Claim A with Lambda = n. A dilation x -> 2^{-m}x with an integer m maps dyadic cubes to dyadic cubes, and K_n -> 2^{-md}K_n(2^{-m}x, 2^{-m}y) preserves the kernel constants, the operator norm and the normalized conditions on the test functions. So we may assume |K_n| <= 1, supp K_n in B(0,2^{M_n})^2 with integers M_n >= 1.
Choose integers L_n with L_n >= M_n + 3 and L_m >= max_{n<m} M_n + m + 3, and v_n in 2^{L_n} Z^d such that dist(U_m, U_n) >= 2^{L_m + 1} sqrt(d) for n < m, where U_n = v_n + [-2^{M_n}, 2^{M_n})^d. Let K^{(n)}(x,y) = K_n(x - v_n, y - v_n), K = sum K^{(n)}. The supports lie in the pairwise disjoint sets U_n x U_n, and every compact set meets finitely many of them. So K is smooth with the stated bounds, and ||T||_{2->2} >= sup_n ||T_n|| = infinity.
Each U_n is the union of 2^d dyadic cubes V_{n,i} of side 2^{M_n} with the common vertex v_n. If Q is dyadic with side at most 2^{M_n} and meets U_n, then Q is contained in one V_{n,i}.
*Cubes in some V_{n,i}.* Translate the test functions of T_n; translation by v_n maps dyadic subcubes of V_{n,i} to dyadic cubes. Since they live in U_n, T b_Q = T_n b_Q and T* b_Q = T_n* b_Q, and the constants are C*.
*All other dyadic cubes Q*, side 2^k. Put b_Q = c_Q 1_{Q \ union U_n} with mean 1. Then T b_Q = T* b_Q = 0, because K vanishes unless x and y lie in one U_n. It remains to see that c_Q <= 2. Let Q meet U_n; then k > M_n, so Q intersects U_n in a union of cubes V_{n,i}. If k < L_n, v_n is a vertex of dyadic cubes of side 2^k, so Q contains at most one of them and |Q intersect U_n| <= 2^{-d}|Q|. If k >= L_n, |Q intersect U_n| <= 2^{(M_n + 1 - k)d}|Q| <= 4^{-d}|Q|. Let m be the largest index with Q intersect U_m nonempty. For n < m also Q intersect U_n nonempty implies 2^k sqrt(d) >= dist(U_m,U_n), so k > L_m, and |Q intersect U_n| <= 2^{(M_n + 1 - L_m)d}|Q| <= 2^{-(m+2)d}|Q|. Altogether |Q intersect union U_n| <= (2^{-d} + 2^{-2d})|Q| <= |Q|/2 for d >= 3. QED

## 5. Question F for s >= 2, and what cannot replace the model of Section 1
For s < 2 see the Corollary in Section 2. *For s >= 2* (s,s)-systems on the dyadic cubes do control the norm: with p = q = s, 1/p + 1/q <= 1, and T b_Q in L^s-average is in L^{q'}-average, because q' = s' <= s; the systems are automatically buffered by Hardy's inequality, and HN Theorem 2.10 applies. So s = 2 is the exact threshold.
The following shows that the walk in Theorem 1 cannot be a martingale.

**Proposition 1.** Let s in (1,2], let (F_k)_{0<=k<=N} be the dyadic filtration of a cube Q_0 obtained by successive halvings, and W = sum_{k=1}^N rho_k with E_{k-1} rho_k = 0, |rho_k| <= 1. Suppose that for every atom R of F_j, 0 <= j < N, there is h_R in L^s(R) with E_R h_R = 1, E_R|h_R|^s <= C^s and E_R|sum_{k>j} rho_k E_{k-1}h_R|^s <= C^s. Then E_R sum_{k>j} rho_k^2 <= C'(C,s) for all R, i.e. W is in dyadic BMO with a norm that depends only on C and s.

*Proof.* Since every atom is halved and E_{k-1}rho_k = 0, |rho_k| = r_{k-1} with r_{k-1} F_{k-1}-measurable. Fix R in F_j, h = h_R, h_k = E_k h, h* = sup_k |h_k|. By Doob, E_R(h*)^s <= C_2^s; by Burkholder–Davis–Gundy, S^2 = sum_{k>j} r_{k-1}^2 h_{k-1}^2 satisfies E_R S^s <= C_1^s.
Let K >= 1 and let sigma be the first n with e_n := sum_{j<k<=n} r_{k-1}^2 >= K (sigma = infinity if there is none); put e = e_{min(sigma,N)}, so e <= K+1. The event {k <= sigma} depends only on e_{k-1}, which is F_{k-2}-measurable. So
E_R sum_{k<=sigma} r_{k-1}^2 h_{k-1} = E_R[h e] >= K - C - K C P_R(sigma = infinity)^{1/s'},
because |e - K| <= 1 on {sigma < infinity} and 0 <= K - e <= K otherwise. Suppose P_R(sigma = infinity) <= eta with C eta^{1/s'} <= 1/2; then the right side is at least K/2 - C.
Now split the left side by the size of h_{k-1}. Where h_{k-1} < 1/4 it is at most (K+1)/4. Where h_{k-1} > H it is at most E_R[e h* 1_{h*>H}] <= (K+1)H^{1-s}C_2^s <= (K+1)/8 for H = H(C,s). Where 1/4 <= h_{k-1} <= H it is at most H E_R min(16 S^2, K+1) <= H 4^s C_1^s (K+1)^{1-s/2}, since min(a,b) <= a^{s/2} b^{1-s/2}. Together
K/2 - C <= 3(K+1)/8 + C_3 (K+1)^{1-s/2},
which fails for K >= K_0(C,s). So for K = K_0: P_R(sum_{k>j} r_{k-1}^2 >= K) <= 1 - eta for *every* atom R, with eta = eta(C,s) > 0. Iterate from the atoms where sigma < infinity (each step adds at most K+1): P_R(sum_{k>j} r_{k-1}^2 >= m(K+1)) <= (1-eta)^m. Hence E_R sum_{k>j} rho_k^2 <= (K+1)/eta. QED

The same holds for the adjoint, i.e. if T_0* is such a paraproduct. The role of s < 2 in the proof is the exponent 1 - s/2 < 1; it does not become critical at s = 2.

## 6. Claims B and C: what is and is not covered
**Claim B.** For d = 3 the condition is 1/p + 1/q > 3/2; if q >= 2, then 1/p > 1, which is impossible. So for d = 3 Claim B is Claim A, and it is proved. For d >= 4 the additional range is p < 2 <= q with 1/p + 1/q > d/(d-1), and the symmetric one.
What is needed there: Section 3 applies word by word to any standard T_0 with kernel in C_c^infty supported in Q_0 x Q_0, not only a symmetric one, if there are functions b_Q^{0,1}, b_Q^{0,2} (Q in QQ), real, supported in Q, of mean one, constant on the cubes of side eta, with

 avg_Q (|b_Q^{0,1}|^p + |T_0 b_Q^{0,1}|^p) <= C, avg_Q (|b_Q^{0,2}|^q + |T_0* b_Q^{0,2}|^q) <= C, (6.1)
 b_Q^{0,1} · T_0* b_Q^{0,2} = b_Q^{0,2} · T_0 b_Q^{0,1} on Q, (6.2)

and T_0 1_Q, T_0* 1_Q = O(1) on Q for the dyadic Q in Q_0 of side <= eta. Indeed, then the vectors X_Q^R = (b_Q^{0,1}, T_0 b_Q^{0,1})(R) for S and X'_Q^R = (b_Q^{0,2}, T_0* b_Q^{0,2})(R) for S* are parallel, so one direction e_{k_l} closes the exit of Q for both; the norms of the chains are the same as before, with q in place of q < 2, because (3.1) only uses 1/p + 1/q > d/(d-1).
For q >= 2 such a T_0 with a large norm cannot be symmetric (Section 5 with s = q). In the model of Section 1 the tails of the test functions come from the double crossings, whose probability p0^2 and factor 1/p0 give the exponent 2 for T and T* at once. A walk for which only T has these tails (while the test functions of T* are light) is needed, as hint (4) says. I did not find one: with steps that are known in advance T is self-adjoint, and with random steps T contains a martingale paraproduct, and for a pure paraproduct Proposition 1 excludes (s,s)-systems for every s > 1. I did not find a mixture of both kinds of steps that works.

**Claim C.** The test functions of Section 3 are made for dyadic cubes: a chain can leave Q only through a link whose direction is parallel to X_Q^R. If Q is not dyadic, almost every chain crosses the boundary of Q at a link prepared for another cube; the missing term of 3.4 is then of size alpha_k|X_Q^R| on a ball of radius r, and its L^{q'}-norm is large, because (3.1) forces lambda q' > 1. Prepared exits at all positions of the boundary were not found. For the (s,s)-systems of T_0 the step from dyadic to all cubes is easy (Corollary in Section 2), since there T_0 b_Q is only needed in L^s near Q, and Hardy's inequality holds for the exponent s.

## 7. Side question D
**Proposition 2.** Let K be a standard kernel, not necessarily bounded, and let p, q in (1,infty), 1/p + 1/q <= 1. Suppose that for every delta > 0 the truncation T_delta has a (p,q')-accretive system and (T_delta)* a (q,p')-accretive system (not buffered), with constants independent of delta (the systems may depend on delta). Then ||T_delta||_{2->2} <= C with C independent of delta.

*Proof.* Let chi in C^infty(R), chi = 0 on (-infty,1], chi = 1 on [2,infty), K^delta(x,y) = chi(|x-y|/delta)K(x,y), and S the operator with kernel K^delta. K^delta is bounded by C delta^{-d}, and it is a standard kernel with constants independent of delta: chi(|x-y|/delta) varies only where delta <= |x-y| <= 2 delta, with gradient at most C/delta <= 2C/|x-y|. The difference E = T_delta - S has a kernel bounded by C delta^{-d} and supported in |x-y| <= 2delta, so |E f| <= C Mf and |E* f| <= C Mf. In particular ||E||_{2->2} <= C.
Since 1/p + 1/q <= 1, p >= q' and q >= p'. For the test function b_Q of T_delta, by Hölder on Q and the maximal theorem in L^p,
||1_Q E b_Q||_{q'} <= C|Q|^{1/q' - 1/p}||M b_Q||_p <= C|Q|^{1/q'}.
So S has a (p,q')-accretive system, and in the same way S* has a (q,p')-accretive system, with uniform constants. They are automatically buffered: for x in 2Q \ Q, |S b_Q(x)| <= C int_Q |b_Q(y)||x-y|^{-d}dy, and HN Remark 2.11 (Hardy's inequality on L^{q'}, q' in (1,infty)) gives ||1_{2Q\Q} S b_Q||_{q'} <= C||b_Q||_{q'} <= C|Q|^{1/q'}. HN Theorem 2.10 (buffered (p,q')- and (q,p')-systems for an operator with a qualitatively bounded standard kernel imply an L^2 bound that depends only on the constants) gives ||S||_{2->2} <= C. QED

*For 1/p + 1/q > 1* the proof breaks at one point only: 1_Q E b_Q is bounded in L^p-average, not in L^{q'}-average, and E b_Q can be large in L^{q'} near spikes of b_Q of width delta. If the same functions b_Q serve T_t for all t in [delta, 2delta], then S b_Q = int chi'(t) T_{delta t} b_Q dt is bounded in L^{q'}-average on Q, and D follows from the unbuffered theorem for S wherever that theorem holds. In the general form of the question I have no answer.


## 8. Numerical checks (evidence only, no proof uses them)
- `code_blind_B/chain_check.py`: exact evaluation of the test functions of Theorem 1 (see the remark there).
- `code_blind_B/chain_algebra.py`: the identities (3.3) and the truncation rule for S and S*, d = 3, lambda = 0.37, four exits with random vectors X_Q: errors below 10^{-15} relative to the amplitudes; the output outside is of the size of the amplitude.
- Earlier experiments that led to the model: `value_iteration.py` and `stopped_game.py` (homogeneous self-adjoint walks: costs grow like n^{s/4}), `automaton_search.py`, `design_ascent.py` (random and optimized perfect dyadic operators), `halfline_game.py`, `interval_game.cpp` (non-symmetric models on a walk stopped at one or two ends).

## 9. Literature (searched 04:40-04:46 PT, after the proofs were written down)
No page with text of this project was opened. Searches: "local Tb theorem without buffer condition counterexample ...", "local Tb theorem rough test functions buffer ... counterexample small exponents ...", "2026 arXiv local Tb theorem unbuffered testing conditions L^p counterexample ...".
- HN (arXiv:1206.0907), after Theorem 2.10: whether the word "buffered" can be removed for general exponents remains open.
- Martikainen, Mourgoglou, Tolsa (arXiv:1512.02950, Theorem 4.6: p = q, antisymmetric kernels; Corollary 3.6 for the underlying Cotlar inequality) and arXiv:2610.40135 (October 2026, Corollary 1.5: general kernels, metric spaces): no buffer is needed for p, q in (1,2] with 1/p + 1/q < 1 + 1/(d max(p,q)); the test functions are the same for all truncations. Since 1/(d max(p,q)) < 1/(d-1), this range does not meet the range of Claim A. The paper of 2026 says that it is not known whether the unbuffered theorem for fixed truncations holds for the full range of exponents.
- I found no counterexample to the unbuffered theorem in print. Claim A (and Claim B for d = 3) answers the open question negatively for p, q < 2 and 1/p + 1/q > d/(d-1). For Question F I found no statement in the literature.
