Curated by Paata Ivanisvili

# N132, constructor B, third file (n132_6B3): hostile audit of Sections 4 and 3
Audited file: n132_6B3_audit_version.md, md5 33014d78d5149ae507f9e0ba56c66251 (verified). Started 05:05 AM PT, finished 05:20 AM PT, December 30, 2026. Status: FINAL. Section 2 (log) was not audited; no other audit or blind report on this text was read. Programs: folder n132_6B3_audit_code.

**VERDICT: VALID.** No gap in Sections 3 and 4. One sentence of the summary (Section 0, item 3) claims more than is proved (issue 1).

## 0. Verdicts
| claim | verdict |
|---|---|
| Theorem 8 (one spectrum in Z_R that is a Lambda(q)-set, q>6; the other one arbitrary in Z_R; all E; also J spectra) | VALID |
| Proposition 12, Lemma 13 | VALID; shorter independent proof with explicit rates in 3.1; q>6 is sharp for Proposition 12 (3.2) |
| Theorem 7, Lemma 9 | VALID |
| Corollary 10, Corollary 11, Remark after it | VALID |
| Remarks (1)-(4) after Theorem 8 | correct; Remark (1) needs one more line (issue 2) |
| Section 0, item 3 | to be reworded (issue 1) |

## 1. Section 4 (Theorem 8), step by step
| step | what I checked | result |
|---|---|---|
| Lemma 13(i) | Mehler: P_t(r)=sum_j r^j||phi_j||^2, phi radial, so only even j; ||phi_0||^2=e^{-2t}, sum=e^{-t}. (With Laguerre polynomials: c_0=e^{-t}, c_n=e^{-t}(L_n(t)-L_{n-1}(t)), P_t(r)=sum r^{2n}c_n^2.) | correct |
| Lemma 13(ii) | g_1,g_2 independent; |zeta|^2 formula; X has density pi^{-1/2}e^{-x^2}, P(|X|<=u)>=0.41u; int_T^{T+1}e^{-s}s^{-1/2}ds>=(1-1/e)(T+1)^{-1/2}e^{-T}; exponent 2t-T=(2 delta t-2)/(1+delta). | correct |
| Step 1 | A_x*A_y=N rho(y,x); H>=0; diagonal blocks <=1/N; z_k*b=conj w(k); M>=-1/N; lambda_max>=eps-1/N since ||b||<=1, eps>1/N; at most R numbers k for b != b' (A in Z_R), at most R triples (b,b',k) for (a,a') (B in Z_R): ||M||_HS^2<=R^2. | correct |
| Step 2 | tr(A_12 A_21* A_23 A_32* A_31 A_13*)/N^3=rho(a_12,a_13)rho(a_23,a_21)rho(a_31,a_32); diagonal blocks are 0, so the b_i are different; sum Pi=tr h^3<=R^3. | correct |
| Step 3 | two equal k; both parts of Pi<=(1/2)rho_p(...+...): counts R (numbers l), R (sets T_k containing a pair), s_k<tau; second part R triples, R numbers k, s_k<tau. Three symmetric cases: 3R^2 tau. | correct |
| Step 4 | kappa>=0; F^(0)=p; ||F||_{q/2}<=E||U_G||_q^2<=C^2p (U_G has spectrum in A); 0<=kappa'<=r^2(rho rho)^{1/2}, sum kappa'^2<=1/N; A in Z_R gives R/N; Hoelder between 2 and q/2 needs q/2>3: the only use of q>6; F-p=e^{-t}(|U|^2-p)+(F'-F'^(0)). | correct |
| Step 5 | int(F-p)^3 = sum over ALL solutions with x_i != y_i, all terms >=0; a triangle outside T_0 gives such a solution; b_1-b_2=a_12-a_21 != 0 has <=R solutions in B, then everything is determined. | correct |
| Step 6 | corner with r<delta: <=delta R^3; all r>=delta: |rho|<=(rho rho)^{1/2}<=kappa/(e^tP_t(delta)); order delta, t, then tau, N_1. | correct |
| Theorem 8 | hereditary (subsets of Lambda(q)-sets, same C); A=Lambda^(i), i<=J-1, B=Lambda^(j), i<j; Prop. 6(a) uses only B in Z_R; diagonal parts <=R/N; eta=(eta_0/4J^2)^2; tau, L, N_0(J,R,m,L), N in this order; (K1), (K2) as in my audit of Theorem 5. | correct |

Uniformity: tau and N_1 depend on eta,R,q,C only; nothing depends on the size or position of the spectra.

## 2. Section 3 (Theorem 7, Lemma 9, Corollaries 10, 11), step by step
| step | what I checked | result |
|---|---|---|
| definition | for a B_2-set A the pair (a,a') with a-a'=b-b' is unique; the relation of a triangle is an identity. A triangle of subsets is a triangle of the sets with the same a_ij, so "at most H" is hereditary. | correct |
| Lemma 9, common summand | cyclic symmetry: the common element is a left one, w.l.o.g. a_12, equal to a_13 or a_32. Cancel it, use B_2 for the remaining two sums and a_23 != a_32 (a_31 != a_13): exactly Case 1 (Case 2). Both estimates of Proposition 6 use only: A is B_2, B in Z_R. | correct |
| Lemma 9, T_3 | |h_0|<=1/N since |gamma_{ab}|^2<=sum_a|gamma_{ab}|^2<=1/N; mean inequality; for an ordered pair (b_i,b_j) at most H third points; sum|h_0|^2<=R. Result HR/N. | correct |
| Theorem 7 | right side R(tau+2N^{-1/2})+HR/N; order of constants as in Theorem 5. | correct |
| Corollary 10 | negation of (K1) gives one m and N->oo, int_E rho->0; (K2) with #S<=2 ceil(2/tau): eta_0 <= 2(R/N)^{1/2}+2 eps^{1/2}, so eps>=eta_0^2/5; tau=(eta_0^2/6)^3/(4R): T_3>=(3/4-o(1))(eta_0^2/6)^3. T_3 is taken for this tau (with all k it is only larger). | correct |
| Corollary 11 | (a,a')=(a_12,a_21) is determined by (b_1,b_2); a relation gives b_3=b_2-a_23+a_32 after the choice of a_23 in {x,y} and a_32 in {z,w}: at most 4; so H is replaced by 4H. | correct |
| Remark (roles exchanged) | needs that both sets are B_2-sets; then the statement for conj(g) is the same. | correct |

**Computer (`check_lemma9.py`).** 400 pairs (A a B_2-set, not B_3): all 67152 cycles with a common summand are of Case 1 or 2, 8118 proper triangles; both inequalities of Lemma 9 and the factor 4 of Corollary 11 are never violated.

**Computer (`check_thm8.py`).** 160 small families (A,B in Z_R, R up to 6, not B_3; matched pairs and random subspaces), three values of tau, t=1,3: identity (4.2), (4.1), (4.3), Step 3 and (4.5) hold in all 480 cases, also the own bound (4) of Section 3.

## 3. The decisive point, with my own derivation: Steps 4-6 without Gaussian vectors, with explicit rates
The text majorizes |rho(a,a')| at the corners by a nonnegative kernel built from a Gaussian threshold. A simpler kernel does the same and gives powers of N. Put v_a=A_a/|A_a|, r(a,a')=|<v_a,v_{a'}>|, so |rho(a,a')|=(rho_a rho_{a'})^{1/2}r(a,a'), and
 kappa_2(a,a') = (rho_a rho_{a'})^{1/2} r(a,a')^2 = |rho(a,a')|^2/(rho_a rho_{a'})^{1/2} >= 0, F_2 = sum_{a,a'} kappa_2(a,a') e_{a-a'}.
(1) r^2=<v_a v_a*, v_{a'}v_{a'}*>_{HS}. With an orthonormal basis (E_j) of the N x N matrices and U_j=sum_a rho_a^{1/2}<v_a v_a*,E_j>e_a in L^2_A we get F_2=sum_j|U_j|^2, sum_j||U_j||_2^2=sum_a rho_a=:p<=1, hence ||F_2||_{q/2} <= sum_j||U_j||_q^2 <= C^2 p.
(2) ||F_2-p||_2^2 <= R sum kappa_2^2 <= R sum|rho(a,a')|^2 <= R/N, because r^4<=r^2 and A in Z_R. As 2<3<q/2, Hoelder gives
 ||F_2-p||_3 <= sigma_N := (R/N)^{(q-6)/(3(q-4))}(2C^2)^{q/(3(q-4))} -> 0.
(3) As in Step 5 (all coefficients of F_2 are >=0): sum over T minus T_0 of kappa_2(a_12,a_13)kappa_2(a_23,a_21)kappa_2(a_31,a_32) <= R int(F_2-p)^3 <= R sigma_N^3.
(4) A term of (4.2) has the modulus Pi r_1r_2r_3, and the product of the three kappa_2 is Pi r_1^2r_2^2r_3^2. Cauchy-Schwarz with (4.3):
 sum_{T minus T_0}|term| <= (sum Pi r_1^2r_2^2r_3^2)^{1/2}(sum Pi)^{1/2} <= (R sigma_N^3)^{1/2}(R^3)^{1/2} = R^2 sigma_N^{3/2}.
With (4.1) and Step 3:
 **(4.6') (eps-1/N)^3 <= R^2( 1/N + 3tau + (R/N)^{(q-6)/(2(q-4))}(2C^2)^{q/(2(q-4))} )** for all 0<tau<=1 and all N.
So Proposition 12 holds with explicit tau=eta^3/(48R^2) (say) and N_1 a power of 1/eta; Lemma 13, the parameter t and the splitting with delta are not needed. This is an independent proof of the decisive step.

### 3.2 The condition q>6 is sharp in Proposition 12 (own example)
**Claim.** For q=6 Proposition 12 is false, already for R=1: there are A,B with R(A)=R(B)=1, every sum of three elements of A with at most 36 ordered representations (so ||f||_6 <= 36^{1/6}||f||_2 for spec f in A), and orthonormal families with N->oo, max s_k->0 and ||g||^2 -> 1/4 (in Z, after the lift: ||g||^2 >= (1/32)(1-1/N)^2).
*Construction.* p>3 prime, C_+ = one number c of each pair +-c != 0, N=(p-1)/2,
 V_c={(s, cs-3s^2, cs^2-2s^3)}, U_c={(-t, ct+3t^2, ct^2+2t^3)} in F_p^3, with independent labels for the classes c; all U_c are moved by one more common generic vector, so that A=union of V_c and B=union of U_c are disjoint. (-U_c=V_{-c} is a translate of V_c: B_c is a reflection of A_c, and K is a translate of V_c+V_c for every c.)
*(i)* v-u=(x,y,xy+x^3) with x=s+t, y=c(s-t)-3(s^2+t^2): all V_c-U_c lie in ONE surface K (p^2 points). For given (x,y) and c there are 1+chi(c^2-6y-9x^2) solutions; the sum over c in C_+ is N or N-1 (2N if 6y+9x^2=0). So M(k)>=N-1 on K.
*(ii)* R=1: inside V_c, x=s-s' and y/x=c-3(s+s') determine s,s', and then z/x+x^2/2=(c^2-(y/x)^2)/6 determines c^2. For c != c' y gives (c-c'-6x)s; if c-c'=6x, then z is linear in s with the coefficient x(c+c') != 0. For U_c the same.
*(iii)* Sums of three: put x_i=s_i-c_i/6. The three coordinates fix p_1(x), p_2(x) and p_3(x)-sum(c_i^2/12)x_i (p_j power sums). With a cube root of unity, x=(u+lambda+mu, ...), p_2 fixes lambda*mu=m and p_3=const+3(lambda^3+mu^3); so lambda is a root of a nonzero polynomial of degree 6 (m != 0), or there are at most 3+3 solutions (m=0). At most 6 solutions for given (c_1,c_2,c_3), at most 36 in all.
*(iv)* gamma_c=(2p)^{-1/2}(sum_{V_c}e+sum_{U_c}e): w(k)=M(k)/(2pN)>=(N-1)/(2pN) on K, s_k=M(k)/(2pN)<=1/p.
Checked exactly for p=7,...,19 (`sharp6.py`): p=19: R=1, 36 representations, ||g||^2=0.265, max s_k=0.053. In Z use representatives and labels that are far apart and have unique sums of three (for example multiples of 4^i); every k has at most 8 lifts, and equalities in Z give equalities mod p, so R=1 and the number 36 are kept.
**Consequences.** (a) The method (few frequencies + (K2)) ends exactly at q=6; "boundedly many representations of sums of three elements" (B_3[g]) cannot replace B_3 in Proposition 6. (b) Each V_c alone is even a B_3-set (an affine image of (s,s^2,s^3)). (c) No contradiction to a possible extension of Theorem 8 to q=6: for independent labels these pairs are bounded for all E by Theorem C of the sheet (clusters V_c u U_c; at most 2 representations inside a cluster and for each pair of different classes).

### 3.3 Consequences of (4.6'): explicit constants, and one statement for Theorems 5 and 8
(a) For J=2 (K2) is not needed. In my audit of Theorem 5 (n132_B2new_audit_hostile.md, 3.2) it is shown for ALL Lambda_1, Lambda_2 in Z_R that s_k <= tau_0:=(pi/(2m^2))(eps'^{1/2}+(2R/N)^{1/2}) for every k, eps'=int_E density, and m <= eps'+2(R/N)^{1/2}+2||g||. So S_tau is empty for tau>tau_0, and (4.6') bounds ||g||. This is a contradiction if eps' <= c m^{16}R^{-4} and N >= (RC/m)^{K(q)}. Hence the hypothesis of (K1) holds with explicit powers.
(b) Let Theta(N) be the supremum of the sum of kappa_2(x_1,y_1)kappa_2(x_2,y_2)kappa_2(x_3,y_3) over all x_i != y_i in A with sum(x_i-y_i)=0. The proof gives (eps-1/N)^3 <= R^2(1/N+3tau)+R^2 Theta(N)^{1/2} for every A in Z_R. For Lambda(q)-sets, q>6: Theta<=sigma_N^3. For B_3-sets only the two cyclic solutions remain: Theta<=2N^{-3/2}. So both theorems are cases of one statement: "Theta(N)->0 uniformly". In the example of 3.2 Theta(N) does not tend to 0.

## 4. Issues (none fatal)
| no. | place | kind | fix |
|---|---|---|---|
| 1 | Section 0, item 3 | to be fixed | "a counterexample needs, in both spectra, a positive weight of proper relations" is proved only if both spectra are B_2-sets (Corollary 10 and the Remark after Corollary 11). For Z_R in general write: "... unbounded Lambda(q)-constants of both spectra for every q>6 (Remark (4)); if both are B_2-sets, also a positive weight of proper relations in both". |
| 2 | Remark (1) | to be completed | Add for the random sets: with density n^{2/q-1} the expected number of r with R+1 representations is <= C n^{1-(1-4/q)(R+1)}, so R(q) = smallest integer with (R+1)(1-4/q)>1; the Lambda(q)-bound is Bourgain's theorem for generic sets of n^{2/q} elements. |
| 3 | Steps 4-6, Lemma 13 | improvement | Replace by 3.1: shorter, no Gaussian vectors, explicit rates. |
| 4 | after Theorem 8 | to be added | State that q>6 is sharp for Proposition 12 (3.2), also for B_2-sets, and that B_3[g]-sets are not covered. |
| 5 | Step 5 | cosmetic | "all six points in A'": terms with a point outside A' are 0, because rho_a=0 gives rho(a,.)=0. |
| 6 | Theorem 7, proof | cosmetic | Say that Lambda_2 is replaced by Lambda_2 minus Lambda_1 (disjointness). |
| 7 | references | cosmetic | (K1)=Lemma 2.1, (K2)=Proposition 5.1 of the sixth paper. |

## 5. What the results say about the question of the sheet
Theorem 8 answers the question with "yes, for all mu(E)>0" when one spectrum is a Lambda(q)-set with q>6 and a bounded constant; the other one is arbitrary in Z_R. With Theorem 5 (B_3) this is the widest known condition on ONE spectrum alone; it contains random sets of size n^beta, beta<1/3, against sets of size n^{1/2}. It is not the full answer: two sets from Z_R (already two B_2-sets) with unbounded Lambda(q)-constants for all q>6 are open for mu(E)<=1/2. The example in 3.2 shows that "few frequencies" fails already for B_2-sets with bounded Lambda(6)-constant; so for q<=6 a proof must use that g=-1/2 on E, not only the arithmetic of the pair. **Elements of order 2:** on T x Z/2 Proposition 12 is true (one popular difference), (K1) and (K2) fail; so the proof does not prove too much.
**Credit.** Bourgain (Acta Math. 162, 1989) for the random sets; Nazarov for the reduction; for a single set E finiteness is Mikheev's theorem. I know no earlier version of Theorem 8 or of the kernel argument in this context (no new search was made beyond the one of the second report).

