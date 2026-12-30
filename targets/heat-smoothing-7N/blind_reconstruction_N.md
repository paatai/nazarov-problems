Curated by Paata Ivanisvili

# N213, heat smoothing (files N and N2): blind reconstruction

Started: 30 December 2026, 06:18 PT. Read: blind_inputs/n213_N_blind_statements.md (md5 83a6c83378d14a0488060007237c77e1), blind_inputs/n213_N2_blind_statements.md (md5 4079d84957c6a6606348e50fbeffdfc6), briefs/CHECK_BRIEF.md and the sheet problems/N213-*/problem.tex. Nothing else on this problem.

| statement | verdict | level | section |
|---|---|---|---|
| N, Statement 1 (the function R) | PROVED | 1 | 1 |
| N, Statement 2 (inequality (D) fails for every p > 2) | PROVED (from the theorem that may be used) | 1 | 2 |
| N, Statement 3 (1 < q < 2, all real W) | PROVED (from the theorem that may be used) | 1 | 3 |
| N2, Statement 1 (Gauss space, 1 < q < oo) | PROVED | 1 | 5-10 |
| N2, Statement 2 (cube, 1 < q < oo) | PROVED | 1 | 11 (with 5-10) |
| N2, Statement 3 (one variable) | PROVED (for every s > 0) | 1 | 4 |

# Part I. The file N

Notation: u_+ = max(u,0), u_- = max(-u,0), a^b for powers. D_j f(x) = (f(x)-f(x^j))/2, x^j = x with the j-th sign changed. D_j is an orthogonal projection in L^2 and Delta = sum_j D_j, so E u Delta v = sum_j E D_ju D_jv. (HI) = the theorem of Heilman and Ivanisvili that may be used.

## 1. Statement 1

**Lemma 1 (two-point inequality).** Let 1 < r < 2, 0 <= t <= 1, phi(u) = u_+^{r/2} + t^{r/2}u_-^{r/2}, psi(u) = sgn(u)|u|^{r-1}, K_r = r^2/(4(r-1)) (>= 1). For all real u, v: (phi(u)-phi(v))^2 <= K_r (u-v)(psi(u)-psi(v)).
Proof. Let u > v. If v >= 0, then u^{r/2}-v^{r/2} = (r/2) int_v^u y^{r/2-1}dy <= (r/2)(u-v)^{1/2} (int_v^u y^{r-2}dy)^{1/2} = (r/2)(u-v)^{1/2}((u^{r-1}-v^{r-1})/(r-1))^{1/2}. If u <= 0 the same holds with an additional factor t^r <= 1 on the left. If u > 0 > v, then 0 <= phi(u), phi(v) <= m^{r/2} with m = max(u,|v|), so the left side is <= m^r <= (u+|v|)(u^{r-1}+|v|^{r-1}) = (u-v)(psi(u)-psi(v)). []

