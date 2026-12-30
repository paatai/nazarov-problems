Curated by Paata Ivanisvili

# No concentration of energy for zero fields of non-integer dimension, all dimensions (Theorem N, final text)

30 December 2026. This is the audited text `constructor_N.md` (constructor E; md5 563a855e3ac2169b0ae6e2dd58f685a2) with the five fixes of the hostile audit built in. New against that file: the paragraph "Meaning" (Fixes 1, 2), Section 0a (Fix 3: Lemma A, Corollary C and the example are texts of the auditor; the integrator derived them again), the name Gam of the vector field (Fix 4), three small precisions (Fix 5). Self-contained, except for the energy tensor inequality (Lemma 7 of `targets/riesz-all-dimensions-3/constructor_C.md`, audited).

## 0. Setting and claim
1<s<d, s not an integer, m=floor(s), g_0=m+1-s in (0,1), K(z)=z|z|^{-s-1}. nu is a non-negative measure on R^d, finite on bounded sets, with int int_{BxB}|x-y|^{1-s}dnu dnu<oo for all balls B (so there are no atoms). U_r(x)=int_{|x-y|<=r}|x-y|^{1-s}dnu(y).

> **Theorem N.** There are z_0 in (0,1) and C_1, depending only on s and d, with the following property. Let Omega be open, phi>=0 a Lipschitz function with compact support in Omega, Gam a Borel vector field on Omega with
> (n1) 1/2 int int_{|x-y|<=1}K(x-y).(X(x)-X(y))dnu dnu=-int Gam.X dnu for all Lipschitz X: R^d->R^d with compact support in Omega,
> (n2) N_0:=int phi^2(1+U_1+|Gam|)dnu+int int_{|x-y|<=1}|phi(x)-phi(y)|^2|x-y|^{-s-1}dnu dnu<oo.
> Then int phi^2U_rdnu<=C_1N_0r^{z_0} for 0<r<=1.

*Meaning.* If the s-Riesz transform of nu vanishes (or is bounded) in the weak sense, then the energy of the pairs at distance <=r is at most Cr^{z_0} times the energy at distance 1. No upper density bound, no flatness, no doubling is assumed. So reflectionless measures with bounded energies on balls and bounded tails are uniformly diffuse, and their energies converge under weak convergence. If moreover the tails are uniformly small at infinity, sup_j int_{|y|>R}|y|^{-s-1}dnu_j->0 for R->oo, then weak limits are reflectionless (Jaye-Nazarov I, arXiv:1409.8556, Section 8; Corollary C below). Bounded tails are not enough (example in Section 0a).
For clusters that are very thin around an n-plane, s-1<n<=s+1, this is Theorem H5 / Theorem W of `riesz-growth-large-s`; the thinness is not needed if s is not an integer. For integers s this proof does not work: rank t=s-1 is possible in Lemma 1, and an (s-1)-plane has the same energy at each scale.

*Idea.* If the energy sits at distances much smaller than the scale of observation, the stress tensor is almost divergence free and has rank >=s-1, hence >=m. By a martingale argument it is almost constant at most scales, so at typical points (typical for the energy measure) the energy measure grows at least like R^{m-e}. As m>s-1, the energy at larger distances would soon dominate. Read backwards: if the energy does not grow during a long window of scales, then at the lower end of the window the energy at comparable distances is exponentially small, so it does not change during a proportionally longer window below; by induction it does not tend to 0 as r->0, a contradiction.

**Conventions.** Balls B(x,r) are closed. C, c>0 depend on s, d only; C_*, C_N, ... on s, d and the parameters named. DX:T=sum_{i,l}d_iX_lT_il. For phi as in the theorem let G(r)=int phi^2U_rdnu (0<r<=1), J(x)=int_{|x-y|<=1}|phi(x)-phi(y)|^2|x-y|^{-s-1}dnu(y), e_j(x)=phi(x)^2(U_{2^{j+1}}(x)-U_{2^j}(x)) for integers j<=-1. So G(r)<=N_0, int J dnu<=N_0, and G(r)->0 as r->0 (dominated convergence).
**(T) Energy tensor.** For bounded Borel a: R^d->R^d with compact support, z=x-y: int int(a(x).z)(a(y).z)|z|^{-s-1}dnu dnu<=(s-1)^{-1}int int a(x).a(y)|z|^{1-s}dnu dnu.
**(V) Covering.** For finite measures M, H, r>0, l>=1: int M(B(x,r))^{-1}H(B(x,lr))dM(x)<=C_dl^dH(R^d). (Fubini; B(y,lr) is covered by C_dl^d balls B_i of radius r/2, and M(B(x,r))>=M(B_i) for x in B_i.)

