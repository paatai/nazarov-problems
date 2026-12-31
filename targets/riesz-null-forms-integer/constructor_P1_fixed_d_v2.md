Curated by Paata Ivanisvili

# Three-point forms in a fixed dimension: all integers n for d <= 64, all real s for d <= 62, long strips for the orders 16,...,28 (N037, N041, N045, N050, N056)

Constructor P1, 30 December 2026. **Status: PROVED, computer-assisted.** Hostile audit: VALID (`audit_hostile_fixed_d.md`); blind reconstruction with own programs: PROVED (`blind_reconstruction_fixed_d.md`); see `AUDIT.md`, Part 4. Continuation of [P] = `constructor_P1_order15_v2.md` (order and codimension 15 in all dimensions). It is not a proof of property (M*).
*This version (30 December 2026):* the audited text (`constructor_P1_fixed_d.md`, md5 da94ff1fd7c764ed248aecbb43e45858) with the five additions of the hostile audit, marked [Add. 1] to [Add. 5], and the remark after the proof of Theorem 2. No statement was changed. The files called `code_P1/fixed_d/` here are in `code_fixed_d/`; the search programs named in Section 6, item 2, are not stored.
[A], [A4], [A6] = `constructor_A.md`, `constructor_A4.md`, `constructor_A6.md` in `targets/riesz-null-forms-integer/`. Notation, "positive pair" and the conditions (A1), (A2), (A3)_d: [A], Section 1, and [P], Section 1.

## 1. Statement
**Table 1** (order m, dimension d_1(m)):

| m | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| d_1(m) | 300 | 180 | 124 | 104 | 90 | 82 | 77 | 73 | 70 | 68 | 66 | 65 | 65 | 64 | 64 | 64 | 64 |

> **Theorem 1.** For every column of Table 1 the pairs (m,d_1(m)) and (d_1(m)-m,d_1(m)) are positive.
> **Theorem 2.** (i) Let 1<n<d be integers and m=min(n,d-n). If m<=15 or d<=d_1(m), then (n,d) is positive. In particular (n,d) is positive for all integers 1<n<d<=64.
> (ii) (s,d) is positive for all real s and integers d with 1<s<d<=62.
> (iii) Let s>1 be real, d>s an integer, m as in Table 1, d_1=d_1(m). If [s<=m-1 and d-s<=d_1-m] or [s<=d_1-m-1 and d-s<=m], then (s,d) is positive.

Known before: d<=59 for integers, d<=57 for real s ([A6]; d<=58 on the sheet N045), min(s,d-s)<=14 ([A5]) or <=15 ([P]), and some pairs of odd order.
> **Corollary 3** ([A], Theorem 2). For the pairs of Theorem 2: *if s is not an integer*, the inequality of N041 and N045: a finite measure mu with mu(B(x,r))<=Lambda r^s, R^s_mu bounded on L^2(mu) and H^s(supp mu)<oo is 0. *If s=n is an integer*, N050: E with 0<H^n(E)<oo and R^n bounded on L^2(H^n|_E) is n-rectifiable; also N037 and the statements for regular measures.

| Item | Tag |
|---|---|
| Lemmas 3, 4 (bounds, dual kernels), Lemma 5 (multipliers in dimension d), Lemma 6 | [proved] |
| Proposition 7 (the 17 forms of Table 1) | [proved], exact rational and ball arithmetic: `code_P1/fixed_d/verify_fd.py`, half a minute to 3 minutes for each form |
| Theorems 1, 2, Corollary 3 | [proved], with [A], Theorems 2, 3, and [A4], Theorem 8(a) and Lemmas 6, 7 |
| Section 6 (limits of the method) | [numerical], not used |

