Curated by Paata Ivanisvili

# N213, tasks P4 (p = 4) and P4b (all p > 2): blind reconstruction

Started: 30 December 2026, 15:55 PT. Read: blind_inputs/n213_P4.md (md5 700ed6a41dce58ccd04f6ae149dc8b4d), blind_inputs/n213_P4b.md (md5 fb0b0e66f07f5b1060560554763dac66), briefs/CHECK_BRIEF.md. From earlier tasks I knew my own reports on N213 (of these, the four-point inequality of n213_VG_blind_reconstruction.md, section V1, is used for B1; its proof is repeated here in full). No audit, no targets file, no level 2 file was opened.

| statement | verdict | level | section |
|---|---|---|---|
| S1 (local Bochner inequality) | PROVED | 1 | 1 |
| S2 (p = 4, differential inequality for f in T_d) | PROVED | 1 | 2 |
| S3 (p = 4, integrated form) | PROVED | 1 | 3 |
| S4 (p = 4, rate d t/log(1/t)) | PROVED (even with 1/(2e) for 3/20 and 3/80) | 1 | 3 |
| B1 (inequality for M and M^{q-1}) | PROVED | 1 | 4 |
| B2 (all p > 2, integrated form) | PROVED | 1 | 5 |
| B3 (all p > 2, rate d t/log(1/t)^k) | PROVED | 1 | 6 |

## 0. Notation

x^j = x with the j-th sign changed, D_jf(x) = f(x)-f(x^j), Nf = (1/2)sum_j D_jf, D_jD_jf = 2D_jf. A complex Hilbert space is also a real one with the scalar product Re<.,.>; |f|, Gamma(f), Gamma_2(f), P_tf and T_d do not change. So all functions f have values in a real Hilbert space with scalar product (.,.). Put
  Gamma(f,g) = (1/4)sum_j (D_jf,D_jg), Gamma(f) = Gamma(f,f), Gamma_2(f) = (1/16)sum_{i!=j}|D_iD_jf|^2+(1/4)sum_j|D_jf|^2.
(0.1) N(f,g) = (f,Ng)+(Nf,g)-2Gamma(f,g). [For each j: (a,b)-(a',b') = (a,b-b')+(a-a',b)-(a-a',b-b').] In particular E uNv = E Gamma(u,v) for real u, v, and E Gamma(f) = E(f,Nf) = sum_S|S||f^(S)|^2.
(0.2) N Gamma(f) = 2Gamma(f,Nf)-2Gamma_2(f).
Proof. |D_jf|^2 does not change under x -> x^j, so D_j|D_jf|^2 = 0; for i != j, D_i|D_jf|^2 = 2(D_jf,D_iD_jf)-|D_iD_jf|^2. So N Gamma(f) = (1/8)sum_{i!=j}[2(D_jf,D_iD_jf)-|D_iD_jf|^2]. On the other hand 2Gamma(f,Nf) = (1/4)sum_{i,j}(D_jf,D_iD_jf) = (1/4)sum_{i!=j}(D_jf,D_iD_jf)+(1/2)sum_j|D_jf|^2. Subtract. []
(0.3) If f_t = P_tf, then d/dt |f_t|^2 = -2(f_t,Nf_t) = -N|f_t|^2-2Gamma(f_t) by (0.1), and d/dt Gamma(f_t) = -2Gamma(f_t,Nf_t) = -N Gamma(f_t)-2Gamma_2(f_t) by (0.2).
(0.4) For s > 0, P_sf(x) is the integral of f with respect to the product measure mu = mu_{s,x} under which y_j = x_j with probability (1+e^{-s})/2 and y_j = -x_j with probability (1-e^{-s})/2, independently. All points have positive mass. So P_su > 0 if u >= 0, u != 0, and |P_sf|^a <= P_s|f|^a for a >= 1.

## 1. S1

