Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1) of `blind_statements_A2.md` (N108, d = 3)

Read: the statements file (md5 41446eab4cee3fcee13bb52d81468c77), the rules, the sheet `problems/N108-*/problem.tex` and the paper `paper/projection-body-fixed-points-3d/main.tex` (both allowed). No other file of the target folder was opened, and no literature search was made. (A first run on 22 December, 10:09 PT, only read these files and stopped; this report was written from 13:55 PT, first version 13:58 PT.) There is no hints file and no hint was asked for. The sheet contains an outline of a proof of D1(a) ("tenth pass"); so D1(a) is not blind in the strict sense.

## Verdicts

| Statement | Verdict | Level |
|---|---|---|
| D1(a), base not a parallelogram | PROVED (Section 4) | 1 |
| D1(b), parallelepipeds | OPEN: not proved here; an exact identity, a lemma, a route and the gap are in Section 5 | 1 |
| D2 | OPEN: proved only as a consequence of D1 (Section 3); by D1(a) it holds away from parallelepipeds, and the rest is equivalent to D1(b) (5.5) | 1 |
| D3 | PROVED (Section 1) | 1 |
| D4 | PROVED (Section 2) | 1 |

## 0. Notation

K is the zonoid of the even measure N: h_K(x) = int |x.v| dN(v). Functions of v that are even and homogeneous of degree 1 may be integrated against N without normalising v. The volume of a zonoid and the area of its projection are
 (0.1) |K| = (4/3) int^3 |[v1 v2 v3]| dN^3,  h_{ΠK}(u) = 2 int^2 |u.(v1 x v2)| dN^2.
So ΠK is the zonoid of the measure "2 |v1 x v2| at the direction of v1 x v2", and by (0.1) for ΠK
 (0.2) h_{Π²K}(x) = 8 int^4 |x.((v1 x v2) x (v3 x v4))| dN^4,  |ΠK| = (32/3) int^6 |[v1 x v2, v3 x v4, v5 x v6]| dN^6.
(0.1) holds for finite sums of segments [-a v, a v] (count parallelepipeds and parallelograms), and in general by weak approximation, since the integrands are continuous.

## 1. D3: PROVED

By Cramer's rule [v2v3v4]v1 - [v1v3v4]v2 + [v1v2v4]v3 - [v1v2v3]v4 = 0. The product with v5 x v6 gives q1+q2+q3+q4 = 0.

(1) *Four numbers with sum 0.* Sum |q_i| - |q1+q2| - |q1+q3| - |q1+q4| = 2m. Indeed, the left side is invariant under permutations and under q -> -q, because |q1+q2| = |q3+q4| and so on. If at most one of the q_i is positive or at most one is negative, say q1 >= 0 >= q2, q3, q4, then the left side is 2q1 - (3q1 + q2 + q3 + q4) = 0. If two are positive and two are negative, let q1 be the one with the largest modulus, q1 > 0, q2 > 0 > q3, q4. Then |q3|, |q4| <= q1, and |q3|+|q4| = q1+q2 gives |q3|, |q4| >= q2; so m = q2, and the left side is 2(q1+q2) - (q1+q2) - (2q1 - |q3| - |q4|) = 2q2.

(2) *Integrals.* Each int^6 |q_i| dN^6 is (int^3 |[v1v2v3]|)^2 = (9/16)|K|^2. From (v1 x v2) x (v3 x v4) = [v1v3v4]v2 - [v2v3v4]v1 we get [v1 x v2, v3 x v4, v5 x v6] = -(q1+q2). A permutation of v1,...,v4 permutes the q_i up to a common sign; so int |q1+q_j| = (3/32)|ΠK| for j = 2, 3, 4 by (0.2).

(3) Integration of (1): (9/4)|K|^2 - (9/32)|ΠK| = 2 int^6 m dN^6. Multiply by 32/9. QED

## 2. D4: PROVED

N is the generating measure of K = c^{-1}Π(ΠK), so N = S_{ΠK}/(2c) by the uniqueness of the even generating measure. K is not a prism; so N vanishes on every great circle, and it has no atoms. For small |t| let v_t = v + tξ(v). Then ∫Φ dN_t = ∫Φ(v_t)(1+tρ) dN.

