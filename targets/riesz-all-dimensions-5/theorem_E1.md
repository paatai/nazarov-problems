Curated by Paata Ivanisvili

# Random reflectionless measures for kernels near the end points (Theorem E1 and Lemma P, final text)

30 December 2026. This is Section 1 of the audited text `constructor_E1.md` (constructor E; md5 e14ab9ae779d5750901c5206e248fa5d) with the seven small fixes of the hostile audit built in; no statement changed. Section 0 of that file (a plan) is left out. Lemma 1 is called Lemma P in the reports. **Scope.** The theorem concerns random measures and the kernels z|z|^{-s-a} with a near 0 or near 2. The s-Riesz transform is a=1; it is not covered, and the method does not reach it. The problems N041, N045, N050 are not answered by it. The Remarks at the end were not checked.

## 1. Theorem E1: kernels |z|^{-s-a}z with a near 0 or near 2 [proved below]
**Setting.** 0<s<d, Lambda>=1. N_Lambda = set of the measures nu on R^d with nu(B(x,r))<=Lambda r^s for all x, r (compact and metrizable in the weak topology). nu-y is the image of nu under z->z-y; nu^l(A)=l^{-s}nu(lA). A *stationary law* is a Borel probability P on N_Lambda with
(S1) nu^l has the law P for all l>0; (S2) E int h(nu,y)dnu(y)=E int h(nu-y,-y)dnu(y) for all Borel h>=0; (S3) E D_1(nu)=1.
Here D_r(nu,x)=r^{-s/2}int e^{-|x-y|^2/2r}dnu(y), D_r(nu)=D_r(nu,0) (r is a variance, a squared length). C depends only on s, d; D_r<=C Lambda.
K_a(z)=z|z|^{-s-a}, 0<a<2. nu in N_Lambda is *K_a-reflectionless* if for all Lipschitz phi with compact support in B(0,q), int phi dnu=0, R>=2q
0=<R_a nu,phi>:=1/2 int int_{B_R x B_R}K_a(x-y)(phi(x)-phi(y))dnu dnu+int phi(x)int_{|y|>R}(K_a(x-y)-K_a(-y))dnu(y)dnu(x) (B_R the closed ball B(0,R); absolutely convergent, independent of R).
*Credit.* Laws with (S1), (S2) are the statistically self-similar random measures of U. Zaehle; (S2) characterizes Palm distributions (Mecke). Tangent measure distributions have both properties at almost every point (Moerters-Preiss, Math. Ann. 1998).
*(S2) for signed functions.* (S2) is also used for signed Borel h with E int|h(nu,y)|dnu(y)<oo.
*(S2) is closed.* If P_j->P weakly and all P_j satisfy (S2), then P satisfies (S2). For continuous h on N_Lambda x R^d with compact support in y the maps nu->int h(nu,y)dnu(y) and nu->int h(nu-y,-y)dnu(y) are bounded and continuous, because N_Lambda is compact and (nu,y)->nu-y is continuous. So both sides of (S2) agree for such h; as they are sigma-finite measures of h, they agree for all Borel h>=0. (S1) passes to the limit, because nu->nu^l is continuous. The same holds for the triples (nu,tau,omega) in 1.2, since T_j(nu-y,x)=T_j(nu,x+y), W_j(nu-y,x)=W_j(nu,x+y).

> **Theorem E1.** Let s be not an integer. There is a_0=a_0(s,d,Lambda)>0 such that for 0<a<a_0 and for 2-a_0<a<2 there is no stationary law on N_Lambda whose measures are almost surely K_a-reflectionless.
> If s is an integer and P_j are such laws for a_j, a_j->0 or a_j->2, then every weak limit of (P_j) is the law of a random flat measure cH^s|_V, V a linear subspace, dim V=s, c>=0.

(a=1 is the s-Riesz transform. In other words: K_a is the kernel of the sigma-Riesz transform, sigma=s+a-1; so the theorem concerns s-dimensional measures and exponents sigma near s-1 and near s+1. (S3) is a normalization: a_0 depends on the quotient of the maximal and the mean density. No lower bound for the density at single points and no comparison of the masses of balls is assumed.)

