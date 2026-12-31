Curated by Paata Ivanisvili

**Proof text without the hypothesis (H) (integrator, 30 December 2026).** This is the report of the blind reader, `blind_reconstruction_near_pairs.md` (md5 a6d70366f304dadc5d9f93fd36ff2232), with the fixes E1 to E7 of its own hostile audit (`audit_hostile_without_H.md`), marked [FIX NH-E...]. The audited parts are the Sections 1.1, 1.2, 2.0, 2.1, 2.2, 2.4, 2.5, 2.6, 3.1, 3.2, 3.3; all of them are VALID, Section 3.3 (Theorem 2) with the fixes E2 and E6 of one line each, and none of them uses the hypothesis (H) of SMALL_PARTS_v2.md and NEAR_PAIRS_v2.md. The other sections are the blind proofs of statements that have a hostile audit in `audit_hostile_near_pairs.md`. Quoted: Theorem J++ is NEAR_MIRRORS_v2.md in `../../abn-exponent-5/G_far_unions/`, Theorem P is in `../../abn-exponent-4/P_point_reflection/`; `n131_near_pairs_blind_code/` is `code_blind/`. "Unconditional" means: without (H). See `../AUDIT.md`.

# N131: small parts, decoupling, near pairs, extremal pairs: blind reconstruction

Reader: blind reconstructor, own machine. Started Wed Dec 30, 2026, 8:46 PM PST. Input: `blind_inputs/N131_small_parts_near_pairs_blind_L1.md`, md5 6dfb2eb09beaed8eebb460fc956db9e3; Theorem J++ as in `blind_inputs/N131_jstar_thickening_blind_L1.md` (s_0 = 0).
**STATE: finished Wed Dec 30, 2026, 09:46 PM PST. All claims proved at level 1.**
Not opened: targets/abn-exponent-4, targets/abn-exponent-5, n131_v6_audit_version, audit reports, logs. Read in the repository (published): the sheet N131; targets/abn-exponent-2: blind_statements_M2, section_M2; targets/abn-exponent-3: blind_statements_A, constructor_A (Sections 0-2, 6-8). *Earlier knowledge:* on 30 December I audited Theorems 11, 12, 14, 15, 16 of constructor B of this problem and wrote the blind reconstruction of U17, U18; I had not seen the statements below before.

| claim | verdict | level |
|---|---|---|
| Decoupling: Lemma 0, Theorem 1, Corollary 2 | **PROVED** | 1 |
| Small parts: Lemmas 1, 2, 3 | **PROVED** | 1 |
| Small parts: Lemma 5 | **PROVED** (interval arithmetic; .6984 and 1.9305) | 1 |
| Small parts: Theorem | **PROVED**, with .005 instead of .001, r = 1/1000 for all X, without the hypothesis on fewer components | 1 |
| Near pairs: Theorem 1 | **PROVED**, with .007 instead of .001, without (H) | 1 |
| Near pairs: Theorem 2 | **PROVED**, without (H) (see the warning in 3.3) | 1 |
| Near pairs: Theorem 3 (existence, (a), (b), (c)) | **PROVED** | 1 |
| Extremal pairs: Propositions 1, 2, Corollary 3 | **PROVED** | 1 |

## 1. Decoupling

### 1.1. Lemma 0: PROVED

*One step.* Let c, g > 0, D > 0, l = 2c/(pi g) <= D, J = (D-l,D), q the centre of J. Let u_J be the Martin function of C\(R\J) and w_J the bounded harmonic function in C\(R\J) with the boundary values 0 on (-oo,D-l], 1 on [D,oo); on J: u_J(x) = (l^2/4-(x-q)^2)^{1/2}, w_J(x) = 1/2+(1/pi)arcsin(2(x-q)/l). Put h = g u_J-c w_J.
(1.1) *h is continuous and subharmonic in C, h = g|Im z|-E[phi](z), where phi := -h on R (E = Poisson extension to both half planes), phi = 0 on (-oo,D-l], phi = c on [D,oo), 0 <= phi <= c.*
Proof. On J put x-q = (l/2)sin s: phi = c(1/2+s/pi)-(gl/2)cos s = (c/pi)(pi/2+s-cos s), which is 0 at s = -pi/2 and increases to c. h is harmonic off R\J. At a point x of R\J, not an end point, h is subharmonic if the derivative of h in the direction Im z at x+i0 is >= 0. For x > D: d u_J > 0, d w_J <= 0. For x < D-l the derivative is [g(q-x)-c/pi]/((D-l-x)(D-x))^{1/2} >= 0, because q-x >= l/2 = c/(pi g). End points are removable for continuous functions. The formula with E holds because both sides have the same values on R and h-g|Im z| is bounded. QED
The mirror images give the same for steps on the left.

*General m.* Let M(y) = m_0^+(y), M(-y) = m_0^-(y) (y > 0): M >= m, M is monotone on each side, bounded, 0 near 0, and M_[m](0) = (2/pi) int M(y)y^{-2}dy < g. Choose g' < g and step functions >= M on both sides, sum_i c_i 1_{y >= D_i} on the right, sum_j c'_j 1_{-y >= D'_j} on the left (finitely many steps, c_i, c'_j > 0), such that (2/pi)(sum c_i/D_i+sum c'_j/D'_j) < g'. [Possible, since int_D^oo y^{-2}dy = 1/D and M can be approximated from above in L^1(y^{-2}dy).] Choose g_i > 2c_i/(pi D_i), g'_j > 2c'_j/(pi D'_j) with the sum g', and let H be the sum of the functions h of these steps with the constants g_i, g'_j. Then H is subharmonic, H = g'|Im z|-E[Phi], Phi >= M >= m on R, Phi bounded and uniformly continuous, H(0) = 0 (all intervals (D_i-l_i,D_i) avoid 0). So H is uniformly continuous in C; let om be its modulus of continuity.

*The kernels.* Let 0 < r <= 1, chi a smooth function, 1 for |z| <= r/2, 0 for |z| >= r. By Hörmander's theorem [An Introduction to Complex Analysis in Several Variables, Theorem 4.4.2] with the subharmonic weight 2 pi tH+2log|z| there is v with dbar v = dbar chi and
 int |v|^2 e^{-2 pi tH}|z|^{-2}(1+|z|^2)^{-2}dA <= int |dbar chi|^2e^{-2 pi tH}|z|^{-2}dA <= C_r e^{2 pi t om(r)}.
