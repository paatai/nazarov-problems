Curated by Paata Ivanisvili

# N054, Theorem B1 (every connected planar flat surface with a half-turn has an embedding in the sphere): hostile audit

Target: `n054_B1_audit_version/constructor_B1.md`, md5 bf22a0248d32602b04af8d4d9ed71967, and `MAIN_READY_B1.txt`, md5 6deda5851ee3013733d24e9b84be6b8d. Definitions: Definitions 1, 3, 4 in `targets/cauchy-transform-zero-8/parts_A/p00.md` (version of 11:34 PT).
Auditor: hostile auditor, own machine. Started Wed Dec 30, 2026, 11:48 AM PST. The blind reader's files and the other parts of target -8 were not opened.

**STATE: complete (12:18 PM PST).** Part 2 (version 2 of the text) begins after Section 6. With Part 2 three notes on the quantifiers of (P) were added in Part 1 (table in Section 0, Issue 4, 4.2); nothing else in Part 1 was changed (its md5 before: 991aaaac993ea0cc1d7b6f50d1237d5c).

**Result.** The proof is correct except for one step. In 1.1 the area formula (1.1) counts all crossings, but the proof covers only the "regular" ones. From (S1), (S2), (P) alone (1.1) does not follow, and *without (S3) Theorem B1 is false* (counterexample in 4.1). With (S3), which is a part of the hypothesis (S), the step is true; a complete proof is given below (Lemma 0). So the theorem as stated holds after this repair; the sentence "(S3) is not used" is wrong. No other mathematical error was found. No issue is fatal.

## 0. Verdicts

| statement | verdict |
|---|---|
| **Theorem B1** as stated, with the full condition (S) = (S1), (S2), (S3), with (P) and connected | **VALID WITH FIXES** (Issue 1 is essential; Issues 2-4 are corrections of the wording that matter) |
| "(S3) is not used" (Section 0); "Of (S) only (S1) and (S2) are used" (MAIN_READY) | **WRONG** (4.1) |
| 1.1: (1.1), (1.2) | **GAP** in the text; true, proved with Lemma 0 (Issue 1) |
| 1.2, 1.3 | VALID (only regular times are used) |
| 1.4 | VALID after Issue 1, with the addition (5c) |
| 2.1, 2.3 | VALID |
| 2.2 | VALID WITH FIXES (wording, (5d)) |
| 2.4 with (2.1) | VALID after Issue 1; signs and density recomputed |
| 3.1, 3.2, Lemma 1, Lemma 2 | VALID (3.2 for m_0 after Issue 1) |
| 4.1, 4.2, 4.3, (4.4) | VALID after Issue 1 |
| 5.1, 5.2 | VALID after Issue 1 (the bound 16 l sig_n) |
| 5.3, 5.4 | VALID (5.4 with the addition (5e)) |
| Definitions: is the class empty, is the statement trivially false? | NO, if the quantifiers in (P) are read as "for every l, for a.e. x" (Issue 4). Read literally ("for a.e. x, all l") no surface satisfies (P) [corrected in Part 2, K1: "for almost every l"] |
| Section 6, item 1 ("holds under these weaker conditions") | VALID if (1.1) with all crossings is assumed; WRONG if only (S1), (S2) are |
| Section 6, items 2-4 | VALID as remarks ((5f) cosmetic) |
| Section 6, item 5 (surfaces of combs) | NOT AUDITED: (S) and (P) for combs are not in this text |

**The author's attack list and the additional questions:** (1) crossing numbers, third point: correct, P1. (2) Signs, density W: correct, P2. (3) Traces on one orbit: correct, P3. (4) Invariance of B_1: correct, P4. (5) Components, jumps of V: harmless, P5, P6. (6) Second test: correct, P6. (7) Random points: correct, P7. (8) Z not constant: correct, P8. Measurable choices: P9. Weak limits in (E2), (E3): correct, P8. Infinite area: no problem, 4.3. Periodic orbits: must be excluded in (P), (5b). Examples: 4.2.

## 1. Table: step - what I checked - result

"Typical" and "nonsingular" (preimages of null sets are null sets) as in the text.

| step | what I checked | result |
|---|---|---|
| 1.1, regular part | S_j = intersection of Sig_k, k >= j; the map (s,t) -> psi_t phi_s y is injective and measure preserving on (S_j n I) x intervals of length 2^{1-j}; so for a.e. y (1.1) holds if only s in S(y) = union S_j is counted; consequence (i) (nonsingularity) | ok |
| 1.1, all crossings | the remaining times N(y) form a null set, but their psi-saturation psi_{(t_1,t_2)}phi_{N(y)}y can have positive measure | **gap, fix 1** |
| 1.2 | density points twice; only the regular part is needed | ok |
| 1.3 | for s in Sig n I at least 99 per cent of t in T are good; four conditions; the images a, b, c, d run through a set of positive product measure by (S2) | ok |
| 1.4 | f(p) from both lines for a.e. (y,s,t); passage to all crossings of a.e. pair needs (1.1) with all crossings; crossings z -> iota z because f o iota = f | ok after fix 1 |
| 2.1 | graphs of (x) and (x') have no common corner; at a common point one closed path goes straight along H, the other straight along V: transversal; intersection number 0 on the sphere, also for different components | ok |
| 2.2 | C(y) of positive measure; transitivity by Fubini's theorem for a.e. triple, see (5d); so classes are equal or disjoint; invariance under iota, phi, psi with 1.2; countably many classes | ok |
| 2.3 | n_x independent of the polygon: the two auxiliary tuples need not be jointly typical, each is typical relative to (x,y_0,z); z = psi_t phi_a y is typical for a.e. (a,t) because the map is nonsingular; difference = crossings with the piece of H_y | ok |
| 2.4 | absolute convergence by (1.2); W bounded and integrable; signs, see (P2); g_i odd, m_phi odd under iota; extension to L^2 by the bound C|k|_{L^2} | ok after fix 1 |
| 3.1 | a closed path that uses each of its edges once contains a simple cycle; Lam(x) crossed once gives n_x(y_0,phi_s y)-n_x(y_0,y) = +-1; choice of k, sig_0, Om | ok |
| 3.2 | trace: for a.e. s the whole orbit of phi_s x_i is good; m_0: no crossing on the piece of h_i, mean number of crossings on the vertical piece <= C|t| | ok |
| Lemma 1 | |w_j|^2 <= |t| int |(w_j)_psi|^2 on B_0, measure preserving parametrization; largest set of convergence in measure exists (countable unions), is invariant because w_j o phi_s - w_j -> 0 in L^2; traces converge | ok |
| Lemma 2 | parallelogram law, c > 0, constants are in WW, truncation | ok |
| 4.1 | m of 2.4 with y_0 = x_1 has traces 0 and int eta n_x(x_1,x_2); (3.1) against (2.1) for all eta | ok after fix 1 |
| 4.2 | gam-gam' is a closed polygon in G(y_j,y,z,z'), not meeting h; V_phi = -U_psi, V_psi = U_phi; V may jump across h, the components may have different constants | ok after fix 1 |
| 4.3, first test | U -> 0 or L at crossings of a.e. psi-orbit with h (needs Lemma 0: psi-orbits through a null set of h have flux 0); lam = dU x lam_1 | ok after fix 1 |
| 4.3, second test | K(U)-m_0 -> 0 at h_1, h_2 from both sides, g(V) bounded: product absolutely continuous; int_{Lam}g(V)dV = -k int g; total mass 2 pi L | ok |
| (4.4) | conformal factor, factor 2 from M -> X | ok |
| 5.1 | Fatou for the expectation; Hoelder bounds on H_{y_j}; a.s. for a.e. y some y_j = phi_s psi_t y; 1.4; Chebyshev | ok after fix 1 |
| 5.2 | exceptional set of measure <= 16 l sig_n: both sides of the identity tend to 0 there; product of a boundedly a.e. convergent and a weakly convergent sequence; lower semicontinuity; Borel h by comparison of measures | ok after fix 1 |
| 5.3 | median gives |z_0| = 1; uniform convergence on Lam(x) for a subsequence; increment -2 pi k of arg Z_n | ok |
| 5.4 | rho in L^2(S^2), loglog has infinite variation at z; on {Z = z} Z_phi = 0 a.e., so rho|Z_phi| is read as 0 there | ok |

