Curated by Paata Ivanisvili

# N162, part 2 (Theorem 12): hostile audit no. 2

Target: `n162_U_audit_version.md`, md5 17bed3ac62c782bebee8254feac3065b (checked), 188 lines. Started 30 December 2026, 08:59 PST.
Role: hostile auditor (independent of audit no. 1, which was not read). Programs: `n162_U_audit_hostile_2_code/`.

## Verdicts

**Theorem 12 is correct. No fatal error, no gap that needs a new idea; seven cosmetic corrections (list of issues below, each with its complete text).**

| claim | verdict |
|---|---|
| Lemma 1, Lemma 2, Lemma 3 | VALID |
| Lemma 4 (gain of a layer, uniform in S and p) | VALID WITH FIXES (issue 1: add p >= P_0) |
| Lemma 5 (a), (b), (c) | VALID WITH FIXES (issues 2, 3: factor 2 in P_0, one line on partial layers) |
| Lemma 6, polynomial w, (3.1)-(3.5), leaves | VALID |
| Lemma 7 (free nodes in the leaves, tau_I) | VALID |
| Proposition 8, Steps 1-6 | VALID (issues 5, 7 cosmetic) |
| Lemma 9 | VALID WITH FIXES (issue 4: radius 1.95 instead of 2) |
| Proposition 10 (finite version) | VALID |
| Lemma 11 (absolute constant of uniform perfectness) | VALID |
| Lemma 13 (one step) | VALID WITH FIXES (issue 6: conditions on eta written out) |
| Theorem 12 (every Leja sequence, every A) | VALID |

## Log of the audit (step - what I checked - result)

Everything below was read twice; the second reading changed nothing in the results.

### Section 0 and Section 1, line by line

* Lemma 1: discs B_c disjoint (|c-c'| >= max >= (d_c+d_c')/2 > (d_c+d_c')/4); no B_c, c != c_1, meets B(c_1,3d/4) (two cases d_c >= d, d_c < d checked); H(z_1) = log 3, H(c_1) >= log(3a/4) - V_0; Harnack at relative distance 1/3 gives the factor (1+1/3)/(1-1/3) = 2; so V_0 >= log(3a/4) - log 9 = log(a/12). Correct, also for |R| = 1.
* Lemma 2: identity |(1+tau)c-c'|^2 = tau^2+(1+tau)|c-c'|^2 correct, |v((1+tau)c)| >= tau a/d, so U((1+tau)c) >= log(12 tau/d). Case D <= 2t: the chain lies on |z| = 1+t (arc length <= 2 pi t), discs of radius 3t/4 stay in |z| > 1+t/4 >= 1+d/4, where U >= 0. Case D > 2t: in B(omega,3D/4) every |z-c'| >= D/4 > d/2 >= d_{c'}/4, so U >= 0 and harmonic there; both z' and (1+D/2)omega lie in the disc of radius D/2; second chain in |z| > 1+D/8 > 1+d/4. Only a bounded number of discs in each case, so c_3 is absolute. Correct.
* Lemma 3: (a), (b), (c) recomputed: t_{p-1-r} = 2 pi - t_r, |e^{it}-e^{it_r}||e^{it}-e^{-it_r}| = 4|x^2-x_r^2|, |P'| from d/dt; g increasing, g/sin decreasing, neighbour quotient <= 3; wrap-around pi-Delta >= pi/p. Correct. Also d_r >= 1/p^2 (used in Section 2) since sin(pi/2p) >= 1/p.
* Lemma 4: (1.1) and (1.2) follow as written; the constant is P_0 = (24 e^g)^{1/c_3}, independent of p and S. One missing hypothesis: when X > 2 the text replaces X by 2, and then gets p^{c_3} instead of P_0^{c_3}; so p >= P_0 has to be assumed. This is true in the application (p is chosen after P_0). COSMETIC.

Numerical attack on Lemma 3 and Lemma 4 (`lemma4_attack.py`: structured sets, random densities, descent by flips and swaps, p = 16 ... 256, P_0 = 1 ... 32): b^p = 0.60-0.61, min|c-c'|/max(d,d') >= 4.3, quotient in (1.2) at most 0.33 (claimed <= 12). The smallest value of log max_R|u_S| + min_omega log|v_S(X omega)| is always attained for |S| = p-1 (one site left) and equals log P_0 - 0.50 up to 0.03, uniformly in p; no set S does worse. So numerically (1.1) holds with P_0 about 1.65 e^g, i.e. the exponent c_3 is 1 in practice. No contradiction, and P_0 does not depend on p.

### Section 2 with Lemma 5

