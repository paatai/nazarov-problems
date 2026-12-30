Curated by Paata Ivanisvili

# N028, second part (constructor A): blind reconstruction

Started: 2026-12-29 19:13 PST (marker file), skeleton 19:32, finished 20:39 PST. Level: 1 (only the statements file and the two briefs were read).
Files read: briefs/OWN_VM_RULES.md, briefs/CHECK_BRIEF.md, blind_inputs/n028_A2_blind_statements.md. Nothing else.

## Status table (updated during the work)

| claim | status |
|---|---|
| 1 (L log L estimate, n = 1) | PROVED (Sections 1-3), even with I^* on the left |
| 2 (sparse sums of sigma, n = 1) | PROVED (Sections 1-3) |
| 3 (the same, n >= 1, porous) | PROVED (Section 4), 1/2-thin not needed |
| 4 (upper bounds gamma, beta for p < 2) | PROVED (Section 5) |
| 5 (sharpness of gamma, beta) | PROVED (Section 6), own examples |

## Section 0. Summary

Verdict: Claims 1-5 are true as stated; complete proofs below, level 1. The results of the constructor that the statements file allows
(Propositions 1, 3(a), 4(a), (b), examples) were NOT available to me and are not used; everything needed is proved here.
Main ideas: (1) the potential of f(y_1)...f(y_m) restricted to the diagonal is superharmonic (1.4); for n = 1 a Jensen (log) inequality follows, which gives
f+|R_1^{(1)}(f,...,f)|^{1/m} >= c<f>_R on 99 percent of every interval R (Theorem L). (2) In a hole of f the same sign gives a lower bound in every dimension (Lemma 4.1).
(3) Claim 4 = mixed bound (U) + four lower bounds for N: (L1)-(L4). (4) Claim 5: two explicit tree weights with balanced masses; the operator is a martingale transform there.
Quoted theorems: Calderon-Zygmund theory for m-linear operators (Grafakos-Torres, see 1.2: L^{q_1} x...x L^{q_m} -> L^q, 1 < q_i < infinity, 1/q = sum 1/q_i, the end point L^1 x...x L^1 -> L^{1/m,infinity},
maximal truncations), Khintchine, Burkholder, Doob inequalities, the Carleson embedding theorem for nested families.
Order of constants: Theorem L: C_1, C_2, C_3 (depend on m), then eps(m,delta), then c. Lemma 4.1: c_1,...,c_4, C_3, C', then eta, then tau, then c. Section 5: M, c_0, then C. Section 6: C_1, i_0, c_1, c_2, then G, then s, theta, G_1, eta.
If N = infinity, Claims 2, 3, 4 are trivial, so N < infinity is assumed.
Numerical controls (small, scripts in n028_A2_blind_code/): sign of the Laplacian in 1.4 (formula against finite differences, 200 random points, (m,n) = (2,1),(3,1),(4,1),(2,2),(3,2)), the flux inequality in the proof of Theorem L(c)
(m = 2,3; 720 random cases, point masses, no violation), the exponent algebra of 5.8 and 6.8, the kernel signs in 6.6, 6.7. The upper bounds for N in Section 6 were not tested numerically.

## Working note 1 (idea for Claims 1-3; full proofs follow below)

For f >= 0 put phi(x,t) = -(1/(mn-1)) * int prod f(y_i) (|x-y|^2+t^2)^{-(mn-1)/2} dy, x in R^n, t > 0
(the harmonic potential in R^{mn+1} restricted to the diagonal). Then u = phi_t > 0, grad_x phi = v = sum_i R^{(i)}
at t = 0, and Laplace_{x,t} phi <= 0 (Gaussian representation). For n = 1, zeta = u+iv:
div(Im Psi(zeta), Re Psi(zeta)) = Re Psi'(zeta) * Laplace phi. With Psi = log(zeta+eps) this gives a Jensen inequality in a tent over
an interval R, hence |zeta(x,0)| >= c <f>_R^m on 99 percent of R ("local lower bound"). Claims 1, 2 follow by summing over
disjoint sets E_R. For n >= 2 and holes S_R: -Laplace_x phi(x,0) = u_t + (positive) in a cube where f = 0, so grad_x phi is
large on a fixed part of the hole; Claim 3 follows by the same summation over the disjoint cubes S_R.

## Section 1. Preliminaries

**1.1 Notation.** x in R^n, y = (y_1,...,y_m) in (R^n)^m, x-y = (x-y_1,...,x-y_m), |x-y|^2 = sum_i |x-y_i|^2, d = mn >= 2.
f >= 0 is bounded with compact support, F(y) = prod_i f(y_i), f(E) = int_E f, <f>_E = f(E)/|E|. By symmetry
R_j^{(i)}(f,...,f) = R_j^{(1)}(f,...,f) for all i. Put V_j = m R_j^{(1)}(f,...,f), V = (V_1,...,V_n). For t > 0
 phi(x,t) = -(1/(d-1)) int F(y) (|x-y|^2+t^2)^{-(d-1)/2} dy,
 u = d_t phi = t int F(y)(|x-y|^2+t^2)^{-(d+1)/2} dy, v_j = d_{x_j} phi = int F(y) sum_i (x-y_i)_j (|x-y|^2+t^2)^{-(d+1)/2} dy.
C, c > 0 denote constants depending only on n, m (and on further parameters if indicated).

**1.2 Quoted facts** (Grafakos-Torres, Multilinear Calderon-Zygmund theory, Adv. Math. 165 (2002), 124-164, and Maximal operator
and weighted norm inequalities for multilinear singular integrals, Indiana Univ. Math. J. 51 (2002), 1261-1276). The R_j^{(i)} are
m-linear Calderon-Zygmund operators; they and their maximal truncations T* map L^{2m} x ... x L^{2m} to L^2, and
L^1 x ... x L^1 to L^{1/m,infinity}. In particular the principal values exist a.e. for bounded functions with compact support.

**1.3 Boundary values.** For a.e. x, as t -> 0: u(x,t) -> c_d f(x)^m, c_d = int_{R^d}(1+|z|^2)^{-(d+1)/2}dz, and v(x,t) -> V(x);
moreover sup_{t>0} ||v(.,t)||_{L^2} < infinity (depending on f), and u <= c_d ||f||_infinity^m.
Proof. If x is a Lebesgue point of f, then (x,...,x) is a Lebesgue point of F, because |prod f(y_i) - f(x)^m| <=
||f||_infinity^{m-1} sum_i |f(y_i)-f(x)|. This gives the statement for u. The difference of the kernel of v_j(.,t) and of the kernel
truncated at |x-y| > t is odd in z = x-y and at most C t^{-d}(1+|z|/t)^{-d-1}; hence it tends to 0 at Lebesgue points, and
|v(x,t)| <= C max T*(f,...,f)(x) + C ||f||_infinity^{m-1} Mf(x), which is in L^2 uniformly in t. QED

**1.4 Lemma (superharmonicity).** Laplace_{x,t} phi <= 0 for t > 0.
Proof. With r^2 = |x-y|^2+t^2: d_t(t r^{-d-1}) = r^{-d-1} - (d+1)t^2 r^{-d-3}, and
sum_j d_{x_j} [sum_i (x-y_i)_j r^{-d-1}] = d r^{-d-1} - (d+1)|sum_i(x-y_i)|^2 r^{-d-3}. The sum of both is
(d+1) r^{-d-3}(r^2 - t^2 - |sum_i(x-y_i)|^2) = -(d+1) r^{-d-3} sum_{i != k}(x-y_i).(x-y_k). Insert
r^{-d-3} = Gamma((d+3)/2)^{-1} int_0^infinity s^{(d+1)/2} e^{-s r^2} ds. Then
 Laplace phi(x,t) = -c int_0^infinity s^{(d+1)/2} e^{-s t^2} m(m-1) |k_s(x)|^2 h_s(x)^{m-2} ds <= 0,
h_s(x) = int f(y)e^{-s|x-y|^2}dy >= 0, k_s(x) = int (x-y)f(y)e^{-s|x-y|^2}dy (y in R^n here). QED

**1.5 Lower bound for N.** N >= N_0(n,m,p) > 0, the norm of R_1^{(1)}: L^r x ... x L^r -> L^p without weight.
Proof. Let x_0 be a Lebesgue point of w with 0 < w(x_0) < infinity, f_i in C_c^infinity (then R(f_1,...) is locally bounded), f_i^s(x) = f_i((x-x_0)/s). The kernel is
homogeneous of degree -mn, so R(f_1^s,...)(x) = R(f_1,...)((x-x_0)/s). Insert this in the weighted inequality, divide by s^n and
let s -> 0: for every ball B, int_B |R(f_1,...)|^p w(x_0) <= N^p w(x_0)^{mp/r} prod ||f_i||_{L^r}^p, and mp/r = 1. QED

## Section 2. Local lower bound on an interval (n = 1, m >= 2)

