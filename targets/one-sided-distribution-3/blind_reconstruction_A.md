Curated by Paata Ivanisvili

# Blind reconstruction, N130, target one-sided-distribution-3

Started: Tue Dec 29 2026, 7:13 PM Pacific. Level: 1 (only the statements file was read). State of this version: see the last lines.

| claim | verdict |
|---|---|
| Theorem 1 | PARTLY: proved (level 1) with J^2 (1+log J)^3 ab <= c_0 M in place of J ab log^2(2+M) <= c_0 M (Theorem 1', part C); so as stated for J(1+log J)^3 <= log^2(2+M); larger J: in work |
| Theorem 2 | follows from Theorem 1 (part A, complete); PROVED (level 1) for kappa < delta/2; delta/2 <= kappa < delta: in work |
| Corollary 3 | PROVED (level 1), parts B, C, D |

Convention: (A) denotes the quoted coefficient theorem for H^2(D) with the constant C_A.

## Status log
- 10:00 PM PT: plan found (not yet verified line by line). Three phases: (1) scales |x| >= T_1 = M^C a: on a subinterval I of [-2T,-T] of length T M^{-C1} with |E cap I| <= 2a M^{-C1} there is NO loss (outer function + Hilbert-Schmidt, "small x small" lemma); parts of Sigma that are thin at scale T are eliminated by extrapolation from I; (2) the C log M dyadic scales M/b <= T <= T_1 with theorem (A), one application per scale; (3) analytic continuation to |x| <= c M/b. The plan seems to give a power log^3 of (2+M) but no factor J. To be checked.

- 10:25 PM PT: the one-step version of phase (1) contained an error (a frequency cut-off by few point masses cannot work on a long range), withdrawn. Message "level 2 request" sent. Meanwhile: Theorem 2 and Corollary 3 from Theorem 1, and a weaker form of Theorem 1.

---

## A. Theorem 1 implies Theorem 2 (complete)

Assume Theorem 1. Multiplying f by a constant c in (0,1] keeps all hypotheses (the constants in O(...) change), so ||f|| <= 1.

**Step 1 (sets from the majorants).** Let Phi(t) <= C e^{-eps t^p} for t >= t_0. For M >= 1 put t_M = A M^{1/p}, y_M = C e^{-eps A^p M}, E^0 = {x<0 : |f(x)| > y_M}. If M is large, t_M >= t_0, and Phi <= y_M on (t_M,oo), hence |E^0| <= |{Phi > y_M}| <= t_M, and by the layer cake formula
 int_{R_- \ E^0} |f|^2 = int_0^{y_M} 2y |{x<0 : y<|f(x)|<=y_M}| dy <= int_0^oo min(Phi(t),y_M)^2 dt <= y_M^2 t_M + C^2 int_{t_M}^oo e^{-2 eps t^p} dt <= (1/2) e^{-2M},
if A = A(eps,p) is large and M >= M_*(f). The same for f^ and Psi with M^{1/q}: a set Sigma^0 with |Sigma^0| <= A' M^{1/q}.

**Step 2 (symmetry).** g(x) = conj(f^(x)) has g^ = conj(f). So (ii), (iv) for f are (i), (iii) for g with p,q interchanged. Passing to a subsequence we may assume that (i) holds for all k or (iii) holds for all k.

**Step 3, case (i).** Let a_k = 2^m be the smallest power of 2 with 2^m >= K M_k^{1/p}, m >= 0; a_k <= 2K M_k^{1/p}. The intervals [-2^{i+1}a_k, -2^i a_k) are intervals of the grid [-2^{i+1},-2^i), so J_{E_k}(a_k,oo) <= 1+M_k^kappa =: J. Take Sigma = Sigma^0 from Step 1 with M = M_k and b_k = max(A',1) M_k^{1/q}. Then
 J a_k b_k log^2(2+M_k) <= C M_k^{kappa+1/p+1/q} log^2(2+M_k) = C M_k^{1-(delta-kappa)} log^2(2+M_k) = o(M_k), J log(2+M_k) = o(M_k),
so Theorem 1 with (T1) applies for large k.

**Case (iii).** Take E = E^0 from Step 1, a_k = max(A,1) M_k^{1/p}, b_k = K M_k^{1/q}, N_k = the integer part of exp(M_k^kappa), T_k = C_0 N_k M_k log(2+M_k)/b_k. The number of i >= 0 with 2^i a_k <= T_k is at most 1+log_2^+(T_k/a_k) <= C M_k^kappa for large k. So (T2) holds with J = C M_k^kappa, and the two smallness conditions hold as in case (i).

**Step 4 (conclusion).** In both cases b_k -> oo, M_k/b_k >= c M_k^{1-1/q} -> oo. The functions w_k of Theorem 1 satisfy 0 <= w_k <= 1 and w_k -> 1 pointwise, so w_k f -> f in L^2, (w_k f)^ -> f^ in L^2. For every B>0: int_{-B}^{B} |f^|^2 = lim int_{-B}^{B} |(w_k f)^|^2 <= lim e^{-2 c_1 M_k} = 0. So f = 0.

**The last sentence of Theorem 2.** Let int_{-oo}^{-R}|f|^2 <= C exp(-(log R)^A), 1/A < kappa < delta, M_k = k. Put R_k = exp((3k)^{1/A}) and E_k = E^0 cap [-R_k,0). For large k int_{R_- \ E_k}|f|^2 <= (1/2)e^{-2k} + C e^{-3k} <= e^{-2k}, |E_k| <= A k^{1/p}, and E_k meets at most 2+log_2 R_k <= C k^{1/A} <= k^kappa intervals [-2^{i+1},-2^i). This is (i). QED

## B. Theorem 1 implies Corollary 3 (complete)

By the symmetry g = conj(f^) (alpha_g = beta_f, beta_g = alpha_f) it is enough to treat the case int_{-oo}^{-R}|f|^2 <= C_f exp(-R^kappa) for R >= R_f. Let ||f|| = 1 (scaling changes the liminf by a positive factor only). Suppose that the liminf is 0 for a constant C. Then there are a_k, b_k -> oo with e^{C P_k log^3 P_k}(alpha_f(a_k)+beta_f(b_k)) -> 0, P_k = a_k b_k. Put M_k = (C/2) P_k log^3 P_k. For large k alpha_f(a_k)+beta_f(b_k) < (1/2) e^{-2M_k}, so there are E, Sigma in R_- with |E| <= a_k, |Sigma| <= b_k, int_{R_- \ E}|f|^2 <= (1/2)e^{-2M_k}, int_{R_- \ Sigma}|f^|^2 <= e^{-2M_k}. Let R_k = (3M_k)^{1/kappa}, E' = E cap [-R_k,0). Then int_{R_- \ E'}|f|^2 <= (1/2)e^{-2M_k}+C_f e^{-3M_k} <= e^{-2M_k} for large k, and (a_k >= 1)
 J_{E'}(a_k,oo) <= 3+log_2^+ R_k <= C'_kappa log(2+M_k) =: J, C'_kappa depends on kappa only.
For large k: M_k <= P_k^2/2, hence log(2+M_k) <= 2 log P_k, and
 J log(2+M_k) = o(M_k), J a_k b_k log^2(2+M_k) <= 8 C'_kappa P_k log^3 P_k = (16 C'_kappa/C) M_k <= c_0 M_k if C >= 16 C'_kappa/c_0.
So Theorem 1 (T1) applies for large k. Here b_k -> oo and M_k/b_k = (C/2) a_k log^3 P_k -> oo, so Step 4 of part A gives f^ = 0, a contradiction to f != 0. So the liminf is positive for C = 16 C'_kappa/c_0. QED

Remark. If Theorem 1 is known only under J^m ab log^r(2+M) <= c_0 M (and J log(2+M) <= c_0 M), the same proofs give Theorem 2 for kappa < delta/m and Corollary 3 with log^{m+r}(ab).

- 10:39 PM PT (level 1, no answer to the request used): complete proof found for **Theorem 1 with J^2 (1+log J)^3 ab <= c_0 M in place of J ab log^2(2+M) <= c_0 M** (and J log(2+M) <= c_0 M as stated). It is written in part C. It implies Corollary 3 completely, and Theorem 2 for kappa < delta/2.

---

## C. Theorem 1' (complete proof): Theorem 1 with the hypotheses
 (H1) J log(2+M) <= c_0 M, (H2) J^2 (1+log J)^3 ab <= c_0 M
instead of J log(2+M) <= c_0 M, J ab log^2(2+M) <= c_0 M. Everything else (T1), (T2), w, (1.3) as stated.

**C.0 Normalization and order of constants.** By the dilation f(x) -> lambda^{1/2} f(lambda x) (J_E, (T1), (T2), (1.1), (1.3) are invariant, w(x) becomes w(bx)) let b = 1. Order: eps = 10^{-8}; c_4 = 2 eps^3; H = 2560/c_4, H_2 = 3H; then C (absolute constants, they may depend on eps, c_4, C_A); K_0; C_0 = 3840; at the end c_0 is chosen small. J >= 1 and (H1) give M >= M_0, where M_0 is as large as we like if c_0 is small. ||.|| is the L^2 norm. P_{<=h}, P_{>h} are the projections to frequencies <= h, > h.
Slightly more general data (needed for (T2)): |Sigma| <= 2 and
 ||f 1_{R_- \ E}|| <= Y e^{-M}, ||f^ 1_{R_- \ Sigma}|| <= Y e^{-M}, 1 <= Y <= C log^2(2+M). (1)

**Lemma 1 (a cut-off).** Let n = ceil(log_2(20M)), l_i = 2^{-i}/(16(n-i+1)^2) (0<=i<=n), q^(xi) = prod_{i=0}^n (sin(pi l_i xi)/(pi l_i xi))^{2^i}, Q(u) = prod_i min(1, 1/(pi l_i |u|))^{2^i}. Then q is an even probability density with support in [-1/16,1/16], Q is even and non-increasing in |u|, Q = 1 for |u| <= 1, and
 (a) |q^(xi+i eta)| <= e^{|eta|} Q(xi);
 (b) Q(u) <= e^{-y} if 1 <= y <= 2^n, |u| >= r(y) := 32 y (n+1-log_2 y)^2;
 (c) int_R Q^{1/2} <= C_Q := C log^2(2+M), and int_{|u|>=1280M} Q^{1/2} <= e^{-15M}.
*Proof.* sin(pi l xi)/(pi l xi) is the transform of the uniform density on [-l/2,l/2], and (1/2) sum 2^i l_i = (1/32) sum_{m<=n+1} m^{-2} < 1/16. |sin(pi z)/(pi z)| <= e^{pi|Im z|} min(1,1/(pi|Re z|)) and pi sum 2^i l_i < 1 give (a). (b): let i = ceil(log_2 y), so y <= 2^i <= 2y, i <= n, and l_i|u| >= |u|/(32 y (n-i+1)^2) >= 1; so the i-th factor is <= pi^{-2^i} <= e^{-y}. (c): for i = n: 1/l_n = 16*2^n; 32*2^n <= 1280M, and for |u| >= 32*2^n, Q^{1/2} <= (pi l_n|u|)^{-2^{n-1}} with pi l_n |u| >= 2pi, 2^{n-1} >= 10M; integration gives <= C(2pi)^{-10M} <= e^{-15M}. For the first integral use Q <= e^{-2^j} for |u| >= R_j := max_{j'<=j} r(2^{j'}) <= 32*2^j (n+1)^2, so int Q^{1/2} <= 2R_0 + 2 sum_{j<n} R_{j+1} e^{-2^{j-1}} + e^{-15M} <= C(n+1)^2. QED

