Curated by Paata Ivanisvili

# Largeness up to a logarithm for every Banach space (N141, N142) — constructor A

Started 22 December 2026, 01:30 PT; this version 03:50 PT.

**Status: PARTIAL for N141 and N142 (general theorem for every Banach space, with a logarithmic loss); the statements below are PROVED.**
What is proved: the dual condition (D) of N141, and therefore also uniform finite largeness (the hypothesis of N142), implies for EVERY Banach space X and every Bessel system that the coefficient problem |F_j| >= a_j is
solvable in X with a uniform bound for all (a_j) with sum a_j^2 (ln(e/a_j))^gamma <= 1, gamma depending only on the constant in (D). In dimension m this gives L(K) <= C(c) (ln em)^{gamma/2} for all bodies with d(K) >= c.
Not claimed: the same for all square-summable (a_j) (this is N141/N142 itself). In addition: finite largeness that comes from Bang's method passes to infinite systems (Theorem 5), and the Bessel inequality cannot be
dropped in N142 (Proposition 6).

## 1. Setting and claims

E = R or C; J finite or countable; X a Banach space over E with bounded functionals x_j* and the Bessel inequality
(B)  sum_j |x_j*(f)|^2 <= ||f||_X^2.   Write f_j = x_j*(f), |f|_2 = (sum |f_j|^2)^{1/2} <= ||f||_X; in particular |f_j| <= ||f||_X.
(In N141/N142: X in L^2(m), ||f||_2 <= ||f||_X, f_j = (f,psi_j), (psi_j) orthonormal or Bessel.)
(D) with constant c in (0,1]: for every finitely supported b >= 0, sum b_j^2 = 1, some f in X, ||f||_X <= 1, has sum b_j |f_j| >= c.
Finitely C-large: for every finite S and a_j >= 0 on S, sum a_j^2 <= 1, some F, ||F||_X <= C, has |F_j| >= a_j on S. This implies (D) with c = 1/C: for b as in (D) take F for a = b on S = supp b; then
sum b_j |F_j| >= 1, and f = F/C works.

**Theorem 1.** For c in (0,1] put rho = 2 + 16/c^2, gamma = 2 ln(rho)/ln(3/2). There is C = C(c) such that: if X satisfies (D) with constant c, a_j in (0,1], sum_j a_j^2 (ln(e/a_j))^gamma <= 1, and z_j in E are arbitrary
numbers, then there is F in X with ||F||_X <= C and |z_j + F_j| >= a_j for all j in J. (z = 0 is the coefficient problem.)

**Corollary 2.** If X is finitely C_0-large (C_0 >= 1), Theorem 1 applies with c = 1/C_0. Hence |F_j| >= a_j for all j is solvable in X for every (a_j) in (0,1]^J with sum a_j^2 (ln(e/a_j))^gamma < oo.

**Corollary 3.** L(K) <= C'(c) (ln(em))^{gamma(c)/2} for every m and every compact convex K = -K in B_2^m with d(K) >= c. (d, L as in the statement file.)

**Corollary 4.** Y of cotype 2 with constant q, ||y_j|| >= 1, ||sum lambda_j y_j|| <= M |lambda|_2, M >= 1. With c = 1/(qM): if a_j in (0,1], sum a_j^2 (ln(e/a_j))^{gamma(c)} <= 1, then some y* in Y*, ||y*|| <= C(c), has
|y*(y_j)| >= a_j for all j.

**Theorem 5.** E = C, J = N. If for some k, beta > 0 and every N there are a reflexive Y_N, 2-uniformly PL-convex with constant k, and T_N : Y_N* -> X, ||T_N|| <= 1, ||T_N* x_j*|| >= beta for j <= N, then X is large, with
||F||_X <= 5/(k beta^2) (the proof gives 3/(k beta^2)).

**Proposition 6.** Without (B) the statement of N142 fails: see the statement file.

Ledger: Theorem 1 [proved], Corollaries 2, 3, 4 [proved], Theorem 5 [proved], Proposition 6 [proved]. No claim is conditional or numerical.

## 2. Proof of Theorem 1

