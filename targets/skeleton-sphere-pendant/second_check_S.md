Curated by Paata Ivanisvili

# Second check of the supplements S1, S2, S3 (`audit_hostile_A.md`, Section 5)

December 22, 2026, 02:00–03:29 PT. Checked: `audit_hostile_A.md`, md5 b82557e5005749d4048f43a6cc60f7d5, Section 5; read for it: `constructor_A.md`, md5 410dbf4a87a0da2ea6be6452e6940672 (its Theorems 1, 2, 2′ and Lemma 4 are used by S1). Notation of these files. ∇ and "nondegenerate" as there; N = |A|, U = Σlog|x−a_i|.

## 1. Verdicts

| Supplement | Verdict | Correction |
|---|---|---|
| **S1.** N ≥ 2, all critical points nondegenerate ⟹ both sides of every loop saddle contain a point of A; at least two curves from every maximum converge to saddles | **VALID** | none |
| **S2.** For every N ≥ 4 a maximum of degree exactly two on a nonempty open set | **VALID** | none |
| **S3.** For every N ≥ 13 loop saddles on a nonempty open set | **VALID** | one sentence is missing for the word "isthmus" (Section 4, item 2) |

**The range of S3 can be lowered: loop saddles also exist for N = 12** (Section 5, complete proof with an exact certificate). So isthmuses occur for every N ≥ 12. *This extension is mine and has had no second reader.* For 4 ≤ N ≤ 11 the question is open; Section 6 gives reasons to expect that the answer is no.

## 2. S1

*From the statement alone* (before opening the file) I proved the first part: an invariant region without points of A has flux 0 through its boundary, except at the sink a, and area ≤ 4π/N. For the second part I reduced the claim to "no region bounded by the two descending separatrices of one saddle and one point a contains exactly one critical point, a maximum m". I could prove this only for regions that are star-shaped about m: the derivative of U along the rotations about m is harmonic and vanishes at m to order at least two, so at least four nodal lines start at m, and the two "ridges" among them cannot end at a. The general case needs the theorem on area ≤ 2π of the constructor; S1 uses it in the right way.

*Line by line.*
- (a) Section 5.2 of the constructor uses only that s is nondegenerate, that both descending separatrices end at a, and N ≥ 2 (area ≤ 4π/N ≤ 2π). The ascending separatrix that enters Ω has its limit in Ω̄, not at s (U is larger), hence in Ω. Correct.
- (b) *W.* W is the unstable manifold of m, open, W∩A = ∅. Near b ∈ A, b ≠ a, there is no point of W, because B(b) is open and T(q), q ≠ q_*, ends at a, T(q_*) at a saddle. W is simply connected: a loop in W is moved into the disc Q by the backward flow, which exists for all times. The complement of W has more than one point, since N ≥ 2; so Φ exists.
- *Formula (G).* Signs: ∫∇U·∇ϕ̃ = −∫ϕ̃ΔU+∫ϕ̃∂_nU, ΔU = −k, and on I_ϵ the outer normal points towards a. The remainder ∫_{Γ∖Γ′}ϕ̃∂_nU tends to 0; ∇U is bounded on W_ϵ by the previous item. Correct. ϕ̃ = 1 gives |W| ≤ 2π/k ≤ 2π.
- *I_ϵ.* q ↦ T(q)∩∂D_ϵ is continuous and injective on the open arc Γ∖{q_*}, so I_ϵ is an open arc; its end points are not in W. So Φ^{−1}(I_ϵ) is a crosscut (if its length is finite), it separates the connected sets Φ^{−1}(W_ϵ) ∋ 0 and Φ^{−1}(S_ϵ), and for a short crosscut near 𝕋 the side without 0 is small. So s_0 exists. Correct.
- *u is weakly harmonic off s_0.* v ∈ W^{1,2} away from s_0, since ∇U is bounded on W_ϵ and the Dirichlet integral is conformally invariant; v_0 ∈ W^{1,1}. The test function χ+χ(1/ζ̄) is C¹ on 𝔻̄ and vanishes near s_0. Correct.
- *∂W.* If x ∈ ∂W∖{a} is not critical, its backward limit is not a maximum m′ (the unstable manifold of m′ is open and disjoint from W, if m′ ≠ m; and x ∉ W), so it is a saddle: x lies on one of the finitely many descending separatrices. So ∂W is a null set and W̄ ≠ S². Correct.
- Steps 2 and 3 of Section 4.3 of the constructor use only that W is a bounded simply connected plane domain of finite area with a ∈ ∂W, and |U| ≤ C(1+|log|x−a||) on W. Correct. So U is the solution of Theorem 2 on W and has no critical point there, but m ∈ W.
- *"Almost surely".* The set of A with a degenerate critical point is null for every N ≥ 2: with the critical point at infinity the conditions are Σw_j = 0 and |Σw_j²| = N, that is codimension 3 in ℂ^N, and the critical point varies in two dimensions; the dimension is 2N−1 < 2N.

