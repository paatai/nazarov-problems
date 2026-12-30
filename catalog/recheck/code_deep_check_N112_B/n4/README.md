Curated by Paata Ivanisvili

# Busemann-Petty Problem 5 for n=4: finite proof with own certificates

**Statement.** If K=-K in R^4 is a convex body and h_K(u) vol_3(K cap u^perp) is constant, then K is an ellipsoid.
**Normalization.** A linear image has <rho^3>=1 and 6 Cov(Unif K)=s^2 Id. Put f=rho^3, X=f-1, z=F f (equatorial mean), x=1/rho, w=cx-z, t=Laplace z,
d=z-1, Y=Pi_2 f, V=<X^2>. Then hz=c, A=<rho^4>, <rho^6>=A s^2, Pi_2 rho^6=0, and V=A s^2-1. Parameters: k (from I_0(k)=(1-(1-k)^4)/(4k)=3 pi A/(16c)), s, c, r_*=min rho.

**Inequalities that enter, and why they are true.**
1. w>=0, c grad x.grad z>=zw (support points p in K^o, q in K satisfy p.q<=1); |grad x|^2<=L^-2-x^2; t<=(1+2H^2x^2)z (Laplace h+3h>=0).
2. s l(k)<=rho,h<=s H_0(k): Brunn-Minkowski for the marginals, whose value at 0 times h is constant by hz=c.
3. <(Laplace x+3x)(bw+y)>>=0 for b,y>=0 functions of x, and partial integration of <(-psi(x)+N(x)d)t>: matrix condition M>=0.
4. Spectrum of F: r_j=(-1)^{j/2}/(j+1); ||Y||^2<=(9/4)V^2; <Xt>>=0.
5. At a shortest direction e: z(e)=c/r_*; F z(e)<=(c^2 r_*)^{1/3} (Santalo in e^perp); f>=r_*^3; f''<=D_*f-(D_*-3)L^3 on meridians; a_2+3V/2>=(1/2)sum(a_{2i}-a_{2i+2})^2.
6. Available in the programs but NOT used by the final certificates: 3z^2+2|grad z|^2-zt>=0 a.e. (it is Laplace h+3h>=0 for h=c/z, multiplied by z^3/c;
   z is in H^2 for n=4, so the measure inequality holds a.e.).

**Logic.** All multipliers give a form D(x;d,t,Y), quadratic in (d,t,Y), affine in c, with <D> <= theta(epsilon-V). Here epsilon=0.
*plain* and *axial* leaves (axial: r_* in the interval rs): D>0 and theta>=0 is a contradiction, so the box contains no nonball.
*ball* leaf (one: k in [.347,.38], s<=1.03, r_*>=.96, all c): D>=0 and theta>0, with D=0 only at the ball (x=1, d=t=Y=0, c=1). So V=0 and K is the ball.
D has a double zero there because h_X,h_d,h_t,O are chosen exactly; next to x=1 the first row is divided by x-1 (exact division).

**Initial domain** [.24,.565]x[1,1.27]x[1,1.8]x[0,1] for (k,s,c,r_*). For a nonball min rho<1<s<max rho and c>1. So H_0(k)>1 and s l(k)<1. H_0 and l increase, H_0(.24)<1, l(.565)>1,
1.27 l(.24)>1, and c=C(k)A<=C(k)s<1.27 C(.565)<1.8 with C(k)=3 pi/(16 I_0(k)). cover.py proves these numbers in rational arithmetic.

**Files.** certificates.jsonl: 184 certificates (49 plain, 134 axial, 1 ball) and 10 empty boxes, multipliers as decimal strings.
verify_exact.py, verify_exact_lib.py, zonal.py: first verifier; exact rationals, polynomials in x on each segment, Bernstein coefficients; checks the signs, M>=0 at all vertices, q_j>=theta for
j<=160 and the tail, the zonal gain, D>0 on every segment for both ends of c. verify_interval.cpp (input written by conv.py): second verifier, no common code; outward rounded
double intervals, D by polarization from its definition, Taylor arithmetic in x with bisection, other formulas for the zonal coefficients.
cover.py: the leaves cover the initial domain (pure Fractions). `bash run.sh` runs everything (10 minutes); out_*.txt are its results.