**Corollary.** For every real F on the cube and R = phi(F): E R Delta R <= K_r E psi(F) Delta F <= K_r ||F||_r^{r-1}||Delta F||_r.
Proof. E R Delta R = sum_j E|D_jR|^2 = (1/4) sum_j E(phi(F(x))-phi(F(x^j)))^2 <= K_r sum_j E D_jF D_j psi(F) = K_r E psi(F)Delta F; Hoelder with || |F|^{r-1} ||_{r'} = ||F||_r^{r-1}. []

**Proof of Statement 1.** Let r = 2/(1+s), so 1 < r < 2, r(1-s)/2 = r-1, 2-rs = r. Let F != 0 be a tail function of level D, a = E F_+^r, b = E F_-^r. We may assume a >= b (replace F by -F). Let t = 1/2,
  R = (F_+ + tF_-)^{r/2} = phi(F).
Then E R^2 = a + t^r b <= E|F|^r, and the corollary gives the second inequality with C = K_r.
Let h = F R^{-s} where F != 0 and h = 0 where F = 0. Then R^s h = F everywhere (R = 0 exactly where F = 0). For g in P_j, j <= D-1: E h R^sg = E F g = 0. So h is orthogonal to R^sP_j and dist(R,R^sP_j) >= E Rh/||h||_2. Where F > 0, Rh = R^{1-s}F = F^{r-1}F = F^r and h^2 = F^{2-rs} = F^r; where F < 0, Rh = -t^{r-1}|F|^r and h^2 = t^{-rs}|F|^r. So
  E Rh = a - t^{r-1}b >= (1-t^{r-1})a > 0,   E h^2 = a + t^{-rs}b <= (1+t^{-rs})a.
As a >= (1/2)E|F|^r,
  dist(R,R^sP_j)^2 >= (1-t^{r-1})^2 a/(1+t^{-rs}) >= c E|F|^r,   c = (1-2^{1-r})^2/(2(1+2^{rs})),   0 <= j <= D-1. **Statement 1 is proved.** []

## 2. Statement 2

Let p > 2, s = 2/p in (0,1), r = 2/(1+s) = 2p/(p+2) in (1,2), c and C from Statement 1. Let delta > 0. By (HI) there are n >= D >= 1 and a tail function F != 0 of level D on {-1,1}^n with ||Delta F||_r <= delta D||F||_r. Take R from Statement 1. Then
  D_s(R) >= sum_{j=0}^{D-1} dist(R,R^sP_j)^2 >= cD E|F|^r,   E R Delta R <= C||F||_r^{r-1} delta D||F||_r = C delta D E|F|^r
(the first sum is allowed since D <= n). R is not constant: for a constant R the distance of R from R^sP_0 is 0, but it is >= (cE|F|^r)^{1/2} > 0 for j = 0 <= D-1. So E R Delta R > 0 and D_s(R)/E R Delta R >= c/(C delta). As delta > 0 is arbitrary, the supremum is infinite. **Statement 2 is proved.** [] (So inequality (D) of the sheet, item (vii)(a), fails for every p > 2 and every constant.)

## 3. Statement 3

Let 1 < q < 2, c > 0, C < oo; we may assume C >= 1. Let M be so large that 2^{-M/q'} <= c, K = K_q from Lemma 1, and delta > 0 with 2KCM delta < 1. By (HI) with r = q there is a tail function F != 0 of level D on {-1,1}^{m} with ||Delta F||_q <= delta D||F||_q. We may assume E F_+^q >= E F_-^q.

*One block.* V_1 := F_+ >= 0. It is not 0, and it is not constant: a constant F_+ > 0 would give E F > 0, but E F = 0 since D >= 1. Let R_1 = V_1^{q/2} = phi(F) with t = 0 in Lemma 1. Then
  0 < E R_1 Delta R_1 <= K||F||_q^{q-1}||Delta F||_q <= K delta D E|F|^q <= 2K delta D E F_+^q = 2K delta D E R_1^2.
So k_1 := E R_1 Delta R_1/E R_1^2 <= 2K delta D.
Let W_1 be a real function on {-1,1}^m of degree <= D-1. Then E F W_1 = 0 and F_+ - F/2 = |F|/2, so
  |E V_1W_1| = (1/2)|E |F|W_1| <= (1/2)||F||_q||W_1||_{q'} <= (1/2) 2^{1/q}||F_+||_q||W_1||_{q'} = 2^{-1/q'}||V_1||_q||W_1||_{q'}.          (3.1)

*M blocks.* Let n = mM, x = (x^1,..,x^M) with x^i in {-1,1}^m, V(x) = prod_i V_1(x^i), R = V^{q/2} = prod_i R_1(x^i). Delta is the sum of the operators Delta in the blocks, so k = E R Delta R/E R^2 = Mk_1 > 0 and Ck <= 2KCM delta D < D. Let W be a real function on {-1,1}^n of degree <= Ck, hence <= D-1. Put W_0 = W and, for i = 1..M,
  W_i(x^{i+1},..,x^M) = 2^{1/q'}||V_1||_q^{-1} E_{x^i} V_1(x^i)W_{i-1}(x^i,x^{i+1},..,x^M).
All W_i have degree <= D-1, also in each single block for fixed other variables. By (3.1) |W_i(x^{i+1},..)| <= ||W_{i-1}(.,x^{i+1},..)||_{L^{q'}(x^i)}, so ||W_i||_{q'} <= ||W_{i-1}||_{q'}. Therefore
  |E VW| = (2^{-1/q'}||V_1||_q)^M |W_M| <= 2^{-M/q'}||V||_q||W||_{q'} <= c||V||_q||W||_{q'}. **Statement 3 is proved.** []

# Part II. The file N2

Polynomials with values in a Hilbert space H are extended to complex arguments (values in the complexification of H). Statement 3 is used in the proof of Statement 1, so it comes first.

## 4. Statement 3 (one variable)

**Proof.** (It holds for every s > 0.) *Reductions.* Put P(z) = p(s^{1/2}z) and a = (2D)^{1/2}. Then |P(x)| <= e^{x^2/2} on R and we have to show |P(x+iy)| <= exp(x^2/2 + a|y|). Taking the scalar product with a unit vector we may assume that P is a scalar complex polynomial, P != 0, deg P <= D; replacing P(z) by conj(P(conj z)) we may assume y > 0.

*The majorant.* In the closed upper half-plane let g(z) = (z^2-a^2)^{1/2} be the continuous branch with g(z) ~ z at infinity; so g(x) = i(a^2-x^2)^{1/2} for |x| <= a and g(x) = sgn(x)(x^2-a^2)^{1/2} for |x| >= a. Let Phi(z) = int_0^z (w-g(w))dw, U(z) = Re Phi(z) for Im z >= 0 and U(conj z) = U(z).
 (1) U(x) = x^2/2 for |x| <= a, and U(x) <= x^2/2 for |x| > a, because U'(x) = x-g(x) lies between 0 and x there.
 (2) U is continuous on C and harmonic in C \ [-a,a]: for Im z != 0 this is clear, and at real x with |x| > a the normal derivative -Im(x-g(x)) vanishes, so the even reflection is harmonic. Since w-g(w) = a^2/(w+g(w)) = a^2/(2w)+O(|w|^{-3}), U(z) = (a^2/2)log|z|+O(1) = D log|z|+O(1) at infinity.
 (3) log|P|-U is subharmonic in C \ [-a,a], bounded above near infinity (deg P <= D), and its upper limits at the points x of [-a,a] are <= log|P(x)|-x^2/2 <= 0. By the maximum principle (infinity is a removable point) |P(z)| <= e^{U(z)} for all z.
 (4) Let z = x+iy, y > 0, g(z) = A+iB. Then A^2-B^2 = x^2-y^2-a^2, AB = xy. We claim |B| <= (y^2+a^2)^{1/2}. Otherwise A^2 = B^2+x^2-y^2-a^2 > x^2, so |AB| > |x|(y^2+a^2)^{1/2} >= |x|y if x != 0, and AB != 0 if x = 0; both contradict AB = xy. Hence d/dy U(x+iy) = -Im(z-g(z)) = B-y <= (y^2+a^2)^{1/2}-y <= a.
By (1) and (4), U(x+iy) <= U(x)+ay <= x^2/2+ay, and (3) gives the claim. **Statement 3 is proved.** []

**Corollary 2 (several variables).** Let s > 0 and let psi be a polynomial on R^N of degree <= D, D >= 1, with values in a Hilbert space, |psi(x)| <= A e^{|x|^2/2s} on R^N. Then for x in R^N, a unit vector e in R^N and real y
  |psi(x+iye)| <= A exp(|x|^2/2s + |y|(2D/s)^{1/2}).
Proof. Write x = x'+te with x' orthogonal to e and apply Statement 3 to p(t) = A^{-1}e^{-|x'|^2/2s} psi(x'+te). []

## 5. Property P(V,b,m) and duality

Fix 1 < q < oo. gamma_N = standard Gaussian measure on R^N (index often omitted). Let V_N be the set of smooth non-constant V on R^N that are bounded with bounded derivatives and have inf V > 0. For V in V_N the function V^{q/2} has the same properties, so 0 < k_q(V) < oo.

**Definition.** For V in V_N, b >= 0 and an integer m >= 0, P(V,b,m) means: E V|phi|^2 <= b || |phi|^2 ||_{q'} for every polynomial phi on R^N of degree <= m with values in a Hilbert space.

**Lemma 3.** Let P(V,b,m) hold and e > 0. There is a smooth real function U on R^N, bounded with bounded derivatives, with ||U||_q <= b+e and
  E (U-V)|phi|^2 >= 0 for every polynomial phi of degree <= m with values in a Hilbert space.          (5.1)
Proof. Let B = {U in L^q(gamma) real : ||U||_q <= b}, a weakly compact convex set, and Q = {|phi|^2 : deg phi <= m, || |phi|^2 ||_{q'} <= 1}. Q is convex, because t|phi_1|^2+(1-t)|phi_2|^2 = |t^{1/2}phi_1 (+) (1-t)^{1/2}phi_2|^2 (orthogonal sum of the Hilbert spaces). For h in Q, max_{U in B} E Uh = b||h||_{q'} >= E Vh by P(V,b,m). By the minimax theorem for the bi-affine function E(U-V)h on B x Q there is U_1 in B with E(U_1-V)h >= 0 for all h in Q, hence for all |phi|^2 with deg phi <= m. On the finite-dimensional space of scalar polynomials of degree <= m all norms are equivalent: || |phi|^2 ||_{q'} <= A E|phi|^2; by the triangle inequality in L^{q'} (sum over an orthonormal basis) this holds with the same A for Hilbert space values. Take U_2 in C_c^oo with ||U_2-U_1||_q <= e' and U = U_2+e'A. Then E U|phi|^2 >= E U_1|phi|^2 - e'|| |phi|^2 ||_{q'} + e'A E|phi|^2 >= E V|phi|^2, and ||U||_q <= b+e'(1+A) <= b+e for small e'. []

## 6. Collective modes: functions of low degree in many variables

*Setting.* (X_0,sigma) is a probability space, c a bounded real function on it, E c = 0, E c^2 = 1. We use (A) X_0 = R/2piZ, c(t) = 2^{1/2}cos t, and (B) X_0 = {-1,1}, c(x) = x. n >= 1 is fixed. For M in N let J_1,..,J_n be disjoint finite index sets, |J_i| <= M, J their union, Kh an auxiliary Hilbert space, Hh = Kh (x) L^2(X_0^J) (complex). Every element of Hh is an orthogonal sum over the sets A in J of components that have mean 0 in the variables x_j, j in A, and do not depend on x_j, j in J\A. Hh_l = sum of the components with |A| <= l (Hh_{-1} = 0). S_i = M^{-1/2} sum_{j in J_i} c(x_j), S = (S_1,..,S_n), acting by multiplication.

**Lemma 4.** Let M -> oo along a sequence, |J_i|/M -> 1 for all i, m >= 0 an integer, Psi_M in Hh_m, ||Psi_M|| = 1. After passing to a subsequence there is a polynomial phi on R^n of degree <= m with values in a finite-dimensional Hilbert space, E|phi|^2 = 1, such that <G(S)Psi_M,Psi_M> -> E_gamma G|phi|^2 for every bounded continuous G on R^n.
Proof. *Step 1 (operators).* On L^2(X_0) let pi f = <f,1>1, alpha f = <f,c>1, alpha* f = <f,1>c, eta f = <f,c>c, and beta = c - alpha - alpha* (c as multiplication operator). Then alpha* is the adjoint of alpha, alpha alpha* - alpha* alpha = pi - eta, beta 1 = 0, and beta f = cf-<f,c>1 has mean 0 if E f = 0; |beta f| <= |c|_oo |f| in L^2. Index j: the operator acts on the variable x_j. Put
  a_i = M^{-1/2} sum_{j in J_i} alpha_j,   b_i = M^{-1/2} sum_{j in J_i} beta_j,   so S_i = a_i + a_i* + b_i.
a_i maps Hh_l into Hh_{l-1}, a_i* maps Hh_l into Hh_{l+1}, b_i maps Hh_l into itself with norm <= l|c|_oo M^{-1/2} (on a component with set A only the j in A n J_i act). The a_i commute; a_i commutes with a_k* for k != i; and
  a_ia_i* - a_i*a_i = M^{-1} sum_{j in J_i}(pi_j-eta_j) = 1-o_i,  o_i = (1-|J_i|/M) + M^{-1}sum_{j in J_i}(1-pi_j+eta_j) >= 0,          (6.1)
where o_i maps Hh_l into itself with norm <= (1-|J_i|/M)+2l/M -> 0. Hence ||a_i*f||^2 <= ||a_if||^2+||f||^2. As a_i: Hh_{l+1} -> Hh_l is the adjoint of a_i*: Hh_l -> Hh_{l+1} and a_i = 0 on Hh_0, induction gives ||a_i|Hh_l||^2 <= l, ||a_i*|Hh_l||^2 <= l+1. So words of bounded length in a_i, a_i* are bounded on Hh_l uniformly in M. We write X ~ Y if ||(X-Y)|Hh_l|| -> 0 for every fixed l. Then b_i ~ 0 and
  a_ia_k* - a_k*a_i ~ delta_{ik},  and this may be used inside words of bounded length.          (6.2)
For multi-indices g let a^g = prod a_i^{g_i}, a*^g = prod (a_i*)^{g_i}. By (6.2) there are universal numbers w^g_{uv} (normal ordering, finitely many for each g) with
  S^g = prod S_i^{g_i} ~ sum_{u,v} w^g_{uv} a*^u a^v.          (6.3)
*Step 2 (the same on Gauss space).* On polynomials in L^2(gamma_n) the operators d_i = d/dy_i and d_i* = y_i-d_i are adjoint, d_id_k*-d_k*d_i = delta_{ik}, and y_i = d_i+d_i*. So for a polynomial phi with values in a Hilbert space
  E y^g|phi|^2 = sum_{u,v} w^g_{uv} E<d^v phi, d^u phi>   with the same numbers w.          (6.4)
*Step 3 (limits).* Let T^M_{uv} = <a^vPsi_M, a^uPsi_M>. These numbers are bounded, and T^M_{uv} = 0 if |u| > m or |v| > m. Pass to a subsequence with T^M_{uv} -> T_{uv} for all u, v; T_{00} = 1. By (6.3) <S^gPsi_M,Psi_M> -> sum w^g_{uv}T_{uv} for all g.
*Step 4 (the polynomial phi).* For multi-indices |u|, |v| <= m let
  r_{uv} = (u!v!)^{-1/2} sum_g ((-1)^{|g|}/g!) T_{u+g,v+g}   (finite sum).          (6.5)
*Claim: the matrix (r_{uv}) is positive semidefinite.* Let P = sum_{|g|<=m} ((-1)^{|g|}/g!) a*^g a^g on Hh_m; P is self-adjoint and maps Hh_m into Hh_m. By (6.2), a_ia*^g ~ a*^ga_i + g_i a*^{g-e_i} (e_i = i-th unit multi-index), so on Hh_m
  a_iP ~ sum_{|g|<=m} ((-1)^{|g|}/g!) a*^g a^{g+e_i} + sum_{g_i>=1} ((-1)^{|g|}/g!) g_i a*^{g-e_i}a^g.
In the second sum put g = g'+e_i, g_i/g! = 1/g'!; it is -sum_{|g'|<=m-1} ((-1)^{|g'|}/g'!) a*^{g'}a^{g'+e_i} and cancels the first sum except for the terms with |g| = m; these vanish on Hh_m, since a^{g+e_i} lowers the degree by m+1. So a_iP ~ 0 on Hh_m, hence P^2 = P + sum_{g!=0}((-1)^{|g|}/g!)a*^ga^gP ~ P on Hh_m. Let c_v be complex numbers and X_M = sum_v c_v (v!)^{-1/2}a^vPsi_M in Hh_m, a bounded sequence. Then
  sum_{u,v} c_v conj(c_u) r_{uv} = lim <PX_M,X_M> = lim <P^2X_M,X_M> = lim ||PX_M||^2 >= 0,
which is the claim. So there are vectors z_v (|v| <= m) in a finite-dimensional Hilbert space with <z_v,z_u> = r_{uv}. Let He_v be the (product) Hermite polynomials, h_v = He_v/(v!)^{1/2} an orthonormal system in L^2(gamma_n), and
  phi = sum_{|v|<=m} h_v z_v.
Since d^v h_{v+g} = ((v+g)!/g!)^{1/2} h_g, and by (6.5),
  E<d^vphi,d^uphi> = sum_g ((v+g)!(u+g)!)^{1/2}/g! r_{u+g,v+g} = sum_g sum_{g'} ((-1)^{|g'|}/(g!g'!)) T_{u+g+g',v+g+g'} = T_{uv},
because sum_{g+g'=k} (-1)^{|g'|}/(g!g'!) = (1-1)^k/k! = 0 for k != 0.
*Step 5 (conclusion).* By Step 3 and (6.4), <S^gPsi_M,Psi_M> -> E y^g|phi|^2 for all g; E|phi|^2 = T_{00} = 1. So the moments of the distributions of S under the probability densities |Psi_M|^2 (norm in Kh) converge to those of the probability measure |phi|^2 gamma_n. This measure has exponential moments and is determined by its moments. So the distributions converge weakly. []

## 7. From Gauss space to a torus or a cube, with the same degree

**Lemma 5.** Let m_0 >= 0 be an integer and G a bounded continuous real function on R^n with E_gamma G|phi|^2 >= 0 for all polynomials phi of degree <= m_0 with values in a Hilbert space. Let e > 0. There is M_0 such that for all M >= M_0:
(a) Let 0 < m < m_0+1 be a fixed real number (M_0 may depend on m), N = nM, T^N = (R/2piZ)^N with coordinates t_{ij} (i <= n, j <= M), S_i(t) = (2/M)^{1/2} sum_j cos t_{ij}. For every kappa in R^N and every trigonometric polynomial Psi(t) = sum_k a_k e^{ik.t} with values in a Hilbert space and a_k = 0 unless |k+kappa|^2 <= m:  E_{T^N} G(S)|Psi|^2 >= -e E|Psi|^2.
(b) On {-1,1}^{nM} let S_i(x) = M^{-1/2} sum_j x_{ij}. For every Psi of Walsh degree <= m_0 with values in a Hilbert space:  E G(S)|Psi|^2 >= -e E|Psi|^2.

Proof. Both inequalities are sums of the same inequalities for the components of Psi with respect to an orthonormal basis; so we may assume that Psi is scalar (complex).
(b) If it fails, there are M -> oo and Psi_M of Walsh degree <= m_0, ||Psi_M||_2 = 1, with E G(S)|Psi_M|^2 < -e. Lemma 4 in the case (B), with J_i = {i} x {1,..,M}, Kh = C, m = m_0, gives in the limit E_gamma G|phi|^2 <= -e with a polynomial phi of degree <= m_0, a contradiction.
(a) If it fails, there are M -> oo, kappa_M and scalar Psi_M as in (a) with ||Psi_M||_2 = 1 and E G(S)|Psi_M|^2 < -e. Multiplication of Psi_M by a character e^{il.t} changes neither |Psi_M|^2 nor the form of the condition (kappa is replaced by kappa-l); so we may assume kappa_M in [-1/2,1/2]^N. Fix t_0 in (0,1/2) with m/(1-t_0)^2 < m_0+1. For an integer k_j we have |kappa_j| <= |k_j+kappa_j|; since some k satisfies |k+kappa_M|^2 <= m, |kappa_M|^2 <= m, and the set J^0 of the indices with |kappa_j| > t_0 has at most m/t_0^2 elements. If |k+kappa_M|^2 <= m, each index outside J^0 with k_j != 0 contributes at least (1-t_0)^2 to |k+kappa_M|^2, so there are at most m_0 such indices. Hence Psi_M lies in Hh_{m_0} of Section 6, case (A), with J_i = ({i} x {1,..,M}) \ J^0 and Kh = L^2(T^{J^0}); |J_i|/M -> 1. Let S'_i = M^{-1/2} sum_{j in J_i} 2^{1/2}cos t_j; |S_i-S'_i| <= 2^{1/2}(m/t_0^2)M^{-1/2} -> 0 uniformly. By Lemma 4 the distributions of S' under |Psi_M|^2 converge weakly to |phi|^2 gamma (subsequence), so those of S do too, and E_gamma G|phi|^2 <= -e with deg phi <= m_0, a contradiction. []

## 8. From a torus to Gauss space, with the gain q'

**Lemma 6.** Let G_1 be a smooth real function on T^N, m > 0, e >= 0, and suppose that E_{T^N}G_1|Psi|^2 >= -e E|Psi|^2 for every kappa in R^N and every trigonometric polynomial Psi = sum_k a_ke^{ik.t} with values in a Hilbert space and a_k = 0 unless |k+kappa|^2 <= m. Let 1 < tau < q', 0 < t < 1 and D(r) = [tau(1-t)^2 m r^2] (integer part). Then there are numbers e(r) -> 0 (r -> oo) such that for all large r and all polynomials psi on R^N of degree <= D(r) with values in a Hilbert space
  E_gamma G_1(rx)|psi(x)|^2 >= -(e+e(r)) || |psi|^2 ||_{q'}.

Proof. Let D = D(r) >= 1 and || |psi|^2 ||_{q'} = 1. *Step 1: |psi(x)| <= A e^{|x|^2/2s} with s = 2tau > 2.* The Gaussian measure gamma^tau of variance tau has the density w = tau^{-N/2}exp(-(1/tau-1)|x|^2/2) with respect to gamma, and A_1 := ||w||_{L^q(gamma)} < oo, since q(1/tau-1)+1 > 0 is the condition tau < q'. By Hoelder int|psi|^2dgamma^tau <= A_1. The functions h_v(x/tau^{1/2}) are orthonormal in L^2(gamma^tau), so |psi(x)|^2 <= A_1 sum_{|v|<=D} h_v(x/tau^{1/2})^2. Mehler's formula sum_l z^lh_l(y)^2 = (1-z^2)^{-1/2}exp(zy^2/(1+z)) with z = D/(D+1) gives sum_{l<=D}h_l(y)^2 <= z^{-D}(1-z^2)^{-1/2}e^{y^2/2} <= 3(D+1)^{1/2}e^{y^2/2}. So the claim holds with A^2 = A_1(3(D+1)^{1/2})^N; A^2 grows at most like a power of r.

*Step 2: the Fourier transform.* Let f(x) = psi(x)(2pi)^{-N/4}e^{-|x|^2/4}, f^(xi) = (2pi)^{-N/2}int f(x)e^{-i xi.x}dx. Then ||f||_{L^2(R^N)}^2 = E|psi|^2 <= 1. Let L = (2D/s)^{1/2} = (D/tau)^{1/2}. For xi != 0, u = xi/|xi| and y > 0 we may replace x by x-iyu in the integral (polynomial times Gaussian). Since |exp(-(x-iyu)^2/4)| = exp(-|x|^2/4+y^2/4), Corollary 2 gives
  |f^(xi)| <= A A_2 exp(-y|xi|+yL+y^2/4),  A_2 = (2pi)^{-3N/4} int exp(-|x|^2(1/4-1/(2s)))dx < oo,
because s > 2. For |xi| > L take y = 2(|xi|-L): |f^(xi)| <= AA_2 exp(-(|xi|-L)^2). By the choice of D, L <= (1-t)rm^{1/2}; so |xi|-L >= t|xi| for |xi| >= rm^{1/2}, and
  int_{|xi|>rm^{1/2}} |f^|^2 dxi <= A^2A_2^2 e^{-t^2mr^2} int e^{-t^2|xi|^2}dxi =: e_2(r)^2 -> 0.

*Step 3: decomposition into quasi-periodic functions.* Let f = f_1+f_2, where f_1 has the Fourier transform f^ 1_{|xi| <= rm^{1/2}}. Then ||f_1|| <= 1, ||f_2|| <= e_2(r). Let G_1(t) = sum_l g_le^{il.t}, sum|g_l| < oo (G_1 is smooth). By Plancherel
  int G_1(rx)|f_1(x)|^2dx = sum_l g_l int <f_1^(xi), f_1^(xi+rl)> dxi.
Write xi = kappa+rk with kappa in [0,r)^N, k in Z^N, and k' = k+l:
  = int_{[0,r)^N} sum_{k,k'} g_{k'-k} <f_1^(kappa+rk), f_1^(kappa+rk')> dkappa = int_{[0,r)^N} E_{T^N} G_1|Psi_kappa|^2 dkappa,   Psi_kappa(t) = sum_k f_1^(kappa+rk)e^{ik.t}.
The coefficient f_1^(kappa+rk) is 0 unless |kappa+rk| <= rm^{1/2}, i.e. |k+kappa/r|^2 <= m. So the hypothesis applies to Psi_kappa (with kappa/r in place of kappa), and
  int G_1(rx)|f_1|^2dx >= -e int_{[0,r)^N} sum_k |f_1^(kappa+rk)|^2dkappa = -e||f_1||^2 >= -e.
Finally | |f|^2-|f_1|^2 | <= (|f|+|f_1|)|f_2| gives |int G_1(rx)(|f|^2-|f_1|^2)dx| <= 2||G_1||_oo e_2(r). Since E_gamma G_1(rx)|psi|^2 = int G_1(rx)|f|^2dx, the lemma holds with e(r) = 2||G_1||_oo e_2(r). []

(The gain: in Gauss space the degree D corresponds to the frequency (D/tau)^{1/2} with tau close to q' > 1, because psi is normalized in L^{2q'} and not in L^2.)

## 9. One round

**Proposition 7.** Let V_0 in V_n, b_0 >= 0, m_0 >= 0 an integer and P(V_0,b_0,m_0). Let 0 < e < 1. There are N, V_1 in V_N and an integer m_1 >= 0 such that P(V_1,b_0+e,m_1) holds,
  ||V_1||_q >= ||V_0||_q - e   and   (m_1+1)/k_q(V_1) >= (1-e) q' (m_0+1)/k_q(V_0).
Proof. *Parameters.* Choose tau in (1,q'), t in (0,1) and m in (0,m_0+1) with tau(1-t)^2m >= (1-e/2)q'(m_0+1). Let U_0 be the function of Lemma 3 for (V_0,b_0,m_0) with ||U_0||_q <= b_0+e/4, and G = U_0-V_0, a bounded smooth function with bounded derivatives, E_gamma G|phi|^2 >= 0 for deg phi <= m_0.
For M, r in N let N = nM, S = S^{(M)}: T^N -> R^n as in Lemma 5(a), V_1(x) = V_0(S(rx)), x in R^N. S is a trigonometric polynomial; so V_1 is smooth, bounded with bounded derivatives, inf V_1 >= inf V_0 > 0. Let R_0 = V_0^{q/2}.
*Choice of M.* Under the uniform measure of T^N the vector S converges in distribution to gamma_n (central limit theorem), and (2/M)sum_j sin^2t_{ij} -> 1 in L^2 and is <= 2. So for M large:
 (M1) E_{T^N}G(S)|Psi|^2 >= -(e/4)E|Psi|^2 for all kappa and all Psi as in Lemma 5(a);
 (M2) ||U_0(S)||_{L^q(T^N)} <= ||U_0||_q+e/8,  ||V_0(S)||_{L^q(T^N)} >= ||V_0||_q-e/2;
 (M3) 0 < K_M <= (1+e/8)k_q(V_0), where K_M := E_{T^N}[ sum_i (d_iR_0)(S)^2 (2/M)sum_j sin^2t_{ij} ]/E_{T^N}R_0(S)^2, because K_M -> E|grad R_0|^2/E R_0^2 = k_q(V_0) > 0.
Fix such an M.
*Choice of r.* For continuous H on T^N, E_gamma H(rx) -> E_{T^N}H as r -> oo (clear for characters, then by approximation). Since d/dx_{ij} V_1^{q/2}(x) = -r(d_iR_0)(S(rx))(2/M)^{1/2}sin(rx_{ij}), we have k_q(V_1)/r^2 -> K_M. So for r large, using (M2), (M3) and Lemma 6 for G_1 = G o S (hypothesis (M1)):
 (r1) ||U_0(S(r.))||_{L^q(gamma)} <= b_0+e/2 and ||V_1||_q >= ||V_0||_q-e;
 (r2) 0 < k_q(V_1) <= (1+e/4)k_q(V_0)r^2, in particular V_1 is not constant;
 (r3) with m_1 := [tau(1-t)^2mr^2]: E_gamma G(S(rx))|psi|^2 >= -(e/2)|| |psi|^2 ||_{q'} for all polynomials psi of degree <= m_1 with values in a Hilbert space.
Then for these psi
  E V_1|psi|^2 = E U_0(S(rx))|psi|^2 - E G(S(rx))|psi|^2 <= (b_0+e/2+e/2)|| |psi|^2 ||_{q'},
which is P(V_1,b_0+e,m_1). And m_1+1 >= tau(1-t)^2mr^2 >= (1-e/2)q'(m_0+1)r^2, so (m_1+1)/k_q(V_1) >= ((1-e/2)/(1+e/4)) q'(m_0+1)/k_q(V_0), and (1-e/2)/(1+e/4) >= 1-e. []

## 10. Statement 1 of N2

Let 1 < q < oo, c > 0, C < oo; we may assume c <= 1.
*Start.* Let chi: R -> [0,1] be smooth with compact support, not identically 0, chi_h(y) = chi(y/h), p_h = E chi_h -> 0 as h -> 0, and V_0 = 1+p_h^{-1}chi_h, an element of the class V_N of Section 5 with N = 1. E V_0 = 2, and ||V_0||_q >= p_h^{-1}(E chi_h^q)^{1/q} >= c'p_h^{1/q-1} -> oo with c' > 0 depending on chi and q only. Fix h with E V_0 = 2 <= (c/4)||V_0||_q. For constant phi (degree 0) E V_0|phi|^2 = 2|phi|^2 = 2|| |phi|^2 ||_{q'}. So P(V_0,2,0) holds. Let H_0 = 1/k_q(V_0) > 0.
*Iteration.* Choose e in (0,1) with (1-e)q' > 1, then J with ((1-e)q')^J H_0 > C, and then make e smaller so that also Je <= 1 (the inequality for J stays true). Apply Proposition 7 J times, starting with (V_0,2,0). The result is a function V in the class V_n for some n and an integer m >= 0 with
  P(V,b,m),  b = 2+Je <= 3,  ||V||_q >= ||V_0||_q-1,  (m+1)/k_q(V) >= ((1-e)q')^J H_0 > C.          (10.1)
Since c <= 1 and c||V_0||_q >= 8, we have c||V||_q >= 8-c >= 7, so b <= c||V||_q/2. V is smooth, positive, bounded with bounded derivatives, and 0 < k_q(V) < oo. If psi is a polynomial of degree <= Ck_q(V), its degree is an integer < m+1, hence <= m, and P(V,b,m) gives
  E V|psi|^2 <= b|| |psi|^2 ||_{q'} <= c||V||_q || |psi|^2 ||_{q'}.
**Statement 1 of N2 is proved.** []

## 11. Statement 2 of N2

Let 1 < q < oo, 0 < c <= 1, C > 0. Take V in V_n and m from (10.1) with 2C in place of C: P(V,b,m), b <= c||V||_q/2, m+1 > 2Ck_q(V). Let e = c||V||_q/16, U the function of Lemma 3 with ||U||_q <= b+e, G = U-V. On {-1,1}^{nM} let S_i = M^{-1/2} sum_{j<=M} x_{ij} and V' = V(S) > 0, R = (V')^{q/2} = R_0(S) with R_0 = V^{q/2}. Let M -> oo.
(i) By the central limit theorem ||U(S)||_q -> ||U||_q, ||V'||_q -> ||V||_q, E R^2 -> E_gamma R_0^2.
(ii) R_0 has bounded derivatives (inf V > 0). By Taylor's formula D_{ij}R = (R_0(S)-R_0(S-2M^{-1/2}x_{ij}e_i))/2 = M^{-1/2}x_{ij}(d_iR_0)(S)+O(1/M) uniformly. So E R Delta R = sum_{ij} E|D_{ij}R|^2 = sum_i E(d_iR_0)(S)^2+O(M^{-1/2}) -> E_gamma|grad R_0|^2, and k = E R Delta R/E R^2 -> k_q(V) > 0.
(iii) By Lemma 5(b), for M large E G(S)|psi|^2 >= -eE|psi|^2 for all psi of Walsh degree <= m with values in a Hilbert space.
Fix M so large that (iii) holds, 0 < k <= 2k_q(V), ||U(S)||_q <= b+2e and ||V'||_q >= (3/4)||V||_q. If psi has Walsh degree <= Ck <= 2Ck_q(V) < m+1, the degree is <= m, and
  E V'|psi|^2 = E U(S)|psi|^2-E G(S)|psi|^2 <= (b+3e)|| |psi|^2 ||_{q'} <= (11/16)c||V||_q || |psi|^2 ||_{q'} <= c||V'||_q || |psi|^2 ||_{q'}.
**Statement 2 of N2 is proved.** []

## 12. Summary

*Main ideas.* File N: for a tail function F with small ||Delta F||_r take R = (F_+ + F_-/2)^{r/2}; the function F R^{-s} is orthogonal to R^sP_j for all j < D and has a large scalar product with R. For Statement 3 one block is V = F_+, where only half of |F| is seen by low degrees; this gives the factor 2^{-1/q'} per block, and a product of M blocks gives the small constant. File N2: a round replaces V_0(y) by V_1(x) = V_0(S(rx)), S_i = (2/M)^{1/2}sum_j cos(x_{ij}), M and then r large. The quotient k_q is multiplied by r^2. A polynomial normalized in L^{2q'} of degree D lives on the frequencies <= (D/q')^{1/2}; a frequency ball of radius rm^{1/2} contains, in each quasi-periodic sector, at most m collective excitations, and these behave like polynomials of degree <= m in Gauss space (Lemma 4). So the admissible degree is multiplied by about q'r^2, and (degree+1)/k_q grows by a factor close to q' > 1 in each round, while the constant and ||V||_q change by at most e.

*Decisive points for a reader.* (1) Lemma 4, Step 4 (positivity of the matrix r). (2) Lemma 5(a), the counting of the entries k_j outside J^0, uniform in kappa. (3) Lemma 6, Steps 1 and 2 (condition tau < q' and Corollary 2). (4) Proposition 7, order of the choices: M first, r last.

*External results.* Heilman-Ivanisvili (only in Sections 2 and 3, as allowed; Section 1 and the file N2 do not use it). Standard facts: minimax theorem for a weakly compact convex set, central limit theorem, Mehler's formula, a measure with exponential moments is determined by its moments, maximum principle for subharmonic functions.

*Consistency.* For 1 < q < 2, Statement 2 of N2 also follows from Statement 3 of N with 2C in place of C (W = |psi|^2 has degree <= 2 deg psi; replace V by V+d with a small d > 0). This is an independent second proof in that range.

*Not checked.* The theorem of Heilman and Ivanisvili was taken as given. No numerical experiments were made; no size of n was computed. No statement of the two files was found false or incomplete. No level 2 request.

Finished: 30 December 2026, 06:25 PT.
