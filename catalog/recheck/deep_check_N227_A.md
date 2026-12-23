Curated by Paata Ivanisvili

# Deep check of N227 and N084(a): Z. Wang, arXiv:2609.11444v2, Theorem 1.6 --- independent complete reading A

Written on 22 December 2026 (Pacific time). The proof was read completely twice (02:04--02:15 and 02:26--02:35), Appendix A once; first version saved at 02:35.
Sections 1--9 were on file before `targets/positivity-volume-analytic` was opened (02:38); later changes there concern wording and the constants of the repair in Section 5.
The report of the second reader and the sweep files were not opened.

## 0. Verdict

| question | answer |
|---|---|
| (1) Is the proof of Theorem 1.6 and of its sharpness complete and correct? | **Yes.** I re-derived every statement that the theorem uses, line by line, and found no gap. One citation (the small-cube estimate, Prop. 6.3 of the preprint) is quoted in a more general form than the printed original gives; the repair is short and is written out in Section 5. In Section 6 the same step is also proved from scratch, so the theorem does not depend on that citation. |
| (2) N227 | **SOLVED (preprint)**: yes for every d > 0, in the much stronger form c (log(1+2N))^(-2). The reduction from polynomials to Theorem 1.6 is three lines long and is not in the preprint (Section 3.1). |
| (3) N084 | **Part (a), harmonic functions: SOLVED (preprint)**, the optimal order is (log beta)^(1-n) for every n >= 3. **Part (b), eigenfunctions on manifolds: not addressed** ("No result for general variable-coefficient equations is asserted here"). |
| (4) Theorem 1.4 (nodal volume) | Proof read completely: **VALID**. It proves Conjecture 1.3 of Logunov--Priya--Sartori. It answers no printed question of our list (Section 3.3). |

## 1. Files

* arXiv:2609.11444. v1: 10 September 2026 (nodal volume only, no positivity set). **v2: 22 September 2026, 43 pages: the version read.** No later version on 22 December 2026.
* v2 TeX source `Paper-New.tex`, md5 cbfa6060de74bdfc70713a2f0bc8929c (archive md5 b91a57783d351327239c5936381c4467); PDF md5 4d414d3576ee7cd16e05b9166adaca8f. v1 archive md5 29d8ec35712db3dd3dbfb71490714a79.
* Opened for the comparison of the cited statements: Logunov--Priya--Sartori [LPS], arXiv:2303.07165 (TeX); Logunov [L], arXiv:1605.02589 (TeX); Nazarov--Polterovich--Sodin [NPS], arXiv:math/0402412 (TeX); Donnelly--Fefferman [DF88], printed article (scan, pages 161--183).
* Not opened: T. Erdelyi, Remez-type inequalities on the size of generalized polynomials, J. London Math. Soc. (2) 45 (1992) (no access). Its Theorem 2 was compared with the statement in Erdelyi's own survey "George Lorentz and inequalities in approximation", Theorem 2.1; an elementary substitute that suffices is proved in 6.2.

Numbering of v2: Theorems 1.3 (upper bound for the nodal volume), 1.4 (nodal volume), 1.6 (positivity set); Lemma 2.1, Corollary 2.2; Theorem 3.1 (Logunov), Proposition 3.2; Proposition 4.1, Lemmas 4.2, 4.3, 4.4; Lemma 5.1 (stable ball), Theorem 5.2; Theorem 6.1 (= 1.6), Lemma 6.2, Proposition 6.3 (= [LPS, Prop. C.1]), Lemma 6.4, Propositions 6.5 and 6.6, Remark 6.7.

Notation of the preprint: N_u(B) = log_2 (sup_{2B}|u| / sup_B |u|); M(r) = sup_{B_r}|u|; L(r)^2 = mean of u^2 over the sphere |x| = r; frequency beta(r) = d log L / d log r; N = N_u(B_{1/2}). S-stable growth in B_1: N(B_2) <= S N(B_{1/2}) for u harmonic in B_4.

## 2. The theorem

Theorem 1.6 (verbatim): "Let B=B(p,1) \subset R^n be a unit ball and n >= 3. There exists a positive constant c_n, depending only on n, such that every non-zero harmonic function u: B -> R with u(p)=0 satisfies H^n({u>0} \cap (1/2)B) >= c_n (log(1+N((1/2)B)))^{1-n}."

Proposition 6.6 (sharpness; verbatim up to notation): "For every n >= 3, there are a constant C_n>0 and non-zero harmonic functions u_R in R^n, indexed by sufficiently large real numbers R, such that u_R(0)=0, N_R := N_{u_R}(B_{1/2}) -> infinity, and H^n({u_R>0} \cap B_{1/2}) <= C_n (log(1+N_R))^{1-n}."

(The abstract states the hypothesis as u: 4B -> R; the theorem needs only B. If N = infinity the right side is 0. N is bounded below by a positive constant c(n) because u(p)=0, so the power is never large.)

## 3. Match with the printed questions

### 3.1 N227 (Nazarov's archived problem page, problem 1)

Question (verbatim): "Let P be a harmonic polynomial of degree N>0 in R^3 such that P(0)>0. Is it true that, for every d>0, there exists c_d>0 such that the measure of the set of points x in the unit ball satisfying P(x)>0 is at least c_d N^{-d}?"

Word by word: the theorem is about a function that vanishes at the centre, the question is about a polynomial that is positive at the centre; the theorem has the doubling index, the question has the degree. The bridge:

* If P > 0 on B(0,1/2), the measure is at least pi/6.
* Otherwise P has a zero p with |p| < 1/2 (P(0) > 0 and continuity). Put u(y) = P(p+y/2). Then u is harmonic, u is not 0, u(0)=0. On each line through 0 the function u is a polynomial of degree at most N in one variable, so by Chebyshev |u(t w)| <= T_N(2) max_{|s| <= 1/2}|u(s w)| for |t| <= 1, |w| = 1, and T_N(2) <= (2+sqrt 3)^N. Hence N_u(B_{1/2}) <= N log_2(2+sqrt 3) < 2N.
* Theorem 1.6 with n = 3 gives |{P>0} \cap B(p,1/4)| = (1/8)|{u>0} \cap B_{1/2}| >= (c_3/8)(log(1+2N))^{-2}, and B(p,1/4) lies in the unit ball.

So the measure is at least c (log(1+2N))^{-2} for all N >= 1, which is >= c_d N^{-d} for every d > 0. **The printed question is answered completely: yes.** The degree N is arbitrary, the constant is absolute, and nothing of the question stays open. The preprint does not mention the question; the reduction is elementary.