## 2. The kernels
s>=2 is an integer, H=(s+1)/2, s<d, Delta=d/2+1, lambda=d/2-1, D=C^2-4PQ, e(u,v)=(P^{u-H}Q^{v-H}-P^{v-H}Q^{u-H})R^{1-u-v}, V as in [P]. We use
(2.1) L=sum_{k=0}^{K}(D/(PQ))^kL_k, L_k=sum_{(u,v)}beta_k(u,v)e(u,v), u>v>=0 in (1/2)Z, u+v<=H+k, B=VL, beta_k(u,v) rational,
(E0) B(P,Q,R)+B(P,R,Q)+B(Q,R,P)=2(s-1)p_s; (E1) sum_u beta_k(u,0)=0 for each k; (E2) beta_k(1/2,0)=sum_u beta_k(u,1/2) for each k.

**Lemma 3.** *B_j=box^jB (box=d_Pd_Q+d_Qd_R+d_Rd_P, j>=0) satisfies |B_j|<=C_jM^{-s_j-1}mu^{1-s_j}, s_j=s+2j, and its first derivatives are at most C_jM^{-s_j-1}mu^{-s_j-1}. The same bound holds for (D/(PQ))^kVL_k, k=0,...,K.*
*Proof.* This is Lemma 3 of [P]. Its proof is written for H=8 but uses only H in (1/2)Z, H>1, u, v in (1/2)Z, u+v<=H+k and (E1); each k is treated separately there. For half-integers H only the set of the exponents b of R and P changes (b in (1/2)Z is allowed there). []

**Lemma 4 (dual kernels).** *Let (E0) hold, j>=1 an integer, B^(j)=box^{j/2}B if j is even and B^(j)=pi^{-1}I_1box^{(j+1)/2}B if j is odd. Then B^(j) is a kernel of order s+j with (A1), (A2), and I_jB^(j)=pi^jB. If d=2s+j and B satisfies (A3)_d, then (d-s,d) is positive with the kernel B^(j).*
*Proof.* With Lemma 3 the proof of [A4], Lemma 6, works for all B_i=box^iB: (A1) holds with a positive constant since box p_s=((s+1)/2)^2p_{s+2}, and I_2B_{i+1}=pi^2B_i; that proof uses only the bounds of Lemma 3 and s_i>1. Now repeat the proof of [A4], Theorem 8(b): for j even I_jB^(j)=pi^jB by [A4], Lemma 7; for j odd I_jB^(j)=pi^{-1}I_{j+1}box^{(j+1)/2}B=pi^jB, and I_1 preserves (A1), (A2) ([A], Lemma 3.3). [A4], Theorem 8(a), for the kernel B^(j) of order s+j=d-s in dimension d gives
b^_l[B^(j)](tau)=|Gamma((d-s+l)/2+i.eta)/Gamma((s+l)/2+i.eta)|^2 b^_l[B](tau), eta=tau/2.
The quotient is continuous, positive and >=c_l for all tau. So (A3)_d for B gives (A3)_d for B^(j). []

