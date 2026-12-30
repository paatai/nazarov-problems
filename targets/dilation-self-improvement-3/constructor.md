Curated by Paata Ivanisvili

# N104: the sharp dilation inequality (1.3) from the dimension-free one (1.1), and conversely

30 December 2026, constructor. *Version 2: the audited text (`constructor_v1_audited.md`, md5 819f63e610b14709c93263ee77160b27) with the fixes C1 to C4 of the hostile audit, carried out by the integrator; list in Section 13. No theorem and no proof changed.*

Bobkov and Nazarov [BN07, introduction] write that the sharp inequality (1.3) |A|^{1/n} ≥ δ|A_δ|^{1/n}+(1−δ)|K|^{1/n} becomes the dimension-free inequality (1.1) |A| ≥ |A_δ|^δ|K|^{1−δ} for n → ∞, and that it is not clear whether one can go in the opposite direction. Earlier derivations of (1.3) from (1.1) were not accepted, because (1.1) could be left out of them. Here (1.1) is a *hypothesis* on a measure μ with a dilation structure, not a theorem. From it (1.3) is derived for μ (Theorem 1); and conversely (1.3) for μ, in the given dimension, implies (1.1) for μ in all dimensions (Theorem 2). So for the class of homogeneous measures the hypothesis is necessary as well as sufficient. For the volume alone all these inequalities are theorems, and the statement that (1.1) is needed has no meaning; there (1.1) can be replaced by the Brunn–Minkowski inequality for convex bodies, which the proof derives from (1.1).

**Claims.** All are proved below; the numerical tests in Section 11 are not used.
1. (Theorem 1, Corollary 1) Let μ be homogeneous of degree α on an open convex cone Γ ⊂ R^n. If (1.1) holds for μ⊗Leb_m, m = 0, 1, 2, …, for caps and for one parameter δ_0, then the sharp inequality holds for μ with the exponent 1/α, for all sets and all δ. Volume is the case α = n. If the powers μ^{⊗k}⊗Leb_m are used, it is enough that |A| ≥ c_N|A_{δ_0}|^{δ'}|K|^{1−δ'} for caps, for one pair δ_0, δ' < 1, with any c_N, c_N^{1/N} → 1 (N the dimension): every non-trivial dimension-free inequality of this kind improves itself to the sharp one.
2. (Theorem 2, Corollary 2; Appendix) The converse is true: for a homogeneous measure μ the sharp inequality for μ, for caps and one δ, implies (1.1) for all μ^{⊗k}⊗Leb_m, all sets and all δ. The proof is short if μ has a positive, twice differentiable density; the general case is in the Appendix. So the sharp inequality in the given dimension and the dimension-free inequality in all dimensions are equivalent.
3. (Theorem 3) Weaker forms of (1.1) for the measures μ⊗Leb_m are not enough. For |x|^ddx on narrow cones the sharp inequality is false, but (1.1) is true with a constant arbitrarily close to 1 in all dimensions, with an exponent δ' > δ arbitrarily close to δ in all dimensions, with the constant 1 and the exponent δ in any given number of dimensions, and to first order at |A_δ| = |K| in all dimensions. Homogeneity is needed, too.
4. (Theorem 4) (1.1) in all dimensions, for caps and one parameter, characterizes log-concave measures. This is a converse of (1.2).
5. (Proposition 3) For |x|^ddx on the cone of half-angle ε, (1.1) with the constant 1 is true in dimensions N ≤ c_dε^{−2} and false for N ≥ C_dε^{−2}log²(1/ε).

## 1. Setting and results

|·| is length, volume or the Euclidean norm. Segments, and the core of a Borel set A in a convex set K,
A_δ = {x ∈ A : |Δ∖A| ≤ δ|Δ| for all segments Δ ⊂ K with x ∈ Δ}, 0 < δ < 1,
are as in the source: on segments one measures length. (Equivalently: |[x,y]∖A| ≤ δ|x−y| for all y ∈ K.) A *convex body* is a compact convex set with interior points. A *cap* of K is a set {x ∈ K : g(x) ≤ z}, g an affine function.

*Homogeneous measures.* Let Γ ⊂ R^n be an open convex cone with vertex 0; Γ = R^n is allowed. Let μ = p dx, p ∈ L¹_loc(Γ), p ≥ 0, μ ≠ 0, and let μ be homogeneous of degree α > 0:
μ(rE) = r^αμ(E) for r > 0 and Borel sets E ⊂ Γ.
Volume on R^n has p = 1, α = n. For k ≥ 1, m ≥ 0 let μ_{k,m} = μ^{⊗k}⊗Leb_m on Γ^k×R^m and μ_m = μ_{1,m}. For volume on R^n this is volume on R^{kn+m}.

*The inequalities for μ.*
(D) *Dimension-free inequality, with the parameter δ_0:* for all m ≥ 0, all convex bodies K ⊂ Γ×R^m, all Borel sets A ⊂ K
μ_m(A) ≥ μ_m(A_{δ_0})^{δ_0} μ_m(K)^{1−δ_0}.
(D*) *Weak dimension-free inequality for the powers:* there are δ_0, δ' ∈ (0,1) and c_N ∈ (0,1] with c_N^{1/N} → 1 (N → ∞), such that for all k ≥ 1, m ≥ 0, N = kn+m, all convex bodies K ⊂ Γ^k×R^m, all Borel sets A ⊂ K
μ_{k,m}(A) ≥ c_N μ_{k,m}(A_{δ_0})^{δ'} μ_{k,m}(K)^{1−δ'}.
(S) *Sharp inequality for μ:* for all convex bodies K ⊂ Γ, all δ ∈ (0,1), all Borel sets A ⊂ K with μ(A_δ) > 0
μ(A)^{1/α} ≥ δμ(A_δ)^{1/α}+(1−δ)μ(K)^{1/α}.
For volume on R^n, (D) is (1.1) in all dimensions ≥ n, and (S) is (1.3). (D*) with δ' = δ_0, c_N = 1 is (1.1), too; with δ' = 1, which is not admitted, it would be the trivial inequality μ(A) ≥ μ(A_{δ_0}). For a general μ all these inequalities may be true or false: (1.1) is now a hypothesis.

**Theorem 1.** Let μ be homogeneous of degree α. If (D) holds for one δ_0 and for caps A, or if (D*) holds for caps A, then (S) holds.

