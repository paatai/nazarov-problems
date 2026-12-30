Curated by Paata Ivanisvili

# N121: hostile audit of "centroid, circumcentre and diameter: the component orthogonal to the contact points" (DO, Part 1)

Audited: `n121_DO_audit_version.md`, md5 b80cf7a92a68a500dd57653ad87c1edf. Started 30 December 2026, 07:12 PT; finished 07:52 PT.
Every step was derived again before the comparison. No report of a blind reader was opened.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1: <g-o,v> <= h*_d diam K for v orthogonal to contact points with o in their hull | **VALID** |
| Theorem 2: the constant is optimal; Delta_d >= h*_d | **VALID** |
| Corollary 3 (a): h_{1,d} = c_d/2 | **VALID**; it cites a theorem of the sheet that is not needed: complete elementary proof in Section 4 |
| Corollary 3 (b), (c); Corollary 4 | **VALID** |
| Lemma 5 (identity and inequality in the tilted case) | **VALID**; the sentence after it ("only the heights enter") is false in general: issue F3 |
| Section 5, d = 2, 3 | **VALID**: h*_2 = c_2/2 = Eggleston's constant, h*_3 = c_3/2 = Delta_3 |
| Section 5, d = 4: h*_4 = c_4/2 | numerical only (as tagged); own value h_{2,4} = 0.34325 < 0.34482 |
| Section 5, asymptotics of h*_d | true, but the reason given is wrong: issue F1 |
| Conjecture, second half (m = max{1, floor((d-1)/2)}), also in the LaTeX text | **contradicted by numbers** for d = 11, 13, 15: issue F2 |
| Section 11 (LaTeX theorem) | statement **VALID** after the cosmetic change K1; the sentence after it needs F2 and F4 |

No issue is fatal; the four issues F1-F4 concern remarks, none of them is used in a proof.

## 2. The points of attack

1. **Reduction from K to T.** Correct, and no inequality of Brunn-Minkowski or Berwald type is used. On the part of K over a face G of the contact simplex P (dim G = m, N = d-m) the points are p+tau omega, p in G, omega a unit vector of C_G = N_G+E^perp, tau >= 0, with the volume element dp tau^{N-1} dtau domega. For fixed omega the function T_omega(p) = max{tau : p+tau omega in K} is concave because K is convex; this is the only place where convexity is used. As <omega,v> <= 1, the integral of <x,v>-M over tau <= T_omega is at most T^{N+1}/(N+1)-M T^N/N, and the integral over G is <= 0 for M = D h_{m,d} by the definition of h_{m,d}. Directions with <omega,v> < 0, N = 1 (two directions) and T_omega = 0 are covered. Vertices (m = 0) carry no volume: |p_j+tau omega| <= 1 and <p_j,omega> >= 0 give tau = 0. The sets relint G+C_G are disjoint and cover R^d (nearest-point map).
2. **T^2 <= sum w_i w_j.** |p+c|^2 <= 1 and <p,c> >= 0 (0 in P, normal cone) give |c|^2 <= 1-|p|^2 = sum_{i<j} w_i w_j |p_i-p_j|^2 <= D^2 q_m(w). Only |p_j| = 1 and |p_i-p_j| <= D are used, so faces that do not contain o are covered.
3. **Optimality.** K_eps is convex and compact, lies in the unit ball (|p|^2+D_m^2 q_m = 1), contains unit vectors with mean 0 (so o = 0, R = 1: r^2 >= mean |p_j-a|^2 = 1+|a|^2), and |x-x'|^2 <= 2-2<p,p'>-2<y,y'> <= 2+2/m with equality for two vertices. The centroid satisfies cos(eps) h <= <g,e>/diam <= h with the quotient h of T. All correct; also checked with polytopes (Section 5).
4. **d = 2.** m = 1 is the only case; h_{1,2} = c_2/2 = 0.213937 = (1/3) sin 2q with Eggleston's equation for q. Correct.
5. **Theorem 1, general form.** Caratheodory gives a subset with o in the relative interior of a simplex of dimension 1 <= n <= d-1 (v is orthogonal to its span). The versions with cos(phi) and with max over m <= n follow.

