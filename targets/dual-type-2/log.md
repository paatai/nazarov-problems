Curated by Paata Ivanisvili

# Log: fdq3-proof (proof attempt for FD-Q3)

- START: Tue Dec 29 11:50:54 PM PST 2026
- CONTINUED after a technical stop: Wed Dec 30 03:11:37 AM PST 2026
- 03:30 PT. Read all inputs. Working idea 1: Bang functional U(xi)=max_mu[<xi,E_mu y>+H(mu)] over measures on C sqrt(m) K; idea 2: flip-process dual; reading LOG_A (R1,R2) next.
- 04:10 PT. N1 [proved, elementary]. BANG POTENTIALS FORM A CONVEX CONE. For w >= 0 in R^m let g(w) = least lambda such that there are U: {-1,1}^m -> R and v(tau) in lambda K with
    U(tau^j) - U(tau) >= -2 a_j tau_j v_j(tau) + 2 w_j   for ALL tau and ALL j   (tau^j = tau with the j-th sign changed).
  At a maximum of U: tau_j v_j(tau) >= w_j/a_j. So L(K) <= g((a_j^2)_j). g is monotone, positively homogeneous and CONVEX, g(w+w') <= g(w)+g(w'): potentials with spill can be ADDED, no spill of one of them destroys the gain of another one.
  Dual form: g(w) <= lambda iff every stationary flip process (state tau, rate r_j(tau) for the flip of j) has E Sum w_j r_j <= lambda E h_K((a_j tau_j r_j)_j).
  Consequence (convexity + additivity): FD-Q3 for flat a follows from the PROPORTIONAL statement
  (KEY) there are c', C (depending on c only) such that for every K, d(K) >= c, and every set J of sites some potential with v in C (|J|/m)^{1/2} K has Sum_{j in J} w_j >= c'|J|/m (w_j >= 0, a_j^2 = 1/m);
  equivalently: every stationary flip process with E r_j = 1 for all j in J has E h_K(tau r) >= c'|J|^{1/2}.
  (Then iterate: J_1 = all, J_2 = the sites not yet served, ...; costs are a geometric series.)