**Corollary 1.** Let δ_0, δ' ∈ (0,1), c_N^{1/N} → 1, and |A| ≥ c_N|A_{δ_0}|^{δ'}|K|^{1−δ'} for all N, all convex bodies K ⊂ R^N and all caps A of K. Then (1.3) holds for all n, all convex bodies K ⊂ R^n, all Borel sets A ⊂ K and all δ.

**Theorem 2.** Let μ be homogeneous with a positive, twice differentiable density p on Γ. If (S) holds for one δ and for caps A, then p is log-concave, and (D), (D*) hold for all A and all δ_0 = δ', c_N = 1. (The Appendix gives the same for every homogeneous μ, without smoothness.)

So for homogeneous measures the sharp inequality in the dimension n and the dimension-free inequality in all dimensions are *equivalent*: both are false whenever p is not log-concave, for example for p = |x|^d, d > 0. So for the class of homogeneous measures the hypothesis is necessary as well as sufficient. For the volume alone all these inequalities are theorems, and the statement that (1.1) is needed has no meaning; there (1.1) can be replaced by the Brunn–Minkowski inequality for convex bodies, which the proof derives from (1.1). Theorem 3 (Section 7) shows for this example how close to (1.1) one can be without getting (S).

*Structure of the proof of Theorem 1.* It is that of the passage from the log-concave form of the Brunn–Minkowski inequality to the inequality itself: (1.1) gives the log-concave form *for the measure μ* (Step 1, new), homogeneity gives the exponent 1/α (Step 2, classical), and the resulting inequality for convex bodies is the only property of μ that enters into the reduction to segments (Steps 3 and 4). No form of the Brunn–Minkowski inequality is quoted, also not for volume.

*The derivation for volume in short.* Let U_0, U_1 ⊂ R^n be convex bodies. Apply (1.1) with the parameter δ to K = {(x,t,y) ∈ R^{n+1+m} : 0 ≤ t ≤ 1, x ∈ (1−t)U_0+tU_1, |y| ≤ 1+ct/m} and to its cap t ≤ δη+1−δ, whose core contains the part t ≤ η. In the limit m → ∞, c → ∞, η → 0 one gets |δU_0+(1−δ)U_1| ≥ |U_0|^δ|U_1|^{1−δ}. Here U_0 and U_1 can be rescaled to volume 1; this gives |U_0+U_1|^{1/n} ≥ |U_0|^{1/n}+|U_1|^{1/n}. This inequality for convex bodies is all that is needed to reduce (1.3) to an inequality on segments, which is proved directly. For a homogeneous measure μ every step is the same, and the first one is possible only if (1.1) is true for μ.

## 2. Step 1: (1.1) for caps gives the log-concave Brunn–Minkowski inequality for μ

**Proposition 1.** Let (D) hold for caps, with one parameter δ_0. Then for all convex bodies U_0, U_1 ⊂ Γ and 0 ≤ λ ≤ 1
(1) μ((1−λ)U_0+λU_1) ≥ μ(U_0)^{1−λ}μ(U_1)^λ.

*Proof.* Let U_t = (1−t)U_0+tU_1 and S(t) = μ(U_t), 0 ≤ t ≤ 1. All U_t lie in the compact subset conv(U_0∪U_1) of Γ, p ∈ L¹_loc(Γ), and 1_{U_{t'}} → 1_{U_t} outside of the boundary of U_t as t' → t; so S is continuous. We show first
(2) S(1−δ_0) ≥ S(0)^{δ_0}S(1)^{1−δ_0}.
*Bodies of revolution.* Let c > 0, m ≥ 1, and
K = {(x,t,y) ∈ Γ×R×R^m : 0 ≤ t ≤ 1, x ∈ U_t, |y| ≤ 1+ct/m}.
The set {(x,t) : 0 ≤ t ≤ 1, x ∈ U_t} is the convex hull of U_0×{0} and U_1×{1}, and 1+ct/m is affine in t; so K is a convex body in Γ×R^{m+1}. Let 0 < η < 1, z = δ_0η+(1−δ_0), and let A = {(x,t,y) ∈ K : t ≤ z}, a cap of K. *The core A_{δ_0} contains all points of K with t ≤ η.* Indeed, let P, P' ∈ K have the heights t ≤ η and t'. If t' ≤ z, then [P,P'] ⊂ A. If t' > z, the part of [P,P'] outside of A has the relative length (t'−z)/(t'−t) ≤ (1−z)/(1−η) = δ_0, because this quotient increases in t and in t'.
With V_m(τ) = ∫_0^τS(t)(1+ct/m)^m dt we have μ_{m+1}(K∩{t ≤ τ}) = ω_mV_m(τ), ω_m the volume of the unit ball of R^m. So (D) says V_m(z) ≥ V_m(η)^{δ_0}V_m(1)^{1−δ_0}. Let m → ∞:
V(z) ≥ V(η)^{δ_0}V(1)^{1−δ_0}, V(τ) = ∫_0^τS(t)e^{ct}dt.
*The parameter c.* We have ce^{−cτ}V(τ) = ∫_0^{cτ}S(τ−u/c)e^{−u}du → S(τ) as c → ∞, for every τ ∈ (0,1]. Since cz = δ_0cη+(1−δ_0)c, multiplication by ce^{−cz} = (ce^{−cη})^{δ_0}(ce^{−c})^{1−δ_0} and c → ∞ give S(z) ≥ S(η)^{δ_0}S(1)^{1−δ_0}. For η → 0 we get (2).
*All λ.* For s, t ∈ [0,1] we have (1−λ)U_s+λU_t = U_{(1−λ)s+λt}. So (2), applied to (U_s,U_t) and (U_t,U_s), gives S((1−λ)s+λt) ≥ S(s)^{1−λ}S(t)^λ for λ ∈ {δ_0,1−δ_0} and all s, t ∈ [0,1]. The set of the λ ∈ [0,1] with this property is closed under (λ_1,λ_2,λ_3) ↦ (1−λ_3)λ_1+λ_3λ_2 and contains 0 and 1, so it is dense in [0,1]. As S is continuous, it is [0,1]. For s = 0, t = 1 this is (1). ∎

**Proposition 1*.** Let (D*) hold for caps. Then (1) holds for all convex bodies U_0, U_1 ⊂ Γ and 0 ≤ λ ≤ 1.
*Proof.* Let S(t) = μ(U_t) be as before and f = log S : [0,1] → [−∞,∞), a continuous function. Suppose that (1) is false for U_0, U_1, λ. Then f(0), f(1) are finite, and f(λ) < ℓ(λ) for the affine function ℓ with ℓ = f at 0 and 1. Let (t_0,t_1) be the component of {f < ℓ} that contains λ; f = ℓ at t_0, t_1. We replace U_0, U_1 by U_{t_0}, U_{t_1}. So we may assume that f = ℓ at 0 and 1, and f < ℓ on (0,1).
*A tilt.* Let u = 1−δ_0/2 > 1/2. For 0 < c < 1 let g_c(t) = f(t)−ℓ(t)+ct, and let a_c be a maximum point of g_c on [0,u]. As g_c(a_c) ≥ g_c(0) = 0, (ℓ−f)(a_c) ≤ c; since ℓ−f is continuous and positive on (0,u], a_c → 0 for c → 0. Fix c with a := a_c < 1/2. For M = g_c(a) = max_{[a,u]}g_c we have M ≤ ca < c = g_c(1).
*Bodies.* For an integer r > max_{[0,1]}|ct−ℓ(t)| let ρ_r(t) = 1+(ct−ℓ(t))/r, an affine function, positive on [0,1]; r log ρ_r(t) → ct−ℓ(t) uniformly as r → ∞. For k ≥ 1, m = rk let
K = {(X,t,y) ∈ Γ^k×R×R^m : a ≤ t ≤ 1, X ∈ U_t^k, |y| ≤ ρ_r(t)}, A = {(X,t,y) ∈ K : t ≤ u}.
U_t^k = U_t×…×U_t = (1−t)U_0^k+tU_1^k, so K is a convex body, and A is a cap. The core A_{δ_0} contains {(X,t,y) ∈ K : t ≤ 1/2}, because for a segment from such a point to a point with t' > u the part above u has the relative length (t'−u)/(t'−t) ≤ (1−u)/(1−1/2) = δ_0. With g_r = f+r log ρ_r we have μ_{k,m+1}(K∩{t ≤ τ}) = ω_m∫_a^τe^{kg_r(t)}dt, and the k-th root of ∫_Ie^{kg_r} tends to exp(max_Ig_r) as k → ∞. The dimension N = kn+m+1 is ≤ (n+r+1)k, so c_N^{1/k} → 1. So (D*) gives for k → ∞, and then for r → ∞,
max_{[a,u]}g_r ≥ δ'max_{[a,1/2]}g_r+(1−δ')max_{[a,1]}g_r, M ≥ δ'M+(1−δ')c.
As δ' < 1, M ≥ c, a contradiction. ∎

*Which information of (1.1) is used.* In both proofs the sets A are caps for which |A_{δ_0}|/|K| and |A|/|K| tend to 0. In Proposition 1 (1.1) is used near its case of equality, an exponential density on a half line, which bodies in high dimensions approach. In Proposition 1* one needs only that |A| is much larger than |A_{δ_0}| when |A|/|K| is exponentially small. The proof shows more: *if μ is not log-concave, then for every δ_0 there are κ > 0 and caps A of convex bodies K in spaces Γ^k×R^m of dimensions N → ∞ such that* μ_{k,m}(A) ≤ e^{−κN}μ_{k,m}(K) *and* μ_{k,m}(A∖A_{δ_0}) ≤ e^{−κN}μ_{k,m}(A). (Take for a_c the largest maximum point; then max_{[1/2,u]}g_r < max_{[a,1/2]}g_r and max_{[a,u]}g_r < max_{[a,1]}g_r for large r. That μ is log-concave if (1) holds is shown in Section 8.) So there is a dichotomy: either the sharp inequality holds, or nothing better than the trivial inequality μ(A) ≥ μ(A_{δ_0}) is true for small sets in all dimensions. Nothing is used about sets with |A_δ| near |K|; first-order information there is not sufficient (Theorem 3(c)).

## 3. Step 2: homogeneity gives the exponent 1/α

**Proposition 2.** Let μ be homogeneous of degree α and let (1) hold for all convex bodies in Γ and all λ. Then for all convex bodies U, V ⊂ Γ of positive measure and 0 < λ < 1
(3) μ(U+V)^{1/α} ≥ μ(U)^{1/α}+μ(V)^{1/α}, μ((1−λ)U+λV)^{1/α} ≥ (1−λ)μ(U)^{1/α}+λμ(V)^{1/α}.
Moreover α ≥ n.

*Proof.* This is the classical argument. Let u = μ(U)^{1/α}, v = μ(V)^{1/α}. The bodies U/u and V/v lie in the cone Γ and have measure 1. By (1) with λ = v/(u+v) the body (U+V)/(u+v) = (1−λ)U/u+λV/v has measure ≥ 1. So μ(U+V) ≥ (u+v)^α. The second inequality is the first one for (1−λ)U and λV. For the last statement take a Lebesgue point x of p with p(x) > 0, U = B(x,r), V = B(x,2r), λ = 1/2 and r → 0 in (3): (3/2)^{n/α} ≥ (1+2^{n/α})/2. As τ ↦ τ^{n/α} is strictly convex for n/α > 1, we get n ≤ α. ∎

