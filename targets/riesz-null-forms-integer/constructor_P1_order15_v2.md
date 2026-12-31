Curated by Paata Ivanisvili

# Order and codimension 15: every pair (s,d) with min(s,d-s) <= 15 is positive (N037, N041, N045, N050, N056)

Constructor P1, 30 December 2026. **Version 2 of 30 December 2026 (integrator):** the audited text (`constructor_P1_order15.md`, md5 10f0d437a996449b88e790420acb85dc) with Issues 1 to 3 of the hostile audit; no statement changed. **Status: PROVED, computer-assisted;** hostile audit VALID (text with fixes, all carried out here), blind reconstruction PROVED at level 1 with another certificate (`blind_reconstruction_P15.md`). Programs: `code_P15/` (called code_P1/ in this text). Found while working on property (M*); it is NOT a proof of (M*).
[A] = `targets/riesz-null-forms-integer/constructor_A.md` (with errata), [A4] = `constructor_A4.md` there. The scheme of proof is that of `blind_reconstruction_A5.md` there (order 14). What is new is the kernel of order 15: exponents in (1/2)Z, and at the level (D/(PQ))^k exponents of R down to 1-H-k.

## 1. Statement
Notation of [A]: P=|x-y|^2, Q=|x-z|^2, R=|y-z|^2; M and mu are the largest and the smallest of the three distances; C=P+Q-R, D=C^2-4PQ, V=P d_P-Q d_Q+(P-Q)d_R; K(z)=z|z|^{-s-1};
p_s=(1/2)[(P+Q-R)(PQ)^{-H}+(P+R-Q)(PR)^{-H}+(Q+R-P)(QR)^{-H}], H=(s+1)/2 (the sum of K(x-y).K(x-z) over the three vertices). *Positive* pairs (s,d): [A], Section 1, with the conditions (A1), (A2), (A3).
> **Theorem 1.** Let s>1 be real and d>s an integer. If s<=15 or d-s<=15, then (s,d) is positive.

Before this text it was known for min(s,d-s)<=14 ([A5]) and for some further pairs. By [A], Theorem 2, all consequences for positive pairs follow:
> **Corollary 2.** Let 14<s<=15 or 14<d-s<=15 (all d). (i) If s is not an integer: the inequality (a) of the Theorem on the sheet of N041, its parts (b), (c), and N045: a finite measure mu with mu(B(x,r))<=Lambda r^s, R^s_mu bounded on L^2(mu), H^s(supp mu)<oo is 0. (ii) If s=n is an integer (n=15 or n=d-15): N050, that is, E with 0<H^n(E)<oo and R^n bounded on L^2(H^n|_E) is n-rectifiable; N037 (the energy condition for non-atomic measures).

| Item | Tag |
|---|---|
| Lemma 3 (bounds), Lemma 4 (box and dual kernels), Lemma 5 (multipliers), Lemma 6 (from m_n to (A3)) | [proved]; complete proofs in Sections 2 and 3, with [A], Section 2.2 and Lemma 2.4, and [A4], Lemmas 6 and 7 |
| Proposition 7 (the form of order 15) | [proved], exact computation and ball arithmetic: code_P1/verify15.py, about 20 s |
| Theorem 1, Corollary 2 | [proved], with [A], Theorems 2 and 3, and [A4], Theorem 8(a) and Lemmas 6, 7 |
| Section 6: orders above 15 | [numerical], not used |

## 2. The kernel
H=8. For u>v>=0 in (1/2)Z let e(u,v)=(P^{u-H}Q^{v-H}-P^{v-H}Q^{u-H})R^{1-u-v}; it is antisymmetric in P,Q and homogeneous of degree -15. Let
(2.1) L=sum_{k=0}^{2}(D/(PQ))^k sum_{(u,v)}beta_k(u,v)e(u,v), u+v<=H+k, B=VL.
The 153 rational numbers beta_k(u,v) are in code_P1/form15.json (|beta|<=1.1*10^8). They satisfy exactly
(E0) B(P,Q,R)+B(P,R,Q)+B(Q,R,P)=28 p_15; (E1) sum_u beta_k(u,0)=0, k=0,1,2; (E2) beta_k(1/2,0)=sum_u beta_k(u,1/2), k=0,1,2.
V annihilates PQ, C and D, and changes its sign if P, Q are exchanged; so B is symmetric in P,Q.