v is holomorphic near 0, so v(0) = 0. Psi_t = chi-v is entire, Psi_t(0) = 1, and by the mean value property in discs of radius r: |Psi_t(z)| <= C_r(1+|z|)^3e^{pi t(H(z)+2om(r))}, C_r independent of t. Put psi_t(z) = Psi_t(z)(sin(pi k z)/(pi k z))^6, 6k <= g-g'. For real y |psi_t(y)| <= C(1+|y|)^{-3}e^{pi t(2om(r)-m(y))}; choose r with 2om(r) <= delta. As H <= g'|Im z|, psi_t is in L^2 on R and of exponential type <= pi(tg'+6k) <= pi tg (t >= 1). By Paley and Wiener psi_t^ lives on [-tg/2,tg/2]. QED

### 1.2. Theorem 1: PROVED

*Uniform kernels.* For x_0 in Q and k > 0 let m^k(y) = sup{m(x_0+y+s) : |s| <= k}. Q and S_1 are compact and disjoint, so m^k = 0 near 0 for small k; the monotone majorants of m^k are at most those of m(x_0+.) shifted by k, so M_[m^k](0) -> M_[m](x_0) < 2eps for k -> 0. So for a suitable k = k(x_0) Lemma 0 gives kernels psi_t for m^k with g = 2eps. For |x-x_0| <= k, y in R: |psi_t(y-x)| <= C(1+|y-x|)^{-2}exp(pi t(delta-m(y))), because y = x_0+(y-x)+(x-x_0). Finitely many x_0 cover Q; so C does not depend on x in Q.
*Proof.* Let F be in PW_{tT}, x in Q, G(y) = F(y)psi_t(y-x). Then G is in PW_{tT_eps} [tT+[-t eps,t eps] = tT_eps], G(x) = F(x). By hypothesis |F(x)|^2 <= Ce^{2 pi t(B(x)+delta)} int_{R\S_0}|G|^2. Off S |G| <= Ce^{pi t delta}|F|. For y in S_1, y in S_{1,j}, c_j <= m(y), so |F(y)|^2 <= Ce^{2 pi t(m(y)+delta)} int_{R\S}|F|^2 and |G(y)|^2 <= Ce^{4 pi t delta} int_{R\S}|F|^2. S_1 has finite measure. [FIX NH-E5: here, in Lemma C and in 2.6 cuts may produce isolated points; they are removed (null sets, no exponent changes).] So |F(x)|^2 <= Ce^{2 pi t(B(x)+4 delta)} int_{R\S}|F|^2, C independent of x in Q. QED
[All A_y(S,T) are finite, by Nazarov's inequality; c_j >= 0 may be assumed.]

### 1.3. Corollary 2: PROVED

(1.2) *For J = [-1/2,1/2] and every finite union T: A_x(J,T) <= |T|(1/4-x^2)^{1/2} and A_x(J,T) <= max u_T, uniformly in x in J.* The first bound is published (targets/abn-exponent-3, Proposition 6, with S = J, |Sigma| = |T|). The second one: let F be in PW_{tT}, E^2 = int_{R\J}|F|^2, G = F1_J. G^ is entire, |G^(z)| <= Ce^{pi|Im z|}, and int_{R\tT}|G^|^2 <= E^2, since F^ = 0 there. N(z) = (int_0^1|G^(z+s)|^2ds)^{1/2} is the norm of a holomorphic function with values in L^2(0,1), so log N is subharmonic; N <= E at the real points off tT+[-1,0]. By Phragmen-Lindelöf log N <= log E+pi u_{tT+[-1,0]}, and u_{tT+[-1,0]}(z) = t u_{T+[-1/t,0]}(z/t) <= t(max u_T+o(1)). So ||G||^2 <= Ce^{2 pi t(max u_T+eps)}E^2, ||F||^2 = ||G||^2+E^2 and |F(x)|^2 <= t|T| ||F||^2.
(By scaling A(J,T) <= |J| max u_T for every interval J.)
*Proof of the corollary.* Theorem 1 with S_0 = J, the two parts of S_1 with c_R, c_L, Q = {x}: on the right m_x^+(y) = c_R at most for y >= 1/2+X-x and 0 before, on the left m_x^-(y) <= c_L for y >= 1/2+X+x. So M_[m](x) <= (2/pi)[c_R/(1/2+X-x)+c_L/(1/2+X+x)] < 2eps, and (1.2) for T_eps gives both claims. QED (Uniformly for x in compact sets on which the condition holds.)

## 2. Small parts

### 2.0. Tools

X_t = Cauchy process with the generator La (Lambda), tau_S = exit time from int S; u_S(x) = E_x tau_S on R. C = absolute constants.
(T1) For V in S: u_S(x) = u_V(x)+E_x u_S(X at tau_V). Published (abn-exponent-3, Section 8): u_S <= |S|/2.
(T2) u_S(z) = |Im z|+Poisson integral of u_S|R; u_S is subharmonic in C. For xi not in S put X_S(xi) = 1+(1/pi) int_S u_S(y)(xi-y)^{-2}dy; then u_S(xi+i h) <= |h| X_S(xi). If S in S', then u_S <= u_S', X_S <= X_S'.
(T3) *Cut-off.* M closed, 0 <= s' < s'', V in {dist(.,M) > s'}, y in V, dist(y,M) >= s'': P_y(dist(X at tau_V, M) <= s') <= C(s''-s')^{-1}u_V(y). [Take a smooth theta, 0 <= theta <= 1, theta = 1 on {dist <= s'}, = 0 on {dist >= s''}, |theta^(k)| <= C(s''-s')^{-k}, k <= 2. Then |La theta| <= C/(s''-s'), and E_y theta(X at tau_V) = theta(y)+E_y int_0^{tau_V}La theta(X_t)dt.]
(T4) *Removal.* If R is a finite union in S and A_y(S,T) <= beta uniformly on R, beta >= 0, then A(S,T) <= A(S\R,T)+beta. [F in PW_{tT}, int_{R\S}|F|^2 = 1: int_R|F|^2 <= Ce^{2 pi t(beta+eps)}, so ||F||^2 <= C e^{2 pi t(beta+eps)}/delta(S\R,tT).] If A_y(S,T) <= beta uniformly on S, then A(S,T) <= beta. Conversely A_y(S,T) <= A(S,T) uniformly on S.
(T5) Nazarov: A(S,T) <= C_0|S||T|. (T6) A_x(S,T) <= |hull T|u_S(x) uniformly on S (listed input). (T7) If S is an interval, A_x(S,T) <= |T|u_S(x) uniformly on S (published, abn-exponent-3, Proposition 6).
(T8) *Let S = K u N, K = [-1/2,1/2] a component, N in {0 < dist(.,K) <= 1/4}. Then A(S,T) <= |T| max{u_S(x) : |x| <= 1/4} for every finite union T.* Proof: Theorem J++ (F empty, l = 0) with A = A' = 1/4, scaled to |T| = 1; 0 <= x_1 <= 1/4 is allowed. x_1 = 0 gives the bound |T|u_S(0) for x in N and for x in K, |x| >= 1/4; x_1 = x gives |T|u_S(x) for 0 <= x <= 1/4; for x < 0 reflect both sets. *Uniformity:* let S^k = S+[-k,k], k small. If |x-x'| <= k, then F(.+x-x') has on R\S^k at most the L^2 norm of F on R\S; so |F(x)|^2 is bounded by the constant of (S^k,T) at x'. Finitely many x' are enough; the statement holds for S^k (after a dilation by (1+2k)^{-1}), and u_{S^k} -> u_S uniformly. Use (T4). QED
[FIX NH-E3:] *Second source for (T8).* Corollary W1 of weighted_reflection.md (`../../abn-exponent-4/R_reflection/`): e_L, e_R <= 1/4, l = 1 satisfy (W1) 3/8 <= 1/2 and (W2) 3/4 <= 1+2g; so A(S_1,T) <= |T|m(S_1) for every finite union T. This is enough for Step 3 of 2.5, because for all x in S_1 (S_1 as in 2.5) with |x| >= 1/3 Lemma S gives u_{S_1}(x) <= ((1/6+eta_0)(5/6+eta_0))^{1/2} < .4, so the maximum is attained in |x| <= 1/3, where Lemma 3 holds. A direct proof of (T8) from Theorem P is in 3.3 of the audit. In all three proofs only the one pair (S,T) occurs; no hypothesis on other pairs enters.

### 2.1. Lemma 1: PROVED

(a) u_S <= 1 because |S| <= 2. Let y be in V, dist(y,M) >= 2s. By (T1) u_S(y) = u_V(y)+E_y u_S(X at tau_V); u_S(X at tau_V) is not 0 only if X at tau_V is in S\V, so in {dist(.,M) <= s}. (T3) with s' = s, s'' = 2s: u_S(y) <= u_V(y)+Cs^{-1}u_V(y). If y is not in V, then y is not in int S and u_S(y) = 0. QED
(b) By scaling v = 1. (a) with M = {y' : |y'-y| >= 3/4}, s = 1/4: u_V(y) <= (1+4C)u_W(y), W = V n (y-1/2,y+1/2), and u_W <= |W|/2. QED

### 2.2. Lemma 2: PROVED

If f = 0, there are no such points. (a) with M = K, s = r/2, V = int S n {dist(.,K) > r/2}, |V| = f, then (b): u_S(y) <= C_r u_V(y) <= C_r|V n (y-f,y+f)|. So each of the points in question has |V n (y-f,y+f)| >= kappa f/C_r. Take a maximal family y_1,...,y_n of them with disjoint intervals (y_i-f,y_i+f); n <= C_r/kappa. Every other one has a distance < 2f from some y_i. QED

### 2.3. Lemma 5: PROVED (certified computation)

I is decreasing (product of two positive decreasing functions minus a constant), so rho and z are decreasing, c+ is increasing in p. `n131_near_pairs_blind_code/lemma5.py` (interval arithmetic; rho(p_i) is bounded from above by a certified test of (4/pi)I(1+2R) <= p_i) gives on grids of step .001
 e c+ <= .6984 for p <= 3/2 (c+ = 0 for p <= 1/2; the maximum is near p = .95), e(c+ + z) <= 1.9305 for 3/2 <= p <= 4 (maximum near p = 1.74),
and for p >= 4, with P < 1/2: e(c+ + z) <= e(4)(1+z(4)) <= 1.630. QED (*Lemma 5 is not used in the proof of the Theorem below.*)

### 2.4. Lemma 3: PROVED

C_s: constants that depend only on s. Let n = |N|, n_s as in the statement. If eta >= s/16, then by the bound u_S <= |S|/2 that is quoted in (T1) [FIX NH-E7] u_{S_0} <= (1+n)/2 = (1+n_s)/2+(n-n_s)/2 and 1/2 <= 8 eta/s. So let eta < s/16. Let V_0 = K u (N n {dist <= s}), N_R = N n {x > 1/2+s}, N_L the left analogue; |x| <= 1/3 fixed. u_{V_0}(x) <= |V_0|/2 = (1+n_s)/2. We add N_R in small steps from the left to the right, then N_L from the right to the left. Let V be a finite union, V_0 in V in S_0, e = sup V, W = V n {dist(.,K) > s/2}; |W| <= eta.

(i) *u_V(y) <= C_s(eta(e-y))^{1/2} for y in V, y > 1/2+s.* By Lemma 1(a) (M = K, s/2) u_V(y) <= C_s u_W(y). W lies to the left of e. If e-y >= eta, use u_W <= eta/2. Otherwise consider the slit disc {|z-e| < eta}\[e,e+eta). There the subharmonic function u_W is <= |Im z|+eta/2 <= 3 eta/2 on the circle and 0 on the slit. The harmonic measure of the circle at e-rho' is (4/pi)arctan((rho'/eta)^{1/2}). So u_W(y) <= 2(eta(e-y))^{1/2}.

(ii) *The density w_V(x,y) of the exit distribution P_x(X at tau_V in dy) is <= C_s(1+(eta/rho)^{1/2}) for y >= 1/2+s, rho = y-e > 0.* It is 2 d/d(Im z) G(y+i0), G = Green function of C\(R\V) with the pole x. G is at most the Green function of C\(R\(-3/4,3/4)); so G <= C for |z-x| >= 1/12, and int_R G <= C. *Case e <= 1/2+3s/4:* the disc of radius s/4 about y meets R outside V, so G = 0 on its diameter and the derivative is <= C/s. *Case e > 1/2+3s/4:* for y' in V with dist(y',K) >= 5s/8, G(y') = E_{y'}G(X at tau_W) <= C P_{y'}(dist(X at tau_W,K) <= s/2)+C u_W(y') int G <= C_s u_W(y') <= C_s eta by (T3) (the second term: at the points z with |z-x| < 1/12 the density of X at tau_W is <= 144 u_W(y')/pi, since dist(z,W) >= 1/12). The Poisson integral of G|R gives
 G(z) <= C_s(eta+|Im z|) for |z-e| <= s/16
