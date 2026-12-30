Curated by Paata Ivanisvili

# Certified values of the constant C(Q), d = 1 (constructor E)

**Main result (computer-assisted, Sections 2-7): certified enclosures of C(Q), d = 1:** 2.107784 <= C(1.05) <= 2.113796; 2.222095 <= C(1.1) <= 2.227673; 2.460523 <= C(1.2) <= 2.465699; 3.218190 <= C(3/2) <= 3.224356; 4.571677 <= C(2) <= 4.576400; 7.503413 <= C(3) <= 7.526565. The upper bounds are new; the lower bounds are due to constructor F. Section 1 is a second, independent proof of the nondegeneracy inequality (written before constructor_A.md was opened; the constant of A is better by a factor 2); it is not used in Section 2.

Notation of the paper draft `a1-weak-type-exact`: classes = dyadic cubes in R^d (d >= 1) or finite trees, |eps_J| <= 1; V(z,w,m) = m U(z,w/m); z = (a,b), x = (b-a)/2, y = -(a+b)/2; g(z) = U(z,Q); u(c) = g(c,c) = U(0,-c,Q); C = C(Q) = min{c > 0 : u(c) = 0}. [L] = Lemma "First properties" there.

## 1. Theorem 1 (nondegeneracy at the free boundary)
For each class, every Q >= 1 and 0 <= c <= C,

    U(c,c,Q) >= (C-c)^2 / (4 C (1+sqrt C)^2).                              (1.1)

**Facts used** ([L] (b)-(e)). (F1) g is concave on horizontal and vertical lines and on lines y = const; g is even in x. So g(x,y) <= u(-y). u is nonincreasing, u >= 0, and u(c) > 0 for c < C, u(c) = 0 for c >= C. (F2) U(z,s) <= (s/Q) g(z), so V(z,w,m) <= (w/Q) g(z). (F3) U(z,s) = s-|x| if min(a,b) <= 0.
(F4) *Scaling:* g(Kz) >= g(z) + (1-K)|x| for 0 < K <= 1. Proof: multiply phi, psi by K; the set {psi >= 0} does not change. So g(Kz) = sup(P-KE) over the data that start at z, P = E[w 1_{psi>=0}], E = E|phi|w >= |x| because w >= 1; and P-KE = (P-E)+(1-K)E.

**Step 1 (upper bound for g off the diagonal).** Let c < c_3 < c_2 < C, M = u(c), h_1 = c_3-c, h_2 = c_2-c_3. If max(a,b) >= c_2, then

    g(z) <= M (1+|x|/h_1) - (h_2/c_2)|x|.                                  (1.2)

Proof. Let a <= b. (i) If b > c, then g(a,b) <= M max(1,|x|/(b-c)). For (a+b)/2 >= c this is g <= u((a+b)/2) <= M. Otherwise a_1 = 2c-b lies between a and b, g(a_1,b) <= u(c) = M, g(b,b) >= 0, and concavity in a gives (b-a_1)/(b-a) g(a,b) <= M; here (b-a)/(b-a_1) = |x|/(b-c). (ii) Let b >= c_2 and K = c_3/b. By (F4) and (i) for Kz = (Ka,c_3), g(z) <= g(Kz)-(1-K)|x| <= M max(1,|x|/h_1)-(1-c_3/c_2)|x|. QED