## 3. The multipliers in dimension d
Let x_m=(m-1)/2, and for integers k,m>=0 let G^{(k,m)}_u=Gamma(x_m+u+i.eta)/Gamma(x_m+Delta+k-u-i.eta).
**Lemma 5.** *For l>=0 and tau!=0*
(3.1) b^_l(tau)=2pi^{d/2}tau sum_{k,(u,v)}beta_k(u,v)(-4)^k((d-1)/2)_k [Gamma(Delta+k-u-v)/Gamma(u+v-1)] sum_{0<=i<=k, 2i<=l}a_{l,k,i} Im(conj(G^{(k,l-2i)}_v)G^{(k,l-2i)}_u),
(3.2) a_{l,k,i}=[(-k)_i/i!][(lambda)_k/(2lambda)_{2k}](l+lambda+k-2i) l(l-1)...(l-2i+1)(2lambda+l)_{2k-2i}/(lambda+l-i)_{k+1}.
*Proof.* On the curve (e^t,e^{-t},2cosh t-2c), c=omega.e, we have V=d/dt and D/(PQ)=-4(1-c^2). By Lemma 3 each term (1-c^2)^kd_tl_k is integrable over R x S^{d-1} (l_k is L_k on the curve). Let P_l^{(d)} be the Legendre polynomials in dimension d, P_l^{(d)}(1)=1. Then
int_{S^{d-1}}f(c)(1-c^2)^kd sigma=pi^{-k}((d-1)/2)_k int_{S^{d+2k-1}}f(c)d sigma, and P_l^{(d)}=sum_i a_{l,k,i}P_{l-2i}^{(d+2k)};
the second formula is Gegenbauer's connection formula (DLMF 18.18.16 with mu=lambda and lambda+k for the new parameter), written for the normalization P(1)=1. So it is enough to show, for N=d+2k, Delta_N=N/2+1=Delta+k, u+v<Delta_N, and a sum L_k with (E1), that the multiplier of VL_k in dimension N is
(3.3) 2pi^{N/2}tau sum beta_k(u,v)[Gamma(Delta_N-u-v)/Gamma(u+v-1)]Im(conj(G_v)G_u), G_u=Gamma(x_m+u+i.eta)/Gamma(x_m+Delta_N-u-i.eta).
(u+v<=H+k<Delta+k because s<d.) By [P], Lemma 5 (case K=0), the Fourier transform of the coefficient of C^n in d_tl_k(t,C) is m_n(tau)=(tau/n!)sum beta_k(u,v)Im[Gamma(x_n+v-i.eta)Gamma(x_n+u+i.eta)]/Gamma(u+v-1). By Funk-Hecke, for 0<theta<1
(3.4) int int d_tl_k(t,2theta c)P_m^{(N)}(c)e^{-i.tau.t}d sigma dt=sum_{j>=0}theta^{m+2j}A_jm_{m+2j}(tau), A_j=2pi^{N/2}(m+2j)!/(j!Gamma(m+j+N/2)).
Let theta->1. *Left side:* for |t|>=1, d_tl_k(t,C)=O(e^{-|t|}) uniformly in |C|<=2; for |t|<=1 it is at most const(1+rho^{2(1-max(u+v))}), rho^2=2cosh t-2theta c>=min(2,2cosh t-2c) [Add. 3] (class T_w of Lemma 3; (P-Q)^2<=(P^{1/2}+Q^{1/2})^2R holds also for R=2cosh t-2theta c, since this R is >=(P^{1/2}-Q^{1/2})^2), and this is integrable because 2(u+v-1)<N. So the left side tends to the multiplier. *Right side:* x_{m+2j}=x_m+j, and by Gauss' formula
sum_jGamma(x_m+v-i.eta+j)Gamma(x_m+u+i.eta+j)/(j!Gamma(m+N/2+j))=Gamma(Delta_N-u-v)Gamma(x_m+v-i.eta)Gamma(x_m+u+i.eta)/[Gamma(x_m+Delta_N-v+i.eta)Gamma(x_m+Delta_N-u-i.eta)]=Gamma(Delta_N-u-v)conj(G_v)G_u;
the series converges absolutely since Delta_N-u-v>0. Abel's theorem gives (3.3). []

**The function Phi.** Let z=x_l+i.eta, w=z-K, y=conj(z)+Delta+K, g(t)=Gamma(t+1/2)/Gamma(t), gamma=g(w)g(y-1/2). As x_{l-2i}=x_l-i, all arguments in (3.1) are w+(K-i+u) and y-(K-k+i+u), and K-i+u, K-k+i+u>=0. So for integers u: G_u=(Gamma(w)/Gamma(y))p_u(z)q_u(conj z), p_u(z)=prod_{t<K-i+u}(w+t), q_u(conj z)=prod_{t<K-k+i+u}(conj z+Delta+k-i-u+t); for half-integers u: G_u=(Gamma(w)/Gamma(y))gamma p_uq_u, p_u=prod_{t<K-i+u-1/2}(w+1/2+t), q_u=prod_{t<K-k+i+u-1/2}(conj z+Delta+k-i-u+t). Hence
(3.5) b^_l(tau)=2pi^{d/2}pi^{[d odd]/2}tau eta|Gamma(w)/Gamma(y)|^2Phi_l(eta), Phi_l(eta)=eta^{-1}(Im S_A+kappa Im(S_B gamma)+|gamma|^2 Im S_C),
kappa=1 for even d, 1/pi for odd d. S_A, S_B, S_C (terms with u,v both integers; with exactly one of them an integer; both half-integers) are polynomials in z and conj(z), whose coefficients are rational functions of l with rational coefficients; the only denominators are (lambda+l-i)_{k+1}>0. (Gamma(Delta+k-u-v)/Gamma(u+v-1) is rational for even d; for odd d it is pi^{1/2} times a rational number if u+v is an integer, and pi^{-1/2} times a rational number otherwise.)

