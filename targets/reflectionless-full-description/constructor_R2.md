Curated by Paata Ivanisvili

# The reflectionless measures on the line: a complete parametrization by ordered masses (N060, question 2)

Problem N060. Constructor R, second report, 29-30 December 2026. Independent of the first report (`constructor_R.md`, non-product examples).

**Status: COMPLETE for product measures, PARTIAL for N060.** Proved: the k-reflectionless measures on the line, k(t) = sign(t)|t|^{-beta}, 0 < beta < 1, are exactly the single atoms and, for every "mass structure" S of infinite mass (which masses are atoms, in which order, and how much non-atomic mass lies between them), one measure nu_S up to increasing affine maps. Every S occurs, S is arbitrary, and nothing else is free. By Theorem A of the paper this describes all reflectionless measures for the s-Riesz transform, s in (d-1,d), that are invariant under the translations parallel to a hyperplane. It settles the uniqueness and existence questions that the sheet lists as open for product measures: two-sided sequences that are not light, half-lines without two leading atoms, whole-line measures with accumulating atoms or a non-atomic part. NOT claimed: a description of the measures that are not products (by the first report there are many).

## 1. Claims

"The paper" is `paper/reflectionless-products/main.tex`, version 18. [A], [A2], [A3] are `targets/reflectionless-growth-3/constructor_A.md`, `constructor_A2.md`, `constructor_A3.md` (sheet items (30)-(32)). Measures are positive, Borel and locally finite; k-reflectionless is defined on the sheet and includes restricted growth, int (1+|t|)^{-1-beta}dnu < infinity.

**Definition (mass structure).** Let nu have infinite mass. Its *type* is R if nu((-inf,x]) < inf for all x, L if nu([x,inf)) < inf for all x, and Z otherwise. The label interval is I = (0,inf), (-inf,0), R, respectively. A *quantile function* of nu is a nondecreasing left-continuous Q : I -> R with Q_#m_1 = nu; it is unique for the types R and L, and unique up to a translation of the labels for the type Z. The *mass structure* S(nu) is the family of the intervals (s,s'], one for each atom x, where [s,s'] is the closure of {Q = x}; s'-s is the mass of the atom. It is a family of pairwise disjoint bounded intervals of I; for the type Z it is defined modulo translations of R.

Two measures of the same type have the same mass structure if and only if one is the image of the other under a nondecreasing map that merges no masses. All families S occur as mass structures (of locally finite measures).

**Theorem B.** (a) A k-reflectionless measure nu != 0 of finite mass is c delta_p. If it has infinite mass and type R (L), its support is bounded below (above).
(b) For each type and every family S of pairwise disjoint bounded intervals (s,s'] of the label interval there is exactly one k-reflectionless measure nu_S of this type with mass structure S, up to the maps x -> p+bx, p in R, b > 0.
So the k-reflectionless measures are: 0, the c delta_p, and the images of the nu_S under increasing affine maps, one family for each datum (type, S), and every datum occurs.

**Corollary 1.** Let d >= 2, d-1 < s < d, beta = s-d+1. The nonzero reflectionless measures for the s-Riesz transform in R^d (diffuse, restricted growth) that are invariant under all translations parallel to some hyperplane are, up to rigid motions, exactly the measures m_{d-1} x nu with nu as in Theorem B.

**Corollary 2.** If S (type Z) is invariant under a translation of the labels by tau > 0, then nu_S is periodic: nu_S(E+P) = nu_S(E) for some P > 0, with mass tau per period.

**Theorem C (a priori positions and compactness).** Let nu have mass structure S and an atom at 0, and let n(s) be the mass between the atom and the label s, both included, on the side of s (Section 5). There are constants C >= 1 and 0 < kappa < 1+beta depending only on beta such that for all labels s, s' outside the atom with |Q(s)| >= |Q(s')|
C^{-1} n(s)/n(s') <= (|Q(s)|/|Q(s')|)^{1+beta}  and  (|Q(s)|/|Q(s')|)^kappa <= C n(s)/n(s').
If S is of type Z and nu_n are k-reflectionless with the label intervals (-m_n,infinity), m_n -> infinity, and the mass structures {J in S : J contained in (-m_n,infinity)}, suitably normalized, then a subsequence converges to a k-reflectionless measure with the mass structure S (Proposition 5; a more general form is in Section 5b).

**Overview of the proof.** (i) Compare the averages of the constant field over two sets A < B: the repulsion between them equals the compression from outside. This gives two inequalities with constants depending only on beta (Lemma 2), hence Theorem C, hence existence for the type Z. (ii) On a half-line, put a finite block of nu into a harmonic trap instead of its true exterior. The monotone map from nu to the trap configuration is convex (sheet (30)). The momentum balance of the masses up to a label is monotone under convex maps (Lemma 9), so the two configurations differ by at most the strength of the trap, which tends to 0 as the block grows. The trap configuration depends only on S: uniqueness. (iii) A two-sided nu is the image under a convex map T of a half-line measure (remove the left exterior), and in the limit of a fixed two-sided measure. If the slopes of T at -infinity and +infinity were different, then seen from far right the left side would exert a different force in the two measures; this forces the far masses on each side to be negligible for the other side, which contradicts Lemma 2 at a place where the right side ends and the left side begins (Theorem 12).

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Lemmas 1-3 (averages; two universal inequalities; scale function), Corollary 4 | [proved] |
| Theorem C ((3) in Section 5 with Lemma 3; Proposition 5) | [proved] |
| Lemma 6 (squeezing) | [A3], Lemma 2 and its proof |
| Lemma 7 (relaxation of the left exterior and of a wall force) | [proved]; uses [A], Lemma 6 and [A2], Lemma 1 |
| Lemma 8 (the field at the end point of the support), Lemma 9 | [proved] |
| Proposition 10 (uniqueness, type R, every S) | [proved] |
| Proposition 11 (comparison of a two-sided measure with half-line measures) | [proved] |
| Theorem 12 (rigidity of convex rearrangements, type Z) | [proved] |
| Theorem B, Corollaries 1, 2 | [proved]; existence for the type R is [A3], Theorem 3 |
| Values of the constants in Lemma 2, uniqueness for random weights, Lemma 7 (Section 11) | [numerical], not used |

All proofs are new and have not been checked by anyone else.

## 3. Notation and facts used

W_nu(x) = int [k(x-t)-k(-t)1_{|t|>1}] dnu(t) at the points x where int_{|t-x|<1}|x-t|^{-beta}dnu(t) < infinity (self-interaction excluded, k(0) = 0). avg_A f = nu(A)^{-1} int_A f dnu. For disjoint sets A, B let I(A,B) = int int_{A x B}|x-x'|^{-beta}dnu(x)dnu(x'). "Affine map" always means x -> p+bx with b > 0; such maps preserve k-reflectionlessness (paper, Remark rem:dilation).

(F1) [paper, Theorem F] A nonzero finite k-reflectionless measure is a single atom.
(F2) [Corollary cor:H1all] For k-reflectionless nu, int int_{J x J}|k(x-t)|dnu dnu < infinity for every bounded interval J.
(F3) [Lemma lem:pointwise] If nu satisfies the conclusion of (F2) and has restricted growth, it is k-reflectionless if and only if W_nu is constant nu-almost everywhere; the constant is called c or c_nu.
(F4) [Lemma lem:vague] If nu_n are k-reflectionless, nu_n -> nu vaguely and sup_n int_{|t|>T}|t|^{-1-beta}dnu_n -> 0 as T -> infinity, then nu is k-reflectionless.
(F5) [Theorems thm:IPs, thm:noSC, Corollary cor:Ms, Theorem thm:Ts(iii)] Atoms of a k-reflectionless nu are isolated points of supp nu; its non-atomic part is absolutely continuous; every bounded gap of the support has an atom at an end point; if supp nu = R, then nu = b m_1.
(F6) [Section 19.1, Lemma lem:goodwindow] A point e is *good* for nu if nu([e-h,e+h]) <= Mh for small h; Lebesgue-almost every point is good. If a < b are good, W^{(a,b]}(x), the integral over t outside (a,b] completed by the normalization, is continuous on [a,b].
(F7) [Proposition prop:windowdiscrete] Let nu be k-reflectionless, not a single atom, Omega = (a,b] with good a, b, m = nu(Omega) > 0. For a partition of (0,m) into intervals of lengths c_1,...,c_K (in this order) there is a unique minimizer q_1 < ... < q_K in [a,b] of the discrete window energy. With f_i = sum_{l != i}c_l k(q_i-q_l)+W^Omega(q_i): f_i = c_nu if a < q_i < b, f_1 <= c_nu if q_1 = a, f_K >= c_nu if q_K = b. If the first n atoms of nu in Omega (in some enumeration) are cells of the n-th partition and the largest length of the other cells tends to 0, then, as n -> infinity, the position function of the minimizers converges in L^1(0,m) to the quantile function of nu|_Omega, sum c_i delta_{q_i} -> nu|_Omega weakly, and the particle that carries a given atom converges to it.
(F8) [A3, Theorem 3] Every mass structure of type R is the mass structure of a k-reflectionless measure.
(F9) [A, Lemma 3] For weights w_0,...,w_n > 0 and theta > 0 there is exactly one configuration G_0 < ... < G_n up to translation with F_i-F_{i'} = theta(G_i-G_{i'}), F_i = sum_{j != i}w_j k(G_i-G_j) (the *theta-equilibrium*); for different theta they are dilates of each other.

