Curated by Paata Ivanisvili

# N122, bodies of constant width of small volume: sketch of ideas

Started 22 December 2026, 02:15 PT. Main item: (3), the exponential rate. K has constant width 2, r_n = smallest effective radius.

## Known
- Schramm 1988: r_n >= sqrt(3+2/(n+1)) - 1, so liminf r_n >= sqrt3 - 1 = 0.7320... His Problem 2: show that lim r_n exists and compute it.
- Arman, Bondarenko, Nazarov, Prymak, Radchenko 2024: limsup r_n <= 0.89071.
- D. Radchenko, Hexagon 2612.02091v1 (Dec. 2026): a self-dual cone in R^n has solid angle >= 2^{-n} (equality: orthants).

## Idea 1 (transport of the Gauss parametrization) - first test positive
p(u) = boundary point with normal u, R(u) = matrix of the principal radii, R(u)+R(-u) = 2 Id.
Map S(u) = alpha u + beta p(u) (boundary of alpha B + beta K). For typical u one has h(u) = 1+o(1) (concentration, h is odd up to the constant).
(i) S(u) lies in K if alpha^2+2 alpha beta+beta^2|p|^2+2 alpha+beta(2-|p|^2) <= 2 (use only |q|^2 <= 2, |q-p(u)| <= 2, <q,-u> <= h(-u) for q in K).
(ii) Jacobian: det(alpha+beta R(u)) det(alpha+beta R(-u)) >= (alpha^2+2 alpha beta)^{n-1}.
So Vol K >= (alpha^2+2 alpha beta)^{n/2} up to subexponential factors. Worst case |p| = 1: 0.763 > 0.732. Best case |p|^2 = 2: 0.8207.
=> Schramm's bound is not the exponential rate. To do: write this down carefully; then improve the case |p|^2 < 2.

## Literature found so far (02:20-02:50 PT)
- Schramm 1988, last page: "PROBLEM 2. Show that lim r_n exists and compute it." Only liminf >= sqrt3-1 and limsup <= 1 were known then.
- Hall, Prymak, Sujsuntinukul, arXiv:2606.30960v2: spherical problem; for width -> 0 their lower bound is again Schramm's. "The exact asymptotic behavior remains unknown and is likely a very hard question to answer."
- Duan, Zhang, arXiv:2610.38257: item (1) of the task (at almost every antipodal pair one radius is 0, the opposite one is w) is their theorem. Not a target.

## Typical structure (heuristic, to be made rigorous)
v uniform on the sphere, H(x) = typical value of dist(v, xK) (concentrated, convex in x, H(0)=1, H'(0)=-1), Phi = H+2x = typical max_q |v-xq|.
b_x = |q|^2 for the farthest point q; Phi^2 = 1+2x+int_0^x (x-y)... (b nondecreasing, b<=2), s_x = |p|^2 for the nearest point p (nonincreasing), s_0=b_0.
For self-dual cones: b = 2, and conic intrinsic volumes (v_k = v_{n-k}) give at once 0.8207; with the 2^{-n} theorem and Ehrhard's inequality about 0.84.