### 2.1 The potential
Fix c in (0,1] and put kappa = c^2/8, rho = 2 + 2/kappa = 2 + 16/c^2. Let phi : [0,oo) -> R be the C^1 function with phi(0) = 0 and
phi'(r) = -r for 0 <= r <= 2,  phi'(r) = -2 + kappa (r-2) for 2 <= r <= rho,  phi'(r) = 0 for r >= rho.
(phi' is continuous: at r = rho, -2 + kappa * 2/kappa = 0.) phi is nonincreasing, and phi = -D on [rho,oo) with D = 2 + (1/2)*2*(2/kappa) = 2 + 2/kappa = rho. So -rho <= phi <= 0.
For x in E put g(x) = phi(|x|).

(2.1) g(x+y) + g(x-y) - 2 g(x) <= kappa |y|^2 for all x, y in E.
Proof. h(t) = g(x+ty) is C^1 with Lipschitz derivative (grad g(x) = phi'(|x|) x/|x| is Lipschitz, and equals -x for |x| <= 2). E is a Euclidean space of dimension 1 or 2. Where |x+ty| is not 2 or rho, h''(t) is the value at y of the Hessian of
the radial function g, whose eigenvalues are phi''(r) in {-1, kappa, 0} and (for E = C) phi'(r)/r <= 0, r = |x+ty|. If y is not 0 this excludes only finitely many t (a line meets a circle in at most two points). So h'' <= kappa |y|^2 except for finitely
many t, h' - kappa |y|^2 t is nonincreasing, h(t) - kappa |y|^2 t^2/2 is concave, and h(1) + h(-1) - 2h(0) <= kappa |y|^2.

(2.2) If |x| <= 1 and |y| <= 1, then g(x+y) + g(x-y) - 2 g(x) = -|y|^2, because g = -|.|^2/2 on the disc of radius 2 (parallelogram identity).

For a family alpha = (alpha_j), alpha_j > 0, sum alpha_j^2 < oo, and V in E^J put Psi_alpha(V) = sum_j alpha_j^2 g(V_j/alpha_j). The series converges absolutely, and -rho sum alpha_j^2 <= Psi_alpha(V) <= 0.

### 2.2 One step
Fix z in E^J (arbitrary numbers). For v in X write V = z + v, V_j = z_j + v_j.

**Lemma A.** Let X satisfy (D) with constant c, v in X, S a finite nonempty subset of {j : |V_j| < alpha_j}, m = sum_S alpha_j^2. There is y in X with ||y||_X <= (c/2) m^{1/2} and Psi_alpha(V+y) <= Psi_alpha(V) - c^4 m/64.
(V+y stands for (V_j + y_j)_j.)
Proof. (D) for b_j = alpha_j m^{-1/2} (j in S), b_j = 0 otherwise, gives f with ||f||_X <= 1, sum_S alpha_j |f_j| >= c m^{1/2}. Put y = (c/2) m^{1/2} f. Then ||y||_X <= (c/2) m^{1/2}, by (B) sum_j |y_j|^2 <= c^2 m/4, and
sum_S alpha_j |y_j| >= c^2 m/2. Let S' = {j in S : |y_j| <= alpha_j}. For j in S\S', alpha_j |y_j| <= |y_j|^2, so sum_{S\S'} alpha_j |y_j| <= c^2 m/4. Hence sum_{S'} alpha_j |y_j| >= c^2 m/4, and by the Cauchy-Schwarz inequality
sum_{S'} |y_j|^2 >= (c^2 m/4)^2 / sum_{S'} alpha_j^2 >= c^4 m/16.
For j in S' both |V_j/alpha_j| < 1 and |y_j/alpha_j| <= 1, so (2.2) applies; for the other j we use (2.1). Therefore
Psi_alpha(V+y) + Psi_alpha(V-y) - 2 Psi_alpha(V) <= - sum_{S'} |y_j|^2 + kappa sum_j |y_j|^2 <= -c^4 m/16 + (c^2/8)(c^2 m/4) = -c^4 m/32.
So for one of the two signs Psi_alpha(V +- y) <= Psi_alpha(V) - c^4 m/64; replace y by -y if necessary. QED

### 2.3 One stage
**Lemma B.** Let v in X, mu >= 0, s > 0, and suppose sum over {j : |V_j| < rho alpha_j} of alpha_j^2 is at most mu. Then there is v' in X with
||v' - v||_X <= 32 sqrt2 rho mu / (c^3 s^{1/2})   and   sum over {j : |V'_j| < alpha_j} of alpha_j^2 <= s   (V' = z + v').
Proof. As g = -rho on {|x| >= rho} and g <= 0, Psi_alpha(V) - (-rho sum_j alpha_j^2) = sum_j alpha_j^2 (g(V_j/alpha_j) + rho) <= rho mu. Start with v^(0) = v. If sum over S_i := {j : |V^(i)_j| < alpha_j} of alpha_j^2 is at most s, stop. Otherwise choose
a finite S in S_i with m_i := sum_S alpha_j^2 > s/2 and apply Lemma A; let v^(i+1) = v^(i) + y. Each step lowers Psi_alpha by at least c^4 m_i/64 >= c^4 s/128, and Psi_alpha >= -rho sum alpha_j^2; so the procedure stops after finitely many steps, and
sum_i m_i <= 64 rho mu/c^4. The total change of v has norm at most
sum_i (c/2) m_i^{1/2} <= (c/2) sum_i m_i (s/2)^{-1/2} <= (c/2) * sqrt2 s^{-1/2} * 64 rho mu/c^4 = 32 sqrt2 rho mu/(c^3 s^{1/2}). QED

### 2.4 The iteration
**Proposition C.** Let X satisfy (D) with constant c, z in E^J, a_j in (0,1]. For j in J let T(j) be the least integer T >= 0 with (24/c) 2^{-(3/2)^T} <= a_j, and suppose
(2.3)  sum_j rho^{2T(j)} a_j^2 <= 1/16.
Then there is F in X with ||F||_X <= 6/c and |z_j + F_j| >= a_j/2 for all j.
Proof. Put A_j = rho^{T(j)} a_j, alpha^(i)_j = rho^{-i} A_j (i = 0,1,2,...), s_i = (1/16)^{(3/2)^i}; so s_0 = 1/16, s_{i+1} = s_i^{3/2}, s_i^{1/4} = 2^{-(3/2)^i}. We construct v_0 = 0, v_1, v_2, ... in X such that, with V^(i) = z + v_i,
(2.4)  N_i := sum over {j : |V^(i)_j| < alpha^(i)_j} of (alpha^(i)_j)^2 <= s_i.
For i = 0 this is (2.3), whatever z is. Given v_i, apply Lemma B with alpha = alpha^(i+1), so that rho alpha = alpha^(i), with mu = rho^{-2} s_i (by (2.4) the sum over {|V^(i)_j| < rho alpha_j} of alpha_j^2 is rho^{-2} N_i <= rho^{-2} s_i) and s = s_{i+1}. We get v_{i+1} with (2.4) and,
since rho >= 16/c^2,
||v_{i+1} - v_i||_X <= 32 sqrt2 rho^{-1} c^{-3} s_i s_i^{-3/4} <= (2 sqrt2/c) s_i^{1/4} <= (3/c) 2^{-(3/2)^i}.
The ratio of consecutive terms of the sequence 2^{-(3/2)^i} is 2^{-(3/2)^i/2} <= 2^{-1/2}, so sum_{l >= i} 2^{-(3/2)^l} <= 2^{-(3/2)^i}/(1 - 2^{-1/2}) <= 4 * 2^{-(3/2)^i}. Hence v_i converges in X to some F, and for every i >= 0
(2.5)  ||F - v_i||_X <= (12/c) 2^{-(3/2)^i};  in particular ||F||_X <= 6/c.
Fix j and let T = T(j). Then alpha^(T)_j = a_j. If |V^(T)_j| < a_j, then by (2.4) a_j^2 <= s_T = (2^{-(3/2)^T})^4 <= (c a_j/24)^4 < a_j^2, a contradiction (a_j <= 1, c <= 1). So |z_j + (v_T)_j| >= a_j. By (2.5) and |f_j| <= ||f||_X,
|F_j - (v_T)_j| <= (12/c) 2^{-(3/2)^T} <= a_j/2. Therefore |z_j + F_j| >= a_j/2. QED

### 2.5 End of the proof of Theorem 1
Bound for T(j). If T = T(j) >= 1, then (24/c) 2^{-(3/2)^{T-1}} > a_j, that is (3/2)^{T-1} < log_2(24/(c a_j)); hence rho^{T} = ((3/2)^T)^{gamma/2} < ((3/2) log_2(24/(c a_j)))^{gamma/2}, because gamma/2 = ln rho/ln(3/2). If T(j) = 0 the same bound
holds since its right side is at least 1. For a_j <= 1, with lambda = log_2(24/c) > 4 > 1/ln 2, log_2(24/(c a_j)) = lambda + ln(1/a_j)/ln 2 <= lambda ln(e/a_j). So
rho^{2T(j)} a_j^2 <= Gamma a_j^2 (ln(e/a_j))^gamma,  Gamma = (3 lambda/2)^gamma.
Consequently (2.3) holds if sum_j a_j^2 (ln(e/a_j))^gamma <= 1/(16 Gamma).
Now let sum_j a_j^2 (ln(e/a_j))^gamma <= 1 and let 0 < eps <= 1/2. Put a'_j = 2 eps a_j in (0,1]. As ln(e/a_j) >= 1, ln(e/a'_j) = ln(e/a_j) + ln(1/(2 eps)) <= (1 + ln(1/(2 eps))) ln(e/a_j), so
sum_j a'_j^2 (ln(e/a'_j))^gamma <= 4 eps^2 (1 + ln(1/(2 eps)))^gamma, and this is at most 1/(16 Gamma) for a suitable eps = eps(c). Proposition C, applied to a'_j and to the numbers eps z_j, gives F' in X with ||F'||_X <= 6/c and
|eps z_j + F'_j| >= a'_j/2 = eps a_j. Then F = F'/eps satisfies |z_j + F_j| >= a_j for all j and ||F||_X <= 6/(c eps) =: C(c). QED

