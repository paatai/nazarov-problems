Curated by Paata Ivanisvili

# Integer dimension without the growth condition (L): long (n-1)-flat ranges are impossible (constructor D, part 3)

Started 30 December 2026, 04:13 AM PT. Status: complete proof written (30 December 2026, 04:20 AM PT); not yet checked by anybody else. This part uses the texts `constructor_D.md` ([D1]) and `constructor_D2.md` ([D2]). (int = integral, oo = infinity, ^perp = orthogonal complement.)

## 0. Claims
2<=n<d are integers, K(z)=z|z|^{-n-1}. As in [D2] mu has the property (G2) up to the radius r_0 if C_0^{-1}h(r)<=mu(B(x,r))<=C_0h(r) for x in supp mu, 0<r<=r_0. In [D2] a second condition was used: (L) h(r')>=c_1(r'/r)^{n-1+k_1}h(r) with k_1>0. **Here we show that (L) is not needed.**
Class M(k0), 0<=k0<=1/2, is the class of [D1], Section 1, for s=n: reflectionless nu != 0 with (G2) for all r and (G1') nu(B(x,r))<=Lambda_nu r^n max(r,1/r)^{k0}.

> **Theorem 7.** There are k in (0,1) and C, depending only on n, d, C_0, such that for nu in M(k0) and 0<r<r'
> C^{-1}(r'/r)^{n-1+k}<=h(r')/h(r)<=C(r'/r)^{n+1-k}.
>
> **Theorem 6*.** If nu != 0 is reflectionless, nu(B(x,r))<=Lambda r^n for all balls and (G2) holds for all r, then nu is AD-regular: c_* sup D<=D(r)<=sup D for all r, D(r)=h(r)r^{-n}, c_*=c_*(n,d,C_0)>0.
>
> **Theorem 5*.** Let E in R^d, 0<H^n(E)<oo, mu=H^n|_E, and suppose that mu has the property (G2) up to some radius r_0>0. If R_mu is bounded on L^2(mu), then E is n-rectifiable (up to a set of H^n-measure 0), and liminf_{r->0}r^{-n}h(r)>0.
> More generally this holds for finite non-atomic mu with (G2) up to r_0, R_mu bounded and limsup_{r->0}r^{-n}h(r)>0.

*Meaning.* Theorem 5* answers the question of N050 (rectifiability from a bounded Riesz transform without a lower density bound, in every codimension) for all sets E whose balls with centres in E and equal small radii have comparable H^n-measure. The density may have dips of any depth and length, and any kind of flat ranges.
*Idea of the new part.* A long range of scales on which nu looks (n-1)-dimensional has a logarithmically large energy A of the small scales (a membrane with the large tension A). After a choice of a place where the energy density is almost minimal, nu is a single sheet there, and the coordinates normal to the sheet satisfy the mean value property at *every* point of the support. So they are almost harmonic, and the sheet becomes flat up to A^{-3/4} very quickly. But a sheet that is thickened at small scales has a normal stress of order 1, and this needs heights of order A^{-1/2} at least. Contradiction.

## 1. The equation at one scale
**Notation** ([D1], Section 1, s=n). P(r)=h(r)r^{1-n}, E(r)=h(r)r^{-n-1}, u(r)=sum_{t<=r}P(t), T(r)=sum_{t>r}E(t) (t dyadic, that is, a power of 2; for other r take the largest dyadic number <=r). h(2r)<=C_1h(r), so P(r/2)>=C_1^{-1}P(r) and always P(r/2)<=2^{n-1}P(r). C, c depend only on n, d, C_0. k(y,z)=|y-z|^{-n-1}. For y in supp nu, r>0
 tau_r(y)=int_{|y-z|<=r}(y-z)(y-z)^Tk(y,z)dnu(z)>=0, p_r(y)=tr tau_r(y)=int_{|y-z|<=r}|y-z|^{1-n}dnu(z), and cu(r)<=p_r(y)<=Cu(r) by (1.1) of [D1].
 P#(r)=sum_{t<=r}P(t)(t/r)^2>=P(r). For a field X=(X_l): DX:tau=sum d_iX_l tau_il.
**1.1 The force constant.** For x in supp nu, r>0, B=B(x,4r) and Lipschitz fields X with support in B(x,2r) put
L_{x,r}(X)=1/2 int int_{BxB}K(y-z).(X(y)-X(z))dnu dnu+int X(y).int_{B^c}(K(y-z)-K(x-z))dnu(z)dnu(y).
L_{x,r} vanishes if int X dnu=0. So there is a vector F(x,r) with L_{x,r}(X)=F(x,r).int X dnu for all these X. For R>=r
(1.1) |F(x,r)|<=C[u(R)/R+R T(R)+sum_{r<=t<=R}P(t)/t].
*Proof.* If supp X is in B(x,2r), then by antisymmetry L_{x,R}(X)-L_{x,r}(X)=(int X dnu).int_{4r<|z-x|<=4R}K(x-z)dnu(z), and the last integral is at most C sum_{r<=t<=4R}h(t)t^{-n}. With X=chi e, chi a bump function of the scale R, |e|=1: |F(x,R).e|ch(R)<=|L_{x,R}(chi e)|<=CR^{-1}u(8R)h(R)+CRT(R)h(R). []
**1.2 Local form.** If X has support in B(x,2r) and |D^iX|<=a_0r^{1-i} for i=0,1,2,3, then
(1.2) |int DX:tau_r dnu|<=Ca_0h(r)e(x,r), e(x,r)=P#(r)+r^2T(r)+r|F(x,r)|.
*Proof.* For |y-z|<=r: X(y)-X(z)=1/2(DX(y)+DX(z))(y-z)+O(a_0r^{-2}|y-z|^3); by symmetry these pairs give 1/2 int DX:tau_rdnu (with the convention above) up to Ca_0r^{-2}sum_{t<=r}t^2P(t)h(r)=Ca_0P#(r)h(r). The pairs with |y-z|>r give at most Ca_0r.r^{-n}h(r)^2=Ca_0P(r)h(r), the exterior integral at most Ca_0r.rT(r)h(r), and |F.int X dnu|<=Ca_0r|F|h(r). []
**1.3 The largest eigenvalue.** Let y^=(y-x)/|y-x| and delta_r(y)=p_r(y)/(n-1)-y^.tau_r(y)y^. For a Lipschitz function b with support in {r/8<=|y-x|<=4r}, B=B(x,8r),
(1.3) int b^2delta_rdnu>=-C int int_{BxB}|b(y)y^-b(z)z^|^2|y-z|^{1-n}dnu dnu-C sup b^2 P(r)h(r).
*Proof.* Use (1.2) of [D1] (energy tensor, s=n) for nu restricted to B and a=b y^. With a=a(y), a'=a(z): (a.(y-z))(a'.(y-z))>=1/2[(a.(y-z))^2+(a'.(y-z))^2]-1/2|a-a'|^2|y-z|^2 and a.a'<=1/2(|a|^2+|a'|^2). So int a.tau^B a dnu<=(n-1)^{-1}int|a|^2p^Bdnu+1/2 int int|a-a'|^2|y-z|^{1-n}, where tau^B, p^B are defined with all z in B; they differ from tau_r, p_r by at most CP(r). []

## 2. Monotonicity formula with error terms
Fix beta in C^oo(R), beta>0 on (1/4,1), beta=0 elsewhere, int beta^2dt/t=1, and psi(t)=int_t^oo beta(s)^2ds/s. So psi=1 on [0,1/4], psi=0 on [1,oo), -t psi'(t)=beta(t)^2. For x in supp nu and real rho>0 let
Theta_x(rho)=rho^{1-n}int psi(|y-x|/rho)p_rho(y)dnu(y), def_x(rho)=(n-1)rho^{1-n}int beta(|y-x|/rho)^2delta_rho(y)dnu(y).
Clearly cu(rho)P(rho)<=Theta_x(rho)<=Cu(rho)P(rho).
**Lemma 2.1.** For rho<=rho'<=2rho: Theta_x(rho')>=Theta_x(rho)+int_rho^{rho'}def_x(t)dt/t-CP(rho)e(x,rho); and def_x(rho)>=-CP(rho)P#(rho).
*Proof.* Let J(t)=t^{1-n}int psi(|y-x|/t)p_rho(y)dnu, rho<=t<=2rho. Then tJ'(t)=t^{1-n}int[beta(|y-x|/t)^2-(n-1)psi(|y-x|/t)]p_rhodnu. Take X(y)=psi(|y-x|/t)(y-x) in (1.2); DX=psi I-beta^2y^y^T. So int psi p_rhodnu=int beta^2y^.tau_rho y^dnu+O(h(rho)e(x,rho)), and
tJ'(t)=(n-1)t^{1-n}int beta(|y-x|/t)^2delta_rhodnu+O(P(rho)e(x,rho))=def_x(t)+O(P(rho)e(x,rho)), because |delta_t-delta_rho|<=CP(rho). Since p_rho'>=p_rho, Theta_x(rho')>=J(rho'). The lower bound for def_x follows from (1.3) with b=beta(|y-x|/rho); there |b(y)y^-b(z)z^|<=C|y-z|/rho. []

## 3. A long range of scales with a dominating energy of the small scales
**Lemma 3.1.** There are A_min, C_a>=1 and c_a in (0,1), depending only on n, d, C_0, with the following property. Let nu in M(k0), P(1)=1, A:=u(1)>=A_min, T(1)<=A/A_min. Then for all dyadic t in [2^{-c_aA},1]: P(t)<=C_a, A/2<=u(t)<=A, t^2T(t)<=C_a+t^2T(1).
*Proof.* Let B_a=2^nC_a (C_a, c_a are chosen below, c_aB_a<=1/4) and let t_* be the smallest dyadic number in [2^{-c_aA},1] with P<=B_a on [t_*,1]. For dyadic t in [t_*,1]: u(t)>=A-B_a(c_aA+1)>=A/2 if A_min>=4B_a; t^2T(t)=sum_{t<t'<=1}P(t')(t/t')^2+t^2T(1)<=B_a+t^2A;
P#(t)<=2B_a+(t_*/t)^2u(t_*)<=2B_a+(t_*/t)^2A; and by (1.1) with R=1, |F(x,t)|<=C(A+T(1)+B_a/t)<=C(A+B_a/t). So e(x,t)<=C[B_a+((t_*/t)^2+t)A], and
P(t)e(x,t)<=C Gamma(t)Theta_x(t), Gamma(t)=B_a/A+(t_*/t)^2+t.
Let Q_1 be a large absolute constant (a power of 2) so that C Gamma(t)<=1/2 for t in [Q_1t_*,1/Q_1] if A_min>=C B_a. The sum of Gamma(t) over these dyadic t is at most B_a(c_aA+1)/A+4<=5. By Lemma 2.1 (and def_x(t')>=-CP(t)e(x,t)) Theta_x(2t)>=(1-C Gamma(t))Theta_x(t), so Theta_x(t)<=C Theta_x(1/Q_1) for t in [Q_1t_*,1/Q_1]. Since u is between A/2 and A, P(t)<=C there.
For the other t in [t_*,1] use P(t/2)<=2^{n-1}P(t). This gives P<=C_a on [t_*,1] with a constant C_a that does not depend on B_a. This is the choice of C_a; then c_a=1/(4B_a). If t_*>2^{-c_aA}, then P(t_*/2)<=2^{n-1}C_a<B_a, against the choice of t_*. So t_*<=2^{1-c_aA}, and after decreasing c_a the claims hold (repeat the estimate of T with C_a). []
**Lemma 3.2 (choice of the scale).** Suppose that there is no constant A_0 with u(r)<=A_0max(P(r),r^2T(r)) for all r>0 and all nu in M(k0). Let K=C_1^4. Then there are nu_j in M(k0) and A_j->oo with P_j(1)=1, u_j(1)=A_j and, for all dyadic t in [2^{-c_aA_j},1],
(3.1) 1/K<=P_j(t)<=C_a, A_j/2<=u_j(t)<=A_j, t^2T_j(t)<=C_a+t^2A_j.
*Proof.* Write R(r)=u(r)/P(r), q(r)=r^2T(r)/u(r). For large j take nu, r with R(r)>=j, q(r)<=1/j. By Lemma 3.1 (rescaled) P(t)<=C_aP(r), u(t)>=u(r)/2, t^2T(t)<=C_aP(r)+(t/r)^2r^2T(r) for t in [2^{-c_aR(r)}r,r]. If P(t)>=K^{-1}P(r) for all these t, we stop. Otherwise let r' be the largest t with P(t)<K^{-1}P(r).
Then R(r')>=(K/2)R(r) and q(r')<=2C_a/R(r)+q(r)/2. So R increases, q stays below (4C_a+1)/j<=1/A_min, and the step can be repeated with r'. Suppose that this never stops: r=r_0>r_1>.... Then u(r_i)>=2^{-i}u(r_0), and r_i<=2^{-4}r_{i-1} because P(t/2)>=C_1^{-1}P(t). So u(r_i)>=(r_i/r_0)^{1/4}u(r_0). But (G1') gives u(t)<=C_nu t^{1/2} for t<1: a contradiction. When the procedure stops, rescale so that r=1, P(1)=1. []

## 4. A place where the energy density is almost minimal; flatness
Let nu_j, A_j be as in Lemma 3.2; j is large in each statement below. For x in supp nu_j and real t in [2^{-c_aA_j/2},1/A_j] we have e_j(x,t)<=C: indeed P#(t)<=2C_a+(2^{-c_aA_j}/t)^2A_j<=C, t^2T(t)<=C, and (1.1) with R=A_jt gives |F(x,t)|<=C[A_j/R+C_a/R+RA_j+C_a/t]<=C/t, because RA_j=A_j^2t<=1/t. So for these scales Lemma 2.1 says
(4.1) Theta_x(rho')>=Theta_x(rho)+int_rho^{rho'}def_x(t)dt/t-C (rho<=rho'<=2rho), def_x>=-C, and cA_j<=Theta_x<=CA_j.
**Lemma 4.1.** Let L_j=[A_j^{1/2}] (integer part). After replacing nu_j by a rescaled measure (another base point and another unit of length; h_j(1)=1) we have, with constants C that depend only on n, d, C_0,
(4.2) 1/C<=P_j(t)<=C, A_j/C<=u_j(t)<=CA_j, e_j(x,t)<=C for x in supp nu_j and t in [2^{-2L_j},A_j^{1/4}/C];
(4.3) |Theta_y(t)-Theta_{y'}(t')|<=CA_j^{3/4} for y, y' in supp nu_j cap B(0,1) and t, t' in [2^{-L_j},1].
*Proof.* Put eta=A_j^{-1/4}. Start with x_0=0 and r_0, the largest dyadic number <=1/A_j. If there are y in supp nu_j cap B(x_i,eta r_i) and a dyadic t in [2^{-3L_j}r_i,eta r_i] with Theta_y(t)<(1-eta)Theta_{x_i}(r_i), put x_{i+1}=y, r_{i+1}=t. By cA_j<=Theta<=CA_j there are at most C/eta steps, and they use at most C L_j/eta<=CA_j^{3/4}<=c_aA_j/8 scales. So all scales stay in the range of (4.1).
At the end we have x=x_i, r=r_i with Theta_y(t)>=(1-eta)Theta_x(r) for all y in supp nu_j cap B(x,eta r) and dyadic t in [2^{-3L_j}r,eta r]. For an upper bound let l=1-4eta. If |y-x|<=eta r, then psi(|z-y|/(lr))<=psi(|z-x|/r) for all z (if |z-y|<=lr/4, then |z-x|<=r/4; otherwise |z-x|<=|z-y|+eta r<=|z-y|/l). So Theta_y(lr)<=l^{1-n}Theta_x(r), and by (4.1), used at most 3L_j+1 times, Theta_y(t)<=Theta_y(lr)+CL_j<=(1+C eta)Theta_x(r)+CL_j.
Both bounds together give (4.3), also for real t by (4.1), if we take x as the new base point and the dyadic number next to eta r as the new unit. (4.2) follows from (3.1). []
From now on nu_j is as in Lemma 4.1. We write [y,t]nu_j=h_j(t)^{-1}nu_j(y+t.) for the rescaled measures.
**Lemma 4.2 (flatness).** Let y_j in supp nu_j cap B(0,1/2) and t_j dyadic with L_j+log2t_j->oo and log2(1/t_j)->oo. Then for a subsequence [y_j,t_j]nu_j converges weakly to a measure mu, supp mu=W is an (n-1)-dimensional linear subspace, and for every fixed rho>0
(4.4) u_j(t_j)^{-1}p_{j,rho t_j}(y_j+t_j.)[y_j,t_j]nu_j -> cH^{n-1}|_W weakly, c>0 a constant.
*Proof.* Let nu'_j=[y_j,t_j]nu_j, with the functions u'_j, T'_j, ... . By (4.2) P'_j<=C, u'_j(1)>=cA_j and t^2T'_j(t)<=C for t in [1/R_j,R_j], R_j->oo. So the proof of Lemma 2.2 (i), (ii) of [D1] applies (it does not use that s is not an integer): for a subsequence nu'_j->mu, u'_j(1)^{-1}tau'_{j,1}nu'_j->tau mu, and (mu,tau) belongs to the class S of [D1], Section 2, s=n. Moreover (p'_{j,rho}-p'_{j,1})/u'_j(1)->0 uniformly on the support for every fixed rho.
By (4.3) the functions rho^{1-n}int psi(|y-x|/rho)tr tau dmu(y) of x in supp mu and rho>0 are equal to one constant (every x in supp mu is a limit of points of supp nu'_j, which correspond to points of supp nu_j cap B(0,1)). As in Lemma 2.1, now without error terms, int DX:tau dmu=0 for X=psi(|y-x|/rho)(y-x) gives
0=rho d/drho[rho^{1-n}int psi(|y-x|/rho)tr tau dmu]=rho^{1-n}int beta(|y-x|/rho)^2[tr tau-(n-1)y^.tau y^]dmu.
Here [...]>=0 mu-almost everywhere, by (2.1) of [D1]. So for mu-almost every y, for all x in a countable dense subset of supp mu, and then for all x in supp mu, y-x is an eigenvector of tau(y) for the eigenvalue (n-1)^{-1}tr tau(y), or 0. The eigenspace has dimension <=n-1, since tau>=0. So supp mu lies in a linear subspace W of dimension <=n-1 (0 in supp mu).
By (4.2) mu(B(0,r))>=cr^{n-1} for r>=1, and mu(B(x,r)) is comparable to r^{n-1} for all r; so dim W=n-1, and tau=(n-1)^{-1}(tr tau)P_W almost everywhere. Now int DX:tau dmu=0 says that (tr tau)mu is invariant under translations of W. So (tr tau)mu=cH^{n-1}|_W, c>0, and supp mu=W because a_0<=tr tau<=A_0. []
*Consequences.* For every eps>0 there are omega=omega(eps) and j(eps) such that for j>=j(eps), y in supp nu_j cap B(0,1/2) and dyadic t in [2^{-L_j+omega},2^{-omega}] the sets supp nu_j cap B(y,t) and (y+W) cap B(y,t) have Hausdorff distance <=eps t, for some linear W=W(y,t) of dimension n-1. Moreover nu_j(B(y,t)) is comparable to t^{n-1}.

## 5. The mean value property at every point of the support
Let kappa>=0 be smooth on [0,oo), kappa=1 on [0,1/2], kappa=0 on [1,oo); kappa_rho(q)=rho^{1-n}kappa(q/rho), and kappa'_rho=int_1^2kappa_{theta rho}dtheta/theta.
**Lemma 5.1.** Let x in supp nu_j cap B(0,1/2), rho_1 in [2^{-L_j/2},1/16] dyadic, e a unit vector, w(y)=e.(y-x), M=sup{|w(y)|: y in supp nu_j cap B(x,16rho_1)}. For j>=j_0
(5.1) |int w p_{rho_1}kappa'_{rho_1}(|y-x|)dnu_j(y)|<=C(M A_j^{3/4}+rho_1), whereas int p_{rho_1}kappa'_{rho_1}(|y-x|)dnu_j>=cA_j.
*Proof.* We write nu for nu_j and omit j. All scales below are in [2^{-L},1], where P<=C, e(x,.)<=C. Let 2^{-L}<=rho<=rho_1 be real, q=|y-x|, M_rho=sup{|w|: supp nu cap B(x,8rho)}.
*(a) The test field.* Let Psi'(q)=q^{2-n}int_0^q(kappa_{2rho}-kappa_rho)(s)s^{n-2}ds, Psi(q)=-int_q^oo Psi'. Since int_0^oo kappa_rho(s)s^{n-2}ds does not depend on rho, Psi=0 for q>=2rho. So Psi''+(n-2)Psi'/q=kappa_{2rho}-kappa_rho (the Laplace operator of R^{n-1} on radial functions), and Psi=c+c'q^2 for q<=rho/2. Hence Phi(y)=Psi(|y-x|) is smooth, supp Phi in B(x,2rho), |D^iPhi|<=C rho^{3-n-i} for 0<=i<=4, and
omega:=Psi''-Psi'/q vanishes outside {rho/2<=q<=2rho}, |omega|<=C rho^{1-n}.
*(b) The identity.* Consider X=w grad Phi and X_2=Phi e. With w=w(y), w'=w(z), and so on,
K(y-z).[X(y)-X(z)-X_2(y)+X_2(z)]=k(y,z){(1/2)(w+w')(y-z).(grad Phi-grad Phi')+(w-w')[(1/2)(y-z).(grad Phi+grad Phi')-(Phi-Phi')]}.
For |y-z|<=rho the second term is at most CM_rho k|y-z|^3rho^{-n}, and in the first one we may replace the expression by (1/2)(y-z)^T(wD^2Phi+w'D^2Phi')(y-z) with an error of the same kind. As int_{|y-z|<=rho}k|y-z|^3dnu(z)<=C sum_{t<=rho}tP(t)<=C rho, these errors contribute at most CM_rho rho^{1-n}h(rho)<=CM_rho.
The pairs with |y-z|>rho and the exterior integral of X contribute at most CM_rho, the exterior integral of X_2 at most C rho(rho^2T(rho))P(rho)<=C rho, and |F(x,rho)|<=C/rho gives |F.int X dnu|<=CM_rho, |F.int X_2dnu|<=C rho. Since L_{x,rho}(X-X_2)=F.int(X-X_2)dnu,
(5.2) |int w D^2Phi:tau_rho dnu|<=C(M_rho+rho).
Let y^=(y-x)/q. As y^.tau_rho y^=p_rho/(n-1)-delta_rho, we have D^2Phi:tau_rho=Psi''y^.tau_rho y^+(Psi'/q)(p_rho-y^.tau_rho y^)=(n-1)^{-1}p_rho(kappa_{2rho}-kappa_rho)-omega delta_rho. So
(5.3) |int w p_rho(kappa_{2rho}-kappa_rho)dnu|<=(n-1)|int w omega delta_rhodnu|+C(M_rho+rho).
*(c) The term with delta_rho.* Put M'=max(M_rho,rho/A). We claim
(5.4) |int w omega delta_rho dnu|<=CM' sum_{i=0,1,2}(def_x(2^i rho)+C log A).
Let omega_0=rho^{1-n}sum_{i=0,1,2}beta(q/(2^i rho))^2; so omega_0>=c rho^{1-n} on {rho/2<=q<=2rho}, and |omega|<=(C_2/2)omega_0 for some C_2. Take b with b^2=C_2M'omega_0+-w omega on supp nu; since |w|<=M' there, b^2>=C_2M'omega_0/2. Writing b=omega_0^{1/2}(C_2M'+-w omega/omega_0)^{1/2} we see that on supp nu
|b(y)-b(z)|^2<=C rho^{1-n}(M'|y-z|^2rho^{-2}+|w(y)-w(z)|^2/M'). In (1.3), with r=rho, the first term contributes at most CM'P#(rho)P(rho)<=CM'. For the second one, |w(y)-w(z)|<=min(2M',|y-z|):
the pairs with M'<=|y-z|<=16rho contribute at most C sum_{M'<=t<=16rho}M'P(t)P(rho)<=CM'log A, and those with |y-z|<=M' at most C(M')^{-1}sum_{t<=M'}t^2P(t)<=CM'. So int b^2delta_rhodnu>=-CM'log A for both signs, that is, |int w omega delta_rhodnu|<=C_2M'int omega_0delta_rhodnu+CM'log A. Since |delta_{2^i rho}-delta_rho|<=C, (5.4) follows. Note def_x+C>=0.
*(d) Summation.* Let a(rho)=int w p_rho kappa_rho(|y-x|)dnu. As |p_{2rho}-p_rho|<=C, (5.3) and (5.4) give
|a(2rho)-a(rho)|<=CM'sum_{i=0,1,2}(def_x(2^i rho)+C log A)+C rho.
Here M'<=M+rho_1/A. Sum over rho=2^{-l}theta rho_1, 1<=l<=N_1=[L/4], and take the mean over theta in [1,2] with dtheta/theta. The sum of the def-terms becomes at most 3 int(def_x(t)+C)dt/t over an interval in [2^{-L},8rho_1], and by (4.1), (4.3) this is at most CA^{3/4}+CL. So
|int_1^2a(theta rho_1)dtheta/theta|<=int_1^2|a(2^{-N_1}theta rho_1)|dtheta/theta+C(M+rho_1/A)(A^{3/4}+L log A)+C rho_1<=C(MA^{3/4}+rho_1),
because |a(rho)|<=C rho A for all rho, and A2^{-L/4}<=1. Finally replace p_{theta rho_1} by p_{rho_1}; the error is at most CM. []

**Corollary 5.2.** For x, rho_1 as in Lemma 5.1 and an affine function v: R^d->R^N with |Dv|<=1 let Av(x) be the mean value of v with respect to the measure p_{rho_1}kappa'_{rho_1}(|y-x|)dnu_j(y). Then
(5.5) |v(x)-Av(x)|<=C(A_j^{-1/4}sup{|v(y)-v(x)|: y in supp nu_j cap B(x,16rho_1)}+rho_1/A_j).

## 6. The normal stress: a lower bound and an upper bound
**Lemma 6.1.** There is c_N=c_N(n,d,C_0)>0 with
int int_{B(x,r)^2}|v(y)-v(z)|^2k(y,z)dnu dnu>=c_NP(r)h(r)
for every nu != 0 with (G2) and u(r)<oo, x in supp nu, r>0, and every affine (n-1)-plane W; here v(y) in R^{d-n+1} is the component of y-W orthogonal to W.
*Proof.* Let x=0, r=1, h(1)=1=P(1), and let delta be the double integral, delta<1. Let c_1 in (0,1) be a small constant. Suppose that P(t)<c_1 for some dyadic t<1, and let t_5 be the largest such t. So P>=c_1 on [2t_5,1].
Let G be the set of y in supp nu cap B(0,1/2) with int_{B(0,1)}|v(y)-v(z)|^2k(y,z)dnu(z)<=delta^{1/2}; nu(B(0,1/2) minus G)<=delta^{1/2}. Let y in G, y' in supp nu cap B(0,1/2), t=|y-y'|>=2t_5, |v(y)-v(y')|=at, 0<a<=1. The ball B(y',at/4) lies in B(0,1), its mass is >=ca^{C}h(t) by doubling, and |v(z)-v(y)|>=at/2, |z-y|<=2t in it. So delta^{1/2}>=ca^{C+2}t^{1-n}h(t)>=ca^{C+2}c_1.
If delta<=delta_0(c_1), this gives a<=1/2. So |pr_W(y-y')|>=|y-y'|/2 for y, y' in G with |y-y'|>=2t_5. A maximal subset of G with mutual distances >=2t_5 has at most Ct_5^{1-n} points, and nu(G)<=Ct_5^{1-n}h(2t_5)<=CP(t_5)<=Cc_1. But nu(G)>=c-delta^{1/2}. This is a contradiction if c_1 is small and delta<=delta_0(c_1).
So, for this c_1, if delta<=delta_0(c_1) then P(t)>=c_1 for all dyadic t<=1, that is, u(1)=oo. This was excluded; hence delta>=delta_0(c_1)=:c_N. []

For a measure nu as in Lemma 4.1 and y in supp nu cap B(0,1/2), 0<t<=1 let
H(y,t)=inf_W(t^{-2}h(t)^{-1}int_{B(y,t)}dist(z,W)^2dnu(z))^{1/2}, W over the affine (n-1)-planes; the infimum is attained.
**Lemma 6.2.** For nu=nu_j as in Lemma 4.1, y in supp nu cap B(0,1/2) and dyadic t in [2^{-L_j},1]: c_N'<=A_jH(y,t)^2+H(y,t), with c_N'=c_N'(n,d,C_0)>0.
*Proof.* Let W be optimal and v as above, zeta a cut-off function with zeta=1 on B(y,t/4), zeta=0 off B(y,t/2), |D zeta|<=C/t. Use the equation L_{y,t}(X)=F(y,t).int X dnu with X=v zeta^2 (v is identified with a vector in W^perp). In B(y,t)^2 we have K(z-z').(v zeta^2-v'zeta'^2)=k(v-v').(v zeta^2-v'zeta'^2)=k[|v zeta-v'zeta'|^2-v.v'(zeta-zeta')^2]. All other pairs, the exterior integral and F.int X dnu contribute at most
C(t^{-n}h(t)+tT(t)+|F(y,t)|)int_{B(y,t)}|v|dnu<=Ct^{-1}int_{B(y,t)}|v|dnu<=CH(y,t)h(t), because |F(y,t)|<=C/t, t^2T(t)<=C, P(t)<=C. So
1/2 int int_{B(y,t/4)^2}k|v-v'|^2dnu dnu<=int int_{B(y,t)^2}k|v|^2(zeta-zeta')^2dnu dnu+CH(y,t)h(t)<=Ct^{-2}u(t)int_{B(y,t)}|v|^2dnu+CH(y,t)h(t)<=C(A_jH(y,t)^2+H(y,t))h(t).
By Lemma 6.1 the left side is at least cP(t/4)h(t/4)>=ch(t). []

## 7. Decay of the heights; the energy of the small scales is controlled
**Lemma 7.1.** There are I_0, j_0 in N such that for j>=j_0, y in supp nu_j cap B(0,1/4) and dyadic t in [2^{-L_j/4},2^{-2I_0}], with I=I(t) defined by 2^It=2^{-I_0},
H(y,t/2)<=(1/2)max(sup_{0<=i<=I}2^{-i/2}H(y,2^it), 2^{-I/2}, A_j^{-3/4}).
*Proof.* Otherwise there are for every l (I_0=l) an index j=j_l as large as we like and y_l, t_l, for which this fails; let S_l be the maximum on the right side, so S_l<2H(y_l,t_l/2). As 2^{I_l}t_l=2^{-l}->0 and L_j+log2t_l->oo, Lemma 4.2 shows that H(y_l,t)->0 uniformly for t in [t_l/2,2^{-l}]; in particular S_l->0. Moreover I_l>=l. Let nu'_l=[y_l,t_l]nu_j with j=j_l; we write H'(2^i)=H(y_l,2^it_l)<=2^{i/2}S_l for 0<=i<=I_l.
*(a) Heights.* Let W_i be an optimal plane for H'(2^i), W=W_0, v_l(x) in R^{d-n+1} the component of x-W orthogonal to W, V_l=v_l/S_l. By Lemma 4.2 supp nu'_l is close to an (n-1)-plane, in the sense of the Hausdorff distance, in each ball B(0,2^i), i fixed; so (5.2) of [D1] holds here, and as in (5.3) of [D1]
(7.1) int_{B(0,2^i)}|V_l|^2dnu'_l<=C8^ih'_l(2^i) for every fixed i>=0 and l>=l(i).
*(b) Bounds.* Let rho_1 be a fixed dyadic number and x in supp nu'_l, |x|<=rho. Corollary 5.2, applied to v_l at the scale rho_1t_l, and S_l>=A_j^{-3/4} give
(7.2) |V_l(x)-AV_l(x)|<=CA_j^{-1/4}(sup{|V_l|: supp nu'_l cap B(x,16rho_1)}+rho_1), l>=l(rho,rho_1),
where AV_l(x) is the mean value of V_l with respect to the measure p kappa'_{rho_1}(|y-x|)dnu'_l(y), p the (rescaled) function p_{rho_1}, which is comparable to a constant. By (7.1) |AV_l(x)|<=C(rho,rho_1). Let m(rho)=sup{|V_l|: supp nu'_l cap B(0,rho)}. With rho_1=1/16: m(rho)<=C_rho+CA_j^{-1/4}m(rho+1). Since m(rho)<=C(1+rho)S_l^{-1}<=C(1+rho)A_j^{3/4}, three applications give m(rho)<=C_rho for l>=l(rho).
*(c) Limit.* Now (7.2) reads V_l=AV_l+o(1) uniformly on bounded sets, for every fixed rho_1. The function kappa'_{rho_1}(|y-x|) is Lipschitz in x; so |AV_l(x)-AV_l(x')|<=C(rho,rho_1)|x-x'| for x, x' in supp nu'_l cap B(0,rho). So the V_l are asymptotically equicontinuous. By Lemma 4.2 we may assume that nu'_l->mu, supp mu=W_*, that W->W_*, and that there is a continuous function V: W_*->R^{d-n+1} with V_l(x_l)->V(x) whenever x_l in supp nu'_l, x_l->x, uniformly on bounded sets. By (4.4), V(x) is the mean value of V over W_* with respect to the weight kappa'_{rho_1}(|y-x|)dH^{n-1}(y), for all x in W_* and all dyadic rho_1>0. (If phi is a test function, subtract phi from its mean values, divide by rho_1^2 and let rho_1->0: int V Laplace(phi)=0.)
So V is harmonic. By (7.1) V grows at most like |x|^{3/2}, so V is affine. Let W'={x: v_l(x)=S_lV(pr_{W_*}x)}, an (n-1)-plane. Then dist(x,W')<=S_l|V_l(x)-V(pr_{W_*}x)|=o(S_l) uniformly for x in supp nu'_l cap B(0,1/2). So H(y_l,t_l/2)=o(S_l), a contradiction. []

**Proposition 7.2.** There is A_0=A_0(n,d,C_0) with u(r)<=A_0max(P(r),r^2T(r)) for all nu in M(k0), 0<=k0<=1/2, and dyadic r>0. Consequently there is A_1=A_1(n,d,C_0) with u(r)<=A_1r^2T(r).
*Proof.* Suppose the first claim is false. (If the constants depended on k0 only, we could take k0=1/2, since M(k0) is contained in M(1/2).) Take nu_j as in Lemmas 3.2, 4.1, and I_0, j_0 as in Lemma 7.1. For dyadic t<=2^{-2I_0} let H^(t)=max(sup_{0<=i<=I(t)}2^{-i/2}H(0,2^it),2^{-I(t)/2})<=1. By Lemma 7.1 H^(t/2)<=max(2^{-1/2}H^(t),A_j^{-3/4}) for t>=2^{-L_j/4}. After N>=2log2A_j steps, N<=2log2A_j+1, we are at a scale t=2^{-2I_0-N}>=2^{-L_j/4} with H(0,t)<=A_j^{-3/4}.
Lemma 6.2 gives c_N'<=A_jA_j^{-3/2}+A_j^{-3/4}<=2A_j^{-1/2}. This is false for large j. For the second claim note P(r)=r^2E(r)<=2^{n+1}r^2E(2r)<=2^{n+1}r^2T(r). []

## 8. The upper exponent; proof of Theorem 7
**Lemma 8.1.** Lemma 3.1 of [D1] holds for s=n, with "dimension <=n+1". *Proof.* The same; Lemma 2.3 of [D1] is replaced by Proposition 7.2, and dim W_0<=(n+1)/(1-g)<n+2. []
**Lemma 8.2.** There are k_2 in (0,1) and C, depending only on n, d, C_0, with h(r')<=C(r'/r)^{n+1-k_2}h(r) for 0<r<r', nu in M(1/2).
*Proof.* Let b_N be the supremum of log2[h(2^{k+N})/h(2^k)] over k in Z and nu in M(1/2), b^*=lim b_N/N=inf b_N/N. The counting argument in the proof of Lemma 3.2 of [D1] shows b^*<=n+1. Suppose b^*=n+1. Then for every eps in (0,1/8)
(8.1) E(2^lt)<=2^{eps l+C_eps}E(t) for l>=0, t>0.
*Step 1 (windows).* For every eps and N there are nu in M(1/2) and N_*>=N with
(8.2) E(2^{N_*})>=(1/2)2^{-eps N_*}E(1), T(2^{N_*})<=C_eps E(2^{N_*}).
Take nu with log2[h(2^N)/h(1)]>=(n+1)N-1, so that E(2^N)>=E(1)/2, and let 2^{N_*} be a dyadic number t>=2^N for which E(t)t^{eps} is maximal (E(t)<=C_nu t^{-1/2} for t>=1). For t>2^{N_*} E(t)<=E(2^{N_*})(2^{N_*}/t)^{eps}; this gives the bound for T, and the first claim is clear.
From (8.1), (8.2): E(2^{i'})>=2^{-2eps N_*-2C_eps-1}E(2^i) for 0<=i<=i'<=N_*. With Proposition 7.2, u(1)<=A_1T(1)<=A_1(N_*+C_eps)max_{i<=N_*}E(2^i), so
(8.3) u(1)<=C'_eps N_*2^{2eps N_*-2i}P(2^i) for all 0<=i<=N_*.
*Step 2 (good scales).* Let 0<delta<1/4. There are G=G(delta), eps(delta)>0 such that for eps<=eps(delta) and N_*>=N(delta) at least (1-delta)N_* of the numbers i in [1,N_*] are good, that is, E(2^{i'})<=G2^{(i-i')/2}E(2^i) for 0<=i'<=i.
Let F_i=log2E(2^i)+i/2, F*_i=max_{i'<=i}F_{i'}. Take eps'=delta/16 and l with C_{eps'}<=l delta/16, and divide [0,N_*] into blocks of length l. By (8.1) F* increases by at most (1/2+delta/8)l in a block, and by (8.2) it increases by at least (1/2-eps)N_*-1 altogether. So the blocks in which F* increases have the total length >=(1-delta)N_*. In such a block F_{i*}=F*_{i*} for some i*, and by doubling F_i>=F*_i-Cl for all i in the block. So all these i are good, with G=2^{Cl}.
*Step 3 (a limit measure).* Let eps_M->0 and let N_M->oo so fast that for (nu^{(M)},N_*) from Step 1 with eps=eps_M, N=N_M we have C'_{eps_M}N_*2^{-2eps_MN_*}->0 and C_{eps_M}/N_*->0. If i is good, i>=2eps_MN_* and K>=0, then by (8.3)
u(2^{i-K})<=u(1)+sum_{1<=i'<=i-K}4^{i'}E(2^{i'})<=(o(1)+CG2^{-3K/2})P(2^i), where o(1) tends to 0 as M->oo, uniformly in i and K.
Let P be a weak limit of (1/N_*)sum_{1<=i<=N_*}delta_{[0,2^i]nu^{(M)}} on the compact set H_1 of [D2], proof of Lemma 1.1(b). By (8.2) and b^*=n+1 P is S-invariant with int l dP=n+1. The estimate (3.2) of [D1] holds here with 2eps_M in place of eps; so the counting argument shows again that the proportion of bad scales tends to 0, and as in [D2], (1.2): P-almost surely lambda=gH^{n+1}|_W, dim W=n+1, g bounded.
Let G_M be the set of the measures [0,2^i]nu^{(M)}, where i>=2eps_MN_* is good for delta=1/4, and let Kc be the set of all limits of sequences of elements of G_M, M->oo. Kc is compact and P(Kc)>=1/2. So we can fix lambda in Kc with the properties (1.2) of [D2]. It is the limit of measures nu_j of the class with h_j(1) comparable to 1 and, by the choice of i and by (8.1),
(8.4) u_j(2^{-K})<=C2^{-3K/2}+o(1) (j->oo) for every K>=0, E_j(t)<=Ct^{1/8} for t>=1.
*Step 4.* Now parts (c) and (d) of the proof of Lemma 1.1 of [D2] can be repeated for this lambda. There (1.1') of [D2] (which came from (L)) was used only for the bound u_j(1)<=C and for the smallness of u_j(delta) as delta->0, uniformly for large j; both follow from (8.4). The contradiction obtained there shows b^*<n+1. []
**Proof of Theorem 7.** By Lemma 8.2 T(r)<=CE(r), and by Proposition 7.2 u(r)<=A_1r^2T(r)<=CP(r) for all dyadic r. So u(r/2)=u(r)-P(r)<=(1-1/C)u(r), and P(2^{-N}r)<=u(2^{-N}r)<=C(1-1/C)^NP(r). This is the left inequality; the right one is Lemma 8.2. []

## 9. Proof of Theorems 6* and 5*
**Theorem 6*.** By Theorem 7 the measure nu satisfies (L) with constants that depend only on n, d, C_0. So Theorem 6 of [D2] gives the claim. []
**Theorem 5*.** Let mu be finite, non-atomic, with (G2) up to r_0, R_mu bounded and limsup_{r->0}D(r)>0 (for mu=H^n|_E see [D2], Section 6). By the boundedness mu(B(x,r))<=Lambda r^n for all balls. We go through Sections 2, 3, 4, 6 of [D2] without (L).
*(i)* By Theorem 7 all results of [D2], Sections 1 and 2, hold for the class M(k0) in place of M_int(k0); K_int is now the set of all weak limits of normalized measures nu_j in M(1/2), 0 in supp nu_j, and the constants depend only on n, d, C_0.
*(ii)* Let D(r_j)>=eps_0>0 and let nu be a weak limit of the measures h(r_j)^{-1}mu(y_j+r_j.), r_j->0. For the rescaled measures the energy of the scales <=delta is at most C sum_{t<=delta}(Lambda/D(r_j))t<=C(Lambda/eps_0)delta by (G1), and the tails are at most C(Lambda/eps_0)/R. So the bilinear form converges, and if the errors o(y_j,rho r_j) of [D2], Section 3, tend to 0 for every fixed rho>=1, then nu is reflectionless, with (G1) and (G2) for all radii; that is, nu in M(0).
*(iii)* Lemma 3.1 of [D2]: part (i) is unchanged. In part (ii) the constants may depend on mu and eps_0. By (ii) above the limits of rescaled measures belong to K_int; the bounds for energies and tails in the proof follow from (G1) with constants depending on Lambda/eps_0; and the strong convergence in (e) uses h_j(delta) only for fixed delta and j->oo, where it is bounded below by the corresponding quantity of the limit, for which Theorem 7 holds.
*(iv)* Lemma 4.1 of [D2] uses only (G2) and D<=C Lambda. In Section 6 of [D2] (L) is used only through Theorem 6 for the blow-up limit in Step 0 (here Theorem 6*) and through Lemma 3.1. All other steps are unchanged. []

## 10. Remarks, ledger, literature
**10.1** For AD-regular mu Theorem 5* is the qualitative form of the theorem of the preprint DOI 10.83295/x64v-efgw (bounded n-Riesz transform implies rectifiability in every codimension). Here the lower density bound is replaced by (G2): balls of the same small radius with centres in E have comparable mass. That preprint is not used. For sets E without (G2) the problem N050 stays open (min(n,d-n)>=15, d>=60, by this project).
**10.2** The case n=1 is not treated (n-1=0; for n=1 the result is known without any extra condition, by curvature methods).
**10.3** Where the heights of size A^{-1/2} come from: a membrane with the tension A whose own small scale structure pushes with the strength 1 in the normal direction. A sheet that splits into several sheets costs energy density; Section 4 chooses a place where no splitting occurs during A^{1/2} scales, and log A scales are enough for the decay of the heights from 1 to A^{-3/4}.
**Ledger.** Lemmas 2.1, 3.1, 3.2, 4.1, 4.2, 5.1, 6.1, 6.2, 7.1, Proposition 7.2, Lemmas 8.1, 8.2, Theorem 7 [proved]. Theorem 6* [proved, with [D2]]. Theorem 5* [proved, with [D2] and the two theorems quoted there: Edelen-Naber-Valtorta, Azzam-Tolsa]. Not claimed: anything for sets without (G2); quantitative bounds.
**Literature.** Monotonicity formula and mean value property for coordinate functions: standard for stationary varifolds (Allard 1972); here they are derived for the measure nu itself with error terms O(1/A) for each scale. The choice of a place with almost minimal density is the usual "density pinching". Preprint DOI 10.83295/x64v-efgw (AD-regular case), F. Nazarov, X. Tolsa, A. Volberg, Acta Math. 213 (2014) and Publ. Mat. 58 (2014) (n=d-1). Verdict: Theorems 5*, 7: NEW AS FAR AS WE CAN TELL.
**Steps an auditor should attack first.** 1. (1.2): the size of the force constant F(x,r) (it must be O(P/r), not O(u/r)). 2. Lemma 3.1: the bootstrap (C_a does not depend on B_a). 3. Lemma 3.2: the procedure stops. 4. Lemma 4.1: number of steps against the length of the range. 5. Lemma 5.1(c): the square root b on supp nu, the pairs with |y-z|>=M' (the factor log A). 6. Lemma 7.1(b): the bound for m(rho) and the role of S_l>=A^{-3/4}. 7. Lemma 6.1. 8. Lemma 8.2, Steps 1-3 (windows that end where the tail is controlled). 9. Section 9(iii).
