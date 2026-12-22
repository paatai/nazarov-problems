Curated by Paata Ivanisvili

# Constructor report A: capacity of sublevel sets of logarithmic potentials in the disc (target `disc-capacity-2`, problem N147)

Written 21 December 2026, 22:10-22:50 PT (Pacific time).

**Status: PROVED.** For every potential u = U_mu - M <= 0 on the unit disc with mass at most 1, every delta > 0 and every Borel set E in the disc on which u <= -delta, the capacity of {u <= -c delta} is at least
k (cap E)^c min{1, delta/log(1/cap E)}^{1-c} with an absolute constant k > 0. A two-sided version shows that this is sharp for every pair (delta, cap E) up to a factor depending on c only. This answers the precise form of the question on the sheet
N147 (yes) and also its logarithmically corrected form (Problems 1 and 2 of the project's paper on this question).
Not claimed: anything about length, about intervals, or about good constants.

This replaces the derivation in the sweep report (`catalog/recheck/sweep2_E2.md`, block N147). That derivation used Green energies in the disc of radius 1+R and gave the sharp order only for delta >= delta_0. The proof below uses the logarithmic
equilibrium measure instead. It is shorter and covers all delta > 0. Nothing from the sweep report is used.

---

## 1. Claims (self-contained)

**Setting.** D = {|z| < 1}, T = {|z| = 1}. U_mu(z) = int log|z-w| dmu(w) for a finite positive Borel measure mu with compact support in C. For a probability measure l with compact support I(l) = int int log(1/|z-w|) dl dl in (-oo, +oo].
For compact K, cap K = exp(-inf I(l)), the infimum over probability measures on K; for Borel sets, cap B = sup{cap K : K in B compact}. An *admissible triple* (u, E, delta): u = U_mu - M with mu >= 0, compact support, mu(C) <= 1, M real, u <= 0 on D;
delta > 0; E in D Borel, cap E > 0, u <= -delta on E. A_t = {z in D : u(z) <= -t}. 0 < c < 1. Lambda = log(1/cap E) >= 0. min{1, delta/Lambda} := 1 if Lambda = 0.
For 0 < delta <= Lambda, R_* = R_*(delta, Lambda) is the unique R in (e^{-Lambda}, 1] with R (Lambda - log(1/R)) = delta.

> **Theorem 1.** Let C_0 = log(175/2). For every c in (0,1), every admissible triple and every R with 0 < R <= min{1/2, (1-c) delta}:
> log(1/cap A_{c delta}) <= c Lambda + (1-c) log(1/R) + (R/delta)(Lambda - log(1/R)) + C_0.
>
> **Theorem 2.** There is an absolute constant k > 0 with cap A_{c delta} >= k (cap E)^c min{1, delta/log(1/cap E)}^{1-c} for every c in (0,1) and every admissible triple.
> Consequently: for eps > 0, delta_0 > 0 there is k' = k'(eps, delta_0) > 0 such that cap A_{c delta} >= (cap E)^{c+eps} for all c in (0,1) and all admissible triples with delta >= delta_0 and cap E <= k'.
>
> **Theorem 3.** (a) There is an absolute constant k > 0 such that for every c in (0,1) and every admissible triple with delta <= Lambda: cap A_{c delta} >= k (cap E)^c R_*(delta,Lambda)^{1-c}.
> (b) For every c in (0,1) and all 0 < delta <= Lambda there is an admissible triple (u,E,delta) with log(1/cap E) = Lambda and cap A_{c delta} <= (5/c) (cap E)^c R_*(delta,Lambda)^{1-c}.

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Theorem 1 | [proved], Section 4 |
| Theorem 2 with the consequence (c+eps) | [proved], Section 5 |
| Theorem 3 (a) | [proved], Section 5 |
| Theorem 3 (b) | [proved], Section 6 |
| Optimality of the exponent 1-c for fixed delta; no bound k (cap E)^c for fixed delta | [proved], Section 6 (these two facts were already in the project's paper on N147) |
| The constant in Theorem 2 on explicit families is >= 1 | [numerical], Section 7, not used |

## 3. Preliminaries

**Standard facts** (T. Ransford, *Potential Theory in the Complex Plane*, Cambridge Univ. Press, 1995; numbering from the book as commonly cited).

- (F1) Maximum principle (Thm 2.3.1). Let G be a bounded domain and s subharmonic on G with limsup_{z -> zeta} s(z) <= 0 for every zeta in the boundary of G. Then s <= 0 on G. (It applies to every component of a bounded open set.)
- (F2) Removable singularities (Thm 3.6.1). A subharmonic function on a punctured disc that is bounded above near the centre extends to a subharmonic function on the disc.
- (F3) Non-thinness (Thm 3.8.3). A connected set S with more than one point is non-thin at each point zeta of its closure: u(zeta) = limsup_{z -> zeta, z in S \ {zeta}} u(z) for every u subharmonic near zeta.
- (F4) Potentials (Thms 3.1.2, 3.7.4). For a finite positive measure nu with compact support, U_nu is subharmonic on C, harmonic off supp nu, U_nu(z) = nu(C) log|z| + o(1) as z -> oo, and (1/2 pi) Laplacian(U_nu) = nu in the sense of distributions.
- (F5) Frostman (Thms 3.3.2, 3.3.4). A compact K with cap K > 0 carries a probability measure w ("equilibrium measure") with I(w) = log(1/cap K) =: L, and U^w(z) := int log(1/|z-y|) dw(y) = -U_w(z) satisfies U^w <= L on all of C.
  (Only this inequality is used, not the equality quasi-everywhere on K.)

**Lemma 0.** Let F be a bounded Borel set and nu a probability measure with nu(C \ F) = 0 and I(nu) < oo. Then cap F >= e^{-I(nu)}.

*Proof.* By inner regularity there are compact sets F_1 in F_2 in ... in F with nu(F_n) -> 1. Let nu_n be the restriction of nu to F_n divided by nu(F_n). With b > 0 so large that log(1/|z-y|) >= -b on F x F, monotone convergence applied to
log(1/|z-y|) + b >= 0 gives I(nu_n) -> I(nu). And cap F >= cap F_n >= e^{-I(nu_n)}. QED

**Lemma 1.** Let (u,E,delta) be admissible. Then u(z) <= log^+|z| for all z in C.

*Proof.* u is subharmonic on C, u <= 0 on D. For zeta in T, (F3) with S = D gives u(zeta) = limsup_{z -> zeta, z in D} u(z) <= 0. So u <= 0 on the closed disc.
For 0 < |y| < 1 put V(y) = u(1/y) - log(1/|y|). V is subharmonic on 0 < |y| < 1 (composition with an analytic map; log|y| is harmonic). By (F4), u(z) = mu(C) log|z| - M + o(1) as z -> oo, so V(y) = (mu(C)-1) log(1/|y|) - M + o(1) is bounded
above near y = 0, because mu(C) <= 1. By (F2) V extends to a subharmonic function on |y| < 1. For |y_0| = 1, upper semicontinuity of u gives limsup_{y -> y_0} V(y) <= u(1/y_0) <= 0. By (F1) V <= 0, that is u(z) <= log|z| for |z| > 1. QED

This is the only place where mu(C) <= 1 is used.

**Set-up for Section 4.** Fix c in (0,1), an admissible triple (u,E,delta), and R with 0 < R <= min{1/2, (1-c) delta}. Put
 l := log(1/R) >= log 2, c' := c + R/delta, so c < c' <= 1.
Fix a compact set K in E with cap K > 0, its equilibrium measure w, and L := log(1/cap K) = I(w). Since K is in the closed unit disc, L >= 0. Let B = D(0, 1+R).

## 4. Proof of Theorem 1

**Lemma 2 (two constants).** Suppose L > l. If z in D \ K and U^w(z) >= c' L + (1-c') l, then u(z) <= -c delta.

*Proof.* Put g = L - U^w. By (F5) g >= 0 on C, and g is harmonic on C \ K. If |zeta| = 1+R and y in K, then |zeta - y| >= R (as |y| < 1), so U^w(zeta) <= log(1/R) = l and g(zeta) >= L - l > 0. On the bounded open set B \ K consider the subharmonic function
 s = u - R + delta - delta g/(L-l).
- Let |zeta| = 1+R. g is continuous at zeta, u is upper semicontinuous, and by Lemma 1 u(zeta) <= log(1+R) <= R. So limsup_{z -> zeta} s(z) <= R - R + delta - delta = 0.
- Let zeta in the boundary of K. Then zeta in K in E, so u(zeta) <= -delta, and since g >= 0, limsup_{z -> zeta, z not in K} s(z) <= u(zeta) - R + delta <= -R < 0.
The boundary of every component of B \ K consists of points of these two kinds. By (F1) s <= 0 on B \ K, that is
 u <= R - delta + delta g/(L-l) on B \ K.  (4.1)
If z in D \ K and U^w(z) >= c' L + (1-c') l, then g(z) <= L - c'L - (1-c') l = (1-c')(L-l), and (4.1) gives u(z) <= R - delta + (1-c') delta = R - c' delta = -c delta. QED