(1) *Null sets.* The following sets are N^k-null: {[v1v2v3] = 0}, because for v1 != ±v2 the vector v3 would lie on the great circle through v1, v2; hence {q_i = 0}; and {[v1 x v2, v3 x v4, v5 x v6] = 0}: outside a null set the planes of (v1,v2) and (v3,v4) are different and meet in one line R p, and [.] = 0 means that p lies in the plane of (v5,v6); for v5 != ±p this puts v6 on the great circle through v5 and p.

(2) *Differentiability.* The function m is even and homogeneous of degree 1 in each v_i (each q_i contains each v_j exactly once; a change of the sign of one v_j changes all q_i to -q_i), so W(N_t) = int^6 m(v_t,1,...,v_t,6) prod(1+tρ(v_i)) dN^6. By 1(1), m = (1/2)(sum|q_i| - |q1+q2| - |q1+q3| - |q1+q4|). So the integrand is Lipschitz in t, uniformly in the v_i, and by (1) it is differentiable at t = 0 for almost all (v1,...,v6). By dominated convergence W(N_t) is differentiable at 0. The same argument applies to |K_t| = (4/3) int^3 |[v1v2v3]| dN_t^3 and to |ΠK_t|, by (0.1), (0.2). The derivatives may be computed by the product rule, one variable at a time.

(3) *d|ΠK_t|/dt = 2c d|K_t|/dt at t = 0.* All six variables in (0.2) are equivalent (exchange v1, v2, or permute the three pairs). So d/dt |ΠK_t| = (32/3)*6*d/dt int |[v1 x v2, v3 x v4, v5 x v6]| dN_t(v1) dN(v2)...dN(v6). By (0.2) and Π²K = cK the integral is (1/8) int h_{Π²K}(v1 x v2) dN_t(v1)dN(v2) = (c/8) int |[v1v2v3]| dN_t(v1)dN(v2)dN(v3), and the derivative of the last integral is 1/3 of the derivative of int^3 |[v1v2v3]| dN_t^3 = (3/4)|K_t|. So the factor is (32/3)*6*(c/8)*(1/3)*(3/4) = 2c.

(4) By D3, W(N_t) = (9/64)(8|K_t|^2 - |ΠK_t|). So dW/dt = (9/64)(16|K| - 2c) d|K_t|/dt = (9/32)θ d|K_t|/dt. QED

*Reformulation.* |ΠK| = c|K| for a solution (paper, (2.4)), so W(N) = (9/64)θ|K|, and D4 says
 (2.1) dW/dt = 2 (W/|K|) d|K_t|/dt: a solution is a critical point of W/|K|^2.

## 3. D2 follows from D1

|AK| and c change by the factor |det A| if K is replaced by AK, since Π²(AK) = |det A| A Π²K. The space of origin-symmetric convex bodies modulo linear maps is compact for d, Π is continuous on it, and limits of solutions are solutions. The prisms form a compact set, as C -> C x [-1,1] is continuous on the compact space of planar bodies C = -C modulo linear maps.

*First part.* Otherwise there are solutions K_j that are not prisms and prisms L_j with d(K_j, L_j) -> 1. For a subsequence L_j -> L, a prism, so d(K_j, L) -> 1. This contradicts D1 for L.
*Second part.* Otherwise there are solutions K_j that are not prisms with c_j/|K_j| -> 8. For a subsequence K_j -> K modulo linear maps, and K is a solution with c = 8|K|. So K is a prism, and d(K_j, K) -> 1 contradicts D1. QED

## 4. D1(a): PROVED (base C not a parallelogram)

(0.2) and the uniqueness of the generating measure give, for a solution and every even Borel function Φ >= 0 that is homogeneous of degree 1,
 (4.1) c int Φ dN = 8 int^4 Φ((v1 x v2) x (v3 x v4)) dN^4.

Suppose that D1 is false for L = C x [-1,1], C not a parallelogram. Then there are solutions K_j -> L that are not prisms (after linear maps). Their measures N_j converge weakly to N_L = ν + (δ_{e3}+δ_{-e3})/2, where ν is an even measure on the unit circle of the plane R^2 of C, h_C(x) = int |x.w| dν(w). ν is not concentrated on two pairs ±w1, ±w2. N_j has no atoms. J is the rotation of R^2 by a right angle, det(w,b) = Jw.b, D = int int |det(w,w')| dν^2. By (0.1), |L| = 4D, so c_j -> 8|L| = 32D.

**4.1. The measure near the pole.** Let η_0 > 0 be small, U = {|v'| < η_0|v_3|}, v = (v',v_3), M_j = int_U |v_3| dN_j -> 1, and let α_j be the law of a = v'/v_3 on U with the weight |v_3|/M_j. α_j -> δ_0, and α_j has no atoms. For p = ω(a,1), p' = ω'(a',1) in U, e = (w,s), e' = (w',s') outside U put d = w - sa, d' = w' - s'a'. Then p x e = ω (a,1) x (d,0), and
 (4.2) (p x e) x (p' x e') = ωω' det(d,d') (o,1), o = the common point of the lines a + Rd and a' + Rd'.
