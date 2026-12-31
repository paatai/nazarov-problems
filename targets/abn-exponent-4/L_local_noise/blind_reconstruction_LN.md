Curated by Paata Ivanisvili

# N131, LOCAL NOISE (line E): blind reconstruction of Statements 1 and 2

Input: `EX/blind_inputs/n131_LOCAL_NOISE.md` (md5 e78f975a1b125dddb3e119294a1689f5); also read, as allowed: `n131_BOUND_audit_version/blind_statements_BOUND.md` and `BOUND_FINAL_D.md`. No other text on the subject was opened, except my own report `n131_E2_blind_reconstruction.md`.
Started 2026-12-30 14:07 PST. Finished 2026-12-30 14:20 PST. Status: complete, both statements proved at level 1; no level 2 request.

## 0. Verdict table

| statement | verdict | level | remarks |
|---|---|---|---|
| Statement 1 | PROVED | 1 | constant as stated; one balance equation with the gap of the clusters that are relevant at the point (sections 4, 5) |
| Statement 2 | PROVED | 1 | constant as stated; the same balance below the level cg, one balance per level above cg (sections 4, 6) |

No counterexample was found before the proof (section 1). Main lemma: Lemma C and (4.4). Allowed source used: Lemma 8 and the idea of the level scheme of BOUND_FINAL_D.md.

## 1. Attempts to refute (folder EX/n131_LN_blind_code)

If S is an interval of length 1, then A_eta(Sigma,S) = u_Sigma(eta). So Statement 1 or 2 is false as soon as u_Sigma > beta somewhere on K_2 u...u K_P, or max u_Sigma > (h-M)/2+beta. Tests with clusters = intervals (Chebyshev solver for u_Sigma):
* `refute1.py`: 2 to 5 intervals of length 1 with gaps 1/r, the gaps filled by the middle-interval (Cantor) construction with ratio sigma_j/d_j = r up to 65 clusters, r = .3, 1, 3, 10. The ratio (max of u_Sigma over K_2..K_P)/beta increases slowly with the depth, with decreasing increments; at the largest depth it is <= .81, .61, .39, .19. Filling a gap completely in the limit is no contradiction: the set that remains is a Cantor set of positive capacity.
* `refute2.py`: 6000 random configurations (up to 40 clusters, 1 <= h/M <= 30, .01 <= r <= 10, small clusters also outside): largest ratios .987 (Statement 1) and .992 (Statement 2, best g and q), both reached for r -> 0, where beta -> M/2 is trivially sharp.
* `lemmaE.py`: Lemma E of section 3.5 for S with 1 to 3 intervals (300 random cases): the inequality holds, with equality for one interval (up to the quadrature error 2e-4).
No counterexample was found. (Only S = an interval was tested numerically; general S is covered by the proof alone.)

## 2. Notation and reduction to limit functions

Notation: z = x+iy; P_y = Poisson kernel (and convolution with it); Lam = |d/dx|; X = Cauchy process, E_x, tau_G = exit time from the interior of G, so for a finite union G u_G(x) = E_x tau_G on R, and on C (F1) u_G <= |G|/2; (F2) u_{G'} = u_G+E_z u_{G'}(X_{tau_G}) for G in G'; (F3) if v is subharmonic in C, v <= C+pi sigma|y|, v <= phi on R\G, then v <= E_z phi(X_{tau_G})+pi sigma u_G; (F4) u_{G+[-a,a]} -> u_G uniformly, a -> 0; u_G(z) = |y|+P_{|y|}u_G(x). "(P_y-1)f >= cy weakly on J" means: int chi(P_yf-f)dx >= cy int chi - o(y) for 0 <= chi in C_c^infinity(J). [l_i,r_i] = hull K_i, Delta = h-M >= 0.

**2.1 Limit functions.** *Data (D):* S a finite union, t_k -> infinity, F_k in PW_{t_kSigma}, int_{R\S}|F_k|^2 <= 1, ||F_k||_2 <= e^{C_1t_k}. For a set A of clusters let F_{k,A} be the part of F_k with frequencies in the t_kK_i, i in A. After passing to a subsequence (1/t_k)log|F_{k,A}| converges for every A in L^1_loc(C) to a subharmonic function v_A, or locally uniformly to -infinity (then v_A = -infinity), and limsup sup_K (1/t_k)log|F_{k,A}| <= sup_K v_A for compact K; also limsup (1/t_k)log|F_{k,A}(x_k)| <= v_A(x_0) if x_k -> x_0 (Hoermander, Notions of Convexity, Thms 3.2.12, 3.2.13). Write V = v_{all}, v_i = v_{{i}}.