## 3. Issues, with complete replacement texts

**F1 (to be fixed; Section 5, last bullet).** "By Corollary 3 (b), (c), h*_d has the same asymptotics" is not a valid reason. Corollary 3 (c) gives only max_m (d-m)/(d-m+1) (m/(2(m+1)))^{1/2} = (1/sqrt 2)(1-(3/2+sqrt 2)/d)+O(d^{-2}), and 3/2+sqrt 2 = 2.914 < 4. The assertion is true because of Theorem 2. *Text:* "By Corollary 3 (b), h*_d >= (1/sqrt 2)(1-4/d)+O(d^{-2}); by Theorem 2, h*_d <= Delta_d, so the formula of the sheet gives h*_d = (1/sqrt 2)(1-4/d)+O(d^{-3/2})."

**F2 (to be fixed; Conjecture, second half, and the last line of the LaTeX text).** "h*_d = h_{m,d} with m = max{1, floor((d-1)/2)}" is contradicted by numbers for d = 11, 13, 15. Largest values found (floating point; T = minimum of q_m^{1/2} and at most 40 linear functions, so T is exactly admissible and every number is a lower bound for h_{m,d}; * = only the family "hull of P and a cap, cut by planes"):

| d | values | best m | floor((d-1)/2) |
|---|---|---|---|
| 5, 6 | m=2: .39247 (d=5), .42478 (d=6); m=3: .3700*, .41921 | 2 | 2 |
| 7, 8 | m=2: .44767 (d=7); m=3: .45048, .47318; m=4: .4379*, .46903 | 3 | 3 |
| 9 | m=3: .49043; m=4: .49063 | nearly equal | 4 |
| 10 | m=3: .50402; m=4: .50714; m=5: .50396 | 4 | 4 |
| 11 | m=4: **.52034**; m=5: .51973 | **4** | 5 |
| 12 | m=4: .53109; m=5: .53224 | 5 | 5 |
| 13 | m=5: **.54256**; m=6: .54184 | **5** | 6 |
| 15 | m=6: **.55983***; m=7: .55930* | **6** | 7 |

For d = 11, 13, 15 the bodies of Corollary 4 give the same order with the same distance (.0006-.0007). This is evidence, not a proof (no upper bound for the smaller value). *Text of the conjecture:* "Delta_d = h*_d for every d >= 2." *Remark after it:* "[numerical] The maximum over m is attained for m = 1 (d <= 4), 2 (d = 5, 6), 3 (d = 7, 8), 4 (d = 10, 11), 5 (d = 12, 13); for d = 9 the values for m = 3 and 4 are nearly equal." The rows m >= 3 of the table in Section 5 can be raised accordingly.

**F3 (to be fixed; Section 6 after Lemma 5, first paragraph of Section 6, ledger L5).** "So for a given number C only the heights s_j (and D) enter" is false for proper faces. Over G the integrand of the identity is C l(w)+tau(omega_v-(1-C) l(omegat))-M; l(omegat) = 0 only for the full simplex. Example: n = 2, heights (0.3, -0.3, 0), alpha = angle between pt_0 and pt_1. All alpha in (0, pi) occur, the heights are the same, but l = <a,.> with |a| = 0.3/(0.91^{1/2} sin(alpha/2)), and the values of l on the normal cone of the vertex pt_2 change with alpha. *Text:* "So for C = 1, and over the full simplex for every C, only the heights s_j and D enter. Over a proper face and for C different from 1 also the numbers l(omegat), omegat in the normal cone of G, enter; they depend on the shape of the contact simplex." Ledger L5: "identity and inequality for the tilted case".

**F4 (to be fixed; LaTeX, sentence after the theorem).** "numerically this is so" says more than Section 7 (regular contact simplices, tilts up to 0.4, bodies of special families, a few irregular triangles for d = 4). Until h_{2,4} < c_4/2 is proved and audited (Part 2), the sheet must also not say h*_4 = c_4/2 without the word "numerically". *Text:*