**Lemma 3 (bounds).** *Let box=d_Pd_Q+d_Qd_R+d_Rd_P, B_j=box^jB, s_j=15+2j, j>=0. Then |B_j|<=C_jM^{-s_j-1}mu^{1-s_j} and the first derivatives of B_j are at most C_jM^{-s_j-1}mu^{-s_j-1}, for all triangles.*
*Proof.* Let M=1. If mu>=1/4 use compactness.
*Case mu=|y-z|<1/4.* P,Q in [9/16,1], (P-Q)^2<=4R. T_w: finite sums of (P-Q)^aR^bg(P,Q,R), a>=0 an integer, b in (1/2)Z, g smooth near [9/16,1]^2 x [0,1/16], b+a/2>=w; these are O(R^w). e(u,v)=(P-Q)R^{1-u-v}g(P,Q). D=(P-Q)^2+R^2-2R(P+Q) lies in T_1, so (D/(PQ))^ke(u,v) lies in (P-Q)T_{1-u-v+k}, a subset of (P-Q)T_{1-H}, because u+v<=H+k. V maps (P-Q)T_b into T_b: V(P-Q)=P+Q, and V R^b=b(P-Q)R^{b-1} costs 1 in b and gains (P-Q), together with the factor (P-Q) the weight is not smaller. So B is in T_{1-H}. d_Pd_Q, d_R and the first derivatives lower the weight by at most 1, d_P+d_Q does not act on (P-Q)^a; so box=d_Pd_Q+d_R(d_P+d_Q) lowers it by at most 1. Hence B_j is in T_{1-H-j}, and R^{1-H-j}=mu^{1-s_j}.
*Case mu=|x-y|<1/4.* Q,R in [9/16,1], (Q-R)^2<=4P. T'_w: finite sums of (Q-R)^aP^bg, b in (1/2)Z, b+a/2>=w. C=(Q-R)+P is in T'_{1/2}, so D/(PQ)=C^2/(PQ)-4 is in T'_0. Modulo T'_{1-H}: P^{u-H}Q^{v-H}R^{1-u-v} is 0 for u>=1, and (PQ)^{1/2-H} for u=1/2, v=0. P^{v-H}Q^{u-H}R^{1-u-v} is 0 for v>=1; for v=1/2 it is (PQ)^{1/2-H}; for v=0 it is P^{-H}Q^{1-H}(Q/R)^{u-1}=P^{-H}Q^{1-H}+(u-1)C(PQ)^{-H}, since (Q-R)^2 has weight 1 and Q-R=C-P. By (E1) the terms P^{-H}Q^{1-H} cancel for each k. So the k-th inner sum in (2.1) is const*C(PQ)^{-H}+const*(PQ)^{1/2-H}+T_k, T_k in T'_{1-H}. V annihilates C, PQ, D, and V=P d_P-Q(d_Q+d_R)+P d_R does not lower the weight in T'. So B is in T'_{1-H}. box=d_Qd_R+d_P(d_Q+d_R) and the first derivatives lower the weight by at most 1.
*Case mu=|x-z|:* symmetry. []

