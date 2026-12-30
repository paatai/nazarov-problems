Curated by Paata Ivanisvili

# Hostile audit of Theorem L, Corollary L1, Theorem K (light places, planes; N041/N045/N050)

Text audited: EX/n050_EL_audit_version.md, md5 ce9a20ff10ecabf30641d02185ed16f2 (checked). Used as proved: Theorem N (constructor_E_N.md, md5 563a855e3ac2169b0ae6e2dd58f685a2) and Lemma A, Corollary C of n050_EN_audit_hostile.md.
Started 30 December 2026, 07:34 Pacific time; skeleton 07:34 PST.

## 0. Verdict table (07:52 PST)

**Overall: VALID WITH FIXES.** No false statement among the numbered claims for *nice* measures; every fix is written out in Section 2. Two points are more than cosmetic: (1) in Proposition 4.4(e),(f) the written martingale argument is not adapted to the filtration (repaired by Fix 1, Fix 2); Theorems K and L depend on it; (2) the last sentence of Corollary L1 and the paragraph "Meaning" apply the result to the random measures of constructor C, which are only *admissible*, not nice; there Theorem L does not apply as stated, and for general admissible measures it is false (repaired by Fix 4).

| Claim | Verdict | Remark |
|---|---|---|
| Lemma 1.1 (states, compactness, energies) | VALID | the tail error of the text EN is repaired: mass at infinity is part of the state |
| Section 2.1, 2.2; Proposition 2.1; Corollary 2.2 | VALID | (2.3), (2.6) also tested numerically with mass at infinity |
| Lemma 3.1 (uniform frequency of flat scales) | VALID | one cosmetic word |
| Lemma 4.1 | VALID | |
| Lemma 4.2 | VALID WITH FIXES | "c_j -> 0" is false, harmless; Fix 5 |
| Lemma 4.3 | VALID WITH FIXES | "scaled" -> covering; Fix 6 |
| Proposition 4.4 | VALID WITH FIXES | GAP in the written proof of (e), (f): not measurable; closed by Fix 1, Fix 2 |
| Theorem K(a), and (NM) | VALID (given 4.4) | false for admissible measures |
| Theorem K(b) | VALID WITH FIXES | ball B(z_0,Cr_0) instead of B(z_0,r_0); Fix 3 |
| Lemma 5.1 (mass at infinity) | VALID | |
| Lemma 5.2 (dense smaller balls) | VALID | |
| Proposition 5.3 | VALID | one word in Step 5 |
| Theorem L | VALID (given 4.4) | constants depend on s, d only |
| Corollary L1, the three inequalities for nice nu | VALID (given 4.4) | |
| Corollary L1, last sentence (conservative laws of constructor C) | GAP, closed by Fix 4 | measures there are admissible, not nice |

## 1. Log of the steps

### Step 1 (07:43 PST). Section 0, Corollary L1, states and Lemma 1.1

* **Corollary L1 from Theorem L: OK.** b(r) = int min(1,(r/|y-x|)^{s+1})dnu = r^s(D+A), rb' = (s+1)r^sA <= (s+1)b/(1+eps_0). kappa = (s+1)eps_0/(1+eps_0). If D < eps_0A at one place, Theorem L gives a set of positive measure with int D^2dt/t < infinity. The constants depend on eps_0, s only.
* **States, compactness, rescaling: OK.** S is the probability P = (1+|y|)^{-s-1}lambda+sigma on the compactification X^. The rescaled state is the image of g_{z,r}P/int g_{z,r}P under y -> (y-z)/r, with g_{z,r}(y) = [(1+|y|)/(1+|y-z|/r)]^{s+1}, which is continuous and positive on X^ (value r^{s+1} at infinity), and the map extends to the sphere as the identity. So (S,z,r) -> S^{z,r} is continuous, the denominator is never 0, (S^{z,r})^{z',r'} = S^{z+rz',rr'}, Z is compact and closed under rescaling. **The error of the text EN (tails) is repaired here:** masses that escape to infinity are kept as sigma, and their tidal field L_S enters the equation (c). The example of the EN audit (two light planes between heavy ones) is a state with sigma != 0 and satisfies (c).
* **Lemma 1.1(a): OK.** Lemma A with nu(B_R) <= (1+R)^{s+1}, tail <= 1: int phi^2|G| <= 2 int phi^2|F|+2e(q+3), |F| <= Cq^{s+2}. Homogeneous form (1.1): Theorem N for tau nu, divide by tau^2, tau -> infinity (only the term int phi^2 dnu is lost). e(q) <= (1/2)e(q+3)+Cq^{2s+3}; niceness is used only for 2^{-l}e(q+3l) -> 0, so C does not see Lambda. Passage to Z by lower semicontinuity (open sets, slightly larger radii).
* (b) OK. (c): DK(-y) = J(y)(I-(s+1)y^y^^T); |y|^{s+1}(1+|y|)^{-s-1} -> 1; the vectors c_j converge because lambda != 0. OK. (d) energy of order s-1 >= dim W is infinite. OK.

