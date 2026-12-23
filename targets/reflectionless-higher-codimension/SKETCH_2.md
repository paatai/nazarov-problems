Curated by Paata Ivanisvili

# Sketch 2: the open part (after the freeze of constructor_A.md at 03:20 PT, 22 December 2026)

Aim: exclude measures with H^{n-1}(S∩B(x,r)) = infty for all x in S, r > 0. Notation of constructor_A.md.

P1. (good pairs) The regularity scale is comparable to dist(x,S): for every eta there is c(eta) > 0 with E(x,r) <= eta for x in Reg, r <= c(eta) dist(x,S). [Compactness + "S empty ==> flat" + lower semicontinuity of S.] So Reg is one nearly flat sheet at the Whitney scale of S.

P2. (all pairs) Sharp form of Theorem 2: for every compactly supported rectifiable n-cycle Z mod 2: b mu(Z∩Sigma) <= int_{Z\Sigma} |grad u| dH^n. Pieces of Sigma are absolutely minimizing for the weight |grad u|, even if the other sheets are free of charge.

P3. Extremal slopes. (i) Inside S: there is an extremal measure with a line l in S, u = -lambda_0 x.e on l, u >= -lambda_0 x.e on S. The only obstruction to Theorem 5 are "bowls" (regular sheets that go below their own boundary). (ii) Over Sigma: the contact points form a geometric sequence p_k on a ray, all p_k regular, the sheets are tangent to the spheres from outside.

P4. For a.e. c the set S∩{u=c} is H^{n-1}-null and separates {u<c} from {u>c} in Sigma. A relative isoperimetric inequality on Sigma would finish the proof.

P6. (good pairs) DIMENSION GAP: there is alpha = alpha(d,n,c_0,C_0) > 0 such that S empty or dim_H(S∩B(x,r)) >= n-1+alpha for all x in S, r > 0. Proof: n(eps) := min over the class of the number of eps-separated points of S∩B(0,1), 0 in S, is supermultiplicative; if n(eps) eps^{n-1} did not tend to infinity, a limit measure would have H^{n-1}(S∩B(0,1/2)) < infty, against Theorem 6(a). Supermultiplicativity then gives a power gain. So S is uniformly fat (positive capacity of order n-1 in every ball).

P7. (good pairs) EXTREMAL LINE: lambda_0 = min over the class, x in S, of sup_{y in S} (u(x)-u(y))/|x-y| is positive and attained; nearly optimal descents exist at all scales; the extremal measures contain a ray in S on which u = -lambda_0|x|, and after translation a whole line. So the question is reduced to excluding bowls: sheets on which u < -lambda_0 x.e somewhere.

P5. Averages at a typical edge V (law invariant under translations along V and under dilations): mean potential ubar >= m_1 dist(., V+R e_1) >= 0, and int |z|^{-2} ubar dmubar = - E Virial(mu - mubar). No sign for the right side.

P8. SPLITTING CRITERION (good pairs): S cannot be invariant under translations along e with u(x+te)=u(x)-at on S, a != 0. (All level sets S_c are translates of each other, so by coarea and H^n(S)=0 they are all H^{n-1}-null; so all level sheets are cycles mod 2, only finitely many levels occur in a ball; contradiction with descents.) Consequence: if u is lambda_0-Lipschitz on S for one measure with S not empty, contradiction. So min Lip(u|_S) > lambda_0, and the open case is equivalent to min Lip(u|_S) = lambda_0.

P9. For a doubling measure nu on S (exists for every closed set) the ascending and descending slopes of u|_S agree nu-a.e.; blow-ups at typical points have Lip(u|_S) <= a(x). Missing: a typical point with a(x) = lambda_0. Weak KAM picture: lambda_0 is a critical value, lines in S are calibrated curves, "births" (points of S without past) are the obstruction.
