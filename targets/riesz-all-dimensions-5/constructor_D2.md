Curated by Paata Ivanisvili

# Integer dimension: rectifiability from a bounded n-Riesz transform for sets with comparable ball masses, all codimensions (constructor D, part 2)

Started 30 December 2026, 03:45 AM PT. Status: complete proof written (30 December 2026, 03:50 AM PT), re-read once; not yet checked by anybody else. This part uses the text `constructor_D.md` (called [D1]); notation as there. (int = integral, oo = infinity, ^perp = orthogonal complement.)

## 0. Claims
2<=n<d are integers, K(z)=z|z|^{-n-1}. For a measure mu let R_eps mu(x)=int_{|x-y|>eps}K(x-y)dmu(y); "R_mu is bounded" means that f->R_eps(f mu) is bounded on L^2(mu) uniformly in eps. Conditions on a measure mu, for x in supp mu and 0<r<r'<=r_0:
(G2) C_0^{-1}h(r)<=mu(B(x,r))<=C_0h(r) with a function h that does not depend on x;
(L) h(r')>=c_1(r'/r)^{n-1+k_1}h(r) with some k_1 in (0,1), c_1>0.
Put D(r)=h(r)r^{-n}. (L) says: when one zooms in from r' to r, the density D grows at most by the factor c_1^{-1}(r'/r)^{1-k_1}. AD-regular measures satisfy (L). No lower bound for D is assumed; D may have dips of any depth.

> **Theorem 5.** Let E in R^d, 0<H^n(E)<oo, and suppose that mu=H^n|_E satisfies (G2) and (L) for some r_0>0. If R_mu is bounded, then E is n-rectifiable (up to a set of H^n-measure 0), and liminf_{r->0}D(r)>0.
> More generally: if mu is a finite measure with (G2), (L), R_mu bounded and limsup_{r->0}D(r)>0, then mu is n-rectifiable and liminf_{r->0}D(r)>0.
>
> **Theorem 6.** Let nu != 0 be reflectionless for the n-Riesz transform, nu(B(x,r))<=Lambda r^n for all balls, and let (G2), (L) hold for all 0<r<r'. Then nu is AD-regular: c_* sup D<=D(r)<=sup D for all r>0, with c_*=c_*(n,d,C_0,k_1,c_1)>0.

*Meaning.* Problem N050 asks whether E is n-rectifiable if 0<H^n(E)<oo and R_mu is bounded, in codimension >1; what is open (min(n,d-n)>=15, d>=60) is the case of vanishing lower density. Theorem 5 answers it, in all codimensions, for sets whose balls of equal radius have comparable mass and for which (L) holds. For AD-regular E it is the qualitative form of the theorem of the preprint DOI 10.83295/x64v-efgw (unrefereed); the proof here does not use that preprint.
The proof uses two results of the literature: the quantitative Reifenberg theorem of Edelen-Naber-Valtorta (arXiv:1612.08052, Corollary 2.13) and the theorem of Azzam-Tolsa (GAFA 25 (2015), Theorem 1.1).
*Not covered:* k_1=0, that is, densities that grow like 1/r when one zooms in ((n-1)-flat ranges, where the energy of a scale does not depend on the scale).