## 4. Two universal inequalities

Let nu be k-reflectionless, nu != 0 and not a single atom. A point o is a *center* of nu if nu((o-e,o]) > 0 and nu([o,o+e)) > 0 for every e > 0. Atoms are centers, and nu-almost every point is one: a point of supp nu that is not a center is not an atom and is an end point of a component of R \ supp nu, and there are countably many such points. In this section 0 is a center. For y > 0 put
N^+(y) = nu([0,y]), N^-(y) = nu([-y,0]), N(y) = nu([-y,y]), a(y) = int_{|t|>y}|t|^{-1-beta}dnu(t);
these functions are right-continuous. d = dist(0, supp nu \ {0}) >= 0. Constants C_i, c_i depend only on beta.

**Lemma 1.** Let A < B be disjoint bounded intervals of positive measure and M the set of the points between them. Then
(1/nu(A)+1/nu(B)) I(A,B) + int_M [avg_{x in B}(x-t)^{-beta} + avg_{x in A}(t-x)^{-beta}] dnu(t)
 = int_{t right of B} [avg_{x in B}(t-x)^{-beta} - avg_{x in A}(t-x)^{-beta}] dnu(t) + int_{t left of A} [avg_{x in A}(x-t)^{-beta} - avg_{x in B}(x-t)^{-beta}] dnu(t).   (1)
All integrands are >= 0. (In words: the repulsion between A and B equals the compression from outside.)

Proof. By (F2), (F3), W_nu(x)-W_nu(x') = int [k(x-t)-k(x'-t)]dnu(t) = 0 for almost all x in B, x' in A. Average over B and A. The double integrals converge absolutely: over t in a bounded interval by (F2), and for large |t| because |k(x-t)-k(x'-t)| <= C|t|^{-1-beta}. As k is odd, int int_{A x A}k(x-t) = int int_{B x B}k(x-t) = 0. The remaining terms are (1). QED

**Lemma 2.** There are C_1, C_2, c_2 > 0 depending only on beta such that for all y > 0:
(a) if nu([y/2,y]) > 0 or y in supp nu, then a(y) <= C_1 N^+(y) y^{-1-beta}; if nu([-y,-y/2]) > 0 or -y in supp nu, then a(y) <= C_1 N^-(y) y^{-1-beta};
(b) there are y_1, y_2 in (y,2y) such that (1/nu(A)+1/nu(B)) I(A,B) <= C_2 y a(y) for every partition of [-y_2,y_1] into two intervals A < B of positive measure;
(c) if y >= d, then a(y) >= c_2 N(y) y^{-1-beta}.

Proof. (a) By symmetry we prove the first statement, first for nu([y/2,y]) > 0. Let Phi(v) = int_{[0,v)}(v-t)^{-beta}dnu(t) and Psi(u) = int_{(u,y]}(t-u)^{-beta}dnu(t). By Fubini's theorem the integrals of Phi and Psi over (0,y) are at most y^{1-beta}(1-beta)^{-1}N^+(y). So there are u in (y/8,y/4) and v in (3y/8,y/2) with Psi(u), Phi(v) <= 8(1-beta)^{-1}N^+(y)y^{-beta}. Apply (1) to A = [0,u] and B = [v,y]; nu(A) > 0 because 0 is a center. The left side of (1) is
avg_{x in B} int_{[0,v)}(x-t)^{-beta}dnu(t) + avg_{x in A} int_{(u,y]}(t-x)^{-beta}dnu(t) <= Phi(v)+Psi(u).
On the right side, for t > y the integrand is at least (t-v)^{-beta}-(t-u)^{-beta} >= beta(v-u)t^{-1-beta}, and for t < -y at least (u+|t|)^{-beta}-(v+|t|)^{-beta} >= beta(v-u)(2|t|)^{-1-beta}; the points of [-y,0) contribute nonnegative terms. As v-u >= y/8, the right side is at least beta 2^{-4-beta} y a(y). This gives (a) with C_1 = 2^{8+beta}/(beta(1-beta)). If y in supp nu, apply this to y' = (1+1/n)y and let n -> infinity.
(b) By Fubini's theorem int_y^{2y}dy_1 int_{(y_1,8y]}(t-y_1)^{-beta}dnu(t) <= (8y)^{1-beta}(1-beta)^{-1}nu((y,8y]) and nu((y,8y]) <= (8y)^{1+beta}a(y). So there is y_1 in (y,2y) with int_{(y_1,8y]}(t-y_1)^{-beta}dnu <= C y a(y); choose y_2 in the same way on the left. For a partition A < B of [-y_2,y_1] nothing lies between A and B, and the left side of the claim is the right side of (1). There, for y_1 < t <= 8y the integrand is at most (t-y_1)^{-beta}, and for t > 8y at most (t-y_1)^{-beta}-(t+y_2)^{-beta} <= 4 beta y (3t/4)^{-1-beta}; the left side is symmetric.
(c) Let first nu([-y,y] \ {0}) > 0, say nu((0,y]) > 0 (the other case is symmetric). In (b) take A = [-y_2,0], B = (0,y_1]. As I(A,B) >= (4y)^{-beta}nu(A)nu(B), (4y)^{-beta}N(y) <= (4y)^{-beta}(nu(A)+nu(B)) <= C_2 y a(y). The remaining case is y = d > 0; let y' decrease to d. QED

**Lemma 3 (scale function).** Let Lam(R) = int min(1,(R/|t|)^{1+beta}) dnu(t), R > 0. Then
(a) Lam(R) = N(R)+R^{1+beta}a(R); Lam is continuous and nondecreasing, and Lam(rho R) <= rho^{1+beta}Lam(R) for rho >= 1;
(b) Lam(rho R) >= rho^kappa Lam(R) for R >= d, R > 0, rho >= 1, with kappa = (1+beta)c_2/(1+c_2) in (0,1+beta);
(c) for x in supp nu, x != 0, let N^*(x) = N^+(x) if x > 0 and N^-(|x|) if x < 0. Then N^*(x) <= Lam(|x|) <= C_3 N^*(x), C_3 = (1+1/c_2)C_1;
(d) for almost every R, R (d/dR) log(R^{-1-beta}Lam(R)) = -(1+beta)N(R)/Lam(R).

Proof. (a) is clear. By Tonelli's theorem Lam(R_2)-Lam(R_1) = int_{R_1}^{R_2}(1+beta)R^beta a(R)dR, so R Lam'(R) = (1+beta)R^{1+beta}a(R) = (1+beta)(Lam(R)-N(R)) almost everywhere; this is (d). By Lemma 2(c), N(R) <= c_2^{-1}R^{1+beta}a(R) for R >= d, so
Lam(R) <= (1+1/c_2) R^{1+beta} a(R),   (2)
and R Lam' >= kappa Lam, which gives (b). In (c), |x| >= d, and (2) and Lemma 2(a) give the upper bound; the lower bound is N^* <= N <= Lam. QED

By (c), N^-(y) <= C_3 N^+(y) at every point y > 0 of the support: seen from any center, the masses on the two sides are balanced at the scale of every point of the support.

**Corollary 4 (Theorem B(a)).** If nu has infinite mass and nu((-infinity,x]) < infinity for all x, then supp nu is bounded below.

Proof. Choose a center and translate it to 0. If -y in supp nu for arbitrarily large y, then N(y) <= Lam(y) <= C_3 N^-(y) <= C_3 nu((-infinity,0]) for these y, but N(y) -> infinity. The finite case is (F1). QED

## 5. Compactness (Theorem C)

