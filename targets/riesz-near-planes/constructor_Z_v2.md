Curated by Paata Ivanisvili

# Planes are isolated among zero fields with a density maximum, uniformly for exponents near an integer (constructor E, Theorem Z1)

30 December 2026, **version 2**: the audited text (constructor_Z_audited.md, md5 3a2176cfeb44f4b5e8951b800dce9bf7) with the three fixes of the hostile audit (audit_hostile_ZD7.md, Section 6: Z-1, Z-2, Z-3) built in by the integrator; list in Section 10. [D6] = constructor_D6_v2.md in this folder (only Lemma B1, step (1) of the proof of Theorem C and Theorem C (a) are used). int = integral, oo = infinity, int int = double integral. The proof is self-contained apart from these; no result of the texts L, K, K* is used.

## 0. Statement
d>=3, 1<s<d, K(z)=z|z|^{-s-1}. nu>=0 is *nice* (exponent s) if nu(B(x,r))<=Lambda r^s for all x, r. A *zero field* is a nice nu with
(Z) (1/2)int int_{BxB}K(x-y).(psi(x)-psi(y))dnu dnu+int_{y not in B}[int K(x-y).psi(x)dnu(x)]dnu(y)=0
for all Lipschitz psi: R^d->R^d with compact support and int psi dnu=0 (B a ball that contains a neighbourhood of supp psi; the inner integral is O(|y|^{-s-1})). This is the notion "reflectionless" of Jaye and Nazarov. Theta(z,t)=t^{-s/2}int exp(-|x-z|^2/2t)dnu(x). We say that nu *has a density maximum at (0,1)* if Theta(z,t)<=Theta(0,1) for all z in R^d, t>0, and Theta(0,1)>0. Then mu=Theta(0,1)^{-1}e^{-|x|^2/2}nu is a probability measure with mean 0 and a covariance matrix C with 0<=C<=1, tr C=s ([D6], Lemma B1). For an integer k let kappa_k(nu) be the sum of the d-k smallest eigenvalues of C; this is the minimum of int dist(x,W)^2dmu over the affine k-planes W.

> **Theorem Z1.** Let 2<=k<=d-1 be integers. There is omega=omega(k,d)>0 with the following property. If |s-k|<=omega, if nu is a zero field of exponent s with a density maximum at (0,1), and if kappa_k(nu)<=omega, then s=k and nu=cH^k|_V with a k-dimensional linear space V and c>0.

There is no condition on the pair (k,d), no lower bound for the density, and no assumption on the scales t != 1 except the maximum property.

The equation (Z) is what [D6] calls "reflectionless" and "zero field"; the statement (Z*)_{s,d} below is called "property (Z)_{s,d}" there. Let (Z*)_{s,d} be the statement: every zero field of exponent s in R^d with a density maximum at (0,1) is flat (=cH^s on an s-dimensional linear space; so for s not an integer: there is none).

> **Corollary Z2.** (a) If (Z*)_{k,d} holds for an integer k, 2<=k<=d-1, then there is eps>0 such that for 0<|s-k|<eps the only zero field of exponent s in R^d is 0; in particular N045 holds for these s. (b) The set of all s in (1,d) for which (Z*)_{s,d} holds is open. (c) A zero field of integer exponent k, or of an exponent close to k, with a density maximum at (0,1) that is not flat satisfies kappa_k(nu)>=omega(k,d).

