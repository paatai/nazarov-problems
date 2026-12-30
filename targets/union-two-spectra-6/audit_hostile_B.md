Curated by Paata Ivanisvili

# N132, text 6B (union of two spectra, folder union-two-spectra-6, Section 3): hostile audit
Audited file: n132_6B_audit_version.md, md5 69b058e1b00b6295241e9277671cb207 (verified). Started 02:35 AM PT, finished 03:00 AM PT, December 30, 2026. Status: FINAL.
Order of work: Theorem 4 with everything it uses (Reduction, Lemma 0, Theorem 1 (iii)=>(ii), Proposition 2, Lemma U), Theorem 1, Theorem 3, Lemma U, Proposition 2. No blind reconstruction and no other audit of this text was read. Computer checks: folder n132_6B_audit_code.

## 0. Verdicts
| claim | verdict |
|---|---|
| Theorem 4 (absolute m_0<1/2 for a B_4-set and a B_2-set) | VALID. No gap found; second proof of the decisive Steps 4-6 in 3.1. Superseded: a B_3-set and any set from Z_R, all mu(E)>0 (Section 5, found independently in this audit) |
| Theorem 1 (the smaller goal is a statement on two functions) | VALID (one citation to be corrected, issue 1) |
| Theorem 3 (residue classes) | VALID |
| Lemma U (uniqueness on connected compact groups) | VALID; known (Hare 1988, Theorem B), credit to be added |
| Proposition 2 (R=1: only small coefficients) | VALID WITH FIXES (issue 2: one sentence on the enumeration) |

