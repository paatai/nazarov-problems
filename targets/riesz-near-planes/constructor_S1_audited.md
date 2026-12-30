Curated by Paata Ivanisvili

# Property (M*): counterexamples, their smallest dimension, and what a replacement has to see (constructor S1)

30 December 2026, version of 12:02 PT. Notation of MSTAR_BRIEF.md. c>0: |z|^{-s-1}=c int_0^oo tau^{-(s+3)/2}e^{-|z|^2/2tau}dtau. Theta is normalized by Theta(0,1)=1. N=standard Gaussian vector, P_t=heat semigroup (variance t), tr I=trace of the matrix 𝕀. "(max)"=(2.1) of D6.

## Ledger
| Statement | Status |
|---|---|
| 1.1-1.3 exact formulas for products and for orthogonal planes | [proved] |
| (M*) fails for s=13 and s=14 (d very large), hence for all larger pairs (s+j, d+j+i) | [numerical], maximum condition checked for all centres |
| table of examples with small d-s (Section 2) | [numerical]; first ones by the hostile audit of D6 |
| d=2, 1<s<2 and d=3, 1<s<3: no violation | [numerical] |
| codimension d-s=1: negative trace for s about 1000 to 4000 | [numerical], two programs; the maximum condition only up to a small perturbation (Section 4) |
| no weight B(C), no second radial moment repairs (M*) | [numerical] |
| no radial one-centre pair (r_s,W_s), even depending on s, for s>=s_0 | [proof sketch], Section 5; for a fixed pair: Theorem N of constructor_D7.md |
| zero fields cannot have the holes on which all examples are based (Section 6) | [proved] for s integer, under a continuity assumption |
| conservation law for a k-plane contained in the support of a zero field; such a field is flat at infinity (6.2) | [proved], s=k integer |
| the trace at one centre can vanish at many scales at once (Section 5) | [numerical] |
Not claimed: anything about N045, N050.

## 1. Exact formulas
**1.1.** I_ij=-c int_0^oo tau^{-1/2}E_mu[x_i d_jTheta(x,tau)]dtau, mu=e^{-|x|^2/2}nu. *Proof.* R=-c grad int tau^{-1/2}Theta dtau (brief, Section 2). For nu=nu_1 x...x nu_n, Theta=prod Theta_i, so E_mu[x.grad Theta]=sum_iA_i prod_{j!=i}E_j, E_i(tau)=E_{mu_i}Theta_i(x,tau), A_i(tau)=E_{mu_i}[x.grad Theta_i(x,tau)]. For n equal factors
(1.1) tr I=-c n int_0^oo tau^{-1/2}A(tau)E(tau)^{n-1}dtau.
**1.2 (M orthogonal s-planes, s integer).** V_1,...,V_M pairwise orthogonal s-planes through 0 in R^{Ms}, 0<=f<=1 on R^s, p=E f(N)=1/M, nu=(2pi)^{-s/2}sum_if dH^s|_{V_i}, rho(t)=E f(t^{1/2}N)/p. Then
(1.2) tr I/c=-(1/p)int tau^{-1/2}E[f(N)N.grad P_tau f(N)]dtau+(1-p)int tau^{-1/2}E_mu[(|x|^2/tau)e^{-|x|^2/2tau}]rho(tau)dtau=:own+other.
*Proof.* For x in V_i the plane V_j, j!=i, has the density e^{-|x|^2/2tau}p rho(tau) at (x,tau). Insert this in 1.1. []
**1.3 (maximum condition).** *If rho<=1 and*
(1.3) P_tf(z)+e^{-|z|^2/2t}(1-p rho(t))<=1 for all z in R^s, t>0,
*then Theta(z,t)<=1=Theta(0,1) for all z in R^{Ms}, t>0.* *Proof.* z=sum z_i, u_i=e^{-|z_i|^2/2t}, q_i=P_tf(z_i): Theta(z,t)=sum_iq_iprod_{j!=i}u_j. By (1.3) q_i<=(1-u_i)+p rho u_i, so Theta<=sum_i(1-u_i)prod_{j!=i}u_j+rho prod u_j<=1: the last sum is at most the probability that at most one of M independent events (probabilities 1-u_i) happens. []

