Curated by Paata Ivanisvili

# Blind reconstruction, N129, constructor C, third text

| claim | verdict | level |
|---|---|---|
| Claim 1 (absolute constant) | PROVED WITH CHANGES: constant 20 instead of 9 | 1 |
| Claim 3 | PROVED (with a smaller L) | 1 |
| Claim 2 | PROVED (as stated; the same proof gives gaps <= 0.95) | 1 |
| Claim 4 | PROVED | 1 |

Input: blind_inputs/n129_C3_blind_statements.md (md5 d6ee81c7cf5ec62a128939963a7ad58d). My own earlier reports on N129 (lines M and P) were written by me, so I know them; no file EX/targets/turan-*, EX/n129_* or target folder turan-* was opened for this task. Started: 30 December 2026, 06:24 Pacific.

## 0. Working notes for Claim 1 (search; NOT part of the proof, which is Section 1)

- V_m is finite: Nazarov's lemma gives |{x in J: |p| <= y|p(b)|}| <= 316|J|y^{1/m}, so avg_E log(|p(b)|/|p|) <= m log(316|J|/|E|)+m, V_m <= m(log 316+1). V_0 = 0.
- V_m <= m log C implies the claim with C: split I at a maximum point b into J_1, J_2, use the bound for both and concavity of log.
- Normalize J = [0,1], b = 0, p(0) = 1. q = p'-i sg p (sg = smallest or largest frequency) has order m-1. With h = p'/p:
  V_m - eps <= V_{m-1} + avg_E log|h-i sg| + log|E| - log|h(0)-i sg|.   (*)
  With Re h(0) = -m one of the two sg gives |h(0)-i sg| >= (m^2+S^2/4)^{1/2}. So one needs avg_E log|h-i sg| + log|E| - log|h(0)-i sg| <= log C.
