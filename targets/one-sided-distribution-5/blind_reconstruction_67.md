Curated by Paata Ivanisvili

# N130, sixth and seventh text: blind reconstruction (Lemma 1, Theorems S, T, Corollary U; Theorems V, W)

Sources used: EX/blind_inputs/n130_6.md (md5 125b6d6ca70ecd81b5b79e216cdd617e), EX/blind_inputs/n130_7.md (md5 3ca7c3dfb27212fc8a6f4f82b422face) and my own reports [BR1] = EX/n130_5_blind_reconstruction.md, [BR2] = EX/n130_5b_blind_reconstruction.md,
[BR3] = EX/n130_C3_blind_reconstruction.md. Black boxes: those named in the two statement files. No forbidden file was opened (the third text EX/n130_C3_audit_version.md, which was allowed, was not needed). Started 14:09, finished 14:40 Pacific time, 30 December 2026.

## Verdict table

| Statement | Verdict | Level |
|---|---|---|
| Lemma 1 | **PROVED** (section 1; exactly the stated constants, also the form with Z of the seventh text) | 1 |
| Theorem S | **PROVED** (sections 2-4; from black box (1) = Theorem J; level M/12, better than M/20) | 1 |
| Theorem T | **PROVED** (section 5; from S and black box (2)) | 1 |
| Corollary U | **PROVED** (section 5; from T) | 1 |
| Theorem V | **PROVED** (sections 6-8; from Lemma 1 and my own earlier reports; level 0.42M, better than M/40) | 1 |
| Theorem W | **PROVED** (section 9; from V and black box (T1)) | 1 |

No hint was asked or received.

## Plan

* Lemma 1: outer function in a half-plane; harmonic measure of a set of measure mu at height tau is <= mu/(pi tau); tau = 10 mu/pi gives the constant 20.
* Theorem S: make all clusters thin, then use black box (1) (Theorem J). The part of f near x of size D with frequencies below -YD lives in thin clusters: for fixed offset u the sequence nu -> (this part)(u-nu) is almost a polynomial of low degree, and it can be extrapolated from nu of size AD,
  where the clusters are A times thinner. Lemma 1 then shows that the outer parts of a cluster of small measure have no negative frequencies at all, so they can be removed. The few clusters of large measure are replaced by interpolation from their neighbours. The same on the frequency side.
* Theorem V: the same idea for the averaged energy density of [BR1]; after thinning it is a polynomial of low degree in each variable, and the Liouville argument of [BR1] applies.

(Details below.)

## 0. Attempts to refute

* *Trivial cases.* If ||f 1_{(-inf,-r_0)}|| + ||f^ 1_{(-inf,-r_0)}|| is not small, Theorem S is trivial with F = 0, E_0 = Sigma_0 empty (F = 0 has every level). So a counterexample would need small tails; the statement is consistent there. (I use this remark in the proof, too.)
* *Gaussian combs* sum_nu e^{-pi e^2 nu^2} g((x-nu)/e): they satisfy 1. and 2. of LB with sigma of order 1, at all scales up to d = M^{1/2}/e. At this last scale ALL clusters have measure of order M/d; so 3. fails, but only there. This shows where 3. must enter: at the largest scale at which f lives.
  I tried to violate the intermediate claim "the part of f near x = -d with frequencies below -Yd lives in thin clusters" with these examples; it holds for them, and it is proved below in general.
* *Clusters of small measure but with large difference sets* (V): the hypothesis on Q-Q cannot simply be replaced by one on |Q| in the energy method, because the spectrum of the averaged energy is made of differences. For S this is no problem, because the lattice structure allows to work with f itself.
No counterexample was found; all six statements are true (proofs below).

## 1. Lemma 1

**Lemma 1 (general form, contains the forms of both texts).** Let |G| = mu < inf, g in L^2(G), F(y) = int_G g(u)e^{2 pi i u y}du, B = ||F||, Y, Z real, Y+Z >= 0, ||F||_{L^2(Y,inf)} <= eps <= B. Then ||F||_{L^2(-Z,inf)} <= 3 e^{20(Y+Z)mu} B^{1/10} eps^{9/10}.
Proof. We may assume B, mu > 0 and eps > 0 (eps = 0: let eps -> 0). F_1 := F1_{(-inf,Y)}, F_2 := F-F_1, ||F_2|| <= eps. The Fourier transform of F is g (0 outside G); so F_1^ = -F_2^ on R\G and ||F_1^ 1_{R\G}|| <= eps, ||F_1^|| <= B.
For Im zeta > 0 let Phi(zeta) := int_{-inf}^Y F(y)e^{-2 pi i(y-Y)zeta}dy. As |e^{-2 pi i(y-Y)zeta}| = e^{2 pi(y-Y)Im zeta} <= 1, Phi is in H^2 of the upper half-plane, with boundary values e^{2 pi i Y xi}F_1^(xi).
Let om(zeta) be the harmonic measure of R\G and q analytic with log|q| = -log(B/eps) om. Then |1/q| <= B/eps, Phi/q is in H^2, and its boundary norm is <= (B^2+(B/eps)^2 eps^2)^{1/2} = 2^{1/2}B. On Im zeta = tau the Poisson kernel is <= 1/(pi tau), so om >= 1-mu/(pi tau).
Take tau := 10 mu/pi: |q| <= (eps/B)^{9/10} on this line. Hence, by Plancherel,
  e^{-2 pi(Y+Z)tau}||F||_{L^2(-Z,Y)} <= (int_{-inf}^Y |F|^2 e^{4 pi(y-Y)tau}dy)^{1/2} = ||Phi(.+i tau)|| <= 2^{1/2} B (eps/B)^{9/10},   and 2 pi tau = 20 mu.