Remark (not asked, not in the preprint): the power of the logarithm cannot be improved for polynomials either. The functions u_R of Prop. 6.6 satisfy |u_R| <= 2 exp(exp(5R)) on B_2 for large R. The bound |P_k(w)| <= C (1+k)^{1/2} 2^{-k} sup_{B_2}|u_R| for the homogeneous parts shows that the Taylor polynomial p of degree D >= 2 exp(5R) differs from u_R by less than 1 on B_1. For large R one has u_R < -3 on B_1 outside the tube |x'| < 1/R (Section 3.2). So P = p+1 is a harmonic polynomial with P(0) = 1 whose positivity set in the unit ball lies in the tube, of volume at most 2 pi R^{-2} <= C (log D)^{-2}.

### 3.2 N084 ([NPS, 7.4])

Question (verbatim): "It would be interesting to extend Theorem 1.4 and to explore the local asymmetry of the sign distribution for eigenfunctions on higher-dimensional manifolds. This problem has the following counterpart for harmonic functions on the unit ball B \subset R^n, n >= 3. Let u be a non-zero harmonic function on B vanishing at the origin. What is the optimal bound for Vol({u>0}) in terms of its doubling exponent beta(B,u)? Using Carleman's method or otherwise, one can easily show that Vol({u>0}) >= c/(beta(B,u))^{n-1}. However, we believe that this estimate is very far from being sharp."

* beta(B,u) = log(max_B|u| / max_{B/2}|u|) = (log 2) N_u(B_{1/2}): the same quantity up to the factor log 2.
* Lower bound: Vol({u>0} \cap B) >= Vol({u>0} \cap (1/2)B) >= c_n (log(1+beta/log 2))^{1-n}. This is Theorem 1.6.
* Upper bound. A small point: Prop. 6.6 is stated for {u_R>0} \cap B_{1/2}, the question is about the whole ball. The same proof works on B_1: for x in B_1 put t = R+2Rx_1 in (-R,3R), y = 2Rx'. If |x'| >= 1/R then |y| >= 2, and |H_n(t,y)| <= C_n(1+5R)^{n-2} for t >= 0 by (6.26), while for t < 0 all points t+i y.w lie outside the half strip, so |H_n(t,y)| <= C_0. Hence u_R < 0 on B_1 outside |x'| < 1/R and Vol({u_R>0} \cap B_1) <= 2 omega_{n-1} R^{1-n}, with beta(B,u_R) = e^{3R} - e^{2R} + o(1), log beta = 3R + o(1).
* Every large value beta is covered: with R = (1/3) log beta one has beta(B,u_R) = beta - beta^{2/3} + o(1) <= beta. So the function Phi_n(beta) = inf Vol({u>0}) of our sheet (infimum over doubling exponents <= beta) satisfies c_n (log beta)^{1-n} <= Phi_n(beta) <= C_n (log beta)^{1-n} for all beta >= 2.

**Part (a) is answered completely: the optimal order is (log beta)^{1-n}.** The belief "very far from being sharp" is confirmed. (The constants are not determined; the question asks for the bound "in terms of" beta.)

**Part (b)** (the first sentence of the quotation; the extension of [NPS, Theorem 1.4] to eigenfunctions in dimension >= 3) is not touched: the proof uses the holomorphic extension of a Euclidean harmonic function to lines, homogeneous expansions and exact monotonicity of the frequency, and the author says explicitly that nothing is claimed for variable coefficients.

### 3.3 Theorem 1.4 and other problems of the list

Theorem 1.4 (verbatim): "Let B=B(p,1) \subset R^n be a unit ball and n >= 3. There is a positive constant C_n, depending only on n, such that every non-zero harmonic function u in the open ball 4B satisfies N((1/2)B) <= C_n(1+H^{n-1}({u=0} \cap 2B)). If, in addition, u(p)=0, then H^{n-1}({u=0} \cap 2B) >= c_n N((1/2)B), for a positive constant c_n depending only on n."

Read completely (Sections 2--5 of the preprint; all of this is also used for Theorem 1.6 except the last summation): VALID. It is Conjecture 1.3 of [LPS]. That conjecture is not a numbered problem of our collection; it is mentioned on the sheet of N084 only.

I compared it with the printed statements of N081--N084, N086, N089, N091--N100, N133, N225:

* N086 (Yau's upper bound; [NPS, (7.1)]: mean doubling exponent versus nodal length on surfaces). Theorem 1.4 is a Euclidean n-dimensional analogue of the left half of (7.1) read as "doubling <= C (nodal volume) + C". It gives lower bounds for nodal volumes, not upper bounds, and nothing for eigenfunctions on smooth manifolds: no printed question of N086 is answered.
* N081--N083 (surfaces, sign asymmetry), N099, N100 (boundary doubling and boundary uniqueness in Lipschitz domains), N089, N091--N096, N225 (counting nodal components), N097, N098 (Landis), N133 (quantitative Zygmund theorem): no consequence.

So Theorem 1.4 changes no status in our list.

## 4. What the proof uses, statement by statement

| statement (v2) | verdict | what was checked |
|---|---|---|
| Lemma 2.1 (compactness of T^{-1} log\|f\| when the normalized logarithmic derivative tends to 0 in L^q, q < 1; pointwise upper limit) | VALID | 4.1 |
| Corollary 2.2 | VALID | 4.1 |
| Theorem 3.1 = [L, Theorem 1.2] (Nadirashvili's conjecture), cited | cited correctly, refereed (Ann. of Math. 187 (2018)) | hypotheses compared with the TeX source of [L]; not needed for Theorem 1.6 (see 6.4) nor for Theorem 1.4 (see 4.8) |
| Proposition 3.2 (moments of \|grad log\|u\|\| of order q < 1) | VALID | 4.2 |
| Lemmas 4.2, 4.3 (decay and growth between fixed radii) | VALID | 4.3 |
| Lemma 4.4 (many good directions; radial holomorphic extension) | VALID | 4.3 |
| Remez-type inequality of Erdelyi, cited | statement confirmed from a survey of the same author; elementary substitute in 6.2 | 6.2 |
| Proposition 4.1 (stable growth: N <= C(1+nodal volume)) | VALID | 4.3 |
| Lemma 5.1 = [LPS, Lemma 6.5] (stable ball), cited | VALID (own proof) | 6.1 |
| Theorem 5.2 = Theorem 1.4 | VALID | 4.4 |
| Theorem 1.3 (nodal volume <= C N), cited from [DF88], Lin, Han | VALID; own short proof of what is used in 6.3; not needed for Theorem 1.6, see 6.4 | 6.3 |
| Lemma 6.2 (bounded L^2 doubling at a zero gives a fixed proportion of positivity) | VALID | 4.5 |
| Proposition 6.3 = [LPS, Prop. C.1], cited from [DF88, Prop. 5.11] | quoted in a more general form than printed in [DF88]; harmless | Section 5 |
| Lemma 6.4 (bounded doubling at scale 1/T outside a small set) | **VALID WITH FIX** (Section 5); second proof without the small-cube estimate in 6.5 | 4.5, 5, 6.5 |
| Proposition 6.5 (stable growth and N >= T_1: positivity set has volume >= c in B_2) | VALID | 4.5 |
| [LPS, Claim C.4] (holomorphic extension of harmonic functions), [LPS, Claim A.4] (N >= c(n) if u vanishes at the centre), cited | VALID | proofs in [LPS] read; the second is Harnack for M-u and M+u |
| Theorem 6.1 = Theorem 1.6 | **VALID** | 4.6 |
| Proposition 6.6 (sharpness) with the entire function of [NPS, 6.1] | **VALID** | 4.7 |
| Remark 6.7 | VALID | |
| Appendix A, Theorem A.1, Lemmas A.2--A.4 (another proof of Nadirashvili's conjecture) | VALID; not used by Theorem 1.6 | 4.8 |

### 4.1 Lemma 2.1 and Corollary 2.2

Statement: 0 < s < 1/4, I = (-s,s), 0 < q < 1; f_j holomorphic in |z| < 2, real on (-2,2), sup|f_j| <= e^{CT_j}, |f_j(0)| >= e^{-CT_j}, T_j -> infinity, and int_I |f_j'/(T_j f_j)|^q -> 0. Then for a subsequence v_j = T_j^{-1} log|f_j| -> c in L^1(I) with a finite constant c, and limsup v_j(x) <= c for *every* x in I.

* Step 1. Jensen on |z| = R' in (3/2,7/4) gives m_j log(6/5) <= 2CT_j zeros in |z| < R, R in (1,5/4) (R'/|zeta| > 6/5: correct). After division by the Blaschke product, C+1-Re(T_j^{-1} log g_j) >= 1 is harmonic in |z| < R with value at most 2C+1 at 0; Harnack, the gradient estimate and Im log g_j(0) in [-pi,pi] give a uniform bound in |z| < 3/4. |R^2 - conj(a) z| lies between 1/4 and 5/2 for |z| <= 3/4. The zeros are symmetric about the real axis (with multiplicities); moving every zero of the upper half plane to its conjugate does not change |x-a| for real x. So v_j(x) = int_K log|x-a| dmu_j(a) + Re H_j(x) on I, with mu_j >= 0 on K = {|a| <= 5/4, Im a <= 0}, mu_j(K) <= 2C/log(6/5), H_j bounded with H_j' in |z| < 1/2.
* Step 2. a -> log|.-a| is continuous from K to L^1(I) (the computation near real a is right: both kernels are bounded by |log|x-Re zeta|| on E_delta, and off E_delta the difference is at most |a-a_0|/delta because the distances are >= delta). So weak-* convergence of mu_j and Montel give v_j -> v = int log|x-a| dmu + Re H in L^1(I).
* Step 3. F_j = iC_0 - H_j' - int dmu_j/(z-a) has Im F_j >= 1 in the upper half disc because Im(-1/(z-a)) = (Im z - Im a)/|z-a|^2 >= 0. For real x off the zeros Re F_j = -v_j'. For w_j = (F_j-i)/(F_j+i): |w_j| <= 1 and |Im w_j(x)| = 2|Re F_j|/((Re F_j)^2+(Im F_j+1)^2) <= min(1,2|v_j'|) <= 2^q|v_j'|^q, so int_I |Im w_j| -> 0. This is the point where an exponent q < 1 is enough. In a half disc V over a closed interval J_0 of I the density of harmonic measure on J_0 is at most 1/(pi Im z), so |Im w(z)| <= omega^z(arc), which tends to 0 at interior points of J_0. Hence Im w extends by odd reflection and w extends holomorphically across I, |w| <= 1 there. If w took the value 1 on I, then w = 1 near that point by the maximum principle, which is impossible because F is finite. So F = i(1+w)/(1-w) is holomorphic across I and Re F = 0 on I.
* Step 4. U = int log|z-a| dmu + Re H satisfies U_x = -Re F, U_y = Im F - C_0 above I. So U has a locally uniform boundary limit on I and this limit is a constant c. For fixed real x, |x+iy-a| decreases as y decreases to 0 because Im a <= 0, so by monotone convergence the potential itself equals c at *every* x in I. Finally log|x-a| <= max(log|x-a|,-L), which is continuous in a in K; weak-* convergence and then L -> infinity give limsup v_j(x) <= c.

Everything is correct. Corollary 2.2 (if |f(0)| >= e^{-eps T} and |f| <= e^{-bT} on an interval J of I not containing 0, eps < b, then int_I |f'/(Tf)|^q >= kappa for T > T_0) follows: otherwise -eps <= limsup v_j(0) <= c and c|J| = lim int_J v_j <= -b|J|.

### 4.2 Proposition 3.2

If u has no zero in B(x,R) then |grad u(x)| <= (n/R)|u(x)|; so g = |grad log|u|| <= C/min(1/20,d(x)) on B_{8/5}, d = distance to {u=0} \cap B_2. A maximal t-separated set in {u=0} \cap B_{9/5}, the lower bound of Theorem 3.1 on the disjoint balls B(z_i,t/3), and |x-z_i| < 2t give |{x in B_{8/5}: d(x) < t}| <= C t H^{n-1}({u=0} \cap B_2) for t < 1/20. So g is in weak L^1 with norm C(1+H^{n-1}), and int g^q <= C_{n,q}(1+H^{n-1})^q for q < 1. Correct, including the case of an empty zero set.

### 4.3 Section 4

* Frequency: beta = sum k a_k r^{2k}/sum a_k r^{2k} is nondecreasing; L <= M and M(a) <= C(n,a/R)L(R).
* Lemma 4.2: N log 2 - log C_0 <= int_{1/2}^{21/20} beta/t dt <= beta(21/20) log(21/10). Then M(149/100) <= C_1 L(299/200) <= C_1 L(3/2) exp(-c_n N log(300/299)) <= e^{-bN}M(3/2) for N >= N_1. Correct.
* Lemma 4.3: log(9/4) = theta log(3/2)+(1-theta) log(7/2) with theta = log(14/9)/log(7/3); M(2) <= C L(9/4) <= C M(3/2)^theta M(4)^{1-theta}, and M(4) <= 2^{SN}M(2). Absorption is allowed: M(4) is finite and positive. Correct.
* Lemma 4.4: |P_k(xi)| <= C(1+k)^{(n-2)/2}3^{-k}M(3), so f_xi(z) = sum P_k(xi)z^k is holomorphic in |z| < 3 and |f_xi| <= e^{CN} for |z| <= 5/2, for every xi. Truncation at m = ceil(Lambda N): error <= C e^{CN} m^{(n-2)/2} 2^{-m} <= e^{-2 eps N}. On each great circle through a maximum point of |p_m| the Remez inequality with exceptional length s gives 1/2 <= 2 exp(-eps N + C_1 m s) <= 2 exp(-eps N/2) if |{|p_m| >= 2e^{-eps N}}| < s on that circle, which is false for large N. Integration in polar coordinates (each point counted twice on t in (0,2 pi), sin t >= s/(4 pi) off a set of measure s/2) gives sigma(E) >= c_n s^{n-1}. Order of the choices: eps, Lambda(n,S,eps), s, delta, threshold for N. Correct. It is essential, and true, that the Remez exponent is small when s is small.
* Proposition 4.1: phi(zeta) = f_xi(3/2+zeta/4), xi in E. For zeta in [-7/100,-3/50] the radius lies in [593/400,297/200], below 149/100, so |phi| <= e^{-bN}, while |phi(0)| >= e^{-bN/8}. Corollary 2.2 with T = N, q = 1/2 gives int_{37/25}^{38/25} |d_r log|u(r xi)||^{1/2} dr >= (kappa/2)N^{1/2} for every xi in E; integration over E gives c N^{1/2} <= int_{B_{8/5}} g^{1/2} (this is (4.35), used again in Section 6). Together with Prop. 3.2 the claim follows. Correct.

### 4.4 Theorem 5.2 (= Theorem 1.4)

Layers I_j = {t in [11/10,19/10]: v_j <= beta(t) < 10 v_j}, v_j = 10^j v_0, v_0 = beta(11/10) >= c_n N; w_j = |I_j|/40, sum w_j = 1/50. Discarded: v_j w_j^2 < Q; their total width is at most sqrt(Q/v_0)/(1-10^{-1/2}) <= 1/100. For the others v_j w_j >= 50Q and v_j w_j/log(1/w_j) >= Q/(w_j log(1/w_j)) >= eQ >= L_n, so Lemma 5.1 applies and gives disjoint balls 2D_j of radius 2w_j with H^{n-1}({u=0} \cap 2D_j) >= c v_j w_j^n (Prop. 4.1 for u(x_j+w_j y), additive constant absorbed because N(D_j/2) >= 2C_*). Hoelder: (sum w_j)^n <= (sum 10^j w_j^n)(sum 10^{-j/(n-1)})^{n-1}. So the nodal volume is at least c v_0 >= c N, without a loss from the number of layers. If u(0)=0, the additive constant is absorbed by Theorem 3.1. Correct.

### 4.5 Lemmas 6.2, 6.4 and Proposition 6.5

* Lemma 6.2: f(z)=0, int_{2B}f^2 <= d_0 int_B f^2. sup_B f^2 <= |B|^{-1} int_{2B}f^2; int_B f = 0, so sup_B|f| |{f>0} \cap B| >= int_B f_+ = (1/2)int_B|f| >= int_B f^2/(2 sup_B|f|). Hence |{f>0} \cap B| >= |B|/(2d_0). Correct.
* Lemma 6.4 (statement): if f is harmonic in B_4 and M_f(4) <= e^{A_0T}M_f(3/2), T >= T_0, r = L_0/T, then |{x in B_{8/5}: int_{B(x,16r)}f^2 > gamma_0 int_{B(x,r)}f^2}| <= delta, with gamma_0, T_0 depending on n, A_0, L_0, delta only. Checked: the three-ball chain of length J(n) with step b (the scale b depends on n only, so the loss is e^{-C_1T}); the growth hypothesis for G = f(a+s.)^2 with d = AT; the two grids of mesh h = s/(2 ceil(AT)); diam(cube) < r/2 and r/h <= C; total measure of bad cubes <= C eps, of excluded centres <= C(n,A_0,L_0) eps; the shifted cube centred at a common vertex of two face-adjacent cubes meets each of them in the proportion 2^{-n} = 4 tau, so it has points outside the exceptional set in both, and averages on neighbours are comparable with the factor H^4; chains of at most C(n,A_0,L_0) cubes inside x+[-17r,17r]^n. All correct, given the small-cube estimate. For this see Section 5.
* Proposition 6.5: with N = N_f(B_{1/2}) >= T_1 one has int (g/N)^{1/2} >= c_0 and int (g/N)^{3/4} <= C_0 on B_{8/5} (Prop. 3.2, Theorem 1.3 and stable growth), so |{g >= aN}| >= eta = c_0^3/(8C_0^2) by Hoelder. A point with g(x) >= aN has a zero of f within r = L_0/N if L_0 is large. Remove the exceptional centres of Lemma 6.4 with delta = eta/2. For the others take a zero z in B(x,r): B(x,r) \subset B(z,2r), B(z,4r) \subset B(x,16r), Lemma 6.2 in B(z,2r) gives volume >= c r^n; the 5r-covering argument gives at least c r^{-n} disjoint balls. So |{f>0} \cap B_2| >= c_{n,S}. No vanishing at the centre is used. Correct. Order of constants: S; c_0, C_0, a, eta; L_0; A_0; gamma_0; T_1.

### 4.6 Theorem 6.1 (= Theorem 1.6)

f(y) = u(y/4) in B_4; N = log_2(M_f(4)/M_f(2)). beta_f(19/10) log(7/5) <= log(L_f(7/2)/L_f(5/2)) <= log(C M_f(4)/M_f(2)), so beta_f(19/10) <= C_n(N+1).

* Case 1, beta_f(11/10) <= v_*: L_f(2t) <= 2^{v_*}L_f(t) for t <= 1/2, so int_{B_1}f^2 <= 2^{n+2v_*} int_{B_{1/2}}f^2, and Lemma 6.2 at the origin gives volume >= c_n; since N >= c(n), this is enough.
* Case 2, v_0 = beta_f(11/10) > v_*: the layers of 4.4; the number m of layers of positive length is at most 1+log_{10}(C_n(1+N)/v_0) <= C_n log(1+N) (again N >= c(n)). In every retained layer the stable ball D_j has N_f(D_j/2) >= 50 c_n Q >= T_1, Prop. 6.5 gives |{f>0} \cap 2D_j| >= c w_j^n, the balls are disjoint, sum over retained layers of w_j >= 1/100, and Hoelder gives sum w_j^n >= m^{1-n} 100^{-n} >= c (log(1+N))^{1-n}.
* Order of the constants: L_n, S_n, c_n (Lemma 5.1), T_1 = T_1(n,S_n), Q with eQ >= L_n and 50c_nQ >= T_1, v_* from Q. No circularity.

Correct.

### 4.7 Proposition 6.6 (sharpness)

* The entire function. [NPS, 6.1] proves |E| <= C_0 outside Pi_+ = {Re z >= 0, |Im z| <= pi/2} and |E - exp exp z| <= C_0 inside. I checked their proof and also this direct one: for pi/2 < a < 3 pi/2, x_0 < 0 and P = {Re z > x_0, |Im z| < a} put E = 1_P exp exp z - (1/(2 pi i)) int_{dP} exp(exp w)/(w-z) dw. On the horizontal sides |exp exp w| = exp(e^{Re w} cos a), cos a < 0, so the integral converges; the jump of the Cauchy integral compensates the jump of 1_P exp exp, so E is entire; E does not depend on a and x_0, so the integral can always be taken over a contour at distance >= c from z; and |exp exp z| <= e in P \ Pi_+. E is real on the real axis because P is symmetric.
* H_n(t,y) = mean over w in S^{n-2} of E(t+i y.w) is harmonic (1 - |w|^2 = 0), real, H_n(t,0) = E(t), |H_n| <= exp(exp t)+C_0.
* The density of s = w.y/|y| is alpha_n(1-s^2)^{(n-4)/2} (for n = 3: (1-s^2)^{-1/2}/pi). With z = t+irs, r = |y| >= 2, H_n = alpha_n/(i r^{n-3}) int_{t-ir}^{t+ir} E(z)(r^2+(z-t)^2)^{(n-4)/2} dz. In the rectangle -1 < Re z < t, |Im z| < r, Re(r^2+(z-t)^2) = r^2+(Re z-t)^2-(Im z)^2 > 0, so the power is holomorphic there; at the two vertices t+-ir it has integrable singularities of order at least -1/2. The new path t-ir -> -1-ir -> -1+ir -> t+ir lies outside Pi_+ because r >= 2 > pi/2. So |H_n| <= C((t+1+r)/r)^{n-3} for n >= 4 and |H_3| <= C(((t+1)/r)^{1/2}+r/(t+1)). In all cases |H_n| <= C_n(1+t+|y|)^{n-2} for t >= 0, |y| >= 2.
* u_R(x) = H_n(R+2Rx_1,2Rx') - E(R): on B_{1/2} it is negative unless |x'| < 1/R; log M_R(1/2) = e^{2R}+o(1), log M_R(1) = e^{3R}+o(1), so log(1+N_R) = 3R+O(1). The volume is at most omega_{n-1}R^{1-n}.

Correct. (Numerical sanity test, not used as an argument: for n = 3,4,5, 0 <= t <= 3.2, 2 <= |y| <= 12 the quotient |H_n|/(1+t+|y|)^{n-2} is at most 0.21, while H_n(3.2,0) = 4.5 x 10^10.)

### 4.8 Appendix A

Not needed for Theorem 1.6, but short, so I read it too. Theorem A.1: if u is harmonic in B_1, not 0, u(0) = 0, then H^{n-1}({u=0} \cap B_1) >= c_n. Put I(h) = int_{B_{8/5}} |grad log|h||^{1/2}.

* Lemma A.2, N_h <= C(1+I(h)^2) for every h harmonic in B_4. Let t_* maximize beta(t)(3/2-t)^{2n} on [11/10,3/2], v = beta(t_*), d = 3/2-t_*, eta = 1-2^{-1/(2n)}, w = eta d/20. On [t_*,t_*+20w] the frequency lies between v and v(1-eta)^{-2n} = 2v, and v w^{2n} >= c N_h, so vw/log(1/w) >= c N_h, and Lemma 5.1 gives a stable ball D of radius w with N_h(D/2) >= c v w. The estimate of Section 4 in D scales with the factor w^{n-1/2}, so I(h) >= c w^{n-1/2}(vw)^{1/2} = c(v w^{2n})^{1/2} >= c N_h^{1/2}. Correct.
* Lemma A.3: Prop. 3.2 (q = 1/2) with the density m of the nodal set as a parameter. Correct.
* Lemma A.4: a lower bound c(n,kappa) for doubling index <= kappa (compactness; the limit changes sign; projection onto a hyperplane), and 0 < m(u) < infinity for the infimum m(u) of the density r^{1-n}H^{n-1}({u=0} \cap B(p,r)) over balls in B_{1/2} centred at zeros (the frequency at the scale 1/8 is bounded on the closure of B_{1/2} for the fixed function u). Correct.
* Conclusion: take a ball with density at most 2m(u) and rescale it to B_4. By A.3 and A.2 I(h) <= C_n and N_h <= C_n, and then A.4 gives density >= c_n, so m(u) >= c_n. Correct; no circularity: the statements used from Sections 2, 4, 5 do not use Theorem 3.1.

With this appendix Theorem 1.4 is also independent of Logunov's theorem.

## 5. The small-cube estimate: the mismatch and its repair

**What is cited.** Prop. 6.3 of the preprint copies [LPS, Prop. C.1]: G holomorphic in |z| <= 3^k in C^n, max_{|z| <= 2^k}|G| <= |G(0)|e^d, G >= 0 on the real cube Q_0 = [-1,1]^n, d >= d(n); *R \subset (1/2)Q_0 any sub-cube*, divided into cubes R_i of side about 1/d; then for every eps there is a set E with |E| <= eps and |log G - log(mean of G over R_i)| <= C_{n,eps} on R_i \ E.

**What [DF88, Prop. 5.11] says.** "Suppose k is a sufficiently large integer depending on n. Let G(z) be holomorphic in |z| < 3^k ... Suppose R is *a suitable cube* contained in Q. Subdivide R into cubes R_mu of sides having length B_5/d. Let eps > 0 be given and suppose d is *sufficiently large*. Outside a set E of measure less than eps, |log G(x) - log Av_{R_mu}G| < B_6, x in R_mu - E." The proof takes R inside a fixed small set W(U) (Lemma 5.10 there), which depends only on n, and the threshold for d may depend on eps. So two things are different: "suitable cube" has become "any sub-cube of (1/2)Q_0", and the threshold for d has lost its dependence on eps.

**Why it is harmless.** The second difference is irrelevant: in Lemma 6.4 the number T_0 may depend on delta, hence on eps. The first is repaired inside the proof of Lemma 6.4 as follows. (I also read Section 5 of [DF88] itself, Prop. 5.1 to Prop. 5.11, and found the proof correct, with the harmless remark that the inductive Prop. 5.9 has to be read with polydiscs.)

*Repair.* Let R_n = c_n+[-rho_n,rho_n]^n be a cube for which [DF88, Prop. 5.11] holds; it depends only on n, |c_n| <= sqrt(n), and every sub-cube of it is again suitable, because the proof uses only that R lies in a compact part of W(U). The threshold for d and the bound B_6 do not depend on the position of the sub-cube: the estimate is transported from one estimate for G o W on Q, and the cubes R_mu that lie in no W(Q_nu) have total measure at most C B_5/B_2 for every such R. Fix s = s(n) so small that s sqrt(n) <= 1/10 and 3^k s is less than the radius (a constant depending on n) of the complex balls about real points of B_2 to which f extends by [LPS, Claim C.4]. Put b = s rho_n/8. The chain argument of Step 1 works for all q in the closure of B_{17/10} and gives sup_{B(q,b)}|f| >= e^{-C_1T}. For a patch centre p_alpha in the closure of B_{8/5} put q_alpha = p_alpha - s c_n (so |q_alpha| <= 17/10) and choose a_alpha in the closure of B(q_alpha,b) with |f(a_alpha)| >= e^{-C_1T}. Since a_alpha + s c_n is within b of p_alpha,

a_alpha + s R_n \supset p_alpha + [-7 s rho_n/8, 7 s rho_n/8]^n.

Now use K_alpha = p_alpha+[-s rho_n/4,s rho_n/4]^n (finitely many of these cover B_{8/5}), R_{alpha,0} = p_alpha+[-s rho_n/2,s rho_n/2]^n, m = ceil(AT), mesh h = s rho_n/m, and R_{alpha,1} = R_{alpha,0}+(h/2)(1,...,1). For large T both cubes lie in a_alpha+sR_n. So in the variable z = (x-a_alpha)/s both are sub-cubes of the suitable cube R_n, divided into cubes of side rho_n/m, and the printed Prop. 5.11 applies to G_alpha(z) = f^C(a_alpha+sz)^2 with d = m and B_5 = rho_n. The other steps of the proof (bad cubes, comparison of neighbours, chains) are unchanged: K_alpha has the margin s rho_n/4 inside R_{alpha,0}, and A is chosen with A > 2 sqrt(n) s rho_n, so that sqrt(n) h < r/2.

So Lemma 6.4 holds as stated. In 6.5 it is proved without any small-cube estimate.

## 6. Independent proofs of the cited inputs

These short proofs show that Theorem 1.6 does not depend on the exact wording of the citations. Together with Section 4 they give a proof of Theorem 1.6 that uses only textbook facts.

### 6.1 Stable ball lemma (Lemma 5.1)

Let v <= beta <= 10v on [rho-10w,rho+10w], the shell in B_2 \ B_1, w < 1/20, vw >= L_n log(1/w). For 0 < tau <= w the Poisson kernel gives M(t) <= C_n tau^{1-n}L(t+tau) (t+tau <= 2), and L(t')/L(t) lies between (t'/t)^v and (t'/t)^{10v}. Let |x_0| = rho, |u(x_0)| = M(rho), and D = B((1-w/rho)x_0, w), a ball that touches the sphere |x| = rho from inside at x_0. Then 4D lies in rho-5w <= |x| <= rho+3w, D/2 in |x| <= rho-w/2, and x_0 is in the closure of D and in 2D.

* N(D/2) log 2 >= log(M(rho)/M(rho-w/2)) >= log(L(rho)/L(rho-w/4)) - C_n log(4/w) >= vw/8 - C_n log(4/w).
* N(2D) log 2 <= log(M(rho+3w)/M(rho)) <= log(L(rho+4w)/L(rho)) + C_n log(1/w) <= 40vw + C_n log(1/w).

If L_n is large, N(D/2) >= vw/8 and N(2D) <= 60vw <= 480 N(D/2). This is Lemma 5.1 with c_n = 1/8, S_n = 480.

### 6.2 A Remez inequality that suffices for Lemma 4.4

*Claim.* If Q is a real trigonometric polynomial of degree <= m and |Q| <= t off a set of measure <= s <= 1/2 in [0,2 pi), then |Q| <= t e^{3m sqrt s} everywhere. Proof: let 0 be a maximum point of |Q|, E(theta) = (Q(theta)+Q(-theta))/2 = q(cos theta), deg q <= m. In [0,pi] |E| <= t off a set of measure <= s, so |q| <= t on [-1,1] off a set of length <= s, and the algebraic Remez inequality gives |Q(0)| = |q(1)| <= t T_m((2+s)/(2-s)) <= t e^{3m sqrt s}. In Lemma 4.4 choose s with 3(Lambda+1) sqrt s < eps/2 instead of C_1(Lambda+1)s < eps/2. Nothing else changes.

### 6.3 Upper bound for the nodal volume (the use of Theorem 1.3 in Prop. 6.5)

Needed: M_f(4) <= e^{A_0T}M_f(3/2), T >= 1, implies H^{n-1}({f=0} \cap B_2) <= C(n,A_0)T. Normalize M_f(3/2) = 1. Let theta > 0 be small and b << theta, both depending only on n. By the chain argument each ball B(q,b), |q| <= 2+theta, contains a point a with |f(a)| >= e^{-C_1T}. On every line through a, zeta -> f(a+zeta w) extends to |zeta| <= 1/2 with the bound C e^{A_0T}, so by Jensen f has at most CT zeros on the segment |zeta| <= 1/8. For x_0 in B_2 take such points a_k near x_0+theta e_k, k = 1,...,n. For x in B(x_0,b) the directions (x-a_k)/|x-a_k| are within C b/theta of -e_k, so for every unit vector nu one of them has |<nu,.>| >= 1/(2 sqrt n). The area formula for the radial projections from a_k (Jacobian |<nu,(x-a_k)/|x-a_k|>| |x-a_k|^{1-n} on the regular part of {f=0}; the singular part has dimension <= n-2) gives H^{n-1}({f=0} \cap B(x_0,b)) <= C_n theta^{n-1} CT. Cover B_2 by finitely many balls B(x_0,b).

### 6.4 The two moments in Prop. 6.5 without nodal volumes (no use of Theorem 3.1, Prop. 3.2 and Theorem 1.3)

For xi in E the function phi(zeta) = f_xi(3/2+zeta/4) satisfies |phi| <= e^{CN} in |zeta| < 2, |phi(0)| >= e^{-CN}, and Corollary 2.2 gives int_I Y^{1/2} >= kappa, Y = |phi'/(N phi)|, I = (-2/25,2/25). By 6.5, Step 1 below, phi'/phi = sum 1/(zeta-alpha_i) + O(N) on I with at most CN zeros alpha_i, and the weak type (1,1) estimate gives |{Y > y}| <= C/y, so int_I Y^{3/4} <= C'. Hence |{zeta in I: Y >= a}| >= kappa_1 with a = (kappa/(2|I|))^2, by Hoelder as in Prop. 6.5. Since |d_r log|f|| = 4|phi'/phi|, integration over E gives |{x in B_{8/5}: |grad f| >= 4aN|f|}| >= eta(n,S) > 0. The rest of the proof of Prop. 6.5 is unchanged. So no estimate of nodal volumes is needed for the positivity set.

### 6.5 Lemma 6.4 without the small-cube estimate

Let f be harmonic in B_4, M_f(3/2) = 1, |f| <= e^{A_0T}. For |p| <= 2, |w| = 1 let F_{p,w}(zeta) = sum_k P_k^{(p)}(w)zeta^k, where f(p+y) = sum P_k^{(p)}(y); it is holomorphic in |zeta| <= 1/2, bounded by C_ne^{A_0T}, and F_{p,w}(t) = f(p+tw) for real t. Put l = 1/16.

*Step 1 (one variable).* Let F be holomorphic in |zeta| < 8l, |F| <= e^{KT}, |F(0)| >= e^{-KT}, L >= 1, eta > 0, T >= L/l. Then there is C_* = C_*(K,L,eta,l) such that sup_{|tau| <= L/T}|F(t+tau)| <= C_*|F(t)| (complex tau) for all t in (-l,l) outside a set of measure eta l. Proof. By Jensen F has m <= 3KT zeros alpha_i in |zeta| < 4l. Write F = B g with the Blaschke product B of this disc. KT-log|g| is a positive harmonic function there, at most 2KT at 0, so by Harnack |grad log|g|| <= 6KT/l in |zeta| <= 2l; the factors 1/(16l^2-conj(alpha_i)zeta) contribute at most 3KT/(2l) more. Since log|1+w| = (1/2)log(1+2 Re w+|w|^2) <= Re w+|w|^2/2 for all complex w,

log|F(t+tau)/F(t)| <= |tau| |sum_i 1/(t-alpha_i)| + |tau|^2 sum_i |t-alpha_i|^{-2} + 8KL/l.

For poles in one closed half plane |{t: |sum 1/(t-alpha_i)| > lambda}| <= 2 pi m/lambda (Kolmogorov; Re(Phi/(Phi+lambda)) >= 1/2 where |Phi| >= lambda, for Phi with nonnegative real part), so for all poles |{|sum| > 2 lambda}| <= 2 pi m/lambda. Off the intervals |t-Re alpha_i| < 1/lambda, of total length at most 2m/lambda, int sum|t-alpha_i|^{-2} <= 2m lambda, so |{sum|t-alpha_i|^{-2} > lambda^2}| <= 4m/lambda. Take lambda = 33KT/(eta l); then |tau| lambda <= 33KL/(eta l), independent of T.

*Step 2 (most values are not too small).* By the chain argument there are finitely many points a_alpha (their number depends on n) with |f(a_alpha)| >= e^{-C_1T} such that the balls B(a_alpha,l) cover B_2. On each line through a_alpha the factorization of Step 1 gives log|F(t)| >= sum log|t-alpha_i| - CT, and int_{-l}^{l}|sum log|t-alpha_i||dt <= CT. So |{x in B_2: |f(x)| <= e^{-KT}}| <= eps(K), eps(K) -> 0 as K -> infinity, uniformly in f and T.

*Step 3 (Fubini).* Let L = 64L_0 and Bad_w = {x: sup_{|tau| <= L/T}|F_{x,w}(tau)| > C_*|f(x)|}. If |f(p)| > e^{-KT}, Step 1 for F_{p,w} (with max(K,A_0+1) in place of K) shows that p+tw is in Bad_w for t in a set of measure <= eta l of (-l,l). Averaging over t and p in B_{8/5+l}: |Bad_w \cap B_{8/5}| <= |B_2| eta/2+eps(K) for every w. So for every theta > 0, outside a set of x in B_{8/5} of measure (|B_2| eta/2+eps(K))/theta, the normalized measure of {w: x in Bad_w} is at most theta.

*Step 4 (all directions at once).* Let x be such a point. For the good w Cauchy's estimate gives |P_k^{(x)}(w)| <= C_*|f(x)|(T/L)^k for all k. If theta = theta(n) is small, then through a maximum point of |P_k^{(x)}| on the sphere there is a great circle on which the bad w have measure at most C theta^{1/(n-1)}, and 6.2 gives |P_k^{(x)}| <= 2^kC_*|f(x)|(T/L)^k on the whole sphere. Summing over k: |f(x+y)| <= 2C_*|f(x)| for |y| <= L/(4T) = 16L_0/T = 16r. By the mean value inequality for f^2, int_{B(x,16r)}f^2 <= 4C_*^2 16^n |B(x,r)| f(x)^2 <= 4C_*^2 16^n int_{B(x,r)}f^2.

Choose theta(n), then K large and eta small so that the exceptional measure is at most delta. This proves Lemma 6.4 with gamma_0 = 4C_*^2 16^n, T_0 = T_0(n,A_0,L_0).

## 7. The weakest points and why they hold

1. **The pointwise upper limit at the point 0 in Lemma 2.1.** L^1 convergence alone would not transfer the lower bound |f(0)| >= e^{-eps T}. It holds because all zeros are reflected to one side of the axis, so the potential is a decreasing limit from the other side and equals the constant c at every point.
2. **The exponent in the Remez inequality of Lemma 4.4.** A loss e^{Cm} with a fixed C would destroy the proof, because eps has to be smaller than b/8. The loss is e^{Cms} (or e^{3m sqrt s}) with s at our disposal.
3. **The small-cube estimate** (Section 5): the only place where a citation says more than its source. Repaired, and replaced by an independent proof in 6.5.
4. **The order of constants and the number of layers in Theorem 6.1.** T_1 depends on S_n, Q on T_1, v_* on Q; the number of layers is bounded by C log(1+N) only because beta_f(19/10) <= C(N+1) with a loss of radius from B_4 to B_{19/10}. Both are in order. The exponent 1-n comes from Hoelder's inequality with n and the number of layers and is attained when all layers have the same width.
5. **The contour deformation for n = 3** (weight (1-s^2)^{-1/2}). The vertex singularities are integrable, and the bound was also tested numerically.

Attempts to refute. (i) u = Re(x_1+ix_2)^m: positivity set of proportion 1/2. (ii) The planar examples of [NPS] extended by constants: volume about 1/log N, larger than (log N)^{1-n}: no contradiction. (iii) The examples u_R themselves: beta(rho) is about 2R rho exp(R+2R rho), the layers have width about 1/R, their number is about R, and each contributes about R^{-n}: total R^{1-n}, equality up to constants in every step of the proof. (iv) N close to its minimum: Case 1. (v) For n = 2 the same argument gives 1/log N, the theorem of [NPS]. (vi) The proof nowhere uses n >= 3 in an essential way except in the weights (n-4)/2 of the examples.

## 8. Provenance and reception

Single-author preprint, unrefereed. Automated assistance is disclosed by the author, who states that he wrote and verified all statements and proofs and takes full responsibility. J. Greilhuber, A. Logunov and M. Sodin are thanked for the remark that the method for the nodal volume also gives the positivity set and another proof of Nadirashvili's conjecture (v2, acknowledgements). No withdrawal, erratum or objection was found (arXiv listing, arXiv API, web search on 22 December 2026). No citing paper was found by web search and in arXiv; the citation indexes could not be queried today (rate limits). No published human check was found.

## 9. What was not checked

* The proof of Logunov's theorem (Theorem 3.1) in [L] (refereed). Neither main theorem depends on it: for Theorem 1.6 see 6.4, for Theorem 1.4 see 4.8.
* The original paper of Erdelyi (see Section 1); 6.2 replaces it.
* Constants: the preprint claims no numerical values.

## 10. Proposed text for the sheets

N227 (bullet for "Previous results"; the status line would be "SOLVED (preprint)"):

```latex
\item \emph{Solved (preprint).} Z.~Wang \cite[Thm.~1.6]{Wang} (arXiv:2609.11444, version~2 of 22~September 2026, 43~pages, unrefereed;
automated assistance disclosed by the author): if $n\ge3$ and $u\not\equiv0$ is harmonic in a unit ball $B'\subset\R^n$ and vanishes at its
centre, then $|\{u>0\}\cap\frac12B'|\ge c_n(\log(1+\mathcal N))^{1-n}$, $\mathcal N=\log_2(\sup_{B'}|u|/\sup_{\frac12B'}|u|)$. If $P>0$ on
$B(0,\frac12)$ there is nothing to prove. Otherwise $P$ has a zero $p$ with $|p|<\frac12$; for $u(y)=P(p+\frac y2)$ Chebyshev's inequality on
lines gives $\mathcal N\le2N$, so $|\{P>0\}\cap B|\ge c(\log(1+2N))^{-2}\ge c_dN^{-d}$ for every $d>0$. The answer is yes. The question is not
mentioned in \cite{Wang}; the reduction is a remark of this project. The complete proof was checked independently twice by this project.
```

N084 (part (a); part (b) keeps its own text):

```latex
\item \emph{Part~(a): solved (preprint).} \cite[Thm.~1.6, Prop.~6.6]{Wang} (arXiv:2609.11444, version~2 of 22~September 2026, unrefereed;
automated assistance disclosed by the author): $\Phi_n(\beta)\asymp_n(\log\beta)^{1-n}$ for every $n\ge3$. For the lower bound note that
$\beta(\mathbb B,u)=\mathcal N\log2$. The examples are averages over $\mathbb S^{n-2}$ of the entire function of \cite[\S6.1]{NPS}; they are stated
for $\frac12\mathbb B$, and the same proof works for $\mathbb B$. The complete proof was checked independently twice by this project. Part~(b)
is not addressed in \cite{Wang}.
```

(The words "checked independently twice" require that the second reader also finds no gap. The coordinator has meanwhile changed both sheets (seen at 02:39 PT). I compared the new text with this report: the theorem, the reduction, the constants pi/6, 1.9 and 1/8, the form of the sharpness statement and the description of the discrepancy are correct.)

Bibliography:

* [Wang] Z. Wang, *Sharp lower bounds for the volumes of nodal and positivity sets of harmonic functions*, preprint, arXiv:2609.11444v2, 22 September 2026.
* [NPS] F. Nazarov, L. Polterovich, M. Sodin, *Sign and area in nodal geometry of Laplace eigenfunctions*, Amer. J. Math. 127 (2005), no. 4, 879--910; arXiv:math/0402412.
* [LPS] A. Logunov, L. Priya, A. Sartori, *Almost sharp lower bound for the nodal volume of harmonic functions*, Comm. Pure Appl. Math. 77 (2024), no. 12, 4328--4389; arXiv:2303.07165.
* [L] A. Logunov, *Nodal sets of Laplace eigenfunctions: proof of Nadirashvili's conjecture and of the lower bound in Yau's conjecture*, Ann. of Math. (2) 187 (2018), no. 1, 241--262; arXiv:1605.02589.
* [DF88] H. Donnelly, C. Fefferman, *Nodal sets of eigenfunctions on Riemannian manifolds*, Invent. Math. 93 (1988), no. 1, 161--183.

## 11. Comparison with the project's own proof (opened after the verdict was on file)

`targets/positivity-volume-analytic/constructor_A.md` was opened at 02:38 PT, for comparison only; it is not audited here. Both proofs give the same theorem (log(3+beta) there, log(1+N) here; the two differ by constant factors because N >= c(n)) and the same examples, and the reduction for N227 is the same as in 3.1. Both have the same scheme: frequency layers, compactness with the zeros reflected to one half plane, bounded doubling off a small set, a zero near most points, Hoelder's inequality. They differ in the following steps.

| step | preprint | own proof |
|---|---|---|
| layers | factor 10; kept if v_j w_j^2 >= Q | factor 2; kept if 2^j delta_j >= C(1+log(1/delta_j)) |
| place in the layer | stable ball D, radial lines from its centre, many good directions by a Remez inequality on the sphere | maximum point of the middle sphere, lines parallel to its radius |
| compactness lemma | L^q norm, q < 1, of f'/(Tf); lower bound for \|f\| at one point, so a pointwise upper limit is needed | measure of {\|F'\| >= cK\|F\|}; only averages over intervals, no pointwise limit |
| many points with large logarithmic derivative | moments 1/2 and 3/4; the second uses Logunov's theorem and the upper bound for the nodal volume | directly from the lemma, no nodal volumes |
| bounded doubling at scale 1/T | small-cube estimate of [DF88] on two overlapping grids | on lines, then in all directions by the Remez inequality of Brudnyi and Ganzburg |
| positivity near a zero | L^2 doubling and the mean value property (Lemma 6.2) | Harnack's inequality for max w - w |
| scope | Euclidean, n >= 3; also the nodal volume (Theorem 1.4) | also real-analytic metrics close to the Euclidean one, hence N084(b) for real-analytic manifolds; also polynomials for the sharpness in N227 |

Consequences. (i) The two places where the preprint quotes hard theorems (Logunov's theorem, the small-cube estimate) are exactly the places where the own proof uses something else. So an error in one of these quotations would not affect the result. (ii) The substitutes in 6.4 and 6.5 were written down before the file was opened, but not without any knowledge of it: the sheets of N227 and N084, which I had to read for the printed questions, contain a sketch of the own proof, with the words "first on lines, and then in all directions at once by a Remez inequality". So the idea of 6.5 is that of Lemmas 4 and 5 there; the details are my own (Kolmogorov's inequality instead of the square root of the Cauchy sum, great circles instead of convex bodies, lines through all points where |f| is not too small). (iii) I found no contradiction between the two texts. (iv) The preprint has priority for part (a) and for the examples; the sheets say so.
