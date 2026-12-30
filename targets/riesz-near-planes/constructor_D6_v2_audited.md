Curated by Paata Ivanisvili

# Riesz transforms: an exact symmetrization formula for all s, and a reduction of N045 and N050 to zero fields with a density maximum (constructor D, part 6, main text, VERSION 2)

30 December 2026. **Version 2 replaces constructor_D6_main.md (md5 1c4d26bd...); changes: Section 7.** Proved statements of the working text constructor_D6.md. K(z)=z|z|^{-s-1} on R^d, 1<s<d unless stated otherwise. [D1], [D5]: parts 1 and 5 of this constructor; [C]: riesz-all-dimensions-3/constructor_C.md.

## Ledger
| Statement | Status |
|---|---|
| Theorem A (symmetrization formula, every real s>0) | [proved]; checked numerically (code_D/hyperbolic_check.py) |
| Lemma B1, B2 (Gaussian density maximum, outer field) | [proved] |
| Theorem B (dilation invariant zero fields with maximal density at the vertex are flat) | [proved] |
| Theorem C (it is enough to treat zero fields with a density maximum) | [proved], uses [D5], Lemma 4.1 and Theorem 17 |
| Theorem D (laws without light places) | [proved], conditional on (L') |
| property (Z) (zero fields with a density maximum are flat) | [OPEN] |
| inequality (M*) for ALL measures with a density maximum | [FALSE] for integers s>=30, d-s>=30 (hostile audit, numerical); not decided for small s or d-s |
| the same inequality with the trace | [FALSE] for s=2,...,d-1 and near these values (constructor E, Theorem X, proved) |
Not claimed: N041, N045, N050.

## 1. The symmetrization formula
For x,y in R^d and w=u+iv in the hyperbolic plane H={v>0} (metric |dw|/v, area dA=du dv/v^2) let N_w(x,y)=|ux-y|^2/v+v|x|^2 and A^2=|x|^2|y|^2-(x.y)^2. Let 𝒟={0<u<1, |w-1/2|>1/2} be the ideal triangle with vertices 0, 1, oo.
> **Theorem A.** Let s>0 be real, d>=1, and let 0, x, y be three different points of R^d. Then
> (1.1) K(x).K(x-y)+K(y).K(y-x)+K(x).K(y) = (1/(2 s c_s)) int_𝒟 [4s(s+1)A^2N_w^{-s-2}-s(s-1)N_w^{-s}]dA(w), c_s=int_0^oo(t+1/t)^{-s-1}dt/t.

*Proof.* Put a=|x|^2, b=x.y, c=|y|^2. Then N=(a|w|^2-2bu+c)/v>0 on the closure of 𝒟 in H: N=0 would mean ux=y, x=0. With Delta=v^2(d_u^2+d_v^2) and |grad f|^2=v^2(f_u^2+f_v^2) one computes Delta N=2N and |grad N|^2=N^2-4(ac-b^2)=N^2-4A^2. (Check: N_u=2(au-b)/v, N_v=a-(au^2-2bu+c)/v^2.) Hence
(1.2) Delta N^{-s}=-sN^{-s-1}2N+s(s+1)N^{-s-2}(N^2-4A^2)=s(s-1)N^{-s}-4s(s+1)A^2N^{-s-2}.
*Flux through the side u=1.* The outer normal derivative times the length element is d_uN^{-s}dv. On u=1, N=|x-y|^2/v+v|x|^2 and N_u=2(a-b)/v=2x.(x-y)/v. So int_0^oo d_uN^{-s}dv=-2s x.(x-y)int_0^oo N^{-s-1}dv/v=-2s c_s x.(x-y)(|x||x-y|)^{-s-1}=-2s c_sK(x).K(x-y) (substitute v=t|x-y|/|x|).
*Flux through the side u=0.* The outer normal is -d_u, N=|y|^2/v+v|x|^2, -N_u=2b/v; in the same way the flux is -2s c_sK(x).K(y).
*Flux through the side |w-1/2|=1/2.* Write |wx-y|^2 for |ux-y|^2+v^2|x|^2, so N_w(x,y)=|wx-y|^2/Im w. The isometry w -> w'=1/(1-w) maps 𝒟 onto itself and this side onto {u'=1}. As w=(w'-1)/w' and Im w=Im w'/|w'|^2, N_w(x,y)=|w'(x-y)-x|^2/Im w'=N_{w'}(x-y,x). By the first case with (x-y,x) instead of (x,y) the flux is -2s c_sK(x-y).K(-y)=-2s c_sK(y).K(y-x).
*Cusps.* On {v=V, 0<u<1} we have N>=V|x|^2 and |N_v|<=C, so the flux is O(V^{-s-1})->0. The other two cusps are treated by the isometry (|x-y|, |y|>0). The divergence theorem on the truncated triangle and (1.2) give (1.1). []

*Remarks.* (i) s=1: the sum equals (4/c_1)A^2 int_𝒟N^{-3}dA>=0 and vanishes only for collinear triples (Menger-Melnikov). For 0<s<1 both terms in (1.1) are >=0. For s>1 the second term is negative and is alone present for collinear triples. (ii) The picture (shapes of triangles as points of the hyperbolic plane, the products K.K as fluxes through the sides of an ideal triangle) was found independently and earlier by constructor E (riesz-all-dimensions-4/log_E.md, entry E13); the formula with constants and the proof are given here.

## 2. Measures with a maximum of the Gaussian density
nu>=0 is a measure on R^d with nu(B(x,r))<=Lambda r^s for all balls; Theta(z,t)=t^{-s/2}int e^{-|x-z|^2/2t}dnu(x), z in R^d, t>0. Suppose
(2.1) Theta(z,t)<=Theta(0,1)=:Theta_0>0 for all z, t.
Let mu=Theta_0^{-1}e^{-|x|^2/2}nu (a probability measure), C its covariance matrix.
> **Lemma B1.** int x dmu=0, 0<=C<=1, tr C=s, Var_mu|x|^2<=2s, and int e^{a|x|^2/2+z.x}dmu<=(1-a)^{-s/2}e^{|z|^2/(2(1-a))} for all a<1, z in R^d.

*Proof.* The last inequality is (2.1) with 1/t=1-a and the centre tz. The other statements are grad_zTheta=0, D_z^2Theta<=0, d_tTheta=0, d_t^2Theta<=0 at (0,1): D^2log Theta=C-1, t d_t log Theta=(1/2)(E|x|^2/t-s), (t d_t)^2log Theta=-E|x|^2/(2t)+Var|x|^2/(4t^2). []
> **Lemma B2 (outer field).** Let C~_tau=tau^{-1}(int y y^Te^{-|y|^2/2tau}dnu)/(int e^{-|y|^2/2tau}dnu) and L=int_1^oo tau^{-3/2}Theta(0,tau)(1-C~_tau)dtau. Then tr(LC)>=int_1^oo tau^{-3/2}(Theta_0-Theta(0,tau))dtau>=0.

*Proof.* C~>=0, 0<=C<=1, tr C=s: tr C(1-C~)>=s-tr C~=-2tau d_tau log Theta(0,tau). So tr(LC)>=-2int_1^oo tau^{-1/2}d_tauTheta(0,tau)dtau; integrate by parts with Theta(0,tau)-Theta_0. []

## 3. Dilation invariant zero fields
*Reflectionless:* nu(B(x,r))<=Lambda r^s and (1/2)∬K(x-y).(psi(x)-psi(y))dnu dnu=0 for all Lipschitz psi: R^d->R^d with compact support and int psi dnu=0 (for |x-y| large the integral is taken as a limit over |y|<T).
> **Theorem B.** Let nu != 0 be reflectionless, nu(rho A)=rho^s nu(A) for all rho>0, and Theta(z,1)<=Theta(0,1) for all z in R^d. Then s is an integer and nu=cH^s|_V for a linear space V.

*Proof.* Theta(rho z,rho^2t)=Theta(z,t), so (2.1) holds and Theta(0,t)=Theta_0 for all t. Write nu=r^{s-1}dr dsigma(omega); int x dmu=0 gives int omega dsigma=0. For eps>=0 let V_eps(x)=lim_T int_{|y|<T}[(|x-y|^2+eps^2)^{(1-s)/2}-(|y|^2+eps^2)^{(1-s)/2}]dnu(y); the limit exists because the term of order |x||y|^{-s} integrates to 0 over spheres. With |z|^{1-s}=c int_0^oo tau^{(1-s)/2}e^{-|z|^2/2tau}dtau/tau, c>0,
(3.1) V_0(x)=c int_0^oo tau^{-1/2}(Theta(x,tau)-Theta_0)dtau<=0.
(Theta is bounded, and Theta(x,tau)-Theta_0=O(1/tau) as tau->oo. Fubini is applied on |y|<T; for T->oo the inner difference is <=C Lambda tau^{s/2} for tau<=|x|^2 and <=C Lambda|x|^2tau^{s/2-1} for tau>=|x|^2, uniformly in T, because the first order term cancels on every sphere.) By homogeneity V_eps(rho x)=rho V_{eps/rho}(x), hence x.grad V_eps(x)=V_eps(x)-eps d_epsV_eps(x) for eps>0. Let phi>=0 be a Lipschitz function of |x| with compact support in (0,oo). The field psi(x)=x phi satisfies int psi dnu=0. For eps>0 the smooth kernel z(|z|^2+eps^2)^{-(s+1)/2} gives
(3.2) (1/2)∬(x-y)(|x-y|^2+eps^2)^{-(s+1)/2}.(psi(x)-psi(y))dnu dnu=-(s-1)^{-1}int phi x.grad V_eps dnu=-(s-1)^{-1}int phi(V_eps-eps d_epsV_eps)dnu.
As eps->0 the left side tends to 0 (dominated convergence with |x-y|^{1-s} near the diagonal). |eps d_epsV_eps(x)-(its value at 0)|<=C int eps^2(|x-y|^2+eps^2)^{-(s+1)/2}dnu(y)+the same at 0<=C Lambda eps, and V_eps->V_0 locally uniformly. So int phi V_0dnu=0, and by (3.1) V_0=0 nu-almost everywhere. Hence Theta(x,tau)=Theta_0 for all tau>0 and nu-almost every x, by continuity for all x in E=supp nu.
*Equality case.* For x in E: int e^{x.y}dmu(y)=e^{|x|^2/2}. E is a cone; put x=rho omega and compare the terms of order rho^2: C omega.omega=|omega|^2. As 0<=C<=1, C omega=omega. So E is contained in V=ker(1-C). Then C=0 on the orthogonal complement of V and s=tr C=dim V. As nu(B(x,r))<=Lambda r^s, nu is absolutely continuous with respect to H^s|_V, so H^s(E)>0. The function z->int e^{z.y}dmu(y)-e^{|z|^2/2} is real analytic on V and vanishes on E, hence on V. So mu is the standard Gaussian measure of V and nu=cH^s|_V. []

*Remark.* The proof is Euler's relation for V_0. No homogeneity of the ball masses is assumed. For general nu the potential is not homogeneous, and a different idea is needed: Section 4.

## 4. A reduction of N045 and N050 to zero fields with a density maximum
*Nice zero field* = reflectionless measure nu != 0 with nu(B(x,r))<=Lambda r^s for all balls and some Lambda<oo.
**Property (Z)_{s,d} [OPEN].** Every nice zero field nu in R^d with (2.1), Theta_nu(z,t)<=Theta_nu(0,1) for all z in R^d, t>0, is flat: nu=cH^s|_V, V an affine s-plane. (For s not an integer: there is no nice zero field with (2.1).)
> **Theorem C (reduction).** Let 1<s<d.
> (a) Let s be not an integer. Then (Z)_{s,d} holds if and only if there is no nice zero field in R^d. If it holds, the answer to N045 for (s,d) is as conjectured: if mu is finite without atoms and R_mu is bounded on L^2(mu), then mu(E)=0 for all E with H^s(E)<oo.
> (b) Let s=n be an integer. If (Z)_{n,d} holds, the answer to N050 for (n,d) is yes. More precisely: if mu is finite without atoms and R_mu is bounded on L^2(mu), then mu restricted to {limsup_{r->0}r^{-n}mu(B(x,r))>0} is n-rectifiable; for mu=H^n|_E, H^n(E)<oo, this set has full measure in E.

*Proof.* Let nu be a nice zero field (constant Lambda). *(1)* Theta_nu<=C Lambda, so Theta_0:=sup Theta_nu is in (0,oo). Take (z_j,t_j) with Theta_nu(z_j,t_j)->Theta_0 and nu_j(A)=t_j^{-s/2}nu(z_j+t_j^{1/2}A). A subsequence converges weakly to a reflectionless nu_oo with the constant Lambda (compactness of this class). By the growth bound Theta_{nu_j}->Theta_{nu_oo} at every (z,t). So Theta_{nu_oo}<=Theta_0=Theta_{nu_oo}(0,1), and nu_oo is a nice zero field with (2.1).
*(2)* Under (Z)_{s,d} nu_oo=cH^s|_V, so s is an integer. This proves the equivalence in (a). Under the assumptions on mu all tangent measures at mu-almost every x are reflectionless with one constant Lambda ([D5], Lemma 4.1), hence 0 if s is not an integer; so the upper s-density is 0 mu-almost everywhere, and mu(E)=0 if H^s(E)<oo.
*(3)* Let s=n. For mu-almost every x with positive upper density there is nu != 0 in Tan_n(mu,x), a nice zero field, and Tan_n(mu,x) is closed under weak limits, dilations and changes of the base point to points of the support (Preiss). As Theta_nu(z_j,t_j)>=Theta_0/2, there is y_j in supp nu with |y_j-z_j|<=C t_j^{1/2}. So the limit of t_j^{-n/2}nu(y_j+t_j^{1/2}.) is a translate of nu_oo and belongs to Tan_n(mu,x). It is flat, so it has comparable ball masses, and [D5], Theorem 17 gives the first statement of (b). The upper n-density of H^n|_E is positive at H^n-almost every point of E. []
*Remarks.* 1. Theorem C is a normalization, not a solution: one may add (2.1) and all its consequences (Lemmas B1, B2) to the equations of a zero field. 2. The same proof works with any density sup_{z,t}t^{-s/2}int phi((x-z)/t^{1/2})dnu(x), phi>=0 with sum_i 2^{is}sup_{2^i<=|x|<=2^{i+1}}phi<oo, and with compact families of such profiles.

## 5. The inequality (M*) for all measures: false in high dimension
For nu with nu(B(x,r))<=Lambda r^s and int x e^{-|x|^2/2}dnu=0 let 𝕀(nu)=∬x (tensor) K(x-y)e^{-|x|^2/2}dnu(x)dnu(y) (for |x-y|<1 symmetrized, for |y|>1 with K(x-y)-K(-y) instead of K(x-y)). For zero fields 𝕀(nu)=0. So the following inequality would imply (Z)_{s,d}:
**(M*)_{s,d}:** *if nu satisfies (2.1) and is not flat, then 𝕀(nu) != 0* (expected in version 1: sum B_ij𝕀_ij>0 with B=1+kappa(1-C), kappa slightly larger than s-1).
**5.1 (M*) is FALSE for (s,d)=(30,60), (40,80) and for all integers s>=30, d-s>=30** [hostile audit EX/n045_D6_audit_hostile.md, Section 5; numerical, two independent evaluations there]. Example: nu_1=H^2 on (Q x {0}) u ({0} x Q) in R^4, Q={a<=|x_1|,|x_2|<=b}, a=0.3, b exp(-b^2/2)=a exp(-a^2/2); nu=15-fold product of nu_1. Theta factorizes, so (2.1) holds for nu; by symmetry 𝕀(nu)=beta 1, and beta<0; mixing with |x|^{-30}dx gives 𝕀=0 for a measure that is not flat. nu is not a zero field.
*Consequence for the sheets.* The implication "(M*) => N045, N050" of version 1 is correct but empty for these pairs. The open range of N050 is d>=60, n>=15, d-n>=15, that of N045 is d>=59, s>14, d-s>14; so (M*) cannot settle these problems for all pairs. For the open pairs with s<30 or d-s<30 it is not decided (constructor S1 searches there: targets/density-maximum-search/log.md); for s<=14 or d-s<=14 both problems are solved already.
**5.2 The trace version** (kappa=0) is false for s=2,...,d-1 and near these values: constructor E, riesz-all-dimensions-4/constructor_E_M.md, Theorem X.
**5.3 Evidence of version 1 [numerical], in retrospect.** Near k-planes the form is positive for kappa slightly above s-1 (k=2,...,80); mixtures of Gaussians (n<=20) and cones over products of spheres (n<=40) gave no violation. These tests did not contain products of many equal factors with a hole at the centre.

## 6. Invariant laws: what the doubling case gives
Notation of [C]: theta(x,r)=r^{-s}nu(B(x,r)) (smoothed), S_rho nu=nu(rho.)/(rho^s theta(0,rho)), tau_y nu=nu(y+.)/theta(y,1). A *law* is a probability P on reflectionless admissible nu with 0 in supp nu, theta(0,1)=1 and
(I1) E[G(S_rho nu)theta(0,rho)^2]=E[G(nu)], (I2) E int G(nu,y)dnu(y)=E int G(tau_y nu,-y)theta(y,1)dnu(y) for G>=0.
By [C], Theorem 4, a law exists if N041(a) fails for (s,d). P is *conservative* if int_0^1theta(0,r)^2dr/r=oo a.s., *dissipative* if int_0^oo theta(0,r)^2dr/r<oo a.s. A pair (x,r), x in supp nu, is a *light place* if theta(x,r)<eps_0 sum_{rho>=r dyadic}(r/rho)theta(x,rho).
(L') For P-almost every nu: if nu has a light place, then int_0^1theta(z,t)^2dt/t<oo for all z in a set of positive nu-measure.
> **Theorem D.** Let P be a law with (L'). Then either P is dissipative, or P conditioned on {int_0^1theta(0,r)^2dr/r=oo} is a conservative law whose measures have no light places (so they are doubling with a constant depending on eps_0 and s only).
*Proof.* (Measurability: (nu,y)->int_0^1theta(y,t)^2dt/t is Borel; "nu has a light place" is an open condition in (nu,x,r) for finite partial sums, so it is a Borel condition on nu.) Let P be a law, T=S_{1/2}. T is invertible (inverse S_2), and by (I1) it is non-singular with sum_{n>=0}theta(0,2^{-n})^2 as the sum of its Radon-Nikodym derivatives. Let Con={nu: int_0^1theta(0,r)^2dr/r=oo}; theta(0,.) changes slowly, so this is sum_{n>=0}theta(0,2^{-n})^2=oo. Con is invariant under all S_rho. By the Hopf decomposition Con is, up to a null set, the conservative part of T and also of T^{-1}; so int_0^oo theta(0,r)^2dr/r<oo almost surely off Con. Suppose P(Con)>0.
*(1) Almost surely on Con nu-almost every point is recurrent.* Let Rec(nu)={y in supp nu: int_0^1theta(y,r)^2dr/r=oo}. For every nu, nu-almost every y in Rec(nu) is a density point: nu(B(y,r) minus Rec(nu))/nu(B(y,r))->0. Apply (I2) with G=1{|y|<n}1_D(nu), D={0 in Rec(nu), 0 is not a density point of Rec(nu)}: the right side is 0, so P(D)=0.
Let N, eps>0 and A={nu in Con: nu(B(0,N) minus Rec(nu))>eps nu(B(0,N))}. If P(A)>0, then by conservativity T^i nu is in A for infinitely many i>=0, for almost every nu in A (Halmos). But T^i nu in A means nu(B(0,2^{-i}N) minus Rec(nu))>eps nu(B(0,2^{-i}N)), which fails for large i, because 0 is a density point. So P(A)=0 for all N, eps, and (1) follows.
*(2) Con is invariant under change of the base point.* By (1) and (I2) (both orders of the pair (0,y)): almost surely, if nu is in Con, then tau_y nu is in Con for nu-almost every y, and if nu is not in Con, then tau_y nu is not in Con for nu-almost every y. So P'=P(.|Con) satisfies (I1) and (I2); it is a conservative law.
*(3)* By (1) and (L') almost no measure of P' has a light place. Without light places theta(x,r/2)>=(eps_0/2)theta(x,r). []
*Consequence.* To prove N041 for non-integer s from (L') one has to exclude two kinds of laws: conservative laws of doubling zero fields, and dissipative laws (cascades). (L') says nothing on the second kind.

## 7. Changes against version 1
1. Theorem C is stated for zero fields (property (Z)); (M*) for all measures is moved to Section 5 and marked false in high dimension. 2. Claim on N050: conditional on (Z)_{n,d} only. 3. Credit to constructor E (Section 1, remark (ii); 5.2). 4. Remarks (ii), (iii) of version 1 after Theorem A, which were not precise, are deleted. 5. The majorant for (3.1) and the measurability in Theorem D are added (hostile audit). Theorems A, B, D and Lemmas B1, B2 are unchanged.