## 1. The class; upper exponent
**Class M_int(k0), 0<=k0<=1/2:** reflectionless nu != 0 for K with (G2) and (L) for all 0<r<r', and nu(B(x,r))<=Lambda_nu r^n max(r,1/r)^{k0}. Notation h, D, P=Dr, E=D/r, u, T, doubling, (1.1), rescaling and weak limits as in [D1], Section 1 (s=n). C, c are constants that depend only on n, d, C_0, k_1, c_1.
(L) says P(r)<=C(r/r')^{k_1}P(r'), so
(1.1') u(r)<=CP(r) for all r. (This replaces [D1], Section 2, which is not available for integers.)
**Lemma 1.1.** There are k_2 in (0,1), C with h(r')<=C(r'/r)^{n+1-k_2}h(r), 0<r<r', for nu in M_int(k0).
*Proof.* *(a)* [D1], Lemma 3.1, holds with "dimension <=n+1": in its proof Lemma 2.3 is replaced by u(2^{-M})<=CP(2^{-M})=C4^{-M}E(2^{-M})<=C4^{-M}delta T, and dim W_0<=(n+1)/(1-g)<n+2. Let b^* be the upper exponent of the class as in [D1], Lemma 3.2. The counting argument there works if b^*>=n+1 and gives b^*<=n+1. So b^*<=n+1. Suppose b^*=n+1.
*(b) A limit measure.* Let H_1 be the compact set of the weak limits of normalized measures of the class (m_0=1, 0 in the support), S the zoom by 2, l=log2 of the mass ratio as in [D1], Section 4. Take nu_N in M_int(k0) with log2[h_N(2^N)/h_N(1)]>=(n+1)N-1, and let P be a weak limit of (1/N)sum_{i<=N}delta_{(nu_N)_{0,2^i}}. P is S-invariant and int l dP=n+1.
By the counting argument the proportion of the scales i<=N that are bad (for fixed eta) tends to 0. "supp lambda cap B(0,R) lies in the closed eta R-neighbourhood of an affine subspace of dimension <=n+1" is a closed condition; so it holds P-almost surely for all eta>0 and all dyadic R. Hence P-almost surely supp lambda lies in a linear subspace W, dim W<=n+1.
By covering, q_i:=sum_{i'<i}(l(S^{i'}lambda)-n-1)<=C for all i>=0. Let q=sup_{i>=0}q_i in [0,C] (q_0=0), f=l-n-1. Then q>=f+q o S, and int(q-f-q o S)dP=0, so q=f+q o S and q_i=q-q o S^i>=-C P-almost surely. By invariance the same holds for the scales below 2^{i_0} for every i_0. So P-almost surely h_lambda(r)/h_lambda(r') is comparable to (r/r')^{n+1} for all r<r'. Consequently
(1.2) dim W=n+1, lambda=gH^{n+1}|_W with g bounded, lambda != 0.
Fix such a lambda, a limit of rescaled measures nu_j of the class, h_j(1) comparable to 1.
*(c) The far field.* Fix rho>=1 and R_0>=8rho dyadic. As all windows have exponents <=n+3/2+o(1), E_j(t)<=Ct^{1/2} for t>=1. Let 𝒯_j=int_{|w|>R_0}DK(-w)dnu_j(w)=sigma_j(I-(n+1)G_j), a symmetric matrix, and F_j(x)=int_{|w|>R_0}(K(x-w)-K(-w))dnu_j(w)=𝒯_jx+Q_j(x).
The C^3-norm of Q_j on B(0,2rho) is at most C_rho sum_{t>R_0}E_j(t)/t<=C_rho. For a Lipschitz field X with support in B(0,rho) and int X dnu_j=0
(1.3) 1/2 int int_{B(0,R_0)^2}K(x-y).(X(x)-X(y))dnu_jdnu_j+int X.F_j dnu_j=0, and the first term is at most C_X (by (1.1')).
We claim: after passing to a subsequence there are (n+1)-dimensional subspaces W_j->W such that P_{W_j}𝒯_jx=A_jP_{W_j}x+o(1) uniformly on supp nu_j cap B(0,rho), with |A_j| bounded, and tr A_j>=0.
Case sigma_j bounded: take W_j=W, A_j=P_W𝒯_jP_W; dist(x,W)->0 uniformly on supp nu_j cap B(0,rho).
Case sigma_j->oo: let e be a unit eigenvector of 𝒯_j with eigenvalue theta_e. Put X=phi e in (1.3): |theta_e||int phi(x)(x.e)dnu_j|<=C_phi for int phi dnu_j=0. As supp lambda spans W and the functions 1, x_1,...,x_{n+1} are linearly independent on supp lambda, finitely many phi are enough to conclude |w.e|<=C|w|/|theta_e| for w in W, j large.
So for every large Lambda_0 the space W_j spanned by the eigenvectors with |theta_e|<=Lambda_0 satisfies: every w in W has distance <=C|w|/Lambda_0 from W_j; hence dim W_j>=n+1. On the other hand |theta_e|<=Lambda_0 means that the eigenvalue of G_j is (1+o(1))/(n+1); since tr G_j=1, dim W_j<=n+1. So dim W_j=n+1, W_j does not depend on Lambda_0 for large j, and W_j->W. W_j is invariant under 𝒯_j; let A_j be the restriction.
In both cases, for x in W_j and z=x-w: div_{W_j}(P_{W_j}F_j)(x)=int_{|w|>R_0}(n+1)(1-|P_{W_j}z|^2/|z|^2)|z|^{-n-1}dnu_j(w)>=0, because the trace over W_j of DK(z)=|z|^{-n-1}(I-(n+1)zz^T/|z|^2) is (n+1)(1-|P_{W_j}z|^2/|z|^2)|z|^{-n-1}. **This is the point where the dimension n+1=s+1 is used.** (At x=0: tr A_j>=0 up to the term from Q_j.)
*(d) Limit equation.* Pass to a subsequence: A_j->A, P_{W_j}F_j->F in C^1(B(0,rho) cap W) (after identification of W_j with W), F: B(0,rho) cap W->W, div_W F>=0. Let X be a Lipschitz field on W with values in W, support in B(0,rho) and int X dlambda=0. Use (1.3) for X_j=P_{W_j}(X o P_W) minus a small multiple of a fixed field, so that int X_jdnu_j=0. By (1.1') the pairs with |x-y|<delta contribute at most C_Xdelta^{k_1}, uniformly in j. Hence
1/2 int int_{B(0,R_0)^2}K(x-y).(X(x)-X(y))dlambda dlambda+int X.F dlambda=0.
Let Phi(x)=int_{B(0,R_0) cap W}K(x-y)g(y)dy, x in W. On W=R^{n+1} the kernel K is locally integrable, K(z)=-(n-1)^{-1}grad|z|^{1-n}. So Phi is continuous, Phi in W^{1,p}_loc for all p<oo (Calderon-Zygmund), and div Phi=c_ng almost everywhere in B(0,R_0), where c_n=H^n(S^n)>0. By antisymmetry the equation reads int X.(Phi+F)g dx=0 for all X with int X g dx=0.
So there is a constant vector b with Psi:=Phi+F+b=0 for lambda-almost every x in B(0,rho), that is, almost everywhere on the set {g>0} cap B(0,rho), which has positive Lebesgue measure in W. For a function in W^{1,p}_loc the gradient vanishes almost everywhere on the set where the function vanishes. So div Psi=0 almost everywhere on {g>0} cap B(0,rho).
But there div Psi=c_ng+div F>=c_ng>0. This contradiction shows b^*<n+1, and the lemma follows. []

*Remark.* In words: a set with (n+1)-dimensional pieces cannot be in equilibrium for the n-Riesz kernel, because its own force has positive divergence c_ng along the piece, and the divergence along an (n+1)-plane of the force of any other mass is >=0. Holes and rough densities do not help.

So for nu in M_int(k0) with k=min(k_1,k_2)
(1.4) C^{-1}(r'/r)^{n-1+k}<=h(r')/h(r)<=C(r'/r)^{n+1-k}, u<=CP, T<=CE, E(r')<=C(r/r')^kE(r), P(r)<=C(r/r')^kP(r'), r<r'.
**The compact class K_int** is the set of all weak limits of nu_j in M_int(1/2), 0 in supp nu_j, m_0(nu_j)=1. As in [D1], Lemma 3.4, K_int is compact, all its elements are reflectionless and satisfy (G2), (L), (1.4), and K_int is closed under (lambda,x,r)->lambda_{x,r}, x in supp lambda, r>0.

## 2. Limits in n-planes are flat
In this section assume that M_int(0) is not empty (otherwise there is nothing to prove).
**Lemma 2.1.** *(a)* For every eps>0 there is C_eps with h_lambda(r')>=C_eps^{-1}(r'/r)^{n-eps}h_lambda(r) for all lambda in K_int, r<r'. *(b)* For every nu in M_int(0) the set C_oo(nu) of the weak limits of nu_{x_j,r_j}, x_j in supp nu, r_j->oo (normalized by m_0), contains cH^n|_V for some n-dimensional linear subspace V. The same holds for the set C(nu) of all limits of nu_{x_j,r_j}, r_j>0.
*(c)* If lambda in K_int and supp lambda lies in an n-dimensional linear subspace X, then lambda=cH^n|_X. *(d)* There is c>0 with lambda({x in B(0,1/2): dist(x,U)>=c})>=c for all lambda in K_int and all affine (n-1)-planes U.
*Proof.* Let beta be the lower exponent of the class: beta=lim(1/N)inf log2[h_lambda(2^N)/h_lambda(1)], infimum over K_int. By (1.4) beta>=n-1+k>n-1. A measure nu in M_int(0) has h(2^N)<=Lambda 2^{nN}; so beta<=n. Therefore Section 4 of [D1] (Lemma 4.1, Proposition 4.2, Corollaries 4.3-4.5) applies with K_int in place of C(nu), s=n and kappa=n-beta in [0,1); only (3.3) and (4.2) of [D1] are used there. It gives: beta is an integer in (n-1,n], so beta=n, kappa=0. This is (a).
*(b)* C_oo(nu) is compact and closed under (lambda,x,r)->lambda_{x,r}. Its lower exponent is >=n by (a), and <=n because h(2^{2N})/h(2^N)<=Lambda 2^{2nN}C_eps2^{-(n-eps)N}h(1)^{-1}. So Corollary 4.3 of [D1] applies to C_oo(nu), and also to C(nu). *(d)* is Corollary 4.5 of [D1].
*(c)* By [D1], Corollary 4.4, lambda=gH^n|_X, X=R^n, with g bounded above and below by positive constants. Let phi be Lipschitz with compact support and int phi g dx=0. Truncating the kernel at |x-y|>eps, using antisymmetry and letting eps->0, the equation becomes int g R_i(phi g)dx=0, i=1,...,n, where R_i are the Riesz transforms of R^n (up to a constant), which are bounded on L^2; the integral converges, since R_i f(y)=O(|y|^{-n-1}) at infinity if f is bounded with compact support and int f=0.
Let psi in L^2 have support in a ball B' and int psi=0. There are Lipschitz functions phi_l with supports in 2B', int phi_lg=0, phi_lg->psi in L^2. So int g R_i psi dx=0. Take psi=d_i eta, eta in C_c^oo, and sum over i: int g (-Delta)^{1/2}eta dx=0 for all eta in C_c^oo. So the Fourier transform of g is supported at 0; g is a bounded polynomial, that is, constant. []

(In [D1] the kernel has the order s-m>0 on m-planes, and there I could not show that g is constant. Here the order is 0, and this makes the rest of the proof shorter.)
Let F={cH^n|_X: X in Gr(n), normalized}. By (c) a measure in K_int whose support lies in an n-plane belongs to F. H(lambda,t) is defined as in [D1], Section 5, with affine n-planes W, and H(y,t) is the same quantity for a measure mu (or lambda) and the ball B(y,t), y in the support.

## 3. Decay of the heights, with an error term
Let mu be a finite measure with (G2), (L) for r<=r_0, mu(B(x,r))<=Lambda r^n for all balls, and R_mu bounded. Let g in L^2(mu;R^d) be a weak limit of R_eps mu, eps->0. Then <R mu,phi>:=1/2 int int K(x-y)(phi(x)-phi(y))dmu dmu=int phi g dmu for Lipschitz phi with int phi dmu=0.
**Error term.** For y in supp mu, 0<t<=r_0 let Te(y,t) be the set of the Lipschitz functions phi with phi=0 off B(y,t), int phi dmu=0, int phi^2dmu<=h(t), and 1/2 int int(phi(x)-phi(x'))^2|x-x'|^{-n-1}dmu dmu<=D(t)h(t)/t. Let
 o(y,t)=(D(t)h(t))^{-1}sup{|int phi g dmu|: phi in Te(y,t)}.
For the rescaled measure nu(A)=mu(y+tA)/h(t) and phi supported in B(0,rho), int phi dnu=0, scaling gives
(3.1) |<R nu,phi>|<=C_rho o(y,rho t)(int phi^2dnu+1/2 int int(phi(x)-phi(x'))^2|x-x'|^{-n-1}dnu dnu)^{1/2}, if D(rho t) and D(t) are comparable.
**Lemma 3.1.** *(i)* There are K_0 in N, delta_1>0 (depending only on n, d, C_0, k_1, c_1) such that for lambda in K_int and I>=K_0: if H(lambda,2^i)<=delta_1 for 0<=i<=I, then H(lambda,1/2)<=(1/2)max(sup_{0<=i<=I}2^{-i/2}H(lambda,2^i),2^{-I/2}).
*(ii)* Let mu be as above and eps_0>0. There are K_0 in N, delta_1, r_*>0, A_*>=1 such that for y in supp mu, I>=K_0, 2^It<=r_*: if D(2^it)>=eps_0, H(y,2^it)<=delta_1 and o(y,2^it)<=A_*^{-2} for 0<=i<=I, then
H(y,t/2)<=(1/2)max(sup_{0<=i<=I}2^{-i/2}H(y,2^it), 2^{-I/2}, A_* sup_{0<=i<=I}2^{-i/2}o(y,2^it)).
*Proof.* We follow the proof of [D1], Lemma 5.1, with m=n, alpha=1, gamma=1/2; only the changes are described. Suppose (ii) is false. Then there are y_j, t_j, I_j>=j, 2^{I_j}t_j->0, with D(2^it_j)>=eps_0, H(y_j,2^it_j)<=1/j, o(y_j,2^it_j)<=j^{-2}, 0<=i<=I_j, and H(y_j,t_j/2)>S_j/2, where S_j is the maximum on the right side with A_*=j. So S_j->0.
Let lambda_j be mu rescaled at (y_j,t_j), h_j, R_j=2^{I_j}. Every weak limit of measures mu rescaled at (y_j,2^{i_j}t_j), 0<=i_j<=I_j, is reflectionless by (3.1); it satisfies (G2), (L) for all radii and (G1) with a constant C Lambda/eps_0; so it belongs to K_int up to normalization. (Here and below K_int is taken for slightly worse constants C_0, c_1.) The tails: int_{|y-y_j|>2^{I_j}t_j}|y-y_j|^{-n-1}dmu<=C(Lambda/eps_0)E(2^{I_j}t_j).
*(a) Heights.* As in [D1]: with W optimal at the scale 1, v_j=component of x-W orthogonal to W, V_j=v_j/S_j,
(3.2) int_{B(0,2^i)}|V_j|^2dlambda_j<=C8^ih_j(2^i), 0<=i<=I_j.
The comparison (5.2) of [D1] of optimal planes at neighbouring scales holds at all scales 2^i<=R_j: by compactness and Lemma 2.1(d) if 2^i<=R_j/rho_0 with a large constant rho_0 (then the rescaled measure is close to K_int), and by doubling for the remaining ones.
*(b) Growth.* H(y_j,2^it_j)<=1/j implies h_j(2^{i+i_0})<=C2^{ni_0}h_j(2^i) for fixed i_0 and j large (covering), so h_j(2^i)<=C2^{i(n+1/8)}, 0<=i<=I_j. Hence, with Cauchy-Schwarz,
(3.3) int_{2^i<|y|<=R_j}|V_j(y)||y|^{-n-2}dlambda_j<=C2^{-3i/8}, int_{2^i<|y|<=R_j}|y|^{-n-1}dlambda_j<=C2^{-7i/8}.
*(c) Renormalized equation.* Let k(x,y)=|x-y|^{-n-1}, let chi_1>=0 be a Lipschitz bump with support in B(0,1), int chi_1dlambda_j=1, and B'=B(0,8rho). For functions phi supported in B(0,rho) put
E'_j(V,phi)=1/2 int int_{B'xB'}(V(x)-V(y))(phi(x)-phi(y))k dlambda_jdlambda_j + int_{8rho<|y|<=R_j}int int phi(x)chi_1(x')[(V(x)-V(y))k(x,y)-(V(x')-V(y))k(x',y)]dlambda_j(x)dlambda_j(x')dlambda_j(y).
For x,x' in B(0,rho), |y|>8rho the bracket is at most C|V(x)-V(x')||y|^{-n-1}+C_rho(|V(x')|+|V(y)|)|y|^{-n-2}; so the integral converges absolutely, uniformly in j, by (3.2), (3.3). If int phi dlambda_j=0, the term with chi_1 may be inserted into the equation of lambda_j. The part |y|>R_j contributes at most S_j^{-1}C_rho T_j(R_j)int|phi|<=C_rho R_j^{1/2}R_j^{n+1/8-n-1}int|phi|=o(1)int|phi|.
With (3.1) and S_j>=j2^{-i/2}o(y_j,2^it_j): for int phi dlambda_j=0
(3.4) |E'_j(V_j,phi)|<=o(1)C_rho N(phi), N(phi)^2=int phi^2dlambda_j+1/2 int int(phi(x)-phi(y))^2k dlambda_jdlambda_j.
*(d) Energy.* Let zeta be a cut-off as in [D1], now supported in B(0,2rho), rho>=4, and take phi=V_j zeta^2-b chi_1, b=int V_jzeta^2dlambda_j, |b|<=C_rho (componentwise, 2rho in place of rho in (c)). The exterior part of E'_j(V_j,chi_1) vanishes by antisymmetry in (x,x'), so |E'_j(V_j,chi_1)|<=C(e_j(4)^{1/2}+C_rho). Let G=1/2 int int|V_jzeta(x)-V_jzeta(y)|^2k. Since V_jzeta^2=(V_jzeta)zeta, N(phi)^2<=C(G+C_rho).
As in [D1], E'_j(V_j,V_jzeta^2)=G+O(C_rho). So (3.4) gives G<=C_rho(1+e_j(4)^{1/2})+o(1)(1+G^{1/2}), and e_j(4)<=G. Hence G<=C_rho. *(Here it is important that the error in (3.4) is measured by N(phi) and not by the Lipschitz constant of phi, which is not bounded for phi=V_jzeta^2.)*
*(e) Limit.* As in [D1] V_jlambda_j->V lambda_* strongly in L^2 (use delta^{n+1}h_j(delta)^{-1}<=C delta^k). For phi in C_c^oo(X), int phi dx=0, (3.4) passes to the limit. By Fubini's theorem the limit equation is int_X V(-Delta)^{1/2}phi dx=0 for all these phi; note that (-Delta)^{1/2}phi=O(|x|^{-n-2}) because int phi=0, and that the L^2 mean of V on B(0,2^i) is at most C2^{3i/2}. By approximation it holds for all Schwartz functions phi with int phi=0.
If psi is a Schwartz function whose Fourier transform has compact support in R^n minus {0}, then psi=(-Delta)^{1/2}phi with such a phi. So int V psi=0, the Fourier transform of V is supported at 0, V is a polynomial, and its degree is <=1 since 3/2<2.
*(f)* The end of the proof is the same: H(y_j,t_j/2)=o(S_j), a contradiction. For (i) take lambda_j in K_int; there is no error term. []

## 4. The error term is square summable
**Lemma 4.1.** Let mu, g be as in Section 3, eps_0>0. For z in supp mu, dyadic r_1 with 2r_1<=r_0 and every constant vector a
sum_{k: 2^k<=r_1, D(2^k)>=eps_0} int_{B(z,r_1)}D(2^k)^2o(y,2^k)^2dmu(y) <= C(Lambda/eps_0) int_{B(z,2r_1)}|g-a|^2dmu.
*Proof.* Let K0 be the set of these k. For k in K0 choose, measurably in y, functions phi_{y,k} in Te(y,2^k) that are optimal up to a factor 2 for one component of g, and put psi_{y,k}=h(2^k)^{-1}phi_{y,k}. So
int psi_{y,k}dmu=0, int psi_{y,k}^2dmu<=h(2^k)^{-1}, int int(psi_{y,k}(x)-psi_{y,k}(x'))^2|x-x'|^{-n-1}dmu dmu<=2D(2^k)2^{-k}h(2^k)^{-1}.
Let T_kf(y)=1_{B(z,r_1)}(y)int f psi_{y,k}dmu. As int a psi_{y,k}dmu=0 and supp psi_{y,k} in B(z,2r_1), it is enough to show sum_{k in K0}||T_kf||^2<=C(Lambda/eps_0)||f||^2 in L^2(mu). Clearly ||T_k||<=C. Let k'<=k, both in K0. For the mean m(y') of psi_{y,k} over B(y',2^{k'}),
T_kT_{k'}^*f(y)=int f(y')int psi_{y',k'}(x)(psi_{y,k}(x)-m(y'))dmu(x)dmu(y'), so by the Cauchy-Schwarz inequality
|T_kT_{k'}^*f(y)|^2<=int_{B(y,2^{k+1})}|f|^2dmu . h(2^{k'})^{-1}int int_{B(y',2^{k'})}|psi_{y,k}-m(y')|^2dmu dmu(y').
The last double integral with its factor is at most Ch(2^{k'})^{-1}int int_{|x-x'|<=2^{k'+1}}|psi_{y,k}(x)-psi_{y,k}(x')|^2dmu dmu<=Ch(2^{k'})^{-1}2^{k'(n+1)}D(2^k)2^{-k}h(2^k)^{-1}=C(D(2^k)/D(2^{k'}))2^{k'-k}h(2^k)^{-1}.
Integrate over y: ||T_kT_{k'}^*||^2<=C(Lambda/eps_0)2^{k'-k}. So the norm of the matrix (||T_kT_{k'}^*||)_{k,k'} on l^2 is at most C(Lambda/eps_0)^{1/2}, and this bounds the norm of f->(T_kf)_k squared. []

## 5. Proof of Theorem 6
Let nu in M_int(0). By Lemma 2.1(b) there are x_j in supp nu, r_j->oo with nu_{x_j,r_j}->cH^n|_V. So there are e_j->0, I_j->oo with H(y,2^ir_j)<=e_j for y in supp nu cap B(x_j,r_j), 0<=i<=I_j. For t<=r_j let H^(y,t)=max(sup{2^{-i/2}H(y,2^it): i>=0, 2^it<=2^{I_j}r_j}, (t2^{-I_j}/r_j)^{1/2}). By Lemma 3.1(i) (rescaled) H^(y,t/2)<=2^{-1/2}H^(y,t) as long as H(y,.)<=delta_1 on [t,2^{I_j}r_j]. By induction, for large j,
(5.1) H^(y,2^{-k}r_j)<=2^{-k/2}e_j', e_j'=max(e_j,2^{-I_j/2}), for all k>=0 and *all* y in supp nu cap B(x_j,r_j).
The sum of these numbers over k is at most Ce_j'. As in [D1], Lemma 6.1(b), it follows that |pr_{V^perp}(x-y)|<=eps_j|x-y| for x,y in supp nu cap B(x_j,r_j/2), eps_j->0. There are no holes: for y in supp nu cap B(x_j,r_j/2), 0<t<=r_j and z in V with |z-pr_Vy|<=t there is x in supp nu with |x-y|<=3t, |pr_Vx-z|<=eps_j't, eps_j'->0; otherwise a limit of rescaled measures would be a measure in K_int with support in V and a hole, against Lemma 2.1(c).
Hence the image of supp nu cap B(x_j,r_j/2) under pr_V contains V cap B(pr_Vx_j,r_j/8) (a nearest point argument), and pr_V is bi-Lipschitz on supp nu cap B(x_j,r_j/2) with constant <=2. So for every t<=r_j the maximal number of points of supp nu cap B(x_j,r_j/2) with mutual distances >t is comparable to (r_j/t)^n, with constants depending on n only, and by (G2) h(r_j) is comparable to (r_j/t)^nh(t), with constants depending on n, d, C_0.
So D(t) is comparable to D(r_j) for all t<=r_j. As r_j->oo, D(t) and D(t') are comparable for all t,t'>0. []

## 6. Proof of Theorem 5
Let mu be a finite measure with (G2), (L) for r<=r_0, R_mu bounded, and D^*:=limsup_{r->0}D(r)>0. mu has no atoms by (L), so boundedness gives mu(B(x,r))<=Lambda r^n for all balls. Let g be as in Section 3. (For mu=H^n|_E, 0<H^n(E)<oo, D^*>0 holds because limsup_{r->0}(2r)^{-n}H^n(E cap B(x,r))>=2^{-n} at H^n-almost every x in E.)
**Step 0 (flat balls).** Let x in supp mu be a point with lim_{r->0}h(r)^{-1}int_{B(x,r)}|g-g(x)|^2dmu=0; mu-almost every x has this property. Take r_j->0 with D(r_j)>=D^*/2. For every fixed i, D(2^ir_j) is bounded below, and |int phi g dmu|=|int phi(g-g(x))dmu|<=h^{1/2}(int_{B(x,2^ir_j)}|g-g(x)|^2dmu)^{1/2} for phi in Te(x,2^ir_j), so o(x,2^ir_j)->0.
So after passing to a subsequence the rescaled measures h(r_j)^{-1}mu(x+r_j.) converge to a measure nu != 0 in M_int(0) (for slightly worse constants). By Theorem 6 the density of nu is comparable at all scales. Hence there is eps_1>0, eps_1=cD^* with c depending only on n, d, C_0, k_1, c_1, such that for every fixed rho>0: D(rho r_j)>=eps_1 for j>=j(rho).
Let eps_0=c_2eps_1 with a constant c_2 in (0,1) of the same kind (chosen in Step 3), and let K_0, delta_1, r_*, A_* be the constants of Lemma 3.1(ii) for this eps_0. Let e_0>0 be small and I>=K_0 large (chosen in Step 3, depending on mu, eps_0). By Lemma 2.1(b), for nu, there are z in supp nu and rho>0 such that nu is so flat near z that, with points y_j in supp mu, (y_j-x)/r_j->z, rho_j the largest power of 2 below rho r_j, B_j=B(y_j,rho_j), for j large
(6.1) H(y,2^irho_j)<=e_0, o(y,2^irho_j)<=1/j', D(2^irho_j)>=eps_1 for all y in supp mu cap B_j and 0<=i<=I, with j'->oo as j->oo.
**Step 1 (good centres).** Let t_0 be the largest dyadic t<rho_j with D(t)<eps_0; t_0=0 if there is none. By Lemma 4.1 (r_1=rho_j, a=g(x)) sum_{2t_0<=2^k<=rho_j}int_{B_j}o(y,2^k)^2dmu<=C(mu,eps_0)int_{B(y_j,2rho_j)}|g-g(x)|^2dmu=eta_jh(rho_j), eta_j->0. So Y_j={y in supp mu cap B_j: sum_{2t_0<=2^k<=rho_j}o(y,2^k)^2<=eta_j^{1/2}} satisfies mu(B_j minus Y_j)<=eta_j^{1/2}h(rho_j).
**Step 2 (decay at good centres).** Let y in Y_j, t_k=2^{-k}rho_j, H^_k=max(sup{2^{-i/2}H(y,2^it_k): i>=0, 2^it_k<=2^Irho_j},(t_k2^{-I}/rho_j)^{1/2}), o^_k=sup{2^{-i/2}o(y,2^it_k): i>=0, 2^it_k<=2^Irho_j}. By Lemma 3.1(ii) H^_{k+1}<=2^{-1/2}max(H^_k,A_*o^_k) as long as t_k>=2t_0, H(y,.)<=delta_1 and o(y,.)<=A_*^{-2} on [t_k,2^Irho_j]. Hence
H^_k<=2^{-k/2}H^_0+A_* sum_{k'<k}2^{-(k-k')/2}o^_{k'}. For small e_0, large I and then large j the right side is <=delta_1, so the induction can be continued to all k with t_k>=2t_0, and
(6.2) sum_{k: t_k>=2t_0}H(y,t_k)^2<=C(e_0^2+2^{-I}+A_*^2(I/j'^2+eta_j^{1/2}))=:delta' for all y in Y_j.
**Step 3 (no dip below).** We show t_0=0 for large j. Suppose t_0>0 and put tau=2t_0/rho_j<=1. Let mu'(A)=h(rho_j)^{-1}mu(B(y_j,rho_j/2) cap (y_j+(rho_j/2)A)), a measure supported in the closed unit ball B_1, mu'(B_1)>=c. For z in supp mu', y=y_j+(rho_j/2)z and tau<=r<=2 the number beta(z,r)^2=inf_Wr^{-n-2}int_{B(z,r)}dist(.,W)^2dmu' satisfies
beta(z,r)^2<=C(D(r rho_j)/D(rho_j))H(y,r rho_j)^2<=C(Lambda/eps_0)H(y,r rho_j)^2 (up to a change of r by a factor in [1/2,2]). By (6.2) and Step 1
mu'({z: int_tau^2 beta(z,r)^2dr/r>M})<=Gamma, with M=C(Lambda/eps_0)delta', Gamma=eta_j^{1/2}.
Moreover mu'(B(z,tau))<=b tau^n for z in supp mu', b=C D(2t_0)/D(rho_j). *Theorem of Edelen, Naber and Valtorta (arXiv:1612.08052, Corollary 2.13(U), with the covering pair (supp mu', r_x=tau) and k=n):* then mu'(B_1)<=c(d)(b+M)+Gamma.
Choose e_0 small and I large (depending on Lambda/eps_0, A_*, delta_1), and then j large, so that c(d)M+Gamma<=c/2. We get b>=c/(2c(d)), that is, D(2t_0)>=c_3D(rho_j)>=c_3eps_1 with c_3=c_3(n,d,C_0)>0. But D(2t_0)<=CD(t_0)<C eps_0=C c_2eps_1. If c_2 is chosen with C c_2<c_3, this is a contradiction. So t_0=0:
(6.3) D(t)>=eps_0 for all t<=rho_j (one large fixed j). In particular liminf_{r->0}D(r)>0.
**Step 4 (rectifiable pieces).** Now (6.2) holds with t_0=0: sum_{k>=0}H(y,t_k)^2<oo for y in Y_j, and eps_0<=D(t)<=Lambda C for t<=rho_j. So int_0^1beta_mu(y,r)^2dr/r<oo for y in Y_j, and the upper density of mu is positive and finite. By the theorem of Azzam and Tolsa (GAFA 25 (2015), 1371-1412, Theorem 1.1), applied to the restriction of mu to Y_j, this restriction is n-rectifiable. Moreover mu(Y_j)>=mu(B_j)/2 for large j.
**Step 5 (all of mu).** By (6.3) and (G1) mu is comparable to the restriction of H^n to supp mu, so H^n(supp mu)<oo. Let U in supp mu be the purely unrectifiable part, mu=mu|_{U}+(n-rectifiable part), and suppose mu(U)>0. In Step 0 choose x in U that is also a density point of U with respect to mu. With the sequence r_j, the balls B_j lie in B(x,C_*r_j) and mu(B_j)>=c_*mu(B(x,C_*r_j)), where C_*, c_*>0 do not depend on j (rho is fixed). mu(Y_j cap U)=0 since Y_j carries a rectifiable restriction.
So mu(B(x,C_*r_j) minus U)>=mu(Y_j)>=(c_*/2)mu(B(x,C_*r_j)) for all large j, against the choice of x. So mu(U)=0. []

## 7. Remarks, ledger, literature
**7.1** If (L) fails, that is, k_1=0, two facts are missing: the bound (1.1') for the energy of the small scales (for an (n-1)-flat range every scale has the same energy) and the strong convergence of the heights in such ranges (many parallel sheets at small mutual distances are possible at leading order). I have no proof and no example there.
**7.2** For AD-regular mu Theorem 5 says: R_mu bounded implies n-rectifiable, in every codimension. This is the qualitative form of the theorem of the preprint DOI 10.83295/x64v-efgw (24 September 2026); the scheme (touching ball, dimension reduction, propagation of flatness) is the one of that preprint and of Vihtila; new here are the weaker hypothesis (no lower density bound, only (G2) and (L)), Lemma 1.1, and the use of the test class Te(y,t) and of the quantitative Reifenberg theorem to exclude dips of the density.
**Ledger.** Lemma 1.1, Lemma 2.1, Lemma 3.1, Lemma 4.1, Theorems 5 and 6 [proved, with the two quoted theorems]. The case k_1=0 [open].
**Steps an auditor should attack first.** 1. Lemma 1.1(c): the spaces W_j, the sign of the divergence; (d): passage to the limit and Psi=0 on {g>0}. 2. Lemma 2.1(c): density of the test functions. 3. Lemma 3.1: renormalized form, the error N(phi), scales near R_j. 4. Lemma 4.1: the estimate of T_kT_{k'}^*. 5. Section 6: order of the constants eps_1, eps_0, (K_0,delta_1,r_*,A_*), (e_0,I), j; the use of Corollary 2.13 of Edelen-Naber-Valtorta (ambient dimension d, k=n, hypothesis in the weak form).
