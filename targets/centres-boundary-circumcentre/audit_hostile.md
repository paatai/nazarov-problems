Curated by Paata Ivanisvili

# N121, centroid b of the boundary and circumcentre o for d >= 3: hostile audit

Audited text: `EX/n121_BO_audit_version.md`, md5 b837fbd374aa1eab6beca6daab2be2e1.
Started 03:42 PT, December 30, 2026. I did not open the blind reconstruction of this target.

STATUS: complete, 03:51 PT, December 30, 2026.

## 0. Verdicts

| statement | verdict |
|---|---|
| Theorem 1 (B_d > c_{d-1}; B_d attained by a body with interior points), Lemma 1.1 | VALID |
| Lemma 2.1 | VALID WITH FIXES (F1: the approximation for non-smooth K, two lines) |
| Theorem 2 (upper bound for every d >= 3, d(1-B_d) -> 1) | VALID; for d = 3 it is weaker than the known 5/6 |
| Theorem 3 (a), (b), (c) (diameter) | VALID |
| Theorem 4 (a), (b), (c) (extremal bodies) | VALID |
| Section 5 | claims nothing; for d = 3 my own optimisation gives 0.5268, in agreement with 0.52747 |

No fatal issue; no counterexample was found. The exact constants stay open.

## 1. Theorem 1

| step | what I checked | result |
|---|---|---|
| K_eps | F = {0 <= r <= phi(x)} with phi concave, so {\|z\| <= phi(x)} intersected with a cone is convex; in the unit ball, contains (+-1,0): o = 0, R = 1, diam = 2 | ok |
| surface elements | lateral part: metric dx^2+dr^2+r^2 sin^2(eps)dw^2; upper part: ds times the element of the sphere of radius r; also for d = 3 (S^0 = two points) | ok |
| int_F (r-l)r^{d-3} = 0 | n = d-1, l = nh/(n+1): int_0^h (r-l)r^{n-2} = h^n(1/n - n/(n^2-1)) = -h^n/((n-1)n(n+1)); int_0^h (r-l)r^{n-1} = 0; with (1.1) the sum is 0 | ok |
| orders in eps | first term O(eps^{d-3} eps^2), second (eps^{d-2}/(d-2))(A+O(eps^2)); A > 0 because int_0^h (r-l)r^{d-2}dr = 0 and r >= h > l on the arc | ok, so <b,e> > c_{d-1} |
| compactness | o, R continuous; o(L) in L, so aff L is a linear space; L is not a point (R = 1) | ok |
| 1.1(i) | <(rho' nu'/\|nu'\|, z'-z), nu> <= 0 gives rho'\|nu'\| <= 2 tau\|nu''\|; Jacobian of the projection of nu^perp to R^m: det(I - nu' nu'^T)^{1/2} = \|nu''\| | ok |
| 1.1(ii) | Brunn-Minkowski for the surface area in R^k (k = 2: perimeter, linear); lower bound on a ball because L_i contains B(0,2 rho) and is bounded | ok |
| 1.1(iii) | the scaled copy lies in E_i; \|A\| <= (tau/k)\|bd A\| for A in a ball of radius tau; H^{d-1} >= int p_i since the Jacobian is <= 1; m = 1: bd U_delta is two points | ok, no mass at the boundary of L |
| double cover | k = 1: p_i = 2, so the limit is the uniform measure on L, i.e. the centroid of a body in R^{d-1}; k >= 2: density f^{k-1} | ok |
| M_j | convex in R^m x R^{k-1} = R^{d-1}, volume over xi proportional to f^{k-1}; closed because f is upper semicontinuous | ok; c_{d-1} applies as d-1 >= 2 |

**Theorem 1 and Lemma 1.1: VALID.**

## 2. Lemma 2.1 and Theorem 2

| step | what I checked | result |
|---|---|---|
| (2.1), smooth K | div_T(phi(x-p)) = (d-1)phi+<grad phi,x-p>-<grad phi,nu><x-p,nu>; int div_T X = int H<X,nu>, H >= 0 for the outer normal (sphere: d-1 = d-1) | ok, sign correct |
| (2.1), general K | the approximating smooth bodies have to contain p, and phi may be negative outside K; the text does not say how this is arranged | true, fix F1 |
| (2.1), Lipschitz phi | mollification: at every point where phi is differentiable the gradients of the mollified functions converge to grad phi; dominated convergence on bd K | ok; the applications use smooth functions and limits only |
| (2.2) | d\|K\| = int <x,nu> = int <x-b,nu> since int nu = 0; E\|x-b\|^2 = E\|x\|^2-\|b\|^2 | ok, <x,nu> >= 0 because 0 is in K |
| Theorem 2 | phi = 1-<x,v> >= 0 on K; <b-p_j,v> <= (d-1)(1-beta)+E[<v,nu><x-p_j,nu>]; mean over j with sum lambda_j p_j = 0: d beta <= d-1+E<x,nu> | ok |
| quadratic | disc/4 = d^2(d-1)^2-(d^2+1)((d-1)^2-1) = 2d | ok; for beta < (d-1)/d the bound is trivial |
| d = 3 | (6+sqrt 6)/10 = 0.8449: correct, but weaker than 5/6 of the sheet; d = 4: 0.8723 < 0.875 | ok, as stated in the Remark |
| lower bound, asymptotics | from (1.1): eta = 1-h satisfies eta^{3/2} = (3/(2 sqrt 2))n^{-2}(1+o(1)), so c_{d-1} = 1-1/d-(9/8)^{1/3}d^{-4/3}(1+o(1)) | ok, the Remark is right |