Add ||F||_{L^2(Y,inf)} <= eps <= B^{1/10}eps^{9/10}; 2^{1/2}+1 < 3. QED  (Lemma 1 of the sixth text: Z = 1.)

Used below for h in L^2 supported in a set of measure mu: F(y) = h^(-y). So: *if ||h^||_{L^2(-inf,-Y)} <= eps <= ||h||, then ||h^||_{L^2(-inf,Z)} <= 3e^{20(Y+Z)mu}||h||^{1/10}eps^{9/10}.*   (1.1)

## 2. Tools for Theorem S

n := 4 ceil(M) (so 4M <= n <= 4.1M for M large). k := the kernel of [BR1, 7.1] for this n: k(x) = c_n(sin(pi x/2n)/(pi x/2n))^{2n}; k >= 0, int k = 1, k^ = 0 outside [-1/2,1/2], and
  int_{|x|>=r} k <= 12 pi^{-2n}(2n/r)^{2n-1} <= e^{-9M}(2n/r)^{2n-1}  for r >= 2n (M large).      k_L(x) := L k(Lx), L > 0.
**(K)** For a set J in R let J_L := 1_J * k_L. Then 0 <= J_L <= 1; J_L >= 1-e^{-9M} at points whose distance to R\J is >= 2n/L; J_L <= e^{-9M} at points whose distance to J is >= 2n/L.
 (K1) *Exact locality:* the values of J_L(D)g on a set Y depend only on the values of g on Y+[-L/2,L/2] (J a half-line: J_L is a bounded pointwise limit of functions whose inverse Fourier transforms are in L^2 and live on [-L/2,L/2]).
 (K2) If J is bounded and g in L^2, then the spectrum of the product J_L g lies in (spectrum of g)+[-L/2,L/2].

**Lemma 2 (interpolation across few integers).** Let d >= 1, sigma_1 >= 1, beta := (sigma_1+10)M/d <= 1/2, V a finite set of integers with 2 beta #V <= 1/2. There is a linear map I_V: l^2(Z) -> l^2(V), (I_Va)(nu) = sum_{nu'} m(nu,nu')a(nu'), with m(nu,nu') = 0 if nu' in V or |nu'-nu| > d/2, with norm <= 2, such that
  ||1_Va - I_Va|| <= 2e^{-9M}||a||   for all a in l^2(Z) with spectrum in |v| <= sigma_1M/d   (that is, a(nu) = int_{|v|<=sigma_1M/d} e^{-2 pi i nu v}A(v)dv, A in L^2).
