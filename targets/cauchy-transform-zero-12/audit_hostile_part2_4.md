Curated by Paata Ivanisvili

# N054, isolated ends: hostile audit of Section 5 of `n054_ends2_audit_version/constructor_B_ends.md` (Lemmas 8, 9, 10, Propositions F4, F5, F6)

Started: 2026-12-30 20:34 PST. Hostile auditor 4. Not opened: blind reports, the report on Sections 0 to 4 and 6.

## 0. Verdicts

| statement | verdict |
|---|---|
| **Lemma 8** | **VALID WITH FIXES**: F1 (flows: trajectories with infinitely many folds near C; covering argument); F2 (supplement, needed only for the conclusion after F5) |
| **Lemma 9** | **VALID** |
| **Lemma 10** | **VALID** (the number 1+2e^{-10} derived again from Loewner's equation) |
| **Proposition F4** | **VALID WITH FIX F3** (wording: what the function H may depend on) |
| **Proposition F5 (a)**, the disc (5.1) | **VALID** (F4: one sentence on the use of E1); **not new: Goluzin 1943**, F5; confirmed by own numerics |
| **Proposition F5 (b)** | **VALID** |
| "no finite part of (G_N) is sufficient for all surfaces" (Section 0, and after F5) | **VALID WITH FIX F2** (F5 (b) alone is a statement about the disc with the coordinates z, z-r) |
| **Proposition F6** | **VALID**, also in the degenerate cases |

No fatal point. Two real additions are needed (F1, F2), both are written out in Section 2; F3 to F5 are one or two sentences each.

## 1. Table: step - what I checked - result

### 1.0 First computations (all recomputed by hand)

| place | what I checked | result |
|---|---|---|
| Lemma 9 | f = hF(z/h), f' = 1-b_1h^2t^2+O(h^3), f''/2 = b_1h^2t^3+3b_2h^3t^4+6b_3h^4t^5+O(h^5); product gives 6b_3+b_1^2 in the fourth order; det(t^2,t^3,t^4) not 0; errors O(h^3), O(h^2), O(h); uniform because abs(b_n) <= 1, abs(t_j) < 1; the class with b_0 = 0 is compact, so V_h is compact | correct |
| Lemma 10 (a) | F^2-2b_1 = z^2+2b_2/z+(2b_3+b_1^2)/z^2+...; area theorem: 2 abs(2b_3+b_1^2)^2 <= 2; with b_1 = 0: abs(6b_3) <= 3 | correct |
| Lemma 10 (b) | b_1 = -a_2/2, b_3 = -a_3/2+3a_2^2/8, so 6b_3+b_1^2 = -3(a_3-(5/6)a_2^2); 2mu/(1-mu) = 10 for mu = 5/6; the rotation multiplies by e^{2ia}; F odd and univalent | correct |
| F4, algebra | -iF(iz) has the coefficients -b_1, 0, b_3; midpoint (0,0,X) with X > 3 is excluded by (a) | correct |
| F5 (a), algebra | on abs(z) = 1: y = +-z abs(1-rz), 1/(z-r) = conj(z/(1-rz)); g = -(2/r)(E/((1-r^2)K)-1); 2kap = (4r^2-1)/(r(1-r^2))-(4/r)(E/((1-r^2)K)-1) = (3-4E/K)/(r(1-r^2)); for P: -1/(r(1-r^2)) | correct |
| F5 (b), numbers | P_n = z^-n+z^n is real on abs(z) = 1, Q_n imaginary; K_{1,0} = -(1/pi)log(1-rz); only <K_{1,0},K_{1,0}> = -L/pi contains the logarithm | correct |
| F5 (b), monodromy | K* -> K*-2iK around 0, K -> K-2iK* around 1; gam has winding number 0 about 1, so L -> L; gam unipotent, K not an eigenvector; dK/dl = (E-(1-l)K)/(2l(1-l)) | correct |

### 1.1 Lemma 8

| step | what I checked | result |
|---|---|---|
| X' simply connected | every folded gap adds a disc that meets the open square in a half-disc; a loop meets only finitely many; the four corners are identified with one another and with ends of C, so they belong to the ideal boundary | correct |
| X' is the disc, not the plane | if X' were C, there would be u_n = 1 on a fixed disc, 0 near C, with energy -> 0; in W^{1,2}(P) u_n -> 1, but u_n = 0 on C, a set of positive capacity (reflection in the side) | correct |
| y_j not on folded sides, no cone points | a random automorphism of D avoids a null set | correct |
| R | RG has the prescribed two leading terms: alp_j = m_j^2/G(y_j), then bet_j; not 0; every c_j^* occurs | correct |
| zeros | R/kap close to 1 near the circle, so zeros = poles = 2(m+1), an even number; so the number of zeros of odd order is even and finitely many cuts are enough | correct |
| **flows for a.e. x** | "almost no trajectory meets C, because W(C) has length 0" works for a trajectory with finitely many folds before it comes to C; at every fold Im W jumps, and a trajectory could tend to C in a finite time through infinitely many folds | **small gap**, F1 (covering argument) |
| (S) | compact pieces of typical orbits have flat neighbourhoods; then (S1) to (S3) hold with T, Sig = whole intervals | correct |
| (N_e) | removing small discs about C; the flux through the folds inside of these discs has to be counted, too; it is <= C times the total diameter | correct, said in F1 |
| variation of eps | cuts and folds: abs(R) is bounded there, abs(dP) finite; the sign near y_j can be changed on a small circle | correct |
| zeta an embedding, (5.0) | F^2 dzeta^2 = q from (0.1) of [2]; zeta is bounded, so no Moebius map is needed | correct |
| e^{i th}nu | [2], Theorem 5 (b), for nu; F -> e^{i th}F leaves all c_j^* unchanged; O = D | correct |
| last statement | natural coordinate q_j = y+c_j^*y^2+..., so the second coefficient is f_2-c_j^*f_1 | correct |
| **what is not controlled** | only the first correction c_j^* of the natural coordinates is prescribed, not the higher ones; F5 needs more for its conclusion "for all surfaces" | F2 |

### 1.2 Three atoms: Lemmas 9, 10, Proposition F4

Lemmas 9 and 10: see the table 1.0. *Own derivation of the number 1+2e^{-10}* (so the theorem of Fekete and Szego is not only quoted): Loewner's equation w_t = -w(1+uw)/(1-uw), abs(u) = 1, gives a_2 = -2 int e^{-t}u, a_3 = a_2^2-2 int e^{-2t}u^2, so a_3-mu a_2^2 = 4(1-mu)(int e^{-t}u)^2-2 int e^{-2t}u^2. With Re u = min(1,e^{t-t_0}), t_0 = mu/(1-mu), (and the sign of Im u chosen such that int e^{-t}Im u = 0, for instance by fast changes, in the limit) the real part is 1+4e^{-2t_0}[(1+t_0)-(t_0+1/2)] = 1+2e^{-2t_0}. For mu = 5/6: t_0 = 5, 1+2e^{-10}.

| step of F4 | what I checked | result |
|---|---|---|
| b_1 not 0 | X = 3(1+2e^{-10}) = 3.00027 > 3 | correct |
| limit | if V_h were convex for a sequence h -> 0, the linear images would be convex and so would be their Hausdorff limit RR | correct |
| **consequence** | "no criterion Re sum lam_j c_j^* <= H(lam) with a function H given by the surface": the numbers c_j^* belong to the flat surface; if H may depend on them, the sentence is empty or false (H = 0 or H = -1 for the given surface) | **wording, F3**: H may depend only on the Riemann surface with the ends and coordinates |
| existence | c^* in the convex hull of V_h, not in V_h: occurs by Lemma 8 | correct |

### 1.3 One atom: Proposition F5

| step | what I checked | result |
|---|---|---|
| E1 for the disc | E1 is a theorem on flat surfaces with the natural coordinate q = (z-r)+c^*(z-r)^2+...; D with the ends 0, r is such a surface by Lemma 8 (m = 1), its embeddings are the injective holomorphic maps ([2], Theorem 5(d)); in the coordinate z-r all c are shifted by c^*, so the disc, its real diameter, P and Q are the same | correct, to be said: F4 |
| double cover | branched at 0 and r, two boundary curves, each mapped one-to-one on abs(z) = 1; P, Q odd, so P(0) = Q(0) = 0 and P^-2, Q^-2 have a simple pole at 0 | correct |
| dP, dQ | dz/y = +-i dth/abs(1-rz); dP real, dQ imaginary along the circle, so Im P, Re Q constant on each boundary curve: these are the natural boundary conditions of (0.2) in [A] | correct |
| periods | for dP zero by th -> -th; for dQ by the choice of g; the three integrals 4K, 4(2E-(1-r^2)K)/(1-r^2)^2, 4E/(1-r^2)-4K checked (also by the series for small r) | correct |
| end points | P^-2 = const (z+1/z)+const gives -1/(r(1-r^2)); Q^-2 gives (3-4E/K)/(r(1-r^2)); left < right because E < K; for r -> 0 the disc is -1/r+{abs <= r}, as it must be for 1/z+b_1z | correct |
| which number of (F5) is transcendental | only -L/pi = <K_{1,0},K_{1,0}>; all others are rational in r, up to pi | correct |
| R(r) definable, elimination | R(r) = max of the real c with A; so a root of a nonzero P_i(r,L,.); one i for uncountably many r, analytic, so for all r | correct |
| r and l = r^2 | gam goes once around l = 0, so r -> -r; therefore one has to pass to C(l,L) first, as the text does | correct |
| infinitely many branches | gam = 1+N, N^2 = 0, NK not proportional to K; gam^n K = K+nNK pairwise not proportional; so the continuations of E/K = 2l(1-l)K'/K+(1-l) are pairwise different and are roots of one polynomial | correct |
| **conclusion "for all surfaces"** (Section 0; after F5) | F5 (b) is about D with the coordinates z and z-r. The numbers in (G_N) of a flat surface contain the jets of q_0 up to the order 2N; Lemma 8 prescribes only c_0^* | true, but it needs the supplement F2 |

*Numerical tests (my own code).* (1) Loewner chains with piecewise constant driving, every step an exact slit map, so that every value of c belongs to a univalent function (no elliptic functions, no E1): r = 0.3, 0.5, 0.8, 0.9, five directions, optimisation over 36 parameters: no value outside of the disc (5.1) (computed value minus bound is always negative, at most -1.6e-7); left end reached up to 2e-5; the other directions up to 0.2 % of the radius for r = 0.3 and 0.7 % for r = 0.5; for r = 0.8 and 0.9 the optimisation stays short of the right end (6 % and 21 % of the radius). 16000 random univalent functions: none outside, largest abs(c-centre)/R = 0.99992. [A first version with an ordinary integrator gave 4.41 > 3.47 at r = 0.8; this was the error of the integrator, not of (5.1).] (2) The right end directly: f = Q^-2 for r = 0.5, 0.8, 0.9: the period of dQ is < 1e-19, Re Q is constant on abs(z) = 0.9999 up to 1e-3 ... 2e-2, all winding numbers are 0 or of one sign with modulus 1 (univalent), and f''/(2f') at r is -1.2854379, 1.5322594, 5.5256498, equal to (5.1) in 8 digits.

### 1.4 Two atoms: Proposition F6

| step | what I checked | result |
|---|---|---|
| (a) | c_1 = 0 and c_2 = 0 for one embedding; E1 (a), (b) for the pairs (x_1,x_0), (x_2,x_0): abs(c_*) <= R. E1 allows further ends (the cover is branched at two ends only) | correct |
| (b) | c_1(Z) = -(p_1+p_1')-lam(p_1-p_1') = 0, abs(lam) <= 1 | correct |
| (c), circle | abs(c_*) = R > 0: exactly one embedding has c_1 = 0 (E1 (c)); so the condition at x_2 decides | correct |
| (c), R = 0 | p_1 = p_1' iff R = 0 iff P = Q iff all embeddings are equivalent (E1 (d)); then c_1 = -2p_1 for all of them: p_1 = p_1' = 0: Z = P^-2 decides; p_1 = p_1' not 0: no balanced embedding with x_0 at oo | correct; add "with x_0 at oo" |
| Remarks after F6 | marked as heuristic and numerical | fine |

## 2. Issues and exact texts (none is fatal)

**F1 (Lemma 8, *Flows*; small gap, repaired).** Replace "near C W = int R^{1/2}dz is a Lipschitz function on P; so W(C) has length 0, and almost no horizontal or vertical trajectory of q meets C or one of the countably many zeros and simple poles of q. So the flows exist for all times for a.e. x in the double cover M of the square roots of q" by: "let C' be the union of C and the corners of P; R is bounded near C', because zeta(z) tends to the circle if z tends to C', and on dP. For del > 0 cover C' by finitely many discs with a sum of radii < del, and let B be the part of P in them. A trajectory gets into B through one of the circles, or through a fold (from x to the opposite point x' in B, x not in B). So the flux of the horizontal and vertical trajectories into B is at most the integral of |R|^{1/2}|dz| over the parts of the circles in P and over dP n B, that is, <= C del. If a trajectory cannot be continued beyond a finite time and does not end in a zero or a simple pole of q, it has a limit point in C' [P with the identifications is compact; the zeros, poles and folds accumulate only at C'; near C' |q| <= C|dz|^2 and |dz|^2 <= C|q|, so the end of the trajectory has a finite length and converges]; so it gets into B, for every del. The set of the points for which this happens before the time l has a measure <= l C del+q-area(B), for every del; so it is a null set. The trajectories that end in one of the countably many zeros and simple poles form a null set, too. So the flows exist for all times for a.e. x in the double cover M of the square roots of q". In *(N_e)* add: "the variation of the indicator function of the rest is at most the flux into B and out of B just estimated, <= C del, and <= C|m_j| at the small circle about y_j."

**F2 (Supplement to Lemma 8; needed for the sentence "no finite part of the systems (G_N) is sufficient for all surfaces ..." in Section 0 and for the sentence after F5).** Add: "*Supplement. For every n >= 1 one can prescribe in addition arbitrary numbers g_{j,1} = c_j^*, g_{j,2}, ..., g_{j,n} such that F dzeta = m_j(zeta-y_j)^{-1}(1+sum_{k <= n}g_{j,k}(zeta-y_j)^k+O((zeta-y_j)^{n+1}))dzeta at y_j. So the natural coordinates q_j can have arbitrary Taylor polynomials (zeta-y_j)+... of the order n+1.* Proof: Let T be a rational function with poles only at the y_j (and oo) such that TG agrees with the square of the prescribed function up to O((zeta-y_j)^{n-1}) at y_j (principal parts and Hermite interpolation), BB(zeta) = prod_j(zeta-y_j)^{n+1}, and R = (T+kap A BB)/(1+A BB) = kap+(T-kap)/(1+A BB), kap not 0. At y_j R = T+O((zeta-y_j)^{n-1}), since 1/(1+A BB) = 1+O((zeta-y_j)^{n+1}). For large |A| R is close to kap near |zeta| = 1. The new poles of R are the zeros of 1+A BB; for all large A outside of a null set they are simple and not on the folded sides, so they are no cone points of X' and |R| is still bounded on dP. So q = R dz^2 has the double poles y_j, finitely many further simple poles (cone points with the angle pi, which are allowed), and the number of its zeros and poles in D of odd order (without the folds) is even, because R^{1/2} is single valued near the circle; the cuts for eps join these points in pairs. The rest of the proof is the same."
Add after the proof of F5: "*Consequence for surfaces.* Let N be given. By the Supplement with n = 2N+2 there is for all r in (0,1) and all c in C a surface of a measure with X = D, the ends 0 and r, q_0 = zeta+O(zeta^{2N+3}) and q_1 = (zeta-r)+c(zeta-r)^2+O((zeta-r)^3). For n <= N P_n, Q_n, S_n, K_n are the same as for q_0 = zeta, and [g]_{1,2} = g''(r)/2-c g'(r); so all numbers of (G_N) for this surface are polynomials in c, conj(c) and the numbers d_N(r). It has a balanced embedding with x_0 at oo if and only if c is in V(r). So an algebraic condition on the numbers of (G_N) that is necessary and sufficient for all surfaces, for instance the solvability of (G_N) itself, would give a system A as in (b)."

**F3 (F4, last sentence of the statement; wording).** Replace "with a function H that is given by the surface" by "with a function H that depends only on the Riemann surface X, its ends and the local coordinates in which the c_j are taken, and not on the numbers c_j^* (which belong to the flat structure)".

**F4 (F5 (a), first line of the proof; one sentence).** Insert before "By Theorem E1 of [A]": "By Lemma 8 (m = 1) D with the ends 0 and r is the surface of a measure with F^2 meromorphic in D; its embeddings are the injective holomorphic maps of D ([2], Theorem 5(d)), and OO in [A] is the space of the odd W^{1,2} functions on the double cover. The natural coordinate is q = (z-r)+c^*(z-r)^2+...; in the coordinate z-r all numbers c are larger by c^*, so the disc is only shifted, and its real diameter still belongs to P and Q."

**F5 (credit for F5 (a); to be added).** The disc (5.1) is Goluzin's theorem of 1943 for the class Sigma. With F(zeta) = f(1/zeta), zeta = 1/r, one has zeta F''/F' = -2-2rc, and (5.1) becomes, for zeta = 1/r,
 |zeta F''/F' + (4zeta^2-2)/(zeta^2-1) - (4zeta^2/(zeta^2-1))E(1/zeta)/K(1/zeta)| <= (4zeta^2/(zeta^2-1))(1-E(1/zeta)/K(1/zeta)),
the inequality in G. M. Goluzin, On the theory of univalent functions, Mat. Sb. 12 (54) (1943), 48-55 (also in his book, Ch. IV, Sect. 3); I compared the formula as it is quoted in H. Hedenmalm, N. Abuzyarova, Branch point area methods in conformal mapping, J. Anal. Math. 99 (2006), 177-198, where it is proved again with an area estimate on the double cover branched at oo and zeta. Text to add at the end of the proof of (a) and in Section 8: "The disc (5.1) is due to Goluzin (1943); a proof on the double cover is in Hedenmalm and Abuzyarova (2006), see also S. Shimorin, Branching points area theorems for univalent functions, St. Petersburg Math. J. (2007). New here is only the use of it in (b)." These two papers should also be named at Theorem E1 of [A], whose method (area on the cover branched at the two ends) is close to theirs.

**Cosmetic.** (a) F6 (c): "there is no balanced embedding with x_0 at oo". (b) Lemma 8: "after a Moebius map" is not needed, zeta is bounded. (c) Lemma 10 (b): only the existence of a k in S with the value 1+2e^{-10} is used, not the upper bound of Fekete and Szego.

## 3. The points that decide the validity (own derivation)

1. *Every vector c^* occurs (Lemma 8).* The conformal type and the numbers c_j^* are independent of each other, because q = R dz^2 can be changed by a meromorphic factor R that is almost constant near the ideal boundary. What has to be shown is that the boundary C stays invisible for the flows: the flux into a neighbourhood of C is at most a constant times the sum of the diameters of a cover, and H^1(C) = 0. This is F1. The same estimate gives (N_e).
2. *V is not convex (F4).* Let m(b_1) be the maximum of Re(6b_3+b_1^2) on the slice b_2 = 0 with b_1 fixed. m is even (F -> -iF(iz)), m(0) = 3, and m(b_1) >= 3(1+2e^{-10}) = 3.00027 for one b_1 not 0; so m is not concave and RR is not convex. (3.00027 is the largest value for odd F; whether it is the largest one for all F with b_2 = 0 is not needed and not claimed.) The effect has the size 2e^{-10}, about 1e-4; therefore h must be small, and a numerical test for moderate h would hardly see it.
3. *No finite algebraic criterion (F5 (b)).* All data of a finite system lie in the field generated by r, pi and L = log(1-r^2). The end point of V(r) contains E/K. The loop gam does not change L, but changes K by multiples of a second solution; so E/K has infinitely many branches over that field. Only this is used, not the exact form of (5.1).

## 4. Attempts to refute

* r -> 0: (5.1) tends to -1/r+{|s| <= r}, the exact set for 1/z+b_1 z; r = 0.3 to 0.9: numerics in 1.3; no univalent function outside of the disc.
* A formula A with quantifiers, or with the real constant pi: covered by elimination of quantifiers with parameters.
* A formula that is correct for all but finitely many r, or on an interval only: also excluded by the same proof (one needs only an interval).
* F6 with p_1+p_1' = 0, p_1 > p_1': lam = 0, Z = ((P+Q)/2)^{-2}, one of many embeddings with c_1 = 0; (b) is only sufficient there, as stated.
* Lemma 8 with a y_j on a fold or at a cone point: excluded by the choice of the automorphism; with the poles of F2 on a fold: excluded by the choice of A.

## 5. Question of the source, credit, not checked

*Question.* Section 5 shows limits of possible criteria for isolated ends; it does not change the status of the question. Together with Theorems F1, F2 (other auditor) it says: for isolated ends there is a criterion by countably many finite systems, and already for one atom and oo no finite part of it is enough.
*Credit.* F5 above; Fekete and Szego (1933) is quoted correctly in the text. For F4 and F5 (b) I searched only briefly and found nothing.
*Not checked.* Sections 1 to 4 and 6, the proof of Theorem E1 (used as allowed), [1], [2] beyond the statements used here, the programs in code_B. My texts F1 to F5 have not been read by anybody else; F1 and F2 need a second reader.
