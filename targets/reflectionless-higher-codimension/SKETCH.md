Curated by Paata Ivanisvili

# Sketch: AD-regular reflectionless measures for the n-Riesz transform, 2 <= n <= d-2 (N051, N052(b))

Started 22 December 2026, 00:07 PT. Main problem: N051 for 2 <= n <= d-2. m = d-n >= 2 is the codimension.

Notation: K(x)=x|x|^{-n-1}; mu is n-AD-regular and reflectionless, normalized so that R mu = 0 on Sigma = supp mu; U = int |x-y|^{1-n} dmu(y) (renormalized), grad U = -(n-1) R mu; U is Lipschitz; L f(x) = int (f(x)-f(y)) |x-y|^{-n-1} dmu(y) on Sigma.

## Reductions (00:20-01:00 PT)
R1. Coordinates are L-harmonic, and L|x|^2 = -U (renormalized): U is the energy density of the harmonic map x: Sigma -> R^d.
R2. The square-function identity (good pairs (n,d)) is a Bochner formula: for x in Sigma, int (U(y)-U(x))|x-y|^{-n-1}dmu(y) = Q_x/2 >= 0, "=0" only if mu is n-homogeneous about x. The integral is logarithmically divergent at infinity.
R3. Hence: if U - (linear function) attains its supremum on Sigma, mu is flat (generalizes Theorem 3 of constant-potential-flat). All reflectionless cones are flat.
R4. If limsup (U(y)-U(0))/|y| <= 0 on Sigma (or after subtracting a linear function), then mu is flat (Ekeland's principle + R3 + Theorem 2).
R5. For non-flat mu: for every x in Sigma and all scales above the regularity scale rho(x), the mean of (U-U(x))/r over the sphere of radius r is positive on average in log r. So flatness follows if one excludes linear growth of U on Sigma.
R6. (Identity (*)) At a regular point x with tangent plane T, normal space N: f.p. int |x-y|^{-n-1}dmu(y) = (n+1) int |(x-y)_N|^2 |x-y|^{-n-3} dmu(y) >= 0, "=0" only if mu is flat. So the smoothed density P(x,rho) = rho int (|x-y|^2+rho^2)^{-(n+1)/2}dmu(y) increases at rho = 0+ at every regular point.
R7. Consequence of R6 and an exit-scale argument: if there is a continuous functional of density type whose maximum over the class is attained only at flat measures, then the class contains only flat measures.
R8. n = 1, all d: the Menger curvature kernel is pointwise non-negative, and the identity at one fixed centre gives finite total curvature, hence a flat blow-down. For n >= 2 the corresponding form is indefinite on conical measures.

## New tools found (01:00-02:00 PT); u := -U
T1. (all n,d) u is (n+1)-plurisubharmonic: for every (n+1)-plane E, tr_E D^2 u(X) = (n-1)(n+1) int |w_{E^perp}|^2 |w|^{-n-3} dmu(y) >= 0 (w=X-y), "=0" at one point only if Sigma lies in X+E. So u is subharmonic on every (n+1)-plane and on every (n+1)-dimensional minimal surface, and for Gamma = union of gradient lines the flux |grad u| J_n is non-decreasing upwards.
T2. Near regular points u = u(x) + c kappa dist + ..., so a compact minimal (n+1)-surface M with boundary a smooth closed part of Sigma on which u is constant contradicts the maximum principle: Sigma has no compact smooth component; properly embedded smooth sheets have mass >= c r^n in B_r.
T3. (ACF lemma, all n,d) If for some level c and some (n+1)-plane E the set {X in E : u(X) > c} is disconnected, then the Alt-Caffarelli-Friedman product on E is monotone and bounded, so one blow-down is flat and mu is flat (Theorem 2).
T4. (good pairs) S = singular set (non-flat at all small scales). At x in S, U takes values above U(x) at all scales (R5). With T2: S has no compact relatively open subset; if H^{n-1}(S)=0 (or the (n-1)-boundary mod 2 of Sigma has locally finite mass), then S is empty for every measure of the class, every blow-down is regular at its centre, and mu is flat.
Open point: exclude "edges" (an (n-1)-dimensional boundary mod 2 of infinite mass inside S).

## Structure of S for a hypothetical non-flat measure (good pairs; to be written out)
S1. S_nu depends continuously on nu (upper semicontinuity by eps-regularity; lower semicontinuity because away from lim S_j there are at most C complete smooth sheets, so U takes finitely many values and R5 gives regularity).
S2. (ascent inside S) there is eps>0: for x in S and every scale r there is y in S, |y-x| ~ r, U(y)-U(x) >= eps |y-x|. (Few complete sheets + R5.) So every x in S starts a curve in S, to infinity, along which U grows at rate >= eps.
S3. min over the class of the best slope is attained; the extremal measures contain a line l in S with U linear on l (slope lambda_0 > 0) and U <= lambda_0 x.e on S.
S4. If S is invariant along e and U(x+te)=U(x)+lambda t on S, then every level set S_c has H^{n-1}(S_c)=0 (coarea + mu(S)=0), so there are no edges, every level network is a cycle, only finitely many levels occur near a point: contradiction.
S5. If descent inside S also holds at all points and scales, a flow without births exists; aim: reduce to S4. Descent can fail only near a singular point where U is minimal on Sigma (Case A).
Remaining obstruction: Case A (0 in S and U >= U(0) on Sigma).

## Direction 1 (counterexample): symmetric configurations
In R^4 with n = 2 the orbits of the torus T^2 (|z_1|=a, |z_2|=b) are 2-dimensional. A union of orbits p_i=(a_i,b_i), geometric in scale, is 2-AD-regular, and the density on each orbit is constant. Reflectionless = two scalar equations per orbit; unknowns: two radii and one density per orbit. So the count of parameters allows solutions. To be tested.

## Direction 2 (proof): a maximum principle
Look for a functional as in R7.

## Direction 3 (proof): exclude linear growth of U on Sigma.

## Notes after 02:00 PT
N1. Induction on the codimension: if measures in R^{d-1} are flat, then every point of Sigma touched by a ball of the complement (or by a paraboloid) is regular (Lemma 1.3 of the blind reconstruction: blow-ups lie in the tangent hyperplane).
N2. P(x,r)=r int(|x-y|^2+r^2)^{-(n+1)/2}dmu(y)=d/dr u(x,r) (u extended to R^{d+1}). For every n-plane T of R^d: Delta_T P+P_rr=-(n+1)(n+3) r int |w_N|^2|w|^{-n-5} dmu <=0. So P has no interior minimum on T x (0,infty) unless mu is flat. On Sigma itself there is the extra term H.grad P (mean curvature). Question: is the minimum of P over the class (x in Sigma, r>0) attained at flat measures only? (R7 with minimum.)
N3. General scheme ("dual certificate"): at a minimum point (0,1) of P over the class: sum of int(P_rho(y)-P_1(0))h(y,rho) + int V.Rmu dmu + Rmu(0).int z k dmu, h>=0; want this quadratic form to be <=0 on positive measures, =0 only for flat ones. Pointwise kernels are impossible for n>=2 (any 3 points lie in an n-plane).
N4. With the induction hypothesis (IH: flat in codimension m-1): (a) if B(p,r) misses Sigma and touches it at z, then rho(z)>=c_1 r (compactness); (b) a non-flat Sigma is not contained in a half-space; (c) blow-ups at points of S are not contained in a half-space.
N5. Averaging arguments are circular: int b_R dmu=0 (b_R = truncated -LU) is equivalent to the monotonicity of the average of W(R); it only reproduces the Carleson condition. A pointwise extremal argument is needed.
N6. Strictness: tr_E D^2u >= c/R for all (n+1)-planes E at distance <=R from an S-point (Theorem 1 + compactness). Hence h=u-c'dist(.,S) is still (n+1)-psh on R^d; h=u on S, h=u_P-c'dist(.,S) on sheets. In Case A (0 in S, u<=0=u(0) on Sigma): mean of u over spheres of every E containing 0 is >=c'r.
N7. S3-extremal measures: v=u+lambda_0 x.e is (n+1)-psh, v>=0 on S, v=0 on the line l. The set B={v<0} on Sigma consists of regular "bowls": pieces of a sheet P below the hyperplane {x.e=U_P/lambda_0}, all of bd P above it. If there are no bowls, R3 gives flatness. If bowls have bounded depth: flat by blow-down. So bowls of size ~R exist near every point of l at every scale R. Exclude bowls?
N8. Slopes over all of Sigma: lambda_1=min over the class of sup_y U(y)/|y| (0 in S); contact points are regular, the sheet is tangent to the sphere from outside.
N9. U(x)=(n-1) int_0^infty theta(x,r)dr, theta(x,r)=mu(B(x,r))/r^n (renormalized). So w_x>0 means: S-points have lower density than their neighbours, on average over all scales ("concentration", as for thin double cones). R6 says: at regular x the density increases at the scale rho(x). A pointwise monotonicity of the density in r would finish the proof; it cannot be a formal identity (it contradicts the Q-identity at S-points).
N10. If C_0<=(1+eps)c_0 (eps=eps(n,d), good pairs): U is almost constant on Sigma, compactness + R3 + Theorem 2 give flatness. (Clean corollary.)
N11. For x in S every ball B(x,r) has H^{n-1}(S∩B)=infty (else T_0 has finite mass, conditional theorem). S has no conical blow-ups at any point.
N12. At H^1-a.e. point of an ascending curve in S: blow-ups contain a line l in S with U=lambda t on l, and the family of blow-ups is invariant under dilations and translations along l (amenable group: invariant random measure).
N13. Superharmonicity of U on (n+1)-planes means: U(x)>=int U dJ for every hitting distribution J of a controlled (n+1)-dimensional diffusion. For flat Sigma the kernel |x-y|^{-n-1}dmu is such a distribution. "Concentration" is the obstruction in general.
N14. Matrix form of R6 at a regular point x with tangent plane T: f.p. int w⊗w|w|^{-n-3}dmu = (F/(n+1)) (I_T ⊕ A_N), A_N>=0, tr A_N=1, F=f.p. int|w|^{-n-1}dmu>=c/rho(x). Hence the regular part of D^2u at x is F(0_T ⊕ (I-A_N)) >= 0 (tidal tensor, non-negative, zero on T).
N15. No certificate of the form "positive semidefinite + pointwise non-negative" exists for a one-sided extremal problem with flat equality cases when n>=2 (any two points lie in an n-plane through 0), because out-of-plane charges change the density to first order.
N16. Gap virial: a cluster separated by a large gap from the rest is contained in an n-plane: tensor virial identity E=(1/(n-1)) C D^2U_out, E>0, C>0, but D^2U_out has at most n positive eigenvalues (T1). AD-regularity excludes gaps, so this is only heuristic.
N17. If u is convex, then mu is flat (Jensen for the L-martingale + Q>=0).

## Plan of the write-up (03:00 PT)
Unconditional (all 2<=n<=d-1): T1 with equality; Lemma F (flux / quasi-minimality mod 2): A bounded relatively open in Reg, Y an n-chain mod 2 with dY=d[A] ==> mu(A)<=C M(Y); corollaries: no compact regular part, mass >= c r^n of complete sheets; ACF criterion, also with a linear function added and with any second subharmonic function (half-space of E).
Good pairs: identity Q_x(f mu)=-2(n-1) int f^2|y-x|^{-n-1}(u(y)-u(x))dmu+I_x(f), |I_x(f)|<=C, I_x -> 0 for slow ramps at conical ends (W_C= int_C (U(y)-U(0)) dsigma=0). Theorem F: affine support from below on Sigma ==> flat. Cones flat. Nearly uniform ==> flat. Porosity of S directly. Every component of Sigma, of {u<=c} and of S is unbounded. x in S ==> d[Sigma] has infinite mass near x, H^{n-1}(S∩B(x,r))=infty.

## Improvement (03:35 PT)
Main statement for good pairs becomes: *if the boundary modulo 2 of Sigma has locally finite mass (e.g. S empty, Lipschitz graphs, bi-Lipschitz images of R^n, properly embedded manifolds, or H^{n-1}(S∩B)<infty), then mu is flat.* Proof: locally finite mass ==> S=empty (blow-up at a rectifiability point of the boundary); S=empty ==> d[Sigma]=0 ==> same for the blow-down ==> S(mu_infty)=empty ==> flat (Theorem 2 of the first paper). Works also with coefficients in a finite group.
Also: S contains bi-Lipschitz arcs descending to infinity from every point; if tilted descent inside S held for all linear functions, the minimal slope argument would finish the proof; the only obstruction are "bowls" (sheets that dip below their own boundary).