```latex
\noindent So $\Delta_d=h^*_d$ would follow if the distance could not be increased by tilting $g-o$ against the contact simplex. We do not know this for $d\ge4$; numerical experiments with regular contact simplices and tilts up to $0.4$ showed only decreases. Numerically the maximum $h^*_d$ is attained for $m=1$ if $d\le4$, $m=2$ if $d=5,6$, $m=3$ if $d=7,8$, $m=4$ if $d=10,11$, and $m=5$ if $d=12,13$.
```
**K1 (cosmetic; LaTeX theorem).** Exclude T = 0 and name K. *Text:*

```latex
\begin{theorem}\label{t:orth}
Let $d\ge2$. For $1\le m\le d-1$ let $h_{m,d}=\frac{d-m}{d-m+1}\sup_T\int T^{d-m+1}/\int T^{d-m}$, where $T\not\equiv0$ runs through the concave functions $T\ge0$ on the simplex $\{w\in\R^{m+1}:w_j\ge0,\ \sum w_j=1\}$ with $T^2\le\sum_{i<j}w_iw_j$, and let $h^*_d=\max_mh_{m,d}$. Let $K\subset\R^d$ be a convex body. If $v$ is a unit vector orthogonal to $p_j-o$ for contact points $p_j$ whose convex hull contains $o$, then $\ip{g-o}v\le h^*_d\diam K$, and the constant is optimal. In particular $\Delta_d\ge h^*_d$. We have $h_{1,d}=\frac12c_d$.
\end{theorem}
```

**K2 (cosmetic; Section 3).** After "upper semicontinuous version" add: "(T^2 <= q_m remains true, because q_m is continuous)".
**K3 (cosmetic; Lemma 5).** Begin with: "Let p_0,...,p_n be affinely independent with 0 in the relative interior of their hull (as in Section 2)." The function l exists, because the projection along v is injective on E.

## 4. Two additions (own proofs)

**Lemma S (answers point 4 of Section 10).** *The supremum in h_{m,d} is attained by a function T that is invariant under all permutations of w_0,...,w_m.* So certificates for h_{m,d} need only symmetric T, and then |g(K_eps)| -> D_m h_{m,d} exactly.
*Proof.* Let N = d-m, J(T) = int T^{N+1}/int T^N <= max T, A_T = {(w,tau) : 0 <= tau <= T(w)}. Along a maximising sequence max T stays away from 0; by Blaschke's theorem a subsequence of the A_T converges to some A_T with T in T_m, and the integrals converge. The set of maximisers is compact in the same sense; take one with the smallest int_{A_T} |w-b|^2 dw dtau, b the centre of Delta^m. Let T' belong to the Steiner symmetral of A_T in the direction e_i-e_j. On every line in this direction Delta^m and q_m are symmetric about {w_i = w_j} and q_m is concave, so T' is in T_m; the sets {T >= tau} keep their volumes, so J(T') = J(T); and the second moment becomes strictly smaller unless A_T is symmetric about {w_i = w_j}. So T is symmetric under all transpositions. []

**Elementary proof of h_{1,d} = c_d/2** (no theorem of the sheet, no computer). Put x = w_0-w_1, F = 2T: F is concave on [-1,1], 0 <= F <= (1-x^2)^{1/2}, and 2h_{1,d} = ((d-1)/d) sup int F^d/int F^{d-1}. For gamma > 0 let eta = (d+1)gamma/d and

  J(F) = int ( F^d/d - gamma F^{d-1}/(d-1) ) dx = int_{0 <= y <= F(x)} (y-gamma) y^{d-2} dx dy.