**Lemma 6.** *Suppose that for every l>=0: Phi_l(eta)>0 for eta>0, lim_{eta->0}Phi_l(eta) exists and is positive, and eta^{N}Phi_l(eta)>=c>0 for eta>=1, with some N, c depending on l. Then B satisfies (A3)_d, and with (E0) and Lemma 3 (s,d) is positive.*
*Proof.* b^_l is continuous, bounded and even by (A2). By Stirling's formula |Gamma(w)/Gamma(y)|^2 is at least a negative power of eta for eta>=1; this gives the bound for |tau|>=1. For 0<|tau|<=1, |Gamma(y)|^{-2}>=c and |Gamma(w)|^2>=c, so b^_l>=c tau^2. If l=1, then w=-K+i.eta and |Gamma(w)|^2>=c eta^{-2}, so b^_1>=c>0 also near tau=0. [Add. 5] (For every odd l<=2K+1 the function Gamma(w) has a pole at eta=0 and b^_l has a positive limit; this is more than needed.) []

## 4. The forms
> **Proposition 7.** *For every column (m,d_1(m)) of Table 1 the file `f{m}_{d_1}.json` contains rational numbers beta_k(u,v) (239 to 520 of them) with (E0), (E1), (E2) for s=m, u+v<=H+k, k<=K, for which the hypotheses of Lemma 6 hold in dimension d=d_1(m). K=3, 4, 5 (table).*

| m | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| d_1 | 300 | 180 | 124 | 104 | 90 | 82 | 77 | 73 | 70 | 68 | 66 | 65 | 65 | 64 | 64 | 64 | 64 |
| K | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 4 | 3 | 4 | 4 | 5 |
| numbers beta | 239 | 247 | 260 | 268 | 275 | 290 | 297 | 308 | 317 | 329 | 338 | 351 | 417 | 370 | 441 | 456 | 520 |
| R_1 | 1100 | 700 | 480 | 420 | 400 | 400 | 400 | 400 | 400 | 400 | 400 | 400 | 400 | 400 | 400 | 400 | 400 |
| rectangles (Part 3) | 423 | 602 | 592 | 590 | 534 | 541 | 471 | 455 | 444 | 568 | 443 | 462 | 569 | 505 | 545 | 578 | 605 |
| intervals (Part 2) | 213638 | 132932 | 89630 | 75749 | 72334 | 75407 | 77985 | 80531 | 82257 | 84620 | 86883 | 87945 | 100272 | 90431 | 101374 | 101729 | 107455 |