## 2. Counterexamples to (M*) and the smallest dimension [numerical]
In all examples 𝕀 is a multiple of 1 (symmetry), so B(C) is a number and only tr I matters; on the segment to |x|^{-(d-s)}dx (tr I>0, Theorem B) the matrix vanishes for a measure that is not flat: (M*)_{s,d} fails. If it fails for (s,d), it fails for (s,d+1) (same measure) and (s+1,d+1) (product with a line).
| s | d | example | tr I/c |
|---|---|---|---|
| 30 | 60 | audit of D6: Q^15, a=0.3 (reproduced with code_S/prod1.py) | -0.0016 |
| 28 | 56 | 14-fold product; factor: squares {0.307<=abs(x_i)<=b} in 2 coordinate planes of R^4 | -0.0004 |
| 26 | 78 | 13-fold; 3 coordinate planes of R^6, a=0.434 | -0.0077 |
| 24 | 72 | 8-fold; 3 coordinate 3-planes of R^9, a=0.321 | -0.0050 |
| 20 | 160 | 4-fold; 8 coordinate 5-planes of R^40, a=0.354 | -0.0007 |
| 18 | 18432 | 1024 orthogonal planes, density 1{a<=abs(x_i)<=b}, a=0.334 | -0.0003 |
| 14 | 71680=14*5120 | orthogonal planes, 32 orthants in each, f below | **-0.0674** (own -0.311, other +0.244) |
| 13 | 33280=13*2560 | the same | **-0.0171** (own -0.325, other +0.308) |
| 12 | | best value found (4 or 5 intervals) | +0.038 |
b is determined by b e^{-b^2/2}=a e^{-a^2/2} (E_mu|x|^2=s), a by the condition that the faces have density <=1.
*Independent check for s=14:* Monte Carlo over x with exact smoothing (code_S/mc14.py): 20,000 points: own -0.319+-0.008, other +0.241, sum -0.078+-0.008 (deterministic value -0.067).
*The densities for s=13, 14.* f=F(n_1,...,n_4) on the positive orthant and on its negative, n_j=number of coordinates with |x_i| in the j-th of the intervals (0,.24),(.24,.67),(.67,2.3),(2.3,oo); 0<=F<=1, E f is one tenth of the measure of the two orthants. F was found by successive linear programming for (1.2) under rho(t)<=1 (code_S/count2.py; F_s13.npy, F_s14.npy). F is about 1 if few coordinates are small, and about 0.1 if many are small. Condition (1.3) was checked by maximization over z in R^s for 15 values of t in [0.02,4] (code_S/checkmax.py): the supremum 1 is attained at z=0 only.
*Symmetry.* Take in every plane the 32 orthants whose sign vectors are +- the rows of a Hadamard matrix of order 16 with 16-s columns deleted: then sum eps_i eps_j=0 for i!=j, C is a multiple of 1, and so is 𝕀 up to the interaction of different orthants, which is of size 10^{-5} (Hamming distance >=6 for s=14; code_S/hadam.py). A linear code of strength 2 and minimal distance >=4 whose group is transitive on the coordinates gives a multiple of 1 exactly; then the matrix vanishes at an inner point of the segment to |x|^{-(d-s)}dx.
**2.1 Why the sign is wrong [computation].** (i) *Other planes.* If |x|^2=s for mu-almost every x, then other=(1-p)C_s, C_s=s^{(1-s)/2}e^{s/2}Gamma((s+1)/2)=0.25, 0.135, 0.073, 0.021 for s=10, 12, 14, 18: exponentially small, because mass near |x|^2=s in one plane is far from the other planes. (ii) *Own plane.* A piece with density 1 on A in R^s and the scale tau: a face with the unit normal n changes the trace by -const tau^{1/2}[(s-1-|x_tan|^2)+2(1-(x.n)^2)] per unit of area and weight e^{-|x|^2/2} (pairs across the face are missing; for the field X=xe^{-|x|^2/2} the pair (x,y) contributes (x-y).DX(x-y)). So faces with |x.n|<1 or |x_tan|^2<s-1 help the enemy; the enemy cuts the plane near the origin and leaves it uncut outside. Orthants (faces through 0, x.n=0) are better than cubes with a hole.

