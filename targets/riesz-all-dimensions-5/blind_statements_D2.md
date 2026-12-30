Curated by Paata Ivanisvili

# Statements for a blind reconstruction, part 2: integer dimension (constructor D, 30 December 2026)

**Setting.** 2<=n<d integers, K(z)=z|z|^{-n-1} for z in R^d, B(x,r) closed balls, positive Borel measures, finite on bounded sets. For a finite measure mu, R_eps mu(x)=int_{|x-y|>eps}K(x-y)dmu(y); "R_mu is bounded" means that the operators f->R_eps(f mu) are bounded on L^2(mu) uniformly in eps>0. Let r_0 in (0,oo]. Conditions on mu:
(G2) there are C_0>=1 and a function h with C_0^{-1}h(r)<=mu(B(x,r))<=C_0h(r) for all x in supp mu, 0<r<=r_0;
(L) there are k_1 in (0,1), c_1>0 with h(r')>=c_1(r'/r)^{n-1+k_1}h(r) for 0<r<r'<=r_0 (all r' if r_0=oo).
Put D(r)=h(r)r^{-n}. No lower bound for D is assumed.

*Reflectionless* (for the n-Riesz transform; measures with nu(B(x,r))<=Lambda r^n for all balls): <R nu,phi>=0 for every Lipschitz function phi: R^d->R with compact support and int phi dnu=0, where, for supp phi in B(a,rho) and B=B(a,2rho),
<R nu,phi>=1/2 int_B int_B K(x-y)(phi(x)-phi(y))dnu dnu + int phi(x) int_{B^c}(K(x-y)-K(a-y))dnu(y)dnu(x).

**Theorem 5.** (a) Let mu be a finite measure with (G2) and (L) for some r_0>0, let R_mu be bounded, and suppose limsup_{r->0}D(r)>0. Then mu is n-rectifiable (that is, mu is absolutely continuous with respect to H^n and is carried, up to a null set, by countably many Lipschitz images of R^n), and liminf_{r->0}D(r)>0.
(b) In particular: if E in R^d, 0<H^n(E)<oo, mu=H^n|_E satisfies (G2) and (L), and R_mu is bounded, then E is n-rectifiable up to a set of H^n-measure 0.

**Theorem 6.** Let nu != 0 be reflectionless, nu(B(x,r))<=Lambda r^n for all balls, and let nu satisfy (G2) and (L) with r_0=oo. Then D(r)>=c_* sup_{t>0}D(t) for all r>0, where c_*>0 depends only on n, d, C_0, k_1, c_1.

**Lemma 1.1.** For nu as in Theorem 6 there are k_2 in (0,1) and C, depending only on n, d, C_0, k_1, c_1 (not on Lambda), with h(r')<=C(r'/r)^{n+1-k_2}h(r) for all 0<r<r'.

*Allowed to use without proof:* standard facts on weak convergence, doubling measures, Lebesgue points, ergodic theorem, Calderon-Zygmund theory, Sobolev functions; the quantitative Reifenberg theorem for measures (Edelen, Naber, Valtorta, arXiv:1612.08052, Theorems 2.6, 2.11, Corollary 2.13); the theorem of Azzam and Tolsa (GAFA 25 (2015), Theorem 1.1: a measure mu with 0<limsup r^{-n}mu(B(x,r))<oo and int_0^1 beta_{mu,2}(x,r)^2dr/r<oo for mu-almost every x is n-rectifiable).
*Not to be used:* the theorem for AD-regular measures in the preprint DOI 10.83295/x64v-efgw.