Proof. P := projection of l^2(Z) onto the sequences with spectrum in |v| <= beta; its kernel sin(2 pi beta(nu-nu'))/(pi(nu-nu')) is <= 2beta in modulus. So ||1_VP1_V|| <= 2beta #V <= 1/2 (Hilbert-Schmidt norm). Put W := (1-1_VP1_V)^{-1} on l^2(V), MM := W 1_VP(1-1_V), NN := W 1_V(1-P); norms <= 2.
Since 1_V-1_VP1_V-1_VP(1-1_V) = 1_V(1-P), we get 1_V-MM = NN; and NN b = 0 if Pb = b. Let q := k^: q(0) = 1, q = 0 outside [-1/2,1/2], q(s) = int k(w)e^{2 pi i sw}dw (k is even). Define m(nu,nu') := MM(nu,nu')q((nu'-nu)/d). With (e_wa)(nu) := e^{2 pi i nu w}a(nu),
  I_Va = int k(w) e_{-w/d}MM(e_{w/d}a)dw,   1_Va-I_Va = int k(w) e_{-w/d}NN(e_{w/d}a)dw.
The first formula gives ||I_V|| <= 2. In the second one the integrand is 0 for |w| <= 10M, because e_{w/d}a has its spectrum in |v| <= beta; and int_{|w|>10M}k <= e^{-9M} (10M >= 2n). QED

**Lemma 3 (extrapolation from integers).** Let N >= 1, A >= 1, Ad >= 8N^2, p a polynomial of degree <= N. Then sum_{nu in [d,2d)}|p(nu)|^2 <= 32N^2 6^{2N} sum_{nu' in [Ad,2Ad]}|p(nu')|^2 (sums over integers; d >= 1 an integer).
Proof. J = [Ad,2Ad], mu_p := max_J|p| = |p(s_*)|. Markov: |p'| <= 2N^2mu_p/(Ad) on J. So |p| >= mu_p/2 on a subinterval of J of length >= Ad/(4N^2) (>= 2), which contains at least Ad/(8N^2) integers: the sum over J is >= Ad mu_p^2/(32N^2).
Chebyshev: |p| <= T_N(3)mu_p <= 6^Nmu_p on [0,2Ad]. So the left side is <= d 6^{2N}mu_p^2. QED

(Lemma 1 and Lemma 2 were also tested numerically with small parameters: no violation; the error in Lemma 2 was between 1e-6 (M = 1) and rounding level (M = 3), the norm of I_V about 0.5.)

## 3. Thinning of the clusters

**Proposition 3.1.** Let sigma >= 1, 0 < delta' <= 1/10. There are c in (0,1), C' >= 8, M_0, depending only on sigma, delta', such that the following holds. Let M >= M_0, M/2 <= m <= M, r_0 >= M^3, E, Sigma in (-X,0), log_2 X <= 2e^{M/200}, |x|dist(x,Z) <= sigma M for x in E or Sigma,
|x| >= r_0, and for every d = 2^i >= r_0 let at most cd/M integers nu in [d,2d) be *bad*, i.e. |E cap C_nu| > cM/d. Let f have the level m with (E,Sigma), and let rho be the power of 2 in [C'r_0,2C'r_0). Then there are f' and E' in (-X-2,0) with
 (a) ||f'-f|| <= 7||f1_{(-inf,-r_0)}||;   (b) ||f'1_{R_-\E'}|| <= e^{-0.75m}, ||f'^1_{R_-\Sigma}|| <= e^{-0.75m};
 (c) E'\E lies in the bad cells C_nu with nu >= rho; and E' cap C_nu in {|x+nu| <= 2delta'M/d} for nu in [d,2d), d = 2^i >= rho.
(Nothing about the measure of Sigma cap C_nu is assumed.)

**Constants, in this order:** theta := 1/1000, N := floor(theta M); A := 5sigma/delta'; Y := max(100/delta', 2 pi e A sigma e^{4/theta}/theta); Y_2 := 2Y+17/delta'; z := 1/(2*10^5 sigma); sigma_1 := sigma/z; c := min(10^{-4}/(Y_2+1), 1/(14(sigma_1+10))); C' := 8/z; M_0 last.
d always denotes a power of 2, d >= rho/2 (so d >= 4M^3/z); K_d := delta'M/d. In the cell C_nu we write x = u-nu, |u| <= 1/2. For t in E cup Sigma, t in C_nu, |t| >= r_0: |t+nu| = dist(t,Z) <= sigma M/|t|, which is tiny. f_err := f1_{R_-\E}, ||f_err|| <= e^{-m}.

**Step 1 (frequencies below -Yd live in thin clusters).** a_d := (-inf,-(3/2)Yd]_L with L := 4n/(Yd), in the notation (K): a_d >= 1-e^{-9M} on (-inf,-2Yd], a_d <= e^{-9M} on [-Yd,inf), and a_d(D) has the locality radius L/2 = 2n/(Yd) <= 0.082K_d.
**Claim (A).** int_{T_d}|a_d(D)f|^2 <= e^{0.005M-2m}, where T_d := union over nu in [d,2d) of {x in C_nu: |x+nu| > K_d/2}.
Proof. *(i) Far cells.* Let nu' in [Ad,2Ad], x in C_{nu'}, |x+nu'| > K_d/2. Then a_d(D)f(x) = a_d(D)f_err(x). Otherwise there is t in E with |t-x| <= L/2 (points t >= 0 are too far away); |t| >= Ad-1, so |x+nu'| = dist(x,Z) <= 1.1sigma M/(Ad)+L/2 <= 0.22K_d+0.082K_d < K_d/2.
*(ii) Band-limitation in nu.* f_*^ := a_df^1_{Sigma cap (-inf,-Yd]}; ||a_d(D)f-f_*|| <= e^{-m}+e^{-9M} <= 2e^{-m}. If xi in Sigma, xi <= -Yd (Yd >= r_0), then xi = -n'+v with n' an integer, |v| <= b := sigma M/(Yd). Put for |u| < 1/2, s real
  W(u,s) := int_{-b}^b e^{-2 pi i sv}[sum_{n'} f_*^(-n'+v)e^{2 pi i u(v-n')}]dv   (finite sum, Sigma is bounded).
Since e^{2 pi i nu n'} = 1, W(u,nu) = f_*(u-nu) for all integers nu and a.e. u; and int_{|u|<1/2} int_R |W|^2 ds du = ||f_*||^2 <= 1 (Plancherel in s; orthogonality of e^{-2 pi i un'} in u).
*(iii) Extrapolation.* Fix u, h := W(u,.), p := Taylor polynomial of h of degree N at s = Ad. On [0,2Ad]: |h-p| <= (2 pi bAd)^{N+1}/(N+1)! (2b)^{1/2}||h|| <= (2 pi e A sigma/(theta Y))^{N+1}(2b)^{1/2}||h|| <= e^{-4M}(2b)^{1/2}||h||, by the choice of Y. As bAd = A sigma M/Y <= M, the sum of |h-p|^2 over the integers of [0,2Ad] is
<= 6Me^{-8M}||h||^2. With Lemma 3 (32N^2 6^{2N} <= e^{0.0037M}):  sum_{nu in [d,2d)}|h(nu)|^2 <= e^{0.004M} sum_{nu' in [Ad,2Ad]}|h(nu')|^2 + e^{-7M}||h||^2.
Integrate over K_d/2 < |u| < 1/2 and use (i), (ii): int_{T_d}|f_*|^2 <= e^{0.004M}(||f_err||+2e^{-m})^2+e^{-7M} <= 10e^{0.004M-2m}. Since ||a_d(D)f-f_*|| <= 2e^{-m}, (A) follows. QED

**Step 2 (good cells: the outer part of a cluster has no negative frequencies).** For nu in [d,2d) let phi_nu := (J_nu)_{L'}, J_nu := {x: (3/4)K_d < |x+nu| < 1/4}, L' := 8n/K_d. By (K): 0 <= phi_nu <= 1;
phi_nu >= 1-e^{-9M} for K_d <= |x+nu| <= 1/8; phi_nu <= e^{-9M} for |x+nu| <= K_d/2; sum_nu phi_nu(x)1_{x not in C_nu} <= e^{-9M} (use the factor (2n/r)^{2n-1} of the tail of k); so sum_nu phi_nu^2 <= 2. Multiplication by phi_nu shifts the spectrum by at most L'/2 = 4n/K_d <= 16.4d/delta' (K2).
Put h_nu := phi_nu f 1_{E cap C_nu}, eps_nu := ||h_nu^||_{L^2(-inf,-Y_2d)}.
**Claim (B).** sum_{nu in [d,2d)} eps_nu^2 <= e^{0.01M-2m}   (all nu, good or bad).
Proof. h_nu = phi_nu f - phi_nu f1_{R\C_nu} - phi_nu f1_{C_nu\E}, f = a_d(D)f+g_1+g_2, where g_1^ := (1-a_d)f^1_{(-inf,-2Yd]} (norm <= e^{-9M}) and g_2^ := (1-a_d)f^1_{(-2Yd,inf)}. The spectrum of phi_nu g_2 lies in [-2Yd-16.4d/delta',inf), so it does not meet (-inf,-Y_2d). Therefore
  eps_nu <= ||phi_nu a_d(D)f|| + ||phi_nu g_1|| + ||phi_nu f1_{R\C_nu}|| + ||f_err 1_{C_nu}||.
The sums over nu of the squares are <= e^{0.005M-2m}+2e^{-18M} (Claim (A), and phi_nu <= e^{-9M} on C_nu\T_d), 2e^{-18M}, e^{-18M}, e^{-2m}. QED
If nu is good, (1.1) with mu = |E cap C_nu| <= cM/d, Y -> Y_2d, Z -> d gives ||h_nu^||_{L^2(-inf,d)} <= 3e^{20(Y_2+1)cM}||h_nu||^{1/10}eps_nu^{9/10}, and 20(Y_2+1)c <= 0.002. By Hoelder's inequality and sum||h_nu||^2 <= 1:
  sum_{nu good} ||h_nu^||^2_{L^2(-inf,d)} <= 9e^{0.004M}(sum||h_nu||^2)^{1/10}(sum eps_nu^2)^{9/10} <= e^{0.014M-1.8m}.                    (3.1)
*Sum over the cells.* H_d := sum_{nu in [d,2d), good} h_nu. Let chi_d := (-inf,d/2]_{4n/d}: >= 1-e^{-9M} on (-inf,0], <= e^{-9M} on [d,inf), locality radius 2n/d <= 1/8. The functions chi_d(D)h_nu live on C_nu+[-1/8,1/8]; at most two of these sets overlap. So
  ||H_d^1_{R_-}||^2 <= 4||chi_d(D)H_d||^2 <= 8 sum_nu ||chi_d(D)h_nu||^2 <= 8 sum_nu(||h_nu^||^2_{L^2(-inf,d)}+e^{-18M}||h_nu||^2) <= e^{0.015M-1.8m}.
There are at most log_2X+2 <= e^{0.0055M} values of d with rho/2 <= d <= X+1 (for larger d the cells do not meet E). Put f_1 := f - sum_{d >= rho/2} H_d. Then
  ||(f_1-f)^1_{R_-}|| <= e^{-m_1},   m_1 := 0.9m-0.0135M  (>= 0.87m).                                   (3.2)
Moreover |f_1| <= |f|; f_1 = f outside E and in the cells which are bad or have nu < rho/2; and in a good cell |f_1| <= e^{-9M}|f| at the points of E with |x+nu| >= K_d.

**Step 3 (bad cells: replacement by interpolation).** Let d >= rho and let V be the set of the bad integers in [d/2,4d). By hypothesis (used for d/2, d, 2d) #V <= 3.5cd/M. Use Lemma 2 with this V and sigma_1: 2beta #V <= 7c(sigma_1+10) <= 1/2. For nu in V cap [d,2d) and u in R put
  h_nu(u) := f_1(u-nu) - sum_{nu'} m(nu,nu')f_1(u-nu'),   h'_nu := h_nu 1_{|u| <= kap},  kap := 2.1sigma M/d.
Only good nu' in [d/2,5d/2] occur. In all cells involved, E lies in |u| <= kap.
*(i) h'_nu has almost no frequencies below -2zd.* a'_d := (-inf,-(3/2)zd]_{4n/(zd)}: >= 1-e^{-9M} on (-inf,-2zd], <= e^{-9M} on [-zd,inf), locality radius 2n/(zd) <= 1/8. zd >= r_0, so the points of Sigma below -zd are -n'+v with |v| <= sigma M/(zd) = sigma_1M/d. Let f_{1*}^ := a'_d f_1^1_{Sigma cap (-inf,-zd]};
then ||a'_d(D)f_1-f_{1*}|| <= e^{-m}+e^{-m_1}+e^{-9M} <= 3e^{-m_1}. As in Step 1(ii), for a.e. u the sequence nu -> f_{1*}(u-nu) has its spectrum in |v| <= sigma_1M/d, and int_{|u|<1/2} sum_{nu in Z}|f_{1*}(u-nu)|^2du = ||f_{1*}||^2 <= 1. By Lemma 2 and ||I_V|| <= 2,
  (sum_nu int_{|u|<1/2}|a'_d(D)h_nu|^2du)^{1/2} <= 2e^{-9M}+3*3e^{-m_1}   (a'_d(D) commutes with translations; the sum is over nu in V cap [d,2d)).
On kap < |u| < 1/2, h_nu is formed with values of f_1 = f outside E only: (sum_nu||h_nu1_{kap<|u|<1/2}||^2)^{1/2} <= 3e^{-m}. a'_d(D)h'_nu lives on |u| <= kap+1/8 <= 1/4, and there it equals a'_d(D)h_nu-a'_d(D)(h_nu1_{kap<|u|<1/2}). So
  (sum_nu ||h'_nu^||^2_{L^2(-inf,-2zd)})^{1/2} <= 2(sum_nu||a'_d(D)h'_nu||^2)^{1/2} <= 26e^{-m_1}.
*(ii) Hence no negative frequencies.* h'_nu lives on a set of measure 2kap = 4.2sigma M/d. (1.1) with Y -> 2zd, Z -> zd has the factor exp(20*3zd*4.2sigma M/d) = exp(252z sigma M) <= e^{0.0013M}: this is why z is small. With (sum_nu||h'_nu||^2)^{1/2} <= 3 and Hoelder: sum_nu||h'_nu^||^2_{L^2(-inf,zd)} <= e^{0.003M-1.8m_1}.
Let H'_d(x) := sum_{nu in V cap [d,2d)}h'_nu(x+nu). As in Step 2, with the cut-off (-inf,zd/2]_{4n/(zd)}: ||H'_d^1_{R_-}|| <= e^{0.002M-0.9m_1}.
*(iii) End.* f' := f_1 - sum_{rho <= d <= X+1} H'_d.
*Frequency side:* ||f'^1_{R_-\Sigma}|| <= e^{-m}+e^{-m_1}+e^{0.0075M-0.9m_1} <= e^{0.008M-0.9m_1} <= e^{0.0202M-0.81m} <= e^{-0.75m}  (M <= 2m).
*Space side:* in a bad cell, nu in [d,2d), d >= rho: f'(u-nu) = sum_{nu'}m(nu,nu')f_1(u-nu') for |u| <= kap, and f' = f_1 = f outside E for kap < |u| < 1/2. The nu' are good and lie in some [d',2d') with d' >= d/2, so K_{d'} <= 2delta'M/d. Let E' cap C_nu := {|x+nu| <= 2delta'M/d} in these cells,
E' cap C_nu := E cap C_nu cap {|x+nu| <= K_d} in the good cells with nu in [d,2d), d >= rho/2, and E' := E elsewhere on R_-. By Step 2 and ||I_V|| <= 2 (each cell is used for at most three d): ||f'1_{R_-\E'}|| <= 10(e^{-9M}+e^{-m}) <= e^{-0.75m}.
*Norm:* ||sum H_d|| <= ||f1_{(-inf,-r_0)}||. For each d, sum_nu||h'_nu||^2 <= 9||f_1 1_{cells nu' in [d/2,5d/2]}||^2, so ||sum H'_d||^2 <= 27||f1_{(-inf,-r_0)}||^2. Together ||f'-f|| <= 7||f1_{(-inf,-r_0)}||. A bad cell meets E, so nu <= X+1/2 and E' in (-X-2,0). **Prop. 3.1 is proved.**

## 4. Theorem S (with the level M/12 instead of M/20)

Let delta be the constant of black box (1) (Theorem J); we may assume delta <= 1 (a smaller delta only strengthens the hypothesis there). delta' := delta/20; c = c(sigma), C' from Prop. 3.1 for this delta'; C(sigma) := max(8C',226). Let LB(M,r_0,sigma,c) hold; condition 3 of LB implies the condition on bad cells
of Prop. 3.1 for E and for Sigma. Put t := ||f1_{(-inf,-r_0)}||+||f^1_{(-inf,-r_0)}||. If t > 1/7, take F = 0, E_0 = Sigma_0 = empty, R = r_0: ||9F-f|| <= 1 <= 7t. **Let t <= 1/7.**
*First application of Prop. 3.1:* to f, (E,Sigma), m = M. It gives f_2, E_2 with ||f_2-f|| <= 7t, so ||f_2|| <= 2, and errors e^{-0.75M} outside E_2 resp. Sigma.
*Second application:* to g := conj(f_2^)/2 (so g^ = conj(f_2)/2), with the pair (Sigma,E_2), m = 0.75M >= M/2. The hypotheses hold: E_2 is in (-X-2,0), and |x|dist(x,Z) <= sigma M on E_2 for |x| >= r_0 (in the new cells |x| < 2d, dist <= 2delta'M/d, so the product is <= 4delta'M). It gives g', Sigma_2; define f_4 by
conj(f_4^) = 2g'. Then ||f_41_{R_-\E_2}||, ||f_4^1_{R_-\Sigma_2}|| <= 2e^{-0.5625M}, and ||f_4-f_2|| <= 7||f_2^1_{(-inf,-r_0)}|| <= 7(||f^1_{(-inf,-r_0)}||+||f_2-f||). So ||f_4-f|| <= 56t <= 8, ||f_4|| <= 9, and **f_4/9 has the level M/2 with (E_2,Sigma_2)**.
*Black box (1)* for f_4/9, m := M/2, R := 4rho <= 8C'r_0 (same rho in both applications). R >= m^2; log_2((X+2)/R) <= 2e^{M/200} <= e^{m/50}. Let x, y in E_2 (or Sigma_2), x <= -R/2 = -2rho and |x-y| <= m^3/|x| (<= M^3/(16rho) <= 1/16). x lies in a cell nu in [d,2d), d >= rho, within 2delta'M/d <= 4.1delta'M/|x|
of -nu; y (|y| >= rho+1) lies as close to an integer, which must be the same one. So |x-y| <= 8.4delta'M/|x| < delta m/|x|. Hence no pair is in the forbidden range, and we get F with ||F|| <= 1 and the level M/12 >= M/20 with E_0 := E_2 cap (-2R,0), Sigma_0 := Sigma_2 cap (-2R,0), and
  ||9F-f|| <= 9||F-f_4/9||+||f_4-f|| <= 2||f_41_{(-inf,-R)}||+||f_4^1_{(-inf,-R)}||+56t <= 2t+4*56t = 226t.
*Measures.* E_0\E lies in the bad cells with rho <= nu <= 8rho+1; for each of the four values d = rho,2rho,4rho,8rho there are at most cd/M of them, each contributes at most 4delta'M/d: |E_0\E| <= 16c delta' <= 1. So |E_0| <= |E cap (-2R,0)|+1, the same for Sigma_0. **Theorem S is proved.**

## 5. Theorem T and Corollary U

**T.** Let M be large in the sequence, t = t_M as above. r_0 >= M^3 -> infinity, so t_M -> 0. Theorem S gives F_M with the level M/20 and sets E_0, Sigma_0 in (-2R,0), 2R <= 2C(sigma)r_0 = C r_0 <= M^{kappa+1}, and 9F_M -> f in L^2. Since 1+|E_0| <= 2(1+|E cap (-Cr_0,0)|) (same for Sigma_0),
(1+|E_0|)(1+|Sigma_0|) <= 4M/log^6 M <= M/log^5 M for log M >= 4. Black box (2) gives f/9 = 0. **Theorem T is proved.**

**U.** We verify LB(M,r_0,sigma,c(sigma)) with r_0 := M^3 for M large. 1. and 2. are assumed. 3.: let D = 2^i >= M^3. The cells C_nu, nu in [D/2,4D], do not overlap and lie in [-2^{i+3},-2^{i-2}]; so |E cap (their union)| <= 5K/(i-2), and at most (5K/(i-2))D/(cM) of them satisfy |E cap C_nu| > cM/D.
This is <= cD/M as soon as i-2 >= 5K/c^2, which holds for M large, because i >= 3log_2M. The same for Sigma. Moreover |E cap (-CM^3,0)| <= K+K sum_{1 <= i <= log_2(CM^3)} 1/i <= C_K log log M, the same for Sigma; so the product in T is <= C_K^2 (1+log log M)^2 <= M/log^6 M. r_0 = M^3 <= M^kappa with kappa = 3.
Theorem T gives f = 0. **Corollary U is proved.**

## 6. Theorem V: the averaged energy and its spectrum

n = 4ceil(M), k, k_lambda(x) = lambda k(lambda x) as in section 2. *Flat-top kernel:* k°(x) := (3/4)s(3x/4)s(x/4n)^n, s(v) = sin(pi v)/(pi v) ([BR3, section 1] with this n): the Fourier transform of k° is 1 on [-1/4,1/4] and 0 outside [-1/2,1/2];
|k°(x)| <= min(3/4,1/(pi|x|))min(1,(4n/(pi|x|))^n), ell := ||k°||_1 <= 2+log(4n), int_{|x|>=14n}|k°| <= (4/(14pi))^n <= e^{-9M}.
g, V, S = |Vf|^2 as in [BR1]; f* = conj(f^), S[f*](xi,x) = S[f](x,xi). The hypotheses SC and the claim are symmetric under (f,E,Sigma) -> (f*,Sigma,E).

**Constants, in this order.** theta := 1/1000, N := floor(theta M); A_1 := 64; delta' := theta e^{-1/theta}/(2 pi e A_1); A := 5sigma/delta'; Y := 4.4 pi e A sigma e^{4/theta}/theta; Y_2 := Y+29/delta'; Y_3 := Y_2+14; c := 10^{-6}/(Y_3+A_1); M_0 last.

*Clusters.* For t, t' in E, |t| >= R/8, |t-t'| < lambda: |t-t'| <= sigma M/|t| by 2., and then Q(t) = Q(t') (for y in Q(t): |y-t'| <= 2.1sigma M/|t| < lambda, since R >= (M/lambda)^4). So different clusters have points at distances >= lambda only.
*Averages.* Psi := S*(k_lambda tensor k_lambda) >= 0, int int Psi <= 1. f_0 := f1_{E cup [-R/8,inf)}, g_1 := g1_{[-M^{1/2},M^{1/2}]}, u_z(t) := f_0(t)g_1(t-z), S°(z,.) := |u_z^|^2, w := 2n/lambda+M^{1/2} (<= R/1000), Psi_2(x,.) := int_{|x'| <= 2n/lambda}k_lambda(x')[S°(x-x',.)*k_lambda]dx'.
As in [BR1, Prop. 1]: int int|Psi-Psi_2| <= 4e^{-M}+e^{-9M} <= 5e^{-M}, int int Psi_2 <= 1.

**(6.1)** *For x <= -R/7 the function Psi_2(x,.) is continuous, and its spectrum lies in a set G_x in [-1.1sigma M/|x|,1.1sigma M/|x|] with |G_x| <= 18cM/|x|.*
Proof. For z in [x-2n/lambda,x+2n/lambda]: int(S°(z,.)*k_lambda)(xi)e^{2 pi i y xi}dxi = k_lambda^(-y) int u_z(t+y)conj(u_z(t))dt. If this is not 0, then |y| <= lambda/2 and there is t with t, t+y in the window [x-w,x+w], which lies in (-inf,-R/8); so t, t+y in E, |y| <= sigma M/|t| <= 1.1sigma M/|x| and
y = (t+y)-t in Q(t)-Q(t). Let G_x be the union of the sets Q(t)-Q(t), t in E cap [x-w,x+w]. The number of different clusters is <= 2w/lambda+1 <= (4n+2M^{1/2}+1)/lambda^2 <= 17M/lambda^2, and each |Q(t)-Q(t)| <= c lambda^2/|t|. So |G_x| <= 18cM/|x|. QED
(This is the reason for the factor lambda^2 in 3. of SC: the window of length ~M/lambda may contain ~M/lambda^2 clusters.)
By symmetry there is Psi_2'(x,xi) with int int|Psi-Psi_2'| <= 5e^{-M}, int int Psi_2' <= 1, such that for xi <= -R/7 the spectrum of Psi_2'(.,xi) lies in [-1.1sigma M/|xi|,1.1sigma M/|xi|].
(Measurability: E may be replaced by a sigma-compact subset of full measure; then all difference sets are sigma-compact.)

## 7. Theorem V: the averaged energy is close to polynomials of low degree

**Proposition 7.1.** Let d = 2^jR/4, j >= 0, I := [-2d,-d]. There is p on I x R, p(x,.) a polynomial of degree <= N, with int_I int_{|xi| <= A_1d}|Psi-p| dxi dx <= e^{-0.88M}. The same holds with x and xi interchanged.
Proof. K := delta'M/d. kap_0(eta) := 2K k°(2K eta): its Fourier transform is 1 on [-K/2,K/2], 0 outside [-K,K]; ||kap_0||_1 = ell; int_{|eta|>=29d/delta'}|kap_0| <= e^{-9M}. For functions of xi let Th h := h - kap_0*h (it removes the spectrum in |u| <= K/2).
*(i) Far x.* For x in J := [-2Ad,-Ad] the spectrum of Psi_2(x,.) lies in |u| <= 1.1sigma M/(Ad) = 0.22K. So Th Psi_2(x,.) = 0, and int int_{J x R}|Th Psi| <= (1+ell)5e^{-M}.
*(ii) Polynomials in x for xi <= -Yd.* Let p'_xi be the Taylor polynomial of degree N at x = 0 of Psi_2'(.,xi), whose spectrum lies in |v| <= 1.1sigma M/(Yd). [BR1, Lemma 3(c)] with L = 2Ad: int_{|x|<=2Ad}|Psi_2'-p'_xi|dx <= (4.4 pi e A sigma/(theta Y))^{N+1}||Psi_2'(.,xi)||_1 <= e^{-4M}||Psi_2'(.,xi)||_1.
So Psi = p'_xi(x)+e' on {|x| <= 2Ad, xi <= -Yd} with int int|e'| <= 6e^{-M}. Hence for xi <= -Y_2d: Th Psi(x,xi) = P_xi(x)+e''(x,xi), where P_xi(x) := p'_xi(x)-int_{|eta|<=29d/delta'}kap_0(eta)p'_{xi-eta}(x)d eta is a polynomial in x of degree <= N, and int int|e''| <= (1+ell)6e^{-M}+e^{-9M}.
*(iii) Extrapolation.* By (i), int int_{J x (-inf,-Y_2d)}|P_xi(x)| <= 12(1+ell)e^{-M}. For a polynomial P of degree <= N: int_I|P| <= int_{-2Ad}^0|P| <= 2*6^N(N+1)^2 int_J|P| (Chebyshev and [BR1, Lemma 3(a)]). As 6^N <= e^{0.0018M}:
  int int_{I x (-inf,-Y_2d)}|Th Psi_2| <= (1+ell)e^{-M}(5+24*6^N(N+1)^2+7) <= e^{-0.99M}.                                                 (7.1)
*(iv) Lemma 1.* For x in I let F_x := Th Psi_2(x,.); its spectrum lies in G_x, |G_x| <= 18cM/d, G_x in [-b,b], b := 1.1sigma M/d. Put FF := ||F_x||_{L^1(R)} (<= (1+ell)||Psi_2(x,.)||_1), EE := ||F_x||_{L^1(-inf,-Y_2d)}. With kap_1(eta) := 4b k°(4b eta) we have F_x = kap_1*F_x,
||kap_1||_2^2 <= 3b ell, and int_{|eta|>=14d}|kap_1| <= e^{-9M}. So ||F_x||_2 <= (3b ell)^{1/2}FF and ||F_x||_{L^2(-inf,-Y_3d)} <= (3b ell)^{1/2}(EE+e^{-9M}FF). Lemma 1 (Y -> Y_3d, Z -> A_1d; 20(Y_3+A_1)*18c <= 0.001) gives
  ||F_x||_{L^2(-inf,A_1d)} <= 3e^{0.001M}(3b ell)^{1/2} FF^{1/10}(EE+e^{-9M}FF)^{9/10}.
Cauchy-Schwarz on [-Y_3d,A_1d], bd = 1.1sigma M, and Hoelder in x with (7.1):  int_I int_{-A_1d}^{A_1d}|Th Psi_2| dxi dx <= M^2e^{0.001M}(1+ell)^{1/10}(e^{-0.99M}+(1+ell)e^{-9M})^{9/10} <= e^{-0.885M}.
*(v) Low spectrum.* h_x := kap_0*Psi_2(x,.) has its spectrum in [-K,K]; let p(x,.) be its Taylor polynomial of degree N at 0. [BR1, Lemma 3(c)]: int_{|xi|<=A_1d}|h_x-p| <= (2 pi e A_1 delta'/theta)^{N+1}||h_x||_1 = e^{-(N+1)/theta}||h_x||_1 <= e^{-M}ell||Psi_2(x,.)||_1.
Psi-p = (Psi-Psi_2)+Th Psi_2+(h_x-p): the integral over I x [-A_1d,A_1d] is <= 5e^{-M}+e^{-0.885M}+ell e^{-M} <= e^{-0.88M}. The second statement is the first one for f*. QED

## 8. Theorem V: end of the proof (level 0.42M instead of M/40)

*(1) Liouville argument.* We use [BR1, Prop. 2] (there A = 32, Lam = 134) with X_0 := R/4, X_j = 2^jX_0, I_j = [-2X_j,-X_j]. Its proof uses about Psi only ||Psi||_1 <= 1 and polynomials p(x,.), q(.,xi) of degree <= N with sum_j(a_j+b_j) <= 2eps_0, where a_j = int_{I_j} int_{|xi|<=32|x|}|Psi-p|, b_j symmetric.
As 32|x| <= 64X_j = A_1X_j, Prop. 7.1 gives a_j, b_j <= e^{-0.88M}. If X_j >= X+R/4, then E does not meet the windows [x-w,x+w], x in I_j (w <= R/1000), so Psi_2(x,.) = 0, we take p = 0, and these a_j have a sum <= 5e^{-M}. For the other j, 2^j < 4X/R+1; their number is <= e^{M/400}+4. So eps_0 := e^{-0.87M} is admissible, and [BR1, Prop. 2] gives
  int int_Omega Psi <= 45*32^2*176 (N+1)^{10}134^{3N} eps_0 <= e^{0.02M}eps_0 <= e^{-0.85M},   Omega := {x <= -R/4, |xi| <= 16|x|} cup {xi <= -R/4, |x| <= 16|xi|}     (134^{3N} <= e^{0.0147M}).
*(2) From Psi to S.* Omega_1 := {x <= -R/2, xi <= 2R} cup {xi <= -R/2, x <= 2R}. If (x_0,xi_0) in Omega_1 and |x'|, |xi'| <= R/4, then (x_0+x',xi_0+xi') in Omega: let x_0 <= -R/2; x := x_0+x' <= -R/4, xi := xi_0+xi' <= 9R/4 <= 16|x|; if |xi| > 16|x| (>= 4R), then xi < 0 and |x| < |xi|/16. Since k_lambda >= 0 has mass
>= 1-e^{-9M} on [-R/4,R/4] (2n/lambda <= R/4):  int int_{Omega_1}|Vf|^2 <= 2 int int_Omega Psi <= 2e^{-0.85M}.
*(3) Cut-off.* Let a := 1_{(-inf,-3R/2]}*phi, phi an even smooth probability density on [-R/128,R/128] (a fixed function of Gevrey class 2, scaled). Omega_1 contains the sets {x <= -5R/4, |xi| <= 2R}, {xi <= -5R/4, |x| <= 2R} of [BR2, (5.1)]. The proof in [BR2, section 5] (this is the last step of Theorem J in my version) therefore applies
with 2e^{-0.85M} instead of 2e^{-0.9M} (int_{|s|>=R/10}|phi^(s)|ds/|s| <= e^{-2M}, because R >= M^4): F = (1-a(D))[(1-a)f] satisfies ||F|| <= 1, ||f-F|| <= 2||f1_{(-inf,-R)}||+||f^1_{(-inf,-R)}||, and its norms on R_-\(E cap (-2R,0)), of F^ on R_-\(Sigma cap (-2R,0)), are
<= e^{-M}+2e^{-0.425M}+e^{-2M} <= e^{-0.42M} <= e^{-M/40}. a = 1 on (-inf,-1.51R], a = 0 on [-1.49R,inf). **Theorem V is proved.**

## 9. Theorem W

Let M be large in the sequence. If lambda > 1, replace it by 1 (the clusters do not change, because sigma M/|x| < 1 for |x| >= r_0). SC(M,R,sigma,lambda,c(sigma)) holds with R := 8r_0 = 8exp(M^{1/2}): R >= (M/lambda)^4 and lambda >= e^{-M/2}, since lambda >= M^{-1/20}; 1., 2. are assumed;
3.: Q(x) is a union of L <= M^{1/20} intervals I_a, so Q(x)-Q(x) is covered by the intervals I_a-I_b and |Q(x)-Q(x)| <= sum_{a,b}(|I_a|+|I_b|) = 2L sum_a|I_a| <= 2M^{1/10}/(|x|log|x|) <= 2M^{-2/5}/|x|, because log|x| >= M^{1/2}; and c lambda^2/|x| >= cM^{-1/10}/|x| is larger for M large.
Theorem V gives F_M with the level M/40, sets E_0, Sigma_0 in (-2R,0), |E_0| <= |E|, |Sigma_0| <= |Sigma|, and F_M -> f, because R -> infinity.
Fix B >= 1; use (T1) with M' := M/40, a := 1+|E|, b := B(1+|Sigma|), J := 2+log_2(2R) <= 2M^{1/2}. J log(2+M') <= c_0M', J ab log^2(2+M') <= 2B M^{3/4}log^2(2+M) <= c_0M' for M large. So there is w_M with int_{-b}^b|(w_MF_M)^|^2 <= e^{-2c_1M'}, and w_M -> 1 pointwise, because M'/b >= M^{3/4}/(40B).
Hence w_MF_M -> f in L^2 and int_{-B}^B|f^|^2 = lim int_{-B}^B|(w_MF_M)^|^2 = 0 (b >= B). B is arbitrary, f = 0. **Theorem W is proved.**

## 10. Remarks; what was used, what was not checked

* *Better constants than claimed:* S with the level M/12, V with the level 0.42M. In V the assumption lambda >= e^{-M/2} was not used, and R >= (M/lambda)^4 only in the form R >= C(sigma)M/lambda (checked by going through the places where R enters, not written out as a separate theorem).
* *What decides the validity of S:* (i) Claim (A): for frequencies below -Yd the lattice structure makes nu -> (a_d(D)f)(u-nu) a polynomial of degree theta M up to e^{-4M}, and it is extrapolated from the cells nu ~ Ad, where the clusters are A times thinner; the cost 6^N does not depend on A. (ii) Lemma 1 goes from xi < -Y_2d
  to xi < +d, not only to xi < 0: the margin d allows smooth cut-offs, hence almost orthogonality of the cells and no factor (number of cells)^{1/2}. (iii) All sums over cells are l^2-sums (Hoelder with 1/10+9/10), so only the number of scales enters. (iv) Bad cells: Lemma 2 has norm 2 and not e^{theta M};
  otherwise ||9F-f|| <= C t would fail. (v) Nothing is iterated over the scales; so there is no accumulation of errors.
* *Where 3. of LB enters:* cM/d as a bound for the measure of the good clusters only in Lemma 1 (factor e^{20(Y_2+1)cM}); the number cd/M of bad cells only in Lemma 2 (2beta #V <= 1/2) and in |E_0| <= |E cap (-2R,0)|+1.
* *Black boxes:* (1) Theorem J of the third text for S (I have my own proof, [BR3]); (2) for T; (T1) for W. (2) and (T1) were not checked. V uses only my own reports [BR1, Prop. 1-3, Lemma 3], [BR2, section 5], [BR3, section 1 (kernel)].
* *Dependence on sigma:* c(sigma), C(sigma), M_0(sigma) are explicit but extremely small resp. large (they contain e^{4000}); no attempt was made to improve them.
* *Numerics:* only small sanity checks of Lemma 1 and Lemma 2. The second reading was my own.