### Step 2 (07:45 PST). Section 2.1, 2.2: potential, identities, critical exponent

* The kernel |X|^{1-s} is the fundamental solution of div(|y|^a grad) in R^{n+1} with n+1+a = s+1. L_a q = 0: x-part (1-s)tr L', y-part -(1-s)tr L'. For masses at infinity the expansion of |X-w|^{1-s} gives ((1-s)/2)[|x|^2+y^2-(s+1)(t.x)^2]; tr L' = n-s-1 = -(1+a) per unit of sigma in the directions of W: agrees with q. OK.
* (2.2): inner variation; right side 2c_0 int Y'.grad_x U dlambda. Mollification in x only, N*g*g <= CN since N is an A_1 weight on R^n (s-1 < n). OK also for a < 0. (2.3) from Y = (X-z)h(|X-z|): coefficient 2-(n+1)-a = 1-s. (2.4), (2.5), (2.6), (2.7) derived again: W_g' = r^{1-s-2g}{2 int(d_rho U)^2-4gE/r+2gc_0M/r+2g^2H/r^2} = r^{1-s-2g}{2I_g-2gc_0M/r}. OK. E, H are absolutely continuous in r.
* **Numerical test** (check_section2.py): s = 1.5, n = k = 2, lambda = two parallel lines held apart by a quadratic field, i.e. a state with sigma != 0. (2.3) and (2.6) hold to 3e-4 for four centres on and off the lines (M != 0 in two cases), the flux identity to 1e-7. So the signs of q, c_0 and M are right also with mass at infinity.
* (2.8): lower bound mu_r <= C_O (monotonicity (2.3)) times int mu_r <= C_O r^{z_0}; upper bound by Hoelder. n+1-s < 2. OK.

### Step 3 (07:45 PST). Proposition 2.1 and Corollary 2.2

* Step 1 (Patterson weights): p_j = min(h,j) satisfies 1 <= p_j <= r^{-e_0}, |rp_j'| <= e(r)p_j, Z_j finite and -> infinity; parts r > r' bounded. OK.
* Step 2: <mu^2>_i^{(l)} <= C needs g_j-1/2+e_0/2 < g(chi_5), true as g(chi_5) > g_loc-1/4. Hardy by Schur, the weight p_j costs e_0/2 in the exponents; b = g_j >= z_0/4 and b = 2-g_j >= s+1-n > 0. The gradient estimate: int X.G_r dlambda = ((s-1)/2)int int K eta.(X-X') from 1.1(c); each step costs one factor r, that is g_j-l/2 -> g_j-(l+1)/2 and chi_i -> chi_{i+1}; 4 steps give the exponent g_j-2 < 0, p_jr^{4-2g_j} is integrable, r|G_r| <= C. For i = 1 five functions chi suffice. No absorption is needed. OK.
* Step 3: antisymmetry of M gains |chi-chi'| <= Cr, i.e. exactly one half in the exponent, where everything is bounded (index (1)). OK. (2.11) after partial integration: the term with p_j' is o(Z_j) because e(r) -> 0. OK.
* Step 4: (iii) uses I_g <= 2E'+2g^2t^{-2}H for the part with chi_1; OK. Step 5: f arbitrary in "2f[..]-f^2" linearizes the square, so only V_jlambda_j -> V'lambda' is needed (Lemma 1.1(b)). (2.12) gives homogeneity about almost every, hence every point of supp lambda'; two centres give translations; lambda' = cH^{n'} on a plane, n' = s-1+g_c in (s-1,n]. sigma' = 0 since tr L' = (n-s-1)sigma'(sphere) and s is not an integer. OK.
* Corollary 2.2: finite covering, g(O) = n+1-s. OK.

**Lemma 1.1, Proposition 2.1, Corollary 2.2: VALID.**

### Step 4 (07:45 PST). Lemma 3.1 (frequency of flat scales): VALID