## 1. Steps checked (order of the task)
### 1.1 Tools used by Theorem 4: Reduction, Lemma 0, Theorem 1 (iii)=>(ii)
| step | what I checked | result |
|---|---|---|
| Reduction, source | Read the source in the fourth paper (zygmund-union-few-scales). **The numbers in the audited text are wrong:** the lemmas are Lemma 2.1, Lemma 2.2 and Remark 2.3 (Section 2), not 3.1, 3.2. The proof (integer d(m), translation t_n with mu(E_n cap (E_n-t_n)) = mu(E_n)-delta, dimension d_0+1 at level c, gain delta) uses only: L^2_Lambda is invariant under translations, finite subsets stay in the family, hypothesis (i). No property of the pair enters. | correct |
| Reduction, use for a class of pairs | The family {Lambda_1 u Lambda_2} is hereditary if the class of pairs is closed under subsets (Lambda' = (Lambda' cap Lambda_1) u (Lambda' cap Lambda_2)). Hypothesis (i) is Lemma 2.1(b) with J=2: C<=2 if mu(T\E) <= 1/(16(1+R)). N->infinity and eps->0: choose N=n, eps=1/n. | correct |
| Lemma 0 | (a) N rho is a projection of rank N, HS norm^2 of rho = 1/N, at most R terms per coefficient. (c) same with T. (d) g+F_2 = (1/N) sum gamma_i conj b_i, g+F_1 = (1/N) sum a_i conj gamma_i; I get |p_j-1/2| <= delta/m and int_E|g+1/2| <= 2 delta, so the stated constants are generous. | correct |
| Theorem 1 (iii)=>(ii) | (1/N) sum ||a_i - w b_i||^2 = 1 - 2 int w Re g = 1 + 4 int_E Re g (uses int g = 0) <= 1 - 2m + 16 delta/m; one index i; ||a_i||, ||b_i|| >= 0.61; normalisation costs a factor <= 4. Only the Reduction and Lemma 0 are used, so the step works for every hereditary class of disjoint pairs from Z_R. | correct |
| Remark (1) after Theorem 1 | For m_0 > 1/2 - min{1/100, c^2/49} choose eta strictly between 1/2-m_0 and the minimum (if m_0<=1/2). Then c <= 7 eta^{1/2} < c, contradiction. | correct |

### 1.2 Theorem 4, step by step
| step | what I checked | result |
|---|---|---|
| 0 | The class C_4 (B_4-set, disjoint B_2-set) is closed under subsets and is one fixed class, so c_4>0 gives absolute m_0, C_0. B_2 = Z_1 (also for repeated elements). B_4 => B_3 => B_2 (add a fixed element of the set to both sums). The Reduction gives finite pairs; infinite Lambda_j follow by Lemma 2.1(a) of the fourth paper. | correct |
| 1 | ||alpha||_8^8 = sum_s N_s^2 prod|coeff|^2 <= 24 (N_s <= 24 orderings). ||alpha||_4^4 = 2 - sum|alpha^|^4. beta^2-alpha^2 = (beta-w alpha)(beta+w alpha), exponents 1/2+1/4 = 3/4, then 1/4+3/4 = 1. |beta|^2-|alpha|^2 = Re((beta-w alpha)conj(beta+w alpha)), because beta conj(alpha) - alpha conj(beta) is imaginary. Final: 2 + 2 - 2*2 + o(1). beta is used only in L^4. | correct |
| 2 | Unordered pairs: sum over ordered pairs of q(u)q(u') = half of the sum of |coefficient of beta^2|^2 = 4q(u)q(u'), and |x|^2 <= 2|x-y|^2+2|y|^2; this gives exactly the stated bound. Tested on 300 pairs (random, translates, reflections, dilates): never violated. | correct |
| 3 | pi(D)=2u; two values of u' give v_1+v_2+v_3+w_4 = w_1+w_2+w_3+v_4, four elements on each side: here "sums of 4 elements are unique" is indispensable. Computer: for B_2- and B_3-sets the vector is not unique (5136 of 20102 and 3119 of 22866 values), for B_4-sets never (0 of 8040). (1) follows by exchanging u, u'. | correct |
| 4 | Components: 1-sum q(c)^2 <= mass outside E = o(1), so max q(c) >= 1-o(1). kappa well defined, supp kappa in supp D(u), at most 4 coordinates; (2) is half of (1). | correct |
| 5 | Fubini gives x_0. For a != c, b != d, a != b, c != d there is no cancellation in e_a-e_b-e_c+e_d (l^1 norm 4), so it is not e_s-e_t; exhaustive check, no exception. sum rho^2 <= max rho. (a_0,b), (a,b_0) with a != a_0, b != b_0 are not adjacent; product of masses o(1). | correct |
| 6 | K_c has <= 5+4 elements, a(.) is injective on X_1, so mass of {a(u) in K_c} <= 9 tau. Star: c>=0 and sum c_v = 0, so c=0, kappa=-2y => kappa=0,y=0, D(u)=2e_a, 2u=2a, u=a in Lambda_1 (Z has no element of order 2). Co-star: coefficient of c at a(u) is >= 1. | correct |

Order of the constants: tau_n -> 0 (Proposition 2), then delta_n, then the masses o(1) of Steps 2-5; only finitely many steps, each with a bound that depends on the previous ones and not on the pair. The formal group V depends on n, but only supports of at most 9 elements enter. Uniformity in the spectra: complete.

### 1.3 Theorem 1
| step | what I checked | result |
|---|---|---|
| (ii)=>(i) | trivial (1/2 >= m_0) | correct |
| (i)=>(iii) | On {w=1} (or {w=-1}) of measure >= 1/2 the function alpha-beta (alpha+beta) has modulus |alpha-w beta|; norm^2 = 2 by disjointness; so 2 <= S||alpha-w beta||^2. No finiteness of the spectra is needed. | correct |
| (iii)=>(ii) | see 1.1. "(ii) is false" means: the supremum is infinite for every m_0<1/2; the Reduction is used with m=m_0 in (1/2-eta,1/2) and m'=1/2-eta. | correct |
| Remark (2) | alpha(x+1/2)=alpha(x), beta(x+1/2)=-beta(x), so ||alpha-w beta||^2 = 2 int_{outside I}|p|^2; {0,2,...} in [0,D] has R<=D/2; the concentration defect of the best polynomial decays exponentially in D. | correct |
| Remark (3) | Own search (alternating maximisation of int|Re alpha conj beta|, sets kept in Z_1): 0.97733 for {0,2}/{1,3}; 0.98468 for {-22,-12,-4,0,2,28}/{-21,-11,-3,1,3,29}. So c(1)<=0.176, slightly better than the text. With Lambda_1 a B_4-set: 0.98215, so c_4<=0.189. | correct |

### 1.4 Theorem 4 against examples
| example | outcome |
|---|---|
| Translates Lambda_2=Lambda_1+r | This is the "star" of Step 5 with c != 0: D(u)=2e_a+c. Step 6 excludes it because u+u'=v_1+v_2 would need a+a'+2r in Lambda_1+Lambda_1 for almost all pairs. Consistent with item (ii) of the sheet. The best small pairs found by computer are of this type (r=1). |
| Reflections Lambda_2=s-Lambda_1 | The "co-star"; Step 6 excludes it (negative coefficients). Here M(k)<=2, so R(Lambda_1 u Lambda_2)<=6 and Nazarov's theorem applies anyway. |
| Products of Riesz type | If alpha=alpha_1(x)alpha_2(Nx) with two terms in each factor, a+Nb+a'+Nb'=a+Nb'+a'+Nb, so the spectrum is not a B_2-set. No tension with Theorem 4. |
| Chirps in F_p^d lifted to Z | {(x,x^2)} and the grids of item (xix) are B_2 but not B_3; {(x,x^2,x^3,x^4)} is B_4 for p>4. In a group of odd order Steps 1-6 work verbatim for families with coefficients -> 0 (2u=2a => u=a), so no exact pair alpha=w beta with a B_4-spectrum and spread coefficients exists there either. |
| Computer search in Z | Greedy extension of small pairs in C_4 (up to 11 frequencies): value never above 0.983; the coefficients stay concentrated (largest modulus about 0.7-0.9). |

### 1.5 Theorem 3
| step | what I checked | result |
|---|---|---|
| Z(q,S) | Z<=q-1 because 0 is not in S (mean 1). Chebotarev for q prime: |S|+1 zeros would give a singular minor. Z(q,{r})=gcd(q,r). Computer: no exception for q=3,5,7,11, |S|<=3, and for all q<=12, |S|=1; for composite q the bound |S| fails (e.g. S={2,4}, q=6), as the text says "q prime". | correct |
| class C | M(k) decreases for subsets, so (A), (B) are hereditary; the common sign in (B) may depend on the pair; M(0)=0. | correct |
| phi_0 | 1/2+g-g_l; int_E|g_l| <= (T/N)^{1/2}; eta->0 for fixed T, m'. | correct |
| E_i | E_i has period 1/Q_i, and E_{i-1} has period 1/Q_{i-1}=q_i/Q_i, so "x+j/Q_i, j in Z/q_i" is well defined. Fubini: q mu(E_{i-1}) <= Z(1-mu(E_i))+q mu(E_i); this gives 1-mu(E_i) <= (1-mu(E_{i-1}))/(1-Z/q). Product <= (1-m')/(1-theta) < 1. | correct |
| smallness | k=Q_{i-1}k', e(jk/Q_i)=e(jk'/q_i); classes k'=0 (phi_i) and k' in S_i. c_0 is a functional of the values on I, finitely many I, so C_i depends on q_i, S_i only. Integration over E_i costs the factor q_i. | correct |
| end | phi_l has frequencies of one sign and mean 1/2; ||H||_2 <= 1/2+1/2+(R/N)^{1/2} <= 2 for N>=R; Jensen; t log(C'eta/t) decreases for t >= C'eta/e. | correct |
| special cases | (1), (2), (3) follow. (2) holds for every q, not only primes. | correct |

Order of constants: R,T,m,q_i,S_i -> m' -> kappa, C_i -> C' -> eta small -> N large, eps small. Uniform over the class C.
**Remark (elementary proof of special case (2), explicit).** Let Lambda_1 in qZ, Lambda_2 in qZ-r, gcd(q,r)=1, mu(E)>1/q. Then f(x+j/q)=alpha(x)+e(-jr/q)beta(x). The set E_1 of the x with at least two of the points x+j/q in E has measure >= (q mu(E)-1)/(q-1), and there |alpha|^2+|beta|^2 <= C_q sum_j 1_E(x+j/q)|f(x+j/q)|^2. Nazarov's theorem for each of the two spectra on E_1 finishes the proof. So (2) needs neither the Reduction nor Lemma 0; it holds for any two spectra from uniform families, with explicit constants. For the group T x Z/q the threshold 1/q is optimal.

### 1.6 Lemma U
| step | what I checked | result |
|---|---|---|
| (1) | Finitely many characters generate Z^r in the torsion-free G°; the inclusion is dual to a surjection K -> T^r, Haar measure goes to Haar measure; a nonzero polynomial on T^r vanishes on a null set. | correct |
| (2) | sum_i m 2^{-i-1} = m/2. If all f(.+t), t in U_i, lie in W, dim W=i-1, then (lambda_1(t),...,lambda_i(t)) (after division by the nonzero coefficients) lies in a proper subspace, so a nonzero polynomial vanishes on the open set U_i. f(x+t_i)=0 for x in E-t_i. Gram-Schmidt keeps the zeros on E'. | correct |
| (3) ||T_x||_e <= ||x||_2 | y=|x|^2 is bounded, off-diagonal part of P_1 y P_1 has HS norm^2 <= R||y||_2^2; 0<=A<=B implies ||A||_e<=||B||_e. | correct |
| (3) polynomials | W_k*W_l maps lambda to lambda+l-k with both in Lambda_1: at most R such lambda (k != l). W_k*W_k = projection on D_k; the D_k are almost disjoint; so the diagonal operator is <= max|x_k|^2 outside a finite set. | correct |
| (3) coefficient bound | k != 0 has infinite order, k(x) is uniform on the circle; conditional expectation + bathtub: sin(pi m')/pi < m'. This is the only place, besides (1), where "torsion free" is used. | correct |
| (4) | compactness of P_j(chi-m')P_j; <T_chi a_i,b_i> = -int_{E'}|b_i|^2 -> -m'/2, but limsup <= ||T_chi||_e/2 < m'/2. | correct |

### 1.7 Proposition 2
| step | what I checked | result |
|---|---|---|
| enumeration | |c_{n,j}|^2 <= 2/j. An enumeration by non-increasing modulus exists only if no zero coefficients follow infinitely many nonzero ones: see issue 2. The added points 2^{2^j}L_n: differences of new points are multiples of L_n (>= 12L_n), new-old differences lie within L_n/4 of 2^{2^j}L_n, and 2^a-2^b=2^c only for a=b+1, impossible for exponents 2^i, 2^l; so Z_1 is kept. | correct after the fix |
| limit group | diagonal sequence over countably many relations r; Z^(N)/R torsion free; Lambda_i° in Z_1 because a relation in the limit holds for all large n. | correct |
| (2) | uniform convergence of coefficients from ||alpha_n^2-beta_n^2||_1->0. In Z_1 each coefficient of alpha_n^2 is one product (R=1 is used here). If L != 0, both factors have modulus >= |L|/3, so bounded indices; a pair of indices that occurs infinitely often is a relation for all large n. If L=0 on one side, exchange the roles. | correct |
| (3) | (alpha°-beta°)(alpha°+beta°)=0 a.e. on the connected group K, Lemma U, disjoint spectra. | correct |
| second statement | contraposition by a sequence. | correct |

## 2. Issues (none fatal)
| no. | place | kind | issue and complete fix |
|---|---|---|---|
| 1 | "Source of the Reduction" (after Lemma 0) | to be fixed (citation) | The numbers are wrong. In the fourth paper (zygmund-union-few-scales) Lemma 3.1 is about averages and Lemma 3.2 about g. Write: "Source of the Reduction: Lemma 2.2 and Remark 2.3 there; its hypothesis (i) is Lemma 2.1(b) there (J=2: C(E,Lambda)<=2 if mu(T\E)<=1/(16(1+R))); for infinite Lambda_j use Lemma 2.1(a)." |
| 2 | Proposition 2, proof (1), enumeration | to be fixed (small) | A set with infinitely many nonzero and some zero coefficients has no enumeration with non-increasing moduli. Write: "We may assume that Lambda_1^(n)=spec alpha_n and Lambda_2^(n)=spec beta_n (subsets of sets from Z_1 are in Z_1). If the union is finite, we first add to Lambda_2^(n) the numbers 2^{2^j}L_n ... with coefficient 0." In step (2) only elements with nonzero coefficients are used, so nothing else changes. |
| 3 | Theorem 4, statement | to be improved | The hypothesis "B_4" is stronger than needed and the range mu(E)>=m_0 is much smaller than what is true: see Section 5. If Theorem 4 is kept, say that it is contained in the later theorem. |
| 4 | Theorem 4, Step 5 | cosmetic | "one of rho(a_0), sigma(b_0) is o(1), and the other is 1-o(1)": add "because rho(a_0)+sigma(b_0) >= 1-o(1)". |
| 5 | Lemma 0(d) | cosmetic | The proof gives |p_j-1/2|<=delta/m and int_E|g+1/2|<=2 delta. |
| 6 | Theorem 3, special case (2) | cosmetic | Mention the elementary proof (remark in 1.5), which gives explicit constants. |
| 7 | Remark (3) after Theorem 1 | cosmetic | A better pair is known: {-22,-12,-4,0,2,28}/{-21,-11,-3,1,3,29}, value 0.9846, c(1)<=0.176 (numerical, not rigorous). |

## 3. The decisive points, with my own derivation
### 3.1 Steps 4-6 of Theorem 4: a second, shorter proof
Given after Step 3: a probability measure q on Lambda_2 with atoms <= tau = o(1); a symmetric set E of pairs u != u' with (q x q)(E) >= 1-o(1); vectors D(u) in V (u in some pair of E) with coordinate sum 2, pi(D(u))=2u, and
 (*) D(u)+D(u') = 2p(u,u'), p(u,u')=e_v+e_v', v != v' in Lambda_1, for (u,u') in E.
By Fubini there is u_0 such that U_0={u: (u_0,u) in E} has q(U_0)>=1-o(1). Put kappa=D(u_0) and p(u)=p(u_0,u) for u in U_0. As pi(p(u))=u_0+u, the map u->p(u) is injective. For (u,u') in E, u,u' in U_0, (*) used three times gives 2p(u)-kappa+2p(u')-kappa=2p(u,u'), that is
 (**) p(u)+p(u') = kappa + p(u,u'), so kappa <= p(u)+p(u') in every coordinate.
The coordinate sum of kappa is 2, so kappa has a positive coordinate v_0. By (**) no pair of E lies in N x N, N={u in U_0: v_0 not in supp p(u)}; so q(N)^2=o(1), and p(u)=e_{v_0}+e_{a(u)} with injective a(.) for all u outside a set of mass o(1). A second positive coordinate v_1 of kappa would give, in the same way, a(u)=v_1 for all these u; so one atom would have the mass 1-o(1), which is impossible. Hence kappa has only one positive coordinate, it is <= 2 by (**), and the sum is 2. So kappa=2e_{v_0}, 2u_0=2v_0, and u_0=v_0 lies in Lambda_1 and in Lambda_2. Contradiction. QED
This confirms Steps 4-6 independently and avoids the components, the star/co-star lemma and the relation D(u)-D(u'). It uses "Lambda_1 is a B_4-set" only through the uniqueness of D(u) (Step 3), and "no element of order 2" only in the last line. (In Step 2 one still needs both parts of (M), because D is built from the sum and the difference.)

## 4. Where "sums of four elements are unique" is used; groups with elements of order 2
**Use.** (1) Step 1: ||alpha||_8 <= 4!^{1/8}; any bound ||alpha||_p <= K with p>4 is enough (D_1=o(1) in L^{4/3} and bounded in L^2, so o(1) in L^s, s<2), for example B_3 with p=6; the claim in Remark (2) is right. (2) Step 3: D(u) does not depend on u'. This is the essential use. Elsewhere only the B_2-property of Lambda_1 is used (value of ||alpha||_4, Step 2, uniqueness of {v_1,v_2} and (v_3,v_4)).
**Elements of order 2.** In G°=Z x Z/2 (group K=T x {0,1}) the statement is false even if both spectra are B_h-sets for all h: Lambda_1=Gamma x {0}, Lambda_2=Gamma x {1} with a lacunary Gamma, omega=(0,1), f=h(1+omega), h in L^2_Gamma; f=0 on {omega=-1}, a set of measure 1/2. So B_4 does not help there. In the proof of c_4>0 exactly two steps break (here c_4=0, alpha=omega beta): the last line of Step 6 (2u=2a gives only u=a or u=a+omega; here D(u)=2e_a and u=a+omega) and Lemma U / Proposition 2 (K is not connected, and k=omega gives |chi^(omega)|=1/2=mu(E)). Steps 1-5 and the rest of Step 6 hold in this group. (The Reduction also needs a connected group, for the choice of the translation t_n.) So the proof does not prove too much.
**Without B_4 in Z:** B_3 is enough, and then for all E (Section 5). For two B_2-sets the statement of Theorem 4 is the open "smaller goal"; I know no example against it.

## 5. What the results say about the question; a stronger statement that follows from the sheet
### 5.1 Supplement S (found during this audit; confirmed by the constructor's independent proof of Theorem 5 in the second text)
**Statement.** For every R there is F_R:(0,1]->[1,oo) with C(E,A u B) <= F_R(mu(E)) for every B_3-set A in Z (sums of THREE elements unique up to order), every B in Z with R(B)<=R and EVERY measurable E with mu(E)>0.
It contains Theorem 4 with any m_0>0 in place of "some m_0<1/2", with B_3 in place of B_4 and with R(Lambda_2)<=R in place of B_2.

*Proof.* Replace B by B\A. We show that (A,B) satisfies the energy condition E(Z,K,20/K) of item (xx) for every K>=2. Then item (xx)(b) (fifth paper, zygmund-union-popular-differences, Theorem 1.2(b), with D_0=0, empty exceptional sets, eps(K)=20/K) is the claim.
Let A' in A, B' in B be finite, n=max{#A',#B'}, L_r={b in B': b+r in A'} ("line"), nu_r=#L_r. A' is a B_3-set, hence a B_2-set.
(a) *If z is not in A', at most two a in A' satisfy z-a in A'-A'.* Let z=a+a_1-a_2=c+c_1-c_2 with all letters in A'. As z is not in A', a_2 is neither a nor a_1. From a+a_1+c_2=c+c_1+a_2 and B_3 the two multisets agree; so a_2=c_2 and {a,a_1}={c,c_1}.
(b) *Two different lines have at most one common point:* b,b' in L_r and L_s, r != s, give r-s=(b+r)-(b+s)=(b'+r)-(b'+s), so b=b'. *If b in B' is not in L_r, then at most two points b' of L_r lie on a common line with b:* put z=b+r (not in A') and a=b'+r in A'; a common line L_s gives z-a=b-b'=(b+s)-(b'+s) in A'-A'. Use (a).
(c) *Count.* Let l>=2 be real, R_l={r: l<=nu_r<2l}, t(b)=#{r in R_l: b in L_r}, S=sum_b t(b)=sum_{r in R_l} nu_r, so #R_l<=S/l. Count the quadruples (r,b',s,b): r != s in R_l, b' in L_r and L_s, b in L_s, b != b'. By (b) b is not in L_r, for given (r,b) there are at most two b', and s is determined by b,b'. So there are at most 2n#R_l <= 2nS/l quadruples. On the other hand their number is sum_{b'} sum_{r != s through b'} (nu_s-1) >= (l/2) sum_b t(b)(t(b)-1). Hence sum_b t(b)^2 <= S+4nS/l^2, and S^2 <= n sum_b t(b)^2 gives S <= n+4n^2/l^2. So sum_{r in R_l} nu_r^2 <= 2lS <= 2ln+8n^2/l.
(d) *Sum over l=2^iK<=n/K:* sum_{K<=nu_r<=n/K} nu_r^2 <= 2n*(2n/K)+16n^2/K = 20n^2/K. QED

**Checks.** (a), (c) tested by computer: 30 random B_3-sets (maximum in (a) is 2; for B_2-sets it reaches 12); 200 B_3-sets with adversarial B (unions of translates and reflections): the largest quotient of the two sides in (c) is 0.78. For the B_2-sets of item (xix), which are not B_3-sets, the energy fraction is 1 for all K<=p-1, so B_3 is really used. I also re-read the proof of the quoted theorem (Lemmas 3.1, 3.2 and Section 4.2 of the fifth paper, both steps) and found no gap; for D_0=0 only one negative frequency r_0 has to be removed there.
**Only (a) and R(A),R(B)<=R are used.** So it is enough that R(A)<=R and that for each finite A' in A and z not in A' at most Q elements a in A' satisfy z-a in A'-A' (then 20/K becomes C(R,Q)/K).
**Added after the second text (n132_B2new_audit_version.md, Theorem 5) was sent to me:** the constructor proves the same statement by another method (trace of a cube). The two proofs were found independently and confirm each other; audit in n132_B2new_audit_hostile.md.

### 5.2 The question of the sheet
Theorems 1, 3, 4 do not answer the question as asked (two arbitrary sets from Z_R, all mu(E)>0). Theorem 1 reduces the range "mu(E) slightly below 1/2" to a statement on two functions; Theorem 3 gives new classes with thresholds; Theorem 4 gives this range for (B_4,B_2). Supplement S gives all mu(E)>0 for (B_3, Z_R). Open: two B_2-sets that both contain grids, for every mu(E)<=1/2.

## 6. Credit (short search)
Lemma U is known in greater generality: a union of two sets from Z_R is a Lambda(4)-set, and K. E. Hare, *Strict-2-associatedness for thin sets*, Colloq. Math. 56 (1988), 367-381, Theorem B, shows that on a compact abelian group a Lambda(p)-set, p>2, that is subtransversal to the finite subgroups of the dual (automatic for connected groups) is strictly-2-associated with every set of positive measure; for the circle this is Mikheev's theorem. **Fix:** cite Hare at Lemma U; the self-contained proof may stay. The chi^(k)-bound and the essential norm argument are close to item (v) of the sheet. For Theorems 1, 3, 4, Proposition 2 and Supplement S I found no earlier source (search of 30 December 2026: Mikheev, Hare, Fournier, Kovrizhkin, Sartori, Saucedo-Tikhonov and work citing Nazarov 1993).

**Status: final.**
