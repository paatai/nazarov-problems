Curated by Paata Ivanisvili

# N129, all lists: fourth text of constructor C: many small clusters (periodic lists), consequences of the absolute constant 9, near-optimal configurations

**Corrected text (integrator, 30 December 2026).** Theorems, proofs and numbers are those of the audited text `constructor_C4_audited.md` (md5 0fbc1ebb8615421cda958eb6ca09f77c); the changes F1 to F9 of the hostile audit are carried out and marked [F1] to [F9]. Sections 1-3: complete proofs, both checks (see `AUDIT.md`; conjectures and numerical remarks are marked). Sections 4, 5: structure, heuristics and numerical results, marked as such. (T4) for ALL lists is NOT proved.
Notation of [C2], [C3] = `constructor_C3.md`: p in H_Lambda has order m = n-1, S = spread, h = log|p|, avg_E = mean over E, w_E canonical measure (arcsine law if E is an interval). [P] = `../turan-constant-four-P/constructor.md` (audited).

## 1. Many small clusters: periodic symmetric lists, (T4) without loss

This is the case that was named critical in the brief (n/k clusters of size k at mutual distance D, D|I| > 2.19). For D > 0, N >= 1, c real and a finite set K in (-D/2,D/2) of k different numbers with K = -K let
  Lambda(K,D,N) := c + K + D{ -(N-1)/2, -(N-3)/2, ..., (N-1)/2 }     (kN different frequencies: N translates of the cluster K).
Every cluster of two points is symmetric: K = {-eps/2, eps/2}, 0 < eps < D, gives the pairs {a+Dj, a+Dj+eps}, j < N.

**Theorem 1.1 (Chebyshev property).** Every p in H_Lambda, Lambda = Lambda(K,D,N), p not 0, complex coefficients allowed, has at most kN-1 different zeros in every open interval of length 2 pi/D.

**Theorem 1.2.** Let I be a bounded interval and let Lambda be the union (as a list, with multiplicities) of finitely many lists Lambda(K_i,D_i,N_i) with the same centre c and with D_i <= 2 pi/|I| [F2], n >= 2 elements in all. Then for all p in H_Lambda and all measurable E in I, |E| > 0:
  sup_I|p| <= (49/60)^{1/2} (4|I|/|E|)^{n-1} sup_E|p|.
*Examples.* (a) All lists of pairs {a+Dj, a+Dj+eps}, 0 <= eps < D, D <= 2 pi/|I|; so {5j,5j+eps} for |I| = 1, which was on the list of open examples in [C3], Section 7. (b) [F8] Symmetric clusters with any number of points and diameter < D, repeated with a period D <= 2 pi/|I|; also with different N for different pairs +-kappa of points of the cluster (if two of these N have different parity, then the two lattices are shifted by D/2 against each other). For diameters larger than D Theorem 1.1 is false: K = {-0.6D,0.6D}, N = 1.
(c) K_i = {0}: symmetric progressions with multiplicities ([P], Theorem D; published as Theorem 1.7 of `paper/turan-constant-four-lists`, with the better factor c_n(|I|/|E|) <= min(n rho^{n-1}, (49/60)^{1/2}(4|I|/|E|)^{n-1}); Theorem 1.2 holds with this factor) [F9].

*Proof of Theorem 1.1.* Scale to D = 1, c = 0; w = e^{ix}. Then p(x) = e^{-i(N-1)x/2} sum_{kappa in K} e^{i kappa x}P_kappa(w), deg P_kappa <= N-1. Suppose p has kN different zeros in an open interval of length 2 pi. Choose N of them, b_1..b_N, and let A be the set of the other M := (k-1)N zeros.
*(1) Division.* With omega(x) = prod_j sin((x-b_j)/2), partial fractions of P_kappa(w)/prod_j(w-e^{ib_j}) (degree of the numerator < N) and w-e^{ib} = 2i e^{i(x+b)/2}sin((x-b)/2) give
  p(x) = C omega(x)Q(x),  Q(x) = sum_{j=1}^N Phi_j(x-b_j),  Phi_j(u) = sum_{kappa in K} c_{j kappa} e^{i kappa u}/sin(u/2),   C not 0,  (P_kappa)_kappa <-> (c_{j kappa}) bijective.