In 12 000 random configurations with N = 4 and 3000 with N = 5 (own program) no maximum had degree 0 or 1.

## 3. S2

*From the statement alone* I had no proof; random search did not find an example for N = 4 (12 000 uniform configurations). Later, 1500 random births of a maximum for N = 4 gave one of degree two, with degrees (2,6), and 250 for N = 5 gave one with degrees (2,8).

*Line by line.* All identities were verified by computer algebra.
- (i) 9b²−16B(N−2η) = N(N−2)(4η−N/2) < 0. Correct, so exactly two real zeros.
- (ii) Weighted Taylor polynomial −Nx²−ηy²−3bxy²−2By⁴; ξ = −3by²/(2N)+…; along X = 0, U = U(0)−ηy²+By⁴+…, because 9b²/(4N) = 3B; K(y) = y^{−1}(d/dy)U(ξ(y),y) = −2η+4By²+O(ηy²+y⁴). Correct. The Hessian at s^± has the signs −, + in the directions X, y, since (yK)′ = yK′ > 0 there.
- (iii) The equations for Ẋ and ẏ are correct. In 𝒢, |K| = O(y_η|y−y_η|) = O(y_η²X), so ξ′yK = O(y_η⁴X) and Ẋ ≥ (c_0/2)X. On the upper curve ẏ ≤ C_myX < 2C_myX ≤ CyẊ, and in the same way on the lower one. The slope of the unstable direction at s^+ is at most C_my_η/(c_0/2) = (C/2)y_η. Correct. Order of the choices: trapping discs, then r and X_1, then y_1, then η.
- (iv), (v) Correct. (In (iv), U(s^+) = U(s^−) by symmetry excludes a connection between s^+ and s^−; after a perturbation the two ascending separatrices from 0 persist, because 0 is a source.)
- The remark on N = 3 is correct: the coefficient of y⁴ is −3/8+(3/4)b².

*Own program* (saddles, both descending and both ascending separatrices of every saddle, on the sphere in ℝ³; N−4 points separated near ∞), N = 4,…,13: for η = 0.03 and 0.01 the maximum at Y = 0 has degree two and its two saddles have the same two ends, also after a perturbation of size 10⁻⁶. For η = 0.1 and N = 4,…,8 its degree is four; so "small η" cannot be omitted. For N = 4 the degrees are (2,6).

## 4. S3

1. *From the statement alone* I found the same construction (an invariant circle through exactly one point a, mirror pairs, at most one more point at the pole) and the same threshold. The numbers were recalculated: h′(1)/h(1) → (n+1)(n+2)/2; −∂_θ²U(s) = h′(1)/(4h(1)); Λ = (2n+1)(1−(2n+1)/(2N)); differences (n²−5n−2)/8 for N = 2n+1 and (n+1)(n−6)/8+1/(4(n+1)) for N = 2n+2. Correct; positive for n ≥ 6. R > 0 on [−1,1], deg R = n, so β_j ≠ 0 and the points are finite; A has N points; ρ² > 0. The circle is invariant because Re[ζ/(ζ−β)−β̄ζ/(1−β̄ζ)] = 1 on |ζ| = 1. Correct.
 *Own computations.* N = 13, ε = 2 (Σw_j² = −13.2 with s at infinity): both descending separatrices, integrated in quadruple precision without using the invariance, end at a. N = 14, ε = 0.05: here |Σw_j²| = 14.095 is so close to 14 that quadruple precision is not enough to follow the curve (lateral amplification); the invariance (normal component < 10⁻⁴⁸) and the monotonicity were checked with 50 digits.