Fix s > 0, a point x, mu = mu_{s,x} and h = 1-e^{-2s}. Let E'_j be the conditional expectation for mu with respect to the coordinates different from y_j, N' = sum_j(1-E'_j), L' = N'/h, a self-adjoint operator in L^2(mu).

**Lemma 1.** For all f, g (values in a Hilbert space)
 (1.1) P_sGamma(f,g)(x) = <L'f,g>_mu,          (1.2) P_s[Gamma_2(f)+Gamma(f)/(e^{2s}-1)](x) = ||L'f||_mu^2.
Proof. The j-th coordinate has the probabilities (1+e^{-s})/2, (1-e^{-s})/2 with product h/4. So the conditional covariance of f and g in y_j is (h/4)(D_jf,D_jg), and D_jf, D_jg do not depend on y_j up to a common sign. Hence <(1-E'_j)f,g>_mu = (h/4) int(D_jf,D_jg)dmu. (*) Summation over j gives (1.1). The operators 1-E'_j are commuting projections and D_i commutes with E'_j for i != j. By (*), used twice, ||(1-E'_i)(1-E'_j)f||^2 = (h/4)int|D_i(1-E'_j)f|^2dmu = (h/4)int|(1-E'_j)D_if|^2dmu = (h/4)^2int|D_jD_if|^2dmu for i != j. Therefore
  h^{-2}||N'f||^2 = h^{-2}[sum_{i!=j}||(1-E'_i)(1-E'_j)f||^2+sum_j||(1-E'_j)f||^2] = int[(1/16)sum_{i!=j}|D_iD_jf|^2+Gamma(f)/h]dmu,
and 1/h = 1+1/(e^{2s}-1). This is (1.2). []

**Proof of S1.** P_sGamma(f)(x) = <L'f,f>_mu <= ||L'f||_mu||f||_mu; square and use (1.2) and ||f||_mu^2 = P_s(|f|^2)(x). **S1 is proved.** []

## 2. S2

Let f in T_d, f != 0, r_0 > 0, C > 0. For t >= 0 let f_t = P_tf, r = r_0+Ct, m = 1+C/2 and
  M = P_{r/2}|f_t|^2 > 0,  b = P_{r/2}Gamma(f_t) >= 0,  c = P_{r/2}Gamma_2(f_t),  Phi(t) = E M^2 = E|f_t|^2P_r|f_t|^2.
By (0.3), with ' = d/dt (r/2 has the derivative C/2):
  M' = -mNM-2b,   b' = -mNb-2c.          (2.1)
Let W = mNM+2b = -M'. Then W' = -mNW-2mNb-4c, and
  Phi' = -2E MW,   Phi'' = 2E W^2-2E MW' = 2E W^2+2mE W NM+4mE b NM+8E Mc.          (2.2)
S1 with s = r/2 for the function f_t says b^2 <= M(c+b/(e^r-1)) at every point, so 8E Mc >= 8E b^2-(8/(e^r-1))E Mb. Insert this in (2.2). Since 2mE W NM+4mE b NM+8E b^2 = 2E W(mNM)+2E(2b)(mNM+2b) = 2E W^2,
  Phi'' >= 4E W^2-(8/(e^r-1))E Mb.
Also E MNM = E Gamma(M,M) >= 0, so -Phi' = 2mE MNM+4E Mb >= 4E Mb. With the Cauchy-Schwarz inequality
  (Phi')^2 = 4(E MW)^2 <= 4 E M^2 E W^2 <= Phi[Phi''+(2/(e^r-1))(-Phi')].          (2.3)