p(b_j) = 0 means sum_kappa c_{j kappa} = 0 for every j. So Phi_j is analytic for |Re u| < 2 pi, and Q(a) = 0 for a in A (omega(a) is not 0).
*(2) Laplace representation.* For |kappa| < 1/2, int_0^infinity sinh(av)/sinh(v/2)dv = pi tan(pi a), |Re a| < 1/2. Fourier inversion on the line u = iv, where Phi_j decays exponentially, and analytic continuation give for |Re u| < 2 pi
  Phi_j(u) = int_R e^{us}tau_j(s)ds,  tau_j(s) = i sum_kappa c_{j kappa}tan(pi(kappa+is)) = -2y sum_kappa c_{j kappa}/(y+zeta_kappa),   y = e^{2 pi s}, zeta_kappa = e^{2 pi i kappa}
(tan(pi(kappa+is)) = i(y-zeta)/(y+zeta), and sum_kappa c_{j kappa} = 0 is used twice). So tau_j = -2yp_j(y)/Z(y), Z(y) = prod_{kappa in K}(y+zeta_kappa), p_j a polynomial of degree <= k-2 (the coefficient of y^{k-1} is sum_kappa c_{j kappa} = 0).
**As K = -K and |kappa| < 1/2, the numbers zeta_kappa are pairwise conjugate or equal to 1, and none is -1; so Z(y) > 0 for y > 0.** Hence, on the interval that contains all the zeros,
  Q(x) = -2 int_R e^{xs} W(s)G(s)ds,  W = y/Z(y) > 0,  G(s) = sum_{j=1}^N e^{-b_js}p_j(e^{2 pi s}).