For k=d-1 the hypothesis of (a) is true (all zero fields of exponent d-1 are flat: ../reflectionless-codimension-one-growth/constructor_X.md; sheet N052, Theorem 1'); so (a) gives another proof of Theorem V on the sheet N052 (no zero field for d-1-eps<s<d-1; ../riesz-random-zoom).

## 1. Notation and first facts
C, c are positive constants that depend on k and d only, unless other parameters are named. s=k-delta, |delta|<=1/100, delta_+=max(delta,0). We normalize Theta(0,1)=1. For z in R^d, t>0 put
b(z,t)=t^{-k/2}int exp(-|x-z|^2/2t)dnu(x)=t^{-delta/2}Theta(z,t), d(z,t)=1-b(z,t), Delta(t)=d(0,t).
The maximum property gives
(1.1) b(z,t)<=t^{-delta/2}, b(0,1)=1, nu(B(z,r))<=2r^s.
Let L(t)=delta_+log(1/t). Hence, for 0<t<=1,
(1.2) d(z,t)>=-L(t) if L(t)<=1; d(z,t)>=1-t^{|delta|/2} if delta<0; and Delta(t)>=1-t^{-delta/2} for t>=1.
Let V be spanned by eigenvectors of the k largest eigenvalues of C, x=x_tan+x_nor the decomposition in V+V^perp. C is block diagonal; put h_G^2=tr C_{nor,nor}=kappa_k(nu) and M=1_V-C_{tan,tan}. As C<=1 and tr C=k-delta,
(1.3) 0<=M<=(delta+h_G^2)1_V, in particular delta+h_G^2>=0.
F=(2 pi)^{-k/2}H^k|_V, so b_F(z,t)=exp(-|z_nor|^2/2t); gamma=F-nu (a signed measure); p_t(x)=(2 pi t)^{-k/2}exp(-|x|^2/2t) on V, dx=Lebesgue measure on V.
*Scaling.* nu_r(A)=r^{-k}nu(rA). It is a zero field, b_{nu_r}(z,t)=b_nu(rz,r^2t), nu_r(B(z,rho))<=2r^{-delta}rho^s.
*Heights.* beta=4/5, w(y)=(1+|y|)^{-k-3-beta}, h(r)^2=int|y_nor|^2w(y)dnu_r(y), and for a measure lambda H(lambda)^2=min_W int dist(y,W)^2w(y)dlambda(y), W over the affine k-planes. All these integrals converge, since 2-k-3-beta+s<0. h_G<=C h(1).

**Lemma 1.1 (compactness).** Let s_j->k, let lambda_j be measures with lambda_j(B(z,rho))<=3rho^{s_j} for all z, rho, limsup_j b_{lambda_j}(z,t)<=1 for all z, t, b_{lambda_j}(0,1)->1 and int|y_nor|^2w dlambda_j->0. Then lambda_j->F weakly, b_{lambda_j}->b_F locally uniformly in R^d x (0,oo), and int phi dlambda_j->int phi dF for all continuous phi with |phi|<=C(1+|y|)^{-k-1/2}.
*Proof.* Let lambda be the weak limit of a subsequence. Then lambda(B(z,rho))<=3rho^k, b_lambda<=1, b_lambda(0,1)=1, and supp lambda is contained in V. By the growth bound lambda=rho_0F with a bounded function rho_0. For Lebesgue points z of rho_0 b_lambda(z,t)->rho_0(z) as t->0; so rho_0<=1 almost everywhere. As int rho_0e^{-|x|^2/2}dF=1=int e^{-|x|^2/2}dF, rho_0=1. The other statements follow from equicontinuity and from the uniform smallness of the tails. []

**1.2 The indirect assumption and the scale T.** Suppose that Theorem Z1 is false for (k,d). Then there are s_j->k and zero fields nu_j of exponent s_j, normalized as above, with kappa_k(nu_j)->0, for which the conclusion fails. After rotations V does not depend on j. A weak limit lambda of a subsequence satisfies int|y_nor|^2e^{-|y|^2/2}dlambda=0, so it lives on V, h(1)->0, and nu_j->F by Lemma 1.1. We drop the index j; o(1) means j->oo. For fixed R, Delta(r^2)+h(r)^2->0 uniformly for 1<=r<=R. Let c_1 in (0,1/4) be a constant that depends on k, d only (fixed in 2.3), and
(1.4) T=min{1/|delta|, inf{r>=1: Delta(r^2)+h(r)^2>=c_1}} (1/0=oo, inf of the empty set=oo).
So T->oo, and for 1<=r<=T, r<oo, r^{|delta|}<=exp(|delta|log(1/|delta|))=1+o(1); in particular Delta(r^2)>=-o(1) by (1.2), and nu_r(B(z,rho))<=3rho^s.

**Lemma 1.2.** Let D_w be a metric for the weak convergence of measures with lambda(B(z,rho))<=3max(rho^{k-1/100},rho^{k+1/100}). For every omega_0>0 there is c_1>0 such that for all large j: D_w(nu_r,F)<=omega_0 for all 1<=r<=T, r<oo.
*Proof.* Otherwise there are c_{1,i}->0, j_i->oo and r_i with Delta(r_i^2)+h(r_i)^2<=c_{1,i} and D_w(nu_{r_i},F)>omega_0. Both terms tend to 0, b_{nu_r}(z,t)<=(r^2t)^{-delta/2}->1 for r=r_i, and Lemma 1.1 gives a contradiction. []

## 2. Decay of the heights
**Lemma 2.1 (energy).** Let lambda be a zero field of exponent s, lambda(B(z,rho))<=3rho^s, lambda(B(0,1))>=c_0, let W be an affine k-plane, n(y) the component of y-y_0 orthogonal to W (y_0 in W), and h_W^2=int|n|^2w dlambda. For R>=1, with q=q(k) and C=C(k,d,c_0),
(2.1) int int_{B_RxB_R}|x-y|^{-s-1}|n(x)-n(y)|^2dlambda dlambda<=C R^qh_W^2.
*Proof.* Let chi=1 on B_R, supp chi in B_{2R}, 0<=chi<=1, Lip chi<=2/R, a=int chi^2n dlambda/int chi^2dlambda, p=n-a, psi=chi^2p. Then int psi dlambda=0, |a|^2<=C R^qh_W^2. Use (Z) with B=B_{4R}. Since psi is orthogonal to W, K(x-y).psi=|x-y|^{-s-1}(p(x)-p(y)).psi. The identity
(p-p').(chi^2p-chi'^2p')=(1/2)(chi^2+chi'^2)|p-p'|^2+(1/2)(chi^2-chi'^2)(|p|^2-|p'|^2)
and |chi^2-chi'^2|.||p|^2-|p'|^2|<=(1/2)(chi^2+chi'^2)|p-p'|^2+2|chi-chi'|^2(|p|^2+|p'|^2) give
(1/8)int int_{B_{4R}^2}|x-y|^{-s-1}(chi^2+chi'^2)|p-p'|^2<=C int int_{B_{4R}^2}|x-y|^{-s-1}|chi-chi'|^2|p(x)|^2+|far part|.
The first term is <=C R^{-1}int_{B_{4R}}|p|^2dlambda<=C R^qh_W^2. *Far part, |y|>4R:* as int psi dlambda=0,
int|x-y|^{-s-1}(p(x)-p(y)).psi(x)dlambda(x)=int|x-y|^{-s-1}chi^2|p|^2dlambda-p(y).int(|x-y|^{-s-1}-|y|^{-s-1})psi(x)dlambda(x),
which is at most C|y|^{-s-1}int chi^2|p|^2dlambda+C R|p(y)||y|^{-s-2}int chi^2|p|dlambda. Integrate over |y|>4R: by the Cauchy-Schwarz inequality int_{|y|>4R}|n(y)||y|^{-s-2}dlambda<=C h_W(int_{|y|>4R}|y|^{-2s-4+k+3+beta}dlambda)^{1/2}, and the last integral is finite, because -2s-4+k+3+beta+s=-1/5+delta<0. []
(This is the place where beta<1 is needed.)

**Lemma 2.2 (decay).** Let r_*=1/4. There is omega_0=omega_0(k,d)>0 such that: if |delta|<=omega_0, lambda is a zero field of exponent s=k-delta, lambda(B(z,rho))<=3rho^s for all z, rho, and D_w(lambda,F)<=omega_0, then H(lambda_{r_*})<=r_*^{4/5}H(lambda).
*Proof.* Otherwise there are s_j->k and such lambda_j->F weakly with H(lambda_{j,r_*})>r_*^{4/5}H_j, H_j=H(lambda_j). H_j>0, and H_j->0 (uniform tails). Let W_j be a minimizing plane; W_j->V. Let n_j(y) be the component of y-y_j orthogonal to W_j (y_j in W_j), and u_j=H_j^{-1}R_jn_j with rotations R_j->1 that map the orthogonal complement of the direction of W_j to V^perp. So |u_j(y)|=dist(y,W_j)/H_j, int|u_j|^2w dlambda_j=1.
*(1) Energy.* By Lemma 2.1 int int_{B_RxB_R}|x-y|^{-s_j-1}|u_j(x)-u_j(y)|^2dlambda_jdlambda_j<=C_R. After passing to a subsequence u_jlambda_j->vF weakly, int|v|^2w dF<=1, v: V->V^perp.
*(2) Light stray parts.* (K_1=chi K below, chi an even smooth scalar cut-off function; so K_2(z-y) is parallel to z-y.) *For fixed rho in (0,1), R>=1: lambda_j({y in B_R: |y_nor|>=rho})=o(H_j^2).* Let zeta(y)=y_nor theta(|y_nor|/rho)chi(y), theta smooth, theta=0 on [0,1/4], theta=1 on [1/2,oo), chi=1 on B_R, supp chi in B_{2R}. Put m_j=lambda_j({y in B_{3R}: |y_nor|>=rho/8}); for large j dist(y,W_j)>=rho/16 on this set, so m_j<=C H_j^2 (C depends on rho, R). Let phi_0>=0 be a fixed function in C_c^oo with int phi_0dF=1, n_j=int phi_0dlambda_j->1, and psi=zeta-a_jphi_0, a_j=n_j^{-1}int zeta dlambda_j. Split K=K_1+K_2 smoothly, supp K_1 in B(0,rho/8), K_1=K near 0. Then (Z) reads
0=(1/2)int int K_1(x-y).(zeta(x)-zeta(y))dlambda_jdlambda_j+int zeta(x).e_j(x)dlambda_j(x),
e_j(x)=int[K_2(x-y)-n_j^{-1}int phi_0(z)K_2(z-y)dlambda_j(z)]dlambda_j(y)-(2n_j)^{-1}int int K_1(z-y)(phi_0(z)-phi_0(y))dlambda_jdlambda_j.
In the first term both points satisfy |.nor|>=rho/8, so it is at most C m_jsup_x int_{A}|x-y|^{1-s_j}dlambda_j(y), A a set of measure m_j; by the growth bound this supremum is <=C m_j^{1/s_j}, and the first term is O(m_j^{1+1/s_j})=o(H_j^2).
The brackets are O(|y|^{-s_j-1}) for large y and the singularity in the last term is O(|z-y|^{1-s_j}); so e_j(x) converges uniformly for x in B_{2R}. In the limit all measures live on V, hence the terms with phi_0 have no normal component, and for |x_nor|>=rho/4 the normal component of the limit is int K(x-y)_{nor}dF(y)=c_kx_nor/|x_nor|, c_k>0. Therefore 0>=(c_k-o(1))int|zeta|dlambda_j-o(H_j^2), and int|zeta|dlambda_j>=rho lambda_j({y in B_R: |y_nor|>=rho}).
*(3) Strong convergence.* Let kappa_rho be a smooth function with values in [0,1], =1 on B(0,rho/2), =0 off B(0,rho), and A_rho u_j(x)=int kappa_rho(x-y)u_j(y)dlambda_j(y)/int kappa_rho(x-y)dlambda_j(y). For fixed rho, R and large j the denominator is >=c rho^k for x in B_R with |x_nor|<=rho/4. So by (1)
int_{B_R, |x_nor|<=rho/4}|u_j-A_rho u_j|^2dlambda_j<=C rho^{-k}int int_{B_{2R}^2,|x-y|<rho}|u_j(x)-u_j(y)|^2dlambda_jdlambda_j<=C_Rrho^{s_j+1-k}<=C_Rrho^{1/2}.
A_rho u_j converges uniformly on this set to the same mean of v. By (2) int_{B_R, |x_nor|>rho/4}|u_j|^2dlambda_j->0. Letting j->oo and then rho->0 we get int phi|u_j|^2dlambda_j->int phi|v|^2dF for phi in C_c(R^d); so there is no loss of compactness.
*(4) The limit equation.* Let phi in C_c^oo(V), int phi dx=0, let e in V^perp be a unit vector, let phi~(y)=phi(y_tan)eta(y_nor)-m_jphi_0(y), eta a cut-off function, eta=1 near 0, m_j->0 such that int phi~dlambda_j=0. Apply (Z) to psi=phi~R_j^{-1}e and divide by H_j; since K(x-y).R_j^{-1}e=H_j|x-y|^{-s_j-1}(u_j(x)-u_j(y)).e, we get in the limit
(2.2) (1/2)int int_{VxV}|x-y|^{-k-1}(v(x)-v(y)).e(phi(x)-phi(y))dxdy=0
(for |x|, |y| large as in (Z)). Indeed, the part |x-y|<rho is <=C(int int_{|x-y|<rho}|x-y|^{1-s_j})^{1/2}<=C rho^{1/2} by (1) and the Cauchy-Schwarz inequality; for |x-y|>=rho, |y|<=R' we have weak convergence of u_jlambda_j and lambda_j; and for |y|>R' the inner integral is O(|y|^{-s_j-1}+|u_j(y)||y|^{-s_j-2}), as int phi~dlambda_j=0, with int_{|y|>R'}|u_j||y|^{-s_j-2}dlambda_j<=C(int_{|y|>R'}|y|^{-2s_j-1+k+beta}dlambda_j)^{1/2}->0 for R'->oo, uniformly in j.
*(5) v is affine.* By (2.2) and the bound int|v|^2(1+|y|)^{-k-3-beta}dy<=C the tempered distribution v satisfies <v,(-Delta)^{1/2}phi>=0 for all Schwartz functions phi whose Fourier transform vanishes near 0 (approximate phi by phi chi(./R)-m_Rphi_1; (-Delta)^{1/2}phi is then a Schwartz function). So the Fourier transform of v is supported at 0, v is a polynomial, and its degree is <(3+beta)/2<2.
*(6) v=0.* Let l: V->V^perp be affine and t real. Displace W_j by tH_jR_j^{-1}l; the new plane W' satisfies dist(y,W')<=H_j|u_j(y)-t l(y_tan)|+o(H_j)(1+|y|). By minimality 1<=int|u_j-t l|^2w dlambda_j+o(1), that is 0<=-2t int u_j.l w dlambda_j+t^2int|l|^2w dlambda_j+o(1). The tails int_{|y|>R}|u_j||l|w dlambda_j<=(int_{|y|>R}|l|^2w dlambda_j)^{1/2} are small uniformly in j. So int v.l w dF=0 for all affine l, and v=0 by (5).
*(7) Conclusion.* By (3) and (6) int_{B_R}|u_j|^2dlambda_j->0 for every R. For |y|>R w(y/r_*)<=r_*^{k+3+beta}(1+1/R)^{k+3+beta}w(y). Hence
H(lambda_{j,r_*})^2<=r_*^{-k-2}int dist(y,W_j)^2w(y/r_*)dlambda_j(y)<=H_j^2[C_{R}int_{B_R}|u_j|^2dlambda_j+r_*^{1+beta}(1+1/R)^{k+3+beta}].
As 1+beta=9/5>8/5, the bracket is <r_*^{8/5} for suitable R and large j. Contradiction. []