For volume (3) is the Brunn–Minkowski inequality for convex bodies. Here it is a consequence of (1.1).

## 4. Step 3: reduction to segments, with (3) as the only tool

**Lemma A** (bisection; Payne–Weinberger, Lovász–Simonovits). Let n ≥ 2, let K ⊂ Γ be a convex body, C, F ⊂ K compact, z ≥ 0, c' > 0, μ(C) ≥ zμ(K), μ(F) > c'μ(K). There are convex bodies K = K_1 ⊃ K_2 ⊃ … with μ(K_j) > 0 whose intersection I is a point or a segment, such that μ(C∩K_j) ≥ zμ(K_j), μ(F∩K_j) > c'μ(K_j).
*Proof.* Let E_1, E_2, … be an enumeration of all sets {x : x_i = r_1, x_k = r_2} with i < k and rational r_1, r_2. Suppose K_j is constructed. If E_j does not meet the interior of K_j, let K_{j+1} = K_j. If it does, rotate a hyperplane around E_j; as μ has a density, the integral of 1_C−z over the part of K_j on one side of it is continuous, and after half a turn the sides are exchanged. So for some hyperplane H_j ⊃ E_j both parts of K_j have the same integral of 1_C−z with respect to μ; it is ≥ 0. The integral of 1_F−c' is positive for at least one of the two parts. Let K_{j+1} be this part (closed).
Suppose that I = ∩K_j has dimension ≥ 2. Then for some i < k the projection π(x) = (x_i,x_k) maps I onto a set with interior points; let (r_1,r_2) be a rational interior point of π(I) and E_j = π^{−1}(r_1,r_2). As (r_1,r_2) is an interior point of π(K_j), E_j meets the interior of K_j. H_j is the preimage of a line through (r_1,r_2), and I lies on one side of H_j. So π(I) lies on one side of a line through its interior point (r_1,r_2), a contradiction. ∎

**Lemma B** (needles). Let μ satisfy (3) and let K_j, I be as in Lemma A; for n = 1 let K_j = K = I be a segment. Let ν be a weak limit point of the probability measures μ|_{K_j}/μ(K_j). Then ν is a probability measure on I with ν(C) ≥ z, ν(F) ≥ c'. It is a point mass, or it has a density ψ with respect to length, ψ > 0 on an open interval and ψ = 0 outside of its closure, such that on this interval ψ^{1/(α−1)} is concave (α > 1), respectively ψ is constant (α = 1).
*Proof.* ν is carried by every K_j, so by I. As C and F are compact, ν(C) ≥ limsup μ(C∩K_j)/μ(K_j) ≥ z, and ν(F) ≥ c'. Let ν be no point mass, so I is a segment; let s be an affine function on R^n that is the length parameter on I. For an interval J ⊂ R write ν(J) for ν({s ∈ J}). Let J, J' be closed intervals with ν(int J), ν(int J') > 0, κ = 1/α. For large j the sets K_j∩{s ∈ J}, K_j∩{s ∈ J'} have positive measure, so they are convex bodies, and
(1−λ)(K_j∩{s ∈ J})+λ(K_j∩{s ∈ J'}) ⊂ K_j∩{s ∈ (1−λ)J+λJ'}.
By (3), and since ν(closed set) ≥ limsup and ν(open set) ≤ liminf,
(4) ν((1−λ)J+λJ')^κ ≥ (1−λ)ν(int J)^κ+λν(int J')^κ.
*No atoms.* Let ν({u_0}) = m_0 > 0 and let u_1 ≠ u_0 be in the support of ν. (4) for small intervals around u_0 and u_1 gives that every interval [u−r,u+r] around a point u = (1−λ)u_0+λu_1 with 0 < λ < 1/2 has measure ≥ 2^{−α}m_0, for every r > 0. As there are arbitrarily many disjoint intervals of this kind, this is a contradiction.
*Density.* Let u_− < u_+ be the ends of the convex hull of the support, G(u) = ν((−∞,u]). (4) for the intervals [u_−−1,u], [u_−−1,u'] says that G^κ is concave on (u_−,∞). So ν has the density ψ = right derivative of G on (u_−,u_+). For u, u' ∈ (u_−,u_+), w = (1−λ)u+λu', a, a' > 0 apply (4) to [u,u+ar], [u',u'+a'r], divide by r^κ and let r → 0:
((1−λ)a+λa')^κψ(w)^κ ≥ (1−λ)(aψ(u))^κ+λ(a'ψ(u'))^κ, if ψ(u), ψ(u') > 0.
For α > 1 let a = ψ(u)^{1/(α−1)}, a' = ψ(u')^{1/(α−1)}; then (aψ(u))^κ = a, (a'ψ(u'))^κ = a', and ψ(w)^{1/(α−1)} ≥ (1−λ)a+λa'. For α = 1 let a' → 0 and a → 0: ψ(w) ≥ max(ψ(u),ψ(u')) for all such u, u', λ, so ψ is constant. As ψ > 0 at points arbitrarily close to u_− and to u_+, ψ > 0 on (u_−,u_+). ∎

## 5. Step 4: the inequality on a segment, and the end of the proof

For 1 ≤ α < ∞ let Φ_α(r) = (δr^{1/α}+1−δ)^α, and Φ_∞(r) = r^δ, 0 ≤ r ≤ 1.

**Lemma C.** Let ν be a probability measure on [0,l] with a density ψ which is positive on an open interval and 0 outside of its closure, and which has on this interval one of the following properties: ψ^{1/(α−1)} is concave (1 < α < ∞); ψ is constant (α = 1); log ψ is concave (α = ∞). Let C, F ⊂ [0,l] be compact, ν(C) > 0, and |F∩[x,y]| ≤ δ|x−y| for all x ∈ C, y ∈ [0,l] ([x,y] is the segment between x and y, in any order). Then ν(F) ≤ 1−Φ_α(ν(C)).

*Proof.* We may assume that ψ > 0 on (0,l) (replace [0,l] by the closed interval and C, F by their parts in it). |F∩C| = 0: a point x ∈ F∩C is no density point of F. The function r ↦ Φ_α(r)−δr is nondecreasing on (0,1], because Φ_α'(r) = δ(δ+(1−δ)r^{−1/α})^{α−1} ≥ δ, Φ_∞'(r) = δr^{δ−1} ≥ δ.

*(a) Top sets.* For 0 ≤ r ≤ l let T(r) = 1−max{ν(E) : |E| = r}. If {ψ > h} ⊂ E ⊂ {ψ ≥ h} for some h, we call E a top set; then ν(E) = 1−T(|E|). *Claim:* T(δr) ≥ Φ_α(T(r)) for 0 ≤ r ≤ l. It is enough that T^{1/α} is concave (log T for α = ∞), since T(0) = 1. For α = 1, T(r) = 1−r/l. Let 1 < α < ∞ and φ = ψ^{1/(α−1)}. As φ is concave, m(h) = |{φ > h}| is a concave nonincreasing function on [0,sup φ) (the interval {φ > (1−λ)h+λh'} contains (1−λ){φ > h}+λ{φ > h'}). So its inverse φ*(r) = sup{h : m(h) > r}, the decreasing rearrangement of φ, is concave and nonincreasing on [0,l), and T(r) = ∫_r^lφ*(y)^{α−1}dy. At a point r where φ*'(r) = −β exists we have 0 ≤ φ*(y) ≤ φ*(r)−β(y−r) for y ≥ r, so
(5) αβT(r) ≤ φ*(r)^α.
Hence (φ*^α/T)' = φ*^{α−1}(φ*^α−αβT)/T² ≥ 0 almost everywhere, φ*^α/T is nondecreasing, and (T^{1/α})' = −(1/α)(φ*^α/T)^{(α−1)/α} is nonincreasing. For α = ∞ let φ = log ψ; in the same way βT(r) ≤ e^{φ*(r)}, e^{φ*}/T is nondecreasing, and (log T)' = −e^{φ*}/T is nonincreasing.

*(b) A basic estimate.* If J ⊂ [0,l] is an interval with an end point x ∈ C and θ ≥ 0 is a function on J which does not increase if one moves away from x, then ∫_{F∩J}θ ≤ δ∫_Jθ. Indeed θ is a mixture of indicator functions of intervals with the end point x.

*(c) Gaps.* The function ψ is unimodal; let s* ∈ [0,l] be such that ψ is nondecreasing on (0,s*) and nonincreasing on (s*,l). Let J be a component of [0,l]∖C, s* ∉ J. If J lies to the right of s*, its left end point belongs to C, and ψ does not increase if one moves away from it; so ν(F∩J) ≤ δν(J) by (b). The same holds to the left of s*. If s* ∈ C, summation over all J gives ν(F) ≤ δ(1−ν(C)) ≤ 1−Φ_α(ν(C)), by the monotonicity of Φ_α(r)−δr (r = 1).
Let s* ∉ C and let J_0 be the component that contains s*, with the end points a_0 < b_0. *Claim:* there is u' ∈ [0,ν(J_0)] with
(6) ν(F∩J_0) ≤ 1−Φ_α(1−u')+δ(ν(J_0)−u').
Then ν(F) ≤ δ(1−ν(C)−ν(J_0))+ν(F∩J_0) ≤ 1−Φ_α(1−u')+δ(1−u')−δν(C) ≤ 1−Φ_α(ν(C)), because 1−u' ≥ ν(C). This proves the lemma.