Checked: distances in the digit set T; (2.1) for all pairs of kinds (i), (ii); discs B(c_I,R_I) disjoint and B(c_I,2R_I) free of other B(c_I',R_I'); C_1(p) <= 8 p^2 eps_0.
* (a) recomputed for each kind: c in Lambda_lambda minus S: identity, minimum 0 attained. c in an outer layer lambda': beta-Pi(c) = -2 lambda' + log|v_S(c)| + sum over the layers strictly between, (1.1) gives y+(g-2)(lambda'-lambda), and (g-2)k >= g/2-1+k for g >= 4. c in S: (1.2) gives >= -log(12p^2). c in an inner layer mu: 2(lambda-mu)-C(p), C(p) free of G, and log(|c|/3s) >= G log 8 repairs it. Non-main clusters: by definition of beta_I as a maximum over ALL states. End lambda = 0: only I_0 is inside; end lambda = M-1: only outer clusters are outside; both covered.
* (b): the partial layers contribute between -C and C(1+k): for the lower bound of log|u_{S'}(q)|, S' nonempty, one needs (1.1) for the complement of S' [Lemma 4 with S := Lambda minus S', max|u| <= 2^p]; the text does not say this. COSMETIC. For k >= 0 the main term p log X k^2/2 is right. Third claim: also checked for e = lambda(I')-lambda(I) < 0 and for main clusters I = I_c, c in S (Upsilon = O(C) >= 0).
* (c): beta_{I_0} >= g+1 because y(0,empty) = 0 (used later in Section 5), beta_{I_0} <= C.
Result: no error.

### Section 3

* (3.1): vanishing of Re(a zeta^k - conj(a) zeta^{-k}) on |zeta| = 1, Fourier coefficient bound |a_k|(r^k-r^{-k}) <= 2 omega log r for g >= 0, r -> Lambda_1. Third claim: 4 log(Lambda_1) sum 16^{-k} = 0.267 log Lambda_1, fine for eps_0 <= 1/1300.
* Lemma 6: decomposition of the equilibrium potential into p_I, sweeping of mu_I from |zeta| = 1 to |zeta| = 1/2 (integral of the product of the two Fourier series recomputed: gives -Re(conj(a_k) zeta^{-k})), mu_I >= 0; discretisation error <= 4 pi per cluster, |D_I - N_0 omega_I| <= 1 costs <= CM per cluster, <= CM clusters: O(CM^2). Correct, valid also in 3/4 <= |zeta| <= 1 by continuation.
* Polynomial w: L_I is a polynomial of degree <= N-1 independent of the choice of Gamma_I (no zeros of Q between the circles); signs in (3.2) recomputed, correct; |h_I|^{+-1} <= e^{CM^2} against |Q| >= e^{M^4/2} on Gamma_I and |Q| <= e^{-M^4/5} for |zeta| <= 3/4. w != 0 outside: g >= min omega_I there by the minimum principle, so N_0 g >= M^4. Number of zeros: sum D_I = N = deg w, so the zeros listed are all zeros.
* (3.3), (3.4): log|Xi_I/zeta| = O(eps_1)+O(M^{-2}); derivative of log(Xi_I/zeta) from the bound of its real part; univalence from |f(zeta)-f(zeta')| <= C_a eps_1|zeta-zeta'| in the annulus. Correct. Leaves: diam in [1.9,2.1] theta delta_I, distances >= 3.9 delta_I|l-l'|. Correct.
* (3.5): only sites of the layers lambda..lambda(I)-1 (not visited) and visited sites in layers >= lambda(I) remain after cancellation; the site c in whose tree I lies gives <= C_a eps_0; outer clusters: 4 p s_I <= 1/25 per layer. Correct. Third claim correct (this is what C_1(p) in g_{I_0} is for).
* Lemma 7: main term; same cluster: derivative (r-Re v)/|r-v|^2 = O(1+D_I/|l-l_i|^2), times theta/D_I, summable: C_a theta, for ANY choice of x_i' in E_i; other clusters: dipole bound, uniform in the choice; second nodes: |y_c-c| <= 1.3 s, so uniform in y_c. In case (b) only the lower bound is claimed and only it is used ((4.4)). Differences of tau: recomputed for layers between, above and below, trees, I_0, outer clusters. Correct; C_a does not depend on theta because all theta-terms are C_a*theta.
Result: no error.

### Section 4, Proposition 8 (all six steps)

Set-up: F-u = -log|w_t|+const with the nodes = first nodes of the visited leaves plus one y_c per c in V; (4.1) checked for S empty/nonempty and lambda = 0. (4.2): value of Y at x_i, i in sigma, finite and >= y_t. (4.3), (4.4): correct, z_i exists because diam E_i >= 1.9 theta delta_I. 
* Step 1: V-log|z-x_{i_1}| is harmonic in B(x_{i_1},2.5 delta), >= 0 after normalisation, Harnack at relative radius 0.4: -V_0 <= C_a. z_0 lies in G (distance to every unvisited x_i >= 3.8 delta). (4.6) follows from log(1/theta) > 2C_a, also for I* = I_c, c in V (sigma has no leaf there).
* Step 2: probability log 2/log(1/(4 eps_0)) to reach |Xi_I| = 1 before |z-c_I| = R_I: depends on eps_0 only. OK for I_0 with C_1(p) absorbed in C.
* Step 3: table of the Harnack chains
  - (H1) h = a_{mu+1}-v >= 0 on G within |z| <= rho_{mu+1}; chain from dB(c_I,R_I/2), lambda(I) = mu+1, to |z| = rho_mu in {rho_{mu-1} < |z| < rho_{mu+1}} minus discs B(c_J,2s_J); for mu = M-1 (rho_M = infinity) from the layer M-1 in {|z| > rho_{M-2}}. One period of the geometry: constant depends on p, G, eps_0, I_out, not on mu, M.
  - iteration: with a' = a-1/c one gets a'_mu <= max(b_mu,(1-c)a'_{mu+1}+c b_{mu+1}); for increasing B >= b the function Psi(mu) = sum_j c(1-c)^j B(mu+1+j) satisfies Psi(mu) = cB(mu+1)+(1-c)Psi(mu+1) >= B(mu), so a_mu <= Psi(mu)+1/c by induction from mu = M. For B quadratic: Psi(mu) <= const + C(2+mu-lambda)^2 since (2+m+1+j)^2 <= (2+m)^2(2+j)^2. This is (4.8); the same with B(mu) = y+Ups*+tau*+C(1+k*)(1+mu-lambda(I*))^2 gives (4.9). Correct.
* Step 4: (H2) from dB(c_*,R/2) to |z| = rho_lambda (one period); then only the monotonicity of circular means of the subharmonic h (no loss for the k* layers between); (H3) along |z| = rho_{lambda(I*)-1} and to dB(c_{I*},R/2) (one or two periods). So c does not depend on k*. h(z_b) <= C(1+k*) and >= ck*^2-C(1+k*). Correct. This is the decisive trick and it is sound: h >= 0 holds on all of G within |z| <= rho_mu, and the circles used avoid all discs.
* Step 5: (H4) at most k_1+5 periods, or down to |z| = rho_{lambda-3} and then the disc |z| < rho_{lambda-2}, where v is harmonic by (4.1). Constant c(k_1). The mean over |z-x_i| = R/2 of the superharmonic v^{(i)} is <= its value at x_i; log s_I+log(2/R_I) = log(8 eps_0). Correct. For I* far inside: Upsilon >= |k*|-C beats |tau*-tau_*| <= C_a+|k*|/4.
* Step 6: (H5) Harnack and gradient bound in one disc; absolute constants; X^{-(k_1-k_0)} beats (3+k_1)^2. (4.10): theta cancels (log(1/theta) appears on both sides), so g > 2C_a suffices. Correct for I* = I_0 (last claim of (3.5)), for trees, for I_c with c in V, for other layers.
Result: no error found; the argument is static (it uses only that z_0 is a maximum point and which leaves are visited), so the order of the first visits and the choice of x_0 play no role.

### Section 5 (Lemma 9, Proposition 10)

* Lemma 9: the main sites satisfy |arg c| > alpha, trees deviate by <= |c|/(70p); strip of width alpha, length <= M log X + C, exponent pi/alpha = pi sqrt(p)/2 per unit length, log X <= P_0/p. Uniformity in M of the start: replace the inner part by {|z| <= 1}. ONE INACCURACY: an outer disc with |c_I| = 2 reaches into |z| < 2, so the sector has to be taken in r_{-1}/2 < |z| < 1.95 (all outer discs lie in |z| >= 1.99); in Section 7 |c_I| >= 2.4 anyway. COSMETIC.
* Numerical test (`corridor_measure.py`, equilibrium charges of the discs, P_0 = 16): log(1/omega) of the centre grows per layer by 0.966 (p = 64), 0.804 (p = 128), 0.634 (p = 256); claimed upper bound pi log X/alpha = 2.80, 2.09, 1.52. With a second disc at every site (tree with G = 1): 1.018, 0.832. The descent per layer is a fixed number, so the ratio (depth)/(log N) does grow like sqrt(p)/P_0.
* Proposition 10: n = N+pM-1 (N first visits, pM-1 others): the same n for all Leja sequences of K (needed in Section 7). -log|w_n'(x_k)|-const = (F+log|z-x_k|)(x_k), beta_{I_0} >= g+1 > 0, tau_{I_0}-tau_* >= -C_a-M/4, log(1/delta_{I_0}) <= (3/8)M+C, y <= -2(M-1)+C. Sum: >= (11/8)M-C >= M. Correct.

### Independent simulations of the greedy process

(1) `greedy_layers_fast.cpp`: exact Leja process on a small copy of K (leaves computed from Q = h_I, three candidate points per leaf, near field exact, far field by Taylor polynomials with rigorous bounds). Compared with a brute-force version for p = 16, M = 4 (same final depths). Balance of the first nodes (main term of Lemma 7): spread 0.003-0.2. Number of interchanged second visits against the order of Proposition 8 (descent 0.8, for P_0 = 32 descent 1.2):
p = 16, M = 5, P_0 = 16, min D = 20 (N about 60000), 4 starting points (random, centre, two sites of the layer 0): 0 of 80; the same with min D = 80 (N = 230384): 0, and all layers <= lambda+1 are empty at every second visit; with a passive cluster next to every site (N = 405972, two starts, one of them in a passive cluster of the layer 1): 0; quasi-Leja choices with tau = 0.9, 0.7, 0.5 that prefer a wrong second visit, and random ones with tau = 0.8: 0; P_0 = 32, tau = 0.7: 0.
p = 16, M = 6: 2 of 96. p = 32, M = 5: 2 of 160 (P_0 = 16), 4 of 160 (P_0 = 32, N = 617669). p = 64, M = 5 (N = 393211): 6 of 320.
All deviations are of one kind: the last sites of a layer to be served are those next to the corridor (site numbers 0-2 and p-1, p-2, p-3), and one or two sites of the next layer come before them, while leaves two and three layers farther out are still free. No cluster was visited twice too early near x_0, in the centre, in a passive cluster, or three times. This is the slope of v near the corridor; here log(min D) is only 3, so Steps 5, 6 do not apply.
(2) `cluster_level.cpp`: the same process on the level of clusters with L = log min D_I as a free parameter (it reproduces (1) for L = 3: free leaves by layer at the first second visit 0 0 2 52 218 770 against 0 0 2 53 218 784). p = 64, M = 8, P_0 = 16, descent 1: number of deviations 36, 18, 0, 0 for L = 50, 100, 200, 400; oscillation of v (potential of the unvisited leaves) on the layers <= 1 at the first second visit 63.8, 42.6, 14.1, 0. This is what Steps 5 and 6 say: L -> infinity first empties k_1 layers, then the oscillation decays like X^{-k_1}. So the hypothesis D_I >= M^4 with M >= M_0(p) is really needed, and it is available, because M is chosen last.

(3) `cluster_level.cpp`, more layers than exhausted ones: p = 16, M = 11, P_0 = 16, descent 1, random O(1)-errors 0.2; L = 5, 15, 30, 60, 120: oscillation of v on the layers <= 1 at the first second visit 27.2, 13.1, 11.2, 7.4, 3.3; deviations 18, 10, 6, 2, 0 of 176. With a passive cluster next to every site (p = 64, M = 8, L = 250, errors 0.3): 0 deviations of 512. In all runs the final level of the centre minus the level of the process is descent*M+O(1) (12.7 for M = 8, 14.5 for M = 10).

Static check of Lemma 5(a), (b) (`lemma5_static.py`; p = 16 ... 128, P_0 = 2000, 5000, M = 6, random and extreme states, G = 1): the identity for c in Lambda_lambda minus S holds to 1e-14; Upsilon >= (g-2)k is attained up to 0.003 (so the use of Lemma 4 is sharp but correct); Upsilon >= g/2-1+|k| holds for all other main clusters if g = 7.1, 8.0 and fails for g = 3.6, as it must (the text needs g >= 4 and has g >= 10).

### Sections 6 and 7

* Lemma 11: list of the successive distances from a point z: arc E_i (up to 0.9 theta delta), leaves of the cluster (step <= 7 delta), tree (factor <= 11 per digit, first step <= (8/7)s/eps_0 after 1.8 s), neighbours in the layer (from d(c)/80 to 6 pi d(c)), walk along the layer (step ratio <= 6 pi, because consecutive g differ by a factor <= 3), farthest site of the next layers (X <= 2). None of the quotients depends on p, G, M, also for sites next to the corridor (d(c) ~ p^{-3/2} r there). Correct: kappa_a = kappa_a(eps_0,theta).
* Lemma 13: (2.1), (2.0) for I_out checked (own tree <= 2 eps_0, other trees 2^{G'}8^{-G'}C(Z,p)); (i) distance <= 4 rho; (ii) scaling factor 1/rho in the derivative, M last; (iii) r >= eta: loss 16 rho <= eta kappa' r; r <= eta: list of Lemma 11, passage from the inner part (diameter about 2) to the trees at 2.5 <= |q| <= 2.6, then along the arc through 0; for q near 0 on the component of 0 the direction away from 0; the hole |z| < 2.5 is seen from the other q at a distance >= 2 eta/rho - 3, so it is harmless. kappa is absolute for r <= eta. Correct.
* Construction: K^{(j)}, n_j -> eta_{j+1} -> p, G, I_out, M -> K^{(j+1)}, n_{j+1}: no circle. (7.1) by compactness: the starting points are arbitrary and converge along a subsequence; max over K~_nu converges (Hausdorff convergence, polynomials of bounded degree with bounded roots); limit is an initial piece of a Leja sequence of K^{(j)}; (ii) holds for EVERY Leja sequence of K^{(j)} with the same n_j; strictness from ||w|| > 0. Correct. dist(K,K^{(j)}) <= (4/3) eta_{j+1}.
* Uniform perfectness of the limit: constants min(kappa_a,(1-eta)kappa) accumulate to a convergent product. Correct.
* Lambda_n >= |L_k(x_n)| >= ||w_n||/(diam K |w_n'(x_k)|). Correct.

### Order of the constants (complete list of the dependencies)

1. eps_0: (3.1) third claim (eps_0 <= 1/1300), sum 2k2^k|a_k| <= omega/2, eps_1 = C_a eps_0 log(1/eps_0) small in (3.4) [this C_a is free of eps_0]. Depends on nothing.
2. theta = theta(eps_0): log(1/theta) > C_a(4.4)+C_a(4.5). Both constants come from Lemma 7 (all theta-terms there are <= C_a theta <= C_a) and one Harnack inequality; free of theta, g, p, G, M, I_out.
3. g = g(eps_0,theta): g >= 10 and g/2 > C_a in (4.10). Used in (4.10) only [and g >= 4 in Lemma 5(a)].
4. P_0 = 2(24 e^g)^{1/c_3}, c_3 absolute (Lemma 2). Free of p.
5. p = p(P_0,A): even, p >= 8P_0, alpha = 2/sqrt(p) small (b >= 3/4), sqrt(p) >= max(8, 4A) C_a P_0.
6. G = G(p,g,eps_0): Lemma 5(a) (G >= C(p)+g/2), (3.5) (C(p)8^{-G} <= 1/8 per layer), Lemma 7 (C(p)4^{-G} <= 1/4).
7. I_out = I_out(K',eta,p,eps_0) with its own depth G'(Z,p) from (2.0). It enters no C_a, because (2.0), (2.1), s_I <= 1/(100p) bound its influence by absolute constants.
8. C, c, Harnack constants of one period (and of the two ends): functions of eps_0, theta, g, p, G, I_out.
9. k_0 from Step 4: c k^2-C(1+k) <= C(1+k). 10. k_1 from Step 6: C(k_0)(3+k_1)^2 X^{-(k_1-k_0)} <= 1.
11. M >= M_0: 4 log M > C(k_1)/c(k_1) (Step 5); C M^2 << M^4 (Section 3); N <= e^{M/4}; (11/8)M-C >= M (Section 5); in Section 7 also M > 2 log(1/rho)+24A log M.
Nothing in 1-10 uses M, nothing in 1-6 uses I_out. NO CIRCLE. (The text writes k_0(p,G), M_1(p,G,k_1); both depend on I_out as well. COSMETIC.)

### Attempts to produce an early or misplaced second visit, and the inequality that excludes each of them

| scenario | excluded by |
|---|---|
| near x_0 at the very beginning, or in any cluster that still has free leaves | locally (4.2) and (4.5): v-l* <= C_a < log(1/theta)-C_a <= v(z_0)-l*(z_0), unless v >= l* somewhere on dB(c_I,R_I/2); globally Step 5 with I_1 = I*: one free leaf forces mean v <= l*-4 log M+C on the same circle |
| far outside (k* large), where the free leaves make v high | Step 4: h = max v - v is >= c k*^2 near I_* (level y) and, by monotone circular means, near I*; but h <= C(1+k*) there by (4.9) |
| far inside | Upsilon >= g/2-1+abs(k*), abs(tau*-tau_*) <= C_a+abs(k*)/4, (4.10) |
| central cluster | beta_{I_0} contains g+C_1(p), last claim of (3.5) |
| tree cluster next to a site c, before or after the second node at c | beta_I is a maximum over ALL states, so Upsilon_I >= g+abs(k) in each state |
| third node at a site c in V | (1.2) and the reserve log(abs(c)/3s) >= G log 8, Lemma 7(b) |
| site of the layer lambda+1 opposite to the last free site of the layer lambda (the worst set S in the numerical attack) | (1.1): the product is b^{p-1}(X-1)/d_c >= P_0/2 there |
| wrong order caused by the slope of v near the corridor (this does happen in small models, see the runs with small log D) | Steps 5, 6: k_1 empty layers, oscillation <= 1 |
| maxima not unique, y_c or x_i' at an end of the leaf | all inequalities hold for every maximum point and every choice in the leaves |

### The points that decide the validity, own derivations

**(D1) Gain of a layer (Lemma 4).** Let S be a proper subset, R its complement, u, v the two factors of P. For c in R: P'(c) = u(c)v'(c), and d_c|P'(c)| = b^{p-1} for all c (balanced nodes). Let a = min_R d_c|v'(c)| = d_{c_1}|v'(c_1)|. Then max_R|u| >= |u(c_1)| = b^{p-1}/a. On the other side the lower bound for v outside the circle has to be proportional to the same a: Lemma 1 gives |v| >= a/12 off the discs B(c,d_c/4), so U = log(12|v|/a) is a positive harmonic function in |z| > 1+1/(4p), and on the ray through the nearest node U((1+t)c) >= log(12 tp) because |(1+t)c-c'| >= |c-c'|. Harnack transports a fixed part c_3 of it to every other direction (chain of bounded length after the passage to the scale max(t,D)). So |v(X omega)| >= (a/12)(p(X-1))^{c_3}, the number a cancels in the product, and max_R|u|*|v(X omega)| >= P_0^{c_3}/24. S enters only through a. This is why the bound is uniform in S and p. The gap costs the factor b^{p-1} >= 1/2, and only this needs p alpha^2 <= 4. The numerical attack suggests about P_0 e^{-1/2} for the true minimum (not proved, not needed).

**(D2) No second visit far outside, with constants free of M and k\* (Steps 3, 4).** Write v = y_t+sum over free leaves of log 1/|z-x_i|: superharmonic, harmonic off the free leaves. Let k = lambda(I\*)-lambda >= 1, mu = lambda(I\*)+1 (or M), H = max of v on G within |z| <= rho_mu, h = H-v >= 0 there.
(i) Upper bound for H: v can exceed the level l\* of a cluster only through its values farther out, and one period costs a fixed fraction c of the excess: a_m <= max(b_m,(1-c)a_{m+1}+c b_{m+1}+1). Unrolling: H <= 1/c+sum_j c(1-c)^j b_{mu+1+j}. Since b grows at most like y+Ups\*+tau\*+C(1+k)(1+j)^2 beyond the layer of I\*, H <= y+Ups\*+tau\*+C'(1+k).
(ii) If z_0 in I\* is a second visit, then v(z_b) >= y+Ups\*+tau\*-C(1+k) at a point z_b next to I\*, so h(z_b) <= C''(1+k), and H-y >= Ups\*-C(1+k)-... >= c_1k^2-C(1+k).
(iii) The cluster I_\* of the layer lambda with Upsilon = 0 keeps v <= y+tau_\*+C near it on a part of dB(c_\*,R/2) of positive harmonic measure, visited or not ((4.2), (4.3)), so h >= c(H-y-tau_\*-C)-1 there and, one period further, on the whole circle |z| = rho_lambda. h is subharmonic in |z| < rho_mu; its circular means increase; so the mean over |z| = rho_{lambda(I\*)-1} is as large, and one more Harnack chain of one period gives h(z_b) >= c'(c_1k^2-C(1+k)). With (ii): k <= k_0(p,G,I_out).
The number of layers between lambda and lambda(I\*) enters nowhere. I checked that the circles |z| = rho_m have a distance >= c(p) r_m from all discs B(c_I,2s_I), and that h >= 0 is used only on G within |z| <= rho_mu.

**(D3) Exhaustion and flatness (Steps 5, 6).** For a free leaf x_i in I_1, lambda(I_1) <= lambda+k_1, maximality of |w_t(z_0)| says v^{(i)}(x_i) <= l\*(x_i)+log(s/D)+C_a. So the mean of v over |z-x_i| = R/2 is <= y+tau_\*+C(k_1)+log(8 eps_0)-log D, D >= M^4. But v(z_b) >= y+tau_\*-C(k_0), and 0 <= h = H-v with H <= y+tau_\*+C(3+k_1)^2 connects both points by a Harnack chain of length C(k_1): 4 log M <= C'(k_1), false for M >= M_1. After that v is harmonic in |z| < rho_{lambda+k_1}, h there is between 0 and C(3+k_1)^2, so v varies by <= C(k_0)(3+k_1)^2X^{-(k_1-k_0)} <= 1 on |z| <= rho_{lambda+k_0}, and the choice of the next node is governed by the static numbers Upsilon_I+tau_I alone: Upsilon = 0 for I_\*, >= g/2-1+abs(k) for every cluster that is not planned. The simulation (3) shows exactly this: the flat zone grows like sqrt(2 log D/P_0).

**(D4) Uniform perfectness with an absolute constant (Lemma 11).** The smallest scale ratios are 0.9 theta/7 (arc to next leaf), 1.8 eps_0/(8/7) (cluster to tree), 1/11 (digits), 1/(80*6 pi) (tree to next site), about 1/31 (steps in the layer: next step <= 6 pi times the preceding one, which is <= pi/2 times the distance reached), 1/X >= 1/2 (layers). p, G, M do not occur. The corridor and the exponentially large numbers D_I are invisible for this condition, which is the reason why the exponent of n can be unbounded while kappa is fixed.

### Consistency with the verified results on the sheet (attempt to refute the theorem from outside)

1. ||w_t||_K <= cap(K)^t exp(C log^2 t) with C depending only on the Hoelder data of the Green function (sheet, item on norms). For K with absolute uniform perfectness the levels beta_I run up to about P_0M^2/2, while log N is at most about pi P_0M/(2 sqrt p); a naive count gives a deviation of order (p/P_0) log^2 N and a contradiction for p -> infinity. It does not arise: log(||w_t||/cap^t) is the mean of Y-y_t over the equilibrium measure, and in a cluster that still has free leaves and takes part in the competition this mean is at most log D_I+O(1) (the free leaves produce the missing potential; heuristic, in agreement with the simulations). Only the k_1 emptied layers and the inner layers deviate, and their harmonic measure is small. The simulations show the numbers of free leaves growing like the harmonic measure (factor 3.4 per layer for p = 16). Consistent.
2. Lambda_n <= exp(C log^4 n) with absolute C forces M <= C(P_0M/sqrt p+log M)^4, so Proposition 10 cannot hold for log^4 M << M << p^{2/3}. It is claimed only for M >= M_0(p), and the proof needs k_1 >= p/P_0 layers and log M >= C(k_1), so M_0(p) is far beyond this range. Consistent.
3. Polynomial growth for uniformly disconnected sets: the sets K_1 have a disconnectedness constant that tends to 0 for p -> infinity (p trees with gaps 1/p along an arc) and also for M -> infinity (D_I leaves on a circle). Consistent. Polynomial growth for finite unions of disjoint C^{1,alpha} arcs holds for each K^{(j)}, with constants depending on K^{(j)}; the limit set is not of this kind.
4. "All but eps N^2 pairs (k,n) have ||L_{k,n}|| <= N^{C/eps}": the bad nodes lie in the inner layers, whose share of all nodes is exponentially small in the depth. Consistent.
5. A tempting shorter argument is wrong, which I note because it would "prove too much" (exp(c log^2 n) or even more): at the end of the first visits v cannot be high on all outer layers, because v is superharmonic and v(0) = y. The corridor makes it possible: there v is very negative, with exponentially many free leaves outside. So the slope of v near the corridor is a real effect, and Steps 3 to 6 are needed.

### List of issues (none is fatal, none changes a statement; complete text of each fix)

1. **Lemma 4, hypothesis p >= P_0 missing.** COSMETIC. For X > 2 the proof passes to X = 2 and gets p^{c_3} in place of P_0^{c_3}. Fix: replace "Let p alpha^2 <= 4" by "Let p >= P_0 and p alpha^2 <= 4", and add in the proof: "For X >= 2 we use |v_S(X omega)| >= |v_S(2 omega)| >= (a/12)p^{c_3} >= (a/12)P_0^{c_3}." In the application p is chosen after P_0 and P_0/p <= 1/8.
2. **Definition of P_0.** COSMETIC. Section 2 says P_0 := P_0(g), the proof of Lemma 5(b) needs (1.1) for |q| >= r(1+P_0/(2p)). Fix: "P_0 := 2P_0^*(g), P_0^*(g) the constant of Lemma 4."
3. **Lemma 5(b), partial layers.** COSMETIC. Add: "For a nonempty T, T a subset of Lambda_mu, and |q| >= r_mu(1+P_0/(2p)) we have e^{-C} <= prod_{c in T}|1-q/c| <= e^{C(1+i)}, i = lambda(I)-mu: the upper bound is trivial; for T = Lambda_mu it is (1.1) with S empty; otherwise (1.1) with S := Lambda_mu minus T gives prod_T >= e^g/max|prod_{c in S}(1-./c)| >= e^g 2^{-p}. Hence two states with the same lambda have M_q-values that differ by at most C(1+k^+)." With this line the displayed formula for M_q(lambda',S')-M_q(lambda,S) is needed only for lambda' > lambda, where it is correct (for lambda' = lambda and S not contained in S' it is not literally true).
4. **Lemma 9, sector.** COSMETIC. An outer disc with |c_I| = 2 meets {|z| < 2}. Fix: take the sector {|arg z| < alpha/2, r_{-1}/2 < |z| < 1.95}; the outer discs lie in |z| >= 1.99, and the motion enters at |z| = 1.9, |arg z| < alpha/4. For the uniformity in M of "probability >= c" say: "even before it hits {|z| <= 1} or an outer disc".
5. **Dependence of k_0, k_1, M_0, M_1.** COSMETIC. They depend on p, G and on I_out (and on eps_0, theta, g).
6. **Lemma 13, "eta sufficiently small".** COSMETIC, but should be written out: (a) the part of K' in B(0,10 eta) is one arc through 0, all other parts of K' have a distance >= 10 eta from 0; (b) every z in K' is joined inside K' with the circle |z'-z| = 5 eta by an arc of nearly constant direction, near 0 in both directions; (c) 4 rho <= eta (automatic). Then the hole |z| < 2.5 rho can lie on the chosen arc from q only if |q| > 2 eta/rho in the scaled picture, where it produces a quotient of successive distances <= 1+7/(2 eta/rho-3.5) <= 2. Without (a) a point q of another component close to the hole could have an unbounded quotient.
   Also state the choice of M: "(3/4)M >= log(1/rho)+6A log M and N >= A".
7. Step 3: say that c <= 1 and that a_mu < infinity (v is bounded above on G because v -> -infinity at infinity). COSMETIC.

### What I did not check

The background claims in brackets in Section 0 (real line, `constructor_A2_sparse.md`, exp(C log^4 n)); Totik's theorem (only the abstract); no attempt to improve or to compute constants; the simulations are models (small log D, moderate margins), they confirm the mechanism and are not part of the proof; I did not check the uniform perfectness numerically; I did not read the other audit.

### (1) Does this answer the question of the sheet?

The question of the sheet has three parts. (a) Subexponential growth of Lambda_n for tau-quasi Leja sequences of regular K in the plane: true, by Totik (J. Approx. Theory 2023) for all compact sets of positive capacity. (b) Polynomial growth for uniformly perfect K in the plane, in particular a bound Lambda_n <= Cn[diam K e^{nG(delta)}/delta]^C: FALSE by Theorem 12. For the set K of Theorem 12, G(delta) = O(delta^beta), so such a bound would give a power of n; and Leja sequences are tau-quasi Leja for every tau <= 1, so (b) fails for every tau. The failure is as strong as possible in the quantifiers: every starting point, every choice of the maxima. (c) A substitute for the Key Lemma: in this generality there is none with a power bound. Indeed for a Leja sequence |L_{k,n}(x_n)| <= I_1(x_k,...,x_n), and the nodes x_i, i < n, are separated by a power of 1/n (Bernstein-Walsh and Cauchy give |x_i-x_j| >= delta e^{-nG(delta)}, also in the plane); so a bound I_1 <= C(D/Delta)^C for the segments of Leja sequences of K, with C = C(K), would imply polynomial growth. Hence the Key Lemma fails also for the configurations produced by Leja sequences, which the sheet lists as open for tau = 1.
So Theorem 12 together with Totik's theorem answers the question as it is formulated on the sheet (first part yes, second part no). In the source the text is a remark that the extension to the complex setting is unclear and that a substitute for the Key Lemma is not known; it is not a conjecture. The answer should be described in this way.
Still open: the largest possible growth for uniformly perfect sets (between "faster than every power along a subsequence", without a rate, and exp(C log^4 n)); connected K, quasicircles, Lipschitz graphs, curves with cusps (the construction uses gaps between the leaves in an essential way: log(1/theta) > 2C_a); a geometric condition that is necessary and sufficient for polynomial growth; whether polynomial growth can hold for SOME tau-quasi Leja sequence of this K.

### (2) Prior results (short search, 30 December 2026)

Searched for lower bounds, counterexamples and planar results on Leja points and Lebesgue constants. Found: Andrievskii-Nazarov 2022 (real line, definitions agree with those of the text: x_0 arbitrary, uniformly perfect with annuli gamma r <= |x-zeta| <= r), Taylor-Totik 2010, Andrievskii 2016/17, Totik 2023 (upper bounds without rate), Pouchol, arXiv:2607.01836 (lower bound limsup Lambda_n sqrt(W_n/n) >= 1/sqrt 2, real upper bounds; it calls the planar case open), Pritsker 2013, recent papers on greedy energy sequences (April 2026). No example with growth faster than a power of n, for any compact set of positive capacity, was found. The result seems to be new; the credit for the question belongs to Andrievskii and Nazarov, for the notion of uniform perfectness and the Hoelder continuity of g to Beardon-Pommerenke and Carleson-Totik.

Finished 30 December 2026, 09:51 PST.