**Lemma 4.** *B_j is a kernel of order s_j=15+2j with (A1), (A2), and I_{2j}B_j=pi^{2j}B for j>=1* (I_{2j}: integration over 2j additional variables, [A], 3.2).
*Proof.* (A2) is Lemma 3. In the variables (P,Q,C) box=d_Pd_Q-d_C^2, so box[C(PQ)^{-h}]=h^2C(PQ)^{-h-1}; box commutes with permutations of P,Q,R. So (E0) gives (A1) for B_j with a positive constant ([A4], Lemma 6(i)). I_2B_{j+1}=pi^2B_j: this is [A4], Lemma 6(iii). Its proof uses only that box E=delta_0 for the kernel E of I_2 and the bounds |g|+|grad g|<=C(1+|w|)^{-(s_j+1)/2}, |box g|<=C(1+|w|)^{-(s_j+3)/2} for g(w)=B_j(p+w), which follow from Lemma 3 (p+w is a triangle whose smallest side is bounded below and M^2>=c(1+|w|)). Iterate ([A4], Lemma 7). []

## 3. Multipliers
Let x_n=(n-1)/2, eta=tau/2, and let m_n(tau) be the Fourier transform in t of the coefficient of C^n in B(e^t,e^{-t},2cosh t-C).
**Lemma 5.** *For tau != 0*
(3.1) m_n(tau)=tau sum_{k,(u,v)}sum_{0<=i<=k, 2i<=n}beta_k(u,v) binom(k,i)(-4)^{k-i}/(n-2i)! * Im[Gamma(x_n-i+v-i.eta)Gamma(x_n-i+u+i.eta)]/Gamma(u+v-1),
*(i.eta: imaginary unit times eta; 1/Gamma=0 at 0,-1,...). The coefficient of C^n is O((2 theta)^{-n}e^{-|t|}) for every theta<1.*
*Proof.* On the curve V=d/dt and D/(PQ)=C^2-4, so B=sum_k(C^2-4)^k d_t l_k, l_k=sum beta_k(u,v)(e^{(u-v)t}-e^{-(u-v)t})(2cosh t-C)^{1-u-v}. For t>0, x=e^{-t}: l_k=sum beta_k(u,v)[x^{2v-1}-x^{2u-1}](1-Cx+x^2)^{1-u-v}. 2u, 2v are integers >=0; the terms x^{-1} (v=0) cancel at x=0 by (E1), so l_k is analytic in (x,C) near |x|<=1/e, |C|<=2, and d_tl_k=-x d_xl_k=O(e^{-t}). For |t|<=1, |C|<=2 theta use |2cosh t-C|>=2-2 theta. Cauchy's estimates give the last statement.
With q=u+v-1, a=u-v the coefficient of C^n in l_k is sum beta_k((q)_n/n!)(e^{at}-e^{-at})(2cosh t)^{-q-n}. For nu>|a|, int e^{at}(2cosh t)^{-nu}e^{-i.tau.t}dt=(1/2)Gamma((nu+a-i.tau)/2)Gamma((nu-a+i.tau)/2)/Gamma(nu). Insert (2cosh t)^{-zeta}, zeta large, and continue analytically to zeta=0 in {Re zeta>-1, |Im zeta|<|tau|}, where no Gamma function in the numerators has a pole; (q)_n/Gamma(q+n)=1/Gamma(q). The derivative d_t gives the factor i.tau. (This is the proof of [A], Lemma 2.3, for real exponents.) Multiplication by C^2 shifts n by 2. []