**Theorem L (limit form; beta from Statement 1 or from Statement 2).** *For all data (D): v_i <= pi beta|S| on R for i >= 2, and V <= pi(h-M)u_S+pi beta|S| on S.*
Theorem L is proved in sections 3 to 6. It implies both assertions of the Statements:

**2.2 The admissible pair.** Suppose that (h-M,beta) is not an admissible pair: there are S, eps > 0, t_k >= 1, F_k in PW_{t_kSigma}, x_k in S with int_{R\S}|F_k|^2 = 1 (it is not 0, by Nazarov's inequality) and |F_k(x_k)|^2 >= k exp(2 pi t_k((h-M)u_S(x_k)+beta|S|+eps)). Nazarov's inequality gives ||F_k||_2^2 <= Ce^{Ct_k}, and |F_k(x_k)|^2 <= t_k|Sigma| ||F_k||_2^2; so t_k -> infinity, and we have data (D). For a subsequence x_k -> x_0 in S; u_S is continuous. By 2.1 V(x_0) >= pi((h-M)u_S(x_0)+beta|S|+eps), against Theorem L.

**2.3 The universal bound.** Suppose that beta is not a universal bound: there are S, i >= 2, eps in (0,1), t_k >= 1, eta_k in K_i, f_k in L^2(S) with int_{R\t_kSigma}|f_k^|^2 = 1 and |f_k^(t_keta_k)|^2 >= k exp(2 pi t_k(beta|S|+eps)). Nazarov's inequality (dual form: delta(S,tSigma) is symmetric in the two sets, because an operator and its adjoint have the same norm) gives ||f_k||_2^2 <= Ce^{Ct_k}; as before t_k -> infinity. Put b = pi(beta|S|+eps).
(a) g_k(zeta) = f_k^(t_k zeta) is entire, p_k = (1/t_k)log|g_k| is subharmonic, <= C+C|Im zeta|, p_k(eta_k) >= b. For a subsequence eta_k -> eta_0 in K_i and p_k -> p in L^1_loc(C), p(eta_0) >= b. The convergence also holds in L^1([-R,R]) for all R [the Riesz measures converge weakly, and zeta' -> log|.-zeta'| is continuous into L^1([-R,R]) and into L^1 of discs]. As int_{R\Sigma}|g_k|^2 = 1/t_k and log^+ u <= u^2/2, we get p <= 0 a.e. on R\Sigma.
(b) For every delta_0 > 0 the set N = {xi in R: |xi-eta_0| < delta_0, p(xi) > b-pi eps/4} has positive measure: otherwise p <= b-pi eps/4 a.e. on J = (eta_0-delta_0,eta_0+delta_0); the harmonic measure of a disc D about eta_0 minus J is absolutely continuous on J, so limsup p(z) <= b-pi eps/4 for z -> eta_0, z in D\J, and by the mean value property p(eta_0) <= b-pi eps/4, a contradiction. For small delta_0 N is in K_i up to a null set, by (a). By the L^1 convergence p_k > b-pi eps/2 on a subset of N of measure >= |N|/2 for large k. So int_{t_kK_i}|f_k^|^2 = t_k int_{K_i}|g_k|^2 >= c e^{2t_k(b-pi eps/2)}, c > 0.
(c) Let F_k^ = f_k^1_{t_kSigma}. Then ||F_k-f_k||_2 <= 1, so int_{R\S}|F_k|^2 <= 1, ||F_k||_2 <= ||f_k||_2, and we have data (D) (C_1 >= the constants above). ||F_{k,{i}}||_2^2 >= c e^{2t_k(b-pi eps/2)}.
(d) *There is L with int_{|x|>L}|F_{k,{i}}|^2 <= 4 for large k.* Let d_0 > 0 be the smallest distance of two hulls and N_k = [At_k]+1. Let Q_k^ be the convolution of the indicator function of t_k(hull K_i+[-d_0/2,d_0/2]) with N_k normalised indicator functions of intervals of length d_0t_k/N_k centred at 0. Then 0 <= Q_k^ <= 1, Q_k^ = 1 on t_k hull K_i and = 0 on the other t_kK_j, so F_{k,{i}} = F_k*Q_k; and |Q_k(u)| <= (pi|u|)^{-1}(C A/(d_0|u|))^{N_k}. Choose A, then L with S in [-L/2,L/2] such that int_{|u|>L/2}|Q_k| <= e^{-2C_1t_k}. Then (F_k1_S)*Q_k has L^2-norm <= 1 on |x| > L, and (F_k1_{R\S})*Q_k has L^2-norm <= 1.
So sup_{[-L,L]}|F_{k,{i}}|^2 >= (c e^{2t_k(b-pi eps/2)}-4)/(2L), hence sup_{[-L,L]}v_i >= b-pi eps/2 > pi beta|S|, against Theorem L.

## 3. Tools

**3.1 Relations.** (a) V <= 0 on R\S. *Proof.* Let D(x_0,2a) cap R be in R\S, |z-x_0| < a/2, 0 < y < a/2; the harmonic measure of the upper half of D(x_0,a) at z is <= dx/(pi y) on the diameter and <= C y/a in total on the arc. By Jensen's inequality and int_{R\S}|F_k|^2 <= 1, log|F_k(z)| <= 1/2+log^+(1/(pi y))+C t_ky/a. Divide by t_k: V(z) <= C'y for a.e. such z, so for all; the same for y < 0; the mean value property gives V(x_0) <= 0.
(b) If A is the disjoint union of A' and A'', then on C

    max(v_{A'},v_A) = max(v_{A''},v_A),     v_A <= max(v_{A'},v_{A''}).                                (3.1)

*Proof.* F_{k,A} = F_{k,A'}+F_{k,A''}. At almost every z the limits exist and the largest of the three values is attained at least twice. So (3.1) holds a.e.; both sides are subharmonic or -infinity, so it holds everywhere.

**3.2 Regularisation.** For rho > 0 let v^rho(z) = max_{|s|<=rho}v(z+s), s real, S_rho = S+[-rho,rho]. *If v is subharmonic (not -infinity), v^rho is continuous and subharmonic.* [Usc and subharmonic: supremum over a compact set of shifts; > -infinity, because a segment is not polar. Lower semicontinuity at z_0: let v^rho(z_0) = v(p), p in z_0+[-rho,rho]. For z near z_0 the segment E = z+[-rho,rho] contains p+z-z_0 and leaves D(p,rho/2); so the harmonic measure of dD(p,rho/2) in D(p,rho/2)\E at p tends to 0 (Beurling), and v(p) <= max_E v+o(1).] The relations (3.1) and V <= 0 (now on R\S_rho) stay true, and sup bounds as well.
*From now on rho > 0 is fixed, v_A, V stand for the regularised functions and S for S_rho; functions that are -infinity are omitted from all maxima.* At the end rho -> 0; this is harmless, because beta|S_rho| -> beta|S|, u_{S_rho} -> u_S (F4).

**3.3 Type.** Let v be continuous and subharmonic, v <= C-2 pi l y for y >= 0 and v <= C+2 pi r|y| for y <= 0. (For v_A: l = min_{i in A} l_i, r = max_{i in A} r_i, by Fourier inversion.) Then for x real, y > 0

    v(x+iy) <= P_yv(x)-2 pi l y,   v(x-iy) <= P_yv(x)+2 pi r y,   (P_y-1)v(x) >= -pi(r-l)y.          (3.2)

More generally: *if f is continuous on R, int|f|/(1+x^2) < infinity, a >= 0 and Q(z) = P_{|y|}f(x)+pi a|y| is subharmonic in C, then (P_y-1)f(x) >= -pi a y for all x, y > 0.*                                    (3.3)
*Proof.* The first two are Phragmen-Lindeloef in the half planes. (3.3): Q is harmonic off R, its Laplacian on R is 2(pi a-Lam f)dx >= 0, that is int f Lam chi <= pi a int chi for 0 <= chi in C_c^infinity, and by approximation for chi = P_y(x-.); so d/dy P_yf(x) = -int f Lam P_y(x-.) >= -pi a. Third inequality: v(z)+pi(l+r)y <= Q(z) := P_{|y|}v+pi(r-l)|y| with equality on R, so Q satisfies the mean value inequality at real points and is subharmonic. QED

**3.4 Balance lemma.** *Let psi >= 0 be continuous with compact support, P = {psi > 0}, (P_y-1)psi(x) >= -c_0y for x in P, 0 < y < 1. Let kappa be a bounded measurable function on P such that for almost every x_0 in P and every eta > 0 there is an open J containing x_0 with (P_y-1)psi >= (kappa(x_0)-eta)y weakly on J. Then int_P kappa dx <= 0.*
Proof. For 0 <= chi in C_c^infinity(P) let nu(chi) = -int psi Lam chi dx = lim_{y->0} y^{-1}int chi(P_y-1)psi dx >= -c_0 int chi. So nu+c_0dx is a positive distribution on P, and nu is a signed Radon measure with singular part >= 0 and a density nu_a. By hypothesis nu >= (kappa(x_0)-eta)dx on J, so nu_a >= kappa a.e. (differentiation of measures) and nu >= kappa dx on P. Take chi with 0 <= chi <= 1, |P\{chi = 1}| < eta. As int_R(P_y-1)psi dx = 0 and (P_y-1)psi = P_y psi >= 0 off P,

    0 >= int_P(P_y-1)psi dx >= int chi(P_y-1)psi dx - c_0 y eta.

Divide by y, y -> 0: int chi kappa dx <= nu(chi) <= c_0 eta. Let eta -> 0. QED

**3.5 The excess of K_1.** For x in R\S let X_S(x) = 1+(1/pi)int_S u_S(s)(x-s)^{-2}ds = d_y u_S(x+i0) > 1 and e(x) = (Delta/2)(X_S(x)-1) >= 0: continuous on R\S, O(x^{-2}) at infinity. Clearly

    P_y u_S(x) = (y/pi)int_S u_S(s)((x-s)^2+y^2)^{-1}ds <= y(X_S(x)-1),   so   pi Delta P_yu_S(x) <= 2 pi e(x)y   (x in R\S).      (3.4)

**Lemma E** (Lemma 8 of BOUND_FINAL_D.md; proof checked and repeated). *For s > 0:  int_{R\S} min{s,e(x)}dx <= ((s(s+Delta))^{1/2}-s)|S|.*                    (3.5)
Proof. Let Delta > 0. X_S = d_yu_S+i d_xu_S is holomorphic in the upper half plane, with boundary values X_S(x) > 1 on R\S and imaginary ones on S (u_S is symmetric and harmonic across S), X_S = O(|x-e|^{-1/2}) at the end points e of S, X_S = 1+O(|z|^{-2}) at infinity; Re X_S > 0. For c > 1 psi = Re arccos(X_S/c) is subharmonic: arccos is holomorphic in {Re > 0}\[1,infinity), its real part is in [0,pi/2] there and 0 on [1,infinity). Boundary values: pi/2 on S, arccos(min{1,X_S/c}) on R\S. psi(iy) = arccos(1/c)+O(y^{-2}) is at most the Poisson integral of the boundary values; subtract arccos(1/c), multiply by pi y and let y -> infinity:

    int_{R\S}[arccos(1/c)-arccos(min{1,X_S/c})]dx <= (pi/2-arccos(1/c))|S|.

Let c_1 = 1+2s/Delta and l(c) = (Delta/pi)c(c_1^2-c^2)^{-1/2}, 1 < c < c_1. The function j(x) = int_1^{c_1}l(c)[arccos(1/c)-arccos(min{1,x/c})]dc has j(1) = 0, is constant for x >= c_1, and j'(x) = int_x^{c_1}l(c)(c^2-x^2)^{-1/2}dc = (Delta/2pi)int_{x^2}^{c_1^2}((c_1^2-v)(v-x^2))^{-1/2}dv = Delta/2 for 1 < x < c_1; so j(x) = min{s,(Delta/2)(x-1)}, and int l(c)arccos(1/c)dc = j(c_1) = s. Finally (pi/2)int l dc = (Delta/2)(c_1^2-1)^{1/2} = (s(s+Delta))^{1/2}. Integrate the inequality with the weight l(c). QED

## 4. The level scheme with the local gap

**4.1 Relevant clusters.** Let w = max_{i>=2}v_i on R. (3.1) with A' = {1} and V <= 0 off S give

    v_1 <= max(0,w)   on R\int S.                                                                      (4.1)

T := {x in R\S: w(x) > 0}. For x in T let I(x) = {i in {1..P}: v_i(x) = w(x)} (the relevant clusters), and

    delta(x) = min{dist(K_i,K_j)-e(x)1_{1 in {i,j}} : i, j in I(x), i not j}.

(Lemma C below: I(x) has at least two elements. delta is measurable: I(x) takes finitely many values, each on a Borel set.)

**4.2 Levels.** Let 0 = tau_0 < ... < tau_L = M be a partition that contains all sigma_i, i >= 2, and let eps > 0. W_0 = 0; for k = 1,...,L define recursively

    alpha_k = W_{k-1}+(k-1)eps,   Omega_k = {x in R\S: w(x) > alpha_k(x)}  (open; Omega_1 = T),
    T_k = a finite union of closed intervals with {x in R\int S: w >= alpha_k+eps} in T_k in {x in R: w > alpha_k+eps/2},
    G_k = S u T_k,   W_k = W_{k-1}+pi(tau_k-tau_{k-1})u_{G_k},   and alpha_{L+1} = W_L+L eps.

T_k exists, because the first set is closed and, by 4.5 (which uses only k = 1 and no T_k), bounded. W_{k-1} is a function on C, W_{k-1}(z) = pi tau_{k-1}|y|+P_{|y|}W_{k-1}(x). Obviously alpha_{k+1} >= alpha_k+eps. Facts, for 1 <= j < k <= L+1 (in (b), (d) k <= L; Omega_{L+1} is not needed):
(a) w <= alpha_j+eps <= alpha_{j+1} on R\int G_j. (b) G_k is contained in G_j (on T_k\int S w > alpha_k >= alpha_j+eps). (c) Omega_k is an open subset of T_{k-1} for 2 <= k <= L; so it lies in int G_{k-1}. (d) |G_k| <= |S|+|Omega_k|, because T_k\S is in Omega_k.
(e) *Growth: if i >= 2 and sigma_i = tau_j, then v_i <= alpha_{j+1} on R.* Proof. v_i <= w <= W_{j-1}+j eps on R\int G_j by (a). (F3) for v_i(z)+2 pi c_i y (c_i = centre of hull K_i), G_j, and (F2) (G_j in G_m for m < j) give on R
v_i <= E_xW_{j-1}(X_{tau_{G_j}})+j eps+pi tau_j u_{G_j} = W_{j-1}-pi tau_{j-1}u_{G_j}+j eps+pi tau_ju_{G_j} = W_j+j eps.
(f) *If x in Omega_k, i in I(x), i >= 2, then sigma_i >= tau_k.* Otherwise sigma_i = tau_j with j < k (sigma_i > 0 is a partition point), and v_i(x) <= alpha_{j+1}(x) <= alpha_k(x) < w(x).

**4.3 The functions psi_k.** psi_k = (w-alpha_k)^+ on R\int S, and psi_k(x) = E_xpsi_k(X_{tau_S})+pi(M-tau_{k-1})u_S(x) for x in int S, 1 <= k <= L. psi_k is continuous and bounded, and {psi_k > 0} = int S u Omega_k up to end points of S.

(A) *(v_i-alpha_k)^+ <= psi_k for i >= 2 and (v_1-alpha_k)^+ <= psi_k+pi Delta u_S on R; (P_y-1)psi_k >= -pi(M-tau_{k-1})y on R.*
Proof. For i = 1,...,P let q_i(z) = (v_i(z)+2 pi c_iy-W_{k-1}(z)-(k-1)eps)^+; q_i = (v_i-alpha_k)^+ on R. W_{k-1} is harmonic in D_{G_{k-1}} = C\(R\int G_{k-1}) (G_{k-1} is the smallest of the sets), and on R\int G_{k-1} q_i = 0 by (4.1) and (a). So q_i >= 0 is continuous and subharmonic in C (for k = 1 this is clear). q_i <= C+pi(sigma_i-tau_{k-1})^+|y|, because W_{k-1}(z) >= pi tau_{k-1}|y|. On R\int S q_i <= psi_k, for i = 1 by (4.1). (F3) with G = S:

    q_i(z) <= E_zpsi_k(X_{tau_S})+pi(sigma_i-tau_{k-1})^+u_S(z).                                       (4.2)

On S this is the first claim (sigma_i <= M for i >= 2, sigma_1 = M+Delta). Let Q(z) = P_{|y|}psi_k(x)+pi(M-tau_{k-1})|y|. In both half planes Q and E_zpsi_k(X_{tau_S})+pi(M-tau_{k-1})u_S(z) are harmonic with the same boundary values psi_k and a bounded difference; so they are equal, and Q is harmonic in D_S. Let x in R\int S. If psi_k(x) = 0, then Q(x) = 0 <= Q. If psi_k(x) > 0, take i >= 2 with v_i(x) = w(x); then Q(x) = q_i(x) is at most the mean of q_i, hence by (4.2) at most the mean of Q, over small circles about x. So Q is subharmonic in C, and (3.3) gives the second claim. QED

**4.4 Lemma C (cancellation).** *Let x_0 in Omega_k and eta > 0. Then I(x_0) has at least two elements, and there is an open J containing x_0 with*

    (P_y-1)psi_k >= pi(tau_{k-1}+delta(x_0)-eta)y   weakly on J.                                      (4.3)

Proof. Let K^1 < ... < K^P be the clusters ordered by position, L_l = v_{{K^1..K^l}}, R_l = v_{{K^{l+1}..K^P}}, 1 <= l <= P-1. w(x_0) > alpha_k(x_0) >= 0 >= V(x_0).
*Step 1.* Let x in Omega_k and v_{K^m}(x) = w(x). K^m is the difference of the first m and the first m-1 clusters; by (3.1) w(x) <= max(L_m(x),L_{m-1}(x)) (L_0 = -infinity, L_P = V <= 0 are not possible here). So L_l(x) >= w(x) for some l in {1..P-1}; by (3.1) (A = all clusters) and V(x) < w(x) R_l(x) = L_l(x). By (3.1) and (4.1) L_l, R_l <= max_i v_i = w at x. So L_l(x) = R_l(x) = w(x), and there are relevant clusters on both sides of the l-th cut.
*Step 2.* Let N be the set of all l with L_l(x_0) = w(x_0). By continuity and Step 1 there are a disc U about x_0 and J = U cap R in Omega_k such that L_l = R_l > V on U for l in N, and w = max_{l in N}L_l on J.
*Step 3.* Fix l in N. Let I_- and I_+ be the sets of the i in I(x_0) with K_i to the left and to the right of the l-th cut (not empty). Let e_0 = e(x_0)+eta/8 (e <= e_0 on J), A_+ = min_{i in I_+}(l_i-e_01_{i=1}), A_- = max_{i in I_-}(r_i+e_01_{i=1}), zeta = (A_++A_-)/2. Then A_+-A_- >= delta(x_0)-eta/8, since l_i-r_j = dist(K_i,K_j) for i in I_+, j in I_-. The function

    h_l(z) = L_l(z)+2 pi zeta y-W_{k-1}(z)-(k-1)eps = R_l(z)+2 pi zeta y-W_{k-1}(z)-(k-1)eps

is subharmonic and continuous on U (W_{k-1} is harmonic there by (c)), and h_l = L_l-alpha_k on J.
*Step 4. If U is small, then h_l(z) <= P_{|y|}psi_k(x)-pi(tau_{k-1}+delta(x_0)-eta/4)|y| on U.* For y = 0 this is clear. Let y > 0. By (3.1), (3.2) R_l(z) <= max v_i(z) <= max(P_yv_i(x)-2 pi l_iy), i to the right of the cut; and W_{k-1}(z) = pi tau_{k-1}y+P_yW_{k-1}(x). So h_l(z) is at most the maximum over these i of

    P_y(v_i-alpha_k)(x)-2 pi(l_i-zeta)y-pi tau_{k-1}y.

For i in I_+ (A) and (3.4) give P_y(v_i-alpha_k)(x) <= P_ypsi_k(x)+2 pi e_01_{i=1}y, so the term is <= P_ypsi_k(x)-2 pi(A_+-zeta)y-pi tau_{k-1}y, and 2(A_+-zeta) = A_+-A_-. If i is not relevant, v_i(x_0) < w(x_0); for z -> x_0 the term tends to (v_i-alpha_k)(x_0) < psi_k(x_0) = lim P_ypsi_k(x), so it is smaller than the claimed bound if U is small. For y < 0 the same holds with L_l, v_i(z) <= P_{|y|}v_i(x)+2 pi r_i|y|, I_-, and 2(zeta-A_-) = A_+-A_-.
*Step 5.* H = max_{l in N}h_l is continuous and subharmonic on U, H = w-alpha_k = psi_k on J (Step 2), and H satisfies the bound of Step 4. Let 0 <= chi in C_c^infinity(J), m(y) = int chi(x)H(x+iy)dx. As H is subharmonic, m'' >= -int|chi''||H| >= -C near 0, so m(y)+m(-y) >= 2m(0)-Cy^2. Hence int chi P_ypsi_k dx-pi(tau_{k-1}+delta(x_0)-eta/4)y int chi >= int chi psi_k dx-Cy^2/2. This is (4.3). QED

**4.5 T is bounded.** Let d_0 > 0 be the smallest distance of two hulls and R_0 such that e(x) <= d_0/4 for dist(x,S) >= R_0; so delta(x) >= 3d_0/4 for such x in T. Let b_0 be smooth, 0 <= b_0 <= 1, b_0(0) = 0, b_0 = 1 for |x| >= 1; |(P_y-1)b_0| <= c_1y. Let C_2 >= sup psi_1, D >= 4C_2c_1/(pi d_0), dist(x_1,S) > R_0+D, b(x) = C_2b_0((x-x_1)/D); so |(P_y-1)b| <= pi d_0y/4. psi = (psi_1-b)^+ vanishes for |x-x_1| >= D, and P = {psi > 0} is in T cap {dist(x,S) > R_0}. As psi >= psi_1-b with equality on P, (P_y-1)psi >= -pi(M+d_0)y on P by (A), and by Lemma C (k = 1) (P_y-1)psi >= pi(d_0/2-eta)y weakly near every point of P. The balance lemma with kappa = pi d_0/2 gives |P| = 0. So P is empty, psi_1(x_1) <= b(x_1) = 0, x_1 is not in T. QED

**4.6 Balance at level k.** psi_k has compact support. The balance lemma with kappa = -pi(M-tau_{k-1}) on int S and kappa = pi max{-(M-tau_{k-1}), tau_{k-1}+delta(x)} on Omega_k (allowed by (A) and Lemma C) gives for k = 1,...,L

    int_{Omega_k} max{-(M-tau_{k-1}), tau_{k-1}+delta(x)}dx <= (M-tau_{k-1})|S|.                       (4.4)

**4.7 End of the scheme.** *v_i <= alpha_{L+1} on R for i >= 2, V <= alpha_{L+1}+pi(h-M)u_S on S, and*

    alpha_{L+1} <= (pi/2) sum_{k=1}^L (tau_k-tau_{k-1})(|S|+|Omega_k|) + L eps.                         (4.5)
Proof. If i >= 2, then sigma_i = tau_j with 1 <= j <= L, and v_i <= alpha_{j+1} <= alpha_{L+1} by (e). So w <= alpha_{L+1} on R, and v_1 <= alpha_{L+1} on R\int S by (4.1). By (F3) with G = S and (F2) (S is in all G_k), on S: v_1 <= E_xW_L(X_{tau_S})+L eps+pi h u_S = W_L-pi M u_S+L eps+pi h u_S = alpha_{L+1}+pi(h-M)u_S. V <= max_i v_i by (3.1). (4.5) is (F1) and (d). QED

So **Theorem L is proved as soon as for every eta' > 0 there is a partition such that for all eps > 0**

    sum_{k=1}^L (tau_k-tau_{k-1})(|S|+|Omega_k|) <= 2 beta|S|+eta'.                                    (4.6)

(Let eps -> 0, eta' -> 0, then rho -> 0.) For x in T let s(x) = min{sigma_i : i in I(x), i >= 2} <= M; this is a partition point. By (f) x in Omega_k implies s(x) >= tau_k.

## 5. Proof of Statement 1

Let r = max_{j>=2}sigma_j/d_j. *One balance suffices, (4.4) with k = 1.* If i < j are in I(x), then j >= 2 and dist(K_i,K_j) >= d_j >= sigma_j/r >= s(x)/r. So delta(x) >= s(x)/r-e(x) on T, and (4.4) gives

    int_T max{-M, s/r-e}dx <= M|S|.

Now s/r-max{-M,s/r-e} = min{M+s/r,e} <= min{s_0,e} with s_0 := M(1+1/r). With Lemma E

    int_T (s/r)dx <= M|S|+int_{R\S}min{s_0,e}dx <= (M-s_0+(s_0(s_0+Delta))^{1/2})|S|.

r s_0 = M(1+r) and r(s_0+Delta) = M+rh. Therefore

    M|S|+int_T s dx <= [M+rM-M(1+r)+(M(1+r)(M+rh))^{1/2}]|S| = (M(1+r)(M+rh))^{1/2}|S| = 2 beta|S|.   (5.1)

Finally sum_k(tau_k-tau_{k-1})1_{Omega_k}(x) <= sum_{tau_k<=s(x)}(tau_k-tau_{k-1}) = s(x) on T, so the left side of (4.6) is <= M|S|+int_T s dx <= 2 beta|S| for every partition. This is (4.6). QED   **Statement 1: PROVED.**

## 6. Proof of Statement 2

Let E_0 = ((g+M)(g+h))^{1/2}. The partition is assumed to contain cg (cg <= M). If c = 0, then sigma_j <= 0 is impossible for j > q, so q = P, and part (i) is empty.

**(i) Levels with tau_k <= cg (c > 0).** Let s_c(x) = min{s(x),cg} on T. *delta >= s_c/c-e on T:* let i < j be in I(x), so j >= 2. If j <= q, dist(K_i,K_j) >= d_j >= g >= s_c(x)/c. If j > q, dist(K_i,K_j) >= d_j >= sigma_j/c >= s(x)/c >= s_c(x)/c. So (4.4) with k = 1 gives int_T max{-M,s_c/c-e}dx <= M|S|, and as in section 5, with s_c/c <= g and Lemma E for s = M+g (s+Delta = g+h),

    int_T (s_c/c)dx <= M|S|+int_{R\S}min{M+g,e}dx <= (M-(M+g)+E_0)|S| = (E_0-g)|S|.

By (f) sum_{tau_k<=cg}(tau_k-tau_{k-1})1_{Omega_k}(x) <= s_c(x) on T. Hence

    sum_{tau_k<=cg}(tau_k-tau_{k-1})(|S|+|Omega_k|) <= cg|S|+c(E_0-g)|S| = c E_0|S|.                   (6.1)

**(ii) Levels with a := tau_{k-1} >= cg.** Let x in Omega_k. For i in I(x), i >= 2, (f) gives sigma_i >= tau_k > cg, so i <= q, because sigma_j <= cg for j > q. So for i < j in I(x) we have 2 <= j <= q and dist(K_i,K_j) >= d_j >= g; that is delta(x) >= g-e(x). (4.4) gives int_{Omega_k}max{-(M-a),a+g-e}dx <= (M-a)|S|. As a+g-max{-(M-a),a+g-e} = min{M+g,e}, Lemma E gives

    (g+a)|Omega_k| <= (M-a)|S|+int_{R\S}min{M+g,e}dx <= (M-a-(M+g)+E_0)|S| = (E_0-(g+a))|S|,

that is

    |S|+|Omega_k| <= E_0|S|/(g+tau_{k-1})   if tau_{k-1} >= cg.                                       (6.2)

**(iii) Sum.** By (6.1), (6.2) the left side of (4.6) is at most E_0|S|[c+sum_{tau_{k-1}>=cg}(tau_k-tau_{k-1})/(g+tau_{k-1})]. For fine partitions the sum is as close as we want to int_{cg}^M dtau/(g+tau) = log((g+M)/(g+cg)) = log(1+M/g)-log(1+c). So (4.6) holds with

    2 beta = E_0[log(1+M/g)+c-log(1+c)].   QED   **Statement 2: PROVED.**

## 7. Remarks

1. *What is new compared with BOUND_FINAL_D.md.* There |Z(tau)| is estimated for each level separately with the smallest gap g(tau) of that level; for sigma_j ~ d_j at all scales this gives a sum over the scales. Here the first balance is used once, with the gap of the clusters that are relevant at x; it bounds int_0^{tau}|Z| dtau directly.
2. *Used from outside:* Nazarov's inequality (only for the reduction in section 2), (F1)-(F4), Beurling's estimate, compactness of subharmonic functions. Lemma E is Lemma 8 of BOUND_FINAL_D.md (proof repeated); the idea of the levels is from there and from my report on file E2. Statements 1 and 2 of BOUND are not used as black boxes. No computer is used in the proof.
3. *Order of the parameters:* S, Sigma, the sequence (D); rho; the partition; eps; then W_k, T_k recursively. Limits: eps -> 0, partition refined, rho -> 0.
4. *Degenerate cases:* v_i = -infinity (omitted from maxima; if w = -infinity, all Omega_k are empty and 4.7 holds); h = M (Delta = 0, e = 0); r or c large (no restriction is used except cg <= M).
5. *Consistency:* for P = 2 Statement 1 follows from Theorem 1(a) of BOUND and log(1+y) <= y; Statement 2 with c = 0 is the bound (1/2)E_0 log(1+M/g), i.e. Theorem 1 of BOUND with tau_* = M and g(tau) >= g.