* Negation and normalization: S_j in Z, N_j -> infinity, lambda_j(|z| <= 2) >= e_1; translation by at most 2 inside W, so the old ball lies in |z| <= 4 < R_j. (S^{z_0,1})^{z,r} = S^{z_0+z,r}: the count does not change. R_j: only t <= 1 is needed (for large t the bound Ct is false; cosmetic).
* Chain: the law of z given (u,Q_i) is lambda_j|Q_i normalized if Q_i lies in B_j; boundary cubes cost Cr_0^i, summable; so |P_jT-P_j| <= C/N_j. OK.
* (i) no loss of mass in the limit: P_j(lambda(Q^0) <= t) <= Ct sum_Q m(Q) and sum_Q m(Q) <= C, because s+1 > n (near masses) and l^{s+1-n} <= 1 (far masses and sigma_j). This is the point where a state with all its mass at infinity could have spoiled the argument; it cannot. OK.
* (ii) the uniform shift u gives E lambda(O_t) <= Ct/r_0. So T is continuous P-almost everywhere and PT = P. OK. (iii) E_{P_j}Th = N_j^{-1}sum_i P(fl_n(S_j^{z,l_i}) >= d_1)-O(1/N_j) >= c; Th is upper semicontinuous P-almost everywhere. OK.
* (iv) E I_0 <= n log(1/r_0) (entropy of 2^{nN_1} cells), and the Birkhoff limit is >= n log(1/r_0) almost surely by Corollary 2.2 for P-almost every S_0 (here (NM) enters for n = k). Equality of the means forces equal masses of all subcubes at all levels, so lambda|Q^0 is a multiple of Lebesgue measure. (v) then flatness at small scales, against (iii). OK.
* Dependence: N_* depends on s, d, N_1, d_1, e_1 by compactness of Z only. No Lambda. OK.

### Step 5 (07:45 PST). Lemma 4.1, 4.2, 4.3

* **Lemma 4.1: OK** (exponent (s+1)+2 = s+3).
* **Lemma 4.2: VALID WITH A SMALL FIX.** "c_j -> 0" is false in general: the normalization subtracts K(-y) for |y| > R, and if the limit plane W does not contain the origin (the centre of the cube) then R_lambda(X) = c_lambda.int X dlambda with c_lambda = p_0 int_{|y|>R}|y|^{-s-1}dlambda, p_0 the foot of the perpendicular from 0 to W. What is true: c_j -> c_lambda, bounded. (4.3) and (i) need only boundedness; in (ii) the same constant is contained in F, F-c_lambda = c'x_*|x_*|^{n-s-1}, so it cancels and the conclusion theta = 0 stands. In (4.3) the constant vector int_{|y|>R}J(y)p_j dnu_j is also part of a_j. Text of the fix in Section 3.
* (i): coefficient of a(q+5) independent of q: D(q+3) <= C a(q+5)+C_q(1+|a_j|) with C = C(s,d), since the cut-off acts only on pairs near |x| ~ q; C_q polynomial, a(q) <= h_j^{-2}C_q, iteration to infinity converges. OK. Theorem N is applied to phi|v_j|, G = F-c_j bounded by C_q. OK.
* (ii) stray masses: pairs of two stray points O(r^{1-s}h_j^2), near pairs C r^{z_0} by (i). OK. (iii) Poincare on cells of side t, C t^{s+1-n}: s+1 > n. OK. (iv) operator (-Lap)^{(s+1-n)/2}, order in (0,2); v polynomial with 2p+n < s+3, p <= 1. OK. (v) gain C_3r_0^{s+1-n}, weight exponent s+3. OK; r_0 is fixed before e_2.
* **Lemma 4.3: OK**; "scaled" should be "cover Q^0 by C(d) balls of radius 2 and use Lemma 3.1 for S^{z_b,1}", because a dilation by a factor that is not a power of r_0 changes the scales r_0^i.

### Step 6 (07:46 PST). Proposition 4.4 (planes persist) and Theorem K

