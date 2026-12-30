Curated by Paata Ivanisvili

# Zero fields near k-planes: regularity at every point, all dimensions, s not an integer (constructor E, Theorem K*)

Started 30 December 2026, 09:17 AM PT; **version 2, 10:10 AM PT.** Version 1 (constructor_E_K.md, md5 f46966753aa2de1f1540f34464afe2de) passed the hostile audit EX/n045_EK_audit_hostile.md: valid with fixes, all of them cosmetic, statements unchanged. This version contains all five fixes; the list is in Section 7. [L] = constructor_E_L_v2.md (Theorems L, K; notation, states, Z, fl_n, (NM), Lemma 1.1, Section 2, Lemma 4.2, Proposition 5.3 are used), [N] = constructor_E_N.md. int = integral, oo = infinity.

## 0. Statement
1<s<d, s not an integer, k=ceil(s)<=d, alpha=k+1-s, so **1<alpha<2**, a=s-k=1-alpha in (-1,0). Tame zero fields, states S=(lambda,sigma), S^{x,r}, m_r(x), Z, F_k, fl_k as in [L], Sections 0, 1, 3. By [L], Theorem K(a), (NM) holds: no state in Z is a multiple of H^{k-1} on a (k-1)-plane.

> **Theorem K*.** For every omega>0 there is w=w(omega,s,d)>0 such that: if nu is tame (for example nice and reflectionless), z_0 in supp nu, r_0>0 and fl_k(nu^{z_0,r_0})<w, then fl_k(nu^{x,r})<omega for **all** x in supp nu cap B(z_0,r_0/2) and all 0<r<=r_0/2.

> **Corollary K1.** For every eta>0 there are w, C depending on eta, s, d with: if fl_k(nu^{z_0,r_0})<w, then D(x,r)<=C(r/r_0)^{k-s-eta}(D+A)(z_0,r_0) for all x in supp nu cap B(z_0,r_0/2), 0<r<=r_0/2. So no density peak lies below a place that is close to a k-plane; near such a place the s-Riesz field of nu is Hoelder continuous and vanishes on supp nu.

> **Theorem 2 (Liouville theorem on R^k).** There is omega_1(s,d)>0 such that: if (lambda,0) in Z, lambda != 0, supp lambda in R^k, and fl_k(S^{x,t})<=omega_1 for all x in supp lambda, t>=2, S=(lambda,0), then lambda=c dx.

All constants depend on s and d; they are not bounded as s tends to an integer from either side. They come from compactness arguments and are not explicit.

(No statement is made about the scales t<2 in the hypothesis of Theorem 2. In Theorem K(b) of [L] the conclusion is only for a set of positive measure.)

## 1. Reduction to Theorem 2
**Lemma 1.1 (no stray points).** If nu_j are tame, nu_j^{0,1}->(c_kH^k|_V,0) in F_k, y_j in supp nu_j, |y_j|<=1, then dist(y_j,V)->0.
*Proof.* Let nu_j be normalized (m_1(0)=1) and suppose y_j->y, dist(y,V)=2q>0. Then nu_j(B(y_j,q))->0, while int_{|x-y_j|>q}|x-y_j|^{-s-1}dnu_j is comparable to 1 (constants depend on q). We apply Steps 1 to 4 of the proof of [L], Proposition 5.3, to the places (y_j,q). They give z_j in B(y_j,q) and r_j->0 such that m_{r_j}(z_j)<=C_qr_j^{s+1}, the states nu_j^{z_j,r_j} have a limit S=(lambda,sigma) with lambda != 0 (subsequence), and (by the bounds in Step 1 and Step 4 there)
(1.1) int_{r_j<|x-z_j|<q/2}|x-z_j|^{-s}dnu_j(x)->0.
[In Step 4, with the unit r' of Step 1, the shell of radius r_i=p^i contributes at most C r_if_i(q), and sum_i r_i4^{-(i_1-i)}<=C(4p)^{i_2}4^{-i_1}->0 because p<1/8; the shells of radius between r' and q contribute at most C nu_j(B(y_j,2q))->0 by the choice of l in Step 1.]
Let c_j be the vector with R_{nu_j}(X)=c_j.int X dnu_j; c_j->0, because the limit is a plane through 0. Let F_j=int_{|x-z_j|>r_j}(K(z_j-x)-1_{|x|>1}K(-x))dnu_j(x)-c_j. The vector c of [L], Lemma 1.1(c), for the state nu_j^{z_j,r_j} is -(r_j^s/m_{r_j}(z_j))F_j, up to a bounded term, and it is bounded, because these states converge and lambda != 0. So |F_j|<=C m_{r_j}(z_j)r_j^{-s}<=C r_j->0.
On the other hand, by (1.1) and weak convergence (the tails at infinity are uniformly small) F_j converges to the field of c_kH^k|_V at the point lim z_j, whose distance from V is at least q. This field is not 0: it is c'x_*|x_*|^{k-s-1}, x_* the normal component, c'>0. Contradiction. []

