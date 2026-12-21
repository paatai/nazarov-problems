Curated by Paata Ivanisvili

# Riesz transforms on Cantor-type measures with large branching: the Wolff energy bound for every s in (0,d)

Problems N041 (Mateu-Prat-Verdera conjecture, necessity of the Wolff energy condition), and on the same class of measures N045 and N056. Folder
`targets/riesz-wolff-separated/`, constructor A, sixteenth pass (area C2).
Times (PT, Monday 21 December 2026): started 14:35, target chosen 15:06 (a first version for "strongly separated" sets was abandoned at 15:05 because it was vacuous: such sets
carry no nonzero measure of growth r^s), first complete version 15:14; last edit: see the end of the file.

**STATUS: PROVED (partial result; N041, N045, N056 stay open in general).** Let 0 < s < d, integer or not; the range s in (1,d-1) is included. We consider compact sets E built as
Cantor sets in which every cell P has n(P) >= n_0 children, at mutual distances >= c_1 n(P)^{-1/d} diam P, of diameters <= (c_1/2) n(P)^{-1/d} diam P, at otherwise arbitrary
positions, and finite measures mu on E for which every child carries at most A mu(P)/n(P). We prove: if n_0 >= n_0(d,s,A,c_1) and the s-Riesz transform is bounded on L^2(mu), then
the Wolff energy of mu over every cell P is at most C ||R_mu||^2 mu(P), and over every cube Q at most C ||R_mu||^2 mu(3Q). Consequently mu has zero s-density mu-a.e., and
mu = 0 if in addition H^s(supp mu) < infinity.

Not claimed: anything for sets with few children per cell (n_0 is not explicit), for measures that concentrate on few children, for general measures; the converse implication is known and is used only in Example (c).

## 1. Claim ledger

| # | Claim | Tag |
|---|---|---|
| L1-L2 | Coarse d-dimensional growth inside a cell, and the resulting kernel estimates | [proved] |
| L3 | Single-cell lower bound ||T_P||^2 >= kappa D(P)^2 mu(P) for n(P) >= n_0 (compactness, extremal point) | [proved], kappa and n_0 not explicit |
| L4 | Almost orthogonality of the contributions of different cells, with error o(1) as n_0 -> infinity | [proved] |
| G | Boundedness of R_mu for non-atomic mu implies mu(B(x,r)) <= C ||R_mu|| r^s | [proved] (known: David) |
| T1 | Theorem 1 (energy bound, cells and cubes) | [proved] |
| T2 | Theorem 2 (zero density, mu = 0 if H^s(supp mu) < infinity) | [proved], one density theorem quoted |
| N | Ratio ||S||^2 / energy on 18 random examples (d = 3, s = 1.5, n = 27 and 64) lies between 8.7 and 10.6 (`code_A/check_branching.py`) | [numerical] |

## 2. Setting and statements

K(x) = x/|x|^{s+1}, 0 < s < d, d >= 1. For a finite Borel measure mu on R^d and t > 0, R_{mu,t}f(x) = int_{|x-y|>t} K(x-y) f(y) dmu(y), R_t mu = R_{mu,t}1; R_mu is
*bounded on L^2(mu)* if ||R_mu|| := sup_{t>0} ||R_{mu,t}||_{L^2(mu)->L^2(mu)} < infinity. B(x,r) = {|y-x| <= r}. The Wolff energy of a set Q is
W(mu,Q) = int_Q int_0^infinity ( mu(Q n B(x,r)) / r^s )^2 dr/r dmu(x) (n = intersection).

**Branching structure.** Let 0 < c_1 <= 1 and n_0 >= 2. A compact set E in R^d with diam E > 0 has an (n_0,c_1)-*branching structure* if there is a family of compact subsets ("cells")
containing E such that every cell P with diam P > 0 is the disjoint union of finitely many cells P_1,...,P_n, n = n(P) >= n_0 (its children), with

  (B1) dist(P_i,P_j) >= c_1 n^{-1/d} diam P   (i != j),
  (B2) diam P_i <= (c_1/2) n^{-1/d} diam P,

and the cells are exactly E and its iterated children (cells of diameter 0 are single points and have no children). By (B2) diameters at least halve from a cell to a child, so for x in E the
cells containing x form a decreasing chain whose diameters tend to 0, or which ends with {x}. For a cell P with diam P > 0 put D(P) = mu(P)/(diam P)^s. A finite Borel measure mu on E is
*A-balanced* (A >= 1) if

  (B3) mu(P_i) <= A mu(P)/n(P) for every child P_i of every cell P with diam P > 0.

