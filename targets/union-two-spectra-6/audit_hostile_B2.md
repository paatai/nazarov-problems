Curated by Paata Ivanisvili

# N132, second text of constructor B (Theorem 5 and Proposition 6): hostile audit
Audited file: n132_B2new_audit_version.md, md5 f35d3f4a3950c35ae73df538a106e7ac (verified). Started 02:48 AM PT, finished 03:00 AM PT, December 30, 2026. Status: FINAL.
No blind reconstruction and no other audit of this text was read. Computer checks: folder n132_B2new_audit_code.

## 0. Verdicts
| claim | verdict |
|---|---|
| Proposition 6 (few frequencies), (a) and (b) | VALID. No gap; own proof of the decisive step with a better error term (3.1) |
| Theorem 5, J=2 (one B_3-set, one set from Z_R, all E with mu(E)>0) | VALID. Three proofs: the text; 3.2 (direct, explicit, without (K2)); 3.4 (through item (xx)(b) of the sheet) |
| Theorem 5, J>2 (at most one set that is not a B_3-set) | VALID (proof of the text, with (K1), (K2)) |
| (K1), (K2) as quoted | correct and quoted correctly; proofs re-read (1.1); citation to be completed (issue 1) |
| Remarks (1)-(3) | correct |

## 1. Steps checked
### 1.1 The quoted facts (paper/zygmund-union-transfer, main.tex md5 7677f061cb5e843ad86e1790b678326b)
| fact | source | what I checked | result |
|---|---|---|---|
| (K1) | Lemma 2.1 | Statement identical. Proof read line by line. Step 1 (sets of measure near 1): random translations, Gram matrix -> identity, hypothesis used for m=1/2, no condition on R. Step 2: integer d(m), t_n by continuity and the mean value mu(E_n)^2 (connected circle), dimension d_0+1 at level c in (a,b), gain delta, b'=b+delta/2<1. | correct, quoted correctly |
| (K2) | Proposition 5.1 | Statement identical; eta_0=cm/128, c=c_{Z_{J^2}}(m/2), so eta_0 depends on J, m only (this independence of L and R is what Theorem 5 needs). Proof: h=1+sum_{S}; phi=psi(h)+c/64 >= 0; int phi rho <= 3c/32+eta_0; mu(E'')>=m/2 because 4eta_0/t=m/2; components of the S'-graph have <= J points (two of J+1 points lie in one Lambda^(j), path of <= J steps, such points were removed); removed points q_0=2JR(L'+1)^J, mass <= q_0/N; lower bound c/4-3q_0/N. 32-12-1=19, and 3q_0/N <= c/32 for N>=96q_0/c: contradiction. deg psi depends on c and M_1=1+2L only, so N_0=N_0(J,R,m,L). | correct, quoted correctly |

The hypothesis of (K2) is "Lambda is a union of J finite sets from Z_R": satisfied in Theorem 5, because a B_3-set is a B_2-set, hence in Z_1. (K2) needs no disjointness.