- Write psi = h-i sg = R_0+g on [0,1], R_0 = sum over the zeros z_j with -r <= Re z_j <= 1+r (their number is N' <= m+S(1+2r)/(2pi)), |g| <= A. As a function of each z_j outside E the mean avg_E log(|R_0|+A) is subharmonic, so the poles may be moved into E; there Boole's identity |{|R_0|>y}| = 2N'/y gives
  avg_E log|psi| + log|E| <= 1 + int_0^1 log(2N'+A|E|s)ds <= 1 + log(2N'+A/2).
  So the constant is e(2N'+A/2)/(m^2+S^2/4)^{1/2}. For 9 one needs (2N'+A/2) <= 3.31 (m^2+S^2/4)^{1/2}. For sines with r = 1/2 the left side is about 0.9 S, the right side 1.65 S; for polynomials 2m against 3.31 m. So 9 leaves room; the point is a good bound of g.
- At a near-optimal quadruple (up to eps) also log|p(x)| <= m log max(1,x,1-x) on R (compare with the intervals [x,1], [0,x] and with a splitting of [0,1]).
- g (with sg) is holomorphic in the whole vertical strip -r < Re z < 1+r, with limits i(sg_- - sg) at +i infinity and i(sg_+ - sg) at -i infinity.
- Bound of g_h := h-R_0 (KEY): h' = -sum (z-z_k)^{-2}, so in the strip 0 <= Re z = x <= 1, by the zero counts in vertical strips,
  |g_h'(z)| <= m[(1+r-x)^{-2}+(x+r)^{-2}] + (S/2pi)[(1+r-x)^{-1}+(x+r)^{-1}].
  Value at 0: with U = log|p|, U(0) = 0, U(w)-U(0) = Re int_0^w g_h dz + sum_near log(|w-z_j|/|z_j|). Upper bounds of U at w = x_1, -x_1, i y, -i y (from the majorant m log max(1,x,1-x) and its Poisson extension + (S/2)|y|), averaged over |w| <= 1, bound Re g_h(0) and Im g_h(0) from both sides, because the average of log(|z|/|w-z|) over w in a segment is bounded above. No lower bound of |p| is needed.

## 1. Claim 1 — PROVED WITH CHANGES: constant 20 in place of 9

Order m: p in H_Lambda, p != 0, Lambda has m+1 elements. V_m = sup of log|p(b)| - avg_E log|p| - m log(|J|/|E|) over all p of order m, intervals J, end points b of J, E in J, |E| > 0. **Theorem 1.** V_m <= m log 20. 

**1.0 It is enough.** Let |p(b)| = sup_I|p|, b in the closure of I; b divides I into J_1, J_2, E_i = E cap J_i, th_i = |E_i|/|E|. Then log|p(b)| <= sum th_i[avg_{E_i}log|p| + m log(|J_i|/|E_i|) + V_m] <= avg_E log|p| + m log(|I|/|E|) + V_m (concavity of log).   (1.1)
**1.1 V_m is finite.** By Nazarov's lemma |{x in J: |p(x)| <= y|p(b)|}| <= 316|J|y^{1/m}; so avg_E log(|p(b)|/|p|) <= |E|^{-1}int_0^inf min(|E|,316|J|e^{-s/m})ds = m log(316|J|/|E|)+m. V_0 = 0.
**1.2 Spread S = 0.** p = e^{i sg x}P, P != 0 with zeros t_j, deg P <= m. log|b-t|-avg_E log|x-t| is, as a function of t, subharmonic off E, equal to -inf at b, and tends to 0 at infinity (the average is continuous in t), so it is at most its maximum on (compact) E, which is <= log|J|+log(2/|E|)+1. So the value of the functional is <= m log(2e) < m log 20.
**1.3 Induction.** Let V_{m-1} <= (m-1)log 20 and suppose V_m > m log 20. Let eps > 0 be small. Choose (p,J,b,E) with value > max(V_m-eps, m log 20). By inner regularity E is compact, b is not in E, p != 0 at max E (remove a little of E near its maximum if necessary); by reflection b < min E; J = [b,c] with c = max E and |E cap [s,c]| > 0 for s < c (discard a null set; this does not decrease the value). By 1.2 S > 0. Consider for x <= s < c, E_s = E cap [s,c], |E_s| > 0:
  Psi(x,s) = log|p(x)| - avg_{E_s}log|p| - m log((c-x)/|E_s|).
As S > 0 every frequency has multiplicity <= m, |p(x)| <= C(1+|x|)^{m-1}, so Psi -> -inf for x -> -inf (uniformly in s in compact sets); for s -> c, limsup Psi <= 0: the average tends to log|p(c)|; if x stays away from c, m log|E_s| -> -inf; if x -> c, use |E_s| <= c-x and the continuity of log|p| at c. Psi is upper semicontinuous. So its maximum Psi_0 > m log 20 > m is attained at some (x_0,s_0). If |E cap [s_0,s_0+h)| > 0 for all h > 0 and x_0 = s_0, then removing E cap [x_0,s) changes Psi by (|E cap [x_0,s)|/|E_{x_0}|)(log|p(x_0)|-avg_{E_{x_0}}log|p| - m + o(1)) (s -> x_0), which is positive because log|p(x_0)|-avg >= Psi_0 > m; a contradiction. So we may replace E by a compact E_s with x_0 < min E_s and the same value. By translation and scaling x_0 = 0, c = 1, and p(0) = 1. Then E in (0,1], x = 0 is a maximum of log|p(x)|-m log(1-x) on (-inf,min E), so
  (1.2) Re h(0) = -m, h = p'/p;  (1.3) log|p(x)| <= m log(1-x) for x <= 0.
Since the value is >= V_m-eps, comparison with the interval [0,x], x > 1, end point x, gives log|p(x)| <= m log x+eps; and (1.1) for I = [0,1] gives log|p| <= eps on [0,1]. Together
  (1.4) log|p(x)| <= eps + m log max(1,x,1-x), x real.
**1.4 Lemma (poles).** Let E in R, |E| = de in (0,1], z_1..z_N in C, A >= 0, R_0(x) = sum_j 1/(x-z_j). Then avg_E log(|R_0|+A) <= 1 + log((2N+A/2)/de) (N+A > 0).
Proof. E may be compact. J(z_1..z_N) = the left side is continuous. As a function of z_j outside E it is subharmonic: for fixed x, R_0(x) is holomorphic in z_j != x, and s -> log(e^s+A) is increasing and convex. It is bounded at infinity. So its supremum over z_j in C is a maximum over E. Moving the poles one after another we may assume that all z_j are real. Then |{x in R: |R_0(x)| > y}| = 2N/y (Boole), so int_E log(|R_0|+A) <= int_0^de log(2N/s+A)ds = de[log(1/de)+int_0^1 log(2N/s+A de)ds] and int_0^1 log(2N+A de s)ds - int_0^1 log s ds <= log(2N+A/2)+1 (Jensen, de <= 1). []
**1.5 Complex points.** Let the frequencies be in [-S/2,S/2] (factor e^{i w x}). For y > 0: log|p(iy)|, log|p(-iy)| <= eps + (S/2)y + (m/2)log((4/3)(y^2+3^{1/2}y+1)).   (1.5)
Proof. For real t: max(1,t,1-t)^2 <= (4/3)(u^2+3/4), u = |t-1/2| (for u <= 1/2 the right side is >= 1; for u >= 1/2 it is (u+1/2)^2 <= (u^2+3/4)(1+1/3), Cauchy-Schwarz). So log|p(z)e^{iSz/2}| - eps - m log((4/3)^{1/2}|z-1/2+i3^{1/2}/2|) is subharmonic in the upper half plane, <= 0 on R, and <= C log(2+|z|) (every term of p e^{iSz/2} has polynomial growth); by Phragmen–Lindelöf it is <= 0. At z = iy: |iy-1/2+i3^{1/2}/2|^2 = 1/4+(y+3^{1/2}/2)^2 = y^2+3^{1/2}y+1. The lower half plane: conj p(conj z). []
**1.6 The far part.** Let z_1..z_{N'} be the zeros of p with -2 <= Re z_j <= 2; by tool (2) N' <= m+2S/pi. R_0 = sum_j 1/(z-z_j), g = h-R_0, holomorphic in |Re z| < 2 (even beyond). h' = -sum_k(z-z_k)^{-2} (Hadamard, order 1). The zeros with 2 < Re z_k <= 2+s are at most m+Ss/2pi; so for |x| <= 1, x = Re z, partial integration of the counting function gives sum_{Re z_k>2}|z-z_k|^{-2} <= m(2-x)^{-2}+(S/2pi)(2-x)^{-1}. Together with the left side
  (1.6) |g'(z)| <= m ga_0(x)+(S/2pi)ga_1(x), ga_0 = (2-x)^{-2}+(2+x)^{-2}, ga_1 = 4/(4-x^2).
Also p(w) = prod_j((w-z_j)/(-z_j)) exp(int_0^w g dz) for |Re w| < 2, as p(0) = 1. Hence
  (1.7) Re int_0^w g dz = log|p(w)| + sum_j log(|z_j|/|w-z_j|).
For a unit vector om in C and l > 0 let w = om l x, 0 <= x <= 1: the mean over x of log(|z|/|w-z|) is <= k_1 := max_{0<v<1}[1+v log((1-v)/v)] < 1.279 for every z != 0 (it is harmonic in z off the segment and 0, -inf at 0, and 0 at infinity; so its supremum is on the segment, where it is 1+v log((1-v)/v), z = om l(1-v)).
**1.7 g(0).** Let g(0) = al+i be; |g'| is bounded by (1.6), N' <= m+0.6367S.
 w = x in [0,1]: x al <= eps + sum_j log(|z_j|/|x-z_j|) + int_0^x(x-t)|g'(t)|dt; the mean over x gives al/2 <= eps+1.279N'+0.0905m+0.1712S/2pi (half of int(1-t)^2ga_i dt = 0.0905, 0.1712).
 w = -x: in the same way with (1.3), -al/2 <= (2log 2-1)m+1.279N'+0.0905m+0.1712S/2pi. So |al| <= 3.512m+1.684S+2eps.
 w = iy, 0 <= y <= 2: Re int_0^{iy}g dz = -int_0^y Im g(it)dt; with (1.5), |g'(it)| <= m/2+S/2pi, and the means 1, 2/3 and 0.762 of y, y^2/2 and (1/2)log((4/3)(y^2+3^{1/2}y+1)) over [0,2]: -be <= eps+S/2+0.762m+1.279N'+(2/3)(m/2+S/2pi). w = -iy gives the same bound for be. So |be| <= 2.375m+1.421S+eps.
 Hence |g(0)| <= m(3.512^2+2.375^2)^{1/2}+S(1.684^2+1.421^2)^{1/2}+3eps <= 4.240m+2.204S+3eps, and for x in [0,1], |sg| = S/2, |g(x)-i sg| <= |g(0)|+int_0^1|g'|+S/2 <= A := 4.907m+2.880S+3eps (int ga_0 = 2/3, int ga_1 = log 3).
**1.8 Removal of a frequency.** Im h(0)-sg has modulus >= S/2 for sg = S/2 or sg = -S/2; take this extreme frequency of Lambda. By (1.2) |h(0)-i sg| >= (m^2+S^2/4)^{1/2} =: Q > 0. q = p'-i sg p is in H of Lambda without one sg, so q has order m-1, and q(0) = h(0)-i sg != 0. As log|q| = log|p|+log|h-i sg|, the definition of V_{m-1} for (q,[0,1],0,E) and 1.4 (h-i sg = R_0+(g-i sg)) give
  V_m-eps <= log|p(0)|-avg_E log|p|-m log(1/|E|) <= V_{m-1} + avg_E log|h-i sg| - log(1/|E|) - log|h(0)-i sg| <= V_{m-1}+1+log((2N'+A/2)/Q).
Now 2N'+A/2 <= 4.454m+2.714S+2eps <= (4.454^2+5.428^2)^{1/2}Q+2eps <= 7.022Q+2eps, and 7.022e < 19.09. So V_m <= (m-1)log 20+log(19.1)+C eps < m log 20 for small eps: a contradiction. So V_m <= m log 20, and with 1.0
  sup_I|p| <= (20|I|/|E|)^{n-1}exp(avg_E log|p|). QED
*Correction 06:50 Pacific:* the first version of 1.5 used max(1,t,1-t) <= |t-1/2|+1/2, which is false for 0 < t < 1; now replaced by a correct majorant (the constant changes only in the third digit, 20 stays).
*On the constant 9:* the loss is in the bound A of the far part (for sines |g-i sg| is about 0.5S instead of 2.9S). I did not prove 9 and did not find an argument against it.

## 3. Claim 3 — PROVED (even with sum_s 1/m_s + (k-1)/|b-a| in place of L)

Notation: f_1..f_k a basis of V, be = b-a, n0 = k-1, m_s = max(|a-T_s|,|b-T_s|) > 0, si = sum_s 1/m_s, D_l = determinant with the rows (f_i^{(j)}(a))_i, j = 0..k-1, the row j = l replaced by (f_i(b))_i.
**3.1 Operator formula.** There are a finite dimensional Hilbert space H' and a unit vector w in (C^k)^{(tensor) D} (tensor) H' such that for all complex x_1..x_k, X = diag(x_1..x_k),
  (3.1) det(f_i(x_j)) = c Delta(x)/(0!1!..(k-1)!) <R(X)w,w>,  R(X) = int_{U(k)} (tensor)_{s=1}^D(UXU*-T_s) dU (tensor) 1.
For spaces of quasi-exponentials with different exponents h_j this is formula (W*) of my report on line M (n129_M_blind_reconstruction.md, 1.4), with the extra factor e^{tr(hUXU*)}; it follows from Theorem 7.1 of Mukhin–Tarasov–Varchenko, Theorem 4.1 of Karp–Mukhin–Tarasov and the Harish-Chandra–Itzykson–Zuber series. For polynomials take f_i monic of degrees n_1 < .. < n_k and the exponents h_j = i e j, e -> 0. The Wronskian of the functions f_je^{i e j z} is e^{..}g_e with g_e -> c prod(Z-T_s) coefficientwise, deg g_e = sum n_j = D+k(k-1)/2 =: D'; D zeros tend to the T_s, the others t_s, s > D, to infinity, and lc(g_e)prod_{s>D}(-t_s) -> c. In (W*) divide the factor UXU*-t_s, s > D, by -t_s: it tends to the identity. The unit vectors w_e in (C^k)^{(tensor) D'} have a convergent subsequence. This gives (3.1).
(X is normal for complex x_j; |<R(X)w,w>| <= prod_s max_l|x_l-T_s| is the determinant inequality of the tool.)
**3.2 D_l as a coefficient.** In (3.1) let x_j = a+y_j (j <= n0), x_k = b, ta(y) = <R(X)w,w>. Taylor's formula at a in the first n0 rows gives sum_nu s_nu(y)D^nu/prod(nu_i+n0-i)! = c prod_{j<=n0}(be-y_j) ta(y)/(0!..(k-1)!) (Delta(y_1..y_{n0}) cancelled), where for nu = (1^r), r = k-1-l, D^nu = +-D_l and the product of factorials is 0!..(k-1)!/l!. Compare the coefficients of the Schur polynomial s_{(1^r)} (Pieri: it occurs in e_p s_nu only for nu = (1^{r-p}), once): with ta_j the coefficient of s_{(1^j)} in ta,
  (3.2) l!|D_l| <= |c| sum_{p=0}^r |be|^{k-1-p}|ta_{r-p}|.
**3.3 Bound.** |ta_j| <= prod_s m_s * si^j/j! (0 <= j <= n0). Write UXU* = M_0+N, v = Ue_k, M_0 = a+be vv*, N = io diag(y) io*, io(xi) = U(xi,0), an isometry of C^{n0} onto v^perp. Replace U by U diag(W,1) and average over W in U(n0): v is unchanged, and int(W diag(y)W*)^{(tensor) j}dW = sum_{la |- j}(s_la(y)/s_la(1^{n0}))P_la (Schur–Weyl; P_la the isotypic projections of (C^{n0})^{(tensor) j}). The part of degree j of the tensor product of the M_0-T_s+N is the sum over Q in {1..D}, |Q| = j, of N in the slots of Q and M_0-T_s in the others. So the coefficient of s_{(1^j)} is int_U sum_Q <A_j in Q, M_0-T_s outside, applied to w, w>/binom(n0,j), where A_j is the orthogonal projection onto Lambda^j(v^perp); ||A_j|| <= 1. M_0-T_s is normal with the eigenvalues a-T_s, b-T_s, norm m_s. Hence |ta_j| <= sum_{|Q|=j}prod_{s not in Q}m_s = prod m_s e_j(1/m_1,..) <= prod m_s si^j/j!. []
**3.4** From (3.2), r!/(r-p)! <= binom(r,p)r^p: r!l!|D_l| <= |c||be|^{k-1}prod_s m_s sum_p binom(r,p)(r/|be|)^p si^{r-p} = |c||be|^{k-1}(si+r/|be|)^r prod m_s <= |c||be|^{k-1}L^{k-1-l}prod m_s, r = k-1-l <= k-1.
**3.5 End.** W(a) = c prod(a-T_s) != 0. Cramer's rule: f(b) = sum_l (D_l/W(a))f^{(l)}(a) for f in V; Cauchy: |f^{(l)}(a)| <= l! rho^{-l}max_{|Z-a|<=rho}|f|; and m_s/|a-T_s| = max(1,|b-T_s|/|a-T_s|). With 3.4 this is Claim 3. QED
(From the determinant inequality alone, by Cauchy's formula on k-th roots of unity, I get only l!|D_l| <= |c|R^{-r}(|be|+R)^{k-1}prod(m_s+R) for all R > 0, which is weaker for small r.)

## 2. Claim 2 — PROVED (as stated, with 0.65)

h = 0.65, a = h/2, n = m+1, Sigma = {|Re z-1/2| < pi/(2h)}; [0,1] lies in Sigma. Zeros count with multiplicity.

**2.1 Zero count** (Voorhoeve, J. London Math. Soc. (2) 20 (1979), 446-456, Corollary 3). If all gaps of Lambda are <= h, an element q != 0 of H_Lambda has at most n-1 zeros in an open vertical strip of width pi/h.
*Proof, for completeness* (distinct la_0 < ... < la_m; repeated ones by Hurwitz). Let q = sum c_je^{i la_jz}; we may assume all c_j != 0 (perturb, Hurwitz) and no zero on Re z = A, B, where B-A < pi/h. On Re z = x put a_j = c_je^{i la_jx}; q(x+iy) = sum a_je^{-la_jy}. For a direction phi the function Re(e^{-i phi}q) of y has at most as many zeros as the sequence Re(e^{-i phi}a_j) has sign changes (Descartes). Integration over phi in [0,pi): the total variation of arg q on the line is <= sum_j|<(a_j,a_{j+1})|, angles in [0,pi]. By the argument principle the number of zeros is N = (1/2pi)[Delta_B-Delta_A+sum g_j(B-A)], g_j = la_{j+1}-la_j, Delta_x = change of arg q upwards on Re z = x. With al = arg(a_j/a_{j+1}) in (-pi,pi] on Re z = A and t = g_j(B-A) < pi the j-th term is at most |al|+|al-t mod 2pi|+t <= 2pi (it is 2al if al >= t; 2t if 0 <= al < t; 2(|al|+t) if al < 0, |al|+t < pi; 2pi if al < 0, |al|+t >= pi). So N <= m. []

**2.2 The function J.** J(x_1..x_n) = int_{U(n)} exp(i tr(diag(la)U diag(x)U*))dU: entire, symmetric, J(y,...,y) = e^{iy sum la}. Harish-Chandra-Itzykson-Zuber: det(e^{i la_jx_k}) = c Delta(la)Delta(x)J(x), c != 0. For distinct x_k in Sigma the determinant is != 0 by 2.1. So the zero set of J in Sigma^n (empty or of pure codimension 1) lies in the union of the diagonals {x_j = x_k}; if not empty it contains a whole diagonal, hence points (y,...,y), where J != 0. So J != 0 on Sigma^n (repeated la: Hurwitz), and log J is holomorphic there.
If q != 0 in H_Lambda has the zeros t_1..t_m in [0,1], then q(z) = C prod(z-t_k) J(t,z): the right side is in H_Lambda, is not 0 and has these zeros; if q were not a multiple of it, a combination would have m+1 zeros in Sigma.

**2.3 Mixed derivatives.** For all arguments in [0,1] and j != k: |d^2 log J/dx_jdx_k| <= B := a^2/cos^2 a + a^2/sin^2 a - 1 = 0.1536 (rounded up).
*Proof.* Write x, s for the two variables, Z' for the other m-1 points. The elements of H_Lambda vanishing at Z' form a space of dimension 2 (by 2.1); let p_1, p_2 be a basis, f = p_1/p_2. (x-s)J(Z',s,x)prod(x-z')(s-z') is antisymmetric and lies in this space in each variable, so it is c'(p_1(x)p_2(s)-p_1(s)p_2(x)), c' != 0. As J != 0, f is injective and meromorphic in Sigma, and
  S(x,s) := d^2 log J/dxds = f'(x)f'(s)/(f(x)-f(s))^2 - 1/(x-s)^2.
phi(z) = tan(a(z-1/2)) maps Sigma onto the unit disc; f = g o phi, g univalent. By the strong Grunsky inequality (area theorem; Bergman-Schiffer form) |g'(z)g'(w)/(g(z)-g(w))^2-1/(z-w)^2| <= 1/((1-|z|^2)(1-|w|^2)). On [0,1]: phi'/(1-phi^2) = a/cos(2a(x-1/2)) <= a/cos a, and phi'(x)phi'(s)/(phi(x)-phi(s))^2 = a^2/sin^2(a(x-s)). So |S| <= a^2/cos^2 a + [a^2/sin^2(a(x-s))-1/(x-s)^2], and the bracket is positive and increasing in |x-s| <= 1. []

**2.4 Lemma (all zeros at one point).** L a list of N >= 2 elements with gaps <= h, E_L(u) = J_L(0,...,0,u) = mean of exp(iu sum la_jD_j), D uniform on the simplex. Then |E_L| is non-increasing on [0,1].
*Proof.* (a) For la in the hull of L put r_L(la) = E_{L+la}(u)/E_L(u) (E_L != 0 by 2.2). For the uniform law, mean[D_jG] = (1/N) mean of G for the Dirichlet law with parameter 2 at j, and this law arises from N+1 uniform coordinates by adding two of them. Hence
  sum_j r_L(la_j) = N,  E_L'/E_L = (i/N)sum_j la_jr_L(la_j),  d r_L/d la = (iu/(N+1)) r_L(la) r_{L+la}(la).
(b) *|arg r_L(la)| < 0.47 for 0 <= u <= 1.* The elements of H_{L+la} with a zero of order >= N-1 at 0 are spanned by u^{N-1}E_L(u) and u^N E_{L+la}(u). So f(u) = u r_L(la) is the f of 2.3 for the list L+la (gaps <= h) and Z' = (0,...,0). As f = u+..., S(v,0) = f'(v)/f(v)^2-1/v^2 = d/dv(1/v-1/f(v)), and 1/v-1/f(v) -> (dr_L/du)(0) = i(la-mean L)/(N+1) for v -> 0. So
  1/r_L(la) = 1 - iu(la-mean L)/(N+1) - u int_0^u S(v,0)dv.
|la-mean L| <= h(N-1)/2 (largest at an end of L, where the j-th element is at distance <= jh). So 1/r is in a disc of radius B about 1-i tau, |tau| <= h/2, and |arg r| <= arctan 0.325+arcsin B < 0.3143+0.1543 < 0.47.
(c) By (b) for L and for L+la, |arg(r_L(la)r_{L+la}(la))| < 0.94 < pi/2. So Im r_L(la) increases with la, while sum_j Im r_L(la_j) = 0. Chebyshev's sum inequality gives sum la_jIm r_L(la_j) >= 0, that is (log|E_L|)' = -(1/N)sum la_jIm r_L(la_j) <= 0. []

**2.5 End of the proof.** We may take b != t_k, x != t_k and, by the reflection x -> 1-x, Lambda -> -Lambda, b >= 1/2. By 2.2 the claim is Om >= 0, where
  Om = log|q(x)/q(b)|-sum log|x-t_k| = log|J(t,x)|-log|J(t,b)|-sum log|b-t_k|.
(2.5.1) |d/dy log|J(t,y)|| <= B sum|t_k-y| <= Bm on [0,1]: for t = (y,...,y) the derivative of log J is i(sum la)/n (symmetry), its real part is 0; now move t linearly and use 2.3.
(i) *1/2 <= b <= 0.6.* The J-difference is at most 0.6Bm < 0.1m, and -sum log|b-t_k| >= m log(1/0.6) > 0.5m.
(ii) *b > 0.6.* With the other zeros fixed, dOm/dt_k = 1/(b-t_k)-Re int_x^b S(y,t_k)dy; the first term is >= 1 in absolute value, the second <= B < 1. So Om increases in t_k on [0,b) and decreases on (b,1], and Om(t_k=1)-Om(t_k=0) >= log(b/(1-b))-B >= log 1.5-B > 0 (b < 1). So we may move the zeros one after another to 0, Om does not increase. For t = (0,...,0): Om = log|E_Lambda(x)|-log|E_Lambda(b)|+m log(1/b). If x <= b, this is >= 0 by 2.4. If x > b, it is >= -Bm(1-b)+m(1-b) >= 0 by (2.5.1). []

*Remark.* The proof uses only: B < log 1.5, 0.6B < log(1/0.6), arctan a+arcsin(B/sqrt(1+a^2)) < pi/4. This holds for h = 0.95 too (B = 0.3641; 0.7786 < 0.7853). So Claim 2 is true with 0.95 in place of 0.65.

## 4. Claim 4 — PROVED

|e^{2 pi i x}-1| = 2 sin(pi x), so the left side is Jq = log 2 - int log(2 sin pi x)dw = -int log sin(pi x)dw(x). With x = (1-cos th)/2, th uniform on [0,pi], sin(pi x) = cos((pi/2)cos th). From cos(pi t/2) = prod_{k odd}(1-t^2/k^2) and (1/pi)int_0^pi log(1-A cos^2 th)dth = 2 log((1+(1-A)^{1/2})/2), 0 <= A <= 1 (monotone convergence for the sum, all terms have one sign):
  Jq = sum_{k odd} 2 log( 2/(1+(1-k^{-2})^{1/2}) ).
The term k = 1 is 2 log 2 = log 4. As (1-A)^{1/2} <= 1-A/2, every term is >= -2 log(1-k^{-2}/4) > k^{-2}/2. Hence Jq > log 4 + (1/2)sum_{k odd, k>=3}k^{-2} = log 4 + (1/2)(pi^2/8-1) > log 4 + 0.116 > log 4 + 0.11. QED (Numerically Jq - log 4 = 0.1198.)

## 5. Summary, checks, and what was not checked

- Claim 1: proved with 20 in place of 9 (the proof gives 19.1). 9 is not proved here, and I have no argument against it.
- Claim 2: proved as stated; the same proof works for gaps <= 0.95. Claim 3: proved with si + (k-1)/|b-a| <= L. Claim 4: proved.
- After writing, I read all four proofs again. One error was found and corrected (the majorant in 1.5, see the note after 1.8); two small points in 1.3 were made precise (c = max E up to null sets; the limit s -> c).
- Numerical checks (no part of the proofs): Claim 1, the constants of 1.6-1.8 by quadrature (19.075). Claim 2, about 3000 random cases with 70 digits, gaps <= 0.65 and <= 0.95: Om > 0 in all. Claim 3, inequality 3.4 in 400 random cases, k = 2, 3, 4: quotient <= 1 (equality occurs). Claim 4: 1.506059 - log 4 = 0.119765.
- Quoted, not proved again: Claim 1: tools (1), (2), Hadamard factorisation, Phragmen-Lindelof, Boole's identity. Claim 2: Harish-Chandra-Itzykson-Zuber formula, strong Grunsky inequality (the zero count is proved in 2.1). Claim 3: formula (W*) of my report on line M, which rests on Theorem 7.1 of Mukhin-Tarasov-Varchenko, Theorem 4.1 of Karp-Mukhin-Tarasov and the same integral formula; so Claim 3 is NOT derived from the determinant inequality alone.
- Not done: no formal verification, no comparison with the constructor's text (not opened).

Finished: 30 December 2026, 06:51 Pacific.
