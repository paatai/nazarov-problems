Curated by Paata Ivanisvili

# N055: S1 for non-integer s > 5 and all d > s+1, from L7, thinness and three lemmas (blind reconstruction, second reader)

| statement | verdict | level |
|---|---|---|
| Lemma 1 (H4-L4 at the scale t; every s > 1, d > s+1) | PROVED (Section 1) | 2 |
| Lemma 2 (H4-L5; every s > 5, d > s+1) | PROVED (Section 2) | 2 |
| Lemma 3 (H4-L6; every s > 5, d > s+1) | PROVED (Section 3) | 2 |
| Theorem (S1 for non-integer s > 5, all d > s+1), from L7 | PROVED from L7 (Section 4); L7 itself is quoted | 2 |

Started: 30 December 2026, 07:21 Pacific; first save 07:29. Read: n055_H4_level2.md (md5 a6b158bc...), n055_R4_blind_statements.md (ce0fd478...), n055_R4_level2.md (9eb07a19...), n055_H5_level2.md (L7), my own Section 2 of n055_H5_blind_reconstruction_2.md; of the published paper reflectionless-all-dimensions only the statements 1.3 and 3.6.

## 0. Setting and quoted facts

**Setting.** d > s+1, s > 1 (s > 5 where it is said); s may be an integer except in Section 4. K(v) = v|v|^{-s-1}, B(x,r) open balls, th(x,r) = r^{-s}mu(B(x,r)), En(r) = int int_{B(0,r)^2}|x-y|^{1-s}dmu dmu. mu != 0 is a fixed measure on R^d, th <= 1, 0 in E = supp mu, mu reflectionless: for every T > 0 there is q in R^d with
(LE) (1/2)int int_{B(0,T/8)^2}K(x-y).(X(x)-X(y))dmu dmu = -int(q+F).X dmu for all Lipschitz X with compact support in B(0,T/16), F(x) = int_{|y|>=T/8}[K(x-y)-K(-y)]dmu(y).
(The definition says that the vector V(phi) = (1/2)int int_{B(0,T/8)^2}K(x-y)(phi(x)-phi(y))dmu dmu+int F phi dmu is 0 for scalar Lipschitz phi with compact support in B(0,T/16) and int phi dmu = 0; V is linear, so V(phi) = -q int phi dmu for all such phi without the mean value condition, with a fixed vector q; apply this to the components of X and add the corresponding components.)
m(r) = mu(B(0,r)), M = m(T), a = int_{|y|>=T/8}|y|^{-s-1}dmu, t = (M/a)^{1/(s+1)} (if a > 0), p(x) = int_{|x-x'|<T/8}|x-x'|^{1-s}dmu(x'),
D_T(r) = sum_{j>=0,2^jr<=T/4}2^{-j}th(0,2^jr)+(r/T)th(0,T/2), FF(r) = D_T(r)+ar+(r^{-s-1}En(r))^{1/2}, Q_r = q+int_{4r<=|y|<T/8}K(-y)dmu(y).
C, c depend on d, s only. Simple facts, from th <= 1:
(0.1) a <= C/T; |F(x)| <= Ca|x| for |x| <= T/16; p <= CT; D_T(r) <= CMr^{-s} for r <= T; En(r) <= int_{B(0,r)}p dmu for r <= T/16.
(0.2) a > 0 for every T. If a = 0, E is compact; take (LE) with a large T' (F = 0) and psi = 1 on E: X = psi e gives q = 0, X = psi x gives (1/2)int int|x-y|^{1-s}dmu dmu = 0, so mu = 0.
(0.3) t^{s+1} = M/a >= cTm(1), and m(1) > 0 does not depend on T. So t -> infinity for T -> infinity.

**Quoted without proof.**
(Q1) *Theorem A3 of n055_R4_level2.md.* Let t < T^{1-eps_0}, 0 < eps < eps_0/4, Lam = Lam(eps,s) large, T large. For T^{eps}t <= r <= T^{1-eps} and f(x) = (1-|x|^2/r^2)_+^{Lam}, if mu(B(0,r/2)) >= T^{-1}: int f p dmu <= T^{-eps/12}ar^2int f dmu. Moreover |q| <= T^{2eps}at.
(Q2) *Theorem B (thinness, first level).* Let t < T^{1-eps_0}, eps_1 > 0 small, T large. There are a subspace L_1, dim L_1 <= floor(s)+1, N_1 = L_1^perp and b_1 in N_1 with |x_{N_1}-b_1| <= T^{eps_1-1}r^2 for x in E, |x| <= r, T^{eps_1}t <= r <= T^{1-eps_1}.
(Q3) *P6 of n055_R4_level2.md* (typical centres; no condition on t). Stated in Section 3.
(Q4) *Published paper, Corollary 3.6 with Theorem 1.3.* For s > 5, N(x) = (1+|x|^2)^{1/2}, Y(x) = N(x)^{-4}x and every finite positive measure nu with compact support and finite energy int int|x-y|^{1-s}dnu dnu: int int K(x-y).(Y(x)-Y(y))dnu dnu >= ((s-5)/(s-1))int int(N(x)N(y))^{-2}|x-y|^{1-s}dnu dnu. (Corollary 3.6 with kappa = 4, p = 0, r = 1. The value of the constant is Theorem 1.3(a) in R^{d+1} for the point (0,1), because N(x) = |(x,0)-(0,1)|; below only a positive constant depending on s is used.)
(Q5) *L7 of n055_H5_level2.md*, only in Section 4 (proved by another reader).

## 1. Lemma 1: the scale t (every s > 1, d > s+1)

**Lemma 1.** Let 0 < eps_0 < 1, 0 < eps < eps_0/4. For all large T with t < T^{1-eps_0}:
(1.1) FF(t) <= T^{2eps}M/t^s, |q| <= T^{2eps}M/t^s;
(1.2) |Q_r| <= T^{2eps}M/t^s+M/t^s+C log T sup{th(0,rho) : 4r <= rho <= t} for 1 <= r <= t (sup of the empty set = 0).
*Proof.* Note at = M/t^s. The bound for q is (Q1). By (0.1) D_T(t)+at <= CM/t^s. Let r = T^{eps}t <= T^{1-eps}; r/2 >= t >= 1 for large T by (0.3), so mu(B(0,r/2)) >= m(1) >= T^{-1}, and f >= (3/4)^{Lam} on B(0,t). With (0.1), (Q1) and int f dmu <= M,
 En(t) <= int_{B(0,t)}p dmu <= (4/3)^{Lam}int f p dmu <= (4/3)^{Lam}T^{-eps/12}aT^{2eps}t^2M <= T^{2eps}at^2M for large T.
So t^{-s-1}En(t) <= T^{2eps}(at)(M/t^s) = T^{2eps}(M/t^s)^2, which gives (1.1) for large T. (1.2): |Q_r-q| <= int_{4r<=|y|<T/8}|y|^{-s}dmu. The part |y| >= t is <= t^{-s}M. The part 4r <= |y| < t is covered by at most 2+log_2T shells 2^j4r <= |y| < rho_j := min(2^{j+1}4r,t), and each of them contributes <= (2^j4r)^{-s}m(rho_j) <= 2^sth(0,rho_j), 4r <= rho_j <= t. []

*Remark.* This is H4-L4 for t' = t, q' = q. No flatness and no condition on s and d is needed, because Theorem A already holds in this generality.

## 2. Lemma 2: the weighted inequality (every s > 5, d > s+1)

**Lemma 2.** Let s > 5 and 1 <= R <= T/2^{10}. Then En(1)^{1/2} <= C R^{(s-3)/2}(FF(4R)+|Q_R|).
*Proof.* **2.1 The equation.** Let psi be Lipschitz, 0 <= psi <= 1, psi = 1 on B(0,R), psi = 0 off B(0,2R), Lip psi <= 1/R, and X = psi Y with Y = N^{-4}x from (Q4). X has compact support in B(0,T/16), so (LE) holds. Pairs without a point in B(0,4R) give 0. For the pairs with exactly one point in B(0,4R) (both orders) we get int X(x).int_{4R<=|y|<T/8}K(x-y)dmu(y)dmu(x), because X = 0 off B(0,2R). Hence, with nu = mu restricted to B(0,4R),
 (1/2)int int K(x-y).(X(x)-X(y))dnu dnu = -int(Q_R+Phi).X dmu, Phi(x) = int_{|y|>=4R}[K(x-y)-K(-y)]dmu(y). (2.1)
For |x| <= 2R: |Phi(x)| <= C|x|int_{|y|>=4R}|y|^{-s-1}dmu. A shell 2^j4R <= |y| < 2^{j+1}4R with 2^j4R < T/8 contributes at most (2^j4R)^{-s-1}m(2^{j+1}4R) = 2^{s+1}(4R)^{-1}2^{-(j+1)}th(0,2^{j+1}4R), and 2^{j+1}4R < T/4. So the integral is <= CR^{-1}D_T(4R)+a and
 |Phi(x)| <= C(D_T(4R)+aR) <= C FF(4R) for |x| <= 2R. (2.2)
**2.2 Positivity.** nu is finite, has compact support and finite energy (0.1). Put W = int int(N(x)N(y))^{-2}|x-y|^{1-s}dnu dnu < infinity and Z = Y-X = (1-psi)Y. Z = 0 on B(0,R); for |x| >= R: |Y| <= |x|^{-3}, |DY| <= 5|x|^{-4}, so Lip Z <= CR^{-4} and
 |int int K(x-y).(Z(x)-Z(y))dnu dnu| <= CR^{-4}En(4R) <= CR^{-4}(4R)^{s+1}FF(4R)^2 = CR^{s-3}FF(4R)^2. (2.3)
By (Q4), (2.1), (2.2), (2.3), with c_s = (s-5)/(2(s-1)) > 0:
 c_sW <= CR^{s-3}FF(4R)^2+C(|Q_R|+FF(4R))int_{B(0,2R)}|Y|dmu. (2.4)
**2.3 The linear term.** Let A_0 = B(0,1), A_i = {2^{i-1} <= |x| < 2^i} for i >= 1, each intersected with B(0,2R). On A_i N <= 2^{i+1} and |x-y| <= 2^{i+1}, so W >= 2^{-4(i+1)}2^{-(i+1)(s-1)}mu(A_i)^2, that is mu(A_i) <= 2^{(i+1)(s+3)/2}W^{1/2}. On A_i |Y| <= N^{-3} <= 2^{-3(i-1)}. A_i is empty unless 2^{i-1} < 2R or i = 0. So
 int_{B(0,2R)}|Y|dmu <= sum_i2^{-3(i-1)}2^{(i+1)(s+3)/2}W^{1/2} <= C sum_{2^i<=4R}2^{i(s-3)/2}W^{1/2} <= CR^{(s-3)/2}W^{1/2}. (2.5)
**2.4 End.** Let g_R = R^{(s-3)/2}(FF(4R)+|Q_R|). (2.4), (2.5): c_sW <= Cg_R^2+Cg_RW^{1/2}, so W <= Cg_R^2. On B(0,1) N^2 <= 2, so W >= (1/4)En(1). []

*Remarks.* (a) The constant blows up like a power of 1/(s-5) for s -> 5; otherwise s is only used through s > 3. Integer s is allowed; no condition on d except d > s.
(b) With an effective field (q', f as in n055_H4_level2.md) the proof is the same: q+F(x) = q'+O(f(R)) for |x| < 2R, x in E, so Q_R (with q') and D_T+f replace Q_R and D_T+ar. This is H4-L5 as stated there.
(c) Let 0 < kap < s+1 be any exponent for which Corollary 3.6 of the paper holds (0 < kap <= 4 if kap < s-1; kap = (s+1)/2 if s >= 7), Y = N^{-kap}x. The same proof gives En(1)^{1/2} <= C R^{(s+1-kap)/2}(FF(4R)+|Q_R|): in (2.3) R^{-kap}En(4R) <= CR^{s+1-kap}FF(4R)^2, in 2.3 mu(A_i) <= C2^{i(s-1+kap)/2}W^{1/2} and the sum is sum_i2^{i(s+1-kap)/2}. Lemma 2 is the case kap = 4.

## 3. Lemma 3: t < T^{1-eps_0} (every s > 5, d > s+1)

**(Q3) P6 (quoted).** en(y,rho) = rho^{1-s}int_{B(y,rho)}p dmu, U(y,rho) = sum_{rho<=2^i<=T/2}2^{i(1-s)}mu(B(y,2^i)). Let 0 < del <= min(1/3,(s-1)/8). There are n_0 = n_0(d,s,del), C_del: let f >= 0 be bounded, continuous on E, with compact support in B(0,T/64), 0 < rho_min < R_* <= T/2^{20}, Y_f = {y in E: f(y) > 0, f(y)/2 <= f <= 2f(y) on E cap B(y,40R_*)}. There is G in Y_f with int_{Y_f minus G}f p dmu <= (1/4)int f p dmu and, for y in G,
 p(y)^2 <= (C_del log(T/rho_min))^{8n_0+8}(R_*/rho_min)^{2del}Z(y)+C rho_min^2, Z(y) = en(y,64R_*)+U(y,R_*)^2+((|q|+a|y|)R_*)^2+(aR_*^2)^2.

**Lemma 3.** Let s > 5, 0 < eps_0 <= 1/(s+4), C_* > 0. For all large T with M <= C_*T^{(s+1)/2}: a > 0 and t < T^{1-eps_0}.
*Proof.* a > 0 is (0.2). Suppose that T -> infinity along a sequence with M <= C_*T^{(s+1)/2} and t >= T^{1-eps_0}. Then a = M/t^{s+1} <= MT^{-(1-eps_0)(s+1)}. Put
 S = T^{1-s}M+aT^2 <= 2MT^{1-s+eps_0(s+1)}, delta = 1/((s+2)(s+4)), n = smallest integer >= 4(s+1)/delta. (3.1)
Note S >= T^{1-s}m(1) >= T^{-s} for large T. "Large T" may depend on mu.
**3.1 A block with doubling.** There are Gam = Gam(s) and, for large T, a radius rho_0 such that with rho_i = 4^irho_0: T^{1-delta} <= rho_0 < rho_{n+2} <= T^{1-delta/2} and m(rho_{n+2}) <= Gam m(rho_0). Indeed [T^{1-delta},T^{1-delta/2}] contains l >= (delta/4)log_4T/(n+2) consecutive blocks with ratio 4^{n+2}; the product of the quotients of m is <= T^s/m(1) <= T^{s+1}, so one quotient is <= T^{(s+1)/l} <= 4^{4(s+1)(n+2)/delta} =: Gam. Hence m(r') <= Gam m(r) for all r, r' in [rho_0,rho_{n+2}]. Put P(r) = m(r)^{-1}int_{B(0,r)}p dmu.
**3.2 The field.** For rho_0 <= r < 2r <= rho_{n+2}: |q| <= C Gam(P(2r)/r+S/T). (3.2)
Take X = psi q/|q| in (LE), psi = 1 on B(0,r), 0 off B(0,2r), Lip psi <= 1/r. |x-x'|^{-s}|psi(x)-psi(x')| is 0 if x, x' are not in B(0,2r); it is <= r^{-1}|x-x'|^{1-s} for |x-x'| < T/8 and <= CT^{-s} for |x-x'| >= T/8. So |q|m(r) <= C ar m(2r)+r^{-1}int_{B(0,2r)}p dmu+CT^{-s}Mm(2r). Divide by m(r) and use ar+T^{-s}M <= S/T.
**3.3 One step.** For large T and 0 <= i <= n+1: P(rho_i) <= T^{-delta/4}P(rho_{i+1})+T^{2(s+1)delta}S. (3.3)
Let r = 2rho_i, so r/2 = rho_i, 2r = rho_{i+1}. Let Lam = 4(s+1)/delta, f(x) = (1-|x|^2/r^2)_+^{Lam}, R_* = T^{-delta}r, rho_min = T^{-s}, del = min(1/3,(s-1)/8,delta/(16(s+1))). As R_*/rho_min <= T^{s+1}, the factor of Z(y) in P6 is <= T^{delta/4} for large T, so
 p(y) <= T^{delta/8}Z(y)^{1/2}+CT^{-s} for y in G. (3.4)
*Off Y_f.* Let v(x) = 1-|x|^2/r^2, |y| < r, v(y) >= 200Lam T^{-delta}, |x-y| <= 40R_*. Then |v(x)-v(y)| <= 40R_*(2r+40R_*)/r^2 <= 100T^{-delta} <= v(y)/(2Lam), so f(x)/f(y) lies between (1-1/(2Lam))^{Lam} >= 1/2 and (1+1/(2Lam))^{Lam} <= 2, and y in Y_f if y in E. So on E minus Y_f f <= (200Lam T^{-delta})^{Lam} = C_{Lam}T^{-4(s+1)}, and int_{E minus Y_f}f p dmu <= C_{Lam}T^{-4(s+1)}CT T^s <= T^{-2s}. With P6: int f p dmu <= 2T^{-2s}+2int_Gf p dmu. (3.5)
*On G.* |y| < r and B(y,64R_*) is in B(0,2r), so en(y,64R_*) <= R_*^{1-s}m(2r)P(2r) and en(y,64R_*)^{1/2} <= T^{-delta}P(2r)+T^{delta}R_*^{1-s}M. Also U(y,R_*) <= CR_*^{1-s}M, and R_* >= T^{1-2delta} gives R_*^{1-s}M <= T^{2(s-1)delta}T^{1-s}M. By (3.2) |q|R_* <= C Gam T^{-delta}(P(2r)+rS/T) <= C Gam(T^{-delta}P(2r)+S). Finally a|y|R_*+aR_*^2 <= 2aT^2 <= 2S. Together
 Z(y)^{1/2} <= C Gam(T^{-delta}P(2r)+T^{(2s-1)delta}S). (3.6)
*Conclusion.* f >= (3/4)^{Lam} on B(0,r/2) and int f dmu <= m(r) <= Gam m(r/2). So by (3.5), (3.4), (3.6)
 P(r/2) <= (4/3)^{Lam}m(r/2)^{-1}int f p dmu <= C_{Lam}{T^{-2s}/m(1)+Gam T^{-s}+Gam^2(T^{-7delta/8}P(2r)+T^{(2s-7/8)delta}S)},
and T^{-2s}/m(1)+T^{-s} <= 2S. For large T this is (3.3).
**3.4 Iteration.** For i = 0, 1 we apply (3.3) n times: P(rho_i) <= T^{-n delta/4}P(rho_{i+n})+2T^{2(s+1)delta}S. As P <= CT and n delta/4 >= s+1, the first term is <= CT^{-s} <= CS. So P(rho_0)+P(rho_1) <= CT^{2(s+1)delta}S, and by (3.2) with r = 2rho_0, 2r = rho_1, rho_0 >= T^{1-delta}:
 |q| <= C Gam T^{(2s+3)delta}S/T. (3.7)
**3.5 End.** Let R = rho_0/4, 4R = rho_0. By (0.1) D_T(rho_0)+arho_0 <= CMrho_0^{-s}+aT <= CT^{s delta}S/T. En(rho_0) <= m(rho_0)P(rho_0) <= CMT^{2(s+1)delta}S, so rho_0^{-s-1}En(rho_0) <= CT^{3(s+1)delta}(T^{1-s}M)S T^{-2} <= CT^{3(s+1)delta}(S/T)^2. |Q_R-q| <= rho_0^{-s}M <= T^{s delta}S/T. With (3.7): FF(4R)+|Q_R| <= C Gam T^{(2s+3)delta}S/T. So Lemma 2 (R <= T) and (3.1) give
 0 < En(1)^{1/2} <= C Gam T^{(s-3)/2+(2s+3)delta-1}S <= C Gam C_*T^{e}, e = (s-3)/2-1+(1-s)+(s+1)/2+(2s+3)delta+eps_0(s+1) = -1+(2s+3)delta+eps_0(s+1).
Since (2s+3)delta < 2/(s+4) and eps_0(s+1) <= (s+1)/(s+4), e < -1/(s+4). For T -> infinity this is a contradiction. []

*Remarks.* (a) s > 5 is used only through Lemma 2. (b) The same proof gives a > 0, t < T^{1-eps_0} for M <= C_*T^g with any g < (s+3)/2, if eps_0 and delta are small depending on (s+3)/2-g.
(c) *Lemma 1 from P6 alone (without Theorem A; every s > 1).* Let t < T^{1-eps_0} and 0 < delta <= eps_0. Take the block of 3.1 in [t,T^{delta/2}t] (this is below T^{1-delta/2}) and S' = at^2 = t^{1-s}M in place of S; S' >= T^{1-s}m(1) >= T^{-s} for large T. For r in the block ar^2 <= T^{delta}S' and rT^{-s}M <= r^{1-s}M <= S', so 3.2 gives |q| <= C Gam(P(2r)+T^{delta}S')/r. With R_* = T^{-delta}r >= T^{-delta}t we have R_*^{1-s}M <= T^{(s-1)delta}S', so (3.6) becomes Z(y)^{1/2} <= C Gam(T^{-delta}P(2r)+T^{s delta}S'), and 3.3, 3.4 give P(rho_0)+P(rho_1) <= CT^{(s+1)delta}S'. Hence |q| <= T^{(s+2)delta}S'/t = T^{(s+2)delta}at and En(t) <= En(rho_0) <= m(rho_0)P(rho_0) <= T^{(s+2)delta}at^2M for large T. With delta = eps/(s+2) this is what the proof of Lemma 1 takes from (Q1). So all three lemmas rest on P6 and Corollary 3.6 only.

## 4. The complete deduction: S1 for non-integer s > 5 and all d > s+1

**Theorem.** Let s > 5 be not an integer, s < d-1, and let mu != 0 be nice and reflectionless in R^d. Then R^{-g}mu(B(0,R)) -> infinity as R -> infinity for every g < g_s := s/2+3/(2(s-2)) = (s^2-2s+3)/(2(s-2)).

**(Q5) L7 (quoted).** k = floor(s)+1. The scale r is eps-flat over a subspace L if for some b_0 orthogonal to L: |x_N-b_0| <= T^{-eps}r for x in E, |x| <= T^{eps/4}r (N = L^perp). Let eps, eps_4 > 0, al in (0,1); T runs through a sequence -> infinity, 1 <= h' <= t' <= T^{1-eps}, dim L <= k (h', t', L may depend on T), and all scales in [h',t'] are eps-flat over L. Then FF(h') <= T^{eps_4}FF(t')(t'/h')^{al} for large T.

*Proof of the Theorem.* **4.1 Start.** Suppose the claim is false for some g' < g_s. Then mu(B(0,T)) <= C_*T^{g'} for a sequence T -> infinity. Multiplication of mu by a constant and a translation (with T replaced by T/2, C_* by 2^{g'}C_*) give th <= 1 and 0 in E, so the setting of Section 0 holds and M = m(T) <= C_*T^{g'}. Since s > 5, g_s = s/2+3/(2(s-2)) < (s+1)/2. By Lemma 3 with eps_0 = 1/(s+4): a > 0 and t < T^{1-eps_0} for large T. By (0.3), (0.1)
 t >= c(TM)^{1/(s+1)}, t -> infinity, M/t^s = at <= Ct/T <= CT^{-eps_0}. (4.1)
Let 0 < sig <= eps_0/8 (chosen at the end), h = max(1,T^{4sig-1}t^2). As T^{4sig-1}t^2 <= T^{4sig-eps_0}t, we have 1 <= h <= t/4 for large T.
**4.2 The scales in [h,t] are flat.** Theorem B (Q2) with eps_1 = sig gives L_1 (dim L_1 <= k), b_1. Let h <= r <= t, x in E, |x| <= T^{sig/4}r. Then |x| <= rho := T^{sig}t <= T^{1-sig}, so
 |x_{N_1}-b_1| <= T^{sig-1}rho^2 = T^{-sig}T^{4sig-1}t^2 <= T^{-sig}h <= T^{-sig}r:
all scales in [h,t] are sig-flat over L_1.
**4.3 The scale t.** Lemma 1 with eps = sig: FF(t) <= T^{2sig}M/t^s, |q| <= T^{2sig}M/t^s.
**4.4 From t down to h.** FF is bounded on [h,t]; choose r_T in [h,t] with r_T^{sig}FF(r_T) >= (1/2)sup_{h<=r<=t}r^{sig}FF(r). L7 with eps = eps_4 = al = sig on [r_T,t] gives r_T^{sig}FF(r_T) <= T^{sig}t^{sig}FF(t). So for h <= r <= t and large T
 FF(r) <= 2T^{sig}(t/r)^{sig}FF(t) <= 2T^{2sig}FF(t) <= 2T^{4sig}M/t^s. (4.2)
This holds for r = 4h <= t, and th(0,rho) <= D_T(rho) <= FF(rho) for h <= rho <= t. So (1.2) with r = h gives |Q_h| <= (T^{2sig}+1+2C log T T^{4sig})M/t^s, and for large T
 FF(4h)+|Q_h| <= T^{5sig}M/t^s. (4.3)
**4.5 End.** c_1 := En(1)^{1/2} >= 2^{(1-s)/2}m(1) > 0 does not depend on T. Lemma 2 with R = h and (4.3):
 c_1 <= C h^{(s-3)/2}T^{5sig}M/t^s. (4.4)
If h = 1, then (4.1) gives c_1 <= CT^{5sig-eps_0} -> 0, which is impossible for large T. So h = T^{4sig-1}t^2 for large T, and
 c_1 <= C T^{(4sig-1)(s-3)/2+5sig}t^{s-3}Mt^{-s} = C T^{(2s-1)sig-(s-3)/2}Mt^{-3}.
By (4.1) t^{-3} <= C(TM)^{-3/(s+1)}, so Mt^{-3} <= CM^{(s-2)/(s+1)}T^{-3/(s+1)} and
 M^{(s-2)/(s+1)} >= c c_1T^{(s-3)/2+3/(s+1)-(2s-1)sig}, that is M >= c'T^{g_s-C_ssig}, C_s = (2s-1)(s+1)/(s-2), (4.5)
because ((s-3)/2+3/(s+1))(s+1)/(s-2) = ((s-3)(s+1)+6)/(2(s-2)) = (s^2-2s+3)/(2(s-2)) = g_s. Here c' > 0 depends on mu, not on T. Choose sig with C_ssig < g_s-g'. Then (4.5) contradicts M <= C_*T^{g'} for large T. **QED**

**Exponents at a glance.** t >= (TM)^{1/(s+1)}; h = T^{-1}t^2; density, field and energy at all scales in [h,t] are <= M/t^s; weighted inequality 1 <= h^{(s-3)/2}M/t^s = T^{-(s-3)/2}Mt^{-3} (all up to T^{O(sig)}).

**Where the hypotheses are used.** s not an integer: only in L7. s > 5: Lemma 2, and g_s < (s+1)/2 for Lemma 3. d > s+1: only through Theorem A, Theorem B and P6; there is no other condition on d.

**Remark (not asked, not needed).** With Remark (c) of Section 2 (exponent kap) the same proof gives the exponent g(kap) = ((s+1)(s+1-kap)/2+kap-1)/(s+2-kap) instead of g_s = g(4). For s >= 7 the published Theorem 1.3(b) allows kap = (s+1)/2, and g((s+1)/2) = (s+1)/2-2/(s+3), which is > g_s for s > 7 and is still < (s+1)/2, so Lemma 3 applies.

## 5. Summary for the coordinator (finished 30 December 2026, 07:34 Pacific)

**Verdict.** Lemmas 1, 2, 3 are PROVED (level 2) for every s > 5, integer or not, and every d > s+1 (Lemma 1 for every s > 1). The Theorem (S1 for non-integer s > 5, all d > s+1, every g < s/2+3/(2(s-2))) is PROVED from L7.

**What is quoted, and where.**

| quoted fact | used in |
|---|---|
| P6 (n055_R4_level2.md) | Lemma 3; and Lemma 1 by Remark (c) of Section 3 |
| Theorem A3 (n055_R4_level2.md) | Lemma 1 (short proof); not needed if Remark (c) is used |
| Corollary 3.6 of the published paper, exponent 4 | Lemma 2, hence Lemma 3 |
| Theorem B, first level of thinness | 4.2 |
| L7 (n055_H5_level2.md) | 4.4 |

**Order of constants.** Lemma 3: s -> delta, n, Lam, del, Gam -> T (depends on mu, C_*). Theorem: g' -> sig -> T.

**Compared with n055_H4_level2.md.** Lemma 1 is H4-L4 only for t' = t and q' = q (the form used here), without any flatness; H4-L4 at other scales t' (used there for integer s) is not treated. Lemma 2 is H4-L5 as stated, also with an effective field. Lemma 3 is H4-L6 as stated. No false place was found in these three statements.
**Compared with Section 2 of n055_H5_blind_reconstruction_2.md.** Section 4 replaces it: one small parameter sig instead of eps, eps_4, al; flatness is needed only for the scales in [h,t]; the exponent is the same.

**Please check first:** 3.3 (the set off Y_f, and (3.6)), 3.1 (the block with doubling), 2.2-2.3 (cut-off error and linear term), 4.4 (L7 applied at the scale r_T that depends on T).
**Computer:** only the algebra of the exponents (g_s, C_s, e, g(kap)) was checked.
**Not opened:** EX/integration/n055*, EX/merge/reflectionless-growth*, constructor texts, audits, other blind reports. Of the published paper only the statements 1.3 and 3.6 and the definitions in them (X_p, Q_p, E_p, N, X_{p,r}) were read.