2h_{1,d} <= gamma holds if and only if J(F) <= 0 for all F. By Steiner symmetrisation in x let F be even. In x >= 0 take polar coordinates at (1,0), theta in (0,pi/2) the angle against the direction to the origin, r(theta) the exit distance from {x >= 0, 0 <= y <= F}. Then J(F) = 2 int sin^{d-2}(theta) Phi(r(theta)) dtheta, Phi(r) = r^d ( r sin(theta)/(d+1) - gamma/d ). Phi is 0 at r = 0, first decreases, then increases, and is positive exactly if r sin(theta) > eta. So Phi(r(theta)) <= max(0, Phi(R(theta))), R the exit distance from the quarter disc. If F(0) <= eta, then J(F) <= 0. If F(0) > eta, the triangle (0,0), (1,0), (0,F(0)) gives r = R for tan(theta) <= eta. The exit height R sin(theta) is tan(theta) for theta <= pi/4 and sin(2 theta) for theta >= pi/4; it is > eta exactly between theta_* = arctan(eta) and theta_1 > pi/4, sin(2 theta_1) = eta. Hence J(F) <= 2 int_0^{theta_1} sin^{d-2} Phi(R) dtheta = J(F_0), where F_0 is the upper boundary of conv([-1,1] x {0} u {x^2+y^2 <= 1, y >= eta}). Integration in y gives

  J(F_0)/2 = int_eta^1 (t-gamma) t^{d-2} (1-t^2)^{1/2} dt - eta^d/((d-1)d(d+1)),

which vanishes for gamma = c_d by equation (e:cd). So 2h_{1,d} = c_d, with equality for F_0. []
So the theorem of Section 11 has a complete proof without the computer-assisted Theorem (a) of the sheet.

## 5. Own tests (floating point, no proof; programs in `n121_DO_audit_code/`)

* `h_values.py`: c_d from equation (e:cd), Eggleston's number from his equation, h_{1,d} by linear programs over concave functions on a lattice of 400 intervals: .21394, .29854, .34482, .37406 for d = 2, 3, 4, 5, equal to c_d/2 in all digits. Lattice values h_{2,3} about .256 (bounds of Corollary 3: .2500, .2887), h_{2,4} about .3433.
* `bodies.py`: 902 polytopes in dimension 2, 3, 4 after hill climbing, random or regular contact simplices, v orthogonal to them. Largest <g,v>/diam K: d = 2: .2132 (h* = .2139); d = 3: .2899 (two contact points), .2853 (three) (h* = .2985); d = 4: .3098, .3040, .2661 (2, 3, 4 contact points) (h* = .3448). The stronger inequality of Step 3, int over K n A_G of (<x,v>-D h_{m,d}) <= 0 for every face G separately, was tested with 60000 points per body: no violation beyond the noise (+.0001, standard error about .001); no point fell to a vertex.
* `near_extremal.py`: K_eps built as a polytope from its definition, m = 1, 2, d = 3, 4, eps = .4 and .15: max |x| = 1.000000, diam = D_m in six digits; <g,e>/diam from the convex hull, eps = .15: .29701 (d = 3, m = 1; h = .29854), .34163 (d = 4, m = 1; h = .34482), .33674 (d = 4, m = 2, coarse polytope; h = .3433). Hill climbing from there (all vertices and the contact simplex move, 25000 to 156000 steps) never passes h*_d.
* `table_Tc.py`, `family2.py`, `min_family.py`, `large_d.py`: values of h_{m,d} for issue F2 (three families, 5 digits); the table of Section 5 is confirmed (d = 4, m = 2: .3423 for the bodies of Corollary 4, .34325 for the better family). `sym_lp.py`: linear programs over symmetric concave functions started at the better family gain at most .0001 for m = 2, d = 4, so h_{2,4} is about .3433, .0015 below c_4/2.
* `upper_rays.py`: a simple rigorous scheme for upper bounds (symmetric T, rays from the vertices, one parameter) gives only h_{2,4} <= .364. So a proof of h_{2,4} < c_4/2 needs more, as the announced certificates of Part 2.
* The formula for J(F_0) in Section 4 was compared with the integral over the rays for four pairs (d, gamma): ten digits agree.

## 6. Summary for the sheet

Theorem t:orth can be printed with the text of K1 and the sentence of F4. Its proof (Sections 2-4 of the text) is complete; with Section 4 above it is independent of the computer-assisted part of the sheet. It does not settle open item (1) for d = 4: h*_4 = c_4/2 is numerical in this text, and the tilted case is open for every d >= 4.
