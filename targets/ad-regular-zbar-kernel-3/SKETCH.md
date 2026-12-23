Curated by Paata Ivanisvili

# N053, fifth attack (constructor with fresh eyes): sketch of ideas

Started 04:25 PT, 22 December 2026. K(z) = conj(z)/z^2, u = K*nu - lambda, C = (1/z)*nu, E = supp nu, Omega = complement of E, d(z) = dist(z,E).

## Structure found so far (all formal, to be proved)

S1. Dual numbers. With j^2=0 one has 1/(z - j conj z) = 1/z + j K(z). So W = C + j u is ONE Cauchy transform, for the operator dbar + j d and the coordinate zeta = z - j conj z.
Powers of W give a law of every order: j-part of (dbar + j d) e^{tW} = pi t [mean of t u e^{tC} on nu]. The known laws (reflectionless; h) are the orders t^2, t^3.

S2. Holomorphic form. On Omega u = -(conj(z) C' + g'), with g = -(1/z)*(conj(w) nu) holomorphic on Omega. "All densities constant" is the statement
   (L)   closed curves Gamma in Omega:  int_Gamma e^{tC} (g' + gamma(t)) dz = 0   for all t,
with ONE function gamma(t) = gamma_1 t + ... (gamma_1 = -pi^2 h_0/3). For a horizontal line of density 1: gamma = pi cot(pi t) - 1/t.
Both integrals int e^{tC}dz, int e^{tC}g'dz are entire in t, so gamma is meromorphic in the plane.

S3. Better Theorem C (to be proved). Let g^{(m)}_Q be the coefficient of order m of gamma, computed on a cube Q. The drift of g^{(m)} from a cube to its children only contains increments of lower orders. This should give sum E|Delta g^{(m)}|^2 <= C_m(1+V^{1-2^{-m}}), still sublinear in V. So a non-flat blow-up limit exists for which ALL gamma_m are constant.

S4. The function S_c = -(g'+c)/C' = conj(z) + (u-c)/C'. u is bounded on Omega. If C' has its natural size 1/d near E, then S_c = conj(z) + O(d). Poles only at the critical points p of C with u(p) != c.
If there are no poles, S_c is continuous across E, hence holomorphic (sets of finite length are removable for continuous functions), S_c = conj(w) on E, and E lies on an analytic curve.

S5. Large t (saddle points): (L) gives u(p) = c_a and S_{c_a}'(p) = sigma_a at every critical point p of C that dominates some curve Gamma in a direction of type a; c_a, sigma_a are the coefficients of gamma at infinity.
If gamma has no pole, there is one type, c = 0, sigma = 0: then S' = 0 at points accumulating at E, S is constant, contradiction. So: no pole => no uniformly non-flat example.

## Open in this plan
(a) gamma with poles (this contains the line type gamma = pi cot(pi t) - 1/t and non-flat measures with flat limits);
(b) the rigorous version of S3 and of the saddle point argument.

## 05:40 PT: the pole case (heuristic chain, each arrow still to be proved)

P1. Lattices of equal point masses and periodic rows satisfy (L) (all cells are equivalent). So (L) alone does not force a line; one needs AD-regularity (no isolated cells, accumulation at all scales).
P2. gamma = G_Gamma/(t P_Gamma) for all closed curves Gamma in Omega; P_Gamma, G_Gamma entire of exponential type. If t_0 is a pole, P_Gamma(t_0) = 0 for ALL Gamma.
P3. For a critical point p of C and a direction phi: p dominates a curve Gamma for phi iff the two low sectors at p are connected in {Re(e^{i phi}C) < Re(e^{i phi}C(p))}. By planar topology not for phi and phi+pi together. So there are at most two types, with half-circles of directions, and one direction phi_0 where all types change.
P4. Two types: at phi_0 every critical point should lie on a closed curve Gamma_p on which Re(e^{i phi_0}C) is constant (a "perfect" cell, P_Gamma = nu(Q) e^{tv} W(t)).
P5. Leaves of rho = Re(e^{i phi_0}C): no regular leaf is closed. In a perfect cell remove the maximal perfect subcells and glue their boundary arcs: C becomes a univalent coordinate onto a vertical strip, the rest of E in this region is one point w, and curves around w have images of unbounded diameter; but osc C = O(1) on a good curve at every scale. Contradiction.

New consequence in the two-type case (independent of P4, P5): N = (g'+c_a)(g'+c_b)/C' is holomorphic on Omega, so the function
   L(z) = int ((conj z - conj w)/(z-w))^2 dnu(w)   is AFFINE in z, conj z on E, and the kernel conj(z)^2/z^3 is also bounded and reflectionless on nu.

What is needed besides: treatment of nu with flat scaling limits (then gamma = pi cot(pi t) - 1/t after normalization).

## 06:00 PT: corrections and leads

C1. (L) for closed curves is vacuous for a line (Omega is disconnected). The right general formulation is distributional:
   (*)  dbar((u - gamma(t)) e^{tC}) + (1/t) d e^{tC} = 0,   gamma(t) = gamma_1 t + gamma_2 t^2 + ...
   On a rectifiable part (density theta, direction alpha) t gamma(t) = e^{-2i alpha}(s cot s - 1), s = pi theta e^{-i alpha} t. So "all orders constant" fixes theta and the direction (mod pi), not only theta^2 e^{-4i alpha}.
C2. Idea (1) of the task (positive permutation sums): for aK + b conj K the permutation sum is <= 0 at the equilateral triangle, and exactly 0 there for Re K. Gram and triangle constraints alone cannot give a contradiction, since the disc (area measure, not AD-regular) satisfies all of them.
C3. Lead: K is the kernel of bounded bianalytic functions (u = K*mu solves dbar^2 u = 0 off E). Mazalov, Math. Notes 103 (2018) 672-677; Anal. Math. Phys. 2018. No theorem found that settles AD-regular purely unrectifiable sets.
C4. Numerical sanity checks of the n-point identity, of the symbol of a line, of the period formula and of K*sigma = C + 2iyC' on the real line: code_A/checks.py, errors 1e-13 or smaller.

## New plan for the full answer (heuristic, to be proved step by step)

N1. Pole and integrability: if t_0 is a pole of gamma and e^{t_0 C} is in L^1_loc, then (*) at t_0 gives dbar e^{t_0 C} = 0, C = (1/t_0) log(entire) + step function, and for the line type E is a line. (Rigorous. In particular: C bounded => line.)
N2. Uniformly non-flat E (no flat limit at any point/scale) => E uniformly disconnected (compactness), |C'| ~ 1/d off the critical points. Then for a cycle Gamma in Omega the Borel transform B(w) = int_Gamma dz/(w - C(z)) continues analytically along every path of the w-plane; the only singularities are the critical values C(p), of type (w-C(p))^{-1/2}.
N3. If gamma has no pole then gamma = 0 (Liouville), all visible critical points have g'(p) = 0, S = -g'/C' is holomorphic, S = conj(z)+O(d), so S is entire and affine: contradiction.
N4. LINE TYPE gamma = pi cot(pi t) - 1/t (this is forced as soon as one limit is flat). Two critical points p_a, p_b (C(p_a)-C(p_b) = 2 pi i up to sign) on closed curves Gamma_0 in {Re C <= c}, Gamma_pi in {Re C >= c}. Zeros of P_Gamma at ALL positive and ALL negative integers fix the phases of the saddle contributions:
   Gamma_0 passes p_a and p_b in opposite directions, Gamma_pi too. Then the intersection number of Gamma_0 and Gamma_pi is +2, impossible in the plane. So no critical points; then B is entire, B = 0, nu(inside Gamma) = 0. So there are NO cycles in Omega around mass.
   Consequence: every component of E is unbounded; E is a union of continua with horizontal tangents a.e., so horizontal half-lines and lines; Theorem D => line.
N5. Remaining for a full proof: rigorous N4 when parts of E are flat (|C'| << 1/d there); the two-type case in N2 for gamma not of line type.

## KEY (line type, gamma = pi cot(pi t) - 1/t): a hidden positive quantity

(L) at the poles t = n (all n in Z, n != 0): F^n dz is exact on Omega, F = e^C. So H_n' = F^n with H_n single valued, for POSITIVE and NEGATIVE n.
   f_n := e^{2 i n Im C} = F^n * conj(F^{-n}) = (dH_n/dz) * conj(dH_{-n}/dz),   |f_n| = 1.
   Stokes:  int_W f_n dA = (i/2) int_{bd W} H_n d conj(H_{-n}).   Near E nothing is lost: on a cell of size s, |H_n - const| <= s e^{n Re V}, |dH_{-n}| <= e^{-n Re V}|dz|: product s^2; number of cells C/s; total O(s) -> 0.
   But every critical point p of C gives int f_n the POSITIVE stationary phase term (pi/n) |C''(p)|^{-1} e^{2 i n Im C(p)}  (log singularity with positive coefficient in the density of Im C).
   Take W = {Re C > c} inside a good curve Gamma, c > max_Gamma Re C: the boundary terms are O(n^{-2}). So no critical points in W.
   On the other hand: no critical points in W => C : W -> {Re w > c} is a covering => W = horoball at one point x of E, C univalent on W, contradiction with osc C = O(1) on good curves around x at all scales.
   So: line type + uniformly non-flat is impossible (rigorous up to details).
TODO: (i) line type with flat parts; (ii) uniformly non-flat with other gamma (two types: use zeros of P for both half axes; one type: gamma = 0).

## 07:25 PT: a clean derivation of the positive identity for ALL AD-regular nu of line type

For |t| small Phi_t in W^{1,2}_loc(C): dbar Phi_t = e^{tC}, d Phi_t = -t(u-gamma(t))e^{tC}. Jacobian identity, phi a cut-off with d phi supported off E (or on good curves where C is bounded):
 (J)  int phi e^{tC + s conj C} [1 - t s (u-gamma(t))(conj u - gamma(s))] dA = B(t,s) := boundary integral of Phi_t, conj Phi_{conj s} over supp d phi.
Left side converges and is holomorphic for |t + conj s| < t_1 (u is bounded!), a connected neighbourhood of the whole antidiagonal s = -conj t; right side is meromorphic in C^2. So (J) holds near (n,-n) for every n. Multiply by (t-n)(s+n), let (t,s) -> (n,-n):
 (J_n)  int phi e^{2 i n Im C} dA = -(i/2) int H_n d phi ^ d conj(H_{-n}),  n in Z\{0}.
No geometric assumption on E besides AD-regularity.
Singular set Sigma := points of E near which F = e^C is not holomorphic. x in Sigma => e^{C}, e^{-C} not in L^1(B(x,r)) for all r. Outside Sigma, E is locally one horizontal segment of density 1. Sigma empty => E = line.
Missing for line type with flat parts: a robust version of "no critical points in {Re C > c}" + "horoball" near Sigma when E has flat pieces and debris at all scales (epsilon-regularity near flat points).

## Uniformly non-flat case, general gamma: what positivity gives

(J')  forms e^{tC}(g'+gamma(t))dz are exact on Omega (X_t' = t e^{tC}(g'+gamma(t))). For t+conj(s) = 0 (or Re((t+conj s)C) bounded above on the region) E is negligible, so
      int_W e^{2 i Im(tC)} (g'+gamma(t)) conj(g'+gamma(-t)) dA = boundary term.
Deep points: choose z_i -> E with Re(e^{i phi}C(z_i)) -> +infinity and blow up at z_i. In the limit EVERY critical point p lies in a region W = {Re(e^{i phi}C) > c}, so
      sum over p with the same critical value of |C''(p)|^{-1}(u(p)-a) conj(u(p)-b) = 0,   a = lim gamma(r e^{i phi}), b = lim gamma(-r e^{i phi}).
* a = b (in particular gamma = 0): u(p) = a at all critical points, S_a = conj(z) + (u-a)/C' is holomorphic, conj(z)+O(d): entire, affine, E in a line. Contradiction. RIGOROUS PLAN, short.
* line type (gamma odd, poles at all nonzero integers): (J_n) => no critical points at all => contradiction. RIGOROUS PLAN, short.
* two types a != b not of line type ("Bessel type", for example poles at +-(k-1/4)q): positivity only gives pairs p_a, p_b with C(p_a)-C(p_b) = i h and equal weights. NOT excluded so far. (This is the remaining gap in the uniformly non-flat case.)
Further exact relations: int_Gamma X_t dX_s = 0 for |t+s| small, all cycles Gamma (bilinear period relations).
General fact for uniformly non-flat E: 1/C' and S_c extend continuously to E up to discrete poles; 1/C'(z) = affine + sum_p 1/(C''(p)(z-p)), and it vanishes on E.

## NEW MAIN IDEA (07:50 PT): moment conditions + Wermer's theorem on curves bounding holomorphic chains

Set-up: P_Gamma(t) = int_Gamma e^{tC}dz; Phi_t(z;zeta) = X_t(z) + zeta e^{tC(z)}, X_t' = t e^{tC}(g'+gamma(t)); Phi_t(z) = Phi_t(z; conj z) is the W^{1,p} function (|t| small).
CORRECTION: X_t alone does NOT have small oscillation on small cells (g' ~ |z|/d). Small oscillation O(s e^{Re tV}) holds for Phi_t(.;conj x) near x, and for the residues at poles: H_n = int e^{t_n C}dz. So (J') and the relation int X_t dX_s = 0 are wrong in general; (J), (J_n) are right.
Multilinear formula (small t, then all t by meromorphic continuation, Gamma fixed):
   int_Gamma Phi_t^a dPhi_s = sum over b < a of kappa * int Phi_t(w)^b (zeta - conj w)^{a-b} dP^{(a-b)t+s}(w),
   kappa(s; t,...,t) involves gamma(s), gamma(t), gamma(T), each term with a pole in ONE variable only.
Consequences:
(W1) line type: int_Gamma H_1^a F^n dz = 0 for all a >= 0, n >= 1, all cycles Gamma in Omega (F = e^C, H_1' = F).
     So the closed curve z -> (F(z),H_1(z)), z in Gamma, satisfies all polynomial moment conditions in C^2, hence bounds a holomorphic 1-chain V (Wermer; Harvey-Lawson).
     By unique continuation (F,H_1)(Omega inside Gamma) stays in V, so |F| <= max_Gamma |F| inside Gamma: Re C is bounded above there, e^{C} in L^infty, N1 => contradiction.
     (Exception: (F,H_1) not generically injective <=> nu invariant under a translation; treat separately.)
     => line type: no cycle around mass, for EVERY AD-regular nu. => all components of E unbounded => horizontal half-lines/lines => line.
(W2) gamma = 0: kappa = 0, all multilinear periods of {X_t} vanish; same argument => C bounded except near finitely many points => contradiction.
(W3) gamma with two poles: need all int H_1^a H_2^b dH_2 = 0; then the same argument.
OPEN: uniformly non-flat, gamma not 0 and with at most one pole.

## MOMENT METHOD (line type gamma = pi cot(pi t) - 1/t). Replaces Wermer; much simpler.

Notation: H_0 = z, H_n = int F^n dz (n != 0), F = e^C; J(n_1..n_k; m) = int_Gamma H_{n_1}...H_{n_k} dH_m. Goal: all J = 0.
(P) An additive holomorphic period D_Q(s), analytic in s, with |D_Q(s)| <= C s_Q^k |e^{(s+sigma)V_Q}|, k >= 2, for all small cells, vanishes: for s near -sigma the sum over cells is <= C sum s_Q^{k-0} -> 0; then analyticity in s.
(R) Formal Stokes F^n dz ^ dPhi_s = dz ^ dPhi_{s+n} gives, by induction on k with (P),
      sum_{B subset S} (-1)^{|B|} int z^{|B|} prod_{j not in B} H_{n_j} dPhi_{s+n_B} = 0   for all s.
    Residue at s = m (Phi_s has residue m H_m):   m J(S;m) depends only on the total weight N = sum n_j + m:  m J(S;m) = g_N := N int z^k dH_N.
(E) Exactness of d(H_{m_0}...H_{m_k}):  sum_i J(others; m_i) = 0, so g_N * sum_i 1/m_i = 0 for all nonzero m_i with sum N. Choose sum 1/m_i != 0: g_N = 0.
=> int_Gamma z^k F^n dz = 0 for all k >= 0, n != 0. So F and 1/F extend holomorphically from Gamma to the inside of Gamma, C = log F extends, nu(inside Gamma) = 0. CONTRADICTION for every cycle Gamma around mass.
Status: k = 0,1,2 for EVERY AD-regular nu (by continuation from small parameters, two- and three-linear Stokes); all k if E has good curves at all points and scales (uniformly non-flat limit).
gamma = 0: all kappa vanish; same method with X_t.
STILL OPEN: (iii) uniformly non-flat, gamma not constant, at most one pole; (iv) all k for general E of line type.
Periodic rows of line type: only (J_1) and k = 1 are needed: int over a period of (1 - cos 2 Im C) dA = 0 => line. Rigorous and short.

## POLE THEOREM (rigorous, short, every AD-regular nu, no geometric assumption)  [supersedes the moment algebra above; the recursion (R)+(E) there had a gap for k >= 2]

Hyp.: dbar((u-gamma(t))e^{tC}) + (1/t) d e^{tC} = 0 for small t. Let N != 0 be a pole of gamma (order m).
(1) GOOD CIRCLES. For every n there is C_n: for all x in E, sigma > 0, most r in [sigma,1.4 sigma]: int_{bd B(x,r)} e^{n|C-V(x,sigma)|}|dz| <= C_n sigma. (Means of C over dyadic cubes = martingale with bounded increments; Azuma; the stopping cubes have small total length; a circle that avoids them has |C-V| <= K + kappa log(sigma/d).) Circles may cross E.
(2) dPhi_t = e^{tC} d conj z - t(u-gamma(t))e^{tC}dz has zero periods on closed curves made of good arcs, for small t, hence for all t (meromorphic). At t -> N: int F_N dz = 0, F_N = e^{NC}.
(3) Induction: if int z^{k-1}F_N dz = 0 on all good closed curves, G = int z^{k-1}F_N dz is single valued and G dPhi_s - (z^k/k) dPhi_{s+N} is closed. Its period D(s) is O(sigma^2 |e^{(s+N)V}|) on a cell of size sigma, C/sigma cells => D(s) = 0 for s near -N => D = 0 for all s. At s -> 0: Phi_s is regular, Phi_{s+N} has a pole with coefficient ~ int F_N dz => int z^k F_N dz = 0.
(4) So F_N = e^{NC} is entire; C = (log F_N + 2 pi i n)/N, n integer valued, dbar n = (N/2i) nu, so n depends on one variable only: supp nu = parallel segments off a discrete set; Theorem D => nu = D H^1|_L.
CONSEQUENCE: a non-flat nu with all densities constant has gamma ENTIRE, so no flat limit at any point/scale: nu is UNIFORMLY NON-FLAT.
MAIN THEOREM (target): T_K bounded, mu AD-regular, not UR => mu has a uniformly non-flat blow-up limit.
Remaining: uniformly non-flat nu with gamma entire. gamma = 0 excluded (positivity + deep points). gamma entire, not 0: OPEN; excluded if critical values of C are simple.