**Notation.** N_r(nu,x)=r^{-s/2}int((x-y)(x-y)^T/r)e^{-|x-y|^2/2r}dnu(y)>=0, A_r=D_rI-N_r=-r grad^2_xD_r. From rd/dr D_r=-(s/2)D_r+(1/2)tr N_r:
(1.1) tr N_r=sD_r+2r d/dr D_r, tr A_r=(d-s)D_r-2r d/dr D_r.
(1.2) c_aK_a(z)=int_0^oo r^{-(s+a)/2}z e^{-|z|^2/2r}dr/r, c_a=2^{(s+a)/2}Gamma((s+a)/2).

**Lemma 1 (asymptotic positivity).** Let P be a probability on N_Lambda with (S2), h: N_Lambda->[0,1] Borel, |e|=1, r_0>0, r_k=4^kr_0. Then for K>=1
(1/K)sum_{k=1}^K E[h(nu) e.A_{r_k}(nu,0)e] >= -C Lambda ((1+log K)/K)^{1/2}.
*Proof.* We may assume r_0=1. Let Q=(Q_k)_{k in Z} be a random nested dyadic lattice, independent of nu, whose law is invariant under translations (Q_k=2^k([0,1)^d+Z^d)+sum_{i<k}2^iw_i, w_i independent and uniform in {0,1}^d). By Fubini (S2) holds for functions of (nu,Q), with (nu-y,Q-y) on the right side. Let Q_k(0) be the cube of Q_k that contains 0 and
E_kH(nu,Q)=nu(Q_k(0))^{-1}int_{Q_k(0)}H(nu-y,Q-y)dnu(y) for bounded H (for nu=0 put E_kH=H; if nu!=0 then 0 is in supp nu almost surely by (S2), and 0 is almost surely an interior point of Q_k(0); so nu(Q_k(0))>0 a.s.).
By (S2) E_k is self-adjoint in L^2, and E_jE_k=E_kE_j=E_k for j<=k. So the E_k are decreasing orthogonal projections and sum_k||E_kH-E_{k+1}H||^2<=||H||^2.
Fix k, put r=4^k, w(y)=r^{-s/2}e^{-|y|^2/2r}, and let m>=1 be an integer, g=E_{k-m}h in [0,1], f=g^{1/2}. A prime denotes the value at (nu-y,Q-y).
*(i)* E[h e.A_re]-E[g e.A_re]=E[h(e.A_re-E_{k-m}(e.A_re))]=O(Lambda 2^{-m}), since |A_r(nu,y)-A_r(nu,0)|<=C Lambda|y|r^{-1/2}.
*(ii)* f^2=ff'+(1/2)(f-f')^2+(1/2)(f^2-f'^2), and (f-f')^2<=|g-g'|. The last term gives 0 by (S2), as the kernel is even. So E[g e.A_re]>=E int ff'(1-(y.e)^2/r)w dnu(y)-(1/2)E int|g-g'|(|y|^2/r)w dnu(y).
*(iii) The first term is >=0.* Let psi=d_eG, G(x)=e^{-|x|^2/r}; int psi(x)psi(x-y)dx=c_r(1-(y.e)^2/r)e^{-|y|^2/2r}, c_r>0. Let Phi(x)=int f(nu-z,Q-z)psi(x-z)dnu(z), n(x)=int M(x-z)dnu(z), M(x)=e^{-3|x|^2/4r}; |Phi|<=C_rn. The first term is a positive multiple of E[f int psi Phi dx]=E int h_1(nu,Q,y)dnu(y), h_1=f int psi(x)M(x-y)Phi(x)n(x)^{-1}dx.
By (S2), and since Phi and n are translation covariant, this is E int int f(nu-y,Q-y)psi(x-y)M(x)Phi(x)n(x)^{-1}dx dnu(y)=E int M Phi^2n^{-1}dx>=0.
*(iv) The error.* Let G_m=E_{k+m}h. If y in Q_{k+m}(0), then G_m'=G_m and |g-g'|<=|g-G_m|+|g'-G_m'|. For fixed y the probability of y not in Q_{k+m}(0) is at most C|y|2^{-k-m}. So with (S2) the last integral in (ii) is at most C Lambda(E|g-G_m|+2^{-m}).
Together E[h e.A_{r_k}e]>=-C Lambda(2^{-m}+||E_{k-m}h-E_{k+m}h||). Since sum_k||E_{k-m}h-E_{k+m}h||^2<=2m, the sum over k<=K of these norms is at most (2mK)^{1/2}. Take m=1+[log_2K]. []

