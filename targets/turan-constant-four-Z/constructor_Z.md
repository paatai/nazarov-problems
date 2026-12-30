Curated by Paata Ivanisvili

# N129, line P, second text: small sets. The constant 4 for ALL lists of frequencies when |E|/|I| -> 0

## 1. Statements

A *sum of order m* is p(x) = sum_j P_j(x)e^{i mu_j x}, mu_j different real numbers, P_j nonzero polynomials, m = sum_j(1+deg P_j) - 1. Its *exact list* contains mu_j with multiplicity 1+deg P_j (m+1 elements); its *spread* is S = max mu_j - min mu_j.
H_Lambda (Lambda a list of n real numbers) = span of x^k e^{i lambda x}, k < multiplicity of lambda. A nonzero p in H_Lambda has an exact list contained in Lambda and order <= n-1.
A *block* of Lambda is a sublist of consecutive elements; m_*(Lambda,I) := max{|B|-1 : B block of Lambda with spread(B) < 3(|B|-1)/|I|} (0 if there is none; multiple frequencies count).

**Theorem Z.** There are absolute constants C, delta_0 > 0 such that for every n >= 1, every list Lambda of n real numbers, every bounded interval I, every measurable E in I with 0 < |E| <= delta_0|I| and every p in H_Lambda, with L := log(|I|/|E|),
  sup_I|p| <= ( 4|I|/|E| )^{n-1} exp( C m_* L^{-1/2} - (n-1-m_*)/200 ) sup_E|p|.                                                    (1.1)

**Corollary Z1 (all lists).** sup_I|p| <= ( (4+eps(|E|/|I|)) |I|/|E| )^{n-1} sup_E|p| for all lists of n real frequencies, all n and all measurable E in I, where eps(delta) = O( (log 1/delta)^{-1/2} ) -> 0 as delta -> 0. The number 4 cannot be replaced by a smaller one.
So, if A(delta) is the best constant in sup_I|p| <= (A(delta)|I|/|E|)^{n-1}sup_E|p| for all n, all lists and all E with |E| = delta|I|, then A(delta) -> 4 as delta -> 0.
**Corollary Z2 (no loss).** If every block B of Lambda with |B| >= 2 has spread(B) >= 3(|B|-1)/|I| (for instance if all gaps of Lambda are >= 3/|I|), then sup_I|p| <= e^{-(n-1)/200}(4|I|/|E|)^{n-1}sup_E|p| for all measurable E in I, 0 < |E| <= delta_0|I|.

(Z1: m_* <= n-1 in (1.1). Lower bound: E = [1-delta,1], I = [0,1], frequencies -> 0 give the constant T_{n-1}(2/delta-1) ~ (1/2)((1+sqrt(1-delta))^2/delta)^{n-1}. For Theorem U of `turan-measurable-all-ratios/constructor_C.md` (constant 21, all ratios) and (1.1) together: eps(delta) <= C(log(e/delta))^{-1/2} for all delta in (0,1].)

*Used from other texts:* only the exact interval theorem [A] (`turan-exact-l2/constructor_A.md`, Theorem 3, audited): for complex frequencies and intervals J in I, sup_I|p| <= (4|I|/|J|)^m e^{B|I|}sup_J|p|, B = max|Im lambda_j|, p of order m. (Any constant in place of 4 would do.) Constructor C's
canonical measure w_E is used, with proofs. All other steps are proved here.

**Reductions.** By an affine change of variable I = [0,1]; delta = |E|, L = log(1/delta). Let p != 0, s_0 = sup_E|p|. The set F = {x in [0,1] : |p(x)| <= s_0} is a finite union of closed intervals and points (p is analytic) and contains E. Let **Efin** be the class of finite unions of disjoint closed
intervals of positive length contained in [0,1]. We choose E_1 in Efin, E_1 in F, |E_1| = delta, and write E for E_1; still |p| <= s_0 on E.
Notation: c = midpoint between the extreme frequencies of p, p_c(z) = p(z)e^{-icz} (so |p_c| = |p| on R, frequencies in [-S/2,S/2]), M_x(R) = max_{|z-x| <= R}|p_c(z)|, D(x,R) open disc. C denotes absolute constants.

## 2. Zeros