**2.3 Consequences for nu.** Let omega_0 be as in Lemma 2.2, made smaller such that D_w(lambda,F)<=omega_0 also implies that affine maps l: V->V^perp satisfy int_{B_2}|l(y_tan)|^2dlambda>=c(|l(0)|+|Dl|)^2, lambda(B(0,1))>=c, and that H(lambda)<=c implies that the minimizing planes are graphs over V with small slope. *Now fix c_1 by Lemma 1.2 for this omega_0.* So Lemma 2.2 applies to nu_r for all 1<=r<=T, r<oo.
*If T=oo, then nu is flat.* Then delta=0 (otherwise T<=1/|delta|) and H(nu)<=4^{-4i/5}H(nu_{4^i})<=C4^{-4i/5} for all i, so H(nu)=0. nu lives on a k-plane, which is V (it contains the mean 0 of mu); nu=rho_0F, rho_0<=1 almost everywhere by (1.1) as in Lemma 1.1, and b(0,1)=1 gives rho_0=1. So the conclusion of Theorem Z1 holds, against the assumption. **Hence T<oo for all j.**
*Decay.* Iterating Lemma 2.2, H(nu_r)<=C(r/T)^{4/5} for 1<=r<=T. Moreover
(2.3) h(r)<=C(r/T)^{4/5} for 1<=r<=T; in particular h_G<=C h(1)<=h_*:=C_0T^{-4/5}.
*Proof.* Let the minimizing plane of H(nu_r) be the graph of l_r. As V minimizes int dist(y,W)^2e^{-|y|^2/2}dnu, |l_1(0)|+|Dl_1|<=C H(nu_1). The graph of 2l_{2r}(y/2) is a plane whose mean square distance for nu_r is <=C H(nu_{2r})^2; so |2l_{2r}(0)-l_r(0)|+|Dl_{2r}-Dl_r|<=C(H(nu_r)+H(nu_{2r})). Summation over r=1,2,4,... gives |l_r(0)|+|Dl_r|<=C(r/T)^{4/5}, and h(r)^2<=2H(nu_r)^2+C(|l_r(0)|+|Dl_r|)^2int(1+|y|)^2w dnu_r. []
From now on "h" means h_*; so h->0, h^{3/2}=C T^{-6/5}, and every second moment of the normal coordinates with a weight e^{-c|x|^2} is <=C h^2.

