Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1) of `blind_statements_A2.md` (N108, d = 3)

Read: the statements file (md5 41446eab4cee3fcee13bb52d81468c77), the rules, the sheet `problems/N108-*/problem.tex` and the paper `paper/projection-body-fixed-points-3d/main.tex` (both allowed). No other file of the target folder was opened. There is no hints file and no hint was asked for. The sheet contains an outline of a proof of D1(a) ("tenth pass"); so D1(a) is not blind in the strict sense.

## Verdicts

| Statement | Verdict | Level |
|---|---|---|
| D1(a), base not a parallelogram | PROVED (Section 4) | 1 |
| D1(b), parallelepipeds | in work | 1 |
| D2 | proved from D1 (Section 3), so it has the verdict of D1 | 1 |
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

**4.1. The measure near the pole.** Let U = {|v'| < η|v_3|}, v = (v',v_3), M_j = int_U |v_3| dN_j -> 1, and let α_j be the law of a = v'/v_3 on U with the weight |v_3|/M_j. α_j -> δ_0, and α_j has no atoms. For p = ω(a,1), p' = ω'(a',1) in U, e = (w,s), e' = (w',s') outside U put d = w - sa, d' = w' - s'a'. Then p x e = ω (a,1) x (d,0), and
 (4.2) (p x e) x (p' x e') = ωω' det(d,d') (o,1), o = the common point of the lines a + Rd and a' + Rd'.
Use (4.1) with Φ = |v_3| 1_U. The left side tends to 32D. The quadruples with exactly one of v1, v2 and exactly one of v3, v4 in U contribute, by (4.2) and Fatou's lemma, at least 8*4*D in the limit (for det(w,w') != 0 we have o -> 0). So all other quadruples together contribute o(1), and for |ψ| <= 1, uniformly,
 (4.3) E_{α_j} ψ = (1/D) int |det(d,d')| ψ(o) 1{|o|<η} dα_j(a) dα_j(a') dN_j(e) dN_j(e') + o(1), e, e' outside U.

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