**Lemma 3 (truncation).** Suppose T > l is a real number. Let q = min(U^w, T) and S = K u {z in C : U^w(z) >= T}. Then S is a compact subset of B, and there is a probability measure nu with nu(C \ S) = 0, U^nu = q on C and I(nu) <= T. (U^nu := -U_nu.)

*Proof.* The complement of S is {z not in K : U^w(z) < T}. It is open, because U^w is continuous off K. If |z| >= 1+R, then z is not in K and |z-y| >= R for y in K, so U^w(z) <= l < T and z is not in S. Hence S is a compact subset of B.
q is superharmonic on C (minimum of two superharmonic functions) and not identically +oo. Let nu = -(1/2 pi) Laplacian(q), a positive measure. Off S we have q = U^w, which is harmonic there (we are off K). So supp nu is in S; in particular nu is finite with compact
support. The distribution q - U^nu has Laplacian 0, so by Weyl's lemma there is a harmonic function h on C with q = U^nu + h almost everywhere, and then everywhere, because both sides are superharmonic (a superharmonic function is the limit of its area means).
As z -> oo we have q(z) = U^w(z) = -log|z| + o(1) and U^nu(z) = -nu(C) log|z| + o(1). So h(z) = (nu(C) - 1) log|z| + o(1). A harmonic function on C with |h(z)| = O(log|z|) is constant (Liouville), hence nu(C) = 1 and then h = 0.
Finally I(nu) = int U^nu dnu = int q dnu <= T. QED