## 3. Small dimensions: d=2 and d=3 [numerical]
code_S/low3.py: nu=sum of small Gaussians N(x_a,h_a^2) on a polar grid (h=0.13 to 0.2 near 0, growing like 0.1|x| to 0.2|x|, |x|<=20 to 30), invariant under a finite group; 𝕀 in closed form for every tau; (max) on 5000 to 9000 pairs (z,t), t from h^2/3 to 4 max|x|^2; minimization of J=sum B_ii I_ii/c by successive linear programs with exact line search, 4 to 8 starts. For the groups D_n (n>=3) and O_h the weight B is trivial.
| d, group | s: J (value of the cone |x|^{-(d-s)}dx) |
|---|---|
| 2, D_3 | 1.2: 0.62 (1.23); 1.5: 0.54 (1.00); 1.8: 0.39 (0.52); 1.95: 0.20 (0.15) |
| 2, D_4 | 1.5: 0.63; 1.95: 0.20 |
| 2, D_2, B=1+kappa(1-C), kappa=1.5(s-1) | 1.2: 0.64; 1.5: 0.71; 1.8: 0.46; 1.95: 0.21 |
| 3, O_h | 1.2: 1.43 (1.67); 1.5: 1.39 (1.72); 2: 1.13 (1.57); 2.5: 0.83 (1.08); 2.9: 0.31 (0.29) |
| 3, D_{4h}, D_{3h}, B with kappa=1.1(s-1) to 3(s-1) | s=1.5 to 2.5: 1.2 to 1.9 (away from planes) |
**No violation in d=2, 1<s<2 and d=3, 1<s<3.** The values are upper bounds for the minimum (local search); they decrease a little when the grid is refined (convergence test in log.md). Thick planes at s near 2 in d=3 are not resolved by this grid; see D6, 7.12 and constructor_E_M.md. The minimizers for D_3 are three narrow double sectors.