(With s_{i+1} = s_i^{2-beta}, 0 < beta < 1/2, instead of s_{i+1} = s_i^{3/2} the stage costs O(s_i^{beta/2}) are still summable, and one gets the exponent 2 ln(rho)/ln(2-beta); we do not optimize. T(j) >= 1 always, since 12/c > 1 >= a_j.)

## 3. Proofs of the corollaries
**Corollary 2.** The first statement was shown in Section 1. If sum a_j^2 (ln(e/a_j))^gamma = Q < oo, replace a_j by eta a_j, 0 < eta <= 1: ln(e/(eta a_j)) <= (1 + ln(1/eta)) ln(e/a_j), so the sum becomes at most eta^2 (1 + ln(1/eta))^gamma Q <= 1 for small eta;
divide the solution by eta. For a_j = j^{-s}, s > 1/2, the series sum j^{-2s} (1 + s ln j)^gamma converges.

**Corollary 3.** Let X = span K with the gauge of K as norm (a finite-dimensional Banach space, since K is compact, convex, symmetric and spans X) and the coordinate functionals. (B) holds as K is contained in B_2^m, and (D) holds with constant c since the maximum
in d(K) is attained and d(K) >= c. Let a >= 0, |a|_2 = 1, and a'_j = max(a_j, m^{-1/2}); so sum a'_j^2 <= 2, m^{-1/2} <= a'_j <= 1. Put l = ln(em) >= 1, theta = theta_1 l^{-gamma/2} with theta_1 in (0,1). Then
ln(e/(theta a'_j)) <= 1 + (1/2) ln m + ln(1/theta_1) + (gamma/2) ln l <= l (1 + ln(1/theta_1) + gamma/2), so sum (theta a'_j)^2 (ln(e/(theta a'_j)))^gamma <= 2 theta_1^2 (1 + ln(1/theta_1) + gamma/2)^gamma <= 1 for theta_1 = theta_1(gamma) small. Theorem 1 gives v in
C(c) K with |v_j| >= theta a'_j >= theta a_j; hence L(K) <= C(c)/theta = (C(c)/theta_1) l^{gamma/2}. QED

**Corollary 4.** Let X = Y*, x_j*(y*) = y*(y_j)/M. (B): (sum |y*(y_j)|^2)^{1/2} = sup |y*(sum lambda_j y_j)| over finitely supported |lambda|_2 <= 1, at most M ||y*||. (D): for finitely supported b >= 0, |b|_2 = 1, cotype 2 gives E||sum eps_j b_j y_j||^2 >= q^{-2} sum b_j^2 ||y_j||^2 >= q^{-2};
so for some signs ||sum eps_j b_j y_j|| >= 1/q, and a norm-one y* with y*(sum eps_j b_j y_j) = ||sum eps_j b_j y_j|| satisfies sum b_j |y*(y_j)| >= 1/q, that is sum b_j |x_j*(y*)| >= 1/(qM) = c. (q >= 1 follows from the definition with one vector.) Theorem 1 gives y* with ||y*|| <= C(c),
|y*(y_j)| >= M a_j >= a_j. QED

## 4. Proof of Theorem 5
We may assume a_j > 0 and sum a_j^2 <= 1 + delta with delta > 0 as small as we like (enlarge the a_j a little). Choose 1 <= N_1 < N_2 < ... with sum_{j > N_n} a_j^2 <= 8^{-n} for n >= 1 and put c_n = 2^{-n/2}, so sum_n c_n^2 = 1. For j in N let n(j) = min{n : N_n >= j}, and
d_j^2 = sum_{n : N_n >= j} c_n^2 = 2^{-(n(j)-1)}. Then
sum_j a_j^2 d_j^{-4} <= 1 + delta + sum_{n >= 2} 4^{n-1} sum_{j > N_{n-1}} a_j^2 <= 1 + delta + sum_{n >= 2} 2^{-(n-1)} = 2 + delta.   (4.1)
Let Y be the l^2-sum of the spaces Y_{N_n}, n >= 1. Adding the inequalities for the components shows that Y is 2-uniformly PL-convex with constant k. Y* is the l^2-sum of the spaces Y_{N_n}*. Define T : Y* -> X, T(y_n*)_n = sum_n c_n T_{N_n} y_n*; the series converges absolutely in X and
||T|| <= (sum c_n^2)^{1/2} = 1. Put u_j = (c_n T_{N_n}* x_j*)_n; here T_{N_n}* x_j* lies in Y_{N_n}** = Y_{N_n}, with norm at most ||x_j*|| <= 1, so u_j in Y, and
(T y*)_j = x_j*(T y*) = y*(u_j) for all y* in Y*,   ||u_j||^2 >= beta^2 sum_{n : N_n >= j} c_n^2 = beta^2 d_j^2.
By (B), ||sum lambda_j u_j|| = sup_{||y*|| <= 1} |sum lambda_j (T y*)_j| <= |lambda|_2 for finitely supported lambda.
*Bang's argument.* Let b_j = a_j d_j^{-2} and |b|_2 <= (2 + delta)^{1/2} by (4.1). Fix N. Among all unimodular (zeta_1,...,zeta_N) choose one for which y = sum_{j <= N} zeta_j b_j u_j has the largest norm, and y* in Y*, ||y*|| = 1, y*(y) = ||y||. (y is not 0: otherwise all these sums vanish, and averaging over zeta_1
gives b_1 u_1 = 0, but b_1 > 0, u_1 not 0.) Fix j <= N, h = b_j u_j, w = y - zeta_j h. By maximality ||w + e^{it} h|| <= ||y|| for all t, so ||w||^2 + k b_j^2 ||u_j||^2 <= ||y||^2. Also ||w|| >= |y*(w)| >= ||y|| - b_j |y*(u_j)|. Hence
b_j |y*(u_j)| >= ||y|| - ||w|| >= (||y||^2 - ||w||^2)/(2||y||) >= k b_j^2 ||u_j||^2/(2||y||),  ||y|| <= |b|_2,
that is |y*(u_j)| >= k beta^2 d_j^2 b_j/(2|b|_2) = (k beta^2/(2|b|_2)) a_j for j <= N. Denote this y* by y_N*. A weak* cluster point y_0* of (y_N*) satisfies ||y_0*|| <= 1 and |y_0*(u_j)| >= (k beta^2/(2|b|_2)) a_j for all j, because u_j in Y. Then F = (2|b|_2/(k beta^2)) T y_0* lies in X,
|F_j| >= a_j for all j, and ||F||_X <= 2 (2+delta)^{1/2}/(k beta^2) <= 3/(k beta^2). QED

Remark. For X = C(M), M compact, and functionals given by (psi_j) in L^1(m) with int |psi_j| dm >= 2 beta, the hypothesis holds with Y_N = l_1^{n(N)} (which is 2-uniformly PL-convex with an absolute constant, Davis-Garling-Tomczak-Jaegermann) and T_N : l_oo^{n} -> C(M) given by a partition of unity; so
Theorem 5 contains, for complex scalars, Nazarov's theorem that C(M) is large. The idea of a convergent sum of functionals with weights tending to 0 is Nazarov's [N97, Part 3].

## 5. Proof of Proposition 6
X = R + c_0, elements (t,x), x = (x_n)_{n >= 1} in c_0, norm max(|t|, sup|x_n|). For n >= 1 let r_n = 2^{n+4} n^2, e_n = n/r_n. Indices: 0 and (n,l), n >= 1, l integer, |l| <= r_n. Functionals: x_0*(t,x) = t, x_{n,l}*(t,x) = t l/r_n + x_n (norm at most 2). Numbers: a_0 = 1/2, a_{n,l} = e_n.
sum a_j^2 = 1/4 + sum_n (2r_n+1) n^2/r_n^2 <= 1/4 + sum_n 3 n^2/r_n = 1/4 + 3 sum_n 2^{-n-4} = 7/16 < 1.
(The Bessel inequality fails, even with a constant: sum_{n,l} |x_{n,l}*(1,0)|^2 = sum_n sum_l l^2/r_n^2 = oo.)
(i) Let S be finite, S in {0} together with the (n,l), n <= N, and 0 <= a'_j <= 1. F = (1,x) with x_n = 2 for n <= N, x_n = 0 for n > N has norm 2, x_0*(F) = 1 >= a'_0 and x_{n,l}*(F) = 2 + l/r_n >= 1 >= a'_{n,l} for n <= N.
(ii) Suppose F = (t,x) in X satisfies |t| >= 1/2 and |t l/r_n + x_n| >= e_n for all n, l. Let n >= |t|. If |x_n| < |t|, then the number -x_n r_n/t lies in (-r_n, r_n); let l be an integer nearest to it; |l| <= r_n and |t l/r_n + x_n| = (|t|/r_n)|l + x_n r_n/t| <= |t|/(2 r_n) <= n/(2 r_n) < e_n, a contradiction.
So |x_n| >= |t| >= 1/2 for all n >= |t|, which is impossible for x in c_0. QED

## 6. How this bears on the questions
- N141 (Is every X with (D) large?): not answered. Theorem 1 says that (D) implies the solvability of |F_j| >= a_j, with a uniform bound, for all (a_j) in the slightly smaller class sum a_j^2 (ln(e/a_j))^gamma <= 1. No structure of X is used. So a counterexample to N141 has to use sequences (a_j) that
  are square-summable but not in this class (for example a_j^2 of order 1/(j ln^2 j)), and in the finite-dimensional core FD-Q3 the quantity L(K) can grow at most like a power of ln m when d(K) >= c. Before, for general K only bounds that are powers of m were available
  (for example from "almost largeness", Theorem 3 of large-spaces-2, with s < 1/m).
- N142 (finite subsystems): not answered; the same statement. Theorem 5 answers it positively whenever the finite largeness comes from operators from duals of PL-convex spaces (Bang's method), and Proposition 6 shows that any proof must use the Bessel inequality.
- The inhomogeneous version (arbitrary z_j) shows that the method solves "affine" problems; it cannot distinguish homogeneous from affine problems.

## 7. Literature
Read before (sheets N141, N142 and the audit files of the two earlier targets): Nazarov 1997; Lust-Piquard 1997; Ball's survey (Handbook, 2001); the MathOverflow question 22587; Verreault's survey. Verdict for Theorem 1, Corollaries 2-4: NEW AS FAR AS WE CAN TELL. The use of sign changes and of second
differences of a functional goes back to Bang and Nazarov; new here is that the test elements are supplied by the condition (D) itself, that the functional lives on the coefficient sequences and not on X, and the change of levels. Theorem 5: new as a general statement, method of Nazarov.
Proposition 6: elementary.

## 8. What an auditor should attack
1. Lemma A: the case |y_j| > alpha_j for j in S (these indices are put into the loss term), and the claim that only (D) and (B) are used.
2. Lemma B: finiteness of the procedure and the bound for the total norm (s fixed, m_i > s/2).
3. Proposition C: (2.4) for i = 0 for arbitrary z; the index j may fail at stages i different from T(j), only the stage T(j) and the later changes matter; for i > T(j) the numbers alpha^(i)_j are smaller than a_j.
4. The bound for rho^{2T(j)} and the scaling at the end (the numbers z_j are scaled too).

## 9. Proposed sheet text (N141, analogously N142)
\emph{Largeness up to a logarithm.} If a Banach space $X$ satisfies the dual condition with constant $c$, then for all $a_j\in(0,1]$ with $\sum_ja_j^2(\ln\frac e{a_j})^{\gamma}\le1$, $\gamma=\gamma(c)$, some $F\in X$ with $\|F\|_X\le C(c)$ satisfies $|(F,\psi_j)|\ge a_j$ for all $j$. No structure of $X$ is used.
In finite dimension: $L(K)\le C(c)(\ln em)^{\gamma(c)/2}$ whenever $K\subset B_2^m$ and $d(K)\ge c$. So both conjectures are true up to a logarithmic factor. \emph{Proof in brief.} Put $\Psi(v)=\sum_ja_j^2g(v_j/a_j)$ with $g(x)=-|x|^2/2$ for $|x|\le2$ and $g''\le c^2/8$ outside, $g$ constant for $|x|\ge\rho=2+16/c^2$. If
$S$ is the set of indices with $|v_j|<a_j$, the dual condition for $b=a1_S$ gives $y\in X$ with $\|y\|_X\approx c\,|a1_S|_2$ whose coefficients carry a fixed part of their $\ell^2$-mass in $S$; so $\Psi(v+y)+\Psi(v-y)-2\Psi(v)\le-c^4|a1_S|_2^2/32$, and $\Psi$ decreases for one of the two signs. Starting with the weights $\rho^{T(j)}a_j$
one divides the weights by $\rho$ from stage to stage; the $\ell^2$-mass $s_i$ of the bad set after stage $i$ satisfies $s_{i+1}=s_i^{3/2}$ at a cost $O(s_i^{1/4})$, and an index is safe after $T(j)\approx\log\log(1/a_j)$ stages.

## 10. Errata after the audit (22 December 2026, 04:29 PT)
Everything above this section is unchanged (md5 831fcda418ebd5b29ae3d0df2f845663). Hostile audit A and the blind reconstruction found no error; the points below concern literature and wording (audit_hostile_A.md, Section 6) and record improvements.
* F1 (Section 7). The class sum a_j^2 |log a_j|^gamma < oo occurs already in [N97, Part 3, Proposition]: for X = U(T) and Bessel systems with inf int |psi_j| > 0 the coefficient problem is solvable for all a_j in (0,1/2) of this class, for every gamma > 2 (with Kislyakov's
  correction theorem). New in Theorem 1 is the generality: every Banach space with (D).
* F2 (Section 6). "Before, for general K only bounds that are powers of m were available" should read: before, the best bound known to us for general K was L(K) <= sqrt(m)/d(K), from Ball's plank theorem (K. Ball, Invent. Math. 104 (1991), 535-543, Theorems 1 and 2). That theorem solves the coefficient
  problem, also with shifts, for all (a_j) with sum a_j < oo in every Banach space with inf ||x_j*|| > 0; it is quoted in [N97, Part 5].
* F3 (Section 7). Repeated corrections on the set of the remaining indices, with summable costs, are the scheme of de Leeuw, Kahane and Katznelson, see [N97, Part 1].
* F4 (Section 9). "true up to a logarithmic factor" should read "true up to a power of the logarithm, with an exponent that depends on c".
* R1. The condition (D) of the source is stated for all positive b with sum b_j^2 = 1; it gives (D) of Section 1 with every constant c' < c. R2. Proposition 6 shows that (B) cannot be omitted in Theorem 1 either: its target lies in the logarithmic class.
* Better exponent (blind_reconstruction_A.md, Remark 3.3; checked in audit_hostile_A.md, Section 10): every gamma > 2 + 4 log_2(1/c) is sufficient in Theorem 1 and in the corollaries. The proof on the sheet of N141 is the one of the blind reconstruction in this form.
* Addendum: Corollary 2' in ADDENDUM_A.md (sum a_j^2 (ln(ej))^gamma < oo for some enumeration) is correct.