### 1.2 Proposition 6
| step | what I checked | result |
|---|---|---|
| (2.1) | N rho is a projection: rho^2=rho/N; for A,B in Lambda only partial sums are used. | correct |
| (a) Bonferroni | a in T_k and T_l, k != l: a-k, a-l in B with fixed difference l-k != 0, so #(T_k cap T_l)<=R. For I=ceil(2/tau) elements: 1 >= I tau - (I(I-1)/2)(R/N) >= 2-1/2, false. Hypothesis N >= R I^2 is used only here. | correct |
| gamma, (2.2) | sum_a |rho(a,b)|^2/rho_b <= 1/N; rho_b=0 forces rho(a,b)=0. | correct |
| matrix h | h=sum_k z_k z_k*, z_k(b)=gamma_{b+k,b}; <h beta,beta>=sum_{k not in S}|w(k)|^2=eps; h(b,b)<=1/N; h_0>=-1/N; lambda_max >= (eps-|beta|^2/N)/|beta|^2 >= eps-1/N, because |beta|<=1 and eps>1/N. | correct |
| (2.3) | k(b,b') is unique (A in Z_1); (b,b') -> (a,a') is at most R to 1. | correct |
| (2.4) | negative eigenvalues: lambda^3 >= -lambda^2/N; sum lambda^2 <= R. | correct |
| 3-cycles | (a_12-a_21)+(a_23-a_32)+(a_31-a_13)=0. Equality of multisets gives a bijection {12,23,31}->{21,32,13} that avoids 12->21, 23->32, 31->13; there are exactly two such bijections = Case 1, Case 2 (if elements coincide, at least one of them holds). Brute force: 60 pairs with a B_3-set A, 63030 cycles, no third type; for the B_2-sets of item (xix) lifted to Z 7854 of 14874 cycles are of other types. | correct |
| Case 1 | k_12=k_13=k_23=k not in S_tau; term = product of |gamma_{a_i b_i}|^2 <= rho rho rho; third factor sums to s_k<tau; pairs a_1 != a_2 lie in <=R sets T_k. Sum <= R tau. | correct |
| Case 2 | p,q,r different; b_1=s-r, b_2=s-p, b_3=s-q; the six factors regroup exactly as Z_s(p,r)Z_s(p,q)Z_s(q,r) (checked index by index); (s;p,q,r) determines the cycle. ||Z_s||^2<=1/N, sum_s||Z_s||^2<=R (fixed difference a'-a of two elements of B), |tr Z^3|<=||Z||^3. Sum <= R N^{-1/2}. | correct |
| end | (eps-1/N)^3 <= R tau + R N^{-1/2} + R/N <= R(tau+2N^{-1/2}). | correct |

**The case tau of the order N^{-1/2}.** (b) holds for every tau in (0,1]; the relation between tau and N is never used in its proof. (a) needs N>=R ceil(2/tau)^2, that is tau >= about 2(R/N)^{1/2}; for smaller tau nothing is claimed about #S_tau. For tau << N^{-1/2} the bound (b) does not improve, because of the reflection term R N^{-1/2}. In Theorem 5 tau is fixed first and N->oo, so this range never occurs.
**Computer.** More than 450 families (matched pairs, translates, reflections, mixtures; tau from 1 down to 0.3N^{-1/2}): (b) holds always, and all intermediate inequalities hold whenever eps>1/N; largest quotient (left side)/(bound) in (b) is 0.21; Case 1 and Case 2 both occur in the mixtures (for 366 parameter values).

### 1.3 From Proposition 6 to Theorem 5
| step | what I checked | result |
|---|---|---|
| family, disjointness | Subsets of B_3-sets are B_3-sets, of Z_R-sets Z_R-sets; so the family is hereditary, and Lambda^(j) may be replaced by Lambda^(j) minus the earlier sets. If #Lambda<N there is no orthonormal family and nothing to prove. | correct |
| density | rho-density = sum_j g_jj + sum_{i<j}(g_ij + conj g_ij): all ordered pairs (i,j) are present once. | correct |
| **diagonal parts** g_jj = (1/N) sum_l |P_j gamma_l|^2 | Constant term p_j = mass of Lambda^(j), sum_j p_j = 1; it belongs to r=0 and is not needed. For r != 0 at most R terms rho(lambda,lambda'), so norm of the rest <= (R/N)^{1/2} for each j, also for j=J (only R(Lambda^(J))<=R is used). They need no exceptional frequencies. J of them: J(R/N)^{1/2}. | correct |
| cross terms, i<j | i<=J-1, so A=Lambda^(i) is a B_3-set for every pair; B=Lambda^(j) in Z_R (also when both are B_3-sets). The coefficient of conj g_ij at r is conj of ghat_ij(-r); so one needs r and -r outside S^{ij}: that is why S contains -S^{ij}. 0 is not in S^{ij} (disjoint sets, s_0=0). | correct |
| #S | <= 2*(J(J-1)/2)*ceil(2/tau) <= J^2 ceil(2/tau) = L if N>=R ceil(2/tau)^2. | correct |
| triangle inequality | J(R/N)^{1/2} + J(J-1)[...]^{1/2}, each bracket from Proposition 6(b) for the same tau. | correct |
| order of constants | (J,m) -> eta_0 -> tau (depends on J,R,m) -> L -> N_0(J,R,m,L) -> N. No circle, because eta_0 does not depend on L (or R). With 2N^{-1/2}<=tau: [(R(tau+2N^{-1/2}))^{1/3}+1/N]^{1/2} <= (2R tau)^{1/6}+N^{-1/2}. | correct |
| contradiction | (K2) for this S, #S<=L, gives >= eta_0^2; the estimate gives < eta_0^2. So int_E density > eta_0 for one N=N(J,R,m) and all finite members; this is the hypothesis of (K1) with eps'=eta_0. (K1) covers infinite Lambda and m=1. | correct |

**J>2.** Nothing changes: the pairs (i,j) are treated one by one, each with one B_3-set on the A-side; the case "two sets from Z_R that are not B_3-sets" does not occur. The proof would fail exactly if two of the J sets were arbitrary.

## 2. Issues (none fatal)
| no. | place | kind | issue and complete fix |
|---|---|---|---|
| 1 | "Known facts" | to be fixed (citation) | Title and numbers: "Zygmund's inequality for unions of spectra: uniform families and a transfer principle", (K1)=Lemma 2.1, (K2)=Proposition 5.1. On the sheet the paper audits of this paper are still called pending. For Z_R-unions (K1) is also Lemma 2.2 with Lemma 2.1(b) of the fourth paper (final), and by 3.2 (K2) is not needed for J=2. |
| 2 | Prop. 6(b), "largest eigenvalue >= eps-1/N" | cosmetic | Add: "since |beta|<=1 and eps-1/N>0, <h_0 beta,beta>/|beta|^2 >= eps-1/N". |
| 3 | Prop. 6(a) | cosmetic | "If S_tau had at least I elements, take I of them". |
| 4 | 3-cycles | cosmetic | Say why there are only two cases: the equality of multisets gives a bijection without the three excluded pairs; there are two such bijections. If both hold, count the term in Case 1. |
| 5 | Case 2 | improvement | 3.1 gives 2R/N in place of RN^{-1/2} in five lines, without Z_s. |
| 6 | Theorem 5 | improvement | Explicit constants for J=2 (3.2); weaker hypothesis (3.3). |

## 3. The decisive points, with my own derivation
Notation of the text; "line" L_k={b in B': b+k in A}; b != b' lie on at most one common line (A is a B_2-set).
### 3.1 The non-degenerate 3-cycles: a simpler and better bound than Case 2
**Lemma.** If A is a B_3-set and b_3 is not on the line L_r, then at most two points b of L_r lie on a common line with b_3.
*Proof.* Put z=b_3+r (not in A) and a=b+r in A. A common line L_k of b and b_3 gives z-a=b_3-b=(b_3+k)-(b+k)=a_1-a_2 with a_1,a_2 in A, so z=a+a_1-a_2 with a_2 != a,a_1. If also z=c+c_1-c_2 in this way, then a+a_1+c_2=c+c_1+a_2; B_3 gives a_2=c_2, {a,a_1}={c,c_1}. So a takes at most two values. QED
In a 3-cycle that is not of Case 1 the three numbers k_ij are different, and b_3 is not on L_r, r=k_12. Let C(r,b_3) be the set of the at most two points of the lemma. The sum of the moduli of all these terms is at most
 sum_r sum_{b_3} ( sum_{b in C(r,b_3)} |gamma_{b+r,b}||h_0(b,b_3)| )^2 <= 2 sum_{b,b_3} |h_0(b,b_3)|^2 sum_r |gamma_{b+r,b}|^2 <= 2*(1/N)*R,
by (2.2), (2.3). So R N^{-1/2} in Case 2 can be replaced by 2R/N, and (b) becomes
 (b') sum_{k not in S_tau}|w(k)|^2 <= (R(tau+3/N))^{1/3}+1/N.
The functions Z_s are not needed. Tested on 300 families: largest quotient 0.004, at most two points in every C(r,b_3). This confirms Proposition 6 independently.
### 3.2 Theorem 5 for J=2 directly from Proposition 6, without (K2), with explicit constants
Let A,B be finite and disjoint, R(A)<=R_A, R(B)<=R_B, mu(E)>=m, eps=int_E density.
**(A) For ALL such pairs and every k:** s_k <= (pi/(2m^2))(eps^{1/2}+((R_A+R_B)/N)^{1/2}).
*Proof.* S=T_k, G=(1/N)sum_l P_S gamma_l conj gamma_l=sum_{a in S, lambda}rho(a,lambda)e_{a-lambda}. Its mean is s_k; the pairs (a,a-k) give w(k)e_k; every r != 0 has at most R_A+R_B further representations (if r != k and a-r in B, then a-k, a-r are elements of B with a fixed difference). So G=s_k+w(k)e_k+Z, ||Z||^2<=(R_A+R_B)/N, and int_E|G|<=eps^{1/2} by Cauchy-Schwarz. As |s+we_k|>=s|sin(2 pi kx+arg w)| and k != 0, int_E|s+we_k| >= (2/pi)(1-cos(pi m/2))s >= (2/pi)m^2 s. QED
**(C)** density = 1+X+2Re g, ||X||<=2(R/N)^{1/2}, so m <= eps+2(R/N)^{1/2}+2||g||.
If A is a B_3-set (R_B=R), then by (A) S_tau is empty for tau>tau_0:=right side of (A), and Proposition 6(b) gives ||g||^2 <= (R(tau_0+2N^{-1/2}))^{1/3}+1/N (if tau_0<1). For eps<=10^{-9}m^{16}R^{-2} and N>=10^9(R+1)R^2m^{-16} the right side of (C) is <= 7m/8 < m, a contradiction. So the hypothesis of (K1) holds with these N and eps', and Theorem 5 for J=2 is proved again, now with explicit constants in the hypothesis of (K1). QED
*Remark (outline, not checked in detail).* With the explicit form of Nazarov's step (second paper, proof of the bound M_{J,R}(m)) this gives F_R(m) <= exp{C R^6 m^{-33} log(2R/m)} for J=2; no attempt was made to improve the exponents.

### 3.3 A weaker hypothesis is enough (remark with proof; new, needs its own check)
Replace "B_3-set" by: R(A)<=R', and (H_Q): for every z at most Q elements a of A occur in a representation z=a+a_1-a_2 with a_1,a_2 in A, a_2 not in {a,a_1}. (B_3-sets: R'=1, Q=2.) Then for B in Z_R
 (b'') sum_{k not in S_tau}|w(k)|^2 <= (R tau+(3Q+1)R'R/N)^{1/3}+1/N,
and the proof of Theorem 5 goes through, with bounds that depend on J,R,R',Q.
*Proof.* Now up to R' numbers k belong to b != b'. Let H(b,b')=sum_k |gamma_{b+k,b}gamma_{b'+k,b'}|. By Cauchy-Schwarz sum_{b != b'}H^2 <= R' sum_{a != a'}rho_a rho_a' #{(b,b'): b-b'=a-a'} <= R'R; so the sum of the squared eigenvalues is <= R'R. In tr h_0^3 the terms with three equal k give <= R tau as before. In every other term one of the three numbers k differs from the two others; say r=k_12 (factor 3). For b in {b_1,b_2} and the line L_k, k != r, of b and b_3: z=b_3+r=(b+r)+(b_3+k)-(b+k), and b+k is neither b+r (k != r) nor b_3+k (b != b_3). So by (H_Q) at most Q points b of L_r occur for given r,b_3, and as in 3.1 these terms give <= 3Q(1/N)R'R. QED (Tested on 500 families with 23 different pairs (R',Q).)
### 3.4 Another independent proof
In the first report (n132_6B_audit_hostile.md, Supplement S), written before this text was known to me, the case J=2 is derived from item (xx)(b) of the sheet: a B_3-set A satisfies sum_{K<=nu_r<=n/K}nu_r^2 <= 20n^2/K for all finite parts, so there are no grids. Together with Lemmas 3.1, 3.2 of the fifth paper this also gives Proposition 6 in qualitative form (for every sigma>0 all but L(R,sigma) frequencies of g carry a norm <= sigma), hence Theorem 5 for all J by (K1), (K2).