## 4. Codimension d-s<=1 [numerical]
Let k=d, s=k-1, nu=|x|^{-1}(1-f(|x|))dx+sum_jl H^{k-1}|_{x_1=l(j+1/2)}|x|^{-1}f(|x|), l=(2pi)^{1/2}m, m<1 (layers of density m); f increases from about 1/3 to 1 across |x|^2=k (width of order k^{1/2}). *Reason:* the layers carry an extra self-energy; its pressure p is larger outside |x|^2=k than inside and pushes inwards: contribution int e^{-|x|^2/2}p(x)(tr P/p-x.Px/p)dx, of order -k^{1/4}; the smooth part gives +2.0 for every k.
Values of tr I/c with optimized f (reduced one-variable formula, code_S/fam2.py): m=0.9: +1.11 (k=120), +0.07 (k=1000), -1.96 (k=10^4); m=0.8: -0.66 (k=4000); m=0.6: -0.58 (k=10^4). *Second program* without the reduction (exact quadrature in (x_1,|x'|), code_S/layer_exact2.py), k=4000, m=0.8: -0.64. For non-integer s=k-eps, eps=0.1,...,0.7, layers of finite width: the same size (ratio to the smooth part 0.7 to 0.98 at k=1000).
*Maximum condition:* the layers change Theta(z,1) by at most 2e^{-pi/m^2} (3*10^{-4} for m=0.6) near z=0, and Theta(0,t)=1 for |x|^{-1}dx for all t; a perturbation of the density of somewhat larger size, as in constructor_E_M.md, 1.2-1.3, puts the maximum near (0,1) and changes the trace little. This step is not written in detail. So (M*) should fail for all d>s once s is of the order 10^4, also in codimension <=1, where N045 and N050 are known.

## 5. Which additional conditions exclude the examples?
| Condition added to (max) | Does it exclude them? | Status |
|---|---|---|
| any weight B=B(C) | no: C and 𝕀 are multiples of 1 | [proved] given the examples |
| radial weight 1+lam(|x|^2/s-1), lam=0, 1, 2, 4, 8, s=16 | no: minima -0.058, -0.037, -0.118, -0.36, -1.0 | [numerical] |
| **tr 𝕀=0 at the centre 0 for several scales t at once** | **no:** s=20: t=0.9, 1, 1.1; s=24: t=0.75, 0.87, 1, 1.15, 1.33: all these traces are 0 (error <1e-7) for a measure with (max) that is not flat; s=30: nine scales from t=0.5 to t=2, sum of the nine absolute values 6*10^{-4} (s=16: two scales yes, three not reached) | [numerical], code_S/multi.py |
| maximum over anisotropic Gaussians | no for the 40-fold cross (constructor P1, log 11:39) | [numerical + structure proved there] |
| other profiles: D=int r(sigma)Theta(z,t sigma), field X_W | no for a fixed pair and s large (D7, Theorem N, truncated cones); no pair (r_s,W_s) for s>=s_0 (5.1) | [proved] there; 5.1 [sketch] |
| zero force at the points of supp nu near a face | **yes**: see Section 6 | |
So conditions at ONE centre do not suffice, whatever finite number of scales is used; the number of scales that the enemy can satisfy grows with s. A replacement of (M*) has to test R at (or near) the points of the support, at the scales of the fine structure.

**5.1 Pairs (r_s,W_s) that depend on s [sketch].** Truncated cones: Gamma={x_1x_2>0} in each of M orthogonal s-planes, density F(log(|x|^2/s)) on Gamma, F=1 on a core, 1-eps on the rest of [l_1,l_2], 0 outside. For s->oo and l_2-l_1<=log s-C the other planes contribute o(1), and tr 𝕀 at the scale e^l is -c_0+e(l_2-l)+O(eps) in the units of (1.2), c_0=(4/pi)log 2=0.88 (from Stab(tau)/theta-theta=(2/pi^2)arctan^2(tau^{-1/2})), 0<=e(u)<=C min(u^{-1/2},e^{-u/2}) (outer edge); the inner edge helps the enemy. If no such measure is a counterexample for the pair (r,W), W>=0, then for all l_2 between the place l_c of the maximum of D and l_c+log s-C': c_0 int_{l<l_2}W<=C int_{l<l_2}W(l)e(l_2-l)dl. Hence G(l)=int_{-oo}^lW grows at least like e^{kappa_0(l-l_c)} on this range, kappa_0>0 universal. But density perturbations of an s-plane (D7, 4.1(b)) of the form A 1_{core}-1_{window} bound the mass of W in a window at distance l from the core by C times its mass near the core, because the core is a best window for r. For large s this is a contradiction. So one-centre radial functionals cannot settle all s; numbers: the profile of D7, 4.4 passes for s<=1000 and fails for s=4000 (D7, 4.8).

## 6. What zero fields know and the examples do not (s=k integer)
All examples consist of pieces of k-planes with holes (or gaps between cones). Let V be a k-plane, y'=projection of y to V, h(y)=dist(y,V), P_h=Poisson kernel of V x (0,oo) at height h: P_h(x)=c_kh(h^2+|x|^2)^{-(k+1)/2}.
**6.1 Holes [proved].** Let nu(B(x,r))<=Lambda r^k, G a bounded C^1 domain in V, the closure of G disjoint from supp nu except for dG, and let the tangential field R_V (projection of R to V) extend continuously to dG with a constant value there (this holds for a zero field whose field is continuous near dG, if dG lies in supp nu). If the right side below converges absolutely, then
(6.1) int_G int_V|x-y|^{-k-1}dnu(y)dx=int_G int_{R^d minus V}[k h^2-|x-y'|^2](h^2+|x-y'|^2)^{-(k+3)/2}dnu(y)dx.
*Proof.* For x in G: div_V of (x-y)|x-y|^{-k-1}, y in V, is -|x-y|^{-k-1}; for y outside V the divergence of (x-y')(h^2+|x-y'|^2)^{-(k+1)/2} is the bracket on the right. So int_G div_VR_V dx=right-left; it is the flux of a constant field through dG, hence 0. (Exhaust G from inside.) []
*Meaning.* A hole in V is only possible if matter outside V pushes strongly from the side k h^2>|x-y'|^2. In the examples of Section 2 the right side is exponentially small in s (as C_s), while the left side is at least c/diam G: so **no zero field looks like them; in every such example the force on the walls of the holes is of order 1.** In product examples the walls {x_i=a} are pushed into the hole.
**6.2 A full plane [proved; uses the T1 theorem and the boundedness of the Riesz transform on sums of measures].** Let nu be a nice zero field (s=k>=2; for k=1 replace |z|^{1-k} by -log|z|) and nu|_V=f H^k with f>0 almost everywhere on V. Then for all z in V
(6.2) int h(y)|y-z|^{-k-1}dnu(y)<=C(k)Lambda,
and T^{-k}nu(z+T.) converges to C_VH^k|_V for T->oo, C_V>0.
*Proof.* By the T1 theorem for non-doubling measures the Riesz transform is bounded on L^2(nu) (its value on 1 is constant in BMO(nu)), hence on L^2(nu+H^k|_V), and R=const nu-almost everywhere. U(x)=int(|x-y|^{1-k}-1_{|y|>1}(|y|^{1-k}+(k-1)x.y|y|^{-k-1}))dnu(y) is continuous, |U(x)|<=C Lambda(1+|x|)log(2+|x|), and grad_VU=-(k-1)R_V+const in L^2_loc(V). As f>0 almost everywhere, grad_VU=const almost everywhere: U is affine on V. Let chi_r(x)=r^{-k}chi((x-z)/r), chi>=0 radial, smooth, supported in B(0,1), int chi=1, and eta=chi_T-chi_r, r<T. zeta=(-Delta_V)^{1/2}eta is O(|x|^{-k-3}) and orthogonal to affine functions (its Fourier transform is O(|q|^3)), and int_V(h^2+|x-y'|^2)^{(1-k)/2}zeta(x)dx=c'P_h*eta(y'), c'>0, because the harmonic extension of (h^2+|x|^2)^{(1-k)/2} to V x (0,oo) is ((h+t)^2+|x|^2)^{(1-k)/2}. So 0=int_VU zeta dx=c'[int_Vf eta dx+int_{R^d minus V}P_h*eta(y')dnu(y)], that is
(6.3) A(r):=int_Vf chi_r dx+int_{R^d minus V}P_h*chi_r(y')dnu(y) does not depend on r.
P_h*chi_r(y')>=c h|y-z|^{-k-1} for |y-z|>=2r; P_h*chi_T<=CT^{-k}; |P_h*eta|(y')<=CT^2h|y-z|^{-k-3} for |y-z|>=4T. Hence int_{2r<=|y-z|<=T}h|y-z|^{-k-1}dnu<=C Lambda for all r<T: (6.2). So T^{-k-1}int_{B(z,T)}h dnu->0: every blow-down nu_oo lives on V. A does not depend on z in V (compare r->oo at two centres), so passing to the limit in (6.3) with the centres z+Tw and the radii T rho (P_h*chi->chi for h->0; the tail |y|>R is small by (6.2)) gives int chi_rho(.-w)dnu_oo=A for all w in V, rho>0: nu_oo=A H^k|_V, and A>=int_Vf chi_r dx>0. []
*Remarks.* 1. So a zero field that contains a full k-plane (no holes) is flat at infinity; with a Liouville theorem for zero fields that are flat at infinity it is flat. In particular two orthogonal k-planes with positive densities never form a zero field. 2. (6.3) is an exact conservation law: density of V at the scale r + Poisson-swept density of the rest does not depend on the scale. Every scale at which nu is seen by V as not flat costs density of V; this is a monotone quantity for planes. For general zero fields no analogue is known to me.

## 7. Answers to the questions of the coordinator
1. *Smallest s and d-s.* s=13 (d=33280), s=14 (d=71680, tr I/c=-0.0674), s=20 (d=160), s=24 (d=72), s=28 (d=56). In the class of densities on orthogonal planes s=12 was not reached (best +0.038). Small codimension: d-s=1 with s of the order 10^3 to 10^4 (Section 4). For the open pairs (s,d) with 15<=s<=27 and d below these values (M*) is not refuted; for instance 2, 3 or 4 orthogonal 15-planes with sign cones times a smooth radial profile give tr I/c>=0.5 (code_S/sigh.py).
   *Pairs that are refuted* (closure of the known ones, with (36,60), (40,60), (60,75) of the audit, under (s,d)->(s+1,d+1), (s,d+1)): s>=60 and d-s>=15; s>=40 and d-s>=20; s>=36 and d-s>=24; s>=28 and d-s>=28; s>=24 and d-s>=48; s>=20 and d-s>=140; s>=13 and d-s>=33267; and all d>s for s of the order 10^4 (Section 4, less certain). The other open pairs are undecided.
2. *d=2, 1<s<2 and d=3, 1<s<3:* no violation (Section 3).
3. *Which property excludes the examples:* not B(C), not radial weights, not several scales at the same centre, not anisotropic Gaussians. The equation R=0 at the walls of the holes does, and for zero fields this is a theorem (6.1), at least for s integer.
4. *Is the weaker statement ("zero field with density maximum is flat", (Z) in D6 v2) in danger?* No example of this kind was found. The examples are far from zero fields, and by Section 6 they cannot be deformed into zero fields without bringing in strong matter from larger scales.

## 8. Test set for any new candidate inequality
(a) thick planes (constructor_E_M.md); (b) products of coordinate pieces, s=20 to 30 (code_S/prod1.py); (c) orthants on orthogonal planes, optimized (code_S/count2.py, multi.py), s=13 to 30; (d) cones {x_1x_2>0} on 2 or 3 orthogonal planes, cut off far away (code_S/quad2.py; D7, 4.8); (e) layers across |x|^2=s in codimension <=1, s=10^3 to 10^4 (code_S/layer_exact2.py); (f) d=2, 3: code_S/low3.py. A candidate that uses only windows around one centre fails for one of them when s is large.