Let S be a mass structure of type Z, S not empty. We translate the labels so that 0 is an interior point of an element J_0 = (-w',w''] of S; w_0 = w'+w''. For s > w'' let n(s) = w'+s^#, where s^# is the right end point of the element of S that contains s, and s^# = s if there is none. For s <= -w' let n(s) = w''-s_b, where s_b is the left end point of the element that contains s, and s_b = s if there is none. So n depends only on S, n >= w_0, and n(s) -> infinity as |s| -> infinity. If nu has the mass structure S, or {J in S : J contained in (-m,infinity)} on the label interval (-m,infinity) with -m not interior to an element of S, and Q = 0 on J_0, then by the definition of Q (and since all atoms are isolated points of the support, (F5): if s is the left end point of an element (s,s'] of S, then Q(s) < Q(s')) Q(s) != 0 and N^*(Q(s)) = n(s) for every label s outside J_0.

**Proposition 5.** Let m_n -> infinity (m_n = infinity is allowed), -m_n not interior to an element of S, and let nu_n be k-reflectionless with the label interval I_n = (-m_n,infinity) and the mass structure {J in S : J contained in I_n}. Suppose that the quantile functions satisfy Q_n = 0 on J_0 and Q_n(s_1) = 1 for a fixed label s_1 > w''. Then:
(a) c_0 <= |Q_n(s)| <= C_0 n(s)^{1/kappa} for all n and all s in I_n \ J_0, where c_0, C_0 > 0 depend only on beta, w_0 and n(s_1);
(b) sup_n int_{|t|>R}|t|^{-1-beta}dnu_n(t) -> 0 as R -> infinity;
(c) a subsequence of Q_n converges almost everywhere on R to the quantile function of a k-reflectionless measure of type Z with the mass structure S.

Proof. 0 is a center of nu_n. Let Lam_n, N_n, a_n, d_n be the quantities of Section 4. By Lemma 3(c),
n(s) <= Lam_n(|Q_n(s)|) <= C_3 n(s) for all s in I_n \ J_0;   (3)
in particular n(s_1) <= Lam_n(1) <= C_3 n(s_1), and d_n <= 1.
(a) If |Q_n(s)| >= 1, Lemma 3(b) gives |Q_n(s)|^kappa <= Lam_n(|Q_n(s)|)/Lam_n(1) <= C_3 n(s)/n(s_1); if |Q_n(s)| < 1, it gives |Q_n(s)|^{-kappa} <= Lam_n(1)/Lam_n(|Q_n(s)|) <= C_3 n(s_1)/w_0.
(b) h_n(R) = R^{-1-beta}Lam_n(R) is nonincreasing, a_n <= h_n and h_n(1) <= C_3 n(s_1). Let s >= s_1 and y = Q_n(s) >= 1. For y <= R <= 2y, N_n(R) >= n(s) >= Lam_n(y)/C_3 >= 2^{-1-beta}Lam_n(R)/C_3. So Lemma 3(d) gives h_n(2y) <= 2^{-c}h_n(y) with c = (1+beta)2^{-1-beta}/C_3. Choose s_1 < s_2 < ... with n(s_{j+1}) >= 2^{1+beta}C_3 n(s_j). By Lemma 3(a) and (3), (Q_n(s_{j+1})/Q_n(s_j))^{1+beta} >= Lam_n(Q_n(s_{j+1}))/Lam_n(Q_n(s_j)) >= 2^{1+beta}; so the intervals [Q_n(s_j),2Q_n(s_j)] do not overlap, and h_n(R) <= 2^{-cK}C_3 n(s_1) for R >= 2C_0 n(s_K)^{1/kappa} and all n. This is (b).
(c) By (a) and Helly's theorem a subsequence of Q_n converges off a countable set to a finite nondecreasing function Q on R, which we make left-continuous. By (3) and Lemma 3(a), n(s) <= C_3 n(s_1) max(1,|Q_n(s)|)^{1+beta}. So for every A the sets {|Q_n| <= A} lie in one bounded set of labels, nu_n -> nu := Q_#m_1 vaguely by dominated convergence, nu is locally finite, and it has infinite mass on both sides because Q is finite on R. By (b) and (F4), nu is k-reflectionless.
*Mass structure.* If J in S, then J is contained in I_n for large n, so Q_n and hence Q is constant on J. Conversely, let Q = x on an open interval (s_a,s_b), and suppose that this interval is not contained in an element of S. Then it contains a point s_0 that is not interior to an element of S (otherwise the connected set (s_a,s_b) would be covered by the disjoint open interiors, hence contained in one of them). Choose labels s_a < s_- < s_0 < s_+ < s_b at which Q_n converges, so r_n = Q_n(s_+)-Q_n(s_-) -> 0. Let Y = 1+2|x|, let y_1, y_2 in (Y,2Y) be given by Lemma 2(b) for nu_n and y = Y, and A = [-y_2,Q_n(s_0)], B = (Q_n(s_0),y_1]. As s_0 is not interior to an element of S, the labels s with Q_n(s) <= Q_n(s_0) are those with s <= s_0. For large n therefore I(A,B) >= (s_0-s_-)(s_+-s_0)r_n^{-beta} -> infinity. But by Lemma 2(b), I(A,B) <= N_n(2Y)C_2 Y a_n(Y), which is bounded by (3) and Lemma 3(a). This is a contradiction. So the maximal intervals of constancy of Q of positive length are the elements of S. QED

*The inequalities in Theorem C.* If nu has the mass structure S and an atom at 0, (3) holds for its quantile function by Lemma 3(c). For |Q(s)| >= |Q(s')|, Lemma 3(a) gives (|Q(s)|/|Q(s')|)^{1+beta} >= Lam(|Q(s)|)/Lam(|Q(s')|) >= n(s)/(C_3n(s')), and Lemma 3(b) gives (|Q(s)|/|Q(s')|)^kappa <= C_3n(s)/n(s'). (The same proof works for the types R and L.)

*Existence for the type Z.* If S is empty, take m_1. Otherwise choose labels -m_n -> -infinity that are not interior to elements of S. By (F8), applied on the label interval (-m_n,infinity) instead of (0,infinity), there are k-reflectionless measures nu_n as in Proposition 5 (a translation and a dilation give Q_n = 0 on J_0 and Q_n(s_1) = 1). The limit in (c) is a k-reflectionless measure of type Z with the mass structure S.

## 5b. A more general form of Proposition 5 (added after the audit; proof of the auditor)

**Proposition 5'.** Let I_n be label intervals, I_n -> I = R or I_n = I = (0,infinity), and let S_n, S be families of pairwise disjoint bounded intervals of I_n, I. Let nu_n be k-reflectionless with label interval I_n, mass structure S_n and quantile function Q_n. Assume: (i) every (s,s'] in S is the limit of elements (s_n,s_n'] of S_n (the end points converge); (ii) every label of I that is not interior to an element of S is the limit of labels that are not interior to elements of S_n; (iii) Q_n = 0 on elements J_0^n -> J_0 in S, and Q_n(s_1) = 1 for a fixed label s_1 to the right of J_0. Then a subsequence of Q_n converges almost everywhere to the quantile function of a k-reflectionless measure with the mass structure S.

Proof. Let n_n(s) be the function n(s) of S_n. Then n_n(s) >= |s-s_0|-C for a point s_0 of J_0, and n_n(s) <= C(s) for all n: by (ii) there are labels on both sides of s that are not interior to elements of S_n and stay bounded (for I = (0,infinity) the left end point 0 serves as well). So (3), with n_n for n, gives (a) with a bound C(s) that depends on s; in (b) choose s_{j+1} with n_n(s_{j+1}) >= 2^{1+beta}C_3C(s_j) for all n; in (c), for a label s_0 that is not interior to an element of S, cut at labels s_0^n -> s_0 that are not interior to elements of S_n. The rest of the proof of Proposition 5 is unchanged. QED

*Second proof of (F8).* Let S be of type R and not empty. Let S_n consist of all cells of a locally finite partition of (0,infinity) that contains the first n elements of S and otherwise only cells of length <= 1/n. By [A], Theorem 1(a), there are discrete k-reflectionless nu_n with these mass structures; (i)-(iii) hold after a translation and a dilation, and the limit has the mass structure S. For S empty take t_+^{beta/2}dt. So existence for the type R needs only the discrete case (sheet item (30)).

## 6. Two lemmas on finite blocks

A *block* is a configuration z_0 < ... < z_n, n >= 1, with weights w_0, ..., w_n > 0 and gaps g_i = z_{i+1}-z_i. A *right exterior* is a measure rho != 0 on [z_n+delta,infinity), delta > 0; a *left exterior* is a measure lam on (-infinity,z_0) with lam((z_0-h,z_0)) <= Mh for small h; both satisfy int(1+|t|)^{-1-beta} < infinity. With exterior e = rho or e = rho+lam,
F_i-F_{i'} = sum_j w_j[k(z_i-z_j)-k(z_{i'}-z_j)] + int [k(z_i-t)-k(z_{i'}-t)]de(t).

**Lemma 6 (squeezing).** Let F_{i+1} = F_i for 0 <= i < n, with a right exterior and no left exterior, and let G_0 < ... < G_n be a theta-equilibrium of the same weights, theta > 0. Then (G_{i+1}-G_i)/(z_{i+1}-z_i) is nondecreasing in i.

Proof. This is what the proof of [A3], Lemma 2 (which follows [A], Proposition 8) shows: there is a curve g(theta), theta >= 0, of gap vectors with g(0) the gaps of z, F_{i+1}-F_i = theta g_i, d log g_{n-1}/d theta >= ... >= d log g_0/d theta ([A], (8)), and theta^{1/(1+beta)}g(theta) tends to the gaps of the 1-equilibrium. So log(g_{i+1}/g_i) is nondecreasing in theta. (For n = 1 there is nothing to prove.) QED

**Lemma 7 (relaxation).** Let F_{i+1} = F_i for 1 <= i < n and F_1-F_0 = e_0 >= 0, with a right exterior rho and a left exterior lam (lam = 0 is allowed). Then there is a block y_0 < ... < y_n = z_n with the same weights such that, with the right exterior rho and no left exterior, F_{i+1} = F_i for all 0 <= i < n, and (y_{i+1}-y_i)/(z_{i+1}-z_i) is at least 1 and nonincreasing in i.

Proof. For sigma >= 0 we look for blocks with the last point z_n, the right exterior rho, and the left exterior lam_sigma obtained from lam by the dilation t -> z_0(sigma)-e^sigma(z_0(0)-t), where z_0(sigma) is the first point of the block, such that g(0) are the given gaps and
F_{i+1}-F_i = 0 for 1 <= i < n,  F_1-F_0 = e^{-beta sigma}e_0.   (4)
*The derivative.* Let A_i(t) be the mean of beta(1+beta)|t-x|^{-2-beta} over x in (z_i,z_{i+1}), and
Q_{il} = g_l( sum_{l<j<=n}w_jA_i(z_j) + int A_i drho ) for l > i,  Q_{il} = g_l( sum_{j<=l}w_jA_i(z_j) + int A_i dlam_sigma ) for l < i,
R_i = int A_i(t)(t-z_n)drho(t) > 0,  L_i = int A_i(t)(z_0-t)dlam_sigma(t) >= 0
(j != i,i+1 in the sums automatically). If the gaps move with g'_l = g_l phi_l and sigma with speed 1, then
(F_{i+1}-F_i)' = -g_i{ sum_{l != i}Q_{il}(phi_i-phi_l)+(L_i+R_i)phi_i-L_i } - beta(F_{i+1}-F_i)phi_i.   (5)
The terms of the particles are [A], Lemma 6(ii), those of rho are computed in the proof of [A3], Lemma 2. For a point t of the left exterior let p = k(z_{i+1}-t)-k(z_i-t) and b(s) = beta s^{-1-beta}, s > 0, so b(z_i-t)-b(z_{i+1}-t) = g_iA_i(t) and b(s)s = beta s^{-beta}. As (z_0-t)' = z_0-t, we have (z_i-t)' = sum_{l<i}g_lphi_l+(z_0-t) and
p' = b(z_i-t)(z_i-t)'-b(z_{i+1}-t)[(z_i-t)'+g_iphi_i] = g_iA_i(t)[ sum_{l<i}g_lphi_l+(z_0-t) ]-b(z_{i+1}-t)g_iphi_i,
b(z_{i+1}-t)g_i = g_iA_i(t)(z_i-t)+beta p,  z_i-t = sum_{l<i}g_l+(z_0-t),
so p' = g_iA_i(t)[ sum_{l<i}g_l(phi_l-phi_i)+(z_0-t)(1-phi_i) ]-beta p phi_i, which is the contribution in (5). The integrals and their derivatives converge locally uniformly: A_i(t)(z_0-t) <= C(z_0-t)^{-beta} near z_0, where lam has bounded upper density, and <= C|t|^{-1-beta} for large |t|.
*The rates.* Along a curve of solutions of (4), with e = e^{-beta sigma}e_0, (5) becomes
sum_{l != i}Q_{il}(phi_i-phi_l)+(L'_i+R_i)phi_i = L'_i,  L'_0 = L_0+beta e/g_0, L'_i = L_i for i >= 1.   (6)
For t to the right of two neighbouring gaps i, i+1, A_i(t) <= A_{i+1}(t); for t to the left, A_i(t) >= A_{i+1}(t). So Q_{il} <= Q_{i+1,l} for l >= i+2, Q_{il} >= Q_{i+1,l} for l <= i-1, R_i is nondecreasing and L'_i nonincreasing in i, and L'_i+R_i > 0. These are the hypotheses of [A2], Lemma 1: the matrix of (6) is invertible and 1 >= phi_0 >= phi_1 >= ... >= phi_{n-1} >= 0. By the implicit function theorem there is a C^1 curve of solutions near every solution of (4), and along it d log g_i/d sigma = phi_i. So g_i(0) <= g_i(sigma) <= e^sigma g_i(0), the curve exists for all sigma >= 0, and g_i(sigma)/g_i(0) >= 1 is nonincreasing in i.
*The limit sigma -> infinity.* Since F_{i+1}-F_i >= 0 and all contributions to it other than those of the particles i and i+1 are <= 0,
(w_i+w_{i+1})g_i^{-beta} >= int [(t-z_{i+1})^{-beta}-(t-z_i)^{-beta}]drho(t).
For i = n-1, n-2, ... successively this shows that g_i(sigma) is bounded: if z_{i+1} >= z_n-C and g_i >= 1, the right side is at least int [(t-z_n+C)^{-beta}-(t-z_n+C+1)^{-beta}]drho > 0. So the g_i(sigma) increase to finite limits, which define y. The contribution of lam_sigma to F_{i+1}-F_i has modulus int [(z_i-z_0+e^sigma u)^{-beta}-(z_{i+1}-z_0+e^sigma u)^{-beta}] over u = z_0(0)-t, which tends to 0 by dominated convergence (bounds u^{-beta} for u <= 1, C u^{-1-beta} for u > 1), and e^{-beta sigma}e_0 -> 0. So F_{i+1} = F_i for all i holds for y without left exterior. QED

## 7. Half-lines: uniqueness for every mass structure

Let nu be k-reflectionless of type R, and let min supp nu = 0 (Corollary 4 and a translation). c = c_nu.

**Lemma 8.** int_{(0,1]}t^{-beta}dnu(t) < infinity, and c = W_nu(0) = -int_{(0,1]}t^{-beta}dnu(t).

Proof. For 0 < u < 1 let E(u) = avg_{x in [0,u]} int_{t>u}[(t-x)^{-beta}-t^{-beta}]dnu(t) >= 0. Averaging W_nu = c over [0,u] (the interaction of [0,u] with itself cancels, by (F2)), we get c = -int_{(u,1]}t^{-beta}dnu-E(u). Hence int_{(u,1]}t^{-beta}dnu <= -c for all u, the integral over (0,1] is finite, and E(u) -> e_0 := -c-int_{(0,1]}t^{-beta}dnu >= 0 as u -> 0. Suppose e_0 > 0. As x -> (t-x)^{-beta} increases, int_{t>u}[(t-u)^{-beta}-t^{-beta}]dnu(t) >= E(u) >= e_0/2 for all small u. Integrate over u in (0,r):
r e_0/2 <= int_{(0,2r]} t^{1-beta}/(1-beta) dnu(t) + int_{t>2r} C r^2t^{-1-beta}dnu(t) <= (2r/(1-beta)) int_{(0,2r]}t^{-beta}dnu + C r int_{t>2r}(r/t)t^{-beta}dnu.
The first integral on the right tends to 0 as r -> 0; the last one also, by dominated convergence on (0,1] and because int_{t>1}t^{-1-beta}dnu < infinity. So r e_0/2 = o(r), a contradiction. Hence e_0 = 0. QED

Let f(x,t) = (t-x)^{-beta}-t^{-beta} for 0 <= x < t. It is >= 0, nondecreasing in x and nonincreasing in t; for x > 0 it is continuous and strictly decreasing in t, from infinity to 0.

**Lemma 9 (comparison with a trap).** Let z_0 = 0 < z_1 < ... < z_n be a block with F_i = F_0 for all i, with a right exterior rho and no left exterior. Let G_0 = 0 < G_1 < ... < G_n be a theta-equilibrium of the same weights, theta > 0, with G_l = z_l for some l, 1 <= l < n. Put M_j = sum_{i<=j}w_i and P_j(x) = sum_{1<=i<=j}w_ix_i^{-beta}. Then G_i <= z_i for i <= l, G_i >= z_i for i >= l, and
(a) 0 <= P_l(G)-P_l(z) <= theta z_l;
(b) every term of sum_{i<=l<j<=n}w_iw_j[f(z_i,z_j)-f(G_i,G_j)] is >= 0, and the sum is at most theta M_l z_l;
(c) theta [ sum_{l<i<=j}w_iz_i - M_jz_l ] <= M_jP_j(z) for l < j <= n.

Proof. By Lemma 6 the piecewise linear map with z_i -> G_i is convex; it fixes 0 and z_l, so it is <= x on [0,z_l] and >= x beyond. Multiply F_i-F_0 = 0 by w_i and sum over i <= l; since k is odd, the interactions inside {0,...,l} cancel, and
M_lP_l(z) = sum_{i<=l<j}w_iw_jf(z_i,z_j) + sum_{i<=l}w_i int f(z_i,t)drho(t).   (7)
In the same way F_i-F_0 = theta G_i gives, for every j,
M_jP_j(G) - sum_{i<=j<m}w_iw_mf(G_i,G_m) = theta sum_{i<=j}w_iG_i.   (8)
Subtract (7) from (8) with j = l:
M_l[P_l(G)-P_l(z)] + sum_{i<=l<j}w_iw_j[f(z_i,z_j)-f(G_i,G_j)] + sum_{i<=l}w_i int f(z_i,t)drho(t) = theta sum_{i<=l}w_iG_i <= theta M_lz_l.
As G_i <= z_i for i <= l and G_j >= z_j for j > l, all terms on the left are >= 0. This gives (a) and (b). By (8), theta sum_{i<=j}w_iG_i <= M_jP_j(G); the left side is at least theta sum_{l<i<=j}w_iz_i, and P_j(G) <= P_l(G)+sum_{l<i<=j}w_iz_i^{-beta} <= P_j(z)+theta z_l by (a). This is (c). QED

**Good levels.** Let nu be k-reflectionless of type R with label interval (l_0,infinity) and quantile function Q. A label M is *good* for nu if there is a good point b (F6) such that {Q <= b} = (l_0,M]. For finitely many such measures with the same mass structure S (on the same label interval) there are arbitrarily large common good levels, and they are not interior to elements of S. Case 1: S contains elements (s,s'] with s arbitrarily large. Take M = s': the atom of that element is isolated (F5), so a point b slightly to its right is good and {Q <= b} = (l_0,s']. Case 2: all elements of S lie in (l_0,s_2]. Beyond Q(s_2) the measures have no atoms and are absolutely continuous (F5), Lebesgue-almost every point is good, and so almost every label M > s_2 is good for each of them. In the same way a measure of type Z has good labels M -> infinity and good labels -m -> -infinity.

**Partitions.** For a good level M let P_n(M), n = 1,2,..., be partitions of (l_0,M) into finitely many intervals (cells) such that the first n elements of S contained in (l_0,M), in a fixed enumeration, are cells, and all other cells have length <= 1/n. They depend only on S, l_0, M, n. Let the *trap configuration* G^{n,M} be the theta-equilibrium of the lengths of all cells of P_n(M) but the last one, in their order.

**Normalization.** Let a_S be the length of the element of S that begins at l_0 (0 if there is none). Fix a label s_* > l_0+a_S that is the right end point of an element of S, or lies outside the closures of all elements of S and is a continuity point of the quantile functions under consideration (all but countably many labels outside the closures are). Let l be the index of the cell that contains s_*. We use only M and n so large that the first cell ends before s_* and at least one cell lies between the cell of s_* and the last cell; then 1 <= l <= K-3. We normalize G^{n,M} by an affine map so that its first point is 0 and its l-th point is 1, and call theta_{n,M} the strength of the trap after this normalization. We use the letters z, G, y both for configurations and for the corresponding position functions of the label (constant on cells).

**Proposition 10.** Let nu be k-reflectionless of type R with label interval (0,infinity), min supp nu = 0, quantile function Q and mass structure S.
(a) lim_{M -> infinity} limsup_{n -> infinity} theta_{n,M} = 0, M running through the good levels.
(b) There are good levels M_k -> infinity and n_k -> infinity such that G^{n_k,M_k}(s) -> Q(s)/Q(s_*) for almost every s > 0; they can be chosen common to finitely many measures nu with the same S, and every choice of larger n_k is allowed after passing to a subsequence.
(c) Two k-reflectionless measures of type R with the same mass structure are images of each other under an affine map.

Proof. *Step 1: the discrete window problems.* Let M be good, b as above, Omega = (-1,b], and let q_1 < ... < q_K be the minimizer of (F7) for P_n(M). It converges to Q in L^1(0,M) as n -> infinity. We claim that q_1 -> 0; in particular q_1 > -1 for large n. If 0 is an atom of nu, the first cell is its label interval for large n, and the claim is in (F7). Let nu({0}) = 0. Then for x < 0, by Lemma 8,
W_nu(x)-c = int_{(0,infinity)}[t^{-beta}-(t+|x|)^{-beta}]dnu(t) > 0,
increasing in |x|. Suppose q_1 < -2h for some h in (0,1/2) and infinitely many n. Let mu_n = sum c_i delta_{q_i} (c_i the lengths of the cells) and H_n(x) = W^Omega(x)-int_{t >= -h/2}(t-x)^{-beta}dmu_n(t). By weak convergence H_n -> W_nu uniformly on [-1,-h], so H_n-c >= kap := (W_nu(-h)-c)/2 > 0 there for large n. For u in (h,2h) with -u not a particle let q_i be the largest particle < -u. Its force f_i is c (or <= c if q_i = -1); the particles to its left push it to the right; so int_{(-u,-h/2)}(t-q_i)^{-beta}dmu_n(t) >= H_n(q_i)-c >= kap, and the more int_{(-u,-h/2)}(t+u)^{-beta}dmu_n(t) >= kap. Integration over u in (h,2h) gives h kap <= C h^{1-beta}mu_n((-2h,-h/2)) -> 0, a contradiction. So liminf q_1 >= 0; and q_1 is at most the position function at every label s, which tends to Q(s) for almost every s, and Q(0+) = 0. This proves the claim.
Hence for large n the particles q_1, ..., q_{K-1} all feel the force c. Let z_i = q_{i+1}-q_1, 0 <= i <= K-2. This is a block with F_i = F_0 for all i, with the right exterior rho consisting of the last particle and of nu restricted to (b,infinity), all shifted by -q_1.
*Step 2: the potentials.* From f_1 = c and the continuity of W^Omega, sum_{i>=2}c_i(q_i-q_1)^{-beta} = W^Omega(q_1)-c -> W^Omega(0)-c = int_{(0,b]}t^{-beta}dnu = int_0^M Q^{-beta}1_{Q>0}ds, by Lemma 8. For 0 < s < M let P(s) = int_0^s Q^{-beta}1_{Q>0}ds'. If s is not interior to an element of S, the cell containing s ends at s or at distance <= 1/n from s; by Fatou's lemma, applied to the labels beyond s, the part of the sum over the cells up to the one containing s has limsup at most P(s).
*Step 3: (a).* The index l of the cell containing s_* satisfies z_l -> Q(s_*) > 0. Indeed, if s_* is the right end point of an element of S, z_l is the position of the corresponding atom (F7) for large n; otherwise L^1 convergence of monotone functions implies convergence at continuity points of the limit. Rescale G^{n,M} so that G_l = z_l; the strength becomes theta' = z_l^{-1-beta}theta_{n,M}. Let s_* < s < M, s not interior to an element of S and j the index of its cell. Lemma 9(c) and Step 2 give, as n -> infinity,
limsup theta' <= sP(s)/( int_{s_*}^s Q ds' - sQ(s_*) ) whenever the denominator is positive.   (9)
Claim: sP(s)/int_0^sQ -> 0 as s -> infinity. As nu is locally finite with infinite mass, Q(s) -> infinity, so int_0^sQ/s -> infinity. Given eps > 0 choose D > 0 with int_D^infinity Q^{-1-beta}ds <= eps and Q(D) > 0. Chebyshev's inequality for the nondecreasing functions Q^{1+beta} and Q and the measure Q^{-1-beta}ds' on (D,s) gives
(s-D) int_D^s Q^{-beta}ds' <= int_D^sQ^{-1-beta}ds' int_D^sQ ds' <= eps int_0^sQ.
As P(s) = P(D)+int_D^sQ^{-beta} and sP(D)/int_0^sQ -> 0, the claim follows. So the right side of (9) tends to 0 as s -> infinity, and it does not depend on M. This is (a).
*Step 4: (b).* Choose good levels M_k -> infinity and then n_k -> infinity such that the last cells of P_{n_k}(M_k) begin at labels tending to infinity (in Case 1 above take M_k = s' with s -> infinity), theta_k := theta_{n_k,M_k} -> 0, and the functions z^{(k)} of Step 1 converge to Q almost everywhere on (0,infinity); by (a) and Step 1 this holds if n_k is large enough. Let zh = z^{(k)}/z^{(k)}_l, a block with zh_0 = 0, zh_l = 1 = G_l, G = G^{n_k,M_k}, and x(s) = Q(s)/Q(s_*). By Lemma 9(a), int [G^{-beta}-zh^{-beta}]ds over the labels in (0,s_*) beyond the first cell is at most theta_k -> 0 with a nonnegative integrand. After passing to a subsequence the integrand tends to 0 almost everywhere; as zh(s) -> x(s) > 0 for s in (a_S,s_*), G(s) -> x(s) for almost every such s. By Lemma 9(b) and a further subsequence, f(zh(s),zh(s'))-f(G(s),G(s')) -> 0 for almost all s < s_* < s'. Take such an s in (a_S,s_*) with zh(s), G(s) -> x(s). For s' > s_*, x(s') > x(s), since s_* is not interior to an element of S. So f(G(s),G(s')) -> f(x(s),x(s')), and because f is continuous and strictly decreasing in the second variable, G(s') -> x(s'). This proves (b).
*Step 5: (c).* Translate the measures so that the minimum of the support is 0, and use (b) with common M_k, n_k and s_*. The G^{n_k,M_k} depend only on S. So Q^1/Q^1(s_*) = Q^2/Q^2(s_*) almost everywhere, hence everywhere by left-continuity. QED

## 8. Two-sided measures compared with half-line measures

**Proposition 11.** Let nu be k-reflectionless of type Z with quantile function Q and mass structure S, and let -m be a good label of nu. Let nu' be a k-reflectionless measure of type R on the label interval (-m,infinity) with the mass structure {J in S : J contained in (-m,infinity)}, and Q' its quantile function. (It exists by (F8) and is unique up to affine maps by Proposition 10.) Then for almost all labels -m < s_1 < s_2 < s_3
(Q'(s_2)-Q'(s_1))(Q(s_3)-Q(s_2)) >= (Q'(s_3)-Q'(s_2))(Q(s_2)-Q(s_1)).   (10)

(In words: the monotone map nu' -> nu that merges no masses is convex.)

Proof. Let a be a good point of nu with {Q > a} = (-m,infinity). We may assume min supp nu' = 0. Choose common good levels M_k -> infinity of nu' and nu (as above; nu is considered on the labels > -m), b_k good for nu with {Q <= b_k} = (-infinity,M_k], a label s_* as above for Q' and Q, and n_k so large that Proposition 10(b) holds for nu' (along a subsequence), theta_k -> 0, and that the minimizers of (F7) for nu, Omega = (a,b_k] and the partition P_{n_k}(M_k) of (-m,M_k) converge to Q almost everywhere on (-m,infinity). Fix k and let q_1 < ... < q_K be this minimizer and z_i = q_{i+1}, 0 <= i <= K-2. By (F7) the particles q_2, ..., q_{K-1} feel the force c_nu and q_1 a force <= c_nu. So the block z satisfies the hypotheses of Lemma 7 with the left exterior lam = nu restricted to (-infinity,a), the right exterior rho consisting of the last particle and of nu restricted to (b_k,infinity), and e_0 = c_nu-f_1 >= 0 (lam has bounded upper density at z_0 because a is good if z_0 = a, and because lam vanishes near z_0 if z_0 > a). Let y be the block of Lemma 7:
(y_{i+1}-y_i)/(z_{i+1}-z_i) is nonincreasing in i.   (11)
y has no left exterior and F_i = F_0 for all i. Let yh be its image under the affine map with yh_0 = 0, yh_l = 1 (the exterior is transformed in the same way, and the force differences are still zero), and G = G^{n_k,M_k}, normalized in the same way; the weights are the same. Lemma 9 holds for yh and G. As in Step 4 of the proof of Proposition 10, but now with G(s) -> x'(s) := (Q'(s)-Q'(-m+))/(Q'(s_*)-Q'(-m+)) known, we get, along a subsequence: G^{-beta}-yh^{-beta} -> 0 almost everywhere on (-m+a_S,s_*), hence yh(s) -> x'(s) > 0 there; and f(yh(s),yh(s'))-f(G(s),G(s')) -> 0 for almost all s < s_* < s', hence f(yh(s),yh(s')) -> f(x'(s),x'(s')) and yh(s') -> x'(s'). So yh -> x' almost everywhere on (-m,infinity) (on the first cell, if a_S > 0, both are 0). By (11), for i_1 < i_2 < i_3, (y_{i_2}-y_{i_1})(z_{i_3}-z_{i_2}) >= (y_{i_3}-y_{i_2})(z_{i_2}-z_{i_1}), and the same for yh. Let k -> infinity: (10) holds with x' in place of Q', and hence for Q'. QED

## 9. Rigidity of convex rearrangements

**Theorem 12.** Let nu and nut be k-reflectionless of type Z with quantile functions Q, Qt and the same mass structure S, not empty; let 0 be an interior point of J_0 in S, and Q = Qt = 0 on J_0. Suppose that for almost all s_1 < s_2 < s_3
(Q(s_2)-Q(s_1))(Qt(s_3)-Qt(s_2)) >= (Q(s_3)-Q(s_2))(Qt(s_2)-Qt(s_1)).   (12)
Then Qt = bQ for some b > 0.

Proof. *Step 0: the map T.* By left-continuity (12) holds for all s_1 < s_2 < s_3. supp nu consists of the points Q(s) and Q(s+). Put T(Q(s)) = Qt(s), T(Q(s+)) = Qt(s+). This is well defined: Q and Qt have the same intervals of constancy, and if Q(s+) = Q(s) = x but Qt(s+) > Qt(s), then (12) with s_1 = s, s_2 -> s+ and a fixed s_3 with Q(s_3) > x gives 0 >= (Q(s_3)-x)(Qt(s+)-Qt(s)), a contradiction. T maps supp nu onto supp nut, T_#nu = nut, T(0) = 0, and T is nondecreasing and convex: the *slopes* [T(x')-T(x)]/(x'-x), x < x' in supp nu, do not decrease if x or x' increases. T is strictly increasing: otherwise, by convexity, it would be constant on supp nu near -infinity, and Qt constant on a half-line. Hence, with N^* as in Lemma 3 and the corresponding quantities for nut marked by t,
Nt^*(T(x)) = N^*(x) for x in supp nu, x != 0.   (13)
Let lam(x) = T(x)/x in (0,infinity), x in supp nu, x != 0. By convexity lam is nondecreasing. Let r_+ and r_- be its limits at +infinity and -infinity; 0 <= r_- < infinity, 0 < r_+ <= infinity, r_- <= r_+, and all slopes lie in [r_-,r_+]. We show r_- = r_+; then lam is constant, which is the claim.

*Step 1: transitions.* For z in supp nu, z > 0, let u = min{|x| : x in supp nu, x < 0, |x| >= z} and z_* = max(supp nu cap (0,u]). Then z <= z_* <= u and no point x of supp nu satisfies z_* < |x| < u, nor z_* < x <= u. We call (z_*,-u) a transition; u >= z_* >= z.

*Step 2: 0 < r_- and r_+ < infinity.* Let (z_*,-u) be a transition. If u > z_*, then N and a are constant on [z_*,u), so Lam(u) >= u^{1+beta}a(z_*), and by (2) Lam(z_*) <= (1+1/c_2)z_*^{1+beta}a(z_*). So Lam(u) >= c (u/z_*)^{1+beta}Lam(z_*), c = c_2/(1+c_2), also if u = z_*. By Lemma 3(c) for nu and nut and by (13),
Lamt(|T(-u)|) >= N^*(-u) >= Lam(u)/C_3 >= (c/C_3)(u/z_*)^{1+beta}N^*(z_*) >= (c/C_3^2)(u/z_*)^{1+beta}Lamt(T(z_*)).
If |T(-u)| >= T(z_*), Lemma 3(a) gives (|T(-u)|/T(z_*))^{1+beta} >= (c/C_3^2)(u/z_*)^{1+beta}. If |T(-u)| < T(z_*), Lemma 3(b) gives (T(z_*)/|T(-u)|)^kappa <= (C_3^2/c)(z_*/u)^{1+beta} <= (C_3^2/c)(z_*/u)^kappa. In both cases |T(-u)|/T(z_*) >= c_5 u/z_*, that is, lam(-u) >= c_5 lam(z_*) >= c_5 lam(z), with c_5 > 0 depending only on beta. Let z -> infinity; then u -> infinity and r_- >= c_5 r_+. As r_- < infinity and r_+ > 0, the claim follows.

*Step 3.* Suppose now that th := r_-/r_+ < 1. Let a^+(y) and a^-(y) be the parts of a(y) from t > y and from t < -y. **Claim.** For every eta > 0 there is Y such that
(R) a^-(y) <= eta N^+(y)y^{-1-beta} for y in supp nu, y >= Y;  (L) a^+(y) <= eta N^-(y)y^{-1-beta} for -y in supp nu, y >= Y.

*Proof of (R).* Dilate nut so that r_+ = 1. Then all slopes are <= 1 and lam <= 1. Let 0 < eps < 1/8. Choose X in supp nu, X > 0, with lam(X) >= 1-eps, and X_1 with lam(t) <= th' := (1+th)/2 for t <= -X_1. For x < x' in supp nu,
(1-2eps)(x'-x) <= T(x')-T(x) <= x'-x if x >= 0 and x' >= X/eps.   (14)
Indeed, if x >= X the slope is at least lam(X) by convexity; if x < X, then T(x')-T(x) >= (1-eps)x'-X >= (1-2eps)x'. Let y >= max(8X/eps,X_1) with nu([y/2,y]) > 0, and let u, v, A = [0,u], B = [v,y] be as in the proof of Lemma 2(a) (here u, v are the numbers of that proof). Let R_0 be the left side of (1), so R_0 <= 16(1-beta)^{-1}N^+(y)y^{-beta}, and let E_+ and E_- be the parts of the right side from t > y and from t < 0; R_0 = E_+ + E_-. Lemma 1 for nut and the images of A and B under T says Rt_0 = Et_+ + Et_-, where the marked quantities are obtained from the unmarked ones by replacing each distance |x-t| by |T(x)-T(t)| (averages are still with respect to nu). In R_0 the larger of the two points of each pair is > u > y/8 >= X/eps; so by (14) Rt_0 <= (1-2eps)^{-beta}R_0. For x in A, x' in B and t > y,
(t-x')^{-beta}-(t-x)^{-beta} = beta int_0^1 (x'-x) [(1-sigma)(t-x)+sigma(t-x')]^{-1-beta} dsigma,
and for t < 0, with p = (1-sigma)x+sigma x' <= y,
(x+|t|)^{-beta}-(x'+|t|)^{-beta} = beta int_0^1 (x'-x)(p+|t|)^{-1-beta} dsigma.
Under T the length x'-x is multiplied by a factor >= 1-2eps, all distances do not increase, and |T(t)| <= th'|t| for t < -y. So Et_+ >= (1-2eps)E_+ and Et_- >= (1-2eps)(E_- + D), where
D = int_{t<-y} avg_{x in A, x' in B} beta int_0^1 (x'-x)[(p+th'|t|)^{-1-beta}-(p+|t|)^{-1-beta}]dsigma dnu(t) >= c(th) y a^-(y), c(th) > 0,
because x'-x >= v-u >= y/8 and, for p <= y <= |t|, the bracket is at least (1+beta)(1-th')|t|(2|t|)^{-2-beta}. Altogether (1-2eps)(R_0+D) <= (1-2eps)^{-beta}R_0, so D <= C eps R_0 <= C eps N^+(y)y^{-beta}, that is, a^-(y) <= C eps c(th)^{-1}N^+(y)y^{-1-beta}. For y in supp nu apply this to y(1+1/n) and let n -> infinity. As eps is arbitrary, (R) follows.

*Proof of (L).* Dilate nut so that r_- = 1. Then all slopes and lam are >= 1. Choose X > 0 with -X in supp nu, lam(-X) <= 1+eps, and X_1 with lam(t) >= th'' := (1+1/th)/2 > 1 for t >= X_1. For x' < x <= 0 in supp nu with |x'| >= X/eps: |x'-x| <= |T(x')-T(x)| <= (1+3eps)|x'-x|; indeed the slope is at most lam(-X) if x <= -X, and if x > -X, then |T(x')-T(x)| <= |T(x')| <= (1+eps)|x'| <= (1+eps)(1-eps)^{-1}|x'-x|. Let y >= max(8X/eps,X_1), nu([-y,-y/2]) > 0, and use the reflected sets A = [-u,0], B = [-y,-v]; R_0 = E_- + E_+ with E_- from t < -y and E_+ from t > 0, R_0 <= 16(1-beta)^{-1}N^-(y)y^{-beta}. As before, Rt_0 >= (1+3eps)^{-beta}R_0. In the integral formulas the lengths are multiplied by at most 1+3eps, all distances do not decrease, and T(t) >= th''t for t > y. So Et_- <= (1+3eps)E_- and Et_+ <= (1+3eps)(E_+ - D) with
D = int_{t>y} avg beta int_0^1 |x'-x| [(p+t)^{-1-beta}-(p+th''t)^{-1-beta}]dsigma dnu(t) >= c(th) y a^+(y),  p = (1-sigma)|x|+sigma|x'| <= y.
Hence (1+3eps)^{-beta}R_0 <= (1+3eps)(R_0-D), D <= C eps R_0, and (L) follows as before.

*Step 4: contradiction.* Let 0 < eta < c_2/2, and let (z_*,-u) be a transition with z_* >= Y(eta). By Lemma 2(c) and (R),
a^+(z_*) = a(z_*)-a^-(z_*) >= c_2N(z_*)z_*^{-1-beta}-eta N^+(z_*)z_*^{-1-beta} >= (c_2/2)N^+(z_*)z_*^{-1-beta}.
There is no point of supp nu in (z_*,u], so a^+(u) = a^+(z_*). By (R),
N^-(u) <= N^-(z_*)+u^{1+beta}a^-(z_*) <= N^-(z_*)+eta(u/z_*)^{1+beta}N^+(z_*) <= (C_3+eta)(u/z_*)^{1+beta}N^+(z_*),
where N^-(z_*) <= Lam(z_*) <= C_3N^+(z_*) by Lemma 3(c). By (L) at the point -u,
a^+(u) <= eta N^-(u)u^{-1-beta} <= eta(C_3+eta)z_*^{-1-beta}N^+(z_*).
So c_2/2 <= eta(C_3+eta), which is false for small eta. Hence r_- = r_+. QED

## 10. Proof of Theorem B and of the corollaries

(a) is Corollary 4 and (F1); for the type L apply it to the reflected measure.
(b), type R: existence is (F8), uniqueness Proposition 10(c). The type L follows by reflection.
(b), type Z: existence was proved at the end of Section 5. *Uniqueness.* We prove: if Q^1, Q^2 are quantile functions of k-reflectionless measures nu^1, nu^2 of type Z with the same family S, then Q^2 = p+bQ^1 with b > 0. If S is empty, the measures have no atoms; by (F5) their supports have no bounded gaps, so the supports are R (type Z), and nu^r = b_rm_1. Let S be not empty. Translate the labels and the measures so that 0 is interior to J_0 in S and Q^1 = Q^2 = 0 on J_0. Let -m_j -> -infinity be common good labels of nu^1 and nu^2 (Section 7). Let nu'_j be the k-reflectionless measure of type R on the labels (-m_j,infinity) with the mass structure {J in S : J contained in (-m_j,infinity)}, normalized by Q'_j = 0 on J_0 and Q'_j(s_1) = 1 for a fixed label s_1 to the right of J_0. By Proposition 5 a subsequence of Q'_j converges almost everywhere to the quantile function Q^* of a k-reflectionless measure of type Z with the mass structure S. By Proposition 11, (10) holds for Q' = Q'_j and Q = Q^r, r = 1, 2, on the labels > -m_j; in the limit (12) holds with Q = Q^*, Qt = Q^r. By Theorem 12, Q^r = b_rQ^*. This proves (b). The type and the mass structure of a measure are determined by it and are preserved by increasing affine maps, so different data give different measures. QED

*Corollary 1.* A reflectionless measure invariant under the translations parallel to a hyperplane is, up to a rigid motion, m_{d-1} x nu (paper, Remark rem:reduction(b),(c)), and it is reflectionless if and only if nu is k-reflectionless (paper, Theorem A).
*Corollary 2.* If S+tau = S, then s -> Q(s+tau) is also a quantile function of nu_S with the family S. By the uniqueness statement just proved, Q(s+tau) = p+bQ(s). If b != 1, then with x_0 = p/(1-b), Q(s+j tau)-x_0 = b^j(Q(s)-x_0) for j in Z tends to 0 for j -> infinity or for j -> -infinity, but |Q| -> infinity. So b = 1, and P = p > 0. QED

## 11. Numerical checks (not used in the proofs)

1. Lemma 2 and the balance N^- <= C_3N^+ (code_R/ineq.py). 540 equilibria in a trap with 8 to 59 particles, weights exp(sig x) with x standard normal, sig = 0.5, 2, 5, one third of them with an additional exponential growth in both directions; the origin is a random particle; the trap counts as compression from infinity (a(y) is replaced by a(y)+1/beta). Extreme values over all runs with solver error below 1e-8 and over all particles as points y:

| beta | min a(y)y^{1+beta}/N(y) | max a(y)y^{1+beta}/N^*(y) | max N^{other side}(y)/N^*(y) |
|---|---|---|---|
| 0.2 | 2.31 | 12.6 | 2.33 |
| 0.5 | 0.81 | 7.2 | 2.82 |
| 0.8 | 0.37 | 7.3 | 3.80 |

The values hardly depend on sig, in agreement with constants depending only on beta.
2. Two-sided uniqueness (code_R/uniq.py). Random weights exp(sig x), sig = 1, 3, beta = 0.3, 0.7. The ratio of the two central gaps for the truncations (n left, 34 right) and (34 left, n right), which bracket all two-sided solutions, was compared: the difference of its logarithms falls from 0.05-0.31 (n = 2) to 5e-5-1.1e-2 (n = 26) in all 12 cases.
3. Lemma 7 (code_R/relax.py). Random blocks with 3 to 9 particles, five masses on each side, wall force e_0 = 0, 1 or 10 times the mean weight: 812 cases solved, no violation of monotonicity. (Other runs of the root finder failed or ended at roots with |log gap| > 100, produced by overflow; these were discarded.)

## 12. What this says about the question

- Question 2 of the task (the line) is answered: the data are the ordered masses, "every measure is given by a datum and every datum occurs", and the only remaining freedom is an increasing affine map. The data are of the simplest kind, but infinite-dimensional: any order type of atoms, any masses, any amounts of non-atomic mass between them.
- For beta = 1 (log gas, reflectionless Jacobi and Schroedinger operators) one prescribes the support (a closed set) and one point in each gap, by means of the exponential representation of a Herglotz function. For 0 < beta < 1 the support cannot be prescribed (paper, Theorem X), the masses can, and the role of the Herglotz function is played by convexity of the energy along monotone rearrangements, in the form of Lemmas 6, 7, 9.
- The measures nu_S are limits of explicit finite convex problems: for the type R of the trap configurations G^{n,M} (Proposition 10(b)), for the type Z of half-line measures (Proposition 5).
- Sheet, "still open", for product measures: uniqueness for two-sided sequences that are not light; half-lines whose support does not begin with two isolated points; existence and uniqueness on the whole line with accumulating atoms or a non-atomic part: all settled by Theorem B. An explicit formula for the positions is not given, except for the classical cases (equal weights on Z, S empty).
- By-product: at the end point of a half-line support that is not an atom, W_nu = c (Lemma 8). The paper (Theorem thm:Ts(i)) had the inequality and left equality open.
- Measures that are not products: not described; `constructor_R.md` shows that they exist near the lattice of equal hyperplanes.

## 13. Literature

[A], [A2], [A3] and their literature sections (Georgakopoulos and Kolountzakis 2017 for equal particles and summable forces; displacement convexity: McCann, Carrillo and coauthors). For beta = 1: Craig 1989; Poltoratski and Remling, Reflectionless Herglotz functions and Jacobi matrices (Comm. Math. Phys. 2009, arXiv:0805.4439); Remling, Topological properties of reflectionless Jacobi matrices (J. Approx. Theory 2013). Web search 29 December 2026 (infinite Riesz gases on the line with prescribed unequal charges and |x|^{-s}, 0 < s < 1; uniqueness of equilibria): surveys (Lewin 2022, arXiv:2202.09240) and results for equal or alternating charges; no statement close to Theorem B found. A. Ferudun, Equilibria of inverse-square repulsion on the line are arithmetic progressions (arXiv:2610.06944, October 2026, not refereed), treats equal particles with forces |x|^{-s}, 1 < s <= 2 (summable, unlike here); for equal weights and 0 < beta < 1 the analogous statement is contained in Corollary 2 (one atom per period). New as far as I can tell: Lemma 2 and the scale function (Section 4), Theorem C, uniqueness by the momentum identity against a trap (Lemma 9, Proposition 10), Theorem 12.

## 14. Steps an auditor should attack

1. Lemma 2(a): that only N^+(y), not N(y), enters the bound, and that no term with -y <= t < 0 has the wrong sign. (This gives the surprising balance N^- <= C_3N^+ at right points of the support.)
2. Lemma 2(b), (c): the choice of the outer edges y_1, y_2 independently of the cut.
3. Lemma 3(b): the differential inequality R Lam' >= kappa Lam uses Lemma 2(c) for all R >= d.
4. Proposition 5(c): that no mass merges, in particular at a cut s_0 that is an end point of an element of S.
5. Lemma 7: formula (5) for the moving left exterior, the wall force e_0 (sign), the hypotheses of [A2], Lemma 1.
6. Lemma 8: e_0 = 0.
7. Lemma 9: convexity gives G_i <= z_i for i <= l and G_i >= z_i for i >= l; the exterior term in (7) has the good sign.
8. Proposition 10, Step 1: no particle of tiny mass stays to the left of the support; Step 3: the bound (9) does not depend on M.
9. Proposition 11: the block y and the trap configuration have the same weights (all cells but the last), and theta_k -> 0 comes from nu', not from nu.
10. Theorem 12, Step 2: both cases; Step 3: (14) for pairs with one point near 0; Step 4: no point of the support in (z_*,u].

## 15. Proposed sheet text (LaTeX)

\item[(36)] \emph{Complete description of the reflectionless product measures}. The mass structure of a measure on $\R$ of infinite mass is the family $S$ of the intervals of the mass axis that are atoms; $S$ is a family of pairwise disjoint bounded intervals of $(0,\infty)$, of $(-\infty,0)$, or of $\R$ (modulo translations), according to whether the mass is infinite only at $+\infty$, only at $-\infty$, or at both ends. For each type and each such family $S$, without any restriction, there is exactly one $k$-reflectionless measure $\nu_S$ with this mass structure up to the maps $x\mapsto p+bx$, $b>0$; together with the single atoms these are all $k$-reflectionless measures. So a reflectionless measure for $R^s$ that is invariant under the translations parallel to a hyperplane is given by its ordered masses, a translation and a dilation, and all ordered masses occur: weighted hyperplanes in any order type, with any weights, and any amounts of absolutely continuous mass between them. In particular uniqueness holds for two-sided sequences of weights without the hypothesis ``light'' of (31), and for half-line measures without the two leading atoms of (32); a mass structure that is periodic in the mass variable gives a periodic measure. Proof: two inequalities with constants depending only on $\beta$ (the compression from outside an interval is comparable to its mass divided by a power of its length, and at every point of the support the mass on its side dominates) make the positions a priori comparable to a function of the masses, which gives compactness and existence; on a half-line the momentum identity is monotone under convex rearrangements, and a comparison with a harmonic trap whose strength tends to $0$ gives uniqueness; a two-sided measure is a convex rearrangement of a limit of half-line measures, and a convex rearrangement whose slopes at $\pm\infty$ differ violates the balance of forces between the two sides. New as far as we can tell.

---

# Changes after the audit (30 December 2026)

The audited text has md5 647f2c4747d90e7fb970f57f770516ec (`audit_hostile_R2.md`: VALID, two issues to be fixed, the others cosmetic). Changed after the audit, with the replacement text of the audit: last sentence of Theorem C (I1) and new Section 5b (general form with the proof of the auditor); number of the proposed sheet item, now (36) (I2); Section 5, first paragraph (I3); definition of the mass structure (I4); Section 7, Normalization (I5); version of the paper (I6); one credit in Section 13 (I7). No other sentence was changed. Section 5b is used only for the second proof of (F8).