(The integral converges absolutely if |x-b_j| < 2 pi for all j: W is O(e^{-2 pi(k-1)s}) at +infinity and O(e^{2 pi s}) at -infinity.)
*(3) Descartes.* G is a combination of the functions e^{(2 pi i'-b_j)s}, 0 <= i' <= k-2, 1 <= j <= N, whose real exponents are different (the b_j are different and lie in an interval of length < 2 pi). Write G = G_1+iG_2 with real coefficients. If G_1 is not 0, it has at most M-1 real zeros, so at most M-1 sign changes s_1 < ... < s_r. Then
prod_i(d/dx-s_i) int e^{xs}WG_1ds = int e^{xs}prod_i(s-s_i)WG_1ds is not 0 anywhere, and by Rolle's theorem (d/dx-s_i = e^{s_ix}(d/dx)e^{-s_ix}) int e^{xs}WG_1ds has at most r <= M-1 zeros. But it is -(1/2)Re Q (x real), which vanishes on A, |A| = M. So G_1 = 0, in the same way G_2 = 0. Then all p_j = 0, so all c_{j kappa} = 0 and p = 0. QED
*With multiplicities.* The theorem is true with multiplicities for all p in H_Lambda: a complete proof along the same lines is in `audit_hostile_C4.md`, Section 4, (1); another proof, with a chain of operators of second order and Sturm's theorem, is in `blind_reconstruction_C4.md`, Section 2 (for real functions), and in Section 12 of `paper/turan-measurable-progressions`, version 2. So the quotation of Hartman and Opial in the next proof is not needed.

*Proof of Theorem 1.2.* Let c = 0 and let J be an open interval of length |I|+eps_0 < 2 pi/max D_i. L_i := prod_{lambda in Lambda(K_i,D_i,N_i)}(d/dx-i lambda) is a real operator of order n_i, because the list is symmetric. By Theorem 1.1 no nontrivial real solution of L_iq = 0 has n_i different zeros in J; for linear equations on open intervals
this implies that no nontrivial solution has n_i zeros with multiplicities (P. Hartman, Unrestricted n-parameter families, Rend. Circ. Mat. Palermo (2) 7 (1958), 123-142: open intervals, continuous coefficients; Z. Opial, J. Differential Equations 3 (1967), 88-91) [F9], so L_i is disconjugate on J. As in [P], Section 7 (f), Polya's factorisation of L_i on compact subintervals and Rolle's theorem show by induction that every real function q not 0 in H_Lambda has at most
n_1+n_2+...-1 = n-1 zeros in J. This is the hypothesis of [P], Theorem D, whose conclusion is the assertion (in [P] c is twice the centre). If D_i <= 2 pi/|I|, apply this to intervals I' in I with |I'| < |I| and to E n I', and let I' -> I [F2]. QED

**Theorem 1.3 (pairs, COMPLEX zeros).** Let D > 0, 0 < eps < D, and let Lambda consist of n >= 1 consecutive elements of the set D Z u (D Z+eps). Then every p in H_Lambda, p not 0, complex coefficients, has at most n-1 complex zeros, counted with multiplicities, in every closed vertical strip of width 2 pi/D.

(Theorem 1.1 is about real zeros in open intervals. Lemma Z of [C] gives only 3(n-1)/2 here. No symmetry or reality is used.)
*Proof.* Let D = 1 and W = iz: p = sum c_je^{lambda_jW}, strips become a <= Im W <= a+2 pi; a = 0 without loss. Put Delta(W_1..W_n) = det(e^{lambda_jW_i})/prod_{i<k}(W_i-W_k), an entire symmetric function; there is p not 0 in H_Lambda with the zeros W_1..W_n (with multiplicities) if and only if Delta = 0.
Claim C(n): Delta is not 0 on R_n := {0 <= Im W_i <= 2 pi}^n, for all these lists with n elements and all eps in (0,1). C(1) is clear. Let n >= 2 and let C(n') hold for n' < n. The position of the first element of Lambda (in Z or in Z+eps) is fixed; let Z_0 be the set of all eps in (0,1) for which Delta has a zero in R_n.
*(1) Z_0 is closed in (0,1).* Let eps_k -> eps_0 in (0,1) and let W^(k) in R_n be zeros. If all Re W_i^(k)-Re W_j^(k) stay bounded, translate and pass to the limit. Otherwise a subsequence splits the indices into groups G_1..G_q, q >= 2: bounded differences inside a group, Re W on G_{g+1} minus Re W on G_g -> +infinity.
Expand the determinant along the groups (Laplace) and divide by the Vandermonde products of the groups. The term in which G_1, G_2, ... get the smallest, the next, ... exponents (consecutive blocks Lambda_1 < Lambda_2 < ...) is, up to an exponential factor, prod_g Delta_{Lambda_g}(G_g); this is bounded away from 0 by C(|G_g|) and compactness (after a translation of each group). All other terms are smaller by factors that tend to 0. So Delta is not 0 for large k, a contradiction.
*(2) At the first failure all zeros are on the two boundary lines.* 1/2 is not in Z_0: for eps = 1/2 p is an exponential times a polynomial of degree <= n-1 in e^{W/2}, which is injective on the strip. Suppose that Z_0 is not empty and let eps_* be a point of Z_0 nearest to 1/2, Delta(W*) = 0 for eps_*. Let 0 < Im W*_n < 2 pi.
The function zeta -> Delta(W*_1..W*_{n-1},zeta) is not identically 0: otherwise the rows of W*_1..W*_{n-1} (with derivatives for multiple points) are linearly dependent, and Delta_{Lambda'}(W*_1..W*_{n-1}) = 0 for the first n-1 elements Lambda' of Lambda, against C(n-1). By Hurwitz' theorem this function has a zero near W*_n for all eps near eps_*, so all these eps are in Z_0, against the choice of eps_*. Hence Im W*_i is 0 or 2 pi for all i.
*(3) This is impossible.* Multiply p by an exponential and, if necessary, exchange the two progressions (eps -> 1-eps): p = A(e^W)+e^{eps W}B(e^W), deg A <= N_1-1, deg B <= N_2-1, N_1+N_2 = n, N_2 <= N_1 <= N_2+1, eps in (0,1), eps not 1/2. Put y_i = e^{W*_i} > 0, q = e^{2 pi i eps}, not real. If t and t+2 pi i are both zeros, then A(e^t) = B(e^t) = 0 (q is not 1);
so p = (e^W-e^t)p_1, where p_1 belongs to a list of the same kind with n-2 elements and still has n-2 zeros in the closed strip: against C(n-2) (for n = 2: A = B = 0). So every y belongs to one line only. Let omega(x) = prod(x-y_i), B^#(x) = conj B(conj x). The degree of AB^# is <= n-2, so the residues of AB^#/omega have the sum 0.
On the line Im W = 2 pi sigma (sigma = 0, 1) A+q^sigma x^eps B vanishes at y with the multiplicity of y in omega (x^eps real for x > 0), so Res_y(AB^#/omega) = -q^sigma rho_y, rho_y := Res_y(x^eps BB^#/omega), and rho_y is real. With X, Y = sum of rho_y over the zeros of the lines sigma = 0, 1: X+qY = 0, hence X = Y = 0 and sum_y rho_y = 0.
But the integrand x^eps BB^#/omega is O(|x|^{eps-2}) at infinity (2N_2 <= n) and O(|x|^eps) at 0; deforming the contour to the negative half axis,
  sum_y rho_y = +-(sin(pi eps)/pi) int_0^infinity t^eps |B(-t)|^2/prod_i(t+y_i) dt.
So B = 0, then A has n > N_1-1 zeros, A = 0, p = 0. Contradiction; Z_0 is empty. QED

**Proposition 1.4 (quantitative form on two lines).** Let Lambda be as in Theorem 1.3 (W = iz), and let every W_i lie on one of two horizontal lines at distance 2 pi/D. Then |det(e^{lambda_jW_i})| >= |det(e^{lambda_j Re W_i})|.
*Proof.* (The blind reconstruction gives the exact quotient of the two sides, `blind_reconstruction_C4.md`, Theorem 2.) D = 1, lines Im W = 0, 2 pi; let the y_i = exp(Re W_i) be different (continuity gives the rest), sigma_i in {0,1} the line of W_i, q = e^{2 pi i eps}, lambda_0 < lambda_1 < ... in {0..N_1-1} u {eps..eps+N_2-1}. The elements of Lambda belong alternately to the two progressions, so the Laplace expansion along the rows with sigma_i = 1 gives
det(e^{lambda_jW_i}) = +-sum_v R_v(-q)^v =: +-R(-q), where R_v >= 0 are sums of products of two generalised Vandermonde determinants with positive nodes, and the determinant for the real parts is +-R(-1). On the other hand multiplication by the matrix (y_i^k/omega'(y_i))_{k < N_2, i}, which annihilates the columns y_i^{k'}, k' < N_1, gives
R(-q) = const det(X+qY), X, Y = ( sum_{sigma_i = 0, 1} y_i^{k+k'+eps}/omega'(y_i) )_{k,k' < N_2}, real symmetric, and X+Y is definite (the integral in (3)). So R has only real zeros; as its coefficients are >= 0, R(eta) = c eta^u prod(1+a_v eta), a_v >= 0, and |1-a_vq| >= |1-a_v| for |q| = 1. QED

*Remarks.* (0) Theorem 1.3 with [C], Section 6 (univalence of quotients, Goluzin's inequality; it needs only the zero count in strips) gives (T4) for pairs a second time, for |I| <= 0.697*2 pi/D, without Haar spaces. The zero count is a delicate property: for ONE progression {0,1,...,N-1} and ONE more frequency M+1/2, 0 <= M <= N-2, there are p with 3(N-1)/2 zeros (N odd) in a strip of width 2 pi, although n-1 = N
(`pmu.py`: P(w^2)+cw^{2M+1}, w = e^{iz/2}, a small perturbation of an even polynomial with zeros on iR), while (T4) is not changed by one frequency ([C3], Lemma 2).
*Conjecture (2-dense lists).* If lambda_{j+2}-lambda_j <= D for all j, then every p in H_Lambda has at most n-1 zeros in closed vertical strips of width 2 pi/D. By [C], Section 6, this would give (T4) for ALL such lists (no symmetry, irregular pairs) with D <= 4.38/|I|: only the sum of two consecutive gaps would count, not every single gap (2.19/|I| in [C]).
Numerics (`strip2.py`, `twosheet.py`, `s1chk.py`): no violation; for points W_i on two horizontal lines at distance 2 pi/D even |det(e^{lambda_jW_i})| >= |det(e^{lambda_jRe W_i})| in all tests (minimum of the quotient 1.0000), and the quotient decreases in every gap (`gapmono2.py`). For pairs this is Proposition 1.4. What is missing for irregular lists: the phases e^{2 pi i lambda_j/D} are no longer constant on the two chains of every second frequency. For independent phases the inequality is false, so a proof must use that they come from the lambda_j. For lists with lambda_{j+3}-lambda_j <= D the analogue with width 3 pi/D is false (excess 2 found), with 0.85*3 pi/D no violation.
(1) Numerical test (`conj.py`, `conj2.py`, `conj3.py`, two-point determinants with 60 digits): the first conjugate point of Lambda(K,1,N) is > 2 pi in all tests with K = -K; for pairs (k = 2, eps not D/2; for eps = D/2 the list is one progression and the point is 4 pi for every N) it tends to 2 pi for N -> infinity, so Theorem 1.1 is sharp for k = 2 [F7]. For k = 3, 4 it is close to k pi (between 0.90k pi and 1.6k pi for N >= 3, `conj4.py` and the hostile audit; for N = 1 it can be 0.72k pi) [F7].
Conjecture: asymptotically k pi, that is: mean gap < pi/|I| is enough. (2) For lists that are not symmetric W has a complex factor and the argument gives nothing. (3) [F3] Let K = -K, k fixed, N -> infinity. For D|I| <= 2 pi see Theorem 1.2. The numbers a_j = p(x+2 pi j/D) form a power sum with k unimodular nodes. If U in I is an interval with |U| >= 2 pi k/D and x is in I to the left of U, there is an integer 0 <= l <= D|I|/2pi with x+2 pi j/D in U for l < j <= l+k, and Turan's first main theorem gives |p(x)| <= (2e(l+k)/k)^{k-1} sup_U|p|; the same to the right of U.
So sup_I|p| <= (C D|I|)^{k-1} sup_U|p| if D|I| >= 2 pi k. This factor is e^{o(n)} if log(D|I|) = o(n). If D|I| >= 2K_0k (K_0 from [C3], Theorem 4), then all blocks with at least eps n elements satisfy (W) for large n, and [C3], Theorem 4, applies for |E| >= delta_0|I|. In the remaining case divide I into floor(D|I|/2 pi k) equal intervals U; one of them has |E n U|/|U| >= |E|/|I|.
So for |E| >= delta_0|I| only 2 pi < D|I| < 4 pi k is open, for pairs 2 pi < D|I| < 8 pi.

## 2. Consequences of Theorem 5

**Corollary 2.1.** Let p have n real frequencies, I a bounded interval, m = n-1.
(a) |{x in I : |p(x)| <= sigma^m sup_I|p|}| <= 9 sigma|I| for all sigma > 0, m >= 1.
(b) For all q > 0 and measurable E in I, |E| > 0:  sup_I|p| <= (9|I|/|E|)^m ( (1/|E|)int_E|p|^q )^{1/q}. The constant does not depend on q.
(c) [F1] (For integer exponents and I = one period Theorem M6(c) of line M is stronger: sum|c_k| <= (2/mu(E))^{n-1} exp(mean of log|p| over E), see `../turan-constant-four-M6`. Nazarov 1993, Theorem 1.4, has 16e/pi < 14 in place of 2, with sup_E|p| on the right.)
(d) sup_I|p| <= 9^m exp(avg_I log|p|), and sup_{I'}|p| <= (9|I'|/|I|)^m exp(avg_I log|p|) for intervals I in I'.
Proof. (a) is (6.0) for the set itself. (b) Jensen's inequality: avg_E log|p| <= (1/q)log avg_E|p|^q. (d) E = I. QED (The form with the logarithmic mean and an unspecified constant is Friedland, arXiv:2606.24823, Theorem 1.2.)

(The blind reconstruction proves Lemma 2.2 with 1.74 in place of 2.71.)

**Lemma 2.2 (outer part, explicit).** Let F~ be the function of [C3], Section 6, Step 4. For every p of order m, every real X and Y > 0:
  |F~(X-iY) - iS| <= 2.71 m/Y,  that is |grad(P_Y*h)(X)| <= 2.71 m/Y  (P_Y the Poisson kernel).
(It replaces the constant C_1 of (F3) in [C2], Section B, about 21.) So in [C3], Step 5, near-optimality is not needed: (6.5) holds for all p.
Proof. X = 0, Y = 1. A_0 := avg_{[-1,1]}h. By (d), h(t) <= A_0+m log(9 max(1,|t|)), and for J in [-T,T], T >= 1:  A_0 <= avg_Jh + m log(18T/|J|); for an interval J in [t_1,t_2], t_2 >= 1, one may take [-1,t_2]: A_0-avg_J h <= m log( 9(1+t_2)/|J| ). With K_1, K_2 as there (Y = 1) and the layer cake formula:
int hK_1 <= m[ (log 9)/pi+1/2 + (log 9)/pi+1/2-1/pi ] <= 2.081m   (int_1^inf log t (t^2-1)/(t^2+1)^2 = int_0^1 log(1/t)(1-t^2)/(1+t^2)^2 = pi/4);
-int hK_1 <= m[ (log 9)/pi + (log 9)/pi + (2/e)(3*3^{1/2}/(8 pi)+1/(8 pi)) ] <= 1.581m;
|int hK_2| <= m[ (log 9)/pi + (log 2)/(2 pi) + (log 9)/pi + 0.585/e ] <= 1.725m   (superlevel sets [t_1,t_2] of K_2, maximum 0.2068 at 1/3^{1/2}: int max(1,t_2)dlambda <= 0.366, plus 0.207).
(2.081^2+1.725^2)^{1/2} <= 2.71. QED

**Corollary 2.3 (one removal step for every p, uniform mean).** I = [0,1], E in I, |E| = delta, p of order m, spread S = sm, b in I, p(b) not 0. For one of the two extreme frequencies the sum g = p'-i lambda p satisfies
  [h(b)-avg_Eh] <= [log|g(b)|-avg_E log|g|] + log(1/delta) + T(s,delta) - log(s/2),   T(s,delta) = sup_e int_0^1 log( (4mu^2/tau^2+delta^2s^2)^{1/2}+delta B )d tau, mu, B as in [C3], (6.6) with 2.71 in place of 2.7.
Proof. |g(b)/p(b)| >= S/2; for the mean use [C3], (6.6), (6.7) and Lemma 2.2. QED   T(s,delta)-log(s/2) decreases in s and increases in delta ([C3], Step 8); it is < log 4 for s >= 11, delta <= 0.1 and for s >= 35, delta <= 0.3 (`c4chk.py`).

**Corollary 2.4 (well spread lists, explicit).** Let |E| <= 0.1|I| and K = 11, or |E| <= 0.3|I| and K = 35. If all gaps of the list are >= K/|I| [F4], then sup_I|p| <= (4|I|/|E|)^{n-1}sup_E|p|, even with exp(avg_E log|p|) on the right.
Proof. As in the proof of (6.0) let b be the maximum point of |p|; no splitting of I is needed: apply Corollary 2.3 on I itself (b in I arbitrary), remove one extreme frequency after the other (every g has as list a block of the list of p, with possible zero
coefficients: pass to the smallest block that contains the exact list, its order is not larger), until one frequency is left, for which h(b) = avg_E h. QED

**Corollary 2.4' (addition of the hostile audit; one reader and the integrator) [F4].** Let |E| <= delta|I|, c := T(K,delta)-log(K/2) < log 4, theta := (log 4-c)/(log 9-c). If every block B with |B|-1 >= theta(n-1) has spread(B) >= K(|B|-1)/|I|, then the inequality of Corollary 2.4 holds. (delta = 0.1: theta = 0.145 for K = 20; delta = 0.3: theta = 0.065 for K = 100.)
Proof. Remove extreme frequencies with Corollary 2.3 as long as the block has order >= theta(n-1); each step costs <= log(1/delta_E)+c, delta_E = |E|/|I|. At the end the block has an order m_J < theta(n-1), and (6.0) gives h(b)-avg_E h <= m_J log(9/delta_E). The sum is <= (n-1)log(1/delta_E)+(n-1-m_J)c+m_J log 9 <= (n-1)log(4/delta_E). QED

## 3. The canonical mean on intervals: an optimal base point cannot sit at the edge with a flat p

In every argument with near-optimal configurations for a logarithmic mean one needs -h'(b) >= m/(e-b) at the optimal base point b. For the uniform mean this is Step 1 of Theorem 5. For the canonical mean the optimum could be at b = min E, where only a one-sided condition is available. For intervals this does not happen:

**Lemma 3.1.** Let p be of order m >= 1, e real, and V := sup over b <= a < e, p(b) not 0, of h(b) - int h dw_{[a,e]} - m log((e-b)/(e-a)). If V >= m log 4 and the supremum is attained at (a,b), then -h'(b) >= m/(e-b).
Proof. If b < a, b is a critical point of h(b)-m log(e-b): equality. Let b = a. For x < e put e-x = exp(rho), psi(rho) := h(x)-m rho, and let xi = log(1/sigma), sigma with the arcsine law on [0,1]. For E = [x,e] and base point x the functional is
  Delta(rho) = psi(rho) - E psi(rho-xi) + m log 4 <= V   (E xi = log 4),  with equality at rho_0 = log(e-b).
xi has the density f(t) = e^{-t/2}/(pi(1-e^{-t})^{1/2}) = sum_{k >= 0} c_k e^{-(k+1/2)t}, c_k > 0. So the Laplace transform f^ is a Stieltjes function, 1/f^ - 1 is a complete Bernstein function that vanishes at 0, and f^/(1-f^) is a Stieltjes function: the renewal density u = f+f*f+... is completely monotone, decreasing, and
u(infinity) = 1/E xi = 1/log 4. If p has a zero of order k at e (k >= 0), then psi(rho) = (k-m)rho+c+o(1) and Delta -> k log 4 for rho -> -infinity, exponentially fast. Iterating psi = E psi(. - xi)+Delta-m log 4 we get for eta > 0
  psi(rho_0-eta)-psi(rho_0) = Delta(rho_0-eta)-Delta(rho_0) + int_0^infinity [Delta(rho_0-eta-t)-Delta(rho_0-t)]u(t)dt - (k-m)eta.
The first difference is <= 0. With D(t) := Delta(rho_0-t)-k log 4 <= V-k log 4 =: V_1 the integral is int_eta^infinity D(t)[u(t-eta)-u(t)]dt - int_0^eta D(t)u(t)dt <= V_1( int_0^eta u - eta/log 4 ) - int_0^eta D u = int_0^eta (V-Delta(rho_0-t))u(t)dt - eta V_1/log 4,
and the last integral is o(eta), because Delta is differentiable at its maximum rho_0 (h is analytic at b) and u(t) = O(t^{-1/2}). So psi(rho_0-eta)-psi(rho_0) <= o(eta)-eta( V/log 4 - m ), that is psi'(rho_0) >= V/log 4-m >= 0, and -(e-b)h'(b) = m+psi'(rho_0) >= V/log 4 >= m. QED
(Complete monotonicity of the renewal density for Stieltjes functions: R. L. Schilling, R. Song, Z. Vondracek, Bernstein Functions, Theorem 7.3.)

*More is true [F5].* In the case b = a the points b' < a are admitted, so the derivative from the left of h(b')-m log(e-b') at b is >= 0, that is -(e-b)h'(b) <= m. With the lemma -(e-b)h'(b) = m = V/log 4. So V > m log 4 is impossible for b = a: then b < a, and -h'(b) = m/(e-b) with equality. The blind reconstruction proves equality in all cases, and that for sums with m+1 terms, m >= 1, the case b = a does not occur at all.

For sets with several components the corresponding statement is open (the chain x -> law w_{E n [x,e]} is no longer a renewal process). This is one of the points where the plan "canonical mean + near-optimal configuration" is incomplete for general E.

## 4. The condition of Theorem 5 on R: what a near-optimal p looks like

(For later use; all from [C3], Section 6, Steps 1, 2, for the uniform mean; the inequalities on [0,1] and for x >= 1 hold with an additional error +eps_1, see (6.2) there [F6].) At a near-optimal quadruple with I = [0,1], b = 0: h'(0) = -m; h(x) <= h(0)+m log(1-x) (x <= 0); h <= h(0) on [0,1]; h(x) <= h(0)+m log x (x >= 1); every interval mean avg_{[alpha,beta]}h, 0 <= alpha < beta, is >= h(0)-V_m-m log(beta/(beta-alpha)).
The number of zeros of p with |Re z-1/2| <= r is at most m+Sr/pi; it is O(m) if S = O(m) [F6]. The outer part of p is controlled at every point (Lemma 2.2) although p may have complex zeros on both sides of R.

## 5. Heuristics and numerical results for (T4) (NOT proved)

**5.1. Adding a frequency.** Let V_m be the supremum of a functional log|p(b)|-(logarithmic mean over E)-m log(|I|/|E|) over all lists of order m. At a near-optimal p (more precisely if V_{m+N}-V_m <= vN+small and V_m-V_{m-N} >= vN-small, which can be arranged for blocks of N = eps m frequencies near the supremum v of V_m/m) one has two kinds of inequalities:
(R) removal of any frequency m xi of the list: cost(xi) >= v;   (A) adding any real frequency m xi: cost_low(xi) <= v.
With p'/(mp) = u'(x) -+ i pi nu(x) (real zeros of density nu; centred frequencies), cost(xi) = int (1/2)log(u'^2+(pi nu+|xi|)^2)dw - (1/2)log(1/L^2+xi^2), cost_low the same with (pi nu-|xi|)^2. For xi = 0 both agree. (A) uses p_+ with (D-i m xi)p_+ = p; the free constant in p_+ makes p_+ small on E if E is ONE interval.
If E has K components, one constant per frequency cannot repair the K-1 jumps int_{gap}e^{-i lambda y}p(y)dy; they are harmless only if |xi| >= A_G (A_G = 2(height of u in the gap)/(length)), or after moving one zero per frequency and gap from E to the saddle point of u-i xi y in the gap (loss: the height of U_E there).
*Numerics (`lmin.py`; one interval, real zeros, class of [C2], Section H):* (A) at xi = 0 and (R) at xi = +-s/2 exclude v >= log 4 for the canonical mean as soon as s >= 0.7 (needed relaxation of (A) for v = log 4: s = 1: .012-.030; 1.5: .065-.11; 2: .15-.23; 3: .31 and more, for |E|/|I| between .3 and .7).
Without (A) the relaxed problem has values above log 4 (`interior.py`, `equil.py`, `twoint.py`); the removal of interior frequencies, stationarity under translations and dilations, and subintervals of E do not remove the excess; for two intervals the excess decreases slowly with the gap.
**5.2. Consequence for a proof of (T4).** What is missing are (i) a substitute of (A) for sets with gaps, (ii) the pointwise inequality |q(x)| >= |q(0)|prod|x-t_k| for S|I| <= 0.7m and arbitrary gaps (line P, Theorem S, has it for S|I| <= kappa_1m; numerically it is true up to 2m), (iii) the edge problem of Section 3 for general E, (iv) complex zeros.
**5.3. An unproved inequality.** (V') of [C3], Remark (3), and the stronger (H'): |arg O(x)-mean| <= pi m/2 for the outer part O of p ((H') implies (V'), because a harmonic function bounded by M in a half plane has gradient <= 2M/(pi y)). (H') is the statement that general p satisfies the same constraint "zero count minus density in [-m/2,m/2]" as sums with real zeros; with it (iv) disappears.