Let Q = -Phi'/Phi >= 0. By (2.3) Q' = -Phi''/Phi+(Phi'/Phi)^2 <= (2/(e^r-1))Q with r = r_0+Ct. So Q(t)exp(-int_0^t 2du/(e^{r_0+Cu}-1)) is non-increasing in t.

*Limit t -> oo.* Let d_0 >= d be the lowest degree in f and g != 0 the part of f of degree d_0. Then f_t = e^{-d_0t}(g+O(e^{-t})), and since r -> oo linearly, e^{2d_0t}M -> E|g|^2, e^{2d_0t}NM -> 0, e^{2d_0t}b -> E Gamma(g) = d_0E|g|^2 (by (0.1)). So Q = 2E M(mNM+2b)/E M^2 -> 4d_0.
Since int_0^oo 2du/(e^{r_0+Cu}-1) = (2/C)[log(1-e^{-y})]_{y=r_0}^{oo} = -(2/C)log(1-e^{-r_0}), we get
  Q(0) >= 4d_0(1-e^{-r_0})^{2/C} >= 4d(1-e^{-r_0})^{2/C}.
At t = 0: E MNM = E|f|^2NP_{r_0}|f|^2 and E Mb = E Gamma(f)P_{r_0}|f|^2, so Q(0)Phi(0) = (2+C)E|f|^2NP_{r_0}|f|^2+4E Gamma(f)P_{r_0}|f|^2. This is S2 with r = r_0 (f = 0 is trivial). **S2 is proved.** []

## 3. S3 and S4

**Proof of S3.** Let f in T_d, f != 0, f_t = P_tf and Phi(t) = E|f_t|^2P_{Ct}|f_t|^2, t >= 0 (now r = Ct). By the computation (2.2), for t > 0
  -Phi'(t) = 4E Gamma(f_t)P_{Ct}|f_t|^2+(2+C)E|f_t|^2NP_{Ct}|f_t|^2 >= 4d(1-e^{-Ct})^{2/C}Phi(t)
by S2 for f_t in T_d and r = Ct. Phi is continuous at 0, Phi(0) = E|f|^4. Integration over [0,tau] gives Phi(tau) <= exp(-4d int_0^tau(1-e^{-Cs})^{2/C}ds)||f||_4^4. Finally Phi(tau) = E(P_{Ctau/2}|f_tau|^2)^2 >= E|P_{Ctau/2}f_tau|^4 = ||P_{(1+C/2)tau}f||_4^4 by (0.4). Take fourth roots. **S3 is proved.** []

**Proof of S4.** Put A = C/2 and I_A(tau) = int_0^tau(1-e^{-2As})^{1/A}ds. S3 says ||P_{(1+A)tau}f||_4 <= exp(-dI_A(tau))||f||_4. We use 1-e^{-z} >= (1-1/e)z for 0 <= z <= 1 (concavity).

*0 < t <= 1.* Take A = 1+log(1/t) >= 1, tau = t/(1+A) = t/(2+log(1/t)); t = e^{1-A}. Let y = 2A tau = 2Ae^{1-A}/(1+A). As Ae^{1-A} <= 1 and 1+A >= 2, y <= 1. So
  I_A(tau) = tau int_0^1(1-e^{-yu})^{1/A}du >= tau((1-1/e)y)^{1/A} int_0^1u^{1/A}du = tau((1-1/e)y)^{1/A} A/(1+A).
Here (1-1/e)y = [2(e-1)A/(1+A)]e^{-A} >= e^{-A}, because 2A/(1+A) >= 1 and e-1 > 1. So I_A(tau) >= tau e^{-1}/2 = t/(2e(2+log(1/t))), and 1/(2e) = 0.1839... > 3/20.
*t >= 1.* Take A = 1, tau = t/2 >= 1/2. I_1(tau)/tau is the mean of the increasing function 1-e^{-2s} over [0,tau], so it is >= I_1(1/2)/(1/2) = 1-(1-e^{-1}) = 1/e. So I_1(tau) >= tau/e = t/(2e) > (3/80)t.
**S4 is proved**, with the constant 1/(2e) in place of 3/20 and of 3/80. []

## 4. B1

For q = 2 we have B = M and the expression is 0. Let 1 < q < 2 and beta = 1/(q-1) > 1; so M = B^beta.

**Lemma 2 (four points).** Let beta >= 1, a, b, c, d > 0 the values of B at x, x^i, x^j, x^{ij}, M = B^beta and v(z) = z^beta-beta z+beta-1. Then the sum over the four points of
  B^{1-beta}D_iM D_jM + ((beta-1)/2)(D_iB D_jM+D_jB D_iM) - beta B^{beta-1}D_iB D_jB
is (a^{beta-1}+d^{beta-1}) ad v(bc/ad) + (b^{beta-1}+c^{beta-1}) bc v(ad/bc), and this is >= 0.
Proof. Let y be the value of B at a point and u, w the values at its two neighbours. The term of this point is
  (y^beta-u^beta)(y^beta-w^beta)y^{1-beta} + ((beta-1)/2)[(y-u)(y^beta-w^beta)+(y-w)(y^beta-u^beta)] - beta y^{beta-1}(y-u)(y-w)
  = ((beta+1)/2)[y^beta (u+w)-y(u^beta+w^beta)] + u^beta w^beta y^{1-beta} + ((beta-1)/2)(uw^beta+wu^beta) - beta y^{beta-1}uw.
In the sum over the 4-cycle x, x^i, x^{ij}, x^j the first bracket cancels: the edge with the values u, y contributes (y^beta u-yu^beta)+(u^beta y-uy^beta) = 0. The points with the values a, d have the neighbours b, c and conversely. So the sum is
  b^beta c^beta (a^{1-beta}+d^{1-beta})+(beta-1)bc(b^{beta-1}+c^{beta-1})-beta bc(a^{beta-1}+d^{beta-1}) + the same with (a,d) and (b,c) exchanged.
As a^{1-beta}+d^{1-beta} = (a^{beta-1}+d^{beta-1})(ad)^{1-beta}, the total factor of a^{beta-1}+d^{beta-1} is b^beta c^beta (ad)^{1-beta}-beta bc+(beta-1)ad = ad v(bc/ad); in the same way for b^{beta-1}+c^{beta-1}. v(z) >= 0 on (0,oo) by Bernoulli's inequality. []

**Proof of B1.** With beta = 1/(q-1): (q-1)B^{1-beta} = (q-1)M^{q-2}, (q-1)(beta-1) = 2-q, (q-1)beta B^{beta-1} = M^{2-q}. As N = (1/2)sum_jD_j, the left side of B1 is (1/4)sum_{i,j}T_{ij},
  T_{ij} = E[(q-1)M^{q-2}D_iM D_jM+((2-q)/2)(D_iM D_jB+D_jM D_iB)-M^{2-q}D_iB D_jB].
For i != j the cube splits into the 4-cycles {x, x^i, x^j, x^{ij}} and T_{ij} >= 0 by Lemma 2 (times q-1). For i = j the cube splits into pairs {x, x^i} with values a, b of B; twice the sum over the pair is the sum in Lemma 2 for the values (a, b, b, a) at (x, x^i, x^j, x^{ij}). So T_{ii} >= 0. **B1 is proved.** []

## 5. B2

Let p > 2, 2^k < p <= 2^{k+1}, q = p/2^k in (1,2], A > 0, f in T_d, f != 0. Put m_j = (1+A)^j, f_t = P_tf and, for t > 0 and j = 1,...,k,
  s_j = s_j(t) = A m_{j-1} t,  U_0 = |f_t|^2,  M_j = P_{s_j}U_{j-1},  U_j = M_j^2,  Phi(t) = E M_k^q.
Further G_0 = 2Gamma(f_t), H_0 = 4Gamma_2(f_t) and for j >= 1: g_j = P_{s_j}G_{j-1}, h_j = P_{s_j}H_{j-1},
  G_j = 2m_jGamma(M_j)+2M_jg_j,   H_j = 4m_j^2Gamma_2(M_j)+8m_jGamma(M_j,g_j)+2g_j^2+2M_jh_j.
M_j > 0 (0.4) and g_j >= 0.

**Lemma 3 (evolution).** ' = d/dt. (a) U_j' = -m_jNU_j-G_j and G_j' = -m_jNG_j-H_j for j >= 0. (b) M_j' = -m_jNM_j-g_j and g_j' = -m_jNg_j-h_j for j >= 1.
Proof. (a) for j = 0 is (0.3). (a) for j-1 implies (b) for j, because P_{s_j} commutes with N and s_j'+m_{j-1} = (1+A)m_{j-1} = m_j. (b) for j implies (a) for j; we omit the index. By (0.1) 2M NM = N(M^2)+2Gamma(M), so U' = 2MM' = -2mM NM-2Mg = -mNU-G. Next
  G' = 4mGamma(M,M')+2M'g+2Mg' = -4m^2Gamma(M,NM)-4mGamma(M,g)-2mgNM-2g^2-2mMNg-2Mh,