## 0a. The intended use: reflectionless measures
Let nu have finite energy E(q)=int int_{B_qxB_q}|x-y|^{1-s}dnu dnu on every ball B_q=B(0,q), and tau=int(1+|y|)^{-s-1}dnu<oo. For Lipschitz psi with support in B_{q+1} and R=2q+4 put
R(psi)=1/2 int int_{B_RxB_R}K(x-y)(psi(x)-psi(y))dnu dnu+int psi(x)int_{|y|>R}(K(x-y)-K(-y))dnu(y)dnu(x).
nu is *reflectionless* if R(psi)=0 whenever int psi dnu=0. Then R(psi)=c.int psi dnu with a constant vector c.

**Lemma A.** Let nu be reflectionless, phi>=0 Lipschitz, supp phi in B_q, and F(x)=int_{|x-y|>1,|y|<=R}K(x-y)dnu(y)+int_{|y|>R}(K(x-y)-K(-y))dnu(y). Then (n1) holds in Omega=int B_{q+1} with Gam=F-c, and N_0<=C(phi)[E(q+2)+nu(B_q)(1+nu(B_R)+(1+q)^{s+2}tau)].
*Proof.* In R(X), X a field with support in Omega, the pairs with |x-y|>1 and the last term give int F.X dnu; this is (n1). |F|<=nu(B_R)+C(1+q)^{s+2}tau on B_{q+1}. Only a large c could do harm. But
|c|int phi^2dnu=|R(phi^2)|<=1/2 int int_{|x-y|<=1}|x-y|^{-s}|phi^2-phi'^2|dnu dnu+int phi^2|F|dnu<=2 sup phi.Lip phi.E(q+2)+int phi^2|F|dnu.
The other terms of N_0 are <=C(phi)E(q+2)+int phi^2dnu. []
If R(X)=int H.X dnu with a bounded field H (bounded transform), take Gam=F-H.

**Corollary C.** Let nu_j->nu weakly, sup_jE_j(q)<oo for all q, and sup_j int_{|y|>R}|y|^{-s-1}dnu_j->0 for R->oo. If all nu_j are reflectionless, so is nu. Moreover int int g|x-y|^{1-s}dnu_jdnu_j->int int g|x-y|^{1-s}dnu dnu for continuous g with compact support.
*Proof.* nu_j(B_q)^2<=(2q)^{s-1}E_j(q), so masses of balls and tails are bounded. By Lemma A for phi=min(1,(q+1-|x|)^+) and Theorem N the energy of the pairs x in B_q, |x-y|<=r is at most C(q)r^{z_0} for all j, and for nu by lower semicontinuity. So the parts |x-y|<=r of all integrals with a kernel <=C|x-y|^{1-s} are uniformly small; off the diagonal the kernels are continuous, and the tails are uniformly small. Hence the energies converge, and R_j(psi_j)->R(psi) if psi_j->psi in the Lipschitz norm with supports in one ball and int psi dnu=0 (then the value does not depend on a continuous cut-off in place of B_R). Let nu!=0, int psi dnu=0. Choose psi_0>=0 with int psi_0dnu=1 and psi_j=psi-(int psi dnu_j/int psi_0dnu_j)psi_0. Then R_j(psi_j)=0, so R(psi)=0. []