## 4. Tests of the statements
| test | outcome |
|---|---|
| J=3, 300 families (two B_3-sets, one set from Z_R, clusters a, a+r_1, a-r_2) | diagonal parts <= R/N (largest quotient 0.16); density estimate holds (0.07); leaving out -S^{ij} would change the sum in 924 of 1200 cases, so the text is right to include it. |
| Elements of order 2 (T x Z/2, Gamma x {0}, Gamma x {1}) | Theorem 5 is false there, Proposition 6 is true (one popular difference omega). (K2) fails (1+omega vanishes on half of the group), and in 3.2 only the lower bound for int_E|s+w e_k| fails, because e_omega takes two values. So the proof does not prove too much. |
| B_2 instead of B_3 (Remark (3)) | Own exact example: in F_p^3 x Z^{p-1}, V_l={(s,ls,ls^2)}, U_l={(-t,lt,lt^2)} with label l, one function f_l per l with 2p equal coefficients, N=p-1: both unions are B_2-sets, all s_k<=1/(2p), but ||g||=1/2 (verified for p=5,7,11). So Proposition 6 is false for B_2-sets, and the remark is right. |
| Long progressions, cubes | A progression or a cube {sum eps_i r_i} in A u B has bounded length/dimension in terms of R (each difference lies at most once in A and R times in B), so the usual very small products do not contradict Theorem 5. |