**Lemma 6 (from m_n to (A3)).** *Suppose there is delta>0 with*
(3.2) n! m_n(tau) >= delta tau eta |Gamma(x_n+i.eta)|^2 for all n>=0, tau != 0.
*Then B satisfies (A3) in every dimension d>=16; so (15,d) is positive for every d>=16.*
*Proof.* Let A_{l,l+2k}=2pi^{d/2}(l+2k)!/(k!Gamma(l+k+d/2)) (Funk-Hecke). By (A2), Lemma 5 and dominated convergence b^_l(tau)=lim_{theta->1}sum_k theta^{l+2k}A_{l,l+2k}m_{l+2k}(tau) ([A], Lemma 2.4). All terms are >=0, so b^_l=sum_kA_{l,l+2k}m_{l+2k}. As x_{l+2k}=x_l+k, (3.2) and Gauss' formula sum_k Gamma(a+k)Gamma(b+k)/(k!Gamma(c+k))=Gamma(a)Gamma(b)Gamma(c-a-b)/(Gamma(c-a)Gamma(c-b)) with a=conj(b)=x_l+i.eta, c=l+d/2, c-a-b=d/2+1 give
b^_l(tau) >= 2pi^{d/2} delta Gamma(d/2+1) tau eta |Gamma(x_l+i.eta)|^2/|Gamma(x_l+1+d/2+i.eta)|^2.
The right side is >=c(1+|tau|)^{-N} for |tau|>=1 (Stirling). For |tau|<=1 it is >=c tau^2 if l != 1, and for l=1 (x_1=0) tau eta|Gamma(i.eta)|^2=2pi eta/sinh(pi eta)>=c. b^_l is continuous, bounded and even by (A2). []

## 4. The computer-assisted step
Let w=x_n-2+i.eta and g(w)=Gamma(w+1/2)/Gamma(w). Since n=w+conj(w)+5 and all arguments in (3.1) are w+(2-i)+u, w+(2-i)+v with 2-i+u, 2-i+v>=0 in (1/2)Z, (3.1) becomes
(4.1) n! m_n(tau)=tau eta|Gamma(w)|^2 Phi, Phi(w)=eta^{-1}(Im S_A(conj w,w)+pi^{-1/2}Im[S_B(conj w,w)g(w)]+|g(w)|^2 Im S_C(conj w,w)),
S_A, S_B, S_C in Q[conj w,w] of degree 14, 13, 13, independent of n (S_A: u,v both integers; S_C: both half-integers; S_B: the others). The factor n(n-1)...(n-2i+1) in S_A, S_B, S_C vanishes for n<2i. Phi(w) is defined for all w, Im w>0.
> **Proposition 7.** (a) If |w|=r>=20, Re w>=-5/2, w=r e^{i phi}, h=cos(phi/2), then 2h r^{-13}Phi(w)>=10^{-7}max(r^{-1},1-h)^2. (b) For n=0,...,45 the function Phi(x_n-2+i.eta) is positive for 0<eta, |w|<=20, and it has a positive limit as eta->0.