## 2. Issues with the exact text of each fix

**Issue 1 (to be fixed, essential): (1.1) is proved only for regular times.** Notation: (a,b) = (-l,l); S(y) is the union of the sets S_j(y) of 1.1, N(y) = (-l,l) \ S(y) is a null set. The proof of 1.1 gives, for a.e. y,
 (R)  int_a^b int_{t_1}^{t_2} g(psi_t phi_s y)dt ds = int_M g(x) #{(s,t) : **s in S(y)**, t_1 < t < t_2, psi_t phi_s y = x} dmu(x).
The text writes (1.1), where all (s,t) are counted. For this one has to know that {psi_t phi_s y : s in N(y)} is a null set of M. N(y) x (t_1,t_2) is a null set in the plane of the parameters, but the map is known to be measure preserving only on the regular part; (S1), (S2) say nothing on the exceptional times, except that they form a null set on each orbit. (1.1) with all crossings is used in (1.2), 1.4, 2.4, 3.2 (for m_0), 4.1, 4.3, 5.1 and for the bound 16 l sig_n; and (P) and the crossing numbers do see the exceptional crossings. By Section 4.1 below the gap cannot be closed with (S1), (S2), (P).

*Fix.* In 1.1 replace "This gives (1.1)." by "This gives (1.1) if only the s in the union S(y) of the S_j are counted. By the following lemma the other crossings form a null set." Then insert:

> **Lemma 0 (no exceptional crossings).** Let (S) hold and let almost all orbits of phi be injective (this is contained in (P)). For a.e. y in M the set {psi_t phi_s y : s in N(y), t real} is a null set. The same holds with phi and psi exchanged.
>
> *Idea.* By (S3) almost all psi-lines through the exceptional points of y are lines of Sig; but almost all lines of Sig already carry regular points of y. So near an exceptional point there is a regular point of y on the same psi-line, at every scale; but the regular points on a psi-line are locally finite.
> *Proof.* We may take all sets T, Sig in (S) as Borel sets (remove null sets; by (S2) the images change only by null sets, and (S3) stays true for a.e. t in T and a.e. s in Sig). Let y be typical, Y = {phi_s y : s in S(y)}.
> (a) By (R) with g = 1 the set C(y,v) = {t in (-2,2) : psi_t v in Y} is finite for a.e. v in M. The number of its points in an interval J is, for a.e. v, the density at v of the image of Lebesgue measure on (-l,l) x J under (s,t) -> psi_{-t}phi_s y. So C(y,v) is a measurable function of (y,v) and does not depend on the choice of the S_j, up to null sets.
> (b) For rho, d in (0,1) let R_rho(y) = {s in S(y) : psi_a phi_s y in Y for some a with 0 < |a| < rho},
>  A_d(y) = {psi_tau phi_s y : 0 < tau < 1, s in N(y), psi_a phi_s y not in Y for 0 < |a| < d},  E_d(y) = min(1, mu(A_d(y))).
> |R_rho(y)| and E_d(y) are measurable functions of y: for a.e. (s,b) in (-l,l) x (0,1) s is in R_rho(y) if and only if C(y,psi_b phi_s y) contains -b and another point at a distance < rho from -b; and v is in A_d(y) if and only if there is t in (-1,0) with psi_t v in {phi_s y : |s| < l} and no point of C(y,v) in (t-d,t+d) (this gives an analytic set of pairs (y,v), if C is replaced by a Borel version). For a.e. s in S(y) there is b in (0,1) such that C(y,psi_b phi_s y) is finite; so |R_rho(y)| -> 0 for rho -> 0.
> It is enough to show E_d = 0 a.e. for every d. For if v = psi_tau phi_s y with s in N(y), 0 < tau < 1, is in none of the sets A_{1/n}(y), then C(y,v) is infinite; so these v form a null set. Hence {psi_tau phi_s y : s in N(y), 0 < tau < 1} is a null set, and so are its images under psi_{k/2}, k an integer.
> (c) Let x be typical, 0 < d < 1, 0 < eps < 1/4. Fix rho < d with |R_rho(x)| < eps. Take T, Sig, H, P from (S) for x, l, om = eps and a small r < min(rho/2, 1/4). Measurable functions are approximately continuous at 0 along almost every psi-orbit; so for small r there is t in T such that y = psi_t x is typical, |R_rho(y)| < 2 eps, E_d(y) > E_d(x)-eps. By (S3) the set D of the s in S(y) with phi_s y = h_t(s) in P has the measure >= 2l-eps r. For s in D choose kap(s) in Sig and t'(s) in (-r,r), measurable in s, with phi_s y = psi_{t'(s)}phi_{kap(s)}x.
> (d) *kap is injective on D' = D \ R_rho(y).* If kap(s_1) = kap(s_2), s_1 != s_2, then phi_{s_2}y = psi_a phi_{s_1}y with |a| < 2r < rho; a != 0, because the orbit of y is injective. So s_1 is in R_rho(y).
> (e) *|kap(D')| >= |D'|.* Let th > 0, 0 < tau_0 < min(2^{-j},r), and let D_1 in D' n S_j(y) be a set of a diameter less than del(y) on which |t'(s)-t_0| < th for some t_0. The map (s,tau) -> psi_tau phi_s y is injective and measure preserving on D_1 x (0,tau_0), and its values are points psi_a phi_{s'}x with s' in kap(D_1), t_0-th < a < t_0+tau_0+th. By (S2) for x the set of these points has a measure <= (tau_0+2 th)|kap(D_1)|. D' n S_j(y) is a countable disjoint union of such sets D_1, and by (d) the sets kap(D_1) are disjoint. So tau_0|D' n S_j(y)| <= (tau_0+2 th)|kap(D')|. Let th -> 0, then j -> oo.
> As Sig is in (-l,l), Sig' = kap(D') satisfies |Sig \ Sig'| <= 2l-|D'| <= eps r+2 eps.
> (f) Let v = psi_tau phi_s y be in A_d(y), s and tau as in the definition. If phi_s y is not in P, then v is in psi_{(0,1)}(H \ P), a set of measure <= eps r by (S3). Otherwise phi_s y = psi_{t_2}phi_{s'}x with s' in Sig, |t_2| < r. Suppose that s' = kap(s_1), s_1 in D'. Then psi_a phi_s y = phi_{s_1}y is in Y for a = t'(s_1)-t_2, |a| < 2r < d; and a != 0, because s != s_1 (s is in N(y), s_1 in S(y)). This contradicts the definition of A_d(y). So s' is in Sig \ Sig', and v is in {psi_a phi_{s'}x : s' in Sig \ Sig', -r < a < 1+r}, a set of measure <= (1+2r)(eps r+2 eps) by (S2).
> So E_d(y) <= 4 eps and E_d(x) <= 5 eps. As eps is arbitrary, E_d(x) = 0. The second statement follows in the same way, because (S) holds also with phi and psi exchanged. QED

*Status of Lemma 0:* my own addition, checked twice by me; it should be read by a second person before the theorem is called verified.

**Issue 2 (to be fixed): wrong sentences on the use of (S).** Exact new texts:
- Section 0: instead of "is used only through 1.1 and 1.3 below; (S3) is not used": "is used only through 1.1 and 1.3 below. (S2) and (S3) are used in 1.1 (Lemma 0), (S1) and (S2) in 1.3. Without (S3) the theorem is false."
- Section 6, item 1: instead of "Of (S) only (1.1) and 1.3: areas of small sets, and the existence of closed polygons.": "Of (S) only (1.1), with all crossings counted, and 1.3. (1.1) follows from (S2) and (S3); it does not follow from (S1), (S2), (P)." Then the next sentence ("So Theorem B1 holds under these weaker conditions") is correct.
- MAIN_READY (and every file that repeats it): instead of "Of (S) only (S1) and (S2) are used, in 1.1 and 1.3": "All three parts of (S) are used, in 1.1 and 1.3."
*Consequence for target -8:* there the proof of (S3) for the surface of a solution becomes necessary for the existence theorem too, and (S) and (P) must be proved for the *same* pointwise version of the flows.

**Issue 3 (to be fixed): a.e. convention, Section 0.** "Flows and functions matter only up to null sets" is not correct for (S) and (P). Both are conditions on single orbits; a change of the flows on a null set can create or remove crossings of almost every pair of orbits (Section 4.1). *New text:* "The flows are fixed at every point (phi_{s+s'} = phi_s phi_{s'} everywhere), and (S) and (P) refer to this version. Functions matter only up to null sets."
*Remark (optional, useful for Theorem 2 of -8).* Among the versions that satisfy (S), (P) does not depend on the version. Proof: let two pairs of flows agree a.e. for every fixed time, let both satisfy (S), and let the first one satisfy (P). Almost no orbit of the second one is periodic: if phi'_p x = x, p = p(x) > 0, on a set of positive measure, then for a.e. such x and a.e. s phi_{s+p}x = phi'_{s+p}x = phi'_s x = phi_s x, which is excluded. So Lemma 0 holds for both. Hence for a.e. (y,v) all crossings phi_s y = psi_t v are regular, and the number of the pairs (s,t) in a rectangle is the density at v of the image of Lebesgue measure on it under (s,t) -> psi_{-t}phi_s y. These images are the same for both versions. For H_y and V_y of one point use that (phi_a y, psi_b y) is a typical pair for a.e. (y,a,b). So for a.e. x both versions give the same graph G^l(x).

**Issue 4 (to be fixed): the order of the quantifiers in (P), here and in Definition 4 of -8.** "For a.e. (x_1,...,x_n), all n, l" (and "for almost every choice of finitely many points and every l > 0"), read literally, is satisfied by no surface: if phi_s x_1 = psi_t x_2 is a crossing and l = max(|s|,|t|), then the two segments of length l meet at an end point of one of them, not at inner points of both. With this reading the class would be empty. *New text:* "For every n and every l > 0, for almost every (x_1,...,x_n) in M^n: ...". The proof uses only countably many l, so nothing else changes. **[Corrected in Part 2, K1: it must be "for every n and almost every l > 0".]**

**Issue 5 (small additions).**
(5a) Section 0: add "mu(M) > 0". (For mu(M) = 0 the statement is void, and 1.3 has no typical point.)
(5b) (P): add "for a.e. x the maps s -> phi_s x and t -> psi_t x into X are injective". The word "segments" suggests it; it is used in Lemma 0, and it excludes periodic orbits. If one wants to admit periodic orbits, H_x^l has to be treated as a closed curve in the graph; I see no obstacle, but the text does not do it, and I do not claim it.
(5c) 1.4: add "This holds also for y = z, because (phi_a y, psi_b y) is a typical pair for a.e. (y,a,b); and it is local: for the function V of 4.2 it holds at all crossings outside of h_1 u h_2." (V is not absolutely continuous across h_i, but 1.4 is applied to V in 4.3 and 5.3.)
(5d) 2.2, transitivity: "(typical)" should read "for a.e. triple (y,y',y'') with y ~ y', y' ~ y''; for then the set of such y' has positive measure for a.e. such (y,y''), and (y',z,z') are the auxiliary points."
(5e) 5.4: add "(rho = oo at z. For a.e. x we have Z_phi(phi_s x) = 0 for a.e. s with Z(phi_s x) = z; there the product is 0.)"
(5f) Section 6, item 3: planarity enters in 2.1 (then in 4.1) and in 3.1 (0 <= m_0 <= 1), not "only in 4.1". Cosmetic.

## 3. The points that decide the validity (own derivation)

All with (1.1) for all crossings, that is, after Lemma 0.

**(P1) Crossing numbers (2.1, 2.3).** Let gam in G(x), gam' in G(x') be closed, (x,x') typical. By (P) a common point p is a crossing of exactly one H- and one V-segment of G(x,x'), one of them from x and the other one from x'. So p is no corner of gam or gam', and both go straight through p: the crossing is transversal. G(x,x') has genus 0, so it can be drawn on S^2 with the given cyclic orders (several components one beside the other), and the sum of the signs of two closed curves on S^2 is 0. *The third point.* For a.e. (x,y_0,y,s) and a.e. small (a,t) put z = psi_t phi_a y. By 1.1(i) (y,z) and (phi_s y,z) are typical pairs, and with a further auxiliary point w the tuples (x,y_0,y,z,w) and (x,y_0,phi_s y,z,w) are typical, each for itself; that (y,phi_s y,z) is not typical does not matter. n_x(y_0,z) is computed once with y_0 -> y -> phi_a y -> z and once with y_0 -> phi_s y -> phi_a y -> z. The difference gives n_x(y_0,phi_s y)-n_x(y_0,y) = signed number of crossings of Lam(x) with the piece from y to phi_s y. Correct.

**(P2) Signs and the density W in (2.1).** W exists: k -> int_Om eta sum_j int [k(psi_t x_i)-k(iota psi_t x_i)]dt dx is bounded by C int|k|dmu and by C' sup|k|, so W is in L^1 and L^oo. Direction east on gam, side of Lam in direction north: Lam crosses from right to left, sign -1; the side at iota psi_t x_i runs in direction -psi when t increases, sign +1. This gives m_phi = W with the minus sign of the text; for gam north and Lam east the sign is +1. As g_i is odd, int_X g_1 m_phi = (1/2)int_M g_1 W = -int eta int_Lam g_1 dt, int_X g_2 m_psi = +int eta int_Lam g_2 ds. *Test in the plane:* Lam = boundary of [a,b] x [c,d], counterclockwise, y_0 outside, m = 1 inside: int g_1 m_phi = int_c^d [g_1(a,t)-g_1(b,t)]dt = -int_Lam g_1 dt and int g_2 m_psi = int_a^b [g_2(s,c)-g_2(s,d)]ds = int_Lam g_2 ds. *Test of (4.1):* U = log|z|, x_1 = 0, x_2 = oo, Lam a circle, counterclockwise: int_Lam *dU = 2 pi; Lam is crossed from inside to outside, so n = -1. Both agree.

**(P3) Traces (3.2).** The set of the points whose psi-orbit is bad for w is invariant under psi and a null set. By 1.1(i) psi_t phi_s x_i is good for a.e. (s,t), so phi_s x_i is good for a.e. s. So a trace on a segment of one orbit makes sense, although the segment is a null set. For m_0: the path x_1 -> phi_s x_1 -> psi_t phi_s x_1 has no crossing with Lam(x) on its first part, x in Om, and on the second part the mean number of crossings is <= C|t| by (1.2). So the trace is 0; on h_2 it is k/k = 1.

**(P4) Lemma 1.** On B_0 = {psi_t phi_s x_1 : s in S_i n I, |t| < 2^{-i}} the parametrization is injective and measure preserving, so |w_j(psi_t phi_s x_1)|^2 <= |t| int|(w_j)_psi(psi_b phi_s x_1)|^2 db can be integrated over B_0; mu(B_0) > 0. The class of the sets on whose subsets of finite measure w_j -> 0 in measure is closed under countable unions, so there is a largest one, B_1. w_j o phi_s - w_j -> 0 and w_j o psi_t - w_j -> 0 in L^2(M) (here one needs that w_j is absolutely continuous across h_1, h_2, which is so in WW), and w_j o iota = w_j. So B_1 is invariant and B_1 = M. c > 0 follows: D(u) = 0 would give u = const on M, but the traces are 0 and 1.

**(P5) 4.1, 4.2.** With m = int eta n_x(x_1,.)dx: (3.1) gives int_X grad u . grad m = c int eta n_x(x_1,x_2)dx, (2.1) gives -int eta int_{Lam(x)} *du dx. As eta is arbitrary, int_Lam *du = -c n for a.e. x. Countably many combinatorial types cover all polygons that avoid h_1 u h_2. For V: two polygons from y_j to y in G(y_j,y,z), G(y_j,y,z') form a closed polygon in G(y_j,y,z,z'), a typical tuple. On H-sides *dU = -U_psi ds, on V-sides U_phi dt, so V_phi = -U_psi, V_psi = U_phi, q_psi = q(U_psi+iU_phi) = iq(U_phi-iU_psi) = iq_phi. Across h_1, h_2 V may jump, and different components have independent constants; both do no harm in (P6).

**(P6) 4.3, the heart.** lam is the image of |grad U|^2 on X under (U,V); |grad V| = |grad U|, grad U . grad V = 0, lam has the mass D(U) = L^2 c = 2 pi L.
*First test, w = f(U,V)*, f in C^1_c((0,L) x circle). By 3.2 and (1.1) (all crossings!) almost every psi-orbit that meets h_1 u h_2 meets it at times s where the trace of U is 0 or L; so w = 0 near the possible jumps of V. The orbits through the exceptional times s have flux 0 only because of Lemma 0; in the example of Section 4.1 this fails. So w is in WW with traces 0 and int f_U dlam = 0: lam = dU x lam_1 on (0,L) x circle.
*Second test, w = (K(U)-m_0)g(V).* K(U)-m_0 is continuous along almost every orbit, and it is 0 on h_1 and h_2; g(V) is bounded with derivative in L^2, with a jump at most at these points. So the product is absolutely continuous, w is in WW with traces 0, and grad w = g(V)(K'(U)grad U-grad m_0)+(K(U)-m_0)g'(V)grad V. (3.1) and grad U . grad V = 0 give int_X K'(U)g(V)|grad U|^2 = int_X g(V)grad U . grad m_0. (2.1) with the odd functions g_1 = g(V)U_phi, g_2 = g(V)U_psi and eta = eta_0/k: the right side is -(1/k) int eta_0 int_{Lam(x)} g(V)dV dx. V runs along Lam(x) from V_0 to V_0-2 pi k, so the inner integral is -k int_0^{2 pi} g. Result: int g dlam_1 = int_0^{2 pi} g dV for every g, so lam_1 = dV, and lam has the mass 2 pi L on 0 < U < L. This is the whole mass. *The argument principle is replaced correctly.* The number k = 1 or -1 cancels; for a Lam with n = 0 the test would give nothing, therefore 3.1 is needed. If X is a Riemann surface, (4.3) and the area formula say that almost every point of the ring has exactly one preimage.

**(P7) 5.1.** Points y_j with the law P, independent. E sum_{j,l} 2^{-j-l} int_{-l}^l |(Z_n)_phi(phi_s y_j)|^2 ds <= C C_0 for all n, so by Fatou the liminf is finite almost surely; for a subsequence the curves s -> Z_n(phi_s y_j) have a common modulus of continuity C|s-s'|^{1/2} for every j, l and converge locally uniformly (diagonal sequence). For a.e. y and every d the set {phi_s psi_t y : |s|, |t| < d} has positive measure; so by Fubini almost surely for a.e. y and all d = 1/m it contains some y_j. The pair (y,y_j) is typical for a.e. y, so by 1.4 Z_n has at p = psi_t y one value for both orbits, if V_y^1 avoids h_1^n u h_2^n. |Z_n(y)-Z_n(p)|^2 <= d e_n(y), int e_n <= 2d C_0, measure of {e_n > 1} u {e_{n'} > 1} <= 4d C_0; measure of the y in B' for which V_y^1 meets a segment <= 16 sig_n+16 sig_{n'}. So Z_n is a Cauchy sequence in measure on B'. The subsequence is chosen before d and B'. Correct. (16 l sig_n: 2l times 2 sig_n, two segments, two lifts to M.)