and by (0.2) and (0.1)
  mNG = 2m^2N Gamma(M)+2mN(Mg) = 4m^2Gamma(M,NM)-4m^2Gamma_2(M)+2mMNg+2mgNM-4mGamma(M,g).
The sum is G'+mNG = -[4m^2Gamma_2(M)+8mGamma(M,g)+2g^2+2Mh] = -H. []

**Lemma 4 (S1 at all levels).** Let l = l(t) = 2/(e^{2At}-1). Then g_j^2 <= M_j(h_j+l g_j) at every point, for j = 1,...,k.
Proof. *j = 1.* s_1 = At. S1 for f_t with s = s_1, multiplied by 4, reads g_1^2 <= M_1(h_1+2g_1/(e^{2At}-1)).
*From j to j+1.* Write M, g, h, m for M_j, g_j, h_j, m_j and s = s_{j+1} = Amt. By the inequality for j, 2Mh >= 2g^2-2l Mg, so
  H_j+l G_j >= 4m^2Gamma_2(M)+8mGamma(M,g)+4g^2-2l Mg+l(2mGamma(M)+2Mg) = 4m^2Gamma_2(M)+2ml Gamma(M)+8mGamma(M,g)+4g^2.
Since m >= 1, Bernoulli's inequality gives e^{2Amt}-1 >= m(e^{2At}-1), so 2ml = 4m/(e^{2At}-1) >= 4m^2/(e^{2s}-1). Fix a point x, let mu = mu_{s,x} and L' as in Section 1. By Lemma 1 for the real functions M and g
  (h_{j+1}+l g_{j+1})(x) = P_s(H_j+l G_j)(x) >= P_s[4m^2(Gamma_2(M)+Gamma(M)/(e^{2s}-1))+8mGamma(M,g)+4g^2](x)
     = 4m^2||L'M||_mu^2+8m<L'M,g>_mu+4||g||_mu^2 = ||2mL'M+2g||_mu^2,
  g_{j+1}(x) = P_s[2mGamma(M)+2Mg](x) = <2mL'M+2g, M>_mu.