**Theorem 2: VALID for every d >= 3. Lemma 2.1: VALID WITH FIXES** (F1, two lines).

## 3. Theorem 3

| step | what I checked | result |
|---|---|---|
| (c) | degenerate limits: Lemma 1.1 gives Delta'_{d-1} diam L; Delta'_2 = c_2/2 (Eggleston), Delta'_3 = c_3/2 (sheet, Theorem (e)); K_eps has the diameter 2 | ok |
| (a), lower bound | sheet: Delta'_{n} > (n-1)/(sqrt2 (n+3)) for n >= 3, n = d-1 | ok |
| Step 1 | \|b\|^2 = 1+delta-2tau; delta >= 1/d (Jung); if tau <= 4(1+delta)/d then delta <= 16/d for d >= 16 | ok |
| Step 2(i) | sigma(u > t) <= T_1(t) since K_t is in K; \|grad u\| = \|x\| <= 1; m <= E u+\|K\|/\|bd K\| <= C/d; one change of sign gives int 2tT_1 <= 2m^2 | ok |
| Step 2(ii) | F <= 2 sigma(l >= t) by projection; theta >= 1/10: E l^- >= r/2 against E l^+ <= theta r/log(1/(2theta)) < r/10; then comparison with the exponential | ok; F is continuous inside the range of l |
| Step 3 | mu beta_i = sum lambda_j beta_j(<p_j,p_i>+delta), brackets >= 0 with the mean delta | ok, N <= delta Id for every admissible choice of the p_j |
| (3.2) | a/(2delta)+delta/2 >= sqrt a; e^2 <= (1-Lambda)a* | ok |
| (3.3) | each inequality checked; max of (1+4t-t^2)/(1+t^2) is sqrt5 | ok |
| (3.4) | all terms expanded again; (d+1)A = 2 leaves (d+1)a+2e; the dropped term has the right sign (H' <= 0) | ok |
| Step 5 | R_1, R_2, R_3 and the new term: 2E[hW<x,nu>] <= 4A E<x,nu>+8E\|e\|; second part <= C sqrt(delta)(E u+dE[u\|e\|]); third part = R_3 | ok, all O(d^{-3/2})+C(E e^2)^{1/2} |
| Step 6 | AM-GM absorbs C(E e^2)^{1/2} into E a*/(2delta) | ok |
| (b) | every o(d^{-2}) checked, also E W_delta^2 <= C d^{-4} and the cubic term C d^{-5/2}; theta^2+theta ups <= theta^2 ups+o(1) and theta+ups <= 4+o(1), theta >= 1 force theta, ups -> 2 | ok |

**Theorem 3 (a), (b), (c): VALID.** The order of the choices is d -> K -> delta, tau -> J, A -> smoothing; C is absolute.

## 4. Theorem 4

| step | what I checked | result |
|---|---|---|
| (4.1) | J(L) = \|bd L\|(<b(L),v>-lambda) <= 0 for every admissible L, J(K) = 0; K exists by Theorem 1 | ok |
| admissible variation | F_n = {q}, so <p,n> < h_K(n) for every p != q in K; a finite P in Z without q with 0 in conv P stays in K_t for small t; such P exists if q is not a contact point or is superfluous | ok, this is where finiteness of P is used |
| (4.2) | divergence theorem for (y-lambda)n on Q_t; the cut face has the outer normal -n; J(K)-J(K_t) = int_{Gamma} w-int_{beta} w | ok, sign checked |
| n_v > 0 | w < 0 on Q_t, and int_{Gamma_t}(1-<n,nu>) > 0 because F_n is one point | ok, strict |
| relative interior of N_q exposes q | n = (1-s)n_1+s n_0 with n_0 exposing q: F_n lies in F_{n_0} | ok |
| smoothness | \|<x-q,m>\| <= t/kappa on Q_t; \|Q_t\| <= (2t/kappa)a_t; a_t >= t l_t/(d-1) (cone over beta_t with apex q); \|Gamma\| >= (\|beta\|^2+4a^2)^{1/2}; (B^2+4a^2)^{1/2}-B >= c a for B <= Ca | ok; no smoothness is assumed anywhere, and dim N_q >= 2 is excluded in every form (ridges and vertices) |
| (a) | K smooth at p by (b), so grad u -> 0 on Omega_t; <grad u,z> >= u >= \|z\|^2/2; int <grad u,z> = (d-1) int (t-u); so y_p >= (d-1)(lambda-y_p)/4 | ok; equality of the constants: (d-1)/(d+3) |
| Z_- | not superfluous means contained in every finite P with 0 in conv P; Caratheodory gives such a P with <= d+1 points; one point of it has y <= 0 | ok |
| (c) | Straszewicz in F_n; F_{n+eps m} -> q'; directions with a one-point face are dense and faces are upper semicontinuous; q_i is not a contact point or is superfluous for large i | ok; contradiction with (b), because n_i is a normal at q_i with negative v-component |
| last sentence of (c) | h_K(n) is attained at an extreme point of F_n, which is in P or at a height >= lambda | ok |

**Theorem 4 (a), (b), (c): VALID.**

## 5. Numerical tests (own programs, folder `n121_BO_audit_code/`)

1. `revolution.py`: bodies of revolution about the line through o and b. For d = 3 the maximum is about 0.3335 (convex hull of a great circle and a spherical cap above the height 0.30; the half ball gives 1/3), for d = 4 about 0.2984; a contact circle below the height 0 gives less. So bodies of revolution are far below c_{d-1}. (The free profile optimisation with 160 nodes gives 0.3321; an inscribed polygon is a little too small, so I quote the exact one-parameter family. That no other profile is better is numerical.)
2. `polytopes.py`, `polytopes_run.py`, d = 3: gradient ascent over convex hulls of prescribed contact points and up to 800 free points, no symmetry assumed. Antipodal pair at the height 0: 0.52677 (400 points). This agrees with 0.52747 for the class of Section 5 of the text, and it confirms B_3 > c_2 = 0.42787.
   Structure against Theorem 4(c): the facets with n_v < -0.05 carry 58 per cent of the area, and none of them has a vertex below the level of b other than the two contact points. All free vertices lie on the sphere, the lowest one at the height 0.610 (text: 0.607).
   Other contact sets are worse: antipodal pair tilted by 0.1: 0.5250; pair at -0.05 and the top: 0.5032; triangle 0, pi-0.1, pi+0.1: 0.5045; regular triangle 0.4201; square 0.3815; 40 random triples and quadruples: at most 0.5075.
3. `test_lemmas.py`: (2.1) for 4000 random polytopes, quadratic phi >= 0 and p in K: always true (smallest relative gap 0.03); (2.2) and 3 beta <= 2+E<x,nu>: always true, never close to equality. Thin plates: b tends to the centroid of the plate (double cover); thin needles (k = 2): b tends to int x f/int f, as Lemma 1.1 says.

No test contradicts a statement. All values are floating point results, not rigorous.

## 6. Issues and complete fixes

No issue is fatal. F = to be fixed, C = cosmetic.

**F1 (Lemma 2.1, general K).** The text only says "approximate K by smooth convex bodies". Two things have to be arranged: p has to lie in the approximating bodies, and phi >= 0 is known only near K (u = (1-|x|^2)/2 in Section 3 is negative outside the ball). *Text:*
> Let phi be of class C^2 in a neighbourhood of K and phi >= 0 on K. Choose smooth convex bodies K_i that contain K and converge to K, and e_i -> 0 with phi+e_i >= 0 on K_i. Then p is in K_i, and (2.1) holds for K_i and phi+e_i. All integrands are continuous functions of (x,nu), and the support measures of K_i, that is, the images of the surface measures under x -> (x,nu(x)), converge weakly to the one of K (Schneider, Convex Bodies, Section 4.2). So (2.1) holds for K and phi. If phi is only Lipschitz and differentiable almost everywhere on bd K, use mollifications phi_r: they are uniformly Lipschitz, and grad phi_r(x) -> grad phi(x) at every point where phi is differentiable.

**Cosmetic.**
- C1 (Section 3, Step 4): if A is replaced by a nearby value A' for which {s = 2A'} has no surface measure, then (d+1)A' = 2 is only approximately true. Add: "the bounds of Step 5 are uniform for A' near A, and we let A' -> A in (3.6)".
- C2 (Lemma 1.1): "let a = 0 in this proof" conflicts with o(L) = 0; add "after a translation, which is undone at the end".
- C3 (Theorem 2): say that for d = 3 the bound is weaker than 5/6 already in the theorem, not only in the Remark.
- C4 (Theorem 4(b)): say that the finite set P exists because 0 is in conv Z (Caratheodory) and q is not a contact point, or by the definition of superfluous.

