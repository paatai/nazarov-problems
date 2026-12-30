Curated by Paata Ivanisvili

# Statements for a blind reconstruction (constructor D, 30 December 2026)

**Setting.** Let d>=2, 1<s<d, s not an integer, K(z)=z|z|^{-s-1} for z in R^d. B(x,r) are closed balls. All measures are positive Borel measures on R^d, finite on bounded sets. Consider two conditions on a measure nu:
(G1) there is Lambda with nu(B(x,r))<=Lambda r^s for all x in R^d and r>0;
(G2) there is C_0 with nu(B(x,r))<=C_0 nu(B(y,r)) for all x, y in supp nu and all r>0.
So under (G2) the mass of a ball of radius r centred on the support is, up to the factor C_0, a function h(r) of the radius. No lower bound for h(r)/r^s is assumed; h(r)/r^s may oscillate without any restriction.

*Reflectionless.* A measure nu with (G1) is reflectionless (for the s-Riesz transform) if <R nu,phi>=0 for every Lipschitz function phi: R^d->R with compact support and int phi dnu=0, where, for supp phi in B(a,rho) and B=B(a,2rho),
<R nu,phi>=1/2 int_B int_B K(x-y)(phi(x)-phi(y))dnu(y)dnu(x) + int phi(x) int_{B^c}(K(x-y)-K(a-y))dnu(y)dnu(x) (a vector in R^d; both integrals converge absolutely).

For a finite measure mu and eps>0 let R_eps mu(x)=int_{|x-y|>eps}K(x-y)dmu(y).

**Theorem 1.** Let s be as above and let nu satisfy (G1) and (G2). If nu is reflectionless, then nu=0.

**Theorem 2.** For all s (as above), d and C_0 there is a constant C=C(s,d,C_0) with the following property. If mu is a finite measure on R^d that satisfies (G1) with the constant Lambda and (G2) with the constant C_0, then
int int_0^oo (mu(B(x,r))/r^s)^2 (dr/r) dmu(x) <= C( liminf_{eps->0} int|R_eps mu|^2dmu + Lambda^2 mu(R^d) ).

**Corollary.** Let mu != 0 be a finite measure with (G1) and (G2), and let the truncated operators f->R_eps(f mu) be bounded on L^2(mu) uniformly in eps. Then mu(B(x,r))/r^s->0 as r->0, uniformly in x in supp mu, and mu(E)=0 for every Borel set E with H^s(E)<oo.

**Proposition 3.** There are k in (0,1) and C>=1, depending only on s, d, C_0, such that every reflectionless nu != 0 with (G1) and (G2) satisfies for all x in supp nu and 0<r<r'
C^{-1}(r'/r)^{s-1+k} <= nu(B(x,r'))/nu(B(x,r)) <= C(r'/r)^{s+1-k}. (k and C do not depend on Lambda.)
(By Theorem 1 there is no such nu; the proposition is a step of the proof and holds also under the weaker assumption nu(B(x,r))<=Lambda r^s max(r,1/r)^{1/2} in place of (G1).)

**Theorem 4 (local form, for all measures).** Let 1<s<d, s not an integer, C_0>=1. There are sigma in (0,1), N>=1 and C, depending only on s, d, C_0, with the following property. Let mu be any finite measure with (G1), and theta(x,r)=mu(B(x,r))r^{-s}. Let Z be the set of all (x,r) with x in supp mu, r>0, such that
(Z1) mu(B(y,t))<=C_0 mu(B(y',t)) for all y,y' in supp mu cap B(x,Nr) and r/N<=t<=Nr;
(Z2) theta(y,t)<=2(r/t)^sigma theta(x,r) for all y in B(x,Nr) and 0<t<=r, and theta(x,t)<=2(t/r)^sigma theta(x,r) for all t>=r.
Then int int_Z theta(x,r)^2 dmu(x)dr/r <= C liminf_{eps->0} int|R_eps mu|^2dmu.

*Allowed to use without proof:* the known facts on weak convergence, doubling measures, Lebesgue points, ergodic theorem, martingales; for a finite measure nu with finite energy int int|x-y|^{1-s}dnu dnu and a bounded Borel vector field a: int int (a(x).(x-y))(a(y).(x-y))|x-y|^{-s-1}dnu dnu <= (s-1)^{-1} int int a(x).a(y)|x-y|^{1-s}dnu dnu.