For 0<b<=1 put (far and near averages with exponential weights in log r)
W^oo_b(nu,x)=(b/2)int_1^oo r^{-b/2}D_r(nu,x)dr/r, A^oo_b(nu,x)=(b/2)int_1^oo r^{-b/2}A_r(nu,x)dr/r, W^0_b=(b/2)int_0^1r^{b/2}D_rdr/r, A^0_b=(b/2)int_0^1r^{b/2}A_rdr/r; W^oo_b(nu)=W^oo_b(nu,0), and so on.

**Lemma 2.** For P with (S2) and Borel h: N_Lambda->[0,1]: E[h e.A^oo_b(nu)e]>=-Lambda eta(b) and E[h e.A^0_b(nu)e]>=-Lambda eta(b), eta(b)=C(b log(2/b))^{1/2}.
*Proof.* Write r=q4^k, q in [1,4), k>=0 (Lemma 1 with r_0=q/4); f_k=E[h e.A_{q4^k}e], S_K=sum_{k<=K}f_k. By Lemma 1 S_K>=-C Lambda((K+1)(1+log(K+1)))^{1/2}. Summation by parts: sum_k4^{-kb/2}f_k=(1-4^{-b/2})sum_K4^{-Kb/2}S_K>=-C Lambda b sum_K4^{-Kb/2}((K+1)(1+log(K+1)))^{1/2}>=-C Lambda b^{-1/2}(log(2/b))^{1/2}. Multiply by b/2 and integrate over q. The second case is the same with r=q4^{-k} (Lemma 1 with r_0=q4^{-K-1}). []

**Lemma 3 (the density weights do no harm).** Let P satisfy (S1). For t>0: E[D_1; W^oo_b<=t]<=t and E[D_1; W^0_b<=t]<=t.
*Proof.* For real u let w(u) be the value of W^oo_b at nu^{l}, l=e^{u/2}; so w(u)=(b/2)int_0^oo e^{-bv/2}D_{e^{u+v}}(nu)dv, a continuous function. By (S1) z:=E[D_{e^u}(nu)1{w(u)<=t}] does not depend on u; so z=E[(b/2)int_0^oo e^{-bu/2}D_{e^u}1{w(u)<=t}du]. If u_0>=0 is the smallest u>=0 with w(u)<=t, the integral is at most (b/2)int_{u_0}^oo e^{-bu/2}D_{e^u}du=e^{-bu_0/2}w(u_0)<=t. The other case is symmetric. []