**(P8) 5.2-5.4.** (E1): on the set where the psi-piece meets h_i^n the left side is bounded and the right side is at most (measure)^{1/2}(|t|C_0)^{1/2} |t|^{1/2}; both tend to 0. Z_n x (Z_n)_phi -> Z x Z_phi weakly, as k Z_n -> k Z in L^2 for k in L^2. (E2): lower semicontinuity of the norm for continuous h, with (4.4); the measure A -> int 1_A(Z)|Z_phi|^2 is <= 2 dA on continuous functions, so on Borel sets. (5.3): if Z = z_0, the median forces |z_0| = 1. For a.e. x in Om liminf_n int_{Lam(x)}|dZ_n|^2 < oo and Z_n -> z_0 a.e. on Lam(x), so for a subsequence uniformly on all sides; then arg Z_n = V_n mod 2 pi stays in a short arc along the closed polygon and has the increment 0, but (4.1) gives -2 pi k. (E3): if the continuous curve Z(phi_s x) contains z and another point, then int rho|dZ| >= int|d loglog(1/d)|/C = oo, but rho|Z_phi| is in L^2 along a.e. orbit by (E2). So {Z = z} is invariant under phi, psi, iota; full measure is excluded by 5.3.

**(P9) Measurability.** Polygons have countably many combinatorial types (which orbit, which crossing in order of time, which direction); for each type the set of the x and all integrals along the polygon are measurable, and one takes the first type that is admissible. V(y) and n_x(y,y') are integrals over auxiliary points z on which they do not depend. I see no non-measurable choice.

## 4. Examples and tests

**4.1. Without (S3) the theorem is false (interleaved half-planes).** Let sig: (0,oo) -> (0,oo) and tau: R -> R be increasing homeomorphisms that are singular (derivative 0 a.e.). Choose a Borel set U_1 in (0,oo) of full Lebesgue measure with |sig(U_1)| = 0, U_0 = (0,oo) \ U_1, and V_0 in R of full Lebesgue measure with |tau(V_0)| = 0, V_1 = R \ V_0. X is the plane with coordinates (u,v). phi moves along the lines v = const, psi along the lines u = const, with the times
 phi:  s = u for u < 0;  for u > 0: s = sig(u) if v in V_0 (*A-lines*), s = u if v in V_1 (*C-lines*);
 psi:  t = v+tau(v) for u < 0;  t = v if u in U_0;  t = tau(v) if u in U_1.
mu = du x (dv+dtau) on u < 0, dsig x dv on U_0 x V_0, du x dtau on U_1 x V_1, and 0 on the rest. M = two copies of X, iota exchanges them, the flows run backwards on the second one.
- *The flows preserve mu:* mu = (flux) x (time) for phi with the flux dv on the A-lines, dtau on the C-lines; for psi with the flux du on u < 0 and on U_1, dsig on U_0.
- *(S2) and (S1) hold.* Take an A-line x = (u_0,v_0), v_0 in V_0, u_0 < 0. For v_0 outside of a dv-null set tau'(v_0) = 0; so for most t in (-r,r) psi_t x = (u_0,v) has v in V_0, and these neighbours have the same time s(u). Let T be this set and Sig the set of the s with u(s) < 0 or u(s) in U_0; it has full measure. The maps in (S2) are (s,t) -> (u(s),v(t)); they are injective, and ds dt is du(dv+dtau) for u < 0 and dsig dv for u > 0, that is mu. (S1) holds with s' = s and t' = v-v_0, |t'-t| = |tau(v)-tau(v_0)| = o(r), for u(s) > 0, and with t' = t for u(s) < 0. The other cases (C-lines; x in u > 0; phi and psi exchanged) are the same with the roles of dv, dtau or du, dsig exchanged.
- *(P) holds:* all orbits are horizontal and vertical lines of the plane, and all their crossings are counted. M is connected: an invariant set is trivial in u < 0 (a product), and every phi-orbit enters u < 0.
- *(S3) fails, and (1.1) fails:* an A-line that reaches u > 0 meets the U_1-lines in a null set of times, but these psi-orbits have the flux |U_1 n (0,u)| = u > 0; they are in H \ P.
- *No embedding exists.* Let Z be one. On u < 0, on A = U_0 x V_0 and on C = U_1 x V_1 the flows and mu are those of half-planes with the coordinates W_0 = u+i(v+tau(v)), W_A = sig(u)+iv, W_C = u+i tau(v). By (E1), (E2) Z agrees a.e. in each half-plane with a holomorphic map into S^2 (in a small disc the image has an area less than that of S^2, by (E2); for almost every value a that is omitted there the image of mu has density 0 at a; then 1/(Z-a), cut off near a, shows with (E2) that 1/(Z-a) is a weak solution of the Cauchy-Riemann equations, and Weyl's lemma applies). By (E2), (E3) these maps are injective and their images G_0, G_A, G_C are disjoint domains. By (E1), for dv-a.e. v in V_0 Z has along the line v at u = 0 the same limit a(v) from G_0 and from G_A; for dtau-a.e. v in V_1 the same with G_C. a(v) is a boundary point of G_0, so it is in none of the three open sets, and for given a_0 the set {v : a(v) = a_0} is null (F. and M. Riesz; G_0 omits the open set G_A, so after a Moebius map Z is bounded on u < 0). V_0 and V_1 have positive dv- and dtau-measure in every interval; so choose v_1 < v_2 < v_3 < v_4, v_1, v_3 in V_0, v_2, v_4 in V_1, with four different limits. Join the ends of the lines v_1, v_3 by a crosscut in the half-plane u < 0 and by a crosscut in the half-plane A. The image is a Jordan curve J in G_0 u G_A u {a(v_1),a(v_3)}. The ends of the lines v_2 and v_4 in u < 0 are on different sides of the first crosscut, so a(v_2), a(v_4), which are not on J, are on different sides of J. But both are in the closure of the connected set G_C, which does not meet J. Contradiction. QED
- *The version matters.* Add a null set to M and let the A-lines pass at their exceptional times (u in U_1), and the C-lines at theirs (u in U_0), through new points on which psi is at rest. The flows change only on a null set. Now the exceptional crossings have disappeared and (S) holds with (S3), but (P) fails: 4 horizontal lines A, C, A, C (from below to above) with one psi-line in u < 0, one U_0-line and one U_1-line form a graph with 8 crossings, 9 edges and 1 face, so of genus 1. So the surface is not planar; in the first version the exceptional crossings only pretend it. This is what (S3) forbids.

**4.2. Simple examples: the class is not empty, the statement is not trivially false.**
- *Flat torus.* M = C/Lambda, iota(z) = -z, phi_s z = z+s e^{i theta}, psi_t z = z+it e^{i theta}, theta such that both directions are not periodic. (S) holds with full sets T, Sig and H = P. X is a sphere with four cone points of angle pi, so (P) holds (quantifiers as in Part 2, K1; not as in Issue 4). Z = the Weierstrass function: Z_psi = iZ_phi, degree 2 on M, so (E2) holds with equality.
- *The plane.* X = C, M = two copies, Z(z) = z. Infinite area.
- *A comb with one fold.* M = R x (R/2 pi Z), iota(W) = -W; X is a half cylinder whose boundary circle is folded. Z = 2 cosh W maps X one-to-one onto C; this is the surface of the arcsine law on [-2,2]. With phi_s W = W+s e^{i theta}, psi_t W = W+it e^{i theta} one of the two flows is periodic if e^{i theta} is 1, -1, i or -i, and otherwise no orbit is periodic. (E1)-(E3) hold for all theta.
- *Genus.* M = two copies of C/Lambda, X = C/Lambda: (P) fails for long segments, and there is no embedding. So (P) cannot be omitted.
- *Not connected.* Two copies of the first example: each component needs the area of the whole sphere (equality in (E2)), so there is no common embedding. So "connected" cannot be omitted.
- *Empty case.* mu(M) = 0: void, see (5a).

**4.3. Infinite area, periodic orbits.** mu(M) < oo is used nowhere: WW contains all functions with finite Dirichlet integral, also those that are not in L^2; Lemma 1 speaks of sets of finite measure only; the mass of lam is D(U) < oo; in 5.1 a probability measure P with a density is used. If X has an ideal boundary of positive capacity, the minimizer satisfies the free condition there; this is the reason why the image has the full area of the ring (radial slits), and (4.3) is consistent with it. Periodic orbits are excluded by (P) in the form (5b).

## 5. Relation to the sheet; what is open

B1 is Theorem 3 of target -8. It speaks of surfaces only; no measure occurs in it. Its role: the sheet says that for complex measures without atoms only a test and an approximation theorem are known, "not by such a list", and it asks for objects that one can choose and a rule that makes measures from them. With B1 the surface can be chosen freely: every connected planar flat surface carries at least one embedding, and with a branch that satisfies (N) it gives a solution (Theorem 1 of -8). What B1 does *not* give: that every solution comes from such a surface (Theorem 2 of -8), uniqueness or a description of all embeddings, embeddings of several components with disjoint images, anything on atoms or on nu(C) != 0. I have not audited Theorems 1, 2, 4 of -8.

*What the status decision needs from here.* (i) Issues 1-4 must be put into the text. (ii) Lemma 0 is new and written by me; a second person should check it (half a page). (iii) (S3) is now necessary for the existence theorem. In Theorem 2 of -8 one must therefore produce, for a given solution, one version of the flows that satisfies (S1), (S2), (S3) and (P) at the same time. If (S) holds for the version and (P) is known for another version with (S), the remark in Issue 3 closes this. (iv) The label "complex measures: described" needs all four theorems; B1 alone supports only "every item of the list exists". Theorems 2 and 4 of p00 are stated only for measures without atoms and with nu(C) = 0; I did not see in p00 how the other finite complex measures are reduced to this case.

## 6. Novelty and credit

*Literature search:* four short queries on 30 December 2026 (uniformization of measure spaces with two flows; Dirichlet principle for planar surfaces; flat surfaces with wild singularities; uniformization of metric surfaces). I found no earlier statement of B1. This is a short search and no proof of novelty.

*Credit.* The scheme "minimizer of the Dirichlet integral, planarity makes the fluxes multiples of one number, conjugate function, map onto a slit ring, shrink the two poles" is classical: Hilbert, Koebe, Courant (Math. Ann. 71, "Ueber die Anwendung des Dirichletschen Prinzipes auf die Probleme der konformen Abbildung", DOI 10.1007/BF01456646; book "Dirichlet's Principle, Conformal Mapping, and Minimal Surfaces", 1950), Groetzsch. For surfaces without charts the closest work is K. Rajala, "Uniformization of two-dimensional metric surfaces" (arXiv:1412.3348): there, too, an energy minimizer u and a conjugate function v are constructed without charts, on a topological square in a metric surface; see also the survey of D. Ntalampekos (arXiv:2505.02697). There the topology of the surface is given; here only a measure, two flows and the genus of finite graphs. Close to the combs of the sheet are the "paper surfaces" of A. de Carvalho and T. Hall, "Riemann surfaces out of paper" (Proc. London Math. Soc. 108 (2014), 541-574, arXiv:1110.4011): spheres glued from polygons by folding, possibly with infinitely many cone points; they give a condition under which the conformal structure extends over the singular set. I recommend to cite these three.
New in the target, as far as I can see: the setting (no open sets, no topology), the use of averages of crossing numbers as test functions (2.4), and the second test in 4.3, which replaces the argument principle. Lemma 0, the counterexample 4.1, the remark in Issue 3 and Issue 4 are from this audit.

*Not checked:* Theorems 1, 2, 4 of target -8; the claim on combs in Section 6, item 5; whether later parts of -8 contain a statement like Lemma 0.

---

# Part 2: version 2

Target: `n054_B1v2_audit_version/constructor_B1_v2.md`, md5 ba4a142f7adde5d9cc76bd6db2ceefd3; also `review_B_of_Lemma0.md` (md5 a9725246...), `errata_B2.md` (d4d90e07...), `MAIN_READY_B1_v2.txt` (4c11a8fa...). For the question on Definition 4: `n054_C1_audit_version/constructor_1.md`, md5 e88b7638....
Started Wed Dec 30, 2026, 12:30 PM PST. **STATE of Part 2: complete (12:58 PM PST).**

**Result.** Version 2 contains all fixes of Part 1, and its list of changes is complete (diff: no other line differs). Lemma 0 is correct also in his wording; (S1), (S2), (S3) are used exactly where he says. *One sentence is still wrong, and it is mine:* the quantifiers in (P) that I proposed in Issue 4 ("for every l > 0, for almost every x") are too strong; it must be "for almost every l > 0" (K1). The proof does not change. Definition 4 of constructor_1.md needs the same correction, not the text of version 2; exact texts in Section 2.2.

## 2.0. Verdicts

| statement | verdict |
|---|---|
| **Theorem B1, version 2** | **VALID WITH FIXES**: K1 (one sentence in the definition (P), essential), C1-C5 (wording). Its proof is complete and correct, with (P) as it stands and with (P) as corrected |
| (P) in version 2 | TOO STRONG: no surface glued from finitely many polygons satisfies it (K1). So version 2 as it stands says nothing on the flat torus with its half-turn |
| Lemma 0 in version 2 | VALID (read again line by line; small wording C1) |
| 1.1 (R), (1.1); 1.4; 2.2; 4.3 first test; 5.4 | VALID |
| "(S2), (S3) in 1.1, (S1), (S2) in 1.3", "without (S3) false" | CORRECT (2.3) |
| Section 6, items 1, 3, 6 | VALID, item 1 with C4 |
| `review_B_of_Lemma0.md` | correct; its four additions are right, and Additions 2 and 3 repair small inaccuracies in my step (e) |
| `errata_B2.md` | items 1-3 correct (compared with constructor_B2.md: every reference to [B1], and Sections 2 to 4 for hidden crossings); item 4(i) repeats the wrong quantifier (T6); items 6, 7 not checked |
| Definition 4 of constructor_1.md | must be corrected (T3); the proof of (P) in 3.10 there needs two additions (T4, T5), one of them a proof (2.4) |

## 2.1. K1 (to be fixed, essential): "for every l > 0" in (P)

*The error.* If phi_s x = psi_t x and l = max(|s|,|t|), then H_x^l and V_x^l meet at an end point of one of them, not at inner points of both. For two different typical points x_1, x_2 this happens for a null set of pairs, if l is fixed. *But for H_x and V_x of the same point it can happen for all x with the same (s,t).*
*Example.* M = C/Lambda, iota(z) = -z, phi_s z = z+s e^{i theta}, psi_t z = z+it e^{i theta}. If (s-it)e^{i theta} is in Lambda, then phi_s x = psi_t x for EVERY x. For Lambda = Z[i], 0 < theta < pi/4: s = cos(theta), t = sin(theta). So for l = cos(theta) the condition fails for every x in M, for n = 1 already.
*All compact examples.* Let M be glued from finitely many polygons, B a small flat rectangle in M. By Poincare's recurrence theorem the phi-orbit of a.e. x in B comes back to B; with a small correction inside of B this gives phi_s x = psi_t x with s > 0. If the closed path x -> phi_s x -> x meets no singular point, the same equation with the same (s,t) holds for all points near x. So on B only countably many pairs (s,t) are needed, and one of them occurs on a set of positive measure. For l = max(|s|,|t|) (P) fails.
*Consequence.* With (P) as in version 2 Theorem B1 is true, but the class of surfaces is too small; and Theorem 2 of -8 ("every solution gives a surface with (P)") would be false for the simplest solutions, F^2 = c/((z-a_1)(z-a_2)(z-a_3)(z-a_4)), whose surface is C/Lambda with z -> -z. (Part 1, 4.2, says that the flat torus satisfies (P) with the quantifiers of Issue 4. This is wrong; it satisfies (P) with the quantifiers below.)
*Test:* for the torus with a generic theta, l = 0.81, 1.74, 3.34, 5.22 and random points, n = 1, 2, 3 (60 graphs), a small program finds genus 0 in all cases; for l = cos(theta) it finds the end point on V_x for every x.
*Why "almost every l" is right and enough.* For given x_1,...,x_n there are only countably many crossings, so only countably many bad l. If the condition holds for given x_1,...,x_n and one l, it holds for the same points and all smaller l but finitely many. The proof of B1 uses (P) only for arbitrarily large l; so one can fix a sequence l_m -> oo.

## 2.2. Exact texts

**(T1) constructor_B1_v2.md, Section 0.** Replace the paragraph (P) by:
> **(P) (planar)** For almost every x in M the maps s -> phi_s x and t -> psi_t x into X are injective. For every n, for almost every l > 0 and almost every (x_1,...,x_n) in M^n the segments H_{x_i}^l, V_{x_i}^l meet only in finitely many inner points, always one H-segment and one V-segment, and the graph G^l(x) with the cyclic order east, north, west, south at the crossings has genus 0. So a neighbourhood of the graph can be drawn on the sphere. [For single numbers l this can fail for all x: on the flat torus C/Lambda with iota(z) = -z we have phi_s x = psi_t x for all x, if (s-it)e^{i theta} is in Lambda, and for l = max(|s|,|t|) this point is an end point.] We fix a sequence l_m -> oo such that the second condition holds for l = l_m, for all m, n and almost every (x_1,...,x_n). "Typical" includes this, and a polygon in G^l(x) is regarded as a polygon in G^{l_m}(x) with some l_m >= l.

**(T2) The same text, 1.3, last line.** Instead of "Take l = 4": "Take l = l_m >= 4."

**(T3) constructor_1.md, Definition 4 (also p00.md).** New text:
> **Definition 4 (planar).** (P): (i) For almost every x in M the maps s -> phi_s x and t -> psi_t x from R into X are injective (so almost no orbit is closed). (ii) For every n, for almost every l > 0 and almost every (x_1,...,x_n) in M^n the images in X of the segments {phi_s x_i : |s| <= l}, {psi_t x_i : |t| <= l} have only finitely many common points, and each common point is an inner point of exactly one phi-segment and of exactly one psi-segment and lies on no other of these segments; the graph that the segments form, with the cyclic order east, north, west, south of the four directions at each crossing, has genus 0: for every component V-E+F = 2, where F is the number of the closed paths that one gets by going along the edges and turning at every vertex into the next edge of the cyclic order. The flows and iota are fixed at every point (phi_{s+s'} = phi_s phi_{s'}, iota phi_s = phi_{-s}iota, and the same for psi, everywhere), and (S) and (P) refer to this version; only functions on M matter up to null sets.

*Reasons.* "For almost every choice of finitely many points and every l > 0" (old text) is satisfied by no surface (Part 1, Issue 4), "for every l > 0, for almost every x" by no compact surface (K1). The formula "V-E+F = 1+number of components" of the old text is right only if F is the number of the regions of a drawing on the sphere; the drawing is what has to exist. With the cyclic order alone one can count the closed paths; then the formula is V-E+F = 2 for every component.

**(T4) constructor_1.md, 3.10, proof of (P).** Instead of the first sentence ("Let x_1,...,x_m be random points of M with a distribution equivalent to mu, l > 0."):
> Let x_1,...,x_m be random points of M with a distribution equivalent to mu, and let l be a random number with a positive density on (0,oo), independent of them. Almost surely the images in X of the orbits of phi and psi through the x_i are injective curves (3.10' and Lemma 0), and no crossing of them has a parameter s or t equal to l or -l. [For a fixed l this may be false for the crossings phi_s x_i = psi_t x_i, whose parameters can be the same for all x_i in a set of positive measure.] We use Lemma 8 with an integer L > l in place of l; as the parameters of the crossings converge and no limit is l or -l, the crossings with |s|, |t| <= l correspond, too.

*Reason for "3.10'":* the text excludes closed orbits only for S_n (2.3). In M they are not excluded, and then "the graph for M is the same graph" would be false: a closed orbit of M is the limit of orbits of S_n that do not close. So (i) needs a proof; I give one in 2.4.

**(T5) constructor_1.md, 4.1.** Instead of "By (P) their images in X form a.s. a graph of genus 0.": "By (P), used for some l in (n,n+1), their images in X are a.s. simple arcs that meet only in finitely many points, always a horizontal and a vertical one, and they are contained in a graph of genus 0; so they form a graph of genus 0." [n itself may be one of the bad numbers l.] The remarks on periodic orbits in the proof of (a) there can stay or be deleted.

**(T6) errata_B2.md, item 4(i).** New text: "(P) is to be read: for every n, for almost every l > 0 and almost every (x_1,...,x_n); almost all orbits are injective in X. The numbers l = 1, 2, ... in Lemma 4 and in (3.3), and l = 1 in G^1(x) in 3.2, 3.3, are to be replaced by numbers l_m of the sequence fixed in [B1], (P)."

**(T7) Files for blind readers with the old Definition 4** (not changed so far): `blind_inputs/n054_B1_...`, `n054_B2_...`, `n054_C1a_...`, `n054_C1b_...`, `n054_C1c_...`, `n054_C1d_blind_statements.md`. The readers should be told (T3).

## 2.3. Where (S1), (S2), (S3) are used

I searched version 2 for every use of (S) and read Sections 1 to 5 for hidden ones. The result agrees with his sentences in Section 0, Section 6, item 1, and MAIN_READY.
- (S1): only in 1.3 (the four crossings of the polygon).
- (S2): in the proof of (R); in Lemma 0 for the Borel sets, in (e) and in (f), last case; in 1.3.
- (S3): only in Lemma 0: "h_t(s) is a point of P for t in T and most s" in (c), and "the psi-orbits that meet H\P have a flux <= om r" in (f). For the second half of Lemma 0 the same two statements with phi, psi exchanged. The bounds |s'-s|, |t'-t| <= om r and the other half of (S3) are not used.
- (P): injective orbits in Lemma 0; the graphs in 2.1 and 3.1. Nothing else.
- Sections 2 to 5 use (S) only through (1.1), (1.2), 1.1(i), 1.2, 1.3.

## 2.4. Supplement for constructor_1.md: 3.10' (no closed orbits)

My own proof, new, read only by me. It uses 2.1, Lemma 2(b), 3.8 and Lemma 0 of constructor_1.md and the idea of 3.7 there.
> **3.10' (no closed orbits).** *For all theta outside of a countable set almost no orbit of phi and almost no orbit of psi in M is closed.*
> *Proof.* Let phi^theta be the flow phi that belongs to e^{i theta}nu, theta in [0,pi) outside of the countable sets of 2.3, 3.5, 3.7. M, mu, iota, eps, Z do not depend on theta, and Z_phi = eps/(e^{i theta}F(Z)). Suppose that the set P_theta of the points on closed orbits of phi^theta has positive measure.
> *1. An odd invariant function.* For E in M with mu(E) < oo let h_E(x) be the mean of 1_E over the closed orbit of x for x in P_theta, and h_E = 0 elsewhere. Then h_E is invariant under phi^theta, 0 <= h_E <= 1, int_M h_E dmu <= mu(E), and h_E o iota = h_{iota E}. By Lemma 0 the orbits of x and iota x are different for a.e. x in P_theta; so for some E in a countable ring of sets of finite measure that generates the Borel sets h = h_E-h_E o iota is not 0 on a set of positive measure. h is bounded and integrable, invariant under phi^theta, and h o iota = -h.
> *2. A stream function.* Let f be in C^1_c(C). As mu and h are invariant, int_M h(x)[f(Z(phi_s x))-f(Z(x))]dmu(x) = 0 for all s; so int_M h grad f(Z).Z_phi dmu = 0 [the integrand is integrable, since int_M|grad f(Z)||Z_phi|dmu = 2 int|grad f||F|dA < oo]. g = h eps is a bounded function on {F not 0} in C (the same value in both sheets), and with dmu = |F|^2dA this is int_C g grad f . conj(e^{i theta}F)dA = 0. So there is p in W^{1,1}_loc(C) with dp = g Im(e^{i theta}F dz).
> *3. Orthogonality.* Let theta_1 not theta_2 be two such directions, with h_i, g_i, p_i. Then dp_1 ^ dp_2 = +-sin(theta_1-theta_2)g_1g_2|F|^2dx ^ dy. Let k = arctan, and W_j, W~_j as in Lemma 2(b). W_jk(p_1), W~_jk(p_2) are in W^{1,2}(C) with compact support, since F is in L^2 on {W~_j > 0}; so int d(W_jk(p_1)) ^ d(W~_jk(p_2)) = 0. As W~_j = 1 on {W_j > 0},
>  |sin(theta_1-theta_2)| |int W_j k'(p_1)k'(p_2)g_1g_2|F|^2dA| <= C int|grad W_j||F|dA -> 0.
> h_1h_2 is integrable over M, so g_1g_2|F|^2 is integrable over C, and int k'(p_1)k'(p_2)g_1g_2|F|^2dA = 0. So the functions g_ik'(p_i)|F| are orthogonal in L^2(C), and none of them is 0, since k' > 0. L^2(C) is separable; so there are only countably many such theta. For psi: psi^theta = phi^{theta-pi/2}. QED

*Test:* on the torus closed orbits occur exactly for the (countably many) rational directions, and there h is an odd function of the transversal coordinate; functions of this kind for two different rational directions are orthogonal (Fourier series). This agrees with step 3.
*Alternative.* If closed orbits shall be allowed in Definition 4, version 2 of B1 does not cover them: the texts on segments and polygons (2.1 to 2.3) and T4 would have to be extended. Lemma 0 itself does not need injective orbits: by (S3) one can choose kap with |kap(s)-s| <= er; then kap(s_1) = kap(s_2), a = 0 gives a closed orbit of y with a period <= 2er, which is impossible for small r; and "s in N(y)" has to be replaced by "phi_s y not in Y" (the other s in N(y) lie on psi-orbits through a null set of regular times). I recommend (i), closed orbits excluded.

## 2.5. The changed passages, one by one

| passage | what I checked | result |
|---|---|---|
| list of changes | diff of the two versions: exactly the listed places differ | complete |
| 0, surface: mu(M) > 0, use of (S) | see 2.3 | ok |
| 0, (P) | order of the quantifiers; injective orbits | **K1**, C2 |
| 0, a.e. convention | the version is fixed; (E1) is still read a.e. in time, no conflict | ok, C3 |
| 1.1, (R) | counts only s in S(y); the shift by psi_{t_0} | ok |
| Lemma 0, idea | flux 2l against flux at most 2l | ok (heuristic) |
| Lemma 0, Borel sets | which null sets stay null under which flow | ok for what is needed, C1 |
| Lemma 0, (a), (b) | density of the image measure; -b in C(y,v), |a-b| < 2; analytic set; R_rho -> 0; A_{1/n} | ok |
| Lemma 0, (c), (d) | order of the choices x, d, e, rho, r, t; 2r < rho; both points in Y | ok |
| Lemma 0, (e) | psi_{t_0}psi_a with |a| < tau_0+th < r, pieces of kap(D_1): more exact than my text (there the time could exceed r) | ok, improved |
| Lemma 0, (f) | both cases complete; e/4+(3/2)(9/4)e < 4e | ok |
| 1.4, new last sentence | (y,a,b) -> (phi_a y,psi_b y) is nonsingular by 1.1(i); V away from h_1 u h_2 by a shift of y along V_y | ok |
| 2.2, transitivity | Fubini for the triples (y,y',y'') | ok |
| 4.3, first test | (1.1) for Borel sets of (s,t): a null set of s gives a null set of points | ok, C5 |
| 5.4, bracket | product read as 0 on {Z = z} | ok |
| 6, items 1, 3, 6 | | ok, C4 |

**Wording (none of it changes the argument).**
- C1, Lemma 0, proof, first lines. New text: "(remove null sets; by (S2) H changes by a null set that stays null under phi_{(0,1)}, and P by a null set that stays null under psi_{(0,1)}; this is what (S3) needs; ...)". Read for all four combinations the sentence is false: if T loses one point t, H loses h_t, and psi_{(0,1)}h_t has positive measure.
- C2, (P): "Moreover, for a.e. x ..." or the order of T1 instead of "In particular for a.e. x the maps ... are injective". It is an additional requirement: the segments are images, and a closed orbit does not contradict the sentence before it. Lemma 0 uses it.
- C3, a.e. convention: "The flows and iota are fixed at every point (phi_{s+s'} = phi_s phi_{s'}, iota phi_s = phi_{-s}iota, and the same for psi, everywhere)". The crossings phi_a y = iota psi_t x_i in 2.4 use iota at single points.
- C4, Section 6, item 1: "(1.1) follows from (S2), (S3) and the injectivity in (P)".
- C5, 4.3, second test: "... also along almost every psi-orbit that meets these segments (as in the first test)".

## 2.6. Newer files of the constructors

K1 was found and saved here at 12:37 PM PST. At 12:51 PM a text search for the old wording showed single lines of newer files that have "almost every l" already; I opened these files after 2.1 to 2.4 had been written, and read only the places named here.
- `targets/cauchy-transform-zero-9/constructor_B1_v3.md` (12:54 PM, md5 cf6540f31a764aa1dac9bce8e227f00e): the diff against version 2 shows two changes. (a) (P) and 1.3 as in T1, T2 (same content): **K1 is settled there.** (b) (S3), second part, is used in a weaker form (only crossings that occur for a set of parameters of positive measure count). I checked this: the old (S3) implies the new form [a.e. point of Q = H\P and of psi_1 Q is in psi_{(0,1)}Q, by density along the orbits]; the choice of t with mu(B_t) <= er by Fubini's theorem is correct; step (f) with B_t is correct; the Borel remark stays true, since psi_{(0,1)} of P\P' is null by (S2). So what is said here on version 2 holds for version 3. C1 to C5 are still open there.
- `targets/cauchy-transform-zero-8/constructor_1_v2.md` (12:42 PM, md5 45a090fd4bb1753b67e9638a69c1e58e), Definition 4: "For all n and l > 0 and for almost every (x_1,...,x_n)": still too strong by K1. `parts_A2/p00.md` in the same folder has the right order already ("for almost every l > 0 and almost every (x_1,...,x_n)"); it agrees with T3 except for the meaning of F. The assembled file has to be made again. In its proof of (P) "the crossing parameters are not +-l for almost every choice of the points" needs "for almost every l".
- 3.13 of that file ("no closed orbits") is constructor A's own proof of (i), by strips and separability. I have not checked it. 2.4 above is independent of it and shorter; one of the two is enough.
- T4 uses Lemma 8 of 3.9. Constructor B has pointed out (COMMENTS_FROM_B.md, 12:53 PM) that Lemma 8 has the same gap as 1.1 of version 1 (crossings at a null set of times), and proposes a repair (note_Lemma8.md). I agree that the gap is there; I have not checked the repair.
- The blind files `blind_inputs/n054_C2_2a.md`, `_2b.md`, `_2c.md` have the wording "For all n and l > 0" as well (T7).

## 2.7. What I did not check

The proofs in constructor_1.md, constructor_1_v2.md and constructor_2.md (except the passages quoted for Definition 4); the proof of Theorem B2; items 6, 7 of errata_B2.md; note_Lemma8.md; the remark on combs (Section 6, item 5). I did not read the blind reconstructions or the other audits of N054. *Second readers:* Lemma 0 and the counterexample 4.1 have now been read by constructor B (both correct). He did not write them, but he is the author of the theorem. The supplement 2.4 has no second reader yet.