*(3.2) follows:* |Gamma(x_n+i.eta)|^2=|w(w+1)|^2|Gamma(w)|^2. In (a) Phi>=(1/2)10^{-7}r^{11}>=c|w(w+1)|^2. In (b) use compactness. n>=46 is contained in (a), because then Re w>=20.5.
*Verification* (code_P1/verify15.py; rational numbers and polynomials exact, balls with 220 bits).
*Part 1 (exact).* The structure (2.1), the identity (E0) between Laurent polynomials with half-integer exponents, (E1), (E2), and the symmetry of B.
*Part 2 = (a).* eps=r^{-1/2}. sin(m phi)2h/sin phi=U_{2m-1}(h) for m in (1/2)Z (Chebyshev polynomials of the second kind, U_{-1}=0, U_{-m-2}=-U_m). g(w)=w^{1/2}(sum_{j<17}rho_jw^{-j}+E(w)) with rational rho_j; |E|<=C_E r^{-17} and |Im E|/sin phi<=C'_E r^{-17}. *Proof.* log g(w)=(1/2)log w+sum_{k=1}^{8}c_kw^{1-2k}+R(w), c_k=B_{2k}(2^{1-2k}-2)/(2k(2k-1)). The remainders of log Gamma(w) and log Gamma(w+1/2) after these terms are int_0^oo(B_18-b(x))/(18(w+x)^18)dx and int_0^oo(B_18(1/2)-b(x+1/2))/(18(w+x)^18)dx, b the periodic extension of the Bernoulli polynomial B_18(x), 0<=x<=1. B_18 and B_18(1/2) are the two extreme values of b, so both numerators have a constant sign; |w+x|>=(|w|+x)cos(arg w/2); for w>0 each remainder is at most the first omitted term. Hence |R(w)|<=C_R|w|^{-17}, C_R=2|B_18|/(18*17)*h_0^{-18}, if |arg w|<=phi_0, cos phi_0=-1/8, h_0=cos(phi_0/2). The rho_j are the coefficients of exp(sum_{k<=8}c_kz^{2k-1}) up to z^16; with the majorant exp(sum|c_k|z^{2k-1}) this gives |E(w)|<=C_E|w|^{-17} for |w|>=0.466r_0. If sin phi>=0.4, then |Im E|/sin phi<=(5/2)C_E r^{-17}. If sin phi<0.4, then cos phi>0.916, E is real on the positive axis, and the discs of radius 0.45r about the points of the segment from Re w to w lie in {|z|>=0.466r, Re z>0}; so |Im E(w)|<=r sin phi*(0.45r)^{-1}C_E(0.466r)^{-17} by Cauchy's estimate. So C'_E=(5/2)(0.466)^{-17}C_E is admissible. [] So eps^{26}2h Phi=sum_e eps^eP_e(h)+error, P_e in Q[h]+pi^{-1/2}Q[h].
P_0, P_1 are divisible by (1-h)^2 and P_2, P_3 by 1-h (checked exactly; this expresses u+v<=8+k). So the sum has weight >=4 at the corner h=1, eps=0, if eps has weight 1 and 1-h weight 2. Two charts: (1) 1-h=kappa eps^2, 0<=kappa<=1, and division by eps^4; (2) 1-h=sigma^2, eps=mu sigma, 0<=mu<=1, and division by sigma^4. In both charts one gets a polynomial in two variables on a rectangle that contains the points with r=oo. The rectangle is divided adaptively; on each piece the polynomial is expanded at the centre, and the constant term minus the sum of the absolute values of all other terms is checked to be >10^{-7}+error; error/eps^4<=10^{-8} (Stirling remainder and the terms with e>30).
*Part 3 = (b).* For fixed n, eta is the only variable. g(w)=g(w+3)w(w+1)(w+2)/((w+1/2)(w+3/2)(w+5/2)), Re(w+3)=(n+1)/2>0. With Den=|(w+1/2)(w+3/2)(w+5/2)|^2 the function eta.Phi.Den is a combination of Re g(w+3), Im g(w+3), |g(w+3)|^2 with polynomial coefficients. [0,(400-(x_n-2)^2)^{1/2}] is divided adaptively; g(w+3) is replaced by its Taylor polynomial of degree 9 with the Lagrange remainder in ball arithmetic. For n=0,2,4 Den has the factor eta^2; Phi.Den vanishes at eta=0: this is a rational identity, because sqrt(pi)g(a) is rational for half-integers a, and it is checked exactly (here (E2) enters); then Phi.Den/eta^2 is estimated on the first interval.
*Result:* all checks passed with r_0=20 (68+562 rectangles, 2625 intervals, 16 s; verify15_R20.txt) and again with r_0=28 (64+486 rectangles, 3854 intervals; verify15_R28.txt). In the normalization Phi/(|w(w+1)|^2(1+|z|^2)^{7/2}(1+eta^2(1+|z|^2)^{-1/2})^2), z=w+2, the smallest value is about 1.1*10^{-6} (n=9, eta=4.8), the typical size is 10^{-2}. []