Use (4.1) with Φ = |v_3| 1_U. The left side tends to 32D. The quadruples with exactly one of v1, v2 and exactly one of v3, v4 in U contribute, by (4.2) and Fatou's lemma, at least 8*4*D in the limit (for det(w,w') != 0 we have o -> 0 in probability). So all other quadruples together contribute o(1), and so does the part with |o| >= η_0; for |ψ| <= 1, uniformly,
 (4.3) E_{α_j} ψ = (1/D) int |det(d,d')| ψ(o) 1{|o|<η_0} dα_j(a) dα_j(a') dN_j(e) dN_j(e') + o(1), e, e' outside U.

**4.2. Rescaling.** Θ(a) = min(1,|a|^2), S_j(R) = inf_z E_{α_j} Θ((a-z)/R). S_j is continuous and nonincreasing, S_j(R) -> 1 for R -> 0 (no atoms), and S_j(R) -> 0 for j -> infinity, R fixed. For σ in (0,1/2), chosen below, let S_j(R_j) = σ, with a minimiser z_j; R_j, z_j -> 0. Let β_j be the law of b = (a-z_j)/R_j. For a subsequence β_j -> β on R^2 compactified by the circle of directions at infinity. As E Θ(b) = σ, the mass β_∞ at infinity is <= σ.
*No mass at infinity.* Let b be near the infinite point in the direction u, b' bounded, w not parallel to u, det(w,w') != 0. Then the line b + Rd is far from 0 and o is far from 0. So (4.3) gives β_∞ >= 2 β_∞ (1-β_∞) min_u p(u), p(u) = 1 - Y_u/D, where Y_u is the integral of |det(w,w')| over the pairs with w parallel to u. The pairs with w parallel to u and those with w' parallel to u are disjoint where det != 0; so 2Y_u <= D, with equality only if ν lives on Ru and one further direction. This is excluded, and Y_u > D/4 for finitely many u only; so p(u) >= 1/2 + κ_1, κ_1 > 0. If (1-σ)(1+2κ_1) > 1, then β_∞ = 0.
So β is a probability law on R^2. By (4.3), for independent b, b' with the law β and (w,w') with the density |det(w,w')|/D with respect to ν^2,
 (4.4) o = [det(w,b)w' + det(b',w')w]/det(w,w') has the law β.
β is not a point mass, since E_β Θ(b-z) >= σ for all z.

**4.3. A spectral inequality.** For δ >= 0 let A_s be the operator on L^2(ν) with the kernel |det(w,w')|^s 1{|det(w,w')| >= δ} (for δ = 0: 1{det != 0}).
*Lemma 4.1.* (i) 2ρ(A_{1/2})^2 > D for δ = 0 (ρ is the spectral radius). (ii) ρ(A_{1-γ}A_γ) >= ρ(A_{1/2})^2 for δ > 0 and all real γ.
*Proof.* (i) |det(w,w')| = |z-z'|/2, where z = e^{2iφ} for w = e^{iφ}. The kernel |z-z'|^{1/2} is conditionally negative definite (Schoenberg). So A_{1/2} is <= 0 on the functions with mean 0, and it has exactly one positive eigenvalue ρ, with an eigenfunction u, ||u|| = 1; let -μ_i <= 0 be the others. The kernel ρ u(w)u(w') - |det(w,w')|^{1/2} is continuous and positive semidefinite, with the eigenvalues μ_i; by Mercer's theorem sum μ_i = ρ int u^2 dν - 0 = ρ. So D = ||A_{1/2}||_{HS}^2 = ρ^2 + sum μ_i^2 <= ρ^2 + (sum μ_i)^2 = 2ρ^2. Equality holds only if one μ_i is not 0; then the kernel has rank 2 on supp ν. But for three pairwise non-parallel w_i in supp ν the matrix |det(w_i,w_k)|^{1/2} has the determinant 2|det(w1,w2)det(w1,w3)det(w2,w3)|^{1/2} != 0. So ν would live on two directions.
(ii) Let A = A_{1-γ}, B = A_γ, X = A_{1/2}; X(w,w')^2 = A(w,w')B(w,w'). By the Cauchy-Schwarz inequality X^2(w,w'') <= [(AB)(w,w'')(BA)(w,w'')]^{1/2}, by induction X^{2n}(w,w'') <= [(AB)^n(w,w'')(BA)^n(w,w'')]^{1/2}, and <1,X^{2n}1> <= <1,(AB)^n 1>^{1/2}<1,(BA)^n 1>^{1/2}. Take n-th roots; X is symmetric with a nonnegative eigenfunction for ρ(X). QED
For δ -> 0, A_{1/2} converges in the Hilbert-Schmidt norm. So there are δ, η, κ > 0 with (1-η)(2/D)ρ(A_{1-γ}A_γ) >= 1+κ for *all* real γ. Moreover, if δ is small,
 (4.5) ν{w' : |det(w0,w')| >= δ, |det(w,w')| >= δ} >= c > 0 for all unit vectors w0, w,
by compactness, because ν is not concentrated on two directions. We fix δ and η.

**4.4. Contradiction.** Let f be the characteristic function of β and g = 1-|f|, 0 <= g <= 1, g(0) = 0. By (4.4), ξ.o = ζ1.b + ζ2.b' with ζ1 = (ξ.w')/det(w,w') Jw, ζ2 = -(ξ.w)/det(w,w') Jw'. So |f(ξ)| <= E|f(ζ1)||f(ζ2)|, and
 (4.6) g(ξ) >= E[g(ζ1) + g(ζ2) - g(ζ1)g(ζ2)].
For x, y in [0,1] we have x+y-xy >= max(x,y), and x+y-xy >= (1-η)(x+y) if x, y <= η. Let g <= η on the disc of radius r/δ. For ξ = ρJw0, ρ <= r, we keep in (4.6) the term g(ζ1) only if |det(w,w')|, |det(w0,w')| >= δ, and g(ζ2) only if |det(w,w')|, |det(w0,w)| >= δ. With G(w,ρ) = g(ρJw) (g is even) and the symmetry in w, w' this gives
 (4.7) G(w0,ρ) >= (1-η)(2/D) int int |det(w,w')| G(w,kρ) dν(w)dν(w'), k = |det(w0,w')|/|det(w,w')| in [δ,1/δ],
over the pairs with |det(w,w')|, |det(w0,w')| >= δ. For γ in [0,2] let h_γ >= 0 be a bounded eigenfunction of A_{1-γ}A_γ for its spectral radius (Krein-Rutman); by (4.5) h_γ > 0. Let
 T_γ(ρ) = int h_γ(w) int_0^ρ G(w,s) s^{-γ-1} ds dν(w), I_γ = int int_0^r G(w,s)s^{-γ-1} ds dν(w).
(1) *If T_γ(r) < infinity, 0 <= γ <= 2, then I_{γ+τ} < infinity, with τ > 0 independent of γ.* Multiply (4.7) by h_γ(w0)ρ'^{-γ-1} and integrate over ρ' < ρ <= r. Since int_0^ρ G(w,kρ')ρ'^{-γ-1}dρ' = k^γ int_0^{kρ} G(w,s)s^{-γ-1}ds >= k^γ int_0^{δρ}..., and |det(w,w')|k^γ = |det(w0,w')|^γ|det(w,w')|^{1-γ}, we get T_γ(ρ) >= (1+κ)T_γ(δρ). So T_γ(ρ) <= Cρ^{2τ} with δ^{2τ} = 1/(1+κ), and int h_γ int_0^r G s^{-γ-τ-1} ds dν < infinity. So int_0^r G(w0,s)s^{-γ-τ-1}ds < infinity for some w0; by (4.7) for this w0 and (4.5), I_{γ+τ} < infinity.
(2) *T_0(r) < infinity.* Let T^ε be the integral as in T_0(r), but over s in (ε,r). As int_ε^r G(w,kρ')dρ'/ρ' >= int_ε^r G(w,s)ds/s - 2log(1/δ), (4.7) gives T^ε >= (1+κ)(T^ε - C). So T^ε <= C(1+κ)/κ for all ε > 0.
(3) By (2) and (1), I_τ, I_{2τ}, ... are finite as long as the exponent before the step is <= 2. So I_2 < infinity. But g(ξ) >= (1-|f(ξ)|^2)/2 = E(1-cos ξ.(b-b'))/2 >= c_u|ξ|^2 for small ξ in every direction u for which u.b is not constant almost surely. As β is not a point mass, there is at most one exceptional direction. So I_2 = infinity, a contradiction. QED

*Remarks.* For a parallelogram, (2/D)ρ(A_{1-γ}A_γ) = 1 for all γ and δ = 0: 4.2 and 4.3 fail exactly there, and (4.4) is solved by every product law. The proof uses only (4.1), c <= 8|K| -> 8|L|, and that N_j has no atoms.

## 5. D1(b), parallelepipeds: OPEN (not proved here)

What is proved, and where the argument stops. Let K_j be solutions that are not prisms, K_j -> the cube, N_j -> (1/2) sum_i (δ_{e_i}+δ_{-e_i}).

**5.1. An exact identity (proved).** For x in R^3 let q1 = (x.v1)[v2v3v4], q2 = -(x.v2)[v1v3v4], q3 = (x.v3)[v1v2v4], q4 = -(x.v4)[v1v2v3], sum 0, and m as in D3. As in Section 1, for every zonoid (3/16)(8|K|h_K(x) - h_{Π²K}(x)) = int^4 m(x;v) dN^4 =: μ_N(x) (this is also in the sheet). So for a solution
 (5.1) μ_N(x) = (3/16) θ h_K(x) for all x in R^3, θ > 0 if K is not a prism.
So μ_N(x)/h_K(x) does not depend on x. In particular μ_N(e_2) >= c_0 G, G = int_{S^2} μ_N dσ, with c_0 > 0 near the cube. *A contradiction follows, and D1(b) is proved, if*
 (5.2) μ_{N_j}(λ_j) = o(G_j) for some linear forms λ_j -> e_2.

**5.2. Why (5.2) should hold.** Write the points of N near e_1, e_2, e_3 as e = (1,y,z), (r,1,t), p = (a,b,1). In a quadruple p, p', (1,y,z), (r,1,t) two of the q_i are ±x_3 up to small errors, and the other two are x_1[p p' (r,1,t)] and x_2[p p' (1,y,z)], about -x_1(a-a') and x_2(b-b'). So for generic x the integrand m is of first order, about min(|x_1(a-a')|, |x_2(b-b')|) for one half of the signs of x; for x = e_2 it is at most min(|b|, |b'|, |y||[p p' (r,1,t)]|), of second order. `check_cube.py`: for random clusters of size ε, μ_N(x)/ε at generic x, and μ_N(e_k)/ε^2 and W/ε^2, converge to positive numbers.
*Measures with few atoms.* If N_j is the cube measure plus a small mass s on the coordinate planes, then μ_N(e_k) = O(s^3), and at generic x there is a positive term of order s^2 as soon as two different planes are charged. So (5.1) leaves only one plane, that is, a prism to leading order.
*The one dangerous case.* μ_N(e_2) is comparable with G only if b is as small as the products y(a-a'), and the same for all three coordinates (a cyclic pattern of large and small deviations). For the typical points this is excluded by the following lemma.

**5.3. Lemma 5.1 (proved).** *Let the clusters be cones of opening η_j -> 0 with N_j(outside) -> 0, let a have the median 0, and let t_j > 0 be such that b/t_j is tight. Then (y-y')(a-a')/t_j -> 0 in probability, where p = (a,b,1), p' and (1,y,z), (1,y',z') are independent points of the clusters 3 and 1. The same holds for every permutation of the coordinates.*
*Proof.* Write t = t_j, η = η_j. As in 4.1, up to o(1) in total variation (a,b) has the law of the common point (A,B) of the line through p and (1,y,z) and the line through p' and (r,1,t'), all four points independent. (The pairs (e,e') near the same axis have |det(d,d')| -> 0.) With
 y~ = (y-zb)/(1-za), β^ = (b-ya)/(1-za), r~ = (r-t'a')/(1-t'b'), α' = a' - r~b'
the lines are B = β^ + y~A and A = α' + r~B; α' is independent of (p, y, z).
(1) B/t is tight and |y~ r~| <= 4η^2; so B/t = β^/t + y~α'/t + o(1) in probability. Hence, for the characteristic functions, |E e^{iξB/t}| <= E_{p,y,z}|E_{α'} e^{iξ y~α'/t}| + o(1). The left side is close to 1 for small ξ, uniformly in j; so y~(α'-α'')/t is tight, α'' an independent copy. Since r~b'/t -> 0 and zb(a'-a'')/t -> 0, also y(a'-a'')/t is tight, and so is ya/t, because a has the median 0.
(2) Therefore β^ = b-ya+o(t), y~α' = ya'+o(t) and A = a'+o(t), so B - τA = (b-ya) + (y-τ)a' + o(t) in probability, uniformly for |τ| <= 2η. Let s(ξ) = sup_{|τ|<=2η} |E e^{iξ(b-τa)/t}| and f_a(ξ) = E e^{iξa}. Since y is independent of p and p', s(ξ) <= s(ξ) sup_τ E_y|f_a(ξ(y-τ)/t)| + o(1). For small |ξ| we have s(ξ) >= |E e^{iξb/t}| >= 1/2; so there are τ_j with E_y(1-|f_a(ξ(y-τ_j)/t)|) -> 0. Because (1-|f(u-v)|)^{1/2} <= C[(1-|f(u)|)^{1/2} + (1-|f(v)|)^{1/2}] for characteristic functions, E_{y,y'}(1-|f_a(ξ(y-y')/t)|) -> 0 for all small ξ. Integration over ξ gives the claim. QED

**5.4. The gap.** Lemma 5.1 controls the typical size of the deviations. (5.2) is a statement about integrals, and I have not proved it. Missing is a bound o(G) for two kinds of quadruples: (i) two points near e_1 and two near e_2 (or e_3 and e_2), where m at e_2 is only bounded by min(|y||t-t'|, |z-z'|) and rare large deviations can matter; (ii) quadruples with points outside the three clusters, whose mass tends to 0, but not faster than the deviations. So Section 5.2 is a heuristic argument, not a proof, and D1(b) stays open in this report.
*Note (not checked in detail, not used).* For (i), and for the main quadruples p, p', (1,y,z), (r,1,t), rare large deviations seem to be harmless: let t* be the largest scale at which the product, for example |y||t-t'|, exceeds t* with a probability >= δ. Above t* one gains the factor δ. Below t* the contribution is O(t*), and by Lemma 5.1 the third deviation z is not tight at the scale t*, which should give G/t* -> infinity through a bound G >= c int P(|y|>s)P(|z|>s) ds. This needs such lower bounds for G, which I have only sketched. For (ii) I have no written argument. A plan: sort all points of N by their largest coordinate instead of using small cones, so that no point is outside the clusters; the deviations are then <= 1 and small in mean. Most types of quadruples then seem to have simple bounds by products of independent deviations. The types with two points near e_3, one near e_1 and one near e_2, with three near e_1 and one near e_2, and with two near e_1 and two near e_2 (and their mirror images) need Lemma 5.1. The lower bounds for G have to be proved in this setting.

**5.5. Consequences without D1(b) (proved).** D2 holds away from parallelepipeds: for every δ > 0 there is ε > 0 such that d(K,L) >= 1+ε for every solution K that is not a prism and every prism L with d(L, cube) >= 1+δ. If solutions K_j that are not prisms satisfy c_j/|K_j| -> 8, or d(K_j,L_j) -> 1 for prisms L_j, then d(K_j, cube) -> 1. (Section 3, with D1(a) only.) So D2 is equivalent to D1(b).

## 6. Numerical checks (`code_blind_A2/`; no part of the proofs)

* `check_D3_D4.py`: D3 for random zonotopes with 4, 5, 6 generators (for 4 and 5 generators both sides vanish, since m = 0 if two of the six vectors are equal up to a factor; for 6 generators 1491.208659 on both sides); and the first step of 2(3), the derivative of |ΠK_t| for a random variation.
* `check_spectral.py`: Lemma 4.1 for random measures with 2, 3, 4, 6, 12 directions: 2ρ(A_{1/2})^2/D >= 1, with 1.000000 for two directions, and ρ(A_{1-γ}A_γ) >= ρ(A_{1/2})^2.
* `check_cube.py`: the orders of μ_N and W near the cube used in 5.2.