(the part of R within s/8 of e gives <= C_s eta, the rest <= C_s|Im z| int G). If rho <= eta/2: in the slit disc of radius eta about e, G <= C_s eta(|z-e|/eta)^{1/2}; so G <= C_s(eta rho)^{1/2} on |z-y| <= rho/2 and the derivative at y is <= C_s(eta/rho)^{1/2}. If eta/2 <= rho <= s/32: G <= C_s rho on |z-y| <= rho/2, derivative <= C_s. If rho >= s/32: G <= C on |z-y| <= s/64, derivative <= C_s.

*Sum.* Divide (1/2+s,3/4] into intervals I_k = (y_k,y_{k+1}] of length d. Let V_k = V_0 u (N_R n (-oo,y_k]), N_k = N_R n I_k. By (T1), (i) for V_{k+1} and (ii) for V_k,
 u_{V_{k+1}}(x)-u_{V_k}(x) = int_{N_k}u_{V_{k+1}}(y)w_{V_k}(x,y)dy <= C_s int_{N_k}[(eta d)^{1/2}+eta((y_{k+1}-y)/(y-y_k))^{1/2}]dy.
The last integral is <= pi d/2, and it is (pi/2)|N_k| if I_k is contained in N_R. At most 2#N of the I_k contain an end point of N. So the sum over k is <= C_s[(eta d)^{1/2}+2 eta]|N_R|+C_s eta #N d; let d -> 0. This gives u_{V_0 u N_R}(x) <= (1+n_s)/2+C_s eta|N_R|. The left side is the mirror image (now V contains N_R, too; it lies on the right of the moving end). C_s does not depend on #N. QED

