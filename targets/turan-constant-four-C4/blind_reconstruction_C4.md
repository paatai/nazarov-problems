Curated by Paata Ivanisvili

# N129, fourth text of constructor C: blind reconstruction of S1 to S6

Input: only `EX/blind_inputs/n129_C4_blind_statements.md` (md5 9de870a444b0c4241c4817c39d5bba7c) and the two briefs. No other text on the subject was opened.
Started 2026-12-30 09:24 PST. Finished 2026-12-30 09:51 PST. Status: complete; no level 2 request was needed.

## 0. Verdict table

| statement | verdict | level | constants and remarks |
|---|---|---|---|
| S1 | PROVED | 1 | stronger: real functions of H_Lambda have at most kN-1 zeros with multiplicities (section 2) |
| S2 | PROVED | 1 | constant 4, exponent n-1, as stated; uses the allowed theorem of line P (section 3) |
| S3 | PROVED | 1 | n-1, closed strips of width 2 pi/D (section 4) |
| S4 | PROVED | 1 | exact product formula for the quotient of the two sides (section 5) |
| S5 | PROVED | 1 | 1.74 m/Y instead of 2.71 m/Y (section 6) |
| S6 | PROVED | 1 | equality -(log\|p\|)'(b) = m/(e-b); for sums of m+1 exponentials the supremum is never attained with a = b (section 7) |

**Main ideas.** S1: after the substitution t = tan(x/2) the block {+-kappa+j} is annihilated by a chain of second order operators 4cos^2(x/2)(d^2+kappa^2) - N(N-1), each disconjugate on an interval of length 2 pi because kappa < 1/2; Rolle. S3: n zeros on the two boundary lines are impossible, because a quadratic form with the density t^eps/prod(t+r_i) is definite; interior zeros are excluded by a continuity argument in eps, which starts at eps = 1/2 (polynomials in e^{ix/2}). S4: the determinant is, as a function of omega = e^{2 pi i eps/D}, the determinant of a real symmetric pencil with one definite member, so its roots are real, and Descartes' rule excludes negative roots. S5: layer-cake formulas for the two Poisson kernels and the allowed inequality. S6: h and its arcsine means are connected by a half derivative (Abel's equation), and this excludes a = b.

## 1. Conventions

* S1 to S4 are invariant under x -> Dx, lambda -> lambda/D (W -> DW). So D = 1 in the proofs of S1 to S4; the intervals and strips have length or width 2 pi.
* p(x+a), a real, has the same frequencies as p. So an interval (or a vertical strip) may be translated freely.
* e^{-i ell x} p has the same zeros as p and its frequencies are shifted by the real number -ell.
* Z_J(f) = number of zeros of f in J, counted with multiplicities. "Real function" = real valued on R.
* J = (-pi,pi), c(x) = cos(x/2) > 0 on J, t = tan(x/2), so dt/dx = (1+t^2)/2 = 1/(2c^2). d = d/dx, ' = d/dx.

## 2. Proof of S1 (level 1), in the stronger form with multiplicities

**Theorem 1.** Let D = 1 and Lambda as in S1, n = kN. Every REAL function f in H_Lambda, f not 0, has Z_J(f) <= n-1; the same holds on every open interval of length 2 pi.

