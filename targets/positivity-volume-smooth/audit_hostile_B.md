Curated by Paata Ivanisvili

# N084(b), smooth metrics, Part II (realization): hostile audit

File checked: `constructor_B.md`, md5 cf1981f7b5a32c3edbc061a4e970c775. Claims: `blind_statements_B.md`, md5 0320b53aaac96195ae762f4a38b04be5. Started 15:17 PT, finished 16:00 PT, Tuesday 29 December 2026. `blind_reconstruction_*` was not read.

## 0. Verdict

**VALID.** I read the proof twice line by line, recomputed every formula and every exponent, rederived the decisive points (Section 4) and tested the result against the known theorems (Section 5). No gap was found; no fix is needed for the validity. Six cosmetic points with replacement texts are in Section 3.

| Claim | Verdict |
|---|---|
| Theorem R.1 (finite version) | VALID |
| Theorem R.2 (power version, c = (1-eps_1)min(1,c_V)/50) | VALID |
| Theorem R.3 (one profile) | VALID |

All three are conditional on the existence of the profiles (Definition 1.1), as stated.

## 1. Interface, order of the constants, exponents

**1.1 Definition 1.1 against Theorem 1 of Part I (word by word).** (S1) = Part I, item 2 with rho_k = rho_*; (S2) = items 1, 2 with G = G_0; (S3) = item 4 (A in [tau, 1/tau] is stronger than [tau^2, tau^-2]; margin tau*A/rho in both; same domain closure(Omega) minus the open balls); (S4) = item 3 (A_k in [tau, 1/tau]); V <= |Omega| <= C_V tau^{c_V}. Nothing in Definition 1.1 is stronger than Theorem 1. `blind_statements_B.md` and Definition 1.1 are the same text. So the hypothesis is used as it is delivered.

**1.2 Order of the choices (I found no circle).** n, eps_1, r_0 -> s_0 = 1/16, theta = 1-eps_1, b = theta/20, R_* = sqrt(eps_1)/2, eta_0 -> [stage: g, neighbourhood O, R < R+] -> t_0' < t_0 < t < t_1 < ... < t_4 -> E_1 = 9n+4, E_2 = E_1+6, E_3 = E_1+10, B = nE_3+(n+1)(E_2+2) (n only) -> k, P (from O) -> l, Q = P+k+3, J = l+1 -> E_4(B,E_1) -> D >= Q+4+E_4(J+2) -> M(D,J,theta) -> delta(M,J,theta) <= theta/20 -> profile constants c_0, C_j (in parts (1), (3) the whole profile) -> c_10 -> c_8, c_13 -> c_4 -> Kbar, eps_0 = delta/2, D_0, L, J_1, R_1, K_0 -> N_0 -> N and tau >= N^{-b}. B does not see D, M, delta. The point where a circle could hide (delta depends on D, and the packets near a saddle have only K_z ~ N^{2 delta}) is harmless: delta enters the number of Taylor terms and constants, not an exponent of N in (5.5), (5.6).

**1.3 Exponents of N in units of theta (tau^{-1} <= N^{0.05 theta}, H ~ N^theta), recomputed.**

| Place | Needed | Value |
|---|---|---|
| 4.5 Case 2 | K mu^3 >= N^{2 delta} (<= N^{0.1 theta}) | H tau^6 >= N^{0.70 theta} |
| 4.5 Case 2 | beta^2 term << margin tau | tau^{-5}H^{-2} <= N^{-1.75 theta} |
| 4.5 Case 2 | metric error << margin | 1/(N tau) |
| 4.5 Case 3 | K >= c N^{2 delta}, margin constant | by definition of U_k |
| 4.5 (b) in 9.1 | layer < c_8 tau^2 | tau^{-4} log N / H <= N^{-0.80 theta} log N |
| 6.2 | cubic term o(1) | N^{6 delta} kappa^{-1/2}/tau <= N^{0.30-0.40} |
| 6.2 | scale of the saddle << tau | N^{delta} kappa^{-1/2} <= N^{-0.40 theta} |
| 8.3 (iii) | cut-off error e^{-cH tau^3} | H tau^3 >= N^{0.85 theta} |
| 10.1 | layer volume <= N^{-theta/2} | N^{-0.85 theta} log N |
| 13.1 | radius E_5 log N/H << tau | N^{-theta} log N |

All inequalities hold with room.

## 2. Table: step – what I checked – result