**Lemma 1.** A sum p of order m and spread S has at most m + S(b-a)/(2 pi) zeros (with multiplicity) in the strip a < Re z < b.
*Proof.* The zeros in the closed strip are isolated and, by the asymptotics below, bounded; so we can move a down and b up a little (and then back) and assume that there are no zeros on the lines Re z = a, b. For real alpha, y -> Re(e^{i alpha}p(a+iy)) is a real sum sum_j R_j(y)e^{-mu_j y}, deg R_j <= deg P_j, so it is
identically 0 or has at most m real zeros. If the variation of arg p(a+iy) between y = -Y and y = Y were > pi m, the argument would take m+1 values of a progression beta+pi Z in the interior and with a suitable alpha the real part would have m+1 zeros without being identically 0. So |Delta arg| <= pi m on each of the two
vertical sides of the rectangle a <= Re z <= b, |Im z| <= Y. For Y -> infinity p(x+iY) = P_min(x+iY)e^{i mu_min(x+iY)}(1+o(1)) and p(x-iY) = P_max(x-iY)e^{i mu_max(x-iY)}(1+o(1)) uniformly for x in [a,b]; the top side (from b to a) contributes -mu_min(b-a)+o(1), the bottom side mu_max(b-a)+o(1). The argument principle gives 2 pi Z <= 2 pi m + S(b-a). QED

**Lemma 2.** Let x be real, 0 < r <= 1, W = zeros of p in D(x,2r) (with multiplicity). Then
 (a) |p(x)| >= e^{-C(m+Sr)} M_x(2r) prod_{w in W}( |x-w|/(2r) );   (b) | p_c'(x)/p_c(x) - sum_{w in W}1/(x-w) | <= C(m+Sr)/r  (p(x) != 0).
*Proof.* By [A] on the segments {x+te^{i phi}: 0 <= t <= 2r} (frequencies (mu_j-c)e^{i phi}, |Im| <= S/2) M_x(2r) <= 16^m e^{Sr}M_x(r/2). Let b_w(z) = 2r(z-w)/(4r^2-(conj(w)-x)(z-x)), the Blaschke factor of D(x,2r), g = p_c/prod_W b_w: analytic, without zeros in D(x,2r), |g| <= M_x(2r). So
v = log(M_x(2r)/|g|) is harmonic and >= 0. At a point z_1, |z_1-x| <= r/2, |p_c(z_1)| = M_x(r/2), we have |g(z_1)| >= M_x(r/2), v(z_1) <= m log 16 + Sr, and by Harnack v(x) <= (5/3)v(z_1). As |b_w(x)| = |x-w|/(2r), (a) follows. For (b): |g'/g(x)| = |grad v(x)| <= (2/(2r))v(x), and
b_w'/b_w(x) = 1/(x-w) + (conj(w)-x)/(4r^2), the last term is at most 1/(2r); by Lemma 1 |W| <= m+4rS/(2 pi) <= m+Sr. QED

## 3. The canonical measure and the key inequality

Let E = union of [a_i,b_i] (1 <= i <= K, disjoint, b_i > a_i), delta = |E|, e = delta/2, H = {Im z > 0}, T(z) = prod_i (z-a_i)/(z-b_i), G = (T+1)/(T-1).

**Lemma 3.** (i) G is rational, G(H) in H, G is real on R, G(z) = z/e+O(1) at infinity, E = {x in R : |G(x)| <= 1}. (ii) |{x in R : G(x) in A}| = e|A| for every interval A. (iii) dw_E = 1_E dx/( pi e sqrt(1-G^2) ) is a probability measure, and (2/(pi delta))|A| <= w_E(A) <= (2|A|/delta)^{1/2} for Borel sets A in E.
(iv) chi := -1/( e sqrt(G^2-1) ), with the branch sqrt(G^2-1) ~ G at infinity, is analytic in H, O(1/|z|) at infinity, continuous up to R except for singularities O(|x-x_0|^{-1/2}) at the end points of E; chi = i pi w_E'(x) on the interior of E, and chi is real and = -sgn(G)/( e sqrt(G^2-1) ) on R \ E.
*Proof.* (i) For z in H, arg T(z) = -(sum of the angles under which the [a_i,b_i] are seen from z) is in (-pi,0), so T(z) is in the lower half plane, and G = 1+2/(T-1) has Im G = -2 Im T/|T-1|^2 > 0. T = 1+delta/z+O(z^{-2}) gives G = 2z/delta+O(1). On R, T <= 0 (or infinite) exactly on E, and |G| <= 1 iff T in [-infinity,0].
(ii) G has degree K, maps H and -H into themselves, so for real y all K solutions x_i(y) of G(x) = y are real and simple; they are the roots of (y-1)prod(x-a_i)-(y+1)prod(x-b_i) = -2x^K+(y delta + sum(a_i+b_i))x^{K-1}+..., so sum x_i(y) = ey+const, x_i' > 0, and |G^{-1}(A)| = int_A sum x_i'(y)dy = e|A|.
(iii) By (ii) the mass is (1/pi)int_{-1}^1 dg/sqrt(1-g^2) = 1; the density is >= 1/(pi e). Among the sets A of measure a = delta sigma the mass is largest for {1-sigma <= |G| <= 1} (measure 2e sigma): (2/pi)arccos(1-sigma) = (4/pi)arcsin sqrt(sigma/2) <= 2 sqrt(sigma/2) = (2a/delta)^{1/2}.
(iv) G^2 is not 1 on H and H is simply connected; w -> sqrt(w^2-1) with the branch ~ w maps H into H, is positive for w > 1, negative for w < -1 and = i sqrt(1-w^2) on (-1,1). QED