* Order of the constants, no circle: (s,d) -> r_0, b' -> e_4 -> N_2 -> t (j_1) -> L_1, e' -> j_0, A -> L_0 -> e_2 = e_4/L_0 -> d_1 -> e_1 = ce_4/L_0 -> [p, see below] -> N -> w_1, w_3 -> w_2 (p_0 <= 1/4) -> K -> w. C_5 and e^b depend on s, d only, so (b+1)C_5e_4 <= (log 2)/2 can be reached.
* (a) counting only at levels in N_2Z; sum_{Q in V_i}m(Q) <= C needs n+e_4 < s+1 both for near and far masses. OK. (b) union bound over V_I: sum_I r_0^{e_4I}. OK. (c) (1+q)/(1+q/r_0) <= r_0(1+1/L_1) for q >= L_1. (4.5): (s+1-b'-n+e_4)L_I <= 3e_4I+nH_I+C(K+1), coefficient >= 3(s+1-n)/4 > 0. OK.
* (d) digits of (z-u)/r_0^i for fixed z: independent, u has bounded density; events at i depend on j_1 digits; Chernoff. Telescoping: sum log(c_i/b_i) <= 2j_0log(C/b_I), c_i = nu(B(z,L_1l_i)), b_i >= c_{i+j_0}. OK. Then "light but not truly light" happens at most 2e_4I+CK times. OK.
* **(e) GAP IN THE WRITTEN PROOF, REPAIRABLE.** n_j counts the steps i in [i_j,i_j+N) with fl_n(nu^{z,l_i}) >= d_1. This depends on the point z itself, not only on the cube Q_{i_{j+1}}. So n_j is not F_{i_{j+1}}-measurable, and exp(c sum(n_j-2e_4N)) is not adapted: the claim "supermartingale" is false as written. Repair (complete text in Section 3, Fix 1): replace n_j by an F_{i_j+N}-measurable majorant n_j' with the same conditional bound, using the uniform continuity of S^{x,1} and d_1/2 in Lemma 4.3.
* (f) has the same defect (flatness at z); it disappears if "flat" is replaced by "fl_n(nu^{x,l_i}) <= d_1 for some x in Q_i", which is the hypothesis of Lemma 4.2 (Fix 2).
* (g) h(Q_I) <= h_0e^{(b+1)C'K}e^{-(log 2)I/2}, against w_2e^{-(log 2)T/4}. OK. Conclusion limsup|log m_r/log r-n| <= Ce_4. OK.
* **Theorem K(a): OK** (m_r(z) <= C Lambda r^s against r^{m+(s-m)/2+o(1)}; Lambda enters only qualitatively, w_m does not depend on it). (NM) follows. **Theorem K(b):** the proof gives G in B(z_0,Cr_0), C = C(d), not in B(z_0,r_0) (Fix 3).

### Step 7 (07:47 PST). Lemma 5.1 (mass at infinity): VALID

* Virial idea: along an eigenvector e of L_S with positive eigenvalue l both the mutual repulsion J(x-y)|v-v'|^2 and the field l v push outwards, so v = x.e-b = 0. The number of eigenvalues <= 0 is at most s+1, since g_i >= 1/(s+1), sum g_i = 1; hence <= k. OK.
* Scaling: for S^{0,q}, q -> infinity: sigma-part -> 1 after normalization, l -> l/sigma(sphere), e_* -> 0, and c^{(q)} -> 0 because int_{1<|y|<q}|y|^{-s}dlambda = o(q) (from int|y|^{-s-1}dlambda < infinity). So "length <= 1" is right. b = c.e/(l+int_{|y|>1}J) is bounded. OK.
* Set P: 4|x-y| <= 1+|x|+|y| gives |x-y| <= 1+|x| and 1+|x|, 1+|y| comparable; |grad log f| <= C/(1+|x|) with C independent of X. Near part >= D/8-Cu. OK.
* Far pairs, checked shell by shell (x in shell j, y in shell i): |y| >= 4(1+|x|): 2^{-j}2^{i(s+2)}2^j2^{-i(s+2)} = 1; |y| < 4(1+|x|): 2^{(i-j)(s+2)}+2^{i-j} <= C as i <= j+3. No decay in |i-j| is needed: Cauchy-Schwarz in both sums with sum w_i <= Ce_* gives C e_*(A_XA)^{1/2}. OK. The pairs |y| >= 4(1+|x|) are never in P, and there |y| > 1. OK.
* u: Theorem N for lambda at the scale q/16; lambda satisfies (n1) by 1.1(c), with the field L_Sx-c included, |G| <= Cq for q >= 1 since c <= 1. Rescaling factors a^{s-1}, a^s, a^{s+1} checked. Pairs |x-y| <= q/16 with x in supp psi_i lie in P. u < infinity: exponent (2s+3)-3(s+3) < 0. OK.
* End: 0 >= D/8-Cu-C e_*A+l_0A_X with t = t(s,d,l_0) first, then q -> infinity (e_* -> 0). The field changes with q, but one q with A = 0 is enough. OK. (5.1) for Y = f^2v by cut-off, absolutely convergent. OK.
* Test: two m-planes at distance h with the tidal field L_Se = -C_se of the EN example: k = m+1 eigenvalues <= 0, support spans exactly k dimensions. The bound is sharp.

### Step 8 (07:48 PST). Lemma 5.2, Proposition 5.3, Theorem L

* **Lemma 5.2: VALID.** nu_j(B_{R_*}) <= C_*M_j by covering with unit balls (hypothesis nu(B(x,1)) <= 2M_j), T_j ~ 1. Energy: coefficient C_1't^{z_0} of e_j(q+3) does not depend on R_*; t = M_j^{1/(2(s-1))} gives C M_j^{a_2}; at least 2/a_2 iterations fit into R_* >= 10+6/a_2 and kill the trivial bound e_j(R_*) <= C_*; result e_j(2) <= C_*M_j^{1+a_3} = o(M_j). OK: this is the step where the self-energy could have been larger than the mass. Then the pair forces are o(M_j), E = c on the support, |DE-L| <= C/R_*, at most k small eigenvalues, support in a Lipschitz graph of dimension <= k, covering, p^k >> p^{s+1}. Order: c_1, p -> R_* -> k_1. No circle.
* **Proposition 5.3: VALID.** Step 1: for almost every z the mass cannot decay like t^{d+2}, so the first doubling index l exists; masses between are summable since d+2 > s+1. Step 2: F(1/2)/F(1/4) <= Cr_i^{-d}, so the bad set of radii q has measure <= CR_*r_i(1+i log 1/p); summable. Step 3: r_i <= R_*r_{i+1} because R_* >= 8/p. f_{i+1} >= 4f_i. Step 4: i_1 -> infinity, m_r(z_j)r^{-s-1} between constants; sigma != 0 because the masses |y| > 1 carry a fixed part. **No compactness is lost: the mass at infinity is used, not neglected.** Step 5: W has dimension m or k by 1.1(d); Proposition 2.1 with (NM) gives a flat k-state below. One word is missing: take x in supp lambda (the points x_j of Proposition 2.1 can be moved by o(r_j) into the support). OK.
* **Theorem L: VALID** (given Proposition 4.4): w = min(w_k,1/C), G in B(z,Cr), Cr <= r_0. eps_0, kappa_0 depend on s, d only: eps_0 comes from compactness of Z and from w, k_1, p, R_*, i_2; none sees Lambda.

### Step 9. "Nice" against the laws of constructor C: A GAP IN THE APPLICATION

Corollary L1 is proved for **nice** measures. Its last sentence ("So every conservative law of reflectionless measures (the first case of constructor C, Theorem 4) lives on measures that are doubling ...") does not follow: in that Theorem 4 the measures are P-almost surely only *admissible* (finite energy of balls, int(1+|x|)^{-s-1}dnu < infinity). The blow-up divides by theta(x,r), which may tend to 0, so the bound mu(B) <= Lambda r^s is lost in the limit; one has only moments, E_P nu(B(0,R))^2 <= R^{2s}. The same holds for the paragraph "Meaning" (counterexamples to N041/N045 of conservative type).
**Concrete example.** The measure of the EN audit, 4-2 (light m-planes at mutual distance h between heavy m-planes at distance R), is admissible and reflectionless; D(z,t) = ct^{m-s} for small t, so int_0^1D^2dt/t = infinity at EVERY point; nevertheless D < eps_0A at the scales h << r << R. So Corollary L1 is false for admissible measures, even with the hypothesis "conservative at every point". Something that forbids D -> infinity must be proved for the laws P.
**It can be repaired (Fix 4):** niceness is used in exactly two places: the a priori growth of e(q) in Lemma 1.1(a), and m_r(z) <= C Lambda r^s in the proof of Theorem K(a). Both follow P-almost surely from (I1), (I2) and the moments.

### Step 10 (07:49 PST). Search for counterexamples

No nonzero nice reflectionless measure is known for non-integer s (conjecturally there is none), so the theorems cannot be tested directly. I tested them on *admissible* reflectionless measures, which shows where niceness is indispensable.
* **H^m on an m-plane V.** Admissible, reflectionless, 0-close to an m-plane. So K(a) is false for admissible measures; not nice, D(z,t) = ct^{m-s} -> infinity. No contradiction.
* **Two light m-planes between heavy ones** (EN audit, 4-2): for h << r << R, D/A ~ r^{m-s}/(r^{m-s}+r) is as small as we like, but D(z,t) ~ t^{m-s} -> infinity for every z. So **Theorem L is false for admissible measures**; its proof stops exactly at (NM). Consistent.
* **Stack of parallel m-planes of spacing delta in a k-plane:** w-close to a k-plane at scale 1, but m-dimensional below delta. So K(b) and Proposition 4.4 for n = k are false without (NM). Consistent.
* **Half-planes.** Constant density: the edge is pushed out, not reflectionless. Density x_+^{(1+s-n)/2} on a half n-plane IS an equilibrium (contact set of the thin obstacle problem at a regular free boundary point, U homogeneous of degree (3-a)/2 < 2), and its tail is admissible (closed form check for n = 1: B(s/2+1,2-s)+B(s/2-2,2-s) = 0). For n = k: D/A is bounded below at all points and scales (homogeneity), typical dimension k: agrees with Corollary 2.2, Lemma 3.1, K(b). For n = m: D -> infinity, not nice, agrees with K(a). It also shows that "states on planes" need not have constant density, so Lemma 3.1 cannot be replaced by a classification.
* **Planes with densities:** Corollary 2.2 gives dimension n almost everywhere; example above; no other prediction.
* **Fractal products H^m x eta:** the normal force has the kernel x|x|^{-(s-m)-1}, repulsive; for compact eta the virial identity excludes equilibrium. No example near an m-plane, as K(a) says.
* **Cones:** homogeneous measures have D/A constant along the vertex; no light places are created by dilation. **Dilates:** all statements are invariant under (z,r) -> S^{z,r}; checked for D, A, h, fl_n, Theorem L (only C_z changes).
* **Lemma 5.1:** equality of dimensions (k) is attained by the second example.
No counterexample to any statement in the class of nice measures.

## 2. Fixes (complete text)

**Fix 1 (needed; Proposition 4.4(e)).** *Replace the sentence "By Lemma 4.3, on {i_j<T} ... supermartingale for a small c_N>0" by:* "The flatness of a step depends on z, so we use a majorant that is measurable. The map (S,x) -> fl_n(S^{x,1}) is uniformly continuous on Z x {|x| <= sqrt d}; so there is an integer p = p(d_1) such that fl_n(nu^{z,l_i}) >= d_1 implies fl_n(nu^{x,l_i}) >= d_1/2 whenever x, z lie in one cube of side <= r_0^pl_i inside Q_i. For a block that starts at i_j let
n_j' = p+#{i_j <= i < i_j+N-p: fl_n(nu^{x,l_i}) >= d_1 for some x in the closure of Q_{i_j+N}}.
Then n_j <= n_j' <= N, n_j' is F_{i_j+N}-measurable, hence F_{i_{j+1}}-measurable, and n_j' <= p+#{i_j <= i < i_j+N: fl_n(nu^{z,l_i}) >= d_1/2}. By Lemma 4.3 with d_1/2 in place of d_1, on {i_j < T}, E[n_j'|F_{i_j}] <= p+Ce_1N m(Q_{i_j})/nu(Q_{i_j}) <= e_4N, if e_1 = ce_4/L_0 and N >= max(N_*(d_1/2,e_1), 2p/e_4). With c_N = 1/N the variables exp(c_N sum_{j<=J}(n_j'-2e_4N)1_{i_j<T}) form a supermartingale with respect to (F_{i_{J+1}})." *In the order of the constants insert p between d_1 and N.*

**Fix 2 (needed; Proposition 4.4(f)).** *Definition:* "Call i exceptional if i is not light, fl_n(nu^{x,l_i}) <= d_1 for some x in Q_i, and h(Q_{i+1}) > h(Q_i)/2." This event is F_{i+1}-measurable, contains the old one, and Lemma 4.2 gives the same conditional bound.

**Fix 3 (statement of Theorem K(b)).** *Either* "in B(z_0,C r_0), C = C(d)" *or keep B(z_0,r_0) and add:* "F_k consists of fixed points of S -> S^{0,1/C}, and this map is uniformly continuous on Z; so if w_k is small, w_k-closeness at (z_0,r_0) implies the closeness needed in Proposition 4.4 at (z_0,r_0/C)." The proof of Theorem L uses only the first form.

**Fix 4 (needed for the last sentence of Corollary L1 and for "Meaning").** *Insert after the definition of nice:* "An admissible reflectionless measure nu != 0 is called *tame* if (t1) the energy of the ball B(0,q) grows at most like a power of q, (t2) for nu-almost every z, D(z,t) <= C_zt^{-(s-m)/4}, 0 < t < 1. Nice measures are tame, and the class is closed under (z,r)-rescaling. **All results hold for tame measures**: (t1) gives 2^{-l}e(q+3l) -> 0 in Lemma 1.1(a), and (t2) gives m_r(z) <= C_zr^{s-(s-m)/4} in the proof of Theorem K(a), which contradicts m_r(z) >= r^{m+(s-m)/2+o(1)}. Niceness is used nowhere else.
*The laws P of constructor C, Theorem 4, live on tame measures.* (t1): by (4.8), (4.9) there, the expected energy of B(0,R) is <= CR^{2s}; Borel-Cantelli for R = 2^i. (t2): (I1) with G = 1 gives E_P theta_nu(0,rho)^2 = 1, so P(theta_nu(0,2^{-i}) > 2^{i(s-m)/4}) <= 2^{-i(s-m)/2}, and almost surely (t2) holds at z = 0; let B be the exceptional set, P(B) = 0; (I2) with G(nu,y) = 1_B(tau_y nu) gives E_P nu{y: tau_y nu in B} = E_P[1_B(nu) int theta_nu(y,1)dnu(y)] = 0. In the recurrent case the flow S_rho is conservative, so int_0^1 theta_nu(0,rho)^2 drho/rho = infinity almost surely, and by (I2) the same holds at nu-almost every point. So Corollary L1 applies to P-almost every nu."

**Fix 5 (Lemma 4.2, text).** *Replace "c_j -> 0, because R_lambda(X) = 0 for the plane, by symmetry" by:* "c_j -> c_lambda, where R_lambda(X) = c_lambda.int X dlambda for the plane lambda; c_lambda is normal to W (it is 0 if W contains the origin), and |c_j| <= C for large j." *In (ii):* "In the limit int X.(F-c_lambda)dth = 0, F(x)-c_lambda = c'x_*|x_*|^{n-s-1}, c' > 0, by symmetry." *After (4.3) add:* "(a_j contains also the constant vector int_{|y|>R}J(y)p_jdnu_j, p_j the vector from the origin to W_j normal to W_j)."

**Fix 6 (cosmetic).** Lemma 4.3: "(cover the closure of Q^0 by C(d) balls of radius 2 with centres z_b and apply Lemma 3.1 to S^{z_b,1})" instead of "scaled". Lemma 3.1: R_j with "<= Ct for 0 < t <= 1". Proposition 5.3, Step 5: "there are x in supp lambda and arbitrarily small r''" (move the points x_j of Proposition 2.1 by o(r_j)). Theorem L: kappa_0 = (k-s)/2 suffices.

## 3. Do the constants depend on s and d only?

| Constant | Comes from | Depends on | Does Lambda enter? |
|---|---|---|---|
| C in Lemma 1.1 | Theorem N, iteration e(q) <= e(q+3)/2+Cq^{2s+3} | s, d | no (only 2^{-l}e(q+3l) -> 0) |
| r_0, C_3 | Lemma 4.2(v) | s, d | no |
| N_* (Lemma 3.1), w_1, w_3 | compactness of Z, contradiction | s, d, d_1, e_1, N, e_2 | no: Z is one compact set for all measures |
| w in Prop. 4.4 | order in Step 6 | s, d, e_3 | no |
| w_m | Prop. 4.4 with e_3 = (s-m)/2 | s, d | no (Lambda only gives the contradiction as r -> 0) |
| w_k | Prop. 4.4 with e_3 = (k-s)/4 and (NM) | s, d | no |
| p, R_*, k_1 | Lemma 5.2 | s, d | no |
| eps_0 | Prop. 5.3 for w = min(w_k,1/C) | s, d | no |
| kappa, C in L1 | eps_0 | s, d | no |
| C_z in Theorem L, K(b) | qualitative | z, nu | yes, not uniform |

In Proposition 2.1 all constants may depend on the state S and the point z_*; this is harmless, since only the existence of the limit state is used. All the constants above are ineffective (compactness arguments); no numerical value of eps_0 follows from the proof.

## 4. The points that decide the validity

1. **(2.7) and the average over the centre.** The centred energy identity has the error term M(z,r), which has no sign. Averaged with chi(z)dlambda(z) it is antisymmetric and gains a factor r. Therefore no minimality and no density bound is needed. I derived (2.7) again and tested (2.3), (2.6) with mass at infinity.
2. **Lemma 3.1.** Entropy of the cube chain: at most n log(1/r_0) per step by counting, at least this much by Corollary 2.2. Both the absence of loss of mass (i) and the stationarity (ii) survive the passage to the limit in Z. This turns a statement "almost every point, eventually" into one with uniform N.
3. **Proposition 4.4.** Light steps cost mass r_0^{s+1-b'} per step, but the cube count allows only r_0^{n+e_4} on average, and s+1 > n. So light steps are rare, and the decay of the heights wins. The written proof needs Fix 1 and Fix 2 (adaptedness).
4. **Lemma 5.1 and Proposition 5.3.** In a light place the mass at infinity is not an error but the main force; by the virial identity it forces the local mass into a k-dimensional plane. This is the reason why the compactness problem of the text EN does not return.

## 5. Does the result change what is open?

* **N041, N045:** no new pair (s,d) is settled; the open range stays d >= 59, s > 14, d-s > 14 (s not an integer). What changes is the shape of a possible counterexample. By constructor C, Theorem 4, a failure produces a random reflectionless measure; it is of *recurrent* or of *transient* type. **With Fix 4**, in the recurrent case the measure is doubling with constants that depend on s and d only, D(x,r) >= eps_0A(x,r) at every point of the support and every scale, and it is nowhere close to an m-plane or a k-plane. This removes the obstacle named in constructor C, Section 6 ("the measure can be arbitrarily light" at touching points). The transient case (cascades) is not touched.
* **N050:** nothing changes. N050 has integer dimension n; Theorem N, sigma' = 0 in Proposition 2.1 and m < s < k all use that s is not an integer.

**Wording for a non-specialist (proposal).**
"Put a positive electric-type charge on a set so that the mutual repulsion, with force 1/distance^s, cancels at every point of the charge. Such a perfectly balanced charge is called reflectionless. If s is not an integer, nobody knows whether one exists with a natural bound on the charge of balls; if none exists, two well-known questions about singular integrals (N041, N045) are answered. We prove a rigidity statement: suppose that around some point of the charge the forces of the distant charges change much more strongly than the local charge can account for. Then the local charge must, at smaller scales, spread along surfaces of the next integer dimension k > s, and it becomes thinner and thinner there. Consequently a balanced charge that keeps returning to the same density at infinitely many scales must be evenly distributed: the charge of a ball of double radius is at most C times larger, where C depends only on s and on the dimension d, not on the charge. Such a charge can also never look like a plane. The questions N041 and N045 themselves are not decided by this for any new pair (s,d)."

**What a reader must know.**
1. The theorems are about measures that perhaps do not exist; their use is to exclude them step by step.
2. The bound nu(B(x,r)) <= Lambda r^s is needed, but its size does not matter. Without any such condition Theorem L and Theorem K(a) are false (two light planes between heavy planes; a single m-plane).
3. For the random measures of constructor C this bound is not available; one needs the weaker property "tame" of Fix 4. This has to be written in the text before the result is used for N041/N045.
4. "Conservative" must hold at nu-almost every point. If a measure has recurrent and transient points together, Corollary L1 does not apply; Theorem L then only says that every light place contains transient points.
5. All constants are obtained by compactness and are not explicit.
6. Doubling alone does not finish the recurrent case: Remark 3 of the text (heuristic, not checked here) warns that a proof there has to use the exact kernel.

## 6. Novelty and credit (short search, 30 December 2026)

Known: no nonzero reflectionless measures for 0 < s < 1 (Prat-Tolsa, arXiv 1502.01483) and d-1 < s < d (Jaye-Nazarov); nowhere dense support, non-degeneracy where the field is large, weak limits (Jaye-Nazarov, Part I, arXiv 1409.8556, Lemmas 6.4, 6.7, Section 8); touching balls and unboundedness for positive lower density (Vihtila 1996). I found no result on doubling or on light places for 1 < s < d-1. Tools to be credited: extension problem for |y|^a (Caffarelli-Silvestre), frequency and Weiss-type energies, Patterson's trick for divergent weights, improvement of flatness by compactness. New as far as I can see: averaging the centred identity over the measure (Section 2), the entropy argument for flat scales, the treatment of mass at infinity as part of the state, Theorems K and L.

## 7. Not checked

Lemma 7 and Theorem 4 of constructor C beyond the statements and the parts of the proof used in Fix 4; Theorem N and Lemma A (used as proved); Theorem H4 (only quoted); Remark 3 of Section 6 (marked as heuristic in the text). I did not open other reports on this target.

### Addendum (07:53 PST): second reading of the risky steps

I went again through Proposition 2.1 Steps 2 to 5, Lemma 3.1 (i) to (iv), Lemma 4.2 (i) to (v), Proposition 4.4 (a) to (g), Lemma 5.1, with these questions. *Is an error term ever compared with something smaller than itself?* No: the reference quantities are Z_j (Prop. 2.1), h_j^2 (Lemma 4.2, with (4.2) as a priori bound), m(Q) with sum_{Q in V_i}m(Q) <= C (Prop. 4.4), A_X with coefficient l_0 (Lemma 5.1), M_j (Lemma 5.2). *Is a constant chosen before a quantity on which it depends?* No, after inserting p between d_1 and N. *Is a limit state used that could be empty?* lambda' != 0 by (ii) of Step 4; P(lambda(Q^0) = 0) = 0 in Lemma 3.1; lambda(|x| <= 1) > 0 in Proposition 5.3; in Lemma 4.3 the case lambda = 0 is trivial. *Fix 1, numbers:* for 0 <= n' <= N, E n' <= e_4N, c = 1/N: E e^{cn'} <= 1+e_4(e-1) <= e^{2e_4} = e^{2ce_4N}. For (f): c = 1, the same inequality with N = 1. OK.