**Lemma 2 (partition).** T_0 = c_4 M, T_k = 2^k T_0, q_T(x) = q(x/T)/T, Psi_T = 1_{(-oo,-T]} * q_T, theta_k = Psi_{T_k} - Psi_{2T_k}. Then Psi_T = 1 on (-oo,-17T/16], = 0 on [-15T/16,oo), 0 <= theta_k <= 1, supp theta_k in [-17T_k/8, -15T_k/16], sum_{j>=k} theta_j = Psi_{T_k}, and for s = A/T_k, A >= 0,
 theta_k^(xi+is) := int theta_k(x) e^{2 pi s x - 2 pi i x xi} dx satisfies |theta_k^(xi+is)| <= 1.2 T_k e^A Q(T_k xi).
*Proof.* Psi_{2T_k} lives on x <= -15T_k/8, where Psi_{T_k} = 1. For |T_k xi| <= 1: the integral is <= int theta_k <= 1.2 T_k and Q = 1. Otherwise 2 pi i(xi+is) theta_k^(xi+is) = -e^{2 pi i T_k(xi+is)} q^(T_k(xi+is)) + e^{4 pi i T_k(xi+is)} q^(2T_k(xi+is)), the right side is at most e^A Q(T_k xi) + e^{2A-4 pi A} Q(2T_k xi) <= 2 e^A Q(T_k xi) in modulus; divide by 2 pi|xi| >= 2 pi/T_k. QED