**Lemma 4 (moving mass into D).** Let d = min{R, 1 - max_{y in K} |y|} > 0. For z with 1 <= |z| < 1+R put h_z = |z| - 1 + d, b_z = (1-h_z) z/|z|, C_z = {z' : |z' - b_z| = h_z/2}, and let t_z be normalized arc length on C_z. Then:
(i) C_z is contained in {|z'| <= 1 - d/2};
(ii) for y in K and z' in C_z: |z' - y| <= (7/2)|z - y|; hence U^w(z') >= U^w(z) - log(7/2);
(iii) for every y in C: int log(1/|z'-y|) dt_z(z') <= log 5 + log(1/|z-y|) (the right side is +oo if y = z).

*Proof.* We have d <= h_z < R + d <= 2R <= 1.
(i) |z'| <= |b_z| + h_z/2 = 1 - h_z/2 <= 1 - d/2.
(ii) z and b_z lie on one ray from 0, so |z - b_z| = |z| - 1 + h_z = 2h_z - d <= 2h_z and |z - z'| <= 5h_z/2. For y in K, |y| <= 1-d, so |z-y| >= |z| - 1 + d = h_z. Hence |z'-y| <= |z-y| + 5h_z/2 <= (7/2)|z-y|. Take logarithms and integrate over w.
(iii) The mean of log|z'-y| over the circle C_z is log max{h_z/2, |y-b_z|}. And |z-y| <= |z-b_z| + |b_z-y| <= 4 (h_z/2) + |b_z-y| <= 5 max{h_z/2, |b_z-y|}. QED

**Proposition 5.** log(1/cap A_{c delta}) <= c' L + (1-c') l + log(7/2) + 2 log 5.

*Proof.* *Case L <= l.* Since E is in A_delta and A_delta is in A_{c delta}, cap A_{c delta} >= cap E >= cap K, so the left side is <= L = c'L + (1-c')L <= c'L + (1-c') l. (Here c' <= 1 is used.)

*Case L > l.* Put T = c'L + (1-c') l + log(7/2). Then T > l. Take S and nu from Lemma 3. Points z of S \ D satisfy 1 <= |z| < 1+R. Let
 F = (S n D) u (union of the circles C_z, z in S \ D).
