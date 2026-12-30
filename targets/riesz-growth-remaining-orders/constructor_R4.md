Curated by Paata Ivanisvili

# N055: thinness of the cluster for all s and all d, without positivity conditions (constructor R, fourth report)

30 December 2026. [G] = `targets/riesz-growth-all-radii/constructor_G.md`; [R2] = `constructor_R2.md` (this folder).

**Status: complete first version, checked only by the author.**

## 1. Claims

d >= 3, 1 < s < d-1, k = floor(s)+1. mu != 0 is a nice reflectionless measure for the s-Riesz transform in R^d, theta(x,r) = r^{-s}mu(B(x,r)) <= 1, 0 in E = supp mu. As in [G, Section 5]: M = mu(B(0,T)), a = int_{|y|>=T/8}|y|^{-s-1}dmu <= C/T, t = (M/a)^{1/(s+1)}; q, F, **A** are the vector, the field and the matrix in the local equation [G, (5.4)]; p(x) = int_{|x-x'|<T/8}|x-x'|^{1-s}dmu(x').

**Theorem A (mean potential).** Let eps_0, eps, C_3 > 0. For all large T with t < T^{1-eps_0}: if T^{eps}t <= r <= T^{1-eps}, |x_0| <= 2r, T^{-eps/8}r <= varrho <= r and mu(B(x_0,varrho/2)) >= T^{-C_3}, then the mean value of p over B(x_0,varrho/2) with respect to mu is <= T^{-c}a r^2 mu(B(x_0,varrho))/mu(B(x_0,varrho/2)), c = c(d,s,eps) > 0.

**Theorem B (thinness).** Let eps_0 > 0 and let eps_1, eps_2 > 0 be small. For all large T with t < T^{1-eps_0} there are an affine plane P of dimension <= k with |x-P| <= CT^{eps_1-1}r^2 for all x in E, |x| <= r, T^{eps_2}t <= r <= T^{1-eps_1}. In particular E cap B(0,t) lies within T^{eps_1+3eps_2-1}t^2 of P.

So [R2, Theorem T] holds (with mean values in place of the supremum of p) for all pairs (s,d): the condition (C) of [R2] is not needed. In [G, H2, H3, R2, R3] the conditions (P), (C) entered at this point; what they are needed for after the thinness is discussed in Section 7.

| No. | Statement | Status |
|---|---|---|
| R4.1 | one-centre form: positive part from close pairs, every d (Section 2) | [proof written] |
| R4.2 | one-centre form for flat measures, every d (Section 3) | [proof written], uses [R2, 2.2(a)] |
| R4.3 | typical centres (Section 4) | [proof written] |
| R4.4 | Theorem A (Section 5) | [proof written] |
| R4.5 | Theorem B (Section 6) | [proof written], modification of [G, Section 6] |

*Notation.* K(v) = v|v|^{-s-1}. del in (0,del_0] is a small number, del_0 = min(1/3,(s-1)/8), gam = s-1-2del > 0. For a measure nu: p_nu(x) = int|x-x'|^{1-s}dnu(x'). C, c depend on d, s; C_del, c_del also on del.

## 2. The one-centre form: close pairs are harmless in every dimension

**Lemma 2.1.** Let f be a unit vector, r_0 > 0, nu a finite measure on R^d with int p_nu dnu < infinity. Then, with v = x-x',
int int_{|v|<=r_0}|v|^{-s-1}[|v|^2-(s-1)(v.f)^2]dnu(x)dnu(x') >= -Cr_0^{1-s}int int e^{-|v|^2/(4r_0^2)}dnu dnu.
Proof. Let J(v) = |v|^{1-s}-(s-1)|v|^{-s-1}(v.f)^2. From |v|^{-b} = Gam(b/2)^{-1}int_0^infinity lam^{b/2}e^{-lam|v|^2}dlam/lam and (s-1)/Gam((s+1)/2) = 2/Gam((s-1)/2)
J(v) = Gam((s-1)/2)^{-1}int_0^infinity lam^{(s-1)/2}[1-2lam(v.f)^2]e^{-lam|v|^2}dlam/lam, and [1-2lam(v.f)^2]e^{-lam|v|^2} = -(2lam)^{-1}d_f^2e^{-lam|v|^2} is a positive definite function of v. Let J^> be the part of the integral over lam >= r_0^{-2}. So int int J^>dnu dnu >= 0. For |v| <= r_0, |J-J^>| <= Cint_0^{r_0^{-2}}lam^{(s-1)/2}dlam/lam = Cr_0^{1-s}; for |v| > r_0, |J^>| <= Cr_0^{1-s}e^{-|v|^2/(4r_0^2)}. QED

**The field.** For rho_0 > 0 let om(x) = (|x|^2+rho_0^2)^{1/2}, X(x) = om(x)^{-gam}x, and for a finite measure nu with compact support and finite energy int p_nu dnu
B(nu) = (1/2)int int b(x,x')dnu dnu, b(x,x') = K(x-x').(X(x)-X(x')).
|X| <= om^{1-gam}, DX = om^{-gam}(I-gam_x hat x hat x^T), gam_x = gam|x|^2/om^2 in [0,gam], |D^2X| <= Com^{-gam-1}. Put rho_j = 2^jrho_0, j >= 0, and for tau in (0,1/8]
M_tau(nu;rho) = int int_{B(0,4rho)^2}max(|x-x'|,tau rho)^{1-s}dnu(x)dnu(x').

**Lemma 2.2.** There are c = c(d,s) > 0, tau = tau(d,s,del) and C_del such that for all rho_0 > 0 and all nu as above
B(nu) >= c del int om^{-gam}p_nu dnu-C_del sum_{j>=0}rho_j^{-gam}M_tau(nu;rho_j).
Proof. Let A_0 = {om <= 2rho_0}, A_i = {2^irho_0 < om <= 2^{i+1}rho_0}, m_i = nu(A_i), a_i^2 = rho_i^{1-s-gam}m_i^2 <= Crho_i^{-gam}M_tau(nu;rho_i).
*(a) Distant pairs, om(x') >= 4om(x).* Here -K(x-x').X(x') >= 0 since |x| < |x'|, and |K(x-x').X(x)| <= C|x'|^{-s}om(x)^{1-gam}. So they contribute at least -C sum_{i<j}rho_j^{-s}rho_i^{1-gam}m_im_j = -C sum_{i<j}2^{-(j-i)(1+del)}a_ia_j >= -C sum a_i^2, because (s+1-gam)/2 = 1+del.
*(b) Pairs with om(x)/4 < om(x') < 4om(x), |x-x'| > tau om(x)/2:* |b| <= Com^{-gam}|x-x'|^{1-s}, so they contribute at least -C sum rho_i^{-gam}M_tau(nu;rho_i).
*(c) Close pairs.* Let kap in (0,1/16], and let chi_i >= 0 be smooth functions with sum chi_i^2 = 1, supp chi_i in B(x_i,kap om(x_i)), |grad chi_i| <= C/(kap om(x_i)), with bounded overlap (om is 1-Lipschitz). Let r_i = tau om(x_i), tau <= kap^2. For x, x' in supp chi_i, |v| <= 2r_i
b(x,x') = |v|^{-s-1}v^TDX(x_i)v+O((kap+tau)om^{-gam}|v|^{1-s}), sum_i chi_i(x)chi_i(x') = 1-(1/2)sum_i(chi_i(x)-chi_i(x'))^2 = 1+O(tau^2/kap^2) (|v| <= 2tau om).
With gam_i = gam_{x_i}, f_i = hat x_i: v^TDX(x_i)v = om(x_i)^{-gam}{(1-gam_i/(s-1))|v|^2+(gam_i/(s-1))[|v|^2-(s-1)(v.f_i)^2]}, and 1-gam_i/(s-1) >= 2del/(s-1). Apply 2.1 to chi_inu with r_0 = r_i. The sum of the exponential terms, and the pairs with |v| between (1-4kap)tau om(x) and (1+4kap)tau om(x), for which the condition |v| <= r_i depends on i, are bounded by C_{del,kap,tau}sum_jrho_j^{-gam}M_tau(nu;rho_j). So the pairs with |x-x'| <= tau om(x) contribute at least
{2del/(s-1)-C(kap+tau+tau^2/kap^2)}(1/2)int om^{-gam}p_{close}dnu-C sum_jrho_j^{-gam}M_tau(nu;rho_j), p_{close}(x) = int_{|x-x'|<=tau om(x)}|x-x'|^{1-s}dnu(x').
Choose kap = c_1del, tau = kap^2 with a small c_1 = c_1(d,s): the brace is >= del/(s-1).
*(d)* Finally int om^{-gam}(p_nu-p_{close})dnu <= C_del sum_jrho_j^{-gam}M_tau(nu;rho_j): for comparable om this is clear, and the distant pairs give <= C sum_{i<j}(rho_i^{-gam}+rho_j^{-gam})rho_j^{1-s}m_im_j <= C sum_{i<=j}2^{-(j-i)del}a_ia_j <= C_del sum a_i^2, since (s-1-gam)/2 = del. QED

## 3. The one-centre form for measures close to a k-plane, every d

k = floor(s)+1, so k-1 <= s < k.

**Lemma 3.1.** Let sig be a finite measure on R^k with compact support and finite energy, rho_0 > 0, om(x) = (|x|^2+rho_0^2)^{1/2}. Then
(1/2)int int K(x-x').(om(x)^{-gam}x-om(x')^{-gam}x')dsig dsig >= (del/(2(s-1)))int om^{-gam}p_sig dsig.
Proof. Embed R^k in R^{k+1} as the hyperplane of height rho_0; then om(x) = |(x,rho_0)| and the last component of the field |z|^{-gam}z does not contribute. So let sig be a measure on R^{k'}, k' = k+1, with compact support outside 0, and rho_0 = 0. By approximation ([R2, 2.2(c)]) let sig have a density in C_c^infinity(R^{k'} minus {0}). The computation in [R2, 2.2(a)] (dimension k', s < k'-1), with the field |x|^{-gam}x and the line Re z = m := (s-1+gam)/2 = s-1-del in (0,s-1), where no shift is needed, gives with the same c_0, G_l, H_{lm}
form = (c_0/(2pi(s-1)))sum int Re[(del-i xi)G_l(m+i xi)]|H_{lm}(m+i xi)|^2dxi, int|x|^{-gam}p_sig dsig = (c_0/(2pi))sum int Re[G_l(m+i xi)]|H_{lm}(m+i xi)|^2dxi.
So it is enough to show Re[(del-i xi)G_l(m+i xi)] >= (del/2)|G_l(m+i xi)| for l >= 0 and xi >= 0 (G_l(conj z) = conj G_l(z)). Put a = l/2+del/2, eta = xi/2, N' = (k'-s+1)/2 in (1,3/2], M = (s-1)/2, T(x) = sum_{n>=0}eta/((x+n)^2+eta^2) (derivative of arg Gam(x+i eta)). The argument of
G_l(m+i xi) = Gam(l/2+M-del/2+i eta)Gam(a-i eta)/[Gam(a+N'-i eta)Gam(l/2+M+N'-del/2+i eta)]
is phi = int_0^{N'}[T(a+u)-T(a+M-del+u)]du. As T is decreasing and del < M: 0 <= phi <= arg(a+i eta)+(1/2)T(a+1), because int_0^1T(a+u)du = arg(a+i eta) and N' <= 3/2. Here T(a+1) <= T(1) = (pi/2)coth(pi eta)-1/(2eta) <= pi/2 and T(a+1) <= eta pi^2/6. So phi <= 3pi/4. The quantity in question is |G_l|(del cos phi+xi sin phi).
- phi <= pi/2, xi >= del: it is >= del(cos phi+sin phi)|G_l| >= del|G_l|.
- phi <= pi/2, xi < del: eta < del/2 <= a, so phi <= pi/4+del pi^2/24 <= pi/3 (del <= 1/3), and it is >= (del/2)|G_l|.
- phi > pi/2: then arctan(a/eta) < (1/2)T(a+1), so eta >= 1 or a/eta < tan(eta pi^2/12) < 1.2eta; as a >= del/2, eta > (del/2.4)^{1/2} >= del. So xi >= 2del, sin phi and |cos phi| compare as sin phi >= 2^{-1/2} >= |cos phi|, and the quantity is >= 2^{-1/2}(xi-del)|G_l| >= 2^{-1/2}del|G_l|. QED

**Lemma 3.2 (flat measures).** Let R^d = L+N, dim L = k, x = x_L+x_N. There are b_0 = b_0(d,s,del) > 0 and c > 0 such that, with the field X of Section 2,
B(nu) >= c del int om^{-gam}p_nu dnu
for every rho_0 > 0 and every finite measure nu with compact support, finite energy and supp nu in {|x_N| <= b_0rho_0}.
Proof. Let w = b_0rho_0, let del_1 in (0,1/64], w <= del_1rho_0, and let sig be the measure on L = R^k with the density z -> int psi_{del_1om(x)}(z-x_L)dnu(x), psi_h = h^{-k}psi(./h), psi >= 0 a smooth radial bump function on the unit ball with integral 1. By 3.1 B_L(sig) >= (del/(2(s-1)))int om^{-gam}p_sig dsig >= 0, B_L the form of 3.1. B_L(sig) = (1/2)int int b^~dnu dnu, where b^~(x,x') is the mean of b_L(z,z') = K(z-z').(X(z)-X(z')) over |z-x_L| <= del_1om(x), |z'-x'_L| <= del_1om(x') (with the weights psi). Let h = del_1^{1/2}.
*(i) |x-x'| >= h max(om(x),om(x')) =: h om_*, om comparable.* All positions move by at most 2del_1om_*, so b^~ = b+O(h om_*^{-gam}|x-x'|^{1-s}) (constants independent of del_1).
*(ii) om(x') >= 4om(x).* In the same way |b^~-b| <= Cdel_1(om(x')^{1-s-gam}+om(x')^{-s}om(x)^{1-gam}), which sums up to <= Cdel_1sum_{i<j}[2^{-(j-i)(s-1+gam)/2}+2^{-(j-i)(1+del)}]a_ia_j <= Cdel_1int om^{-gam}p_nu dnu (a_i as in 2.2, a_i^2 <= Cint_{A_i}om^{-gam}p_nu dnu).
*(iii) |x-x'| < h om_*.* Then |b^~| <= Com^{-gam}max(|x-x'|,del_1om)^{1-s}, because |x_L-x'_L| >= |x-x'|-2w and s-1 < k.
*(iv) Collecting.* Let U(xi) = int om(x)^{-gam}(xi om(x))^{1-s}nu(B(x,xi om(x)))dnu(x), 0 < xi <= 1, and W_h = sum_{h^2<=2^{-i}<=h}U(2^{1-i})+sum_{n>=0}exp(-c4^n)U(min(1,2^nh)). The pairs in (iii) contribute at most CW_h to |B_L(sig)|. By part (c) of the proof of 2.2 with tau = h and kap = c_1del, h <= kap^2, the pairs with |x-x'| < h om_* contribute to B(nu) at least (del/(2(s-1)))int om^{-gam}p_{close}dnu-CW_h, where now p_{close} belongs to |x-x'| < h om and C does not depend on h (the exponential terms and the pairs with |v| ~ h om are bounded by CW_h). With (i), (ii)
B(nu) >= B_L(sig)+(del/(2(s-1)))int om^{-gam}p_{close}dnu-CW_h-Ch int om^{-gam}p_nu dnu.
Finally int om^{-gam}p_sig dsig >= c int om^{-gam}(p_nu-p_{close})dnu, since for the pairs in (i), (ii) all positions z, z' have comparable values of om and |z-z'|. So
(3.1) B(nu) >= c_2del int om^{-gam}p_nu dnu-CW_h-Ch int om^{-gam}p_nu dnu, c_2 = c_2(d,s).
*(v) Choice of h.* Let h_1 = c_3del^2 with a small c_3 = c_3(d,s), h_{l+1} = h_l^3, l < n. The dyadic numbers in [h_l^2,h_l] are different for different l, and sum_{i>=0}U(2^{-i}) <= Cint om^{-gam}p_nu dnu. So sum_{l<=n}W_{h_l} <= C_4int om^{-gam}p_nu dnu, and for n = n(d,s,del) large there is l with CW_{h_l} <= (c_2del/4)int om^{-gam}p_nu dnu. Take h = h_l, del_1 = h^2. All this is allowed if w = b_0rho_0 with b_0 := h_n^2. (3.1) gives the lemma. QED

*Remark.* In 2.2 the pairs at comparable distances are estimated by absolute values; this is unavoidable in high dimension (there the form may be negative). Lemma 3.2 says that they cause no harm if the measure is close to a k-plane on the scales >= rho_0. Nothing is assumed there about the structure of nu on small scales.

## 4. The inequality at a centre y, and typical centres

For y in E, |y| <= T/64 put
u(y,rho) = rho^{1-s}mu(B(y,rho)), W(y,rho) = int_{B(y,rho)}p dmu, en(y,rho) = rho^{1-s}W(y,rho), U(y,R) = sum_{R<=2^i<=T/4}u(y,2^i),
M(y,rho) = int int_{B(y,4rho)^2}max(|x-x'|,tau rho)^{1-s}dmu dmu (tau = tau(d,s,del) from 2.2).
Elementary: sum_{2^i<=T/16}u(x,2^i) <= Cp(x) <= C'{rho+sum_{rho<=2^i<=T/4}u(x,2^i)} for 0 < rho < T/16 (theta <= 1); u(y,rho)^2 <= Cen(y,rho); M(y,rho) <= W(y,4rho); en(y,rho) <= 2^{s-1}en(y,2rho).

**Lemma 4.1.** Let y in E, |y| <= T/64, 0 < rho_0 <= R/8, R <= T/2^{12}, rho_j = 2^jrho_0, and
V(y,R) = en(y,4R)+U(y,R)^2+((|q|+a|y|)R)^2+(aR^2)^2. Then
(4.1) sum_{rho_j<=R}(rho_j/R)^{2del}en(y,rho_j) <= C_del{sum_{rho_j<=2R}(rho_j/R)^{2del}rho_j^{1-s}M(y,rho_j)+V(y,R)}.
If all x in E cap B(y,2R) satisfy |(x-y)_N| <= b_0rho_0, where N is the orthogonal complement of a k-dimensional subspace, then (4.1) holds without the first sum on the right side.
Proof. Let y = 0 in the notation (translation), chi(x) = chi_0(x/R) the cut-off of [R2, Section 3], nu = chi mu, X the field of Section 2. As in [R2, Section 3], from chi chi'(X-X') = chi^2X-chi'^2X'-(chi-chi')(chi X+chi'X') and the local equation in B(y,4R) with the constant vector Q = Q_{y,R},
B(nu) <= (|Q|+CD_y(R)+CR^{-1}u(y,4R))int_{B(y,2R)}|X|dmu+CR^{-gam}W(y,2R), D_y(R) = sum_{i>=0}2^{-i}theta(y,2^iR)
(terms (i), (ii) there; X is Lipschitz, so no inner cut-off is needed). By [R2, 4.1(3)] and (4.2) there, |Q|R+D_y(R)R+u(y,4R) <= C{(|q|+a|y|)R+U(y,R)+aR^2} =: CH. Next, |X| <= om^{1-gam}, 1-gam+(s-1) = 1+2del, so with S_nu := int om^{-gam}p_nu dnu
int_{B(y,2R)}|X|dmu <= C sum_{rho_j<=2R}rho_j^{1+2del}u(y,2rho_j) <= C_delR^{1+del}(sum_{rho_j<=R/4}rho_j^{2del}u(y,2rho_j)^2)^{1/2}+CR^{1+2del}U(y,R) <= C_delR^{1+del}S_nu^{1/2}+CR^{1+2del}U(y,R),
because u(y,2rho_j)^2 <= Crho_j^{1-s}int_{B(y,2rho_j)}p_nu dnu, rho_j^{2del+1-s} = rho_j^{-gam}, and sum_jrho_j^{-gam}int_{B(y,2rho_j)}p_nu dnu <= C_delS_nu (gam > 0). So by 2.2 (respectively 3.2), after absorption of S_nu^{1/2}H,
S_nu <= C_del{sum_jrho_j^{-gam}M_tau(nu;rho_j)+R^{2del}H^2+R^{-gam}W(y,2R)}, without the sum in the flat case.
For rho_j <= 2R, M_tau(nu;rho_j) <= M(y,rho_j); the terms with rho_j > 2R sum up to <= C_delR^{-gam}R^{s-1}u(y,2R)^2 <= C_delR^{2del}H^2. Finally for x in B(y,R/2), p(x) <= p_nu(x)+CU(y,R), hence for rho <= R/2
en(y,rho) <= rho^{1-s}int_{B(y,rho)}p_nu dnu+CU(y,R)u(y,rho) <= C{rho^{1-s}int_{B(y,rho)}p_nu dnu+U(y,R)^2}.
Multiply by (rho_j/R)^{2del} and sum; for R/2 < rho_j <= R use en(y,rho_j) <= Cen(y,4R). QED

**Proposition 4.2 (typical centres).** There are n_0 = n_0(d,s,del) and C_del with the following property. Let f >= 0 be a bounded Borel function with compact support in B(0,T/64), let 0 < rho_min < R_* <= T/2^{20}, and let Y be the set of all y in E with f(y) > 0 and f(y)/2 <= f(x) <= 2f(y) for all x in E cap B(y,40R_*). Then there is G in Y with int_{Y minus G}f p dmu <= (1/4)int f p dmu such that for all y in G
(4.2) p(y)^2 <= (C_del log(T/rho_min))^{8n_0+8}(R_*/rho_min)^{2del}Z(y)+Crho_min^2, Z(y) := en(y,64R_*)+U(y,R_*)^2+((|q|+a|y|)R_*)^2+(aR_*^2)^2.
Proof. Let rho_j = 2^{-j}R_*, 0 <= j <= J, rho_J >= rho_min > rho_J/2, kap in (0,1] and call j *bad* for y if M(y,rho_j) > kap W(y,20rho_j).
*Few bad scales.* By definition M(y,rho_j) <= C int_{B(y,4rho_j)}G_jdmu, G_j(x) = sum{u(x,2^i) : tau rho_j/2 <= 2^i <= 16rho_j}, and sum_jG_j <= C_tau p. For fixed j choose by Vitali's covering lemma points y_i in Y, for which j is bad, such that the balls B(y_i,4rho_j) are disjoint and the balls B(y_i,20rho_j) cover all such points. Then
int_{y in Y, j bad}f p dmu <= sum_i2f(y_i)W(y_i,20rho_j) <= (2/kap)sum_if(y_i)M(y_i,rho_j) <= (C/kap)sum_i int_{B(y_i,4rho_j)}f G_jdmu <= (C/kap)int f G_jdmu.
Sum over j: the integral over Y of (number of bad j) with respect to f p dmu is <= (C_tau/kap)int f p dmu. So with n_0 = 4C_tau/kap, at most 1/4 of int f p dmu lies on points y in Y with more than n_0 bad scales. Let G be the set of the other points of Y.
*Runs of good scales.* Let y in G and let all j in [j_1,j_2] be good for y; R := rho_{j_1}. In (4.1) with rho_0 := rho_{j_2} the terms of the first sum on the right with rho_j <= R are <= kap(rho_j/R)^{2del}rho_j^{1-s}W(y,20rho_j) <= Ckap(rho_j/R)^{2del}en(y,32rho_j); those with 32rho_j <= R are together <= C_5kap times the left side of (4.1), the others, and the term rho_j = 2R, are <= Cen(y,64R). Choose kap = kap(d,s,del) with C_delC_5kap <= 1/2. Then
(4.3) en(y,rho) <= C_del(R/rho)^{2del}{en(y,64R)+V(y,R)}, rho_{j_2} <= rho <= R. (If j_2-j_1 < 3 this is trivial.)
*From R_* down to rho_min.* Let Z(R) = sup_{R<=rho<=64R_*}en(y,rho)+U(y,R_*)^2+((|q|+a|y|)R_*)^2+(aR_*^2)^2. As u(y,rho)^2 <= Cen(y,rho), U(y,R)^2 <= C log^2(T/rho_min)Z(R), so the right side of (4.3) is <= C_del(R/rho)^{2del}log^2(T/rho_min)Z(R). Hence Z(rho_{j_2}) <= C_del log^2(T/rho_min)(rho_{j_1}/rho_{j_2})^{2del}Z(rho_{j_1}) for a run of good scales, and Z(rho_j) <= 2^{s-1}Z(rho_{j-1}) for a bad scale. There are <= n_0 bad scales and <= n_0+1 runs. So Z(rho_min) <= (C_del log(T/rho_min))^{4n_0+4}(R_*/rho_min)^{2del}Z(R_*), Z(R_*) <= CZ(y). Finally p(y) <= C{rho_min+log(T/rho_min)Z(rho_min)^{1/2}+U(y,R_*)}. QED

*Remark.* The point of 4.2 is that the energy of the pairs at distance ~ rho, summed over all scales rho, is bounded by int f p dmu. So for a typical point y (typical with respect to the energy f p dmu) almost all scales carry only a small part of the energy of the ball, and the term M(y,rho), which has no sign in high dimension, can be absorbed. Exceptional centres (dense hierarchical structures around single points) cannot be excluded in this way, and they are not needed.

## 5. Proof of Theorem A

t < T^{1-eps_0}, T large; t -> infinity, M >= c, a r^2 >= at^2 = Mt^{1-s} >= cT^{1-s} for r >= t ([R2, Section 4]). Let 0 < eps < eps_0/4, and choose del so small (depending on s, eps) that del(2s+1) <= eps/200; then tau, kap, n_0 of Section 4 are fixed numbers, and powers of log T with exponents depending on n_0 are <= T^{eps/1000}. For x_0 in R^d, varrho > 0 let
f_{x_0,varrho}(x) = (1-|x-x_0|^2/varrho^2)_+^{Lam}, Lam = Lam(C_3,eps,s) a large number, chosen below.
For T^{eps}t <= r <= T^{1-eps/2} let P(r) be the supremum of int f p dmu/int f dmu over all f = f_{x_0,varrho} with |x_0| <= 2r, T^{-eps/8}r <= varrho <= r, mu(B(x_0,varrho/2)) >= T^{-C_3}. The pair (0,r) is admissible, and P(r) <= sup p <= CT.
**5.1. The vector q.** Let rho_{(i)} = 4^iT^{-eps/16}r, and let i >= 0 be the first index with mu(B(0,4rho_{(i)})) <= T^{eps/32}mu(B(0,rho_{(i)})). As c <= mu(B(0,rho_{(i)})) <= T^s, i <= C(s,eps); so rho := rho_{(i)} <= T^{-eps/32}r. Use [G, (5.4)] with a cut-off function times a unit vector (1 on B(0,rho), 0 off B(0,2rho)):
|q|mu(B(0,rho)) <= C{rho^{-1}int_{B(0,2rho)}p dmu+(Mrho^{-s}+a rho)mu(B(0,2rho))}, and int_{B(0,2rho)}p dmu <= Cint f_{0,4rho}p dmu <= CP(r)mu(B(0,4rho)).
Since rho >= T^{-eps/16}r >= t, Mrho^{-s} <= at. Hence
(5.1) |q| <= CT^{eps/32}{T^{eps/16}P(r)/r+a r}.
**5.2. Recursion.** Let f = f_{x_0,varrho} be admissible for r. Apply 4.2 with R_* = T^{-eps/4}r (>= t) and rho_min = T^{-2s}. For g = 1-|x-x_0|^2/varrho^2 we have |grad g| <= 2/varrho, so all y in E with g(y) >= C_{Lam}T^{-eps/8} belong to Y. On the other points of the support f <= (C_{Lam}T^{-eps/8})^{Lam}, so they contribute to int f p dmu at most C'T^{-Lam eps/8+s+1}, while int f dmu >= (3/4)^{Lam}T^{-C_3}. Choose Lam so large that this is <= T^{-1}a r^2int f dmu for large T. For y in G we estimate Z(y) in (4.2). |y| <= 3r.
- en(y,64R_*) <= CR_*^{1-s}int_{B(0,4r)}p dmu <= CR_*^{1-s}int f_{0,8r}p dmu <= CMR_*^{1-s}P(8r) <= Ca t^2P(8r);
- U(y,R_*) <= CMR_*^{1-s} <= Ca t^2; (a|y|+aR_*)R_* <= CT^{-eps/4}a r^2; |q|R_* <= CT^{-eps/8}(P(r)+a r^2) by (5.1).
As a t^2 <= T^{-2eps}a r^2, Z(y)^{1/2} <= T^{-eps/9}{P(r)+P(8r)+a r^2}, and by (4.2) and the choice of del, p(y) <= T^{-eps/10}{P(r)+P(8r)+a r^2} for y in G. So
int f p dmu <= {T^{-eps/10}(P(r)+P(8r)+a r^2)+T^{-1}a r^2}int f dmu+(1/4)int f p dmu.
Take the supremum over f: P(r) <= T^{-eps/11}(P(8r)+a r^2) for large T, T^{eps}t <= r <= T^{1-eps/2}/8.
**5.3. Iteration.** Let r <= T^{1-eps} and let J be an integer with J eps/11 >= s+2. Then 8^Jr <= T^{1-eps/2}/8 for large T, and P(r) <= sum_{j<J}T^{-(j+1)eps/11}64^ja r^2+T^{-J eps/11}CT <= T^{-eps/12}a r^2. So
(5.2) int f_{x_0,varrho}p dmu <= T^{-eps/12}a r^2int f_{x_0,varrho}dmu for all admissible (x_0,varrho), T^{eps}t <= r <= T^{1-eps}, and |q| <= T^{2eps}a t
(the last bound is (5.1) with r = T^{eps}t). As f_{x_0,varrho} >= c on B(x_0,varrho/2), this proves Theorem A. QED

## 6. Proof of Theorem B

We follow [G, Section 6]; only the places where a bound of p at single points was used are changed. *Parameters:* eps_0; then eps_1 > 0 with s eps_1 <= (s-1)eps_0/2, eps_1 <= eps_0/4, T_1 = T^{1-eps_1}; eps_2 > 0 small, t_+ = T^{eps_2}t; then eps_7 = eps_2/(16s), eps = eps_7/16 (for Theorem A), del << eps_7; C_3, Lam large. th_0 = 2^{-19}, th_2 = th_0^2/16.
**6.1. Splitting.** As in [G, 6.1] with p = k+1 <= d: tr_P **A** >= (k-s)a > 0 for dim P = k+1. Choose eta <= eta_* = eta_*(d,s) (fixed in 6.4) such that no eigenvalue of **A** lies in [eta^2a,eta a); N = span of the eigenvectors with alpha >= eta a, L_0 = its complement, dim L_0 <= k; b in N, (q+**A**x)_N = **A**(x_N-b); |b| <= C_eta T^{2eps}t by (5.2). Y(r) = sup{|x_N-b| : x in E, |x| <= r}.
**6.2. Rough localization.** *For every eta' in (0,1), all large T and t_+ <= r <= T_1: Y(r) <= eta'r.* Proof of [G, 6.2] with the following change. Let p_0 in E, |p_0| <= r, |p_{0,N}-b| > eta'r, varrho = eta eta'r/8, E_0 = eta eta'a r/4, so that n.(q+F) >= E_0 on B(p_0,varrho). Let varrho_i = 4^{-i}varrho, 0 <= i <= I, I a constant. If mu(B(p_0,varrho_{i+1})) >= T^{-C_3}, then [G, (5.4)] with X = f'n, f' = 1 on B(p_0,varrho_{i+1}), f' = 0 off B(p_0,2varrho_{i+1}), and (5.2) for f_{p_0,4varrho_{i+1}} give
E_0mu(B(p_0,varrho_{i+1})) <= C_I{r^{-1}T^{-eps/12}a r^2+Mr^{-s}}mu(B(p_0,varrho_i)), so mu(B(p_0,varrho_{i+1})) <= T^{-eps/13}mu(B(p_0,varrho_i)).
So mu(B(p_0,varrho_I)) <= T^{-Lam_0} for every given Lam_0, if I and C_3 are large. The charges outside B(p_0,varrho_I) have on B(p_0,varrho_I/2) a field <= C_IMr^{-s} = C_Ia r(t/r)^{s+1} <= E_0/2, and [G, Lemma 6.1] gives mu(B(p_0,varrho_I/4)) = 0, a contradiction. QED
**6.3. The touching identity.** Let t_+ <= r <= T_1/2, w = Y(2r), Y^* = sup_{2r<=rho<=T_1}(2r/rho)^2Y(rho) >= w; w, |b| <= r/8 by 6.2. S = E cap {|x| <= 2r}, l = 2^7w^2r^{-6}, Psi(x) = |x_N-b|^2-l|x_L|^6; so Psi < 0 on S cap {|x| >= r}. For a non-decreasing Lipschitz function g >= 0 with g = 0 on (-infinity,0] put f = g(Psi) for |x| < r, f = 0 for |x| >= r. The computation in [G, 6.3, (i)-(iii)] gives
(6.1) int f{2eta a|x_N-b|^2-C_2w^2(eta^2a+|q|/r)-Ca[(Y^*)^2(t/r)^{s+1}+w r^2/T]}dmu <= Cw^2r^{-2}int f p dmu.
(There g(Psi) = (Psi-c)_+; only the monotonicity of g is used. The right side bounds the pairs in B(0,2r)^2.) Here |q|/(a r) <= T^{2eps-eps_2} by (5.2).
**6.4. Tiny masses.** Let m = max_S Psi, r' = 2^{-8}r, and let c_0 be the supremum of all c >= 0 with mu(S cap {Psi > c}) >= T^{-C_3} (c_0 = 0 if there is none). *Claim: either Y(r') <= T^{-c}Y^*+C_eta r^2/T, or m <= c_0+th_2w^2.*
Proof. Let m > c_0+th_2w^2. Take c in (c_0+(3/4)th_2w^2,m), g(u) = (u-c)_+, O = S cap {Psi > c_0+(1/2)th_2w^2}; mu(O) <= T^{-C_3}. We estimate the pairs in S x S more precisely. By convexity ([G, 6.3(i)]), for x, y in S
(x-y).grad Psi(x) >= Psi(x)-Psi(y)-Cw^2r^{-2}|x-y|^2.
If f(x) > 0 and y in S minus O, then f(y) = 0 and Psi(x)-Psi(y) >= th_2w^2/4, so the pair contributes a negative amount only if |x-y| >= c(th_2)^{1/2}r; these pairs contribute at least -Cw^2r^{-2}Mr^{1-s}int f dmu = -Caw^2(t/r)^{s+1}int f dmu. The pairs in O x O contribute at least -Cw^2r^{-2}int f p_Odmu, p_O(x) = int_O|x-y|^{1-s}dmu(y) <= Cmu(O)^{1/s} <= CT^{-C_3/s}, because theta <= 1. So in (6.1) the right side may be replaced by C{(t/r)^{s+1}+T^{-1}}aw^2int f dmu (C_3 large). Hence there is x in S with Psi(x) >= c, so |x_N-b|^2 >= (3/4)th_2w^2, for which the brace in (6.1) is <= T^{-c}aw^2:
(3/2)eta th_2w^2 <= C_2eta^2w^2+T^{-c}(Y^*)^2+Cw r^2/T.
If eta_* is so small that C_2eta_* <= th_2/2, then w^2 <= C_eta{T^{-c}(Y^*)^2+w r^2/T}, so Y(r') <= w <= T^{-c/3}Y^*+C_eta r^2/T. QED
**6.5. The mean potential for touching weights.** *Suppose w >= r^2/T, m <= c_0+th_2w^2 and Y(r') >= th_0w. Then c_0 >= th_0^2w^2/2, and for g(u) = (u-c_0/2)_+^{Lam}, f = g(Psi) (Lam = Lam(C_3,eps_7,s) large)*
(6.2) int f p dmu <= T^{-eps_7/5}a r^2int f dmu.
Proof. There is x_1 in S, |x_1| <= r', with |x_{1,N}-b| = Y(r'); Psi(x_1) >= Y(r')^2-2^{7-48}w^2 >= (7/8)Y(r')^2. So c_0 >= (7/8-1/16)th_0^2w^2. By convexity |x_N-b| <= w on segments between points of S; hence |Psi(x)-Psi(y)| <= C_6w|x-y| for x, y in S. By the definition of c_0, int f dmu >= (c_0/4)^{Lam}T^{-C_3} >= cw^{2Lam}T^{-C_3}.
We apply 4.2 with R_* = T^{-eps_7}min(w,r) = T^{-eps_7}w, rho_min = T^{-2s}. (w >= r^2/T >= t^2/T >= T^{-1}, since t^{s+1} >= cT.) If y in E, f(y) > 0 and Psi(y)-c_0/2 >= 160Lam C_6wR_*, then y in Y, because for x in E cap B(y,40R_*) the quotient f(x)/f(y) lies between (1-1/(4Lam))^{Lam} and (1+1/(4Lam))^{Lam}. For the other y, f(y) <= (C T^{-eps_7}w^2)^{Lam}; they contribute at most C'T^{-Lam eps_7}w^{2Lam}T^{s+1}, which is <= T^{-1}a r^2int f dmu for large Lam. For y in G we estimate Z(y); |y| < r. First (|q|+a|y|+aR_*)R_* <= CT^{-eps_7}a r^2. By (5.2) with f_{0,4r},
W_0 := int_{B(0,2r)}p dmu <= CM a r^2.
*Case I: w >= T^{-eps_7}t.* Then R_* >= T^{-2eps_7}t, MR_*^{1-s} <= T^{2s eps_7}a t^2, so en(y,64R_*) <= CR_*^{1-s}W_0 <= T^{2s eps_7}(t/r)^2(a r^2)^2C and U(y,R_*) <= CMR_*^{1-s} <= CT^{2s eps_7}(t/r)^2a r^2. As t/r <= T^{-eps_2} = T^{-16s eps_7}, Z(y)^{1/2} <= T^{-eps_7/2}a r^2.
*Case II: w < T^{-eps_7}t.* All x in S satisfy |(x-y)_N| <= 2w. As dim N >= d-k, we may replace N here by a subspace whose complement has dimension k. So the flat case of 4.1 applies with rho_0 = 2w/b_0 and R = t (8rho_0 <= t for large T; B(y,2t) is contained in B(0,2r)): with
V(y,t) = en(y,4t)+U(y,t)^2+((|q|+a|y|)t)^2+(a t^2)^2 <= C{t^{1-s}W_0+(a t^2)^2+(a r t)^2} <= C(t/r)(a r^2)^2 <= CT^{-eps_2}(a r^2)^2
we get en(y,rho) <= C_del(t/rho)^{2del}V(y,t) <= T^{-eps_2/2}(a r^2)^2 for rho_0 <= rho <= t. Hence en(y,64R_*) <= (rho_0/(64R_*))^{s-1}en(y,rho_0) <= T^{s eps_7-eps_2/2}(a r^2)^2, the same bound holds for en(y,rho), R_* <= rho <= rho_0, and U(y,R_*) <= U(y,t)+Clog T sup_{R_*<=rho<=t}en(y,rho)^{1/2} <= T^{s eps_7-eps_2/4}a r^2. As eps_2 = 16s eps_7, again Z(y)^{1/2} <= T^{-eps_7/2}a r^2.
In both cases (4.2) and the choice of del give p(y) <= T^{-eps_7/4}a r^2 for all y in G, and
int f p dmu <= {T^{-eps_7/4}+T^{-1}}a r^2int f dmu+(1/4)int f p dmu. QED
**6.6. Conclusion.** *For t_+ <= r <= T_1/2 and large T: Y(2^{-8}r) <= th_0Y^*+C_eta r^2/T.*
Proof. We may assume w >= r^2/T, Y(r') >= th_0w, and, by 6.4, m <= c_0+th_2w^2. So (6.2) holds, and in (6.1) with f from 6.5 the right side is <= CT^{-eps_7/5}aw^2int f dmu. So there is x in S with Psi(x) >= c_0/2, hence |x_N-b|^2 >= th_0^2w^2/4, for which the brace is <= CT^{-eps_7/5}aw^2:
eta th_0^2w^2/2 <= C_2eta^2w^2+T^{-c}(Y^*)^2+Cw r^2/T.
With C_2eta_* <= th_0^2/8 (this fixes eta_*, together with the condition in 6.4) w^2 <= C_eta{T^{-c}(Y^*)^2+w r^2/T}, and Y(r') <= w <= T^{-c/3}Y^*+C_eta r^2/T. QED
*Iteration* as in [G, 6.3(iv)] (th_0 = (1/2)4^{-9}): Y(r) <= CT^{eps_1-1}r^2 for t_+ <= r <= T_1. As 0 in E, |b| <= Y(t_+). So Theorem B holds with P = b+L_0. (For t <= r <= t_+ use Y(r) <= Y(t_+).) QED

## 7. Remarks

1. *What is new.* In [G, 6.3] and [R2] a bound of p at every point of the cluster was used. In high dimension it may fail at exceptional points. The touching argument needs only the mean value of p with respect to f dmu, and this is available in all dimensions (Section 4): for typical points the energy sits, at almost every scale, in pairs that are much closer than the distance to the centre, and for such pairs the one-centre form is positive by an identity (2.1) that does not see the dimension.
2. *Where the dimension k enters.* In 6.5, Case II, the measure is already flat on the scales between w and t, and there the form of R^k is used (3.2). No condition on (s,d) appears.
3. *What remains for Question 10.4 outside (C).* After the thinness one needs estimates without loss of powers of T on the flat scales (mean estimate, small gain, compactness, Liouville theorem on R^k), and a bound of the growth of theta(0,.) below the scale t^2/T. This is the subject of the next report (constructor_R5.md).

## 8. Steps an auditor should attack

1. Lemma 2.1 (sign of the Gaussian kernels) and part (c) of 2.2: freezing of DX, the partition of unity, the exponential terms.
2. Lemma 3.1: the argument phi <= 3pi/4 and the three cases. Lemma 3.2: (iii) (here |x_N| <= w <= del_1rho_0 is used) and the pigeonhole over h_l: the constants in (3.1) must not depend on h.
3. Lemma 4.1: replacement of p_nu by p (the term U(y,R)); the flat case uses only points of B(y,2R).
4. Proposition 4.2: the covering argument (f is comparable on B(y,20rho_j)), the count of runs, and that kap, n_0 do not depend on T.
5. Section 5: 0 < del << eps; the recursion for P(r); q.
6. 6.4: pairs between O and its complement; 6.5: the lower bound for int f dmu; Case II.