*Verification* (`verify_fd.py file R_1 processes J`, J=38, 44, 50 for K=3, 4, 5; all runs: `run_all.sh`, all outputs: `run_all_output.txt`; rational numbers and polynomials exact, balls with 260 bits). [Add. 1] The exact checks are `assert` statements; so do not start python with the option -O.
**Part 1 (exact).** The structure (2.1), the identity (E0) between Laurent polynomials with half-integer exponents, the symmetry of B, (E1) and (E2).
**Part 2 (|z|<=R_1).** l=0,1,...,2R_1+2, each l separately; eta is the only variable. Because of g(w)=g(w+K+1)prod_{t<=K}(w+t)/(w+t+1/2) and Re(w+K+1)=(l+1)/2>0, the function Phi_l(eta)Den(eta), Den=prod_{t<=K}|w+t+1/2|^2, is
a_0(eta)+kappa(x_1(eta)Re E+x_0(eta)eta^{-1}Im E)+|E|^2c_0(eta), E(eta)=g(w+K+1)g(y-1/2),
with polynomials a_0, x_0, x_1, c_0 in eta^2 with rational coefficients. The interval [0,(R_1^2-x_l^2)^{1/2}] is divided adaptively. On each piece E is replaced by its Taylor polynomial of degree 11 at the centre with Lagrange's remainder (balls for the logarithm of the Gamma function on the whole piece), and the constant term minus the sum of the absolute values of all other terms is checked to be positive. For l=0,2,...,2K, Den has the factor eta^2. Then Phi_l Den vanishes at eta=0; this is an identity between rational numbers, since E(0)/kappa is rational for even l, and it is checked exactly (here (E2) enters). On the first interval Phi_lDen/eta^2 is estimated. So the limit at eta=0 is positive for all l.
**Part 3 (|z|>=R_1, Re z>=-1/2, l=2Re z+1 a real variable).** Let z=r e^{i phi}, c=cos phi, eps=1/r. sin(m phi)/sin(phi)=U_{m-1}(c), cos(m phi)=T_m(c). Multiply Phi by prod_{|j|<=K}(lambda+l+j)>0; then the coefficients of S_A, S_B, S_C are polynomials in l=z+conj(z)+1. By Stirling's formula, with rational numbers alpha_j, alpha'_j,
(4.1) g(w)=z^{1/2}(sum_{j<J}alpha_jz^{-j}+E_1(z)), g(y-1/2)=conj(z)^{1/2}(sum_{j<J}alpha'_jconj(z)^{-j}+E_2(conj z)), |E_i|<=C_ir^{-J}, |Im E_i|/sin(phi)<=C'_ir^{-J}.
*Proof of (4.1).* Let c=c_1=-K or c=c_2=Delta+K-1/2, w'=z+c, |z|>=r_0=0.466R_1, Re z>=-1/2; the program checks |c|<r_0/2. Put c_k=B_{2k}(2^{1-2k}-2)/(2k(2k-1)), J_e=2S-1>=J. Then log g(w')=(1/2)log w'+sum_{k<S}c_kw'^{1-2k}+R(w'). The remainders of log Gamma(w'+a), a=0, 1/2, are int_0^oo(B_{2S}(a)-b(x+a))/(2S(w'+x)^{2S})dx, b the periodic extension of the Bernoulli polynomial B_{2S}(x), 0<=x<=1. B_{2S}(0) and B_{2S}(1/2) are the two extreme values of b, so the numerators have a constant sign; |w'+x|>=(|w'|+x)cos(arg(w')/2); for w'>0 each remainder is at most the first omitted term. [Add. 4] (For w'>0 the remainder has the sign of the first omitted term and the next remainder has the opposite sign, so it is at most the first omitted term, for a=0 and for a=1/2.) So |R(w')|<=C_R|w'|^{-J_e}, C_R=2|B_{2S}|/(2S(2S-1))*h_0^{-S}, h_0=(1/2)(1-(K+1/2)/|w'|)<=cos^2(arg(w')/2), since Re w'>=-K-1/2. (The program uses the slightly larger constant (2+2^{1-2S})|B_{2S}|/(2S(2S-1))*h_0^{-S}.) Let rho_j be the coefficients of exp(sum_{k<S}c_kX^{2k-1}); with the majorant exp(sum|c_k|X^{2k-1}) one gets g(w')=w'^{1/2}(sum_{j<J_e}rho_jw'^{-j}+E'), |E'|<=C'|w'|^{-J_e}. Expand w'^{1/2-j}=z^{1/2-j}(1+c/z)^{1/2-j} with the majorant (1-|c|/|z|)^{-1/2-j}. This gives the rational alpha_j and the bound C_i|z|^{-J}, first for all these z. If sin(phi)>=0.4, then |Im E_i|/sin(phi)<=(5/2)C_ir^{-J}. If sin(phi)<0.4, then cos(phi)>0.916 (Re z>=-1/2), E_i is real on the positive axis, and the discs of radius 0.45r about the points of the segment from Re z to z lie in {|zeta|>=0.466r, Re zeta>0}; by Cauchy's estimate |Im E_i|<=r sin(phi)(0.45r)^{-1}C_i(0.466r)^{-J}. So C'_i=(5/2)0.466^{-J}C_i. (For E_2 replace z by conj(z).) So
(4.2) eps^{deg}Phi prod_{|j|<=K}(lambda+l+j)=sum_eeps^eP_e(c)+error, P_e in Q[c]+kappa Q[c],
with an explicit bound of the error. For all 17 forms P_0=0 identically (exact cancellation of the leading terms); divide by eps. In the remaining sum every monomial c^i eps^e has i+e>=W, W=2K+1 (exact; the corner c=0, eps=0 is the direction eta->oo with bounded l). Since Re z>=-1/2, c>=-eps/2. Two charts cover the region: (1) c=kappa' eps, -1/2<=kappa'<=30, division by eps^W; (2) eps=mu c, 0<=mu<=1/30, 0<=c<=1, division by c^W. In both one gets a polynomial in two variables on a rectangle that contains the points with eps=0. The rectangle is divided adaptively, and on each piece the constant term of the expansion at the centre minus the sum of the absolute values of the other terms minus the error is checked to be positive. So Phi>=const r^{-N} for |z|>=R_1. This contains the behaviour for eta->oo that Lemma 6 needs. []