2. **The word "isthmus".** The proof gives an open set of configurations with a loop saddle s. For N ≥ 4 it is not known that almost every configuration is Morse–Smale, so an ascending separatrix of s might come from a saddle; then e_s is not an edge between two maxima. Add one sentence: "Let K be the union of the closures of all ascending separatrices. K is connected, K∩J_s = {s}, and both components of S²∖J_s contain a local maximum; so s lies on an isthmus of K, whether or not A is Morse–Smale." *Reasons:* K is the complement of the N basins; these are disjoint open discs, so their union has trivial first homology, and by Alexander duality K is connected. The curves of J_s∖{s,a} lie in B(a). The ascending separatrix of s that enters a component of S²∖J_s comes from a critical point there; if this is a saddle, continue with one of its ascending separatrices, which cannot cross J_s; U increases, so a maximum is reached. For the examples with N = 12, 13, 14 both ascending separatrices of s come from nondegenerate maxima, so there e_s is an edge, on an open set of configurations.
3. *"n ≥ 6 is also necessary (linear program; not used)."* This is true for every loop that is a circle, with a short proof. Let J_s be the circle |z| = 1, a simple point a ∈ J_s. Re(zP′/P) is constant on |z| = 1; comparison of the Fourier coefficients gives Σb_i^l = Σ(1/c̄_j)^l for all l ≥ 1, b_i the points inside and c_j the points outside. So the points inside are the mirror images of the points outside, up to points at the pole, and N ≥ 2n+1, n the number of pairs. On J_s, e^U = const·g, g = sin(θ/2)T(θ) with a positive trigonometric polynomial T of degree n (a at θ = 0), and g′ = −sin((θ−θ_s)/2)R(θ) with a trigonometric polynomial R ≥ 0 of degree n. So −U″(s) = R(θ_s)/(2g(θ_s)) and 2g(θ_s) = ∫_0^{2π}|sin((θ−θ_s)/2)|R dθ. The maximum of R(θ_s)/∫|sin((θ−θ_s)/2)|R over R ≥ 0 of degree n is (n+1)(n+2)/8 (make R even about θ_s; then R is a nonnegative polynomial in cos(θ−θ_s), and the value of the Christoffel function for the weights (1−c)^{∓1/2} at the end point is explicit). A saddle needs −U″(s) > Λ. So n ≥ 6 and N ≥ 13. If a has multiplicity m on a great circle and N is odd, the same bound holds with n = (N−1)/2, because then |sin(θ/2)|^{m−1}R is again a nonnegative trigonometric polynomial of degree (N−1)/2.

## 5. S3 for N = 12

**Proposition.** *There is a nonempty open set of configurations of 12 points with a loop saddle.*

*Idea.* Let a be a double point on the invariant circle, not antipodal to s, with 5 mirror pairs. For a point a of multiplicity 2 the supremum of −U″(s) is 6.125 > N/2 = 6 (numerically; it is attained for s ≠ −a). Then make a corner at a and split a into two points.

*Step 1 (exact example with a double point).* Stereographic coordinate w with s = ∞. Let a = 1/5 and
 T(w) = w¹⁰+(2/5)w⁹−(593/100)w⁸−(147/50)w⁷+(499/25)w⁶+(35/4)w⁵−(139/10)w⁴−(343/50)w³+(211/50)w²+(51/25)w+9/25, P = (w−a)²T, U_0 = log|P|−6log(1+|w|²).