- N2 [proved]. Entropic potential U(xi) = ln int exp<xi,y> dy over C sqrt(m) K: for EVERY xi in the cube all but C delta^2 m sites j have variance >= delta^2 (entropy comparison). The exceptional sites depend on xi; that is the only gap to (KEY).
- 05:20 PT. N3 [heuristic]. (KEY) is not easier than the full gradient form: already |J| = 1 needs a potential with gain in one direction, and the compensating flips of the other sites are again an adversary of the same type. The gradient form is a coordinate-martingale inequality (E h_K(M) >= c'E|M|^2 in the box), stronger than FD-Q3.
- N4 [proved, short]. "Hiding" inequality for the flip walk W of an adversary with L(K) > Lambda: for y in lambda K, P(Sum_j a_j^2 min(1,y_j^2/a_j^4) n_j <= C lambda) >= exp(-C lambda), n_j = number of flips up to time Lambda. So the walk can hide, with probability >= exp(-C lambda), in the set where a given y is small. Typical usage is irregular at all scales (from optional sampling in own clocks).
- N5 [decision]. The only K-independent obstacle that is not adaptive is the FIXED function F_Omega: {-1,1}^m -> C sqrt(m) K (R2 of LOG_A). For K-convex K it can be taken LINEAR. So the K-convex case reduces to a statement on ONE matrix T ("subgaussian Bang"):
    (SGB) T_jj = 1, columns bounded by A in l2. There is a random x, C(A)-subgaussian, with |(Tx)_j| >= w(A) for ALL j almost surely.
  (SGB) => L(K) <= C(c,kappa) for flat a (Talagrand's comparison theorem). Next: prove or refute (SGB).
- 05:32 PT. N6 [proved, short]. BANG + GAUSS. T: rows t_j, |t_j| >= 1, g Gaussian, eps(g) = argmax over signs of <T^t eps, g> + (w/2)|T^t eps|^2. Then x(g) = g + w T^t eps(g) satisfies |<t_j,x>| >= w|t_j|^2 for ALL j. p(g) = T^t eps(g) is the gradient of a convex function of g. Exact law of x: density 1_{Im} exp(w Sum|<t_j,x>| - (w^2/2)|T^t sgn(Tx)|^2) with respect to the Gaussian measure (each cell is moved by a translation).
  NUMERICS (m <= 11, random T, w||T||^2 <= 2): p(g) is subgaussian with constant about ||T||^4. If this holds in general, L(K) <= C(c,kappa) for K-convex K (kappa = K-convexity constant), i.e. a counterexample would have to contain l_1^n uniformly. For w -> 0 the claim is true (Gaussian Hoelder inequality of Chen, Dafnis, Paouris: E prod f_j(u_j) <= prod ||f_j||_q if the correlation matrix is <= q).
- N7 [idea]. In spaces of finite cotype it is enough to repair in rounds with fresh signs if P(site k is repaired in round n) decays geometrically (Pisier's factorization gives cost <= C P^{1/q} per round). Trick for shallow failures: repair by a mean-zero exit variable (energy = depth x level), random thresholds with a log-uniform law: energy of the next round <= (C/ln(1/w)) x energy of this round, without any density assumption, for the first repair of a site.
- N8 [proved, short]. SPARSE BANG. In N6 the signs can be replaced by options s_j in {0, -2 sgn u_j} (u = Tg): the maximum of (w'/2)|T^t s|^2 + Sum_j r_j(s_j) with suitable rewards r_j gives a solution |u_j + w'(TT^t s)_j| >= w for ALL j in which only few sites are active: #active <= 2 #{j: |u_j| <= C(||T||) w}. (Monotone selection: a site is switched exactly when its value would enter (-w,w).)
- N9 [scheme, promising]. EXACT CONTROL. If the rows of the vulnerable set F = {|u_k| < KL} form a Riesz sequence, one can correct the failing sites (|u_k| < L) by fresh random signs and keep all other sites of F EXACTLY fixed; the sites outside F have distance (K-1)L from failure, so the expected number of new failures is <= C exp(-cK^2) times the number of corrections: geometric decay without the problem of shallow failures. Missing: near relations between the rows of F (local clusters).
- 06:10 PT. MAIN TARGET NOW: the combinatorial statement of the counterexample log (04:29-05:21 PT), nonlinear form:
    (T) F: {-1,1}^n -> R^n, F_j(s) = s_j + h_j(s without s_j), h arbitrary (no bound!). Then some probability nu has |int F_j dnu| >= w_0 for all j (w_0 absolute; numerically 1/2).
  (T) => FD-Q3: by (D) there is F_b with values in C|b|K and F_b(s)_j = b_j s_j + h_j (R2 of LOG_A; for all weights b). So (T) is all that is needed.
- N10 [proved, short]. STOPPING TIME FORM OF THE DUAL. Let p^s (s in the cube) be certificates (probability vectors, <(s_j p_j^s)_j, F(t)> < w for all t), P the flip chain (flip j with probability p_j^s), X_0 = s. For every stopping rule T_s: E Sum_{i<T} x^{X_i} = (s - E_s X_T)/2, x^s = (s_j p_j^s). Hence: if m >= 0 on the cube and stopping rules satisfy the BALANCE m(s) P_s(X_{T,j} != s_j) = m(s^j) P_{s^j}(X_{T,j} != (s^j)_j) for all s, j, then
    w > Sum_s m(s) E_s dist(s, X_T) / Sum_s m(s) E_s T   (Hamming distance / number of steps).
  T = 1: reversible chains, w >= 1. If X_T has one and the same law pi' for all starting points, the balance holds with m = product of the marginals of pi' (!), so w >= Sum_j 2 q_j(1-q_j) / E_m[access time to pi'].
- N11 [proved]. For a stationary flip process with rates r_j and equal flows E r_j = 1: A = E[(tau r) tau^T] = I + S with S antisymmetric, and E h_K((I+S)g) >= E h_K(g) for every antisymmetric S (since (I+S)(I+S)^T >= I). So the linear part of the non-reversibility is harmless; for the uniform stationary law and E Sum r_j^2 <= Cn this gives E h_K(tau r) >= c n^{1/2} (noise operator + Jensen).
- N12 [easy, proved; fallback result]. SPARSE PROJECTIONS. If for some delta, M the coordinate projections P_B with a^2-mass of B at most delta map K into M K, then L(K) <= C(c,M) + C c^{-6} ln(e/delta): Theorem B of target 7 with exceptional mass delta, then the exceptional set is repaired inside M K without spill (hereditary form, item (v) of the sheet). Contains bodies invariant under a group of sign changes whose dual code has minimal distance >= delta m.
- N13 [reformulation of (T), adapted memory process]. (T) for a stationary flip chain s_t follows from an adapted process S_t in the cube (a delayed copy of s_t) such that S_i is changed only to the current value s_i, and at such a moment the other true signs s_k (k != i) are unbiased given (S_t, S_{t+1}); the constant is (number of changes of S)/(number of flips of s). Pure certificates (p^s = one coordinate): take S = s in the flipped coordinate and independent uniform signs elsewhere: constant 1.
- N14 [negative]. Near isometry with hidden random thresholds: first failures of a site cost only (error)^2, but repeated failures of the same site give a factor n in round n (every scale contributes equally to the density near the threshold); so this alone gives boundedness only for ln m <= poly(1/eps), nothing new.

## N15 [numerics] Explicit reversible weights (dual of (T))
With equal-flow scaling of the coordinates, the arithmetic mean of the flow and the reversed flow has worst cost 1.36 (n=3), 1.62 (n=4), >=1.67 (n=5, search not converged); max of the two: 1.38, 1.57, >=1.51; geometric mean, harmonic mean, min: about 3 already for n=3,4. LP optimum of (T): 1/p_n = 1.333 (n=3), 1.420 (n=4).

## N16 [numerics] Dual of the signal form S_n
Random rate functions: a coupling of UNIFORM s with sigma ~ pi (stationary law of the flip chain with rates lambda) with E[sigma_j lambda_j | s_{!=j}]=0 for all j existed in 16 of 16 random cases (n=2,3), ratio > 1/2. Adversarial search (n=2,3): with the marginal of sigma forced to be pi the LP becomes INFEASIBLE for some lambda. So "sigma ~ pi" is not a general rule; to be checked whether this is a rounding effect.

## N17 [new construction, exact (i); value not yet bounded] Restoration coupling for the dual of S_n
Fix s. Let sigma run the flip chain with rates lambda_j^sigma, but every flip of j AWAY from s_j is cancelled ("restored") with probability 1-theta_j(s). Stationarity of this s-chain gives E[sigma_j lambda_j | s] = s_j (1-theta_j(s)) a_j(s), a_j(s) = rate of attempts to leave s_j. By Brouwer there are theta with min(theta_j(s),theta_j(s^j))=0 and (1-theta_j)a_j equal at s and s^j; then (i) E[sigma_j lambda_j | s_{!=j}] = 0 holds EXACTLY with s uniform, for every rate function. The ratio is a weighted harmonic mean of the numbers 1-theta. n=1: theta<=1/2 always, ratio >=1/2 (sharp). It would be enough to show b_j(s) <= a_j(s^j) (b = rate of returns). Numerics n=2: this fails for wild rates (theta up to .9, ratio down to .29, LP optimum stays above 1/2), so the restoration rule must be refined (theta depending on sigma, joint dynamics of the walkers s and s^j).
Useful picture: LP dual = choose pairs (S,sigma), then j is drawn from p^sigma, the account (j,S_{!=j}) gets +sigma_j; all accounts have to stay bounded, S_j=sigma_j should happen with frequency (1+w)/2.

## N18 [proved identities; reformulation] Tilted stationary measures
pi stationary for the flip chain with rates r_j(tau). For every z in R^n let pi_z ~ pi e^{<z,tau>}, Y(z)=E_{pi_z}[tau o r], R(z)=E_{pi_z}[r]. Then EXACTLY
   sum_j sinh(2z_j) Y_j(z) = sum_j (cosh(2z_j)-1) R_j(z).
Hence for u in C sqrt(n) K, u_j = sinh(2z_j): sum_j (sqrt(1+u_j^2)-1) R_j(z(u)) <= C sqrt(n) h_K(Y(z)) : under pi_{z(u)} the flips sit in the holes {j : u_j ~ 0} of u.
Consequence (Bayes form): if a measure rho on C sqrt(n) K has, for every tau, the property that under rho_tau ~ e^{<z(u),tau>} rho(du) all coordinates satisfy E min(1,u_j^2) >= c_0, then flat FD-Q3 holds for K. Special cases: Gaussian rho (linear images of B_2); lifts F with |F(s)-F(s^j)|_1 <= C for all s,j (then the posterior odds of s and s^j are bounded, so no coordinate is frozen in a hole): L <= C' [easy new class].

## N19 [numerics] Bang potentials for a given lift F
LP: Phi: V->R, v(tau) in conv F(V), tau_j v_j(tau) >= beta_j + Phi(tau)-Phi(tau^j). (a) all beta_j equal: inf over F about .5004 (n=2), .28 (n=3), .24 (n=4, search): NOT bounded below, it seems. (b) mean of beta_j (dual to equal flows): random F always > .79 (n=2,3,4); adversarial search running.
Result for (b): adversarial minimum of mean(beta) = .8284, .7502, .7047 (n=2,3,4; linear and nonlinear F alike) = p_n. So the POTENTIAL form (KEY with equal flows) has the same constants as (T).

## N20 [ansatz] Erasure coupling
S = tau on a random set A, fair coins off A; everything except "j in A?" may be revealed. Sufficient LP: mu(A,tau)>=0 with, for all A not containing j and c in {+-1}^A,
   sum_{tau: tau_A=c} [mu(A+j,tau)+mu(A,tau)] tau_j p_j(tau) = 0 ;   value = sum mu sum_{j in A} p_j / sum mu.
For AR(1) the optimal S has this form (A = run of geometric length ahead of the interface). Being tested for general families.
Result: erasure ansatz (S=tau on A) has worst value .750 (n=2), .50 (n=3) with free marginal, .75/.333/.26 with marginal pi: too restrictive.

## N21 [numerics, IMPORTANT] EDGEWISE signal form
Claim (E_n): for every positive rate function lambda on {-1,1}^n x [n] there are probabilities kappa(s,.) with, for EVERY edge {s,s^j} separately,
   s_j G_j(s) = -s_j G_j(s^j)... i.e. a_j(s)-b_j(s) = a_j(s^j)-b_j(s^j) =: g  and  g >= b_j(s)+b_j(s^j),
a_j(s)=sum_{sigma_j=s_j} kappa(s,sigma) lambda_j^sigma, b_j(s)=sum_{sigma_j=-s_j} kappa lambda_j^sigma. (This is ratio >= 1/2 edge by edge; it implies S_n with 1/2, hence (T) and FD-Q3.)
Adversarial LP search n=1,2,3: minimum .5002 = the n=1 value for the allowed range of rates (one run .4375, to be checked for rounding). So the constraint is really "one-dimensional per edge": this calls for a fixed point proof.
(the run .4375 was an LP rounding failure, status 4; the true value there is .50 as well)

## N22 [ansatz] Resolvent kernel for (E_n)
kappa = (1-L_psi)^{-1}: kappa(s,.) = law at an exponential time of the flip process on {-1,1}^n with rates psi_j(s) (s -> s^j), started at s; one-way edges: psi_j(s) psi_j(s^j) = 0. Then G = kappa x solves (1-L_psi)G = x, x^s = (s_j lambda_j^s), and (i) means g_i(s)=g_i(s^i), g_i(s)=s_i G_i(s):
   g_i(s)(1+2 psi_i(s)) = lambda_i^s + sum_{j != i} psi_j(s)(g_i(s^j)-g_i(s)) =: Lambda_i(s),   g_i = min(Lambda_i(s),Lambda_i(s^i)).
Two unknowns (g_e, psi_e) and two equations per edge. A priori: min_s lambda_i^s <= g_i <= max_s lambda_i^s. n=1: exact optimal solution. To test: existence and b_i(s)+b_i(s^i) <= g_i.
Result N22: a fixed point is (nearly) always found, but edgewise inequality fails and the total ratio goes down to .143 (n=2), <=.13 (n=3). Not good enough as it stands.

## N23 [equivalent form of (E_n), by minimax] GENERAL SIGNAL FORM
For every F:{-1,1}^n -> R^n with d_jF_j(s_{!=j}) := (F_j(s^{j+})-F_j(s^{j-}))/2 >= 0 (F_j nondecreasing in its own variable, otherwise arbitrary) the uniform measure is a mixture of measures nu with |int F_j dnu| >= (1/2) int d_jF_j dnu for all j. (n=1: pool if |D|>=v, reveal if |D|<v.) S_n is the case d_jF_j = 1.

## N24 [numerics] Structure of solutions of (E_n)
Maximising sum log g_e subject to (i) does not give the edgewise inequality. Extra constraint kappa(s,sigma) <= kappa(sigma,sigma) (Green kernel property) is still feasible with constant 1/2 in all searches (n=2,3); the stronger "star monotone" constraint kappa(s,sigma) <= kappa(s^j,sigma) for sigma_j != s_j is not (.31).

## N25 [proved reduction at infinity; warning]
(a) If some rates lambda_j^sigma are +infinity, (E_n) reduces to a lower dimensional (E_m) (use only the patterns of the face on which no rate is infinite; kappa independent of s_j for the coordinates j with one infinite side). So a minimal violation of (E_n) would be an interior critical point.
(b) WARNING: the other agent reports (uniform S, AR(1), r=.95) values .49, .46 for n=7,8. If correct, S_n with 1/2 is false for n>=7 and the "1/2" of N21 is a low-dimensional fact. Being checked.
Check of the warning: for AR(1), r=.95, n<=7, uniform S gives .95,.93,.91,.89,.87 = (1+r^n)/(1+r); no value below 1/2. (The other agent's numbers must refer to S uniform AND sigma ~ pi.) So S_n/E_n with 1/2 stays plausible.

## N26 [numerics, VERY PRECISE] The edgewise constant is exactly the one-dimensional one
Robust alternating LP search (lambda <-> (D,v), re-verified by bisection), rates with lambda_j^sigma in [rho c_j, c_j]: minimal edgewise constant w* = .5050 for rho=.01 and .5500 for rho=.1, the SAME for n=1,2,3,4; = (1+rho)/2, the n=1 value (g=min, b=x rho, x=(1-rho)/(1+rho)). Local minima of the search all sit at this value. So the conjecture is:
(E_n) for all n: w = (1+rho)/2; in particular 1/2 for arbitrary rates. (E_n) ==> S_n ==> (T) with 1/2 ==> FD-Q3.
Known easy part [proved]: for every s there is x(s) in [-1,1]^n with E_{product mu_x}[sigma_j lambda_j^sigma] = s_j rho_j for all j (Poincare-Miranda), so (i) is always solvable with G(s) = rho o s; what is missing is the bound of the total rate R by g edge by edge.

## N27 [proved existence scheme + what is missing]
Let t in [-1,1]^E (one parameter per edge) and let K_s(t) in P({-1,1}^n) be ANY continuous family such that for t_e=1 (e={s^{j+},s^{j-}}) the function Psi_e = G_j(s^{j+})+G_j(s^{j-}) is <=0 and for t_e=-1 it is >=0 (e.g. t_e=1 forces sigma_j=-1 for both labels, t_e=-1 forces sigma_j=+1 for both). Then by Poincare-Miranda some t has Psi=0, i.e. (i) holds exactly with uniform s. If moreover for every edge with t_e>0 the label s^{j-} always has sigma_j=-1 and b_j(s^{j+}) <= C a_j(s^{j-}) (and symmetrically), the ratio is >= 1/(1+C) edge by edge, which proves S_n, (T) and FD-Q3. So everything is reduced to finding a family K(t) with this comparison property ("a label that defects from s to s^j sees the environment of s^j").
Product measures: property fails because the environments of s and s^j are different. Local ratio lambda_j^sigma/lambda_j^{sigma^j} does not control the constant (n=3, ratio .5: w* <= .595).

## N28 [notes] Classes tried for K(t)
"Mono" class kappa(s,u) <= kappa(s^j,u) for u_j != s_j (= mixtures of partitions of the cube into star-shaped cells, sigma(s)=centre of the cell): comparison property holds with C=1, but the constant of the class goes down with rho (.40 for rho=.01, .31 for rho=.001, n=2), so it is not enough. Single-pass kernels (every coordinate may flip once at a uniform random time) fail too. Next test: rates lambda_j^sigma(s_{!=j}) that may depend on the edge (stronger statement E_n^*).

## N29 [new method] KKM / Kakutani on the simplex of edge flows
T (edge version, constant C): find g:E->[0,inf), g!=0, such that EVERY label s has kappa_s>=0 with sum kappa_s sigma_j lambda_j = s_j g_j(s_{!=j}) and sum kappa_s lambda_j <= C g_j for all j. This gives (T) with w>=1/C.
If label s is infeasible at g there is (D,v), v>=0: sum_i g_i (s_i D_i - C v_i) > 0 and, for all sigma, sum_i lambda_i^sigma (sigma_i D_i - v_i) <= 0. A sum of such vectors with |D_i|>=v_i for all i is a contradiction.
(a) [proved] n=2: C=3 works. (KKM gives g with one certified endpoint on every edge; compare g_1(++) and g_1(+-).)
(b) [proved, all n] TROPICAL version (rates M^{-l}, M->inf, n fixed): KKM gives g such that every edge is "missing" at one endpoint, i.e. no sigma with sigma_j=s_j fires j first at s. Take for each type j the edge e_j with minimal g, missing at s^(j), and sigma_j := s^(j)_j. The coordinate j maximising lambda_j^sigma / min g_j is fired by sigma at s^(j): contradiction. Hence no dimension-free obstruction of tropical type.
(c) In the real case a certificate can have many positive coordinates; edges e_1..e_n (one per direction) form a FOREST, so even/odd labels have consistent signs. Remaining obstruction: a "monotone path" of patterns where the fired types always sit at the threshold (rotation-like).
(d) At the optimal constant C*: the numbers g_e z_j(s), z_j=s_jD_j-C*v_j, form a CIRCULATION on the cube graph (z_j(s)=-z_j(s^j), sum_i g_i z_i(s)=0).

## N30 THEOREM (one coordinate at a time) [PROVED, all n, constant 3]
Let lambda_j^sigma>0 (sigma in {-1,1}^n). There is g:E->(0,inf) such that for EVERY label s and EVERY j there is a measure kappa>=0 on {-1,1}^n with
 s_j sum kappa sigma_j lambda_j = g_j(s_{!=j}), sum kappa lambda_j <= 3 g_j, and for i != j: |sum kappa sigma_i lambda_i| <= g_i(s_{!=i}), sum kappa lambda_i <= 3 g_i.
Proof. For g in the simplex of E let g in C_e if some endpoint s of e (type j) has (D,v), v>=0, with s_iD_i<=v_i (i != j), sum_i g_i(s)(s_iD_i-3v_i)>0 and (3): sum_i lambda_i^tau(tau_iD_i-v_i)<=0 for all tau. By Farkas, if the theorem fails for g then g lies in some C_e; z_i:=s_iD_i-3v_i<=-2v_i<=0 for i!=j forces g_e>0 (KKM condition; for g on the boundary, g!=0, some label has g_i=0<g_j, then kappa=0 is forced, so g is in some C_e). The C_e are relatively open. KKM: some g>0 lies in all C_e. Take for each j an edge e_j of type j with minimal g (value m_j), its certificate (D^j,v^j) at s^(j), sigma_j:=s^(j)_j, Z_ij:=sigma_iD_i^j-v_i^j. Then Z_jj>=z_j^j, Z_ij>=z_i^j (both signs, because s_iD_i<=v_i), and m_j z_j^j > sum_{i!=j} g_i|z_i^j| >= sum_{i!=j} m_i|z_i^j|. So (m_iZ_ij) dominates a strictly column-diagonally dominant Z-matrix, hence there is omega>=0 with Z omega>0; summing (3) with tau=sigma and weights omega gives sum_i lambda_i^sigma (Z omega)_i <=0, contradiction. QED
What is missing for (T): serve all coordinates j of a label with ONE measure (sums over j). Remaining obstruction: certificates with many positive coordinates with conflicting signs at edges with equal minimal g. If each type has only one minimal edge (forest) weights omega in {1,1/5} on the vertices remove the conflicts and (T) follows.

## N31 [reformulations]
(a) HAT FORM of (T): players 1..n, player i sees s_{!=i} and announces a number g_i(s_{!=i}) (strategies fixed in advance). Then there is a law nu of the hats s in {-1,1}^n with |E_nu[s_i - g_i(s_{!=i})]| >= 1/2 for EVERY player. (S_n): the uniform law is a mixture of such laws. Product laws nu are not enough for n >= C/w (block version of the classical hat guessing strategy "sum = i mod q"), but in the mean field block model Brouwer + rounding inside the blocks gives w>=1/2.
(b) PURE FORM. If (T) fails with constant C there are amplitudes x_i(s)>=0 (hole of coordinate i at label s), x_i(s)x_i(s^i)=0, such that for all s,sigma: sum_i lambda_i^sigma sigma_i s_i G_i(s) <= 2 sum_i lambda_i^sigma x_i(s), G_i(s) comparable to C x_i(s^i).
(c) [PROVED] If every label has one hole and one gain (functional graph), this is impossible for C>3: along the path s_0 -> s_1 -> ... (flip the hole), on the window between two consecutive visits of the same type k, take sigma = last label; then the amplitude has grown by a factor ((C-1)/2)^length > 1, impossible on a cycle.

## N32 [new, numerics very precise] A sharp ordering statement for Markov kernels = the special case f = I - W of linear (T)
Linear (T) for f=I-W (W stochastic, W_ii=0) says: there is xi:[n]->[-1,1] with |xi_i-(W xi)_i| >= c for all i ("a bounded function which is nowhere almost harmonic"). It follows (greedy colouring in increasing order) from
(MO): the states can be ordered such that from EVERY state the expected length R_i of the initial increasing run of the chain is <= M.
Numerics n=3..7: sup_W min_order max_i R_i = 1.2499, 1.3687, 1.4347, 1.472, 1.478, attained at the UNIFORM kernel, whose value is (1+1/(n-1))^(n-1)-1 (= 1.25, 1.370, 1.441, 1.488, 1.522) < e-1. So (MO) seems true with M=e-1, sharp. A proof should come from an averaging / fixed point argument in which the uniform kernel is extremal.

## N33 [PROVED] Ordering lemma and Theorem M (bounded rows)
LEMMA O. Let w_ij>=0 (i!=j), r=max_i sum_j w_ij. Then {1..n} can be ordered such that the numbers u_i=1+sum_{j above i} w_ij u_j satisfy u_i <= (1+r/(n-1))^(n-1) < e^r for ALL i. (Sharp: uniform kernel. This proves (MO) of N32 with e-1.)
Proof. Greedy from the top: if U is already placed, place next the i outside U with the smallest 1+sum_{j in U}w_ij u_j. The values u^(0)=1<=u^(1)<=... are nondecreasing. Let b be the last element, w_l its weight to the l-th placed one, y_k=1+sum_{l<k}w_l u^(l). As b was a candidate at every step, u^(k)<=y_k, so y_{k+1}=y_k+w_k u^(k)<=y_k(1+w_k), and u_b=y_{n-1}<=prod(1+w_l)<=(1+r/(n-1))^(n-1). QED
THEOREM M. f real n x n, f_ii=1, sum_{j!=i}|f_ij|<=r. For every z in R^n there is x with |x_i|<=e^r and |z_i+(fx)_i|>=1 for all i.
Proof. u from Lemma O with w=|f_ij|; choose signs chi_i from the bottom to the top with chi_i(z_i+sum_{j below i}f_ij chi_j u_j)>=0; x=chi u. Then chi_i(z+fx)_i>=u_i-sum_{j above i}|f_ij|u_j=1. QED (f=I-W: bounded function nowhere almost harmonic, constant 1/e.)
NONLINEAR VERSION. F:{-1,1}^n->R^n, F_i=s_i+h_i(s_{!=i}), sum_{j!=i} max_s|F_i(s)-F_i(s^j)|/2 <= r for all i. Then a PRODUCT measure mu has |E_mu F_i|>=e^{-r} for all i (same proof with the multi-affine extension, x=chi u/max u).
## N34 [PROVED] Theorem C (bounded columns)
F as above with sum_i |F_i(s)-F_i(s^j)| <= Gamma for all s,j (Gamma>=2). Then the Gibbs law nu ~ exp(eta<F(s),tau>), eta=1/Gamma, tau = maximiser of ln E_s exp(eta<F(s),tau>) over {-1,1}^n, has tau_j E_nu F_j >= c/Gamma for all j.
Proof. Maximality: E_nu exp(-2 eta tau_j F_j)<=1, so tau_j E_nu F_j >= c' eta E_nu min(F_j^2,|F_j|/eta); odds nu(s)/nu(s^j)<=e^{eta Gamma}=e, and |F_j(s)-F_j(s^j)|=2, so E_nu min(F_j^2,1)>=1/(1+e).
Consequence for FD-Q3: if K (weight a) has a lift F:{-1,1}^m->lam K, F_j=a_js_j+h_j, whose normalised influences are bounded in l^1 by rows (r) or by columns (Gamma), then L_a(K)<=lam e^r resp. C lam Gamma, independent of m.

## N35 [plan; most promising] FD-Q3 for K-convex spaces of COTYPE 2 (no logarithm)
X=(R^m,||.||_K). (1) [proved] If X is K-convex with constant kappa then for every weight b there is a LINEAR f_b:R^m->R^m with (f_b)_jj=b_j and f_b([-1,1]^m) in (kappa/c')|b|K, c'=c^2/32 (Hahn-Banach: test y:{-1,1}^m->R^m with E eps_j y_i=0 for i!=j; the Rademacher projection of y is eps o d, d_j=E eps_j y_j, and E h_K(eps o d)>=c'|d|).
(2) cotype 2: operators from l_inf^m into X are 2-summing (Maurey), Pietsch: ||f_b x||_K <= P (sum mu_j x_j^2)^{1/2}, sum mu_j=1, P<=C(q) kappa|b|/c'.
(3) needed: WEIGHTED NONSYMMETRIC BANG LEMMA: A with unit diagonal, mu a probability: there is x with sum mu_j x_j^2 <= C and |(Ax)_i|>=1 for all i. Sufficient: W with AW symmetric, diag(AW)>=1, W^T D_mu W <= Delta diagonal, tr Delta <= C (then x=W eps, eps = maximiser of <AW eps,eps>). Being tested/proved now.

## N36 THEOREM (type 2) [PROVED on paper 10:20 PT, to be written up]
If d(K)>=c and the norm h_K (= dual norm of the space with unit ball K) has Gaussian type 2 constant tau, then L(K) <= 4 tau/c'^2, c'=c^2/32: NO dependence on m, all a, also with shifts.
Lemma B (nonsymmetric Bang lemma with weights). A real n x n, A_ii>=1, a>=0, m in R^n: there is y, |y|_2<=|a|_2, |(Ay)_i-m_i|>=a_i for all i. Proof: minimise ||Theta A||_{S1}-(1-e) sum theta_i over prod theta_i=1; Lagrange: (AU)_ii>=1-e, Theta A U=H symmetric >=0, U orthogonal; Bang's sign choice for H; y=U(eps o a).
Step 2: for beta in the simplex and D_beta=sum alpha_l y_l (x) x_l, |y_l|=1, h_K(x_l)=1, nu=sum alpha_l: random signs + CLT give a Gaussian pair (S,Z), E h_K(S)<=tau, E[S|Z] ~ nu^{-1} D_beta M^{-1/2} g, M=E y y^T, tr M=1; spectral cut (P_E<=M/lambda => (P_E)_jj<=1/lambda) and E h_K(d o g)>=c'|d| give tau>=nu^{-1} c'^2/4. So nu(D_beta: X_K->l_2)>=c'^2/(4 tau).
Step 3: trace duality + minimax: T:l_2^m->X_K, ||T||<=4tau/c'^2, T_jj>=1 for all j. Step 4: Lemma B with A=T.
Corollaries: h_K = norm of a subspace of L_p, 2<=p<inf: L<=C c^{-4} sqrt p; K with 2N vertices (N>=2): L<=C c^{-4} sqrt(ln N).
10:10 PT: Lemma B checked numerically (3000 random matrices, n<=8, weights and shifts). Known classes compared: UMD (Theorem A of target 7, bound C beta^2 c^{-4}), lattices of cotype 2, duals of C*-algebras. "h_K of type 2" is not covered (non-reflexive spaces of type 2 exist: James). Infinite systems: blocks B_k with |a_{B_k}|<=4^{-(k-1)}, T^(k): l_2(B_k)->X, Lemma B with weights 4^k: works in X itself, no reflexivity. Now writing constructor.md.

## N37 (10:19 PT) Report complete
constructor.md is complete (sections 1-7), blind_statements.md written. Self-audit while rereading: (i) the remark "cube K = m^{-1/2}[-1,1]^m has L(K) = 1" was wrong (L = m^{1/2}, d = m^{-1/2}); replaced by the trigonometric system in L^infinity: there d >= .6 and L <= C (Nazarov), but every linear T as in Theorem 3 has norm >= m^{1/2}/4. So for general K the operator has to be replaced by something nonlinear in a. (ii) constant of Lemma 1 now c^2/40.2, so 4*40.2^2 = 6464.2 < 6724 and the lift from the quotient is strict. (iii) n = 5 searches for (E_n) finished: .5500 (rho=.1), .5050 (rho=.01), equal to the n = 1 values.

## N38 (10:28 PT) NEW IDEA: the dual of (T) by STOKES (bodies with prescribed normals)
Let p^sigma (sigma in V={-1,1}^n) be certificates: <n^sigma,F(s)> < w for all s, n^sigma = sigma o p^sigma, |n^sigma|_1=1. Let Omega in R^n be any body whose outer normals are (a.e.) positive multiples of vectors n^sigma. For a function phi(y_{!=i}) not depending on y_i: int_{dOmega} n_i phi dS = 0 (Stokes). Take s(y)=sign(y-t), y in dOmega: the terms h_i(s_{!=i}) cancel EXACTLY and
   2 sum_i vol(Omega cap {y_i=t_i}) = int_{dOmega} sum_i n_iF_i(s(y)) dS < w int_{dOmega}|n|_1 dS = 2w sum_i vol(P_{e_i^perp} Omega).
So  w > sum_i vol(Omega cap {y_i=t_i}) / sum_i vol(P_i Omega)  for every Omega with normals in {n^sigma} and every t.
(T) follows from the GEOMETRIC CLAIM: for every choice of one vector n^sigma in each open orthant there is a (convex) body with these normals whose coordinate sections are comparable with its coordinate projections (in the sum over i). n=2, rotated square: ratio 1/(max(c,s)(c+s)) >= 2/(1+sqrt2) = .8284 = p_2, the exact constant of (T) for n=2!

## N39 (10:44 PT) Geometric claim: numerics and canonical bodies
Symmetric case (K=-K, so p^{-sigma}=p^sigma), Omega_c={y: |<n^sigma,y>|<=c_sigma}, S_i=vol(Omega cap {y_i=0}), P_i=vol of the projection along e_i, r_i=S_i/P_i. Need sum S_i >= w_0 sum P_i.
Adversarial search over fans with the BEST heights: minimum .8284 (n=2), .7504 (n=3) = p_n, i.e. the geometric couplings reach the exact constant of (T). So GC looks true with constant p_n (-> 1/2).
Canonical heights: (b*) min vol(Omega_b)/prod b_i, c_sigma=sum p_i^sigma b_i: critical equation: mean chord in direction e_i = 2b_i; worst ratio about .55 (n=3). (U) MIN OVER c OF vol(Omega_c)/vol(M_c), M_c = intersection of all sign images of Omega_c (unconditional core): critical equation: surface measures satisfy Sym(S_Omega)/vol(Omega)=S_M/vol(M); for the worst fans (n=3) all r_i >= .73. U looks like the right functional.
KEY REMARK (all orthants are used here): Omega_{I_i}={y: <n^sigma,y> <= p_i^sigma} lies in {|y_i|<=1}: take sigma=sign(y).

## N40 (10:56 PT) Geometric claim: more facts
(a) Extremal fan n=3 (ratio 3/4 = p_3): normals (e_i+e_j)/2 (after sign changes), Omega = {|y_i+y_j| <= 1}: sections 3, projections 4. n=2: best heights are c=p_1 or c=p_2 (bodies Omega_{I_1}, Omega_{I_2}).
(b) The canonical choices decay in adversarial tests: b* .83, .54, <=.32 (n=2,3,4); U: .83, .61, <=.50. Best heights: .8284, .7504.
(c) Structure: z_k^+-=b_k-+y_k, cone C={z in R^{2n}: sum_k p_k^sigma z_k^{sigma_k} >= 0 for all sigma} contains the positive orthant, and every (y,b) in C has some k with |y_k|<=b_k (all orthants). F(b)=vol(Omega_b): F^{1/n} concave, dF/db_i=2P_i, lowering b_i by s = erosion by the segment s[-e_i,e_i], sum b_iP_i = nF/2.
(d) For FD-Q3 (lifts for all weights a') it is enough to find b with sum a_iP_i <= C (sum S_i^2)^{1/2}. If w_i(Omega_b)=F/S_i <= 2K b_i for all i and b>=a, then sum a_iP_i <= K|b|(sum S_i^2)^{1/2}. The union bound (every y in Omega_b lies in some plank |y_k|<=b_k) gives only (sum S_i^2)^{1/2} >= F/(2|b|), a factor n too small.