## 5. Proof of the theorems
*Theorem 1.* By Proposition 7 and Lemmas 3, 6 the pair (m,d_1), d_1=d_1(m), is positive with the kernel B of the form f{m}_{d_1}.json. Table 1 has 2m<=d_1. If 2m<d_1, Lemma 4 with s=m, j=d_1-2m>=1 gives (d_1-m,d_1); if 2m=d_1 there is nothing to prove. []

*Theorem 2 (i).* If m<=15 use [P], Theorem 1. Let 16<=m=min(n,d-n) and d<=d_1(m) (the table ends at m=32; for d<=64 one has m<=32, and d_1(m)>=64 for all m in the table). By [A], Lemma 3.1 (restriction), the SAME kernel B satisfies (A3)_d for all integers m<d<=d_1(m). So (m,d) is positive with B. If n=m we are done. If n=d-m>m, apply Lemma 4 to B in dimension d with s=m, j=d-2m>=1: (d-m,d) is positive.
*(iii)* Let j=m-s>=1. If s<=m-1 and d-s<=d_1-m, then j<=d_1-d, so d<d_1, and m-j=s satisfies 1<s<d. By [A], Theorem 3(ii), (s,d) is positive. If s<=d_1-m-1 and d-s<=m, use the positive pair (d_1-m,d_1) and j=d_1-m-s>=1; again j<=d_1-d.
*(ii)* If s is an integer use (i). Let s be not an integer, d<=62. If s<=15 or d-s<=15 use [P]. Otherwise 15<s<d-15<=47. Let m'=[s]+2, an integer in [17,48], j=m'-s in (1,2). Then j<=2<=64-d, and (m',64) is positive by (i), since min(m',64-m')<=32. By [A], Theorem 3(ii), (s,d) is positive. [Add. 2] (j=[s]+1-s<1 is not allowed in [A], Theorem 3(ii); therefore one starts from [s]+2, and d<=62 is needed.) []

*Remark (integrator, 30 December 2026).* For s not an integer let M be the least integer >=min(s,d-s), 16<=M<=28. Then (s,d) is positive if d<=d_1(M)-2. For s>d-s this is (iii), second case, with m=M: d-s<=M and s<d-M+1<=d_1-M-1. For s<d-s and d>=63 the pair (d-s,d) is positive by the case just treated, and d-2s>=1, because otherwise d<2M+1<=57; so [A4], Theorem 8(a), for this kernel of order d-s gives (s,d). For d<=62 use (ii).

## 6. Tests; limits of the method
1. *Tests* (`test_fd.py`, `test_fd2.py`, `test_fd3.py` do not use the verifier): (a) quadrature of the kernels (D/(PQ))^ke(u,v), k=0,1,2, 52 random choices of (d,k,u,v,l,tau), 9<=d<=23, against (3.1): relative differences <=1.6*10^{-12}; (b) (3.2) as an identity of rational polynomials: exact in 1107 cases (d,k,l); (c) (E0) from the kernels themselves at random triangles: relative error <=10^{-35} for every form; (d) 250 random multipliers for every form directly from the Gamma functions (700 bits), |z| up to 3*10^4: all positive; (e) `test_fd4.py`: the expansion (4.2) at 40 random points with |z|>=R_1 against the direct evaluation of Phi: the differences are smaller than the error bound by a factor of at least 10^{11}; (f) `test_fd5.py`: the functions of Part 2 against the direct evaluation: relative differences <=10^{-60}. ((e), (f) for the forms (16,300), (23,73), (30,64), (32,64).)
2. *How the forms were found (not part of the proof).* (E0), (E1), (E2) and u+v<=H+k define an affine space (exact linear algebra); positivity on a grid is a linear programme; the grid is refined at the local minima, the solution is centred and rounded (`nullspace.py`, `fd_dense.py`, `refine_fd6.py`).
3. [numerical] *Near s=d/2 the class ends at d=64.* Normalized margins of the linear programmes: d=64, s=32: -5*10^{-6} for K=2, 6*10^{-5} for K=3, 2.6*10^{-4} for K=5; d=65: s=30: about 0, s=31, 32: -4*10^{-5} (K=4), and for s=32 still -3*10^{-5} for K=5, 6; (33,66): negative for K=3,...,6 (about -1.5*10^{-4}). The other entries of Table 1 are not the exact limits (for m=16,...,21 the margins at d_1(m) are about 10^{-3} or more), but for every m>=16 the margin becomes negative for large d ([P], Section 6).
4. The new point compared with [A6] is again the class u+v<=H+k (growth of the coefficient of (D/(PQ))^k near R=0 that is compensated by the factor D^k), together with exponents in (1/2)Z, which also gives forms of even order.

## 7. What an auditor should attack first
(i) Lemma 3 for half-integers H and for each k separately (used for the integrability in Lemma 5). (ii) (3.1), (3.2) and the reduction to dimension d+2k. (iii) The factorization (3.5), in particular the rational factors for odd d. (iv) Part 3: the constants in (4.1), the two charts, the exact cancellation P_0=0 and the weight W. (v) l=0,2,...,2K at eta=0. (vi) Lemma 4 for even orders s (half-integers H) and for odd j. (vii) Theorem 2(i): the kernel for (m,d), d<d_1, is the same B, so Lemma 4 applies in dimension d.

## 8. Sheets
N050, N037: "d<=59" becomes "d<=64"; "min(n,d-n)<=14" becomes "<=15" ([P]); the open range is d>=65, n>=16, d-n>=16 minus the strips of Theorem 2(i); the first open pairs are (n,65) with n=29,...,36. N041, N045 (and N056, N058 where the same range is quoted): "d<=57" (or "d<=58") becomes "d<=62", open: s>15, d-s>15, d>=63 minus the rectangles of Theorem 2(iii). No literature search was made for this text (the hostile auditor made one query and found nothing on N050 or N045 in these ranges outside this project). *Credit:* the framework (null forms, change of dimension, duality) is that of [A], [A4], [A6]; this text adds the larger class of kernels, the multiplier formula in dimension d for it, and the verified forms.