**Example (bounded tails are not enough).** V is an m-plane, e a unit vector orthogonal to V, R>1, rho=R^{s-m+1}. nu_R is the sum over k in Z of H^m on the two planes V+(2kR+-h/2)e and of rho H^m on V+(2k+1)Re. A plane acts on a parallel one at distance t with a normal force ~t^{m-s}. No force acts on the heavy planes, by symmetry. The two light planes near 0 repel each other with ~h^{m-s}, and the heavy ones push them together with ~h. So for one h=h_R there is balance, nu_R is reflectionless, and energies on balls and tails are bounded. For R->oo h_R->h_oo>0, and nu_R tends to two planes that repel each other: this limit is not reflectionless. (Numbers: `code_audit_N/check.py`.) So a condition at infinity is needed. With a growth bound nu_j(B(0,r))<=Lambda r^s for r>=1 the tails are uniformly small.

## 1. One scale
**Lemma 1.** For every N=2^n>=2 there are e_2 in (0,1) and m' in N, depending on N, s, d, such that the following holds. Let B=B(0,4N), M a finite measure on B, T a measure on B with values in the non-negative symmetric matrices, tr T=M, M(B(0,1))>0, t_0 a symmetric matrix, and suppose
(i) |int DX:dT|<=e_2M(B(0,1)) for all X in C_c^oo(int B;R^d) with |X|,|DX|,|D^2X|<=1;
(ii) int f^2e.dT e<=(s-1)^{-1}int f^2dM+e_2M(B(0,1)) for |e|=1 and Lipschitz f with compact support in int B, 0<=f<=1, Lip f<=1;
(iii) sum_Q|T(Q)-t_0M(Q)|<=e_2M(B), the sum over the cubes Q contained in B of one grid of side 2^{-m'}.
Then M(B)>=c_mN^mM(B(0,1)), c_m>0 depending only on m.
*Proof.* There is c_m>0 such that every linear space W of dimension >=m contains at least 2c_mN^m points w, |w|<=2N, with mutual distances >2. Suppose the lemma fails for this c_m and some N. Then there are M_j, T_j, t_{0,j} with e_2=1/j, m'=j, M_j(B(0,1))=1, M_j(B)<c_mN^m. By (iii) the t_{0,j} are bounded. Pass to weak limits in int B: M_j->M, t_{0,j}->t, and by (iii) T_j->tM (compare int g dT_j with sum_Qg(z_Q)T_j(Q)). So t>=0, tr t=1 (M(B(0,1))>=1).
By (ii) int f^2(e.te-(s-1)^{-1})dM<=0 for all f, e, so t<=(s-1)^{-1}I and rank t>=s-1; as s-1>m-1, rank t>=m. By (i) t grad M=0 in int B, so M is locally invariant under translations along W=range t: M(B(w,1))=M(B(0,1))>=1 for w in W, |w|<=2N. Hence M(int B)>=2c_mN^m, but M(int B)<=liminf M_j(B)<=c_mN^m. []

## 2. The energy measures and their errors
Let N=2^n and let K>=1 be an integer (fixed in Section 3). For integers k<=-n-3 put M_k=phi^2U_{2^{k-K}}nu, T_k(dx)=phi(x)^2int_{|x-y|<=2^{k-K}}(x-y)(x-y)^T|x-y|^{-s-1}dnu(y) nu(dx). So T_k>=0, tr T_k=M_k, M_k<=M_{k+1}, |M_k|:=M_k(R^d)=G(2^{k-K}). Put
E_k=[ sum_{j<k-K}2^{j-k}e_j + sum_{k-K<=j<k}e_j + sum_{k<=j<=-1}2^{k-j}e_j + 2^k(phi^2(1+U_1+|Gam|)+J) ]nu.
**Lemma 2.** Let k<=-n-3, x_0 in R^d, B=B(x_0,2^k4N), B'=B(x_0,2^k8N). (a) |int DX:dT_k|<=C_NE_k(B') for X in C_c^oo(int B;R^d) with |X|<=2^k, |DX|<=1, |D^2X|<=2^{-k}. (b) int f^2e.dT_ke<=(s-1)^{-1}int f^2dM_k+C_NE_k(B') for |e|=1, f Lipschitz with compact support in int B, 0<=f<=1, Lip f<=2^{-k}.
*Proof.* z=x-y; a prime denotes the value at y. (a) Use (n1) for phi^2X. We have phi^2X-phi'^2X'=(1/2)(phi^2+phi'^2)(X-X')+(1/2)(phi^2-phi'^2)(X+X'). By symmetry the first part gives (1/2)int int_{|z|<=1}phi(x)^2K(z).(X(x)-X(y)). The pairs with |z|<=2^{k-K} give (1/2)int DX:dT_k up to the error 2^{-k}int int phi^2|z|^{2-s}<=2 sum_{j<k-K}2^{j-k}int_{B'}e_jdnu.
For 2^{k-K}<|z|<=2^k the integrand is at most phi^2|z|^{1-s}, for |z|>2^k at most 2^{k+1}phi^2|z|^{-s}. If x is in B', this gives the second and the third sum in E_k(B'). If x is not in B' (then y in B, |z|>=2^k), use phi^2<=2phi'^2+2|phi-phi'|^2: the third sum at y, and 2^{k+2}J(y).
The second part is at most 2^k int int_{x in B',|z|<=1}|phi-phi'|(phi+phi')|z|^{-s}<=2^kint_{B'}(phi^2U_1+2J)dnu, because phi'<=phi+|phi-phi'| and 2phi|phi-phi'||z|^{-s}<=phi^2|z|^{1-s}+|phi-phi'|^2|z|^{-s-1}. Finally |int Gam.phi^2X dnu|<=2^kint_B phi^2|Gam|dnu.
(b) Use (T) with a=phi f e. For |z|<=2^{k-K} write phi f phi'f'=(1/2)(phi^2f^2+phi'^2f'^2)-(1/2)(phi f-phi'f')^2: the left side is >=int f^2e.dT_ke-(1/2)int int(phi f-phi'f')^2|z|^{1-s}, the right side is <=(s-1)^{-1}int f^2dM_k. For a pair with x or y in B, (phi f-phi'f')^2<=2|phi-phi'|^2+2.4^{-k}|z|^2phi^2+2.4^{-k}|z|^2phi'^2, so these errors are at most C[4^kJ+sum_{j<k-K}4^{j-k}e_j] integrated over B'. The pairs with 2^{k-K}<|z|<=2^k8N contribute at most C int_B sum_{k-K<=j<=k+n+2}e_jdnu to the right side; on the left side they are >=0 and can be dropped. []

**Constants.** Put e=g_0/8. Fix N=2^n with log_2(c_mN^m)>=(m-e)(n+2), and then e'=e/log_2(c_mN^m). Let e_2, m' be as in Lemma 1 (for this N), K=1 (any fixed K>=1 will do), and m'' with 2^{m''}>=C_dN, so large that the following holds: there is a finite set of dyadic grids D^w (nested cubes of side 2^l, l in Z), such that every ball of radius 2^k4N lies in a cube of side 2^{k+m''} of one of these grids. All these constants depend on s, d only; C_* denotes constants of this kind.
For x in R^d and k let Q^w_l(x) be the cube of D^w of side 2^l that contains x, and A^w_{k,l}(x)=T_k(Q^w_l(x))/M_k(Q^w_l(x)). Call k *bad for x* if
(B1) C_NE_k(B(x,2^k8N))>e_2M_k(B(x,2^k)), or (B2) for some w: int_{B(x,2^k4N)}|A^w_{k,k-m'}-A^w_{k,k+m''}|^2dM_k>e_2^2M_k(B(x,2^k4N)).
If k is not bad for x in supp M_k, then Lemma 1 applies to the measures M_k, T_k rescaled by y->(y-x)/2^k, with t_0=A^w_{k,k+m''}(x), w such that B(x,2^k4N) lies in Q^w_{k+m''}(x). (For (iii): sum_Q|T(Q)-t_0M(Q)|<=int_B|A^w_{k,k-m'}-t_0|dM.) So
(2.1) M_k(B(x,2^{k+n+2}))>=c_mN^mM_k(B(x,2^k)) if k is not bad for x.

## 3. Few scales are bad
**Lemma 3.** Let a<=b<=-n-4 be integers, g>0, and suppose
(3.1) G(2^j)<=8.2^{z_0max(j-b,0)}g for a-K<=j<=0, z_0<=1/2, and 2^bN_0<=g.
Then int #{k in [a,b]: k bad for x}dM_a(x)<=C_*g.
*Proof.* As M_a<=M_k, it is enough to show sum_{k=a}^bM_k({x: k bad for x})<=C_*g. By (V) M_k((B1))<=C_*E_k(R^d) and M_k((B2))<=C_*sum_w int|A^w_{k,k-m'}-A^w_{k,k+m''}|^2dM_k.
*(B1).* Let g_j=int e_jdnu. sum_{k=a}^b sum_{j<k-K}2^{j-k}g_j<=sum_{j<b}g_j min(1,2^{j-a+1})<=G(2^b)<=8g. The second sums give at most K sum_{j<b}g_j<=8Kg. The third ones give at most 2 sum_{a<=j<=b}g_j+sum_{b<j<=-1}2^{b-j+1}g_j<=2G(2^{b+1})+sum_{j>b}2^{b-j+1}8.2^{z_0(j+1-b)}g<=Cg. The last terms give at most 2^{b+1}.2N_0<=4g.
*(B2).* Fix w and omit it. For a cube family of side 2^l let Psi_l(k)=sum_Q|T_k(Q)|^2/M_k(Q). By orthogonality int|A_{k,k-m'}-A_{k,k+m''}|^2dM_k=Psi_{k-m'}(k)-Psi_{k+m''}(k)=sum_{i=-m'}^{m''-1}[Psi_{k+i}(k)-Psi_{k+i+1}(k)]. The function (T,M)->|T|^2/M is convex and homogeneous of degree 1, hence subadditive, and |T|<=M for T=T_{k+1}(Q)-T_k(Q), M=M_{k+1}(Q)-M_k(Q). So Psi_l(k+1)<=Psi_l(k)+|M_{k+1}|-|M_k|.
Therefore, for each i, sum_{k=a}^b[Psi_{k+i}(k)-Psi_{k+i+1}(k)]<=sum_{k=a}^b[Psi_{k+i}(k)-Psi_{k+i+1}(k+1)]+|M_{b+1}|<=Psi_{a+i}(a)+|M_{b+1}|<=2|M_{b+1}|<=32g. Sum over i and w. []

## 4. A window without growth forces a longer one
**Lemma 4.** Let a<b, g be as in Lemma 3 and L=b-a. Then for every integer l>=1
G(2^{a-K})-G(2^{a-K-l})<=C_*[2^{l(s-1)}L^3 2^{-(g_0-2e)L}+L^{-1}]g+8.4^aN_0.
*Proof.* Let u=U_{2^{a-K}}, f=phi^2u, so M_a=f nu, |M_a|<=8g. Let Y be the set of the x in supp M_a with f(x)>0 and (y1) at most e'L numbers k in [a,b] are bad for x; (y2) M_b(B(x,2^b))<=L phi(x)^2U_{2^{b-K}}(x)nu(B(x,2^b)); (y3) U_{2^b}(x)<=L u(x).
Then M_a(R^d minus Y)<=C_*g/L: for (y1) by Lemma 3; for (y2) because M_a<=M_b and by (V) (with nu restricted to a large ball in place of M) int M_b(B(x,2^b))/(phi^2U_{2^{b-K}}nu(B(x,2^b)))dM_b=int nu(B(x,2^b))^{-1}M_b(B(x,2^b))dnu<=C_d|M_b|<=Cg; for (y3) because int(U_{2^b}/u)dM_a<=G(2^b)<=8g.
*Growth.* Let x in Y and k_i=a+i(n+2), 0<=i<=I=[L/(n+2)]. As M_k increases with k, (2.1) gives M_{k_{i+1}}(B(x,2^{k_{i+1}}))>=c_mN^mM_{k_i}(B(x,2^{k_i})) if k_i is not bad, and always >=M_{k_i}(B(x,2^{k_i})). By (y1) and the choice of N, e': M_b(B(x,2^b))>=(c_mN^m)^{I-e'L}M_a(B(x,2^a))>=2^{(m-e)(L-n-2)-eL}M_a(B(x,2^a)).
With (y2), (y3) and nu(B(x,2^b))<=2^{b(s-1)}U_{2^b}(x) we get M_a(B(x,2^a))<=C_*2^{-(m-2e)L}L^3phi^2u^2 2^{b(s-1)}, that is, since m-(s-1)=g_0,
(4.1) M_a(B(x,2^a))<=C_*L^3 2^{-(g_0-2e)L}2^{a(s-1)}f(x)u(x) for x in Y.
*Energy below a.* The left side of the lemma is int int_A phi(x)^2|x-y|^{1-s}dnu dnu, A={2^{a-K-l}<|x-y|<=2^{a-K}}. Let I_1 be the part f(y)>=f(x) and I_2 the part f(y)<f(x). For f(x)>0
int_{A,f(y)>=f(x)}|x-y|^{1-s}dnu(y)<=min{u(x), 2^{(a-K-l)(1-s)}f(x)^{-1}M_a(B(x,2^a))}. With (4.1) for x in Y, and with u(x) for the other x: I_1<=C_*2^{l(s-1)}L^3 2^{-(g_0-2e)L}|M_a|+M_a(R^d minus Y) (points with f(x)=0 contribute 0).
In I_2 use phi(x)^2<=2phi(y)^2+2|phi(x)-phi(y)|^2 and exchange x and y: I_2<=2I_1+2.4^aN_0, because |x-y|^{1-s}<=4^a|x-y|^{-s-1} on A. []

## 5. Proof of Theorem N
Let c_3=(g_0-2e)/(4(s-1))>0. With l=[c_3L]+1 the first term in the bracket of Lemma 4 is at most C_*L^3 2^{-3(g_0-2e)L/4}<=C_*/L. So
(5.1) G(2^{a-K})-G(2^{a-K-l})<=C_2g/L+8.4^aN_0, C_2=C_2(s,d).
Fix L_0 in N with (C_2/L_0)sum_{i>=0}(1+c_3)^{-i}<=1/8, z_0=1/(2(K+L_0+1)), and let C_1 be large, depending on K, L_0, n, z_0. Suppose G(r_0)>C_1N_0r_0^{z_0} for some r_0 in (0,1]. We may assume N_0>0. S=sup_{r_0<=r<=1}r^{-z_0}G(r)<=r_0^{-z_0}N_0 is finite and >C_1N_0. Choose r_* in [r_0,1] with r_*^{-z_0}G(r_*)>=S/2 and put g=G(r_*). Then
G(r)<=2(r/r_*)^{z_0}g for r_*<=r<=1, G(r)<=g for r<=r_*, and r_*^{z_0}<=2g/S<=2/C_1, since g<=N_0.
Let 2^{i_*-1}<r_*<=2^{i_*}, a_0=i_*+K, b=a_0+L_0. For large C_1: b<=-n-6; (3.1) holds for every a<=a_0, since for i_*<=j<=0 G(2^j)<=2.2^{z_0(j-i_*+1)}g<=2.2^{z_0(K+L_0+1)}2^{z_0max(j-b,0)}g; and 2^bN_0<=2^{K+L_0+1}r_*N_0<=2^{K+L_0+2}C_1^{-1}r_*^{1-z_0}g<=g.
Put L_i=b-a_i, a_{i+1}=a_i-[c_3L_i]-1. So L_i>=(1+c_3)^iL_0, and by (5.1), for all i, G(2^{a_i-K})>=G(2^{i_*})-g/8-8 sum_i4^{a_i}N_0>=g-g/8-16.4^{a_0}N_0>=g/2, because 4^{a_0}N_0<=2^{a_0}2^bN_0<=2^{-6}g. Since a_i->-oo, this contradicts G(r)->0 as r->0. [] 

**Remarks.** 1. The proof shows more: if the energy does not grow by a fixed factor during L_0 dyadic scales (in the presence of small errors), it cannot tend to 0. 2. "s is not an integer" is used only in Lemma 1 (rank t>=s-1 implies rank t>=m>s-1). 3. z_0 depends on compactness (Lemma 1); an explicit value would need an explicit N in Lemma 1.