**Theorem 1.** Let d >= 1, 0 < s < d, A >= 1, 0 < c_1 <= 1. There are n_0 >= 2A and C < infinity depending only on d, s, A, c_1 with the following property. Let E have an (n_0,c_1)-branching
structure and let mu be a finite, non-atomic, A-balanced Borel measure on E such that R_mu is bounded on L^2(mu). Then, for every cell P,

  sum_{P' in P, diam P' > 0} D(P')^2 mu(P') <= C ||R_mu||^2 mu(P)   and   W(mu,P) <= C ||R_mu||^2 mu(P),                   (2.1)

and for every closed cube Q, with 3Q the concentric cube of three times the side length,

  W(mu,Q) <= C ||R_mu||^2 mu(3Q).                                                                                                (2.2)

Moreover, without assuming boundedness: if mu is as above and mu(B(x,r)) <= Lambda r^s for all x, r, then

  sum_{P, diam P > 0} D(P)^2 mu(P) <= C ( sup_{t>0} ||R_t mu||^2_{L^2(mu)} + Lambda^2 mu(E) ).                              (2.3)

So, for these measures and every s in (0,d), the energy bound predicted by the Mateu-Prat-Verdera conjecture holds, up to the dilation 3Q (no dilation is needed for cells, nor for cubes with
mu(3Q) <= K mu(Q), with C then depending on K). (For integer s the conjectured bound is false for general measures, e.g. for surface measure on an s-plane; those measures are not in our class.)
(B1) forces c_1 <= C(d) when n_0 is large (packing), so the class is non-empty only for small c_1; in the examples c_1 = 1/(2 sqrt d).

**Theorem 2.** Under the hypotheses of Theorem 1 (with R_mu bounded), int_0^infinity (mu(B(x,r))/r^s)^2 dr/r < infinity and mu(B(x,r)) = o(r^s) for mu-a.e. x. If moreover
H^s(supp mu) < infinity, then mu = 0. Hence, for every s in (0,d), R_mu is unbounded on L^2(mu) for every non-zero finite, non-atomic, A-balanced mu on a set with an (n_0,c_1)-branching structure (n_0 from Theorem 1)
with H^s(supp mu) < infinity.

**Corollary (homogeneous kernels, N056).** If mu is as in Theorem 1 and all operators with kernels Omega(x/|x|)|x|^{-s}, Omega in C^1(S^{d-1}) odd, ||Omega||_{C^1} <= 1, are bounded
on L^2(mu) with a common bound C_0, then (2.1) and (2.2) hold with ||R_mu|| replaced by C C_0 (the components of the Riesz kernel are such kernels up to a constant factor).