**Lemma 3 (a multiplier with short kernel).** There is m : R -> C with |m| <= 2, |1-m(xi)| <= e^{-14M} for xi <= H, |m(xi)| <= e^{-14M} for xi >= 3H = H_2, such that the operator m(D), (m(D)u)^ = m u^, has the property: if u = 0 a.e. on B + [-T_0/8,T_0/8], then m(D)u = 0 a.e. on B (B a closed interval or half line).
*Proof.* Let tr = 16*1_{[-1/16,1/16]} * 1_{[-1/32,1/32]} (= 1 on [-1/32,1/32], support in [-3/32,3/32], int tr = 1/8, |tr^(v)| = |sin(pi v/8)/(pi v/8) * sin(pi v/16)/(pi v/16)|/8, so int|tr^| <= 2), and k(x) = (tr * 2q(2.))(x): supp k in [-1/8,1/8], k(0) = 1, k^(v) = tr^(v) q^(v/2). Put mu(xi) = T_0 k^(T_0 xi) and m(xi) = int_{-oo}^{2H} mu(xi-zeta) dzeta. Since int mu = k(0) = 1, int|mu| <= 2 and int_{|u|>=H}|mu| <= int_{|v|>=T_0H} Q(v/2)dv <= 2e^{-15M} (T_0H = 2560M, Lemma 1(c)), the bounds follow. The inverse transform of m is the product of the distribution (1_{(-oo,2H]})^v and the function k(x/T_0), which is C^2 with support in [-T_0/8,T_0/8]; test with functions supported in B. QED