*(d) Proof of (6).* Let ψ(a_0+), ψ(b_0−) be the limits from inside of J_0. At least one end point of J_0 is in C.
*Case 1: b_0 ∈ C and h := ψ(b_0−) ≥ ψ(a_0+)* (or the mirror image). Let J' = {u ∈ J_0 : ψ(u) ≥ h}. This is an interval with the right end point b_0, up to end points, and a top set. Let ψ = θ_1+θ_2 on J_0 with θ_1 = min(ψ,h), θ_2 = (ψ−h)_+. θ_1 does not increase if one moves away from b_0; so ∫_{F∩J_0}θ_1 ≤ δ∫_{J_0}θ_1 = δ(ν(J_0∖J')+h|J'|). θ_2 vanishes outside of J', and |F∩J'| ≤ δ|J'|; so ∫_{F∩J_0}θ_2 is at most the integral of ψ−h over a top set of measure δ|J'|, i.e. ≤ 1−T(δ|J'|)−hδ|J'|. By (a), 1−T(δ|J'|) ≤ 1−Φ_α(T(|J'|)) = 1−Φ_α(1−ν(J')). Add: (6) holds with u' = ν(J').
*Case 2: Case 1 and its mirror image do not hold.* Then only one end point is in C, say a_0 ∈ C, and b_0 = l, ψ(a_0+) < ψ(l−). On J_0 we have ψ ≥ ψ(a_0+), and ψ ≤ ψ(a_0+) to the left of a_0. So J_0 is a top set. As |F∩J_0| ≤ δ|J_0|, ν(F∩J_0) ≤ 1−T(δ|J_0|) ≤ 1−Φ_α(1−ν(J_0)). This is (6) with u' = ν(J_0). ∎

**End of the proof of Theorem 1.** Let (D) or (D*) hold for caps with one δ_0. By Proposition 1 or 1* and by Proposition 2, (3) holds and α ≥ n ≥ 1. Let K ⊂ Γ be a convex body, A ⊂ K a Borel set, δ ∈ (0,1), μ(A_δ) > 0, and suppose that (S) is false for them: μ(A)/μ(K) < Φ_α(μ(A_δ)/μ(K)). (A∖A_δ is the projection of a Borel set, so A_δ is universally measurable.) By regularity there are compact sets C ⊂ A_δ and F ⊂ K∖A such that, with z = μ(C)/μ(K) > 0, we have μ(F)/μ(K) > c' > 1−Φ_α(z) for some number c'. As C ⊂ A_δ, |F∩[x,y]| ≤ δ|x−y| for x ∈ C, y ∈ K. Let ν be as in Lemma B (for n ≥ 2 with the bodies of Lemma A). If ν is a point mass at q, then ν(C) ≥ z > 0 and ν(F) ≥ c' > 0 give q ∈ C∩F, but C∩F = ∅. Otherwise Lemma C on the segment I gives c' ≤ ν(F) ≤ 1−Φ_α(ν(C)) ≤ 1−Φ_α(z) < c', a contradiction. ∎

**Remarks.** 1. *Where (1.1) is used.* Only in Propositions 1 and 1*. Without it nothing is known about μ except the homogeneity. For μ = volume these propositions are the only source of the Brunn–Minkowski inequality in this proof: in the known proofs of (1.3) [BN07, Fra09] that inequality is quoted (volume is 1/n-concave), here it is obtained from (1.1).
2. *The exponent.* It comes from Proposition 2, a change of scale for what (1.1) has given, exactly as for the Brunn–Minkowski inequality. The parameter that is missing in (1.1) for one pair (K,A) — A_δ is determined by A, and A_δ ⊂ K, so A_δ and K cannot be rescaled independently — is found one dimension higher: in Proposition 1 the bodies U_0 and U_1 are the two ends of K and can be chosen freely.
3. *One kind of sets.* (1.1) is needed only for caps {t ≤ z} of bodies of revolution over convex hulls conv(U_0^k×{0}∪U_1^k×{1}), and for one δ_0. The conclusion is for all A and all δ.

## 6. Proof of Theorem 2: the sharp inequality implies the dimension-free one

Let n ≥ 1 and p > 0 twice differentiable, and let (S) hold for one δ and for caps. It is enough to show that p is log-concave: then all μ_{k,m} have log-concave densities, and (D), (D*) with c_N = 1 follow from (1.2) [NSV02]. As p is continuous, p(rx) = r^{α−n}p(x) for r > 0, x ∈ Γ.

*(a) Tubes.* Let v ≠ 0 and w be vectors in R^n, E a hyperplane through 0 with v ∉ E, 0 ≤ a < b, w+uv ∈ Γ for a ≤ u ≤ b, and
K_ρ = {w+uv+ρuy : a ≤ u ≤ b, y ∈ E, |y| ≤ 1}, W(τ) = ∫_a^τu^{n−1}p(w+uv)du, h = W^{1/α}.
For small ρ > 0 K_ρ is a convex body in Γ, and μ(K_ρ∩{u ≤ τ}) = const·ρ^{n−1}(W(τ)+o(1)) for ρ → 0. Let a < η < τ ≤ b, z = δη+(1−δ)τ. As in the proof of Proposition 1, the core of the cap {u ≤ z} of K_ρ∩{u ≤ τ} contains {u ≤ η}. So (S) gives h(z) ≥ δh(η)+(1−δ)h(τ), by continuity also for η = a. Hence h is concave on [a,b]: otherwise there is an affine function g with h < g on some interval (η,τ) and h = g at η and τ, a contradiction for the point z.

*(b) α ≥ n, and the case α = n.* Let w ∈ Γ, a = 0. Then W(τ) = p(w)τ^n/n+O(τ^{n+1}). As h is concave and h(0) = 0, h(τ)/τ is nonincreasing; as it is ~ const·τ^{n/α−1} for τ → 0 with a positive constant, n ≤ α. If α = n, h(τ)/τ = (p(w)/n)^{1/n}(1+∂_vp(w)τ/((n+1)p(w))+o(τ)), so ∂_vp(w) ≤ 0 for all v ≠ 0, w ∈ Γ; so p is constant. If n = 1, p is c|x|^{α−1} on a half line, α ≥ 1, or constant on R, which is log-concave.

*(c) α > n ≥ 2.* Let v ∈ Γ, w ∈ R^n, and p(v+xw) = p_0+p_1x+p_2x²/2+o(x²) for x → 0. For large a all points w+uv, u ≥ a, are in Γ, and p(w+uv) = u^{α−n}p(v+w/u). As α > 2, for τ → ∞
W(τ) = ∫_a^τu^{α−1}p(v+w/u)du = p_0τ^α/α+p_1τ^{α−1}/(α−1)+p_2τ^{α−2}/(2(α−2))+o(τ^{α−2}),
h(τ) = (p_0/α)^{1/α}(τ+κ+E/τ+o(1/τ)), κ = p_1/((α−1)p_0), E = p_2/(2(α−2)p_0)−p_1²/(2(α−1)p_0²).
By (a) h is concave on [a,∞). So h(τ)(p_0/α)^{−1/α}−τ is concave with the finite limit κ for τ → ∞. Such a function is nondecreasing, so it is ≤ κ, and E ≤ 0. This means p_0p_2 ≤ ((α−2)/(α−1))p_1² ≤ p_1², i.e. the second derivative of log p at v in the direction w is ≤ 0. Here v ∈ Γ and w are arbitrary; so log p is concave. ∎