**Lemma 4.** Let E in Efin (or any finite union of disjoint closed intervals), q(z) = sum_{j=1}^{N_0} 1/(z-zeta_j) with Im zeta_j <= 0, and N >= N_0, N > 0.
 (a) For every real c != 0: int log|q-c| dw_E <= log( 4N/delta + 2|c| ).
 (b) If 0 < C_1 <= C_2: int log( |q|+C_1 ) dw_E <= log(4N/delta) + (C_2 delta/N)^{1/2} + C_1^2/(2C_2^2).
 (c) int log|x-w| dw_E(x) >= log(delta/4) for all w in C.
*Proof.* (a) We may assume N = N_0 >= 1 (the right side increases with N; N_0 = 0 is trivial) and c > 0 (otherwise reflect: x -> -x, zeta_j -> -conj(zeta_j), G(z) -> -G(-z)). In H, Im 1/(z-zeta_j) < 0, so f := 1-q/c maps H into H; let log f be the branch with theta = Im log f = arg f in (0,pi).
f is rational, f = 1-N/(cz)+O(z^{-2}), and log f has at most finitely many logarithmic singularities on R. Cauchy's theorem for log f on the half discs {|z| < X} n H gives, taking imaginary parts and X -> infinity,
   int_R theta dx = pi N/c   (on the arc from X to -X, int (-N/(cz))dz = -i pi N/c).
For chi log f (integrable singularities on R, O(|z|^{-2}) at infinity) it gives int_R chi log f dx = 0; by Lemma 3 (iv) the imaginary part is pi int_E log|f| dw_E - int_{R \ E} theta sgn(G)/( e sqrt(G^2-1) )dx = 0. So
   int log|f| dw_E = (1/pi) int_{R \ E} theta sgn(G)/( e sqrt(G^2-1) ) dx <= (1/pi) int theta phi dx,  phi := 1_{G>1}/( e sqrt(G^2-1) ).
By Lemma 3 (ii) |{1 < G < 1+v/e}| = v, so the decreasing rearrangement of phi is phi*(v) = 1/( e sqrt((1+v/e)^2-1) ). As 0 <= theta <= pi and int theta = pi N/c, the bathtub principle gives
   int log|f| dw_E <= int_0^{N/c} phi*(v)dv = arcosh(1+N/(ce)) <= log(2+2N/(ce)) = log(2+4N/(c delta)).
Add log c.
(b) By the Cauchy-Schwarz inequality |q|+C_1 <= (|q|^2+C_2^2)^{1/2}(1+C_1^2/C_2^2)^{1/2}, and |q-iC_2|^2 >= |q|^2+C_2^2 because Im q <= 0 on R. For fixed x (not a pole) the function zeta -> log|q(x)-zeta| is harmonic in Im zeta > 0 and equal to the Poisson integral of its boundary values. So by (a) and Tonelli's theorem
   int log|q-iC_2| dw_E = (1/pi)int_R ( C_2/(c^2+C_2^2) ) int log|q-c| dw_E dc <= log(4N/delta) + (2/pi)int_0^infinity log(1+rho tau)dtau/(1+tau^2),  rho = C_2 delta/(2N).