**1.2 The first failing scale.** Suppose that Theorem K* is false for some omega; we may assume omega<=omega_1, omega<=d_1 (Lemma 1.3 below). Then there are tame nu_j with fl_k(nu_j^{0,1})->0, and x in supp nu_j cap B(0,1/2), r<=1/2 with fl_k(nu_j^{x,r})>=omega. Let rho_j(x)=sup{t<=1/2: fl_k(nu_j^{x,t})>=omega} (0 if there is no such t).
By Lemma 1.1 and the continuity of (S,x,t)->S^{x,t}, for fixed t the numbers fl_k(nu_j^{x,t}) tend to 0 uniformly for x in supp nu_j cap B(0,3/4). So tau_j=sup{rho_j(x): x in supp nu_j, |x|<=3/4}->0. Let K_j=tau_j^{-1/2}/8. Start with a point x, |x|<=1/2, rho_j(x)>0. If there is x' in supp nu_j cap B(x,K_jrho_j(x)) with rho_j(x')>2rho_j(x), replace x by x', and so on. The radii double and are <=tau_j, so the procedure stops, and all points stay in B(0,3/4), since the sum of the steps is at most 2K_jtau_j<=1/4. We obtain x_j, r_j=rho_j(x_j)->0 with
(1.2) rho_j(x)<=2r_j for all x in supp nu_j cap B(x_j,K_jr_j), fl_k(nu_j^{x_j,r_j})=omega.
Let S=(lambda,sigma) be a limit of nu_j^{x_j,r_j}. Then fl_k(S)=omega, and fl_k(S^{x,t})<=omega for all x in supp lambda, t>=2, since K_j->oo and r_j->0. If omega is small, m_{2t}(x)<=2^{k+eta}m_t(x) for these x, t, with k+eta<s+1; as m_t>=t^{s+1}sigma(sphere), sigma=0.
**Lemma 1.3.** There are r_* in (0,1/2), d_1>0 (depending on s, d) such that for S'=(lambda',0) in Z with fl_k(S')<=d_1: h_0(S'^{0,r_*})<=h_0(S')/2, h_0(S')^2=inf_W int dist(y,W)^2(1+|y|)^{-s-3}dlambda'(y), W over the affine k-planes.
*Proof.* This is [L], Lemma 4.2, for the centre 0 in place of a subcube. In its proof, (i)-(iv) use only Lemma 1.1 of [L] and Theorem N, so they hold for elements (lambda',0) of Z. In (v) the subcube is replaced by the ball B(0,r_*): since the limit plane is a linear subspace, dist(0,W_j)->0, so m_{r_*}(0)>=c r_*^k and h_0(S_j^{0,r_*})^2<=(1+o(1))C_3r_*^{s+1-k}h_0(S_j)^2. []
For x in supp lambda, t>=2 we get h_0(S^{x,r_*t})<=h_0(S^{x,t})/2. Since h_0<=1, h_0(S^{x,2})<=2^{-i}h_0(S^{x,2r_*^{-i}})<=2^{-i} for all i. So h_0(S^{x,2})=0: **supp lambda lies in a k-plane W.** By Theorem 2 lambda=cH^k|_W. Lemma 1.1, applied to nu_j^{x_j',Qr_j} with x_j' in supp nu_j, (x_j'-x_j)/r_j->x' in W, and large Q, gives 0 in W. So fl_k(S)=0, against fl_k(S)=omega. This proves Theorem K*, given Theorem 2. []
*Proof of Corollary K1.* If omega is small, |log_2(m_{2r}(x)/m_r(x))-k|<=eta for all x, r in Theorem K*; so m_r(x)<=C(r/r_0)^{k-eta}m_{r_0}(x), and m_r is comparable to r^s(D+A). The field: shells of radius r contribute at most C r^{k-s-eta}. It vanishes on supp nu, because it is continuous and vanishes nu-almost everywhere. []

## 2. Planar states at small scales
In Sections 2 to 5 all measures lambda live on R^k (n=k in [L], Section 2); U, V=U(.,0), E(z,r), H(z,r), M(z,r), I_g(z,r), W_g(z,r), mu_r(z)=r^{1-s}lambda(B(z,r)), u(z,r)=int_0^r mu_tdt/t as there. Phi(z,r)=r^{1-s}E(z,r) is non-decreasing in r ([L], (2.3)).
**Lemma 2.1 (decay at every point).** There are gamma_1 in (0,1/2) and C (depending on s) with Phi(z,r)<=C(r/R)^{2 gamma_1}Phi(z,R) for all planar states, z in R^k, 0<r<=R. Hence V is continuous, and |V(x)-V(z)|<=C(|x-z|/R)^{gamma_1}Phi(z,4R)^{1/2} for |x-z|<=R.
*Proof.* We show: there is r_1 in (0,1/8) with Phi(z,r_1R)<=Phi(z,R)/2 always. If not, after a translation, a dilation and a multiplication there are potentials U_j of zero fields with Phi_j(0,1)=1, Phi_j(0,1/j)>=1/2; subtract constants, so that U_j has mean 0 on B_1. By (2.1) of [L] lambda_j(B(0,3/4))<=C.
Write U_j=U_j'+F_j, U_j' the potential of lambda_j|B(0,3/4), F_j even and L_a-harmonic in B_{3/4}, so |grad F_j|<=C in B_{5/8}. The zero field equation is (n1) of Theorem N for lambda_j|B(0,3/4) in Omega=B(0,5/8) with a bounded field G. (Theorem N is applied in R^d to lambda_j|B(0,3/4), regarded as a measure on R^k in R^d; the normal components of K(x-y) vanish on R^k, so G is tangential.) By Theorem N (homogeneous form, [L], (1.1)) the energy of the pairs at distance <t in B(0,1/2) is at most C t^{z_0}. So a subsequence of U_j converges strongly in H^1(B_{1/2},|y|^adX) to a zero field U in B_{1/2} with Phi(0,r)>=1/2 for 0<r<1/2.
By the same argument the functions U(rX)-const converge for a sequence r->0 to a zero field U_0 on R^{k+1} with Phi_0(0,.)=phi_0>=1/2 constant. By (2.3) of [L] d_rho U_0=0. For radial zeta in C_c^oo: c_0int zeta dlambda_0=int|y|^a grad U_0.grad zeta dX=0. So lambda_0=0, U_0 is L_a-harmonic in R^{k+1} and constant along rays, hence constant, phi_0=0: a contradiction.
Iteration gives the decay of Phi; with (2.4), (2.5) of [L] and Morrey's lemma (|y|^a is an A_2 weight) U is Hoelder continuous with the stated bound. []

Let **K** be the set of the planar states S=(lambda,0) in Z with fl_k(S^{0,t})<=omega_1 for all t>=1; omega_1 is small, to be fixed. K is compact, and lambda != 0 on K, so by Lemma 1.1 of [L] E(z,2) is bounded for S in K, |z|<=400.
**Lemma 2.2 (uniform correlation exponent).** For every eta>0 there is C_eta with int_{|z|<=200}lambda(B(z,r))^2dlambda(z)<=C_eta r^{2k-eta} for all S in K, 0<r<=1.
*Proof.* *Start.* For |z|<=400 lambda(B(z,r))<=C r^{s-1}, and int_{|z|<=400}U_rdlambda<=C r^{z_0} ([L], Lemma 1.1). As lambda(B(z,r))<=r^{s-1}U_r(z), the integral over |z|<=400 is at most C r^{2s-2+z_0}.
*Induction.* Suppose that the integral over |z|<=q is at most C r^{tau'} for all S in K, r<=1, tau'>2s-2. Let tau'<tau<=tau'+1/2, tau<2k, tau/2 not an integer. *Claim: the integral over |z|<=q-1 is at most C r^tau.* After finitely many steps this proves the lemma (start with q=400).
Let chi=chi_0<=chi_1<=...<=chi_5 be cut-off functions as in the proof of [L], Proposition 2.1, chi=1 on B(0,q-1), supp chi_5 in B(0,q), f_S(r)=int chi lambda(B(z,r))^2dlambda. Suppose there are S_j in K with A_j=sup_{r<=1}r^{-tau}f_{S_j}(r)->oo. By [L], Proposition 2.1 and (NM), g(O)=alpha for bounded O; since lambda(B(z,r)) increases with r, r^{-tau}f_{S_j}(r)->0 as r->0 for each j. So the supremum is attained at some r_j, and r_j->0. With g=tau/2-(s-1) in (0,alpha), g'=tau'/2-(s-1)>=g-1/4:
(2.1) int chi mu_r^2dlambda_j<=A_jr^{2g} for r<=1, with equality for r=r_j; int chi_5mu_r^2dlambda_j<=C r^{2g'}.
As in Step 2 there, now for fixed r (Minkowski's inequality in place of Hardy's; every step from chi_i to chi_{i+1} brings a factor r, and r.r^{2g'}<=r^{2g+1/2}): the mean over r in [rho,2rho] of int chi[r^{1-s}E+r^{-s}H]dlambda_j is at most C sup_{q'>0}min(q',1/q')^{e}q'^{-2g}int chi mu_{q'rho}^2dlambda_j+C(rho^{2g+1/2}+rho^4)<=C A_jrho^{2g}, with some e>0 depending on g; the last two terms are o(A_jrho^{2g}) for rho<=1, because 2g<4 and A_j->oo.
As in Step 3, int_0^1 r^{-s-2g}|int chi M(z,r)dlambda_j|dr<=C int_0^1r^{2g'-2g}dr<=C. For fixed j integrate (2.7) of [L] over (rho_0,1) against chi dlambda_j and let rho_0->0 along a sequence with int chi W_g(z,rho_0)dlambda_j->0 (it exists, because g<alpha=g(O) for S_j and by the energy estimate). As int chi W_g(z,1)dlambda_j<=C on K (after a mean over the upper end in (1,2)), we get uniformly in j
(2.2) int_0^1 int chi(z)rho^{1-s-2g}I_g(z,rho)dlambda_jdrho<=C.
So at the scale r'=r_j->0, where r'^{-tau}f_{S_j}(r')=A_j, the I_g-part over [r'/i',i'r'] is at most C=o(A_j) for every i'. Now Steps 4 and 5 of the proof of [L], Proposition 2.1, apply (with the probability density chi mu_{r'}(z)^2dlambda_j/int chi mu_{r'}^2dlambda_j; the tails of m_{r'} are controlled by (2.1), because g<2): there are z with S_j^{z,r'}->(lambda',sigma'), lambda'(B(0,1))>0, and lambda' is homogeneous of degree s-1+g=tau/2 about lambda'-almost every point. Hence lambda'=c'H^{n'} on an affine subspace with n'=tau/2, but tau/2 is not an integer. []
**Lemma 2.3 (pairs at small distance).** For S in K: int_0^1rho^{-k-alpha}int int_{|x|<=100,|x-z|<rho}|V(x)-V(z)|dlambda(x)dlambda(z)drho<=C.
*Proof.* |V(x)-V(z)|<=C[u(x,rho)+u(z,rho)+(rho^{1-s}E(z,3rho))^{1/2}] for |x-z|<rho. So the inner integral is at most C rho^{s-1}int_{|z|<=101}[mu_{4rho}^2+u(z,4rho)^2+rho^{1-s}E(z,3rho)]dlambda<=C_eta rho^{s-1+2alpha-2eta} (mean over rho in dyadic intervals; Lemma 2.2 and the energy estimate in its proof with tau=2k-2eta). Since s-1+alpha=k, the integrand is at most C rho^{-2eta}. []

## 3. The structure of lambda in Theorem 2
From now on S=(lambda,0) is as in Theorem 2, E=supp lambda, eta>0 is small (eta<=min(alpha-1,2-alpha,k-s)/100), and omega_1=omega_1(eta) is so small that for a planar state S' with fl_k(S')<=omega_1:
(3.1) |log_2(m_2^{S'}(0)/m_1^{S'}(0))-k|<=eta, |V'(y)-V'(0)|<=C for |y|<=10^3, and every ball B(p,1/50), p in R^k, |p|<=1, has positive lambda'-measure (dist(0,R^k)=0, and by compactness).
Put rho(x)=sup{t>0: fl_k(S^{x,t})>=omega_1} for x in E (0 if there is no such t); after replacing omega_1 in the hypothesis by a slightly smaller number we have rho(x)<=2, and fl_k(S^{x,rho(x)})=omega_1 if rho(x)>0.
**3.1 Densities.** Let th(x)=m_2(x). By (3.1), for x in E and rho(x)<=t<=t': (t'/t)^{k-eta}/C<=m_{t'}(x)/m_t(x)<=C(t'/t)^{k+eta}. In particular th(x)<=C th(0')(1+|x|)^{2 eta} for a fixed point 0' in E, |0'|<=C. For x in E, y in R^k, |x-y|<=10^3t, t>=max(rho(x),0+):
(3.2) |V(y)-V(x)|<=C t^{1-s}m_t(x)<=C th(x)t^{alpha-eta} for t<=2.
**3.2 Failing balls.** By Vitali's lemma there are disjoint balls B(c_i,rho_i), rho_i=rho(c_i)>0, c_i in E, such that every ball B(x,rho(x)), x in E, rho(x)>0, lies in some B_i:=B(c_i,5rho_i) (closed balls). If p is in R^k but not in E, let q in E be a nearest point, a=|p-q|; the ball B(p,a/2) is free of E, so by (3.1) fl_k(S^{q,a})>omega_1, rho(q)>=a, and p lies in B(q,rho(q)). Hence **a point of R^k that lies in no B_i is in E, and rho=0 there** (a *good* point).
**3.3 V changes only across failing balls.** *Claim:* for all x,z in R^k
(3.3) |V(x)-V(z)|<=sum over the i with B_i cap [x,z] != empty of osc_{B_i}V, osc_{B_i}V<=C th(c_i)rho_i^{alpha-eta}.
*Proof.* The second bound is (3.2) with t=rho_i. V is continuous (Lemma 2.1), so V([x,z]) is an interval that contains V(x), V(z). It is covered by the sets V(B_i cap[x,z]) and V(G), G=the good points of [x,z]. For p in G (3.2) holds for all t in (0,2], so |V(y)-V(p)|<=C'|y-p|^{alpha-eta} for |y-p|<=1, with C' uniform on [x,z]. Divide [x,z] into N equal parts; the parts that meet G have images of total length at most C'N(|x-z|/N)^{alpha-eta}->0 as N->oo, since alpha-eta>1. So V(G) has measure 0. []
*Consequence (growth).* The balls B(c_i,rho_i) are disjoint, so at most C(1+L)2^j of the balls B_i with 2^{-j}<rho_i<=2^{1-j} (j>=0) meet a segment of length L. As alpha-eta>1,
(3.4) |V(x)-V(z)|<=C sup{th(c_i): B_i cap[x,z] != empty}(1+|x-z|) for all x,z in R^k.
**3.4 Representation; bounded densities.** Let P(X,x')=c_P y^alpha(|x-x'|^2+y^2)^{-(k+alpha)/2}, X=(x,y), y>0, be the Poisson kernel for div(|y|^a grad .) (c_P such that int P(X,x')dx'=1), and P[V] the even function with P[V](x,y)=int P(X,x')V(x')dx' for y>0. By (3.4) and 3.1 |V(x')|<=C(1+|x'|)^{1+2eta}, and 1+2eta<alpha, so the integral converges.
U-P[V] is L_a-harmonic for y>0, vanishes for y=0, and is O(|X|^{alpha+2eta}) at infinity (as U is, by 3.1). By the Liouville theorem in the half-space (the homogeneous solutions with zero boundary values have the degrees alpha, alpha+1, ...) U-P[V]=-th_0U_1, U_1=c_1|y|^alpha, where -div(|y|^a grad(-U_1))=c_0dx. So
(3.5) U=U_f+P[V], U_f=-th_0c_1|y|^alpha, lambda=th_0dx+mu', mu'=c_2(-Delta)^{alpha/2}V in the sense of distributions, with a constant th_0>=0.
Testing (3.5) with a bump function of size t at x in E we get from |V(x')-V(x)|<=C th^(1+|x-x'|)(1+|x|+|x'|)^{2eta'}, whenever th(y)<=th^(1+|y|)^{2eta'} on E,
(3.6) |m_t(x)-c t^kth_0|<=C th^(1+|x|)^{2eta'}t^{k+1-alpha+2eta'}, t>=2.
(The test function is g(u)=(1+|u|/t)^{-s-1}; s+1>k, and |(-Delta)^{alpha/2}g(u)|<=C t^{-alpha}min(1,|u|/t)^{1-alpha}(1+|u|/t)^{-k-alpha}, which is integrable against (1+|u|)^{1+2eta'}.)
*th_0>0:* otherwise m_t(x)<=C_xt^{k+1-alpha+2eta}, against m_t(x)>=c_xt^{k-eta}. *Upper bound:* by 3.1 th(x)<=C t^{eta-k}m_t(x). Choose t with t^{alpha-1-2eta'}=(2+th^/th_0)(1+|x|)^{2eta'}; then th(x)<=C th_0t^eta<=C th_0(2+th^/th_0)^{1/4}(1+|x|)^{eta'/2}.
Iterating (eta'=eta, eta/4, ...; the constants th^/th_0 stay bounded) we get th(x)<=C th_0 on E, C=C(s,d). Then (3.6) with eta'=0 and a fixed large t gives th(x)>=c th_0. Multiply lambda by a constant: **th_0=1, c<=th(x)<=C for x in E.** So (3.3), (3.4) hold with th=1, and for x in E
(3.7) lambda(B(x,t))<=C t^{k-eta} for rho(x)<=t<=1, lambda(B(x,t))<=C t^k for t>=1, m_{rho_i}(c_i)>=c rho_i^{k+eta}.

## 4. Counting pairs with different potential
Put b=min(1,alpha-1)-4eta>4eta. N^b(U')=sum of rho_i^{k+b} over the i with c_i in U'. T>=60 is a large number (fixed in Section 5); C does not depend on T, C_T does.
**4.1 Smoothing.** For x in E that lies in some B_i choose l(x) with x in B_{l(x)}; so E_l={x: l(x)=l} are disjoint, E_l in B_l. The other points of E are good (3.2). Let lambda^# be the measure (lambda restricted to the good points)+sum_l lambda(E_l)|B_l|^{-1}1_{B_l}dx; that is, x in E_l is replaced by a random point x^# with the uniform distribution on B_l, and x^#=x for good x. *Claim:*
(4.1) lambda^#(B(y,t))<=C t^{k-2eta} for 0<t<=1, <=C t^k for t>=1, for all y in R^k; the same holds for dx.
*Proof.* If B(y,t) contains a good point x, lambda(B(y,t))<=lambda(B(x,2t)), use (3.7). For the l with B_l cap B(y,t) != empty and rho_l>=t, 2^{-j}<rho_l<=2^{1-j}: the sets E_l are disjoint and lie in B(c_{l'},C2^{-j}) for one of these l'; so their total mass is at most C2^{-j(k-eta)}, and their contribution to lambda^#(B(y,t)) is at most C2^{-j(k-eta)}(t2^j)^k; the sum over j with 2^{-j}>=t/2 is at most C t^{k-eta} (for rho_l>=1 replace by C t^k).
For those with rho_l<t all E_l lie in B(c_{l'},C t) for one of them, whose mass is at most C t^{k-eta}. []
**4.2 Pairs that see B_i.** For rho>=rho_i let T_i(rho) be the set of the pairs (x,z) with |x-z|<rho and [x,z] cap B_i != empty. Then
(4.2) (lambda^# x lambda^#)(T_i(rho))<=C max(rho,1)^{2eta}rho^{k+1-2eta}rho_i^{k-1-2eta}, and the same with one or both factors replaced by dx.
*Proof.* By symmetry let |x-c_i|<=|z-c_i|=:t<=rho+5rho_i. If t<=20rho_i, both points lie in B(c_i,20rho_i); use (4.1). If t>20rho_i, x lies in the tube of radius 15rho_i and length 2t around the line through z and c_i; it is covered by C t/rho_i balls of radius 15rho_i, so its lambda^#-measure is at most C(t/rho_i)rho_i^{k-2eta}. Integrate over z. []
**4.3 Lemma 4.1.** Let R>=20T. *(a)* int_0^{8T}rho^{-k-alpha}int int_{|x-z|<rho, x in B_{2R}}|V(x)-V(z)|dlambda dlambda drho<=C_TN^b(B_{3R}).
*(b)* For T<=rho<=16T: int int_{|x-z|<rho, z in B_{2R}}|V(x)-V(z)|(dlambda+dx)(x)dlambda(z)<=C rho^{k+1}N^b(B_{3R}).
*Proof.* Fix rho and a pair x,z in E, |x-z|<rho. *Case 1:* x in B(c_i,100rho_i) for some i with rho_i>=rho. For given i Lemma 2.3 applies to the state S^{c_i,rho_i}, which is in K by (3.1), if omega_1 is small; by scaling the pairs of Case 1 for this i contribute to (a) at most C rho_i^{-k-alpha+1}m_{rho_i}(c_i)^2(rho_i^{1-s}m_{rho_i}(c_i))<=C rho_i^{k+1-3eta}, because m_{rho_i}(c_i)<=C rho_i^{k-eta} and 1-s-alpha=-k.
*Case 2:* otherwise. If l(x)=l is defined, then rho_l<rho, since x is in B_l. If l(z)=j is defined, then rho_j<rho, because otherwise |x-c_j|<=6rho_j. So |x^#-z^#|<=21rho, and by (3.3)
|V(x)-V(z)|<=osc_{B_l}V+osc_{B_j}V+sum{osc_{B_i}V: [x^#,z^#] cap B_i != empty}; in the last sum rho_i<rho, because x is not in B(c_i,100rho_i) if rho_i>=rho. Take the mean over x^#, z^# and integrate. The first two terms give at most 2 sum_{rho_l<rho}C rho_l^{alpha-eta}lambda(E_l)lambda(B(c_l,6rho))<=C sum_{rho_l<rho}rho_l^{k+alpha-2eta}max(rho,1)^{eta}rho^{k-eta},
the last sum gives, by (4.2), at most C sum_{rho_i<rho}rho_i^{alpha-eta}max(rho,1)^{2eta}rho^{k+1-2eta}rho_i^{k-1-2eta}. All these c_i, c_l lie in B_{3R}.
(b) follows, since here rho>=T>2>=rho_i, so only Case 2 occurs, and rho_l^{k+alpha-2eta}<=C rho_l^{k+b}, rho_i^{k-1+alpha-3eta}<=C rho_i^{k+b}. (For x with the law dx put x^#=x.) (a): multiply by rho^{-k-alpha} and integrate over rho in (rho_l,8T), (rho_i,8T): int_{rho_l}rho^{-alpha-eta}drho<=C rho_l^{1-alpha-eta}, and int_{rho_i}^{8T}max(rho,1)^{2eta}rho^{1-alpha-2eta}drho<=C_T, since 1-alpha-2eta>-1. []

## 5. End of the proof of Theorem 2
Suppose that there is at least one failing ball. N_R:=sum of rho_i^{k+3eta} over c_i in B_R=B(0,R) (closed). As the balls B(c_i,rho_i) are disjoint and rho_i<=2, N_R<=C R^k for R>=1. Also N^b(B_R)<=C N_R, because b>3eta. Fix e in (0,(alpha-1)/4).
**5.1 A failing ball costs.** There are Q>=2, c_1>0 with int_{B(c_i,Q rho_i)}int_{rho_i/Q}^{Q rho_i}rho^{-k-alpha}I_alpha(z,rho)drho dlambda(z)>=c_1rho_i^{k+3eta} for all i.
*Proof.* The state S_i=S^{c_i,rho_i} is in K and fl_k(S_i)=omega_1. For S' in K with fl_k(S')=omega_1 the same integral with c_i=0, rho_i=1 is >=c_1' for some Q: otherwise there is a limit S'' in K with fl_k(S'')=omega_1 for which I_alpha(z,.)=0 for lambda''-almost every z (lower semicontinuity as in Step 5 of [L], Proposition 2.1). Then lambda'' is homogeneous of degree s-1+alpha=k about almost every point, so lambda''=c dx and fl_k(S'')=0, a contradiction.
Scaling: the integral for lambda is m_{rho_i}(c_i)^3rho_i^{-2k} times the one for S_i, and m_{rho_i}(c_i)>=c rho_i^{k+eta}. []
**5.2 Choice of R.** Let R_1 be large. The supremum of t^{-k-e}N_t over t>=R_1 is attained at some R>=R_1, since N_t<=C t^k; it is positive for large R_1. So
(5.1) 0<N_R, N_t<=(t/R)^{k+e}N_R for t>=R.
**5.3 Lower bound.** Let 0<=chi<=1, chi=1 on B_{3R/2}, supp chi in B_{2R}, Lip chi<=C/R. For T<=r<=8T
(5.2) int chi(z)W_alpha(z,r)dlambda(z)>=2 int_0^r int chi(z)rho^{-k-alpha}I_alpha(z,rho)dlambda(z)drho-(C_T/R)N_R.
*Proof.* Note 1-s-2alpha=-k-alpha. For g<alpha integrate (2.7) of [L] over (r',r) and against chi dlambda. By Lemma 2.2 (the states S^{x,2}, x in E, are in K) int chi W_g(z,r')dlambda->0 for a sequence r'->0. Since M is antisymmetric, |int chi M(z,rho)dlambda|<=(C rho/R)int int_{|x-z|<rho,x in B_{2R}}|V(x)-V(z)|dlambda dlambda, so the M-term is at most (C/R) times the integral in Lemma 4.1(a) for all g<=alpha (for rho<=1; C_T for rho>1). Let g->alpha and use Fatou's lemma for I_g. N^b(B_{3R})<=C N_{3R}<=C N_R by (5.1). []
**5.4 Upper bound.** Let V~=P[V] and H~(z,r)=int_{dB_r(z)}|y|^a(V~-V(z))^2dS. *Identity:*
(5.3) W_alpha(z,r)=(r/2)(d/dr)[r^{-k-1-alpha}H~(z,r)]+c_0r^{-k-alpha}int_{B(z,r)}(V(x)-V(z))(dlambda+dx)(x).
*Proof.* With E from [L], (2.6), W_alpha=r^{-k-alpha}[int_{dB_r(z)}|y|^a(U-V(z))B dS+c_0int_{B(z,r)}(V-V(z))dlambda], B=d_rho U-alpha(U-V(z))/r=d_rho V~-alpha(V~-V(z))/r, because U_f is homogeneous of degree alpha about z. The part of the first integral with U_f in place of U-V(z) is, by Green's formula, int_{dB}|y|^a[U_fd_rho V~-(V~-V(z))d_rho U_f]=c_0int_{B(z,r)}(V-V(z))dx, since U_f=0 for y=0 and -div(|y|^a grad U_f)=c_0dx. The part with V~-V(z) is (r^{k+1+alpha}/2)(d/dr)[r^{-s-2alpha}H~], and s+2alpha=k+1+alpha. []
For T'>0 integrate (5.3) over (T',2T') with dr/r, multiply by chi, integrate dlambda(z), and take the mean over T' in (T,2T) with dT'/T'. Call the result J. By Lemma 4.1(b) the second term of (5.3) contributes at most C T^{1-alpha}N_R to J. The first term contributes at most the mean over r=2T' in (2T,4T) of (1/2)r^{-k-1-alpha}int chi H~(z,r)dlambda(z). Write V~-V(z)=G_1+G_2 on dB_r(z), G_1=int_{|x'-z|<4r}P(X,x')(V(x')-V(z))dx'.
*G_1:* by Jensen's inequality and (3.4) G_1^2<=C r int_{|x'-z|<4r}P(X,x')|V(x')-V(z)|dx'. The mean over r of int_{dB_r(z)}|y|^aP(X,x')dS is at most C T^{-1}int_0^{4T}y^ady=C T^a. With Lemma 4.1(b) the contribution to J is at most C T^{-k-1-alpha}T.T^a.T^{k+1}N_R=C T^{2-2alpha}N_R (a=1-alpha).
*G_2:* for |x'-z|>=4r P(X,x')<=C r^alpha|x'-z|^{-k-alpha}. Let D(z,t)=t^{-k}int_{|x'-z|<2t}|V(x')-V(z)|dx'<=C t (t>=1). With t_j=2^jr, j>=2: |G_2|<=C r^alpha sum_jt_j^{-alpha}D(z,t_j), and by the Cauchy-Schwarz inequality G_2^2<=C r^{2alpha}(sum_jt_j^{1-alpha})sum_jt_j^{-alpha}D(z,t_j)<=C r^{1+alpha}sum_jt_j^{-alpha}D(z,t_j). *Claim:*
(5.4) int chi(z)D(z,t)dlambda(z)<=C t(1+t/R)^eN_R for t>=T.
So G_2 contributes at most C T^{-k-1-alpha}T^sT^{1+alpha}sum_jt_j^{1-alpha}(1+t_j/R)^eN_R<=C T^{a+1-alpha}N_R=C T^{2-2alpha}N_R, because s-k=a and 1-alpha+e<0.
*Proof of (5.4).* As in Case 2 of Lemma 4.1: |V(x')-V(z)|<=osc_{B_l}V+sum{osc_{B_i}V: [x',z^#] cap B_i != empty}, l=l(z). The first term gives at most C N^b(B_{3R}). For given i and z^#, t'=|z^#-c_i|<=3t, the x' with |x'-z|<2t and [x',z^#] cap B_i != empty form a set of measure <=C t^k min(1,rho_i/t')^{k-1}. If |c_i|<=8R, then by (4.1)
int_{B_{3R}}min(1,rho_i/|z-c_i|)^{k-1}1{|z-c_i|<=3t}dlambda^#(z)<=C rho_i^{k-1-2eta}t; these i give at most C t N^b(B_{8R}). If d=|c_i|>8R, then t'>=d/2 and lambda^#(B_{3R})<=C R^k; these i give at most C R^k sum_{d=2^mR<=4t}d^{1-k}N^b(B_{2d})<=C R^{-e}sum_{d<=4t}d^{1+e}N_R<=C t(t/R)^eN_R by (5.1). []
**5.5 Conclusion.** Let T>=2Q, R>=20T. By 5.1 the double integral in (5.2) is at least c_2N_R, c_2=c_2(Q,c_1)>0: the regions B(c_i,Q rho_i) x (rho_i/Q,Q rho_i), c_i in B_R, have bounded overlap and lie where chi=1, rho<=2Q. Take the same means of (5.2) as in 5.4: c_3N_R<=J+(C_T/R)N_R<=C(T^{1-alpha}+T^{2-2alpha})N_R+(C_T/R)N_R.
Since alpha>1, we can fix T so large that the first term is <=c_3N_R/4, and then R_1 so large that C_T/R_1<=c_3/4. So N_R=0, against (5.1). Hence there is no failing ball. By 3.2 E=R^k and rho=0 everywhere, by (3.3) V is constant, and by (3.5) lambda=th_0dx. This proves Theorem 2, and with Section 1 Theorem K*. []

## 6. Consequences, remarks, ledger
**Corollary K2 (cascades).** Let P be a transient law of [C]=`riesz-all-dimensions-3/constructor_C.md`, Theorem 4: int_0^oo theta_nu(0,r)^2dr/r<oo almost surely. Then for almost every nu there is R(nu) with fl_k(nu^{0,R})>=w for all R>=R(nu), w=w(s,d)>0: seen from far away, the ray of scales above a density peak is never close to a k-plane. By [L], Theorem K(a), it is never close to an m-plane either.
*Proof.* Almost every nu is tame ([L], proof of Corollary L2: (t1) and (t2) use only (I1), (I2), (4.8), (4.9)). theta_nu(0,r)->0 for r->oo, because theta changes at most by a factor if r changes by a factor 2; so (D+A)(0,R)->0. If fl_k(nu^{0,R})<w, Corollary K1 with z_0=x=0 gives 2^{-s}<=D(0,2)<=C R^{-(k-s-eta)}(D+A)(0,R), which is false for large R. []
**6.1 For the case d=3, 1<s<2 and the team G, R, H, S3, Z.** Let nu be nice and reflectionless and Reg the set of the x in supp nu with fl_k(nu^{x,r})<w for some r>0. By Theorem K* Reg is relatively open in supp nu, and near every point of Reg nu stays omega-close to k-planes at all smaller scales, at **every** point. With Lemma 1.3 the heights decay like r^{gamma}, gamma=log 2/log(1/r_*), so supp nu is locally a k-dimensional C^{1,gamma} surface without holes near Reg [this last sentence is standard and not written out; the Hoelder continuity of the density with respect to H^k needs one more argument]. What Theorem K* does not give: a bound for the size of supp nu minus Reg.
**6.2 Why alpha>1 matters.** The proof uses three times that alpha=k+1-s>1: V has derivative 0 at good points ((3.3)); the growth (3.4) is slower than |x|^alpha (representation (3.5)); far failing balls act on a given place only with the factor T^{1-alpha} (Section 5). For integer s alpha=1 for k=s, and all three fail.
**6.3** Theorem 2 needs (NM): layers of parallel (k-1)-planes in R^k are zero fields that look like Lebesgue measure from far away.

| Claim | Status |
|---|---|
| Lemma 1.1 (no stray points), Lemma 1.3, reduction to Theorem 2 | proved, with [L] |
| Lemma 2.1 (decay of the energy at every point of a planar zero field) | proved, with [N], [L] |
| Lemmas 2.2, 2.3 (uniform correlation exponent) | proved, with [L], Proposition 2.1 and (NM) |
| Section 3 (failing balls, (3.3), (3.5), bounded densities) | proved |
| Lemma 4.1 (pair counting) | proved |
| Theorem 2, Theorem K*, Corollaries K1, K2 | proved |
| 6.1, last part (C^{1,gamma} surfaces) | sketch |

*Not claimed.* N041, N045; anything for places that are not close to a k-plane; explicit constants.
*Steps an auditor should attack first.* (i) (3.3): the image of the good points has measure 0; (3.2) at good points for all small t. (ii) 3.4: growth of V before the densities are known to be bounded; the iteration for th. (iii) Lemma 2.2: maximum of r^{-tau}f, (2.2), exponents g'>=g-1/4. (iv) Lemma 4.1: Case 1/Case 2, the measure lambda^#. (v) (5.2): r'->0, g->alpha, factor 1/R. (vi) (5.3) and the powers of T in 5.4. (vii) (5.4): failing balls far away, choice (5.1) of R. (viii) Lemma 1.1: the bound (1.1) from the proof of [L], Proposition 5.3.

## 7. Changes against version 1 (hostile audit, Section 3 there)
1. Section 4: T>=60 in place of T>=10 (needed for |c_i|<=3R in Lemma 4.1 and for d<=4t in (5.4)).
2. Lemma 2.2, energy estimate: the remainder is C(rho^{2g+1/2}+rho^4), not C rho^{2g+1/2}.
3. Section 0: the remark that the constants are not uniform as s tends to an integer.
4. Lemma 2.1: Theorem N is applied to planar measures; the normal components vanish.
5. Lemma 2.2: the alternatives (a), (b) and Helly's theorem are removed; the bound (2.2) without the factor A_j is enough (simplification found by the auditor).
*Credit:* the energy at the exponent alpha plays the role of the Pohozaev identity for the fractional Laplacian (Ros-Oton and Serra, arXiv 1207.5986). The statements in blind_statements_E_K.md (md5 8d52fe8d05abfdd0861dec0cd6f269ce) are unchanged.
