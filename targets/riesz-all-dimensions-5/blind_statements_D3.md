Curated by Paata Ivanisvili

# Statements for a blind reconstruction, part 3: integer dimension, no growth condition from below (constructor D, 30 December 2026)

This file supersedes blind_statements_D2.md: the condition (L) of part 2 is removed.

**Setting.** 2<=n<d integers, K(z)=z|z|^{-n-1} for z in R^d, B(x,r) closed balls, positive Borel measures, finite on bounded sets. For a finite measure mu, R_eps mu(x)=int_{|x-y|>eps}K(x-y)dmu(y); "R_mu is bounded" means that f->R_eps(f mu) is bounded on L^2(mu) uniformly in eps>0. Let r_0 in (0,oo]. Condition on mu:
(G2) there are C_0>=1 and a function h with C_0^{-1}h(r)<=mu(B(x,r))<=C_0h(r) for all x in supp mu, 0<r<=r_0 (all r if r_0=oo).
Nothing is assumed about h; in particular h(r)/r^n may tend to 0 along some sequences of radii.

*Reflectionless* (for the n-Riesz transform): <R nu,phi>=0 for every Lipschitz function phi: R^d->R with compact support and int phi dnu=0, where, for supp phi in B(a,rho) and B=B(a,2rho),
<R nu,phi>=1/2 int_B int_B K(x-y)(phi(x)-phi(y))dnu dnu + int phi(x) int_{B^c}(K(x-y)-K(a-y))dnu(y)dnu(x).

**Theorem 5*.** Let E in R^d, 0<H^n(E)<oo, and let mu=H^n|_E have the property (G2) for some r_0>0. If R_mu is bounded, then E is n-rectifiable (up to a set of H^n-measure 0) and liminf_{r->0}h(r)r^{-n}>0. The same holds for every finite measure mu without atoms that has the property (G2) for some r_0>0 and limsup_{r->0}h(r)r^{-n}>0, if R_mu is bounded.

**Theorem 6*.** Let nu != 0 be reflectionless, nu(B(x,r))<=Lambda r^n for all balls, and let nu have the property (G2) with r_0=oo. Then h(r)r^{-n}>=c_* sup_{t>0}h(t)t^{-n} for all r>0, where c_*>0 depends only on n, d, C_0.

**Theorem 7.** Let nu != 0 be reflectionless with (G2), r_0=oo, and nu(B(x,r))<=Lambda r^n max(r,1/r)^{1/2} for all balls, with some Lambda<oo. Then there are k in (0,1) and C, depending only on n, d, C_0 (not on Lambda), with
C^{-1}(r'/r)^{n-1+k}<=h(r')/h(r)<=C(r'/r)^{n+1-k} for 0<r<r'.

*Main new step:* there is A_0=A_0(n,d,C_0) such that for nu as in Theorem 7 and all r>0
sum_{t<=r, t dyadic}h(t)t^{1-n} <= A_0 max( h(r)r^{1-n}, r^2 sum_{t>r, t dyadic}h(t)t^{-n-1} ).

*Allowed to use without proof:* standard facts on weak convergence, doubling measures, Lebesgue points, ergodic theorem, Calderon-Zygmund theory; the tensor inequality int int (a(x).(x-y))(a(y).(x-y))|x-y|^{-n-1}dnu dnu<=(n-1)^{-1}int int a(x).a(y)|x-y|^{1-n}dnu dnu for finite nu with finite energy and bounded Borel fields a; the quantitative Reifenberg theorem for measures (Edelen, Naber, Valtorta, arXiv:1612.08052, Corollary 2.13); the theorem of Azzam and Tolsa (GAFA 25 (2015), Theorem 1.1).
*Not to be used:* the theorem for AD-regular measures in the preprint DOI 10.83295/x64v-efgw.
