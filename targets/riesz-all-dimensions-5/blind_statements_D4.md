Curated by Paata Ivanisvili

# Statements for a blind reconstruction, part 4: no comparability of ball masses assumed (constructor D, 30 December 2026)

**Setting.** 1<s<d real, K(z)=z|z|^{-s-1} in R^d, B(x,r) closed balls, positive Borel measures, finite on bounded sets, theta_mu(x,r)=mu(B(x,r))r^{-s}. (G1): theta_mu<=Lambda for all balls ("nice"). R_eps mu(x)=int_{|x-y|>eps}K(x-y)dmu(y). *Reflectionless*: <R nu,phi>=0 for all Lipschitz phi: R^d->R with compact support and int phi dnu=0, where for supp phi in B(a,rho), B=B(a,2rho)
<R nu,phi>=1/2 int_B int_B K(x-y)(phi(x)-phi(y))dnu dnu+int phi(x)int_{B^c}(K(x-y)-K(a-y))dnu(y)dnu(x).

**Theorem 14.** Let s be not an integer, C_0>=1. There are C_1, N>=1, eps in (0,1), C, depending only on s, d, C_0, such that
int int_0^oo theta_mu(x,r)^2(dr/r)dmu(x)<=C(liminf_{eps'->0}int|R_{eps'}mu|^2dmu+Lambda^2mu(R^d))
for every finite mu with (G1) and the following property: for mu-almost every x and every r>0, if there are r_1<r<r_2 with theta_mu(x,r)>C_1max{(r/r_1)^eps theta_mu(x,r_1),(r_2/r)^eps theta_mu(x,r_2)} (a density peak), then mu(B(y,t))<=C_0mu(B(y',t)) for all y,y' in supp mu cap B(x,Nr), r/N<=t<=Nr.
**Theorem 13 (special case).** The same for measures without peaks: theta_mu(x,r)<=C_0max{(r/r_1)^eps theta_mu(x,r_1),(r_2/r)^eps theta_mu(x,r_2)} for mu-almost every x and all r_1<r<r_2.
**Theorem 11(b).** For s not an integer, C_0>=1 there is eps_0>0 such that no reflectionless lambda != 0 satisfies (G1) and lambda(B(x,r))<=C_0(1+|x-y|/r)^{eps_0}lambda(B(y,r)) for all x,y in supp lambda, r>0.
**Lemma 1.1.** Let nu be nice and reflectionless (any real s>1), y in supp nu, sigma>0. Then there is a vector F with
1/2 int int_{B(y,2sigma)^2}K(x-z).(X(x)-X(z))dnu dnu+int X(x).int_{|z-y|>2sigma}(K(x-z)-K(y-z))dnu(z)dnu(x)=F.int X dnu for all Lipschitz fields X with support in B(y,sigma), and |F|<=C(s,d)Lambda^{2s/(2s+1)}theta_nu(y,2sigma)^{1/(2s+1)}.
**Theorem 9.** Let E be an n-dimensional linear subspace, and suppose that every nice reflectionless measure (exponent s) with support in an (n-1)-dimensional affine subspace is 0 or a multiple of H^s on an s-plane. If nu is nice and reflectionless, supp nu in E cap {y: y.e>=0} (e in E a unit vector) and 0 in supp nu, then supp nu lies in {y.e=0}.

*Allowed to use without proof:* Theorem 1 of part 1 (blind_statements_D.md: for s not an integer a reflectionless measure with (G1) and nu(B(x,r))<=C_0nu(B(y,r)) for all x,y in supp nu, r>0, is 0), its local form (Theorem 4 there) and the compactness of the class there; Theorem 4 of `riesz-all-dimensions-3/blind_statements_C.md` (if inequality (a) of N041 fails along a sequence of measures, there is a law on reflectionless measures with theta(0,1)=1 that is invariant under dilations and change of the base point with the weight theta^2), also in the form that the law is a limit of the laws of normalized zooms of the given sequence.