## 7. The decisive points, own derivations

**7.1 Degenerate limits lose (Theorem 1).** A body that shrinks to a set L of dimension m < d has, in the limit, the boundary measure p(xi)d xi with p = |bd A(xi)|, the surface area of the section in R^k, k = d-m. This is (concave)^{k-1}, the volume profile of a body in R^m x R^{k-1} = R^{d-1}. So the limit value is a value of the pair g, o in dimension d-1, hence <= c_{d-1}. The boundary counts one dimension less than the volume; for k = 1 this is the double cover. The wedges K_eps show that c_{d-1} is exceeded: their leading term of order eps^{d-3} is the critical integral (1.1), which is 0, and the next one, of order eps^{d-2}, comes from the outer boundary only and is positive. So existence and strictness fit together, and nothing is assumed about the maximising sequence.

**7.2 Theorem 2.** The identity int div_T((1-<x,v>)(x-p)) = int H(1-<x,v>)<x-p,nu> >= 0 loses only the term with H and E[<v,nu><x,nu>] <= E<x,nu>. The second one is small because d|K|/|bd K| <= E|x-b| <= (1-beta^2)^{1/2}, i.e. of order d^{-1/2} when beta is close to 1. This gives the correct first order 1/d, equal to the one of the lower bound c_{d-1}.

