Curated by Paata Ivanisvili

# Measures whose balls have comparable mass at all points of the support: the Mateu-Prat-Verdera conjecture in all dimensions (constructor D)

Started 30 December 2026, 01:53 AM PT. First complete version: 30 December 2026, 03:16 AM PT. Status: complete proof of Theorems 1, 2, 4 and Proposition 3 written; not yet checked by anybody else. (Notation: int = integral, nu, mu, lambda = measures, oo = infinity, ^perp = orthogonal complement.)

## 0. Setting and claims
1<s<d, s is not an integer, m=floor(s), K(z)=z|z|^{-s-1}; B(x,r) closed balls; measures are positive and locally finite.
(G1) nu(B(x,r)) <= Lambda r^s for all x in R^d, r>0.
(G2) nu(B(x,r)) <= C_0 nu(B(y,r)) for all x,y in supp nu and all r>0.
*Reflectionless* means: 0=<R nu,phi>=1/2 int int_{BxB} K(x-y)(phi(x)-phi(y))dnu dnu + int phi(x) int_{B^c}(K(x-y)-K(a-y))dnu(y)dnu(x) for all Lipschitz phi with compact support and int phi dnu=0 (supp phi in B(a,rho), B=B(a,R'), R'>=2rho; the value does not depend on a, R').

> **Theorem 1.** Let nu satisfy (G1) (for some Lambda) and (G2) (for some C_0), s not an integer. If nu is reflectionless, then nu=0.
>
> **Theorem 2.** There is C=C(s,d,C_0) such that for every finite measure mu with compact support, (G1) and (G2)
> int int_0^oo (mu(B(x,r))/r^s)^2 (dr/r) dmu(x) <= C ( liminf_{eps->0} int |R_eps mu|^2 dmu + Lambda^2 mu(R^d) ).
> In particular, if R^s_mu is bounded on L^2(mu), then mu(B(x,r))/r^s -> 0 as r->0 (uniformly on supp mu), and mu(E)=0 for every E with H^s(E)<oo.
>
> **Proposition 3 (local dimensions).** Let nu be reflectionless with (G2) and int_{|x-y|<1}|x-y|^{1-s}dnu(y)<oo, int_{|y|>1}|y|^{-s-1}dnu<oo in the quantitative form (G1') below. Then for x in supp nu and 0<r<r'
> C^{-1}(r'/r)^{s-1+k} <= nu(B(x,r'))/nu(B(x,r)) <= C(r'/r)^{s+1-k}, with k in (0,1) and C depending only on s, d, C_0 (not on Lambda).

> **Theorem 4 (local form, all measures).** Let 1<s<d, s not an integer, C_0>=1. There are sigma in (0,1), N>=1 and C, depending only on s, d, C_0, such that for every finite measure mu with (G1)
> int int_Z theta(x,r)^2 dmu(x)dr/r <= C liminf_{eps->0} int |R_eps mu|^2 dmu, theta(x,r)=mu(B(x,r))r^{-s},
> where Z is the set of all (x,r), x in supp mu, r>0, such that (Z1) mu(B(y,t))<=C_0mu(B(y',t)) for all y,y' in supp mu cap B(x,Nr) and r/N<=t<=Nr; (Z2) theta(y,t)<=2(r/t)^sigma theta(x,r) for all y in B(x,Nr), 0<t<=r, and theta(x,t)<=2(t/r)^sigma theta(x,r) for all t>=r.

*Meaning of Theorem 4.* (Z2) is the usual condition that the density at (x,r) is almost maximal among the neighbouring scales; (Z1) says that near (x,r), for a long but finite range of scales, the balls of the same size have comparable mass. So for every measure and in every dimension the part of the Wolff energy that comes from such places is controlled by the Riesz transform. No lower bound for the density is assumed.

*Meaning.* (G2) says that the density nu(B(x,r))/r^s is, up to constants, a function D(r) of the scale alone. D may have dips of any depth and length. The class is invariant under products and contains all homogeneous hierarchical measures (every cell of a generation carries the same mass and is built in a comparable way), with cells that are points, manifolds, pieces of lattices, in any subspaces, and with long flat ranges of any dimensions.
For D=const the theorem is due to Vihtila (AD-regular measures); for the natural measures of symmetric Cantor sets the estimate of Theorem 2 is due to Mateu-Tolsa, Tolsa, Eiderman-Volberg. So no counterexample to N041 or N045 is of "mean-field" type, in any dimension.

## 1. Preliminaries
Let 0<=k0<=1/2. **Class M(k0):** reflectionless nu != 0 with (G2) and
(G1') nu(B(x,r)) <= Lambda_nu r^s max(r,1/r)^{k0} for all x and r, with some Lambda_nu<oo that is not controlled.
Fix x_0 in supp nu and put h(r)=nu(B(x_0,r)), D(r)=h(r)r^{-s}, P(r)=h(r)r^{1-s} (energy density of the scale r), E(r)=h(r)r^{-s-1} (tidal strength of the scale r). "Dyadic" means: a power of 2. For dyadic r
 u(r)=sum_{t<=r} P(t), T(r)=sum_{t>r} E(t) (t dyadic); both are finite by (G1').
C, c>0 are constants that depend only on s, d, C_0; they may change from line to line. By (G2), C_0^{-1}h(r)<=nu(B(x,r))<=C_0h(r) for x in supp nu.

**1.1 Doubling.** h(2r)<=C_1h(r), C_1=5^dC_0: a maximal set of points of supp nu in B(x_0,2r) with mutual distances >r has at most 5^d elements y_i, and the balls B(y_i,r) cover supp nu in B(x_0,2r). So P(r), E(r), D(r) change at most by a factor C if r changes by a factor 2.

**1.2 Integrals.** For x in supp nu and dyadic r
(1.1) c u(r) <= int_{|x-y|<=r}|x-y|^{1-s}dnu(y) <= C u(r), int_{|x-y|>r}|x-y|^{-s-1}dnu(y) <= C T(r).
(Write the integrals with the distribution function; there are no atoms since P(r)->0. For the lower bound: int_{|x-y|<=r}|x-y|^{1-s}dnu >= (s-1)int_0^r nu(B(x,t))t^{-s}dt >= c sum_{t<=r}P(t/2).)
There is no lower bound of this kind for the second integral, because T(r) contains the mass inside B(x,r) again.

**1.3 Rescaling.** If x in supp nu and r>0, then nu_{x,r}(A)=nu(x+rA)/h(r) belongs to M(k0) (with another Lambda), 1/C_0<=nu_{x,r}(B(0,1))<=C_0, and its functions h, P, E, u, T are, up to factors in [1/C,C], h(r.)/h(r), P(r.)/P(r), E(r.)/E(r), and so on.

**1.4 Weak limits.** Let nu_j be measures with (G2) (the same C_0), 0 in supp nu_j, 1/C_0<=nu_j(B(0,1))<=C_0. By 1.1 a subsequence converges weakly to a measure lambda, lambda(B(0,2))>0. If x_j in supp nu_j and x_j->x, then x in supp lambda, since nu_j(B(x_j,eps))>=c(eps)>0; and every point of supp lambda is such a limit. For x,y in supp lambda, x_j->x, y_j->y:
lambda(B(x,r)) <= liminf nu_j(B(x_j,3r)) <= C_0 liminf nu_j(B(y_j,3r)) <= C_0C_1^3 limsup nu_j(B(y_j,r/2)) <= C_0C_1^3 lambda(B(y,r)).
So (G2) holds for lambda with C_0'=C_0C_1^3. Let **H** be the set of all these limits lambda. A diagonal argument shows that weak limits of measures in H, and the measures lambda_{x,r}=lambda(x+r.)/lambda(B(x,r)), x in supp lambda, belong to H again (up to a constant factor in [1/C,C]), with the same C_0'. For lambda in H we write h_lambda(r)=lambda(B(0,r)); h_lambda(r) is comparable to liminf and limsup of nu_j(B(0,r)).

**1.5 Energy tensor (constructor C, Lemma 7).** For a finite measure nu with int int|x-y|^{1-s}dnu dnu<oo and a bounded Borel field a
(1.2) int int (a(x).(x-y))(a(y).(x-y))|x-y|^{-s-1}dnu dnu <= (s-1)^{-1} int int a(x).a(y)|x-y|^{1-s}dnu dnu,
because |z|^{1-s}(I/(s-1)-z^z^T), z^=z/|z|, is a positive definite matrix kernel.

## 2. The energy of the small scales is controlled by the tidal field
**Class S.** Let 0<a_0<=A_0 be constants depending only on s, d, C_0 (chosen by (1.1) below). S is the set of pairs (mu,tau), mu in H, tau a Borel function with values in the symmetric matrices, such that mu-a.e.
(2.1) tau>=0, a_0<=tr tau<=A_0, tau<=(s-1)^{-1}(tr tau)I, and int DX:tau dmu=0 for all X in C_c^oo(R^d;R^d) (DX:tau=sum d_iX_j tau_ij).
S is closed under (mu,tau)->(mu_{x,r},tau(x+r.)), x in supp mu, and under weak limits of the pairs of measures (mu_j,tau_jmu_j), because all conditions are closed conditions on the matrix measure tau mu.

**Lemma 2.1.** For every b<m there is n_0 with mu(B(0,2^n))>=2^{bn}mu(B(0,1)) for all n>=n_0 and (mu,tau) in S.
*Proof.* Let b_n be the infimum of log2[mu(B(0,2^n))/mu(B(0,1))] over S. By scale invariance b_{n+n'}>=b_n+b_{n'}, so b_n/n tends to b_*=sup b_n/n. Suppose b_*<m and let b_*<b'<m. For every n there is (mu_n,tau_n) in S with g_n(n)-g_n(0)<=b_*n+1, g_n(k)=log2 mu_n(B(0,2^k)). Let k_n be a minimum point of g_n(k)-b'k on {0,...,n}.
Then g_n(k_n)-g_n(k)<=b'(k_n-k) for 0<=k<=k_n. Since g_n does not decrease, g_n(0)-b'k_n<=g_n(k_n)-b'k_n<=g_n(n)-b'n<=g_n(0)-(b'-b_*)n+1, so k_n->oo. A limit of the rescaled pairs (scale 2^{k_n}) gives (mu,tau) in S with
(2.2) mu(B(0,2^{-k}))>=c2^{-b'k}mu(B(0,1)) for all k>=0.
Let N be a power of 2. We claim: there are c_2>0, independent of N, and r_0>0 with
(2.3) mu(B(0,r))>=c_2N^m mu(B(0,r/N)) for 0<r<r_0.
By (G2) we may replace the centre 0 by a point x_1 in supp mu that is a Lebesgue point of tau with respect to the doubling measure mu, and for which tau_0=tau(x_1) satisfies the inequalities in (2.1). Suppose (2.3) (with centre x_1) fails for a sequence r_i->0. Let mu' be a weak limit of mu_{x_1,r_i}. As tau(x_1+r_i.)->tau_0 in L^1_loc with respect to mu_{x_1,r_i}, we get int DX:tau_0 dmu'=0 for all X.
So mu' is invariant under the translations along W=range tau_0. As tr tau_0<=(rank tau_0)(s-1)^{-1}tr tau_0, dim W>=s-1, hence dim W>=m, because s is not an integer. 0 in supp mu', so W is contained in supp mu', and B(0,1) contains at least cN^m points of W with mutual distances >2/N. By (G2) mu'(B(0,2))>=cN^m mu'(B(0,1/N)). By doubling and weak convergence, (2.3) holds for r=r_i, i large, if c_2 is small: a contradiction.
Iterating (2.3) we get mu(B(0,r_0N^{-n}))<=(c_2N^m)^{-n}mu(B(0,r_0)). If N is so large that c_2N^m>N^{b''}, b'<b''<m, this contradicts (2.2). So b_*>=m. []

Put k1=(m+1-s)/2, so 0<k1<1/2 and s-1+2k1=m.

**Lemma 2.2.** There are n_0>=1 and Q_0>=1, depending only on s, d, C_0, such that for nu in M(k0) and dyadic r: if u(t)>=Q_0T(t)t^2 for all dyadic t in [r/Q_0,Q_0r], then h(2^{n_0}r)>=2^{(s-1+k1)n_0}h(r).
*Proof.* Let C_* be a constant depending on s, d, C_0 (chosen below), and by Lemma 2.1 with b=s-1+3k1/2<m choose n_0 with 2^{k1n_0/2}>C_* and mu(B(0,2^{n_0}))>=2^{(s-1+3k1/2)n_0}mu(B(0,1)) on S. Suppose that no Q_0 works. After rescaling (r=1) there are nu_j in M(k0), 0 in supp nu_j, h_j(1)=1, with
u_j(t)>=jT_j(t)t^2 for all dyadic t in [1/j,j], but h_j(2^{n_0})<2^{(s-1+k1)n_0}. For these t
(2.4) P_j(2t)=4t^2E_j(2t)<=4t^2T_j(t)<=(4/j)u_j(t), so u_j(t)<=u_j(2t)<=(1+4/j)u_j(t).
Put U_j=u_j(1). For every fixed dyadic t: u_j(t)/U_j->1, P_j(t)/U_j->0, T_j(t)/U_j->0. Let tau_j(x)=U_j^{-1}int_{|x-y|<=1}(x-y)(x-y)^T|x-y|^{-s-1}dnu_j(y); by (1.1) a_0<=tr tau_j<=A_0 on supp nu_j. Pass to a subsequence: nu_j->mu in H, tau_jnu_j->tau mu weakly. We show (mu,tau) in S.
*(i) Divergence.* Let X in C_c^oo(B(0,rho);R^d), let chi in C_c^oo be >=0 and >=1 on B(0,1), X_j=X-chi int X dnu_j/int chi dnu_j. Then int X_jdnu_j=0, and the fields X_j are bounded in C^3 with supports in a fixed ball B(0,rho), rho>=2. Sum the equation for the components of X_j (B=B(0,4rho)):
0=1/2 int int_{BxB}K(x-y).(X_j(x)-X_j(y)) dnu_jdnu_j + int X_j(x).int_{B^c}(K(x-y)-K(-y))dnu_j(y)dnu_j(x).
The second term is at most C_XT_j(2rho')=o(U_j) (rho' dyadic, comparable to rho). In the first one the pairs with |x-y|>1 give at most C_X sum_{1<t<=16rho}P_j(t)=o(U_j). For |x-y|<=1 use X(x)-X(y)=1/2(DX(x)+DX(y))(x-y)+O(|x-y|^3): the main part is 1/2 U_j int DX_j:tau_jdnu_j by symmetry, and the error is at most
C_X sum_{t<=1}P_j(t)t^2 <= C_X(eps^2u_j(eps)+sum_{eps<t<=1}P_j(t)) <= C_X(eps^2+o(1))U_j for every eps. So int DX_j:tau_jdnu_j->0. In the limit int DX:tau dmu=V.int X dmu for all X in C_c^oo, with a constant vector V. With X=V zeta(x/R), zeta a cut-off: |V|^2 mu(B(0,R))<=CR^{-1}|V|mu(B(0,2R)), so V=0 (doubling, R->oo).
*(ii) The bound for tau.* Apply (1.2) to nu_j restricted to a ball and a=f e, f in C_c^oo real, e a unit vector. For |x-y|<=1, a(x).(x-y)a(y).(x-y)=(a(x).(x-y))^2+O(|x-y|^3), and the pairs with |x-y|>1 contribute o(U_j) to both sides. As in (i): int f^2 e.tau_je dnu_j<=(s-1)^{-1}int f^2tr tau_jdnu_j+o(1). In the limit int f^2(e.tau e-(s-1)^{-1}tr tau)dmu<=0 for all f and e; so tau<=(s-1)^{-1}(tr tau)I mu-a.e.
So (mu,tau) in S. On the other hand mu(B(0,2^{n_0}))<=C2^{(s-1+k1)n_0} and mu(B(0,1))>=c by weak convergence and doubling. If C_*=C/c this contradicts the choice of n_0. []

**Lemma 2.3.** There is A_1=A_1(s,d,C_0) with u(r)<=A_1T(r)r^2 for all dyadic r and all nu in M(k0), 0<=k0<=1/2.
*Proof.* Let Q>=max(Q_0,24/k1) be a large constant (see below) and suppose u(r_1)>A_1T(r_1)r_1^2 for some r_1, where A_1>=Q. Let I be the set of all dyadic r'<=r_1 such that u(t)>=QT(t)t^2 for all dyadic t in [r',r_1]. As in (2.4), for t in I
(2.5) P(2t)<=(4/Q)u(t), u(2t)<=(1+4/Q)u(t); so u(r_1)<=(r_1/t)^{6/Q}u(t) for t in I.
By (G1') u(t)<=C_nu t^{1/2} for t<1. As 6/Q<1/2, I has a smallest element r_0, and u(r_0/2)<QT(r_0/2)(r_0/2)^2. By (2.5) P(r_0)<=2^{s-1}P(2r_0)<=(C/Q)u(r_0)<=1/2 u(r_0), if Q is large. So u(r_0/2)>=1/2 u(r_0), and
(2.6) r_0^2T(r_0/2)>=(2/Q)u(r_0).
By Lemma 2.2 P(2^{n_0}t)>=2^{k1n_0}P(t) if t/Q_0>=r_0 and Q_0t<=r_1; with 1.1 it follows that P(t)<=C(t/r_1)^{k1}P(r_1) for all dyadic t in [r_0,r_1]. Moreover P(r_1)=r_1^2E(r_1)<=2^{s+1}r_1^2E(2r_1)<=2^{s+1}r_1^2T(r_1)<=2^{s+1}A_1^{-1}u(r_1). Since T(r_0/2)=sum_{r_0<=t<=r_1}E(t)+T(r_1) and k1<2,
r_0^2T(r_0/2)<=sum_{r_0<=t<=r_1}P(t)(r_0/t)^2+(r_0/r_1)^2A_1^{-1}u(r_1)<=CA_1^{-1}(r_0/r_1)^{k1}u(r_1)<=CA_1^{-1}(r_0/r_1)^{k1-6/Q}u(r_0)<=CA_1^{-1}u(r_0).
With (2.6): 2/Q<=C/A_1. This is false if A_1>CQ. []

## 3. The tidal field of the far masses; proof of Proposition 3
**Lemma 3.1.** For every eta in (0,1) there are M in N and delta>0, depending on eta, s, d, C_0, such that for nu in M(k0) and k in Z: if E(2^i)<=delta T(2^{k+M}) for all i with |i-k|<=M, then for every z in supp nu the set supp nu cap B(z,2^k) lies in the eta2^k-neighbourhood of an affine subspace of dimension <=m+1.
*Proof.* Rescale: 2^k=1, z=0. Let M>=4, delta=4^{-M}, T=T(2^M). Then T(2^{-M})<=T+2M delta T<=2T, so by Lemma 2.3 u(2^{-M})<=2A_1 4^{-M}T.
For x in supp nu cap B(0,1) let psi_x be the function (1-2^M|y-x|)_+, divided by its integral. So int psi_xdnu=1, supp psi_x in B(x,2^{-M}), Lip psi_x<=C2^M/h(2^{-M}), and int psi_x(y)y dnu=x+O(2^{-M}). Let B=B(0,2^M) and I_x=1/2 int int_{BxB}K(y-w)(psi_x(y)-psi_x(w))dnu dnu.
The pairs with |y-w|<=2^{-M} contribute at most C2^Mh(2^{-M})^{-1}h(2^{1-M})u(2^{-M})<=C2^{-M}T. The other pairs contribute at most int psi_x(y)int_{2^{-M}<|y-w|<=2^{M+1}}|y-w|^{-s}dnu dnu<=C sum_{|i|<=M+1}2^iE(2^i)<=C2^M delta T. So |I_x|<=C2^{-M}T.
For |y|<=2 let F(y)=int_{B^c}(K(y-w)-K(-w))dnu(w). With w^=w/|w|, DK(-w)=|w|^{-s-1}(I-(s+1)w^w^T), and int_{B^c}|w|^{-s-2}dnu<=C2^{-M}T, we get
F(y)=sigma(I-(s+1)G)y+O(2^{-M}T), sigma=int_{B^c}|w|^{-s-1}dnu, G=sigma^{-1}int_{B^c}w^w^T|w|^{-s-1}dnu>=0, tr G=1.
Here cT<=sigma<=CT for large M: the mass inside B contributes at most Ch(2^M)2^{-M(s+1)}<=C delta T to T(2^M), so sigma>=(c-C delta)T.
For x,x' in supp nu cap B(0,1) the equation with phi=psi_x-psi_{x'} reads 0=I_x-I_{x'}+int phi F dnu. Hence
(3.1) |(I-(s+1)G)(x-x')|<=C2^{-M}.
Put g=(C2^{-M})^{1/2} and let W_0 be spanned by the eigenvectors of G whose eigenvalues g_i satisfy |1-(s+1)g_i|<g. As sum g_i=1, dim W_0<=(s+1)/(1-g)<m+2 for large M; so dim W_0<=m+1. If e is a unit eigenvector with |1-(s+1)g_i|>=g, then |(x-x').e|<=g by (3.1). So all x in supp nu cap B(0,1) lie within d^{1/2}g of x'+W_0. Take M with d^{1/2}g<=eta. []

**Lemma 3.2.** There are k2 in (0,1) and C, depending only on s, d, C_0, with h(r')<=C(r'/r)^{s+1-k2}h(r) for all 0<r<r' and nu in M(k0).
*Proof.* Let b_n be the supremum of log2[h(2^{k+n})/h(2^k)] over all k in Z and all nu in M(k0). b_{n+n'}<=b_n+b_{n'}, so b_n/n->b^*=inf b_n/n. We show b^*<s+1. Suppose b^*>=s+1. Let 0<eps<1; then b_n<=(b^*+eps)n+C_eps for all n. For every n there is nu in M(k0) with log2[h(2^n)/h(1)]>=b^*n-1 (rescale). For 0<=i<i'<=n this gives
log2[h(2^{i'})/h(2^i)]>=b^*n-1-(b^*+eps)(n-i'+i)-2C_eps>=b^*(i'-i)-eps n-2C_eps-1, so, as b^*>=s+1,
(3.2) E(2^{i'})>=2^{-eps n-C'_eps}E(2^i), 0<=i<i'<=n.
Let L be large, eta=2^{-L}, and M, delta as in Lemma 3.1. Call k in [M,n-2M] bad if E(2^i)>delta T(2^{k+M}) for some |i-k|<=M. Then T(2^{k+M})<=C_LE(2^{k+M+1}) by 1.1, so T(2^{k+M+1})<=(1-1/C_L)T(2^{k+M}). Let k_1<...<k_b be the bad numbers. Then
E(2^{k_b+M+1})<=T(2^{k_b+M})<=(1-1/C_L)^{b-1}T(2^{k_1+M})<=(1-1/C_L)^{b-1}C_LE(2^{k_1+M+1}). With (3.2): b<=C'_L eps n+C_{L,eps}.
If k is not bad, supp nu cap B(x_0,2^k) can be covered by C2^{L(m+1)} balls of radius 2^{k-L} centred on supp nu (Lemma 3.1), so h(2^k)<=C_32^{L(m+1)}h(2^{k-L}), C_3 independent of L. If k is bad, h(2^k)<=C_1^Lh(2^{k-L}). One residue class modulo L contains at most b/L bad numbers. Going down along this class,
b^*n-1<=log2[h(2^n)/h(1)]<=(n/L)(L(m+1)+log2C_3)+b log2C_1+C_L.
Divide by n and let n->oo, then eps->0, then L->oo: b^*<=m+1<s+1, a contradiction. []

**Lemma 3.3 (= Proposition 3).** There are k in (0,1/2) and C, depending only on s, d, C_0, such that for nu in M(k0), 0<=k0<=1/2, and 0<r<r'
(3.3) C^{-1}(r'/r)^{s-1+k}<=h(r')/h(r)<=C(r'/r)^{s+1-k}; moreover u(r)<=CP(r), P(r)<=C(r/r')^kP(r'), T(r')<=CE(r'), E(r')<=C(r/r')^kE(r) (dyadic r<r').
*Proof.* Lemma 3.2 gives T(r)<=CE(r), and then Lemma 2.3 gives u(r)<=CP(r) for all dyadic r. So u(r/2)=u(r)-P(r)<=(1-1/C)u(r), P(2^{-n}r)<=u(2^{-n}r)<=(1-1/C)^nu(r)<=C(1-1/C)^nP(r). This is the bound for P, which is the left inequality in (3.3). []

**The compact class K.** Let m_0(nu)=int(2-|y|)_+dnu(y). Let K be the set of all weak limits lambda of sequences nu_j in M(1/2), 0 in supp nu_j, m_0(nu_j)=1.
**Lemma 3.4.** K is compact in the weak topology and metrizable. Every lambda in K is reflectionless, 0 in supp lambda, m_0(lambda)=1, and (G2), (3.3) hold for lambda with constants depending only on s, d, C_0. If x in supp lambda and r>0, then lambda_{x,r}:=lambda(x+r.)/m_0(lambda(x+r.)) is in K, and lambda_{x,r} depends continuously on (lambda,x,r) (if lambda_j->lambda, x_j in supp lambda_j, x_j->x, r_j->r>0).
*Proof.* Compactness, (G2), (3.3): 1.4 and Lemma 3.3. To see that lambda is reflectionless let phi be Lipschitz with compact support, int phi dlambda=0, and phi_j=phi-chi int phi dnu_j/int chi dnu_j as in Section 2; the correction tends to 0. In <R nu_j,phi_j>=0 the pairs with |x-y|<=delta contribute at most C_phi u_j(delta)<=C_phi delta^k and the far part |y|>R at most C_phi T_j(R)<=C_phi R^{-k}, uniformly in j (h_j(1) is comparable to 1);
the remaining kernel is continuous after a smooth cut-off. So the equation passes to the limit. The other statements follow by diagonal sequences. []

For lambda in K we write h_lambda(r)=lambda(B(0,r)), D_lambda(r)=h_lambda(r)r^{-s}, and S lambda=lambda_{0,1/2} (zoom by the factor 2 at the point 0). S: K->K is continuous.

## 4. Minimal growth and dimension reduction
In Sections 4-7 let nu in M(0), that is, (G1) holds. Let C(nu) in K be the closure of the set of all nu_{x,r}, x in supp nu, r>0 (normalized by m_0). It is compact and closed under (lambda,x,r)->lambda_{x,r}. Let
 beta=lim_{n->oo}(1/n)inf_{k in Z}log2[h(2^{k+n})/h(2^k)] (the limit exists by superadditivity).
(4.1) s-1<beta<=s: the first inequality is (3.3), the second one follows from h(2^n)<=Lambda 2^{sn}.
(4.2) For every eps>0 there is C_eps with h_lambda(r')>=C_eps^{-1}(r'/r)^{beta-eps}h_lambda(r) for lambda in C(nu), 0<r<r'. With kappa=s-beta in [0,1): D_lambda(r)<=C_eps(r'/r)^{kappa+eps}D_lambda(r') for r<r'.
Let l(lambda)=log2[m_0(lambda)/m_0(lambda(./2))], where lambda(./2)(A)=lambda(A/2); l is continuous on C(nu), and sum_{i<n}l(S^i lambda)=log2[1/m_0(lambda(2^{-n}.))] differs from log2[h_lambda(1)/h_lambda(2^{-n})] by at most C. Let Pi be the set of the S-invariant Borel probability measures P on C(nu) with int l dP=beta.
**Lemma 4.1.** Pi is not empty; if P in Pi, almost all ergodic components of P are in Pi; if P in Pi is ergodic, then (1/n)log2[h_lambda(1)/h_lambda(2^{-n})]->beta for P-almost every lambda.
*Proof.* By (4.2) int l dP>=beta for every invariant P. Choose k_n with log2[h(2^{k_n})/h(2^{k_n-n})]<=beta n+o(n) and let P be a weak limit of (1/n)sum_{i<n}delta_{S^i nu_{x_0,2^{k_n}}}. P is S-invariant and int l dP<=beta. The rest is Birkhoff's theorem. []

**Proposition 4.2 (touching points).** Let lambda in C(nu), p in supp lambda, e a unit vector, a>0, and (y-p).e>=-|y-p|^2/(2a) for all y in supp lambda. Suppose that (1/n)log2[lambda(B(p,1))/lambda(B(p,2^{-n}))]->beta. Then for every R>=1
(1/n)sum_{i<n} int (y.e)_+(R-|y|)_+ dlambda_{p,2^{-i}}(y) -> 0 (n->oo).
*Proof.* Translate p to 0. Write v(y)=y.e, h(r)=lambda(B(0,r)), D(r)=h(r)r^{-s}, r_i=2^{-i}, a_i=D(r_i); so a_i=2^{kappa i+o(i)}. Let M_i=int v_+(y)(2-|y|)_+dlambda_{0,r_i}(y)<=C. By doubling the integral in the claim is at most C_RM_{i-j(R)}; so it is enough to show that for every f in (0,1) the set A={i: M_i>=f} has density 0.
If i in A, then int_{B(0,2r_i)}v_+dlambda>=cf r_ih(r_i). Let theta=c'f be a power of 2, c' small. The points with |y|<theta r_i or v<theta r_i contribute at most half of this. So
(4.3) int_{G_i}v dlambda>=cf r_ih(r_i), G_i={y in supp lambda: theta r_i<=|y|<=2r_i, v(y)>=theta r_i}. Every y belongs to at most C(f) of the sets G_i.
Let psi_r(y)=(1-|y|/r)_+, divided by its integral. We use the e-component of the equation; there K(x-y).e=(v(x)-v(y))|x-y|^{-s-1}. All small scales and all tails are controlled by (3.3): u<=CP, T<=CE.

*Case kappa=0.* Let tau=r_j<r_1:=r_{j'}<=a and phi=psi_tau-psi_{r_1}, B=B(0,2r_1). The double integral with psi_{r_1} and the exterior integral are at most CD(r_1). In the double integral with psi_tau the pairs in B(0,4tau) give at most CD(tau); in the other pairs K(x-y) may be replaced by K(-y) with an error CtauT(tau)<=CD(tau). Hence |int_{4tau<|y|<=2r_1}v|y|^{-s-1}dlambda|<=C(D(r_1)+D(tau)).
The negative part of v is at most |y|^2/(2a) and contributes at most C(r_1/a)D(r_1). So by (4.3), with Q=Q(f)>=1,
(4.4) sum_{i in A, j'<=i<=j}a_i<=Q(a_{j'}+a_j) for all j_0<=j'<j.
Suppose |A cap [j_0,n]|>=delta n for infinitely many n, delta>0. Let B_k=sum_{i in A, j_0<=i<=k}a_i. If B_k->oo, then a_k>=B_k/Q-a_{j_0}>=B_k/(2Q) for k>=k_1, so B_k>=(1-1/(2Q))^{-1}B_{k-1} for k in A, k>k_1, and a_n>=B_n/(2Q) grows exponentially in delta n for these n. This contradicts a_n=2^{o(n)}.
If B_k is bounded, then a_j->0 along A, and (4.4) gives R_k:=sum_{i in A, i>=k}a_i<=Qa_k for k>=j_0. So R_{k+1}<=(1-1/Q)R_k for k in A. For the largest k in A cap [j_0,n] we get a_k<=R_k<=C(1-1/Q)^{delta n-1}, against a_k=2^{o(k)}, k<=n. So A has density 0.

*Case 0<kappa<1.* Let eta<1/4 be a power of 2, w(x)=v(x)+eta|x|. If x in supp lambda and |x|<=eta a, then w(x)>=eta|x|-|x|^2/(2a)>=(eta/2)|x|. Let N(t)=lambda({|x|<=eta a, w(x)<t}), q(t)=N(t)/N(t/2). Let tau, r_1 be dyadic, 4tau/eta<=r_1<=eta a/8.
The points x of supp lambda with |x|<=eta a, w(x)<tau lie in B(0,2tau/eta). So there is a Lipschitz function psi>=0 with support in B(0,r_1) that is equal to (tau-w)_+ on supp lambda cap B(0,eta a). J:=int psi dlambda>=(tau/2)N(tau/2). Take phi=psi/J-psi_{r_1}, B=B(0,2r_1). As before
|1/2 int int_{BxB}(v(x)-v(y))(psi(x)-psi(y))|x-y|^{-s-1}dlambda dlambda|<=CJD(r_1).
On supp lambda cap B we have v=w-eta|.| and (w(x)-w(y))(psi(x)-psi(y))=-|w(x)-w(y)||psi(x)-psi(y)|. Therefore
(4.5) Sigma:=1/2 int int_{BxB}|w(x)-w(y)||psi(x)-psi(y)||x-y|^{-s-1}dlambda dlambda<=CJD(r_1)+(eta/2)int int_{BxB}|x-y|^{-s}|psi(x)-psi(y)|dlambda dlambda.
In the last integral the pairs with |x-y|<=tau give at most CN(tau)u(tau)<=CN(tau)tau D(tau)<=Cq(tau)JD(tau) (|psi(x)-psi(y)|<=2|x-y|, and w<tau at x or at y); the other pairs give at most CJ sum_{tau<=t<=4r_1}D(t).
*Lower bound.* Let i in A, r_i<=r_1, r_i>=K_f tau/eta with K_f=4/theta. If psi(x)>0 and y in G_i, then |x|<=2tau/eta, w(y)>=v(y)>=theta r_i>=4tau/eta, so psi(y)=0, w(y)-w(x)>=v(y)/2 and |x-y|<=3r_i. By (4.3) Sigma>=c_f J sum D(r_i) over these i. Altogether
(4.6) c_f sum_{i in A, K_f tau/eta<=r_i<=r_1}D(r_i)<=C[D(r_1)+eta q(tau)D(tau)+eta sum_{tau<=t<=4r_1}D(t)], c_f>0 independent of eta, tau, r_1.

Suppose A has upper density >4delta>0. *(i)* Since q>=1 and prod_{j_0<=j<=n}q(r_j)<=N(r_{j_0})/N(r_{n+1})<=C(lambda,eta)/h(r_{n+2})<=C(lambda,eta)2^{(s+1)n} by (3.3), at most delta n of the numbers j<=n satisfy q(r_j)>C':=2^{(s+2)/delta}, if n>=n(lambda,eta). C' does not depend on eta.
*(ii)* Call i good if a_{i'}<=G2^{-kappa(i-i')/2}a_i for j_0<=i'<=i. We claim: for some G=G(delta) at most delta n of the numbers i<=n are not good, for large n. Let F_i=log2 a_i-kappa i/2=kappa i/2+o(i) and F*_i=max_{i'<=i}F_{i'}. By (4.2) F_{i+l}-F_i<=(kappa/2+eps)l+C_eps. Divide N into blocks of length l. If F_{i*}=F*_{i*} for some i* in a block, then F_i>=F*_i-Cl for all i in this block (doubling), so all of them are good with G=2^{Cl}.
In the other blocks F* is constant. In every block F* increases by at most (kappa/2+eps)l+C_eps, and up to n it increases by at least kappa n/2-o(n). So the proportion of the blocks of the first kind is at least (kappa/2-o(1))/(kappa/2+eps+C_eps/l)>=1-delta/2 if eps is small, l large and then n large.
*(iii)* Let 2^{k_eta}=K_f/eta. For infinitely many n there are at least delta n numbers i<=n with i in A, i good, q(r_{i+k_eta})<=C'. Take such an i, large, and tau=r_{i+k_eta}, r_1=r_{i-n_1}. With eps=(1-kappa)/2 we have D(tau)<=C_eps(K_f/eta)^{kappa+eps}a_i by (4.2), D(r_1)<=G2^{-kappa n_1/2}a_i, and sum_{tau<=t<=4r_1}D(t)<=[C(G,kappa)+C'_eps(K_f/eta)^{kappa+eps}]a_i. So (4.6) gives
c_f<=C[G2^{-kappa n_1/2}+eta C'C_eps(K_f/eta)^{kappa+eps}+eta C(G,kappa)+eta C'_eps(K_f/eta)^{kappa+eps}].
As kappa+eps<1, this is false if eta is small and then n_1 is large. So A has density 0. []

**Corollary 4.3.** beta=m=floor(s) (so kappa=s-m is in (0,1)), and C(nu) contains c H^m|_V for some m-dimensional linear subspace V and some c>0.
*Proof.* For lambda in K let V(lambda) be the linear span of supp lambda; dim V(S lambda)=dim V(lambda). Among the ergodic P in Pi choose one for which the almost sure value of dim V(lambda) is minimal, and let lambda be P-typical, so that Lemma 4.1 holds for it. Suppose supp lambda != V:=V(lambda). Take z in V minus supp lambda, a nearest point p of supp lambda, a=|z-p|, e=(p-z)/a in V.
From |y-z|>=a for y in supp lambda we get (y-p).e>=-|y-p|^2/(2a). By (G2) the masses of the balls centred at p and at 0 are comparable, so p satisfies the assumption of Proposition 4.2. Let P' be a weak limit of (1/n)sum_{i<n}delta_{lambda_{p,2^{-i}}}, lambda_{p,2^{-i}}=S^i lambda_{p,1}. Then P' is S-invariant and int l dP'=beta, so P' in Pi.
By Proposition 4.2 P'-almost every lambda' satisfies (y.e)_+=0 on supp lambda'. The supports of lambda_{p,2^{-i}} lie in V and in {y.e>=-2^{-i}|y|^2/(2a)}; so P'-almost surely supp lambda' lies in V cap e^perp. The ergodic components of P' contradict the minimality of dim V.
So supp lambda=V. By (G2) and doubling (packing and covering of balls in V by balls of radius r) h_lambda(r')/h_lambda(r) is comparable to (r'/r)^{dim V} for all r<r'. Hence beta=dim V is an integer in (s-1,s] by (4.1), that is, beta=m. Moreover lambda=gH^m|_V with a function g that is bounded above and below by positive constants. If x_1 is a Lebesgue point of g, then lambda_{x_1,r}->cH^m|_V as r->0. []

**Corollary 4.4 (no holes).** If lambda in C(nu) and supp lambda lies in an m-dimensional linear subspace X, then supp lambda=X, lambda=gH^m|_X with g measurable, C^{-1}c_lambda<=g<=Cc_lambda, and C^{-1}(r'/r)^m<=h_lambda(r')/h_lambda(r)<=C(r'/r)^m for r<r' (C depends only on s, d, C_0).
*Proof.* h_lambda(1)/h_lambda(2^{-n})<=C2^{mn} by covering, and >=C_eps^{-1}2^{(m-eps)n} by (4.2). So the exponent of h_lambda (at every point of supp lambda) is m=beta. If supp lambda != X, take a touching point p as above, with e in X. The limit measures P' are in Pi and live on measures lambda' with support in an (m-1)-dimensional subspace, for which h_{lambda'}(1)/h_{lambda'}(2^{-n})<=C2^{(m-1)n}; so int l dP'<=m-1, a contradiction. The rest follows as before. []

**Corollary 4.5 (non-degeneracy).** There is c_nu>0 with lambda({x in B(0,1/2): dist(x,U)>=c_nu})>=c_nu for all lambda in C(nu) and all affine (m-1)-planes U.
*Proof.* Otherwise, by compactness, there is lambda in C(nu) whose support in the interior of B(0,1/2) lies in an (m-1)-plane. Then h_lambda(1/2)/h_lambda(2^{-n})<=C2^{(m-1)n}, against (4.2) with beta=m. []

## 5. Decay of the heights at flat scales
Let d_K be a metric for the weak topology on K, F={c_XH^m|_X: X in Gr(m), normalized by m_0} (a compact set). For lambda in C(nu), t>0:
fl(lambda,t)=d_K(lambda_{0,t},F), H(lambda,t)=inf_W ( (t^2h_lambda(t))^{-1} int_{B(0,t)}dist(x,W)^2dlambda(x) )^{1/2}, W over the affine m-planes; the infimum is attained.
In this section and the next one constants may also depend on nu (through C(nu)); we write C_nu. Put alpha=s+1-m in (1,2) and gamma=(alpha-1)/2=(s-m)/2 in (0,1/2).
(5.1) H(lambda,t/2)<=C_9H(lambda,t) (same plane, doubling).
(5.2) There is eps_nu>0: if W, W' satisfy int_{B(0,1)}dist(x,W)^2dlambda<=eps^2h_lambda(1) and the same for W', eps<=eps_nu, then dist(x,W')<=C_nu eps(1+|x|) for x in W.
Proof of (5.2): by Corollary 4.5 there are x_0,...,x_m in supp lambda cap B(0,1/2) such that dist(x_i,aff(x_0,...,x_{i-1}))>=c_nu. In small balls B(x_i,rho_nu) there are points x_i' with dist(x_i',W)+dist(x_i',W')<=C_nu eps. The projections w_i of x_i' to W span W with bounded barycentric coordinates: x in W is sum theta_iw_i, sum theta_i=1, |theta_i|<=C_nu(1+|x|). As dist(w_i,W')<=C_nu eps, (5.2) follows. By scaling it holds at every scale.

**Lemma 5.1.** There are K_0 in N and gamma_0, delta_1 in (0,1), depending on nu, such that for lambda in C(nu) and I>=K_0: if H(lambda,2^i)<=delta_1 for 0<=i<=I and fl(lambda,2^i)<=gamma_0 for |i|<=K_0, then
H(lambda,1/2)<=(1/2)max( sup_{0<=i<=I}2^{-i gamma}H(lambda,2^i), 2^{-I gamma} ).
*Proof.* Suppose not. Then there are lambda_j in C(nu), I_j>=j, with H(lambda_j,2^i)<=1/j for 0<=i<=I_j, fl(lambda_j,2^i)<=1/j for |i|<=j, and H(lambda_j,1/2)>S_j/2, S_j=max(sup_i2^{-i gamma}H(lambda_j,2^i),2^{-I_j gamma}); S_j->0. Pass to a subsequence, lambda_j->lambda_*=cH^m|_X in F. h_j=h_{lambda_j}, R_j=2^{I_j}.
*(a) Heights.* Let W_i be optimal for H(lambda_j,2^i), W:=W_0. By (5.2) at the scales 2^i, dist(x,W_{i+1})<=C_nu2^{i gamma}S_j(2^i+|x|) for x in W_i (j large). Adding up, dist(x,W)<=C_nu2^{i(1+gamma)}S_j for x in W_i cap B(0,2^{i+2}), and
(5.3) int_{B(0,2^i)}dist(x,W)^2dlambda_j<=C_nu4^{i(1+gamma)}S_j^2h_j(2^i), 0<=i<=I_j.
As int_{B(0,1)}dist(x,W)^2dlambda_j->0, W=W^{(j)} converges to X. Let v_j(x) in R^{d-m} be the component of x-W orthogonal to W (an affine function of x, |v_j(x)|=dist(x,W)), V_j=v_j/S_j. The equation for the components of R orthogonal to W has the kernel (v_j(x)-v_j(y))|x-y|^{-s-1}.
*(b) Growth.* For fixed i_0 and large j: h_j(2^{i+i_0})<=2C2^{mi_0}h_j(2^i) if 0<=i<=I_j-i_0. Otherwise a limit of rescaled measures would be a lambda in C(nu) with supp lambda cap B(0,2^{i_0}) in an m-plane and h_lambda(2^{i_0})>=(3/2)C2^{mi_0}h_lambda(1), which is impossible for the right absolute constant C by covering. With i_0 large it follows that h_j(2^i)<=C_nu2^{i(m+gamma/2)}, 0<=i<=I_j. Together with (5.3) and Cauchy-Schwarz
(5.4) int_{2^i<|y|<=R_j}|V_j(y)||y|^{-s-1}dlambda_j<=C_nu sum_{i'>=i}2^{i'(1+gamma+m+gamma/2-s-1)}<=C_nu2^{-i gamma/2}, since 1+m-s-1+3gamma/2=1-alpha+3gamma/2=-gamma/2.
*(c) Equation.* For Lipschitz phi with support in B(0,rho) and B_j=B(0,R_j) let E_j(V,phi)=1/2 int int_{B_jxB_j}(V(x)-V(y))(phi(x)-phi(y))|x-y|^{-s-1}dlambda_jdlambda_j. If int phi dlambda_j=0, the equation (divided by S_j) says that E_j(V_j,phi) is minus the exterior integral, so
|E_j(V_j,phi)|<=C_rho S_j^{-1}T_j(R_j)int|phi|dlambda_j<=C_nu,rho R_j^{gamma}R_j^{m+gamma/2-s-1}int|phi|dlambda_j=o(1)int|phi|dlambda_j (T_j(R_j)<=CE_j(R_j), and alpha>3gamma/2). Fix a cut-off chi, chi=1 on B(0,1), supp chi in B(0,2), and a_j=E_j(V_j,chi)/int chi dlambda_j. Then for all phi
(5.5) E_j(V_j,phi)=a_j int phi dlambda_j+o(1)int|phi|dlambda_j (phi with support in B(0,rho)).
*(d) Energy.* Let e_j(rho)=1/2 int int_{B(0,rho)^2}|V_j(x)-V_j(y)|^2|x-y|^{-s-1}dlambda_jdlambda_j<oo. Take phi=V_j zeta^2, zeta a cut-off with zeta=1 on B(0,rho), supp zeta in B(0,2rho), in (5.5) (scalar product in R^{d-m}). From (V(x)-V(y)).(V(x)zeta(x)^2-V(y)zeta(y)^2)=|V zeta(x)-V zeta(y)|^2-V(x).V(y)(zeta(x)-zeta(y))^2,
u_j(2rho)<=CP_j(2rho), (5.3) and (5.4) we get e_j(rho)<=C_rho(1+|a_j|). Also |a_j|<=C(1+e_j(4)^{1/2}). So e_j(rho)<=C_rho(1+e_j(rho)^{1/2}) for rho>=4: e_j(rho) and a_j are bounded in j.
*(e) Limit.* Pass to a subsequence: a_j->a, V_jlambda_j->V lambda_* weakly, V in L^2_loc(X;R^{d-m}). The convergence is strong: with averages A_delta over balls of radius delta, int_{B(0,rho)}|V_j-A_delta V_j|^2dlambda_j<=C delta^{s+1}h_j(delta)^{-1}e_j(2rho)<=C_{rho}delta^k by (3.3), and A_delta V_j->A_delta V uniformly on B(0,rho) near X, as j->oo; so int zeta|V_j-L|^2dlambda_j->int zeta|V-L|^2dlambda_* for continuous L and zeta in C_c.
In E_j(V_j,phi), phi in C_c^oo, the pairs with |x-y|<delta contribute at most (e_j(2rho))^{1/2}(C_phi u_j(delta))^{1/2}<=C delta^{k/2}, and |y|>2^i contributes at most C2^{-i gamma/2}. Hence (5.5) passes to the limit. On X=R^m, with a constant c'>0:
c' int int_{XxX}(V(x)-V(y))(phi(x)-phi(y))|x-y|^{-m-alpha}dxdy=a int_X phi dx for phi in C_c^oo(X), and the L^2 mean of V over B(0,2^i) is at most C_nu2^{i(1+gamma)}, i>=0.
Since 1+gamma<alpha, V(x)(1+|x|)^{-m-alpha} is integrable and (-Delta)^{alpha/2}V is constant in the sense of distributions, also for test functions in the Schwartz class. Testing with phi=(-Delta)^{alpha/2}phi_1, where the Fourier transform of phi_1 is smooth with compact support in R^m minus {0}, shows that the Fourier transform of V is supported at 0. So V is a polynomial, of degree <=1 because of its growth.
*(f) End.* So V=L is affine. Let W'={x: v_j(x)=S_jL(pr_X x)}, an affine m-plane for large j, and dist(x,W')<=2|v_j(x)-S_jL(pr_X x)|. By (e) int_{B(0,1/2)}dist(x,W')^2dlambda_j<=4S_j^2 int_{B(0,1/2)}|V_j-L o pr_X|^2dlambda_j=o(S_j^2), so H(lambda_j,1/2)=o(S_j): a contradiction. []

## 6. Most centres see only few scales that are not flat; end of the proof of Theorem 1
*Remark.* On an m-plane the density g of a limit measure could a priori be a rough function between two positive constants (Corollary 4.4), and I do not know a proof that g is constant. Therefore flatness cannot be propagated around every point. But a bounded function has few jumps at most points, and because of (G2) one good point is enough.

**6.1 The starting configuration.** Fix gamma_0 (Lemma 5.1), made so small that fl(lambda,t)<=gamma_0 implies h_lambda(2t)<=2^{(m+s)/2}h_lambda(t) (possible since m<(m+s)/2). By Corollary 4.3 there are balls B(x_j,r_j), x_j in supp nu, such that nu_j:=nu_{x_j,r_j}->c_0H^m|_V. After passing to a subsequence there are powers of two R_j->oo and eps_j->0 with
(6.1) fl(nu_j^y,t)<=gamma_0 and H(nu_j^y,t)<=eps_j for all y in supp nu_j, |y|<=1, and dyadic t in [1/R_j,R_j]; nu_j^y is nu_j translated by -y. (Weak convergence is uniform on compact sets of (y,t).)
We write H(y,t), fl(y,t) for these quantities, h_j(t)=nu_j(B(0,t)), and theta_j(t)=h_j(t)t^{-m}. Put Y=supp nu_j cap B(0,1). For y in Y a dyadic t<=1 is called *bad for y* if fl(y,t)>gamma_0. Let n(y,t) be the number of the dyadic t' in [t,1] that are bad for y, and G_t=G_t(N)={y in Y: n(y,t)<N}. G_t decreases when t decreases. N will be chosen at the end; it depends only on nu.

**Lemma 6.1.** For every N there are numbers eps_j(N)->0 (j->oo) such that for y in G_t, t<=1:
(a) H(y,t')<=eps_j(N) for dyadic t' in [t,R_j]; (b) |pr_{V^perp}(x-y)|<=eps_j(N)|x-y| for x in supp nu_j with t<=|x-y|<=1; (c) for dyadic t' in [t,1] and z in V with |z-pr_V y|<=t'/eps_j(N) and |z|<=1/2 there is x in supp nu_j, |x-y|<=2|z-pr_V y|+t', with |pr_V x-z|<=eps_j(N)t'.
*Proof.* (a) Let H^(y,t')=max(sup{2^{-i gamma}H(y,2^it'): i>=0, 2^it'<=R_j}, (t'/R_j)^gamma). H^(y,1)<=max(eps_j,R_j^{-gamma})=:e. By Lemma 5.1 (rescaled) H^(y,t'/2)<=2^{-gamma}H^(y,t') if none of the scales 2^it', |i|<=K_0, is bad for y and H(y,.)<=delta_1 on [t',R_j]; and always H^(y,t'/2)<=C_9H^(y,t') by (5.1).
For y in G_t at most (2K_0+1)N+K_0 of the scales t' in [t,1] have no use of the first inequality. So by induction H^(y,t')<=C_9^{(2K_0+1)N+K_0}e on [t,1] as long as the right side is <=delta_1, which holds for large j. Moreover sum_{t<=t'<=1}H^(y,t')<=C(N)e.
(b) If x in supp nu_j cap B(y,t'/2) has distance rho t' from an optimal plane W_{y,t'}, then B(x,rho t'/2) has mass >=c rho^{s+1}h_j(t') by (3.3), so rho^{s+3}<=CH(y,t')^2. By (5.2) the angle between W_{y,t'} and W_{y,2t'} is at most C_nu(H(y,t')+H(y,2t')); so by (a) the angle between W_{y,t'} and V is at most C(N)e+o(1). This gives (b).
(c) Otherwise there are j->oo, y_j in G_{t_j}, t'_j in [t_j,1] and points z_j for which this fails with a fixed eps in place of eps_j(N). A limit of nu_j rescaled at (y_j,t'_j) is a lambda in C(nu) whose support lies in V by (a), (b), and which has a hole in V, against Corollary 4.4. []

**6.2 Dyadic cubes.** Identify V with R^m. For w in {0,1/3}^m let Dy^w be the grid of the cubes 2^{-l}([0,1)^m+q+(-1)^lw), q in Z^m, l in Z. Each grid is nested, and every ball B(z,rho) in V is contained in a cube of side <=C_m rho of one of the 2^m grids (one-third trick). l(Q) is the side of Q. Fix a cube Q_1 in Dy^0 with 5Q_1 in B(0,1/4). *Top cubes* are the cubes of side l(Q_1) of the grids Dy^w that meet 3Q_1; all cubes below are contained in top cubes.
Let mu_j be the image of nu_j restricted to B(0,1/2) under pr_V, f(Q)=mu_j(Q)/|Q|, Y_1={y in supp nu_j: |y|<=1/2, pr_V y in Q_1}. Let K_7>=1 be a constant (chosen in Lemma 6.3, depending only on nu), and let Tr^w be the set of the cubes Q in Dy^w (contained in top cubes) with dist(pr_V y,Q)<=K_7^2l(Q) for some y in G_{l(Q)}, |y|<=1/2. If Q is in Tr^w and is not a top cube, then its parent is in Tr^w, because G_t increases with t.
(6.2) For j>=j(N,K_7), Q in Tr^w and every child Q' of Q: C^{-1}h_j(l(Q))<=mu_j(Q')<=mu_j(Q)<=Ch_j(l(Q)), with C depending only on s, d, C_0.
Proof: let t=l(Q) and y in G_t as in the definition. If x in supp nu_j cap B(0,1/2), pr_V x in Q, then |x-y|<=C(K_7)t by Lemma 6.1(b), and two such points x,x' satisfy |pr_{V^perp}(x-x')|<=eps_j(N)C(K_7)t<=t. So they all lie in one ball of radius Ct, which gives the upper bound. By Lemma 6.1(c) there is x in supp nu_j with pr_V x at distance <=t/16 from the centre of Q'; the ball B(x,t/8) projects into Q', which gives the lower bound.

**6.3 A stopping scale.** Let p(t)=nu_j(Y_1 minus G_t)/nu_j(Y_1); p increases when t decreases. Let theta_1 in (0,1/2) be a constant (Lemma 6.2; it depends only on s, d, C_0). *Suppose that p(t)>theta_1 for some dyadic t<=1, and let t_0 be the largest such t.* Then p(t)<=theta_1 for t>=2t_0, and t_0<1/R_j by (6.1).

**Lemma 6.2.** If theta_1 is small enough, then C^{-1}theta_j(1)<=theta_j(t)<=C theta_j(1) for dyadic t in [2t_0,1] and j>=j(N,K_7).
*Proof.* Let 2t_0<=t<=l(Q_1). Call a cube Q in Dy^0, Q in Q_1, alive if it contains pr_V y for some y in Y_1 cap G_{l(Q)}. Parents of alive cubes are alive, alive cubes are in Tr^0, and Q_1 is alive. The alive cubes of side t carry at least nu_j(Y_1 cap G_t)>=mu_j(Q_1)/2, and mu_j(Q)<=C theta_j(t)|Q| for them. So theta_j(t)>=c theta_j(1); this holds for all t in [2t_0,l(Q_1)].
The rest of Q_1 is the union of the maximal cubes Q of side >=t that are not alive. Their parents are alive, so by (6.2) mu_j(Q)>=c theta_j(2l(Q))|Q|>=c theta_j(1)|Q|. Their total mass is at most nu_j(Y_1 minus G_t)<=theta_1mu_j(Q_1)<=C theta_1theta_j(1)|Q_1|. So their total volume is at most C theta_1|Q_1|<=|Q_1|/2 if theta_1 is small. Hence the alive cubes of side t have total volume >=|Q_1|/2 and mass >=c theta_j(t)|Q_1|, and therefore theta_j(t)<=C theta_j(1). []

**Lemma 6.3 (bad scales are seen by the averages).** There are K_7>=2 (a power of 2) and eta_0>0, depending only on nu, such that for every N and j>=j(N): if y in Y_1, the scale t is bad for y, y in G_{t/K_7} and t/K_7>=2t_0, then for some w there is Q in Tr^w with t/K_7<=l(Q)<=K_7t, dist(pr_V y,Q)<=K_7t, and a child Q' of Q with |f(Q')-f(Q)|>=eta_0theta_j(1).
*Proof.* A cube Q with these l(Q) and dist is in Tr^w, since y in G_{t/K_7} is contained in G_{l(Q)} (it lies in a top cube if t is small, and bad scales satisfy t<1/R_j). Suppose the lemma is false. Then for every l>=1 (K_7=2^l, eta_0=1/l) there are N_l, an index j=j_l that is as large as we like, and y_l, t_l for which the conclusion fails. We take j_l so large that eps_{j_l}(N_l)<=1/l.
Let lambda in C(nu) be a limit of nu_{j_l} rescaled at (y_l,t_l). By Lemma 6.1, used for y_l in G_{t_l2^{-l}}, supp lambda lies in V; so lambda=gH^m|_V with 1/C<=g/c_lambda<=C by Corollary 4.4. After passing to a subsequence the rescaled grids Dy^w converge to nested grids Dy_*^w, and for one w every ball of V is contained in a cube of Dy_*^w. The measures mu_{j_l}, rescaled, converge to g dx, and theta_{j_l}(t_l) is comparable to theta_{j_l}(1) by Lemma 6.2.
So all cubes Q of Dy_*^w and all their children have the same average of g. Hence all cubes of Dy_*^w have the same average, and g is constant. So lambda in F and fl(y_l,t_l)->0, but fl(y_l,t_l)>gamma_0: a contradiction. []

**6.4 Counting.** Let 2t_0<=l(Q), Q in Tr^w. By (6.2) and Lemma 6.2 f(Q) and f(Q') (Q' a child) are at most C theta_j(1). In every top cube the averages f along the nested cubes, stopped at the first cube that is not in Tr^w or has side <2t_0, form a bounded martingale with respect to Lebesgue measure. The orthogonality of its increments gives
(6.3) sum_w sum_{Q in Tr^w, l(Q)>=2t_0} sum_{Q' child of Q}|f(Q')-f(Q)|^2|Q'|<=C theta_j(1)^2.
Let Z={y in Y_1: n(y,t_0)>=N}; by the choice of t_0 nu_j(Z)>theta_1nu_j(Y_1). For y in Z let t^1>t^2>...>t^N>=t_0 be the first N bad scales. If t^i>K_7t^N, then y in G_{t^i/K_7} and t^i/K_7>=2t_0. If N>=2log2K_7+2, this holds for at least N/2 indices i. For each of them Lemma 6.3 gives a cube Q in Tr^w, l(Q)>=2t_0, with a jump >=eta_0theta_j(1).
A given cube Q is obtained only from points y in G_{l(Q)} with dist(pr_V y,Q)<=K_7^2l(Q); by Lemma 6.1(b) these points lie in a ball of radius C(K_7)l(Q), whose mass is at most C(K_7)h_j(l(Q))<=C(K_7)theta_j(1)|Q|; and for given y and Q at most 2log2K_7+1 scales t are possible. Integrating the number of these scales over Z and using (6.3) we get
(N/2)theta_1nu_j(Y_1)<=C(K_7)theta_j(1) sum_{Q with a jump}|Q|<=C(K_7)theta_j(1)(eta_0theta_j(1))^{-2}C theta_j(1)^2=C(K_7,eta_0)theta_j(1)<=C(K_7,eta_0)nu_j(Y_1).
So N<=C(K_7,eta_0)/theta_1. The right side does not depend on N and j. We now fix N larger than this number (and >=2log2K_7+2), and then j>=j(N). This contradiction shows: **p(t)<=theta_1<1/2 for all dyadic t<=1. In particular G_t is not empty for any t in (0,1].**

**6.5 End of the proof of Theorem 1.** N and j are fixed. Let t<=1 be dyadic and y in G_t. At the dyadic scales t' in [t,1/2] that are not bad for y, nu_j(B(y,2t'))<=2^{(m+s)/2}nu_j(B(y,t')) by the choice of gamma_0; at the fewer than N bad ones the factor is at most C. So h_j(1)<=C^{N+1}t^{-(m+s)/2}h_j(t), that is, h_j(t)>=c t^{(m+s)/2} for all t in (0,1], with c>0 independent of t. On the other hand (G1) gives h_j(t)<=C_jt^s. Since (m+s)/2<s, this is false for small t. So the class M(0) is empty, which is Theorem 1. []

## 7. Proof of Theorem 2
Both sides are homogeneous of degree 3 in mu, so let Lambda=1. Suppose there is no constant for (s,d,C_0). Then for every n there is mu=mu_n as in the theorem with int int(mu(B(x,r))/r^s)^2(dr/r)dmu>n(liminf int|R_eps mu|^2dmu+|mu|), |mu|=mu(R^d). Let h(r)=mu(B(x_0,r)), x_0 in supp mu, and a_k=h(2^k)2^{-ks}<=1. The left side is at most C|mu| sum_ka_k^2.
Choose delta=delta_n>0 along a sequence that attains the lower limit, so small that with A=sum_{2^k>=delta}a_k^2 (finite, since a_k<=|mu|2^{-ks})
(7.1) A>=cn(|mu|^{-1}int|R_delta mu|^2dmu+1).
*Scales with controlled neighbours.* Let 0<sigma<=1/2 and let Kc be the set of k with 2^k>=delta and a_{k'}<=2^{sigma|k-k'|}a_k for all k' with 2^{k'}>=delta. For given k' let k maximize a_k2^{-sigma|k-k'|}; then k is in Kc and a_{k'}<=2^{-sigma|k-k'|}a_k. So sum_{k in Kc}a_k^2>=c_sigma A, and for L in N, sum_{k in Kc, 2^k>=2^L delta}a_k^2>=c_sigma A-L.
*Bessel inequality.* Let chi in C_c^oo, chi>=0, chi>=1 on B(0,1). For a Lipschitz function phi with compact support let phi_{x,k}(y)=h(2^k)^{-1}[phi((y-x)/2^k)-c_{x,k}chi((y-x)/2^k)], with c_{x,k} such that int phi_{x,k}dmu=0. Then |phi_{x,k}|<=C_phi/h(2^k), Lip phi_{x,k}<=C_phi/(2^kh(2^k)), supp phi_{x,k} in B(x,C_phi2^k).
Hence |int phi_{x,k}phi_{x',k'}dmu|<=C_phi2^{-|k-k'|}/h(2^{max(k,k')}), and this is 0 if |x-x'|>C_phi2^{max(k,k')}. By Schur's test and duality
(7.2) sum_k int|int g phi_{x,k}dmu|^2dmu(x)<=C_phi int|g|^2dmu.
Let nu=nu_{x,k}, nu(U)=mu(x+2^kU)/h(2^k). Then R_delta mu(x+2^ky)=a_kR_{delta2^{-k}}nu(y). So int R_delta mu phi_{x,k}dmu=a_kb_phi(x,k), b_phi(x,k)=int R_{delta2^{-k}}nu.phi^~dnu, phi^~=phi-chi int phi dnu/int chi dnu. By (7.2) and (7.1) sum_ka_k^2int|b_phi(x,k)|^2dmu(x)<=C_phi|mu|A/n.
Compare with the sum over Kc: for every finite set Phi of functions phi, every L, and n>=n(Phi,L,sigma), there are k in Kc with 2^k>=2^L delta and x in supp mu with sum_{phi in Phi}|b_phi(x,k)|^2<=C_{Phi,sigma}/n.
*Limit.* Let n->oo, L=L_n->oo and Phi=Phi_n increase to a countable family, slowly. We get measures nu_n with (G2), nu_n(B(0,1)) in [1/C_0,C_0], 0 in supp nu_n, nu_n(B(0,2^i))<=C2^{is+sigma|i|} for i>=-L_n, and for each phi of the family
b_phi=1/2 int int_{|y-z|>eps_n}K(y-z)(phi^~(y)-phi^~(z))dnu_ndnu_n->0, eps_n<=2^{-L_n}.
The pairs with |y-z|<rho contribute at most C_phi rho^{1-sigma}, and by int phi^~dnu_n=0 the part |z|>R at most C_phi R^{-1+sigma}. So a weak limit lambda_sigma is reflectionless (take a family that is dense in the Lipschitz functions with bounded supports and constants), it satisfies (G2) with C_0', lambda_sigma(B(0,1))>=c and lambda_sigma(B(x,2^i))<=C2^{is+sigma|i|} for all i in Z and all x, C independent of sigma.
So lambda_sigma is in the class M(sigma) for the constant C_0'. If this happens for sigma=1/2,1/3,1/4,..., then, by Lemma 3.4 (for C_0'), a subsequence of the normalized measures lambda_{1/l} converges to a reflectionless measure lambda != 0 with (G2) and lambda(B(x,r))<=Cr^s for all balls. This contradicts Theorem 1. So for some sigma the assumption was wrong, and the constant C exists.
*Consequences.* If R_mu is bounded on L^2(mu), then the right side is finite, so sum_ka_k^2<oo and mu(B(x,r))/r^s->0 uniformly on supp mu. If H^s(E)<oo, cover E cap supp mu by sets U_i of diameter <=delta with sum(diam U_i)^s<=C(H^s(E)+1); then mu(E)<=sum mu(B(x_i,diam U_i))<=o(1)(H^s(E)+1) as delta->0. []

## 7a. Proof of Theorem 4
Suppose the theorem is false. Then for every l there is mu=mu_l with (G1) for which the inequality fails with sigma=1/l, N=l, C=l. By monotone convergence there is delta>0 with
(7.3) I:=int int_{Z, r>l delta}theta^2dmu dr/r>=(l/2)int|R_delta mu|^2dmu, 0<I<oo
(take delta small along a sequence that attains the lower limit; if the lower limit is 0, make the right side small compared with a fixed positive part of the left side; I<oo since mu is finite and theta<=mu(R^d)r^{-s}).
For Lipschitz phi with compact support in B(0,rho) and (x,r) in Z, l>=8rho, let phi_{x,r}(y)=mu(B(x,r))^{-1}[phi((y-x)/r)-c chi((y-x)/r)], int phi_{x,r}dmu=0, as in Section 7. By (Z2) mu(B(x,2rho r))<=C_rho mu(B(x,r)). Let H=|int phi_{x,r}phi_{x',r'}dmu| for (x,r),(x',r') in Z. If r'<=r, then H<=C_phi(r'/r)/mu(B(x,r)), and H=0 unless |x-x'|<=2rho r; so int int_{r'<=r}H dmu(x')dr'/r'<=C_phi.
If r'>r, then H<=C_phi(r/r')/mu(B(x',r')) and |x-x'|<=2rho r'; cover B(x,2rho r') by C_rho balls B_i of radius r'/2; int_{B_i}dmu(x')/mu(B(x',r'))<=1, because B_i lies in B(x',r') for x' in B_i. So int int_{r'>r}H dmu(x')dr'/r'<=C_phi. By Schur's test and duality int int_Z|int g phi_{x,r}dmu|^2dmu dr/r<=C_phi int|g|^2dmu.
Take g=R_delta mu. As in Section 7, int R_delta mu phi_{x,r}dmu=theta(x,r)b_phi(x,r), b_phi(x,r)=int R_{delta/r}nu.phi^~dnu, nu(U)=mu(x+rU)/mu(B(x,r)). With (7.3): the mean of |b_phi|^2 with respect to the probability measure I^{-1}theta^2dmu dr/r on Z cap {r>l delta} is at most 2C_phi/l.
So for finite sets Phi_l that increase slowly to a countable dense family there are (x_l,r_l) in Z, r_l>l delta, with sum_{phi in Phi_l}|b_phi(x_l,r_l)|^2->0. The measures nu_l=mu_l(x_l+r_l.)/mu_l(B(x_l,r_l)) satisfy 0 in supp nu_l, nu_l(B(0,1))=1, (G2) for the points in B(0,l) and the radii in [1/l,l], nu_l(B(y,t))<=2t^{s-1/l} for |y|<=l, t<=1, and nu_l(B(0,t))<=2t^{s+1/l} for t>=1.
Pass to a weak limit lambda. As in 1.4, lambda satisfies (G2) with a constant C_0', and lambda(B(0,1))>=1. Moreover lambda(B(y,t))<=2t^s for t<1 and all y, and lambda(B(0,t))<=2t^s for t>1; with (G2), (G1) follows for lambda. The pairs with |y-z|<rho' contribute at most C_phi rho'^{1-1/l} to b_phi, the far part |z|>R at most C_phi R^{-1+1/l}, and the truncation radius delta/r_l tends to 0. So <R lambda,phi>=0 for all phi with int phi dlambda=0: lambda is reflectionless. This contradicts Theorem 1. []

## 8. Remarks, ledger, literature
**8.1 Pointwise form.** For x in supp mu the Wolff potential W^mu(x)=int_0^oo(mu(B(x,r))/r^s)^2dr/r is comparable to sum_k(h(2^k)2^{-ks})^2 for every x. So Theorem 2 gives W^mu(x)<=C(|mu|^{-1}liminf int|R_eps mu|^2dmu+Lambda^2) for *all* x in supp mu. If R_mu is bounded with norm A, then (G1) holds with Lambda<=CA, W^mu<=CA^2 on supp mu, and int_Q W^mu dmu<=CA^2mu(Q) for every cube Q: this is N041(b) for the class (G2), in every dimension.
**8.2 What the theorem says about counterexamples.** Let s be non-integer. A counterexample to N041 or N045 (they are open for min(s,d-s)>14, d>=59) cannot have ball masses that are comparable at all points of the support at each scale. So all "mean-field" constructions are excluded: products and iterated bundles of manifolds, lattices, Cantor sets, with arbitrary scale ratios and dimensions, as long as the mass is spread evenly in each generation.
What remains are measures for which mu(B(x,r))/mu(B(y,r)) is unbounded for x,y in the support (light and heavy parts at the same scale). (The constant C in Theorem 2 comes from compactness; it may grow with d. In the limit d->oo approximate equilibria with an exponentially small error are not excluded.)
**8.3 Where (G2) is used.** (i) There is one function h for all points; so a property of h that is found near one special point (a touching point, a Lebesgue point, a point with few bad scales) holds everywhere. (ii) Local energies are comparable at all points (1.1). The proof does not use a lower bound for the density, and no positivity of a quadratic form of three points.
**8.4 Integers.** For integer s the statement "nu=0" is false (planes). Lemma 2.1 and Lemma 3.2 give only the non-strict exponents s-1 and s+1; the case of integers is not treated here.

**Ledger.** Theorem 1 [proved, Sections 1-6]; Theorem 2 [proved, Section 7]; Proposition 3 [proved, Lemma 3.3]; Theorem 4 [proved, Section 7a]. Not claimed: anything for measures without (G2); explicit constants; integers s.

**Literature (search of 30 December 2026).** M. Vihtila, Proc. AMS 124 (1996), 3797-3804: AD-regular measures, s not an integer (tangent measures at a touching point). J. Mateu, X. Tolsa, Proc. LMS 89 (2004) (s=d-1), X. Tolsa, J. Geom. Anal. 21 (2011) (arXiv:1001.2986, all 0<s<d), V. Eiderman, A. Volberg, Indiana Univ. Math. J. 60 (2011): sharp L^2 bounds for the natural measures of symmetric Cantor sets.
M. C. Reguera, X. Tolsa, Trans. AMS 368 (2016): all measures on uniformly disconnected sets, d-1<s<d. B. Jaye, F. Nazarov, M. C. Reguera, X. Tolsa (arXiv:1602.02821): all measures, d-1<s<d; its introduction says that for s>1, s<d-1 only Cantor-type measures and Vihtila's theorem were known. This project: d<=58 or min(s,d-s)<=14 (N041); Cantor-type sets with large branching for all s (N041); densities that vary slower than every power (constructor B, Theorem V).
Verdict: Theorems 1, 2: NEW AS FAR AS WE CAN TELL. Methods: tangent measures at touching points (Vihtila), blow-up and compactness (Jaye-Nazarov), energy tensor (constructor C, Lemma 7) and stationary matrix measures with constant range (as in the theory of varifolds), excess decay for heights (preprint DOI 10.83295/x64v-efgw for s=n; here order alpha in (1,2)), Carleson counting for bounded martingales. Zoom-invariant measures with minimal exponent: Furstenberg, Hochman (scenery flow).

**Steps an auditor should attack first.** 1. Lemma 2.2(i),(ii): the limit of the stress tensors, V=0. 2. Lemma 2.1: tangent measures and the Pliss-type choice of the scale. 3. Lemma 2.3: the last chain of inequalities (P increases, u almost constant). 4. Lemma 3.2: counting of the bad scales, order of limits. 5. Proposition 4.2: sign in (4.5), independence of C' of eta, order of the choices (delta, C', G, eta, n_1). 6. Lemma 5.1: tails up to R_j, term 2^{-I gamma}. 7. Section 6: independence of K_7, eta_0, theta_1 of N; Lemma 6.2. 8. Section 7: Bessel inequality, sigma->0.