**1.1 Proof of Theorem E1, a_j->0.** Let P_j be stationary laws, almost surely K_{a_j}-reflectionless, a=a_j->0. Put A_j=A^oo_a(nu), W_j=W^oo_a(nu). The random elements (nu,A_j,W_j) have values in a compact set; pass to a subsequence that converges in law to (nu,A,W).
(a) A>=0 almost surely: for continuous g with values in [0,1], g(nu,A_j(nu),W_j(nu)) is a Borel function of nu, so E_j[g e.A_je]>=-Lambda eta(a_j) by Lemma 2; in the limit E[g e.Ae]>=0 for all such g.
(b) WI-A>=0 and tr A=(d-s)W: by (1.1) and integration by parts tr A_j=(d-s)W_j+O(Lambda a_j).
(c) D_1 is continuous on N_Lambda; so ED_1(nu)=1, and by Lemma 3 E[D_1;W<t]<=t for all t>0; so D_1(nu)=0, that is nu=0, almost surely on {W=0}.
(d) *The equation.* For Lipschitz phi_1, phi_2 with compact support let phi=phi_1 int phi_2dnu-phi_2 int phi_1dnu; so int phi dnu=0. By (1.2) and Fubini (absolute convergence: int_0^oo r^{-(s+a)/2}|z|e^{-|z|^2/2r}dr/r=c_a|z|^{1-s-a}, and with k_r(z)=r^{-s/2}z e^{-|z|^2/2r} we have |k_r(x-y)-k_r(-y)|<=C|x|r^{-s/2}e^{-c|y|^2/r} for |y|>2|x|) 0=c_a<R_a nu,phi>=int_0^oo r^{-a/2}Z_rdr/r, Z_r=int V_r phi dnu, V_r(x)=r^{-s/2}int(x-y)e^{-|x-y|^2/2r}dnu(y). For r<=1 |Z_r|=|(1/2)r^{-s/2}int int(x-y)e^{-|x-y|^2/2r}(phi(x)-phi(y))dnu dnu|<=C'r.
For r>=1 V_r(x)=V_r(0)+A_r(nu,0)x+O(Lambda|x|^2r^{-1/2}), so Z_r=A_r(nu,0)int x phi dnu+O(C'r^{-1/2}). (C' depends on phi_1, phi_2, Lambda, s, d.) Multiply by a/2: |A_j int x phi dnu|<=C'a_j. In the limit, almost surely and first for a countable dense family of pairs, A int int(x-y)phi_1(x)phi_2(y)dnu dnu=0. Hence A(x-y)=0 for all x,y in supp nu.
(e) *End.* On {W>0} let V=ker A. For v in V, v.(WI-A)v=W|v|^2, and WI-A>=0; so W dim V<=tr(WI-A)=sW, dim V<=s. By (d) supp nu lies in x_0+V. If s is not an integer, then dim V<s, B(x_0,R) cap (x_0+V) is covered by C(R/r)^{dim V} balls of radius r, so nu(B(x_0,R))<=C Lambda R^{dim V}r^{s-dim V}->0 (r->0) and nu=0. With (c): nu=0 almost surely, against ED_1(nu)=1.
If s is an integer, the same argument gives nu=0 or dim V=s, and then nu=f H^s|_{x_0+V}, 0<=f<=C Lambda. The limit law satisfies (S1), (S2). By (S2), if nu!=0, then almost surely 0 is in supp nu and is a Lebesgue point of f in x_0+V=V. So nu^l->f(0)H^s|_V as l->0, and by (S1) nu has the law of f(0)H^s|_V. []