*S1 follows:* the kN numbers are different (kappa+j = kappa'+j' gives |kappa-kappa'| < 1 and an integer, so 0). Lambda = -Lambda, so Re p and Im p are in H_Lambda. A real zero of p is a common zero of Re p and Im p, and one of the two is not 0. So p has at most n-1 different real zeros in J.

**Step 1 (one pair {kappa,-kappa}, 0 < kappa < 1/2).** Let Y_N = {e^{i kappa x}P(t) + e^{-i kappa x}Q(t): P, Q complex polynomials of degree <= N-1}, Y_0 = {0}, and

    A_N g = 4c^2 (g'' + kappa^2 g) - N(N-1) g.

(1a) *A_N maps Y_N into Y_{N-1}.* For g = e^{i s x}P(t), s = +kappa or -kappa, we have P(t)' = (1+t^2)P_t/2 and 4c^2 = 4/(1+t^2), so
A_N g = e^{i s x}[(1+t^2)P_tt + (2t + 4is)P_t - N(N-1)P].
For P = t^m the coefficient of t^m in [..] is m(m-1)+2m-N(N-1) = m(m+1)-N(N-1), and the other powers are lower. It is 0 for m = N-1. So [..] is a polynomial of degree <= N-2 (it is 0 for N = 1).

(1b) *A_N costs at most two zeros:* if g is real and real-analytic on J and A_N g is not identically 0, then Z_J(g) <= Z_J(A_N g) + 2; if A_N g = 0 and g is not 0, then Z_J(g) <= 1.
Proof. A_N g = 4c^2(g''+q g), q = kappa^2 - N(N-1)/(4c^2) <= kappa^2 < 1/4. If a real solution g not 0 of g''+qg = 0 had two zeros in J, then by Sturm's comparison theorem the solution cos(x/2) of y''+y/4 = 0 would vanish between two of them; but cos(x/2) > 0 on J. Zeros of g are simple. This is the second claim. For the first let 0 < b < pi and let g_0 be the solution of g''+qg = 0 with g_0(-b) = 0, g_0'(-b) = 1. It has no other zero in J, so g_0 > 0 on J_b = (-b,b). With g = g_0 v we get g''+qg = (1/g_0)(g_0^2 v')'. Rolle's theorem (with multiplicities, for analytic functions that are not constant) gives Z(v) <= Z(v')+1 = Z(g_0^2v')+1 <= Z((g_0^2v')')+2 on J_b, that is Z_{J_b}(g) <= Z_{J_b}(A_N g)+2 <= Z_J(A_N g)+2. Let b -> pi.

(1c) *Every real g in Y_N, g not 0, has Z_J(g) <= 2N-1.* Induction on N. If A_N g = 0 (always so for N = 1), then Z_J(g) <= 1 by (1b). Otherwise A_N g is a real element of Y_{N-1}, not 0, and Z_J(g) <= 2 + (2(N-1)-1) = 2N-1.

Let T_N = span{e^{ijx}: j = -(N-1)/2, ..., (N-1)/2}. From e^{ix/2} = c(1+it), e^{-ix/2} = c(1-it) we get e^{ijx} = c^{N-1}(1+it)^{(N-1)/2+j}(1-it)^{(N-1)/2-j}. So c^{-(N-1)}T_N is contained in the space of polynomials in t of degree <= N-1, and it is the whole space, since both have dimension N. Hence for X_kappa := e^{i kappa x}T_N + e^{-i kappa x}T_N (2N different frequencies, because 0 < 2 kappa < 1)

    X_kappa = c^{N-1} Y_N,   and every real f in X_kappa, f not 0, has Z_J(f) <= 2N-1.      (2.1)

**Step 2 (the operators of the blocks).** Let L_kappa = product over j of ((d-ij)^2+kappa^2), j = -(N-1)/2..(N-1)/2: order 2N, kernel X_kappa, real coefficients (j and -j occur together). Then on J, for all smooth f,

    L_kappa f = 4^{-N} c^{-(N+1)} A_1 A_2 ... A_N (c^{-(N-1)} f).                              (2.2)

Proof. Both sides are linear differential operators with smooth coefficients, of order 2N and leading coefficient 1 (on the right: 4^{-N}c^{-(N+1)}(4c^2)^N c^{-(N-1)} = 1). Both vanish on X_kappa: on the right by (2.1), (1a), Y_0 = 0. The difference has order <= 2N-1 and annihilates 2N exponentials with different frequencies, which are linearly independent on every subinterval. If it were not 0, then on some subinterval its highest coefficient that is not identically 0 has no zero, and its kernel there has dimension <= 2N-1, a contradiction. QED

So by (1b), used N times (no intermediate function is identically 0, because L_kappa f is not): *if f is real, real-analytic on J and L_kappa f is not identically 0, then*

    Z_J(f) <= Z_J(L_kappa f) + 2N.                                                             (2.3)

If 0 is in K: L_0 = product over j of (d-ij), order N, kernel T_N, real coefficients. In the same way L_0 f = 2^{-N}c^{-(N+1)}(2c^2 d)^N(c^{-(N-1)}f), because 2c^2 d = d/dt kills the polynomials of degree < N in t after N steps, and the leading coefficients agree. So Rolle's theorem gives Z_J(f) <= Z_J(L_0f)+N if L_0f is not 0, and a real f in T_N, f not 0, is c^{N-1} times a real polynomial of degree <= N-1 in t, so Z_J(f) <= N-1.

**Step 3 (all of Lambda).** Let L_1, ..., L_s be the operators L_kappa (kappa in K, kappa > 0) and L_0 if 0 is in K; let nu_i be their orders; nu_1+...+nu_s = kN = n, since K = -K. They have constant coefficients, commute, and L_s...L_1 f = 0 for f in H_Lambda. Let f in H_Lambda be real, f not 0, and let i be the first index with L_i...L_1 f = 0. Then g = L_{i-1}...L_1 f is real, not 0, and in the kernel of L_i, so Z_J(g) <= nu_i - 1, and by (2.3) Z_J(f) <= nu_1+...+nu_{i-1} + nu_i - 1 <= n-1. This proves Theorem 1, and S1. QED

Remark. Section 4 (S3 for n = 2N) gives a second proof of (2.1), even on closed intervals of length 2 pi.

## 3. Proof of S2 (level 1)

Lambda = -Lambda. By Theorem 1, scaled back, every real q in H_Lambda, q not 0, has at most n-1 zeros with multiplicities on every open interval of length 2 pi/D > |I|. This is the hypothesis of the allowed theorem of line P for Lambda and I. Its conclusion is S2, with the same constant 4 and exponent n-1. QED

## 4. Proof of S3 (level 1)

D = 1. For 0 < eps < 1 let Lambda_n(eps) be the first n elements of 0 < eps < 1 < 1+eps < 2 < 2+eps < ... If a list consists of n consecutive elements of Z u (Z+eps) and we subtract its first element, we get Lambda_n(eps) (first element in Z) or Lambda_n(1-eps) (first element in Z+eps). In the same way every block of m consecutive elements of Lambda_n(eps) is a shifted Lambda_m(eps) or Lambda_m(1-eps). Put

    S = {0 <= Re x <= 2 pi},  omega = e^{2 pi i eps},  N1 = ceil(n/2),  N2 = floor(n/2);

p in H_{Lambda_n(eps)} means p(x) = P(e^{ix}) + e^{i eps x}Q(e^{ix}), deg P <= N1-1, deg Q <= N2-1 (Q = 0 if n = 1). By section 1, S3 for lists of n elements is the statement

(A_n) for every eps in (0,1), every p in H_{Lambda_n(eps)}, p not 0, has at most n-1 zeros in S, with multiplicities.

Induction on n. A_1 is clear (no zeros), A_0 is empty (H = {0}). Let n >= 2 and let A_m be true for all m < n and all eps in (0,1).

**Step 1 (a definite quadratic form).** Let 0 < r_1 < ... < r_m, n_i >= 1, sum n_i = n, q(z) = prod (z-r_i)^{n_i}. For every polynomial F with deg F <= n-2 (z^eps = principal branch on C minus (-infinity,0]):

    sum_i Res_{z=r_i} z^eps F(z)/q(z) = (-1)^n (sin(pi eps)/pi) int_0^infinity t^eps F(-t) / prod_i (t+r_i)^{n_i} dt.      (4.1)

Proof. z^eps = (sin(pi eps)/pi) int_0^infinity t^{eps-1} z/(z+t) dt for z not in (-infinity,0], uniformly and absolutely on small circles about the r_i. So the left side is (sin(pi eps)/pi) int t^{eps-1} R(t) dt, R(t) = sum_i Res_{z=r_i} zF(z)/((z+t)q(z)). The degree of zF is <= n-1 = deg((z+t)q) - 2, so the sum of all residues is 0 and R(t) = -Res_{z=-t} = tF(-t)/q(-t); q(-t) = (-1)^n prod (t+r_i)^{n_i}. The last integral converges, since eps + (n-2) - n < -1. QED

**Step 2 (no n zeros on the two boundary lines).** (B_n) *If eps is not 1/2, no p in H_{Lambda_n(eps)}, p not 0, has n or more zeros (with multiplicities) on the lines Re x = 0 and Re x = 2 pi.*

Proof. Let p be a counterexample. Near x_0 = -i log r_0 (r_0 > 0) the map z = e^{ix} is biholomorphic onto a neighbourhood of r_0 and p = P(z) + z^eps Q(z); near x_0 + 2 pi we have z = e^{ix} again and p = P(z) + omega z^eps Q(z).

(a) Let x_0 and x_0+2 pi both be zeros. Then P(r_0)+r_0^eps Q(r_0) = 0 = P(r_0)+omega r_0^eps Q(r_0), omega is not 1, so P(r_0) = Q(r_0) = 0 and p = (e^{ix}-r_0)p_1 with p_1 in H_{Lambda_{n-2}(eps)}, p_1 not 0 (for n = 2 this is impossible, P and Q are constants). By A_{n-2} p_1 has at most n-3 zeros in S; e^{ix}-r_0 has exactly the two simple zeros x_0, x_0+2 pi in S. So p has at most n-1 zeros in S, a contradiction.

(b) Otherwise the numbers r = e^{ix} (> 0) that belong to zeros on the line Re x = 0 are different from those that belong to zeros on Re x = 2 pi. Lower multiplicities, if necessary, so that their sum is exactly n. We get 0 < r_1 < ... < r_m, n_i with sum n, and omega_i in {1, omega} with

    P(z) + omega_i z^eps Q(z) = O((z-r_i)^{n_i})  at r_i,  i = 1..m.                                  (4.2)

Let q be as in Step 1 and let Q* be the polynomial with the conjugate coefficients of Q. Multiply (4.2) by Q*/q, take the residue at r_i and sum. The terms with P give the sum of all residues of PQ*/q, which is 0, because deg(PQ*) <= N1+N2-2 = n-2. So

    b_0 + omega b_1 = 0,   b_0 = sum_{omega_i = 1} Res_{r_i} z^eps QQ*/q,   b_1 = sum_{omega_i = omega} Res_{r_i} z^eps QQ*/q.

QQ* has real coefficients (it is |Q|^2 on R), z^eps and q are real on (0,infinity), so b_0 and b_1 are real. eps is not 1/2, so omega is not real, and b_1 = 0 = b_0. Now deg(QQ*) <= 2N2-2 <= n-2 and (4.1) give

    0 = (-1)^n(b_0+b_1) = (sin(pi eps)/pi) int_0^infinity t^eps |Q(-t)|^2 / prod (t+r_i)^{n_i} dt,

so Q = 0. Then (4.2) says that q divides P; deg P <= N1-1 < n, so P = 0 and p = 0, a contradiction. QED

**Step 3 (the set E is closed).** Let E be the set of all eps in (0,1) for which some p in H_{Lambda_n(eps)}, p not 0, has at least n zeros in S. *E is closed in (0,1).* Let eps_k in E, eps_k -> eps* in (0,1), p_k = sum_l c_l e^{i lambda_l x} (c_l and lambda_l = lambda_l(eps_k) depend on k) with zeros z_1, ..., z_n in S (depending on k), numbered so that Im z_1 <= ... <= Im z_n. Pass to a subsequence such that every gap Im z_{i+1} - Im z_i has a limit in [0,infinity]. The gaps with limit infinity cut {1..n} into consecutive blocks I_1, ..., I_h (from below to above).

*h = 1.* The functions p_k(x + i Im z_1), divided by their largest coefficient in modulus, have a subsequence that converges locally uniformly on C to p in H_{Lambda_n(eps*)}, p not 0, and by Hurwitz' theorem p has at least n zeros in the closed set S. So eps* is in E.

*h >= 2 is impossible.* Let M_s be the middle of the gap between I_s and I_{s+1} (s = 1..h-1), and j_s the smallest index l for which |c_l|e^{-lambda_l M_s} (the modulus of the l-th term on Im x = M_s) is maximal; pass to a subsequence with constant j_s; j_0 := n, j_h := 1. If l > j_s, then the l-th term is not larger than the j_s-th at height M_s and strictly smaller above M_s; so j_{s+1} <= j_s. Let eta_s be the height of the lowest zero of block I_s; then eta_s - M_{s-1} -> +infinity and eta_s - M_s -> -infinity. Look at p_k(x + i eta_s), divided by its largest coefficient.
For l > j_{s-1} (s >= 2) the quotient (l-th term)/(j_{s-1}-th term) is <= 1 in modulus at height M_{s-1}, so it is <= exp(-(lambda_l - lambda_{j_{s-1}})(eta_s - M_{s-1})) -> 0 at height eta_s. For l < j_s (s <= h-1) the quotient (l-th term)/(j_s-th term) is <= 1 at height M_s, so it is <= exp((lambda_{j_s}-lambda_l)(eta_s-M_s)) -> 0 at height eta_s. (The differences of the lambda's stay away from 0, because eps_k -> eps* in (0,1).) So a subsequence of the normalised functions converges locally uniformly to some p^(s), not 0, whose frequencies are among the lambda_l(eps*) with j_s <= l <= j_{s-1}, and by Hurwitz p^(s) has at least |I_s| zeros in S (their heights stay bounded). Now sum_s (j_{s-1}-j_s) = n-1 < n = sum_s |I_s|. So for some s we have |I_s| >= u := j_{s-1}-j_s+1, and u <= |I_s| <= n-1 because h >= 2. So a function not 0 with u consecutive frequencies has at least u zeros in S. This contradicts A_u. So E is closed.

**Step 4 (E is open).** Let eps* in E, p in H_{Lambda_n(eps*)}, p not 0, with zeros z_1, ..., z_n in S (repeated according to multiplicity). For eps = 1/2 we have p = e^{ix/2}-polynomial of degree <= n-1, and x -> e^{ix/2} is injective on S (the period is 4 pi) and locally biholomorphic; so p has at most n-1 zeros in S. Hence **1/2 is not in E**, eps* is not 1/2, and by (B_n) one of the zeros, say z_1, is in the interior of S. For eps in (0,1) consider the n-1 linear conditions on (c_1..c_n): sum c_l e^{i lambda_l(eps)x} vanishes at z_2, ..., z_n (with multiplicities). The rank is n-1: otherwise there is a solution, not 0, with c_n = 0, that is a function not 0 with n-1 consecutive frequencies and n-1 zeros in S, against A_{n-1}. So the vector of the signed (n-1)-minors is a solution c(eps), not 0, continuous in eps. The functions p_eps converge locally uniformly to p_{eps*} = const*p, const not 0, as eps -> eps*. Let mu be the multiplicity of z_1 in the list z_1..z_n and U a small disc about z_1 in the interior of S that contains no other z_i. By Hurwitz p_eps has at least mu zeros in U if eps is close to eps*; and it has the zeros z_i outside U with their multiplicities. Together at least n zeros in S, so eps is in E. So E is open.

**Step 5.** E is open and closed in the connected set (0,1) and does not contain 1/2. So E is empty. This is A_n. The induction is complete, S3 is proved. QED

Remark. Step 2 works for every non-real omega, not only for e^{2 pi i eps}. For n = 2N, Lambda = {+-kappa+j}, S3 gives (2.1) again.

## 5. Proof of S4 (level 1)

D = 1, Im W_i in {0, 2 pi}. Put s_i = Re W_i, r_i = e^{s_i} > 0, T = {i: Im W_i = 2 pi}. Subtracting the real number ell from all lambda_j divides both sides by the same factor prod_i e^{ell s_i}; so we may take Lambda = Lambda_n(eps) as in section 4 (with a new eps in (0,1)). If two of the s_i are equal, the right side is 0 and nothing is to prove. For n = 1 both sides are equal. Let n >= 2 and let the s_i be different.

**The pencil.** For omega in C let omega_i = omega for i in T, omega_i = 1 for i not in T, and let F(omega) be the determinant of the n x n matrix with the rows

    (r_i^l, 0 <= l < N1 ;  omega_i r_i^{eps+l}, 0 <= l < N2),   i = 1..n.

With omega* = e^{2 pi i eps} we have, up to the order of the columns, |F(omega*)| = left side of S4 and |F(1)| = right side of S4 (e^{(eps+l)W_i} = omega*_i r_i^{eps+l}, e^{lW_i} = r_i^l). We prove more:

**Theorem 2.** F(omega) = F(1) prod_{k=1..N2} (1+(omega-1)mu_k) with real numbers mu_k that are not in the open interval (0,1), and F(1) is not 0. Consequently |F(omega)| >= |F(1)| for all |omega| = 1.

*Step 1.* Let q(z) = prod(z-r_i) and M(omega) = (sum_i omega_i r_i^{eps+k+l}/q'(r_i))_{0<=k,l<N2}, a symmetric N2 x N2 matrix. *Claim: F(omega) = C det M(omega) with a real constant C, not 0, independent of omega.* Let A = (r_i^l)_{l<N1}, B(omega) = (omega_i r_i^{eps+l})_{l<N2} (n rows each), Y = (r_i^k/q'(r_i))_{0<=k<N2}, Z = (r_i^k/q'(r_i))_{N2<=k<n}. [Y|Z] is a diagonal matrix times a Vandermonde matrix, so it is invertible. The numbers sigma_m = sum_i r_i^m/q'(r_i) are 0 for m <= n-2 and 1 for m = n-1. So Y^T A = 0 (exponents <= N2-1+N1-1 = n-2), and Z^T A = (sigma_{N2+k'+l})_{0<=k',l<N1} is 0 for k'+l < N1-1 and 1 for k'+l = N1-1, so det Z^T A = +-1. Hence
[Y|Z]^T [B(omega)|A] is block triangular with determinant det(Y^T B(omega)) det(Z^T A) = +-det M(omega), and the claim follows.

*Step 2.* M(omega) = G + (omega-1)M_1 with G = M(1) and M_1 = the part of the sum with i in T; both are real and symmetric. By (4.1) (all n_i = 1, F = (sum v_k z^k)^2 of degree <= 2N2-2 <= n-2) we have for real v, not 0,

    (-1)^n v^T G v = (sin(pi eps)/pi) int_0^infinity t^eps (sum_k v_k (-t)^k)^2 / prod(t+r_i) dt > 0.

So (-1)^n G is positive definite. Simultaneous diagonalisation of the two real quadratic forms gives an invertible real matrix U with U^T G U = (-1)^n I, U^T M_1 U = (-1)^n diag(mu_1..mu_{N2}), mu_k real. So det M(omega) = det G * prod(1+(omega-1)mu_k), det G is not 0. This is the product formula.

*Step 3 (no mu_k in (0,1)).* Suppose 0 < mu_k < 1. Then rho := 1 - 1/mu_k < 0 and F(rho) = 0. The matrix of F(rho) is real, so there are real polynomials P = sum p_l z^l (deg <= N1-1), Q = sum q_l z^l (deg <= N2-1), not both 0, with

    f(r) := P(r) + r^eps Q(r) = 0 at r = r_i, i not in T;    g(r) := P(r) + rho r^eps Q(r) = 0 at r = r_i, i in T.

Order the exponents: 0 < eps < 1 < 1+eps < ... The coefficients of f are a = (a_1, ..., a_n) = (p_0, q_0, p_1, q_1, ...), those of g are a' = (p_0, rho q_0, p_1, rho q_1, ...), so a'_j has the sign of (-1)^{j-1}a_j. Descartes' rule for real exponents (Laguerre; Polya-Szego, Problems and Theorems II, Part V, no. 77: a sum of a_j r^{lambda_j}, lambda_1 < ... < lambda_n real, a_j real, not all 0, has at most V(a) zeros in (0,infinity), V = number of sign changes, zeros omitted) gives

    n = |T^c| + |T| <= V(a) + V(a').

(Proof of the rule by Rolle's theorem: V = 0 gives no zeros. If V >= 1, take neighbours a_j a_{j'} < 0 among the non-zero coefficients and alpha between lambda_j and lambda_{j'}; then r^{1+alpha}(r^{-alpha}f)' has the coefficients (lambda_l-alpha)a_l with exactly V-1 sign changes, and at most one zero is lost.)

But V(a)+V(a') <= n-1: let a_j, a_{j'} (j < j') be two neighbours among the coefficients that are not 0. If j'-j is odd, exactly one of the sequences a, a' has a sign change there. If j'-j is even, it is >= 2, and at most two sign changes occur. In both cases the number is <= j'-j, and the sum of all j'-j is <= n-1. This is a contradiction.

*Step 4.* Let omega = e^{i theta}, mu = mu_k. Then |1+(omega-1)mu|^2 = |(1-mu)+omega mu|^2 = 1 - 2mu(1-mu)(1-cos theta) >= 1, because mu(1-mu) <= 0. So |F(omega)| >= |F(1)|. With omega = omega* this is S4. QED

Remarks. (i) The ratio of the two sides of S4 is exactly prod_k (1+2|mu_k(1-mu_k)|(1-cos 2 pi eps/D))^{1/2}. (ii) Steps 1 and 2 use only N2 <= N1 (columns r^l, l < N1, and r^{eps+l}, l < N2); that the exponents of the two progressions alternate is used only in Step 3. omega may be any number of modulus 1, it need not be connected with eps.

## 6. Proof of S5 (level 1), with the constant 1.74 instead of 2.71

If m = 0, log|p| is constant and the gradient is 0. Let m >= 1, p not 0, phi = log|p|. |p| is bounded on R. The allowed inequality reads: for bounded intervals I and measurable E in I, |E| > 0,

    (1/|E|) int_E phi >= sup_I phi - m log(9|I|/|E|).                                        (6.1)

With E = I = [-R,R]: int_{-R}^{R} phi >= 2R(sup_{[-R,R]} phi - m log 9). Since phi is bounded above, phi is locally integrable and int |phi|/(1+x^2) dx < infinity. In detail: let C >= 0 be an upper bound of phi. By (6.1) with E = I = [-R,R], int_{-R}^{R} phi^- <= int_{-R}^R (phi^+ - phi) <= 2R(C + m log 9 - Phi(R)), so int phi^-/(1+x^2) dx = int_0^infinity 2R(1+R^2)^{-2} (int_{-R}^R phi^-) dR < infinity. So u(X,Y) = (P_Y*phi)(X) is a finite harmonic function and may be differentiated under the integral.

**Normalisation.** p~(x) = p(X+Yx) is again a sum of n exponentials with real frequencies, and u(X+Yx', Yy') = u~(x',y'). So grad u(X,Y) = (1/Y) grad u~(0,1), and it is enough to show |grad u(0,1)| <= 1.74 m. Differentiation of (1/pi) y/((x'-x)^2+y^2) at (0,1) gives

    u_X = (1/pi) int phi(x) k_1(x) dx,  k_1(x) = 2x/(1+x^2)^2;    u_Y = (1/pi) int phi(x) k_2(x) dx,  k_2(x) = (x^2-1)/(1+x^2)^2.

Put Phi(R) = sup_{[-R,R]} phi (finite, increasing).

**(a) u_Y <= m(1+(log 9-1)/pi) < 1.3811 m.** On [0,1] the function -k_2 decreases from 1 to 0; so -k_2(x) = int_0^1 1(|x|<R) k_2'(R) dR for |x| <= 1. Hence with nu(dR) = 2R k_2'(R)dR on (0,1) and mu(dx) = 2k_2(x)dx on (1,infinity)

    pi u_Y = int_1^infinity (phi(x)+phi(-x)) k_2(x) dx - int_0^1 [average of phi over (-R,R)] nu(dR).

Both measures are probability measures: a primitive of k_2 is -x/(1+x^2), so int_1^infinity 2k_2 = 1 and int nu = int_{-1}^1 (-k_2) = 1. By phi(+-x) <= Phi(x) and (6.1) with I = [-x,x], E = [-R,R], R < 1 < x,

    pi u_Y <= int int (Phi(x) - avg_{(-R,R)} phi) mu(dx)nu(dR) <= m int int log(9x/R) mu(dx)nu(dR) = m(log 9 + int log x dmu - int log R dnu).

Partial integration: int log x dmu = int_1^infinity 2/(1+x^2) dx = pi/2. And int log R dnu = -2 int_0^1 k_2(R)(log R+1) dR = 2 int_0^1 (-k_2) log R dR + 1 = -2 int_0^1 dR/(1+R^2) + 1 = 1 - pi/2. The sum is log 9 + pi - 1. So u_Y <= (m/pi)(log 9+pi-1) = 1.38108..m.

**(b) -u_Y < 0.852 m.** For 0 < tau < 1/8 = k_2(sqrt 3) = max k_2 the set {x > 1: k_2(x) > tau} is an interval (a,b), a = a(tau), b = b(tau) > sqrt 3 (k_2 increases on [1,sqrt 3] and decreases afterwards). With E_tau = {a < |x| < b}, |E_tau| = 2(b-a), I = [-b,b], (6.1) gives

    int_{E_tau} phi >= 2(b-a)(Phi(b) - m log(9b/(b-a))) >= 2(b-a)(Phi(1) - m log(9b/(b-a))).

Integrate over tau: int_0^{1/8} 2(b-a) dtau = int_{|x|>1} k_2 = 1. Since -k_2 >= 0 on [-1,1] with integral 1, int_{-1}^1 phi(-k_2) <= Phi(1). So

    -pi u_Y <= Phi(1) - int_{|x|>1} phi k_2 <= m int_0^{1/8} 2(b-a) log(9b/(b-a)) dtau <= m(log 9 + (2/e) int_0^{1/8} b(tau) dtau),

where s log(1/s) <= 1/e was used for s = (b-a)/b. Here int_0^{1/8} b dtau = int_0^infinity sup_{y>=x, y>=1} k_2(y) dx = sqrt3/8 + int_{sqrt3}^infinity k_2 = sqrt3/8 + sqrt3/4 = 3 sqrt3/8. So -u_Y <= (m/pi)(log 9 + 3 sqrt3/(4e)) < 0.852 m.

**(c) |u_X| < 1.052 m.** By the reflection x -> -x it is enough to bound u_X from above. k_1 increases on [0,1/sqrt3] and decreases on [1/sqrt3,infinity), with maximum k* = 3 sqrt3/8. For 0 < tau < k* let {x > 0: k_1(x) > tau} = (a,b). By (6.1) with E = (-b,-a), I = [-b,b],

    int_a^b phi - int_{-b}^{-a} phi <= (b-a)Phi(b) - (b-a)(Phi(b) - m log(18b/(b-a))) = m(b-a) log(18b/(b-a)).

int_0^{k*}(b-a) dtau = int_0^infinity k_1 = 1 and int_0^{k*} b dtau = k*/sqrt3 + int_{1/sqrt3}^infinity k_1 = 3/8+3/4 = 9/8. So

    pi u_X = int_0^{k*} (int_a^b phi - int_{-b}^{-a} phi) dtau <= m(log 18 + (1/e) int_0^{k*} b dtau) = m(log 18 + 9/(8e)),   u_X < 1.052 m.

**Conclusion.** |grad u(0,1)| <= m (1.3811^2 + 1.052^2)^{1/2} < 1.7362 m. So

    |grad(P_Y*log|p|)(X)| <= 1.74 m/Y <= 2.71 m/Y,

and even |u_X|+|u_Y| <= 2.44 m/Y < 2.71 m/Y. S5 is proved with a better constant. QED

Remark. A constant below 1 is impossible: for p = (e^{i delta x}-1)^m, delta -> 0, the value at (0,1) tends to m (log|x|^m has the extension m log|z|). In random tests the largest value was 0.993 m.

## 7. Proof of S6 (level 1), with equality

"Order m" is read as in S5: p is a sum of m+1 exponentials with real frequencies. The proof uses only that p is not 0 and real-analytic on R (complex values allowed), so it is also true for confluent sums and polynomials. We prove: *under the hypotheses of S6, -(log|p|)'(b) = m/(e-b).*

**Distances from e.** Let xi be a random variable with the arcsine law on [0,1], density 1/(pi sqrt(s(1-s))). It is symmetric about 1/2, so w_{[a,e]} is the law of e - rho xi, rho = e-a. For y > 0 put

    h(y) = log|p(e-y)| - m log y,    f(rho) = E h(rho xi) = (1/pi) int_0^rho h(s) s^{-1/2}(rho-s)^{-1/2} ds   (rho > 0).

log|p| has only logarithmic singularities, so h is integrable against these densities, f is finite, and f is integrable on (0,1). E log xi = -2 log 2. With beta = e-b, rho = e-a (0 < rho <= beta) we get

    int log|p| dw_{[a,e]} = f(rho) + m log(rho/4),
    Psi(a,b) := log|p(b)| - int log|p| dw_{[a,e]} - m log((e-b)/(e-a)) = h(beta) - f(rho) + m log 4.              (7.1)

So V = m log 4 + sup{h(beta)-f(rho): 0 < rho <= beta, p(e-beta) not 0}. Let the supremum be attained at (rho,beta), and V >= m log 4, that is

    h(beta) >= f(rho).                                                                         (7.2)

**Case 1: a > b (rho < beta).** For fixed a the function b' -> Psi(a,b') is differentiable near b (p(b) is not 0), and b is an interior point of the admissible set b' < a. So d/db' Psi(a,b') = 0 at b: (log|p|)'(b) + m/(e-b) = 0. This is the claim; (7.2) is not needed.

**Case 2: a = b (rho = beta).** By the scaling x -> e + beta(x-e) (h changes by a constant, f by the same constant, m/(e-b) and the logarithmic derivative by the same factor) we may take beta = rho = 1. The pairs (rho',1) with 0 < rho' <= 1 are admissible, so h(1)-f(rho') <= h(1)-f(1), that is

    g(y) := f(y) - f(1) >= 0  for 0 < y <= 1.                                                    (7.3)

*Abel's identity.* For 0 < r <= 1, by Fubini and int_s^r (y-s)^{-1/2}(r-y)^{-1/2} dy = pi,

    int_0^r f(y)(r-y)^{-1/2} dy = int_0^r h(s)s^{-1/2} ds.                                        (7.4)

*f is differentiable at 1.* p(b) is not 0, so h is C^1 on [1-2delta,1+2delta] for some delta > 0. Write h = h_1+h_2, h_1 = h chi with a smooth function chi that is 1 on [1-delta,1+delta] and 0 outside (1-2delta,1+2delta). E h_1(rho xi) is C^1 in rho (differentiate under E). h_2 is 0 on (1-delta,1+delta), so for |rho-1| < delta/2 we have E h_2(rho xi) = (1/pi) int_0^{1-delta} h_2(s)s^{-1/2}(rho-s)^{-1/2} ds, which is smooth in rho. So 0 <= g(y) <= const (1-y) for y < 1 near 1.

*Comparison at 1.* Let 0 < r < 1. Subtract (7.4) for r from (7.4) for 1 and insert f = f(1)+g:

    int_r^1 h(s)s^{-1/2} ds = 2f(1)(1-r^{1/2}) + int_r^1 g(y)(1-y)^{-1/2} dy - int_0^r g(y)[(r-y)^{-1/2}-(1-y)^{-1/2}] dy.

Divide by 1-r and let r -> 1. The left side tends to h(1), the first term on the right to f(1), the second to 0 (it is <= const (1-r)^{3/2}/(1-r)). In the last integral g >= 0, the bracket is positive, and bracket/(1-r) -> (1/2)(1-y)^{-3/2}; Fatou's lemma gives

    h(1) <= f(1) - (1/2) int_0^1 g(y)(1-y)^{-3/2} dy.                                             (7.5)

By (7.2) and g >= 0 we get g = 0 almost everywhere on (0,1). Then (7.4) reads int_0^r h(s)s^{-1/2}ds = 2f(1)r^{1/2} for 0 < r <= 1, so h = f(1) almost everywhere on (0,1), that is

    |p(e-y)|^2 = e^{2f(1)} y^{2m}   for almost all y in (0,1).

|p|^2 is real-analytic on R, so this holds for all real y. Hence log|p(x)| = f(1) + m log(e-x) for x < e, and -(log|p|)'(b) = m/(e-b). This proves the claim in Case 2. QED

Remarks. (i) If p is a sum of m+1 exponentials with real frequencies, m >= 1, then |p| is bounded on R and |p(e-y)|^2 = const*y^{2m} is impossible. So under the hypotheses of S6 Case 2 never occurs: the supremum is attained only at points with a > b. (ii) The condition V >= m log 4 is used only in Case 2, through (7.2). (iii) In fact (7.5) is an equality (Marchaud's formula for the half derivative); this was checked numerically for two functions (section 8).

## 8. Numerical tests (folder EX/n129_C4_blind_code; t1 to t5 were run before the proofs were written down)

* `t1_S1_S4.py`: S1: 150 random (K,N), k <= 5, N <= 4, 25 node sets each in (-pi,pi), also clusters near both ends: the determinant divided by the Vandermonde product never changes its sign. S4: 500 random cases n <= 7: smallest ratio 1.0 (up to 1e-20), and all roots of F(omega) are real and >= 0, as in Theorem 2.
* `t2_S3.py`: 300 random cases n <= 7 with n-1 prescribed zeros in the strip (many of them close to the two boundary lines): the argument principle always gives exactly n-1 zeros in the strip.
* `t3_S5.py`: the constants of section 6 by quadrature; 120 random sums (m <= 5): largest Y|grad u|/m is 0.993.
* `t4_S6.py`: Marchaud's formula for two functions (differences 5e-6 and 1.1e-5, because the integral is cut at the singular end point); in 400 random sums (m <= 4) no case V > m log 4 with an interior maximum was found, so for sums of m+1 exponentials the hypothesis of S6 was never met in the tests.
* `t6_S6_analytic.py` (written after the proof): the proof of S6 uses only analyticity of p, so it was tested on trigonometric sums with more than m+1 terms: 33 cases with V >= m log 4 and an interior maximum; always a > b and |-(log|p|)'(b)(e-b)/m - 1| < 2e-6.
* `t5_algebra.py`: (2.2) for N = 1, 2, 3 exactly; (4.1) for simple nodes to 1e-24; no mu_k in (0,1) in 40 random cases.

## 9. Order of the arguments, and what was used from outside

S1: Sturm comparison, Rolle. S2: Theorem 1 and the allowed theorem of line P. S3: induction on n; inside one step the order is (4.1), (B_n), E closed (uses A_u, u < n), E open (uses A_{n-1} and (B_n)), connectedness of (0,1), 1/2 not in E. S4: (4.1) and Descartes' rule for real exponents; it does not use S3. S5: only the allowed inequality. S6: only real-analyticity of p.