**Step 2 (the stopped game).** Let c_2 < c' < C, H = c'-c_2. As u(c') > 0, there are data that start at (c',c') with w = Q, m = 1 and positive value. On every branch stop at the first node e with min(a_e,b_e) <= c_2; let p_e, z_e, w_e, m_e be its probability, position, mean and minimum of the weight. Let J be the leaves without such a node above them. There a, b > c_2 > 0 at all nodes, so psi_J < 0 and J contributes -p_J w_J |x_J|. The node before e has both coordinates > c_2, and along a step da db <= 0, so one coordinate does not decrease: max(a_e,b_e) > c_2, and (1.2) holds at z_e. By (F2)

    0 < sum_e p_e (w_e/Q) g(z_e) - sum_J p_J w_J |x_J|.                    (1.3)

**Step 3 (the inequality with the constant C, used once more).** Let Phi = sum_e p_e w_e |x_e| + sum_J p_J w_J |x_J|. Then

    sum_e p_e w_e <= (C/H) Phi.                                            (1.4)

Proof. Add c_2 to psi and multiply phi, psi by K = C/H. Now the start is (C,C), and at e one coordinate is <= 0. Replace the data in e by nearly optimal data for the same (w_e,m_e). By (F3) their value is w_e - K m_e|x_e|. So 0 = U(C,C,Q) >= sum_e p_e (w_e - K m_e |x_e|) - K sum_J p_J w_J|x_J|, and m_e <= w_e. QED

**Step 4.** By (1.2)-(1.4), and since h_2/c_2 <= 1 <= Q,

    0 < (Phi/Q) [ M C/H + M/h_1 - h_2/c_2 ].

(Phi > 0: otherwise (1.4) gives no node e, and (1.3) fails.) Hence M > (h_2/c_2)/(C/H+1/h_1). Let c' -> C. For all h_1, h_2, H > 0 with h_1+h_2+H = C-c we get M >= h_2/(C(C/H+1/h_1)). Put h_2 = (C-c)/2, H = sqrt(C) h_1. Then C/H+1/h_1 = 2(1+sqrt C)^2/(C-c), which is (1.1). QED

*Test.* Q = 1: U = (2-c)^2/4, C = 2; (1.1) gives (2-c)^2/46.6.

## 2. A finite certificate for upper bounds of C(Q), d = 1

It is enough to treat multipliers +-1 (the function U is the same for |eps_J| <= 1: sheet N026). "Line" = horizontal or vertical line in the z-plane. x = (b-a)/2.

**Data.** Grid 0 = x_0 < ... < x_n = B; slopes 0 = p_0 < ... < p_L = 1; symmetric matrices W_k(i,j), 0 <= i,j <= n, 0 <= k <= L; numbers C_k(j), 0 <= j < n; 0 < eps <= delta. Put h_j = x_{j+1}-x_j, D_k(j) = W_k(j,j), O_k(j) = W_k(j,j+1).

**The function.** (a) min(a,b) <= 0: W_k(z) = Q(1-p_k)-|x|-eps. (b) 0 <= a <= b <= B: bilinear in the cells [x_i,x_{i+1}] x [x_j,x_{j+1}], i < j; in the triangle x_j <= a <= b <= x_{j+1} bilinear with the values D_k(j), O_k(j), D_k(j+1) and the value C_k(j) at the fourth corner (x_{j+1},x_j). (c) W_k(b,a) = W_k(a,b). (d) max(a,b) > B, min(a,b) > 0: W_k(z) = W_k(Kz)-(1-K)|x|, K = B/max(a,b).
Finally F(z,s) = min_k (W_k(z)+p_k s), g = W_0, and Phi(z;q) = the piecewise linear interpolation in q of Phi_k(z) = W_k(z)+p_k Q at q = p_k; Phi(z;q) = g(z) for q <= 0.

**Conditions.**
(K0) W_k(0,j) = Q(1-p_k)-x_j/2-eps.
(K1) i -> W_k(i,j) is concave on the grid, with first slope <= 1/2 (all k, j >= 1).
(K2) O_k(j) <= C_k(j) <= min{ D_k(j)+h_j (D_k(j)-W_k(j-1,j))/h_{j-1}, D_k(j+1)-h_j (O_k(j+1)-D_k(j+1))/h_{j+1} }; for j = 0 the first bound is D_k(0)+h_0/2, for j = n-1 the second one is 2D_k(n)-O_k(n-1).
(K3) (W_k(i,n)-W_k(i,n-1))/h_{n-1}+(x_i/B)(W_k(i+1,n)-W_k(i,n))/h_i+(B-x_i)/(2B) >= 0, 1 <= i < n.
(K4) d_j := D_k(j)+p_k+delta >= 0 and C_k(j)+O_k(j)+2p_k+2delta+2min(d_j,d_{j+1}) >= 0.
(K5) k -> Phi_k(i,j) and k -> C_k(j)+O_k(j)+2p_k Q are nondecreasing and convex as functions of p_k.
(K6) *(splitting)* g(z) >= g(z+)/2+Phi(z-;g(z+)/Q)/2 whenever z = (z+ + z-)/2 on a line, z in [0,B]^2, g(z+) > 0.

**Theorem 2.** Under (K0)-(K6), U(z,s) <= F(z,s)+delta s for all z and 1 <= s <= Q.

**Proof.** *Step 1: concavity.* Claim: if z = (z_1+z_2)/2 on a line and max(a,b) <= B, then W_k(z) >= (W_k(z_1)+W_k(z_2))/2. By symmetry let the line be horizontal, at height b. For b <= 0, W_k = Q(1-p_k)-eps-|x| on the whole line. Let b = x_j+t h_j in (0,B], 0 <= t <= 1. For a <= 0 the slope in a is 1/2. On [0,x_j] and on [x_{j+1},B] W_k(.,b) is (1-t) x (line j) + t x (line j+1), hence concave by (K1), with first slope <= 1/2. On [x_j,b] and [b,x_{j+1}] the slopes times h_j are (1-t)(C-D_j)+t(D_{j+1}-O_j) and (1-t)(O_j-D_j)+t(D_{j+1}-C). They decrease at a = b, because the difference is C-O_j >= 0; at a = x_j by the first bound in (K2) (t = 0) and (K1) on line j+1 (t = 1); at a = x_{j+1} by (K1) on line j (t = 0) and the second bound in (K2) (t = 1); the conditions are affine in t. So W_k(.,b) is concave for a <= B.
For a > B, W_k(a,b) = e(a) = f(bB/a)-(1-B/a)(a-b)/2 with f = W_k(.,B). f is concave with slopes mu <= 1/2, so e'' = 2bB(mu-1/2)/a^3 <= 0 between the kinks, and at a kink e' jumps down. Moreover e'(B+) = -(b/B)f'(b-)-(B-b)/(2B) is at most the left derivative of W_k(.,b) at B: for x_i < b <= x_{i+1}, i <= n-2, the difference is affine in b (f'(b-) is constant), at b = x_{i+1} it is >= the number in (K3) for i+1 (f' decreases), at b = x_i it is the number in (K3), and 0 for i = 0. For i = n-1 use at b = B the bound C_k(n-1) <= 2D_k(n)-O_k(n-1). So the tangent of W_k(.,b) at B from the left lies above e, and the claim follows.

*Step 2: order.* In the triangle, with coordinates 0 <= alpha <= beta <= 1, Phi_k(z) = (1-alpha)(1-beta)Phi_k(j,j)+alpha(1-beta)[C_k+O_k+2p_kQ]+(beta-alpha)Phi_k(j,j+1)+alpha beta Phi_k(j+1,j+1). So by (K5), k -> Phi_k(z) is nondecreasing and convex in p_k for all z (outside the box one subtracts a term without k). Hence F(z,Q) = g(z), and F(z,s)+q(Q-s) <= Phi(z;q) for 0 <= q <= 1 (mix the two levels next to q). As all slopes in a and in b are <= 1/2, Phi(z;q) <= Q-|x|-eps.

*Step 3: F(z,s)/s does not decrease in s.* F is concave in s, so F(z,s) <= (s/Q)g(z) is enough. If g(z) <= 0: F(z,s) <= W_0(z) = g(z). If g(z) > 0, min(a,b) > 0, max(a,b) <= B: (K6) with z+ = z- = z gives Phi(z;g(z)/Q) <= g(z); use Step 2 with q = g(z)/Q. If min(a,b) <= 0: F = s-|x|-eps. If max(a,b) > B: F(z,s) = F(Kz,s)-(1-K)|x|.

*Step 4: main inequality in the box.* Let V_F(z,w,m) = mF(z,w/m), max(a,b) <= B, z = (z_1+z_2)/2 on a line, w = (w_1+w_2)/2 <= Q, min m_i = 1, m_i <= w_i <= Qm_i. Then F(z,w) >= (V_F(z_1,w_1,m_1)+V_F(z_2,w_2,m_2))/2. If w_1, w_2 <= Q, then V_F(z_i,w_i,m_i) <= F(z_i,w_i) by Step 3, and Step 1 gives the claim for each W_k+p_k s. Let w_1 > Q (then w_2 <= Q), z+ = z_1, z- = z_2, q = g(z+)/Q; V_F(z_1,w_1,m_1) <= w_1 q. For each k the function W_k(z)+p_k w-(w-w_2/2)q-F(z-,w_2)/2 is affine in w on [(Q+w_2)/2,Q]. At w = (Q+w_2)/2 (w_1 = Q) it is >= 0 by Step 1. At w = Q it is >= g(z)-g(z+)/2-[F(z-,w_2)+q(Q-w_2)]/2 >= 0 by (K6) and Step 2 if q > 0, and by Step 1 for W_0 if q <= 0 (F <= g).

*Step 5: induction.* Let U^N be the supremum over trees of depth <= N. Claim: U^N <= F+delta s. A leaf has the value 1_{y>=0}-|x| per unit of weight. If min(a,b) <= 0, then U <= s-|x| <= F+delta s. If min(a,b) > 0, then y < 0, and W_k+p_k+delta >= -|x|: for 0 < a <= b <= B the left side is concave in a on [0,b], the right side is affine; at a = 0 it is clear, and at a = b the left side is (1-t)^2 d_j+t(1-t)(C+O+2p+2delta)+t^2 d_{j+1} >= 0 by (K4); outside the box use (d). For max(a,b) <= B the step N -> N+1 is Step 4 (adding delta w to V_F changes nothing, because w is a mean value). For max(a,b) > B, min(a,b) > 0: multiply phi and psi by K; the gain does not change and E|phi|w >= |x|, so U^{N+1}(z,s) <= U^{N+1}(Kz,s)-(1-K)|x| <= F(z,s)+delta s. QED

## 3. (K6) is a finite set of inequalities

By symmetry we consider horizontal lines. Put R(z+,z-) = g(z)-g(z+)/2-Phi(z-;g(z+)/Q)/2, z = (a,b), z± = (a±,b), 0 < b <= B. (For b = 0 all functions are linear and R = 0 or R >= 0 by concavity.) (K6) says R >= 0 if 0 <= a <= B and g(z+) > 0. The program checks g < 0 at the nodes with a = B; then g(z+) <= 0 for a+ >= B by (d). By Step 1 of Theorem 2 every W_k(.,b) is concave on R (a <= B, a >= B, and the condition for the slopes at B).

**3.1. Reduction to vertices.** (i) *a+ >= 0 is enough.* Fix z. For a+ <= 0 the slope of g(z+)/2+Phi(z-;g(z+)/Q)/2 in a+ is >= 1/4+0-1/4 = 0, because g(z+) has slope 1/2, Phi does not decrease in q, and its slope in a is <= 1/2. (ii) *a- >= 0 is enough.* Fix a+ >= 0. For a- <= 0, Phi(z-;q) = Q-(b-a-)/2-eps, so R is concave in a- on (-inf,0], and for a- <= -a+ it is the constant [Q-(b-a+)/2-eps-g(z+)]/2 >= 0. A concave function that is constant near -inf is nonincreasing, so a- = 0 is the worst case.
(iii) Call the points x_0,...,x_n and a = b of the line *vertices*. Let 0 <= a- <= B. Between two vertices all Phi_k(.,b) are affine. So R is concave in a+ between two vertices (g(z) is concave, g(z+) is affine, Phi is convex in q), and it is concave in a- between two vertices (Phi(.;q) is affine for fixed q). We put Phi(z;q) = g(z) for q <= 0; then this is true also if g(z+) changes its sign, and R >= 0 by concavity of g where g(z+) <= 0. Hence R >= 0 follows from R >= 0 for the pairs of vertices with g(z+) > 0.
(iv) Let a- > B. Take further nodes B = y_n < y_{n+1} < ... < y_N = 2B. In the cell [y_l,y_{l+1}]x[x_j,x_{j+1}] let I_k be the bilinear interpolation of the true nodal values of Phi_k; then Phi_k <= I_k+err (3.2). Let g^ be g for a <= B and the bilinear interpolation through the nodes for a >= B; g is concave in a and in b there, so g^ <= g, and g^(.,b) is concave. For a vertex a+ with g(z+) > 0 the function R^ = g^(z)-g(z+)/2-[I(z-;g(z+)/Q)+err]/2 is concave in a- on the cell and <= R. So R^ >= 0 at its two ends gives R >= 0 for all a- in the cell. Then we fix a- and vary a+ as in (iii); z may lie beyond B, because g(.,b) is concave on R.

**3.2. The error of the extension.** For a >= B >= b >= 0, W_k(a,b) = rho_k(bB/a)-(a-b)/2 with rho_k(u) = W_k(u,B)+(B-u)/2, a concave, nonincreasing, piecewise affine function. For fixed b = x_q the function r(a) = rho_k(x_q B/a) has r'' = 2 mu x_q B/a^3 <= 0 between the points where x_q B/a is a grid point (mu = slope of rho_k). So r <= chord+(largest deviation at these points)+max (length^2/4)|mu| x_q B/a_0^3, a_0 = left end of the piece. For fixed a, rho_k(bB/a) is concave in b on an interval of length h_j B/a, and a concave function exceeds its chord by at most length/4 times the total drop of its slope. err is the maximum over k and q = j, j+1 of the sum. In the strip j = 0 the extension is affine in b for fixed a (rho_k is affine on [0,x_1]); so there the error at the height b = t x_1 is at most t err.

**3.3. The variable t.** Let b = x_j+t h_j. Fix a pair of vertices (each one is x_i, y_l, or the diagonal point a = b). Write G(t) = g(z+), q = G/Q; the indices 0 and 1 denote values at t = 0 and t = 1; Phi_i(q) = Phi(z-;q) on the line t = i. For a fixed abscissa G and Phi_k(z-) are affine in t. On the diagonal W_k = (1-t)D_k(j)+t D_k(j+1)+t(1-t)cc_k with cc_k = C_k(j)+O_k(j)-D_k(j)-D_k(j+1). Let S be the largest slope of all Phi in q, and kap = h_j^2 max (g_ab)^+ over the cells that z meets.

*Lemma 1.* If G_0, G_1 > 0, then R(t) >= (1-t)R_0+tR_1-t(1-t)E with
E = (1/2)[Phi_0(q_1)+Phi_1(q_0)-Phi_0(q_0)-Phi_1(q_1)]^+
  + kap/2 (if exactly one of z+, z- is the diagonal point) + (1+S/Q)(cc_0)^+/2 (if z+ is diagonal) + max_k (cc_k)^+/2 (if z- is diagonal) + (cc_0)^- (if both are).
*Proof.* g(z): if no point is diagonal, a is fixed and g(z) is concave in t. If one is diagonal, z moves with velocity (h_j/2,h_j); in a cell the second derivative of g(z) in t is h_j^2 g_ab, and at a grid line the derivative jumps down by concavity in a; so g(z) >= chord-t(1-t)kap/2. If both are diagonal, z is on the diagonal. Phi: let first G be affine. By convexity in q, Phi(z-(t);q(t)) <= (1-t)Phi(z-(t);q_0)+t Phi(z-(t);q_1), and Phi(z-(t);q) <= (1-t)Phi_0(q)+t Phi_1(q)+t(1-t)max(cc_k)^+ (last term only on the diagonal). The sum is (1-t)Phi_0(q_0)+t Phi_1(q_1)+t(1-t)[...]. If z+ is diagonal, then G <= chord+t(1-t)(cc_0)^+, and Phi grows at most with slope S. QED
*Consequence.* For R_0, R_1 >= 0 the right side is >= 0 on [0,1] if and only if sqrt(R_0)+sqrt(R_1) >= sqrt(E).

*Sign change.* If G_0 > 0 >= G_1, then G has exactly one zero T (G is affine, or quadratic with G(0) > 0 >= G(1)); only [0,T] matters. The same proof on [0,T], with tau = t/T, gives R >= (1-tau)R_0+tau R_T-tau(1-tau)E_T, R_T = g(z)-g(z-)/2 at t = T (>= 0 by concavity if a- <= B), and
E_T = (T/2)[(Phi_1(q_0)-g_1)-(Phi_0(q_0)-g_0)]^+ + T^2 (the other terms of E) + (T(1-T)/2) max_k (cc_k-cc_0)^+ (if z- is diagonal), g_i = g(z-) on the line t = i.
The case G_1 > 0 >= G_0 is symmetric. If G_0, G_1 <= 0, and G_i+(cc_0)^+/4 <= 0 on the diagonal, nothing is to be checked.
If z- is an outer node, R_0, R_1, R_T are diminished by err/2 (in the strip j = 0 by 0, err/2, T err/2, see 3.2).

**3.4. Contact.** *If Phi_kappa(z) = g(z) or Phi_kappa(z-) = g(z-) for some kappa with p_kappa Q >= g(z+), then R >= 0.* In the first case g(z) = Phi_kappa(z) >= (Phi_kappa(z+)+Phi_kappa(z-))/2 >= (g(z+)+Phi(z-;g(z+)/Q))/2 by Step 1 and Step 2 of Theorem 2; in the second case Phi(z-;g(z+)/Q) = g(z-), and g is concave. If the equality holds at all corners of a cell (in a diagonal cell also C_kappa(j)+p_kappa Q = C_0(j)), it holds in the cell. So a box of pairs (z+,z-) is finished if all cells that z can meet are in contact at the level of the largest g(z+).
This is essential: for z+ -> z the slack R tends to 0, and only an exact equality can decide.

**3.5. The program.** `verify.cpp` (final version in `code_E/wedge`) runs over all strips, all pairs of vertices with g(z+) > 0 and all outer cells: 3.4 first, then the numbers R_0, R_1, R_T, E of 3.3. The certificate consists of exact rational numbers: g = W_0 and Phi_k-g are defined from the doubles of the data file by a rule that makes contact, order and convexity in p_k exact (lower convex hull in p; see the head of the program), and W_k is shifted by eta xi-eps with eta = 2^-sh, eps = 8 eta (sh = 20,...,28 is an argument of the program) and xi = log(1+a)+log(1+b) for a, b >= x_1; this gives (K1) with a positive margin and is included in delta. The same source gives two programs. (1) 80-bit arithmetic: every quantity is a sum of terms below 32 computed with fewer than 200 operations, so its error is < 5*10^-16; every inequality is required with the margin 10^-15, except those that are exact identities (contact, b = 0). (K3) and (K7) contain difference quotients with factors 1/h <= 4096; their errors are < 8*10^-14 and < 2*10^-13, the margins 10^-13 and 10^-12. (2) `-DEXACT`: rational arithmetic (GMP), margin 0; in this version the consequences of the contact rule and the identities on b = 0 are evaluated too, as a test of the theory. The condition sqrt(R_0)+sqrt(R_1) >= sqrt(E) is tested as E <= R_0+R_1 or (E-R_0-R_1)^2 <= 4R_0R_1.

## 4. From the certificate to C(Q)

**Lemma 3.** Let c_1 > 0, 0 < theta <= 1, 0 <= eta < Q theta, and suppose U(z,s) <= (s/Q)eta-theta|x| for all z with max(a,b) >= c_1 and all 1 <= s <= Q. Then

    C(Q) <= c_1/(1-eta/(Q theta)).                                            (4.1)

(d = 1; the proof is the same for +-1 and for |eps_J| <= 1. The idea of the barrier, a scaled copy of V itself, is due to constructor A.)
*Proof.* If eta = 0, then U(c_1,c_1,Q) <= 0 and C <= c_1. Let eta > 0, A = eta/Q, nu = theta/A, P = (c_1,c_1), D = {a > c_1, b > c_1}, and L(z,w,m) = A V(nu(z-P),w,m). L satisfies the main inequality in the whole plane, since z -> nu(z-P) keeps mean values and admissible lines.
(1) *L >= V at all points outside D with max(a,b) >= c_1.* There one coordinate of nu(z-P) is <= 0, so by (F3) L = A(w-m nu|x|) = (w/Q)eta-theta m|x|, and this is >= m U(z,w/m) by the hypothesis.
(2) Let V' = min(V,L) in D and V' = V outside D. We show that V' is a supersolution. *Obstacle:* in D we have y < 0, and L(z,m,m) >= -A m nu|x| = -theta m|x| >= -m|x|. *Main inequality at z:* if V'(z,w,m) = V(z,w,m), it follows from V' <= V. If V'(z,w,m) = L(z,w,m), then z is in D. Let z_i be the points of the splitting; they lie on a line through z with da db <= 0, so if one coordinate of z_i is <= c_1, the other one is > c_1. Hence V'(z_i,.) <= L(z_i,.) for all i: in D by definition, outside D by (1). The main inequality for L gives the claim.
(3) V is the least supersolution, so V <= V' <= L in D. At z = P+(C/nu)(1,1), L(z,w,m) = A V((C,C),w,m) = 0. So U(z,Q) <= 0 and C <= c_1+C/nu = c_1+C eta/(Q theta). QED

**Use.** Suppose that for one level k the certificate satisfies W_k(z) <= -theta|x| for max(a,b) >= c_1. By Theorem 2, U(z,s) <= W_k(z)+(p_k+delta)s, so (4.1) holds with eta = Q(p_k+delta):

    C(Q) <= c_1/(1-(p_k+delta)/theta).                                        (4.2)

The hypothesis is finite: let c_1 = x_J, theta <= 1-2Q/c_1, W_k(i,j) <= -theta(x_j-x_i)/2 for i < j, j >= J, D_k(j) <= 0 for j >= J, C_k(j)+O_k(j) <= 0 for J <= j < n. Indeed let a <= b, b >= c_1. For a <= 0: W_k = Q(1-p_k)-|x|-eps <= -theta|x|, because |x| >= c_1/2. In a cell off the diagonal |x| is affine, and the bilinear interpolation keeps the inequality. In a diagonal cell, with 0 <= alpha <= beta <= 1, W_k <= (1-alpha)beta O_k+alpha(1-beta)C_k <= (beta-alpha)O_k <= -theta(beta-alpha)h_j/2 = -theta|x|, because C_k <= -O_k and O_k <= 0. For b > B use (d) and theta <= 1.

## 5. First certificates (without the wedge)

With the conditions of Section 2, checked for all splittings in exact rational arithmetic: C(3/2) <= 3.251067, C(2) <= 4.599202, C(3) <= 7.711651 (logs `code_E/logs/cert_*_exact.txt`; data `code_E/data`, except the 387-line certificate for 4.599202, which `code_E/solve3.cpp` reproduces). They are superseded by Section 7. They are kept because they use only Sections 2-4 and are an independent confirmation by another grid and another solver. Commands: `./verify_exact cert_Q1p5.bin 0.00006103515625 24`, `cert_Q2_fine.bin 0.00006103515625 24` (gives 4.612177), `cert_Q3.bin 0.0001220703125 20`; first test `cert_Q2_coarse.bin 0.000244140625 24` (4.679339, half a minute).

## 6. A better certificate: an exact wedge beyond the corner

In Section 2 the diagonal cells beyond C force delta >= const h^2 (condition (K4)), and Lemma 3 then costs c_1 delta/theta. For b > C the true function W_k(.,b) is affine between a = C and the diagonal. We use this form exactly; then delta depends only on the few cells next to the corner.

**Data.** As in Section 2, and an index 0 < M < n, c := x_M. The numbers W_k(i,j) are given for min(i,j) <= M only; omega_k := W_k(M,M).
**The function.** (a), (b), (c), (d) as before for min(a,b) <= c, and
(e) for c <= a <= b <= B, b > c: W_k(a,b) = omega_k+N_k(b)(b-a)/(b-c), N_k(b) = W_k(c,b)-omega_k. So W_k = omega_k on the diagonal beyond c.
**Conditions.** (K0), (K5) for min(i,j) <= M; (K1) for j <= M (all i) and for j > M, 1 <= i < M; (K2), (K4) for the cells j < M; (K3) for 1 <= i <= M, where for i = M the quotient (W_k(i+1,n)-W_k(i,n))/h_i is replaced by -N_k(B)/(B-c); g <= 0 at all nodes with max(a,b) >= c; (K6) only for horizontal lines with b <= c (and the symmetric vertical ones); and
(K7) for j >= M put L_j = (W_k(M,j)-W_k(M-1,j))/h_{M-1}, E_j = (x_j-c)L_j+N_k(x_j) (so E_M = 0), A_j = (h_j(L_{j+1}-L_j))^+. Then N_k(x_j) <= 0 and E_j >= 0 for j > M, E_{M+1} >= A_M, and sqrt(E_j)+sqrt(E_{j+1}) >= sqrt(A_j) for M < j < n.

**Theorem 4.** Under these conditions U(z,s) <= F(z,s)+delta s for all z and 1 <= s <= Q. So Lemma 3 can be used as in Section 4.

*Proof.* We go through the steps of Theorem 2 and give only the changes.
*Step 1.* Lines b = const <= c: nothing changes (the cells with a >= c >= b are bilinear). Let c < b = x_j+t h_j <= B, N = N_k. For a <= c, W_k(.,b) is a convex combination of the lines j and j+1, so it is concave with first slope <= 1/2. *At a = c:* the left slope is L(b) = (1-t)L_j+tL_{j+1}, the right slope is -N(b)/(b-c), and (b-c)L(b)+N(b) = (1-t)E_j+tE_{j+1}-t(1-t)h_j(L_{j+1}-L_j) >= 0 by (K7) (see the consequence in 3.3). *On [c,b]* the function is affine with the slope -N(b)/(b-c) >= 0. *For a >= b:* W_k(a,b) = omega_k+N(a)r(a), r(a) = (a-b)/(a-c). By (K1) on the line b = c, N is concave on [c,B], and N(c) = 0. On an interval where N = beta(a-c)+gamma we have gamma >= N(c) = 0, so N r = beta(a-b)+gamma(1-(b-c)/(a-c)) is concave; at a kink of N the slope of N r changes by r times a negative number. *At a = b* the slope changes from -N(b)/(b-c) >= 0 to N(b)/(b-c) <= 0. *At a = B:* f = W_k(.,B) is affine on [c,B] with slope -N(B)/(B-c). The difference (left slope at B)-e'(B+) = N'(B-)(B-b)/(B-c)+N(B)(b-c)/(B-c)^2-(b/B)N(B)/(B-c)+(B-b)/(2B) is affine in b in [c,B]; it is 0 at b = B, and at b = c it is the number in (K3) for i = M. For b <= c and for a > B the old arguments apply. So W_k(.,b) is concave on R for 0 < b <= B.
*Step 2.* On (e), Phi_k(a,b) is the convex combination of Phi_k(c,b) and Phi_k(c,c) with weights that do not depend on k.
*Step 3.* If max(a,b) >= c, then g(z) <= 0: bilinear interpolation, (e) and (d) keep the sign. Hence F(z,s) <= g(z) <= (s/Q)g(z). For max(a,b) <= c use (K6) as before.
*Step 4.* On a line with b > c, q = g(z+)/Q <= 0 for all z+; in this case Step 4 needs only the concavity of W_0. So (K6) is used only for b <= c.
*Step 5.* Let c <= a <= b <= B. Then W_k+p_k+delta = d_M+N(b)(b-a)/(b-c) >= -(b-a)/2, because d_M >= 0 by (K4) and -N(b)/(b-c) <= L(b) <= 1/2. For 0 < a <= c < b the function W_k(.,b)+p_k+delta is concave in a on [0,c] and is >= -|x| at a = 0 and at a = c. QED

In the use of Lemma 3 diagonal cells occur only for J <= j < M; on (e) W_k(.,b) is affine between a = c and the diagonal, and W_k <= -theta|x| holds at both ends if it holds at the nodes and omega_k <= 0.

**The corner.** The solver takes omega_k = max(-p_k-delta/2, g_c-p_k Q). With omega_k = -p_k-delta, concavity just above c and (K4) just below c would force an exact equality of two slopes.

## 7. Final results

Lower bounds: constructor F, Theorem F2 with exact rational check; confirmed by the hostile audit `n027_DF_audit_hostile.md`. Upper bounds: Theorem 4 and Lemma 3 with the certificates in `code_E/wedge/data`. All conditions are checked for all splittings by `code_E/wedge/verify.cpp`: in 80-bit arithmetic with a proved error bound, and (column "exact") a second time in exact rational arithmetic.


C(Q) does not decrease in Q (the class of weights grows). The program works with the binary number stored for Q. For Q = 1.05 and 1.1 this number is larger than Q (by less than 10^-16), and for Q = 1.2 we use 1.2000000001; so the upper bounds hold for the exact values of Q.

| Q | C(Q) >= | C(Q) <= | grid lines n (M below c), slopes | pairs of vertices checked by numbers | c_1, theta, p_k+delta | exact |
|---|---|---|---|---|---|---|
|1.05 | 2.107784 | 2.113796 | 282 (204), 230 | 5.9 million | 2.11035, 0.0017, 2.7e-06 | 80-bit only |
| 1.1 | 2.222095 | 2.227673 | 286 (208), 230 | 5.9 million | 2.22461, 0.0020, 2.7e-06 | 80-bit only |
| 1.2 | 2.460523 | 2.465699 | 294 (216), 230 | 6.0 million | 2.46289, 0.0024, 2.7e-06 | 80-bit only |
| 3/2 | 3.218190 | 3.224356 | 317 (239), 230 | 6.8 million | 3.22266, 0.0052, 2.7e-06 | yes: 3.224356 |
| 2 (A) | 4.571677 | 4.580103 | 346 (268), 230 | 7.8 million | 4.57812, 0.0095, 4.1e-06 | 80-bit only |
| 2 (D) | 4.571677 | 4.576400 | 714 (626), 248 | 79.1 million | 4.57568, 0.0071, 1.1e-06 | 80-bit only |
| 3 | 7.503413 | 7.526565 | 458 (385), 221 | 16.4 million | 7.52148, 0.0265, 1.8e-05 | 80-bit only|

These are the values for multipliers +-1 and for |eps_J| <= 1 in one dimension (same function U, sheet N026).

**How to repeat it.** `code_E/wedge/README.txt`. The full data of a certificate are large (0.2 to 1 GB). They are determined by their generators (g on the grid; for the other levels the diagonal, the line a = c above c, and the line b = B), which are stored (1 to 6 MB); `solve4` with LOADG rebuilds the W_k as concave hulls in about a minute, and `verify` checks the result. Nothing about the solver has to be trusted.

**Independent evidence.** `rtest4.cpp` programs F directly from the text of Section 6 and tests concavity, (K6), the general splittings and the obstacle at random continuous points (no grid, no vertices, no contact rule): smallest slack -7*10^-16, i.e. rounding.

**Accuracy.** The error of the grid is of first order: at (4.5,4.5) the upper values are 0.002895, 0.002676, 0.002567 for three grids with halved steps; the lattice lower value is 0.00250. Reason (numerical observation, not proved): on the diagonal p*(z) agrees with g(z)/Q within one slope step, where p*(z) is the largest q with Phi(z;q) = g(z), and the gap grows with the distance from the diagonal. p* = g/Q is the boundary condition V_m = 0 at w = Qm ("reflection"); bilinear elements disturb it by O(h). The number of slopes has almost no influence. The relaxation delta costs c_1 delta/theta; with the wedge it is limited only by the size of the cells at the corner.

**What is not proved here.** (1) No equation for C(Q): I found none of the form "first zero of a function of one variable that is given by a fixed point problem in one variable". Constructor F has the identity C = 2Q+2C^2 Var(phi') with a function phi that still depends on the jumps. (2) The lower bounds are not mine (my own explicit strategies, `lower.cpp`, give only C(2) > 4.5). (3) Dimension d >= 2 is not treated. (4) The agreement of the text with the program was checked by me only. A second reader should compare Section 3 with `split()`, and (K1)-(K5), (K7) with `basic()` in `verify.cpp`.
