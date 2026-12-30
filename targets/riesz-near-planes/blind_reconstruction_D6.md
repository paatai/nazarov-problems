Curated by Paata Ivanisvili

# Blind reconstruction of the statements n045_D6 (Theorem A, Lemma B1, Theorem B, Theorem C)

Input read: EX/blind_inputs/n045_D6_blind_statements.md (md5 ea6be57bfde54a27629e95e0aaf6f0fe) and nothing else on this subject.
Started: Wed Dec 30 09:09:05 AM PST 2026 (Pacific time). Level: 1 (no level 2 information was requested or used).

## Verdict table

| statement | verdict | where |
|---|---|---|
| Theorem A | PROVED (numerical test done first: agreement to 1e-11 or better) | Section 1 |
| Lemma B1 | PROVED | Section 2 |
| Theorem B | PROVED | Section 3 |
| Theorem C (a) | PROVED | Section 4 |
| Theorem C (b) | PROVED, using the bracketed fact of the statement file as a black box (see Remark 1 in Section 6) | Section 5 |
| Theorem D | skipped (as told) | - |

## 0. Conventions and tools (used for Theorems B and C)

nu has growth s with constant Lambda: nu(B(x,r))<=Lambda r^s for all x, r>0; 0<s<d (s>1 is never needed). C denotes constants depending on s,d only. Dyadic shells give, for all x and R>=1 (in (0.1a) all R>0),

    int_{|x-y|<=R}|x-y|^{1-s}dnu(y)<=C Lambda R,   int_{|y|>R}|y|^{-s-1}dnu(y)<=C Lambda/R,      (0.1a)
    int_{1<|x-y|<=R}|x-y|^{-s}dnu(y)<=C Lambda(1+log R),   int(1+|x|)^{-s-1}dnu(x)<=C Lambda.    (0.1b)

**Test class.** F(A) = continuous psi with |psi(x)|<=A(1+|x|)^{-s-1} for all x and |psi(x)-psi(y)|<=A|x-y|(1+|x|)^{-s-1} for |x-y|<=1; F = union of the F(A). F contains the Lipschitz functions with compact support and the Schwartz functions.

**The form.** For psi in F with values in R^d put

    J_nu(psi) = (1/2)∬_{|x-y|<=1}K(x-y).(psi(x)-psi(y))dnu(y)dnu(x) + int psi(x).W(x)dnu(x),
    W(x) = int [K(x-y)1_{|x-y|>1} - K(-y)1_{|y|>1}]dnu(y).                                     (0.2)