**Theorem L.** Let n = 1. For every delta in (0,1) there is c = c(m,delta) > 0 such that for every f >= 0, bounded with compact
support, and every bounded interval R:  |{x in R: c_m f(x)^m + |V(x)| < c <f>_R^m}| <= delta |R|. (Here V = m R_1^{(1)}(f,...,f).)

Proof. By translation and dilation R = (-1,1); let <f>_R > 0. Put zeta = u + i v (v = v_1), so Re zeta = u > 0 for t > 0, and
zeta(x,0) := c_m f(x)^m + i V(x) (1.3). Let Z = |zeta(0,1)|. Constants C, c > 0 depend only on m.

(a) *Interior bound:* |zeta(x,t)| >= c t^{m+2} Z for |x| <= 1, 0 < t <= 1. Indeed |y|^2+1 <= C t^{-2}(|x-y|^2+t^2) and
|x-y|^2+t^2 <= C(|y|^2+1). The second inequality gives u(x,t) >= c t u(0,1). The kernel k(x,t;y) = sum(x-y_i)(|x-y|^2+t^2)^{-(m+1)/2}
of v has (x,t)-gradient <= C(|x-y|^2+t^2)^{-(m+1)/2}; joining (x,t) to (x,1) to (0,1) we get from the first inequality
|v(x,t)-v(0,1)| <= C_1 t^{-m-1} u(0,1). If |v(0,1)| >= 2C_1 t^{-m-1}u(0,1), then |v(x,t)| >= |v(0,1)|/2 >= cZ. Otherwise
Z <= (2C_1 t^{-m-1}+1)u(0,1) and |zeta(x,t)| >= u(x,t) >= c t u(0,1) >= c' t^{m+2} Z.

(b) *Boundary bound:* int_R log^+(|zeta(x,0)|/Z) dx <= C. Let f_1 = f 1_{(-3,3)}. Then (int f_1)^m <= C u(0,1) <= CZ. For
|x| <= 1 and max|y_i| >= 3 we have |k(x,0;y)-k(0,1;y)| <= C(|y|^2+1)^{-(m+1)/2}, hence
|V(x) - m R(f_1,...,f_1)(x)| = |int_{max|y_i|>=3} k(x,0;y)F(y)dy| <= |v(0,1)| + C u(0,1) <= CZ. (The part of v(0,1) over max|y_i|<3 is
at most C(int f_1)^m.) By the weak type estimate (1.2) |{x: m|R(f_1,...,f_1)(x)| > s Z}| <= C (sZ)^{-1/m} int f_1 <= C s^{-1/m};
by Chebyshev the same holds for c_m f^m on R. So |{x in R: |zeta(x,0)| > sZ}| <= C s^{-1/m} for s >= C, and (b) follows by integration in ds/s.

(c) *Flux.* Let 0 < eps < 1/2 and X = (X_x,X_t) = (arg(zeta+eps Z), log(|zeta+eps Z|/Z)), a smooth field in {t>0}. Since u_x = v_t,
 div X = Im[(u_x+iv_x)/(zeta+eps Z)] + Re[(u_t+iv_t)/(zeta+eps Z)] = Re[1/(zeta+eps Z)] * (u_t+v_x) = Re[1/(zeta+eps Z)] * Laplace phi <= 0
by 1.4. Apply the divergence theorem in {|x| < 1-s, s < t < 1-|x|}, 0 < s < 1. On the graph t = 1-|x| the outward normal times
arc length is (sgn x, 1)dx, and |X_x| <= pi/2. So
 int_{|x|<1-s} log(|zeta(x,s)+eps Z|/Z) dx >= int_{|x|<1-s} log(|zeta(x,1-|x|)+eps Z|/Z) dx - pi.
As Re zeta > 0, |zeta+eps Z| >= |zeta|, so by (a) the right side is >= int_{|x|<1}min(0, log(c(1-|x|)^{m+2}))dx - pi >= -C_2.
Let s -> 0. The integrand on the left is >= log eps and <= log(2+|zeta(x,s)|/Z); by 1.3 it converges a.e. and is uniformly integrable
on R. Hence int_R log(|zeta(x,0)+eps Z|/Z)dx >= -C_2.

(d) *Conclusion.* Let G = {x in R: |zeta(x,0)| <= eps Z}. With log^+(a+eps) <= log 2 + log^+ a and (b):
-C_2 <= |G| log(2 eps) + 2 log 2 + C, i.e. |G| <= C_3/log(1/(2 eps)). Choose eps = eps(m,delta) with C_3/log(1/(2eps)) <= 2 delta.
Finally Z >= u(0,1) >= c(int_{-1}^1 f)^m = c 2^m <f>_R^m and |zeta(x,0)| <= c_m f^m+|V|, so the set in the Theorem with
c(m,delta) = c 2^m eps is contained in G. QED

## Section 3. Claims 1 and 2 (n = 1)

**3.1 Corollary of Theorem L.** Let R be an interval, E a measurable subset of R with |E| >= |R|/2, f >= 0 bounded with compact support. Then
 f(R) <= C(m) int_E (f + |R_1^{(1)}(f,...,f)|^{1/m}) dx.
Proof. Theorem L with delta = 1/4: c_m f^m + |V| >= c <f>_R^m on a subset of E of measure >= |R|/4, and there
(c_m f^m+|V|)^{1/m} <= C(f+|R_1^{(1)}(f,...,f)|^{1/m}). Integrate: f(R) = |R|<f>_R <= 4C c^{-1/m} int_E(...). QED

**3.2 Proof of Claim 1 (in a stronger form: I^* instead of I on the left).** Let I^* be a bounded interval, f >= 0 bounded, f = 0 outside I^*,
A_0 = <f>_{I^*} > 0. Use the dyadic subintervals of I^*. Let T_0 = {I^*}; given J in T_k let ch(J) be the family of maximal dyadic J' in J
with <f>_{J'} > 4<f>_J, and T_{k+1} the union of the ch(J), J in T_k; T = union of the T_k. For J in T_k: <f>_J > 4^k A_0 (k >= 1), so T_k is empty for
large k (f is bounded), and <f>_J <= 8^k A_0, because the dyadic parent of J' in ch(J) has average <= 4<f>_J. Let
E_J = J minus the union of ch(J). Then |J minus E_J| <= |J|/4, the sets E_J (J in T) are disjoint and cover I^*. A.e. on E_J, J in T_k,
f <= 4<f>_J <= 4*8^k A_0, so log(e+f/A_0) <= C(k+1), and k+1 is the number of J' in T with J' containing J. Hence
 int_{I^*} f log(e+f/A_0) <= C sum_J (k(J)+1) f(E_J) = C sum_{J' in T} sum_{J in T, J subset J'} f(E_J) = C sum_{J' in T} f(J')
 <= C(m) sum_{J' in T} int_{E_{J'}} (f+|R_1^{(1)}(f,...,f)|^{1/m}) dx = C(m) int_{I^*} (f+|R_1^{(1)}(f,...,f)|^{1/m}) dx,
where 3.1 was used with R = J', E = E_{J'}. This implies Claim 1. **Claim 1 PROVED.** QED

**3.3 Hoelder.** (n >= 1.) Let Q be a cube, L > 0, f = min(sigma,L)1_Q. Then f is bounded with compact support and, for all i, j,
 int_Q |R_j^{(i)}(f,...,f)|^{1/m} dx <= N^{1/m} sigma(Q).
Proof. Hoelder with exponents r = mp and r' = r/(r-1), and w^{-r'/r} = w^{-1/(r-1)} = sigma: the left side is
<= (int |R_j^{(i)}(f,...,f)|^p w)^{1/r} sigma(Q)^{1/r'} <= (N ||f||_{L^r(w)}^m)^{1/m} sigma(Q)^{1/r'}, and
||f||_{L^r(w)}^r <= int_Q sigma^r w = sigma(Q). QED

**3.4 Proof of Claim 2.** Let S be finite and 1/2-thin, Q dyadic. For R in S, R subset Q, let E_R = R minus the union of the R' in S, R' strictly inside R.
Then |E_R| >= |R|/2 and the E_R are disjoint subsets of Q. With f = min(sigma,L)1_Q, 3.1 and 3.3 give
 sum_{R in S, R subset Q} f(R) <= C(m) int_Q (f+|R_1^{(1)}(f,...,f)|^{1/m}) dx <= C(m)(1+N^{1/m}) sigma(Q).
Let L -> infinity (monotone convergence) and use N >= N_0(m,p) > 0 (1.5). **Claim 2 PROVED.** QED

## Section 4. Claim 3 (n >= 1, porous families; the 1/2-thin condition is not needed)

**Lemma 4.1.** There are tau, c > 0 depending only on n, m: let S be a cube with centre x_S and side l, f >= 0 bounded with compact
support, P = u(x_S,l) = l int F(y)(|x_S-y|^2+l^2)^{-(mn+1)/2}dy. If <f>_S^m <= tau P, then |{x in S: |V(x)| >= cP}| >= c|S|.