**Notation.** g = m(D)f. So ||g|| <= 2, ||g^ 1_{(H_2,oo)}|| <= e^{-14M}, ||g^ 1_{R_- \ Sigma}|| <= 2Ye^{-M}. Sigma_1 := Sigma u [0,H_2], |Sigma_1| <= 2+H_2.

**Lemma 4 (elimination of the frequencies where Sigma is thin).** Let k >= 1, T = T_k, 1 <= K <= M, A = M/K, s = A/T, omega(xi) = (1/pi) int_{Sigma_1} s/((xi-zeta)^2+s^2) dzeta, and
 U_k = {xi : there is xi' with M omega(xi') + (1/2) log Q(T(xi-xi')) > A}.
(i) |U_k| <= C K (log_2(20K))^3. (ii) If Ye^{-M} <= X <= 1/3 and ||g 1_{(-oo,-2.2T]}|| <= 3X, then ||(g theta_k)^ 1_{R \ U_k}|| <= 15 C_Q X e^{16A}.
*Proof.* (ii) V(zeta) = int_{-2.2T}^oo g(x) e^{-2 pi i x zeta}dx, Im zeta <= 0. Then V_0(zeta) = V(zeta)e^{-4.4 pi i T zeta} is in H^2 of the lower half plane, ||V||_{L^2(R)} <= 2, and V = g^ - (g1_{(-oo,-2.2T]})^ gives ||V 1_{R\Sigma_1}|| <= 2Ye^{-M}+e^{-14M}+3X <= 6X =: rho'. Let Theta be the outer function in the lower half plane with |Theta| = rho'/2 (<= 1) on Sigma_1 and 1 on R\Sigma_1: |Theta(xi-is)| = e^{-L omega(xi)}, L = log(2/rho') <= M. ||V_0 Theta||_{L^2(R)} <= rho' + 2 rho'/2 = 2 rho', so v_0(xi) := |V(xi-is)| e^{-L omega(xi)} has norm <= 2 rho' e^{4.4 pi A}. As supp theta_k is in x > -2.2T, g theta_k = [g 1_{x>-2.2T} e^{-2 pi s x}][e^{2 pi s x} theta_k], that is (g theta_k)^ = V(.-is) * theta_k^(.+is). For xi outside U_k we have e^{M omega(xi')} Q^{1/2}(T(xi-xi')) <= e^A for all xi', so by Lemma 2
 |(g theta_k)^(xi)| <= int v_0(xi') e^{M omega(xi')} 1.2 T e^A Q(T(xi-xi')) dxi' <= 1.2 e^{2A} int v_0(xi') T Q^{1/2}(T(xi-xi')) dxi',
and Young's inequality gives the bound 1.2 e^{2A} C_Q * 12 X e^{4.4 pi A} <= 15 C_Q X e^{16A}.
(i) Let xi in U_k with xi', and let i >= 0 be such that 2^i A < M omega(xi') <= 2^{i+1}A; i <= log_2 K. Then log(1/Q(T(xi-xi'))) < 2^{i+2}A =: y_i, 1 <= y_i <= 4M <= 2^n, so T|xi-xi'| < r(y_i) by Lemma 1(b). Let W_i = {M omega > 2^i A}. The Poisson kernel satisfies P_s(u+d) >= P_s(u)/3 for |d| <= s, so W_i+(-s,s) is in {M omega >= 2^i A/3}, a set of measure <= 3K|Sigma_1|2^{-i} (int omega = |Sigma_1|, M/A = K). It is a union of intervals of length >= 2s; enlarging each by r(y_i)/T on both sides we get a set of measure <= 3K|Sigma_1|2^{-i}(1+r(y_i)/A) which contains the part of U_k belonging to i. Here r(y_i)/A = 128*2^i (n+1-log_2 y_i)^2 and n+1-log_2 y_i <= log_2(80M)-i-2-log_2(M/K) = log_2(20K)-i. Summation over 0 <= i <= log_2 K gives (i). QED

**Lemma 5 (random periodization and the quoted theorem (A)).** Let F in L^2(R), ||F|| <= 1, E' measurable, |E'| <= alpha, alpha > 0, ||F 1_{R\E'}|| <= rho, 0 < rho <= 1, S in (-oo,xi_*), |S| < oo, F^ = 0 a.e. outside S u [xi_*,oo). Let 0 < beta <= 1/(2C_A) and n_0 = 16 alpha|S|/beta. Then
 ||F^ 1_S|| <= 2 (n_0+1)^{1/2} e^{C_A(n_0+1)} rho^{1-C_A beta}.
*Proof.* Let v_0 = beta/(2 alpha), v in [v_0,2v_0]. For a.e. t in [0,v) let g_{v,t} in L^2(T) (T = R/Z, z = e^{2 pi i x}) have the Fourier coefficients v^{1/2}F^(kv+t), k in Z. For nice F, g_{v,t}(x) = v^{-1/2} sum_l F((x+l)/v) e^{-2 pi i(x+l)t/v}, and Parseval in t gives int_0^v |g_{v,t}(x)|^2 dt = sum_l |F((x+l)/v)|^2 for a.e. x; both sides are continuous in F in L^2, so this holds for all F. Let E'_v = {x in [0,1) : (x+l)/v in E' for some l}; |E'_v| <= v|E'| <= beta. Put G = G(v,t) = ||g_{v,t}||^2, R = R(v,t) = int_{T\E'_v}|g_{v,t}|^2. Then int_0^v G dt = v||F||^2 <= v, int_0^v R dt <= v rho^2.
For xi in S let n_xi(v) = #{k >= 1 : xi-kv in S}. Its mean over v in [v_0,2v_0] is
 (1/v_0) int_S sum_{k>=1, kv_0 <= xi-zeta <= 2kv_0} (1/k) dzeta <= 2|S|/v_0 = 4 alpha|S|/beta
(for u >= 1 the sum of 1/k over u/2 <= k <= u is <= 2). So n_xi(v) <= n_0 with probability >= 3/4.
Fix v and (for a.e. t) list the finite set {k : kv+t in S} as k_1 < k_2 < ... . Let j <= n_0+1. The function h = G^{-1/2} z^{-k_1} g_{v,t} is in H^2(D) (all frequencies kv+t in S u [xi_*,oo) have k >= k_1), ||h|| = 1, and among the coefficients h^(k), 0 <= k < N := k_j-k_1, at most j-1 are nonzero. By (A) with F-set T\E'_v (measure >= 1-beta) and rho^2 replaced by R/G <= 1 (if R = 0: by arbitrarily small numbers)
 v|F^(k_jv+t)|^2 <= e^{2C_A j} R^{1-C_A beta} G^{C_A beta}.
The point xi = k_jv+t has n_xi(v) = j-1. Sum over j <= n_0+1, integrate over t in [0,v), use Hoelder:
 int_S 1[n_xi(v) <= n_0] v|F^(xi)|^2 dxi <= (n_0+1) e^{2C_A(n_0+1)} v rho^{2(1-C_A beta)}.
Divide by v and average over v: (3/4)||F^1_S||^2 <= (n_0+1)e^{2C_A(n_0+1)} rho^{2(1-C_A beta)}. QED

**Lemma 6 (one bad scale).** Let k >= 1, a_k := |E cap supp theta_k| > 0. Let 1 <= K <= M, let S_K >= 1 be a number with |U_k|+H_2 <= S_K (Lemma 4(i): S_K = C K (log_2(20K))^3), and assume S_K a <= M/(4C_A^2). If Ye^{-M} <= X and ||P_{<=H_2}(f Psi_{2T_k})|| <= X, then
 B_k := ||P_{<=H_2}(f theta_k)|| <= C_Q X exp( C(1 + M/K + (S_K a_k M)^{1/2}) ).
*Proof.* We may assume 17 C_Q X e^{16A} <= 1 (A = M/K), because B_k <= 1. For x <= -2.2T_k the interval x+[-T_0/8,T_0/8] is in (-oo,-2.1375T_k], where Psi_{2T_k} = 1. By Lemma 3, g = m(D)(f Psi_{2T_k}) on (-oo,-2.2T_k], so ||g1_{(-oo,-2.2T_k]}|| <= 2X+e^{-14M} <= 3X, and Lemma 4(ii) applies.
Let F_k = f theta_k = g theta_k + (f-g) theta_k. Since (f-g)^ = (1-m)f^, |1-m| <= e^{-14M} on (-oo,H], |1-m| <= 3, and theta_k^ has L^1 norm <= 1.2C_Q and int_{|u|>=H}|theta_k^| <= 1.2 e^{-15M} (T_kH >= 1280M), the part of ((f-g)theta_k)^ on (-oo,0) has norm <= e^{-13M}. So with S = (U_k cap (-oo,0)) u [0,H_2)
 ||F_k^ 1_{(-oo,0)\U_k}|| <= 15C_QXe^{16A}+e^{-13M} <= 16 C_Q X e^{16A}.
Let F^ = F_k^ 1_{S u [H_2,oo)}. Then ||F|| <= 1, |S| <= S_K, and off E' = E cap supp theta_k: ||F_k|| <= Ye^{-M}, hence ||F1_{R\E'}|| <= 17C_QXe^{16A} =: rho. Apply Lemma 5 with alpha = a_k, xi_* = H_2, beta = (S_K a_k/M)^{1/2} <= 1/(2C_A). The proof gives the same with |S| replaced by the larger number S_K: n_0 = 16 (S_K a_k M)^{1/2}. As rho >= e^{-M}, rho^{-C_A beta} <= e^{C_A (S_K a_k M)^{1/2}}. So ||F_k^1_S|| <= 2(n_0+1)^{1/2}e^{C_A(n_0+1)} e^{C_A(S_K a_k M)^{1/2}} 17 C_Q X e^{16A}, and B_k <= ||F_k^1_S|| + 16C_QXe^{16A}. QED

**Proposition 7 (all scales).** Assume (1), J >= J_E(a,oo), b = 1, (H1), (H2). Then ||P_{<=H_2}(f Psi_{T_1})|| <= e^{-3M/4}.
*Proof.* Let KK = {k >= 1 : a_k > 0}. By (H2) a <= c_0M < T_0, so E cap [-a,0) does not meet supp theta_k (k >= 1); an interval [-2^{i+1}a,-2^i a) meets supp theta_k for at most 3 values of k (2^k lies in an interval of ratio 4.6). So #KK <= 3J. A point lies in supp theta_k for at most 2 values of k, so sum_k a_k <= 2a.
Let k_1 > k_2 > ... > k_P be the elements of KK, X^{(0)} = Ye^{-M}, X^{(p)} = X^{(p-1)}+B_{k_p}. For k = k_p: Psi_{2T_k} = sum_{j>k} theta_j = theta' + sum_{p'<p} theta_{k_{p'}}, where theta' in [0,1] is the sum over j > k, j not in KK; f theta' lives on R_- \ E up to a null set, so ||f theta'|| <= Ye^{-M}. Hence ||P_{<=H_2}(f Psi_{2T_k})|| <= X^{(p-1)}, and Lemma 6 gives (C_Q <= C log^2(2+M))
 X^{(p)} <= X^{(p-1)} exp( C'[ loglog(10+M) + M/K + (S_K a_{k_p} M)^{1/2} ] ).
Take K = K_0 J with K_0 >= 48C' (K <= M by (H1)). Then S_K <= C'' J(1+log J)^3 (C'' depends on K_0), and by Cauchy-Schwarz and P <= 3J
 log(X^{(P)}/X^{(0)}) <= C'[ 3J loglog(10+M) + 3M/K_0 + (3J * C''J(1+log J)^3 * 2a * M)^{1/2} ] <= M/16+M/16+M/16
if c_0 is small, by (H1), (H2). The assumption S_K a <= M/(4C_A^2) of Lemma 6 also follows from (H2). Finally ||P_{<=H_2}(f Psi_{T_1})|| <= X^{(P)} <= e^{-3M/4} (same decomposition with all j >= 1). QED

**Step 8 (end of the proof under (T1)).** Put eta = eps^3, w = 1_{[-2 eta M, 2 eta M]} * q_{16 eta M}. So 0<=w<=1, w = 1 on |x| <= eps^3 M, w = 0 for |x| >= 3 eps^3 M, and w depends only on M (and b). Let phi = f(1-Psi_{T_1}), d = 17T_1/16 = (17/4)eps^3 M; supp phi in [-d,oo). Since supp Psi_{T_1} is in x <= -15T_1/16 = -3.75 eps^3 M, wf = w phi. Let V(zeta) = int phi(x)e^{-2 pi i x zeta}dx, Im zeta <= 0; V e^{-2 pi i d zeta} is in H^2 of the lower half plane, ||V|| <= 1. On (-oo,0]: V = f^-(f Psi_{T_1})^, so by Proposition 7 ||V1_{R_- \ Sigma}|| <= 2e^{-3M/4} =: rho.
Let s = 4/eps, R = 4/eps^2, and let Theta be outer with |Theta| = rho on Sigma u [0,oo), 1 on R_- \ Sigma. As in Lemma 4, int |V(xi-is)|^2 rho^{2 omega(xi)}dxi <= 4 rho^2 e^{4 pi d s}, omega(xi) = harmonic measure of Sigma u [0,oo) at xi-is. For |xi| <= R: omega <= 2/(pi s) + 1 - (1/pi)arctan(s/R) <= 1-0.14 eps. As 2 pi d s <= 107 eps^2 M,
 ||V(.-is)1_{|xi|<=R}|| <= 2 rho^{0.14 eps} e^{107 eps^2 M} <= 4 e^{-0.104 eps M}, ||V(.-is)|| <= e^{107 eps^2 M}.
w^(xi+is) := int w e^{2 pi s x-2 pi i x xi}dx is bounded by 4 eta M e^{116 eps^2 M}Q(16 eta M xi) (Lemma 1(a), 29 eta s = 116 eps^2), and (w phi)^ = V(.-is) * w^(.+is). For |xi| <= 1 the part |xi'| <= R of the convolution has L^2 norm <= C_Q e^{-0.1 eps M}. If |xi'| > R then |16 eta M(xi-xi')| >= 32 eps M >= r(y), y = 4000 eps^2 M (r(y) <= 32y log_2^2(0.02/eps^2) <= 2.9 eps M), so Q <= e^{-y/2}Q^{1/2} there and this part is <= C_Q e^{(107+116-2000)eps^2 M}. Hence ||(wf)^1_{(-1,1)}|| <= e^{-1000 eps^2 M} for M >= M_0. This is (1.3) with c_1 = eps^3, and w has the required properties. QED

**Step 9 ((T2)).** Let (T2) hold, b = 1, T = C_0 N M log(2+M), C_0 = 3840. W = 1_{[-T/2,T/2]} * q_T (= 1 on |x| <= 7T/16, = 0 for |x| >= 9T/16), f~ = fW, h = 1280M/T. |W^(xi)| <= T Q(T xi), so for xi in R_- outside Sigma~ := (Sigma+(-h,h)) u (-h,0): f~^(xi) is an integral of f^(zeta)W^(xi-zeta) over |xi-zeta| < h (there zeta is in R_- \ Sigma) plus the rest; so ||f~^1_{R_- \ Sigma~}|| <= C_Q e^{-M}+e^{-15M}. |Sigma~| <= 1+2hN+h <= 1+3840/(C_0 log(2+M)) <= 2. With E~ = E cap [-9T/16,0): ||f~1_{R_- \ E~}|| <= e^{-M}, J_{E~}(a,oo) <= J_E(a,T) <= J. So f~ satisfies (1) and (T1), and Step 8 gives (1.3) for f~ with the same w; wf~ = wf because W = 1 on supp w. This proves Theorem 1'. QED

## D. What follows from Theorem 1' (level 1)

1. **Corollary 3 is proved completely.** In part B, J = C'_kappa log(2+M_k), so J^2(1+log J)^3 a_k b_k <= C_kappa log^2(2+M_k) (loglog(10+M_k))^3 P_k <= C_kappa log^3(2+M_k) P_k for large k, which is <= c_0M_k = c_0(C/2)P_k log^3 P_k if C = C(kappa) is large. So Theorem 1' can be used in part B in place of Theorem 1. (It even gives log^2(ab)(loglog(ab))^3 in place of log^3(ab).)
2. **Theorem 2 is proved for kappa < delta/2** (part A with J = 1+M_k^kappa or C M_k^kappa: J^2(1+log J)^3 a_kb_k = O(M_k^{1-delta+2kappa} log^3 M_k) = o(M_k)), and its last sentence for A > 2/delta. Not yet: delta/2 <= kappa < delta.
3. **Theorem 1 as stated is proved if J(1+log J)^3 <= log^2(2+M)**, because then (H2) follows from J ab log^2(2+M) <= c_0M. Not yet: larger J.

Self-check of part C done once line by line (10:48 PM PT); the points that decide the validity: (a) in Lemma 4 only x > -2.2T_k is used, Sigma is not enlarged and the elimination uses the set Sigma itself, for all scales, so there is no accumulation in the measure of the exceptional frequencies; (b) scales with E cap supp theta_k = empty cost nothing (they enter only through theta' in Proposition 7), so only at most 3J scales count; (c) sum a_k <= 2a and Cauchy-Schwarz.

Where a power of J is lost: every bad scale costs h + C(a_k (M/h) b M)^{1/2} in the exponent (h = M/K = level below which frequencies count as thin); the best h gives C a_k^{1/3}b^{1/3}M^{2/3}, and the sum over 3J scales gives J^2 ab. To get J ab one must avoid that the term h is paid at every scale.

## E. Open part and the exact point where the proof stops (level 1)

Open: Theorem 1 as stated for J(1+log J)^3 > log^2(2+M); hence Theorem 2 for delta/2 <= kappa < delta (last sentence: 1/delta < A <= 2/delta). No counterexample was found; I have no reason to doubt the statement.

What would be enough: in Lemma 6, a bound B_k <= X exp(C[log(2+M) + (a_k b log^2(2+M) M)^{1/2}]). With it Proposition 7 gives exactly J ab log^2(2+M) <= c_0M and J log(2+M) <= c_0M (Cauchy-Schwarz over the at most 3J bad scales, sum a_k <= 2a). In Lemma 6 as proved the bound is X exp(C[M/K + (a_k b K(1+log K)^3 M)^{1/2}]) for every K, that is, the exceptional frequency set has measure about K b and the frequencies with density of Sigma below 1/K cost M/K.

What I tried for this:
1. Replace the accuracy e^{-M} of the cut-off by M^{-C} and absorb the error. Fails, because the quoted theorem multiplies this error by e^{C(n+1)}, n >> log M. Also the term M/K is not an artefact of the cut-off: for a thin set Sigma of local density 1/K there is g with g^ supported in Sigma, ||g|| ~ 1, g = O(rho) on x < -T, and g of size rho^{1-1/K} near |x| < T (take g^ = V 1_Sigma, V outer in the lower half plane, |V| = 1 on Sigma, rho off Sigma).
2. Keep the size of (g theta_k)^ as a function of the frequency instead of one number X, moving up in the half plane from height A/T_{k+1} to A/T_k, so that the density of Sigma is not paid again at every scale. Then the loss at a bad scale is only the (A)-loss, but the localization to one scale widens every peak of height y to width y/T_k, and I could not control this widening over J scales without paying again.

Version: Tue Dec 29 10:53:52 PM PST 2026