The coefficients of w¹¹ and w¹⁰ in P are 0 and −121/20. So Σw_j = 0 and S_2 = Σw_j² = 121/10 > 12: s = ∞ is a nondegenerate saddle, and its descending separatrices leave in the directions ±1. Next (1+x²)P′−12xP = (x−a)M(x) with
 500M = 12050x¹⁰+3238x⁹−71400x⁸−18385x⁷+129723x⁶+31539x⁵−69129x⁴−16550x³+10942x²+2648x+156.
**M has no real zero** (Sturm's theorem, exact arithmetic), M(0) > 0. So M > 0 on ℝ. Hence T > 0 on ℝ: M(a) = 2(1+a²)T(a), and at a real zero x_1 of T nearest to a, M(x_1) = (1+x_1²)(x_1−a)T′(x_1) ≤ 0. The zeros of T are simple (gcd(T,T′) = 1). On ℝ, U_0′(x) = (x−a)M(x)/((1+x²)P(x)) has the sign of x−a, and ∂_yU_0 = 0. So the two descending separatrices of s are (a,∞) and (−∞,a), and both end at a.

*Step 2 (first variation).* Let P_ε = (w−a)²(T(w)+iε(w−a)), ε > 0 small. S_1 and S_2 are unchanged. Put v(w) = (w−a)/T(w). Near ℝ, log|1+iεv| = −ε Im v+O(ε²), and on ℝ, Im v = 0 and ∂_yIm v = v′(x). So the descending separatrices are y = εη(x)+O(ε²) with (U_0′η)′ = −κU_0′η−v′, where κ = 24/((1+x²)²U_0′), because ∂_y²U_0 = −24/(1+x²)²−U_0″. With E(x) = exp∫_a^xκ this is (E·U_0′η)′ = −Ev′. E is smooth and positive, E(a) = 1, E′ = κE has the sign of x−a, and E = O(|x|^μ) with μ = 24/(12+S_2) < 1.

*Step 3 (corner at a).* In the chart z = 1/w at s = ∞ the unstable manifold is Im z = c_ε(Re z)²+…, c_ε = O(ε), so Im w → −c_ε on it; hence η is bounded, and E·U_0′η = O(|x|^{μ−3}) → 0 at ±∞. Near a, U_0′ ≈ 2/(x−a); let θ^± be the slopes of η at a from the right and from the left. Integration, and by parts with v(a) = 0, Ev → 0, gives
 θ^+ = −½∫_a^∞E′v dx < 0, θ^− = +½∫_{−∞}^aE′v dx > 0,
because v and E′ both have the sign of x−a. So for small ε > 0 both separatrices arrive at a from below the real axis, in the directions εθ^+ +O(ε²) and π+εθ^− +O(ε²). (They depend smoothly on ε: in polar coordinates at a the curves satisfy dϑ/dr = smooth function, up to r = 0.)

*Step 4 (splitting).* Fix such an ε and replace (w−a)² by (w−a)²+δ². S_1 = 0, S_2 > 12 for small δ. With w−a = re^{iϑ}, ∂_ϑlog|(w−a)²+δ²| = −2δ²r²sin2ϑ/|(w−a)²+δ²|². So up to a term that changes ϑ by O(r_1) in r ≤ r_1, the flow turns ϑ towards −π/2 in −π < ϑ < 0. Choose r_1 small, then δ small: both separatrices enter r < r_1 with ϑ in a compact subset of (−π,0) and keep this property down to r = Cδ. In the variable (w−a)/δ the field converges to −∇log|ζ²+1|, for which the lower half-plane is the basin of −i. So both separatrices end at the point a−iδ. The 12 points are different, and s = ∞ is a loop saddle. As in S3(iv) this persists under small changes of all points. ∎

*Check.* ε = 10⁻¹³, δ = 10⁻⁹, quadruple precision: both separatrices end at a−iδ. For the double point the measured slopes at a are −5.00166347·10⁹ε and 3.41915788·10¹⁰ε, the formulas of step 3 give −5.00166513·10⁹ and 3.41915674·10¹⁰. The two ascending separatrices of s end at nondegenerate maxima near 0.017±1.880i. The same ends were obtained with a tolerance smaller by the factor 10⁻³. The loop is very unstable: a change of A of size ε turns the directions of arrival by about 10¹⁰ε; for ε = 10⁻¹¹, δ = 3·10⁻⁸ it is lost.

## 6. N ≤ 11 (evidence, no proof)

- *Loops on a great circle.* Let a have multiplicity m on the circle, k = (N−m)/2 mirror pairs, s anywhere on the circle. The supremum D of −U″(s) is given by a Christoffel function with one balance condition; computed for all m and all positions of s. The best values are (N+1)(N+3)/32 for odd N (proved in Section 4, item 3) and (N+2)²/32 for even N (to all computed digits). A loop saddle needs D > N/2:

| N | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D | 1.125 | 1.5 | 2 | 2.5 | 3.125 | 3.75 | 4.5 | 5.25 | **6.125** | 7 | 8 |
| N/2 | 2 | 2.5 | 3 | 3.5 | 4 | 4.5 | 5 | 5.5 | **6** | 6.5 | 7 |

 So for N ≤ 11 there is no loop of this kind, and N = 12 is the first case.
- *Loops without symmetry.* Maximization of |Σw_j²|/N (s at infinity; a loop saddle needs a value > 1) over configurations for which both curves reach s from a, by random walks that start at the symmetric configuration, each followed by an ascent. N = 11: 25 walks without any symmetry (a of weight 3, to be split) and 18 walks in the class symmetric under w ↦ −w all ended below 0.907; the value of the class of circles is 10/11 = 0.909. For N = 12 (a double point) the same program passes 1, up to 1.037, and stays below the value 1.042 of the circles. This explores a neighbourhood of the circles, not all configurations.
- So I expect that isthmuses occur exactly for N ≥ 12. A proof would need the inequality N+|Σw_j²| ≤ (N+2)²/8 for every loop saddle; I do not have one.

## 7. Wording for the sheet N069

The case N = 3 is settled by `skeleton-sphere-three`; so the sentences on N = 3 in Section 8 of the audit (three maps, "still open: the digon with a loop") must be replaced by its result. The marks [S1], [S2] can be removed, and [S3] for N ≥ 13. The sentence for N = 12 needs a second reader first.

```latex
\textbf{Vertices of degree one do not occur, degree two and isthmuses do.} Let $N\ge2$. Almost surely all critical points of $V$ are
nondegenerate; then at least two trajectories from every local maximum end at saddles, so every vertex of the skeleton has degree at least
two. If both descending separatrices of a saddle end at the same $a_i$, then each of the two domains bounded by them contains another point
of the configuration. For every $N\ge4$, with positive probability some vertex has degree exactly two, and its two edges separate the same
two basins. (Take the zeros of $1-(\frac N2-\eta)Y^2+N\sqrt{\frac{N-2}6}\,Y^3-\frac{N(N-2)}8Y^4$ with small $\eta>0$ and $N-4$ points near
$\infty$; the vertex is $Y=0$.) For every $N\ge13$, with positive probability the skeleton has an isthmus: there are explicit configurations
for which a circle through exactly one $a_i$ consists of $a_i$, a saddle and its two descending separatrices, and this persists under small
changes. % after a second reader of second_check_S.md, Section 5: replace "$N\ge13$" by "$N\ge12$" and add
% "(for $N=12$ the loop is a small perturbation of a circle through a double point)"

\noindent\emph{Still open for $N\ge4$:} the classification of the skeletons; whether almost every configuration is Morse--Smale; whether
isthmuses occur for $4\le N\le12$. % then: $4\le N\le11$
```

*Avoid:* "isthmuses are impossible for small N" (only N ≤ 3 is proved); "the loop saddle is seen in simulations" (its probability is positive but extremely small).

## 8. Remark on the files

The programs of this check are not in the repository; the exact example of Section 5 is given in full above, so that the certificate can be repeated in a few lines of computer algebra.