**Admissible kernels**: a family k_eps (0<eps<1/2) of odd continuous maps R^d->R^d with, for a constant C_0 independent of eps,
 (k1) |k_eps(z)|<=C_0|z|^{-s}, and |k_eps(z)-k_eps(z')|<=C_0|z-z'||z|^{-s-1} if |z-z'|<=|z|/2;
 (k2) k_eps(z)->K(z) for every z≠0 when eps->0;   (k3) |k_eps(z)|<=C_eps(1+|z|)^{-s-1}.
Two examples: the cut-off kernels k_eps(z)=K(z)eta(|z|/eps)(1-eta(eps|z|)), eta Lipschitz, eta=0 on [0,1], eta=1 on [2,oo), 0<=eta<=1; and the heat kernels

    h_eps(z)=c(s)int_eps^{1/eps} z e^{-|z|^2/2tau}tau^{-(s+1)/2}dtau/tau,  c(s)=2^{-(s+1)/2}/Gamma((s+1)/2).   (0.3)

(For (0.3): int_0^oo e^{-|z|^2/2tau}tau^{-a}dtau/tau=Gamma(a)(|z|^2/2)^{-a} with a=(s+1)/2 gives (k2) and |h_eps|<=|K|; the gradient is bounded by C int_0^oo(1+|z|^2/tau)e^{-|z|^2/2tau}tau^{-a}dtau/tau=C'|z|^{-s-1}; (k3) holds since tau<=1/eps.)

**Lemma 1.** Let psi be in F(A). (i) Both integrals in (0.2) converge absolutely, |J_nu(psi)|<=CA Lambda^2. (ii) If int psi dnu=0, then for every admissible family ∬k_eps(x-y).psi(x)dnu(y)dnu(x) converges absolutely and tends to J_nu(psi) as eps->0.
*Proof.* (i) The first integral is <=A int(1+|x|)^{-s-1}int_{|x-y|<=1}|x-y|^{1-s}dnu(y)dnu(x)<=CA Lambda^2. For W: if |y|>2|x|+2, both indicators are 1 and |K(x-y)-K(-y)|<=C|x||y|^{-s-1}; these y contribute <=C Lambda. If |y|<=2|x|+2, then |x-y|<=3|x|+2 and by (0.1b) both terms separately contribute <=C Lambda(1+log(1+|x|)). So |W(x)|<=C Lambda(1+log(1+|x|)), and int|psi||W|dnu<=CA Lambda^2.
(ii) Absolute convergence follows from (k3) and (0.1b). On the symmetric set |x-y|<=1 antisymmetry of k_eps gives (1/2)∬_{|x-y|<=1}k_eps(x-y).(psi(x)-psi(y)). On |x-y|>1 subtract 0=(int psi dnu).int k_eps(-y)1_{|y|>1}dnu(y); this gives int psi.W_eps dnu, W_eps as W with k_eps in place of K. By (k1) the majorants of (i) hold for k_eps with a factor C C_0, so (k2) and dominated convergence (first in y, then in x) give the limit. QED

(The cut-off kernels satisfy (k1): the difference eta(|z|/eps)-eta(|z'|/eps) is <=C|z-z'|/eps and vanishes unless min(|z|,|z'|)<2eps, i.e. |z|<4eps if |z-z'|<=|z|/2; the same for eta(eps|z|), eta(eps|z'|) with 2/eps in place of 2eps.)

**Meaning of "reflectionless".** For Lipschitz psi with compact support and int psi dnu=0 the double integral (1/2)∬K(x-y).(psi(x)-psi(y))dnu dnu is absolutely convergent near the diagonal, but at infinity it has to be read as an iterated integral or as a limit of (smoothly) truncated integrals, because int_{|y|>R}|y|^{-s}dnu(y) may be infinite. By Lemma 1 every truncation by admissible kernels gives the number J_nu(psi). (Also the version (1/2)∬_{B×B}K(x-y).(psi(x)-psi(y)) + int_B psi(x).int_{B^c}[K(x-y)-K(-y)]dnu(y)dnu(x), with a ball B=B(0,R), supp psi in B(0,R/2), is the limit of ∬k_eps(x-y).psi(x)dnu dnu, by the same proof; so it is J_nu(psi).) So: nu is reflectionless iff J_nu(psi)=0 for all Lipschitz psi with compact support and int psi dnu=0.

**Lemma 2 (more test fields).** If nu is reflectionless, psi in F and int psi dnu=0, then J_nu(psi)=0.
*Proof.* Let nu≠0. Let theta_R(x)=theta(x/R), R>=1, theta Lipschitz, 0<=theta<=1, theta=1 on B(0,1), theta=0 off B(0,2). Fix a Lipschitz h>=0 with compact support, int h dnu=1. Put b_R=int theta_R psi dnu (->int psi dnu=0) and psi_R=theta_R psi-h b_R. Then psi_R is Lipschitz with compact support and int psi_R dnu=0, so 0=J_nu(psi_R)=J_nu(theta_R psi)-J_nu(h b_R). J_nu(h b_R) is linear in the vector b_R, so it tends to 0. If psi is in F(A), then theta_R psi is in F(CA) for all R>=1 (for |x-y|<=1 use 1+|y|>=(1+|x|)/2), and theta_R psi->psi pointwise; dominated convergence in (0.2) gives J_nu(theta_R psi)->J_nu(psi). QED

**Lemma 3 (weak limits).** Let nu_k have growth s with the same constant Lambda. A subsequence converges weakly (against C_c(R^d)). Let nu_k->nu weakly. Then
(i) nu has growth s with constant Lambda (for open balls; hence for closed balls);
(ii) int f dnu_k->int f dnu for every continuous f with |f(x)|<=C_f(1+|x|)^{-s-1};
(iii) if all nu_k are reflectionless, then nu is reflectionless.
*Proof.* Compactness and (i) are standard (nu(U)<=liminf nu_k(U) for open U). (ii): the tails int_{|x|>R}|f|dnu_k are <=C C_f Lambda/R uniformly in k by (0.1a).
(iii) We may assume nu≠0. Let psi be Lipschitz, supp psi in B(0,R_0), R_0>=1, int psi dnu=0. Take h in C_c, Lipschitz, h>=0, int h dnu=1, supp h in B(0,R_0) (enlarge R_0). Put b_k=int psi dnu_k/int h dnu_k (->0), psi_k=psi-h b_k. For large k the psi_k lie in one class F(A), are supported in B(0,R_0), and int psi_k dnu_k=0, so J_{nu_k}(psi_k)=0. Let k_eps be the cut-off kernels, 2R_0<=1/(2eps). By the proof of Lemma 1, ∬k_eps(x-y).psi_k(x)dnu_k dnu_k - J_{nu_k}(psi_k) equals
   (1/2)∬_{|x-y|<2eps}(k_eps-K)(x-y).(psi_k(x)-psi_k(y))dnu_k dnu_k + int psi_k(x).int_{|y|>1/(2eps)}[(k_eps-K)(x-y)-(k_eps-K)(-y)]dnu_k(y)dnu_k(x),
because k_eps=K on 2eps<=|z|<=1/eps. By (0.1a) this is <=C(A,Lambda,R_0)eps, uniformly in k. So |∬k_eps(x-y).psi_k(x)dnu_k dnu_k|<=C eps. For fixed eps let k->oo: (x,y)->k_eps(x-y).psi(x) is continuous with compact support, nu_k⊗nu_k->nu⊗nu weakly, and the part with h b_k tends to 0. So |∬k_eps(x-y).psi(x)dnu dnu|<=C eps, and eps->0 gives J_nu(psi)=0 by Lemma 1. QED

**Scaling.** For a in R^d, rho>0 let T_{a,rho}nu(A)=rho^{-s}nu(a+rho A), so int f dT_{a,rho}nu=rho^{-s}int f((x-a)/rho)dnu(x). It has growth s with the same Lambda, Theta_{T nu}(z,t)=Theta_nu(a+rho z, rho^2 t), and it is reflectionless if nu is: for admissible k_eps, ∬k_eps(x-y).psi(x)dT nu dT nu=rho^{-s}∬k~_eps(x-y).psi((x-a)/rho)dnu(x)dnu(y) with k~_eps(z)=rho^{-s}k_eps(z/rho), again an admissible family; use Lemma 1 twice.

**The matrix in (M\*).** Let G(x)=e^{-|x|^2/2} and suppose int xG dnu=0. Put M(nu)_{ij}=J_nu(x_iG(x)e_j). By Lemma 1, for every admissible family,

    M(nu)=lim_{eps->0} ∬ x⊗k_eps(x-y) e^{-|x|^2/2}dnu(x)dnu(y).                               (0.4)

This is the meaning I give to "suitably regularized" in (M\*): the limit exists and is the same for all admissible truncations. By Lemma 2 (test fields x_iG e_j, which are in F and have integral 0):

    nu reflectionless of growth s and int xG dnu=0  ==>  M(nu)=0.                              (0.5)

## 1. Theorem A: PROVED (true for all s>0, all d>=1, also for collinear points)

**Numerical test (done first).** `EX/code_n045_D6_blind/theorem_A_test.py`: 32 random triples (s from 0.3 to 6.5, d=1,2,3,5) and 18 collinear triples (A=0, with 0 inside and outside the segment); left and right side agree with relative error < 1e-11 (mostly 1e-16). So the statement, including the constant c_s, is numerically right.

**Notation.** N_w = N_w(x,y) = |wx-y|^2/Im w, where |wx-y|^2=|ux-y|^2+v^2|x|^2 is the Hermitian norm of wx-y in C^d; this is the N_w of the statement. N_w>0 because x≠0. Put alpha(u)=|ux-y|^2=|x|^2u^2-2(x.y)u+|y|^2, beta=|x|^2, so N=alpha/v+beta v. Let f=N^{-s} and Delta=d^2/du^2+d^2/dv^2 (Euclidean).

**Step 1.** v^2 Delta(N^{-s}) = s(s-1)N^{-s} - 4s(s+1)A^2N^{-s-2}.
Indeed N_uu=2beta/v and N_vv=2alpha/v^3, so v^2 Delta N=2beta v+2alpha/v=2N. Next v^2|grad N|^2=alpha'^2+(beta v-alpha/v)^2=N^2+alpha'^2-4alpha beta, and alpha'^2-4alpha beta=4(beta u-x.y)^2-4beta(beta u^2-2(x.y)u+|y|^2)=4(x.y)^2-4|x|^2|y|^2=-4A^2. Hence v^2 Delta N^{-s}=-sN^{-s-1}(2N)+s(s+1)N^{-s-2}(N^2-4A^2), which is the claim. So

    right side of Theorem A = -(1/(2s c_s)) int_𝒟 Delta f du dv.        (1.1)

**Step 2 (symmetry of order 3).** For g=(a b; c d) in SL(2,R) and w=(aw'+b)/(cw'+d) we have Im w=Im w'/|cw'+d|^2, hence N_w(x,y)=|(aw'+b)x-(cw'+d)y|^2/Im w' = N_{w'}(ax-cy, dy-bx). Let gamma(w')=1/(1-w') (a=0,b=1,c=-1,d=1). It permutes the vertices of 𝒟: 0->1->oo->0, so gamma(𝒟)=𝒟, and

    N_{gamma(w')}(x,y)=N_{w'}(y,y-x),   N_{gamma^2(w')}(x,y)=N_{w'}(x-y,x)   (gamma^2(w')=1-1/w').   (1.2)

gamma maps the side {u=0} (from 0 to oo) onto the side {|w-1/2|=1/2} (from 1 to 0), and gamma^2 maps {u=0} onto the side {u=1} (from oo to 1).

**Step 3 (convergence).** On 𝒟∩{v>1} we have N>=|x|^2v, so |Delta f| v^2<=C v^{-s} there and int_1^oo v^{-s-2}dv<oo. By (1.2) the same holds near the vertices 0 and 1 (first vectors y, x-y are not 0). The rest of 𝒟 is relatively compact in {v>0}. So the integral (1.1) converges absolutely.

**Step 4 (Green).** For V>1 let H_V={0<u<1, v=V} and let 𝒟_V be 𝒟 without the three (disjoint) horoball pieces {v>=V}, gamma{v>=V}, gamma^2{v>=V}. By Green int_{𝒟_V} Delta f = flux of grad f out of 𝒟_V. Fluxes are invariant under conformal maps.
 - Flux through H_V: |f_v|=sN^{-s-1}|beta-alpha/v^2|<=C(x,y,s)V^{-s-1} -> 0. By (1.2) the flux through gamma H_V, gamma^2 H_V is the same quantity for the pairs (y,y-x), (x-y,x), so it also tends to 0.
 - Side {u=0}, exterior normal -d/du: N_u=alpha'(0)/v=-2(x.y)/v, so d_n f=sN^{-s-1}N_u=-2s(x.y)N^{-s-1}/v with N=|y|^2/v+v|x|^2. With v=t|y|/|x|, N=|x||y|(t+1/t), the flux through the whole side is -2s(x.y)(|x||y|)^{-s-1}c_s=-2s c_s K(x).K(y).
 - By (1.2) the flux through {|w-1/2|=1/2} is -2s c_s K(y).K(y-x), and the one through {u=1} is -2s c_s K(x-y).K(x).
Let V->oo: int_𝒟 Delta f=-2s c_s[K(x).K(y)+K(y).K(y-x)+K(x).K(x-y)]. Insert this into (1.1). QED

(The proof works for every complex s with Re s>0. For 0<s<=1 the integrand is >=0; for s>1 it changes sign.)

## 2. Lemma B1: PROVED

(nu≠0 of growth s, so 0<Theta(0,1)<oo. Growth is even automatic if Theta(0,1)<oo: e^{-1/2}r^{-s}nu(B(z,r))<=Theta(z,r^2)<=Theta(0,1).)

Let Z=Theta(0,1), P=Z^{-1}e^{-|x|^2/2}nu, and E the expectation for X with law P. By growth all integrals int(1+|x|)^m e^{-|x-z|^2/2t}dnu converge, locally uniformly in (z,t), so Theta is C^oo and may be differentiated under the integral.
 1. f(z)=Theta(z,1)=int e^{-|x-z|^2/2}dnu(x) has a maximum at z=0. grad f(0)=int xe^{-|x|^2/2}dnu=Z E X. So E X=0 and C=E X⊗X.
 2. The Hessian of f at 0 is int(x⊗x-1)e^{-|x|^2/2}dnu=Z(C-1), and it is <=0. So C<=1; C>=0 is clear.
 3. g(t)=Theta(0,t) has a maximum at t=1: 0=g'(1)=-(s/2)Z+(1/2)int|x|^2e^{-|x|^2/2}dnu=(Z/2)(-s+E|X|^2). So tr C=E|X|^2=s. QED

## 3. Theorem B: PROVED

Idea: for a homogeneous nu with Theta(z,1)<=Theta(0,1) the function x.R nu(x) is >=0 at every point, with equality only if Theta(x,.) is constant; the test field xe^{-|x|^2/2} then forces equality on the support.

**Notation and Step 0.** Z=Theta(0,1)>0, f(z)=Theta(z,1), G(x)=e^{-|x|^2/2}, Sigma=supp nu. The substitution x=t^{1/2}x' and nu(rho A)=rho^s nu(A) give

    Theta(z,t)=f(z/t^{1/2})<=Z for all z in R^d, t>0;       rho Sigma=Sigma for rho>0.       (3.1)

So Lemma B1 applies: int xG dnu=0, and C=E X⊗X (X has law P=Z^{-1}G nu) satisfies 0<=C<=1, tr C=s. The second derivatives of f are bounded (growth), and f(0)=Z is the maximum, so 0<=Z-f(z)<=C'|z|^2.

**Step 1 (Euler identity).** For all x and tau>0:

    int x.(x-y)e^{-|x-y|^2/2tau}dnu(y) = 2 tau^{s/2+2} d/dtau Theta(x,tau).                 (3.2)

Indeed tau^{s/2}Theta(x,tau)=int e^{-|x-y|^2/2tau}dnu(y); apply -tau x.grad_x: the left side of (3.2) is -tau^{s/2+1}x.grad_x Theta(x,tau). By (3.1) Theta(x,tau)=f(x/tau^{1/2}), so x.grad_x Theta=-2tau dTheta/dtau.

**Step 2 (main step).** Let psi=xG(x); psi is in F and int psi dnu=0. By Lemma 2, J_nu(psi)=0. By Lemma 1 with the heat kernels h_eps of (0.3), Fubini (everything converges absolutely for fixed eps) and (3.2),

    0=J_nu(psi)=lim_{eps->0} int G(x)D_eps(x)dnu(x),
    D_eps(x)=c(s)int_eps^{1/eps}tau^{-(s+1)/2-1}[2tau^{s/2+2}dTheta/dtau(x,tau)]dtau=2c(s)int_eps^{1/eps}tau^{1/2}dTheta/dtau(x,tau)dtau.

Integrate by parts, using Z-Theta as primitive:

    D_eps(x)=c(s)int_eps^{1/eps}tau^{-1/2}(Z-Theta(x,tau))dtau+2c(s)eps^{1/2}(Z-Theta(x,eps))-2c(s)eps^{-1/2}(Z-Theta(x,1/eps)).

The second term is <=2c(s)Z eps^{1/2}; the third is <=2c(s)C'eps^{1/2}|x|^2 in absolute value, since Theta(x,1/eps)=f(eps^{1/2}x) (Step 0). Both tend to 0 after integration against G dnu. By monotone convergence

    0 = c(s) int G(x) int_0^oo tau^{-1/2}(Z-Theta(x,tau))dtau dnu(x).                       (3.3)

The integrand is >=0 and continuous in (x,tau). Hence Theta(x,tau)=Z for all x in Sigma and all tau>0.
(Numerical test of the identity x.R nu(x)=c(s)int_0^oo tau^{-1/2}(Z-Theta(x,tau))dtau at points off the support: `EX/code_n045_D6_blind/theorem_B_identity_test.py`, relative agreement better than 1e-6 in six random cases, s=0.7, 1.5, 2.3, d=2, 3.)

**Step 3 (s is an integer).** Let z be in Sigma and rho>0. Then rho z is in Sigma, so Z=f(rho z)=e^{-rho^2|z|^2/2}int e^{rho x.z}G(x)dnu(x), i.e. E e^{rho X.z}=e^{rho^2|z|^2/2} for all rho>0. Compare the terms of order rho^2 for rho->0: E(X.z)^2=|z|^2, i.e. ((1-C)z).z=0. Since 1-C>=0, Cz=z. So Sigma lies in L:=ker(1-C). As X is in L almost surely, C=E X⊗X vanishes on the orthogonal complement of L; on L it is the identity. So s=tr C=dim L=:n is an integer (n>=1), and nu is carried by the linear space L of dimension n.

**Step 4 (nu=c H^n on L).** For x in Sigma and lambda=1/(2tau), Step 2 gives int e^{-lambda|x-y|^2}dnu(y)=Z(2lambda)^{-n/2} for all lambda>0. This is the Laplace transform of Z(2^{n/2}Gamma(n/2))^{-1}q^{n/2-1}dq, so by uniqueness nu(B(x,r))=a r^n for all r>0, x in Sigma, with one constant a>0. By growth nu=g H^n|_L with a bounded density g; by Lebesgue's theorem g=a/omega_n H^n-almost everywhere on Sigma (omega_n = volume of the unit ball), and g=0 a.e. on L\Sigma. For x in Sigma, r>0 we get a r^n=nu(B(x,r))=(a/omega_n)H^n(Sigma∩B(x,r)), so (L∩B(x,r))\Sigma has measure 0; it is open in L, hence empty. So Sigma=L and nu=(a/omega_n)H^n|_L. QED

(Remark. In Step 3 the inequality C<=1, i.e. Theta(z,1)<=Theta(0,1) for z off the support, is essential: the light cone {x_4^2=x_1^2+x_2^2+x_3^2} in R^4 carries a homogeneous measure with Theta=const on the support, but there E X_4^2=3/2>1.)

## 4. Theorem C (a): PROVED

(M*) is read with the matrix M(nu) of (0.4): if nu≠0 has growth s, Theta_nu(z,t)<=Theta_nu(0,1) for all z,t, and nu is not a multiple of H^s on an s-plane, then M(nu)≠0. (By Lemma B1 int xG dnu=0 for such nu, so M(nu) is defined. If s is not an integer there are no s-planes, and the last condition on nu is void.)

**Lemma 4 (blow-up at the largest Gaussian density).** Let nu≠0 be reflectionless of growth s, S=sup_{z,t}Theta_nu(z,t). Then 0<S<oo. Let Theta_nu(z_k,t_k)->S and let T_{z_k,t_k^{1/2}}nu->nu_* weakly along a subsequence (such subsequences exist). Then nu_*≠0 is reflectionless of growth s, Theta_{nu_*}(z,t)<=Theta_{nu_*}(0,1)=S for all z,t, and M(nu_*)=0. Consequently, if (M*) holds, then s is an integer and nu_*=aH^s|_L with a>0 and an s-plane L.
*Proof.* Theta_nu(z,t)=int e^{-|x|^2/2}dT_{z,t^{1/2}}nu(x)<=C Lambda, so S<oo; S>0 since nu≠0. nu_k:=T_{z_k,t_k^{1/2}}nu is reflectionless with growth constant Lambda (Section 0, Scaling), and Theta_{nu_k}(z,t)=Theta_nu(z_k+t_k^{1/2}z,t_k t)<=S, Theta_{nu_k}(0,1)=Theta_nu(z_k,t_k)->S. By Lemma 3 a subsequence converges weakly, every limit nu_* is reflectionless of growth s, and Theta_{nu_*}(z,t)=lim Theta_{nu_k}(z,t) for all z,t (Lemma 3(ii)). So Theta_{nu_*}<=S=Theta_{nu_*}(0,1); in particular nu_*≠0. Lemma B1 gives int xG dnu_*=0, and (0.5) gives M(nu_*)=0. If nu_* were not a multiple of H^s on an s-plane, (M*) would give M(nu_*)≠0. QED

**First claim of (a).** Let s be not an integer and nu≠0 reflectionless of growth s. By Lemma 4 s is an integer, a contradiction. So nu=0.

**Second claim of (a).** Let mu be finite, without atoms, with bounded s-Riesz transform. Known facts: (F1) mu(B(x,r))<=Lambda r^s; (F2) for mu-almost every x every tangent measure is reflectionless of growth s. Let H^s(E)<oo; since H^s is Borel regular we may assume that E is a Borel set. Suppose mu(E)>0.
 *Step 1: limsup_{r->0}r^{-s}mu(B(x,r))>0 for mu-almost every x in E.* For delta>0, j=1,2,... let E_{delta,j}={x in E: mu(B(x,r))<=delta r^s for 0<r<1/j}. By the definition of H^s there are countably many sets U_i covering E_{delta,j}, 0<d_i=diam U_i<1/(2j), each containing a point x_i of E_{delta,j}, with sum d_i^s<=C(H^s(E)+1) (sets with one point are enlarged a little). Since U_i lies in B(x_i,2d_i), mu(E_{delta,j})<=sum delta(2d_i)^s<=C delta(H^s(E)+1). The sets E_{delta,j} increase with j, and their union contains E_0={x in E: the limsup is 0}. So mu(E_0)<=C delta(H^s(E)+1) for all delta>0, i.e. mu(E_0)=0.
 *Step 2.* So there is x in E with (F2) and with mu(B(x,r_k))>=c r_k^s for some c>0 and r_k->0. The measures T_{x,r_k}mu have growth constant Lambda; a subsequence converges weakly to nu, and nu(closed unit ball)>=limsup T_{x,r_k}mu(B(0,1))>=c. So nu≠0 is a tangent measure at x; by (F2) it is reflectionless of growth s, so nu=0 by the first claim. Contradiction. So mu(E)=0. QED

## 5. Theorem C (b): PROVED (with the facts allowed in the statement)

Let s=n be an integer, mu finite, without atoms, with bounded n-Riesz transform, growth constant Lambda (F1). Let 𝒯_x be the set of all weak limits of T_{x,r_k}mu, r_k->0. The tangent measures of the statement are the c nu with nu in 𝒯_x, c>0. All nu in 𝒯_x have growth constant Lambda, and 𝒯_x is closed under weak limits (diagonal sequence; the weak topology on measures with growth constant Lambda is metrizable). Facts used:
 (F2) for mu-a.e. x every nu in 𝒯_x is reflectionless of growth n;
 (F3) for mu-a.e. x: if nu is in 𝒯_x, y in supp nu, rho>0, then T_{y,rho}nu is in 𝒯_x (Preiss; a proof with exactly this normalization is in Section 7);
 (F4) (allowed in the statement) mu is n-rectifiable on the set {x: limsup r^{-n}mu(B(x,r))>0} if at mu-almost every point x of this set some nu≠0 in 𝒯_x satisfies c_1r^n<=nu(B(y,r))<=c_2r^n for all y in supp nu, r>0.

*Proof of (b).* Let x be a point with positive upper n-density at which (F2), (F3) hold. As in Section 4, Step 2, there is nu≠0 in 𝒯_x; it is reflectionless of growth n. Put S=sup Theta_nu in (0,oo) and take (z_k,t_k) with Theta_nu(z_k,t_k)->S, >S/2.

The points z_k need not be in supp nu, but they are close to it: by growth there is delta(R)->0 (R->oo), depending only on n, with
    int_{|x|>=R}e^{-|x|^2/2}dlambda(x)<=Lambda delta(R) for all lambda with growth constant Lambda.
Choose R with Lambda delta(R)<S/2. If supp nu did not meet the ball |y-z_k|<R t_k^{1/2}, then S/2<Theta_nu(z_k,t_k)=int_{|x|>=R}e^{-|x|^2/2}dT_{z_k,t_k^{1/2}}nu<=Lambda delta(R)<S/2, impossible. So there are y_k in supp nu with h_k:=(z_k-y_k)t_k^{-1/2}, |h_k|<R.

By (F3) nu'_k:=T_{y_k,t_k^{1/2}}nu is in 𝒯_x. Pass to a subsequence with h_k->h and nu'_k->nu' weakly (Lemma 3); nu' is in 𝒯_x since 𝒯_x is closed. Moreover T_{z_k,t_k^{1/2}}nu=T_{h_k,1}nu'_k->T_{h,1}nu' weakly (for phi in C_c the functions phi(.-h_k) converge uniformly to phi(.-h) with supports in one ball, whose nu'_k-masses are bounded). So nu_*:=T_{h,1}nu' is a limit as in Lemma 4, and by (M*) nu_*=aH^n|_L with a>0 and an n-plane L. Hence

    nu'=aH^n restricted to the n-plane L+h,   nu' in 𝒯_x,   nu'(B(y,r))=a omega_n r^n for all y in supp nu', r>0.

This holds at mu-almost every x with positive upper n-density, so (F4) gives (b). QED

(What is really shown: under (M*) at mu-almost every such x there is a flat tangent measure aH^n|_{L'}, a>0. The step from here to rectifiability is (F4), which I have used as given in the statement file. See Remark 1 in Section 6.)

## 6. Remarks

1. *What rests on (F4).* If mu is n-regular (r^n/C<=mu(B(x,r))<=C r^n on its support), then every tangent measure at every point of the support has comparable ball masses, so the hypothesis of (F4) holds automatically. Hence (F4) alone contains the statement "an n-regular measure with bounded n-Riesz transform is n-rectifiable". I know this from the literature only for n=1 (Mattila, Melnikov, Verdera) and n=d-1 (Nazarov, Tolsa, Volberg). So for 1<n<d-1 claim (b) depends on a separate proof of (F4); I used (F4) only because the statement file allows it, and I did not check it. In the proof above it is needed only in the case where the tangent measure is flat.
2. *By-product of Section 3.* tr M(nu)=J_nu(xG). The computation of Step 2 does not use that nu is reflectionless; it shows for every homogeneous nu≠0 of growth s with Theta(z,1)<=Theta(0,1): tr M(nu)=c(s)int G(x)int_0^oo tau^{-1/2}(Theta(0,1)-Theta(x,tau))dtau dnu(x)>=0, with equality only for nu=cH^s on a linear s-space (Steps 3 and 4). So (M*) is true for homogeneous measures, for all 0<s<d.
3. The assumption s>1 is not used in any of the proofs; 0<s<d is enough. In Theorem A every s>0 is allowed.
4. The converse of Theorem B is clear: H^s on a linear s-space is homogeneous, reflectionless (by symmetry) and Theta(z,1)=(2pi)^{s/2}exp(-dist(z,L)^2/2)<=Theta(0,1).

## 7. Appendix: (F3) in the normalization r^{-s}mu(x+r.)

*Claim.* Let mu be a finite measure with growth constant Lambda. For mu-a.e. x: nu in 𝒯_x, y in supp nu, rho>0 ==> T_{y,rho}nu in 𝒯_x.
*Proof (Preiss' argument).* If nu=lim T_{x,r_k}mu, then T_{0,rho}nu=lim T_{x,rho r_k}mu is in 𝒯_x for every x; and T_{y,rho}=T_{0,rho}T_{y,1}; so let rho=1. Let D be a metric for the weak topology on the (compact) set 𝓜 of measures with growth constant Lambda. If the claim fails at x, then for some i,j the point x is in the set A_{ij} of all x for which there are nu_x in 𝒯_x and y_x in supp nu_x with D(T_{y_x,1}nu_x,T_{x,r}mu)>1/i for all 0<r<1/j. Suppose mu*(A_{ij})>0 for some i,j (outer measure). 𝓜 is totally bounded, so there is A in A_{ij} with mu*(A)>0 and D(T_{y_a,1}nu_a,T_{y_b,1}nu_b)<1/(2i) for all a,b in A. Let a in A be a density point: mu*(A∩B(a,r))/mu(B(a,r))->1 (true for mu-almost all a in A). Write nu_a=lim T_{a,r_k}mu, y=y_a.
 dist(a+r_ky,A)=o(r_k): otherwise for some e>0 and infinitely many k the ball B(a+r_ky,e r_k) misses A, so mu(B(a+r_ky,e r_k))=o(mu(B(a,(|y|+e)r_k)))=o(r_k^s), while liminf r_k^{-s}mu(B(a+r_ky,e r_k))>=nu_a(B(y,e))>0.
 So there are a_k in A with (a_k-a)/r_k->y, and T_{a_k,r_k}mu=T_{(a_k-a)/r_k,1}T_{a,r_k}mu->T_{y,1}nu_a. For large k: r_k<1/j and D(T_{a_k,r_k}mu,T_{y_{a_k},1}nu_{a_k})<=D(T_{a_k,r_k}mu,T_{y_a,1}nu_a)+1/(2i)<1/i, which contradicts a_k in A_{ij}. QED

## Log
- Wed Dec 30 09:09:05 AM PST 2026: skeleton written.
- Wed Dec 30 09:28:47 AM PST 2026: all sections written, first complete re-reading done.
