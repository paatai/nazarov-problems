Curated by Paata Ivanisvili

# N129, all lists: fifth text of constructor C: closing gaps for lists that are NOT symmetric; the inequality with the CAPACITY of E for small spread; exact formula for the interpolatory quotients; test of (UB)

**Corrected copy (integrator, 30 December 2026).** Theorems, proofs and numbers are those of the audited text `constructor_C5_audited.md` (md5 ce032afa81901361b7ae4e87e68d09f5); the corrections F1 to F7 of the hostile audit are carried out and marked. Sections 1-3 and 5: complete proofs, both checks, see `AUDIT.md`; the range in Theorem 1.4 contains the constant c of a zero count (absolute c > 0: line P). Section 4: numerical results. (T4) for ALL lists is NOT proved.
Notation. Lambda = list of n = m+1 real numbers (repetitions allowed), H_Lambda = span of x^k e^{i lambda x}, S = spread. [P] = `../turan-constant-four-P/constructor.md`, [C] = `../turan-measurable-all-ratios/constructor_C.md`, [C2]-[C4] = earlier texts of this folder.
For X = (x_1..x_n) in C^n let I_Lambda(X) = int_{U(n)}exp(i tr(Lambda U X U*))dU. It is entire and symmetric in X, I_Lambda = 1 if all lambda_j = 0, and det(e^{i lambda_jx_l}) = c prod_{k<l}(x_l-x_k) I_Lambda(X), c = c(Lambda) not 0 (Harish-Chandra, Itzykson-Zuber; derivatives in lambda for repetitions).
So: there is q in H_Lambda, q not 0, with the zeros x_1..x_n (with multiplicity) if and only if I_Lambda(X) = 0.

## 1. Closing gaps for arbitrary lists

In [P], Theorem D (and [C], Sections 7, 8) gaps of E are closed for SYMMETRIC lists, because then the functions are real and the relevant quotients are monotone. The following shows that reality is not needed: a phase below pi/2 is enough.

**Theorem 1.1.** Let n >= 2 [F1], let J be an open interval and suppose
(A1) I_Lambda(X) is not 0 for all X in J^n;
(A2) Re Theta >= 0 for all T' in J^{m-1} and all s, x, x* in J such that s and x are on the same side of x*, where
   Theta = Theta(s,x,x*;T') = I_Lambda(s,s,T') I_Lambda(x,x*,T') / ( I_Lambda(s,x,T') I_Lambda(s,x*,T') ).
Then for every compact interval I in J, all p in H_Lambda and all measurable E in I with |E| > 0:
   sup_I|p| <= n (49/60)^{1/2} (4|I|/|E|)^{n-1} sup_E|p|.
(For symmetric lists Theta is real, and (A1) implies Theta > 0; this is the known case.)

*Proof.* (a) *Moving one zero.* For T in J^m let q_T be the function in H_Lambda that vanishes on T; by (A1) it is unique up to a factor and has no other zeros in J: q_T(x) = det of the nodes (x,T) = c prod_k(t_k-x) V(T) I_Lambda(x,T). Fix T' = T minus one zero s. W = {q in H_Lambda : q = 0 on T'} has dimension 2; with a basis q_1, q_2 put [x,y] = q_1(x)q_2(y)-q_1(y)q_2(x). As a function of x or of y it is in W and vanishes for x = y, so
  [x,y] = C (y-x)P(x)P(y)I_Lambda(x,y,T'),  P(x) = prod_{t in T'}(x-t),  C not 0,   and q_T(x) = const [x,s].