**Examples.** *Grid Cantor sets.* Start from J_0 = [0,1]^d. In step k divide every cube J of side l_{k-1} into m_k^d equal subcubes and put a closed cube of side l_k = lambda_k l_{k-1} at the centre of each of them; the
generation-k cubes are these. E is the intersection over k of the unions of generation-k cubes, the cells are E intersected with generation-k cubes (and points), and mu gives equal mass mu_k = (m_1...m_k)^{-d} to the
generation-k cells. If m_k >= 2 and lambda_k <= 1/(16 sqrt(d) m_k) for all k, this is a branching structure with c_1 = 1/(2 sqrt d) and n(P) = m_k^d: children in a cube of side l are at distance >= l/m_k - lambda_k l >= l/(2 m_k)
>= c_1 m_k^{-1} diam P (as diam P <= sqrt(d) l), and have diameter <= sqrt(d) lambda_k l <= l/(16 m_k) <= (c_1/2) m_k^{-1} diam P (as diam P >= (1 - 1/m_k - lambda_k) sqrt(d) l >= sqrt(d) l/4). mu is A-balanced with A = 1. All
generation-k cells are congruent, l_k <= diam P <= sqrt(d) l_k, and theta_k := mu_k/l_k^s satisfies d^{-s/2} theta_k <= D(P) <= theta_k. If all theta_k <= 1 then mu(B(x,r)) <= C r^s: for l_{k+1} <= r < l_k, the ball B(x,r) meets at most
C(1 + (r m_{k+1}/l_k)^d) generation-(k+1) cubes, so mu(B(x,r)) <= C(mu_{k+1} + mu_k (r/l_k)^d) <= C r^s.
(a) lambda_k = m^{-d/s} with a fixed m, m^{d/s-1} >= 16 sqrt d and m^d >= n_0: theta_k = 1, and mu is s-Ahlfors regular; Theorem 2 gives unboundedness.
(b) *Zero lower density, positive upper density, finite H^s-measure.* lambda_{2j-1} = (j/m_{2j-1}^d)^{1/s}, lambda_{2j} = (j m_{2j}^d)^{-1/s}, j >= 1. Then theta_{2j} = 1 and theta_{2j-1} = 1/j. The condition lambda_k <= 1/(16 sqrt(d) m_k)
reads m_{2j-1}^{d/s-1} >= 16 sqrt(d) j^{1/s} and m_{2j}^{d/s-1} >= 16 sqrt(d) j^{-1/s}; take m_k large (and m_k^d >= n_0). Since l_{2j-1} is smaller than the gaps in the generation-(2j-2) cubes, mu(B(x,l_{2j-1})) <= mu_{2j-1} = l_{2j-1}^s/j for x in E,
so the lower s-density of mu is 0 on E; and mu(B(x, sqrt(d) l_{2j})) >= mu_{2j} = l_{2j}^s, so the upper s-density is positive and finite on E. Hence 0 < H^s(E) < infinity and mu is comparable to H^s|E (Mattila, Geometry of sets and measures, Theorem 6.9),
and by Theorem 2 R_mu is unbounded. For non-integer s in (1,d-1) this is not covered by Vihtila's theorem, which needs positive lower density. (For the natural measures of corner Cantor sets, such statements are due to Tolsa, see Section 6.)
(c) *Bounded Riesz transform.* If theta_k = 1/(k+1) (lambda_k = ((k+1)/(k m_k^d))^{1/s}, m_k large), then sum over cells containing x of D(P')^2 is bounded, so W^mu(x) <= C (see the estimate in Section 5) and R_mu is bounded on L^2(mu) by
the known converse (Eiderman-Nazarov-Volberg). So the class contains measures with bounded Riesz transform and zero s-density.

## 3. Proof: estimates in one cell

Throughout, C denotes constants depending only on d, s, A, c_1. mu is non-atomic and A-balanced, P is a cell with delta = diam P > 0 and children P_1,...,P_n, n = n(P). By (B3) and
n >= 2A, mu(P_i) <= mu(P)/2.

*Scaling.* If we replace mu by mu/mu(P) and dilate by 1/delta, then integrals int |x-y|^{-s} dmu scale by D(P), int |x-y|^{-s-1} dmu by D(P)/delta, and ||.||^2_{L^2(mu)} of K-potentials by
D(P)^2 mu(P). So in single-cell statements we may assume delta = 1, mu(P) = 1 (if mu(P) = 0 everything is trivial); then the children are at mutual distances >= a := c_1 n^{-1/d}.

**Lemma 1.** If delta = mu(P) = 1, then mu(P n B(z,r)) <= C_A r^d for all z and all r >= a, with C_A = 3^d A c_1^{-d}.
*Proof.* Choose a point in B(z,r) n P_i for every child P_i meeting B(z,r). These points are a-separated, so the balls of radius a/2 around them have disjoint interiors and are contained in B(z,3r/2);
their number is at most (3r/a)^d. Each child has mass <= A/n, so mu(P n B(z,r)) <= (A/n)(3r/a)^d = 3^d A c_1^{-d} r^d. QED

**Lemma 2.** For x in P_i,

  int_{P \ P_i} |x-y|^{-s} dmu(y) <= C D(P),   int_{P \ P_i} |x-y|^{-s-1} dmu(y) <= C h(n) D(P)/delta,                        (3.1)

where h(n) = 1 if s+1 < d, h(n) = 1 + log n if s+1 = d, h(n) = n^{(s+1-d)/d} if s+1 > d. Put omega(n) = n^{-1/d} h(n). Then omega(n) -> 0 as n -> infinity.
*Proof.* Normalize. For y in P \ P_i, a <= |x-y| <= 1. The shell {2^k a <= |x-y| < 2^{k+1} a} has mass <= C_A (2^{k+1} a)^d by Lemma 1. So the integrals are at most
C_A 2^d sum_{k>=0, 2^k a <= 1} (2^k a)^{d-s} and C_A 2^d sum_{k>=0, 2^k a <= 1} (2^k a)^{d-s-1}. The first is a geometric sum with largest term <= 1, as d > s. The second is <= C if d > s+1,
<= C(1 + log(1/a)) if d = s+1, and <= C a^{-(s+1-d)} if d < s+1. Finally omega(n) = n^{-1/d}, n^{-1/d}(1 + log n), n^{-(d-s)/d} in the three cases. QED

For x in P let P(x) be the child of P containing x, and T_P(x) = int_{P \ P(x)} K(x-y) dmu(y), T_P = 0 outside P. By (3.1),

  |T_P| <= C D(P).                                                                                                              (3.2)

Moreover int_P T_P dmu = 0: the double integral over pairs (x,y) in P x P in different children converges absolutely, the set of pairs is symmetric, and K(x-y) = -K(y-x).

**Lemma 3.** There are n_1 >= 2A and kappa > 0 (depending on d, s, A, c_1) such that ||T_P||^2_{L^2(mu)} >= kappa D(P)^2 mu(P) for every cell P with n(P) >= n_1.

*Proof.* Otherwise there are normalized cells P^k (diam 1, mu_k(P^k) = 1, containing the origin) with n_k = n(P^k) -> infinity and ||T_{P^k}||_{L^2(mu_k)} -> 0. Passing to a subsequence, mu_k|P^k
converges weakly to a probability measure nu on B(0,1). By Lemma 1, for every open ball U of radius r > 0 and all large k, mu_k(U n P^k) <= C_A r^d, so nu(U) <= C_A r^d; hence nu = g dx with
0 <= g <= C.

*Uniform convergence.* For eta > 0 let K^eta = K phi_eta, phi_eta continuous, 0 <= phi_eta <= 1, phi_eta(z) = 0 for |z| <= eta/2 and phi_eta(z) = 1 for |z| >= eta. If x in P^k_i and k is so large that
diam P^k_i <= eta/2 and a_k <= eta, then

  | T_{P^k}(x) - int K^eta(x-y) dmu_k(y) | <= int_{P^k \ P^k_i, |x-y|<eta} |x-y|^{-s} dmu_k(y) <= C eta^{d-s}

by the first computation in the proof of Lemma 2 (with sums restricted to 2^k a <= eta). Likewise |R nu(x) - int K^eta(x-y) dnu(y)| <= C eta^{d-s}, where R nu(x) = int K(x-y) dnu(y) converges absolutely and is
continuous because g is bounded with compact support and s < d. The functions x -> int K^eta(x-y) dmu_k(y) are uniformly bounded and equicontinuous and converge pointwise to int K^eta(x-y) dnu(y),
hence uniformly on B(0,1). So sup_{P^k} |T_{P^k} - R nu| -> 0, and ||T_{P^k}||^2_{L^2(mu_k)} -> int |R nu|^2 dnu. Therefore R nu = 0 nu-a.e., and by continuity on supp nu.

*Extremal point.* supp nu is compact and has positive Lebesgue measure, so it is not contained in a hyperplane. Let e be a unit vector and x_0 in supp nu a point where <x,e> is maximal. Then

  <R nu(x_0), e> = int <x_0 - y, e> |x_0 - y|^{-s-1} dnu(y) >= 0,

and equality would mean <y,e> = <x_0,e> for nu-a.e. y, i.e. supp nu in a hyperplane. So R nu(x_0) != 0, a contradiction. QED

## 4. Proof: almost orthogonality, truncations, growth

**Lemma 4.** Let Q be a cell strictly inside P, j >= 1 generations below P, and let n(P) >= 2. Then |int <T_P,T_Q> dmu| <= C 2^{-j} omega(n(P)) D(P) D(Q) mu(Q).
*Proof.* Let Q be in the child P_i. For x, x' in Q and y in P \ P_i, |x-x'| <= diam P_i <= (c_1/2) n^{-1/d} delta <= |x-y|/2 by (B1), (B2), so |K(x-y) - K(x'-y)| <= C |x-x'| |x-y|^{-s-1}. As
diam Q <= 2^{-(j-1)} diam P_i <= 2^{-j} c_1 n^{-1/d} delta, (3.1) gives |T_P(x) - T_P(x')| <= C 2^{-j} n^{-1/d} h(n) D(P). Fix x_Q in Q. Since int_Q T_Q dmu = 0,
int <T_P,T_Q> dmu = int_Q <T_P - T_P(x_Q), T_Q> dmu, and |T_Q| <= C D(Q) on Q by (3.2). QED

**Truncation.** Let 0 < t < diam E. The cells with diam P > t form a finite set 𝒯 (diameters halve, finitely many children). Every x in E lies in exactly one maximal cell L(x) with diam L(x) <= t; it is
a child of a cell P_x in 𝒯. Put S(x) = int_{E \ L(x)} K(x-y) dmu(y) = sum_{P in 𝒯, P containing x} T_P(x). Then

  |R_t mu(x) - S(x)| <= C D(P_x)   for x in E.                                                                                    (4.1)

Indeed: points y in L(x) have |x-y| <= t and enter neither integral. If y is not in P_x, let G be the smallest cell containing x and y and G_1 the child of G containing P_x; then
|x-y| >= c_1 n(G)^{-1/d} diam G >= 2 diam G_1 >= 2 diam P_x > t by (B1) and (B2), so y enters both. The remaining points y in P_x \ L(x) contribute at most int_{P_x \ L(x)} |x-y|^{-s} dmu <= C D(P_x).

**The main inequality.** Let E_t = sum_{P in 𝒯} D(P)^2 mu(P), finite. Distinct cells of 𝒯 are disjoint or nested; for disjoint P, Q, int <T_P,T_Q> dmu = 0. By Lemma 4 and
D(P)D(Q)mu(Q) <= (1/2)(D(P)^2 mu(Q) + D(Q)^2 mu(Q)), summing over Q at distance j below P (their masses add up to at most mu(P)) and over P,

  sum_{Q strictly inside P} |int <T_P,T_Q> dmu| <= C sup_{m>=n_0} omega(m) sum_{j>=1} 2^{-j} E_t <= C_1 omega*(n_0) E_t,   omega*(n_0) := sup_{m>=n_0} omega(m).

Hence, if n_0 >= n_1, ||S||^2_{L^2(mu)} >= kappa E_t - 2 C_1 omega*(n_0) E_t. Since omega*(n_0) -> 0 as n_0 -> infinity, we may choose n_0 >= n_1 (depending only on d, s, A, c_1) with
2 C_1 omega*(n_0) <= kappa/2. Then E_t <= (2/kappa) ||S||^2_{L^2(mu)}. If mu(B(x,r)) <= Lambda r^s, then D(P_x) <= Lambda (P_x is in B(x,diam P_x)), so by (4.1) ||S||^2 <= 2||R_t mu||^2 + C Lambda^2 mu(E).
Letting t -> 0, every cell with positive diameter eventually lies in 𝒯, and (2.3) follows by monotone convergence. QED

**Lemma G (growth; known, David).** If mu is a finite non-atomic measure on R^d with ||R_mu|| < infinity, then mu(B(x,r)) <= C(d,s) ||R_mu|| r^s for all x, r.
*Proof.* Put delta = 8^{-1/s}, delta' = delta/10, eta_k = 2^{-k-2}, and let M = M(d,s) be such that every ball of radius rho is covered by M balls of radius delta' rho with centres in it.
Let mu(B(x,r)) = A_0 r^s. We construct sets G_k and balls B_k of radius r_k = delta^k r with G_k in B_k, G_{k+1} in G_k, G_0 = B_0 = B(x,r). Given G_k in B_k, let A_k = mu(G_k)/r_k^s. Cover B_k by M balls b_i of radius
delta' r_k centred in B_k, and let b be one with mu(b n G_k) >= mu(G_k)/M. Let B* be the ball with the centre of b and radius 10 delta' r_k = delta r_k.
(i) If mu(G_k \ B*) >= eta_k mu(G_k), some b_i has mu(b_i n G_k \ B*) >= eta_k mu(G_k)/M. Put F_1 = b n G_k, F_2 = b_i n G_k \ B*, and let u be the unit vector from the centre z_i of b_i to the centre z of b. As b_i contains a
point outside B*, |z - z_i| >= 9 delta' r_k, so <x'-y,u> >= 7 delta' r_k for x' in F_1, y in F_2; also |x'-y| <= 4 r_k. For t < 7 delta' r_k, therefore, |R_{mu,t}chi_{F_2}(x')| >= c delta' r_k^{-s} mu(F_2) on F_1, and
(c delta' r_k^{-s})^2 mu(F_2)^2 mu(F_1) <= ||R_mu||^2 mu(F_2). Hence mu(F_1) mu(F_2) <= C r_k^{2s} ||R_mu||^2, i.e. A_k <= C_2 eta_k^{-1/2} ||R_mu|| <= 2 C_2 2^{k/2} ||R_mu||.
(ii) Otherwise put B_{k+1} = B*, G_{k+1} = G_k n B*. Then mu(G_{k+1}) >= (1 - eta_k) mu(G_k) and A_{k+1} >= (1 - eta_k) delta^{-s} A_k >= 4 A_k.
If A_0 > 2 C_2 ||R_mu||, alternative (i) never occurs: at the first occurrence we would have A_k >= 4^k A_0 > 2 C_2 4^k ||R_mu||. So (ii) holds for all k, mu(G_k) >= mu(G_0) prod(1 - eta_j) >= mu(G_0)/2 > 0, and the closures of
the G_k are nested compact sets of diameters tending to 0. Their intersection is a point carrying mass >= mu(G_0)/2, an atom; contradiction. So A_0 <= 2 C_2 ||R_mu||. QED

## 5. Proof of the theorems

**(2.1), first part.** Let P be a cell, nu = chi_P mu. The cells inside P give P an (n_0,c_1)-branching structure, and nu is non-atomic and A-balanced for it. For t > 0,
||R_t nu||_{L^2(nu)} <= ||R_{mu,t} chi_P||_{L^2(mu)} <= ||R_mu|| mu(P)^{1/2}, and by Lemma G nu(B(x,r)) <= mu(B(x,r)) <= C ||R_mu|| r^s. Apply (2.3) to nu.

**(2.1), second part.** Let x in P and let P = P_0 > P_1 > ... be the cells containing x with diameters delta_k > 0; put a_k = c_1 n(P_k)^{-1/d} delta_k <= delta_k. The chain is infinite with delta_k -> 0, or it ends with a cell P_m
whose child is {x}; then mu({x}) = 0 because mu is non-atomic. *Location of points.* If y in P_j \ P_{j+1}, then |x-y| >= a_j by (B1), and a_j >= 2 delta_{j+1} by (B2). So for y in P \ P_{k+1}: |x-y| >= a_k if y in P_k, and
|x-y| >= a_j >= 2 delta_{j+1} >= 2 delta_k >= a_k if y in P_j \ P_{j+1} with j < k; and for y in P \ P_k: |x-y| >= 2 delta_k. Hence P n B(x,r) is contained in P_{k+1} for r < a_k, and in P_k for r < 2 delta_k. With nu = chi_P mu:
- for delta_{k+1} <= r < a_k: nu(B(x,r)) <= mu(P_{k+1}), and int_{delta_{k+1}}^infinity (mu(P_{k+1})/r^s)^2 dr/r = D(P_{k+1})^2/(2s);
- for a_k <= r < delta_k: by Lemma 1 (scaled) nu(B(x,r)) <= C D(P_k) delta_k^{s-d} r^d, and int_0^{delta_k} (D(P_k) delta_k^{s-d} r^{d-s})^2 dr/r = D(P_k)^2/(2(d-s));
- for r >= delta_0: nu(B(x,r)) <= mu(P), contributing D(P)^2/(2s).
If the chain ends with P_m and child {x}, then nu(B(x,r)) = mu({x}) = 0 for r < a_m. These ranges cover (0,infinity). So int_0^infinity (nu(B(x,r))/r^s)^2 dr/r <= C sum_{P' containing x, P' in P, diam P' > 0} D(P')^2. Integrate over P and use the first part.

**(2.2).** Let Q be a cube of side l and Lambda = C||R_mu|| from Lemma G. For x in Q n E: mu(Q) <= Lambda (sqrt(d) l)^s, so int_l^infinity (mu(Q)/r^s)^2 dr/r <= C Lambda^2. For r < l use mu(Q n B(x,r)) <= mu(B(x,r)) and the three
estimates above with P = E, keeping only r < l: the ranges with delta_{k+1} <= r < a_k contribute at most D(P_{k+1})^2/(2s) and only cells P_{k+1} with delta_{k+1} < l occur; the ranges a_k <= r < delta_k contribute at
most C D(P_k)^2, and there delta_k > r, so either delta_k <= l or P_k is the unique cell of the chain with delta_{k+1} < l < delta_k, for which D(P_k) <= Lambda; the top range contributes D(E)^2/(2s) only if delta_0 < l.
So W(mu,Q) <= C Lambda^2 mu(Q) + C sum D(P')^2 mu(P'), the sum over cells P' with 0 < diam P' <= l that meet Q. Let P^i be the maximal such cells; they are disjoint and contained in 3Q, and every P' lies in one of them.
By (2.1) the sum is at most C||R_mu||^2 sum mu(P^i) <= C||R_mu||^2 mu(3Q). QED

**Theorem 2.** By (2.1) with P = E and the estimate in its second part, int int_0^infinity (mu(B(x,r))/r^s)^2 dr/r dmu(x) < infinity, so the inner integral is finite for mu-a.e. x. If mu(B(x,r_j)) >= eps r_j^s with
r_j -> 0 and r_{j+1} < r_j/2, the intervals [r_j,2r_j] are disjoint and each contributes at least eps^2 (1 - 2^{-2s})/(2s), so the integral is infinite; hence mu(B(x,r)) = o(r^s) mu-a.e. Let F be the set of these points in supp mu. By
Mattila (Geometry of sets and measures, Theorem 6.9(1)), if limsup mu(B(x,r))/(2r)^s < tau on F, then mu(F) <= 2^s tau H^s(F); with tau -> 0, mu(F) = 0, so mu = 0. The last statement is the contrapositive. QED

## 6. Literature

*Read:* Reguera-Tolsa, arXiv:1402.3104v4 (introduction, Theorem 1.1); Tolsa, Calderon-Zygmund capacities and Wolff potentials on Cantor sets, arXiv:1001.2986v2 (introduction, Theorem 1.1, Section 6); Eiderman-Volberg, arXiv:1012.0941v1
(introduction, Theorems 2.1-2.3, 5.1); the sheets N041, N045, N056 and `targets/homogeneous-czo-wolff/`. *Seen in part:* Eiderman-Nazarov-Volberg, arXiv:1012.2877 (introduction, which states that the lower bound in terms of
Wolff energy for non-integer s in (1,d) "remains open"); Jaye-Nazarov-Reguera-Tolsa, arXiv:1602.02821 (introduction); Mateu-Tolsa, Proc. London Math. Soc. 2004 (abstract).
*What is known for special sets:* natural (equally distributed) measures on corner Cantor sets, all 0 < s < d: Mateu-Tolsa (densities decreasing with the side length), Tolsa (ratios lambda_n <= tau_0 < 1/2), Eiderman-Volberg (regularized
ratios; also measures giving equal mass to the cubes). For s = d-1 and decreasing densities, Mateu-Tolsa also treat a more general class of Cantor sets (their Theorem 3.1, as quoted by Eiderman-Volberg; not read by us). General measures on uniformly disconnected sets: Reguera-Tolsa, only for s in (d-1,d), where a maximum principle is available. For s in (1,d-1) and general measures nothing beyond
Vihtila's qualitative theorem (positive lower density) was found.
*Searched (21 December 2026):* arXiv listing queries (Riesz transform and Cantor sets, uniformly disconnected, Wolff potentials on Cantor sets, author searches Eiderman and Volberg); web searches for lower bounds of the Riesz transform on
Cantor-type sets for arbitrary measures, and for progress on the Mateu-Prat-Verdera conjecture after 2020.
*Verdict:* Theorems 1 and 2 are NEW AS FAR AS WE CAN TELL (irregular positions, unequal masses, varying branching, all 0 < s < d including s in (1,d-1)). The scheme "contributions of separate generations are almost orthogonal, and each
generation is bounded below" is standard in this subject (Mateu-Tolsa, Tolsa, Eiderman-Volberg). The extremal-point argument is the one behind the maximum principle and is elementary. What we did not find elsewhere is the observation that
large branching makes the interaction between consecutive generations negligible for every s < d (because the gaps n^{-1/d} are much larger than the diameters n^{-1/s} of cells of dimension s), together with the compactness argument that
gives the single-cell bound uniformly in the positions and masses.

## 7. How this bears on the sheets, and what stays open

* N041: the necessity of the Wolff energy condition holds for this class for all s in (0,d), with the dilation 3Q in the cube version. What remains: few children per cell, concentration of the mass on few children, and general measures.
* N045: Theorem 2 gives the asserted unboundedness for these measures, including measures with zero lower density (Example (b)), the case that Vihtila's theorem leaves open.
* N056: the same conclusion under the weaker hypothesis that all homogeneous odd kernels are bounded; here the Riesz kernel alone suffices.
* For integer s = n with 2 <= n <= d-2 the theorem gives unboundedness on Ahlfors regular sets of this type. An unrefereed 2026 preprint (sheet N046) claims this for all n-Ahlfors regular sets that are not uniformly rectifiable; our proof is
  independent of it, and measures that are not Ahlfors regular are covered here as well.

## 8. Steps an auditor should attack hardest

1. Lemma 3: the uniform convergence T_{P^k} -> R nu (the contribution of the cell containing x is removed, and K^eta vanishes on it), and the use of n_k -> infinity.
2. Lemma 4 and Lemma 2: that omega(n) = n^{-1/d} h(n) -> 0 in all three cases, i.e. that the oscillation of T_P on a child is small for n large; this is where s < d enters.
3. The main inequality: the sum over nested pairs, the choice of n_0 after kappa, and that kappa does not depend on n_0.
4. (4.1) and the second part of (2.1): the location of points outside a cell (distance >= 2 diam).
5. (2.2): the bookkeeping of the scales around the side length of Q.
6. Lemma G, case (i), and the summability of eta_k.

## 9. Other targets considered (sixteenth pass)

* N056 for all homogeneous kernels: needs a rigidity theorem for measures reflectionless for the whole class (lemmas ML and BC of `targets/homogeneous-czo-wolff/`); the reflectionless measures of N059 are for radial, not angular, modulations.
* N058: a direct (iii) => (ii) needs control of signed sums over scales by a square function, which the known proofs obtain only through flatness.
* N053: no new idea beyond the self-similar and Moran cases already done.
* N055, N060, N047: already carry verified partial results; the remaining questions need classification of reflectionless measures.
* N049: open already for d = 1 outside p, q <= 2. N037, N046, N050: blocked by the David-Semmes problem in codimension > 1.

## 10. Proposed sheet text (LaTeX)

For N041, Section "Our progress"; for N045 and N056 a sentence pointing to N041. In "Previous results" of N041 the item "uniformly disconnected sets (Reguera--Tolsa)" should read "uniformly disconnected sets, $s\in(d-1,d)$".

```latex
\section{Our progress}
claimed, audit pending --- partial result.

\begin{quote}
\textbf{Partial result; the conjecture remains open.}

A compact set $E\subset\R^d$ has an \emph{$(n_0,c_1)$-branching structure} if it is built from cells such that every cell $P$ with
$\operatorname{diam}P>0$ is the disjoint union of $n=n(P)\ge n_0$ cells (its children) at mutual distances
$\ge c_1n^{-1/d}\operatorname{diam}P$ and with diameters $\le\frac{c_1}2n^{-1/d}\operatorname{diam}P$. A finite measure $\mu$ on $E$
is \emph{$A$-balanced} if each child has mass at most $A\mu(P)/n(P)$.

Let $0<s<d$ (integer or not), $A\ge1$ and $0<c_1\le1$. There is $n_0=n_0(d,s,A,c_1)$ such that the following holds for every
$E$ with an $(n_0,c_1)$-branching structure and every non-atomic $A$-balanced measure $\mu$ on $E$. If $R^s_\mu$ is bounded on
$L^2(\mu)$, then
\[\mathcal W(\mu,P)\le C\|R^s_\mu\|^2\mu(P)\ \text{for every cell }P,\qquad
\mathcal W(\mu,Q)\le C\|R^s_\mu\|^2\mu(3Q)\ \text{for every cube }Q .\]
Consequently $\mu(B(x,r))=o(r^s)$ for $\mu$-a.e.\ $x$, and $\mu=0$ if $\mathcal H^s(\operatorname{supp}\mu)<\infty$.
The range $s\in(1,d-1)$ is included. The class contains measures with zero lower $s$-density and positive finite
$\mathcal H^s$-measure.
\end{quote}

\noindent\emph{Proof in brief.}
\begin{itemize}
\item Write $R^s\mu=\sum_PT_P$, where $T_P(x)$ collects the interaction of $x\in P$ with the other children of $P$. By
antisymmetry $\int_PT_P\,d\mu=0$.
\item Within a cell, a balanced measure has $d$-dimensional growth down to the scale $n^{-1/d}\operatorname{diam}P$ of the gaps.
Since the cells of dimension $s<d$ are much smaller than the gaps, the field $T_P$ is almost constant on the children of $P$,
and $\sum_{P\ne Q}|\langle T_P,T_Q\rangle|\le o(1)\sum_PD(P)^2\mu(P)$ as $n_0\to\infty$, with $D(P)=\mu(P)/(\operatorname{diam}P)^s$.
\item For one cell, $\|T_P\|^2_{L^2(\mu)}\ge\kappa D(P)^2\mu(P)$ with $\kappa$ independent of $n_0$. By compactness, a sequence of
counterexamples with $n\to\infty$ converges to a measure $\nu=g\,dx$ with bounded density and $R^s\nu=0$ on $\operatorname{supp}\nu$.
At a point of $\operatorname{supp}\nu$ where a linear functional is maximal, $R^s\nu$ has a positive component, a contradiction.
\end{itemize}

\noindent\emph{Novelty and credit.} For natural measures on corner Cantor sets such results are due to Mateu--Tolsa, Tolsa
\cite{Tol11} and Eiderman--Volberg \cite{EV11}, for all $s\in(0,d)$. For general measures on uniformly disconnected sets the
result is known for $s\in(d-1,d)$ \cite{RT16}. We found nothing for $s\in(1,d-1)$ that allows irregular positions and unequal
masses. The scheme of almost orthogonal generations is standard. The new observation is that large branching makes consecutive
generations almost orthogonal for every $s<d$.

\noindent\emph{What remains.}
\begin{itemize}
\item Sets with a bounded number of children per cell, and measures that concentrate on few children.
\item The cube form with $\mu(Q)$ in place of $\mu(3Q)$.
\item General measures.
\end{itemize}
```

Last edit: 15:22 PT, Monday 21 December 2026. (An internal checker read Sections 2-5 of the previous version line by line and found no fatal error; the
corrections concerned the examples (separation constants, positions, c_1 small), the wording of Theorem 2 and the location of points in the second part of (2.1); all are incorporated. The rewritten examples
have not been read by anyone else. This does not replace the hostile audit and the blind reconstruction.)