**Corollary 2.** Let μ be homogeneous of degree α (with a positive, twice differentiable density, if one does not want to use the Appendix). Equivalent are: (S) for one δ and caps; (S) for all δ and all A; (D) for one δ_0 and caps; (D) for all δ_0 and all A; (D*) for caps. ∎ (Theorems 1 and 2, 2'.)

## 7. Weaker forms of the hypothesis are not enough

Let n ≥ 2, d > 0, 0 < ε < π/2, Γ_ε = {x ∈ R^n : x_1 > |x|cos ε} and μ^ε = |x|^d dx on Γ_ε, homogeneous of degree α = n+d. As above μ^ε_{k,m} = (μ^ε)^{⊗k}⊗Leb_m, μ^ε_m = μ^ε_{1,m}. The function log|x|^d is not concave (its second derivative at x in a direction orthogonal to x is d/|x|² > 0). So *for every ε the sharp inequality (S) is false for μ^ε, for every δ and already for caps,* by Theorem 2.

**Theorem 3.** (a) *(1.1) holds with an exponential loss of small rate.* For all k, m, all convex bodies K ⊂ Γ_ε^k×R^m, Borel A ⊂ K, δ ∈ (0,1)
μ^ε_{k,m}(A) ≥ (cos ε)^{dk} μ^ε_{k,m}(A_δ)^δ μ^ε_{k,m}(K)^{1−δ}.
For k = 1 this is (1.1) with the constant (cos ε)^d in all dimensions.
(b) *(1.1) holds with the constant 1 in boundedly many dimensions.* Let M ≥ n and ε ≤ (250(1+d))^{−1}M^{−1/2}. For all m ≤ M−n, K ⊂ Γ_ε×R^m, A ⊂ K, δ ∈ (0,1)
μ^ε_m(A) ≥ μ^ε_m(A_δ)^δ μ^ε_m(K)^{1−δ}.
(c) *(1.1) holds to first order, in all dimensions.* Let ε ≤ min(0.16,(1000d)^{−1/2}). For all m, K ⊂ Γ_ε×R^m, A ⊂ K, δ ∈ (0,1)
μ^ε_m(A)/μ^ε_m(K) ≥ 1−δt−10t², t = 1−μ^ε_m(A_δ)/μ^ε_m(K).
(d) *(1.1) holds in all dimensions with a function a little smaller than r^δ.* Let 0 < δ < 1 and let G : (0,1] → [0,1] be a function with sup{G(r)r^{−δ} : 0 < r ≤ 1−τ} < 1 for every τ ∈ (0,1), and G(1−t) ≤ 1−δt−10t² for small t > 0; for example G(r) = cr^δ with c < 1, or G(r) = r^{δ'} with δ' > δ. If ε ≤ ε(G,δ,d), then for all m, all convex bodies K ⊂ Γ_ε×R^m, all Borel A ⊂ K with μ^ε_m(A_δ) > 0
μ^ε_m(A)/μ^ε_m(K) ≥ G(μ^ε_m(A_δ)/μ^ε_m(K)).
(e) *Homogeneity is needed, too.* The measure e^{−x}dx on the cone (0,∞) satisfies (D) for all δ_0 and (D*) with c_N = 1, but (S) is false for it, for every α > 0 and every δ.

*Consequences.* In (D) the inequality cannot be weakened: if (1.1) is replaced by |A|/|K| ≥ G(|A_{δ_0}|/|K|) with G as in (d), in all dimensions, for example by |A| ≥ |A_{δ_0}|^{δ'}|K|^{1−δ'} with δ' > δ_0, or if (1.1) is only required for m ≤ M, then (S) can fail. In (D*), where the powers of μ are used, the exponent δ' < 1 is arbitrary, but the condition c_N^{1/N} → 1 cannot be replaced by c_N ≥ e^{−ηN}, for any fixed η > 0, by (a). By (e) nothing better than (1.1) follows from (1.1) without a change of scale. For the Brunn–Minkowski inequality the log-concave form in the dimension n alone is enough (Proposition 2 uses (1) in Γ only); for (1.1) a bounded number of dimensions is not enough, by (b).

*Proof of (a).* On Γ_ε we have (cos ε)^d|x|^d ≤ x_1^d ≤ |x|^d. Let μ⁰ have the density Π_{j≤k}(x^{(j)})_1^d on Γ_ε^k×R^m, a log-concave function. By (1.2) for the log-concave measure μ⁰|_K, with q = (cos ε)^{dk}: μ^ε_{k,m}(A) ≥ μ⁰(A) ≥ μ⁰(A_δ)^δμ⁰(K)^{1−δ} ≥ q·μ^ε_{k,m}(A_δ)^δμ^ε_{k,m}(K)^{1−δ}. ∎

*Proof of (d), from (a) and (c).* Let τ > 0 be such that G(1−t) ≤ 1−δt−10t² for 0 < t ≤ τ, and let r = μ^ε_m(A_δ)/μ^ε_m(K). If r = 1, μ^ε_m(A) = μ^ε_m(K). If 1−τ ≤ r < 1, use (c). If r < 1−τ, (a) with k = 1 gives the quotient ≥ (cos ε)^dr^δ ≥ G(r), if ε is so small that (cos ε)^d ≥ sup{G(r)r^{−δ} : r ≤ 1−τ}. The two examples: (1−t)^{δ'} ≤ 1−δ't ≤ 1−δt−10t² for t ≤ (δ'−δ)/10; the rest is clear. ∎

For (b) and (c) we need two elementary lemmas on [0,1]. In both C, F ⊂ [0,1] are compact, |F∩[x,y]| ≤ δ|x−y| for x ∈ C, y ∈ [0,1], ν is a probability measure with density q, ν(C) > 0, t = 1−ν(C). The *gaps* are the components J of [0,1]∖C; ν(F∩C) = 0, so ν(F) = Σν(F∩J), t = Σν(J). Each gap has an end point in C, so |F∩J| ≤ δ|J|.

**Lemma U.** Let log q be Lipschitz with the constant θ ≤ 1/10. Then ν(F) ≤ 1−(1−t)^δ.
*Proof.* Let m_J, M_J be the minimum and maximum of q on the closure of J. From ν(F∩J) ≤ δ|J|M_J ≤ δν(J)+δ|J|(M_J−m_J) and ν(J∖F) ≥ (1−δ)|J|m_J ≥ (1−δ)ν(J)−(1−δ)|J|(M_J−m_J) we get ν(F∩J) ≤ δν(J)+min(δ,1−δ)|J|(M_J−m_J). Here |J|(M_J−m_J) ≤ |J|m_J(e^{θ|J|}−1) ≤ ν(J)θe^θ|J|, and |J| ≤ e^θν(J), since max q ≥ 1 and so q ≥ e^{−θ}. Summation: ν(F) ≤ δt+min(δ,1−δ)θe^{2θ}t² ≤ δt+δ(1−δ)t²/2 ≤ 1−(1−t)^δ, because min(δ,1−δ) ≤ 2δ(1−δ) and θe^{2θ} ≤ 1/4. ∎

**Lemma W.** Let q = e^L where L(s)−θs²/2 is concave, 0 ≤ θ ≤ 1/10. Then ν(F) ≤ δt+10t².
*Proof.* ν(F) ≤ t, so let t < 1/2. Let J = (a,b) (up to end points) be a gap. As ν(J) < 1/2, one of the two sides has measure ≥ 1/4; by symmetry let ν([0,a]) ≥ 1/4. Then a ∈ C, a > 0. L' denotes the right derivative; L'(s)−θs is nonincreasing. Let q̄(s) = sup_{[s,b)}q for s ∈ J. As q̄ does not increase if one moves away from a, part (b) of the proof of Lemma C gives
ν(F∩J) ≤ ∫_{F∩J}q̄ ≤ δ∫_Jq̄ = δν(J)+δ∫_J(q̄−q).
Let P = {s ∈ J : q̄(s) > q(s)}, P ≠ ∅, y_1 = sup P, J_1 = (a,y_1). For s ∈ P there are points s'' ∈ (s,b) with L'(s'') > 0, so L' ≥ −θ on (0,s), and hence on (0,y_1). On (y_1,b) q is nonincreasing, so for s ∈ J_1 the supremum q̄(s) may be taken over [s,y_1), and q̄(s)−q(s) ≤ Λ∫_{J_1}q with Λ = sup_{J_1}max(L',0), which is finite since a > 0. So
∫_J(q̄−q) ≤ Λ|J_1|ν(J_1).
*If Λ ≤ 4θ:* −θ ≤ L' ≤ 4θ on J_1, L' ≥ −θ on (0,a), L' ≤ 5θ on (y_1,1). So for v ∈ J_1 and all u ∈ (0,1) L(v) ≥ L(u)−5θ; as sup q ≥ 1, q ≥ e^{−5θ} on J_1, and Λ|J_1| ≤ 4θe^{5θ}ν(J_1) ≤ ν(J_1).
*If Λ > 4θ:* let s_0 ∈ J_1, L'(s_0) ≥ 3Λ/4. Then L' ≥ 3Λ/4−θ ≥ Λ/2 on (0,s_0), so 1/4 ≤ ν([0,a]) ≤ q(a)∫_0^∞e^{−Λu/2}du = 2q(a)/Λ, q(a) ≥ Λ/8. On J_1 q ≥ e^{−θ}q(a) ≥ e^{−θ}Λ/8. So Λ|J_1| ≤ 8e^θν(J_1) ≤ 10ν(J_1).
In both cases ν(F∩J) ≤ δν(J)+10δν(J)²; sum over J. If t ≥ 1/2, ν(F) ≤ t ≤ 2t². ∎

*Localization.* Let K ⊂ Γ_ε×R^m, N = n+m ≥ 2, p(x,y) = |x|^d, and let C, F ⊂ K be compact and disjoint, |F∩[X,Y]| ≤ δ|X−Y| for X ∈ C, Y ∈ K, μ^ε_m(C) ≥ zμ^ε_m(K), μ^ε_m(F) > c'μ^ε_m(K), 0 < z < 1. The uniform probability measure on K is 1/N-concave, and it satisfies ∫(1_C−z)p ≥ 0, ∫(1_F−c')p > 0. The functions (1_C−z)p, (1_F−c')p are upper semicontinuous on K. By the localization theorem of Fradelizi and Guédon [FG04, Theorem 2, with s = 1/N] there is a measure of one of two kinds with the same two inequalities: a point mass, which is impossible since C∩F = ∅; or a probability measure on a segment I ⊂ K with a density ℓ^{N−1}, ℓ ≥ 0 affine on I. So for the probability measure ν on I with density q = const·pℓ^{N−1} we have ν(C) ≥ z, ν(F) > c'. We prove for all such ν
(7) ν(F) ≤ 1−ν(C)^δ in case (b), ν(F) ≤ δt+10t², t = 1−ν(C), in case (c).
Then (b) and (c) follow as in the end of the proof of Theorem 1: if (b) is false for K, A, δ, take C ⊂ A_δ, F ⊂ K∖A compact with μ^ε_m(F)/μ^ε_m(K) > c' > 1−z^δ; similarly for (c). (If μ^ε_m(A_δ) = 0 there is nothing to prove; z < 1, since otherwise F has measure 0.)

*Proof of (7).* All conditions are invariant under affine changes of the parameter on I. If the projection of I to R^n is a point, p is constant on I and q is log-concave. Otherwise let s be the length parameter on the line that contains the projection, with |x|² = h²+s², h the distance of the line from 0; let I' be the interval of the values of s. Then
(8) (log p)' = ds/(h²+s²), (log p)'' = d(h²−s²)/(h²+s²)².
If h = 0, or if |s| ≥ h on I', then log p is concave on I' and q is log-concave. Let h > 0 and |s_1| < h for some s_1 ∈ I'. Two points of Γ_ε are seen from 0 under an angle < 2ε ≤ 0.32. So |arctan(s/h)−arctan(s_1/h)| < 0.32 and |s|/h ≤ tan(π/4+0.32) < 2 for s ∈ I'. The derivative of arctan(s/h) is h/(h²+s²) ≥ 1/(5h) on I', so |I'| ≤ 10εh, and by (8)
(9) (log p)'' ≤ d/h² ≤ 100dε²/|I'|², |(log p)'| ≤ d/(2h) ≤ 5dε/|I'|.
*Case (c).* Let the parameter run through [0,1]. As (N−1)log ℓ is concave, Lemma W applies with θ = 100dε² ≤ 1/10 (with θ = 0 if q is log-concave).
*Case (b).* If q is log-concave, use Lemma C with α = ∞. Otherwise we have (9), and by (8) (log q)'' ≤ d/h²−(N−1)/(s−s_0)², where s_0 is the zero of ℓ (s_0 = ∞ if ℓ is constant). As q is not log-concave, there is s_2 ∈ I' with |s_2−s_0| > h((N−1)/d)^{1/2}. The condition on ε gives |I'| ≤ 10εh ≤ (h/2)((N−1)/d)^{1/2}. So |s−s_0| ≥ (h/2)((N−1)/d)^{1/2} on I', |(log ℓ^{N−1})'| = (N−1)/|s−s_0| ≤ 2(d(N−1))^{1/2}/h ≤ 20ε(d(N−1))^{1/2}/|I'|. With (9) and N ≤ M we get |(log q)'||I'| ≤ 5dε+20ε(dM)^{1/2} ≤ 0.02+0.04 < 1/10, and Lemma U gives (7). ∎

*Proof of (e).* The density is log-concave, so (D) and (D*) hold by (1.2). Let 0 < r < δy < y < b, K = [r,b], A = [δy,b]. For x ∈ [y,b], x' ∈ [r,δy) the part of [x',x] outside of A has the relative length (δy−x')/(x−x') ≤ δy/x ≤ δ; so A_δ ⊃ [y,b]. For r → 0, b → ∞ (S) would give e^{−δy/α} ≥ δe^{−y/α}+1−δ, but the exponential function is strictly convex. ∎

## 8. The hypothesis characterizes log-concave measures

**Theorem 4.** Let Ω ⊂ R^n be open and convex, p ∈ L¹_loc(Ω), p ≥ 0, μ = p dx ≠ 0. Equivalent are:
(i) p has a log-concave version;
(ii) |A| ≥ |A_δ|^δ|K|^{1−δ}, with |·| replaced by μ_m = μ⊗Leb_m, for all m ≥ 0, all convex bodies K ⊂ Ω×R^m, all Borel A ⊂ K, all δ;
(iii) the same for one δ = δ_0 and for caps A only;
(iv) (D*) for caps, with Ω^k×R^m in place of Γ^k×R^m (with some δ_0, δ' ∈ (0,1) and some c_N, c_N^{1/N} → 1).
If Ω = Γ is a cone and μ is homogeneous of degree α, two more equivalent conditions are:
(v) for all m ≥ 0 the sharp inequality (S) holds for μ_m, with the exponent 1/(α+m);
(vi) after a change of p on a null set, {p > 0} is an open convex cone, and on it p^{1/(α−n)} is concave (α > n), respectively p is constant (α = n).
*Proof.* (i) ⟹ (ii) is (1.2) [NSV02]; the functions p(x^{(1)})…p(x^{(k)}) are log-concave with p, so (i) ⟹ (iv) with c_N = 1; (ii) ⟹ (iii) is trivial. (iii) ⟹ (1) and (iv) ⟹ (1), for convex bodies in Ω: Propositions 1 and 1*, in whose proofs the homogeneity was not used. (1) ⟹ (i): the functions p_r(x) = r^{−n}μ(x+[0,r]^n) satisfy p_r((1−λ)x+λy) ≥ p_r(x)^{1−λ}p_r(y)^λ, so p̂ = liminf_{r→0}p_r is log-concave, and it is equal to p almost everywhere. (Let p̂ = liminf p_r. If p̂(x) = ∞, then p̂ = ∞ on [x,y) for every y with p̂(y) > 0. The points (x+y)/2 with p̂(y) > 0 form a set of positive measure, which contradicts p ∈ L¹_loc. So p̂ is finite everywhere.)
Let μ be homogeneous. (iii) ⟹ (v): μ_m is homogeneous of degree α+m on the cone Γ×R^m and satisfies (D) for caps, so Theorem 1 applies to it. (v) ⟹ (ii), since (δa^κ+(1−δ)b^κ)^{1/κ} ≥ a^δb^{1−δ}. (1) ⟹ (vi): by Proposition 2 (3) holds and α ≥ n. By (i) we may assume that p is log-concave, positive on an open convex cone Γ' and 0 on Γ∖Γ'; p is continuous on Γ'. Let x, y ∈ Γ', w = (1−λ)x+λy. (3) for x+[0,ar]^n, y+[0,a'r]^n gives for r → 0: ((1−λ)a+λa')^{n/α}p(w)^{1/α} ≥ (1−λ)(a^np(x))^{1/α}+λ(a'^np(y))^{1/α}. For α > n take a = p(x)^{1/(α−n)}, a' = p(y)^{1/(α−n)} as in the proof of Lemma B; for α = n let a' → 0 or a → 0. (vi) ⟹ (i) is clear. ∎

If μ is homogeneous, it is enough in (v) to take m = 0, by Corollary 2.

So (1.2) has a converse: *log-concave measures are exactly those measures for which the dimension-free inequality is true in all dimensions,* and also those for which some non-trivial dimension-free inequality as in (D*) is true for all powers. In one fixed dimension this is false: by Theorem 3(b) the measures |x|^ddx on narrow cones satisfy (1.1) with the constant 1 in all dimensions ≤ M, and they are not log-concave.

## 9. How many dimensions are needed

**Proposition 3.** Let n ≥ 2, d > 0, c_d = (250(1+d))^{−2}, C_d = 1+256/d, 0 < ε ≤ ε_2(d). In Γ_ε×R^m, N = n+m, (1.1) with the constant 1 is true for μ^ε_m, all K, A and δ, if N ≤ c_dε^{−2}; for every δ_0 it is false for suitable K and caps A, if N ≥ C_dε^{−2}log²(1/ε).
*Proof.* The first part is Theorem 3(b). For the second part let ε ≤ 1/e, 64ε²log²(1/ε) < d, d ≤ 32ε^{−2}, λ_0 = (4/ε)log(1/ε), N−1 ≥ 16λ_0²/d, β = 2λ_0/(N−1), I = [−ε/2,ε/2], and on I
ℓ(s) = 1+β(s+ε/2), L(s) = (d/2)log(1+s²)+(N−1)log ℓ(s), Q(τ) = ∫_{−ε/2}^τe^{L(s)}ds.
Then L'' ≥ d(1−s²)/(1+s²)²−4λ_0²/(N−1) ≥ 3d/4−d/4 = d/2 on I. Let τ_1 = ε/2, λ = L'(τ_1). As βε ≤ dε/(8λ_0) ≤ 1, we have λ ≥ 2λ_0/(1+βε) ≥ λ_0. From L'(τ_1−u) ≤ λ−du/2 we get L(τ_1)−L(τ_1−u) ≤ λu−du²/4 and
λQ(τ_1)e^{−L(τ_1)} ≥ λ∫_0^εe^{−λu}(1+du²/4)du = 1−e^{−λε}+(d/(4λ²))∫_0^{λε}v²e^{−v}dv.
Here λε ≥ 4, so the last integral is ≥ 1, and 4λ²e^{−λε} ≤ 4λ_0²e^{−λ_0ε} = 64ε²log²(1/ε) < d, since x²e^{−x} decreases for x ≥ 2. So the right side is > 1, i.e. (log Q)''(τ_1) > 0. Hence Q(δ_0η+(1−δ_0)τ_1) < Q(η)^{δ_0}Q(τ_1)^{1−δ_0} for η < τ_1 near τ_1. Let e_1, e_2 ∈ R^n be the first two unit vectors, E the orthogonal complement of e_2 in R^{n+m} and K_ρ = {e_1+se_2+ρℓ(s)Y : s ∈ I, Y ∈ E, |Y| ≤ 1}. For small ρ this is a convex body in Γ_ε×R^m, and μ^ε_m(K_ρ∩{s ≤ τ}) = const(ρ)·(Q(τ)+o(1)). The core with parameter δ_0 of the cap {s ≤ δ_0η+(1−δ_0)τ_1} contains {s ≤ η}. So (1.1) is false for this cap, if ρ is small. ∎

So the hypothesis (D) sees that |x|^d is not log-concave on Γ_ε only in dimensions of the order ε^{−2}, up to a logarithmic factor.

## 10. What is used, what is known, what is not claimed

1. *The question.* [BN07] compare the relation of (1.1) and (1.3) with that of the Brunn–Minkowski inequality and its log-concave variant. Theorem 1 goes from (1.1) to (1.3) by the same mechanism, a change of scale. There is one difference: for the Brunn–Minkowski inequality the log-concave variant in the given dimension is enough; for the class of homogeneous measures (1.1) is needed in unboundedly many dimensions (Theorem 3(b), Proposition 3).
2. *Is (1.1) needed?* For volume (1.1), (1.3) and the Brunn–Minkowski inequality are all true, so "(1.1) is needed" has no formal meaning there. For homogeneous measures it has one, and by Theorem 2 the hypothesis is necessary: if (1.1) is false for μ in some dimension, then (1.3) is false for μ. The derivation is one and the same for all these measures; volume is the case p = 1. In short: for homogeneous measures (1.1) in all dimensions, (1.1) for caps in all dimensions, the Brunn–Minkowski inequality for convex bodies and (1.3) in the given dimension are equivalent.
3. *What of (1.1) is used?* For the measures μ⊗Leb_m: caps and one δ_0 are enough, but the inequality itself cannot be weakened (Theorem 3(b),(c),(d)). For the powers μ^{⊗k}⊗Leb_m: only the behaviour for |A|/|K| → 0, on a logarithmic scale; an exponent δ' < 1 and a subexponential loss are allowed, an exponential loss is not (Theorem 3(a)). The first-order form 1−δt−Ct² of (1.1) is not enough, also in all dimensions (Theorem 3(c)).
4. *The exponent.* 1/n comes from the application of (1.1) to a body with two ends U_0, U_1 of measure 1, i.e. to rescaled copies of two given bodies. For a pair A ⊂ K itself no rescaling is possible, since A determines A_δ; one dimension higher it is.
5. *Known parts.* By Theorem 4 the homogeneous measures with (D) are the log-concave ones. For them (S) is a case of the inequality (1.5) of [BN07] (κ = 1/α), and (D) is (1.2) [NSV02]. The bisection is that of [PW60, LS93]; needles and the inequality on segments are in [NSV02, BN07, Fra09]. They are proved here again in order to show that the only property of μ which enters is (3), a consequence of (1.1). Proposition 2 is the classical argument; that (1) for convex bodies characterizes log-concave densities goes back to Prékopa and Borell. New, as far as I could find ([BN07, Fra09, MM22, MR14, Tsu21] were searched), are Propositions 1, 1*, 3, Theorem 1 as an implication, Theorems 2, 2' and 3, and (iii) ⟹ (i), (iv) ⟹ (i) in Theorem 4.
6. *Not claimed.* There is no new case of (1.3), and no proof of (1.3) without a reduction to segments.

## 11. Tests (numerical, not used in the proofs)

- *Lemmas C, U, W* (`code/test_lemmas.py`): random densities, random C, the largest ν(F) for given C computed by linear programmes; 2347 trials with exact cell masses. No violation (smallest slack: Lemma C −2·10^{−15}, i.e. rounding, equality occurs; Lemma U +2·10^{−5}); in Lemma W the largest observed value of (ν(F)−δt)/t² is 0.95 (proved: 10).
- *Theorem 2, failure of (S) for |x|²dx in the plane:* α = 4, δ = 1/2, K = {6 ≤ x_1 ≤ 200, |x_2−1| ≤ x_1/1000} ⊂ Γ_{0.17}, A = {x ∈ K : x_1 ≤ 150}, A_δ ⊃ {x_1 ≤ 100}. With ρ = 1/1000, μ(K∩{x_1 ≤ τ}) = 2ρ[W(τ)−W(6)], W(τ) = (1+ρ²/3)τ⁴/4+τ²/2, one finds δμ(A_δ)^{1/4}+(1−δ)μ(K)^{1/4}−μ(A)^{1/4} ≥ 2.3·10^{−4}(2ρ)^{1/4} > 0.
- *Proposition 3* (`code/test_dimension.py`), d = 2: the first dimension N in which (1.1) fails for a cap of a needle is about 13, 40, 152, 360, 1104 for ε = 0.4, 0.3, 0.2, 0.15, 0.1; the quotient N/(ε^{−2}log²(1/ε)) is between 2.0 and 2.5.

## 12. Possible wording for the sheet

*Question:* can the sharp dilation inequality (1.3) be deduced from the dimension-free one (1.1)? *Answer:* yes. (1.1), used for caps in all dimensions, contains the Brunn–Minkowski inequality for convex bodies: its multiplicative form comes from (1.1), the additive form by homogeneity. From it (1.3) follows by the usual reduction to segments. For a measure μ, homogeneous of degree α on a convex cone in R^n, the inequality (1.1) for all measures μ⊗Leb_m, for caps only and for one parameter, implies the sharp inequality with the exponent 1/α for μ, all sets and all parameters; volume is the case α = n. Conversely the sharp inequality for μ implies (1.1) for all μ⊗Leb_m; for example both are false for |x|^d dx, d > 0, on narrow cones. So for the class of homogeneous measures the hypothesis is necessary as well as sufficient. For the volume alone all these inequalities are theorems, and the statement that (1.1) is needed has no meaning; there (1.1) can be replaced by the Brunn–Minkowski inequality for convex bodies, which the proof derives from (1.1). If the powers μ^{⊗k}⊗Leb_m are used, any inequality |A| ≥ c_N|A_{δ_0}|^{δ'}|K|^{1−δ'} with δ' < 1 and c_N^{1/N} → 1 is enough.

## 13. Changes against the audited version

C1 (one sentence on finiteness in the proof of Theorem 4), C2 (one sentence on the homogeneous version of p at the beginning of the proof of Theorem 2'), C3 (the words "cannot be left out" replaced in the introduction, after Theorem 2 and in Section 12), C4 (Section 12 and item 1 of Section 10: the Brunn–Minkowski inequality and the reduction to segments are named, and "needed in unboundedly many dimensions" is said for the class of homogeneous measures only).

## Appendix. Theorem 2 without smoothness

**Theorem 2'.** Let μ = p dx, p ∈ L¹_loc(Γ), be homogeneous of degree α on Γ ⊂ R^n. If (S) holds for one δ and for caps A, then p has a log-concave version. So Corollary 2 is true for all homogeneous measures.

The new point is that (S) excludes convex kinks of the density. This is contained in the following lemma.

**Lemma D.** Let D ≥ 1, α = D+1, J ⊂ R an open interval, Q : J → (0,∞) continuous. Suppose that for every x_0 ∈ J, for both signs, and for every a > 0 with x_0±1/u ∈ J for all u ≥ a, the function h(τ) = (∫_a^τ(uQ(x_0±1/u))^Ddu)^{1/α} is concave on [a,∞). Then Q is concave.
*Proof.* Suppose that Q is not concave. Then there are α_0 < α_1 in J and an affine function ℓ such that Q = ℓ at α_0 and α_1, and Q < ℓ at some point between. For small c > 0 the function Q−ℓ+c(x−α_0)(α_1−x) has a negative minimum over [α_0,α_1], at an interior point x̂. So with Q_0 = Q(x̂) and some number s
(11) Q(x) ≥ Q_0+s(x−x̂)+c(x−x̂)² for α_0 ≤ x ≤ α_1.
*(i) Q is differentiable at x̂, with Q'(x̂) = s.* By (11) and by the symmetry x → −x it is enough to show limsup_{y→x̂+}(Q(y)−Q_0)/(y−x̂) ≤ s. Fix a with 1/a < x̂−α_0 and Q_0a > 2|s|. Let U be large, x_0 = x̂+1/U ∈ J, and let h be the function of the lemma for x_0 and the sign −. As h is concave and h' = (uQ(x_0−1/u))^D/(αh^D), the function uQ(x_0−1/u)/h(u) is nonincreasing. For y = x_0−1/u > x̂ = x_0−1/U we have u−U = uU(y−x̂), and
Q(y) ≤ Q_0(U/u)h(u)/h(U) = Q_0(1+(u−U)(h'(U)/h(U)−1/U)+o(u−U)) for y → x̂+.
So the limsup is ≤ Q_0U²(h'(U)/h(U)−1/U) = Q_0U(U^αQ_0^D/(αh(U)^α)−1). By (11), uQ(x̂−(1/u−1/U)) ≥ qu−s with q = Q_0+s/U, so
αh(U)^α ≥ α∫_a^U(qu−s)^Ddu = ((qU−s)^α−(qa−s)^α)/q = ((Q_0U)^α−O(1))/q.
Thus the limsup is ≤ Q_0U((q/Q_0)(1+O(U^{−α}))−1) = s+O(U^{1−α}). Let U → ∞.
*(ii) Contradiction.* Now let h be the function for x_0 = x̂ and the sign +, with 1/a < α_1−x̂, Q_0a > 2|s|. By (i) uQ(x̂+1/u) = Q_0u+s+o(1), so h(τ)^α = (Q_0^D/α)(τ+s/Q_0+o(1))^α for τ → ∞. With σ = (Q_0^D/α)^{1/α} the function h(τ)/σ−τ is concave and has the finite limit s/Q_0, so it is ≤ s/Q_0, i.e. h(τ)^α ≤ (Q_0τ+s)^α/(αQ_0). But by (11), and since (A+B)^D ≥ A^D+DA^{D−1}B,
h(τ)^α ≥ ∫_a^τ(Q_0u+s+c/u)^Ddu ≥ (Q_0τ+s)^α/(αQ_0)−const+cD∫_a^τ(Q_0u+s)^{D−1}du/u,
and the last integral tends to ∞, because D ≥ 1. ∎

*Proof of Theorem 2'.* We may choose p such that p(rx) = r^{α−n}p(x) for all r > 0, x ∈ Γ. (For fixed r we have p(rx) = r^{α−n}p(x) for almost all x. By Fubini, on almost every ray the function r ↦ r^{n−α}p(rx) is almost everywhere equal to a constant c(x). Let p̃(x) = c(x) on these rays and p̃ = 0 on the others. Then p̃ = p a.e. and p̃(rx) = r^{α−n}p̃(x) for all r > 0 and all x.)
*(a) α ≥ n.* Let w be a Lebesgue point of p, p(w) > 0. Take the bodies {w+uv+ρuy} of Section 6(a) with a = 0 and one fixed ρ: μ({u ≤ τ}) = const·p(w)τ^n(1+o(1)) for τ → 0, and the power 1/α of this function is concave. So α ≥ n as in 6(b).
*(b) n = 1.* p is c_+x^{α−1} for x > 0 and c_−|x|^{α−1} for x < 0 (if these x are in Γ), α ≥ 1. If Γ = R and c_+, c_− > 0, then h(τ) = μ([−1,τ])^{1/α} is concave on [−1,1]. For α > 1 this is false, since h'(0) = 0 < h'(1/2). For α = 1 it gives c_+ ≤ c_−, and c_− ≤ c_+ by symmetry. So p has a log-concave version.
*(c) n ≥ 2, slices.* Then D := α−1 ≥ 1. Let e ∈ R^n be such that Σ = {x ∈ Γ : ⟨x,e⟩ = 1} is not empty, B the unit ball of e^⊥, ρ > 0, Σ_ρ = {x : x+ρB ⊂ Σ}, a convex open subset of Σ, and P(x) = ∫_Bp(x+ρy)dy for x ∈ Σ_ρ. Because of the homogeneity p is locally integrable on Σ, so P is finite and continuous. For x ∈ Σ_ρ, w ∈ e^⊥ and a so large that x+w/u ∈ Σ_ρ for u ≥ a, let K = {ux+w+ρuy : a ≤ u ≤ b, y ∈ B}, a convex body in Γ. Its section with {⟨·,e⟩ = u} is u(x+w/u+ρB), so μ(K∩{⟨·,e⟩ ≤ τ}) = const·∫_a^τu^{D}P(x+w/u)du. As in Section 6(a), (S) implies that the power 1/α of this function of τ is concave where it is positive.
So the restriction of P to a line in Σ_ρ, P(s) = P(x̄+sw̄), s ∈ I, has the property of Lemma D with (uQ)^D replaced by u^DP, for x_0 ∈ I, where h > 0. *{P > 0} is an interval J:* let x_1 < x_2 < x_3, P(x_1), P(x_3) > 0 = P(x_2). Take x_0 = x_1, 1/a slightly larger than x_3−x_1; at u = 1/(x_2−x_1) we have h > 0, h' = 0, so h' ≤ 0 for all larger u, i.e. P(x_1+1/u) = 0; for u → ∞ this contradicts P(x_1) > 0. Lemma D, applied to Q = P^{1/D} on J, shows that Q is concave on J. So P is log-concave on every line, hence on Σ_ρ. For ρ → 0 P/|B| tends to p almost everywhere on Σ. So p|_Σ is a.e. equal to a log-concave function g_e (the lower limit).
*(d) From slices to Γ.* Let Γ ≠ R^n, so 0 ∉ Γ. Let Γ_e = {x ∈ Γ : ⟨x,e⟩ > 0}, Γ'_e the interior of the set of the x ∈ Γ_e with g_e(x/⟨x,e⟩) > 0, an open convex cone, and p_e(x) = ⟨x,e⟩^{α−n}g_e(x/⟨x,e⟩) on Γ'_e, p_e = 0 on Γ_e∖Γ'_e. Then p = p_e a.e. on Γ_e, and p_e is continuous and positive on Γ'_e. If x ∈ Γ'_e∩Γ_{e'}, then p > 0 a.e. near x, so x is an interior point of the closure of the convex set Γ'_{e'}, i.e. x ∈ Γ'_{e'}, and p_e(x) = p_{e'}(x) by continuity. So the functions p_e define one function p̂ on Γ = ∪Γ_e, and p̂ = p a.e. Let p̂(x), p̂(y) > 0. If x and y are linearly independent, there is e with ⟨x,e⟩ = ⟨y,e⟩ = 1, and log p̂ = log g_e is concave on [x,y]. If they are on one ray, p̂ is there a multiple of s^{α−n}, α ≥ n. So p̂ is log-concave.
If Γ = R^n, this holds in every open half-space, so p̂ is defined on R^n∖{0} and it is log-concave on all segments that do not contain 0; by continuity on the open set {p̂ > 0} it is log-concave on R^n, with p̂(0) = limsup_{x→0}p̂(x). ∎

## References

[NSV02] F. Nazarov, M. Sodin, A. Volberg, The geometric Kannan–Lovász–Simonovits lemma, dimension-free estimates for volumes of sublevel sets of polynomials, and distribution of zeros of random analytic functions, Algebra i Analiz 14 (2002). [BN07] S. Bobkov, F. Nazarov, Sharp dilation-type inequalities with fixed parameter of convexity, Zap. Nauchn. Sem. POMI 351 (2007). [Fra09] M. Fradelizi, Concentration inequalities for s-concave measures of dilations of Borel sets and applications, Electron. J. Probab. 14 (2009). [FG04] M. Fradelizi, O. Guédon, The extreme points of subsets of s-concave probabilities and a geometric localization theorem, Discrete Comput. Geom. 31 (2004). [LS93] L. Lovász, M. Simonovits, Random walks in a convex body and an improved volume algorithm, Random Structures Algorithms 4 (1993). [PW60] L. Payne, H. Weinberger, An optimal Poincaré inequality for convex domains, Arch. Rational Mech. Anal. 5 (1960). [MR14] E. Milman, L. Rotem, Complemented Brunn–Minkowski inequalities and isoperimetry for homogeneous and non-homogeneous measures, Adv. Math. 262 (2014). [MM22] A. Marsiglietti, J. Melbourne, Geometric and functional inequalities for log-concave probability sequences, arXiv 2004.12005. [Tsu21] H. Tsuji, Dilation type inequalities for strongly-convex sets in weighted Riemannian manifolds, arXiv 2104.04705.