S \ D is compact and (z,t) -> b_z + (h_z/2)e^{it} is continuous, so the union of the circles is compact, and by Lemma 4(i) it lies in D. So F is a Borel subset of D.

*F is contained in A_{c delta}.* Let z in S n D. If z in K, then u(z) <= -delta <= -c delta. If z is not in K, then U^w(z) >= T >= c'L + (1-c') l, and Lemma 2 gives u(z) <= -c delta. Let z in S \ D and z' in C_z. Then z is not in K, so U^w(z) >= T, and
by Lemma 4(ii) U^w(z') >= T - log(7/2) = c'L + (1-c') l. Since z' in D, either z' in K and u(z') <= -delta, or Lemma 2 gives u(z') <= -c delta.

*The measure.* Put t_z = unit mass at z for z in S n D, and nu' = int t_z dnu(z). This is a probability measure (z -> t_z is Borel, being continuous for the weak topology on S \ D and on S n D) with nu'(C \ F) = 0. By Tonelli's theorem (the kernel is bounded below
on bounded sets) I(nu') = int int J(z_1,z_2) dnu(z_1) dnu(z_2) with J(z_1,z_2) = int int log(1/|x_1-x_2|) dt_{z_1}(x_1) dt_{z_2}(x_2). For fixed x_2, Lemma 4(iii) (or, if z_1 in D, the definition of t_{z_1}) gives
int log(1/|x_1-x_2|) dt_{z_1}(x_1) <= log 5 + log(1/|z_1-x_2|); integrating this over x_2 and using Lemma 4(iii) again, J(z_1,z_2) <= 2 log 5 + log(1/|z_1-z_2|). Hence I(nu') <= I(nu) + 2 log 5 <= T + 2 log 5 < oo.
The set A_{c delta} = intersection over n of {z in D : u(z) < -c delta + 1/n} is Borel. By Lemma 0, cap A_{c delta} >= cap F >= e^{-I(nu')} >= e^{-T-2 log 5}. QED

*Proof of Theorem 1.* Proposition 5 holds for every compact K in E with cap K > 0; l and c' do not depend on K. Let cap K -> cap E, so L -> Lambda. With log(7/2) + 2 log 5 = log(175/2) = C_0,
log(1/cap A_{c delta}) <= c' Lambda + (1-c') l + C_0 = c Lambda + (1-c) l + (R/delta)(Lambda - l) + C_0. QED

## 5. Proof of Theorem 2 and of Theorem 3 (a)

**Theorem 2.** Put Y = max{1, Lambda/delta}, so min{1, delta/Lambda} = 1/Y.
- *Lambda <= 1.* cap A_{c delta} >= cap E = (cap E)^c e^{-(1-c) Lambda} >= e^{-1} (cap E)^c Y^{-(1-c)}.
- *Lambda > 1.* Take R = min{1/2, (1-c) delta, delta/Lambda} in Theorem 1. Then R Lambda/delta <= 1 and -(R/delta) log(1/R) <= 0. Since 1/delta <= Lambda/delta <= Y and 1 <= Y,
  1/R = max{2, 1/((1-c)delta), Lambda/delta} <= (2/(1-c)) Y. As x log(2/x) <= 2/e < 1 for 0 < x <= 1, (1-c) log(1/R) <= 1 + (1-c) log Y. So log(1/cap A_{c delta}) <= c Lambda + (1-c) log Y + 2 + C_0.
So k = e^{-2-C_0} works in both cases. *Consequence.* If delta >= delta_0, then log(1/cap A_{c delta}) <= c Lambda + log^+(Lambda/delta_0) + 2 + C_0, and this is <= (c+eps) Lambda as soon as Lambda >= Lambda_1(eps, delta_0). QED

**Theorem 3 (a).** Let 0 < delta <= Lambda and psi(R) = R (Lambda + log R) on [e^{-Lambda}, 1]. psi' = Lambda + log R + 1 >= 1, psi(e^{-Lambda}) = 0, psi(1) = Lambda >= delta. So R_* in (e^{-Lambda}, 1] exists and is unique, and Lambda - log(1/R_*) = delta/R_* > 0.
- *Case Lambda - log(1/R_*) >= 1/(1-c).* Then R_* = delta/(Lambda - log(1/R_*)) <= (1-c) delta. Take R = min{1/2, R_*} in Theorem 1 (allowed). As R <= R_*, Lambda - log(1/R) <= Lambda - log(1/R_*) = delta/R_*, so (R/delta)(Lambda - log(1/R)) <= R/R_* <= 1.
  As R_* <= 1, R >= R_*/2 and log(1/R) <= log(1/R_*) + log 2. Hence log(1/cap A_{c delta}) <= c Lambda + (1-c) log(1/R_*) + log 2 + 1 + C_0.
- *Case Lambda - log(1/R_*) < 1/(1-c).* Then R_*^{1-c} < e^{-(1-c) Lambda + 1}, and cap A_{c delta} >= cap E = (cap E)^c e^{-(1-c) Lambda} > e^{-1} (cap E)^c R_*^{1-c}.
So k = e^{-1-log 2-C_0} works. QED

(Since log(1/R_*) >= 0, R_* >= delta/Lambda. So Theorem 3(a) contains Theorem 2 for delta <= Lambda.)

## 6. Proof of Theorem 3 (b): the Moebius family

*The potentials.* Let 0 <= a < 1, m = (1-a)/(1+a) in (0,1], phi_a(z) = (z-a)/(1-az), P(a,zeta) = (1-a^2)/|zeta-a|^2 for zeta in T; its maximum over T is (1+a)/(1-a) = 1/m. Let s be normalized arc length on T and
 mu_a = m (unit mass at a) + m (1/m - P(a,.)) s.
mu_a >= 0 and its total mass is m + 1 - m = 1. Let z in D. Then int log|z-zeta| ds(zeta) = 0. For zeta in T, |z-zeta| = |1 - conj(z) zeta|, and zeta -> log|1 - conj(z) zeta| is harmonic near the closed disc, so its Poisson integral at a is log|1 - conj(z) a| = log|1-az|
(a is real). Hence U_{mu_a}(z) = m log|z-a| - m log|1-az| = m log|phi_a(z)| for z in D. So u_a := U_{mu_a} <= 0 on D, and (u_a, E, delta) with E = {z in D : u_a(z) <= -delta} is an admissible triple (M = 0), once we know cap E > 0.

*The capacities.* For 0 < r < 1 the set {z in D : |phi_a(z)| <= r} is the image of the disc |y| <= r under y -> (y+a)/(1+ay). It is a closed disc, symmetric about the real axis, with real end points (a-r)/(1-ar), (a+r)/(1+ar), so its radius, which is its capacity, is
r (1-a^2)/(1-r^2a^2). Put N(r) = (1-a^2)/(1-r^2a^2) in (0,1]. With r = e^{-delta/m}: cap E = r N(r) and cap A_{c delta} = r^c N(r^c).

*N(r^c) <= N(r)/c.* With y = r^2: 1 - y^c >= c(1-y) (concavity of y -> y^c) and y^c >= y, so 1 - y^c a^2 = (1-y^c) + y^c (1-a^2) >= c(1-y) + c y (1-a^2) = c (1 - y a^2).
Hence with N = N(r): cap A_{c delta} <= r^c N/c = (1/c)(rN)^c N^{1-c} = (1/c)(cap E)^c N^{1-c}.  (6.1)

*Choice of a.* Lambda(m) := log(1/cap E) = delta/m + log(1/N). For fixed delta this is a continuous function of m in (0,1], Lambda(1) = delta (a = 0, N = 1), and Lambda(m) >= delta/m -> oo as m -> 0. So for every Lambda >= delta there is m in (0,1] with Lambda(m) = Lambda. Fix it.

*N <= 5 R_*.* Note a = (1-m)/(1+m), so 1-a^2 = 4m/(1+m)^2 <= 4m. Also Lambda - log(1/N) = delta/m > 0, so N in (e^{-Lambda}, 1] and psi(N) = N delta/m.
- If delta/m >= 1: 1 - r^2a^2 >= 1 - e^{-2} > 4/5, so N < 5m and psi(N) < 5 delta. If N > R_*, then psi(N)/N = Lambda + log N >= Lambda + log R_* = delta/R_*, so N <= psi(N) R_*/delta < 5R_*.
- If delta/m < 1: log(1/N) > Lambda - 1, so N < e e^{-Lambda} < e R_*.
With (6.1), cap A_{c delta} <= (5^{1-c}/c) (cap E)^c R_*^{1-c} <= (5/c) (cap E)^c R_*^{1-c}. QED

*Consequences.* Fix delta and let Lambda -> oo. From R_* >= delta/Lambda, log(1/R_*) <= log(Lambda/delta) and R_* <= delta/(Lambda - log(Lambda/delta)) = (1+o(1)) delta/Lambda. So the triples of (b) satisfy cap A_{c delta} <= (C/c)(cap E)^c (delta/Lambda)^{1-c}: in Theorem 2 the exponent 1-c
cannot be decreased for any fixed delta, and no bound cap A_{c delta} >= k (cap E)^c holds for any fixed delta.

## 7. Edge cases and sanity checks

1. mu = 0: u = -M is constant, A_{c delta} = D; the theorems hold trivially. Lambda = 0 (cap E = 1): then A_{c delta} contains E and cap A_{c delta} = 1.
2. mu may have atoms on T or just outside D; Lemma 1 covers this. Example u = log|z-1| - log 2, E = closed disc with centre 1-x and radius x/2, delta = log(4/(3x)): cap A_{c delta}/(cap E)^c > 1, no loss. Theorem 2 gives a smaller lower bound, as it should.
3. Moebius family: (6.1) and Theorem 3(a) agree up to the factor k and 5/c.
4. If delta is so small that log(Lambda/delta) > Lambda, Theorem 2 is weaker than the trivial bound cap A >= cap E; Theorem 3(a) is then of the same order as the trivial bound.
5. Numerical test (evidence only; 2*10^5 random members of the family u = m log|phi_a| with total mass <= 1, all capacities explicit): the difference of the two sides of Theorem 1 without C_0 was never positive; cap A_{c delta}/((cap E)^c min{1, delta/Lambda}^{1-c}) >= 1.000.
   For 10^5 members with total mass 1 the quotient cap A_{c delta}/((cap E)^c R_*^{1-c}) was between 1.0 and 1.07/c.
6. What was used about u: only that u is subharmonic on |z| < 3/2 + small, u <= 0 on D, and u(z) <= |z| - 1 for 1 <= |z| <= 1+R. So Theorem 1 holds for all such u. (Without a condition outside D the statement is false in general, because log(1/cap A) - c Lambda can be as large as (1-c) log(1/dist(E,T)).)

## 8. Match with the sheet

Verbatim question ([BNS, Section 6.2]): "One can also ask a similar question replacing the unit interval by the unit disk. In this case, probably, one should deal with capacity instead of linear measure." The question referred to asks for lower bounds of |{x : u(x) <= -c delta}| for
u subharmonic in C with Riesz measure of mass <= 1, u <= 0 on [0,1], u <= -delta on E; the ideal bound is |E|^c.
- *Answered:* the disc version with capacity, in the precise form of the sheet ("for c in (0,1) and all eps, delta_0 > 0, does delta >= delta_0 and small cap E imply cap A_{c delta} >= (cap E)^{c+eps}?"): **yes** (Theorem 2). Also the "logarithmically corrected version", for all delta > 0, and
  the exact order of the best bound for every pair (delta, cap E) (Theorem 3).
- *On the hypotheses.* u subharmonic in C with compactly supported Riesz measure of mass <= 1 means u = U_mu + (entire harmonic function); as on the sheet and in the paper, u = U_mu - M. (For a general harmonic summand there is no bound of this kind.)
- *Stays open for this sheet:* nothing in the precise form. The interval question with length (N146) is not touched. For fixed c the constants k and 5/c in Theorem 3 are not matched.
- *Consequences for the paper `paper/disc-capacity/main.tex`:* Problem 1 and Problem 2 there are solved (both positively); Problems 3 and 4 are no longer needed. The abstract ("This remains open", "The open case is that of sets E near the unit circle") and the sentences that call Q-delta_0 and
  Q-log open must be changed after the audit.

## 9. Literature

Searched on 21 December 2026 (tool: query: hits): arXiv: sublevel sets AND logarithmic capacity: 2; Remez-type AND capacity: 0; capacity AND sublevel sets AND plurisubharmonic: 5; "capacity of level sets": 2; Green capacity AND level sets: 0; "two-constants theorem": 1; "logarithmic capacity" since
October 2026: 12. zbMATH: Remez-type inequalities capacity: 5; small values of polynomials potentials: 9; two constants theorem capacity: 38. Crossref: 6 queries. MathOverflow: 3 queries, 0 hits. Web: 9 queries (one in Russian). Listings of 11-22 December 2026 (math.CV, CA, AP): nothing.
Read: V. Andrievskii, survey arXiv:math/0601680, Thm 3.1, and J. Approx. Theory 116 (2002), 416-424; D. Lubinsky, Proc. AMS 127 (1999), 529-536; A. Zeriahi, Indiana Univ. Math. J. 50 (2001), 671-703, Prop. 6.3; S. Benelkourchi, B. Jennane, A. Zeriahi, Ark. Mat. 43 (2005), 85-112. All of them bound the capacity
of one small set, or the supremum of the function; none compares two sublevel sets.
- Theorems 1, 2, 3(a): NEW AS FAR AS WE CAN TELL. The ingredients are classical: the two-constants theorem (Nevanlinna), Frostman's theorem, and truncation of an equilibrium potential. The only small new device is Lemma 4.
- Theorem 3(b): the family and the case delta/m >= 1 are in the project's paper (Moebius obstructions); the matching with R_* is new.

## 10. Where an auditor should attack

1. Lemma 2: the boundary values on |z| = 1+R (this uses Lemma 1 and g >= L - l), and the case that parts of K lie close to T.
2. Lemma 3: nu(C) = 1 and U^nu = q (not only up to a constant); S inside B needs T > l.
3. Lemma 4 and Proposition 5: the constants 7/2 and 5, and that every point of F, also a point of C_z that lies in K, belongs to A_{c delta}.
4. Proposition 5, case L <= l, and the role of c' <= 1.
5. Theorem 3(a), second case, and the uniqueness and range of R_*.

## 11. Proposed sheet text (LaTeX)

```latex
\textbf{Answer (verified after audit).} Let $u=U_\mu-M\le0$ on $\mathbb D$ with $\mu\ge0$ compactly supported, $\mu(\mathbb C)\le1$, let $\delta>0$ and $u\le-\delta$ on a Borel set $E\subset\mathbb D$ with
$\operatorname{cap}E>0$; $A_t=\{z\in\mathbb D:u(z)\le-t\}$.

\noindent\textbf{Theorem.} There is an absolute constant $k>0$ such that for all $c\in(0,1)$ and all such $(u,E,\delta)$
\[
\operatorname{cap}A_{c\delta}\ \ge\ k\,(\operatorname{cap}E)^c\,\min\Bigl\{1,\frac{\delta}{\log(1/\operatorname{cap}E)}\Bigr\}^{1-c}.
\]
In particular $\operatorname{cap}A_{c\delta}\ge(\operatorname{cap}E)^{c+\varepsilon}$ if $\delta\ge\delta_0$ and $\operatorname{cap}E\le k'(\varepsilon,\delta_0)$. For $\delta\le\Lambda=\log(1/\operatorname{cap}E)$ the infimum of $\operatorname{cap}A_{c\delta}$ over all admissible
$u,E$ with given $\delta$ and $\Lambda$ is comparable, with constants depending only on $c$, to $e^{-c\Lambda}R_*^{1-c}$, where $R_*(\Lambda-\log(1/R_*))=\delta$.

\noindent\emph{Proof in brief.} By the mass bound $u\le\log^+|z|$, so $u\le R$ on $|z|<1+R$. Let $K\subset E$ be compact with equilibrium potential $U$ ($\le L=\log(1/\operatorname{cap}K)$ everywhere, $\le\log(1/R)$ on $|z|=1+R$). The two-constants theorem gives
$u\le R-\delta+\delta\,(L-U)/(L-\log\frac1R)$. So $A_{c\delta}$ contains the part in $\mathbb D$ of $\{U\ge T\}$, $T=c'L+(1-c')\log\frac1R$, $c'=c+R/\delta$. The Riesz measure of $\min(U,T)$ is a probability measure on $K\cup\{U\ge T\}$ with energy at most $T$. Its part outside
$\mathbb D$ is moved into $\mathbb D$ at the cost of an additive constant in $U$ and in the energy. This gives $\log(1/\operatorname{cap}A_{c\delta})\le c'L+(1-c')\log\frac1R+C$; choose $R\approx\delta/L$. Sharpness: $u=m\log|\varphi_a|$ with $m=\frac{1-|a|}{1+|a|}$.
```

## 12. Errata after the audit (21 December 2026; wording, credits and one remark; no proof is changed)

The hostile audit (`audit_hostile_A.md`) and the blind reconstruction (`blind_reconstruction_A.md`) found Theorems 1-3 correct as stated. The following texts replace or complete the places named in them.

**F1 (Status paragraph and Section 8: "sharp / the exact order for every pair (delta, cap E)").** Read: with R_*(delta, Lambda) in place of delta/log(1/cap E) the bound has the exact order for every pair with delta <= log(1/cap E), up to factors that depend only on c. For tiny delta
R_* is much larger than delta/Lambda, and for delta > Lambda Theorem 2 is true but not sharp.

**F2 (Section 7, item 4, last clause).** Delete "Theorem 3(a) is then of the same order as the trivial bound". With R_* = e^{-Lambda+s}, s e^s = delta e^{Lambda}, the two bounds are of the same order exactly when delta <= C e^{-Lambda}. For delta = Lambda e^{-Lambda}/2 the quotient e^{(1-c)s} is unbounded.

**F3 (Section 9, literature).** Add: one level, upper bounds: Cuyt-Driver-Lubinsky, Proc. AMS 124 (1996), 2123-2136, DOI 10.1090/S0002-9939-96-03293-5; Lubinsky, Proc. AMS 127 (1999), Theorem 1.1; Guedj-Zeriahi, J. Geom. Anal. 15 (2005), Proposition 4.8. Remez-type inequalities for potentials: Erdelyi-Li-Saff,
SIAM J. Math. Anal. 25 (1994), 365-383; Andrievskii, Constr. Approx. 22 (2005), 297-308. Two-constants theorem in terms of capacity: Garnett-Marshall, *Harmonic Measure* (2005), Theorem III.9.1; Malinnikova, Proc. Edinb. Math. Soc. 47 (2004), Theorem 2.1. Two levels, capacity relative to a domain: Kolodziej (2005);
Benelkourchi-Guedj-Zeriahi, Corollary 2.5. The first half of the proof (a two-constants estimate with the bound for u on a circle whose radius is chosen by log(1/cap)) is the same as in the project's paper on the interval (`paper/sublevel-logarithmic-potentials`, Section 3).

**F4 (Section 11).** The proposed text is replaced by the text on the sheet N147 (convention for cap E = 1, the case L <= log(1/R), the choice of R, and the negative facts are added there; the displayed question of the old sheet, without a condition on delta, has a negative answer).

**F5 (Section 8, consequences for the paper `paper/disc-capacity/main.tex`).** The complete list of places is in Section 9 of `audit_hostile_A.md`. Two sentences there are false, not only outdated: "The mass near E must enter any proof" (line 498) and "A proof ... has to interpolate" (line 508).

**Complement (blind reconstruction, Section 6, checked by the auditor).** If c delta >= R_*, the factor 1/c in Theorem 3(b) can be replaced by an absolute constant. In the notation of Section 6: m <= 1-a^2 <= N <= 5R_* <= 5 c delta, so 1 - r^{2c}a^2 >= 1 - e^{-2/5} > 1/4 and cap A_{c delta} <= 4 (cap E)^c N^{1-c}.
