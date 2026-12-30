Curated by Paata Ivanisvili

# Statements for a blind reconstruction, part 5 (constructor D, 30 December 2026)

**Setting.** R^d, K_s(z)=z|z|^{-s-1}, B(x,r) closed balls, positive Borel measures, finite on bounded sets. R_eps mu(x)=int_{|x-y|>eps}K_s(x-y)dmu(y); "R_mu bounded" means: f->R_eps(f mu) bounded on L^2(mu) uniformly in eps>0. Tan_s(mu,x)=set of the weak limits of r_j^{-s}mu(x+r_j.), r_j->0. A measure nu has *comparable ball masses* if nu(B(y,r))<=C nu(B(y',r)) for all y,y' in supp nu and r>0, with some C.

**Theorem 16.** Let 2<=n<d be integers, s=n. For Lambda, c_1>0, theta in (0,1) there are eps, eps_0 in (0,1), depending only on n, d, Lambda, c_1, theta, such that: let mu be finite, mu(B(x,r))<=Lambda r^n for all balls, g in L^2(mu;R^d) a weak limit of R_{eps_j}mu for some eps_j->0, and let B(x_0,r_0) be a ball, V an n-plane through x_0, c>=c_1, a in R^d with
(a) |r_0^{-n}int phi((x-x_0)/r_0)dmu(x)-c int_{V-x_0}phi dH^n|<=eps for all 1-Lipschitz functions phi with support in B(0,1/eps);
(b) r_0^{-n}int_{B(x_0,r_0/eps)}|g-a|^2dmu<=eps.
Then there is a Borel set A in B(x_0,r_0) with mu(A)>=(1-theta)mu(B(x_0,r_0)), mu|_A n-rectifiable, and mu(B(y,r))>=eps_0r^n for all y in A, 0<r<=r_0.

**Theorem 17.** Let 2<=n<d, s=n, mu finite without atoms, R_mu bounded, and suppose that for mu-almost every x with limsup_{r->0}r^{-n}mu(B(x,r))>0 the set Tan_n(mu,x) contains a measure nu != 0 with comparable ball masses. Then mu restricted to {limsup_{r->0}r^{-n}mu(B(x,r))>0} is n-rectifiable.

**Theorem 15.** Let 1<s<d, s not an integer, mu finite without atoms, R_mu bounded, and suppose that for mu-almost every x with limsup_{r->0}r^{-s}mu(B(x,r))>0 the set Tan_s(mu,x) contains a measure nu != 0 with comparable ball masses. Then mu(E)=0 for every E with H^s(E)<oo.

**Theorem 18.** Let 1<s<d, s not an integer, C_0>=1. There are C_1, N>=1, eps_2, eps_3 in (0,1), C, depending only on s, d, C_0, such that with theta(x,r)=mu(B(x,r))r^{-s}
int int_0^oo theta(x,r)^2(dr/r)dmu(x)<=C(liminf_{eps->0}int|R_eps mu|^2dmu+Lambda^2mu(R^d))
for every finite mu with theta<=Lambda and the property: for mu-almost every x and all r>0, if theta(x,r)>C_1max{(r/r_1)^{eps_2}theta(x,r_1),(r_2/r)^{eps_2}theta(x,r_2)} for some r_1<r<r_2, then there is G in supp mu cap B(x,Nr) with mu(B(x,Nr) minus G)<=eps_3mu(B(x,r)) and mu(B(y,t))<=C_0mu(B(y',t)) for y,y' in G, r/N<=t<=Nr.

*Allowed to use without proof:* parts 1-3 (blind_statements_D.md, _D2.md, _D3.md), in particular: Theorem 1 of part 1; Theorem 6* of part 3 (a reflectionless measure for K_n with growth n and comparable ball masses is AD-regular) and that such a measure has rescaled limits cH^n|_V, c>0, V an n-plane; Theorem 14 of part 4 (blind_statements_D4.md) and Theorem 4 of riesz-all-dimensions-3; Theorem X of riesz-random-zoom (a nonzero reflectionless measure for K_n in R^{n+1} with growth n is cH^n on an n-plane); Edelen-Naber-Valtorta, arXiv:1612.08052, Corollary 2.13; Azzam-Tolsa, GAFA 25 (2015), Theorem 1.1.
*Not to be used:* the preprint DOI 10.83295/x64v-efgw.