## 5. Proof of Theorem 1
By Proposition 7 and Lemma 6 B satisfies (A3) in every dimension >=16. Let j>=1, N=30+2j. B_j has the order s_j=15+2j and satisfies (A1), (A2) (Lemma 4). N-s_j=15>1 and s_j-15=2j>=1. [A4], Theorem 8(a), in dimension N for B_j: the dual kernel is I_{2j}B_j=pi^{2j}B (Lemma 4), and
b^_l[B](tau)=|Gamma((15+l)/2+i.eta)/Gamma((15+2j+l)/2+i.eta)|^2 b^_l[B_j](tau) in dimension N.
The quotient of Gamma functions is continuous, positive and <=C_l(1+|tau|)^{-2j}. So the lower bounds (A3) for B give those for B_j: **(15+2j,30+2j)=(N-15,N) is positive for every j>=1.**
*(a) d-s<=15.* Let s>1 be real, s<d<=s+15. Take N as above with N>d, N>=s+16, and i=N-15-s>=1. Then i<=N-d and (N-15)-i=s>1. By [A], Theorem 3(ii), (s,d) is positive.
*(b) s<=15.* Let d_1>=max(d,2s+1) be an integer and s*=d_1-s>=s+1. As d_1-s*=s<=15, (s*,d_1) is positive by (a). d_1-s*=s>1 and s*-s=d_1-2s>=1; so by [A4], Theorem 8(a), (s,d_1) is positive. If d<d_1, use [A], Theorem 3(i). []

## 6. Remarks
1. *How the kernel was found (not part of the proof).* The beta with (E0), (E1), (E2) and u+v<=H+k form an affine space of dimension 195 (exact linear algebra, nullspace.py). The conditions Phi>=t*weight on a grid are a linear programme; the grid is refined at the local minima (refine.py), then the solution is centred and rounded. *Why it works now:* with u+v<=H at every level k (the class of blind_reconstruction_A5) the best margin for order 15 is negative (-2*10^{-5} for K=5); with u+v<=H+k it is positive from K=2 on.
2. [numerical] In the same kind of class the margin is still positive for s=15.25 and negative for s=16, 17, 18. So the largest order for all dimensions is probably between 15.25 and 16.
3. Null forms can be described by two functions: with alternating functions chi, psi of (P,Q,R), homogeneous of degrees -s-1 and -s, V_x(R chi) and V_x(V_y-V_z-2)psi are null forms, because R V_x+Q V_y+P V_z=0 and [V_x,V_y]=V_x+V_y (cyclically). [proved, direct computation; not used in the proof]
4. *Tests* (tests15.py, mpmath, independent of the verifier): (E0) from the kernel itself at 20 random triangles (error 2*10^{-22}); quadrature of the kernel (contour integral in C, trapezoidal rule in t) against (3.1) for (n,tau)=(0,1), (0,6), (1,0.7), (2,3), (3,1.5), (4,2), (6,4), (9,9): relative differences 3*10^{-7} to 8*10^{-4} with |t|<=13, and 2*10^{-7}, 6*10^{-11}, 1.4*10^{-5} for (6,4), (1,0.7), (2,3) with |t|<=30 (tests15b.py); |B|mu^{14} for thin triangles, mu=10^{-1},...,10^{-5}: bounded; 1500 random multipliers up to n=10^6: minimum 1.5*10^{-6}.

## 7. What an auditor should attack first
(i) Lemma 3 for k>=1 with u+v up to 10, and half-integers v=1/2, u=1/2. (ii) The error constants C_E, C'_E and the sector |arg w|<=phi_max in Part 2. (iii) The two charts cover the region; division by sigma^4 and eps^4. (iv) The exact cancellation for n=0,2,4 at eta=0. (v) (3.2) at the zeros w=0, -1 of the right side (n=5, 3). (vi) Section 5: only even N are used.

## 8. Sheets
The 26 replacements of Section 6 of the hostile audit (`audit_hostile_P15.md`) on N037, N041, N045, N046, N050, N056, N058. Not changed: N041, item (epsilon), and the line on the paper with the complete proof for min(s,d-s)<=14. N050: open range d>=60, n>=16, d-n>=16. *Novelty:* no literature search was made for this text; the statement extends [A], [A4], [A5] by one unit. *Credit:* the scheme is that of the constructor and the blind reconstructor of [A5].