**7.3 The variation in Theorem 4.** Cutting off a cap is admissible exactly if a representation of o by finitely many other contact points survives; this is why "superfluous" is defined with finite sets. The cut changes J by int w(1-<n,nu>)+n_v|Q_t|. The first term is negative below the level of b, so the cut improves K unless n_v > 0 and 1-<n,nu> is of the order of |Q_t|; at a non-smooth point int(1-<n,nu>) >= c a_t is larger than |Q_t| <= C t a_t.

**7.4 A sharper condition on the spherical part (own addition).** Let U be a relatively open part of the sphere contained in bd K, for the extremal K. Fix a finite P in Z with 0 in conv P. Move U inwards with a normal speed f >= 0 that is smooth and supported in a small compact subset of U without points of P. For small times the body stays convex (the sphere is strictly convex), stays in the unit ball and still contains P, so it is admissible. The first variation is -int((d-1)(y-lambda)+y)f dS <= 0; so (d-1)(y-lambda)+y >= 0 on U without P, and by continuity **y >= (d-1)lambda/d on U**. This is stronger than (d-1)lambda/(d+3) of Theorem 4(a), which holds at single points. Numerically, d = 3: 0.351 against the observed 0.61.

## 8. What is new for the table on the sheet, what stays open; novelty and credit

**Row c(bd K), o of the table (d >= 3).** No "open" entry becomes a number. New information:
- *Circumradius R.* So far c_{d-1} <= B_d <= 1-1/(2d). Now c_{d-1} < B_d <= min(1-1/(2d), (d^2-d+sqrt(2d))/(d^2+1)); the second bound is the better one for d >= 4. B_d = 1-(1+o(1))/d. B_d is attained, by a body with interior points; this is different from the pair c(K), o, where c_d is not attained for d >= 3. The structure of the extremal bodies: Theorem 4. In item (2) of "What remains open" the words "at least c_{d-1}" become "greater than c_{d-1}".
- *Diameter.* Delta_d = (1/sqrt 2)(1-4/d)+O(d^{-3/2}), the same expansion as for c(K), o. For d = 3, 4 the supremum is attained and is larger than c_{d-1}/2. By Jung's theorem Delta_d <= sqrt(d/(2d+2)) B_d for all d.
- *Mean width.* Nothing new.

**What stays open.** The exact value of B_d for every d >= 3 (numerically B_3 = 0.527..., but proved is only 0.4278 < B_3 <= 5/6, a wide gap); whether the contact set of an extremal body is an antipodal pair; whether extreme points in the open ball can occur; Delta_d for every fixed d, and for d >= 5 also whether it is attained and larger than the value of thin cylinders; the mean width for all d >= 3.

**Novelty and credit (short search, December 30, 2026).** No earlier result on the pair boundary centroid, circumcentre for d >= 3 was found; the known sharp results concern the pair c(K), c(bd K) (Nazarov, Ryabogin, Yaskin for d = 2; Myroshnychenko, Ryabogin, Tatarko, Yaskin, arXiv:2611.11635, for all d) and c(K), o in the plane (Eggleston, Dutkevich, Scott). The proof of Theorem 3 is, as the text says, the one of the project for c(K) with one more error term. Schneider's book should be cited for the weak convergence of the support measures and for Straszewicz's theorem.

**Not checked.** The quoted facts of the sheet (c_n sharp, Delta'_3 = c_3/2, the lower bound for Delta'_n), the constructor's programs, the table and the formula of Section 5 beyond d = 3.