By Cauchy-Schwarz g_{j+1}(x)^2 <= ||2mL'M+2g||_mu^2 ||M||_mu^2 <= (h_{j+1}+l g_{j+1})(x) M_{j+1}(x), because ||M||_mu^2 = P_s(M^2)(x) = M_{j+1}(x). []

**Lemma 5 (last step).** Write M, g, h, m for M_k, g_k, h_k, m_k, B = M^{q-1}, Q(t) = -Phi'(t)/Phi(t), t > 0. Then Q >= 0 and Q' <= l(t)Q.
Proof. Let W = mNM+g = -M'. By Lemma 3, W' = -mNW-mNg-h = -m^2N^2M-2mNg-h. So
  Phi' = -qE BW,   Phi'' = q(q-1)E M^{q-2}W^2+qE[m^2NB NM+2mNB g+Bh].
By Lemma 4, Bh = M^{q-2}Mh >= M^{q-2}g^2-l Bg. Hence Phi''+q l E Bg >= q K with
  K = E[q M^{q-2}g^2+2mg((q-1)M^{q-2}NM+NB)+m^2((q-1)M^{q-2}(NM)^2+NB NM)].
Let V = M^{q-2}g+(m/q)((q-1)M^{q-2}NM+NB). Then
  qE M^{2-q}V^2 = E[q M^{q-2}g^2+2mg((q-1)M^{q-2}NM+NB)+(m^2/q)M^{2-q}((q-1)M^{q-2}NM+NB)^2],
  K-qE M^{2-q}V^2 = (m^2/q)E[(q-1)M^{q-2}(NM)^2+(2-q)NM NB-M^{2-q}(NB)^2] >= 0 by B1