Proof. By dilation and translation S = [-1/2,1/2]^n, l = 1; let P > 0. Put g = f 1_{S^c}, b = f 1_S, beta = int b = <f>_S, G = prod g(y_i),
U = int G(y)(1+|y|^2)^{-(mn+1)/2}dy <= P, B_j = B(0,2^j), a_j = 2^{-j(mn+1)}, j >= 0. Up to constants, U = sum_j a_j g(B_j)^m, since
sum_{j: 2^j >= max(1,|y|)} a_j is comparable to (1+|y|^2)^{-(mn+1)/2}.
 (i) *P <= C U if tau is small.* Expand F = prod(b+g)(y_i). A term with k factors b is <= C beta^k sum_j a_j g(B_j)^{m-k} <=
C beta^k U^{(m-k)/m} (Hoelder, sum a_j < infinity). So P <= C(beta+U^{1/m})^m <= C'(tau P+U), and P <= 2C'U if C' tau <= 1/2.
 (ii) *g alone.* Let S' = S/2. If x in S' and y_i not in S for all i, then |x-y| is comparable to 1+|y|. So phi_g (the function phi of g) is smooth up to
t = 0 over S', V_g = grad_x phi_g(.,0) there, d_t^2 phi_g(x,0) = d_t u_g(x,0) = int G |x-y|^{-(mn+1)}dy >= c_1 U, and by 1.4 (continuity up to t = 0)
Laplace_x phi_g(x,0) <= -d_t^2 phi_g(x,0) <= -c_1 U. By the divergence theorem int_{boundary of [-s,s]^n}|V_g| >= c_1 U (2s)^n, 0 < s <= 1/4;
integrating in s, int_{S'}|V_g| dx >= c_2 U. So |V_g(x*)| >= c_2 U for some x* in S'. Also |D_x^2 phi_g(x,0)| <= C int G|x-y|^{-(mn+1)}dy <= C_3 U on S'.
Hence |V_g| >= c_2 U/2 on S' intersected with B(x*,rho), rho = min(1/4, c_2/(2C_3)), a set of measure >= c_4 > 0.
 (iii) *Mixed terms.* Let x in S' and consider R_j^{(i)} with b in k places and g in l = m-k places, 1 <= k <= m-1. The kernel is <= |x-y|^{-mn} <=
C(1+|y|)^{-mn}, as at least one y_i is outside S. So the term is <= C beta^k sum_j 2^{-jmn} g(B_j)^l
= C beta^k sum_j (a_j g(B_j)^m)^{l/m} 2^{-j e}, e = mn-(mn+1)l/m = nk-1+k/m >= k/m > 0; by Hoelder it is <= C beta^k U^{l/m} <= C tau^{1/m} U
(beta^m <= tau P <= 2C' tau U, tau <= 1).
 (iv) *Only b.* By the weak type estimate |{|R_j^{(i)}(b,...,b)| > eta U}| <= C beta (eta U)^{-1/m} <= C (tau/eta)^{1/m}.
Choose first eta = eta(n,m) so small that the terms (iv) contribute <= c_2U/8 to |V| off the exceptional sets, then tau so small that (i) holds, the terms
(iii) contribute <= c_2 U/8, and the exceptional sets of (iv) have total measure <= c_4/2. Then |V| >= c_2 U/4 >= cP on a subset of S' of measure >= c_4/2. QED

**4.2 Proof of Claim 3.** Let S be finite and theta-porous, Q dyadic, f = min(sigma,L)1_Q, R in S, R subset Q. The cubes S_R (R in S) are pairwise disjoint: if R' is
strictly inside R, then S_{R'} subset R' is disjoint from S_R. As l(S_R) >= theta l(R), P := u(x_{S_R},l(S_R)) >= c theta <f>_R^m.
If <f>_{S_R}^m <= tau P, Lemma 4.1 gives int_{S_R}|V|^{1/m} >= c P^{1/m}|S_R| >= c(theta) f(R). Otherwise <f>_{S_R} >= c(theta)<f>_R and f(S_R) >= c(theta)f(R).
In both cases f(R) <= C(theta) int_{S_R}(f+|V|^{1/m})dx. Sum over R and use 3.3 (|V|^{1/m} <= m^{1/m} sum_j |R_j^{(1)}(f,...,f)|^{1/m}):
 sum_{R in S, R subset Q} f(R) <= C(theta) int_Q (f+|V|^{1/m})dx <= C(theta)(1+N^{1/m})sigma(Q).
Let L -> infinity and use 1.5. **Claim 3 PROVED.** QED

## Working note 2 (plan for Claim 4; proofs in Section 5)

a_R = <w>_R <sigma>_R^{r-1}, a = [w]. For a finite 1/2-thin family S with a_R in (A/2,A] put K = sup_Q sigma(Q)^{-1} sum_{R in Q} sigma(R),
G = sup_Q w(Q)^{-1} sum_{R in Q} w(R). To prove:
 (U)  ||A_S|| <= C A^{1/p}(K^{1/p}+G^{1/p'}).
 (L1) N >= c a^{1/p}.  (L2) N >= c K^m (Claims 2, 3).  (L3) N >= c A^{1/p} K^{1/p-1/2} (random signs in slot 1, p < 2).
 (L4) N^r >= c A^{m-1} G^{r-m+1} (operator R^{(1)}-R^{(2)}, kernel (y_2-y_1)_j |x-y|^{-mn-1}: positive if the first two functions
      have separated supports; random signs to decouple the cubes).
Then (L2)+(L3) give A^{1/p}K^{1/p} <= C A^{gamma_2} N, gamma_2 = 1/(2mp+p-2), and (L1)+(L4) give A^{1/p}G^{1/p'} <= C A^{gamma_1} N,
gamma_1 = 1/(mp+p'). Sum over A = 2^j. Extremal cases (for Claim 5): (I) A = a, G = a^{1/(r-m+1)}, N ~ a^{1/p};
(II) A = a = K^{mp-1+p/2}, N ~ K^m.

## Section 5. Claim 4

In 5.2-5.7: a_R = <w>_R<sigma>_R^{r-1} (>= 1), a = [w], S is a FINITE 1/2-thin family of dyadic cubes with a_R in (A/2,A] for all R in S (A > 0 fixed);
K, G = the least constants with sum_{R in S, R in Q} sigma(R) <= K sigma(Q), sum_{R in S, R in Q} w(R) <= G w(Q) for all dyadic Q ("R in Q" means R subset Q).
<g>_R^mu = mu(R)^{-1} int_R g dmu. C depends on n, m, p only. Note sigma^r w = sigma and sum_{R in Q}|R| <= 2|Q|.

**5.1 Reduction.** Let S be Lambda-Carleson and finite; the general case follows by monotone convergence. If s >= 2 Lambda is an integer, split S into s families by the generation
(number of members of S containing R) mod s. If R, R' are in the same class, R' strictly inside R, then at least s members of S lie between them; so the union of
these R' is contained in {sum_{R'' in R} 1_{R''} > s}, of measure <= Lambda|R|/s <= |R|/2. So each class is 1/2-thin, and theta-porous if S is.

**5.2 Lemma (levels).** Let S_k = {R in S: 2^k < <sigma>_R <= 2^{k+1}}, N_k = sum_{R in S_k} 1_R, U_k = union of S_k, mu in {sigma,w}, real t != 0, q >= 1. Then
 int (sum_k 2^{kt}N_k)^q dmu <= C(r,t,q) sum_k 2^{ktq} mu(U_k) <= C(r,t,q) sum_k sum_{R in S_k} 2^{ktq} mu(R).
Proof. For R in S_k also <w>_R = a_R<sigma>_R^{1-r} is determined up to a factor 2^r. So for R in S_k, sum_{R' in S_k, R' in R} mu(R') <= 2^r <mu>_R sum|R'| <= 2^{r+1}mu(R).
For integers s, N_k^s <= s! sum over chains R_1 > R_2 > ... > R_s in S_k (repetitions allowed) of 1_{R_s}; hence int N_k^s dmu <= C(r,s) mu(U_k), and by Hoelder this holds for real s >= 1.
Let t > 0 (t < 0: reverse the order of the k). Let l(x) = max{k: x in U_k}, D_l = {l(x) = l} subset U_l. Since sum_k 2^{kt}1_{U_k}(x) <= C 2^{t l(x)}, Jensen gives
(sum_k 2^{kt}N_k)^q <= C sum_{k <= l(x)} 2^{t l(x)(q-1)+tk} N_k^q. Choose s > 1 with q/s > q-1. By Hoelder int_{D_l}N_k^q dmu <= C mu(U_l)^{1/s} mu(U_k)^{1/s'}. With b_k = 2^{ktq}mu(U_k),
 2^{tl(q-1)+tk} mu(U_l)^{1/s}mu(U_k)^{1/s'} = b_l^{1/s} b_k^{1/s'} 2^{-t(l-k)(q/s-q+1)} <= (b_l+b_k) 2^{-c(l-k)}, c > 0. Sum over k <= l. QED

**5.3 Proposition (U).** ||A_{S,m}|| <= C A^{1/p}(K^{1/p}+G^{1/p'}) (all 1 < p < infinity, m >= 1).
Proof. Put f_i = g_i sigma, ||f_i||_{L^r(w)} = ||g_i||_{L^r(sigma)}. We bound B = sum_R c_R prod<g_i>_R^sigma <h>_R^w, c_R = <sigma>_R^m w(R), g_i, h >= 0. Let S' be a subfamily of {R in S: R in F}.
(T1) || sum_{S'} <sigma>_R^m 1_R ||_{L^p(w)}^p <= C sum_{S'} <sigma>_R^{mp} w(R) = C sum_{S'} a_R sigma(R) <= C A sum_{S'} sigma(R) (5.2: mu = w, t = m, q = p).
(T2) sum_{S'} c_R = int sum_{S'} <sigma>_R^{m-1}<w>_R 1_R dsigma <= sigma(F)^{1/p} ||sum_{S'} <sigma>_R^{m-1}<w>_R 1_R||_{L^{p'}(sigma)} <= C A^{1/p} sigma(F)^{1/p} (sum_{S'} w(R))^{1/p'};
here <sigma>_R^{m-1}<w>_R is comparable to A 2^{k(m-r)} on S_k, so 5.2 applies (mu = sigma, t = m-r < 0, q = p'), and (<sigma>_R^{m-1}<w>_R)^{p'} sigma(R) = a_R^{p'/p} w(R).
Stopping families: Gg subset S contains the maximal cubes of S and, with F, the maximal R in S, R strictly in F, with <g_i>_R^sigma > 2m<g_i>_F^sigma for some i; pi(R) is the least F in Gg containing R.
The Gg-children of F cover at most sigma(F)/2, so sum_{F in Gg}(<g_i>_F^sigma)^r sigma(F) <= C||g_i||^r_{L^r(sigma)}. In the same way Hh, rho(R) for h and w (factor 2): sum_{H in Hh}(<h>_H^w)^{p'}w(H) <= C||h||^{p'}_{L^{p'}(w)}.
Let F = pi(R), H = rho(R). *Case 1, H subset F.* Then pi(H) = F. Put h_F = sup{<h>_H^w 1_H: H in Hh, pi(H) = F}. By (T1) and Hoelder the sum over these R is
 <= C sum_F prod<g_i>_F^sigma int sum_{R in F}<sigma>_R^m 1_R h_F dw <= C sum_F prod<g_i>_F^sigma (A K sigma(F))^{1/p}||h_F||_{L^{p'}(w)}
 <= C(AK)^{1/p} prod_i(sum_F(<g_i>_F^sigma)^{mp}sigma(F))^{1/(mp)} (sum_F||h_F||^{p'})^{1/p'} <= C(AK)^{1/p} prod||g_i|| ||h||, as sum_F ||h_F||^{p'} <= sum_{H in Hh}(<h>_H^w)^{p'}w(H).
*Case 2, F strictly in H.* Then rho(F) = H. By (T2) and Hoelder the sum over these R is <= C A^{1/p} sum_{(H,F): rho(F)=H} <h>_H^w prod<g_i>_F^sigma sigma(F)^{1/p}(sum_{R: pi(R)=F, rho(R)=H}w(R))^{1/p'}
 <= C A^{1/p} (sum_F prod(<g_i>_F^sigma)^p sigma(F))^{1/p} (sum_H (<h>_H^w)^{p'} sum_{R in H}w(R))^{1/p'} <= C A^{1/p}G^{1/p'} prod||g_i|| ||h||. QED

**5.4 Lemma (separated pairs).** M = 20, c_0 = M^{-n}/4. Every cube P contains a cube P^# and P^# contains two cubes P_1, P_2 such that, for some coordinate direction j and sign s,
s(x-y)_j >= l(P^#)/M for x in P_2, y in P_1, and sigma(P_1) >= c_0 sigma(P^#), w(P_2) >= c_0 w(P^#). Moreover a_{P^#} >= a_P and, with x_P = <sigma>_P^m, x_P^# = <sigma>_{P^#}^m:
 x_P^# w(P_2) >= c_0 x_P w(P).   (5.a)
Proof. Divide P into M^n equal cubes P_k, p_k = w(P_k)/w(P), q_k = sigma(P_k)/sigma(P). Call k, k' adjacent if the closures meet; otherwise some coordinate projections have distance >= l(P)/M.
Let q_{k0} be maximal, so q_{k0} >= M^{-n}. If the p_k, k not adjacent to k0, have sum >= 1/4, one of them is >= c_0: take P^# = P, P_1 = P_{k0}, P_2 = P_k. Otherwise some k1 adjacent to k0 has
p_{k1} >= (3/4)3^{-n} >= c_0. If the q_k, k not adjacent to k1, have sum >= 1/4, one of them is >= c_0: take P^# = P, P_1 = P_k, P_2 = P_{k1}. Otherwise the cubes adjacent to k0 or k1
carry >= 3/4 of w(P) and of sigma(P); they lie in a cube P^1 in P of side 5l(P)/M = l(P)/4. Then <sigma>_{P^1} >= (3/4)4^n<sigma>_P >= 2<sigma>_P, <w>_{P^1} >= 2<w>_P, w(P^1) >= w(P)/2. Repeat with P^1. Each step
multiplies a by >= 2^r, so (as [w] < infinity) the procedure stops after i < infinity steps at P^#. There x_P^# >= 2^{im}x_P, w(P_2) >= c_0 2^{-i}w(P), which gives (5.a). QED

**5.5 (L1): [w] <= C N^p** (n >= 1, m >= 1). Let P be a cube, f = min(sigma,L)1_{P_1}. For x in P_2: |R_j^{(1)}(f,...,f)(x)| >= c l(P^#)^{-mn}f(P_1)^m. So N^p sigma(P_1) >= N^p ||f||^{mp}_{L^r(w)} >= c (l(P^#)^{-mn}f(P_1)^m)^p w(P_2).
L -> infinity: N^p sigma(P^#) >= c <sigma>_{P^#}^{mp} w(P^#) = c a_{P^#} sigma(P^#). So N^p >= c a_{P^#} >= c a_P. QED

**5.6 (L3): A K^{1-p/2} <= C N^p for 1 < p < 2.** Choose a dyadic Q with sum_{R in S, R in Q} sigma(R) >= (K/2)sigma(Q). Let Pp be the principal subfamily: the maximal R in S, R in Q, and with P the maximal R in S, R strictly in P,
<sigma>_R > 2<sigma>_P. The R in S with least principal cube P satisfy sum sigma(R) <= 2<sigma>_P sum_{R in P}|R| <= 4 sigma(P). So sum_{P in Pp}sigma(P) >= (K/8)sigma(Q). On chains in Pp the numbers x_P grow at least by the factor 2^m, hence
sum_{P containing x}x_P^p <= 2 sup x_P^p. Since x_P^p w(P) = a_P sigma(P),
 (AK/16) sigma(Q) <= sum_P x_P^p w(P) <= 2 int sup_P (x_P 1_P)^p dw <= C int (M_w^d(sup_P x_P^# 1_{P_2}))^p dw <= C int (sum_P (x_P^#)^2 1_{P_2})^{p/2} dw,
because x_P 1_P <= c_0^{-1} M_w^d(x_P^# 1_{P_2}) by (5.a) (M_w^d: dyadic maximal operator with respect to w, bounded on L^p(w)). Split Pp into 2n classes according to (j,s) of 5.4; let Pp' be one of them, f = min(sigma,L)1_Q, F_P = f 1_{P_1}. For x in P_2
s R_j^{(1)}(F_P,f,...,f)(x) >= c l(P^#)^{-mn} f(P_1)^m (the integrand is >= 0), and this tends to a number >= c' x_P^# as L -> infinity. With independent random signs eps_P, Khintchine's inequality (in L^p(w) and in L^r(w)) gives
 int (sum_{Pp'}|R_j^{(1)}(F_P,f,...,f)|^2)^{p/2}dw <= C E||R_j^{(1)}(sum eps_P F_P,f,...,f)||^p_{L^p(w)} <= C N^p (E||sum eps_P F_P||^r_{L^r(w)})^{p/r} sigma(Q)^{(m-1)/m},
 E||sum eps_P F_P||^r_{L^r(w)} <= C int (sum_{P in Pp} 1_P)^{r/2} dsigma <= C K^{r/2} sigma(Q)
(last step: the chain argument of 5.2 with constant K). As p/r = 1/m, altogether A K sigma(Q) <= C N^p K^{p/2} sigma(Q). QED

**5.7 (L4): A^{m-1}G^{r-m+1} <= C N^r** (m >= 2, n >= 1, 1 < p < infinity; no porosity). Choose a dyadic Q with W := sum_{R in S, R in Q}w(R) >= (G/2)w(Q). For these R let E_R = R minus the union of the R' in S strictly in R, |E_R| >= |R|/2.
Let R_1 be one of the 12^n equal subcubes of R with maximal sigma(R_1) >= 12^{-n}sigma(R). The points y of R whose first coordinate has distance < l(R)/12 to the first projection of R_1 form a set of measure <= |R|/4. So there are a sign s_R and E'_R in E_R,
|E'_R| >= |R|/8, with s_R(y_2-y_1)_1 >= l(R)/12 for y_1 in E'_R, y_2 in R_1 (index 1 outside the bracket: first coordinate). The operator T = R_1^{(1)}-R_1^{(2)} has the kernel (y_2-y_1)_1|x-y|^{-mn-1} and norm <= 2N.
Put F_R = 1_{E'_R}, f_R = 1_{R_1}min(sigma,L)/<sigma>_R. Then s_R T(F_R,f_R,...,f_R) >= 0 everywhere and >= c_L on R, with c_L -> c(n,m) > 0 as L -> infinity.
Let eps_R^{(l)} (2 <= l <= m) be independent random signs, eps_R^{(1)} = prod_{l>=2} eps_R^{(l)}. Then E prod_{l=1}^m eps^{(l)}_{R^l} = 1 if R^1 = ... = R^m and = 0 otherwise. Hence
 c_L W <= sum_R int_Q s_R T(F_R,f_R,...,f_R)w = E int_Q T(sum_R s_R eps_R^{(1)}F_R, sum_R eps_R^{(2)}f_R, ..., sum_R eps_R^{(m)}f_R) w
 <= 2N w(Q)^{1/p'} w(Q)^{1/r} prod_{l>=2} E||sum_R eps_R^{(l)}f_R||_{L^r(w)} <= C N w(Q)^{1/p'+1/r} Phi^{(m-1)/r}, Phi = int (sum_R <sigma>_R^{-2}1_R)^{r/2}dsigma,
since |sum +-F_R| <= 1_Q (the E'_R are disjoint), by independence and Khintchine. By 5.2 (mu = sigma, t = -2, q = r/2 > 1), Phi <= C sum_R <sigma>_R^{-r}sigma(R) = C sum_R a_R^{-1}w(R) <= C A^{-1}W.
So W^{1-(m-1)/r} <= C N A^{-(m-1)/r} w(Q)^{1-(m-1)/r} (note 1/p'+1/r = 1-(m-1)/r). Insert W >= (G/2)w(Q). QED

**5.8 Proof of Claim 4.** Let 1 < p < 2, w in A_r, N < infinity (otherwise nothing to prove), S finite and 1/2-thin (5.1); if n >= 2 let S be theta-porous. For j >= 0 let S^{(j)} = {R in S: 2^{j-1} < a_R <= 2^j}
(a_R >= 1 by Hoelder; S^{(j)} is empty if 2^{j-1} >= a). Subfamilies of 1/2-thin (porous) families are 1/2-thin (porous). Let K_j, G_j be the constants K, G of S^{(j)}; they are >= 1 if S^{(j)} is not empty. By 5.3
 ||A_{S,m}|| <= C sum_j (X_j+Y_j), X_j = 2^{j/p}K_j^{1/p}, Y_j = 2^{j/p}G_j^{1/p'} (sums over j with S^{(j)} not empty).
Known: (L1) 2^j <= 2a <= C N^p. (L2) K_j <= C N^{1/m} (Claim 2 for n = 1, Claim 3 for porous S). (L3) 2^{j/p}K_j^{kappa} <= C N, kappa = 1/p-1/2 > 0. (L4) 2^{j(m-1)/r}G_j^{1-(m-1)/r} <= C N. Also N >= N_0 > 0 (1.5).
gamma_1 = 1/(mp+p'), gamma_2 = 1/(2mp+p-2), beta_1 = 1+1/(m-1+p'), beta_2 = 1+1/(2m).

(a) *X_j <= C 2^{j gamma_2} N.* Let theta = 1-p gamma_2, in [0,1] since p <= 2mp+p-2. Multiply (L3)^theta and (K_j^m <= C N)^{1-theta}: 2^{j theta/p} K_j^{theta kappa+m(1-theta)} <= C N, and theta/p = 1/p-gamma_2,
theta kappa+m(1-theta) = 1/p-1/2+gamma_2(mp-1+p/2) = 1/p, because gamma_2(2mp-2+p) = 1.
(b) *Y_j <= C 2^{j gamma_1} N.* Let theta = r/(p'(r-m+1)); p'(r-m+1) = p'(m(p-1)+1) = mp+p' >= r, so theta is in [0,1]. Multiply (L4)^theta and (2^{j/p} <= C N)^{1-theta}: the exponent of G_j is
theta(r-m+1)/r = 1/p', the exponent of 2^j is (1-theta)/p+theta(m-1)/(mp) = 1/p-theta/(mp) = 1/p-1/(mp+p') = 1/p-gamma_1.
(c) *First inequality.* Sum the geometric series over 2^j <= 2a: ||A_{S,m}|| <= C(a^{gamma_1}+a^{gamma_2})N <= C a^gamma N.
(d) *Second inequality.* By (L1) and (b), sum_j Y_j <= C a^{gamma_1}N <= C N^{1+p gamma_1} = C N^{beta_1}, since p/(mp+p') = 1/(m+p'/p) = 1/(m+p'-1).
For X_j let A_0 be defined by A_0^{1/p} = N^{1-kappa/m}. If 2^j <= A_0, then by (L2) X_j <= C 2^{j/p}N^{1/(mp)} = C(2^j/A_0)^{1/p}N^{1-kappa/m+1/(mp)} = C(2^j/A_0)^{1/p}N^{1+1/(2m)}.
If 2^j > A_0, then K_j <= C(N 2^{-j/p})^{1/kappa} and X_j = (2^{j/p}K_j^kappa)K_j^{1/2} <= C N (N 2^{-j/p})^{1/(2 kappa)} = C N (N^{kappa/m})^{1/(2kappa)}(A_0/2^j)^{1/(2 kappa p)} = C N^{1+1/(2m)}(A_0/2^j)^{1/(2 kappa p)}.
Hence sum_j X_j <= C N^{beta_2}, and ||A_{S,m}|| <= C(N^{beta_1}+N^{beta_2}) <= C N^beta by N >= N_0. For Lambda-Carleson families add the at most 2 Lambda+1 classes of 5.1. **Claim 4 PROVED.** QED

**Remark.** (L1), (L3), (L4), (U) hold for all n >= 1 without porosity; porosity (n >= 2) enters only through (L2).

## Working note 3 (plan for Claim 5; proofs in Section 6)

Tree of dyadic cubes: each S has two children S_+, S_- of side theta*l(S), centres c_S +- (l(S)/4)e_1; G generations, theta = G^{-C}.
A "Cantor" density nu: mass 2^{-k} for S in generation k, on the gap E_S: nu = 2^{-k}/(G_1 d^n), d = distance to the nearest child centre, G_1 = G log(1/theta).
Near c_S the density is multiplied by ((|x-c_S|+eta l)/l)^b, so that the dual density has an "atom" at c_S (factor B_0 = eta^{-n delta_0}).
(I) w = nu-type, sigma has the atoms: a = G^{r-m+1}, ||A|| >= c a^{1/p}G^{1/p'}, N <= polylog(G) a^{1/p}: for f_l supported near the c_S, T is a w-martingale transform
    (sign(x-c_S), balanced masses), p <= 2 gives a^{1/p}; every other term is estimated by positive operators.
(II) sigma = nu-type, w has the atoms: a = G_1^{r-1}G^{p/2}, ||A|| >= c (G a)^{1/p}, N <= polylog(G) G^m: at c_S, T^{(i)} sees only the sigma-martingale difference of
    the i-th function, and sum_k |d_k|^p <= G^{1-p/2}(sum_k |d_k|^2)^{p/2}.
(I) gives gamma_1, beta_1; (II) gives gamma_2, beta_2.

## Section 6. Claim 5: the exponents are sharp (n >= 1, m >= 2, 1 < p < 2; the examples work for p <= 2)

C, c > 0: constants depending on n, m, p. G >= 2 is an integer (G -> infinity), s = ceil(C_1 log_2 G), theta = 2^{-s}, C_1 = C_1(n,m,p) large (theta <= G^{-10}, theta sqrt(n) <= 1/100), G_1 = G s.
Factors (log G)^C are harmless; "X <~ Y" means X <= C(log G)^C Y. |E| Lebesgue measure, f(E) = int_E f, B(x,R) balls.

**6.1 Tree and densities.** l_k = theta^k, TT_0 = {R_0}, R_0 = [0,1)^n. Every S = x_S+[0,l_k)^n in TT_k, k < G, has two children in TT_{k+1}: S_- = x_S+l_k(1/4,1/2,...,1/2)+[0,l_{k+1})^n and S_+ = x_S+l_k(3/4,1/2,...,1/2)+[0,l_{k+1})^n.
TT = union of TT_k, k <= G; these are dyadic cubes, #TT_k = 2^k. z(S) = centre of S, c_S = (z(S_+)+z(S_-))/2, so z(S_{+-}) = c_S +- (l_k/4)e_1 and |c_S-z(S)| <= sqrt(n) theta l_k. S^ = parent of S.
E_S = S minus (S_+ u S_-), CC_S = B(c_S,l_k/16) (k < G); E_S = S for k = G; E_inf = R^n minus R_0; CC = union of all CC_S. The balls CC_S, B(z(S_+),l_k/16), B(z(S_-),l_k/16) are disjoint and in the middle part of S.
TT is 1/2-thin and (1/8)-porous (x_S+[0,l_k/8)^n does not meet S_+, S_-), so these families are admissible in Claim 4.
Let nu = 2^{-G}l_G^{-n} on S in TT_G; nu(x) = 2^{-k}G_1^{-1}D_S(x)^{-n} on E_S, S in TT_k, k < G, D_S(x) = min|x-z(S_{+-})|; nu = G_1^{-1} on E_inf.
Let 0 < eta <= 1/32, 16 eta a power of 2, log(1/eta) <= C log G, B_0 = eta^{-1/2}. Let Pi(x) = min(1, 16(|x-c_S|+eta l_k)/l_k) on E_S (k < G), Pi = 1 elsewhere. For q > 0 put
 kappa = nu Pi^{(n+1/2)/q}, alpha = kappa^{-q} = nu^{-q} Pi^{-n-1/2}.
Example I: w = kappa, sigma = alpha, q = 1/(r-1). Example II: sigma = kappa, w = alpha, q = r-1. (In both cases sigma = w^{-1/(r-1)}.)
*Masses.* (i) kappa(E_S) <= C 2^{-k}G_1^{-1}(1+log(1/theta)) <= C 2^{-k}/G for k < G; kappa(S) = kappa_k depends only on k (translation), kappa_G = 2^{-G}, kappa_k = 2 kappa_{k+1}+O(2^{-k}/G); so 2^{-k} <= kappa(S) <= C 2^{-k}, and kappa(S_+) = kappa(S_-).
(ii) Let A_k = (2^k G_1 l_k^n)^q, alpha^t = alpha 1_{outside CC}, alpha^c = alpha 1_{CC}. On E_S minus CC_S (and on S in TT_G) alpha <= C A_k; alpha(CC_S) ~ A_k l_k^n B_0 (~: comparable, by int_{|z|<1/16}(|z|+eta)^{-n-1/2}dz ~ eta^{-1/2}).
Since sum_{S' in TT_{k+i}, S' in S} A_{k+i}l_{k+i}^n = vt^i A_k l_k^n with vt = (2 theta^n)^{1+q} (tiny): alpha^t(S) <= C A_k l_k^n, alpha^c(S) ~ A_k l_k^n B_0 (k < G), alpha^c(S minus CC_S) <= C vt alpha(CC_S).

**6.2 Reference balls.** Fix i_0 with 2^{i_0} >= 4 sqrt(n). Let Q_{S,i} = B(z(S),2^i l(S)): for S != R_0, i_0 <= i <= s-4 (radius <= l(S^)/16); for S = R_0 all i >= i_0 ("root chain"). Let Q^c_{S,i} = B(c_S,2^i eta l_k), S in TT_k, k < G, i >= 0, 2^i eta <= 1/16.
QQ = the family of all these balls except the root chain. Two balls of the whole family are disjoint or nested; S in Q_{S,i}, and Q_{S,i} does not meet CC_{S^}. Let S in TT_k.
(a) Q = Q_{S,i} (k >= 1), R = 2^i l_k: kappa(Q) <= C 2^{-k}, alpha^t(Q) ~ (2^k G_1 R^n)^q R^n, alpha^c(Q) = alpha^c(S) <= C A_k l_k^n B_0. So <kappa>_Q^q <alpha^t>_Q <= C G_1^q, <kappa>_Q^q <alpha^c>_Q <= C (l_k/R)^{n(1+q)} G_1^q B_0. The same bounds hold for Q = S.
(b) Q = Q^c_{S,i}, R = 2^i eta l_k: kappa(Q) ~ 2^{-k}G_1^{-1}(R/l_k)^{n+(n+1/2)/q}, alpha(Q) ~ A_k l_k^n B_0, alpha^t(Q) = 0, <kappa>_Q^q <alpha>_Q <= C(R/l_k)^{1/2}B_0 <= C B_0.
(c) Root chain, R = 2^i: kappa(Q) ~ 1+R^n/G_1, alpha(Q) ~ G_1^q(B_0+R^n), so <kappa>_Q^q <alpha>_Q <= C G_1^q B_0, and <= C if R^n >= B_0 G_1.
(d) *Carleson constants on QQ* (sum_{Q in QQ, Q in Q_0} mu(Q) <= Car(mu) mu(Q_0), Q_0 in QQ): Car(kappa) <= C G_1 (at most s balls Q_{S',i} for each S', and sum_{S' in S} 2^{-k'} <= (G+1)2^{-k}; centre balls: geometric); Car(alpha^t) <= C (geometric in i and in k');
Car(alpha^c) <= C log G (at most s+log(1/eta) balls for each S', geometric in k'). On the centre balls of one S: Car(kappa) <= C, Car(alpha) <= C log G. On TT itself (cubes instead of balls): Car(kappa) <= C G, Car(alpha^c) <= C.
Put a = G_1 B_0^{r-1} in Example I, a = G_1^{r-1}B_0 in Example II. Then <w>_Q<sigma>_Q^{r-1} <= C a for all these Q.

**6.3 Local scale, [w] <= C a.** Let delta(x) = min(|x-c_S|+eta l_k, |x-z(S_+)|, |x-z(S_-)|) for x in E_S, S in TT_k, k < G; delta(x) = l_G for x in S in TT_G; delta(x) = |x-z(R_0)| on E_inf. There is a small c_1 = c_1(n) such that
(W1) if |y-x| < c_1 delta(x), then delta(y) ~ delta(x), and kappa(y) ~ kappa(x) except that kappa jumps by a factor ~ G_1 at the boundary of the cubes of TT_G;
(W2) for every fixed c_1 > 0: if R >= c_1 delta(x), then B(x,R) is contained in a ball Q of 6.2 with |Q| <= C(c_1) R^n.
Proof. (W1): x in E_S, y in E_S: clear from the formulas. If y in S_+ (k+1 < G), then x, y are close to the boundary of S_+, |x-z(S_+)|, D_{S_+}(y), |y-c_{S_+}| ~ l_{k+1}, so nu(x) ~ 2^{-k}G_1^{-1}l_{k+1}^{-n} ~ nu(y), Pi = 1. If k+1 = G, then nu(y) = 2^{-G}l_G^{-n} ~ G_1 nu(x).
If y is outside S, both points are close to the boundary of S and nu ~ 2^{-k}G_1^{-1}l_k^{-n} at both, Pi = 1 (k = 0: nu ~ G_1^{-1}). The remaining cases are the same with x, y exchanged.
(W2): Let p be the special point (c_S, z(S_{+-}), z(S), z(R_0)) which gives delta(x); B(x,R) is in B(p,R'), R' = CR. If p = c_S and R' <= l_k/16 take a centre ball. Otherwise R' >= c l(V) for V = S, S_{+-} or R_0, and B(p,R') is in B(z(V),CR'). Let V* be the smallest ancestor of V (or V)
such that C'R' <= l(V*^)/16, or V* = R_0; then R' >= c l(V*) and B(z(V),CR') is in B(z(V*),C'R'), hence in some Q_{V*,i} of comparable radius. QED
*A_r constant:* let I be a cube with centre x and diameter d. If d >= c_1 delta(x), then I is in Q, |Q| <= C|I|, so <w>_I<sigma>_I^{r-1} <= C a. If d < c_1 delta(x), then kappa takes on I values in [t,CG_1 t] for some t, so <w>_I<sigma>_I^{r-1} <= C G_1 (Ex. I), <= C G_1^{r-1} (Ex. II), again <= C a. So **[w] <= C a.**

**6.4 Lemma (P).** Let QQ' be a countable family of bounded sets, any two disjoint or nested, sigma_1,...,sigma_m, w' weights with <w'>_Q<sigma_l>_Q^{r-1} <= a_l (Q in QQ'), and Carleson constants K_l (for sigma_l), G' (for w') on QQ'. Then
 || sum_{Q in QQ'} 1_Q prod_l <|g_l| sigma_l>_Q ||_{L^p(w')} <= C prod_l (a_l K_l)^{1/r} G'^{1/p'} prod_l ||g_l||_{L^r(sigma_l)}.
For a single Q the left side is <= prod_l a_l^{1/r} prod||g_l||. Proof. By duality with h in L^{p'}(w'), prod<sigma_l>_Q w'(Q) = prod_l(<sigma_l>_Q^{r-1}<w'>_Q)^{1/r} prod_l sigma_l(Q)^{1/r} w'(Q)^{1/p'}; then Hoelder (m/r+1/p' = 1) and the Carleson embedding theorem
for nested families. QED

**6.5 Pointwise bound.** Let T = R_j^{(i)}, K its kernel, |K(z)| <= |z|^{-mn}, f_l bounded with compact support. Then |T(f_1,...,f_m)| <= Loc + C sum_{Q} 1_Q prod_l <|f_l|>_Q (Q: all balls of 6.2), with ||Loc||_{L^p(w)} <= C g_1^{1/p} prod||f_l||_{L^r(w)},
g_1 = G_1 (Ex. I), g_1 = G_1^{r-1} (Ex. II).   (6.a)
Proof. By (W1) there is a Whitney covering by balls B_i = B(x_i,c_2 delta(x_i)), c_2 small, such that the 2B_i have bounded overlap. For x in B_i put Loc(x) = max |T(f_1 1_{2B_i},...,f_m 1_{2B_i})(x)| (max over the i with x in B_i). By the unweighted bound L^r x...x L^r -> L^p,
||Loc||^p_{L^p(w)} <= C sum_i (sup_{2B_i}w/inf_{2B_i}w) prod||f_l 1_{2B_i}||^p_{L^r(w)} <= C g_1 prod||f_l||^p. The rest of the integral is over |x-y| >= c_2 delta(x_i) and is <= C sum_{t >= 0} prod<|f_l|>_{B(x,2^t c delta(x))}; use (W2) (each Q occurs for at most C values of t). QED
*Root chain:* || sum_{i >= i_0} 1_{Q_{R_0,i}} prod<|f_l|>_{Q_{R_0,i}} ||_{L^p(w)} <= C (log G) a^{1/p} prod||f_l||_{L^r(w)}.   (6.b)
Proof. For the <= C log G indices with 2^{in} <= B_0G_1 use (P) for a single set; for the others 6.2(c) gives a_l <= C and geometric growth of w(Q), sigma(Q), so (P) with constants C applies. QED

**6.6 Example I** (w = kappa, sigma = alpha, q = 1/(r-1)). Choose eta with B_0^{r-1} ~ G^{r-m} (r-m = r/p' > 0). Then a = G_1B_0^{r-1} ~ s G^{r-m+1}, [w] <= Ca.
*Lower bound for A.* f = sum_{S in TT_k, k<G} (|S|/sigma(CC_S)) sigma 1_{CC_S}: <f>_S >= 1, so A_{TT,m}(f,...,f) >= G on the union H of TT_G, w(H) = 1, and ||f||^r_{L^r(w)} = sum_S |S|^r sigma(CC_S)^{1-r} <= C sum_S 2^{-k}/a <= C G/a
(A_k^{r-1} = 2^kG_1l_k^n). So ||A_{TT,m}|| >= G (CG/a)^{-m/r} = c a^{1/p}G^{1/p'} >~ a^{1/p+gamma_1}, because 1/(p'(r-m+1)) = 1/(mp+p') = gamma_1.
*Claim: N <~ a^{1/p}.* Let T = R_j^{(i)}, f_l = g_l sigma, f_l^c = f_l 1_{CC}, f_l^t = f_l-f_l^c. Below |f|(E) = int_E|f|.
(A) *Terms with k_0 >= 1 functions f_l^t.* By (6.a), (6.b), and (P) on QQ with sigma_l in {sigma^t,sigma^c}, w' = w (6.2: a_l <= CG_1, K_l <= C, resp. a_l <= Ca, K_l <= C log G; G' <= CG_1) the norm is
<~ a^{1/p}+G^{k_0/r}a^{(m-k_0)/r}G^{1/p'} <= a^{1/p}+(G^{1+r/p'})^{1/r}a^{(m-1)/r} <~ a^{1/p}, since 1+r/p' = r-m+1 and G^{r-m+1} <= a.
(B) *All f_l = f_l^c.* Let x be in E_{S_0} (or in E_inf). Expand by the cubes S_l with y_l in CC_{S_l}. The tuples with S_1 = ... = S_m = U, U strictly containing S_0, give M_U(x) = T(f_1 1_{CC_U},...,f_m 1_{CC_U})(x), x in U_+ u U_-; the tuple with all S_l = S_0 gives
L_{S_0}(x) = T(f_1 1_{CC_{S_0}},...)(x). For any other tuple let U be the least cube of TT containing S_0 and all S_l. If U != S_0, then |x-y| >= c l(U) and some S_l is strictly inside U. If U = S_0, some S_l is in S_{0,+} or S_{0,-}; if all are in the same child V, |x-y| >= c|x-z(V)|, otherwise |x-y| >= c l(U).
If x in E_inf, |x-y| >= c|x-z(R_0)|. So the other tuples contribute at most C(Er_1+Er_2),
 Er_1(x) = sum_{U in TT_k, k<G, x in U} l(U)^{-mn} sum_{l'} |f_{l'}^c|(U_+ u U_-) prod_{l != l'}|f_l^c|(U), Er_2(x) = sum_{V: x in E_{V^}} |x-z(V)|^{-mn} prod_l |f_l^c|(V) (E_{V^} := E_inf for V = R_0).
 *Er_1.* With h in L^{p'}(w), eps = +-: l(U)^{-mn}sigma^c(U_eps)sigma^c(U)^{m-1}w(U) = (sigma^c(U_eps)/sigma^c(U))^{1/r'} (<sigma^c>_U^{r-1}<w>_U)^{1/p} sigma^c(U_eps)^{1/r}sigma^c(U)^{(m-1)/r}w(U)^{1/p'} and the first factor is <= C vt^{1/r'} = 2C theta^n. By Hoelder and
the Carleson embedding on TT (Car(sigma^c) <= C, Car(w) <= CG): ||Er_1|| <= C theta^n a^{1/p}G^{1/p'} prod||f_l|| <= C a^{1/p}prod||f_l||.
 *Er_2.* For V in TT_k: int_{E_{V^}}|x-z(V)|^{-nr}w <= C 2^{-k}G_1^{-1}l_k^{-nr}, and |f_l^c|(V) = <|g_l|>_V^{sigma^c}sigma^c(V), sigma^c(V)^r 2^{-k}l_k^{-nr} <= C a sigma^c(V). So ||Er_2||^p <= C(a/G_1) sum_V sigma^c(V)prod_l(<|g_l|>_V^{sigma^c})^p <= C(a/G_1)prod||f_l||^p.
 *Local terms.* On E_S, by (6.a) for the functions f_l 1_{CC_S}: |L_S| <= Loc_S + C sum_i 1_{Q^c_{S,i}}prod<|f_l|1_{CC_S}>_{Q^c_{S,i}} + C l_k^{-mn}prod|f_l|(CC_S). By (P) on the centre balls of S (a_l <= CB_0^{r-1}, K_l <= C log G, G' <= C) and since
 w(E_S)l_k^{-nr}sigma(CC_S)^{r-1} <= C a/G, we get ||L_S 1_{E_S}||^p_{L^p(w)} <~ (G_1+a/G)prod||f_l 1_{CC_S}||^p_{L^r(w)}; the sum over S is <~ a prod||f_l||^p by Hoelder.
 *Main terms.* Let U in TT_k, l = l_k, x in U_eps, y_l in CC_U: K(x-y) = eps kap_j l^{-mn}+O(l^{-mn}(theta+sum_l|y_l-c_U|/l)), kap_j = K_j-value of (e_1,...,e_1)/4 for l = 1 (zero for j != 1). So with b_U = l^{-mn}prod int_{CC_U}f_l,
 M_U(x) = eps kap_j b_U + O(theta l^{-mn}prod|f_l|(CC_U)) + O(sum_{l'} l^{-mn} f*_{l'}(U)prod_{l != l'}|f_l|(CC_U)), f*(U) = int_{CC_U}|f(y)||y-c_U|/l dy.
 Since |f_l|(CC_U) <= ||f_l 1_{CC_U}||_{L^r(w)}sigma(CC_U)^{1/r'} and l^{-nr}sigma(CC_U)^{r-1}w(U) <= Ca:   (6.c) sum_U (l^{-mn}prod|f_l|(CC_U))^p w(U) <= C a sum_U prod||f_l 1_{CC_U}||^p <= C a prod||f_l||^p.
 (B1) As w(U_+) = w(U_-), the sums over U in TT_k of b_U(1_{U_+}-1_{U_-}), k = 0,...,G-1, are martingale differences for w on R_0 (filtration generated by TT_0,...,TT_k). By Burkholder's inequality and p <= 2,
 ||sum_U b_U(1_{U_+}-1_{U_-})||_{L^p(w)} <= C||(sum_U b_U^2 1_{U_+ u U_-})^{1/2}||_{L^p(w)} <= C(sum_U |b_U|^p w(U))^{1/p} <= C a^{1/p}prod||f_l||.
 (B2) By duality, (6.c) and Car(w) <= CG on TT: ||sum_U 1_U l^{-mn}prod|f_l|(CC_U)||_{L^p(w)} <= C a^{1/p}G^{1/p'}prod||f_l||; the factor theta makes this <= C a^{1/p}.
 (B3) int_{CC_U}(|y-c_U|/l)^{r'}sigma dy <= C A_k l^n int_{|z|<1}|z|^{r'-n-1/2}dz <= C B_0^{-1}sigma(CC_U). So f*(U) <= C B_0^{-1/r'}||f 1_{CC_U}||_{L^r(w)}sigma(CC_U)^{1/r'}, and as in (B2) the norm is <= C B_0^{-1/r'}G^{1/p'}a^{1/p} <= C a^{1/p},
 because B_0^{1/r'} = (B_0^{r-1})^{1/r} ~ G^{(r-m)/r} = G^{1/p'}. This proves N <~ a^{1/p}. QED

**6.7 Example II** (sigma = kappa, w = alpha, q = r-1, vt = (2theta^n)^r). Choose eta with B_0 ~ G^{p/2}. Then a = G_1^{r-1}B_0 ~ s^{r-1}G^{r-1+p/2}, [w] <= Ca.
*Lower bound for A.* f_l = sigma 1_{R_0}: ||f_l||^r_{L^r(w)} = sigma(R_0) <= C, A_{TT,m}(f) >= <sigma>_S^m on CC_S, <sigma>_S^r w(CC_S) >= c(2^{-k}l_k^{-n})^r A_k l_k^n B_0 = c 2^{-k}a. So ||A_{TT,m}||^p >= c sum_{k<G} 2^k 2^{-k}a = cGa, i.e. ||A_{TT,m}|| >= c G^{m+1/2} (r/p = m).
*Claim: N <~ G^m.* Let T = R_j^{(i)}, f_l = g_l sigma, |f|(E) = int_E|f|. Note a <~ G^r (p <= 2).
(A') *Outside CC.* With w' = w 1_{outside CC} = alpha^t: by (6.a) (g_1 = G_1^{r-1}), (6.b) and (P) on QQ (a_l <= C G_1^{r-1}, K_l <= CG_1, G' <= C), ||T(f)||_{L^p(w')} <~ (G_1^{(r-1)/p}+a^{1/p}+(G_1^{r-1}G_1)^{m/r})prod||f_l|| <~ G^m prod||f_l||.
(B') *On CC_S*, S in TT_k, k < G. Let S# = Q_{S,s-4} (contains S; radius l(S^)/16) if k >= 1, S# = S if k = 0, and O_S = S# minus (S_+ u S_-). Then sigma(S#) ~ 2^{-k}, sigma(O_S) <= C 2^{-k}/G, and every point is in at most 2 of the sets O_S. For x in CC_S split the integral over (y_1,...,y_m):
 (1) all y_l in S_+ u S_-: M_S(x). (2) all y_l in E_S: L_S(x). (3) all y_l in S#, not (1), not (2): then |x-y| >= c l_k and some y_{l'} is in O_S; contribution <= C Er_3(x), Er_3(x) = l_k^{-mn}sum_{l'}|f_{l'}|(O_S)prod_{l != l'}|f_l|(S#).
 (4) some y_l not in S#: then |x-y| >= c l(S^) (k = 0: >= c); contribution <= C sum_{V strictly containing S, V != R_0} sum_i prod<|f_l|>_{Q_{V,i}} + root chain.
 *(4):* root chain: (6.b), <~ a^{1/p}. For V in TT_k let w_V = w 1_{CC} 1_{V_+ u V_-}; w_V(V) <= C vt w(CC_V), so <sigma>_Q^{r-1}w_V(V)/|Q| <= C vt a for Q = Q_{V,i}. With h in L^{p'}(w), <sigma>_Q^m int|h|w_V <= (C vt a)^{1/p}sigma(Q)^{1/p}(int_V|h|^{p'}w)^{1/p'}; Hoelder, Car(sigma) <= CG_1 on QQ and
 sum_{V,i}int_V|h|^{p'}w <= C G s||h||^{p'} give the norm <= C(vt a)^{1/p}G_1 <= C a^{1/p}, since vt^{1/p} = (2theta^n)^m.
 *(3):* |f_{l'}|(O_S) <= C||f_{l'}1_{O_S}||_{L^r(w)}(2^{-k}/G)^{1/r'}, |f_l|(S#) <= C 2^{-k}<|g_l|>_{S#}^sigma, w(CC_S)l_k^{-nr}2^{-k(r-1)} <= Ca. As p/r = 1/m, int_{CC_S}Er_3^p w <= C a G^{-p/r'} sum_{l'}(||f_{l'}1_{O_S}||_r^r)^{1/m} prod_{l != l'}(2^{-k}(<|g_l|>_{S#}^sigma)^r)^{1/m}.
 Sum over S by Hoelder and Carleson for the nested family {S#} (constant CG): ||Er_3||^p <= C a G^{-p/r'+(m-1)/m}prod||f_l||^p = C a G^{1-p}prod||f_l||^p.
 *(2):* (6.a) for f_l 1_{E_S}: Loc_S, the centre balls of S ((P) with a_l <= CB_0, K_l <= C, G' <= C log G), and balls containing S (<= C Er_3). So sum_S||L_S 1_{CC_S}||^p <~ (G_1^{r-1}+B_0+a)prod||f_l||^p.
 *(1):* for y_l in S_{eps_l}, x in CC_S, l = l_k: x-y_l = -eps_l(l/4)e_1+O(|x-c_S|+theta l), so K(x-y) = -eps_i kap_j l^{-mn}+O(l^{-mn}(theta+|x-c_S|/l)) (kap_j as in 6.6), and
 M_S(x) = -kap_j l^{-mn}(int_{S_+}f_i-int_{S_-}f_i)prod_{l' != i}int_{S_+ u S_-}f_{l'} + O((theta+|x-c_S|/l)l^{-mn}prod|f_{l'}|(S)).
 Error: int_{CC_S}(|x-c_S|/l)^p w <= C A_k l^n int_{|z|<1}|z|^{p-n-1/2}dz <= C w(CC_S)/B_0. As w(CC_S)l^{-nr}sigma(S)^r <= C a sigma(S), the error has norm^p <= C(theta^p+B_0^{-1})a sum_S sigma(S)prod(<|g_{l'}|>_S^sigma)^p <= C(theta^p a+G_1^{r-1})G prod||f||^p <~ G^r prod||f||^p.
 Main term: sigma(S_+) = sigma(S_-), so |int_{S_+}f_i-int_{S_-}f_i| <= sigma(S)|<g_i>_{S_+}^sigma-<g_i>_{S_-}^sigma|. Let d_{k+1} = E_{k+1}g_i-E_k g_i be the martingale differences of g_i on (R_0,sigma), filtration generated by TT_0,...,TT_k, and g* the martingale maximal function. Then
 sum_S int_{CC_S}|main|^p w <= C a sum_S sigma(S)|<g_i>_{S_+}-<g_i>_{S_-}|^p prod_{l != i}(<|g_l|>_S)^p <= C a int sum_{k<G}|d_{k+1}|^p prod_{l != i}(g_l*)^p dsigma
 <= C a G^{1-p/2} int (sum_k|d_{k+1}|^2)^{p/2}prod_{l != i}(g_l*)^p dsigma <= C a G^{1-p/2}prod||g_l||^p_{L^r(sigma)} (Hoelder with p/r = 1/m, Burkholder and Doob in L^r(sigma)), and a G^{1-p/2} <~ G^r.
Altogether N^p <~ G^r, i.e. N <~ G^m. QED

**6.8 Proof of Claim 5.** Fix n >= 1, m >= 2, 1 < p < 2 and suppose that ||A_{S,m}|| <= C'[w]^{g}N for all w in A_r and all finite 1/2-thin (1/8)-porous families S (with C' independent of w, S). Use the families TT of 6.1 and let G -> infinity.
Example I: a^{1/p+gamma_1} <~ a^{g}a^{1/p}, a ~ s G^{r-m+1} -> infinity, so g >= gamma_1. Example II: G^{m+1/2} <~ (G^{r-1+p/2})^{g}G^m, so g >= (1/2)/(r-1+p/2) = 1/(2mp+p-2) = gamma_2 (here g >= 0 may be assumed, as [w] >= 1).
Hence g >= gamma. Suppose next ||A_{S,m}|| <= C'N^{b}. By 1.5 N >= N_0 > 0 and ||A_{TT,m}|| -> infinity, so b > 0. Example I: a^{1/p+gamma_1} <~ a^{b/p}, so b >= 1+p gamma_1 = 1+p/(mp+p') = 1+1/(m-1+p') = beta_1.
Example II: G^{m+1/2} <~ G^{mb}, so b >= 1+1/(2m) = beta_2. Hence b >= beta. The number of dyadic cubes is finite, the families are porous with theta = 1/8 for every n. **Claim 5 PROVED.** QED