### 2.5. The main proposition (new; it also gives Theorem 1 of the near pairs)

*Remark.* The Theorem is proved here in a way that differs from the one suggested by Lemma 5: a far part at distance p is removed at the price f/(4(p(1+p))^{1/2})+o instead of its content. Hypothesis "A <= (1/2)|S'||T'| for fewer components" is not needed.

r := 1/1000. **Proposition M.** For all M, B >= 1 there is eta_0 = eta_0(M,B) > 0 such that the following holds. S, T finite unions with components K, K', |K| = |K'| = 1, |S\K|, |T\K'| <= eta_0; f = |S n {dist(.,K) > r/2}|, f' = |T n {dist(.,K') > r/2}|; 0 < eta <= 2 eta_0, f+f' <= eta. Suppose
 (i) S n {dist(.,K) > r} is covered by at most M intervals of length 4 eta, T n {dist(.,K') > r} too;
 (ii) A_x(S,T) <= B eta uniformly on S n {dist(.,K) >= r}, A_xi(T,S) <= B eta uniformly on T n {dist(.,K') >= r}.
Then A(S,T) <= (1/2)|S||T|-.007(d(S)+d(T)+f+f')+.001 eta. (No condition on positions or on the number of components.)

*Proof.* K = K' = [-1/2,1/2], J_a = [-1/2-a,1/2+a]. o(eta): at most w eta, where w -> 0 as eta_0 -> 0, w depends only on M, B, eta_0. b := B eta. C_e: constants that may depend on S, T, e, but not on t >= 1 and F.

**Step 1 (cut).** By (i) the numbers dist(x,K), x in S, dist(x,K) in (.24,.25), lie in at most 2M intervals of length 4 eta. So there are q = q(M) in (0,.001] and p in (.24,.25) such that no x in S has |dist(x,K)-p| < 2q. S_1 = S n {dist < p}, F_R, F_L = the rest of S on the right and on the left, f_2 = |F_R|+|F_L|, f_1 = f-f_2. x_c := 1/2+p. [FIX NH-E4: a component of S other than K that has points with dist <= p-2q and points with dist >= p+2q would have points at all distances in between. So each component of S other than K lies in one of S_1, F_R, F_L.]

**Step 2. Claim: A(S,T) <= A(S_1,T)+.471 f_2+o(eta).**
Let F be in PW_{tT}, int_{R\S}|F|^2 = 1; g_0 = F 1 on S n J_r, g_1 = F 1 on S_1\J_r, h_R = F 1 on F_R, h_L = F 1 on F_L. Fix e > 0. By (ii) the norms^2 of g_1, h_R, h_L are <= C_e e^{2 pi t(b+e)}. Since F^ = 0 off tT,
(2.1) int_{R\tT}|g_0^+g_1^+h_R^+h_L^|^2 <= 1, hence int_{R\tT}|g_0^|^2 <= C_e e^{2 pi t(b+e)}.

*(2a) Growth of g_0^.* The type of g_0^ is pi(1+2r). As in the proof of (T6), or of (1.2) [FIX NH-E1] (norm over a small window, Phragmen-Lindelöf, mean value property) (2.1) gives, for z in any fixed bounded set, |g_0^(tz)| <= C_e exp pi t[(1+2r)u_T(z)+b+2e]. For large |Re z|: let R_0 be large, U(z)^2 = int_{|a| >= R_0}|g_0^(t(z+a))|^2da. log U is subharmonic, <= pi t(1+2r)|Im z|+C(t); on R log U <= pi t B_1+C with B_1 = A(S,T)+1, and log U <= pi t(b+e)+C on [-R_0/2,R_0/2] (T in [-R_0/2,R_0/2]). The harmonic measure of {|x| > R_0/2} at i h is <= 2h/R_0. So for R_0 >= 2B_1/r: U(ih) <= C_e exp pi t[(1+3r)h+b+e], h >= 0.

*(2b) The set T*.* P_1,...,P_M: the intervals in (i) for T; P_j^+ = the eta^{3/4}-neighbourhood of P_j. Let a_0 > 0 be defined by a_0(1+a_0) = .47^2, T* = J_{a_0} u P_1^+ u...u P_M^+; T in T*. For xi not in T*, |xi'-xi| <= w := 2b/q (< eta^{3/4}/2):
(2.2) xi' is not in T, and (1+2r)X_T(xi') <= 1.478 <= 2x_c-2q.
Indeed u_T <= C eta on T\J_r by Lemma 1(a) (with M = K', s = r/2), so u_T <= u_{J_r}+C eta on J_r by (T1), and
 X_T(xi') <= X_{J_r}(xi')+C eta[dist(xi',J_r)^{-1}+eta^{-3/4}] = X_{J_r}(xi')+o(1), X_{J_r}(xi') = |xi'|/(xi'^2-(1/2+r)^2)^{1/2} <= X_{J_r}(1/2+a_0)+o(1), and (1+2r)X_{J_r}(1/2+a_0) <= 1.4663.

*(2c) Separation.* E(z) = h_R^(tz)e^{2 pi i x_c tz}, D(z) = (g_0+g_1+h_L)^(tz)e^{2 pi i x_c tz}: entire, and int_{R\T}|E+D|^2dxi <= 1 by (2.1). Let xi_0 be in R\T*, h_1 = b/q, A = q^2/b, k(z) = exp(-pi tA(z-xi_0)^2), Q_- = [xi_0-w,xi_0+w] x [-h_1,0], Q_+ = [xi_0-w,xi_0+w] x [0,h_1]. For 0 <= h <= h_1
(2.3) E(xi-ih) and D(xi+ih) are bounded by C_e exp pi t[b+2e-2qh] (|xi-xi_0| <= w).
[E: x-x_c >= 2q on F_R, so by Plancherel the L^2(dxi) norm of E(.-ih) is <= ||h_R||e^{-4 pi tqh}. The same for the parts g_1, h_L of D, where x-x_c <= -2q. For g_0: (T2), (2a), (2.2) give the exponent (1+2r)hX_T(xi)+b+2e-2x_c h <= b+2e-2qh, pointwise on bounded sets, and by the bound of U in the L^2 sense for |xi_0| > R_0+1, as 1+3r <= 2x_c-2q. "Bounded" means: in L^2(dxi_0) over R\T* for each fixed xi-xi_0.]
Cauchy's formula for Ek in Q_- and Cauchy's theorem for Dk in Q_+, at the point xi_0-i0:
 E(xi_0) = -(1/2 pi i) int_{|x-xi_0| <= w}(E+D)(x)k(x)dx/(x-xi_0+i0)+R_-(xi_0)-R_+(xi_0),
R_-, R_+ = the integrals of Ek, Dk times 1/(2 pi i(z-xi_0)) over the three other sides. There |z-xi_0| >= b/q. On the horizontal sides the exponent is b+2e-2qh_1+Ah_1^2 = 2e; on the vertical sides b+2e-2qh+A(h^2-w^2) <= 2e-3b, because Ah <= q. In the first integral only x not in T occur (2.2), and the kernel 1_{|x|<=w}e^{-pi tAx^2}/(x+i0) has a bounded Fourier transform (absolute bound). So
(2.4) int_{R\tT*}|h_R^|^2 <= C_e e^{6 pi te}.

*(2d) Size of h_R^ off tT.* Phi(xi) = h_R^(t xi) has its spectrum in -tF_R. The P_j^+ are at most M intervals of length <= 3 eta^{3/4}. So there are kappa_1 = kappa_1(M) > 0 and a_1 in [a_0,a_0+.0005], hence (a_1(1+a_1))^{1/2} <= .471, such that every P_j^+ lies in J_{a_1} or has a distance >= kappa_1 from J_{a_1}. P^{++} = the union of the latter ones, Y = J_{a_1} u P^{++}; T* in Y, |Y| <= 2. Consider the pair (Y,-F_R). The contents on J_{a_1} are <= A(Y,F_R) <= 2C_0 eta (T5). Theorem 1 of Section 1 with S_0 = P^{++}, S_1 = J_{a_1}, Q = P^{++} and e_2 = C_0 eta/kappa_1 gives, uniformly on P^{++}, contents <= C_0|P^{++}||F_R+[-e_2,e_2]| <= C eta^{3/4}·C eta = o(eta) (F_R is covered by M intervals of length 4 eta). With (2.4): int_{R\J_{a_1}}|Phi|^2 <= C_e exp 2 pi t[o(eta)+4e]. By (T7) for the interval J_{a_1}, |Phi(xi)|^2 <= C_e exp 2 pi t[|F_R|u_{J_{a_1}}(xi)+o(eta)+5e] in J_{a_1}, and u_{J_{a_1}} <= (a_1(1+a_1))^{1/2} on J_{a_1}\K'. Since R\T is contained in (R\J_{a_1}) u (J_{a_1}\K'),
(2.5) int_{R\tT}|h_R^|^2 <= C_e exp 2 pi t[.471|F_R|+o(eta)+6e]; the same for h_L, F_L.

*(2e) End.* g = g_0+g_1 is in L^2(S_1), and by (2.1), (2.5) int_{R\tT}|g^|^2 <= C_e exp 2 pi t[.471 f_2+o(eta)+6e]. As delta(S_1,tT)||g||^2 <= int_{R\tT}|g^|^2, ||g||^2 <= C_e exp 2 pi t[A(S_1,T)+.471 f_2+o(eta)+7e]. ||F||^2 = 1+||g||^2+||h_R||^2+||h_L||^2, and b < 1/2 = A(K,K') <= A(S_1,T). This proves the claim.

**Step 3.** By (T8) A(S_1,T) <= |T|m_0, m_0 = max{u_{S_1}(x) : |x| <= 1/4} <= m(S). By Lemma 3 (s = r/2) 2m_0 <= |S_1|-f_1+C eta_0 f_1; so D_1 := |S_1|-2m_0 >= .9 f_1, and d(S) <= |S|-2m_0 = D_1+f_2. As |T| >= 1, Step 2 gives
 (1/2)|S||T|-A(S,T) >= (1/2)D_1+.029 f_2-o(eta) >= .014(D_1+f_2)+.4 f_1+.015 f_2-o(eta) >= .014(d(S)+f)-o(eta).
All hypotheses are symmetric and A(S,T) = A(T,S); so the same holds with d(T)+f'. The mean of both bounds is the proposition, if o(eta) <= .001 eta. QED

### 2.6. The Theorem: PROVED (with .005 in the place of .001, r = 1/1000 for all X, and without the hypothesis on fewer components)

**Lemma C (contents of far parts).** Let |S|, |T| <= 2, K a component of S, |K| = 1, f = |S n {dist(.,K) > r/2}|, e_1 = 6C_0/r. Then A_y(S,T) <= C_0 f|T+[-e_1,e_1]| uniformly on {y in S : dist(y,K) >= r}.
*Proof.* Theorem 1 of Section 1 with S_1 = S n {dist <= r/2}, S_0 = the closure of the rest. The contents on S_1 are <= A(S,T) <= 4C_0; dist(y,S_1) >= r/2; so M_[m](y) <= (2/pi)·2·4C_0·2/r < 12C_0/r = 2e_1, and A(S_0,T+[-e_1,e_1]) <= C_0 f|T+[-e_1,e_1]| by (T5). QED

*Proof of the Theorem.* Let eta = f+f'. If eta = 0, then (i), (ii) of Proposition M are empty for every eta > 0; let eta -> 0. Let eta > 0, kappa = 1/(1000(1+2X)). By Lemma 2 the points of S with dist(.,K) >= r and u_S > kappa f lie in at most C_r/kappa intervals I_j of length 4f. Let S' = the closure of S n (J_r u I_1 u I_2 u ...), R = the closure of S\S'. On R u_S <= kappa f, so by (T6) A_x(S,T) <= (1+2X)kappa f uniformly on R, and by (T4) A(S,T) <= A(S',T)+.001 f. In the same way T', R' and A(S',T) = A(T,S') <= A(T',S')+.001 f'. The pair (S',T') satisfies (i) with M = C_r/kappa, and (ii) with B = C_0(1+2X+2e_1) by Lemma C. S' and T' contain K, K' as components. Proposition M (eta_0 = eta_0(X)):
 A(S,T) <= (1/2)|S'||T'|-.007(f-|R|+f'-|R'|)+.001 eta+.001 eta.
As |S||T|-|S'||T'| >= |R|+|R'|, this is <= (1/2)|S||T|-.007 eta+.002 eta. QED

*Remarks.* (1) At an absolute distance p >= 1 the price of a far part in Step 2 is <= .18 f, so for f = f_2 the gain is much larger than .005 f; the small constant comes from parts with p near 1/4. (2) The price is natural: for T = K' the content of a short interval of length f at the distance p is (1/2)f(1+2p)/(4p(1+p))^{1/2} (Martin function); this is (1/2)f|J_a| with a(1+a) = 1/(16p(1+p)), the interval J_a that occurs in (2b). (3) Test of (2c), (2d), not a proof (`separation_test.py`, 85 to 173 digits): p = .3, F of length f = .2 or .1, T = K' or T = K' u F', t = 25 to 80. In all cases log|h_R^(t xi)|/(pi t) <= f u_{J_a}(xi) in J_a, and it is < .001 for xi >= .8 away from F' (J_a = [-.64,.64]); between there is a boundary layer that shrinks with f, as the error terms o(eta) say (height at xi = .70: .047 f for f = .2, t = 50; .024 f for f = .1, t = 80).

## 3. Near pairs

### 3.1. Theorem 1: PROVED (with .007 in the place of .001, without (H))

Let eta = f+f' (if it is 0, let eta -> 0 as above). S n {dist(.,K) > r} has at most N components, each of length <= f; so (i) holds with M = N. (ii) holds with B = C_0(2+2N e_1) by Lemma C. Proposition M gives A(S,T) <= (1/2)|S||T|-.007(d(S)+d(T))-.006 eta. QED

### 3.2. Two lemmas on u_S

**Lemma S (shifts).** Let S = A u B, A to the left of B, and B' = B-h still to the right of A. Then u_{A u B'}(x) >= u_S(x) for x in A, u_{A u B'}(x-h) >= u_S(x) for x in B. So m(S) does not decrease if gaps are shortened by shifting, also if gaps are closed.
*Proof.* Let P_A(x,y), x in A, y not in A, be the density of X at tau_A, P_A(x,y) = (1/pi) int_A G_A(x,x')(x'-y)^{-2}dx'. By (T1) u_S is the sum of the series that starts with (u_A,u_B) and iterates the positive operator (v_A,v_B) -> (int_B P_A(.,y)v_B(y)dy, int_A P_B(.,y)v_A(y)dy) (alternating visits of A and B). If B is shifted towards A, all distances |x'-y| (x' in A, y in B) decrease, so all kernels increase, u_A, u_B do not change. Closing: u increases if the remaining gap is added to the set, and u depends continuously on the end points if the number of components is fixed. QED

**Lemma G (gaps).** Let g be the length of a bounded gap of S, l = the smaller one of the measures of S on its two sides. Then d(S) >= (1/40) l/log(2+l/g).
*Proof.* By Lemma S we may close all other gaps and shorten this one to g_1 = min(g,.03 l): S = (-l_1,0) u (g_1,g_1+l), l_1 >= l (reflect if necessary). J = (-l_1,g_1+l), |J| = 2R, E = [0,g_1]; l <= R <= 1.125 l_1. Let x be measured from the centre of J. For y in E, u_J(y) >= (l_1 l)^{1/2}. So for x in S
 u_J(x)-u_S(x) = E_x[u_J(X at tau_S); X at tau_S in E] >= (l_1 l)^{1/2}H(x), H(x) >= int_E G_J(x,y)dy/sup_{y in E} int_E G_J(y,y')dy',
G_J(x,y) = (1/pi)log[(R^2-xy+a)/(R|x-y|)], a = ((R^2-x^2)(R^2-y^2))^{1/2}. Since (R^2-xy)^2 = R^2(x-y)^2+a^2 and |x-y| <= 2R, G_J >= (1/pi)log(1+a/(2R^2)); for |x| <= R/2, y in E we have R^2-y^2 >= l_1 l >= lR/1.125, so G_J >= .086(l/R)^{1/2}. For y, y' in E: R^2-yy' <= (11/4)lR, G_J(y,y') <= (1/pi)log(5.5 l/|y-y'|), and the integral over E is <= (g_1/pi)log(30 l/g_1). So H(x) >= .27(l/R)^{1/2}/log(30 l/g_1), and 2u_S(x) <= 2R-.5 l/log(30 l/g_1) for |x| <= R/2. For |x| >= R/2 2u_S <= 2u_J <= 3^{1/2}R <= 2R-.26 l, which is better. Hence d(S) >= .5 l/log(30 l/g_1)-g_1 >= .25 l/log(30 l/g_1), because g_1 log(30 l/g_1) <= .03 l log 1000 <= .25 l. Finally log(30 l/g_1) <= 10 log(2+l/g). QED
(Test, not a proof: `n131_near_pairs_blind_code/gapcheck.py`, two intervals: the true d(S) is always larger than the bound, by a factor between 28 and 156.)

### 3.3. Theorem 2: PROVED (without (H))

*Warning.* "d(S) small and #S <= N, so one component has a length >= 1-small" is false: for two intervals of length 1/2 with a gap g -> 0, d(S) -> 0 (like 1/log(1/g)). So Theorem 1 cannot be applied directly; tiny gaps have to be filled first.

C_N, c_N > 0: constants that depend only on N. |S| = |T| = 1, d(S), d(T) <= eta_*. The *small side* of a gap is the side on which S has the smaller measure, l(E) = this measure. The function l -> l/log(2+l/g) is increasing.
*Filling.* Fill all gaps E of S with |E| <= l(E)^4: S^+ = S u these gaps, ga_S = their total length. In the same way T^+, ga_T.
(G1) [FIX NH-E2:] Let ga_S > 0. The longest filled gap has |E| >= ga_S/N and l(E) >= |E|^{1/4}. Since l/log(2+l/g) increases in l and g^{1/4}/log(2+g^{-3/4}) increases in g, Lemma G gives d(S) >= (1/40)(ga_S/N)^{1/4}/log(2+(N/ga_S)^{3/4}). So ga_S -> 0 as eta_* -> 0; and for ga_S <= 1/2 the right side is >= c_N ga_S^{1/4}/log(1/ga_S).
(G2) If E is not filled, l = l(E) < |E|^{1/4}, and l is at most the measure of S^+ on each side of E. By Lemma G for S^+: d(S^+) >= (1/40)l/log(2+l^{-3}). Moreover d(S^+) <= d(S)+ga_S -> 0. So all these l are small, l <= C d(S^+)log(1/d(S^+)).
(G3) The large sides of all gaps that are not filled have a common component K_S of S^+ (each large side has measure >= 1-l). A filled gap E' on the small side of E has l(E') <= l(E), |E'| <= l(E)^4. So |S^+\K_S| <= 2 sum l(E) <= C_N d(S^+)log(1/d(S^+)) (= 0 if d(S^+) = 0).
The same for T: K_T. |K_S|, |K_T| -> 1 as eta_* -> 0. Theorem 1 for S^+/|K_S|, T^+/|K_T| gives, with c = .005 [FIX NH-E6: for eta_* so small that |S^+\K_S| <= eta_0(N)|K_S| and |K_S| >= 5/7, and the same for T; .007·5/7 = .005],
(3.1) A(S,T) <= A(S^+,T^+) <= (1/2)|S^+||T^+|-c(d(S^+)+d(T^+)).

*Case 1: ga_S+ga_T <= c(d(S^+)+d(T^+)).* Then A(S,T) <= 1/2+.51(ga_S+ga_T)-c(d(S^+)+d(T^+)) <= 1/2-.49c(d(S^+)+d(T^+)). This is < 1/2, unless d(S^+) = d(T^+) = 0; then ga_S = ga_T = 0, and S = S^+, T = T^+ are intervals (Lemma G), A = 1/2.

*Case 2: ga_S+ga_T > c(d(S^+)+d(T^+)).* Let ga := ga_S >= ga_T (exchange S and T if necessary); ga > 0 and d(S^+), d(T^+) <= 400 ga. By (G3) the sets R_S = S^+\K_S, R_T = T^+\K_T have measures <= mu := C_N ga log(1/ga). We show
(3.2) A_xi(T^+,S) <= C_N mu^{1/2} uniformly on R_T.
- Let S_f = S n {dist(.,K_S) >= 1}. S_f lies in R_S. As in Lemma C (Theorem 1 of Section 1, with the part of S at a distance <= 1/2 from K_S as S_1), the contents of S_f in the pair (S,T^+) are <= C_0 mu(2+2N C) <= C_N mu. In the same way A_xi(T^+,S) <= C_N mu if dist(xi,K_T) >= 1.
- Let xi be in R_T, dist(xi,K_T) < 1. If Phi has its spectrum in tS and int_{R\T^+}|Phi|^2 = 1, let Phi_f be the part with spectrum in tS_f: ||Phi_f||^2 <= C_e e^{2 pi t(C_N mu+e)} [use the contents of S_f for the function whose transform is Phi 1_{T^+}; it differs from the transform of Phi by a function of norm <= 1]. Phi-Phi_f has its spectrum in t(S\S_f) and off T^+ at most the norm 1+||Phi_f||. So by (T6), with |hull(S\S_f)| <= 4, A_xi(T^+,S) <= 4u_{T^+}(xi)+C_N mu.
- Close all gaps of T^+ by shifts: Lemma S gives u_{T^+}(xi) <= u_J(xi'), J an interval of length |T^+| <= 2, xi' at a distance <= mu from an end of J. So u_{T^+}(xi) <= (2 mu)^{1/2}.
This proves (3.2). By (T4) and A(S,K_T) = |K_T|m(S) <= (1+ga)(1-d(S))/2,
 A(S,T) <= A(S,T^+) <= A(S,K_T)+C_N mu^{1/2} <= (1+ga)(1-d(S))/2+C_N(ga log(1/ga))^{1/2}.
By (G1) d(S) >= c_N ga^{1/4}/log(1/ga). For small eta_* also ga is small, and the right side is < 1/2. QED

### 3.4. Theorem 3: PROVED

*Existence.* Let |S_k| = |T_k| = 1, #S_k = M_1, #T_k = M_2, M_1+M_2 = N, 2A(S_k,T_k) -> Theta_N > 1. *Gaps are bounded:* let S_k = S_a u S_b with a gap >= g between them, 2e = C_0/g. By Theorem 1 of Section 1 (contents <= C_0, M_[m] <= (2/pi)C_0/g < 2e) A_x(S_k,T_k) <= A(S_a,T_k+[-e,e]) <= (1/2)|S_a|(1+2Ne) on S_a, by (H_N); the same on S_b. So A(S_k,T_k) <= (1/2)(1+NC_0/g), and g <= C(N,Theta_N) for large k. The same for T_k. *Limit:* after translations and for a subsequence all end points converge. Let S be the union of the limits of the components that do not shrink to a point (closed gaps disappear), T likewise; |S| = |T| = 1. For k' > 0 let S^{k'} be the k'-neighbourhood of S and of the limit points of shrinking components, T^{k'} likewise. For large k A(S_k,T_k) <= A(S^{k'},T^{k'}). By (T6) the contents on S^{k'}\S are <= |hull T^{k'}|sup{u_{S^{k'}} : S^{k'}\S} -> 0 as k' -> 0. So by (T4), used for S and then for T, A(S^{k'},T^{k'}) <= A(S,T)+o(1), and 2A(S,T) >= Theta_N > 1. By (H_N) #S+#T >= N, so = N, and (S,T) is a maximizer.

(b) (T4) and (H_N) (S\R has fewer components, is not empty): Theta_N/2 = A(S,T) <= A(S\R,T)+beta <= (1-|R|)/2+beta. The same for T.
(c) |S'| = |S|. If #S' = #S, then A(S',T) <= Theta_N/2 = A(S,T); if components touch, #S' < #S and A(S',T) <= 1/2 by (H_N).
(a) Otherwise Theorem 2 gives A(S,T) <= 1/2 < Theta_N/2. QED

## 4. Extremal pairs

(S,T): a maximal pair as in the statement; Theta > 1, A(S,T) = Theta|S||T|/2, A(S',T') <= Theta|S'||T'|/2 if #S'+#T' <= N, and A(S',T') <= |S'||T'|/2 if #S'+#T' < N, because N is the smallest number of components of a failure. #S, #T >= 2 (if one set is an interval J, A = |J|m <= |S||T|/2).

### 4.1. Proposition 1: PROVED
(a) is the definition of Theta. (b) S' = S without a piece of length h at an end point (h at most the length of the component), #S' <= #S: A(S',T) <= Theta(|S|-h)|T|/2 = A(S,T)-Theta h|T|/2. S' = S with an extension of length h <= gap: A(S',T) <= Theta(|S|+h)|T|/2. (c) |S'| = |S|, #S' <= #S, and (a). (d) (T4): A(S,T) <= A(S\R,T)+beta <= |S\R||T|/2+beta. The same with S, T exchanged, since A(S,T) = A(T,S). QED

### 4.2. Proposition 2: PROVED
Suppose M_[m](x_0) < g := (Theta|S|/|S_0|-1)|T|/#T. Choose e with M_[m](x_0) < 2e < g. As x_0 has a positive distance from S_1, M_[m](x) < 2e for x in S_0 near x_0 (Section 1.2: M_[m^k](x_0) -> M_[m](x_0)). By (T4) A_x(S_0,T+[-e,e]) <= A(S_0,T+[-e,e]) uniformly on S_0, so by Theorem 1 of Section 1 A_x(S,T) <= A(S_0,T+[-e,e]) uniformly on a neighbourhood of x_0 in S. By the choice of x_0
 Theta|S||T|/2 = A(S,T) <= A(S_0,T+[-e,e]) <= |S_0|(|T|+2e#T)/2,
the last step because #S_0+#(T+[-e,e]) < N. So 2e >= g, a contradiction. QED

### 4.3. Corollary 3: PROVED
(a) m = 0 at distances < D from x_0, m <= c, so M_[m](x_0) <= (2/pi)·2c/D, and (2/pi)c/D if S_1 lies on one side. Proposition 2 and Theta|S|-|S_0| >= |S|-|S_0| = |S_1| give (4/pi)c/D >= |S_1||T|/(|S_0|#T). (b) S_0 = K_0, S_1 = S\K_0 (not empty), m = c = A(S,T) = Theta|S||T|/2 on S_1 (T4). (c) Let S_0 be the part of S on the side of the gap that contains x_0, S_1 the part on the other side; the gap is at most D. (a) for one side with c = Theta|S||T|/2: gap <= (Theta/pi)#T|S||S_0|/|S_1| <= (Theta/pi)#T|S|^2/mu, and Theta <= 2C_0 by (T5). QED

## 5. What was used, what was not checked

- Taken as facts: Theorem J++ (s_0 = 0, no far parts, A = A' = 1/4), only in (T8); Nazarov's inequality; A(J,T) = |J|m(T) and A_x(S,T) <= |hull T|u_S(x) (listed inputs); from the published target abn-exponent-3 the bound max u_S <= |S|/2 and Proposition 6 (S an interval); Hörmander's theorem; standard facts on the Cauchy process, Green functions and harmonic measure.
- Proposition 4 of the extremal pairs was not treated, as asked.
- *For the comparison with the constructor's text.* (1) In Theorem 2 a step "d(S) small, so S has one long component" would be a gap; see the warning in 3.3. (2) The hypothesis on fewer components is not needed in the small-parts Theorem and in Theorems 1, 2 of the near pairs; it is needed in Theorem 3 (b), (c) and for the existence. (3) Lemma 5 is correct, but it is not needed for the proof given here.
- Two tests that are not part of any proof: Lemma G (gapcheck.py) and the separation step (separation_test.py).
- No computation is used in the proofs except the certificate for Lemma 5 and the value (1+2r)X_{J_r}(1/2+a_0) <= 1.4663 in (2b) (same script, last line).