(the coefficients are q(q-1)-(q-1)^2 = q-1 and q-2(q-1) = 2-q). Moreover E MV = E Bg+(m/q)E[(q-1)B NM+M NB] = E Bg+mE B NM = E BW, so
  (Phi')^2 = q^2(E MV)^2 = q^2(E M^{q/2}M^{1-q/2}V)^2 <= q^2 Phi E M^{2-q}V^2 <= q Phi K <= Phi(Phi''+q l E Bg).
E B NM = E Gamma(B,M) >= 0, because B is an increasing function of M; so 0 <= qE Bg <= qE BW = -Phi'. We get Q >= 0, (Phi')^2 <= Phi(Phi''-l Phi') and Q' = -Phi''/Phi+(Phi'/Phi)^2 <= lQ. []

**Limit.** Let d_0 >= d be the lowest degree in f, G != 0 the part of degree d_0, n_0 = E|G|^2, z = min(1,A). As t -> oo, f_t = e^{-d_0t}(G+O(e^{-t})) and s_j -> oo at least as At. By induction on j
  e^{2^jd_0t}M_j = n_0^{2^{j-1}}+O(e^{-zt}),  e^{2^jd_0t}NM_j = O(e^{-zt}),  g_j/M_j -> 2^jd_0.
(j = 1: g_1 = 2P_{s_1}Gamma(f_t), and E Gamma(G) = d_0n_0 by (0.1). From j to j+1: e^{2^{j+1}d_0t}Gamma(M_j) -> 0, so g_{j+1} = P_{s_{j+1}}[2m_jGamma(M_j)+2M_jg_j] is asymptotic to 2*2^jd_0M_j^2, and M_{j+1} = P_{s_{j+1}}M_j^2.) So Q = qE B(mNM+g)/E M^q -> q2^kd_0 = pd_0 as t -> oo.

**Proof of B2.** By Lemma 5, Q(t)exp(-int_s^t l) is non-increasing for t >= s > 0. With t -> oo
  Q(s) >= pd_0 exp(-int_s^oo 2du/(e^{2Au}-1)) = pd_0(1-e^{-2As})^{1/A} >= pd(1-e^{-2As})^{1/A},
because int_s^oo 2du/(e^{2Au}-1) = (1/A)[log(1-e^{-y})]_{y=2As}^{oo}. Phi is continuous on [0,oo) and Phi(0) = E|f|^{2^kq} = ||f||_p^p. So
  Phi(tau) = Phi(0)exp(-int_0^tau Q ds) <= exp(-pd int_0^tau(1-e^{-2As})^{1/A}ds)||f||_p^p.
On the other hand, by (0.4) and induction, M_j >= |P_{s_1+...+s_j}f_tau|^{2^j}: M_{j+1} = P_{s_{j+1}}(M_j^2) >= P_{s_{j+1}}|P_{s_1+...+s_j}f_tau|^{2^{j+1}} >= |P_{s_1+...+s_{j+1}}f_tau|^{2^{j+1}}. As tau+s_1+...+s_k = tau(1+A+A(1+A)+...+A(1+A)^{k-1}) = (1+A)^k tau, we have Phi(tau) >= ||P_{(1+A)^k tau}f||_p^p. Take p-th roots. **B2 is proved.** []

## 6. B3

Let I_A(tau) = int_0^tau(1-e^{-2As})^{1/A}ds; B2 says ||P_{(1+A)^k tau}f||_p <= exp(-dI_A(tau))||f||_p. Again 1-e^{-z} >= (1-1/e)z for 0 <= z <= 1.

*0 < t <= 1.* Let A = 1+log(1/t) >= 1, so 1+A = 2+log(1/t), t = e^{1-A}, and tau = t(1+A)^{-k}. Put y = 2A tau = 2Ae^{1-A}(1+A)^{-k}. Since Ae^{1-A} <= 1 and (1+A)^k >= 2, y <= 1. As in Section 3
  I_A(tau) >= tau((1-1/e)y)^{1/A} A/(1+A) >= (tau/2)((1-1/e)y)^{1/A}.
(1-1/e)y = (e-1)(2A/(1+A))(1+A)^{-(k-1)}e^{-A} >= (1+A)^{-(k-1)}e^{-A}, and (1+A)^{1/A} <= 2 for A >= 1 (because 1+A <= 2^A for A >= 1). So ((1-1/e)y)^{1/A} >= 2^{-(k-1)}e^{-1} and
  I_A(tau) >= tau 2^{-k}e^{-1} >= tau/(4e^k),
because 4e^{k-1} >= 2^k. Now tau/(4e^k) = t/(4[e(2+log(1/t))]^k). This is the first claim.
*t >= 1.* Let A = 1, tau = 2^{-k}t >= 2^{-k} =: w, w <= 1/2. I_1(tau)/tau is the mean of the increasing function 1-e^{-2s} over [0,tau]; so
  I_1(tau)/tau >= I_1(w)/w = int_0^1(1-e^{-2wu})du >= (1-1/e)2w int_0^1 u du = (1-1/e)2^{-k} >= 1/(8e^k).
So I_1(tau) >= tau/(8e^k) = t/(8(2e)^k). This is the second claim. **B3 is proved.** []

(For k = 1 the first bound is weaker than S4; the sharper computation of Section 3 gives 1/(2e) in place of 1/(4e) for all 2 < p <= 4.)

## 7. Numerical checks (only as a safeguard)

One core, {-1,1}^n with n <= 6, scratch files outside the shared folder; f random in T_d (Gaussian, heavy-tailed or log-normal data before the projection), values in R^m, m <= 3.
- S1: 6,000 cases, all points x: never violated. S2: 6,000 cases, C and r in wide ranges: left side/right side >= 1.0015.
- B1: 6,000 random M, never violated. The derivative formulas of Lemma 3 and Lemma 5 (Phi', Phi'') agree with finite differences of Phi (relative error < 1e-5, k = 1, 2, 3).
- Lemma 4 at all points and levels, the inequality (Phi')^2 <= Phi(Phi''-l Phi'), and B2: 6,000 cases with k = 1, 2, 3, never violated.
- Attempt to refute B2, B3, S4: numerical maximization (local, several starts) of ||P_tf||_p/||f||_p over real f in T_d for n <= 6, all 1 <= d <= n, p = 2.2, 3, 4, 5, 8, 12, 16 and t = 0.02, 0.1, 0.4, 1, 2.5. The exponent -log(max) was always at least 2.9 times the exponent of B2 with the best A and at least 11 times the exponent of B3 (for p = 4 of S4).

## 8. Summary

*Main idea.* Evaluate the carre du champ with respect to the biased product measures mu_{s,x} of P_s: there P_sGamma(f) = <L'f,f> and P_s[Gamma_2(f)+Gamma(f)/(e^{2s}-1)] = ||L'f||^2, so S1 is Cauchy-Schwarz. Along the flow f_t = P_tf, M = P_{At}|f_t|^2, S1 makes log E M^2 convex in t up to the factor 2/(e^{2At}-1) in the differential inequality for Q = -(log E M^2)'. Since Q tends to 4 times the lowest degree of f as t -> oo, Q is bounded below for all t. For p > 4 the squaring M -> P(M^2) is iterated; the inequality of S1 type is passed on from level to level by the same Cauchy-Schwarz argument (Lemma 4), with the speed multiplied by 1+A in every step. B1 replaces the square in the last step, when p is not a power of 2.

*Points that decide the validity.* (1) Lemma 1 (exact identities for the biased measure). (2) Lemma 3, the formula for H_j. (3) Lemma 4, the choice s_{j+1} = A m_j t and the same l(t) for all levels. (4) Lemma 5, the choice of V. (5) The limit t -> oo, which is the only place where f in T_d is used.

*External results.* None beyond the inequalities of Cauchy-Schwarz, Jensen and Bernoulli.

*Remarks.* The proofs of S2, S3 are the case k = 1, q = 2 of Section 5. For d = 0 all claims are trivial (contraction). Constants do not depend on n, d or on the Hilbert space.

*Not checked.* Novelty; the sharpness of the logarithms. No statement was found false. No level 2 information was requested or used.

Finished: 30 December 2026, 16:00 PT.