**1.2 Proof of Theorem E1, a_j->2.** Now b=b_j=2-a_j->0, a_j>=3/2. Let P_j be as before.
*(a) No constant vector.* For a>1 R(phi)=1/2 int int K_a(x-y)(phi(x)-phi(y))dnu dnu converges absolutely for every Lipschitz phi with compact support, and it is <R_a nu,phi> if int phi dnu=0. So R(phi)=c(nu)int phi dnu with a vector c(nu) (nu!=0). A change of variables gives c(nu^l)=l^{a-1}c(nu). By (S1) |c(nu)| and l^{a-1}|c(nu)| have the same law for all l>0; so c(nu)=0 almost surely, and
(1.3) int int K_a(x-y).(X(x)-X(y))dnu dnu=0 for all X in C_c^2(R^d;R^d), almost surely.
*(b) Local stress.* T_j(x)=(b/2)int_0^1r^{b/2}N_r(nu,x)dr/r>=0, W_j(x)=W^0_b(nu,x); |T_j|, W_j<=C Lambda. Insert (1.2) in (1.3) (Fubini as in 1.1(d)). For r>=1 the integrand is at most C_X Lambda^2 r^{-a/2}r^{1/2}; for r<=1 use (x-y).(X(x)-X(y))=(x-y).DX(x)(x-y)+O(|x-y|^3), where the error gives at most C_X Lambda^2 r^{(3-a)/2}. Multiply by b/2:
(1.4) |int DX:T_jdnu|<=C_X Lambda^2 b_j, DX:T=sum_{i,l}d_iX_lT_il.
By (1.1) and integration by parts tr T_j(x)=sW_j(x)+O(Lambda b_j), uniformly in x.
*(c) Limit.* The triples (nu,T_jnu,W_jnu) of measures have values in a compact set. A subsequence converges in law to (nu,tau,omega), tau=T nu, omega=W nu with bounded T, W. Then almost surely:
- int DX:dtau=0 for all X in C_c^oo, tau>=0, tr tau=s omega.
- tau<=omega I: let 0<=phi<=1 be continuous with compact support, G a continuous function of the triple, 0<=G<=1. By (S2) E_j[G int phi(W_j-e.T_je)dnu]=E_j[h_j(nu)e.A^0_b(nu)e] with h_j(nu)=int phi(-y)G((nu,T_jnu,W_jnu)-y)dnu(y) in [0,C_phi Lambda] (translation covariance of T_j, W_j). By Lemma 2 this is >=-C_phi Lambda^2 eta(b_j). So E[G int phi d(omega-e.tau e)]>=0 for all G, phi, e.
- The joint law is invariant under dilations and satisfies (S2), because T_j(nu^l,x)=T_j(nu,lx)+O(Lambda b_j|log l|), and the same for W_j.
- W>0 nu-almost everywhere: split nu=nu_1+nu_2 in P_j according to W_j(x)>t or <=t. For fixed t pass to a further subsequence such that (nu,nu_1,nu_2,omega) converges in law; the law of (nu,omega) is the same. In the limit omega>=t nu_1, and E int e^{-|y|^2/2}dnu_2<=t by (S2), Lemma 3 and lower semicontinuity. So E int_{W=0}e^{-|y|^2/2}dnu<=t for every t>0.
*(d) Monotonicity.* Let chi in C^oo([0,oo)) be non-increasing, chi=1 on [0,1/2], chi=0 on [1,oo), chi'<0 on (1/2,1). For p in R^d, r>0 let q=|x-p|, n=(x-p)/q, X=chi(q/r)(x-p). Since tau<=omega I and chi'<=0,
0=int DX:dtau=int chi(q/r)s domega+int(q/r)chi'(q/r)n.dtau n>=int[s chi(q/r)+(q/r)chi'(q/r)]domega=-r^{s+1}(d/dr)[r^{-s}int chi(q/r)domega].
So Theta_p(r)=r^{-s}int chi(|x-p|/r)domega(x) is non-decreasing in r. The law of Theta_0(r) does not depend on r, and Theta_0<=C Lambda^2; so Theta_0 is almost surely constant, and equality holds above for all r: x.T(x)x=W(x)|x|^2, hence T(x)x=W(x)x, for omega-almost every x.
By (S2) for the triples, almost surely for nu-almost every y: T(x)(x-y)=W(x)(x-y) for omega-almost every x. So for omega-a.e. x this holds for all y in supp nu. If L is the span of supp nu-x, then W(x)dim L<=tr T(x)=sW(x), dim L<=s, and supp nu lies in x+L.
*(e) End.* If nu!=0, then omega!=0, so dim L<=s for some x. As in 1.1(e): if s is not an integer, nu=0 almost surely, against ED_1(nu)=1 (limit of (S3)); if s is an integer, nu=cH^s|_V. []

**Remarks** (not checked by the audit). 1. For a->2 the limit objects are "stationary generalized varifolds" with 0<=T<=WI, tr T=sW; without the invariance (S1) there are many non-flat ones (minimal surfaces if s is an integer). 2. The two proofs use only averages over many scales. For a=1 a bounded number of scales next to the scale of observation contributes a fixed proportion; there Lemma 1 gives nothing.
3. Quantitatively, for s not an integer: with the test field X_0-E[X_0|X_0+B_1] of the brief one gets a_0>=c(s,d,Lambda)<s>(1-<s>) up to logarithms, <s>=dist(s,Z) [sketch, not used].