| Step | What I checked | Result |
|---|---|---|
| 3.1 | eigenvalue N(N+n-1); \|∇w_N\|^2 = N^2(r^{2N-2}-w_N^2) (homogeneity); Delta r^2 = 4-2(n+1)r^2 | correct |
| 3.4 | F_t-log r changes sign only at r = t on (0,2t]; NF_t = Phi_*+H(Nr/s_0)^{eps_1}; F_t' >= 1/2, so beta < 6 | correct |
| 4.1, 4.2 | G = T^tT with block triangular T keeps {y'=0} and makes g(x_*) Euclidean; error O(1/N) in every C^j; the extended phi is smooth on Ĝ (near the boundary of Q_0 Omega = Q_0, so G covers it); G∖Q_0 contains no point with y' = 0 | correct |
| Lemma 4.1 | the five cases cover closure(Omega^)∩Q^; boundary spheres of the B_k (y_2 lies in closure(Omega) minus the open balls, so (S3) holds there); eta_0 does not see tau or the profile: outside Q_0 only 𝔪^{eps_1} is used, there the sum in (J) is >= c | correct |
| Lemma 4.2 | recomputed: (F'/r)[eps_1-(1+eps_1)r^2], Hess(v,v) = (F'/r)(1-r^2) > 0 (needed because of the factor 1+beta^2, beta ~ 1 for r ~ t); perturbation of g costs C eta_0F'/r because r <= 1 | correct |
| Lemmas 4.3, 4.4 | graph; open–closed argument (invariance of domain); second island: descending the s-line from the boundary of I_j ends in I_i; also for i or j = 0 | correct |
| Lemma 4.5 | Cases 1–4 cover 𝒰; exponents (table 1.3); (4.6) is scale invariant: (varrho/\|∇Phi\|)Hess; Case 4: gradient, Hessian and frame change by Cc_8 tau relative to A, A/rho; (b): the crossing point q, Lemma 4.4 at q with radius rho/2 | correct |
| Lemma 4.6 | plane containing nu with trace >= a_1-a_2, or a_1+a_3 (n >= 3) | correct |
| Lemmas 5.1–5.4 | own derivation 4.1; own test | correct |
| Lemmas 6.1–6.4 | own derivation 4.2; the operator is real, so Re F is allowed; all powers recomputed | correct |
| Lemma 7.1 | barrier 1+2(16s_0^2-N^2r^2): values in [1,9/8], (-Delta-Lambda)B >= 6N^2-2.25N^2; first eigenvalue > 0; both comparisons; Sigma connected for n >= 3 | correct |
| Lemma 8.1 | phi-l_i >= ¾A dist >= c tau^2 dist, so the level cut-off ends inside the collar; derivatives tau^{-5j}; disjointness by 4.4; dist(p_k,I_i) >= rho_k >= tau | correct |
| Lemma 8.2 | W continuous; each envelope <= W where its function lives; log-Lipschitz constant <= CN^3 | correct |
| Prop. 8.3 | number of packets CN^{9n}; residual: packets N^{-D-2}W, w_N cut-off e^{-cN}, island cut-off exp(-½c_4H tau^3), saddle cut-off exp(-2N^{2 delta}); U = w_N for r >= t_2 | correct |
| Prop. 9.1 | own derivation 4.3; the four regions cover S^n; exponent arithmetic -(n+1)/2 | correct |
| Prop. 10.1 | 5r-covering, \|s-h\| <= (4/3)(5/4)d, sum rho^{n-1}d <= Cd/tau | correct |
| Prop. 11.1, Lemmas 11.2, 11.3 | own derivation 4.4; E_4 = 2B+18+3E_1 is enough; p*+1 = 2q*; Lipschitz constant CN^{2-Q} | correct |
| Lemma 12.1, Prop. 12.2 | maximal rank; P∇v = 0 ⇒ v = F(u) ⇒ F'' = 0 (differentiate in r at fixed u, N >= 2) ⇒ v = cu ⇒ v = 0 (unique continuation); K = chi(p⊗p-\|p\|^2P/(n-1)) gives ((n-2)/(n-1))∫chi\|p\|^4 > 0; limit eps_j -> 0 with weak H^1 convergence | correct |
| Lemma 13.1 | contradiction by Harnack in the ball of radius E_5 log N/H; the lower bound (9.1) is used at y_1; the ball D lies in {\|y'\|,\|y''\| < 1/2} because r_0 <= 1/8 | correct |
| Lemma 14.1, Prop. 14.2, end | see 4.5 below | correct |

**Degenerate cases.** No islands or no saddles: nothing changes. n = 3: Sigma is a circle (connected), y'' is one-dimensional, trace-free variations have the factor 1/2. n = 4, 6: q* = 2, 3/2, the power series of (1+h)^{p*} is used only near h = 0. The number of islands and saddles may grow with N (<= C tau^{-n}); no estimate sums over them, because the supports are disjoint. Thin islands or islands inside each other's collars are excluded by (S3) through Lemma 4.4.

**Attempts to refute (all failed).**
(a) *Profile with deep wells*, so that H·osc phi >> N contradicts Donnelly–Fefferman: impossible by (J), Lemma A in Section 5.
(b) *phi >= l_i somewhere inside I_i.* Definition 1.1 says nothing about phi inside the islands away from the boundary. Packets do not get there: they are centred in the layer of depth c_8 tau^2 and have radius <= 2c_10 rho, and in the box 𝔅 of Lemma 4.4 I_i = {phi <= l_i}.
(c) *An island reached "through" another island or a thin island crossed by a packet:* excluded by Lemma 4.4.
(d) *A saddle ball that touches an island:* allowed by (S1), harmless: dist(p_k,I_i) >= tau, the saddle function lives at distance <= N^{-0.4 theta} << tau from p_k. The factor e^{M_0} in the saddle function is compensated already at |Z| = r_2 ~ N^delta.
(e) *Resonance:* for g = g_* the number Lambda_N is an eigenvalue of high multiplicity. The equation (11.4) does not see it (linearization -Delta+4Lambda/(n-2)); the multiplicity is removed afterwards by Prop. 12.2.
(f) *Margin tau of (J) against the error of the metric:* if the metric at x_* were only eta_0-close to the Euclidean one, (J) for g could fail as soon as tau << eta_0; so the linear map T of 4.1 is really needed, and the interpolation 𝔪 takes place outside Q_0, where the margin is a constant.
(g) *B depending on D through N_0 or through the number of packets:* no, see 4.3.
(h) *n = 2:* the proof breaks (4.2, 4.4), as it must.

## 3. Issues

**Fatal: none. To be fixed (needed for the validity): none.**

**Cosmetic / to be made precise** (complete replacement texts):
1. *15.2 (iii).* "The doubling exponent of f_j on D_j is about N^{1-eps_1}tau^{-O(1)}" is an upper bound, not the order, and in this form it does not exclude a conflict with C sqrt(lambda) when eps_1 is small. Replace by: "The doubling exponent of f_j on D_j lies between cN^{0.95(1-eps_1)} and CN^{1-eps_1}, and on every ball with centre in D_j and radius >= N^{-C} it is at most CN, below the bound C sqrt(lambda) of Donnelly and Fefferman. Indeed (J) implies that max over {|y-y_0| = r} of phi (phi = l_i on I_i) is a convex function of log r." (Proof: Lemma A in Section 5.)
2. *Proof of 9.1, definition of A_2.* Phi is not defined at all points of I_i. Read: "A_2 = the points x of the union of the I_i with x not in 𝒰, or with x in 𝒰 and Phi(x) <= Phi_i-E_2 log N." (In the proof nothing changes: Phi(x) is used only at points in the support of a packet.)
3. *15.1 and Section 17, "the optimal lower bound for the class of smooth metrics lies between two negative powers".* Precise form: "Let alpha_n be the infimum of the numbers alpha such that for every closed smooth (M^n,g) there is a > 0 with Vol({f_lambda>0}∩D)/Vol(D) >= a lambda^{-alpha} for all eigenfunctions and all balls D as in the problem. Then 0 < c <= alpha_n <= (n-1)/2." For a *given* metric (for example a real-analytic one) the behaviour can be much better.
4. *15.4.* Add the reference: B. Georgiev and M. Mukherjee, "Some remarks on nodal geometry in the smooth setting", arXiv:1608.05344, Section 4.3.3, write that "it is believed that the sets of positivity and negativity should have volumes which are comparable up to a factor of 1/lambda^eps for small eps > 0" (similarly M. Mukherjee, arXiv:2103.11633, v4, Section 3.1.2: "the belief in the community seems to be that …"). Theorem B, if Part I is confirmed, shows that this is false at the scale lambda^{-1/2} for smooth metrics in every dimension n >= 3.
5. *15.2 (ii).* A shorter reason: a nodal domain contained in D_j would have first Dirichlet eigenvalue lambda_j, but the first Dirichlet eigenvalue of D_j is >= c(128 N_j)^2 >> lambda_j. So no component of {f_j > 0} or {f_j < 0} is contained in D_j.
6. *3.3 and 3.2.* "Exponents written E_1, E_2, … depend only on n": E_5 in Lemma 13.1 depends also on eps_1, and E_4 on B, E_1. Harmless, because E_5 is used only after all other choices. The number eta_0 of 3.2 is the minimum of the values needed in Lemmas 4.1, 4.2 and 7.1; say so.

## 4. The points that decide the validity, with my own derivation

### 4.1 Packets with a margin mu -> 0 (Lemmas 5.1–5.4): VALID

Normalize at z: metric h with h(0) = I, dh(0) = 0, psi(0) = 0, |∇psi(0)| = 1, beta^2 = Lambda/|∇Phi|^2, Hessian 𝓗 with 𝓗(e,e)+(1+beta^2)𝓗(v,v) >= mu.
(i) *Eikonal at order 2.* I look for S = p·X+½Q(X,X)+… with p = ae+iqv, a^2-q^2 = -beta^2. The first order part of h(∇S,∇S)+beta^2 is 2(Qp)·X, so Qp = 0. Put Q = U+iD. Real and imaginary part of Qp = 0: aUe = qDv, qUv = -aDe. A real symmetric D with these two columns exists if and only if the two prescriptions agree on the pair (e,v): D(e,v) = -(q/a)U(v,v) = (a/q)U(e,e), i.e. a^2U(e,e)+q^2U(v,v) = 0. With U = 𝓗-cI this is one linear equation, c = (a^2𝓗(e,e)+q^2𝓗(v,v))/(a^2+q^2) >= c'mu. *The entries of D are the entries of U times q/a or a/q; mu does not occur in a denominator.* So |Q| <= C uniformly in mu, and only the gap 𝓗-Re Q = cI is of size mu. This answers question 1 of Section 16.
(ii) *Size.* Re S-psi = delta_K e·X (only for the packet p_1) - ½c|X|^2+O(|X|^3); the cubic term is absorbed for |X| <= R_1 mu, and K delta_K|X|-¼Kc|X|^2 <= K delta_K^2/c = O(1) because K delta_K^2 = mu. So |e^{KS}| <= Ce^{K psi}exp(-c''K mu|X|^2) on the whole support, and at the cut-off |X| ~ R_1 mu the gain is exp(-cK mu^3) <= exp(-cK^{eps_0}). This is the only place where K mu^3 (and not K mu) is needed.
(iii) *Residual.* A Taylor remainder of order L costs K^2 sup|X|^L exp(-cK mu|X|^2) <= CK^2(K mu)^{-L/2} <= CK^{2-eps_0L/2}: any power of 1/K after a finite number of terms, for every mu >= K^{-(1-eps_0)/3}.
(iv) *Jets.* For real (lambda, w) the n complex numbers lambda+w·p_a give 2n real equations; imaginary parts: w·v and w·(v+eta e_j) (loss 1/eta ~ 1/mu), real parts: lambda+w·e and lambda+(1+delta_K)w·e (loss 1/delta_K = (K/mu)^{1/2}, the larger one). Errors O(1/K) are smaller than delta_K. So the least singular value is >= c(mu/K)^{1/2}, a fixed power of N, whatever L is.
(v) *Test (own code, `audit_code_B/packets.py`; Taylor equations solved by least squares, not by the formulas of the file; n = 3, random variable coefficients, L = 6, J_1 = 2; sampling radius min(12/(K mu)^{1/2}, 0.05 mu)).* The quotient residual/(K^2(K mu)^{-L/2}+K^{-J_1}) should be bounded uniformly in K and mu. Found: 2.85, 3.02, 3.44 (times 10^7) for mu = 1, K = 10^5, 10^{5.5}, 10^6, and 3.44, 3.11, 2.94 for K = 10^6, mu = 1, 0.7, 0.4. In all cases |Q| <= 2.33, gap/mu = 0.167, sup|e^{K(S-psi)}| <= 18.5, sigma_min/(mu/K)^{1/2} = 0.577. So both the K- and the mu-dependence are as claimed.

### 4.2 Saddles (Section 6): VALID

(i) *Identity.* zeta = Z_2+iZ_1: 4 d_zeta d_zetabar = d_1^2+d_2^2, f = e^{zeta^2/2} is holomorphic in zeta, so Delta(Pf)/f = Delta''P+4 d_zetabar(d_zeta+zeta)P. The second operator lowers the degree in zetabar by one, so it is nilpotent on polynomials of bounded zetabar-degree; Delta'' has the right inverse Gamma (this needs n >= 3) and acts on other variables. The Neumann series is finite. For n = 2 the statement is false (R = 1: the coefficient P_1(zeta) of zetabar would have to satisfy P_1'+zeta P_1 = 1/4, impossible for a polynomial), so the use of n >= 3 is real and correct.
(ii) *Scale.* On |Z| <= CN^delta the m-th correction is kappa^{-m/2}(1+|Z|)^{E_m}, and the residual is kappa^{-(M-1)/2}N^{delta E(M,J)}. M is chosen from D and J first; E(M,J) counts degrees only (it does not depend on N, k, tau or on the profile); then delta <= 0.1 theta/E(M,J). No circle.
(iii) *Comparison.* a-a_2 = a_1-a = ½(a_1-a_2) >= ¼c_0A_k gives Phi-Phi^c = -M_0+O(1)+(a positive definite form of size comparable with |Z|^2); hence the saddle function dominates by e^{N^{2delta}/2} for |Z| <= N^delta/3 and is dominated by e^{-2N^{2 delta}} for |Z| >= C N^delta. Packets are centred only at |Z| >= c N^delta, where K_z ~ N^{2 delta} and the margin is a constant, by the last clause of (S4).
(iv) *No common zero.* |∇Re f| = |zeta||f| and Re f = |f|cos(Z_1Z_2), |Z_1Z_2| <= |zeta|^2/2: max(|Re f|,|∇Re f|) >= 0.87|f|. The correction is o(|f|) in C^1. The packets are N^{-E_2} smaller where Phi <= Phi^c-E_2 log N; where this fails, the point is a centre of a packet and the Gaussian argument applies with the saddle function as a deterministic shift. No region is left out.
(v) *Test (`audit_code_B/saddle_check.py`).* Linear algebra on polynomials: for n = 3 the equation Delta(Pf) = Rf is solvable for all 27 monomials R = zeta^a zetabar^b w^c, a, b, c <= 2 (residual 10^{-14}); for n = 2, R = 1, an exact rank test shows that there is no polynomial solution of zeta-degree <= 12.

### 4.3 The lower bound |U|+|∇U| >= N^{-B}W with B independent of D (Section 9): VALID

It comes from randomness, not from Sard. At a point x in A_4 the vector (U,∇U)(x) is a fixed vector plus a centred Gaussian vector. One packet family with centre z, d(x,z) <= N^{-9}, alone gives Var(lambda U+dU·zeta) >= N^{-3}e^{2Phi(x)}(lambda^2+|zeta|^2), by 4.1(iv); the other packets and the deterministic terms (w_N, islands, saddles) cannot reduce the variance. So the density of (U,∇U)/W is <= N^{(n+1)(E_2+3/2)}, and P(|(U,∇U)|/W <= 2N^{-B}) <= CN^{(n+1)(E_2+3/2-B)}: the exponent of the gain is n+1, the number of points of a net of mesh N^{-B-E_3} is N^{n(B+E_3)}: the exponent of the loss is n. The union bound converges as soon as B > nE_3+(n+1)(E_2+3/2). *Where could D enter?* (a) In the number of packets: no, the net 𝒩 has mesh N^{-9}. (b) In sup bounds (E_1): |Z| <= Ce^{Phi} with C = C(D), the exponent does not change. (c) In the lower bound of the jets: (5.2) has the exponent of (mu/K)^{1/2}; C, c, K_0 depend on L(D), not the exponent. (d) Through delta: K_z >= cN^{2 delta} is used only for the residual (number of Taylor terms ~ D/delta^2) and for K_z -> infinity. So B = B(n). With B, E_1 fixed, D is chosen from Section 11, then M, delta, L. The order is consistent.
The four regions cover S^n: r >= t_1; t <= r <= t_1 (split by the size of e^{Phi}/r^N); r < t: islands (split by "centre of a packet and Phi > Phi_i-E_2 log N"), saddle balls (split by Phi > Phi^c-E_2 log N), and the rest, where W = e^{Phi} and x is a centre. In the split of the islands the point is Lemma 4.5(b): a point of I_i that is reached by a packet with Phi(x) > Phi_i-E_2 log N is within C(log N)tau^{-2}/(HN) << c_8tau^2/N of the boundary, hence is itself a centre.

### 4.4 Exact correction (Section 11): VALID for every n >= 3

(i) R = (Delta+Lambda)U, f = R/(N^2U^2+|∇U|^2). Then div((1-fU)∇U) = Delta U-U div(f∇U)-f|∇U|^2 = -Lambda U[1-Lambda^{-1}(N^2fU-div(f∇U))]. So U solves div(beta∇U)+Lambda sigma U = 0 exactly. *The lower bound of point 2 is used here and only here (and in Lemma 13.1):* it makes the denominator >= ½N^{-2B}W^2 > 0, so f, beta, sigma are C^infinity everywhere, also at the zeros of U, and |∇^j(fU)| <= N^{-D+E_4(j+2)}; W cancels (one power from R, one from U, two from 1/𝒟) and is never differentiated.
(ii) A conformal metric w g has conductivity w^{(n-2)/2} and density w^{n/2}; so one needs density = conductivity^{n/(n-2)}. With u = U/v: conductivity q = beta v^2, density d = sigma v^2+Lambda^{-1}v div(beta∇v). The relation d = q^{n/(n-2)} is the equation -div(beta∇v)+Lambda beta^{n/(n-2)}v^{(n+2)/(n-2)}-Lambda sigma v = 0. Its linearization at v = 1 is -Delta+(4/(n-2))Lambda, positive, with inverse H^{l-2} -> H^l of norm <= 1 (spectral theorem, sup_mu (1+mu)/(mu+4Lambda/(n-2)) <= 1). *There is no small divisor and no resonance*; the contraction needs only N^2·N^{-Q} << 1.
(iii) So for r < a the new metric is conformal, g^ = q^{2/(n-2)}g. In the collar a < r < a' the factor v is cut off, d != q^{n/(n-2)}, and the determinant is repaired in the n-1 directions orthogonal to ∇u, on which the equation of u does not depend: A = q(Id+(m-1)P_perp), det A = q^n m^{n-1} = d^{n-2}. There u = w_N/v~ and |∇u| >= cNr^N > 0; the projection costs N^k in C^k, paid by Q = P+k+3.
(iv) Signs: u = U/v~ with v~ > 0. Exterior: g^ = g_*, u = w_N for r >= t_3.
All formulas were recomputed by hand; the correction is an exact identity, not a perturbation series.

### 4.5 One metric for infinitely many eigenfunctions (Sections 12, 14): VALID

The danger would be that stage j+1 destroys the eigenfunction of stage j. The proof does not try to keep the old eigenfunctions exact; it keeps an *open* property. After stage j the eigenvalue Lambda_{N_j} of g_j is simple (Prop. 12.2 changes the metric only in {t_3 < r < t_4}, where u = w_N and the metric is round, by a trace-free field that annihilates ∇u; so u stays an eigenfunction with the same volume form and the same sign set). For a simple eigenvalue the eigenvalue and the normalized eigenfunction depend continuously on the metric in C^infinity; {u = 0} has measure 0 and x_0 is a transversal zero; so P(h;N_j,eps_j) (strict inequality) holds in a C^infinity neighbourhood of g_j. Stage j+1 works inside a closed ball 𝔹_j contained in this neighbourhood. So:
- quantifiers: g_j is fixed before N_{j+1} is chosen; all constants of stage j+1 (which depend on all derivatives of g_j) are fixed before N_{j+1} -> infinity; no uniformity in j is needed or claimed;
- the collars: R_{j-1} < t_0' < … < t_4 < R_j, R_j increases to R_* = sqrt(eps_1)/2; g_j is round for r >= R_j, so w_N is exact there at the next stage; (4.5) needs only r <= R_*;
- the limit g_infinity lies in all 𝔹_j, is smooth (𝖽 complete) and is a metric (𝔹_0 lies in the open set 𝒪∩𝒱(eta_0)); P(g_infinity;N_j,eps_j) holds for all j. The f_j are eigenfunctions of g_infinity itself, with lambda_j within 1 of Lambda_{N_j}, not exactly equal to it.

### 4.6 Transition to w_N and the zero x_0 (Lemma 13.1): VALID

For t_0' <= r <= t_0 the cut-off of w_N costs r^N <= e^{-cN}e^{NF_t(r)}; the packets are centred for r <= t_1 and live in r < t_2; for t <= r <= t_1 both functions are present, and the point is in A_1 or in A_4 according to the size of e^{NF_t}/r^N. For r >= t_1 the packets are e^{-cN}r^N. The lower bound for w_N itself is |w_N|+|∇w_N| >= r^{N-1}, exact on the round part.
Existence of a zero near y_0: if u = U/v~ had one sign in B(y_0,E_5 log N/H), Harnack (exact equation, scaled potential term lambda_0(E_5 log N/H)^2 << 1) would give |u|+|∇u| <= N^{3+E_1}e^{Phi_0} at y_1, while W(y_1) = e^{Phi_0}N^{(3/16)eps_1E_5}; with (9.1) this is false for E_5 = 6(B+E_1+4)/eps_1. Both (9.1) and the exactness are needed here, and both are available. The zero is transversal by (9.1).

## 5. Consistency with known theorems, doubling index

A profile with H*(oscillation of phi over a dyadic scale) >> N would contradict the bound C(g)√lambda of Donnelly and Fefferman for the doubling exponent. Definition 1.1 allows A up to tau^{-2}, and H tau^{-2} can be larger than N when eps_1 < 1/11. So I tested whether such a profile can exist. It cannot; condition (J) is an infinitesimal three-ball theorem:

**Lemma A (three-ball property of profiles).** Let phi* = phi on Omega, phi* = l_i on I_i (i >= 0), phi* = 𝔪^{eps_1} on Q^ outside Q_0 and I_0. For a closed ball B(y_0,R) in Q^ = {|y'|<3, |y''|<3} the function m(r) = max_{|y-y_0|=r} phi* is a convex and nondecreasing function of log r, 0 < r <= R. If |y_0'|, |y_0''| <= 1/2, then m(r)-m(r/2) <= 3 for all r <= 2.
*Proof.* phi* is continuous. If m is not convex in log r, there are w(r) = a log r+b, r_1 < r_2 with m <= w at r_1, r_2 and max_{[r_1,r_2]}(m-w) = c > 0, attained at some r in (r_1,r_2). Take y_1 with |y_1-y_0| = r, phi*(y_1) = m(r). Then phi*(y)-w(|y-y_0|) has a local maximum at y_1. (1) y_1 in int I_i: phi* is constant near y_1, so w' = 0, a = 0. Then phi* <= b on both boundary spheres and l_i = b+c is the maximum of phi* on the annulus; the component of I_i that contains y_1 lies in the open annulus, and at a point of its boundary phi* takes values > l_i outside; contradiction. (2) y_1 in the boundary of I_i: near y_1 phi* = max(phi,l_i) >= phi (Lemma 4.4), so phi-w has a local maximum at y_1, and we are in case (3). (3) ∇phi(y_1) != 0: ∇phi = w'e_r, so nu = ±e_r, and D^2phi <= w''e_r⊗e_r+(w'/r)(I-e_r⊗e_r) gives D^2phi(nu,nu)+D^2phi(v,v) <= w''+w'/r = 0 for all unit v ⊥ nu, against (J). (4) y_1 = p_k: w' = 0, so D^2phi(p_k) <= 0, against (S4). So m is convex in log r; it is bounded as r -> 0, hence nondecreasing. For the last claim: the sphere of radius 1 about y_0 meets {y'=0}, so m(1) >= l_0 > 0, and m(2) <= max over Q^ <= 3 (phi has no local maximum, so phi* <= 1 on Q_0, and 𝔪^{eps_1} <= 3); by convexity m(r)-m(r/2) <= m(2)-m(1) <= 3. ∎

**Doubling exponents of f_j** (N = N_j, theta = 1-eps_1, beta(B,f) = log(max_B|f|/max_{½B}|f|)). From (8.3), (9.1) and the interior gradient estimate, log max_B|U| = max_B log W+O(log N) if the radius is changed by a factor 1+1/N^{O(1)}, and |log W-(Phi_*+H phi*)| <= M_0+O(1) with M_0 = N^{2 delta} <= N^{0.1 theta}.
(a) *Balls about points of D_j with radius rho s_0/N, N^{-C} <= rho <= 1:* beta <= H(m(2 rho)-m(rho/2))+M_0+C log N <= CN^{1-eps_1}. No negative power of tau appears.
(b) *D_j itself:* at y_0 = (r_0,0,…,0) Lemma 4.3 gives ¾A_0r <= m(r)-l_0 <= (5/4)A_0r for r <= c tau, A_0 = eps_1r_0^{eps_1-1}; so m(r)-m(r/4) >= (7/16)A_0r at r = c tau, and by convexity m(1/8)-m(1/16) >= c'tau. Hence cN^{0.95 theta} <= H·c'tau-M_0-C log N <= beta(D_j,f_j) <= CN^{theta}.
(c) *Larger balls B(x_j,r), 1/N << r <= t:* beta ~ N(F_t(r)-F_t(r/2)) = (N/(2eps_1))(r/t)^{eps_1}(1-2^{-eps_1}), which grows from ~N^{1-eps_1} at r ~ 1/N to at most (N/2)log 2 at r = t; for r > 2t (w_N) it is N log 2.
So beta <= CN ~ C√lambda on all scales, nondecreasing in the radius, as Donnelly–Fefferman and the monotonicity of the frequency require. There is no contradiction with unique continuation. (In 15.2 (iii) of the file "about N^{1-eps_1}tau^{-O(1)}" should be replaced by these bounds, see Section 3.)

**Other theorems.**

| Theorem | What it demands of f_j, D_j | Check |
|---|---|---|
| Mangoubi: ratio >= c<beta>^{1-n}, hence >= c lambda^{-(n-1)/2}, all smooth metrics | the ratio cannot be below c·beta(D_j,f_j)^{1-n}, and beta(D_j,f_j) <= CN^{theta} | the claimed upper bound N^{-2c}, 2c <= theta/25, is far above cN^{-(n-1)theta} |
| Charron–Mangoubi (Thm 1.1, d >= 3): the ball of radius c lambda^{-1/2}(log lambda)^{-(n-2)/2} about the maximum point of a nodal domain lies in it | a positive nodal domain that meets D_j has its maximum outside D_j | forced anyway: no nodal domain fits into D_j (issue 5); the envelope has no local maximum (J) |
| Logunov: H^{n-1}({f=0}∩B(x,r)) >= cr^{n-1} at a zero x, r <= c lambda^{-1/2} | nodal volume of D_j not small although {f_j>0} is small | see the next line |
| Linear lower bound c·beta for the nodal volume (known for harmonic functions: Logunov–Priya–Sartori up to beta^{-eps}, Wang; not known for smooth metrics) | nodal volume (units of D_j) >= cH | the local frequency in Omega is H\|∇phi\|, so the nodal volume is of order H∫_Omega\|∇phi\|; and ∫_Omega\|∇phi\| >= c(n,eps_1,r_0) *for every profile*, however small V is: on each ray y' = s e^{i alpha}, y'' fixed, phi* rises from r_0^{eps_1} to 1 and is constant on the islands |
| Donnelly–Fefferman, quasi-symmetry on a fixed ball (analytic metrics) | nothing: D_j shrinks, g is not analytic | no conflict; on a fixed ball the islands are invisible (they lie in a tube of radius ~1/N) |
| Wang / part (a): harmonic functions satisfy ratio >= c(log beta)^{1-n} | f_j/v_0 is N^{-1}max\|f_j\|-close to a harmonic function on D_j | the islands have the level e^{-cH} max\|f_j\|, much smaller than this error; no conflict |
| Nazarov–Polterovich–Sodin, n = 2: ratio >= c/(log lambda (log log lambda)^{1/2}) | the power version must fail for n = 2 | it does, at two independent places: Lemma 6.1 is false for n = 2, and the relation d = q^{n/(n-2)} has no meaning; in Part I a third direction is needed |

*A by-product for Part I.* The fourth line gives sup_Omega|∇phi| >= c/V. So V <= C tau^{c_V} together with |∇phi| <= C tau^{-a} forces c_V <= a. Part I has a = 1/100 and c_V <= 1/4000: consistent.

## 6. The question of the sheet; what is open

The source (Section 7.4 of Nazarov–Polterovich–Sodin) asks to extend their Theorem 1.4 and to explore the local asymmetry of the sign of eigenfunctions in higher dimensions; part (b) of the sheet asks for the optimal lower bound in terms of lambda. Theorem R together with Part I (Theorem 1 of `constructor_A.md`, checked by another auditor) gives the *type* of the answer for the class of all smooth metrics in every dimension n >= 3: a negative power of lambda, not a logarithm. The balls are those of the question (centre at a zero with f_j changing sign there, so {f_j>0} meets ½D_j), the metric is one fixed smooth metric, and the eigenfunctions are exact. So the logarithmic bound that holds for real-analytic metrics does not extend, and dimension 2 is different. Without Part I, Theorem R alone says nothing about the question, because the existence of profiles with small V is the whole gain. Still open: the exponent (c <= alpha_n <= (n-1)/2, see Section 3, item 3); the behaviour for a given or a generic metric, and for classes between analytic and smooth (Gevrey, quasi-analytic); manifolds other than S^n and products with S^n; balls of radius >> lambda^{-1/2}, in particular quasi-symmetry on a fixed ball for smooth metrics, n >= 3.

## 7. Novelty and credit

Web searches (29 December 2026; local asymmetry, volume of the positivity set, sign distribution, smooth metrics, dimension >= 3, power of the eigenvalue, wave packets/islands; follow-up work on the two September manuscripts): no earlier upper bound for the positivity volume for smooth non-analytic metrics in dimension >= 3. Nearest: Mangoubi (arXiv:math/0703663, Theorem 1.2: lower bound c lambda^{-(n-1)/2}, quoted correctly), Wang (arXiv:2609.11444, harmonic functions only), Charron–Mangoubi (arXiv:2306.00159, Theorem 1.1, quoted correctly), Muirhead–Wigman (arXiv:2604.22567, random eigenfunctions), Logunov–Nazarov (announced, surfaces). Two papers record the opposite expectation (Section 3, item 4). Verdict: NEW AS FAR AS I CAN TELL. The credit given in 15.5 is adequate: I compared Section 11 with [A1, Lemma 4.1–Proposition 4.4] (n = 3): the same formulas for beta, sigma, the conjugating factor and the determinant repair; the version here is the correct extension to n >= 3, with a derivative loss N^{4j} instead of N^{j}; Sections 12 and 14 follow [A1, Lemma 5.1, Proposition 5.2, Lemma 6.1, Proposition 6.2] as stated. The islands, the saddle functions (Section 6), the envelope r^{eps_1} at Sigma and the use for signs are not in [A1], [A2].

## 8. What was not checked

The existence of stratified profiles (Part I); the manuscripts [A1], [A2] themselves (no statement of them is used); numerical values of constants; the scripts in `code_B/` were read, not rerun (they are not used in the proof).