## 5. What is still missing for two arbitrary B_2-sets (or two sets from Z_R)
By (A) in 3.2, which needs no hypothesis beyond Z_R, in every family of orthonormal functions with N->oo that is small on a set E of measure >= m no difference carries a fixed part of the mass: max_k s_k -> 0, and the same holds with the masses of B. So all |ghat(k)| -> 0, while |g|<=1/2+o(1), int g=0 and g=-1/2+o(1) on E, hence ||g||^2 >= m/4-o(1): g is large but completely diffuse. For a B_3-set Proposition 6 excludes this, since the only 3-cycles are the trivial ones. For two B_2-sets tr h_0^3 stays bounded from below, and the terms with three equal k tend to 0; so the relations a_12+a_23+a_31=a_21+a_32+a_13 with different k_ij carry a fixed part of the trace: grids. Such pairs exist (paraboloids, Section 4), in the group with |g|=1/2 outside a set of measure 1/p, and after the lift to Z still with ||g||>=1/6 (item (xix)); so no inequality for rho alone can help, and one has to use once more that g=-1/2 on E, that is, that all localized densities G_S, S in A, are small on E, together with the order (or the absence of torsion) of Z. In the known examples all popular differences have one sign, and Jensen's inequality suffices (item (xvi)(b)). What is missing is an argument for diffuse g whose popular differences lie on both sides of 0 at many scales: either a structure theorem (positive density of non-trivial 3-cycles => pieces with a quadratic structure, of which torsion-free groups allow only boundedly many at each level; for exact families at most two, fourth paper, Proposition 8.4), or an analytic argument like the change of gauge in item (xxii). Even the range mu(E)>=1/2-c (c(1)>0 in Theorem 1 of the first text) is open.

## 6. Answer to the question of the sheet; credit
(1) Theorem 5 gives the answer "yes", for all mu(E)>0, when one spectrum is a B_3-set (or satisfies 3.3) and the other has R<=R_0, and for J spectra when at most one is not a B_3-set. The question for two arbitrary spectra with (3.1) stays open for mu(E)<=1/2. (2) The reduction and the count for one spectrum are Nazarov's; (K1), (K2) are from the sixth paper of the project; the cube of the Gram matrix for B_3-sets is, as far as a short search shows (30 December 2026), new in this context. For single sets E finiteness is Mikheev's theorem (Hare for other groups).