Since log(1+y) <= sqrt(y) and int_0^infinity tau^{1/2}dtau/(1+tau^2) = pi/sqrt2, the last term is <= (2 rho)^{1/2} = (C_2 delta/N)^{1/2}.
(c) Let zeta = w or conj(w), Im zeta <= 0, q = 1/(z-zeta), N = 1: |x-w|^{-1} = |q(x)|, and (b) with C_2 = C_1^{1/2}, C_1 -> 0, gives int log|q| dw_E <= log(4/delta). QED

(Test: `code_P/z5.py`, random E with up to 5 intervals. For K = 1, zeta_j in E, c -> 0 there is equality in (a).)

## 4. One removal step

For E in Efin, b real, p(b) != 0 put D_E(p;b) := log|p(b)| - int log|p| dw_E. So |p(b)| <= e^{D_E(p;b)}sup_E|p|; D_E = 0 for p = const e^{i mu x}.

**Proposition 5.** There is an absolute delta_1 > 0 such that: let p have order m >= 1 and spread S >= 3m, b real, p(b) != 0. For one of the two extreme frequencies lambda of p, p~ := p'-i lambda p (a sum of order m-1 whose exact list is the one of p without one copy of lambda) satisfies p~(b) != 0 and, for ALL E in Efin with |E| <= delta_1,
   D_E(p;b) <= D_E(p~;b) + log(4/|E|) - 1/100.                                                                                       (4.1)