From [x,s'][x*,s]-[x*,s'][x,s] = [x,x*][s',s] (Pluecker; ' = derivative in s) we get for x, x* not in T:
  d/ds log( q_T(x)/q_T(x*) ) = [x,x*][s',s]/([x,s][x*,s]) = (x-x*) Theta/((s-x)(s-x*)).                                        (1.1)
So by (A2), if x* < s and x* < x:  d/ds log|q_T(x)/q_T(x*)| is <= 0 for s < x and >= 0 for s > x.                                          (1.2)
(b) *Reduction to zeros in F.* Let F in J be a finite union of disjoint compact intervals. Choose u in F^n such that |det(u)| is maximal; it is not 0. Then p = sum_i p(u_i)l_i, l_i = q_{T_i}/q_{T_i}(u_i), T_i = u minus u_i, and |q_{T_i}(u_i)| = max_F|q_{T_i}|. So for every x
  |p(x)| <= n max_F|p| max{ |q_T(x)|/max_F|q_T| : T in F^m }.                                                                    (1.3)
(c) *Closing a gap.* Let F in [0,b], a = min F > 0, b = max F, [0,b] in J, T in F^m, and let (b_1,c_1) be a gap of F. For 0 <= tau <= c_1-b_1 move F_- = F n [a,b_1] and the zeros t_k <= b_1 to the right by tau; F_tau, T_tau, q_tau = q_{T_tau},
  Phi(tau) := max_{[0,a+tau]}|q_tau| / max_{F_tau}|q_tau|.
Claim: if Phi(tau_0) > 1, then the lower right derivative of log Phi at tau_0 is >= 0. Let x* be a maximum point of |q_{tau_0}| on [0,a+tau_0]. As Phi(tau_0) > 1, x* < a+tau_0, so x* is to the left of F_{tau_0} and of all zeros, and Re(q'/q)(x*) <= 0 (it is 0 if x* > 0). Since x* stays in [0,a+tau], it is enough to show for all
x in F_{tau_0} with |q_{tau_0}(x)| = max_F|q_{tau_0}|, moving with their part of F, that log|q_tau(x)/q_tau(x*)| has derivative <= 0. If x is in F_+, x and x* are fixed and the zeros t_k <= b_1+tau_0 < x move to the right: (1.2). If x is in F_-, we use that H_Lambda is invariant under translations: we may fix x and the zeros in F_- and move x*
and the zeros in F_+ to the left; the zeros s = t_k > x contribute <= 0 by (1.2), and x* contributes +Re(q'/q)(x*) <= 0. (log|q_T(x)| = sum log|x-t_k|+log|I_Lambda(x,T)|+const is smooth in T also for multiple zeros, so (1.1) can be added up.) This proves the claim.
Phi is continuous; so if Phi(0) > 1, Phi does not decrease until the gap is closed. b and |F| do not change. After finitely many steps F is the interval [b-|F|,b], and T is still in F^m. For an interval F, all lists and x in [0,b-|F|]: |q(x)| <= (49/60)^{1/2}(4b/|F|)^m max_F|q| (`../turan-exact-l2/constructor_A.md`, (1.2)). The right side is > 1, so for the original F
  |q_T(x)| <= (49/60)^{1/2}(4b/|F|)^m max_F|q_T|,  0 <= x <= a, T in F^m.                                                        (1.4)
(d) *End.* Let |p(x_0)| = max_I|p|. On one side of x_0, say on the right, the part [x_0,x_0+L_1] of I has |E n [x_0,x_0+L_1]|/L_1 >= |E|/|I|. By inner regularity and continuity of p it is enough to consider finite unions F of intervals in (x_0,x_0+L_1] in place of E n (x_0,x_0+L_1]; (1.3), (1.4) with the origin x_0 give the assertion. (On the left side reflect: (A2) contains both cases.) QED

**Lemma 1.2 (Goluzin).** Let w be univalent (meromorphic) in |z| < 1, s, x, x* in [-R,R], R < 1. Then a branch of log Theta_w, Theta_w = w'(s)(w(x)-w(x*))(s-x)(s-x*)/((x-x*)(w(s)-w(x))(w(s)-w(x*))), satisfies |log Theta_w| <= B(R) := 2 log((1+R^2)/(1-R^2)).
Proof. For gamma_j with sum 0 Goluzin's inequality is |sum gamma_j gamma_k log((w(z_j)-w(z_k))/(z_j-z_k))| <= H(gamma) := -sum gamma_j conj(gamma_k) log(1-z_j conj z_k) (diagonal terms log w'(z_j); invariant under Moebius maps of w because the sum of the gamma_j is 0). A symmetric bilinear form with |B(gamma,gamma)| <= H(gamma), H a positive Hermitian form, satisfies
|B(gamma,gamma')| <= (H(gamma)H(gamma'))^{1/2}. With gamma = delta_s-delta_x, gamma' = delta_s-delta_{x*}: B(gamma,gamma') = log Theta_w, and H(delta_s-delta_x) = log( (1-sx)^2/((1-s^2)(1-x^2)) ) <= 2 log((1+R^2)/(1-R^2)). QED