## 3. Pairs at small distance
As log(1/h)<=C(1+log T) and |delta|<=1/T,
(3.1) tau^{-|delta|}=1+o(1) and L(tau)=o(1), uniformly for h^5<=tau<=1.
Lemma 2.1 for lambda=nu, W=V, R=2^i, i=0,1,..., gives for every a in (0,1]
(3.2) int int exp(-a|x|^2-a|x-y|^2)|x-y|^{-s-1}|x_nor-y_nor|^2dnu(x)dnu(y)<=C_ah^2,
since max(|x|,|y|)>=2^i implies |x|^2+|x-y|^2>=c4^i. Let C_4>=8 be a constant (fixed in 6.1) and
th(x,tau)=tau^{-k/2}int min(1,|x_nor-y_nor|^2/tau)exp(-|x-y|^2/(C_4tau))dnu(y), th'(tau)=int e^{-|x|^2/8}th(x,tau)dnu(x).
Because int_0^1tau^{(delta-1)/2-k/2-1}e^{-r^2/(C_4tau)}dtau<=C e^{-r^2/(2C_4)}r^{-s-1} (note (delta-1)/2-k/2-1=-(s+3)/2), (3.2) gives
(3.3) int_0^1tau^{(delta-1)/2}th'(tau)dtau<=C h^2, and th'(tau)<=C h^2tau^{-1/2} for h^5<=tau<=1/4;
the second bound follows from the first one, because th(x,tau)<=C th(x,tau') for tau<=tau'<=4tau.

## 4. The deficit d=1-b is small in the mean
For x in R^d, tau_1, tau_2>0 the semigroup property of the heat kernel on V gives
(4.1) int_V p_{tau_2}(x'-x_tan)b(x'+x_nor,tau_1)dx'=(tau_1+tau_2)^{-k/2}int exp(-|x_tan-y_tan|^2/2(tau_1+tau_2)-|x_nor-y_nor|^2/2tau_1)dnu(y),
and 0<=e^{-a/2(tau_1+tau_2)}-e^{-a/2tau_1}<=min(1,a/2tau_1)e^{-a/2(tau_1+tau_2)} for a>=0. For x' in V write d(x',tau)=1-b(x',tau). With x=0, tau_1=tau, tau_1+tau_2=t in {1} or in [4,8] we get for h^5<=tau<=1/2
(4.2) int_V p_{t-tau}(x')d(x',tau)dx'<=Delta(t)+C h^2/tau, and by the one-sided bound (1.2) int_V p_{t-tau}(x')|d(x',tau)|dx'<=Delta(t)_++2L(tau)+C h^2/tau.
*The case delta<0.* Take t=1, tau=1/2: Delta(1)=0 and d(x',1/2)>=1-2^{-|delta|/2}>=|delta|/4. Hence
(4.3) |delta|<=C h^2<=C T^{-8/5} if delta<0.
Let t_0 in [4,8] be a minimum point of Delta on [4,8], and
**E:=Delta(t_0)_++|delta|+h^2.** So E=o(1). As p_{t_0-tau}(x')>=c e^{-|x'|^2/7} for tau<=1/2,
(4.4) int_V e^{-|x'|^2/7}|d(x',tau)|dx'<=C(Delta(t_0)_++L(tau)+h^2/tau), h^5<=tau<=1/2.

**Lemma 4.1 (dual bound).** Let Phi(y)=phi(y_tan)e^{-kap|y_nor|^2}, 1/8<=kap<=8, phi(y)=int_V psi(x')e^{-4|x'-y|^2}dx', |psi(x')|<=A e^{-|x'|^2/6}. Then |int Phi dgamma|<=C A E. This applies to phi(y)=P(y)e^{-alpha|y|^2/2}, 1/3<=alpha<=4, P a polynomial (A<=C_P).
*Proof.* For kap=4 we have int Phi dgamma=8^{-k/2}int psi(x')d(x',1/8)dx', and (4.4) with tau=1/8 (L(1/8)<=3|delta|) gives the bound. For other kap the difference of the integrands is <=C A|y_nor|^2e^{-|y|^2/8} on supp nu and 0 on V. The last statement: a Gaussian with the variance 1/alpha in (1/8,3] is the image of one with the variance 1/alpha-1/8<3 under the heat semigroup, and the same holds with polynomial factors. []

## 5. The tangential virial
> **Lemma E (hostile audit).** Let nu be a zero field of exponent s in (1,d), a>0, X: R^d->R^d with |X(x)|<=A e^{-a|x|^2}, |X(x)-X(y)|<=A|x-y|e^{-a|x|^2} for |x-y|<=1, and int X dnu=0. Put Q_tau=int int(x-y).X(x)e^{-|x-y|^2/2tau}dnu dnu. Then int_0^oo tau^{-(s+3)/2}Q_tau dtau=0, and all integrals converge absolutely.

*Proof.* Let L(X)=(1/2)int int_{|x-y|<1}(X(x)-X(y)).K(x-y)dnu dnu+int int X(x).[K(x-y)1_{|x-y|>=1}-K(-y)1_{|y|>=1}]dnu dnu. The first integrand is O(|x-y|^{1-s}e^{-a|x|^2}); the bracket is O(|x||y|^{-s-1}) for |y|>2|x|+2 and <=2 otherwise; so L converges absolutely, also if int X dnu != 0, and it is linear. For Lipschitz Y with compact support and int Y dnu=0, L(Y) is the left side of (Z), because the subtracted term integrates to 0 for every y. Let chi>=0 be a Lipschitz bump with int chi dnu>0, eta a cut-off function, X_T=eta(./T)X, v_T=int X_T dnu/int chi dnu->0. Then 0=L(X_T-chi v_T)=L(X_T)+O(|v_T|), and L(X_T)->L(X) by dominated convergence. So L(X)=0. Finally K(z)=c int_0^oo tau^{-(s+3)/2}z e^{-|z|^2/2tau}dtau; for tau<=1 symmetrization gives |Q_tau|<=C tau^{1+s/2}, for tau>=1 int X dnu=0 gives |Q_tau|<=C tau^{s/2}, and the same bounds hold for the integrals over |y|<R, uniformly in R. So Fubini on |y|<R and R->oo give L(X)=c int tau^{-(s+3)/2}Q_tau dtau. []

Let X(x)=x_tan e^{-|x|^2/2}. int X dnu=0, because the mean of mu is 0. By Lemma E the equation (Z) extends to psi=X. Since |z|^{-s-1}=c int_0^oo tau^{-(s+3)/2}e^{-|z|^2/2tau}dtau, c>0, and s=k-delta,
(5.1) int_0^oo tau^{(delta-1)/2}J_tau dtau=0, J_tau=J_tau[nu,nu], J_tau[lambda,lambda']=tau^{-k/2-1}int int(x-y).X(x)e^{-|x-y|^2/2tau}dlambda(x)dlambda'(y).
The integral converges absolutely: |J_tau|<=C tau^{-delta/2} for tau<=1 (symmetrize: |(x-y).(X(x)-X(y))|<=C|x-y|^2(e^{-|x|^2/4}+e^{-|y|^2/4})), |J_tau|<=C tau^{-1-delta/2} for tau>=1 (use int X dnu=0).
For every lambda J_tau[lambda,F]=0, because int(x-y)_{tan}e^{-|x-y|^2/2tau}dF(y)=0. With nu=F-gamma this gives the exact splitting
(5.2) J_tau[nu,nu]=J_tau[F,nu]+J_tau[gamma,gamma].
Completing squares, with t=1+tau,
(5.3) J_tau[F,nu]=t^{-k/2-1}int(k-|y_tan|^2/t)exp(-|y_tan|^2/2t-|y_nor|^2/2tau)dnu(y), 2Delta'(t)=t^{-k/2-1}int(k-|y|^2/t)e^{-|y|^2/2t}dnu(y).
As 0<=e^{-a/2t}-e^{-a/2tau}<=(a/(2tau t))e^{-a/2t}, it follows that
(5.4) J_tau[F,nu]=2Delta'(1+tau)+N_tau-N'_tau, N_tau=t^{-k/2-2}int|y_nor|^2e^{-|y|^2/2t}dnu>=0, |N'_tau|<=C tau^{-1}t^{-k/2-2}int|y_nor|^2(1+|y|^2/t)e^{-|y|^2/2t}dnu.
Integration by parts (Delta(1)=0) gives int_0^oo tau^{(delta-1)/2}2Delta'(1+tau)dtau=(1-delta)P with
(5.5) P=int_0^oo tau^{(delta-3)/2}Delta(1+tau)dtau.
**Both leading terms have a good sign:** for 0<tau_0<1<tau_1
(5.6) 0=(1-delta)P+S+R_1+R_2+R_3, S=int_{tau_1}^oo tau^{(delta-1)/2}N_tau dtau>=0,
R_1=int_0^{tau_0}tau^{(delta-1)/2}(J_tau-2Delta'(1+tau))dtau, R_2=int_{tau_0}^{tau_1}tau^{(delta-1)/2}(N_tau-N'_tau+J_tau[gamma,gamma])dtau, R_3=int_{tau_1}^oo tau^{(delta-1)/2}(-N'_tau+J_tau[gamma,gamma])dtau.

## 6. Small scales: |R_1|<=[C tau_0^{1/2}log(1/tau_0)+o(1)]E+C T^{-6/5}, 0<tau_0<=1/(16C_3)
**6.1 Reduction to the mean deficit.** Let h^4<=tau<=tau_0. Write X(x)=X_0(x_tan)e^{-|x_nor|^2/2}, X_0(x)=x e^{-|x|^2/2} on V, q(x,y)=(x-y).(X_0(x)-X_0(y)) for x, y in V. Symmetrize J_tau and use al A-be B=(1/2)(al+be)(A-B)+(1/2)(al-be)(A+B) with al=e^{-|x_nor|^2/2}, be=e^{-|y_nor|^2/2}. This gives J_tau=J_tau^1+J_tau^2, where (by the symmetry of q)
J_tau^1=(1/2)int e^{-|x_nor|^2/2}B_tau(x)dnu(x), B_tau(x)=tau^{-k/2-1}int q(x_tan,y_tan)e^{-|x-y|^2/2tau}dnu(y),
and the integrand of J_tau^2 is at most C|x-y||x_nor-y_nor|(|x_nor|+|y_nor|)e^{-|x|^2/16-|x-y|^2-|x-y|^2/4tau}tau^{-k/2-1}. Integrating over tau first and using the Cauchy-Schwarz inequality and (3.2) we get
int_0^{tau_0}tau^{(delta-1)/2}|J_tau^2|dtau<=C int int|x-y|^{-s}|x_nor-y_nor|(|x_nor|+|y_nor|)e^{-|x|^2/16-|x-y|^2}dnu dnu<=C h.h.
Let A_tau(z)=tau^{-k/2-1}int q(z,y)e^{-|z-y|^2/2tau}dF(y)=(1+tau)^{-k/2-1}(k-|z|^2/(1+tau))e^{-|z|^2/2(1+tau)}, z in V. As int A_tau dF=0, Lemma 4.1 gives |int e^{-|x_nor|^2/2}A_tau(x_tan)dnu(x)|<=C E.
*Claim:* there are constants c_0 in (0,1], C_3=1/2+1/(2c_0) such that, with C_4=8+1/c_0 in the definition of th,
(6.1) |B_tau(x)-A_tau(x_tan)|<=C e^{-|x_tan|^2/4}[d(x,C_3tau)+3L(tau/2)+C th(x,tau)] for all x in R^d.
*Proof.* Let phi_x(y)=tau^{-1}q(x_tan,y)e^{-|x_tan-y|^2/2tau}, y in V, tau'=tau/2. In the variable e=(y-x_tan)/tau^{1/2} it is tau^{-1/2}e.[X_0(x_tan+tau^{1/2}e)-X_0(x_tan)]e^{-|e|^2/2}, a difference of two Gaussians (with polynomial factors) in e of the variances 1/(1+tau)>1/2 and 1, which agree for tau^{1/2}=0. So phi_x is the image under the heat semigroup at the time tau' of an explicit function that is also a difference of this kind:
phi_x(y)=int_V tau'^{-k/2}e^{-|x'-y|^2/2tau'}psi_x(x')dx', |psi_x(x')|<=C e^{-|x_tan|^2/4-c_0|x'-x_tan|^2/tau}.
B_tau(x)=tau^{-k/2}int phi_x(y_tan)e^{-|x_nor-y_nor|^2/2tau}dnu(y). If we replace tau by tau' in the last exponential, the error is <=C e^{-|x_tan|^2/4}th(x,tau). After this replacement we have tau^{-k/2}int psi_x(x')b(x'+x_nor,tau')dx'. For the plane V+x_nor in place of nu the same computation (without error) gives A_tau(x_tan)=tau^{-k/2}int psi_x(x')dx'. So the difference is tau^{-k/2}int psi_x(x')d(x'+x_nor,tau')dx', which is at most C e^{-|x_tan|^2/4}int_V p_{tau''}(x'-x_tan)|d(x'+x_nor,tau')|dx', tau''=tau/2c_0. Now |d|<=d+2L(tau'), and by (4.1) the mean of d is <=d(x,tau'+tau'')+C th(x,tau). []
As d(x,C_3tau)+L(C_3tau)>=0, we may increase the weight, and with g_2=e^{-|x|^2/4}, D(tau)=int g_2(x)d(x,tau)dnu(x),
(6.2) |J_tau^1|<=C[E+D(C_3tau)+L(tau/2)+th'(tau)].

**Lemma 6.1.** (a) D(tau)<=C(E+L(tau)+h^2/tau) for h^4<=tau<=1/4. (b) D(tau)<=C(E+L(h)+h+h^2tau^{-1/2}) for h^4<=tau<=h.
*Proof of (a).* Let Bi(l,l')=tau^{-k/2}int int g_2(x)e^{-|x-y|^2/2tau}dl(x)dl'(y). Then D(tau)=int g_2dnu-Bi(nu,nu) and Bi(nu,nu)=Bi(nu,F)-Bi(F,gamma)+Bi(gamma,gamma).
Bi(nu,F)=int g_2(x)e^{-|x_nor|^2/2tau}dnu(x)>=int g_2dnu-C h^2/tau. Bi(F,gamma)=(2 pi)^{-k/2}int_V g_2(x')d(x',tau)dx', so |Bi(F,gamma)|<=C(E+L(tau)+h^2/tau) by (4.4).
In Bi(gamma,gamma) replace g_2(x) by (1/2)(g_2(x)+g_2(y))=g_3(x)g_3(y)+(1/2)(g_3(x)-g_3(y))^2, g_3=e^{-|x|^2/8}. The first part is >=0, because e^{-|x-y|^2/2tau} is a positive definite kernel. *The second part is >=-C tau(E+L(tau)+h^2/tau)-C h^2/tau:* let S(x,y)=(g_3(x)-g_3(y))^2e^{-|x-y|^2/2tau} and S_0(x,y)=S(x_tan,y_tan)e^{-2(|x_nor|^2+|y_nor|^2)/tau}. By Taylor's formula (or trivially, if |x_nor|^2+|y_nor|^2>=tau)
|S-S_0-tau^{-1}x_nor.y_nor S_0|<=C tau^{-1}(|x_nor|^2+|y_nor|^2)e^{-|x-y|^2/4tau-c|x|^2}.
gamma has no normal coordinates on its part F; so the error and the term with x_nor.y_nor contribute at most C h^2/tau. Finally S(x_tan,y_tan) is the image under the heat semigroup in both variables at the time tau/4 of a function Sig(x',y'), |Sig|<=C tau e^{-c|x'-y'|^2/tau-|x'|^2/6} (the factor tau comes from (g_3(x)-g_3(y))^2, as in the claim above; the covariance matrix of the Gaussians has the determinant tau-3tau^2/16>0 after subtraction of tau/4). Hence tau^{-k/2}|int int S_0dgamma dgamma|<=tau^{-k/2}int int|Sig(x',y')||d(x',tau/4)||d(y',tau/4)|dx'dy'<=C tau int e^{-|x'|^2/6}|d(x',tau/4)|dx', because |d|<=2, and (4.4) applies.
*Proof of (b).* For sg, sg'>0 let En(sg,sg')=sg^{-k/2}int int g_3(x)g_3(y)exp(-|x_tan-y_tan|^2/2sg-|x_nor-y_nor|^2/2sg')dnu dnu. As sg^{-k/2}e^{-|z|^2/2sg}=(2 pi)^{-k/2}int_V e^{i xi.z-sg|xi|^2/2}dxi on V and the Gaussian in the normal variables is positive definite, En is non-increasing in sg. Hence
En(tau,tau)>=En(4tau,tau)>=En(4tau,4tau)-C th'(4tau)
(e^{-a/8tau}-e^{-a/2tau}<=C min(1,a/4tau)e^{-a/8tau}, g_3(x)g_3(y)<=e^{-|x|^2/8}, C_4>=2). Let tau_a=4^itau be in [h,4h). Then En(tau,tau)>=En(tau_a,tau_a)-C sum_{l=1}^i th'(4^ltau)>=En(tau_a,tau_a)-C h^2tau^{-1/2} by (3.3). Moreover (symmetrization of g_2) Bi_tau(nu,nu)>=En(tau,tau), and En(tau_a,tau_a)>=Bi_{tau_a}(nu,nu)-C tau_a, because (g_3(x)-g_3(y))^2<=C|x-y|^2(e^{-|x|^2/8}+e^{-|y|^2/8}). So D(tau)<=D(tau_a)+C h+C h^2tau^{-1/2}, and (a) applies to tau_a. []

**6.2 The sum.** By (6.2), Lemma 6.1 and (3.3) (tau^{(delta-1)/2}=(1+o(1))tau^{-1/2} for tau>=h^4), int_{h^4}^{tau_0}tau^{(delta-1)/2}|J_tau^1|dtau is at most C times
int_0^{tau_0}tau^{-1/2}(E+|delta|log(2/tau))dtau+h^2+int_{h/C_3}^{oo}tau^{-3/2}h^2dtau+int_{h^4}^{h}tau^{-1/2}(E+|delta|log(1/h)+h+h^2tau^{-1/2})dtau
<=C tau_0^{1/2}log(1/tau_0)E+C h^{3/2}+C h^{1/2}log(1/h)E+C h^2log(1/h).
For tau<h^4 we use |J_tau|<=C tau^{-|delta|/2}: int_0^{h^4}tau^{-1/2-|delta|}dtau<=C h^{3/2}. Finally 2Delta'(t)=-t^{-k/2-1}int(k-|y|^2/t)e^{-|y|^2/2t}dgamma (the integral over F is 0), so |Delta'(1+tau)|<=C E for 0<=tau<=1 by Lemma 4.1. As h^{3/2}=C T^{-6/5}, this proves the bound for R_1.

## 7. Large and intermediate scales
**7.1 Moments of gamma.** With g=e^{-|x|^2/2}: int g dgamma=1-1=0, int x g dgamma=0, int x x^Tg dgamma=1_V-C, that is M on V, -C_{nor,nor} on V^perp, and no mixed part. By (1.3) |M|<=|delta|+h_G^2<=2E. *This uses C<=1, that is the maximum property with respect to z.*
**7.2 R_3: |R_3|<=C tau_1^{-1/4}E+C(tau_1)T^{-6/5} for tau_1>=16.** *(i) The term N'.* For 1<=t<=T^2 int|y_nor|^2(1+|y|^2/t)e^{-|y|^2/2t}dnu<=C t^{k/2+1}h(t^{1/2})^2<=C t^{k/2+1}(t^{1/2}/T)^{8/5} by (2.3); for t>T^2 it is <=C t^{k/2+1+|delta|/2}. So
int_{tau_1}^oo tau^{(delta-1)/2}|N'_tau|dtau<=C int_1^{T^2}tau^{-5/2}(tau^{1/2}/T)^{8/5}dtau+C int_{T^2}^oo tau^{-5/2+|delta|}dtau<=C T^{-8/5}.
*(ii) J_tau[gamma,gamma].* Write y=tau^{1/2}y^, omega=x.y/tau-|x|^2/2tau, so (x-y).X(x)e^{-|x-y|^2/2tau}=g(x)e^{-|y|^2/2tau}(|x_tan|^2-y_tan.x_tan)e^omega, and expand in x:
(|x_tan|^2-y_tan.x_tan)e^omega=-y_tan.x_tan+[|x_tan|^2-(y_tan.x_tan)(x.y)/tau]+R(x,y), R=|x_tan|^2(e^omega-1)-(y_tan.x_tan)(e^omega-1-x.y/tau).
The first term gives 0. The second one gives (7.1, no mixed part) tr M-y_tan.M y_tan/tau, and then the y-integral is <=C tau^{k/2}(1+tau^{-delta/2})E; its contribution to R_3 is <=C E int_{tau_1}^oo tau^{-1/2-1+|delta|}dtau<=C tau_1^{-1/4}E.
R is an analytic function of tau^{-1/2}, x, y^ that vanishes for tau^{-1/2}=0, |R|<=C tau^{-1/2}(|x|^3+|x|^5)(1+|y^|^3)e^{|x|^2/8+|y^|^2/8}. Its expansion in x_nor is R(x_tan,0;y)+tau^{-1/2}(x_nor.y^_nor)G(x_tan;y)+O(tau^{-1/2}|x_nor|^2(...)), with the same kind of bounds. The first part, multiplied by g(x), is tau^{-1/2}(1+|y^|^3)e^{|y^|^2/8} times a function as in Lemma 4.1 (Gaussians in x_tan of the variance tau/(1+tau) or 1, kap=1/2, A<=C); its x-integral is <=C tau^{-1/2}(1+|y^|^3)e^{|y^|^2/8}E, and it contributes <=C E int_{tau_1}^oo tau^{-1/2-1-1/2+|delta|}dtau<=C tau_1^{-1/2}E. The third part contributes <=C h^2.
The second part: the x-integral is <=C h tau^{-1/2}|y^_nor|(1+|y^|^2)e^{|y^|^2/8}, linear in y_nor, so only nu contributes to the y-integral; by the Cauchy-Schwarz inequality and (2.3) tau^{-k/2}int|y^_nor|(1+|y^|^2)e^{-3|y^|^2/8}dnu<=C h(tau^{1/2})<=C(tau^{1/2}/T)^{4/5} for tau<=T^2 and <=C tau^{|delta|/2} for tau>T^2. The contribution is <=C h[int_1^{T^2}tau^{-2+|delta|}(tau^{1/2}/T)^{4/5}dtau+int_{T^2}^oo tau^{-2+|delta|}dtau]<=C h T^{-4/5}<=C T^{-8/5}. []
**7.3 R_2: |R_2|<=o(1)E+C(tau_0,tau_1)h^2.** N_tau and N'_tau are <=C(tau_0,tau_1)h^2. For tau_0<=tau<=tau_1 let Phi(x,y)=(x-y).X(x)e^{-|x-y|^2/2tau}, tau'=tau_0/8, Phi_0(x,y)=Phi(x_tan,y_tan)exp(-(|x_nor|^2+|y_nor|^2)/2tau'). By Taylor's formula
|Phi-Phi_0-tau^{-1}x_nor.y_nor Phi_0|<=C(|x_nor|^2+|y_nor|^2)e^{-c(|x|^2+|y|^2)}, C, c depending on tau_0, tau_1.
So the error and the term with x_nor.y_nor contribute <=C h^2 to J_tau[gamma,gamma] (gamma has no normal coordinates on F). On VxV the Gaussian of Phi has the covariance matrix (1,1;1,1+tau) (blocks), and (1,1;1,1+tau)-tau' is positive definite with first entry <1. Hence Phi restricted to VxV is the image under the heat semigroup in both variables at the time tau' of a function Psi with |Psi(x',y')|<=C e^{-|x'|^2/7-c|y'|^2}, and
|int int Phi_0dgamma dgamma|<=C int e^{-|x'|^2/7}|d(x',tau')|dx' int e^{-c|y'|^2}|d(y',tau')|dy'.
The first integral is <=C(E+h^2) by (4.4) (C depends on tau_0), the second one is o(1), because nu->F and |d|<=2. []

## 8. End of the proof
Let eta in (0,1). By Sections 6 and 7 we can choose first tau_0, tau_1 and then j large such that
(8.1) |R_1|+|R_2|+|R_3|<=eta E+C_eta T^{-6/5}.
*E is controlled by P.* If delta>=0, then Delta(1+tau)>=1-(1+tau)^{-delta/2}>=0; so P>=c Delta(t_0) (integrate over 3<=tau<=7) and P>=c delta (integrate over 1<=tau<=2). If delta<0, then Delta(1+tau)>=-|delta|(1+tau)^{|delta|/2}log(1+tau) and |delta|<=C T^{-8/5} by (4.3); so P>=-C T^{-8/5} and P+C T^{-8/5}>=c Delta(t_0)_+. In both cases
(8.2) E<=C(P+C T^{-8/5}), P>=-C T^{-8/5}.
Insert (8.1), (8.2) into (5.6) and choose eta small: (1-delta)P+S<=(1/4)|P|+C T^{-6/5}, hence
(8.3) P+S<=C T^{-6/5}.
*Lower bound: P+S>=c/T for large j, c=c(k,d)>0.*
(A) T=1/|delta|. If delta>0, then P>=c delta=c/T. If delta<0, then 1/T=|delta|<=C T^{-8/5}, which is impossible for large T.
(B) Otherwise Delta(T^2)+h(T)^2=c_1 by continuity.
(B1) Delta(T^2)>=c_1/2. Since t^{k/2}b(0,t) is non-decreasing in t, b(0,t)<=(1-c_2)^{-k/2}(1-c_1/2)<=1-c_1/4 for (1-c_2)T^2<=t<=T^2, if c_2=c_2(c_1,k)>0 is small. So P>=c T^{delta-1}-C T^{-8/5}>=c/T.
(B2) h(T)^2>=c_1/2. By the growth of nu_T, int_{|y|>R'}|y_nor|^2w dnu_T<=c_1/4 for some R'=R'(c_1). So int_{|y|<=R'T}|y_nor|^2dnu>=(c_1/4)T^{k+2}, and N_tau>=c T^{-2} for T^2<=tau<=2T^2. Hence S>=c T^{delta-1}>=c/T, and P+S>=c/T-C T^{-8/5}.
So c/T<=C T^{-6/5}, T<=C. This contradicts T->oo and proves Theorem Z1. []

**Proof of Corollary Z2.** *(a)* Suppose there are s_j->k, s_j != k, and zero fields nu_j != 0 of exponent s_j. By step (1) of the proof of Theorem C in [D6] we may assume that nu_j has a density maximum at (0,1), Theta(0,1)=1. Then nu_j(B(x,r))<=2r^{s_j}. A subsequence converges weakly to a zero field nu of exponent k with a density maximum at (0,1) (in (Z) the singularity O(|x-y|^{1-s_j}) and the tails O(|y|^{-s_j-1}) are uniformly integrable). By (Z*)_{k,d} nu is flat, so kappa_k(nu_j)->0, and Theorem Z1 gives s_j=k for large j, a contradiction. N045 follows as in [D6], Theorem C (a). *(b)* For integers this is (a). If s is not an integer, (Z*)_{s,d} says that there is no zero field nu != 0, and the same compactness argument shows this for all exponents near s. *(c)* is Theorem Z1. []

## 9. Remarks, ledger
**9.1 What is used where.** The maximum property over all z and t is used three times: b<=t^{-delta/2} at all places near (0,1) (L^1 bound of the deficit from its mean, Section 4); the critical point property (int x dmu=0, Delta'(1)=delta/2, int X dnu=0); C<=1 (Section 7.1, so that the second moments of gamma are controlled by their trace). For a zero field that is close to a plane, but without a density maximum, the leading term P has no sign, and nothing is claimed.
**9.2 Why both leading terms are positive.** A smaller density at larger scales (P) and heights at larger scales (S) both push the mass near 0 outwards along V: they are the two parts of tr(1-C~_tau)_{tan,tan}, C~_tau the normalized second moments at the scale tau (compare Lemma B2 of [D6]). The errors are quadratic in the deviation from the plane at the scale 1, and this deviation decays faster than T^{-1/2}. The rate 4/5>1/2 in Lemma 2.2 is decisive; it comes from the weight (1+|y|)^{-k-3-beta} with beta close to 1.
**9.3 Relation to N045 and N050.** Theorem Z1 does not decide a new pair (s,d) by itself. It says: a counterexample to (Z*) for an exponent s close to an integer k has its density maximum at a place with kappa_k>=omega(k,d), far from every k-plane; and (Z*) for an integer k implies N045 for all s != k close to k. omega comes from compactness arguments and is not explicit.
**9.4 Numerical checks.** The exact splitting (5.2), J_tau[nu,F]=0, formula (5.3) and the sign of N_tau in (5.4) were checked for curves in R^2 (code_E/check_splitting.py): errors <=3e-14.

| Claim | Status |
|---|---|
| Lemmas 1.1, 1.2, 2.1, 2.2 (decay of heights with the rate 4/5, uniform for s near k) | proved |
| Sections 3, 4 (pairs at small distance, deficit in the mean) | proved |
| (5.2)-(5.6) (exact splitting, two positive leading terms) | proved, checked numerically |
| Section 6 (small scales), Section 7 (other scales) | proved |
| Lemma E (extension of (Z) to fields with Gaussian decay) | proved (hostile audit, fix Z-1) |
| Theorem Z1, Corollary Z2 | proved, with [D6] (Lemma B1; step (1) and part (a) of Theorem C) |

*Not claimed.* N041, N045, N050, (Z*) for a new pair; explicit constants.
*Steps an auditor should attack first.* (i) Lemma 2.2, (2) (stray masses o(H^2)) and (3), (7) (no loss of compactness, exponent 9/5). (ii) (4.2): one-sided bound and mean value give the L^1 bound; the choice of t_0. (iii) (6.1): deconvolution, and that only the isotropic quantity th(x,tau) appears. (iv) Lemma 6.1 (b): monotonicity of En in the tangential variance, loss C tau_a only below the scale h. (v) 7.1 and 7.2 (ii): no mixed second moments, |M|<=|delta|+h_G^2. (vi) Section 8: E<=C P, the cases (A), (B1), (B2), also for delta<0. (vii) uniformity in delta: tau^{|delta|}, T<=1/|delta|.

## 10. Changes against the audited version (hostile audit, Section 6)
1. Z-1: Lemma E with its proof is inserted in Section 5. The audited text referred to a step of [D6] that is no longer in version 2 of [D6]. 2. Z-2: one line on the names in Section 0; the header quotes version 2 of [D6] and Lemma E. 3. Z-3: the cut-off in Lemma 2.2, (2). 4. The paths of quoted files are those of the repository. Statements, constants and all other proofs are unchanged.
The programs named in 9.4 are in `code_Z/`. The blind reconstruction (blind_reconstruction_ZD7.md, Section 2) has another proof of Theorem Z1.