*Proof.* For one of the two extreme frequencies |Im(p'(b)/p(b)) - lambda| >= S/2, so |p~(b)| >= (S/2)|p(b)|. Fix E, delta = |E|, r := delta^{1/4} <= 1/4; let Z be the set of the zeros w of p with dist(w,[0,1]) < r. By Lemma 1, |Z| <= N := m+S(1+2r)/(2 pi); N >= (m+S)/7.
Let x in [0,1], p(x) != 0, W the zeros in D(x,2r), |W| <= m+Sr. A zero in W \ Z has |x-w| >= r. A zero in Z \ W has 2r <= |x-w| < 2, and by Lemma 1 at most m+S2^{k+2}r/(2 pi) zeros have |x-w| < 2^{k+1}r; so sum_{Z \ W}1/|x-w| <= sum_{k>=1, 2^k r < 2} (m+S2^{k+1}r/pi)/(2^k r) <= m/r + S log_2(2/r) <= 2(m+S)/r.
With Lemma 2 (b), and because p'/p - i lambda = p_c'/p_c + i(c-lambda), |c-lambda| = S/2,
   |p~(x)/p(x)| <= |psi(x)| + C_1,  psi(x) = sum_{w in Z}1/(x-w),  C_1 = C(m+S)/r.
Let w^ = w if Im w <= 0 and w^ = conj(w) otherwise, q(z) = sum_Z 1/(z-w^). For real x, 1/(x-w) and 1/(x-w^) have the same real part, and |Im psi(x)| <= sum|Im w|/|x-w|^2 = |Im q(x)|; so |psi| <= |q| on R. Lemma 4 (b) with C_2 = delta^{-1/4}C_1 gives (C_2 delta/N <= C delta^{1/2})
   int log|p~/p| dw_E <= log(4N/delta) + C delta^{1/4}.
Therefore D_E(p;b)-D_E(p~;b) = int log|p~/p|dw_E - log|p~(b)/p(b)| <= log(4/delta) + log(2N/S) + C delta^{1/4}, and 2N/S = 2m/S+(1+2r)/pi <= 2/3+1/pi+r < 0.9851+delta^{1/4}; log 0.9851 < -0.015. QED

*Remark.* The step holds for every S > 2m/(1-1/pi) = 2.94 m with a positive gain (and small E). The zeros may be complex, E is arbitrary (it may be adapted to p at the scale of the zeros), and resonances are allowed.

## 5. Comparison with polynomials at small scales (S <= 4m)

**Lemma 6.** Let p have order m >= 1 and spread S <= 4m, x_1 real, M(R) = M_{x_1}(R). With R_1 = 1/2000:
 (i) M(R') <= (R'/R)^m e^{9m sqrt(R')} M(R) for 0 < R <= R' <= R_1;   (ii) sup_{|x-x_1| <= 1}|p(x)| <= R^{-m} e^{9m sqrt(R)} M(R) for 0 < R <= R_1.
*Proof.* Let x_1 = 0, let i l_0,...,i l_m be the exponents of p_c (|l_j| <= S/2 <= 2m), J f(z) = int_0^z f, and P := prod_{j=0}^m (1-i l_j J)p_c. As DJ = 1 (D = d/dz), D^{m+1}P = prod_j (D-i l_j)p_c = 0, so P is a polynomial of degree <= m; and p_c = prod_j(1-i l_jJ)^{-1}P = sum_{k>=0} h_k J^kP, h_k = the complete homogeneous
symmetric polynomial of degree k of the i l_j, |h_k| <= C(m+k,k)(2m)^k. Since |J^kf(z)| <= (|z|^k/k!)max_{|zeta| <= |z|}|f|,
  max_{|z| <= R}|P| <= sum_k C(m+1,k)(2mR)^k/k! M(R),   M(R) <= Y max_{|z| <= R}|P|,  Y = sum_k C(m+k,k)(2mR)^k/k!.
For k <= m, C(m+1,k) and C(m+k,k) are <= (2m)^k/k!, and (k!)^{-2} <= 4^k/(2k)!, so these terms are <= (16m^2R)^k/(2k)! and their sum is <= cosh(4m sqrt R) <= e^{4m sqrt R} (the first sum has also the term k = m+1, which is <= (2m)^k(2mR)^k/(k!)^2 as well). For k > m, C(m+k,k) <= 4^k and the term is <= (8mR)^k/k! <= (8eR)^k,
together <= 2(8eR)^{m+1} <= 16eR <= sqrt R <= m sqrt R if R <= R_1. As e^{4a}+a <= e^{5a}, Y <= e^{5m sqrt R}. So
  max_{|z| <= R}|P| <= e^{4m sqrt R}M(R),   M(R) <= e^{5m sqrt R}max_{|z| <= R}|P|.                                                     (5.1)
(i) follows from (5.1) and max_{|z| <= R'}|P| <= (R'/R)^m max_{|z| <= R}|P| (maximum principle for P(z)/z^m outside of the disc).
(ii) Let P = sum_j a_jz^j; |a_j| <= R^{-j}max_{|z| <= R}|P|. p_c = sum_j a_jp_j, p_j = prod(1-i l_jJ)^{-1}z^j. By the Borel transform (z^k/k! <-> zeta^{-k-1}, J <-> 1/zeta) p_j <-> j! zeta^{m-j}/prod_l(zeta-i l_l), that is p_j = j! D^{m-j}q_1, q_1(z) = the divided difference of zeta -> e^{zeta z} at i l_0,...,i l_m, and
|q_1(z)| <= (|z|^m/m!)e^{S|Im z|/2}. For real |t| <= 1 and i = m-j, Cauchy's estimate on the circle of radius R^{1/2} about t gives |p_j(t)| <= (j! i!/m!)R^{-i/2}(1+R^{1/2})^m e^{2mR^{1/2}} <= R^{-i/2}e^{3m sqrt R}, for i = 0 and all i; so
  |p_c(t)| <= max_{|z| <= R}|P| R^{-m}e^{3m sqrt R} sum_{i=0}^m R^{i/2} <= max_{|z| <= R}|P| R^{-m}e^{5m sqrt R}   (sum_{i>=1}R^{i/2} <= 2 sqrt R).
With (5.1) this is (ii). QED

## 6. Sums of small spread: one well

**Proposition 7.** There are absolute C, delta_2 > 0 such that: let p have order m >= 1 and spread S <= 4m, let E in Efin, delta = |E| <= delta_2, L = log(1/delta). There is E' in Efin, E' = E or E' = E n J with an interval J, |E'| >= (1-C L^{-1/2})|E|, such that
   log sup_{[0,1]}|p| - int log|p| dw_{E'} <= m( log(4/delta) + C L^{-1/2} ).                                                              (6.1)
*Proof.* Put M_I = sup_{[0,1]}|p|, eta := L^{-2}, R := L^{-1} (L is as large as we need).
**Step 1 (a pointwise bound).** For x in [0,1]:  log|p(x)| >= log M_I - Cm log(1/eta) - sum_{w: |x-w| < eta} log(1/|x-w|)  (w runs over the zeros of p with multiplicity). Indeed use Lemma 2 (a) with r = 1/8; M_x(1/4) >= sup over an interval of length >= 1/4 in [0,1] >= 16^{-m}M_I by [A]; D(x,1/4) has at most 2m zeros (Lemma 1),
and those with |x-w| >= eta contribute log(4|x-w|) >= -log(1/eta).
**Step 2 (concentration of zeros).** If D := log M_I - int log|p|dw_E <= m log(4/delta), take E' = E. Let D > m log(4/delta). Divide [0,1] into intervals J_i with eta <= |J_i| <= 2eta; there are at most 1/eta; theta_i = w_E(J_i), N_i = number of zeros w with dist(w,J_i) < eta. By Lemma 1 N_i <= m+4eta S/(2 pi) <= m(1+3eta).
For every w, by Lemma 3 (iii) w_E({x in J_i : |x-w| < s}) <= min(theta_i, 2(s/delta)^{1/2}), so with s_0 = delta theta_i^2/4
   int_{J_i} log^+(1/|x-w|)dw_E = int_0^1 w_E({x in J_i: |x-w| < s})ds/s <= 4(s_0/delta)^{1/2} + theta_i log(1/s_0) = theta_i( L + 2 log(2/theta_i) + 2 ).
Integrate Step 1; sum_i theta_i log(1/theta_i) <= log(1/eta) and N_i <= 2m give D <= L sum_i N_i theta_i + Cm log(1/eta). As D > mL,
   sum_i N_i theta_i >= m(1-eps_1),  eps_1 := C log(1/eta)/L = 2C (log L)/L.                                                            (6.2)
So N_{i_0} >= m(1-eps_1) for some i_0. The number of all zeros with distance < eta from [0,1] is at most m+S(1+2eta)/(2 pi) <= 1.64m. If dist(J_i,J_{i_0}) >= 2eta, the zeros counted by N_i and N_{i_0} are different, so N_i <= (0.64+eps_1)m <= 0.7m. Let J be the union of the J_i with dist(J_i,J_{i_0}) < 2eta, an interval, |J| <= 10eta,
and theta = w_E([0,1] \ J). By (6.2) m(1-eps_1) <= (1-theta)m(1+3eta)+0.7m theta, so theta <= 4(eps_1+3eta) =: eps_2, and by Lemma 3 (iii) |E \ J| <= (pi delta/2)theta <= 2eps_2 delta. Put E' := E n J without isolated points; |E'| >= (1-2eps_2)delta.
**Step 3 (near J the sum is a polynomial of degree m).** Let x_1 be the midpoint of J, M(.) = M_{x_1}(.). Let W_a be the zeros with |w-x_1| <= 12eta, W_b the other zeros in D(x_1,2R), N_a, N_b their numbers. The zeros counted by N_{i_0} are in W_a, so with Lemma 1
   (1-eps_1)m <= N_a <= m+24eta S/(2 pi) <= m(1+16eta),   N_b <= m+4RS/(2 pi)-N_a <= m(3R+eps_1).                                      (6.3)
Let b_w be the Blaschke factors of D(x_1,2R) and g := p_c/( prod_{W_a}(z-w) prod_{W_b}b_w ), analytic and without zeros in D(x_1,2R); near the boundary circle |g| <= (1+o(1))M(2R)(2R-12eta)^{-N_a}. So v := log( M(2R)(2R-12eta)^{-N_a} ) - log|g| >= 0 is harmonic in D(x_1,2R).
Choose z_1, |z_1-x_1| = R, |p_c(z_1)| = M(R). Then |g(z_1)| >= M(R)(R+12eta)^{-N_a}, and by Lemma 6 (i) and (R+12eta)/(2R-12eta) <= (1/2)e^{24eta/R}
   v(z_1) <= m log 2 + 9m(2R)^{1/2} - N_a log 2 + 24N_a eta/R <= eps_3m,  eps_3 := eps_1+13R^{1/2}+48eta/R.
By Harnack v <= 9v(z_1) <= 9eps_3m on J (|x-x_1| <= 5eta < R). For x in J and w in W_b: |x-w| >= 7eta and |b_w(x)| >= 2R|x-w|/(6R^2) >= eta. So for x in J
   log|p(x)| >= log M(2R) - N_a log(2R) - 9eps_3m + sum_{W_a}log|x-w| - N_b log(1/eta).
Integrate with w_{E'} (E' in J) and use Lemma 4 (c): int log|p|dw_{E'} >= log M(2R) - N_a log(2R) - 9eps_3m - N_a log(4/|E'|) - N_b log(1/eta).
**Step 4 (from the scale R to [0,1]).** By Lemma 6 (ii) log M_I <= m log(1/(2R)) + 13mR^{1/2} + log M(2R). Subtract:
   log M_I - int log|p|dw_{E'} <= (m-N_a)log(1/(2R)) + 13mR^{1/2} + 9eps_3m + N_a log(4/|E'|) + N_b log(1/eta).
By (6.3) this is at most m log(4/delta) + m[ eps_1 log L + 13L^{-1/2} + 9eps_3 + 16eta log(4/delta) + 2 log(1/(1-2eps_2)) + (3R+eps_1)2 log L ]; with R = 1/L, eta = L^{-2}, eps_1 = O(log L/L), eps_2 = O(log L/L), eps_3 = O(L^{-1/2}) the bracket is O(L^{-1/2}). QED

## 7. Proof of Theorem Z and of the corollaries

Let I = [0,1], E in Efin, |E| = delta <= delta_0, |p| <= s_0 on E (Section 1), p in H_Lambda, p != 0, b in [0,1] with |p(b)| = sup_{[0,1]}|p|. Put p_0 = p. If p_j has order m_j >= 1 and spread S_j >= 3m_j, let p_{j+1} = (p_j)~ be the sum of Proposition 5 (for this b); its order is m_j-1. We stop at p_J when m_J = 0 or
S_J < 3m_J. The p_j do not depend on E. For EVERY E' in Efin with |E'| <= delta_1, (4.1) gives
   D_{E'}(p;b) <= D_{E'}(p_J;b) + J( log(4/|E'|) - 1/100 ).                                                                             (7.1)
If m_J = 0, take E' = E: log(|p(b)|/s_0) <= D_E(p;b) <= J(log(4/delta)-1/100), J = order of p.
If m_J >= 1, let E' be the set of Proposition 7 for p_J and E. As |p_J(b)| <= sup_{[0,1]}|p_J|, D_{E'}(p_J;b) <= m_J(log(4/delta)+CL^{-1/2}). As E' in E, int log|p|dw_{E'} <= log s_0. And log(4/|E'|) <= log(4/delta)+2CL^{-1/2} <= log(4/delta)+1/300 if delta_0 is small. With M = J+m_J = order of p:
   log( sup_I|p|/sup_E|p| ) <= D_{E'}(p;b) <= M log(4/delta) + C m_J L^{-1/2} - (M-m_J)/200.
Here M <= n-1. The exact list of p_J is a sublist of Lambda with m_J+1 elements and spread < 3m_J; the block B of Lambda between its extreme elements has the same spread and |B| >= m_J+1; so m_J <= |B|-1 <= m_* (also if m_J = 0).
Replace m_J by m_* and, if M < n-1, add (n-1-M)( log(4/delta) - 1/200 ) >= 0 to the right side: this is (1.1). QED (Z1: m_* <= n-1. Z2: m_* = 0.)

## 8. Numerical checks, what is open, steps for an auditor

*Numerics (sanity checks only).* `code_P/z5.py`: Lemma 4 (a), random E (1-5 intervals, |E| from 10^{-3} to .9), N <= 11: no violation. `code_P/z7.py`: Proposition 5 for random lists with gaps in [3,6] and [4,8], m <= 10, E = small intervals containing the zeros, |E| = .02, .1, .3: the cost minus log(4/|E|) was always <= -.31
(2000 runs or 170 s for each of the six choices). So the step seems to be harmless also for ratios |E|/|I| that are not small.
*Open.* (T4) itself, that is e^{o(n)} instead of e^{eps(delta)n} for fixed delta, for lists with a block of almost n elements and spread < 3n/|I|. In (1.1) the loss comes only from Proposition 7 (S < 3m).
*To attack.* (1) Lemma 4 (a): the two applications of Cauchy's theorem (logarithmic singularities of log f and the singularities |x-x_0|^{-1/2} of chi on R may coincide; the arc), the sign of chi on R \ E, the bathtub principle with total mass pi N/c. (2) Proposition 5: the far zeros (dyadic sum), complex zeros (|psi| <= |q|), all constants
independent of S/m. (3) Proposition 7, Step 2: the count 1.64m of all zeros near [0,1] and the disjointness for dist(J_i,J_{i_0}) >= 2eta. (4) Step 3: N_a may be larger or smaller than m; Harnack in D(x_1,2R). (5) Section 7: the sums p_j do not depend on E, so E' may be chosen after the last step.