**Definition 1.3.** (Z_c), 0 < c <= 1: for the given n, every complex tau and every disc of radius rho with 2 rho |tau| S <= c m, every function not 0 in H_{tau Lambda} has at most m zeros in the open disc.
([P2] = `../turan-constant-four-P/constructor_T.md`, Theorem Q, proves this for all lists with an absolute c > 0. (Z_c) may be stated for tau = 1 only, by scaling and rotation [F6]. Line M has a macroscopic argument for c = .849; numerically c is close to 1.)

**Theorem 1.4 (explicit range).** Let n >= 2 [F1] and suppose (Z_c). If S|I| <= 0.64 c m, then for all p in H_Lambda and all measurable E in I, |E| > 0:  sup_I|p| <= n(49/60)^{1/2}(4|I|/|E|)^{n-1} sup_E|p|.
*Proof.* Let J contain I, |J| slightly larger, J = (-l,l) after a translation, r := 2lS/(cm) <= 0.642. Let r < R < 1. For |tau| <= R/r and rho = l/R we have 2 rho|tau|S <= cm. So all functions in H_{tau Lambda} have at most m zeros in |z| < rho; hence I_{tau Lambda}(X) is not 0 for X in J^n (A1), and for T' in J^{m-1} the quotient w = q_1/q_2 of a basis of W (for tau Lambda) is univalent
in |z| < rho: after removing the common zeros T' q_1, q_2 have no common zero there, and q_1-cq_2 has at most one more zero. By (a), Theta = Theta_w (the factors C, P cancel). So Q(tau) := log Theta_{tau Lambda}(s,x,x*;T'), Q(0) = 0 (I_0 = 1), is analytic in |tau| < R/r and |Q| <= B(R) by Lemma 1.2 with z/rho in place of z. [F2: The two branches agree: both are continuous in s for fixed tau, x, x*, T', and both are 0 for s = x, where Theta = 1; for Q this follows from continuity in tau, since Q(tau) is in 2 pi i Z there and Q(0) = 0.] For real X, I_{-conj tau Lambda}(X) = conj I_{tau Lambda}(X), so the even Taylor
coefficients of Q are real and the odd ones imaginary; the first one is 0, because log I_{tau Lambda}(X) = i tau mean(Lambda) sum x_l+O(tau^2). So i Im Q(1) = Q_odd(1), Q_odd(tau) = (Q(tau)-Q(-tau))/2 has a zero of order >= 3 at 0 and |Q_odd| <= B(R); by Schwarz' lemma |arg Theta| = |Q_odd(1)| <= (r/R)^3B(R). With R = .82: B(R)/R^3 < 5.92, and 5.92*(.642)^3 < 1.5665 < pi/2. This is (A2). QED

*Remarks.* (1) No loss except the factor n. The proof uses no logarithmic mean, no removal of frequencies, no critical base point and no assumption on the gaps of the list. (2) Numerically (Section 4) (A1) and (A2) hold for ALL real lists up to S|I| about m, with |arg Theta| <= .02 for S|I| = .5m, <= .07 for .8m, <= .15 for m. So the true range of the method seems to be S|I| < m(1-o(1)) (for two equal atoms (A1) in this range is the asymptotic form of the conjecture of Carnicer, Mainar and Pena, see after Theorem 3.1) [F7]; what is missing is a bound of one phase,
with room of a factor 10. (3) In (c) only the SUM of the terms (1.1) over the moved zeros is needed.

## 2. Exact formula for the interpolatory quotients of a symmetric list

Notation of line P: T = {t_1..t_m} different real numbers, q in H_Lambda not 0 with q(T) = 0, lambda an extreme frequency, p~_k in H_{Lambda minus lambda}, not 0, zero on T minus t_k, R_k = q'(t_k)p~_k/(p~_k(t_k)q). If T is unisolvent for H_{Lambda minus lambda}, then sum_k R_k = q'/q-i lambda.

**Theorem 2.1.** Let Lambda = -Lambda, lambda = max Lambda = S/2, S > 0, Lambda'' = Lambda minus {S/2,-S/2}. Fix k and suppose (i) the common zeros on R of the functions in W_k = {f in H_Lambda : f(t_j) = 0, j != k} are the points of T minus t_k, all simple, and dim W_k = 2; (ii) no function in H_{Lambda''} except 0 vanishes on T minus t_k.
Then there are a real constant omega_k and a real analytic function theta_k on R with
  R_k(x) = omega_k( cot theta_k(x) - i ),  theta_k(t_k) = 0,  theta_k'(t_k) = omega_k,   x real, q(x) not 0.
So |R_k(x)| = |omega_k|/|sin theta_k(x)|, and the cost of the removal of (t_k,lambda) is int log|sin theta_k(b)/sin theta_k(x)| dw_E(x). For lambda = -S/2 one has the complex conjugates. If (i), (ii) hold for all k, then sum_k omega_k = S/2.
If moreover J is an open interval, T in J, every real function not 0 in H_Lambda has at most m zeros in J and every real function not 0 in H_{Lambda''} at most m-2, then on J theta_k is strictly increasing, |theta_k| < pi, and omega_k > 0.
*Proof.* H_Lambda is invariant under conjugation, so we may take q real on R. p~_k and its conjugate are in W_k; if they were dependent, p~_k would be a multiple of a real function without the frequencies +-S/2, against (ii). So they span W_k, and by (i) p~_k = P_k rho e^{-i psi} on R with P_k(x) = prod_{j != k}(x-t_j),
rho > 0 and psi real analytic. The real functions in W_k that vanish at t_k are the multiples of Im(e^{i psi(t_k)}p~_k) = -P_k rho sin(psi-psi(t_k)). With theta_k = psi-psi(t_k): q = a P_k rho sin theta_k, q'(t_k) = a P_k(t_k)rho(t_k)theta_k'(t_k), hence R_k = theta_k'(t_k)e^{-i theta_k}/sin theta_k. This is the formula; the imaginary part of sum_k R_k = q'/q-iS/2
gives sum omega_k = S/2 (q'/q is real). [F3: In the last part zeros are counted with multiplicity, and (i), (ii) are needed on J only. There they hold for EVERY T in J: a common zero of W_k in J other than the simple zeros T minus t_k, or dim W_k >= 3, would give a real function not 0 in W_k with m+1 zeros in J (W_k is invariant under conjugation); and if f in H_{Lambda''} vanishes on T minus t_k, then Re f, Im f are real functions in H_{Lambda''} with m-1 zeros in J, so f = 0. So theta_k is defined on J for every T in J, and omega_k(T) is continuous.] Let J be as in the last part. If theta_k'(x_0) = 0, x_0 in J, then P_k rho sin(theta_k-theta_k(x_0)) in H_Lambda has the zeros t_j (j != k) and a double zero at x_0: m+1 zeros in J. So theta_k' has no zero in J; if |theta_k(x)| = pi for an x in J, then q has m+1 zeros in J. So omega_k is not 0 for all T in J; it is a continuous function of T on the connected set
t_1 < ... < t_m, and if all t_j tend to one point, all R_k tend to (q'/q-iS/2)/m, so omega_k -> S/(2m) > 0. QED

*Consequences.* (1) omega_k = -d/dt_k arg det(e^{i lambda_jt_l})_{lambda_j != S/2}: the omega_k are the gradient of one phase. (2) theta_k(x) = int_{t_k}^x omega(xi; T minus t_k)d xi, where omega(xi;T') is the constant omega of the node xi for the zero set T' u {xi}. (3) Re R_k = omega_k cot theta_k is a quotient of two real functions of H_Lambda.
Checked with 60 digits (`rksym.py`): Im R_k is constant up to 1e-42, all omega_k > 0 for S|I| <= 2m, negative ones occur for S|I| >= 3m.

## 3. All zeros at one point, symmetric lists: Bessel mixtures

**Theorem 3.1.** Let Lambda = -Lambda in [-mu,mu], n = |Lambda| >= 2, N = [n/2], nu = N-1/2, and let g_Lambda be the function in H_Lambda with g(x) = x^{n-1}/(n-1)!+O(x^n). Then
  g_Lambda(x) = (x^{n-1}/(n-1)!) phi_Lambda(x),  phi_Lambda(x) = E J~(x^2U),  J~(y) = Gamma(nu+1)(2/y^{1/2})^nu J_nu(y^{1/2}) = prod_{k >= 1}(1-y/j_{nu,k}^2),
where U = sum tau_i u_i, u_i the squares of the N numbers >= 0 of Lambda (n even), or these and u = 0 (n odd, one number 0 of Lambda not counted among the N), and tau is uniformly distributed on the simplex. So phi_Lambda is positive and decreasing on [0,j_{nu,1}/mu); in particular g_Lambda(x) is not 0 for 0 < x < j_{nu,1}/mu. For n even this is sharp for the two atoms +-mu [F6]; and j_{nu,1} > (nu(nu+2))^{1/2} >= N >= m/2.
*Proof.* g_Lambda is the divided difference of z -> e^{zx} at the points i lambda_j. For n = 2N the nodes are +-a_j, a_j^2 = -u_j; the residues at a_j and -a_j add up to the divided difference in w = z^2 of w -> sinh(xw^{1/2})/w^{1/2} at -u_1..-u_N; for n = 2N+1 one gets the divided difference of w -> cosh(xw^{1/2}) at 0,-u_1..-u_N. By the Hermite-Genocchi formula a divided difference is the mean of the derivative of order N-1 (N)
over the simplex, divided by (N-1)! (N!). The derivative of order N-1 of sum x^{2k+1}w^k/(2k+1)! and the one of order N of sum x^{2k}w^k/(2k)! are, at w = -u, equal to (constant) x^{n-1}J~(x^2u) (duplication formula). J~ is a product of positive decreasing factors on [0,j_{nu,1}^2). The bound for j_{nu,1} is in Watson, Section 15.3; nu(nu+2) = N^2+N-3/4 >= N^2. QED

[F7, credits.] The first zero j_{nu,1} for the list (+-mu, N times each) is in J. M. Carnicer, E. Mainar, J. M. Pena, Spherical Bessel functions and critical lengths, doi 10.1007/s13398-022-01365-8. They conjecture that this is the critical length; that is (A1) for two equal atoms up to |J| < j_{nu,1}/mu. It is open in general (partial results: O. Kounchev, H. Render, arXiv:2505.09964).

**Corollary 3.2.** Let Lambda be symmetric, E in [b,e] a finite union of intervals, e = max E, L = e-b, SL <= m, and let q in H_Lambda have a zero of order m at e. Then D_E(q;b) = log|q(b)|-int log|q|dw_E <= m log(4L/|E|).
Proof. q = const g_Lambda(x-e). D_E = m log L-m int log|x-e|dw_E+log phi(L)-int log phi(e-x)dw_E(x), the first integral is log cap E >= log(|E|/4) if w_E is the equilibrium measure, and >= log(|E|/4) by [C2], (0.1), if w_E is the canonical measure [F4], and phi(e-x) >= phi(L) for b <= x <= e. QED
(For lists that are not symmetric |phi_Lambda| was decreasing for S|x| <= 1.5m in all numerical tests, `phimono.py`. For S|I| < m (up to o(1)) the maximum of D_E over all zero sets in E seems to be at T = {e}^m, so Corollary 3.2 describes the extremal case for small s.)

## 4. Numerical results

**4.1. (UB)** sum_k exp(int log|R_k|dw_E) <= (4L/|E|)(m^2/L^2+S^2/4)^{1/2} at critical b (m = 10, about 2500 critical points, `crit.py`, `verify.py`) is FALSE as stated: (A) atom of m frequencies + one outlier, zeros at max E, E one interval, SL = .151m: quotient 1.000056 for lambda = outlier (reason: its distance from the mean frequency is S, not S/2; with |q'/q(b)-i lambda| on the right and the better lambda the quotient is <= .9983);
(B) two atoms 1:4, equilibrium zeros, E = [0,.3]u[.35,.7]u[.8,1], b = -1.770, SL = 8.32m: quotient 3.08 for the lambda with |q'/q(b)-i lambda| >= (m^2/L^2+S^2/4)^{1/2}. The inequality (IR) (minimum over k, lambda) is true in all tests, largest value of min cost-log(4L/|E|): -.0036.
**4.2. The phase in (A2)** (`phase.py`, random lists and nodes, m = 6-24, about 25 000 cases): largest |arg Theta| for S|J|/m = .5: .014; .8: .064; 1: .142; 1.2: .34; 1.4: 1.02 (m = 16). The largest values belong to two atoms of different weight, T' at one end of J, x* and s at the ends. For s > 1 and m -> infinity (A1) and (A2) fail (first zero of the Bessel function above).
Lists with all gaps <= h and |J| < pi/h (`phasegap.py`): |arg Theta| <= .35. So the method seems to give (T4) for all lists with gaps < pi/|I| (proved so far: 2.19/|I|).
**4.3. Closing a gap** (`close.py`, 850 runs, lists that are not symmetric, S|I|/m = .5 ... 2): Phi(tau) never decreased.
**4.4. m = 20 and 40** (`crit2.py`, 2500-4000 bits, reduced set: 5 lists, 4 zero patterns, 4 sets E, critical b; about 55 cases for each line; (IR-2) also at b = min E). S|hull|/m = s:
   (UB'), worst quotient:   m = 20: .998 (s=.3), .997 (.6), .893 (1), .866 (1.4), .830 (2), **12.2 (3)**;   m = 40: .998 (.3), .962 (1), **4407 (3)** (one interval, two equal atoms, equilibrium zeros, SL/m = 3.2).
   So for s >= 3 (UB) fails exponentially in m, also with the repaired right side and for one interval. For s <= 2 only the case (A) of 4.1 was found (m = 40, s = 1: 1.0004 for lambda = outlier).
   (IR), largest min cost-log(4L/|E|): m = 20: -.004, -.006, -.25, -.31, -.38, -.47;  m = 40: -.004 (.3), -.04 (1), -.45 (3).   (IR-2), largest min cost+2D/m-3 log(4L/|E|): m = 20: -.009, -.013, -.018, -.024, -.039, -.074;  m = 40: -.009 (.3), -.018 (1), -.069 (3).
**4.5.** Closing gaps for larger S (`close2.py`, 1500 runs, m <= 11): log Phi did not decrease for S|I|/m <= 2.5; decrements of 1e-5 at 3 and of size .1-2 for >= 4.

## 5. A direct comparison with polynomials: the inequality with the CAPACITY of E

Notation: D_E(q;x*) = log|q(x*)|-int log|q|dw_E, w_E the equilibrium measure, phi_Lambda(y) = I_Lambda(y,0,...,0) (one node y, m nodes 0); |I_Lambda(y,t,...,t)| = |phi_Lambda(y-t)|, |phi_Lambda(-y)| = |phi_Lambda(y)| for real y, t. (Z_c) is used only for the discs that contain I.

**Theorem 5.1.** Suppose (Z_c) for all lists of n real numbers (Theorem Q of line P). There is a constant C that depends only on c such that for every bounded interval I with S|I| <= 0.44 cm, every compact E in I with cap E > 0 and all p in H_Lambda
   sup_I|p| <= C n ( |I|/cap E )^{n-1} max_E|p|.                                                                                 (5.1)
As cap E >= |E|/4, this contains (T4) (factor Cn); it also holds for sets of measure 0 and positive capacity. |I|/cap E cannot be replaced by a smaller multiple (polynomials, E a short interval at an end of I).
[F7, credits.] For polynomials (5.1) is a consequence of the Bernstein-Walsh inequality. The comparison of a function with the polynomial that has the same zeros is used by Y. Yomdin, arXiv:1102.2580, and O. Friedland, Y. Yomdin, (s,p)-valent functions, LNM 2169 (2017); there the base is 6e and the set is measured by Cartan's measure. For exponential sums O. Friedland, Y. Yomdin, Studia Math. 218 (2013), 27-39, replace the measure by a metric span.
*Stronger forms (hostile audit, Section 4, Additions 1-3):* the factor n can be deleted, and exp(int log|p|dw_E) can stand on the right side; for S|I| <= kappa m with a small absolute kappa, and for lists with gaps <= .65/|I|, the inequality is true with the constant 1 in place of Cn. The blind reconstruction has C = 1 for n >= N_0.

**Lemma 5.2.** Put r = .44, K = .27. If 0 < y_1 < y_2 <= L and SL <= rcm, then |phi_Lambda(y_2)| <= C|phi_Lambda(y_1)| and |phi_Lambda(y_1)| <= C e^{Km(y_2-y_1)/L}|phi_Lambda(y_2)|, C = C(c).
*Proof.* (a) *Saddle point.* Let 0 < y <= L, S > 0. For alpha >= S the function b -> sum_j log(alpha^2+(b-lambda_j)^2) is strictly convex on [min Lambda, max Lambda] and monotone on both sides; let b(alpha) be its minimum point. Y(alpha) := sum_j alpha/(alpha^2+(b(alpha)-lambda_j)^2) is continuous, tends to 0, and Y(S/.6) >= .6n/(1.36S) = .441n/S > y. So there is alpha >= S/.6 with Y(alpha) = y, i.e. with w_j = alpha+i(b-lambda_j): sum_j 1/w_j = y, |b-lambda_j| <= S <= .6 alpha. The pair (alpha,b)
is unique and analytic in y, because sum_j(eta-i lambda_j)^{-1} has a derivative with negative real part in the convex region Re eta > S, Im eta in the hull of Lambda. Let F(y) = y^{-n}e^{alpha y}prod_j|w_j|^{-1}. Then d/dy log F = alpha-n/y. As alpha y = sum alpha^2/|w_j|^2, n/(1+theta^2) <= alpha y <= n with theta = S/alpha <= .6, theta <= Sy(1+theta^2)/n; so
   0 <= n/y-alpha <= (n/y)theta^2/(1+theta^2) <= 1.36 S^2y/n.   Hence for y_1 < y_2 <= L:  F(y_2) <= F(y_1) <= F(y_2) exp( 1.36 (SL)^2(y_2-y_1)/(nL) ) <= F(y_2)e^{Km(y_2-y_1)/L}   (1.36 r^2 < .27).
(b) *Size.* g(y) := y^m phi(y)/m! = (1/2 pi) int_R e^{(alpha+is)y}prod_j(alpha+is-i lambda_j)^{-1}ds = (1/2 pi)e^{(alpha+ib)y}prod_j w_j^{-1} J,  J = alpha int_R e^{Psi(t)}dt,  Psi(t) = i alpha yt-sum_j log(1+i alpha t/w_j),  Psi'(0) = 0.  With d_j = (b-lambda_j)/alpha, |d_j| <= .6, sum d_j/(1+d_j^2) = 0:  |e^{Psi(t)}| = prod_j( (1+d_j^2)/(1+(d_j+t)^2) )^{1/2}.
For 0 < t <= .6 the t-derivative of its logarithm is -sum_j[ psi(d_j+t)-psi(d_j) ] <= -.08nt, psi(v) = v/(1+v^2) (psi(d+t)-psi(d) = t(1-d(d+t))/((1+d^2)(1+(d+t)^2)) and d(d+t) <= .72); for t >= .6 it is <= 0, and for t >= 3 the product is <= ( 1.36/(1+(t-.6)^2) )^{n/2}; the same for t < 0. So |J| <= C alpha n^{-1/2}. Psi''(0) = -an, a = (1/n)sum(1+id_j)^{-2}, |a| <= 1, Re a >= .34, |Psi'''| <= Cn for |t| <= .2;
so J = alpha( (2 pi/(an))^{1/2}+O(1/n) ), |J| >= alpha n^{-1/2} for n >= n_0. As alpha y is between n/1.36 and n, |phi(y)| lies between two absolute multiples of m! n^{1/2}F(y) if n >= n_0. For n < n_0 the same holds with constants C(n,c): after a translation in Lambda and a scaling (Lambda,y) runs through a compact set, both functions are continuous, F > 0, and phi(y) is not 0, since otherwise a function in H_Lambda would have a zero of order m at 0
and a zero at y, in a disc of radius < cm/(2S). (a) and (b) give the lemma (S = 0: phi = 1). QED

**Lemma 5.3.** Let B = 2 log((1+r^2)/(1-r^2)) = .7843.... For 0 <= a <= 1, 0 < xi < 1:  min{ aB+K xi, (1-a)B+K(1-xi) } <= a log(1/xi)+(1-a)log(1/(1-xi)).
*Proof.* By the symmetry (a,xi) -> (1-a,1-xi) let xi <= 1/2. f_1 := right side - (aB+K xi) and f_2 := right side - ((1-a)B+K(1-xi)) are affine in a. xi <= .4: f_1(0) >= (1-K)xi > 0, f_1(1) >= log 2.5-B-.4K > .02. .4 <= xi <= .5: f_1(0) > 0, f_1(1/2) >= log 2-B/2-K/2 > .1;  f_2(1/2) >= log 2-B/2-.6K > .1, f_2(1) >= log 2-.6K > 0. QED

*Proof of Theorem 5.1.* Let I = [0,L], 0 < x* < L (then continuity), D the disc with centre L/2 and radius rho = L/(2r) <= cm/(2S). By (Z_c) I_Lambda is not 0 for nodes in D, and for T' in I^{m-1} the quotient w of a basis of {q in H_Lambda : q(T') = 0} is univalent in D.
*(a) Moving one zero.* For x in I and s, s' in I Goluzin's inequality with gamma = delta_{x*}-delta_x, gamma' = delta_s-delta_{s'} (as in Lemma 1.2) gives
   | log[ I_Lambda(x*,s,T')I_Lambda(x,s',T') / ( I_Lambda(x*,s',T')I_Lambda(x,s,T') ) ] | <= ( H(x*,x)H(s,s') )^{1/2},   H(s,s') = log( 1+|zeta-zeta'|^2/((1-zeta^2)(1-zeta'^2)) ), zeta = (s-L/2)/rho in [-r,r].                  (5.2)
H <= B always. Division by |s-s'|, s' -> s:  | d/ds log( I_Lambda(x*,s,T')/I_Lambda(x,s,T') ) | <= B^{1/2}/(rho(1-r^2)) = (1/L) 2rB^{1/2}/(1-r^2) < .97/L.                                        (5.3)
*(b)* Let T in I^m, x* not in T, a zeros to the left and b = m-a to the right of x*. Move the zeros to the left of x* to 0 and the others to L, one after the other. If t_k goes to e_k, then by (5.3) log|I_Lambda(x*,T)/I_Lambda(x,T)| changes by at most |t_k-e_k|/L <= log( |e_k-x*|/|t_k-x*| ) (log(1/u) >= 1-u, |e_k-x*| <= L).
At the end the zeros are T_0 = (0^a,L^b). Claim:  log|I_Lambda(x*,T_0)/I_Lambda(x,T_0)| <= a log(L/x*)+b log(L/(L-x*))+log C.  First way: replace the a zeros 0 by L; by (5.2) this costs at most aB; for the zeros L^m the quotient is |phi(L-x*)/phi(L-x)| <= C e^{Kmx*/L} by Lemma 5.2. So the left side is <= aB+Kmx*/L+log C. Second way, all zeros to 0: <= bB+Km(L-x*)/L+log C. Lemma 5.3 gives the claim. Altogether, for all x in I
   log|I_Lambda(x*,T)|-log|I_Lambda(x,T)| <= sum_k log( L/|t_k-x*| )+log C.                                                              (5.4)
*(c)* Let T in E^m, q_T(x) = const prod(x-t_k)I_Lambda(x,T). As int log|x-t|dw_E(x) >= log cap E for all t (Frostman), (5.4) gives
   D_E(q_T;x*) = sum_k( log|x*-t_k|-int log|x-t_k|dw_E(x) )+int( log|I_Lambda(x*,T)|-log|I_Lambda(x,T)| )dw_E(x) <= m log(L/cap E)+log C.                                 (5.5)
*(d)* Fekete points u in E^n of H_Lambda (n different points of I are unisolvent by (Z_c)): p = sum p(u_i)q_{T_i}/q_{T_i}(u_i), |q_{T_i}(u_i)| = max_E|q_{T_i}| >= exp int log|q_{T_i}|dw_E, so |p(x*)| <= max_E|p| sum_i e^{D_E(q_{T_i};x*)} <= Cn(L/cap E)^m max_E|p|. QED

*Remarks.* (1) This is a second proof of (T4) for small spread. It uses only moduli (no phase), no gap closing, no logarithmic induction, and the exact interval theorem only as a crude growth bound in Theorem Q, where Turan's lemma with any absolute constant is enough [F5].
(2) **The one-configuration inequality (5.5) without log C, D_E(q_T;x*) <= m log(|I|/cap E) for T in E^m, x* in I, is a possible replacement of the one-step inequalities for the middle range.** Numerically (`capa.py`, `capa2.py`: m <= 8, 4 types of lists, 1-6 intervals, 21-23 base points; about 6800 cases) max( D_E/m-log(|I|/cap E) ) = -.003 (S|I|/m = .44), -.014 (1), -.050 (2), -.097 (3), -.12 (4.5), and -.004 at 6 (progression: resonance at 2 pi). It is false for S|I|/m > 2 pi (progression, E = short intervals at distance 2 pi/h).
   It has no recursion, no extreme frequency and no critical base point; equality only for S -> 0.
(3) Exact formula, T, x, x* fixed, list tau Lambda:  tau d/dtau log|q_T(x)/q_T(x*)| = Re sum_k( (x-t_k)R_k(x)-(x*-t_k)R_k(x*) ) (checked, error 1e-9). So the pointwise sum of (UB) is the derivative of log|q_T| in the coupling.
